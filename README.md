# FastAPI HTMX Todo

FastAPIとHTMXを使用したモダンなTodoアプリケーション。

## 概要

このプロジェクトは、バックエンドにFastAPI、フロントエンドにHTMXを使用したシンプルで高速なTodoアプリケーションです。従来のSPA（Single Page Application）とは異なり、HTMXを使用することで、JavaScriptフレームワークなしでインタラクティブなUIを実現します。

## 技術スタック

- **Python**: 3.14.2
- **FastAPI**: 高性能なWebフレームワーク
- **HTMX**: 2.0.4（ローカルインストール版）
- **Tailwind CSS**: v4（Standalone CLI）
- **Jinja2**: テンプレートエンジン
- **uvicorn**: ASGIサーバー
- **uv**: 高速なPythonパッケージマネージャー
- **mise**: ツールバージョン管理

## 必要な環境

- [mise](https://mise.jdx.dev/) がインストールされていること

## セットアップ手順

1. リポジトリをクローン

```bash
git clone <repository-url>
cd fastapi_htmx_todo
```

2. mise設定ファイルを信頼

```bash
mise trust
```

3. 必要なツール（Python、uv）をインストール

```bash
mise install
```

4. 依存パッケージをインストール

```bash
mise exec -- uv sync
```

5. Tailwind CSS CLIをダウンロード

```bash
mkdir -p bin
curl -sLO https://github.com/tailwindlabs/tailwindcss/releases/latest/download/tailwindcss-macos-arm64
chmod +x tailwindcss-macos-arm64
mv tailwindcss-macos-arm64 bin/tailwindcss
```

6. 初回CSSビルド

```bash
./bin/tailwindcss -i src/static/css/input.css -o src/static/css/output.css
```

## アプリの起動

以下のコマンドでアプリケーションを起動します：

```bash
mise exec -- fastapi-htmx-todo
```

このコマンドは以下を自動的に実行します：
- ✅ **FastAPI アプリケーション**（ホットリロード有効）
- ✅ **Tailwind CSS watch**（自動ビルド）

起動後、ブラウザで以下にアクセスしてください：

- **アプリケーション**: http://localhost:8000
- **API ドキュメント（Swagger UI）**: http://localhost:8000/docs
- **ヘルスチェック**: http://localhost:8000/health

Pythonコードやテンプレートを変更すると、自動的に反映されます。

## プロジェクト構造

```
fastapi_htmx_todo/
├── .mise.toml              # mise設定ファイル
├── pyproject.toml          # Pythonプロジェクト設定
├── README.md               # このファイル
├── bin/                    # バイナリ（gitignore対象）
│   └── tailwindcss         # Tailwind CSS CLI
└── src/
    ├── __init__.py         # パッケージ初期化
    ├── main.py             # FastAPIアプリケーション
    ├── routers/            # APIルーター
    ├── templates/          # Jinja2テンプレート
    │   ├── base.html       # ベーステンプレート
    │   └── index.html      # トップページ
    └── static/             # 静的ファイル
        ├── css/
        │   ├── input.css   # Tailwind入力ファイル
        │   └── output.css  # Tailwind出力ファイル（gitignore対象）
        └── js/
            └── htmx.min.js
```

## 開発

### Tailwind CSS の手動ビルド

通常は自動でビルドされますが、手動でCSSをビルドしたい場合：

```bash
./bin/tailwindcss -i src/static/css/input.css -o src/static/css/output.css
```

プロダクションビルド（最適化・圧縮）：

```bash
./bin/tailwindcss -i src/static/css/input.css -o src/static/css/output.css --minify
```

### 依存パッケージの追加

```bash
mise exec -- uv add <package-name>
```

### 依存パッケージの削除

```bash
mise exec -- uv remove <package-name>
```

## ライセンス

MIT
