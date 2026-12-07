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
    ACADEMIC, COMPLEMENT, OFFICIAL, SourcePolicy, SourceTier, proof_findings)


def policy() -> SourcePolicy:
    return SourcePolicy(
        tiers=(
            SourceTier(OFFICIAL, 'Source officielle', ('education.gouv.fr',), (), True),
            SourceTier(ACADEMIC, 'Source universitaire', ('hal.science',), (r'(^|\.)univ-[a-z0-9-]+\.fr$', r'\.edu$'), True),
            SourceTier(COMPLEMENT, 'Site pédagogique', ('bibmath.net',), (), False),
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
        self.assertEqual([t.identifier for t in real.tiers], [OFFICIAL, ACADEMIC, COMPLEMENT])


if __name__ == '__main__':
    unittest.main()
