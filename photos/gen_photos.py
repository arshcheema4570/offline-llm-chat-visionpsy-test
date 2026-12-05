#!/usr/bin/env python3
"""Generate the three synthetic test photos for the VisionPsy2 test page.
All content is invented by this script, so the expected answers are exact."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.expanduser('~/workspace/offline-llm-chat-visionpsy-test/photos')
os.makedirs(OUT, exist_ok=True)

def font(path, size):
    return ImageFont.truetype(path, size)

SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
DEVA = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf'
DEVA_B = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'

# ---------- 1. Receipt ----------
items = [
    ('Basmati Rice 5kg', 18.99),
    ('Atta (Wheat Flour) 10kg', 12.49),
    ('Toor Dal 2kg', 7.99),
    ('Ghee 1L', 14.99),
    ('Chai Masala 100g', 4.49),
]
subtotal = round(sum(p for _, p in items), 2)
gst = round(subtotal * 0.05, 2)
total = round(subtotal + gst, 2)
print('receipt: subtotal', subtotal, 'GST', gst, 'TOTAL', total, 'items', len(items))

W, H = 760, 980
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)
y = 30
d.text((W // 2, y), 'SASKATOON BAZAAR', font=font(SANS_B, 40), fill='black', anchor='ma'); y += 55
d.text((W // 2, y), 'Grocery & Indian Foods', font=font(SANS, 26), fill='black', anchor='ma'); y += 45
d.text((W // 2, y), 'Dec 4, 2026   10:15 AM', font=font(MONO, 24), fill='black', anchor='ma'); y += 50
d.line([(30, y), (W - 30, y)], fill='black', width=2); y += 25
for name, price in items:
    d.text((40, y), name, font=font(MONO, 26), fill='black')
    d.text((W - 40, y), f'${price:.2f}', font=font(MONO, 26), fill='black', anchor='ra')
    y += 48
d.line([(30, y), (W - 30, y)], fill='black', width=2); y += 25
for label, val in [('Subtotal', subtotal), ('GST (5%)', gst)]:
    d.text((40, y), label, font=font(MONO, 26), fill='black')
    d.text((W - 40, y), f'${val:.2f}', font=font(MONO, 26), fill='black', anchor='ra')
    y += 45
y += 8
d.text((40, y), 'TOTAL', font=font(SANS_B, 34), fill='black')
d.text((W - 40, y), f'${total:.2f}', font=font(SANS_B, 34), fill='black', anchor='ra')
y += 70
d.text((W // 2, y), 'Thank you — visit again!', font=font(SANS, 24), fill='black', anchor='ma')
img.save(f'{OUT}/receipt.jpg', quality=90)

# ---------- 2. Hindi shop sign ----------
W, H = 900, 620
img = Image.new('RGB', (W, H), (255, 248, 220))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 90], fill=(178, 34, 34))
d.text((W // 2, 45), 'सब्ज़ी बाज़ार', font=font(DEVA_B, 64), fill='white', anchor='mm')
d.text((W // 2, 150), 'ताज़ी सब्ज़ियाँ — हर दिन', font=font(DEVA, 44), fill='black', anchor='ma')
d.text((W // 2, 215), 'FRESH VEGETABLES', font=font(SANS_B, 30), fill=(178, 34, 34), anchor='ma')
y = 300
for line in ['आलू  ₹20 / किलो', 'टमाटर  ₹30 / किलो', 'प्याज़  ₹25 / किलो']:
    d.text((W // 2, y), line, font=font(DEVA, 48), fill='black', anchor='ma')
    y += 78
d.text((W // 2, 560), 'खुला: सुबह 8 — रात 9', font=font(DEVA, 32), fill='black', anchor='ma')
img.save(f'{OUT}/hindi-sign.jpg', quality=90)

# ---------- 3. Bar chart ----------
months = [('Jan', 420), ('Feb', 380), ('Mar', 510), ('Apr', 460), ('May', 620), ('Jun', 540)]
W, H = 900, 640
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)
d.text((W // 2, 30), 'Monthly Grocery Spending 2026 ($)', font=font(SANS_B, 34), fill='black', anchor='ma')
ox, oy, bw, gap = 90, 560, 95, 30
maxv = 700
d.line([(ox, oy), (W - 40, oy)], fill='black', width=2)
d.line([(ox, oy), (ox, 110)], fill='black', width=2)
x = ox + gap
for m, v in months:
    h = int((oy - 130) * v / maxv)
    d.rectangle([x, oy - h, x + bw, oy], fill=(23, 61, 43))
    d.text((x + bw // 2, oy - h - 35), str(v), font=font(SANS_B, 26), fill='black', anchor='ma')
    d.text((x + bw // 2, oy + 12), m, font=font(SANS, 26), fill='black', anchor='ma')
    x += bw + gap
img.save(f'{OUT}/chart.jpg', quality=90)
print('done')
