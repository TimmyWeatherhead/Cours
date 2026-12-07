"""Tracks (filières) of the courses: domain and catalogue."""

from .domain import NOT_CITED, TWICE, UNKNOWN, WRONG_GRADE, Track, TrackCatalog, TrackFinding
from .repository import load_catalog

__all__ = ['NOT_CITED', 'TWICE', 'UNKNOWN', 'WRONG_GRADE', 'Track', 'TrackCatalog', 'TrackFinding', 'load_catalog']
