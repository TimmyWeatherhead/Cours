---
id: Timmy-MAT-3EM-RCAR-001
titre: Racines carrées
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, racines carrées, carrés parfaits, simplification, aires SI, encadrement]
ordre: 4
resume: Pliez une feuille A4 en deux. Vous obtenez une feuille plus petite, mais qui a exactement la même forme. Une seule longueur permet ce tour, et elle cache un nombre étonnant, que l'on ne peut pas écrire jusqu'au bout. Ce cours apprend à le reconnaître, à le calculer et à l'approcher avec un simple rectangle.
---

> **Fil rouge 2 (grandeurs et mesures) et 3 (géométrie)** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md), [puissances](03-puissances-prefixes-si-ecriture-scientifique.md) · **Sert à** : [équations](06-equations-calcul-litteral.md), [cosinus](11-trigonometrie-cosinus.md), [géométrie dans l'espace](12-geometrie-dans-l-espace.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · carrés parfaits, racine carrée d'un nombre positif, racines et opérations (produit, quotient), valeur approchée, équations $x^2 = a$

**À la fin de ce cours, vous saurez :**

- calculer ou encadrer une racine carrée (exercices 1 et 2) ;
- multiplier et simplifier des racines (exercice 3) ;
- résoudre une équation avec un carré (exercice 4) ;
- déjouer les fausses règles (exercice 5) ;
- expliquer la forme d'une feuille A4 et approcher $\sqrt{2}$ (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Du carré à son côté

Un tapis carré a une aire de 9 m². Quel est son côté ? 3 m, car $3 \times 3 = 9$. On dit que 3 est la **racine carrée** de 9, et on écrit $\sqrt{9} = 3$.

La racine carrée d'un nombre positif est donc le nombre **positif** dont le carré redonne ce nombre. Elle fait le chemin inverse du carré.

![Trois carrés d'aire 9, 10 et 16 : leurs côtés mesurent 3, un peu plus de 3, et 4](img/racine-tapis.svg)

**Sur le schéma.**

- **Aire 9 et aire 16.** Les côtés sont des nombres entiers.
- **Aire 10.** Le côté existe bien, on peut le dessiner. Il mesure un peu plus de 3.
- **Interprétation.** La racine carrée d'une aire est une longueur.

::: facile
Un carré a une aire de 9.
Son côté est 3, car 3 × 3 = 9.
La racine carrée de 9 est donc 3.
:::

## Quand le résultat ne tombe pas juste

Les nombres 1, 4, 9, 16, 25, 36, 49, 64, 81 et 100 sont des **carrés parfaits** : leur racine est un entier. Mais $\sqrt{10}$ n'est ni un entier, ni une fraction. Ses décimales continuent sans fin et sans se répéter.

On peut alors :

- **l'encadrer** : 9 < 10 < 16, donc $\sqrt{10}$ est entre 3 et 4 ;
- **l'approcher** avec la calculatrice : environ 3,16 ;
- **la garder** telle quelle, $\sqrt{10}$, pour un calcul exact.

::: facile
10 est entre 9 et 16.
Sa racine est donc entre 3 et 4.
La calculatrice affiche 3,16.
Elle a coupé la suite des chiffres.
:::

## Un carré n'est jamais négatif

$5 \times 5 = 25$, et $(-5) \times (-5) = 25$ aussi. Aucun nombre ne donne −25. On ne peut donc pas prendre la racine carrée d'un nombre négatif.

::: facile
5 fois 5 font 25.
Moins 5 fois moins 5 font aussi 25.
Un carré est toujours positif ou nul.
:::

# Les formules

## La définition

Pour un nombre $a$ positif ou nul :

$$(\sqrt{a})^2 = a$$

## Multiplier et diviser

Pour $a$ et $b$ positifs :

$$\sqrt{a \times b} = \sqrt{a} \times \sqrt{b}$$

La même règle vaut pour un quotient, si $b$ n'est pas nul. En revanche, il n'y a **aucune** règle pour une addition.

**Simplifier.** On cherche un carré parfait caché dans le nombre :

$$\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2}$$

::: demonstration La racine d'un produit est le produit des racines

**Données.** Deux nombres $a$ et $b$, positifs ou nuls.

**On cherche.** À comparer $\sqrt{a} \times \sqrt{b}$ et $\sqrt{a \times b}$.

**Raisonnement.** Démonstration directe : on calcule le carré du premier nombre.

**Étape 1, le signe.** Le nombre $\sqrt{a} \times \sqrt{b}$ est positif ou nul, comme produit de deux nombres positifs ou nuls.

**Étape 2, le carré.** On change l'ordre des multiplications :

$$(\sqrt{a} \times \sqrt{b})^2 = (\sqrt{a})^2 \times (\sqrt{b})^2 = a \times b$$

**Étape 3, reconnaître.** Un nombre positif dont le carré vaut $a \times b$ est, par définition, la racine carrée de $a \times b$.

**Conclusion.** Les deux nombres sont égaux. Si $a$ et $b$ sont des aires en m², chaque racine est une longueur en m.

**Source.** [Kevin Tanguy, *Rappels sur les racines carrées*, université de Toulouse, 2020, proposition 2](https://perso.math.univ-toulouse.fr/ktanguy/files/2020/03/Fiche-rappels-sur-les-racines-carre%CC%81es.pdf) : la même preuve, et un contre-exemple pour l'addition.

:::

## L'équation « un carré est égal à »

L'équation $x^2 = a$ a :

- **deux** solutions si $a$ est positif : $\sqrt{a}$ et $-\sqrt{a}$ ;
- **une** solution si $a$ est nul : 0 ;
- **aucune** solution si $a$ est négatif.

**Ce que cela représente.**

- **Données.** On cherche les nombres dont le carré vaut 36.
- **Résultat.** $x = 6$ ou $x = -6$.
- **Interprétation.** Si $x$ est une longueur, on ne garde que 6.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissances<br/>chapitre 3"] --> R["Racines carrées<br/>ce cours"]
    T["Pythagore<br/>classe de 4e"] --> R
    R --> E["Équations<br/>chapitre 6"]
    R --> S["Espace<br/>chapitre 12"]
```

- **Avant.** Le [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md) a présenté le carré d'un nombre. En 4e, vous avez utilisé la racine carrée avec le théorème de Pythagore.
- **Après.** Elle sert à calculer une longueur dans un [solide](12-geometrie-dans-l-espace.md).

# Exemple travaillé

**La situation.** Un terrain de jeu carré a une aire de 50 m². On veut l'entourer d'une corde, puis tracer une diagonale. Quelles longueurs faut-il ?

**Étape 1, le côté.** C'est $\sqrt{50}$ m. Comme 49 < 50 < 64, il est entre 7 et 8, très près de 7.

**Étape 2, simplifier.** $\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2}$, soit environ 7,07 m.

**Étape 3, le tour.** Quatre côtés font $4 \times 5\sqrt{2} = 20\sqrt{2}$, soit environ 28,3 m.

**Étape 4, la diagonale.** Avec le théorème de Pythagore, son carré est la somme des carrés de deux côtés :

$$50 + 50 = 100$$

La diagonale mesure donc $\sqrt{100} = 10$ m, exactement.

**Étape 5, interpréter.** Le côté ne tombe pas juste, mais la diagonale, si. En gardant $\sqrt{50}$ au lieu de 7,07, on a évité un résultat comme 9,998.

![Un terrain carré de 50 mètres carrés : côté 5 racine de 2, diagonale 10 mètres](img/racine-terrain.svg)

**Sur le schéma.**

- **Côtés.** Environ 7,07 m.
- **Diagonale.** 10 m.
- **Interprétation.** La diagonale partage le carré en deux triangles rectangles.

```python run
from math import sqrt

side = sqrt(50)
rounded = 7.07
print(f"côté : {side:.4f} m".replace(".", ","))
print(f"tour : {4 * side:.2f} m".replace(".", ","))
print(f"diagonale : {sqrt(side**2 + side**2):.4f} m".replace(".", ","))
print(f"avec 7,07 : {sqrt(2 * rounded**2):.4f} m".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : couper une racine dans une addition.
>
> **Copie fautive.** « $\sqrt{9 + 16} = 3 + 4 = 7$. »
>
> **Diagnostic.** $\sqrt{9 + 16} = \sqrt{25}$, et 25 n'est pas 49.
>
> **Correction.** On calcule d'abord **sous** la racine : 5.

> **Piège n°2** : diviser par deux.
>
> **Copie fautive.** « $\sqrt{16} = 8$. »
>
> **Diagnostic.** $8 \times 8 = 64$.
>
> **Correction.** On cherche le nombre qui, multiplié par **lui-même**, donne 16 : c'est 4.

> **Piège n°3** : oublier la solution négative.
>
> **Copie fautive.** « $x^2 = 81$, donc $x = 9$. »
>
> **Diagnostic.** $(-9) \times (-9) = 81$ aussi.
>
> **Correction.** $x = 9$ **ou** $x = -9$.

> **Piège n°4** : écrire une racine négative.
>
> **Copie fautive.** « $\sqrt{81} = 9$ ou $-9$. »
>
> **Diagnostic.** Le symbole désigne un **seul** nombre, le positif.
>
> **Correction.** $\sqrt{81} = 9$. C'est l'équation $x^2 = 81$ qui a deux solutions.

> **Piège n°5** : arrondir trop tôt.
>
> **Copie fautive.** « $\sqrt{2} \approx 1{,}4$, donc $100 \times \sqrt{2} \approx 140$. »
>
> **Diagnostic.** L'erreur a été multipliée par 100.
>
> **Correction.** On garde $100\sqrt{2}$, et l'on arrondit à la fin : environ 141,4.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — De tête

**Difficulté : 1/5**

**Énoncé.** Calculez $\sqrt{49}$, $\sqrt{144}$, $\sqrt{0{,}25}$, $(\sqrt{6})^2$ et $\sqrt{10^4}$.

**Solution**

7 ; 12 ; 0,5 ; 6 ; et $10^2 = 100$, car $10^2 \times 10^2 = 10^4$.

## Exercice 2 — Entre deux entiers

**Difficulté : 2/5**

**Énoncé.** Sans calculatrice :

1. encadrez $\sqrt{50}$, puis $\sqrt{90}$, entre deux entiers qui se suivent ;
2. $\sqrt{95}$ est-il plus proche de 9 ou de 10 ?
3. avec $7{,}1^2 = 50{,}41$, encadrez $\sqrt{50}$ au dixième.

**Solution**

1. 49 < 50 < 64 : entre **7 et 8**. 81 < 90 < 100 : entre **9 et 10**.
2. $9{,}5^2 = 90{,}25$, et 95 est plus grand : $\sqrt{95}$ dépasse 9,5. Il est plus proche de **10**.
3. $7^2 = 49$ est plus petit que 50, et $7{,}1^2$ est plus grand : entre **7,0 et 7,1**.

## Exercice 3 — Multiplier, simplifier

**Difficulté : 2/5**

**Énoncé.**

1. Calculez $\sqrt{2} \times \sqrt{8}$, puis $\sqrt{27} \div \sqrt{3}$.
2. Simplifiez $\sqrt{72}$ et $\sqrt{300}$.
3. Lequel est le plus grand : $3\sqrt{2}$ ou $2\sqrt{3}$ ?

**Solution**

1. $\sqrt{16} = 4$ et $\sqrt{9} = 3$.
2. $\sqrt{36 \times 2} = 6\sqrt{2}$ et $\sqrt{100 \times 3} = 10\sqrt{3}$.
3. On compare les carrés : $9 \times 2 = 18$ et $4 \times 3 = 12$. **$3\sqrt{2}$** est le plus grand.

## Exercice 4 — Quatre équations

**Difficulté : 3/5**

**Énoncé.** Résolvez :

1. $x^2 = 81$
2. $x^2 = 7$
3. $x^2 + 10 = 6$
4. $2x^2 = 50$

**Solution**

1. $x = 9$ ou $x = -9$.
2. $x = \sqrt{7}$ ou $x = -\sqrt{7}$, soit environ 2,65 et −2,65.
3. $x^2 = -4$ : **aucune solution**.
4. $x^2 = 25$ : $x = 5$ ou $x = -5$.

## Exercice 5 — Vrai ou faux ?

**Difficulté : 3/5**

**Énoncé.** Pour des nombres positifs, ces phrases sont-elles toujours vraies ? Si c'est faux, donnez un contre-exemple.

1. La racine d'une somme est la somme des racines.
2. Si $a$ est plus grand que $b$, alors $\sqrt{a}$ est plus grand que $\sqrt{b}$.
3. La racine d'un nombre est toujours plus petite que ce nombre.
4. Si on multiplie l'aire d'un carré par 4, son côté est multiplié par 4.

**Solution**

1. **Faux** : $\sqrt{9 + 16} = 5$, mais $3 + 4 = 7$.
2. **Vrai** : le carré qui a la plus grande aire a aussi le plus grand côté.
3. **Faux** : $\sqrt{0{,}25} = 0{,}5$. C'est vrai seulement au-dessus de 1.
4. **Faux** : le côté est multiplié par $\sqrt{4} = 2$. Un carré de côté 1 devient un carré de côté 2.

## Exercice 6 — Le secret de la feuille A4

**Difficulté : 4/5**

**Énoncé.** Quand on coupe une feuille A4 en deux, on obtient deux feuilles A5 de même forme : le quotient « longueur ÷ largeur » reste le même. Prenons une feuille de largeur 1 et de longueur $L$.

1. Quelles sont les dimensions d'une demi-feuille ? Quel est son quotient ?
2. Écrivez que les deux quotients sont égaux. Trouvez $L$.
3. Une feuille A4 mesure 210 mm sur 297 mm. Vérifiez.
4. La feuille A0 a une aire de 1 m². On la coupe en deux quatre fois pour obtenir une A4. Quelle est l'aire d'une feuille A4 ?
5. Le papier pèse 80 g par m². Combien pèse une feuille A4 ? Une lettre de moins de 20 g peut-elle contenir trois feuilles et une enveloppe de 5 g ?

**Solution**

1. La demi-feuille mesure $L \div 2$ sur 1. Sa longueur est 1, sa largeur $L \div 2$. Le quotient vaut $1 \div (L \div 2) = 2 \div L$.
2. $L = 2 \div L$, donc $L^2 = 2$. Une longueur est positive : $L = \sqrt{2}$.
3. $297 \div 210 \approx 1{,}414$, et $\sqrt{2} \approx 1{,}414$.
4. $1 \div 2^4 = 1/16$ de m², soit 0,0625 m².
5. $80 \div 16 = 5$ g. Trois feuilles et l'enveloppe pèsent $15 + 5 = 20$ g : la limite est **atteinte**. Avec une limite « moins de 20 g », cela ne passe pas.

![Une feuille A4 coupée en deux donne deux A5 de même forme ; la diagonale est alignée](img/racine-a4.svg)

**Sur le schéma.**

- **Grand rectangle.** La feuille A4.
- **Rectangle bleu.** La feuille A5, tournée dans le même sens.
- **Interprétation.** Les deux diagonales sont alignées : c'est la même forme, en plus petit.

## Exercice 7 — Trouver racine de 2 sans calculatrice (exercice pivot : algorithme)

**Difficulté : 5/5**

**Rappel.** Pour additionner deux fractions, on les met au même dénominateur. Voir [fractions](02-nombres-rationnels-calcul-fractionnaire.md).

**Énoncé.** Il y a presque 2 000 ans, Héron d'Alexandrie décrivait cette méthode. On part d'un rectangle d'aire 2. On le transforme peu à peu en carré, sans changer son aire. Le côté du carré sera $\sqrt{2}$.

1. Le premier rectangle mesure 1 sur 2. Vérifiez son aire.
2. Pour le rendre plus « carré », on choisit comme nouvelle longueur la **moyenne** des deux côtés. Calculez-la. Quelle doit être la largeur pour garder une aire de 2 ?
3. Recommencez avec ce nouveau rectangle. Donnez les résultats en fractions.
4. Comparez avec $\sqrt{2} \approx 1{,}414214$. Combien de décimales sont exactes ?
5. Une étape de plus donne la longueur 577/408. Calculez son écart avec $\sqrt{2}$, à la calculatrice.
6. Pourquoi n'obtiendra-t-on jamais un carré parfait, même après cent étapes ?

**Solution**

1. $1 \times 2 = 2$.

2. $(1 + 2) \div 2 = 3/2$. Largeur : $2 \div 3/2 = 4/3$. Le rectangle mesure environ 1,5 sur 1,333.

3. Moyenne de 3/2 et 4/3 : 9/6 + 8/6 = 17/6, puis la moitié : **17/12**. Largeur : $2 \div 17/12 = 24/17$.

4. $17 \div 12 \approx 1{,}4167$ : les **deux** premières décimales sont exactes.

5. $577 \div 408 \approx 1{,}4142157$. L'écart est d'environ 0,000 002.

6. À chaque étape, on obtient une **fraction**. Or $\sqrt{2}$ n'est pas une fraction, comme on le démontre au lycée. On s'en approche autant que l'on veut, sans jamais l'atteindre.

![Trois rectangles d'aire 2 : 1 sur 2, puis 1,5 sur 1,33, puis 1,42 sur 1,41, presque un carré](img/racine-heron.svg)

**Sur le schéma.**

- **Même aire.** Les trois rectangles ont une aire de 2.
- **Forme.** Ils ressemblent de plus en plus à un carré.
- **Interprétation.** Si un côté est trop long, l'autre est trop court : leur moyenne est plus proche du but.

```python run
from fractions import Fraction


def improve(area, steps):
    length = Fraction(area)
    for step in range(1, steps + 1):
        length = (length + area / length) / 2
        text = f"étape {step} : {float(length):.10f}".replace(".", ",")
        print(text, "=", length if step < 4 else "fraction trop longue")


improve(2, 4)
```

**La leçon.** On peut trouver un nombre inconnu en partant d'une mauvaise réponse, à condition de savoir l'**améliorer** à chaque étape. Beaucoup de programmes fonctionnent ainsi.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle est la racine carrée de 64 ?
2. Entre quels entiers qui se suivent se trouve $\sqrt{30}$ ?
3. Simplifiez $\sqrt{12}$.
4. Combien de solutions l'équation $x^2 = 5$ a-t-elle ?
5. Cette question vient du chapitre 3. Calculez $2 \times 10^3 \times 3 \times 10^4$.

**Solution**

1. **8.** À revoir : [Du carré à son côté](#du-carre-a-son-cote).
2. **Entre 5 et 6**, car 25 < 30 < 36. À revoir : [Quand le résultat ne tombe pas juste](#quand-le-resultat-ne-tombe-pas-juste).
3. **$2\sqrt{3}$**, car $12 = 4 \times 3$. À revoir : [Multiplier et diviser](#multiplier-et-diviser).
4. **Deux.** À revoir : [L'équation « un carré est égal à »](#l-equation-un-carre-est-egal-a).
5. **$6 \times 10^7$.** À revoir : [puissances](03-puissances-prefixes-si-ecriture-scientifique.md).

## L'essentiel

- La racine carrée d'un nombre positif est le nombre positif dont le carré redonne ce nombre.
- Elle se partage dans une multiplication, jamais dans une addition :
  - $\boldsymbol{\sqrt{a \times b} = \sqrt{a} \times \sqrt{b}}$
- Pour l'encadrer, on cherche les carrés parfaits voisins.
- L'équation $x^2 = a$ a deux solutions si $a$ est positif.
- On garde la racine exacte pendant le calcul, on arrondit à la fin.
- Image mentale : un tapis carré. On connaît sa surface, on cherche son côté.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Reconnaître un carré parfait | table de 1 à 12 | Exercice 1 |
| Encadrer une racine | carrés voisins | Exercice 2 |
| Simplifier | faire apparaître 4, 9, 25, 36, 100 | Exercice 3 |
| Résoudre avec un carré | isoler le carré, puis deux solutions | Exercice 4 |
| Tester une règle | essayer 9 et 16 | Exercice 5 |
| Approcher une racine | moyenne des deux côtés du rectangle | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Kevin Tanguy, *Rappels sur les racines carrées*, université de Toulouse, 2020](https://perso.math.univ-toulouse.fr/ktanguy/files/2020/03/Fiche-rappels-sur-les-racines-carre%CC%81es.pdf) : définition et propriétés.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4) : nombres et calculs.

## Vidéos et liens

- [Vidéo — Les Bons Profs : racines carrées, définition](https://youtu.be/6Wvvn00aX5E)
- [Vidéo — Yvan Monka : appliquer le théorème de Pythagore](https://youtu.be/M9sceJ8gzNc)
- [Vidéo — Yvan Monka : les racines carrées, le cours](https://youtu.be/8Atxa6iMVsw) (niveau seconde)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
