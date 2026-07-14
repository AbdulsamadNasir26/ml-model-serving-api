from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load the Iris flower dataset.
X, y = load_iris(return_X_y=True)

# Create a machine-learning classification model.
model = RandomForestClassifier(random_state=42)

# Train the model using the dataset.
model.fit(X, y)

# Save the trained model to a file.
joblib.dump(model, "model.joblib")

print("Model trained and saved.")
