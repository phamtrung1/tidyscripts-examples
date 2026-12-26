"""Compress large PDFs so they fit under an email attachment budget."""
from pathlib import Path

from pypdf import PdfWriter

LIMIT_MB = 10     # attachment budget we aim for
MAX_SIDE = 1600   # longest image side in pixels after resizing
QUALITY = 60      # JPEG quality (1 = smallest, 95 = best)


def size_mb(path):
    return path.stat().st_size / 1_000_000


def show(mb):
    return f"{mb:6.2f} MB" if mb >= 0.1 else f"{mb * 1000:6.1f} KB"


def compress(src, dst, max_side=MAX_SIDE, quality=QUALITY):
    writer = PdfWriter(clone_from=src)
    for page in writer.pages:
        for img in page.images:
            pic = img.image
            if pic.mode not in ("RGB", "L"):
                pic = pic.convert("RGB")
            pic.thumbnail((max_side, max_side))
            img.replace(pic, quality=quality)
        page.compress_content_streams()
    writer.compress_identical_objects(remove_duplicates=True,
                                      remove_unreferenced=True)
    writer.write(dst)


def main():
    out = Path("compressed")
    out.mkdir(exist_ok=True)
    print(f"{'file':<22}{'before':>9}{'after':>11}{'saved':>7}"
          f"  under {LIMIT_MB} MB?")
    total_in = total_out = 0
    for src in sorted(Path("scans").glob("*.pdf")):
        dst = out / src.name
        compress(src, dst)
        if size_mb(dst) >= size_mb(src):  # no gain: keep the original
            dst.write_bytes(src.read_bytes())
        before, after = size_mb(src), size_mb(dst)
        total_in, total_out = total_in + before, total_out + after
        fits = "yes" if after <= LIMIT_MB else "NO"
        was = "" if before <= LIMIT_MB else " (was NO)"
        print(f"{src.name:<22}{show(before)} {show(after)}"
              f"{1 - after / before:>7.0%}  {fits}{was}")
    print(f"Total: {total_in:.1f} MB -> {total_out:.1f} MB, "
          f"one email: {'yes' if total_out <= LIMIT_MB else 'no'}")


if __name__ == "__main__":
    main()
