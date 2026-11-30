"""Generate slide design drafts in parallel with OpenAI image generation.

Usage:
  python3 .claude/skills/make-slide/scripts/generate_drafts.py \
    --style templates/navy-mincho/style.txt \
    --ref templates/navy-mincho/reference/slide2.png --ref templates/navy-mincho/reference/slide3.png \
    --content "Exact slide text (in the deck's language)" \
    --variant "Layout A" --variant "Layout B" --variant "Layout C" \
    --out decks/my-talk/drafts/goal

  -> saves decks/my-talk/drafts/goal-a.png, goal-b.png, goal-c.png

  With --ref, uses the reference images (images/edits); without, text only (images/generations).
  Reads the API key from OPENAI_API_KEY. Model: --model or SLIDE_IMAGE_MODEL (default gpt-image-2.5-flare).
  Standard library only.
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
    """Build a multipart/form-data body from fields [(name, value)] and files [(name, path)]."""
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
    ap = argparse.ArgumentParser(description="Generate slide design drafts with image generation")
    ap.add_argument("--style", required=True, help="Style description file (templates/<name>/style.txt)")
    ap.add_argument("--content", required=True, help="Text and content to put on the slide")
    ap.add_argument("--variant", action="append", required=True, help="Layout for each draft. One draft per --variant (usually 3)")
    ap.add_argument("--ref", action="append", default=[], help="Reference slide images (2-3)")
    ap.add_argument("--out", required=True, help="Output prefix. Saves <prefix>-a.png, -b.png, ...")
    ap.add_argument("--model", default=os.environ.get("SLIDE_IMAGE_MODEL", "gpt-image-2.5-flare"))
    ap.add_argument("--size", default="1536x864", help="Image size (default 1536x864, 16:9)")
    ap.add_argument("--quality", default="high")
    a = ap.parse_args()

    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        sys.exit("OPENAI_API_KEY is not set. Add it to the cloud environment's environment variables")
    for r in a.ref:
        if not Path(r).is_file():
            sys.exit(f"Reference image not found: {r}")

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
        except Exception as e:  # one failed draft does not stop the others
            return f"fail {path}  {e}"

    with ThreadPoolExecutor(max_workers=len(a.variant)) as ex:
        results = list(ex.map(job, enumerate(a.variant)))
    print("\n".join(results))
    if any(r.startswith("fail") for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
