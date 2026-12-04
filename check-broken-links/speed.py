import time
from concurrent.futures import ThreadPoolExecutor
import requests
import testsite

base = testsite.start()
urls = [f"{base}/docs/{n}" for n in range(1, 41)]
t = time.time()
for u in urls:
    requests.head(u, timeout=2)
one = time.time() - t
t = time.time()
with ThreadPoolExecutor(max_workers=16) as pool:
    list(pool.map(lambda u: requests.head(u, timeout=2), urls))
many = time.time() - t
print(f"40 links, one at a time: {one:.1f} s")
print(f"40 links, 16 at a time:  {many:.1f} s")
print(f"Speed-up: about {one / many:.0f}x")
