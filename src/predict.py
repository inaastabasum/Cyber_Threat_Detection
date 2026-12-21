
import logging
import pickle
import numpy as np

from pathlib import Path
from scipy.special import inv_boxcox

from src.preprocessing import preprocess_input


# Configure logging
logger = logging.getLogger(__name__)


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the saved model artifacts
MODEL_PATH = PROJECT_ROOT / "Models" / "boxcox_catboost.pkl"


def load_model():
    """
    Load the saved CatBoost model and its associated artifacts.
    """

    try:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}"
            )

        with open(MODEL_PATH, "rb") as file:
            model_artifacts = pickle.load(file)

        # Check required model artifacts
        required_keys = [
            "model",
            "boxcox_lambda",
            "feature_names"
        ]

        missing_keys = [
            key for key in required_keys
            if key not in model_artifacts
        ]

        if missing_keys:
            raise ValueError(
                f"Missing model artifacts: {missing_keys}"
            )

        model = model_artifacts["model"]
        boxcox_lambda = model_artifacts["boxcox_lambda"]
        feature_names = model_artifacts["feature_names"]

        # Validate loaded artifacts
        if not callable(getattr(model, "predict", None)):
            raise TypeError(
                "Loaded model does not have a valid predict method."
            )

        if not isinstance(feature_names, (list, tuple)):
            raise TypeError(
                "Model feature names must be a list or tuple."
            )

        if len(feature_names) != 60:
            raise ValueError(
                f"Expected 60 model features, found {len(feature_names)}."
            )

        if not np.isfinite(boxcox_lambda):
            raise ValueError(
                "Invalid Box-Cox lambda value."
            )

        logger.info("Prediction model loaded successfully")

        return model, boxcox_lambda, feature_names

    except FileNotFoundError:
        logger.exception("Model file is unavailable")
        raise

    except (pickle.UnpicklingError, EOFError):
        logger.exception("Unable to read the saved model file")
        raise RuntimeError(
            "The saved model file is corrupted or invalid."
        ) from None

    except (ValueError, TypeError):
        logger.exception("Invalid model artifacts")
        raise

    except Exception:
        logger.exception("Unexpected error while loading the model")
        raise RuntimeError(
            "An unexpected error occurred while loading the prediction model."
        ) from None


# Load model artifacts when the module is imported
model, boxcox_lambda, feature_names = load_model()


def predict_detection_time(input_data):
    """
    Predict the expected cyber threat detection delay in hours.
    """

    try:
        logger.info("Starting detection delay prediction")

        # Validate and prepare input features
        input_df = preprocess_input(
            input_data,
            feature_names
        )

        # Generate prediction in Box-Cox transformed scale
        transformed_prediction = model.predict(input_df)

        # Check model prediction output
        transformed_prediction = np.asarray(
            transformed_prediction
        )

        if transformed_prediction.size != 1:
            raise ValueError(
                "Model returned an unexpected prediction output."
            )

        if not np.isfinite(transformed_prediction).all():
            raise ValueError(
                "Model generated an invalid prediction."
            )

        # Convert prediction back to the original hours scale
        prediction = inv_boxcox(
            transformed_prediction,
            boxcox_lambda
        )

        # Check inverse Box-Cox output
        if not np.isfinite(prediction).all():
            raise ValueError(
                "Inverse Box-Cox transformation produced an invalid value."
            )

        # Keep predictions within the target range
        prediction = np.clip(
            prediction,
            0.1,
            8760
        )

        predicted_hours = float(prediction[0])

        logger.info(
            "Prediction completed successfully: %.2f hours",
            predicted_hours
        )

        return predicted_hours

    except (ValueError, TypeError):
        logger.exception("Invalid input or prediction result")
        raise

    except Exception:
        logger.exception("Unexpected error during prediction")
        raise RuntimeError(
            "An unexpected error occurred while generating the prediction."
        ) from None
