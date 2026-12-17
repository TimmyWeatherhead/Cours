"""Domain of the AI agents: agent profiles, the chain they form, their passes on a course.

An agent profile says what an agent does, with which model, how many passes
and in which focus, which agents must pass before it (« after ») and which it
may correct (« amends »). The chain is the ordered list of the agents in
service that have folders: each comes after the agents it follows. A
specialist (« subjects ») is the writer and first reader of the courses of
some subject or thread folders, outside the chain. A course's
journal records the passes; it is complete when every agent of the chain
made all its passes and the last one read the current text.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath

INHERITED_MODEL = 'inherit'


@dataclass(frozen=True)
class AgentProfile:
    """One agent of the registry."""

    identifier: str
    name: str
    function: str
    model_id: str | None
    guide: str
    passes: int
    focus: tuple[str, ...]
    folders_from: str | None
    sources: tuple[str, ...] = ()
    active: bool = True
    activation: str = ''
    after: tuple[str, ...] = ()
    amends: tuple[str, ...] = ()
    keeps_invariants: bool = False
    tool: str | None = None
    subjects: tuple[str, ...] = ()
    directory: bool = False
    code_quality: bool = False

    @property
    def model(self) -> str:
        """The model given to Claude Code: the registry's, or the session's when the registry names none."""
        return self.model_id or INHERITED_MODEL

    def focus_of(self, number: int) -> str:
        """The focus of the pass with this number (from 1), the list starting again when there are more passes."""
        return self.focus[(number - 1) % len(self.focus)]

    @property
    def in_chain(self) -> bool:
        """True when the agent passes on every dropped course: in service and with folders."""
        return self.active and bool(self.folders_from)

    def coverage(self, course: str) -> int:
        """Depth of the most specific of its folders that holds the course (0 when none, or out of service)."""
        if not self.active:
            return 0
        parts = PurePosixPath(course).parts
        return max((len(PurePosixPath(s).parts) for s in self.subjects
                    if parts[:len(PurePosixPath(s).parts)] == PurePosixPath(s).parts), default=0)

    @property
    def web_sources(self) -> tuple[str, ...]:
        return tuple(s for s in self.sources if s.startswith(('http://', 'https://')))


def specialists(agents: list[AgentProfile], course: str) -> list[AgentProfile]:
    """The specialists of the course's subject or thread, the most specific first."""
    covering = [a for a in agents if a.coverage(course)]
    return sorted(covering, key=lambda a: -a.coverage(course))


@dataclass(frozen=True)
class Step:
    """One agent of the chain, with its number of passes."""

    agent_id: str
    name: str
    passes: int


class ChainError(ValueError):
    """The agents wait for one another (« after » in a loop)."""


def chain(agents: list[AgentProfile]) -> list[Step]:
    """Agents in service with folders, each after the agents of its « after » (registry order otherwise)."""
    candidates = [a for a in agents if a.in_chain]
    known = {a.identifier for a in candidates}
    ordered: list[AgentProfile] = []
    waiting = list(candidates)
    while waiting:
        done = {a.identifier for a in ordered}
        ready = [a for a in waiting if all(p in done or p not in known for p in a.after)]
        if not ready:
            raise ChainError('ordre des agents impossible (« after » en boucle) : '
                             + ', '.join(a.identifier for a in waiting))
        ordered.append(ready[0])
        waiting.remove(ready[0])
    return [Step(a.identifier, a.name, a.passes) for a in ordered]


@dataclass(frozen=True)
class PassRecord:
    """One pass of an agent on a course, with the fingerprint of the text it read."""

    agent_id: str
    number: int
    fingerprint: str


@dataclass(frozen=True)
class CourseJournal:
    """The passes made on one course: aggregate that knows whether the chain is complete."""

    course: str
    passes: tuple[PassRecord, ...]

    def count(self, agent_id: str) -> int:
        return sum(1 for p in self.passes if p.agent_id == agent_id)

    def problems(self, steps: list[Step], current_fingerprint: str) -> list[str]:
        """Missing passes of each agent; otherwise, a text changed after the last pass of the chain."""
        found = [f'{self.course} : {self.count(s.agent_id)} passe(s) de l\'{s.name} sur {s.passes}'
                 for s in steps if self.count(s.agent_id) < s.passes]
        if found or not steps:
            return found
        last = [p for p in self.passes if p.agent_id == steps[-1].agent_id][-1]
        if last.fingerprint != current_fingerprint:
            return [f'{self.course} : changé après la dernière passe de l\'{steps[-1].name}']
        return []


@dataclass(frozen=True)
class PipelineSettings:
    """Settings of the agents in Claude Code and GitHub (tools/agents-pipeline.json)."""

    agents_dir: str
    inbox: str
    kept_in_inbox: tuple[str, ...]
    base_branch: str
    author_name: str
    author_email: str
    commit_type: str
    commit_subject_max: int
    max_turns: int
    subagent_tools: tuple[str, ...]
    main_tools: tuple[str, ...]
    allowed_bash: tuple[str, ...]
    ci_settings: str = ''
    protected_paths: tuple[str, ...] = ()
    editable_exceptions: tuple[str, ...] = ()

    def protects(self, path: str) -> bool:
        """Whether the agents may not change this file (a folder ends with « / »)."""
        if path in self.editable_exceptions:
            return False
        return any(path.startswith(p) if p.endswith('/') else path == p for p in self.protected_paths)

    def agent_file(self, agent_id: str) -> str:
        return f'{self.agents_dir}/{agent_id}.md'


DELETED = 'D'


def out_of_scope(changes: list[tuple[str, str]], settings: PipelineSettings) -> list[str]:
    """Changes of the agents outside the course (git status letter, path), sorted: workflows, tools, agents, guides…

    Emptying the inbox (a file of it deleted) is the agents' job; anything
    else in a protected place is refused (asked by Timmy, 2026-12-13).
    """
    inbox = settings.inbox + '/'
    refused = {path for status, path in changes
               if settings.protects(path) and not (status == DELETED and path.startswith(inbox))}
    return [f'{path} : hors du cours, refusé' for path in sorted(refused)]


def fetch_rules(domains: list[str] | tuple[str, ...]) -> list[str]:
    """Claude Code rules that let the agents read these sites and their subdomains, and nothing else."""
    unique = sorted(set(d for d in domains if d))
    return sorted([f'WebFetch(domain:{d})' for d in unique] + [f'WebFetch(domain:*.{d})' for d in unique])


SEARCH_DOMAINS = 'allowed_domains'


def search_refusal(tool_input: dict, recognised: list[str] | tuple[str, ...]) -> str | None:
    """Why a web search of an agent is refused, None when it keeps to recognised sites (or their subdomains)."""
    domains = tool_input.get(SEARCH_DOMAINS) or []
    if not domains:
        return (f'recherche refusée : donne « {SEARCH_DOMAINS} » avec les sites de sources reconnus '
                '(tools/source-quality.json, tools/official-sources.json)')
    unknown = [d for d in domains if not any(d == r or d.endswith('.' + r) for r in recognised)]
    if unknown:
        return f'recherche refusée : sites non reconnus dans « {SEARCH_DOMAINS} » : {", ".join(unknown)}'
    return None


def commit_header(courses: list[str], settings: PipelineSettings) -> str:
    """A Conventional Commits header: the subject as scope when there is only one, never too long."""
    subjects = sorted({PurePosixPath(c).parts[0] for c in courses})
    names = ', '.join(PurePosixPath(c).stem for c in courses)
    scope = f'({subjects[0]})' if len(subjects) == 1 else ''
    header = f'{settings.commit_type}{scope}: add {names} after the agents\' passes'
    if len(header) <= settings.commit_subject_max:
        return header
    return f'{settings.commit_type}: add {len(courses)} course(s) after the agents\' passes'
