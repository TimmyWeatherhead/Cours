#!/usr/bin/env python3
"""Vérifie la mise en forme des cours Markdown selon les règles de Timmy.

Usage :
    python3 tools/check_format.py [dossier des cours] [--json rapport.json]

Les règles viennent du prompt de rédaction et du gabarit de chapitre
(mathematiques/parcours/prompt-redaction-cours.md et modele-chapitre.md),
et des demandes faites pendant la relecture des cours.

Deux familles de règles :
- règles communes : tous les cours (tout .md sauf index.md) ;
- règles des chapitres de maths : les cours des dossiers mathematiques/fil-*.

Chaque problème a un code (« maths-sections », « svg-titre »…), un fichier,
une ligne et un message. Le script sort avec le code 1 s'il trouve au moins
une erreur, 0 sinon. Les avertissements sont affichés sans faire échouer.

Le script n'utilise que la bibliothèque standard de Python.
"""

from __future__ import annotations

import json
import os
import re
from urllib.parse import unquote
import sys
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from pathlib import Path

# --- Règles fixées par Timmy -------------------------------------------------

#: Les neuf grandes sections d'un chapitre de maths, dans l'ordre.
SECTIONS_MATHS = [
    'Ce que la notion représente',
    'Les formules',
    'Le lien dans le fil rouge',
    'Exemple travaillé',
    'Pièges classiques',
    'Exercices corrigés',
    "Ce qu'il faut retenir",
    'Récapitulatif / antisèche',
    'Ressources et liens',
]

#: Première étiquette d'un chapitre de maths : la classe, et le niveau attendu.
NIVEAU_PAR_CLASSE = {
    '3eme': 'debutant',
    'seconde': 'debutant',
    'premiere': 'intermediaire',
    'terminale': 'intermediaire',
    'but-gmp': 'avance',
}

PHRASE_EXERCICES = 'Mettez en pratique. Essayez chaque exercice avant de regarder la solution.'
TITRES_PIEGES = ['Piège classique', 'Piège n°2', 'Piège n°3']
EN_TETE_ANTISECHE = '| Ce que je veux faire | Outil / formule | Section |'
LIEN_ANNUAIRE = '[Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)'
CHAMPS_OBLIGATOIRES = ['titre', 'niveau', 'tags', 'ordre', 'resume']

#: Mots de niveau interdits dans un titre (le site affiche déjà le niveau).
MOTS_DE_NIVEAU = re.compile(
    r'\b(debutant|intermediaire|avance|expert)\b'
)

#: Nombre maximal de mots par ligne d'étiquette Mermaid (règle : 2 à 4 mots).
MOTS_PAR_LIGNE_MERMAID = 5

#: Couleur de texte la plus claire permise dans un dessin (#374151), et les
#: couleurs de la palette des dessins, permises pour les étiquettes d'objets.
TEXTE_LE_PLUS_CLAIR = '#374151'
PALETTE_DESSINS = {'#2563eb', '#ea580c', '#7c3aed', '#059669', '#6b7280', '#dc2626', '#b45309', '#0891b2', '#db2777'}
TAILLE_TEXTE_MINI = 12.0
TAILLE_INDICE_MINI = 9.0


@dataclass
class Probleme:
    code: str
    fichier: str
    ligne: int
    message: str
    gravite: str = 'erreur'


@dataclass
class Rapport:
    problemes: list[Probleme] = field(default_factory=list)
    cours: int = 0
    dessins: int = 0

    def erreur(self, code: str, fichier: str, ligne: int, message: str) -> None:
        self.problemes.append(Probleme(code, fichier, ligne, message, 'erreur'))

    def alerte(self, code: str, fichier: str, ligne: int, message: str) -> None:
        self.problemes.append(Probleme(code, fichier, ligne, message, 'avertissement'))

    @property
    def erreurs(self) -> list[Probleme]:
        return [p for p in self.problemes if p.gravite == 'erreur']


# --- Lecture d'un cours -------------------------------------------------------


def sans_accents(texte: str) -> str:
    forme = unicodedata.normalize('NFD', texte)
    return ''.join(c for c in forme if unicodedata.category(c) != 'Mn').lower()


@dataclass
class Bloc:
    """Un bloc de code clôturé (```), avec sa langue et ses lignes."""

    langue: str
    debut: int  # numéro de la ligne d'ouverture (1 = première ligne du fichier)
    lignes: list[str]


@dataclass
class Cours:
    chemin: Path
    nom: str  # chemin relatif affiché dans le rapport
    en_tete: dict[str, str]
    fin_en_tete: int  # numéro de la ligne « --- » qui ferme l'en-tête
    lignes: list[str]  # toutes les lignes du fichier
    texte: list[tuple[int, str]]  # lignes du corps hors blocs de code, avec leur numéro
    blocs: list[Bloc]


def lire_cours(chemin: Path, racine: Path) -> Cours | None:
    lignes = chemin.read_text(encoding='utf-8').split('\n')
    if not lignes or lignes[0].strip() != '---':
        return None
    en_tete: dict[str, str] = {}
    fin = None
    for i in range(1, len(lignes)):
        if lignes[i].strip() == '---':
            fin = i + 1
            break
        m = re.match(r'^([A-Za-z_]+)\s*:\s*(.*)$', lignes[i])
        if m:
            en_tete[m.group(1)] = m.group(2).strip()
    if fin is None:
        return None
    texte: list[tuple[int, str]] = []
    blocs: list[Bloc] = []
    ouvert: Bloc | None = None
    cloture = ''
    for numero in range(fin + 1, len(lignes) + 1):
        ligne = lignes[numero - 1]
        nue = ligne.strip()
        if ouvert is None:
            m = re.match(r'^(`{3,}|~{3,})\s*([\w+-]*)', nue)
            if m:
                cloture = m.group(1)
                ouvert = Bloc(m.group(2), numero, [])
                continue
            texte.append((numero, ligne))
        else:
            if nue.startswith(cloture) and nue.strip('`~') == '':
                blocs.append(ouvert)
                ouvert = None
                continue
            ouvert.lignes.append(ligne)
    if ouvert is not None:
        blocs.append(ouvert)
    return Cours(chemin, str(chemin.relative_to(racine)), en_tete, fin, lignes, texte, blocs)


def liste_yaml(valeur: str) -> list[str]:
    valeur = valeur.strip()
    if valeur.startswith('[') and valeur.endswith(']'):
        valeur = valeur[1:-1]
    return [v.strip().strip('"\'') for v in valeur.split(',') if v.strip()]


def morceaux_math(ligne: str) -> list[str]:
    """Les formules $…$ d'une ligne (hors $$), sans le code `…` en ligne."""
    ligne = re.sub(r'`[^`]*`', '', ligne)
    ligne = ligne.replace('\\$', '')
    if '$$' in ligne:
        return [m for m in re.findall(r'\$\$(.+?)\$\$', ligne)]
    return re.findall(r'\$([^$]+)\$', ligne)


# --- Règles communes ----------------------------------------------------------


def verifier_commun(cours: Cours, rapport: Rapport) -> None:
    nom = cours.nom
    for champ in CHAMPS_OBLIGATOIRES:
        if not cours.en_tete.get(champ):
            rapport.erreur('en-tete-champ', nom, 1, f'champ « {champ} » absent ou vide dans l\'en-tête')

    titre = cours.en_tete.get('titre', '')
    if MOTS_DE_NIVEAU.search(sans_accents(titre)):
        rapport.erreur('titre-niveau', nom, 2, f'le titre contient un niveau (« {titre} ») : le site l\'affiche déjà')

    premier = next(((n, l) for n, l in cours.texte if l.strip()), None)
    if premier and premier[1].startswith('# ') and sans_accents(premier[1][2:].strip()) == sans_accents(titre):
        rapport.erreur('titre-repete', nom, premier[0], 'le texte recommence par « # titre » : le site affiche déjà le titre')

    # Sauts de niveau de titre (# puis ###).
    precedent = 0
    for n, ligne in cours.texte:
        m = re.match(r'^(#{1,6})\s', ligne)
        if m:
            niveau = len(m.group(1))
            if precedent and niveau > precedent + 1:
                rapport.erreur('titre-saut', nom, n, f'titre de niveau {niveau} après un titre de niveau {precedent}')
            precedent = niveau

    # Formules : $$ appariés, pas de % dans \text{}.
    ouvert = None
    for n, ligne in cours.texte:
        nue = re.sub(r'`[^`]*`', '', ligne).replace('\\$', '')
        compte = nue.count('$$')
        if compte % 2 == 1:
            ouvert = n if ouvert is None else None
        for formule in morceaux_math(ligne) + ([nue.strip()] if ouvert and '$$' not in nue else []):
            if re.search(r'\\text\{[^}]*(?<!\\)%[^}]*\}', formule):
                rapport.erreur('katex-pourcent', nom, n, 'un « % » dans \\text{} casse KaTeX : écrire \\ \\% hors du \\text{}')
    if ouvert is not None:
        rapport.erreur('katex-bloc-ouvert', nom, ouvert, 'bloc $$ jamais refermé')

    # Images : texte alternatif non vide.
    for n, ligne in cours.texte:
        for alt, cible in re.findall(r'!\[([^\]]*)\]\(([^)\s]+)\)', ligne):
            if not alt.strip():
                rapport.erreur('image-alt', nom, n, f'image sans texte alternatif : {cible}')

    # Liens vers d'autres cours : la cible doit exister. Règle vérifiée à
    # chaque mise à jour du site (un cours renommé ou supprimé casse les liens).
    for n, ligne in cours.texte:
        sans_code = re.sub(r'`[^`]*`', '', ligne)
        for texte_lien, cible in LIEN_TEXTE.findall(sans_code):
            if re.match(r'^(?:[a-z][a-z0-9+.-]*:|#|/)', cible, re.I):
                continue
            chemin_cible = unquote(cible.split('#', 1)[0])
            if chemin_cible and not (cours.chemin.parent / chemin_cible).exists():
                rapport.erreur('lien-cours', nom, n, f'lien « {texte_lien} » vers {cible} : fichier introuvable')


# --- Règles des chapitres de maths -------------------------------------------


def sections(cours: Cours) -> list[tuple[str, int, list[tuple[int, str]]]]:
    """Découpe le corps en sections « # » : (titre, ligne, lignes de la section)."""
    resultat: list[tuple[str, int, list[tuple[int, str]]]] = []
    for n, ligne in cours.texte:
        if ligne.startswith('# '):
            resultat.append((ligne[2:].strip(), n, []))
        elif resultat:
            resultat[-1][2].append((n, ligne))
    return resultat


def blocs_entre(cours: Cours, debut: int, fin: int, langue: str) -> list[Bloc]:
    return [b for b in cours.blocs if b.langue == langue and debut < b.debut < fin]


def citations(lignes: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Les citations (« > ») d'une suite de lignes : (ligne, première ligne)."""
    resultat = []
    dedans = False
    for n, ligne in lignes:
        if ligne.startswith('>'):
            if not dedans:
                resultat.append((n, ligne))
            dedans = True
        else:
            dedans = False
    return resultat


#: Une formule qui se termine par un résultat chiffré (« = 12{,}5 », « ≈ 34{,}7 mm »).
RESULTAT_FINAL = re.compile(r'(=|\\approx)\s*[-−]?\s*[\d{},.\\ ]+(\\[,;! ]*\\?(text|mathrm)\{[^}]*\}|\s*\\%|\s*°)?\s*$')


def est_calcul_a_fraction(formule: str) -> bool:
    """Vrai pour un calcul chiffré avec une fraction, qui doit aller en bloc.

    Une fraction qui nomme une fonction ($\\frac{1}{x}$) ou une relation
    littérale ($\\rho = \\frac{m}{V}$) peut rester dans la phrase ; un calcul
    qui aboutit à un nombre ($\\frac{600}{3{,}24} \\approx 185$) va sur sa ligne.
    """
    return fraction_chiffree(formule) and bool(RESULTAT_FINAL.search(formule))


def arguments_de_fractions(formule: str) -> list[str]:
    """Le numérateur et le dénominateur de chaque \\frac, accolades imbriquées comprises."""
    resultat = []
    for m in re.finditer(r'\\[dt]?frac\s*', formule):
        i = m.end()
        for _ in range(2):
            if i >= len(formule) or formule[i] != '{':
                break
            profondeur, debut = 0, i
            while i < len(formule):
                if formule[i] == '{':
                    profondeur += 1
                elif formule[i] == '}':
                    profondeur -= 1
                    if profondeur == 0:
                        break
                i += 1
            resultat.append(formule[debut + 1:i])
            i += 1
            while i < len(formule) and formule[i] == ' ':
                i += 1
    return resultat


def fraction_chiffree(formule: str) -> bool:
    """Vrai si une fraction a un nombre au numérateur ou au dénominateur."""
    return any(re.search(r'\d', argument) for argument in arguments_de_fractions(formule))


#: Une image SVG ; le texte alternatif peut contenir des crochets (« sur [0 ; 10] »).
#: Lien Markdown qui n'est pas une image : [texte](cible).
LIEN_TEXTE = re.compile(r'(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
IMAGE_SVG = re.compile(r'!\[.*\]\(([^)\s]+\.svg)\)')
#: Le paragraphe qui lit un graphe : « **Sur le graphe.** », « **Sur les graphes.** »,
#: ou « **Sur le graphe** (dessin 3). ».
SUR_LE_GRAPHE = re.compile(r'\*\*Sur (le graphe|les graphes)')


def verifier_maths(cours: Cours, rapport: Rapport, racine: Path) -> None:
    nom = cours.nom
    en_tete = cours.en_tete

    # En-tête : classe en première étiquette, niveau cohérent, fiche PPN.
    tags = liste_yaml(en_tete.get('tags', ''))
    classe = tags[0] if tags else ''
    if classe not in NIVEAU_PAR_CLASSE:
        rapport.erreur('maths-classe', nom, 4, f'la première étiquette doit être la classe ({", ".join(NIVEAU_PAR_CLASSE)}), pas « {classe} »')
    elif en_tete.get('niveau', '').split('-')[0] != NIVEAU_PAR_CLASSE[classe]:
        # Un cours à cheval sur deux classes (seconde puis première) peut
        # déclarer une plage « debutant-intermediaire » : elle commence au
        # niveau de la première classe.
        rapport.erreur('maths-niveau', nom, 3, f'classe « {classe} » : le niveau doit être « {NIVEAU_PAR_CLASSE[classe]} », pas « {en_tete.get("niveau")} »')
    fiche = re.search(r'\((F\d{3})\)', en_tete.get('titre', ''))
    if fiche and (len(tags) < 2 or tags[1] != fiche.group(1)):
        rapport.erreur('maths-fiche', nom, 4, f'titre avec la fiche {fiche.group(1)} : la deuxième étiquette doit être {fiche.group(1)}')
    for champ in ('titre', 'resume'):
        valeur = en_tete.get(champ, '')
        if '$' in valeur or re.search(r'\^|\\[a-zA-Z]+', valeur):
            rapport.erreur('maths-entete-katex', nom, 2, f'« {champ} » contient du KaTeX : écrire les exposants en Unicode (x², eⁱᶿ)')

    # Ligne « fil rouge » juste après l'en-tête.
    premier = next(((n, l) for n, l in cours.texte if l.strip()), (cours.fin_en_tete + 1, ''))
    n0, l0 = premier
    if not l0.startswith('> **Fil rouge'):
        rapport.erreur('maths-fil-rouge', nom, n0, 'le cours doit commencer par la ligne « > **Fil rouge N (…)** · … »')
    else:
        # Le premier maillon d'un fil n'a pas de prérequis : il l'écrit
        # « **Point de départ du fil** » à la place de « **Vient de** ».
        attendus = ['**Sert à**']
        if '**Point de départ du fil**' not in l0:
            attendus.insert(0, '**Vient de**')
        for morceau in attendus:
            if morceau not in l0:
                rapport.erreur('maths-fil-rouge', nom, n0, f'la ligne « fil rouge » doit contenir {morceau}')

    # Les neuf sections, dans l'ordre.
    decoupe = sections(cours)
    titres = [t for t, _, _ in decoupe]
    if titres != SECTIONS_MATHS:
        manquantes = [t for t in SECTIONS_MATHS if t not in titres]
        en_trop = [t for t in titres if t not in SECTIONS_MATHS]
        detail = []
        if manquantes:
            detail.append('manquantes : ' + ', '.join(manquantes))
        if en_trop:
            detail.append('en trop : ' + ', '.join(en_trop))
        if not detail:
            detail.append('ordre attendu : ' + ' → '.join(SECTIONS_MATHS))
        rapport.erreur('maths-sections', nom, decoupe[0][1] if decoupe else n0, 'sections « # » ' + ' ; '.join(detail))
    par_titre = {t: (n, lignes) for t, n, lignes in decoupe}
    bornes = {t: (n, (decoupe[i + 1][1] if i + 1 < len(decoupe) else len(cours.lignes) + 1)) for i, (t, n, _) in enumerate(decoupe)}

    def section(titre: str) -> tuple[int, list[tuple[int, str]]] | None:
        return par_titre.get(titre)

    def contient(lignes: list[tuple[int, str]], motif: str) -> bool:
        return any(motif in l for _, l in lignes)

    def images(lignes: list[tuple[int, str]]) -> list[int]:
        return [n for n, l in lignes if IMAGE_SVG.search(l)]

    # Citations : la ligne fil rouge, un « À retenir », trois pièges, rien d'autre.
    toutes = citations(cours.texte)
    a_retenir = [c for c in toutes if c[1].startswith('> **À retenir**')]
    pieges = [c for c in toutes if c[1].startswith('> **Piège')]
    autres = [c for c in toutes if c not in a_retenir and c not in pieges and not c[1].startswith('> **Fil rouge')]
    if len(a_retenir) != 1:
        rapport.erreur('maths-a-retenir', nom, a_retenir[1][0] if len(a_retenir) > 1 else n0, f'il faut une seule citation « > **À retenir** : … », trouvé {len(a_retenir)}')
    elif 'Ce que la notion représente' in bornes:
        debut, fin = bornes['Ce que la notion représente']
        if not debut < a_retenir[0][0] < fin:
            rapport.erreur('maths-a-retenir', nom, a_retenir[0][0], '« À retenir » doit être dans « Ce que la notion représente »')
    for n, ligne in autres:
        rapport.erreur('maths-citation', nom, n, 'citation non prévue : seules la ligne fil rouge, « À retenir » et les trois pièges sont des citations')

    # 1. Ce que la notion représente : sous-parties et schéma Mermaid.
    if s := section('Ce que la notion représente'):
        n, lignes = s
        sous = [l for _, l in lignes if l.startswith('## ')]
        if len(sous) < 2:
            rapport.erreur('maths-representation', nom, n, '« Ce que la notion représente » doit avoir au moins deux sous-parties « ## »')
        if not blocs_entre(cours, *bornes['Ce que la notion représente'], 'mermaid'):
            rapport.erreur('maths-representation', nom, n, '« Ce que la notion représente » doit avoir un schéma Mermaid')

    # 2. Les formules : « Ce que cela représente. », dessin, tableau des symboles.
    if s := section('Les formules'):
        n, lignes = s
        if not contient(lignes, '**Ce que cela représente.**'):
            rapport.erreur('maths-formules', nom, n, '« Les formules » doit expliquer chaque formule par « **Ce que cela représente.** »')
        if not images(lignes):
            rapport.erreur('maths-formules', nom, n, '« Les formules » doit avoir au moins un dessin SVG')
        if not any(l.startswith('| Symbole') for _, l in lignes):
            rapport.alerte('maths-symboles', nom, n, '« Les formules » devrait finir par un tableau « | Symbole | Signification | Exemple GMP | »')

    # 3. Le lien dans le fil rouge : schéma Mermaid.
    if 'Le lien dans le fil rouge' in bornes and not blocs_entre(cours, *bornes['Le lien dans le fil rouge'], 'mermaid'):
        rapport.erreur('maths-lien-fil', nom, bornes['Le lien dans le fil rouge'][0], '« Le lien dans le fil rouge » doit avoir un schéma Mermaid prérequis → notion → extensions')

    # 4. Exemple travaillé : étapes nommées, graphe exact, « Sur le graphe. ».
    if s := section('Exemple travaillé'):
        n, lignes = s
        if not contient(lignes, '**Étape 1'):
            rapport.erreur('maths-exemple', nom, n, 'l\'exemple travaillé doit avancer par étapes nommées en gras (« **Étape 1, …** »)')
        if not images(lignes):
            rapport.erreur('maths-exemple', nom, n, 'l\'exemple travaillé doit avoir un dessin et un graphe exact')
        if not any(SUR_LE_GRAPHE.search(l) for _, l in lignes):
            rapport.erreur('maths-exemple', nom, n, 'l\'exemple travaillé doit avoir un paragraphe « **Sur le graphe.** »')

    # 5. Pièges classiques : trois citations nommées.
    if s := section('Pièges classiques'):
        n, lignes = s
        trouves = [l for _, l in citations(lignes) if l.startswith('> **Piège')]
        noms = [re.match(r'> \*\*(Piège[^*]*)\*\*', l).group(1).strip() if re.match(r'> \*\*(Piège[^*]*)\*\*', l) else l for l in trouves]
        if noms != TITRES_PIEGES:
            rapport.erreur('maths-pieges', nom, n, f'il faut trois pièges « {" », « ".join(TITRES_PIEGES)} », trouvé : {noms}')

    # 6. Exercices corrigés : la phrase, trois exercices, le pivot, graphe et « Sur le graphe. ».
    if s := section('Exercices corrigés'):
        n, lignes = s
        if not contient(lignes, PHRASE_EXERCICES):
            rapport.erreur('maths-exercices', nom, n, f'la section doit commencer par « {PHRASE_EXERCICES} »')
        exos = [(k, l) for k, l in lignes if l.startswith('## ')]
        numeros = []
        for k, l in exos:
            m = re.match(r'^## Exercice (\d+) — \S', l)
            if not m:
                rapport.erreur('maths-exercices', nom, k, f'titre d\'exercice attendu « ## Exercice N — Titre », trouvé « {l.strip()} »')
            else:
                numeros.append(int(m.group(1)))
        if numeros and numeros != list(range(1, len(numeros) + 1)):
            rapport.erreur('maths-exercices', nom, n, f'exercices mal numérotés : {numeros}')
        if len(exos) < 3:
            rapport.erreur('maths-exercices', nom, n, f'il faut trois exercices corrigés, trouvé {len(exos)}')
        if exos and '(exercice pivot' not in exos[-1][1]:
            rapport.erreur('maths-pivot', nom, exos[-1][0], 'le dernier exercice doit être l\'exercice pivot : « ## Exercice 3 — Titre (exercice pivot : discipline) »')
        for i, (k, l) in enumerate(exos):
            fin = exos[i + 1][0] if i + 1 < len(exos) else bornes['Exercices corrigés'][1]
            corps = [(m, t) for m, t in lignes if k < m < fin]
            solution = next((m for m, t in corps if t.strip() == '**Solution**'), None)
            titre = l.strip()
            if solution is None:
                rapport.erreur('maths-solution', nom, k, f'« {titre} » : pas de ligne « **Solution** »')
                continue
            apres = [(m, t) for m, t in corps if m > solution]
            # Le graphe peut aussi être un panneau du dessin de l'énoncé, que
            # « **Sur le graphe** (dessin 3). » relit après la solution.
            lu_plus_haut = images(corps) and any(SUR_LE_GRAPHE.search(t) for _, t in apres)
            if not images(apres) and not lu_plus_haut:
                rapport.erreur('maths-graphe-exact', nom, k, f'« {titre} » : la correction doit finir par un graphe exact (dessin SVG)')
            if not any(SUR_LE_GRAPHE.search(t) for _, t in apres):
                rapport.erreur('maths-graphe-exact', nom, k, f'« {titre} » : la correction doit avoir un paragraphe « **Sur le graphe.** »')
            if '(exercice pivot' in l and not images([(m, t) for m, t in corps if m < solution]):
                rapport.erreur('maths-pivot', nom, k, 'l\'exercice pivot doit avoir un vrai dessin de la pièce ou du montage avant la solution')

    # 7. Ce qu'il faut retenir : formules en gras, une par ligne.
    if s := section("Ce qu'il faut retenir"):
        n, lignes = s
        for k, l in lignes:
            formules = morceaux_math(l)
            if not formules:
                continue
            sous_puce = re.match(r'^\s{2,}[-*]\s', l) is not None
            if sous_puce:
                # Sous-puce : une formule en gras, seule.
                if any(not f.strip().startswith('\\boldsymbol') for f in formules):
                    rapport.erreur('maths-retenir-gras', nom, k, 'dans « Ce qu\'il faut retenir », chaque formule est en gras : $\\boldsymbol{…}$')
                reste = re.sub(r'\$[^$]+\$', '', l).strip()
                if len(formules) > 1 or reste not in ('-', '*'):
                    rapport.alerte('maths-retenir-ligne', nom, k, 'une formule en gras seule sur sa sous-puce : « - $\\boldsymbol{…}$ »')
            else:
                # Puce d'idée : une phrase ; une vraie formule (avec « = »)
                # descend sur sa propre sous-puce, en gras.
                for f in formules:
                    if re.search(r'=|\\approx|\\le|\\ge|<|>', f) and not f.strip().startswith('\\boldsymbol'):
                        rapport.erreur('maths-retenir-ligne', nom, k, f'formule « ${f[:50]}$ » dans la phrase : la mettre en gras sur sa propre sous-puce')
                        break

    # 8. Antisèche.
    if s := section('Récapitulatif / antisèche'):
        n, lignes = s
        if not any(l.strip() == EN_TETE_ANTISECHE for _, l in lignes):
            rapport.erreur('maths-antiseche', nom, n, f'tableau attendu : « {EN_TETE_ANTISECHE} »')

    # 9. Ressources : liens seulement, annuaire en dernière ligne.
    if s := section('Ressources et liens'):
        n, lignes = s
        pleines = [(k, l) for k, l in lignes if l.strip()]
        if not pleines or pleines[-1][1].strip() != '- ' + LIEN_ANNUAIRE:
            rapport.erreur('maths-ressources', nom, pleines[-1][0] if pleines else n, 'la dernière ligne doit être le lien vers l\'annuaire des sites de maths')

    # Vidéos seulement en liens, en fin de cours.
    fin_corps = bornes.get('Ressources et liens', (len(cours.lignes) + 1,))[0]
    for k, l in cours.texte:
        if k < fin_corps and re.search(r'youtube\.com|youtu\.be', l):
            rapport.erreur('maths-video', nom, k, 'les vidéos vont seulement dans « Ressources et liens »')
        if re.search(r'<iframe|<video', l):
            rapport.erreur('maths-video', nom, k, 'pas de vidéo intégrée : seulement un lien dans « Ressources et liens »')

    # Formules : fractions sur leur ligne, formules espacées, virgule décimale.
    texte = cours.texte
    for i, (k, l) in enumerate(texte):
        nue = l.strip()
        if nue.startswith('|') or nue.startswith('#'):
            continue
        # Une question d'énoncé (« 2. $\\frac{x}{4} + 2 = 9$ ») est une
        # équation à résoudre, pas un calcul : elle reste dans la liste.
        if re.fullmatch(r'(\d+\.|[-*])\s*\$[^$]+\$\s*', nue):
            continue
        for formule in morceaux_math(l) if '$$' not in l else []:
            if est_calcul_a_fraction(formule):
                rapport.erreur('maths-fraction', nom, k, f'calcul avec une fraction au milieu d\'une phrase (« ${formule[:60]}$ ») : le mettre dans un bloc $$…$$ sur sa propre ligne')
                break
        if nue.startswith('$$'):
            # Un bloc $$ commence ici : la ligne d'avant et celle qui suit la fin doivent être vides.
            avant = texte[i - 1][1].strip() if i > 0 else ''
            if avant and not re.match(r'^(\d+\.|[-*])$', avant):
                rapport.erreur('maths-espace', nom, k, 'un bloc $$ doit être précédé d\'une ligne vide')
            j = i
            if not (nue.endswith('$$') and len(nue) > 2):
                j = i + 1
                while j < len(texte) and not texte[j][1].strip().endswith('$$'):
                    j += 1
            if j + 1 < len(texte) and texte[j + 1][1].strip():
                rapport.erreur('maths-espace', nom, texte[j + 1][0], 'un bloc $$ doit être suivi d\'une ligne vide')
    for k, l in texte:
        for formule in morceaux_math(l):
            sans_texte = re.sub(r'\\(text|mathrm|operatorname)\{[^}]*\}', '', formule)
            if re.search(r'(?<![\w.{])\d+\.\d', sans_texte):
                rapport.erreur('maths-virgule', nom, k, 'virgule décimale en KaTeX : écrire 0{,}75, pas 0.75')
                break

    # Schémas Mermaid : de haut en bas, lignes courtes, pas de KaTeX.
    for bloc in (b for b in cours.blocs if b.langue == 'mermaid'):
        verifier_mermaid(bloc, nom, rapport)

    # Dessins référencés : existent et respectent les règles.
    for k, l in cours.texte:
        for cible in IMAGE_SVG.findall(l):
            chemin = (cours.chemin.parent / cible).resolve()
            if not chemin.is_file():
                rapport.erreur('svg-absent', nom, k, f'dessin introuvable : {cible}')


def verifier_mermaid(bloc: Bloc, nom: str, rapport: Rapport) -> None:
    premiere = next((l.strip() for l in bloc.lignes if l.strip()), '')
    m = re.match(r'^(flowchart|graph)\s+(\w+)', premiere)
    if m and m.group(2) not in ('TB', 'TD'):
        rapport.erreur('mermaid-sens', nom, bloc.debut + 1, f'schéma « {m.group(1)} {m.group(2)} » : il se lit de haut en bas, « flowchart TB »')
    for i, ligne in enumerate(bloc.lignes, start=bloc.debut + 1):
        if '$' in ligne:
            rapport.erreur('mermaid-katex', nom, i, 'pas de KaTeX dans un schéma Mermaid : caractères Unicode (θ, ², √)')
        for etiquette in re.findall(r'\["([^"]*)"\]|\("([^"]*)"\)|\{"([^"]*)"\}', ligne):
            texte = next(e for e in etiquette if e) if any(etiquette) else ''
            for morceau in re.split(r'<br\s*/?>', texte):
                mots = [w for w in re.split(r'\s+', morceau.strip()) if re.search(r'[^\W\d_]{2,}', w)]
                if len(mots) > MOTS_PAR_LIGNE_MERMAID:
                    rapport.alerte('mermaid-ligne-longue', nom, i, f'ligne d\'étiquette de {len(mots)} mots (« {morceau.strip()} ») : 2 à 4 mots, puis <br/>')


# --- Dessins SVG -------------------------------------------------------------


def couleur_hex(valeur: str) -> str | None:
    valeur = valeur.strip().lower()
    if valeur in ('#fff', 'white'):
        return '#ffffff'
    if valeur in ('black',):
        return '#000000'
    if re.fullmatch(r'#[0-9a-f]{3}', valeur):
        return '#' + ''.join(c * 2 for c in valeur[1:])
    if re.fullmatch(r'#[0-9a-f]{6}', valeur):
        return valeur
    return None


def luminance(hexa: str) -> float:
    def canal(c: float) -> float:
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hexa[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def style_de(element: ET.Element, nom: str) -> str | None:
    if element.get(nom) is not None:
        return element.get(nom)
    m = re.search(rf'(?:^|;)\s*{nom}\s*:\s*([^;]+)', element.get('style', ''))
    return m.group(1).strip() if m else None


def verifier_svg(chemin: Path, nom: str, rapport: Rapport) -> None:
    rapport.dessins += 1
    source = chemin.read_text(encoding='utf-8')
    try:
        racine = ET.fromstring(source)
    except ET.ParseError as e:
        rapport.erreur('svg-invalide', nom, getattr(e, 'position', (1, 0))[0], f'fichier SVG mal formé ({e}) : un « < » dans un texte s\'écrit &lt;')
        return
    ns = '{http://www.w3.org/2000/svg}'

    def balise(e: ET.Element) -> str:
        return e.tag.replace(ns, '')

    if not any(balise(e) == 'title' for e in racine):
        rapport.erreur('svg-titre', nom, 1, 'le dessin doit avoir un <title> qui le décrit')
    if re.search(r'(xlink:)?href="https?://', source) or '@import' in source:
        rapport.erreur('svg-externe', nom, 1, 'le dessin doit être autonome (aucun lien externe)')
    premier_rect = next((e for e in racine.iter() if balise(e) == 'rect'), None)
    fond = couleur_hex(style_de(premier_rect, 'fill') or '') if premier_rect is not None else None
    if fond != '#ffffff':
        rapport.erreur('svg-fond', nom, 1, 'le dessin doit commencer par un fond blanc (rectangle fill="#fff")')

    # Taille et couleur du texte, en tenant compte de l'héritage des groupes.
    plus_clair = luminance(TEXTE_LE_PLUS_CLAIR)
    signales: set[str] = set()

    def parcourir(e: ET.Element, taille: str | None, couleur: str | None) -> None:
        taille = style_de(e, 'font-size') or taille
        couleur = style_de(e, 'fill') or couleur
        if balise(e) in ('text', 'tspan') and (e.text or '').strip():
            # Indice ou exposant (tspan décalé) : plus petit, 9 px au moins.
            mini = TAILLE_INDICE_MINI if e.get('baseline-shift') else TAILLE_TEXTE_MINI
            if taille:
                valeur = re.match(r'[\d.]+', taille)
                if valeur and float(valeur.group()) < mini and 'taille' not in signales:
                    signales.add('taille')
                    rapport.erreur('svg-texte-petit', nom, 1, f'texte de {taille} : {mini:g} px minimum (« {e.text.strip()[:30]} »)')
            hexa = couleur_hex(couleur or '#000')
            # Le blanc est permis : texte posé sur une forme colorée.
            if hexa and hexa != '#ffffff' and hexa not in PALETTE_DESSINS and luminance(hexa) > plus_clair + 1e-9 and hexa not in signales:
                signales.add(hexa)
                rapport.erreur('svg-texte-clair', nom, 1, f'texte en {hexa}, trop clair : {TEXTE_LE_PLUS_CLAIR} au plus clair, ou une couleur de la palette (« {e.text.strip()[:30]} »)')
        for enfant in e:
            parcourir(enfant, taille, couleur)

    parcourir(racine, None, None)


# --- Programme ----------------------------------------------------------------


def est_chapitre_maths(chemin: Path, racine: Path) -> bool:
    parties = chemin.relative_to(racine).parts
    return len(parties) == 3 and parties[0] == 'mathematiques' and parties[1].startswith('fil-')


def verifier(racine: Path) -> Rapport:
    rapport = Rapport()
    dessins: set[Path] = set()
    for chemin in sorted(racine.rglob('*.md')):
        relatif = chemin.relative_to(racine)
        if relatif.parts[0].startswith('.') or chemin.name in ('index.md', 'README.md') or relatif.parts[0] in ('tools', 'tests'):
            continue
        cours = lire_cours(chemin, racine)
        if cours is None:
            rapport.erreur('en-tete-absent', str(relatif), 1, 'le cours doit commencer par un en-tête « --- … --- »')
            continue
        rapport.cours += 1
        verifier_commun(cours, rapport)
        if relatif.parts[0] == 'mathematiques':
            for bloc in (b for b in cours.blocs if b.langue == 'mermaid'):
                if not est_chapitre_maths(chemin, racine):
                    verifier_mermaid(bloc, cours.nom, rapport)
        if est_chapitre_maths(chemin, racine):
            verifier_maths(cours, rapport, racine)
        # Les dessins de tous les cours suivent les mêmes règles.
        for _n, ligne in cours.texte:
            for cible in IMAGE_SVG.findall(ligne):
                dessin = (chemin.parent / cible).resolve()
                if dessin.is_file():
                    dessins.add(dessin)
    for dessin in sorted(dessins):
        verifier_svg(dessin, str(dessin.relative_to(racine.resolve())), rapport)
    return rapport


def afficher(rapport: Rapport) -> str:
    lignes = []
    for p in sorted(rapport.problemes, key=lambda p: (p.fichier, p.ligne, p.code)):
        marque = 'ERREUR' if p.gravite == 'erreur' else 'avert.'
        lignes.append(f'{p.fichier}:{p.ligne}: {marque} [{p.code}] {p.message}')
    nb_err = len(rapport.erreurs)
    nb_av = len(rapport.problemes) - nb_err
    lignes.append(f'{rapport.cours} cours et {rapport.dessins} dessins vérifiés : {nb_err} erreur(s), {nb_av} avertissement(s).')
    return '\n'.join(lignes)


def main(arguments: list[str]) -> int:
    json_sortie = None
    if '--json' in arguments:
        i = arguments.index('--json')
        json_sortie = arguments[i + 1]
        arguments = arguments[:i] + arguments[i + 2:]
    racine = Path(arguments[0] if arguments else '.').resolve()
    rapport = verifier(racine)
    print(afficher(rapport))
    if json_sortie:
        Path(json_sortie).write_text(json.dumps([asdict(p) for p in rapport.problemes], ensure_ascii=False, indent=2), encoding='utf-8')
    resume = os.environ.get('GITHUB_STEP_SUMMARY')
    if resume:
        with open(resume, 'a', encoding='utf-8') as f:
            f.write('## Mise en forme des cours\n\n```\n' + afficher(rapport) + '\n```\n')
    return 1 if rapport.erreurs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
