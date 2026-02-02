from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class CreateTodoInputDTO(BaseModel):
    """Input DTO for creating a Todo."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    priority: str = Field(default="medium", pattern="^(high|medium|low)$")
    due_date: Optional[datetime] = None


class UpdateTodoInputDTO(BaseModel):
    """Input DTO for updating a Todo."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    priority: str = Field(default="medium", pattern="^(high|medium|low)$")
    due_date: Optional[datetime] = None


class GetTodosInputDTO(BaseModel):
    """Input DTO for getting filtered Todos."""
    filter_type: Optional[str] = Field(None, pattern="^(active|completed)$")


class PaginationInputDTO(BaseModel):
    """Input DTO for pagination."""
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)
