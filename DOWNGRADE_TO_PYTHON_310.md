# 🔄 Downgrade to Python 3.10 - Quick Guide

## Why Python 3.10?

ZenML works best with Python 3.10 or 3.11. Python 3.13 has compatibility issues.

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Install Python 3.10

1. **Download**: https://www.python.org/downloads/release/python-31011/
2. **Click**: "Windows installer (64-bit)"
3. **Install**: 
   - ✅ Check "Add Python 3.10 to PATH"
   - Click "Install Now"

### Step 2: Run Setup Script

Open PowerShell in your project folder and run:

```powershell
.\setup_python310.ps1
```

This will:
- ✅ Create Python 3.10 virtual environment
- ✅ Install all dependencies
- ✅ Initialize ZenML
- ✅ Clean old configurations

### Step 3: Run Your Pipeline!

```powershell
# Make sure venv310 is activated (you should see (venv310) in prompt)
python run_pipeline.py
```

---

## 📋 Manual Setup (If Script Fails)

### 1. Create Virtual Environment

```powershell
# Check Python 3.10 is installed
py -3.10 --version

# Create new virtual environment
py -3.10 -m venv venv310
```

### 2. Activate Environment

```powershell
.\venv310\Scripts\Activate.ps1
```

You should see `(venv310)` in your prompt.

### 3. Install Dependencies

```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Install main dependencies
pip install -r requirements.txt

# Install additional dependencies
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql
```

### 4. Clean Old ZenML Config

```powershell
# Remove local config
Remove-Item -Path .zen -Recurse -Force -ErrorAction SilentlyContinue

# Remove global config
Remove-Item -Path "$env:USERPROFILE\.config\zenml" -Recurse -Force -ErrorAction SilentlyContinue
```

### 5. Initialize ZenML

```powershell
.\venv310\Scripts\zenml.exe init
```

### 6. Run Pipeline

```powershell
python run_pipeline.py
```

---

## ✅ Verification Checklist

After setup, verify everything works:

```powershell
# 1. Check Python version
python --version
# Should show: Python 3.10.x

# 2. Check ZenML
.\venv310\Scripts\zenml.exe version
# Should show ZenML version

# 3. Check packages
pip list | Select-String "zenml|mlflow|pandas"
# Should show all packages installed
```

---

## 🔧 Troubleshooting

### Issue: "py -3.10" not found

**Solution**: Python 3.10 not installed properly.
1. Reinstall Python 3.10
2. Make sure "Add to PATH" is checked
3. Restart PowerShell

### Issue: Can't activate venv310

**Solution**: Execution policy issue.

```powershell
# Run as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Script execution disabled

**Solution**: Enable script execution:

```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\setup_python310.ps1
```

### Issue: ZenML initialization fails

**Solution**: Make sure old configs are removed:

```powershell
Remove-Item -Path .zen -Recurse -Force
Remove-Item -Path "$env:USERPROFILE\.config\zenml" -Recurse -Force
.\venv310\Scripts\zenml.exe init
```

---

## 📊 What About My Old Environment?

You have options:

### Option 1: Keep Both (Recommended)

- `venv/` - Python 3.13 (for `test_simple.py`)
- `venv310/` - Python 3.10 (for ZenML pipeline)

### Option 2: Remove Old Environment

```powershell
Remove-Item -Path venv -Recurse -Force
```

---

## 🎯 After Setup

Once Python 3.10 is set up, you can:

### Run Training Pipeline

```powershell
.\venv310\Scripts\Activate.ps1
python run_pipeline.py
```

### View MLflow UI

```powershell
.\venv310\Scripts\mlflow.exe ui
```

Then open: http://localhost:5000

### Deploy Model

```powershell
python run_deployment.py
```

### Test Predictions

```powershell
python sample_predict.py
```

---

## 📚 Quick Reference

```powershell
# Activate Python 3.10 environment
.\venv310\Scripts\Activate.ps1

# Run training
python run_pipeline.py

# View experiments
.\venv310\Scripts\mlflow.exe ui

# Deploy model
python run_deployment.py

# Test predictions
python sample_predict.py

# Deactivate environment
deactivate
```

---

## 🆘 Still Having Issues?

1. Check `PYTHON_310_SETUP.md` for detailed instructions
2. Check `INSTALLATION_NOTES.md` for dependency issues
3. Try the simple script: `python test_simple.py` (works with any Python version)

---

## ✨ Summary

**Quick Setup**: Run `.\setup_python310.ps1`

**Manual Setup**:
1. Install Python 3.10
2. Create venv: `py -3.10 -m venv venv310`
3. Activate: `.\venv310\Scripts\Activate.ps1`
4. Install: `pip install -r requirements.txt`
5. Initialize: `.\venv310\Scripts\zenml.exe init`
6. Run: `python run_pipeline.py`

**That's it!** Your ML pipeline will work with full ZenML features! 🚀
