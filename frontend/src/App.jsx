
import { useState } from "react";
import "./App.css";

/**
 * Main component where we'll build the interface.
 */
function App() {
  // Creates a place for React to store the API response.
  const [predictionResult, setPredictionResult] = useState(null);

  // Tracks whether a prediction is currently being calculated.
  const [isLoading, setIsLoading] = useState(false);

  // Stores error messages that we want to display to the user.
  const [errorMessage, setErrorMessage] = useState("");

  // Function that runs when the user submits the form.
  async function handleSubmit(event) {
    event.preventDefault(); // Prevents the browser from refreshing the page.

    setIsLoading(true); // Shows the loading message.
    setErrorMessage(""); // Clears any previous error.
    setPredictionResult(null); // Clears the previous prediction.

    // Collects the values entered by the user.
    const formData = new FormData(event.target);

    // Converts the form data into a JavaScript object.
    const customerData = Object.fromEntries(formData.entries());

    // Converts the form values from strings into numbers.
    Object.keys(customerData).forEach((key) => {
      customerData[key] = Number(customerData[key]);
    });

    try {
      // Connects React to FastAPI and sends customer data to the backend.
      //const response = await fetch("http://127.0.0.1:8000/predict", { --->localhost version
      const response = await fetch(`${import.meta.env.VITE_API_URL}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json", // Tells the API we're sending JSON.
        },
        body: JSON.stringify(customerData), // Converts JavaScript data into JSON.
      });

      // Reads the response returned by FastAPI.
      const result = await response.json();

      // Checks whether the API returned an error.
      if (!response.ok) {
        setErrorMessage(
          result.detail?.[0]?.msg ||
            "Something went wrong. Please check your input."
        );
        return;
      }

      // Saves the prediction returned by FastAPI in React state.
      setPredictionResult(result);

    } catch (error) {
      // Displays an error if React cannot connect to the API.
      console.error("Connection Error:", error);
      setErrorMessage("Unable to connect to the prediction server.");

    } finally {
      // Runs whether the request succeeds or fails.
      setIsLoading(false);
    }
  }

  // Describes what appears on the webpage.
  return (
    <div className="app-container">

      {/* Page heading and introduction */}
      <header className="page-header">
        <h1>Credit Card Default Prediction</h1>
        <p>
          Enter customer information to estimate credit card default risk.
        </p>
      </header>

      {/* Form that collects the original customer information */}
      <form onSubmit={handleSubmit} className="prediction-form">

        
{/* Personal Information */}
<section className="form-section personal-section">
  <h2>Personal Information</h2>

  <div className="form-grid personal-grid">
    <div className="form-group">
      <label>Age</label>
      <input type="number" name="AGE" min="21" max="79" required />
      <small>Age must be between 21 and 79.</small>
    </div>

    <div className="form-group">
      <label>Sex</label>
      <select name="SEX" required>
        <option value="1">Male</option>
        <option value="2">Female</option>
      </select>
    </div>

    <div className="form-group">
      <label>Education</label>
      <select name="EDUCATION" required>
        <option value="1">Graduate School</option>
        <option value="2">University</option>
        <option value="3">High School</option>
        <option value="4">Other</option>
        <option value="0">Unknown</option>
        <option value="5">Unknown</option>
        <option value="6">Unknown</option>
      </select>
    </div>

    <div className="form-group">
      <label>Marriage</label>
      <select name="MARRIAGE" required>
        <option value="1">Married</option>
        <option value="2">Single</option>
        <option value="3">Other</option>
        <option value="0">Unknown</option>
      </select>
    </div>

    <div className="form-group">
      <label>Credit Limit</label>
      <input
        type="number"
        name="LIMIT_BAL"
        min="1"
        step="any"
        required
      />
    </div>
  </div>
</section>

{/* Monthly Bills */}
<section className="form-section">
  <h2>Monthly Bills</h2>

  <div className="form-grid">
    {[1, 2, 3, 4, 5, 6].map((month) => (
      <div className="form-group" key={month}>
        <label>Bill Amount - Month {month}</label>
        <input
          type="number"
          name={`BILL_AMT${month}`}
          step="any"
          required
        />
      </div>
    ))}
  </div>
</section>

{/* Monthly Payments */}
<section className="form-section">
  <h2>Monthly Payments</h2>

  <div className="form-grid">
    {[1, 2, 3, 4, 5, 6].map((month) => (
      <div className="form-group" key={month}>
        <label>Payment Amount - Month {month}</label>
        <input
          type="number"
          name={`PAY_AMT${month}`}
          min="0"
          step="any"
          required
        />
      </div>
    ))}
  </div>
</section>

{/* Repayment History */}
<section className="form-section repayment-section">
  <h2>Repayment History</h2>

  <p className="section-description">
    Enter repayment status for each month.
    -1 = Paid duly; 1–8 = Number of months delayed.
    -2 and 0 are other recorded dataset categories.
  </p>

  <div className="form-grid repayment-grid">
    {[
      ["PAY_0", "Most Recent Month"],
      ["PAY_2", "2 Months Ago"],
      ["PAY_3", "3 Months Ago"],
      ["PAY_4", "4 Months Ago"],
      ["PAY_5", "5 Months Ago"],
      ["PAY_6", "6 Months Ago"],
    ].map(([name, label]) => (
      <div className="form-group" key={name}>
        <label>{label}</label>
        <input
          type="number"
          name={name}
          min="-2"
          max="8"
          required
        />
      </div>
    ))}
  </div>
</section>

        {/* Button that submits the customer information to FastAPI */}
        <button
          type="submit"
          className="predict-button"
          disabled={isLoading}
        >
          {isLoading ? "Calculating..." : "Predict Default Risk"}
        </button>

      </form>

      {/* 
        Conditional rendering:
        The error section appears only when errorMessage contains a value.
      */}
      {errorMessage && (
        <div className="error-message">
          <h2>Error</h2>
          <p>{errorMessage}</p>
        </div>
      )}

      {/* 
        The prediction section appears only after FastAPI returns a result.
      */}
      {predictionResult && (
        <section className="prediction-result">
          <h2>Prediction Result</h2>

          <p>
            Prediction:{" "}
            {predictionResult.prediction === 1 ? (
              <>
                <strong>Default</strong> predicted
              </>
            ) : (
              <>
                No <strong>Default</strong> predicted
              </>
            )}
          </p>

          <p>
            Default Probability:{" "}
            <strong>
              {(predictionResult.default_probability * 100).toFixed(2)}%
            </strong>
          </p>

          <p className="result-disclaimer">
            This probability is an estimate generated by a machine learning
            model. It does not guarantee that a customer will or will not
            default.
          </p>
        </section>
      )}

      {/* Educational project disclaimer */}
      <footer className="page-footer">
        <p>
          Educational machine learning project. Not intended for real lending
          decisions.
        </p>
      </footer>

    </div>
  );
}

export default App; // Allows other files to use this component.
