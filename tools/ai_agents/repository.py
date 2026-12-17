"""Infrastructure: the agents' registry, the settings, the journal of passes, git."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from source_quality.domain import SourcePolicy, host_of

from .domain import AgentProfile, CourseJournal, PassRecord, PipelineSettings

REGISTRY_FILE = 'tools/agents.json'
SETTINGS_FILE = 'tools/agents-pipeline.json'


def parse_agent(entry: dict) -> AgentProfile:
    """An agent profile from its entry in tools/agents.json."""
    return AgentProfile(
        identifier=entry['id'],
        name=entry['name'],
        function=entry.get('function', ''),
        model_id=entry.get('distribution', {}).get('model_id'),
        guide=entry.get('guide', ''),
        passes=entry['passes'],
        focus=tuple(entry.get('focus', [])),
        folders_from=entry.get('folders_from'),
        sources=tuple(entry.get('sources', [])),
        active=entry.get('active', True),
        activation=entry.get('activation', ''),
        after=tuple(entry.get('after', [])),
        amends=tuple(entry.get('amends', [])),
        keeps_invariants=entry.get('keeps_invariants', False),
        tool=entry.get('tool'),
        subjects=tuple(entry.get('subjects', [])),
        directory=entry.get('directory', False),
        code_quality=entry.get('code_quality', False),
    )


def parse_settings(data: dict) -> PipelineSettings:
    return PipelineSettings(
        agents_dir=data['agents_dir'],
        inbox=data['inbox'],
        kept_in_inbox=tuple(data['kept_in_inbox']),
        base_branch=data['base_branch'],
        author_name=data['commit']['name'],
        author_email=data['commit']['email'],
        commit_type=data['commit_type'],
        commit_subject_max=data['commit_subject_max'],
        max_turns=data['max_turns'],
        subagent_tools=tuple(data['subagent_tools']),
        main_tools=tuple(data['main_tools']),
        allowed_bash=tuple(data['allowed_bash']),
        ci_settings=data.get('ci_settings', ''),
        protected_paths=tuple(data.get('protected_paths', [])),
        editable_exceptions=tuple(data.get('editable_exceptions', [])),
    )


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}


def load_agents(root: Path) -> list[AgentProfile]:
    return [parse_agent(entry) for entry in read_json(root / REGISTRY_FILE).get('agents', [])]


def load_settings(root: Path) -> PipelineSettings:
    return parse_settings(read_json(root / SETTINGS_FILE))


def load_journal(root: Path, journal_file: str, course: str) -> CourseJournal:
    passes = read_json(root / journal_file).get('courses', {}).get(course, [])
    return CourseJournal(course, tuple(PassRecord(p.get('agent', ''), p.get('pass', 0), p.get('fingerprint', ''))
                                       for p in passes))


def changed_files(root: Path, base: str) -> list[str]:
    """Files added, changed or renamed since the base commit, working tree and new files included."""
    def git(*arguments: str) -> list[str]:
        return subprocess.run(['git', *arguments], cwd=root, capture_output=True, text=True, check=True).stdout.split()
    return sorted(set(git('diff', '--name-only', '--diff-filter=AMR', base))
                  | set(git('ls-files', '--others', '--exclude-standard')))


def touched_files(root: Path, base: str) -> list[tuple[str, str]]:
    """Every change since the base (git status letter, path), deletions and new files included."""
    def git(*arguments: str) -> str:
        return subprocess.run(['git', *arguments], cwd=root, capture_output=True, text=True, check=True).stdout
    changes = set()
    for line in git('diff', '--name-status', '--no-renames', base).splitlines():
        status, _, path = line.partition('\t')
        changes.add((status[:1], path))
    changes |= {('A', path) for path in git('ls-files', '--others', '--exclude-standard').split()}
    return sorted(changes, key=lambda change: change[1])


def web_domains(root: Path, agents: list[AgentProfile], policy: SourcePolicy) -> list[str]:
    """Sites the agents may read: every tier of the source policy marked for reading, and the web sources of the agents."""
    domains = {domain for tier in policy.tiers if tier.web_reading for domain in tier.domains}
    domains |= {host_of(url) for a in agents for url in a.web_sources}
    return sorted(d for d in domains if d)


def inbox_files(root: Path, settings: PipelineSettings) -> list[str]:
    """Files dropped in the inbox, except those kept there (its README)."""
    inbox = root / settings.inbox
    if not inbox.is_dir():
        return []
    return sorted(p.relative_to(root).as_posix() for p in inbox.rglob('*')
                  if p.is_file() and p.relative_to(inbox).as_posix() not in settings.kept_in_inbox)


def read_agent_files(root: Path, settings: PipelineSettings) -> dict[str, str]:
    """The agent files present on disk: path relative to the repository, text."""
    folder = root / settings.agents_dir
    if not folder.is_dir():
        return {}
    return {p.relative_to(root).as_posix(): p.read_text(encoding='utf-8') for p in sorted(folder.glob('*.md'))}


def replace_agent_files(root: Path, settings: PipelineSettings, files: dict[str, str]) -> None:
    """Write these agent files and remove the others of the folder."""
    folder = root / settings.agents_dir
    folder.mkdir(parents=True, exist_ok=True)
    for path in folder.glob('*.md'):
        if path.relative_to(root).as_posix() not in files:
            path.unlink()
    for name, text in files.items():
        (root / name).write_text(text, encoding='utf-8')
