"""Salin situs live batamerahcapgt.pages.dev ke folder site/ (dipakai sekali saat repo masih kosong).
Jalan di GitHub Actions: python autopost/tools/mirror.py site
"""
import os, re, sys, urllib.request

BASE = "https://batamerahcapgt.pages.dev"
OUT = sys.argv[1] if len(sys.argv) > 1 else "site"
STATIC = ["/404.html", "/robots.txt", "/sitemap.xml", "/llms.txt", "/google9c8fb77a95fa9315.html",
          "/favicon.svg", "/favicon-192.png", "/favicon-48.png", "/apple-touch-icon.png", "/og-image.jpg",
          "/a7c3e91f5b2d4e8f9c1a6b3d7e2f4a8c.txt", "/4e06fb3e48f44dac9d9d63f2739a224b.txt", "/site.webmanifest"]
BEACON = re.compile(r"(<!-- Cloudflare Pages Analytics -->)?<script defer src='https://static\.cloudflareinsights\.com/beacon\.min\.js'[^>]*></script>(<!-- Cloudflare Pages Analytics -->)?|<!-- Cloudflare Pages Analytics -->")


def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (mirror)", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def save(path, data):
    rel = path.lstrip("/")
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    full = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "wb") as f:
        f.write(data)


def clean_html(b):
    return BEACON.sub("", b.decode("utf-8")).encode("utf-8")


sitemap = get("/sitemap.xml").decode()
pages = [u.replace(BASE, "") for u in re.findall(r"<loc>([^<]+)</loc>", sitemap)]
imgs = set()
for p in pages + ["/404.html"]:
    html = clean_html(get(p))
    save(p, html)
    for m in re.findall(r"img/([A-Za-z0-9_\-.]+\.(?:webp|jpg|jpeg|png|svg))", html.decode()):
        imgs.add("/img/" + m)
for p in STATIC:
    if p == "/404.html":
        continue
    save(p, get(p))
for p in sorted(imgs):
    save(p, get(p))
print(f"mirrored {len(pages)} pages, {len(imgs)} images, {len(STATIC)} static files")
