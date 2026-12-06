"""Official sources agent: registry of the official texts cited by the courses.

Layers (domain-driven design):
- domain.py: Authority, OfficialText, Policy and the SourceRegistry aggregate;
- citations.py and review.py: application services (check a course, weekly review);
- repository.py: infrastructure (the JSON registry tools/official-sources.json).
"""

from .citations import CitationCheck, Finding
from .domain import Authority, OfficialText, Policy, SourceRegistry
from .repository import load_registry
from .review import Review, review_report

__all__ = [
    'Authority',
    'CitationCheck',
    'Finding',
    'OfficialText',
    'Policy',
    'Review',
    'SourceRegistry',
    'load_registry',
    'review_report',
]
