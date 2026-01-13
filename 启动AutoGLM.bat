@echo off
chcp 65001 >nul
cd /d "%~dp0"
call venv\Scripts\activate.bat
echo.
echo ============================================
echo   Open-AutoGLM 手机智能助理
echo ============================================
echo.
echo 使用方法:
echo   1. 交互模式: python main.py --base-url URL --model MODEL
echo   2. 指定任务: python main.py --base-url URL "你的任务"
echo.
echo 示例 (使用智谱 BigModel API):
echo   python main.py --base-url https://open.bigmodel.cn/api/paas/v4 --model "autoglm-phone" --apikey "你的API密钥" "打开美团搜索火锅店"
echo.
echo ============================================
echo.
cmd /k