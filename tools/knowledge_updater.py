#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""knowledge_updater.py -- SECOND-KNOWLEDGE-BRAIN crawler for the genealogy-family-history-analyzer skill (idea 121).

Pipeline:
  1. Fetch candidate entries from authoritative genealogical sources:
     MediaWiki APIs (FamilySearch Research Wiki, ISOGG wiki) and sitemap.xml
     crawls (Board for Certification of Genealogists, National Genealogical
     Society). Optional crawl4ai enrichment for JS-rendered pages.
  2. Parse each entry: title, authors, year, venue, url, abstract,
     key_finding, relevance.
  3. Score by recency + domain-keyword relevance + authority.
  4. De-duplicate by URL hash and normalized-title hash.
  5. Append dated, de-duplicated rows to SECOND-KNOWLEDGE-BRAIN.md.

Stdlib-only by default; crawl4ai/requests optional and degraded gracefully.
No Google scraping -- only structured APIs and sitemaps from named sources.
Network calls are bounded by a timeout and a per-run entry limit. Idempotent.

Usage:
  python tools/knowledge_updater.py
  python tools/knowledge_updater.py --dry-run
  python tools/knowledge_updater.py --since 2026-01-01
  python tools/knowledge_updater.py --limit 30 --sources familysearch,isogg
  python tools/knowledge_updater.py --verbose

Schedule: weekly cron.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import logging
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, asdict
from datetime import date, datetime
from html.parser import HTMLParser
from typing import Iterable

HERE = os.path.dirname(os.path.abspath(__file__))
BRAIN = os.path.normpath(os.path.join(HERE, "..", "SECOND-KNOWLEDGE-BRAIN.md"))
DEFAULT_TIMEOUT = 20.0
USER_AGENT = "genealogy-skill-knowledge-updater/1.0 (+opensource; contact: repo maintainer)"


@dataclass
class SourceConfig:
    key: str
    label: str
    kind: str
    base: str
    authority: float = 0.9
    queries: tuple = ()


SOURCES = {
    "familysearch": SourceConfig(
        key="familysearch", label="FamilySearch Research Wiki", kind="mediawiki",
        base="https://www.familysearch.org/en/wiki/api.php", authority=0.95,
        queries=("genealogical proof standard", "evidence analysis original derivative",
                 "source citation evidence explained", "DNA triangulation")),
    "isogg": SourceConfig(
        key="isogg", label="ISOGG DNA wiki", kind="mediawiki",
        base="https://isogg.org/w/api.php", authority=0.9,
        queries=("shared cM project", "autosomal DNA relationship range",
                 "triangulation DNA genealogy", "WATO what are the odds")),
    "bcg": SourceConfig(
        key="bcg", label="Board for Certification of Genealogists", kind="sitemap",
        base="https://www.bcgcertifications.org/sitemap.xml", authority=0.95, queries=()),
    "ngs": SourceConfig(
        key="ngs", label="National Genealogical Society", kind="sitemap",
        base="https://www.ngsgenealogy.org/sitemap.xml", authority=0.85, queries=()),
}

DOMAIN_KEYWORDS = [
    "genealogical proof standard", "reasonably exhaustive search",
    "source reliability", "evidence consistency", "evidence analysis",
    "direct evidence", "indirect evidence", "negative evidence",
    "original record", "derivative record", "proof strength",
    "dna corroboration", "shared cm", "triangulation",
    "citation quality", "evidence explained", "conflict resolution", "gedcom",
]

@dataclass
class Entry:
    title: str
    authors: str
    year: str
    venue: str
    url: str
    abstract: str
    key_finding: str
    relevance: str
    source_key: str
    authority: float
    fetched: str

    def score(self):
        try:
            year = int(self.year)
        except (TypeError, ValueError):
            year = 0
        now = date.today().year
        recency = max(0.0, 1.0 - (now - year) / 10.0) if year else 0.3
        text = (self.title + " " + self.abstract + " " + self.key_finding).lower()
        hits = sum(1 for k in DOMAIN_KEYWORDS if k in text)
        relevance = min(1.0, hits / max(1, len(DOMAIN_KEYWORDS)))
        return round(0.4 * recency + 0.4 * relevance + 0.2 * self.authority, 3)


def _http_get(url, timeout=DEFAULT_TIMEOUT):
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/json, application/xml, text/xml, text/html, */*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def _fetch_json(url, timeout=DEFAULT_TIMEOUT):
    return json.loads(_http_get(url, timeout).decode("utf-8", errors="replace"))


def _fetch_text(url, timeout=DEFAULT_TIMEOUT):
    return _http_get(url, timeout).decode("utf-8", errors="replace")


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self._buf = []
        self._skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "header"):
            self._skip = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "header"):
            self._skip = False

    def handle_data(self, data):
        if not self._skip:
            self._buf.append(data)

    def text(self):
        return re.sub(r"\s+", " ", html.unescape("".join(self._buf))).strip()


def _html_abstract(html_text, limit=500):
    parser = _TextExtractor()
    try:
        parser.feed(html_text)
    except Exception:
        pass
    return parser.text()[:limit]


def _year_from_text(text):
    m = re.search(r"\b(18|19|20)\d{2}\b", text)
    return m.group(0) if m else str(date.today().year)


def _looks_int_year(s):
    return bool(s) and s.isdigit() and 1700 <= int(s) <= 2100


def _mediawiki_page_url(src, title):
    base = src.base.rsplit("/api.php", 1)[0]
    return base + "/" + urllib.parse.quote(title.replace(" ", "_"))


def _mediawiki_search(src):
    entries = []
    today = date.today().isoformat()
    for q in src.queries:
        params = {"action": "query", "list": "search", "srsearch": q,
                  "srlimit": "10", "srprop": "snippet|timestamp",
                  "format": "json", "formatversion": "2"}
        url = src.base + "?" + urllib.parse.urlencode(params)
        try:
            doc = _fetch_json(url)
        except Exception as e:
            logging.warning("mediawiki fetch failed for %s / %s: %s", src.key, q, e)
            continue
        for item in doc.get("query", {}).get("search", []):
            title = item.get("title", "").strip()
            if not title:
                continue
            snippet = re.sub(r"<[^>]+>", "", item.get("snippet", "")).strip()
            page_url = _mediawiki_page_url(src, title)
            ts = item.get("timestamp", "")[:4]
            year = ts if ts.isdigit() else _year_from_text(title + " " + snippet)
            entries.append(Entry(title, "", year, src.label, page_url, snippet[:500],
                                 snippet[:300], "Matches query: " + q, src.key, src.authority, today))
        time.sleep(0.5)
    return entries

def _title_from_url(url):
    path = urllib.parse.urlparse(url).path.rstrip("/")
    last = path.rsplit("/", 1)[-1]
    last = re.sub(r"\.(html?|php|aspx?)$", "", last, flags=re.I)
    last = last.replace("-", " ").replace("_", " ")
    return re.sub(r"\s+", " ", last).strip().title() or url


def _sitemap_fetch(src, limit):
    entries = []
    today = date.today().isoformat()
    try:
        raw = _fetch_text(src.base)
    except Exception as e:
        logging.warning("sitemap fetch failed for %s: %s", src.key, e)
        return entries
    urls = []
    try:
        root = ET.fromstring(raw)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        tag_local = root.tag.split("}")[-1]
        if tag_local == "sitemapindex":
            for sm in root.findall("sm:sitemap", ns) or root.findall("sitemap"):
                loc = sm.find("sm:loc", ns) or sm.find("loc")
                lm = sm.find("sm:lastmod", ns) or sm.find("lastmod")
                if loc is not None and loc.text:
                    try:
                        sub_root = ET.fromstring(_fetch_text(loc.text))
                        for u in sub_root.findall("sm:url", ns) or sub_root.findall("url"):
                            l = u.find("sm:loc", ns) or u.find("loc")
                            lm2 = u.find("sm:lastmod", ns) or u.find("lastmod")
                            if l is not None and l.text:
                                lm_text = ""
                                if lm2 is not None and lm2.text:
                                    lm_text = lm2.text
                                elif lm is not None and lm.text:
                                    lm_text = lm.text
                                urls.append((l.text, lm_text))
                    except Exception as e:
                        logging.warning("sub-sitemap fetch failed %s: %s", loc.text, e)
        else:
            for u in root.findall("sm:url", ns) or root.findall("url"):
                l = u.find("sm:loc", ns) or u.find("loc")
                lm = u.find("sm:lastmod", ns) or u.find("lastmod")
                if l is not None and l.text:
                    urls.append((l.text, lm.text if lm is not None else ""))
    except ET.ParseError as e:
        logging.warning("sitemap parse failed for %s: %s", src.key, e)
        return entries

    content_pat = re.compile(r"/(article|post|blog|standard|news|resources|guidelines|ethics)/", re.I)
    ranked = sorted(urls, key=lambda x: (0 if content_pat.search(x[0]) else 1, x[0]))
    for url, lastmod in ranked[:limit]:
        title_guess = _title_from_url(url)
        year = (lastmod[:4] if lastmod[:4].isdigit() else "") or _year_from_text(title_guess)
        entries.append(Entry(title_guess, "", year, src.label, url, "", "",
                             "From authoritative site sitemap; abstract fetched lazily.",
                             src.key, src.authority, today))
    return entries


def _enrich_abstract(entry):
    if entry.abstract and entry.key_finding:
        return entry
    try:
        html_text = _fetch_text(entry.url)
    except Exception as e:
        logging.debug("enrich failed for %s: %s", entry.url, e)
        return entry
    abstract = _html_abstract(html_text, 600)
    entry.abstract = abstract or entry.abstract
    entry.key_finding = abstract[:300] or entry.key_finding
    if not _looks_int_year(entry.year):
        entry.year = _year_from_text(abstract) or entry.year
    return entry


def _crawl4ai_enrich(entries):
    try:
        from crawl4ai import AsyncWebCrawler  # type: ignore
    except ImportError:
        logging.info("crawl4ai not installed; skipping JS-render enrichment.")
        return entries
    import asyncio

    async def _run():
        out = []
        async with AsyncWebCrawler(verbose=False) as crawler:
            for e in entries:
                try:
                    res = await crawler.arun(url=e.url)
                    md = getattr(res, "markdown", "") or ""
                    e.abstract = re.sub(r"\s+", " ", md)[:600] or e.abstract
                    e.key_finding = re.sub(r"\s+", " ", md)[:300] or e.key_finding
                except Exception as ex:
                    logging.debug("crawl4ai enrich failed %s: %s", e.url, ex)
                out.append(e)
        return out

    return asyncio.run(_run())


HASH_RE = re.compile(r"<!--hash:([0-9a-f]{16})-->")


def _hash(url):
    return hashlib.sha256((url or "").strip().lower().encode("utf-8")).hexdigest()[:16]


def _title_hash(title):
    norm = re.sub(r"[^a-z0-9]+", "", (title or "").lower())
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def load_existing_hashes(path):
    if not os.path.exists(path):
        return set()
    with open(path, "r", encoding="utf-8") as f:
        return set(HASH_RE.findall(f.read()))


def _filter_since(entries, since):
    if not since:
        return list(entries)
    try:
        cutoff = datetime.fromisoformat(since).date()
    except ValueError:
        logging.warning("invalid --since value %r; ignoring", since)
        return list(entries)
    out = []
    for e in entries:
        try:
            y = int(e.year)
            if date(y, 1, 1) >= cutoff:
                out.append(e)
        except (TypeError, ValueError):
            out.append(e)
    return out

def append_entries(entries, path):
    existing = load_existing_hashes(path)
    today = date.today().isoformat()
    rows = []
    added = 0
    for e in sorted(entries, key=lambda x: x.score(), reverse=True):
        h = _hash(e.url) or _title_hash(e.title)
        th = _title_hash(e.title)
        if h in existing or th in existing:
            continue
        rows.append("| " + today + " | " + str(e.score()) + " | " + e.title + " | " + e.authors +
                    " | " + str(e.year) + " | " + e.venue + " | " + e.url + " | " +
                    (e.key_finding or e.abstract[:200]) + " | " + e.relevance + " | <!--hash:" + h + "-->")
        existing.add(h)
        existing.add(th)
        added += 1
    if added:
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n## Crawl " + today + " (+" + str(added) + ")\n\n")
            f.write("| Date | Score | Title | Authors | Year | Venue | URL | Key Finding | Relevance | Hash |\n")
            f.write("|------|-------|-------|---------|------|-------|-----|-------------|-----------|------|\n")
            f.write("\n".join(rows) + "\n")
    logging.info("appended %d new entries to %s", added, path)
    return added


def crawl(sources, limit, enrich):
    entries = []
    for key in sources:
        src = SOURCES.get(key)
        if not src:
            logging.warning("unknown source %r; skipping", key)
            continue
        if src.kind == "mediawiki":
            entries.extend(_mediawiki_search(src))
        elif src.kind == "sitemap":
            entries.extend(_sitemap_fetch(src, limit))
    if enrich:
        entries = [_enrich_abstract(e) for e in entries]
        entries = _crawl4ai_enrich(entries)
    return entries


def main(argv=None):
    ap = argparse.ArgumentParser(description="Refresh SECOND-KNOWLEDGE-BRAIN.md for the genealogy skill.")
    ap.add_argument("--dry-run", action="store_true", help="print candidates as JSON; do not write.")
    ap.add_argument("--since", default="", help="only keep entries dated on/after YYYY-MM-DD.")
    ap.add_argument("--limit", type=int, default=20, help="max entries per sitemap source.")
    ap.add_argument("--sources", default="familysearch,isogg,bcg,ngs", help="comma list of source keys.")
    ap.add_argument("--enrich", action="store_true", help="fetch page text to fill abstracts (more requests).")
    ap.add_argument("--no-enrich", dest="enrich", action="store_false", help="skip abstract fetching.")
    ap.add_argument("--brain", default=BRAIN, help="path to SECOND-KNOWLEDGE-BRAIN.md.")
    ap.add_argument("--verbose", action="store_true")
    ap.set_defaults(enrich=True)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s %(message)s")
    sources = [s.strip() for s in args.sources.split(",") if s.strip()]
    entries = crawl(sources, args.limit, args.enrich)
    entries = _filter_since(entries, args.since)
    if args.dry_run:
        payload = [{**asdict(e), "score": e.score()} for e in entries]
        print(json.dumps(payload, indent=2, ensure_ascii=False)[:8000])
        return 0
    added = append_entries(entries, args.brain)
    print("[ok] appended " + str(added) + " new entries to " + args.brain)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())