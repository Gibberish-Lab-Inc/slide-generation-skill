---
name: make-template
description: お手本のスライド（画像、PDF、PowerPoint、既存のデッキ）から、スキル make-slide が使うテンプレートを templates/<名前>/ に作り、一覧に登録する。「この画像に合わせてテンプレートを作って」「自社の見た目のテンプレートを足して」「テンプレートを登録して」と頼まれたときに使う。
---

# テンプレートを作って登録する

お手本のスライドから見た目を読み取り、`templates/<名前>/` に make-slide が使う5つのもの（TEMPLATE.md、style.txt、reference/、base.html、assets/）をそろえる。最後に一覧に登録する。

見本は `templates/navy-mincho/`。ファイルの役割と書き方はこれに合わせる。

## 0. 受け取るものを確かめる

- お手本：PNG か JPG の画像が一番よい。構成の違うスライドを4〜10枚。表紙、本文、図、グラフ、まとめが混ざっていると、案の幅が出る
- PDF なら `pdftoppm -png -r 100 お手本.pdf sources/template-src/page` で画像にする。PowerPoint や Keynote なら `soffice --headless --convert-to pdf` で PDF にしてから同じようにする。どちらのコマンドもなければ、PNG に書き出して置いてもらう
- テンプレートの名前：英小文字とハイフン（`acme-blue` など）。決まっていなければ、見た目から2語で案を出す
- ロゴや社名を入れるか。入れるなら画像ファイルを受け取り、`assets/` に置く
- 他社のテンプレートや有料の素材をそのまま写さない。依頼者が使ってよいお手本かどうかが分からなければ確かめる

お手本の元ファイルは `sources/template-src/` に置き、テンプレートのフォルダには入れない。

## 1. 見た目を読み取る

お手本の画像をすべて開き、次を表にまとめる。値は画像から読み、推測で決めた値はそう書く。

- 色：背景、文字、主色（帯や枠）、強調、補足、比べる側の灰。16進で。主な色は5〜6色までに絞る
- 書体：見出しと本文の種類（明朝、ゴシック、手書き風など）と太さ。Google Fonts で近いものを選ぶ（日本語なら Noto Serif JP、Noto Sans JP、Zen Kaku Gothic New、M PLUS 1p など）
- 余白：左右と上下の余白、見出しの位置と大きさ（1920×1080 に置き直した px で）
- 部品：帯、カード、札、枠線の太さと角の丸み、矢印、アイコンの線の太さ、ページ番号、出典の位置
- 構成：お手本1枚ごとの構成（中央に一言、左右の比較、図と帯、など）

## 2. ファイルを作る

1. `templates/navy-mincho/` を `templates/<名前>/` に写す
2. `reference/` を空にして、お手本の画像を `slide1.png` から順に置く。16:9 でなければ、上下か左右を白で足して 16:9 にする（切り取らない）
3. `base.html`：`:root` の色、書体の `<link>`、部品の CSS をお手本に合わせて直す。デッキの仕組み（ページ送り、印刷、`?shot=N`）の部分は触らない。使わない部品は消し、お手本にある部品は足す
4. `base.html` の見本スライドを、お手本の構成ごとに1枚ずつ組み直す。文言はお手本の中身を写さず、テンプレートの使い方などの汎用の内容にする。仮の数字や仮の出典は載せない
5. `style.txt`：画像生成に毎回渡す見た目の指定を英語で書く。背景、使う色の16進、書体の種類、部品の形、入れないもの（グラデーション、写真、ロゴなど）、最後に「All Japanese text must be rendered exactly as written and legibly.」
6. `TEMPLATE.md`：navy-mincho と同じ見出し（値、部品、案の構成の候補、守ること）で書く。案の構成の候補は reference/ の画像と1対1にする
7. `assets/` の矢印やアイコンを、お手本の色と形に合わせて差し替える

## 3. 撮って見比べる

```bash
node .claude/skills/make-slide/scripts/shot.cjs templates/<名前>/base.html --out templates/<名前>/shots
node .claude/skills/make-template/scripts/compare.cjs templates/<名前>/reference/slide*.png --with templates/<名前>/shots/slide*.png --out templates/<名前>/shots/compare.png
```

compare.png を開き、お手本（左）と組んだもの（右）を1行ずつ見比べる。

- 色、書体、太さ、余白、部品の形がそろっているか
- 文字が箱からはみ出していないか、重なっていないか
- ずれていたら base.html を直して撮り直す。2〜3回で収まらなければ、残ったずれを報告に書く

見比べが終わったら、撮った画像のうちお手本の構成をよく表すものを reference/ に足してよい（お手本と同じ構成の撮影画像を足すと、画像生成の案が base.html の部品に寄る）。`shots/` は消す。

## 4. 画像生成で1回試す

`OPENAI_API_KEY` があれば、make-slide の手順 3. で、作ったテンプレートの style.txt と reference/ を使って案を1つ作り、お手本の見た目に寄っているかを確かめる。寄らなければ style.txt の書き方を直す。キーがなければ、この手順を飛ばしたことを報告に書く。

## 5. 登録する

- `templates/README.md` の「一覧」の表に1行足す（名前と、見た目を1文で）
- リポジトリ直下の `README.md` の「テンプレート」の表に、TEMPLATE.md へのリンクつきで1行足す
- 既定にしてほしいと頼まれたときだけ、`CLAUDE.md` の「既定のテンプレート」の1行を書き換える
- 新しい書体のホストがあれば（Google Fonts 以外）、README の「ネットワークを許可する」の表に足す

## 6. 報告する

- 作ったテンプレートの名前と、見比べの画像（compare.png を撮った時点のもの）
- お手本から読み取れず、推測で決めた値
- 確かめたこと（撮影、見比べ、画像生成の試し）と、確かめていないこと
