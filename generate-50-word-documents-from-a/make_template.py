"""Builds a practice Word template (.docx) with {{placeholders}}.

In real life you design this file in Word. We build it in code so the
video is reproducible. A .docx is a zip of XML files; three are enough.
"""
import zipfile
from pathlib import Path

DOC_TYPE = ("application/vnd.openxmlformats-officedocument."
            "wordprocessingml.document.main+xml")
REL_TYPE = "application/vnd.openxmlformats-package.relationships+xml"
OFFICE_DOC = ("http://schemas.openxmlformats.org/officeDocument/2006/"
              "relationships/officeDocument")
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'

CONTENT_TYPES = (
    HEAD
    + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/'
    'content-types">'
    f'<Default Extension="rels" ContentType="{REL_TYPE}"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    f'<Override PartName="/word/document.xml" ContentType="{DOC_TYPE}"/>'
    "</Types>")
RELS = (
    HEAD
    + '<Relationships xmlns="http://schemas.openxmlformats.org/package/'
    '2006/relationships">'
    f'<Relationship Id="rId1" Type="{OFFICE_DOC}" '
    'Target="word/document.xml"/></Relationships>')


def run(text, bold=False):
    props = "<w:rPr><w:b/></w:rPr>" if bold else ""
    return f'<w:r>{props}<w:t xml:space="preserve">{text}</w:t></w:r>'


def para(*runs):
    return "<w:p>" + "".join(runs) + "</w:p>"


PARAS = [
    para(run("Harbor Lane Ltd", bold=True)),
    para(run("{{letter_date}}")),
    para(run("Dear {{first_name}},")),
    para(run("We are pleased to offer you the position of "),
         run("{{job_title}}", bold=True),
         run(" in our {{department}} team, starting on {{start_"),
         run("date}}.")),  # split on purpose: Word does this after edits
    para(run("Your annual salary will be {{salary}}, and you will "
             "report to {{manager}}.")),
    para(run("Please sign and return a copy by {{reply_by}}.")),
    para(run("Kind regards,")),
    para(run("The People Team")),
]
DOCUMENT = (HEAD + f'<w:document xmlns:w="{W_NS}"><w:body>'
            + "".join(PARAS) + "</w:body></w:document>")

Path("templates").mkdir(exist_ok=True)
out = Path("templates/offer_letter.docx")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", CONTENT_TYPES)
    z.writestr("_rels/.rels", RELS)
    z.writestr("word/document.xml", DOCUMENT)

with zipfile.ZipFile(out) as z:
    print(f"Wrote {out} ({out.stat().st_size:,} bytes)")
    for name in z.namelist():
        print("  part:", name)
print(f"Paragraphs: {len(PARAS)}")
