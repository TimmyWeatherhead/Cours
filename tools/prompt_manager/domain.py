"""Domain of the prompt manager: how to use the local folder MesAgents\\claude-code.

The document is written by hand, except its marked parts
(« <!-- debut:nom --> » … « <!-- fin:nom --> »), which follow the registry of
the agents and the list of the copies: the chain of the agents in its order
with each pass, the agents out of the chain (writers, specialists), the
copies of files of the Cours repository and the prompts kept only on Timmy's
computer. A copy is compared with its original by fingerprints. This module
only works on texts and values: it reads no file.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from ai_agents.domain import AgentProfile, Step

MISSING_MARKER = 'gestionnaire-repere'
MISSING_COPY = 'gestionnaire-copie-absente'
STALE_COPY = 'gestionnaire-copie-ancienne'

AGENTS_SOURCE = '.claude/agents/'
AGENT_FILE_SUFFIX = '.md'
BLOCK_NAMES = ('chaine', 'specialistes', 'copies', 'locaux')
_OPENING = '<!-- debut:{name} -->'
_CLOSING = '<!-- fin:{name} -->'


@dataclass(frozen=True)
class Copy:
    """A file (or the files of a folder matching patterns) of the Cours repository, copied in the local folder."""

    local: str
    source: str
    patterns: tuple[str, ...]


@dataclass(frozen=True)
class LocalPrompt:
    """A prompt kept only in the local folder, with what it is for."""

    local: str
    role: str


@dataclass(frozen=True)
class Finding:
    code: str
    message: str


def _cell(text: str) -> str:
    return ' '.join(text.replace('|', '\\|').split())


def _agent_file(identifier: str, copies: tuple[Copy, ...], agents_source: str) -> str:
    folder = next((copy.local for copy in copies if copy.source == agents_source), '')
    return f'{folder}{identifier}{AGENT_FILE_SUFFIX}'


def _chain(agents: list[AgentProfile], steps: list[Step], copies: tuple[Copy, ...], agents_source: str) -> str:
    by_id = {agent.identifier: agent for agent in agents}
    rows = ['| N° | Agent | Fichier local | Passes et objet de chaque passe | Guide (dépôt Cours) |', '|---|---|---|---|---|']
    for number, step in enumerate(steps, start=1):
        agent = by_id[step.agent_id]
        passes = '<br>'.join(_cell(agent.focus_of(n)) for n in range(1, agent.passes + 1)) if agent.focus else str(agent.passes)
        rows.append(f'| {number} | **{_cell(agent.name)}** (`{agent.identifier}`), {agent.passes} passe(s) | '
                    f'`{_agent_file(agent.identifier, copies, agents_source)}` | {passes} | `{agent.guide}` |')
    return '\n'.join(rows)


def _specialists(agents: list[AgentProfile], copies: tuple[Copy, ...], agents_source: str) -> str:
    rows = ['| Agent | Fichier local | Ce qu\'il fait | Quand l\'appeler |', '|---|---|---|---|']
    for agent in (a for a in agents if not a.in_chain):
        when = ('avant la chaîne, sur les cours de ' + ', '.join(f'`{s}`' for s in agent.subjects)
                if agent.subjects else 'à la demande (rédaction ou tâche à part)')
        if not agent.active:
            when += ' ; pas encore en service'
        rows.append(f'| **{_cell(agent.name)}** (`{agent.identifier}`) | `{_agent_file(agent.identifier, copies, agents_source)}` | '
                    f'{_cell(agent.function)} | {when} |')
    return '\n'.join(rows)


def _copies(copies: tuple[Copy, ...]) -> str:
    rows = ['| Dans `claude-code` | Original dans le dépôt Cours | Fichiers copiés |', '|---|---|---|']
    for copy in copies:
        files = ', '.join(f'`{p}`' for p in copy.patterns) if copy.patterns else 'le fichier'
        rows.append(f'| `{copy.local}` | `{copy.source}` | {files} |')
    return '\n'.join(rows)


def _local(prompts: tuple[LocalPrompt, ...]) -> str:
    rows = ['| Dans `claude-code` | Rôle |', '|---|---|']
    rows.extend(f'| `{prompt.local}` | {_cell(prompt.role)} |' for prompt in prompts)
    return '\n'.join(rows)


def render_blocks(agents: list[AgentProfile], steps: list[Step], copies: tuple[Copy, ...],
                  local: tuple[LocalPrompt, ...], agents_source: str = AGENTS_SOURCE) -> dict[str, str]:
    return {
        'chaine': _chain(agents, steps, copies, agents_source),
        'specialistes': _specialists(agents, copies, agents_source),
        'copies': _copies(copies),
        'locaux': _local(local),
    }


def fill(text: str, blocks: dict[str, str]) -> tuple[str, tuple[Finding, ...]]:
    """The document with each marked part replaced by its block; a part whose markers are missing is reported."""
    findings: list[Finding] = []
    for name, block in blocks.items():
        opening, closing = _OPENING.format(name=name), _CLOSING.format(name=name)
        pattern = re.compile(re.escape(opening) + r'\n.*?' + re.escape(closing), re.S)
        if not pattern.search(text):
            findings.append(Finding(MISSING_MARKER, f'repères « {opening} » … « {closing} » absents du document'))
            continue
        text = pattern.sub(lambda _match: f'{opening}\n{block}\n{closing}', text, count=1)
    return text, tuple(findings)


def compare_copies(expected: dict[str, str], present: dict[str, str]) -> tuple[Finding, ...]:
    """Copies missing from the local folder, then copies that differ from their original (fingerprints)."""
    missing = [Finding(MISSING_COPY, f'{path} : copie absente du dossier local')
               for path in sorted(expected) if path not in present]
    stale = [Finding(STALE_COPY, f'{path} : copie différente de l\'original du dépôt, à recopier')
             for path in sorted(expected) if path in present and present[path] != expected[path]]
    return tuple(missing + stale)
