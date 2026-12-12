# Sort Photos into Folders by Date Taken (EXIF) with Python, with Undo

▶ **Video:** https://www.youtube.com/watch?v=YPhIt9_rHdo (published 2026-12-25)

A memory card dump or phone backup leaves hundreds of photos in one folder, and the file's modified date is useless because every copy or sync resets it. In this video we write a short Python script with Pillow that reads the date each photo was actually taken from its EXIF data, sorts the files into year and month folders, previews the plan first, never overwrites a file with the same name, and writes an undo log. The photos are tiny synthetic images generated with a fixed seed, so every number on screen is reproducible.

## Run it

```bash
pip install -r ../requirements.txt
cd sort-photos-into-folders-by-date
python make_data.py
python summary.py before
python sort_photos.py
python sort_photos.py --apply
python summary.py after
head -n 4 moves_log.csv
python undo.py
python summary.py check
```

Python 3.10+ and Pillow (pip install pillow). Everything else is the standard library. Works on Windows, macOS and Linux.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Pillow: Image.getexif and Image.Exif](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.getexif)
- [Pillow: ExifTags (tag names and IFDs)](https://pillow.readthedocs.io/en/stable/reference/ExifTags.html)
- [datetime.strptime format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-behavior)
- [pathlib: Path.rglob and Path.rename](https://docs.python.org/3/library/pathlib.html)
- [CIPA DC-008 Exif standard](https://www.cipa.jp/e/std/std-sec.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
