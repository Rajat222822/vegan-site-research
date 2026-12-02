"""
Polite competitor crawler.
Usage:
  pip install -r requirements.txt && playwright install chromium
  python crawl.py                 # all sites in competitors.json with a URL
  python crawl.py "Vegan Dukan"   # a single site by name
Saves to data/crawls/<site-slug>/ : robots.txt, sitemap.xml (if found), pages/*.html, pages/*.txt, meta.json
"""
import json, os, re, sys, time
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

DELAY = 2.0
UA = "Mozilla/5.0 (compatible; VeganResearchBot/0.1; research use)"
OUT = Path("data/crawls")
N_CATEGORY, N_PRODUCT, N_BLOG = 3, 3, 1

# Matched against the URL *path* (not the whole URL) so a product slug like
# "learn-to-cook-tofu" is not mistaken for a blog or category page.
CATEGORY_RE = re.compile(r"^/(collections|collection|category|categories|shop|c|product-category|products-category)/[^/]+/?$", re.I)
PRODUCT_RE = re.compile(r"^(/collections/[^/]+)?/(products|product|p|item)/[^/]+/?$", re.I)
BLOG_RE = re.compile(r"^/(blogs?|guides?|articles?|journal|news|learn)(/[^/]+){0,2}/?$", re.I)
# Catch-all / duplicate / system listings that are poor samples of a category.
SKIP_RE = re.compile(r"/(all|frontpage|new-arrivals|sale|cart|account|search|policies|pages)(/|$)|-copy(-\d+)?/?$|/tagged/", re.I)

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def page_meta(html, load_ms):
    soup = BeautifulSoup(html, "lxml")
    md = soup.find("meta", attrs={"name": "description"})
    schema_types = []
    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(tag.string or "")
            items = data if isinstance(data, list) else [data]
            for it in items:
                if isinstance(it, dict):
                    t = it.get("@type")
                    schema_types += t if isinstance(t, list) else [t]
        except Exception:
            pass
    return {
        "title": soup.title.get_text(strip=True) if soup.title else None,
        "meta_description": md.get("content") if md else None,
        "canonical": (soup.find("link", rel="canonical") or {}).get("href"),
        "h1": [h.get_text(strip=True) for h in soup.find_all("h1")],
        "h2": [h.get_text(strip=True) for h in soup.find_all("h2")][:15],
        "schema_types": [t for t in schema_types if t],
        "link_count": len(soup.find_all("a")),
        "image_count": len(soup.find_all("img")),
        "images_missing_alt": sum(1 for i in soup.find_all("img") if not i.get("alt")),
        "load_ms": load_ms,
    }

def pick(links, pattern, n, base_host):
    """First n unique same-host links whose path matches `pattern` (query/fragment ignored)."""
    out = []
    for l in links:
        p = urlparse(l)
        if p.netloc.removeprefix("www.") != base_host.removeprefix("www."): continue
        clean = p._replace(query="", fragment="").geturl()
        if clean in out or SKIP_RE.search(p.path) or not pattern.match(p.path): continue
        out.append(clean)
        if len(out) >= n: break
    return out

def crawl_site(browser, site):
    base = site["url"].rstrip("/")
    host = urlparse(base).netloc
    folder = OUT / slug(site["name"]); (folder / "pages").mkdir(parents=True, exist_ok=True)
    ctx = browser.new_context(user_agent=UA)
    page = ctx.new_page()
    meta = {"site": site, "pages": {}}

    # Fetch robots.txt ourselves so a network/proxy failure is not
    # mistaken for "blocked by robots.txt".
    rp = RobotFileParser(); rp.set_url(base + "/robots.txt")
    try:
        r = ctx.request.get(base + "/robots.txt", timeout=30000)
        meta["robots_status"] = r.status
        if r.ok:
            (folder / "robots.txt").write_text(r.text())
            rp.parse(r.text().splitlines())
        elif r.status in (401, 403):
            rp.disallow_all = True
        else:
            rp.allow_all = True
    except Exception as e:
        try:  # the page navigation may still work through the browser's proxy
            page.goto(base + "/robots.txt", wait_until="domcontentloaded", timeout=30000)
            body = page.inner_text("body")
            meta["robots_status"] = "via-page"
            (folder / "robots.txt").write_text(body)
            rp.parse(body.splitlines())
        except Exception as e2:
            meta["network_error"] = str(e2).splitlines()[0][:300]
            (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
            print(f"  ! cannot reach {host}: {meta['network_error']}")
            ctx.close(); return meta

    def allowed(u): 
        try: return rp.can_fetch(UA, u)
        except Exception: return True

    def grab(label, url):
        if not allowed(url):
            meta["pages"][label] = {"url": url, "skipped": "blocked by robots.txt"}; return None
        t0 = time.time()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(1500)
        except Exception as e:
            meta["pages"][label] = {"url": url, "error": str(e)[:200]}; return None
        ms = int((time.time() - t0) * 1000)
        html = page.content()
        (folder / "pages" / f"{label}.html").write_text(html, encoding="utf-8")
        text = BeautifulSoup(html, "lxml").get_text("\n", strip=True)
        (folder / "pages" / f"{label}.txt").write_text(text[:60000], encoding="utf-8")
        meta["pages"][label] = {"url": url, **page_meta(html, ms)}
        time.sleep(DELAY)
        return html

    # sitemap
    try:
        sm = ctx.request.get(base + "/sitemap.xml")
        if sm.ok: (folder / "sitemap.xml").write_text(sm.text()[:500000])
        time.sleep(DELAY)
    except Exception: pass

    html = grab("home", base + "/")
    if not html:
        (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
        print(f"  ! home page failed: {meta['pages'].get('home')}")
        ctx.close(); return meta
    links = [urljoin(base + "/", a["href"]).split("#")[0] for a in BeautifulSoup(html, "lxml").find_all("a", href=True)]
    cats = pick(links, CATEGORY_RE, N_CATEGORY, host)
    for i, u in enumerate(cats, 1):
        h = grab(f"category-{i}", u)
        if h and i == 1:
            sub = [urljoin(u, a["href"]).split("#")[0] for a in BeautifulSoup(h, "lxml").find_all("a", href=True)]
            prods = pick(sub, PRODUCT_RE, N_PRODUCT, host)
            for j, pu in enumerate(prods, 1): grab(f"product-{j}", pu)
    for i, u in enumerate(pick(links, BLOG_RE, N_BLOG, host), 1): grab(f"blog-{i}", u)
    (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    ctx.close()
    return meta

def main():
    only = sys.argv[1].lower() if len(sys.argv) > 1 else None
    sites = [s for s in json.loads(Path("competitors.json").read_text()) if s.get("url")]
    if only: sites = [s for s in sites if s["name"].lower() == only]
    with sync_playwright() as p:
        # Optional: CHROMIUM_PATH=/path/to/chrome to use an existing Chromium
        # instead of the one `playwright install` downloads.
        exe = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(headless=True, executable_path=exe or None)
        for s in sites:
            print(f"Crawling {s['name']} ...")
            crawl_site(browser, s)
        browser.close()
    print("Done. See data/crawls/")

if __name__ == "__main__":
    main()
