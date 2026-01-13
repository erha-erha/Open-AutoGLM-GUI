@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PATH=%PATH%;D:\IDM\platform-tools-latest-windows\platform-tools
start "" "%~dp0venv\Scripts\pythonw.exe" "%~dp0gui_app.py"