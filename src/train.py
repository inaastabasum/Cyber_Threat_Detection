
import logging
import numpy as np

from catboost import CatBoostRegressor
from scipy.stats import boxcox


# Configure logging
logger = logging.getLogger(__name__)


def train_model(X_train, y_train, X_valid, y_valid):
    """
    Train a CatBoost regression model using
    Box-Cox transformed target values.
    """

    try:
        logger.info("Starting CatBoost model training")

        # Check whether training and validation data are provided
        if X_train is None or y_train is None:
            raise ValueError(
                "Training features and target values cannot be empty."
            )

        if X_valid is None or y_valid is None:
            raise ValueError(
                "Validation features and target values cannot be empty."
            )

        # Check feature and target dimensions
        if len(X_train) == 0 or len(y_train) == 0:
            raise ValueError(
                "Training data contains no records."
            )

        if len(X_valid) == 0 or len(y_valid) == 0:
            raise ValueError(
                "Validation data contains no records."
            )

        if len(X_train) != len(y_train):
            raise ValueError(
                "Training features and target lengths do not match."
            )

        if len(X_valid) != len(y_valid):
            raise ValueError(
                "Validation features and target lengths do not match."
            )

        if X_train.shape[1] != X_valid.shape[1]:
            raise ValueError(
                "Training and validation feature counts do not match."
            )

        # Convert target values into numerical arrays
        y_train = np.asarray(y_train, dtype=float)
        y_valid = np.asarray(y_valid, dtype=float)

        # Check for invalid target values
        if not np.isfinite(y_train).all():
            raise ValueError(
                "Training target contains missing or infinite values."
            )

        if not np.isfinite(y_valid).all():
            raise ValueError(
                "Validation target contains missing or infinite values."
            )

        if np.any(y_train <= 0) or np.any(y_valid <= 0):
            raise ValueError(
                "Box-Cox transformation requires positive target values."
            )

        # Check feature values
        if hasattr(X_train, "isna"):
            if X_train.isna().any().any():
                raise ValueError(
                    "Training features contain missing values."
                )

        if hasattr(X_valid, "isna"):
            if X_valid.isna().any().any():
                raise ValueError(
                    "Validation features contain missing values."
                )

        if not np.isfinite(np.asarray(X_train, dtype=float)).all():
            raise ValueError(
                "Training features contain non-finite values."
            )

        if not np.isfinite(np.asarray(X_valid, dtype=float)).all():
            raise ValueError(
                "Validation features contain non-finite values."
            )

        # Apply Box-Cox transformation to training target
        y_train_transformed, boxcox_lambda = boxcox(y_train)

        # Transform validation target using the same lambda
        y_valid_transformed = boxcox(
            y_valid,
            lmbda=boxcox_lambda
        )

        logger.info("Box-Cox transformation completed successfully")

        # Initialize CatBoost model
        model = CatBoostRegressor(
            iterations=2000,
            learning_rate=0.03,
            depth=8,
            loss_function="RMSE",
            random_seed=42,
            early_stopping_rounds=100,
            verbose=200,
            allow_writing_files=False
        )

        # Train model
        model.fit(
            X_train,
            y_train_transformed,
            eval_set=(X_valid, y_valid_transformed),
            use_best_model=True
        )

        logger.info("CatBoost model training completed successfully")

        return model, boxcox_lambda

    except ValueError:
        logger.exception("Invalid data or values supplied for training")
        raise

    except TypeError:
        logger.exception("Incorrect data types supplied for training")
        raise

    except Exception:
        logger.exception("Unexpected error during model training")
        raise RuntimeError(
            "An unexpected error occurred during model training."
        ) from None
