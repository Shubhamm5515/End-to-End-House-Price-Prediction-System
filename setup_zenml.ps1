# ZenML Setup Script for House Price Prediction System

Write-Host "🚀 Setting up ZenML for House Price Prediction System..." -ForegroundColor Green

# Activate virtual environment
Write-Host "`n📦 Activating virtual environment..." -ForegroundColor Cyan
& .\venv\Scripts\Activate.ps1

# Initialize ZenML
Write-Host "`n🔧 Initializing ZenML..." -ForegroundColor Cyan
& .\venv\Scripts\zenml.exe init

# Install MLflow integration
Write-Host "`n📥 Installing MLflow integration..." -ForegroundColor Cyan
& .\venv\Scripts\zenml.exe integration install mlflow -y

# Register MLflow experiment tracker
Write-Host "`n📊 Registering MLflow experiment tracker..." -ForegroundColor Cyan
& .\venv\Scripts\zenml.exe experiment-tracker register mlflow_tracker --flavor=mlflow

# Register MLflow model deployer
Write-Host "`n🚀 Registering MLflow model deployer..." -ForegroundColor Cyan
& .\venv\Scripts\zenml.exe model-deployer register mlflow --flavor=mlflow

# Create and set the stack
Write-Host "`n🏗️  Creating local MLflow stack..." -ForegroundColor Cyan
& .\venv\Scripts\zenml.exe stack register local-mlflow-stack -a default -o default -d mlflow -e mlflow_tracker --set

Write-Host "`n✅ ZenML setup complete!" -ForegroundColor Green
Write-Host "`nYou can now run the training pipeline with:" -ForegroundColor Yellow
Write-Host "  .\venv\Scripts\python.exe run_pipeline.py" -ForegroundColor White
