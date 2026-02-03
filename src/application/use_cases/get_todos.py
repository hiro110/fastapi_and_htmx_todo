from typing import List

from ...domain.repositories.todo_repository_interface import ITodoRepository
from ..dto.todo_input_dto import GetTodosInputDTO
from ..dto.todo_output_dto import TodoOutputDTO


class GetTodosUseCase:
    """Use Case: Get filtered list of Todos."""

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, input_dto: GetTodosInputDTO) -> List[TodoOutputDTO]:
        """
        Get filtered Todos.

        Args:
            input_dto: Filter parameters

        Returns:
            List of TodoOutputDTO
        """
        # Get entities based on filter
        if input_dto.filter_type == "active":
            entities = self.repository.find_active()
        elif input_dto.filter_type == "completed":
            entities = self.repository.find_completed()
        else:
            entities = self.repository.find_all()

        # Convert to DTOs
        return [TodoOutputDTO.from_entity(entity) for entity in entities]
