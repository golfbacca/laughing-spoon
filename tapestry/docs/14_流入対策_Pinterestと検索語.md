# 14. 流入対策：Pinterest と検索語の見直し（2026-11-29 本人決定）

公開3週間で Etsy 検索からの訪問が1件、`mountain tapestry` で18ページ目まで出ない（`docs/13` 末尾）。
**本人決定：無料の2つ（G1 Pinterest・G2 検索語）をやる。**（`docs/やることリスト.md` の G）

---

## G1. Pinterest

### 画像（作成済み・1000×1500 の縦長）

`python3 tapestry/tools/make_pins.py` → `tapestry/pins/`

| ファイル | 中身 | リンク先 |
|---|---|---|
| `pin_4colors.jpg` | 4色の一覧＋「Mountain Tapestry in 4 Colors」 | 「夜」の商品（全色のリンクが説明文にある） |
| `pin_<色>_bedroom.jpg` ×4 | 寝室のベッドの上 | その色の商品 |
| `pin_<色>_living.jpg` ×4 | 居間のソファの上 | その色の商品 |

計9枚。**1日1〜2枚ずつ予約投稿**（カレンダーと同じ。まとめて出すと Pinterest にスパム扱いされやすい・一般論）。

### どのプロフィールに出すか（本人判断）

| 案 | 中身 |
|---|---|
| **A（推奨）** | 同じ Pinterest のログインで**プロフィールを1つ追加**（ビジネスは1ログインで複数持てる）。名前は店に合わせる |
| B | カレンダーの `Kiso Valley Light` に相乗り。手間は最小だが、日本の写真のブランドに山の絵が混ざる |

### ボード

| ボード名 | 日本語 | 入れるピン |
|---|---|---|
| `Mountain Tapestry Wall Decor` | 山のタペストリーの壁飾り | 9枚すべて |
| `Boho Bedroom Wall Ideas` | ボーホー寝室の壁のアイデア | 寝室の4枚 |

ボード名は**人が Pinterest で検索する言い方**にする（Pinterest はボード名もピンの検索に使う）。

### ピンの文言（英語・コピーして使う）

**タイトル**（100字以内）と**説明文**。説明文の最後の1文は共通。

#### 4色の一覧
- タイトル：`Minimalist Mountain Tapestry in 4 Colors – Boho Wall Hanging for Bedroom`
- 説明文：
```
Layered mountains under a sun or crescent moon, in four calm color palettes: Dawn Pink, Desert Dusk, Moonlit Night and Sage Forest. A large printed wall tapestry for a bedroom, living room or dorm. Four sizes up to 88 x 104 inches.
```
> 太陽か三日月の下に重なる山並みを、落ち着いた4つの色で。寝室・居間・寮に。4サイズ（最大88×104インチ）。

#### 夜（Moonlit Night）
- タイトル：`Moon and Mountains Tapestry – Navy Night Sky Wall Hanging for Bedroom`
- 説明文：
```
A crescent moon and a sky full of stars over layered navy mountains. A calm, minimalist celestial wall hanging for a bedroom or dorm room. Printed tapestry in four sizes.
```
> 紺色の山並みの上に三日月と満天の星。寝室や寮に合う、静かでミニマルな天体の壁掛け。

#### 夕暮れ（Desert Dusk）
- タイトル：`Boho Sunset Mountain Tapestry – Terracotta Desert Wall Hanging`
- 説明文：
```
A glowing desert sun over layered mountains in warm terracotta tones. A boho wall hanging that adds warmth to a living room or bedroom. Printed tapestry in four sizes.
```
> 暖かいテラコッタ色の山並みに沈む砂漠の太陽。居間や寝室に温かみを足すボーホーな壁掛け。

#### 夜明け（Dawn Pink）
- タイトル：`Pink Sunrise Mountain Tapestry – Pastel Boho Wall Hanging for Bedroom`
- 説明文：
```
Soft pink sunrise over layered mountains in gentle pastel tones. A dreamy boho wall hanging for a bedroom or nursery-style room. Printed tapestry in four sizes.
```
> やわらかなピンクの日の出と、パステル調の山並み。寝室に合う、夢見心地のボーホーな壁掛け。

#### 森（Sage Forest）
- タイトル：`Sage Green Mountain Tapestry – Minimalist Sun Wall Hanging`
- 説明文：
```
A golden sun over layered mountains in calm sage green tones. A minimalist nature wall hanging for a bedroom, living room or home office. Printed tapestry in four sizes.
```
> 落ち着いたセージグリーンの山並みに金色の太陽。寝室・居間・書斎に合うミニマルな自然の壁掛け。

**語の選び方**：Pinterest は検索エンジンなので、**タイトルの頭に検索される語**（Moon and Mountains / Boho Sunset / Pink Sunrise / Sage Green）を置いた。
`wall hanging` と `bedroom` はどのピンにも入れる（Etsy のオートコンプリートで最も強かった語・`docs/03`）。

### 注意
- リンクは**素の商品URL**（`etsy.com/listing/数字/...` の `?` より前）。夜は `https://www.etsy.com/listing/4611246256`
- **AI ラベルはオフ**にしない判断も可：Etsy の AI 方針（知見 §9）に合わせ、Pinterest でも聞かれたら正直に答える
  （ピン作成画面の「AI で作成・変更」の扱いは本人の画面で確認）

---

## G2. 検索語の見直し（競合の少ない長い語に寄せる）

`mountain tapestry` は大手の織りタペストリーで埋まっている（`docs/05`）。
**2〜4語の、より具体的な語**なら、上位の顔ぶれが変わり、レビュー0でも入る余地がある（可能性。確かめる）。

### 本人に見てもらうこと（1語1分）

Etsy の検索窓に下の語を**打つだけ**（Enter 前）で、**下に出る候補をスクショ**。出なければ「無し」と書く。
候補に出た語だけ、Enter を押して**1ページ目に自分の商品があるか**も見る。

| 色 | 確かめる語 |
|---|---|
| 夜 | `moon mountain tapestry` / `night sky tapestry` / `crescent moon tapestry` / `navy mountain tapestry` |
| 夕暮れ | `sunset mountain tapestry` / `desert sunset tapestry` / `terracotta tapestry` |
| 夜明け | `pink mountain tapestry` / `pink sunrise tapestry` / `pastel mountain tapestry` |
| 森 | `sage green tapestry` / `green mountain tapestry` / `sage mountain tapestry` |
| 共通 | `minimalist mountain tapestry` / `boho mountain tapestry` / `mountain wall hanging` |

結果を見て、**候補に出る（＝検索されている）が、上位に織りの大手が少ない語**を、各色のタイトルの先頭とタグに入れ替える。
（今のタイトルは全色 `Mountain Tapestry Wall Hanging,` で始まり、4商品が同じ語で自分同士も食い合っている）

## G2 の結果（2026-11-29・本人のスクショ 1回目）

候補の欄の1行目は**打った語そのもの**が出るだけ（薄い字）。2行目以降の「続き」が出る語＝よく検索されている語。

| 打った語 | 出た続き | 判定 |
|---|---|---|
| **`night sky tapestry`** | **wall hanging / large / for wall** / crochet pattern | **◎ 強い。** しかも `large` `wall hanging` が続く＝大判の壁掛けを探している人 |
| `moon mountain tapestry` | なし | △ 検索は少ない |
| `crescent moon tapestry` | crochet pattern（編み物の図案） | ✕ 編み物を探す人の語 |
| `desert sunset tapestry` | なし | △ |
| `sunset mauntain tapestry` | （**綴り違い** mauntain のため無効） | 打ち直し |

→ **「夜」のタイトルの先頭を `Night Sky Tapestry Wall Hanging` に変える。** タグにも `night sky tapestry`・`large tapestry` を残す。
残り：`sunset mountain tapestry`（正しい綴り）/ `pink mountain tapestry` / `sage green tapestry` / `green mountain tapestry` / `minimalist mountain tapestry` / `boho mountain tapestry`

## G1：プロフィールは A（本人決定・2026-11-29）
同じ Pinterest ログインに、**Etsy の店（OnePureStrike）用のビジネスプロフィールを追加**する。カレンダーの Kiso Valley Light とは分ける。

## G2 の結果（2回目・2026-11-29）

| 打った語 | 出た続き | 判定 |
|---|---|---|
| **`sage green tapestry`** | **hanging** / blanket / fabric / pillow | **◎ 強い**（`hanging`＝壁掛け） |
| `pink mountain tapestry` | なし | △ |
| `sunset mountain tapestry` | なし | △ |
| `green mountain tapestry` | なし | △ |
| `pink sunrise tapestry` | **打った語の行すら出ない** | ✕ |

**まとめ：色＋「mountain」の組み合わせは、どれも検索されていない。** 強いのは `night sky tapestry` と `sage green tapestry`（＋`docs/03` の `boho tapestry` `celestial tapestry`）。
→ 「山」は主役の語から外し、**色や雰囲気の語を先頭に**する。

### 改訂したタイトル（`listing/M01_<色>/title.txt`・`tags.txt` を更新済み）

| 色 | 新しいタイトル | 訳 |
|---|---|---|
| 夜 | `Night Sky Tapestry Wall Hanging, Large Moon and Mountains Tapestry, Celestial Boho Wall Art, Navy Bedroom Decor, Dorm Wall Decor` | 夜空のタペストリー 壁掛け／大判の月と山のタペストリー／天体のボーホー壁飾り／紺の寝室の飾り／寮の壁飾り |
| 森 | `Sage Green Tapestry Hanging, Large Mountain Wall Hanging, Minimalist Sun Tapestry, Boho Nature Wall Art, Green Bedroom Decor` | セージグリーンのタペストリー 壁掛け／大判の山の壁掛け／ミニマルな太陽のタペストリー／ボーホーな自然の壁飾り／緑の寝室の飾り |

夕暮れ・夜明けは追加の確認待ち：`boho sunset tapestry` / `pink tapestry` / `boho sun tapestry`
- 追加：`minimalist mountain tapestry`・`boho mountain tapestry` も**続きなし**（打った語のみ）。「mountain」を含む組み合わせは全滅
- Pinterest：`アカウントを追加する` 画面（既存のアカウント／新しい個人アカウント／**ビジネスアカウント（無料）を作成する**）→ 右を選ぶ（2026-11-29）

## G2 の結果（3回目）と、4色のタイトル確定（2026-11-29）

| 打った語 | 出た続き | 判定 |
|---|---|---|
| **`pink tapestry`** | **wall art / wall hanging** / hanging ほか | **◎ 強い** |
| `boho sunset tapestry` | なし | △ |

| 色 | タイトルの先頭（検索で強かった語） |
|---|---|
| 夜 | `Night Sky Tapestry Wall Hanging` |
| 森 | `Sage Green Tapestry Hanging` |
| 夜明け | `Pink Tapestry Wall Hanging` |
| 夕暮れ | `Boho Tapestry Wall Hanging`（`boho tapestry` は `docs/03` で強かった。夕暮れ固有の強い語は見つからず） |

4色とも先頭の語が違う＝**自分の商品同士で食い合わない。** `title.txt` / `tags.txt` 更新済み（検査OK）。Etsy への反映は本人がまとめて。
- 2026-11-29：Pinterest のビジネスアカウントを**別の Gmail で新規作成**（stillvalleyhome のアドレスは使用済みだったため）。Kiso Valley Light とはログイン切り替えで行き来する
