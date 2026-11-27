@echo off
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel% equ 0 (
  py -3 launch.py
) else (
  python launch.py
)
if errorlevel 1 (
  echo Career Agent could not start. Install Python 3.10+ from python.org and try again.
  pause
)
