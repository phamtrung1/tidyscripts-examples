# Password-Protect and Encrypt PDFs in Bulk with Python (pypdf, AES-256)

▶ **Video:** https://www.youtube.com/watch?v=Q_pErc9L70c (published 2026-12-25)

Emailing payslips as plain PDFs puts salaries in anyone's inbox. In this video we write a short Python script with pypdf that encrypts a whole folder of PDFs with AES-256, gives every employee a different random password, saves a mail list that contains no secrets, and then proves the files are really locked. We also show a common trap: an owner password without a user password does not stop anyone from opening the file. The payslips are synthetic (generated with a fixed seed) and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd password-protect-and-encrypt-pdfs-in
python make_data.py
python task.py
python verify.py
python gotcha.py
```

Python 3 with pypdf, the cryptography package (pip install "pypdf[crypto]"), pandas and openpyxl. The synthetic payslips are made with fpdf2.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: Encrypting and decrypting PDFs](https://pypdf.readthedocs.io/en/stable/user/encryption-decryption.html)
- [pypdf: PdfWriter.encrypt](https://pypdf.readthedocs.io/en/stable/modules/PdfWriter.html)
- [Python secrets module](https://docs.python.org/3/library/secrets.html)
- [pandas.read_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
