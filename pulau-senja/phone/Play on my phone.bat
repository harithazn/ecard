@echo off
title Banana Creek for your phone
cd /d "%~dp0"
if not exist "%~dp0phone-server.ps1" (
  echo Please unzip the whole folder first, then open this again.
  pause
  exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0phone-server.ps1"
pause
