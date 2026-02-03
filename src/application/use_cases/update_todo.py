from ...domain.value_objects.todo_id import TodoId
from ...domain.value_objects.title import Title
from ...domain.value_objects.priority import Priority
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...domain.exceptions.todo_exceptions import TodoNotFoundException, TodoValidationException
from ..dto.todo_input_dto import UpdateTodoInputDTO
from ..dto.todo_output_dto import TodoOutputDTO


class UpdateTodoUseCase:
    """Use Case: Update an existing Todo."""

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, todo_id: int, input_dto: UpdateTodoInputDTO) -> TodoOutputDTO:
        """
        Update an existing Todo.

        Args:
            todo_id: ID of the Todo to update
            input_dto: Updated Todo data

        Returns:
            TodoOutputDTO with updated data

        Raises:
            TodoNotFoundException: If Todo doesn't exist
            TodoValidationException: If validation fails
        """
        # Find existing Todo
        id_vo = TodoId(value=todo_id)
        existing_todo = self.repository.find_by_id(id_vo)

        if not existing_todo:
            raise TodoNotFoundException(todo_id)

        try:
            # Create value objects
            title = Title(value=input_dto.title)
            priority = Priority.from_string(input_dto.priority)

            # Update entity (immutable - creates new instance)
            updated_todo = existing_todo.model_copy(update={
                "title": title,
                "description": input_dto.description,
                "priority": priority,
                "due_date": input_dto.due_date
            })

            # Persist
            saved_todo = self.repository.update(updated_todo)

            # Convert to DTO and return
            return TodoOutputDTO.from_entity(saved_todo)

        except (ValueError, Exception) as e:
            raise TodoValidationException(str(e))
