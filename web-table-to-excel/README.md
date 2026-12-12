# Download a Table from a Website into Excel with Python (pandas.read_html): Every Page

▶ **Video:** https://www.youtube.com/watch?v=1_1RmOguifU (published 2027-01-27)

Copying a table from a web page into Excel works once. When the table is split over several pages and you need it every month, Python does it better. In this video we use requests and pandas.read_html to download every page of a table, pick the right table out of several on the page, clean prices that contain dollar signs, footnote markers and dashes, and save a two-sheet Excel workbook with real numbers and dates. We hit three real gotchas on camera: a 403 Forbidden for Python's default client, read_html returning every table on the page including the menu, and a price column that is still text. To stay reproducible and polite, the demo reads a small test website running on this machine; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd web-table-to-excel
python first_try.py
python peek_tables.py
python scrape.py
python check_excel.py
```

Requires pandas, lxml, requests and openpyxl (pip install pandas lxml requests openpyxl). Check a site's terms and robots.txt, prefer an official download or API when one exists, and keep requests slow and few.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_html](https://pandas.pydata.org/docs/reference/api/pandas.read_html.html)
- [pandas.DataFrame.to_excel / ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html)
- [Requests: Quickstart (params, headers, timeouts)](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [pandas.to_numeric (errors='coerce')](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
