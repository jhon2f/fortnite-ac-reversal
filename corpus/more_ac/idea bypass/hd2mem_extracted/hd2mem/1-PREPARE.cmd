@echo off
chcp 65001 >nul
title HD2 1-PREPARE
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp01-PREPARE.ps1"

