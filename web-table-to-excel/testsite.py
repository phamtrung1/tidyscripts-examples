"""A small fake 'open data' website on 127.0.0.1, so the demo never scrapes anyone's real site."""
import random
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 8898
random.seed(3)
STATIONS = ["North Depot", "Harbor Road", "Airport", "Mill Street", "East Gate", "Riverside"]
ROWS = []
for month in range(1, 13):
    for s in STATIONS:
        price = round(3.05 + month * 0.03 + random.uniform(-0.12, 0.12), 2)
        gallons = random.randint(180_000, 1_450_000)
        ROWS.append((f"2026-{month:02d}", s, price, gallons))
PER_PAGE = 25


def cell_price(p, i):
    if i % 17 == 5:
        return "—"                       # not reported
    return f"${p:.2f}" + ("[a]" if i % 11 == 3 else "")


def page(n):
    chunk = ROWS[(n - 1) * PER_PAGE: n * PER_PAGE]
    if not chunk:
        return "<html><body><p>No more results.</p></body></html>"
    body = "".join(f"<tr><td>{m}</td><td>{s}</td><td>{cell_price(p, (n - 1) * PER_PAGE + i)}</td><td>{g:,}</td></tr>"
                   for i, (m, s, p, g) in enumerate(chunk))
    return f"""<html><head><title>Lakeview County Open Data (demo)</title></head><body>
<table><tr><td>Home</td><td>Datasets</td><td>Contact</td></tr></table>
<h2>Fuel sales by station</h2>
<table border=1><thead><tr><th>Month</th><th>Station</th><th>Avg price / gal</th><th>Gallons sold</th></tr></thead>
<tbody>{body}</tbody></table>
<p>[a] Revised figure. — Not reported.</p>
<table><tr><th>Page</th><td>{n}</td><th>Rows per page</th><td>{PER_PAGE}</td></tr></table>
</body></html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        u = urlparse(self.path)
        if u.path != "/datasets/fuel-sales":
            self.send_response(404); self.end_headers(); return
        if "python-urllib" in self.headers.get("User-Agent", "").lower():
            self.send_response(403); self.end_headers(); return   # many sites block the default client
        n = int(parse_qs(u.query).get("page", ["1"])[0])
        data = page(n).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class Server(ThreadingHTTPServer):
    request_queue_size = 64


def start():
    srv = Server(("127.0.0.1", PORT), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{PORT}/datasets/fuel-sales"
