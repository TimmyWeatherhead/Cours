"""Easy-to-read rules for readers recognised by the MDPH: one idea per short sentence, affirmative and active, digits, no italics."""

from __future__ import annotations

import re

from . import acronyms, rules, text
from .findings import Finding

ADVICE = {
    'facile-negation': 'tournure négative « {found} » : dire la même chose à la forme affirmative',
    'facile-passif': 'voix passive « {found} » : dire qui fait l\'action (« le professeur trace la flèche »)',
    'facile-subjonctif': 'subjonctif après « {found} » : écrire deux phrases simples',
    'facile-nombre': 'nombre en lettres « {found} » : écrire le nombre en chiffres',
    'facile-italique': 'italique « {found} » : difficile à lire (dyslexie) ; mettre en gras ce qui est important',
}


def review(lines: list[tuple[int, str]], profile: rules.Profile) -> list[Finding]:
    settings = rules.easy_read_rules()
    patterns = {
        'facile-negation': re.compile(settings['negation'], re.I),
        'facile-passif': re.compile(settings['passive'], re.I),
        'facile-subjonctif': re.compile(settings['subjunctive'], re.I),
        'facile-nombre': re.compile(settings['number_words'], re.I),
    }
    italic = re.compile(settings['italic'])
    found: list[Finding] = []
    for number, line in lines:
        if m := italic.search(line.replace('**', '')):
            found.append(finding('facile-italique', number, ADVICE['facile-italique'].format(found=m.group(0))))
        words = text.readable(line)
        for code, pattern in patterns.items():
            if m := pattern.search(words):
                found.append(finding(code, number, ADVICE[code].format(found=m.group(0).strip())))
        found += punctuation(number, words, profile)
        for sentence in text.sentences(line):
            if (count := text.word_count(sentence)) > profile.settings['sentence_max_words']:
                found.append(finding('facile-phrase', number, f'phrase de {count} mots (au plus {profile.settings["sentence_max_words"]}) : une seule idée par phrase (« {sentence[:50]}… »)'))
    found += acronyms.review(lines, 'facile-sigle')
    found += reading_ease(lines, profile)
    return found


def punctuation(number: int, words: str, profile: rules.Profile) -> list[Finding]:
    semicolon = rules.easy_read_rules()['semicolon']
    longest = max((text.word_count(p) for p in re.findall(r'\(([^)]*)\)', words)), default=0)
    if semicolon in words or longest > profile.settings['long_parenthesis_words']:
        return [finding('facile-ponctuation', number, 'point-virgule ou longue parenthèse : couper en phrases simples, une idée par phrase')]
    return []


def reading_ease(lines: list[tuple[int, str]], profile: rules.Profile) -> list[Finding]:
    """Reading ease of Kandel and Moles of the whole passage, once it is long enough to be measured."""
    target = profile.settings['reading_ease']
    words = ' '.join(' '.join(text.sentences(line)) for _n, line in lines)
    if not lines or text.word_count(words) < target['min_words']:
        return []
    score = text.reading_ease(words)
    if score >= target['min']:
        return []
    return [finding('facile-lisibilite', lines[0][0], f'lisibilité {score:.0f} (Kandel et Moles), au moins {target["min"]} attendu : mots plus courts et plus courants, phrases plus courtes')]


def finding(code: str, line: int, message: str) -> Finding:
    return Finding(code, rules.severity(code), line, message)
