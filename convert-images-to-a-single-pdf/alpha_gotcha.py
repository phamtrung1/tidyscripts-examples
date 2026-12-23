"""Why convert("RGB") is not enough for transparent screenshots."""
from PIL import Image

img = Image.open("receipts/receipt_11.png")
print(f"Mode: {img.mode}, size: {img.size[0]}x{img.size[1]}")


def black_share(rgb):
    gray = rgb.convert("L")
    dark = sum(gray.histogram()[:30])        # pixels darker than 30
    return dark / (gray.width * gray.height)


plain = img.convert("RGB")
flat = Image.new("RGB", img.size, "white")
flat.paste(img, mask=img.getchannel("A"))
print(f"convert('RGB') : {black_share(plain):.0%} of pixels black")
print(f"paste on white : {black_share(flat):.0%} of pixels black")
