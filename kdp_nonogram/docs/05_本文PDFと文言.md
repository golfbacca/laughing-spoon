# 本文PDF（中身）と、本に入れた英語の文言

2026-12-16。120問がそろったので、本の中身を1冊ぶん組んだ。

## できたもの

| もの | 場所 |
|---|---|
| 本文PDF（第3版・96ページ。ペンネーム入り） | `book/interior_v4.pdf` |
| 並び順の表（番号・ページ・題・難しさ） | `book/interior_v4_並び順.tsv` |
| 作る道具 | `tools/build_book.py` |

作り直すとき：

```bash
cd kdp_nonogram && python3 tools/build_book.py book/interior_v4.pdf "Harima Seiji"
```

ペンネームを省くと `[PEN NAME]` と入る。日本語の書体が要るので、新しい環境では先に
`apt-get install -y fonts-ipaexfont-gothic`。

## 実測

| 項目 | 値 |
|---|---|
| 判型 | 8.5×11インチ（612×792pt） |
| ページ数 | **96**（108以内。印刷費 $2.84 の範囲） |
| 書体 | 4種すべて埋め込み済み（`pdffonts` で emb=yes）。Liberation Sans／DejaVu Sans／IPAexゴシック |
| 余白 | 4辺とも0.45インチ（KDPの下限は内側0.375・外側0.25） |
| 10×10（4問/ページ） | マス 6.3〜9.2mm・数字の高さ 2.3mm〜 |
| 15×15（2問/ページ） | マス 5.9〜6.8mm・数字の高さ 2.2mm〜 |
| 20×20（1問/ページ） | マス 7.5〜9.4mm・数字の高さ 2.8mm〜 |
| 25×25（1問/ページ） | マス 6.4〜7.2mm・数字の高さ 2.4mm〜 |
| 30×30（1問/ページ） | マス 5.6〜6.2mm・数字の高さ 2.1mm〜 |

いちばん小さい数字は30×30の2.1mm。これは本人が11月に「A4ならぎりぎりOK」と言った大きさと同じ。
15×15を2問/ページにした数字（2.2mm）はそれより少し大きい。

## ページの組み

| ページ | 中身 |
|---|---|
| 1 | 扉（題名・副題・富士山の絵・ペンネーム） |
| 2 | 著作権表示 |
| 3 | Welcome（この本について・5段階の表） |
| 4〜5 | 解き方（5×5のハートを3手順で解く例）とコツ |
| 6 | 「The Puzzles」の中扉 |
| 7〜14 | Level 1 漢字 10×10（問1〜32） |
| 15〜32 | Level 2 15×15（問33〜68） |
| 33〜60 | Level 3 20×20（問69〜96） |
| 61〜74 | Level 4 25×25（問97〜110） |
| 75〜84 | Level 5 30×30（問111〜120） |
| 85〜94 | 解答（1ページ12問。題は `ローマ字 日本語 (英語)`） |
| 95 | お礼とレビューのお願い |
| 96 | 白紙 |

## 並び順の決め方

- **漢字（10×10）はファイル番号の順のまま**（山・川・日・月…と、もともとやさしい字から並べてある）
- **ほかは大きさごとに「やさしい順」。** 難しさは機械で測った：
  「全部の行と列を1回ずつ見る」を何巡すれば解けるか（巡回数）。同じ巡回数なら、1巡目で決まるマスが多いほうを先に
- 巡回数の幅：15×15は2〜8、20×20は2〜7、25×25は3〜10、30×30は3〜9
- 15×15のフォルダには正方形でない絵が3つある（新幹線15×9・扇子15×10・おにぎり15×13）。そのまま載せている

## 本人が決めたこと（2026-12-16）

| 項目 | 決定 |
|---|---|
| **ペンネーム** | **はりま せいじ**。本には英語で **`Harima Seiji`**（姓→名の順。既刊のKDP登録と同じつづり）と入れた。これまで使った名義は「司 誠」と「はりま せいじ」。**次のぬりえも「はりま せいじ」で出す予定**なので、そろえる |
| 並び順 | この決め方でOK |
| PDFの見た目・文言 | OK |

**既刊の登録を本人が画面で確認した（2026-12-16・KDPの電子書籍「詳細を編集」の著者欄）：`はりま せいじ`／`ハリマ セイジ`／`Harima Seiji`。** ローマ字は姓→名の順だったので、本の中もそれにそろえた（最初は `Seiji Harima` で組んだが、作り直した）。

⚠ **KDPの著者名は、既刊と1文字でも違うと別の著者として扱われる。** 英語の本の登録画面は著者欄が「名（First name）」「姓（Last name）」に分かれているはずで、Amazonは「名 姓」の順に並べて出す。**商品ページに `Harima Seiji` と出るように入れる方法は、登録の手順書を作るときに画面を見て決める**（こちらからKDPの画面は見えないので、本人のスクリーンショットで確かめる）。

## 本に入れた英語の文言と日本語訳

### 扉（1ページ）

> Japan Nonogram Puzzle Book
> 120 Picture Logic Puzzles from Kanji to Mount Fuji

題名と副題。11/21に決めたA案のまま。

### 著作権表示（2ページ）

> Copyright © 2026 Harima Seiji. All rights reserved.
> No part of this book may be reproduced, stored, or shared in any form without written permission from the publisher, except for brief quotations in a review. You may photocopy puzzle pages for your own personal use.
> All 120 puzzles were checked by computer: each one has exactly one solution and can be finished by logic alone, with no guessing.
> First edition, 2026

訳：著作権 © 2026 Harima Seiji。無断転載を禁じます。書評での短い引用を除き、発行者の書面の許可なく、
本書のどの部分も複製・保存・共有できません。ご自身で使うために問題ページをコピーするのは構いません。
120問はすべてコンピュータで検査しました。どの問題も答えは1つだけで、当てずっぽうなしに論理だけで解き切れます。
初版 2026年。

語感：「自分用のコピーは可」は、パズル本の定番の一文。書き込んで失敗した人が安心する。
「checked by computer」は品質の約束で、レビューで「解けない問題があった」と書かれるのを防ぐ狙い。

### Welcome（3ページ）

> Every puzzle in this book hides a small picture from Japan. Fill in the right squares and it appears: a kanji character, a rice ball, a lucky cat, a temple pagoda, Mount Fuji.
> The book starts small and grows with you. There are five levels:
> （5段階の表）
> No guessing, ever. Every puzzle has exactly one solution, and you can reach it with logic alone. If you feel stuck, there is always a row or column that tells you something new.
> Learn a little Japanese. The solutions at the back show each picture with its name in Japanese, how to say it, and what it means, like this: Chōchin 提灯 (paper lantern)
> New to nonograms? The next two pages show you how they work. If you already know, turn to Puzzle 1 and enjoy.

訳：この本のパズルには、どれも日本の小さな絵が隠れています。正しいマスを塗ると現れます。
漢字、おにぎり、招き猫、寺の塔、富士山。
この本は小さいところから始まり、あなたと一緒に大きくなります。段階は5つです。
当てずっぽうは一切なし。どの問題も答えは1つで、論理だけでたどり着けます。行き詰まったと感じても、
新しいことを教えてくれる行か列が必ずあります。
日本語も少し覚えられます。巻末の解答には、絵の名前を日本語と読み方と意味で載せています。たとえば「Chōchin 提灯 (paper lantern)」。
ノノグラムは初めてですか。次の2ページで仕組みを説明します。もう知っている方は、問1へどうぞ。

語感：「grows with you」は「あなたの上達に合わせて育つ」という温かい言い方。「No guessing, ever.」は短く言い切って約束の強さを出す。

5段階の表：Warm-up Kanji（準備運動・漢字）／Easy（やさしい）／Medium（ふつう）／Hard（むずかしい）／Expert（上級）。
説明は Kanji characters（漢字）／Food, toys, everyday things（食べ物・おもちゃ・身の回りの物）／
Lucky charms and animals（縁起物と生きもの）／Buildings and scenes（建物と情景）／The big pictures（大きな絵）。

### 解き方（4〜5ページ）

> A nonogram is a grid with numbers beside each row and above each column. The numbers tell you which squares to fill in.
> • Each number is a block. A 3 means three filled squares in a row, side by side.
> • Blocks keep their order. "1 3" means a block of one, then a block of three, from left to right (or from top to bottom in a column).
> • Blocks never touch. There is at least one empty square between two blocks in the same line.
> • 0 means empty. No squares are filled in that line.

訳：ノノグラムは、行の横と列の上に数字が付いたマス目です。数字は、どのマスを塗るかを教えてくれます。
・数字1つが、ひとかたまり。3は、塗ったマスが3つ続いて並ぶという意味です。
・かたまりの順番は変わりません。「1 3」は、左から（列なら上から）1マスのかたまり、次に3マスのかたまりです。
・かたまり同士はくっつきません。同じ行・列の2つのかたまりの間には、空きマスが1つ以上あります。
・0は空っぽ。その行・列には塗るマスがありません。

> Step 1: Start with the biggest numbers. Rows 2 and 3 say 5. The row is only five squares wide, so a block of five fills it completely. Fill in both rows.
> Step 2: Let the rows and columns help each other. The first column says 2, and it already has two filled squares. It is finished, so every other square in that column must be empty. Mark those with a small X so you remember. The last column is the same. Columns 2, 3 and 4 say 4. Each already has two filled squares in the middle. A block of four that covers them must also reach row 4 or row 1. Look at row 4: it says 3, and its two ends are now marked X, so its three middle squares are filled.
> Step 3: Finish what is left. Columns 2 and 4 now have three filled squares and need four. The only free square next to the block is in row 1, so fill it. Row 1 says "1 1", and that is exactly what it has, so its middle square is empty. Column 3 also needs one more. Row 1 is taken, so the block grows down into row 5. Row 5 says 1, so everything else in it is empty. Done!

訳：手順1 いちばん大きい数字から。2行目と3行目は5です。行は5マスしかないので、5のかたまりで全部埋まります。2行とも塗ります。
手順2 行と列に助け合わせる。1列目は2で、もう2マス塗れています。これで完成なので、その列の残りは全部空きです。
忘れないよう小さな×を付けます。最後の列も同じ。2・3・4列目は4です。どれも真ん中の2マスが塗れています。
それを含む4のかたまりは、4行目か1行目まで届くはずです。4行目を見ると3で、両端はいま×になったので、真ん中の3マスが塗れます。
手順3 残りを仕上げる。2列目と4列目は3マス塗れていて、4マス要ります。かたまりの隣で空いているのは1行目だけなので、そこを塗ります。
1行目は「1 1」で、ちょうどそのとおりになったので、真ん中は空きです。3列目もあと1つ要ります。1行目は埋まっているので、
かたまりは下の5行目へ伸びます。5行目は1なので、ほかは全部空き。できあがり！

コツ（Tips）6つの訳：
1. 鉛筆を使う。最後に絵が見やすいよう、マスはしっかり塗る
2. 空きと分かったマスには×か点を付ける。どこが空きかを知ることが、パズルの半分
3. 太い線は5マスごと。数えるのに使う
4. 大きい数字から。数字が行の長さの半分を超えていれば、かたまりがどこにあっても真ん中のマスは必ず塗れる
5. 何か変えたら、そこを横切る行・列をもう一度見る。新しい1マスが次を開くことが多い
6. 当てずっぽうはしない。ある行で何も分からなければ、別の行へ。解答を見るのは終わってから

### 中扉（6ページ）

> The Puzzles / 120 pictures from Japan, from small to large / Solutions begin after Puzzle 120.

訳：問題／日本の絵120点、小さいものから大きいものへ／解答は問120のあとから。

### お礼（95ページ）

> Thank you for solving!
> You have just drawn 120 pictures from Japan, one square at a time. We hope a few of them made you smile.
> If you enjoyed this book, a short review on Amazon would mean a great deal. It helps other puzzle lovers find the book, and it helps a small publisher make the next one.
> Arigatō! ありがとう

訳：解いてくださってありがとう！ あなたはいま、日本の絵を120点、1マスずつ描き上げました。そのうちいくつかで、
くすっと笑ってもらえたならうれしいです。この本を楽しんでいただけたら、Amazonに短いレビューを書いてもらえると
とても助かります。ほかのパズル好きがこの本を見つけやすくなり、小さな出版元が次の本を作る力になります。ありがとう！

語感：「would mean a great deal」は押しつけずに「とてもありがたい」と伝える丁寧な言い方。
「a small publisher」で個人が作っていることをにおわせ、応援したい気持ちを引き出す。
⚠ Amazonの決まりで、**レビューを頼むのは可。高評価を頼む・見返りを渡すのは不可。** この文は「レビューを」としか言っていない。

## まだやっていないこと

- 表紙（表1・背・表4。96ページ・白い紙なら背幅は 96×0.002252＝0.216インチ。KDPの表紙計算機で確かめる）
- KDPへの登録の手順書（操作は本人。AI生成の申告の答え方を含む）
- 商品説明文・キーワード・カテゴリ
- 紙に刷った実物での確認（KDPの校正刷り）

## 2026-12-21 第4版（KDPのプレビューアーのエラーを直した）

KDPの印刷プレビューアーが **91ページで「内側マージンが不十分」** のエラーを出した
（96ページの本は内側 0.375インチ＝27pt 以上、外側と上下は 0.25インチ＝18pt 以上が必要）。

- 原因：解答の題名の幅を、日本語の部分まで欧文の書体（DejaVu）で測っていた。
  いちばん長い `76. Tokkuri to ochoko とっくりとおちょこ (sake flask and cup)` が枠を約16ptはみ出し、
  内側の余白が24ptになっていた（実測）
- 直し：実際の書体で測る。最小の大きさでも入らない題は2行に分ける（76番だけが該当）
- 実測（全96ページ・144dpiで描いて測定）：最小の余白は 内31.5／外31.5／上30.0／下26.5 pt。**下限割れは0ページ**
- ページ数は96のまま。**表紙（`cover_v1.pdf`）は作り直し不要**
- プレビューアーで確認できたこと：表紙の背の位置は合っている、バーコードは白い箱に収まる、著者名は `Harima Seiji` と出る

教訓：**余白は「設定値」ではなく、描いたあとの絵を測って確かめる。** `interior_v3` は測らずに出した。
