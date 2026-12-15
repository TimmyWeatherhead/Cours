"""Infrastructure: the settings (tools/prompt-manager.json), the files of the repository and of the local folder."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from .domain import Copy, LocalPrompt

SETTINGS_FILE = 'tools/prompt-manager.json'


@dataclass(frozen=True)
class ManagerSettings:
    document: str
    copies: tuple[Copy, ...]
    local_only: tuple[LocalPrompt, ...]


def load_settings(root: Path) -> ManagerSettings:
    data = json.loads((root / SETTINGS_FILE).read_text(encoding='utf-8'))
    return ManagerSettings(
        document=data['document'],
        copies=tuple(Copy(c['local'], c['source'], tuple(c.get('patterns', ()))) for c in data['copies']),
        local_only=tuple(LocalPrompt(p['local'], p['role']) for p in data['local_only']),
    )


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copied_files(root: Path, copies: tuple[Copy, ...]) -> dict[str, Path]:
    """Each local path of a copy, and the file of the repository it copies."""
    files: dict[str, Path] = {}
    for copy in copies:
        if not copy.patterns:
            files[copy.local] = root / copy.source
            continue
        source = root / copy.source
        for pattern in copy.patterns:
            for path in sorted(source.glob(pattern)):
                if path.is_file():
                    files[copy.local + path.relative_to(source).as_posix()] = path
    return files


def fingerprints(files: dict[str, Path]) -> dict[str, str]:
    return {local: fingerprint(path) for local, path in files.items()}


def local_fingerprints(folder: Path, paths: list[str]) -> dict[str, str]:
    return {path: fingerprint(folder / path) for path in paths if (folder / path).is_file()}
