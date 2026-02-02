def main() -> None:
    """Run the FastAPI application with uvicorn."""
    import uvicorn
    uvicorn.run(
        "fastapi_htmx_todo.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
