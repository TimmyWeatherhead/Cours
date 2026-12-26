---
id: Timmy-TEC-TLE-QMET-001
titre: Qualité : maîtrise statistique des procédés, capabilité, plans d'expériences
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, qualité, MSP, carte de contrôle, loi normale, capabilité, Cp, Cpk, plan d'expériences, 2^k]
ordre: 4
resume: Prouver qu'un procédé est maîtrisé, c'est suivre des échantillons sur une carte de contrôle, puis comparer sa dispersion à la tolérance du client. Quand le procédé se dérègle, un plan d'expériences montre le réglage qui compte. Fil rouge : la masse des cartons, 12,00 kg à 0,30 kg près.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) · [mesures et incertitudes GUM (1re)](../technologie-premiere/07-mesures-incertitudes-gum.md) · [capteurs et métrologie (1re)](../technologie-premiere/05-capteurs-metrologie.md) · **Sert à** : [sécurité des machines : ISO 12100, ISO 13849 (ch. 5)](05-securite-machines-iso.md) · [industrie 4.0 : supervision, MES (ch. 9)](09-industrie-4-0-iot.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · mesure et incertitudes : série de mesures, moyenne, écart type et variabilité ; lois à densité

> **Au-delà du programme** · Les cartes de contrôle, les indices de capabilité et les plans d'expériences sont étudiés après le bac, notamment en BUT.

**À la fin de ce cours, vous saurez :**

- lire une carte de contrôle et réagir à une alerte ;
- calculer une moyenne et une étendue (exercice 1) ;
- calculer des limites de contrôle et un écart type (exercices 2, 3 et 7) ;
- juger si un procédé tient sa tolérance (exercices 4, 5 et 7) ;
- calculer l'effet d'un réglage (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La MSP suit le procédé avec des cartes de contrôle

Un procédé varie toujours un peu : matière, réglage, usure. La **MSP** (maîtrise statistique des procédés) sépare deux sortes de variations. La **variation normale** vient de nombreuses petites causes, au hasard. La **variation spéciale** a une cause précise, qu'il faut trouver.

On prélève régulièrement de petits échantillons. La **carte de contrôle** montre leur moyenne $\bar{x}$, et une seconde carte montre leur étendue $R$. Un point hors des limites est une alerte. Ce n'est pas forcément un rebut.

![Carte de 25 moyennes d'échantillons autour de 12,02 kg, entre les limites 11,916 et 12,124 kg ; l'échantillon 19 passe sous la limite basse et déclenche une alerte](img/04-carte-xbar.svg)

::: facile
Un procédé varie toujours un peu.
La carte de contrôle trace la moyenne.
Les limites de contrôle encadrent la variation normale.
Un point hors limites : on cherche la cause.
La pièce peut être encore bonne.
:::

## La capabilité compare la dispersion du procédé aux tolérances

La **capabilité** mesure si le procédé (sa dispersion $6\sigma$) tient dans la tolérance $[L_{inf}\,;\,L_{sup}]$ : **Cp** compare la largeur de la tolérance à la dispersion. **Cpk** tient aussi compte du centrage.

Beaucoup de clients demandent un indice de 1,33 au moins, parfois 1,67. En dessous, le risque de livrer des pièces hors tolérance est jugé trop grand.

::: facile
La tolérance est la place permise par le client.
La dispersion est la place prise par le procédé.
Le procédé doit tenir largement dans la tolérance.
Il doit aussi être bien centré.
On vise un indice de 1,33 au moins.
:::

## Le plan d'expériences 2^k trouve les facteurs influents

Pour régler un procédé, on fait varier $k$ facteurs, chacun à 2 niveaux : bas et haut. Le **plan factoriel complet $2^k$** essaie toutes les combinaisons. L'**effet** d'un facteur est la moyenne des réponses au niveau haut, moins la moyenne au niveau bas.

Il y a **interaction** quand l'effet d'un facteur dépend du niveau d'un autre. On ne garde que les effets nettement plus grands que l'erreur de mesure.

::: facile
On change plusieurs réglages, selon un plan.
Chaque réglage a 2 positions : bas et haut.
On mesure le résultat à chaque essai.
On compare les moyennes.
On trouve ainsi le réglage qui compte.
:::

> **À retenir** : maîtriser un procédé, c'est le suivre avec des cartes de contrôle. On prouve ensuite qu'il tient la tolérance, avec un Cpk de 1,33 au moins.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Moyenne d'un échantillon | $\bar{x}$ | $\bar{x} = \dfrac{1}{n}\sum x_i$ | unité mesurée |
| Étendue d'un échantillon | $R$ | $R = x_{max} - x_{min}$ | unité mesurée |
| Écart type (procédé) | $\sigma$ | $\sigma \approx \dfrac{\bar{R}}{d_2}$ (n=5 : $d_2 = 2{,}326$) | unité mesurée |
| Limites de contrôle X̄ | $LSC$, $LIC$ | $LSC = \bar{\bar{x}} + A_2 \bar{R}$ ; $LIC = \bar{\bar{x}} - A_2 \bar{R}$ (n=5 : $A_2 = 0{,}577$) | unité mesurée |
| Capabilité potentielle | $C_p$ | $C_p = \dfrac{L_{sup} - L_{inf}}{6\sigma}$ | sans unité |
| Capabilité réelle | $C_{pk}$ | $C_{pk} = \min\left( \dfrac{L_{sup} - \bar{\bar{x}}}{3\sigma} ; \dfrac{\bar{\bar{x}} - L_{inf}}{3\sigma} \right)$ | sans unité |
| Effet d'un facteur (plan 2^k) | $E_j$ | $E_j = \bar{y}_{+} - \bar{y}_{-}$ | unité de la réponse |

## Les limites de contrôle de la carte X̄

Sur $m$ échantillons de taille $n = 5$, la moyenne globale $\bar{\bar{x}}$ et l'étendue moyenne $\bar{R}$ donnent :

$$LSC = \bar{\bar{x}} + A_2\,\bar{R} \qquad LIC = \bar{\bar{x}} - A_2\,\bar{R} \qquad \sigma \approx \frac{\bar{R}}{d_2}$$

**Ce que cela représente.**

- **Données.** Masse des cartons : $m = 25$ échantillons de $n = 5$ ; $\bar{\bar{x}} = 12{,}02\,\text{kg}$, $\bar{R} = 0{,}18\,\text{kg}$, tolérance $[11{,}70\,;\,12{,}30]\,\text{kg}$.
- **Résultat.** $LSC = 12{,}02 + 0{,}577 \times 0{,}18 = 12{,}124\,\text{kg}$ ; $LIC = 11{,}916\,\text{kg}$ ; $\sigma = 0{,}18/2{,}326 = 0{,}0774\,\text{kg}$.
- **Interprétation.** Tant que les $\bar{x}$ restent entre 11,916 et 12,124 kg, le procédé est stable : seules les petites causes normales agissent.

::: demonstration Limites de contrôle de la carte X̄
**Données.** $m$ échantillons de $n = 5$, $\bar{\bar{x}}$, $\bar{R}$, constantes $A_2 = 0{,}577$, $d_2 = 2{,}326$ (n = 5).

**On cherche.** $LSC$, $LIC$, $\sigma$.

**Raisonnement.** Démonstration directe : l'écart type de la moyenne de $n$ mesures vaut $\sigma/\sqrt{n}$. On place les limites à 3 de ces écarts types. Par hasard, une moyenne en sort moins de 3 fois sur 1 000.
**Étape 1, écart type des moyennes.** $\sigma_{\bar{x}} = \sigma/\sqrt{5}$.
**Étape 2, limites à 3 écarts types.** $LSC/LIC = \bar{\bar{x}} \pm 3\sigma_{\bar{x}} = \bar{\bar{x}} \pm A_2 \bar{R}$ avec $A_2 = 3/(\sqrt{5}\,d_2) = 0{,}577$.
**Étape 3, écart type du procédé.** $\sigma = \bar{R}/d_2$.
:::: calcul Limites et écart type (n = 5)
- [4] sigma_xbar = sigma / racine(5).
- [4] LSC = xbarre + 3 sigma_xbar = xbarre + A2 Rbar, A2 = 0,577.
- [3] LSC = 12,02 + 0,577 x 0,18 = 12,124 kg ; LIC = 11,916 kg.
- [2] sigma = Rbar / d2 = 0,18 / 2,326 = 0,0774 kg.
- [1] LSC = 12,124 kg ; LIC = 11,916 kg ; sigma = 0,0774 kg.
::::

**Conclusion.** $LSC = 12{,}124\,\text{kg}$, $LIC = 11{,}916\,\text{kg}$, $\sigma = 0{,}0774\,\text{kg}$. Analyse d'unités : kg ✓.

**Source.** [Virginie Mas-Leroux et Monique Pontier, *Maîtrise statistique des procédés*, université Paul Sabatier, 2007-2008](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf)
:::

## Les indices de capabilité Cp et Cpk

$$C_p = \frac{L_{sup} - L_{inf}}{6\sigma} \qquad C_{pk} = \min\left( \frac{L_{sup} - \bar{\bar{x}}}{3\sigma} ; \frac{\bar{\bar{x}} - L_{inf}}{3\sigma} \right)$$

**Ce que cela représente.**

- **Données.** Tolérance $[11{,}70\,;\,12{,}30]\,\text{kg}$ (soit $12{,}00 \pm 0{,}30\,\text{kg}$) ; $\bar{\bar{x}} = 12{,}02\,\text{kg}$ ; $\sigma = 0{,}0774\,\text{kg}$.
- **Résultat.** $C_p = \dfrac{0{,}60}{6 \times 0{,}0774} = \dfrac{0{,}60}{0{,}4644} = 1{,}292$ ; $C_{pk} = \min\left(\dfrac{12{,}30 - 12{,}02}{3 \times 0{,}0774} ; \dfrac{12{,}02 - 11{,}70}{3 \times 0{,}0774}\right) = \min(1{,}206 ; 1{,}378) = 1{,}206$.
- **Interprétation.** $C_p = 1{,}29 < 1{,}33$ : la dispersion est trop grande pour la tolérance, même parfaitement centré. $C_{pk} = 1{,}21$ le confirme : le procédé n'est pas capable. Il faut réduire $\sigma$, ou discuter la tolérance avec le client.

## L'effet d'un facteur dans un plan 2^k

En plan factoriel complet $2^k$ (chaque combinaison des niveaux testée), l'effet du facteur $j$ vaut :

$$E_j = \bar{y}_{j+} - \bar{y}_{j-}$$

**Ce que cela représente.**

- **Données.** Cartons lâchés sur 1 000. A : dépression des ventouses (0,5 ou 0,7 bar). B : durée d'aspiration (0,3 ou 0,5 s). Réponses : A−B− = 8 ; A+B− = 3 ; A−B+ = 6 ; A+B+ = 2.
- **Résultat.** $E_A = \dfrac{(3+2) - (8+6)}{2} = -5{,}0$ ; $E_B = \dfrac{(6+2) - (8+3)}{2} = -1{,}5$ ; interaction $E_{AB} = \dfrac{(8+2) - (3+6)}{2} = +0{,}5$.
- **Interprétation.** L'effet de A domine : avec 0,7 bar, on lâche 5 cartons de moins sur 1 000. L'interaction est faible (0,5).

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $\bar{x}$, $\bar{\bar{x}}$ | moyenne d'un échantillon, moyenne globale | 12,02 kg |
| $R$, $\bar{R}$ | étendue, étendue moyenne | 0,18 kg |
| $LSC$, $LIC$ | limites de contrôle X̄ | 12,124 / 11,916 kg |
| $\sigma$ | écart type du procédé | 0,0774 kg |
| $C_p$, $C_{pk}$ | capabilité potentielle / réelle | 1,29 ; 1,21 |
| $E_j$ | effet du facteur j (plan 2^k) | −5,0 cartons sur 1 000 |

## Le regard du Système international

Les grandeurs de la qualité s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute les unités dérivées. le mètre cube pour un volume, par exemple. Une cote en millimètres se convertit : $1\text{ mm} = 10^{-3}\,\text{m}$.

**La cote du carton, convertie en SI.** Le carton fait $600\,\text{mm} \times 400\,\text{mm} \times 200\,\text{mm}$ : en mètres, $0{,}600\,\text{m} \times 0{,}400\,\text{m} \times 0{,}200\,\text{m}$. Son volume :

$$V = 0{,}600 \times 0{,}400 \times 0{,}200 = 0{,}048\,\text{m}^{3}$$

et sa masse volumique apparente, avec $m = 12\,\text{kg}$ :

$$\rho = \frac{m}{V} = \frac{12}{0{,}048} = 250\,\text{kg/m}^{3}$$

**La tolérance de masse, en kg.** Le CdCF donne $12{,}00\,\text{kg} \pm 0{,}30\,\text{kg}$, soit $[11{,}70\,;\,12{,}30]\,\text{kg}$ ; la largeur de tolérance $\Delta = 0{,}60\,\text{kg}$ s'utilise telle quelle (même unité kg que $\sigma$) dans $C_p = \Delta/(6\sigma)$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\bar{x} = \frac{1}{n}\sum x_i$ | $x_i$ en kg | kg ✓ |
| $LSC = \bar{\bar{x}} + A_2 \bar{R}$ | kg, $A_2$ sans unité | kg ✓ |
| $\sigma = \bar{R}/d_2$ | kg, $d_2$ sans unité | kg ✓ |
| $C_p = (L_{sup}-L_{inf})/(6\sigma)$ | kg / kg | sans unité ✓ |
| $C_{pk} = \min((L_{sup}-\bar{\bar{x}})/(3\sigma), ...)$ | kg / kg | sans unité ✓ |
| $E_j = \bar{y}_{+} - \bar{y}_{-}$ | unité de la réponse (ici rebuts/1 000) | unité de y ✓ |
| $\rho = m/V$ | kg / m³ | $\text{kg/m}^{3}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (mm → m), puis calculer en unités SI (ici le kg).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : étalonnage,<br/>incertitudes"] --> B["1re : incertitudes GUM<br/>(budget)"]
    B --> C["Tle : MSP, capabilité,<br/>plans 2^k"]
    C --> D["Sécurité machines<br/>ISO 13849 (ch. 5)"]
    C --> E["Industrie 4.0 : MES,<br/>SPC en ligne (ch. 9)"]
```

En 2de, l'[étalonnage](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) donnait la droite de correction d'un capteur ; en 1re, le [budget d'incertitudes GUM](../technologie-premiere/07-mesures-incertitudes-gum.md) chiffrait l'incertitude d'une mesure. Ce chapitre passe à l'échelle du **procédé** : cartes de contrôle, capabilité, plans d'expériences. La carte de contrôle sera tenue automatiquement par un logiciel au [chapitre 9](09-industrie-4-0-iot.md).

# Exemple travaillé

**La ligne de cartons est-elle capable ?** On prélève $m = 25$ échantillons de $n = 5$ cartons ; $\bar{\bar{x}} = 12{,}02\,\text{kg}$, $\bar{R} = 0{,}18\,\text{kg}$. Tolérance du CdCF : $12{,}00 \pm 0{,}30\,\text{kg}$. Calculer $\sigma$, $C_p$, $C_{pk}$ et conclure.

**Étape 1, l'écart type du procédé.**

$$\sigma = \frac{\bar{R}}{d_2} = \frac{0{,}18}{2{,}326} = 0{,}07738\,\text{kg} \approx 0{,}0774\,\text{kg}$$

**Étape 2, Cp.**

$$C_p = \frac{12{,}30 - 11{,}70}{6 \times 0{,}07738} = \frac{0{,}60}{0{,}4643} = 1{,}292$$

**Étape 3, Cpk.**

$$C_{pk} = \min\left( \frac{12{,}30 - 12{,}02}{3 \times 0{,}07738} ; \frac{12{,}02 - 11{,}70}{3 \times 0{,}07738} \right) = \min(1{,}206 ; 1{,}378) = 1{,}206$$

**Étape 4, conclure.** $C_{pk} = 1{,}21 < 1{,}33$ : le procédé **n'est pas capable** ; avec une loi normale, environ 17 cartons sur 100 000 sortent de la tolérance. Il faut réduire la dispersion, ou élargir la tolérance avec le client.

**Vérification.** $C_{pk}$ n'est jamais plus grand que $C_p$. Ici, il est plus petit, car la moyenne 12,02 kg n'est pas au centre 12,00 kg ✓.

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

d2 = 2.326
sigma = 0.18 / d2
cp = 0.60 / (6 * sigma)
cpk = min((12.30 - 12.02) / (3 * sigma), (12.02 - 11.70) / (3 * sigma))
print("sigma =", fr(sigma, 4), "kg ; Cp =", fr(cp, 3), "; Cpk =", fr(cpk, 3),
      "→ < 1,33 : procédé non capable")
```

![Courbe en cloche centrée sur 12,02 kg entre les tolérances 11,70 et 12,30 kg ; il reste 0,28 kg jusqu'au maxi, pour trois écarts types de 0,232 kg ; Cpk vaut 1,21](img/04-carte-capa.svg)

**Sur le schéma.**

- **Lecture.** La cloche montre la répartition des masses. Son sommet est à 12,02 kg. Il reste 0,28 kg jusqu'à la limite haute, pour trois écarts types de 0,232 kg.
- **Interprétation.** Le rapport $0{,}28/0{,}232 = 1{,}21$ est le $C_{pk}$ de l'étape 3 ✓. Pour atteindre 1,33, il faut centrer la cloche sur 12,00 kg et ramener $\sigma$ à $0{,}30/4 = 0{,}075\,\text{kg}$ au plus.

# Pièges classiques

> **Piège classique** : confondre limite de contrôle et tolérance. La carte dit si le procédé est **stable** ; la capabilité dit s'il est **capable**. Un procédé peut être stable sans être capable. **Détection** : les limites de contrôle viennent des mesures, la tolérance vient du client.

> **Piège n°2** : confondre Cp et Cpk. $C_p$ suppose le procédé parfaitement centré ; $C_{pk}$ mesure le centrage réel. Ici $C_p = 1{,}29$ et $C_{pk} = 1{,}21$ : le léger décentrage (12,02 au lieu de 12,00) fait perdre 0,08. **Détection** : toujours calculer $C_{pk}$, c'est lui qui compte pour le client.

> **Piège n°3** : tirer des conclusions d'un plan d'expériences sans répétition. Avec un seul essai par combinaison, on ne sait pas si l'écart vient du réglage ou de l'erreur de mesure. **Détection** : refaire chaque essai au moins 2 fois.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Moyenne et étendue

**Difficulté : 1/5**

Un échantillon de 5 masses de cartons (en kg) : 11,9 ; 12,1 ; 12,0 ; 12,2 ; 11,8. Calculer $\bar{x}$ et $R$.

**Solution**

$$\bar{x} = \frac{11{,}9 + 12{,}1 + 12{,}0 + 12{,}2 + 11{,}8}{5} = \frac{60{,}0}{5} = 12{,}0\,\text{kg} \; ; \; R = 12{,}2 - 11{,}8 = 0{,}4\,\text{kg}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
xs = [11.9, 12.1, 12.0, 12.2, 11.8]
print("moyenne =", fr(sum(xs) / len(xs), 2), "kg ; etendue R =",
      fr(max(xs) - min(xs), 2), "kg")
```

::: demonstration
**Données.** Cinq masses en kg.

**On cherche.** $\bar{x}$ et $R$.

**Raisonnement.** Démonstration directe : définitions de la moyenne et de l'étendue.

**Conclusion.** $\bar{x} = 12{,}0\,\text{kg}$ ; $R = 0{,}4\,\text{kg}$. Analyse d'unités : kg ✓.
:::

## Exercice 2 — Limites de contrôle X̄

**Difficulté : 2/5**

$\bar{\bar{x}} = 50{,}10\,\text{mm}$, $\bar{R} = 0{,}20\,\text{mm}$, échantillons de $n = 5$ ($A_2 = 0{,}577$). Calculer $LSC$ et $LIC$.

**Solution**

$$LSC = 50{,}10 + 0{,}577 \times 0{,}20 = 50{,}215\,\text{mm} \; ; \; LIC = 50{,}10 - 0{,}115 = 49{,}985\,\text{mm}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
A2 = 0.577
print("LSC =", fr(50.10 + A2 * 0.20, 3), "mm ; LIC =",
      fr(50.10 - A2 * 0.20, 3), "mm")
```

::: demonstration
**Données.** $\bar{\bar{x}} = 50{,}10\,\text{mm}$, $\bar{R} = 0{,}20\,\text{mm}$, $A_2 = 0{,}577$.

**On cherche.** $LSC$, $LIC$.

**Raisonnement.** Démonstration directe : $LSC/LIC = \bar{\bar{x}} \pm A_2 \bar{R}$.

**Conclusion.** $LSC = 50{,}215\,\text{mm}$ ; $LIC = 49{,}985\,\text{mm}$. Analyse d'unités : mm ✓.
:::

## Exercice 3 — Écart type du procédé

**Difficulté : 3/5**

$\bar{R} = 0{,}40\,\text{mm}$ pour des échantillons de $n = 5$ ($d_2 = 2{,}326$). Calculer $\sigma$.

**Solution**

$$\sigma = \frac{0{,}40}{2{,}326} = 0{,}1719\,\text{mm} \approx 0{,}172\,\text{mm}$$

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("sigma = 0,40 / 2,326 =", fr(0.40 / 2.326, 4), "mm")
```

::: demonstration
**Données.** $\bar{R} = 0{,}40\,\text{mm}$, $d_2 = 2{,}326$.

**On cherche.** $\sigma$.

**Raisonnement.** Démonstration directe : $\sigma = \bar{R}/d_2$.

**Conclusion.** $\sigma = 0{,}172\,\text{mm}$. Analyse d'unités : mm ✓.
:::

## Exercice 4 — Cp simple

**Difficulté : 3/5**

Tolérance $[99{,}0\,;\,101{,}0]\,\text{mm}$ (largeur 2,0 mm), $\sigma = 0{,}25\,\text{mm}$. Calculer $C_p$. Le procédé est-il capable ?

**Solution**

$$C_p = \frac{101{,}0 - 99{,}0}{6 \times 0{,}25} = \frac{2{,}0}{1{,}5} = 1{,}333 \geq 1{,}33 \;✓ \;\text{capable (juste)}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("Cp = 2,0 / (6 x 0,25) =", fr(2.0 / (6 * 0.25), 3),
      "→ capable (>= 1,33)")
```

::: demonstration
**Données.** Tolérance de largeur 2,0 mm, $\sigma = 0{,}25\,\text{mm}$.

**On cherche.** $C_p$.

**Raisonnement.** Démonstration directe : $C_p = \Delta/(6\sigma)$.

**Conclusion.** $C_p = 1{,}333$ : capable, juste au seuil. Analyse d'unités : mm/mm = 1 ✓.
:::

## Exercice 5 — Cpk avec décentrage

**Difficulté : 4/5**

Tolérance $[11{,}70\,;\,12{,}30]\,\text{kg}$, $\bar{\bar{x}} = 12{,}10\,\text{kg}$, $\sigma = 0{,}08\,\text{kg}$. Calculer $C_p$ et $C_{pk}$. Conclure.

**Solution**

$$C_p = \frac{0{,}60}{6 \times 0{,}08} = 1{,}25$$

$$C_{pk} = \min\left( \frac{12{,}30 - 12{,}10}{3 \times 0{,}08} ; \frac{12{,}10 - 11{,}70}{3 \times 0{,}08} \right) = \min(0{,}833 ; 1{,}667) = 0{,}833$$

$C_{pk} = 0{,}83 < 1{,}33$ : **non capable**, à cause du décentrage (moyenne 12,10 au lieu de 12,00).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
s = 0.08
cp = 0.60 / (6 * s)
cpk = min((12.30 - 12.10) / (3 * s), (12.10 - 11.70) / (3 * s))
print("Cp =", fr(cp, 3), "; Cpk =", fr(cpk, 3), "→ non capable (décentrage)")
```

::: demonstration
**Données.** Tolérance 12,00 ± 0,30 kg, $\bar{\bar{x}} = 12{,}10\,\text{kg}$, $\sigma = 0{,}08\,\text{kg}$.

**On cherche.** $C_p$, $C_{pk}$.

**Raisonnement.** Démonstration directe : définitions de Cp et Cpk.

**Conclusion.** $C_p = 1{,}25$ ; $C_{pk} = 0{,}83$ : non capable, le centrage fait perdre 0,42. Analyse d'unités : sans unité ✓.
:::

## Exercice 6 — Effet d'un facteur en plan 2^2

**Difficulté : 4/5**

Plan $2^2$ sur le temps de cycle (s) : A−B− = 10,0 ; A+B− = 9,0 ; A−B+ = 9,6 ; A+B+ = 8,6. Calculer les effets $E_A$, $E_B$, $E_{AB}$.

**Solution**

$$E_A = \frac{(9{,}0 + 8{,}6) - (10{,}0 + 9{,}6)}{2} = \frac{17{,}6 - 19{,}6}{2} = -1{,}0\,\text{s}$$

$$E_B = \frac{(9{,}6 + 8{,}6) - (10{,}0 + 9{,}0)}{2} = -0{,}7\,\text{s} \; ; \; E_{AB} = \frac{(10{,}0 + 8{,}6) - (9{,}0 + 9{,}6)}{2} = 0\,\text{s}$$

Le facteur A domine (−1,0 s quand A passe au niveau haut).

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
rep = {"--": 10.0, "+-": 9.0, "-+": 9.6, "++": 8.6}
EA = (rep["+-"] + rep["++"] - rep["--"] - rep["-+"]) / 2
EB = (rep["-+"] + rep["++"] - rep["--"] - rep["+-"]) / 2
EAB = (rep["--"] + rep["++"] - rep["+-"] - rep["-+"]) / 2
print("EA =", fr(EA, 1), "s ; EB =", fr(EB, 1), "s ; EAB =", fr(EAB, 1),
      "s → A domine")
```

::: demonstration
**Données.** Quatre réponses d'un plan 2^2 (s).

**On cherche.** $E_A$, $E_B$, $E_{AB}$.

**Raisonnement.** Démonstration directe : effets = contraste (moyenne haut − moyenne bas).

**Conclusion.** $E_A = -1{,}0\,\text{s}$ ; $E_B = -0{,}7\,\text{s}$ ; $E_{AB} = 0$. Analyse d'unités : s ✓.
:::

## Exercice 7 — Capabilité complète de la ligne cartons (exercice pivot : MSP et capabilité)

**Difficulté : 5/5**

La ligne de la cellule produit des cartons dont la masse doit rester dans $12{,}00 \pm 0{,}30\,\text{kg}$. On relève 25 échantillons de 5 cartons : $\bar{\bar{x}} = 12{,}02\,\text{kg}$, $\bar{R} = 0{,}18\,\text{kg}$ ($d_2 = 2{,}326$, $A_2 = 0{,}577$). Les cartons sont remplis sous une doseuse.

On cherche le réglage qui agit sur la masse, avec un plan $2^2$. Facteur A : vitesse du tapis sous la doseuse (0,25 ou 0,35 m/s). Facteur B : température de la matière (20 ou 30 °C).

Masses moyennes, en kg : A−B− = 12,10 ; A+B− = 11,90 ; A−B+ = 12,05 ; A+B+ = 11,85.

![Deux courbes en cloche dans la tolérance : avant réglage, large et décalée, Cpk 1,21 ; après réglage, plus étroite et centrée sur 12,00 kg, Cpk 1,67](img/04-pivot-capa.svg)

1. Calculer $\sigma$, les limites $LSC/LIC$ de la carte X̄, puis $C_p$ et $C_{pk}$. Le procédé est-il capable (seuil 1,33) ?
2. Calculer les effets $E_A$ et $E_B$ du plan $2^2$. Quel réglage faut-il changer pour centrer la masse sur 12,00 kg ?
3. Si on réduit $\sigma$ à 0,060 kg en centrant à 12,00 kg, que vaut $C_{pk}$ ? Conclure.

**Rappel.** La capabilité se calcule $C_p = \Delta/(6\sigma)$ et $C_{pk} = \min((L_{sup}-\bar{\bar{x}})/(3\sigma), (\bar{\bar{x}}-L_{inf})/(3\sigma))$ ; l'écart type du procédé s'estime $\sigma = \bar{R}/d_2$ ([qualité : MSP et capabilité](04-qualite-metrologie-avancee.md), section « Les formules »). L'incertitude de la balance fait partie de la dispersion mesurée ([incertitudes GUM, 1re](../technologie-premiere/07-mesures-incertitudes-gum.md)).

**Solution**

1. **Capabilité.**

   $$\sigma = \frac{0{,}18}{2{,}326} = 0{,}0774\,\text{kg} \; ; \; LSC = 12{,}124\,\text{kg} \; ; \; LIC = 11{,}916\,\text{kg}$$

   $$C_p = \frac{0{,}60}{6 \times 0{,}0774} = 1{,}29 \; ; \; C_{pk} = \min(1{,}21 ; 1{,}38) = 1{,}21 < 1{,}33$$

   **Non capable** : la dispersion est trop grande pour la tolérance.

2. **Plan 2^2.**

   $$E_A = \frac{(11{,}90 + 11{,}85) - (12{,}10 + 12{,}05)}{2} = \frac{23{,}75 - 24{,}15}{2} = -0{,}20\,\text{kg} \; ; \; E_B = \frac{(12{,}05 + 11{,}85) - (12{,}10 + 11{,}90)}{2} = -0{,}05\,\text{kg}$$

   La **vitesse du tapis (A)** domine : 0,10 m/s de plus enlève 0,20 kg, car le carton passe moins longtemps sous la doseuse. Pour enlever 0,02 kg, on augmente la vitesse de 0,01 m/s environ.

3. **Après réduction de sigma.**

   $$C_{pk} = \frac{0{,}30}{3 \times 0{,}060} = \frac{0{,}30}{0{,}18} = 1{,}667 \geq 1{,}33 \;✓ \;\text{capable}$$

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

sigma = 0.18 / 2.326
cp = 0.60 / (6 * sigma)
cpk = min((12.30 - 12.02) / (3 * sigma), (12.02 - 11.70) / (3 * sigma))
EA = ((11.90 + 11.85) - (12.10 + 12.05)) / 2
EB = ((12.05 + 11.85) - (12.10 + 11.90)) / 2
cpk2 = 0.30 / (3 * 0.060)
print("sigma =", fr(sigma, 4), "kg ; Cp =", fr(cp, 3), "; Cpk =", fr(cpk, 3),
      "→ non capable")
print("EA =", fr(EA, 2), "kg ; EB =", fr(EB, 2),
      "kg → régler la vitesse du tapis (A)")
print("si sigma = 0,060 kg centre : Cpk =", fr(cpk2, 3), "→ capable")
```

::: demonstration
**Données.** $\bar{\bar{x}} = 12{,}02\,\text{kg}$, $\bar{R} = 0{,}18\,\text{kg}$, tolérance 12,00 ± 0,30 kg ; plan 2^2 (4 réponses en kg).

**On cherche.** $\sigma$, LSC/LIC, $C_p$, $C_{pk}$, $E_A$, $E_B$, $C_{pk}$ après réglage, conclusion.

**Raisonnement.** Démonstration directe : formules MSP et effets du plan 2^k.
**Étape 1, MSP.** $\sigma = 0{,}0774\,\text{kg}$ ; LSC = 12,124 kg ; LIC = 11,916 kg.
**Étape 2, capabilité.** $C_p = 1{,}29$ ; $C_{pk} = 1{,}21 < 1{,}33$ : non capable.
**Étape 3, plan.** $E_A = -0{,}20\,\text{kg}$ (vitesse du tapis) ; $E_B = -0{,}05\,\text{kg}$.

**Conclusion.** Régler la vitesse du tapis et réduire $\sigma$ à 0,060 kg : $C_{pk} = 1{,}67$ ≥ 1,33, le procédé devient capable. Analyse d'unités : kg, sans unité ✓.

**Source.** [Virginie Mas-Leroux et Monique Pontier, *Maîtrise statistique des procédés*, université Paul Sabatier, 2007-2008](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que signale un point hors des limites de contrôle ?
2. Quelle différence entre Cp et Cpk ?
3. Comment estimer l'écart type avec des échantillons de 5 ?
4. Un procédé stable est-il toujours capable ?
5. Comment calcule-t-on l'effet d'un facteur ?

**Solution**

1. Une cause particulière à chercher ; la pièce peut rester bonne. À revoir : [La MSP suit le procédé avec des cartes de contrôle](#la-msp-suit-le-procede-avec-des-cartes-de-controle).
2. Cpk tient aussi compte du centrage du procédé. À revoir : [La capabilité compare la dispersion du procédé aux tolérances](#la-capabilite-compare-la-dispersion-du-procede-aux-tolerances).
3. On divise l'étendue moyenne par 2,326. À revoir : [Les limites de contrôle de la carte X̄](#les-limites-de-controle-de-la-carte-x).
4. Non : il peut varier régulièrement, mais trop pour la tolérance. À revoir : [Pièges classiques](#pieges-classiques).
5. Moyenne au niveau haut moins moyenne au niveau bas. À revoir : [L'effet d'un facteur dans un plan 2^k](#l-effet-d-un-facteur-dans-un-plan-2k).

## L'essentiel

- La **MSP** suit le procédé : cartes X̄-R, limites $LSC/LIC = \bar{\bar{x}} \pm A_2 \bar{R}$.
- L'écart type du procédé s'estime :
  - $\boldsymbol{\sigma \approx \dfrac{\bar{R}}{d_2}}$
- La **capabilité** compare dispersion et tolérance :
  - $\boldsymbol{C_p = \dfrac{L_{sup} - L_{inf}}{6\sigma}}$ ; $\boldsymbol{C_{pk} = \min\left( \dfrac{L_{sup} - \bar{\bar{x}}}{3\sigma} ; \dfrac{\bar{\bar{x}} - L_{inf}}{3\sigma} \right)}$ ; viser $C_{pk} \geq 1{,}33$.
- Le **plan 2^k** calcule l'effet de chaque facteur : $E_j = \bar{y}_{+} - \bar{y}_{-}$ ; on ne règle que les effets significatifs.
- Image mentale : la carte X̄ dont un point hors LSC/LIC déclenche la recherche de cause, et le Cpk qui dit si le procédé tient la cote du client.
- En GMP : stable ≠ capable ; les deux se calculent.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Suivre un procédé | carte X̄-R, $LSC/LIC = \bar{\bar{x}} \pm A_2 \bar{R}$ | Ex. 2 |
| Estimer la dispersion | $\sigma = \bar{R}/d_2$ | Ex. 3 |
| Prouver la capabilité | $C_p$, $C_{pk} \geq 1{,}33$ | Ex. 4, 5, 7 |
| Trouver un réglage | plan 2^k, effet $E_j$ | Ex. 6, 7 |
| Calculer une moyenne | $\bar{x} = \frac{1}{n}\sum x_i$ | Ex. 1 |

# Ressources et liens

## Sources du cours

- [Virginie Mas-Leroux et Monique Pontier, *Maîtrise statistique des procédés*, université Paul Sabatier, 2007-2008](https://www.math.univ-toulouse.fr/~pontier/MSP.pdf) : les cartes de contrôle, Cp et Cpk.
- [Polytechnique Montréal, cours MTH8301, chapitre 3 : plans d'expériences à plusieurs facteurs, 2021](https://cours.polymtl.ca/mth6301/WEB-mth8301/2021-MTH8301-chap03-multifacteurs.pdf) : les plans factoriels, les effets et les interactions.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : les séries de mesures en STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) · [Incertitudes GUM (1re)](../technologie-premiere/07-mesures-incertitudes-gum.md)
- [Cours — MSP, cartes X̄-R, Cp Cpk, plans d'expériences 2^k (recherche YouTube)](https://www.youtube.com/results?search_query=MSP+carte+contr%C3%B4le+Xbar+R+Cp+Cpk+plan+exp%C3%A9riences+2%5Ek+cours)
