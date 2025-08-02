@echo off
echo Starting StudyMate with browser compatibility flags...
echo.

echo Starting minimal test app...
start cmd /k "cd /d %cd% && streamlit run minimal_app.py --server.port 8503 --server.address 127.0.0.1 --server.enableCORS false --server.enableXsrfProtection false"

timeout /t 3

echo Starting fixed StudyMate app...
start cmd /k "cd /d %cd% && streamlit run app_fixed.py --server.port 8504 --server.address 127.0.0.1 --server.enableCORS false --server.enableXsrfProtection false"

echo.
echo Apps started! Try these URLs in your browser:
echo http://127.0.0.1:8503 (Minimal test)
echo http://127.0.0.1:8504 (StudyMate)
echo.
echo If still blank, check CHROME_FIX_GUIDE.md
pause
