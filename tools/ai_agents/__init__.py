"""The AI agents of the courses, in Claude Code and in GitHub (asked by Timmy, 2026-12-06).

Layers (domain-driven design, rule of Timmy):
- domain.py: AgentProfile, the Chain of agents in service (« after » order),
  PassRecord and the CourseJournal aggregate, PipelineSettings, CommitHeader;
- definitions.py, pipeline.py, maintenance.py: application services (agent
  files for Claude Code, a course dropped in a-valider/, Monday upkeep);
- repository.py: infrastructure (tools/agents.json, tools/agents-pipeline.json,
  the journal of passes, git).
The scripts tools/agent_definitions.py, tools/agent_pipeline.py and
tools/agents_maintenance.py are thin command lines over these services.
"""
