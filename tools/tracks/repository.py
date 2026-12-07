"""Infrastructure: read the catalogue of tracks from the « tracks » section of tools/format-rules.json."""

from __future__ import annotations

from .domain import Track, TrackCatalog


def load_catalog(section: dict) -> TrackCatalog:
    return TrackCatalog(tuple(
        Track(entry['id'], entry['label'], tuple(entry['grades']), tuple(entry['programmes']))
        for entry in section['tracks']
    ))
