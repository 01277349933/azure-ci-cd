# Task 1: CI/CD Pipeline using Azure — CodeAlpha DevOps Internship

## 📌 Overview
This project implements a full CI/CD pipeline using **Azure Pipelines**, pushing Docker images to **Azure Container Registry (ACR)**, and deploying to **Azure App Service** automatically on every push to `main`.

## 🛠️ Technologies Used
- Azure Pipelines (CI/CD)
- Azure Container Registry (ACR)
- Azure App Service
- Docker
- Python / Flask

## 📁 Project Structure
```
task1-azure-cicd/
├── app.py                  # Flask web application
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container build instructions
├── azure-pipelines.yml     # Full CI/CD pipeline definition
└── README.md               # This file
```

## 🔄 Pipeline Stages

| Stage | Description |
|---|---|
| **Build** | Install deps, run tests, build Docker image |
| **Push** | Login to ACR and push image with build tag |
| **Deploy** | Deploy container image to Azure App Service |
| **Monitor** | Smoke test `/health` endpoint after deployment |

## 🚀 How the Pipeline Works

1. Developer pushes code to `main` branch
2. Azure Pipelines triggers automatically
3. Docker image is built and tagged with `$(Build.BuildId)`
4. Image is pushed to Azure Container Registry
5. Azure App Service pulls and runs the new image
6. Health check confirms the deployment succeeded

## ⚙️ Setup Requirements (Azure Portal)

1. Create an **Azure Container Registry** named `codealphacr`
2. Create an **Azure App Service** (Linux, Docker container)
3. Add a **Service Connection** in Azure DevOps named `AzureServiceConnection`
4. Link the pipeline to your GitHub repo

## 🌐 Endpoints

| Endpoint | Description |
|---|---|
| `/` | Home page |
| `/health` | JSON health status check |

## 🏃 Run Locally
```bash
pip install -r requirements.txt
python app.py
# Visit http://localhost:80
```
