@echo off
rem Double-click this file to install or update JumpHUD.
rem It starts update.ps1, which asks before it downloads, merges or replaces anything. The script runs from a copy in the temp folder, as this folder gets replaced.
copy /y "%~dp0update.ps1" "%TEMP%\jumphud_update.ps1" >nul
cd /d "%TEMP%" & powershell -NoProfile -ExecutionPolicy Bypass -File "%TEMP%\jumphud_update.ps1" -StartedFrom "%~dp0." %* & pause & exit /b
