# UV 使用指南

本项目使用 [uv](https://github.com/astral-sh/uv) 作为Python包管理工具。

## 什么是 uv？

uv 是一个极速的Python包管理器，由 Astral（开发ruff的公司）开发，比pip快10-100倍。

## 快速开始

### 1. 激活虚拟环境

```bash
source .venv/bin/activate
```

### 2. 安装新依赖

```bash
# 使用uv安装（推荐，速度更快）
.venv/bin/pip install package-name

# 或使用标准pip
pip install package-name
```

### 3. 导出依赖

```bash
pip freeze > requirements.txt
```

### 4. 运行项目

```bash
# 方式1: 使用启动脚本
./start.sh

# 方式2: 直接运行
source .venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 优势

- ⚡ **极速安装**：比pip快10-100倍
- 🔒 **隔离环境**：每个项目独立的Python环境
- 💾 **节省空间**：使用硬链接，避免重复下载
- 🛡️ **依赖锁定**：确保团队环境一致

## 常用命令

```bash
# 查看已安装的包
pip list

# 查看包详情
pip show package-name

# 更新uv
pip install --upgrade uv

# 删除虚拟环境（重新创建）
rm -rf .venv
python3 -m uv venv --seed
```

## 注意事项

1. **每次使用前都要激活虚拟环境**：`source .venv/bin/activate`
2. **提示符变化**：激活后会显示 `(.venv)` 前缀
3. **退出虚拟环境**：输入 `deactivate`
4. **项目已配置**：虚拟环境在 `.venv/` 目录，已在 `.gitignore` 中

## 故障排查

### 命令找不到
```bash
# 确保已激活虚拟环境
source .venv/bin/activate

# 验证Python路径
which python
# 应该输出: /Users/huangjunchen/Projects/invoice/.venv/bin/python
```

### 重新安装环境
```bash
rm -rf .venv
python3 -m uv venv --seed
source .venv/bin/activate
pip install -r requirements.txt
```
