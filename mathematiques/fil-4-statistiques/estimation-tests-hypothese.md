---
id: Timmy-MAT-STA-ETES-001
titre: Estimation et tests d'hypothèse (F115)
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F115, estimation, intervalle de confiance, tests, échantillonnage, qualité]
ordre: 5
resume: Passer d'un échantillon à une décision sur la machine : intervalle de confiance sur une moyenne, une variance ou une fréquence, puis test d'hypothèse ; la fiche F115 du PPN.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Fiche PPN : F115 (S1)** · **Vient de** : [loi normale et échantillonnage](loi-normale-echantillonnage.md) · **Sert à** : [MSP et capabilité](msp-capabilite.md), [fiabilité](fiabilite.md), plans d'échantillonnage (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (statistiques) ; repère : fiche F115 « Mathématiques : probabilités / statistiques » (partie « Échantillonnage, estimation et tests d'hypothèse », avec applications sous tableur) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Décider pour toute la machine avec quelques pièces

<!-- zone-niveau decider-echantillon : Première → BAC+1 -->
::: niveau Première
On ne mesure jamais toute la production. On prélève un **échantillon** de quelques dizaines de pièces. La cote d'une pièce est une variable aléatoire : son **espérance** $\mu$ est le réglage de la machine, son **écart type** $\sigma$ sa dispersion. La proportion $p$ de pièces défectueuses est le taux de rebut. Ces trois nombres restent inconnus.

L'échantillon donne une moyenne $\bar{x}$, un écart type $s$ et une fréquence $f$ de pièces défectueuses. Comme dans les simulations d'échantillons faites en Première, ces nombres changent d'un échantillon à l'autre : ce sont des **estimations**.
:::

::: niveau Terminale
On ne mesure jamais toute la production. On prélève un **échantillon** de $n$ pièces : leurs cotes $X_1, \dots, X_n$ sont des variables aléatoires indépendantes, de même espérance $\mu$ (le réglage) et de même écart type $\sigma$ (la dispersion). Le taux de rebut $p$ est, lui aussi, inconnu.

L'échantillon donne $\bar{x}$, $s$ et $f$. D'après la loi des grands nombres, la moyenne $M_n$ se rapproche de $\mu$ quand $n$ grandit ; mais pour un $n$ donné, elle change d'un échantillon à l'autre. Ces nombres sont des **estimations**.
:::

::: niveau BAC+1
On ne mesure jamais toute la production. On prélève un **échantillon** de quelques dizaines de pièces, et l'on doit pourtant dire quelque chose de **la machine** :

- **Les vraies valeurs.** Son réglage $\mu$, sa dispersion $\sigma$, son taux de rebut $p$ : elles restent inconnues.
- **Les estimations.** L'échantillon donne $\bar{x}$, $s$ et $f$, qui changeraient avec un autre échantillon.
:::

::: facile
On mesure seulement quelques pièces.
Ces pièces forment un **échantillon**.
On veut savoir comment marche toute la machine.
L'échantillon donne des **estimations**.
:::

## Un intervalle plutôt qu'un nombre

<!-- zone-niveau intervalle-confiance : Première → BAC+1 -->
::: niveau Première
Dire « le réglage est 25,03 mm » est trop précis pour être honnête : un autre lot de 36 pièces aurait donné 25,028 ou 25,032. En simulant beaucoup d'échantillons de taille $n$, on constate que leur moyenne $m$ est à moins de $\frac{2\sigma}{\sqrt{n}}$ de $\mu$ dans $\approx 95$ % des cas.

Pour $\sigma = 0{,}012$ mm et $n = 36$, cet écart vaut :

$$\frac{2 \times 0{,}012}{\sqrt{36}} = \frac{0{,}024}{6} = 0{,}004 \text{ mm}$$

On donne donc une **fourchette** autour de $\bar{x}$. En BUT, on la précise (1,96 au lieu de 2) et on l'appelle **intervalle de confiance**.
:::

::: niveau Terminale
Dire « le réglage est 25,03 mm » est trop précis pour être honnête : un autre lot de 36 pièces aurait donné 25,028 ou 25,032. La moyenne $M_n$ de $n$ pièces a pour espérance $\mu$ et pour écart type $\frac{\sigma}{\sqrt{n}}$. Pour $\sigma = 0{,}012$ mm et $n = 36$ :

$$\frac{\sigma}{\sqrt{n}} = \frac{0{,}012}{\sqrt{36}} = \frac{0{,}012}{6} = 0{,}002 \text{ mm}$$

L'inégalité de concentration garantit que $M_n$ est à moins de $\frac{2\sigma}{\sqrt{n}}$ de $\mu$ dans au moins 75 % des échantillons ; la simulation en donne $\approx 95$ %. La fourchette qui en découle autour de $\bar{x}$ s'appelle en BUT un **intervalle de confiance** ; elle n'est pas au programme de terminale.
:::

::: niveau BAC+1
Dire « le réglage est 25,03 mm » est trop précis pour être honnête : un autre lot de 36 pièces aurait donné 25,028 ou 25,032.

- **Intervalle de confiance.** C'est une fourchette de valeurs plausibles pour $\mu$, construite pour contenir le vrai réglage dans 95 % des échantillons.
- **Sa largeur.** Elle vient de la loi normale de la moyenne ([chapitre précédent](loi-normale-echantillonnage.md)) : la moyenne de $n$ pièces varie avec l'écart type $\sigma/\sqrt{n}$.
:::

::: facile
Un autre échantillon donne un résultat un peu différent.
On donne donc une **fourchette** de valeurs.
Cette fourchette s'appelle un **intervalle de confiance**.
Elle contient la vraie valeur 95 fois sur 100.
:::

## Un test pour trancher

<!-- zone-niveau test-decision : Première → BAC+1 -->
::: niveau Première
Un **test d'hypothèse** part d'une hypothèse par défaut, notée $H_0$ : « la machine est réglée sur la cible $\mu_0$ ». Si c'est vrai, la moyenne $m$ d'un échantillon est à moins de $\frac{2\sigma}{\sqrt{n}}$ de $\mu_0$ dans $\approx 95$ % des cas.

Si l'écart observé est plus grand, l'échantillon est trop improbable : on **rejette** $H_0$ et on règle la machine. Sinon, on la garde : on n'a pas de preuve qu'elle est déréglée. Cette décision est étudiée en BUT.
:::

::: niveau Terminale
Un **test d'hypothèse** part d'une hypothèse par défaut, notée $H_0$ : « la machine est réglée sur la cible $\mu_0$ ». Si $H_0$ est vraie, $M_n$ a pour espérance $\mu_0$ : un écart $|\bar{x} - \mu_0|$ de plusieurs fois $\frac{\sigma}{\sqrt{n}}$ est improbable, ce que chiffre l'inégalité de Bienaymé-Tchebychev.

Si l'échantillon est trop improbable, on **rejette** $H_0$ et on règle la machine. Sinon, on la garde : on n'a pas de preuve qu'elle est déréglée. Les tests ne sont pas au programme de terminale : ils sont étudiés en BUT.
:::

::: niveau BAC+1
Un **test d'hypothèse** part d'une hypothèse par défaut, notée $H_0$ : « la machine est réglée sur la cible ». On regarde si l'échantillon est compatible avec elle. S'il est trop improbable quand $H_0$ est vraie, on la **rejette** et on règle la machine. Sinon, on la garde : on n'a pas de preuve qu'elle est déréglée.
:::

```mermaid
flowchart TB
    E["Échantillon<br/>de n pièces"] --> P["Estimations :<br/>x̄, s, f"]
    P --> I["Intervalle de confiance<br/>x̄ ± 1,96·σ/√n"]
    I --> T{"La cible est-elle<br/>dans l'intervalle ?"}
    T -- "oui" --> OK["On garde H₀ :<br/>machine centrée"]
    T -- "non" --> KO["On rejette H₀ :<br/>régler"]
```

> **À retenir** : l'intervalle de confiance, c'est la loi normale appliquée à la moyenne $\bar{X}$ (écart type $\sigma/\sqrt{n}$) ; le test y ajoute une **décision**.

::: facile
On fait une hypothèse : la machine est bien réglée.
On regarde l'échantillon.
Le résultat est très étonnant avec cette hypothèse ?
Alors on **rejette** l'hypothèse.
C'est un **test d'hypothèse**.
:::

# Les formules

## L'intervalle de confiance d'une moyenne

À 95 %, quand $\sigma$ est connu ou que $n$ est grand (en pratique $n \geq 30$, et on remplace $\sigma$ par $s$) :

$$IC_{95} = \left[\bar{x} - 1{,}96\,\frac{\sigma}{\sqrt{n}} \ ;\ \bar{x} + 1{,}96\,\frac{\sigma}{\sqrt{n}}\right]$$

Le nombre 1,96 vient de la loi $\mathcal{N}(0 \,; 1)$ : $P(-1{,}96 \leq Z \leq 1{,}96) = 0{,}95$. À 99 %, on prend 2,58.

**Ce que cela représente.**

- **Données.** Vingt échantillons de 36 pièces, tirés d'une machine réglée exactement sur $\mu = 25{,}000$ mm, avec $\sigma = 0{,}012$ mm.
- **Méthode.** Pour chacun, on calcule $\bar{x}$ (le point) et l'intervalle de demi-largeur :

  $$1{,}96 \times \frac{0{,}012}{\sqrt{36}} = 1{,}96 \times 0{,}002 \approx 0{,}0039 \text{ mm}$$

- **Résultat.** $19$ intervalles sur $20$ contiennent $\mu$ (trait vert), soit $19/20 = 0{,}95$ ; le n° 9, où $\bar{x}_9 = 25{,}0049$ mm, le rate.
- **Interprétation.** Les intervalles bougent, le vrai réglage reste fixe. Rater une fois sur vingt, c'est le risque de 5 % qu'on accepte.

![Vingt intervalles de confiance horizontaux, un par échantillon de 36 pièces, autour du vrai réglage μ = 25,000 en trait vert ; dix-neuf le traversent, le n° 9 (x̄ = 25,0049, en rouge) est entièrement à droite](img/est-ic.svg)

::: demonstration D'où vient l'intervalle de confiance

**Données.** $n$ pièces indépendantes de loi $\mathcal{N}(\mu \,; \sigma^2)$, avec $\sigma$ connu ; leur moyenne $\bar{X}$ ; un nombre $u$ tel que $P(-u \leq Z \leq u) = 1 - \alpha$ pour $Z \sim \mathcal{N}(0 \,; 1)$.

**On cherche.** Un intervalle calculé sur l'échantillon, qui contient $\mu$ avec la probabilité $1 - \alpha$.

**Raisonnement.** Démonstration directe : on standardise la moyenne, puis on isole $\mu$ dans la double inégalité.

**Étape 1, la moyenne standardisée.** $\bar{X}$ suit la loi normale de moyenne $\mu$ et d'écart type $\frac{\sigma}{\sqrt{n}}$. Donc :

$$P\left(-u \leq \frac{\bar{X} - \mu}{\sigma / \sqrt{n}} \leq u\right) = 1 - \alpha$$

**Étape 2, isoler $\mu$.** On multiplie les trois membres par $\frac{\sigma}{\sqrt{n}}$, positif :

$$-u\,\frac{\sigma}{\sqrt{n}} \leq \bar{X} - \mu \leq u\,\frac{\sigma}{\sqrt{n}}$$

On retranche $\bar{X}$, puis on multiplie par $-1$, ce qui change le sens des inégalités :

$$\bar{X} - u\,\frac{\sigma}{\sqrt{n}} \leq \mu \leq \bar{X} + u\,\frac{\sigma}{\sqrt{n}}$$

**Conclusion.** L'intervalle de centre $\bar{X}$ et de demi-largeur $u\,\frac{\sigma}{\sqrt{n}}$ contient $\mu$ avec la probabilité $1 - \alpha$. Pour 95 %, $u$ vaut 1,96 environ. Ses bornes ont l'unité de la cote, par exemple le millimètre.

**Source.** [Stéphane Ducay, *Estimation, intervalle de confiance, test statistique*, université de Picardie, 2011-2012, partie « Intervalle de confiance pour une moyenne »](https://www.lamfa.u-picardie.fr/ducay/Statistiques%2020112012/Cours%208.pdf)

:::

## Estimer la variance : diviser par n − 1

$$s^2 = \frac{1}{n-1}\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^2$$

Les écarts sont mesurés par rapport à $\bar{x}$, qui est calculée sur les mêmes pièces et colle donc à elles : ces écarts sont un peu trop petits. En moyenne, diviser par $n$ donne $\frac{n-1}{n}\sigma^2$ au lieu de $\sigma^2$ ; diviser par $n - 1$ corrige exactement ce défaut.

**Ce que cela représente.**

- **Données.** 20 000 échantillons de 5 valeurs, tirés d'une loi de variance $\sigma^2 = 1$.
- **Méthode.** On fait la moyenne des estimations, en divisant par $n = 5$ puis par $n - 1 = 4$.
- **Résultat.** Diviser par $n$ donne $\approx 0{,}795$ en moyenne, proche de la théorie :

  $$\frac{n-1}{n} = \frac{4}{5} = 0{,}8$$

  Diviser par $n - 1$ donne $\approx 0{,}994$.
- **Interprétation.** Seule la division par $n - 1$ tombe sur la vraie variance (trait vert).

![Deux barres : diviser par n donne en moyenne ≈ 0,795, sous la vraie variance 1 ; diviser par n − 1 donne ≈ 0,994, au niveau de la vraie variance](img/est-variance.svg)

::: demonstration Pourquoi n − 1

**Données.** $n$ mesures indépendantes $X_1, \ldots, X_n$, de moyenne $\mu$ et de variance $\sigma^2$ ; leur moyenne $\bar{X}$.

**On cherche.** L'espérance de la somme $S = (X_1 - \bar{X})^2 + \cdots + (X_n - \bar{X})^2$.

**Raisonnement.** Démonstration directe : on fait apparaître la vraie moyenne $\mu$, puis on prend l'espérance.

**Étape 1, comparer à $\mu$.** On écrit $X_i - \mu = (X_i - \bar{X}) + (\bar{X} - \mu)$. On élève au carré et on additionne. La somme des $X_i - \bar{X}$ est nulle, donc le double produit disparaît :

$$\sum_{i=1}^{n}(X_i - \mu)^2 = S + n\,(\bar{X} - \mu)^2$$

**Étape 2, prendre l'espérance.** L'espérance de $(X_i - \mu)^2$ est la variance $\sigma^2$. Celle de $(\bar{X} - \mu)^2$ est la variance de la moyenne, $\frac{\sigma^2}{n}$ :

$$n\,\sigma^2 = E(S) + n \times \frac{\sigma^2}{n}$$

**Étape 3, isoler.** On retranche $\sigma^2$ aux deux membres :

$$E(S) = (n - 1)\,\sigma^2$$

**Conclusion.** En moyenne, $\frac{S}{n}$ vaut $\frac{n - 1}{n}\sigma^2$, un peu trop petit, alors que $\frac{S}{n - 1}$ vaut exactement $\sigma^2$. C'est pourquoi $s^2$ se divise par $n - 1$ ; son unité est le carré de celle de la cote.

**Source.** [Stéphane Ducay, *Estimation, intervalle de confiance, test statistique*, université de Picardie, 2011-2012, partie « Moyenne et variance d'échantillon »](https://www.lamfa.u-picardie.fr/ducay/Statistiques%2020112012/Cours%208.pdf)

:::

## L'intervalle de confiance d'une fréquence

Sur $n$ pièces dont une proportion $f$ est défectueuse, le vrai taux de rebut $p$ est encadré à 95 % par

$$IC_{95} = \left[f - 1{,}96\sqrt{\frac{f(1-f)}{n}} \ ;\ f + 1{,}96\sqrt{\frac{f(1-f)}{n}}\right]$$

C'est la même formule que pour une moyenne : l'écart type d'un nombre de défectueuses $\sqrt{np(1-p)}$ (loi binomiale), divisé par $n$, donne celui d'une fréquence. L'exercice 2 en trace la demi-largeur en fonction de $n$.

::: demonstration L'écart type d'une fréquence

**Données.** $n$ pièces indépendantes, chacune défectueuse avec la probabilité $p$ ; $X$ est le nombre de défectueuses et $F = \frac{X}{n}$ leur fréquence.

**On cherche.** La moyenne et l'écart type de $F$, puis l'intervalle de confiance de $p$.

**Raisonnement.** Démonstration directe : on divise par $n$ les résultats de la loi binomiale.

**Étape 1, la loi binomiale.** Le nombre $X$ suit $\mathcal{B}(n \,; p)$ : sa moyenne est $np$, sa variance $np(1 - p)$.

**Étape 2, la fréquence.** Diviser par $n$ divise la moyenne par $n$ et la variance par $n^2$ :

$$E(F) = p \qquad V(F) = \frac{n\,p(1 - p)}{n^2} = \frac{p(1 - p)}{n}$$

L'écart type de $F$ est la racine carrée de $V(F)$.

**Étape 3, l'intervalle.** Quand $n$ est grand, la loi binomiale est proche d'une loi normale. On refait alors le calcul de l'intervalle d'une moyenne. On ne connaît pas $p$ dans l'écart type : on le remplace par la fréquence observée $f$ :

$$f - u\sqrt{\frac{f(1 - f)}{n}} \leq p \leq f + u\sqrt{\frac{f(1 - f)}{n}}$$

**Conclusion.** C'est l'intervalle annoncé, avec $u$ égal à 1,96 environ pour 95 %. Il est approché, et demande $n$ grand. Ses bornes sont des proportions, sans unité.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, parties « Loi binomiale » et « Théorème central limite »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Le test sur une moyenne

On teste $H_0 : \mu = \mu_0$ (la cible). On calcule l'écart en nombre d'écarts types de la moyenne :

$$Z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$$

Si $|Z| \leq 1{,}96$, on garde $H_0$. Si $|Z| > 1{,}96$, on rejette $H_0$ au seuil de 5 %.

**Ce que cela représente.**

- **Données.** Si $H_0$ est vraie, $Z$ suit la loi $\mathcal{N}(0 \,; 1)$ du dessin.
- **Méthode.** On partage l'aire : la zone verte $-1{,}96 \leq Z \leq 1{,}96$, les deux queues rouges $|Z| > 1{,}96$.
- **Résultat.** $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$ ; chaque queue rouge, zone de rejet, vaut $P(Z > 1{,}96) \approx 0{,}025$.
- **Interprétation.** On ne rejette à tort une machine correcte que dans 5 % des cas : c'est le **seuil** du test.

![Courbe N(0 ; 1) : zone d'acceptation verte de 95 % entre −1,96 et 1,96, deux zones de rejet rouges de 2,5 % chacune au-delà](img/est-test.svg)

::: demonstration Le risque de rejeter à tort

**Données.** $\bar{X}$ suit la loi normale de moyenne $\mu$ et d'écart type $\frac{\sigma}{\sqrt{n}}$ ; hypothèse $H_0 : \mu = \mu_0$ ; on rejette $H_0$ si $|Z| > u$.

**On cherche.** La probabilité de rejeter $H_0$ alors qu'elle est vraie.

**Raisonnement.** Démonstration directe : on suppose $H_0$ vraie, et on calcule l'aire des deux queues.

**Étape 1, la loi de $Z$ sous $H_0$.** Si $\mu = \mu_0$, retrancher $\mu_0$ et diviser par l'écart type standardise la moyenne :

$$Z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}} \sim \mathcal{N}(0 \,; 1)$$

**Étape 2, les deux queues.** L'événement $|Z| > u$ est le contraire de $-u \leq Z \leq u$ :

$$P(|Z| > u) = 1 - P(-u \leq Z \leq u) = \alpha$$

**Étape 3, le lien avec l'intervalle.** La condition $|Z| \leq u$ s'écrit aussi :

$$\bar{X} - u\,\frac{\sigma}{\sqrt{n}} \leq \mu_0 \leq \bar{X} + u\,\frac{\sigma}{\sqrt{n}}$$

**Conclusion.** Le risque de fausse alerte est exactement le seuil $\alpha$ choisi : 5 % pour $u$ égal à 1,96 environ. On garde $H_0$ quand la cible $\mu_0$ est dans l'intervalle de confiance. $Z$ est un nombre sans unité.

**Source.** [Stéphane Ducay, *Estimation, intervalle de confiance, test statistique*, université de Picardie, 2011-2012, partie « Test de conformité pour une moyenne »](https://www.lamfa.u-picardie.fr/ducay/Statistiques%2020112012/Cours%208.pdf)

:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\mu$, $\sigma$, $p$ | vraies valeurs de la machine, inconnues | réglage, dispersion, taux de rebut |
| $\bar{x}$, $s$, $f$ | leurs estimations sur l'échantillon | mesures d'un lot de 36 pièces |
| $\sigma/\sqrt{n}$ | écart type de la moyenne | 0,002 mm pour $\sigma = 0{,}012$ et $n = 36$ |
| $1{,}96$ | quantile de $\mathcal{N}(0 \,; 1)$ à 95 % | 2,58 à 99 % |
| $n - 1$ | dénominateur de $s^2$ | corrige la sous-estimation |
| $H_0$ | hypothèse par défaut | « la machine est sur la cible » |
| seuil 5 % | risque de rejeter à tort $H_0$ | fausse alerte de réglage |

Le PPN demande d'appliquer ces outils **avec un tableur** : `MOYENNE`, `ECARTYPE.STANDARD` (qui divise par $n - 1$), et `INTERVALLE.CONFIANCE.NORMAL` pour la demi-largeur (`INTERVALLE.CONFIANCE.STUDENT` pour un petit échantillon).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Loi normale,<br/>σ/√n (F115)"] --> E["Estimation<br/>et tests (F115)"]
    E --> M["MSP et capabilité :<br/>décider en continu"]
    E --> P["Plans<br/>d'échantillonnage"]
    E --> F["Fiabilité : MTBF<br/>estimé sur échantillon"]
```

Au lycée, on **calculait** des probabilités avec une loi dont on connaissait $\mu$ et $\sigma$. Ici, ces paramètres sont **inconnus** :

- **Estimer.** On les estime sur l'échantillon.
- **Chiffrer.** On chiffre l'incertitude de l'estimation.
- **Décider.** On décide, ce qui est l'objectif de la fiche F115 : *« utiliser les outils de probabilités et statistiques pour les applications, en particulier en contrôle qualité »*.

La [MSP](msp-capabilite.md) refait ce test à chaque prélèvement, sous forme de carte de contrôle.

# Exemple travaillé

**Sur 36 pièces, le diamètre moyen est $\bar{x} = 25{,}03$ mm et l'écart type $s = 0{,}012$ mm. La cible est 25,00 mm. La machine est-elle centrée ?**

**Étape 1, l'écart type de la moyenne.** Avec $n = 36 \geq 30$, on remplace $\sigma$ par $s$ :

$$\frac{s}{\sqrt{n}} = \frac{0{,}012}{\sqrt{36}} = \frac{0{,}012}{6} = 0{,}002 \text{ mm}$$

**Étape 2, l'intervalle de confiance à 95 %.**

$$1{,}96 \times 0{,}002 = 0{,}00392 \approx 0{,}004 \text{ mm}$$

$$IC_{95} = [25{,}03 - 0{,}004 \ ;\ 25{,}03 + 0{,}004] = [25{,}026 \ ;\ 25{,}034] \text{ mm}$$

**Étape 3, le test.** La cible 25,00 est hors de l'intervalle. En écarts types de la moyenne :

$$Z = \frac{25{,}03 - 25{,}00}{0{,}002} = 15$$

$|Z| = 15$ est très au-delà de 1,96 : on rejette $H_0$.

**Étape 4, interpréter.** La machine est décentrée d'environ +0,03 mm. Ce n'est pas un hasard d'échantillonnage : on la règle de −0,03 mm.

```python run
from math import sqrt
n, xbar, s, target = 36, 25.03, 0.012, 25.00
e = s / sqrt(n)
print(f"écart type de la moyenne : {e:.4f} mm".replace(".", ","))
print(f"IC 95 % : [{xbar - 1.96*e:.3f} ; {xbar + 1.96*e:.3f}]".replace(".", ","))
print(f"Z = {(xbar - target) / e:.1f}".replace(".", ","))
```

![Densités en mm : en gris la cloche des pièces (s = 0,012, centrée en 25,03), en bleu la cloche étroite de la moyenne de 36 pièces (σ/√n = 0,002), avec l'intervalle [25,026 ; 25,034] ; la cible 25,00 en rouge est loin à gauche](img/est-graphe-ex.svg)

**Sur le graphe.**

- **Cloche grise.** Ce sont les pièces : elle est large (écart type 0,012) et déborde jusqu'à la cible.
- **Cloche bleue.** C'est la moyenne de 36 pièces : six fois plus étroite, elle va de 25,024 à 25,036 environ. L'intervalle de confiance en est le segment central.
- **Interprétation.** La cible, 25,00, est à 15 écarts types de la moyenne : aucune moyenne plausible ne s'en approche.

# Pièges classiques

> **Piège classique** : confondre la dispersion des pièces et celle de la moyenne. L'intervalle de confiance sur **la moyenne** rétrécit en $\sigma/\sqrt{n}$ ; la dispersion des **pièces individuelles** reste $\pm 1{,}96\sigma$, quel que soit $n$. Sur l'exemple, la moyenne est connue à $\approx \pm 0{,}004$ mm, mais les pièces varient de $\pm 1{,}96 \times 0{,}012 \approx \pm 0{,}024$ mm.

> **Piège n°2** : croire qu'un IC à 95 % signifie « $\mu$ a 95 % de chances d'être dedans ». Le vrai réglage est fixe ; c'est l'intervalle qui change d'un échantillon à l'autre. Sens exact : 95 % des intervalles ainsi calculés contiennent $\mu$, comme sur le dessin des vingt intervalles.

> **Piège n°3** : utiliser 1,96 sans vérifier les conditions. L'intervalle normal suppose $\sigma$ connu ou $n$ assez grand ($n \geq 30$). Pour un petit échantillon avec $\sigma$ estimé, il faut la loi de Student, au coefficient plus grand ($\approx 2{,}78$ pour $n = 5$).
>
> Et « garder $H_0$ » ne prouve pas que la machine est centrée : l'échantillon ne permet seulement pas d'affirmer le contraire.

> **Piège n°4** : confondre un écart « significatif » et un écart important. Sur 10 000 pièces avec $\sigma = 0{,}012$ mm, un décalage de 0,0003 mm donne $Z = 2{,}5$ : le test rejette $H_0$. Pourtant, ce décalage ne gêne personne. Après le test, on compare toujours l'écart à la tolérance.

> **Piège n°5** : utiliser la formule d'une fréquence avec trop peu de défauts. Avec 1 pièce défectueuse sur 50, la formule donne un intervalle de −0,019 à 0,059. Un taux de rebut négatif n'existe pas. Il faut au moins 5 pièces défectueuses et 5 bonnes dans l'échantillon.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Encadrer le réglage d'une machine

**Difficulté : 1/5**

**Énoncé.** Une machine usine des bagues de cote cible 40,000 mm. On connaît sa dispersion : $\sigma = 0{,}018$ mm. Sur 36 bagues, la moyenne mesurée vaut $\bar{x} = 40{,}012$ mm.

1. Calculer l'écart type de la moyenne, $\sigma / \sqrt{n}$.
2. Donner l'intervalle de confiance à 95 % du réglage $\mu$.
3. La cible 40,000 mm est-elle dans cet intervalle ? Que conclure ?

**Solution**

1. **Écart type de la moyenne.** $0{,}018 / \sqrt{36} = 0{,}018 / 6 = 0{,}003$ mm.
2. **Intervalle.** La demi-largeur vaut $1{,}96 \times 0{,}003 = 0{,}00588$ mm : $IC_{95} \approx [40{,}0061 \,; 40{,}0179]$ mm.
3. **Conclusion.** 40,000 mm est en dehors, à gauche : la machine est réglée trop haut, d'environ 0,012 mm.

::: demonstration

**Données.** $\sigma = 0{,}018$ mm ; $n = 36$ ; $\bar{x} = 40{,}012$ mm ; cible 40,000 mm.

**On cherche.** $\sigma / \sqrt{n}$, l'intervalle de confiance à 95 % de $\mu$, puis la position de la cible.

**Raisonnement.** Démonstration directe : on applique la formule de l'intervalle de confiance d'une moyenne, $\sigma$ étant connu.

**Étape 1, la formule.** Avec $u$ la borne de la loi $\mathcal{N}(0 \,; 1)$ au niveau choisi, la demi-largeur est :

$$d = u\,\frac{\sigma}{\sqrt{n}}$$

L'intervalle va de $\bar{x} - d$ à $\bar{x} + d$.

**Étape 2, l'écart type de la moyenne en nombres.**

$$\frac{0{,}018}{\sqrt{36}} = \frac{0{,}018}{6} = 0{,}003 \text{ mm}$$

**Étape 3, l'intervalle en nombres.** À 95 %, la borne vaut 1,96, donc la demi-largeur vaut $1{,}96 \times 0{,}003 = 0{,}00588$ mm :

$$40{,}012 - 0{,}00588 \approx 40{,}0061 \qquad 40{,}012 + 0{,}00588 \approx 40{,}0179$$

**Étape 4, la cible.** $40{,}000 < 40{,}0061$ : la cible est sous la borne basse.

**Conclusion.** $IC_{95} \approx [40{,}0061 \,; 40{,}0179]$ mm ne contient pas 40,000 mm : au niveau de 95 %, la machine est décalée vers le haut.

:::

```python run
from math import sqrt

SIGMA = 0.018    # mm
N = 36
MEAN = 40.012    # mm
TARGET = 40.000  # mm
Z_95 = 1.96


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

se = SIGMA / sqrt(N)
low, high = MEAN - Z_95 * se, MEAN + Z_95 * se
print(f"σ/√n = {fr(se, 3)} mm ; IC 95 % : [{fr(low)} ; {fr(high)}] mm")
print(f"la cible est dans l'intervalle : {'oui' if low <= TARGET <= high else 'non'}")
```

![Exercice 1 : intervalle de confiance à 95 % de la moyenne, de 40,0061 à 40,0179 mm, centré sur x̄ = 40,012 mm ; la cible 40,000 mm (trait vert) est en dehors, à gauche](img/est-ic-cote.svg)

**Sur le graphe.**

- **Segment bleu.** L'intervalle de confiance, de 40,0061 à 40,0179 mm, autour de la moyenne mesurée.
- **Trait vert.** La cible, 40,000 mm, reste à gauche du segment.
- **Interprétation.** Si la machine visait juste, un écart pareil n'arriverait presque jamais : on la recale.

## Exercice 2 — Intervalle de confiance d'un taux de rebut

**Difficulté : 2/5**

Sur 400 pièces contrôlées, 28 sont défectueuses.

1. Donner la fréquence observée et son intervalle de confiance à 95 %.
2. Combien de pièces faudrait-il contrôler pour obtenir une demi-largeur de ±1,25 point ?

**Solution**

1. **Fréquence et intervalle.**

   $$f = \frac{28}{400} = 0{,}07$$

   $$\sqrt{\frac{f(1-f)}{n}} = \sqrt{\frac{0{,}07 \times 0{,}93}{400}} = \sqrt{0{,}00016275} \approx 0{,}0128$$

   $$1{,}96 \times 0{,}0128 \approx 0{,}025$$

   $$IC_{95} = [0{,}07 - 0{,}025 \ ;\ 0{,}07 + 0{,}025] = [0{,}045 \ ;\ 0{,}095]$$

   Le vrai taux de rebut de la machine est entre 4,5 % et 9,5 %, avec une confiance de 95 %.

2. **Taille d'échantillon.** On veut $1{,}96\sqrt{f(1-f)/n} = 0{,}0125$, donc

   $$n = \frac{1{,}96^2 \times 0{,}07 \times 0{,}93}{0{,}0125^2} \approx \frac{0{,}2501}{0{,}00015625} \approx 1600{,}6$$

   soit 1601 pièces, environ 1600.

   Il faut quatre fois plus de pièces pour diviser la demi-largeur par deux.

::: demonstration

**Données.** $n = 400$ pièces, dont 28 défectueuses ; niveau de confiance 95 %.

**On cherche.** La fréquence observée, son intervalle de confiance, puis la taille $n$ qui donne une demi-largeur de 0,0125.

**Raisonnement.** Démonstration directe : la formule de l'intervalle de confiance, puis une inéquation en $n$.

**Étape 1, la demi-largeur.** On note $k$ le nombre de défectueuses et $f = \frac{k}{n}$ leur fréquence. Au niveau choisi, de borne $u$ :

$$d = u\sqrt{\frac{f(1 - f)}{n}}$$

**Étape 2, la taille de l'échantillon.** On veut $d \leq e$. On élève au carré, les deux membres étant positifs :

$$\frac{u^2 f(1 - f)}{n} \leq e^2$$

On multiplie par $n$ et on divise par $e^2$, positifs :

$$n \geq \frac{u^2 f(1 - f)}{e^2}$$

**Étape 3, la fréquence en nombres.**

$$\frac{28}{400} = 0{,}07$$

Il y a 28 défectueuses et 372 bonnes, plus de 5 de chaque : la formule s'applique.

**Étape 4, l'intervalle en nombres.**

$$1{,}96 \times \sqrt{\frac{0{,}07 \times 0{,}93}{400}} \approx 0{,}025$$

L'intervalle va donc de 0,045 à 0,095.

**Étape 5, la taille en nombres.** On a $0{,}07 \times 0{,}93 = 0{,}0651$ :

$$\frac{1{,}96^2 \times 0{,}0651}{0{,}0125^2} \approx 1\,600{,}6$$

**Conclusion.** $f = 0{,}07$, $IC_{95} = [0{,}045 \,; 0{,}095]$, et il faut contrôler au moins 1 601 pièces (environ quatre fois plus) pour une demi-largeur de 0,0125.

:::

```python run
import math
f, n = 28 / 400, 400
e = 1.96 * math.sqrt(f * (1 - f) / n)
print(f"f = {f}, IC = [{f - e:.3f} ; {f + e:.3f}]".replace(".", ","))
print(f"n mini : {math.ceil(1.96 ** 2 * f * (1 - f) / 0.0125 ** 2)}")
```

![Demi-largeur de l'intervalle d'une fréquence f = 0,07 en fonction de n : ≈ ±0,0500 pour n = 100, ≈ ±0,0250 pour n = 400, ≈ ±0,0125 pour n = 1600](img/est-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** C'est $1{,}96\sqrt{0{,}07 \times 0{,}93/n}$, une fonction en $1/\sqrt{n}$.
- **Points.** $n = 400$ donne $\approx \pm 0{,}025$ ; pour $\pm 0{,}0125$, il faut $n \approx 1600$.
- **Interprétation.** La courbe s'aplatit : chaque gain de précision coûte de plus en plus de pièces.

## Exercice 3 — Le réglage a-t-il bougé ?

**Difficulté : 3/5**

Après un changement d'outil, on mesure 16 axes dont la cote doit rester sur 12,000 mm. On connaît la dispersion de la machine : $\sigma = 0{,}008$ mm. La moyenne mesurée est $\bar{x} = 12{,}005$ mm. Faut-il régler la machine (seuil 5 %) ?

**Solution**

1. **Écart type de la moyenne.**

   $$\frac{\sigma}{\sqrt{n}} = \frac{0{,}008}{\sqrt{16}} = 0{,}002 \text{ mm}$$

2. **Statistique du test.**

   $$Z = \frac{12{,}005 - 12{,}000}{0{,}002} = 2{,}5$$

3. **Décision.** $|Z| = 2{,}5 > 1{,}96$ : on rejette « le réglage n'a pas bougé ». La probabilité d'observer un écart au moins aussi grand, d'un côté ou de l'autre, avec une machine bien réglée est

   $$2 \times P(Z > 2{,}5) \approx 2 \times 0{,}0062 = 0{,}0124$$

   soit $\approx 1{,}2$ %, sous le seuil de 5 %. On corrige le réglage de −0,005 mm.

```python run
from statistics import NormalDist
from math import sqrt
Z = (12.005 - 12.000) / (0.008 / sqrt(16))
p = 2 * (1 - NormalDist().cdf(abs(Z)))
print(f"Z = {Z:.2f}, probabilité bilatérale = {p:.4f}".replace(".", ","))
```

::: demonstration

**Données.** $n = 16$ axes, $\sigma = 0{,}008$ mm connu, $\bar{x} = 12{,}005$ mm, valeur de référence $\mu_0 = 12{,}000$ mm, seuil 5 %.

**On cherche.** Si l'on rejette l'hypothèse $H_0 : \mu = 12{,}000$.

**Raisonnement.** Démonstration directe : sous $H_0$, on calcule la statistique du test, puis on applique la règle de décision.

**Étape 1, la statistique du test.** Sous $H_0$, la moyenne $\bar{X}$ est normale, de moyenne $\mu_0$ et d'écart type $\frac{\sigma}{\sqrt{n}}$. On standardise :

$$Z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$$

**Étape 2, la règle de décision.** Le test est bilatéral : on rejette $H_0$ si $|Z| > u$. La probabilité critique est l'aire des deux queues au-delà de $|Z|$ :

$$p_c = 2\,\big(1 - \Phi(|Z|)\big)$$

**Étape 3, l'écart type de la moyenne en nombres.**

$$\frac{0{,}008}{\sqrt{16}} = 0{,}002 \text{ mm}$$

**Étape 4, la statistique en nombres.**

$$\frac{12{,}005 - 12{,}000}{0{,}002} = 2{,}5$$

**Étape 5, la décision.** Au seuil de 5 %, la borne vaut 1,96, et $2{,}5 > 1{,}96$. La probabilité critique vaut environ 0,0124, sous 0,05.

**Conclusion.** Comme $Z = 2{,}5 > 1{,}96$, on rejette $H_0$ au seuil de 5 % : le réglage a bougé, on le corrige de −0,005 mm.

:::

```python run
from statistics import NormalDist
Z = (12.005 - 12.000) / (0.008 / 16 ** 0.5)
print(f"Z = {round(Z, 2)} ; rejet : {'oui' if abs(Z) > 1.96 else 'non'} ; probabilité critique : {round(2 * (1 - NormalDist().cdf(abs(Z))), 4)}".replace(".", ","))
```

![Courbe N(0 ; 1) avec les zones de rejet rouges au-delà de ±1,96 et un trait violet en Z = 2,5, dans la zone de rejet ; la queue au-delà de 2,5 vaut ≈ 0,0062](img/est-graphe-ex2.svg)

**Sur le graphe.**

- **Trait violet.** À $Z = 2{,}5$, il tombe dans la zone de rejet de droite, au-delà de 1,96.
- **Aire violette.** $\approx 0{,}62$ % : la probabilité d'un écart aussi grand vers le haut si le réglage était resté sur 12,000.
- **Interprétation.** C'est trop faible pour croire au hasard : on rejette $H_0$.

## Exercice 4 — Le fournisseur dit-il vrai ?

**Difficulté : 3/5**

**Énoncé.** Un fournisseur de joints annonce 2 % de joints défectueux. À la réception, on en contrôle 500 : 17 sont défectueux.

1. Calculer la fréquence observée $f$.
2. Donner l'intervalle de confiance à 95 % du vrai taux de défauts $p$.
3. Peut-on affirmer, au niveau de 95 %, que le fournisseur sous-estime son taux ?
4. Quel serait l'intervalle si l'on avait trouvé 34 défectueux sur 1 000 joints ?

**Solution**

1. **Fréquence.** $f = 17 / 500 = 0{,}034$, soit 3,4 %.
2. **Intervalle.** La demi-largeur vaut $1{,}96\sqrt{0{,}034 \times 0{,}966 / 500} \approx 0{,}0159$ : $IC_{95} \approx [0{,}0181 \,; 0{,}0499]$.
3. **Décision.** 2 % est dans l'intervalle : on ne peut pas contester le fournisseur avec 500 joints, même si 3,4 % paraît élevé.
4. **Avec 1 000 joints.** Même fréquence, mais une demi-largeur de $1{,}96\sqrt{0{,}034 \times 0{,}966 / 1\,000} \approx 0{,}0112$ : $[0{,}0228 \,; 0{,}0452]$, qui exclut 2 %.

::: demonstration

**Données.** $n = 500$ joints, dont 17 défectueux ; taux annoncé : 2 %.

**On cherche.** $f$, l'intervalle de confiance à 95 % de $p$, la conclusion, puis l'intervalle pour 34 défectueux sur 1 000.

**Raisonnement.** Démonstration directe : on applique la formule de l'intervalle de confiance d'une fréquence et on regarde où tombe 2 %.

**Étape 1, les formules.** Avec $k$ défectueux sur $n$ joints, la fréquence est $f = \frac{k}{n}$. La demi-largeur de l'intervalle est :

$$d = u\sqrt{\frac{f(1 - f)}{n}}$$

Si $n$ double et que $f$ reste la même, $d$ est divisée par $\sqrt{2}$.

**Étape 2, la fréquence en nombres.**

$$\frac{17}{500} = 0{,}034$$

**Étape 3, l'intervalle en nombres.**

$$1{,}96\sqrt{\frac{0{,}034 \times 0{,}966}{500}} \approx 1{,}96 \times 0{,}00810 \approx 0{,}0159$$

L'intervalle va de $0{,}034 - 0{,}0159 = 0{,}0181$ à $0{,}034 + 0{,}0159 = 0{,}0499$.

**Étape 4, la position de 2 %.** $0{,}0181 \leq 0{,}02 \leq 0{,}0499$ : le taux annoncé est compatible avec l'échantillon.

**Étape 5, avec 1 000 joints.** La fréquence reste $34 / 1\,000 = 0{,}034$, et l'effectif double :

$$1{,}96\sqrt{\frac{0{,}034 \times 0{,}966}{1\,000}} \approx 0{,}0112$$

L'intervalle devient $[0{,}0228 \,; 0{,}0452]$, et $0{,}02 < 0{,}0228$.

**Conclusion.** Avec 500 joints, $IC_{95} \approx [1{,}81\ \% \,; 4{,}99\ \%]$ contient 2 % : on ne peut pas conclure. Avec 1 000 joints et la même fréquence, l'intervalle exclurait 2 %.

:::

```python run
from math import sqrt

ANNOUNCED = 0.02
Z_95 = 1.96
SAMPLES = [(17, 500), (34, 1000)]  # (defective, checked)


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

for defective, size in SAMPLES:
    f = defective / size
    half = Z_95 * sqrt(f * (1 - f) / size)
    inside = f - half <= ANNOUNCED <= f + half
    print(f"{defective}/{size} : f = {fr(f, 3)}, IC [{fr(f - half)} ; {fr(f + half)}], contient 2 % : {'oui' if inside else 'non'}")
```

![Exercice 4 : intervalle de confiance à 95 % du taux de défauts, de 1,81 % à 4,99 %, centré sur la fréquence observée f = 3,4 % ; le taux annoncé : 2 % (trait vert) est dedans](img/est-ic-taux.svg)

**Sur le graphe.**

- **Segment bleu.** L'intervalle de confiance du vrai taux, de 1,81 % à 4,99 %, autour de $f = 3{,}4$ %.
- **Trait vert.** Le taux annoncé de 2 % tombe juste à l'intérieur, près de la borne basse.
- **Interprétation.** 500 joints ne suffisent pas pour trancher : l'échantillon est trop petit pour séparer 2 % de 3,4 %.

## Exercice 5 — Tester un réglage avec l'écart type de l'échantillon

**Difficulté : 4/5**

**Énoncé.** Après une intervention, on mesure 40 axes dont la cote cible est 12,000 mm. On ne connaît pas l'écart type de la machine. Les mesures donnent :

- la somme des 40 cotes : $\sum x_i = 480{,}200$ mm ;
- la somme des carrés des écarts à la moyenne : $\sum (x_i - \bar{x})^2 = 0{,}00312$ mm².

1. Calculer $\bar{x}$ et l'écart type estimé $s$, en divisant par $n - 1$.
2. Tester $H_0 : \mu = 12{,}000$ au seuil de 5 %, en remplaçant $\sigma$ par $s$ ($n \geq 30$).
3. La décision change-t-elle si l'on divise par $n$ au lieu de $n - 1$ ?

**Solution**

1. **Estimations.** $\bar{x} = 480{,}200 / 40 = 12{,}005$ mm. $s^2 = 0{,}00312 / 39 = 0{,}00008$ mm², d'où $s \approx 0{,}00894$ mm.
2. **Test.** $s / \sqrt{40} \approx 0{,}001414$ mm, donc $Z = 0{,}005 / 0{,}001414 \approx 3{,}54$. Comme $|Z| > 1{,}96$, on rejette $H_0$ : le réglage a bougé.
3. **Division par $n$.** On trouverait $s \approx 0{,}00883$ mm et $Z \approx 3{,}58$ : même décision. Avec 40 pièces, l'écart entre $n$ et $n - 1$ est faible.

::: demonstration

**Données.** $n = 40$ ; $\sum x_i = 480{,}200$ mm ; $\sum (x_i - \bar{x})^2 = 0{,}00312$ mm² ; cible $\mu_0 = 12{,}000$ mm ; seuil 5 %.

**On cherche.** $\bar{x}$, $s$, la statistique $Z$ et la décision.

**Raisonnement.** Démonstration directe : estimation de la moyenne et de la variance, puis test sur une moyenne avec $s$ à la place de $\sigma$, permis car $n \geq 30$.

**Étape 1, les estimations.** On note $S$ la somme des carrés des écarts :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n} \qquad s = \sqrt{\frac{S}{n - 1}}$$

**Étape 2, la statistique du test.** Sous $H_0 : \mu = \mu_0$, on compte l'écart en écarts types de la moyenne :

$$Z = \frac{\bar{x} - \mu_0}{s / \sqrt{n}}$$

On rejette $H_0$ si $|Z|$ dépasse la borne $u$ du seuil choisi.

**Étape 3, la moyenne en nombres.**

$$\frac{480{,}200}{40} = 12{,}005 \text{ mm}$$

**Étape 4, l'écart type en nombres.** On divise par $40 - 1 = 39$ :

$$\sqrt{\frac{0{,}00312}{39}} = \sqrt{0{,}00008} \approx 0{,}00894 \text{ mm}$$

**Étape 5, la statistique en nombres.** L'écart type de la moyenne vaut $0{,}00894 / \sqrt{40} \approx 0{,}001414$ mm :

$$\frac{12{,}005 - 12{,}000}{0{,}001414} \approx 3{,}54$$

**Étape 6, la décision.** $3{,}54 > 1{,}96$ : on rejette $H_0$ au seuil de 5 %. La probabilité critique vaut environ 0,0004.

**Étape 7, la division par 40.** On aurait $\sqrt{0{,}00312 / 40} \approx 0{,}00883$ mm, et une statistique de 3,58 environ, toujours au-delà de 1,96.

**Conclusion.** $\bar{x} = 12{,}005$ mm, $s \approx 0{,}00894$ mm, $Z \approx 3{,}54$ : le réglage a bougé, et la décision ne dépend pas de la division par $n$ ou par $n - 1$.

:::

```python run
from math import sqrt
from statistics import NormalDist

N = 40
SUM_X = 480.200       # mm
SUM_SQUARES = 0.00312  # mm², squared deviations from the mean
TARGET = 12.000        # mm
Z_CRIT = 1.96


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

mean = SUM_X / N
for label, divisor in (("n − 1", N - 1), ("n", N)):
    s = sqrt(SUM_SQUARES / divisor)
    z = (mean - TARGET) / (s / sqrt(N))
    print(f"division par {label} : s ≈ {fr(s, 5)} mm, Z ≈ {fr(z, 2)}, rejet : {'oui' if abs(z) > Z_CRIT else 'non'}")
s = sqrt(SUM_SQUARES / (N - 1))
z = (mean - TARGET) / (s / sqrt(N))
print(f"x̄ = {fr(mean, 3)} mm ; probabilité critique ≈ {fr(2 * (1 - NormalDist().cdf(abs(z))))}")
```

![Exercice 5 : sous H₀, Z suit la loi N(0 ; 1) ; zone d'acceptation verte entre −1,96 et 1,96 ; la valeur observée Z ≈ 3,54 (point rouge) tombe loin dans la zone de rejet](img/est-test-z.svg)

**Sur le graphe.**

- **Zone verte.** Si le réglage n'avait pas bougé, $Z$ tomberait entre −1,96 et 1,96 dans 95 % des cas.
- **Point rouge.** La valeur observée, 3,54, est au bout de la queue droite, là où la cloche est presque à zéro.
- **Interprétation.** Un tel écart arrive environ 4 fois sur 10 000 avec une machine bien réglée : on conclut au décalage.

## Exercice 6 — Choisir entre deux machines

**Difficulté : 4/5**

**Énoncé.** Une cote doit être usinée à $18{,}000 \pm 0{,}030$ mm. Deux fournisseurs proposent un centre d'usinage ; chacun usine 50 pièces d'essai :

- machine X : $\bar{x} = 18{,}002$ mm, $s = 0{,}010$ mm ;
- machine Y : $\bar{y} = 18{,}012$ mm, $s = 0{,}006$ mm.

1. Donner l'intervalle de confiance à 95 % de la moyenne de chaque machine.
2. Laquelle est centrée sur la cible ?
3. Comparer leurs dispersions $6s$ à l'intervalle de tolérance. Laquelle choisir ?

![Une cote de 18,000 ± 0,030 mm, soit de 17,970 à 18,030 mm. Deux centres d'usinage, X et Y, usinent chacun 50 pièces d'essai : X donne une moyenne de 18,002 mm avec s = 0,010 mm, Y une moyenne de 18,012 mm avec s = 0,006 mm](img/est-pivot.svg)

**Solution**

1. **Intervalles de confiance.**

   $$\text{X} : \frac{0{,}010}{\sqrt{50}} \approx 0{,}00141 \qquad 1{,}96 \times 0{,}00141 \approx 0{,}0028$$

   $$IC_X = [17{,}9992 \ ;\ 18{,}0048] \text{ mm}$$

   $$\text{Y} : \frac{0{,}006}{\sqrt{50}} \approx 0{,}00085 \qquad 1{,}96 \times 0{,}00085 \approx 0{,}0017$$

   $$IC_Y = [18{,}0103 \ ;\ 18{,}0137] \text{ mm}$$

2. **Centrage.** La cible 18,000 est dans $IC_X$ :

   $$Z_X = \frac{18{,}002 - 18{,}000}{0{,}00141} \approx 1{,}41 < 1{,}96$$

   X est centrée. La cible est hors de $IC_Y$ :

   $$Z_Y = \frac{18{,}012 - 18{,}000}{0{,}00085} \approx 14{,}1$$

   Y est décentrée de +0,012 mm, sans aucun doute.

3. **Dispersion.** L'intervalle de tolérance mesure $2 \times 0{,}030 = 0{,}060$ mm.

   $$6s_X = 6 \times 0{,}010 = 0{,}060 \text{ mm} \qquad 6s_Y = 6 \times 0{,}006 = 0{,}036 \text{ mm}$$

   X remplit exactement la tolérance : au moindre décalage, elle fera du rebut. Y n'en occupe que 60 %. Or un **décentrage se corrige** en décalant l'origine programme ; une **dispersion trop grande ne se corrige pas** par un réglage, elle demande une maintenance ou une autre machine.

```python run
from math import sqrt
for name, m, s in (("X", 18.002, 0.010), ("Y", 18.012, 0.006)):
    e = s / sqrt(50)
    print(f"{name} : IC [{m - 1.96*e:.4f} ; {m + 1.96*e:.4f}], Z = {(m - 18) / e:.1f}, 6s = {6*s:.3f}".replace(".", ","))
```

::: demonstration

**Données.** Tolérance $18{,}000 \pm 0{,}030$ mm ; 50 pièces par machine ; X : $\bar{x} = 18{,}002$, $s = 0{,}010$ ; Y : $\bar{y} = 18{,}012$, $s = 0{,}006$ (en mm).

**On cherche.** Les intervalles de confiance des moyennes, le centrage et la dispersion de chaque machine.

**Raisonnement.** Démonstration directe : les intervalles de confiance jugent le centrage, puis $6s$ comparé à la tolérance juge la dispersion.

**Étape 1, le centrage.** L'effectif $n$ est grand : on remplace $\sigma$ par $s$ dans la demi-largeur de l'intervalle :

$$d = u\,\frac{s}{\sqrt{n}}$$

La machine est dite centrée si le milieu $m$ de la tolérance est entre $\bar{x} - d$ et $\bar{x} + d$.

**Étape 2, la dispersion.** Presque toutes les pièces sont à moins de $3\sigma$ du réglage : elles occupent une largeur $6s$ environ. Elle doit rester plus petite que l'intervalle de tolérance.

**Étape 3, les demi-largeurs en nombres.** Pour X, puis pour Y :

$$1{,}96 \times \frac{0{,}010}{\sqrt{50}} \approx 0{,}0028 \text{ mm} \qquad 1{,}96 \times \frac{0{,}006}{\sqrt{50}} \approx 0{,}0017 \text{ mm}$$

Les intervalles sont $[17{,}9992 \,; 18{,}0048]$ pour X et $[18{,}0103 \,; 18{,}0137]$ pour Y.

**Étape 4, le centrage en nombres.** 18,000 est dans l'intervalle de X, à 1,41 écart type de la moyenne. Il n'est pas dans celui de Y, à 14,1 écarts types. X est centrée, Y est décentrée d'environ +0,012 mm.

**Étape 5, la dispersion en nombres.** La tolérance a une largeur de 0,060 mm. Les pièces occupent $6 \times 0{,}010 = 0{,}060$ mm pour X et $6 \times 0{,}006 = 0{,}036$ mm pour Y.

**Conclusion.** Y est plus précise ($6s_Y = 0{,}036$ mm contre $6s_X = 0{,}060$ mm) mais décentrée de +0,012 mm, ce qui se corrige par un décalage d'origine ; X est centrée mais sa dispersion remplit toute la tolérance : on choisit Y.

:::

```python run
from math import sqrt
for name, m, s in (("X", 18.002, 0.010), ("Y", 18.012, 0.006)):
    e = 1.96 * s / sqrt(50)
    print(f"{name} : IC [{m - e:.4f} ; {m + e:.4f}], contient 18 : {'oui' if m - e <= 18 <= m + e else 'non'}, 6s = {6 * s:.3f} mm".replace(".", ","))
```

![1. Intervalles de confiance des moyennes : X [17,9992 ; 18,0048] contient la cible 18,000, Y [18,0103 ; 18,0137] est loin à droite. 2. Cloches des pièces avec la tolérance 17,97 à 18,03 : X (6 × s = 0,060) remplit toute la tolérance, Y recentrée de −0,012 mm (6 × s = 0,036) tient largement dedans](img/est-graphe-ex3.svg)

**Sur le graphe.**

- **À gauche.** L'intervalle bleu de X traverse le trait de la cible ; l'intervalle orange de Y est entièrement à droite, à 0,012 mm.
- **À droite.** Y recentré de −0,012 mm : sa cloche orange, étroite, s'éteint bien avant les limites. La cloche bleue de X touche les deux limites rouges.
- **Interprétation.** Y, une fois recentré, est le meilleur fournisseur.

**Décision : on choisit la machine Y et on décale son origine programme de −0,012 mm à la réception, parce que son décentrage se corrige par un simple réglage alors que la dispersion de X ($6s = 0{,}060$ mm) remplit déjà toute la tolérance et ne se corrige pas.**

## Exercice 7 — Combien d'axes mesurer pour voir un décalage ? (exercice pivot : contrôle en production)

**Difficulté : 5/5**

**Énoncé.** Un tour produit des axes de cote cible 12,000 mm, avec $\sigma = 0{,}008$ mm. Toutes les heures, le régleur mesure $n$ axes et calcule leur moyenne $\bar{x}$ ; il déclenche une alerte si $|\bar{x} - 12{,}000| > 1{,}96\,\sigma / \sqrt{n}$. Aujourd'hui, $n = 16$. Le client exige qu'un décalage du réglage à 12,006 mm soit détecté dès le premier contrôle, avec une probabilité d'au moins 0,90.

![Exercice 7, le contrôle horaire (schéma) : toutes les heures, on mesure n axes et on calcule leur moyenne x̄ ; σ = 0,008 mm ; alerte si |x̄ − 12,000| > 1,96 σ / √n ; aujourd'hui : n = 16 ; décalage à détecter : 0,006 mm (réglage 12,006) ; exigence : alerte avec une probabilité ≥ 0,90](img/est-controle.svg)

**Rappel.** La [loi normale et l'échantillonnage](loi-normale-echantillonnage.md) : la moyenne de $n$ pièces d'un processus $\mathcal{N}(\mu \,; \sigma^2)$ suit $\mathcal{N}(\mu \,; \sigma^2 / n)$.

**Rappel.** Les [épreuves indépendantes](probabilites-conditionnelles-binomiale.md) : si un événement a la probabilité $q$ à chaque épreuve, il se produit au moins une fois en $k$ épreuves indépendantes avec la probabilité $1 - (1 - q)^k$.

1. Avec $n = 16$, donner la zone d'acceptation de $\bar{x}$.
2. Le réglage est passé à 12,006 mm. Calculer la probabilité de l'alerte au premier contrôle. L'exigence est-elle tenue ?
3. Avec $n = 16$, quelle est la probabilité que le décalage soit détecté au plus tard au deuxième contrôle ?
4. Trouver le plus petit $n$ qui tient l'exigence. On admet que $P(Z \leq 1{,}2816) = 0{,}90$, et on néglige la queue gauche.

**Solution**

1. **Zone d'acceptation.** $1{,}96 \times 0{,}008 / 4 = 0{,}00392$ mm : on accepte si $11{,}99608 \leq \bar{x} \leq 12{,}00392$.
2. **Premier contrôle.** Si $\mu = 12{,}006$, $\bar{x} \sim \mathcal{N}(12{,}006 \,; 0{,}002^2)$. L'alerte haute a pour probabilité $P(Z > -1{,}04) \approx 0{,}851$ ; la basse est négligeable. $0{,}851 < 0{,}90$ : l'exigence n'est pas tenue.
3. **Deux contrôles.** Le décalage échappe à un contrôle avec la probabilité 0,149 ; à deux contrôles indépendants, avec $0{,}149^2$. D'où $1 - 0{,}149^2 \approx 0{,}978$.
4. **Taille minimale.** Il faut $0{,}006\sqrt{n} / 0{,}008 \geq 1{,}96 + 1{,}2816$, soit $\sqrt{n} \geq 4{,}322$ et $n \geq 18{,}68$ : $n = 19$, qui donne 0,905.

::: demonstration

**Données.** $\sigma = 0{,}008$ mm ; cible $\mu_0 = 12{,}000$ mm ; alerte si $|\bar{x} - 12| > 1{,}96\,\sigma / \sqrt{n}$ ; réglage décalé $\mu_1 = 12{,}006$ mm ; exigence : probabilité d'alerte d'au moins 0,90 ; $P(Z \leq 1{,}2816) = 0{,}90$.

**On cherche.** La zone d'acceptation pour $n = 16$, la probabilité d'alerte si $\mu = \mu_1$, la probabilité de détection en deux contrôles, puis le plus petit $n$ qui tient l'exigence.

**Raisonnement.** Démonstration directe : loi de la moyenne sous le réglage décalé, standardisation, événement contraire sur deux contrôles indépendants, puis résolution d'une inéquation en $\sqrt{n}$.

**Étape 1, la zone d'acceptation.** Avec $u$ la borne du test, la limite haute est :

$$L = \mu_0 + u\,\frac{\sigma}{\sqrt{n}}$$

**Étape 2, la probabilité d'alerte.** On note $\delta = \mu_1 - \mu_0$ le décalage. Sous le réglage $\mu_1$, on standardise la limite haute :

$$P(\bar{X} > L) = P\left(Z > u - \frac{\delta\sqrt{n}}{\sigma}\right)$$

La limite basse est beaucoup plus loin de $\mu_1$ : sa probabilité est négligeable.

**Étape 3, deux contrôles.** On note $a$ la probabilité d'alerte à un contrôle. Le décalage échappe à deux contrôles indépendants avec la probabilité $(1 - a)^2$. La probabilité de le détecter est donc :

$$P_2 = 1 - (1 - a)^2$$

**Étape 4, la taille minimale.** On note $v$ la borne telle que $P(Z > -v)$ soit l'exigence. Il faut :

$$u - \frac{\delta\sqrt{n}}{\sigma} \leq -v$$

On isole $\sqrt{n}$, puis on élève au carré, tout étant positif :

$$n \geq \left(\frac{(u + v)\,\sigma}{\delta}\right)^2$$

**Étape 5, la zone d'acceptation en nombres.** L'écart type de la moyenne vaut $0{,}008 / 4 = 0{,}002$ mm, et la demi-largeur $1{,}96 \times 0{,}002 = 0{,}00392$ mm :

$$11{,}99608 \leq \bar{x} \leq 12{,}00392$$

**Étape 6, la probabilité d'alerte en nombres.** La limite haute est à :

$$\frac{12{,}00392 - 12{,}006}{0{,}002} = -1{,}04$$

L'aire à droite de $-1{,}04$ vaut environ 0,851. La limite basse est à $-4{,}96$ écarts types : négligeable.

**Étape 7, deux contrôles en nombres.**

$$1 - (1 - 0{,}851)^2 = 1 - 0{,}149^2 \approx 0{,}978$$

**Étape 8, la taille en nombres.**

$$\left(\frac{(1{,}96 + 1{,}2816) \times 0{,}008}{0{,}006}\right)^2 \approx 4{,}322^2 \approx 18{,}68$$

Le plus petit entier est 19. Contrôle : avec 19 axes, la limite haute est à $-1{,}309$ écart type, et l'alerte a une probabilité d'environ 0,905.

**Conclusion.** Avec 16 axes, l'alerte n'a que 0,851 de chances de se déclencher au premier contrôle, et 0,978 en deux contrôles. Pour tenir 0,90 dès le premier contrôle, il faut mesurer 19 axes par heure.

:::

```python run
from math import sqrt, ceil
from statistics import NormalDist

SIGMA = 0.008      # mm
TARGET = 12.000    # mm
SHIFTED = 12.006   # mm
Z_ALERT = 1.96
REQUIRED = 0.90
CURRENT_N = 16

z = NormalDist()


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


def alert_probability(n):
    se = SIGMA / sqrt(n)
    high, low = TARGET + Z_ALERT * se, TARGET - Z_ALERT * se
    shifted = NormalDist(SHIFTED, se)
    return (1 - shifted.cdf(high)) + shifted.cdf(low)

p_16 = alert_probability(CURRENT_N)
print(f"n = {CURRENT_N} : zone d'acceptation ± {fr(Z_ALERT * SIGMA / sqrt(CURRENT_N), 5)} mm ; alerte ≈ {fr(p_16)}")
print(f"détection en au plus 2 contrôles ≈ {fr(1 - (1 - p_16) ** 2)}")
root = (Z_ALERT + z.inv_cdf(REQUIRED)) * SIGMA / (SHIFTED - TARGET)
n_min = ceil(root ** 2)
print(f"√n ≥ {fr(root)} ; n ≥ {fr(root ** 2, 2)} : n = {n_min}, alerte ≈ {fr(alert_probability(n_min))}")
```

![Exercice 7 : probabilité de déclencher l'alerte au premier contrôle quand le réglage est décalé de 0,006 mm, en fonction du nombre n d'axes mesurés, de 1 à 40 ; n = 16 : 0,851, sous l'exigence 0,90 ; n = 19 : 0,905, au-dessus](img/est-puissance.svg)

**Sur le graphe.**

- **Courbe bleue.** La probabilité d'alerte, calculée pour chaque $n$ : plus on mesure d'axes, plus la moyenne est précise et plus le décalage se voit.
- **Point orange.** Le contrôle actuel, 16 axes, reste sous la ligne rouge des 0,90.
- **Point vert.** Avec 19 axes, la courbe passe la ligne : 0,905.
- **Interprétation.** Trois mesures de plus par heure suffisent ; la courbe s'aplatit ensuite, et mesurer 40 axes n'apporterait presque rien.

**Décision : on passe de 16 à 19 axes mesurés par contrôle horaire ; un décalage de 0,006 mm est alors détecté dès le premier contrôle avec une probabilité de 0,905.**

# Ce qu'il faut retenir

- Intervalle de confiance à 95 % d'une moyenne :
  - $\boldsymbol{IC_{95} = \bar{x} \pm 1{,}96\,\frac{\sigma}{\sqrt{n}}}$
- Variance estimée sur l'échantillon :
  - $\boldsymbol{s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2}$
- Intervalle de confiance d'une fréquence :
  - $\boldsymbol{IC_{95} = f \pm 1{,}96\sqrt{\frac{f(1-f)}{n}}}$
- Test sur une moyenne : on rejette $H_0$ si $\boldsymbol{|Z| > 1{,}96}$, avec :
  - $\boldsymbol{Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}}$
- Image mentale : vingt intervalles qui bougent autour d'un réglage fixe ; dix-neuf le contiennent.
- En GMP : vérifier un réglage, estimer un taux de rebut, recevoir une machine ; le décentrage se règle, la dispersion non.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Encadrer le vrai réglage | $\bar{x} \pm 1{,}96\,\sigma/\sqrt{n}$ | Les formules, exercice 1 |
| Estimer la variance | $s^2$, division par $n - 1$ | Les formules, exercice 5 |
| Estimer un taux de rebut | $f \pm 1{,}96\sqrt{f(1-f)/n}$ | Exercices 2 et 4 |
| Choisir la taille d'échantillon | $n = 1{,}96^2 f(1-f)/e^2$ | Exercice 2 |
| Tester un réglage | $Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$, seuil 1,96 | Exercices 3 et 5 |
| Voir un décalage à coup sûr | probabilité d'alerte sous le réglage décalé, choix de $n$ | Exercice 7 |
| Recevoir une machine | centrage par IC, dispersion par $6s$ | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Stéphane Ducay, *Estimation, intervalle de confiance, test statistique*, université de Picardie, 2011-2012](https://www.lamfa.u-picardie.fr/ducay/Statistiques%2020112012/Cours%208.pdf) : preuves « D'où vient l'intervalle de confiance », « Pourquoi n − 1 », « Le risque de rejeter à tort ».
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : preuve « L'écart type d'une fréquence ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Estimer une proportion par un intervalle de confiance](https://youtu.be/cU5cJlCVAM8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Taille d'échantillon suffisante pour estimer une proportion](https://youtu.be/ogmMVpkBVgs)
- [YouTube — intervalle de confiance et estimation](https://www.youtube.com/results?search_query=intervalle+de+confiance+estimation+cours)
- [YouTube — test d'hypothèse sur une moyenne](https://www.youtube.com/results?search_query=test+d%27hypoth%C3%A8se+moyenne+loi+normale)
- [YouTube — pourquoi diviser par n − 1](https://www.youtube.com/results?search_query=variance+%C3%A9chantillon+n-1+pourquoi)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
