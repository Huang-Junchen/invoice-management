#!/bin/bash
# 发票管理系统启动脚本

echo "🚀 启动发票管理系统..."

# 激活虚拟环境
source .venv/bin/activate

# 启动服务
echo "✅ 虚拟环境已激活"
echo "📡 启动FastAPI服务..."
echo "🌐 访问地址: http://localhost:8000"
echo ""

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
