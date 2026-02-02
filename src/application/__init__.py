"""
Application Layer - Use Cases

This layer contains:
- Use Cases: Application business logic workflows
- DTOs: Input/Output data transfer objects

Dependencies: Domain layer only
This layer orchestrates domain entities and coordinates workflows.
"""

from .use_cases.create_todo import CreateTodoUseCase
from .use_cases.update_todo import UpdateTodoUseCase
from .use_cases.get_todos import GetTodosUseCase
from .use_cases.get_todo import GetTodoUseCase
from .use_cases.toggle_todo import ToggleTodoUseCase
from .use_cases.delete_todo import DeleteTodoUseCase
from .dto.todo_input_dto import (
    CreateTodoInputDTO,
    UpdateTodoInputDTO,
    GetTodosInputDTO,
    PaginationInputDTO
)
from .dto.todo_output_dto import TodoOutputDTO

__all__ = [
    # Use Cases
    "CreateTodoUseCase",
    "UpdateTodoUseCase",
    "GetTodosUseCase",
    "GetTodoUseCase",
    "ToggleTodoUseCase",
    "DeleteTodoUseCase",
    # DTOs
    "CreateTodoInputDTO",
    "UpdateTodoInputDTO",
    "GetTodosInputDTO",
    "PaginationInputDTO",
    "TodoOutputDTO",
]
