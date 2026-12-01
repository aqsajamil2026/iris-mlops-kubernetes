
import mlflow
import mlflow.sklearn

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load Iris dataset
iris = load_iris(as_frame=True)
X = iris.data
y = iris.target

# 2. Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 3. Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# 4. Evaluate model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

# 5. Track experiment using MLflow
mlflow.set_experiment("Iris-Classification")

with mlflow.start_run():

    mlflow.log_param("n_estimators", 100)
    mlflow.log_metric("accuracy", accuracy)

    # Save the locally trained, trusted model
    mlflow.sklearn.log_model(
        model,
        name="iris_model",
        skops_trusted_types=[
            "sklearn.tree._tree.Tree"
        ]
    )

# 6. Display results
print("\nModel training completed successfully!")
print(f"Model: Random Forest")
print(f"Accuracy: {accuracy:.2f}")
print("MLflow experiment: Iris-Classification")
