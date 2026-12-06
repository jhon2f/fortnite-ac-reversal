@echo off
REM ===========================================================================
REM G002_capture_adll_live.bat
REM One-click launcher for G002_capture_adll_live.ps1 -- forwards all args.
REM Must be run from an elevated cmd/Explorer ("Run as administrator").
REM ===========================================================================
setlocal
set "SCRIPT_DIR=%~dp0"
set "PS=%SCRIPT_DIR%G002_capture_adll_live.ps1"

REM Admin check.
net session >nul 2>&1
if errorlevel 1 (
    echo [G002] ERROR: not elevated. Right-click -^> Run as administrator.
    exit /b 2
)

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%PS%" %*
exit /b %ERRORLEVEL%
