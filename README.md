# Credit Card Default Prediction

An end-to-end full-stack machine learning web application that predicts credit card default risk using customer financial and repayment data. Built with a **Python (FastAPI)** REST API, a **Scikit-learn** classification pipeline, automated **Pytest** validation, and a **React** frontend.

🚀 **[Live Web App (React)](https://credit-card-default-frontend.onrender.com)** | ⚙️ **[Interactive API Docs (FastAPI)](https://credit-card-default-api-zba4.onrender.com/docs)**  
*(Note: Hosted on Render's free tier—please allow ~30–45 seconds for the backend server to wake up on your first request.)*

> **Disclaimer:** This project is for portfolio and demonstration purposes only and is not intended for real lending or financial risk decisions.


## Project Overview

The application collects customer information, processes the input, and uses a trained machine learning model to estimate the probability of credit card default.

The prediction is presented as:
- Default or No Default
- Estimated default probability


## Technologies Used
* **Backend & API:** Python, FastAPI, Uvicorn, Pydantic
* **Machine Learning & Data:** Scikit-learn, Pandas, NumPy, Joblib
* **Testing:** Pytest
* **Frontend:** React, Vite, JavaScript
* **Deployment:** Render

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

## System Architecture
The React frontend collects customer financial inputs and sends an HTTP POST request to the FastAPI backend. FastAPI validates the payload using Pydantic schemas, runs the data through the serialized Scikit-learn preprocessing and Logistic Regression pipeline, and returns the classification and probability score as JSON.

```mermaid
flowchart LR
    A[User] --> B[React Frontend]
    B -->|HTTP POST / JSON| C[FastAPI Backend]
    C --->|&nbsp;&nbsp;Pydantic Validation&nbsp;&nbsp;| D[Scikit-learn Pipeline]
    D -->|Prediction & Probability| C
    C -->|JSON Response| B
    B --> E[Risk Assessment UI]
```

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

### 5. Run Automated Tests
From the project root:
```bash
pytest
```

## Future Improvements
* **TypeScript Migration:** Convert the React frontend (`App.jsx`) to TypeScript (`.tsx`) for end-to-end type safety matching Pydantic backend schemas.
* **Containerization:** Add a `Dockerfile` and `docker-compose.yml` to streamline multi-container deployment.
* **CI/CD Pipeline:** Configure GitHub Actions to automatically run `pytest` on every pull request.


This project demonstrates an end-to-end machine learning workflow, from data analysis and model training to API development and frontend integration.