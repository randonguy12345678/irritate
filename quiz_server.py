#!/usr/bin/env python3
"""Read-only public quiz host; local progress/bookmarks remain in each browser."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent

class QuizHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_POST(self):
        # Prevent visitors from modifying the shared question bank or shared server data.
        self.send_error(403, "This hosted quiz is read-only.")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8766"))
    server = ThreadingHTTPServer(("0.0.0.0", port), QuizHandler)
    print(f"Loksewa GK is running on 0.0.0.0:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
