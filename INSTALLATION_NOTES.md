# Installation Notes

## Issues Encountered & Solutions

### Python 3.13 Compatibility

This project was originally built for Python 3.10-3.11. Python 3.13 has some compatibility issues with certain packages.

### Missing Dependencies

The following packages were missing from `requirements.txt` and had to be installed manually:

```powershell
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql
```

### ZenML MLflow Integration Issue

The `zenml integration install mlflow` command fails on Python 3.13 due to `python-rapidjson` build issues.

**Workaround:** MLflow is already installed via requirements.txt, so we can skip the integration install and use MLflow directly.

### Fixed Issues

1. **Hardcoded File Path**: Changed absolute path to relative path in `pipelines/training_pipeline.py`
2. **Experiment Tracker**: Removed the experiment tracker initialization at module import time in `steps/model_building_step.py`

## Current Status

✅ Virtual environment created  
✅ All dependencies installed  
✅ ZenML initialized  
✅ Database tables created  
⚠️ Pipeline starting (may have additional dependency issues)

## Recommended Approach

For best compatibility, consider using **Python 3.10 or 3.11** instead of 3.13.

If you want to continue with Python 3.13, you may need to install additional dependencies as errors occur.

## Complete Dependency List

```
click==8.1.3
matplotlib==3.7.5
mlflow==2.15.1 (installed 3.8.0)
mlflow_skinny==2.15.1 (installed 3.8.0)
numpy==1.24.4 (installed 2.4.0)
pandas==2.0.3 (installed 2.3.3)
scikit_learn==1.3.2 (installed 1.8.0)
seaborn==0.13.2
statsmodels==0.14.1 (installed 0.14.6)
zenml==0.64.0 (installed 0.93.0)

# Additional required dependencies:
sqlalchemy-utils==0.42.1
sqlmodel==0.0.29
passlib==1.7.4
bcrypt==5.0.0
pymysql==1.1.2
```

## Next Steps

1. Wait for the pipeline to complete or identify any remaining missing dependencies
2. Once successful, document the complete working setup
3. Consider creating a `requirements-full.txt` with all dependencies
