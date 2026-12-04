"""Creates 100 synthetic contract .docx files (stdlib only, fixed seed)."""
import random
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
DOC = "application/vnd.openxmlformats-officedocument.wordprocessingml"
XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
OLD_NAME = "Northwind Traders Ltd"
OLD_ADDR = "14 Harbour Road, Leeds LS1 4AB"
OLD_MAIL = "legal@northwind-traders.example"
CLIENTS = [
    "Fischer & Sons Ltd", "Brightwell Dental", "Oakhurst Logistics",
    "Marlow Design Studio", "Pennine Foods", "Calder Valley Print",
    "Hartley & Webb LLP", "Redfern Engineering", "Ashby Care Homes",
    "Tamsin Bakery", "Lowther Estates", "Kestrel Software",
]
KINDS = ["Service Agreement", "Supply Agreement", "Maintenance Contract"]

CONTENT_TYPES = (
    XML + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/'
    'content-types"><Default Extension="rels" ContentType="application/'
    'vnd.openxmlformats-package.relationships+xml"/><Default Extension='
    '"xml" ContentType="application/xml"/>'
    f'<Override PartName="/word/document.xml" ContentType="{DOC}.document'
    '.main+xml"/>'
    f'<Override PartName="/word/header1.xml" ContentType="{DOC}.header+xml"/>'
    f'<Override PartName="/word/footer1.xml" ContentType="{DOC}.footer+xml"/>'
    "</Types>")
RELS = (
    XML + '<Relationships xmlns="http://schemas.openxmlformats.org/package/'
    '2006/relationships"><Relationship Id="rId1" Type="http://schemas.'
    'openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
    'Target="word/document.xml"/></Relationships>')
DOC_RELS = (
    XML + '<Relationships xmlns="http://schemas.openxmlformats.org/package/'
    '2006/relationships">'
    f'<Relationship Id="rId1" Type="{R}/header" Target="header1.xml"/>'
    f'<Relationship Id="rId2" Type="{R}/footer" Target="footer1.xml"/>'
    "</Relationships>")


def run(text, bold=False):
    props = "<w:rPr><w:b/></w:rPr>" if bold else ""
    return (f'<w:r>{props}<w:t xml:space="preserve">{escape(text)}'
            "</w:t></w:r>")


def para(*runs):
    return "<w:p>" + "".join(runs) + "</w:p>"


def wrap(tag, body, extra=""):
    return (f'{XML}<w:{tag} xmlns:w="{W}" xmlns:r="{R}">{body}{extra}'
            f"</w:{tag}>")


def table(left, right):
    cells = "".join(f"<w:tc>{para(run(t))}</w:tc>" for t in (left, right))
    return ('<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/></w:tblPr>'
            '<w:tblGrid><w:gridCol w:w="4500"/><w:gridCol w:w="4500"/>'
            f"</w:tblGrid><w:tr>{cells}</w:tr></w:tbl>")


def contract(rng):
    client = rng.choice(CLIENTS)
    kind = rng.choice(KINDS)
    months = rng.choice([6, 12, 24, 36])
    if rng.random() < 0.4:  # name split over two runs, e.g. bold + normal
        parties = para(run("This agreement is made between "),
                       run("Northwind Traders", bold=True),
                       run(f" Ltd and {client}."))
    else:
        parties = para(run(f"This agreement is made between {OLD_NAME} "
                           f"and {client}."))
    office = OLD_ADDR if rng.random() < 0.7 else "9 Mill Lane, York YO1 7XX"
    notice = f"Notices go to {OLD_MAIL}." if rng.random() < 0.5 else ""
    signer = OLD_NAME.upper() if rng.random() < 0.1 else OLD_NAME
    body = (para(run(kind.upper(), bold=True)) + parties
            + para(run(f"Registered office: {office}"))
            + para(run(f"This {kind.lower()} runs for {months} months. "
                       f"{notice}"))
            + table(f"For {signer}", f"For {client}"))
    sect = (f'<w:sectPr><w:headerReference w:type="default" r:id="rId1"/>'
            f'<w:footerReference w:type="default" r:id="rId2"/></w:sectPr>')
    return {
        "[Content_Types].xml": CONTENT_TYPES,
        "_rels/.rels": RELS,
        "word/_rels/document.xml.rels": DOC_RELS,
        "word/document.xml": wrap("document", f"<w:body>{body}{sect}</w:body>"),
        "word/header1.xml": wrap(
            "hdr", para(run(f"{OLD_NAME} - Confidential"))),
        "word/footer1.xml": wrap(
            "ftr", para(run(f"Questions: {OLD_MAIL}"))),
    }


rng = random.Random(41)
out = Path("contracts")
out.mkdir(exist_ok=True)
size = 0
for n in range(1, 101):
    path = out / f"contract_{n:03d}.docx"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, xml in contract(rng).items():
            info = zipfile.ZipInfo(name, (2025, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, xml)
    size += path.stat().st_size
print(f"Wrote 100 contracts to {out}/ ({size / 1024:.0f} KB in total)")
