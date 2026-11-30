# CLAUDE.md

スライドを1枚ずつ作るためのリポジトリ。スライドの作り方はスキル `make-slide`（`.claude/skills/make-slide/SKILL.md`）、テンプレートの作り方と登録はスキル `make-template`（`.claude/skills/make-template/SKILL.md`）に従う。

## 既定のテンプレート

navy-mincho

（使うテンプレートを変えるときは、この1行を `templates/` のフォルダ名に書き換える）

## 置き場所

| 場所 | 中身 |
| --- | --- |
| `templates/<名前>/` | テンプレート。見た目の正本 |
| `decks/<デッキ>/` | デッキ。`index.html`、`assets/`、案の `drafts/`、撮影の `shots/`、`slides.pdf` |
| `sources/` | 話す内容の元になる資料。スライドに書くことはここに合わせる |

## 決まり

- 生成した画像をスライドにそのまま貼らない。案として使い、HTML で組み直す
- 資料に書いていないこと、根拠のない数字をスライドに足さない
- APIキーなどの秘密の値を、リポジトリのファイルに書かない
