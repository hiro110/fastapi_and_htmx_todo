from ....domain.entities.todo import TodoEntity
from ....domain.value_objects.todo_id import TodoId
from ....domain.value_objects.title import Title
from ....domain.value_objects.priority import Priority
from ..models import TodoModel, PriorityEnum


class TodoMapper:
    """
    Mapper to convert between TodoEntity (domain) and TodoModel (infrastructure).

    This is the boundary between domain and infrastructure.
    Keeps domain entities pure and free from ORM concerns.
    """

    @staticmethod
    def to_entity(model: TodoModel) -> TodoEntity:
        """
        Convert SQLAlchemy model to domain entity.

        Args:
            model: TodoModel from database

        Returns:
            TodoEntity with data from model
        """
        return TodoEntity(
            id=TodoId(value=model.id) if model.id else None,
            title=Title(value=model.title),
            description=model.description,
            priority=Priority(model.priority.value),
            due_date=model.due_date,
            completed=model.completed,
            created_at=model.created_at,
            updated_at=model.updated_at
        )

    @staticmethod
    def to_model(entity: TodoEntity) -> TodoModel:
        """
        Convert domain entity to SQLAlchemy model.

        Args:
            entity: TodoEntity to convert

        Returns:
            TodoModel ready for database persistence
        """
        model = TodoModel(
            title=str(entity.title),
            description=entity.description,
            priority=PriorityEnum(entity.priority.value),
            due_date=entity.due_date,
            completed=entity.completed
        )

        # Only set ID if entity has one (updating existing)
        if entity.id:
            model.id = int(entity.id)

        # Set timestamps if available
        if entity.created_at:
            model.created_at = entity.created_at
        if entity.updated_at:
            model.updated_at = entity.updated_at

        return model

    @staticmethod
    def update_model_from_entity(model: TodoModel, entity: TodoEntity) -> TodoModel:
        """
        Update an existing SQLAlchemy model with data from entity.

        Used for updates to preserve SQLAlchemy tracking.

        Args:
            model: Existing TodoModel instance
            entity: TodoEntity with updated data

        Returns:
            Updated TodoModel (same instance)
        """
        model.title = str(entity.title)
        model.description = entity.description
        model.priority = PriorityEnum(entity.priority.value)
        model.due_date = entity.due_date
        model.completed = entity.completed

        return model
