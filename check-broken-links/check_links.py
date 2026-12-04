import csv
from concurrent.futures import ThreadPoolExecutor
import requests
import testsite

testsite.start()
rows = list(csv.DictReader(open("links.csv")))
urls = sorted({r["URL"] for r in rows})

def check(url):
    try:
        r = requests.head(url, allow_redirects=True, timeout=2)
        if r.status_code in (403, 405):                   # server refuses HEAD: ask again with GET
            r = requests.get(url, allow_redirects=True, timeout=2, stream=True)
        moved = r.url if r.history else ""
        return url, r.status_code, moved
    except requests.RequestException as e:
        return url, type(e).__name__, ""

with ThreadPoolExecutor(max_workers=16) as pool:
    results = {url: (status, moved) for url, status, moved in pool.map(check, urls)}

broken = [r for r in rows if results[r["URL"]][0] != 200]
moved = [r for r in rows if results[r["URL"]][1]]
print(f"Links: {len(rows)} · unique URLs: {len(urls)} · broken: {len(broken)} · redirected: {len(moved)}")
print("\nBROKEN")
for r in sorted(broken, key=lambda r: r["Page"]):
    print(f"  {r['Page']:<22} {r['URL'].replace('http://127.0.0.1:8899', ''):<12} {results[r['URL']][0]}")
print("\nREDIRECTED (update the link)")
for r in moved:
    print(f"  {r['URL'].replace('http://127.0.0.1:8899', ''):<10} -> {results[r['URL']][1].replace('http://127.0.0.1:8899', '')}")

with open("link_report.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Page", "URL", "Status", "Redirects to"])
    w.writerows([r["Page"], r["URL"], *results[r["URL"]]] for r in rows)
