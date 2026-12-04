"""Two small chart helpers drawn with Pillow (no plotting library needed)."""
from PIL import Image, ImageDraw, ImageFont

W, H, PAD, TOP = 1200, 560, 70, 90
BLUE, INK, MUTED, GRID = "#2a78d6", "#0b0b0b", "#52514e", "#e4e3df"


def _canvas(title):
    img = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(img)
    draw.text((PAD, 24), title, fill=INK, font=ImageFont.load_default(34))
    return img, draw


def _y(value, vmax):
    base = H - 70
    return base - (base - TOP) * value / vmax


def bar_chart(labels, values, title, path):
    img, draw = _canvas(title)
    font, vmax = ImageFont.load_default(24), max(values) * 1.15
    slot = (W - 2 * PAD) / len(values)
    for i, (label, value) in enumerate(zip(labels, values)):
        x0 = PAD + i * slot + slot * 0.2
        x1 = x0 + slot * 0.6
        draw.rounded_rectangle([x0, _y(value, vmax), x1, _y(0, vmax)],
                               radius=6, fill=BLUE, corners=(1, 1, 0, 0))
        mid = (x0 + x1) / 2
        draw.text((mid, _y(value, vmax) - 8), f"${value:,.0f}",
                  fill=INK, font=font, anchor="md")
        draw.text((mid, H - 58), label, fill=MUTED, font=font, anchor="ma")
    draw.line([PAD, _y(0, vmax), W - PAD, _y(0, vmax)], fill=MUTED, width=2)
    img.save(path)


def line_chart(labels, values, title, path):
    img, draw = _canvas(title)
    font, vmax = ImageFont.load_default(24), max(values) * 1.15
    step = (W - 2 * PAD) / (len(values) - 1)
    pts = [(PAD + i * step, _y(v, vmax)) for i, v in enumerate(values)]
    for frac in (0.25, 0.5, 0.75, 1.0):
        y = _y(vmax * frac, vmax)
        draw.line([PAD, y, W - PAD, y], fill=GRID, width=1)
    draw.line([PAD, _y(0, vmax), W - PAD, _y(0, vmax)], fill=MUTED, width=2)
    draw.line(pts, fill=BLUE, width=4)
    for (x, y), label in zip(pts, labels):
        draw.ellipse([x - 7, y - 7, x + 7, y + 7], fill=BLUE)
        draw.text((x, H - 58), label, fill=MUTED, font=font, anchor="ma")
    x, y = pts[-1]
    draw.text((x, y - 16), f"${values[-1]:,.0f}", fill=INK, font=font,
              anchor="rd")
    img.save(path)
