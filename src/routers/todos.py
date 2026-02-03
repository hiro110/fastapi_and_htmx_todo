from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Optional
from pathlib import Path

from ..dependencies import get_todo_service
from ..services.todo_service import TodoService
from ..schemas import TodoRead

# Setup router
router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)

# Setup templates
BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


# ============================================================================
# HTML Endpoints (HTMX-powered)
# ============================================================================

@router.get(
    "/list",
    response_class=HTMLResponse,
    summary="Todoリスト表示",
    description="すべてのTodoをHTMLフラグメントとして返す（HTMX用）"
)
async def get_todos_html(
    request: Request,
    filter: Optional[str] = None,
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todoリストを取得してHTMLフラグメントを返します。"""
    todos = todo_service.get_filtered_todos(filter)

    return templates.TemplateResponse(
        "todos/list.html",
        {"request": request, "todos": todos}
    )


@router.post(
    "",
    response_class=HTMLResponse,
    status_code=201,
    summary="Todo作成",
    description="新しいTodoを作成してHTMLフラグメントを返す"
)
async def create_todo_html(
    request: Request,
    title: str = Form(...),
    description: Optional[str] = Form(None),
    priority: str = Form("medium"),
    due_date: Optional[str] = Form(None),
    todo_service: TodoService = Depends(get_todo_service)
):
    """新しいTodoを作成します。"""
    form_data = {
        "title": title,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }

    new_todo = todo_service.create_todo(form_data)

    return templates.TemplateResponse(
        "todos/item.html",
        {"request": request, "todo": new_todo}
    )


@router.put(
    "/{todo_id}/toggle",
    response_class=HTMLResponse,
    status_code=201,
    summary="Todo完了状態切り替え",
    description="Todoの完了/未完了を切り替える"
)
async def toggle_todo(
    todo_id: int,
    request: Request,
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todoの完了状態を切り替えます。"""
    todo = todo_service.toggle_todo_completion(todo_id)

    return templates.TemplateResponse(
        "todos/item.html",
        {"request": request, "todo": todo}
    )


@router.delete(
    "/{todo_id}",
    response_class=HTMLResponse,
    summary="Todo削除",
    description="指定されたTodoを削除する"
)
async def delete_todo(
    todo_id: int,
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todoを削除します。"""
    todo_service.delete_todo(todo_id)
    return ""


@router.get(
    "/{todo_id}/view",
    response_class=HTMLResponse,
    summary="Todo項目表示",
    description="単一のTodo項目をHTMLフラグメントとして返す（HTMX用）"
)
async def get_todo_item(
    todo_id: int,
    request: Request,
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todo項目を表示します。"""
    todo = todo_service.get_todo_by_id(todo_id)

    return templates.TemplateResponse(
        "todos/item.html",
        {"request": request, "todo": todo}
    )


@router.get(
    "/{todo_id}/edit",
    response_class=HTMLResponse,
    summary="Todo編集フォーム表示",
    description="Todoの編集フォームを返す（HTMX用）"
)
async def get_edit_form(
    todo_id: int,
    request: Request,
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todo編集フォームを表示します。"""
    todo = todo_service.get_todo_by_id(todo_id)

    return templates.TemplateResponse(
        "todos/edit_form.html",
        {"request": request, "todo": todo}
    )


@router.put(
    "/{todo_id}",
    response_class=HTMLResponse,
    status_code=201,
    summary="Todo更新",
    description="既存のTodoを更新する"
)
async def update_todo(
    todo_id: int,
    request: Request,
    title: str = Form(...),
    description: Optional[str] = Form(None),
    priority: str = Form("medium"),
    due_date: Optional[str] = Form(None),
    todo_service: TodoService = Depends(get_todo_service)
):
    """Todoを更新します。"""
    form_data = {
        "title": title,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }

    updated_todo = todo_service.update_todo(todo_id, form_data)

    return templates.TemplateResponse(
        "todos/item.html",
        {"request": request, "todo": updated_todo}
    )


# ============================================================================
# JSON API Endpoints
# ============================================================================

@router.get(
    "",
    response_model=list[TodoRead],
    summary="Todoリスト取得（JSON）",
    description="すべてのTodoをJSON形式で取得"
)
async def get_todos_json(
    skip: int = 0,
    limit: int = 100,
    todo_service: TodoService = Depends(get_todo_service)
):
    """TodoリストをJSON形式で取得します（API用）。"""
    return todo_service.repository.find_paginated(skip, limit)


@router.get(
    "/{todo_id}",
    response_model=TodoRead,
    summary="Todo詳細取得（JSON）",
    description="指定されたTodoをJSON形式で取得"
)
async def get_todo_json(
    todo_id: int,
    todo_service: TodoService = Depends(get_todo_service)
):
    """特定のTodoをJSON形式で取得します（API用）。"""
    return todo_service.get_todo_by_id(todo_id)
