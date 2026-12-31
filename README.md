
# Student Pass/Fail Prediction Using Machine Learning

## Project Overview
A machine learning application that predicts whether a student
may pass or fail using academic performance indicators.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Gradio
- Joblib
- Google Colab

## Models Compared
- Logistic Regression
- Decision Tree

## Selected Model
Decision Tree

## Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 0.850 |
| Precision | 0.879 |
| Recall | 0.935 |
| F1 Score | 0.906 |

## Input Features
- Study hours per week
- Attendance percentage
- Practice tests taken

## Running the Application

Install dependencies:

    pip install -r requirements.txt

Run the application:

    python app.py

## Limitations
The dataset is limited and uses only three academic features.
Demographic fairness could not be evaluated because demographic
data was unavailable.

Predictions are estimates and should not be the sole basis
for academic decisions.

## Author
AI & ML Student
