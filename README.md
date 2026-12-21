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
10. Model Deployment and API Development
11. Frontend Development and API Integration

## Tools and Technologies

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualisation:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, CatBoost
- **Data Transformation:** SciPy
- **Development Environment:** Jupyter Notebook, VS Code
- **Frontend Development:** Streamlit
- **API Development:** FastAPI, Pydantic
- **API Server:** Uvicorn
- **Model Serialization:** Pickle
- **Version Control:** Git and GitHub

## Dataset Overview

- **Total Records:** 87,021
- **Input Features:** 60
- **Target Variable:** `time_to_detection_hours`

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

The Box-Cox CatBoost Regressor was selected as the final model based on its overall performance across the evaluated metrics.

The selected model achieved an R² score of **0.6669** on the test dataset, indicating that it explains approximately 66.69% of the variation in detection delays.

### Understanding Model Performance

Predicting cyber threat detection delays is challenging due to the variability and distribution of the target variable.

Some characteristics of the dataset that influence the modelling task include:

- **Skewed Target Distribution:** Detection times have a strong right-skewed distribution, with a relatively small number of incidents having very long detection delays.
- **Wide Range of Detection Times:** The target variable ranges from 0.1 to 8,760 hours, creating substantial variation between observations.
- **Complex Relationships:** Detection delays depend on multiple interacting factors, including threat characteristics, security infrastructure, monitoring coverage, and organisational security maturity.

These characteristics provide important context for interpreting the model's evaluation results. Although the model demonstrates meaningful predictive performance, the evaluation metrics also highlight the difficulty of estimating detection delays accurately across incidents with highly varying durations.

### Baseline Model Results

| Model | MAE (hours) | RMSE (hours) | R² Score |
|---|---:|---:|---:|
| Linear Regression | 1173.40 | 1652.25 | 0.5666 |
| Decision Tree Regression | 954.25 | 2032.42 | 0.3442 |

The final selected model improved upon the baseline results, particularly in terms of MAE, RMSE, and R² score.

## Model Deployment

The deployment stage converts the trained machine learning model into a reusable prediction application.

### Backend Development

The backend is developed using:

- **Pickle:** Saving and loading the trained CatBoost model and its Box-Cox parameter.
- **FastAPI:** Creating the prediction API.
- **Pydantic:** Defining and validating prediction input data.
- **Uvicorn:** Running the API server.

The backend includes separate Python modules for preprocessing, training, evaluation, and prediction.

### Frontend Development

The frontend is developed using **Streamlit** with a dark-themed interface.

It includes:

- Home page and prediction navigation.
- A four-step input form.
- Dropdowns for predefined categorical values.
- Numerical input fields with applicable range restrictions.
- Input review before submitting a prediction.
- Integration with the FastAPI prediction endpoint.
- Result page displaying estimated detection delay in hours and days.
- Error messages for API connection failures, timeouts, and unsuccessful requests.

The frontend communicates with the backend through the `/predict` endpoint.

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
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── app/
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Completion Status

- Data understanding and exploratory data analysis completed.
- Data preprocessing, feature engineering, and feature selection completed.
- Train, validation and test split completed (70–15–15).
- Baseline models trained and evaluated.
- Model experimentation and hyperparameter tuning completed.
- Box-Cox target transformation applied.
- CatBoost selected as the final model.
- Final model evaluation completed.
- Trained model and associated parameters saved using Pickle.
- Model loading and sample prediction tested successfully.
- Input preprocessing implemented and verified against all 60 model features using a reconstructed sample.
- FastAPI prediction endpoint implemented and tested successfully.
- Pydantic input schema and numerical and categorical validation implemented.
- Streamlit frontend developed with a four-step input form and prediction result page.
- Frontend integrated with the FastAPI prediction endpoint.
- Input validation and error handling implemented across the application.
- Project files organised and version-controlled using Git and GitHub.

## Repository Branches

- `main` – Stable project version.
- `dev` – Development and project updates.

---

**Note:** This project demonstrates the application of machine learning in estimating cyber threat detection delays using historical incident data and organisational security characteristics. The model provides data-driven estimates that support the understanding of factors influencing threat detection time.