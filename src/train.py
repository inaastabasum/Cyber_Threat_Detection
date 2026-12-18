
from catboost import CatBoostRegressor
from scipy.stats import boxcox


def train_model(X_train, y_train, X_valid, y_valid):
    """
    Train a CatBoost regression model using
    Box-Cox transformed target values.
    """

    # Apply Box-Cox transformation to training target
    y_train_transformed, boxcox_lambda = boxcox(y_train)

    # Transform validation target using the same lambda
    y_valid_transformed = boxcox(
        y_valid,
        lmbda=boxcox_lambda
    )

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

    return model, boxcox_lambda
