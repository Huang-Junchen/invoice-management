"""
文件服务层
处理文件系统的读写操作
"""
import os
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict

logger = logging.getLogger(__name__)

# 智能检测数据目录
# 1. 优先使用环境变量 DATA_DIR
# 2. 如果未设置，检查是否存在 ./data 目录（本地开发）
# 3. 否则使用默认的 /data/invoices（Docker）
_env_data_dir = os.getenv("DATA_DIR")
if _env_data_dir:
    DATA_DIR = Path(_env_data_dir)
    logger.info(f"使用环境变量指定的数据目录: {DATA_DIR}")
else:
    # 检查本地data目录
    _local_data = Path(__file__).parent.parent.parent / "data"
    if _local_data.exists() or _local_data.parent.exists():
        DATA_DIR = _local_data
        logger.info(f"使用本地数据目录: {DATA_DIR}")
    else:
        DATA_DIR = Path("/data/invoices")
        logger.info(f"使用默认数据目录: {DATA_DIR}")


def init_data_directory():
    """初始化数据目录"""
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        logger.info(f"数据目录已创建/存在: {DATA_DIR}")
    except Exception as e:
        logger.error(f"创建数据目录失败: {e}")
        raise


async def list_all_dates() -> Dict:
    """
    获取所有日期文件，按日期倒序排列

    Returns:
        Dict: 包含dates列表和总数
    """
    try:
        if not DATA_DIR.exists():
            logger.warning(f"数据目录不存在: {DATA_DIR}")
            return {"dates": [], "total": 0}

        # 获取所有.md文件
        files = list(DATA_DIR.glob("*.md"))

        # 提取日期并排序（倒序）
        dates = []
        for f in files:
            try:
                date_str = f.stem
                # 验证日期格式
                datetime.strptime(date_str, '%Y-%m-%d')
                dates.append(date_str)
            except ValueError:
                # 不是有效日期格式的文件，跳过
                logger.warning(f"跳过非日期格式的文件: {f.name}")
                continue

        # 按日期倒序排序
        dates.sort(reverse=True)

        logger.info(f"找到 {len(dates)} 个日期文件")
        return {
            "dates": dates,
            "total": len(dates)
        }
    except Exception as e:
        logger.error(f"列出日期文件失败: {e}")
        raise


async def get_file_path(date: str) -> Path:
    """
    获取日期对应文件路径

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        Path: 文件完整路径
    """
    return DATA_DIR / f"{date}.md"


async def file_exists(date: str) -> bool:
    """
    检查日期文件是否存在

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        bool: 文件是否存在
    """
    filepath = await get_file_path(date)
    return filepath.exists()


async def read_file(date: str) -> str:
    """
    读取文件内容

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        str: 文件内容

    Raises:
        FileNotFoundError: 文件不存在
    """
    filepath = await get_file_path(date)

    if not filepath.exists():
        raise FileNotFoundError(f"日期 {date} 的文件不存在")

    try:
        content = filepath.read_text(encoding='utf-8')
        logger.info(f"成功读取文件: {filepath.name}")
        return content
    except Exception as e:
        logger.error(f"读取文件失败: {e}")
        raise


async def write_file(date: str, content: str) -> Path:
    """
    写入文件内容

    Args:
        date: 日期字符串 YYYY-MM-DD
        content: 文件内容

    Returns:
        Path: 写入的文件路径
    """
    filepath = await get_file_path(date)

    try:
        # 确保目录存在
        filepath.parent.mkdir(parents=True, exist_ok=True)

        # 写入文件
        filepath.write_text(content, encoding='utf-8')
        logger.info(f"成功写入文件: {filepath.name}")
        return filepath
    except Exception as e:
        logger.error(f"写入文件失败: {e}")
        raise


async def delete_file(date: str) -> bool:
    """
    删除文件

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        bool: 是否删除成功
    """
    filepath = await get_file_path(date)

    try:
        if filepath.exists():
            filepath.unlink()
            logger.info(f"成功删除文件: {filepath.name}")
            return True
        else:
            logger.warning(f"文件不存在，无需删除: {filepath.name}")
            return False
    except Exception as e:
        logger.error(f"删除文件失败: {e}")
        raise


async def get_all_files_info() -> List[Dict]:
    """
    获取所有文件的详细信息

    Returns:
        List[Dict]: 文件信息列表
    """
    try:
        if not DATA_DIR.exists():
            return []

        files_info = []
        for filepath in DATA_DIR.glob("*.md"):
            try:
                stat = filepath.stat()
                files_info.append({
                    "name": filepath.stem,
                    "size": stat.st_size,
                    "modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
                })
            except Exception as e:
                logger.warning(f"获取文件信息失败 {filepath.name}: {e}")

        return files_info
    except Exception as e:
        logger.error(f"获取文件信息列表失败: {e}")
        raise


async def backup_file(date: str, backup_dir: str = "/backup") -> Path:
    """
    备份文件到指定目录

    Args:
        date: 日期字符串 YYYY-MM-DD
        backup_dir: 备份目录路径

    Returns:
        Path: 备份文件路径
    """
    import shutil
    from datetime import datetime

    filepath = await get_file_path(date)

    if not filepath.exists():
        raise FileNotFoundError(f"源文件不存在: {filepath}")

    # 创建备份目录
    backup_path = Path(backup_dir)
    backup_path.mkdir(parents=True, exist_ok=True)

    # 生成备份文件名（带时间戳）
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_filename = f"{date}_{timestamp}.md"
    backup_filepath = backup_path / backup_filename

    try:
        shutil.copy2(filepath, backup_filepath)
        logger.info(f"成功备份文件到: {backup_filepath}")
        return backup_filepath
    except Exception as e:
        logger.error(f"备份文件失败: {e}")
        raise
