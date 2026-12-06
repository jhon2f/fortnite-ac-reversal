@echo off
rem G023_run.bat
rem Double-click or shell entry point for the G023 probe matrix.
rem Delegates to the PowerShell orchestrator (G023_probe_matrix.ps1).
rem Writes only under this directory. No network calls.
rem
rem Admin REQUIRED. If launched from a non-elevated prompt, the ps1 will
rem detect and exit with code 2. Right-click -> Run as Administrator, or
rem launch from an elevated PowerShell/cmd.
rem
rem Pass-through args go to the ps1 after a space, e.g.:
rem   G023_run.bat -IAmInPrivateOrOffline
rem   G023_run.bat -IAmInPrivateOrOffline -SkipP1 -SkipP5
rem   G023_run.bat -IAmInPrivateOrOffline -Python "C:\Python311\python.exe"
setlocal
set "HERE=%~dp0"
echo [G023] running from %HERE%
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%HERE%G023_probe_matrix.ps1" %*
set "RC=%ERRORLEVEL%"
echo [G023] ps1 exit %RC%
endlocal ^& exit /b %RC%
