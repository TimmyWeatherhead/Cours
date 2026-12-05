"""Tests du vérificateur de liens externes (tools/check_links.py).

Aucun accès au réseau : les réponses des sites, de YouTube et d'archive.org
sont simulées (unittest.mock) et les cours sont écrits dans un faux dépôt
temporaire.

Lancer : python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))

import check_links as cl  # noqa: E402

COURS = """---
titre: Un cours
---

Voir [la norme](https://exemple.fr/norme), [la vidéo](https://www.youtube.com/watch?v=abc123),
[une recherche](https://www.youtube.com/results?search_query=derivee) et [le site mort](https://mort.fr/page).
"""

# Réponses simulées : code HTTP par adresse.
REPONSES = {
    'https://exemple.fr/norme': 200,
    'https://mort.fr/page': 404,
}
ARCHIVE = 'https://web.archive.org/web/20250101000000/https://mort.fr/page'


def faux_status(url: str) -> int:
    if url.startswith('https://www.youtube.com/oembed'):
        return 404 if 'abc123' in url and FauxReseau.video_morte else 200
    return REPONSES.get(url, 200)


class FauxReseau:
    video_morte = False


class BaseTest(unittest.TestCase):
    def setUp(self) -> None:
        self._dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self._dossier.cleanup)
        self.racine = Path(self._dossier.name)
        (self.racine / 'maths').mkdir()
        self.cours = self.racine / 'maths' / 'cours.md'
        self.cours.write_text(COURS, encoding='utf-8')
        self._ici = os.getcwd()
        os.chdir(self.racine)  # les rapports sont écrits dans le dossier courant
        self.addCleanup(os.chdir, self._ici)
        FauxReseau.video_morte = False

    def lancer(self, *options: str, archive: str | None = ARCHIVE) -> tuple[int, dict]:
        with mock.patch.object(cl, 'status', side_effect=faux_status), \
             mock.patch.object(cl, 'archived', return_value=archive) as faux_archive, \
             mock.patch.object(sys, 'argv', ['check_links.py', str(self.racine), *options]), \
             contextlib.redirect_stdout(io.StringIO()):
            code = cl.main()
        self.faux_archive = faux_archive
        return code, json.loads((self.racine / 'verif-liens.json').read_text(encoding='utf-8'))


class TestVerdicts(BaseTest):
    def test_classe_les_liens(self):
        _, rapport = self.lancer()
        self.assertEqual(rapport['broken'], ['https://mort.fr/page'])
        self.assertIn('https://exemple.fr/norme', rapport['ok'])
        self.assertIn('https://www.youtube.com/watch?v=abc123', rapport['ok'])
        self.assertEqual(rapport['search'], ['https://www.youtube.com/results?search_query=derivee'])

    def test_video_supprimee_est_morte(self):
        FauxReseau.video_morte = True
        _, rapport = self.lancer()
        self.assertIn('https://www.youtube.com/watch?v=abc123', rapport['broken'])

    def test_site_qui_refuse_les_robots_est_a_verifier(self):
        REPONSES['https://exemple.fr/norme'] = 403
        self.addCleanup(REPONSES.__setitem__, 'https://exemple.fr/norme', 200)
        _, rapport = self.lancer()
        self.assertEqual(rapport['robots'], ['https://exemple.fr/norme'])


class TestTraitement(BaseTest):
    def test_rien_n_est_bloque_par_defaut(self):
        code, _ = self.lancer()
        self.assertEqual(code, 0)

    def test_strict_bloque_sur_un_lien_mort(self):
        code, _ = self.lancer('--strict')
        self.assertEqual(code, 1)

    def test_sans_reparer_le_cours_ne_change_pas(self):
        self.lancer()
        self.assertEqual(self.cours.read_text(encoding='utf-8'), COURS)
        self.faux_archive.assert_not_called()

    def test_reparer_remplace_par_la_copie_archivee(self):
        _, rapport = self.lancer('--reparer')
        texte = self.cours.read_text(encoding='utf-8')
        self.assertIn(f'[le site mort]({ARCHIVE})', texte)
        self.assertNotIn('](https://mort.fr/page)', texte)
        self.assertEqual(rapport['archive'], [{'avant': 'https://mort.fr/page', 'apres': ARCHIVE}])
        self.assertEqual(rapport['broken'], [])

    def test_reparer_sans_copie_archivee_laisse_le_lien_mort(self):
        _, rapport = self.lancer('--reparer', archive=None)
        self.assertIn('](https://mort.fr/page)', self.cours.read_text(encoding='utf-8'))
        self.assertEqual(rapport['broken'], ['https://mort.fr/page'])

    def test_une_video_n_est_jamais_remplacee_par_une_archive(self):
        FauxReseau.video_morte = True
        _, rapport = self.lancer('--reparer')
        self.assertIn('https://www.youtube.com/watch?v=abc123', rapport['broken'])
        self.assertIn('](https://www.youtube.com/watch?v=abc123)', self.cours.read_text(encoding='utf-8'))

    def test_rapport_pour_le_ticket(self):
        self.lancer('--reparer')
        ticket = (self.racine / 'verif-liens.md').read_text(encoding='utf-8')
        self.assertIn('Remplacés par leur copie sur archive.org (1)', ticket)
        self.assertIn('Liens cassés (0)', ticket)


class TestArchive(unittest.TestCase):
    def reponse(self, donnees: dict):
        faux = mock.MagicMock()
        faux.__enter__.return_value = io.BytesIO(json.dumps(donnees).encode())
        return faux

    def test_lit_la_copie_la_plus_proche(self):
        donnees = {'archived_snapshots': {'closest': {'available': True, 'status': '200', 'url': 'http://web.archive.org/web/1/https://mort.fr/page'}}}
        with mock.patch.object(cl.urllib.request, 'urlopen', return_value=self.reponse(donnees)):
            self.assertEqual(cl.archived('https://mort.fr/page'), 'https://web.archive.org/web/1/https://mort.fr/page')

    def test_aucune_copie(self):
        with mock.patch.object(cl.urllib.request, 'urlopen', return_value=self.reponse({'archived_snapshots': {}})):
            self.assertIsNone(cl.archived('https://mort.fr/page'))

    def test_archive_injoignable(self):
        with mock.patch.object(cl.urllib.request, 'urlopen', side_effect=OSError('réseau')):
            self.assertIsNone(cl.archived('https://mort.fr/page'))


if __name__ == '__main__':
    unittest.main()
