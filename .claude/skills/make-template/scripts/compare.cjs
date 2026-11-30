// Put reference images and screenshots of the rebuilt template side by side in one PNG, to spot differences.
//
// Usage:
//   node .claude/skills/make-template/scripts/compare.cjs <reference images...> --with <screenshots...> --out compare.png
//   One row per pair, reference on the left, screenshot on the right, in the order given. Extra images are ignored.
//
// Requires playwright (preinstalled on Claude Code on the web).
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const args = process.argv.slice(2);
const outIdx = args.indexOf("--out");
const out = outIdx >= 0 ? args.splice(outIdx, 2)[1] : "compare.png";
const withIdx = args.indexOf("--with");
if (withIdx < 0) {
  console.error("Usage: node compare.cjs <references...> --with <screenshots...> --out compare.png");
  process.exit(1);
}
const left = args.slice(0, withIdx);
const right = args.slice(withIdx + 1);
const n = Math.min(left.length, right.length);
if (n === 0) {
  console.error("No images");
  process.exit(1);
}

const uri = (p) => "data:image/" + (path.extname(p).slice(1) || "png").replace("jpg", "jpeg") + ";base64," + fs.readFileSync(p).toString("base64");
const rows = Array.from({ length: n }, (_, i) => `
  <div class="row">
    <figure><img src="${uri(left[i])}"><figcaption>Reference ${path.basename(left[i])}</figcaption></figure>
    <figure><img src="${uri(right[i])}"><figcaption>Rebuilt ${path.basename(right[i])}</figcaption></figure>
  </div>`).join("");
const html = `<!doctype html><meta charset="utf-8"><style>
  body { margin: 0; padding: 24px; background: #e9ecf1; font: 18px system-ui, sans-serif; }
  .row { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-bottom: 24px; }
  figure { margin: 0; } img { width: 100%; display: block; background: #fff; }
  figcaption { margin-top: 6px; color: #3d464b; }
</style>${rows}`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 } });
  await page.setContent(html);
  await page.waitForLoadState("load");
  await page.screenshot({ path: out, fullPage: true });
  await browser.close();
  console.log(`${out}  pairs=${n}`);
})();
