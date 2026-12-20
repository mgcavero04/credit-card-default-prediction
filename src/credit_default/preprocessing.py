import pandas as pd

def calculate_total_paid(data):
    paid_columns = [
        'PAY_AMT1',
        'PAY_AMT2',
        'PAY_AMT3',
        'PAY_AMT4',
        'PAY_AMT5',
        'PAY_AMT6'
    ]
    data['TOTAL_PAID_AMT'] = data[paid_columns].sum(axis=1)
    return data
#Calculate average bill amount
def calculate_average_bill(data):
    bill_columns = [
        'BILL_AMT1',
        'BILL_AMT2',
        'BILL_AMT3',
        'BILL_AMT4',
        'BILL_AMT5',
        'BILL_AMT6'
    ]
    data['AVG_BILL_AMT'] = data[bill_columns].mean(axis=1)
    return data
def calculate_delayed_months(data):
    repay_columns = [
        'PAY_0',
        'PAY_2',
        'PAY_3',
        'PAY_4',
        'PAY_5',
        'PAY_6'
    ]
    data['DELAYED_MONTHS'] = (data[repay_columns] > 0).sum(axis=1)
    return data

def preprocess_customer_data(data):
    data = calculate_total_paid(data)
    data = calculate_average_bill(data)
    data = calculate_delayed_months(data)

    return data