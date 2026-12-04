"""Prints the MIME structure of one email: what is an attachment?"""
from email import message_from_bytes, policy
from pathlib import Path

for p in sorted(Path("mailbox").glob("*.eml")):
    msg = message_from_bytes(p.read_bytes(), policy=policy.default)
    if msg["Subject"] == "Invoice NW-1040 for September":
        break
print("From:   ", msg["From"])
print("Subject:", msg["Subject"])
print()


def show(part, depth=0):
    kind = part.get_content_disposition() or "-"
    name = part.get_filename() or ""
    print(f"{'  ' * depth}{part.get_content_type():<{30 - 2 * depth}}"
          f"{kind:<12}{name}")
    if part.is_multipart():
        for sub in part.iter_parts():
            show(sub, depth + 1)


print(f"{'content type':<30}{'disposition':<12}filename")
show(msg)
