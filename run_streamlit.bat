@echo off
echo ========================================
echo TRAIN MANAGEMENT SYSTEM - STREAMLIT
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python found
) else (
    echo Python not found! Please install Python 3.8 or higher.
    echo Download from: https://www.python.org/downloads/
    goto end
)

REM Check if pip is available
pip --version >nul 2>&1
if %errorlevel% == 0 (
    echo pip found
) else (
    echo pip not found! Please install pip.
    goto end
)

REM Install requirements
echo Installing required packages...
pip install -r requirements.txt

if %errorlevel% == 0 (
    echo Requirements installed successfully!
    echo.
    echo Starting Streamlit application...
    echo ========================================
    streamlit run train_management_streamlit.py
) else (
    echo Failed to install requirements!
    echo Please check your internet connection and try again.
)

:end
echo.
pause