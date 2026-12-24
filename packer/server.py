from __future__ import annotations

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class CorsHandler(SimpleHTTPRequestHandler):
    # the Windows registry can hand back a wrong type for .svg, and a CSS mask or favicon needs the right one
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".svg": "image/svg+xml"}

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, OPTIONS")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.end_headers()

    def log_message(self, format: str, *args) -> None:  # quiet: one line per wav is noise
        pass


def serve(directory: Path, host: str = "127.0.0.1", port: int = 8765) -> None:
    handler = partial(CorsHandler, directory=str(directory.resolve()))
    with ThreadingHTTPServer((host, port), handler) as server:
        print(f"Serving {directory.resolve()}")
        print(f"Play:   http://{host}:{port}/site/play.html")
        print(f"Browse: http://{host}:{port}/site/index.html")
        print("Ctrl+C to stop.")
        server.serve_forever()
