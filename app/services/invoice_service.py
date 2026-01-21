"""
发票业务逻辑层
处理发票数据的CRUD操作和业务逻辑
"""
import logging
from typing import List
from fastapi import HTTPException, status
from datetime import datetime

from app.models import InvoiceItem, InvoiceData, InvoiceStats, InvoiceExport
from app.services import file_service
from app.utils import parser

logger = logging.getLogger(__name__)


async def get_invoice_by_date(date: str) -> InvoiceData:
    """
    获取特定日期的发票数据

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        InvoiceData: 发票数据对象

    Raises:
        HTTPException: 文件不存在
    """
    try:
        content = await file_service.read_file(date)
        items = parser.parse_markdown_to_items(content)
        stats = calculate_stats(items)

        logger.info(f"成功获取日期 {date} 的数据，共 {len(items)} 个项目")

        return InvoiceData(
            date=date,
            content=content,
            items=items,
            stats=stats
        )
    except FileNotFoundError as e:
        logger.warning(f"日期 {date} 不存在")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"日期 {date} 的数据不存在"
        )
    except Exception as e:
        logger.error(f"获取发票数据失败: {e}")
        raise


async def create_invoice(date: str, content: str) -> dict:
    """
    创建新的发票数据

    Args:
        date: 日期字符串 YYYY-MM-DD
        content: 原始文本内容

    Returns:
        dict: 包含创建状态和文件信息

    Raises:
        HTTPException: 日期格式错误或文件已存在
    """
    # 验证日期格式
    try:
        datetime.strptime(date, '%Y-%m-%d')
    except ValueError:
        logger.error(f"日期格式错误: {date}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="日期格式错误，应为 YYYY-MM-DD"
        )

    # 检查是否已存在
    if await file_service.file_exists(date):
        logger.warning(f"日期 {date} 已存在")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"日期 {date} 的数据已存在，请使用更新接口"
        )

    try:
        # 处理内容，添加勾选框格式
        processed_content = parser.add_checkboxes(content)
        filepath = await file_service.write_file(date, processed_content)

        # 解析项目列表
        items = parser.parse_markdown_to_items(processed_content)

        logger.info(f"成功创建日期 {date} 的数据，共 {len(items)} 个项目")

        return {
            "date": date,
            "created": True,
            "filepath": str(filepath),
            "items": items,
            "stats": calculate_stats(items)
        }
    except Exception as e:
        logger.error(f"创建发票数据失败: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"创建数据失败: {str(e)}"
        )


async def update_invoice(date: str, items: List[InvoiceItem]) -> dict:
    """
    更新发票数据

    Args:
        date: 日期字符串 YYYY-MM-DD
        items: 更新后的项目列表

    Returns:
        dict: 包含更新状态和统计信息

    Raises:
        HTTPException: 文件不存在
    """
    # 检查文件是否存在
    if not await file_service.file_exists(date):
        logger.warning(f"日期 {date} 不存在，无法更新")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"日期 {date} 的数据不存在，请先创建"
        )

    try:
        # 将项目列表转换为Markdown
        content = parser.items_to_markdown(items)
        await file_service.write_file(date, content)

        stats = calculate_stats(items)

        logger.info(f"成功更新日期 {date} 的数据")

        return {
            "date": date,
            "updated": True,
            "stats": stats
        }
    except Exception as e:
        logger.error(f"更新发票数据失败: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"更新数据失败: {str(e)}"
        )


async def delete_invoice(date: str) -> dict:
    """
    删除发票数据

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        dict: 包含删除状态
    """
    try:
        deleted = await file_service.delete_file(date)

        if deleted:
            logger.info(f"成功删除日期 {date} 的数据")
        else:
            logger.warning(f"日期 {date} 的文件不存在")

        return {
            "deleted": deleted,
            "date": date
        }
    except Exception as e:
        logger.error(f"删除发票数据失败: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"删除数据失败: {str(e)}"
        )


async def export_unchecked_items(date: str) -> InvoiceExport:
    """
    导出未完成项目

    Args:
        date: 日期字符串 YYYY-MM-DD

    Returns:
        InvoiceExport: 导出数据对象
    """
    try:
        # 获取发票数据
        invoice_data = await get_invoice_by_date(date)

        # 筛选未完成项目
        unchecked_items = [item for item in invoice_data.items if not item.checked]

        # 生成导出文本
        if not unchecked_items:
            export_text = "# 所有发票项目已完成\n"
            export_text += "=" * 50 + "\n"
            export_text += "🎉 恭喜！所有项目都已确认完成！\n"
        else:
            export_text = "# 未完成发票项目\n"
            export_text += "=" * 50 + "\n\n"

            for index, item in enumerate(unchecked_items, 1):
                export_text += f"{index}. {item.title}\n"
                if item.details:
                    export_text += f"{item.details}\n"
                export_text += "-" * 30 + "\n"

        logger.info(f"导出日期 {date} 的未完成项目，共 {len(unchecked_items)} 个")

        return InvoiceExport(
            date=date,
            items=unchecked_items,
            export_text=export_text,
            total_unchecked=len(unchecked_items)
        )
    except Exception as e:
        logger.error(f"导出未完成项目失败: {e}")
        raise


async def import_invoice(content: str, date: str = None) -> dict:
    """
    导入发票文本并添加勾选框

    Args:
        content: 原始发票文本
        date: 目标日期（可选）

    Returns:
        dict: 处理结果
    """
    try:
        # 处理内容，添加勾选框
        processed_content = parser.add_checkboxes(content)

        # 解析项目列表
        items = parser.parse_markdown_to_items(processed_content)

        # 如果指定了日期，自动保存
        saved = False
        if date:
            try:
                datetime.strptime(date, '%Y-%m-%d')
                if not await file_service.file_exists(date):
                    await file_service.write_file(date, processed_content)
                    saved = True
                    logger.info(f"自动保存到日期 {date}")
            except ValueError:
                logger.warning(f"日期格式错误，不自动保存: {date}")

        return {
            "processed": True,
            "markdown": processed_content,
            "items": items,
            "stats": calculate_stats(items),
            "saved": saved,
            "date": date
        }
    except Exception as e:
        logger.error(f"导入发票数据失败: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"导入失败: {str(e)}"
        )


async def get_global_stats() -> dict:
    """
    获取全局统计信息

    Returns:
        dict: 全局统计数据
    """
    try:
        result = await file_service.list_all_dates()
        dates = result["dates"]

        total_items = 0
        total_checked = 0

        # 遍历所有日期统计
        for date in dates:
            try:
                invoice_data = await get_invoice_by_date(date)
                total_items += invoice_data.stats.total
                total_checked += invoice_data.stats.checked
            except Exception as e:
                logger.warning(f"统计日期 {date} 失败: {e}")
                continue

        total_unchecked = total_items - total_checked
        overall_progress = round((total_checked / total_items * 100) if total_items > 0 else 0, 1)

        logger.info(f"全局统计: {len(dates)} 个日期, {total_items} 个项目")

        return {
            "total_dates": len(dates),
            "total_items": total_items,
            "total_checked": total_checked,
            "total_unchecked": total_unchecked,
            "overall_progress": overall_progress
        }
    except Exception as e:
        logger.error(f"获取全局统计失败: {e}")
        raise


def calculate_stats(items: List[InvoiceItem]) -> InvoiceStats:
    """
    计算统计信息

    Args:
        items: 项目列表

    Returns:
        InvoiceStats: 统计信息对象
    """
    total = len(items)
    checked = sum(1 for item in items if item.checked)
    unchecked = total - checked
    progress = int((checked / total * 100) if total > 0 else 0)

    return InvoiceStats(
        total=total,
        checked=checked,
        unchecked=unchecked,
        progress=progress
    )
