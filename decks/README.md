# decks

自分のデッキを1フォルダずつ置く。新しいデッキは、スキルが `templates/<テンプレート>/base.html` と `assets/` を写して作る。

```
decks/<デッキ>/
  index.html   スライド本体。ブラウザで開くと矢印キーやスワイプで送れる。?shot=N で N 枚目だけを出す
  assets/      画像
  drafts/      画像生成の案（<ページ名>-a.png〜-c.png）
  shots/       撮影した PNG
  slides.pdf   書き出した PDF
```
