# Bulk Rename Files with Python: Dates, Numbering, Dry Run and Undo (pathlib)

▶ **Video:** https://www.youtube.com/watch?v=I3JaSYOr6NM (published 2027-01-01)

Scan 1, Scan 10, Scan 2. Dates written three different ways. 'Budget FINAL (2)'. In this video we bulk rename a messy folder with Python and pathlib: turn any date in the name into ISO format at the front, zero-pad numbers so files sort correctly, lowercase everything, and refuse to overwrite anything. The script does a dry run by default, only renames with --apply, and writes an undo log so every rename can be reversed with one command. We hit two real gotchas on camera: sorted() putting Scan 10 before Scan 2, and the Mac's case-insensitive file system making photo.jpg 'already exist' when only photo.JPG does. Every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd bulk-rename-files
python make_files.py
python listing.py
python sort_gotcha.py
python case_gotcha.py
python rename.py inbox
python rename.py inbox --apply
python listing.py
python undo.py
```

Standard library only (Python 3.9+). Always run the dry run first, and keep rename_log.csv until you are sure you don't need to undo.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pathlib: Path.rename, Path.iterdir](https://docs.python.org/3/library/pathlib.html)
- [datetime.strptime format codes](https://docs.python.org/3/library/datetime.html#format-codes)
- [Python re module](https://docs.python.org/3/library/re.html)
- [ISO 8601 date format (overview)](https://www.iso.org/iso-8601-date-and-time-format.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
