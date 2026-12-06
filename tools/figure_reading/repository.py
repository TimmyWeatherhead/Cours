"""The rules of the drawings agent, read from tools/format-rules.json (section « figures »)."""

from __future__ import annotations

import json
from pathlib import Path

from .domain import FigureRules

RULES_FILE = Path(__file__).resolve().parent.parent / 'format-rules.json'
SECTION = 'figures'


def load_rules(path: Path = RULES_FILE) -> FigureRules:
    section = json.loads(path.read_text(encoding='utf-8'))[SECTION]
    reading = section['reading']
    return FigureRules(
        folders=tuple(section['folders']),
        char_width=float(reading['char_width']),
        ascent=float(reading['ascent']),
        descent=float(reading['descent']),
        overlap_margin=float(reading['overlap_margin']),
        value_pattern=reading['value_pattern'],
        metrics=_metrics(path.parent / reading['metrics']) if reading.get('metrics') else {},
    )


def _metrics(path: Path) -> dict:
    """The character widths of the drawings' font (tools/figure_reading/font-metrics.json)."""
    table = json.loads(path.read_text(encoding='utf-8'))
    return {'regular': table['regular'], 'bold': table['bold']}
