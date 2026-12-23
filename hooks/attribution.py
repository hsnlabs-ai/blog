import json
import re
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ROUTES_MAP_FILE = BASE_DIR / "i18n" / "routes-map.json"

ROUTES_MAP = {}
if ROUTES_MAP_FILE.exists():
    try:
        with open(ROUTES_MAP_FILE, "r", encoding="utf-8") as f:
            ROUTES_MAP = json.load(f)
    except Exception:
        ROUTES_MAP = {}

EN_TO_PT_MAP = {}
PT_TO_EN_MAP = {}
for post in ROUTES_MAP.get("blog_posts", []):
    s_en = post.get("slug_en")
    s_pt = post.get("slug_pt")
    if s_en and s_pt:
        EN_TO_PT_MAP[s_en] = s_pt
        PT_TO_EN_MAP[s_pt] = s_en

CANVAS_BANNER_EN_SLUGS = {
    "autonomous-negotiations-collections-contracts",
    "balance-sheet-guard-bpo-extinction",
    "bpo-replacement-matrix",
    "braintrust-evals-cicd-langgraph-agent-architecture",
    "buy-versus-build-b2b-enterprise-crm",
    "c-suite-margin-protection-playbook",
    "chatbot-vs-agent",
    "cleveland-clinic-case-study-operational-agents",
    "collapse-of-legacy-rpa",
    "cost-legacy-it",
    "databricks-lakehouse-unity-catalog-langgraph-agent-architecture",
    "death-of-tier-1-erp-helpdesk",
    "five-day-architecture-sprint",
    "how-to-build-an-enterprise-ontology-from-scratch",
    "how-to-build-operational-ontology-python-mcp",
    "integration-drift",
    "llm-as-judge-fallacy",
    "ontology-vs-database-schema",
    "ontology-vs-knowledge-graph",
    "palantir-aip-bootcamp-operational-ontology",
    "what-is-agent-harness-production",
    "langchain-vs-langgraph-vs-deep-agents",
    "what-are-ai-agents-enterprise-production",
    "context-engineering-enterprise-agents",
    "loop-engineering-controlling-agent-costs",
    "langsmith-evals-production-agents",
    "end-of-stable-work-hybrid-agentic-workforce",
    "end-of-saas-per-seat-pricing-2027",
    "regulated-professions-ai-agents-council-accountability",
    "from-ai-user-to-agent-manager-cpf-accountability",
    "why-tokens-cost-two-percent-and-software-ip-collapses",
    "why-shopping-agents-failed-black-friday-2026",
    "agents-vs-post-quantum-cryptography-cbom-auditing",
    "hermes-agent-v1-olympus-release-openclaw-future-of-work",
}
CANVAS_BANNER_PT_SLUGS = {
    EN_TO_PT_MAP[s] for s in CANVAS_BANNER_EN_SLUGS if s in EN_TO_PT_MAP
}

def inject_canvas_banner(html, is_pt, slug):
    if 'class="hsn-canvas-banner"' in html:
        return html
    if is_pt:
        dest_url = "https://hsnlabs.ai/canvas/"
        thumb_src = "../../../assets/diagrams/canvas_processos_thumb.png"
        title = "Mapeie seu próximo agente antes da primeira linha de código"
        body = "Estruture ontologia operacional, limites de autonomia e retorno na DRE em dez blocos no The Agentic Canvas™ direto no navegador."
        cta_label = "Abrir The Agentic Canvas™ →"
        lang_attr = "pt-BR"
    else:
        dest_url = "https://hsnlabs.ai/en/canvas/"
        thumb_src = "../../assets/diagrams/canvas_processos_thumb.png"
        title = "Map your next agent before writing a single line of code"
        body = "Define operational ontology, autonomy boundaries, and P&amp;L return across ten structured blocks in The Agentic Canvas™ directly in your browser."
        cta_label = "Open The Agentic Canvas™ →"
        lang_attr = "en"

    banner_html = (
        f'\n<aside class="hsn-canvas-banner" aria-label="The Agentic Canvas">\n'
        f'  <div class="hsn-canvas-banner-copy">\n'
        f'    <h3 class="hsn-canvas-banner-title">{title}</h3>\n'
        f'    <p class="hsn-canvas-banner-desc">{body}</p>\n'
        f'    <a href="{dest_url}" class="hsn-canvas-banner-cta" data-canvas-cta="banner_modelo_1" data-article-slug="{slug}" data-page-lang="{lang_attr}">{cta_label}</a>\n'
        f'  </div>\n'
        f'  <div class="hsn-canvas-banner-thumb">\n'
        f'    <img src="{thumb_src}" alt="The Agentic Canvas" loading="lazy">\n'
        f'  </div>\n'
        f'</aside>\n'
    )

    h2_matches = list(re.finditer(r'<h2\b', html))
    if h2_matches:
        pos = h2_matches[-1].start()
        return html[:pos] + banner_html + html[pos:]
    hr_matches = list(re.finditer(r'<hr\b', html))
    if hr_matches:
        pos = hr_matches[-1].start()
        return html[:pos] + banner_html + html[pos:]
    return html + banner_html

def insert_newsletter_interstitial(markdown, is_pt=False):
    if ("Agentes [×] Gente" in markdown or "[Agentes] x [a Gente]" in markdown or "AI Agents Hub" in markdown) and "newsletter-follow" in markdown:
        return markdown

    if is_pt:
        note = """
> **AI Agents Hub** — Agentic AI fora do hype: análise de sistemas em produção, carreira e desenvolvimento. Edições publicadas na newsletter de Hugo S. Nascimento no LinkedIn com mais de 1.700 assinantes. [Acompanhar no LinkedIn ↗](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7397999984089935872)
"""
    else:
        note = """
> **AI Agents Hub** — Agentic AI beyond the hype: production systems analysis, architecture, and engineering careers. Field notes published in Hugo S. Nascimento's LinkedIn newsletter with over 1,700 subscribers. [Follow on LinkedIn ↗](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7397999984089935872)
"""

    h2_matches = list(re.finditer(r'^##\s+', markdown, re.MULTILINE))
    if len(h2_matches) >= 2:
        idx = max(1, len(h2_matches) // 2)
        pos = h2_matches[idx].start()
        return markdown[:pos] + note + "\n\n" + markdown[pos:]
    else:
        paragraphs = re.split(r'\n\s*\n', markdown)
        if len(paragraphs) > 3:
            paragraphs.insert(3, note)
            return "\n\n".join(paragraphs)
        else:
            return markdown + "\n\n" + note

def on_page_markdown(markdown, page, config, files):
    src_uri = page.file.src_uri
    dest = page.file.dest_uri
    if dest.endswith("index.html"):
        dest = dest[:-10]
    canonical_url = f"https://hsnlabs.ai/blog/{dest}"
    if not canonical_url.endswith("/"):
        canonical_url += "/"

    if src_uri.startswith("post/"):
        if "originally published on" not in markdown:
            attribution = f"""

---

*Article originally published on [hsnlabs]({canonical_url}). Author: [Hugo S. Nascimento](https://hsnlabs.ai).*
"""
            markdown = markdown + attribution
        return insert_newsletter_interstitial(markdown, is_pt=False)

    if src_uri.startswith("pt/post/"):
        if "publicado originalmente em" not in markdown:
            attribution = f"""

---

*Artigo publicado originalmente em [hsnlabs]({canonical_url}). Autor: [Hugo S. Nascimento](https://hsnlabs.ai).*
"""
            markdown = markdown + attribution
        return insert_newsletter_interstitial(markdown, is_pt=True)

    return markdown

def on_page_content(html, page, config, files):
    src_uri = page.file.src_uri
    dest = page.file.dest_uri
    if dest.endswith("index.html"):
        dest = dest[:-10]
    canonical_url = f"https://hsnlabs.ai/blog/{dest}"
    if not canonical_url.endswith("/"):
        canonical_url += "/"

    hreflang_tags = []
    lang = "en"

    if src_uri.startswith("post/"):
        slug = Path(src_uri).stem
        if slug in CANVAS_BANNER_EN_SLUGS or page.meta.get("canvas_banner"):
            html = inject_canvas_banner(html, is_pt=False, slug=slug)
        slug_pt = EN_TO_PT_MAP.get(slug)
        hreflang_tags.append(f'<link rel="alternate" hreflang="en" href="{canonical_url}">')
        if slug_pt:
            pt_url = f"https://hsnlabs.ai/blog/pt/post/{slug_pt}/"
            hreflang_tags.append(f'<link rel="alternate" hreflang="pt-BR" href="{pt_url}">')
        hreflang_tags.append(f'<link rel="alternate" hreflang="x-default" href="{canonical_url}">')

    elif src_uri.startswith("pt/post/"):
        lang = "pt-BR"
        slug_pt = Path(src_uri).stem
        if slug_pt in CANVAS_BANNER_PT_SLUGS or page.meta.get("canvas_banner"):
            html = inject_canvas_banner(html, is_pt=True, slug=slug_pt)
        slug_en = PT_TO_EN_MAP.get(slug_pt)
        if slug_en:
            en_url = f"https://hsnlabs.ai/blog/post/{slug_en}/"
            hreflang_tags.append(f'<link rel="alternate" hreflang="en" href="{en_url}">')
            hreflang_tags.append(f'<link rel="alternate" hreflang="x-default" href="{en_url}">')
        hreflang_tags.append(f'<link rel="alternate" hreflang="pt-BR" href="{canonical_url}">')

    elif src_uri == "index.md":
        hreflang_tags.append('<link rel="alternate" hreflang="en" href="https://hsnlabs.ai/blog/">')
        hreflang_tags.append('<link rel="alternate" hreflang="pt-BR" href="https://hsnlabs.ai/blog/pt/">')
        hreflang_tags.append('<link rel="alternate" hreflang="x-default" href="https://hsnlabs.ai/blog/">')

    elif src_uri == "pt/index.md":
        lang = "pt-BR"
        hreflang_tags.append('<link rel="alternate" hreflang="en" href="https://hsnlabs.ai/blog/">')
        hreflang_tags.append('<link rel="alternate" hreflang="pt-BR" href="https://hsnlabs.ai/blog/pt/">')
        hreflang_tags.append('<link rel="alternate" hreflang="x-default" href="https://hsnlabs.ai/blog/">')

    injected_meta = ""
    if hreflang_tags:
        injected_meta = "\n" + "\n".join(hreflang_tags) + "\n"

    if src_uri.startswith("post/") or src_uri.startswith("pt/post/"):
        img_meta = page.meta.get("image")
        if img_meta:
            img_url = img_meta if str(img_meta).startswith("http") else f"https://hsnlabs.ai/blog/{str(img_meta).lstrip('/')}"
        else:
            img_url = "https://hsnlabs.ai/blog/assets/brand/og-image.png"

        schema_data = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": page.title,
            "url": canonical_url,
            "description": page.meta.get("description", page.title),
            "inLanguage": lang,
            "image": [img_url],
            "mainEntityOfPage": {
                "@type": "WebPage",
                "@id": canonical_url
            },
            "author": {
                "@type": "Person",
                "name": page.meta.get("author", "Hugo S. Nascimento"),
                "url": "https://hsnlabs.ai",
                "jobTitle": "Founder & CPTO",
                "sameAs": [
                    "https://www.linkedin.com/in/hugosoaresnascimento/",
                    "https://www.linkedin.com/newsletters/agentes-x-a-gente-7397999984089935872/",
                    "https://github.com/hugonotnice"
                ]
            },
            "publisher": {
                "@type": "Organization",
                "name": "hsnlabs",
                "url": "https://hsnlabs.ai",
                "logo": {
                    "@type": "ImageObject",
                    "url": "https://hsnlabs.ai/assets/brand/lockups/hsnlabs-lockup-horizontal-light.png"
                }
            }
        }
        if page.meta.get("date"):
            pub_date = str(page.meta["date"])
            schema_data["datePublished"] = pub_date
            schema_data["dateModified"] = str(page.meta.get("updated") or pub_date)
        if page.meta.get("category"):
            schema_data["articleSection"] = str(page.meta["category"])
        if page.meta.get("keywords"):
            kw_val = page.meta["keywords"]
            schema_data["keywords"] = ", ".join(str(t) for t in kw_val) if isinstance(kw_val, list) else str(kw_val)
        elif page.meta.get("tags"):
            schema_data["keywords"] = ", ".join(str(t) for t in page.meta["tags"])

        json_ld = f'\n<script type="application/ld+json">\n{json.dumps(schema_data, ensure_ascii=False, indent=2)}\n</script>\n'
        return html + injected_meta + json_ld

    return html + injected_meta

def on_env(env, config, files):
    def fmt_date(date_val, is_pt=False):
        if not date_val:
            return ""
        raw = re.sub(r'<[^>]+>', '', str(date_val)).strip()
        d = None
        for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y", "%d/%m/%Y"):
            try:
                sample = raw[:10] if fmt in ("%Y-%m-%d", "%d/%m/%Y") else raw
                d = datetime.strptime(sample, fmt).date()
                break
            except Exception:
                continue
        if d is None:
            return raw
        if is_pt:
            return d.strftime("%d/%m/%Y")
        return d.strftime("%b ") + str(d.day) + d.strftime(", %Y")
    env.globals["fmt_date"] = fmt_date
    env.filters["fmt_date"] = fmt_date

    def days_ago(date_val, is_pt=False):
        if not date_val:
            return ""
        try:
            d_str = str(date_val)[:10]
            d = datetime.strptime(d_str, "%Y-%m-%d").date()
            today = datetime.now().date()
            delta = (today - d).days
            if is_pt:
                if delta <= 0:
                    return "postado hoje"
                elif delta == 1:
                    return "há 1 dia"
                else:
                    return f"há {delta} dias"
            else:
                if delta <= 0:
                    return "posted today"
                elif delta == 1:
                    return "1 day ago"
                else:
                    return f"{delta} days ago"
        except Exception:
            return ""
    env.filters["days_ago"] = days_ago

    def alt_lang_url(page):
        if not page or not getattr(page, "file", None):
            return ""
        src_uri = page.file.src_uri
        if src_uri.startswith("pt/post/"):
            slug_pt = Path(src_uri).stem
            slug_en = PT_TO_EN_MAP.get(slug_pt)
            return f"post/{slug_en}/" if slug_en else ""
        if src_uri.startswith("post/"):
            slug_en = Path(src_uri).stem
            slug_pt = EN_TO_PT_MAP.get(slug_en)
            return f"pt/post/{slug_pt}/" if slug_pt else "pt/"
        if src_uri.startswith("pt/"):
            return ""
        return "pt/"

    env.globals["alt_lang_url"] = alt_lang_url

    import yaml
    pt_posts_meta = []
    pt_dir = BASE_DIR / "docs" / "pt" / "post"
    if pt_dir.exists():
        for f in sorted(pt_dir.glob("*.md")):
            try:
                parts = f.read_text(encoding="utf-8").split("---")
                if len(parts) >= 3:
                    m = yaml.safe_load(parts[1]) or {}
                    pt_posts_meta.append({
                        "title": m.get("title", f.stem),
                        "date": str(m.get("date", "")),
                        "url": f"pt/post/{f.stem}/",
                    })
            except Exception:
                pass
    pt_posts_meta.sort(key=lambda x: x["date"], reverse=True)
    env.globals["pt_recent_posts"] = pt_posts_meta
    env.globals["pt_categories"] = [
        {"key": "Agentic AI", "label": "Agentic AI"},
        {"key": "Why Agents Fail", "label": "Por Que Agentes Falham"},
        {"key": "Future of Work", "label": "O Futuro do Trabalho"},
    ]
    en_posts_tldr = {}
    en_dir = BASE_DIR / "docs" / "post"
    if en_dir.exists():
        for f in sorted(en_dir.glob("*.md")):
            try:
                parts = f.read_text(encoding="utf-8").split("---")
                if len(parts) >= 3:
                    m = yaml.safe_load(parts[1]) or {}
                    val = str(m.get("tldr") or m.get("description") or "").strip()
                    if val:
                        en_posts_tldr[f"post/{f.stem}/"] = val
                        en_posts_tldr[f"/blog/post/{f.stem}/"] = val
                        en_posts_tldr[f.stem] = val
            except Exception:
                pass
    env.globals["en_posts_tldr"] = en_posts_tldr
    return env

def on_post_build(config):
    site_dir = Path(config.site_dir)
    hub_tag = '<atom:link href="https://pubsubhubbub.appspot.com/" rel="hub" type="application/rss+xml"/>'

    for rss_name in ["feed_rss_created.xml", "feed_rss_updated.xml"]:
        rss_path = site_dir / rss_name
        if rss_path.exists():
            content = rss_path.read_text(encoding="utf-8")
            content = re.sub(r'&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)', '&amp;', content)
            content = content.replace("<url>None</url>", "<url>https://hsnlabs.ai/blog/assets/brand/symbol/symbol-square-pure-cyan.png</url>")
            if 'rel="hub"' not in content:
                content = re.sub(
                    r'(<atom:link [^>]*rel="self"[^>]*/>)',
                    r'\1 ' + hub_tag,
                    content
                )
            rss_path.write_text(content, encoding="utf-8")

    # 1. Generate clean canonical redirect stubs for legacy /blog/writing/<slug>/ URLs
    writing_dir = site_dir / "writing"
    writing_dir.mkdir(parents=True, exist_ok=True)
    writing_root_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Redirecting... | hsnlabs</title>
  <link rel="canonical" href="https://hsnlabs.ai/blog/">
  <meta http-equiv="refresh" content="0; url=/blog/">
  <script>window.location.replace("/blog/" + window.location.search + window.location.hash);</script>
</head>
<body>
  <p>Redirecting to <a href="/blog/">/blog/</a>...</p>
</body>
</html>"""
    (writing_dir / "index.html").write_text(writing_root_html, encoding="utf-8")

    for post_md in sorted((BASE_DIR / "docs" / "post").glob("*.md")):
        slug = post_md.stem
        stub_dir = writing_dir / slug
        stub_dir.mkdir(parents=True, exist_ok=True)
        target_url = f"https://hsnlabs.ai/blog/post/{slug}/"
        target_rel = f"/blog/post/{slug}/"
        stub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Redirecting... | hsnlabs</title>
  <link rel="canonical" href="{target_url}">
  <meta http-equiv="refresh" content="0; url={target_rel}">
  <script>window.location.replace("{target_rel}" + window.location.search + window.location.hash);</script>
</head>
<body>
  <p>Redirecting to <a href="{target_rel}">{target_rel}</a>...</p>
</body>
</html>"""
        (stub_dir / "index.html").write_text(stub_html, encoding="utf-8")

    # 2. Clean site/sitemap.xml so only canonical /blog/, /blog/pt/, /blog/post/*, and /blog/pt/post/* are listed
    sitemap_path = site_dir / "sitemap.xml"
    if sitemap_path.exists():
        sm_text = sitemap_path.read_text(encoding="utf-8")
        allowed_pattern = re.compile(
            r"^https://hsnlabs\.ai/blog/(?:pt/|post/[a-z0-9\-]+/|pt/post/[a-z0-9\-]+/)?$"
        )
        url_blocks = re.findall(r"<url>.*?</url>", sm_text, flags=re.DOTALL)
        kept_blocks = []
        for blk in url_blocks:
            m_loc = re.search(r"<loc>(.*?)</loc>", blk)
            if m_loc and allowed_pattern.match(m_loc.group(1).strip()):
                kept_blocks.append("    " + blk.strip())
        clean_sm = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(kept_blocks)
            + "\n</urlset>\n"
        )
        sitemap_path.write_text(clean_sm, encoding="utf-8")
        sitemap_gz = site_dir / "sitemap.xml.gz"
        if sitemap_gz.exists():
            import gzip
            with gzip.open(sitemap_gz, "wb") as gz_f:
                gz_f.write(clean_sm.encode("utf-8"))

    # 3. Generate complete Portuguese RSS 2.0 & JSON Feed 1.1 feeds
    import yaml
    from xml.sax.saxutils import escape as xml_escape
    from email.utils import format_datetime
    pt_feed_items = []
    pt_posts_dir = BASE_DIR / "docs" / "pt" / "post"
    if pt_posts_dir.exists():
        for f in sorted(pt_posts_dir.glob("*.md")):
            try:
                parts = f.read_text(encoding="utf-8").split("---")
                if len(parts) >= 3:
                    m = yaml.safe_load(parts[1]) or {}
                    pt_feed_items.append({
                        "slug": f.stem,
                        "title": str(m.get("title", f.stem)),
                        "date": str(m.get("date", "2026-01-01"))[:10],
                        "category": str(m.get("category", "")),
                        "tags": [str(t) for t in (m.get("tags") or [])],
                        "description": str(m.get("description", "")),
                        "image": str(m.get("image", "")),
                        "url": f"https://hsnlabs.ai/blog/pt/post/{f.stem}/",
                    })
            except Exception:
                pass
    pt_feed_items.sort(key=lambda x: x["date"], reverse=True)

    rss_pt_items_xml = []
    json_pt_items = []
    for item in pt_feed_items:
        try:
            dt = datetime.strptime(item["date"], "%Y-%m-%d")
            pub_rfc822 = format_datetime(dt)
            pub_iso = f"{item['date']}T00:00:00+00:00"
        except Exception:
            pub_rfc822 = item["date"]
            pub_iso = item["date"]
        img_full = f"https://hsnlabs.ai/blog/{item['image'].lstrip('/')}" if item["image"] else "https://hsnlabs.ai/blog/assets/brand/og-image-pt.png"
        cats_xml = "".join(f"<category>{xml_escape(c)}</category>" for c in ([item["category"]] + item["tags"]) if c)
        rss_pt_items_xml.append(
            f"    <item>\n"
            f"      <title>{xml_escape(item['title'])}</title>\n"
            f"      <link>{item['url']}</link>\n"
            f"      <guid isPermaLink=\"true\">{item['url']}</guid>\n"
            f"      <pubDate>{pub_rfc822}</pubDate>\n"
            f"      <description>{xml_escape(item['description'])}</description>\n"
            f"      {cats_xml}\n"
            f"      <enclosure url=\"{img_full}\" type=\"image/webp\" length=\"0\"/>\n"
            f"    </item>"
        )
        json_pt_items.append({
            "id": item["url"],
            "url": item["url"],
            "title": item["title"],
            "summary": item["description"],
            "image": img_full,
            "date_published": pub_iso,
            "language": "pt-BR",
            "tags": [c for c in ([item["category"]] + item["tags"]) if c],
            "authors": [{"name": "Hugo S. Nascimento", "url": "https://hsnlabs.ai"}],
        })

    rss_pt_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        '  <channel>\n'
        '    <title>Hugo Nascimento · Arquitetura de Agentes Enterprise PT-BR</title>\n'
        '    <link>https://hsnlabs.ai/blog/pt/</link>\n'
        '    <description>Posts e notas de campo sobre arquitetura de agentes enterprise, ontologias de domínio e execução em produção.</description>\n'
        '    <language>pt-br</language>\n'
        '    <atom:link href="https://hsnlabs.ai/blog/feed_rss_pt.xml" rel="self" type="application/rss+xml"/>\n'
        f'    {hub_tag}\n'
        '    <image>\n'
        '      <url>https://hsnlabs.ai/blog/assets/brand/symbol/symbol-square-pure-cyan.png</url>\n'
        '      <title>Hugo Nascimento · Arquitetura de Agentes Enterprise PT-BR</title>\n'
        '      <link>https://hsnlabs.ai/blog/pt/</link>\n'
        '    </image>\n'
        + "\n".join(rss_pt_items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    (site_dir / "feed_rss_pt.xml").write_text(rss_pt_xml, encoding="utf-8")

    json_pt_feed = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "Hugo Nascimento · Arquitetura de Agentes Enterprise PT-BR",
        "home_page_url": "https://hsnlabs.ai/blog/pt/",
        "feed_url": "https://hsnlabs.ai/blog/feed_json_pt.json",
        "language": "pt-BR",
        "icon": "https://hsnlabs.ai/blog/assets/brand/symbol/symbol-square-pure-cyan.png",
        "items": json_pt_items,
    }
    (site_dir / "feed_json_pt.json").write_text(json.dumps(json_pt_feed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


