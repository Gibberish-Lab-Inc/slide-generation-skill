# CLAUDE.md

A repository for building slides one page at a time. Follow the `make-slide` skill (`.claude/skills/make-slide/SKILL.md`) to build slides, and the `make-template` skill (`.claude/skills/make-template/SKILL.md`) to build and register templates.

Reply to the user in the language they write in.

## Default template

navy-mincho

(To switch templates, replace this one line with a folder name under `templates/`.)

## Where things go

| Path | Contents |
| --- | --- |
| `templates/<name>/` | Templates. The source of truth for the look |
| `decks/<deck>/` | Decks: `index.html`, `assets/`, drafts in `drafts/`, screenshots in `shots/`, `slides.pdf` |
| `sources/` | Source material for the talk. Slide wording and numbers follow it |

## Rules

- Never paste a generated image onto a slide as-is. Use it as a draft and rebuild it in HTML
- Do not add claims or numbers that are not in the source material
- Never write secrets such as API keys into repository files
