from flask import Flask, render_template, request
import numpy as np
import joblib
from tensorflow.keras.models import load_model

app = Flask(__name__)

# -----------------------------
# Load Saved Files
# -----------------------------
model = load_model("cc_model.keras")

scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

gender_encoder = joblib.load("gender_encoder.pkl")
job_encoder = joblib.load("job_encoder.pkl")


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/predict', methods=['POST'])
def predict():

    form = request.form

    cc_number = form['cc_num']
    job_name = form['job']
    gender = form['gender']

    # Encode Gender
    gender_value = gender_encoder.transform([gender])[0]

    # Encode Job
    try:
        job_value = job_encoder.transform([job_name])[0]
    except:
        job_value = 0

    # Base Input
    input_dict = {

        'cc_num': float(cc_number),
        'amt': float(form['amt']),
        'gender': gender_value,
        'city_pop': int(form['city_pop']),
        'job': job_value,
        'trans_hour': int(form['trans_hour']),
        'trans_day': int(form['trans_day']),
        'trans_month': int(form['trans_month'])
    }

    # All category columns = 0
    for col in columns:
        if col.startswith("category_"):
            input_dict[col] = 0

    # Selected category =1
    category = "category_" + form["category"]

    if category in input_dict:
        input_dict[category] = 1

    # Arrange columns in training order
    final_input = [input_dict.get(col, 0) for col in columns]

    final_input = np.array(final_input).reshape(1, -1)

    # Scale
    final_input = scaler.transform(final_input)

    # Prediction
    probability = float(model.predict(final_input)[0][0])

    prediction = 1 if probability >= 0.5 else 0

    if prediction == 1:
        result = "⚠️ Fraudulent Transaction Detected!"
    else:
        result = "✅ Transaction is Safe."

    return render_template(

        "result.html",

        result=result,
        probability=round(probability*100,2),
        cc_number=cc_number,
        job=job_name

    )


if __name__ == "__main__":
    app.run(debug=True)