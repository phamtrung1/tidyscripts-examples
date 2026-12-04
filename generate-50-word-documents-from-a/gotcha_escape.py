"""Why values must be XML-escaped before they go into a .docx."""
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

value = "R&D"
for label, text in [("pasted as-is", value), ("escaped", escape(value))]:
    xml = f"<t>{text}</t>"
    try:
        back = ET.fromstring(xml).text
        print(f"{label:>12}: {xml:<16} -> valid, reads back {back!r}")
    except ET.ParseError as err:
        print(f"{label:>12}: {xml:<16} -> BROKEN: {err}")
