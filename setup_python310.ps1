# Setup Script for Python 3.10 Environment
# Run this after installing Python 3.10

Write-Host "🐍 Setting up Python 3.10 environment..." -ForegroundColor Green

# Check if Python 3.10 is available
Write-Host "`n📋 Checking for Python 3.10..." -ForegroundColor Cyan
$python310 = py -3.10 --version 2>&1

if ($python310 -match "Python 3\.10") {
    Write-Host "   ✅ Python 3.10 found: $python310" -ForegroundColor Green
} else {
    Write-Host "   ❌ Python 3.10 not found!" -ForegroundColor Red
    Write-Host "   Please install Python 3.10 from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "   Then run this script again." -ForegroundColor Yellow
    exit 1
}

# Create virtual environment
Write-Host "`n📦 Creating virtual environment (venv310)..." -ForegroundColor Cyan
if (Test-Path "venv310") {
    Write-Host "   ⚠️  venv310 already exists. Removing..." -ForegroundColor Yellow
    Remove-Item -Path "venv310" -Recurse -Force
}

py -3.10 -m venv venv310
Write-Host "   ✅ Virtual environment created" -ForegroundColor Green

# Activate virtual environment
Write-Host "`n🔧 Activating virtual environment..." -ForegroundColor Cyan
& .\venv310\Scripts\Activate.ps1

# Verify Python version
$venvPython = python --version
Write-Host "   ✅ Active Python: $venvPython" -ForegroundColor Green

# Upgrade pip
Write-Host "`n⬆️  Upgrading pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip --quiet

# Install dependencies
Write-Host "`n📥 Installing dependencies from requirements.txt..." -ForegroundColor Cyan
pip install -r requirements.txt --quiet
Write-Host "   ✅ Main dependencies installed" -ForegroundColor Green

Write-Host "`n📥 Installing additional dependencies..." -ForegroundColor Cyan
pip install sqlalchemy-utils sqlmodel passlib bcrypt pymysql --quiet
Write-Host "   ✅ Additional dependencies installed" -ForegroundColor Green

# Clean old ZenML configuration
Write-Host "`n🧹 Cleaning old ZenML configuration..." -ForegroundColor Cyan
Remove-Item -Path ".zen" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -Path "$env:USERPROFILE\.config\zenml" -Recurse -Force -ErrorAction SilentlyContinue
Write-Host "   ✅ Old configuration cleaned" -ForegroundColor Green

# Initialize ZenML
Write-Host "`n🚀 Initializing ZenML..." -ForegroundColor Cyan
& .\venv310\Scripts\zenml.exe init
Write-Host "   ✅ ZenML initialized" -ForegroundColor Green

# Summary
Write-Host "`n" -NoNewline
Write-Host "═══════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "✨ Setup Complete!" -ForegroundColor Green
Write-Host "═══════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host ""
Write-Host "📊 Environment Details:" -ForegroundColor Cyan
Write-Host "   Python Version: $venvPython"
Write-Host "   Virtual Environment: venv310"
Write-Host "   ZenML: Initialized"
Write-Host ""
Write-Host "🚀 Next Steps:" -ForegroundColor Yellow
Write-Host "   1. Make sure you're in the venv310 environment"
Write-Host "   2. Run: python run_pipeline.py"
Write-Host "   3. View results: .\venv310\Scripts\mlflow.exe ui"
Write-Host ""
Write-Host "💡 To activate this environment in the future:" -ForegroundColor Cyan
Write-Host "   .\venv310\Scripts\Activate.ps1"
Write-Host ""
