# Watch a Folder in Python and Process New Files Automatically (No Extra Libraries)

▶ **Video:** https://www.youtube.com/watch?v=mrUi6gq9k6s (published 2027-02-26)

Files keep arriving in a shared folder, and someone has to open each one, check it and file it away. In this video we write a small Python watcher that polls an inbox folder, waits until each file is completely written, then validates and sorts it: CSV and Excel files are checked for required columns, PDFs are counted, images get a thumbnail, duplicates and unknown types are rejected. Everything uses the standard library plus pandas, pypdf and Pillow. The sample files are synthetic (fixed seed) and every number on screen comes from a real run.

## Run it

```bash
pip install -r ../requirements.txt
cd watch-a-folder-and-process-new
python make_data.py
python task.py
ls
```

Python 3.10+, standard library plus pandas, openpyxl, pypdf and Pillow (pip install pandas openpyxl pypdf pillow).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [hashlib — Secure hashes and message digests](https://docs.python.org/3/library/hashlib.html)
- [threading — Thread-based parallelism](https://docs.python.org/3/library/threading.html)
- [pandas.read_csv documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pypdf documentation](https://pypdf.readthedocs.io/en/stable/)
- [Pillow: Image.thumbnail](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.thumbnail)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
