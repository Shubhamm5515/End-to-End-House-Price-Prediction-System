# 🚀 START HERE - House Price Prediction System

## ✅ What's Been Done

I've analyzed your entire codebase and set up the environment:

1. **Created virtual environment** with all dependencies
2. **Fixed code issues** (hardcoded paths, import errors)
3. **Installed missing packages** (sqlalchemy-utils, sqlmodel, passlib, bcrypt, pymysql)
4. **Initialized ZenML** database

## 📊 Project Overview

This is a **production-grade ML system** for predicting house prices using:

- **Dataset**: Ames Housing (2,930 houses, 82 features)
- **Model**: Linear Regression with preprocessing pipeline
- **Framework**: ZenML for orchestration, MLflow for tracking
- **Architecture**: Clean code with Strategy, Factory, and Template patterns

### ML Pipeline Steps:
1. Data Ingestion (ZIP extraction)
2. Missing Values Handling (mean imputation)
3. Feature Engineering (log transformation)
4. Outlier Detection (Z-score method)
5. Data Splitting (80/20)
6. Model Training (Linear Regression)
7. Model Evaluation (MSE, R²)

## 🎯 How to Run

### Option 1: Simple Training (Recommended)

```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Run the training pipeline
python run_pipeline.py
```

This will train the model and save results to `mlruns/`.

### Option 2: View Results in MLflow UI

After training:

```powershell
.\venv\Scripts\mlflow.exe ui
```

Then open: http://localhost:5000

### Option 3: Deploy Model as API

```powershell
python run_deployment.py
```

Then test predictions:

```powershell
python sample_predict.py
```

## ⚠️ Known Issues

### Python 3.13 Compatibility

You're using Python 3.13, which has some compatibility issues. If you encounter errors:

**Recommended:** Use Python 3.10 or 3.11 for best compatibility

**Alternative:** Install missing dependencies as they appear:
```powershell
pip install <missing-package>
```

### BCrypt Warning

You may see a warning about bcrypt version. This is harmless and can be ignored.

## 📁 Key Files

- `pipelines/training_pipeline.py` - Main ML pipeline definition
- `steps/` - Individual pipeline steps (ZenML wrappers)
- `src/` - Core ML logic (strategy implementations)
- `run_pipeline.py` - Training script
- `run_deployment.py` - Deployment script
- `sample_predict.py` - Prediction test script

## 🔧 Troubleshooting

### "Module not found" errors

Install the missing module:
```powershell
.\venv\Scripts\Activate.ps1
pip install <module-name>
```

### Port already in use

Use a different port:
```powershell
.\venv\Scripts\mlflow.exe ui --port 5001
```

### Pipeline fails

Check `INSTALLATION_NOTES.md` for detailed error solutions.

## 📚 Documentation

- `QUICK_START.md` - Detailed setup guide
- `SETUP_INSTRUCTIONS.md` - Full configuration instructions
- `INSTALLATION_NOTES.md` - Dependency issues and solutions
- `README.md` - Original project documentation

## 🎨 Code Architecture

Your codebase demonstrates excellent software engineering:

- **Strategy Pattern**: Flexible ML algorithms (12+ strategies)
- **Factory Pattern**: Extensible data ingestion
- **Template Pattern**: Consistent workflow structure
- **Clean Separation**: Business logic (src/) vs orchestration (steps/)
- **Type Safety**: Comprehensive type hints
- **Logging**: Consistent logging throughout

## 💡 Next Steps

1. **Run the pipeline** to see it in action
2. **Explore the code** in `src/` to understand the strategies
3. **Check MLflow UI** to see experiment tracking
4. **Try different strategies** by modifying the pipeline
5. **Add new models** (RandomForest, XGBoost) using the existing patterns

## 🆘 Need Help?

Check these files in order:
1. This file (START_HERE.md)
2. INSTALLATION_NOTES.md (for dependency issues)
3. QUICK_START.md (for detailed steps)
4. SETUP_INSTRUCTIONS.md (for full configuration)

---

**Ready to start?** Run: `python run_pipeline.py`
