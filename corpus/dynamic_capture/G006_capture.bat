@echo off
REM ============================================================
REM G006_capture.bat - one-click launcher for G006_capture_etw.ps1.
REM Must be run elevated (right-click -> Run as administrator).
REM All arguments are forwarded to the PowerShell script, e.g.:
REM     G006_capture.bat -DurationSeconds 300
REM ============================================================

setlocal enableextensions
pushd "%~dp0"

REM Admin check (net session returns 0 only when elevated)
net session >nul 2>&1
if errorlevel 1 (
    echo [G006.bat] NOT elevated. Right-click this .bat and choose
    echo           "Run as administrator", then try again.
    echo.
    popd
    pause
    exit /b 1
)

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0G006_capture_etw.ps1" %*
set rc=%errorlevel%
popd
echo.
echo [G006.bat] Capture finished. Exit code: %rc%
pause
exit /b %rc%
