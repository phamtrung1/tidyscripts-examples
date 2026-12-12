# Find Duplicate Files on Your Computer with Python (Safely — Nothing Gets Deleted)

▶ **Video:** https://www.youtube.com/watch?v=-sDUSu9KdQE (published 2026-12-14)

Shared drives and old laptop backups fill up with copies: 'Copy of report.pdf', 'final (1).xlsx', the same video in three folders. In this video we write a short Python script that finds files with identical content no matter what they are called, measures how much space they waste, and moves the extra copies into a review folder with a log, so nothing is deleted until you have looked. We also show why matching by file size alone gives false alarms. All files are generated placeholders, and every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd find-duplicate-files
python make_files.py
python size_only.py
python find_dupes.py
python find_dupes.py --move
python summary.py
head -n 3 duplicates_log.csv
python find_dupes.py
```

Standard library only (hashlib, shutil, pathlib, csv). Python 3.8+ (uses the := operator).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [hashlib — SHA-256](https://docs.python.org/3/library/hashlib.html)
- [collections.defaultdict](https://docs.python.org/3/library/collections.html#collections.defaultdict)
- [shutil.move](https://docs.python.org/3/library/shutil.html#shutil.move)
- [Path.rglob](https://docs.python.org/3/library/pathlib.html#pathlib.Path.rglob)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
