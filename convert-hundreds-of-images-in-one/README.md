# Batch Resize Images in Python: Resize, Rename and Compress 240 Photos (Pillow)

▶ **Video:** https://www.youtube.com/watch?v=fJ2v39pKvpE (published 2027-01-13)

A folder of product photos straight from a phone or camera is too big for the web, mixed in format, and named IMG_4821. In this video we write one Python script with Pillow that turns every image the right way up, shrinks it to a maximum size without ever upscaling, puts transparent PNG backgrounds on white, saves a compressed JPEG, and renames it from a products spreadsheet by SKU and product name. Unreadable files are logged instead of crashing the run, and a second script re-opens every output to check it. The photos are synthetic (generated with a fixed seed), and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd convert-hundreds-of-images-in-one
python make_photos.py
ls photos | head -n 6 && head -n 4 products.csv
python orientation.py
python batch.py
python check.py
python quality.py
python export_visuals.py
```

Runs with Python 3.10+ and Pillow (pip install pillow). Everything else is the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Pillow: Image.thumbnail](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.thumbnail)
- [Pillow: ImageOps.exif_transpose](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.exif_transpose)
- [Pillow: JPEG saving options (quality, optimize, progressive)](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#jpeg-saving)
- [Pillow: WebP format](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#webp)
- [Pillow: resampling filters](https://pillow.readthedocs.io/en/stable/handbook/concepts.html#filters)
- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [csv module](https://docs.python.org/3/library/csv.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
