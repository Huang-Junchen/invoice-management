#!/usr/bin/env python3
"""
本地开发测试启动脚本
用于在本地环境中快速启动和测试发票勾选工具
"""
import os
import sys
import uvicorn
import logging
from pathlib import Path

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def check_environment():
    """检查本地开发环境"""
    logger.info("检查本地开发环境...")

    # 检查Python版本
    if sys.version_info < (3, 8):
        logger.error("Python版本过低，需要3.8或更高版本")
        return False

    # 检查必要的依赖
    required_packages = ['fastapi', 'uvicorn']
    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        logger.error(f"缺少依赖包: {', '.join(missing_packages)}")
        logger.info("请运行: pip install -r requirements.txt")
        return False

    # 创建本地数据目录
    local_data_dir = Path(__file__).parent / 'data'
    local_data_dir.mkdir(exist_ok=True)
    logger.info(f"本地数据目录: {local_data_dir}")

    return True


def main():
    """主函数"""
    print("=" * 60)
    print("🚀 发票勾选工具 - 本地开发模式")
    print("=" * 60)
    print()

    # 检查环境
    if not check_environment():
        sys.exit(1)

    # 配置服务器
    host = os.getenv('HOST', '127.0.0.1')
    port = int(os.getenv('PORT', '8000'))
    reload = os.getenv('RELOAD', 'true').lower() == 'true'

    print()
    print("📋 配置信息:")
    print(f"   - 主机: {host}")
    print(f"   - 端口: {port}")
    print(f"   - 自动重载: {reload}")
    print(f"   - 数据目录: {Path(__file__).parent / 'data'}")
    print()
    print("🌐 访问地址:")
    print(f"   - 本地: http://{host}:{port}")
    print(f"   - 局域网: http://<本机IP>:{port}")
    print()
    print("💡 提示:")
    print("   - 按 Ctrl+C 停止服务器")
    print("   - 修改代码后会自动重载（如果启用）")
    print()
    print("=" * 60)
    print()

    try:
        # 启动服务器
        uvicorn.run(
            "app.main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("✋ 服务器已停止")
        print("=" * 60)
    except Exception as e:
        logger.error(f"启动失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
