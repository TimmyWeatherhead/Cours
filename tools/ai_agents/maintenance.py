"""Application service: Monday upkeep of the agents (asked by Timmy on 2026-12-06).

Joins the review of the official texts (due for verification or ending soon)
and the dead web sources of the agents, for the issue « Sources des agents à
revérifier » and, when there is work, the prompt given to Claude.
"""

from __future__ import annotations

from official_sources.review import Review


def prompt(review: Review, broken: dict[str, list[str]]) -> str:
    """The prompt given to Claude; empty when there is nothing to treat."""
    if not review.due and not review.ending and not broken:
        return ''
    parts = ['Entretien du lundi des agents du dépôt Cours. Traite ce qui suit, puis arrête-toi.', '']
    if review.due or review.ending:
        parts += ['## Textes officiels', '',
                  'Confie ces textes au sous-agent `sources` (fichier .claude/agents/sources.md). Pour chacun, sur le site '
                  'de l\'autorité qui le publie : texte toujours en vigueur, version consolidée, remplaçant éventuel. '
                  'Mets à jour son entrée de tools/official-sources.json (état, dates, replaced_by, verified = '
                  'aujourd\'hui) et les cours qui le citent s\'il a changé.', '']
        parts += [f'- {t.identifier} : {t.citation} (vérifié le {t.verified.isoformat()}, {t.url})' for t in review.due]
        parts += [f'- {t.identifier} : {t.citation}, s\'applique jusqu\'au {t.applies_until.isoformat()}'
                  for t in review.ending if t.applies_until]
        parts.append('')
    if broken:
        parts += ['## Sources mortes des agents', '',
                  'Ces adresses ne répondent plus. Pour chacune, trouve la même page à sa nouvelle adresse (sinon sa '
                  'copie sur archive.org, sinon une source officielle équivalente) et remplace-la dans le registre '
                  'nommé. Si une source a changé de contenu, mets à jour la fonction ou le guide de l\'agent qui la cite.', '']
        parts += [f'- {url} — {", ".join(labels)}' for url, labels in sorted(broken.items())]
        parts.append('')
    parts += ['## Pour finir', '',
              '1. `python3 tools/agent_definitions.py` pour régénérer les fichiers des agents.',
              '2. `python3 -m unittest discover -s tests` puis `python3 tools/check_format.py .` : 0 erreur.',
              '3. Ne fais ni commit ni push : le workflow ouvre la PR. Termine par un résumé en français de ce que '
              'tu as changé et de ce que Timmy doit relire.']
    return '\n'.join(parts) + '\n'


def issue(review: Review, broken: dict[str, list[str]]) -> str:
    """Body of the Monday issue: official texts, then dead sources of the agents."""
    lines = [review.markdown.rstrip(), '', f'## Sources mortes des agents ({len(broken)})', '']
    if not broken:
        lines.append('Aucune source d\'agent morte.')
    lines += [f'- {url} — {", ".join(labels)}' for url, labels in sorted(broken.items())]
    return '\n'.join(lines) + '\n'
