"""12月の追加ピン3枚（1000x1500）。写真は upload/ の入稿用を縮小・切り抜きして配置するだけ（AI不使用）。
  pin_16_sunset_2027.jpg  : 9月の夕焼け（Pinterest で一番見られた写真）を大きく
  pin_17_four_seasons.jpg : 春夏秋冬の4枚
  pin_18_start_2027.jpg   : 1月の柿で「2027年の始まり」
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP = os.path.join(ROOT, 'upload'); OUT = os.path.join(ROOT, 'pins')
FONTS = os.path.join(os.path.dirname(ROOT), 'garden_flag', 'tools', 'fonts')
SERIF = os.path.join(FONTS, 'PlayfairDisplay.ttf'); SANS = os.path.join(FONTS, 'Montserrat.ttf')
W, H = 1000, 1500
INK = (38, 36, 34); SUB = (110, 104, 96); CREAM = (245, 238, 226); GOLD = (232, 176, 92); NAVY = (31, 42, 58)


def sans(size, w='SemiBold'):
    f = ImageFont.truetype(SANS, size); f.set_variation_by_name(w); return f


def serif(size):
    return ImageFont.truetype(SERIF, size)


def spaced(d, cx, y, text, f, fill, sp):
    ws = [d.textlength(c, font=f) for c in text]; x = cx - (sum(ws) + sp * (len(text) - 1)) / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=f, fill=fill); x += w + sp


def photo(fn, w, h, cx=0.5, cy=0.5):
    p = Image.open(os.path.join(UP, fn)).convert('RGB'); r = w / h
    if p.width / p.height > r:
        nw = int(p.height * r); x = int((p.width - nw) * cx); p = p.crop((x, 0, x + nw, p.height))
    else:
        nh = int(p.width / r); y = int((p.height - nh) * cy); p = p.crop((0, y, p.width, y + nh))
    return p.resize((w, h), Image.LANCZOS)


def fade_to(im, top, bottom, color):
    m = Image.new('L', (W, bottom - top), 0); md = ImageDraw.Draw(m)
    for y in range(bottom - top):
        md.line((0, y, W, y), fill=int(255 * y / (bottom - top)))
    im.paste(Image.new('RGB', (W, bottom - top), color), (0, top), m)


def sunset():
    im = Image.new('RGB', (W, H), NAVY)
    im.paste(photo('09_sep_sunset.jpg', W, 1050, cy=0.55), (0, 0)); fade_to(im, 800, 1050, NAVY)
    d = ImageDraw.Draw(im)
    spaced(d, W / 2, 70, 'KISO VALLEY  ·  JAPAN', sans(22), CREAM, 6)
    d.text((W / 2, 1040), '2027', font=serif(170), fill=CREAM, anchor='mt')
    spaced(d, W / 2, 1250, 'PHOTO WALL CALENDAR', sans(26), GOLD, 8)
    d.text((W / 2, 1310), 'Twelve months of Tsumago, photographed by my father', font=sans(23, 'Medium'), fill=(205, 200, 192), anchor='mt')
    spaced(d, W / 2, H - 60, 'KISO VALLEY LIGHT', sans(20), GOLD, 5)
    im.save(os.path.join(OUT, 'pin_16_sunset_2027.jpg'), quality=92)


def four_seasons():
    BG = (239, 234, 226); im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    spaced(d, W / 2, 56, 'TSUMAGO  ·  KISO VALLEY  ·  JAPAN', sans(18, 'Medium'), SUB, 3)
    d.text((W / 2, 98), 'A Year in a', font=serif(64), fill=INK, anchor='mt')
    d.text((W / 2, 172), 'Japanese Post Town', font=serif(64), fill=INK, anchor='mt')
    cells = [('04_apr_cherry_ikomaya.jpg', 'SPRING', 0.4), ('08_aug_lanterns.jpg', 'SUMMER', 0.45),
             ('10_oct_terashita_autumn.jpg', 'AUTUMN', 0.5), ('12_dec_snow_steps.jpg', 'WINTER', 0.5)]
    mx, gap, top = 50, 16, 290; cw = (W - 2 * mx - gap) // 2; ch = 470
    for i, (fn, label, cx) in enumerate(cells):
        r, c = divmod(i, 2); x = mx + c * (cw + gap); y = top + r * (ch + gap)
        im.paste(photo(fn, cw, ch, cx=cx), (x, y))
        tw = d.textlength(label, font=sans(22)) + 60
        d.rectangle((x + (cw - tw) / 2, y + ch - 58, x + (cw + tw) / 2, y + ch - 16), fill=BG)
        spaced(d, x + cw / 2, y + ch - 50, label, sans(20), INK, 6)
    yb = top + 2 * ch + gap
    d.text((W / 2, yb + 60), '2027 Photo Wall Calendar', font=serif(40), fill=INK, anchor='mt')
    d.text((W / 2, yb + 120), 'Every photo taken by my father in our hometown', font=sans(22, 'Medium'), fill=SUB, anchor='mt')
    spaced(d, W / 2, H - 52, 'KISO VALLEY LIGHT', sans(20), INK, 5)
    im.save(os.path.join(OUT, 'pin_17_four_seasons.jpg'), quality=92)


def start_2027():
    BG = (246, 244, 240); im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    im.paste(photo('01_jan_persimmons_snow.jpg', W, 980, cx=0.45), (0, 0))
    d.rectangle((0, 980, W, H), fill=BG)
    spaced(d, W / 2, 1035, 'JANUARY 2027', sans(24), (176, 90, 40), 8)
    d.text((W / 2, 1080), 'Start the Year', font=serif(84), fill=INK, anchor='mt')
    d.text((W / 2, 1180), 'in Tsumago, Japan', font=serif(60), fill=INK, anchor='mt')
    d.text((W / 2, 1290), 'A photo wall calendar of the Kiso Valley, by my father', font=sans(23, 'Medium'), fill=SUB, anchor='mt')
    spaced(d, W / 2, H - 60, 'KISO VALLEY LIGHT', sans(20), INK, 5)
    im.save(os.path.join(OUT, 'pin_18_start_2027.jpg'), quality=92)


if __name__ == '__main__':
    sunset(); four_seasons(); start_2027()
    s = Image.new('RGB', (1530, 750), 'white')
    for i, n in enumerate(['16_sunset_2027', '17_four_seasons', '18_start_2027']):
        s.paste(Image.open(os.path.join(OUT, f'pin_{n}.jpg')).resize((500, 750)), (i * 515, 0))
    s.save('/tmp/claude-0/-home-user-laughing-spoon/2f8ba97c-339a-5880-87f8-48dcfe7cb831/scratchpad/dec_pins.jpg', quality=88)
    print('ok')
