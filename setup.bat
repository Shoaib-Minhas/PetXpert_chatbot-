@echo off
echo ============================================
echo  VetAI — Django Setup Script
echo ============================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate" (
    echo [1/5] Creating virtual environment...
    python -m venv venv
) else (
    echo [1/5] Virtual environment already exists.
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate

echo [3/5] Installing dependencies...
pip install --upgrade pip -q
pip install Django djangorestframework djangorestframework-simplejwt django-cors-headers psycopg[binary] groq Pillow numpy scikit-learn pgvector python-dotenv gunicorn whitenoise

echo.
echo [4/5] Running migrations...
python manage.py makemigrations users chat
python manage.py migrate

echo.
echo [5/5] Seeding treatment data...
python manage.py seed_treatments

echo.
echo ============================================
echo  Setup Complete!
echo.
echo  To start the server:
echo    venv\Scripts\activate
echo    python manage.py runserver
echo.
echo  Then open: http://localhost:8000
echo ============================================
pause
