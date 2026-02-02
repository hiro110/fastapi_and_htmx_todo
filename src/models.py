from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum
from sqlalchemy.sql import func
from datetime import datetime
import enum
from .database import Base


class PriorityEnum(str, enum.Enum):
    """Todoの優先度を表す列挙型"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Todo(Base):
    """
    Todoアイテムのデータベースモデル

    Attributes:
        id: 主キー（自動採番）
        title: Todoのタイトル（必須）
        description: Todoの詳細説明（任意）
        priority: 優先度（high/medium/low）
        due_date: 期限日時（任意）
        completed: 完了状態（デフォルト: False）
        created_at: 作成日時（自動設定）
        updated_at: 更新日時（自動更新）
    """
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(Enum(PriorityEnum), default=PriorityEnum.MEDIUM, nullable=False)
    due_date = Column(DateTime, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self):
        return f"<Todo(id={self.id}, title='{self.title}', completed={self.completed})>"
