"""Make the printable QR cards.  Usage: python make_qr.py https://your-site-address
Needs: pip install "qrcode[pil]" """
import sys, pathlib, qrcode
from PIL import Image, ImageDraw, ImageFont

URL = sys.argv[1] if len(sys.argv) > 1 else "https://cosmoknot-billy.github.io/spin-your-pasta/"
HERE = pathlib.Path(__file__).parent
INK, RED, GREEN, GOLD, CREAM, WHITE = "#2b1d16", "#cd212a", "#00763a", "#ffffff", "#f4f5f0", "#ffffff"

def font(size, weight="Bold"):
    f = ImageFont.truetype(str(HERE / "fonts/Playfair.ttf"), size)
    f.set_variation_by_name(weight)
    return f

def qr_image(px):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=4, box_size=20)
    q.add_data(URL); q.make(fit=True)
    img = q.make_image(fill_color=INK, back_color=WHITE).convert("RGB").resize((px, px), Image.NEAREST)
    # small wheel emblem in the middle (error correction H covers it)
    s = px // 5; big = s * 4
    e = Image.new("RGBA", (big, big)); d = ImageDraw.Draw(e)
    d.ellipse([0, 0, big-1, big-1], fill=WHITE)
    box = [big*.08, big*.08, big*.92, big*.92]
    for i, c in enumerate([RED, GOLD, GREEN, RED, GOLD, GREEN]):
        d.pieslice(box, i*60-90, i*60-30, fill=c)
    d.ellipse(box, outline=INK, width=big//28)
    d.ellipse([big*.39, big*.39, big*.61, big*.61], fill=WHITE, outline=INK, width=big//36)
    e = e.resize((s, s), Image.LANCZOS)
    img.paste(e, ((px-s)//2, (px-s)//2), e)
    return img

def card():  # 4 x 6 inches at 300 dpi
    W, H = 1200, 1800
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W-41, H-41], outline=GREEN, width=14)
    d.rectangle([66, 66, W-67, H-67], outline=RED, width=8)
    def line(y, text, size, color, weight="Bold"):
        d.text((W/2, y), text, font=font(size, weight), fill=color, anchor="mm")
    line(230, "Can't Decide?", 124, RED, "Black")
    line(380, "Spin Your Pasta", 90, INK)
    d.rounded_rectangle([168, 486, W-168, 1350], 40, fill=WHITE, outline=INK, width=4)
    im.paste(qr_image(820), ((W-820)//2, 508))
    line(1460, "Scan with your phone camera", 54, INK)
    line(1560, "and let the wheel pick your pasta & sauce", 42, INK, "Regular")
    line(1672, "Gluten-free wheel included", 46, GREEN)
    return im

if __name__ == "__main__":
    out = HERE / "qr"; out.mkdir(exist_ok=True)
    c = card()
    c.save(out / "table-card-4x6.png", dpi=(300, 300))
    c.save(out / "table-card-4x6.pdf", resolution=300)
    qr_image(1200).save(out / "qr-only-for-menu.png", dpi=(600, 600))
    print("QR points to", URL)
