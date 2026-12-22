# Cyber Threat Detection Delay Prediction

## Overview

Cyber Threat Detection Delay Prediction is an application that estimates how many hours it may take for an organisation's security team to identify a cyber threat after an initial compromise.

The application uses information about the cyber threat and the organisation's security infrastructure to generate an estimated detection delay.

It helps users understand how different threat characteristics and organisational security conditions relate to the time required to identify a cyber threat.

## How to Use the Application

The application provides a simple, step-by-step interface for generating a prediction.

1. **Start a Prediction:** Open the application and select the option to begin a new prediction.
2. **Enter Threat Details:** Provide information about the cyber threat, including its type, access method, sophistication, and other relevant characteristics.
3. **Enter Organisation Details:** Provide information about the organisation, its size, sector, and security infrastructure.
4. **Review the Information:** Check the entered details before submitting the prediction.
5. **View the Result:** The application displays the estimated cyber threat detection delay in hours and days.

## Information Required

To generate a prediction, users provide information from the following categories:

- **Threat Characteristics:** Threat type, attack sophistication, initial access method, stealth-related information, and other threat details.
- **Organisation Details:** Organisation size, industry sector, security operations structure, and security team information.
- **Security Infrastructure:** Security monitoring tools, network protection, monitoring coverage, and other security-related details.

The application provides predefined options for categorical information and numerical fields for relevant values.

## Application Features

- User-friendly home page and navigation.
- Step-by-step prediction form.
- Predefined dropdown options for categorical information.
- Numerical input fields with applicable value restrictions.
- Review of entered information before submission.
- Estimated detection delay displayed in hours and days.
- Error messages to help users understand when a prediction request cannot be completed.

## Tools and Technologies

The application was developed using the following technologies:

- **Python:** Primary programming language.
- **Machine Learning:** CatBoost and Scikit-learn for predictive modelling.
- **Data Handling:** Pandas and NumPy.
- **Data Visualisation:** Matplotlib and Seaborn.
- **Streamlit:** User interface for entering information and viewing predictions.
- **FastAPI:** Supports communication between the application interface and prediction service.
- **SciPy:** Used for statistical data transformation.
- **Git and GitHub:** Project version control and repository management.

## Expected Output

After submitting the required information, the application generates an estimated cyber threat detection delay.

The result is presented in:

- **Hours:** Estimated time between the initial compromise and the first identification of the threat.
- **Days:** The corresponding estimated duration in days.

The prediction is based on the information provided by the user and patterns learned from historical cyber incident data.

## Conclusion

Cyber Threat Detection Delay Prediction provides a straightforward way to estimate the time required to identify a cyber threat based on threat characteristics and organisational security information.

By presenting the estimated detection delay in an accessible format, the application helps users understand the relationship between cyber threat characteristics, organisational security infrastructure, and threat identification time.