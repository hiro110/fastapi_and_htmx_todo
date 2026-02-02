from pydantic import BaseModel, Field, field_validator, ConfigDict


class Title(BaseModel):
    """
    Title Value Object.

    Encapsulates title validation and business rules.
    Immutable - creates new instance for changes.
    """
    value: str = Field(..., min_length=1, max_length=200)

    model_config = ConfigDict(frozen=True)

    @field_validator('value')
    @classmethod
    def validate_not_empty_whitespace(cls, v: str) -> str:
        """Ensure title is not just whitespace."""
        if not v.strip():
            raise ValueError("Title cannot be empty or whitespace")
        return v.strip()

    def __str__(self) -> str:
        return self.value
