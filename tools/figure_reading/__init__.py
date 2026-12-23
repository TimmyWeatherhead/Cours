"""Drawings agent: reads each drawing of a course as an image reader would.

Layers (domain-driven design):
- domain.py: Label, DisplayedSize, Drawing, FigureRules and the Finding a review reports;
- drawing.py and repository.py: infrastructure (an SVG file, the rules of tools/format-rules.json);
- review.py: application service (frame, overlaps, typos, announced values);
- sheet.py: the contact sheet of a course, which the agent renders as an image and reads.
"""

from .domain import ERROR, WARNING, DisplayedSize, Drawing, FigureRules, Finding, Label
from .drawing import read_drawing
from .repository import load_rules
from .review import review
from .sheet import contact_sheet

__all__ = [
    'ERROR',
    'WARNING',
    'DisplayedSize',
    'Drawing',
    'FigureRules',
    'Finding',
    'Label',
    'contact_sheet',
    'load_rules',
    'read_drawing',
    'review',
]
