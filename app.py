import os
import gradio as gr
import joblib
import pandas as pd

# Load the trained machine learning model
model = joblib.load("pass_fail_model.joblib")


# Prediction function
def predict_result(study_hours, attendance, practice_tests):

    if study_hours is None or attendance is None or practice_tests is None:
        return "Please enter all three values."

    if not (0 <= study_hours <= 100):
        return "Study hours must be between 0 and 100."

    if not (0 <= attendance <= 100):
        return "Attendance must be between 0 and 100."

    if not (0 <= practice_tests <= 100):
        return "Practice tests must be between 0 and 100."

    if not float(practice_tests).is_integer():
        return "Practice tests must be a whole number."

    # Prepare input in the same feature order used during training
    input_data = pd.DataFrame([{
        "study_hours_per_week": float(study_hours),
        "attendance_pct": float(attendance),
        "practice_tests_taken": int(practice_tests)
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        return "PASS - The model predicts that the student may pass."
    else:
        return "FAIL - The model predicts that the student may fail."


# Create Gradio interface
demo = gr.Interface(
    fn=predict_result,
    inputs=[
        gr.Number(label="Study Hours per Week", value=10),
        gr.Number(label="Attendance Percentage", value=75),
        gr.Number(label="Practice Tests Taken", value=5)
    ],
    outputs=gr.Textbox(label="Prediction Result"),
    title="Student Pass/Fail Prediction",
    description="""
    This application uses Machine Learning to predict student performance.

    Enter study hours, attendance percentage and practice tests taken.

    Note: Predictions are estimates, not guaranteed academic results.
    This model uses a limited dataset and should not be the only
    basis for academic decisions.
    """,
    examples=[
        [10, 75, 5],
        [2, 30, 1],
        [20, 95, 10]
    ]
)

# Generate a temporary public link
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    demo.launch(
        server_name="0.0.0.0",
        server_port=port,
        share=False
    )
