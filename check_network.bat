@echo off
echo Checking Windows firewall and network settings for Streamlit...
echo.

echo 1. Checking if localhost resolves correctly:
ping -n 1 localhost
echo.

echo 2. Checking if port 8503 is accessible:
netstat -an | findstr ":8503"
echo.

echo 3. Checking if port 8504 is accessible:
netstat -an | findstr ":8504"
echo.

echo 4. Testing direct IP access:
ping -n 1 127.0.0.1
echo.

echo 5. Checking Windows Firewall status:
netsh advfirewall show allprofiles state
echo.

echo If ports show LISTENING, Streamlit is running correctly.
echo Try accessing: http://127.0.0.1:8503 instead of localhost:8503
echo.
pause
