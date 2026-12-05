"""Checks every web link of the courses (asked by Timmy on 2026-12-05).

For each link written as [text](https://...) in a .md file:
- a web page must answer (codes 2xx or 3xx after redirects);
- a YouTube video must still exist and be playable: YouTube's oEmbed answers
  200 for a public video, 401 when its owner forbids playing it elsewhere,
  404 when it is private or deleted;
- a YouTube search (youtube.com/results) is listed apart: it is to be
  replaced by a chosen video.

Some sites refuse robots (403, 429): they are listed as « à vérifier à la
main », not as broken. The report goes to the summary of the GitHub run
($GITHUB_STEP_SUMMARY) and to the standard output. Exit code 1 when a link
is broken.
Only the standard library is used.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
AGENT = "Mozilla/5.0 (compatible; verif-liens-cours/1.0; +https://github.com/TimmyWeatherhead/Cours)"
ROBOTS_REFUSED = {401, 403, 405, 406, 429, 451, 999}


def links(root: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        for url in LINK.findall(path.read_text(encoding="utf-8")):
            found.setdefault(url, []).append(str(path.relative_to(root)))
    return found


def video_id(url: str) -> str | None:
    parts = urllib.parse.urlparse(url)
    if parts.netloc.endswith("youtu.be"):
        return parts.path.strip("/") or None
    if "youtube.com" in parts.netloc and parts.path in ("/watch", "/embed") or parts.path.startswith("/embed/"):
        query = urllib.parse.parse_qs(parts.query)
        return (query.get("v") or [parts.path.rsplit("/", 1)[-1]])[0]
    return None


def status(url: str) -> int:
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": AGENT, "Accept-Language": "fr,en"})
        try:
            with urllib.request.urlopen(request, timeout=25) as answer:
                return answer.status
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code in (403, 404, 405, 501):
                continue
            return error.code
        except Exception:
            if method == "HEAD":
                continue
            return 0
    return 0


def check(url: str) -> tuple[str, str, str]:
    """(url, kind, verdict) with verdict ok, robots, broken or search."""
    parts = urllib.parse.urlparse(url)
    if "youtube.com" in parts.netloc and parts.path.startswith("/results"):
        return url, "recherche YouTube", "search"
    vid = video_id(url)
    if vid:
        oembed = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}")
        code = status(oembed)
        if code == 200:
            return url, "vidéo", "ok"
        if code == 401:
            return url, "vidéo (lecture seulement sur YouTube)", "ok"
        return url, f"vidéo indisponible ({code})", "broken"
    code = status(url)
    if 200 <= code < 400:
        return url, str(code), "ok"
    if code in ROBOTS_REFUSED:
        return url, f"{code}, refusé aux robots", "robots"
    return url, str(code) if code else "pas de réponse", "broken"


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    found = links(root)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, sorted(found)))
    groups = {"broken": [], "robots": [], "search": [], "ok": []}
    for url, kind, verdict in results:
        groups[verdict].append((url, kind))
    titles = {
        "broken": "Liens cassés",
        "robots": "À vérifier à la main (le site refuse les robots)",
        "search": "Recherches YouTube à remplacer par une vidéo choisie",
        "ok": "Liens qui répondent",
    }
    lines = [f"# Vérification des liens : {len(found)} liens\n"]
    for key in ("broken", "robots", "search", "ok"):
        lines.append(f"\n## {titles[key]} ({len(groups[key])})\n")
        if key in ("search", "ok"):
            files = sorted({f for url, _ in groups[key] for f in found[url]})
            lines.append(f"Dans {len(files)} fichiers.\n")
            if key == "ok":
                continue
        for url, kind in groups[key]:
            lines.append(f"- {kind} : {url} — {', '.join(sorted(set(found[url])))}")
    report = "\n".join(lines) + "\n"
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        Path(summary).write_text(report, encoding="utf-8")
    Path("verif-liens.json").write_text(json.dumps({k: [u for u, _ in v] for k, v in groups.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if groups["broken"] else 0


if __name__ == "__main__":
    sys.exit(main())
