# Cyber Threat Detection Delay Prediction

## Project Overview

This project focuses on predicting how many hours it may take for an organisation's security team to identify a cyber threat after the initial compromise.

The prediction is based on historical cyber incident data, threat characteristics, and the organisation's security infrastructure.

## Problem Statement

**Learning Detection Delays: A Predictive Framework for Cyber Threat Identification**

Given the characteristics of a cyberattack and an organisation's security infrastructure, predict the expected time required to detect the threat.

## Project Objective

To develop a machine learning model that estimates cyber threat detection delays and helps organisations understand how their security infrastructure relates to threat identification time.

## Project Workflow

1. Data Understanding
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Engineering and Feature Selection
5. Train, Validation and Test Split
6. Model Training
7. Model Evaluation
8. Model Improvement and Optimisation (Planned)

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git and GitHub

## Machine Learning Models

The following regression models have been trained:

- Linear Regression
- Decision Tree Regression

## Model Evaluation

The models were evaluated using the following metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R-squared (R²) Score

### Final Test Results

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 1173.40 | 1652.25 | 0.5666 |
| Decision Tree Regression | 954.25 | 2032.42 | 0.3442 |

Linear Regression achieved a higher R² score and lower RMSE, while Decision Tree Regression achieved a lower MAE.

## Project Structure

```text
Cyber_Threat_Detection/
│
├── Data/
│   ├── Raw/
│   └── processed/
│
├── notebooks/
│   ├── understanding_data.ipynb
│   ├── eda.ipynb
│   ├── feature_engineering.ipynb
│   └── model_training.ipynb
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Progress

- Data understanding completed.
- Exploratory data analysis completed.
- Data preprocessing completed.
- Feature engineering completed.
- Feature selection completed with 58 input features.
- Training, validation and testing split completed (70–15–15).
- Linear Regression and Decision Tree Regression models trained.
- Model evaluation completed.
- Model improvement and optimisation planned.

## Future Improvements

- Investigate the skewed target variable.
- Experiment with target transformation.
- Review feature relevance.
- Improve model performance through parameter optimisation.
- Compare updated results with the baseline models.

## Repository Branches

- `main` – Stable project version.
- `dev` – Development and ongoing modifications.
