"""
Domain Layer - Core Business Logic

This layer contains:
- Entities: Pure domain objects with business logic
- Value Objects: Immutable value types (TodoId, Title, Priority)
- Repository Interfaces: Contracts for data access (no implementation)
- Domain Exceptions: Business-specific exceptions

Dependencies: NONE
This layer must remain independent of all other layers and frameworks.
"""

from .entities.todo import TodoEntity
from .value_objects.todo_id import TodoId
from .value_objects.title import Title
from .value_objects.priority import Priority
from .repositories.todo_repository_interface import ITodoRepository
from .exceptions.todo_exceptions import (
    TodoDomainException,
    TodoNotFoundException,
    TodoValidationException,
    InvalidTodoStateException
)

__all__ = [
    # Entities
    "TodoEntity",
    # Value Objects
    "TodoId",
    "Title",
    "Priority",
    # Repository Interfaces
    "ITodoRepository",
    # Exceptions
    "TodoDomainException",
    "TodoNotFoundException",
    "TodoValidationException",
    "InvalidTodoStateException",
]
