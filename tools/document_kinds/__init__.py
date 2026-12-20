"""Kinds of the documents of the repository: course, path (parcours) and tips sheet."""

from .domain import DocumentKind, is_course, kind_of

__all__ = ['DocumentKind', 'is_course', 'kind_of']
