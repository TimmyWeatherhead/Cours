#!/usr/bin/env python3
"""Tool of the French text agent: proofread a course like a professional French editor.

Usage:
    python3 tools/check_french.py <course.md> [<course.md> ...]                    standard profile
    python3 tools/check_french.py --profil accessible <text.md> [<text.md> ...]    easy-to-read profile (MDPH)

The standard profile checks French typography, spelling and usage (TLFi,
Le Robert, Larousse), anglicisms, familiar register and acronyms spelled out at
their first use. The accessible profile checks the easy-to-read rules for
readers recognised by the MDPH: short affirmative sentences in the active
voice, digits, no italics, every acronym explained, reading ease. The rules
are in tools/format-rules.json, section « french_text »; the guide is
guide-redaction/texte-fr/README.md.

Messages are in French: they are the tool's interface. Only the Python
standard library is used.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from french_text import rules  # noqa: E402
from french_text.findings import ERROR  # noqa: E402
from french_text.review import review  # noqa: E402

DEFAULT_PROFILE = 'standard'
PROFILE_OPTION = '--profil'


def main(arguments: list[str]) -> int:
    profile_name = DEFAULT_PROFILE
    if arguments[:1] == [PROFILE_OPTION] and len(arguments) >= 2:
        profile_name, arguments = arguments[1], arguments[2:]
    if not arguments:
        print(__doc__)
        return 2
    profile = rules.profile(profile_name)
    errors = 0
    for name in arguments:
        findings = review(Path(name).read_text(encoding='utf-8'), profile.name)
        for f in findings:
            print(f'{name}:{f.line}: {"ERREUR" if f.severity == ERROR else "avert."} [{f.code}] {f.message}')
        errors += sum(1 for f in findings if f.severity == ERROR)
        print(f'{name} : profil {profile.name} (CECRL {profile.cefr_level}), {len(findings)} remarque(s).')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
