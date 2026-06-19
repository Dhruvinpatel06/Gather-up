@echo off
title GatherUp Event Registration System
echo ========================================================
echo        GatherUp Event Registration System
echo ========================================================
echo.
echo Starting Django development server...
echo MongoDB connection check is in progress...
echo.

:: Start a background command that waits 2 seconds for the server to spin up, then opens the browser
start /b cmd /c "timeout /t 2 >nul && start http://127.0.0.1:8000/"

:: Run the Django server using the virtual environment interpreter
.\venv\Scripts\python manage.py runserver

pause
