"""Use case: review one course, or one Tips sheet, with the rules of the rework."""

from __future__ import annotations

from .domain import (
    CoursePage, Finding, RevisionRules, demonstrations, review_arrows, review_first_tag, review_recap, review_sections,
    review_source_list, review_symbols_first, review_system_part, review_tools,
)
from .tips import is_sheet, review_sheet


def review(page: CoursePage, grades: tuple[str, ...], rules: RevisionRules) -> list[Finding]:
    """The findings in reading order; the pages of a « tips » folder only follow the plan of a sheet, the pages that are no course nothing."""
    folders = page.name.split('/')[:-1]
    if rules.tips.folder in folders:
        return review_sheet(page, rules) if is_sheet(page, rules) else []
    if any(folder in rules.ordinary_folders for folder in folders):
        return []
    findings = [*review_first_tag(page, rules), *review_sections(page, rules), *review_system_part(page, rules), *review_recap(page, rules), *review_source_list(page, rules)]
    for demonstration in demonstrations(page, rules):
        findings += review_symbols_first(demonstration, rules)
        findings += review_tools(demonstration, page, grades, rules)
        findings += review_arrows(demonstration, rules)
    return sorted(findings, key=lambda finding: finding.line)
