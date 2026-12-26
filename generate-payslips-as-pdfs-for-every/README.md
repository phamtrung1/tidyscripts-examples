# Generate Payslips with Python: PDF Payslips for Every Employee from One Spreadsheet

▶ **Video:** https://www.youtube.com/watch?v=b4hgUhJD0Rs (published 2026-12-31)

Generate payslips with Python: one payroll spreadsheet in, one password-protected PDF payslip per employee out. In this video we read the approved payroll figures with pandas, check every row for blank cells and negative net pay before any PDF is created, lay out each payslip with fpdf2, lock it with pypdf, and then open the whole batch again to prove the totals match the register. We also look at two quiet mistakes (a blank cell treated as zero, and two employees with the same name) and the honest limits of the approach. The script does not calculate tax: it lays out figures from your payroll system. The data is synthetic (generated with a fixed seed), and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd generate-payslips-as-pdfs-for-every
python make_data.py
python gotchas.py
python task.py
python verify.py
```

Runs with Python 3.12, pandas, openpyxl, fpdf2 and pypdf (pip install pandas openpyxl fpdf2 pypdf). For AES-256 instead of RC4, also install cryptography.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)
- [fpdf2: Tables](https://py-pdf.github.io/fpdf2/Tables.html)
- [fpdf2: Unicode and fonts](https://py-pdf.github.io/fpdf2/Unicode.html)
- [pypdf: Encryption and decryption of PDFs](https://pypdf.readthedocs.io/en/stable/user/encryption-decryption.html)
- [pypdf: Extract text from a PDF](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.DataFrame.sum (skipna)](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sum.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
