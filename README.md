# 发票项目勾选工具

一个用于管理发票项目的Web应用，支持按日期管理、多设备访问、Docker部署。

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

### 使用Docker Compose（推荐）

1. 克隆项目
```bash
git clone <repository-url>
cd Invoice
```

2. 配置环境变量
```bash
cp .env.example .env
# 编辑 .env 文件，修改数据路径等配置
```

3. 启动服务
```bash
docker-compose up -d
```

4. 访问应用

打开浏览器访问 `http://localhost:8000`

### 本地开发

1. 安装依赖
```bash
pip install -r requirements.txt
```

2. 启动服务（推荐使用启动脚本）
```bash
# Windows 用户
python run_local.py
# 或双击 start.bat

# Linux/Mac 用户
python3 run_local.py
# 或运行 ./start.sh
```

3. 访问应用

打开浏览器访问 `http://localhost:8000`

📖 **详细说明**: 查看《本地开发说明.md》

## 项目结构

```
Invoice/
├── app/                        # 应用代码
│   ├── __init__.py
│   ├── main.py                 # FastAPI应用入口
│   ├── models.py               # 数据模型
│   ├── services/               # 业务逻辑层
│   │   ├── file_service.py     # 文件操作服务
│   │   └── invoice_service.py  # 发票处理服务
│   ├── utils/                  # 工具函数
│   │   └── parser.py           # Markdown解析
│   └── static/                 # 前端静态文件
│       └── index.html          # Web界面
├── data/                       # 数据存储目录（本地开发）
├── run_local.py               # 本地开发启动脚本 ⭐
├── start.bat                  # Windows快速启动
├── start.sh                   # Linux/Mac快速启动
├── .env.local                 # 本地开发配置示例
├── Dockerfile                  # Docker镜像配置
├── docker-compose.yml          # Docker编排配置
├── requirements.txt            # Python依赖
├── .env.example               # 环境变量模板
├── README.md                  # 本文件
├── 本地开发说明.md            # 本地开发详细文档
├── 使用说明.md                # 使用说明
└── Docker部署说明.md          # Docker部署文档
```

## 数据格式

应用使用Markdown格式存储数据：

```markdown
- [ ] 梦蒂莎送卓越
  黄米颗粒做26米

- [x] 菲雨公主送创鑫
  0.7咖啡植绒2件
  黄米颗粒羊绒200米
```

- `- [ ]` 表示未完成
- `- [x]` 表示已完成
- 项目之间用空行分隔

## API文档

启动应用后访问：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 主要API端点

| 方法 | 端点 | 描述 |
|------|------|------|
| GET | `/api/dates` | 获取所有日期列表 |
| GET | `/api/invoices/{date}` | 获取指定日期的发票数据 |
| POST | `/api/invoices/{date}` | 创建新日期的数据 |
| PUT | `/api/invoices/{date}` | 更新指定日期的数据 |
| DELETE | `/api/invoices/{date}` | 删除指定日期的数据 |
| GET | `/api/invoices/{date}/export` | 导出未完成项目 |
| GET | `/api/stats` | 获取全局统计信息 |

## 使用场景

### 核对前一天发票

1. 导出前一天的所有发票项目
2. 逐个勾选已完成的发票
3. 导出未完成项目，处理遗漏

### 多地办公

1. 部署到NAS或云服务器
2. 在任何地点通过浏览器访问
3. 实时同步数据

### 团队协作

1. 共享访问地址
2. 多人同时确认项目
3. 自动保存更改

## 配置说明

### 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| DATA_DIR | 数据存储目录 | /data/invoices |
| APP_PORT | 应用端口 | 8000 |
| TZ | 时区 | Asia/Shanghai |

### 数据目录结构

```
/data/invoices/
├── 2026-01-21.md
├── 2026-01-20.md
├── 2026-01-19.md
└── ...
```

## 部署到NAS

详细的NAS部署指南请参考：[Docker部署说明.md](Docker部署说明.md)

### 支持的NAS系统

- Synology (群晖)
- QNAP (威联通)
- 其他支持Docker的NAS系统

## 备份与恢复

### 备份

```bash
# 手动备份
tar -czf backup_$(date +%Y%m%d).tar.gz /path/to/data

# 使用Docker卷备份
docker run --rm -v invoice_data:/data -v $(pwd):/backup alpine tar -czf /backup/backup.tar.gz /data
```

### 恢复

```bash
# 停止容器
docker-compose down

# 解压备份
tar -xzf backup_20260121.tar.gz -C /path/to/data

# 重启容器
docker-compose up -d
```

## 常见问题

### Q: 数据会丢失吗？
A: 数据保存在配置的目录中，只要不删除该目录，数据不会丢失。建议定期备份。

### Q: 支持多少并发用户？
A: 基于FastAPI，可以支持数十个并发用户。

### Q: 可以在手机上使用吗？
A: 可以，界面支持响应式设计，在手机浏览器中完美运行。

### Q: 如何升级？
A: 参考 `Docker部署说明.md` 中的"更新应用"章节。

## 技术栈

- **后端**: FastAPI (Python 3.11+)
- **前端**: HTML + Vue.js 3
- **部署**: Docker + Docker Compose
- **存储**: 文件系统 (Markdown格式)

## 开发

### 本地运行开发服务器

**推荐方式：使用启动脚本**
```bash
# Windows
python run_local.py

# Linux/Mac
python3 run_local.py
```

**传统方式：**
```bash
# 安装依赖
pip install -r requirements.txt

# 运行开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

📖 **详细开发文档**: 查看《本地开发说明.md》

### 运行测试

```bash
# 安装测试依赖
pip install pytest pytest-asyncio httpx

# 运行测试
pytest tests/
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 更新日志

### v2.0.0 (2026-01-21)
- 完整的Web应用版本
- 支持按日期管理
- Docker部署支持
- 多设备访问
- 自动保存功能

### v1.0.0
- 初始版本
- 命令行工具
- 单页面Web应用
