# Pinterest 用ピン画像（13枚・1000×1500・縦横2:3）

作り方：`python3 zazzle_calendar/tools/make_pins.py`（`upload/` の入稿用写真を縮小して配置するだけ。写真の中身は無加工・AI不使用）

- デザイン：生成りの背景に、白いカレンダーのページ（上にリング、写真、2027年のその月の升目）。下にピンの見出しと「2027 Photo Calendar · Photographed by my father / KISO VALLEY LIGHT」
- 表紙だけ升目の代わりに「2027 WALL CALENDAR」
- 升目は日曜始まり（米国式）
- 書体：Playfair Display（見出し）、Montserrat（小さい文字）。`garden_flag/tools/fonts/`

各ピンのタイトル・説明文は `docs/02_出品文言_確定版.md` 第4章。リンクは素の商品URL：
`https://www.zazzle.com/tsumago_nakasendo_japan_four_seasons_calendar-256169120708729755`

## 追加：12か月一覧のピン（2026-11-12）
- `pin_13_overview_12months.jpg`（`tools/make_overview_pin.py`）。12か月の写真を3×4で並べ、月名を添えたもの
- タイトル：`12 Months in Tsumago, Japan: A 2027 Photo Wall Calendar of the Kiso Valley`
- 説明文：`All twelve months of our 2027 wall calendar on one page: persimmons in the snow, ice lanterns on a winter night, fallen camellias, cherry blossoms, flooded rice paddies, buckwheat flowers, lanterns after the rain, an autumn sunset, and snow on the old Nakasendo road. Every photo was taken by my father in and around our hometown, Tsumago, in Japan's Kiso Valley.`

## 追加：壁掛けイメージ・贈り物のピン（2026-11-14）
作り方：`python3 zazzle_calendar/tools/make_extra_pins.py`（壁・釘・影・升目は図形で描画。写真は無加工・AI不使用）

### `pin_14_wall_mockup.jpg`（壁に掛けたイメージ・1月のページ）
- タイトル：`Tsumago, Japan Wall Calendar 2027: Snowy Persimmons for January`
- 説明文：`Our 2027 wall calendar of Tsumago, an Edo-period post town on Japan's old Nakasendo road. Each month pairs a large photo with a clean, easy-to-read grid. January opens with persimmons under fresh snow in the Kiso Valley. Every photo was taken by my father in and around our hometown.`
- ボード：Tsumago & the Kiso Valley, Japan
- リンク：**Large** `https://www.zazzle.com/large_tsumago_nakasendo_japan_photo_wall_calendar-256579406588583693`

### `pin_15_gift.jpg`（A Gift for Japan Lovers）
- タイトル：`A Gift for Japan Lovers: 2027 Tsumago Photo Wall Calendar`
- 説明文：`Know someone who loves Japan, or who has walked the Nakasendo Trail? This 2027 wall calendar brings a year of Tsumago and the Kiso Valley to their wall: ice lanterns, cherry blossoms, lanterns after the rain, and snow on the old road. Every photo was taken by my father in our hometown.`
- ボード：Japan Travel Gift Ideas
- リンク：**Large**（同上）

## 追加：12月のピン3枚（2026-12-07）
作り方：`python3 zazzle_calendar/tools/make_dec_pins.py`（写真は無加工・AI不使用）。12/8・12/10・12/12 に1枚ずつ公開を予定

### `pin_16_sunset_2027.jpg`（9月の夕焼け＋大きな「2027」）→ リンク：Medium
- タイトル：`2027 Wall Calendar: Autumn Sunset over Japan's Kiso Valley`
- 説明文：`A violet and gold sunset over the mountains of the Kiso Valley, under the rippled autumn clouds the Japanese call iwashi-gumo, "sardine clouds." It is the September page of our 2027 photo wall calendar of Tsumago, an old post town on the Nakasendo road. Every photo was taken by my father in and around our hometown.`
- ボード：Tsumago & the Kiso Valley, Japan

### `pin_17_four_seasons.jpg`（春夏秋冬の4枚）→ リンク：Medium
- タイトル：`A Year in a Japanese Post Town: Tsumago 2027 Photo Calendar`
- 説明文：`Spring cherry blossoms, lanterns after a summer rain, a misty autumn day, and snow on the stone steps. Four seasons in Tsumago, an Edo-period post town on Japan's Nakasendo road, from our 2027 photo wall calendar. Every photo was taken by my father in our hometown in the Kiso Valley.`
- ボード：Nakasendo Trail

### `pin_18_start_2027.jpg`（1月の柿「Start the Year in Tsumago」）→ リンク：Large
- タイトル：`Start 2027 in Tsumago, Japan: Snowy Persimmons Wall Calendar`
- 説明文：`January opens with persimmons under fresh snow in the hills of Japan's Kiso Valley. Our 2027 photo wall calendar brings twelve months of Tsumago, an old post town on the Nakasendo road, to your wall. Every photo was taken by my father in our hometown.`
- ボード：Japan Travel Gift Ideas
