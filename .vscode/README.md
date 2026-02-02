# VSCode設定ガイド

このディレクトリには、FastAPI HTMX Todoアプリケーション開発のためのVSCode設定が含まれています。

## 📁 設定ファイル

| ファイル | 説明 |
|---------|------|
| `settings.json` | プロジェクト固有のエディタ設定 |
| `extensions.json` | 推奨VSCode拡張機能 |
| `launch.json` | デバッグ設定 |
| `tasks.json` | タスク設定（ビルド、テストなど） |

---

## 🔧 推奨拡張機能

プロジェクトを開くと、VSCodeが推奨拡張機能のインストールを提案します。

### 必須
- **Python** (`ms-python.python`) - Python言語サポート
- **Pylance** (`ms-python.vscode-pylance`) - 高速な型チェックと補完
- **Ruff** (`charliermarsh.ruff`) - 高速なリンター/フォーマッター

### 推奨
- **Jinja** (`samuelcolvin.jinjahtml`) - Jinja2テンプレートサポート
- **Tailwind CSS** (`bradlc.vscode-tailwindcss`) - Tailwind CSS補完
- **SQLite Viewer** (`alexcvzz.vscode-sqlite`) - SQLiteデータベース閲覧
- **Mermaid Preview** (`bierner.markdown-mermaid`) - Mermaid図のプレビュー

---

## 🐛 デバッグ設定

### 利用可能な起動設定

1. **FastAPI: Run Application** (推奨)
   - 通常のHTTPでアプリケーションを起動
   - ホットリロード有効
   - ポート: 8000

2. **FastAPI: Run with HTTPS**
   - HTTPSでアプリケーションを起動
   - `localhost.pem`と`localhost-key.pem`が必要

3. **Python: Current File**
   - 現在開いているPythonファイルを実行

4. **Python: Run Tests**
   - すべてのテストを実行

5. **Python: Run Tests (Current File)**
   - 現在開いているテストファイルのみ実行

### デバッグの開始方法

1. **F5キー**を押す、または
2. 左サイドバーの「実行とデバッグ」アイコンをクリック
3. 起動設定を選択して緑の再生ボタンをクリック

### ブレークポイントの設定

- コード行番号の左側をクリックして赤い点を配置
- デバッグ実行時にその行で停止

---

## ⚙️ タスク

### よく使うタスク

| タスク名 | 説明 | ショートカット |
|---------|------|---------------|
| Start FastAPI Application | アプリケーション起動 | `Cmd+Shift+B` (macOS) |
| Run Tests | テスト実行 | `Cmd+Shift+T` (macOS) |
| Ruff: Lint | コードをチェック | - |
| Ruff: Format | コードをフォーマット | - |
| Install Dependencies | 依存関係インストール | - |

### タスクの実行方法

1. **コマンドパレット**を開く: `Cmd+Shift+P` (macOS) / `Ctrl+Shift+P` (Windows/Linux)
2. 「Tasks: Run Task」を選択
3. 実行したいタスクを選択

または

- **ビルド**: `Cmd+Shift+B` (macOS) / `Ctrl+Shift+B` (Windows/Linux)
- **テスト**: `Cmd+Shift+T` (macOS) / `Ctrl+Shift+T` (Windows/Linux)

---

## ⌨️ 便利なショートカット

### 一般

| 操作 | macOS | Windows/Linux |
|------|-------|---------------|
| コマンドパレット | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| ファイル検索 | `Cmd+P` | `Ctrl+P` |
| シンボル検索 | `Cmd+T` | `Ctrl+T` |
| 全体検索 | `Cmd+Shift+F` | `Ctrl+Shift+F` |
| ターミナル表示 | `Ctrl+\`` | `Ctrl+\`` |
| サイドバー表示切替 | `Cmd+B` | `Ctrl+B` |

### 編集

| 操作 | macOS | Windows/Linux |
|------|-------|---------------|
| フォーマット | `Shift+Option+F` | `Shift+Alt+F` |
| 定義へジャンプ | `F12` | `F12` |
| 参照を検索 | `Shift+F12` | `Shift+F12` |
| 名前変更 | `F2` | `F2` |
| クイックフィックス | `Cmd+.` | `Ctrl+.` |

### デバッグ

| 操作 | macOS | Windows/Linux |
|------|-------|---------------|
| デバッグ開始/継続 | `F5` | `F5` |
| ステップオーバー | `F10` | `F10` |
| ステップイン | `F11` | `F11` |
| ステップアウト | `Shift+F11` | `Shift+F11` |

---

## 🎨 コーディング規約

### Python

- **フォーマッター**: Ruff
- **行の長さ**: 88文字（Blackスタイル）
- **インデント**: スペース4つ
- **保存時自動フォーマット**: 有効

### HTML/Jinja2

- **インデント**: スペース2つ
- **Emmet**: 有効

### JSON/YAML

- **インデント**: スペース2つ

---

## 📝 settings.jsonの主要設定

### Python

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.typeCheckingMode": "basic",
  "python.languageServer": "Pylance"
}
```

### フォーマッター

```json
{
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true
  }
}
```

### ファイル除外

```json
{
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/.pytest_cache": true
  }
}
```

---

## 🔍 トラブルシューティング

### Pythonインタプリタが見つからない

1. **コマンドパレット** → 「Python: Select Interpreter」
2. mise経由のPythonを選択: `mise exec -- python`

### フォーマッターが動作しない

1. Ruff拡張機能がインストールされているか確認
2. `settings.json`で`"editor.defaultFormatter": "charliermarsh.ruff"`が設定されているか確認

### デバッグが開始できない

1. `mise`がインストールされているか確認
2. `mise install`を実行
3. 依存関係がインストールされているか確認: `mise exec -- uv pip install -e .`

### HTTPS起動時にエラー

1. SSL証明書が存在するか確認: `localhost.pem`, `localhost-key.pem`
2. `mkcert`で証明書を生成: `mkcert localhost`

---

## 📚 関連ドキュメント

- [VSCode Python Tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- [VSCode Debugging](https://code.visualstudio.com/docs/editor/debugging)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

## 💡 ヒント

### 1. マルチカーソル編集

同じ単語を複数選択: `Cmd+D` (macOS) / `Ctrl+D` (Windows/Linux)

### 2. Zen Mode

集中モード: `Cmd+K Z` (macOS) / `Ctrl+K Z` (Windows/Linux)

### 3. Split Editor

エディタを分割: `Cmd+\` (macOS) / `Ctrl+\` (Windows/Linux)

### 4. Pythonインタラクティブウィンドウ

選択したコードを実行: `Shift+Enter`

### 5. Git統合

サイドバーからGit操作を実行可能:
- 変更の確認
- コミット
- プッシュ/プル
- ブランチ切り替え
