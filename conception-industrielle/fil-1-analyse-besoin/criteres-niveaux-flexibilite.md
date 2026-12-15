---
id: Timmy-IND-ABE-CNIV-001
titre: Critères, niveaux et flexibilité
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, criteres, flexibilite, comparaison-offres]
ordre: 4
resume: Une fonction de service ne se vérifie que si elle porte des chiffres. On la caractérise par un critère mesurable, un niveau avec sa limite d'acceptation et une classe de flexibilité, de F0 (impératif) à F3 (très négociable). Ces trois données servent ensuite à noter les offres des fournisseurs, critère par critère, puis à les comparer par une note pondérée.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN 16271 (expression fonctionnelle du besoin) et NF EN 1325 (vocabulaire du management par la valeur)** · **Vient de** : [Les fonctions de service et leur hiérarchie](fonctions-de-service.md) · **Sert à** : [Le cahier des charges fonctionnel](cahier-des-charges-fonctionnel.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 2 « Déterminer le besoin d'un client dans un cas industriel en collaboration » ; composante essentielle « En déterminant les paramètres caractéristiques correspondant au besoin » ; référentiel du métier : NF EN 16271 et NF EN 1325

# Ce que la méthode représente

## Le problème : une fonction sans chiffre ne se vérifie pas

Le [cours précédent](fonctions-de-service.md) a listé les treize fonctions du moyen de palettisation d'AeroRive. La première fonction principale (FP1) porte sur les palettes européennes (EUR). Elle s'écrit : « constituer des palettes EUR à partir des cartons de la ligne 3 ». Le tri croisé a donné un poids à six de ces fonctions.

Cette phrase ne dit pas combien de palettes sortent en une heure, ni quelle hauteur elles atteignent. Deux fournisseurs peuvent la lire de deux façons. À la réception, personne ne pourra dire si la machine livrée la remplit.

Vous allez donc **caractériser** chaque fonction : dire ce que l'on mesure, la valeur attendue et la marge acceptée. Avec ces chiffres, le besoin devient une exigence vérifiable. Ils servent aussi à comparer les offres.

::: facile
Une fonction dit ce que la machine doit faire.
Il lui manque 2 réponses : **combien** et **à quelle vitesse**.
Les chiffres permettent de vérifier la machine livrée.
On ajoute donc des **chiffres** à chaque fonction.
:::

## Critère, niveau, flexibilité : les trois mots de la caractérisation

La norme NF EN 16271 décrit la caractérisation des fonctions dans le cahier des charges fonctionnel. On en retient trois notions, avec leur sens usuel en bureau d'études.

- **Critère d'appréciation.** La grandeur que l'on observe pour juger si la fonction est remplie : une cadence, une masse, une durée, une surface.
- **Niveau.** La valeur visée pour ce critère, avec son unité. Il s'accompagne d'une **limite d'acceptation**, la valeur au-delà de laquelle le besoin n'est plus satisfait.
- **Flexibilité.** La marge de négociation laissée au fournisseur sur ce niveau. On la note par une classe, de F0 (aucune marge) à F3 (marge forte).

Une fonction peut porter plusieurs critères. FP1, par exemple, se juge à la fois par la cadence et par la hauteur de la palette.

::: facile
Le **critère** dit ce que l'on mesure.
Le **niveau** dit la valeur attendue.
La **limite** dit jusqu'où on accepte un écart.
La **flexibilité** dit si l'on peut discuter ce chiffre.
:::

## Un critère se vérifie à la réception

Un critère doit se mesurer le jour de la réception. L'instrument et la méthode sont connus des deux parties. « Machine fiable » ne se mesure pas. « Disponibilité d'au moins 95 % sur 10 jours de production » se mesure.

Cette mesure prépare la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md) : chaque critère deviendra un essai de réception. Un critère flou deviendra un litige avec le fournisseur.

::: facile
On mesure chaque critère le **jour de la réception**.
On choisit l'outil de mesure à l'avance.
Le mot **fiable** reste trop vague pour une mesure.
Une durée en minutes se mesure.
:::

# Les règles et les outils

## Règle 1 — Choisir un critère mesurable pour chaque fonction

Pour chaque fonction, on se demande : « À quoi verra-t-on, à la réception, qu'elle est remplie ? » La réponse est une grandeur, avec son unité et sa méthode de mesure.

- **Une grandeur, pas un adjectif.** « Rapide » devient une cadence en palettes/h ; « compact » devient une surface au sol en m².
- **Une seule grandeur par critère.** Si la fonction se juge de deux façons, on écrit deux critères.
- **Une méthode de mesure.** Chronomètre, plan d'implantation, sonomètre au poste de l'opérateur, relevé des arrêts sur 10 jours.

![Caractérisation d'une fonction de service : la fonction FP1 (constituer des palettes EUR à partir des cartons de la ligne 3) porte un critère (cadence de palettes au nouveau format), un niveau (24 palettes par heure au moins), une limite d'acceptation (24 palettes par heure) et une flexibilité (F0, nulle)](img/cr-caracterisation.svg)

**Sur le schéma.**

- **Case violette.** La fonction FP1, reprise telle quelle du cours précédent, sans aucun chiffre.
- **Case bleue.** Le critère : la cadence de palettes au nouveau format, une grandeur que l'on mesure au chronomètre à la réception.
- **Case verte.** Le niveau, au moins 24 palettes/h, et sa limite d'acceptation, égale au niveau.
- **Case orange.** La classe de flexibilité F0 : le niveau est impératif.
- **Interprétation.** La fonction ne change pas ; on lui ajoute de quoi la vérifier et la négocier.

## Règle 2 — Fixer le niveau et sa limite d'acceptation

Le niveau se déduit de la production, comme dans le [premier cours du fil](besoin-bete-a-cornes.md). Il dit aussi le sens de l'exigence : **minimum** (« au moins », pour une cadence) ou **maximum** (« au plus », pour une durée ou une surface).

La hauteur de la palette chargée en donne un exemple. Elle vaut la hauteur de la palette vide plus celle des couches de cartons :

$$H = h_p + n \times h_c$$

Ici $h_p$ est la hauteur de la palette EUR, $n$ le nombre de couches et $h_c$ la hauteur d'un carton.

**Ce que cela représente.**

- **Données.** $h_p = 144$ mm ; format actuel : $n = 5$ couches et $h_c = 200$ mm ; nouveau format : $n = 6$ couches et $h_c = 160$ mm.
- **Méthode.** On applique la formule aux deux formats : $H = 144 + 5 \times 200$ et $H' = 144 + 6 \times 160$.
- **Résultat.** $H = 1\,144$ mm et $H' = 1\,104$ mm.
- **Interprétation.** Les clients et les camions acceptent déjà 1 144 mm : on fixe ce maximum, que le nouveau format respecte avec 40 mm de marge.

La **limite d'acceptation** borne l'écart toléré. Pour un critère maximum, comme le temps de changement de format, elle est au-dessus du niveau. Pour un critère minimum, comme la disponibilité, elle est au-dessous. Quand aucun écart n'est permis, limite et niveau sont égaux. L'intervalle qui va du niveau à la limite s'appelle la **tolérance**.

## Règle 3 — Classer la flexibilité de F0 à F3

La flexibilité dit au fournisseur s'il peut proposer moins bien que le niveau. On utilise ici quatre classes, les plus courantes dans les cahiers des charges.

| Classe | Flexibilité | Ce qu'elle dit au fournisseur | Exemple (moyen de palettisation) |
|---|---|---|---|
| F0 | nulle | niveau impératif : limite égale au niveau | cadence, masse des cartons, hauteur de palette |
| F1 | faible | peu négociable : limite proche du niveau | disponibilité, niveau sonore |
| F2 | moyenne | négociable : limite plus éloignée | changement de format, maintenance, nettoyage |
| F3 | forte | très négociable : simple souhait | durée de formation de l'opérateur |

On réserve F0 aux critères dont l'écart rend le produit inutilisable ou dangereux. Mettre F0 partout ferme la porte à des offres moins chères qui satisfont pourtant le besoin.

Appliquée au moyen de palettisation, la caractérisation donne le tableau suivant. Les valeurs viennent des données de la ligne 3 et des souhaits de l'atelier.

| Fonction | Critère | Niveau | Limite | Classe |
|---|---|---|---|---|
| FP1 : constituer des palettes EUR | cadence au format actuel | ≥ 30 palettes/h | 30 palettes/h | F0 |
| FP1 | cadence au nouveau format | ≥ 24 palettes/h | 24 palettes/h | F0 |
| FP1 | hauteur de palette chargée | ≤ 1 144 mm | 1 144 mm | F0 |
| FP1 | disponibilité sur 10 jours | ≥ 95 % | 93 % | F1 |
| FP2 (fonction principale) : permettre au cariste d'évacuer les palettes | palettes pleines en attente | ≥ 2 palettes | 1 palette | F1 |
| FP3 (fonction principale) : transmettre les palettes à la filmeuse | débord des cartons hors de 1 200 × 800 mm | 0 mm | 0 mm | F0 |
| FC1 (fonction contrainte) : permettre la conduite | durée de formation de l'opérateur | ≤ 2 jours | 4 jours | F3 |
| FC2 (fonction contrainte) : permettre l'entretien | maintenance préventive | ≤ 2 h par semaine | 3 h par semaine | F2 |
| FC3 (fonction contrainte) : s'adapter au convoyeur amont | cadence d'arrivée des cartons acceptée | ≥ 24 cartons/min | 24 cartons/min | F0 |
| FC4 (fonction contrainte) : utiliser l'énergie électrique | tension d'alimentation | 400 V triphasé | même valeur | F0 |
| FC5 (fonction contrainte) : résister à l'ambiance | température de fonctionnement | de 5 à 30 °C | mêmes valeurs | F0 |
| FC6 (fonction contrainte) : protéger les personnes | niveau sonore au poste | ≤ 75 dB(A) | 78 dB(A) | F1 |
| FC6 | exigences de sécurité des machines | conformité | conformité | F0 |
| FC7 (fonction contrainte) : s'implanter sur le sol | encombrement au sol | ≤ 25 m² | 30 m² | F2 |
| FC8 (fonction contrainte) : accepter les deux formats | masse d'un carton | de 8 à 12 kg | 8 kg et 12 kg | F0 |
| FC8 | temps de changement de format | ≤ 15 min | 20 min | F2 |
| FC9 (fonction contrainte) : permettre le nettoyage | temps de nettoyage par poste | ≤ 20 min | 30 min | F2 |
| FC10 (fonction contrainte) : utiliser l'air comprimé | pression d'alimentation | 6 bar | même valeur | F0 |

Deux critères du tableau sont nouveaux. La **disponibilité** est la part du temps d'ouverture pendant laquelle la machine est en état de produire. Le **niveau sonore** se mesure en décibels pondérés A, notés dB(A), au sonomètre.

FC5 a reçu un poids nul au tri croisé, et pourtant son critère de température de fonctionnement est classé F0. Le poids dit l'attention à donner au critère ; la flexibilité dit ce qui se négocie.

## Règle 4 — Mesurer l'écart d'une offre au niveau

Une offre annonce une valeur $x$ pour chaque critère. On la compare au niveau $x_N$ par l'**écart relatif** :

$$e = \frac{x - x_N}{x_N}$$

On compare ensuite cet écart à celui de la limite $x_L$, que l'on note $e_L$. Leur rapport $r$ dit quelle part de la tolérance l'offre consomme :

$$r = \frac{e}{e_L} = \frac{x - x_N}{x_L - x_N}$$

La seconde écriture se déduit de la première :

:::: calcul Simplification du rapport r
- [3] L'écart de la limite s'écrit comme celui de l'offre, avec $x_L$ à la place de $x$ :

  $$e_L = \frac{x_L - x_N}{x_N}$$

- [2] On écrit le quotient des deux écarts :

  $$r = \frac{e}{e_L} = \frac{x - x_N}{x_N} \div \frac{x_L - x_N}{x_N}$$

- [4] Diviser par une fraction revient à multiplier par son inverse, ce qui suppose $x_L \neq x_N$ :

  $$r = \frac{x - x_N}{x_N} \times \frac{x_N}{x_L - x_N}$$

- [4] Le facteur $x_N$, non nul, est en haut et en bas : on simplifie par $x_N$.
- [1] Résultat :

  $$r = \frac{x - x_N}{x_L - x_N}$$

::::

Le rapport $r$ convient pour un minimum comme pour un maximum. Pour la disponibilité, la limite est sous le niveau : le dénominateur devient négatif et compense le signe de l'écart. Si $r \leq 0$, l'offre atteint le niveau. Entre 0 et 1, elle reste dans la tolérance. Au-delà de 1, elle sort de la limite d'acceptation.

**Ce que cela représente.**

- **Données.** Temps de changement de format : niveau $x_N = 15$ min, limite $x_L = 20$ min ; l'offre P annonce $x = 17$ min.
- **Méthode.** $e = \dfrac{17 - 15}{15} \approx 0{,}133$ et $e_L = \dfrac{20 - 15}{15} \approx 0{,}333$, donc $r = \dfrac{17 - 15}{20 - 15}$.
- **Résultat.** $r = 0{,}4$ : l'offre est 13,3 % au-dessus du niveau et consomme 40 % de la tolérance.
- **Interprétation.** L'offre est acceptable, mais pas au niveau visé : elle perdra des points à la notation.

![Fenêtre de tolérance du temps de changement de format : niveau 15 minutes, limite d'acceptation 20 minutes ; note 4 jusqu'à 15 min, note 3 jusqu'à 16,7 min, note 2 jusqu'à 18,3 min, note 1 jusqu'à 20 min, note 0 au-delà ; offre P à 17 min (note 2) et offre à 16 min (note 3)](img/cr-fenetre.svg)

**Sur le graphe.**

- **Trait vert pointillé.** Le niveau, 15 min : en dessous, l'offre reçoit la note 4.
- **Trait rouge pointillé.** La limite d'acceptation, 20 min : au-delà, la note tombe à 0.
- **Bandes bleue, cyan et orange.** Les trois tiers de la tolérance, d'environ 1,67 min chacun, notés 3, 2 et 1 ; leurs bornes, 16,7 et 18,3 min, sont graduées en gras.
- **Points violets.** L'offre P, à 17 min, tombe dans la bande cyan (note 2) ; une offre à 16 min tomberait dans la bande bleue (note 3).
- **Interprétation.** La largeur de la fenêtre traduit la flexibilité : en F0, elle est nulle.

## Règle 5 — Noter chaque critère, puis pondérer

AeroRive note chaque critère sur 4, à partir de $r$. C'est une règle d'entreprise, fixée avant d'ouvrir les offres.

| Position de l'offre | Note $n_i$ |
|---|---|
| niveau atteint : $r \leq 0$ | 4 |
| premier tiers de la tolérance : $0 < r \leq 1/3$ | 3 |
| deuxième tiers : $1/3 < r \leq 2/3$ | 2 |
| dernier tiers : $2/3 < r \leq 1$ | 1 |
| hors limite : $r > 1$ | 0, à négocier |
| hors limite sur un critère F0 | offre éliminée |

Pour un critère F0, $x_L = x_N$ et $r$ n'existe pas. On compare alors $x$ au niveau : atteint, la note vaut 4 ; manqué, l'offre est éliminée, quelles que soient ses autres notes.

On combine les notes avec les poids $w_i$ du tri croisé, ramenés aux critères comparés pour que leur somme vaille 1. La **note globale** et la **satisfaction** valent :

$$N = \sum_i w_i \, n_i \qquad S = \frac{N}{4}$$

La satisfaction $S$ va de 0 à 1. C'est le numérateur de la valeur $V = S / C$ vue dans le premier cours du fil.

**Ce que cela représente.**

- **Données.** Deux critères pesant $w_1 = 0{,}6$ et $w_2 = 0{,}4$, notés $n_1 = 4$ et $n_2 = 2$.
- **Méthode.** On somme les produits poids × note : $N = 0{,}6 \times 4 + 0{,}4 \times 2$.
- **Résultat.** $N = 3{,}2$ et $S = 3{,}2 / 4 = 0{,}8$.
- **Interprétation.** L'offre satisfait le besoin à 80 % au sens de cette grille ; ce chiffre ne vaut que pour comparer des offres notées de la même façon.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Critère d'appréciation | grandeur observée pour juger une fonction | cadence au nouveau format |
| Niveau $x_N$ | valeur visée, avec son unité et son sens | ≥ 24 palettes/h |
| Limite d'acceptation $x_L$ | valeur au-delà de laquelle le besoin n'est plus satisfait | 20 min pour le changement de format |
| Classe F0 à F3 | flexibilité : nulle, faible, moyenne, forte | F0 pour la cadence |
| $e = (x - x_N)/x_N$ | écart relatif d'une offre au niveau | $\approx 0{,}133$ pour 17 min |
| $r = (x - x_N)/(x_L - x_N)$ | part de la tolérance consommée | $0{,}4$ pour 17 min |
| $n_i$ | note d'un critère, de 0 à 4 | 2 pour 17 min |
| $w_i$ | poids du critère, issu du tri croisé | 0,15 pour le changement de format |
| $N = \sum w_i n_i$ | note globale pondérée, sur 4 | 2,80 pour l'offre P |
| $S = N/4$ | satisfaction du besoin, de 0 à 1 | 0,70 pour l'offre P |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et validation<br/>bête à cornes"] --> B["Milieu extérieur<br/>diagramme pieuvre"]
    B --> C["Fonctions de service<br/>et tri croisé"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
    D --> F["Notation<br/>des offres"]
    E --> G["Consultation<br/>des fournisseurs"]
```

Ce cours reprend les fonctions et les poids du cours précédent. Il leur ajoute critères, niveaux et classes, qui formeront le cœur du cahier des charges fonctionnel.

La notation des offres sert lors de la consultation des fournisseurs, traitée dans [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md). Chaque critère deviendra un essai de réception du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md). Un critère F0 manqué est un risque majeur du projet, à suivre dans le registre des [risques](../../management-de-projet/fil-4-pilotage/risques.md).

## Contexte borné DDD : référentiel de critères

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), un contexte borné a son propre vocabulaire et son responsable. Le cours sur [les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) détaille cette idée. Ce module reçoit `Fonctions de service priorisées`. Le demandeur reste propriétaire des critères, de leurs unités, valeurs, tolérances, flexibilités, poids et règles de notation.

**Entrée.** `Fonctions de service priorisées`. **Sortie publiée.** `Critères d'acceptation définis`. Le [cahier des charges fonctionnel](cahier-des-charges-fonctionnel.md) (CdCF) approuvé rassemble ensuite cette référence et les réponses des offres.

L'invariant est qu'une valeur attendue, comme la cadence au nouveau format, reste mesurable et liée à une fonction et à une révision du besoin. Toute exigence de classe F0 doit être satisfaite. Une exigence sans règle de décision ni méthode de vérification reste ouverte : on ne peut pas la considérer comme validée.

# Exemple travaillé

AeroRive reçoit une première offre, l'offre P. On la juge sur cinq critères, un par fonction pesée dans l'exercice pivot du cours précédent. Les poids du tri croisé y sont repris tels quels : 35 %, 35 %, 15 %, 10 % et 5 %.

| Critère | Fonction | Niveau | Limite | Classe | Poids $w_i$ | Offre P |
|---|---|---|---|---|---|---|
| C1 cadence au nouveau format | FP1 | ≥ 24 palettes/h | 24 palettes/h | F0 | 0,35 | 25 palettes/h |
| C2 niveau sonore au poste | FC6 | ≤ 75 dB(A) | 78 dB(A) | F1 | 0,35 | 76,5 dB(A) |
| C3 temps de changement de format | FC8 | ≤ 15 min | 20 min | F2 | 0,15 | 17 min |
| C4 durée de formation de l'opérateur | FC1 | ≤ 2 jours | 4 jours | F3 | 0,10 | 3 jours |
| C5 maintenance préventive | FC2 | ≤ 2 h par semaine | 3 h par semaine | F2 | 0,05 | 1,5 h par semaine |

FC5 pèse 0 % : elle ne change pas la note, mais ses critères F0 restent contrôlés.

**Étape 1 — Contrôler le critère F0.** L'offre annonce 25 palettes/h pour un niveau de 24 : $25 \geq 24$. L'offre n'est pas éliminée et C1 reçoit la note 4.

**Étape 2 — Calculer $r$ pour les autres critères.** On applique la règle 4, $r_i = (x_i - x_{N,i})/(x_{L,i} - x_{N,i})$, critère par critère :

$$r_2 = \frac{76{,}5 - 75}{78 - 75} = 0{,}5 \qquad r_3 = \frac{17 - 15}{20 - 15} = 0{,}4$$

Les deux derniers critères donnent :

$$r_4 = \frac{3 - 2}{4 - 2} = 0{,}5 \qquad r_5 = \frac{1{,}5 - 2}{3 - 2} = -0{,}5$$

**Étape 3 — Noter.** La grille de la règle 5 donne $n_2 = 2$, $n_3 = 2$, $n_4 = 2$ et $n_5 = 4$, car $r_5 \leq 0$.

**Étape 4 — Pondérer.** On somme les produits poids × note :

:::: calcul Note globale de l'offre P
- [2] On applique $N = \sum_i w_i \, n_i$ aux cinq critères :

  $$N = 0{,}35 \times 4 + 0{,}35 \times 2 + 0{,}15 \times 2 + 0{,}10 \times 2 + 0{,}05 \times 4$$

- [3] Les cinq produits valent $1{,}40$ ; $0{,}70$ ; $0{,}30$ ; $0{,}20$ et $0{,}20$.
- [4] On les additionne de proche en proche : $1{,}40 + 0{,}70 = 2{,}10$, puis $2{,}10 + 0{,}30 = 2{,}40$, puis $2{,}40 + 0{,}20 + 0{,}20 = 2{,}80$.
- [1] Résultat :

  $$N = 2{,}80$$

::::

**Ce que cela représente.**

- **Données.** Notes $4$, $2$, $2$, $2$, $4$ ; poids $0{,}35$, $0{,}35$, $0{,}15$, $0{,}10$, $0{,}05$.
- **Méthode.** $N = \sum w_i n_i$, puis $S = N / 4$.
- **Résultat.** $N = 2{,}80$ et $S = 2{,}80 / 4 = 0{,}70$.
- **Interprétation.** L'offre P est recevable ; son point faible est le bruit, sur un critère qui pèse 35 % : c'est le premier sujet à négocier.

On vérifie le calcul en Python :

```python run
WEIGHTS = [0.35, 0.35, 0.15, 0.10, 0.05]
LEVELS = [24, 75, 15, 2, 2]
LIMITS = [24, 78, 20, 4, 3]
OFFER_P = [25, 76.5, 17, 3, 1.5]
IS_MINIMUM = [True, False, False, False, False]
NOTE_MAX = 4
# (upper bound of r, note), rule 5
NOTE_GRID = [(0, 4), (1 / 3, 3), (2 / 3, 2), (1, 1)]


def grade(value, level, limit, is_minimum):
    """Return the 0-4 note, or None when a rigid (F0) criterion is missed."""
    if limit == level:
        reached = value >= level if is_minimum else value <= level
        return NOTE_MAX if reached else None
    ratio = (value - level) / (limit - level)
    for bound, note in NOTE_GRID:
        if ratio <= bound:
            return note
    return 0


criteria = zip(OFFER_P, LEVELS, LIMITS, IS_MINIMUM)
notes = [grade(*criterion) for criterion in criteria]
print("Notes de l'offre P :", notes)
if None in notes:
    print("Offre P éliminée : un critère F0 est manqué")
else:
    global_note = sum(weight * note for weight, note in zip(WEIGHTS, notes))
    satisfaction = global_note / NOTE_MAX
    line = f"Note globale N = {global_note:.2f} sur {NOTE_MAX}"
    print(line.replace(".", ","))
    print(f"Satisfaction S = {satisfaction:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : écrire un critère qui ne se mesure pas. « Machine facile à nettoyer » ou « fonctionnement fiable » ne disent ni la grandeur, ni l'unité, ni la méthode.
>
> À la réception, le fournisseur dira que la machine est facile à nettoyer, et l'atelier dira le contraire. Personne ne peut trancher.
>
> Moyen de détection : pour chaque critère, écrire l'instrument et le mode opératoire de l'essai de réception ; si l'on n'y arrive pas, le critère est à réécrire.

> **Piège n°2** : additionner les notes sans regarder les critères F0. Une offre peut obtenir la meilleure note globale et manquer la cadence imposée.
>
> La moyenne pondérée efface ce défaut : un 0 sur un critère pesant 0,35 se compense par de bonnes notes ailleurs. La machine achetée ne tiendrait pourtant pas la ligne.
>
> Moyen de détection : contrôler les critères F0 avant tout calcul de note, et rayer les offres qui en manquent un.

> **Piège n°3** : se tromper de sens d'exigence. Une disponibilité doit être la plus haute possible, un temps de nettoyage le plus court possible.
>
> Avec l'écart relatif $e$ seul, une offre à 94 % de disponibilité donne $e < 0$, que l'on prend vite pour un bon signe. Or l'offre manque le niveau.
>
> Moyen de détection : utiliser $r = (x - x_N)/(x_L - x_N)$, qui tient compte du sens, et vérifier qu'une offre meilleure que le niveau donne bien $r \leq 0$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Situer une offre dans la tolérance

Le fournisseur Q annonce, pour le moyen de palettisation : un changement de format en 16 min, une disponibilité de 93,5 % et un encombrement de 30 m². Les niveaux et limites sont ceux du tableau de la règle 3.

1. Calculez l'écart relatif $e$ de chaque valeur au niveau.
2. Calculez $r$ et dites si chaque valeur respecte la limite d'acceptation.
3. Notez chaque critère sur 4.

**Solution.**

Changement de format : $e = 1/15 \approx 6{,}7\,\%$ et $r = 0{,}2$, note 3. Disponibilité : $e = -1{,}5/95 \approx -1{,}6\,\%$ et $r = 0{,}75$, note 1.

Encombrement : $e = 5/25 = 20\,\%$ et $r = 1$, note 1. L'offre est exactement à la limite, qui est acceptée. Les trois valeurs respectent leur limite d'acceptation.

::: demonstration

**Données.** Changement de format : $x = 16$ min, $x_N = 15$ min, $x_L = 20$ min. Disponibilité : $x = 93{,}5\,\%$, $x_N = 95\,\%$, $x_L = 93\,\%$. Encombrement : $x = 30$ m², $x_N = 25$ m², $x_L = 30$ m².

**On cherche.** Pour chaque critère, $e$, $r$ et la note.

**Raisonnement.** Démonstration directe : on applique les formules de la règle 4, puis la grille de la règle 5.

**Étape 1, les formules.** L'écart relatif s'écrit :

$$e = \frac{x - x_N}{x_N}$$

La part de tolérance consommée, établie à la règle 4, vaut $r = (x - x_N)/(x_L - x_N)$, avec $x_L \neq x_N$ pour ces trois critères.

**Étape 2, changement de format.** Application numérique :

$$e = \frac{16 - 15}{15} \approx 0{,}067$$

On calcule ensuite la part de tolérance consommée :

$$r = \frac{16 - 15}{20 - 15} = 0{,}2$$

Or $0 < 0{,}2 \leq 1/3$, donc la note vaut 3.

**Étape 3, disponibilité.** Application numérique :

$$e = \frac{93{,}5 - 95}{95} \approx -0{,}016$$

Le niveau est un minimum, donc l'écart négatif est un manque. Le rapport tient compte du sens :

$$r = \frac{93{,}5 - 95}{93 - 95} = 0{,}75$$

Or $2/3 < 0{,}75 \leq 1$, donc la note vaut 1.

**Étape 4, encombrement.** Application numérique :

$$e = \frac{30 - 25}{25} = 0{,}20$$

La valeur annoncée est égale à la limite :

$$r = \frac{30 - 25}{30 - 25} = 1$$

Or $r \leq 1$, donc l'offre respecte la limite, avec la note 1.

**Conclusion.** Les trois valeurs respectent leur limite d'acceptation ; les notes valent 3 pour le changement de format, 1 pour la disponibilité et 1 pour l'encombrement.

:::

```python run
CRITERIA = [
    ("changement de format", 16, 15, 20),
    ("disponibilité", 93.5, 95, 93),
    ("encombrement", 30, 25, 30),
]


# (upper bound of r, note), rule 5
NOTE_GRID = [(0, 4), (1 / 3, 3), (2 / 3, 2), (1, 1)]
PERCENT = 100


def note_from_ratio(ratio):
    """Grid of rule 5: 4, 3, 2, 1 inside the tolerance, 0 beyond the limit."""
    for bound, note in NOTE_GRID:
        if ratio <= bound:
            return note
    return 0


for name, value, level, limit in CRITERIA:
    gap = (value - level) / level
    ratio = (value - level) / (limit - level)
    status = "dans la limite" if ratio <= 1 else "hors limite"
    note = note_from_ratio(ratio)
    line = (f"{name} : e = {gap * PERCENT:.1f} %, r = {ratio:.2f}, "
            f"{status}, note {note}")
    print(line.replace(".", ","))
```

## Exercice 2 — Un critère F0 et une feuille intercalaire

Un fournisseur propose de poser une feuille intercalaire de 3 mm entre deux couches de cartons, pour stabiliser la palette. La hauteur de palette chargée est un critère F0 : niveau et limite valent 1 144 mm. La palette EUR mesure 144 mm.

1. Calculez la hauteur de la palette chargée au format actuel (5 couches de 200 mm) et au nouveau format (6 couches de 160 mm), avec les intercalaires.
2. La proposition est-elle acceptable ?
3. L'atelier demande aussi une machine « facile à nettoyer ». Réécrivez ce souhait en critère caractérisé.

**Solution.**

Entre $n$ couches, il y a $n - 1$ intercalaires. Au format actuel, $H = 144 + 5 \times 200 + 4 \times 3 = 1\,156$ mm ; au nouveau format, $H' = 144 + 6 \times 160 + 5 \times 3 = 1\,119$ mm.

Le format actuel dépasse 1 144 mm de 12 mm. Le critère est F0 : la proposition est refusée telle quelle. Le fournisseur peut garder les intercalaires pour le seul nouveau format, qui laisse 25 mm de marge.

Le souhait devient : critère « temps de nettoyage par poste, mesuré au chronomètre par l'opérateur » ; niveau ≤ 20 min ; limite 30 min ; classe F2.

::: demonstration

**Données.** $h_p = 144$ mm, $h_i = 3$ mm par intercalaire ; format actuel : $n = 5$, $h_c = 200$ mm ; nouveau format : $n' = 6$, $h'_c = 160$ mm ; niveau et limite : $1\,144$ mm, classe F0.

**On cherche.** Les hauteurs $H$ et $H'$, puis la décision.

**Raisonnement.** Démonstration directe : on établit la formule de la hauteur, on l'applique aux deux formats, puis on compare au niveau F0.

**Étape 1, la formule.** Une pile de $n$ couches compte $n - 1$ séparations entre couches, donc $n - 1$ intercalaires :

$$H = h_p + n \times h_c + (n - 1) \times h_i$$

**Étape 2, format actuel.** On remplace les lettres par les valeurs du format actuel :

:::: calcul Hauteur au format actuel
- [2] Application numérique, avec $n = 5$ :

  $$H = 144 + 5 \times 200 + (5 - 1) \times 3$$

- [4] Entre 5 couches, il y a $5 - 1 = 4$ intercalaires.
- [3] Les cartons font $5 \times 200 = 1\,000$ mm et les intercalaires $4 \times 3 = 12$ mm.
- [4] On additionne les trois hauteurs : $144 + 1\,000 + 12 = 1\,156$.
- [1] Résultat :

  $$H = 1\,156 \text{ mm}$$

::::

**Étape 3, comparaison.** Or $1\,156 > 1\,144$, et le critère est F0, donc la limite est dépassée et l'offre ne peut pas être acceptée ainsi.

**Étape 4, nouveau format.** Application numérique :

$$H' = 144 + 6 \times 160 + 5 \times 3 = 1\,119$$

Ainsi $1\,119 \leq 1\,144$, avec une marge de $1\,144 - 1\,119 = 25$ mm.

**Conclusion.** Avec intercalaires, la palette mesure 1 156 mm au format actuel, hors limite F0 : la proposition est refusée ; au nouveau format, 1 119 mm conviennent.

:::

```python run
PALLET_HEIGHT_MM = 144
SHEET_THICKNESS_MM = 3
HEIGHT_LIMIT_MM = 1144
FORMATS = [("format actuel", 5, 200), ("nouveau format", 6, 160)]

for name, layers, carton_height in FORMATS:
    sheets = layers - 1
    height = (PALLET_HEIGHT_MM + layers * carton_height
              + sheets * SHEET_THICKNESS_MM)
    margin = HEIGHT_LIMIT_MM - height
    if margin >= 0:
        print(f"{name} : H = {height} mm, marge {margin} mm, conforme")
    else:
        print(f"{name} : H = {height} mm, dépassement {-margin} mm, "
              "hors limite F0")
```

## Exercice 3 — Choisir entre deux offres (exercice pivot : décision)

AeroRive compare deux offres A et B sur les cinq critères de l'exemple travaillé, avec les mêmes niveaux, limites, classes et poids.

| Critère | Poids | Offre A | Offre B |
|---|---|---|---|
| C1 cadence au nouveau format (F0, ≥ 24 palettes/h) | 0,35 | 22 palettes/h | 26 palettes/h |
| C2 niveau sonore au poste (F1, ≤ 75 dB(A), limite 78 dB(A)) | 0,35 | 73 dB(A) | 76,5 dB(A) |
| C3 changement de format (F2, ≤ 15 min, limite 20 min) | 0,15 | 12 min | 19 min |
| C4 durée de formation (F3, ≤ 2 jours, limite 4 jours) | 0,10 | 2 jours | 5 jours |
| C5 maintenance préventive (F2, ≤ 2 h, limite 3 h par semaine) | 0,05 | 1 h | 1,5 h |

1. Contrôlez le critère F0 de chaque offre.
2. Notez chaque critère et calculez la note globale $N$ des deux offres, comme si aucune n'était éliminée.
3. Quelle offre retenez-vous ? Calculez sa satisfaction $S$.
4. Le fournisseur B accepte de ramener la formation à 3 jours. Que deviennent $N$ et $S$ ?

**Solution.**

L'offre A annonce 22 palettes/h au nouveau format, sous le niveau F0 de 24 : elle est éliminée. Sa note globale, calculée pour comparaison, vaudrait pourtant $N_A = 2{,}60$, plus que celle de B.

L'offre B passe le critère F0. Ses notes valent 4, 2, 1, 0 et 4 ; la formation de 5 jours est hors limite, mais le critère est F3, donc très négociable. Ainsi $N_B = 2{,}45$ et $S_B \approx 0{,}61$.

On retient B et l'on négocie la formation. À 3 jours, $r = 0{,}5$ et la note passe à 2 : $N_B = 2{,}65$ et $S_B \approx 0{,}66$.

![Offres A et B face aux niveaux et limites des cinq critères : cadence 22 et 26 palettes/h pour un niveau de 24 (F0) ; niveau sonore 73 et 76,5 dB(A) (niveau 75, limite 78) ; changement de format 12 et 19 min (niveau 15, limite 20) ; formation 2 et 5 jours (niveau 2, limite 4) ; maintenance 1 et 1,5 h par semaine (niveau 2, limite 3)](img/cr-pivot-offres.svg)

**Sur le graphe.**

- **Trait vert.** Le niveau de chaque critère ; la bande vert pâle va jusqu'à la limite, en trait rouge pointillé.
- **Ligne C1.** Le niveau et la limite sont confondus (F0) ; le point bleu de l'offre A, à 22, est à gauche du niveau de 24.
- **Points orange.** L'offre B reste dans la bande pour C2 et C3, atteint le niveau en C5, mais dépasse la limite de 4 jours en C4.
- **Points bleus.** Hors C1, l'offre A atteint le niveau ou fait mieux partout.
- **Interprétation.** A est la meilleure sur quatre critères, mais elle manque le seul qui ne se négocie pas.

![Notes globales pondérées : offre A, 2,60 sur 4 mais éliminée car sa cadence au nouveau format (22 palettes/h) est sous le niveau F0 de 24 ; offre B, 2,45 sur 4, soit une satisfaction de 0,61, retenue sous réserve de négocier la durée de formation](img/cr-pivot-notes.svg)

**Sur le graphe.**

- **Barre pâle encadrée de rouge.** La note de l'offre A, 2,60, calculée pour comparaison seulement : l'offre est éliminée.
- **Barre de l'offre B.** Ses contributions 1,40 ; 0,70 ; 0,15 et 0,20 donnent $N_B = 2{,}45$ ; la formation n'apporte rien.
- **Segment violet.** La cadence apporte 1,40 à B et rien à A : c'est la part que A ne peut pas offrir.
- **Interprétation.** Un critère F0 manqué élimine l'offre, quelle que soit sa note globale.

::: demonstration

**Données.** Poids $w = (0{,}35\,;\,0{,}35\,;\,0{,}15\,;\,0{,}10\,;\,0{,}05)$ ; offre A : $(22\,;\,73\,;\,12\,;\,2\,;\,1)$ ; offre B : $(26\,;\,76{,}5\,;\,19\,;\,5\,;\,1{,}5)$ ; niveaux et limites du tableau.

**On cherche.** L'offre à retenir, sa note globale $N$ et sa satisfaction $S$.

**Raisonnement.** Raisonnement par disjonction de cas : on sépare les offres qui manquent le critère F0 de celles qui le passent, puis on note ces dernières par une démonstration directe.

**Étape 1, le critère F0.** Pour A, $22 < 24$, donc A est éliminée. Pour B, $26 \geq 24$, donc B reste en lice avec $n_1 = 4$.

**Étape 2, les rapports de B.** On applique $r = (x - x_N)/(x_L - x_N)$ :

$$r_2 = \frac{76{,}5 - 75}{78 - 75} = 0{,}5 \qquad r_3 = \frac{19 - 15}{20 - 15} = 0{,}8$$

Les deux autres critères donnent :

$$r_4 = \frac{5 - 2}{4 - 2} = 1{,}5 \qquad r_5 = \frac{1{,}5 - 2}{3 - 2} = -0{,}5$$

**Étape 3, les notes de B.** La grille de la règle 5 donne $n_2 = 2$, $n_3 = 1$, $n_5 = 4$ ; or $r_4 > 1$ sur un critère F3, donc $n_4 = 0$ sans élimination.

**Étape 4, la note globale de B.** On somme les produits poids × note :

:::: calcul Note globale de l'offre B
- [2] On applique $N = \sum_i w_i \, n_i$ aux notes de B :

  $$N_B = 0{,}35 \times 4 + 0{,}35 \times 2 + 0{,}15 \times 1 + 0{,}10 \times 0 + 0{,}05 \times 4$$

- [3] Les cinq produits valent $1{,}40$ ; $0{,}70$ ; $0{,}15$ ; $0$ et $0{,}20$.
- [4] La formation, notée 0, n'apporte rien : $0{,}10 \times 0 = 0$.
- [4] On additionne de proche en proche : $1{,}40 + 0{,}70 = 2{,}10$, puis $2{,}10 + 0{,}15 = 2{,}25$, puis $2{,}25 + 0{,}20 = 2{,}45$.
- [1] Résultat :

  $$N_B = 2{,}45$$

::::

La satisfaction s'en déduit, d'après $S = N/4$ :

$$S_B = \frac{2{,}45}{4} \approx 0{,}61$$

**Étape 5, la note de A pour comparaison.** Ses rapports valent $r_2 \approx -0{,}67$, $r_3 = -0{,}6$, $r_4 = 0$ et $r_5 = -1$, tous $\leq 0$, donc quatre notes 4, avec 0 pour la cadence :

$$N_A = 0{,}35 \times 0 + 0{,}35 \times 4 + 0{,}15 \times 4 + 0{,}10 \times 4 + 0{,}05 \times 4 = 2{,}60$$

On le vérifie par un autre chemin : A a 4 partout sauf sur C1, donc $N_A = 4 \times (1 - 0{,}35) = 2{,}60$. Ainsi $N_A > N_B$, mais A reste éliminée par l'étape 1.

**Étape 6, la négociation.** À 3 jours, le rapport devient :

$$r_4 = \frac{3 - 2}{4 - 2} = 0{,}5$$

Or $1/3 < 0{,}5 \leq 2/3$, donc $n_4 = 2$. Seule $n_4$ change, donc $N_B$ augmente de $w_4 \times (2 - 0) = 0{,}10 \times 2$ :

$$N_B = 2{,}45 + 0{,}20 = 2{,}65$$

On en déduit :

$$S_B = \frac{2{,}65}{4} \approx 0{,}66$$

**Conclusion.** On retient l'offre B, avec $N_B = 2{,}45$ et $S_B \approx 0{,}61$ ; l'offre A, éliminée sur la cadence F0, ne peut pas être choisie malgré $N_A = 2{,}60$. Avec 3 jours de formation, B atteint $N_B = 2{,}65$ et $S_B \approx 0{,}66$.

:::

```python run
WEIGHTS = [0.35, 0.35, 0.15, 0.10, 0.05]
LEVELS = [24, 75, 15, 2, 2]
LIMITS = [24, 78, 20, 4, 3]
IS_MINIMUM = [True, False, False, False, False]
OFFERS = {"A": [22, 73, 12, 2, 1], "B": [26, 76.5, 19, 5, 1.5]}
NEGOTIATED_TRAINING_DAYS = 3
TRAINING_INDEX = 3
NOTE_MAX = 4
# (upper bound of r, note), rule 5
NOTE_GRID = [(0, 4), (1 / 3, 3), (2 / 3, 2), (1, 1)]


def grade(value, level, limit, is_minimum):
    """Return (note, eliminated) following rule 5."""
    if limit == level:
        reached = value >= level if is_minimum else value <= level
        return (NOTE_MAX, False) if reached else (0, True)
    ratio = (value - level) / (limit - level)
    for bound, note in NOTE_GRID:
        if ratio <= bound:
            return note, False
    return 0, False


def evaluate(values):
    """Return the notes, the global note N and whether an F0 is missed."""
    criteria = zip(values, LEVELS, LIMITS, IS_MINIMUM)
    results = [grade(*criterion) for criterion in criteria]
    notes = [note for note, _ in results]
    eliminated = any(missed for _, missed in results)
    total = sum(weight * note for weight, note in zip(WEIGHTS, notes))
    return notes, total, eliminated


for name, values in OFFERS.items():
    notes, total, eliminated = evaluate(values)
    if eliminated:
        verdict = "éliminée (critère F0 manqué)"
    else:
        verdict = f"S = {total / NOTE_MAX:.2f}"
    line = f"Offre {name} : notes {notes}, N = {total:.2f}, {verdict}"
    print(line.replace(".", ","))

negotiated = list(OFFERS["B"])
negotiated[TRAINING_INDEX] = NEGOTIATED_TRAINING_DAYS
notes, total, _ = evaluate(negotiated)
satisfaction = total / NOTE_MAX
line = (f"Offre B avec {NEGOTIATED_TRAINING_DAYS} jours de formation : "
        f"notes {notes}, N = {total:.2f}, S = {satisfaction:.2f}")
print(line.replace(".", ","))
```

# Ce qu'il faut retenir

- Chaque fonction de service porte un ou plusieurs critères mesurables, vérifiables le jour de la réception.

- Chaque critère reçoit un niveau, avec son unité et son sens, et une limite d'acceptation.

- La flexibilité se classe de F0 (nulle, niveau impératif) à F3 (forte, très négociable).

- L'écart d'une offre se lit par rapport au niveau, puis par rapport à la tolérance.

  - $\boldsymbol{e = \dfrac{x - x_N}{x_N}}$

  - $\boldsymbol{r = \dfrac{x - x_N}{x_L - x_N}}$

- On contrôle d'abord les critères F0 : un seul manqué élimine l'offre.

- On note ensuite chaque critère sur 4, puis on pondère par les poids du tri croisé.

  - $\boldsymbol{N = \sum_i w_i \, n_i}$

  - $\boldsymbol{S = \dfrac{N}{4}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Rendre une fonction vérifiable | critère : grandeur, unité, méthode de mesure | Règle 1 |
| Fixer la valeur attendue | niveau, sens (minimum ou maximum), limite | Règle 2 |
| Dire ce qui se négocie | classes F0, F1, F2, F3 | Règle 3 |
| Situer une offre | $e = (x - x_N)/x_N$ et $r = (x - x_N)/(x_L - x_N)$ | Règle 4 |
| Noter un critère | grille par tiers de tolérance, élimination F0 | Règle 5 |
| Comparer des offres | $N = \sum w_i n_i$, puis $S = N/4$ | Règle 5 |
| Éviter une note trompeuse | contrôler les F0 avant de pondérer | Pièges classiques |

# Ressources et liens

- [Caractériser les fonctions : critère, niveau, flexibilité](https://www.youtube.com/results?search_query=crit%C3%A8re+niveau+flexibilit%C3%A9+cahier+des+charges+fonctionnel)
- [Cahier des charges fonctionnel, méthode APTE (application aux techniques d'entreprise)](https://www.youtube.com/results?search_query=cahier+des+charges+fonctionnel+m%C3%A9thode+APTE)
- [Comparer des offres fournisseurs par une grille pondérée](https://www.youtube.com/results?search_query=grille+de+notation+pond%C3%A9r%C3%A9e+offres+fournisseurs)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
