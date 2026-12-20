import joblib
import pandas as pd
from src.credit_default.preprocessing import preprocess_customer_data

#Step 1: Create the prediction function
def load_model():
    model = joblib.load("models/logistic_regression_model.joblib")
    return model


# Load the model once for future predictions
model = load_model()


#Step 2: Create the prediction function
def predict_customer(data):
    # Calculate engineered features
    data = preprocess_customer_data(data)

    # Select the features expected by the model
    expected_features = [
        'LIMIT_BAL', 'SEX', 'EDUCATION', 'MARRIAGE', 'AGE',
        'PAY_0', 'PAY_2', 'PAY_3', 'PAY_4', 'PAY_5', 'PAY_6',
        'BILL_AMT1', 'BILL_AMT2', 'BILL_AMT3',
        'BILL_AMT4', 'BILL_AMT5', 'BILL_AMT6',
        'PAY_AMT1', 'PAY_AMT2', 'PAY_AMT3',
        'PAY_AMT4', 'PAY_AMT5', 'PAY_AMT6',
        'TOTAL_PAID_AMT', 'AVG_BILL_AMT', 'DELAYED_MONTHS'
    ]

    data = data[expected_features]

    # Generate prediction
    prediction = model.predict(data)

    # Get estimated default probability
    probability = model.predict_proba(data)[:, 1]

    return {
        "prediction": int(prediction[0]),
        "default_probability": float(probability[0])
    }
