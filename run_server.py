"""Launch the Flash-Flood Risk Assessment server on port 8080."""
import os
import sys
import uvicorn

if __name__ == "__main__":
    project_dir = os.path.dirname(os.path.abspath(__file__))
    if project_dir not in sys.path:
        sys.path.insert(0, project_dir)
    os.chdir(project_dir)

    port = int(os.environ.get("PORT", 8080))
    host = os.environ.get("HOST", "127.0.0.1")
    print("=" * 65)
    print("  Flash-Flood Risk Assessment Server Running")
    print(f"  URL: http://{host}:{port}")
    print(f"  API Documentation: http://{host}:{port}/docs")
    print("=" * 65)
    uvicorn.run("app.main:app", host=host, port=port, reload=True)
