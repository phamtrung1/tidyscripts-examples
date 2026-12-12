# Back Up Important Folders Automatically with Python: Snapshots, Verify and Restore

▶ **Video:** https://www.youtube.com/watch?v=Ec64lLlOTS8 (published 2026-12-08)

Most people only think about backups after losing a file. In this video we build a 30-line Python backup script that takes dated snapshots of a folder, copies only what changed (unchanged files are hard-linked, so extra snapshots cost almost no space), keeps the last few snapshots, verifies every file byte for byte, and restores a deleted file in one command. We also cover the limits honestly: what retention means for deleted files, and why a backup on the same disk is not enough. All files in the demo are generated placeholders, and every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd backup-folders
python make_files.py
python backup.py 2026-11-30_1800
python verify.py
python edit_some.py
python backup.py 2026-12-01_1800
python restore.py Contracts/lease.docx
python backup.py 2026-12-02_1800
python backup.py 2026-12-03_1800
python disk_usage.py
python verify.py
```

Standard library only (hashlib, shutil, pathlib). Path.hardlink_to needs Python 3.10+. Hard links require the snapshots to live on one drive (e.g. an external disk).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [shutil.copy2 (copies data and metadata)](https://docs.python.org/3/library/shutil.html#shutil.copy2)
- [Path.hardlink_to](https://docs.python.org/3/library/pathlib.html#pathlib.Path.hardlink_to)
- [hashlib — secure hashes (SHA-256)](https://docs.python.org/3/library/hashlib.html)
- [CISA: Data backup options (3-2-1 guidance)](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
