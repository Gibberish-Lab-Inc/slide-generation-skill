---
name: make-template
description: Build a template for the make-slide skill in templates/<name>/ from reference slides (images, PDF, PowerPoint, or an existing deck), then register it in the template lists. Use when asked to make a template from images, add a company or event look, or register a template (e.g. "この画像に合わせてテンプレートを作って", "テンプレートを登録して").
---

# Build and register a template

Read the look of the reference slides and create the five things make-slide uses in `templates/<name>/` (TEMPLATE.md, style.txt, reference/, base.html, assets/). Then register the template in the lists.

The model to follow is `templates/navy-mincho/`. Match its file roles and how they are written.

Talk to the user in the language they write in.

## 0. Check what you received

- References: PNG or JPG images work best. 4–10 slides with different layouts. A mix of cover, body, diagram, chart, and summary pages gives the drafts more range
- A PDF: convert with `pdftoppm -png -r 100 reference.pdf sources/template-src/page`. PowerPoint or Keynote: convert to PDF with `soffice --headless --convert-to pdf` first. If neither command exists, ask the user to export PNGs
- Template name: lowercase letters and hyphens (`acme-blue`, etc.). If none is given, suggest a two-word name based on the look
- Whether to include a logo or company name. If so, get the image file and put it in `assets/`
- Do not copy third-party or paid templates as-is. If it is unclear whether the user may use the references, ask

Keep the original reference files in `sources/template-src/`, not in the template folder.

## 1. Read the look

Open every reference image and put the following in a table. Read values from the images, and mark any value you guessed.

- Colors: background, text, main color (bands, frames), emphasis, secondary text, de-emphasis gray. As hex. Keep the main palette to 5–6 colors
- Fonts: type and weight for headings and body (serif, sans, handwritten, etc.). Pick the closest Google Fonts (for Japanese: Noto Serif JP, Noto Sans JP, Zen Kaku Gothic New, M PLUS 1p, etc.)
- Spacing: side and top/bottom margins, headline position and size, in px on a 1920×1080 canvas
- Components: bands, cards, labels, border width and corner radius, arrows, icon stroke width, page number and source line positions
- Layouts: the layout of each reference slide (one statement in the center, side-by-side comparison, diagram with band, etc.)

## 2. Create the files

1. Copy `templates/navy-mincho/` to `templates/<name>/`
2. Empty `reference/` and put the reference images in it as `slide1.png`, `slide2.png`, … If an image is not 16:9, pad it with white to 16:9 (do not crop)
3. `base.html`: adjust the `:root` colors, the font `<link>`, and the component CSS to the references. Do not touch the deck mechanics (paging, print, `?shot=N`). Remove unused components and add the ones the references use
4. Rebuild the sample slides in `base.html`, one per reference layout. Do not copy the references' text. Use generic content, such as how to use the template. No placeholder numbers or made-up sources
5. `style.txt`: the style description passed to every image generation, in English. Background, hex colors, font types, component shapes, what to avoid (gradients, photos, logos, etc.), and finally "All Japanese text must be rendered exactly as written and legibly." (adapt to the deck language)
6. `TEMPLATE.md`: same sections as navy-mincho (values, components, candidate layouts, rules). Map candidate layouts one-to-one to the reference images
7. Replace the arrows and icons in `assets/` to match the references' colors and shapes

## 3. Shoot and compare

```bash
node .claude/skills/make-slide/scripts/shot.cjs templates/<name>/base.html --out templates/<name>/shots
node .claude/skills/make-template/scripts/compare.cjs templates/<name>/reference/slide*.png --with templates/<name>/shots/slide*.png --out templates/<name>/shots/compare.png
```

Open compare.png and go row by row: reference on the left, rebuilt slide on the right.

- Do colors, fonts, weights, spacing, and component shapes match?
- Does any text overflow its box or overlap?
- Fix base.html and shoot again. If it does not converge in 2–3 rounds, list the remaining differences in the report

When done, you may add screenshots that represent the reference layouts well to reference/ (screenshots with the same layouts pull the generated drafts toward the base.html components). Delete `shots/` after you have reported compare.png.

## 4. Try one image generation

If `OPENAI_API_KEY` is set, run step 3 of make-slide once with the new template's style.txt and reference/, and check that the draft follows the references' look. If it does not, revise style.txt. If there is no key, say in the report that this step was skipped.

## 5. Register

- Add a row to the list table in `templates/README.md` (name and a one-sentence description of the look)
- Add a row to the Templates table in the root `README.md` and `README.ja.md`, linking to TEMPLATE.md
- Only if asked to make it the default, replace the "Default template" line in `CLAUDE.md`
- If the template needs a font host other than Google Fonts, add it to the network access table in both READMEs

## 6. Report

- The template name and the comparison image (compare.png)
- Values you could not read from the references and guessed
- What you checked (screenshots, comparison, test generation) and what you did not
