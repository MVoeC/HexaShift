@echo off
chcp 65001 >nul
echo ========================================
echo   进制转换工具 - Number Base Converter
echo ========================================
echo.

echo [1/3] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 错误: 未找到Python，请先安装Python 3.7+
    echo.
    pause
    exit /b 1
)
python --version
echo ✓ Python环境正常
echo.

echo [2/3] 检查依赖包...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖包...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ✗ 依赖包安装失败
        pause
        exit /b 1
    )
)
echo ✓ 依赖包已安装
echo.

echo [3/3] 启动服务器...
echo.
echo ========================================
echo   服务器正在启动...
echo   访问地址: http://localhost:5000
echo   按 Ctrl+C 停止服务器
echo ========================================
echo.

python app.py

pause

