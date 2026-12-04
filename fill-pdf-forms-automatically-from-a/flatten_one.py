"""Locks one filled form: draws the values onto the page, drops the fields."""
from pathlib import Path

from pypdf import PdfReader, PdfWriter

src = sorted(Path("out").glob("*.pdf"))[0]
reader = PdfReader(src)
values = reader.get_form_text_fields()

writer = PdfWriter(clone_from=reader)
writer.update_page_form_field_values(writer.pages[0], values, flatten=True)
writer.remove_annotations(subtypes=["/Widget"])    # the editable boxes
del writer.root_object["/AcroForm"]                # the form definition
dst = Path("locked") / src.name
dst.parent.mkdir(exist_ok=True)
with open(dst, "wb") as f:
    writer.write(f)

locked = PdfReader(dst)
text = locked.pages[0].extract_text()
print(f"out/{src.name}: {len(reader.get_fields())} editable fields")
print(f"locked/{dst.name}: {len(locked.get_fields() or {})} editable fields")
print(f"Name still printed on the page: {values['employee_name'] in text}")
