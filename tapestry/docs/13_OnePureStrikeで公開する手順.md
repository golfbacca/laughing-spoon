# 13. OnePureStrike で公開する手順（2026-11-05 本人決定）

**決定：タペストリーは OnePureStrike で公開する。** 新しい店（StillValleyHome）は Payoneer の口座の結び付きで2週間以上止まっているため
（`docs/12`）。StillValleyHome の調査は急がず並行で続ける。

⚠ **Printify の `Publish` は Etsy で即公開。** 押したら §3 のセールまで間を空けずに進める。
⚠ **いつもの Edge（OnePureStrike のアカウント）で作業する。** InPrivate（StillValleyHome）ではない。

所要時間の目安：Printify 側 1色5分 × 4、Etsy 側 1色5分 × 4、セール5分。

---

## 0. 公開前に決まっていること

| 項目 | 内容 |
|---|---|
| 店 | OnePureStrike（ゴルフタオル9・ガーデンフラッグ5と同じ店） |
| Etsy Ads | **停止中のまま**（`garden_flag/docs/28`）。タペストリーにも広告は出ない |
| Offsite Ads | **参加中**（店全体の設定）。その経由で売れた注文だけ15%。26×36は利益$0.42、他は$7以上（下表） |
| 価格 | 定価 $35.99 / $64.99 / $92.99 / $121.99 → **30%OFF** |
| 送料 | 買い手負担（$5.59 / $6.99 / $9.29 / $9.29） |

### 30%OFF 後の利益（送料はStandard・`docs/10` §5 の実数）

| サイズ | 買い手が見る価格 | 利益（通常） | 利益（Offsite Ads 経由） |
|---|---:|---:|---:|
| 26×36 | $25.19 | $5.04 | $0.42 |
| 50×60 | $45.49 | $15.42 | $7.55 |
| 68×80 | $65.09 | $21.46 | $10.31 |
| 88×104 | $85.39 | $28.25 | $14.04 |

**サイバーセール（11/23〜12/1・40%OFF）にはタペストリーを入れない。**
40%だと 26×36 が Offsite Ads 経由で **−$2.30（赤字）** になる。

---

## 1. Printify：4色の下書きを仕上げる（1色ずつ）

```bash
start https://printify.com/app/products
```

1. 商品一覧で、タペストリーの1つ（例「Mountain Tapestry Wall Hanging, Moon and Stars…」）の**画像**を押して開く
2. 上のタブ **`Listing details`** → **Description** の中身を全部消して、その色の **`description.txt`（新版）** を貼る
   - 新版は末尾近くに **`ABOUT THE ARTWORK`**（AIの開示）がある。旧版には無い（`docs/08` §4）
   - ファイルは下のZIPの `tapestry/listing/M01_<色>/description.txt`
3. **`Mockups`** タブ：写真の四角をドラッグで並べ替えられれば、この順に：
   **寝室 → 居間 → 絵 → 寄り → サイズ → 色 → 仕様**（動かなければ §4 で Etsy 側で直す）
4. 右下の白いボタン **`Save as draft`**
5. 4色くりかえす

最新のファイル一式（説明文は新版）：

```bash
start https://github.com/golfbacca/laughing-spoon/archive/refs/heads/claude/eager-turing-ncw0ey.zip
```

## 2. Printify：公開する（4色続けて）

1色ずつ、**間を空けずに**：

1. 商品を開く → 上のタブ **`Publishing settings`**
2. 一番下 **Details to publish** の **`Tags`** に**チェックを入れる**（初期はOFF。OFFだとタグがEtsyへ送られない）
3. ⚠ **`Save as draft` は押さない**（押すと Tags のチェックが外れる）
4. 右下の黄緑のボタン **`Publish`** を押す
5. 次の色へ

**4色とも「Published」になったら、すぐ §3 へ。**

## 3. Etsy：すぐに30%OFFのセールを掛ける

```bash
start https://www.etsy.com/your/shops/me/sales-discounts
```

1. 画面中ほど「**Drive traffic and move inventory**」の右のカード **`Run a sale`** の **`Set up →`** を押す
   （「Create a sale」という表記は無かった。2026-11-06 本人の画面で確認）
2. 割引：**`Percentage off`** → **`30`**
3. 期間：**今日 〜 30日後**（Etsyの上限は30日）。終わる日をカレンダーに入れる
4. 対象：**`Select listings`**（商品を選ぶ）→ **タペストリー4つだけ**にチェック
   ⚠ 「すべての商品」にしない。タオルはセールにすると赤字になる（`garden_flag/docs/29`）
5. セール名（英字のみ）：`TAPESTRY30`
6. 保存

## 4. Etsy：1商品ずつ整える（4回）

```bash
start https://www.etsy.com/your/shops/me/tools/listings
```

商品を開いて：

| 欄 | やること |
|---|---|
| **写真** | 並びを **寝室 → 居間 → 絵 → 寄り → サイズ → 色 → 仕様** にドラッグで直す。1枚目が寝室なら検索のサムネイルはそれ |
| `Adjust thumbnails` | **触らない**（知見 §4） |
| **About this listing**（⚠ 2026-11 の画面では **`How It's Made` タブ**に名前が変わっていた） | Who made it：**`I did`**（初期値は `Another company or person` だった）（デザインは自分）／What is it：**`A finished product`**／When：**`Made to order`**。製造パートナーを聞かれたら **Printify（MWW On Demand）** を登録（AI方針・知見 §9） |
| **Category** | `Wall Hangings` の下の **`Tapestries`** があればそれ（Printifyの自動設定のままならそれでもよい） |
| **Shop section** | 新しく **`Wall Tapestries`** を作って入れる（店のページでゴルフと分かれて並ぶ） |
| **Attributes**（`Item Options` の下の方） | `Add all` のあと値を確認。素材 **Polyester**、向き **Vertical / Portrait**、部屋 **Bedroom / Living room**、色はその商品の色。**`woven` `cotton` が入っていたら消す** |
| 説明文 | 新版（ABOUT THE ARTWORK あり）になっているか目で確認 |
| タグ | 13個入っているか確認。無ければ `tags.txt` を貼る |

## 5. 確認して記録

- 4商品の Etsy のURL（スクショでよい）を送ってもらう
- セールの終わる日
- 公開日の検索順位：`mountain tapestry` / `celestial tapestry` で何ページ目か（`garden_flag/docs/27` と同じ取り方）

## メモ（2026-11-06）

セール画面の「Individual sales and offers」には **CYBER26（11/23〜12/2・40%）だけ**が予定されていた。
**ガーデンフラッグは 10/27 以降、定価 $39.99 のまま**の可能性（`garden_flag/docs/29` の「10/27 に掛け直す」が未実施）。
フラッグにも30%を掛けるなら、**別のセールで 11/22 終了**にする（同じ商品に重なるセールは掛けられないため）。本人の判断待ち。

## 実施記録（2026-11-06）

- **4色とも公開済み**（Etsy の一覧に $35.99〜$121.99・在庫 3,996 で表示）。まだショップのセクションは無し（No Section）
- **セール TAPESTRY30**：30%OFF・Everywhere・**2026/11/06〜12/06**・タペストリー4商品のみ（本人の画面で確認）
  → ⚠ **12/06 にセールが切れる。** 掛け直すか判断する日としてカレンダーに入れる
- 本人決定：**ガーデンフラッグも別のセールで 30%OFF・11/22 まで**（11/23 からの CYBER26 と重ならないように）
- セール一覧（本人のスクショ・Etsy の表示時刻のまま）：

| セール | 状態 | 割引 | 期間 | 対象 |
|---|---|---:|---|---|
| **TAPESTRY30** | Active | 30% | Nov 6 11:30 PM — **Dec 7 12:00 AM** | タペストリー4 |
| **FLAG30NOV** | Active | 30% | Nov 7 12:00 AM — **Nov 23 12:00 AM** | ガーデンフラッグ5 |
| CYBER26 | Scheduled | 40% | **Nov 23 2:00 PM** — Dec 2 2:00 PM | ガーデンフラッグ5 |

  **重なりなし。** フラッグは 11/23 の 0:00〜14:00 の14時間だけ定価に戻る（実害は小さい）。

## 「夜」の編集画面で分かったこと（2026-11-06）

編集画面の上のタブ：`Performance` / `Photo & Video` / `Item Details` / `Item Options` / `Pricing & Shipping` / **`How It's Made`** / `Legal and compliance` / `Settings`

| 項目 | 初期値（Printifyが入れた値） | 直す値 |
|---|---|---|
| 写真の順 | 寝室★ → 絵 → サイズ → 仕様 → 寄り → 色 → 居間 | 寝室★ → **居間** → 絵 → 寄り → サイズ → 色 → 仕様 |
| Category | Wall Decor | `Change` で `tapestry` を検索し、Tapestries があればそれ（無ければそのまま） |
| Tags | 13個入っている ✅ | — |
| Materials | 空（候補に Polyester） | **`+ Polyester`** |
| Framing | 空（候補に Unframed） | **`+ Unframed`** |
| Width / Height | 空（候補 26 / 104 inches） | **入れない**（サイズが4つあるため。サイズは説明文と5枚目の図に書いてある） |
| Who made it? | Another company or person | **I did**（デザインは自分・製造は Printify） |
| What is it? / When | A finished product / Made To Order ✅ | — |
| Production partners | **Printify（Wilmington, DE）登録済み** ✅ | — |
| Shop section | None | **Wall Tapestries** を作って入れる |
| Renewal | Manual（2027-03-06 に期限切れ） | **Automatic**（4か月ごと$0.20。期限切れで棚から消えるのを防ぐ）※本人判断 |
- 2026-11-06：「夜」で6つの変更（写真の順・Who made it・Shop section・Renewal・属性2つ）をまとめて `Publish changes` →
  **「There was a problem saving. Try again, or contact Etsy Support」**（汎用エラー・理由の表示なし）。
  → 一度だけ再試行。だめなら**変更を小分けにして1つずつ保存し、どれで落ちるか特定する**（知見 §1：画面に出ない制約の切り分け）
  → **再試行で通った（一時的なエラー）。** 「夜」は6つの変更とも保存済み（Shop section `Wall Tapestries` 作成済み・Renewal Automatic）。残り3色も同じ手順で。

## ✅ 公開完了（2026-11-06・本人の店ページで確認）

| 確認 | 結果 |
|---|---|
| 店の左の段 | All 18 / On sale 9 / Funny Golf Towels 9 / Golf Garden Flag 5 / **Wall Tapestries 4** |
| タペストリーの価格表示 | **$25.19**（~~$35.99~~ 30% off）← 一覧には最安サイズの価格が出る |
| フラッグの価格表示 | $27.99（~~$39.99~~ 30% off） |
| 一覧のサムネイル | 4色とも寝室の写真。正方形に切ってもタペストリー全体が入っている |

### 日程

| 日付 | やること |
|---|---|
| 11/23 | CYBER26（フラッグ40%）開始。タペストリーは入れない |
| **12/07** | **TAPESTRY30 が切れる。** 掛け直すか判断 |
| 2027-03 頃 | 自動更新（$0.20／4か月）が初めて掛かる |

### 次に見ること
- 公開1週間後（11/13ごろ）：`mountain tapestry` / `celestial tapestry` の検索で何ページ目か、Shop Stats の閲覧数
- 売れたら：レビューを依頼。実物の写真が手に入れば、AI方針への備えとして1枚目以外に加える（知見 §9）

## 公開3週間後の数字（2026-11-29・本人のスクショ）

### Etsy Shop stats（Oct 31 – Nov 29・店全体18商品）

| 項目 | 値 |
|---|---:|
| Visits | **14** |
| 商品ページの閲覧 | 21（1訪問あたり1.5） |
| Orders / Revenue / Favorites / Reviews | 0 / $0 / 0 / 0 |

| 流入元 | 訪問 |
|---|---:|
| Etsy marketing and SEO | 6 |
| Etsy app and pages | 4 |
| Direct and referral | 3（本人の確認を含む可能性） |
| **Etsy Search** | **1** |
| Etsy Ads / Social media | 0 / 0 |

商品別の閲覧（1ページ目）：フラッグ紺 7／19番ホール 4／**タペストリー夕暮れ 3**／フラッグカート 2／タオル Caution 2。他のタペストリー3色は1ページ目に無し。

### 検索順位
- **`mountain tapestry`：18ページ目まで出てこない**（そこで結果が尽きた）。1ページ48件として**約860位より下**
- 公開初日のブーストは、ガーデンフラッグのときは1ページ目だったが、タペストリーでは確認できていない（11/13 の確認を逃した）

### 読み取り
**タペストリーもゴルフタオルと同じ「検索に出ない」状態。** 18商品で Etsy 検索からの訪問が30日で1件。
商品の出来ではなく**流入**が詰まっている。`mountain tapestry` は大手の織りタペストリーで埋まっていて、レビュー0の新規出品が入る余地がない。
→ 第2弾の前に「流入をどこから作るか」を決める（案は `docs/やることリスト.md` の G）。
