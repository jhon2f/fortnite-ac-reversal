@echo off
chcp 65001 >nul
title HD2 restore protection
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp03-RESTORE.ps1"

