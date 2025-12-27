# 🎯 Python 3.10 Setup - Start Here

## 📥 Download Python 3.10

**Direct Link**: https://www.python.org/downloads/release/python-31011/

Click: **"Windows installer (64-bit)"**

---

## ⚡ Automated Setup (Easiest)

After installing Python 3.10:

```powershell
.\setup_python310.ps1
```

**Done!** The script will:
- ✅ Create Python 3.10 virtual environment
- ✅ Install all dependencies
- ✅ Initialize ZenML
- ✅ Clean old configurations

Then run:

```powershell
python run_pipeline.py
```

---

## 📖 Manual Setup (If Script Fails)

See: **`DOWNGRADE_TO_PYTHON_310.md`** for step-by-step instructions

---

## ✅ Verify Setup

```powershell
# Check Python version
python --version
# Should show: Python 3.10.x

# Run pipeline
python run_pipeline.py
```

---

## 🆘 Troubleshooting

See: **`PYTHON_310_SETUP.md`** for detailed troubleshooting

---

## 📚 All Documentation

1. **`README_PYTHON_310.md`** ⭐ (This file) - Quick start
2. **`DOWNGRADE_TO_PYTHON_310.md`** - Complete guide
3. **`PYTHON_310_SETUP.md`** - Detailed setup & troubleshooting
4. **`setup_python310.ps1`** - Automated setup script
5. **`FINAL_STATUS.md`** - Project status report
6. **`RUN_OPTIONS.md`** - All ways to run the project

---

## 🚀 Quick Commands

```powershell
# 1. Install Python 3.10 (download from link above)

# 2. Run setup script
.\setup_python310.ps1

# 3. Run pipeline
python run_pipeline.py

# 4. View results
.\venv310\Scripts\mlflow.exe ui
```

---

**That's it!** Your ML pipeline will work with full ZenML features! 🎉
