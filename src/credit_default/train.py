
import pandas as pd
from src.credit_default.preprocessing import preprocess_customer_data
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer #Step 1: preprocessing tools
from sklearn.preprocessing import OneHotEncoder, StandardScaler #Step 1: preprocessing tools
from sklearn.pipeline import Pipeline # step 3: connect preprocessing pipeline to Logistic Regression
from sklearn.linear_model import LogisticRegression # step 3: connect preprocessing pipeline to Logistic Regression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)
# Model training script for credit card default prediction
# Evaluates predictions from the model
import joblib # saves the trained model to disk for future use


#Step 1: Import libraries and load the dataset
def main():

    # Load the original dataset
    df = pd.read_csv(
        "data/default of credit card clients.csv",
        skiprows=1
    )

    # Create engineered features
    df = preprocess_customer_data(df)

    # separate X and y
    # Define target
    y = df['default payment next month']

    # Define input features
    X = df.drop(columns=[
        'ID',
        'default payment next month'
    ])

    # Split the dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Identify categorical and numerical features
    categorical_features = [
        'SEX',
        'EDUCATION',
        'MARRIAGE'
    ]

    numerical_features = [
        column for column in X.columns
        if column not in categorical_features
    ]

    # Step 2: Create the preprocessing pipeline:
    # Preprocess categorical and numerical features
    preprocessor = ColumnTransformer(
        transformers=[
            ('categorical', OneHotEncoder(handle_unknown='ignore'), categorical_features),
            ('numerical', StandardScaler(), numerical_features)
        ]
    )

    # Step 3: Create the pipeline with Logistic Regression
    # Create logistic regression pipeline
    model = Pipeline(steps=[
        ('preprocessor', preprocessor), # processed features
        ('classifier', LogisticRegression( # Train the Logistic Regression model using processed features
            max_iter=1000,
            class_weight='balanced'
        ))
    ])

    # Train the model
    model.fit(X_train, y_train)

    # Predict using test data
    y_pred = model.predict(X_test)

    # Save trained model
    joblib.dump(model, "models/logistic_regression_model.joblib")
    print("Model saved successfully!")

    # Evaluate model performance(predictions):
    print("Accuracy:", accuracy_score(y_test, y_pred))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    print("Model training completed!")
    print("Categorical features:", len(categorical_features))
    print("Numerical features:", len(numerical_features))
    print("Training features:", X_train.shape)
    print("Testing features:", X_test.shape)
    print("Features shape:", X.shape)
    print("Target shape:", y.shape)

    # Get probability estimates for the positive class (Default = 1)
    y_probability = model.predict_proba(X_test)[:, 1]

    # Compare different classification thresholds
    for threshold in [0.50, 0.40, 0.30]:
        y_threshold_pred = (y_probability >= threshold).astype(int)

        print(f"\nResults for threshold {threshold:.2f}:")
        print("Confusion Matrix:")
        print(confusion_matrix(y_test, y_threshold_pred))

        print("Classification Report:")
        print(classification_report(
            y_test,
            y_threshold_pred,
            zero_division=0
        ))

    # model's most influential features using logistic regression coefficients:
    # Get feature names after preprocessing
    feature_names = model.named_steps["preprocessor"].get_feature_names_out()

    # Get logistic regression coefficients
    coefficients = model.named_steps["classifier"].coef_[0]

    # Create a DataFrame to organize the coefficients
    feature_importance = pd.DataFrame({
        "Feature": feature_names,
        "Coefficient": coefficients
    })

    # Sort by absolute coefficient value
    feature_importance["Absolute Coefficient"] = feature_importance["Coefficient"].abs()

    feature_importance = feature_importance.sort_values(
        by="Absolute Coefficient",
        ascending=False
    )

    print("\nTop 15 Features by Absolute Coefficient:")
    print(feature_importance.head(15).to_string(index=False))

    #Influencial Features testing:

    # Count customers in each education category
    print("\nEducation category counts:")
    print(df["EDUCATION"].value_counts().sort_index())

    # Count customers in each marriage category
    print("\nMarriage category counts:")
    print(df["MARRIAGE"].value_counts().sort_index())

    # Calculate default rate for each education category
    print("\nDefault rate by education:")
    print(df.groupby("EDUCATION")["default payment next month"].mean())

    # Calculate default rate for each marriage category
    print("\nDefault rate by marriage:")
    print(df.groupby("MARRIAGE")["default payment next month"].mean())

    

if __name__ == "__main__":
    main()
