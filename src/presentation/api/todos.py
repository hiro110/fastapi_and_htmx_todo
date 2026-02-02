from fastapi import APIRouter, Depends, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Optional, List
from pathlib import Path
from datetime import datetime

from ...application.use_cases.create_todo import CreateTodoUseCase
from ...application.use_cases.update_todo import UpdateTodoUseCase
from ...application.use_cases.get_todos import GetTodosUseCase
from ...application.use_cases.get_todo import GetTodoUseCase
from ...application.use_cases.toggle_todo import ToggleTodoUseCase
from ...application.use_cases.delete_todo import DeleteTodoUseCase
from ...application.dto.todo_input_dto import (
    CreateTodoInputDTO,
    UpdateTodoInputDTO,
    GetTodosInputDTO
)
from ...application.dto.todo_output_dto import TodoOutputDTO
from ...domain.exceptions.todo_exceptions import (
    TodoNotFoundException,
    TodoValidationException
)
from .dependencies import (
    get_create_todo_use_case,
    get_update_todo_use_case,
    get_get_todos_use_case,
    get_get_todo_use_case,
    get_toggle_todo_use_case,
    get_delete_todo_use_case
)

# Setup router
router = APIRouter(prefix="/todos", tags=["Todos"])

# Setup templates
BASE_DIR = Path(__file__).resolve().parent.parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


# ============================================================================
# HTML Endpoints (HTMX-powered)
# ============================================================================

@router.get("/list", response_class=HTMLResponse)
async def get_todos_html(
    request: Request,
    filter: Optional[str] = None,
    use_case: GetTodosUseCase = Depends(get_get_todos_use_case)
):
    """Get filtered Todos as HTML fragment for HTMX."""
    input_dto = GetTodosInputDTO(filter_type=filter)
    todos = use_case.execute(input_dto)

    return templates.TemplateResponse(
        "todos/list.html",
        {"request": request, "todos": todos}
    )


@router.post("", response_class=HTMLResponse, status_code=201)
async def create_todo_html(
    request: Request,
    title: str = Form(...),
    description: Optional[str] = Form(None),
    priority: str = Form("medium"),
    due_date: Optional[str] = Form(None),
    use_case: CreateTodoUseCase = Depends(get_create_todo_use_case)
):
    """Create a new Todo and return HTML fragment."""
    try:
        # Parse due_date if provided
        parsed_due_date = None
        if due_date:
            try:
                parsed_due_date = datetime.fromisoformat(due_date)
            except ValueError:
                pass

        # Create input DTO
        input_dto = CreateTodoInputDTO(
            title=title,
            description=description,
            priority=priority,
            due_date=parsed_due_date
        )

        # Execute use case
        todo = use_case.execute(input_dto)

        return templates.TemplateResponse(
            "todos/item.html",
            {"request": request, "todo": todo}
        )

    except TodoValidationException as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{todo_id}/toggle", response_class=HTMLResponse, status_code=201)
async def toggle_todo(
    todo_id: int,
    request: Request,
    use_case: ToggleTodoUseCase = Depends(get_toggle_todo_use_case)
):
    """Toggle Todo completion status."""
    try:
        todo = use_case.execute(todo_id)

        return templates.TemplateResponse(
            "todos/item.html",
            {"request": request, "todo": todo}
        )

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{todo_id}", response_class=HTMLResponse)
async def delete_todo(
    todo_id: int,
    use_case: DeleteTodoUseCase = Depends(get_delete_todo_use_case)
):
    """Delete a Todo."""
    try:
        use_case.execute(todo_id)
        return ""

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{todo_id}/view", response_class=HTMLResponse)
async def get_todo_item(
    todo_id: int,
    request: Request,
    use_case: GetTodoUseCase = Depends(get_get_todo_use_case)
):
    """Get a Todo item as HTML fragment."""
    try:
        todo = use_case.execute(todo_id)

        return templates.TemplateResponse(
            "todos/item.html",
            {"request": request, "todo": todo}
        )

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{todo_id}/edit", response_class=HTMLResponse)
async def get_edit_form(
    todo_id: int,
    request: Request,
    use_case: GetTodoUseCase = Depends(get_get_todo_use_case)
):
    """Get Todo edit form as HTML fragment."""
    try:
        todo = use_case.execute(todo_id)

        return templates.TemplateResponse(
            "todos/edit_form.html",
            {"request": request, "todo": todo}
        )

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{todo_id}", response_class=HTMLResponse, status_code=201)
async def update_todo(
    todo_id: int,
    request: Request,
    title: str = Form(...),
    description: Optional[str] = Form(None),
    priority: str = Form("medium"),
    due_date: Optional[str] = Form(None),
    use_case: UpdateTodoUseCase = Depends(get_update_todo_use_case)
):
    """Update an existing Todo."""
    try:
        # Parse due_date if provided
        parsed_due_date = None
        if due_date:
            try:
                parsed_due_date = datetime.fromisoformat(due_date)
            except ValueError:
                pass

        # Create input DTO
        input_dto = UpdateTodoInputDTO(
            title=title,
            description=description,
            priority=priority,
            due_date=parsed_due_date
        )

        # Execute use case
        todo = use_case.execute(todo_id, input_dto)

        return templates.TemplateResponse(
            "todos/item.html",
            {"request": request, "todo": todo}
        )

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except TodoValidationException as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============================================================================
# JSON API Endpoints
# ============================================================================

@router.get("", response_model=List[TodoOutputDTO])
async def get_todos_json(
    skip: int = 0,
    limit: int = 100,
    use_case: GetTodosUseCase = Depends(get_get_todos_use_case)
):
    """Get all Todos as JSON (paginated)."""
    # Get all todos
    all_input = GetTodosInputDTO(filter_type=None)
    all_todos = use_case.execute(all_input)

    # Apply pagination in memory (simple implementation)
    return all_todos[skip:skip + limit]


@router.get("/{todo_id}", response_model=TodoOutputDTO)
async def get_todo_json(
    todo_id: int,
    use_case: GetTodoUseCase = Depends(get_get_todo_use_case)
):
    """Get a single Todo as JSON."""
    try:
        return use_case.execute(todo_id)

    except TodoNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
