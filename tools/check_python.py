#!/usr/bin/env python3
"""Check the ```python run blocks of the courses: the Python checking agent's tool.

Usage:
    python3 tools/check_python.py <file.py>      (one block, for a quick try)

check_format.py calls check_code() on every ```python run block of every
course. On the site these blocks run in the visitor's browser (Pyodide),
so the checker runs each one for real, in an isolated Python, and reports:

- errors: syntax (warnings such as « \\s » in a non-raw string count as
  errors, they break the LaTeX), module not loaded in the browser,
  forbidden call (input, open, eval…), way round the guard of the site
  (inner names and attributes of Python, getattr with a computed name), exception or warning at run time,
  run too long, no output or too long an output, output that changes from
  one run to the next (chance without a seed, order of a set);
- warnings: number shown with too many decimals, no value of the
  demonstration's conclusion found in the output (agrees()).

Every value tied to the content (modules, names, limits) lives in the
« python_check » section of tools/format-rules.json. Messages are in
French: they are the tool's interface. Only the standard library is used.
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
import tempfile
import warnings
from dataclasses import dataclass
from pathlib import Path

RULES = json.loads(Path(__file__).with_name('format-rules.json').read_text(encoding='utf-8'))['python_check']
ERROR = 'error'
WARNING = 'warning'
TRACEBACK_LINE = re.compile(r'File "<string>", line (\d+)')
LONG_DECIMAL = re.compile(r'\d+\.(\d+)')
NUMBER = re.compile(r'(?<![\w.^_])\d+(?:[.,]\d+)?')


@dataclass
class Finding:
    severity: str
    code: str
    line: int  # line in the block, 1 = first line of code
    message: str


@dataclass
class Run:
    output: str
    errors: str
    status: int | None  # None: stopped after the time limit


def check_code(code: str) -> list[Finding]:
    """Every problem of one block of Python, static first, then by running it."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error')
            tree = ast.parse(code)
    except (SyntaxError, SyntaxWarning, ValueError) as error:
        line = getattr(error, 'lineno', None) or 1
        return [Finding(ERROR, 'python-syntaxe', line, f'Python refuse ce code : {error}')]
    static = check_tree(tree)
    if static:
        return static
    return check_runs([run(code, seed) for seed in RULES['hash_seeds']])


def check_tree(tree: ast.AST) -> list[Finding]:
    """Modules outside the allowed list, forbidden calls, chance without a seed."""
    findings = []
    allowed = set(RULES['allowed_modules'])
    imports_random = False
    seeded = False
    for node in ast.walk(tree):
        modules = []
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [node.module or '']
        for module in modules:
            top = module.split('.')[0]
            imports_random = imports_random or top == RULES['random_module']
            if top not in allowed:
                findings.append(Finding(ERROR, 'python-module', node.lineno, f'module « {module} » non disponible dans le navigateur ; modules permis : {", ".join(sorted(allowed))}'))
        findings.extend(detours(node))
        if isinstance(node, ast.Call):
            name = called_name(node.func)
            if name in RULES['forbidden_calls']:
                findings.append(Finding(ERROR, 'python-interdit', node.lineno, f'« {name}() » est interdit dans un cours (le bloc tourne dans le navigateur du visiteur)'))
            if name in RULES['seed_calls'] and (node.args or node.keywords):
                seeded = True
    if imports_random and not seeded:
        findings.append(Finding(ERROR, 'python-hasard', 1, f'hasard sans graine : fixer la graine, « random.seed(1) » ou « random.Random(1) », pour que le résultat affiché soit celui du texte'))
    return findings


def detours(node: ast.AST) -> list[Finding]:
    """Ways round the guard of the site: inner names and attributes of Python, attributes named at run time."""
    refused = '(détour vers l\'intérieur de Python, refusé par la garde du site)'
    if isinstance(node, ast.Name) and node.id in RULES['forbidden_names']:
        return [Finding(ERROR, 'python-interdit', node.lineno, f'« {node.id} » est interdit dans un cours {refused}')]
    if isinstance(node, ast.Attribute) and node.attr in RULES['forbidden_attributes']:
        return [Finding(ERROR, 'python-interdit', node.lineno, f'l\'attribut « .{node.attr} » est interdit dans un cours {refused}')]
    if isinstance(node, ast.Call) and called_name(node.func) in RULES['attribute_calls'] and isinstance(node.func, ast.Name):
        name = node.args[1] if len(node.args) > 1 else None
        written = isinstance(name, ast.Constant) and isinstance(name.value, str)
        if not written or is_special(name.value):
            return [Finding(ERROR, 'python-interdit', node.lineno, f'« {node.func.id}() » doit recevoir un nom d\'attribut ordinaire, écrit tel quel entre guillemets {refused}')]
    return []


def is_special(name: str) -> bool:
    """A name such as __init__ or __globals__."""
    return name.startswith('__') and name.endswith('__')


def called_name(function: ast.expr) -> str:
    if isinstance(function, ast.Name):
        return function.id
    if isinstance(function, ast.Attribute):
        return function.attr
    return ''


def run(code: str, seed: int) -> Run:
    """Run the block in an isolated Python (-I), warnings as errors, in an empty folder."""
    environment = {'PATH': os.environ.get('PATH', ''), 'PYTHONHASHSEED': str(seed), 'PYTHONIOENCODING': 'utf-8'}
    with tempfile.TemporaryDirectory() as folder:
        try:
            done = subprocess.run(
                [sys.executable, '-I', '-W', 'error', '-c', code],
                capture_output=True, text=True, encoding='utf-8', cwd=folder, env=environment,
                timeout=RULES['timeout_seconds'], preexec_fn=limit_memory if os.name == 'posix' else None,
            )
        except subprocess.TimeoutExpired:
            return Run('', '', None)
    return Run(done.stdout, done.stderr, done.returncode)


def limit_memory() -> None:
    """A block may not take more memory than the limit of the rules."""
    import resource
    limit = RULES['memory_megabytes'] * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))


def check_runs(runs: list[Run]) -> list[Finding]:
    first = runs[0]
    if first.status is None:
        return [Finding(ERROR, 'python-duree', 1, f'le bloc tourne plus de {RULES["timeout_seconds"]} s (boucle sans fin ?)')]
    if first.status != 0 or first.errors.strip():
        lines = TRACEBACK_LINE.findall(first.errors)
        last = first.errors.strip().split('\n')[-1] if first.errors.strip() else f'code de sortie {first.status}'
        return [Finding(ERROR, 'python-execution', int(lines[-1]) if lines else 1, f'le bloc plante : {last}')]
    output = first.output
    if not output.strip():
        return [Finding(ERROR, 'python-sortie', 1, 'le bloc n\'affiche rien : il doit afficher le résultat du texte (print)')]
    findings = []
    count = len(output.rstrip('\n').split('\n'))
    if count > RULES['max_output_lines']:
        findings.append(Finding(ERROR, 'python-sortie', 1, f'{count} lignes affichées, {RULES["max_output_lines"]} au plus sous un cours'))
    if any(other.output != output for other in runs[1:]):
        findings.append(Finding(ERROR, 'python-hasard', 1, 'la sortie change d\'une exécution à l\'autre (hasard sans graine, ordre d\'un ensemble…)'))
    for m in LONG_DECIMAL.finditer(output):
        if len(m.group(1)) > RULES['max_decimals']:
            findings.append(Finding(WARNING, 'python-arrondi', 1, f'« {m.group(0)} » : arrondir comme le texte (round, ou :.3f dans une f-string)'))
            break
    return findings


def numbers(text: str) -> list[str]:
    """The numbers written in a text or a formula, as written (« 0,966 », « 2842 »)."""
    text = text.replace('{,}', ',').replace('\\,', '').replace(' ', '').replace(' ', '')
    text = re.sub(r'(\d) (\d{3})(?!\d)', r'\1\2', text)
    return NUMBER.findall(text)


def agrees(conclusion: str, output: str) -> bool:
    """A value of the conclusion is found in the output, rounded as in the text, or as a fraction of a percentage."""
    expected = [n for n in numbers(conclusion) if float(n.replace(',', '.')) not in RULES['ignored_numbers']]
    if not expected:
        return True
    shown = [float(n.replace(',', '.')) for n in numbers(output)]
    for written in expected:
        value = float(written.replace(',', '.'))
        decimals = len(written.replace(',', '.').split('.')[1]) if any(c in written for c in ',.') else 0
        for number in shown:
            if any(round(number * factor, decimals) == value for factor in RULES['scale_factors']):
                return True
    return False


def main(arguments: list[str]) -> int:
    if len(arguments) != 1:
        print(__doc__)
        return 2
    findings = check_code(Path(arguments[0]).read_text(encoding='utf-8'))
    for f in findings:
        print(f'{arguments[0]}:{f.line}: {"ERREUR" if f.severity == ERROR else "avert."} [{f.code}] {f.message}')
    return 1 if any(f.severity == ERROR for f in findings) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
