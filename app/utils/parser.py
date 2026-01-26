"""
Markdown解析工具
处理发票项目的Markdown格式与对象相互转换
"""
import re
import logging
from typing import List
from app.models import InvoiceItem

logger = logging.getLogger(__name__)


def parse_markdown_to_items(markdown_text: str) -> List[InvoiceItem]:
    """
    将Markdown文本解析为项目列表

    支持的格式:
    1. 普通文本（按空行分隔的项目）
    2. Markdown勾选框格式 (- [ ] 和 - [x])

    Args:
        markdown_text: Markdown格式的文本

    Returns:
        List[InvoiceItem]: 项目对象列表
    """
    items = []
    projects = re.split(r'\n\s*\n', markdown_text.strip())

    for index, project in enumerate(projects):
        lines = project.split('\n')
        if not lines or not lines[0].strip():
            continue

        first_line = lines[0].strip()
        title = first_line
        checked = False

        # 检查是否是勾选框格式
        if first_line.startswith('- [x]') or first_line.startswith('- [X]'):
            title = first_line[5:].strip()
            checked = True
        elif first_line.startswith('- [ ]'):
            title = first_line[5:].strip()
            checked = False

        # 提取详情（去除已完成标记行）
        details_lines = []
        for line in lines[1:]:
            stripped = line.strip()
            # 跳过空行和已完成标记
            if stripped and '✅' not in stripped:
                details_lines.append(stripped)

        details = '\n'.join(details_lines)

        items.append(InvoiceItem(
            id=index,
            title=title,
            details=details,
            checked=checked,
            note=""
        ))

    logger.debug(f"解析了 {len(items)} 个项目")
    return items


def items_to_markdown(items: List[InvoiceItem]) -> str:
    """
    将项目列表转换为Markdown格式

    Args:
        items: 项目对象列表

    Returns:
        str: Markdown格式的文本
    """
    lines = []

    for item in items:
        checkbox = '- [x]' if item.checked else '- [ ]'
        lines.append(f"{checkbox} {item.title}")

        # 添加详情（带缩进）
        if item.details:
            for detail_line in item.details.split('\n'):
                stripped = detail_line.strip()
                if stripped:
                    lines.append(f"  {stripped}")

        # 添加备注（带缩进和标记）
        if item.note:
            lines.append(f"  📝 备注：{item.note}")

        # 项目间空行
        lines.append('')

    # 去除最后的空行
    markdown = '\n'.join(lines).strip()
    logger.debug(f"转换了 {len(items)} 个项目为Markdown")

    return markdown


def add_checkboxes(text: str) -> str:
    """
    为普通文本添加勾选框格式

    将普通文本格式转换为Markdown勾选框格式

    Args:
        text: 普通文本内容

    Returns:
        str: 带勾选框的Markdown文本
    """
    projects = re.split(r'\n\s*\n', text.strip())
    processed = []

    for project in projects:
        lines = [line.strip() for line in project.split('\n') if line.strip()]
        if not lines:
            continue

        # 第一行添加勾选框
        processed.append(f"- [ ] {lines[0]}")

        # 其他行添加缩进
        for line in lines[1:]:
            processed.append(f"  {line}")

        # 项目间空行
        processed.append('')

    markdown = '\n'.join(processed).strip()
    logger.debug(f"添加勾选框，共 {len(projects)} 个项目")

    return markdown


def extract_unchecked_items(markdown_text: str) -> List[str]:
    """
    从Markdown文本中提取未打勾的项目

    用于导出功能

    Args:
        markdown_text: Markdown格式的文本

    Returns:
        List[str]: 未完成项目的字符串列表
    """
    unchecked_items = []
    lines = markdown_text.split('\n')

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # 检查是否是未打勾的项目行
        if line.startswith('- [ ]'):
            # 提取项目标题
            title = line[5:].strip()
            item_content = [title]

            # 收集该项目下的所有内容行
            i += 1
            while i < len(lines):
                next_line = lines[i].strip()

                # 如果遇到下一个项目、空行则停止
                if (next_line.startswith('- [') or
                    next_line == '' or
                    i >= len(lines)):
                    break

                # 跳过已完成的标记行
                if '✅' not in next_line:
                    item_content.append(next_line)
                i += 1

            # 将该项目内容合并
            if item_content:
                unchecked_items.append('\n'.join(item_content))
        else:
            i += 1

    logger.debug(f"提取了 {len(unchecked_items)} 个未完成项目")
    return unchecked_items


def format_export_text(items: List[InvoiceItem]) -> str:
    """
    格式化导出文本

    生成适合导出的未完成项目文本

    Args:
        items: 未完成的项目列表

    Returns:
        str: 格式化的导出文本
    """
    if not items:
        return "# 所有发票项目已完成\n" + "=" * 50 + "\n🎉 恭喜！所有项目都已确认完成！"

    text = "# 未完成发票项目\n"
    text += "=" * 50 + "\n\n"

    for index, item in enumerate(items, 1):
        text += f"{index}. {item.title}\n"
        if item.details:
            text += f"{item.details}\n"
        if item.note:
            text += f"备注：{item.note}\n"

    return text


def validate_date_format(date_str: str) -> bool:
    """
    验证日期格式

    Args:
        date_str: 日期字符串

    Returns:
        bool: 是否为有效的 YYYY-MM-DD 格式
    """
    try:
        from datetime import datetime
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def sanitize_filename(filename: str) -> str:
    """
    清理文件名，移除不安全字符

    Args:
        filename: 原始文件名

    Returns:
        str: 安全的文件名
    """
    # 移除或替换不安全字符
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    filename = filename.strip()
    return filename
