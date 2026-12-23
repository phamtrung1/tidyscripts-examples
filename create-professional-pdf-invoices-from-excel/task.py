"""Turn invoices.xlsx into one PDF per invoice with fpdf2."""
from pathlib import Path

import pandas as pd
from fpdf import FPDF

TAX = 0.08
SELLER = ["Northline Studio", "14 Market Street", "Leeds LS1 4AB"]


def money(x):
    return f"${x:,.2f}"


class Invoice(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")


def build(no, g):
    pdf = Invoice(format="A4")
    pdf.alias_nb_pages()
    pdf.set_title(f"Invoice {no}")
    pdf.add_page()
    pdf.image("logo.png", x=10, y=10, w=45)
    pdf.set_font("Helvetica", "B", 22)
    pdf.cell(0, 12, "INVOICE", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 6, f"No. {no}   Date: {g.date.iloc[0]:%d %b %Y}",
             align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(14)
    pdf.multi_cell(90, 5, "\n".join(SELLER), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, f"Bill to: {g.client.iloc[0]}", new_x="LMARGIN",
             new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 6, g.email.iloc[0], new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)

    widths, align = (90, 20, 35, 35), ("LEFT", "CENTER", "RIGHT", "RIGHT")
    with pdf.table(col_widths=widths, text_align=align) as table:
        head = table.row()
        for h in ("Description", "Qty", "Rate", "Amount"):
            head.cell(h)
        for r in g.itertuples():
            row = table.row()
            for v in (r.description, r.qty, money(r.rate), money(r.amount)):
                row.cell(str(v))

    subtotal = round(g.amount.sum(), 2)
    tax = round(subtotal * TAX, 2)
    total = round(subtotal + tax, 2)
    pdf.ln(4)
    for label, value, style in [("Subtotal", subtotal, ""),
                                (f"Tax ({TAX:.0%})", tax, ""),
                                ("TOTAL DUE", total, "B")]:
        pdf.set_font("Helvetica", style, 11)
        pdf.cell(145, 7, label, align="R")
        pdf.cell(35, 7, money(value), align="R", new_x="LMARGIN",
                 new_y="NEXT")
    pdf.output(f"invoices/{no}.pdf")
    return total, pdf.page_no()


df = pd.read_excel("invoices.xlsx")
df["amount"] = (df.qty * df.rate).round(2)
Path("invoices").mkdir(exist_ok=True)
for no, g in df.groupby("invoice_no"):
    total, pages = build(no, g)
    print(f"{no}  {g.client.iloc[0]:<20} {len(g):>2} lines  "
          f"{pages} page(s)  {money(total):>10}")
print(f"Created {df.invoice_no.nunique()} PDFs in invoices/")
