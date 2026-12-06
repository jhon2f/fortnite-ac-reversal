@echo off
rem G026_launch_target.bat
rem Convenience wrapper: sets SSLKEYLOGFILE in the current cmd session so
rem anything you launch from it inherits it (useful when running the capture
rem script with -NoLaunch and driving the target by hand).
rem
rem Usage from an elevated cmd:
rem   G026_launch_target.bat <session_dir> [path_to_exe] [args...]

if "%~1"=="" (
    echo Usage: %~nx0 ^<session_dir^> [path_to_exe] [args...]
    exit /b 1
)

set "SESSION_DIR=%~1"
set "SSLKEYLOGFILE=%SESSION_DIR%\sslkeylog.txt"
if not exist "%SSLKEYLOGFILE%" (
    echo [G026] Keylog file does not exist yet: %SSLKEYLOGFILE%
    echo [G026] Start the capture script first; it creates this file.
    exit /b 2
)

echo [G026] SSLKEYLOGFILE=%SSLKEYLOGFILE%
if "%~2"=="" (
    echo [G026] No exe given. Current shell now has SSLKEYLOGFILE exported.
    echo [G026] Launch your target from this same cmd window.
    exit /b 0
)

shift
set "TARGET=%~1"
shift
echo [G026] Launching: %TARGET% %*
start "" "%TARGET%" %*
