import os
import sys
import json

# Ensure backend directory is in sys.path so all imports (main, database, models) resolve
backend_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend")
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

try:
    from main import app
except Exception as import_err:
    err_info = {"error": type(import_err).__name__, "detail": str(import_err)}

    async def app(scope, receive, send):
        if scope.get("type") != "http":
            return
        body = json.dumps(err_info).encode("utf-8")
        await send({
            "type": "http.response.start",
            "status": 500,
            "headers": [
                (b"content-type", b"application/json"),
                (b"access-control-allow-origin", b"*"),
            ],
        })
        await send({"type": "http.response.body", "body": body})
