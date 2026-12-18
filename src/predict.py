
import pickle
import numpy as np
from pathlib import Path
from scipy.special import inv_boxcox

from src.preprocessing import preprocess_input


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the saved model artifacts
MODEL_PATH = PROJECT_ROOT / "Models" / "boxcox_catboost.pkl"

with open(MODEL_PATH, "rb") as file:
    model_artifacts = pickle.load(file)

model = model_artifacts["model"]
boxcox_lambda = model_artifacts["boxcox_lambda"]
feature_names = model_artifacts["feature_names"]


def predict_detection_time(input_data):
    """
    Predict the expected cyber threat detection delay in hours.
    """

    # Validate and prepare input features
    input_df = preprocess_input(input_data, feature_names)

    # Generate prediction in Box-Cox transformed scale
    transformed_prediction = model.predict(input_df)

    # Convert prediction back to the original hours scale
    prediction = inv_boxcox(
        transformed_prediction,
        boxcox_lambda
    )

    # Keep predictions within the target range
    prediction = np.clip(prediction, 0.1, 8760)

    return float(prediction[0])
