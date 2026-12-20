
from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict # Validation library that FastAPI uses to validate request data. BaseModel is the base class for creating data models, Field is used to define and validate individual fields, and ConfigDict allows you to configure model behavior.
import pandas as pd
from src.credit_default.predictor import predict_customer
from fastapi.middleware.cors import CORSMiddleware

# Create the prediction endpoint
app = FastAPI(
    title="Credit Card Default Prediction API",
    description="An educational machine learning project that estimates credit card default risk. Not intended for real lending decisions.",
    version="1.0.0"
)

app.add_middleware( # Configure CORS in FastAPI
    CORSMiddleware,
    allow_origins=["http://localhost:5173","https://credit-card-default-api-zba4.onrender.com/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CustomerData(BaseModel):
    model_config = ConfigDict(extra="forbid") # tells pydantic to reject additional fields that aren't defined in CustomerData

    LIMIT_BAL: float = Field(gt=0)
    SEX: int = Field(ge=1, le=2)
    EDUCATION: int = Field(ge=0, le=6)
    MARRIAGE: int = Field(ge=0, le=3)
    AGE: int = Field(ge=21, le=79)

    PAY_0: int = Field(ge=-2, le=8)
    PAY_2: int = Field(ge=-2, le=8)
    PAY_3: int = Field(ge=-2, le=8)
    PAY_4: int = Field(ge=-2, le=8)
    PAY_5: int = Field(ge=-2, le=8)
    PAY_6: int = Field(ge=-2, le=8)

    BILL_AMT1: float
    BILL_AMT2: float
    BILL_AMT3: float
    BILL_AMT4: float
    BILL_AMT5: float
    BILL_AMT6: float

    PAY_AMT1: float = Field(ge=0)
    PAY_AMT2: float = Field(ge=0)
    PAY_AMT3: float = Field(ge=0)
    PAY_AMT4: float = Field(ge=0)
    PAY_AMT5: float = Field(ge=0)
    PAY_AMT6: float = Field(ge=0)


@app.get("/")
def home():
    return {"message": "Credit Card Default Prediction API"}


# Connect FastAPI to your prediction function:
@app.post("/predict") # creates an endpoint that accepts POST requests.
def predict(customer: CustomerData):
    customer_data = pd.DataFrame([customer.model_dump()]) # converts the dictionary into a one-row DataFrame. Converts the Pydantic object into a Python dictionary
    result = predict_customer(customer_data) # calls your saved ML model.
    return result
