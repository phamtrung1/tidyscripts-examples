import requests
import testsite

base = testsite.start()
url = base + "/nohead/1"
print("HEAD", url, "->", requests.head(url, timeout=2).status_code)
print("GET ", url, "->", requests.get(url, timeout=2).status_code)
