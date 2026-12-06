@echo off
rem ---------------------------------------------------------------------
rem  G021_run.bat -- convenience wrapper for the ETW stub-rotation capture
rem
rem  Usage from an *elevated* cmd:
rem     G021_run.bat start
rem     ... play Fortnite for however long ...
rem     G021_run.bat stop
rem     G021_run.bat status
rem
rem  Nothing persists outside .\captures\ -- see G021_README.md
rem ---------------------------------------------------------------------
setlocal

if /I "%~1"=="" (
    echo Usage: %~nx0 ^<start^|stop^|status^>
    exit /b 1
)

set "ACTION=%~1"
set "SCRIPT=%~dp0G021_capture_stub_rotation.ps1"

if not exist "%SCRIPT%" (
    echo [G021] missing: %SCRIPT%
    exit /b 2
)

rem Bypass execution policy for this invocation only (per-process scope).
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT%" -Action %ACTION%
exit /b %ERRORLEVEL%
