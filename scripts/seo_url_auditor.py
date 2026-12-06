#!/usr/bin/env python3
"""
Website SEO Technical & On-page Auditor (Zero-dependency Python 3 script).
Crawls a live URL or parses a local HTML file and extracts structured SEO metrics
for Antigravity's website-seo-auditor skill.
"""

import argparse
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser


GENERIC_ANCHORS = {
    "xem thêm", "tại đây", "click here", "read more", "learn more",
    "chi tiết", "xem chi tiết", "more", "link", "here", "nhấn vào đây"
}


class SEOHTMLParser(HTMLParser):
    def __init__(self, base_url=""):
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.html_lang = ""
        self.title_parts = []
        self.in_title = False
        self.meta_tags = []
        self.links_head = []
        self.headings = []
        self._current_heading = None
        self._current_heading_text = []
        self.images = []
        self.anchors = []
        self._current_anchor = None
        self._current_anchor_text = []
        self.scripts = []
        self.stylesheets = []
        self.json_ld_raw = []
        self._in_json_ld = False
        self._json_ld_buf = []
        self._skip_text_tags = {"script", "style", "noscript", "svg", "template"}
        self._skip_depth = 0
        self.text_chunks = []
        self.forms_count = 0
        self.iframes_count = 0
        self.has_nav = False
        self.has_footer = False
        self.has_main = False

    def handle_starttag(self, tag, attrs):
        tag_l = tag.lower()
        attr_dict = {k.lower(): (v if v is not None else "") for k, v in attrs}

        if tag_l == "html":
            self.html_lang = attr_dict.get("lang", "").strip()
        elif tag_l == "title":
            self.in_title = True
        elif tag_l == "meta":
            self.meta_tags.append(attr_dict)
        elif tag_l == "link":
            self.links_head.append(attr_dict)
            rel = attr_dict.get("rel", "").lower()
            if "stylesheet" in rel and attr_dict.get("href"):
                self.stylesheets.append(attr_dict.get("href"))
        elif tag_l in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._current_heading = tag_l
            self._current_heading_text = []
        elif tag_l == "img":
            self.images.append({
                "src": attr_dict.get("src", "") or attr_dict.get("data-src", ""),
                "alt": attr_dict.get("alt", None),
                "has_alt_attr": "alt" in attr_dict,
                "loading": attr_dict.get("loading", "").lower(),
                "width": attr_dict.get("width", ""),
                "height": attr_dict.get("height", ""),
            })
        elif tag_l == "a":
            self._current_anchor = {
                "href": attr_dict.get("href", "").strip(),
                "rel": attr_dict.get("rel", "").lower(),
                "target": attr_dict.get("target", "").lower(),
            }
            self._current_anchor_text = []
        elif tag_l == "script":
            s_type = attr_dict.get("type", "").lower()
            src = attr_dict.get("src", "")
            if "ld+json" in s_type:
                self._in_json_ld = True
                self._json_ld_buf = []
            else:
                self.scripts.append({
                    "src": src,
                    "defer": "defer" in attr_dict,
                    "async": "async" in attr_dict,
                    "type": s_type,
                })
        elif tag_l == "form":
            self.forms_count += 1
        elif tag_l == "iframe":
            self.iframes_count += 1
        elif tag_l == "nav":
            self.has_nav = True
        elif tag_l == "footer":
            self.has_footer = True
        elif tag_l == "main":
            self.has_main = True

        if tag_l in self._skip_text_tags:
            self._skip_depth += 1

    def handle_endtag(self, tag):
        tag_l = tag.lower()
        if tag_l == "title":
            self.in_title = False
        elif tag_l == self._current_heading:
            text = re.sub(r"\s+", " ", "".join(self._current_heading_text)).strip()
            self.headings.append({"tag": tag_l, "text": text})
            self._current_heading = None
            self._current_heading_text = []
        elif tag_l == "a" and self._current_anchor is not None:
            text = re.sub(r"\s+", " ", "".join(self._current_anchor_text)).strip()
            self._current_anchor["text"] = text
            self.anchors.append(self._current_anchor)
            self._current_anchor = None
            self._current_anchor_text = []
        elif tag_l == "script" and self._in_json_ld:
            self.json_ld_raw.append("".join(self._json_ld_buf).strip())
            self._in_json_ld = False
            self._json_ld_buf = []

        if tag_l in self._skip_text_tags and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        if self._current_heading is not None:
            self._current_heading_text.append(data)
        if self._current_anchor is not None:
            self._current_anchor_text.append(data)
        if self._in_json_ld:
            self._json_ld_buf.append(data)
        if self._skip_depth == 0:
            cleaned = data.strip()
            if cleaned:
                self.text_chunks.append(cleaned)


def make_ssl_context():
    ctx = ssl.create_default_context()
    return ctx


def fetch_url(url, timeout=15):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
    }
    req = urllib.request.Request(url, headers=headers)
    start = time.time()
    ssl_verified = True
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=make_ssl_context()) as resp:
            ttfb_ms = int((time.time() - start) * 1000)
            raw_bytes = resp.read()
            final_url = resp.geturl()
            status_code = resp.getcode()
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
    except urllib.error.URLError as e:
        # Retry once without strict SSL verification if cert chain issue on local macOS python
        if isinstance(e.reason, ssl.SSLError) or "CERTIFICATE_VERIFY_FAILED" in str(e):
            ssl_verified = False
            unverified_ctx = ssl._create_unverified_context()
            start = time.time()
            with urllib.request.urlopen(req, timeout=timeout, context=unverified_ctx) as resp:
                ttfb_ms = int((time.time() - start) * 1000)
                raw_bytes = resp.read()
                final_url = resp.geturl()
                status_code = resp.getcode()
                resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        else:
            raise

    encoding = "utf-8"
    ctype = resp_headers.get("content-type", "")
    m = re.search(r"charset=([\w\-]+)", ctype, re.I)
    if m:
        encoding = m.group(1)
    try:
        html_text = raw_bytes.decode(encoding, errors="replace")
    except LookupError:
        html_text = raw_bytes.decode("utf-8", errors="replace")

    return {
        "requested_url": url,
        "final_url": final_url,
        "status_code": status_code,
        "ttfb_ms": ttfb_ms,
        "html_size_bytes": len(raw_bytes),
        "headers": resp_headers,
        "ssl_verified": ssl_verified,
        "html": html_text,
    }


def check_endpoint(url, timeout=6):
    headers = {"User-Agent": "Mozilla/5.0 (compatible; SEOAuditorBot/1.0)"}
    req = urllib.request.Request(url, headers=headers)
    ctx = ssl._create_unverified_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = resp.read(20000).decode("utf-8", errors="replace")
            return {"exists": resp.getcode() == 200, "status": resp.getcode(), "preview": body[:600]}
    except Exception as e:
        return {"exists": False, "status": None, "error": str(e)}


def extract_schema_types(json_ld_list):
    types = []
    valid_blocks = 0
    invalid_blocks = 0

    def walk(obj):
        if isinstance(obj, dict):
            t = obj.get("@type")
            if isinstance(t, str):
                types.append(t)
            elif isinstance(t, list):
                types.extend([str(x) for x in t])
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    for raw in json_ld_list:
        if not raw:
            continue
        try:
            parsed = json.loads(raw)
            valid_blocks += 1
            walk(parsed)
        except Exception:
            invalid_blocks += 1

    return {
        "valid_blocks": valid_blocks,
        "invalid_blocks": invalid_blocks,
        "types": sorted(list(set(types))),
    }


def analyze_html(html_text, final_url="", meta_fetch=None):
    parser = SEOHTMLParser(base_url=final_url)
    parser.feed(html_text)

    title = re.sub(r"\s+", " ", "".join(parser.title_parts)).strip()

    # Meta extraction
    meta_desc = ""
    meta_robots = ""
    viewport = ""
    charset = ""
    og = {}
    twitter = {}

    for m in parser.meta_tags:
        name = m.get("name", "").lower()
        prop = m.get("property", "").lower()
        content = m.get("content", "").strip()
        if "charset" in m:
            charset = m.get("charset", "").strip()
        elif m.get("http-equiv", "").lower() == "content-type" and "charset=" in content.lower():
            charset = content.split("charset=")[-1].strip()
        if name == "description":
            meta_desc = content
        elif name == "robots":
            meta_robots = content
        elif name == "viewport":
            viewport = content
        if prop.startswith("og:"):
            og[prop] = content
        if name.startswith("twitter:") or prop.startswith("twitter:"):
            key = name if name.startswith("twitter:") else prop
            twitter[key] = content

    canonical = ""
    hreflangs = []
    for l in parser.links_head:
        rel = l.get("rel", "").lower()
        if "canonical" in rel.split():
            canonical = l.get("href", "").strip()
        if "alternate" in rel.split() and l.get("hreflang"):
            hreflangs.append({"hreflang": l.get("hreflang"), "href": l.get("href", "")})

    # Headings analysis
    h_counts = {f"h{i}": 0 for i in range(1, 7)}
    h1_list = []
    heading_skips = []
    prev_level = 0
    for h in parser.headings:
        lvl = int(h["tag"][1])
        h_counts[h["tag"]] += 1
        if lvl == 1:
            h1_list.append(h["text"])
        if prev_level > 0 and lvl > prev_level + 1:
            heading_skips.append(f"H{prev_level} -> H{lvl} ({h['text'][:40]})")
        prev_level = lvl

    # Images analysis
    total_imgs = len(parser.images)
    missing_alt = []
    empty_alt = 0
    lazy_imgs = 0
    sized_imgs = 0
    modern_fmt_imgs = 0
    for img in parser.images:
        src = img["src"]
        if not img["has_alt_attr"] or img["alt"] is None:
            missing_alt.append(src[:120])
        elif img["alt"].strip() == "":
            empty_alt += 1
        if img["loading"] == "lazy":
            lazy_imgs += 1
        if img["width"] and img["height"]:
            sized_imgs += 1
        if re.search(r"\.(webp|avif|svg)(\?|$)", src, re.I):
            modern_fmt_imgs += 1

    # Links analysis
    parsed_base = urllib.parse.urlparse(final_url) if final_url else None
    base_host = (parsed_base.netloc.lower().lstrip("www.") if parsed_base and parsed_base.netloc else "")
    internal_links = 0
    external_links = 0
    empty_or_hash_links = 0
    nofollow_links = 0
    generic_anchor_links = 0

    for a in parser.anchors:
        href = a["href"]
        text_l = a["text"].lower()
        if not href or href == "#" or href.lower().startswith("javascript:"):
            empty_or_hash_links += 1
        elif href.startswith("mailto:") or href.startswith("tel:"):
            internal_links += 1
        else:
            joined = urllib.parse.urljoin(final_url, href) if final_url else href
            p = urllib.parse.urlparse(joined)
            host = p.netloc.lower().lstrip("www.")
            if not host or host == base_host:
                internal_links += 1
            else:
                external_links += 1
        if "nofollow" in a["rel"]:
            nofollow_links += 1
        if text_l in GENERIC_ANCHORS:
            generic_anchor_links += 1

    # Scripts
    blocking_scripts = [
        s["src"] for s in parser.scripts
        if s["src"] and not s["defer"] and not s["async"] and s["type"] != "module"
    ]

    # Text & content
    full_text = " ".join(parser.text_chunks)
    words = re.findall(r"\b[\wÀ-ỹ]+\b", full_text, re.UNICODE)
    word_count = len(words)
    html_len = max(len(html_text), 1)
    text_ratio = round((len(full_text) / html_len) * 100, 2)

    schema_info = extract_schema_types(parser.json_ld_raw)

    # Automated diagnostics
    issues = []
    if final_url and not final_url.startswith("https://"):
        issues.append({"severity": "fail", "area": "Technical", "msg": "Website không sử dụng HTTPS."})
    if not title:
        issues.append({"severity": "fail", "area": "On-page", "msg": "Thiếu thẻ <title>."})
    elif len(title) < 30 or len(title) > 65:
        issues.append({"severity": "warn", "area": "On-page", "msg": f"Độ dài <title> là {len(title)} ký tự (khuyến nghị 50–60 ký tự)."})
    if not meta_desc:
        issues.append({"severity": "fail", "area": "On-page", "msg": "Thiếu thẻ Meta Description."})
    elif len(meta_desc) < 110 or len(meta_desc) > 165:
        issues.append({"severity": "warn", "area": "On-page", "msg": f"Độ dài Meta Description là {len(meta_desc)} ký tự (khuyến nghị 135–160 ký tự)."})
    if h_counts["h1"] == 0:
        issues.append({"severity": "fail", "area": "On-page", "msg": "Trang không có thẻ H1."})
    elif h_counts["h1"] > 1:
        issues.append({"severity": "warn", "area": "On-page", "msg": f"Trang có {h_counts['h1']} thẻ H1 (khuyến nghị chỉ 1 thẻ H1 duy nhất)."})
    if heading_skips:
        issues.append({"severity": "warn", "area": "On-page", "msg": f"Cấu trúc Heading bị nhảy cấp ({len(heading_skips)} vị trí)."})
    if not canonical:
        issues.append({"severity": "warn", "area": "Technical", "msg": "Thiếu thẻ rel='canonical'."})
    if not viewport:
        issues.append({"severity": "fail", "area": "Technical", "msg": "Thiếu thẻ meta viewport cho thiết bị di động."})
    if not parser.html_lang:
        issues.append({"severity": "warn", "area": "Technical", "msg": "Thiếu thuộc tính lang trong thẻ <html>."})
    if "noindex" in meta_robots.lower():
        issues.append({"severity": "fail", "area": "Technical", "msg": f"Trang đang gắn meta robots: {meta_robots} (ngăn Google lập chỉ mục)."})
    if total_imgs > 0 and len(missing_alt) > 0:
        issues.append({"severity": "warn", "area": "On-page", "msg": f"Có {len(missing_alt)}/{total_imgs} ảnh thiếu thuộc tính alt."})
    if schema_info["valid_blocks"] == 0:
        issues.append({"severity": "warn", "area": "Schema", "msg": "Không tìm thấy dữ liệu có cấu trúc JSON-LD (Schema.org)."})
    if not og.get("og:image") or not og.get("og:title"):
        issues.append({"severity": "warn", "area": "Social", "msg": "Thiếu thẻ Open Graph quan trọng (og:title hoặc og:image)."})
    if word_count < 250:
        issues.append({"severity": "warn", "area": "Content", "msg": f"Nội dung chữ ít ({word_count} từ — có thể là Thin Content hoặc trang render bằng JavaScript phía client)."})

    result = {
        "source_type": "live_url" if meta_fetch else "local_html",
        "fetch": {
            "requested_url": meta_fetch["requested_url"],
            "final_url": meta_fetch["final_url"],
            "status_code": meta_fetch["status_code"],
            "is_https": meta_fetch["final_url"].startswith("https://"),
            "ssl_verified": meta_fetch["ssl_verified"],
            "ttfb_ms": meta_fetch["ttfb_ms"],
            "html_size_kb": round(meta_fetch["html_size_bytes"] / 1024, 2),
            "security_headers": {
                "strict_transport_security": bool(meta_fetch["headers"].get("strict-transport-security")),
                "x_content_type_options": bool(meta_fetch["headers"].get("x-content-type-options")),
                "x_frame_options": bool(meta_fetch["headers"].get("x-frame-options")),
                "content_security_policy": bool(meta_fetch["headers"].get("content-security-policy")),
            },
        } if meta_fetch else None,
        "technical": {
            "html_lang": parser.html_lang,
            "charset": charset,
            "viewport": viewport,
            "canonical": canonical,
            "meta_robots": meta_robots,
            "hreflangs_count": len(hreflangs),
            "blocking_scripts_count": len(blocking_scripts),
            "stylesheets_count": len(parser.stylesheets),
            "semantic_tags": {
                "has_nav": parser.has_nav,
                "has_main": parser.has_main,
                "has_footer": parser.has_footer,
            },
            "forms_count": parser.forms_count,
            "iframes_count": parser.iframes_count,
        },
        "onpage": {
            "title": title,
            "title_length": len(title),
            "meta_description": meta_desc,
            "meta_description_length": len(meta_desc),
            "headings_count": h_counts,
            "h1_texts": h1_list[:5],
            "headings_outline": parser.headings[:35],
            "heading_skips": heading_skips[:10],
        },
        "images": {
            "total": total_imgs,
            "missing_alt_count": len(missing_alt),
            "empty_alt_count": empty_alt,
            "lazy_loaded_count": lazy_imgs,
            "with_dimensions_count": sized_imgs,
            "modern_format_count": modern_fmt_imgs,
            "missing_alt_samples": missing_alt[:10],
        },
        "links": {
            "total": len(parser.anchors),
            "internal": internal_links,
            "external": external_links,
            "empty_or_hash": empty_or_hash_links,
            "nofollow": nofollow_links,
            "generic_anchors": generic_anchor_links,
        },
        "social_and_schema": {
            "open_graph": og,
            "twitter_card": twitter,
            "schema_json_ld": schema_info,
        },
        "content": {
            "word_count": word_count,
            "text_to_html_ratio_pct": text_ratio,
            "text_preview": full_text[:1800],
        },
        "auto_issues": issues,
    }
    return result


def main():
    ap = argparse.ArgumentParser(description="Crawl a URL or parse a local HTML file for SEO audit.")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--url", help="Target website URL (e.g. https://example.com)")
    group.add_argument("--file", help="Path to local HTML file")
    ap.add_argument("--out", help="Path to save JSON output (prints to stdout if omitted)")
    ap.add_argument("--skip-robots", action="store_true", help="Skip checking robots.txt and sitemap.xml")
    args = ap.parse_args()

    try:
        if args.url:
            fetched = fetch_url(args.url)
            report = analyze_html(fetched["html"], final_url=fetched["final_url"], meta_fetch=fetched)
            if not args.skip_robots:
                parsed = urllib.parse.urlparse(fetched["final_url"])
                origin = f"{parsed.scheme}://{parsed.netloc}"
                robots_res = check_endpoint(f"{origin}/robots.txt")
                sitemap_url = f"{origin}/sitemap.xml"
                if robots_res.get("exists") and robots_res.get("preview"):
                    m = re.search(r"(?i)sitemap:\s*(\S+)", robots_res["preview"])
                    if m:
                        sitemap_url = m.group(1)
                sitemap_res = check_endpoint(sitemap_url)
                report["crawl_files"] = {
                    "robots_txt": robots_res,
                    "sitemap_xml_url": sitemap_url,
                    "sitemap_xml": {
                        "exists": sitemap_res.get("exists", False),
                        "status": sitemap_res.get("status"),
                    },
                }
        else:
            with open(args.file, "r", encoding="utf-8", errors="replace") as f:
                html_text = f.read()
            report = analyze_html(html_text, final_url="", meta_fetch=None)
            report["local_file"] = os.path.abspath(args.file)

        output_str = json.dumps(report, ensure_ascii=False, indent=2)
        if args.out:
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(output_str)
            print(f"OK: SEO audit data saved to {args.out}")
        else:
            print(output_str)
    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
