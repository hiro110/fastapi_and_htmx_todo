from enum import Enum


class Priority(str, Enum):
    """
    Priority Value Object.

    Represents the priority level of a Todo item.
    Immutable and self-validating.
    """
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    @classmethod
    def from_string(cls, value: str) -> "Priority":
        """Create Priority from string with validation."""
        try:
            return cls(value.lower())
        except ValueError:
            raise ValueError(
                f"Invalid priority: {value}. Must be one of: {[p.value for p in cls]}"
            )

    def is_high_priority(self) -> bool:
        """Business rule: Check if this is high priority."""
        return self == Priority.HIGH
