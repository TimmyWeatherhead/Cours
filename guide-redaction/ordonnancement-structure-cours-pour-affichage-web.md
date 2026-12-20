# Ordonnancement et structure d'un cours pour l'affichage web

Ce document dit **dans quel ordre viennent les parties d'un fichier `.md` de cours, comment chacune s'écrit, et comment le site l'affiche**. Il sert de référence à qui écrit ou reprend un cours (Timmy, les agents, le prompt de rédaction) et à qui touche au rendu du site.

Il complète le [guide de rédaction](README.md), qui dit **comment écrire** (ton, vocabulaire, programmes officiels, sources), et le [modèle de chapitre](../mathematiques/parcours/modele-chapitre.md), qui donne un cours vide à remplir. Les règles exactes sont dans [`tools/format-rules.json`](../tools/format-rules.json) ; ce document les explique et les range dans l'ordre de lecture.

**Il est tenu à jour par deux contrôles automatiques** (§ 10) : celui du dépôt Cours échoue si le document ne cite plus un élément des règles ou un code du vérificateur ; celui du dépôt site-cours échoue s'il ne cite plus un élément que le rendu du site connaît.

## 1. Où se trouve un cours

| Fichier | Rôle | Ce que le site en fait |
|---|---|---|
| `index.md` (racine) | en-tête seul : `nom`, `description`, `niveaux` (échelle Débutant → Expert), `classes` (échelle 3ème → BAC+5), `auteur`, `licence` | nom du site, échelles de niveau et de classe, auteur au centre de l'en-tête, licence dans le pied de page et à l'impression |
| `<matière>/index.md` | en-tête : `nom`, `ordre`, `description` | une matière du menu et de la page « Tous les cours » (adresse `/matiere/<matière>`) |
| `<matière>/<chapitre>/index.md` | en-tête : `nom`, `ordre`, `description` | un chapitre de la matière, replié dans le menu |
| `<matière>/<chapitre>/<cours>.md` | **un cours** : en-tête puis texte | une page de cours (adresse `/cours/<matière>/<chapitre>/<cours>`) |
| `<chapitre>/img/*.svg` | les dessins du cours | copiés avec le site, affichés en image (§ 7.9) |
| `glossaire.md` | les mots expliqués selon la classe | mots colorés dans tous les cours (§ 8) |
| `metiers.md` | les profils métier et leurs cours, dont les cours `à venir` | page « ~/Métiers », avec les cours qui déclarent un métier dans leur en-tête (`metiers`) ; la liste [cours-a-venir.md](cours-a-venir.md) |

Les fichiers `index.md`, `README.md`, `glossaire.md`, `metiers.md`, `prompts.md` ne sont pas des cours (`skipped_files`), ni les dossiers `tools`, `tests`, `guide-redaction`, `a-valider` (`skipped_folders`). Un cours de mathématiques, de physique ou de résistance des matériaux vit dans un chapitre dont le dossier commence par `fil-` (un fil rouge).

## 2. L'ordre complet d'un cours

Un cours se lit de haut en bas dans cet ordre. Les parties 0 à 2 sont avant le premier titre ; les parties 3 à 11 sont les sections `#`, toujours dans cet ordre (code `maths-sections` pour les matières de `maths.subject_folders` : `mathematiques`, `physique`, `resistance-des-materiaux`).

| N° | Partie | Obligatoire | Affichage sur le site |
|---|---|---|---|
| 0 | En-tête `--- … ---` (§ 3) | oui | titre `h1`, résumé, niveau, classe, étiquettes, temps de lecture, date de mise à jour |
| 1 | Ligne du fil rouge `> **Fil rouge …**` (§ 4.1) | oui (matières à fils) | encadré en tête de page, liens « Vient de » et « Sert à » cliquables |
| 2 | Ligne du programme `> **Programme officiel** · …` (§ 4.2) | oui (cours réécrits) | même encadré, icône-lien vers chaque texte officiel |
| 2 bis | Accueil du lecteur : objectifs, puis « Par où passer » (§ 4.3) | oui (cours repris) | deux listes avant la section 1 |
| 3 | Ce que la notion représente (§ 5.1) | oui | section 1 du sommaire |
| 4 | Les formules (§ 5.2) | oui | section 2 |
| 5 | Le lien dans le fil rouge (§ 5.3) | oui | section 3, schéma Mermaid |
| 5 bis | Bonnes pratiques (§ 5.10) | **facultatif** | une section de plus dans le sommaire |
| 6 | Exemple travaillé (§ 5.4) | oui | section 4 |
| 7 | Pièges classiques (§ 5.5) | oui | section 5 |
| 8 | Exercices corrigés (§ 5.6) | oui | section 6, 7 exercices de difficulté 1 à 5, solutions repliées |
| 9 | Ce qu'il faut retenir (§ 5.7) | oui | section 7 : cinq questions, réponses repliées, puis l'essentiel |
| 10 | Récapitulatif / antisèche (§ 5.8) | oui | section 8, tableau |
| 10 bis | Questions fréquentes (FAQ) (§ 5.10) | **facultatif** | questions en gras, réponses dessous |
| 10 ter | Glossaire (§ 5.10) | **facultatif** | tableau des mots du cours |
| 10 quater | Pour aller plus loin (§ 5.10) | **facultatif** | liste de pistes et de liens |
| 10 quinquies | Veille et lectures recommandées (§ 5.10) | **facultatif** | liste de sources à suivre |
| 10 sexies | Projet guidé : … (§ 5.10) | **facultatif** | un projet pas à pas |
| 11 | Ressources et liens (§ 5.9) | oui | section 9, dernière |

**Autres matières** (informatique, management de projet, conception industrielle) : même ordre, avec deux titres adaptés à une méthode plutôt qu'à une notion : « Ce que la méthode représente » à la place de la partie 3, et « Les règles et les outils » (ou « Les règles et les indicateurs » en management) à la place de la partie 4. Le vérificateur ne contrôle l'ordre strict que dans les matières à fils rouges.

**Parties facultatives** (lignes « bis » à « sexies ») : on les ajoute **seulement si le cours en a besoin**, à la place indiquée, dans l'ordre du tableau ; un cours sans elles reste complet. Le vérificateur accepte une partie facultative à sa place et signale `maths-sections` si elle est ailleurs. La liste est dans `maths.optional_sections` de `tools/format-rules.json`.

### Le squelette d'un cours

~~~markdown
---
titre: Intégrales : de la vitesse à la distance
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, intégrale, primitive, aire]
ordre: 7
resume: L'intégrale additionne une grandeur qui varie : c'est l'aire sous la courbe.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [dérivation](derivation-vitesse.md) · **Sert à** : [calcul intégral (F211)](calcul-integral.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · calcul intégral

**À la fin de ce cours, vous saurez :**

- calculer une intégrale avec une primitive (exercices 1 et 2) ;
- choisir une unité d'aire (exercice 3) ;
- calculer l'énergie d'un cycle (exercices 4 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez « Ce que la notion représente » et les blocs faciles.
- **Vous apprenez.** Continuez avec les formules, l'exemple travaillé, puis les exercices.
- **Vous révisez.** Répondez d'abord aux cinq questions, puis relisez les parties citées.

# Ce que la notion représente

## Additionner ce qui varie

<!-- zone-niveau additionner-ce-qui-varie : Seconde → Terminale -->
::: niveau Seconde
Le texte pour un lecteur de seconde.
:::

::: niveau Terminale
Le même passage pour un lecteur de terminale.
:::

::: facile
Des phrases courtes. Une idée par phrase.
:::

## Plus les tranches sont fines, plus c'est exact

![Description complète du dessin, avec ses valeurs](img/integ-rectangles.svg)

> **À retenir** : l'intégrale additionne une grandeur qui varie.

# Les formules

## Le théorème fondamental

$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$$

**Ce que cela représente.**

- **Données.** Une fonction $f$ continue sur $[a\,;\,b]$, une primitive $F$.
- **Résultat.** $\int_a^b f = F(b) - F(a)$.
- **Interprétation.** L'aire se lit sur la primitive.

::: demonstration Le théorème fondamental
**Données.** … **On cherche.** …

**Raisonnement.** Démonstration directe.

**Étape 1, la dérivée de l'aire.** …

:::: calcul De F(b) − F(a) à l'intégrale
- [2] Étape clé.
- [4] Chaque règle citée.
- [1] Résultat.
::::

**Conclusion.** …

**Source.** [J.-C. Breton, Intégrale de Riemann, université de Rennes 1](https://…)
:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $F$ | une primitive de $f$ | énergie |

## Approfondissement : l'intégrale comme limite d'une somme

Une partie d'une classe plus avancée, repliée pour les lecteurs plus jeunes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
  A[Dérivation] --> B[Intégrales] --> C[Calcul intégral]
```

# Bonnes pratiques

- Facultatif : découper en tranches assez fines avant d'additionner.

## Étude de cas approfondie : l'énergie d'une presse sur une journée

Un cas réel suivi de bout en bout (facultatif).

# Exemple travaillé

**Étape 1, poser le problème.** …

```python run
print(round(200.0, 2))
```

## Mise en œuvre concrète : la méthode des trapèzes en Python

Facultatif : la méthode appliquée pas à pas.

## Comparatif : rectangles contre trapèzes

Facultatif : un tableau qui compare deux façons de faire.

# Pièges classiques

> **Piège classique** : …

> **Piège n°2** : …

> **Piège n°3** : …

> **Piège n°4** : …

> **Piège n°5** : …

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Primitives et aires

**Difficulté : 1/5**

Énoncé.

**Solution**

La solution, puis sa démonstration et sa vérification.

::: demonstration
… **Raisonnement.** … **Conclusion.** …
:::

```python run
print(…)
```

## Exercice 7 — Énergie d'un cycle de presse (exercice pivot : bilan énergétique)

**Difficulté : 5/5**

Énoncé, avec le dessin du montage.

**Rappel.** La notion empruntée, avec le lien vers [son cours](../fil-3-trigonometrie/trigonometrie-triangle.md).

**Solution**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

1. Une question qui se répond par un nombre, un mot ou une phrase.
2. …

**Solution**

1. **La réponse.** Une phrase qui explique. À revoir : la partie du cours.
2. …

## L'essentiel

- L'intégrale se calcule avec une primitive :
  - $\boldsymbol{\int_a^b f = F(b) - F(a)}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une intégrale | primitive, puis $F(b) - F(a)$ | Exemple travaillé |

# Questions fréquentes (FAQ)

Facultative, comme les quatre sections suivantes.

**Une intégrale peut-elle être négative ?**

Oui : quand la courbe passe sous l'axe, l'aire compte en négatif.

# Glossaire

| Terme | Définition |
|---|---|
| Primitive | une fonction $F$ dont la dérivée est $f$ |

# Pour aller plus loin

- [Intégrales doubles (F211)](calcul-integral.md) : le volume sous une surface.

# Veille et lectures recommandées

- [Images des mathématiques (CNRS)](https://images.math.cnrs.fr/) : articles de vulgarisation.

# Projet guidé : mesurer l'énergie consommée par un vérin

**Étape 1.** … **Étape 2.** … le projet complet, pas à pas.

# Ressources et liens

## Sources du cours

- [Auteur, *Titre*, établissement](https://…) : « titre de la preuve »

## Vidéos et liens

- [Vidéo — Auteur : sujet](https://youtu.be/…)
- [YouTube — intégrale, terminale](https://www.youtube.com/results?search_query=…)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
~~~

## 3. L'en-tête (front matter)

Entre deux lignes `---`, en tête du fichier (code `en-tete-absent` s'il manque). Une clé par ligne, `clé: valeur` ; une liste s'écrit `[a, b, c]`.

| Champ | Obligatoire | Contenu | Affichage sur le site |
|---|---|---|---|
| `titre` | oui | le titre du cours, **sans niveau** (le site l'affiche déjà, code `titre-niveau`) ; pas de KaTeX : exposants Unicode (x², eⁱᶿ), code `maths-entete-katex` | le seul `h1` de la page, l'onglet du navigateur, la carte de l'accueil, les résultats de recherche |
| `niveau` | oui | `debutant`, `intermediaire`, `avance` ou `expert` (en maths, imposé par la classe, code `maths-niveau`) | pastille de niveau ; tri des cours d'un chapitre |
| `classe` | oui pour les cours réécrits | une classe de l'échelle `classes` de `index.md` (3ème … BAC+5), code `maths-classe-lecture` | classe affichée, choix par défaut de « Lire au niveau », plage des variantes `::: niveau` |
| `filiere` | oui dans `tracks.required_folders` (code `filiere-absente`) | liste des filières : collège, lycée, BUT, prépa, licence, master, ingénieur | pages de progression par filière |
| `metiers` | conseillé (avertissement `metier-absent` si aucun métier ne mène au cours) | liste de secteurs, fonctions ou postes de `metiers.md`, avec leur nom exact (code `metier-inconnu`) : seulement ceux où le cours sert au travail ; hors de l'empreinte des agents | le cours entre seul dans la feuille de route de ces métiers |
| `tags` | oui | étiquettes ; en maths, la **première** est la classe (code `maths-classe`) et, si le titre cite une fiche du PPN (F111…), la **deuxième** est cette fiche (code `maths-fiche`) | étiquettes cliquables (`#étiquette`) qui filtrent la recherche |
| `ordre` | oui | un nombre : la place du cours dans son chapitre | ordre du menu et de la page du chapitre |
| `resume` | oui | deux phrases qui disent ce que le cours apporte | sous le titre, sur la carte du cours, dans les métadonnées de partage |
| `serie` | non | le nom d'une série de cours d'un même chapitre | cours regroupés et ordonnés dans leur série |
| `id` | oui, sauf pages de `parcours` et de `tips` | la référence stable du cours dans le catalogue de Timmy (`Timmy-MAT-LIN-PFON-001`) : unique, jamais modifiée ni recopiée d'un autre cours ; un nouveau cours reçoit la sienne du catalogue ; hors de l'empreinte des agents ; codes `id-absent`, `id-format`, `id-doublon` | aucun ; l'adresse du cours vient du nom du fichier |
| `matiere`, `chapitre` | non | rangement forcé quand le dossier ne suffit pas | matière et chapitre affichés à la place de ceux du dossier |
| `brouillon` | non | `oui` ou `non` | un brouillon n'est **pas publié** (absent du catalogue) |

Le texte ne recommence pas par `# Titre` : le site affiche déjà le titre (code `titre-repete`). Un champ obligatoire absent ou vide donne `en-tete-champ`.

**Types de documents.** Le dossier d'une page dit son type (demande de Timmy, 2026-12-20) : une page de `parcours/` est un parcours, une page de `tips/` est une fiche, `metiers.md` (à la racine) est le document des métiers, toute autre page est un cours. Les règles d'un cours (programme officiel, démonstrations, passes des agents) ne s'appliquent qu'aux cours, même quand une matière entière est inscrite (`tools/document_kinds/`).

**Taille d'un cours.** Le fichier `.md` d'un cours pèse **100 Ko au plus** (1 Ko = 1 024 octets, comme l'Explorateur de Windows ; demande de Timmy, 2026-12-17). Plus long : code `taille-grande`, à découper en deux cours ou à alléger. C'est une erreur dans les dossiers de `course_size.folders`, un avertissement ailleurs. Il n'y a plus de minimum depuis le 19 décembre 2026 : un cours s'arrête quand la notion est expliquée, sans remplissage.

## 4. Le chapeau : les lignes avant le premier titre

Ce sont les deux seules citations `>` permises hors « À retenir » et pièges (code `maths-citation`).

### 4.1 La ligne du fil rouge

`> **Fil rouge N (nom du fil)** · **Vient de** : [cours](…) · **Sert à** : [cours](…)`, première ligne du texte (code `maths-fil-rouge`). Le premier cours d'un fil écrit **Point de départ du fil** à la place de « Vient de ». Hors maths, la ligne peut nommer un référentiel (« **Référentiel : …** »).

Sur le site : un encadré en tête de page ; « Vient de » donne aussi au niveau de lecture les cours prérequis.

### 4.2 La ligne du programme officiel

`> **Programme officiel** · <programme> · <partie du programme>`, juste sous la ligne du fil rouge (dans la même citation ou dans une citation suivante). Le programme est cité **exactement** comme dans le registre `tools/official-sources.json` et doit s'appliquer aujourd'hui (codes `programme`, `source-officielle`).

Sur le site : chaque texte reconnu dans le registre reçoit une **icône-lien** (maillon violet) qui ouvre le texte officiel dans un nouvel onglet, écrite au build.

### 4.3 L'accueil du lecteur

Demande de Timmy, 19 décembre 2026. Entre les lignes du haut et le premier titre `#` :

- **`**À la fin de ce cours, vous saurez :**`**, puis 3 à 5 objectifs. Chacun commence par un verbe qui se vérifie (calculer, comparer, repérer) et cite les exercices qui l'entraînent (code `reprise-objectifs`).
- **`**Par où passer :**`**, puis trois puces, dans cet ordre : `**Vous découvrez.**`, `**Vous apprenez.**`, `**Vous révisez.**`, avec des liens vers les parties du cours (code `reprise-parcours`).

Ce contrôle et celui des cinq questions (§ 5.7) s'appliquent aux cours de `course_welcome.folders` de `tools/format-rules.json` : un cours y entre quand il est repris.

## 5. Les sections, dans l'ordre

Chaque section commence par un titre `#`. Le site les numérote (1, 2, 3…) et les met dans le sommaire.

### 5.1 Ce que la notion représente

- Au moins **deux sous-parties `##`**, chacune une idée, avec un titre en phrase (code `maths-representation`).
- Une situation concrète d'abord, puis la définition, puis la formule ; les zones adaptées au niveau (`::: niveau`, § 7.2) et le texte facile à lire (`::: facile`, § 7.3) vont ici.
- Un dessin ou un schéma Mermaid par idée quand il aide.
- **Une seule** citation `> **À retenir** : …`, à la fin de la section (code `maths-a-retenir`).

### 5.2 Les formules

- Une sous-partie `##` par formule : la formule dans un bloc `$$…$$` seul sur sa ligne, puis le marqueur **Ce que cela représente.** suivi de sa liste de puces (§ 7.6, code `maths-formules`).
- Chaque formule théorique a sa **démonstration repliée** `::: demonstration <titre>`, finie par une ligne **Source.** officielle ou universitaire (codes `preuve-formule`, `source-demonstration`, § 7.4).
- La section finit par le tableau `| Symbole | Signification | Exemple GMP |` (code `maths-symboles`, avertissement).
- Une notion d'une classe plus avancée va dans une sous-partie `## Approfondissement : <titre>` (§ 7.1).

### 5.3 Le lien dans le fil rouge

Un schéma Mermaid « prérequis → notion → extensions », de haut en bas (code `maths-lien-fil`, § 7.8), puis quelques phrases qui disent d'où vient la notion et où elle sert. Les cases peuvent mener aux autres cours (`click`).

### 5.4 Exemple travaillé

Une situation d'atelier résolue **par étapes nommées en gras** : `**Étape 1, …**`, `**Étape 2, …**` (code `maths-exemple`), puis une vérification `python run` (§ 7.10).

### 5.5 Pièges classiques

**Au moins trois pièges, cinq visés** (demande de Timmy, 19 décembre 2026) : des citations, dans cet ordre : `> **Piège classique** : …`, `> **Piège n°2** : …`, `> **Piège n°3** : …`, puis `> **Piège n°4** : …`, `> **Piège n°5** : …`, et ainsi de suite, sans trou (code `maths-pieges`). Les pièges 4 et 5 ne s'écrivent que s'ils apportent vraiment quelque chose. Une matière qui en demande plus de cinq peut en avoir plus. Sur le site : un encadré par piège.

Ce contrôle s'applique à tous les cours de maths, de physique et de résistance des matériaux. En conception industrielle, en informatique et en management de projet, il ne s'applique qu'aux cours de `course_traps.folders` de `tools/format-rules.json` : un cours ou un chapitre y entre quand il est repris.

### 5.6 Exercices corrigés

1. La section commence par la phrase « Mettez en pratique. Essayez chaque exercice avant de regarder la solution. » (code `maths-exercices`).
2. Une sous-partie par exercice : `## Exercice N — Titre`, numérotés à partir de 1.
3. **Sept exercices, de difficulté 1 à 5** (demande de Timmy, 14 décembre 2026), mesurée par rapport à la **classe du cours** (champ `classe` : 3ème, Seconde… BAC+5) :

   | Difficulté | Ce que l'exercice demande |
   |---|---|
   | 1 | une application directe du cours, facile pour la classe : une formule, une étape |
   | 2 | une application en deux ou trois étapes, données toutes prêtes |
   | 3 | un problème d'atelier : il faut choisir la méthode et organiser le calcul |
   | 4 | un problème difficile pour la classe : plusieurs méthodes du cours enchaînées, une vérification critique du résultat |
   | 5 | un problème très difficile pour la classe, qui **mêle une à deux notions d'autres cours** : chaque notion empruntée a son **rappel** et un **lien vers son cours** |

   - La difficulté s'écrit seule sur la première ligne sous le titre : `**Difficulté : 3/5**` (code `exercice-difficulte`).
   - Exactement 7 exercices (code `exercice-nombre`), rangés du plus facile au plus difficile, sans baisse, chaque niveau de 1 à 5 au moins une fois (code `exercice-progression`). Répartition conseillée : 1, 2, 3, 3, 4, 4, 5.
   - Un exercice de difficulté 5 a, avant sa solution, un paragraphe `**Rappel.**` qui redit la notion empruntée et donne un lien relatif vers le cours qui la traite, par exemple `**Rappel.** Le cosinus d'un angle aigu ([trigonométrie dans le triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md)) vaut…` (code `exercice-rappel`).
   - Ces contrôles s'appliquent aux cours de `exercise_levels.folders` de `tools/format-rules.json` : un cours ou un chapitre y entre quand ses exercices sont repris au nouveau format (les cours existants en ont trois).
4. Le **dernier** exercice est l'exercice pivot : `## Exercice 7 — Titre (exercice pivot : discipline)`, avec un vrai dessin de la pièce ou du montage **avant** la solution (code `maths-pivot`) ; c'est en général l'exercice de difficulté 5.
5. Dans chaque exercice, dans cet ordre : la ligne de difficulté ; l'énoncé (et son dessin) ; le rappel pour une difficulté 5 ; une ligne **Solution** seule en gras (code `maths-solution` ; hors des matières à fils, le site accepte aussi **Solution.**) ; la solution, avec son explication « **Ce que cela représente.** » ; un **graphe exact** en SVG de ce qui est étudié, lu par un paragraphe « **Sur le graphe.** » (code `maths-graphe-exact` ; le graphe peut être un panneau du dessin de l'énoncé, relu après la solution) ; puis, seulement s'ils aident à comprendre, la démonstration `::: demonstration` et le programme ` ```python run ` (guide de rédaction § 4).

Exemple d'un exercice de difficulté 5 dans un cours de Terminale sur les intégrales :

~~~markdown
## Exercice 7 — Énergie d'un vérin incliné (exercice pivot : bilan énergétique)

**Difficulté : 5/5**

Un vérin pousse une charge sur un plan incliné à 30° ; sa force varie avec la course…

**Rappel.** Dans un triangle rectangle, le côté opposé à l'angle vaut l'hypoténuse multipliée par le sinus de cet angle ([trigonométrie dans le triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md)).

**Solution**
~~~

Sur le site : la ligne de difficulté s'affiche telle quelle en gras sous le titre. Tout ce qui suit **Solution** jusqu'au titre suivant est **replié** comme du code dans un éditeur (« ▸ solution · 14 lignes repliées ») ; un choix « solutions : masquées / visibles » sous le titre de la section les ouvre ou les ferme toutes ; l'impression montre tout.

### 5.7 Ce qu'il faut retenir

Deux parties. D'abord `## Cinq questions pour vérifier` : cinq questions numérotées, une ligne **Solution** seule en gras, puis cinq réponses numérotées. Chaque réponse dit quoi relire (« À revoir : … », code `reprise-questions`). Ensuite `## L'essentiel`.

« L'essentiel » est une liste : une idée par puce ; chaque formule **en gras** (`$\boldsymbol{…}$`, code `maths-retenir-gras`), **seule sur sa sous-puce** (code `maths-retenir-ligne`) ; la dernière puce donne une image mentale.

### 5.8 Récapitulatif / antisèche

Un tableau dont l'en-tête est exactement `| Ce que je veux faire | Outil / formule | Section |` (code `maths-antiseche`). Sur le site : un tableau qui défile dans son cadre sur smartphone.

### 5.9 Ressources et liens

- Deux parties : `## Sources du cours`, puis `## Vidéos et liens`. La première reprend les sources citées sous les preuves (§ 5.11) ; un cours sans source citée garde une seule liste.
- Au moins une **vidéo choisie** : `- [Vidéo — Auteur : sujet](https://youtu.be/…)` (YouTube ou Exo7 sur Lille.Pod, code `maths-video-choisie`, avertissement), en plus des recherches `- [YouTube — sujet](https://www.youtube.com/results?search_query=…)`.
- Les vidéos ne vont **que** dans cette section, en liens, jamais intégrées (`<iframe>`, `<video>` : code `maths-video`).
- La **dernière ligne** est le lien vers l'annuaire de la matière, par exemple `- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)` (code `maths-ressources`).

### 5.10 Les parties facultatives

À ajouter **seulement si le cours en a besoin** (un cours de méthode, de technique ou de métier en a souvent besoin, un cours de notion rarement). Chacune garde sa place du § 2.

| Partie | Place | Contenu |
|---|---|---|
| `# Bonnes pratiques` | après « Le lien dans le fil rouge » | les règles de métier à suivre, en liste ; peut contenir une sous-partie `## Étude de cas approfondie : <sujet>` (un cas réel suivi de bout en bout) |
| `## Mise en œuvre concrète : <sujet>` | dans « Exemple travaillé » | la méthode appliquée pas à pas, avec code ou commandes |
| `## Comparatif : <sujet>` | dans « Exemple travaillé » | un tableau qui compare deux ou trois solutions, critère par critère |
| `# Questions fréquentes (FAQ)` | après « Récapitulatif / antisèche » | des questions d'élève **en gras**, chacune suivie de sa réponse courte |
| `# Glossaire` | après la FAQ | un tableau `\| Terme \| Définition \|` des mots propres au cours ; les mots communs à plusieurs cours vont plutôt dans `glossaire.md` (§ 8) |
| `# Pour aller plus loin` | après le glossaire | les notions suivantes, avec un lien vers leur cours ou une source de qualité |
| `# Veille et lectures recommandées` | après « Pour aller plus loin » | les sources à suivre dans le temps (organismes officiels, revues, normes) |
| `# Projet guidé : <sujet>` | juste avant « Ressources et liens » | un projet complet, par étapes nommées en gras |

« Ressources et liens » reste **toujours la dernière** section (code `maths-ressources`). Les sous-parties `##` gardent les règles du § 7.1 (titres numérotés par le site, pas de saut de niveau).

### 5.11 Les règles de la reprise des cours

Demande de Timmy, 18 décembre 2026 : les règles des prompts de cours qui n'avaient pas de contrôle en ont un. Elles **ne bloquent que les cours inscrits** dans `course_revision.folders` de `tools/format-rules.json`. Avant cela, `python3 tools/review_courses.py <dossier>` montre ce qu'il reste à reprendre, avec les règles plus anciennes (pièges, exercices, taille, démonstrations), sans rien modifier. Un fil s'inscrit quand tous ses cours passent.

- **Première étiquette** (code `reprise-etiquette`) : `but-gmp` ou `ingenieur` en conception, `terminale`, `but-informatique` ou `but-gmp` en informatique, le secteur (`informatique`, `industrie`, `transversal`) en management.
- **Sections** (code `reprise-sections`) : en conception, en informatique et en management, les 9 sections dans l'ordre. La première peut s'appeler « Ce que la méthode représente ». La deuxième s'appelle « Les règles et les outils », « Les règles et les indicateurs » en management, ou « Le langage … » en informatique.
- **Symboles d'abord** (code `reprise-demo-chiffres`) : une démonstration écrit la formule littérale, puis remplace une seule fois, à la fin. Sous une formule du cours, elle reste en symboles.
- **Niveau des outils** (code `reprise-demo-niveau`) : un outil au-dessus de la classe s'annonce par `**Outil (Terminale).** …` dans la démonstration. Sa classe est au plus deux classes au-dessus de celle du cours. Un outil non annoncé n'est pas vu par le contrôle : c'est au relecteur de le repérer.
- **Flèches** (code `reprise-fleche`) : aucune flèche ⟹, ⇒ ou ⇔ dans une démonstration, même au milieu d'une phrase.
- **Système international** (code `reprise-si`) : la partie `## Le regard du Système international` est facultative. Si elle est là, elle finit « Les formules », avec un tableau et un lien vers le BIPM. Son utilité n'est pas contrôlée.
- **Antisèche** (code `reprise-antiseche`) : une ligne du tableau donne un **outil pour le prochain problème**, jamais le calcul d'un exercice déjà résolu. `$N = 3 \times 3 + 2 = 11$` est refusé ; « pour chaque branche : passages × messages, puis additionner » est accepté. Le contrôle ne voit que les calculs tout faits ; les règles qui suivent sont à relire :
  - la case « Outil / formule » contient une méthode, une formule en symboles, un critère ou une commande ;
  - chaque lettre se comprend sans rouvrir l'exercice : on écrit ce qu'elle compte ou mesure ;
  - un nombre n'y figure que s'il est à retenir : constante, seuil, conversion ;
  - test : en cachant la colonne « Section », la ligne aide encore à résoudre un autre problème.
- **Sources du cours** (code `reprise-sources`) : la ligne `**Source.**` reste sous chaque preuve. En plus, « Ressources et liens » commence par `## Sources du cours`, qui reprend **une seule fois** chaque document cité : `- [Auteur, *Titre*, établissement](adresse) : « titre de la preuve »`. Les vidéos et les autres liens suivent dans `## Vidéos et liens`, qui finit par l'annuaire.
- **Fiches Tips** (code `reprise-tips`) : titre en « Tips … », étiquettes `tips` et `astuces` après la classe, un seul schéma, 55 à 100 lignes. Chaque notion a 2 à 4 puces, dont un « Réflexe » avec son lien et un « Contrôle ». La fiche finit par « Contrôles express avant de rendre », puis « Ressources et liens ».

## 6. Le cours vu sur le site

Ce que le visiteur voit, de haut en bas : le fil d'Ariane (matière › chapitre), le titre, le résumé, le niveau, la classe, le temps de lecture et la date de mise à jour ; la barre `$ réviser` (progression, ☆ Favori, impression) ; les listes « Lire au niveau » et « Détail des calculs » quand le cours a des zones de niveau ou des calculs ; le sommaire (à droite sur grand écran, replié sous « Sommaire » sur petit écran) ; puis le texte, section par section ; le bouton « Remonter en haut de la page » ; le nuage de mots du glossaire.

Rien de tout cela ne s'écrit dans le `.md` : le site le tire de l'en-tête, des titres et des blocs.

## 7. Les blocs et éléments du texte

### 7.1 Titres

- `#` est une section, `##` une sous-partie, `###` un détail. Le site décale d'un niveau (`#` → `h2`), numérote (« 1.2 »), donne une ancre unique et un maillon de copie de lien. Un niveau sauté (`###` sous `#`) donne `titre-saut` (vérificateur) et un avertissement au build.
- Une sous-partie `## Approfondissement : <titre>` (ou `###`) est **repliée** pour un lecteur d'une classe plus jeune que celle du cours, avec un bouton pour l'ouvrir ; l'impression l'ouvre. Un titre qui commence par « Approfondissement » sans « : » donne `approfondissement-titre`.

### 7.2 Texte adapté au niveau : `::: niveau`

Un passage écrit une fois par classe, en blocs `::: niveau <classe>` … `:::` qui se suivent, précédés d'un repère caché `<!-- zone-niveau <nom> : <première classe> → <dernière classe> -->`.

- Classes de la plus jeune à la plus avancée, une fois chacune (`niveau-ordre`), toutes connues de l'échelle `classes` (`niveau-classe`) ; au moins deux variantes (`niveau-seul`) ; la variante de la classe du cours est écrite, en dernier (`niveau-cours`) ; plage de N-2 à N (`niveau-plage`) ; bloc refermé (`niveau-bloc`).
- Repère : présent et bien formé (`niveau-repere`), nom unique dans le cours (`niveau-repere-double`), plage égale à celle des variantes (`niveau-repere-plage`).
- Pas de démonstration, de formule de référence ni de code Python dans ces blocs.

Sur le site : on lit la variante de la classe choisie dans « Lire au niveau », ou la dernière écrite avant elle ; sans choix, celle de la classe du cours. Le repère n'apparaît ni à l'écran ni dans la recherche. Un PDF indique en tête le niveau choisi.

### 7.3 Texte facile à lire : `::: facile`

Le texte d'une section écrit au niveau A2 (lecteurs reconnus par la MDPH), en fin de section, refermé par `:::`. Sur le site : replié sous « Facile à lire », une phrase par ligne.

### 7.4 Démonstration : `::: demonstration`

`::: demonstration` (dans un exercice) ou `::: demonstration <titre>` (sous une formule), refermé par `:::`. Contenu dans l'ordre : **Données.**, **On cherche.**, **Raisonnement.** (l'un des cinq types, code `raisonnement`), les étapes **Étape 1, …** justifiées (pas de flèche ⟹, jamais deux `$$…$$` sans phrase entre eux : `etape-justifiee`), **Conclusion.** (code `demonstration`), et sous une formule **Source.** (code `source-demonstration`). Une démonstration sur une fonction contient un bloc `:::: calcul` avec des étapes [3] et [4] (code `demo-fonction`).

Sur le site : un pli fermé « Démonstration pas à pas » (ou « Démonstration : <titre> ») ; ouvert à l'impression.

### 7.5 Détail des calculs : `:::: calcul`

Quatre deux-points, pour pouvoir aller dans une démonstration : `:::: calcul <titre>` … `::::`. Une puce par étape, `- [niveau] …` ; une suite d'étape est décalée de 2 espaces. Niveaux : [1] « Résultat seul » (toujours la dernière étape), [2] « Étapes clés », [3] « Détaillé », [4] « Toutes les étapes » ; au moins une étape [4]. Mauvaise forme : code `calcul`.

Sur le site : la liste « Détail des calculs » règle tous les calculs de la page ; les boutons « − détail » / « + détail » règlent un seul calcul ; une étape s'affiche quand son niveau est inférieur ou égal au niveau choisi.

### 7.6 Explications d'un résultat

Un marqueur seul sur sa ligne (**Ce que cela représente.**, **Sur le graphe.**, **Sur le schéma.**), une ligne vide, puis une liste de puces « - **Étiquette.** … » : **Données.**, **Méthode.**, **Résultat.**, **Interprétation.** (code `explication`). Méthode et Résultat écrivent le calcul avec les symboles (`calcul-litteral`). Une puce fait au plus 40 mots, un paragraphe au plus 60 (`paragraphe-long`).

### 7.7 Formules : KaTeX

- `$…$` dans le texte, `$$…$$` seul sur ses lignes, ou un bloc ` ```math `. Le site les rend au build avec KaTeX ; chaque bloc a un bouton « Copier LaTeX ».
- Un bloc `$$` est entouré de lignes vides (`maths-espace`) et refermé (`katex-bloc-ouvert`) ; une fraction au milieu d'une phrase va dans un bloc `$$` (`maths-fraction`) ; virgule décimale `0{,}75` (`maths-virgule`) ; une commande sans sa barre oblique (`katex-commande`) ; pas de `%` dans `\text{}` (`katex-pourcent`).

### 7.8 Schémas : ` ```mermaid `

- Lus de haut en bas, `flowchart TB` (`mermaid-sens`) ; 2 à 4 mots par ligne d'étiquette, puis `<br/>` (`mermaid-ligne-longue`) ; pas de KaTeX, des caractères Unicode (`mermaid-katex`) ; une case cliquable `click <case> href "<lien>"` nomme une case qui existe et mène à un cours qui existe (`mermaid-lien`).
- `accTitle:` et `accDescr:` donnent le texte lu par les lecteurs d'écran.

Sur le site : le schéma est dessiné au build en deux images (thème clair, thème sombre), dans une carte avec « Agrandir » et « Code » (la source, cachée jusqu'au clic) ; les cases cliquables mènent aux cours.

### 7.9 Dessins : images SVG

`![texte alternatif complet, avec les valeurs du dessin](img/nom.svg)` sur sa propre ligne. Le texte alternatif est obligatoire (`image-alt`) : c'est lui que lisent l'agent schémas et les lecteurs d'écran. Le dessin est un SVG sur fond blanc dans le dossier `img/` du chapitre, sans ressource externe, avec un titre (codes `svg-…` du vérificateur). Sur le site : une image qui s'agrandit au clic.

### 7.10 Python exécutable : ` ```python run `

Le bloc tourne dans le navigateur du visiteur (Pyodide). Le vérificateur l'exécute deux fois dans un Python isolé : syntaxe (`python-syntaxe`), exécution (`python-execution`), durée (`python-duree`), modules permis (`python-module`), appels interdits (`python-interdit`), hasard avec graine (`python-hasard`), une sortie (`python-sortie`), arrondi comme le texte (`python-arrondi`), valeurs égales à celles du texte (`python-concordance`).

Sur le site : un bouton « ▶ Exécuter » à côté de « Copier » ; la sortie s'affiche sous le bloc ; le programme est arrêté après 10 secondes.

### 7.11 Code ordinaire

` ```langage ` (sql, ts, java…) : coloré au build, bouton « Copier », lignes qui passent à la ligne dans le cadre.

### 7.12 Tableaux

Tableaux Markdown `| … |`. Sur le site : ils défilent dans leur cadre sur un petit écran.

### 7.13 Liens entre cours

`[texte](../autre-chapitre/cours.md)` ou `[texte](cours.md#ancre)` : le chemin relatif d'un fichier qui existe (`lien-cours`). Le site le transforme en adresse de page. Règle de Timmy : quand un cours parle d'une notion traitée ailleurs, il met un lien vers ce cours.

### 7.14 Citations

Seules ces citations `>` sont permises : la ligne du fil rouge, la ligne « Programme officiel », « À retenir » et les pièges du § 5.5 (`maths-citation`).

## 8. Ce que le site ajoute à partir d'autres fichiers

- **Glossaire** (`glossaire.md`) : la première fois qu'un mot du glossaire apparaît dans une section, il est légèrement coloré ; un survol, un toucher ou le clavier ouvre sa définition écrite pour la classe du lecteur, avec sa norme. Rien à écrire dans le cours.
- **Cours à venir** : une ligne `- à venir : Nom` (dans `metiers.md` aujourd'hui) annonce un cours pas encore écrit ; ils sont rassemblés dans [cours-a-venir.md](cours-a-venir.md).
- **Programmes officiels** : registre `tools/official-sources.json` (icône-lien du § 4.2).

## 9. Ce qui peut aller dans quoi

| Bloc | Peut contenir | Ne contient pas |
|---|---|---|
| `::: niveau` | texte, formules `$…$`, listes, dessins | démonstration, formule de référence, `python run` |
| `::: facile` | phrases courtes | formules complexes, code |
| `::: demonstration` | texte, `$$…$$`, `:::: calcul` | une autre démonstration |
| `:::: calcul` | puces `- [n]`, `$$…$$` décalés de 2 espaces | une démonstration |
| solution (après **Solution**) | tout, jusqu'au titre suivant | un titre (il ferme la solution) |

Un bloc `:::` se ferme à la première ligne `:::` : c'est pourquoi le calcul a quatre deux-points.

## 10. Garder ce document à jour

- **Dépôt Cours** : `python3 tools/course_structure_guide.py .` (lancé par `check-format.yml` à chaque PR) échoue si ce document ne cite plus un élément des règles listées dans la section `course_structure` de `tools/format-rules.json` (champs, sections, marqueurs, blocs), si les sections n'y sont plus dans l'ordre, ou si un code du vérificateur sur la structure n'y est pas cité entre accents graves. `--copy-to <chemin>` en écrit aussi une copie (dossier « nouveaux cours à valider » de l'ordinateur de Timmy). Tests : `tests/test_course_structure.py`.
- **Dépôt site-cours** : `node tools/check-structure-guide.ts <dossier Cours>` (dans `ci.yml`, après la récupération des cours) échoue si ce document ne cite plus un élément que le rendu connaît (mots des blocs `:::`, champs d'en-tête, **Solution**, `python run`, `mermaid`, `math`, « Approfondissement », repère `zone-niveau`).
- **Ajouter un élément** : écrire sa règle (vérificateur ou rendu, avec ses tests), puis sa place dans ce document (§ 2 si c'est une section, § 7 si c'est un bloc), dans la même PR ; ajouter son chemin à `course_structure.rule_paths` s'il vient de `format-rules.json`.
