def main() -> None:
    """Run the FastAPI application with uvicorn and Tailwind CSS watch."""
    import subprocess
    import sys
    from pathlib import Path
    import signal
    import atexit

    # Get project root directory
    project_root = Path(__file__).resolve().parent.parent

    # Tailwind CSS settings
    tailwind_bin = project_root / "bin" / "tailwindcss"
    input_css = project_root / "src" / "static" / "css" / "input.css"
    output_css = project_root / "src" / "static" / "css" / "output.css"

    # Start Tailwind CSS watch process
    tailwind_process = None
    if tailwind_bin.exists():
        try:
            tailwind_process = subprocess.Popen(
                [
                    str(tailwind_bin),
                    "-i", str(input_css),
                    "-o", str(output_css),
                    "--watch"
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            print(f"✓ Tailwind CSS watch started (PID: {tailwind_process.pid})")

            # Register cleanup handler
            def cleanup():
                if tailwind_process and tailwind_process.poll() is None:
                    tailwind_process.terminate()
                    tailwind_process.wait()
                    print("\n✓ Tailwind CSS watch stopped")

            atexit.register(cleanup)
            signal.signal(signal.SIGINT, lambda s, f: (cleanup(), sys.exit(0)))
            signal.signal(signal.SIGTERM, lambda s, f: (cleanup(), sys.exit(0)))

        except Exception as e:
            print(f"⚠ Failed to start Tailwind CSS watch: {e}")
    else:
        print(f"⚠ Tailwind CSS binary not found at {tailwind_bin}")

    # Start FastAPI application
    import uvicorn
    try:
        uvicorn.run(
            "src.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True
        )
    finally:
        if tailwind_process and tailwind_process.poll() is None:
            tailwind_process.terminate()
            tailwind_process.wait()
