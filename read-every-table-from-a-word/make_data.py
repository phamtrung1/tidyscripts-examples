"""Builds a synthetic Word report (report.docx) with several tables."""
import random
import zipfile
from xml.sax.saxutils import escape

random.seed(79)

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def para(text, style=None):
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    return f"<w:p>{ppr}<w:r><w:t>{escape(text)}</w:t></w:r></w:p>"


def cell(text, span=1):
    pr = f'<w:tcPr><w:gridSpan w:val="{span}"/></w:tcPr>' if span > 1 else ""
    return f"<w:tc>{pr}{para(text)}</w:tc>"


def table(rows):
    body = "".join(
        "<w:tr>" + "".join(cell(*c) if isinstance(c, tuple) else cell(c)
                           for c in row) + "</w:tr>"
        for row in rows)
    return f"<w:tbl><w:tblPr/>{body}</w:tbl>"


def money(n):
    return f"${n:,}"


regions = ["North", "South", "East", "West"]
sales = [["Region", "Q1", "Q2", "Q3", "Q4"]]
for r in regions:
    sales.append([r] + [money(random.randint(40, 120) * 1000)
                        for _ in range(4)])

depts = ["Finance", "Sales", "Support", "Operations", "IT"]
staff = [["Department", "Headcount", "Open roles"]]
for d in depts:
    staff.append([d, str(random.randint(6, 40)), str(random.randint(0, 5))])

cats = ["Travel", "Software", "Training", "Facilities"]
spend = [[("Expenses by category (USD)", 3)], ["Category", "Budget", "Actual"]]
for c in cats:
    b = random.randint(10, 50) * 1000
    spend.append([c, money(b), money(int(b * random.uniform(0.8, 1.2)))])

projects = [["Project", "Owner", "Status"]]
for p, o in [("CRM migration", "Ana"), ("Invoice portal", "Ben"),
             ("Data warehouse", "Chen"), ("Intranet refresh", "Dara")]:
    projects.append([p, o, random.choice(["On track", "At risk", "Done"])])

tickets = [["Month", "Opened", "Closed", "SLA met"]]
for m in ["Oct", "Nov", "Dec"]:
    opened = random.randint(120, 200)
    closed = opened - random.randint(0, 15)
    tickets.append([m, str(opened), str(closed),
                    f"{random.randint(88, 99)}%"])

body = "".join([
    para("Annual Operations Report", "Title"),
    para("This report was assembled from several teams.", None),
    para("1. Sales by region", "Heading1"),
    para("Quarterly revenue per sales region."),
    table(sales),
    para("2. Headcount", "Heading1"),
    table(staff),
    para("3. Budget vs actual", "Heading1"),
    para("The first row of the next table is a merged title cell."),
    table(spend),
    para("4. Project status", "Heading1"),
    table(projects),
    para("5. Support tickets", "Heading1"),
    table(tickets),
])

document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document xmlns:w="{W}"><w:body>{body}</w:body></w:document>')
content_types = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/'
    'content-types"><Default Extension="rels" ContentType="application/'
    'vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/'
    'vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '</Types>')
rels = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/'
    'relationships"><Relationship Id="rId1" Type="http://schemas.'
    'openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
    'Target="word/document.xml"/></Relationships>')

with zipfile.ZipFile("report.docx", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", document)

print("Wrote report.docx (a .docx is a zip file of XML parts)")
print("Tables planted: 5, one with a merged title row")
