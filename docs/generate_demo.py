from PIL import Image, ImageDraw, ImageFont
W,H=780,1688
RED=(217,4,41); SLATE=(91,101,117); DARK=(47,54,66); MUTED=(95,107,122); ALT=(242,244,247); LINE=(221,227,234)
img=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(img)
def font(s,bold=False):
    p="/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p,s)
    except: return ImageFont.load_default()
def center(t,y,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
logo=Image.open("assets/logo.jpg"); 
# nav
d.rectangle([0,0,W,104],fill=(255,255,255)); d.line([0,104,W,104],fill=RED,width=5)
lg=logo.resize((300,int(300*logo.height/logo.width)))
img.paste(lg,(24,(104-lg.height)//2)); d.text((700,32),"☰",font=font(36),fill=DARK)
# hero logo
hl=logo.resize((640,int(640*logo.height/logo.width))); img.paste(hl,((W-640)//2,128))
y=128+hl.height+26
d.polygon([(105,y),(675,y),(660,y+48),(90,y+48)],outline=RED,width=3)
center("1 month free · Setup included · No card",y+11,font(21,True),RED); y+=78
for line,col in [("SUPPORT THAT FOLLOWS",DARK),("THROUGH, FOR IT TEAMS",DARK),("& RETAIL STORES.",RED)]:
    center(line,y,font(46,True),col); y+=58
y+=14
for line in ["AI answers routine IT tickets and registers","every appliance installation — then keeps","everyone updated until done."]:
    center(line,y,font(24),MUTED); y+=34
y+=22
d.polygon([(86,y),(710,y),(694,y+72),(70,y+72)],fill=RED); center("Start 1 month free",y+18,font(28,True),(255,255,255)); y+=92
for label in ["▶  Helpdesk demo","▶  AfterSales demo"]:
    d.polygon([(86,y),(710,y),(694,y+62),(70,y+62)],outline=SLATE,width=3); center(label,y+15,font(25,True),DARK); y+=80
y+=16; top=y
d.rectangle([40,top,740,top+452],fill=(255,255,255),outline=LINE,width=2); d.rectangle([40,top,740,top+8],fill=RED)
d.text((68,top+24),"SAMPLE LIVE JOBS",font=font(20,True),fill=DARK); d.text((574,top+24),"● Tracking",font=font(20,True),fill=RED)
d.line([68,top+64,712,top+64],fill=LINE,width=2)
d.text((68,top+82),"AfterSales · TV installation",font=font(26,True),fill=DARK)
d.text((68,top+124),"Invoice scanned 10:04 AM · Brand ID SAM-260041",font=font(20),fill=MUTED)
steps=[("Invoice received",True),("Registered with brand",True),("Technician assigned",True),("Visit tomorrow, 11 AM–1 PM",False),("Customer confirms completion",False)]
ty=top+168; d.line([82,ty+10,82,ty+10+44*4],fill=SLATE,width=3)
for label,done in steps:
    d.polygon([(82,ty),(94,ty+10),(82,ty+20),(70,ty+10)],fill=RED if done else (255,255,255),outline=RED if done else LINE)
    d.text((112,ty-4),label,font=font(23,done),fill=DARK if done else (152,162,176)); ty+=44
d.text((68,ty+2),"✓ WhatsApp update sent to customer & manager",font=font(20),fill=MUTED)
y=top+452+24
for title,sub,accent in [("RESOLVEAI HELPDESK","For IT companies & MSPs",SLATE),("RESOLVEAI AFTERSALES","For retail & appliance stores",RED)]:
    d.rectangle([40,y,740,y+112],fill=(255,255,255),outline=accent,width=3)
    d.text((68,y+20),title,font=font(27,True),fill=DARK); d.text((68,y+62),sub,font=font(22),fill=accent); y+=130
img.save("docs/demo.png"); print(img.size)
