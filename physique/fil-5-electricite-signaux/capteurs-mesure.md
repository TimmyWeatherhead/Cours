---
id: Timmy-PHY-ELE-CMES-001
titre: Capteurs, chaîne de mesure et incertitude
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, capteur, chaîne de mesure, étalonnage, sensibilité, résolution, convertisseur, incertitude-type]
metiers: [Automatisme, Maintenance]
ordre: 3
resume: Une machine ne lit que des nombres. Un capteur change donc une force, une position ou une température en tension, puis un convertisseur change cette tension en nombre. Ce cours apprend à retrouver la grandeur mesurée, à calculer le plus petit écart visible et à dire de combien on peut se tromper. On s'en sert pour choisir un capteur et pour accepter ou non une pièce.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [loi d'Ohm, puissance et énergie](tension-courant-ohm.md) (2nde) · outil mathématique : [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md), puis [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) · **Sert à** : [signaux sinusoïdaux](signaux-sinusoidaux.md) (Tle), puis les [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Mesure et incertitudes » ; capteurs associés à un circuit électrique, dans la suite du programme de seconde

**À la fin de ce cours, vous saurez :**

- trouver la sensibilité d'un capteur et lire une grandeur à partir d'une tension (exercices 1 et 4) ;
- calculer la résolution d'un convertisseur et choisir son nombre de bits (exercices 2 et 5) ;
- résumer une série de mesures par sa moyenne et son incertitude-type (exercices 3 et 7) ;
- choisir un capteur et décider si une pièce est conforme (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Vous montez sur un pèse-personne : il affiche un nombre. Entre vos pieds et ce nombre, un capteur a produit une tension, et un circuit l'a traduite. Une machine d'atelier mesure de la même façon.

**Place dans les programmes.**

- **En Seconde.** On mesure une grandeur avec un capteur électrique résistif et on trace une courbe d'étalonnage. On évalue aussi une incertitude-type à partir d'une série de mesures : c'est l'évaluation **de type A**.
- **En Première générale.** On évalue aussi une incertitude-type autrement que par une série, à partir des caractéristiques de l'instrument : c'est l'évaluation **de type B**. Ce cours traite surtout le type A.
- **En plus du programme.** Le convertisseur analogique-numérique, sa résolution et le mot « sensibilité » n'y figurent pas. Ce cours les présente pour les machines de l'atelier.

## Le capteur, un traducteur

<!-- zone-niveau chaine-mesure : 3ème → Première -->
::: niveau 3ème
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four.

En technologie, on décrit ce travail par la **chaîne d'information** de l'objet. Des **capteurs** (de température, de présence, de distance…) relèvent des grandeurs, puis un microcontrôleur ou un **automate**, l'ordinateur qui commande la machine, les traite.

L'automate ne sait lire que des nombres, écrits avec des **bits** (des 0 et des 1) : il faut traduire la grandeur physique en nombre. Ici, ce parcours s'appelle la **chaîne de mesure** ; il compte quatre étages :

- le **capteur** transforme la grandeur physique (force, position, température) en **tension électrique**, exprimée en volts (V), comme celle que l'on mesure avec un voltmètre. Exemple du cours : un capteur de force donne 0 V sans force et 4 V pour une force de 500 N ;
- le **conditionneur** met cette tension en forme : il la rend plus grande (il l'**amplifie**) et la débarrasse des petites variations parasites (il la **filtre**) ;
- le **convertisseur analogique-numérique** transforme la tension, qui peut prendre n'importe quelle valeur, en un nombre entier écrit en bits ;
- l'**automate** lit ce nombre et s'en sert pour décider, par exemple pour arrêter le serrage de la bride.

Le conditionneur et le convertisseur analogique-numérique ne sont pas au programme de 3e. Ce cours les présente parce que beaucoup de machines d'atelier en ont.
:::

::: niveau Seconde
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four.

En Seconde, on a utilisé un **capteur électrique** résistif : sa résistance change avec la grandeur (température, pression, éclairement…). On l'a relié à un **microcontrôleur**.

Dans une machine, l'automate joue le rôle du microcontrôleur : il ne sait lire que des nombres. Il faut donc traduire la grandeur physique ; c'est le rôle de la **chaîne de mesure** :

- le **capteur** transforme la grandeur physique (force, position, température) en tension électrique. Exemple du cours : un capteur de force donne 0 V à 0 N et 4 V à 500 N ;
- le **conditionneur** met cette tension en forme : il l'**amplifie** (la rend plus grande) et la **filtre** (retire les variations parasites) ;
- le **convertisseur analogique-numérique** transforme la tension en nombre entier : sur une carte à microcontrôleur, c'est lui qui change la tension reçue sur une entrée analogique en nombre ;
- l'**automate** lit ce nombre et s'en sert pour décider.

Le programme de Seconde ne nomme ni le conditionneur ni le convertisseur analogique-numérique. Ce cours les présente pour les machines de l'atelier.
:::

::: niveau Première
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four. L'**automate**, l'ordinateur qui commande la machine, ne sait lire que des nombres : il faut traduire la grandeur physique. C'est le rôle de la **chaîne de mesure** :

- le **capteur** transforme la grandeur physique (force, position, température) en tension électrique ;
- le **conditionneur** met cette tension en forme : il l'amplifie (la rend plus grande) et la filtre (retire les variations parasites) ;
- le **convertisseur analogique-numérique** transforme la tension en nombre ;
- l'**automate** lit ce nombre et s'en sert pour décider.
:::

<!-- zone-niveau incertitude : 3ème → Première -->
::: niveau 3ème
Chaque étage ajoute sa part d'erreur : la tension du capteur n'est pas exactement proportionnelle à la force. De petites variations parasites (le **bruit**) s'y ajoutent, et le convertisseur arrondit. De plus, si l'on recommence la même mesure, on ne trouve pas toujours le même nombre.

Exemple du cours : on serre cinq fois la même bride, avec le même réglage, et on lit 339, 341, 340, 340 et 340 N. La moyenne vaut $(339 + 341 + 340 + 340 + 340) \div 5 = 1\,700 \div 5 = 340$ N, et l'écart entre la plus grande et la plus petite valeur, $341 - 339 = 2$ N, montre que les mesures se dispersent.

Une mesure n'est donc jamais un nombre seul : elle s'accompagne d'une **incertitude**, qui chiffre le doute sur le résultat. On apprend à la calculer en physique-chimie à partir de la Seconde.
:::

::: niveau Seconde
Chaque étage ajoute sa part d'erreur : la tension du capteur ne suit pas exactement une droite. Le conditionneur ajoute de petites variations parasites (du **bruit**), et le convertisseur arrondit.

Une mesure répétée varie. On résume une série de mesures indépendantes par sa **moyenne** et son **écart type** expérimental, noté $s$. Exemple du cours : on serre cinq fois la même bride, avec le même réglage, et on lit 339, 341, 340, 340 et 340 N. La moyenne vaut 340 N, et $s \approx 0{,}71$ N.

Une mesure n'est jamais un nombre seul : elle s'accompagne d'une **incertitude-type**, qui chiffre le doute sur le résultat. Pour la moyenne de $N$ mesures, $u = s / \sqrt{N}$. Ici, $u \approx 0{,}71 \div 2{,}24 \approx 0{,}32$ N.
:::

::: niveau Première
Chaque étage ajoute sa part d'erreur : la tension du capteur ne suit pas exactement une droite, le conditionneur ajoute du **bruit** (des variations parasites), le convertisseur arrondit. Une mesure n'est jamais un nombre seul : elle s'accompagne d'une **incertitude**, qui chiffre le doute sur le résultat.

On distingue deux qualités d'un instrument :

- la **fidélité** : quand on répète la mesure, les valeurs trouvées sont proches les unes des autres ;
- la **justesse** : la moyenne de ces valeurs est proche de la vraie valeur. Un capteur mal étalonné peut être fidèle sans être juste.
:::

![Chaîne de mesure : grandeur, capteur, conditionneur, convertisseur, automate ; chaque étage ajoute une erreur](img/cap-chaine.svg)

Le même parcours s'écrit en schéma-bloc.

```mermaid
flowchart TB
    G["Grandeur physique<br/>force, position, température"] --> C["Capteur<br/>tension"]
    C --> K["Conditionneur<br/>amplification, filtrage"]
    K --> A["Convertisseur<br/>analogique-numérique"]
    A --> L["Automate<br/>valeur mesurée"]
```

> **À retenir** : la chaîne de mesure traduit une grandeur physique en nombre. Chaque étage peut ajouter une erreur : une mesure se donne toujours avec son incertitude.

::: facile
Un **capteur** change une grandeur en tension électrique.
Par exemple, une force devient une tension.
Le convertisseur change cette tension en nombre.
L'automate lit ce nombre.
Chaque étape ajoute une petite erreur.
:::

## L'étalonnage : une droite

<!-- zone-niveau etalonnage : 3ème → Première -->
::: niveau 3ème
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur. On lui applique des forces connues et on mesure chaque fois la tension de sortie. On place les points sur un graphique, la force en abscisse et la tension en ordonnée.

Pour beaucoup de capteurs, les points s'alignent presque sur une droite. Quand elle passe par l'origine, la tension est **proportionnelle** à la force, comme une fonction linéaire ; sinon, la droite représente une fonction affine.

Exemple du cours : le capteur donne 0 V à 0 N et 4 V à 500 N. Le coefficient de proportionnalité vaut $4 \div 500 = 0{,}008$ V par newton, soit 8 mV (millivolts) par newton : une force de 250 N donne $250 \times 0{,}008 = 2$ V.

Ce nombre est la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Une fois la droite connue, on lit la force à partir de la tension mesurée : 2,72 V correspondent à $2{,}72 \div 0{,}008 = 340$ N.

La courbe d'étalonnage est étudiée en physique-chimie à partir de la Seconde.
:::

::: niveau Seconde
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur. En Seconde, on a produit et utilisé une **courbe d'étalonnage** reliant la résistance d'un capteur résistif à la grandeur mesurée.

Ici, on applique au capteur des forces connues et on relève la tension de sortie. Pour beaucoup de capteurs, la courbe d'étalonnage est presque une droite, qui représente une fonction affine.

Le coefficient directeur de cette droite s'appelle la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Exemple du cours : 0 V à 0 N et 4 V à 500 N donnent une sensibilité de $(4 - 0) \div (500 - 0) = 0{,}008$ V/N, soit 8 mV par newton.

Une fois la droite connue, on lit la force à partir de la tension mesurée : 2,72 V correspondent à $2{,}72 \div 0{,}008 = 340$ N.
:::

::: niveau Première
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur : on lui applique des forces connues et on relève la tension de sortie. Pour beaucoup de capteurs, les points s'alignent presque sur une droite. On dit que le capteur est **linéaire**.

La pente de cette droite est la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Une fois la droite connue, on lit la force à partir de la tension mesurée. Cette droite n'est valable que dans la plage étalonnée, ici de 0 à 500 N.
:::

![Droite d'étalonnage d'un capteur de force : 0 V à 0 N, 4 V à 500 N ; la pente, 1,6 V pour 200 N, vaut 0,008 V/N](img/cap-etalonnage.svg)

::: facile
On pose des forces connues sur le capteur.
On note chaque fois la tension.
Les points forment une droite.
La pente de la droite est la **sensibilité**.
Ensuite, on lit la force sur la droite.
:::

## La conversion numérique : un escalier

<!-- zone-niveau conversion-numerique : 3ème → Première -->
::: niveau 3ème
Le convertisseur ne connaît qu'un nombre limité de valeurs. En technologie, on a vu que le **bit** est le plus petit élément d'information : il vaut 0 ou 1. Avec 1 bit, on écrit 2 valeurs ; avec 2 bits, $2 \times 2 = 4$ valeurs ; avec 3 bits, $2 \times 2 \times 2 = 2^3 = 8$ valeurs.

Un convertisseur sur $n$ bits distingue donc $2^n$ valeurs : la tension réelle, qui varie sans à-coups, devient un **escalier**.

Sur la figure, avec 3 bits, les tensions de 0 à 8 V sont rangées en 8 marches de $8 \div 8 = 1$ V. Deux tensions qui tombent sur la même marche donnent le même nombre.

La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir. Avec 12 bits, $2^{12} = 4\,096$ valeurs, une tension de 0 à 5 V est découpée en marches de $5 \div 4\,096 \approx 0{,}00122$ V, soit ≈ 1,22 mV.
:::

::: niveau Seconde
Le convertisseur ne connaît qu'un nombre limité de valeurs. Sur $n$ bits, il en distingue $2^n$ : la tension réelle, qui peut prendre toutes les valeurs, devient un **escalier**. Sur la figure, 3 bits donnent $2^3 = 8$ niveaux pour une tension de 0 à 8 V, soit des marches de 1 V.

La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir.

Exemple du cours : un capteur de position mesure de 0 à 100 mm. Sur 10 bits, $2^{10} = 1\,024$ valeurs et une marche de $100 \div 1\,024 \approx 0{,}098$ mm ; sur 12 bits, $2^{12} = 4\,096$ valeurs et une marche de ≈ 0,024 mm. Les cartes à microcontrôleur utilisées en Seconde contiennent un tel convertisseur.
:::

::: niveau Première
Le convertisseur ne connaît qu'un nombre limité de valeurs. Sur $n$ bits, il en distingue $2^n$ : la tension réelle, continue, devient un **escalier**. La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir.

Attention au vocabulaire. Une ressource Éduscol appelle « pas » la hauteur d'une marche, et « résolution » le nombre de bits. Ce cours garde le sens employé en métrologie, la science de la mesure : la résolution est le plus petit écart visible.
:::

![Conversion sur 3 bits : 8 niveaux pour 0 à 8 V ; la tension réelle devient un escalier de marches de 1 V](img/cap-can.svg)

::: facile
Le convertisseur range la tension dans des cases.
Il a un nombre limité de cases.
La taille d'une case est la **résolution**.
Avec plus de cases, la mesure est plus fine.
:::

# Les formules

## Sensibilité et étalonnage

Pour un capteur linéaire, la tension de sortie $U$ et la grandeur mesurée $x$ sont reliées par la droite d'étalonnage :

$$U = a \times x + b$$

La sensibilité $a$ est la pente de cette droite, la variation de tension divisée par la variation de la grandeur :

$$a = \frac{\Delta U}{\Delta x}$$

- $U$ est la tension de sortie, en volts (V) ;
- $x$ est la grandeur mesurée, par exemple une force en newtons ;
- $a$ est la sensibilité, en volts par unité mesurée ;
- $b$ est le **décalage** : la tension de sortie quand la grandeur est nulle, en volts.

Par exemple, un capteur de position qui passe de 1 V à 3 V quand la pièce avance de 10 mm a une sensibilité de $2 / 10 = 0{,}2$ V/mm.

**Ce que cela représente.**

- **Données.** Un capteur de force donne 0 V à 0 N et 4 V à 500 N.
- **Méthode.** On divise la variation de tension par la variation de force : $a = \Delta U / \Delta F$.
- **Résultat.** La sensibilité vaut $a = (4 - 0) \div (500 - 0) = 0{,}008$ V/N, soit 8 mV par newton, et $b = 0$ V.
- **Interprétation.** Pour lire une force, on inverse la droite : $x = (U - b) / a$.

::: demonstration Trouver la droite avec deux points, puis l'inverser

**Données.** Un capteur linéaire : $U = a \times x + b$. L'étalonnage donne deux points, $U_1$ pour $x_1$ et $U_2$ pour $x_2$, avec $x_1$ et $x_2$ différents.

**On cherche.** La sensibilité $a$, le décalage $b$, puis la grandeur $x$ qui correspond à une tension lue $U$.

**Raisonnement.** Démonstration directe : on écrit la droite pour chaque point, on retranche pour faire disparaître $b$, puis on isole.

:::: calcul Les coefficients de la droite, puis la lecture
- [3] On écrit la droite pour les deux points :

  $$U_1 = a \times x_1 + b \qquad U_2 = a \times x_2 + b$$

- [4] On retranche la première égalité de la seconde ; les deux $b$ se compensent :

  $$U_2 - U_1 = a \times (x_2 - x_1)$$

- [2] On divise par $x_2 - x_1$, qui n'est pas nul :

  $$a = \frac{U_2 - U_1}{x_2 - x_1} = \frac{\Delta U}{\Delta x}$$

- [3] Le premier point donne ensuite le décalage :

  $$b = U_1 - a \times x_1$$

- [4] Pour lire $x$, on retranche $b$ des deux membres de $U = a \times x + b$ :

  $$U - b = a \times x$$

- [1] On divise par $a$, qui n'est pas nul pour un capteur utile :

  $$x = \frac{U - b}{a}$$

::::

**Conclusion.** Deux points suffisent pour une droite. La sensibilité $a$ est en V par unité mesurée, le décalage $b$ en V, et $x$ dans l'unité de l'étalonnage. En pratique, on prend plus de deux points, pour vérifier qu'ils sont bien alignés.

**Source.** [Bureau international des poids et mesures, *Vocabulaire international de métrologie*, document JCGM 200:2012 du comité commun pour les guides en métrologie (JCGM), articles « étalonnage » et « sensibilité »](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1), pour les deux définitions.

:::

## Résolution d'un convertisseur

Un convertisseur de $n$ bits distingue $2^n$ valeurs. Il partage son étendue de mesure en $2^n$ marches égales, de hauteur $q$ :

$$q = \frac{\text{étendue}}{2^n}$$

- $q$ est la résolution, dans la même unité que l'étendue (V, mm, N…) ;
- l'**étendue** est l'écart entre la plus grande et la plus petite valeur mesurables ;
- $n$ est le nombre de bits du convertisseur.

Par exemple, sur 3 bits et une étendue de 8 V, $q = 8 / 2^3 = 1$ V.

**Ce que cela représente.**

- **Données.** Un capteur de position mesure de 0 à 100 mm, et toute l'étendue du convertisseur est utilisée.
- **Méthode.** On divise l'étendue par le nombre de valeurs du convertisseur : $q = 100 / 2^n$.
- **Résultat.** $q = 100 \div 2^8 \approx 0{,}39$ mm sur 8 bits, $100 \div 2^{10} \approx 0{,}098$ mm sur 10 bits, $100 \div 2^{12} \approx 0{,}024$ mm sur 12 bits.
- **Interprétation.** Chaque bit de plus double le nombre de valeurs et divise la résolution par 2.

![Résolution sur une étendue de 100 mm : ≈ 0,39 mm sur 8 bits, ≈ 0,098 mm sur 10 bits, ≈ 0,024 mm sur 12 bits, ≈ 0,0015 mm sur 16 bits](img/cap-bits.svg)

::: demonstration Compter les marches

**Données.** Un convertisseur code chaque tension par $n$ bits. Chaque bit vaut 0 ou 1. L'étendue est partagée en marches égales, une par nombre possible.

**On cherche.** La hauteur $q$ d'une marche, puis l'effet d'un bit de plus.

**Raisonnement.** Démonstration directe : on compte les nombres possibles, on partage l'étendue, puis on recommence avec un bit de plus.

**Étape 1, compter.** Il y a 2 choix pour le premier bit, 2 pour le deuxième, et ainsi de suite jusqu'au dernier. Le nombre de codes est un produit de $n$ facteurs :

$$\underbrace{2 \times 2 \times \dots \times 2}_{n \text{ facteurs}} = 2^n$$

**Étape 2, partager.** Les $2^n$ marches, toutes de hauteur $q$, remplissent l'étendue :

$$2^n \times q = \text{étendue}$$

On divise les deux membres par $2^n$ :

$$q = \frac{\text{étendue}}{2^n}$$

**Étape 3, ajouter un bit.** Comme $2^{n + 1} = 2 \times 2^n$, la nouvelle hauteur vaut :

$$\frac{\text{étendue}}{2^{n + 1}} = \frac{1}{2} \times \frac{\text{étendue}}{2^n} = \frac{q}{2}$$

**Conclusion.** La résolution, dans l'unité de l'étendue, vaut l'étendue divisée par $2^n$ ; un bit de plus la divise par 2. Certains documents divisent par $2^n - 1$, le nombre d'écarts entre la première et la dernière valeur. Dès 8 bits, la différence est inférieure à 0,4 %.

**Source.** [*Cours de PIC, conversion analogique numérique*, université de Toulon, partie « La résolution et quantum »](http://bravo.univ-tln.fr/pic/Cours%20de%20PIC%20convertisseur%20AN.pdf), où $q$ s'appelle le quantum.

:::

## Incertitude d'une mesure répétée

On répète $N$ fois la même mesure, dans les mêmes conditions, et on trouve $x_1$, $x_2$, …, $x_N$. On résume la série par deux nombres. Le premier est la moyenne :

$$\bar{x} = \frac{x_1 + x_2 + \dots + x_N}{N}$$

Le second est l'**écart type expérimental**, qui mesure la dispersion autour de la moyenne :

$$s = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_N - \bar{x})^2}{N - 1}}$$

L'incertitude-type sur la moyenne vaut alors :

$$u(\bar{x}) = \frac{s}{\sqrt{N}}$$

- $\bar{x}$ se lit « x barre » ; $s$ et $u$ ont la même unité que les mesures ;
- $N$, en italique, est le nombre de mesures, à ne pas confondre avec le newton, N ;
- $u$, minuscule, est une incertitude, à ne pas confondre avec la tension $U$.

Sur une calculatrice, $s$ est souvent noté $s_x$. La touche $\sigma_x$ divise par $N$ au lieu de $N - 1$ : ce n'est pas elle qu'il faut ici.

**Ce que cela représente.**

- **Données.** On serre cinq fois la même bride, avec le même réglage : 339, 341, 340, 340 et 340 N.
- **Méthode.** Les écarts à la moyenne valent −1, 1, 0, 0 et 0 N. On calcule l'écart type expérimental :

  $$s = \sqrt{\frac{(-1)^2 + 1^2 + 0^2 + 0^2 + 0^2}{5 - 1}} = \sqrt{0{,}5}$$

- **Résultat.** $\bar{x} = 1\,700 \div 5 = 340$ N, $s \approx 0{,}71$ N et $u = s / \sqrt{5} \approx 0{,}32$ N.
- **Interprétation.** Un serrage isolé s'écarte de la moyenne d'environ 0,71 N. La force moyenne, elle, est connue à environ 0,32 N près : $u$ diminue comme $1 / \sqrt{N}$.

L'écart type $s$ décrit une mesure isolée, $u$ décrit la moyenne. Répéter une mesure réduit l'effet du hasard, mais ne corrige pas un capteur mal étalonné, qui se trompe chaque fois dans le même sens.

::: demonstration Pourquoi diviser par la racine du nombre de mesures

**Données.** $N$ mesures indépendantes de la même grandeur, faites dans les mêmes conditions. Chacune a le même écart type $\sigma$ (la lettre grecque sigma), donc la même variance $\sigma^2$. La **variance** est le carré de l'écart type.

**On cherche.** L'écart type de leur moyenne $\bar{x}$.

**Raisonnement.** Démonstration directe : on calcule la variance de la somme des mesures, puis celle de la moyenne, et on prend la racine carrée.

**Outil (Terminale).** La variance d'une somme de grandeurs indépendantes est la somme de leurs variances. On l'admet ici.

**Étape 1, la somme.** Les $N$ variances sont égales, donc la variance de $x_1 + x_2 + \dots + x_N$ vaut $N \times \sigma^2$.

**Étape 2, la moyenne.** On divise la somme par $N$. Quand on multiplie une grandeur par un nombre, sa variance est multipliée par le carré de ce nombre, ici $1 / N^2$ :

$$V(\bar{x}) = \frac{1}{N^2} \times N \times \sigma^2 = \frac{\sigma^2}{N}$$

**Étape 3, la racine carrée.** L'écart type est la racine carrée de la variance :

$$\sqrt{V(\bar{x})} = \frac{\sigma}{\sqrt{N}}$$

**Conclusion.** On ne connaît pas $\sigma$ ; on le remplace par son estimation $s$. L'incertitude-type sur la moyenne vaut donc $u = s / \sqrt{N}$, dans l'unité des mesures.

**Source.** [Bureau international des poids et mesures, *Guide pour l'expression de l'incertitude de mesure*, JCGM 100:2008, paragraphe 4.2.3](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812). Voir aussi [ministère de l'Éducation nationale, *Mesure et incertitudes au lycée*, Éduscol, 2021, élément 17](https://eduscol.education.gouv.fr/sites/default/files/document/ra21lyceegt21tphychimesure-incertitudes-lyceepdf-70446.pdf).

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | sensibilité, en V par unité mesurée | 0,008 V/N pour un capteur de force |
| $b$ | décalage de la droite à l'origine, en V | 0 V pour un capteur bien réglé |
| $n$ | nombre de bits du convertisseur | 12 bits, soit 4 096 valeurs |
| $q$ | résolution, hauteur d'une marche | ≈ 1,22 mV pour 5 V sur 12 bits |
| étendue | plus grande valeur mesurable moins la plus petite | 100 mm pour un capteur de 0 à 100 mm |
| $N$ | nombre de mesures de la série | 8 palpations |
| $\bar{x}$ | moyenne d'une série de mesures | 25,0105 mm pour une cote palpée |
| $s$ | écart type expérimental | ≈ 1,85 µm |
| $u$ | incertitude-type sur la moyenne | ≈ 0,65 µm pour 8 palpations |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Loi d'Ohm<br/>(2nde)"] --> N["Capteurs et<br/>mesure (1ère)"]
    S["Statistiques<br/>(maths)"] --> N
    N --> T["Signaux<br/>sinusoïdaux (Tle)"]
    N --> A["Asservissements<br/>(BUT)"]
    MC["Moindres carrés<br/>(maths)"] --> A
    click O href "tension-courant-ohm.md"
    click S href "../../mathematiques/fil-4-statistiques/statistiques-descriptives.md"
    click T href "signaux-sinusoidaux.md"
    click A href "asservissements.md"
    click MC href "../../mathematiques/fil-5-algorithmique/moindres-carres.md"
```

En Seconde, la [loi d'Ohm](tension-courant-ohm.md) décrivait des tensions et des courants. Ici, la tension devient porteuse d'**information** : elle traduit une force ou une position. La moyenne et l'écart type viennent du cours sur l'[écart type](../../mathematiques/fil-4-statistiques/ecart-type-dispersion.md). Au BUT, la droite d'étalonnage se calcule sur de nombreux points par la méthode des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md).

En Terminale, les [signaux sinusoïdaux](signaux-sinusoidaux.md) décrivent des grandeurs qui varient périodiquement. Au BUT, la boucle d'[asservissement](asservissements.md) corrige une machine à partir de la mesure : sans capteur fiable, pas de correction juste.

# Exemple travaillé

**Un capteur de force est placé sous une bride de serrage.** Son étalonnage donne 0 V à 0 N et 4 V à 500 N. Le convertisseur code l'étendue de 0 à 5 V sur 12 bits. On lit une tension de 2,72 V.

On serre ensuite cinq fois la bride avec le même réglage, et on lit 339, 341, 340, 340 et 340 N. Quelle force serre la bride, et avec quel doute ?

**Étape 1, calculer la sensibilité.**

$$a = \frac{\Delta U}{\Delta F} = \frac{4 - 0}{500 - 0} = 0{,}008 \text{ V/N}$$

La droite d'étalonnage s'écrit $U = 0{,}008 \times F$.

**Étape 2, lire la force.** On inverse la droite :

$$F = \frac{U}{a} = \frac{2{,}72}{0{,}008} = 340 \text{ N}$$

**Étape 3, calculer la résolution.** Sur 12 bits, $2^{12} = 4\,096$ valeurs :

$$q = \frac{\text{étendue}}{2^n} = \frac{5}{4\,096} \approx 0{,}00122 \text{ V}$$

Une marche mesure donc environ 1,22 mV.

En force, on divise par la sensibilité, 8 mV/N : une marche vaut $q / a \approx 1{,}22 \div 8 \approx 0{,}15$ N.

**Étape 4, évaluer la répétabilité.** La **répétabilité** dit si l'on retrouve presque la même valeur quand on recommence à l'identique. La moyenne vaut 340 N et l'écart type expérimental $s \approx 0{,}71$ N. L'incertitude-type sur la moyenne vaut :

$$u = \frac{s}{\sqrt{N}} = \frac{0{,}71}{\sqrt{5}} \approx 0{,}32 \text{ N}$$

**Étape 5, conclure.** La force moyenne de serrage vaut 340 N, avec une incertitude-type d'environ 0,3 N. La résolution, ≈ 0,15 N, est plus fine que la dispersion, ≈ 0,71 N. Un convertisseur plus fin n'apporterait donc presque rien : la dispersion vient du reste, surtout du serrage et du bruit.

![Lecture de la droite d'étalonnage : 2,72 V correspondent à 340 N ; une marche du convertisseur vaut ≈ 1,22 mV, soit ≈ 0,15 N](img/cap-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la droite d'étalonnage $U = 0{,}008 \times F$.
- **Les flèches orange.** On part de la tension lue, 2,72 V, on rejoint la droite, puis on descend sur l'axe des forces : 340 N.
- **Interprétation.** La droite d'étalonnage est la table de traduction du capteur : elle n'est valable que dans la plage où on l'a établie.

# Pièges classiques

> **Piège classique** : confondre résolution et précision.
>
> - **Copie fautive.** « Le capteur affiche 850,3 °C, donc je connais la température au dixième de degré. »
> - **Diagnostic.** Le dixième est la résolution. Le fabricant annonce une erreur possible de 2 °C.
> - **Correction.** On écrit $850 \pm 2$ °C.

> **Piège n°2** : lire au-delà de la plage étalonnée.
>
> - **Copie fautive.** « Le capteur de 0 à 500 N donne 4,8 V, donc $F = 4{,}8 / 0{,}008 = 600$ N. »
> - **Diagnostic.** Personne n'a vérifié la droite au-delà de 500 N. Le capteur peut saturer, ou même être abîmé.
> - **Correction.** On conclut seulement que la force dépasse 500 N, et on prend un capteur de plus grande étendue.

> **Piège n°3** : croire qu'un convertisseur fin rattrape un capteur médiocre.
>
> - **Copie fautive.** « Mon convertisseur de 16 bits voit 0,0015 mm sur 100 mm, donc je mesure à 0,0015 mm près. »
> - **Diagnostic.** Le capteur, lui, peut se tromper de 0,1 mm.
> - **Correction.** Le doute reste d'au moins 0,1 mm environ : le plus mauvais étage fixe la qualité de la chaîne.

> **Piège n°4** : oublier le décalage $b$.
>
> - **Copie fautive.** « $U = 0{,}4 \times p + 1$ et $U = 3{,}2$ V, donc $p = 3{,}2 / 0{,}4 = 8$ bar. »
> - **Diagnostic.** À 0 bar, ce capteur donne déjà 1 V. La tension n'est pas proportionnelle à la pression.
> - **Correction.** On retranche d'abord le décalage : $p = (3{,}2 - 1) / 0{,}4 = 5{,}5$ bar.

> **Piège n°5** : diviser l'écart type par $N$ au lieu de $\sqrt{N}$.
>
> - **Copie fautive.** « 8 mesures et $s = 1{,}85$ µm, donc $u = 1{,}85 / 8 \approx 0{,}23$ µm. »
> - **Diagnostic.** Huit mesures ne rendent pas la moyenne 8 fois plus sûre.
> - **Correction.** $u = 1{,}85 / \sqrt{8} \approx 0{,}65$ µm.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un capteur de température

**Difficulté : 1/5**

**Énoncé.** Un capteur de température de bain d'huile délivre 0 V à 0 °C et 1 V à 100 °C ; sa droite d'étalonnage passe par l'origine.

1. Calculer la sensibilité du capteur, en V/°C.
2. Le capteur délivre 0,72 V. Quelle est la température du bain ?
3. Quelle tension délivre-t-il à 45 °C ?

**Solution**

1. **Sensibilité.** $a = 1 / 100 = 0{,}01$ V/°C, soit 10 mV par degré.
2. **Lecture.** $T = 0{,}72 / 0{,}01 = 72$ °C.
3. **Tension.** $U = 0{,}01 \times 45 = 0{,}45$ V.

::: demonstration

**Données.** Points d'étalonnage (0 °C ; 0 V) et (100 °C ; 1 V) ; tension lue 0,72 V.

**On cherche.** La sensibilité $a$, la température lue et la tension à 45 °C.

**Raisonnement.** Démonstration directe : la droite d'étalonnage passe par l'origine, donc $U = a \times T$ ; la pente se calcule avec deux points, puis on lit la droite dans un sens ou dans l'autre.

**Étape 1, formules.** La sensibilité est la pente, et on inverse la droite pour lire la température :

$$a = \frac{\Delta U}{\Delta T} \qquad T = \frac{U}{a}$$

**Étape 2, sensibilité.** Avec les deux points d'étalonnage :

$$a = \frac{1 - 0}{100 - 0} = 0{,}01 \text{ V/°C}$$

**Étape 3, température lue.** On remplace $U$ par la tension lue :

$$T = \frac{0{,}72}{0{,}01} = 72 \text{ °C}$$

**Étape 4, tension à 45 °C.** On lit la droite dans l'autre sens : $U = 0{,}01 \times 45 = 0{,}45$ V.

**Conclusion.** Le capteur donne 10 mV par degré : 0,72 V correspondent à 72 °C, et 45 °C donnent 0,45 V.

:::

```python run
U_AT_100_C = 1.0
READ_VOLTAGE_V = 0.72
CHECK_TEMPERATURE_C = 45


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = U_AT_100_C / 100
print(f"sensibilité : {fr(sensitivity)} V/°C")
print(f"température lue : {fr(READ_VOLTAGE_V / sensitivity, 0)} °C")
print(f"tension à {CHECK_TEMPERATURE_C} °C : {fr(sensitivity * CHECK_TEMPERATURE_C)} V")
```

![Exercice 1 : droite d'étalonnage U = 0,01 × T d'un capteur de température, de 0 à 100 °C ; 0,72 V correspondent à 72 °C ; 45 °C donnent 0,45 V](img/cap-huile.svg)

**Sur le graphe.**

- **La droite bleue.** Elle relie (0 °C ; 0 V) à (100 °C ; 1 V) : la pente vaut 0,01 V/°C.
- **Le point orange.** On part de 0,72 V sur l'axe vertical et on lit 72 °C.
- **Interprétation.** Le point vert fait le chemin inverse : de 45 °C à 0,45 V.

## Exercice 2 — La résolution d'un capteur de position

**Difficulté : 2/5**

Un capteur de position mesure de 0 à 100 mm. Le convertisseur de l'automate fonctionne sur 10 bits ; on envisage une carte sur 12 bits.

1. Calculer la résolution sur 10 bits, puis sur 12 bits.
2. Par combien la résolution est-elle divisée ?
3. La pièce est réellement à 50,03 mm. Quelle valeur l'automate lit-il dans chaque cas, s'il garde la marche inférieure ?

**Solution**

1. Sur 10 bits, $2^{10} = 1\,024$ valeurs : $100 \div 1\,024 \approx 0{,}098$ mm. Sur 12 bits, $2^{12} = 4\,096$ valeurs : $100 \div 4\,096 \approx 0{,}024$ mm.

2. Deux bits de plus multiplient le nombre de valeurs par $2^2 = 4$ : la résolution est divisée par 4.

3. Sur 10 bits, les marches tombent à ≈ 49,902 mm puis à 50,000 mm : l'automate lit **50,00 mm**. Sur 12 bits, une marche vaut exactement $100 \div 4\,096$ mm, donc 1 mm compte $4\,096 \div 100 = 40{,}96$ marches : $50{,}03 \times 40{,}96 \approx 2\,049{,}2$, on garde 2 049 marches, soit $2\,049 \div 40{,}96 \approx 50{,}02$ mm.

::: demonstration

**Données.** Étendue : 100 mm ; convertisseurs de 10 et 12 bits ; position réelle : 50,03 mm.

**On cherche.** Les deux résolutions, leur rapport et la valeur lue dans chaque cas.

**Raisonnement.** Démonstration directe : des données aux valeurs lues, par la définition de la résolution.

**Résolutions.**

:::: calcul Résolution sur 10 et 12 bits
- [3] On écrit la résolution :

  $$q = \frac{\text{étendue}}{2^n}$$

- [4] Sur 10 bits : $2^{10} = 1\,024$, donc $q_{10} = 100 \div 1\,024 \approx 0{,}0977$ mm.
- [4] Sur 12 bits : $2^{12} = 4\,096$, donc $q_{12} = 100 \div 4\,096 \approx 0{,}0244$ mm.
- [2] Le rapport des deux résolutions vaut :

  $$\frac{q_{10}}{q_{12}} = \frac{2^{12}}{2^{10}} = 2^2 = 4$$

- [1] Deux bits de plus rendent la mesure 4 fois plus fine.

::::

**Valeurs lues.** L'automate garde la marche inférieure. Pour une position $x$, il compte $k$ marches entières : $k$ est la **partie entière** de $x / q$, le nombre sans ses décimales. Il lit ensuite $k \times q$. On garde la valeur exacte de $q$ : une valeur arrondie fausserait le nombre de marches.

- **Sur 10 bits.** Diviser par $q_{10}$ revient à multiplier par $1\,024 \div 100 = 10{,}24$. On trouve $50{,}03 \times 10{,}24 \approx 512{,}3$ : on garde 512 marches, et $512 \div 10{,}24 = 50{,}00$ mm.
- **Sur 12 bits.** On multiplie par $4\,096 \div 100 = 40{,}96$. On trouve $50{,}03 \times 40{,}96 \approx 2\,049{,}2$ : on garde 2 049 marches, et $2\,049 \div 40{,}96 \approx 50{,}02$ mm.

**Conclusion.** La résolution passe de ≈ 0,098 mm à ≈ 0,024 mm : elle est divisée par 4. La même position est lue 50,00 mm sur 10 bits et ≈ 50,02 mm sur 12 bits.

:::

```python run
import math

MEASURING_RANGE = 100  # mm
TRUE_POSITION = 50.03  # mm
BIT_COUNTS = (10, 12)

for bit_count in BIT_COUNTS:
    level_count = 2 ** bit_count
    resolution = MEASURING_RANGE / level_count
    step_count = math.floor(TRUE_POSITION / resolution)
    read_value = step_count * resolution
    line = (f"{bit_count} bits : résolution {resolution:.4f} mm, "
            f"valeur lue {read_value:.2f} mm")
    print(line.replace(".", ","))
```

![Escaliers de conversion autour de 50 mm : marches de ≈ 0,098 mm sur 10 bits, de ≈ 0,024 mm sur 12 bits ; 50,03 mm est lu 50,00 mm sur 10 bits et ≈ 50,02 mm sur 12 bits](img/cap-graphe-ex1.svg)

**Sur le graphe.**

- **L'escalier orange.** Sur 10 bits, les marches sont hautes : toute position entre 50,00 et ≈ 50,097 mm est lue 50,00 mm.
- **L'escalier bleu.** Sur 12 bits, les marches sont 4 fois plus petites et suivent mieux la position réelle.
- **Interprétation.** La résolution fixe le plus petit déplacement que l'automate peut voir. Comme il garde la marche inférieure, la valeur lue est toujours un peu trop petite, d'une marche au plus.

## Exercice 3 — Huit palpations d'une même cote

**Difficulté : 3/5**

Un **palpeur**, une pointe qui vient toucher la pièce, mesure huit fois la même cote sur une machine à commande numérique. On le suppose bien étalonné. Il trouve, en mm : 25,012 ; 25,008 ; 25,010 ; 25,014 ; 25,009 ; 25,011 ; 25,010 ; 25,010.

1. Calculer la moyenne de la série.
2. L'écart type expérimental vaut $s \approx 1{,}85$ µm (calculatrice). Calculer l'incertitude-type sur la moyenne.
3. La cote doit être comprise entre 25,00 et 25,02 mm. Est-elle conforme ?

**Solution**

1. La somme vaut 200,084 mm, donc :

   $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

2. L'incertitude-type sur la moyenne vaut :

   $$u = \frac{1{,}85}{\sqrt{8}} \approx 0{,}65 \text{ µm}$$

3. La cote mesurée vaut $25{,}0105$ mm, avec une incertitude-type de ≈ 0,00065 mm. La limite la plus proche, 25,02 mm, est à 0,0095 mm, plus de 14 fois cette incertitude : la pièce est conforme, avec une large marge.

::: demonstration

**Données.** Huit mesures, en mm, d'un palpeur bien étalonné ; $s \approx 1{,}85$ µm ; tolérance : 25,00 à 25,02 mm.

**On cherche.** La moyenne, l'incertitude-type sur la moyenne et la conformité de la cote.

**Raisonnement.** Démonstration directe : des mesures à la conclusion, par la définition de la moyenne et la relation $u = s / \sqrt{N}$.

:::: calcul Moyenne et incertitude-type des palpations
- [3] La moyenne est la somme des mesures divisée par leur nombre $N$ :

  $$\bar{x} = \frac{x_1 + x_2 + \dots + x_N}{N}$$

- [3] L'incertitude-type sur cette moyenne vaut :

  $$u = \frac{s}{\sqrt{N}}$$

- [4] Somme des $N = 8$ mesures : $25{,}012 + 25{,}008 + 25{,}010 + 25{,}014 + 25{,}009 + 25{,}011 + 25{,}010 + 25{,}010 = 200{,}084$ mm.
- [2] On divise par 8 :

  $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

- [4] On calcule la racine carrée : $\sqrt{8} \approx 2{,}83$.
- [1] La moyenne vaut 25,0105 mm, et son incertitude-type :

  $$u = \frac{1{,}85}{2{,}83} \approx 0{,}65 \text{ µm}$$

::::

**Conformité.** $25{,}00 < 25{,}0105 < 25{,}02$, et l'incertitude, moins d'un micromètre, est très petite devant l'écart à la limite la plus proche, 9,5 µm.

**Conclusion.** La cote vaut 25,0105 mm avec une incertitude-type de ≈ 0,65 µm ; la pièce est conforme.

:::

```python run
import math
import statistics

MEASUREMENTS = [25.012, 25.008, 25.010, 25.014,
                25.009, 25.011, 25.010, 25.010]  # mm
TOLERANCE_LOW = 25.00  # mm
TOLERANCE_HIGH = 25.02  # mm
MICROMETRES_PER_MM = 1000

mean = statistics.mean(MEASUREMENTS)
std_dev = statistics.stdev(MEASUREMENTS)  # experimental standard deviation
uncertainty = std_dev / math.sqrt(len(MEASUREMENTS))  # of the mean
print(f"moyenne : {mean:.4f} mm".replace(".", ","))
line = (f"s = {std_dev * MICROMETRES_PER_MM:.2f} µm ; "
        f"u = {uncertainty * MICROMETRES_PER_MM:.2f} µm")
print(line.replace(".", ","))
is_conform = TOLERANCE_LOW <= mean <= TOLERANCE_HIGH
print("conforme" if is_conform else "non conforme")
```

![Huit palpations entre 25,008 et 25,014 mm : moyenne 25,0105 mm, bande moyenne ± s, s ≈ 1,85 µm, u ≈ 0,65 µm](img/cap-graphe-ex2.svg)

**Sur le graphe.**

- **Les points bleus.** Ce sont les huit mesures ; trois tombent sur 25,010 mm.
- **La ligne rouge.** C'est la moyenne, 25,0105 mm.
- **La bande verte.** Elle couvre la moyenne plus ou moins un écart type : six mesures sur huit y tombent.
- **Interprétation.** Une seule palpation aurait pu donner 25,014 mm ; la moyenne de huit mesures est environ 2,8 fois plus sûre, car $\sqrt{8} \approx 2{,}8$.

## Exercice 4 — Un capteur de pression à zéro décalé

**Difficulté : 3/5**

**Énoncé.** Un capteur de pression d'air délivre 1 V à 0 bar et 5 V à 10 bar ; sa réponse est affine. La pression est **relative** : 0 bar désigne la pression de l'atmosphère. Le fabricant a choisi de ne pas délivrer 0 V à 0 bar : une tension nulle signale ainsi un fil coupé.

1. Calculer la sensibilité $a$ et le décalage $b$ de la droite $U = a \times p + b$.
2. Le capteur délivre 3,2 V. Calculer la pression.
3. L'automate lit 0,6 V. Que peut-on en conclure ?
4. Quelle tension correspond à la pression de service de 6 bar ?

**Solution**

1. **Droite.** $a = (5 - 1) / (10 - 0) = 0{,}4$ V/bar ; $b = 1$ V.
2. **Pression.** $p = (3{,}2 - 1) / 0{,}4 = 5{,}5$ bar.
3. **Défaut.** 0,6 V est sous 1 V, la tension à 0 bar. Aucune pression du réseau ne donne cette tension : il y a un défaut de câblage ou de capteur.
4. **6 bar.** $U = 0{,}4 \times 6 + 1 = 3{,}4$ V.

::: demonstration

**Données.** Points (0 bar ; 1 V) et (10 bar ; 5 V) ; réponse affine ; lectures 3,2 V et 0,6 V.

**On cherche.** La droite d'étalonnage, la pression lue et le sens d'une tension trop basse.

**Raisonnement.** Démonstration directe : deux points déterminent une droite ; on calcule la pente, on lit l'ordonnée à l'origine, puis on inverse la relation.

**Étape 1, formules.** La sensibilité est la pente, et on isole $p$ dans $U = a \times p + b$ :

$$a = \frac{\Delta U}{\Delta p} \qquad p = \frac{U - b}{a}$$

**Étape 2, droite et lecture.** Les deux points donnent la pente :

$$a = \frac{5 - 1}{10 - 0} = 0{,}4 \text{ V/bar}$$

À 0 bar, $U = b = 1$ V. La droite s'écrit $U = 0{,}4 \times p + 1$. Pour 3,2 V :

$$p = \frac{3{,}2 - 1}{0{,}4} = \frac{2{,}2}{0{,}4} = 5{,}5 \text{ bar}$$

**Étape 3, tension anormale.** $p = (0{,}6 - 1) / 0{,}4 = -1$ bar : une pression relative de −1 bar serait un vide presque parfait, impossible dans un réseau d'air comprimé. La lecture signale un défaut.

**Étape 4, 6 bar.** $U = 0{,}4 \times 6 + 1 = 3{,}4$ V.

**Conclusion.** La droite $U = 0{,}4 \, p + 1$ donne 5,5 bar pour 3,2 V ; toute tension sous 1 V doit déclencher une alarme.

:::

```python run
U_AT_0_BAR = 1.0
U_AT_10_BAR = 5.0
READINGS_V = (3.2, 0.6)
SERVICE_BAR = 6


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


slope = (U_AT_10_BAR - U_AT_0_BAR) / 10
offset = U_AT_0_BAR
print(f"sensibilité : {fr(slope, 1)} V/bar ; décalage : {fr(offset, 0)} V")
for voltage in READINGS_V:
    pressure = (voltage - offset) / slope
    status = "mesure valide" if voltage >= offset else "défaut : sous 1 V"
    print(f"{fr(voltage, 1)} V → {fr(pressure, 1)} bar ({status})")
print(f"tension à {SERVICE_BAR} bar : {fr(slope * SERVICE_BAR + offset, 1)} V")
```

![Exercice 4 : droite d'étalonnage affine U = 0,4 × p + 1 d'un capteur de pression, de 0 à 10 bar ; 3,2 V correspondent à 5,5 bar ; 6 bar donnent 3,4 V ; sous 1 V, zone de défaut](img/cap-pression.svg)

**Sur le graphe.**

- **La droite bleue.** Elle ne part pas de l'origine : elle coupe l'axe des tensions à 1 V.
- **La bande rouge.** Sous 1 V, aucune pression du réseau ne correspond : c'est la zone de défaut.
- **Interprétation.** Le zéro décalé permet de distinguer « pression nulle » (1 V) et « fil coupé » (0 V).

## Exercice 5 — Combien de bits pour une résolution de 1 N ?

**Difficulté : 4/5**

**Énoncé.** Un capteur de force mesure de 0 à 2 000 N et délivre de 0 à 4 V, proportionnellement à la force. Sa tension est numérisée par un convertisseur dont l'étendue va de 0 à 5 V.

On veut distinguer deux forces qui diffèrent de 1 N : une marche doit donc valoir 1 N au plus. On néglige le bruit.

1. Calculer la sensibilité du capteur.
2. Exprimer la résolution en force $q_F$ en fonction du nombre de bits $n$.
3. Calculer $q_F$ pour 10 bits. Est-ce suffisant ?
4. Quel est le plus petit nombre de bits qui convient ? Calculer la résolution obtenue.

**Solution**

1. **Sensibilité.** $a = 4 / 2\,000 = 0{,}002$ V/N, soit 2 mV/N.
2. **Expression.** $q = 5 / 2^n$ en volts, donc $q_F = q / a = 2\,500 / 2^n$ en newtons.
3. **10 bits.** $q_F = 2\,500 / 1\,024 \approx 2{,}44$ N : plus que 1 N, insuffisant.
4. **Choix.** Il faut $2^n \geq 2\,500$ : $2^{11} = 2\,048$ ne suffit pas, $2^{12} = 4\,096$ convient ; $q_F \approx 0{,}61$ N.

::: demonstration

**Données.** Capteur : 0 à 2 000 N pour 0 à 4 V ; convertisseur : étendue 5 V sur $n$ bits ; résolution voulue : 1 N au plus.

**On cherche.** Le plus petit nombre de bits $n$ tel que $q_F \leq 1$ N.

**Raisonnement.** Démonstration directe : on calcule la marche du convertisseur en volts, on la traduit en newtons avec la sensibilité, puis on teste les puissances de 2.

**Étape 1, formules.** On note $E$ l'étendue du convertisseur, en volts. Une marche mesure $q$ volts, et on divise par la sensibilité $a$ pour la traduire en newtons :

$$q = \frac{E}{2^n} \qquad q_F = \frac{q}{a} = \frac{E}{a \times 2^n}$$

**Étape 2, valeurs.** La sensibilité est la pente :

$$a = \frac{4 - 0}{2\,000 - 0} = 0{,}002 \text{ V/N}$$

Avec $E = 5$ V, la résolution en force vaut :

$$q_F = \frac{5}{0{,}002 \times 2^n} = \frac{2\,500}{2^n} \text{ N}$$

**Étape 3, 10 bits.** $2^{10} = 1\,024$, donc $q_F = 2\,500 / 1\,024 \approx 2{,}44$ N.

**Étape 4, condition.** $q_F \leq 1$ équivaut à $2^n \geq 2\,500$. On essaie : $2^{11} = 2\,048 < 2\,500$ et $2^{12} = 4\,096 \geq 2\,500$. Avec 12 bits, $q_F = 2\,500 / 4\,096 \approx 0{,}61$ N.

**Conclusion.** Il faut un convertisseur de 12 bits au moins : une marche vaut alors environ 0,61 N, et deux forces écartées de 1 N donnent toujours deux nombres différents.

:::

```python run
FORCE_RANGE_N = 2000
SENSOR_MAX_V = 4
CONVERTER_RANGE_V = 5
WANTED_RESOLUTION_N = 1


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = SENSOR_MAX_V / FORCE_RANGE_N
print(f"sensibilité : {fr(sensitivity * 1000, 0)} mV/N")
for bits in range(8, 15):
    step_n = CONVERTER_RANGE_V / 2 ** bits / sensitivity
    mark = "← convient" if step_n <= WANTED_RESOLUTION_N else ""
    print(f"{bits} bits : {2 ** bits} marches, q_F = {fr(step_n)} N {mark}")
```

![Exercice 5 : résolution en force du capteur de 0 à 2000 N selon le nombre de bits du convertisseur ; 9,77 N à 8 bits, 2,44 N à 10 bits, 1,22 N à 11 bits, 0,61 N à 12 bits ; objectif 1 N](img/cap-bits-force.svg)

**Sur le graphe.**

- **Les barres.** Chaque bit de plus divise la résolution par 2.
- **La ligne rouge.** L'objectif de 1 N n'est atteint qu'à partir de 12 bits.
- **Interprétation.** Le capteur n'utilise que 4 V sur les 5 V du convertisseur : une partie des marches est perdue, ce qui coûte un peu de résolution.

## Exercice 6 — Choisir le capteur d'un four

**Difficulté : 4/5**

Un four de trempe doit être régulé à 850 °C, à ± 5 °C près. Le régulateur compare la mesure du capteur à la consigne et commande les résistances chauffantes. Deux capteurs sont proposés :

- capteur A : étendue 0 à 1 000 °C, résolution 1 °C, précision ± 8 °C ;
- capteur B : étendue 0 à 1 200 °C, résolution 0,1 °C, précision ± 2 °C.

La **précision** est ici l'erreur maximale annoncée par le fabricant : à ± 8 °C, la vraie température est au plus à 8 °C de la valeur affichée.

![Four de trempe : un capteur plonge dans l'enceinte, le régulateur compare la mesure à la consigne de 850 °C et commande les résistances chauffantes](img/cap-montage.svg)

1. Le capteur A affiche 850 °C. Entre quelles valeurs la température réelle peut-elle se trouver ? Le capteur A convient-il ?
2. Même question pour le capteur B. Entre quelles valeurs son affichage doit-il rester pour que le four soit sûrement dans la tolérance ?
3. Le capteur B affiche 850,3 °C. Comment faut-il écrire ce résultat ?

**Solution**

1. Avec A, la température réelle peut aller de $850 - 8 = 842$ °C à $850 + 8 = 858$ °C. Cet intervalle déborde de la tolérance, de 845 à 855 °C. Le four pourrait être hors tolérance alors que le capteur annonce 850 °C : A ne convient pas.

2. Avec B, quand il affiche 850 °C, la température réelle est entre 848 et 852 °C : l'intervalle tient dans la tolérance. B convient, à condition que l'affichage reste entre $845 + 2 = 847$ °C et $855 - 2 = 853$ °C.

3. La résolution de B, 0,1 °C, est bien plus fine que sa précision, ± 2 °C. Le dixième affiché n'a pas de sens : on écrit $850 \pm 2$ °C, pas 850,3 °C.

::: demonstration

**Données.** Tolérance : $850 \pm 5$ °C, soit de 845 à 855 °C ; précision de A : ± 8 °C ; précision de B : ± 2 °C.

**On cherche.** Pour chaque capteur, l'intervalle de la température réelle, s'il tient dans la tolérance, puis les affichages permis avec B et l'écriture de son résultat.

**Raisonnement.** Démonstration directe : on calcule l'intervalle de chaque capteur, puis on le compare à la tolérance.

**Capteur A.**

:::: calcul Intervalle du capteur A
- [3] Pour une valeur affichée $T$ et une précision $e$, la température réelle est dans l'intervalle :

  $$[T - e \, ; \, T + e]$$

- [4] Avec $T = 850$ °C et $e = 8$ °C : $850 - 8 = 842$ et $850 + 8 = 858$.
- [1] L'intervalle du capteur A vaut :

  $$[842 \, ; \, 858] \text{ °C}$$

::::

On compare : $842 < 845$ et $858 > 855$, l'intervalle sort de la tolérance des deux côtés.

**Capteur B.**

:::: calcul Intervalle du capteur B
- [4] Avec $e = 2$ °C : $850 - 2 = 848$ et $850 + 2 = 852$.
- [1] L'intervalle du capteur B vaut :

  $$[848 \, ; \, 852] \text{ °C}$$

::::

On compare : $845 < 848$ et $852 < 855$, l'intervalle tient dans la tolérance.

**Affichages permis avec B.** Il faut $T - 2 \geq 845$ et $T + 2 \leq 855$ : l'affichage $T$ doit rester entre 847 et 853 °C.

**Écriture du résultat.** L'incertitude de B, ± 2 °C, porte sur le chiffre des unités : on arrondit donc 850,3 °C à l'unité, 850 °C.

**Conclusion.** Le capteur A ne convient pas. Le capteur B garantit la tolérance de ± 5 °C tant que son affichage reste entre 847 et 853 °C ; son résultat s'écrit $850 \pm 2$ °C.

:::

```python run
SETPOINT = 850  # °C
TOLERANCE = 5  # °C
DISPLAYED_TEMPERATURE = 850  # °C
SENSOR_ACCURACIES = {"A": 8, "B": 2}  # °C

lowest_allowed = SETPOINT - TOLERANCE
highest_allowed = SETPOINT + TOLERANCE
for name, accuracy in SENSOR_ACCURACIES.items():
    low = DISPLAYED_TEMPERATURE - accuracy
    high = DISPLAYED_TEMPERATURE + accuracy
    fits = lowest_allowed <= low and high <= highest_allowed
    verdict = "convient" if fits else "ne convient pas"
    print(f"capteur {name} : de {low} à {high} °C -> {verdict}")
    if fits:
        print(f"résultat : {DISPLAYED_TEMPERATURE} ± {accuracy} °C")
        print(f"affichage permis : de {lowest_allowed + accuracy} "
              f"à {highest_allowed - accuracy} °C")
```

![Intervalles des deux capteurs autour de 850 °C : A de 842 à 858 °C dépasse la tolérance de 845 à 855 °C ; B de 848 à 852 °C tient dedans](img/cap-graphe-ex3.svg)

**Sur le schéma.**

- **La bande verte.** C'est la tolérance du four, de 845 à 855 °C.
- **Le segment rouge.** Le capteur A peut se tromper de 8 °C : son intervalle sort de la bande des deux côtés.
- **Le segment bleu.** Le capteur B reste dans la bande.
- **Interprétation.** Pour régler une machine, on regarde la précision du capteur avant le nombre de décimales affichées. La régulation ne peut pas être meilleure que sa mesure.

## Exercice 7 — Déclarer une cote conforme (exercice pivot : la mesure doit être meilleure que la tolérance)

**Difficulté : 5/5**

**Énoncé.** Une bague doit mesurer 12,00 mm à ± 0,02 mm près. Le service qualité s'est donné une règle. Une pièce est déclarée conforme si l'intervalle $[\bar{x} - 2u \,; \bar{x} + 2u]$ tient entièrement dans la tolérance. Ici, $u = s / \sqrt{N}$ est l'incertitude-type sur la moyenne de $N$ mesures.

On mesure la même bague 5 fois avec chacun des deux instruments, bien étalonnés.

- **Comparateur numérique A**, un instrument à tige qui touche la pièce : résolution 0,01 mm, lectures en mm : 12,02 ; 12,01 ; 12,02 ; 12,02 ; 12,01.
- **Capteur inductif B**, qui change une position en tension. Il donne 0 mV à 12,000 mm, avec une sensibilité de 400 mV/mm. Lectures en mV : 6,4 ; 5,6 ; 6,8 ; 6,4 ; 6,0.

![Exercice 7 : bague de 12,00 ± 0,02 mm contrôlée par un comparateur numérique A (résolution 0,01 mm) et par un capteur inductif B (400 mV/mm, 0 mV à 12,000 mm)](img/cap-bague.svg)

**Rappel.** [La moyenne et l'écart type](../../mathematiques/fil-4-statistiques/ecart-type-dispersion.md) résument une série : l'écart type mesure la dispersion des valeurs autour de la moyenne.

**Rappel.** [Une fonction affine](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) $U = a \, (x - x_0)$ s'inverse en $x = x_0 + U / a$.

1. Calculer la moyenne et l'écart type expérimental des mesures de A, puis l'intervalle $\bar{x} \pm 2u$. Peut-on déclarer la bague conforme ?
2. Convertir les lectures de B en millimètres.
3. Même question qu'en 1 avec les mesures de B.
4. Quel instrument faut-il employer pour ce contrôle ?

**Solution**

1. **Comparateur A.** $\bar{x} = 12{,}016$ mm, $s \approx 0{,}00548$ mm, $u \approx 0{,}00245$ mm : intervalle de 12,0111 à 12,0209 mm. Il dépasse 12,02 mm : on ne peut pas déclarer la bague conforme.
2. **Conversion.** $x = 12 + U / 400$ : 12,0160 ; 12,0140 ; 12,0170 ; 12,0160 ; 12,0150 mm.
3. **Capteur B.** $\bar{x} = 12{,}0156$ mm, $s \approx 0{,}00114$ mm, $u \approx 0{,}00051$ mm : intervalle de 12,0146 à 12,0166 mm, dans la tolérance : bague conforme.
4. **Choix.** Les lectures de A se dispersent davantage : le doute touche la limite de 12,02 mm. Le capteur B tranche. La résolution de A, 0,01 mm, est aussi la moitié de la tolérance ± 0,02 mm : elle ajoute un doute que $u$ ne compte pas.

**Décision : contrôler la bague avec le capteur inductif B ; avec le comparateur A, une pièce bonne serait mise en doute.**

::: demonstration

**Données.** Tolérance : 11,98 à 12,02 mm ; $N = 5$ mesures par instrument ; lectures de A en mm ; lectures de B en mV, avec $U = 400 \, (x - 12)$.

**On cherche.** Pour chaque instrument, l'intervalle $\bar{x} \pm 2u$ et la décision de conformité.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de chaque série, on en déduit $u = s / \sqrt{N}$, puis on compare l'intervalle à la tolérance.

**Étape 1, comparateur A.** Somme : 60,08 mm, donc $\bar{x} = 60{,}08 / 5 = 12{,}016$ mm. Écarts à la moyenne : +0,004 (trois fois) et −0,006 (deux fois). Écart type expérimental, avec $N - 1 = 4$ :

$$s = \sqrt{\frac{3 \times 0{,}004^2 + 2 \times 0{,}006^2}{4}} = \sqrt{0{,}00003} \approx 0{,}00548 \text{ mm}$$

$u = 0{,}00548 / \sqrt{5} \approx 0{,}00245$ mm et $2u \approx 0{,}0049$ mm. L'intervalle va de 12,0111 à 12,0209 mm : sa borne haute dépasse 12,02 mm.

**Étape 2, conversion de B.** On inverse la droite : $x = 12 + U / 400$, avec $U$ en mV. Par exemple, $6{,}4$ mV donnent $12 + 0{,}016 = 12{,}016$ mm.

**Étape 3, capteur B.** $\bar{x} = 60{,}078 / 5 = 12{,}0156$ mm. La calculatrice donne $s \approx 0{,}00114$ mm, donc $u \approx 0{,}00051$ mm et $2u \approx 0{,}0010$ mm. L'intervalle va de 12,0146 à 12,0166 mm : il tient entre 11,98 et 12,02 mm.

**Conclusion.** Les deux moyennes sont proches, mais seul l'instrument B est assez fidèle, c'est-à-dire assez peu dispersé, pour conclure. La bague est conforme.

:::

```python run
from math import sqrt
from statistics import mean, stdev

NOMINAL_MM = 12.0
TOLERANCE_MM = 0.02
COVERAGE = 2
GAUGE_A_MM = (12.02, 12.01, 12.02, 12.02, 12.01)
PROBE_B_MV = (6.4, 5.6, 6.8, 6.4, 6.0)
PROBE_SENSITIVITY_MV_PER_MM = 400


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")


probe_b_mm = [NOMINAL_MM + reading / PROBE_SENSITIVITY_MV_PER_MM
              for reading in PROBE_B_MV]
print("B en mm : " + " ; ".join(fr(x) for x in probe_b_mm))
low_limit, high_limit = NOMINAL_MM - TOLERANCE_MM, NOMINAL_MM + TOLERANCE_MM
for name, values in (("A", GAUGE_A_MM), ("B", probe_b_mm)):
    average = mean(values)
    spread = stdev(values)
    uncertainty = spread / sqrt(len(values))
    low = average - COVERAGE * uncertainty
    high = average + COVERAGE * uncertainty
    is_conform = low_limit <= low and high <= high_limit
    verdict = "conforme" if is_conform else "on ne peut pas conclure"
    print(f"{name} : moyenne {fr(average)} mm ; s = {fr(spread, 5)} mm ; "
          f"u = {fr(uncertainty, 5)} mm")
    print(f"    intervalle de {fr(low)} à {fr(high)} mm : {verdict}")
```

![Exercice 7 : tolérance de 11,98 à 12,02 mm ; intervalle de A de 12,0111 à 12,0209 mm, qui dépasse 12,02 mm ; intervalle de B de 12,0146 à 12,0166 mm, dans la tolérance](img/cap-bague-graphe.svg)

**Sur le graphe.**

- **La bande verte.** C'est la tolérance, de 11,98 à 12,02 mm.
- **Le segment orange.** L'intervalle de A, large, déborde au-dessus de 12,02 mm.
- **Interprétation.** Le segment bleu de B, étroit, tient dans la bande : un instrument plus fidèle réduit le doute et permet de conclure.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un capteur de position donne 0 V à 0 mm et 5 V à 50 mm ; sa réponse est une droite. Calculez sa sensibilité, puis la position pour 3 V.
2. Un convertisseur de 8 bits a une étendue de 0 à 10 V. Calculez sa résolution, en mV.
3. Lina affirme : « Je fais 4 fois plus de mesures, donc l'incertitude-type de ma moyenne est divisée par 4. » Vrai ou faux ? Justifiez par une phrase. On suppose que $s$ ne change pas.
4. Un thermomètre de précision ± 1 °C affiche 72,46 °C. Comment écrivez-vous le résultat ?
5. Cette question vient du cours de Seconde sur la loi d'Ohm. Un capteur résistif de 500 Ω est traversé par un courant de 2 mA. Calculez la tension à ses bornes.

**Solution**

1. **0,1 V/mm, puis 30 mm.** On divise 5 V par 50 mm, puis 3 V par 0,1 V/mm. À revoir : [Sensibilité et étalonnage](#sensibilite-et-etalonnage).
2. **≈ 39 mV.** 8 bits donnent 256 marches, et 10 V divisés par 256 font environ 0,039 V. À revoir : [Résolution d'un convertisseur](#resolution-d-un-convertisseur).
3. **Faux : elle est divisée par 2.** On divise par la racine carrée du nombre de mesures, et la racine carrée de 4 est 2. À revoir : [Incertitude d'une mesure répétée](#incertitude-d-une-mesure-repetee).
4. **72 °C à ± 1 °C.** Les décimales affichées sont plus fines que la précision : on arrondit au degré. À revoir : [Pièges classiques](#pieges-classiques).
5. **1 V.** 2 mA valent 0,002 A, et 500 fois 0,002 donne 1. À revoir : [loi d'Ohm, puissance et énergie](tension-courant-ohm.md).

## L'essentiel

- Une chaîne de mesure traduit une grandeur physique en nombre : capteur, conditionneur, convertisseur, automate. Chaque étage peut ajouter une erreur.
- L'étalonnage donne une droite ; sa pente $a$ est la sensibilité. On l'inverse pour lire la grandeur, sans sortir de la plage étalonnée.
  - $\boldsymbol{U = a \times x + b}$
  - $\boldsymbol{x = \dfrac{U - b}{a}}$
- Un convertisseur de $n$ bits distingue $2^n$ valeurs : chaque bit de plus divise la résolution $q$ par 2.
  - $\boldsymbol{q = \dfrac{\text{étendue}}{2^n}}$
- Une mesure répétée se résume par sa moyenne et son incertitude-type.
  - $\boldsymbol{u = \dfrac{s}{\sqrt{N}}}$
- La résolution n'est pas la précision : on choisit un capteur dont la précision tient dans la tolérance.
- Image mentale : une règle graduée. Des traits serrés aident à lire, mais une règle mal graduée reste fausse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la sensibilité | $a = \Delta U / \Delta x$ | Les formules, exercice 1 |
| Lire une grandeur | $x = (U - b) / a$, dans la plage étalonnée | Exemple travaillé, exercice 4 |
| Repérer un défaut de câblage | tension sous le zéro décalé du capteur | Exercice 4 |
| Calculer une résolution | $q$ = étendue / $2^n$, avec $n$ le nombre de bits | Exercice 2 |
| Choisir un nombre de bits | plus petit $n$ tel que $q / a$ ne dépasse pas l'écart voulu | Exercice 5 |
| Résumer une série de mesures | moyenne et $u = s / \sqrt{N}$ | Exercices 3 et 7 |
| Vérifier une conformité | moyenne loin des limites, par rapport à $u$ | Exercice 3 |
| Appliquer la règle de l'exercice 7 | intervalle $\bar{x} \pm 2u$ tout entier dans la tolérance | Exercice 7 |
| Choisir un capteur | valeur affichée ± précision, tout entier dans la tolérance | Exercice 6 |
| Écrire un résultat | arrondir au même rang que l'incertitude | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Bureau international des poids et mesures, *Vocabulaire international de métrologie*, JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1) : preuve « Trouver la droite avec deux points, puis l'inverser » ; définitions de la fidélité, de la justesse et de la résolution.
- [*Cours de PIC, conversion analogique numérique*, université de Toulon](http://bravo.univ-tln.fr/pic/Cours%20de%20PIC%20convertisseur%20AN.pdf) : preuve « Compter les marches ».
- [Bureau international des poids et mesures, *Guide pour l'expression de l'incertitude de mesure*, JCGM 100:2008](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) : preuve « Pourquoi diviser par la racine du nombre de mesures ».
- [Ministère de l'Éducation nationale, *Mesure et incertitudes au lycée*, Éduscol, 2021](https://eduscol.education.gouv.fr/sites/default/files/document/ra21lyceegt21tphychimesure-incertitudes-lyceepdf-70446.pdf) : définition de l'écart type expérimental et incertitude-type d'une moyenne.
- [Ministère de l'Éducation nationale, *Conversion analogique-numérique*, Éduscol, 2018](https://eduscol.education.gouv.fr/sites/default/files/document/ra18lyceephchconversion-analogique-numerique1064957pdf-76554.pdf) : autre vocabulaire, « pas » et « résolution », avec division par $2^n - 1$.

## Vidéos et liens

- [Vidéo — Eric Menonville (physique-chimie) : Capteurs, étalonnage et utilisation, seconde](https://youtu.be/7SvxMkjscEw)
- [Vidéo — Florence Raffin (physique-chimie au lycée) : Incertitude d'une série de mesures, incertitude-type A](https://youtu.be/tNKsVsR28S8)
- [Vidéo — Ludovic Guérin (sciences de l'ingénieur) : Conversion analogique numérique, terminale](https://youtu.be/2vY0lRcXnZs)
- [Vidéos : la chaîne de mesure et les capteurs (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+de+mesure+capteur+conditionneur)
- [Vidéos : incertitude-type de type A, lycée (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+A+%C3%A9cart-type+racine+de+N+lyc%C3%A9e)
- [Vidéos : étalonnage d'un capteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9talonnage+capteur+droite)
- [Vidéos : convertisseur analogique-numérique et résolution (YouTube)](https://www.youtube.com/results?search_query=convertisseur+analogique+num%C3%A9rique+r%C3%A9solution+bits)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
