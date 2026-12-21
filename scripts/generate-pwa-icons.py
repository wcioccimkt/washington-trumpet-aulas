from PIL import Image, ImageDraw, ImageFont
import os

def font(size, bold=True):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def house(size, maskable=False):
    S = size * 4
    img = Image.new("RGB", (S, S), (7, 26, 28))
    d = ImageDraw.Draw(img)
    # subtle teal panel
    pad = int(S * (0.16 if maskable else 0.06))
    d.rounded_rectangle([pad, pad, S-pad, S-pad], radius=int(S*0.16), fill=(14, 58, 63))
    cx = S/2
    scale = 0.72 if maskable else 0.9
    w = S * 0.30 * scale
    roof_y = S * (0.5 - 0.24*scale)
    eave_y = S * (0.5 - 0.02*scale)
    base_y = S * (0.5 + 0.28*scale)
    lw = int(S * 0.055 * scale)
    gold = (242, 193, 78); white = (244, 241, 232)
    d.line([(cx-w, eave_y), (cx, roof_y), (cx+w, eave_y)], fill=gold, width=lw, joint="curve")
    hw = w * 0.72
    d.line([(cx-hw, eave_y + S*0.04*scale), (cx-hw, base_y), (cx+hw, base_y), (cx+hw, eave_y + S*0.04*scale)], fill=white, width=int(lw*0.85), joint="curve")
    # door
    dw, dh = S*0.075*scale, S*0.16*scale
    d.rounded_rectangle([cx-dw, base_y-dh, cx+dw, base_y], radius=int(S*0.02), fill=gold)
    return img.resize((size, size), Image.LANCZOS)

def trumpet(size, maskable=False):
    S = size * 4
    img = Image.new("RGB", (S, S), (11, 16, 32))
    d = ImageDraw.Draw(img)
    pad = int(S * (0.16 if maskable else 0.06))
    d.rounded_rectangle([pad, pad, S-pad, S-pad], radius=int(S*0.16), fill=(22, 31, 66))
    gold = (232, 182, 76); gold2 = (246, 212, 136)
    scale = 0.72 if maskable else 0.9
    cx, cy = S/2, S/2
    # bell (cone) pointing right, tube to left, valves
    bell_x = cx + S*0.30*scale
    bell_h = S*0.30*scale
    throat_x = cx + S*0.02*scale
    d.polygon([(throat_x, cy-S*0.035*scale), (bell_x, cy-bell_h/2), (bell_x, cy+bell_h/2), (throat_x, cy+S*0.035*scale)], fill=gold)
    d.ellipse([bell_x-S*0.035*scale, cy-bell_h/2, bell_x+S*0.035*scale, cy+bell_h/2], fill=gold2)
    tube_l = cx - S*0.32*scale
    lw = int(S*0.045*scale)
    d.line([(tube_l, cy), (throat_x, cy)], fill=gold, width=lw)
    d.line([(tube_l, cy+S*0.13*scale), (cx+S*0.08*scale, cy+S*0.13*scale)], fill=gold, width=int(lw*0.8))
    d.line([(tube_l, cy), (tube_l, cy+S*0.13*scale)], fill=gold, width=int(lw*0.8))
    # mouthpiece
    d.rectangle([tube_l-S*0.05*scale, cy-S*0.03*scale, tube_l, cy+S*0.03*scale], fill=gold2)
    # three valves
    for i in range(3):
        vx = cx - S*0.16*scale + i*S*0.11*scale
        vw = S*0.045*scale
        d.rounded_rectangle([vx-vw, cy-S*0.16*scale, vx+vw, cy+S*0.13*scale], radius=int(S*0.02), fill=gold2)
        d.ellipse([vx-vw*1.15, cy-S*0.21*scale, vx+vw*1.15, cy-S*0.15*scale], fill=gold)
    return img.resize((size, size), Image.LANCZOS)


# Gera os ícones do PWA em public/icons/ (rode: python3 scripts/generate-pwa-icons.py)
import os
out = os.path.join(os.path.dirname(__file__), "..", "public", "icons")
os.makedirs(out, exist_ok=True)
trumpet(192).save(os.path.join(out, "icon-192.png"))
trumpet(512).save(os.path.join(out, "icon-512.png"))
trumpet(512, maskable=True).save(os.path.join(out, "maskable-512.png"))
trumpet(180).save(os.path.join(out, "apple-touch-icon.png"))
print("ícones gerados em", out)
