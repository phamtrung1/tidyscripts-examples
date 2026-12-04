"""Fill {{placeholders}} in a .docx using only the standard library."""
import re
import zipfile
from xml.sax.saxutils import escape, unescape

TAG = re.compile(r"\{\{\s*(\w+)\s*\}\}")
PARA = re.compile(r"<w:p[ >].*?</w:p>", re.S)
TEXT = re.compile(r"<w:t(?:\s[^>/]*)?>(.*?)</w:t>", re.S)
PARTS = re.compile(r"word/(document|header\d+|footer\d+)\.xml$")


def placeholders(xml):
    """Every {{name}} as a reader sees it, even if split across runs."""
    found = []
    for p in PARA.findall(xml):
        text = "".join(unescape(t) for t in TEXT.findall(p))
        found += TAG.findall(text)
    return found


def _open_tag(s):
    k = s.rfind("{{")
    return (k != -1 and "}}" not in s[k:]) or s.endswith("{")


def _fill_paragraph(p, values):
    texts = [unescape(t) for t in TEXT.findall(p)]
    if "{" not in "".join(texts):
        return p
    for i in range(len(texts)):          # glue split tags into one run
        j = i + 1
        while _open_tag(texts[i]) and j < len(texts):
            texts[i] += texts[j]
            texts[j] = ""
            j += 1
    texts = [TAG.sub(lambda m: values[m.group(1)], t) for t in texts]
    new = iter(texts)
    return TEXT.sub(lambda m: '<w:t xml:space="preserve">'
                    + escape(next(new)) + "</w:t>", p)


def fill_xml(xml, values):
    return PARA.sub(lambda m: _fill_paragraph(m.group(0), values), xml)


def template_tags(path):
    tags = set()
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if PARTS.match(name):
                tags.update(placeholders(z.read(name).decode("utf-8")))
    return tags


def fill_docx(template, out, values):
    """Copy every part of the template, filling body, headers, footers."""
    with zipfile.ZipFile(template) as src, \
            zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if PARTS.match(item.filename):
                xml = fill_xml(data.decode("utf-8"), values)
                data = xml.encode("utf-8")
            dst.writestr(item, data)
