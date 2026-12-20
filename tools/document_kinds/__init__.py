"""Kinds of the documents of the repository: course, path (parcours), tips sheet and careers (métiers)."""

from .domain import DocumentKind, is_course, kind_of

__all__ = ['DocumentKind', 'is_course', 'kind_of']
