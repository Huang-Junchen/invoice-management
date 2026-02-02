#!/bin/bash
# 发票管理系统启动脚本

echo "🚀 启动发票管理系统..."

# 检查虚拟环境是否存在
if [ ! -d ".venv" ]; then
    echo "⚠️  虚拟环境不存在，正在创建..."
    python3 -m venv .venv
    echo "✅ 虚拟环境已创建"
fi

# 激活虚拟环境
source .venv/bin/activate

# 检查 uvicorn 是否已安装
if ! python3 -c "import uvicorn" 2>/dev/null; then
    echo "⚠️  依赖未安装，正在安装..."
    pip install -r requirements.txt
    echo "✅ 依赖已安装"
fi

# 启动服务
echo "✅ 虚拟环境已激活"
echo "📡 启动FastAPI服务..."
echo "🌐 访问地址: http://localhost:8000"
echo ""

python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
