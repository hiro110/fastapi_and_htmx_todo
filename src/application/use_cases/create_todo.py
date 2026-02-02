from ...domain.entities.todo import TodoEntity
from ...domain.value_objects.title import Title
from ...domain.value_objects.priority import Priority
from ...domain.repositories.todo_repository_interface import ITodoRepository
from ...domain.exceptions.todo_exceptions import TodoValidationException
from ..dto.todo_input_dto import CreateTodoInputDTO
from ..dto.todo_output_dto import TodoOutputDTO


class CreateTodoUseCase:
    """
    Use Case: Create a new Todo.

    Responsibilities:
    - Validate input
    - Create domain entity
    - Persist via repository
    - Return DTO
    """

    def __init__(self, repository: ITodoRepository):
        self.repository = repository

    def execute(self, input_dto: CreateTodoInputDTO) -> TodoOutputDTO:
        """
        Create a new Todo.

        Args:
            input_dto: Validated input data

        Returns:
            TodoOutputDTO with created Todo data

        Raises:
            TodoValidationException: If validation fails
        """
        try:
            # Create value objects
            title = Title(value=input_dto.title)
            priority = Priority.from_string(input_dto.priority)

            # Create domain entity
            todo = TodoEntity(
                title=title,
                description=input_dto.description,
                priority=priority,
                due_date=input_dto.due_date,
                completed=False
            )

            # Persist
            created_todo = self.repository.save(todo)

            # Convert to DTO and return
            return TodoOutputDTO.from_entity(created_todo)

        except (ValueError, Exception) as e:
            raise TodoValidationException(str(e))
