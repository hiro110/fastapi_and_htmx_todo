from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional
from .models import PriorityEnum


class TodoBase(BaseModel):
    """Todo作成・更新時の基本スキーマ"""
    title: str = Field(..., min_length=1, max_length=200, description="Todoのタイトル")
    description: Optional[str] = Field(None, description="Todoの詳細説明")
    priority: PriorityEnum = Field(default=PriorityEnum.MEDIUM, description="優先度")
    due_date: Optional[datetime] = Field(None, description="期限日時")


class TodoCreate(TodoBase):
    """Todo作成時のスキーマ"""
    pass


class TodoUpdate(BaseModel):
    """Todo更新時のスキーマ（すべてのフィールドが任意）"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Todoのタイトル")
    description: Optional[str] = Field(None, description="Todoの詳細説明")
    priority: Optional[PriorityEnum] = Field(None, description="優先度")
    due_date: Optional[datetime] = Field(None, description="期限日時")
    completed: Optional[bool] = Field(None, description="完了状態")


class TodoRead(TodoBase):
    """Todoレスポンス時のスキーマ"""
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TodoToggle(BaseModel):
    """Todo完了状態切り替え用のスキーマ"""
    completed: bool
