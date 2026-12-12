# Automate Excel Formatting with Python (openpyxl): Number Formats, Widths, Conditional Colours

▶ **Video:** https://www.youtube.com/watch?v=ihLAAM-tgts (published 2026-12-21)

Raw exports look terrible: long decimals, growth shown as 0.258 instead of +25.8%, columns too narrow, no header styling. Reformatting the same report every week is a waste of time. In this video we write one openpyxl script that styles the header, applies currency and percentage formats, sizes the columns, adds conditional formatting that highlights negative growth and shades revenue, freezes the header and turns on filters. Then we read the file back to prove what was stored, including the important difference between a displayed value and a stored value. The sales data is synthetic; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd excel-formatting
python make_export.py
python peek.py
python round_vs_format.py
python format_report.py
python inspect_formats.py
```

Requires openpyxl and pandas (pip install openpyxl pandas). Conditional formatting rules are evaluated by Excel or Google Sheets when the file is opened.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [openpyxl: Working with styles](https://openpyxl.readthedocs.io/en/stable/styles.html)
- [openpyxl: Conditional formatting](https://openpyxl.readthedocs.io/en/stable/formatting.html)
- [Microsoft Support: Number format codes](https://support.microsoft.com/en-us/office/number-format-codes-5026bbd6-04bc-48cd-bf33-80f18b4eae68)
- [openpyxl: worksheet freeze_panes and auto_filter](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.worksheet.worksheet.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
