"""Tests of the quality of the sources (tools/source_quality/).

Rule of Timmy (2026-12-07): a demonstration comes from an official source of
its field; failing that, from a source that keeps the university quality of
the information. The rule applies to every agent. The policy sorts a web
address into a tier (official, university, complement); only the first two
are enough on their own. Tests run on a policy written in the test, then on
the real files of the repository. Each test's docstring says in French what
it checks.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

from source_quality import repository  # noqa: E402
from source_quality.domain import (  # noqa: E402
    ACADEMIC, COMPLEMENT, EXCLUDED, OFFICIAL, PROFESSIONAL, WATCH, DirectorySection, DirectorySite, SourceDirectory,
    SourcePolicy, SourceTier, proof_findings)


def policy() -> SourcePolicy:
    return SourcePolicy(
        tiers=(
            SourceTier(OFFICIAL, 'Source officielle', ('education.gouv.fr',), (), True),
            SourceTier(ACADEMIC, 'Source universitaire', ('hal.science',), (r'(^|\.)univ-[a-z0-9-]+\.fr$', r'\.edu$'), True),
            SourceTier(COMPLEMENT, 'Site pédagogique', ('bibmath.net',), (), False),
            SourceTier(WATCH, 'Veille', ('korben.info',), (), False, web_reading=False),
            SourceTier(EXCLUDED, 'Exclu', ('reddit.com',), (), False, refused=True, web_reading=False),
        ),
        criteria=('Auteur universitaire identifiable.',),
        excluded=('Forums.',),
        search_order=('Source officielle, puis universitaire.',),
    )


class TestTiers(unittest.TestCase):
    def test_official_domain_and_subdomain(self):
        """qualité des sources : un site de l'État et ses sous-domaines sont des sources officielles."""
        self.assertEqual(policy().tier_of('https://eduscol.education.gouv.fr/doc.pdf').identifier, OFFICIAL)
        self.assertEqual(policy().tier_of('https://education.gouv.fr/x').identifier, OFFICIAL)

    def test_lookalike_domain_is_not_official(self):
        """qualité des sources : un domaine qui imite un site officiel (education.gouv.fr.exemple.com) n'est pas reconnu."""
        self.assertIsNone(policy().tier_of('https://education.gouv.fr.exemple.com/x'))
        self.assertIsNone(policy().tier_of('https://faux-education.gouv.fr/x'))

    def test_university_patterns(self):
        """qualité des sources : un site d'université (univ-….fr, .edu) ou HAL est une source universitaire."""
        for url in ('https://perso.univ-rennes1.fr/a.pdf', 'https://math.mit.edu/x', 'https://hal.science/hal-1'):
            self.assertEqual(policy().tier_of(url).identifier, ACADEMIC, url)

    def test_complement_is_not_enough_alone(self):
        """qualité des sources : un site pédagogique est classé « complément » et ne suffit pas seul."""
        tier = policy().tier_of('https://www.bibmath.net/demo')
        self.assertEqual(tier.identifier, COMPLEMENT)
        self.assertFalse(tier.sufficient)

    def test_unknown_site(self):
        """qualité des sources : un blog inconnu n'est dans aucune catégorie."""
        self.assertIsNone(policy().tier_of('https://blog-de-maths.example.com/'))


class TestProofFindings(unittest.TestCase):
    def test_official_or_university_source_passes(self):
        """démonstration : une source officielle ou universitaire suffit, un complément peut s'y ajouter."""
        self.assertEqual(proof_findings(policy(), ['https://perso.univ-rennes1.fr/a.pdf', 'https://www.bibmath.net/d']), [])

    def test_no_source(self):
        """démonstration : sans lien de source, la démonstration est signalée."""
        self.assertEqual(len(proof_findings(policy(), [])), 1)

    def test_only_complements(self):
        """démonstration : un site pédagogique seul ne suffit pas."""
        findings = proof_findings(policy(), ['https://www.bibmath.net/d'])
        self.assertEqual(len(findings), 1)
        self.assertIn('complément', findings[0])

    def test_unknown_site_is_named(self):
        """démonstration : un site inconnu est nommé, pour qu'on le classe dans tools/source-quality.json s'il répond aux critères."""
        findings = proof_findings(policy(), ['https://perso.univ-rennes1.fr/a.pdf', 'https://blog.example.com/x'])
        self.assertEqual(len(findings), 1)
        self.assertIn('blog.example.com', findings[0])


    def test_refused_site_is_named(self):
        """démonstration : un site exclu (forum, questions-réponses) est refusé, même à côté d'une bonne source."""
        findings = proof_findings(policy(), ['https://perso.univ-rennes1.fr/a.pdf', 'https://www.reddit.com/r/x'])
        self.assertEqual(len(findings), 1)
        self.assertIn('reddit.com', findings[0])
        self.assertIn('exclu', findings[0])

    def test_watch_site_is_not_enough_alone(self):
        """démonstration : un site de veille (presse, blog) ne suffit pas seul."""
        self.assertEqual(len(proof_findings(policy(), ['https://korben.info/x'])), 1)


def directory() -> SourceDirectory:
    return SourceDirectory((
        DirectorySection('Informatique', (DirectorySite('Korben', 'https://korben.info', ''),
                                          DirectorySite('Université', 'https://www.univ-lille.fr', 'cours'))),
        DirectorySection('Aéronautique', (DirectorySite('Inconnu', 'https://example.com', ''),)),
    ))


class TestDirectory(unittest.TestCase):
    def test_sites_grouped_by_tier_in_policy_order(self):
        """annuaire : les sites d'un domaine sont rangés par niveau de confiance, du plus sûr au moins sûr."""
        groups = policy().by_tier(directory().sections[0])
        self.assertEqual([tier.identifier for tier, _ in groups], [ACADEMIC, WATCH])
        self.assertEqual([site.name for site in groups[0][1]], ['Université'])

    def test_unclassified_sites_are_listed(self):
        """annuaire : un site de l'annuaire qu'aucun niveau ne couvre est signalé, pour le classer."""
        self.assertEqual([site.name for site in policy().unclassified(directory())], ['Inconnu'])

    def test_duplicates_are_listed(self):
        """annuaire : un site présent deux fois (même hôte et même chemin) est signalé comme doublon."""
        twice = SourceDirectory((DirectorySection('A', (DirectorySite('X', 'https://www.x.org/', ''),)),
                                 DirectorySection('B', (DirectorySite('X bis', 'https://x.org', ''),))))
        self.assertEqual(twice.duplicates(), ['x.org'])
        self.assertEqual(directory().duplicates(), [])

    def test_unreadable_tiers(self):
        """annuaire : les sites de veille et les sites exclus ne sont pas lus par les agents sur le web."""
        readable = [tier.identifier for tier in policy().tiers if tier.web_reading]
        self.assertEqual(readable, [OFFICIAL, ACADEMIC, COMPLEMENT])


class TestRepository(unittest.TestCase):
    def test_real_policy_takes_official_authorities(self):
        """qualité des sources : les domaines officiels viennent du registre des sources officielles (Légifrance, Éduscol, UE, ONU)."""
        real = repository.load_policy(ROOT)
        for url in ('https://www.legifrance.gouv.fr/x', 'https://eduscol.education.gouv.fr/x', 'https://eur-lex.europa.eu/x', 'https://www.un.org/x'):
            self.assertEqual(real.tier_of(url).identifier, OFFICIAL, url)

    def test_real_policy_has_guidance(self):
        """qualité des sources : le fichier de règles donne l'ordre de recherche, les critères universitaires et les exclusions."""
        real = repository.load_policy(ROOT)
        self.assertTrue(real.search_order and real.criteria and real.excluded)
        self.assertEqual([t.identifier for t in real.tiers], [OFFICIAL, ACADEMIC, COMPLEMENT, PROFESSIONAL, WATCH, EXCLUDED])

    def test_real_directory_is_classified_without_duplicates(self):
        """annuaire : chaque site de l'annuaire réel a un niveau de confiance, et aucun n'y est deux fois."""
        real = repository.load_policy(ROOT)
        self.assertTrue(real.directory.sections)
        self.assertEqual([site.url for site in real.unclassified(real.directory)], [])
        self.assertEqual(real.directory.duplicates(), [])

    def test_real_code_quality_has_bem_for_css(self):
        """qualité du code : la méthodologie BEM est la référence de qualité du CSS, classée et sans doublon (demande de Timmy, 2026-12-17)."""
        real = repository.load_policy(ROOT)
        css = next(section for section in real.code_quality.sections if section.field == 'CSS')
        self.assertIn('https://en.bem.info/methodology/css/', [site.url for site in css.sites])
        self.assertEqual([site.url for site in real.unclassified(real.code_quality)], [])
        self.assertEqual(real.code_quality.duplicates(), [])
        self.assertTrue(real.tier_of('https://en.bem.info/methodology/css/').web_reading)

    def test_real_publimath_is_a_complement_for_mathematics(self):
        """annuaire : PUBLIMATH (catalogue ADIREM-APMEP) est dans le domaine « Mathématiques et enseignement », comme complément seulement."""
        real = repository.load_policy(ROOT)
        section = next(s for s in real.directory.sections if s.field == 'Mathématiques et enseignement')
        self.assertIn('https://publimath.fr', [site.url for site in section.sites])
        for url in ('https://publimath.fr/x', 'https://bibnum.publimath.fr/AAA/AAA18001.pdf'):
            tier = real.tier_of(url)
            self.assertEqual(tier.identifier, COMPLEMENT, url)
            self.assertFalse(tier.sufficient)

    def test_real_dila_legal_data_is_official(self):
        """annuaire : les données juridiques ouvertes de la DILA (LEGI, JORF…) sont une source officielle, dans le domaine « Droit et textes officiels »."""
        real = repository.load_policy(ROOT)
        section = next(s for s in real.directory.sections if s.field == 'Droit et textes officiels')
        self.assertIn('https://www.dila.gouv.fr/services/repertoire-des-informations-publiques/les-donnees-juridiques',
                      [site.url for site in section.sites])
        for url in ('https://www.dila.gouv.fr/x', 'https://echanges.dila.gouv.fr/OPENDATA/LEGI/'):
            self.assertEqual(real.tier_of(url).identifier, OFFICIAL, url)

    def test_real_forums_are_refused(self):
        """annuaire : les forums et sites de questions-réponses de l'annuaire (Reddit, Stack Overflow…) sont exclus."""
        real = repository.load_policy(ROOT)
        for url in ('https://www.reddit.com/r/aviation', 'https://stackoverflow.com', 'https://aviation.stackexchange.com'):
            self.assertTrue(real.tier_of(url).refused, url)


if __name__ == '__main__':
    unittest.main()
