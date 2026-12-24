---
id: Timmy-MAT-DIM-CGEO-001
titre: Contrôler une tolérance géométrique sur MMT : références, zone et verdict
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, MMT, contrôle géométrique, coaxialité, références, moindres carrés, ISO 14253-1]
metiers: [Qualité, Qualité fournisseurs, Méthodes]
ordre: 8
resume: Sur le plan, un cadre dit où doit passer l'axe d'un trou. La machine à mesurer tridimensionnelle (MMT) touche la pièce en quelques points, reconstruit les axes et calcule l'écart. On décide ensuite si la pièce est bonne, en comptant l'incertitude de la mesure.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [incertitude sur MMT](mmt-incertitude-mesure.md) · [décision de conformité](decision-conformite-capabilite-mesure.md) · [état de surface](etat-surface-rugosite.md) (BUT) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · **Sert à** : la réception complète d'une pièce ; ce cours ferme le fil 7

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » et R2.04 « Mathématiques appliquées et outils scientifiques » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place du contrôle sur machine à mesurer tridimensionnelle et de l'ajustement par moindres carrés, n'a pas pu être relu)

**À la fin de ce cours, vous saurez :**

- calculer une valeur de coaxialité et rendre un verdict (exercices 1 et 2) ;
- choisir le nombre et la place des points palpés (exercice 3) ;
- calculer des écarts depuis la référence du plan (exercice 4) ;
- évaluer une planéité avec un plan ajusté (exercice 5) ;
- mesurer l'effet d'une référence courte, puis organiser le contrôle d'une série (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un cadre devient un programme

<!-- zone-niveau cadre-phrase : Terminale → BAC+2 -->
::: niveau Terminale
Un carter est une boîte percée de deux trous ronds, les **alésages**, où tourne un arbre. Sur son plan, le cadre ◎ │ Ø 0,08 │ B parle de **coaxialité**. Il se lit : « l'axe de l'alésage 2 reste dans un cylindre de diamètre 0,08 mm autour de l'axe B », et B est l'axe de l'alésage 1.

En géométrie dans l'espace, un point $M$ est dans ce cylindre quand sa distance à la droite B ne dépasse pas le rayon, 0,04 mm. Cette distance est la longueur $MH$, où $H$ est le projeté orthogonal de $M$ sur la droite B.

La [machine à mesurer tridimensionnelle](mmt-incertitude-mesure.md) (MMT) transforme cette phrase en un programme en quatre actes :
:::

::: niveau BAC+1
Sur le plan, le cadre ◎ │ Ø 0,08 │ B impose une **coaxialité**. L'axe de l'alésage 2 reste dans un cylindre de diamètre $t = 0{,}08$ mm, dont l'axe est la droite B, axe de l'alésage 1.

Un point est dans ce cylindre quand sa distance à la droite B est au plus $t/2 = 0{,}04$ mm. Sur la [MMT](mmt-incertitude-mesure.md), la phrase devient un programme en quatre actes :
:::

::: niveau BAC+2
Sur le plan d'un carter, ◎ │ Ø 0,08 │ B impose une **coaxialité**. L'axe de l'alésage 2 reste dans un cylindre de diamètre 0,08 mm autour de B, axe de l'alésage 1. Sur la [MMT](mmt-incertitude-mesure.md), cette phrase devient un programme en quatre actes :
:::

<!-- zone-niveau quatre-actes : Terminale → BAC+2 -->
::: niveau Terminale
1. **Palper la référence.** La bille de la machine touche l'alésage 1 en quelques points (on dit **palper**) ; on en déduit une droite parfaite, l'axe B.
2. **Ajuster l'élément contrôlé.** Dans chaque coupe de l'alésage 2, les 8 points palpés ne sont jamais exactement sur un cercle. On choisit le cercle « le plus proche » : celui qui rend la plus petite possible la somme des carrés des écarts entre chaque point et le cercle. C'est la méthode des **moindres carrés**.
3. **Calculer l'écart.** On mesure la distance de chaque centre de l'alésage 2 à l'axe B. Sur le carter, le plus éloigné est à 0,041 mm, juste au-delà du rayon 0,04 mm.
4. **Décider.** On tient compte de l'incertitude de mesure. Sur le carter, elle vaut $U = 3$ µm : avec un résultat aussi proche de la limite, on ne peut prouver ni que la pièce est bonne, ni qu'elle est mauvaise.

Deux notions sont nouvelles. En terminale, l'option mathématiques complémentaires applique les moindres carrés à une droite, celle d'un nuage de points. L'ajustement d'un cercle ou d'un cylindre est hors programme du lycée : il relève du supérieur.

En physique-chimie, une mesure s'accompagne de son incertitude-type $u$. Le contrôle industriel prend une marge plus large, l'**incertitude élargie** $U$, le plus souvent égale au double de $u$. Cette notion du supérieur est vue au cours sur l'[incertitude sur MMT](mmt-incertitude-mesure.md). Ici, $U = 3$ µm correspond à $u = 1{,}5$ µm.
:::

::: niveau BAC+1
1. Palper la référence (l'alésage 1) et construire son **élément associé**, la droite parfaite B, ajustée sur les centres des sections.
2. Palper l'élément contrôlé, l'alésage 2. Dans chaque section, on ajuste le cercle qui minimise la somme des carrés des écarts radiaux. C'est la méthode des [moindres carrés](../fil-5-algorithmique/moindres-carres.md) : on cherche le centre du cercle et son rayon.
3. Calculer l'écart $e_k$ de chaque centre à l'axe B et garder le plus grand : $e_{\max} = 0{,}041$ mm sur le carter.
4. Décider avec la [règle de décision](decision-conformite-capabilite-mesure.md) de l'ISO 14253-1 et l'incertitude élargie $U$, double de l'incertitude-type $u$ ; ici $U = 3$ µm.
:::

::: niveau BAC+2
1. palper la référence et construire son élément parfait, ici l'axe B ;
2. palper l'élément contrôlé et ajuster un cercle par section, par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) ;
3. calculer l'écart des centres de ces cercles à l'axe B, puis le comparer à la zone de tolérance ;
4. décider, avec la [règle de décision](decision-conformite-capabilite-mesure.md) et l'incertitude $U$.
:::

```mermaid
flowchart TB
    A1["1. Palper la référence :<br/>axe B parfait"] --> A2["2. Palper l'élément :<br/>un cercle par section"]
    A2 --> A3["3. Écart des centres<br/>à l'axe B"]
    A3 --> A4{"4. Valeur ± U<br/>face à la zone"}
    A4 --> C["Conformité<br/>prouvée"]
    A4 --> N["Non-conformité<br/>prouvée"]
    A4 --> I["Zone d'incertitude :<br/>mesurer mieux"]
```

::: facile
Le dessin donne une tolérance dans un cadre.
La machine à mesurer suit 4 étapes.
Elle touche la référence.
Elle touche la surface à contrôler.
Elle calcule l'écart.
On décide si la pièce est bonne.
:::

## Rejouer le montage

<!-- zone-niveau rejouer-montage : Terminale → BAC+2 -->
::: niveau Terminale
La machine repère chaque point palpé par ses trois coordonnées dans un repère orthonormé de l'espace. Ce repère n'est pas pris au hasard : il est construit sur les références du plan, comme si la pièce était posée dans son montage réel. Par exemple, l'axe B de l'alésage 1 donne la direction d'un des axes du repère.

Une référence mal palpée fait donc pencher le repère, et toutes les distances mesurées ensuite sont faussées. Sur le carter, les centres des deux sections extrêmes de l'alésage 1 sont distants de 40 mm. S'ils sont faux de 1 µm, l'un vers le haut et l'autre vers le bas, l'axe B penche de 2 µm sur 40 mm.

L'axe penché croise l'axe vrai au milieu de l'alésage 1. Par proportionnalité (Thalès), à $L = 440$ mm de ce milieu, au niveau de l'alésage 2, l'axe B est décalé de :

$$d = L \times \frac{2}{40} = 440 \times \frac{2}{40} = 22 \text{ µm}$$

:::

::: niveau BAC+1
Le programme pose la pièce comme dans son montage réel. Les références du plan servent à construire le repère de la pièce. La machine exprime ensuite tous les points palpés dans ce repère.

Une référence mal palpée fausse tout ce qui en dépend : une erreur d'angle sur l'axe B est multipliée par la distance à l'élément contrôlé. Sur le carter, 2 µm de pente sur 40 mm donnent 22 µm de décalage à 440 mm.
:::

::: niveau BAC+2
Le programme pose la pièce comme dans son montage réel : les références du plan deviennent les appuis du contrôle. Une référence mal palpée fausse tout ce qui en dépend, car c'est elle qui fixe le repère de la mesure.
:::

::: facile
Le programme place la pièce comme dans la machine réelle.
Les références du dessin servent d'appuis.
Une référence mal mesurée fausse toutes les autres mesures.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| palper | toucher la surface avec la bille de la machine pour relever un point | 8 points par section |
| élément associé | forme parfaite ajustée sur les points palpés | cercle d'une section, droite B |
| critère d'association | règle de l'ajustement | moindres carrés, ou zone minimale |
| section | coupe de l'alésage où l'on palpe un cercle | 8 points par section |
| axe extrait | ligne des centres des sections, appelée aussi ligne médiane extraite | 5 centres sur l'alésage 2 |
| écart $e$ | distance d'un centre réel à l'axe de référence | 0,041 mm |
| valeur de coaxialité | diamètre du plus petit cylindre autour de B qui contient l'axe | $2e = 0{,}082$ mm |
| effet de levier | erreur d'angle d'une référence amplifiée par la distance | 2 µm sur 40 mm donnent 22 µm à 440 mm |

> **À retenir** :
>
> - **Reconstruire.** La MMT ajuste des formes parfaites sur les points palpés, le plus souvent par moindres carrés.
> - **Mesurer.** On calcule l'écart à la zone de tolérance, depuis la référence du plan.
> - **Décider.** Le verdict tient compte de l'incertitude $U$ : sans elle, un résultat géométrique ne prouve rien.

::: facile
**Palper** veut dire toucher la pièce avec une petite bille.
Une **section** est une tranche du trou.
Chaque section a un centre.
L'**écart** est la distance entre ce centre et l'axe B.
Le plus grand écart décide.
:::

# Les formules

## L'élément associé

Dans chaque section, on palpe $n$ points et l'on ajuste le cercle des moindres carrés, de centre $(a \,; b)$ et de rayon $R$ :

$$\min_{a,\, b,\, R} \ \sum_{i=1}^{n} \left( \sqrt{(x_i - a)^2 + (y_i - b)^2} - R \right)^2$$

- $(x_i \,; y_i)$ : le point palpé numéro $i$ ;
- $(a \,; b)$ et $R$ : le centre et le rayon cherchés ;
- la racine carrée : la distance du point au centre.

Quand les points sont répartis régulièrement, le résultat se calcule avec des moyennes. On note $r_i$ la distance du point $i$ à un centre provisoire et $\theta_i$ son angle :

$$R = \frac{1}{n}\sum_{i=1}^{n} r_i$$

Le centre cherché est décalé du centre provisoire de $a$ et de $b$ :

$$a = \frac{2}{n}\sum_{i=1}^{n} r_i \cos\theta_i \qquad b = \frac{2}{n}\sum_{i=1}^{n} r_i \sin\theta_i$$

Le [manuel de statistique du NIST](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3441.htm), l'institut de métrologie des États-Unis, donne ces trois formules (en anglais). Elles supposent un décalage très petit devant le rayon. Pour 10 µm sur un rayon de 25 mm, l'erreur ne dépasse pas 0,002 µm.

::: demonstration Le centre et le rayon par des moyennes

**Données.** $n$ points répartis régulièrement sur un tour, avec $n \geq 3$ ; leurs angles $\theta_i$ et leurs distances $r_i$ à un centre provisoire, très proche du centre cherché.

**On cherche.** Le décalage $(a \,; b)$ et le rayon $R$ qui rendent la somme des carrés la plus petite.

**Raisonnement.** Démonstration directe : on simplifie l'écart d'un point au cercle, puis on écrit la somme comme une somme de carrés.

**Étape 1, l'écart d'un point.** Quand le centre se déplace très peu, la distance au point $i$ ne diminue que de la part du déplacement dirigée vers ce point. L'écart au cercle vaut donc :

$$d_i \approx r_i - a\cos\theta_i - b\sin\theta_i - R$$

**Étape 2, les sommes sur un tour.** Pour des angles réguliers, les sommes des $\cos\theta_i$, des $\sin\theta_i$ et des $\sin\theta_i\cos\theta_i$ sont nulles. Les sommes des carrés sont égales, et $\cos^2\theta_i + \sin^2\theta_i = 1$ :

$$\sum_{i=1}^{n} \cos^2\theta_i = \sum_{i=1}^{n} \sin^2\theta_i = \frac{n}{2}$$

:::: calcul Rendre la somme des carrés minimale
- [3] On donne un nom aux trois moyennes : $R_0$ est la moyenne des $r_i$, et

  $$a_0 = \frac{2}{n}\sum_{i=1}^{n} r_i \cos\theta_i \qquad b_0 = \frac{2}{n}\sum_{i=1}^{n} r_i \sin\theta_i$$

- [4] On développe chaque carré et on additionne. Les sommes nulles font disparaître les produits entre $a$, $b$ et $R$ :

  $$\sum_{i=1}^{n} d_i^2 = \sum_{i=1}^{n} r_i^2 + n\,(R^2 - 2\,R\,R_0) + \frac{n}{2}\,(a^2 - 2\,a\,a_0) + \frac{n}{2}\,(b^2 - 2\,b\,b_0)$$

- [2] On complète les trois carrés ; $C$ ne dépend ni de $a$, ni de $b$, ni de $R$ :

  $$\sum_{i=1}^{n} d_i^2 = n\,(R - R_0)^2 + \frac{n}{2}\,(a - a_0)^2 + \frac{n}{2}\,(b - b_0)^2 + C$$

- [1] Un carré est positif ou nul. La somme est donc la plus petite pour :

  $$R = R_0 \qquad a = a_0 \qquad b = b_0$$

::::

**Conclusion.** Le rayon est la moyenne des distances. Le centre se lit sur les moyennes pondérées par le cosinus et le sinus, dans l'unité des $r_i$.

**Source.** [Pierre Bourdet, *Métrologie 3D des spécifications géométriques*, ENS Paris-Saclay, partie « Critère des moindres carrés »](http://webserv.lurpa.ens-paris-saclay.fr/files/bourdet/doc_poly_diaporamas/Diapo_9_Metro_3D.pdf) pour le critère.

:::

**Ce que cela représente.**

- **Données.** 4 points à 0°, 90°, 180° et 270°, à $r_i = 25{,}004$ ; 25,001 ; 24,998 ; 25,001 mm du centre provisoire.
- **Méthode.** Le cosinus vaut 1 ; 0 ; −1 ; 0 :

  $$a = \frac{2}{4}\,(25{,}004 - 24{,}998) = 0{,}003$$

- **Résultat.** $R = 25{,}001$ mm, $a = 0{,}003$ mm et $b = 0$ : le vrai centre est à 3 µm du centre provisoire.
- **Interprétation.** Le cercle était rond : c'est le centre provisoire qui était mal placé.

L'axe extrait passe par les centres des sections. Pour une référence, on ajuste en plus une droite sur ces centres, par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) : $x$ en fonction de $z$, puis $y$ en fonction de $z$. C'est l'axe B.

Ce choix est celui des logiciels courants. Pour un alésage pris comme référence, les normes ISO demandent plutôt le plus grand cylindre inscrit ([cours de Pierre Bourdet](http://webserv.lurpa.ens-paris-saclay.fr/files/bourdet/doc_poly_diaporamas/Diapo_9_Metro_3D.pdf), page 22). On écrit donc toujours le critère utilisé.

**Sur le schéma.**

- **Sections.** On en palpe plusieurs, réparties sur toute la longueur de l'alésage, 8 points chacune.
- **Angle de départ.** Il tourne de 15° d'une section à l'autre.
- **Trois sections, puis on recommence.** Les 8 points sont espacés de 45°. Après 3 décalages de 15°, on retrouve donc les angles de la première section.
- **Interprétation.** Le nombre et la place des points décident de ce que la machine voit. Une forme à lobes ne tombe pas toujours sous les mêmes points.

![Stratégie de palpage : 1. trois sections le long de l'alésage, 8 points chacune ; 2. vues de bout superposées : l'angle de départ tourne de 15° d'une section à l'autre, pour ne pas toucher toujours les mêmes lobes](img/cgm-sections.svg)

## La valeur de coaxialité

Dans chaque section $k$ de l'élément contrôlé, on repère son centre $(x_k \,; y_k)$ et le point de l'axe B situé dans le même plan, $(x_{B,k} \,; y_{B,k})$. Leur distance $e_k$ se calcule par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) :

$$e_k = \sqrt{(x_k - x_{B,k})^2 + (y_k - y_{B,k})^2}$$

La zone est un cylindre de diamètre $t$ centré sur B. L'axe est dedans si son point le plus éloigné l'est, donc :

$$2 \, e_{\max} \leq t$$

**Ce que cela représente.**

- **Données.** L'axe B prolongé jusqu'à l'alésage 2, et les centres des 5 sections de l'alésage 2.
- **Méthode.** On calcule chaque écart $e_k$, puis on garde le plus grand : $e_{\max} = \max_k e_k$.
- **Résultat.** L'axe est dans la zone si $e_{\max} \leq t / 2$, soit $2\,e_{\max} \leq t$. On ne connaît l'axe qu'aux sections palpées.
- **Interprétation.** Le centre le plus éloigné décide. La machine affiche $2\,e_{\max}$, pour comparer directement au diamètre de la zone.

::: demonstration Pourquoi on compare 2 e max au diamètre

**Données.** Une zone cylindrique de diamètre $t$ et d'axe B ; les centres des sections, à des distances $e_k$ de B.

**On cherche.** À quelle condition tous les centres sont dans la zone.

**Raisonnement.** Démonstration directe : un point est dans un cylindre quand sa distance à l'axe ne dépasse pas le rayon.

**Étape 1, un centre.** Le rayon de la zone est la moitié de son diamètre. Le centre $k$ est dans la zone quand :

$$e_k \leq \frac{t}{2}$$

**Étape 2, tous les centres.** Aucun écart ne dépasse $e_{\max}$. Si $e_{\max}$ respecte la limite, tous la respectent ; s'il la dépasse, un centre est dehors. La condition devient :

$$e_{\max} \leq \frac{t}{2}$$

**Étape 3, passer au diamètre.** On multiplie les deux membres par 2, qui est positif : le sens de l'inégalité ne change pas.

$$2\,e_{\max} \leq t$$

**Conclusion.** L'axe est dans la zone quand $2\,e_{\max} \leq t$, et seulement dans ce cas. Les deux membres sont des diamètres, en mm.

**Source.** [Ministère de l'Éducation nationale, *Exploitation du concept G.P.S.*, 1999, livrets 2 et 3, sur Éduscol STI](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/3787/3787-tolerancement-gps.pdf) pour la zone cylindrique centrée sur la référence.

:::

![Coaxialité vue de côté, écarts très agrandis : l'axe de référence B est ajusté sur les sections de l'alésage 1, puis prolongé jusqu'à l'alésage 2 ; dans chaque section de l'alésage 2, on mesure la distance e du centre réel à l'axe B ; la zone est un cylindre de rayon t / 2 autour de B ; conforme si 2 e max ≤ t](img/cgm-coax.svg)

## La décision

Une tolérance géométrique n'a qu'une limite haute $t$, car la valeur idéale est 0. On note $v$ la valeur mesurée et $U$ son incertitude élargie. La conformité est prouvée si :

$$v + U \leq t$$

La non-conformité est prouvée si :

$$v - U > t$$

Entre les deux, le résultat est dans la zone d'incertitude, comme au cours sur la [décision de conformité](decision-conformite-capabilite-mesure.md), où la valeur mesurée est notée $x$.

::: demonstration Ce que « prouvée » veut dire

**Données.** Une valeur mesurée $v$, une incertitude-type $u$ et l'incertitude élargie $U = 2u$. On admet que la vraie valeur suit la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) de moyenne $v$ et d'écart type $u$.

**On cherche.** La probabilité $p$ que la vraie valeur respecte la limite $t$, quand $v + U \leq t$.

**Raisonnement.** Démonstration directe : on centre et on réduit la limite, puis on lit la fonction de répartition $\Phi$ de la loi normale centrée réduite.

:::: calcul La probabilité d'être conforme
- [2] On centre et on réduit :

  $$p = \Phi\left(\frac{t - v}{u}\right)$$

- [3] La condition $v + U \leq t$ s'écrit aussi :

  $$t - v \geq U = 2u$$

- [4] On divise par $u$, qui est positif : le sens de l'inégalité ne change pas.

  $$\frac{t - v}{u} \geq 2$$

- [3] La fonction $\Phi$ est croissante, donc :

  $$p \geq \Phi(2)$$

- [1] La probabilité d'être conforme est au moins $\Phi(2)$, lue dans la table.

::::

Le même calcul de l'autre côté de la limite donne la règle de non-conformité.

**Conclusion.** La table donne $\Phi(2) \approx 0{,}977$. Une conformité « prouvée » est vraie avec une probabilité d'au moins 97,7 %. Le risque d'erreur est au plus de 2,3 %.

**Source.** [*JCGM 106:2012*, guide du Bureau international des poids et mesures, parties 7.3.2 et 8.3.2 (en anglais)](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf). Ce guide attribue la règle à l'ISO 14253-1, dans son édition de 1998.

:::

**Ce que cela représente.**

- **Données.** Une zone $t = 0{,}08$ mm et une incertitude $U = 0{,}003$ mm.
- **Méthode.** On retire $U$ de la limite, puis on l'ajoute : $t - U = 0{,}077$ mm et $t + U = 0{,}083$ mm.
- **Résultat.** Pour $v \leq 0{,}077$ mm, conformité prouvée. Pour $v > 0{,}083$ mm, non-conformité prouvée.
- **Interprétation.** Entre les deux, on ne décide pas : on mesure mieux, ou l'on applique la règle prévue au contrat.

| Symbole | Signification | Exemple sur le carter |
|---|---|---|
| $(a \,; b)$, $R$ | centre et rayon du cercle ajusté dans une section | une section de l'alésage 2 |
| $e_k$ | écart du centre de la section $k$ à l'axe B | 0,021 à 0,041 mm |
| $e_{\max}$ | plus grand écart | 0,041 mm |
| $2 e_{\max}$ | valeur de coaxialité affichée | 0,082 mm |
| $t$ | diamètre de la zone | 0,08 mm |
| $r_i$, $\theta_i$ | distance et angle du point $i$ depuis un centre provisoire | 25,004 mm ; 0° |
| $v$ | valeur mesurée, comparée à la limite $t$ | 0,082 mm |
| $U$ | incertitude élargie, double de l'incertitude-type $u$ | 3 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    Z["Zones ISO 1101<br/>(Tle)"] --> C["Contrôle géométrique<br/>sur MMT (BUT)"]
    L["Moindres carrés<br/>(fil 5)"] --> C
    U["Incertitude sur MMT<br/>(BUT)"] --> C
    D["Décision de<br/>conformité (BUT)"] --> C
    C --> F["Boucle fermée : plan,<br/>fabrication, mesure, décision"]
```

Ce cours ferme le fil 7. Les zones du plan ([ISO 1101](tolerancement-geometrique-iso-1101.md)) sont mesurées avec une [incertitude](mmt-incertitude-mesure.md) construite sur une pièce étalon, puis tranchées par la [règle de décision](decision-conformite-capabilite-mesure.md). L'outil central, l'ajustement d'une forme parfaite sur des points, est celui des [moindres carrés](../fil-5-algorithmique/moindres-carres.md) du fil 5, en trois dimensions.

La rugosité, vue au cours sur l'[état de surface](etat-surface-rugosite.md), intervient aussi. La bille du palpeur ne descend pas au fond des stries, et le logiciel peut filtrer le profil palpé avant d'ajuster les formes.

# Exemple travaillé

**La coaxialité des alésages du carter.** Le plan impose ◎ │ Ø 0,08 │ B sur l'alésage 2, B étant l'axe de l'alésage 1. On prend $U = 3$ µm pour une mesure. Que conclure ?

Ce $U$ est une valeur choisie pour suivre le calcul. Un vrai [budget d'incertitude](mmt-incertitude-mesure.md) doit compter l'erreur sur l'axe B, que l'exercice 6 trouve bien plus grande pour une référence aussi courte.

**Étape 1, la référence.** On palpe l'alésage 1 en 3 sections de 8 points, réparties sur ses 40 mm. On ajuste un cercle par section, puis une droite sur les 3 centres : c'est l'axe B.

**Étape 2, l'élément contrôlé.** On palpe l'alésage 2 en 5 sections de 8 points. L'angle de départ tourne de 15° d'une section à l'autre. On ajuste un cercle par section.

**Étape 3, les écarts.** Les distances des 5 centres à l'axe B valent 0,021 ; 0,034 ; 0,041 ; 0,037 et 0,029 mm. Le plus grand donne la valeur de coaxialité :

:::: calcul Valeur de coaxialité de l'alésage 2
- [4] On range les écarts : 0,021 ; 0,029 ; 0,034 ; 0,037 ; 0,041 mm.
- [3] Le plus grand est celui de la section 3 :

  $$e_{\max} = 0{,}041 \text{ mm}$$

- [2] On double cet écart :

  $$2\,e_{\max} = 2 \times 0{,}041$$

- [1] Résultat :

  $$2\,e_{\max} = 0{,}082 \text{ mm}$$

::::

**Étape 4, la décision.** Sans incertitude, $0{,}082 > 0{,}08$ ferait rebuter le carter. Avec $U = 0{,}003$ mm :

$$v - U = 0{,}082 - 0{,}003 = 0{,}079 \leq 0{,}08$$

La non-conformité n'est pas prouvée.

$$v + U = 0{,}082 + 0{,}003 = 0{,}085 > 0{,}08$$

La conformité ne l'est pas non plus : le résultat est dans la zone d'incertitude.

**Étape 5, mesurer mieux.** On décide de répéter le programme 4 fois et de garder la moyenne, quelle qu'elle soit. Elle vaut 0,084 mm. La part de la répétabilité est divisée par $\sqrt{4} = 2$, et l'on suppose que l'incertitude descend à $U = 2$ µm :

$$v - U = 0{,}084 - 0{,}002 = 0{,}082 > 0{,}08$$

La non-conformité est prouvée : le carter est à corriger ou à rebuter. Près d'une limite, le verdict dépend de la qualité de la mesure. C'est pour cela que l'on construit le budget d'incertitude avant le contrôle.

![Exemple : coaxialité de l'alésage 2 ; 1. écarts e des 5 sections à l'axe B : 0,021 ; 0,034 ; 0,041 ; 0,037 ; 0,029 mm ; e max = 0,041 ; 2. valeur 2e = 0,082 mm ± 0,003 : à cheval sur la limite 0,08, zone d'incertitude ; moyenne de 4 mesures : 0,084 ± 0,002, non-conformité prouvée](img/cgm-graphe-ex.svg)

**Sur le graphe.**

- **À gauche.** Seule la section 3 dépasse la ligne $t/2 = 0{,}04$.
- **Barre orange.** La première mesure, 0,082 ± 0,003, chevauche la limite 0,080.
- **Barre rouge.** La moyenne de 4 mesures, 0,084 ± 0,002, est tout entière à droite de la limite.
- **Interprétation.** Les deux mesures se recouvrent, donc elles sont compatibles. La seconde, plus précise, permet de trancher.

# Pièges classiques

> **Piège classique** : ne pas dire comment les formes ont été ajustées.
>
> - **Copie fautive.** « La coaxialité vaut 0,078 mm. » Le rapport ne dit rien du calcul.
> - **Diagnostic.** Moindres carrés ou plus grand cylindre inscrit : sur un alésage imparfait, les deux axes diffèrent. Le verdict peut changer.
> - **Correction.** On cherche le critère demandé par le plan et ses normes, puis on l'écrit dans le rapport.

> **Piège n°2** : palper la référence à la hâte.
>
> - **Copie fautive.** « 2 sections voisines suffisent pour l'axe B, je garde mes points pour l'alésage 2. »
> - **Diagnostic.** L'axe B sert à toute la mesure. Une petite erreur d'angle devient un grand décalage loin de lui (exercice 6).
> - **Correction.** On écarte les sections de la référence le plus possible, avec autant de points que sur l'alésage 2.

> **Piège n°3** : décider sans incertitude.
>
> - **Copie fautive.** « 0,082 est plus grand que 0,08, donc le carter est mauvais. »
> - **Diagnostic.** Avec $U = 0{,}003$ mm, la vraie valeur peut être sous la limite.
> - **Correction.** On calcule $v + U$ et $v - U$ avant de conclure. Ici, rien n'est prouvé.

> **Piège n°4** : comparer l'écart au diamètre de la zone.
>
> - **Copie fautive.** « Le plus grand écart vaut 0,05 mm, la zone 0,08 mm : l'axe est dedans. »
> - **Diagnostic.** L'écart se mesure depuis l'axe : c'est un rayon. La zone est donnée par son diamètre.
> - **Correction.** On compare $2 \times 0{,}05 = 0{,}10$ mm à 0,08 mm : l'axe sort de la zone.

> **Piège n°5** : recommencer jusqu'à obtenir le résultat voulu.
>
> - **Copie fautive.** « Première mesure, 0,082 mm. Je recommence : 0,076 mm. Je note 0,076. »
> - **Diagnostic.** Choisir la mesure qui arrange fausse le résultat. Une seule mesure garde aussi toute son incertitude.
> - **Correction.** On fixe d'abord le nombre de mesures, on garde leur moyenne, puis on applique la règle avec le nouveau $U$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une coaxialité à trancher

**Difficulté : 1/5**

**Énoncé.** Une pièce porte le cadre ◎ │ Ø 0,06 │ B. La MMT mesure les écarts des centres de 5 sections à l'axe B : 0,012 ; 0,018 ; 0,025 ; 0,021 ; 0,015 mm. L'incertitude du programme vaut $U = 3$ µm.

1. Calculer la valeur de coaxialité $2\,e_{\max}$.
2. La conformité est-elle prouvée ?

**Solution**

1. **Valeur.** Le plus grand écart vaut 0,025 mm, donc $2\,e_{\max} = 0{,}050$ mm.
2. **Verdict.** $0{,}050 + 0{,}003 = 0{,}053 \leq 0{,}06$ : la conformité est prouvée.

::: demonstration

**Données.** Écarts 0,012 ; 0,018 ; 0,025 ; 0,021 ; 0,015 mm ; zone $t = 0{,}06$ mm ; $U = 0{,}003$ mm.

**On cherche.** $2\,e_{\max}$ et le verdict.

**Raisonnement.** Démonstration directe : on prend le plus grand écart, on le double, puis on applique la règle de décision à une seule limite haute.

**Étape 1, la valeur.** La valeur de coaxialité $v$ est le double du plus grand écart, celui de la troisième section :

$$v = 2\,e_{\max} = 2 \times 0{,}025 = 0{,}050 \text{ mm}$$

**Étape 2, la décision.** On majore le résultat de son incertitude :

$$v + U = 0{,}050 + 0{,}003 = 0{,}053 \leq 0{,}06$$

**Conclusion.** La coaxialité vaut 0,050 mm. Majorée de $U$, elle reste sous 0,06 mm : la conformité est prouvée.

:::

```python run
OFFSETS_MM = [0.012, 0.018, 0.025, 0.021, 0.015]
ZONE_MM = 0.06
EXPANDED_MM = 0.003


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


coaxiality = 2 * max(OFFSETS_MM)
print(f"2 e max = {fr(coaxiality)} mm")
if coaxiality + EXPANDED_MM <= ZONE_MM:
    verdict = "conformité prouvée"
elif coaxiality - EXPANDED_MM > ZONE_MM:
    verdict = "non-conformité prouvée"
else:
    verdict = "zone d'incertitude"
upper = coaxiality + EXPANDED_MM
print(f"{fr(coaxiality)} + {fr(EXPANDED_MM)} = {fr(upper)} mm : {verdict}")
```

![Exercice 1 : écarts des 5 centres à l'axe B : 0,012 ; 0,018 ; 0,025 ; 0,021 ; 0,015 mm ; rayon de zone 0,03 ; valeur 2 e max = 0,050 mm ; 0,050 + 0,003 = 0,053 ≤ 0,06 : conformité prouvée](img/cgm-cinq.svg)

**Sur le graphe.**

- **Barres bleues.** Ce sont les cinq écarts à l'axe B ; la plus haute, 0,025 mm, décide.
- **Tirets rouges.** Ils marquent le rayon de la zone, 0,03 mm.
- **Bande violette.** Elle ajoute $U/2$ au rayon mesuré : même majoré, le plus grand écart reste sous la limite.
- **Interprétation.** On compare le plus grand écart au rayon de la zone, ou son double au diamètre : c'est la même règle.

## Exercice 2 — Lire un rapport de contrôle

**Difficulté : 2/5**

Un rapport de MMT affiche : « ⊥ │ 0,05 │ A ; résultat 0,041 mm ; incertitude élargie 2 µm ». Le symbole ⊥ désigne une perpendicularité.

1. Quel est le verdict avec la règle de décision du cours ?
2. Et si le résultat avait été 0,049 mm ?

**Solution**

1. **0,041 mm.** $0{,}041 + 0{,}002 = 0{,}043 \leq 0{,}05$ : la conformité est prouvée.
2. **0,049 mm.** $0{,}049 + 0{,}002 = 0{,}051 > 0{,}05$ et $0{,}049 - 0{,}002 = 0{,}047 \leq 0{,}05$ : rien n'est prouvé, le résultat est dans la zone d'incertitude.

::: demonstration

**Données.** Zone $t = 0{,}05$ mm ; $U = 0{,}002$ mm ; résultats 0,041 et 0,049 mm.

**On cherche.** Le verdict pour chacun des deux résultats.

**Raisonnement.** Raisonnement par disjonction de cas : on applique la règle de décision à une seule limite haute.

La conformité est prouvée quand $v + U \leq t$, la non-conformité quand $v - U > t$.

Cas $v = 0{,}041$ mm : le résultat majoré reste sous la limite.

$$v + U = 0{,}041 + 0{,}002 = 0{,}043 \leq 0{,}05$$

Cas $v = 0{,}049$ mm : le résultat majoré dépasse la limite.

$$v + U = 0{,}049 + 0{,}002 = 0{,}051 > 0{,}05$$

Le résultat minoré, lui, reste sous la limite.

$$v - U = 0{,}049 - 0{,}002 = 0{,}047 \leq 0{,}05$$

**Conclusion.** 0,041 mm : conformité prouvée ; 0,049 mm : zone d'incertitude, rien n'est prouvé.

:::

```python run
ZONE_MM = 0.05
EXPANDED_MM = 0.002


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


for measured in (0.041, 0.049):
    if measured + EXPANDED_MM <= ZONE_MM:
        verdict = "conformité prouvée"
    elif measured - EXPANDED_MM > ZONE_MM:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    print(f"{fr(measured)} ± {fr(EXPANDED_MM)} : {verdict}")
```

![Exercice 2 : perpendicularité, zone 0,05 mm, incertitude 2 µm ; 0,041 ± 0,002 reste sous 0,05 : conformité prouvée ; 0,049 ± 0,002 déborde 0,05 : zone d'incertitude](img/cgm-graphe-ex1.svg)

**Sur le graphe.**

- **Barre verte.** 0,041 ± 0,002 est loin de la limite.
- **Barre orange.** 0,049 ± 0,002 la traverse.
- **Interprétation.** Plus le résultat est proche de la limite, plus l'incertitude décide du verdict.

## Exercice 3 — Le piège des lobes

**Difficulté : 3/5**

Un alésage de rayon moyen 25 mm présente trois **lobes** : sur un tour, son rayon augmente et diminue trois fois, de ± 5 µm. L'angle 0° est au sommet d'une bosse.

1. On le palpe avec 3 points à 120°. Quel diamètre et quel défaut de forme voit la machine en partant de 0°, de 60°, puis de 30° ?
2. Même question avec 12 points répartis, en partant de 0°, puis de 10°.
3. Comment choisir le nombre de points ?

**Solution**

1. **Trois points.** La machine voit toujours un cercle parfait : le défaut de forme est invisible. Le diamètre est trop grand de 10 µm en partant de 0°, trop petit de 10 µm en partant de 60°, et juste en partant de 30°.
2. **Douze points.** Le diamètre est juste et le défaut de forme apparaît : 10 µm en partant de 0°, ≈ 8,7 µm en partant de 10°.
3. **Nombre de points.** Avec 3 points et 3 lobes, chaque point tombe au même endroit d'un lobe. Même 6 points peuvent tous tomber entre bosse et creux, en partant de 30°. On prend donc plus de 2 points par lobe : ici, au moins 7.

En pratique, on ne connaît pas le nombre de lobes. On prend plus de points et l'on décale l'angle de départ d'une section à l'autre.

::: demonstration

**Données.** Rayon $r(\theta) = R + h\cos(3\theta)$ avec $R = 25$ mm et $h = 5$ µm ; $n$ points régulièrement espacés à partir de l'angle $\theta_0$, avec $n = 3$ puis $n = 12$.

**On cherche.** L'erreur $\Delta D$ sur le diamètre et le défaut de forme vu par la machine.

**Raisonnement.** Démonstration directe : on utilise la périodicité du cosinus. Le centre calculé est le vrai centre, car les points se répètent tous les 120°.

**Étape 1, trois points.** Les points sont aux angles $\theta_0 + 120° \times i$, avec $i = 0$, 1 et 2.

:::: calcul L'erreur sur le diamètre avec 3 points
- [3] On calcule le triple de l'angle :

  $$3\,(\theta_0 + 120° \times i) = 3\theta_0 + 360° \times i$$

- [4] Le cosinus a pour période 360° : les trois points ont donc le même rayon.

  $$r = R + h\cos(3\theta_0)$$

- [2] L'erreur sur le diamètre est le double de l'écart de rayon :

  $$\Delta D = 2\,(r - R)$$

- [1] Résultat :

  $$\Delta D = 2h\cos(3\theta_0)$$

::::

On remplace l'angle de départ par 0°, 60° et 30°, avec $\cos 0° = 1$, $\cos 180° = -1$ et $\cos 90° = 0$ :

$$\Delta D = 2 \times 5 \times 1 = 10 \text{ µm} \qquad \Delta D = 2 \times 5 \times (-1) = -10 \text{ µm} \qquad \Delta D = 0$$

**Étape 2, douze points.** Les points sont espacés de 30°, donc le triple de l'angle avance de 90°. Les quatre valeurs du cosinus sont $\cos 3\theta_0$, $-\sin 3\theta_0$, $-\cos 3\theta_0$ et $\sin 3\theta_0$. Leur somme est nulle : le rayon moyen est $R$ et le diamètre est juste.

Le défaut de forme va de la plus petite à la plus grande de ces valeurs. En partant de 0°, il vaut $2 \times 5 = 10$ µm. En partant de 10°, la plus grande est $\cos 30° \approx 0{,}866$ :

$$2h\cos 30° \approx 2 \times 5 \times 0{,}866 = 8{,}66 \text{ µm}$$

**Conclusion.** Avec 3 points sur 3 lobes, le défaut de forme est invisible et le diamètre est faux de ± 10 µm au plus. Avec 12 points, le diamètre est juste et le défaut est vu.

:::

```python run
import math

RADIUS_UM = 25000.0
LOBE_UM = 5.0


def fr(value, sign=""):
    text = f"{round(value, 1) + 0.0:{sign}.1f}"
    return text.replace(".", ",").replace("-", "−")


def radius(theta):
    return RADIUS_UM + LOBE_UM * math.cos(3 * theta)


def measure(n, start_deg):
    points = []
    for i in range(n):
        theta = math.radians(start_deg) + 2 * math.pi * i / n
        r = radius(theta)
        points.append((r * math.cos(theta), r * math.sin(theta)))
    cx = sum(p[0] for p in points) / n     # centre (exact ici, par symétrie)
    cy = sum(p[1] for p in points) / n
    distances = [math.hypot(x - cx, y - cy) for x, y in points]
    diameter_error = 2 * sum(distances) / n - 2 * RADIUS_UM
    form_error = max(distances) - min(distances)
    return diameter_error, form_error


for n, start_deg in ((3, 0), (3, 60), (3, 30), (6, 30), (12, 0), (12, 10)):
    diameter_error, form_error = measure(n, start_deg)
    print(f"{n:2d} points, départ {start_deg:2d}° :"
          f" écart sur le Ø {fr(diameter_error, '+')} µm,"
          f" défaut de forme vu {fr(form_error)} µm")
```

![Exercice 3 : alésage à trois lobes de ± 5 µm, très exagérés ; 1. 3 points sur les bosses : cercle parfait, Ø trop grand de 10 µm ; 2. 3 points dans les creux : cercle parfait, Ø trop petit de 10 µm ; 3. 12 points répartis : Ø juste, défaut de forme de 10 µm visible ; cercle calculé en orange](img/cgm-graphe-ex2.svg)

**Sur le graphe.**

- **À gauche.** Les trois points rouges sont sur les bosses : le cercle orange passe par eux et sort de l'alésage.
- **Au milieu.** Ils sont dans les creux : le cercle est trop petit.
- **À droite.** Les douze points suivent les lobes, et le cercle orange passe entre eux.
- **Interprétation.** Le défaut se cache quand tous les points tombent au même endroit d'un lobe. C'est le cas quand le nombre de lobes est un multiple du nombre de points.

## Exercice 4 — Mesurer depuis l'axe B, pas depuis la machine

**Difficulté : 3/5**

**Énoncé.** L'axe B, ajusté sur l'alésage 1, n'est pas parallèle à l'axe $z$ de la machine. Dans le repère de la machine, il passe par les points $(x_B \,;\, y_B) = (0{,}0001\,z \,;\, 0)$, en mm. On mesure trois sections de l'alésage 2 :

| $z$ (mm) | 430 | 440 | 450 |
|---|---|---|---|
| centre $(x \,;\, y)$ (mm) | (0,055 ; 0,016) | (0,068 ; −0,018) | (0,060 ; 0,020) |

Le cadre est ◎ │ Ø 0,08 │ B et $U = 3$ µm.

1. Calculer le point de l'axe B dans chaque section, puis les écarts $e_k$.
2. En déduire $2\,e_{\max}$ et le verdict.
3. Quel résultat aurait-on trouvé en mesurant les écarts depuis l'axe $z$ de la machine ?

**Solution**

1. **Écarts.** L'axe B passe en $x_B = 0{,}043$ ; 0,044 et 0,045 mm. Les écarts valent $e_1 = 0{,}020$, $e_2 = 0{,}030$ et $e_3 = 0{,}025$ mm.
2. **Verdict.** $2\,e_{\max} = 0{,}060$ mm ; $0{,}060 + 0{,}003 = 0{,}063 \leq 0{,}08$ : conformité prouvée.
3. **Le piège.** Depuis l'axe $z$, la section 2 serait à $\sqrt{0{,}068^2 + 0{,}018^2} \approx 0{,}0703$ mm, soit $2 \times 0{,}0703 \approx 0{,}141$ mm. On rebuterait une bonne pièce.

::: demonstration

**Données.** Axe B : $x_B = 0{,}0001\,z$, $y_B = 0$ ; centres mesurés à $z = 430$, 440 et 450 mm ; $t = 0{,}08$ mm ; $U = 0{,}003$ mm.

**On cherche.** Les écarts $e_k$ à l'axe B, la valeur $2\,e_{\max}$ et le verdict.

**Raisonnement.** Démonstration directe : dans chaque section, on calcule le point de B, puis la distance du centre à ce point par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md).

**Étape 1, les points de l'axe B.** On remplace $z$ par 430, 440 et 450 dans $x_B = 0{,}0001\,z$. On trouve 0,043 ; 0,044 et 0,045 mm, avec $y_B = 0$.

**Étape 2, les écarts.** Dans chaque section, comme $y_B = 0$ :

$$e_k = \sqrt{(x_k - x_{B,k})^2 + y_k^2}$$

Pour la section 1, les différences valent $0{,}055 - 0{,}043 = 0{,}012$ et $0{,}016$ :

$$e_1 = \sqrt{0{,}012^2 + 0{,}016^2} = \sqrt{0{,}0004} = 0{,}020$$

Pour la section 2, elles valent $0{,}024$ et $-0{,}018$ :

$$e_2 = \sqrt{0{,}024^2 + 0{,}018^2} = \sqrt{0{,}0009} = 0{,}030$$

Pour la section 3, elles valent $0{,}015$ et $0{,}020$ :

$$e_3 = \sqrt{0{,}015^2 + 0{,}020^2} = \sqrt{0{,}000625} = 0{,}025$$

**Étape 3, la décision.** Le plus grand écart est $e_2$. La valeur mesurée est son double, 0,060 mm, que l'on majore de l'incertitude :

$$0{,}060 + 0{,}003 = 0{,}063 \leq 0{,}08$$

**Étape 4, l'erreur de repère.** Depuis l'axe $z$ de la machine, on oublierait $x_B$ :

$$\sqrt{0{,}068^2 + 0{,}018^2} \approx 0{,}0703 \qquad 2 \times 0{,}0703 \approx 0{,}141 > 0{,}08$$

**Conclusion.** Mesurée depuis l'axe B, la coaxialité vaut 0,060 mm et la conformité est prouvée. Mesurée depuis l'axe de la machine, la même pièce serait rebutée à tort.

:::

```python run
from math import hypot

SLOPE_X = 0.0001                  # x_B = SLOPE_X × z, y_B = 0
SECTIONS = [(430, 0.055, 0.016), (440, 0.068, -0.018), (450, 0.060, 0.020)]
ZONE_MM = 0.08
EXPANDED_MM = 0.003


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


offsets = []
for z, x, y in SECTIONS:
    axis_x = SLOPE_X * z
    offset = hypot(x - axis_x, y)
    offsets.append(offset)
    print(f"z = {z} : axe B en x = {fr(axis_x)}, écart {fr(offset)} mm")
coaxiality = 2 * max(offsets)
proven = coaxiality + EXPANDED_MM <= ZONE_MM
verdict = "conformité prouvée" if proven else "pas de preuve"
print(f"2 e max = {fr(coaxiality)} mm : {verdict}")
machine_axis = 2 * max(hypot(x, y) for _, x, y in SECTIONS)
print(f"depuis l'axe de la machine : {fr(machine_axis)} mm")
```

![Exercice 4 : vue de bout des sections de l'alésage 2 à z = 430, 440 et 450 mm ; l'axe B passe en x = 0,043 ; 0,044 ; 0,045 ; écarts des centres à B : 0,020 ; 0,030 ; 0,025 mm ; zone de rayon 0,04 autour de B ; depuis l'axe de la machine, la section 2 serait à 0,070 mm, hors de la zone](img/cgm-repere.svg)

**Sur le graphe.**

- **Croix violettes.** Ce sont les points de l'axe B dans les trois sections, presque confondus en vue de bout.
- **Cercle violet.** C'est la zone de rayon 0,04 mm autour de B ; les trois centres mesurés, en bleu, y sont.
- **Croix grise.** C'est l'axe $z$ de la machine. Le centre 2 en est à 0,070 mm environ : il sort du cercle gris de rayon 0,04 mm.
- **Interprétation.** La zone suit la référence, pas la machine : il faut toujours calculer les écarts dans le repère de B.

## Exercice 5 — La planéité de la face A sur quatre points

**Difficulté : 4/5**

**Énoncé.** La face A, de 100 mm sur 60 mm, porte le cadre ⏥ │ 0,01, une **planéité** : toute la face doit tenir entre deux plans parallèles distants de 0,01 mm. On la palpe aux quatre coins ; les hauteurs mesurées valent, en mm :

| Coin $(x \,;\, y)$ | (0 ; 0) | (100 ; 0) | (100 ; 60) | (0 ; 60) |
|---|---|---|---|---|
| Hauteur $z$ | 0,004 | 0,010 | 0,002 | 0,008 |

Pour quatre points aux coins d'un rectangle, on admet que le plan des moindres carrés s'écrit $z = m + p\,(x - 50) + q\,(y - 30)$. Le nombre $m$ est la moyenne des hauteurs. Les nombres $p$ et $q$ sont les pentes moyennes en $x$ et en $y$.

1. Calculer $m$, $p$ et $q$.
2. Calculer l'écart de chaque coin au plan, puis le défaut de planéité, différence entre le plus grand et le plus petit écart.
3. Avec $U = 2$ µm, que donne la règle de décision ? Peut-on conclure pour toute la face ?

**Solution**

1. **Plan.** $m = 0{,}006$ mm ; $p = 0$ ; $q = -0{,}004 / 120 \approx -3{,}3 \times 10^{-5}$.
2. **Écarts.** Les écarts valent −0,003 ; +0,003 ; −0,003 ; +0,003 mm : la face est **vrillée**, deux coins opposés hauts et deux bas. Le défaut de planéité vaut 0,006 mm.
3. **Verdict.** $0{,}006 + 0{,}002 = 0{,}008 \leq 0{,}01$ : la règle est respectée sur ces 4 points. Cela ne suffit pas pour toute la face, car un creux au milieu passerait inaperçu.

Il faut plus de points. À titre indicatif, le [cours de la Faculté Polytechnique de Mons](https://orbi.umons.ac.be/bitstream/20.500.12907/55546/1/dessinmetro.pdf) (partie 13.3.2.3) conseille au moins 9 points répartis sur une face de 100 mm de côté.

::: demonstration

**Données.** Hauteurs 0,004 ; 0,010 ; 0,002 ; 0,008 mm aux coins (0 ; 0), (100 ; 0), (100 ; 60), (0 ; 60) ; $t = 0{,}01$ mm ; $U = 0{,}002$ mm.

**On cherche.** Le plan des moindres carrés, les écarts des coins et le verdict.

**Raisonnement.** Démonstration directe : on calcule les trois coefficients admis, puis l'écart de chaque coin au plan.

**Étape 1, la hauteur moyenne.** On note $z_1$ à $z_4$ les hauteurs, dans l'ordre du tableau :

$$m = \frac{z_1 + z_2 + z_3 + z_4}{4} = \frac{0{,}004 + 0{,}010 + 0{,}002 + 0{,}008}{4} = 0{,}006$$

**Étape 2, la pente en $x$.** On compare la moyenne du côté $x = 100$ à celle du côté $x = 0$, distants de 100 mm :

$$p = \frac{(z_2 + z_3) - (z_1 + z_4)}{2 \times 100} = \frac{0{,}012 - 0{,}012}{200} = 0$$

**Étape 3, la pente en $y$.** On fait de même entre $y = 60$ et $y = 0$ :

$$q = \frac{(z_3 + z_4) - (z_1 + z_2)}{2 \times 60} = \frac{0{,}010 - 0{,}014}{120} = \frac{-0{,}004}{120}$$

**Étape 4, les écarts.** En $y = 0$, $q\,(y - 30) = +0{,}001$ ; en $y = 60$, il vaut $-0{,}001$. Le plan passe donc à 0,007 mm sur le bord $y = 0$ et à 0,005 mm sur le bord $y = 60$ :

$$0{,}004 - 0{,}007 = -0{,}003 \qquad 0{,}010 - 0{,}007 = 0{,}003$$

Sur le bord $y = 60$ :

$$0{,}002 - 0{,}005 = -0{,}003 \qquad 0{,}008 - 0{,}005 = 0{,}003$$

**Étape 5, la planéité et la décision.** Le défaut est l'écart entre le plus haut et le plus bas :

$$0{,}003 - (-0{,}003) = 0{,}006 \qquad 0{,}006 + 0{,}002 = 0{,}008 \leq 0{,}01$$

**Conclusion.** Le défaut de planéité vaut 0,006 mm sur ces 4 points, et la règle de décision y est respectée. Il faut plus de points pour conclure sur toute la face.

:::

```python run
CORNERS = [(0, 0, 0.004), (100, 0, 0.010), (100, 60, 0.002), (0, 60, 0.008)]
CENTER_X, CENTER_Y = 50, 30
LENGTH_X, LENGTH_Y = 100, 60
ZONE_MM = 0.01
EXPANDED_MM = 0.002


def fr(value, digits=3):
    return f"{value:+.{digits}f}".replace(".", ",").replace("-", "−")


z1, z2, z3, z4 = (z for _, _, z in CORNERS)
mean_height = (z1 + z2 + z3 + z4) / 4
slope_x = ((z2 + z3) - (z1 + z4)) / (2 * LENGTH_X)
slope_y = ((z3 + z4) - (z1 + z2)) / (2 * LENGTH_Y)
residuals = []
for x, y, z in CORNERS:
    tilt = slope_x * (x - CENTER_X) + slope_y * (y - CENTER_Y)
    residuals.append(z - (mean_height + tilt))
print("écarts au plan :", " ; ".join(fr(e) for e in residuals), "mm")
flatness = max(residuals) - min(residuals)
print(f"planéité : {flatness:.3f} mm".replace(".", ","))
proven = flatness + EXPANDED_MM <= ZONE_MM
print("règle respectée sur 4 points" if proven else "règle non respectée")
```

![Exercice 5 : face A de 100 × 60 mm palpée aux 4 coins ; hauteurs 0,004 ; 0,010 ; 0,002 ; 0,008 mm ; plan des moindres carrés à 0,007 sur le bord y = 0 et 0,005 sur le bord y = 60 ; écarts −0,003 ; +0,003 ; −0,003 ; +0,003 : face vrillée ; planéité 0,006 mm](img/cgm-face.svg)

**Sur le graphe.**

- **Rectangle.** C'est la face A vue de dessus, avec la hauteur mesurée à chaque coin.
- **Signes.** Les écarts au plan alternent : deux coins opposés au-dessus, les deux autres en dessous.
- **Profil de droite.** Les bords $y = 0$ et $y = 60$, vus de côté, se croisent : c'est la signature d'une face vrillée.
- **Interprétation.** Le plan des moindres carrés absorbe l'inclinaison de la face. Il ne reste que le défaut de forme, 0,006 mm.

## Exercice 6 — Le programme du carter

**Difficulté : 4/5**

Le programme de contrôle du carter palpe trois surfaces :

- la face A, en 16 points ;
- l'alésage 1 (référence B, longueur 40 mm), en 3 sections de 8 points ; les sections extrêmes sont aux deux bouts, à 40 mm l'une de l'autre ;
- l'alésage 2, en 5 sections de 8 points ; son milieu est à 440 mm du milieu de l'alésage 1.

Les centres des sections extrêmes de l'alésage 1 sont connus à ± 1 µm. On suppose le centre de la section du milieu exact.

1. Au pire, de combien l'axe B mesuré peut-il être décalé au milieu de l'alésage 2 ?
2. Le programme donne une perpendicularité de 0,031 mm pour l'alésage 1 (zone 0,05). Il donne une coaxialité de 0,082 mm pour l'alésage 2 (zone 0,08). Il annonce $U = 3$ µm pour les deux. Quels sont les verdicts ?
3. Ce $U = 3$ µm est-il crédible pour la coaxialité ? Comment réduire l'erreur de la question 1 ?

![Exercice 6 : programme de contrôle du carter ; face A palpée en 16 points ; alésage 1 (référence B) palpé en 3 sections de 8 points sur ses 40 mm ; alésage 2 palpé en 5 sections de 8 points ; les deux alésages sont distants de 440 mm](img/cgm-programme.svg)

**Solution**

1. **Décalage.** Au pire, l'axe B se décale de 22 µm au milieu de l'alésage 2. C'est plus de la moitié du rayon de la zone de coaxialité, 40 µm.
2. **Verdicts.** La perpendicularité est prouvée conforme. La coaxialité, avec le $U$ annoncé, est dans la zone d'incertitude, comme dans l'exemple.
3. **Incertitude.** Non. Un axe décalé de 22 µm change chaque écart de 22 µm au plus, donc la valeur $2\,e_{\max}$ de 44 µm au plus. Le $U$ annoncé oublie cette erreur : on ne décide rien avec lui.

Pour réduire l'erreur, plusieurs remèdes se complètent :

- **Plus de points.** Des sections mieux palpées donnent des centres mieux connus. Écarter davantage les sections est impossible : elles sont déjà aux deux bouts.
- **Une autre référence.** Le bureau d'études peut choisir la droite commune aux deux alésages, notée B-C, où C est l'axe de l'alésage 2. L'arbre s'appuie sur les deux, et l'effet de levier disparaît presque.

::: demonstration

**Données.** Deux centres distants de $\ell = 40$ mm, connus à $\delta = 1$ µm près. L'alésage 2 est à $L = 440$ mm du milieu de l'alésage 1. Résultats : 0,031 mm (zone 0,05) et 0,082 mm (zone 0,08), avec $U = 0{,}003$ mm.

**On cherche.** Le décalage $d$ de l'axe B, les deux verdicts et l'effet de $d$ sur la coaxialité.

**Raisonnement.** Démonstration directe : un agrandissement de Thalès pour l'effet de levier, puis la règle de décision.

**Étape 1, la pente de l'axe B.** Au pire, un centre est trop haut de $\delta$ et l'autre trop bas de $\delta$. Sur la longueur $\ell$, l'axe B penche de $2\delta$.

**Étape 2, le décalage.** L'axe mesuré croise l'axe vrai au milieu de l'alésage 1. Par [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md), les décalages sont proportionnels aux distances à ce point :

$$\frac{d}{L} = \frac{2\delta}{\ell}$$

On isole $d$ en multipliant les deux membres par $L$ :

$$d = \frac{2\delta L}{\ell} = \frac{2 \times 1 \times 440}{40} = 22 \text{ µm}$$

**Étape 3, les verdicts avec le $U$ annoncé.** Pour la perpendicularité ($v = 0{,}031$ mm, $t = 0{,}05$ mm), le résultat majoré reste sous la limite :

$$v + U = 0{,}031 + 0{,}003 = 0{,}034 \leq 0{,}05$$

Pour la coaxialité ($v = 0{,}082$ mm, $t = 0{,}08$ mm), le résultat minoré est sous la limite, le résultat majoré au-dessus :

$$v - U = 0{,}079 \leq t = 0{,}08 < 0{,}085 = v + U$$

**Étape 4, l'effet sur la coaxialité.** Quand l'axe B se décale de $d$, la distance d'un centre à cet axe change de $d$ au plus : c'est l'inégalité triangulaire. La valeur $2\,e_{\max}$ change donc de $2d$ au plus :

$$2d = 2 \times 22 = 44 \text{ µm}$$

Pour que cet effet ne dépasse pas 3 µm, il faudrait connaître chaque centre à 0,068 µm près. La machine du cours sur l'[incertitude sur MMT](mmt-incertitude-mesure.md) a déjà une erreur maximale tolérée de plus de 1,8 µm.

**Conclusion.** L'axe B peut se décaler de 22 µm. La perpendicularité est prouvée conforme. Pour la coaxialité, l'incertitude annoncée est trop petite : il faut d'abord mieux établir la référence.

:::

```python run
CENTER_ERROR_UM = 1        # erreur sur un centre
SPAN_MM = 40               # écart entre les deux centres extrêmes
DISTANCE_MM = 440          # du milieu de l'alésage 1 à celui de l'alésage 2
EXPANDED_MM = 0.003
FEATURES = (("perpendicularité", 0.031, 0.05), ("coaxialité", 0.082, 0.08))


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


shift = 2 * CENTER_ERROR_UM * DISTANCE_MM / SPAN_MM
print(f"décalage de l'axe B : {shift:.0f} µm")
print(f"effet sur la coaxialité : {2 * shift:.0f} µm au plus")
for name, measured, zone in FEATURES:
    if measured + EXPANDED_MM <= zone:
        verdict = "conformité prouvée"
    elif measured - EXPANDED_MM > zone:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    result = f"{fr(measured)} ± {fr(EXPANDED_MM)}"
    print(f"{name} : {result} pour {fr(zone, 2)} : {verdict}")
```

![Exercice 6 : effet de levier, écarts très agrandis ; les centres des sections extrêmes de l'alésage 1, distantes de 40 mm, sont connus à ± 1 µm ; au pire, l'axe B penche de 2 µm sur 40 mm ; prolongé à 440 mm, il se décale de 22 µm, plus de la moitié du rayon de zone 40 µm](img/cgm-graphe-ex3.svg)

**Sur le graphe.**

- **Points violets.** Les deux centres de l'alésage 1, décalés de ± 1 µm.
- **Axe violet.** L'axe B mesuré, qui passe par eux.
- **Segment rouge.** Prolongé sur 440 mm, l'axe mesuré s'écarte de 22 µm de l'axe vrai.
- **Interprétation.** Une petite erreur près de la référence devient grande loin d'elle : c'est l'effet de levier.

## Exercice 7 — Combien de carters dans la zone de doute ? (exercice pivot : organiser le contrôle en série)

**Difficulté : 5/5**

**Énoncé.** Un carter est contrôlé en série, 400 pièces par mois. Le cadre est ◎ │ Ø 0,08 │ B. Le programme A dure 6 min et donne $U = 3$ µm. On admet que ce budget compte bien l'erreur sur l'axe B.

Huit carters ont donné, en mm : 0,050 ; 0,072 ; 0,056 ; 0,068 ; 0,054 ; 0,070 ; 0,064 ; 0,062.

Un carter dans la zone d'incertitude, ou **zone de doute**, est remesuré 4 fois. Le méthodiste propose un programme B : une section de plus sur la référence, 1 min de plus par carter, mais $U = 2$ µm. On remesure toujours avec le programme A, donc 24 min de plus.

![Exercice 7 : les valeurs de coaxialité de la série suivent une cloche ; la limite 0,08 et l'incertitude U définissent une zone de doute de 0,077 à 0,083 mm avec le programme A, de 0,078 à 0,082 mm avec le programme B ; chaque carter qui tombe dans cette zone est remesuré 4 fois](img/cgm-serie.svg)

**Rappel.** [La moyenne et l'écart type](../fil-4-statistiques/ecart-type-dispersion.md) : $\bar{x}$ est la somme des valeurs divisée par leur nombre ; pour un échantillon, $s = \sqrt{\sum (x_i - \bar{x})^2 / (n - 1)}$.

**Rappel.** [La loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) : si $X$ suit $\mathcal{N}(\mu, \sigma)$, alors $P(a < X \leq b) = \Phi\big((b - \mu)/\sigma\big) - \Phi\big((a - \mu)/\sigma\big)$, où $\Phi$ est la fonction de répartition de $\mathcal{N}(0, 1)$.

1. Calculer la moyenne et l'écart type des huit valeurs.
2. On admet que les résultats suivent à peu près $\mathcal{N}(\bar{x}, s)$. Quelle proportion de carters tombe dans la zone d'incertitude avec le programme A ?
3. Même question avec le programme B.
4. Comparer les temps de contrôle mensuels supplémentaires des deux programmes, puis conclure.

**Solution**

1. **Série.** $\bar{x} = 0{,}496 / 8 = 0{,}062$ mm et $s = \sqrt{448 / 7} = 8$ µm.
2. **Programme A.** Zone de doute de 0,077 à 0,083 mm : $P_A = \Phi(2{,}625) - \Phi(1{,}875) \approx 0{,}0261$. C'est environ 2,6 %, soit 10,4 carters par mois.
3. **Programme B.** Zone de 0,078 à 0,082 mm : $P_B = \Phi(2{,}5) - \Phi(2) \approx 0{,}0165$. C'est environ 1,7 %, soit 6,6 carters par mois.
4. **Temps.** Le programme A demande environ 250 min de remesures par mois. Le programme B demande 400 min de plus en série et 159 min de remesures, soit environ 559 min. Il réduit les doutes, mais coûte plus qu'il ne rapporte.

**Décision : on garde le programme A et on remesure 4 fois les carters de la zone de doute. Cela prend environ 250 min par mois, contre 559 min avec le programme B.**

::: demonstration

**Données.** Huit valeurs de coaxialité ; $t = 0{,}08$ mm ; $U_A = 0{,}003$ mm, $U_B = 0{,}002$ mm ; 400 carters par mois ; remesure 24 min ; surcoût de B 1 min par carter.

**On cherche.** $\bar{x}$, $s$, les proportions de carters dans la zone de doute et les temps mensuels.

**Raisonnement.** Démonstration directe : la série donne la loi des résultats, et la règle de décision donne la zone de doute $]t - U \,;\, t + U]$. La loi normale donne la proportion qui y tombe.

**Étape 1, la moyenne.** On ajoute les $n = 8$ valeurs, puis on divise par leur nombre :

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i = \frac{0{,}496}{8} = 0{,}062 \text{ mm}$$

**Étape 2, l'écart type.** Les écarts à 0,062, en µm, valent −12 ; 10 ; −6 ; 6 ; −8 ; 8 ; 2 ; 0. La somme de leurs carrés vaut 448 µm² :

$$s = \sqrt{\frac{448}{7}} = \sqrt{64} = 8 \text{ µm}$$

**Étape 3, le programme A.** On centre et on réduit les bornes 0,077 et 0,083 :

$$\frac{0{,}077 - 0{,}062}{0{,}008} = 1{,}875 \qquad \frac{0{,}083 - 0{,}062}{0{,}008} = 2{,}625$$

La calculatrice donne :

$$P_A = \Phi(2{,}625) - \Phi(1{,}875) \approx 0{,}99567 - 0{,}96960 = 0{,}02607$$

**Étape 4, le programme B.** Les bornes 0,078 et 0,082 donnent 2 et 2,5 :

$$P_B = \Phi(2{,}5) - \Phi(2) \approx 0{,}99379 - 0{,}97725 = 0{,}01654$$

**Étape 5, les temps.** On multiplie par 400 carters, puis par 24 min de remesure. Pour le programme A :

$$400 \times 0{,}02607 \times 24 \approx 250 \text{ min}$$

Pour le programme B, on ajoute 1 min par carter :

$$400 \times 1 + 400 \times 0{,}01654 \times 24 \approx 559 \text{ min}$$

**Conclusion.** Le programme A laisse environ 2,6 % de carters dans le doute. Leur remesure prend 250 min par mois, moins que les 559 min du programme B.

:::

```python run
from statistics import NormalDist, mean, stdev

RESULTS_MM = [0.050, 0.072, 0.056, 0.068, 0.054, 0.070, 0.064, 0.062]
ZONE_MM = 0.08
MONTHLY_COUNT = 400
REMEASURE_MIN = 24
PROGRAMS = {"A": (0.003, 0), "B": (0.002, 1)}   # U (mm), minutes en plus


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


average = mean(RESULTS_MM)
deviation = stdev(RESULTS_MM)
law = NormalDist(average, deviation)
print(f"moyenne {fr(average * 1000)} µm, écart type {fr(deviation * 1000)} µm")
for name, (expanded, extra_min) in PROGRAMS.items():
    doubt = law.cdf(ZONE_MM + expanded) - law.cdf(ZONE_MM - expanded)
    doubtful = MONTHLY_COUNT * doubt
    minutes = MONTHLY_COUNT * extra_min + doubtful * REMEASURE_MIN
    print(f"programme {name} : {fr(100 * doubt)} % dans le doute, "
          f"{fr(doubtful)} carters, {minutes:.0f} min par mois")
```

![Exercice 7 : loi normale des valeurs de coaxialité, moyenne 0,062 mm, écart type 0,008 mm ; limite 0,08 ; zone de doute du programme A de 0,077 à 0,083 mm, aire ≈ 2,6 % ; zone du programme B de 0,078 à 0,082 mm, aire ≈ 1,7 % ; temps mensuel A ≈ 250 min, B ≈ 559 min](img/cgm-serie-graphe.svg)

**Sur le graphe.**

- **Cloche bleue.** C'est la loi des résultats de la série, centrée sur 0,062 mm.
- **Bande orange.** C'est la zone de doute du programme A, de 0,077 à 0,083 mm ; son aire vaut environ 2,6 %.
- **Bande violette.** Celle du programme B, plus étroite, de 0,078 à 0,082 mm, environ 1,7 %.
- **Barres de droite.** Elles comparent les temps mensuels : 250 min pour A, 559 min pour B.
- **Interprétation.** Réduire $U$ ne vaut que si le temps gagné sur les remesures dépasse le temps ajouté à chaque pièce.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Les écarts de 3 centres à l'axe B valent 0,010 ; 0,022 et 0,015 mm. Quelle valeur de coaxialité la machine affiche-t-elle ?
2. Une zone a pour diamètre 0,05 mm. La valeur mesurée est 0,047 mm, avec une incertitude élargie de 2 µm. Quel est le verdict ?
3. Un alésage a 4 lobes réguliers. On le palpe avec 4 points espacés de 90°. Quel défaut de forme voit-on ?
4. Les deux centres d'une référence sont à 50 mm l'un de l'autre, faux de 1 µm en sens opposés. De combien l'axe est-il décalé à 300 mm de leur milieu ?
5. Cette question vient du cours sur l'incertitude sur MMT. L'écart type de répétabilité vaut 2 µm. Que devient-il pour la moyenne de 4 mesures ?

**Solution**

1. **0,044 mm.** Le plus grand écart décide, et on le double pour obtenir un diamètre. À revoir : [La valeur de coaxialité](#la-valeur-de-coaxialite).
2. **Conformité prouvée.** Le résultat majoré vaut 0,049 mm : il reste sous 0,05 mm. À revoir : [La décision](#la-decision).
3. **Aucun.** Les 4 points tombent au même endroit de chaque lobe : la machine voit un cercle parfait. À revoir : [Exercice 3](#exercice-3-le-piege-des-lobes).
4. **12 µm.** L'axe penche de 2 µm sur 50 mm, et 300 mm font 6 fois plus. À revoir : [Exercice 6](#exercice-6-le-programme-du-carter).
5. **1 µm.** On divise par la racine de 4, donc par 2. À revoir : [Incertitude sur MMT](mmt-incertitude-mesure.md).

## L'essentiel

- Un contrôle géométrique sur MMT se fait en quatre actes : références, élément contrôlé, écart à la zone, décision avec $U$.
- Les formes parfaites sont ajustées sur les points palpés. On écrit le critère d'ajustement dans le rapport.
- L'écart $e$ est un rayon, la zone est donnée par son diamètre $t$ :
  - $\boldsymbol{2 \, e_{\max} \leq t}$
- Une tolérance géométrique n'a qu'une limite haute. La conformité est prouvée si la valeur mesurée $v$, majorée de $U$, la respecte :
  - $\boldsymbol{v + U \leq t}$
- La non-conformité est prouvée si la valeur minorée de $U$ dépasse la limite. Entre les deux, on ne décide pas :
  - $\boldsymbol{v - U > t}$
- Une erreur d'angle sur la référence est multipliée par la distance à l'élément contrôlé.
- Pour voir des lobes, on prend plus de 2 points par lobe.
- À quoi cela sert : recevoir une pièce, régler un litige, améliorer un programme de mesure.
- Image mentale : une longue règle posée sur une référence courte ; le moindre jeu à un bout devient grand à l'autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Programmer un contrôle | références, élément, écart, décision | Ce que la notion représente |
| Ajuster un cercle sur des points réguliers | $R$ : moyenne des distances $r_i$ ; $a$, $b$ : moyennes doublées des $r_i\cos\theta_i$ et $r_i\sin\theta_i$ | Les formules |
| Évaluer une coaxialité | $2 e_{\max} \leq t$, avec $e_{\max}$ le plus grand écart à l'axe de référence | Les formules |
| Prouver une conformité | $v + U \leq t$, avec $v$ la valeur mesurée et $U$ son incertitude élargie | Exercices 1 et 2 |
| Prouver une non-conformité | $v - U > t$ | Exemple travaillé |
| Sortir de la zone d'incertitude | fixer un nombre de mesures, garder la moyenne, recalculer $U$ | Exemple travaillé |
| Éviter les lobes invisibles | plus de 2 points par lobe, angles de départ décalés | Exercice 3 |
| Calculer un écart depuis la référence | $e_k$ depuis le point de l'axe B de la même section | Exercice 4 |
| Évaluer une planéité | plan des moindres carrés, puis plus grand écart moins plus petit écart | Exercice 5 |
| Mesurer l'effet d'une référence courte | décalage = pente de l'axe × distance | Exercice 6 |
| Organiser le contrôle en série | part de la série dans $]t - U \,;\, t + U]$ par la loi normale | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Bourdet, *Métrologie 3D des spécifications géométriques*, ENS Paris-Saclay](http://webserv.lurpa.ens-paris-saclay.fr/files/bourdet/doc_poly_diaporamas/Diapo_9_Metro_3D.pdf) : critères d'ajustement, axe réel construit avec des cercles de 8 points.
- [Ministère de l'Éducation nationale, *Exploitation du concept G.P.S.*, 1999, sur Éduscol STI](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/3787/3787-tolerancement-gps.pdf) : zone de tolérance d'une coaxialité.
- [*JCGM 106:2012*, Bureau international des poids et mesures](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf) : règle de décision et risque de 2,3 % (en anglais).
- [NIST/SEMATECH, *e-Handbook of Statistical Methods*, « Single-trace roundness design »](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3441.htm) : centre et rayon du cercle des moindres carrés (en anglais).
- [Édouard Rivière-Lorphèvre, *Dessin technique, métrologie dimensionnelle et CAO*, Faculté Polytechnique de Mons, 2022](https://orbi.umons.ac.be/bitstream/20.500.12907/55546/1/dessinmetro.pdf) : nombre de points à palper sur une face.

## Vidéos et liens

- [Vidéo — IUT Acy Métrologie : 4 MMT Palpage cylindre](https://www.youtube.com/watch?v=1WLm0nieZDc)
- [Vidéo — Guillaume Fraysse : Cotation GPS, 5.b Références](https://www.youtube.com/watch?v=q4tn6syXxfc)
- [Vidéo — Hey m'sieur ! : Cotation géométrique, la coaxialité (cours)](https://www.youtube.com/watch?v=PZnffCRm65g)
- [YouTube — contrôle de coaxialité sur machine à mesurer tridimensionnelle](https://www.youtube.com/results?search_query=contr%C3%B4le+coaxialit%C3%A9+MMT+machine+%C3%A0+mesurer+tridimensionnelle)
- [YouTube — cotation ISO GPS et contrôle tridimensionnel](https://www.youtube.com/results?search_query=cotation+ISO+GPS+contr%C3%B4le+tridimensionnel)
- [ISO 1101, spécification géométrique des produits, tolérancement géométrique](https://www.iso.org/fr/standard/66777.html)
- [Wikipédia, machine à mesurer tridimensionnelle](https://fr.wikipedia.org/wiki/Machine_%C3%A0_mesurer_tridimensionnelle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
