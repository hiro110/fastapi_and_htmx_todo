from fastapi import Depends
from sqlalchemy.orm import Session

from ...infrastructure.database.session import get_db
from ...infrastructure.persistence.repositories.todo_repository_impl import TodoRepositoryImpl
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...application.use_cases.create_todo import CreateTodoUseCase
from ...application.use_cases.update_todo import UpdateTodoUseCase
from ...application.use_cases.get_todos import GetTodosUseCase
from ...application.use_cases.get_todo import GetTodoUseCase
from ...application.use_cases.toggle_todo import ToggleTodoUseCase
from ...application.use_cases.delete_todo import DeleteTodoUseCase


def get_todo_repository(db: Session = Depends(get_db)) -> ITodoRepository:
    """Factory for Todo repository."""
    return TodoRepositoryImpl(db)


def get_create_todo_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> CreateTodoUseCase:
    """Factory for CreateTodoUseCase."""
    return CreateTodoUseCase(repository)


def get_update_todo_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> UpdateTodoUseCase:
    """Factory for UpdateTodoUseCase."""
    return UpdateTodoUseCase(repository)


def get_get_todos_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> GetTodosUseCase:
    """Factory for GetTodosUseCase."""
    return GetTodosUseCase(repository)


def get_get_todo_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> GetTodoUseCase:
    """Factory for GetTodoUseCase."""
    return GetTodoUseCase(repository)


def get_toggle_todo_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> ToggleTodoUseCase:
    """Factory for ToggleTodoUseCase."""
    return ToggleTodoUseCase(repository)


def get_delete_todo_use_case(
    repository: ITodoRepository = Depends(get_todo_repository)
) -> DeleteTodoUseCase:
    """Factory for DeleteTodoUseCase."""
    return DeleteTodoUseCase(repository)
