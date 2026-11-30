# slide-generation-skill

English | [日本語](README.ja.md)

A Claude Code skill for building presentation slides one page at a time. It uses image generation to propose three design drafts, rebuilds the one you pick in HTML, and exports the deck to PDF.

![Sample slides of the navy-mincho template](docs/navy-mincho.png)

- Put reference slides in `templates/`, and the generated drafts follow their look
- The three drafts differ in layout, not just color, so you can compare which structure gets the point across
- Generated images are never pasted as-is. They are rebuilt in HTML, so you can fix any text later and every page keeps the same fonts and colors
- It runs on Claude Code on the web, so a phone browser or the Claude app is enough on your side

## How it works

1. Type what you want to say on the page
2. OpenAI image generation (default model `gpt-image-2.5-flare`) produces three drafts with different layouts
3. Pick one. Ask for changes here too, such as "no illustration" or "drop the bottom band"
4. Claude rebuilds the chosen draft as a 1920×1080 HTML slide
5. Claude takes screenshots to check the layout and exports a PDF

## Setup (Claude Projects)

### 1. Create your own repository

Create your own repository from this one. Your decks and talk materials will live there, so making it private is recommended.

- If GitHub shows "Use this template", create it from there
- Otherwise, download the ZIP and push it to a new repository

### 2. Create a project and connect the repository

On claude.ai, create a new project for slides and connect the repository from step 1 in the project's environment settings. Every session in the project starts with this repository open and loads the `make-slide` skill.

### 3. Add your OpenAI API key

In the cloud environment settings, add one line to the environment variables:

```
OPENAI_API_KEY=sk-...
```

Do not put the key in the repository or in project instructions. To use another model, add a line such as `SLIDE_IMAGE_MODEL=gpt-image-2`.

### 4. Allow network access

In the same settings, allow these hosts:

| Host | Used for |
| --- | --- |
| `api.openai.com` | Image generation |
| `fonts.googleapis.com`, `fonts.gstatic.com` | Slide fonts (Noto Serif JP) |

### 5. Add your source material (optional)

Put talk scripts, book or article drafts, and internal documents in `sources/`. Claude matches the wording and numbers on the slides to them.

## Usage

In the project, say what you want the page to say.

```
Start a new deck "Team study session". Page 1 is the cover, titled "Making slides with AI".
```

```
Add a page after page 3 of the study session deck.
The point: "AI answers get better when you give it less, but more focused, context." Give me three drafts.
```

```
Go with draft B. Drop the bottom band and build it in HTML.
```

```
Export it to PDF.
```

Drafts go to `decks/<deck>/drafts/`, the HTML to `decks/<deck>/index.html`, and the PDF to `decks/<deck>/slides.pdf`. Using one session per page (or per few pages) makes it easier to trace decisions later.

You can write in any language. Claude replies in the language you use.

## Repository layout

```
.claude/skills/make-slide/
  SKILL.md                    The skill (how to build a slide)
  scripts/generate_drafts.py  Generates drafts with image generation (Python standard library only)
  scripts/shot.cjs            Screenshots HTML slides to PNG and exports PDF (uses playwright)
.claude/skills/make-template/
  SKILL.md                    How to build a template from reference slides and register it
  scripts/compare.cjs         Puts the reference and the rebuilt slides side by side in one image
templates/                    Templates. One folder per look (templates/README.md)
decks/                        Your decks. One folder per deck
sources/                      Source material for your talks
CLAUDE.md                     Repository rules, such as the default template
```

## Templates

Each `templates/<name>/` holds reference slide images (`reference/`), a style description for image generation (`style.txt`), and an HTML base (`base.html`). Replace the reference images and you get your company's or event's look. To make your own, hand Claude your reference images and say "make a template that matches these images". The `make-template` skill builds it and adds it to the list. See [templates/README.md](templates/README.md).

| Name | Look |
| --- | --- |
| [navy-mincho](templates/navy-mincho/TEMPLATE.md) | White background with navy bands and rounded cards, Japanese Mincho type, red for emphasis. For training and talk decks that explain with diagrams and icons. Sample text is in Japanese |

## Local Claude Code

Clone the repository, set `OPENAI_API_KEY` in your environment, and run `claude` inside the repository. PDF export needs playwright:

```bash
npm i -D playwright && npx playwright install chromium
```

## License

MIT License. Gibberish Lab Inc.
