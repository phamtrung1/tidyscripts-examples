"""Match bank payments to open invoices: reference first, then fuzzy name."""
import re
from difflib import SequenceMatcher

NOISE = {"ltd", "limited", "inc", "incorporated", "llc", "co", "the", "and"}
REF = re.compile(r"(?<!\d)(20\d\d)\D{0,3}(\d{4})(?!\d)")


def clean_name(text):
    words = re.sub(r"[^a-z0-9 ]", " ", text.lower().replace("&", " and "))
    return " ".join(w for w in words.split() if w not in NOISE)


def similarity(a, b):
    return SequenceMatcher(None, clean_name(a), clean_name(b)).ratio()


def find_invoice_no(reference):
    m = REF.search(reference)
    return f"INV-{m.group(1)}-{m.group(2)}" if m else None


def best_customer(payer, customers, threshold):
    score, name = max((similarity(payer, c), c) for c in customers)
    return (name if score >= threshold else None), score


def match_payments(inv, pay, threshold=0.8):
    by_no = inv.set_index("invoice_no")
    customers = sorted(inv["customer"].unique())
    paid, out = set(), []
    for p in pay.itertuples():
        row = {"payment_id": p.payment_id, "payer": p.payer,
               "amount": p.amount, "invoice_no": "", "method": "none",
               "status": "unmatched", "note": "no reference, no close name"}
        no = find_invoice_no(p.reference)
        if no in by_no.index and no not in paid:
            paid.add(no)
            due = by_no.loc[no]
            row.update(invoice_no=no, method="reference", status="matched",
                       note="")
            if similarity(p.payer, due["customer"]) < 0.6:
                row.update(status="review", note="payer is not the customer")
            elif abs(p.amount - due["amount"]) > 0.005:
                diff = p.amount - due["amount"]
                row.update(status="review", note=f"amount off by {diff:,.2f}")
        else:
            cust, score = best_customer(p.payer, customers, threshold)
            if cust:
                left = inv[(inv["customer"] == cust)
                           & (~inv["invoice_no"].isin(paid))
                           & ((inv["amount"] - p.amount).abs() < 0.005)]
                row.update(method="name+amount", status="review",
                           note="name ok, no invoice with this amount")
                if len(left) == 1:
                    paid.add(left.iloc[0]["invoice_no"])
                    row.update(invoice_no=left.iloc[0]["invoice_no"],
                               status="matched", note="")
                elif len(left) > 1:
                    row["note"] = f"{len(left)} invoices share this amount"
        out.append(row)
    return out
