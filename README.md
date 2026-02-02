# 发票项目勾选工具

一个用于管理发票项目的 Web 应用，支持按日期管理、多设备访问、Docker 部署。

## 功能特点

- 📅 **按日期管理** - 自动按日期组织发票项目
- ✅ **便捷勾选** - 点击即可完成/取消项目确认
- 🔍 **智能搜索** - 实时搜索过滤项目
- 📊 **进度统计** - 实时显示完成进度
- 📤 **灵活导出** - 支持复制或下载未完成项目
- 🌐 **多设备访问** - Web界面，支持手机、平板、电脑
- 💾 **数据持久化** - 自动保存到服务器
- 🐳 **Docker部署** - 一键部署到NAS

## 快速开始

### Docker 部署（推荐用于生产环境）

```bash
# 启动服务
docker-compose up -d

# 访问应用
# 浏览器打开 http://localhost:8000
```

### 本地运行（推荐用于开发和测试）

**一键启动：**

```bash
./start.sh
```

**手动启动：**

```bash
# 激活虚拟环境
source .venv/bin/activate

# 安装依赖（首次运行）
pip install -r requirements.txt

# 启动服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**访问应用：**
- 前端界面: http://localhost:8000
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/health

## 目录

- [项目结构](#项目结构)
- [使用说明](#使用说明)
- [本地开发](#本地开发)
- [Docker 部署](#docker-部署)
- [API 文档](#api-文档)
- [数据管理](#数据管理)
- [常见问题](#常见问题)

## 项目结构

```
Invoice/
├── app/                        # 应用代码
│   ├── __init__.py
│   ├── main.py                 # FastAPI应用入口
│   ├── models.py               # 数据模型（Pydantic）
│   ├── services/               # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── file_service.py     # 文件操作服务
│   │   └── invoice_service.py  # 发票处理服务
│   ├── utils/                  # 工具函数
│   │   ├── __init__.py
│   │   └── parser.py           # Markdown解析器
│   └── static/                 # 前端静态文件
│       └── index.html          # Vue.js单页应用
├── data/                       # 数据存储目录（本地开发）
├── backups/                    # 备份目录
├── .venv/                      # 虚拟环境目录（自动创建）
├── start.sh                    # 快速启动脚本
├── Dockerfile                  # Docker镜像配置
├── docker-compose.yml          # Docker编排配置
├── requirements.txt            # Python依赖列表
├── .env.example               # 环境变量模板
├── .env.local                 # 本地开发配置示例
├── .dockerignore              # Docker构建忽略文件
├── .gitignore                 # Git忽略文件
└── README.md                  # 本文件
```

## 使用说明

### 数据格式

应用支持两种数据格式：

**普通文本格式：**

```
梦蒂莎送卓越
黄米颗粒做26米

菲雨公主送创鑫
0.7咖啡植绒2件
黄米颗粒羊绒200米
```

**Markdown 勾选框格式：**

```markdown
- [ ] 梦蒂莎送卓越
  黄米颗粒做26米

- [x] 菲雨公主送创鑫
  0.7咖啡植绒2件
  黄米颗粒羊绒200米
```

说明：
- 项目之间用**空行**分隔
- 每个项目的第一行是标题
- 后续行是项目详情
- `- [ ]` 表示未完成
- `- [x]` 表示已完成

### 创建和管理日期

#### 选择已有日期
- 在"选择日期"下拉框中选择一个已有日期
- 系统会自动加载该日期的发票项目

#### 创建新日期
1. 点击"+ 新建日期"按钮
2. 选择日期（默认为今天）
3. 选择导入方式：
   - **导入文件**：点击"选择文件"，选择 .md 或 .txt 格式的发票文件
   - **直接输入**：在文本框中手动输入或粘贴发票项目
4. 点击"创建"按钮

#### 删除日期
- 点击"删除日期"按钮可删除当前日期的所有数据

### 确认项目

- **浏览项目**：所有发票项目将显示在列表中
- **搜索项目**：在搜索框输入关键词，实时过滤项目
- **勾选确认**：点击项目卡片即可标记为已完成（绿色）
- **取消勾选**：再次点击已完成的卡片可取消确认
- **自动保存**：修改后1秒自动保存到服务器

### 导出未完成项目

1. 点击"📤 导出未完成项目"按钮
2. 查看导出的未完成项目列表
3. 选择操作方式：
   - **📋 复制到剪贴板**：复制后可粘贴到其他应用
   - **💾 下载文件**：下载为 .md 文件保存

**导出格式示例：**

```markdown
# 未完成发票项目
==================================================

1. 梦蒂莎送卓越
黄米颗粒做26米
------------------------------

2. 菲雨公主送创鑫
0.7咖啡植绒2件
黄米颗粒羊绒200米
------------------------------
```

如果所有项目都已完成，将显示：

```markdown
# 所有发票项目已完成
==================================================
🎉 恭喜！所有项目都已确认完成！
```

## 本地开发

### 系统要求

- Python 3.8 或更高版本
- pip 包管理器

### 快速启动

**最简单的方式：**

```bash
./start.sh
```

**手动启动：**

```bash
# 激活虚拟环境
source .venv/bin/activate

# 启动服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 安装依赖

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

如果安装失败，可使用国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 常用命令

**激活虚拟环境：**

```bash
source .venv/bin/activate
```

**安装新包：**

```bash
pip install package-name
```

**退出虚拟环境：**

```bash
deactivate
```

### 配置选项

**修改端口：**

```bash
python -m uvicorn app.main:app --reload --port 8080
```

**仅本机访问：**

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1
```

**允许局域网访问：**

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0
```

### 开发工作流

- **修改前端代码**：编辑 `app/static/index.html`，保存后会自动重载
- **修改后端代码**：编辑 `app/` 目录下的Python文件，保存后会自动重载
- **测试数据**：测试数据保存在 `data/` 目录，可以手动创建 .md 文件测试

### 常见问题

**Q: 端口被占用怎么办？**

```bash
# 使用其他端口
python -m uvicorn app.main:app --reload --port 8080
```

**Q: 如何允许局域网访问？**

```bash
# 监听所有网络接口
python -m uvicorn app.main:app --reload --host 0.0.0.0
```

**Q: 数据存在哪里？**

A: 本地模式数据存在项目根目录的 `data/` 文件夹。

## Docker 部署

### 系统要求

- Docker 20.10+
- Docker Compose 2.0+
- NAS系统：Synology DSM、QNAP QTS、或其他支持Docker的NAS

### 快速部署

#### 1. SSH 连接到 NAS

```bash
# Synology NAS
ssh admin@your-nas-ip

# QNAP NAS
ssh admin@your-nas-ip
```

#### 2. 创建项目目录

```bash
# 创建项目目录
mkdir -p /volume1/docker/invoice
cd /volume1/docker/invoice

# 创建子目录
mkdir -p data backups
```

#### 3. 上传项目文件

将以下文件上传到 NAS 的 `/volume1/docker/invoice/` 目录：

```
invoice/
├── app/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

**使用 SCP 上传：**

```bash
scp -r Invoice/* admin@nas-ip:/volume1/docker/invoice/
```

**使用 File Station（Synology）：**
1. 打开 File Station
2. 导航到 `/docker/invoice`
3. 拖拽文件上传

#### 4. 配置环境变量

```bash
cp .env.example .env
nano .env
```

编辑 `.env` 文件：

```env
# 数据目录路径（使用绝对路径）
DATA_PATH=/volume1/docker/invoice/data

# 应用端口
APP_PORT=8000

# 时区
TZ=Asia/Shanghai
```

#### 5. 启动容器

```bash
# 构建并启动
docker-compose up -d

# 查看日志
docker-compose logs -f

# 检查状态
docker-compose ps
```

#### 6. 访问应用

打开浏览器访问：`http://nas-ip:8000`

### 配置说明

**端口配置：**

默认使用端口 `8000`，如需修改：

```yaml
ports:
  - "8080:8000"  # 使用8080端口访问
```

**数据路径配置：**

不同 NAS 的路径示例：

**Synology NAS:**

```env
DATA_PATH=/volume1/docker/invoice/data
```

**QNAP NAS:**

```env
DATA_PATH=/share/CACHEDEV1_DATA/docker/invoice/data
```

**时区配置：**

```env
# 中国
TZ=Asia/Shanghai

# 其他常用时区
TZ=America/New_York
TZ=Europe/London
TZ=Asia/Tokyo
```

### 维护命令

**查看日志：**

```bash
# 实时查看日志
docker-compose logs -f

# 查看最近100行
docker-compose logs --tail=100
```

**容器管理：**

```bash
# 重启容器
docker-compose restart

# 停止容器
docker-compose down

# 启动容器
docker-compose up -d

# 查看状态
docker-compose ps
```

**更新应用：**

```bash
# 1. 停止并删除旧容器
docker-compose down

# 2. 上传新的代码文件

# 3. 重新构建镜像
docker-compose build --no-cache

# 4. 启动新容器
docker-compose up -d

# 5. 查看日志
docker-compose logs -f
```

### 故障排查

**容器无法启动：**

```bash
# 检查日志
docker-compose logs invoice-app

# 检查端口占用
netstat -tuln | grep 8000

# 修复权限
chmod 777 /volume1/docker/invoice/data
```

**无法访问 Web 界面：**

```bash
# 检查容器状态
docker-compose ps

# 测试连接
curl http://localhost:8000/api/health
```

## API 文档

启动应用后访问：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 主要 API 端点

| 方法 | 端点 | 描述 |
|------|------|------|
| GET | `/api/dates` | 获取所有日期列表 |
| GET | `/api/invoices/{date}` | 获取指定日期的发票数据 |
| POST | `/api/invoices/{date}` | 创建新日期的数据 |
| PUT | `/api/invoices/{date}` | 更新指定日期的数据 |
| DELETE | `/api/invoices/{date}` | 删除指定日期的数据 |
| GET | `/api/invoices/{date}/export` | 导出未完成项目 |
| GET | `/api/stats` | 获取全局统计信息 |

## 数据管理

### 数据位置

所有数据保存在配置的数据目录下，文件格式为 `{日期}.md`

**Docker 部署：**

```
/data/invoices/
├── 2026-01-21.md
├── 2026-01-20.md
└── ...
```

**本地开发：**

```
data/
├── 2026-01-21.md
├── 2026-01-20.md
└── ...
```

### 备份数据

**手动备份：**

```bash
# 打包数据
tar -czf invoice_backup_$(date +%Y%m%d).tar.gz /path/to/data

# 备份到其他位置
cp invoice_backup_*.tar.gz /backup/location/
```

**自动备份脚本：**

创建 `backup.sh`：

```bash
#!/bin/bash
BACKUP_DIR="/path/to/backups"
DATA_DIR="/path/to/data"
DATE=$(date +%Y%m%d_%H%M%S)

# 创建备份目录
mkdir -p $BACKUP_DIR

# 打包备份
tar -czf "$BACKUP_DIR/invoice_$DATE.tar.gz" -C $DATA_DIR .

# 保留最近30天的备份
find $BACKUP_DIR -name "invoice_*.tar.gz" -mtime +30 -delete

echo "备份完成: invoice_$DATE.tar.gz"
```

添加到 crontab：

```bash
# 每天凌晨2点备份
0 2 * * * /path/to/backup.sh
```

### 恢复数据

```bash
# 停止容器（Docker）
docker-compose down

# 解压备份
tar -xzf invoice_backup_20260121.tar.gz -C /path/to/data

# 重启容器（Docker）
docker-compose up -d
```

## 常见问题

### Q: 支持哪些浏览器？
A: 支持所有现代浏览器，包括 Chrome、Firefox、Safari、Edge 等。

### Q: 数据会丢失吗？
A: 数据保存在配置的目录中，只要不删除该目录，数据不会丢失。建议定期备份。

### Q: 支持多少并发用户？
A: 基于 FastAPI，可以支持数十个并发用户。

### Q: 可以在手机上使用吗？
A: 可以，界面支持响应式设计，在手机和平板上也能正常使用。

### Q: 如何在不同设备间同步数据？
A: 数据保存在服务器上，在局域网内任何设备访问服务器地址即可看到相同的数据。

### Q: 如何导入已有的发票文件？
A: 在创建新日期时，点击"选择文件"按钮，选择 .md 或 .txt 格式的发票文件即可自动导入。

### Q: 如何升级？
A: Docker 部署参考"更新应用"章节；本地开发直接拉取最新代码即可。

### Q: 文件大小有限制吗？
A: 建议单个文件不超过 10MB，包含的项目数量不超过 1000 个。

### Q: 看到 `(.venv)` 提示符是什么意思？
A: 表示虚拟环境已激活，可以正常使用 Python 和已安装的包。

### Q: 如何停止服务？
A: 按 Ctrl+C 停止服务。

## 使用场景

### 每日发票核对

1. 每天创建新日期
2. 导入当天的发票项目文件
3. 逐个勾选已完成的发票
4. 查看完成进度统计
5. 导出未完成项目处理遗漏

### 局域网团队协作

1. 在一台电脑上启动服务：`python -m uvicorn app.main:app --reload --host 0.0.0.0`
2. 团队成员通过浏览器访问 `http://服务器IP:8000`
3. 多人同时查看和更新发票状态
4. 自动保存，实时同步

### NAS 部署（推荐）

1. 使用 Docker 在 NAS 上部署应用
2. 配置端口和数据路径
3. 通过局域网随时访问
4. 数据持久化保存在 NAS 上

## 技术栈

- **后端**: FastAPI (Python 3.11+)
- **前端**: HTML + Vue.js 3
- **部署**: Docker + Docker Compose
- **存储**: 文件系统 (Markdown 格式)
- **开发服务器**: Uvicorn

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 更新日志

### v2.1.1 (2026-02-02)
- 清理项目结构，删除冗余文件
  - 删除 get-pip.py（非项目必需）
  - 删除 invoice-checker.html（旧版前端）
- 更新 README.md，完善项目结构说明
- 确保文档与实际项目文件一致

### v2.1.0 (2026-02-02)
- 重构代码结构，移除旧的命令行工具
- 优化文件导入和导出功能
- 改进本地开发体验
- 整合文档到单一 README
- 简化启动方式，统一使用 start.sh

### v2.0.0 (2026-01-21)
- 完整的 Web 应用版本
- 支持按日期管理发票项目
- Docker 部署支持
- 多设备访问和自动保存
