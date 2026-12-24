---
id: Timmy-MAT-STA-LNOR-001
titre: Loi normale et échantillonnage
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F115, loi normale, échantillonnage, standardisation, tolérance]
metiers: [Qualité, Réglage machine, Méthodes]
ordre: 4
resume: Une machine bien réglée ne fait jamais deux pièces identiques, mais ses cotes dessinent une cloche : la loi normale. Ce cours apprend à prévoir la part de pièces conformes, puis à savoir pourquoi une moyenne de plusieurs pièces est plus sûre qu'une seule mesure.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md), [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [estimation et tests](estimation-tests-hypothese.md), [maîtrise statistique des procédés (MSP) et capabilité](msp-capabilite.md), [fiabilité](fiabilite.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (lois de probabilités, statistiques) ; repère : fiche F115 (loi binomiale, loi normale ; échantillonnage) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- calculer la part de pièces comprise entre deux cotes, avec les repères ou en standardisant (exercices 1 et 2) ;
- prévoir comment varie la moyenne de plusieurs pièces, et choisir combien en mesurer (exercices 3 et 5) ;
- trouver l'écart type qu'une machine ne doit pas dépasser (exercice 4) ;
- chiffrer un décalage de réglage (exercice 6) ;
- choisir le réglage qui coûte le moins cher (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La cloche des cotes usinées

<!-- zone-niveau cloche-des-cotes : Première → BAC+1 -->
::: niveau Première
Une machine bien réglée ne donne pas deux fois la même cote. On mesure des centaines de pièces et on range les cotes en classes de même largeur : l'histogramme des effectifs a la forme d'une **cloche**. Beaucoup de pièces sont près du réglage, de moins en moins en s'éloignant, presque aucune très loin.

Cette forme vient de nombreuses petites causes qui s'ajoutent : vibrations, température, petites différences de matière. Le modèle de cette cloche s'appelle la **loi normale** ; on l'étudie en première année d'études supérieures (BUT).
:::

::: niveau Terminale
Une machine bien réglée ne donne pas deux fois la même cote. L'histogramme de centaines de cotes a la forme d'une **cloche** : beaucoup de pièces près du réglage, presque aucune très loin.

L'écart au réglage est une **somme de variables aléatoires** indépendantes : vibrations, température, différences de matière, jeu des glissières. Quand ces causes sont nombreuses et qu'aucune ne domine, la somme est proche d'une même cloche, la **loi normale**. Cette loi n'est pas au programme de terminale : elle est étudiée en BUT.
:::

::: niveau BAC+1
Une machine bien réglée ne donne pas deux fois la même cote. On mesure des centaines de pièces et on trace leur histogramme :

- **Forme.** Une cloche : beaucoup de pièces près du réglage, de moins en moins en s'éloignant, presque aucune très loin.
- **Cause.** La variation est la somme de nombreuses petites causes indépendantes, dont aucune ne domine : vibrations, température, différences de matière, jeu des glissières.
- **Condition.** Le réglage ne bouge pas : le processus est **stable**. L'usure d'un outil, elle, pousse toujours dans le même sens. La cloche glisse alors avec le temps.
- **Nom.** C'est la **loi normale**, ou « courbe de Gauss ».
:::

**Programme.** La loi normale n'est plus au programme de la spécialité mathématiques de terminale générale (programme de 2019). Elle s'étudie en première année de BUT. Ce cours s'appuie sur la loi binomiale et l'intégrale, vues au lycée.

::: facile
Une machine fait des pièces un peu différentes.
On dessine les mesures de beaucoup de pièces.
Le dessin a la forme d'une **cloche**.
Beaucoup de pièces sont près du réglage.
Cette loi s'appelle la **loi normale**.
:::

## Deux paramètres : μ et σ

<!-- zone-niveau deux-parametres : Première → BAC+1 -->
::: niveau Première
La cloche est décrite par deux nombres, ceux d'une variable aléatoire :

- **L'espérance $\mu$** (lettre grecque « mu ») place le sommet : c'est le réglage de la machine.
- **L'écart type $\sigma$** (« sigma »), racine carrée de la variance, règle la largeur : c'est la dispersion, comme dans le cours sur l'[écart type](ecart-type-dispersion.md).

Quels que soient $\mu$ et $\sigma$, environ 68 % des pièces sont à moins d'un $\sigma$ du réglage, 95 % à moins de $2\sigma$ et 99,7 % à moins de $3\sigma$.
:::

::: niveau Terminale
La cloche est décrite par deux nombres. L'**espérance** $\mu$ de la cote place le sommet : c'est le réglage. Son **écart type** $\sigma$ règle la largeur : c'est la dispersion, comme dans le cours sur l'[écart type](ecart-type-dispersion.md).

L'inégalité de Bienaymé-Tchebychev garantit pour toute loi au moins 75 % des pièces à moins de $2\sigma$ du réglage. Pour la cloche, c'est bien plus : environ 68 % à moins d'un $\sigma$, 95 % à moins de $2\sigma$, 99,7 % à moins de $3\sigma$.
:::

::: niveau BAC+1
La cloche est entièrement décrite par deux nombres :

- **Moyenne $\mu$** (« mu »), ou espérance. Elle place le sommet : c'est le réglage de la machine.
- **Écart type $\sigma$** (« sigma »). Il règle la largeur : c'est la dispersion naturelle du processus, comme dans le cours sur l'[écart type](ecart-type-dispersion.md).
- **Proportions.** Quels que soient $\mu$ et $\sigma$ : environ 68 % des pièces à moins d'un $\sigma$ du réglage, 95 % à moins de $2\sigma$, 99,7 % à moins de $3\sigma$.
:::

::: facile
La cloche dépend de 2 nombres.
La **moyenne** $\mu$ place le sommet.
L'**écart type** $\sigma$ donne la largeur.
Presque toutes les pièces sont entre $\mu - 3\sigma$ et $\mu + 3\sigma$.
:::

## Une probabilité est une aire

<!-- zone-niveau probabilite-aire : Première → BAC+1 -->
::: niveau Première
Une variable aléatoire vue en Première prend un nombre fini de valeurs, comme le nombre de pièces défectueuses. La cote, elle, peut prendre n'importe quelle valeur d'un intervalle : elle est **continue**.

Dessinons un histogramme où l'aire de chaque rectangle est la proportion de pièces de sa classe : l'aire totale vaut 1. En resserrant les classes, les rectangles épousent une courbe : la probabilité d'être entre deux valeurs devient l'**aire** sous la courbe.
:::

::: niveau Terminale
La cote est une grandeur **continue** : elle peut prendre n'importe quelle valeur, pas seulement des entiers comme le nombre de défectueuses de la [loi binomiale](probabilites-conditionnelles-binomiale.md).

La probabilité qu'elle tombe entre deux valeurs $a$ et $b$ est l'**aire** sous la courbe entre $a$ et $b$, c'est-à-dire une **intégrale** de $a$ à $b$, comme en terminale. L'aire totale sous la courbe vaut 1.
:::

::: niveau BAC+1
La cote est une grandeur **continue** : elle peut prendre n'importe quelle valeur, pas seulement des entiers comme le nombre de défectueuses de la [loi binomiale](probabilites-conditionnelles-binomiale.md). La probabilité qu'elle tombe entre deux valeurs est l'**aire** sous la courbe entre ces deux valeurs. L'aire totale vaut 1.

Une valeur seule a une aire nulle : $P(X = a) = 0$. On peut donc écrire $<$ ou $\leq$ sans changer la probabilité.
:::

::: facile
Une mesure peut prendre beaucoup de valeurs.
On cherche la probabilité d'être entre 2 valeurs.
Cette probabilité est une **aire** sous la cloche.
:::

## La moyenne d'un échantillon varie moins qu'une pièce

<!-- zone-niveau moyenne-echantillon : Première → BAC+1 -->
::: niveau Première
On prélève 4 pièces au hasard et on fait leur moyenne. Les écarts se compensent en partie : une pièce trop longue est souvent rattrapée par une pièce trop courte.

Cette moyenne reste centrée sur $\mu$, mais son écart type est deux fois plus petit que celui d'une pièce ; pour 16 pièces, quatre fois plus petit. C'est pour cela qu'on surveille une machine par des **moyennes d'échantillons**.
:::

::: niveau Terminale
Prélevons 4 pièces de cotes $X_1, \dots, X_4$ indépendantes, d'espérance $\mu$ et d'écart type $\sigma$. Leur moyenne $M_4$ a pour espérance $\mu$ et, par additivité de la variance, pour variance $\frac{\sigma^2}{4}$ : son écart type vaut $\frac{\sigma}{2}$.

La moyenne varie donc deux fois moins qu'une pièce ; pour 16 pièces, quatre fois moins ($\frac{\sigma}{4}$). C'est la concentration de la moyenne vue en terminale : on surveille une machine par des **moyennes d'échantillons**.
:::

::: niveau BAC+1
On prélève 4 pièces indépendantes et on fait leur moyenne. Les écarts des pièces se compensent en partie. Cette moyenne varie autour de $\mu$, mais deux fois moins qu'une pièce isolée ; pour 16 pièces, quatre fois moins. C'est pour cela qu'on surveille une machine par des **moyennes d'échantillons**.
:::

```mermaid
flowchart TB
    C["Cotes d'un<br/>processus stable"] --> N["Cloche N(μ ; σ²)"]
    N --> A["Probabilité<br/>= aire"]
    N --> Z["Standardiser :<br/>Z = (X − μ)/σ"]
    Z --> R["Repères : 68 %,<br/>95 %, 99,7 %"]
    N --> M["Moyenne de n pièces :<br/>σ/√n"]
```

> **À retenir** : $\mu$ dit **où** la machine est réglée, $\sigma$ dit **à quel point** elle varie. Les repères $\pm\sigma$, $\pm 2\sigma$, $\pm 3\sigma$ (68 %, 95 %, 99,7 %) sont à connaître par cœur.

::: facile
On prend 4 pièces et on fait leur moyenne.
Les écarts des pièces se compensent un peu.
La moyenne de 4 pièces varie 2 fois moins qu'une pièce.
Plus on prend de pièces, plus la moyenne est stable.
:::

# Les formules

## La loi normale et ses repères

On note $X \sim \mathcal{N}(\mu \,; \sigma^2)$ : la cote $X$ suit la loi normale de moyenne $\mu$ et d'écart type $\sigma$. Le second nombre est la **variance**, $\sigma^2$. Sa courbe, la **densité**, a pour équation

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}$$

et une probabilité est une aire sous cette courbe :

$$P(a \leq X \leq b) = \int_a^b f(x)\,dx$$

- $\mu$ : la moyenne, dans l'unité de la cote ;
- $\sigma$ : l'écart type, strictement positif, dans la même unité ;
- $f(x)$ : la hauteur de la courbe. Pour une cote en millimètres, elle s'exprime en mm⁻¹ : ce n'est pas une probabilité.

Les trois repères :

$$P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}683$$

$$P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}954$$

$$P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}997$$

**Ce que cela représente.**

- **Données.** La cloche et trois bandes emboîtées, de largeurs $\pm\sigma$, $\pm 2\sigma$ et $\pm 3\sigma$.
- **Méthode.** L'aire de chaque bande est une probabilité, et l'aire totale vaut $P(X \in \mathbb{R}) = 1$.
- **Résultat.** On lit les trois aires :

  $$P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}6827$$

  $$P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}9545$$

  $$P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}9973$$

- **Interprétation.** Il ne reste que ≈ 0,27 % des pièces au-delà de $\pm 3\sigma$, partagé entre les deux queues.

![La courbe en cloche avec trois bandes emboîtées autour de μ : de μ − σ à μ + σ, ≈ 68,27 % de l'aire ; de μ − 2σ à μ + 2σ, ≈ 95,45 % ; de μ − 3σ à μ + 3σ, ≈ 99,73 %](img/norm-cloche.svg)

**Un arrondi à connaître.** Le deuxième repère vaut 0,954 499 7, un peu moins que 0,9545. À trois décimales, on écrit donc 0,954, et non 0,955.

::: demonstration Les repères sont les mêmes pour toutes les cloches

**Données.** $X \sim \mathcal{N}(\mu \,; \sigma^2)$, de densité $f$ ; un nombre $k > 0$.

**On cherche.** À montrer que $P(\mu - k\sigma \leq X \leq \mu + k\sigma)$ ne dépend ni de $\mu$ ni de $\sigma$.

**Raisonnement.** Démonstration directe : on change de variable dans l'intégrale de la densité.

**Outil (BAC+1).** Le changement de variable dans une intégrale : on remplace $x$, $dx$ et les bornes.

**Étape unique, compter en écarts types.** On pose $t = \frac{x - \mu}{\sigma}$.

:::: calcul L'aire entre deux bornes symétriques
- [3] La probabilité est l'aire sous la densité :

  $$P(\mu - k\sigma \leq X \leq \mu + k\sigma) = \int_{\mu - k\sigma}^{\mu + k\sigma} \frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}dx$$

- [4] On a $x = \mu + \sigma t$, donc $dx = \sigma\,dt$. Les bornes deviennent $-k$ et $k$, et $\sigma$ se simplifie :

  $$P(\mu - k\sigma \leq X \leq \mu + k\sigma) = \int_{-k}^{k} \frac{1}{\sqrt{2\pi}}\,e^{-\frac{t^2}{2}}dt$$

- [1] La fonction $t \mapsto e^{-t^2/2}$ est paire, donc les deux moitiés ont la même aire :

  $$P(\mu - k\sigma \leq X \leq \mu + k\sigma) = \frac{2}{\sqrt{2\pi}}\int_0^k e^{-\frac{t^2}{2}}dt$$

::::

**Conclusion.** Le résultat ne contient plus que $k$ : c'est un nombre sans unité, le même pour toutes les machines. Cette intégrale n'a pas d'expression simple ; un calcul numérique donne les trois repères pour $k$ égal à 1, 2 et 3.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « La loi normale »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## La standardisation

Toute loi normale se ramène à la loi normale **centrée réduite** $\mathcal{N}(0 \,; 1)$ :

$$Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0 \,; 1)$$

$$P(X \leq a) = P\left(Z \leq \frac{a - \mu}{\sigma}\right)$$

$Z$ mesure l'écart à la moyenne **en nombre d'écarts types**. Les probabilités de $Z$ se lisent dans une table, sur une calculatrice ou avec Python.

On note $\Phi(z) = P(Z \leq z)$ (lettre grecque « phi ») l'aire à gauche de $z$ : c'est la **fonction de répartition** de $Z$. La table ne donne que les $z$ positifs. Pour les autres, la symétrie de la cloche suffit :

$$\Phi(-z) = 1 - \Phi(z)$$

| $z$ | 0 | 1 | 1,5 | 1,96 | 2 | 2,326 | 2,576 | 3 |
|---|---|---|---|---|---|---|---|---|
| $\Phi(z)$ | 0,5 | 0,8413 | 0,9332 | 0,975 | 0,9772 | 0,99 | 0,995 | 0,99865 |

- **Lire de haut en bas.** On connaît la limite, on cherche la part de pièces à sa gauche.
- **Lire de bas en haut.** On connaît la part voulue, on cherche la limite : 99 % des pièces sont sous $\mu + 2{,}326\,\sigma$.
- **Au tableur.** Sans standardiser : `=LOI.NORMALE.N(x;μ;σ;VRAI)` donne $P(X \leq x)$, et `=LOI.NORMALE.INVERSE.N(p;μ;σ)` donne la limite. Le troisième nombre est l'écart type, pas la variance.

**Ce que cela représente.**

- **Données.** La cote $X \sim \mathcal{N}(25 \,; 0{,}01^2)$ et la valeur 25,015 (trait rouge).
- **Méthode.** On compte en nombre d'écarts types :

  $$z = \frac{25{,}015 - 25}{0{,}01} = 1{,}5$$

- **Résultat.** L'aire bleue à gauche du trait est la même sur les deux dessins : $P(X \leq 25{,}015) = P(Z \leq 1{,}5) \approx 0{,}9332$.
- **Interprétation.** Les deux courbes ont la même forme ; seule l'échelle de l'axe change. Une seule table suffit donc pour toutes les cloches.

![1. La cloche de X ~ N(25 ; 0,01²) en mm, aire à gauche de 25,015. 2. La cloche de Z ~ N(0 ; 1), aire à gauche de 1,5 ; les deux aires valent ≈ 0,9332](img/norm-standard.svg)

::: demonstration Centrer et réduire

**Données.** $X \sim \mathcal{N}(\mu \,; \sigma^2)$, avec $\sigma > 0$, et $Z = \frac{X - \mu}{\sigma}$.

**On cherche.** La loi de $Z$, puis l'égalité entre $P(X \leq a)$ et une probabilité de $Z$.

**Raisonnement.** Démonstration directe : on calcule $P(Z \leq z)$, puis on reconnaît une densité.

**Étape 1, la loi de $Z$.** Comme $\sigma$ est positif, $Z \leq z$ équivaut à $X \leq \mu + \sigma z$.

:::: calcul La fonction de répartition de Z
- [3] On écrit l'aire sous la densité de $X$ :

  $$P(Z \leq z) = \int_{-\infty}^{\mu + \sigma z} \frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}dx$$

- [4] On pose $t = \frac{x - \mu}{\sigma}$, donc $dx = \sigma\,dt$. La borne haute devient $z$ :

  $$\frac{(\mu + \sigma z) - \mu}{\sigma} = z$$

- [1] On remplace, et $\sigma$ se simplifie :

  $$P(Z \leq z) = \int_{-\infty}^{z} \frac{1}{\sqrt{2\pi}}\,e^{-\frac{t^2}{2}}dt$$

::::

La fonction sous l'intégrale est la densité pour $\mu = 0$ et $\sigma = 1$. Donc $Z \sim \mathcal{N}(0 \,; 1)$.

**Étape 2, une probabilité de $X$.** On retranche $\mu$ puis on divise par $\sigma$, positif : l'ordre est conservé. Les deux événements sont les mêmes :

$$P(X \leq a) = P\left(\frac{X - \mu}{\sigma} \leq \frac{a - \mu}{\sigma}\right) = P\left(Z \leq \frac{a - \mu}{\sigma}\right)$$

**Conclusion.** Une seule table, celle de $\mathcal{N}(0 \,; 1)$, suffit pour toutes les lois normales. $Z$ est sans unité : les millimètres de $X - \mu$ se simplifient avec ceux de $\sigma$.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, parties « Variance d'une variable aléatoire » et « La loi normale »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Approfondissement : d'où vient la cloche (la binomiale quand n est grand)

On compte les pièces défectueuses parmi $n$ pièces indépendantes, chacune défectueuse avec la probabilité $p$. Quand $n$ est grand, la loi binomiale $\mathcal{B}(n \,; p)$ est proche de la loi normale de même moyenne et de même écart type :

$$\mu = np \qquad \sigma = \sqrt{np(1-p)}$$

**Quand s'en servir ?** Un nombre de pièces est compris entre 0 et $n$. La cloche doit donc tenir presque entière entre ces deux valeurs : on vérifie que $\mu - 3\sigma \geq 0$ et $\mu + 3\sigma \leq n$. Un $p$ très petit ne convient pas, même avec 100 pièces.

**Ce que cela représente.**

- **Données.** Les bâtons de $\mathcal{B}(100 \,; 0{,}2)$ et la cloche orange $\mathcal{N}(20 \,; 4^2)$.
- **Méthode.** Mêmes paramètres : $\mu = 100 \times 0{,}2 = 20$ et $\sigma = \sqrt{100 \times 0{,}2 \times 0{,}8} = 4$. La cloche tient entre $20 - 12 = 8$ et $20 + 12 = 32$ pièces.
- **Résultat.** En $k = 20$, le bâton vaut $\approx 0{,}0993$ et la hauteur de la cloche $\approx 0{,}0997$. Un bâton a une largeur de 1 : son aire, une probabilité, est égale à sa hauteur.
- **Interprétation.** La cloche passe presque au sommet de chaque bâton : pour $n$ grand, on peut calculer avec la loi normale.

![Les bâtons de la loi B(100 ; 0,2), de k = 4 à 36, et la cloche N(20 ; 4²) qui passe par leurs sommets ; en 20, bâton ≈ 0,0993 et cloche ≈ 0,0997](img/norm-binomiale.svg)

::: demonstration La cloche qui approche la loi binomiale

**Données.** $S = X_1 + X_2 + \cdots + X_n$, où les $X_i$ sont indépendantes et valent 1 avec la probabilité $p$, 0 sinon ; $S \sim \mathcal{B}(n \,; p)$.

**On cherche.** La moyenne et l'écart type de $S$, puis la loi normale qui l'approche.

**Raisonnement.** Démonstration directe : on calcule la moyenne et la variance d'une somme, puis on applique le théorème central limite.

**Étape 1, la moyenne et l'écart type.** On part d'une épreuve, puis on additionne.

:::: calcul La moyenne et l'écart type de la somme
- [3] La moyenne de $X_i$ vaut $p$. Son carré est égal à $X_i$, de moyenne $p$. La variance est la moyenne du carré, moins le carré de la moyenne :

  $$V(X_i) = p - p^2 = p(1 - p)$$

- [4] Les variances s'additionnent, car les $X_i$ sont indépendantes :

  $$V(S) = n\,p(1 - p)$$

- [1] Les moyennes s'additionnent aussi ; l'écart type est la racine carrée de la variance :

  $$\mu = n\,p \qquad \sigma = \sqrt{n\,p(1 - p)}$$

::::

**Étape 2, la forme de la cloche.** Le théorème central limite est admis ici. Il dit que la somme de $n$ variables indépendantes de même loi, une fois centrée et réduite, a une loi qui se rapproche de $\mathcal{N}(0 \,; 1)$ :

$$P\left(\frac{S - n\,p}{\sqrt{n\,p(1 - p)}} \leq z\right) \longrightarrow P(Z \leq z) \quad \text{quand } n \to +\infty$$

**Conclusion.** Pour $n$ grand, la loi binomiale se calcule avec la cloche de même moyenne et de même écart type. Les deux paramètres se lisent en nombre de pièces.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, parties « Indépendance de variables aléatoires » (variance d'une somme) et « Intervalles de confiance » (théorème central limite)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## L'échantillonnage

La moyenne $\bar{X}$ (« X barre ») de $n$ pièces indépendantes d'un processus $\mathcal{N}(\mu \,; \sigma^2)$ suit la loi

$$\bar{X} \sim \mathcal{N}\left(\mu \,;\, \frac{\sigma^2}{n}\right)$$

donc son écart type est

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

**Conditions.** Les pièces sont prélevées au hasard, sans que le réglage bouge. Si la cote d'une pièce ne suit pas une loi normale, $\sigma / \sqrt{n}$ reste juste. La forme en cloche n'est alors qu'approchée, et elle s'améliore quand $n$ augmente : c'est le **théorème central limite**.

**Ce que cela représente.**

- **Données.** Trois cloches de même centre 20,00 mm : une pièce ($\sigma = 0{,}02$ mm), la moyenne de 4 pièces, la moyenne de 16 pièces.
- **Méthode.** L'écart type de la moyenne de $n$ pièces est $\sigma / \sqrt{n}$ :

  $$\frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm} \qquad \frac{0{,}02}{\sqrt{16}} = 0{,}005 \text{ mm}$$

- **Résultat.** Chaque aire vaut $1$ : si l'écart type est divisé par $2$, la hauteur est multipliée par $2$, soit environ $20 \to 40 \to 80$.
- **Interprétation.** Une moyenne de plusieurs pièces varie beaucoup moins qu'une pièce seule.

![Trois cloches centrées en 20,00 mm : une pièce (σ = 0,02, hauteur ≈ 20), moyenne de 4 pièces (σ = 0,01, hauteur ≈ 40), moyenne de 16 pièces (σ = 0,005, hauteur ≈ 80)](img/norm-moyennes.svg)

::: demonstration La moyenne de n pièces varie moins qu'une pièce

**Données.** $n$ pièces indépendantes $X_1, \ldots, X_n$, toutes de loi $\mathcal{N}(\mu \,; \sigma^2)$ ; leur moyenne $\bar{X}$.

**On cherche.** La loi de $\bar{X}$.

**Raisonnement.** Démonstration directe : on calcule l'espérance et la variance d'une somme, puis on divise par $n$.

**Étape 1, l'espérance.** L'espérance d'une somme est la somme des espérances :

$$E(\bar{X}) = \frac{E(X_1) + \cdots + E(X_n)}{n} = \frac{n\,\mu}{n} = \mu$$

**Étape 2, la variance.** Les pièces sont indépendantes, donc les variances s'additionnent. Diviser une variable par $n$ divise sa variance par $n^2$ :

$$V(\bar{X}) = \frac{V(X_1) + \cdots + V(X_n)}{n^2} = \frac{n\,\sigma^2}{n^2} = \frac{\sigma^2}{n}$$

**Étape 3, l'écart type.** On prend la racine carrée :

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

**Étape 4, la forme de la loi.** Une somme de variables normales indépendantes est encore une variable normale ; ce résultat est admis. $\bar{X}$ est donc normale, avec la moyenne et la variance trouvées.

**Conclusion.** $\bar{X} \sim \mathcal{N}\left(\mu \,; \frac{\sigma^2}{n}\right)$. La moyenne reste centrée sur $\mu$, et son écart type, dans l'unité de la cote, est divisé par $\sqrt{n}$.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, parties « Loi faible des grands nombres » et « La loi normale » (somme de variables normales)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Tableau des symboles

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $X$ | la grandeur mesurée sur une pièce | un diamètre, en mm |
| $\mu$ | moyenne du processus | le réglage de la machine |
| $\sigma$ | écart type du processus | la dispersion naturelle |
| $f(x)$ | densité (hauteur de la cloche) | pas une probabilité : seule l'aire en est une |
| $Z$ | écart à $\mu$ en nombre de $\sigma$ | $Z = 3$ : à $3\sigma$ au-dessus du réglage |
| $\Phi(z)$ | probabilité que $Z$ soit inférieur ou égal à $z$ | part des pièces sous une limite |
| $\bar{X}$ | moyenne d'un échantillon de $n$ pièces | point d'une carte de contrôle |
| $\sigma / \sqrt{n}$ | écart type de $\bar{X}$ | les limites de la carte sont à 3 fois ce nombre |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Binomiale :<br/>compter"] --> N["Loi normale :<br/>mesurer"]
    D["Écart type σ<br/>(statistiques)"] --> N
    N --> E["Estimation, tests<br/>(BUT)"]
    N --> M["Cartes de contrôle,<br/>capabilité (BUT)"]
    N --> F["Fiabilité<br/>(BUT)"]
```

La [binomiale](probabilites-conditionnelles-binomiale.md) **comptait** des défectueuses ; la loi normale **mesure** une cote. Le pont entre les deux est la cloche que dessinent les bâtons quand $n$ est grand.

- **Statistiques.** L'[écart type](ecart-type-dispersion.md) d'une série devient le paramètre $\sigma$.
- **Estimation.** [L'estimation](estimation-tests-hypothese.md) utilise $\sigma/\sqrt{n}$ pour encadrer le réglage d'une machine.
- **MSP.** La maîtrise statistique des procédés ([MSP](msp-capabilite.md)) place les limites de ses cartes à $\mu \pm 3\sigma/\sqrt{n}$ et compare $6\sigma$ à la tolérance. Ces cartes signalent aussi une machine qui dérive, dont les cotes ne suivent plus une cloche fixe.

# Exemple travaillé

**Une cote usinée suit $X \sim \mathcal{N}(25{,}00 \,; 0{,}01^2)$, en mm. La tolérance est de 24,97 à 25,03 mm. Quelle proportion de pièces est conforme ? Combien de pièces hors tolérance sur 10 000 ?**

**Étape 1, placer les limites en nombre d'écarts types.**

$$z_{\text{haut}} = \frac{25{,}03 - 25{,}00}{0{,}01} = 3 \qquad z_{\text{bas}} = \frac{24{,}97 - 25{,}00}{0{,}01} = -3$$

**Étape 2, lire la probabilité.** Les limites sont à $\pm 3\sigma$ :

$$P(24{,}97 \leq X \leq 25{,}03) = P(-3 \leq Z \leq 3) \approx 0{,}9973$$

**Étape 3, les pièces hors tolérance.** Il reste $1 - 0{,}9973 = 0{,}0027$, soit 0,135 % de chaque côté. Sur 10 000 pièces :

$$10\,000 \times 0{,}0027 = 27 \text{ pièces hors tolérance}$$

**Étape 4, interpréter.** Une machine centrée dont la dispersion $\pm 3\sigma$ remplit exactement la tolérance produit encore, en moyenne, 27 pièces hors tolérance sur 10 000. Il ne reste aucune marge : le moindre décalage du réglage en ajoute. Le cours sur la [MSP](msp-capabilite.md) mesure cette marge avec la **capabilité**.

```python run
from statistics import NormalDist
X = NormalDist(mu=25.00, sigma=0.01)
p_ok = X.cdf(25.03) - X.cdf(24.97)
print(f"conformes : {p_ok:.4%}".replace(".", ","))
print(f"hors tolérance sur 10 000 : {10000 * (1 - p_ok):.0f}")
```

![1. La cloche N(25 ; 0,01²) entre 24,955 et 25,045 mm, aire verte de ≈ 99,73 % entre les limites 24,97 et 25,03 (μ ± 3σ). 2. Zoom sur la queue droite de 25,025 à 25,045 : l'aire rouge au-delà de 25,03 vaut ≈ 0,135 %](img/norm-graphe-ex.svg)

**Sur le graphe.**

- **Aire verte.** Entre les deux traits rouges : les pièces conformes, ≈ 99,73 %.
- **Zoom.** Les queues sont invisibles à l'échelle normale ; le zoom agrandit la queue droite (densité jusqu'à 2 au lieu de 40).
- **Interprétation.** L'aire rouge apparaît alors : ≈ 0,135 % des pièces au-dessus de 25,03.

# Pièges classiques

> **Piège classique** : oublier de standardiser.
>
> - **Copie fautive.** « $X \sim \mathcal{N}(100 \,; 4^2)$. Je cherche 104 dans la table : elle s'arrête avant, donc $P(X \leq 104) = 1$. »
> - **Diagnostic.** La table est celle de $Z$, pas celle de $X$.
> - **Correction.** On calcule d'abord $z = (104 - 100)/4 = 1$. La table donne $P(X \leq 104) \approx 0{,}841$.

> **Piège n°2** : garder $\sigma$ pour une moyenne.
>
> - **Copie fautive.** « $\sigma = 0{,}02$ mm, donc les moyennes de 4 pièces restent dans $\mu \pm 0{,}06$ mm. »
> - **Diagnostic.** $\sigma$ est la dispersion **des pièces**. Celle de la moyenne est $\sigma/\sqrt{n}$.
> - **Correction.** $3 \times 0{,}02/\sqrt{4} = 0{,}03$ : les limites de la carte sont $\mu \pm 0{,}03$ mm.

> **Piège n°3** : lire la hauteur de la courbe comme une probabilité.
>
> - **Copie fautive.** « Au sommet, la courbe vaut 40, donc la probabilité d'obtenir 25,00 mm est 40. »
> - **Diagnostic.** Une probabilité ne dépasse jamais 1. La hauteur est une densité, en mm⁻¹.
> - **Correction.** Seule l'**aire** est une probabilité. Entre 24,99 et 25,01 mm, avec $\sigma = 0{,}01$ mm, elle vaut environ 0,683.

> **Piège n°4** : prendre la variance pour l'écart type.
>
> - **Copie fautive.** « $X \sim \mathcal{N}(20 \,; 0{,}0004)$, donc $\sigma = 0{,}0004$ mm. »
> - **Diagnostic.** Dans ce cours, le second nombre est la **variance**, en mm². Certains logiciels et certains livres y mettent l'écart type : on lit leur notice.
> - **Correction.** $\sigma = \sqrt{0{,}0004} = 0{,}02$ mm. L'écriture $\mathcal{N}(20 \,; 0{,}02^2)$ évite l'erreur.

> **Piège n°5** : croire que 4 fois plus de mesures donnent 4 fois plus de précision.
>
> - **Copie fautive.** « Avec 4 pièces, l'écart type de la moyenne est 0,01 mm. Avec 16 pièces, il sera de 0,0025 mm. »
> - **Diagnostic.** On divise par $\sqrt{n}$, pas par $n$.
> - **Correction.** 4 fois plus de pièces : 2 fois mieux, donc 0,005 mm. Pour 10 fois mieux, il faut 100 fois plus de pièces.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le poids des sachets de vis

**Difficulté : 1/5**

**Énoncé.** Une ensacheuse remplit des sachets de vis. La masse $X$ d'un sachet, en grammes, suit la loi normale $\mathcal{N}(500 \,; 4^2)$.

1. Quelle proportion de sachets pèse entre 492 g et 508 g ?
2. Quelle proportion de sachets pèse plus de 512 g ?

**Solution**

1. **Entre 492 et 508 g.** Ce sont les bornes $500 \pm 2 \times 4$, soit $\mu \pm 2\sigma$ : environ 95,4 % des sachets.
2. **Plus de 512 g.** $512 = 500 + 3 \times 4 = \mu + 3\sigma$. Il reste $1 - 0{,}9973 = 0{,}0027$ hors de $\mu \pm 3\sigma$, partagé entre les deux queues : 0,00135, soit 0,135 % des sachets.

::: demonstration

**Données.** $X \sim \mathcal{N}(500 \,; 4^2)$, en grammes.

**On cherche.** $P(492 \leq X \leq 508)$ et $P(X > 512)$.

**Raisonnement.** Démonstration directe : on écrit les bornes en nombre d'écarts types, puis on utilise les repères de la loi normale et sa symétrie.

**Étape 1, compter en écarts types.** Une borne $a$ devient :

$$z = \frac{a - \mu}{\sigma}$$

**Étape 2, une queue de la cloche.** La cloche est symétrique : les deux queues au-delà de $\pm z$ ont la même aire. Ensemble, elles complètent la partie centrale à 1 :

$$P(Z > z) = \frac{1 - P(-z \leq Z \leq z)}{2}$$

**Étape 3, les bornes en nombres.** Pour 492, 508 et 512 g :

$$\frac{492 - 500}{4} = -2 \qquad \frac{508 - 500}{4} = 2 \qquad \frac{512 - 500}{4} = 3$$

**Étape 4, entre 492 et 508 g.** C'est le repère à deux écarts types : la probabilité vaut environ 0,954.

**Étape 5, plus de 512 g.** On part du repère à trois écarts types, environ 0,9973 :

$$\frac{1 - 0{,}9973}{2} = 0{,}00135$$

**Conclusion.** Environ 95,4 % des sachets pèsent entre 492 et 508 g, et environ 0,135 % pèsent plus de 512 g.

:::

```python run
from statistics import NormalDist

MEAN, SD = 500, 4  # g
mass = NormalDist(MEAN, SD)


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

print(f"P(492 ≤ X ≤ 508) ≈ {fr(mass.cdf(508) - mass.cdf(492))}")
print(f"P(X > 512) ≈ {fr(1 - mass.cdf(512), 5)}")
```

![Exercice 1 : masse X d'un sachet, loi normale de moyenne 500 g et d'écart type 4 g ; l'aire bleue, de 492 à 508 g (μ ± 2σ), vaut ≈ 0,954 ; au-delà de 512 g (μ + 3σ), l'aire orange vaut ≈ 0,00135](img/norm-sachets.svg)

**Sur le graphe.**

- **Aire bleue.** La bande de $\mu - 2\sigma$ à $\mu + 2\sigma$ porte environ 95,4 % de l'aire totale.
- **Queue orange.** Au-delà de 512 g, l'aire est si fine qu'on la devine à peine : 13 à 14 sachets sur 10 000.
- **Interprétation.** Il suffit de compter en écarts types pour lire ces proportions, sans table.

## Exercice 2 — Standardiser et lire

**Difficulté : 2/5**

**Énoncé.** Une grandeur $X$ suit la loi $\mathcal{N}(100 \,; 4^2)$. Calculer $P(X \leq 108)$ et $P(96 \leq X \leq 104)$.

**Solution**

1. **$P(X \leq 108)$.**

   $$z = \frac{108 - 100}{4} = 2$$

   $$P(X \leq 108) = P(Z \leq 2) \approx 0{,}977$$

2. **$P(96 \leq X \leq 104)$.** Les bornes sont à

   $$z = \frac{96 - 100}{4} = -1$$

   et

   $$z = \frac{104 - 100}{4} = 1$$

   c'est la bande $\pm\sigma$.

   $$P(96 \leq X \leq 104) = P(-1 \leq Z \leq 1) \approx 0{,}683$$

::: demonstration

**Données.** $X \sim \mathcal{N}(100 \,; 4^2)$ ; on note $\Phi(z) = P(Z \leq z)$ pour $Z \sim \mathcal{N}(0 \,; 1)$.

**On cherche.** $P(X \leq 108)$ et $P(96 \leq X \leq 104)$.

**Raisonnement.** Démonstration directe : on centre et on réduit, puis la symétrie de la loi normale centrée réduite donne l'intervalle.

**Étape 1, une seule borne.** On standardise la borne $a$ :

$$P(X \leq a) = \Phi\left(\frac{a - \mu}{\sigma}\right)$$

**Étape 2, un intervalle centré.** On cherche l'aire entre $-z$ et $z$.

:::: calcul L'aire entre deux bornes symétriques
- [3] C'est une différence de deux aires à gauche :

  $$P(-z \leq Z \leq z) = \Phi(z) - \Phi(-z)$$

- [4] Par symétrie de la cloche, l'aire à gauche de $-z$ est égale à l'aire à droite de $z$ :

  $$\Phi(-z) = 1 - \Phi(z)$$

- [1] On remplace et on réduit :

  $$P(-z \leq Z \leq z) = 2\,\Phi(z) - 1$$

::::

**Étape 3, la première probabilité en nombres.** On standardise 108 :

$$\frac{108 - 100}{4} = 2$$

La table donne $\Phi(2) \approx 0{,}977$.

**Étape 4, l'intervalle en nombres.** Les bornes 96 et 104 sont à $-1$ et $1$ écart type. La table donne $\Phi(1) \approx 0{,}8413$ :

$$2 \times 0{,}8413 - 1 \approx 0{,}683$$

**Conclusion.** $P(X \leq 108) \approx 0{,}977$ et $P(96 \leq X \leq 104) \approx 0{,}683$.

:::

```python run
from statistics import NormalDist
X = NormalDist(100, 4)
print(f"P(X ≤ 108) = {round(X.cdf(108), 3)}".replace(".", ","))
central = X.cdf(104) - X.cdf(96)
print(f"P(96 ≤ X ≤ 104) = {round(central, 3)}".replace(".", ","))
```

![1. Cloche N(100 ; 4²), aire à gauche de 108 : ≈ 0,977 (z = 2). 2. Même cloche, aire entre 96 et 104 : ≈ 0,683 (z = ±1)](img/norm-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** L'aire bleue s'arrête à 108, deux écarts types au-dessus de 100 ; il ne reste que la petite queue de droite, ≈ 2,3 %.
- **À droite.** L'aire entre 96 et 104 est la bande centrale $\pm\sigma$ : ≈ 68,3 %.
- **Interprétation.** Toute probabilité normale se lit comme une aire sous la cloche.

## Exercice 3 — Surveiller une machine par des moyennes de 4 pièces

**Difficulté : 3/5**

**Énoncé.** Une machine produit des arbres dont le diamètre, en mm, suit la loi $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$. Toutes les heures, on mesure 4 arbres pris au hasard et on calcule leur moyenne $\bar{X}$. On déclenche une alerte si $\bar{X}$ dépasse 20,03 mm.

1. Quel est l'écart type de $\bar{X}$ ? À combien d'écarts types de 20,00 se trouve la limite 20,03 ?
2. Si la machine est bien réglée, quelle est la probabilité d'une fausse alerte ?
3. Le réglage passe à 20,04 mm. Quelle est la probabilité que l'alerte se déclenche au prochain contrôle ?

**Solution**

1. **Écart type de la moyenne.**

   $$\sigma_{\bar{X}} = \frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm} \qquad z = \frac{20{,}03 - 20{,}00}{0{,}01} = 3$$

2. **Fausse alerte.**

   $$P(\bar{X} > 20{,}03) = P(Z > 3) \approx 0{,}00135$$

   Cela fait en moyenne une fausse alerte tous les 741 contrôles, car $1 / 0{,}00135 \approx 741$.

3. **Machine décalée.** Maintenant $\bar{X} \sim \mathcal{N}(20{,}04 \,; 0{,}01^2)$ :

   $$z = \frac{20{,}03 - 20{,}04}{0{,}01} = -1 \qquad P(\bar{X} > 20{,}03) = P(Z > -1) \approx 0{,}841$$

   Le décalage est détecté dès le premier contrôle dans ≈ 84 % des cas.

**Et avec une seule pièce ?** Son écart type est 0,02 mm. Avec la même limite, l'alerte se déclenche dans ≈ 69 % des cas ($z = -0{,}5$). Les fausses alertes montent à ≈ 6,7 % ($z = 1{,}5$), soit 50 fois plus.

**Une limite de cette règle.** Elle ne voit que les décalages vers le haut. Une vraie carte de contrôle a aussi une limite basse, ici 19,97 mm.

::: demonstration

**Données.** $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$ ; $\bar{X}$ est la moyenne de 4 arbres indépendants ; alerte si $\bar{X} > 20{,}03$.

**On cherche.** $\sigma_{\bar{X}}$, la probabilité de fausse alerte, puis la probabilité d'alerte quand $\mu = 20{,}04$.

**Raisonnement.** Démonstration directe : on écrit la probabilité d'alerte pour un réglage $\mu$ quelconque, puis on remplace $\mu$ par les deux réglages.

**Étape 1, la dispersion de la moyenne.** La moyenne de $n$ pièces indépendantes de loi normale est normale, de même centre, d'écart type :

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

**Étape 2, la probabilité d'alerte.** On standardise la limite $L$ avec l'écart type de la moyenne :

$$P(\bar{X} > L) = P\left(Z > \frac{L - \mu}{\sigma_{\bar{X}}}\right)$$

**Étape 3, la dispersion en nombres.**

$$\frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm}$$

**Étape 4, la machine centrée en nombres.** La limite est à :

$$\frac{20{,}03 - 20{,}00}{0{,}01} = 3$$

L'aire au-delà de 3 écarts types vaut environ 0,00135.

**Étape 5, la machine à 20,04 mm en nombres.** La limite est à :

$$\frac{20{,}03 - 20{,}04}{0{,}01} = -1$$

Par symétrie, l'aire à droite de $-1$ est égale à l'aire à gauche de 1 : environ 0,841.

**Conclusion.** $\sigma_{\bar{X}} = 0{,}01$ mm, la limite est à $3\sigma_{\bar{X}}$, la probabilité de fausse alerte vaut environ 0,00135, et un décalage à 20,04 mm est détecté avec une probabilité $\approx 0{,}841$.

:::

```python run
from statistics import NormalDist

LIMIT = 20.03  # mm
SD = 0.02      # mm, one shaft
sd_mean = SD / 4 ** 0.5


def alert(mean, sd, digits=3):
    probability = 1 - NormalDist(mean, sd).cdf(LIMIT)
    return f"{probability:.{digits}f}".replace(".", ",")

print(f"σ de la moyenne : {sd_mean} mm".replace(".", ","))
print(f"fausse alerte : {alert(20.00, sd_mean, 5)}")
print(f"alerte si μ = 20,04 : {alert(20.04, sd_mean)}")
print(f"avec une seule pièce : {alert(20.04, SD)}")
print(f"fausse alerte avec une seule pièce : {alert(20.00, SD)}")
```

![Deux cloches de moyennes de 4 pièces (σ = 0,01) : centrée en 20,00 (bleu) et en 20,04 (violet) ; limite d'alerte à 20,03 ; aire violette au-delà de la limite, ≈ 84,1 % ; aire bleue au-delà, ≈ 0,135 %, invisible](img/norm-graphe-ex2.svg)

**Sur le graphe.**

- **Limite rouge.** Elle est à $3\sigma_{\bar{X}}$ au-dessus de 20,00.
- **Cloche bleue.** La machine bien réglée ne la dépasse presque jamais.
- **Cloche violette.** La machine décalée à 20,04 a son sommet au-delà de la limite : ≈ 84,1 % de son aire est à droite du trait.
- **Interprétation.** Un décalage de 0,04 mm, soit 4 écarts types de la moyenne, se voit le plus souvent dès le premier contrôle.

## Exercice 4 — Quelle dispersion pour 99 % de pièces conformes ?

**Difficulté : 3/5**

**Énoncé.** Une cote doit valoir $50 \pm 0{,}03$ mm. La machine est centrée en 50,00 mm, et la cote suit une loi normale d'écart type $\sigma$. Le client exige au moins 99 % de pièces conformes.

1. Écrire la condition sur $\sigma$ à l'aide de la variable $Z = (X - 50) / \sigma$.
2. Trouver le réel $u$ tel que $P(-u \leq Z \leq u) = 0{,}99$, puis l'écart type maximal.
3. La machine a un écart type de 0,013 mm. Atteint-elle l'objectif ?

**Solution**

1. **Condition.** Les limites 49,97 et 50,03 correspondent à $z = \pm 0{,}03 / \sigma$ : il faut $P(-0{,}03 / \sigma \leq Z \leq 0{,}03 / \sigma) \geq 0{,}99$.
2. **Seuil.** Chaque queue doit valoir au plus 0,005, donc $u$ vérifie $P(Z \leq u) = 0{,}995$ : $u \approx 2{,}576$. D'où $\sigma \leq 0{,}03 / 2{,}576 \approx 0{,}01165$. On arrondit par défaut, pour rester du bon côté : 0,0116 mm au plus.
3. **Machine réelle.** $0{,}013 > 0{,}0116$ : non. Les limites ne sont qu'à $0{,}03 / 0{,}013 \approx 2{,}31$ écarts types, et la machine ne fait qu'environ 97,9 % de pièces conformes.

::: demonstration

**Données.** Cote $50 \pm 0{,}03$ mm ; $X \sim \mathcal{N}(50 \,; \sigma^2)$ ; objectif : au moins 99 % de pièces conformes ; machine réelle : $\sigma = 0{,}013$ mm.

**On cherche.** L'écart type maximal $\sigma_{\max}$, puis la proportion conforme de la machine réelle.

**Raisonnement.** Démonstration directe : on standardise, on utilise la symétrie de la cloche, puis on cherche la borne qui donne la proportion voulue.

**Étape 1, la proportion conforme.** On note $h$ la demi-tolérance. Les limites $\mu - h$ et $\mu + h$ sont à $-\frac{h}{\sigma}$ et $\frac{h}{\sigma}$ écarts types. Par symétrie :

$$P(\mu - h \leq X \leq \mu + h) = 2\,P\left(Z \leq \frac{h}{\sigma}\right) - 1$$

**Étape 2, l'écart type maximal.** On note $c$ la proportion voulue et $u$ la borne qui la donne.

:::: calcul La borne u, puis l'écart type
- [3] La borne $u$ vérifie :

  $$2\,P(Z \leq u) - 1 = c$$

- [4] On ajoute 1 aux deux membres, puis on divise par 2 :

  $$P(Z \leq u) = \frac{1 + c}{2}$$

- [1] La proportion augmente quand $\frac{h}{\sigma}$ augmente : il faut $\frac{h}{\sigma} \geq u$. On multiplie par $\sigma$ et on divise par $u$, positifs :

  $$\sigma \leq \frac{h}{u}$$

::::

**Étape 3, l'écart type maximal en nombres.** La moitié de 1,99 vaut 0,995. La calculatrice donne la borne 2,576 :

$$\frac{0{,}03}{2{,}576} \approx 0{,}01165 \text{ mm}$$

C'est un maximum : on arrondit par défaut, à 0,0116 mm.

**Étape 4, la machine réelle en nombres.** Ses limites sont à :

$$\frac{0{,}03}{0{,}013} \approx 2{,}31 \text{ écarts types}$$

La table donne une aire de 0,9896 à gauche de 2,31 :

$$2 \times 0{,}9896 - 1 \approx 0{,}979$$

**Conclusion.** Il faut $\sigma \leq 0{,}0116$ mm ; avec $\sigma = 0{,}013$ mm, la machine ne fait qu'environ 97,9 % de pièces conformes : l'objectif n'est pas atteint.

:::

```python run
from statistics import NormalDist

HALF_TOLERANCE = 0.03   # mm
TARGET = 0.99
REAL_SD = 0.013         # mm


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

z = NormalDist()
u = z.inv_cdf((1 + TARGET) / 2)
sd_max = HALF_TOLERANCE / u
k = HALF_TOLERANCE / REAL_SD
conforming = 2 * z.cdf(k) - 1
print(f"u ≈ {fr(u, 3)} ; σ maximal ≈ {fr(sd_max, 5)} mm")
print(f"machine réelle : limites à {fr(k, 2)} σ")
print(f"conformes ≈ {fr(conforming, 3)}")
print(f"objectif atteint : {'oui' if conforming >= TARGET else 'non'}")
```

![Exercice 4 : cote de 50 ± 0,03 mm, machine centrée en 50,00 ; pour 99 % de pièces conformes, les limites 49,97 et 50,03 doivent être à 2,576 σ de la moyenne, d'où σ ≈ 0,0116 mm au plus ; l'aire bleue vaut 0,99, chaque queue orange 0,005](img/norm-sigma-max.svg)

**Sur le graphe.**

- **Limites rouges.** Les cotes 49,97 et 50,03 mm, fixées par le client.
- **Aire bleue.** Avec $\sigma \approx 0{,}0116$ mm, elle vaut environ 0,99 ; les deux queues orange se partagent le 1 % restant.
- **Interprétation.** Une machine plus dispersée élargit la cloche : les queues grossissent au-delà des limites rouges.

## Exercice 5 — Combien de pièces mesurer ?

**Difficulté : 4/5**

**Énoncé.** Une machine produit des arbres de diamètre $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$, en mm. Le réglage $\mu$ est inconnu ; l'écart type 0,02 mm est connu par les productions passées. Pour vérifier le réglage, on mesure $n$ arbres et on calcule leur moyenne $\bar{X}$. On veut que $\bar{X}$ tombe à moins de 0,005 mm de $\mu$ avec une probabilité d'au moins 95 %.

1. Quelle est la loi de $\bar{X}$ ?
2. On admet que $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$ pour $Z \sim \mathcal{N}(0 \,; 1)$. Montrer que la condition s'écrit $1{,}96 \times 0{,}02 / \sqrt{n} \leq 0{,}005$.
3. En déduire le nombre minimal d'arbres à mesurer.
4. Le régleur mesure seulement 4 arbres. Quelle précision obtient-il, au même niveau de 95 % ?

**Solution**

1. **Loi de la moyenne.** $\bar{X} \sim \mathcal{N}(\mu \,; 0{,}02^2 / n)$, d'écart type $0{,}02 / \sqrt{n}$.
2. **Condition.** 95 % des moyennes tombent à moins de $1{,}96$ écart type de $\mu$, soit à moins de $1{,}96 \times 0{,}02 / \sqrt{n}$. Cette distance doit être d'au plus 0,005 mm.
3. **Nombre minimal.** $\sqrt{n} \geq 1{,}96 \times 0{,}02 / 0{,}005 = 7{,}84$, donc $n \geq 61{,}47$ : il faut mesurer 62 arbres.
4. **Avec 4 arbres.** $1{,}96 \times 0{,}02 / 2 = 0{,}0196$ mm : une précision environ quatre fois moins bonne.

::: demonstration

**Données.** $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; précision voulue : 0,005 mm ; niveau : 95 % ; $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$.

**On cherche.** Le nombre minimal $n$ d'arbres, puis la précision obtenue avec 4 arbres.

**Raisonnement.** Démonstration directe : loi de la moyenne d'un échantillon, standardisation, puis résolution d'une inéquation.

**Étape 1, la précision au niveau voulu.** On note $u$ la borne du niveau choisi. La moyenne $\bar{X}$ est normale, d'écart type $\frac{\sigma}{\sqrt{n}}$. Au niveau voulu, elle est à moins de $d$ de $\mu$, avec :

$$d = \frac{u\,\sigma}{\sqrt{n}}$$

**Étape 2, le nombre de pièces.** On veut que $d$ ne dépasse pas la précision $e$ :

$$\frac{u\,\sigma}{\sqrt{n}} \leq e$$

On multiplie par $\sqrt{n}$ et on divise par $e$, positifs :

$$\sqrt{n} \geq \frac{u\,\sigma}{e}$$

On élève au carré, les deux membres étant positifs :

$$n \geq \left(\frac{u\,\sigma}{e}\right)^2$$

**Étape 3, le nombre de pièces en nombres.**

$$\left(\frac{1{,}96 \times 0{,}02}{0{,}005}\right)^2 = 7{,}84^2 = 61{,}4656$$

Le plus petit entier qui convient est 62.

**Étape 4, la précision avec 4 arbres.**

$$1{,}96 \times \frac{0{,}02}{\sqrt{4}} = 0{,}0196 \text{ mm}$$

**Conclusion.** Il faut mesurer au moins 62 arbres ; avec 4 arbres, 95 % des moyennes tombent à moins de 0,0196 mm du réglage, sans plus de précision.

:::

```python run
from math import sqrt, ceil

SD = 0.02          # mm, one shaft
PRECISION = 0.005  # mm
Z_95 = 1.96
SMALL_SAMPLE = 4


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

n_min = (Z_95 * SD / PRECISION) ** 2
n = ceil(n_min)
print(f"n ≥ {fr(n_min)} : il faut {n} arbres")
print(f"demi-largeur avec {n} arbres : {fr(Z_95 * SD / sqrt(n), 5)} mm")
print(f"avec {SMALL_SAMPLE} arbres : {fr(Z_95 * SD / sqrt(SMALL_SAMPLE))} mm")
```

![Exercice 5 : demi-largeur 1,96 × 0,02 / √n de l'intervalle où tombent 95 % des moyennes de n pièces, en mm, pour n de 4 à 100 ; n = 4 : 0,0196 ; elle passe sous l'objectif 0,005 mm à partir de n ≈ 61,5 : il faut n = 62 pièces](img/norm-echantillon.svg)

**Sur le graphe.**

- **Courbe bleue.** La demi-largeur décroît comme $1 / \sqrt{n}$ : vite au début, puis de plus en plus lentement.
- **Point vert.** Elle croise l'objectif de 0,005 mm vers $n = 61{,}5$ : on arrondit à 62 arbres.
- **Interprétation.** Pour diviser la demi-largeur par 2, il faut 4 fois plus de mesures.

## Exercice 6 — Un décalage de réglage

**Difficulté : 4/5**

**Énoncé.** Un arbre doit être usiné à $\varnothing 20 \pm 0{,}06$ mm. Le processus produit $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$, en mm, et l'atelier fabrique 5 000 arbres par semaine. Pour simplifier, tout arbre hors tolérance part au rebut.

1. Quelle proportion d'arbres est conforme ? Combien de rebuts par semaine ?
2. Le réglage dérive à $\mu = 20{,}04$ mm, $\sigma$ restant 0,02 mm. Recalculer la proportion conforme et le nombre de rebuts.
3. Quel décalage de réglage fait passer le rebut au-dessus de 1 % ?

![Un arbre de diamètre 20 ± 0,06 mm, soit de 19,94 à 20,06 mm, contrôlé au calibre à mâchoires ENTRE 20,06 / N'ENTRE PAS 19,94. La machine est réglée à 20,00 mm avec σ = 0,02 mm, puis le réglage dérive à 20,04 mm ; 5 000 arbres par semaine](img/norm-pivot.svg)

**Solution**

1. **Machine centrée.** Les limites $20 \pm 0{,}06$ sont à $\pm 3\sigma$ :

   $$P(\text{conforme}) = P(-3 \leq Z \leq 3) \approx 0{,}9973$$

   $$5\,000 \times 0{,}0027 = 13{,}5 \text{ rebuts par semaine}$$

   soit 13 à 14 rebuts par semaine.

2. **Machine décalée.** Les limites sont maintenant à

   $$z_{\text{haut}} = \frac{20{,}06 - 20{,}04}{0{,}02} = 1 \qquad z_{\text{bas}} = \frac{19{,}94 - 20{,}04}{0{,}02} = -5$$

   $$P(\text{conforme}) = P(-5 \leq Z \leq 1) \approx 0{,}841$$

   $$5\,000 \times 0{,}15866 \approx 793 \text{ rebuts par semaine}$$

   La dispersion n'a pas changé : un simple décalage du réglage multiplie les rebuts par plus de 50.

3. **Décalage critique.** Pour un décalage $\delta$ vers le haut, presque tout le rebut est au-dessus de 20,06. On veut

   $$P\left(Z > \frac{0{,}06 - \delta}{0{,}02}\right) = 0{,}01$$

   soit

   $$\frac{0{,}06 - \delta}{0{,}02} \approx 2{,}326 \qquad \delta \approx 0{,}06 - 0{,}0465 = 0{,}0135 \text{ mm}$$

   La queue basse ajoute encore environ 0,01 %, ce qui ramène le seuil à 0,0134 mm. On retient 0,013 mm, arrondi par défaut : en dessous, le rebut reste sous 1 %.

::: demonstration

**Données.** Tolérance $[19{,}94 \,; 20{,}06]$ mm ; $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; 5 000 arbres par semaine.

**On cherche.** La proportion conforme pour $\mu = 20{,}00$ et $\mu = 20{,}04$, et le décalage $\delta$ qui donne 1 % de rebut.

**Raisonnement.** Démonstration directe : on écrit la proportion conforme pour un réglage $\mu$ quelconque, puis on cherche le décalage qui donne le rebut voulu.

**Étape 1, la proportion conforme.** On note $a$ et $b$ les limites de tolérance, $z_a$ et $z_b$ leurs valeurs en écarts types :

$$z_a = \frac{a - \mu}{\sigma} \qquad z_b = \frac{b - \mu}{\sigma}$$

La proportion conforme est l'aire entre les deux :

$$P(a \leq X \leq b) = P(Z \leq z_b) - P(Z \leq z_a)$$

**Étape 2, le décalage.** Le réglage est au milieu de la tolérance, plus un décalage $\delta > 0$ ; $h$ est la demi-tolérance. La queue basse devient très petite : on la néglige, puis on vérifie. On note $u$ la borne telle que $P(Z > u)$ soit le rebut voulu. La limite haute doit être à $u$ écarts types :

$$\frac{h - \delta}{\sigma} = u$$

On multiplie par $\sigma$, puis on isole $\delta$ :

$$\delta = h - u\,\sigma$$

**Étape 3, la machine centrée en nombres.** Les limites sont à $-3$ et $3$ écarts types : la proportion conforme est 0,9973 environ. Le rebut hebdomadaire moyen vaut :

$$5\,000 \times 0{,}0027 = 13{,}5 \text{ arbres}$$

**Étape 4, la machine à 20,04 mm en nombres.** Les limites sont à :

$$\frac{19{,}94 - 20{,}04}{0{,}02} = -5 \qquad \frac{20{,}06 - 20{,}04}{0{,}02} = 1$$

L'aire entre les deux vaut environ 0,841, et l'aire au-delà de 1 vaut 0,15866 :

$$5\,000 \times 0{,}15866 \approx 793 \text{ arbres}$$

**Étape 5, le décalage en nombres.** Pour 1 % de rebut, la borne vaut environ 2,326 :

$$0{,}06 - 2{,}326 \times 0{,}02 \approx 0{,}0135 \text{ mm}$$

**Étape 6, la vérification.** Pour un décalage de 0,013 mm, les limites sont à $-3{,}65$ et $2{,}35$ écarts types. Les deux queues valent environ 0,0001 et 0,0094 : le rebut est de 0,95 %, sous 1 %. Avec 0,014 mm, il atteint 1,08 %.

**Conclusion.** Centrée, la machine donne ≈ 99,73 % de conformes, soit ≈ 13,5 rebuts par semaine en moyenne. Décalée à 20,04 mm, elle tombe à ≈ 84,1 %, soit ≈ 793 rebuts. Le rebut dépasse 1 % dès que le décalage dépasse 0,013 mm environ.

:::

```python run
from statistics import NormalDist

SD = 0.02                   # mm
LOWER, UPPER = 19.94, 20.06  # mm
PER_WEEK = 5000


def scrap(mu):
    shaft = NormalDist(mu, SD)
    return 1 - (shaft.cdf(UPPER) - shaft.cdf(LOWER))


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")

for mu in (20.00, 20.04):
    share = scrap(mu)
    print(f"μ = {fr(mu, 2)} : conformes {fr(1 - share, 4)}, "
          f"rebuts par semaine {fr(PER_WEEK * share, 1)}")
shift = 0.06 - SD * NormalDist().inv_cdf(0.99)
print(f"décalage, queue haute seule : {fr(shift, 4)} mm")
for shift in (0.013, 0.014):
    print(f"décalage {fr(shift, 3)} mm : rebut {fr(100 * scrap(20 + shift), 2)} %")
```

![Deux cloches N(20 ; 0,02²) en bleu et N(20,04 ; 0,02²) en violet, limites de tolérance 19,94 et 20,06 en rouge ; la cloche décalée déborde au-dessus de 20,06 avec une aire rouge de ≈ 15,9 %](img/norm-graphe-ex3.svg)

**Sur le graphe.**

- **Cloche bleue.** Centrée, elle tient entre les deux traits rouges ; ses queues au-delà sont invisibles (≈ 0,27 %).
- **Cloche violette.** Elle a glissé de 0,04 mm vers la droite : la limite haute n'est plus qu'à un écart type de son sommet.
- **Interprétation.** L'aire rouge au-delà de 20,06 représente alors ≈ 15,9 % des arbres : il faut recentrer.

**Décision : on recentre tout de suite la machine sur 20,00 mm. À 20,04 mm, on perdrait environ 793 arbres par semaine.**

**Et la surveillance ?** La carte de l'exercice 3 signale un décalage de 0,04 mm dans ≈ 84 % des contrôles.

Un décalage de 0,013 mm lui échappe presque toujours. La limite est encore à $z = 1{,}7$, et l'alerte ne se déclenche que dans ≈ 4,5 % des cas. Pour le voir plus tôt, il faut mesurer plus de 4 arbres.

## Exercice 7 — Régler un alésage quand les erreurs n'ont pas le même prix (exercice pivot : réglage)

**Difficulté : 5/5**

**Énoncé.** Un centre d'usinage réalise des alésages de cote 30,00 à 30,10 mm. Le diamètre $X$ suit la loi $\mathcal{N}(\mu \,; 0{,}02^2)$, où $\mu$ est le réglage choisi par l'opérateur.

Un alésage trop petit se reprend à l'alésoir pour 2 €, et il est alors bon ; un alésage trop grand part au rebut, pour 20 €. L'atelier fait 10 000 alésages par semaine, et il règle aujourd'hui la machine au milieu de la tolérance, à 30,05 mm.

![Exercice 7, l'alésage : cote de 30,00 à 30,10 mm, σ = 0,02 mm ; réglage μ = 30,05 ; un alésage trop petit (sous 30,00) : retouche : 2 € ; un alésage trop grand (au-dessus de 30,10) : rebut : 20 €](img/norm-alesage.svg)

**Rappel.** Les [intégrales](../fil-1-linearite/integrales.md) : si $f$ est continue, $F(x) = \int_0^x f(t)\,dt$ est dérivable et $F' = f$. Ici, $\Phi(z) = 0{,}5 + \int_0^z \varphi(t)\,dt$, car la moitié de l'aire est à gauche de 0. La fonction de répartition $\Phi$ de $\mathcal{N}(0 \,; 1)$ a pour dérivée la densité $\varphi(z) = e^{-z^2/2} / \sqrt{2\pi}$.

**Rappel.** Le [logarithme népérien](../fil-1-linearite/exponentielle-logarithme.md) : pour $a > 0$, $e^{x} = a$ équivaut à $x = \ln a$.

1. Calculer le coût moyen de non-qualité d'un alésage au réglage centré, $\mu = 30{,}05$ mm.
2. On note $z_1 = (30 - \mu) / 0{,}02$ et $z_2 = (30{,}10 - \mu) / 0{,}02$. Montrer que le coût moyen vaut $C(\mu) = 2\,\Phi(z_1) + 20\,\big(1 - \Phi(z_2)\big)$, puis que $C'(\mu) = 50\,\big(20\,\varphi(z_2) - 2\,\varphi(z_1)\big)$.
3. Résoudre $C'(\mu) = 0$. On remarquera que $z_2 = z_1 + 5$.
4. Calculer le coût au réglage optimal et l'économie par semaine.

**Solution**

1. **Réglage centré.** Les limites sont à $\pm 2{,}5$ écarts types : chaque queue vaut $\Phi(-2{,}5) \approx 0{,}00621$. Donc $C(30{,}05) = 22 \times 0{,}00621 \approx 0{,}1366$ €.
2. **Coût et dérivée.** $P(X < 30) = \Phi(z_1)$ et $P(X > 30{,}10) = 1 - \Phi(z_2)$. On dérive : $z_1$ et $z_2$ ont pour dérivée $-1 / 0{,}02 = -50$, d'où $C'(\mu) = -100\,\varphi(z_1) + 1\,000\,\varphi(z_2)$.
3. **Réglage optimal.** $C'(\mu) = 0$ donne $\varphi(z_1) / \varphi(z_2) = 10$, soit $(z_2^2 - z_1^2) / 2 = \ln 10$. Avec $z_2 = z_1 + 5$ : $z_1 \approx -2{,}039$, donc $\mu \approx 30{,}041$ mm.
4. **Économie.** $C(30{,}041) \approx 0{,}0721$ € par alésage, contre 0,1366 € : l'atelier économise environ 645 € par semaine.

::: demonstration

**Données.** $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; tolérance de 30,00 à 30,10 mm ; retouche : 2 € ; rebut : 20 € ; 10 000 alésages par semaine.

**On cherche.** $C(30{,}05)$, l'expression de $C(\mu)$ et de $C'(\mu)$, le réglage qui annule $C'$, puis l'économie hebdomadaire.

**Raisonnement.** Démonstration directe : espérance d'un coût à trois valeurs, dérivation d'une composée, puis résolution d'une équation grâce au logarithme.

**Étape 1, le coût moyen.** On note $r$ le prix d'une retouche, $R$ celui d'un rebut, $a$ et $b$ les limites, $z_1 = \frac{a - \mu}{\sigma}$ et $z_2 = \frac{b - \mu}{\sigma}$. Un alésage trop petit se retouche, un trop grand est perdu :

$$C(\mu) = r\,\Phi(z_1) + R\,\big(1 - \Phi(z_2)\big)$$

**Étape 2, la dérivée.** La dérivée de $\Phi$ est la densité $\varphi$ de $\mathcal{N}(0 \,; 1)$. Les fonctions $z_1$ et $z_2$ de $\mu$ sont affines, de coefficient $-\frac{1}{\sigma}$ :

$$C'(\mu) = \frac{R\,\varphi(z_2) - r\,\varphi(z_1)}{\sigma}$$

**Étape 3, le réglage optimal.** On note $w = z_2 - z_1 = \frac{b - a}{\sigma}$ la largeur de la tolérance, en écarts types.

:::: calcul Le réglage qui annule la dérivée
- [3] La dérivée s'annule quand $R\,\varphi(z_2) = r\,\varphi(z_1)$. On écrit le quotient des densités :

  $$\frac{\varphi(z_1)}{\varphi(z_2)} = e^{\frac{z_2^2 - z_1^2}{2}} = \frac{R}{r}$$

- [4] On passe au logarithme, et on multiplie par 2 :

  $$z_2^2 - z_1^2 = 2\ln\frac{R}{r}$$

- [4] On factorise la différence de carrés, avec $z_2 = z_1 + w$ :

  $$w\,(2 z_1 + w) = 2\ln\frac{R}{r}$$

- [4] On divise par $w$, puis on isole $z_1$ :

  $$z_1 = \frac{1}{w}\ln\frac{R}{r} - \frac{w}{2}$$

- [1] On revient au réglage avec la définition de $z_1$ :

  $$\mu = a - \sigma\,z_1$$

::::

**Pourquoi un minimum ?** Le quotient de la première ligne vaut $e^{w(2z_1 + w)/2}$. Quand $\mu$ augmente, $z_1$ diminue, donc ce quotient diminue. Avant le réglage trouvé, il dépasse $R/r$ : $C'$ est négative. Après, il est plus petit : $C'$ est positive.

**Étape 4, le réglage centré en nombres.** Les limites sont à $-2{,}5$ et $2{,}5$ écarts types. Par symétrie, les deux queues ont la même aire, environ 0,00621 :

$$2 \times 0{,}00621 + 20 \times 0{,}00621 = 22 \times 0{,}00621 \approx 0{,}1366 \text{ €}$$

**Étape 5, la dérivée en nombres.** Avec $\sigma = 0{,}02$, diviser par $\sigma$ revient à multiplier par 50. Donc $C'(\mu) = 50\,\big(20\,\varphi(z_2) - 2\,\varphi(z_1)\big)$.

**Étape 6, le réglage optimal en nombres.** La largeur vaut $0{,}10 / 0{,}02 = 5$ écarts types, et le rapport des prix vaut 10 :

$$\frac{\ln 10}{5} - 2{,}5 \approx -2{,}0395$$

Le réglage vaut donc :

$$30 + 0{,}02 \times 2{,}0395 \approx 30{,}0408 \text{ mm}$$

**Étape 7, le coût optimal en nombres.** Les limites sont à $-2{,}0395$ et $2{,}9605$ écarts types. Les queues valent 0,0207 et 0,001536 :

$$2 \times 0{,}0207 + 20 \times 0{,}001536 \approx 0{,}0721 \text{ €}$$

L'économie hebdomadaire vaut :

$$(0{,}1366 - 0{,}0721) \times 10\,000 \approx 645 \text{ €}$$

**Conclusion.** Le réglage optimal est $\mu \approx 30{,}041$ mm, sous le milieu de la tolérance. Le coût moyen passe de 0,1366 € à 0,0721 € par alésage, soit environ 645 € d'économie par semaine.

:::

```python run
from math import log
from statistics import NormalDist

LOWER, UPPER = 30.00, 30.10   # mm
SD = 0.02                     # mm
REWORK, SCRAP = 2, 20         # €
PER_WEEK = 10_000
CENTRED = 30.05               # mm

z = NormalDist()


def fr(value, digits=4):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def cost(mu):
    too_small = z.cdf((LOWER - mu) / SD)
    too_big = 1 - z.cdf((UPPER - mu) / SD)
    return REWORK * too_small + SCRAP * too_big

gap = (UPPER - LOWER) / SD
z_1 = (2 * log(SCRAP / REWORK) / gap - gap) / 2
best = LOWER - SD * z_1
print(f"réglage centré : C ≈ {fr(cost(CENTRED))} €")
print(f"z1 ≈ {fr(z_1)} ; réglage optimal μ ≈ {fr(best)} mm")
print(f"coût optimal : C ≈ {fr(cost(best))} €")
is_minimum = cost(best - 0.001) > cost(best) < cost(best + 0.001)
print(f"C plus haut de part et d'autre : {'oui' if is_minimum else 'non'}")
for mu in (best, 30.04):
    saving = (cost(CENTRED) - cost(mu)) * PER_WEEK
    print(f"μ = {fr(mu, 3)} mm : économie ≈ {fr(saving, 0)} € par semaine")
```

![Exercice 7 : coût moyen de non-qualité C(μ) par alésage, en euros, en fonction du réglage μ de 30,00 à 30,10 mm ; minimum : 0,0721 € en μ ≈ 30,041 mm ; au réglage centré 30,05 mm, C ≈ 0,1366 € ; courbe tracée tant que C ≤ 1 €](img/norm-alesage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est le coût moyen $C(\mu)$. Il vaut environ 1 € à $\mu = 30{,}00$, où la moitié des alésages est trop petite. Il s'envole vers la droite, où les rebuts coûtent cher.
- **Point vert.** Le minimum, en $\mu \approx 30{,}041$ mm : 0,0721 € par alésage.
- **Point orange.** Le réglage centré, 30,05 mm, coûte presque deux fois plus.
- **Interprétation.** Quand un rebut coûte dix fois plus qu'une retouche, on règle un peu du côté de la retouche.

**Décision : on règle la machine à 30,04 mm, tout près de l'optimum, au lieu de 30,05 mm. Le coût de non-qualité baisse d'environ 640 € par semaine.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. La masse d'un paquet, en grammes, suit la loi $\mathcal{N}(250 \,; 25)$.
   - **Question a.** Quel est son écart type ?
   - **Question b.** Quelle part des paquets pèse entre 240 et 260 g ?
2. Pour la même loi, calculez la probabilité qu'un paquet pèse au plus 255 g.
3. Karim affirme : « La courbe monte à 8 au sommet, donc le modèle est faux, car une probabilité ne dépasse pas 1. » A-t-il raison ?
4. L'écart type d'une cote est de 0,06 mm.
   - **Question a.** Quel est celui de la moyenne de 9 pièces ?
   - **Question b.** Combien de pièces faut-il pour le diviser encore par 2 ?
5. Cette question vient du cours sur la loi binomiale. Une machine sort 5 % de pièces défectueuses. On prélève 3 pièces indépendantes. Quelle est la probabilité qu'aucune ne soit défectueuse ?

**Solution**

1. **Le second nombre est la variance.** À revoir : [La loi normale et ses repères](#la-loi-normale-et-ses-reperes).
   - **Réponse a.** $\boldsymbol{\sigma = \sqrt{25} = 5}$ g.
   - **Réponse b.** Ces masses sont à moins de 2 écarts types de 250 g : environ 95 % des paquets.
2. **Environ 0,841.** $\boldsymbol{z = (255 - 250)/5 = 1}$, et la table donne 0,8413 pour 1. À revoir : [La standardisation](#la-standardisation).
3. **Non.** La hauteur est une densité, pas une probabilité. Seule l'aire en est une, et l'aire totale vaut 1. À revoir : [Une probabilité est une aire](#une-probabilite-est-une-aire).
4. **On divise par la racine du nombre de pièces.** À revoir : [L'échantillonnage](#l-echantillonnage).
   - **Réponse a.** $\boldsymbol{0{,}06/\sqrt{9} = 0{,}02}$ mm.
   - **Réponse b.** Il faut 4 fois plus de pièces, soit 36.
5. **Environ 0,857.** $\boldsymbol{0{,}95^3 \approx 0{,}857}$. À revoir : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md).

## L'essentiel

- Loi normale $\mathcal{N}(\mu \,; \sigma^2)$ : une probabilité est une aire sous la cloche. Trois repères à connaître :
  - $\boldsymbol{P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}683}$
  - $\boldsymbol{P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}954}$
  - $\boldsymbol{P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}997}$
- Standardiser, c'est compter en écarts types :
  - $\boldsymbol{Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0 \,; 1)}$
- La moyenne de $n$ pièces indépendantes varie moins qu'une pièce :
  - $\boldsymbol{\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}}$
- Le modèle suppose un processus stable : une machine qui dérive ne suit pas une cloche fixe.
- En GMP : proportion de pièces conformes, coût d'un décalage de réglage, limites des cartes de contrôle.
- Image mentale : la cloche dont le sommet est le réglage et la largeur la dispersion.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une proportion sans table | repères $\mu \pm \sigma$, $\pm 2\sigma$, $\pm 3\sigma$ | Les formules, exercice 1 |
| Passer à la loi standard | $Z = \frac{X - \mu}{\sigma}$ | Les formules |
| Proportion de pièces conformes | placer les limites en nombre de $\sigma$ | Exemple travaillé |
| Lire une probabilité | aire sous la cloche : table, tableur ou Python | Exercice 2 |
| Trouver l'écart type maximal pour une part conforme $c$, machine centrée | chercher $u$ avec $\Phi(u) = (1 + c)/2$, puis $\sigma \leq$ demi-tolérance $/ u$ | Exercice 4 |
| Surveiller par des moyennes de $n$ pièces | limites $\mu \pm 3\sigma/\sqrt{n}$ | Exercice 3 |
| Choisir la taille $n$ d'un échantillon, au niveau de 95 % | $1{,}96\,\sigma / \sqrt{n} \leq$ précision voulue, $n$ arrondi au-dessus | Exercice 5 |
| Chiffrer un décalage de réglage | recalculer les $z$ des limites | Exercice 6 |
| Régler au moindre coût | écrire le coût moyen avec $\Phi$, puis annuler sa dérivée ($\Phi' = \varphi$, la densité de $Z$) | Exercice 7 |
| Approcher une binomiale | $\mu = np$, $\sigma = \sqrt{np(1-p)}$, si $\mu \pm 3\sigma$ reste entre 0 et $n$ | Les formules |

# Ressources et liens

## Sources du cours

- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : les quatre preuves de la partie « Les formules » (repères, standardisation, loi binomiale, moyenne de $n$ pièces). Une table de la loi normale est à la fin.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser la loi normale](https://youtu.be/obbgLyTmgsY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une probabilité pour une loi normale, à la calculatrice TI](https://youtu.be/kZVL8AR-1ug)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer un intervalle de fluctuation asymptotique](https://youtu.be/k_Q2FN07jQ0)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Prendre une décision à l'aide d'un intervalle de fluctuation](https://youtu.be/QZ0YFthGI0Y)
- [YouTube — loi normale, cours](https://www.youtube.com/results?search_query=loi+normale+cours+BUT+statistiques)
- [YouTube — loi normale centrée réduite et standardisation](https://www.youtube.com/results?search_query=loi+normale+centr%C3%A9e+r%C3%A9duite+standardisation)
- [YouTube — échantillonnage et moyenne d'un échantillon](https://www.youtube.com/results?search_query=%C3%A9chantillonnage+moyenne+%C3%A9chantillon+sigma+racine+n)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
