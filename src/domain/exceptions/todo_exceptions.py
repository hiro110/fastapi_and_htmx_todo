class TodoDomainException(Exception):
    """Base exception for all Todo domain exceptions."""
    pass


class TodoNotFoundException(TodoDomainException):
    """Raised when a Todo cannot be found."""

    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class TodoValidationException(TodoDomainException):
    """Raised when Todo validation fails."""

    def __init__(self, message: str):
        super().__init__(f"Todo validation failed: {message}")


class InvalidTodoStateException(TodoDomainException):
    """Raised when attempting an invalid operation on a Todo."""

    def __init__(self, message: str):
        super().__init__(f"Invalid Todo state: {message}")
