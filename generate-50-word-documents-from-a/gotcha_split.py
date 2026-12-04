"""Why a plain find-and-replace misses some placeholders."""
import re
import zipfile

from docx_fill import placeholders

with zipfile.ZipFile("templates/offer_letter.docx") as z:
    xml = z.read("word/document.xml").decode("utf-8")

naive = re.findall(r"\{\{(\w+)\}\}", xml)
real = placeholders(xml)
print(f"Placeholders a reader sees in Word: {len(real)}")
print(f"Found by searching the raw XML:     {len(naive)}")
for name in sorted(set(real) - set(naive)):
    print(f"  missed: {{{{{name}}}}}")
start = xml.index("{{start_")
print("What the XML really holds:")
print("  " + xml[start:start + 70])
