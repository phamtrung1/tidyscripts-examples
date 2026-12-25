# API to Excel with Python: Pagination, Rate Limits and Retries (pandas)

▶ **Video:** https://www.youtube.com/watch?v=XLNZtP6UPGw (published 2026-12-29)

Analysts often need data that lives inside a web tool, and the export button is capped, manual or missing fields. In this video we pull 237 support tickets from a paginated REST API with Python, wait and retry when the server answers 429 Too Many Requests, flatten the nested JSON with pandas and save a three-sheet Excel workbook. The API is a small local server and the data is synthetic (fixed seed), so every number shown is reproducible.

## Run it

```bash
pip install -r ../requirements.txt
cd call-a-rest-api-and-save
python make_data.py
python task.py
python export_visuals.py
python bad_token.py
```

Runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl). HTTP uses only the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [urllib.request documentation](https://docs.python.org/3/library/urllib.request.html)
- [MDN: 429 Too Many Requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429)
- [MDN: Retry-After header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Retry-After)
- [pandas.json_normalize](https://pandas.pydata.org/docs/reference/api/pandas.json_normalize.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)
- [http.server documentation](https://docs.python.org/3/library/http.server.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
