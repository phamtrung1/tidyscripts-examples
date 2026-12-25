"""A tiny local REST API (stdlib only) that stands in for a real tool.

It needs a bearer token, returns 25 records per page and answers
"429 Too Many Requests" on two requests to mimic a rate limit.
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

TOKEN = "demo-token"
RATE_LIMITED = {4, 9}  # request numbers that get a 429


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, code, body, extra=None):
        raw = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        self.server.count += 1
        if self.headers.get("Authorization") != f"Bearer {TOKEN}":
            return self.send(401, {"error": "invalid token"})
        if self.server.count in RATE_LIMITED:
            return self.send(429, {"error": "slow down"},
                             {"Retry-After": "1"})
        q = parse_qs(urlparse(self.path).query)
        page = int(q.get("page", ["1"])[0])
        size = min(int(q.get("per_page", ["25"])[0]), 25)
        rows = self.server.rows
        chunk = rows[(page - 1) * size: page * size]
        more = page * size < len(rows)
        self.send(200, {"data": chunk, "page": page, "total": len(rows),
                        "next_page": page + 1 if more else None})


def start_server():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.rows = json.load(open("api_data.json"))
    server.count = 0
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}"
