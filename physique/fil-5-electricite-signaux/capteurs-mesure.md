---
id: Timmy-PHY-ELE-CMES-001
titre: Capteurs, chaîne de mesure et incertitude
niveau: intermediaire
classe: Première
tags: [premiere, capteur, chaîne de mesure, étalonnage, sensibilité, résolution, convertisseur, incertitude-type]
ordre: 3
resume: Un capteur traduit une grandeur physique en tension, que la chaîne de mesure convertit en nombre. La droite d'étalonnage donne la sensibilité, le convertisseur sur n bits fixe la résolution, étendue / 2ⁿ. Une mesure répétée se résume par sa moyenne et son incertitude-type u = s / √N ; on choisit un capteur dont la précision tient dans la tolérance.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [loi d'Ohm, puissance et énergie](tension-courant-ohm.md) (2nde) · outil maths : [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md), puis [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) · **Sert à** : [signaux sinusoïdaux](signaux-sinusoidaux.md) (Tle), puis les [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Mesure et incertitudes » ; capteurs associés à un circuit électrique, dans la suite du programme de seconde

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Seconde (2019) fait mesurer une grandeur physique à l'aide d'un capteur électrique résistif, produire et utiliser une courbe d'étalonnage, et utiliser un dispositif avec microcontrôleur et capteur. Sa partie « Mesure et incertitudes » fait exploiter une série de mesures (moyenne et écart type) et évaluer une incertitude-type par une approche statistique ; le programme de Première y ajoute une évaluation d'un autre type, dite de type B. Ni le convertisseur analogique-numérique, ni sa résolution, ni le mot « sensibilité » ne figurent dans les programmes de physique-chimie de Seconde et de Première générale : ce cours les emploie pour les machines de l'atelier. La relation $u = s / \sqrt{N}$ est donnée par la ressource Éduscol « Mesure et incertitudes au lycée » (2021). En sciences de l'ingénieur, le programme de Première cite les capteurs, les erreurs et la précision des mesures ; la chaîne d'acquisition y est étudiée en Terminale. Attention au vocabulaire : une ressource Éduscol de physique-chimie (2018) appelle « pas » la hauteur d'une marche du convertisseur et « résolution » son nombre de bits ; ce cours appelle « résolution » la hauteur d'une marche.

## Le capteur, un traducteur

<!-- zone-niveau chaine-mesure : 3ème → Première -->
::: niveau 3ème
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four. En technologie, on décrit ce travail par la **chaîne d'information** de l'objet : des **capteurs** (de température, de présence, de distance…) relèvent des grandeurs, puis un microcontrôleur ou un automate les traite. L'automate ne sait lire que des nombres, écrits avec des **bits** (des 0 et des 1) : il faut traduire la grandeur physique en nombre. Ici, ce parcours s'appelle la **chaîne de mesure** ; il compte quatre étages :

- le **capteur** transforme la grandeur physique (force, position, température) en **tension électrique**, exprimée en volts (V), comme celle que l'on mesure avec un voltmètre. Exemple du cours : un capteur de force donne 0 V sans force et 4 V pour une force de 500 N ;
- le **conditionneur** met cette tension en forme : il la rend plus grande (il l'**amplifie**) et la débarrasse des petites variations parasites (il la **filtre**) ;
- le **convertisseur analogique-numérique** transforme la tension, qui peut prendre n'importe quelle valeur, en un nombre entier écrit en bits ;
- l'**automate** lit ce nombre et s'en sert pour décider, par exemple pour arrêter le serrage de la bride.

Le conditionneur et le convertisseur analogique-numérique ne sont pas au programme de 3e, ni à ceux de physique-chimie de Seconde et de Première générale : ce cours de Première les présente parce que toutes les machines de l'atelier en ont.
:::

::: niveau Seconde
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four. En Seconde, on a mesuré une grandeur physique à l'aide d'un **capteur électrique** résistif, dont la résistance change avec la grandeur (température, pression, éclairement…), et l'on a utilisé un dispositif avec **microcontrôleur et capteur**. Dans une machine, l'automate joue le rôle du microcontrôleur : il ne sait lire que des nombres. Il faut donc traduire la grandeur physique ; c'est le rôle de la **chaîne de mesure** :

- le **capteur** transforme la grandeur physique (force, position, température) en tension électrique. Exemple du cours : un capteur de force donne 0 V à 0 N et 4 V à 500 N ;
- le **conditionneur** met cette tension en forme : il l'**amplifie** (la rend plus grande) et la **filtre** (retire les variations parasites) ;
- le **convertisseur analogique-numérique** transforme la tension en nombre entier : sur une carte à microcontrôleur, c'est lui qui change la tension reçue sur une entrée analogique en nombre ;
- l'**automate** lit ce nombre et s'en sert pour décider.

Le programme de physique-chimie de Seconde ne nomme ni le conditionneur ni le convertisseur analogique-numérique : ce cours de Première les présente pour les machines de l'atelier.
:::

::: niveau Première
Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four. L'automate ne sait lire que des nombres : il faut traduire la grandeur physique. C'est le rôle de la **chaîne de mesure** :

- le **capteur** transforme la grandeur physique (force, position, température) en tension électrique ;
- le **conditionneur** met cette tension en forme : il l'amplifie et la filtre ;
- le **convertisseur analogique-numérique** transforme la tension en nombre ;
- l'**automate** lit ce nombre et s'en sert pour décider.
:::

<!-- zone-niveau incertitude : 3ème → Première -->
::: niveau 3ème
Chaque étage ajoute sa part d'erreur : la tension du capteur n'est pas exactement proportionnelle à la force, de petites variations parasites (le **bruit**) s'y ajoutent, et le convertisseur arrondit. En technologie, on a déjà repéré les écarts et les erreurs de mesure. De plus, si l'on recommence la même mesure, on ne trouve pas toujours le même nombre. Exemple du cours : cinq serrages d'une même bride donnent 339, 341, 340, 340 et 340 N. Leur moyenne vaut $(339 + 341 + 340 + 340 + 340) \div 5 = 1\,700 \div 5 = 340$ N, et leur étendue, $341 - 339 = 2$ N, montre que les mesures se dispersent. Une mesure n'est donc jamais un nombre seul : elle s'accompagne d'une **incertitude**, qui indique de combien on peut s'être trompé. Le calcul d'une incertitude n'est pas au programme de 3e : l'incertitude-type est étudiée en physique-chimie à partir de la Seconde.
:::

::: niveau Seconde
Chaque étage ajoute sa part d'erreur : la tension du capteur ne suit pas exactement une droite, le conditionneur ajoute de petites variations parasites (du **bruit**), le convertisseur arrondit. Comme en Seconde, une mesure répétée varie : on résume une série de mesures indépendantes par sa **moyenne** et son **écart type**, et l'on évalue par une approche statistique une **incertitude-type**, qui chiffre la dispersion du résultat. Exemple du cours : cinq serrages d'une même bride donnent 339, 341, 340, 340 et 340 N ; leur moyenne vaut 340 N et leur écart type expérimental $s \approx 0{,}71$ N. Une mesure n'est jamais un nombre seul : elle s'accompagne d'une **incertitude**. Pour la moyenne de $N$ mesures, la ressource Éduscol « Mesure et incertitudes au lycée » donne $u = s / \sqrt{N}$ : ici, $u \approx 0{,}71 \div 2{,}24 \approx 0{,}32$ N (formules, plus bas).
:::

::: niveau Première
Chaque étage ajoute sa part d'erreur : le capteur n'est pas parfaitement linéaire, le conditionneur ajoute du bruit, le convertisseur arrondit. Une mesure n'est jamais un nombre seul : elle s'accompagne d'une **incertitude**.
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

> **À retenir** : la chaîne de mesure traduit une grandeur physique en nombre. Chaque étage ajoute une erreur : une mesure se donne toujours avec son incertitude.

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
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur : on lui applique des forces connues, on mesure chaque fois la tension de sortie, et l'on place les points sur un graphique, la force en abscisse et la tension en ordonnée. Pour la plupart des capteurs industriels, les points s'alignent sur une droite. Quand elle passe par l'origine, la tension est **proportionnelle** à la force, comme une fonction linéaire ; sinon, la droite représente une fonction affine.

Exemple du cours : le capteur donne 0 V à 0 N et 4 V à 500 N. Le coefficient de proportionnalité vaut $4 \div 500 = 0{,}008$ V par newton, soit 8 mV (millivolts) par newton : une force de 250 N donne $250 \times 0{,}008 = 2$ V. Ce nombre est la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Une fois la droite connue, on lit la force à partir de la tension mesurée : 2,72 V correspondent à $2{,}72 \div 0{,}008 = 340$ N. L'étalonnage n'est pas au programme de 3e : la courbe d'étalonnage est étudiée en physique-chimie en Seconde, et le mot « sensibilité » est employé par ce cours de Première.
:::

::: niveau Seconde
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur. En Seconde, on a produit et utilisé une **courbe d'étalonnage** reliant la résistance d'un capteur résistif à la grandeur mesurée. Ici, on applique au capteur des forces connues et on relève la tension de sortie : pour la plupart des capteurs industriels, la courbe d'étalonnage est une droite, qui représente une fonction affine.

Le coefficient directeur de cette droite s'appelle la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Exemple du cours : 0 V à 0 N et 4 V à 500 N donnent une sensibilité de $(4 - 0) \div (500 - 0) = 0{,}008$ V/N, soit 8 mV par newton. Une fois la droite connue, on lit la force à partir de la tension mesurée : 2,72 V correspondent à $2{,}72 \div 0{,}008 = 340$ N. Le mot « sensibilité » n'est pas employé par le programme de physique-chimie de Seconde : ce cours de Première le définit.
:::

::: niveau Première
Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur : on lui applique des forces connues et on relève la tension de sortie. Pour la plupart des capteurs industriels, les points s'alignent sur une droite.

La pente de cette droite est la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Une fois la droite connue, on lit la force à partir de la tension mesurée.
:::

![Droite d'étalonnage d'un capteur de force : 0 V à 0 N, 4 V à 500 N ; la pente vaut 0,008 V/N](img/cap-etalonnage.svg)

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
Le convertisseur ne connaît qu'un nombre limité de valeurs. En technologie, on a vu que le **bit** est le plus petit élément d'information : il vaut 0 ou 1. Avec 1 bit, on écrit 2 valeurs ; avec 2 bits, $2 \times 2 = 4$ valeurs ; avec 3 bits, $2 \times 2 \times 2 = 2^3 = 8$ valeurs. Un convertisseur sur $n$ bits distingue donc $2^n$ valeurs : la tension réelle, qui varie sans à-coups, devient un **escalier**. Exemple de la figure : sur 3 bits, les tensions de 0 à 8 V sont rangées en 8 marches de $8 \div 8 = 1$ V ; deux tensions qui tombent sur la même marche donnent le même nombre.

La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir. Avec 12 bits, $2^{12} = 4\,096$ valeurs, une tension de 0 à 5 V est découpée en marches de $5 \div 4\,096 \approx 0{,}00122$ V, soit ≈ 1,22 mV. Le convertisseur analogique-numérique et sa résolution ne sont pas au programme de 3e : ce cours de Première les présente.
:::

::: niveau Seconde
Le convertisseur ne connaît qu'un nombre limité de valeurs. Sur $n$ bits, il en distingue $2^n$ : la tension réelle, qui peut prendre toutes les valeurs, devient un **escalier**. Exemple de la figure : sur 3 bits, $2^3 = 8$ niveaux pour une tension de 0 à 8 V, soit des marches de 1 V. La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir.

Exemple du cours : un capteur de position mesure de 0 à 100 mm. Sur 10 bits, $2^{10} = 1\,024$ valeurs et une marche de $100 \div 1\,024 \approx 0{,}098$ mm ; sur 12 bits, $2^{12} = 4\,096$ valeurs et une marche de ≈ 0,024 mm. Le convertisseur analogique-numérique, présent dans les cartes à microcontrôleur utilisées en Seconde, n'est pas au programme de physique-chimie de Seconde : ce cours de Première le présente.
:::

::: niveau Première
Le convertisseur ne connaît qu'un nombre limité de valeurs. Sur $n$ bits, il en distingue $2^n$ : la tension réelle, continue, devient un **escalier**. La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir.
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

La sensibilité $a$ est la pente :

$$a = \frac{\Delta U}{\Delta x}$$

**Ce que cela représente.**

- **Données.** Un capteur de force donne 0 V à 0 N et 4 V à 500 N.
- **Méthode.** On divise la variation de tension par la variation de force.
- **Résultat.** La sensibilité vaut $a = (4 - 0) \div (500 - 0) = 0{,}008$ V/N, soit 8 mV par newton, et $b = 0$.
- **Interprétation.** Pour lire une force, on inverse la droite : $x = (U - b) / a$.

## Résolution d'un convertisseur

Un convertisseur de $n$ bits distingue $2^n$ valeurs sur son étendue de mesure :

$$\text{résolution} = \frac{\text{étendue}}{2^n}$$

**Ce que cela représente.**

- **Données.** Un capteur de position mesure de 0 à 100 mm.
- **Méthode.** On divise l'étendue par le nombre de valeurs du convertisseur.
- **Résultat.** $100 \div 2^8 \approx 0{,}39$ mm sur 8 bits, $100 \div 2^{10} \approx 0{,}098$ mm sur 10 bits, $100 \div 2^{12} \approx 0{,}024$ mm sur 12 bits.
- **Interprétation.** Chaque bit de plus double le nombre de valeurs et divise la résolution par 2.

![Résolution sur une étendue de 100 mm : ≈ 0,39 mm sur 8 bits, ≈ 0,098 mm sur 10 bits, ≈ 0,024 mm sur 12 bits, ≈ 0,0015 mm sur 16 bits](img/cap-bits.svg)

## Incertitude d'une mesure répétée

On mesure $N$ fois la même grandeur. On résume la série par sa moyenne $\bar{x}$ et son écart type expérimental $s$. L'incertitude-type sur la moyenne vaut :

$$u(\bar{x}) = \frac{s}{\sqrt{N}}$$

**Ce que cela représente.**

- **Données.** Cinq serrages d'une même bride donnent 339, 341, 340, 340 et 340 N.
- **Méthode.** On calcule la moyenne et l'écart type expérimental, puis on divise par $\sqrt{5}$.
- **Résultat.** $\bar{x} = 1\,700 \div 5 = 340$ N, $s \approx 0{,}71$ N et $u = s / \sqrt{5} \approx 0{,}32$ N.
- **Interprétation.** Plus on fait de mesures, plus la moyenne est sûre : l'incertitude diminue comme $1 / \sqrt{N}$.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | sensibilité, en V par unité mesurée | 0,008 V/N pour un capteur de force |
| $b$ | décalage de la droite à l'origine, en V | 0 V pour un capteur bien réglé |
| $n$ | nombre de bits du convertisseur | 12 bits, soit 4 096 valeurs |
| étendue | plage de mesure du capteur | 0 à 100 mm pour un capteur de position |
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

En Seconde, la [loi d'Ohm](tension-courant-ohm.md) décrivait des tensions et des courants. Ici, la tension devient porteuse d'**information** : elle traduit une force ou une position. La moyenne et l'écart type viennent des [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) ; au BUT, la droite d'étalonnage se calcule sur de nombreux points par la méthode des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md).

En Terminale, les [signaux sinusoïdaux](signaux-sinusoidaux.md) décrivent des grandeurs qui varient périodiquement. Au BUT, la boucle d'[asservissement](asservissements.md) corrige une machine à partir de la mesure : sans capteur fiable, pas de correction juste.

# Exemple travaillé

**Un capteur de force est placé sous une bride de serrage.** Son étalonnage donne 0 V à 0 N et 4 V à 500 N. Le convertisseur code l'étendue de 0 à 5 V sur 12 bits. On lit une tension de 2,72 V, et cinq serrages répétés donnent 339, 341, 340, 340 et 340 N.

**Étape 1, calculer la sensibilité.**

$$a = \frac{\Delta U}{\Delta F} = \frac{4 - 0}{500 - 0} = 0{,}008 \text{ V/N}$$

La droite d'étalonnage s'écrit $U = 0{,}008 \times F$.

**Étape 2, lire la force.** On inverse la droite :

$$F = \frac{U}{a} = \frac{2{,}72}{0{,}008} = 340 \text{ N}$$

**Étape 3, calculer la résolution.** Sur 12 bits, $2^{12} = 4\,096$ valeurs :

$$q = \frac{\text{étendue}}{2^n} = \frac{5}{4\,096} \approx 0{,}00122 \text{ V, soit} \approx 1{,}22 \text{ mV}$$

En force, on divise par la sensibilité, 8 mV/N : une marche vaut $q / a \approx 1{,}22 \div 8 \approx 0{,}15$ N.

**Étape 4, évaluer la répétabilité.** Moyenne : 340 N. Écart-type expérimental : $s \approx 0{,}71$ N. Incertitude-type sur la moyenne : $u = s / \sqrt{N} \approx 0{,}71 \div \sqrt{5} \approx 0{,}32$ N.

La résolution, ≈ 0,15 N, est plus fine que la dispersion des serrages, ≈ 0,71 N : ce n'est pas le convertisseur qui limite la mesure, c'est la répétabilité du serrage.

![Lecture de la droite d'étalonnage : 2,72 V correspondent à 340 N ; une marche du convertisseur vaut ≈ 1,22 mV, soit ≈ 0,15 N](img/cap-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la droite d'étalonnage $U = 0{,}008 \times F$.
- **Les flèches orange.** On part de la tension lue, 2,72 V, on rejoint la droite, puis on descend sur l'axe des forces : 340 N.
- **Interprétation.** La droite d'étalonnage est la table de traduction du capteur : elle n'est valable que dans la plage où on l'a établie.

# Pièges classiques

> **Piège classique** : confondre résolution et précision. La résolution est la hauteur d'une marche du convertisseur ; la précision compare la mesure à la valeur vraie. Un afficheur à six chiffres peut se tromper de 2 mm si le capteur est mal étalonné.

> **Piège n°2** : lire au-delà de l'étendue. Un capteur de 0 à 100 mm placé à 120 mm sort une valeur sans garantie : il peut même rester bloqué à 100 mm. L'étalonnage n'est valable que dans sa plage.

> **Piège n°3** : croire que la chaîne est plus précise que son pire étage. Les erreurs de chaque étage s'ajoutent : un convertisseur très fin ne rattrape jamais un capteur médiocre.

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

**Étape 1, sensibilité.**

$$a = \frac{\Delta U}{\Delta T} = \frac{1 - 0}{100 - 0} = 0{,}01 \text{ V/°C}$$

**Étape 2, lecture de la température.** On inverse la droite :

$$T = \frac{U}{a} = \frac{0{,}72}{0{,}01} = 72 \text{ °C}$$

**Étape 3, tension à 45 °C.** $U = 0{,}01 \times 45 = 0{,}45$ V.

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

**Valeurs lues.** L'automate garde la marche inférieure : pour une position $x$, il compte $k$ marches entières, la partie entière de $x / q$, et lit $k \times q$. On divise par la résolution exacte, $q_{10} = 100 \div 1\,024$ mm et $q_{12} = 100 \div 4\,096$ mm, et non par sa valeur arrondie, qui fausserait le nombre de marches. Diviser par $q_{10}$ revient à multiplier par $1\,024 \div 100 = 10{,}24$ : $50{,}03 \times 10{,}24 \approx 512{,}3$, on garde 512 marches, et $512 \div 10{,}24 = 50{,}00$ mm. Sur 12 bits, on multiplie par $4\,096 \div 100 = 40{,}96$ : $50{,}03 \times 40{,}96 \approx 2\,049{,}2$, on garde 2 049 marches, et $2\,049 \div 40{,}96 \approx 50{,}02$ mm.

**Conclusion.** La résolution passe de ≈ 0,098 mm à ≈ 0,024 mm, elle est divisée par 4 ; la même position est lue 50,00 mm sur 10 bits et ≈ 50,02 mm sur 12 bits.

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
    print(f"{bit_count} bits : résolution {resolution:.4f} mm, "
          f"valeur lue {read_value:.2f} mm")
```

![Escaliers de conversion autour de 50 mm : marches de ≈ 0,098 mm sur 10 bits, de ≈ 0,024 mm sur 12 bits ; 50,03 mm est lu 50,00 mm sur 10 bits et ≈ 50,02 mm sur 12 bits](img/cap-graphe-ex1.svg)

**Sur le graphe.**

- **L'escalier orange.** Sur 10 bits, les marches sont hautes : toute position entre 50,00 et ≈ 50,098 mm est lue 50,00 mm.
- **L'escalier bleu.** Sur 12 bits, les marches sont 4 fois plus petites et suivent mieux la position réelle.
- **Interprétation.** La résolution fixe le plus petit déplacement que l'automate peut voir.

## Exercice 3 — Huit palpations d'une même cote

**Difficulté : 3/5**

Un palpeur de machine à commande numérique mesure huit fois la même cote. Il trouve, en mm : 25,012 ; 25,008 ; 25,010 ; 25,014 ; 25,009 ; 25,011 ; 25,010 ; 25,010.

1. Calculer la moyenne de la série.
2. L'écart type expérimental vaut $s \approx 1{,}85$ µm (calculatrice). Calculer l'incertitude-type sur la moyenne.
3. La cote doit valoir 25,01 mm à ± 0,01 mm près. Est-elle conforme ?

**Solution**

1. La somme vaut 200,084 mm, donc :

   $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

2. L'incertitude-type sur la moyenne vaut :

   $$u = \frac{1{,}85}{\sqrt{8}} \approx 0{,}65 \text{ µm}$$

3. La cote mesurée vaut $25{,}0105$ mm, avec une incertitude-type de ≈ 0,00065 mm. Elle est bien dans l'intervalle de 25,00 à 25,02 mm : la pièce est conforme, avec une large marge.

::: demonstration

**Données.** Huit mesures, en mm ; $s \approx 1{,}85$ µm ; tolérance : 25,00 à 25,02 mm.

**On cherche.** La moyenne, l'incertitude-type sur la moyenne et la conformité de la cote.

**Raisonnement.** Démonstration directe : des mesures à la conclusion, par la définition de la moyenne et la relation $u = s / \sqrt{N}$.

**Moyenne.**

:::: calcul Moyenne des palpations
- [3] La moyenne est la somme des mesures divisée par leur nombre :

  $$\bar{x} = \frac{x_1 + x_2 + \dots + x_8}{8}$$

- [4] Somme : $25{,}012 + 25{,}008 + 25{,}010 + 25{,}014 + 25{,}009 + 25{,}011 + 25{,}010 + 25{,}010 = 200{,}084$ mm.
- [1] Application numérique :

  $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

::::

**Incertitude-type.**

:::: calcul Incertitude-type sur la moyenne
- [3] On écrit l'incertitude-type sur la moyenne de $N$ mesures :

  $$u = \frac{s}{\sqrt{N}}$$

- [4] Avec $N = 8$ : $\sqrt{8} \approx 2{,}83$.
- [1] Application numérique :

  $$u = \frac{1{,}85}{2{,}83} \approx 0{,}65 \text{ µm}$$

::::

**Conformité.** $25{,}00 < 25{,}0105 < 25{,}02$, et l'incertitude, moins d'un micromètre, est très petite devant la tolérance de ± 10 µm.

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
print(f"moyenne : {mean:.4f} mm")
print(f"s = {std_dev * MICROMETRES_PER_MM:.2f} µm ; "
      f"u = {uncertainty * MICROMETRES_PER_MM:.2f} µm")
is_conform = TOLERANCE_LOW <= mean <= TOLERANCE_HIGH
print("conforme" if is_conform else "non conforme")
```

![Huit palpations entre 25,008 et 25,014 mm : moyenne 25,0105 mm, bande moyenne ± s, s ≈ 1,85 µm, u ≈ 0,65 µm](img/cap-graphe-ex2.svg)

**Sur le graphe.**

- **Les points bleus.** Ce sont les huit mesures ; trois tombent sur 25,010 mm.
- **La ligne rouge.** C'est la moyenne, 25,0105 mm.
- **La bande verte.** Elle couvre la moyenne plus ou moins un écart type : la plupart des mesures y tombent.
- **Interprétation.** Une seule palpation aurait pu donner 25,014 mm ; la moyenne de huit mesures est bien plus sûre.

## Exercice 4 — Un capteur de pression à zéro décalé

**Difficulté : 3/5**

**Énoncé.** Un capteur de pression d'air délivre 1 V à 0 bar et 5 V à 10 bar ; sa réponse est affine. Le fabricant a choisi de ne pas délivrer 0 V à 0 bar : une tension nulle signale ainsi un fil coupé.

1. Calculer la sensibilité $a$ et le décalage $b$ de la droite $U = a \times p + b$.
2. Le capteur délivre 3,2 V. Calculer la pression.
3. L'automate lit 0,6 V. Que peut-on en conclure ?
4. Quelle tension correspond à la pression de service de 6 bar ?

**Solution**

1. **Droite.** $a = (5 - 1) / (10 - 0) = 0{,}4$ V/bar ; $b = 1$ V.
2. **Pression.** $p = (3{,}2 - 1) / 0{,}4 = 5{,}5$ bar.
3. **Défaut.** 0,6 V est sous 1 V, qui correspond à 0 bar : aucune pression ne donne cette tension, il y a un défaut de câblage ou de capteur.
4. **6 bar.** $U = 0{,}4 \times 6 + 1 = 3{,}4$ V.

::: demonstration

**Données.** Points (0 bar ; 1 V) et (10 bar ; 5 V) ; réponse affine ; lectures 3,2 V et 0,6 V.

**On cherche.** La droite d'étalonnage, la pression lue et le sens d'une tension trop basse.

**Raisonnement.** Démonstration directe : deux points déterminent une droite ; on calcule la pente, on lit l'ordonnée à l'origine, puis on inverse la relation.

**Étape 1, pente et décalage.**

$$a = \frac{5 - 1}{10 - 0} = 0{,}4 \text{ V/bar}$$

À 0 bar, $U = b = 1$ V. La droite s'écrit $U = 0{,}4 \times p + 1$.

**Étape 2, lecture.** On isole $p$ : $p = (U - b) / a$.

$$p = \frac{3{,}2 - 1}{0{,}4} = \frac{2{,}2}{0{,}4} = 5{,}5 \text{ bar}$$

**Étape 3, tension anormale.** $p = (0{,}6 - 1) / 0{,}4 = -1$ bar : une pression relative de −1 bar serait le vide parfait, impossible dans un réseau d'air. La lecture signale un défaut.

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
    status = "mesure valide" if voltage >= offset else "défaut : tension sous le zéro du capteur"
    print(f"{fr(voltage, 1)} V → {fr(pressure, 1)} bar ({status})")
print(f"tension à {SERVICE_BAR} bar : {fr(slope * SERVICE_BAR + offset, 1)} V")
```

![Exercice 4 : droite d'étalonnage affine U = 0,4 × p + 1 d'un capteur de pression, de 0 à 10 bar ; 3,2 V correspondent à 5,5 bar ; 6 bar donnent 3,4 V ; sous 1 V, zone de défaut](img/cap-pression.svg)

**Sur le graphe.**

- **La droite bleue.** Elle ne part pas de l'origine : elle coupe l'axe des tensions à 1 V.
- **La bande rouge.** Sous 1 V, aucune pression ne correspond : c'est la zone de défaut.
- **Interprétation.** Le zéro décalé permet de distinguer « pression nulle » (1 V) et « fil coupé » (0 V).

## Exercice 5 — Combien de bits pour une résolution de 1 N ?

**Difficulté : 4/5**

**Énoncé.** Un capteur de force mesure de 0 à 2 000 N et délivre de 0 à 4 V, proportionnellement à la force. Sa tension est numérisée par un convertisseur dont l'étendue va de 0 à 5 V. On veut distinguer deux forces qui diffèrent de 1 N.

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

**Étape 1, sensibilité.**

$$a = \frac{4 - 0}{2\,000 - 0} = 0{,}002 \text{ V/N}$$

**Étape 2, résolution en force.** Le convertisseur découpe 5 V en $2^n$ marches de $q = 5 / 2^n$ volts. Une marche correspond à une force :

$$q_F = \frac{q}{a} = \frac{5}{0{,}002 \times 2^n} = \frac{2\,500}{2^n} \text{ N}$$

**Étape 3, 10 bits.** $2^{10} = 1\,024$, donc $q_F = 2\,500 / 1\,024 \approx 2{,}44$ N.

**Étape 4, condition.** $q_F \leq 1$ équivaut à $2^n \geq 2\,500$. On essaie : $2^{11} = 2\,048 < 2\,500$ et $2^{12} = 4\,096 \geq 2\,500$. Avec 12 bits, $q_F = 2\,500 / 4\,096 \approx 0{,}61$ N.

**Conclusion.** Il faut un convertisseur de 12 bits au moins ; il distingue alors des écarts d'environ 0,61 N.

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

![Four de trempe : un capteur plonge dans l'enceinte, le régulateur compare la mesure à la consigne de 850 °C et commande les résistances chauffantes](img/cap-montage.svg)

1. Le capteur A affiche 850 °C. Entre quelles valeurs la température réelle peut-elle se trouver ? Le capteur A convient-il ?
2. Même question pour le capteur B.
3. Le capteur B affiche 850,3 °C. Comment faut-il écrire ce résultat ?

**Solution**

1. Avec A, la température réelle peut aller de $850 - 8 = 842$ °C à $850 + 8 = 858$ °C. Cet intervalle déborde de la tolérance, de 845 à 855 °C : le four pourrait être hors tolérance alors que le capteur annonce 850 °C. A ne convient pas.

2. Avec B, la température réelle est entre 848 et 852 °C : l'intervalle tient dans la tolérance. B convient.

3. La résolution de B, 0,1 °C, est bien plus fine que sa précision, ± 2 °C. Le dixième affiché n'a pas de sens : on écrit $850 \pm 2$ °C, pas 850,3 °C.

::: demonstration

**Données.** Tolérance : $850 \pm 5$ °C, soit de 845 à 855 °C ; précision de A : ± 8 °C ; précision de B : ± 2 °C.

**On cherche.** Pour chaque capteur, l'intervalle de la température réelle, s'il tient dans la tolérance, et l'écriture du résultat de B.

**Raisonnement.** Démonstration directe : on calcule l'intervalle de chaque capteur, puis on le compare à la tolérance.

**Capteur A.**

:::: calcul Intervalle du capteur A
- [3] Pour une valeur affichée $T$ et une précision $p$, la température réelle est dans l'intervalle :

  $$[T - p \, ; \, T + p]$$

- [4] Avec $T = 850$ °C et $p = 8$ °C : $850 - 8 = 842$ et $850 + 8 = 858$.
- [1] L'intervalle du capteur A vaut :

  $$[842 \, ; \, 858] \text{ °C}$$

::::

On compare : $842 < 845$ et $858 > 855$, l'intervalle sort de la tolérance des deux côtés.

**Capteur B.**

:::: calcul Intervalle du capteur B
- [4] Avec $p = 2$ °C : $850 - 2 = 848$ et $850 + 2 = 852$.
- [1] L'intervalle du capteur B vaut :

  $$[848 \, ; \, 852] \text{ °C}$$

::::

On compare : $845 < 848$ et $852 < 855$, l'intervalle tient dans la tolérance.

**Écriture du résultat.** L'incertitude de B, ± 2 °C, porte sur le chiffre des unités : on arrondit donc 850,3 °C à l'unité, 850 °C.

**Conclusion.** Le capteur A ne convient pas ; seul le capteur B garantit la consigne à ± 5 °C ; son résultat s'écrit $850 \pm 2$ °C.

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
```

![Intervalles des deux capteurs autour de 850 °C : A de 842 à 858 °C dépasse la tolérance de 845 à 855 °C ; B de 848 à 852 °C tient dedans](img/cap-graphe-ex3.svg)

**Sur le schéma.**

- **La bande verte.** C'est la tolérance du four, de 845 à 855 °C.
- **Le segment rouge.** Le capteur A peut se tromper de 8 °C : son intervalle sort de la bande des deux côtés.
- **Le segment bleu.** Le capteur B reste dans la bande.
- **Interprétation.** Pour régler une machine, c'est la précision du capteur qui compte, pas le nombre de décimales affichées : la régulation ne peut pas être meilleure que sa mesure.

## Exercice 7 — Déclarer une cote conforme (exercice pivot : la mesure doit être meilleure que la tolérance)

**Difficulté : 5/5**

**Énoncé.** Une bague doit mesurer 12,00 mm à ± 0,02 mm près. Le service qualité ne déclare une pièce conforme que si l'intervalle $[\bar{x} - 2u \,; \bar{x} + 2u]$ tient entièrement dans la tolérance, où $u = s / \sqrt{N}$ est l'incertitude-type sur la moyenne de $N$ mesures. On mesure la même bague 5 fois avec deux instruments.

- Comparateur numérique A, résolution 0,01 mm, lectures en mm : 12,02 ; 12,01 ; 12,02 ; 12,02 ; 12,01.
- Capteur inductif B, réglé à 0 mV pour 12,000 mm, sensibilité 400 mV/mm, lectures en mV : 6,4 ; 5,6 ; 6,8 ; 6,4 ; 6,0.

![Exercice 7 : bague de 12,00 ± 0,02 mm contrôlée par un comparateur numérique A (résolution 0,01 mm) et par un capteur inductif B (400 mV/mm, 0 mV à 12,000 mm)](img/cap-bague.svg)

**Rappel.** [La moyenne et l'écart type](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) résument une série : l'écart type mesure la dispersion des valeurs autour de la moyenne.

**Rappel.** [Une fonction affine](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) $U = a \, (x - x_0)$ s'inverse en $x = x_0 + U / a$.

1. Calculer la moyenne et l'écart type expérimental des mesures de A, puis l'intervalle $\bar{x} \pm 2u$. Peut-on déclarer la bague conforme ?
2. Convertir les lectures de B en millimètres.
3. Même question qu'en 1 avec les mesures de B.
4. Quel instrument faut-il employer pour ce contrôle ?

**Solution**

1. **Comparateur A.** $\bar{x} = 12{,}016$ mm, $s \approx 0{,}0055$ mm, $u \approx 0{,}0024$ mm : intervalle de 12,0111 à 12,0209 mm. Il dépasse 12,02 mm : on ne peut pas déclarer la bague conforme.
2. **Conversion.** $x = 12 + U / 400$ : 12,0160 ; 12,0140 ; 12,0170 ; 12,0160 ; 12,0150 mm.
3. **Capteur B.** $\bar{x} = 12{,}0156$ mm, $s \approx 0{,}0011$ mm, $u \approx 0{,}0005$ mm : intervalle de 12,0146 à 12,0166 mm, dans la tolérance : bague conforme.
4. **Choix.** Le comparateur A, trop grossier pour une tolérance de ± 0,02 mm, laisse un doute ; le capteur B tranche.

**Décision : contrôler la bague avec le capteur inductif B ; avec le comparateur A, une pièce bonne serait mise en doute.**

::: demonstration

**Données.** Tolérance : 11,98 à 12,02 mm ; $N = 5$ mesures par instrument ; lectures de A en mm ; lectures de B en mV, avec $U = 400 \, (x - 12)$.

**On cherche.** Pour chaque instrument, l'intervalle $\bar{x} \pm 2u$ et la décision de conformité.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de chaque série, on en déduit $u = s / \sqrt{N}$, puis on compare l'intervalle à la tolérance.

**Étape 1, comparateur A.** Somme : 60,08 mm, donc $\bar{x} = 60{,}08 / 5 = 12{,}016$ mm. Écarts à la moyenne : +0,004 (trois fois) et −0,006 (deux fois). Écart type expérimental, avec $N - 1 = 4$ :

$$s = \sqrt{\frac{3 \times 0{,}004^2 + 2 \times 0{,}006^2}{4}} = \sqrt{0{,}00003} \approx 0{,}0055 \text{ mm}$$

$u = 0{,}0055 / \sqrt{5} \approx 0{,}00245$ mm et $2u \approx 0{,}0049$ mm. L'intervalle va de 12,0111 à 12,0209 mm : sa borne haute dépasse 12,02 mm.

**Étape 2, conversion de B.** On inverse la droite : $x = 12 + U / 400$, avec $U$ en mV. Par exemple, $6{,}4$ mV donnent $12 + 0{,}016 = 12{,}016$ mm.

**Étape 3, capteur B.** $\bar{x} = 60{,}078 / 5 = 12{,}0156$ mm. La calculatrice donne $s \approx 0{,}00114$ mm, donc $u \approx 0{,}00051$ mm et $2u \approx 0{,}0010$ mm. L'intervalle va de 12,0146 à 12,0166 mm : il tient entre 11,98 et 12,02 mm.

**Conclusion.** Les deux moyennes sont proches, mais seul l'instrument B est assez fidèle pour conclure : la bague est conforme.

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


probe_b_mm = [NOMINAL_MM + reading / PROBE_SENSITIVITY_MV_PER_MM for reading in PROBE_B_MV]
print("B en mm : " + " ; ".join(fr(x) for x in probe_b_mm))
low_limit, high_limit = NOMINAL_MM - TOLERANCE_MM, NOMINAL_MM + TOLERANCE_MM
for name, values in (("A", GAUGE_A_MM), ("B", probe_b_mm)):
    average = mean(values)
    spread = stdev(values)
    expanded = COVERAGE * spread / sqrt(len(values))
    low, high = average - expanded, average + expanded
    verdict = "conforme" if low_limit <= low and high <= high_limit else "doute : on ne peut pas conclure"
    print(f"{name} : moyenne {fr(average)} mm ; s = {fr(spread)} mm ; intervalle [{fr(low)} ; {fr(high)}] → {verdict}")
```

![Exercice 7 : tolérance de 11,98 à 12,02 mm ; intervalle de A de 12,0111 à 12,0209 mm, qui dépasse 12,02 mm ; intervalle de B de 12,0146 à 12,0166 mm, dans la tolérance](img/cap-bague-graphe.svg)

**Sur le graphe.**

- **La bande verte.** C'est la tolérance, de 11,98 à 12,02 mm.
- **Le segment orange.** L'intervalle de A, large, déborde au-dessus de 12,02 mm.
- **Interprétation.** Le segment bleu de B, étroit, tient dans la bande : un instrument plus fidèle réduit le doute et permet de conclure.

# Ce qu'il faut retenir

- Une chaîne de mesure traduit une grandeur physique en nombre : capteur, conditionneur, convertisseur, automate. Chaque étage ajoute une erreur.
- L'étalonnage donne une droite ; sa pente est la sensibilité.
  - $\boldsymbol{U = a \times x + b}$
- Un convertisseur de $n$ bits distingue $2^n$ valeurs : chaque bit de plus divise la résolution par 2.
  - $\boldsymbol{\text{résolution} = \dfrac{\text{étendue}}{2^n}}$
- Une mesure répétée se résume par sa moyenne et son incertitude-type.
  - $\boldsymbol{u = \dfrac{s}{\sqrt{N}}}$
- La résolution n'est pas la précision : on choisit un capteur dont la précision tient dans la tolérance.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la sensibilité | $a = \Delta U / \Delta x$ | Les formules, exercice 1 |
| Lire une grandeur | $x = (U - b) / a$ | Exemple travaillé, exercice 4 |
| Repérer un défaut de câblage | tension sous le zéro décalé du capteur | Exercice 4 |
| Calculer une résolution | étendue / $2^n$ | Exercice 2 |
| Choisir un nombre de bits | $q / a$ sous la résolution voulue | Exercice 5 |
| Résumer une série de mesures | moyenne et $u = s / \sqrt{N}$ | Exercices 3 et 7 |
| Vérifier une conformité | moyenne dans l'intervalle de tolérance | Exercice 3 |
| Déclarer conforme sans doute | $\bar{x} \pm 2u$ dans la tolérance | Exercice 7 |
| Choisir un capteur | intervalle de précision dans la tolérance | Exercice 6 |

# Ressources et liens

- [Vidéos : la chaîne de mesure et les capteurs (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+de+mesure+capteur+conditionneur)
- [Vidéos : incertitude-type de type A, lycée (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+A+%C3%A9cart-type+racine+de+N+lyc%C3%A9e)
- [Vidéos : étalonnage d'un capteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9talonnage+capteur+droite)
- [Vidéos : convertisseur analogique-numérique et résolution (YouTube)](https://www.youtube.com/results?search_query=convertisseur+analogique+num%C3%A9rique+r%C3%A9solution+bits)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
