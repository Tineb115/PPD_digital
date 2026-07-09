@echo off
echo ========================================================
echo Lancement de PPD Digital pour le reseau local (LAN)
echo ========================================================
echo.
echo Veuillez patienter...
echo.

call venv\Scripts\activate.bat

:: Trouver l'adresse IP locale
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do set IP=%%a
set IP=%IP: =%

echo --------------------------------------------------------
echo Votre application sera accessible sur les autres PC 
echo a l'adresse suivante :
echo http://%IP%:8000
echo --------------------------------------------------------
echo Ne fermez pas cette fenetre tant que vous utilisez l'application.
echo.

python manage.py runserver 0.0.0.0:8000

pause
