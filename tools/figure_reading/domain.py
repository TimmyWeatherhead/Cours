"""What the drawings agent reads and reports: labels of a drawing, its rules, its findings."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field

#: Width of each character in thousandths of the text size, by weight (« regular », « bold »).
Metrics = Mapping[str, Mapping[str, int]]
UNITS_PER_EM = 1000

ERROR = 'error'
WARNING = 'warning'


@dataclass(frozen=True)
class Label:
    """A text of the drawing as the reader sees it: its words, its anchor point, its size and alignment."""

    text: str
    x: float
    y: float
    size: float
    anchor: str = 'start'
    bold: bool = False

    def width(self, metrics: Metrics, char_width: float) -> float:
        """The width of the label on the image: the width of each character in the drawings' font, at the label's size and weight."""
        widths = metrics.get('bold' if self.bold else 'regular', {})
        fallback = char_width * UNITS_PER_EM
        return sum(widths.get(character, fallback) for character in self.text) * self.size / UNITS_PER_EM

    def box(self, metrics: Metrics, char_width: float, ascent: float, descent: float) -> tuple[float, float, float, float]:
        """The rectangle the label covers (left, top, right, bottom)."""
        width = self.width(metrics, char_width)
        left = {'middle': self.x - width / 2, 'end': self.x - width}.get(self.anchor, self.x)
        return left, self.y - ascent * self.size, left + width, self.y + descent * self.size


@dataclass(frozen=True)
class DisplayedSize:
    """The size a drawing asks for on the page, as its <svg> tag writes it, next to its frame (view box).

    Without its own size, a drawing shrinks on the site to the width of the « Agrandir » button.
    """

    width: str | None
    height: str | None
    view_box: str | None

    def fits_frame(self) -> bool:
        """True when width and height are written, in pixels, and are those of the frame."""
        frame = (self.view_box or '').replace(',', ' ').split()
        if len(frame) != 4:
            return False
        return _pixels(self.width) == _pixels(frame[2]) != 0 and _pixels(self.height) == _pixels(frame[3]) != 0


def _pixels(value: str | None) -> float:
    """A size in pixels (« 920 », « 920px »); 0 when it is missing or in another unit."""
    m = re.fullmatch(r'(\d+(?:\.\d+)?)(?:px)?', (value or '').strip())
    return float(m.group(1)) if m else 0.0


@dataclass(frozen=True)
class Drawing:
    """A drawing: its title (what it shows), its frame (view box) and its labels."""

    title: str
    view_box: tuple[float, float, float, float]
    labels: tuple[Label, ...]

    def shown_text(self) -> str:
        """Everything the reader can read on the image."""
        return ' '.join(label.text for label in self.labels)


@dataclass(frozen=True)
class FigureRules:
    """The rules of the drawings agent (tools/format-rules.json, section « figures »)."""

    folders: tuple[str, ...]
    char_width: float
    ascent: float
    descent: float
    overlap_margin: float
    value_pattern: str
    metrics: Metrics = field(default_factory=dict)

    def box(self, label: Label) -> tuple[float, float, float, float]:
        return label.box(self.metrics, self.char_width, self.ascent, self.descent)


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    message: str
