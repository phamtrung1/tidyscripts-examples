# Generate QR Code Labels for Assets and Inventory from a Spreadsheet with Python

▶ **Video:** https://www.youtube.com/watch?v=Zbu-3r9eC-0 (published 2027-03-01)

Asset registers live in spreadsheets, but the stickers on the laptops, monitors and pallet jacks are usually typed by hand. In this video one Python script reads an asset spreadsheet, cleans the IDs, turns every ID into a QR code and lays the codes out on a 30-up label sheet as a PDF. The data is synthetic (fixed seed) so you can reproduce every number shown. The QR encoder in the demo is a small teaching implementation; the video explains its limits and when to use a maintained library instead.

## Run it

```bash
pip install -r ../requirements.txt
cd generate-qr-code-labels-for-assets
python make_data.py
python task.py
python export_visuals.py
```

Runs with Python 3.12 and pandas, openpyxl, fpdf2, pillow and pypdf (pip install pandas openpyxl fpdf2 pillow pypdf). The demo includes its own small QR encoder in qr.py.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.DataFrame.drop_duplicates](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)
- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)
- [pypdf documentation](https://pypdf.readthedocs.io/en/stable/)
- [Pillow documentation](https://pillow.readthedocs.io/en/stable/)
- [QR Code standards and specifications (Denso Wave)](https://www.qrcode.com/en/about/standards.html)
- [segno: maintained QR Code library for Python](https://segno.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
