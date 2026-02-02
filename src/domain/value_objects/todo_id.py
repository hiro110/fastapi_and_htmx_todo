from pydantic import BaseModel, Field, ConfigDict


class TodoId(BaseModel):
    """
    TodoId Value Object.

    Strongly-typed identifier for Todo entities.
    Prevents primitive obsession.
    """
    value: int = Field(..., gt=0)

    model_config = ConfigDict(frozen=True)

    def __str__(self) -> str:
        return str(self.value)

    def __int__(self) -> int:
        return self.value

    def __hash__(self) -> int:
        return hash(self.value)
