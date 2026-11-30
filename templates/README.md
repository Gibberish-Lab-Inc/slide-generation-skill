# Templates

One folder per slide look. The `make-slide` skill reads the chosen template's folder, makes drafts in that look, and builds the HTML with it.

## What a template contains

```
templates/<template-name>/
  TEMPLATE.md   The look's rules (colors, fonts, components, candidate layouts). The skill reads this first
  style.txt     Style description added to every image-generation prompt (English)
  reference/    Reference slide images (PNG, 16:9). Passed to image generation as references
  base.html     HTML base for new decks. Contains the component CSS and sample slides
  assets/       Images used by base.html (arrow icons, etc.)
```

## Adding a template

Ask the `make-template` skill (`.claude/skills/make-template/SKILL.md`). Hand it reference slide images (or a PDF or PowerPoint file) and say something like:

```
Make a template called acme-blue that matches these images, and register it.
```

The skill reads the look, creates the five items above in `templates/<name>/`, builds sample slides in HTML, compares them side by side with the references and fixes the differences, then adds the template to the list below and to the README.

To do it by hand, copy `templates/navy-mincho/` as a whole and edit `reference/`, `style.txt`, `TEMPLATE.md`, and `base.html` in that order.

## Choosing a template

- Name it in your request, e.g. "use the navy-mincho template"
- To always use the same one, change "Default template" in the root `CLAUDE.md`

## List

| Name | Look |
| --- | --- |
| navy-mincho | White background with navy bands and rounded cards, Japanese Mincho type, red for emphasis. For training and talk decks that explain with diagrams and icons |
