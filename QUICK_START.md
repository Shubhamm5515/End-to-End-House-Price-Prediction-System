# 🚀 Quick Start Guide

## What I've Done For You

✅ Created virtual environment (`venv/`)  
✅ Installed all dependencies (ZenML, MLflow, pandas, scikit-learn, etc.)  
✅ Fixed the hardcoded file path in `training_pipeline.py`  
✅ Created setup scripts for easy configuration  

## Next Steps (3 Simple Commands)

### 1. Setup ZenML (One-Time Setup)

```powershell
.\setup_zenml.ps1
```

This will configure ZenML with MLflow integration.

### 2. Run Training Pipeline

```powershell
.\venv\Scripts\python.exe run_pipeline.py
```

This trains the model and logs everything to MLflow.

### 3. View Results in MLflow UI

```powershell
.\venv\Scripts\mlflow.exe ui
```

Then open: http://localhost:5000

---

## What This Project Does

This is a **production-grade ML system** that predicts house prices using:

- **ZenML**: Pipeline orchestration and workflow management
- **MLflow**: Experiment tracking and model deployment
- **Design Patterns**: Clean, maintainable code architecture
- **Ames Housing Dataset**: 2,930 houses with 82 features

### The ML Pipeline

1. **Data Ingestion** → Loads data from ZIP file
2. **Missing Values** → Fills with mean strategy
3. **Feature Engineering** → Log transformation
4. **Outlier Detection** → Z-score method
5. **Data Splitting** → 80/20 train/test
6. **Model Training** → Linear Regression
7. **Evaluation** → MSE and R² metrics

---

## Optional: Deploy Model as API

```powershell
.\venv\Scripts\python.exe run_deployment.py
```

Then test predictions:

```powershell
.\venv\Scripts\python.exe sample_predict.py
```

---

## Project Highlights

### 🎨 Clean Architecture
- **Strategy Pattern** for flexible ML algorithms
- **Factory Pattern** for data ingestion
- **Template Pattern** for workflow structure

### 📊 Full ML Lifecycle
- Exploratory Data Analysis (EDA)
- Feature engineering and preprocessing
- Model training and evaluation
- Experiment tracking
- Model deployment and serving

### 🔧 Production-Ready
- Modular, testable code
- Pipeline orchestration
- Experiment tracking
- Model versioning
- REST API deployment

---

## Troubleshooting

**Issue:** `zenml: command not found`  
**Fix:** Activate virtual environment first:
```powershell
.\venv\Scripts\Activate.ps1
```

**Issue:** Port 5000 already in use  
**Fix:** Use different port:
```powershell
.\venv\Scripts\mlflow.exe ui --port 5001
```

---

## Learn More

- Full setup instructions: `SETUP_INSTRUCTIONS.md`
- Project README: `README.md`
- EDA Notebook: `analysis/EDA.ipynb`

---

## 🎯 Your Codebase Summary

**Total Files Analyzed:** 30+  
**Design Patterns Used:** 3 (Strategy, Factory, Template)  
**ML Pipeline Steps:** 7  
**Data Processing Strategies:** 12+  
**Lines of Code:** ~2,000+  

This is a well-architected ML system that demonstrates professional software engineering practices!
