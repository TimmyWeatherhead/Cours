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
($GITHUB_STEP_SUMMARY), to the standard output and to verif-liens.md, which
the Monday workflow posts as the GitHub issue « Liens morts ».

What to do with a dead link (Timmy's choice, 2026-12-06: A and C):
- nothing is blocked: the exit code is 0 unless --strict is given;
- with --reparer, a dead web page is replaced in the courses by its latest
  copy on archive.org (Wayback Machine), when one exists; the report lists
  what was replaced and what is still dead.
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


ARCHIVE_API = "https://archive.org/wayback/available?url="


def archived(url: str) -> str | None:
    """Latest archive.org copy of a page, or None."""
    request = urllib.request.Request(ARCHIVE_API + urllib.parse.quote(url, safe=""), headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(request, timeout=25) as answer:
            data = json.load(answer)
    except Exception:
        return None
    snapshot = (data.get("archived_snapshots") or {}).get("closest") or {}
    if snapshot.get("available") and str(snapshot.get("status", "200")).startswith("2") and snapshot.get("url"):
        return snapshot["url"].replace("http://", "https://", 1)
    return None


def replace_in_courses(root: Path, files: list[str], old: str, new: str) -> None:
    for name in sorted(set(files)):
        path = root / name
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace(f"]({old})", f"]({new})"), encoding="utf-8")


def repair(root: Path, found: dict[str, list[str]], broken: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Replaces each dead web page by its archive.org copy. Returns (old, new)."""
    done = []
    for url, kind in broken:
        if kind.startswith("vidéo"):
            continue  # an archived page cannot play a video
        copy = archived(url)
        if copy:
            replace_in_courses(root, found[url], url, copy)
            done.append((url, copy))
    return done


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = Path(args[0] if args else ".")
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
    repaired = repair(root, found, groups["broken"]) if "--reparer" in sys.argv else []
    fixed = {old for old, _ in repaired}
    groups["broken"] = [(u, k) for u, k in groups["broken"] if u not in fixed]
    lines = [f"# Vérification des liens : {len(found)} liens\n"]
    if repaired:
        lines.append(f"\n## Remplacés par leur copie sur archive.org ({len(repaired)})\n")
        for old, new in repaired:
            lines.append(f"- {old} → {new} — {', '.join(sorted(set(found[old])))}")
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
    Path("verif-liens.md").write_text(report, encoding="utf-8")
    result = {k: [u for u, _ in v] for k, v in groups.items()}
    result["archive"] = [{"avant": old, "apres": new} for old, new in repaired]
    Path("verif-liens.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if groups["broken"] and "--strict" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
