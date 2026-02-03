from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class TodoOutputDTO(BaseModel):
    """
    Output DTO for Todo data.

    This is what gets returned to the presentation layer.
    Can be directly serialized to JSON or used in templates.
    """
    id: int
    title: str
    description: Optional[str]
    priority: str
    due_date: Optional[datetime]
    completed: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def from_entity(cls, entity) -> "TodoOutputDTO":
        """Convert TodoEntity to TodoOutputDTO."""
        return cls(
            id=int(entity.id) if entity.id else 0,
            title=str(entity.title),
            description=entity.description,
            priority=entity.priority.value,
            due_date=entity.due_date,
            completed=entity.completed,
            created_at=entity.created_at,
            updated_at=entity.updated_at
        )
