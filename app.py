from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model (trained with all features)
model = joblib.load("model/model.pkl")

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect inputs in the EXACT order the model was trained on
        # Model expects: ['patient_id','age','gender','dry_cough','sore_throat','fatigue','headache','shortness_of_breath','loss_of_smell','loss_of_taste','body_temperature','comorbidity','travel_history','contact_with_patient','chest_pain']
        
        patient_id = 1  # dummy patient ID
        age = int(request.form['age'])
        gender = int(request.form['gender'])  # 1=Male, 0=Female
        dry_cough = int(request.form['dry_cough'])
        sore_throat = int(request.form['sore_throat'])
        fatigue = int(request.form['fatigue'])
        headache = int(request.form['headache'])
        shortness_of_breath = int(request.form['shortness_of_breath'])
        loss_of_smell = int(request.form['loss_of_smell'])
        loss_of_taste = int(request.form['loss_of_taste'])
        body_temperature = float(request.form['body_temperature'])
        comorbidity = int(request.form['comorbidity'])
        travel_history = int(request.form['travel_history'])
        contact_with_patient = int(request.form['contact_with_patient'])
        chest_pain = int(request.form['chest_pain'])

        # Create feature array in the exact order used during training
        features = np.array([[patient_id, age, gender, dry_cough, sore_throat, fatigue, 
                            headache, shortness_of_breath, loss_of_smell, loss_of_taste, 
                            body_temperature, comorbidity, travel_history, contact_with_patient, chest_pain]])

        prediction = model.predict(features)

        result = "COVID Positive 😷" if prediction[0] == 1 else "COVID Negative 😊"

        return render_template('result.html', prediction=result)

    except Exception as e:
        return f"Error: {e}"


if __name__ == '__main__':
    app.run(debug=True)