# Real-Time Diabetes Risk Prediction Using Azure Cloud ML Pipeline

A production-ready machine learning system for real-time diabetes risk assessment, featuring Azure Cloud integration, automated ETL, and a high-performance FastAPI backend.

## 🚀 Overview

This project implements a cloud-native ML pipeline that handles everything from data ingestion at the edge to real-time inference via a premium web interface.

### Key Features
- **Azure Integration**: Seamlessly pulls datasets from Azure Blob Storage with local simulation fallback.
- **Automated ETL**: Robust data cleaning, missing value imputation, and feature engineering.
- **AutoML-Lite**: Compares multiple scikit-learn models (Logistic Regression, Random Forest, Decision Tree) and deploys the best-performing version.
- **Real-Time API**: sub-millisecond inference using FastAPI.
- **Premium UI**: Modern glassmorphism design for intuitive patient data entry and risk visualization.
- **CI/CD & Docker**: Fully containerized with GitHub Actions for automated testing and deployment.

## 🏗 Architecture

```
[ Azure Blob Storage ] <--> [ ETL Pipeline ]
                                  |
                                  v
[ Inference Engine ] <--- [ ML Training ]
        |
        +------> [ FastAPI Backend ]
                       |
                       v
               [ Web UI / REST API ]
```

## 🛠 Tech Stack

- **Backend**: FastAPI
- **ML**: scikit-learn, Pandas, NumPy
- **Cloud**: Azure Blob Storage (via `azure-storage-blob`)
- **UI**: HTML5, Vanilla CSS (Glassmorphism), Jinja2
- **Testing**: Pytest
- **DevOps**: Docker, Docker Compose, GitHub Actions

## 📋 Setup & Installation

### Prerequisites
- Python 3.10+
- Docker & Docker Compose (optional)

### Local Development Setup

1. **Clone the repository**
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure Environment:**
   Copy `.env.example` to `.env` and fill in your Azure credentials (if available).
   ```bash
   cp .env.example .env
   ```

## 🏃‍♂️ Running the Pipeline

### 1. Execute ETL
Fetches and cleans the data.
```bash
python src/etl/etl.py
```
*To fetch from Azure:* `python src/etl/etl.py --azure`

### 2. Train the Model
Trains models and saves the best one to `artifacts/`.
```bash
python src/ml/train.py
```

### 3. Start the API
```bash
uvicorn src.app.main:app --reload
```
Visit `http://localhost:8000` in your browser.

## 🐳 Docker Usage

To run the entire system using Docker:
```bash
docker-compose up --build
```

## 🧪 Running Tests
```bash
pytest
```

## ☁️ Azure Cloud Integration

This project is fully integrated with Microsoft Azure for enterprise-grade scalability.

### Azure Setup Instructions

1. **Create an Azure Storage Account**:
   - Go to the [Azure Portal](https://portal.azure.com).
   - Search for "Storage accounts" and click **Create**.
   - After creation, go to **Access keys** and copy the **Connection string**.

2. **Create a Blob Container**:
   - Inside your Storage Account, go to **Containers**.
   - Create a new container named `diabetes-data` (or your preferred name).

3. **Upload Dataset**:
   - Upload your `diabetes.csv` to the container.

4. **Configure Environment**:
   - In your `.env` file, set:
     - `AZURE_STORAGE_CONNECTION_STRING`: Your copied connection string.
     - `CONTAINER_NAME`: The name of your container.
     - `BLOB_NAME`: The filename in the blob (e.g., `diabetes.csv`).
     - `USE_AZURE`: Set to `true` to enable cloud ingestion.

### 🚀 Deploying to Azure (App Service)

You can deploy the FastAPI backend as a containerized service:

1. **Build and Tag Image**:
   ```bash
   docker build -t yourregistry.azurecr.io/diabetes-api:v1 .
   ```
2. **Push to Azure Container Registry (ACR)**:
   ```bash
   az acr login --name yourregistry
   docker push yourregistry.azurecr.io/diabetes-api:v1
   ```
3. **Deploy to App Service for Containers**:
   - Create a **Web App for Containers** in Azure.
   - select your ACR image.
   - Add your `.env` variables to **App Settings** in the Azure Portal.

---
Developed with ❤️ by Antigravity AI
