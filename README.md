# Containerised Machine-Learning Prediction API

A small learning project that demonstrates the basic model-serving workflow:

1. Train a machine-learning model with scikit-learn.
2. Save the trained model as a reusable artefact.
3. Load the model into a FastAPI service.
4. Expose health and prediction endpoints.
5. Package the API and its dependencies in Docker.

> This is a local educational project, not a production deployment.

## Architecture

```text
Iris dataset
    ↓
train_model.py
    ↓
model.joblib
    ↓
FastAPI application (main.py)
    ↓
GET /health and GET /predict
    ↓
Docker container
```

## Technologies

- Python 3.11
- scikit-learn
- FastAPI
- Uvicorn
- Joblib
- Docker

## Project structure

```text
.
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── main.py
├── model.joblib
├── requirements.txt
├── test_model.py
└── train_model.py
```

## Run locally

### 1. Create and activate a virtual environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Train and save the model

```powershell
python train_model.py
```

This creates `model.joblib`.

### 4. Start the API

```powershell
uvicorn main:app --reload
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API endpoints

### Health check

```http
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

This confirms that the API process is running and responding. It is not full model or infrastructure monitoring.

### Prediction

```http
GET /predict?sl=5.1&sw=3.5&pl=1.4&pw=0.2
```

Parameters:

- `sl`: sepal length
- `sw`: sepal width
- `pl`: petal length
- `pw`: petal width

Example response:

```json
{
  "prediction_id": 0,
  "prediction": "setosa"
}
```
### Test the saved model directly

```powershell
python test_model.py
```

## Run with Docker

Build the image:

```powershell
docker build -t ml-api .
```

Run the container:

```powershell
docker run --rm --name ml-api-container -p 8000:8000 ml-api
```

Test it:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/health"

Invoke-RestMethod "http://127.0.0.1:8000/predict?sl=5.1&sw=3.5&pl=1.4&pw=0.2"
```

View logs:

```powershell
docker logs ml-api-container
```

Stop the container:

```powershell
docker stop ml-api-container
```

## Tests performed

- Model training creates `model.joblib`.
- The saved model can be loaded and used for inference.
- `/health` returns a successful response.
- `/predict` returns predictions for valid values.
- Missing parameters return a FastAPI validation error.
- Invalid parameter types return a FastAPI validation error.
- The Docker image builds successfully.
- Both endpoints work while the Docker container is running.
- Requests appear in the container logs.
- The service becomes unavailable after the container stops.

## Current limitations

- Runs locally rather than on a public cloud platform.
- Uses a small educational dataset.
- Uses query parameters rather than a structured POST request body.
- Has no authentication or rate limiting.
- Does not collect historical latency, resource or error metrics.
- Does not monitor data drift or model degradation.
- Does not include CI/CD or Kubernetes orchestration.

## Possible improvements

- Replace the GET prediction endpoint with a validated POST request body.
- Add automated unit and API tests.
- Add structured logging and latency measurements.
- Add model-version metadata to responses.
- Create a CI/CD workflow using GitHub Actions.
- Deploy the image to a cloud container service.
- Add monitoring for service health, errors, latency and model behaviour.

## What I learned

This project helped me understand the basic path from training a model to serving it through an API, including model artefacts, dependency management, HTTP requests, input validation, container images, port mapping and container logs.
