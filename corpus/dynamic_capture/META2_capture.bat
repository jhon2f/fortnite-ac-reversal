@echo off
REM META2_capture.bat -- double-clickable launcher for the full META2 pipeline.
REM Forwards args through to META2_capture.ps1 (which self-elevates).
setlocal
set "SCRIPTDIR=%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%SCRIPTDIR%META2_capture.ps1" %*
exit /b %ERRORLEVEL%
