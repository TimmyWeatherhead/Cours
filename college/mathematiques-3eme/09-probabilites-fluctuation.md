---
id: Timmy-MAT-3EM-PFLU-001
titre: Probabilités et fluctuation d'échantillonnage
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, probabilités, événements, arbre, fluctuation d'échantillonnage, contrôle qualité]
ordre: 9
resume: Trois portes, une voiture et deux chèvres. Vous choisissez une porte, l'animateur en ouvre une autre et montre une chèvre. Faut-il changer d'avis ? Presque tout le monde se trompe, même des professeurs. Ce cours apprend à compter les chances, à les vérifier en répétant l'expérience, et à se méfier de son intuition.
---

> **Fil rouge 4 (données et hasard)** · **Vient de** : [statistiques](08-statistiques.md), [fractions](02-nombres-rationnels-calcul-fractionnaire.md) · **Sert à** : [algorithmique](14-algorithmique-programmation.md), [mesures et incertitudes](../physique-chimie-3eme/10-mesures-incertitudes-ordres-grandeur.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · probabilités : expériences aléatoires à une ou deux épreuves, événement contraire, lien entre stabilisation des fréquences et probabilités

**À la fin de ce cours, vous saurez :**

- calculer une probabilité en comptant (exercices 1 et 2) ;
- utiliser l'événement contraire (exercices 2 et 4) ;
- traiter deux épreuves avec un arbre ou un tableau (exercices 3 et 4) ;
- comparer une fréquence et une probabilité (exercices 5 et 6) ;
- mettre votre intuition à l'épreuve (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un nombre entre 0 et 1

On lance un dé. Personne ne peut annoncer le résultat, mais on connaît la liste des possibilités : 1, 2, 3, 4, 5 ou 6. Chaque possibilité est une **issue**.

La **probabilité** mesure les chances d'un événement, entre 0 et 1 :

- 0 pour ce qui est impossible ;
- 1 pour ce qui est certain ;
- 1/2 pour « une chance sur deux ».

![Une échelle de 0 à 1 : obtenir 7 est à 0, obtenir 6 est à un sixième, un nombre pair est à un demi, moins de 7 est à 1](img/hasard-echelle.svg)

**Sur le schéma.**

- **À gauche.** L'événement impossible : faire 7 avec un dé.
- **À droite.** L'événement certain : faire moins de 7.
- **Interprétation.** Un résultat plus grand que 1, ou négatif, signale toujours une erreur de calcul.

::: facile
Un dé a 6 faces.
Une seule face porte le 6.
La probabilité du 6 est 1 sur 6.
C'est un nombre entre 0 et 1.
:::

## Le hasard se calme quand on répète

Avec 10 lancers, on peut avoir zéro fois le 6, ou trois fois. Avec 2 000 lancers, la fréquence du 6 est presque toujours proche de 1/6, soit environ 17 %. On dit que la fréquence se **stabilise**.

Les écarts d'une série à l'autre s'appellent la **fluctuation d'échantillonnage**. Ils sont normaux, et ils sont plus petits quand on répète davantage.

![La fréquence du 6 pour deux séries de lancers : très agitée au début, puis proche de 0,167](img/hasard-frequence.svg)

**Sur le graphique.**

- **À gauche.** Peu de lancers : les courbes s'agitent.
- **À droite.** Beaucoup de lancers : elles se rapprochent de la ligne verte.
- **Interprétation.** La probabilité dit ce qui se passe **à la longue**, pas au prochain lancer.

::: facile
Avec 10 lancers, tout peut arriver.
Avec 2 000 lancers, le 6 sort environ 1 fois sur 6.
Plus on répète, plus c'est régulier.
:::

## Le dé n'a pas de mémoire

Vous venez de faire trois fois 6. La probabilité du 6 au lancer suivant est toujours 1/6. Le dé ne sait pas ce qui s'est passé avant, et il n'a rien à « rattraper ».

::: facile
Le dé a donné 3 fois le 6.
Au lancer suivant, il a encore 6 faces.
La chance reste 1 sur 6.
:::

# Les formules

## Compter les cas

Quand toutes les issues ont la même chance :

$$P = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$$

Attention : cette formule est fausse si les issues n'ont pas la même chance.

## L'événement contraire

L'événement contraire de $A$ est « $A$ ne se produit pas ». On le note $\overline{A}$.

$$P(\overline{A}) = 1 - P(A)$$

**Ce que cela représente.**

- **Données.** On annonce 30 % de risque de pluie.
- **Résultat.** $1 - 0{,}30 = 0{,}70$.
- **Interprétation.** Il y a 70 % de chances qu'il ne pleuve pas.

::: demonstration La probabilité du contraire

**Données.** Une expérience a $n$ issues, qui ont toutes la même chance. L'événement $A$ est réalisé par $k$ d'entre elles.

**On cherche.** La probabilité que $A$ ne se produise pas.

**Raisonnement.** Démonstration directe : on compte les issues restantes.

**Étape 1, compter.** Chaque issue réalise soit $A$, soit son contraire, jamais les deux. Il reste donc $n - k$ issues pour le contraire.

**Étape 2, diviser par le total.**

$$P(\overline{A}) = \frac{n - k}{n}$$

**Étape 3, séparer.** Ce quotient est la différence entre $n$ divisé par $n$, qui vaut 1, et $k$ divisé par $n$, qui est la probabilité de $A$.

**Conclusion.** La probabilité du contraire est $1 - P(A)$. C'est un nombre sans unité, compris entre 0 et 1.

**Source.** [Ministère de l'Éducation nationale, *Comprendre et utiliser des notions élémentaires de probabilités*, ressource de mathématiques du cycle 4, page 2](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathprobabilitedocmaitre563413pdf-77643.pdf) : événements incompatibles et contraires.

:::

## Deux épreuves à la suite

On dessine un **arbre**. Le long d'un chemin, on **multiplie** les probabilités. Si plusieurs chemins conviennent, on **additionne** leurs résultats.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Fréquences<br/>chapitre 8"] --> P["Probabilités<br/>ce cours"]
    F["Fractions<br/>chapitre 2"] --> P
    P --> A["Simulation<br/>chapitre 14"]
    P --> M["Mesures répétées<br/>physique-chimie, chapitre 10"]
```

- **Avant.** La [fréquence](08-statistiques.md) décrit ce qui s'est passé. La probabilité décrit ce à quoi on s'attend.
- **Après.** Un [programme](14-algorithmique-programmation.md) peut répéter une expérience des milliers de fois.

# Exemple travaillé

**La situation.** Onze chevaux numérotés de 2 à 12 font la course. À chaque tour, on lance deux dés, et le cheval qui porte la **somme** avance d'une case. Sur quel cheval parier ?

**Étape 1, une fausse piste.** Il y a 11 sommes possibles, mais elles n'ont pas la même chance. Pour faire 2, il faut 1 et 1. Pour faire 7, il y a plusieurs façons.

**Étape 2, trouver des issues qui ont la même chance.** On regarde les deux dés séparément, un rouge et un bleu : $6 \times 6 = 36$ issues.

**Étape 3, compter pour 7.** 1 et 6, 2 et 5, 3 et 4, 4 et 3, 5 et 2, 6 et 1 : 6 issues. La probabilité est 6/36, soit 1/6.

**Étape 4, comparer.** Pour 12, une seule issue : 1/36. Le cheval 7 avance six fois plus souvent que le cheval 12.

**Étape 5, interpréter.** On parie sur le **7**. Il n'est pas sûr de gagner : c'est simplement le meilleur pari.

![Le tableau des 36 sommes de deux dés : le 7 occupe toute la diagonale](img/hasard-somme.svg)

**Sur le schéma.**

- **Diagonale orange.** Les six façons de faire 7.
- **Coins.** Une seule façon de faire 2 et une seule de faire 12.
- **Interprétation.** Plus la diagonale est longue, plus la somme est fréquente.

```python run
from collections import Counter

sums = Counter(red + blue for red in range(1, 7) for blue in range(1, 7))
for total in range(2, 13):
    ways = sums[total]
    print(f"{total:2} : {'*' * ways:6} {ways}/36")
```

# Pièges classiques

> **Piège classique** : croire que le hasard rattrape.
>
> **Copie fautive.** « Pile est sorti cinq fois, donc face est presque sûr. »
>
> **Diagnostic.** La pièce ne se souvient de rien.
>
> **Correction.** La probabilité de face reste 1/2.

> **Piège n°2** : « ça arrive ou ça n'arrive pas, donc 1/2 ».
>
> **Copie fautive.** « Je gagne ou je perds au loto : une chance sur deux. »
>
> **Diagnostic.** Les deux issues n'ont pas la même chance.
>
> **Correction.** On compte toutes les grilles possibles.

> **Piège n°3** : confondre fréquence et probabilité.
>
> **Copie fautive.** « J'ai eu 3 six sur 10, donc la probabilité est 0,3. »
>
> **Diagnostic.** 0,3 est la **fréquence** de cette série.
>
> **Correction.** La probabilité est 1/6. Dix lancers ne suffisent pas à l'estimer.

> **Piège n°4** : oublier de retirer la première boule.
>
> **Copie fautive.** « Sans remise, la probabilité est 3/8 aux deux tirages. »
>
> **Diagnostic.** Après le premier tirage, il reste 7 boules.
>
> **Correction.** Si la première était rouge, il en reste 2 sur 7.

> **Piège n°5** : additionner le long d'un chemin.
>
> **Copie fautive.** « Deux fois pile : 1/2 + 1/2 = 1. »
>
> **Diagnostic.** Ce serait un événement certain !
>
> **Correction.** On **multiplie** : 1/4.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un lancer de dé

**Difficulté : 1/5**

**Énoncé.** On lance un dé équilibré. Calculez la probabilité :

1. d'obtenir 6 ;
2. d'obtenir un nombre pair ;
3. d'obtenir 5 ou 6 ;
4. de ne pas obtenir 6.

**Solution**

1. 1/6.
2. Les issues sont 2, 4 et 6 : 3/6, soit 1/2.
3. 2/6, soit 1/3.
4. 1 − 1/6 = 5/6.

## Exercice 2 — Le sachet de bonbons

**Difficulté : 2/5**

**Énoncé.** Un sachet contient 5 bonbons à la fraise, 3 au citron et 2 à la menthe. On en prend un sans regarder.

1. Quelle est la probabilité de tomber sur la fraise ?
2. Quelle est celle de ne **pas** tomber sur la menthe ?
3. Une élève dit : « Il y a trois goûts, donc 1/3 pour chacun. » Expliquez son erreur.
4. Combien de bonbons à la menthe faut-il ajouter pour que la menthe ait une chance sur deux ?

**Solution**

1. 5/10, soit 0,5.
2. 1 − 2/10 = 8/10, soit 0,8.
3. Les goûts n'ont pas la même chance. Ce sont les **bonbons** qui ont la même chance.
4. Il y a 8 bonbons d'un autre goût. Il en faut 8 à la menthe : on en ajoute **6**.

## Exercice 3 — Deux enfants

**Difficulté : 3/5**

**Énoncé.** Une famille a deux enfants. On suppose que, pour chaque naissance, fille et garçon ont la même chance.

1. Faites un arbre. Combien de chemins a-t-il ?
2. Quelle est la probabilité d'avoir deux filles ?
3. Quelle est celle d'avoir une fille et un garçon ?
4. Quelle est celle d'avoir au moins une fille ?

**Solution**

1. Quatre chemins, avec F pour fille et G pour garçon : FF, FG, GF, GG. Chacun a une probabilité de 1/2 × 1/2 = 1/4.
2. 1/4.
3. Deux chemins, FG et GF : 1/4 + 1/4 = 1/2.
4. Le contraire est « deux garçons » : 1 − 1/4 = 3/4.

## Exercice 4 — Deux billes sans remise

**Difficulté : 3/5**

**Énoncé.** Une boîte contient 3 billes rouges et 5 bleues. On en tire deux, l'une après l'autre, sans remettre la première.

1. Quelle est la probabilité de tirer deux rouges ?
2. Quelle est celle de tirer deux bleues ?
3. Quelle est celle de tirer au moins une rouge ?

**Solution**

1. La première : 3/8. Il reste 2 rouges sur 7 billes : 2/7. Le produit vaut 6/56, soit 3/28.
2. 5/8 × 4/7 = 20/56, soit 5/14.
3. C'est le contraire de « deux bleues » : 1 − 5/14 = 9/14.

## Exercice 5 — Le stand de la fête

**Difficulté : 3/5**

**Énoncé.** À la fête du collège, une partie coûte 1 €. On lance un dé : si l'on fait 6, on reçoit 5 €. Sinon, on ne reçoit rien.

1. On prévoit 600 parties. Combien de fois le 6 sortira-t-il, à peu près ?
2. Combien le stand encaisse-t-il ? Combien donne-t-il ? Quel est son bénéfice ?
3. Le nombre de 6 sera-t-il exactement celui prévu ?
4. Un ami propose de donner 6 € au lieu de 5 €. Que devient le bénéfice prévu ?

**Solution**

1. $600 \div 6 = 100$ fois.
2. Il encaisse 600 €, donne environ 500 €, et gagne environ **100 €**.
3. Presque jamais exactement 100. On peut avoir 90 ou 112 : c'est la fluctuation.
4. Il donne environ 600 € : le bénéfice est **nul** en moyenne. Le stand peut même perdre de l'argent.

## Exercice 6 — Qui a un dé truqué ?

**Difficulté : 4/5**

**Énoncé.** Tom lance son dé 10 fois et obtient 3 fois le 6. Zoé lance le sien 600 fois et obtient 180 fois le 6.

1. Calculez les deux fréquences.
2. Combien de 6 attendait-on dans chaque cas ?
3. On a fait répéter à un ordinateur l'expérience de Tom avec un dé normal. Dans environ 22 séries sur 100, on obtient au moins 3 fois le 6. Le résultat de Tom est-il étonnant ?
4. Avec un dé normal et 600 lancers, le nombre de 6 se trouve presque toujours entre 75 et 125. Que penser du dé de Zoé ?
5. Tom et Zoé ont la même fréquence. Pourquoi la conclusion est-elle différente ?

**Solution**

1. 0,3 dans les deux cas.
2. $10 \div 6 \approx 1{,}7$ pour Tom, et 100 pour Zoé.
3. **Non** : cela arrive plus d'une fois sur cinq. Rien ne permet d'accuser son dé.
4. 180 est très loin de 125 : son dé est **presque sûrement truqué**.
5. Sur 10 lancers, les grands écarts sont courants. Sur 600, ils deviennent très rares. La taille de la série compte autant que la fréquence.

## Exercice 7 — Les trois portes (exercice pivot : décider)

**Difficulté : 5/5**

**Rappel.** La fréquence d'un résultat est le nombre de fois où il apparaît, divisé par le nombre d'essais. Voir [statistiques](08-statistiques.md).

**Énoncé.** Derrière trois portes se cachent une voiture et deux chèvres. Vous choisissez une porte, qui reste fermée. L'animateur **sait** où est la voiture. Il ouvre toujours une autre porte, et montre toujours une chèvre. Il vous demande alors : « Gardez-vous votre porte, ou changez-vous ? »

1. Beaucoup de gens répondent : « Il reste deux portes, donc une chance sur deux. » Notez votre propre avis.
2. Quelle est la probabilité que votre **premier** choix soit la voiture ?
3. Si votre premier choix est la voiture, que se passe-t-il quand vous changez ?
4. Si votre premier choix est une chèvre, où est la voiture ? Que se passe-t-il quand vous changez ?
5. Déduisez-en la probabilité de gagner en gardant, puis en changeant.
6. Une amie joue avec 100 portes. Elle en choisit une, et l'animateur ouvre 98 portes à chèvre. Que doit-elle faire ? En quoi cela aide-t-il à comprendre ?
7. L'animateur a oublié où est la voiture. Il ouvre une porte au hasard, et tombe par chance sur une chèvre. Le raisonnement tient-il encore ?

**Solution**

1. Votre avis vous appartient : la suite va le tester.

2. Une voiture pour trois portes : **1/3**.

3. Vous quittez la voiture pour une chèvre : vous **perdez**. Cela arrive une fois sur trois.

4. L'animateur a montré l'autre chèvre. La voiture est donc derrière la dernière porte : en changeant, vous **gagnez**. Cela arrive deux fois sur trois.

5. En gardant : 1/3. En changeant : **2/3**. Changer double vos chances.

6. Elle change ! Son premier choix avait une chance sur 100 d'être bon. Dans les 99 autres cas, l'animateur lui montre où est la voiture en évitant une seule porte. Il ne choisit pas au hasard, et c'est ce qui donne l'information.

7. **Non.** S'il ouvre au hasard, il tombe parfois sur la voiture. Quand il montre une chèvre par chance, les deux portes restantes ont la même chance. La réponse dépend de ce que l'animateur **sait**.

![L'arbre des trois portes : un tiers des fois on a choisi la voiture et changer fait perdre, deux tiers des fois on a choisi une chèvre et changer fait gagner](img/hasard-portes.svg)

**Sur le schéma.**

- **Branche du haut.** Bon premier choix : changer fait perdre.
- **Branche du bas.** Mauvais premier choix : changer fait gagner.
- **Interprétation.** La branche du bas est deux fois plus probable.

```python run
import random


def play(change, rng):
    car, choice = rng.randrange(3), rng.randrange(3)
    opened = next(d for d in range(3) if d != choice and d != car)
    if change:
        choice = next(d for d in range(3) if d != choice and d != opened)
    return choice == car


rng = random.Random(3)
for games in (10, 100, 10000):
    keep = sum(play(False, rng) for _ in range(games)) / games
    swap = sum(play(True, rng) for _ in range(games)) / games
    print(f"{games} parties : garder {keep * 100:.0f} %,",
          f"changer {swap * 100:.0f} %")
```

Sur 10 parties, le résultat peut surprendre. Sur 10 000, il ne laisse plus de doute.

**La leçon.** Quand l'intuition et le calcul ne sont pas d'accord, on fait l'expérience, et on la répète **beaucoup** de fois.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Entre quels nombres se trouve toujours une probabilité ?
2. Un sac contient 4 jetons verts et 6 jaunes. Quelle est la probabilité de tirer un vert ?
3. La probabilité de rater le bus est 0,15. Quelle est celle de l'avoir ?
4. On lance deux pièces. Quelle est la probabilité d'avoir deux fois pile ?
5. Cette question vient du chapitre 8. Quelle est la médiane de 4 ; 9 ; 6 ; 1 ; 7 ?

**Solution**

1. **0 et 1.** À revoir : [Un nombre entre 0 et 1](#un-nombre-entre-0-et-1).
2. **4/10**, soit 0,4. À revoir : [Compter les cas](#compter-les-cas).
3. **0,85.** À revoir : [L'événement contraire](#l-evenement-contraire).
4. **1/4.** À revoir : [Deux épreuves à la suite](#deux-epreuves-a-la-suite).
5. **6** : on range 1 ; 4 ; 6 ; 7 ; 9. À revoir : [statistiques](08-statistiques.md).

## L'essentiel

- Une probabilité est un nombre entre 0 et 1.
- Si toutes les issues ont la même chance, on divise les cas favorables par le total.
- Le contraire a pour probabilité 1 moins celle de l'événement :
  - $\boldsymbol{P(\overline{A}) = 1 - P(A)}$
- Sur un arbre, on multiplie le long d'un chemin, on additionne les chemins.
- Quand on répète beaucoup, la fréquence se rapproche de la probabilité.
- Le hasard n'a pas de mémoire.
- Image mentale : les trois portes. Avant de répondre, je compte tous les cas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une probabilité simple | cas favorables ÷ total | Exercice 1 |
| Traiter « ne pas » ou « au moins un » | événement contraire | Exercice 2 |
| Traiter deux épreuves | arbre à quatre chemins | Exercice 3 |
| Tirer sans remettre | changer le total au second tirage | Exercice 4 |
| Prévoir un nombre de réussites | probabilité × nombre d'essais | Exercice 5 |
| Juger un écart | regarder la taille de la série | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Comprendre et utiliser des notions élémentaires de probabilités*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathprobabilitedocmaitre563413pdf-77643.pdf) : équiprobabilité, contraire, stabilisation des fréquences.

## Vidéos et liens

- [Vidéo — Yvan Monka : les probabilités, le cours](https://youtu.be/CBtj0nLx-N4)
- [Vidéo — ARTE : le problème de Monty Hall](https://youtu.be/ZPSH6l_darY)
- [Vidéo — Hedacademy : les probabilités, le cours](https://youtu.be/uTf3CPIs9sM)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
