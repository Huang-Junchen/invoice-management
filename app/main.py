"""
发票勾选工具 - FastAPI主应用
支持按日期管理发票项目，数据持久化到文件系统
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn
import logging
from pathlib import Path

from app.services import file_service, invoice_service
from app.models import InvoiceDate, InvoiceUpdate, InvoiceImport

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时初始化数据目录
    logger.info("初始化数据目录...")
    file_service.init_data_directory()
    logger.info("应用启动完成")
    yield
    logger.info("应用关闭")


# 创建FastAPI应用
app = FastAPI(
    title="发票勾选工具 API",
    description="按日期管理发票项目的Web服务",
    version="2.0.0",
    lifespan=lifespan
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============ API路由 ============

@app.get("/api/health")
async def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "service": "invoice-checker",
        "version": "2.0.0"
    }


@app.get("/api/dates")
async def list_dates():
    """
    获取所有可用日期列表

    返回按日期倒序排列的所有发票日期
    """
    logger.info("获取日期列表")
    return await file_service.list_all_dates()


@app.get("/api/invoices/{date}")
async def get_invoice(date: str):
    """
    获取特定日期的发票数据

    - **date**: 日期格式 YYYY-MM-DD
    - 返回该日期的所有发票项目和统计信息
    """
    logger.info(f"获取日期 {date} 的发票数据")
    return await invoice_service.get_invoice_by_date(date)


@app.post("/api/invoices/{date}")
async def create_invoice(date: str, data: InvoiceImport):
    """
    创建新日期的发票数据

    - **date**: 日期格式 YYYY-MM-DD
    - **content**: 发票项目文本内容
    - 如果日期已存在则返回错误
    """
    logger.info(f"创建日期 {date} 的发票数据")
    return await invoice_service.create_invoice(date, data.content)


@app.put("/api/invoices/{date}")
async def update_invoice(date: str, data: InvoiceUpdate):
    """
    更新特定日期的发票数据

    - **date**: 日期格式 YYYY-MM-DD
    - **items**: 发票项目列表
    - 自动保存到文件
    """
    logger.info(f"更新日期 {date} 的发票数据")
    return await invoice_service.update_invoice(date, data.items)


@app.delete("/api/invoices/{date}")
async def delete_invoice(date: str):
    """
    删除特定日期的发票数据

    - **date**: 日期格式 YYYY-MM-DD
    - 永久删除该日期的所有数据
    """
    logger.info(f"删除日期 {date} 的发票数据")
    return await invoice_service.delete_invoice(date)


@app.get("/api/invoices/{date}/export")
async def export_invoice(date: str):
    """
    导出特定日期的未完成项目

    - **date**: 日期格式 YYYY-MM-DD
    - 返回格式化的未完成项目文本
    """
    logger.info(f"导出日期 {date} 的未完成项目")
    return await invoice_service.export_unchecked_items(date)


@app.get("/api/stats")
async def get_stats():
    """
    获取全局统计信息

    返回所有日期的汇总统计数据
    """
    logger.info("获取全局统计")
    return await invoice_service.get_global_stats()


@app.post("/api/import")
async def import_invoice(data: InvoiceImport):
    """
    导入发票文本并自动添加勾选框

    - **content**: 原始发票文本
    - **date**: 可选，目标日期
    - 返回处理后的Markdown和项目列表
    """
    logger.info("导入发票数据")
    return await invoice_service.import_invoice(data.content, data.date)


# ============ 错误处理 ============

@app.exception_handler(FileNotFoundError)
async def file_not_found_handler(request, exc):
    """文件不存在错误处理"""
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=str(exc)
    )


@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """值错误处理"""
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=str(exc)
    )


# ============ 静态文件挂载 ============
# 挂载静态文件（前端页面）- 必须放在API路由之后
try:
    static_dir = Path(__file__).parent / "static"
    if static_dir.exists():
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")
        logger.info(f"静态文件目录: {static_dir}")
    else:
        logger.warning(f"静态文件目录不存在: {static_dir}")
except Exception as e:
    logger.error(f"挂载静态文件失败: {e}")


# ============ 主函数 ============

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
