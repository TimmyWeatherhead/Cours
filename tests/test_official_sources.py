"""Tests of the official sources agent (tools/official_sources/).

The domain (authorities, official texts, registry) is tested with small
hand-made registries; the citation check with short course texts; the real
registry (tools/official-sources.json) with its own invariants. Each test's
docstring says in French what it checks: the test inventory
(tests/README.md) is built from it.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

from official_sources import (  # noqa: E402
    Authority,
    CitationCheck,
    OfficialText,
    Policy,
    SourceRegistry,
    load_registry,
    review_report,
)

TODAY = date(2026, 12, 6)
FRANCE = Authority('france', 'État français', ('education.gouv.fr', 'legifrance.gouv.fr'))
EUROPE = Authority('ue', 'Union européenne et zone euro', ('europa.eu',))
POLICY = Policy(max_age_days=31, warn_after_days=24, horizon_days=365)
MARKER = '> **Programme officiel**'
MARKERS = ('BO', 'Journal officiel', 'arrêté', 'règlement (UE)')


def text(identifier: str = 'lycee-2026', **changes) -> OfficialText:
    values = dict(
        identifier=identifier,
        citation=f'Programme {identifier}',
        authority='france',
        url='https://www.education.gouv.fr/bo/2026/Hebdo14',
        status='en vigueur',
        applies_from=date(2026, 9, 1),
        applies_until=None,
        replaced_by=None,
        verified=TODAY,
    )
    values.update(changes)
    return OfficialText(**values)


def registry(*texts: OfficialText) -> SourceRegistry:
    return SourceRegistry((FRANCE, EUROPE), texts or (text(),), POLICY)


def course(citation: str, links: str = '') -> list[tuple[int, str]]:
    lines = ['---', 'titre: Cours', '---', '', f'{MARKER} · {citation} · une partie', '', '# Le cours', links]
    return list(enumerate(lines, start=1))


class TestAuthority(unittest.TestCase):
    """Une autorité (État français, UE, ONU) et les adresses web qui font foi."""

    def test_official_domain_and_subdomain(self):
        """Sources officielles : une adresse du domaine d'une autorité, ou d'un de ses sous-domaines, est officielle."""
        self.assertTrue(FRANCE.publishes('https://www.education.gouv.fr/bo/2026/Hebdo14'))
        self.assertTrue(EUROPE.publishes('https://eur-lex.europa.eu/eli/reg/2016/679/oj'))

    def test_lookalike_domain_is_refused(self):
        """Sources officielles : un domaine qui imite un domaine officiel (education.gouv.fr.exemple.com) est refusé."""
        self.assertFalse(FRANCE.publishes('https://education.gouv.fr.exemple.com/bo'))
        self.assertFalse(FRANCE.publishes('https://www.snes.edu/programme.pdf'))


class TestOfficialText(unittest.TestCase):
    """Un texte officiel : dates d'application, remplacement, date de vérification."""

    def test_applies_between_its_dates(self):
        """Sources officielles : un texte s'applique entre sa date de début et sa date de fin, incluses."""
        old = text(applies_from=date(2020, 9, 1), applies_until=date(2027, 8, 31), status='remplacé', replaced_by='x')
        self.assertTrue(old.applies_on(TODAY))
        self.assertTrue(old.applies_on(date(2027, 8, 31)))
        self.assertFalse(old.applies_on(date(2027, 9, 1)))
        self.assertFalse(text(applies_from=date(2027, 9, 1)).applies_on(TODAY))

    def test_verification_age(self):
        """Sources officielles : un texte vérifié il y a plus de « max_age_days » jours est à revérifier."""
        self.assertFalse(text(verified=date(2026, 11, 6)).needs_review(TODAY, POLICY.max_age_days))
        self.assertTrue(text(verified=date(2026, 11, 4)).needs_review(TODAY, POLICY.max_age_days))


class TestSourceRegistry(unittest.TestCase):
    """Le registre : ses invariants (domaine officiel, remplacement connu, vérification récente)."""

    def test_valid_registry(self):
        """Sources officielles : un registre cohérent n'a aucun problème."""
        self.assertEqual(registry().problems(TODAY), [])

    def test_url_outside_the_authority(self):
        """Sources officielles : un texte dont l'adresse n'est pas sur un domaine de son autorité est refusé."""
        problems = registry(text(url='https://www.snes.edu/programme.pdf')).problems(TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn('domaine officiel', problems[0])

    def test_unknown_authority(self):
        """Sources officielles : un texte d'une autorité absente du registre est refusé."""
        problems = registry(text(authority='inconnue')).problems(TODAY)
        self.assertIn('autorité', ' '.join(problems))

    def test_replaced_text_needs_its_replacement(self):
        """Sources officielles : un texte « remplacé » nomme un texte du registre qui le remplace, et sa date de fin."""
        problems = registry(text(status='remplacé', replaced_by='absent', applies_until=None)).problems(TODAY)
        self.assertEqual(len(problems), 2)

    def test_text_in_force_without_replacement(self):
        """Sources officielles : un texte « en vigueur » ne nomme pas de remplaçant ; un état inconnu est refusé."""
        self.assertEqual(len(registry(text(replaced_by='lycee-2026')).problems(TODAY)), 1)
        self.assertEqual(len(registry(text(status='périmé')).problems(TODAY)), 1)

    def test_stale_verification(self):
        """Sources officielles : un texte vérifié il y a trop longtemps rend le registre « à revérifier »."""
        problems = registry(text(verified=date(2026, 10, 1))).problems(TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn('revérifier', problems[0])

    def test_duplicate_citation(self):
        """Sources officielles : deux textes ne peuvent pas avoir la même citation."""
        problems = registry(text('a', citation='Programme X'), text('b', citation='Programme X')).problems(TODAY)
        self.assertEqual(len(problems), 1)


class TestCitationCheck(unittest.TestCase):
    """Le contrôle des cours : le programme cité et les liens vers des textes officiels."""

    def setUp(self):
        old = text('dut-2010', citation='PPN du DUT (2010)', status='remplacé', replaced_by='lycee-2026',
                   applies_from=date(2010, 9, 1), applies_until=date(2021, 8, 31))
        future = text('terminale-2026', citation='Programme de terminale (BO n° 14 du 2 avril 2026)',
                      applies_from=date(2027, 9, 1))
        self.check = CitationCheck(registry(text(), old, future), MARKER, MARKERS)

    def codes(self, lines) -> list[str]:
        return [finding.code for finding in self.check.findings(lines, TODAY)]

    def test_known_text_in_force(self):
        """Sources officielles : un cours qui cite un programme du registre, applicable aujourd'hui, passe."""
        self.assertEqual(self.codes(course('Programme lycee-2026')), [])

    def test_unknown_text(self):
        """Sources officielles : un programme absent du registre des sources officielles est refusé."""
        self.assertEqual(self.codes(course('Programme inventé (BO n° 99)')), ['source-officielle'])

    def test_replaced_text_names_its_replacement(self):
        """Sources officielles : un programme remplacé est refusé, et le message nomme le texte qui le remplace."""
        findings = self.check.findings(course('PPN du DUT (2010)'), TODAY)
        self.assertEqual([finding.code for finding in findings], ['source-officielle'])
        self.assertIn('Programme lycee-2026', findings[0].message)

    def test_text_not_yet_applicable(self):
        """Sources officielles : un programme publié mais pas encore applicable est refusé jusqu'à sa date."""
        lines = course('Programme de terminale (BO n° 14 du 2 avril 2026)')
        self.assertEqual(self.codes(lines), ['source-officielle'])
        self.assertEqual([f.code for f in self.check.findings(lines, date(2027, 9, 1))], [])

    def test_official_text_linked_outside_official_sites(self):
        """Sources officielles : un lien vers un texte officiel (BO, arrêté…) doit pointer vers un domaine officiel."""
        copy = '[BO n° 14 du 2 avril 2026](https://www.snes.edu/programme.pdf)'
        source = '[BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14)'
        self.assertEqual(self.codes(course('Programme lycee-2026', copy)), ['source-lien'])
        self.assertEqual(self.codes(course('Programme lycee-2026', source)), [])

    def test_other_links_are_free(self):
        """Sources officielles : les autres liens (vidéos, sites de cours) ne sont pas contrôlés."""
        video = '[Vidéo : la dérivée](https://www.youtube.com/results?search_query=derivee)'
        self.assertEqual(self.codes(course('Programme lycee-2026', video)), [])


class TestReviewReport(unittest.TestCase):
    """Le relevé hebdomadaire : textes à revérifier bientôt et fins d'application proches."""

    def test_report_lists_due_and_ending_texts(self):
        """Sources officielles : le relevé annonce les textes à revérifier bientôt et ceux qui cessent de s'appliquer dans l'année."""
        due = text('a', citation='Texte A', verified=date(2026, 11, 10))
        ending = text('b', citation='Texte B', status='remplacé', replaced_by='a',
                      applies_from=date(2020, 9, 1), applies_until=date(2027, 8, 31))
        report = review_report(registry(due, ending), TODAY)
        self.assertIn('Texte A', report.markdown)
        self.assertIn('Texte B', report.markdown)
        self.assertEqual((len(report.due), len(report.ending)), (1, 1))

    def test_report_is_empty_when_everything_is_fresh(self):
        """Sources officielles : sans texte à revérifier ni fin proche, le relevé le dit en une ligne."""
        report = review_report(registry(), TODAY)
        self.assertEqual((report.due, report.ending), ([], []))
        self.assertIn('Rien à revérifier', report.markdown)


class TestRealRegistry(unittest.TestCase):
    """Le vrai registre tools/official-sources.json."""

    def setUp(self):
        self.registry = load_registry(Path(__file__).resolve().parent.parent / 'tools' / 'official-sources.json')

    def test_registry_names_france_europe_and_un(self):
        """Sources officielles : le registre couvre l'État français, l'Union européenne (euro) et l'ONU."""
        self.assertEqual({authority.identifier for authority in self.registry.authorities}, {'france', 'ue', 'onu'})

    def test_registry_is_consistent(self):
        """Sources officielles : le vrai registre respecte ses invariants à la date de sa dernière vérification."""
        latest = max(entry.verified for entry in self.registry.texts)
        self.assertEqual(self.registry.problems(latest), [])

    def test_terminale_2019_is_replaced_in_2027(self):
        """Sources officielles : le programme de spécialité de terminale de 2019 s'applique jusqu'au 31 août 2027, puis celui de 2026."""
        old = self.registry.by_id('terminale-specialite-2019')
        self.assertTrue(old.applies_on(date(2027, 6, 30)))
        self.assertFalse(old.applies_on(date(2027, 9, 1)))
        self.assertTrue(self.registry.by_id(old.replaced_by).applies_on(date(2027, 9, 1)))


class TestWeeklyScript(unittest.TestCase):
    """Le script du relevé hebdomadaire tools/check_sources.py."""

    def run_script(self, day: str, *options: str) -> tuple[int, str]:
        import check_sources
        with tempfile.TemporaryDirectory() as folder:
            code = check_sources.main([folder, '--date', day, *options])
            return code, (Path(folder) / check_sources.REPORT_FILE).read_text(encoding='utf-8')

    def test_writes_the_report(self):
        """Sources officielles : le relevé hebdomadaire écrit verif-sources.md et ne bloque rien par défaut."""
        code, report = self.run_script('2027-01-03')
        self.assertEqual(code, 0)
        self.assertIn('Sources officielles à revérifier', report)
        self.assertIn('Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019)', report)

    def test_strict_mode_fails_when_a_text_is_due(self):
        """Sources officielles : avec --strict, le relevé échoue quand un texte est à revérifier."""
        self.assertEqual(self.run_script('2027-01-03', '--strict')[0], 1)


if __name__ == '__main__':
    unittest.main()
