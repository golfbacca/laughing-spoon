"""表紙PDFを作る（KDPペーパーバック・8.5×11インチ・表1＋背＋表4の1枚もの）。
使い方: python3 tools/build_cover.py 出力.pdf ページ数 ["著者名"]
- 背幅 = ページ数 × 0.002252 インチ（白い紙・モノクロ本文）
- 塗り足し 0.125 インチを4辺に付ける。文字は仕上がり線から 0.375 インチ以上内側
- 背は 0.216 インチしかないので、背文字は入れない（KDPは背文字の左右に 0.0625 インチの余白を求める。入れても読めない）
- 表4の右下にバーコード用の白い枠（2×1.2 インチ）を空けてある。KDPがそこにバーコードを刷る
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nonogram import load, clues
from build_sample import draw_title, ROOT          # 書体の登録もここで済む
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor

PAPER = HexColor("#F6F1E7")     # 生成りの地
INK = HexColor("#1C2541")       # 藍
RED = HexColor("#C8102E")       # 日の丸の赤
SOFT = HexColor("#D9D2C3")      # 格子の線
BLEED, TRIM_W, TRIM_H = 0.125 * inch, 8.5 * inch, 11 * inch


def g(name):
    return load(os.path.join(ROOT, name))


def picture(c, grid, x, y, size, color=INK, lines=True, red_cells=None, bg=None):
    """絵を、(x, y) を左下にして一辺 size の正方形に描く"""
    h, w = len(grid), len(grid[0])
    cell = size / max(h, w)
    ox, oy = x + (size - w * cell) / 2, y + (size - h * cell) / 2
    if bg is not None:
        c.setFillColor(bg); c.rect(ox, oy, w * cell, h * cell, stroke=0, fill=1)
    for r in range(h):
        for k in range(w):
            if grid[r][k]:
                c.setFillColor(RED if red_cells and (r, k) in red_cells else color)
                c.rect(ox + k * cell, oy + (h - 1 - r) * cell, cell + 0.3, cell + 0.3, stroke=0, fill=1)
    if lines:
        c.setStrokeColor(SOFT)
        for i in range(w + 1):
            c.setLineWidth(1.1 if i % 5 == 0 else 0.35); c.line(ox + i * cell, oy, ox + i * cell, oy + h * cell)
        for i in range(h + 1):
            c.setLineWidth(1.1 if i % 5 == 0 else 0.35); c.line(ox, oy + i * cell, ox + w * cell, oy + i * cell)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.rect(ox, oy, w * cell, h * cell, stroke=1, fill=0)
    return ox, oy, cell


def clue_numbers(c, grid, ox, oy, cell):
    rows, cols = clues(grid)
    h = len(grid)
    fs = cell * 0.62
    c.setFillColor(INK); c.setFont("Sans-Bold", fs)
    for x, cl in enumerate(cols):
        for i, v in enumerate(reversed(cl or [0])):
            c.drawCentredString(ox + x * cell + cell / 2, oy + h * cell + i * cell * 0.78 + cell * 0.22, str(v))
    for y, rl in enumerate(rows):
        for i, v in enumerate(reversed(rl or [0])):
            c.drawCentredString(ox - i * cell * 0.86 - cell * 0.55, oy + (h - 1 - y) * cell + cell * 0.28, str(v))


def wrap(c, text, x, y, width, size, font="Sans", lead=1.42, color=INK):
    c.setFillColor(color)
    for block in text.split("\n"):
        line = ""
        for word in block.split(" "):
            t = (line + " " + word).strip()
            if c.stringWidth(t, font, size) > width and line:
                c.setFont(font, size); c.drawString(x, y, line); y -= size * lead; line = word
            else:
                line = t
        c.setFont(font, size); c.drawString(x, y, line); y -= size * lead
    return y


def main(out, pages, author="Harima Seiji"):
    pages = int(pages)
    spine = pages * 0.002252 * inch
    W, H = 2 * BLEED + 2 * TRIM_W + spine, 2 * BLEED + TRIM_H
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Sans")
    c.setTitle("Japan Nonogram Puzzle Book - cover"); c.setAuthor(author)
    c.setFillColor(PAPER); c.rect(0, 0, W, H, stroke=0, fill=1)
    back_x = BLEED                       # 表4の左端（仕上がり線）
    front_x = BLEED + TRIM_W + spine     # 表1の左端
    SAFE = 0.5 * inch                    # 仕上がり線から文字までの余白（KDPの下限は0.375）

    # ---------- 表1 ----------
    fx, fw = front_x, TRIM_W
    cx = fx + fw / 2
    # 赤い帯は表4・背・表1を通して同じ高さでつなぐ（背の折り目で色が切り替わると、印刷のずれが目立つ）
    c.setFillColor(RED); c.rect(0, H - BLEED - 2.55 * inch, W, 2.55 * inch + BLEED, stroke=0, fill=1)
    c.setFillColor(PAPER)
    c.setFont("Sans-Bold", 74); c.drawCentredString(cx, H - BLEED - 1.25 * inch, "JAPAN")
    c.setFont("Sans-Bold", 44); c.drawCentredString(cx, H - BLEED - 1.95 * inch, "NONOGRAM")
    c.setFont("Sans-Bold", 19); c.drawCentredString(cx, H - BLEED - 2.33 * inch, "P U Z Z L E   B O O K")
    c.setFillColor(INK); c.setFont("Sans-Bold", 17.5)
    c.drawCentredString(cx, H - BLEED - 2.98 * inch, "120 Picture Logic Puzzles from Kanji to Mount Fuji")
    # 富士山（太陽だけ赤）。手がかりの数字つきで「解くと絵になる」を見せる
    fuji = g("puzzles30/01_fuji.txt")
    sun = {(r, k) for r in range(0, 8) for k in range(18, 30)}
    size = 4.55 * inch
    px, py = cx - size / 2 + 0.33 * inch, BLEED + 2.72 * inch
    ox, oy, cell = picture(c, fuji, px, py, size, red_cells=sun, bg=HexColor("#FFFFFF"))
    clue_numbers(c, fuji, ox, oy, cell)
    # 下の帯：小さな絵を4つ
    minis = [("puzzles30/04_maneki_neko.txt", "Maneki-neko"), ("puzzles30/02_torii.txt", "Torii"),
             ("puzzles10/01_yama.txt", "Kanji"), ("puzzles30/03_daruma.txt", "Daruma")]
    ms, gap = 1.12 * inch, 0.42 * inch
    x0 = cx - (4 * ms + 3 * gap) / 2
    for i, (f, name) in enumerate(minis):
        picture(c, g(f), x0 + i * (ms + gap), BLEED + 1.18 * inch, ms, lines=False)
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(fx + SAFE, BLEED + 0.98 * inch, fx + fw - SAFE, BLEED + 0.98 * inch)
    c.setFillColor(INK); c.setFont("Sans-Bold", 12.5)
    c.drawString(fx + SAFE, BLEED + 0.66 * inch, "5 LEVELS  ·  10x10 TO 30x30  ·  NO GUESSING")
    c.setFont("Sans-Bold", 15); c.drawRightString(fx + fw - SAFE, BLEED + 0.64 * inch, author)

    # ---------- 表4 ----------
    bx, bw = back_x, TRIM_W
    X, Wt = bx + SAFE + 0.15 * inch, bw - 2 * SAFE - 0.3 * inch
    c.setFillColor(PAPER); c.setFont("Sans-Bold", 46)
    c.drawString(X, H - BLEED - 1.2 * inch, "Solve the grid.")
    c.drawString(X, H - BLEED - 1.95 * inch, "Reveal Japan.")
    y = H - BLEED - 3.1 * inch
    y = wrap(c, "Every puzzle in this book hides a picture from Japan. Follow the numbers, fill in the squares, and watch it appear: a lucky cat, a paper lantern, a five-story pagoda, Mount Fuji.", X, y, Wt, 14.5)
    y -= 12
    for head, body in [("120 puzzles, 5 levels.", "Start with 10x10 kanji characters and work up to 30x30 scenes."),
                       ("No guessing, ever.", "Every puzzle was computer-checked: one solution, reachable by logic alone."),
                       ("Learn as you solve.", "Each solution comes with its Japanese name, how to say it, and what it means."),
                       ("Easy on the eyes.", "Large 8.5 x 11 inch pages. One puzzle per page from level 3 up."),
                       ("New to nonograms?", "A clear step-by-step guide gets you started in minutes.")]:
        c.setFillColor(RED); c.rect(X, y + 1, 9, 9, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont("Sans-Bold", 13.5); c.drawString(X + 20, y, head)
        y = wrap(c, body, X + 20, y - 18, Wt - 20, 12.5) - 9
    y -= 8
    samples = [("puzzles30/05_chochin.txt", "Chōchin 提灯 (paper lantern)"), ("puzzles30/06_goju_no_to.txt", "Gojū-no-tō 五重塔 (pagoda)"),
               ("puzzles30/07_shiba.txt", "Shiba-inu 柴犬 (Shiba dog)")]
    ss = 1.75 * inch
    sgap = (Wt - 3 * ss) / 2
    for i, (f, name) in enumerate(samples):
        sx = X + i * (ss + sgap)
        picture(c, g(f), sx, y - ss, ss, bg=HexColor("#FFFFFF"))
        c.setFillColor(INK); draw_title(c, sx + ss / 2, y - ss - 15, name, 9.5)
    y = y - ss - 44
    c.setFillColor(INK); c.setFont("Sans-Bold", 12.5)
    c.drawString(X, y, "From first kanji to Mount Fuji, one square at a time.")
    # バーコードの枠（KDPが刷る場所）。背から0.25、下から0.25インチ
    bcw, bch = 2.0 * inch, 1.2 * inch
    c.setFillColor(HexColor("#FFFFFF")); c.rect(bx + bw - 0.25 * inch - bcw, BLEED + 0.25 * inch, bcw, bch, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont("Sans", 10.5)
    c.drawString(X, BLEED + 0.62 * inch, author)
    c.showPage(); c.save()
    print(f"{out}: {W / inch:.4f} x {H / inch:.4f} インチ（背 {spine / inch:.4f} インチ・{pages}ページ）")
    print(f"  表4 x={back_x / inch:.3f}〜{(back_x + TRIM_W) / inch:.3f}  背 〜{front_x / inch:.3f}  表1 〜{(front_x + TRIM_W) / inch:.3f}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
