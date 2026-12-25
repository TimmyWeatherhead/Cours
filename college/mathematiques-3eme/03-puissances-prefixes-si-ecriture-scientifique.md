---
id: Timmy-MAT-3EM-PPRE-001
titre: Puissances, préfixes du SI et écriture scientifique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, puissances, puissances de 10, notation scientifique, préfixes SI, ordres de grandeur]
ordre: 3
resume: Un sage demande à un roi un seul grain de blé sur la première case d'un échiquier, deux sur la deuxième, quatre sur la troisième, et ainsi de suite. Le roi sourit, puis il comprend qu'il est ruiné. Ce cours montre comment écrire et calculer des nombres immenses ou minuscules, sans compter les zéros un par un.
---

> **Fil rouge 2 (grandeurs et mesures)** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md) · **Sert à** : [racines carrées](04-racines-carrees.md), [développer et factoriser](05-developper-factoriser-identites-remarquables.md), [mesures et ordres de grandeur](../physique-chimie-3eme/10-mesures-incertitudes-ordres-grandeur.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · puissances à exposant entier naturel, exposants négatifs, puissances de 10, notation scientifique, grands nombres et unités du Système international

**À la fin de ce cours, vous saurez :**

- calculer une puissance (exercice 1) ;
- multiplier et diviser des puissances (exercice 2) ;
- utiliser l'écriture scientifique (exercices 3 et 4) ;
- passer d'un préfixe à l'autre (exercice 5) ;
- maîtriser un doublement répété (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une multiplication qui se répète

Une personne raconte un secret à 3 amis. Chacun le répète à 3 autres, et ainsi de suite. Au bout de 4 étapes, on compte $3 \times 3 \times 3 \times 3 = 81$ nouvelles personnes. On écrit plus vite $3^4$, et on lit « 3 puissance 4 ».

Le petit nombre en haut, l'**exposant**, dit combien de fois le nombre est écrit dans la multiplication.

![Le nombre de personnes au courant : 1, puis 3, 9, 27 et 81 ; chaque barre est trois fois plus haute que la précédente](img/exposant-secret.svg)

**Sur le graphique.**

- **Première barre.** Une seule personne : $3^0 = 1$.
- **Chaque pas.** On multiplie par 3.
- **Interprétation.** Au début, la hausse paraît faible. Ensuite, elle devient énorme : c'est ce qui rend les rumeurs, et les épidémies, difficiles à arrêter.

::: facile
3 puissance 4, c'est 3 × 3 × 3 × 3.
Cela fait 81.
Le petit nombre compte les 3.
:::

## Les puissances de 10 comptent les zéros

- $10^3 = 1\,000$ : un 1 suivi de **3 zéros**.
- $10^{-3} = 0{,}001$ : le chiffre 1 est au **3e rang** après la virgule.

Un exposant négatif ne donne pas un nombre négatif. Il donne un nombre **petit** : $10^{-3}$, c'est 1 divisé par 1 000.

![Une échelle de longueurs en puissances de 10 : atome, virus, cheveu, enfant, montagne, Terre](img/exposant-echelle.svg)

**Sur le schéma.**

- **Chaque graduation.** On multiplie par 10.
- **Au milieu.** $10^0 = 1$ mètre.
- **Interprétation.** Le virus et le cheveu semblent proches sur ce dessin. En réalité, le cheveu est environ mille fois plus large.

::: facile
10 puissance 3 : un 1 et 3 zéros.
10 puissance moins 3 : 0,001.
Moins veut dire petit, et le nombre reste positif.
:::

## L'écriture scientifique

La distance de la Terre au Soleil est d'environ 150 000 000 km. Pour éviter de compter les zéros, on place la virgule après le premier chiffre : $1{,}5 \times 10^8$ km. L'exposant 8 dit de combien de rangs la virgule s'est déplacée.

::: facile
On garde 1 chiffre avant la virgule.
On multiplie par une puissance de 10.
150 000 000 devient 1,5 × 10 puissance 8.
:::

# Les formules

## Calculer avec des exposants

Avec le **même** nombre en bas :

$$a^m \times a^n = a^{m + n}$$

Pour une division, on **soustrait** les exposants :

$$\frac{a^m}{a^n} = a^{m - n}$$

Pour une puissance de puissance, on **multiplie** les exposants :

$$(a^m)^n = a^{m \times n}$$

Deux cas à connaître, pour $a$ différent de zéro : $a^0 = 1$, et $a^{-n}$ est l'inverse de $a^n$.

**Ce que cela représente.**

- **Données.** Une ville de $10^5$ habitants, où chacun jette $10^2$ kg de déchets par an.
- **Résultat.** $10^5 \times 10^2 = 10^{5+2} = 10^7$ kg.
- **Interprétation.** On a compté les zéros : 5 et 2 font 7.

::: demonstration Pourquoi les exposants s'additionnent

**Données.** Un nombre $a$, et deux entiers positifs $m$ et $n$.

**On cherche.** Une écriture plus courte du produit $a^m \times a^n$.

**Raisonnement.** Démonstration directe : on écrit toutes les multiplications, puis on compte.

**Étape 1, écrire.** Dans $a^m$, le nombre $a$ apparaît $m$ fois. Dans $a^n$, il apparaît $n$ fois.

**Étape 2, réunir.** Dans le produit, il n'y a que des multiplications : on peut enlever les parenthèses.

**Étape 3, compter.** Le nombre $a$ apparaît $m + n$ fois :

$$a^m \times a^n = a^{m + n}$$

**Conclusion.** On additionne les exposants. Par exemple, huit facteurs 3 et deux facteurs 3 font dix facteurs 3. Le résultat est un nombre, sans unité.

**Source.** [Ministère de l'Éducation nationale, *Puissances*, ressource de mathématiques du cycle 4, page 1](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitrepuissancesnd555942pdf-77619.pdf) : l'image des facteurs que l'on compte.

:::

## Écriture scientifique et préfixes

Un nombre positif s'écrit $a \times 10^n$, où $a$ est compris entre 1 et 10, sans atteindre 10.

| Préfixe | giga | méga | kilo | milli | micro | nano |
|---|---|---|---|---|---|---|
| Symbole | G | M | k | m | µ | n |
| Puissance | $10^{9}$ | $10^{6}$ | $10^{3}$ | $10^{-3}$ | $10^{-6}$ | $10^{-9}$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    F["Fractions<br/>chapitre 2"] --> P["Puissances<br/>ce cours"]
    P --> R["Racines carrées<br/>chapitre 4"]
    P --> M["Mesures<br/>physique-chimie, chapitre 10"]
    P --> I["Octets et bits<br/>informatique"]
```

- **Avant.** Un exposant négatif cache une [fraction](02-nombres-rationnels-calcul-fractionnaire.md) : $10^{-2}$, c'est 1/100.
- **Après.** La [racine carrée](04-racines-carrees.md) défait la puissance 2.

# Exemple travaillé

**La situation.** Une salade de riz reste sur la table, au soleil. Elle contient 100 bactéries. Leur nombre double toutes les 30 minutes. Combien y en a-t-il au bout de 8 heures ? Et si on l'avait mise au réfrigérateur, où elles doublent toutes les 8 heures ?

**Étape 1, compter les doublements.** 8 heures font 16 demi-heures : 16 doublements.

**Étape 2, écrire avec une puissance.** On multiplie 100 par 2, seize fois : $100 \times 2^{16}$.

**Étape 3, calculer.** $2^{16} = 65\,536$. On obtient 6 553 600 bactéries.

**Étape 4, écriture scientifique.** $6\,553\,600 \approx 6{,}6 \times 10^6$.

**Étape 5, comparer.** Au réfrigérateur, un seul doublement : 200 bactéries. C'est environ **33 000 fois moins**.

**Étape 6, interpréter.** On ne laisse pas un plat cuisiné des heures à température ambiante. Le modèle a une limite : en vrai, les bactéries finissent par manquer de nourriture.

```python run
bacteria = 100
for hour in range(0, 9, 2):
    count = bacteria * 2 ** (2 * hour)
    mantissa, exponent = f"{count:.1e}".split("e")
    mantissa = mantissa.replace(".", ",")
    print(hour, "h :", count, "=", mantissa, "x 10 puissance", int(exponent))
```

Les nombres après le signe « = » sont arrondis au dixième.

# Pièges classiques

> **Piège classique** : multiplier par l'exposant.
>
> **Copie fautive.** « $2^5 = 10$. »
>
> **Diagnostic.** On a calculé $2 \times 5$.
>
> **Correction.** $2 \times 2 \times 2 \times 2 \times 2 = 32$.

> **Piège n°2** : additionner les exposants dans une addition.
>
> **Copie fautive.** « $10^2 + 10^3 = 10^5$. »
>
> **Diagnostic.** $100 + 1\,000$ ne fait pas 100 000.
>
> **Correction.** La règle est réservée à la **multiplication**. Ici, le résultat est 1 100.

> **Piège n°3** : croire qu'un exposant négatif donne un nombre négatif.
>
> **Copie fautive.** « $10^{-2} = -100$. »
>
> **Diagnostic.** Le signe moins indique une division.
>
> **Correction.** $10^{-2} = 1 \div 100 = 0{,}01$.

> **Piège n°4** : oublier les parenthèses avec un nombre négatif.
>
> **Copie fautive.** « $-3^2 = 9$. »
>
> **Diagnostic.** Sans parenthèses, seul le 3 est au carré.
>
> **Correction.** $-3^2 = -9$, mais $(-3)^2 = 9$.

> **Piège n°5** : laisser deux chiffres avant la virgule.
>
> **Copie fautive.** « $45\,000 = 45 \times 10^3$, c'est l'écriture scientifique. »
>
> **Diagnostic.** L'égalité est juste, mais 45 dépasse 10.
>
> **Correction.** $4{,}5 \times 10^4$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Cinq puissances

**Difficulté : 1/5**

**Énoncé.** Calculez $2^3$, $5^2$, $10^4$, $(-3)^2$ et $(-2)^3$.

**Solution**

- $2 \times 2 \times 2 = 8$.
- $5 \times 5 = 25$.
- Un 1 et quatre zéros : 10 000.
- $(-3) \times (-3) = 9$.
- $(-2) \times (-2) \times (-2) = -8$ : trois signes moins, le résultat est négatif.

## Exercice 2 — Une seule puissance

**Difficulté : 2/5**

**Énoncé.** Écrivez avec une seule puissance.

1. $3^5 \times 3^2$
2. $7^8 \div 7^5$
3. $(10^2)^4$
4. $10^{-4} \times 10^9$
5. $2^3 \times 5^3$

**Solution**

1. $3^{5+2} = 3^7$.
2. $7^{8-5} = 7^3$.
3. $10^{2 \times 4} = 10^8$.
4. $10^{-4+9} = 10^5$.
5. On groupe par paires : $(2 \times 5) \times (2 \times 5) \times (2 \times 5) = 10^3$.

## Exercice 3 — Déplacer la virgule

**Difficulté : 2/5**

**Énoncé.**

1. Donnez l'écriture scientifique de 45 000 000 ; 3 100 ; 0,000 072 ; 0,5.
2. Donnez l'écriture décimale de $2{,}8 \times 10^5$ et de $9 \times 10^{-4}$.

**Solution**

1. $4{,}5 \times 10^7$ ; $3{,}1 \times 10^3$ ; $7{,}2 \times 10^{-5}$ ; $5 \times 10^{-1}$.
2. 280 000 et 0,000 9.

## Exercice 4 — Calculer sans se perdre

**Difficulté : 3/5**

**Énoncé.** Donnez les résultats en écriture scientifique.

1. $3{,}5 \times 10^4 \times 2 \times 10^3$
2. $6 \times 10^{-3} \div (1{,}5 \times 10^{-6})$
3. $8 \times 10^5 \times 4 \times 10^2$
4. Rangez du plus petit au plus grand : $7{,}2 \times 10^{-5}$ ; $3 \times 10^7$ ; $8{,}9 \times 10^{-3}$ ; $5 \times 10^8$.

**Solution**

1. On groupe : $3{,}5 \times 2 = 7$ et $10^{4+3} = 10^7$. Résultat : $7 \times 10^7$.
2. $6 \div 1{,}5 = 4$ et $10^{-3-(-6)} = 10^3$. Résultat : $4 \times 10^3$.
3. $32 \times 10^7$, à corriger : $3{,}2 \times 10^8$.
4. On compare d'abord les exposants : $7{,}2 \times 10^{-5}$, puis $8{,}9 \times 10^{-3}$, puis $3 \times 10^7$, puis $5 \times 10^8$.

## Exercice 5 — Du virus à la clé USB

**Difficulté : 3/5**

**Énoncé.**

1. Un cheveu mesure 80 µm de large, un virus 100 nm. Écrivez ces longueurs en mètres.
2. Combien de virus peut-on aligner sur la largeur d'un cheveu ?
3. Une clé USB contient 64 Go. Une photo occupe 4 Mo. Combien de photos peut-on y mettre ?
4. Un processeur bat à 2,5 GHz, c'est-à-dire 2,5 milliards de fois par seconde. Combien de temps dure un battement ?

**Solution**

1. $80 \times 10^{-6} = 8 \times 10^{-5}$ m, et $100 \times 10^{-9} = 10^{-7}$ m.
2. $8 \times 10^{-5} \div 10^{-7} = 8 \times 10^2 = 800$ virus.
3. $64 \times 10^9 \div (4 \times 10^6) = 16 \times 10^3 = 16\,000$ photos.
4. $1 \div (2{,}5 \times 10^9) = 0{,}4 \times 10^{-9} = 4 \times 10^{-10}$ s, soit 0,4 ns.

## Exercice 6 — Plier une feuille jusqu'à la Lune

**Difficulté : 4/5**

**Énoncé.** Une feuille a une épaisseur de 0,1 mm. Chaque pliage double l'épaisseur. On imagine que l'on peut plier autant de fois que l'on veut.

1. Quelle est l'épaisseur après 1, 2, puis 3 pliages ?
2. Et après 10 pliages ? On donne $2^{10} = 1\,024$.
3. Et après 20 pliages, en mètres ? Remarquez que $2^{20} = 2^{10} \times 2^{10}$.
4. La Lune est à 384 000 km. Montrez que 42 pliages suffisent pour la dépasser. On donne $2^{42} \approx 4{,}4 \times 10^{12}$.
5. Combien de pliages faut-il pour revenir à la moitié du chemin parcouru après 42 pliages ?

**Solution**

1. 0,2 mm, puis 0,4 mm, puis 0,8 mm.
2. $0{,}1 \times 1\,024 = 102{,}4$ mm, environ 10 cm.
3. $2^{20} = 1\,048\,576$. $0{,}1 \times 1\,048\,576 \approx 104\,858$ mm, soit environ **105 m**.
4. $0{,}1 \text{ mm} = 10^{-4}$ m. $4{,}4 \times 10^{12} \times 10^{-4} = 4{,}4 \times 10^8$ m, soit 440 000 km. C'est plus que 384 000 km.
5. **41** : le dernier pliage a doublé la distance à lui tout seul.

## Exercice 7 — L'échiquier du roi (exercice pivot : croissance)

**Difficulté : 5/5**

**Rappel.** Pour trouver la masse d'un petit objet, on en pèse beaucoup, puis on divise. Un grain de céréale pèse quelques centièmes de gramme. Voir [mesures et ordres de grandeur](../physique-chimie-3eme/10-mesures-incertitudes-ordres-grandeur.md).

**Énoncé.** Un échiquier a 64 cases. On pose 1 grain de blé sur la première case, puis on double à chaque case. Un grain pèse environ 0,04 g. Le monde récolte environ 800 millions de tonnes de blé par an.

1. Combien de grains y a-t-il sur la 2e, la 3e et la 4e case ? Et sur la case numéro $n$ ?
2. Calculez le total sur les 2, 3, puis 4 premières cases. Comparez avec la case suivante. Que remarque-t-on ?
3. Écrivez le total des 64 cases avec une puissance de 2.
4. On donne $2^{64} \approx 1{,}8 \times 10^{19}$. Quelle est la masse du blé, en tonnes ?
5. Combien d'années de récolte mondiale cela représente-t-il ?
6. Le roi propose de ne remplir que la première moitié de l'échiquier, soit 32 cases. Est-ce raisonnable ? On donne $2^{32} \approx 4{,}3 \times 10^9$.

**Solution**

1. 2, 4 et 8 grains. Sur la case $n$, on a doublé $n - 1$ fois : $2^{n-1}$ grains.

2. $1 + 2 = 3$ ; $1 + 2 + 4 = 7$ ; $1 + 2 + 4 + 8 = 15$. Les cases suivantes portent 4, 8 et 16 grains. Le total vaut toujours **un grain de moins** que la case suivante.

3. La 65e case porterait $2^{64}$ grains. Le total est donc $2^{64} - 1$.

4. $1{,}8 \times 10^{19} \times 4 \times 10^{-2} = 7{,}2 \times 10^{17}$ g. Une tonne fait $10^6$ g : on obtient $7{,}2 \times 10^{11}$ tonnes, soit 720 milliards.

5. $7{,}2 \times 10^{11} \div (8 \times 10^8) = 900$ : environ **neuf cents ans** de récolte.

6. $4{,}3 \times 10^9 \times 0{,}04 \approx 1{,}7 \times 10^8$ g, soit environ 170 tonnes : quelques gros camions. Un roi peut le payer. Toute la difficulté est dans la **seconde moitié**.

![Un échiquier : 1, 2, 4, 8 grains sur les premières cases ; 32 cases pèsent 170 tonnes, 64 cases en pèsent 720 milliards](img/exposant-echiquier.svg)

**Sur le schéma.**

- **Moitié claire.** 170 tonnes en tout.
- **Moitié orange.** Des centaines de milliards de tonnes.
- **Interprétation.** Quand une quantité double sans cesse, presque tout se joue à la fin.

```python run
def scientific(number):
    mantissa, exponent = f"{number:.1e}".split("e")
    return f"{mantissa} x 10^{int(exponent)}".replace(".", ",")


for squares in (8, 16, 32, 48, 64):
    grains = 2 ** squares - 1
    tonnes = grains * 0.04 / 1e6
    print(squares, "cases :", scientific(tonnes), "tonnes")
print("récoltes mondiales :", round((2 ** 64 - 1) * 0.04 / 1e6 / 8e8))
```

L'ordinateur trouve 922 ans au lieu de 900 : il n'a pas arrondi $2^{64}$. L'ordre de grandeur est le même.

**La leçon.** Une quantité qui double lentement paraît sans danger. Il faut la prendre au sérieux **avant** de la voir grandir.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Calculez $4^3$.
2. Écrivez $10^6 \times 10^{-2}$ avec une seule puissance.
3. Quelle est l'écriture scientifique de 0,003 6 ?
4. Combien d'octets font 5 Mo ?
5. Cette question vient du chapitre 2. Calculez 3/4 − 1/6.

**Solution**

1. **64**, car $4 \times 4 \times 4 = 64$. À revoir : [Une multiplication qui se répète](#une-multiplication-qui-se-repete).
2. **$10^4$.** À revoir : [Calculer avec des exposants](#calculer-avec-des-exposants).
3. **$3{,}6 \times 10^{-3}$.** À revoir : [L'écriture scientifique](#l-ecriture-scientifique).
4. **$5 \times 10^6$**, soit cinq millions. À revoir : [Écriture scientifique et préfixes](#ecriture-scientifique-et-prefixes).
5. **7/12**, car 9/12 − 2/12 = 7/12. À revoir : [fractions](02-nombres-rationnels-calcul-fractionnaire.md).

## L'essentiel

- Une puissance est une multiplication qui se répète. L'exposant compte les facteurs.
- Pour multiplier, on additionne les exposants :
  - $\boldsymbol{a^m \times a^n = a^{m+n}}$
- Pour diviser, on les soustrait. Pour une puissance de puissance, on les multiplie.
- Un exposant négatif donne un nombre petit, pas un nombre négatif.
- L'écriture scientifique garde un seul chiffre avant la virgule.
- Image mentale : l'échiquier. Rien ne se voit sur les premières cases, tout explose sur les dernières.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une petite puissance | écrire la multiplication | Exercice 1 |
| Multiplier des puissances | additionner les exposants | Exercice 2 |
| Écrire un très petit nombre | compter les rangs de la virgule | Exercice 3 |
| Calculer en écriture scientifique | nombres d'un côté, puissances de l'autre | Exercice 4 |
| Changer de préfixe | $10^{3}$, $10^{6}$, $10^{9}$ | Exercice 5 |
| Prévoir un doublement | compter les étapes | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Puissances*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitrepuissancesnd555942pdf-77619.pdf) : sens et règles de calcul.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les préfixes.

## Vidéos et liens

- [Vidéo — Yvan Monka : les puissances, le cours](https://youtu.be/IxCzv5FPJ3s)
- [Vidéo — Yvan Monka : écrire un nombre sous forme scientifique](https://youtu.be/tzhNCpLRtCY)
- [Vidéo — Kidaia : la légende de l'échiquier](https://youtu.be/ae131n8HD8k)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
