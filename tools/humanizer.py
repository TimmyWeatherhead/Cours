#!/usr/bin/env python3
"""Tools of the humanizer agent: make the AI-written courses read like a teacher wrote them.

Usage:
    python3 tools/humanizer.py <course.md> [<course.md> ...]   report of each course
    python3 tools/humanizer.py --compare <before.md> <after.md>  invariants changed

The report lists the AI tics of the course's language (tools/format-rules.json,
section « humanizer », one list per language), the sentences too long to be
read in one breath, the paragraphs whose sentences all have the same length,
and the reading ease score of Kandel and Moles (Flesch adapted to French).

The humanizer never changes the meaning of a course: the header, titles,
formulas, numbers, code, link targets and structure labels (« **Données.** »)
are its invariants. --compare lists those that changed between two versions;
tools/agent_pass.py records their fingerprint with every pass, and
tools/check_format.py refuses a pass of the humanizer that changed them.

Messages are in French: they are the tool's interface. Only the Python
standard library is used.
"""

from __future__ import annotations

import difflib
import hashlib
import json
import re
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

RULES = json.loads(Path(__file__).with_name('format-rules.json').read_text(encoding='utf-8'))['humanizer']
ERROR = 'error'
WARNING = 'warning'
FINGERPRINT_LENGTH = RULES['fingerprint_length']

FENCE = re.compile(r'^\s*(`{3,}|~{3,})')
DISPLAY_FORMULA = re.compile(r'\$\$.+?\$\$')
INLINE_FORMULA = re.compile(r'(?<!\\)\$[^$]+?(?<!\\)\$')
INLINE_CODE = re.compile(r'`[^`]*`')
LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
URL = re.compile(r'https?://\S+')
QUOTE = re.compile(r'«[^»]*»')
NUMBER = re.compile(r'\d+(?:[  .,]\d+)*')
LABEL = re.compile(r'^\s*(?:>\s*)?(?:[-*+]\s+)?(\*\*[^*]+?[.:]\*\*)')
HEADING = re.compile(r'^\s{0,3}#{1,6}\s')
FORMULA_WORD = 'X'
BLOCK_CLOSING = ':::'
SENTENCE_END = re.compile(r'(?<=[.!?…])\s+(?=[^\s])')
WORD = re.compile(r"[\w'’-]+")


@dataclass
class Finding:
    code: str
    severity: str
    line: int
    message: str


def language_rules(language: str) -> dict | None:
    """The rules of a language, None when the humanizer has no guide for it yet."""
    return RULES['languages'].get(language)


# --- Reading the course ----------------------------------------------------------


# A hidden line (« <!-- … --> »), such as a level-text zone marker: never shown, never prose.
HIDDEN_COMMENT = re.compile(r'^\s*<!--.*-->\s*$')


def body_lines(text: str) -> list[tuple[int, str, str]]:
    """Every line after the header with its number and its kind: « code », « display » ($$ block) or « text »."""
    lines = text.split('\n')
    start = 0
    if lines and lines[0].strip() == '---':
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].strip() == '---'), len(lines))
    result = []
    fence = ''
    display = False
    for index in range(start, len(lines)):
        line = lines[index]
        bare = line.strip()
        if fence:
            if bare.startswith(fence) and bare.strip('`~') == '':
                fence = ''
            result.append((index + 1, line, 'code'))
            continue
        if m := FENCE.match(line):
            fence = m.group(1)
            result.append((index + 1, line, 'code'))
            continue
        if display:
            display = not bare.endswith('$$')
            result.append((index + 1, line, 'display'))
            continue
        if bare.startswith('$$'):
            display = bare == '$$' or not bare.endswith('$$')
            result.append((index + 1, line, 'display'))
            continue
        result.append((index + 1, line, 'display' if display else 'text'))
    return result


def prose(line: str) -> str:
    """What the reader reads as words: formulas become one word, inline code, link targets, web addresses and quotes go."""
    line = INLINE_CODE.sub('', line.replace('\\$', ''))
    line = DISPLAY_FORMULA.sub(FORMULA_WORD, line)
    line = INLINE_FORMULA.sub(FORMULA_WORD, line)
    line = LINK.sub(lambda m: m.group(2), line)
    line = URL.sub('', line)
    return QUOTE.sub('', line)


def is_sentence_line(line: str) -> bool:
    bare = line.strip()
    return bool(bare) and not HEADING.match(line) and not bare.startswith(('|', ':::', '![', '<')) and not re.fullmatch(r'[-*_=]{3,}', bare)


def sentences(line: str) -> list[str]:
    """The sentences of a prose line, without list and quote markers or emphasis."""
    bare = re.sub(r'^\s*(?:>\s*)*(?:[-*+]\s+|\d+[.)]\s+)?', '', prose(line)).replace('**', '').replace('__', '')
    return [s for s in SENTENCE_END.split(bare.strip()) if WORD.search(s)]


def word_count(sentence: str) -> int:
    return sum(1 for w in WORD.findall(sentence) if re.search(r'\w', w))


# --- Review ----------------------------------------------------------------------


def review(text: str, language: str) -> list[Finding]:
    """The AI tics, too long sentences and uniform paragraphs of a course written in the language."""
    rules = language_rules(language)
    if rules is None:
        return [Finding('langue', ERROR, 1, f'pas encore de guide du humaniseur pour la langue « {language} » (format-rules.json, humanizer.languages)')]
    findings: list[Finding] = []
    tics = [(re.compile(t['pattern'], re.I), t) for t in rules['tics']]
    watch = [(re.compile(t['pattern'], re.I), t) for t in rules['watch']]
    counts: dict[str, list[int]] = {}
    maximum = rules['sentence_max_words']
    rhythm = rules['uniform_rhythm']
    for number, line, kind in body_lines(text):
        if kind != 'text' or HIDDEN_COMMENT.match(line):
            continue
        words = prose(line)
        for pattern, tic in tics:
            if m := pattern.search(words):
                findings.append(Finding('tic-ia', ERROR, number, f'« {m.group(0).strip()} » ({tic["kind"]}) : {tic["advice"]}'))
        for pattern, tic in watch:
            for _ in pattern.finditer(words):
                counts.setdefault(tic['pattern'], []).append(number)
        if not is_sentence_line(line) or any(re.match(skip, line) for skip in rules['not_sentences']):
            continue
        parts = sentences(line)
        for sentence in parts:
            if (n := word_count(sentence)) > maximum:
                findings.append(Finding('phrase-longue', ERROR, number, f'phrase de {n} mots (au plus {maximum}) : la couper à un connecteur, une idée par phrase (« {sentence[:50]}… »)'))
        lengths = [word_count(s) for s in parts]
        if len(lengths) >= rhythm['min_sentences'] and statistics.pstdev(lengths) / statistics.mean(lengths) < rhythm['max_variation']:
            findings.append(Finding('rythme', WARNING, number, f'{len(lengths)} phrases de même longueur ({", ".join(map(str, lengths))} mots) : alterner phrases courtes et longues'))
    for pattern, tic in watch:
        lines = counts.get(tic['pattern'], [])
        if len(lines) > tic['max_per_course']:
            findings.append(Finding('tic-ia-frequent', WARNING, lines[tic['max_per_course']], f'{tic["kind"]} employé {len(lines)} fois (au plus {tic["max_per_course"]} par cours, lignes {", ".join(map(str, lines))}) : {tic["advice"]}'))
    return sorted(findings, key=lambda f: (f.line, f.code))


# --- Reading ease ----------------------------------------------------------------


def syllables(word: str) -> int:
    """Written syllables of a French word: groups of vowels, without a silent final e."""
    rules = RULES['languages']['fr']['syllables']
    word = word.lower()
    groups = re.findall(f'[{rules["vowels"]}]+', word)
    count = len(groups)
    if count > 1 and re.search(rules['silent_ending'], word):
        count -= 1
    return max(1, count)


def reading_ease(text: str) -> float:
    """Kandel and Moles (1958): 207 − 1,015 × words per sentence − 73,6 × syllables per word."""
    formula = RULES['languages']['fr']['reading_ease']
    parts = [s for s in SENTENCE_END.split(prose(text).strip()) if WORD.search(s)]
    words = [w for s in parts for w in WORD.findall(s) if re.search(r'\w', w)]
    if not words:
        return 0.0
    return formula['constant'] - formula['per_word_in_sentence'] * len(words) / len(parts) - formula['per_syllable_in_word'] * sum(syllables(w) for w in words) / len(words)


def reading_ease_of_course(text: str) -> float:
    """Reading ease of the prose of a course (titles, tables, formulas and code left out)."""
    parts = [' '.join(sentences(line)) for _n, line, kind in body_lines(text) if kind == 'text' and is_sentence_line(line)]
    return reading_ease(' '.join(parts))


# --- Invariants ------------------------------------------------------------------


def invariants(text: str) -> list[str]:
    """What the humanizer must never change: header, titles, formulas, numbers, code, link targets, structure labels."""
    lines = text.split('\n')
    items: list[str] = []
    if lines and lines[0].strip() == '---':
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), 0)
        items += [f'en-tête : {line}' for line in lines[: end + 1]]
    skipped = set(RULES['invariants_skip_blocks'])
    inside = False
    for _number, line, kind in body_lines(text):
        bare = line.strip()
        if kind == 'text' and (inside or bare in skipped):
            # Easy-to-read blocks (« ::: facile ») are a second text for other readers, not the course's meaning.
            inside = bare != BLOCK_CLOSING if inside else True
            continue
        if kind == 'code':
            items.append(f'code : {line}')
            continue
        if kind == 'display':
            items.append(f'formule : {line.strip()}')
            continue
        bare = line.strip()
        if HEADING.match(line) or bare.startswith(':::'):
            items.append(f'titre : {bare}')
            continue
        if m := LABEL.match(line):
            items.append(f'étiquette : {m.group(1)}')
        without_code = line.replace('\\$', '')
        items += [f'code : {c}' for c in INLINE_CODE.findall(without_code)]
        without_code = INLINE_CODE.sub('', without_code)
        items += [f'formule : {f}' for f in DISPLAY_FORMULA.findall(without_code)]
        without_code = DISPLAY_FORMULA.sub('', without_code)
        items += [f'formule : {f}' for f in INLINE_FORMULA.findall(without_code)]
        rest = INLINE_FORMULA.sub('', without_code)
        items += [f'lien : {m.group(3)}' for m in LINK.finditer(rest)]
        items += [f'lien : {u}' for u in URL.findall(LINK.sub('', rest))]
        items += [f'nombre : {n}' for n in NUMBER.findall(URL.sub('', LINK.sub(lambda m: m.group(2), rest)))]
    return items


def invariants_fingerprint(text: str) -> str:
    """A short fingerprint of the invariants: equal before and after a pass of the humanizer."""
    return hashlib.sha256('\n'.join(invariants(text)).encode('utf-8')).hexdigest()[:FINGERPRINT_LENGTH]


# --- Command line ----------------------------------------------------------------


def compare(before: str, after: str) -> list[str]:
    """The invariants removed (−) or added (+) between two versions of a course."""
    return [line for line in difflib.unified_diff(invariants(before), invariants(after), lineterm='', n=0) if line[:1] in '+-' and not line.startswith(('+++', '---'))]


def language_of(text: str) -> str:
    field = RULES['language_field']
    m = re.search(rf'^{field}\s*:\s*(\S+)', text.split('\n---', 1)[0], re.M)
    return m.group(1) if m else RULES['default_language']


def main(arguments: list[str]) -> int:
    if len(arguments) == 3 and arguments[0] == '--compare':
        changes = compare(Path(arguments[1]).read_text(encoding='utf-8'), Path(arguments[2]).read_text(encoding='utf-8'))
        for change in changes:
            print(change)
        print('Invariants identiques : le sens est gardé.' if not changes else f'{len(changes)} invariant(s) changé(s) : le humaniseur ne doit changer ni formules, ni nombres, ni code, ni liens, ni titres.')
        return 1 if changes else 0
    if not arguments:
        print(__doc__)
        return 2
    errors = 0
    for name in arguments:
        text = Path(name).read_text(encoding='utf-8')
        findings = review(text, language_of(text))
        for f in findings:
            print(f'{name}:{f.line}: {"ERREUR" if f.severity == ERROR else "avert."} [{f.code}] {f.message}')
        errors += sum(1 for f in findings if f.severity == ERROR)
        print(f'{name} : lisibilité (Kandel et Moles) {reading_ease_of_course(text):.0f}, invariants {invariants_fingerprint(text)}, {len(findings)} remarque(s).')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
