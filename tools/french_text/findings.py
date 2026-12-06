"""What a review of the French text agent reports."""

from __future__ import annotations

from dataclasses import dataclass

ERROR = 'error'
WARNING = 'warning'


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    line: int
    message: str
