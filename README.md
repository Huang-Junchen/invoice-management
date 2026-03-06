# Invoice - 发票项目勾选工具

管理发票项目的 Web 应用，支持按日期管理、多设备访问、Docker 部署。

## ✨ 功能特性

- 📅 **按日期管理** - 自动按日期组织发票项目
- ✅ **便捷勾选** - 点击即可完成/取消项目确认
- 🔍 **智能搜索** - 实时搜索过滤项目
- 📊 **进度统计** - 实时显示完成进度
- 📤 **灵活导出** - 支持复制或下载未完成项目
- 🌐 **多设备访问** - Web 界面，支持手机、平板、电脑
- 💾 **数据持久化** - 自动保存到服务器
- 🐳 **Docker 部署** - 一键部署到 NAS

## 🚀 快速开始

### 本地运行

**推荐使用 uv：**
```bash
# 安装依赖（首次运行）
uv sync

# 启动服务
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**或使用快速启动脚本：**
```bash
./start.sh
```

访问：http://localhost:8000

### Docker 部署

```bash
# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

访问：http://your-nas-ip:8000

## 📖 使用说明

### 数据格式

**普通文本格式：**
```
客户A送客户B
产品X 26米

客户C送客户D
产品Y 2件
产品Z 200米
```

**Markdown 勾选框格式：**
```markdown
- [ ] 客户A送客户B
  产品X 26米

- [x] 客户C送客户D
  产品Y 2件
  产品Z 200米
```

说明：
- 项目之间用**空行**分隔
- 每个项目的第一行是标题
- 后续行是项目详情
- `- [ ]` 表示未完成，`- [x]` 表示已完成

### 创建和管理日期

1. **选择已有日期**：在下拉框中选择
2. **创建新日期**：点击"+ 新建日期"，选择日期，导入文件或直接输入
3. **删除日期**：点击"删除日期"按钮

### 勾选确认

- 浏览项目列表
- 搜索框实时过滤
- 点击项目卡片标记为已完成（绿色）
- 再次点击取消确认
- 修改后 1 秒自动保存

### 导出未完成项目

1. 点击"📤 导出未完成项目"按钮
2. 选择"📋 复制到剪贴板"或"💾 下载文件"

## 📁 项目结构

```
Invoice/
├── app/                        # 应用代码
│   ├── main.py                 # FastAPI 应用入口
│   ├── models.py               # 数据模型
│   ├── services/               # 业务逻辑层
│   ├── utils/                  # 工具函数
│   └── static/                 # 前端静态文件
│       └── index.html          # Vue.js 单页应用
├── data/                       # 数据存储目录
├── backups/                    # 备份目录
├── Dockerfile                  # Docker 配置
├── docker-compose.yml          # Docker 编排
├── requirements.txt            # Python 依赖
└── README.md                   # 本文件
```

## 🐳 Docker 部署

### NAS 部署（Synology/QNAP）

```bash
# SSH 连接到 NAS
ssh admin@your-nas-ip

# 创建项目目录
mkdir -p /volume1/docker/invoice
cd /volume1/docker/invoice

# 上传项目文件（Invoice/, Dockerfile, docker-compose.yml, requirements.txt）

# 配置环境变量
cp .env.example .env
nano .env

# 编辑内容
DATA_PATH=/volume1/docker/invoice/data
APP_PORT=8000
TZ=Asia/Shanghai

# 启动容器
docker-compose up -d
```

访问：http://your-nas-ip:8000

### 维护命令

```bash
# 查看日志
docker-compose logs -f

# 重启容器
docker-compose restart

# 停止容器
docker-compose down

# 更新应用
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## 💾 数据管理

### 数据位置

**本地开发：** `data/`
**Docker 部署：** `/data/invoices/`

### 备份数据

```bash
# 手动备份
tar -czf invoice_backup_$(date +%Y%m%d).tar.gz /path/to/data

# 自动备份（添加到 crontab）
0 2 * * * /path/to/backup.sh
```

### 恢复数据

```bash
# 停止容器
docker-compose down

# 解压备份
tar -xzf invoice_backup_20260121.tar.gz -C /path/to/data

# 重启容器
docker-compose up -d
```

## 🛠️ 开发

### 安装依赖

```bash
source .venv/bin/activate
pip install -r requirements.txt

# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 常用命令

```bash
# 修改端口
python -m uvicorn app.main:app --reload --port 8080

# 仅本机访问
python -m uvicorn app.main:app --reload --host 127.0.0.1
```

## 🐛 故障排除

**Q: 端口被占用？**
```bash
# 使用其他端口
python -m uvicorn app.main:app --reload --port 8080
```

**Q: 容器无法启动？**
```bash
# 检查日志
docker-compose logs invoice-app

# 检查端口占用
netstat -tuln | grep 8000

# 修复权限
chmod 777 /volume1/docker/invoice/data
```

**Q: 数据会丢失吗？**
A: 数据保存在配置的目录中，只要不删除该目录，数据不会丢失。建议定期备份。

**Q: 支持多少并发用户？**
A: 基于 FastAPI，可以支持数十个并发用户。

## 📄 License

MIT License

## 📝 更新日志

### v2.1.1 (2026-02-02)
- 清理项目结构，删除冗余文件
- 更新 README.md

### v2.1.0 (2026-02-02)
- 重构代码结构
- 优化文件导入和导出功能
- 简化启动方式

### v2.0.0 (2026-01-21)
- 完整的 Web 应用版本
- 按日期管理发票项目
- Docker 部署支持
