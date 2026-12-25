"""Shows what a wrong API token looks like."""
import urllib.error

from fake_api import start_server
from task import get_json

server, base = start_server()
try:
    get_json(f"{base}/tickets?page=1", "wrong-token")
except urllib.error.HTTPError as err:
    print(f"HTTP {err.code}: {err.reason}")
    print("Nothing was fetched, nothing was saved.")
server.shutdown()
