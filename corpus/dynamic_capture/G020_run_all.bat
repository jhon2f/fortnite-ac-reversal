@echo off
rem ============================================================================
rem  G020_run_all.bat  --  one-shot orchestrator for the G020 gap-close capture.
rem
rem  Phase 1 : start the ETW image-load trace.
rem  Phase 2 : wait for the operator to launch Fortnite (or whatever target).
rem  Phase 3 : while the trace is running, prompt the operator to kick off
rem            the Frida resolver hook against a chosen PID / name / spawn.
rem  Phase 4 : operator presses a key to stop, we export the ETW trace.
rem  Phase 5 : operator picks a .jsonl to reduce via G020_parse_resolver_hits.py
rem
rem  Admin required (ETW kernel-provider session).
rem  Reversal: only artifacts are files under .\captures\; the ETW session
rem  is stopped at Phase 4 and nothing persists in the OS.
rem ============================================================================

setlocal EnableDelayedExpansion
set ROOT=%~dp0
set PS=powershell -NoProfile -ExecutionPolicy Bypass

rem --- admin check ------------------------------------------------------------
net session >nul 2>&1
if errorlevel 1 (
    echo [G020] Must run elevated. Right-click, Run as administrator.
    exit /b 1
)

echo [G020] Root: %ROOT%
echo.

rem --- Phase 1 ---------------------------------------------------------------
echo [G020] Phase 1: starting ETW image-load trace...
%PS% -File "%ROOT%G020_capture_image_load_etw.ps1" -Action Start
if errorlevel 1 (
    echo [G020] ETW start failed.
    exit /b 2
)
echo.

rem --- Phase 2 ---------------------------------------------------------------
echo [G020] Phase 2: launch Fortnite / your target now.
echo         The ETW trace will keep running in the background.
echo         Press any key once the game is in the main menu.
pause >nul
echo.

rem --- Phase 3 ---------------------------------------------------------------
echo [G020] Phase 3: scanning for live stub hosts...
%PS% -File "%ROOT%G020_find_stub_processes.ps1"
echo.
echo [G020] Pick a target for the Frida hook (copy a PID from above).
echo         To attach by PID    : enter a number
echo         To spawn by name    : type "spawn <full exe path>"
echo         To use test harness : type "harness"
echo         To skip Frida phase : type "skip"
set /p TARGET="target> "

if /i "!TARGET!"=="skip" (
    echo [G020] Skipping Frida phase.
    goto :phase4
)
if /i "!TARGET!"=="harness" (
    start "G020 Frida (harness)" cmd /k "python ""%ROOT%G020_hook_resolver_frida.py"" --test-harness"
    goto :frida_running
)
echo !TARGET! | findstr /b /i "spawn " >nul
if not errorlevel 1 (
    set SPAWN_PATH=!TARGET:~6!
    start "G020 Frida (spawn)" cmd /k "python ""%ROOT%G020_hook_resolver_frida.py"" --spawn ""!SPAWN_PATH!"""
    goto :frida_running
)
rem assume PID
start "G020 Frida (pid !TARGET!)" cmd /k "python ""%ROOT%G020_hook_resolver_frida.py"" --pid !TARGET!"

:frida_running
echo [G020] Frida window launched. Let it capture while you play.
echo         When you are done, come back and press any key here.
pause >nul

:phase4
rem --- Phase 4 ---------------------------------------------------------------
echo.
echo [G020] Phase 4: stopping ETW trace and exporting CSV / XML...
%PS% -File "%ROOT%G020_capture_image_load_etw.ps1" -Action Stop
echo.

rem --- Phase 5 ---------------------------------------------------------------
echo [G020] Phase 5: reducing any Frida JSONL in .\captures\ ...
for %%f in ("%ROOT%captures\eac_resolver_hits_*.jsonl") do (
    python "%ROOT%G020_parse_resolver_hits.py" "%%f"
)
echo.
echo [G020] All artifacts:
dir /b "%ROOT%captures\"
echo.
echo [G020] Done.
endlocal
