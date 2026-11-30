"""OpenAI の画像生成で、スライドのデザイン案を並列に作る。

使い方:
  python3 .claude/skills/make-slide/scripts/generate_drafts.py \
    --style templates/navy-mincho/style.txt \
    --ref templates/navy-mincho/reference/slide2.png --ref templates/navy-mincho/reference/slide3.png \
    --content "載せる文言（日本語そのまま）" \
    --variant "構成A の説明" --variant "構成B の説明" --variant "構成C の説明" \
    --out decks/my-talk/drafts/goal

  → decks/my-talk/drafts/goal-a.png, goal-b.png, goal-c.png を保存する。

  --ref を渡すと参考画像つき（images/edits）、渡さないと文章だけ（images/generations）で作る。
  APIキーは環境変数 OPENAI_API_KEY から読む。モデルは --model か環境変数 SLIDE_IMAGE_MODEL（既定 gpt-image-2.5-flare）。
  標準ライブラリだけで動く。
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

API = "https://api.openai.com/v1/images"


def multipart(fields, files):
    """fields: [(name, value)], files: [(name, path)] から multipart/form-data の本文を作る。"""
    boundary = uuid.uuid4().hex
    body = bytearray()
    for name, value in fields:
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n".encode()
    for name, path in files:
        ctype = mimetypes.guess_type(path)[0] or "image/png"
        body += (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"; "
            f"filename=\"{Path(path).name}\"\r\nContent-Type: {ctype}\r\n\r\n"
        ).encode()
        body += Path(path).read_bytes() + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    return bytes(body), f"multipart/form-data; boundary={boundary}"


def generate(prompt, refs, model, size, quality, key):
    headers = {"Authorization": f"Bearer {key}"}
    if refs:
        fields = [("model", model), ("prompt", prompt), ("size", size), ("quality", quality), ("n", "1")]
        body, ctype = multipart(fields, [("image[]", r) for r in refs])
        url = f"{API}/edits"
    else:
        body = json.dumps({"model": model, "prompt": prompt, "size": size, "quality": quality, "n": 1}).encode()
        ctype = "application/json"
        url = f"{API}/generations"
    headers["Content-Type"] = ctype
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=600) as res:
            data = json.load(res)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}") from None
    return base64.b64decode(data["data"][0]["b64_json"])


def main():
    ap = argparse.ArgumentParser(description="スライドのデザイン案を画像生成で作る")
    ap.add_argument("--style", required=True, help="見た目の指定を書いたファイル（templates/<名前>/style.txt）")
    ap.add_argument("--content", required=True, help="スライドに載せる文言と中身")
    ap.add_argument("--variant", action="append", required=True, help="案ごとの構成。渡した数だけ案を作る（ふつうは3つ）")
    ap.add_argument("--ref", action="append", default=[], help="参考にするスライドの画像（2〜3枚）")
    ap.add_argument("--out", required=True, help="保存先の接頭辞。<接頭辞>-a.png, -b.png … に保存する")
    ap.add_argument("--model", default=os.environ.get("SLIDE_IMAGE_MODEL", "gpt-image-2.5-flare"))
    ap.add_argument("--size", default="1536x864", help="画像の大きさ（既定 1536x864 の16:9）")
    ap.add_argument("--quality", default="high")
    a = ap.parse_args()

    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        sys.exit("OPENAI_API_KEY が設定されていない。クラウド環境の「環境変数」に登録する")
    for r in a.ref:
        if not Path(r).is_file():
            sys.exit(f"参考画像が見つからない: {r}")

    style = Path(a.style).read_text(encoding="utf-8").strip()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    def job(i_variant):
        i, variant = i_variant
        letter = "abcdefghij"[i]
        prompt = f"{style}\n\nLayout of this draft: {variant}\n\nContent (render all Japanese text exactly as written):\n{a.content}"
        path = out.parent / f"{out.name}-{letter}.png"
        try:
            path.write_bytes(generate(prompt, a.ref, a.model, a.size, a.quality, key))
            return f"ok   {path}"
        except Exception as e:  # 1案の失敗で残りを止めない
            return f"fail {path}  {e}"

    with ThreadPoolExecutor(max_workers=len(a.variant)) as ex:
        results = list(ex.map(job, enumerate(a.variant)))
    print("\n".join(results))
    if any(r.startswith("fail") for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
