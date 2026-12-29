"""Render a mobile preview mock of the Shariff Solutions homepage (PIL, no browser)."""
from PIL import Image, ImageDraw, ImageFont
W, H = 780, 1400
img = Image.new("RGB", (W, H), (11, 18, 32)); d = ImageDraw.Draw(img)
def font(s, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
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
# nav
d.rounded_rectangle([28, 28, 88, 88], 14, fill=(37, 99, 235)); d.text((48, 42), "S", font=font(34, True), fill="white")
d.text((104, 34), "Shariff Solutions", font=font(28, True), fill="white"); d.text((104, 66), "ResolveAI", font=font(20), fill=(143, 179, 232))
d.text((700, 40), "☰", font=font(34), fill="white")
# pill
d.rounded_rectangle([90, 130, 690, 178], 24, fill=(18, 41, 79))
d.text((118, 142), "● 1 month free trial · Setup included", font=font(22, True), fill=(156, 194, 255))
y = 215
for line, col in [("AI support operations,", "white"), ("handled end to end.", (94, 160, 255))]:
    f = font(52, True); d.text(((W - d.textlength(line, font=f)) / 2, y), line, font=f, fill=col); y += 64
y += 8
for line in wrap("AI resolves routine issues conversationally. Our team handles L2, security and brand follow-ups.", font(25), 640):
    d.text(((W - d.textlength(line, font=font(25))) / 2, y), line, font=font(25), fill=(185, 201, 230)); y += 34
y += 22
d.rounded_rectangle([70, y, 710, y + 72], 16, fill=(37, 99, 235)); d.text((245, y + 18), "Start 1 month free", font=font(28, True), fill="white"); y += 92
for label in ["▶  Helpdesk demo", "▶  AfterSales demo"]:
    d.rounded_rectangle([70, y, 710, y + 66], 16, fill=(22, 35, 63), outline=(43, 61, 99))
    d.text((250, y + 16), label, font=font(26, True), fill="white"); y += 84
y += 16
for title, tag in [("ResolveAI Helpdesk", "For IT companies & MSPs"), ("ResolveAI AfterSales", "For retail & appliance stores")]:
    d.rounded_rectangle([40, y, 740, y + 128], 18, fill=(16, 28, 51), outline=(33, 52, 92))
    d.text((70, y + 24), title, font=font(30, True), fill="white"); d.text((70, y + 70), tag, font=font(23), fill=(143, 179, 232)); y += 148
img.save("docs/demo.png"); print("saved docs/demo.png", img.size)
