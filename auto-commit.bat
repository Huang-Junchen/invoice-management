@echo off
REM 自动提交脚本 - Windows版本

cd /d D:\Project\Invoice

REM 检查是否有更改
git diff-index --quiet HEAD --
if %errorlevel% equ 0 (
    echo 没有检测到文件更改
    exit /b 0
)

REM 获取当前时间戳
for /f "tokens=2 delims==" %%a in ('wmic OS Get localdatetime /value') do set "dt=%%a"
set "timestamp=%dt:~0,4%-%dt:~4,2%-%dt:~6,2% %dt:~8,2%:%dt:~10,2%:%dt:~12,2%"

REM 添加所有更改
git add .

REM 提交更改
git commit -m "自动提交: %timestamp%"

echo ✅ 已自动提交更改
