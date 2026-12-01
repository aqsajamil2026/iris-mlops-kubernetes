
from flask import Flask, request, jsonify
from flask_cors import CORS
import mlflow
import mlflow.sklearn

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Load latest trained ML model from MLflow
client = mlflow.tracking.MlflowClient()

experiment = client.get_experiment_by_name("Iris-Classification")

if experiment is None:
    raise Exception("MLflow experiment not found. Train the model first.")

runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    order_by=["start_time DESC"],
    max_results=1
)

if not runs:
    raise Exception("No trained model found.")

model_uri = f"runs:/{runs[0].info.run_id}/iris_model"
model = mlflow.sklearn.load_model(model_uri)

# Iris flower names
class_names = ["Setosa", "Versicolor", "Virginica"]


@app.route("/")
def home():
    return jsonify({
        "message": "Iris ML Prediction API is running!"
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        features = [[
            float(data["sepal_length"]),
            float(data["sepal_width"]),
            float(data["petal_length"]),
            float(data["petal_width"])
        ]]

        prediction = model.predict(features)[0]

        return jsonify({
            "prediction": class_names[int(prediction)],
            "status": "success"
        })

    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "failed"
        }), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

from flask import Flask, request, jsonify
from flask_cors import CORS
import mlflow
import mlflow.sklearn
import os

# Initialize Flask application
app = Flask(__name__)
CORS(app)

# MLflow configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "mlflow.db")

mlflow.set_tracking_uri(f"sqlite:///{DB_PATH}")

# Load trained ML model
client = mlflow.tracking.MlflowClient()

experiment = client.get_experiment_by_name("Iris-Classification")

if experiment is None:
    raise Exception("MLflow experiment not found. Train the model first.")

runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    order_by=["start_time DESC"],
    max_results=1
)

if not runs:
    raise Exception("No trained model found.")

model_uri = f"runs:/{runs[0].info.run_id}/iris_model"
model = mlflow.sklearn.load_model(model_uri)

# Iris flower classes
class_names = ["Setosa", "Versicolor", "Virginica"]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Iris ML Prediction API is running!",
        "status": "success"
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Please provide flower measurements."
            }), 400

        features = [[
            float(data["sepal_length"]),
            float(data["sepal_width"]),
            float(data["petal_length"]),
            float(data["petal_width"])
        ]]

        prediction = model.predict(features)[0]

        return jsonify({
            "prediction": class_names[int(prediction)],
            "status": "success"
        })

    except (KeyError, TypeError, ValueError) as error:
        return jsonify({
            "error": f"Invalid input: {error}",
            "status": "failed"
        }), 400

    except Exception as error:
        return jsonify({
            "error": str(error),
            "status": "failed"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
