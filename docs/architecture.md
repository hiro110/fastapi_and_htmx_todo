# アーキテクチャ設計書

## 概要

本アプリケーションは**クリーンアーキテクチャ**を採用しており、ビジネスロジックとインフラストラクチャを明確に分離しています。これにより、テスト容易性、保守性、拡張性が向上しています。

## クリーンアーキテクチャとは

クリーンアーキテクチャは、Robert C. Martin（Uncle Bob）が提唱したソフトウェア設計原則で、以下の特徴があります：

- **依存性の方向**: 外側から内側へ（Dependency Rule）
- **フレームワーク独立**: ビジネスロジックはフレームワークに依存しない
- **テスト可能**: 各層を独立してテストできる
- **データベース独立**: ビジネスロジックはデータベースの種類に依存しない

---

## レイヤー構造

```mermaid
graph TB
    subgraph "Presentation Layer（プレゼンテーション層）"
        P1[FastAPI Router<br/>todos.py]
        P2[Dependencies<br/>Use Case Factory]
    end

    subgraph "Application Layer（アプリケーション層）"
        A1[Use Cases]
        A2[Create Todo]
        A3[Update Todo]
        A4[Get Todos]
        A5[Toggle Todo]
        A6[Delete Todo]
        A7[DTOs<br/>Input/Output]
    end

    subgraph "Domain Layer（ドメイン層）"
        D1[TodoEntity<br/>ビジネスロジック]
        D2[Value Objects<br/>TodoId, Title, Priority]
        D3[ITodoRepository<br/>インターフェース]
        D4[Domain Exceptions]
    end

    subgraph "Infrastructure Layer（インフラストラクチャ層）"
        I1[TodoRepositoryImpl<br/>リポジトリ実装]
        I2[TodoMapper<br/>Entity ↔ Model]
        I3[TodoModel<br/>SQLAlchemy]
        I4[Database Session]
    end

    %% Presentation → Application
    P1 -->|依存| A1
    P2 -->|依存| A1

    %% Application → Domain
    A1 --> D1
    A1 --> D2
    A1 --> D3
    A2 --> D1
    A3 --> D1
    A4 --> D3
    A5 --> D1
    A6 --> D3
    A7 --> D1

    %% Infrastructure → Domain
    I1 -.実装.-> D3
    I2 --> D1
    I2 --> I3
    I1 --> I2
    I1 --> I4

    %% Presentation → Infrastructure
    P2 -->|DI経由| I1

    style D1 fill:#e1f5ff
    style D2 fill:#e1f5ff
    style D3 fill:#e1f5ff
    style D4 fill:#e1f5ff
    style A1 fill:#fff4e1
    style I1 fill:#ffe1e1
    style P1 fill:#e1ffe1
```

---

## 依存性の方向（Dependency Rule）

```mermaid
graph LR
    P[Presentation<br/>Layer] -->|依存| A[Application<br/>Layer]
    A -->|依存| D[Domain<br/>Layer]
    I[Infrastructure<br/>Layer] -.実装.-> D
    P -->|DI経由| I

    style D fill:#4a90e2,color:#fff
    style A fill:#f5a623,color:#fff
    style I fill:#e74c3c,color:#fff
    style P fill:#2ecc71,color:#fff
```

**重要**: Domain層は他のどの層にも依存しません。これがクリーンアーキテクチャの核心です。

---

## データフロー例

### 1. Todo作成フロー

```mermaid
sequenceDiagram
    participant U as User
    participant P as Presentation<br/>(Router)
    participant A as Application<br/>(Use Case)
    participant D as Domain<br/>(Entity)
    participant I as Infrastructure<br/>(Repository)
    participant DB as Database

    U->>P: POST /todos<br/>(Form data)
    activate P
    P->>P: Form → CreateTodoInputDTO
    P->>A: CreateTodoUseCase.execute(dto)
    activate A
    A->>D: Title.validate()
    A->>D: Priority.from_string()
    A->>D: TodoEntity(title, priority, ...)
    A->>I: repository.save(entity)
    activate I
    I->>I: TodoMapper.to_model(entity)
    I->>DB: INSERT INTO todos
    DB-->>I: TodoModel (with ID)
    I->>I: TodoMapper.to_entity(model)
    I-->>A: TodoEntity (with ID)
    deactivate I
    A->>A: TodoOutputDTO.from_entity()
    A-->>P: TodoOutputDTO
    deactivate A
    P->>P: Template rendering
    P-->>U: HTML Response (201)
    deactivate P
```

### 2. Todo完了切り替えフロー

```mermaid
sequenceDiagram
    participant U as User
    participant P as Presentation
    participant A as Use Case
    participant D as Domain
    participant I as Infrastructure
    participant DB as Database

    U->>P: PUT /todos/5/toggle
    P->>A: ToggleTodoUseCase.execute(5)
    A->>I: repository.find_by_id(5)
    I->>DB: SELECT * FROM todos WHERE id=5
    DB-->>I: TodoModel
    I->>I: TodoMapper.to_entity()
    I-->>A: TodoEntity
    A->>D: entity.toggle_completion()
    Note over D: ビジネスロジック<br/>completed = !completed
    D-->>A: New TodoEntity (immutable)
    A->>I: repository.update(toggled_entity)
    I->>DB: UPDATE todos SET completed=...
    DB-->>I: Updated TodoModel
    I-->>A: Updated TodoEntity
    A-->>P: TodoOutputDTO
    P-->>U: HTML Response (201)
```

---

## ディレクトリ構造

```
src/
├── domain/                          # Domain層（依存なし）
│   ├── entities/
│   │   ├── __init__.py
│   │   └── todo.py                  # TodoEntity（純粋なビジネスロジック）
│   ├── value_objects/
│   │   ├── __init__.py
│   │   ├── todo_id.py               # TodoId（強い型付け）
│   │   ├── title.py                 # Title（バリデーション付き）
│   │   └── priority.py              # Priority（Enum）
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── todo_repository_interface.py  # ITodoRepository（ABC）
│   └── exceptions/
│       ├── __init__.py
│       └── todo_exceptions.py       # Domain例外
│
├── application/                     # Application層
│   ├── use_cases/
│   │   ├── __init__.py
│   │   ├── create_todo.py           # CreateTodoUseCase
│   │   ├── update_todo.py           # UpdateTodoUseCase
│   │   ├── get_todos.py             # GetTodosUseCase
│   │   ├── get_todo.py              # GetTodoUseCase
│   │   ├── toggle_todo.py           # ToggleTodoUseCase
│   │   └── delete_todo.py           # DeleteTodoUseCase
│   └── dto/
│       ├── __init__.py
│       ├── todo_input_dto.py        # Input DTOs
│       └── todo_output_dto.py       # Output DTOs
│
├── infrastructure/                  # Infrastructure層
│   ├── persistence/
│   │   ├── __init__.py
│   │   ├── models.py                # TodoModel（SQLAlchemy）
│   │   ├── mappers/
│   │   │   ├── __init__.py
│   │   │   └── todo_mapper.py       # Entity ↔ Model変換
│   │   └── repositories/
│   │       ├── __init__.py
│   │       └── todo_repository_impl.py  # ITodoRepository実装
│   └── database/
│       ├── __init__.py
│       └── session.py               # SQLAlchemy Session管理
│
├── presentation/                    # Presentation層
│   ├── __init__.py
│   └── api/
│       ├── __init__.py
│       ├── todos.py                 # FastAPIルーター
│       └── dependencies.py          # Use Case Factory
│
├── templates/                       # Jinja2テンプレート
│   ├── index.html
│   └── todos/
│       ├── list.html
│       ├── item.html
│       └── edit_form.html
│
├── static/                          # 静的ファイル
│   ├── css/
│   └── js/
│
├── database.py                      # （後方互換性のため残存）
├── models.py                        # （後方互換性のため残存）
└── main.py                          # FastAPIアプリケーション
```

---

## 各層の責務

### 1. Domain層（最も重要）

**責務**:
- ビジネスロジックの実装
- ビジネスルールの定義
- ドメインモデルの管理

**依存**: なし（完全に独立）

**主要コンポーネント**:

| コンポーネント | 説明 |
|---------------|------|
| `TodoEntity` | Todoのビジネスロジックを持つドメインエンティティ |
| `Title` | タイトルのバリデーションを持つValue Object |
| `Priority` | 優先度を表すValue Object（Enum） |
| `TodoId` | IDの型安全性を保証するValue Object |
| `ITodoRepository` | リポジトリのインターフェース（抽象） |
| `TodoNotFoundException` | ドメイン例外 |

**例**:
```python
# ビジネスロジックはDomain層に集約
class TodoEntity(BaseModel):
    def toggle_completion(self) -> "TodoEntity":
        return self.model_copy(update={"completed": not self.completed})

    def is_overdue(self) -> bool:
        if not self.due_date or self.completed:
            return False
        return datetime.now() > self.due_date
```

---

### 2. Application層（ユースケース）

**責務**:
- アプリケーション固有のビジネスフロー
- ドメインエンティティのオーケストレーション
- DTOの変換

**依存**: Domain層のみ

**主要コンポーネント**:

| コンポーネント | 説明 |
|---------------|------|
| `CreateTodoUseCase` | Todo作成のワークフロー |
| `UpdateTodoUseCase` | Todo更新のワークフロー |
| `GetTodosUseCase` | Todoリスト取得のワークフロー |
| `ToggleTodoUseCase` | 完了状態切り替えのワークフロー |
| `DeleteTodoUseCase` | Todo削除のワークフロー |
| `TodoInputDTO` | 入力データの検証 |
| `TodoOutputDTO` | 出力データの整形 |

**例**:
```python
class CreateTodoUseCase:
    def execute(self, input_dto: CreateTodoInputDTO) -> TodoOutputDTO:
        # 1. Value Objectの作成
        title = Title(value=input_dto.title)
        priority = Priority.from_string(input_dto.priority)

        # 2. Domain Entityの作成
        todo = TodoEntity(title=title, priority=priority, ...)

        # 3. 永続化
        created_todo = self.repository.save(todo)

        # 4. DTOに変換して返却
        return TodoOutputDTO.from_entity(created_todo)
```

---

### 3. Infrastructure層（実装詳細）

**責務**:
- データベースアクセスの実装
- 外部サービスとの連携
- フレームワーク固有の実装

**依存**: Domain層のインターフェースを実装

**主要コンポーネント**:

| コンポーネント | 説明 |
|---------------|------|
| `TodoModel` | SQLAlchemyのORMモデル |
| `TodoRepositoryImpl` | ITodoRepositoryの具体的な実装 |
| `TodoMapper` | Entity ↔ Model の変換 |
| `session.py` | データベースセッション管理 |

**例**:
```python
class TodoRepositoryImpl(ITodoRepository):
    def save(self, todo: TodoEntity) -> TodoEntity:
        # 1. Domain Entity → SQLAlchemy Model
        model = self.mapper.to_model(todo)

        # 2. データベースに保存
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)

        # 3. SQLAlchemy Model → Domain Entity
        return self.mapper.to_entity(model)
```

**TodoMapperの役割**:
```python
class TodoMapper:
    @staticmethod
    def to_entity(model: TodoModel) -> TodoEntity:
        """SQLAlchemy Model → Domain Entity"""
        return TodoEntity(
            id=TodoId(value=model.id),
            title=Title(value=model.title),
            priority=Priority(model.priority.value),
            ...
        )

    @staticmethod
    def to_model(entity: TodoEntity) -> TodoModel:
        """Domain Entity → SQLAlchemy Model"""
        return TodoModel(
            title=str(entity.title),
            priority=PriorityEnum(entity.priority.value),
            ...
        )
```

---

### 4. Presentation層（HTTP インターフェース）

**責務**:
- HTTPリクエスト/レスポンスの処理
- ルーティング
- テンプレートレンダリング

**依存**: すべての層（最外層）

**主要コンポーネント**:

| コンポーネント | 説明 |
|---------------|------|
| `todos.py` | FastAPIルーター（エンドポイント定義） |
| `dependencies.py` | Use Caseの依存性注入設定 |

**例**:
```python
@router.post("", response_class=HTMLResponse, status_code=201)
async def create_todo_html(
    request: Request,
    title: str = Form(...),
    use_case: CreateTodoUseCase = Depends(get_create_todo_use_case)
):
    # 1. FormデータをDTOに変換
    input_dto = CreateTodoInputDTO(title=title, ...)

    # 2. Use Caseを実行
    todo = use_case.execute(input_dto)

    # 3. テンプレートをレンダリング
    return templates.TemplateResponse("todos/item.html", {"todo": todo})
```

---

## 依存性注入（DI）のフロー

```mermaid
graph TB
    A[FastAPI Router] -->|Depends| B[get_create_todo_use_case]
    B -->|Depends| C[get_todo_repository]
    C -->|Depends| D[get_db]
    D --> E[SessionLocal]

    C --> F[TodoRepositoryImpl]
    B --> G[CreateTodoUseCase]

    G -.uses.-> H[ITodoRepository<br/>Interface]
    F -.implements.-> H

    style H fill:#e1f5ff,stroke:#4a90e2,stroke-width:3px
    style F fill:#ffe1e1
    style G fill:#fff4e1
```

**依存性の解決順序**:
1. `get_db()` → `Session` を生成
2. `get_todo_repository(Session)` → `TodoRepositoryImpl` を生成
3. `get_create_todo_use_case(TodoRepositoryImpl)` → `CreateTodoUseCase` を生成
4. Router がインジェクトされた `CreateTodoUseCase` を使用

---

## Immutabilityパターン

Domain Entityは不変（Immutable）です。変更時は新しいインスタンスを返します。

```python
# ❌ 悪い例（Mutation）
def toggle_completion(self):
    self.completed = not self.completed  # 既存のインスタンスを変更

# ✅ 良い例（Immutability）
def toggle_completion(self) -> "TodoEntity":
    return self.model_copy(update={"completed": not self.completed})
```

**利点**:
- スレッドセーフ
- 副作用がない
- テストが容易
- 履歴追跡が簡単

---

## エンドポイント一覧

### HTML Endpoints（HTMX）

| メソッド | パス | 説明 | Use Case |
|---------|------|------|----------|
| GET | `/todos/list` | Todoリスト取得（HTML） | GetTodosUseCase |
| POST | `/todos` | Todo作成（HTML） | CreateTodoUseCase |
| PUT | `/todos/{id}/toggle` | 完了状態切り替え（HTML） | ToggleTodoUseCase |
| DELETE | `/todos/{id}` | Todo削除 | DeleteTodoUseCase |
| GET | `/todos/{id}/view` | Todo詳細表示（HTML） | GetTodoUseCase |
| GET | `/todos/{id}/edit` | Todo編集フォーム（HTML） | GetTodoUseCase |
| PUT | `/todos/{id}` | Todo更新（HTML） | UpdateTodoUseCase |

### JSON API Endpoints

| メソッド | パス | 説明 | Use Case |
|---------|------|------|----------|
| GET | `/todos` | Todoリスト取得（JSON） | GetTodosUseCase |
| GET | `/todos/{id}` | Todo詳細取得（JSON） | GetTodoUseCase |

---

## テスト戦略

### 1. Domain層のテスト

```python
# Unit Test（フレームワーク不要）
def test_toggle_completion():
    todo = TodoEntity(title=Title(value="Test"), completed=False)
    toggled = todo.toggle_completion()

    assert todo.completed == False  # 元のインスタンスは不変
    assert toggled.completed == True  # 新しいインスタンス
    assert todo is not toggled  # 異なるインスタンス
```

### 2. Application層のテスト

```python
# Unit Test（モックRepositoryを使用）
def test_create_todo_use_case():
    mock_repo = Mock(spec=ITodoRepository)
    use_case = CreateTodoUseCase(mock_repo)

    input_dto = CreateTodoInputDTO(title="Test", priority="high")
    result = use_case.execute(input_dto)

    mock_repo.save.assert_called_once()
```

### 3. Infrastructure層のテスト

```python
# Integration Test（実際のDBを使用）
def test_repository_save(db_session):
    repo = TodoRepositoryImpl(db_session)
    entity = TodoEntity(title=Title(value="Test"), ...)

    saved = repo.save(entity)

    assert saved.id is not None
    assert saved.title.value == "Test"
```

### 4. Presentation層のテスト

```python
# Integration Test（TestClientを使用）
def test_create_todo_endpoint(client):
    response = client.post("/todos", data={"title": "Test"})

    assert response.status_code == 201
    assert "Test" in response.text
```

---

## アーキテクチャの利点

### 1. テスト容易性

各層を独立してテストできます：
- **Domain層**: フレームワーク不要の純粋なユニットテスト
- **Application層**: モックRepositoryでテスト
- **Infrastructure層**: 実DBで統合テスト
- **Presentation層**: TestClientでE2Eテスト

### 2. 柔軟性

フレームワークやデータベースを変更しても、Domain層は影響を受けません：
- SQLAlchemy → Django ORM への変更も可能
- PostgreSQL → MongoDB への変更も可能
- FastAPI → Flask への変更も可能

### 3. 保守性

明確な責任分離により、コードの理解と保守が容易です：
- ビジネスロジックは Domain層に集約
- データアクセスは Infrastructure層に隔離
- HTTPハンドリングは Presentation層に限定

### 4. 拡張性

新しい機能を追加する際、既存のコードへの影響を最小限に抑えられます：
- 新しいUse Caseを追加するだけ
- 既存のDomain Entityを再利用
- 新しいRepositoryを追加してもDomain層は不変

---

## まとめ

本アプリケーションのクリーンアーキテクチャは、以下の原則に従っています：

1. **依存性の方向**: 外側から内側へ（Domain層は他に依存しない）
2. **関心の分離**: 各層が明確な責務を持つ
3. **テスト可能性**: 各層を独立してテスト可能
4. **拡張性**: 新機能の追加が容易
5. **保守性**: コードの理解と修正が容易

このアーキテクチャにより、長期的に保守可能で拡張性の高いアプリケーションを実現しています。
