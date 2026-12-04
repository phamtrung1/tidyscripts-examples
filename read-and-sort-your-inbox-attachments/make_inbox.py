"""Creates a synthetic mailbox of .eml files for the attachment demo.

Fixed seed, invented vendors on reserved .example domains, no real data.
"""
import io
import random
import shutil
from collections import Counter
from datetime import datetime, timedelta, timezone
from email import policy
from email.message import EmailMessage
from email.utils import format_datetime
from pathlib import Path

from fpdf import FPDF
from openpyxl import Workbook
from PIL import Image

random.seed(20)
TZ = timezone(timedelta(hours=-5))
NW = "Northwind Office Supply <billing@northwind-supply.example>"
BP = "Bluepeak Telecom <invoices@bluepeak-telecom.example>"
CC = "Cedar & Co Cleaning <accounts@cedarclean.example>"
LL = "Larkspur Logistics <ar@larkspur-logistics.example>"
QP = "Quill Paper Co <hello@quillpaper.example>"
FAKE = "Northwind Billing <billing@n0rthwind-supply.example>"
DANA = "Dana Reyes <dana@demo.example>"
PDF, XLSX = ("application", "pdf"), (
    "application", "vnd.openxmlformats-officedocument.spreadsheetml.sheet")

for folder in ["mailbox", "Attachments"]:
    shutil.rmtree(folder, ignore_errors=True)
for name in ["state.json", "attachments_log.csv", "tree.json",
             "bars_vendor.json", "log_preview.csv"]:
    Path(name).unlink(missing_ok=True)
Path("mailbox").mkdir()


def invoice_pdf(vendor, number, when, amount):
    pdf = FPDF()
    pdf.set_creation_date(datetime(2025, 1, 1, tzinfo=timezone.utc))
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, vendor, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=12)
    for line in [f"Invoice {number}", f"Date: {when:%Y-%m-%d}",
                 f"Amount due: ${amount:,.2f}", "Synthetic demo document"]:
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def shipments_xlsx(when):
    wb = Workbook()
    ws = wb.active
    ws.append(["date", "shipment", "weight_kg", "cost"])
    for i in range(random.randint(8, 15)):
        day = when.replace(day=random.randint(1, 28)).date()
        ws.append([day, f"SH-{when:%m}{i:03d}", random.randint(5, 900),
                   round(random.uniform(40, 650), 2)])
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def logo_png():
    buf = io.BytesIO()
    Image.new("RGB", (120, 40), (30, 90, 160)).save(buf, "PNG")
    return buf.getvalue()


emails = []


def add(sender, subject, when, files=(), logo=False):
    emails.append((when, sender, subject, files, logo))


def day(month, lo, hi):
    return datetime(2025, month, random.randint(lo, hi),
                    random.randint(8, 17), random.randint(0, 59), tzinfo=TZ)


t = day(8, 28, 28)
add(NW, "Invoice NW-1039 for August", t, [(
    "NW-Invoice-1039.pdf",
    invoice_pdf("Northwind Office Supply", "NW-1039", t, 412.5), PDF)],
    logo=True)
for month, mname in [(9, "September"), (10, "October"), (11, "November")]:
    t = day(month, 2, 6)
    num = f"NW-{1031 + month}"
    add(NW, f"Invoice {num} for {mname}", t, [(
        f"NW-Invoice-{num[3:]}.pdf",
        invoice_pdf("Northwind Office Supply", num, t,
                    random.uniform(150, 900)), PDF)], logo=True)
    t = day(month, 10, 14)
    bp = invoice_pdf("Bluepeak Telecom", f"BT-2025-{month}", t,
                     random.uniform(300, 420))
    add(BP, f"Your Bluepeak bill for {mname}", t,
        [(f"BT-Invoice-2025-{month:02d}.pdf", bp, PDF)])
    if month == 10:
        add(BP, "Reminder: your October bill", t + timedelta(days=7),
            [(f"BT-Invoice-2025-{month:02d}.pdf", bp, PDF)])
    t = day(month, 1, 4)
    name = "Facture_Octobre_Ménage.pdf" if month == 10 else "invoice.pdf"
    add(CC, f"Cleaning invoice - {mname}", t, [(name, invoice_pdf(
        "Cedar & Co Cleaning", f"CC-{month}", t, 640.0), PDF)])
    if month == 11:
        add(CC, "CORRECTED cleaning invoice - November",
            t + timedelta(hours=2), [("invoice.pdf", invoice_pdf(
                "Cedar & Co Cleaning", f"CC-{month}b", t, 604.0), PDF)])
    t = day(month, 20, 25)
    add(LL, f"Larkspur statement {mname}", t, [
        (f"Invoice LL-2025/{month:02d}.pdf", invoice_pdf(
            "Larkspur Logistics", f"LL-2025/{month:02d}", t,
            random.uniform(900, 2400)), PDF),
        (f"Shipments_2025-{month:02d}.xlsx", shipments_xlsx(t), XLSX)])
t = day(11, 17, 19)
add(QP, "Welcome! Your first Quill Paper invoice", t, [(
    "Quill_Paper_Invoice_0001.pdf",
    invoice_pdf("Quill Paper Co", "QP-0001", t, 88.0), PDF)])
add(FAKE, "URGENT: payment overdue, see invoice", day(11, 24, 26),
    [("Invoice_Nov.pdf.exe", b"placeholder, not a real program",
      ("application", "octet-stream"))])
add(DANA, "Team lunch on Friday?", day(9, 15, 18))
add(DANA, "Office closed next Monday", day(10, 8, 9))
add(DANA, "Notes from the budget meeting", day(11, 12, 14))

kinds, logos = Counter(), 0
for uid, (when, sender, subject, files, logo) in enumerate(
        sorted(emails), 1):
    msg = EmailMessage()
    msg["From"], msg["To"] = sender, "Accounts Payable <ap@demo.example>"
    msg["Subject"], msg["Date"] = subject, format_datetime(when)
    msg["Message-ID"] = f"<demo-{uid:03d}@{sender.split('@')[1][:-1]}>"
    text = f"Hello,\n\n{subject}.\n\nThanks"
    msg.set_content(text)
    if logo:
        msg.add_alternative(f"<p>{subject}.</p><img src='cid:logo'>",
                            subtype="html")
        msg.get_payload()[1].add_related(
            logo_png(), "image", "png", cid="<logo>", disposition="inline")
        logos += 1
    for name, data, (main, sub) in files:
        msg.add_attachment(data, maintype=main, subtype=sub, filename=name)
        kinds[name.rsplit(".", 1)[1]] += 1
    Path(f"mailbox/{uid:03d}.eml").write_bytes(
        msg.as_bytes(policy=policy.SMTP))

dates = sorted(e[0] for e in emails)
print(f"Wrote {len(emails)} emails to mailbox/ "
      f"({dates[0]:%Y-%m-%d} to {dates[-1]:%Y-%m-%d})")
print(f"Attachments: {sum(kinds.values())} files ("
      + ", ".join(f"{k} {n}" for k, n in kinds.most_common()) + ")")
print(f"Inline logos: {logos} | emails without attachments: "
      f"{sum(1 for e in emails if not e[3])}")
