# Credit Card Default Prediction

An educational machine learning project that predicts the likelihood of credit card default using customer financial and repayment information.

The project combines a **Python machine learning model**, a **FastAPI backend**, and a **React frontend** to create an interactive prediction application.

> **Disclaimer:** This project is for educational purposes only. It is not intended for real lending decisions or financial risk assessments.

## Project Overview

The application collects customer information, processes the input, and uses a trained machine learning model to estimate the probability of credit card default.

The prediction is presented as:
- Default or No Default
- Estimated default probability


## Technologies Used

- **Python** – Data analysis and machine learning
- **Pandas / NumPy** – Data processing
- **Scikit-learn** – Model training and evaluation
- **Matplotlib / Seaborn** – Data visualization
- **Joblib** – Model persistence
- **FastAPI** – Backend API
- **React** – Frontend interface
- **Vite** – Frontend development environment

## Dataset

This project uses the **Default of Credit Card Clients** dataset from the UCI Machine Learning Repository.

- **Source:** [UCI Machine Learning Repository – Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)
- **Creator:** I-Cheng Yeh
- **Year:** 2009
- **Records:** 30,000
- **Features:** 23
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### Dataset Citation

Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H.

## Machine Learning Approach

The project uses Logistic Regression to predict whether a customer will default.

The preprocessing and training pipeline includes:

1. Feature engineering.
2. One-hot encoding of categorical variables.
3. Standardization of numerical variables.
4. Stratified 80/20 training and testing split.
5. Logistic Regression with balanced class weights.
6. Model evaluation using classification metrics.

### Engineered Features

- `TOTAL_PAID_AMT`: Total payments across six months.
- `AVG_BILL_AMT`: Average bill amount across six months.
- `DELAYED_MONTHS`: Number of months with a positive repayment delay status.

## Model Evaluation

The current model produced the following results on the test split:

| Metric | Class 0 (No Default) | Class 1 (Default) |
|---|---:|---:|
| Precision | 0.87 | 0.47 |
| Recall | 0.82 | 0.56 |
| F1-score | 0.84 | 0.51 |

**Overall accuracy: 76.35%**

The model identifies approximately 56% of actual default cases at the default classification threshold of 0.50.

These results illustrate the challenges of predicting an imbalanced target variable.

Threshold comparisons were also explored to understand the trade-off between identifying more default cases and increasing false positive predictions.

## Application Architecture

- **Frontend:** React collects customer information and displays prediction results.
- **Backend:** FastAPI validates incoming data and provides the prediction endpoint.
- **Model:** Scikit-learn pipeline processes customer information and generates predictions.

## Application Architecture

The application uses a React frontend, FastAPI backend, and a trained
machine learning model to predict credit card default.

```mermaid
flowchart LR
    A[User] --> B[React Frontend]
    B -->|HTTP POST| C[FastAPI Backend]
    C --> D[ML Model]
    D --> C
    C -->|Prediction JSON| B
    B --> E[Display Prediction]
` ``` `

## Live Demo

The application is deployed on Render and can be accessed here:

- **Live Application (React):** https://credit-card-default-frontend.onrender.com
- **Backend API:** https://credit-card-default-api-zba4.onrender.com
- **API Documentation (FastAPI):** https://credit-card-default-api-zba4.onrender.com/docs

Note: The backend uses Render's free plan and may take a little time to start after a period of inactivity.

## Running the Project
### 1. Clone the repository

```bash
git clone https://github.com/mgcavero04/credit-card-default-prediction.git
cd credit-card-default-prediction
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the FastAPI backend

From the project root:

```bash
uvicorn api.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 4. Start the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local address displayed by Vite, usually:

`http://localhost:5173`

## Project Structure

```text
credit-card-default-prediction/
├── api/
│   └── main.py
├── data/
│   └── default of credit card clients.csv
├── frontend/
│   └── src/
│       └── App.jsx
├── models/
│   └── logistic_regression_model.joblib
├── notebooks/
│   └── credit_card_analysis.ipynb
├── src/
│   └── credit_default/
│       ├── preprocessing.py
│       ├── predictor.py
│       └── train.py
├── tests/
├── requirements.txt
└── README.md
```

## Limitations

- The model does not guarantee accurate predictions for individual customers.
- The dataset has an imbalanced target variable.
- False positive and false negative predictions remain possible.
- Predicted probabilities have not been independently calibrated.
- Threshold comparisons were exploratory and performed using the same test split.

## Future Improvements

This project demonstrates an end-to-end machine learning workflow, from data analysis and model training to API development and frontend integration.