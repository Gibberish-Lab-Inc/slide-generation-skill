// お手本の画像と、組んだテンプレートの撮影画像を左右に並べた1枚の PNG を作る。見比べてずれを直すために使う。
//
// 使い方:
//   node .claude/skills/make-template/scripts/compare.cjs <お手本の画像...> --with <撮影した画像...> --out compare.png
//   左にお手本、右に撮影画像を、渡した順に1行ずつ並べる。数が違うときは短いほうに合わせる。
//
// playwright が要る（Claude Code on the web には入っている）。
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const args = process.argv.slice(2);
const outIdx = args.indexOf("--out");
const out = outIdx >= 0 ? args.splice(outIdx, 2)[1] : "compare.png";
const withIdx = args.indexOf("--with");
if (withIdx < 0) {
  console.error("使い方: node compare.cjs <お手本...> --with <撮影...> --out compare.png");
  process.exit(1);
}
const left = args.slice(0, withIdx);
const right = args.slice(withIdx + 1);
const n = Math.min(left.length, right.length);
if (n === 0) {
  console.error("画像がない");
  process.exit(1);
}

const uri = (p) => "data:image/" + (path.extname(p).slice(1) || "png").replace("jpg", "jpeg") + ";base64," + fs.readFileSync(p).toString("base64");
const rows = Array.from({ length: n }, (_, i) => `
  <div class="row">
    <figure><img src="${uri(left[i])}"><figcaption>お手本 ${path.basename(left[i])}</figcaption></figure>
    <figure><img src="${uri(right[i])}"><figcaption>組んだもの ${path.basename(right[i])}</figcaption></figure>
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
