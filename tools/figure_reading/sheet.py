"""The contact sheet of a course: all its drawings on one page, numbered, each with the text the course gives it."""

from __future__ import annotations

import html
from pathlib import Path

STYLE = (
    'body{font-family:Arial,Helvetica,sans-serif;margin:16px;background:#fff;color:#111827}'
    'h1{font-size:18px}figure{margin:0 0 24px;border:1px solid #d1d5db;padding:8px;break-inside:avoid}'
    'figcaption{font-size:14px;margin-bottom:6px}svg{max-width:100%;height:auto}'
)


def contact_sheet(course: str, drawings: list[tuple[str, Path]]) -> str:
    """An HTML page: the course name, then each drawing (inline SVG) under « n. alternative text »."""
    figures = []
    for number, (announced, path) in enumerate(drawings, start=1):
        figures.append(
            f'<figure><figcaption>{number}. {html.escape(announced)} '
            f'<small>({html.escape(path.name)})</small></figcaption>\n{path.read_text(encoding="utf-8")}</figure>'
        )
    body = '\n'.join(figures)
    return f'<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8"><style>{STYLE}</style></head>\n<body><h1>{html.escape(course)}</h1>\n{body}\n</body></html>\n'
