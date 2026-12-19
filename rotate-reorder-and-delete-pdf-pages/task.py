"""Fixes every scan in scans/: rotate upright, drop blanks, reorder."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pagelib import describe


def plan(reader):
    """Return (keep, blanks): keep = [(sort key, index, angle)]."""
    keep, blanks, last = [], [], 0
    for i, page in enumerate(reader.pages):
        info = describe(page)
        if info["kind"] == "blank":
            blanks.append(i)
            continue
        if info["num"] is not None:
            last = info["num"]
        key = last if info["num"] else last + 0.5
        keep.append((key, i, -info["rot"] % 360))
    keep.sort()
    return keep, blanks


def fix(src, dst):
    reader = PdfReader(src)
    keep, blanks = plan(reader)
    writer = PdfWriter()
    for _, i, angle in keep:
        page = writer.add_page(reader.pages[i])
        if angle:
            page.rotate(angle)
    with open(dst, "wb") as f:
        writer.write(f)
    order = sorted(i for _, i, _ in keep)
    moved = sum(a != i for a, (_, i, _) in zip(order, keep))
    turned = sum(angle != 0 for _, _, angle in keep)
    return len(reader.pages), len(keep), len(blanks), turned, moved


def check(path):
    """Reopen the result: all pages upright and numbers in order?"""
    infos = [describe(p) for p in PdfReader(path).pages]
    upright = all(i["rot"] == 0 for i in infos)
    nums = [i["num"] for i in infos if i["num"]]
    return upright, nums == sorted(nums), len(nums)


if __name__ == "__main__":
    out = Path("fixed")
    out.mkdir(exist_ok=True)
    totals = [0, 0, 0, 0, 0]
    for src in sorted(Path("scans").glob("*.pdf")):
        stats = fix(src, out / src.name)
        totals = [a + b for a, b in zip(totals, stats)]
        before, after, blank, turned, moved = stats
        print(f"{src.name}: {before} -> {after} pages | "
              f"deleted {blank}, rotated {turned}, moved {moved}")
    print(f"Total: {totals[0]} -> {totals[1]} pages, "
          f"{totals[2]} deleted, {totals[3]} rotated, {totals[4]} moved")
    print("Check on the fixed files:")
    for dst in sorted(out.glob("*.pdf")):
        upright, ordered, n = check(dst)
        print(f"  {dst.name}: upright={upright}, "
              f"numbers 1..{n} in order={ordered}")
