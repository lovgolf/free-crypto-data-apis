"""Check that every http(s) link in a markdown file still answers. Standard library only.

Usage: python scripts/check_links.py README.md

Exit code 1 only if a link is clearly dead (404, 410, DNS failure or no answer after a retry).
Sites that block scripts (403, 429, 5xx) are printed as warnings and do not fail the run.
"""
import re
import sys
import time
import urllib.error
import urllib.request

URL_RE = re.compile(r"https?://[^\s)<>\]\"'`]+")
HEADERS = {"User-Agent": "Mozilla/5.0 (link-checker; +https://github.com/lovgolf/free-crypto-data-apis)"}


def fetch(url, method):
    req = urllib.request.Request(url, headers=HEADERS, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status


def check(url):
    """Return (kind, detail): kind is ok, warn or dead."""
    last = ""
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            try:
                return "ok", str(fetch(url, method))
            except urllib.error.HTTPError as e:
                if e.code in (404, 410):
                    if method == "GET":
                        return "dead", str(e.code)
                    continue            # some servers answer HEAD wrongly, try GET
                if e.code in (403, 429, 405) or e.code >= 500:
                    last = "HTTP %d" % e.code
                    continue
                last = "HTTP %d" % e.code
            except Exception as e:      # DNS, timeout, TLS, reset
                last = type(e).__name__
        time.sleep(2)
    if last.startswith("HTTP"):
        return "warn", last
    return "dead", last or "no answer"


def main(path):
    text = open(path, encoding="utf-8").read()
    urls = sorted({u.rstrip(".,;:") for u in URL_RE.findall(text) if "img.shields.io" not in u})
    dead = 0
    for u in urls:
        kind, detail = check(u)
        print("%-5s %-12s %s" % (kind.upper(), detail, u))
        dead += kind == "dead"
    print("\n%d links, %d dead" % (len(urls), dead))
    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "README.md"))
