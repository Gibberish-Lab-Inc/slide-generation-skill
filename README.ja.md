# slide-generation-skill

[English](README.md) | 日本語

Claude Code でスライドを1枚ずつ作るためのスキルです。画像生成でデザイン案を3つ出し、選んだ案を HTML で組み直して、最後に PDF に書き出します。

![テンプレート navy-mincho の見本](docs/navy-mincho.png)

- お手本のスライドを `templates/` に置くと、画像生成の案がその見た目に寄ります
- 案は構成から変えた3つを並べるので、どの見せ方が伝わるかを比べて選べます
- 生成した画像はそのまま貼らず、HTML で組み直します。文字を後から直せ、どのページも同じ書体と色にそろいます
- Claude Code on the web で動くので、手元はスマホのブラウザかアプリで足ります

## 流れ

1. そのページで話したいことを打ち込む
2. OpenAI の画像生成（既定は `gpt-image-2.5-flare`）で、構成の違う案を3つ出す
3. 1つを選ぶ。「イラストは要らない」「下の帯を外す」など、足し引きもここで伝える
4. 選んだ案を見本に、1920×1080 の HTML で組む
5. 撮影して崩れを確かめ、PDF に書き出す

## 準備（Claude Projects で使う）

### 1. 自分用のリポジトリを作る

このリポジトリを元に、自分のリポジトリを作ります。作ったスライドや話す内容の資料もそこに置くので、非公開（private）にしておくのがおすすめです。

- GitHub の「Use this template」が出ていれば、そこから作れます
- 出ていなければ、ZIP でダウンロードして、新しく作ったリポジトリに入れます

### 2. Claude Projects を作り、リポジトリをつなぐ

claude.ai のプロジェクト一覧から「新規プロジェクト」でスライド専用のプロジェクトを作り、プロジェクト設定の「環境」で 1. のリポジトリをつなぎます。プロジェクトの中で開くセッションは、このリポジトリを開いた状態から始まり、スキル `make-slide` を読み込みます。

### 3. OpenAI の APIキーを登録する

クラウド環境の編集画面にある「環境変数」に、次の1行を登録します。

```
OPENAI_API_KEY=sk-...
```

キーをリポジトリやプロジェクトの指示に書く必要はありません。モデルを変えたいときは `SLIDE_IMAGE_MODEL=gpt-image-2` のように足します。

### 4. ネットワークを許可する

同じ編集画面の「ネットワークアクセス」で、次のホストに出られるようにします。

| ホスト | 使いどころ |
| --- | --- |
| `api.openai.com` | 画像生成 |
| `fonts.googleapis.com`, `fonts.gstatic.com` | スライドの書体（Noto Serif JP） |

### 5. 話す内容の資料を置く（任意）

登壇の原稿、書籍や記事の原稿、社内資料などを `sources/` に置くと、Claude が言葉と数字をそろえて案を作ります。

## 使い方

プロジェクトの画面で、そのページで言いたいことを書いて頼みます。

```
新しいデッキ「社内勉強会」を作って。1枚目は表紙で、題は「AIで資料を作る」。
```

```
社内勉強会のデッキの3枚目の後ろに1枚足したい。
言いたいことは「全部渡すより、絞って渡すほうがAIの答えはよくなる」。案を3つ出して。
```

```
案Bで。下の帯は外して、HTMLで組んで。
```

```
PDFにして。
```

案は `decks/<デッキ>/drafts/`、HTML は `decks/<デッキ>/index.html`、PDF は `decks/<デッキ>/slides.pdf` にできます。スライドは1枚または数枚ごとに1つのセッションにしておくと、後から経緯を追いやすくなります。

## フォルダ構成

```
.claude/skills/make-slide/
  SKILL.md                  スキル本体（作り方の手順）
  scripts/generate_drafts.py  画像生成で案を作る（Python の標準ライブラリだけで動く）
  scripts/shot.cjs          HTML のスライドを PNG に撮り、PDF に書き出す（playwright を使う）
.claude/skills/make-template/
  SKILL.md                  お手本からテンプレートを作り、一覧に登録する手順
  scripts/compare.cjs       お手本と組んだものを左右に並べた画像を作る
templates/                  テンプレート。1つのフォルダが1つの見た目（templates/README.md）
decks/                      自分のデッキ。1つのフォルダが1つのデッキ
sources/                    話す内容の元になる資料
CLAUDE.md                   既定のテンプレートなど、このリポジトリでの決まり
```

## テンプレート

`templates/<名前>/` に、お手本のスライド画像（`reference/`）、見た目の指定（`style.txt`）、HTML の土台（`base.html`）を置きます。お手本の画像を差し替えれば、自分の会社やイベントの見た目で作れます。自分のテンプレートは、お手本の画像を渡して「この画像に合わせてテンプレートを作って」と頼めば、スキル `make-template` が作って一覧に登録します。詳しくは [templates/README.md](templates/README.md) にあります。

| 名前 | 見た目 |
| --- | --- |
| [navy-mincho](templates/navy-mincho/TEMPLATE.md) | 白地に紺の帯と角丸カード、明朝体、強調は赤。図とアイコンで説明する研修や登壇の資料向け |

## 手元の Claude Code で使う

リポジトリを手元に clone し、`OPENAI_API_KEY` を環境変数に入れて、リポジトリの中で `claude` を起動します。PDF の書き出しには playwright が要ります。

```bash
npm i -D playwright && npx playwright install chromium
```

## ライセンス

MIT License。Gibberish Lab Inc.
