# 发票勾选工具 - Docker部署指南

## 简介

本文档介绍如何将发票勾选工具部署到NAS上的Docker容器中。支持按日期管理数据、多设备访问、数据持久化保存。

## 系统要求

- Docker 20.10+
- Docker Compose 2.0+
- NAS系统：Synology DSM、QNAP QTS、或其他支持Docker的NAS

## 快速开始

### 方式一：使用SSH部署（推荐）

#### 1. SSH连接到NAS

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

将以下文件上传到NAS的 `/volume1/docker/invoice/` 目录：

```
invoice/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── file_service.py
│   │   └── invoice_service.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── parser.py
│   └── static/
│       └── index.html
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

**上传方法：**

**方法A：使用SCP上传**
```bash
# 在本地电脑执行
scp -r /mnt/d/Project/Invoice/* admin@nas-ip:/volume1/docker/invoice/
```

**方法B：使用File Station（Synology）**
1. 打开File Station
2. 导航到 `/docker/invoice`
3. 拖拽文件上传

**方法C：使用WinSCP**
1. 连接到NAS
2. 上传文件到目标目录

#### 4. 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑配置文件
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

### 方式二：使用Docker GUI（Synology）

#### 1. 安装Container Manager/Docker

- 打开套件中心
- 搜索并安装 "Container Manager" 或 "Docker"

#### 2. 创建项目

1. 打开Container Manager
2. 点击"项目" -> "创建"
3. 项目名称：`invoice-checker`
4. 路径：`/docker/invoice`
5. 粘贴以下docker-compose.yml内容：

```yaml
version: '3.8'

services:
  invoice-app:
    image: invoice-checker:latest
    container_name: invoice-checker
    restart: unless-stopped
    ports:
      - "8000:8000"
    volumes:
      - /volume1/docker/invoice/data:/data/invoices
    environment:
      - DATA_DIR=/data/invoices
      - TZ=Asia/Shanghai
```

#### 3. 构建镜像

1. 在Container Manager中选择"映像"
2. 点击"添加" -> "从Dockerfile添加"
3. 选择路径并构建

#### 4. 启动容器

点击"启动"按钮

## 配置说明

### 端口配置

默认使用端口 `8000`，如需修改：

```yaml
ports:
  - "8080:8000"  # 使用8080端口访问
```

### 数据路径配置

不同NAS的路径示例：

**Synology NAS:**
```env
DATA_PATH=/volume1/docker/invoice/data
```

**QNAP NAS:**
```env
DATA_PATH=/share/CACHEDEV1_DATA/docker/invoice/data
```

**群晖多路径示例:**
```env
DATA_PATH=/volume2/docker/invoice/data
```

### 时区配置

支持的标准时区：

```env
# 中国
TZ=Asia/Shanghai

# 其他常用时区
TZ=America/New_York
TZ=Europe/London
TZ=Asia/Tokyo
TZ=Australia/Sydney
```

## 使用指南

### 1. 创建日期数据

1. 点击"新建日期"按钮
2. 选择日期
3. 粘贴发票项目文本
4. 点击"创建"

**数据格式示例：**
```
梦蒂莎送卓越
黄米颗粒做26米

菲雨公主送创鑫
0.7咖啡植绒2件
黄米颗粒羊绒200米
```

### 2. 管理项目

- **浏览项目**：所有发票项目显示在列表中
- **勾选确认**：点击项目卡片即可标记为已完成
- **搜索项目**：在搜索框输入关键词过滤项目
- **自动保存**：修改后自动保存到服务器

### 3. 导出未完成项目

1. 点击"导出未完成项目"
2. 查看导出的内容
3. 复制到剪贴板或下载文件

### 4. 切换日期

使用顶部的日期选择器切换不同日期的数据。

## 数据管理

### 数据位置

所有数据保存在配置的 `DATA_PATH` 目录下，文件格式为 `{日期}.md`

例如：
```
/data/invoices/
├── 2026-01-21.md
├── 2026-01-20.md
├── 2026-01-19.md
└── ...
```

### 数据格式

每个日期文件是标准的Markdown格式：

```markdown
- [ ] 梦蒂莎送卓越
  黄米颗粒做26米

- [x] 菲雨公主送创鑫
  0.7咖啡植绒2件
  黄米颗粒羊绒200米

- [ ] 百创
  4米加厚佳积布黑色 387米
```

### 备份数据

**手动备份：**
```bash
# 打包数据
tar -czf invoice_backup_$(date +%Y%m%d).tar.gz /volume1/docker/invoice/data

# 备份到其他位置
cp invoice_backup_*.tar.gz /volume1/Backup/
```

**自动备份脚本：**

创建 `backup.sh`：
```bash
#!/bin/bash
# 备份脚本
BACKUP_DIR="/volume1/docker/invoice/backups"
DATA_DIR="/volume1/docker/invoice/data"
DATE=$(date +%Y%m%d_%H%M%S)

# 创建备份目录
mkdir -p $BACKUP_DIR

# 打包备份
tar -czf "$BACKUP_DIR/invoice_$DATE.tar.gz" -C $DATA_DIR .

# 保留最近30天的备份
find $BACKUP_DIR -name "invoice_*.tar.gz" -mtime +30 -delete

echo "备份完成: invoice_$DATE.tar.gz"
```

添加到crontab：
```bash
# 每天凌晨2点备份
0 2 * * * /volume1/docker/invoice/backup.sh
```

### 恢复数据

```bash
# 停止容器
docker-compose down

# 解压备份
tar -xzf invoice_backup_20260121.tar.gz -C /volume1/docker/invoice/data

# 重启容器
docker-compose up -d
```

## 维护命令

### 查看日志

```bash
# 实时查看日志
docker-compose logs -f

# 查看最近100行
docker-compose logs --tail=100

# 查看特定时间日志
docker-compose logs --since 2024-01-21
```

### 容器管理

```bash
# 重启容器
docker-compose restart

# 停止容器
docker-compose down

# 启动容器
docker-compose up -d

# 查看状态
docker-compose ps

# 查看资源占用
docker stats invoice-checker
```

### 进入容器

```bash
# 进入容器shell
docker-compose exec invoice-app bash

# 查看数据目录
docker-compose exec invoice-app ls -la /data/invoices
```

### 更新应用

当代码更新后（如新增文件导入功能），需要重新构建并更新容器：

#### 完整更新流程

```bash
# 1. 停止并删除旧容器（数据不会被删除）
docker-compose down

# 2. 上传新的代码文件到NAS
#    将更新后的文件上传到项目目录，主要包括：
#    - app/static/index.html（前端界面）
#    - app/main.py（后端API，如有更新）
#    - 其他相关文件

# 3. 重新构建镜像（不使用缓存）
docker-compose build --no-cache

# 4. 启动新容器
docker-compose up -d

# 5. 查看日志确认启动成功
docker-compose logs -f

# 6. 验证更新
#    访问 http://nas-ip:8000 检查新功能是否生效
```

#### 快速更新（仅小改动）

如果只修改了前端文件（如 index.html），可以快速重启：

```bash
# 重启容器
docker-compose restart

# 如果修改了Python代码，需要重新构建
docker-compose up -d --build
```

#### 更新注意事项

1. **数据安全**：更新过程中数据存储在映射的卷中，不会被删除
2. **备份建议**：更新前建议备份 `data` 目录
3. **检查版本**：访问 `http://nas-ip:8000/api/health` 查看版本信息
4. **清除缓存**：如果遇到问题，使用 `--no-cache` 参数重新构建
5. **文件权限**：更新后检查数据目录权限是否正确

#### 回滚到旧版本

如果新版本有问题，可以回滚：

```bash
# 1. 停止新容器
docker-compose down

# 2. 恢复旧代码文件
#    使用之前备份的代码文件替换当前文件

# 3. 重新构建并启动
docker-compose build --no-cache
docker-compose up -d
```

## 故障排查

### 问题1：容器无法启动

**检查日志：**
```bash
docker-compose logs invoice-app
```

**常见原因：**
1. 端口被占用
   ```bash
   # 检查端口占用
   netstat -tuln | grep 8000
   # 修改端口
   nano .env  # 修改 APP_PORT=8001
   ```

2. 目录权限问题
   ```bash
   # 修复权限
   chmod 777 /volume1/docker/invoice/data
   ```

### 问题2：无法访问Web界面

**检查清单：**

1. 容器是否运行
   ```bash
   docker-compose ps
   ```

2. 防火墙是否开放端口
   ```bash
   # Synology: 控制面板 -> 安全性 -> 防火墙
   # 添加规则允许端口8000
   ```

3. 测试连接
   ```bash
   curl http://localhost:8000/api/health
   ```

### 问题3：数据无法保存

**检查目录权限：**
```bash
# 查看权限
ls -la /volume1/docker/invoice/data

# 修改权限
chmod 755 /volume1/docker/invoice/data
chown -R 1024:1024 /volume1/docker/invoice/data
```

### 问题4：内存不足

**限制内存使用：**

修改 `docker-compose.yml`：
```yaml
services:
  invoice-app:
    deploy:
      resources:
        limits:
          memory: 512M
        reservations:
          memory: 256M
```

## 安全建议

### 1. 修改默认端口

```env
APP_PORT=8888  # 使用非标准端口
```

### 2. 局域网访问限制

在路由器中设置端口转发规则，仅允许局域网访问。

### 3. 定期备份

设置自动备份脚本，定期备份数据到其他位置。

### 4. 监控日志

定期检查日志，发现异常访问。

## 高级配置

### 使用HTTPS（可选）

创建 `nginx.conf`：
```nginx
events {
    worker_connections 1024;
}

http {
    server {
        listen 80;
        server_name your-domain.com;
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl;
        server_name your-domain.com;

        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;

        location / {
            proxy_pass http://invoice-app:8000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}
```

取消 `docker-compose.yml` 中nginx部分的注释并配置SSL证书。

### 数据迁移

从旧系统迁移数据：

```bash
# 停止容器
docker-compose down

# 复制旧数据到数据目录
cp /path/to/old/data/*.md /volume1/docker/invoice/data/

# 重启容器
docker-compose up -d
```

## API文档

启动应用后，访问以下地址查看完整API文档：

- Swagger UI: `http://nas-ip:8000/docs`
- ReDoc: `http://nas-ip:8000/redoc`

## 常见问题

### Q: 支持多少个并发用户？
A: FastAPI支持高并发，理论上可以支持数十个同时访问的用户。

### Q: 数据存储在数据库还是文件？
A: 当前版本使用文件系统存储（Markdown格式），简单可靠，易于备份。

### Q: 可以在手机上使用吗？
A: 可以，通过浏览器访问即可，界面支持响应式设计。

### Q: 如何升级到新版本？
A: 参考上述"更新应用"章节。

### Q: 数据丢失怎么办？
A: 使用备份文件恢复，参考"数据管理"章节。

### Q: 支持导出Excel吗？
A: 当前版本支持导出Markdown格式，可复制到Excel中。

## 技术支持

如有问题，请检查：
1. Docker日志
2. 本文档的故障排查章节
3. API文档中的示例

## 版本历史

- **v2.1.0** (2026-01-21)
  - 新增：创建日期时支持导入.md和.txt文件
  - 新增：文件导入功能，自动读取文件内容
  - 改进：更新说明文档，添加Docker容器更新指南

- **v2.0.0** (2026-01-21)
  - 初始Docker版本
  - 支持按日期管理
  - Web界面
  - 数据持久化
