---
id: Timmy-MAT-TLE-DENO-004
titre: Dénombrement et combinaisons, compter sans tout écrire
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, dénombrement, combinaison, factorielle, pascal, anniversaire]
ordre: 4
resume: Combien de codes à quatre chiffres, de podiums, d'équipes de trois ? Compter un par un est long, et l'on en oublie toujours. Ce cours apprend à poser deux questions simples, l'ordre et la répétition, puis à choisir la bonne formule. Il finit par le paradoxe des anniversaires.
---

> **Fil rouge 4 (statistiques et probabilités)** · **Vient de** : [probabilités simples](../../mathematiques/fil-4-statistiques/probabilites-simples.md), [raisonnement par récurrence](01-raisonnement-par-recurrence.md) · **Sert à** : [loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · section « Combinatoire et dénombrement » : principes additif et multiplicatif, k-uplets, permutations, combinaisons, relation et triangle de Pascal

**À la fin de ce cours, vous saurez :**

- multiplier ou additionner des choix (exercice 1) ;
- distinguer liste, podium et équipe (exercices 2 et 3) ;
- calculer un nombre de combinaisons (exercices 4 et 5) ;
- utiliser le triangle de Pascal (exercice 6) ;
- calculer la chance d'un anniversaire commun (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un menu, un arbre

Un restaurant propose 3 entrées, 4 plats et 2 desserts. Combien de menus ? Pour chaque entrée, 4 plats. Pour chaque plat, 2 desserts. On **multiplie** : $3 \times 4 \times 2 = 24$.

Et si l'on ne prend qu'**une** chose, une entrée **ou** un dessert ? On **additionne** : $3 + 2 = 5$.

![Arbre des menus : trois entrées, puis quatre plats pour chacune](img/deno-arbre.svg)

**Sur le schéma.**

- **Première étape.** Trois branches.
- **Deuxième étape.** Quatre branches sur chacune : 12 bouts.
- **Interprétation.** Chaque étape multiplie le nombre de chemins. Avec les 2 desserts, on arrive à 24.

::: facile
« Et » : je multiplie.
« Ou » : j'additionne.
:::

## Deux questions suffisent

Devant un problème, posez toujours deux questions.

1. **L'ordre compte-t-il ?** Un podium, oui. Une équipe, non.
2. **Peut-on répéter ?** Un code, oui : 7777 existe. Un podium, non : personne ne gagne deux médailles.

::: facile
Un podium : l'ordre compte.
Une équipe : l'ordre est sans importance.
Un code : on peut répéter un chiffre.
:::

## Pourquoi une équipe se compte autrement

Avec Ana, Bilal et Chloé, on fait **une** équipe et **six** podiums : ABC, ACB, BAC, BCA, CAB, CBA. Si vous comptez les podiums, chaque équipe est comptée six fois. Il faut donc diviser par six.

::: facile
3 personnes : 1 équipe.
3 personnes : 6 podiums.
Podiums divisés par 6 : j'obtiens les équipes.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| k-uplet | liste ordonnée de $k$ éléments, répétition permise | le code 7274 |
| Permutation | tous les éléments, rangés dans un ordre | 5 livres sur une étagère |
| Factorielle $n!$ | $n \times (n-1) \times \dots \times 1$ | $5! = 120$ |
| Combinaison | un groupe de $k$ éléments, sans ordre | une équipe de 3 |
| $\dbinom{n}{k}$ | nombre de combinaisons, lu « $k$ parmi $n$ » | $\dbinom{3}{2} = 3$ |

::: facile
Liste : avec un ordre.
Combinaison : un sac, sans ordre.
Factorielle : on multiplie en descendant jusqu'à 1.
:::

# Les formules

## Les listes

On prend $k$ éléments parmi $n$.

| Situation | Ordre | Répétition | Nombre |
|---|---|---|---|
| Code à $k$ caractères | oui | oui | $n^k$ |
| Podium de $k$ places | oui | non | $n \times (n-1) \times \dots \times (n-k+1)$ |
| Rangement des $n$ éléments | oui | non | $n!$ |
| Équipe de $k$ personnes | non | non | $\dbinom{n}{k}$ |

Par convention, $0! = 1$ : il y a une seule façon de ranger une étagère vide.

## Les combinaisons

Pour $0 \leq k \leq n$ :

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

::: demonstration Le nombre de combinaisons

**Données.** Un ensemble de $n$ éléments, et un entier $k$ avec $1 \leq k \leq n$.

**On cherche.** Le nombre $\dbinom{n}{k}$ de groupes de $k$ éléments.

**Raisonnement.** Démonstration directe : on compte les podiums de deux façons.

:::: calcul Deux façons de compter les podiums
- [3] Première façon : $n$ choix, puis $n-1$, jusqu'à $n-k+1$. Ce produit vaut $\dfrac{n!}{(n-k)!}$.
- [3] Deuxième façon : on choisit le groupe, puis on range ses $k$ éléments. On trouve $\dbinom{n}{k} \times k!$.
- [4] Les deux nombres sont égaux : $\dbinom{n}{k} \times k! = \dfrac{n!}{(n-k)!}$.
- [1] On divise par $k!$ :

  $$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

::::

**Conclusion.** C'est un nombre entier, sans unité. Pour $k = 0$, la formule donne 1 : le groupe vide.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

Trois valeurs à savoir sans calcul : $\dbinom{n}{0} = 1$, $\dbinom{n}{1} = n$ et $\dbinom{n}{2} = \dfrac{n(n-1)}{2}$.

La **symétrie** aide aussi : $\dbinom{n}{k} = \dbinom{n}{n-k}$. Choisir 3 présents sur 20, c'est choisir 17 absents.

## Le triangle de Pascal

Pour $1 \leq k \leq n - 1$ :

$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$

::: demonstration La relation de Pascal

**Données.** Un groupe de $n$ personnes, avec $1 \leq k \leq n-1$. On y repère une personne, Ana.

**On cherche.** À compter les équipes de $k$ personnes, avec ou sans Ana.

**Raisonnement.** Raisonnement par disjonction de cas : toute équipe contient Ana, ou ne la contient pas.

:::: calcul Avec Ana, ou sans elle
- [3] Avec Ana : il reste $k-1$ places pour $n-1$ personnes, soit $\dbinom{n-1}{k-1}$ équipes.
- [3] Sans Ana : il reste $k$ places pour $n-1$ personnes, soit $\dbinom{n-1}{k}$ équipes.
- [4] Aucune équipe n'est dans les deux cas : on additionne.
- [1] On obtient le total :

  $$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$

::::

**Conclusion.** Chaque nombre du triangle est la somme des deux nombres placés au-dessus. Aucune unité.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

![Triangle de Pascal : 4 et 6 donnent 10 à la ligne suivante](img/deno-pascal.svg)

**Sur le schéma.**

- **Ligne $n$.** Les nombres $\dbinom{n}{0}$ à $\dbinom{n}{n}$, de gauche à droite.
- **En rouge.** $4 + 6 = 10$, donc $\dbinom{5}{2} = 10$.
- **Interprétation.** On construit les combinaisons avec des additions seulement.

## Toutes les parties d'un ensemble

Un ensemble de $n$ éléments a $2^n$ parties. Pour chaque élément, on répond « oui » ou « non » : 2 choix, $n$ fois. En rangeant les parties selon leur taille, on obtient $\dbinom{n}{0} + \dbinom{n}{1} + \dots + \dbinom{n}{n} = 2^n$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Probabilités simples<br/>(3e et Seconde)"] --> C["Dénombrement<br/>(Terminale)"]
    B["Récurrence<br/>(Terminale)"] --> C
    C --> D["Loi binomiale<br/>(Première et Terminale)"]
```

# Exemple travaillé

**Un club de 12 membres.** Il élit un bureau : une présidence, un secrétariat et une trésorerie. Il choisit aussi 3 personnes pour tenir un stand.

**Étape 1, le bureau.** L'ordre compte : les trois rôles sont différents. Personne n'a deux rôles.

**Étape 2, compter.** $12 \times 11 \times 10 = 1\,320$ bureaux possibles.

**Étape 3, le stand.** L'ordre ne compte pas : les trois personnes font la même chose.

**Étape 4, compter.** $\dbinom{12}{3} = \dfrac{1\,320}{3!} = \dfrac{1\,320}{6} = 220$ équipes.

**Étape 5, une condition.** Il y a 7 filles et 5 garçons. On veut 2 filles **et** 1 garçon : $\dbinom{7}{2} \times \dbinom{5}{1} = 21 \times 5 = 105$ équipes.

**Étape 6, contrôler.** On fait la somme de tous les cas : 35 équipes de 3 filles, 105, 70 avec une seule fille, et 10 sans fille. Total : 220. Le compte est bon.

```python run
from itertools import combinations, permutations
from math import comb, perm

club = ["F"] * 7 + ["G"] * 5
people = range(12)
print("bureaux :", len(list(permutations(people, 3))),
      "=", perm(12, 3))
teams = list(combinations(people, 3))
print("équipes :", len(teams), "=", comb(12, 3))

for girls in range(4):
    count = sum(1 for team in teams
                if [club[p] for p in team].count("F") == girls)
    formula = comb(7, girls) * comb(5, 3 - girls)
    print(f"{girls} fille(s) : {count} = {formula}")
```

# Pièges classiques

> **Piège classique** : compter une équipe comme un podium. **Copie fautive :** « $12 \times 11 \times 10$ équipes. » **Diagnostic :** chaque équipe est comptée 6 fois. **Correction :** diviser par $3!$.

> **Piège n°2** : confondre « et » avec « ou ». **Copie fautive :** « 2 filles et 1 garçon : $21 + 5$. » **Diagnostic :** pour chaque paire de filles, il y a 5 garçons possibles. **Correction :** multiplier.

> **Piège n°3** : simplifier les factorielles de travers. **Copie fautive :** « $\dfrac{10!}{5!} = 2!$. » **Diagnostic :** $\dfrac{10!}{5!} = 10 \times 9 \times 8 \times 7 \times 6 = 30\,240$. **Correction :** écrire les facteurs, puis barrer.

> **Piège n°4** : additionner des cas qui se recoupent. **Copie fautive :** « Codes avec un 7 au début, plus codes avec un 7 à la fin. » **Diagnostic :** 7007 est compté deux fois. **Correction :** retirer les codes comptés deux fois.

> **Piège n°5** : traiter « au moins un » cas par cas. **Copie fautive :** une longue somme, avec un oubli. **Diagnostic :** le contraire est « aucun », bien plus simple. **Correction :** total moins « aucun ».

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — S'habiller

**Difficulté : 1/5**

**Énoncé.** Vous avez 5 hauts, 3 pantalons, 2 jupes et 2 paires de chaussures.

1. Combien de choix pour le bas, pantalon ou jupe ?
2. Combien de tenues complètes ?

**Solution**

1. **5.** « Ou » : $3 + 2$.
2. **50.** « Et » : $5 \times 5 \times 2$.

## Exercice 2 — Des codes

**Difficulté : 2/5**

**Énoncé.** Un code de téléphone a 4 chiffres, de 0 à 9.

1. Combien de codes existent ?
2. Combien ont quatre chiffres différents ?
3. On passe à 6 chiffres. Par combien le nombre de codes est-il multiplié ?

**Solution**

1. **10 000.** $10^4$ : l'ordre compte et la répétition est permise.
2. **5 040.** $10 \times 9 \times 8 \times 7$.
3. **Par 100.** $10^6 = 1\,000\,000$. Deux chiffres de plus, et l'essai de tous les codes prend cent fois plus de temps.

## Exercice 3 — Quel modèle ?

**Difficulté : 3/5**

**Énoncé.** Donnez le modèle, puis le nombre.

1. Trois gagnants d'un même lot, parmi 30 élèves.
2. Une médaille d'or, une d'argent, une de bronze, parmi 30 coureurs.
3. L'ordre de passage de 6 exposés.
4. Les réponses possibles à un questionnaire de 10 questions vrai ou faux.

**Solution**

1. **Combinaison : 4 060.** $\dbinom{30}{3} = \dfrac{30 \times 29 \times 28}{6}$.
2. **Podium : 24 360.** $30 \times 29 \times 28$.
3. **Permutation : 720.** $6!$.
4. **10-uplet : 1 024.** $2^{10}$.

## Exercice 4 — Les poignées de main

**Difficulté : 3/5**

**Énoncé.** Dans une réunion, chacun serre la main de tous les autres, une fois.

1. Combien de poignées de main pour 10 personnes ?
2. On en a compté 66. Combien étaient-elles ?
3. Pourquoi une grande équipe a-t-elle du mal à communiquer ?

**Solution**

1. **45.** $\dbinom{10}{2} = \dfrac{10 \times 9}{2}$.
2. **12 personnes.** $\dfrac{n(n-1)}{2} = 66$, soit $n(n-1) = 132 = 12 \times 11$.
3. **Le nombre de paires grandit comme le carré.** Deux fois plus de personnes : environ quatre fois plus d'échanges.

## Exercice 5 — Au moins un

**Difficulté : 4/5**

**Énoncé.** Un carton contient 20 ampoules, dont 3 en panne. Vous en prenez 4 au hasard, d'un seul coup.

1. Combien de tirages possibles ?
2. Combien ne contiennent aucune ampoule en panne ?
3. Quelle est la probabilité d'avoir **au moins une** ampoule en panne ?

**Solution**

1. **4 845.** $\dbinom{20}{4}$.
2. **2 380.** On prend les 4 parmi les 17 bonnes : $\dbinom{17}{4}$.
3. **0,51.** $1 - \dfrac{2\,380}{4\,845} \approx 0{,}509$. Une fois sur deux, vous découvrez le problème.

## Exercice 6 — Les chemins d'une ville

**Difficulté : 4/5**

**Énoncé.** Les rues d'une ville forment un quadrillage. Pour aller à la gare, il faut faire 4 pas vers l'est (E) et 3 pas vers le nord (N), dans l'ordre que l'on veut.

1. Écrivez deux chemins avec des lettres.
2. Combien de chemins existent ?
3. À chaque carrefour, on note le nombre de chemins qui y mènent. Quelle règle trouvez-vous ?

**Solution**

1. **EEEENNN et ENENENE**, par exemple.
2. **35.** Un chemin est un mot de 7 lettres. On choisit la place des 3 N : $\dbinom{7}{3} = 35$.
3. **La règle de Pascal.** On arrive à un carrefour par l'ouest ou par le sud : on additionne les deux nombres. Le quadrillage est un triangle de Pascal couché.

![Quadrillage des rues, avec le nombre de chemins à chaque carrefour](img/deno-ex-ville.svg)

**Sur le schéma.**

- **Nombres.** Le nombre de chemins depuis le départ.
- **Chemin rouge.** L'un des 35 chemins.
- **Interprétation.** $15 + 20 = 35$ : les deux dernières rues donnent le total.

## Exercice 7 — Le même anniversaire (exercice pivot : probabilités)

**Difficulté : 5/5**

**Énoncé.** Dans une classe, deux élèves ont-ils le même anniversaire ? On suppose que l'année a 365 jours, tous aussi probables.

**Rappel.** Le cours [probabilités simples](../../mathematiques/fil-4-statistiques/probabilites-simples.md) donne deux outils. Quand tous les résultats sont aussi probables, $P(A) = \dfrac{\text{cas favorables}}{\text{cas possibles}}$. Et l'événement contraire vérifie $P(A) = 1 - P(\overline{A})$.

1. À votre avis, à partir de combien d'élèves a-t-on plus d'une chance sur deux ?
2. Trouvez la probabilité $p_n$ qu'au moins deux élèves sur $n$ aient le même anniversaire.
3. Calculez $p_3$, puis $p_{23}$ et $p_{30}$ avec le programme.
4. Pourquoi notre intuition se trompe-t-elle ?

**Solution**

1. **Notez votre idée.** Beaucoup de gens répondent 183, la moitié de 365.

2. **On compte le contraire : tous différents.**

::: demonstration

**Données.** $n$ élèves, avec $2 \leq n \leq 365$. Une liste de dates est un $n$-uplet de jours.

**On cherche.** La probabilité $p_n$ d'au moins une date commune.

**Raisonnement.** Démonstration directe : on passe par l'événement contraire, « toutes les dates sont différentes ».

:::: calcul Compter les listes sans répétition
- [3] Listes possibles : $365^n$, car la répétition est permise.
- [3] Listes sans répétition : $365 \times 364 \times \dots \times (365 - n + 1)$.
- [4] Le contraire a donc pour probabilité $\dfrac{365}{365} \times \dfrac{364}{365} \times \dots \times \dfrac{365 - n + 1}{365}$.
- [1] On prend le complément à 1 :

  $$p_n = 1 - \frac{365 \times 364 \times \dots \times (365 - n + 1)}{365^n}$$

::::

**Conclusion.** $p_n$ est une probabilité, sans unité, entre 0 et 1.

:::

3. **0,008, puis 0,507 et 0,706.** Avec 23 élèves, on dépasse déjà une chance sur deux.

4. **On pense à soi, au lieu de penser aux paires.** 23 élèves forment $\dbinom{23}{2} = 253$ paires. Chacune a une petite chance de tomber juste.

![Probabilité d'un anniversaire commun selon le nombre d'élèves](img/deno-ex-anniversaire.svg)

**Sur le graphe.**

- **Courbe bleue.** La probabilité monte très vite.
- **Point rouge.** 23 élèves : une chance sur deux.
- **Interprétation.** À 60 élèves, une date commune est presque certaine.

```python run
from math import comb


def shared_birthday(size, days=365):
    all_different = 1.0
    for rank in range(size):
        all_different *= (days - rank) / days
    return 1 - all_different


for size in (3, 10, 22, 23, 30, 60):
    chance = f"{shared_birthday(size):.3f}".replace(".", ",")
    print(f"{size:2} élèves, {comb(size, 2):4} paires :"
          f" probabilité {chance}")
```

**Ce que cela représente.**

- **Données.** 23 élèves et 365 jours.
- **Méthode.** On calcule le contraire : $p_{23} = 1 - 0{,}493$.
- **Résultat.** $p_{23} \approx 0{,}507$.
- **Interprétation.** Le même calcul sert en sécurité informatique : il dit quand deux empreintes numériques risquent d'être égales.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les deux questions à poser ?
2. Quand multiplie-t-on ?
3. Pourquoi divise-t-on par $k!$ ?
4. Comment construire le triangle de Pascal ?
5. Où ces nombres servent-ils ensuite ? Quel cours lire ?

**Solution**

1. **L'ordre compte-t-il ? Peut-on répéter ?** À revoir : [Deux questions suffisent](#deux-questions-suffisent).
2. **Quand les choix s'enchaînent : « et ».** À revoir : [Un menu, un arbre](#un-menu-un-arbre).
3. **Chaque groupe a été compté $k!$ fois.** À revoir : [Les combinaisons](#les-combinaisons).
4. **On additionne les deux nombres du dessus.** À revoir : [Le triangle de Pascal](#le-triangle-de-pascal).
5. **Dans la loi binomiale.** À revoir : [probabilités conditionnelles et binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md).

## L'essentiel

- « Et » multiplie, « ou » additionne des cas séparés.
- Avec ordre : un podium. Sans ordre : une équipe.
- « Au moins un » : total moins « aucun ».
- Trois formules à connaître :
  - $\boldsymbol{\dbinom{n}{k} = \dfrac{n!}{k!(n-k)!}}$
  - $\boldsymbol{\dbinom{n}{2} = \dfrac{n(n-1)}{2}}$
  - $\boldsymbol{2^n}$ parties dans un ensemble de $n$ éléments
- Image mentale : le podium et l'équipe.

# Récapitulatif / antisèche

| Mots de l'énoncé | Modèle | Nombre |
|---|---|---|
| code, réponses, lancers | k-uplet | $n^k$ |
| podium, rôles différents | liste sans répétition | $\dfrac{n!}{(n-k)!}$ |
| ranger, ordre de passage | permutation | $n!$ |
| équipe, main de cartes, tirage d'un coup | combinaison | $\dbinom{n}{k}$ |
| au moins un | contraire | total − aucun |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm) : les contenus et les démonstrations attendus.

## Vidéos et liens

- [Vidéos : dénombrement et combinaisons (YouTube)](https://www.youtube.com/results?search_query=denombrement+combinaisons+terminale+specialite+cours)
- [Raisonnement par récurrence](01-raisonnement-par-recurrence.md) : une autre façon de prouver qu'un ensemble a $2^n$ parties.
