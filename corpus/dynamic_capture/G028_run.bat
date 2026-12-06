@echo off
rem G028 — one-click launcher. Runs the PowerShell wrapper with a sane policy
rem override. The .ps1 self-elevates, so the UAC prompt fires there.
rem
rem Pass-through args: everything after the script path flows into the .ps1.
rem   G028_run.bat                 -> default: 10-min wait, 2 s poll
rem   G028_run.bat -NoWait         -> skip wait (driver already running)
rem   G028_run.bat -TimeoutSec 1800

setlocal
set "HERE=%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%HERE%G028_wait_and_capture.ps1" %*
exit /b %ERRORLEVEL%
