from abc import ABC, abstractmethod
from typing import Optional, List

from ..entities.todo import TodoEntity
from ..value_objects.todo_id import TodoId


class ITodoRepository(ABC):
    """
    Repository interface for Todo entities.

    This defines the contract that any Todo repository must implement.
    The domain layer defines the interface; infrastructure implements it.

    This follows the Dependency Inversion Principle:
    - High-level modules (domain) don't depend on low-level modules (infrastructure)
    - Both depend on abstractions (this interface)
    """

    @abstractmethod
    def find_all(self) -> List[TodoEntity]:
        """
        Retrieve all Todos, ordered by creation date (newest first).

        Returns:
            List of TodoEntity objects
        """
        pass

    @abstractmethod
    def find_by_id(self, todo_id: TodoId) -> Optional[TodoEntity]:
        """
        Retrieve a single Todo by ID.

        Args:
            todo_id: The ID of the Todo to retrieve

        Returns:
            TodoEntity if found, None otherwise
        """
        pass

    @abstractmethod
    def find_active(self) -> List[TodoEntity]:
        """
        Retrieve all incomplete Todos.

        Returns:
            List of incomplete TodoEntity objects
        """
        pass

    @abstractmethod
    def find_completed(self) -> List[TodoEntity]:
        """
        Retrieve all completed Todos.

        Returns:
            List of completed TodoEntity objects
        """
        pass

    @abstractmethod
    def find_paginated(self, skip: int, limit: int) -> List[TodoEntity]:
        """
        Retrieve Todos with pagination.

        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List of TodoEntity objects
        """
        pass

    @abstractmethod
    def save(self, todo: TodoEntity) -> TodoEntity:
        """
        Create a new Todo.

        Args:
            todo: TodoEntity to create (id should be None)

        Returns:
            Created TodoEntity with assigned ID
        """
        pass

    @abstractmethod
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
        pass

    @abstractmethod
    def delete(self, todo_id: TodoId) -> bool:
        """
        Delete a Todo.

        Args:
            todo_id: ID of the Todo to delete

        Returns:
            True if deleted, False if not found
        """
        pass
