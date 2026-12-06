@echo off
setlocal

set VSWHERE="C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe"
for /f "usebackq tokens=*" %%i in (`%VSWHERE% -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VS=%%i
call "%VS%\VC\Auxiliary\Build\vcvars64.bat"

set SRC=%~dp0
set MINHOOK=%SRC%..\minhook-master

cl -nologo -W4 -O2 -MD -I"%MINHOOK%\include" -I"%MINHOOK%\src" ^
  "%SRC%ioctl_logger.c" "%MINHOOK%\src\hook.c" "%MINHOOK%\src\buffer.c" "%MINHOOK%\src\trampoline.c" "%MINHOOK%\src\hde\hde64.c" ^
  -link -DLL -OUT:"%SRC%ioctl_logger.dll"

cl -nologo -W4 -O2 -MD "%SRC%injector.c" -link -OUT:"%SRC%injector.exe"

echo Build complete.
