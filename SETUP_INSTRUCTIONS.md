# Setup Instructions for House Price Prediction System

## ✅ Environment Setup Complete!

Your virtual environment has been created and dependencies are installed.

## 🚀 Quick Start Guide

### 1. Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Initialize ZenML (First Time Only)

```powershell
# Initialize ZenML
.\venv\Scripts\zenml.exe init

# Install MLflow integration
.\venv\Scripts\zenml.exe integration install mlflow -y

# Register MLflow components
.\venv\Scripts\zenml.exe experiment-tracker register mlflow_tracker --flavor=mlflow
.\venv\Scripts\zenml.exe model-deployer register mlflow --flavor=mlflow

# Create and set the stack
.\venv\Scripts\zenml.exe stack register local-mlflow-stack -a default -o default -d mlflow -e mlflow_tracker --set
```

### 3. Fix the Hardcoded File Path

The training pipeline has a hardcoded absolute path. You need to update it:

**File:** `pipelines/training_pipeline.py`

**Change line 18 from:**
```python
file_path="/Users/ayushsingh/Desktop/end-to-end-production-grade-projects/prices-predictor-system/data/archive.zip"
```

**To:**
```python
file_path="data/archive.zip"
```

### 4. Run the Training Pipeline

```powershell
.\venv\Scripts\python.exe run_pipeline.py
```

This will:
- Extract and load the Ames Housing dataset
- Handle missing values
- Apply feature engineering (log transformation)
- Detect and remove outliers
- Split data into train/test sets
- Train a Linear Regression model
- Evaluate the model (MSE and R²)
- Log everything to MLflow

### 5. View MLflow UI

After training, start the MLflow UI to view experiments:

```powershell
.\venv\Scripts\mlflow.exe ui --backend-store-uri "file:///C:/Users/ASUS/Desktop/personal own/End-to-End-House-Price-Prediction-System/mlruns"
```

Then open your browser to: http://localhost:5000

### 6. Deploy the Model (Optional)

```powershell
.\venv\Scripts\python.exe run_deployment.py
```

This will:
- Train the model
- Deploy it to an MLflow server
- Run inference on sample data
- Start a prediction service at http://127.0.0.1:8000

### 7. Make Predictions (After Deployment)

```powershell
.\venv\Scripts\python.exe sample_predict.py
```

## 📊 Project Structure

```
├── pipelines/              # ZenML pipeline definitions
│   ├── training_pipeline.py
│   └── deployment_pipeline.py
├── steps/                  # ZenML step implementations
├── src/                    # Core ML logic (strategy pattern)
├── analysis/               # EDA notebooks
├── data/                   # Raw data
├── extracted_data/         # Processed data
└── mlruns/                 # MLflow experiment tracking
```

## 🔧 Troubleshooting

### Issue: ZenML command not found
**Solution:** Make sure virtual environment is activated:
```powershell
.\venv\Scripts\Activate.ps1
```

### Issue: File path error
**Solution:** Update the hardcoded path in `pipelines/training_pipeline.py` (see step 3)

### Issue: MLflow UI won't start
**Solution:** Check if port 5000 is available, or use a different port:
```powershell
.\venv\Scripts\mlflow.exe ui --backend-store-uri "file:///path/to/mlruns" --port 5001
```

### Issue: Python version compatibility
**Solution:** This project was tested with Python 3.13. Some packages may have compatibility issues. If you encounter errors, consider using Python 3.10 or 3.11.

## 📚 Next Steps

1. Explore the EDA notebook: `analysis/EDA.ipynb`
2. Experiment with different strategies in `src/` modules
3. Add new model types (RandomForest, XGBoost) using the strategy pattern
4. Implement hyperparameter tuning
5. Add data validation with Great Expectations
6. Set up CI/CD for automated training

## 🎯 Key Features

- **Design Patterns**: Strategy, Factory, Template patterns for clean code
- **Pipeline Orchestration**: ZenML for reproducible ML workflows
- **Experiment Tracking**: MLflow for metrics, parameters, and artifacts
- **Model Deployment**: MLflow model serving with REST API
- **Modular Architecture**: Easy to extend and maintain

## 📖 Documentation

- ZenML Docs: https://docs.zenml.io
- MLflow Docs: https://mlflow.org/docs/latest/index.html
- Project README: `README.md`
