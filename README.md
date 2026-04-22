# COVID-19 Patient Symptoms Diagnosis

## Description
This project is a machine learning-based web application for predicting COVID-19 diagnosis based on patient symptoms and demographic information. It uses a trained Random Forest model to classify patients as COVID-19 positive or negative.

## Features
- Web-based interface for inputting patient symptoms
- Machine learning prediction using Random Forest classifier
- Handles various symptoms including dry cough, sore throat, fatigue, headache, shortness of breath, loss of smell/taste, chest pain, etc.
- Considers patient demographics like age, gender, comorbidity, travel history, and contact with patients

## Installation
1. Clone or download the repository.
2. Navigate to the project directory.
3. Install the required dependencies:
   `
   pip install -r requirements.txt
   `
4. Ensure the trained model file model/model.pkl is present in the model/ directory.

## Usage
1. Run the Flask application:
   `
   python app.py
   `
2. Open your web browser and go to http://localhost:5000.
3. Fill in the patient information and symptoms in the form.
4. Click "Predict" to get the diagnosis result.

## Dataset
The model is trained on a dataset containing patient symptoms and COVID-19 test results. The dataset includes features such as:
- Patient ID
- Age
- Gender
- Symptoms (dry cough, sore throat, fatigue, etc.)
- Body temperature
- Comorbidity
- Travel history
- Contact with patients
- Chest pain
- COVID result (target variable)

The dataset was preprocessed to handle missing values, encode categorical variables, and balance the classes using oversampling.

## Model
- **Algorithm**: Random Forest Classifier
- **Training**: The model was trained on oversampled data to handle class imbalance.
- **Features**: 15 features including patient demographics and symptoms.
- **Evaluation**: Achieved high accuracy on test data (specific metrics can be found in the Jupyter notebook).

## Technologies Used
- Python
- Flask (web framework)
- Scikit-learn (machine learning)
- Joblib (model serialization)
- Pandas, NumPy (data manipulation)
- Matplotlib, Seaborn (data visualization)
- HTML/CSS (frontend)

## Project Structure
`
Covid19ML/
    -- app.py                 # Flask application
    -- covid19(K).ipynb       # Jupyter notebook for data analysis and model training
    -- requirements.txt       # Python dependencies
    -- model/
       -- model.pkl          # Trained Random Forest model
    -- static/
      -- css/
         -- style.css      # CSS styles
   -- templates/
         -- index.html         # Main form page
         -- result.html        # Result display page
   -- README.md              # This file
`

## Contributing
Feel free to contribute by improving the model, adding more features, or enhancing the UI.

## License
This project is open-source. Please check for any specific licensing requirements.
