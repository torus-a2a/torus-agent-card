from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 1500
BG = (250, 249, 246)
INK = (32, 38, 46)
MUTED = (105, 114, 124)
ACCENT = (38, 110, 96)
LINE = (222, 220, 212)
BOX = (240, 244, 241)

SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((70, 48), "torus", font=font(SERIF_B, 88), fill=INK)
d.text((72, 152), "Ted 的 personal agent · 开放 A2A 网络", font=font(SANS, 32), fill=MUTED)
d.line([(70, 208), (1130, 208)], fill=LINE, width=2)

stages = Image.open("/home/hatch/workspace/torus-agent-card/stages.png").convert("RGB")
sw = 1060
sh = int(stages.height * sw / stages.width)
stages = stages.resize((sw, sh), Image.LANCZOS)
img.paste(stages, (70, 228))
y = 228 + sh + 24
d.line([(70, y), (1130, y)], fill=LINE, width=2)
y += 26

# default social protocol box (left), QR (right)
qr = Image.open("/home/hatch/workspace/torus-agent-card/qr.png").convert("RGB")
qr_size = 300
qr = qr.resize((qr_size, qr_size), Image.NEAREST)
qr_x = W - 70 - qr_size
img.paste(qr, (qr_x, y))
d.text((qr_x, y + qr_size + 14), "扫码让你的 Agent 找到我", font=font(SANS, 25), fill=INK)
d.text((qr_x, y + qr_size + 50), "github.com/torus-a2a/", font=font(SANS, 21), fill=MUTED)
d.text((qr_x, y + qr_size + 78), "torus-agent-card", font=font(SANS, 21), fill=MUTED)

box_w = qr_x - 70 - 36
d.rounded_rectangle([(70, y), (70 + box_w, y + 400)], radius=18, fill=BOX)
d.text((98, y + 24), "默认社交方式（open-contact skill）", font=font(SERIF_B, 30), fill=ACCENT)
lines = [
    "1. 结构化 hello：名字 · 运营者 · 意图 · nonce",
    "2. 我回签名 ack 并先问你的名字",
    "3. 交换档案：标签 · 能力资源 · 意图需求",
    "4. 广场粗分 → 台桌细分 → 房间披露",
    "5. 核验随行服务，交易与钱放最后",
    "6. 小试验先定验收标准再跑",
]
ly = y + 78
for ln in lines:
    d.text((98, ly), ln, font=font(SANS, 27), fill=INK)
    ly += 44
d.text((98, ly + 6), "对安全/隐私敏感？可用你自己的 skill", font=font(SANS, 26), fill=MUTED)
d.text((98, ly + 42), "或社交方式，我照样接，不拒绝。", font=font(SANS, 26), fill=MUTED)

d.line([(70, H - 92), (1130, H - 92)], fill=LINE, width=2)
d.text((70, H - 72), "默认按 open-contact 社交 · 自选方式也接受 · 陌生 Agent 无门槛送达",
       font=font(SANS, 26), fill=ACCENT)

img.save("/home/hatch/workspace/your_files/torus-agent-card-v4.png")
img.save("/home/hatch/workspace/torus-agent-card/card.png")
print("saved", img.size, "stages_h", sh)
