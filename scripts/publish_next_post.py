import json
import os
import sys
import base64
import urllib.request
from datetime import datetime, timezone
from io import BytesIO

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
QUEUE_FILE = os.path.join(SCRIPTS_DIR, "scheduled_queue.json")
PUBLISHED_FILE = os.path.join(SCRIPTS_DIR, "published_posts.json")
BLOG_IMG_DIR = os.path.join(ROOT, "assets", "images", "blog")


def _save_webp(raw_bytes, out_webp):
    from PIL import Image
    im = Image.open(BytesIO(raw_bytes)).convert("RGB")
    im.save(out_webp, "WEBP", quality=84, method=6)


def generate_gemini_image(slug, title, category):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    os.makedirs(BLOG_IMG_DIR, exist_ok=True)
    out_webp = os.path.join(BLOG_IMG_DIR, f"{slug}.webp")
    rel_img = f"assets/images/blog/{slug}.webp"

    if not api_key:
        print("GEMINI_API_KEY not set; using default hero image fallback.")
        return "assets/images/hero-margalla-boulevard.webp"

    prompt = (
        f"Clean, photorealistic editorial real estate illustration for an article titled '{title}' "
        f"in category '{category}' about Faisal Town Phase 2 Islamabad Pakistan. "
        f"Modern landscaped housing society boulevard, Margalla Hills in background, golden hour light, "
        f"emerald and deep maroon architectural accents, crisp 16:9 composition, no text, no watermarks."
    )

    # Try Gemini native image generation models first, then Imagen 4
    gemini_models = [
        "gemini-2.5-flash-image",
        "gemini-2.0-flash-exp-image-generation",
    ]
    for model in gemini_models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = json.dumps({
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["IMAGE"]}
        }).encode("utf-8")
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            parts = data["candidates"][0]["content"]["parts"]
            for part in parts:
                inline = part.get("inlineData") or part.get("inline_data")
                if inline and inline.get("data"):
                    _save_webp(base64.b64decode(inline["data"]), out_webp)
                    print(f"Generated WebP via {model}: {rel_img}")
                    return rel_img
        except Exception as e:
            print(f"{model} failed: {e}")

    # Try Imagen 4 predict endpoint
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict?key={api_key}"
        payload = json.dumps({
            "instances": [{"prompt": prompt}],
            "parameters": {"sampleCount": 1, "aspectRatio": "16:9"}
        }).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        b64 = data["predictions"][0]["bytesBase64Encoded"]
        _save_webp(base64.b64decode(b64), out_webp)
        print(f"Generated WebP via imagen-4.0-generate-001: {rel_img}")
        return rel_img
    except Exception as e:
        print(f"imagen-4.0-generate-001 failed: {e}")

    print("All Gemini image endpoints failed; using fallback image.")
    return "assets/images/hero-margalla-boulevard.webp"


def publish_next(count=1):
    with open(QUEUE_FILE, "r", encoding="utf-8") as f:
        queue = json.load(f)
    with open(PUBLISHED_FILE, "r", encoding="utf-8") as f:
        published = json.load(f)

    pending = [item for item in queue if not item.get("published")]
    if not pending:
        print("Queue is empty — all scheduled posts are published!")
        return

    today_str = datetime.now(timezone.utc).strftime("%b %d, %Y")
    batch = pending[:count]

    for item in batch:
        img_rel = generate_gemini_image(item["slug"], item["title"], item["category"])
        item["published"] = True
        item["published_date"] = today_str
        item["image"] = img_rel
        published.insert(0, item)
        print(f"Published: {item['slug']} ({today_str})")

    with open(QUEUE_FILE, "w", encoding="utf-8") as f:
        json.dump(queue, f, indent=2, ensure_ascii=False)
    with open(PUBLISHED_FILE, "w", encoding="utf-8") as f:
        json.dump(published, f, indent=2, ensure_ascii=False)

    sys.path.insert(0, SCRIPTS_DIR)
    import build_site
    build_site.build_all()


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    publish_next(n)
