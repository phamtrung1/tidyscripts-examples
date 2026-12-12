# Check Hundreds of Links for Broken URLs Automatically with Python (requests)

▶ **Video:** https://www.youtube.com/watch?v=wzWZ4sbdgG0 (published 2026-12-28)

Handbooks, wikis and help pages collect links, and links quietly die. In this video we build a link checker with Python and requests: read a list of links, check each unique URL once, follow redirects, treat timeouts and server errors as broken, and write a report that says which page each broken link lives on. We hit a real gotcha on camera (a server that answers HEAD with 405 even though the page works) and measure the real speed-up from checking 16 links at a time. To stay reproducible and polite, the demo checks a small test server running on this machine; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd check-broken-links
python make_links.py
python head_gotcha.py
python check_links.py
python speed.py
```

Requires requests (pip install requests). Only check sites you own or are allowed to check, keep concurrency modest, and identify your checker if you run it against other people's websites.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Requests: Quickstart (redirects, timeouts, history)](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [concurrent.futures.ThreadPoolExecutor](https://docs.python.org/3/library/concurrent.futures.html)
- [MDN: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [MDN: HEAD request method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/HEAD)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
