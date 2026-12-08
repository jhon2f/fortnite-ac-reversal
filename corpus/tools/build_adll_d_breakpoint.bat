@echo off
call "C:\Program Files\Microsoft Visual Studio\18\Community\VC\Auxiliary\Build\vcvars64.bat" || exit /b 1
cl -nologo -std:c++20 -W4 -WX -permissive- -utf-8 ./tools\adll_d_breakpoint.cpp -Fe:./tools\adll_d_breakpoint.exe || exit /b 1
