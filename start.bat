@echo off
REM 发票勾选工具 - Windows 启动脚本
REM 双击此文件启动本地开发服务器

echo ============================================================
echo    发票勾选工具 - 本地开发模式
echo ============================================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8或更高版本
    echo.
    pause
    exit /b 1
)

echo [信息] 正在启动服务器...
echo.

REM 启动服务器
python run_local.py

pause
