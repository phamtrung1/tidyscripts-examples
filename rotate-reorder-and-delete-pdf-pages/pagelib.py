"""Helpers that read what is on one scanned page."""
import re

NUMBER = re.compile(r"Page (\d+) of \d+")
DARK_LIMIT = 0.002  # fewer dark pixels than this = blank sheet


def dark_share(page):
    """Share of dark pixels in the page's scan image (0.0 if no image)."""
    if not page.images:
        return 0.0
    gray = page.images[0].image.convert("L")
    pixels = list(gray.getdata())
    return sum(p < 128 for p in pixels) / len(pixels)


def describe(page):
    """Rotation flag, kind (text/image/blank) and printed page number."""
    text = page.extract_text().strip()
    found = NUMBER.search(text)
    if text:
        kind = "text"
    elif dark_share(page) < DARK_LIMIT:
        kind = "blank"
    else:
        kind = "image"
    return {"rot": page.rotation % 360, "kind": kind,
            "num": int(found.group(1)) if found else None}
