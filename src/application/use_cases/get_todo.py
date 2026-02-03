from ...domain.value_objects.todo_id import TodoId
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...domain.exceptions.todo_exceptions import TodoNotFoundException
from ..dto.todo_output_dto import TodoOutputDTO


class GetTodoUseCase:
    """Use Case: Get a single Todo by ID."""

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, todo_id: int) -> TodoOutputDTO:
        """
        Get a Todo by ID.

        Args:
            todo_id: ID of the Todo to retrieve

        Returns:
            TodoOutputDTO

        Raises:
            TodoNotFoundException: If Todo doesn't exist
        """
        id_vo = TodoId(value=todo_id)
        entity = self.repository.find_by_id(id_vo)

        if not entity:
            raise TodoNotFoundException(todo_id)

        return TodoOutputDTO.from_entity(entity)
