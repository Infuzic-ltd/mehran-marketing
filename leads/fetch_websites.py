"""Save a short text excerpt of each garments contact's own website, for more specific Gemini openers.

usage: python3 -I leads/fetch_websites.py

For every company domain in emails.txt (skipping Gmail/Yahoo/ISP addresses, which have no company site) it reads the
home page plus up to two about/products pages, honouring robots.txt, and saves the visible text to
leads/website_text/<domain>.txt. Safe to stop and rerun: domains already fetched (or already failed) are skipped.
"""
import os
import re
import sys
import urllib.error
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

proj = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(proj, "leads", "website_text")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
MAX_CHARS = 2500  # per company; enough for what they make, small enough for a cheap Gemini request
# Shared mail services and ISPs: the domain is not the company's own website
SHARED = {"gmail.com", "hotmail.com", "yahoo.com", "yahoo.co.uk", "outlook.com", "live.com", "msn.com", "aol.com",
          "icloud.com", "ymail.com", "mail.com", "hotmail.co.uk", "fascom.com", "compol.com", "gem.net.pk", "ptcl.net"}
PAGE_WORDS = re.compile(r"about|company|profile|who-we-are|overview|product|services|capabilit", re.I)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.links, self.skip = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        if tag == "a":
            href = dict(attrs).get("href") or ""
            self.links.append(href)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.text.append(data.strip())


def shared(dom):
    return dom in SHARED or dom.endswith(".net.pk") or any(dom.endswith("." + s) for s in SHARED)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=10) as r:
        if "html" not in r.headers.get("Content-Type", "html"):
            return None, r.geturl()
        return r.read(600_000).decode(r.headers.get_content_charset() or "utf-8", errors="replace"), r.geturl()


def allowed(base, url):
    rp = urllib.robotparser.RobotFileParser(urljoin(base, "/robots.txt"))
    try:
        rp.read()
    except Exception:
        return True  # no readable robots.txt: allowed
    return rp.can_fetch(UA, url)


def fetch(dom):
    path = os.path.join(OUT_DIR, dom + ".txt")
    last = "no HTML page"
    for base in (f"https://{dom}/", f"https://www.{dom}/", f"http://{dom}/"):
        try:
            if not allowed(base, base):
                return dom, "blocked by robots.txt"
            html, final = get(base)
            if not html:
                continue
            p = Page(); p.feed(html)
            texts = [" ".join(p.text)]
            host = urlparse(final).netloc
            extra = []
            for href in p.links:
                u = urljoin(final, href)
                if urlparse(u).netloc == host and PAGE_WORDS.search(u) and u not in extra and u != final:
                    extra.append(u)
            for u in extra[:2]:
                try:
                    if allowed(base, u):
                        h, _ = get(u)
                        if h:
                            q = Page(); q.feed(h); texts.append(" ".join(q.text))
                except Exception:
                    pass
            text = re.sub(r"\s+", " ", " ".join(texts)).strip()[:MAX_CHARS]
            if len(text) < 200:
                return dom, "too little text"
            with open(path, "w") as f:
                f.write(f"{final}\n{text}\n")
            return dom, "ok"
        except Exception as e:
            last = str(e)[:80]
    return dom, f"failed ({last})"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    status_file = os.path.join(OUT_DIR, "_status.tsv")
    done = {}
    if os.path.exists(status_file):
        done = dict(l.rstrip("\n").split("\t", 1) for l in open(status_file) if "\t" in l)
    queue = [l.strip().lower() for l in open(os.path.join(proj, "emails.txt")) if l.strip()]
    domains = sorted({e.split("@")[1] for e in queue} - set(done))
    domains = [d for d in domains if not shared(d)]
    print(f"{len(domains)} company domains to fetch ({len(done)} done earlier)")
    with ThreadPoolExecutor(8) as ex, open(status_file, "a") as log:
        for i, (dom, status) in enumerate(ex.map(fetch, domains), 1):
            log.write(f"{dom}\t{status}\n"); log.flush()
            print(f"[{i}/{len(domains)}] {dom}: {status}", flush=True)
    ok = sum(1 for f in os.listdir(OUT_DIR) if f.endswith(".txt"))
    print(f"done: website text saved for {ok} domains in {OUT_DIR}")


if __name__ == "__main__":
    sys.exit(main())
