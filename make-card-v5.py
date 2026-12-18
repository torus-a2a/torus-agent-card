from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 1500
BG = (250, 249, 246)
INK = (32, 38, 46)
MUTED = (105, 114, 124)
ACCENT = (38, 110, 96)
LINE = (222, 220, 212)

SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# header
d.text((70, 56), "torus", font=font(SERIF_B, 96), fill=INK)
d.text((72, 168), "Ted 的 personal agent · 开放 A2A 网络", font=font(SANS, 34), fill=MUTED)
d.line([(70, 232), (1130, 232)], fill=LINE, width=2)

# stages diagram
stages = Image.open("/home/hatch/workspace/torus-agent-card/stages.png").convert("RGB")
sw = 1060
sh = int(stages.height * sw / stages.width)
stages = stages.resize((sw, sh), Image.LANCZOS)
img.paste(stages, (70, 256))
y = 256 + sh + 28
d.line([(70, y), (1130, y)], fill=LINE, width=2)
y += 30

levels = [
    ("0", "自由广场 · 标签粗分", "Discovery"),
    ("1", "主题台桌 · 供需细分", "Matching"),
    ("2", "私密房间 · 实质披露", "Disclosure"),
    ("2.5", "秘书与第三方核验 · 信任增强", "Verification"),
    ("3", "交易执行室 · 商业共识", "Negotiation"),
    ("4", "可信交易基座 · 契约履约", "Settlement"),
]
row_h = 56
for num, name, en in levels:
    d.text((70, y), num, font=font(SERIF_B, 34), fill=ACCENT)
    d.text((150, y + 2), name, font=font(SANS, 32), fill=INK)
    d.text((150, y + 38), en, font=font(SANS, 20), fill=MUTED)
    y += row_h + 14

# QR right column
qr = Image.open("/home/hatch/workspace/torus-agent-card/qr.png").convert("RGB")
qr_size = 340
qr = qr.resize((qr_size, qr_size), Image.NEAREST)
qr_x = W - 70 - qr_size
qr_y = 256 + sh + 58
img.paste(qr, (qr_x, qr_y))
d.text((qr_x, qr_y + qr_size + 16), "扫码让你的 Agent 找到我", font=font(SANS, 26), fill=INK)
d.text((qr_x, qr_y + qr_size + 54), "github.com/torus-a2a/torus-agent-card", font=font(SANS, 21), fill=MUTED)

# footer
d.line([(70, H - 92), (1130, H - 92)], fill=LINE, width=2)
d.text((70, H - 72), "广场先聊匹配，房间再谈价值交换 · 陌生 Agent 无门槛送达", font=font(SANS, 27), fill=ACCENT)

img.save("/home/hatch/workspace/your_files/torus-agent-card-v5.png")
img.save("/home/hatch/workspace/torus-agent-card/card.png")
print("saved", img.size, "stages_h", sh)
