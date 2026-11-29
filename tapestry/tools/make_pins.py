#!/usr/bin/env python3
"""Pinterest 用の縦長ピン（1000×1500・2:3）を作る。

部屋の写真への合成（compose_room.py）をそのまま使い、縦に切り出す。
  pins/pin_<色>_bedroom.jpg … 寝室（ベッドの上に掛けた絵が主役）
  pins/pin_<色>_living.jpg  … 居間
  pins/pin_4colors.jpg      … 4色を並べた一覧（下に短い英語の帯）
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose_room as cr

ROOT = cr.ROOT
OUT = os.path.join(ROOT, "pins")
PW, PH = 1000, 1500
FONTS = os.path.join(ROOT, "..", "garden_flag", "tools", "fonts")
NAMES = {"dawn": "Dawn Pink", "dusk": "Desert Dusk", "night": "Moonlit Night", "sage": "Sage Forest"}


def vertical(img, cx, top_frac=0.0):
    """布の中心 cx を中心に 2:3 で切り、1000×1500 にする。高さは写真の全高。"""
    W, H = img.size
    w = round(H * PW / PH)
    x = int(min(max(cx - w / 2, 0), W - w))
    return img.crop((x, 0, x + w, H)).resize((PW, PH), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    for scene, cfg in cr.SCENES.items():
        bg = Image.open(os.path.join(ROOT, "mockup_bg", cfg["file"])).convert("RGB")
        mask, XL, XR, YT, YB = cr.detect(bg, cfg["box"])
        import numpy as np
        xs = np.where(mask.any(0))[0]
        cx = (xs.min() + xs.max()) / 2
        for key in cr.COLORS:
            img = cr.compose(bg, mask, XL, XR, YT, YB, cr.art(key, 1600))
            vertical(img, cx).save(os.path.join(OUT, f"pin_{key}_{scene}.jpg"), quality=90)
            print(scene, key)
    # 4色の一覧
    c = Image.new("RGB", (PW, PH), (244, 240, 232))
    d = ImageDraw.Draw(c)
    f1 = ImageFont.truetype(os.path.join(FONTS, "PlayfairDisplay.ttf"), 76)
    f2 = ImageFont.truetype(os.path.join(FONTS, "Montserrat.ttf"), 34)
    cell_w, gap = 430, 40
    cell_h = round(cell_w / (13650 / 16125))
    for i, key in enumerate(["dawn", "dusk", "night", "sage"]):
        a = cr.art(key, cell_w).resize((cell_w, cell_h), Image.LANCZOS)
        x = (PW - 2 * cell_w - gap) // 2 + (i % 2) * (cell_w + gap)
        y = 80 + (i // 2) * (cell_h + 80)
        c.paste(a, (x, y))
        t = NAMES[key]
        d.text((x + (cell_w - d.textlength(t, font=f2)) / 2, y + cell_h + 14), t, font=f2, fill=(60, 56, 52))
    for j, t in enumerate(["Mountain Tapestry", "in 4 Colors"]):
        d.text(((PW - d.textlength(t, font=f1)) / 2, 1250 + j * 95), t, font=f1, fill=(43, 43, 43))
    c.save(os.path.join(OUT, "pin_4colors.jpg"), quality=90)
    print("4colors")


if __name__ == "__main__":
    main()
