---
id: Timmy-INF-1RE-AGLO-001
titre: Algorithmes gloutons : le meilleur choix local à chaque étape
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, glouton, rendu de monnaie, activités, sac à dos, optimalité locale]
ordre: 6
resume: Un algorithme glouton choisit à chaque étape l'option localement la meilleure (le plus gros billet, la tâche qui finit le plus tôt, le colis le plus « cher au kg »), sans revenir en arrière. Parfois optimal (rendu de monnaie canonique, sélection d'activités), parfois non (sac à dos 0/1) : il faut le vérifier.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [tris et complexité](05-tris-complexite.md) · [piles, files, arbres](04-structures-donnees-piles-files-arbres.md) · **Sert à** : [graphes et plus courts chemins](07-graphes-parcours-dijkstra.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : listes, boucles, fonctions en Python

> **Au-delà du programme** · les algorithmes gloutons, avec le rendu de monnaie et le sac à dos, sont au programme de numérique et sciences informatiques (NSI) de première.

**À la fin de ce cours, vous saurez :**

- rendre la monnaie avec un algorithme glouton (exercice 1) ;
- expliquer pourquoi il est optimal en euros (exercice 2) ;
- trouver un contre-exemple (exercices 3 et 6) ;
- choisir des tâches sans chevauchement (exercice 4) ;
- charger un camion et critiquer le résultat (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le principe glouton

Face à un problème à plusieurs étapes, un algorithme **glouton** (greedy) choisit à chaque étape l'option **localement optimale**, celle qui semble la meilleure tout de suite. Il avance sans jamais revenir en arrière.

Exemple : rendre 38 € à la caisse de l'atelier avec des billets de 20 €, 10 €, 5 € et des pièces de 2 € et 1 €. Le glouton prend le plus gros billet possible (20 €), puis encore (10 €), puis 5 €, puis 2 €, puis 1 € → 5 unités de monnaie.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def rendu_glouton(montant, unites):
    reste = montant
    choix = []
    for u in unites:
        while reste >= u:
            choix.append(u)
            reste -= u
    return choix, reste

unites = [20, 10, 5, 2, 1]
choix, reste = rendu_glouton(38, unites)
print("38 € rendus en :", choix, "->", len(choix), "unités, reste", reste,
      "EUR")
```

Le glouton est **rapide** (peu d'étapes) et souvent **optimal**, mais pas toujours : il faut le vérifier au cas par cas.

::: facile
Un algorithme glouton choisit le mieux tout de suite.

Il avance sans revenir en arrière.

Parfois c'est le meilleur résultat.

Parfois non : il faut vérifier.
:::

## Trois problèmes classiques

- **Rendu de monnaie** : minimiser le nombre de billets/pièces (système « canonique » en euros).
- **Sélection d'activités** : choisir le maximum de tâches (intervalles [début, fin]) sans chevauchement — tri par fin croissante.
- **Sac à dos fractionnaire** : remplir un camion d'une capacité donnée avec des colis de masse et de valeur connues. On prend d'abord ceux qui rapportent le plus au kilogramme, et on peut couper un colis.

![Le principe glouton : à chaque étape, le choix localement optimal (gros billet, tâche qui finit tôt, colis au meilleur ratio) ; exemple du rendu de 38 € : 20 + 10 + 5 + 2 + 1 = 5 unités](img/06-glouton.svg)

::: facile
Rendre la monnaie : le moins de pièces possible.
Planifier : le plus de tâches possible.
Charger : le plus de valeur possible.
Chaque problème a sa règle de choix.
:::

> **À retenir** : glouton = « le meilleur choix maintenant, sans revenir en arrière ». Il est optimal pour certains problèmes (rendu canonique, sélection d'activités), pas pour d'autres (sac à dos 0/1) — la preuve ou le contre-exemple décide.

# Les formules

## Le rendu de monnaie glouton

Pour un système d'unités $u_1 > u_2 > \dots > u_k$ et un montant $m$, le glouton prend $q_i = \lfloor r_{i-1} / u_i \rfloor$ unités de valeur $u_i$, avec $r_{i-1}$ le reste :

$$q_i = \left\lfloor \frac{r_{i-1}}{u_i} \right\rfloor \qquad r_i = r_{i-1} - q_i\,u_i \qquad r_0 = m$$

**Ce que cela représente.**

- **Données.** Montant $m = 38$ €, unités $[20, 10, 5, 2, 1]$.
- **Méthode.** $q_{20} = \lfloor 38/20 \rfloor = 1$, reste 18 ; $q_{10} = 1$, reste 8 ; $q_5 = 1$, reste 3 ; $q_2 = 1$, reste 1 ; $q_1 = 1$, reste 0.
- **Résultat.** $1+1+1+1+1 = 5$ unités : 20 + 10 + 5 + 2 + 1 = 38 €.
- **Interprétation.** Le système euro est **canonique** : le glouton est optimal (on ne peut pas faire moins de 5 unités pour 38 €).

::: demonstration Le glouton est optimal pour le système canonique
**Données.** Les unités 20, 10, 5, 2 et 1 €, et un montant entier $m$.

**On cherche.** Pourquoi le glouton donne le minimum d'unités.

**Raisonnement.** Démonstration par élimination : on regarde ce que contient un rendu minimal.
**Étape 1.** Un rendu minimal contient au plus une pièce de 1 €, un billet de 5 € et un billet de 10 €, car deux unités égales se remplacent par une seule du double. Il contient au plus deux pièces de 2 €, car $2 + 2 + 2 = 5 + 1$. Il ne contient jamais $2 + 2 + 1$, qui vaut 5.
**Étape 2.** Les pièces de 1 et de 2 € totalisent donc au plus 4 €. Avec un billet de 5 €, on atteint au plus 9 €. Avec un billet de 10 €, on atteint au plus 19 €.
**Étape 3.** Si le reste vaut au moins 20 €, les autres unités ne suffisent pas : un rendu minimal contient un billet de 20 €. Le même argument vaut à 10, 5 et 2 €. C'est exactement le choix du glouton.

**Conclusion.** Le glouton est optimal pour ce système. Analyse d'unités : € / € = sans unité (un nombre d'unités).

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## La sélection d'activités

Des tâches $A_i$ avec intervalle $[d_i\,;\,f_i[$ (début, fin). Le glouton **trie par fin croissante** et garde chaque tâche compatible avec la dernière gardée :

$$\text{choisir } A_i \text{ si } d_i \geq f_{\text{dernière gardée}}$$

**Ce que cela représente.**

- **Données.** 4 tâches de réglage de la cellule : réglage ventouses [8h, 10h], nettoyage convoyeur [9h, 11h], contrôle M221 [10h, 12h], vidange [11h, 13h].
- **Méthode.** Tri par fin : [8h,10h] (fin 10), [9h,11h] (fin 11), [10h,12h] (fin 12), [11h,13h] (fin 13). On garde [8h,10h] ; [9h,11h] chevauche (9 < 10) → écartée ; [10h,12h] compatible (10 ≥ 10) → gardée ; [11h,13h] chevauche (11 < 12) → écartée.
- **Résultat.** 2 tâches : réglage ventouses et contrôle M221.
- **Interprétation.** « La tâche qui finit le plus tôt laisse le plus de place » : ce choix glouton est **optimal** (théorème d'échange).

![Frise chronologique des 4 tâches de la cellule : [8h,10h] gardée (bleu), [9h,11h] écartée (chevauche), [10h,12h] gardée, [11h,13h] écartée ; le glouton en garde 2, c'est le maximum](img/06-activites.svg)

## Le sac à dos fractionnaire

Un camion de capacité $C$ (kg), des colis de masse $m_i$ et valeur $v_i$. Le glouton trie par **ratio** $v_i / m_i$ décroissant et prend chaque colis en entier, ou une fraction du dernier :

$$\text{ratio}_i = \frac{v_i}{m_i} \qquad \text{valeur totale} = \sum_i x_i\,v_i \ \text{ avec } 0 \leq x_i \leq 1 \text{ et } \sum_i x_i\,m_i \leq C$$

**Ce que cela représente.**

- **Données.** Camion $C = 15$ kg ; colis A (10 kg, 60 €), B (5 kg, 50 €), C (8 kg, 40 €) → ratios : B = 10 €/kg, A = 6 €/kg, C = 5 €/kg.
- **Méthode.** Ordre : B (tout, 5 kg, 50 €), A (tout, 10 kg, 60 €), puis il reste 0 kg → C exclu. Total : 110 € pour 15 kg.
- **Résultat.** 110 € ; si on avait pris C à la place de A : 5 + 8 = 13 kg, 90 €, moins bien.
- **Interprétation.** Pour le sac à dos **fractionnaire**, le glouton par ratio est **optimal**. Pour le sac à dos **0/1** (colis indivisibles), il ne l'est pas forcément (contre-exemple en exercice 6).

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $q_i$ | nombre d'unités de valeur $u_i$ rendues | 1 billet de 20 € |
| $[d_i\,;\,f_i[$ | intervalle d'une tâche | [8h, 10h] |
| $v_i / m_i$ | ratio valeur/masse d'un colis | 10 €/kg |
| $C$ | capacité du camion (kg) | 15 kg |
| $x_i \in [0,1]$ | fraction prise du colis $i$ | 0,5 = moitié du colis |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, l'euro (€) n'est **pas** une unité SI : c'est l'unité usuelle des coûts, gardée telle quelle. Les horaires des tâches se convertissent en secondes ($1\,\text{h} = 3600\,\text{s}$) et les masses des colis sont en $\text{kg}$.

**Durée d'une tâche de réglage en unités SI.** Le planning de la cellule de palettisation donne la tâche « réglage ventouses » sur l'intervalle $[8\,\text{h}\,;\,10\,\text{h}[$. Avant tout calcul de durée, on convertit en secondes :

$$d = (10 - 8)\,\text{h} = 2\,\text{h} = 2 \times 3600\,\text{s} = 7\,200\,\text{s} \;✓$$

La compatibilité gloutonne se teste dans la même unité : $d_i \geq f_{\text{dernière gardée}}$ vaut $10\,\text{h} \geq 10\,\text{h}$, soit $36\,000\,\text{s} \geq 36\,000\,\text{s}$ en SI ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $q_i = \lfloor r_{i-1} / u_i \rfloor$, $r_i = r_{i-1} - q_i\,u_i$ | $r$ et $u_i$ en € (unité usuelle) | € / € = sans unité (un entier) ; € − € = € ✓ |
| choisir $A_i$ si $d_i \geq f_{\text{dernière gardée}}$ | $d_i$, $f_i$ en h (ou en s en SI) | h ≥ h, ou s ≥ s après conversion ✓ |
| $\text{ratio}_i = \frac{v_i}{m_i}$ | € / kg | unité composée €·kg⁻¹ ✓ |
| $\sum_i x_i\,m_i \leq C$ et valeur $= \sum_i x_i\,v_i$ | $m_i$, $C$ en kg ; $v_i$ en € | kg ≤ kg ; € = € ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $2\,\text{h} + 7200\,\text{s}$ n'a pas de sens sans conversion. Une donnée qui arrive dans une autre unité (h, ms, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Tris O(n log n)<br/>(ch. 5)"] --> B["Glouton : choix<br/>local optimal (ch. 6)"]
    B --> C["Rendu de monnaie,<br/>activités, sac à dos"]
    C --> D["Vérifier l'optimalité<br/>(preuve ou contre-exemple)"]
    D --> E["Graphes : Dijkstra,<br/>glouton aussi (ch. 7)"]
```

[Le chapitre 5](05-tris-complexite.md) ordonnait des données ; ici, on **choisit** : le glouton est une stratégie de choix, pas de tri. Il sert pour le rendu de monnaie à la caisse, le planning des tâches de la cellule de palettisation, le chargement du camion. [Le chapitre 7](07-graphes-parcours-dijkstra.md) montrera que Dijkstra et Prim sont aussi des gloutons — sur des graphes.

# Exemple travaillé

**Rendre 43 € à la caisse de l'atelier avec le système euro, puis planifier les tâches de la cellule.**

**Étape 1, le rendu glouton de 43 €.** Unités [20, 10, 5, 2, 1] :

$$43 = 2 \times 20 + 0 \times 10 + 0 \times 5 + 1 \times 2 + 1 \times 1$$

Le glouton rend 20, 20, 2, 1 : **4 unités** (le reste 3 après les deux billets de 20 € est inférieur à 5 €). Peut-on faire mieux, en 3 unités ?

Les 3 plus grosses unités possibles donnent au plus 20 + 20 + 20 = 60 €. Pourtant, aucune combinaison de 3 unités ne fait exactement 43 € (20+20+2 = 42, 20+20+5 = 45…) : 4 est donc le minimum ✓.

**Étape 2, vérifier en Python.**

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def rendu_glouton(montant, unites):
    reste = montant
    choix = []
    for u in unites:
        while reste >= u:
            choix.append(u)
            reste -= u
    return choix

unites = [20, 10, 5, 2, 1]
for m in (43, 38, 87):
    choix = rendu_glouton(m, unites)
    print(fr(m, 0), "€ →", choix, "=", len(choix), "unités ; somme =",
          sum(choix), "EUR")
```

**Étape 3, le planning des tâches.** Tâches : ventouses [8h, 10h], convoyeur [9h, 11h], M221 [10h, 12h], vidange [11h, 13h]. Tri par fin croissante, sélection gloutonne :

```python run
taches = [
    ("ventouses", 8, 10),
    ("convoyeur", 9, 11),
    ("M221", 10, 12),
    ("vidange", 11, 13),
]
triees = sorted(taches, key=lambda t: t[2])
gardees = []
fin = 0
for nom, d, f in triees:
    if d >= fin:
        gardees.append((nom, d, f))
        fin = f
print("tâches triées par fin :",
      [(t[0], str(t[1]) + "h-" + str(t[2]) + "h") for t in triees])
print("planning retenu :",
      [(g[0], str(g[1]) + "h-" + str(g[2]) + "h") for g in gardees], "->",
      len(gardees), "taches")
```

**Étape 4, lire le résultat.** Rendu de 43 € = 4 unités (20, 20, 2, 1) — optimal. Planning : ventouses [8h,10h] et M221 [10h,12h] → 2 tâches. C'est le maximum : trois tâches de 2 h demandent 6 h, et la plage de 8 h à 13 h n'en compte que 5.

![Rendu de 43 € en 4 unités (20 + 20 + 2 + 1) et planning retenu : ventouses 8h-10h puis contrôle M221 10h-12h, 2 tâches sur 4](img/06-exemple.svg)

**Sur le schéma.**

- **Lecture.** Le rendu de 43 € compte 4 unités, somme 43 € ✓ ; le planning enchaîne [8h,10h] puis [10h,12h] sans chevauchement (10 ≥ 10) ✓.
- **Vérification.** 20 + 20 + 2 + 1 = 43 ✓ ; aucune tâche écartée ne tient dans un créneau libre : [9h,11h] chevauche [8h,10h] et [10h,12h] ; [11h,13h] chevauche [10h,12h] ✓.
- **Interprétation.** Le glouton a trouvé le minimum d'unités et le maximum de tâches : ici, il est optimal.

**Étape 5, interpréter pour l'atelier.** La caisse rend la monnaie sans réfléchir (système canonique) ; le planning de maintenance de la cellule tient de 8 h à 12 h avec 2 interventions bien placées.

# Pièges classiques

> **Piège classique** : croire que « glouton » = « optimal » toujours. Contre-exemple : système d'unités [4, 3, 1], montant 6 € → glouton : 4 + 1 + 1 = 3 unités, mais 3 + 3 = 2 unités est mieux. **Détection** : chercher un contre-exemple chiffré avant de valider un glouton.

> **Piège n°2** : dans la sélection d'activités, trier par **début** croissant au lieu de par **fin** croissante. Trier par début ne garantit pas l'optimalité (la première tâche peut être très longue et bloquer tout). **Détection** : trier par fin croissante, c'est la règle démontrée.

> **Piège n°3** : appliquer le glouton par ratio au sac à dos **0/1** (colis indivisibles) en croyant qu'il est optimal. Contre-exemple : capacité 10 kg, colis A (6 kg, 66 €) et B (5 kg, 50 €) et C (5 kg, 50 €) → ratios A = 11, B = C = 10 €/kg. Le glouton prend A (66 €) puis ne peut plus rien (4 kg restants < 5) → 66 € ; l'optimal est B + C = 100 €. **Détection** : sac 0/1 = programmation dynamique, pas glouton.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rendu de monnaie en euros

**Difficulté : 1/5**

Rendre 87 € avec les unités [20, 10, 5, 2, 1] par le glouton. Quelles unités, combien au total ?

**Solution**

87 = 4×20 + 7 → 20, 20, 20, 20, 5, 2 → 6 unités. (87 − 80 = 7 = 5 + 2.)

```python run
def rendu_glouton(montant, unites):
    reste = montant
    choix = []
    for u in unites:
        while reste >= u:
            choix.append(u)
            reste -= u
    return choix

unites = [20, 10, 5, 2, 1]
choix = rendu_glouton(87, unites)
print("87 € →", choix, "=", len(choix), "unités ; somme =", sum(choix))
```

::: demonstration
**Données.** Montant $m = 87$ €, unités $u_1 > \dots > u_k$.

**On cherche.** Le rendu glouton.

**Raisonnement.** Démonstration directe : on prend le maximum de chaque unité tant que le reste le permet.
**Étape 1.** $q_{20} = \lfloor 87/20 \rfloor = 4$, reste 7.
**Étape 2.** $q_{10} = 0$, $q_5 = 1$ (reste 2), $q_2 = 1$ (reste 0), $q_1 = 0$.

**Conclusion.** Rendu : 4×20 + 5 + 2, soit 6 unités. Analyse d'unités : € = € ✓.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 2 — Pourquoi le système euro est canonique

**Difficulté : 2/5**

Montrer qu'avec les unités [20, 10, 5, 2, 1], on n'a jamais intérêt à prendre 2 unités de valeur $u$ si l'unité de valeur $2u$ existe. En déduire que le glouton est optimal. Vérifier sur les montants 1 à 30 € en Python.

**Solution**

Couples (2u, u) : (20,10), (10,5), (2,1) — 2×10 = 20 ✓, 2×5 = 10 ✓, 2×1 = 2 ✓. Pour 5 et 2 : 2×2 = 4 n'existe pas, mais 5 = 2+2+1 (3 unités) > 1 unité de 5 : prendre le 5 est mieux.

Donc aucune solution optimale ne contient 2 unités remplaçables par une plus grosse. Le glouton respecte cette règle → optimal. Vérification : pour tout $m \in [1, 30]$, le glouton donne le minimum (testé par force brute en Python).

```python run
def rendu_glouton(montant, unites):
    reste = montant
    n = 0
    for u in unites:
        while reste >= u:
            n += 1
            reste -= u
    return n

def min_unites(montant_max, unites):
    # programmation dynamique : minimum d'unités pour chaque montant
    inf = 10 ** 9
    mini = [inf] * (montant_max + 1)
    mini[0] = 0
    for m in range(1, montant_max + 1):
        for u in unites:
            if u <= m:
                mini[m] = min(mini[m], mini[m - u] + 1)
    return mini

unites = [20, 10, 5, 2, 1]
mini = min_unites(50, unites)
ok = all(rendu_glouton(m, unites) == mini[m] for m in range(1, 51))
print("glouton = optimal pour tout m de 1 à 50 € :", ok)
print("exemples : m = 6 →", mini[6], "unité(s) ; m = 43 →", mini[43],
      "unités (glouton :", rendu_glouton(43, unites), ")")
```

::: demonstration
**Données.** Système canonique, montant $m$.

**On cherche.** L'optimalité du glouton.

**Raisonnement.** Démonstration directe : toute solution optimale vérifie la propriété « pas 2 unités remplaçables » ; le glouton produit une telle solution ; il y a unicité du nombre minimal (échange).

**Conclusion.** Le glouton est optimal pour le système euro. Analyse d'unités : sans unité (nombre d'unités).

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 3 — Contre-exemple : système non canonique

**Difficulté : 3/5**

Avec les unités [4, 3, 1], rendre 6 € : que donne le glouton ? Que donne la solution optimale ? Conclure.

**Solution**

Glouton : 4, puis reste 2 → 1, 1 → 3 unités (4+1+1). Optimal : 3+3 = 2 unités. Le glouton **n'est pas optimal** ici : le système [4, 3, 1] n'est pas canonique.

```python run
def rendu_glouton(montant, unites):
    reste = montant
    choix = []
    for u in unites:
        while reste >= u:
            choix.append(u)
            reste -= u
    return choix

unites = [4, 3, 1]
print("glouton pour 6 :", rendu_glouton(6, unites), "=",
      len(rendu_glouton(6, unites)), "unites")
print("optimal : [3, 3] = 2 unités")
```

::: demonstration
**Données.** Unités [4, 3, 1], montant $m = 6$.

**On cherche.** Montrer que le glouton n'est pas optimal.

**Raisonnement.** Démonstration par contre-exemple (raisonnement par l'absurde indirecte).
**Étape 1.** Le glouton rend 4 + 1 + 1 : 3 unités.
**Étape 2.** 3 + 3 = 6 € en 2 unités : strictement mieux.

**Conclusion.** Il existe un montant où le glouton est sous-optimal : le système [4, 3, 1] n'est pas canonique. Analyse d'unités : € ✓.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 4 — Sélection d'activités sur la cellule

**Difficulté : 3/5**

Tâches de maintenance de la cellule de palettisation : A [8h, 10h], B [9h, 11h], C [10h, 12h], D [11h, 13h], E [12h, 14h]. Appliquer le glouton (tri par fin croissante) : quelles tâches retenues ? Le maximum est-il atteint ?

**Solution**

Tri par fin : A (10), B (11), C (12), D (13), E (14). Sélection : A gardée (fin 10) ; B écartée (9 < 10) ; C gardée (10 ≥ 10, fin 12) ; D écartée (11 < 12) ; E gardée (12 ≥ 12, fin 14). Résultat : A, C, E → **3 tâches**, le maximum.

```python run
taches = [
    ("A ventouses", 8, 10),
    ("B convoyeur", 9, 11),
    ("C M221", 10, 12),
    ("D vidange", 11, 13),
    ("E graissage", 12, 14),
]
triees = sorted(taches, key=lambda t: t[2])
gardees = []
fin = 0
for nom, d, f in triees:
    if d >= fin:
        gardees.append(nom)
        fin = f
print("ordre par fin :", [t[0] for t in triees])
print("retenues :", gardees, "->", len(gardees), "tâches (maximum)")
```

::: demonstration
**Données.** Tâches $[d_i\,;\,f_i[$, triées par $f_i$ croissant.

**On cherche.** Montrer que garder la tâche de plus petite fin est sûr.

**Raisonnement.** Démonstration par échange.
**Étape 1.** Soit une solution optimale $O$. Remplace dans $O$ la tâche de plus petite fin par la tâche $A_1$ (fin minimale) : $A_1$ ne chevauche aucune autre tâche de $O$ (car $f_1 \leq f$ pour toute tâche de $O$).
**Étape 2.** La solution reste optimale et contient $A_1$ ; on recommence sur les tâches restantes (récurrence).

**Conclusion.** Le glouton par fin croissante est optimal pour la sélection d'activités. Analyse d'unités : heures (h).

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 5 — Sac à dos fractionnaire du camion

**Difficulté : 4/5**

Le camion de livraison de l'atelier a une capacité $C = 15\,\text{ kg}$. Colis : A (10 kg, 60 €), B (5 kg, 50 €), C (8 kg, 40 €). Appliquer le glouton par ratio $v/m$ décroissant (on peut couper le dernier colis). Quelle valeur chargée ? Quelles fractions ?

**Solution**

Ratios : B = 10 €/kg, A = 6 €/kg, C = 5 €/kg. Ordre : B entier (5 kg, 50 €), A entier (10 kg, 60 €) → 15 kg atteints, C exclu (fraction 0). Valeur totale : 110 €.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C = 15
colis = [
    {"nom": "A", "m": 10, "v": 60},
    {"nom": "B", "m": 5, "v": 50},
    {"nom": "C", "m": 8, "v": 40},
]
tries = sorted(colis, key=lambda c: c["v"] / c["m"], reverse=True)
reste = C
total = 0
for c in tries:
    if c["m"] <= reste:
        frac = 1.0
        reste -= c["m"]
    else:
        frac = reste / c["m"]
        reste = 0
    total += frac * c["v"]
    print(c["nom"], ": fraction", fr(frac, 2), "→ valeur",
          fr(frac * c["v"], 1), "€ ; reste", reste, "kg")
print("valeur totale chargée :", fr(total, 1), "€ pour", C, "kg")
```

::: demonstration
**Données.** Capacité $C$, colis $(m_i, v_i)$, ratios $r_i = v_i/m_i$.

**On cherche.** La valeur du glouton par ratio.

**Raisonnement.** Démonstration par échange.
**Étape 1.** Toute solution optimale peut être supposée triée par ratio décroissant (sinon échanger deux colis améliore ou égale).
**Étape 2.** Le glouton prend le maximum possible de chaque colis dans cet ordre : c'est exactement la contrainte de capacité remplie au mieux.

**Conclusion.** Le glouton par ratio est optimal pour le sac à dos fractionnaire. Analyse d'unités : v en €, m en kg, ratio en €/kg ✓.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 6 — Sac à dos 0/1 : le glouton échoue

**Difficulté : 4/5**

Capacité $C = 10\,\text{ kg}$. Colis indivisibles : A (6 kg, 66 €), B (5 kg, 50 €), C (5 kg, 50 €). Le glouton par ratio prend A (ratio 11) puis ne peut plus rien (reste 4 kg < 5 kg). Quelle valeur ? Quelle est la solution optimale ? Conclure.

**Solution**

Glouton : A seul → 66 €. Optimal : B + C = 10 kg, 100 €. Le glouton **n'est pas optimal** pour le sac à dos 0/1 (colis indivisibles) : il faut la programmation dynamique.

```python run
C = 10
colis = [
    {"nom": "A", "m": 6, "v": 66},
    {"nom": "B", "m": 5, "v": 50},
    {"nom": "C", "m": 5, "v": 50},
]
tries = sorted(colis, key=lambda c: c["v"] / c["m"], reverse=True)
reste = C
total = 0
pris = []
for c in tries:
    if c["m"] <= reste:
        pris.append(c["nom"])
        reste -= c["m"]
        total += c["v"]
print("glouton 0/1 :", pris, "->", total, "€, reste", reste, "kg")
print("optimal : B + C = 10 kg → 100 € (meilleur que le glouton)")
```

::: demonstration
**Données.** Capacité $C = 10$, colis indivisibles.

**On cherche.** Un contre-exemple au glouton.

**Raisonnement.** Démonstration par contre-exemple.
**Étape 1.** Glouton (ratio A = B = C = 10 €/kg, A premier) : A, reste 4 kg, B et C exclus → 60 €.
**Étape 2.** B + C = 10 kg exactement → 100 € > 60 €.

**Conclusion.** Pour le sac à dos 0/1, le glouton par ratio n'est pas optimal. Analyse d'unités : kg, € ✓.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

## Exercice 7 — Planning de la cellule et chargement du camion (exercice pivot : glouton)

**Difficulté : 5/5**

L'automate M221 de la cellule de palettisation planifie sa maintenance de 8 h à 14 h et le chargement du camion de livraison.

![La cellule de palettisation et les deux problèmes gloutons : 1. planning des 5 tâches (frise 8h-14h, le glouton retient A, C, E = 3 tâches). 2. camion de 15 kg avec les colis A (10 kg, 60 €), B (5 kg, 50 €), C (8 kg, 40 €) : le glouton fractionnaire charge B + A = 110 €](img/06-pivot-planning.svg)

Partie 1 — Planning : tâches A [8h,10h], B [9h,11h], C [10h,12h], D [11h,13h], E [12h,14h]. Quelles tâches le glouton retient-il ? Est-ce le maximum ?

Partie 2 — Camion : capacité 15 kg ; colis A (10 kg, 60 €), B (5 kg, 50 €), C (8 kg, 40 €), à prendre **en entier ou pas** (sac 0/1). Le glouton par ratio donne combien ? Quelle est la solution optimale ? Quelle leçon en tirer ?

**Rappel.** [Le chapitre 5](05-tris-complexite.md) a donné le tri en $O(n \log n)$ (`sorted`), utilisé ici pour trier par fin et par ratio ; la règle du tri par fin a servi dans l'exercice 4.

**Solution**

Partie 1 : le glouton retient A, C, E (3 tâches) — c'est le maximum (exercice 4).

Partie 2 : ratios A = 6, B = 10, C = 5 €/kg. Ordre : B, A, C. Glouton 0/1 : B (5 kg, 50 €), puis A (10 kg, 60 €) → 15 kg pleins, C exclu → **110 €**.

Les autres combinaisons : A + C = 18 kg > 15 kg (impossible), B + C = 13 kg pour 90 €. L'optimal 0/1 est donc A + B = 110 € : ici le glouton **est** optimal. Le contre-exemple de l'exercice 6 montre que ce n'est pas toujours le cas.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# Partie 1 : planning glouton
taches = [("A", 8, 10), ("B", 9, 11), ("C", 10, 12), ("D", 11, 13),
          ("E", 12, 14)]
triees = sorted(taches, key=lambda t: t[2])
gardees = []
fin = 0
for nom, d, f in triees:
    if d >= fin:
        gardees.append(nom)
        fin = f
print("planning :", gardees, "->", len(gardees), "tâches (maximum)")

# Partie 2 : camion 0/1, glouton par ratio puis comparaison exhaustive
C = 15
colis = [("A", 10, 60), ("B", 5, 50), ("C", 8, 40)]
tries = sorted(colis, key=lambda c: c[2] / c[1], reverse=True)
reste = C
total = 0
pris = []
for nom, m, v in tries:
    if m <= reste:
        pris.append(nom)
        reste -= m
        total += v
print("glouton 0/1 :", pris, "->", total, "EUR")

# comparaison exhaustive (3 colis -> 8 sous-ensembles)
import itertools
best = (0, [])
for r in range(4):
    for combi in itertools.combinations(colis, r):
        m = sum(c[1] for c in combi)
        if m <= C:
            v = sum(c[2] for c in combi)
            if v > best[0]:
                best = (v, [c[0] for c in combi])
print("optimal 0/1 :", best[1], "->", best[0],
      "€ ; le glouton est optimal ici :", best[0] == total)
```

::: demonstration
**Données.** 5 tâches, camion de 15 kg, 3 colis indivisibles.

**On cherche.** Le planning glouton et la valeur du chargement.

**Raisonnement.** Démonstration directe + contre-vérification exhaustive.
**Étape 1.** Planning : tri par fin, sélection gloutonne → A, C, E (3 tâches, maximum d'après le théorème d'échange).
**Étape 2.** Ratios : B (10) > A (6) > C (5). Glouton : B + A = 15 kg, 110 €.
**Étape 3.** Comparaison exhaustive des 8 sous-ensembles : le max est A + B = 110 € → le glouton est optimal **ici** (mais pas en général, cf. exercice 6).

**Conclusion.** Planning : A, C, E ; chargement : A + B, 110 €. Analyse d'unités : heures (h), kg, € ✓.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)
:::

**Un glouton est une heuristique rapide : il faut toujours vérifier, par une preuve ou un contre-exemple, qu'il est optimal pour le problème traité.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel est le principe d'un algorithme glouton ?
2. Comment rendre 9 € avec 5, 2 et 1 € ?
3. Comment trier des tâches avant de les choisir ?
4. Le glouton est-il toujours optimal ?
5. Dans quel cas le tri par ratio est-il optimal pour un camion ?

**Solution**

1. Prendre le meilleur choix du moment, sans revenir en arrière. À revoir : [Le principe glouton](#le-principe-glouton).
2. $5 + 2 + 2$, soit 3 pièces ou billets. À revoir : [Le rendu de monnaie glouton](#le-rendu-de-monnaie-glouton).
3. Par heure de fin croissante. À revoir : [La sélection d'activités](#la-selection-d-activites).
4. Non : avec 4, 3 et 1, il rend 6 en 3 unités au lieu de 2. À revoir : [Exercice 3 — Contre-exemple : système non canonique](#exercice-3-contre-exemple-systeme-non-canonique).
5. Quand on peut couper un colis. À revoir : [Le sac à dos fractionnaire](#le-sac-a-dos-fractionnaire).

## L'essentiel

- Glouton = à chaque étape, le **choix localement optimal**, sans revenir en arrière :
  - $\boldsymbol{q_i = \left\lfloor \dfrac{r_{i-1}}{u_i} \right\rfloor}$ (rendu de monnaie)
- Rendu de monnaie : optimal si le système est **canonique** (euro [20, 10, 5, 2, 1]). Pas toujours sinon ([4, 3, 1] : 6 = 4+1+1 en 3 unités, mais 3+3 en 2).
- Sélection d'activités : trier par **fin croissante**, garder si $d_i \geq f_{\text{dernière}}$ — **optimal** (théorème d'échange) :
  - $\boldsymbol{\text{garder } A_i \text{ si } d_i \geq f_{\text{dernière gardée}}}$
- Sac à dos fractionnaire : trier par **ratio** $v_i/m_i$ décroissant — **optimal**. Sac à dos 0/1 : le glouton **n'est pas** optimal (contre-exemple : capacité 10, A(6 kg, 66 €) vs B+C(5+5 kg, 100 €)).
- Toujours vérifier : preuve d'optimalité ou contre-exemple chiffré.
- Image mentale : le glouton prend la plus grosse part du gâteau à chaque bouchée, sans regarder la suite.
- En atelier GMP : caisse de l'atelier (rendu canonique), planning de maintenance de la cellule de palettisation, chargement du camion de livraison.

# Récapitulatif / antisèche

| Ce que je veux faire | Stratégie gloutonne | Optimal ? | Section |
|---|---|---|---|
| Rendre la monnaie | plus grosse unité d'abord | oui si système canonique | Exercices 1–3 |
| Planifier des tâches sans chevauchement | tri par fin croissante | oui (théorème d'échange) | Exercice 4 |
| Remplir un camion (colis coupables) | tri par ratio v/m décroissant | oui (fractionnaire) | Exercice 5 |
| Remplir un camion (colis entiers) | idem | non en général (contre-exemple) | Exercice 6 |
| Planning + chargement de la cellule | les deux gloutons | vérifié au cas par cas | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : algorithmes gloutons, rendu de monnaie, sac à dos.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Greedy Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf) : choix de tâches et preuve par échange.
- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : algorithmes gloutons.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — algorithmes gloutons expliqués (rendu de monnaie, activités), première NSI](https://www.youtube.com/results?search_query=algorithme+glouton+rendu+monnaie+selection+activites+NSI+premiere)
- [YouTube — sac à dos fractionnaire et 0/1, première NSI](https://www.youtube.com/results?search_query=sac+a+dos+fractionnaire+0+1+algorithme+glouton+NSI)
