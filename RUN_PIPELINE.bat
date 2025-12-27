@echo off
echo ========================================
echo   ZenML House Price Prediction Pipeline
echo ========================================
echo.
echo Activating Python 3.10 environment...
call venv310\Scripts\activate.bat
echo.
echo Running pipeline...
python run_pipeline.py
echo.
echo Pipeline execution completed!
pause
