"""
数据模型定义
使用Pydantic进行数据验证和序列化
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class InvoiceItem(BaseModel):
    """发票项目模型"""
    id: int = Field(..., description="项目ID")
    title: str = Field(..., description="项目标题")
    details: str = Field(default="", description="项目详情")
    checked: bool = Field(default=False, description="是否已完成")
    note: str = Field(default="", description="项目备注")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "梦蒂莎送卓越",
                "details": "黄米颗粒做26米",
                "checked": False,
                "note": ""
            }
        }


class InvoiceStats(BaseModel):
    """统计信息模型"""
    total: int = Field(..., description="总项目数")
    checked: int = Field(..., description="已完成项目数")
    unchecked: int = Field(..., description="未完成项目数")
    progress: int = Field(..., description="完成进度百分比")

    class Config:
        json_schema_extra = {
            "example": {
                "total": 25,
                "checked": 18,
                "unchecked": 7,
                "progress": 72
            }
        }


class InvoiceData(BaseModel):
    """发票数据模型"""
    date: str = Field(..., description="日期 YYYY-MM-DD")
    content: str = Field(..., description="Markdown格式的内容")
    items: List[InvoiceItem] = Field(default_factory=list, description="项目列表")
    stats: InvoiceStats = Field(..., description="统计信息")

    class Config:
        json_schema_extra = {
            "example": {
                "date": "2026-01-21",
                "content": "- [ ] 梦蒂莎送卓越\n  黄米颗粒做26米",
                "items": [
                    {
                        "id": 1,
                        "title": "梦蒂莎送卓越",
                        "details": "黄米颗粒做26米",
                        "checked": False
                    }
                ],
                "stats": {
                    "total": 1,
                    "checked": 0,
                    "unchecked": 1,
                    "progress": 0
                }
            }
        }


class InvoiceUpdate(BaseModel):
    """发票更新请求模型"""
    items: List[InvoiceItem] = Field(..., description="更新后的项目列表")


class InvoiceImport(BaseModel):
    """发票导入请求模型"""
    content: str = Field(..., description="原始发票文本内容")
    date: Optional[str] = Field(None, description="目标日期（可选）")

    class Config:
        json_schema_extra = {
            "example": {
                "content": "梦蒂莎送卓越\n黄米颗粒做26米\n\n菲雨公主送创鑫\n0.7咖啡植绒2件",
                "date": "2026-01-21"
            }
        }


class InvoiceDate(BaseModel):
    """日期信息模型"""
    date: str = Field(..., description="日期 YYYY-MM-DD")
    total_items: int = Field(default=0, description="总项目数")
    checked_items: int = Field(default=0, description="已完成项目数")
    progress: int = Field(default=0, description="完成进度")


class InvoiceExport(BaseModel):
    """导出数据模型"""
    date: str = Field(..., description="日期")
    items: List[InvoiceItem] = Field(..., description="未完成项目列表")
    export_text: str = Field(..., description="格式化的导出文本")
    total_unchecked: int = Field(..., description="未完成项目总数")


class GlobalStats(BaseModel):
    """全局统计模型"""
    total_dates: int = Field(..., description="总日期数")
    total_items: int = Field(..., description="总项目数")
    total_checked: int = Field(..., description="总已完成数")
    total_unchecked: int = Field(..., description="总未完成数")
    overall_progress: float = Field(..., description="整体完成进度百分比")


class HealthResponse(BaseModel):
    """健康检查响应模型"""
    status: str = Field(..., description="服务状态")
    service: str = Field(..., description="服务名称")
    version: str = Field(..., description="版本号")


class ErrorResponse(BaseModel):
    """错误响应模型"""
    detail: str = Field(..., description="错误详情")
    status_code: int = Field(..., description="HTTP状态码")
