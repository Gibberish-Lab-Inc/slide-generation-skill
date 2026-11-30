---
name: make-slide
description: Add or rework pages in a 1920×1080 HTML slide deck. Uses a template in templates/ as the visual reference, generates three drafts with different layouts via OpenAI image generation, lets the user pick one, rebuilds it in HTML, and exports PDF. Use when asked to make slides, add a page, or generate slide drafts (e.g. "スライドを作って", "このページを入れたい", "画像生成で案を出して").
---

# Build a slide (3 drafts → pick → HTML → PDF)

Work one page at a time. Generate three drafts with different layouts, then rebuild the chosen one in HTML. Never paste a generated image onto a slide: its text cannot be fixed, and fonts and colors drift from page to page.

Talk to the user in the language they write in. Slide text stays in the language of the deck.

## 0. Check prerequisites

- `OPENAI_API_KEY` is set (never print its value). If not, ask the user to add it to the cloud environment's environment variables
- `api.openai.com` is reachable. If not, ask the user to allow it in the cloud environment's network access
- Which template to use, in this order: what the user asked for → "Default template" in `CLAUDE.md` → the `template:` line at the top of the deck's `index.html`

## 1. Decide the content

- Confirm the point of the page, the exact wording, any numbers and their sources, and where the page goes in the deck
- If there is source material (`sources/` etc.), read it and match wording and numbers. Do not add anything the material does not say
- If the page tries to say two or more things, suggest splitting it into separate pages
- Write the headline as the conclusion in one sentence (two lines max), not as a topic label

## 2. Read the template

Read `templates/<template>/TEMPLATE.md`. It defines the colors, fonts, components, and candidate layouts.

- Pick 2–3 reference images close to the page you want, from `templates/<template>/reference/` and from pages already shot in this deck (step 5)
- Use `templates/<template>/style.txt` as the style description, unchanged

## 3. Make three drafts

Vary the layout, not just the colors. Pick from the candidate layouts in TEMPLATE.md. If there are none, start from these three:

- Headline and diagram on top, a navy band at the bottom with a one-line summary
- A band on the left, body on the right
- One big statement in the center

```bash
python3 .claude/skills/make-slide/scripts/generate_drafts.py \
  --style templates/<template>/style.txt \
  --ref <reference 1> --ref <reference 2> \
  --content "The exact slide text in the deck's language: headline, box contents, numbers, sources" \
  --variant "Layout A, in English" --variant "Layout B, in English" --variant "Layout C, in English" \
  --out decks/<deck>/drafts/<page-name>
```

- The three drafts are generated in parallel and saved as `<page-name>-a.png` to `-c.png`
- Open each image and check for wrong text and broken layout. Regenerate only the broken draft
- Compare the three in a short table, recommend one with a reason, and let the user choose. Ask here for anything to add or remove ("no illustration", "drop the bottom band", etc.)

## 4. Build it in HTML

- If the deck does not exist yet, copy `templates/<template>/base.html` and `assets/` to `decks/<deck>/` and delete the sample slides first
- Using the chosen draft as the model, add `<section class="slide"><div class="canvas">…</div></section>`. Lay out the canvas in px on a 1920×1080 grid
- Use the CSS in base.html (`:root` variables and component classes) for colors and components. Do not hard-code colors outside the tokens
- Fill the space left by removed elements, for example by enlarging text
- If the template shows page numbers, renumber the pages after the inserted one

## 5. Shoot and check

```bash
node .claude/skills/make-slide/scripts/shot.cjs decks/<deck>/index.html <page numbers...> --out decks/<deck>/shots
```

Look at the PNGs and check:

- No text overflows its box. Left and right margins are around 100px
- The layout matches the chosen draft and sits well next to the other pages

## 6. Export PDF

```bash
node .claude/skills/make-slide/scripts/shot.cjs decks/<deck>/index.html --out decks/<deck>/shots --pdf decks/<deck>/slides.pdf
```

Check that `slides=` equals `pdf_pages=`. If not, some page is splitting across two PDF pages.

## 7. Wrap up

- Ask the user whether to commit the draft images (`drafts/`) to keep the history, or delete them
- Report what changed, what you checked, and what you did not check

## Errors

- `HTTP 401` → wrong API key. `HTTP 403` or connection failure → check network access
- `HTTP 400` rejecting size or model → retry with `--size 1536x1024` or `--model gpt-image-2`, and tell the user
- Garbled text in a generated draft → regenerate that draft only. If it stays garbled, show it anyway and say the text will be fixed in the HTML step
