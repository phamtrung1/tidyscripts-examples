# Generate a Weekly PDF Report with Charts in Python (pandas + fpdf2)

▶ **Video:** https://www.youtube.com/watch?v=SFWBd-D5TQI (published 2027-01-06)

If you send the same status report every Monday, the numbers change but the work does not. In this video we write a short Python script that reads an Excel export, picks the last complete week, calculates four headline numbers with week-over-week change, draws two charts, and lays everything out on a one-page PDF with fpdf2. Then we open the PDF again with pypdf to check what is inside it, and look at the real limits of the built-in PDF fonts. The data is synthetic (generated with a fixed seed), and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd generate-a-weekly-pdf-report-with
python make_data.py
python report.py
python check_pdf.py
python font_gotcha.py
python export_visuals.py
```

Runs with Python 3.12, pandas, openpyxl, fpdf2, Pillow and pypdf (pip install pandas openpyxl fpdf2 pillow pypdf). No plotting library needed.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)
- [fpdf2: Tables](https://py-pdf.github.io/fpdf2/Tables.html)
- [fpdf2: Unicode and fonts](https://py-pdf.github.io/fpdf2/Unicode.html)
- [Pillow ImageDraw module](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html)
- [pandas Series.dt.to_period](https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.to_period.html)
- [pandas.DataFrame.pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot_table.html)
- [pypdf: extracting text](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
