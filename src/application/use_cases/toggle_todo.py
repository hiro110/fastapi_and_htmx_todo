from ...domain.value_objects.todo_id import TodoId
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...domain.exceptions.todo_exceptions import TodoNotFoundException
from ..dto.todo_output_dto import TodoOutputDTO


class ToggleTodoUseCase:
    """Use Case: Toggle Todo completion status."""

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, todo_id: int) -> TodoOutputDTO:
        """
        Toggle Todo completion status.

        Args:
            todo_id: ID of the Todo to toggle

        Returns:
            TodoOutputDTO with updated status

        Raises:
            TodoNotFoundException: If Todo doesn't exist
        """
        id_vo = TodoId(value=todo_id)
        entity = self.repository.find_by_id(id_vo)

        if not entity:
            raise TodoNotFoundException(todo_id)

        # Use domain entity method (returns new instance)
        toggled_entity = entity.toggle_completion()

        # Persist
        updated_entity = self.repository.update(toggled_entity)

        return TodoOutputDTO.from_entity(updated_entity)
