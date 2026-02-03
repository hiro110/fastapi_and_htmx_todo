from typing import Optional
from sqlalchemy.orm import Session
from ..models import Todo


class TodoRepository:
    """
    データアクセス層for Todo entities.

    純粋なCRUD操作のみを提供し、ビジネスロジックは含まない。
    """

    def __init__(self, db: Session):
        self.db = db

    def find_all(self) -> list[Todo]:
        """すべてのTodoを作成日時の降順で取得"""
        return self.db.query(Todo).order_by(Todo.created_at.desc()).all()

    def find_by_id(self, todo_id: int) -> Optional[Todo]:
        """IDでTodoを取得"""
        return self.db.query(Todo).filter(Todo.id == todo_id).first()

    def find_active(self) -> list[Todo]:
        """未完了のTodoを取得"""
        return (
            self.db.query(Todo)
            .filter(Todo.completed == False)
            .order_by(Todo.created_at.desc())
            .all()
        )

    def find_completed(self) -> list[Todo]:
        """完了済みのTodoを取得"""
        return (
            self.db.query(Todo)
            .filter(Todo.completed == True)
            .order_by(Todo.created_at.desc())
            .all()
        )

    def find_paginated(self, skip: int, limit: int) -> list[Todo]:
        """ページネーション付きでTodoを取得"""
        return (
            self.db.query(Todo)
            .order_by(Todo.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(self, todo_data: dict) -> Todo:
        """
        新しいTodoを作成

        Args:
            todo_data: Todoデータ（title, description, priority, due_date）

        Returns:
            作成されたTodo（IDを含む）
        """
        new_todo = Todo(**todo_data)
        self.db.add(new_todo)
        self.db.commit()
        self.db.refresh(new_todo)
        return new_todo

    def update(self, todo_id: int, updates: dict) -> Optional[Todo]:
        """
        既存のTodoを更新

        Args:
            todo_id: 更新するTodoのID
            updates: 更新するフィールドの辞書

        Returns:
            更新されたTodo、存在しない場合はNone
        """
        todo = self.find_by_id(todo_id)
        if not todo:
            return None

        for key, value in updates.items():
            setattr(todo, key, value)

        self.db.commit()
        self.db.refresh(todo)
        return todo

    def toggle_completion(self, todo_id: int) -> Optional[Todo]:
        """
        Todoの完了状態を切り替え

        Args:
            todo_id: 切り替えるTodoのID

        Returns:
            更新されたTodo、存在しない場合はNone
        """
        todo = self.find_by_id(todo_id)
        if not todo:
            return None

        todo.completed = not todo.completed
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def delete(self, todo_id: int) -> bool:
        """
        Todoを削除

        Args:
            todo_id: 削除するTodoのID

        Returns:
            削除に成功した場合True、存在しない場合False
        """
        todo = self.find_by_id(todo_id)
        if not todo:
            return False

        self.db.delete(todo)
        self.db.commit()
        return True
