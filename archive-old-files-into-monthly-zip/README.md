# Archive Old Files into Monthly Zip Files with Python (zipfile, Safe and Verified)

▶ **Video:** https://www.youtube.com/watch?v=jNF5hTBV9tw (published 2027-02-12)

A shared folder with months of old exports, scans and invoices slows everything down. In this video we write a short Python script with the standard library zipfile module that finds files older than 30 days, groups them by the month they were last modified, and packs each month into its own zip file. It previews first, checks every archive before deleting anything, and can be run again safely. All files are synthetic (generated with a fixed seed) and every number on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd archive-old-files-into-monthly-zip
python make_data.py
python archive.py
python archive.py --apply
python verify.py
python archive.py --apply
ls archive
```

Standard library only (zipfile, pathlib, datetime). Python 3.10+ on Windows, macOS and Linux. The demo uses a fixed 'today' of 2025-10-15 so results are reproducible.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [zipfile — Work with ZIP archives](https://docs.python.org/3/library/zipfile.html)
- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [datetime — Basic date and time types](https://docs.python.org/3/library/datetime.html)
- [os.stat_result.st_mtime](https://docs.python.org/3/library/os.html#os.stat_result)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
