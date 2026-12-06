@echo off
REM META9_run.bat
REM --------------
REM One-click entry point for the META9 server-policy probe.
REM Spawns an ELEVATED PowerShell running META9_capture_policy_probe.ps1.
REM All artifacts land under:
REM   C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_META9\
REM
REM Usage:
REM   META9_run.bat                              (interactive, auto-stop)
REM   META9_run.bat /duration 90                 (hard 90 s cap)
REM   META9_run.bat /noautostop                  (ignore 'loaded-in-game' auto-stop)
REM   META9_run.bat /deployment <guid>           (override deployment id)

setlocal EnableDelayedExpansion

set "SCRIPT_DIR=%~dp0"
set "PROBE=%SCRIPT_DIR%META9_capture_policy_probe.ps1"

set "EXTRA_ARGS="
:parse
if "%~1"=="" goto run
if /I "%~1"=="/duration"     ( set "EXTRA_ARGS=!EXTRA_ARGS! -DurationSeconds %~2" & shift & shift & goto parse )
if /I "%~1"=="/noautostop"   ( set "EXTRA_ARGS=!EXTRA_ARGS! -NoAutoStop"           & shift & goto parse )
if /I "%~1"=="/skippktmon"   ( set "EXTRA_ARGS=!EXTRA_ARGS! -SkipPktmon"           & shift & goto parse )
if /I "%~1"=="/skipnetsh"    ( set "EXTRA_ARGS=!EXTRA_ARGS! -SkipNetsh"            & shift & goto parse )
if /I "%~1"=="/deployment"   ( set "EXTRA_ARGS=!EXTRA_ARGS! -DeploymentId %~2"     & shift & shift & goto parse )
shift
goto parse

:run
echo [META9] launching elevated probe with args:!EXTRA_ARGS!
REM Build a single command line string, then UAC-elevate powershell.exe to run it.
set "INNER=-NoProfile -ExecutionPolicy Bypass -NoExit -File ""%PROBE%""!EXTRA_ARGS!"
powershell -NoProfile -ExecutionPolicy Bypass ^
    -Command "Start-Process -Verb RunAs -FilePath 'powershell.exe' -ArgumentList '!INNER!'"

endlocal
