# Compare Two Folders in Python and Copy Only What Changed (Safe Sync, Dry Run)

▶ **Video:** https://www.youtube.com/watch?v=1kgc2nwOqFI (published 2027-02-22)

Two copies of a shared folder drift apart: someone edits a report, someone adds a file, someone touches a file without changing it. In this video we write a short Python script that compares two folders by content, shows a dry-run plan, and copies only the files that are new or really changed. It never deletes anything, and we prove why comparing by modified time alone can both copy too much and miss real edits. All files are generated with a fixed seed, and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd compare-two-folders-and-copy-only
python make_data.py
python compare.py
python gotcha.py
python compare.py --apply
python compare.py
python verify.py
```

Standard library only (pathlib, hashlib, shutil). Works on Windows, macOS and Linux with Python 3.10+.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [hashlib — Secure hashes and message digests](https://docs.python.org/3/library/hashlib.html)
- [shutil.copy2](https://docs.python.org/3/library/shutil.html#shutil.copy2)
- [filecmp — File and Directory Comparisons](https://docs.python.org/3/library/filecmp.html)
- [os.stat_result.st_mtime](https://docs.python.org/3/library/os.html#os.stat_result)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
