# 🚀 快速开始

## 一键启动
```bash
./start.sh
```
或
```bash
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

## 常用命令

### 激活虚拟环境
```bash
source .venv/bin/activate
```

### 安装新包
```bash
pip install package-name
```

### 退出虚拟环境
```bash
deactivate
```

## 访问地址
- 前端界面: http://localhost:8000
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/health

## 文件说明
- `.venv/` - 虚拟环境目录（已隔离）
- `requirements.txt` - 项目依赖列表
- `UV_GUIDE.md` - uv详细使用指南
- `start.sh` - 一键启动脚本

## 环境状态
✅ Python 3.9.6
✅ FastAPI 0.109.0
✅ Uvicorn 0.27.0
✅ 所有依赖已安装

## 提示
- 看到 `(.venv)` 提示符表示环境已激活
- 修改代码后会自动重载（--reload模式）
- 按 Ctrl+C 停止服务
