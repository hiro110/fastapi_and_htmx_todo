"""
Infrastructure Layer - External Concerns

This layer contains:
- Database Models: SQLAlchemy ORM models
- Mappers: Entity ↔ Model conversion
- Repository Implementations: Concrete data access implementations
- Database Session Management: SQLAlchemy session handling

Dependencies: Domain layer (implements its interfaces)
This layer must not be imported by the domain layer.
"""

from .persistence.models import TodoModel, PriorityEnum
from .persistence.mappers.todo_mapper import TodoMapper
from .persistence.repositories.todo_repository_impl import TodoRepositoryImpl
from .database.session import engine, SessionLocal, Base, get_db

__all__ = [
    # Models
    "TodoModel",
    "PriorityEnum",
    # Mappers
    "TodoMapper",
    # Repositories
    "TodoRepositoryImpl",
    # Database
    "engine",
    "SessionLocal",
    "Base",
    "get_db",
]
