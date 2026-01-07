@echo off
echo ======================================================================
echo            INSTALLING DEPENDENCIES - FACE EMOTION DETECTION
echo ======================================================================
echo.

echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing dependencies from requirements.txt...
echo This may take several minutes...
echo.

python -m pip install -r requirements.txt

echo.
echo ======================================================================
echo Installation complete!
echo ======================================================================
echo.
echo To verify, run: python test_installation.py
echo.

pause
