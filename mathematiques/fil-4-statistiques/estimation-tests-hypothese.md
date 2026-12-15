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

## L'intervalle de confiance d'une fréquence

Sur $n$ pièces dont une proportion $f$ est défectueuse, le vrai taux de rebut $p$ est encadré à 95 % par

$$IC_{95} = \left[f - 1{,}96\sqrt{\frac{f(1-f)}{n}} \ ;\ f + 1{,}96\sqrt{\frac{f(1-f)}{n}}\right]$$

C'est la même formule que pour une moyenne : l'écart type d'un nombre de défectueuses $\sqrt{np(1-p)}$ (loi binomiale), divisé par $n$, donne celui d'une fréquence. L'exercice 1 en trace la demi-largeur en fonction de $n$.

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
print(f"écart type de la moyenne : {e:.4f} mm")
print(f"IC 95 % : [{xbar - 1.96*e:.3f} ; {xbar + 1.96*e:.3f}]")
print(f"Z = {(xbar - target) / e:.1f}")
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

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Intervalle de confiance d'un taux de rebut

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

**Étape 1.** Fréquence observée :

$$f = \frac{28}{400} = 0{,}07$$

**Étape 2.** Avec $n \geq 30$, $nf \geq 5$ et $n(1 - f) \geq 5$, l'intervalle de confiance à 95 % est $f \pm 1{,}96\sqrt{\frac{f(1-f)}{n}}$, de demi-largeur

$$1{,}96 \times \sqrt{\frac{0{,}07 \times 0{,}93}{400}} \approx 0{,}025$$

d'où $IC_{95} = [0{,}045 \,; 0{,}095]$.

**Étape 3.** On résout $1{,}96\sqrt{\frac{0{,}0651}{n}} \leq 0{,}0125$ :

$$n \geq \frac{1{,}96^2 \times 0{,}0651}{0{,}0125^2} \approx 1600{,}6$$

**Conclusion.** $f = 0{,}07$, $IC_{95} = [0{,}045 \,; 0{,}095]$, et il faut contrôler au moins 1601 pièces (environ quatre fois plus) pour une demi-largeur de 0,0125.

:::

```python run
import math
f, n = 28 / 400, 400
e = 1.96 * math.sqrt(f * (1 - f) / n)
print(f"f = {f}, IC = [{f - e:.3f} ; {f + e:.3f}]")
print("n mini :", math.ceil(1.96 ** 2 * f * (1 - f) / 0.0125 ** 2))
```

![Demi-largeur de l'intervalle d'une fréquence f = 0,07 en fonction de n : ≈ ±0,0500 pour n = 100, ≈ ±0,0250 pour n = 400, ≈ ±0,0125 pour n = 1600](img/est-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** C'est $1{,}96\sqrt{0{,}07 \times 0{,}93/n}$, une fonction en $1/\sqrt{n}$.
- **Points.** $n = 400$ donne $\approx \pm 0{,}025$ ; pour $\pm 0{,}0125$, il faut $n \approx 1600$.
- **Interprétation.** La courbe s'aplatit : chaque gain de précision coûte de plus en plus de pièces.

## Exercice 2 — Le réglage a-t-il bougé ?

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
print(f"Z = {Z:.2f}, probabilité bilatérale = {p:.4f}")
```

::: demonstration

**Données.** $n = 16$ axes, $\sigma = 0{,}008$ mm connu, $\bar{x} = 12{,}005$ mm, valeur de référence $\mu_0 = 12{,}000$ mm, seuil 5 %.

**On cherche.** Si l'on rejette l'hypothèse $H_0 : \mu = 12{,}000$.

**Raisonnement.** Démonstration directe : sous $H_0$, on calcule la statistique du test, puis on applique la règle de décision.

**Étape 1.** Sous $H_0$, $\bar{X}$ suit $\mathcal{N}\left(12{,}000 \,; \frac{\sigma^2}{n}\right)$, d'écart type

$$\frac{0{,}008}{\sqrt{16}} = 0{,}002 \text{ mm}$$

**Étape 2.** Statistique du test :

$$Z = \frac{12{,}005 - 12{,}000}{0{,}002} = 2{,}5$$

**Étape 3.** Règle de décision au seuil 5 % (test bilatéral) : on rejette $H_0$ si $|Z| > 1{,}96$. Ici $2{,}5 > 1{,}96$. La probabilité critique vaut $2 \times (1 - \Phi(2{,}5)) \approx 0{,}0124$.

**Conclusion.** Comme $Z = 2{,}5 > 1{,}96$, on rejette $H_0$ au seuil de 5 % : le réglage a bougé, on le corrige de −0,005 mm.

:::

```python run
from statistics import NormalDist
Z = (12.005 - 12.000) / (0.008 / 16 ** 0.5)
print("Z =", round(Z, 2), " rejet :", abs(Z) > 1.96, " probabilité critique :", round(2 * (1 - NormalDist().cdf(abs(Z))), 4))
```

![Courbe N(0 ; 1) avec les zones de rejet rouges au-delà de ±1,96 et un trait violet en Z = 2,5, dans la zone de rejet ; la queue au-delà de 2,5 vaut ≈ 0,0062](img/est-graphe-ex2.svg)

**Sur le graphe.**

- **Trait violet.** À $Z = 2{,}5$, il tombe dans la zone de rejet de droite, au-delà de 1,96.
- **Aire violette.** $\approx 0{,}62$ % : la probabilité d'un écart aussi grand vers le haut si le réglage était resté sur 12,000.
- **Interprétation.** C'est trop faible pour croire au hasard : on rejette $H_0$.

## Exercice 3 — Choisir entre deux machines (exercice pivot : réception d'un investissement)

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
    print(f"{name} : IC [{m - 1.96*e:.4f} ; {m + 1.96*e:.4f}], Z = {(m - 18) / e:.1f}, 6s = {6*s:.3f}")
```

::: demonstration

**Données.** Tolérance $18{,}000 \pm 0{,}030$ mm ; 50 pièces par machine ; X : $\bar{x} = 18{,}002$, $s = 0{,}010$ ; Y : $\bar{y} = 18{,}012$, $s = 0{,}006$ (en mm).

**On cherche.** Les intervalles de confiance des moyennes, le centrage et la dispersion de chaque machine.

**Raisonnement.** Démonstration directe : les intervalles de confiance jugent le centrage, puis $6s$ comparé à la tolérance juge la dispersion.

**Étape 1.** Avec $n = 50$ grand, l'intervalle de confiance à 95 % de la moyenne est $\bar{x} \pm 1{,}96 \frac{s}{\sqrt{n}}$ :

$$IC_X = [17{,}9992 \,; 18{,}0048] \qquad IC_Y = [18{,}0103 \,; 18{,}0137]$$

**Étape 2.** 18,000 appartient à $IC_X$ ($Z_X \approx 1{,}41$) mais pas à $IC_Y$ ($Z_Y \approx 14{,}1$) : X est centrée, Y est décentrée d'environ +0,012 mm.

**Étape 3.** Dispersions comparées à l'intervalle de tolérance, de largeur 0,060 mm : $6s_X = 0{,}060$ mm et $6s_Y = 0{,}036$ mm.

**Conclusion.** Y est plus précise ($6s_Y = 0{,}036$ mm contre $6s_X = 0{,}060$ mm) mais décentrée de +0,012 mm, ce qui se corrige par un décalage d'origine ; X est centrée mais sa dispersion remplit toute la tolérance : on choisit Y.

:::

```python run
from math import sqrt
for name, m, s in (("X", 18.002, 0.010), ("Y", 18.012, 0.006)):
    e = 1.96 * s / sqrt(50)
    print(f"{name} : IC [{m - e:.4f} ; {m + e:.4f}], contient 18 : {m - e <= 18 <= m + e}, 6s = {6 * s:.3f} mm")
```

![1. Intervalles de confiance des moyennes : X [17,9992 ; 18,0048] contient la cible 18,000, Y [18,0103 ; 18,0137] est loin à droite. 2. Cloches des pièces avec la tolérance 17,97 à 18,03 : X (6 × s = 0,060) remplit toute la tolérance, Y recentrée de −0,012 mm (6 × s = 0,036) tient largement dedans](img/est-graphe-ex3.svg)

**Sur le graphe.**

- **À gauche.** L'intervalle bleu de X traverse le trait de la cible ; l'intervalle orange de Y est entièrement à droite, à 0,012 mm.
- **À droite.** Y recentré de −0,012 mm : sa cloche orange, étroite, s'éteint bien avant les limites. La cloche bleue de X touche les deux limites rouges.
- **Interprétation.** Y, une fois recentré, est le meilleur fournisseur.

**Décision : on choisit la machine Y et on décale son origine programme de −0,012 mm à la réception, parce que son décentrage se corrige par un simple réglage alors que la dispersion de X ($6s = 0{,}060$ mm) remplit déjà toute la tolérance et ne se corrige pas.**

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
| Encadrer le vrai réglage | $\bar{x} \pm 1{,}96\,\sigma/\sqrt{n}$ | Les formules |
| Estimer la variance | $s^2$, division par $n - 1$ | Les formules |
| Estimer un taux de rebut | $f \pm 1{,}96\sqrt{f(1-f)/n}$ | Exercice 1 |
| Choisir la taille d'échantillon | $n = 1{,}96^2 f(1-f)/e^2$ | Exercice 1 |
| Tester un réglage | $Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$, seuil 1,96 | Exercice 2 |
| Recevoir une machine | centrage par IC, dispersion par $6s$ | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Estimer une proportion par un intervalle de confiance](https://youtu.be/cU5cJlCVAM8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Taille d'échantillon suffisante pour estimer une proportion](https://youtu.be/ogmMVpkBVgs)
- [YouTube — intervalle de confiance et estimation](https://www.youtube.com/results?search_query=intervalle+de+confiance+estimation+cours)
- [YouTube — test d'hypothèse sur une moyenne](https://www.youtube.com/results?search_query=test+d%27hypoth%C3%A8se+moyenne+loi+normale)
- [YouTube — pourquoi diviser par n − 1](https://www.youtube.com/results?search_query=variance+%C3%A9chantillon+n-1+pourquoi)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
