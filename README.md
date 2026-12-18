# Cyber Threat Detection Delay Prediction

## Project Overview

This project focuses on predicting the expected time, in hours, between an initial cyber compromise and the moment an organisation's security team first identifies the threat.

The prediction is based on historical cyber incident data, attack characteristics, and the organisation's security infrastructure.

The project uses machine learning regression techniques to estimate detection delays and understand the factors associated with faster or slower threat identification.

## Problem Statement

**Learning Detection Delays: A Predictive Framework for Cyber Threat Identification**

Given the characteristics of a cyberattack and an organisation's security infrastructure, predict the expected time required for the security team to detect the threat.

## Project Objective

To develop a machine learning model that estimates cyber threat detection delays and helps organisations understand how their security infrastructure and threat characteristics relate to detection time.

## Project Workflow

1. Data Understanding
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Engineering and Feature Selection
5. Train, Validation and Test Split
6. Baseline Model Training
7. Model Evaluation
8. Model Experimentation and Improvement
9. Final Model Selection
10. Model Deployment (In Progress)

## Tools and Technologies

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualisation:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, CatBoost
- **Data Transformation:** SciPy
- **Development Environment:** Jupyter Notebook, VS Code
- **API Development:** FastAPI, Pydantic
- **API Server:** Uvicorn
- **Version Control:** Git and GitHub

## Dataset Overview

- Total records: 87,021
- Input features: 60
- Target variable: `time_to_detection_hours`

The target variable represents the elapsed time, in hours, between the initial compromise and the first identification of the threat.

## Machine Learning Models

### Baseline Models

The initial regression models included:

- Linear Regression
- Decision Tree Regression

### Model Experimentation

Further experiments were conducted using:

- CatBoost Regression
- Target transformation using Box-Cox
- Feature selection and feature group analysis
- Hyperparameter tuning
- Alternative regression approaches and model comparisons

### Final Selected Model

**Box-Cox Transformed CatBoost Regressor**

The Box-Cox transformation was applied to the target variable to address its skewed distribution. Predictions are converted back to the original hours scale before being returned.

## Model Evaluation

The models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Median Absolute Error (MedAE)
- R-squared (R²) Score
- Symmetric Mean Absolute Percentage Error (sMAPE)

### Final Test Results

| Model | MAE (hours) | RMSE (hours) | R² Score |
|---|---:|---:|---:|
| Box-Cox CatBoost | 648.25 | 1448.49 | 0.6669 |
| Combined Group Model | 726.50 | 1448.65 | 0.6668 |

The Box-Cox CatBoost model was selected based on its overall test performance across the evaluated metrics.

### Baseline Model Results

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 1173.40 | 1652.25 | 0.5666 |
| Decision Tree Regression | 954.25 | 2032.42 | 0.3442 |

The final selected model improved upon the baseline results.

## Model Deployment

The deployment stage is currently in progress.

The planned application uses:

- **Pickle:** Saving and loading the trained CatBoost model and its Box-Cox parameter.
- **FastAPI:** Creating the prediction API.
- **Pydantic:** Defining and validating prediction input data.
- **Uvicorn:** Running the API server.

The application will accept organisation and threat-related input features and return an estimated detection delay in hours.

## Project Structure

```text
Cyber_Threat_Detection/
│
├── Data/
│   ├── Raw/
│   └── processed/
│
├── Models/
│   └── boxcox_catboost.pkl
│
├── notebooks/
│   ├── data_understanding.ipynb
│   ├── eda.ipynb
│   ├── feature_engineering.ipynb
│   ├── model_training.ipynb
│   ├── model_experiment.ipynb
│   ├── model_trial.ipynb
│   ├── model_test.ipynb
│   └── model_deployment.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── app/
│   └── main.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Progress

- Data understanding completed.
- Exploratory data analysis completed.
- Data preprocessing completed.
- Feature engineering and feature selection completed.
- Train, validation and test split completed (70–15–15).
- Baseline Linear Regression and Decision Tree models trained and evaluated.
- Additional model experimentation and hyperparameter tuning completed.
- Box-Cox target transformation applied.
- CatBoost selected as the final model.
- Final model evaluation completed.
- Trained model and associated parameters saved using Pickle.
- Model loading and sample prediction tested successfully.
- Deployment modules and FastAPI application structure created.
- API implementation and testing in progress.

## Future Improvements

- Complete API input validation and prediction endpoint implementation.
- Test the API using FastAPI Swagger documentation.
- Improve the application interface and usability.
- Document deployment instructions and final project results.

## Repository Branches

- `main` – Stable project version.
- `dev` – Development and ongoing modifications.

---

Note: This project demonstrates the application of machine learning in estimating cyber threat detection delays using historical incident data and organisational security characteristics. The model provides data-driven estimates that can support the understanding of factors influencing threat detection time.