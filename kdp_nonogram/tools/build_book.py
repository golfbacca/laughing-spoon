"""本文PDFの全体を作る（8.5×11インチ・モノクロ）。
使い方: python3 tools/build_book.py 出力.pdf ["ペンネーム"]
- 並び順: 10×10（漢字）はファイル番号の順。ほかは大きさごとに「やさしい順」（難しさ＝論理の巡回数）
- 検査に通らない問題が1つでもあれば、PDFを作らずに止まる
- 並び順の表を out と同じ場所に <出力名>_並び順.tsv で書き出す
"""
import sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from nonogram import load, clues, check, title_of, _line_possible
from build_sample import title_runs, draw_puzzle, draw_title, W, H, MARGIN, ROOT
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

TITLE = "Japan Nonogram Puzzle Book"
SUB = "120 Picture Logic Puzzles from Kanji to Mount Fuji"
LEVELS = [  # (フォルダ, 段階名, 1ページの問題数)
    ("puzzles10", "Level 1 · Warm-up Kanji", 4),
    ("puzzles", "Level 2 · Easy", 2),
    ("puzzles20", "Level 3 · Medium", 1),
    ("puzzles25", "Level 4 · Hard", 1),
    ("puzzles30", "Level 5 · Expert", 1),
]


def difficulty(grid):
    """(巡回数, 1巡目で決まらなかったマスの割合)。巡回数が多いほど、先まで読まないと進まない"""
    rows, cols = clues(grid)
    h, w = len(rows), len(cols)
    b = [[None] * w for _ in range(h)]
    sweeps, first_left = 0, None
    while any(c is None for r in b for c in r):
        sweeps += 1
        for y in range(h):
            r = _line_possible(tuple(rows[y]), tuple(b[y]))
            for x in range(w):
                if b[y][x] is None and r[0][x] != r[1][x]:
                    b[y][x] = 1 if r[0][x] else 0
        for x in range(w):
            r = _line_possible(tuple(cols[x]), tuple(b[y][x] for y in range(h)))
            for y in range(h):
                if b[y][x] is None and r[0][y] != r[1][y]:
                    b[y][x] = 1 if r[0][y] else 0
        if first_left is None:
            first_left = sum(c is None for r in b for c in r) / (h * w)
        if sweeps > 200:
            raise RuntimeError("解けない問題")
    return sweeps, round(first_left, 3)


def collect():
    book, bad = [], []
    for folder, level, per in LEVELS:
        items = []
        for f in sorted(glob.glob(os.path.join(ROOT, folder, "*.txt"))):
            g = load(f)
            if not check(g)["logic_only"]:
                bad.append(os.path.basename(f)); continue
            items.append({"file": f, "grid": g, "title": title_of(f), "level": level, "per": per, "diff": difficulty(g)})
        if folder != "puzzles10":            # 漢字は番号順（山・川・日・月…と、やさしい字から並べてある）
            items.sort(key=lambda it: it["diff"])
        book += items
    if bad:
        sys.exit(f"検査に通らない問題があるので中止: {bad}")
    for n, it in enumerate(book, 1):
        it["no"] = n
    return book


# ---------- 文章のページ ----------
def para(c, x, y, text, size=12, font="Sans", width=None, lead=1.45):
    """左ぞろえで折り返して描き、次の y を返す"""
    width = width or (W - 2 * x)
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


def mini(c, x0, ytop, cell, state, rows, cols):
    """解き方の説明用の小さな盤。state[y][x]: 1=黒, 0=×, None=空"""
    h, w = len(state), len(state[0])
    cw = cell * 0.7
    kr, kc = max(len(r) for r in rows), max(len(r) for r in cols)
    gx, gy = x0 + kr * cw, ytop - kc * cw
    fs = cell * 0.5
    c.setFont("Sans-Bold", fs)
    for x, cl in enumerate(cols):
        for i, v in enumerate(reversed(cl)):
            c.drawCentredString(gx + x * cell + cell / 2, gy + i * cw + cw * 0.25, str(v))
    for y, rl in enumerate(rows):
        for i, v in enumerate(reversed(rl)):
            c.drawCentredString(gx - i * cw - cw / 2, gy - y * cell - cell / 2 - fs * 0.35, str(v))
    for y in range(h):
        for x in range(w):
            px, py = gx + x * cell, gy - (y + 1) * cell
            if state[y][x] == 1:
                c.setFillGray(0.15); c.rect(px, py, cell, cell, stroke=0, fill=1); c.setFillGray(0)
            elif state[y][x] == 0:
                c.setLineWidth(1); m = cell * 0.3
                c.line(px + m, py + m, px + cell - m, py + cell - m); c.line(px + m, py + cell - m, px + cell - m, py + m)
    for i in range(w + 1):
        c.setLineWidth(1.6 if i % 5 == 0 else 0.5); c.line(gx + i * cell, gy, gx + i * cell, gy - h * cell)
    for i in range(h + 1):
        c.setLineWidth(1.6 if i % 5 == 0 else 0.5); c.line(gx, gy - i * cell, gx + w * cell, gy - i * cell)
    return kr * cw + w * cell, kc * cw + h * cell


HEART = [".#.#.", "#####", "#####", ".###.", "..#.."]


def front_matter(c, book, author):
    X = 0.9 * inch
    # 1 扉
    c.setFont("Sans-Bold", 40); c.drawCentredString(W / 2, H - 3.2 * inch, "Japan Nonogram")
    c.drawCentredString(W / 2, H - 3.9 * inch, "Puzzle Book")
    c.setFont("Sans", 17); c.drawCentredString(W / 2, H - 4.7 * inch, SUB)
    it = next(b for b in book if "Fuji" in b["title"])
    g = it["grid"]; n = len(g); cell = 2.6 * inch / n
    gx, gy = W / 2 - n * cell / 2, H - 5.4 * inch
    c.setFillGray(0.15)
    for y in range(n):
        for x in range(n):
            if g[y][x]:
                c.rect(gx + x * cell, gy - (y + 1) * cell, cell + 0.2, cell + 0.2, stroke=0, fill=1)
    c.setFillGray(0)
    c.setFont("Sans", 15); c.drawCentredString(W / 2, 1.3 * inch, author)
    c.showPage()
    # 2 著作権
    y = 3.2 * inch
    y = para(c, X, y, f"{TITLE}: {SUB}", 10, "Sans-Bold")
    y = para(c, X, y - 6, f"Copyright © 2026 {author}. All rights reserved.", 10)
    y = para(c, X, y - 6, "No part of this book may be reproduced, stored, or shared in any form without written permission from the publisher, except for brief quotations in a review. You may photocopy puzzle pages for your own personal use.", 10)
    y = para(c, X, y - 6, "All 120 puzzles were checked by computer: each one has exactly one solution and can be finished by logic alone, with no guessing.", 10)
    y = para(c, X, y - 6, "First edition, 2026", 10)
    c.showPage()
    # 3 この本について
    c.setFont("Sans-Bold", 26); c.drawString(X, H - 1.3 * inch, "Welcome")
    y = H - 1.9 * inch
    y = para(c, X, y, "Every puzzle in this book hides a small picture from Japan. Fill in the right squares and it appears: a kanji character, a rice ball, a lucky cat, a temple pagoda, Mount Fuji.")
    y = para(c, X, y - 8, "The book starts small and grows with you. There are five levels:")
    y -= 10
    counts = {}
    for b in book:
        counts.setdefault(b["level"], []).append(b["no"])
    what = ["10 x 10   Kanji characters", "15 x 15   Food, toys, everyday things",
            "20 x 20   Lucky charms and animals", "25 x 25   Buildings and scenes", "30 x 30   The big pictures"]
    for (folder, level, per), wtxt in zip(LEVELS, what):
        nos = counts[level]
        c.setFont("Sans-Bold", 12); c.drawString(X + 10, y, level)
        c.setFont("Sans", 12); c.drawString(X + 2.2 * inch, y, wtxt)
        c.drawRightString(W - X, y, f"Puzzles {nos[0]}–{nos[-1]}")
        y -= 24
    y -= 6
    y = para(c, X, y, "No guessing, ever. Every puzzle has exactly one solution, and you can reach it with logic alone. If you feel stuck, there is always a row or column that tells you something new.")
    y = para(c, X, y - 8, "Learn a little Japanese. The solutions at the back show each picture with its name in Japanese, how to say it, and what it means, like this:")
    y -= 8
    draw_title(c, W / 2, y, "Chōchin 提灯 (paper lantern)", 14)
    y -= 30
    y = para(c, X, y, "New to nonograms? The next two pages show you how they work. If you already know, turn to Puzzle 1 and enjoy.")
    c.showPage()
    # 4 解き方 1
    rows, cols = clues([[ch == "#" for ch in r] for r in HEART])
    c.setFont("Sans-Bold", 26); c.drawString(X, H - 1.3 * inch, "How to Solve a Nonogram")
    y = H - 1.9 * inch
    y = para(c, X, y, "A nonogram is a grid with numbers beside each row and above each column. The numbers tell you which squares to fill in.")
    y -= 6
    for head, body in [("Each number is a block.", "A 3 means three filled squares in a row, side by side."),
                       ("Blocks keep their order.", "\"1 3\" means a block of one, then a block of three, from left to right (or from top to bottom in a column)."),
                       ("Blocks never touch.", "There is at least one empty square between two blocks in the same line."),
                       ("0 means empty.", "No squares are filled in that line.")]:
        c.setFont("Sans-Bold", 12); c.drawString(X + 10, y, "•  " + head)
        y = para(c, X + 28, y - 17, body, 12, width=W - 2 * X - 28) - 5
    y -= 6
    c.setFont("Sans-Bold", 15); c.drawString(X, y, "A small example"); y -= 22
    y = para(c, X, y, "Here is a 5 x 5 puzzle. We will solve it in three steps.")
    E = [[None] * 5 for _ in range(5)]
    s1 = [r[:] for r in E]; s1[1] = [1] * 5; s1[2] = [1] * 5
    cell = 0.36 * inch
    wd, ht = mini(c, X + 0.3 * inch, y - 6, cell, E, rows, cols)
    mini(c, X + 0.3 * inch + wd + 1.0 * inch, y - 6, cell, s1, rows, cols)
    yb = y - 6 - ht - 16
    c.setFont("Sans", 10.5); c.drawString(X + 0.3 * inch, yb, "The empty puzzle"); c.drawString(X + 0.3 * inch + wd + 1.0 * inch, yb, "After step 1")
    y = yb - 30
    c.setFont("Sans-Bold", 12); c.drawString(X, y, "Step 1: Start with the biggest numbers."); y -= 18
    y = para(c, X, y, "Rows 2 and 3 say 5. The row is only five squares wide, so a block of five fills it completely. Fill in both rows.")
    c.setFont("Sans", 10); c.drawCentredString(W / 2, MARGIN - 6, "4")
    c.showPage()
    # 5 解き方 2
    s2 = [r[:] for r in s1]
    for yy in (0, 3, 4):
        s2[yy][0] = 0; s2[yy][4] = 0
    for x in (1, 2, 3):
        s2[3][x] = 1
    s3 = [[1 if ch == "#" else 0 for ch in r] for r in HEART]
    y = H - 1.2 * inch
    c.setFont("Sans-Bold", 12); c.drawString(X, y, "Step 2: Let the rows and columns help each other."); y -= 18
    y = para(c, X, y, "The first column says 2, and it already has two filled squares. It is finished, so every other square in that column must be empty. Mark those with a small X so you remember. The last column is the same.")
    y = para(c, X, y - 6, "Columns 2, 3 and 4 say 4. Each already has two filled squares in the middle. A block of four that covers them must also reach row 4 or row 1. Look at row 4: it says 3, and its two ends are now marked X, so its three middle squares are filled.")
    wd, ht = mini(c, X + 0.3 * inch, y - 10, cell, s2, rows, cols)
    mini(c, X + 0.3 * inch + wd + 1.0 * inch, y - 10, cell, s3, rows, cols)
    yb = y - 10 - ht - 16
    c.setFont("Sans", 10.5); c.drawString(X + 0.3 * inch, yb, "After step 2"); c.drawString(X + 0.3 * inch + wd + 1.0 * inch, yb, "Solved: a heart")
    y = yb - 30
    c.setFont("Sans-Bold", 12); c.drawString(X, y, "Step 3: Finish what is left."); y -= 18
    y = para(c, X, y, "Columns 2 and 4 now have three filled squares and need four. The only free square next to the block is in row 1, so fill it. Row 1 says \"1 1\", and that is exactly what it has, so its middle square is empty.")
    y = para(c, X, y - 6, "Column 3 also needs one more. Row 1 is taken, so the block grows down into row 5. Row 5 says 1, so everything else in it is empty. Done!")
    y -= 14
    c.setFont("Sans-Bold", 15); c.drawString(X, y, "Tips"); y -= 22
    for t in ["Use a pencil. Fill squares fully so the picture is easy to see at the end.",
              "Mark squares you know are empty with an X or a dot. Knowing what is empty is half the puzzle.",
              "The thick lines come every five squares. Use them to count quickly.",
              "Big numbers first. When a number is more than half the length of the line, the middle squares are always filled, wherever the block sits.",
              "After every change, look again at the lines that cross it. One new square often unlocks the next.",
              "Never guess. If one line gives you nothing, move on to another. Check the solutions only when you are done."]:
        c.setFont("Sans-Bold", 12); c.drawString(X + 10, y, "•")
        y = para(c, X + 28, y, t, 12, width=W - 2 * X - 28) - 4
    c.setFont("Sans", 10); c.drawCentredString(W / 2, MARGIN - 6, "5")
    c.showPage()
    # 6 段階の扉（次の右ページから問題を始めるための1枚）
    c.setFont("Sans-Bold", 34); c.drawCentredString(W / 2, H / 2 + 30, "The Puzzles")
    c.setFont("Sans", 15); c.drawCentredString(W / 2, H / 2 - 10, "120 pictures from Japan, from small to large")
    c.setFont("Sans", 12); c.drawCentredString(W / 2, H / 2 - 40, "Solutions begin after Puzzle 120.")
    c.showPage()


def puzzle_pages(c, book, page):
    sizes = {}
    i = 0
    while i < len(book):
        per = book[i]["per"]; level = book[i]["level"]
        group = [b for b in book[i:i + per] if b["level"] == level]
        c.setFont("Sans", 11); c.drawString(MARGIN, H - MARGIN - 8, level)
        n = {"puzzles10": 10, "puzzles": 15, "puzzles20": 20, "puzzles25": 25, "puzzles30": 30}[os.path.basename(os.path.dirname(group[0]["file"]))]
        c.drawRightString(W - MARGIN, H - MARGIN - 8, f"{n} x {n}")
        top, bottom = H - MARGIN - 0.3 * inch, MARGIN + 0.25 * inch
        if per == 1:
            boxes = [(MARGIN, bottom, W - 2 * MARGIN, top - bottom)]
        elif per == 2:
            hh = (top - bottom) / 2
            boxes = [(MARGIN, bottom + hh, W - 2 * MARGIN, hh), (MARGIN, bottom, W - 2 * MARGIN, hh)]
        else:
            hh, ww = (top - bottom) / 2, (W - 2 * MARGIN) / 2
            boxes = [(MARGIN + (k % 2) * ww, bottom + (1 - k // 2) * hh, ww, hh) for k in range(4)]
        for b, (bx, by, bw, bh) in zip(group, boxes):
            fs = 20 if per == 1 else 15
            c.setFont("Sans-Bold", fs); c.drawString(bx + (0 if per < 4 else 6), by + bh - fs - 2, f"Puzzle {b['no']}")
            pad = 0 if per == 1 else 8
            cell = draw_puzzle(c, b["grid"], b["no"], box=(bx + pad, by + pad, bw - 2 * pad, bh - fs - 10 - pad))
            sizes.setdefault(n, []).append(cell / inch * 25.4)
            b["page"] = page
        c.setFont("Sans", 10); c.drawCentredString(W / 2, MARGIN - 6, str(page))
        c.showPage(); page += 1; i += len(group)
    return page, sizes


def solution_pages(c, book, page):
    per, colsn, rowsn = 12, 3, 4
    top, bottom = H - MARGIN - 0.55 * inch, MARGIN + 0.2 * inch
    bw, bh = (W - 2 * MARGIN) / colsn, (top - bottom) / rowsn
    for i, b in enumerate(book):
        k = i % per
        if k == 0:
            c.setFont("Sans-Bold", 22); c.drawString(MARGIN, H - MARGIN - 14, "Solutions")
            c.setFont("Sans", 11); c.drawRightString(W - MARGIN, H - MARGIN - 10, f"Puzzles {b['no']}–{book[min(i + per, len(book)) - 1]['no']}")
        bx, by = MARGIN + (k % colsn) * bw, top - (k // colsn + 1) * bh
        draw_puzzle(c, b["grid"], b["no"], solved=True, box=(bx + 8, by + 24, bw - 16, bh - 30))
        # 題の幅は実際の書体（日本語は IPAex）で測る。以前は全部を DejaVu で測っていて、
        # 「76. Tokkuri to ochoko …」が枠を16ptはみ出し、KDPに内側の余白不足で弾かれた（2026-12-21）
        text, size = f"{b['no']}. {b['title']}", 10
        wid = lambda t, z: sum(c.stringWidth(x, "JP" if jp else "Title", z) for jp, x in title_runs(t))
        while size > 6.5 and wid(text, size) > bw - 10:
            size -= 0.5
        if wid(text, size) > bw - 10 and " (" in text:      # それでも入らなければ2行に分ける
            a, e = text.split(" (", 1)
            draw_title(c, bx + bw / 2, by + 13, a, 8)
            draw_title(c, bx + bw / 2, by + 3.5, "(" + e, 8)
        else:
            assert wid(text, size) <= bw - 10, text
            draw_title(c, bx + bw / 2, by + 9, text, size)
        if k == per - 1 or i == len(book) - 1:
            c.setFont("Sans", 10); c.drawCentredString(W / 2, MARGIN - 6, str(page))
            c.showPage(); page += 1
    return page


def back_matter(c, author):
    X = 1.1 * inch
    c.setFont("Sans-Bold", 26); c.drawCentredString(W / 2, H - 3.0 * inch, "Thank you for solving!")
    y = H - 3.7 * inch
    y = para(c, X, y, "You have just drawn 120 pictures from Japan, one square at a time. We hope a few of them made you smile.", 13)
    y = para(c, X, y - 10, "If you enjoyed this book, a short review on Amazon would mean a great deal. It helps other puzzle lovers find the book, and it helps a small publisher make the next one.", 13)
    y = para(c, X, y - 10, "Arigatō!", 13, "Title")
    c.setFont("JP", 30); c.drawCentredString(W / 2, y - 60, "ありがとう")
    c.showPage()
    c.showPage()          # 白紙（最終ページ。KDPがここにバーコード情報を刷ることがある）


def main(out, author="[PEN NAME]"):
    book = collect()
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Sans")
    c.setTitle(f"{TITLE}: {SUB}"); c.setAuthor(author)
    front_matter(c, book, author)
    page, sizes = puzzle_pages(c, book, 7)
    first_sol = page
    page = solution_pages(c, book, page)
    back_matter(c, author)
    total = page - 1 + 2
    c.save()
    with open(os.path.splitext(out)[0] + "_並び順.tsv", "w", encoding="utf-8") as f:
        f.write("番号\tページ\t段階\t題\t巡回数\t1巡目で残る割合\tファイル\n")
        for b in book:
            f.write(f"{b['no']}\t{b['page']}\t{b['level']}\t{b['title']}\t{b['diff'][0]}\t{b['diff'][1]}\t{os.path.relpath(b['file'], ROOT)}\n")
    print(f"{out}: {len(book)}問・全{total}ページ（問題は7〜{first_sol - 1}ページ、解答は{first_sol}〜{page - 1}ページ）")
    for n, v in sorted(sizes.items()):
        print(f"  {n}×{n}: {len(v)}問  マス {min(v):.1f}〜{max(v):.1f} mm  数字の高さ {min(v) * 0.52 * 0.72:.1f} mm〜")


if __name__ == "__main__":
    main(*sys.argv[1:3])
