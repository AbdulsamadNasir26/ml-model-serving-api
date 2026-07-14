from fastapi import FastAPI
import joblib

# Create the web application.
app = FastAPI()

# Load the trained model when the API starts.
model = joblib.load("model.joblib")

# Convert numeric model outputs into readable species names.
species = ["setosa", "versicolor", "virginica"]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/predict")
def predict(
    sl: float,
    sw: float,
    pl: float,
    pw: float
):
    input_data = [[sl, sw, pl, pw]]
    result = model.predict(input_data)[0]

    return {
        "prediction_id": int(result),
        "prediction": species[result]
    }
