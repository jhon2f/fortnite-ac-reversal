@echo off
rem G017_capture.bat
rem Double-click entry point. Delegates to the PowerShell orchestrator.
rem Writes only under this directory. No network calls apart from first-run
rem `pip install frida frida-tools`.
setlocal
set "HERE=%~dp0"
echo [G017] running from %HERE%
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%HERE%G017_capture.ps1" %*
set "RC=%ERRORLEVEL%"
echo [G017] ps1 exit %RC%
endlocal & exit /b %RC%
