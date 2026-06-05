@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   玖树电子 - 外贸客户搜索工具
echo ============================================
echo.
python hunter.py
pause
