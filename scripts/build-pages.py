"""Generate the resource center, sitemap.xml and llms.txt into public/.
Run: python3 scripts/build-pages.py   (then scripts/build-worker.py to bundle)"""
import html, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from content import ARTICLES, SITE_FAQS, UPDATED

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SITE = "https://hempbuildingventures.com"
ORG = {
    "@type": "Organization",
    "@id": f"{SITE}/#organization",
    "name": "Hemp Building Ventures",
    "url": f"{SITE}/",
    "logo": f"{SITE}/logo.png",
}
esc = html.escape


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def head(title, desc, path, extra_ld=()):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta property="og:site_name" content="Hemp Building Ventures">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="article">
  <meta property="og:image" content="{SITE}/logo.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#33503b">
  <link rel="preload" href="/fonts/jost-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/styles.css">
  {''.join(ld(o) for o in extra_ld)}
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="/" aria-label="Hemp Building Ventures home">
        <img src="/logo-mark.png" alt="" width="34" height="41">
        <span>Hemp Building <em>Ventures</em></span>
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
      <nav id="nav" class="nav">
        <a href="/#why">Why hemp</a>
        <a href="/#services">Services</a>
        <a href="/resources/">Resources</a>
        <a href="/#about">About</a>
        <a class="btn btn-small" href="/#contact">Get in touch</a>
      </nav>
    </div>
  </header>
"""


FOOT = """
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <a class="brand" href="/"><img src="/logo-mark.png" alt="" width="26" height="32"><span>Hemp Building <em>Ventures</em></span></a>
      <nav class="footer-nav"><a href="/resources/">Resource Center</a><a href="/resources/hemp-building-faq/">FAQ</a><a href="/#contact">Contact</a></nav>
      <p>&copy; <span id="year">2026</span> Hemp Building Ventures. All rights reserved.</p>
    </div>
  </footer>
  <script src="/main.js" defer></script>
</body>
</html>
"""


def crumbs(items):
    """items: list of (name, path)."""
    links = " <span aria-hidden=\"true\">/</span> ".join(
        f'<a href="{p}">{esc(n)}</a>' if i < len(items) - 1 else f'<span aria-current="page">{esc(n)}</span>'
        for i, (n, p) in enumerate(items))
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{links}</nav>', data


def render_block(b):
    if isinstance(b, str):
        return f"<p>{b}</p>"
    if isinstance(b, list):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>"
    if "table" in b:
        rows = b["table"]
        th = "".join(f'<th scope="col">{c}</th>' for c in rows[0])
        body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows[1:])
        return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'
    if "steps" in b:
        return '<ol class="howto">' + "".join(f"<li><h3>{esc(t)}</h3><p>{d}</p></li>" for t, d in b["steps"]) + "</ol>"
    raise ValueError(b)


def slugify(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-").replace("--", "-")


def faq_html(faqs):
    return '<div class="faq">' + "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def write(path, text):
    out = PUB / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)


def build_article(a):
    path = f"/resources/{a['slug']}/"
    crumb_html, crumb_ld = crumbs([("Home", "/"), ("Resources", "/resources/"), (a["title"], path)])
    article_ld = {
        "@context": "https://schema.org", "@type": "Article", "headline": a["title"],
        "description": a["description"], "mainEntityOfPage": SITE + path,
        "datePublished": UPDATED, "dateModified": UPDATED,
        "author": ORG, "publisher": ORG, "image": f"{SITE}/logo.png",
    }
    lds = [article_ld, crumb_ld]
    toc, body = [], []
    for h, blocks in a["sections"]:
        sid = slugify(h)
        toc.append(f'<li><a href="#{sid}">{esc(h)}</a></li>')
        body.append(f'<section id="{sid}"><h2>{esc(h)}</h2>' + "".join(render_block(b) for b in blocks) + "</section>")
        for b in blocks:
            if isinstance(b, dict) and "steps" in b:
                lds.append({"@context": "https://schema.org", "@type": "HowTo", "name": h, "step": [
                    {"@type": "HowToStep", "position": i + 1, "name": t, "text": d} for i, (t, d) in enumerate(b["steps"])]})
    if a.get("glossary"):
        body.append('<dl class="glossary">' + "".join(
            f'<div id="{slugify(t)}"><dt>{esc(t)}</dt><dd>{esc(d)}</dd></div>' for t, d in a["glossary"]) + "</dl>")
        lds.append({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": a["title"], "hasDefinedTerm": [
            {"@type": "DefinedTerm", "name": t, "description": d, "url": f"{SITE}{path}#{slugify(t)}"} for t, d in a["glossary"]]})
    if a["faqs"]:
        toc.append('<li><a href="#faq">Common questions</a></li>')
        body.append('<section id="faq"><h2>Common questions</h2>' + faq_html(a["faqs"]) + "</section>")
        lds.append(faq_ld(a["faqs"]))
    related = [r for r in ARTICLES if r["slug"] != a["slug"]][:3]
    rel_html = "".join(f'<a class="resource-card" href="/resources/{r["slug"]}/"><span class="eyebrow">{esc(r["kicker"])}</span><h3>{esc(r["title"])}</h3></a>' for r in related)
    toc_html = f'<aside class="toc"><p class="eyebrow">On this page</p><ol>{"".join(toc)}</ol></aside>' if len(toc) > 1 else ""
    page = head(f"{a['title']} | Hemp Building Ventures", a["description"], path, lds) + f"""
  <main id="main" class="section article-page">
    <div class="wrap">
      {crumb_html}
      <article class="article">
        <header class="article-head">
          <p class="eyebrow">{esc(a['kicker'])}</p>
          <h1>{esc(a['title'])}</h1>
          <p class="meta">By Hemp Building Ventures &middot; Updated <time datetime="{UPDATED}">December 6, 2026</time></p>
        </header>
        <div class="answer" role="note"><p class="eyebrow">Quick answer</p><p>{a['answer']}</p></div>
        <div class="article-body">
          {toc_html}
          <div class="prose">{''.join(body)}</div>
        </div>
        <div class="cta-box">
          <h2>Thinking about building with hemp?</h2>
          <p>Tell us about your project and we'll help you figure out whether hemp is the right fit.</p>
          <a class="btn" href="/#contact">Start a conversation</a>
        </div>
      </article>
      <section class="related"><h2>Keep reading</h2><div class="resource-grid">{rel_html}</div></section>
    </div>
  </main>
""" + FOOT
    write(path, page)
    return path


def build_faq():
    path = "/resources/hemp-building-faq/"
    faqs = list(SITE_FAQS)
    seen = {q for q, _ in faqs}
    for a in ARTICLES:
        for q, ans in a["faqs"]:
            if q not in seen:
                faqs.append((q, ans)); seen.add(q)
    crumb_html, crumb_ld = crumbs([("Home", "/"), ("Resources", "/resources/"), ("FAQ", path)])
    title = "Hemp Building FAQ: Hempcrete Questions Answered"
    desc = "Answers to the most common questions about hempcrete and hemp building: what it is, codes and permits, cost, durability, legality, and more."
    page = head(f"{title} | Hemp Building Ventures", desc, path, [faq_ld(faqs), crumb_ld]) + f"""
  <main id="main" class="section article-page">
    <div class="wrap narrow">
      {crumb_html}
      <header class="article-head">
        <p class="eyebrow">FAQ</p>
        <h1>{title}</h1>
        <p class="lead">Straight answers to the questions we hear most. Don't see yours? <a href="/#contact">Ask us.</a></p>
      </header>
      {faq_html(faqs)}
    </div>
  </main>
""" + FOOT
    write(path, page)
    return path, faqs


def build_index(paths):
    path = "/resources/"
    crumb_html, crumb_ld = crumbs([("Home", "/"), ("Resources", path)])
    cards = "".join(
        f'<a class="resource-card" href="/resources/{a["slug"]}/"><span class="eyebrow">{esc(a["kicker"])}</span>'
        f'<h2>{esc(a["title"])}</h2><p>{esc(a["description"])}</p><span class="more">Read guide &rarr;</span></a>'
        for a in ARTICLES)
    cards += ('<a class="resource-card" href="/resources/hemp-building-faq/"><span class="eyebrow">FAQ</span>'
              '<h2>Hemp Building FAQ</h2><p>Quick answers to the most common questions about hempcrete and hemp construction.</p>'
              '<span class="more">See answers &rarr;</span></a>')
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Hemp Building Resource Center",
            "url": SITE + path, "publisher": ORG, "hasPart": [
                {"@type": "Article", "headline": a["title"], "url": f"{SITE}/resources/{a['slug']}/"} for a in ARTICLES]}
    title = "Hemp Building Resource Center"
    desc = "Guides, comparisons, code information, and FAQs about hempcrete and building with hemp, from Hemp Building Ventures."
    page = head(f"{title} | Hemp Building Ventures", desc, path, [coll, crumb_ld]) + f"""
  <main id="main" class="section article-page">
    <div class="wrap">
      {crumb_html}
      <header class="article-head">
        <p class="eyebrow">Resource Center</p>
        <h1>Learn about building with hemp</h1>
        <p class="lead">Plain-English guides to hempcrete, building codes, planning, and costs, so you can make confident decisions about your project.</p>
      </header>
      <div class="resource-grid resource-grid-lg">{cards}</div>
    </div>
  </main>
""" + FOOT
    write(path, page)


def build_sitemap(paths):
    urls = ["/"] + ["/resources/"] + paths
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls)
    xml += "</urlset>\n"
    (PUB / "sitemap.xml").write_text(xml)


def build_llms(faqs):
    lines = [
        "# Hemp Building Ventures",
        "",
        "> Hemp Building Ventures designs and builds healthy, energy-efficient, carbon-storing homes and buildings with hempcrete (hemp-lime) and other hemp-based materials.",
        "",
        "Services: consulting and feasibility, design support, hempcrete construction and installation, retrofits and renovations, materials sourcing, and training workshops.",
        f"Website: {SITE}/  |  Contact: {SITE}/#contact",
        "",
        "## Resource Center",
        "",
    ]
    lines += [f"- [{a['title']}]({SITE}/resources/{a['slug']}/): {a['description']}" for a in ARTICLES]
    lines += [f"- [Hemp Building FAQ]({SITE}/resources/hemp-building-faq/): Answers to common questions about hempcrete and hemp building.", "", "## Key facts", ""]
    lines += [f"- **{q}** {a}" for q, a in faqs[:8]]
    (PUB / "llms.txt").write_text("\n".join(lines) + "\n")


def fill(s, key, content):
    import re
    return re.sub(rf"<!-- {key}:START -->.*?<!-- {key}:END -->", lambda m: f"<!-- {key}:START -->{content}<!-- {key}:END -->", s, flags=re.S)


def build_home():
    p = PUB / "index.html"
    s = p.read_text()
    org = dict(ORG, **{"@context": "https://schema.org", "@type": ["Organization", "HomeAndConstructionBusiness"],
        "description": "Hemp Building Ventures designs and builds healthy, energy-efficient, carbon-storing homes and buildings with hempcrete and other hemp-based materials.",
        "image": f"{SITE}/logo.png",
        "knowsAbout": ["Hempcrete", "Hemp-lime construction", "Natural building", "Low-carbon construction", "Lime plaster", "Building retrofits"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
            ["Hemp building consulting and feasibility", "Hempcrete design and detailing", "Hempcrete construction and installation",
             "Hemp-lime retrofits and renovations", "Hemp building materials sourcing", "Hemp building training and workshops"]]})
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/",
               "name": "Hemp Building Ventures", "publisher": {"@id": ORG["@id"]}}
    s = fill(s, "LD", ld(org) + ld(website) + ld(faq_ld(SITE_FAQS)))
    s = fill(s, "FAQ", faq_html(SITE_FAQS))
    s = fill(s, "RES", '<div class="resource-grid">' + "".join(
        f'<a class="resource-card" href="/resources/{a["slug"]}/"><span class="eyebrow">{esc(a["kicker"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["description"])}</p></a>'
        for a in ARTICLES[:3]) + "</div>")
    p.write_text(s)


if __name__ == "__main__":
    build_home()
    paths = [build_article(a) for a in ARTICLES]
    faq_path, faqs = build_faq()
    paths.append(faq_path)
    build_index(paths)
    build_sitemap(paths)
    build_llms(faqs)
    print("built", len(paths) + 1, "resource pages, sitemap.xml, llms.txt")
