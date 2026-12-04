"""Find and replace inside .docx files using only the standard library."""
import html
import re
import zipfile
from collections import Counter

PARTS = re.compile(r"word/(document|header\d*|footer\d*|footnotes)\.xml$")
PARA = re.compile(r"<w:p[ >].*?</w:p>", re.S)
TEXT = re.compile(r"(<w:t(?: [^>]*)?>)(.*?)(</w:t>)", re.S)


def replace_in_runs(texts, old, new):
    """Replace old with new even when old is split across several runs."""
    full = "".join(texts)
    owner = [i for i, t in enumerate(texts) for _ in t]
    out = [[] for _ in texts]
    pos = count = 0
    while (hit := full.find(old, pos)) >= 0:
        for k in range(pos, hit):
            out[owner[k]].append(full[k])
        out[owner[hit]].append(new)  # new text goes into the first run
        pos = hit + len(old)
        count += 1
    for k in range(pos, len(full)):
        out[owner[k]].append(full[k])
    return ["".join(o) for o in out], count


def fix_paragraph(match, rules, counts):
    para = match.group(0)
    texts = [html.unescape(t) for _, t, _ in TEXT.findall(para)]
    total = 0
    for old, new in rules:
        texts, n = replace_in_runs(texts, old, new)
        counts[old] += n
        total += n
    if total == 0:
        return para  # untouched paragraphs stay byte-for-byte identical
    it = iter(texts)

    def put(m):
        tag = m.group(1)
        if "xml:space" not in tag:
            tag = tag[:-1] + ' xml:space="preserve">'
        return tag + html.escape(next(it), quote=False) + m.group(3)

    return TEXT.sub(put, para)


def update_docx(src, dst, rules):
    """Copy src to dst with the rules applied; return replacements per rule."""
    counts = Counter()
    with zipfile.ZipFile(src) as zin:
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if PARTS.match(item.filename):
                    xml = PARA.sub(
                        lambda m: fix_paragraph(m, rules, counts),
                        data.decode("utf-8"))
                    data = xml.encode("utf-8")
                zout.writestr(item, data)
    return counts


def visible_text(path):
    """Text a reader sees: runs joined per paragraph, XML entities decoded."""
    lines = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if PARTS.match(name):
                xml = z.read(name).decode("utf-8")
                for para in PARA.findall(xml):
                    runs = "".join(t for _, t, _ in TEXT.findall(para))
                    lines.append(html.unescape(runs))
    return "\n".join(lines)
