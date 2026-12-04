"""Download email attachments over IMAP and sort them by vendor and month.

Real mailbox: set IMAP_HOST, IMAP_USER and IMAP_PASSWORD (an app
password). Without IMAP_HOST it talks to the local demo server.
"""
import csv
import email
import hashlib
import imaplib
import json
import os
import re
import sys
from collections import Counter
from email import policy
from email.utils import parseaddr
from pathlib import Path

SINCE = "01-Sep-2025"                # IMAP date format: DD-Mon-YYYY
OUT = Path("Attachments")
STATE = Path("state.json")           # messages and files already handled
LOG = Path("attachments_log.csv")
ALLOWED = {".pdf", ".xlsx", ".csv"}
VENDORS = {
    "northwind-supply.example": "Northwind",
    "bluepeak-telecom.example": "Bluepeak",
    "cedarclean.example": "CedarClean",
    "larkspur-logistics.example": "Larkspur",
}


def connect():
    if "IMAP_HOST" in os.environ:
        imap = imaplib.IMAP4_SSL(os.environ["IMAP_HOST"])   # port 993
    else:
        import fake_imap                  # demo only: local test server
        print("Demo mode: local test server on 127.0.0.1")
        imap = imaplib.IMAP4("127.0.0.1", fake_imap.start())
        os.environ.setdefault("IMAP_USER", fake_imap.USER)
        os.environ.setdefault("IMAP_PASSWORD", fake_imap.PASSWORD)
    try:
        imap.login(os.environ["IMAP_USER"], os.environ["IMAP_PASSWORD"])
    except imaplib.IMAP4.error as err:
        reason = err.args[0]                 # the server's own words
        if isinstance(reason, bytes):
            reason = reason.decode(errors="replace")
        sys.exit(f"Login failed: {reason}")
    return imap


def safe_name(name):
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", name).strip(" .")
    return name[:120] or "attachment"


def free_path(path):
    candidate, n = path, 1
    while candidate.exists():
        candidate = path.with_stem(f"{path.stem}-{n}")
        n += 1
    return candidate


def handle(msg, state, counts, log):
    sent = msg["Date"].datetime
    domain = parseaddr(msg["From"])[1].rpartition("@")[2].lower()
    vendor = VENDORS.get(domain, "_Unsorted")
    for part in msg.walk():
        kind = part.get_content_disposition()
        if kind == "inline":
            counts["inline parts skipped"] += 1
        if kind != "attachment":
            continue
        name = safe_name(part.get_filename() or "attachment")
        body = part.get_payload(decode=True)
        digest = hashlib.sha256(body).hexdigest()
        saved_as = ""
        if Path(name).suffix.lower() not in ALLOWED:
            status = "blocked"
        elif digest in state["hashes"]:
            status = "duplicate"
        else:
            folder = OUT / vendor / f"{sent:%Y-%m}"
            folder.mkdir(parents=True, exist_ok=True)
            wanted = folder / f"{sent:%Y-%m-%d}_{name}"
            path = free_path(wanted)
            path.write_bytes(body)
            state["hashes"].append(digest)
            status, saved_as = "saved", path.as_posix()
            counts[vendor] += 1
            if path != wanted:
                print(f"  kept both  {vendor:<11}{path.name}")
        counts[status] += 1
        if status != "saved":
            print(f"  {status:<10} {vendor:<11}{sent:%Y-%m-%d} {name}")
        log.writerow([f"{sent:%Y-%m-%d}", vendor, name, status, saved_as])


def main():
    state = {"done": [], "hashes": []}
    if STATE.exists():
        state = json.loads(STATE.read_text())
    counts = Counter()
    imap = connect()
    imap.select("INBOX", readonly=True)      # never changes read flags
    _, data = imap.uid("SEARCH", "SINCE", SINCE)
    uids = data[0].split()
    print(f"Connected. {len(uids)} messages since {SINCE}")
    new_log = not LOG.exists()
    with LOG.open("a", newline="", encoding="utf-8") as f:
        log = csv.writer(f)
        if new_log:
            log.writerow(["date", "vendor", "attachment", "status",
                          "saved_as"])
        for uid in uids:
            _, data = imap.uid("FETCH", uid, "(BODY.PEEK[])")
            msg = email.message_from_bytes(data[0][1],
                                           policy=policy.default)
            msg_id = msg["Message-ID"] or f"uid-{uid.decode()}"
            if msg_id in state["done"]:
                counts["already processed"] += 1
                continue
            handle(msg, state, counts, log)
            state["done"].append(msg_id)
    imap.logout()
    STATE.write_text(json.dumps(state, indent=1))
    print(f"Saved {counts['saved']} files:")
    for vendor in sorted(set(VENDORS.values()) | {"_Unsorted"}):
        if counts[vendor]:
            print(f"  {vendor:<12}{counts[vendor]:>3}")
    print(f"Not saved: {counts['duplicate']} duplicate, "
          f"{counts['blocked']} blocked | inline parts skipped: "
          f"{counts['inline parts skipped']}")
    print(f"Already processed earlier: {counts['already processed']}")


if __name__ == "__main__":
    main()
