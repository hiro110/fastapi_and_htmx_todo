from typing import Optional
from datetime import datetime
from fastapi import HTTPException
from ..repositories.todo_repository import TodoRepository
from ..models import Todo, PriorityEnum


class TodoService:
    """
    ビジネスロジック層 for Todo operations.

    検証、変換、ビジネスルールを処理する。
    """

    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def get_filtered_todos(self, filter_type: Optional[str]) -> list[Todo]:
        """
        フィルタリングされたTodoリストを取得

        Args:
            filter_type: "active", "completed", またはNone（すべて）

        Returns:
            フィルタリングされたTodoのリスト
        """
        if filter_type == "active":
            return self.repository.find_active()
        elif filter_type == "completed":
            return self.repository.find_completed()
        else:
            return self.repository.find_all()

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """
        IDでTodoを取得（存在チェック付き）

        Args:
            todo_id: 取得するTodoのID

        Returns:
            Todo

        Raises:
            HTTPException: Todoが存在しない場合
        """
        todo = self.repository.find_by_id(todo_id)
        return self._validate_todo_exists(todo, todo_id)

    def create_todo(self, form_data: dict) -> Todo:
        """
        新しいTodoを作成

        Args:
            form_data: フォームデータ（title, description, priority, due_date）

        Returns:
            作成されたTodo
        """
        due_date = self._parse_due_date(form_data.get("due_date"))

        todo_data = {
            "title": form_data["title"],
            "description": form_data.get("description") or None,
            "priority": PriorityEnum(form_data.get("priority", "medium")),
            "due_date": due_date
        }

        return self.repository.create(todo_data)

    def update_todo(self, todo_id: int, form_data: dict) -> Todo:
        """
        既存のTodoを更新

        Args:
            todo_id: 更新するTodoのID
            form_data: 更新するフィールドのデータ

        Returns:
            更新されたTodo

        Raises:
            HTTPException: Todoが存在しない場合
        """
        existing = self.repository.find_by_id(todo_id)
        self._validate_todo_exists(existing, todo_id)

        due_date = self._parse_due_date(form_data.get("due_date"))

        updates = {
            "title": form_data["title"],
            "description": form_data.get("description") or None,
            "priority": PriorityEnum(form_data.get("priority", "medium")),
            "due_date": due_date
        }

        return self.repository.update(todo_id, updates)

    def toggle_todo_completion(self, todo_id: int) -> Todo:
        """
        Todoの完了状態を切り替え

        Args:
            todo_id: 切り替えるTodoのID

        Returns:
            更新されたTodo

        Raises:
            HTTPException: Todoが存在しない場合
        """
        result = self.repository.toggle_completion(todo_id)
        return self._validate_todo_exists(result, todo_id)

    def delete_todo(self, todo_id: int) -> None:
        """
        Todoを削除

        Args:
            todo_id: 削除するTodoのID

        Raises:
            HTTPException: Todoが存在しない場合
        """
        success = self.repository.delete(todo_id)
        if not success:
            raise HTTPException(status_code=404, detail="Todo not found")

    def _parse_due_date(self, date_str: Optional[str]) -> Optional[datetime]:
        """
        日付文字列をdatetimeにパース

        Args:
            date_str: ISO形式の日付文字列

        Returns:
            datetime、または無効な場合はNone
        """
        if not date_str:
            return None

        try:
            return datetime.fromisoformat(date_str)
        except ValueError:
            return None

    def _validate_todo_exists(self, todo: Optional[Todo], todo_id: int) -> Todo:
        """
        Todoの存在を検証

        Args:
            todo: 検証するTodo（Noneの可能性あり）
            todo_id: TodoのID（エラーメッセージ用）

        Returns:
            Todo（存在する場合）

        Raises:
            HTTPException: Todoが存在しない場合
        """
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        return todo
