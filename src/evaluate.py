
import logging
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    median_absolute_error,
    r2_score
)


# Configure logging
logger = logging.getLogger(__name__)


def evaluate_model(y_actual, y_predicted):
    """
    Evaluate regression model performance using
    standard regression metrics.
    """

    try:
        logger.info("Starting model evaluation")

        # Check whether actual and predicted values are provided
        if y_actual is None or y_predicted is None:
            raise ValueError(
                "Actual and predicted values cannot be None."
            )

        # Convert inputs into numerical arrays
        y_actual = np.asarray(y_actual, dtype=float).ravel()
        y_predicted = np.asarray(y_predicted, dtype=float).ravel()

        # Check whether both arrays contain records
        if y_actual.size == 0 or y_predicted.size == 0:
            raise ValueError(
                "Actual and predicted values cannot be empty."
            )

        # Check whether both arrays have equal lengths
        if len(y_actual) != len(y_predicted):
            raise ValueError(
                "Actual and predicted values must have the same length."
            )

        # Check for missing or infinite values
        if not np.isfinite(y_actual).all():
            raise ValueError(
                "Actual values contain missing or infinite values."
            )

        if not np.isfinite(y_predicted).all():
            raise ValueError(
                "Predicted values contain missing or infinite values."
            )

        # Calculate evaluation metrics
        mse = mean_squared_error(
            y_actual,
            y_predicted
        )

        results = {
            "MAE": mean_absolute_error(
                y_actual,
                y_predicted
            ),

            "MSE": mse,

            "RMSE": np.sqrt(mse),

            "MedAE": median_absolute_error(
                y_actual,
                y_predicted
            ),

            "R2 Score": r2_score(
                y_actual,
                y_predicted
            )
        }

        logger.info("Model evaluation completed successfully")

        return results

    except ValueError:
        logger.exception("Invalid data supplied for model evaluation")
        raise

    except TypeError:
        logger.exception("Incorrect data types supplied for evaluation")
        raise

    except Exception:
        logger.exception("Unexpected error during model evaluation")
        raise RuntimeError(
            "An unexpected error occurred during model evaluation."
        ) from None
