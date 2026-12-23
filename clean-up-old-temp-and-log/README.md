# Delete Old Files with Python: Clean Up Temp and Log Files Safely (Dry Run + Log)

▶ **Video:** https://www.youtube.com/watch?v=tM5EGPVFtTE (published 2026-12-28)

Temp folders and log directories grow until a disk fills up, and a careless cleanup script can delete the wrong thing. In this video we write a short Python script with pathlib that deletes old temp and log files by age and extension, runs as a dry run by default, protects files by name, skips symlinks, refuses to run in an unmarked folder and writes a log of every deleted file. The data is synthetic (generated with a fixed seed) and every number on screen comes from the real run. Deletion is permanent, so test on a copy first.

## Run it

```bash
pip install -r ../requirements.txt
cd clean-up-old-temp-and-log
python make_data.py
python task.py
python task.py --apply
python task.py --apply
python check.py
python task.py .
```

Standard library only (pathlib, csv, time). Works on Windows, macOS and Linux with Python 3.10+.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pathlib: Path.rglob and Path.unlink](https://docs.python.org/3/library/pathlib.html)
- [os.stat_result.st_mtime](https://docs.python.org/3/library/os.html#os.stat_result)
- [time.time](https://docs.python.org/3/library/time.html#time.time)
- [csv module](https://docs.python.org/3/library/csv.html)
- [sys.argv](https://docs.python.org/3/library/sys.html#sys.argv)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
