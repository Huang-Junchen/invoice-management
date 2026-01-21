#!/bin/bash
# 发票勾选工具 - Linux/Mac 启动脚本
# 运行: ./start.sh 或 bash start.sh

echo "============================================================"
echo "   发票勾选工具 - 本地开发模式"
echo "============================================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未找到Python3，请先安装Python 3.8或更高版本"
    echo ""
    exit 1
fi

echo "[信息] 正在启动服务器..."
echo ""

# 启动服务器
python3 run_local.py
