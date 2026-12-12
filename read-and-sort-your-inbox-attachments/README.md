# Download Email Attachments with Python: Sort Invoices from Your Inbox Automatically (IMAP)

▶ **Video:** https://www.youtube.com/watch?v=oWKAiGDAuS0 (published 2027-01-22)

If vendor invoices arrive by email, someone has to open every message, download the PDF and file it in the right place. In this video we write a standard-library Python script that logs in over IMAP, opens the inbox read-only, finds the real attachments (not the logos), cleans unsafe file names, blocks unexpected file types, skips exact duplicates and files everything into vendor and month folders with a CSV log. A state file makes it safe to run every day. The demo runs against a tiny local IMAP server with synthetic emails (fixed seed, invented vendors), so every number on screen is reproducible and no real mailbox is touched. We also cover the real limitations: app passwords and OAuth, spoofed senders, and what hash-based duplicate detection cannot catch.

## Run it

```bash
pip install -r ../requirements.txt
cd read-and-sort-your-inbox-attachments
python make_inbox.py
python peek.py
python name_gotcha.py
python fetch_attachments.py
python summary.py
python fetch_attachments.py
```

The main script uses only the standard library (imaplib, email, hashlib, csv). The sample-data generator needs fpdf2, openpyxl and Pillow (pip install fpdf2 openpyxl pillow). Python 3.10+.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [imaplib — IMAP4 protocol client](https://docs.python.org/3/library/imaplib.html)
- [email.message.EmailMessage (walk, get_filename, iter_attachments)](https://docs.python.org/3/library/email.message.html)
- [email.policy (policy.default)](https://docs.python.org/3/library/email.policy.html)
- [RFC 3501 — IMAP4rev1 (EXAMINE, UID SEARCH SINCE, BODY.PEEK)](https://www.rfc-editor.org/rfc/rfc3501)
- [RFC 2183 — The Content-Disposition header](https://www.rfc-editor.org/rfc/rfc2183)
- [RFC 2231 — Encoded MIME parameter values (non-ASCII file names)](https://www.rfc-editor.org/rfc/rfc2231)
- [Google: Sign in with app passwords](https://support.google.com/accounts/answer/185833)
- [Microsoft: Authenticate an IMAP, POP or SMTP connection using OAuth](https://learn.microsoft.com/en-us/exchange/client-developer/legacy-protocols/how-to-authenticate-an-imap-pop-smtp-application-by-using-oauth)
- [hashlib — secure hashes](https://docs.python.org/3/library/hashlib.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
