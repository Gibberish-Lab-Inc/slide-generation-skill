// HTML スライドの指定ページを 1920×1080 の PNG に撮る。--pdf を付けると全体を PDF に書き出す。
//
// 使い方:
//   node .claude/skills/make-slide/scripts/shot.cjs <index.html> [ページ番号...] [--out 保存先] [--pdf 出力.pdf]
//   ページ番号を省くと全ページを撮る。
//
// playwright が要る（Claude Code on the web には入っている）。
// 手元で動かすなら npm i -D playwright && npx playwright install chromium。
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const args = process.argv.slice(2);
const opt = (name) => {
  const i = args.indexOf(name);
  if (i < 0) return null;
  const v = args[i + 1];
  args.splice(i, 2);
  return v;
};
const out = opt("--out") || "shots";
const pdf = opt("--pdf");
const [html, ...pageArgs] = args;
if (!html) {
  console.error("使い方: node shot.cjs <index.html> [ページ番号...] [--out 保存先] [--pdf 出力.pdf]");
  process.exit(1);
}
const url = "file://" + path.resolve(html);

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto(url);
  await page.evaluate(() => document.fonts.ready);
  const total = await page.evaluate(() => document.querySelectorAll(".slide").length);
  const pages = pageArgs.length ? pageArgs.map(Number) : Array.from({ length: total }, (_, i) => i + 1);

  fs.mkdirSync(out, { recursive: true });
  for (const n of pages) {
    await page.goto(`${url}?shot=${n}`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    const file = path.join(out, `slide${n}.png`);
    await page.screenshot({ path: file });
    console.log(file);
  }

  if (pdf) {
    await page.goto(url);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(600);
    await page.pdf({ path: pdf, width: "1920px", height: "1080px", printBackground: true });
    const buf = fs.readFileSync(pdf, "latin1");
    const pdfPages = (buf.match(/\/Type\s*\/Page[^s]/g) || []).length;
    console.log(`${pdf}  slides=${total} pdf_pages=${pdfPages}${pdfPages === total ? "" : "  ← 枚数が合わない"}`);
  } else {
    console.log(`slides=${total}`);
  }
  await browser.close();
})();
