# Organize a Messy Downloads Folder Automatically with Python (pathlib, with Undo)

▶ **Video:** https://www.youtube.com/watch?v=TGNssYDxQkk (published 2026-11-27)

A Downloads folder with fifty loose files is a small daily tax on your attention. In this video we build a short Python script with pathlib that sorts files into folders by type and month, previews every move before touching anything, never overwrites a file with the same name, and keeps an undo log so you can put everything back in one command. All files in the demo are generated placeholders, and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd organize-downloads
python make_mess.py
python summary.py before
python organize.py
python organize.py --apply
python summary.py after
head -n 4 moves_log.csv
python collision_test.py
python undo.py
python summary.py check
```

Standard library only (pathlib, csv, datetime). Works on Windows, macOS and Linux with Python 3.10+.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [Path.rename (and its cross-platform caveats)](https://docs.python.org/3/library/pathlib.html#pathlib.Path.rename)
- [os.stat_result.st_mtime](https://docs.python.org/3/library/os.html#os.stat_result)
- [csv module](https://docs.python.org/3/library/csv.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
