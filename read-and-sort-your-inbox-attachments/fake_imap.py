"""A tiny read-only IMAP server on 127.0.0.1, for the demo only.

It speaks just enough IMAP4rev1 for imaplib: CAPABILITY, LOGIN,
SELECT/EXAMINE, UID SEARCH (ALL or SINCE), UID FETCH and LOGOUT.
It serves the .eml files in mailbox/. Never use it for real mail.
"""
import re
import socketserver
import threading
from datetime import datetime
from email import message_from_bytes, policy
from pathlib import Path

USER, PASSWORD = "ap@demo.example", "demo-password"
TOKEN = re.compile(r'"((?:[^"\\]|\\.)*)"|(\S+)')


def load_mailbox():
    msgs = {}
    for uid, p in enumerate(sorted(Path("mailbox").glob("*.eml")), 1):
        raw = p.read_bytes()
        msg = message_from_bytes(raw, policy=policy.default)
        msgs[uid] = (raw, msg["Date"].datetime.date())
    return msgs


class Handler(socketserver.StreamRequestHandler):
    def send(self, text):
        self.wfile.write(text.encode() + b"\r\n")

    def handle(self):
        msgs, authed = load_mailbox(), False
        self.send("* OK Tidy Scripts demo IMAP server ready")
        for line in self.rfile:
            words = [a.replace('\\"', '"') or b
                     for a, b in TOKEN.findall(line.decode().strip())]
            if len(words) < 2:
                continue
            tag, cmd, args = words[0], words[1].upper(), words[2:]
            if cmd == "CAPABILITY":
                self.send("* CAPABILITY IMAP4rev1")
            elif cmd == "LOGOUT":
                self.send("* BYE logging out")
                self.send(f"{tag} OK LOGOUT completed")
                return
            elif cmd == "LOGIN":
                authed = args == [USER, PASSWORD]
                if not authed:
                    self.send(f"{tag} NO [AUTHENTICATIONFAILED] "
                              "Invalid credentials")
                    continue
            elif not authed:
                self.send(f"{tag} NO log in first")
                continue
            elif cmd in ("SELECT", "EXAMINE"):
                self.send(f"* {len(msgs)} EXISTS")
                self.send("* FLAGS (\\Seen)")
            elif cmd == "UID" and args[0].upper() == "SEARCH":
                found = list(msgs)
                if len(args) == 3 and args[1].upper() == "SINCE":
                    day = datetime.strptime(args[2], "%d-%b-%Y").date()
                    found = [u for u in msgs if msgs[u][1] >= day]
                self.send("* SEARCH " + " ".join(map(str, found)))
            elif cmd == "UID" and args[0].upper() == "FETCH":
                for uid in map(int, args[1].split(",")):
                    raw = msgs[uid][0]
                    self.send(f"* {uid} FETCH (UID {uid} BODY[] "
                              f"{{{len(raw)}}}")
                    self.wfile.write(raw)
                    self.send(")")
            else:
                self.send(f"{tag} BAD unsupported in this demo")
                continue
            self.send(f"{tag} OK {cmd} completed")


def start():
    """Start the server in a background thread and return its port."""
    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]
