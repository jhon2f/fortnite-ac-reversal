@echo off
chcp 65001 >nul
title HD2 2-MEMORY
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp02-MEMORY.ps1"

