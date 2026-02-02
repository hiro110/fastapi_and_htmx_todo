from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum
from sqlalchemy.sql import func
import enum

from ...database import Base


class PriorityEnum(str, enum.Enum):
    """Priority enumeration for database storage."""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class TodoModel(Base):
    """
    SQLAlchemy model for Todo persistence.

    This is an INFRASTRUCTURE concern - not a domain entity.
    Never expose this directly to use cases or domain layer.
    Always convert to/from TodoEntity using TodoMapper.

    Attributes:
        id: Primary key (auto-increment)
        title: Todo title (required)
        description: Todo description (optional)
        priority: Priority level (high/medium/low)
        due_date: Due date (optional)
        completed: Completion status (default: False)
        created_at: Creation timestamp (auto-set)
        updated_at: Update timestamp (auto-update)
    """
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(Enum(PriorityEnum), default=PriorityEnum.MEDIUM, nullable=False)
    due_date = Column(DateTime, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self):
        return f"<TodoModel(id={self.id}, title='{self.title}', completed={self.completed})>"
