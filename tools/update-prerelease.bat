@echo off
rem Double-click this file to install or update to the newest JumpHUD pre-release, for testing.
rem It's next to update.bat in jumphud-updater.zip, but in tools/ in the repo.
set "updater=%~dp0update.bat"
if not exist "%updater%" set "updater=%~dp0..\updater\update.bat"
"%updater%" -PreRelease %*
