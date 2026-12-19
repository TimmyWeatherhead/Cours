---
id: Timmy-MAT-3EM-PFLU-001
titre: Probabilités et fluctuation d'échantillonnage
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, probabilités, événements, arbre, fluctuation d'échantillonnage, contrôle qualité]
ordre: 9
resume: Une probabilité est un nombre sans unité qui mesure le « poids » d'un événement parmi toutes les issues possibles. Quand on prélève un échantillon au hasard, sa fréquence observée fluctue autour de la probabilité théorique : l'intervalle de fluctuation dit dans quelles bornes cette fluctuation est normale. À l'atelier, c'est le contrôle de réception des lots soudés.
---

> **Fil rouge 4 (données & hasard)** · **Vient de** : [statistiques](08-statistiques.md) (ch. 8, fréquences $f_i = n_i/N$) et [fractions](02-nombres-rationnels-calcul-fractionnaire.md) (ch. 2) · **Sert à** : échantillonnage et loi binomiale (2de), incertitudes de mesure (physique-chimie)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · probabilités : expériences aléatoires à une ou deux épreuves, événement contraire, lien entre stabilisation des fréquences et probabilités

> **Au-delà du programme** · L'intervalle de fluctuation se voit au lycée. Les exercices 4 et 6 s'adressent à ceux qui veulent aller plus loin. En 3ème, on attend le lien entre la fréquence observée et la probabilité.

# Ce que la notion représente

## Le hasard mesuré : une probabilité est un rapport

Quand on lance un dé, il y a **6 issues possibles** : 1, 2, 3, 4, 5, 6. Si le dé est équilibré, aucune face n'est avantagée : chaque issue a le même « poids ». La **probabilité** de l'événement « obtenir 6 » est :

$$P(6) = \frac{1}{6} \approx 0{,}167$$

C'est un **rapport de deux effectifs** : 1 issue favorable sur 6 issues possibles. Une probabilité est toujours comprise entre 0 et 1, et c'est un **nombre sans unité** — comme une fréquence du chapitre 8.

![Un dé équilibré : 6 faces 1 à 6, chacune de probabilité 1/6 ; P(6) = 1/6 ≈ 0,167](img/proba-de.svg)

::: facile
Une probabilité = issues favorables / issues possibles.
Elle est entre 0 (impossible) et 1 (certain).
C'est un nombre sans unité, comme une fréquence.
Un dé équilibré : chaque face a probabilité 1/6.
:::

## L'arbre des possibles : enchaîner les tirages

Pour deux tirages dans une urne (3 billes rouges, 5 bleues), on dessine un **arbre** : chaque branche porte la probabilité du tirage à ce rang. Au deuxième tirage **sans remise**, il reste 7 billes au lieu de 8 : les probabilités changent. Le long d'un chemin, on **multiplie** les probabilités des branches.

![Arbre de deux tirages sans remise dans une urne 3 R, 5 B : P(R) = 3/8, P(B) = 5/8 ; chemins RR = 3/28, RB = 15/56, BR = 15/56, BB = 5/14 ; P(au moins une rouge) = 9/14](img/proba-arbre.svg)

::: facile
Un arbre déroule tous les scénarios.
Chaque branche porte sa probabilité.
Le long d'un chemin, on multiplie.
Toutes les probabilités des feuilles d'un même rang : leur somme vaut 1.
:::

## La fluctuation : l'échantillon ne dit pas exactement p

Même avec un lot dont la proportion réelle est $p = 0{,}25$, un échantillon de 100 pièces ne donnera presque jamais exactement 25 défauts : la fréquence observée $f$ **fluctue** autour de $p$. La question du contrôle qualité est : « à partir de quelle fréquence $f$ puis-je conclure que le lot est anormal ? » Un outil du lycée y répond : l'**intervalle de fluctuation** (voir la section Les formules).

::: facile
La fréquence observée f fluctue autour de p.
L'intervalle de fluctuation encadre cette fluctuation normale.
Hors de l'intervalle : on suspecte le lot (sans certitude).
Dans l'intervalle : on ne conclut à rien d'anormal.
:::

# Les formules

## Probabilité d'un événement (équiprobabilité)

$$P(A) = \frac{\text{issues favorables à } A}{\text{issues possibles}} = \frac{n_A}{n_\Omega}$$

**Ce que cela représente.** Dans une expérience où toutes les issues sont équiprobables (dé équilibré, urne bien mélangée), la probabilité d'un événement $A$ est le rapport du nombre d'issues qui réalisent $A$ sur le nombre total d'issues. La somme des probabilités de toutes les issues vaut 1.

## L'événement contraire

L'événement contraire $\bar{A}$ de $A$ est « $A$ ne se réalise pas ». Ses issues sont toutes les autres :

$$P(\bar{A}) = 1 - P(A)$$

**Exemple.** $P(6) = 1/6$, donc $P(\text{« ne pas faire 6 »}) = 1 - 1/6 = 5/6$.

## Arbre de probabilité : la règle du produit

Le long d'un chemin de l'arbre, on multiplie les probabilités des branches :

$$P(R \text{ puis } R) = P(R) \times P(R \mid \text{premier } R) = \frac{3}{8} \times \frac{2}{7} = \frac{6}{56} = \frac{3}{28}$$

**Ce que cela représente.** « Tirer une rouge » au deuxième rang **sachant** qu'on a tiré une rouge au premier se note $P(R \mid R)$ : le « sachant » se traduit par un dénominateur plus petit (7 billes restantes, dont 2 rouges).

## Deux événements incompatibles

Deux événements sont **incompatibles** s'ils ne peuvent pas se réaliser en même temps (exemple : « faire 1 » et « faire 2 » au dé). Alors :

$$P(A \cup B) = P(A) + P(B)$$

## L'intervalle de fluctuation au seuil de 95 %

Si $0{,}2 \leq p \leq 0{,}8$ et $n \geq 25$, alors dans environ 95 % des échantillons de taille $n$, la fréquence observée $f$ tombe dans l'**intervalle de fluctuation** :

$$\left[\, p - \frac{1}{\sqrt{n}} \; ; \; p + \frac{1}{\sqrt{n}} \,\right]$$

**Ce que cela représente.** C'est la « zone normale » de fluctuation de $f$ autour de $p$. Si $f$ tombe **hors** de l'intervalle, on suspecte que la proportion réelle du lot n'est pas $p$ (cela arrive quand même dans environ 5 % des cas par hasard). Si $f$ est **dans** l'intervalle, on ne conclut à rien d'anormal.

![Droite des fréquences de 0 à 1 : p = 0,25 ; intervalle de fluctuation [0,15 ; 0,35] pour n = 100 ; f₁ = 0,21 dedans, f₂ = 0,41 dehors](img/proba-if.svg)

## Le regard du Système international

Les probabilités et fréquences sont des **rapports de deux effectifs** : comme au chapitre 8, ce sont des **nombres sans unité** (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)). Le SI n'a pas d'« unité de probabilité » : on écrit $p = 0{,}25$, pas « 0,25 quelque chose ».

| Formule | Grandeurs | Homogénéité |
|---|---|---|
| $P(A) = n_A / n_\Omega$ | $n_A$, $n_\Omega$ : effectifs | $1/1$ = nombre pur, entre 0 et 1 |
| $P(\bar{A}) = 1 - P(A)$ | nombres purs | $1 - 1$ = nombre pur ✓ |
| $IF = [p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n}]$ | $p$ pur, $n$ effectif | $1/\sqrt{1} = 1$ : bornes sans unité ✓ |
| $f = k/n$ (fréquence observée) | $k$, $n$ : effectifs | nombre pur ; s'écrit aussi en % |

**Lien avec les mesures.** La probabilité porte sur un **caractère** (défaut ou non), pas sur une grandeur mesurée en mm ou en N : on compte des pièces. C'est le chapitre 8 qui traite des valeurs mesurées (moyenne en mm) ; ici on compte des individus. Les deux se rejoignent : la fréquence $f$ d'un échantillon est une moyenne de 0 et de 1 pondérée — un nombre pur.

::: facile
Probabilité et fréquence : nombres sans unité.
P(A) = favorables / possibles, entre 0 et 1.
Contraire : P(barre A) = 1 − P(A).
Arbre : on multiplie le long d'un chemin.
IF (intervalle de fluctuation) à 95 % : [p − 1/√n ; p + 1/√n].
Valable si 0,2 ≤ p ≤ 0,8 et n ≥ 25.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ch. 2 · Fractions<br/>n/N = fréquence"] --> B["Ch. 8 · Statistiques<br/>moyenne, médiane"]
    B --> C["Ch. 9 · Probabilités<br/>arbre, IF 95 %"]
    C --> D["2de · Loi binomiale<br/>échantillonnage"]
    C --> E["Physique · Incertitudes<br/>de mesure"]
    C --> F["Ch. 14 · Simulation<br/>Python (boucles)"]
```

Le chapitre 8 donnait la fréquence observée $f = k/n$ d'un caractère dans une série. Ce chapitre lui donne un sens théorique : $f$ est une **estimation** de la probabilité $p$, et elle fluctue. L'intervalle de fluctuation dira si l'écart entre $f$ et $p$ est « normal ». La simulation Python du [chapitre 14](14-algorithmique-programmation.md) permettra de le vérifier expérimentalement, et la physique réutilisera ces idées pour les incertitudes de mesure.

# Exemple travaillé

**Contrôle de réception d'un lot soudé.** Un fournisseur annonce que $p = 0{,}25$ des soudures de son lot de 2000 pièces sont à reprendre. On prélève au hasard un échantillon de $n = 100$ pièces : 21 sont à reprendre. Faut-il refuser le lot ? (la décision conforme / non conforme suit la logique de la [recette du CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md))

**Étape 1, vérifier les conditions de l'intervalle de fluctuation.** On a $n = 100 \geq 25$ et $0{,}2 \leq p = 0{,}25 \leq 0{,}8$ : l'intervalle de fluctuation s'applique.

**Étape 2, calculer le rayon.** $1/\sqrt{n} = 1/\sqrt{100} = 1/10 = 0{,}10$. (Chemin de contrôle : $\sqrt{100} = 10$ exactement, donc $1/10 = 0{,}1$.)

**Étape 3, construire l'intervalle.**

$$IF = [\, 0{,}25 - 0{,}10 \; ; \; 0{,}25 + 0{,}10 \,] = [\, 0{,}15 \; ; \; 0{,}35 \,]$$

**Étape 4, comparer la fréquence observée.** $f = 21/100 = 0{,}21$. Or $0{,}15 \leq 0{,}21 \leq 0{,}35$ : $f$ est **dans** l'intervalle de fluctuation. **Conclusion** : on ne conclut à rien d'anormal — l'écart entre 0,21 et 0,25 est une fluctuation normale d'échantillonnage. **On accepte le lot.**

```python run
import math
p, n = 0.25, 100
rayon = 1 / math.sqrt(n)          # chemin 1
rayon2 = math.pow(n, -0.5)          # chemin 2 : pow(n, -1/2), algorithme different de sqrt
inf, sup = p - rayon, p + rayon
f = 21 / 100
print("1/racine(100) =", rayon)
print("chemin 2 =", rayon2, "| identique au chemin 1 :", rayon2 == rayon)
print("IF = [", inf, ";", sup, "]")
print("f = 21/100 =", f, "| dans l'IF :", inf <= f <= sup)
```

**Sur le graphe.** La droite des fréquences porte $p = 0{,}25$ au centre de la bande verte $[0{,}15\ ;\ 0{,}35]$ ; le point $f_1 = 0{,}21$ tombe dans la bande (lot conforme), tandis qu'un lot donnant $f_2 = 0{,}41$ tomberait à droite de la bande : alerte.

![Droite des fréquences : p = 0,25, bande IF de 0,15 à 0,35, f₁ = 0,21 dedans, f₂ = 0,41 dehors](img/proba-if.svg)

**Étape 5, simuler pour comprendre le 95 %.** On simule 200 échantillons de 100 tirages avec une probabilité réelle de 0,25 : presque tous tombent dans l'intervalle.

```python run
import math
import random
random.seed(42)
p, n = 0.25, 100
inf = p - 1 / math.sqrt(n)      # chemin 1 : math.sqrt
sup = p + 1 / (n ** 0.5)        # chemin 2 : puissance 1/2
compteur = 0
for _ in range(200):
    k = sum(1 for _ in range(n) if random.random() < p)
    if inf <= k / n <= sup:
        compteur += 1
print("échantillons dans l'IF :", compteur, "/ 200")
```

![Histogramme de 200 fréquences simulées (n = 100, p = 0,25) : 199 échantillons sur 200 dans l'IF de 0,15 à 0,35](img/proba-simul.svg)

**Sur le graphe.** L'histogramme des 200 fréquences simulées est centré sur 0,25 et presque entièrement entre les tirets 0,15 et 0,35 : 199/200, soit 99,5 % — cohérent avec le seuil de 95 % (sur un grand nombre d'échantillons, environ 95 % tombent dans l'IF ; sur 200, on en observe 199).

# Pièges classiques

> **Piège 1 — Confondre probabilité p et fréquence observée f.** La probabilité $p$ est théorique : c'est le poids de l'événement dans la population entière (ou le modèle). La fréquence $f = k/n$ est observée sur un échantillon : elle varie d'un échantillon à l'autre. On n'écrit jamais « la probabilité du lot est 0,21 » — on dit « la fréquence observée est 0,21, elle estime p ». Détection : se demander « ai-je compté, ou ai-je un modèle ? ».

> **Piège 2 — Appliquer l'intervalle de fluctuation hors de ses conditions.** La formule $[p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n}]$ n'est valable que si $0{,}2 \leq p \leq 0{,}8$ **et** $n \geq 25$. Avec $p = 0{,}04$ ou $n = 10$, elle ne s'applique pas. Détection : vérifier les deux conditions avant tout calcul.

> **Piège 3 — « Hors de l'intervalle = lot mauvais à coup sûr. »** Non : environ 5 % des échantillons normaux tombent hors de l'intervalle par hasard. Hors IF, on **suspecte** (on refait un prélèvement, on alerte), on ne conclut pas définitivement (à l'atelier, on confirme aussi par essai sur éprouvette : [matériaux et essais](../technologie-3eme/05-materiaux-essais.md)). Détection : le seuil de 95 % laisse 5 % de faux positifs.

> **Piège 4 — Oublier que « sans remise » change les dénominateurs.** Dans l'arbre, après avoir tiré une rouge, il reste 7 billes dont 2 rouges : la branche vaut $2/7$, pas $3/8$. Avec remise, ce serait $3/8$ à chaque rang. Détection : lire l'énoncé (« sans remise » / « avec remise »).

> **Piège 5 — Confondre « contraire » et « incompatible ».** Le contraire $\bar{A}$ groupe **toutes** les issues qui ne réalisent pas $A$ : $P(\bar{A}) = 1 - P(A)$. Deux événements incompatibles $A$ et $B$ ne se réalisent jamais ensemble, mais $B$ n'est pas forcément tout le contraire de $A$. Détection : « contraire » = le complémentaire ; « incompatibles » = deux événements disjoints.

# Exercices corrigés

Sept exercices, de ×1 à ×5. Chaque solution est suivie d'un bloc `::: demonstration` **100 % symbolique** (en lettres, sans valeurs numériques) testé ensuite par le bloc `python run`.

## Exercice 1 (×1) — Un dé équilibré

On lance un dé équilibré à 6 faces. Calculer : **a)** $P(6)$ ; **b)** $P(\text{obtenir un nombre pair})$ ; **c)** $P(\text{obtenir 5 ou 6})$ ; **d)** $P(\text{ne pas obtenir 6})$.

**Solution.** Il y a 6 issues équiprobables.

**a)** Une seule face vaut 6 : $P(6) = \frac{1}{6} \approx 0{,}167$ (valeur approchée).

**b)** Les pairs sont 2, 4, 6 : trois issues, donc $P(\text{pair}) = \frac{3}{6} = \frac{1}{2} = 0{,}5$.

**c)** « 5 ou 6 » : deux issues **incompatibles**, donc $P(5 \cup 6) = P(5) + P(6) = \frac{1}{6} + \frac{1}{6} = \frac{2}{6} = \frac{1}{3} \approx 0{,}333$.

**d)** L'événement contraire de « 6 » : $P(\bar{6}) = 1 - P(6) = 1 - \frac{1}{6} = \frac{5}{6} \approx 0{,}833$.

```python run
import random
random.seed(1)
N = 60000
lancers = [random.randint(1, 6) for _ in range(N)]
print("P(6) simulée =", lancers.count(6) / N, "(théorie 1/6 =", 1/6, ")")
print("P(pair) simulée =", sum(1 for x in lancers if x % 2 == 0) / N, "(théorie 0,5)")
print("P(5 ou 6) simulée =", sum(1 for x in lancers if x >= 5) / N, "(théorie 1/3 =", 1/3, ")")
```

::: demonstration
**Probabilité et contraire, en lettres.** Soit une expérience à $n_\Omega$ issues équiprobables, et un événement $A$ réalisé par $n_A$ issues. Alors $P(A) = n_A / n_\Omega$. L'événement contraire $\bar{A}$ est réalisé par les $n_\Omega - n_A$ autres issues, donc $P(\bar{A}) = (n_\Omega - n_A)/n_\Omega = 1 - n_A/n_\Omega = 1 - P(A)$. Si $A$ et $B$ sont incompatibles, $n_{A\cup B} = n_A + n_B$, donc $P(A \cup B) = P(A) + P(B)$. **Unités** : effectifs sur effectifs = nombre pur, entre 0 et 1.
:::

## Exercice 2 (×2) — Urne et deux tirages sans remise

Une urne contient 3 billes rouges et 5 billes bleues. On tire deux billes **sans remise**. Calculer : **a)** $P(\text{deux rouges})$ ; **b)** $P(\text{au moins une rouge})$.

**Solution.**

**a)** $P(R \text{ puis } R) = \frac{3}{8} \times \frac{2}{7} = \frac{6}{56} = \frac{3}{28} \approx 0{,}107$.

**b)** Par le contraire : « au moins une rouge » a pour contraire « deux bleues ».

$$P(BB) = \frac{5}{8} \times \frac{4}{7} = \frac{20}{56} = \frac{5}{14}$$

$$P(\text{au moins une } R) = 1 - \frac{5}{14} = \frac{9}{14} \approx 0{,}643$$

Contrôle : les quatre chemins de l'arbre totalisent $\frac{3}{28} + \frac{15}{56} + \frac{15}{56} + \frac{5}{14} = \frac{6+15+15+20}{56} = \frac{56}{56} = 1$ ✓.

```python run
from fractions import Fraction
p_rr = Fraction(3, 8) * Fraction(2, 7)
p_bb = Fraction(5, 8) * Fraction(4, 7)
p_au_moins_une_r = 1 - p_bb
print("P(RR) =", p_rr, "=", float(p_rr))
print("P(BB) =", p_bb, "| P(au moins une R) =", p_au_moins_une_r, "=", float(p_au_moins_une_r))
tot = p_rr + Fraction(3,8)*Fraction(5,7) + Fraction(5,8)*Fraction(3,7) + p_bb
print("somme des 4 chemins =", tot)
```

::: demonstration
**Règle du produit et du contraire, en lettres.** Si un premier tirage a probabilité $p_1$ et que, sachant ce tirage, le second a probabilité $p_2$, alors $P(\text{les deux}) = p_1 \times p_2$. Les chemins issus d'un même nœud forment une partition : leurs probabilités somment à 1. Enfin $P(\bar{A}) = 1 - P(A)$. **Unités** : nombres purs.
:::

## Exercice 3 (×2) — Deux dés : la somme fait 7

On lance deux dés équilibrés (un rouge, un bleu) et on fait la somme. **a)** Combien d'issues au total ? **b)** Quelles issues donnent une somme de 7 ? **c)** $P(\text{somme} = 7)$ ? **d)** $P(\text{somme paire})$ ?

**Solution.**

**a)** $6 \times 6 = 36$ issues équiprobables (le dé rouge et le dé bleu sont indépendants).

**b)** Les couples $(1;6), (2;5), (3;4), (4;3), (5;2), (6;1)$ : 6 issues.

**c)** $P(\text{somme} = 7) = \frac{6}{36} = \frac{1}{6} \approx 0{,}167$.

**d)** La somme est paire si les deux dés sont de même parité : $3 \times 3$ (deux pairs) $+ 3 \times 3$ (deux impairs) $= 18$ issues, donc $P(\text{somme paire}) = \frac{18}{36} = \frac{1}{2}$.

```python run
issues = [(r, b) for r in range(1, 7) for b in range(1, 7)]
somme7 = [c for c in issues if c[0] + c[1] == 7]
somme_paire = [c for c in issues if (c[0] + c[1]) % 2 == 0]
print("issues totales =", len(issues))
print("somme 7 :", somme7, "-> P =", len(somme7), "/", len(issues), "=", len(somme7)/len(issues))
print("somme paire :", len(somme_paire), "issues -> P =", len(somme_paire)/len(issues))
```

::: demonstration
**Deux expériences indépendantes : produit des décomptes.** Si une première expérience a $n_1$ issues et une seconde $n_2$, le couple a $n_1 \times n_2$ issues équiprobables. Si l'événement $A$ du couple est réalisé par $n_A$ couples, $P(A) = n_A / (n_1 n_2)$. **Unités** : nombres purs.
:::

## Exercice 4 (×4) — Contrôle de réception : accepter ou refuser ? (exercice pivot : contrôle qualité)

Un lot de 2000 pièces soudées annonce $p = 0{,}25$ de soudures à reprendre. On prélève $n = 100$ pièces au hasard.

**a)** Construire l'intervalle de fluctuation au seuil de 95 %. **b)** Dans l'échantillon, 18 soudures sont à reprendre : décision ? **c)** Un deuxième échantillon de 100 donne 41 défauts : décision ?

**Solution.**

**a)** Conditions : $n = 100 \geq 25$ et $0{,}2 \leq 0{,}25 \leq 0{,}8$ ✓. Rayon : $1/\sqrt{100} = 0{,}10$. Donc $IF = [0{,}15 \,;\, 0{,}35]$.

**b)** $f = 18/100 = 0{,}18$. Comme $0{,}15 \leq 0{,}18 \leq 0{,}35$ : $f$ est dans l'IF. **Décision : on accepte le lot** (pas de preuve de dérive).

**c)** $f = 41/100 = 0{,}41 > 0{,}35$ : $f$ est hors de l'IF. **Décision : on refuse le lot (ou on alerte le fournisseur et on prélève un second échantillon)** — la proportion réelle semble supérieure à 0,25. (Souvenez-vous : 5 % de faux positifs existent, d'où le second prélèvement.)

```python run
import math
p, n = 0.25, 100
inf, sup = p - 1/math.sqrt(n), p + 1/math.sqrt(n)
for k in (18, 41):
    f = k / n
    print("f =", f, "| dans IF [", round(inf,2), ";", round(sup,2), "] :", inf <= f <= sup)
```

::: demonstration
**Intervalle de fluctuation, en lettres.** Soit une population de proportion $p$ d'un caractère, avec $0{,}2 \leq p \leq 0{,}8$. Pour un échantillon de taille $n \geq 25$, la fréquence $f$ du caractère tombe dans $[\, p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n} \,]$ dans environ 95 % des cas. Si $f$ est hors de cet intervalle, on rejette l'hypothèse « la proportion vaut $p$ » au seuil de 5 %. **Unités** : $p$, $f$ et les bornes sont des nombres purs.
:::

## Exercice 5 (×3) — Boîte de vis : deux tirages sans remise

Une boîte contient 12 vis, dont 5 sont en inox. On tire deux vis sans remise. **a)** $P(\text{inox})$ au premier tirage ? **b)** $P(\text{les deux inox})$ ? **c)** $P(\text{au moins une inox})$ ?

**Solution.**

**a)** $P(I) = 5/12 \approx 0{,}417$.

**b)** $P(II) = \frac{5}{12} \times \frac{4}{11} = \frac{20}{132} = \frac{5}{33} \approx 0{,}152$.

**c)** Par le contraire : « aucune inox » = deux vis non inox : $P(\bar{I}\bar{I}) = \frac{7}{12} \times \frac{6}{11} = \frac{42}{132} = \frac{7}{22}$. Donc $P(\text{au moins une inox}) = 1 - \frac{7}{22} = \frac{15}{22} \approx 0{,}682$.

```python run
from fractions import Fraction
p_ii = Fraction(5, 12) * Fraction(4, 11)
p_non_non = Fraction(7, 12) * Fraction(6, 11)
print("P(II) =", p_ii, "=", round(float(p_ii), 3))
print("P(au moins une inox) = 1 -", p_non_non, "=", 1 - p_non_non, "=", round(float(1 - p_non_non), 3))
```

::: demonstration
**Produit le long d'un chemin, somme des contraires, en lettres.** Avec $n$ objets dont $r$ d'un type, sans remise : $P(\text{type au 1er}) = r/n$, puis $P(\text{type au 2e} \mid \text{type au 1er}) = (r-1)/(n-1)$, donc $P(\text{les deux}) = r(r-1)/(n(n-1))$. Le contraire de « au moins un » est « aucun » : $P(\text{au moins un}) = 1 - (n-r)(n-r-1)/(n(n-1))$. **Unités** : nombres purs.
:::

## Exercice 6 (×4) — Grand échantillon : l'intervalle se resserre

Même lot ($p = 0{,}25$), mais on prélève cette fois $n = 400$ pièces : 96 soudures sont à reprendre. **a)** Construire l'IF pour $n = 400$. **b)** Décision ? **c)** Pourquoi l'intervalle est-il plus étroit qu'avec $n = 100$ ?

**Solution.**

**a)** Rayon : $1/\sqrt{400} = 1/20 = 0{,}05$ (car $\sqrt{400} = 20$). Donc $IF = [0{,}25 - 0{,}05 \,;\, 0{,}25 + 0{,}05] = [0{,}20 \,;\, 0{,}30]$.

**b)** $f = 96/400 = 0{,}24$. Or $0{,}20 \leq 0{,}24 \leq 0{,}30$ : $f$ est dans l'IF. **Décision : on accepte le lot.**

**c)** Le rayon $1/\sqrt{n}$ **diminue** quand $n$ augmente : plus on prélève de pièces, plus la fréquence observée est proche de $p$ en général. Un grand échantillon donne une estimation plus précise — c'est la loi des grands nombres, que la simulation du chapitre 14 illustrera.

```python run
import math
p = 0.25
for n, k in ((100, 21), (400, 96)):
    r1 = 1 / math.sqrt(n)      # chemin 1
    r2 = 1 / (n ** 0.5)         # chemin 2
    f = k / n
    print("n =", n, "| rayon ch1 =", r1, "ch2 =", r2,
          "| IF = [", p - r1, ";", p + r1, "] | f =", f, "| dedans :", p - r1 <= f <= p + r1)
```

::: demonstration
**Le rayon diminue comme 1/racine de n, en lettres.** Le rayon de l'intervalle de fluctuation vaut $1/\sqrt{n}$. Si on multiplie la taille de l'échantillon par $\lambda > 0$, le rayon est divisé par $\sqrt{\lambda}$ : $1/\sqrt{\lambda n} = (1/\sqrt{n}) \times (1/\sqrt{\lambda})$. Plus $n$ est grand, plus l'intervalle $[p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n}]$ est resserré autour de $p$. **Unités** : $n$ est un effectif (sans unité), donc $1/\sqrt{n}$ est un nombre pur.
:::

## Exercice 7 (×5) — Incompatibles : la somme des probabilités, démontrée (synthèse)

**Énoncé.** Soit une expérience à $n_\Omega$ issues équiprobables. Soient $A$ et $B$ deux événements **incompatibles** (ils ne peuvent pas se réaliser ensemble), réalisés par $n_A$ et $n_B$ issues.

1. Démontrer en lettres que $P(A \cup B) = P(A) + P(B)$.
2. Application : au dé, $A$ = « obtenir 1 ou 2 », $B$ = « obtenir 5 ». Calculer $P(A \cup B)$.
3. Ouverture : en 2de, on comptera les issues favorables avec la **loi binomiale** quand on répète $n$ fois la même épreuve.

**Solution.**

1. Voir la démonstration ci-dessous.
2. $n_A = 2$, $n_B = 1$, $n_\Omega = 6$ : $P(A \cup B) = \frac{2}{6} + \frac{1}{6} = \frac{3}{6} = \frac{1}{2} = 0{,}5$. (Vérification directe : les issues 1, 2 et 5, soit 3 sur 6.)

```python run
from fractions import Fraction
import random
# vérification par simulation
random.seed(7)
N = 60000
lancers = [random.randint(1, 6) for _ in range(N)]
f = sum(1 for x in lancers if x in (1, 2, 5)) / N
print("P(1 ou 2 ou 5) simulée =", round(f, 4), "| théorie =", float(Fraction(3, 6)))
print("P(A) + P(B) =", Fraction(2, 6) + Fraction(1, 6))
```

::: demonstration
**Somme des probabilités d'événements incompatibles.** Par définition, $P(A) = n_A / n_\Omega$ et $P(B) = n_B / n_\Omega$. Comme $A$ et $B$ sont incompatibles, $A \cap B = \emptyset$ : aucune issue ne réalise les deux à la fois, donc $n_{A \cup B} = n_A + n_B$. Alors :

$$P(A \cup B) = \frac{n_{A \cup B}}{n_\Omega} = \frac{n_A + n_B}{n_\Omega} = \frac{n_A}{n_\Omega} + \frac{n_B}{n_\Omega} = P(A) + P(B)$$

C'est la propriété $\frac{a}{c} + \frac{b}{c} = \frac{a+b}{c}$ du chapitre 2, appliquée aux effectifs. **Attention** : elle n'est vraie que si $A$ et $B$ sont incompatibles ; sinon il faudrait retrancher $P(A \cap B)$. **Analyse d'unités** : effectifs sur effectifs = nombre pur, entre 0 et 1.
:::

# Ce qu'il faut retenir

- **Probabilité** (équiprobabilité) : $P(A) = \dfrac{n_A}{n_\Omega}$, nombre **sans unité** entre 0 et 1.
- **Contraire** : $P(\bar{A}) = 1 - P(A)$.
- **Arbre** : on multiplie le long d'un chemin ; les branches d'un même nœud somment à 1.
- **Incompatibles** : $P(A \cup B) = P(A) + P(B)$.
- **Fluctuation** : pour $0{,}2 \leq p \leq 0{,}8$ et $n \geq 25$, la fréquence $f$ tombe dans l'**intervalle de fluctuation** $[\, p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n} \,]$ dans environ 95 % des échantillons.
- Hors IF : on suspecte (5 % de faux positifs) ; dans l'IF : on ne conclut à rien. Plus $n$ est grand, plus l'IF est resserré.
- En contrôle qualité (atelier GMP) : on prélève, on compte, on compare à l'IF, on décide.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Où |
|---|---|---|
| Probabilité d'un événement | $P(A) = n_A / n_\Omega$ | Les formules ; ex. 1 |
| Probabilité du contraire | $P(\bar{A}) = 1 - P(A)$ | Ex. 1d, 2b, 5c |
| Enchaîner deux tirages | arbre, produit le long du chemin | Ex. 2, 5 |
| Deux événements incompatibles | $P(A \cup B) = P(A) + P(B)$ | Ex. 1c, 7 |
| Deux dés indépendants | $n_1 \times n_2$ issues | Ex. 3 |
| Intervalle de fluctuation 95 % | $[p - 1/\sqrt{n} \,;\, p + 1/\sqrt{n}]$, si $0{,}2 \leq p \leq 0{,}8$, $n \geq 25$ | Exemple ; ex. 4, 6 |
| Décider sur un échantillon | comparer $f = k/n$ à l'IF | Ex. 4 (pivot) |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de mathématiques)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [data.education.gouv.fr — jeux de données réels](https://data.education.gouv.fr/explore/?orderBy=updated_at+DESC&refines=category%3ADonnees)
- [Mathovore — probabilités 3e](https://mathovore.fr/les-probabilites-cours-maths-300)
- [Vidéo — Yvan Monka : probabilités en 3e (arbre, événements)](https://www.youtube.com/results?search_query=yvan+monka+probabilit%C3%A9s+3%C3%A8me+arbre)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
- Chapitre précédent : [statistiques](08-statistiques.md) · chapitre suivant : [Thalès](10-theoreme-de-thales.md)
