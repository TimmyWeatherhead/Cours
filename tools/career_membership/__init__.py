"""Careers a course serves: declared in its header, named by metiers.md, or reached by the prerequisites."""

from .domain import ABSENT, UNKNOWN, CourseCareers, Finding, MembershipRules, review
from .repository import load_rules

__all__ = ['ABSENT', 'UNKNOWN', 'CourseCareers', 'Finding', 'MembershipRules', 'load_rules', 'review']
