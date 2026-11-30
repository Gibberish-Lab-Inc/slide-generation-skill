# decks

One folder per deck. The `make-slide` skill creates a new deck by copying `templates/<template>/base.html` and `assets/`.

```
decks/<deck>/
  index.html   The slides. Open in a browser and use arrow keys or swipe. ?shot=N shows only page N
  assets/      Images
  drafts/      Image-generation drafts (<page>-a.png to -c.png)
  shots/       Screenshots
  slides.pdf   Exported PDF
```
