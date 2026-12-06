"""The profiles and rule lists of the French text agent, read from tools/format-rules.json (section « french_text »)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

RULES_FILE = Path(__file__).resolve().parent.parent / 'format-rules.json'
SECTION = 'french_text'


@dataclass(frozen=True)
class Profile:
    """A reader the text is written for: its CEFR level, its ANLCI degree (None: not concerned), the checks it gets."""

    name: str
    reader: str
    cefr_level: str
    anlci_degree: int | None
    checks: tuple[str, ...]
    sources: tuple[str, ...]
    settings: dict


@dataclass(frozen=True)
class UsageRule:
    """A spelling, usage or register rule, with the dictionary that grounds it."""

    pattern: str
    code: str
    advice: str
    source: str

    @property
    def regex(self) -> re.Pattern[str]:
        return re.compile(self.pattern, re.I)


def section() -> dict:
    return all_rules()[SECTION]


@cache
def all_rules() -> dict:
    return json.loads(RULES_FILE.read_text(encoding='utf-8'))


def imposed_texts() -> list[str]:
    """The texts imposed by other rules of the checker (« imposed_from »: paths of keys), which the agent does not proofread."""
    texts: list[str] = []
    for path in section()['imposed_from']:
        value = all_rules()
        for key in path:
            value = value[key]
        values = value.values() if isinstance(value, dict) else value if isinstance(value, list) else [value]
        texts += [str(v) for v in values]
    return texts


def profile_names() -> list[str]:
    return list(section()['profiles'])


def profile(name: str) -> Profile:
    """The profile of that name; ValueError for an unknown one."""
    profiles = section()['profiles']
    if name not in profiles:
        raise ValueError(f'profil inconnu « {name} » (profils : {", ".join(profiles)})')
    data = profiles[name]
    return Profile(
        name=name,
        reader=data['reader'],
        cefr_level=data['cefr_level'],
        anlci_degree=data['anlci_degree'],
        checks=tuple(data['checks']),
        sources=tuple(data['sources']),
        settings=data,
    )


def usage_rules() -> list[UsageRule]:
    return [UsageRule(**rule) for rule in section()['usage']]


def severity(code: str) -> str:
    return section()['severities'][code]


def typography() -> dict:
    return section()['typography']


def acronym_rules() -> dict:
    return section()['acronym']


def easy_read_rules() -> dict:
    return section()['easy_read']


def folders() -> list[str]:
    return section()['folders']
