from datetime import datetime
from typing import Optional
from pydantic import BaseModel

from ..value_objects.todo_id import TodoId
from ..value_objects.title import Title
from ..value_objects.priority import Priority


class TodoEntity(BaseModel):
    """
    Pure domain entity representing a Todo item.

    This is completely independent of any infrastructure concerns
    (no SQLAlchemy, no FastAPI). Uses Pydantic for validation and immutability.

    All business logic related to a Todo item should be methods on this class.
    """
    id: Optional[TodoId] = None  # None for new entities not yet persisted
    title: Title
    description: Optional[str] = None
    priority: Priority = Priority.MEDIUM
    due_date: Optional[datetime] = None
    completed: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    # Business logic methods

    def mark_as_completed(self) -> "TodoEntity":
        """
        Mark this Todo as completed.

        Returns new instance (immutable).
        """
        return self.model_copy(update={"completed": True})

    def mark_as_incomplete(self) -> "TodoEntity":
        """
        Mark this Todo as incomplete.

        Returns new instance (immutable).
        """
        return self.model_copy(update={"completed": False})

    def toggle_completion(self) -> "TodoEntity":
        """
        Toggle completion status.

        Returns new instance (immutable).
        """
        return self.model_copy(update={"completed": not self.completed})

    def update_title(self, new_title: Title) -> "TodoEntity":
        """Update title. Returns new instance."""
        return self.model_copy(update={"title": new_title})

    def update_description(self, new_description: Optional[str]) -> "TodoEntity":
        """Update description. Returns new instance."""
        return self.model_copy(update={"description": new_description})

    def update_priority(self, new_priority: Priority) -> "TodoEntity":
        """Update priority. Returns new instance."""
        return self.model_copy(update={"priority": new_priority})

    def update_due_date(self, new_due_date: Optional[datetime]) -> "TodoEntity":
        """Update due date. Returns new instance."""
        return self.model_copy(update={"due_date": new_due_date})

    def is_overdue(self) -> bool:
        """Business rule: Check if Todo is overdue."""
        if not self.due_date or self.completed:
            return False
        return datetime.now() > self.due_date

    def is_high_priority_and_incomplete(self) -> bool:
        """Business rule: Check if high priority and not completed."""
        return self.priority.is_high_priority() and not self.completed
