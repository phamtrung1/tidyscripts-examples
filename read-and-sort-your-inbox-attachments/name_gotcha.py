"""Two filename traps: encoded names and characters that mean folders."""
from email import message_from_bytes, policy
from pathlib import Path

from fetch_attachments import safe_name

for p in sorted(Path("mailbox").glob("*.eml")):
    raw = p.read_bytes()
    if b"filename*=" in raw:
        break
header = next(line for line in raw.decode().splitlines()
              if "filename*=" in line)
msg = message_from_bytes(raw, policy=policy.default)
part = next(msg.iter_attachments())
print("1) Non-ASCII filename in", p.name)
print("   raw header    :", header.strip())
print("   get_filename():", part.get_filename())
print()
print("2) Names that would break a path")
for name in ["Invoice LL-2025/09.pdf", "../../payroll.xlsx",
             'Q3 "final": v2?.pdf']:
    print(f"   {name!r:<26} -> {safe_name(name)!r}")
