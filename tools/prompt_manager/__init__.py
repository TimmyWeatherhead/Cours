"""Prompt manager: how to use the files of MesAgents\\claude-code to write courses, kept up to date."""

from .domain import (
    BLOCK_NAMES,
    MISSING_COPY,
    MISSING_MARKER,
    STALE_COPY,
    Copy,
    Finding,
    LocalPrompt,
    compare_copies,
    fill,
    render_blocks,
)
from .repository import ManagerSettings, copied_files, fingerprints, load_settings, local_fingerprints

__all__ = [
    'BLOCK_NAMES', 'MISSING_COPY', 'MISSING_MARKER', 'STALE_COPY', 'Copy', 'Finding', 'LocalPrompt', 'ManagerSettings',
    'compare_copies', 'copied_files', 'fill', 'fingerprints', 'load_settings', 'local_fingerprints', 'render_blocks',
]
