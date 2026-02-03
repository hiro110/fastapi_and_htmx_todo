from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

# Import new presentation layer router
from .presentation.api import router as todos_router

# Import infrastructure database and models
from .infrastructure.database import engine, Base
from .infrastructure.persistence.models import TodoModel

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI HTMX Todo - Clean Architecture",
    description="FastAPIとHTMXを使用したモダンなTodoアプリケーション（Clean Architecture版）",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Get the directory where this file is located
BASE_DIR = Path(__file__).resolve().parent

# Mount static files
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# Setup templates
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Include routers
app.include_router(todos_router)


@app.get(
    "/",
    summary="トップページ",
    description="アプリケーションのトップページを表示",
    response_description="HTMLページ",
    tags=["ページ"],
    include_in_schema=True
)
async def root(request: Request):
    """トップページを表示します。"""
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.get(
    "/health",
    summary="ヘルスチェック",
    description="アプリケーションの状態を確認するためのエンドポイント",
    response_description="ステータス情報",
    tags=["システム"]
)
async def health():
    """
    アプリケーションが正常に動作しているかを確認します。

    - **status**: アプリケーションの状態（ok/error）
    - **architecture**: 使用しているアーキテクチャ
    """
    return {"status": "ok", "architecture": "clean"}
