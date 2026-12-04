"""A tiny fake intranet on 127.0.0.1 so the demo never touches anyone's real website."""
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8899

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, location=None):
        self.send_response(code)
        if location:
            self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def route(self, method):
        path = self.path
        time.sleep(0.1)                                   # pretend to be a real server
        if path.startswith("/docs/"):
            self.reply(200)
        elif path.startswith("/old/"):
            self.reply(301, path.replace("/old/", "/docs/"))
        elif path.startswith("/gone/"):
            self.reply(404)
        elif path == "/error":
            self.reply(500)
        elif path == "/slow":
            time.sleep(4)
            self.reply(200)
        elif path.startswith("/nohead/"):
            self.reply(405 if method == "HEAD" else 200)  # some servers refuse HEAD
        else:
            self.reply(404)

    def do_HEAD(self):
        self.route("HEAD")

    def do_GET(self):
        self.route("GET")

class Server(ThreadingHTTPServer):
    request_queue_size = 128

def start():
    server = Server(("127.0.0.1", PORT), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{PORT}"
