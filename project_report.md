
# Student Pass/Fail Prediction Using Machine Learning

## 1. Project Objective
The objective is to develop a machine learning application that predicts
whether a student may pass or fail based on academic performance indicators.

## 2. Dataset and Preprocessing
The dataset contains 400 student records and 7 columns.
The target variable was created using final_score:
- 0 = Fail (final score below 40)
- 1 = Pass (final score 40 or above)

The model uses three features: study hours per week, attendance percentage,
and practice tests taken. Missing feature values are handled using median
imputation. The data was divided into 80% training and 20% testing sets.

## 3. Models and Evaluation
Two classification algorithms were compared:
- Logistic Regression
- Decision Tree (maximum depth = 5)

Selected model: Decision Tree

Accuracy: 0.850
Precision: 0.879
Recall: 0.935
F1 Score: 0.906

## 4. Confusion Matrix Results
Actual Fail predicted Fail: 10
Actual Fail predicted Pass: 8
Actual Pass predicted Fail: 4
Actual Pass predicted Pass: 58

## 5. Application
A Gradio web application was developed to accept student information
and display a Pass or Fail prediction using the saved machine learning model.

## 6. Limitations and Fairness Considerations
The dataset is limited in size and the model uses only three academic
features. Other factors affecting student performance are not included.
The dataset does not provide demographic attributes, so fairness across
different demographic groups could not be evaluated. Some input features
may indirectly reflect differences in students' circumstances.

The prediction is an estimate and should not be used as the sole basis
for academic decisions. The application is intended as a supportive
educational tool.

## 7. Conclusion
The project demonstrates the complete process of training, evaluating,
saving and deploying a machine learning classification model through
a Gradio application.
