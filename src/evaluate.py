
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    median_absolute_error,
    r2_score
)


def evaluate_model(y_actual, y_predicted):
    """
    Evaluate regression model performance using
    standard regression metrics.
    """

    results = {
        "MAE": mean_absolute_error(y_actual, y_predicted),
        "MSE": mean_squared_error(y_actual, y_predicted),
        "RMSE": np.sqrt(mean_squared_error(y_actual, y_predicted)),
        "MedAE": median_absolute_error(y_actual, y_predicted),
        "R2 Score": r2_score(y_actual, y_predicted)
    }

    return results
