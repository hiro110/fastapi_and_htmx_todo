from ...domain.value_objects.todo_id import TodoId
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...domain.exceptions.todo_exceptions import TodoNotFoundException


class DeleteTodoUseCase:
    """Use Case: Delete a Todo."""

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, todo_id: int) -> None:
        """
        Delete a Todo.

        Args:
            todo_id: ID of the Todo to delete

        Raises:
            TodoNotFoundException: If Todo doesn't exist
        """
        id_vo = TodoId(value=todo_id)
        success = self.repository.delete(id_vo)

        if not success:
            raise TodoNotFoundException(todo_id)
