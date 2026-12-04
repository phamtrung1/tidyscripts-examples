"""Copies the template with one typo in a placeholder, to test the guard."""
import zipfile

SRC, DST = "templates/offer_letter.docx", "templates/typo_letter.docx"
with zipfile.ZipFile(SRC) as src, \
        zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as dst:
    for item in src.infolist():
        data = src.read(item.filename)
        if item.filename == "word/document.xml":
            data = data.replace(b"{{manager}}", b"{{manger}}")
        dst.writestr(item, data)
print(f"Wrote {DST}: {{{{manager}}}} misspelled as {{{{manger}}}}")
