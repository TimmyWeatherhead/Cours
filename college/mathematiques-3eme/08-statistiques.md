---
id: Timmy-MAT-3EM-STAT-001
titre: Statistiques : moyenne, médiane, étendue
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, statistiques, moyenne, médiane, étendue, fréquence, grandeurs SI, contrôle qualité]
ordre: 8
resume: Une série statistique, ce sont des mesures : des diamètres usinés au micromètre, des forces en newtons, des durées en secondes. On apprend à résumer une série par trois indicateurs — moyenne, médiane, étendue — à savoir ce que chacun dit et ne dit pas, et à lire les unités du SI dans chaque calcul. Les calculs sont détaillés ligne par ligne pour être lus dès la 4e.
---

> **Fil rouge 4 (données & aléatoire)** · **Point de départ du fil** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md) (ch. 2, fil 2) pour les fréquences, et [fonctions affines](07-fonctions-affines.md) (ch. 7) pour les lectures graphiques · **Sert à** : [probabilités et fluctuation](09-probabilites-fluctuation.md) (ch. 9) → écart-type et intervalles (2de, 1re) → incertitudes de mesure (physique)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et gestion de données : effectifs, fréquences, moyenne, médiane, étendue, histogrammes pour des classes de même amplitude

# Ce que la notion représente

## La série statistique : des mesures, avec leurs unités

Une **série statistique** est une liste de valeurs recueillies en observant un caractère sur un ensemble d'individus. À l'atelier, on mesure le diamètre de 20 arbres tournés, on relève la force de serrage de 30 brides, on chronomètre 15 cycles d'usinage : ce sont trois séries statistiques. Chaque valeur **porte l'unité de la mesure** : les diamètres en mm (ou en m dans le SI), les forces en N, les durées en s.

Le vocabulaire de base :

- la **population** : l'ensemble étudié (les 20 arbres) ;
- le **caractère** : ce qu'on mesure (le diamètre) ;
- l'**effectif** $n_i$ : le nombre d'individus qui portent la valeur $v_i$ ;
- l'**effectif total** $N$ : la somme de tous les effectifs ;
- la **fréquence** : $f_i = \dfrac{n_i}{N}$, souvent écrite en % — **sans unité**, car c'est un quotient de deux effectifs.

::: facile
Une série : des mesures prises une à une.
Chaque valeur porte son unité (mm, N, s).
L'effectif compte, la fréquence divise.
$n_i$ sur $N$ : la fréquence, sans unité.
Les unités ne se mélangent jamais.
:::

## La moyenne : le centre des valeurs, pondéré par les effectifs

La **moyenne** est la valeur que chacun aurait si le total se répartissait également. Pour des valeurs brutes :

$$\bar{x} = \frac{v_1 + v_2 + \cdots + v_N}{N}$$

Pour des valeurs regroupées avec effectifs (moyenne **pondérée**) :

$$\bar{x} = \frac{n_1 v_1 + n_2 v_2 + \cdots + n_p v_p}{n_1 + n_2 + \cdots + n_p} = \frac{1}{N}\sum_i n_i\,v_i$$

La moyenne porte **l'unité des valeurs** : la moyenne de diamètres en mm est en mm. Attention : une moyenne d'unités différentes n'existe pas — on ne moyenne pas des mm avec des secondes.

::: facile
La moyenne : la somme divisée par l'effectif.
Avec effectifs : somme des $n_i v_i$, divisée par $N$.
Elle porte l'unité des valeurs.
On ne moyenne que des grandeurs de même unité.
C'est le centre d'équilibre de la série.
:::

## La médiane : la valeur du milieu, après tri

La **médiane** est la valeur qui partage la série **ordonnée** en deux moitiés égales : autant de valeurs en dessous, autant au-dessus.

- effectif **impair** $N = 2p+1$ : la médiane est la valeur de rang $p+1$ (la $(N+1)/2$-ième) ;
- effectif **pair** $N = 2p$ : la médiane est la moyenne des valeurs de rangs $p$ et $p+1$.

**Le tri est obligatoire** : la médiane d'une série non triée n'a pas de sens. Contrairement à la moyenne, la médiane ne se calcule pas — elle se **lit** dans la série triée. Elle porte elle aussi l'unité des valeurs.

::: facile
Médiane : d'abord trier, ensuite choisir.
Impair : la valeur du milieu.
Pair : la moyenne des deux centrales.
Autant au-dessus, autant en dessous.
Elle ne se calcule pas, elle se lit.
:::

## L'étendue : la dispersion en un seul nombre

L'**étendue** est l'écart entre la plus grande et la plus petite valeur :

$$e = v_{\max} - v_{\min}$$

Elle porte l'unité des valeurs et mesure la **dispersion** : deux séries peuvent avoir la même moyenne et des étendues très différentes — c'est toute la différence entre une machine bien réglée et une machine qui divague. L'étendue est simple mais fragile : elle ne dépend que de **deux** valeurs (les extrêmes), pas de toutes les autres.

![L'étendue du lot de l'exemple : min 24,88, max 25,12, étendue = 25,12 − 24,88 = 0,24 mm](img/stats-etendue.svg)

# Les formules

## Fréquence : $f_i = \dfrac{n_i}{N}$

**Ce que cela représente.** La fréquence dit quelle **part** de la population porte la valeur $v_i$. Si 7 arbres sur 20 ont un diamètre entre 25,0 et 25,1 mm, la fréquence de cette classe est $7/20 = 0{,}35$. Multipliée par 100, elle donne le pourcentage : 35 %. Une fréquence est toujours comprise entre 0 et 1, et la somme des fréquences vaut exactement 1 — deux contrôles automatiques à faire après chaque tableau.

**D'où elle vient.** C'est une fraction, au sens du ch. 2 : le numérateur compte une partie, le dénominateur compte le tout. Comme les deux sont des effectifs (sans unité), la fréquence est **sans unité** — un nombre pur, le seul indicateur de ce chapitre qui n'en porte pas.

## Moyenne brute : $\bar{x} = \dfrac{v_1 + \cdots + v_N}{N}$

**Ce que cela représente.** On additionne toutes les mesures, on divise par leur nombre. L'opération dit : « si le total était partagé également ». Physiquement, c'est le **centre d'équilibre** : posées sur une règle, les valeurs s'équilibreraient exactement au-dessus de la moyenne.

**D'où elle vient.** Une propriété le prouve : si chaque valeur $v_i = \bar{x} + d_i$ s'écarte de la moyenne d'un écart $d_i$, alors la somme des écarts vaut toujours 0 — les écarts positifs compensent exactement les négatifs. C'est la démonstration du bloc plus bas. La moyenne porte **l'unité des valeurs** : mm, N, s…

## Moyenne pondérée : $\bar{x} = \dfrac{\sum_i n_i\,v_i}{N}$

**Ce que cela représente.** Quand la même valeur apparaît $n_i$ fois, on ne l'additionne pas $n_i$ fois à la main : on la multiplie par son effectif. C'est le même calcul, écrit de façon compacte. **Le poids $n_i$ est sans unité**, donc la moyenne pondérée porte encore l'unité des valeurs $v_i$.

**Variante des classes** : quand les valeurs sont regroupées en classes (histogramme), on prend pour $v_i$ le **centre** de chaque classe. C'est une hypothèse : on suppose que dans chaque classe, les valeurs se répartissent symétriquement autour du centre. Le résultat est alors une estimation, pas la vraie moyenne — c'est le piège n° 4.

## Médiane : se lit dans la série triée

**Ce que cela représente.** La médiane coupe la population en deux : la moitié « petite », la moitié « grande ». Pour $N = 2p+1$ impair, c'est la valeur de rang $p+1$. Pour $N = 2p$ pair, c'est la demi-somme des valeurs de rangs $p$ et $p+1$ : $\mathrm{Me} = \dfrac{v_{(p)} + v_{(p+1)}}{2}$, où $v_{(k)}$ désigne la $k$-ième valeur **de la série triée**.

**D'où elle vient.** Le partage en deux est la définition même. La demi-somme du cas pair est le compromis naturel : toute valeur entre $v_{(p)}$ et $v_{(p+1)}$ partagerait déjà la série en deux, on convient de prendre le milieu des deux. Elle porte l'unité des valeurs.

## Étendue : $e = v_{\max} - v_{\min}$

**Ce que cela représente.** La largeur totale de la série : la distance entre l'extrême haut et l'extrême bas. En contrôle qualité, l'étendue est le premier indicateur de dispersion : un atelier veut une moyenne au réglage visé **et** une étendue petite. Deux machines peuvent afficher la même moyenne — seule l'étendue les départage (exercice 7).

**D'où elle vient.** Une soustraction de deux grandeurs de même unité : le résultat porte la même unité. C'est la règle générale du SI (ch. 1) : on ne soustrait que des grandeurs de même nature, et l'écart garde leur unité.

## Le regard du Système international

Les indicateurs statistiques **héritent** l'unité des mesures : c'est la grande leçon du chapitre. Le SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) repose sur 7 unités de base — mètre (m), kilogramme (kg), seconde (s), ampère (A), kelvin (K), mole (mol), candela (cd) — et toutes les autres unités s'en déduisent : le newton N = kg·m·s⁻², le pascal Pa = N/m² = kg·m⁻¹·s⁻².

| Grandeur mesurée | Unité SI | Unités de base | Moyenne porte | Étendue porte | Fréquence |
|---|---|---|---|---|---|
| diamètre d'un arbre | m (usiné en mm = 10⁻³ m) | m | m (mm) | m (mm) | sans unité |
| force de serrage | N | kg·m·s⁻² | N | N | sans unité |
| durée d'un cycle | s | s | s | s | sans unité |
| masse d'une pièce | kg | kg | kg | kg | sans unité |
| température de four | K (usine en °C) | K | K | K | sans unité |

**Homogénéité des formules.** Chaque formule doit être lisible en unités :

- $\bar{x} = \dfrac{\sum n_i v_i}{N}$ : les $n_i$ sont des nombres purs, donc $\dfrac{\text{mm}}{1} = \text{mm}$ — la moyenne est bien en mm. Si on mesure en mm mais qu'on veut la moyenne en m, on convertit **avant** de calculer : $\bar{x}_{\text{(m)}} = \bar{x}_{\text{(mm)}} \times 10^{-3}$, car $1\ \text{mm} = 10^{-3}\ \text{m}$.
- $e = v_{\max} - v_{\min}$ : mm − mm = mm. Soustraire une durée d'un diamètre est interdit : $3\ \text{s} - 25\ \text{mm}$ ne veut rien dire.
- $f_i = n_i / N$ : effectif ÷ effectif = $1/1$ = nombre pur. C'est pourquoi « 10 % » se convertit en $0{,}1$ sans unité, alors que « 0,24 mm » porte son unité partout.
- Les préfixes SI s'appliquent aux indicateurs comme aux valeurs : une étendue de 0,41 mm, c'est $0{,}41 \times 10^{-3}\ \text{m} = 4{,}1 \times 10^{-4}\ \text{m}$, ou $410\ \mu\text{m}$ (micromètres). Au microscope, on mesure en µm ; au bureau d'études, on parle en mm ; dans le SI, tout se ramène au mètre par une puissance de 10.

![La cote mesurée 25 mm au micromètre devient 0,025 m dans le SI (÷ 1000) ; 1 mm = 10⁻³ m et 1 µm = 10⁻⁶ m = 0,001 mm ; la tolérance ± 0,1 mm vaut ± 100 µm](img/stats-si.svg)

::: facile
Moyenne, médiane, étendue : unité des valeurs.
Fréquence : sans unité, nombre pur.
On ne moyenne que du même : mm avec mm, s avec s.
Convertir avant de calculer, jamais après.
Préfixes SI (Système international) : mm = 10⁻³ m, µm = 10⁻⁶ m.
:::

::: demonstration
**La somme des écarts à la moyenne vaut toujours 0.**

Soit une série de $N$ valeurs $v_1, v_2, \ldots, v_N$ de moyenne $\bar{x}$. Posons, pour chaque rang $i$, l'écart $d_i = v_i - \bar{x}$. Chaque écart porte l'unité des valeurs, et leur somme aussi : elle vaut toujours 0 (0 mm pour des diamètres en mm).

On remplace $v_i$ par $\bar{x} + d_i$ dans la définition de la moyenne :

$$\bar{x} = \frac{1}{N}\sum_{i=1}^{N} v_i = \frac{1}{N}\sum_{i=1}^{N} (\bar{x} + d_i)$$

On développe la somme terme à terme (distributivité, ch. 5) :

$$\frac{1}{N}\sum_{i=1}^{N} (\bar{x} + d_i) = \frac{1}{N}\left(\underbrace{\bar{x} + \cdots + \bar{x}}_{N \text{ fois}} + \sum_{i=1}^{N} d_i\right) = \frac{1}{N}\left(N\,\bar{x} + \sum_{i=1}^{N} d_i\right)$$

Or $\dfrac{1}{N} \times N\,\bar{x} = \bar{x}$, donc l'égalité $\bar{x} = \bar{x} + \dfrac{1}{N}\sum d_i$ impose :

$$\frac{1}{N}\sum_{i=1}^{N} d_i = 0 \quad\text{donc}\quad \sum_{i=1}^{N} d_i = 0$$

**Interprétation.** Les valeurs au-dessus de la moyenne « doivent » exactement ce que les valeurs en dessous « avancent » : les écarts positifs et négatifs s'équilibrent. C'est pourquoi la moyenne est le centre d'équilibre de la série — et c'est ce qui la distingue de la médiane, qui équilibre des **effectifs** (autant de valeurs de chaque côté), pas des écarts.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ch. 2 · Fractions<br/>n_i / N = fréquence"] --> B["Ch. 8 · Statistiques<br/>moyenne · médiane · étendue"]
    B --> C["Ch. 9 · Probabilités<br/>fluctuation d'échantillon"]
    B --> D["2de · Écart-type<br/>dispersion fine"]
    D --> E["Physique · Incertitudes<br/>mesure et tolérances"]
    B --> F["Ch. 7 · Fonctions affines<br/>lecture graphique des séries"]
```

La fréquence du ch. 2 devient l'outil du ch. 8 : $n_i/N$ décrit la part de la population qui porte chaque valeur. La moyenne et l'étendue préparent le terrain du ch. 9 : quand on tire un échantillon au hasard, sa moyenne **fluctue** autour de la moyenne de la population — c'est la porte d'entrée des probabilités. Et la lecture d'histogramme réutilise les fonctions affines du ch. 7 : une échelle graduée, c'est une relation affine entre la grandeur et sa position sur le papier.

# Exemple travaillé

**Situation.** Au tour, on usine un lot de 20 arbres dont le diamètre doit être $25{,}00\ \text{mm}$, tolérance $[24{,}9\ ;\ 25{,}1]\ \text{mm}$. Le micromètre donne les 20 cotes suivantes (en mm) — pour l'automate, cette cote n'est acquise que par un capteur : [chaîne d'information](../technologie-3eme/03-chaine-information.md) :

```
24,92  25,05  24,98  25,10  25,00  24,88  25,02  24,95  25,08  24,99
25,01  24,91  25,06  25,03  24,97  25,12  25,00  24,94  25,09  24,96
```

On veut : la moyenne, la médiane, l'étendue, le tableau des classes de largeur 0,1 mm, et la fréquence des pièces hors tolérance.

## Étape 1 — La moyenne, somme divisée par 20

On additionne les 20 cotes en quatre paquets de 5 (unité mm partout) :

$$24{,}92 + 25{,}05 + 24{,}98 + 25{,}10 + 25{,}00 = 125{,}05$$

$$24{,}88 + 25{,}02 + 24{,}95 + 25{,}08 + 24{,}99 = 124{,}92$$

$$25{,}01 + 24{,}91 + 25{,}06 + 25{,}03 + 24{,}97 = 124{,}98$$

$$25{,}12 + 25{,}00 + 24{,}94 + 25{,}09 + 24{,}96 = 125{,}11$$

Somme des quatre paquets :

$$125{,}05 + 124{,}92 + 124{,}98 + 125{,}11 = 500{,}06\ \text{mm}$$

Moyenne :

$$\bar{x} = \frac{500{,}06}{20} = 25{,}003\ \text{mm}$$

Détail de la division niveau 5e : diviser par 20, c'est diviser par 2 puis par 10, donc $500{,}06 \div 2 = 250{,}03$, puis $250{,}03 \div 10 = 25{,}003$. Aucun arrondi : la cote moyenne est 25,003 mm, à 3 décimales exactement.

## Étape 2 — La médiane, après tri

On ordonne les 20 valeurs (20 = 2×10, effectif **pair**, $p = 10$) :

```
24,88  24,91  24,92  24,94  24,95  24,96  24,97  24,98  24,99  25,00
25,00  25,01  25,02  25,03  25,05  25,06  25,08  25,09  25,10  25,12
```

Les rangs centraux sont 10 et 11 : $v_{(10)} = 25{,}00$ et $v_{(11)} = 25{,}00$.

$$\mathrm{Me} = \frac{25{,}00 + 25{,}00}{2} = 25{,}00\ \text{mm}$$

Neuf valeurs sont plus petites que 25,00, neuf sont plus grandes et deux lui sont égales : le partage est vérifié.

## Étape 3 — L'étendue

$$e = v_{\max} - v_{\min} = 25{,}12 - 24{,}88 = 0{,}24\ \text{mm}$$

En unités SI : $0{,}24\ \text{mm} = 0{,}24 \times 10^{-3}\ \text{m} = 2{,}4 \times 10^{-4}\ \text{m} = 240\ \mu\text{m}$.

## Étape 4 — Le tableau des classes de largeur 0,1 mm

| Classe (mm) | Centre (mm) | Effectif | Fréquence |
|---|---|---|---|
| $[24{,}8\ ;\ 24{,}9[$ | 24,85 | 1 | $1/20 = 0{,}05$ |
| $[24{,}9\ ;\ 25{,}0[$ | 24,95 | 8 | $8/20 = 0{,}40$ |
| $[25{,}0\ ;\ 25{,}1[$ | 25,05 | 9 | $9/20 = 0{,}45$ |
| $[25{,}1\ ;\ 25{,}2[$ | 25,15 | 2 | $2/20 = 0{,}10$ |
| $[25{,}2\ ;\ 25{,}3[$ | 25,25 | 0 | $0/20 = 0$ |

Contrôles : effectifs $1+8+9+2+0 = 20$ ✓ ; fréquences $0{,}05+0{,}40+0{,}45+0{,}10+0 = 1$ ✓.

```python run
cotes = [24.92,25.05,24.98,25.10,25.00,24.88,25.02,24.95,25.08,24.99,
         25.01,24.91,25.06,25.03,24.97,25.12,25.00,24.94,25.09,24.96]
N = len(cotes)
somme = sum(cotes)
moyenne = somme / N
triees = sorted(cotes)
mediane = (triees[9] + triees[10]) / 2      # rangs 10 et 11 (pair)
etendue = max(cotes) - min(cotes)
hors_tol = [c for c in cotes if c < 24.9 or c > 25.1]
print("N =", N)
print("somme =", somme, "mm")
print("moyenne =", moyenne, "mm")
print("v(10) =", triees[9], " v(11) =", triees[10], "-> mediane =", mediane, "mm")
print("etendue =", etendue, "mm =", etendue*1e-3, "m")
print("hors tolerance :", hors_tol, "->", len(hors_tol), "/", N, "=", len(hors_tol)/N)
```

## Étape 5 — Lecture et décision

Hors tolérance : les cotes 24,88 (classe $[24{,}8\ ;\ 24{,}9[$) et 25,12 (classe $[25{,}1\ ;\ 25{,}2[$), soit :

$$f = \frac{2}{20} = 0{,}10 = 10\ \%$$

**Sur le graphe.** L'histogramme ci-dessous montre un tas centré sur les classes $[24{,}9\ ;\ 25{,}1[$ (17 pièces sur 20, soit 85 %) et deux classes extrêmes à 1 et 2 pièces : la production est bien réglée au centre, mais deux pièces dépassent la tolérance. La médiane (25,00) et la moyenne (25,003) sont presque confondues — signe d'une série à peu près symétrique.

![Effectifs par classe de 0,1 mm](img/stats-barres.svg)

**Sur le graphe.** La ligne des 20 valeurs triées place la médiane au milieu exact : les 10 valeurs à gauche de la ligne médiane, les 10 à droite. Les deux cotes hors tolérance sont les extrêmes, seules responsables de l'étendue de 0,24 mm.

![Les 20 cotes triées et la médiane](img/stats-mediane.svg)

**Décision.** 10 % de hors-tolérance, c'est trop pour une livraison : la moyenne est déjà bonne (25,003 ≈ 25,00), donc on ne déplace pas le réglage — on travaille la **dispersion**, c'est-à-dire l'étendue. C'est l'objet de l'exercice 7 et, plus tard, de l'écart-type en 2de.

# Pièges classiques

> **Piège 1 — Oublier de trier avant la médiane.** La médiane se lit dans la série **ordonnée**. Sur les 20 cotes dans l'ordre du micromètre, prenons seulement les cinq premières : 24,92 ; 25,05 ; 24,98 ; 25,10 ; 25,00. La valeur du milieu de la liste est 24,98, mais ce n'est **pas** la médiane. Après tri (24,92 ; 24,98 ; 25,00 ; 25,05 ; 25,10), on lit 25,00. Toujours trier, jamais deviner. **Détection :** trier la série avant de lire la médiane, puis compter les valeurs de part et d'autre.

> **Piège 2 — Confondre moyenne et médiane.** Ce sont deux centres différents. La moyenne équilibre les **écarts** (leur somme y vaut 0), la médiane équilibre les **effectifs** (autant de valeurs de chaque côté). Un seul salaire très élevé tire la moyenne vers le haut sans bouger la médiane : sur la série 24,88…25,12, remplacer une cote de 25,00 par 27,00 ferait passer la moyenne de 25,003 à $502{,}06/20 = 25{,}103$, mais la médiane ne bougerait presque pas : de 25,00 à $(25{,}00+25{,}01)/2 = 25{,}005$ **Détection :** la moyenne annule les écarts (somme nulle) ; la médiane équilibre les effectifs (moitié de chaque côté).

> **Piège 3 — Moyenner des unités différentes.** On ne moyenne pas des mm avec des secondes : la moyenne n'existe que pour des grandeurs de même nature. Et si une cote arrive en m et les autres en mm, on convertit **toutes** les valeurs dans la même unité avant tout calcul — jamais après, sous peine de multiplier les erreurs **Détection :** on ne moyenne que des grandeurs de même nature, converties dans la même unité avant le calcul.

> **Piège 4 — Prendre la moyenne par classes pour une moyenne exacte.** Avec des classes, on calcule avec les **centres** : le résultat est une estimation. Si les valeurs se tassent vers le bas de chaque classe, la vraie moyenne est plus petite que l'estimation. C'est le prix du regroupement : on gagne la lisibilité de l'histogramme, on perd la valeur exacte **Détection :** avec des classes, on calcule avec les centres : c'est une estimation de la moyenne, pas la moyenne exacte.

> **Piège 5 — Écrire 10 % sans savoir ce que ça veut dire.** 10 % = $10/100 = 0{,}10$ : c'est une fréquence, nombre sans unité, et non une longueur. Dire « une étendue de 10 % » n'a pas de sens si on ne précise pas **de quoi** : 10 % de la cible ? de la valeur max ? Une fréquence se rapporte toujours à des effectifs ; une étendue porte toujours l'unité des valeurs **Détection :** un pourcentage est une fréquence sans unité ; il faut toujours dire « 10 % de quoi ».

# Exercices corrigés

Sept exercices, de la difficulté ×1 (lecture directe) à ×5 (démonstration et généralisation). Chaque solution détaille les calculs ligne par ligne, au niveau de la classe précédente, et chaque exercice se termine par un bloc de démonstration symbolique : les mêmes calculs, écrits avec des lettres, valent pour toutes les séries. Vérifiez chaque résultat au `python run` fourni, et contrôlez vos unités à chaque ligne.

## Exercice 1 (×1) — Moyenne et étendue d'un petit lot

Un contrôleur mesure le diamètre de 5 axes (en mm) : 24,96 ; 24,98 ; 25,00 ; 25,02 ; 25,04.

**a)** Calculer la moyenne. **b)** Calculer l'étendue. **c)** La cible est 25,00 mm avec tolérance $[24{,}9\ ;\ 25{,}1]\ \text{mm}$ : le lot est-il conforme ?

**Solution.**

**a)** On additionne les 5 valeurs, puis on divise par 5 :

$$24{,}96 + 24{,}98 + 25{,}00 + 25{,}02 + 25{,}04 = 125{,}00\ \text{mm}$$

$$\bar{x} = \frac{125{,}00}{5} = 25{,}00\ \text{mm}$$

Astuce de lecture : la série est symétrique autour de 25,00 (±0,04 ; ±0,02 ; 0), donc la moyenne tombe dessus — le calcul le confirme.

**b)** Étendue : la plus grande moins la plus petite :

$$e = 25{,}04 - 24{,}96 = 0{,}08\ \text{mm}$$

En unités SI : $0{,}08\ \text{mm} = 8 \times 10^{-5}\ \text{m} = 80\ \mu\text{m}$.

**c)** Toutes les valeurs sont entre 24,96 et 25,04, donc entre 24,9 et 25,1 : le lot est **conforme**, et l'étendue (0,08 mm) tient à l'intérieur de la tolérance (0,2 mm).

![Les 5 cotes 24,96 ; 24,98 ; 25,00 ; 25,02 ; 25,04 et leur moyenne = 25,00 mm](img/stats-ex1.svg)

```python run
cotes = [24.96, 24.98, 25.00, 25.02, 25.04]
moyenne = sum(cotes) / len(cotes)
etendue = max(cotes) - min(cotes)
print("moyenne =", moyenne, "mm ; etendue =", etendue, "mm =", etendue*1000, "um")
```

::: demonstration
**Pourquoi la symétrie donne la moyenne.** Soit $c$ la valeur centrale et des valeurs $c - 2d$, $c - d$, $c$, $c + d$, $c + 2d$. Leur somme :

$$(c - 2d) + (c - d) + c + (c + d) + (c + 2d) = 5c + (-2d - d + 0 + d + 2d) = 5c + 0 = 5c$$

donc la moyenne vaut $5c/5 = c$. Les écarts $-2d, -d, 0, d, 2d$ se compensent deux à deux : c'est la démonstration de la somme des écarts nulle, visible sur un cas particulier. **Unités** : $c$ et $d$ portent l'unité des valeurs (mm), la moyenne aussi ; la somme des coefficients $-2-1+0+1+2 = 0$ est sans unité.
:::

## Exercice 2 (×1) — Effectifs et fréquences d'un tableau

Sur 40 rondelles, on relève les épaisseurs (en mm) :

| Épaisseur (mm) | 2,40 | 2,42 | 2,44 | 2,46 | 2,48 |
|---|---|---|---|---|---|
| Effectif | 6 | 10 | 12 | 8 | 4 |

**a)** Vérifier l'effectif total. **b)** Compléter les fréquences. **c)** Quelle est l'épaisseur **modale** (celle du plus grand effectif) ? **d)** Quelle fréquence d'épaisseurs vaut au moins 2,44 mm ?

**Solution.**

**a)** $6 + 10 + 12 + 8 + 4 = 40$ ✓.

**b)** Chaque fréquence est l'effectif divisé par 40 :

$$f_1 = \dfrac{6}{40} = 0{,}15 \quad f_2 = \dfrac{10}{40} = 0{,}25 \quad f_3 = \dfrac{12}{40} = 0{,}30 \quad f_4 = \dfrac{8}{40} = 0{,}20 \quad f_5 = \dfrac{4}{40} = 0{,}10$$

Contrôle : $0{,}15 + 0{,}25 + 0{,}30 + 0{,}20 + 0{,}10 = 1$ ✓. En pourcentage : 15 %, 25 %, 30 %, 20 %, 10 %.

**c)** Le plus grand effectif est 12, pour 2,44 mm : l'épaisseur modale est **2,44 mm**. Le mode est une valeur (mm), pas une fréquence.

**d)** Fréquence des épaisseurs $\geq 2{,}44\ \text{mm}$ : effectifs $12 + 8 + 4 = 24$, donc

$$f = \dfrac{24}{40} = 0{,}60 = 60\ \%$$

```python run
effectifs = [6, 10, 12, 8, 4]
N = sum(effectifs)
freqs = [n / N for n in effectifs]
print("N =", N)
print("frequences :", [round(f, 2) for f in freqs], "somme =", sum(freqs))
print("mode :", [2.40, 2.42, 2.44, 2.46, 2.48][effectifs.index(max(effectifs))], "mm")
print("au moins 2,44 :", (12 + 8 + 4) / N)
```

::: demonstration
**La somme des fréquences vaut 1.** Avec $p$ valeurs et effectifs $n_1, \ldots, n_p$ :

$$\sum_{i=1}^{p} f_i = \sum_{i=1}^{p} \frac{n_i}{N} = \frac{n_1 + n_2 + \cdots + n_p}{N} = \frac{N}{N} = 1$$

La clé est la propriété $\dfrac{a}{c} + \dfrac{b}{c} = \dfrac{a+b}{c}$ (même dénominateur, ch. 2), appliquée $p$ fois. **Unités** : les $n_i$ sont sans unité, donc $f_i$ aussi — c'est ce qui autorise les pourcentages.
:::

## Exercice 3 (×2) — Moyenne pondérée d'un carnet de notes

Un professeur calcule la moyenne d'un élève avec les coefficients du carnet :

| Évaluation | Note | Coefficient |
|---|---|---|
| Devoir surveillé | 14 | 3 |
| Interrogations | 12 | 2 |
| Travail en classe | 16 | 1 |

**a)** Calculer la moyenne pondérée. **b)** Le professeur avait d'abord fait la moyenne **simple** des trois notes : que trouvait-il, et pourquoi le résultat diffère-t-il ? **c)** Quelle note au devoir aurait-il fallu pour une moyenne pondérée de 15 ?

**Solution.**

**a)** Moyenne pondérée : chaque note multipliée par son coefficient, somme divisée par la somme des coefficients :

$$\bar{x} = \frac{14 \times 3 + 12 \times 2 + 16 \times 1}{3 + 2 + 1} = \frac{42 + 24 + 16}{6} = \frac{82}{6}$$

$$\bar{x} = \dfrac{82}{6} = \dfrac{41}{3} \approx 13{,}67$$

Fraction exacte : $41/3$. Le quotient $82/6$ se simplifie par 2 (ch. 2) en $41/3$, qui n'est pas décimal : on donne la valeur exacte en fraction et, si besoin, une valeur approchée 13,67 — **annoncée comme approchée**.

**b)** Moyenne simple : $(14 + 12 + 16)/3 = 42/3 = 14$. Elle diffère de $41/3 \approx 13{,}67$ car la note 14 pèse 3 fois, la note 16 ne pèse qu'une fois : les coefficients changent le centre d'équilibre.

**c)** On cherche la note $n$ telle que :

$$\frac{3n + 12 \times 2 + 16 \times 1}{6} = 15 \iff \frac{3n + 40}{6} = 15$$

On multiplie les deux membres par 6 (équation du ch. 6) :

$$3n + 40 = 90 \iff 3n = 50 \iff n = \dfrac{50}{3} \approx 16{,}67$$

Il aurait fallu environ 16,67 au devoir. Avec des notes entières, 16 ne suffit pas et 17 donne un peu plus que 15 : $(51 + 40)/6 \approx 15{,}17$.

```python run
notes = [14, 12, 16]
coef = [3, 2, 1]
moy_ponderee = sum(n * c for n, c in zip(notes, coef)) / sum(coef)
moy_simple = sum(notes) / len(notes)
print("moyenne ponderee = 82/6 = 41/3 =", 82/6)
print("moyenne simple =", moy_simple)
print("note necessaire pour 15 : (15*6 - 40)/3 =", (15*6 - 40)/3)
```

::: demonstration
**De la moyenne pondérée à la moyenne simple.** Si tous les effectifs sont **égaux**, $n_i = k$ pour chaque valeur :

$$\bar{x} = \frac{\sum_i n_i v_i}{N} = \frac{k\,(v_1 + v_2 + \cdots + v_p)}{kp} = \frac{k\,(v_1 + \cdots + v_p)}{k\,p} = \frac{v_1 + \cdots + v_p}{p}$$

On simplifie par $k$ (facteur commun, ch. 2) : les coefficients égaux « disparaissent ». **Unités** : $k$ est un nombre pur, $v_i$ porte l'unité ; le facteur $k$ se simplifie, la moyenne garde l'unité des $v_i$. La moyenne simple n'est que le cas particulier des coefficients égaux.
:::

## Exercice 4 (×2) — Médiane d'une série paire

Un laboratoire chronomètre 8 cycles d'un même usinage (en s) : 12,4 ; 11,8 ; 12,9 ; 12,1 ; 12,6 ; 11,5 ; 12,2 ; 12,8.

**a)** Trier la série. **b)** Calculer la médiane. **c)** Calculer la moyenne et comparer : laquelle est la plus petite ici ? **d)** On refait un cycle en 45,0 s (arrêt machine) : recalculer les deux, sans refaire tout le tri de tête.

**Solution.**

**a)** Série triée (8 = 2×4, $p = 4$) :

```
11,5  11,8  12,1  12,2  12,4  12,6  12,8  12,9
```

**b)** Rangs centraux 4 et 5 : $v_{(4)} = 12{,}2$ et $v_{(5)} = 12{,}4$, donc

$$\mathrm{Me} = \dfrac{12{,}2 + 12{,}4}{2} = \dfrac{24{,}6}{2} = 12{,}3\ \text{s}$$

**c)** Moyenne : la somme vaut $11{,}5 + 11{,}8 + 12{,}1 + 12{,}2 + 12{,}4 + 12{,}6 + 12{,}8 + 12{,}9 = 98{,}3\ \text{s}$, donc

$$\bar{x} = \dfrac{98{,}3}{8} = 12{,}2875\ \text{s}$$

Division posée : $98{,}3/8 = 983{,}2/80 = 12{,}2875$ (exact, pas d'arrondi). Ici $\bar{x} = 12{,}2875 < \mathrm{Me} = 12{,}3$ : la moyenne est la plus petite, tirée vers le bas par les deux cycles rapides (11,5 et 11,8).

**d)** Avec le cycle à 45,0 s, la série triée devient 11,5 … 12,9 puis 45,0 (la série a maintenant 9 valeurs). Effectif impair $N = 9$, $p = 4$ : la médiane est la valeur de rang $p + 1 = 5$, soit **12,4 s** au lieu de 12,3 s : elle bouge à peine. La moyenne, elle, saute :

$$\bar{x} = \dfrac{98{,}3 + 45{,}0}{9} = \dfrac{143{,}3}{9} = 15{,}92\text{…} \approx 15{,}9\ \text{s}$$

Valeur exacte : $143{,}3/9\ \text{s}$ — fraction non décimale, on garde $143{,}3/9$ et on annonce l'approchée 15,92. **Conclusion** : la médiane résiste aux valeurs extrêmes, la moyenne non.

```python run
cycles = [12.4, 11.8, 12.9, 12.1, 12.6, 11.5, 12.2, 12.8]
t = sorted(cycles)
print("triee :", t)
print("mediane =", (t[3] + t[4]) / 2, "s ; moyenne =", sum(t) / 8, "s")
t2 = sorted(cycles + [45.0])
print("avec 45,0 : mediane (rang 5) =", t2[4], "s ; moyenne =", sum(t2) / 9)
```

::: demonstration
**Ajouter une valeur extrême : qui bouge, qui ne bouge pas.** Soit une série triée de $N = 2p$ valeurs de médiane $\mathrm{Me}$. On ajoute une valeur $M$ **plus grande que toutes les autres**.

**Médiane.** Avant l'ajout, $\mathrm{Me} = \dfrac{v_{(p)} + v_{(p+1)}}{2}$. La nouvelle série a $2p + 1$ valeurs, et $M$ occupe le dernier rang. Les rangs 1 à $2p$ ne changent pas, donc $\mathrm{Me}' = v_{(p+1)}$. La médiane avance au plus d'un demi-écart entre les deux valeurs centrales, **quelle que soit la valeur de $M$**. Dans l'exercice, elle passe de 12,3 s à 12,4 s, que l'arrêt dure 45 s ou 450 s.

**Moyenne.** Avec $S = \sum v_i$ l'ancienne somme :

$$\bar{x}' = \frac{S + M}{N + 1}$$

Comme $M > \max v_i \geq \bar{x}$, on a $S + M > S + \bar{x} = N\,\bar{x} + \bar{x} = (N+1)\,\bar{x}$ (en utilisant $S = N\,\bar{x}$), donc $\bar{x}' > \bar{x}$ : la moyenne **monte** dès qu'on ajoute une valeur au-dessus de la moyenne. **Unités** : $S$, $M$, $\bar{x}$ portent l'unité des valeurs (s) ; $N$ est sans unité.
:::
## Exercice 5 (×3) — Médiane d'une série paire, puis moyenne par classes

**a)** Un contrôleur relève 8 diamètres (en mm), déjà triés : 24,88 ; 24,92 ; 24,95 ; 24,98 ; 25,02 ; 25,05 ; 25,08 ; 25,12. Calculer la médiane.

**b)** Sur un lot de 60 pièces, les diamètres sont regroupés en classes de 0,05 mm :

| Classe (mm) | $[24{,}85 ; 24{,}90[$ | $[24{,}90 ; 24{,}95[$ | $[24{,}95 ; 25{,}00[$ | $[25{,}00 ; 25{,}05[$ | $[25{,}05 ; 25{,}10[$ | $[25{,}10 ; 25{,}15[$ |
|---|---|---|---|---|---|---|
| Effectif | 4 | 9 | 14 | 18 | 10 | 5 |

Calculer la moyenne par classes (on prend le centre de chaque classe). Quelle hypothèse fait-on ?

**Solution.**

**a)** Effectif pair $N = 8 = 2 \times 4$ : les rangs centraux sont 4 et 5, soit $v_{(4)} = 24{,}98$ et $v_{(5)} = 25{,}02$ :

$$\mathrm{Me} = \frac{24{,}98 + 25{,}02}{2} = \frac{50{,}00}{2} = 25{,}00\ \text{mm}$$

![Les 8 cotes triées : médiane = (24,98 + 25,02) / 2 = 25,00 mm, 4 valeurs de chaque côté](img/stats-ex4.svg)

**b)** Les centres des classes sont 24,875 ; 24,925 ; 24,975 ; 25,025 ; 25,075 ; 25,125 mm. Contrôle des effectifs : $4+9+14+18+10+5 = 60$ ✓. Moyenne pondérée :

$$\bar{x} = \frac{4 \times 24{,}875 + 9 \times 24{,}925 + 14 \times 24{,}975 + 18 \times 25{,}025 + 10 \times 25{,}075 + 5 \times 25{,}125}{60}$$

Le numérateur vaut $99{,}50 + 224{,}325 + 349{,}65 + 450{,}45 + 250{,}75 + 125{,}625 = 1500{,}30$, donc

$$\bar{x} = \frac{1500{,}30}{60} = 25{,}005\ \text{mm}$$

**Hypothèse** : dans chaque classe, les valeurs se répartissent symétriquement autour du centre — le résultat est une **estimation** (piège 4), pas la moyenne exacte.

```python run
d8 = [24.88, 24.92, 24.95, 24.98, 25.02, 25.05, 25.08, 25.12]
print("médiane =", (d8[3] + d8[4]) / 2, "mm")
centres = [24.875, 24.925, 24.975, 25.025, 25.075, 25.125]
eff = [4, 9, 14, 18, 10, 5]
c1 = sum(n*c for n, c in zip(eff, centres)) / sum(eff)   # chemin 1 : pondéré
liste = [c for c, n in zip(centres, eff) for _ in range(n)]
c2 = sum(liste) / len(liste)                             # chemin 2 : liste déroulée
print("moyenne par classes : chemin 1 =", c1, "| chemin 2 =", c2, "mm")
```

![Histogramme des 60 pièces par classes de 0,05 mm : effectifs 4, 9, 14, 18, 10, 5 ; moyenne estimée 25,005 mm](img/stats-ex5.svg)

::: demonstration

**Moyenne pondérée, forme littérale.** Avec $p$ classes de centres $c_i$ et d'effectifs $n_i$, d'effectif total $N = \sum n_i$ :

$$\bar{x} = \frac{\sum_i n_i c_i}{N}$$

C'est la définition même de la moyenne pondérée : chaque centre est compté $n_i$ fois. Si tous les $n_i$ étaient égaux à $k$, on retomberait sur la moyenne simple $\bar{x} = \frac{1}{p}\sum c_i$ après simplification par $k$ (chapitre 2). **Unités** : les $n_i$ sont sans unité, les $c_i$ portent l'unité des valeurs (mm), donc $\bar{x}$ est en mm.

:::

## Exercice 6 (×4) — Contrôle qualité d'un lot de 24 pièces (exercice pivot : contrôle)

**Énoncé.** On contrôle 24 arbres tournés dont le diamètre doit rester dans la tolérance $[24{,}9\ ;\ 25{,}1]\ \text{mm}$. Les cotes relevées (en mm) sont :

```
24,92  24,95  24,98  25,00  25,01  24,97  25,03  24,99  25,05  24,94
25,02  24,96  25,00  24,98  25,04  24,91  25,06  24,99  25,01  24,95
25,00  24,86  24,88  25,13
```

**a)** Combien de pièces sont hors tolérance, et à quelle fréquence ? **b)** Calculer la moyenne, la médiane et l'étendue du lot. **c)** Décision : le lot est-il livrable ? (la décision livrable / non livrable se prend contre les exigences chiffrées du [CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md))

**Solution.**

**a)** On teste chaque cote contre $[24{,}9\ ;\ 25{,}1]$ : trois cotes sont hors — 24,86 (< 24,9), 24,88 (< 24,9) et 25,13 (> 25,1). Les 21 autres sont conformes. Fréquence hors tolérance :

$$f = \frac{3}{24} = \frac{1}{8} = 0{,}125 = 12{,}5\ \%$$

**b)** Somme des 24 cotes : $599{,}63\ \text{mm}$. Moyenne :

$$\bar{x} = \frac{599{,}63}{24} = 24{,}9845833... \approx 24{,}985\ \text{mm}$$

(valeur exacte $599{,}63/24$, approchée annoncée 24,985 mm). Médiane : effectif pair $N = 24$, rangs 12 et 13 de la série triée, tous deux 24,99 :

$$\mathrm{Me} = \frac{24{,}99 + 24{,}99}{2} = 24{,}99\ \text{mm}$$

Étendue : $e = 25{,}13 - 24{,}86 = 0{,}27\ \text{mm}$.

**c)** Décision : 12,5 % de hors-tolérance, c'est trop pour une livraison. La moyenne (24,985) et la médiane (24,99) sont proches de la cible 25,00 : le centrage est bon. C'est la **dispersion** qui est en cause — l'étendue 0,27 mm dépasse la largeur de tolérance 0,2 mm. **Le lot n'est pas livrable en l'état** : on cherche d'où vient la dispersion (usure de l'outil, jeu, fixation), puis on contrôle le prochain lot.

```python run
cotes = [24.92,24.95,24.98,25.00,25.01,24.97,25.03,24.99,25.05,24.94,
         25.02,24.96,25.00,24.98,25.04,24.91,25.06,24.99,25.01,24.95,
         25.00,24.86,24.88,25.13]
N = len(cotes)
hors = [c for c in cotes if c < 24.9 or c > 25.1]
print("N =", N, "| hors tolérance :", hors, "->", len(hors), "/", N, "=", len(hors)/N*100, "%")
print("somme =", round(sum(cotes), 2), "mm | moyenne chemin 1 =", sum(cotes)/N)
print("moyenne chemin 2 (origine 25,00) =", 25.0 + sum(c-25.0 for c in cotes)/N, "mm")
t = sorted(cotes)
print("médiane (rangs 12 et 13) =", (t[11]+t[12])/2, "mm | étendue =", round(max(cotes)-min(cotes), 2), "mm")
```

![Contrôle qualité : zone verte de tolérance 24,9 à 25,1 mm, 21 pièces conformes, 3 hors tolérance sur 24 : fréquence 3/24 = 12,5 %](img/stats-ex6.svg)

::: demonstration

**Fréquence d'un caractère dans une population.** Soit une population de $N$ individus, dont $n$ portent un caractère donné (ici : hors tolérance). La **fréquence** observée est :

$$f = \frac{n}{N}$$

C'est un nombre sans unité, compris entre 0 et 1, que l'on peut écrire en pourcentage ($f \times 100\ \%$). **Analyse d'unités** : $n$ et $N$ sont des effectifs (sans unité), donc $f$ aussi — contrairement à la moyenne ou à l'étendue, qui portent l'unité des valeurs (mm).

:::

## Exercice 7 (×5) — Deux machines, même moyenne (synthèse)

Deux tours usinent le même arbre (cible 25,00 mm). On relève 10 cotes sur chaque machine (en mm) :

- machine A : 24,97 ; 24,98 ; 24,99 ; 25,00 ; 25,01 ; 25,02 ; 25,03 ; 24,99 ; 25,01 ; 25,00
- machine B : 24,82 ; 25,18 ; 24,95 ; 25,05 ; 24,90 ; 25,10 ; 25,00 ; 24,85 ; 25,15 ; 25,00

**a)** Calculer la moyenne et l'étendue de chaque machine. **b)** Quelle machine préférez-vous pour la production, et pourquoi la moyenne seule ne suffit-elle pas ? **c)** Généralisation en lettres : montrer que si deux séries de même effectif $N$ ont la même somme $S$, elles ont la même moyenne ; et que l'étendue, elle, ne dépend que des deux valeurs extrêmes.

**Solution.**

**a)** Machine A : somme $S_A = 250{,}00$ mm, donc $\bar{x}_A = 250{,}00/10 = 25{,}00$ mm ; étendue $e_A = 25{,}03 - 24{,}97 = 0{,}06$ mm. Machine B : somme $S_B = 250{,}00$ mm, donc $\bar{x}_B = 25{,}00$ mm ; étendue $e_B = 25{,}18 - 24{,}82 = 0{,}36$ mm.

```python run
A = [24.97, 24.98, 24.99, 25.00, 25.01, 25.02, 25.03, 24.99, 25.01, 25.00]
B = [24.82, 25.18, 24.95, 25.05, 24.90, 25.10, 25.00, 24.85, 25.15, 25.00]
for nom, s in (("A", A), ("B", B)):
    m1 = sum(s) / len(s)                                   # chemin 1 : somme / N
    m2 = 25.00 + sum(v - 25.00 for v in s) / len(s)        # chemin 2 : origine décalée
    print("machine", nom, "| somme =", round(sum(s), 2), "mm | moyenne ch1 =", m1,
          "| ch2 =", m2, "| étendue =", round(max(s) - min(s), 2), "mm")
```

![Deux machines, même moyenne 25,00 mm, mais dispersions différentes : machine A étendue 0,06 mm, machine B étendue 0,36 mm](img/stats-ex7.svg)

**b)** Les deux machines ont la **même moyenne** 25,00 mm, mais la machine A groupe ses cotes dans 0,06 mm autour de la cible, quand la B disperse sur 0,36 mm — certaines pièces B (24,82 ; 25,18) seront hors tolérance. **On choisit la machine A** : la moyenne dit où est le centre, l'étendue dit si la production est régulière. La moyenne seule ne suffit pas.

::: demonstration

**Même somme, même moyenne ; étendue et extrêmes.** Soient deux séries de même effectif $N$, de sommes $S$ et $S'$. Si $S = S'$, alors

$$\bar{x} = \frac{S}{N} = \frac{S'}{N} = \bar{x}'$$

: la moyenne ne dépend de la série que par sa **somme** — la répartition interne des valeurs ne change pas la moyenne. En revanche l'étendue $e = v_{\max} - v_{\min}$ ne fait intervenir que les deux valeurs extrêmes : deux séries de même moyenne peuvent avoir des étendues arbitrairement différentes. **Unités** : $S$ porte l'unité des valeurs (mm), $N$ est sans unité, donc $\bar{x}$ est en mm ; $e$ aussi. **Interprétation** : la moyenne décrit le centrage, l'étendue (ou mieux, plus tard, l'écart-type) décrit la dispersion — il faut les deux pour juger une production.

:::

# Ce qu'il faut retenir

- Une **série statistique** porte des valeurs **avec leur unité** (mm, N, s…) ; effectif $n_i$, effectif total $N$, fréquence $f_i = n_i/N$ (sans unité, somme des fréquences = 1).
- **Moyenne** $\bar{x} = \frac{1}{N}\sum n_i v_i$ : centre d'équilibre (somme des écarts nulle), unité des valeurs.
- **Médiane** : valeur du milieu de la série **triée** (impair : rang $(N+1)/2$ ; pair : demi-somme des deux centrales) ; résistante aux valeurs extrêmes.
- **Étendue** $e = v_{\max} - v_{\min}$ : dispersion en un seul nombre, mais fragile (deux valeurs seulement).
- Moyenne et médiane peuvent différer ; la moyenne seule ne juge pas une production (exercice 7).
- Toujours **trier avant la médiane**, convertir dans la même unité avant de calculer, et contrôler (somme des effectifs = $N$, somme des fréquences = 1).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Où |
|---|---|---|
| Fréquence d'une valeur | $f_i = n_i / N$ (sans unité) | Les formules ; ex. 2 |
| Moyenne (brute ou pondérée) | $\bar{x} = \frac{1}{N}\sum n_i v_i$ | Exemple travaillé ; ex. 3, 5 |
| Médiane (impair / pair) | rang $(N+1)/2$ ; $\frac{v_{(p)} + v_{(p+1)}}{2}$ | Exemple ; ex. 4, 5 |
| Étendue | $e = v_{\max} - v_{\min}$ | Exemple ; ex. 1, 7 |
| Fréquence hors tolérance | $f = n_{\text{hors}} / N$ | Ex. 6 (pivot) |
| Comparer deux productions | moyenne **et** étendue des deux séries | Ex. 7 |
| Convertir une unité SI | mm = 10⁻³ m, µm = 10⁻⁶ m, avant le calcul | Le regard du SI |

# Questions fréquentes (FAQ)

**Moyenne et médiane, c'est la même chose ?**
Non : la moyenne tient compte de toutes les valeurs (somme divisée par l'effectif), la médiane est la valeur du milieu après tri. Une valeur extrême fausse la moyenne, pas la médiane.

**Pourquoi faut-il trier avant de chercher la médiane ?**
La médiane se lit « au milieu » : sans tri, on ne sait pas quelle valeur occupe la position centrale. Avec $N$ pair, on fait la moyenne des deux valeurs centrales.

**L'étendue, ça mesure quoi ?**
La dispersion : c'est l'écart entre la plus grande et la plus petite valeur. Plus elle est grande, plus les valeurs sont éparpillées.

**Une fréquence, c'est toujours entre 0 et 1 ?**
Oui : $f_i = \frac{n_i}{N}$ est un nombre entre 0 et 1. En pourcentage, on multiplie par 100. La somme de toutes les fréquences vaut toujours 1.

**Pourquoi pondérer la moyenne par les effectifs ?**
Quand une valeur apparaît plusieurs fois, elle compte plusieurs fois dans la somme. Pondérer évite d'écrire 20 fois la même valeur.

**Peut-on comparer la moyenne de deux séries de mêmes unités ?**
Oui, si les unités sont identiques (sinon la comparaison n'a pas de sens). On compare aussi les étendues pour juger de la dispersion.

**La médiane change-t-elle si on ajoute une valeur extrême ?**
Non, ou très peu : c'est précisément l'intérêt de la médiane par rapport à la moyenne, qui elle est fortement déplacée par une valeur extrême.

**Peut-on avoir une fréquence supérieure à 1 ?**
Non : $f_i = \frac{n_i}{N} \leq 1$ puisque $n_i \leq N$. Si on trouve $f_i > 1$, c'est que l'effectif total $N$ est faux.

**À quoi sert l'étendue quand on a déjà la moyenne ?**
La moyenne donne le centre, l'étendue donne la dispersion : deux séries peuvent avoir la même moyenne avec des étendues très différentes. Les deux sont nécessaires.

# Glossaire

| Terme | Définition |
|---|---|
| Série statistique | liste des valeurs mesurées, avec leurs unités |
| Effectif $n_i$ | nombre de fois où la valeur $v_i$ apparaît |
| Effectif total $N$ | somme de tous les effectifs |
| Moyenne $\bar{x}$ | somme des valeurs divisée par $N$ |
| Médiane | valeur centrale de la série triée |
| Étendue | différence entre la plus grande et la plus petite valeur |
| Fréquence $f_i$ | rapport $\frac{n_i}{N}$, entre 0 et 1 |
| Moyenne pondérée | $\frac{\sum n_i v_i}{N}$, avec les effectifs |

# Bonnes pratiques

- Toujours annoncer l'unité de la série avant tout calcul (mm, kg, s…) : une moyenne sans unité n'a pas de sens.
- Trier la série une seule fois et la garder triée pour lire médiane et étendue sans se tromper.
- Arrondir la moyenne au même nombre de décimales que les mesures, et annoncer « approchée ».
- Vérifier que la somme des effectifs vaut bien $N$ et que la somme des fréquences vaut 1 avant de conclure.

# Pour aller plus loin

- Variance et écart type, en seconde : la variance est la moyenne des carrés des écarts à la moyenne, l'écart type est sa racine carrée.
- [Tableur : calculer moyenne et médiane automatiquement](https://www.youtube.com/results?search_query=tableur+moyenne+mediane+excel)

# Projet guidé : analyser les cotes d'une série de pièces usinées

**Étape 1.** Relever 20 cotes de diamètre sur une même pièce type, en mm, et les reporter dans un tableau avec l'unité.

**Étape 2.** Calculer la moyenne pondérée, la médiane (après tri) et l'étendue de la série. Vérifier que la somme des fréquences vaut 1.

**Étape 3.** Comparer à la cote nominale : la moyenne est-elle dans la tolérance ? L'étendue dépasse-t-elle la tolérance ? Conclure sur la capabilité du procédé.

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de mathématiques)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [data.education.gouv.fr — jeux de données réels (effectifs, examens)](https://data.education.gouv.fr/explore/?orderBy=updated_at+DESC&refines=category%3ADonnees)
- [Mathovore — statistiques 3e (moyenne, médiane)](https://mathovore.fr/statistiques-cours-maths-299)
- [Vidéo — Yvan Monka : statistiques, moyenne et médiane (3e)](https://www.youtube.com/results?search_query=yvan+monka+statistiques+moyenne+m%C3%A9diane+3%C3%A8me)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
- Chapitre suivant : [probabilités et fluctuation](09-probabilites-fluctuation.md)
