# navy-mincho

White background with navy bands and navy rounded cards, Mincho (serif) headlines, red for emphasis. For training and talk decks that explain with diagrams and icons. The sample slides are in Japanese.

![Sample](reference/slide2.png)

## Values

| Role | Value |
| --- | --- |
| Navy (bands, card borders, labels, diagram lines, icons) | `#0F2749` |
| Red (emphasized words, "bad example" labels, feedback lines) | `#DC1218` |
| Body text | `#000` |
| Sources, secondary text | `#3d464b` |
| Gray (comparison bars, placeholder lines) | `#b9bec4` |
| Font | Noto Serif JP. 900 for headlines and emphasis, 700 for labels and diagram text, 300 for body |
| Size | 1920×1080. Side margins 100–110px |

## Components (classes in base.html)

| Class | Use |
| --- | --- |
| `.h1`, `.title` | Top headline. Wrap emphasized words in `<b>` to make them red |
| `.big` | One big statement in the center |
| `.lead` | A sentence under the headline, body text |
| `.bar`, `.page-no` | Short black bar at top left and the "page N" label at top right |
| `.corner` | Small black arrow at bottom right. For pages without a band |
| `.src` | Small source line at the bottom |
| `.pill` | Large navy label (e.g. "サンプル ↘" on the cover) |
| `.tag` | Small navy label. `.red` for red, `.sm` for smaller |
| `.card` | Navy rounded frame. A `.tag` as the first child sits on the top border. `.center` centers the tag, `.red` makes the frame red |
| `.node` | Small box inside a diagram, with an icon and a short phrase. `.ghost` makes it dashed gray (the "before" side) |
| `.ico`, `.ring` | Line icons (`<svg class="ico"><use href="#i-doc"/></svg>`). `.ring` puts them in a circle |
| `.wire` | SVG for diagram lines and arrows. `marker-end="url(#ah)"` for a navy arrowhead, `#ahr` for red |
| `.arrow-r`, `.arrow-big` | Triangle arrows between boxes. `.arrow-big` is the big red arrow between before and after |
| `.band` | Navy band at the bottom, white arrow on the left, one-line summary on the right. `.thin` exists but use the full height by default |
| `.head` | Navy headline band at the top, headline in large white text |
| `.side` | Navy band on the left: page label, short bar, large headline, white arrow at the bottom |
| `.conds` | Container for small stacked cards (conditions 1–3, etc.) |
| `.steps` | Container for stacked step cards (label, ring icon, heading, description) |
| `.hbars` | Horizontal bar chart. Each row is label, bar, value. Add `.hi` to a row's bar and value to make it red |
| `.thumb`, `.mini-*` | Small slide thumbnail inside a diagram (HTML-looking) |
| `.draft` | Image-generation draft thumbnail. Picture icon or chart drawn in SVG inside a framed, labeled card (image-looking) |

The icons are `<symbol>`s at the top of base.html: doc, code, target, chat, users, check, cross, chart, bulb, image, layers, pen, book, folder. New icons should be 24×24 line drawings.

## Candidate layouts

Each of the nine images in reference/ is the model for one layout.

1. Title in the center, navy band at the bottom (slide1.png). Cover or section divider
2. Branching diagram on the left, three rule cards on the right (slide2.png). What branches out of one idea, and the details
3. Side-by-side comparison. Red label for the bad example, navy for the good one, key-point labels below (slide3.png)
4. Horizontal bar chart in the center (slide4.png). Pages that argue with numbers. Source at the bottom
5. Two cards showing a division of roles, joined by a "選ぶ" (pick) arrow (slide5.png)
6. Navy headline band on top, before and after flows below, big red arrow between (slide6.png). Changing how something is done
7. Navy band on the left, four step cards on the right (slide7.png). Steps or key points
8. Diagram branching from a folder on the left, three stacked thumbnails on the right (slide8.png). Connecting a mechanism to its result
9. One big statement in the center, navy band at the bottom (slide9.png). Conclusion or question

## Rules

- Use only the colors in the table. No gradients, photos, or logos
- One message per slide. Red emphasis in 2–3 places per slide at most
- Diagram lines are navy. Use a single red line only for feedback loops or warnings
- Put a source on every number with `.src`. Never show placeholder numbers or made-up sources
- Write the headline as the point in one sentence, two lines max, not as a topic label
