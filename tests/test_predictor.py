import pandas as pd
from src.credit_default.predictor import predict_customer

def test_predict_customer():
    df = pd.read_csv(
        "data/default of credit card clients.csv",
        skiprows=1
    )
    customer = df.drop(
        columns=['ID', 'default payment next month']
    ).iloc[[0]]
    result = predict_customer(customer)
    assert result["prediction"] in [0, 1]
    assert 0 <= result["default_probability"] <= 1