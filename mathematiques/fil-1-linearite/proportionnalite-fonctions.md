---
id: Timmy-MAT-LIN-PFON-001
titre: De la proportionnalité aux fonctions : décrire une dépendance
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, proportionnalité, fonction affine, pourcentages, échelles, coût de série]
metiers: [Méthodes, Achats industriels]
ordre: 1
resume: Deux grandeurs sont proportionnelles quand on passe de l'une à l'autre en multipliant toujours par le même nombre ; la fonction affine ajoute une part fixe. Échelles de plans, pourcentages d'évolution, coûts de série et choix d'un fournisseur se lisent alors sur une droite.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Point de départ du fil** · **Sert à** : [fonctions de référence et second degré](fonctions-reference-second-degre.md) → [dérivation](derivation-vitesse.md) → [suites](suites-limites.md), [équations](../fil-5-algorithmique/equations-calcul-litteral.md) (fil 5), [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5), lecture de plans, calcul d'un prix

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · proportionnalité et fonctions : coefficient de proportionnalité, pourcentages, échelles, fonctions linéaires et affines (coefficient directeur, ordonnée à l'origine), résolution graphique d'équations

**À la fin de ce cours, vous saurez :**

- reconnaître une situation de proportionnalité et utiliser une échelle (exercices 1, 3 et 7) ;
- calculer une évolution en pourcentage, et revenir au prix de départ (exercices 2 et 5) ;
- trouver une fonction affine à partir de deux points (exercice 4) ;
- comparer deux tarifs par le calcul et sur un graphique (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une grandeur qui en suit une autre

Vous achetez 3 places de cinéma à 7 € : vous payez 21 €. Pour 6 places, vous payez 42 €. Deux fois plus de places coûtent deux fois plus cher : le prix et le nombre de places sont **proportionnels**.

Un plan d'atelier marche de la même façon. C'est le dessin d'une pièce, avec ses mesures. À l'**échelle** 1:2,5 (« 1 pour 2,5 »), chaque longueur réelle est divisée par 2,5, donc multipliée par 0,4. Une pièce de 100 mm mesure 40 mm sur le plan, une pièce de 200 mm en mesure 80.

Le nombre par lequel on multiplie est le **coefficient de proportionnalité**, noté $k$. Il vaut 7 pour les places de cinéma et 0,4 pour le plan. Il sert dans les deux sens :

- **Du réel au plan.** On multiplie par $k$.
- **Du plan au réel.** On divise par $k$.

::: facile
Une place de cinéma coûte 7 €.
2 fois plus de places : on paie 2 fois plus.
On dit que le prix et le nombre de places sont **proportionnels**.
Sur un plan, on multiplie chaque longueur par le même nombre.
Ce nombre est le **coefficient de proportionnalité**.
:::

## Une situation de proportionnalité se représente par une droite qui passe par l'origine

Dans un repère, plaçons les points (longueur réelle ; longueur sur le plan). Ils sont tous **alignés sur une droite qui passe par l'origine**. C'est logique : une longueur nulle reste nulle sur le plan.

La règle « je multiplie par 0,4 » s'appelle une **fonction linéaire**. On la note $f : x \mapsto 0{,}4\,x$, et on lit « à $x$, la fonction $f$ associe $0{,}4\,x$ ». Le nombre 0,4 se voit sur la droite : quand on avance de 1 mm réel, on monte de 0,4 mm sur le plan.

![1. Le tableau de proportionnalité à l'échelle 1:2,5 : 100, 200, 240 mm réels donnent 40, 80, 96 mm sur le plan. 2. Les points sont alignés sur la droite y = 0,4 x qui passe par l'origine ; la pente se lit sur un triangle : avancer de 100, monter de 40](img/prop-droite.svg)

::: facile
On place les points dans un repère.
Les points forment une **droite**.
Cette droite passe par l'**origine**, le point 0.
C'est la courbe d'une **fonction linéaire**.
:::

## Une fonction, c'est une machine plus générale

Tout n'est pas proportionnel. En taxi, on paie une prise en charge avant même de rouler, puis un prix par kilomètre. Deux fois plus de kilomètres ne coûtent pas deux fois plus cher.

À l'atelier, c'est pareil pour un **lot**, un groupe de pièces fabriquées ensemble. On paie d'abord le réglage de la machine, ici 1500 €, puis 8 € par pièce. Pour $n$ pièces, le coût en euros est :

$$C(n) = 8n + 1500$$

À chaque nombre $n$, on associe **un seul** nombre, le coût. C'est une **fonction**, et $C(n)$ se lit « $C$ de $n$ ». Deux mots servent souvent :

- **Image.** $C(100) = 2300$ : l'image de 100 est 2300.
- **Antécédent.** 100 est un antécédent de 2300.

Cette fonction est **affine** : on multiplie, puis on ajoute. Son graphique est encore une droite, mais elle ne passe plus par l'origine.

![1. La droite C(n) = 8n + 1500 coupe l'axe vertical à 1500 € (le coût fixe) ; sa pente se lit sur un triangle : 100 pièces de plus coûtent 800 € de plus. 2. La droite 8n, parallèle, passe par l'origine : c'est la partie proportionnelle](img/prop-affine.svg)

::: facile
Pour faire des pièces, on paie d'abord le réglage de la machine.
Ce réglage coûte 1500 €, une seule fois.
Ensuite, chaque pièce coûte 8 €.
Avec 2 fois plus de pièces, le coût fait moins que doubler.
Le coût est une **fonction affine** du nombre de pièces.
Sa courbe est une droite qui passe à côté de l'origine.
:::

## Les pourcentages sont des multiplications

Un vélo coûte 200 € et son prix augmente de 8 %. On garde les 200 €, et on ajoute 8 centièmes de 200 €. En tout, on a multiplié 200 par

$$1 + \frac{8}{100} = 1{,}08$$

Ce nombre est le **coefficient multiplicateur**. Pour une baisse de 10 %, on enlève 10 centièmes : le coefficient vaut 0,9.

Deux hausses de suite se **multiplient**, car la seconde porte sur un prix déjà augmenté. Deux hausses de 8 % donnent $1{,}08 \times 1{,}08 = 1{,}1664$, soit une hausse de 16,64 % et non de 16 %.

```mermaid
flowchart TB
    X["Grandeur x<br/>longueur, quantité"] --> K["× k<br/>proportionnalité"]
    X --> A["× a, puis + b<br/>fonction affine"]
    K --> D["Droite par<br/>l'origine"]
    A --> E["Droite qui coupe<br/>l'axe en b"]
    K --> P["Pourcentages,<br/>échelles"]
```

> **À retenir** :
>
> - **Proportionnalité.** On multiplie toujours par le même nombre $k$ : la droite passe par l'origine.
> - **Fonction affine.** On ajoute un nombre fixe $b$ : la droite coupe l'axe vertical en $b$.
> - **Dans les deux cas.** Le nombre qui multiplie dit ce que coûte une unité de plus.

::: facile
Un prix monte de 8 %.
On multiplie le prix par 1,08.
Un prix baisse de 10 %.
On multiplie le prix par 0,9.
Ce nombre est le **coefficient multiplicateur**.
2 hausses de suite : on **multiplie** les 2 coefficients.
:::

# Les formules

## La proportionnalité

Pour passer de $x$ à $y$, on multiplie toujours par le même nombre :

$$y = k\,x$$

- $x$ : la première grandeur, par exemple la longueur réelle ;
- $y$ : la seconde grandeur, par exemple la longueur sur le plan ;
- $k$ : le coefficient de proportionnalité, qu'on trouve par $k = \dfrac{y}{x}$.

Par exemple, 3 places à 7 € coûtent $7 \times 3 = 21$ €.

Dans un tableau de proportionnalité, le quotient $\dfrac{y}{x}$ est le même dans toutes les colonnes. C'est le test à faire en classe.

::: demonstration Pourquoi les points sont alignés avec l'origine

**Données.** Une fonction linéaire $f(x) = k\,x$ avec $k > 0$, et un nombre $x > 0$. On place les points $O(0\,;\,0)$, $H(1\,;\,0)$, $A(1\,;\,k)$, $K(x\,;\,0)$ et $M(x\,;\,k\,x)$.

**On cherche.** À montrer que $M$ est sur la droite $(OA)$.

**Raisonnement.** Démonstration directe : on prend le point de la droite $(OA)$ qui a la même abscisse que $M$, et on calcule sa hauteur avec le théorème de Thalès.

**Étape 1, la figure de Thalès.** Soit $N$ le point de la droite $(OA)$ d'abscisse $x$. Les droites $(HA)$ et $(KN)$ sont verticales, donc parallèles.

**Étape 2, la hauteur de $N$.** On applique le théorème de Thalès, puis on remplace $OH$ par 1, $OK$ par $x$ et $HA$ par $k$ :

:::: calcul La longueur KN
- [3] Les trois quotients de Thalès sont égaux ; on en garde deux :

  $$\frac{KN}{HA} = \frac{OK}{OH}$$

- [4] On remplace les longueurs connues :

  $$\frac{KN}{k} = \frac{x}{1}$$

- [1] On multiplie par $k$ :

  $$KN = k\,x$$

::::

**Étape 3, comparer $M$ et $N$.** Les deux points ont la même abscisse $x$ et la même ordonnée $k\,x$ : c'est le même point.

**Conclusion.** Tous les points du graphique sont sur la droite $(OA)$, qui passe par l'origine.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonctions linéaires »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Le tableau des longueurs réelles et des longueurs sur le plan (premier dessin du cours, partie 1).
- **Méthode.** On calcule $k = \dfrac{y}{x}$ dans chaque colonne.
- **Résultat.** Le quotient est le même partout :

  $$\frac{40}{100} = \frac{80}{200} = \frac{96}{240} = 0{,}4$$

- **Interprétation.** Le tableau est de proportionnalité. Sur la droite (partie 2 du dessin), avancer de 100 mm fait monter de $0{,}4 \times 100 = 40$ mm.

## La fonction affine

On multiplie par un nombre $a$, puis on ajoute un nombre $b$ :

$$f(x) = a\,x + b$$

- $a$ : le **coefficient directeur**, ce que gagne $f(x)$ quand $x$ augmente de 1 ;
- $b$ : l'**ordonnée à l'origine**, l'image de 0, là où la droite coupe l'axe vertical.

Par exemple, avec 3 € de prise en charge et 2 € par kilomètre, un trajet de 5 km coûte $2 \times 5 + 3 = 13$ €.

Si $b = 0$, la fonction est linéaire : c'est la proportionnalité. Si on connaît deux points de la droite, d'abscisses $x_1$ et $x_2$ différentes, on retrouve $a$ :

$$a = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

En mots : « de combien on monte », divisé par « de combien on avance ».

::: demonstration Le coefficient directeur à partir de deux points

**Données.** Une fonction affine $f(x) = a\,x + b$ et deux nombres différents $x_1$ et $x_2$.

**On cherche.** À retrouver $a$ avec les images $f(x_1)$ et $f(x_2)$.

**Raisonnement.** Démonstration directe : on soustrait les deux images. Le nombre $b$, présent dans les deux, disparaît.

**Étape 1, la différence des images.** On remplace, puis on réduit :

:::: calcul La part fixe disparaît
- [3] On écrit les deux images, la seconde entre parenthèses :

  $$f(x_2) - f(x_1) = (a\,x_2 + b) - (a\,x_1 + b)$$

- [4] On supprime les parenthèses, donc $-b$ annule $b$ :

  $$f(x_2) - f(x_1) = a\,x_2 - a\,x_1$$

- [1] On met $a$ en facteur :

  $$f(x_2) - f(x_1) = a\,(x_2 - x_1)$$

::::

**Étape 2, isoler $a$.** Les nombres $x_1$ et $x_2$ sont différents, donc $x_2 - x_1$ n'est pas nul. On divise par ce nombre :

$$a = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

**Conclusion.** Deux points suffisent pour trouver $a$. On trouve ensuite $b$ avec $b = f(x_1) - a\,x_1$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonctions affines »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Le dessin du coût $C(n) = 8n + 1500$.
- **Méthode.** On lit $b = C(0)$ sur l'axe vertical. Sur le triangle orange, on lit $a = \dfrac{800}{100}$.
- **Résultat.** $b = 1500$ € et $a = 8$ € par pièce.
- **Interprétation.** On paie 1500 € avant la première pièce, puis 8 € pour chaque pièce. La droite en pointillés, $8n$, monte aussi vite, mais elle part de 0.

## Pourcentages et coefficients multiplicateurs

Augmenter ou baisser de $t\,\%$, c'est multiplier par

$$c = 1 + \frac{t}{100}$$

- $t$ : le pourcentage, positif pour une hausse et négatif pour une baisse ;
- $c$ : le coefficient multiplicateur.

Par exemple, une hausse de 15 % donne $c = 1{,}15$ et une baisse de 15 % donne $c = 0{,}85$.

Quand deux évolutions se suivent, on multiplie leurs coefficients :

$$c_{\text{total}} = c_1 \times c_2$$

::: demonstration D'où vient le coefficient multiplicateur

**Données.** Un prix $p$, qui augmente de $t\,\%$.

**On cherche.** Le nouveau prix, puis le prix après une seconde évolution de coefficient $c_2$.

**Raisonnement.** Démonstration directe : prendre $t\,\%$ d'un nombre, c'est le multiplier par $\dfrac{t}{100}$ ; on ajoute ensuite cette hausse au prix.

**Étape 1, une évolution.** On ajoute la hausse au prix de départ :

:::: calcul Mettre le prix en facteur
- [3] Le nouveau prix est l'ancien, plus la hausse :

  $$p + \frac{t}{100} \times p$$

- [4] On écrit $p$ comme $1 \times p$ :

  $$1 \times p + \frac{t}{100} \times p$$

- [1] On met $p$ en facteur :

  $$\left(1 + \frac{t}{100}\right) \times p$$

::::

Pour une baisse, on enlève au lieu d'ajouter : cela revient à prendre $t$ négatif.

**Étape 2, deux évolutions.** La seconde s'applique au prix déjà changé, $c_1 \times p$ :

$$c_2 \times (c_1 \times p) = (c_1 \times c_2) \times p$$

**Conclusion.** Une évolution de $t\,\%$ multiplie le prix par $1 + \dfrac{t}{100}$, et deux évolutions le multiplient par $c_1 \times c_2$.

**Source.** [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026, classe de 3e, « Traduire une augmentation ou une diminution en pourcentages »](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf)

:::

**Ce que cela représente.**

- **Données.** Un prix de 100 € et deux hausses de 8 % l'une après l'autre.
- **Méthode.** On multiplie deux fois par $c = 1{,}08$.
- **Résultat.** $100 \times 1{,}08 = 108$, puis $108 \times 1{,}08 = 116{,}64$ €.
- **Interprétation.** La seconde hausse vaut 8 % de 108, donc 8,64 € et non 8 €. C'est ce qui donne 0,64 € de plus que l'addition des pourcentages.

![Deux hausses de 8 % à partir de 100 : 108 puis 116,64, comparées à l'addition fautive 108 puis 116 ; l'écart de 0,64 vient de ce que la deuxième hausse porte sur 108](img/prop-pourcentages.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $k$ | coefficient de proportionnalité | échelle 1:2,5, $k = 0{,}4$ |
| $a$ | coefficient directeur : ce que coûte une unité de plus | 8 € par pièce |
| $b$ | ordonnée à l'origine : la part fixe | 1500 € de réglage |
| $c = 1 + \frac{t}{100}$ | coefficient multiplicateur | +8 % : $c = 1{,}08$ |
| $\frac{C(n)}{n}$ | coût moyen d'une pièce | 23 € pour un lot de 100 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité,<br/>fonctions affines"] --> S["Second degré,<br/>fonctions de référence"]
    S --> D["Dérivation :<br/>pente locale"]
    P --> G["Pourcentages composés :<br/>suites géométriques"]
    P --> E["Équations<br/>(fil 5)"]
```

C'est le **premier maillon du fil 1**. Toute la suite suppose qu'on sait écrire une grandeur **en fonction** d'une autre. Les [fonctions de référence](fonctions-reference-second-degre.md) ajoutent des courbes qui ne sont plus des droites. La [dérivation](derivation-vitesse.md) mesure la pente de ces courbes, point par point. Les pourcentages qui se suivent mènent aux [suites géométriques](suites-limites.md).

Le fil 5 part du même endroit : retrouver $n$ à partir d'un coût, c'est [remonter une formule](../fil-5-algorithmique/equations-calcul-litteral.md), et ajuster une droite à des mesures, ce sont les [moindres carrés](../fil-5-algorithmique/moindres-carres.md).

# Exemple travaillé

**Le coût d'un lot de pièces.** Un atelier règle sa machine pour 1500 €, puis chaque pièce coûte 8 €. Le coût de $n$ pièces, en euros, est $C(n) = 8n + 1500$.

**Étape 1, reconnaître la fonction.** C'est une fonction affine, avec $a = 8$ (coût par pièce, en €/pièce) et $b = 1500$ (coût fixe de réglage, en €).

**Étape 2, calculer un coût.** Pour 100 pièces :

$$C(100) = 8 \times 100 + 1500 = 2300 \text{ €}$$

**Étape 3, retrouver une quantité.** Pour quel nombre de pièces le coût vaut-il 7900 € ? On cherche l'**antécédent** de 7900 : on résout l'équation

$$8n + 1500 = 7900$$

$$n = \frac{7900 - 1500}{8} = 800 \text{ pièces}$$

**Étape 4, le coût moyen par pièce.** On divise le coût total par le nombre de pièces :

$$p(n) = \frac{C(n)}{n} = 8 + \frac{1500}{n}$$

Pour 100 pièces, $p(100) = 8 + 15 = 23$ €. Pour 800 pièces, $p(800) = 8 + 1{,}875 = 9{,}875$ €, soit environ 9,88 €.

![1. La droite C(n) = 8n + 1500 pour n de 0 à 1000, avec les points (100 ; 2300) et (800 ; 7900). 2. Le coût moyen p(n) = 8 + 1500/n, qui descend de 23 € (n = 100) à 9,875 € (n = 800) et se rapproche de 8 €](img/prop-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Le coût total $C(n) = 8n + 1500$ est une droite qui monte de 8 € par pièce : $C(100) = 2300$ €, et $C(n) = 7900$ pour $n = 800$.
- **Panneau 2.** Le coût moyen $C(n)/n$ n'est **pas** une droite : il descend vite, puis de plus en plus lentement, vers 8 €.
- **Interprétation.** Les 1500 € fixes sont partagés entre de plus en plus de pièces : c'est l'**effet de série**.

**Étape 5, interpréter.** Produire par petits lots coûte cher à la pièce. Dans un grand lot, le réglage ne pèse presque plus : le coût moyen se rapproche des 8 € de chaque pièce.

# Pièges classiques

> **Piège classique** : croire que tout ce qui monte est proportionnel.
>
> - **Copie fautive.** « 100 pièces coûtent 2300 €, donc 200 pièces coûtent 4600 €. »
> - **Diagnostic.** Le réglage de 1500 € n'est payé qu'une fois : $C(n) = 8n + 1500$ est affine, pas linéaire.
> - **Correction.** $C(200) = 8 \times 200 + 1500 = 3100$ €. Le test : la droite passe-t-elle par l'origine ?

> **Piège n°2** : utiliser l'échelle dans le mauvais sens.
>
> - **Copie fautive.** « À l'échelle 1:10, un trou de 6 mm sur le plan mesure 0,6 mm en vrai. »
> - **Diagnostic.** À l'échelle 1:10, le plan est plus petit que la pièce, pas l'inverse.
> - **Correction.** Le trou mesure $6 \times 10 = 60$ mm en vrai.

> **Piège n°3** : additionner des pourcentages.
>
> - **Copie fautive.** « +8 %, puis +8 %, cela fait +16 %. »
> - **Diagnostic.** La seconde hausse porte sur un prix déjà augmenté.
> - **Correction.** On multiplie : $1{,}08 \times 1{,}08 = 1{,}1664$, soit +16,64 %.

> **Piège n°4** : revenir en arrière avec le même pourcentage.
>
> - **Copie fautive.** « Après 20 % de remise, l'article coûte 80 €. Avant, il coûtait 80 € plus 20 %, donc 96 €. »
> - **Diagnostic.** Les 20 % ont été calculés sur le prix de départ, pas sur 80 €.
> - **Correction.** On divise par le coefficient : $80 \div 0{,}8 = 100$ €.

> **Piège n°5** : confondre image et antécédent.
>
> - **Copie fautive.** « $C(n) = 8n + 1500$. L'antécédent de 2300 est $8 \times 2300 + 1500 = 19\,900$. »
> - **Diagnostic.** Ce calcul donne l'image de 2300.
> - **Correction.** L'antécédent est le nombre $n$ de départ : on résout $8n + 1500 = 2300$, et $n = 100$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Échelles de plans

**Difficulté : 1/5**

1. Une pièce de 240 mm est dessinée à l'échelle 1:2,5. Quelle est sa longueur sur le plan ? Et à l'échelle 1:5 ?
2. Sur un plan à l'échelle 1:10, un trou mesure 6 mm. Quel est son diamètre réel ?

**Solution**

1. **Du réel au plan, on multiplie par $k$.** Pour 1:2,5,

   $$k = \frac{1}{2{,}5} = 0{,}4$$

   pour 1:5, $k = 0{,}2$ :

   $$240 \times 0{,}4 = 96 \text{ mm} \qquad 240 \times 0{,}2 = 48 \text{ mm}$$

2. **Du plan au réel, on divise par $k$.** Pour 1:10, $k = 0{,}1$ :

   $$\frac{6}{0{,}1} = 60 \text{ mm}$$

   Vérification : $60 \times 0{,}1 = 6$ ✓.

::: demonstration

**Données.** Échelle 1:2,5 et 1:5 pour une pièce de 240 mm ; échelle 1:10 pour un trou de 6 mm sur le plan.

**On cherche.** Les longueurs sur le plan, puis le diamètre réel du trou.

**Raisonnement.** Démonstration directe : l'échelle donne le coefficient de proportionnalité, puis on multiplie ou on divise par ce coefficient.

**Étape 1.** À l'échelle $1:e$, la longueur sur le plan est proportionnelle à la longueur réelle, de coefficient $k = \dfrac{1}{e}$ :

$$k_{2{,}5} = \frac{1}{2{,}5} = 0{,}4 \qquad k_5 = \frac{1}{5} = 0{,}2 \qquad k_{10} = \frac{1}{10} = 0{,}1$$

**Étape 2.** Du réel au plan, on multiplie par $k$ :

$$240 \times 0{,}4 = 96 \qquad 240 \times 0{,}2 = 48$$

**Étape 3.** Du plan au réel, on divise par $k$ :

$$\frac{6}{0{,}1} = 60$$

**Conclusion.** La pièce mesure 96 mm sur le plan à l'échelle 1:2,5 et 48 mm à l'échelle 1:5 ; le trou mesure 60 mm en réalité.

:::

```python run
real_length = 240
for e in (2.5, 5):
    k = 1 / e
    text = f"échelle 1:{e} : k = {k:.1f}, plan = {real_length * k:.0f} mm"
    print(text.replace(".", ","))
k10 = 1 / 10
print(f"échelle 1:10 : trou réel = {6 / k10:.0f} mm")
```

![Les droites plan = k × réel pour les échelles 1:2,5 (k = 0,4), 1:5 (k = 0,2) et 1:10 (k = 0,1), avec les points (240 ; 96), (240 ; 48) et (60 ; 6)](img/prop-graphe-ex1.svg)

**Sur le graphe.**

- **Droites.** Les trois échelles sont trois droites issues de l'origine, de coefficients 0,4, 0,2 et 0,1 : plus l'échelle « réduit », plus la droite est couchée.
- **Lectures.** $0{,}4 \times 240 = 96$ mm et $0{,}2 \times 240 = 48$ mm pour la pièce de 240 mm.
- **Lecture à l'envers.** Sur la droite 1:10, 6 mm sur le plan donnent $6 / 0{,}1 = 60$ mm réels.
- **Interprétation.** Une échelle est une fonction linéaire : on la lit dans les deux sens.

## Exercice 2 — Évolution du prix de l'acier

**Difficulté : 2/5**

L'acier d'un atelier coûte 1,20 €/kg. Il augmente de 8 % une première année, de 8 % la deuxième, puis baisse de 10 % la troisième.

1. Calculer le prix après chaque année.
2. Quelle est l'évolution totale en pourcentage ?

**Solution**

1. **Multiplier par le coefficient de chaque année.**

   $$1{,}20 \times 1{,}08 = 1{,}296 \qquad 1{,}296 \times 1{,}08 \approx 1{,}400 \qquad 1{,}400 \times 0{,}9 \approx 1{,}260 \text{ €/kg}$$

2. **Coefficient total.**

   $$1{,}08 \times 1{,}08 \times 0{,}9 \approx 1{,}0498$$

   Le prix a augmenté d'environ **4,98 %** en trois ans, et non de $8 + 8 - 10 = 6\,\%$. Vérification : $1{,}20 \times 1{,}0498 \approx 1{,}260$ ✓.

::: demonstration

**Données.** Prix de départ 1,20 €/kg ; évolutions +8 %, +8 %, −10 %.

**On cherche.** Le prix après chaque année et l'évolution totale.

**Raisonnement.** Démonstration directe : chaque évolution donne un coefficient multiplicateur, et le coefficient global est leur produit.

**Étape 1.** Une évolution de $t\,\%$ correspond au coefficient multiplicateur $1 + \dfrac{t}{100}$ :

$$c_1 = c_2 = 1{,}08 \qquad c_3 = 1 - 0{,}10 = 0{,}9$$

**Étape 2.** On applique les coefficients l'un après l'autre :

$$1{,}20 \times 1{,}08 = 1{,}296 \qquad 1{,}296 \times 1{,}08 = 1{,}39968 \qquad 1{,}39968 \times 0{,}9 = 1{,}259712$$

**Étape 3.** Le coefficient multiplicateur global est le produit des coefficients :

$$c = 1{,}08 \times 1{,}08 \times 0{,}9 = 1{,}04976$$

Il correspond à une évolution de $(1{,}04976 - 1) \times 100 \approx 4{,}98\,\%$.

**Conclusion.** Le prix passe à 1,296 €, puis environ 1,400 € et 1,260 €/kg ; l'évolution totale est une hausse d'environ 4,98 %, et non de 6 %.

:::

```python run
price = 1.20
for t in (8, 8, -10):
    price *= 1 + t / 100
    print(f"évolution {t:+d} % : {price:.4f} €/kg".replace(".", ","))
c = 1.08 * 1.08 * 0.9
text = f"coefficient global {c:.5f}, soit {100 * (c - 1):+.2f} %"
print(text.replace(".", ","))
```

![Le prix de l'acier année par année : 1,20 ; 1,296 ; 1,400 ; 1,260 €/kg, comparé au calcul fautif par addition des pourcentages qui donnerait 1,272 €/kg](img/prop-graphe-ex2.svg)

**Sur le graphe.**

- **Barres bleues.** Les vrais prix : $1{,}200 \to 1{,}296 \to 1{,}400 \to 1{,}260$ €/kg.
- **Marches.** Les hausses font $+0{,}096$ puis $+0{,}104$, car chacune porte sur un prix déjà augmenté ; la baisse de 10 % porte sur 1,400, d'où $-0{,}140$.
- **Trait gris.** L'addition des pourcentages donnerait $1{,}200 \times 1{,}06 = 1{,}272$ €/kg, au-dessus du vrai prix final.
- **Interprétation.** Des pourcentages successifs se multiplient, ils ne s'additionnent pas.

## Exercice 3 — Masse des barres en stock

**Difficulté : 2/5**

Le magasin de l'atelier pèse des barres plates d'acier de même section :

| Longueur $L$ (m) | 0,5 | 1,2 | 2 | 3 |
|---|---|---|---|---|
| Masse $m$ (kg) | 3,1 | 7,44 | 12,4 | 18,6 |

1. Montrer que la masse est proportionnelle à la longueur et donner le coefficient de proportionnalité.
2. Quelle est la masse d'une barre de 4,5 m ?
3. Le palan, l'appareil de levage de l'atelier, soulève au plus 50 kg. Quelle longueur de barre peut-il soulever au maximum ?

**Solution**

1. **On calcule le quotient $\dfrac{m}{L}$ de chaque colonne.**

   $$\frac{3{,}1}{0{,}5} = 6{,}2 \qquad \frac{7{,}44}{1{,}2} = 6{,}2 \qquad \frac{12{,}4}{2} = 6{,}2 \qquad \frac{18{,}6}{3} = 6{,}2$$

   Le quotient est toujours le même : la masse est proportionnelle à la longueur, de coefficient $k = 6{,}2$ kg par mètre.

2. **Du mètre au kilogramme, on multiplie par $k$.**

   $$m = 6{,}2 \times 4{,}5 = 27{,}9 \text{ kg}$$

3. **Du kilogramme au mètre, on divise par $k$.**

   $$L = \frac{50}{6{,}2} \approx 8{,}06 \text{ m}$$

   Le palan soulève une barre d'au plus 8 m environ. Vérification : $6{,}2 \times 8 = 49{,}6$ kg, sous la limite ✓.

::: demonstration

**Données.** Le tableau des longueurs et des masses ; la limite de 50 kg du palan.

**On cherche.** Le coefficient de proportionnalité, la masse d'une barre de 4,5 m et la longueur la plus grande que le palan soulève.

**Raisonnement.** Démonstration directe : un tableau est de proportionnalité quand tous les quotients $\dfrac{m}{L}$ sont égaux ; ce quotient est le coefficient $k$, puis $m = k\,L$ et $L = \dfrac{m}{k}$.

**Étape 1.** On calcule les quatre quotients :

$$\frac{3{,}1}{0{,}5} = \frac{7{,}44}{1{,}2} = \frac{12{,}4}{2} = \frac{18{,}6}{3} = 6{,}2$$

Ils sont égaux, donc $m = 6{,}2\,L$.

**Étape 2.** Pour $L = 4{,}5$ m :

$$m = 6{,}2 \times 4{,}5 = 27{,}9$$

**Étape 3.** Le palan supporte la barre tant que $6{,}2\,L \leqslant 50$, c'est-à-dire tant que

$$L \leqslant \frac{50}{6{,}2} \approx 8{,}06$$

**Conclusion.** La masse est proportionnelle à la longueur, de coefficient 6,2 kg/m. Une barre de 4,5 m pèse 27,9 kg. Le palan soulève une barre d'au plus 8,06 m environ.

:::

```python run
lengths = [0.5, 1.2, 2, 3]
masses = [3.1, 7.44, 12.4, 18.6]
quotients = [round(m / L, 3) for L, m in zip(lengths, masses)]
print("quotients m / L :", *[f"{q}".replace(".", ",") for q in quotients])
k = quotients[0]
print(f"barre de 4,5 m : {k * 4.5:.1f} kg".replace(".", ","))
print(f"longueur maximale pour 50 kg : {50 / k:.2f} m".replace(".", ","))
```

![La droite m = 6,2 × L passe par l'origine et par les quatre points du tableau ; le point (4,5 ; 27,9) ; la limite de 50 kg du palan est atteinte pour L ≈ 8,06 m](img/prop-graphe-ex3.svg)

**Sur le graphe.**

- **Points bleus.** Les quatre colonnes du tableau sont alignées sur une droite qui passe par l'origine : c'est le signe de la proportionnalité.
- **Lecture.** Pour $L = 4{,}5$ m, la droite donne $m = 27{,}9$ kg.
- **Lecture à l'envers.** La ligne orange des 50 kg coupe la droite à l'abscisse $50 \div 6{,}2 \approx 8{,}06$ m.
- **Interprétation.** Connaître $k$ suffit pour passer de la longueur à la masse, et de la masse à la longueur.

## Exercice 4 — Retrouver un devis à partir de deux commandes

**Difficulté : 3/5**

Une bride est une pièce plate qui sert à fixer un tuyau. Un sous-traitant en fabrique. Il a facturé 650 € pour une commande de 50 brides, puis 1 210 € pour 120 brides. Son prix suit une fonction affine $C(n) = a\,n + b$ du nombre $n$ de brides.

1. Calculer le coefficient directeur $a$. Que représente-t-il ?
2. Calculer l'ordonnée à l'origine $b$. Que représente-t-elle ?
3. Combien coûteront 200 brides ? Quel est alors le prix de revient d'une bride ?

**Solution**

1. **Le coefficient directeur est l'accroissement du coût divisé par l'accroissement du nombre de pièces.**

   $$a = \frac{1\,210 - 650}{120 - 50} = \frac{560}{70} = 8$$

   Chaque bride de plus coûte 8 € : c'est le coût par pièce.

2. **On remplace dans une des deux commandes.** Avec $C(50) = 650$ :

   $$8 \times 50 + b = 650 \qquad \text{donc} \qquad b = 650 - 400 = 250$$

   Les 250 € sont les frais fixes de la commande (réglage de la machine, programme), payés même pour une seule bride. Vérification : $C(120) = 960 + 250 = 1\,210$ ✓.

3. **On applique la fonction.**

   $$C(200) = 8 \times 200 + 250 = 1\,850 \text{ €}$$

   Le prix de revient d'une bride vaut

   $$\frac{1\,850}{200} = 9{,}25 \text{ €}$$

   contre $650 \div 50 = 13$ € pour la première commande : les frais fixes se partagent sur plus de pièces.

::: demonstration

**Données.** $C(n_1) = C_1$ et $C(n_2) = C_2$, avec $C(n) = a\,n + b$. Ici $n_1 = 50$, $C_1 = 650$, $n_2 = 120$ et $C_2 = 1\,210$.

**On cherche.** Les nombres $a$ et $b$, puis $C(200)$ et le prix d'une bride.

**Raisonnement.** Démonstration directe : on soustrait les deux égalités pour faire disparaître $b$, puis on remplace $a$ dans la première.

**Étape 1, les formules.** On écrit les deux commandes, puis on les soustrait :

:::: calcul Trouver a et b
- [3] Les deux commandes donnent $C_1 = a\,n_1 + b$ et $C_2 = a\,n_2 + b$. On soustrait la première de la seconde :

  $$C_2 - C_1 = a\,(n_2 - n_1)$$

- [4] On divise par $n_2 - n_1$, qui n'est pas nul :

  $$a = \frac{C_2 - C_1}{n_2 - n_1}$$

- [1] La première commande donne ensuite $b$ :

  $$b = C_1 - a\,n_1$$

::::

**Étape 2, les nombres.** On remplace, d'abord dans $a$, puis dans $b$ :

$$a = \frac{1\,210 - 650}{120 - 50} = \frac{560}{70} = 8 \qquad b = 650 - 8 \times 50 = 250$$

**Étape 3, les 200 brides.** On calcule l'image de 200 :

$$C(200) = 8 \times 200 + 250 = 1\,850$$

On partage entre les 200 brides :

$$\frac{1\,850}{200} = 9{,}25$$

**Conclusion.** $C(n) = 8\,n + 250$ : 8 € par bride et 250 € de frais fixes. Les 200 brides coûtent 1 850 €, soit 9,25 € par bride.

:::

```python run
n1, c1 = 50, 650
n2, c2 = 120, 1210
a = (c2 - c1) / (n2 - n1)
b = c1 - a * n1
print(f"a = {a:.0f} € par bride, b = {b:.0f} € de frais fixes")
print(f"vérification : C(120) = {a * 120 + b:.0f} €")
c200 = a * 200 + b
text = f"C(200) = {c200:.0f} €, soit {c200 / 200:.2f} € par bride"
print(text.replace(".", ","))
```

![La droite C(n) = 8 n + 250 passe par (50 ; 650) et (120 ; 1 210), coupe l'axe vertical en 250 € et passe par (200 ; 1 850)](img/prop-graphe-ex4.svg)

**Sur le graphe.**

- **Deux points.** Les deux commandes, (50 ; 650) et (120 ; 1 210), suffisent à tracer la droite.
- **Pente.** Entre les deux points, on avance de 70 brides et on monte de 560 € : 8 € par bride.
- **Ordonnée à l'origine.** La droite coupe l'axe vertical en 250 € : ce sont les frais fixes.
- **Interprétation.** Le point (200 ; 1 850) se lit sur le prolongement de la droite, tant que le tarif ne change pas.

## Exercice 5 — Remise, puis TVA

**Difficulté : 3/5**

Un fournisseur accorde une remise de 15 % sur son prix catalogue hors taxe. Après remise, une fraise, l'outil tournant qui taille le métal, coûte 51 € hors taxe.

1. Quel était le prix catalogue de la fraise ?
2. On ajoute ensuite la TVA (taxe sur la valeur ajoutée) de 20 %. Quel est le prix payé toutes taxes comprises ?
3. Un collègue affirme : « −15 % puis +20 %, cela fait +5 % sur le prix catalogue. » A-t-il raison ?

**Solution**

1. **On divise par le coefficient de la remise.** Une baisse de 15 % multiplie le prix par 0,85 :

   $$\text{prix catalogue} = \frac{51}{0{,}85} = 60 \text{ €}$$

   Vérification : $60 \times 0{,}85 = 51$ ✓.

2. **On multiplie par le coefficient de la TVA.**

   $$51 \times 1{,}2 = 61{,}20 \text{ €}$$

3. **On multiplie les coefficients.**

   $$0{,}85 \times 1{,}2 = 1{,}02$$

   Le prix final vaut 1,02 fois le prix catalogue : la hausse est de **2 %**, et non de 5 %. Vérification : $60 \times 1{,}02 = 61{,}20$ ✓.

::: demonstration

**Données.** Une remise de 15 %, un prix après remise $r = 51$ €, une TVA (taxe sur la valeur ajoutée) de 20 %.

**On cherche.** Le prix catalogue $x$, le prix toutes taxes comprises et l'évolution totale.

**Raisonnement.** Démonstration directe : chaque évolution multiplie le prix par son coefficient. Pour revenir en arrière, on divise.

**Étape 1, les formules.** Soit $c_1$ le coefficient de la remise et $c_2$ celui de la TVA. Le prix après remise est $r = c_1 \times x$, donc

$$x = \frac{r}{c_1}$$

Le prix payé est $c_2 \times r$, et le coefficient total est $c_1 \times c_2$.

**Étape 2, les deux prix.** On a $c_1 = 1 - 0{,}15 = 0{,}85$ et $c_2 = 1 + 0{,}20 = 1{,}2$. Donc :

$$x = \frac{51}{0{,}85} = 60 \qquad 1{,}2 \times 51 = 61{,}2$$

**Étape 3, l'évolution totale.** On multiplie les deux coefficients :

$$0{,}85 \times 1{,}2 = 1{,}02$$

Il correspond à une hausse de $(1{,}02 - 1) \times 100 = 2\,\%$.

**Conclusion.** Le prix catalogue était de 60 € et le prix payé est de 61,20 €. L'évolution totale est de +2 % : le collègue se trompe.

:::

```python run
discounted = 51
list_price = discounted / 0.85
price_with_tax = discounted * 1.2
print(f"prix catalogue : {list_price:.2f} €".replace(".", ","))
print(f"prix avec la taxe : {price_with_tax:.2f} €".replace(".", ","))
c = 0.85 * 1.2
text = f"coefficient global {c:.2f}, soit {100 * (c - 1):+.0f} %"
print(text.replace(".", ","))
```

![Les droites y = 0,85 x (après remise) et y = 1,02 x (prix TTC) comparées à y = x ; pour un prix catalogue de 60 €, on lit 51 € après remise et 61,20 € TTC](img/prop-graphe-ex5.svg)

**Sur le graphe.**

- **Droite bleue.** Le prix après remise, $y = 0{,}85\,x$ : elle passe par (60 ; 51).
- **Lecture à l'envers.** Partir de 51 € sur l'axe vertical et rejoindre la droite bleue ramène au prix catalogue de 60 €.
- **Droite violette.** Le prix toutes taxes comprises, $y = 1{,}02\,x$, presque confondue avec $y = x$ : on ne paie que 2 % de plus que le prix catalogue.
- **Interprétation.** Une remise puis une hausse se composent en multipliant leurs coefficients.

## Exercice 6 — Choisir un fournisseur pour une série

**Difficulté : 4/5**

Une pièce en plastique est fabriquée dans un moule, où l'on injecte le plastique chaud. Deux fournisseurs répondent :

- fournisseur A : moule à 12 000 €, puis 2,40 € par pièce ;
- fournisseur B : moule plus simple à 4 000 €, puis 3,10 € par pièce (cycle plus long).

![1. Les deux offres : A, moule 12 000 € et 2,40 € par pièce ; B, moule 4 000 € et 3,10 € par pièce. 2. Le coût de 5000 pièces décomposé en part fixe et part variable : A 12 000 + 12 000 = 24 000 € ; B 4 000 + 15 500 = 19 500 €](img/prop-injection.svg)

1. Écrire le coût total de chaque fournisseur en fonction du nombre $n$ de pièces.
2. Quel fournisseur choisir pour 5000 pièces ? Quel est alors le prix de revient d'une pièce ?
3. Pour quelle quantité les deux offres coûtent-elles le même prix ? À partir de quelle quantité le fournisseur A devient-il le moins cher ? Quel choix pour une série de 20 000 pièces ?

**Solution**

1. **Deux fonctions affines.**

   $$C_A(n) = 2{,}4\,n + 12\,000 \qquad C_B(n) = 3{,}1\,n + 4\,000$$

2. **Pour 5000 pièces.**

   $$C_A(5000) = 24\,000 \text{ €} \qquad C_B(5000) = 19\,500 \text{ €}$$

   **B est moins cher.** Le prix de revient vaut

   $$\frac{19\,500}{5000} = 3{,}90\text{ €}$$

   par pièce (contre 4,80 € chez A).

3. **Le point de bascule.** Les deux coûts sont égaux quand $C_A(n) = C_B(n)$ :

   $$2{,}4\,n + 12\,000 = 3{,}1\,n + 4\,000$$

   $$8\,000 = 0{,}7\,n$$

   $$n = \frac{8\,000}{0{,}7} \approx 11\,428{,}6$$

   Sur le graphe, la droite de A passe sous celle de B à droite de ce point : à partir de **11 429 pièces**, le gros moule de A est rentabilisé. Pour 20 000 pièces : $C_A = 60\,000$ € contre $C_B = 66\,000$ € : **on choisit A**, qui fait économiser 6 000 €.

::: demonstration

**Données.** Chez A, 12 000 € de moule et 2,40 € par pièce. Chez B, 4 000 € de moule et 3,10 € par pièce.

**On cherche.** Les deux fonctions de coût, le choix pour 5000 pièces, la quantité d'égalité et le choix pour 20 000 pièces.

**Raisonnement.** Démonstration directe : on écrit chaque coût sous la forme $a\,n + b$, puis on cherche quand les deux coûts sont égaux.

**Étape 1, l'égalité.** On note $a$ le prix d'une pièce et $b$ le prix du moule chez A, $a'$ et $b'$ chez B :

:::: calcul La quantité d'égalité
- [3] On écrit que les deux coûts sont égaux :

  $$a\,n + b = a'\,n + b'$$

- [4] On soustrait $a\,n$ et $b'$ des deux côtés :

  $$b - b' = (a' - a)\,n$$

- [1] On divise par $a' - a$, qui n'est pas nul :

  $$n = \frac{b - b'}{a' - a}$$

::::

**Étape 2, les nombres.** Ici $C_A(n) = 2{,}4\,n + 12\,000$ et $C_B(n) = 3{,}1\,n + 4\,000$. On remplace :

$$n = \frac{12\,000 - 4\,000}{3{,}1 - 2{,}4} = \frac{8\,000}{0{,}7} \approx 11\,428{,}6$$

**Étape 3, les 5000 pièces.** On calcule les deux images de 5000 :

$$C_A(5000) = 24\,000 \qquad C_B(5000) = 19\,500$$

Une pièce coûte alors $19\,500 \div 5000 = 3{,}90$ € chez B.

**Étape 4, les 20 000 pièces.** Le coefficient directeur de A est le plus petit : après le point d'égalité, la droite de A est en dessous. On le vérifie :

$$C_A(20\,000) = 60\,000 \qquad C_B(20\,000) = 66\,000$$

**Conclusion.** Pour 5000 pièces, on choisit B (19 500 €, soit 3,90 € par pièce). A devient moins cher à partir de 11 429 pièces. Pour 20 000 pièces, on choisit A et on économise 6 000 €.

:::

```python run
def cost_a(n): return 2.4 * n + 12_000


def cost_b(n): return 3.1 * n + 4_000


print(f"5000 pièces : {cost_a(5000):.0f} € (A) contre "
      f"{cost_b(5000):.0f} € (B)")
print(f"une pièce chez B : {cost_b(5000) / 5000:.2f} €".replace(".", ","))
n0 = 8_000 / 0.7
print(f"égalité pour n = {n0:.1f}".replace(".", ","))
first = next(n for n in range(1, 30_000) if cost_a(n) < cost_b(n))
print("A moins cher à partir de", first, "pièces")
print(f"20 000 pièces : {cost_a(20_000):.0f} € (A) contre "
      f"{cost_b(20_000):.0f} € (B)")
```

![Les deux droites de coût CA(n) = 2,4 n + 12 000 et CB(n) = 3,1 n + 4 000 pour n de 0 à 22 000 : elles se croisent en n ≈ 11 429 ; à 5000 pièces, B est en dessous (19 500 contre 24 000 €) ; à 20 000, A est en dessous (60 000 contre 66 000 €)](img/prop-graphe-ex6.svg)

**Sur le graphe.**

- **Droite de A.** Elle part plus haut (12 000 € de moule) mais monte moins vite, de coefficient directeur 2,40.
- **Droite de B.** Elle part plus bas mais monte plus vite, de coefficient directeur 3,10.
- **Intersection.** Au point d'abscisse $n \approx 11\,429$ : c'est la **résolution graphique** de $C_A(n) = C_B(n)$.
- **Interprétation.** À gauche, B est en dessous : bon choix pour les petites séries. À droite, A passe en dessous et l'écart grandit de $3{,}10 - 2{,}40 = 0{,}70$ € par pièce.

**Choisir un procédé, c'est comparer deux droites : la part fixe pèse sur les petites séries, le coût unitaire sur les grandes.**

## Exercice 7 — Goussets découpés au laser (exercice pivot : chiffrage d'une découpe)

**Difficulté : 5/5**

Un gousset est un renfort en forme de triangle rectangle, soudé dans l'angle d'un bâti. Sur le plan à l'échelle 1:5, les côtés de son angle droit mesurent $AB = 60$ mm et $AC = 80$ mm. L'atelier découpe les goussets au laser, qui suit tout le contour du triangle.

![1. Le gousset sur le plan à l'échelle 1:5 : triangle rectangle en A, AB = 60 mm, AC = 80 mm, hypoténuse BC à trouver. 2. Les deux offres : laser de l'atelier, 15 € de mise en route par série et 0,90 € par mètre découpé ; sous-traitant, 1,50 € par gousset sans frais fixes](img/prop-gousset.svg)

1. Calculer les longueurs réelles de $AB$ et $AC$.
2. Calculer la longueur réelle de l'hypoténuse $BC$, puis la longueur de découpe d'un gousset, en mètres.
3. Écrire le coût $L(n)$ de la découpe laser d'une série de $n$ goussets, puis le coût $S(n)$ chez le sous-traitant.
4. À partir de combien de goussets la découpe laser est-elle la moins chère ? Que choisir pour une série de 100 goussets ?

**Rappel.** Le triangle $ABC$ est rectangle en $A$, donc $BC^2 = AB^2 + AC^2$. C'est le théorème de Pythagore : voir le cours [Pythagore et contrôle d'équerre](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md).

**Solution**

1. **Du plan au réel, on divise par $k = 0{,}2$ (échelle 1:5).**

   $$AB = \frac{60}{0{,}2} = 300 \text{ mm} \qquad AC = \frac{80}{0{,}2} = 400 \text{ mm}$$

2. **Pythagore donne l'hypoténuse.**

   $$BC^2 = 300^2 + 400^2 = 90\,000 + 160\,000 = 250\,000$$

   $$BC = \sqrt{250\,000} = 500 \text{ mm}$$

   La découpe suit le contour : $300 + 400 + 500 = 1\,200$ mm, soit **1,2 m** par gousset.

3. **Deux fonctions.** Le laser coûte $0{,}90 \times 1{,}2 = 1{,}08$ € par gousset, plus 15 € par série :

   $$L(n) = 1{,}08\,n + 15 \qquad S(n) = 1{,}5\,n$$

   $L$ est affine, $S$ est linéaire.

4. **On résout $L(n) < S(n)$.**

   $$1{,}08\,n + 15 < 1{,}5\,n$$

   $$15 < 0{,}42\,n$$

   $$n > \frac{15}{0{,}42} \approx 35{,}7$$

   Le laser est moins cher **à partir de 36 goussets**. Pour 100 goussets : $L(100) = 123$ € contre $S(100) = 150$ € : **on découpe au laser**, et on économise 27 €.

::: demonstration

**Données.** Plan à l'échelle 1:5, donc $k = 0{,}2$. Sur le plan, $AB = 60$ mm et $AC = 80$ mm, avec un angle droit en $A$. Laser : $m = 15$ € par série et $q = 0{,}90$ € par mètre. Sous-traitant : $s = 1{,}50$ € par gousset.

**On cherche.** Les côtés réels, la longueur de découpe, les deux coûts et la quantité à partir de laquelle le laser est le moins cher.

**Raisonnement.** Démonstration directe : l'échelle donne les côtés, Pythagore donne l'hypoténuse, puis on compare une fonction affine et une fonction linéaire.

**Étape 1, les deux coûts en lettres.** On note $\ell$ la longueur de découpe d'un gousset, en mètres. Le laser coûte $L(n) = q\,\ell\,n + m$ et le sous-traitant $S(n) = s\,n$. On résout $L(n) < S(n)$ :

:::: calcul À partir de quand le laser est moins cher
- [3] On écrit l'inégalité :

  $$q\,\ell\,n + m < s\,n$$

- [4] On soustrait $q\,\ell\,n$ des deux côtés :

  $$m < (s - q\,\ell)\,n$$

- [1] On divise par $s - q\,\ell$. Ce nombre doit être positif, pour que l'inégalité garde son sens :

  $$n > \frac{m}{s - q\,\ell}$$

::::

**Étape 2, la longueur de découpe en lettres.** Le triangle est rectangle en $A$. D'après le théorème de Pythagore, $BC^2 = AB^2 + AC^2$, et la découpe fait le tour :

$$\ell = AB + AC + BC$$

**Étape 3, les longueurs.** On divise d'abord les longueurs du plan par $k$ :

$$AB = \frac{60}{0{,}2} = 300 \qquad AC = \frac{80}{0{,}2} = 400$$

Ensuite, le carré de l'hypoténuse vaut $90\,000 + 160\,000 = 250\,000$. $BC$ est une longueur, donc un nombre positif : $BC = 500$ mm. Le contour mesure $300 + 400 + 500 = 1\,200$ mm, soit $\ell = 1{,}2$ m.

**Étape 4, les nombres.** On a $q\,\ell = 0{,}90 \times 1{,}2 = 1{,}08$, donc $L(n) = 1{,}08\,n + 15$ et $S(n) = 1{,}5\,n$. Comme $1{,}5 - 1{,}08 = 0{,}42$ est positif :

$$n > \frac{15}{0{,}42} \approx 35{,}7$$

Le nombre $n$ est entier : le laser est moins cher dès $n = 36$. Pour 100 goussets, $L(100) = 123$ et $S(100) = 150$.

**Conclusion.** Le gousset réel mesure 300 mm sur 400 mm, avec une hypoténuse de 500 mm et 1,2 m de découpe. Le laser est moins cher à partir de 36 goussets. Pour 100 goussets, il coûte 123 € au lieu de 150 €.

:::

```python run
import math
k = 1 / 5
ab, ac = 60 / k, 80 / k
bc = math.sqrt(ab ** 2 + ac ** 2)
outline = (ab + ac + bc) / 1000
print(f"AB = {ab:.0f} mm, AC = {ac:.0f} mm, BC = {bc:.0f} mm")
print(f"contour = {outline:.1f} m".replace(".", ","))


def laser(n):
    return 0.90 * outline * n + 15


def subcontractor(n):
    return 1.5 * n


first = next(n for n in range(1, 200) if laser(n) < subcontractor(n))
n0 = 15 / (1.5 - 0.90 * outline)
print(f"égalité pour n = {n0:.1f}".replace(".", ","))
print(f"laser moins cher dès {first} goussets")
print(f"100 goussets : laser {laser(100):.0f} €")
print(f"100 goussets : sous-traitant {subcontractor(100):.0f} €")
```

![Les droites L(n) = 1,08 n + 15 (laser) et S(n) = 1,5 n (sous-traitant) se croisent en n ≈ 35,7 ; à 100 goussets, le laser coûte 123 € et le sous-traitant 150 €](img/prop-graphe-ex7.svg)

**Sur le graphe.**

- **Droite orange.** Le sous-traitant, $S(n) = 1{,}5\,n$ : une droite qui passe par l'origine, car il n'a pas de frais fixes.
- **Droite bleue.** Le laser part de 15 € (la mise en route), mais monte moins vite : 1,08 € par gousset.
- **Croisement.** Les deux droites se coupent en $n \approx 35{,}7$ : c'est la résolution graphique de $L(n) = S(n)$.
- **Interprétation.** À droite du croisement, la droite du laser est en dessous : à 100 goussets, l'écart vaut $150 - 123 = 27$ €.

**Chiffrer une pièce, c'est enchaîner les outils : l'échelle donne les cotes, Pythagore la longueur de découpe, et deux droites le bon fournisseur.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un abonnement coûte 12 € par mois, plus 3 € par séance. Inès affirme : « Avec deux fois plus de séances, je paierai deux fois plus. » Vrai ou faux ? Justifiez avec 4 et 8 séances.
2. Sur une carte à l'échelle 1:25 000, deux villages sont à 6 cm l'un de l'autre. Quelle est la distance réelle, en kilomètres ?
3. Une veste coûte 63 € après une remise de 30 %. Quel était son prix avant la remise ?
4. Une droite passe par les points (2 ; 11) et (6 ; 23).
   - **Question a.** Calculez son coefficient directeur.
   - **Question b.** Calculez son ordonnée à l'origine.
5. Cette question vient du cours sur les statistiques. Le prix d'un même article dans cinq magasins est de 12, 15, 11, 14 et 13 €. Calculez le prix moyen.

**Solution**

1. **Faux : 4 séances coûtent 24 € et 8 séances coûtent 36 €.** Le double de 24 serait 48. Les 12 € fixes ne doublent pas. À revoir : [Une fonction, c'est une machine plus générale](#une-fonction-c-est-une-machine-plus-generale).
2. **1,5 km.** On multiplie 6 cm par 25 000 : cela fait 150 000 cm, soit 1 500 m. À revoir : le piège n°2 dans [Pièges classiques](#pieges-classiques).
3. **90 €.** Le coefficient de la remise est 0,7, et 63 divisé par 0,7 donne 90. À revoir : [Pourcentages et coefficients multiplicateurs](#pourcentages-et-coefficients-multiplicateurs).
4. **La fonction est $\boldsymbol{f(x) = 3x + 5}$.** À revoir : [La fonction affine](#la-fonction-affine).
   - **Réponse a.** On monte de 12 quand on avance de 4 : le coefficient directeur est 3.
   - **Réponse b.** 11 moins 3 fois 2 donne 5.
5. **13 €.** La somme vaut 65, et 65 divisé par 5 donne 13. À revoir : [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md).

## L'essentiel

- Proportionnalité : on multiplie toujours par le même nombre, et la droite passe par l'origine :
  - $\boldsymbol{y = k\,x}$
- Fonction affine : on ajoute une part fixe, et la droite coupe l'axe vertical en $b$ :
  - $\boldsymbol{f(x) = a\,x + b}$
  - $\boldsymbol{a = \dfrac{f(x_2) - f(x_1)}{x_2 - x_1}}$
- Pourcentages : on multiplie par le coefficient, et on divise pour revenir en arrière :
  - $\boldsymbol{c = 1 + \dfrac{t}{100}}$
- À quoi cela sert : lire un plan, calculer un prix, choisir entre deux tarifs.
- Image mentale : un taxi. Le compteur part de $b$, puis monte de $a$ à chaque kilomètre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer du réel au plan, et retour | $y = kx$ et $x = \frac{y}{k}$ | Exercice 1 |
| Écrire un coût de série | $C(n) = an + b$ | Exemple travaillé |
| Retrouver une quantité pour un coût | résoudre $an + b = c$ | Exemple travaillé |
| Calculer le coût moyen d'une pièce | $\frac{C(n)}{n}$ | Exemple travaillé, exercices 4 et 6 |
| Composer des pourcentages | multiplier les coefficients $1 + \frac{t}{100}$ | Exercice 2 |
| Reconnaître la proportionnalité | quotients $\frac{y}{x}$ tous égaux | Exercice 3 |
| Retrouver une fonction affine | $a = \frac{y_2 - y_1}{x_2 - x_1}$, puis $b = y_1 - a\,x_1$ | Exercice 4 |
| Revenir avant une remise | diviser par le coefficient $1 - \frac{t}{100}$ | Exercice 5 |
| Comparer deux tarifs | résoudre $C_A(n) = C_B(n)$, lire le graphique | Exercices 6 et 7 |

# Ressources et liens

## Sources du cours

- [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) : preuves « Pourquoi les points sont alignés avec l'origine » et « Le coefficient directeur à partir de deux points ».
- [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf) : coefficient multiplicateur, fonctions linéaires et affines en 3e.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Reconnaître une situation de proportionnalité](https://youtu.be/dz5hBWSaWPc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer une situation de proportionnalité](https://youtu.be/FhqOfIHSs-8)
- [YouTube — proportionnalité, 3ème, cours et exemples](https://www.youtube.com/results?search_query=proportionnalit%C3%A9+3%C3%A8me+cours)
- [YouTube — fonctions affines, 3ème](https://www.youtube.com/results?search_query=fonction+affine+3%C3%A8me+cours)
- [YouTube — pourcentages et coefficients multiplicateurs](https://www.youtube.com/results?search_query=coefficient+multiplicateur+pourcentages+%C3%A9volutions+successives)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
