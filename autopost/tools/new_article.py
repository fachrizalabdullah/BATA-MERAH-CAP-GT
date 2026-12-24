"""Buat satu halaman artikel dari template situs, lalu perbarui /panduan/, sitemap.xml, llms.txt
dan tambahkan tautan "Baca juga" di halaman terkait.

Pakai:  python autopost/tools/new_article.py spec.json [--date 2026-12-13]

spec.json:
{
  "slug": "apa-itu-bata-merah",            # huruf kecil, angka, tanda minus
  "title": "Apa Itu Bata Merah? Pengertian dan Kegunaannya | Cap GT",   # <title>, maks ~60 karakter
  "headline": "Apa Itu Bata Merah? Pengertian dan Kegunaannya",
  "description": "...",                     # 120-155 karakter
  "crumb": "Apa Itu Bata Merah",
  "h1": "Apa Itu <em>Bata Merah</em>?",      # boleh <em>
  "intro": "...",                           # 1-2 kalimat
  "image": "bata-merah-press-cap-gt.webp",   # salah satu file di site/img/
  "alt": "...",
  "body_html": "<h2>..</h2><p>..</p>...",    # isi artikel TANPA FAQ dan tanpa paragraf penutup
  "faq": [["Pertanyaan?", "Jawaban."], ...], # 3-5 pasang, teks polos
  "card_desc": "...",                       # 1 kalimat untuk kartu di /panduan/ dan llms.txt
  "related": ["/harga-bata-merah-bogor/"]    # 1-3 halaman lama yang diberi tautan ke artikel ini
}
"""
import datetime, html, json, os, re, sys

SITE = "site"
BASE = "https://batamerahcapgt.pages.dev"
TPL_SLUG = "ciri-bata-merah-berkualitas"
MAX_BACA_JUGA = 8  # batas tautan "Baca juga" per halaman lama
CLOSE = ('<p>Butuh bata untuk proyek Anda? Lihat <a href="../harga-bata-merah-bogor/">harga bata merah terbaru</a>, '
         'kenali <a href="../bata-merah-press/">bata merah press</a>, beli langsung dari '
         '<a href="../bata-merah-leuwiliang/">pabrik bata merah di Leuwiliang</a>, '
         'atau hitung dulu dengan <a href="../#hitung">kalkulator bata</a>.</p>')
LD = re.compile(r'<script type="application/ld\+json">([\s\S]*?)</script>\n?')


def rd(p):
    with open(os.path.join(SITE, p), encoding="utf-8") as f:
        return f.read()


def wr(p, s):
    full = os.path.join(SITE, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(s)


def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def fail(msg):
    print("GAGAL:", msg)
    sys.exit(1)


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    date = sys.argv[sys.argv.index("--date") + 1] if "--date" in sys.argv else datetime.date.today().isoformat()
    s = spec
    slug = s["slug"]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        fail("slug tidak valid")
    if os.path.exists(os.path.join(SITE, slug, "index.html")):
        fail("halaman sudah ada: " + slug)
    if not os.path.exists(os.path.join(SITE, "img", s["image"])):
        fail("gambar tidak ada: " + s["image"])
    if not (3 <= len(s["faq"]) <= 6):
        fail("faq harus 3-6 pasang")
    words = len(text(s["body_html"]).split())
    if words < 1000:
        fail(f"isi terlalu pendek ({words} kata, minimal 1000)")
    semua = " ".join([s["title"], s["headline"], s["description"], s["crumb"], s["h1"], s["intro"], s["alt"],
                      s["card_desc"], s["body_html"]] + [q + " " + a for q, a in s["faq"]])
    if re.search(r"\bbatu\b", html.unescape(re.sub(r"<[^>]+>", " ", semua)), re.I):
        fail('kata "batu" tidak boleh dipakai (pakai "bata merah" atau "bata")')
    url = f"{BASE}/{slug}/"
    tpl = rd(f"{TPL_SLUG}/index.html")
    tpl_ld = [json.loads(m) for m in LD.findall(tpl)]
    E = html.escape
    h = tpl
    h = re.sub(r"<title>[\s\S]*?</title>", lambda m: f"<title>{E(s['title'], quote=False)}</title>", h, count=1)
    h = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + E(s["description"]) + m.group(2), h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + E(s["title"]) + m.group(2), h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + E(s["description"]) + m.group(2), h, count=1)
    h = h.replace(TPL_SLUG, slug)
    h = LD.sub("", h)
    art = next(o for o in tpl_ld if o.get("@type") == "Article")
    art.update(headline=s["headline"], description=s["description"], image=f"{BASE}/img/{s['image']}",
               datePublished=date, dateModified=date, mainEntityOfPage=url, url=url)
    bc = next(o for o in tpl_ld if o.get("@type") == "BreadcrumbList")
    last = bc["itemListElement"][-1]
    last["name"] = s["crumb"]
    if isinstance(last.get("item"), dict):
        last["item"]["@id"] = url
    else:
        last["item"] = url
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    lds = "\n".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in (art, bc, faq))
    h = h.replace("</head>", lds + "\n</head>", 1)
    h = re.sub(r'(<nav class="crumb"[^>]*>[\s\S]*?</a>) / [^<]*(</nav>)', lambda m: m.group(1) + " / " + E(s["crumb"]) + m.group(2), h, count=1)
    head = ('<section class="head">\n    <div>\n      <span class="kicker">Panduan</span>\n'
            f'      <h1>{s["h1"]}</h1>\n      <p class="intro">{E(s["intro"], quote=False)}</p>\n'
            '      <p class="meta">Bata Merah Cap GT · Leuwiliang, Bogor · Sejak 2005</p>\n    </div>\n'
            f'    <figure><img src="../img/{s["image"]}" alt="{E(s["alt"])}" fetchpriority="high"></figure>\n  </section>')
    h = re.sub(r'<section class="head">[\s\S]*?</section>', lambda m: head, h, count=1)
    faq_html = '<div class="faq">' + "".join(
        f'<details{" open" if i == 0 else ""}><summary>{E(q, quote=False)}</summary><p>{E(a, quote=False)}</p></details>'
        for i, (q, a) in enumerate(s["faq"])) + "</div>"
    body = f'<article class="prose">{s["body_html"]}{CLOSE}<h2>Pertanyaan umum</h2>{faq_html}</article>'
    h = re.sub(r'<article class="prose">[\s\S]*?</article>', lambda m: body, h, count=1)
    # pemeriksaan
    for o in LD.findall(h):
        json.loads(o)
    if "7 Ciri" in h or TPL_SLUG in h:
        fail("sisa isi template masih ada")
    if h.count("<h1") != 1:
        fail("h1 harus satu")
    wr(f"{slug}/index.html", h)
    changed = [f"/{slug}/"]

    # /panduan/
    pn = rd("panduan/index.html")
    card = re.search(r'<a class="rel" href="\.\./' + TPL_SLUG + r'/">[\s\S]*?</a>', pn)
    if card and f"../{slug}/" not in pn:
        c = card.group(0).replace(TPL_SLUG, slug)
        c = re.sub(r'<img src="[^"]*" alt="[^"]*"', lambda m: f'<img src="../img/{s["image"]}" alt="{E(s["crumb"])}"', c)
        c = re.sub(r"<h3>[\s\S]*?</h3>", lambda m: f"<h3>{E(s['headline'], quote=False)}</h3>", c)
        c = re.sub(r'(<p style="[^"]*">)[\s\S]*?(</p>)', lambda m: m.group(1) + E(s["card_desc"], quote=False) + m.group(2), c)
        ends = list(re.finditer(r"</a>\s*</div>\s*</section>", pn))
        if ends:
            pos = ends[-1].start() + 4
            pn = pn[:pos] + c + pn[pos:]
            wr("panduan/index.html", pn)
            changed.append("/panduan/")

    # halaman terkait: "Baca juga"
    for rel in s.get("related", [])[:3]:
        p = rel.strip("/") + "/index.html"
        if not os.path.exists(os.path.join(SITE, p)):
            continue
        ph = rd(p)
        if f"../{slug}/" in ph or "<h2>Pertanyaan umum</h2>" not in ph:
            continue
        if ph.count("<p>Baca juga: ") >= MAX_BACA_JUGA:
            continue
        link = f'<p>Baca juga: <a href="../{slug}/">{E(s["headline"], quote=False)}</a>.</p>'
        ph = ph.replace("<h2>Pertanyaan umum</h2>", link + "<h2>Pertanyaan umum</h2>", 1)
        wr(p, ph)
        changed.append("/" + rel.strip("/") + "/")

    # sitemap.xml
    sm = rd("sitemap.xml")
    for c in changed[1:]:
        sm = re.sub(r"(<loc>" + re.escape(BASE + c) + r"</loc><lastmod>)[^<]*", lambda m: m.group(1) + date, sm)
    sm = sm.replace("</urlset>", f"<url><loc>{url}</loc><lastmod>{date}</lastmod><priority>0.7</priority></url>\n</urlset>")
    wr("sitemap.xml", sm)
    changed.append("/sitemap.xml")

    # llms.txt
    ll = rd("llms.txt").split("\n")
    idx = max(i for i, l in enumerate(ll) if l.startswith("- [") and BASE in l)
    ll.insert(idx + 1, f"- [{s['headline']}]({url}): {s['card_desc']}")
    wr("llms.txt", "\n".join(ll))

    print(f"OK {url} ({words} kata). Diubah: {', '.join(changed)}")


main()
