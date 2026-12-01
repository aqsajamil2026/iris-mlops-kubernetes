# Iris MLOps & Kubernetes Deployment

An end-to-end Machine Learning Operations (MLOps) project that trains an Iris flower classification model, tracks experiments using MLflow, serves predictions through a Flask REST API, and deploys the application using Docker and Kubernetes.

## Project Overview

This project demonstrates how a machine learning model can be developed, tracked, containerized, and deployed as an API.

The application predicts the Iris flower species based on four input features:
- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The trained model uses the Random Forest Classifier and achieved an accuracy of 1.00 on the project evaluation.

## Architecture

```text
Dataset
   |
   v
Model Training (Scikit-learn)
   |
   v
MLflow Experiment Tracking
   |
   v
Trained Model
   |
   v
Flask REST API
   |
   v
Docker Container
   |
   v
Kubernetes Deployment
   |
   v
Kubernetes Service
   |
   v
Frontend (HTML, CSS, JavaScript)
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Model development |
| Scikit-learn | Machine Learning |
| MLflow | Experiment tracking and model management |
| Flask | REST API |
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| Terraform | Infrastructure configuration |
| HTML, CSS, JavaScript | Frontend interface |
| Git & GitHub | Version control |

## Project Features

- Iris flower classification using Random Forest.
- MLflow experiment tracking.
- Flask-based prediction API.
- Docker image creation and containerization.
- Kubernetes deployment with 3 replicas.
- Kubernetes NodePort service.
- Automatic pod recovery through Kubernetes self-healing.
- Web-based frontend for predictions.

## Project Structure

```text
k8s-cluster-deployment/
│
├── app.py
├── Dockerfile
├── requirements.txt
├── mlflow.db
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── model/
│   └── train.py
│
├── mlruns/
│   └── 1/
│
├── manifests/
│   ├── deployment.yaml
│   └── service.yaml
│
├── infrastructure/
│   ├── main.tf
│   ├── providers.tf
│   ├── variables.tf
│   └── .terraform.lock.hcl
│
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aqsajamil2026/iris-mlops-kubernetes.git
cd iris-mlops-kubernetes
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask API

```bash
python app.py
```

The API runs on port 5000.

## API Testing

### Health Check

**Endpoint:** `GET /`

```bash
curl http://127.0.0.1:5000/
```

### Make a Prediction

**Endpoint:** `POST /predict`

Example request:

```bash
curl -X POST http://127.0.0.1:5000/predict \
-H "Content-Type: application/json" \
-d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'
```

Example response:

```json
{
  "prediction": "Setosa",
  "status": "success"
}
```

## Docker

Build the Docker image:

```bash
docker build -t iris-ml-app:v3 .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name iris-ml-container iris-ml-app:v3
```

## Kubernetes Deployment

This project uses Minikube to run a local Kubernetes cluster.

Apply the deployment:

```bash
kubectl apply -f manifests/deployment.yaml
```

Apply the service:

```bash
kubectl apply -f manifests/service.yaml
```

Check running pods:

```bash
kubectl get pods -n mlops-project
```

Check the service:

```bash
kubectl get services -n mlops-project
```

The deployment is configured with 3 replicas to provide availability and demonstrate Kubernetes self-healing.

### Access the Application

```bash
kubectl port-forward -n mlops-project service/mlops-service 8082:5000
```

The API can then be accessed at:

`http://127.0.0.1:8082/`

## Learning Outcomes

Through this project, I gained practical experience in:

- Machine Learning model development.
- Experiment tracking with MLflow.
- Building REST APIs with Flask.
- Containerizing applications using Docker.
- Deploying applications on Kubernetes.
- Managing deployments, replicas, and services.
- Understanding Kubernetes self-healing.
- Using Terraform for infrastructure configuration.
- Version control and GitHub collaboration.

## Future Improvements

- Automated CI/CD pipeline.
- Cloud-based Kubernetes deployment.
- Model monitoring and performance tracking.
- Automated model retraining.

## Author

**Aqsa Jamil**

Undergraduate Embedded Systems Student

GitHub: [@aqsajamil2026](https://github.com/aqsajamil2026)

---

*This project was developed as a practical implementation of Machine Learning, MLOps, Docker, and Kubernetes concepts.*