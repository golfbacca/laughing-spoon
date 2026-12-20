# KDP登録の手順と、商品ページの文言

2026-12-16。本文（`book/interior_v4.pdf`・96ページ）と表紙（`book/cover_v1.pdf`）は本人OK。
ここから先の**画面操作はすべて本人**。こちらはKDPの画面を見られない。

⚠ **画面の文言は、こちらの記憶と公式ヘルプから書いている。実際と違う所があるはず。**
違ったら、そこで止めてスクリーンショットを送ってもらう。推測で進めない。

## 0. 先に用意するもの

| もの | 場所 |
|---|---|
| 本文PDF | `kdp_nonogram/book/interior_v4.pdf` |
| 表紙PDF | `kdp_nonogram/book/cover_v1.pdf` |
| この文書（貼り付ける文言） | `kdp_nonogram/docs/07_KDP登録の手順と商品ページの文言.md` |

PCへの落とし方は `docs/リポジトリの落とし方.md`。

## 1. 入れる内容の一覧（決定版）

| 欄 | 入れるもの |
|---|---|
| 言語 | **英語（English）** |
| 本のタイトル | `Japan Nonogram Puzzle Book` |
| サブタイトル | `120 Picture Logic Puzzles from Kanji to Mount Fuji` |
| シリーズ・版 | 空欄 |
| 著者 | **商品ページに `Harima Seiji` と出る入れ方にする。** 名・姓の2欄に分かれているはずなので、**入れる前に画面を見せてもらって決める**（下の「著者名の注意」） |
| 内容紹介 | 下の「内容紹介」を貼る |
| 出版に関して必要な権利 | 「私は著作権者であり、出版に必要な権利を保有しています」 |
| 性的に露骨な内容 | いいえ |
| 対象年齢 | 空欄（大人向けと決めつけない。子ども向けと申告もしない） |
| 主なマーケットプレイス | **Amazon.com** |
| カテゴリー | 下の「カテゴリー」 |
| キーワード | 下の7つ |
| **低コンテンツ本のチェック** | **入れない。** KDPの公式ヘルプは、パズル本・ぬりえを「通常は低コンテンツに当たらない」側に挙げている（2026-12-16 確認） |
| ISBN | 「無料のKDP ISBNを取得」 |
| 本文の種類 | **白黒・白い用紙** |
| 判型 | **8.5 × 11 インチ（21.59 × 27.94 cm）** |
| 裁ち落とし | **裁ち落としなし**（本文は紙の端まで刷る絵が無い） |
| 表紙の仕上げ | **マット（つや消し）** をすすめる。生成りの地に合い、指紋が目立たない |
| 原稿 | `interior_v4.pdf` |
| 表紙 | 「印刷用のPDFをアップロード」で `cover_v1.pdf` |
| AI生成コンテンツ | 下の「AIの申告」 |
| 出版地域 | すべての地域（全世界の権利） |
| 価格 | **$10.99**（下の「価格」） |

### 著者名の注意

既刊の登録は `はりま せいじ`／`ハリマ セイジ`／`Harima Seiji`（本人が画面で確認）。
英語の本の画面は「名（First name）」「姓（Last name）」の2欄のはずで、Amazonは「名 姓」の順に出す。
**名=Seiji・姓=Harima と入れると、商品ページは `Seiji Harima` になり、本の中（`Harima Seiji`）と食い違う。**
どう入れるかは、実際の欄の並びを見てから決める。

### 2026-12-20 実際の画面で分かったこと（本人のスクリーンショット）

- 著者欄は左から **敬称・名・ミドルネーム・姓・称号** の5欄。Amazonは「名 姓」の順に出す
- → **名＝`Harima`、姓＝`Seiji`** と入れる（商品ページを `Harima Seiji` にして、本の中・既刊とそろえるため）。
  敬称・ミドルネーム・称号・「著者等」は空欄。⚠ 表示はこちらで確かめられない。保存後に本棚の著者名で確かめる
- **主なマーケットプレイスの初期値は `Amazon.co.jp`。`Amazon.com` に変える**（カテゴリーの選択肢がこれで変わる）
- カテゴリーのボタンは、「露骨な性的表現」の問いに答えるまで押せない
- 内容紹介の欄には「ソース」ボタンがある。HTMLはこれを押してから貼る
- 題名と副題（入力済み）、言語＝英語（選択済み）

### 2026-12-20 続き：カテゴリー・2ページ目・AIの申告（実際の画面）

**カテゴリー（選んだ3つ）** … すべて「本 › ユーモア › パズル・ゲーム」の下。
`論理・頭の体操`（Logic & Brain Teasers）・`数学ゲーム`（Math Games）・`パズル・ゲーム`（Puzzles）。
⚠ 競合がどの棚にいるかは未確認（こちらからAmazonは503）。出版後に競合の Best Sellers Rank を見て見直す。カテゴリーは出版後も変えられる

**2ページ目の初期値** … 用紙=白黒・白、裁ち落としなし、表紙=光沢なし は初期値のままで正しい。
**判型だけ初期値が 5.83×8.27 インチなので、8.5×11 インチに変える。**
「表紙にバーコードが付いています」のチェックは入れない

**AIの申告（実際の選択肢から決定）**

| 項目 | 選ぶもの |
|---|---|
| テキスト | 作品全体（最小限の編集あり、または編集なし）。道具 `Claude` |
| 画像 | 多くのAI 生成画像（最小限の編集あり、または編集なし）。道具 `Claude, Gemini` |
| 翻訳 | なし |

画像を「広範な編集あり」にしない理由：本人が手で描き直したのは120点の1割ほど。
残りは採用か、AIによる描き直し（＝人の編集ではない）。下の「5. AIの申告」の表より、こちらが正。

### 2026-12-21 プレビューアー通過・価格（実際の画面で確認）

- 印刷プレビューアー：本文を `interior_v4.pdf` に差し替えてエラー0（経緯は `docs/05` の末尾）。表紙は背・バーコード・著者名とも合格
- 価格：Amazon.com に **$10.99**。画面の表示は **印刷コスト $2.84・60%・ロイヤリティ $3.75**（計算どおり）
- 60%の条件は国ごとに違う（加・豪 $13.99、日 ¥1,000、英 £7.99、ユーロ圏 €9.99、ポーランド 40 zł、スウェーデン 110 kr）。
  $10.99 の自動換算は **全14か国で60%** になった（CA $15.85→$5.98、JP ¥1,778→¥537、UK £8.60→£3.01、AU $17.01→$4.93、EUR €10.30→€3.70）。手直し不要
- 「外部流通」は入れない（40%・$1.56）。出版後に入れられる
- **「ペーパーバック本を出版」は未押下。** 下書き保存 → 校正刷りへ

## 2. 内容紹介（Description）

KDPの上限は4,000字（HTMLタグも数える）。下は約1,500字。**タグごとそのまま貼る。**

```html
<b>Solve the grid. Reveal Japan.</b>
<p>Every puzzle in this book hides a picture from Japan. Follow the number clues, fill in the squares, and watch it appear: a lucky cat, a paper lantern, a five-story pagoda, Mount Fuji.</p>
<p>Nonograms (also called hanjie, griddlers, paint by numbers or Japanese crosswords) are picture logic puzzles. No math, no trivia, no guessing. Just clear thinking and a pencil.</p>
<b>What's inside</b>
<ul>
<li><b>120 puzzles in 5 levels.</b> Warm up with 10x10 kanji characters, then move through 15x15, 20x20 and 25x25 grids up to ten big 30x30 pictures.</li>
<li><b>No guessing, ever.</b> Every puzzle was checked by computer. Each has exactly one solution, and you can reach it by logic alone.</li>
<li><b>Learn as you solve.</b> The solutions show each picture with its Japanese name, how to say it, and what it means, for example: Chochin (paper lantern).</li>
<li><b>Real Japanese subjects.</b> Kanji, food, toys, lucky charms, festivals, animals, temples and castles: onigiri, daruma, maneki-neko, torii, koinobori, shinkansen and many more.</li>
<li><b>Easy on the eyes.</b> Large 8.5 x 11 inch pages, with one puzzle per page from level 3 up, and thick guide lines every five squares.</li>
<li><b>New to nonograms?</b> A step-by-step guide with a worked example gets you started in minutes.</li>
<li><b>All solutions included</b> at the back of the book.</li>
</ul>
<p>A relaxing challenge for puzzle lovers, and a thoughtful gift for anyone who loves Japan.</p>
<p>From first kanji to Mount Fuji, one square at a time.</p>
```

### 訳と語感

- **Solve the grid. Reveal Japan.**／マス目を解こう。日本が現れる。… 表紙の裏と同じ見出し。商品ページと本で言葉をそろえる
- **Every puzzle … Mount Fuji.**／この本のパズルには、どれも日本の絵が隠れています。数字の手がかりをたどり、マスを塗ると、絵が現れます。招き猫、ちょうちん、五重塔、富士山。
- **Nonograms (also called hanjie, griddlers, paint by numbers or Japanese crosswords) are picture logic puzzles. No math, no trivia, no guessing. Just clear thinking and a pencil.**／ノノグラム（ハンジー、グリドラー、ペイント・バイ・ナンバーズ、ジャパニーズ・クロスワードとも呼ばれます）は、絵のロジックパズルです。計算も雑学も当てずっぽうも要りません。要るのは、すっきりした頭と鉛筆だけ。
  … 別名を並べるのは、**別の名前で検索する人にも見つけてもらうため**。「No ◯◯, no ◯◯, no ◯◯.」と3つ重ねてから「Just …」で落とすのは英語の広告の定番のリズム
  ⚠ **「Picross」は任天堂の米国商標なので入れていない**（11月に確認）
- **120 puzzles in 5 levels.**／120問・5段階。10×10の漢字で肩ならしをして、15×15・20×20・25×25と進み、最後は30×30の大きな絵が10点。
- **No guessing, ever.**／当てずっぽうは一切なし。全問をコンピュータで検査しました。どれも答えは1つで、論理だけでたどり着けます。
- **Learn as you solve.**／解きながら覚える。解答には、絵ごとに日本語の名前・読み方・意味が付きます。例：Chochin（ちょうちん）。
  … 商品ページでは長音記号（ō）と漢字を使わず `Chochin` と書いた。Amazonの画面で文字化けする恐れを避けるため
- **Real Japanese subjects.**／本物の日本の題材。漢字、食べ物、おもちゃ、縁起物、祭り、生きもの、寺や城。おにぎり、だるま、招き猫、鳥居、こいのぼり、新幹線など多数。
  … 日本語の単語をそのまま並べるのは、日本好きの人がその語で検索するから
- **Easy on the eyes.**／目にやさしい。大きな8.5×11インチのページ。レベル3からは1ページに1問。5マスごとに太い目安の線。
  … ⚠ 「large print（大活字）」とは書いていない。KDPの大活字は本文16ポイント以上という決まりがあり、数字が小さいこの本は当たらない
- **New to nonograms?**／ノノグラムは初めて？ 例題つきの手順の説明で、数分で始められます。
- **All solutions included**／解答はすべて巻末に。
- **A relaxing challenge for puzzle lovers, and a thoughtful gift for anyone who loves Japan.**／パズル好きには心地よい手ごたえを。日本が好きな人には気の利いた贈り物を。
  … 「gift」は検索でも強い語。自分用と贈り物の両方の買い手を拾う
- **From first kanji to Mount Fuji, one square at a time.**／最初の漢字から富士山まで、1マスずつ。

## 3. キーワード（7つ）

題名・副題にある語（Japan, Nonogram, Puzzle Book, Picture Logic, Kanji, Mount Fuji）は自動で検索に掛かるので、**ここには別の語を入れる。**

| # | 入れる語 | 訳・ねらい |
|---|---|---|
| 1 | `hanjie griddlers paint by numbers logic puzzles` | ノノグラムの別名3つ。別名で探す人を拾う |
| 2 | `japanese crossword picture puzzles for adults` | 「ジャパニーズ・クロスワード」も別名。大人向け |
| 3 | `pixel art logic puzzles easy to hard` | ドット絵のロジックパズル・やさしい〜難しい |
| 4 | `brain games for adults teens seniors` | 脳トレ。年代を広く |
| 5 | `japanese culture gift for japan lovers` | 日本文化・日本好きへの贈り物 |
| 6 | `learn japanese words kanji activity book` | 日本語の単語を覚える・アクティビティブック |
| 7 | `relaxing puzzle book travel stocking stuffer` | くつろぎ・旅行用・ちょっとした贈り物（stocking stuffer＝クリスマスの靴下に入れる小さな贈り物） |

⚠ `Picross` は入れない（商標）。`large print` も入れない（上の理由）。

## 4. カテゴリー（3つまで）

画面で選ぶ形なので、**実際に出る選択肢を見てから決める。** 目安は次の3つ。無ければ近いものを。

1. Games & Activities（または Humor & Entertainment › Puzzles & Games）› **Logic & Brain Teasers**
2. 同 › **Puzzles**（一般のパズル）
3. Crafts, Hobbies & Home 系、または Travel › Asia › **Japan** 系のうち、「日本の文化」に当たるもの

カテゴリーの画面はスクリーンショットをもらえれば、こちらで選ぶ。

## 5. AIの申告

KDPの決まり：**AIの道具が中身そのものを作ったら、あとでどれだけ直しても「AI生成」**（2026-12-16 公式ヘルプで再確認）。
この本は、文章も絵もAIが作っている。**正直に「はい」と答える。** 申告は買い手には表示されない。

| 問い | 答え |
|---|---|
| AI生成コンテンツを含みますか | **はい** |
| テキスト | **AI生成**。選択肢があれば「作品全体・最小限の編集」に近いもの。道具：`Claude` |
| 画像（表紙と本文の絵） | **AI生成**。選択肢があれば「多数のAI生成画像・大幅な編集あり」に近いもの（本人が1点ずつ採否を決め、多くを直した）。道具：`Claude`、`Gemini` |
| 翻訳 | なし |

選択肢の文言が分からなければ、スクリーンショットを送ってもらう。

## 6. 価格

| 項目 | 値 |
|---|---|
| 定価 | **$10.99** |
| 印刷費（96ページ・白黒・大判） | $2.84（11月に確認した値。**画面に出る数字で確かめる**） |
| ロイヤリティ率 | 60%（$9.99以上） |
| 1冊のロイヤリティ | 10.99 × 0.6 − 2.84 ＝ **$3.75** |

競合の中心は$9.99〜$15.99。最初は$10.99で出し、レビューが付いてから上げるかを考える。
ほかの国の価格は、画面が自動で出す換算のままでよい。

## 7. 画面の手順（おおまかな流れ）

**各段で画面が違ったら止めて、スクリーンショットを送る。**

1. KDPにログインする（本人）

```bash
https://kdp.amazon.co.jp/ja_JP/bookshelf
```

2. 本棚の上のほうにある黄色いボタン「**＋ 作成**」を押す
3. 「**ペーパーバック**」の枠の中のボタン「**ペーパーバックを作成**」を押す
4. 【1ページ目：ペーパーバックの詳細】上の表の「言語」〜「キーワード」を上から順に入れる。**著者欄とカテゴリーの所で、いったんスクリーンショットを送る**
5. いちばん下の黄色いボタン「**保存して続行**」を押す
6. 【2ページ目：ペーパーバックのコンテンツ】ISBN → 印刷オプション → 原稿 → 表紙 → AIの申告 の順に入れる
7. 「**プレビューアーを起動**」を押す。**全ページを見て、絵や数字が枠からはみ出していないか確かめる。** 警告が出たら、その画面を送る
8. プレビューで「**承認**」を押し、「**保存して続行**」を押す
9. 【3ページ目：ペーパーバックの権利と価格設定】出版地域と価格を入れる
10. **ここで止まる。**「ペーパーバックを出版」は押さない

### 出版ボタンを押す前に

- **校正刷りを1冊取り寄せる**ことを強くすすめる（3ページ目の「校正刷りを依頼」）。色、背のずれ、30×30の数字（高さ2.1mm）が紙で読めるかは、実物でしか分からない
- 校正刷りは日本へも送れるが、送料と日数がかかる。支払いは本人
- 審査は、パズル本・ぬりえは3〜4週間かかることがあるとKDPが書いている

## 出どころ

- 低コンテンツ本の定義：KDPヘルプ `kdp.amazon.com/en_US/help/topic/GGE5T76TWKA85DJM`
- AI生成の定義と申告：KDPヘルプ `kdp.amazon.com/en_US/help/topic/G200672390`
- 内容紹介の字数とHTML：KDPヘルプ `kdp.amazon.com/en_US/help/topic/G201189630`
