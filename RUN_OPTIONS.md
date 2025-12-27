# 🚀 How to Run This Project - All Options

## ✅ Option 1: Simple Python Script (WORKS NOW!)

**Best for**: Quick testing, Python 3.13 users, learning the ML pipeline

```powershell
# Activate environment
.\venv\Scripts\Activate.ps1

# Run the pipeline
python test_simple.py
```

**Pros**:
- ✅ Works immediately
- ✅ No configuration needed
- ✅ Easy to understand
- ✅ Fast execution

**Cons**:
- ❌ No experiment tracking
- ❌ No pipeline orchestration
- ❌ No model versioning
- ❌ No deployment features

**Output**:
```
✅ Model trained with R² = 0.9221
✅ MSE = 0.01
```

---

## 🔧 Option 2: ZenML Pipeline (Requires Python 3.10/3.11)

**Best for**: Production deployments, experiment tracking, team collaboration

### Prerequisites

1. **Python 3.10 or 3.11** (not 3.13!)
2. Fresh virtual environment

### Setup

```powershell
# Create new environment with Python 3.10/3.11
python3.10 -m venv venv310
.\venv310\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql

# Initialize ZenML
.\venv310\Scripts\zenml.exe init
```

### Run

```powershell
# Training pipeline
python run_pipeline.py

# View results in MLflow
.\venv310\Scripts\mlflow.exe ui
# Open: http://localhost:5000

# Deploy model
python run_deployment.py

# Test predictions
python sample_predict.py
```

**Pros**:
- ✅ Experiment tracking (MLflow)
- ✅ Pipeline orchestration
- ✅ Model versioning
- ✅ Deployment automation
- ✅ Artifact management
- ✅ Reproducibility

**Cons**:
- ❌ Requires Python 3.10/3.11
- ❌ More complex setup
- ❌ Slower first run

---

## 📊 Comparison Table

| Feature | Simple Script | ZenML Pipeline |
|---------|--------------|----------------|
| **Works on Python 3.13** | ✅ Yes | ❌ No |
| **Setup Time** | < 1 minute | ~10 minutes |
| **Experiment Tracking** | ❌ No | ✅ MLflow |
| **Model Versioning** | ❌ No | ✅ Yes |
| **Pipeline Orchestration** | ❌ No | ✅ Yes |
| **Deployment** | ❌ Manual | ✅ Automated |
| **Reproducibility** | ⚠️ Manual | ✅ Automatic |
| **Team Collaboration** | ⚠️ Limited | ✅ Full |
| **Learning Curve** | ✅ Easy | ⚠️ Moderate |

---

## 🎯 Which Option Should You Choose?

### Choose Simple Script If:
- ✅ You're using Python 3.13
- ✅ You want to test quickly
- ✅ You're learning ML pipelines
- ✅ You're prototyping
- ✅ You don't need experiment tracking

### Choose ZenML Pipeline If:
- ✅ You can use Python 3.10/3.11
- ✅ You need experiment tracking
- ✅ You're deploying to production
- ✅ You're working in a team
- ✅ You need reproducibility
- ✅ You want automated deployment

---

## 🔄 Migration Path

### From Simple Script → ZenML

1. **Install Python 3.10/3.11**
2. **Create new virtual environment**
3. **Install dependencies**
4. **Initialize ZenML**
5. **Run `run_pipeline.py`**

Your code is already ZenML-ready! Just need the right Python version.

### From ZenML → Simple Script

Already done! Use `test_simple.py` - it extracts the core logic from ZenML steps.

---

## 💡 Hybrid Approach

You can use both!

**Development**: Use `test_simple.py` for quick iterations
**Production**: Use ZenML pipeline for deployment

The core ML logic (`src/` directory) is the same in both approaches!

---

## 🆘 Troubleshooting

### Simple Script Issues

**Error**: `ModuleNotFoundError`
```powershell
pip install <missing-module>
```

**Error**: `FileNotFoundError: data/archive.zip`
- Make sure you're in the project root directory
- Check that `data/archive.zip` exists

### ZenML Issues

**Error**: `KeyError: No user account with 'default' name`
- You're using Python 3.13 (not supported)
- Switch to Python 3.10 or 3.11

**Error**: `ModuleNotFoundError: No module named 'sqlmodel'`
```powershell
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql
```

---

## 📚 Next Steps

1. **Try the simple script** to see your ML pipeline in action
2. **Review the code** in `src/` to understand the strategies
3. **Experiment** with different parameters
4. **Consider ZenML** if you need production features

---

## 🎉 Summary

**Your project works!** You have two options:

1. **Quick & Easy**: `python test_simple.py` (works now!)
2. **Full Featured**: ZenML pipeline (needs Python 3.10/3.11)

Both use the same excellent ML code you've written!
