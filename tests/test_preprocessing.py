import pandas as pd
from src.credit_default.preprocessing import preprocess_customer_data
# Test with real customer records
# Load the original dataset
df = pd.read_csv(
    "data/default of credit card clients.csv",
    skiprows=1
)
# Select the first 5 customers
sample_data = df.head(5).copy()
# Apply our preprocessing function
result = preprocess_customer_data(sample_data)
# Display the original and engineered features
print(result[[
    'ID',
    'TOTAL_PAID_AMT',
    'AVG_BILL_AMT',
    'DELAYED_MONTHS'
]])

