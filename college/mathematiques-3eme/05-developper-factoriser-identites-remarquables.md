---
id: Timmy-MAT-3EM-DFAC-001
titre: Développer, factoriser et identités remarquables
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, calcul littéral, développer, réduire, factoriser, identités remarquables, distributivité]
ordre: 5
resume: Entourez quatre jours en carré sur un calendrier, multipliez-les en croix, puis faites la différence. Vous trouverez toujours 7, quel que soit le mois. Un exemple ne suffit pas à le prouver, une lettre si. Ce cours apprend à transformer une expression sans changer sa valeur, pour calculer plus vite et pour démontrer.
---

> **Fil rouge 5 (calcul littéral et formules)** · **Vient de** : [puissances](03-puissances-prefixes-si-ecriture-scientifique.md), [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md) · **Sert à** : [équations](06-equations-calcul-litteral.md), [fonctions affines](07-fonctions-affines.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · calcul littéral : simple et double distributivité, factorisation, identité $a^2 - b^2 = (a - b)(a + b)$

**À la fin de ce cours, vous saurez :**

- développer et réduire une expression (exercices 1 et 2) ;
- factoriser avec un facteur commun (exercice 3) ;
- utiliser la différence de deux carrés (exercices 4 et 5) ;
- tester une égalité et trouver un contre-exemple (exercice 6) ;
- démontrer une propriété avec une lettre (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une lettre à la place d'un nombre

« Choisis un nombre, ajoute 2, puis multiplie par 3. » Avec 5, on trouve 21. Avec 10, on trouve 36. Pour parler de tous les nombres à la fois, on écrit une lettre : $3 \times (x + 2)$, ou plus court $3(x + 2)$.

On n'écrit pas le signe × devant une lettre ou une parenthèse.

::: facile
x est un nombre que l'on choisira plus tard.
3(x + 2) veut dire : 3 fois le total x + 2.
Avec x = 5, on trouve 3 × 7 = 21.
:::

## Développer : la même aire, en morceaux

Vous achetez 3 menus. Chaque menu contient un sandwich à $x$ euros et une boisson à 2 euros. Vous payez $3(x + 2)$, ou bien 3 sandwichs et 3 boissons : $3x + 6$. C'est le **même** prix, écrit de deux façons.

![Un rectangle de hauteur 3 et de largeur x + 2, découpé en deux morceaux d'aires 3x et 6](img/litteral-menu.svg)

**Sur le schéma.**

- **Rectangle entier.** Son aire est $3(x + 2)$.
- **Deux morceaux.** Leurs aires sont $3x$ et 6.
- **Interprétation.** Le 3 multiplie **les deux** morceaux.

**Développer**, c'est passer du produit à la somme. **Factoriser**, c'est faire le chemin inverse.

::: facile
3 menus, c'est 3 sandwichs et 3 boissons.
Développer : on ouvre la parenthèse.
Factoriser : on la referme.
Le prix reste le même.
:::

## Réduire : ranger ce qui se ressemble

Dans $5x + 3 + 2x + 4$, on regroupe les $x$ avec les $x$ et les nombres avec les nombres : $7x + 7$. On ne peut pas aller plus loin : 7 sandwichs et 7 euros ne font pas 14 sandwichs.

::: facile
5x + 2x = 7x.
3 + 4 = 7.
Le total est 7x + 7.
Les x restent avec les x.
:::

# Les formules

## La distributivité

La distributivité **simple** :

$$k(a + b) = ka + kb$$

La distributivité **double** : chaque terme de la première parenthèse multiplie chaque terme de la seconde.

$$(a + b)(c + d) = ac + ad + bc + bd$$

![Un rectangle découpé en quatre morceaux d'aires ac, ad, bc et bd](img/litteral-double.svg)

**Sur le schéma.**

- **Quatre morceaux.** Un pour chaque produit.
- **Interprétation.** Si vous n'avez que deux produits, il manque deux morceaux du rectangle.

## La différence de deux carrés

$$a^2 - b^2 = (a - b)(a + b)$$

On l'appelle une **identité** : elle est vraie pour tous les nombres $a$ et $b$.

**Ce que cela représente.**

- **Données.** On veut calculer $52 \times 48$ de tête.
- **Résultat.** $52 \times 48 = 50^2 - 2^2 = 2\,500 - 4 = 2\,496$.
- **Interprétation.** Les deux nombres sont à égale distance de 50.

::: demonstration Le produit de la somme et de la différence

**Données.** Deux nombres $a$ et $b$ quelconques.

**On cherche.** Une écriture plus simple du produit $(a - b)(a + b)$.

**Raisonnement.** Démonstration directe : on développe, puis on réduit.

**Étape 1, développer.** On fait les quatre produits :

$$(a - b)(a + b) = a^2 + ab - ba - b^2$$

**Étape 2, réduire.** Les produits $ab$ et $ba$ sont égaux, car on peut changer l'ordre d'une multiplication. Leur différence est nulle.

**Étape 3, écrire ce qui reste.**

$$(a - b)(a + b) = a^2 - b^2$$

**Conclusion.** L'égalité est vraie pour tous les nombres. Si $a$ et $b$ sont des longueurs en mètres, les deux membres sont des aires en m².

**Source.** [Ministère de l'Éducation nationale, *Utiliser le calcul littéral*, ressource de mathématiques du cycle 4, page 2](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathnombrescalculcalcullitteraldocmaitre548358pdf-77631.pdf) : la distributivité simple et double, dont on se sert à l'étape 1.

:::

> **Au-delà du programme.** Deux autres identités seront utiles au lycée :
>
> $(a + b)^2 = a^2 + 2ab + b^2$ et $(a - b)^2 = a^2 - 2ab + b^2$.
>
> En 3e, on les retrouve en développant $(a + b)(a + b)$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissances<br/>chapitre 3"] --> D["Développer, factoriser<br/>ce cours"]
    D --> E["Équations<br/>chapitre 6"]
    D --> F["Fonctions affines<br/>chapitre 7"]
```

- **Avant.** Vous savez déjà écrire $x \times x = x^2$, grâce aux [puissances](03-puissances-prefixes-si-ecriture-scientifique.md).
- **Après.** Développer sera souvent la première étape pour résoudre une [équation](06-equations-calcul-litteral.md).

# Exemple travaillé

**La situation.** Voici un tour de magie. « Pense à un nombre. Ajoute 3. Multiplie le résultat par 2. Enlève 6. Divise par 2. Tu as retrouvé ton nombre de départ ! » Est-ce toujours vrai ?

**Étape 1, essayer.** Avec 5 : 8, puis 16, puis 10, puis 5. Avec 10 : 13, 26, 20, 10. Le tour semble marcher.

**Étape 2, comprendre la limite.** Deux exemples ne prouvent rien : il existe une infinité de nombres. On prend donc une lettre, $x$.

**Étape 3, traduire.** On ajoute 3 : $x + 3$. On multiplie par 2 : $2(x + 3)$.

**Étape 4, développer.** $2(x + 3) = 2x + 6$.

**Étape 5, continuer.** On enlève 6 : $2x$. On divise par 2 : $x$.

**Étape 6, conclure.** Le résultat est $x$, le nombre de départ, **quel qu'il soit**. Le tour marche avec les nombres négatifs, les fractions et les décimaux.

![Le tour de magie étape par étape : x, puis x + 3, puis 2x + 6, puis 2x, puis x](img/litteral-magie.svg)

**Sur le schéma.**

- **Ligne du haut.** Ce que le magicien demande.
- **Ligne du bas.** Ce qui se passe pour n'importe quel nombre.
- **Interprétation.** Enlever 6 efface exactement ce que l'on avait ajouté : 3, doublé.

```python run
from fractions import Fraction


def magic_trick(number):
    return ((number + 3) * 2 - 6) / 2


for start in (5, 10, -7, 0):
    print("départ", start, "-> arrivée", round(magic_trick(start)))
print("départ 2/7 -> arrivée", magic_trick(Fraction(2, 7)))
```

Le programme vérifie cinq cas. C'est le calcul avec $x$ qui prouve tous les autres.

# Pièges classiques

> **Piège classique** : ne multiplier que le premier terme.
>
> **Copie fautive.** « $3(2x + 5) = 6x + 5$. »
>
> **Diagnostic.** Trois menus contiennent trois boissons, pas une seule.
>
> **Correction.** $3(2x + 5) = 6x + 15$.

> **Piège n°2** : oublier le changement de signe.
>
> **Copie fautive.** « $-2(x - 4) = -2x - 8$. »
>
> **Diagnostic.** $-2 \times (-4)$ donne $+8$.
>
> **Correction.** $-2x + 8$.

> **Piège n°3** : mettre au carré terme par terme.
>
> **Copie fautive.** « $(x + 5)^2 = x^2 + 25$. »
>
> **Diagnostic.** Avec $x = 1$, on trouve 36 à gauche et 26 à droite.
>
> **Correction.** On écrit $(x + 5)(x + 5)$ et l'on développe : $x^2 + 10x + 25$.

> **Piège n°4** : tout additionner.
>
> **Copie fautive.** « $4x + 3 = 7x$. »
>
> **Diagnostic.** Avec $x = 1$, l'égalité tombe juste par hasard. Avec $x = 2$, on trouve 11 et 14.
>
> **Correction.** $4x + 3$ est déjà réduit.

> **Piège n°5** : confondre $x^2$ et $2x$.
>
> **Copie fautive.** « $x \times x = 2x$. »
>
> **Diagnostic.** Avec 5, on aurait $25 = 10$.
>
> **Correction.** $x \times x = x^2$, et $x + x = 2x$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ouvrir une parenthèse

**Difficulté : 1/5**

**Énoncé.** Développez, puis réduisez.

1. $3(2x + 5)$
2. $-2(x - 4)$
3. $5x + 3(x - 2)$

**Solution**

1. $6x + 15$.
2. $-2x + 8$.
3. $5x + 3x - 6 = 8x - 6$.

## Exercice 2 — Quatre produits

**Difficulté : 2/5**

**Énoncé.** Développez, puis réduisez. Vérifiez chaque réponse avec $x = 1$.

1. $(x + 2)(x + 3)$
2. $(x - 1)(x + 4)$
3. $(2x + 1)(x - 3)$

**Solution**

1. $x^2 + 3x + 2x + 6 = x^2 + 5x + 6$. Avec $x = 1$ : $3 \times 4 = 12$ et $1 + 5 + 6 = 12$.
2. $x^2 + 4x - x - 4 = x^2 + 3x - 4$. Avec $x = 1$ : 0 et $1 + 3 - 4 = 0$.
3. $2x^2 - 6x + x - 3 = 2x^2 - 5x - 3$. Avec $x = 1$ : $3 \times (-2) = -6$ et $2 - 5 - 3 = -6$.

## Exercice 3 — Refermer la parenthèse

**Difficulté : 2/5**

**Énoncé.** Factorisez.

1. $7x + 21$
2. $12x + 18$
3. $5x^2 - 10x$
4. $3x(x + 2) + 4(x + 2)$

**Solution**

1. 7 est commun : $7(x + 3)$.
2. 6 est commun : $6(2x + 3)$.
3. $5x$ est commun : $5x(x - 2)$.
4. La parenthèse $(x + 2)$ est commune : $(x + 2)(3x + 4)$.

## Exercice 4 — Plus vite que la calculatrice

**Difficulté : 3/5**

**Énoncé.**

1. Calculez de tête $102 \times 98$, puis $65 \times 75$.
2. Calculez $87^2 - 13^2$ sans poser de carré.
3. Factorisez $x^2 - 49$ et $4x^2 - 25$.
4. Développez $(x - 5)(x + 5)$.

**Solution**

1. $100^2 - 2^2 = 9\,996$. $70^2 - 5^2 = 4\,900 - 25 = 4\,875$.
2. $(87 - 13)(87 + 13) = 74 \times 100 = 7\,400$.
3. $49 = 7^2$ : $(x - 7)(x + 7)$. $4x^2 = (2x)^2$ et $25 = 5^2$ : $(2x - 5)(2x + 5)$.
4. $x^2 - 25$.

## Exercice 5 — L'échange du terrain

**Difficulté : 4/5**

**Énoncé.** Une voisine possède un terrain carré de côté $x$ mètres. On lui propose un terrain rectangulaire en échange : un côté a 5 m de plus, l'autre 5 m de moins. « Le tour du terrain est le même, donc vous ne perdez rien », dit l'acheteur.

1. Calculez les deux périmètres. L'acheteur dit-il vrai sur ce point ?
2. Prenez $x = 20$ et calculez les deux aires.
3. Calculez la perte d'aire pour un côté $x$ quelconque.
4. La voisine répond : « Mon terrain est immense, je perdrai donc beaucoup. » A-t-elle raison ?
5. De quelle longueur doit-on modifier les côtés pour que la perte soit de 100 m² ?

**Solution**

1. Carré : $4x$. Rectangle : $2(x + 5) + 2(x - 5) = 4x$. **Oui**, les périmètres sont égaux.
2. $20 \times 20 = 400$ m² et $25 \times 15 = 375$ m².
3. $x^2 - (x + 5)(x - 5) = x^2 - (x^2 - 25) = 25$. Elle perd **25 m²**.
4. **Non** : la perte est de 25 m², quelle que soit la taille du terrain. Le $x$ a disparu du résultat.
5. Avec une longueur $d$, la perte vaut $d^2$. Il faut $d^2 = 100$, donc $d = 10$ m.

![Un carré de côté x comparé à un rectangle x + 5 sur x moins 5 : le même tour, mais 25 mètres carrés de moins](img/litteral-terrain.svg)

**Sur le schéma.**

- **En pointillé.** Le terrain de départ.
- **En vert.** Le terrain proposé.
- **Interprétation.** Ce que l'on gagne à droite est plus petit que ce que l'on perd en bas.

## Exercice 6 — Vrai pour tous, ou seulement parfois ?

**Difficulté : 4/5**

**Énoncé.** Dites si chaque égalité est vraie pour **tous** les nombres. Si oui, démontrez-la. Sinon, donnez un contre-exemple.

1. $2(x + 3) - 6 = 2x$
2. $x^2 = 2x$
3. $(x + 1)^2 = x^2 + 1$
4. $(x + 1)^2 - (x - 1)^2 = 4x$

**Solution**

1. **Vraie** : $2x + 6 - 6 = 2x$.
2. **Fausse** : avec 3, on a 9 et 6. Elle est vraie seulement pour 0 et 2.
3. **Fausse** : avec 1, on a 4 et 2.
4. **Vraie.** $(x + 1)(x + 1) = x^2 + 2x + 1$ et $(x - 1)(x - 1) = x^2 - 2x + 1$. La différence vaut $2x + 2x = 4x$.

## Exercice 7 — Le secret du calendrier (exercice pivot : preuve)

**Difficulté : 5/5**

**Rappel.** Un exemple ne suffit pas à prouver une propriété, mais **un seul** contre-exemple suffit à la réfuter. Vous l'avez utilisé avec les [racines carrées](04-racines-carrees.md).

**Énoncé.** Sur un calendrier, les semaines sont en lignes, du lundi au dimanche. On entoure quatre jours qui forment un carré, par exemple 8, 9, 15 et 16. On calcule les deux produits en croix, puis leur différence.

1. Faites le calcul pour 8, 9, 15 et 16. Recommencez avec un autre carré.
2. On appelle $n$ le premier nombre du carré. Écrivez les trois autres.
3. Écrivez les deux produits en croix, puis développez-les.
4. Démontrez que la différence vaut toujours 7.
5. On entoure un carré de **trois** jours sur trois, et l'on ne garde que les quatre coins. Que vaut la différence ?
6. Un calendrier imaginaire a des semaines de 10 jours. Que devient le résultat de la question 4 ?

**Solution**

1. $9 \times 15 = 135$ et $8 \times 16 = 128$ : la différence vaut **7**. Avec 2, 3, 9 et 10 : $27 - 20 = 7$.

2. Le lendemain est $n + 1$. Une semaine plus tard, on trouve $n + 7$ et $n + 8$.

3. Premier produit : $(n + 1)(n + 7) = n^2 + 7n + n + 7 = n^2 + 8n + 7$.

    Second produit : $n(n + 8) = n^2 + 8n$.

4. La différence vaut $n^2 + 8n + 7 - n^2 - 8n = 7$. Le nombre $n$ a disparu : le résultat ne dépend ni du mois, ni du carré choisi.

5. Les coins sont $n$, $n + 2$, $n + 14$ et $n + 16$. Premier produit : $(n + 2)(n + 14) = n^2 + 16n + 28$. Second : $n(n + 16) = n^2 + 16n$. La différence vaut **28**, soit $4 \times 7$.

6. Les nombres deviennent $n$, $n + 1$, $n + 10$ et $n + 11$. On trouve $(n + 1)(n + 10) - n(n + 11) = 10$ : c'est la **longueur de la semaine**.

![Une page de calendrier : 8 et 16 en croix, 9 et 15 en croix ; la différence des produits vaut 7](img/litteral-calendrier.svg)

**Sur le schéma.**

- **En orange.** 9 et 15, dont le produit est 135.
- **En bleu.** 8 et 16, dont le produit est 128.
- **Interprétation.** Le même écart de 7 apparaît partout sur la page.

```python run
def cross_difference(first, week, size):
    step = size - 1
    right, below = first + step, first + step * week
    return right * below - first * (below + step)


for first in (1, 8, 12, 23):
    print("premier jour", first, ": écart", cross_difference(first, 7, 2))
print("carré de 3 :", cross_difference(8, 7, 3))
print("carré de 4 :", cross_difference(1, 7, 4))
print("semaine de 10 jours :", cross_difference(8, 10, 2))
```

**La leçon.** Une lettre remplace une infinité d'exemples. Quand elle disparaît du résultat, on a découvert quelque chose qui ne dépend pas du choix de départ.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Développez $4(x + 6)$.
2. Factorisez $9x - 27$.
3. Développez et réduisez $(x + 1)(x + 5)$.
4. Calculez de tête $31 \times 29$.
5. Cette question vient du chapitre 4. Quelles sont les solutions de $x^2 = 49$ ?

**Solution**

1. **$4x + 24$.** À revoir : [Développer : la même aire, en morceaux](#developper-la-meme-aire-en-morceaux).
2. **$9(x - 3)$.** À revoir : [Développer : la même aire, en morceaux](#developper-la-meme-aire-en-morceaux).
3. **$x^2 + 6x + 5$.** À revoir : [La distributivité](#la-distributivite).
4. **899**, car $30^2 - 1^2 = 899$. À revoir : [La différence de deux carrés](#la-difference-de-deux-carres).
5. **7 et −7.** À revoir : [racines carrées](04-racines-carrees.md).

## L'essentiel

- Développer ouvre les parenthèses, factoriser les referme. La valeur ne change pas.
- Le nombre devant la parenthèse multiplie tous les termes :
  - $\boldsymbol{k(a + b) = ka + kb}$
- Deux parenthèses de deux termes donnent quatre produits.
- La différence de deux carrés se factorise :
  - $\boldsymbol{a^2 - b^2 = (a - b)(a + b)}$
- Pour tester une égalité, on remplace la lettre par un nombre, mais pas seulement par 0 ou 1.
- Image mentale : un rectangle que l'on découpe. Les morceaux ont la même aire que le tout.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Développer un produit | multiplier chaque terme | Exercice 1 |
| Développer deux parenthèses | quatre produits | Exercice 2 |
| Factoriser | chercher ce qui est commun | Exercice 3 |
| Calculer vite | différence de deux carrés | Exercice 4 |
| Tester une égalité | essayer un nombre | Exercice 6 |
| Prouver pour tous les nombres | prendre une lettre | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Utiliser le calcul littéral*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathnombrescalculcalcullitteraldocmaitre548358pdf-77631.pdf) : rôle de la lettre, distributivité, démonstration.

## Vidéos et liens

- [Vidéo — Yvan Monka : les factorisations, le cours de 3e](https://youtu.be/JVnzqtfXfl4)
- [Vidéo — Yvan Monka : forme factorisée ou forme développée](https://youtu.be/FTi9WOQsq3w)
- [Vidéo — Yvan Monka : les identités remarquables](https://youtu.be/6j0oMQlaBYg)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
