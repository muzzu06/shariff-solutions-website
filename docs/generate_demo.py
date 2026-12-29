"""Render a mobile preview mock of the Shariff Solutions homepage (PIL, no browser).

Deep green + gold premium redesign with sample job-tracking card hero.
"""
from PIL import Image, ImageDraw, ImageFont
W, H = 780, 1688
GREEN = (6, 40, 30); GREEN_D = (4, 26, 19); CARD = (13, 69, 48)
GOLD = (201, 162, 39); GOLD_L = (230, 198, 92); CREAM = (247, 241, 221); MUTED = (185, 201, 189)
img = Image.new("RGB", (W, H), GREEN_D); d = ImageDraw.Draw(img)
def font(s, bold=False, serif=False):
    paths = []
    if serif:
        paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]
    paths += ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p, s)
        except Exception: pass
    return ImageFont.load_default()
def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength(cur + " " + w, font=f) > width: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines
def center(text, y, f, fill):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)
# nav
d.rectangle([0, 0, W, 104], fill=GREEN); d.line([0, 104, W, 104], fill=GOLD, width=2)
d.rounded_rectangle([28, 24, 88, 84], 14, fill=(15, 81, 56), outline=GOLD)
d.text((47, 36), "S", font=font(34, True, True), fill=GOLD_L)
d.text((104, 28), "Shariff Solutions", font=font(28, True), fill=CREAM)
d.text((104, 62), "R E S O L V E A I", font=font(18, True), fill=GOLD_L)
d.text((700, 34), "☰", font=font(34), fill=CREAM)
# pill
d.rounded_rectangle([105, 132, 675, 180], 24, outline=GOLD)
center("● 1 month free · Setup included · No card", 143, font(21, True), GOLD_L)
y = 212
for line, col in [("Support that follows", CREAM), ("through, for IT teams", CREAM), ("& retail stores.", GOLD_L)]:
    center(line, y, font(50, True, True), col); y += 62
y += 10
for line in wrap("AI answers routine IT tickets and registers every appliance installation — then keeps everyone updated until done.", font(24), 640):
    center(line, y, font(24), MUTED); y += 33
y += 20
d.rounded_rectangle([70, y, 710, y + 72], 16, fill=GOLD)
center("Start 1 month free", y + 18, font(28, True), (36, 26, 2)); y += 90
for label in ["▶  Helpdesk demo", "▶  AfterSales demo"]:
    d.rounded_rectangle([70, y, 710, y + 62], 16, outline=GOLD)
    center(label, y + 15, font(25, True), CREAM); y += 78
y += 18
# tracking card
top = y
d.rounded_rectangle([40, top, 740, top + 470], 20, fill=CARD, outline=GOLD, width=2)
d.text((68, top + 24), "SAMPLE LIVE JOBS", font=font(20, True), fill=GOLD_L)
d.text((560, top + 24), "● Tracking", font=font(20, True), fill=(126, 226, 168))
d.line([68, top + 64, 712, top + 64], fill=(29, 90, 67), width=2)
d.text((68, top + 82), "AfterSales · TV installation", font=font(26, True), fill=CREAM)
d.rounded_rectangle([492, top + 80, 712, top + 118], 19, outline=GOLD)
d.text((508, top + 89), "Technician assigned", font=font(16, True), fill=GOLD_L)
d.text((68, top + 126), "Invoice scanned 10:04 AM · Brand ID SAM-260041", font=font(20), fill=MUTED)
steps = [("Invoice received", True), ("Registered with brand", True), ("Technician assigned", True),
         ("Visit tomorrow, 11 AM–1 PM", False), ("Customer confirms completion", False)]
ty = top + 168
d.line([82, ty + 10, 82, ty + 10 + 44 * (len(steps) - 1)], fill=(29, 90, 67), width=3)
for label, done in steps:
    d.ellipse([72, ty, 92, ty + 20], fill=GOLD if done else GREEN, outline=GOLD if done else (29, 90, 67), width=2)
    d.text((112, ty - 4), label, font=font(23, done), fill=CREAM if done else (143, 168, 154))
    ty += 44
d.text((68, ty + 2), "✓ WhatsApp update sent to customer & manager", font=font(20), fill=MUTED)
y = top + 470 + 26
d.rounded_rectangle([40, y, 740, y + 118], 18, fill=(10, 51, 38), outline=(29, 90, 67))
d.text((68, y + 22), "ResolveAI Helpdesk", font=font(28, True, True), fill=CREAM)
d.text((68, y + 64), "For IT companies & MSPs", font=font(22), fill=GOLD_L); y += 136
d.rounded_rectangle([40, y, 740, y + 118], 18, fill=(10, 51, 38), outline=GOLD)
d.text((68, y + 22), "ResolveAI AfterSales", font=font(28, True, True), fill=CREAM)
d.text((68, y + 64), "For retail & appliance stores", font=font(22), fill=GOLD_L)
img.save("docs/demo.png"); print("saved docs/demo.png", img.size)
