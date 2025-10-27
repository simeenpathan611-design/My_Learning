import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score  

# Load dataset
data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42) 

# Start MLflow experiment
mlflow.set_experiment("Iris_Classification_Experiment")

with mlflow.start_run():
    # Initialize and train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Make predictions
    predictions = model.predict(X_test)

    # Evaluate model
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy}")

    # Log model and metrics to MLflow
    mlflow.sklearn.log_model(model, "random_forest_model")
    mlflow.log_metric("accuracy", accuracy)

print("Model and metrics logged to MLflow.") 