# 🐍 Setting Up Python 3.10 for This Project

## Step 1: Download Python 3.10

1. **Visit**: https://www.python.org/downloads/
2. **Find Python 3.10.x** (latest 3.10 version, e.g., 3.10.11)
3. **Download**: Windows installer (64-bit)
4. **Run installer**:
   - ✅ Check "Add Python 3.10 to PATH"
   - ✅ Choose "Install Now"

## Step 2: Verify Installation

Open a **NEW** PowerShell window and run:

```powershell
python --version
# Should show: Python 3.10.x
```

If it still shows 3.13, try:

```powershell
py -3.10 --version
# Should show: Python 3.10.x
```

## Step 3: Create New Virtual Environment

In your project directory:

```powershell
# Option A: If python command points to 3.10
python -m venv venv310

# Option B: If you need to specify version
py -3.10 -m venv venv310
```

## Step 4: Activate New Environment

```powershell
.\venv310\Scripts\Activate.ps1
```

You should see `(venv310)` in your prompt.

## Step 5: Verify Python Version in Virtual Environment

```powershell
python --version
# Should show: Python 3.10.x
```

## Step 6: Install Dependencies

```powershell
# Install from requirements.txt
pip install -r requirements.txt

# Install additional dependencies
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql
```

## Step 7: Initialize ZenML

```powershell
# Clean old configuration
Remove-Item -Path .zen -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -Path "$env:USERPROFILE\.config\zenml" -Recurse -Force -ErrorAction SilentlyContinue

# Initialize ZenML
.\venv310\Scripts\zenml.exe init
```

## Step 8: Run the Pipeline!

```powershell
python run_pipeline.py
```

## Troubleshooting

### Issue: "python --version" still shows 3.13

**Solution**: Use `py -3.10` instead of `python`:

```powershell
# Create venv
py -3.10 -m venv venv310

# Activate
.\venv310\Scripts\Activate.ps1

# Now python should be 3.10
python --version
```

### Issue: Python 3.10 not found

**Solution**: 
1. Make sure you installed Python 3.10
2. Check "Add to PATH" during installation
3. Restart PowerShell
4. Try `py -0` to list all installed Python versions

### Issue: Can't activate venv310

**Solution**: Run PowerShell as Administrator and execute:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again.

## Quick Commands Reference

```powershell
# Create Python 3.10 virtual environment
py -3.10 -m venv venv310

# Activate
.\venv310\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql

# Initialize ZenML
.\venv310\Scripts\zenml.exe init

# Run pipeline
python run_pipeline.py

# View MLflow UI
.\venv310\Scripts\mlflow.exe ui
```

## What About the Old venv?

You can keep both:
- `venv/` - Python 3.13 (for simple script)
- `venv310/` - Python 3.10 (for ZenML)

Or delete the old one:

```powershell
Remove-Item -Path venv -Recurse -Force
```

## Next Steps After Setup

1. ✅ Verify Python 3.10 is active
2. ✅ Install all dependencies
3. ✅ Initialize ZenML
4. ✅ Run `python run_pipeline.py`
5. ✅ Check MLflow UI at http://localhost:5000

---

**Need help?** Check the error message and refer to the troubleshooting section above.
