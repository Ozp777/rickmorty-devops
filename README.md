# 🧪 Rick & Morty DevOps Project

[![CI](https://github.com/Ozp777/rickmorty-devops/actions/workflows/ci.yml/badge.svg)](https://github.com/Ozp777/rickmorty-devops/actions)

## 🧭 Overview
This project is a complete **DevOps pipeline** built around the [Rick and Morty API](https://rickandmortyapi.com/).  
It demonstrates how to:
- Write a Python-based microservice (`FastAPI`)
- Containerize it with Docker  
- Deploy it to a Kubernetes cluster (Minikube / Kind)
- Manage deployment using Helm  
- Automate everything with **GitHub Actions CI/CD**

---

## 🎯 Project Goal
Fetch all **Rick & Morty** characters that meet the following criteria:
- `Species` = **Human**
- `Status` = **Alive**
- `Origin` = **Earth**

Store the results in a CSV file and expose them via REST API endpoints.

---

## 🧰 Project Structure

rickmorty-devops/
├─ src/
│ ├─ fetch_rickmorty.py # Fetch data from API and generate CSV
│ ├─ rickmorty_client.py # Handles API logic
│ └─ service.py # FastAPI service exposing REST endpoints
├─ data/ # CSV output folder
├─ yamls/ # Raw Kubernetes manifests
│ ├─ Deployment.yaml
│ ├─ Service.yaml
│ └─ Ingress.yaml
├─ helm/
│ └─ rickmorty/
│ ├─ Chart.yaml
│ ├─ values.yaml
│ └─ templates/
│ ├─ deployment.yaml
│ ├─ service.yaml
│ ├─ ingress.yaml
│ └─ _helpers.tpl
├─ .github/workflows/ci.yml # GitHub Actions pipeline
├─ requirements.txt
├─ Dockerfile
└─ README.md


---

## ⚙️ Local Run Instructions

### 1️⃣ Create virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt --break-system-packages

Generate the CSV file
python src/fetch_rickmorty.py


A file will be created under data/characters.csv.

3️⃣ Run the FastAPI service
uvicorn src.service:app --host 0.0.0.0 --port 8000


Open:

http://localhost:8000/docs

http://localhost:8000/healthcheck

🐳 Docker Usage
Build image
docker build -t ozposner/rickmorty:latest .

Run container
docker run -p 8000:8000 ozposner/rickmorty:latest


Then check:

http://localhost:8000/healthcheck
http://localhost:8000/characters

☸️ Kubernetes (Minikube or Kind)
1️⃣ Start cluster
minikube start --driver=docker

2️⃣ Load Docker image
minikube image load ozposner/rickmorty:latest

3️⃣ Apply manifests
kubectl apply -f yamls/
kubectl get pods

4️⃣ Test the service
minikube service rickmorty-svc --url
curl -f http://<URL>/healthcheck

🪶 Helm Deployment
Install or upgrade
helm upgrade --install rickmorty ./helm/rickmorty

Uninstall
helm uninstall rickmorty

⚙️ GitHub Actions CI/CD

The workflow at .github/workflows/ci.yml runs automatically on every push to the main branch.

It performs:

✅ Checkout code

🐍 Set up Python

🐳 Build Docker image

☸️ Create Kind cluster

📦 Load image & deploy manifests

🔍 Test /healthcheck & /characters

If all steps pass — your CI badge turns green ✅ (see top of README).

🧩 REST API Endpoints
Endpoint	Method	Description
/healthcheck	GET	Service health check
/characters	GET	Returns filtered character list
/docs	GET	Swagger UI
/redoc	GET	ReDoc documentation view
🧑‍💻 Author

Oz Posner (Ozp777)
Built as part of a DevOps course — includes Python, FastAPI, Docker, Kubernetes, Helm, and GitHub Actions CI/CD.

⭐ If you like this project — consider giving it a ⭐ on GitHub!
