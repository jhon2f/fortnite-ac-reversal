@echo off
REM ============================================================
REM  G005_capture.bat
REM  End-to-end wrapper for the G005 IOCTL capture pipeline.
REM
REM  Usage:
REM     G005_capture.bat setup-target       (run on TARGET, admin)
REM     G005_capture.bat capture             (run on HOST)
REM     G005_capture.bat parse               (run on HOST, after capture)
REM     G005_capture.bat all                 (host: capture + parse)
REM     G005_capture.bat revert              (target: restore BCD)
REM ============================================================
setlocal
set HERE=%~dp0
set POWERSHELL=powershell.exe -ExecutionPolicy Bypass -NoProfile -File

if /I "%1"=="setup-target" (
    %POWERSHELL% "%HERE%G005_setup_target_debug.ps1" -Mode Net
    goto :eof
)
if /I "%1"=="revert" (
    %POWERSHELL% "%HERE%G005_setup_target_debug.ps1" -Mode Revert
    goto :eof
)
if /I "%1"=="gen" (
    python "%HERE%G005_generate_windbg_script.py"
    goto :eof
)
if /I "%1"=="capture" (
    python "%HERE%G005_generate_windbg_script.py"
    %POWERSHELL% "%HERE%G005_attach_capture.ps1" -DurationMinutes 15
    goto :eof
)
if /I "%1"=="parse" (
    python "%HERE%G005_parse_capture.py"
    goto :eof
)
if /I "%1"=="all" (
    python "%HERE%G005_generate_windbg_script.py"
    %POWERSHELL% "%HERE%G005_attach_capture.ps1" -DurationMinutes 15
    python "%HERE%G005_parse_capture.py"
    goto :eof
)

echo Usage: G005_capture.bat {setup-target^|revert^|gen^|capture^|parse^|all}
echo.
echo  setup-target : enable net kernel debug on this machine  (TARGET, admin, reboot required)
echo  revert       : restore BCD and disable kernel debug      (TARGET, admin)
echo  gen          : regenerate G005_capture.wdbg from JSON    (HOST or TARGET)
echo  capture      : run kd attached to target kernel          (HOST)
echo  parse        : aggregate G005_capture.log into summary   (HOST)
echo  all          : gen + capture + parse                     (HOST)
