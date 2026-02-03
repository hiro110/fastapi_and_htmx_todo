from typing import Optional, List
from sqlalchemy.orm import Session

from ....domain.entities.todo import TodoEntity
from ....domain.value_objects.todo_id import TodoId
from ....domain.repositories.todo_repository_interface import ITodoRepository
from ....domain.exceptions.todo_exceptions import TodoNotFoundException
from ..models import TodoModel
from ..mappers.todo_mapper import TodoMapper


class TodoRepositoryImpl(ITodoRepository):
    """
    SQLAlchemy implementation of ITodoRepository.

    Handles all database operations and converts between
    TodoModel (infrastructure) and TodoEntity (domain).
    """

    def __init__(self, db: Session):
        self.db = db
        self.mapper = TodoMapper()

    def find_all(self) -> List[TodoEntity]:
        """Retrieve all Todos ordered by creation date."""
        models = self.db.query(TodoModel).order_by(TodoModel.created_at.desc()).all()
        return [self.mapper.to_entity(model) for model in models]

    def find_by_id(self, todo_id: TodoId) -> Optional[TodoEntity]:
        """Retrieve a Todo by ID."""
        model = self.db.query(TodoModel).filter(TodoModel.id == int(todo_id)).first()
        return self.mapper.to_entity(model) if model else None

    def find_active(self) -> List[TodoEntity]:
        """Retrieve all incomplete Todos."""
        models = (
            self.db.query(TodoModel)
            .filter(TodoModel.completed == False)
            .order_by(TodoModel.created_at.desc())
            .all()
        )
        return [self.mapper.to_entity(model) for model in models]

    def find_completed(self) -> List[TodoEntity]:
        """Retrieve all completed Todos."""
        models = (
            self.db.query(TodoModel)
            .filter(TodoModel.completed == True)
            .order_by(TodoModel.created_at.desc())
            .all()
        )
        return [self.mapper.to_entity(model) for model in models]

    def find_paginated(self, skip: int, limit: int) -> List[TodoEntity]:
        """Retrieve Todos with pagination."""
        models = (
            self.db.query(TodoModel)
            .order_by(TodoModel.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )
        return [self.mapper.to_entity(model) for model in models]

    def save(self, todo: TodoEntity) -> TodoEntity:
        """
        Create a new Todo.

        Args:
            todo: TodoEntity to create (id should be None)

        Returns:
            Created TodoEntity with assigned ID
        """
        model = self.mapper.to_model(todo)
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self.mapper.to_entity(model)

    def update(self, todo: TodoEntity) -> TodoEntity:
        """
        Update an existing Todo.

        Args:
            todo: TodoEntity with updated values (id must be set)

        Returns:
            Updated TodoEntity

        Raises:
            TodoNotFoundException if Todo doesn't exist
        """
        if not todo.id:
            raise ValueError("Cannot update Todo without ID")

        model = self.db.query(TodoModel).filter(TodoModel.id == int(todo.id)).first()
        if not model:
            raise TodoNotFoundException(int(todo.id))

        # Update model fields from entity
        self.mapper.update_model_from_entity(model, todo)

        self.db.commit()
        self.db.refresh(model)
        return self.mapper.to_entity(model)

    def delete(self, todo_id: TodoId) -> bool:
        """
        Delete a Todo.

        Args:
            todo_id: ID of the Todo to delete

        Returns:
            True if deleted, False if not found
        """
        model = self.db.query(TodoModel).filter(TodoModel.id == int(todo_id)).first()
        if not model:
            return False

        self.db.delete(model)
        self.db.commit()
        return True
