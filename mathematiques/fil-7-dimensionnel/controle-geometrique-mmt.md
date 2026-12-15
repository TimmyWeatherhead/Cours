---
id: Timmy-MAT-DIM-CGEO-001
titre: Contrôler une tolérance géométrique sur MMT : références, zone et verdict
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, MMT, contrôle géométrique, coaxialité, références, moindres carrés, ISO 14253-1]
ordre: 8
resume: Sur la machine à mesurer, un cadre ISO 1101 devient un programme en quatre actes. On palpe les références et l'on construit leurs axes et plans parfaits, on ajuste l'élément contrôlé par moindres carrés, on mesure son écart à la zone, puis on décide en tenant compte de l'incertitude.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [incertitude sur MMT](mmt-incertitude-mesure.md) · [décision de conformité](decision-conformite-capabilite-mesure.md) · [état de surface](etat-surface-rugosite.md) (BUT) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · **Sert à** : la réception complète d'une pièce ; ce cours ferme le fil 7

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » et R2.04 « Mathématiques appliquées et outils scientifiques » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place du contrôle sur machine à mesurer tridimensionnelle et de l'ajustement par moindres carrés, n'a pas pu être relu)

# Ce que la notion représente

## Un cadre devient un programme

<!-- zone-niveau cadre-phrase : Terminale → BAC+2 -->
::: niveau Terminale
Sur le plan, le cadre ◎ │ Ø 0,08 │ B se lit comme une phrase : « l'axe de l'alésage 2 reste dans un cylindre de diamètre 0,08 mm autour de l'axe B ».

En géométrie dans l'espace, un point $M$ est dans ce cylindre quand sa distance à la droite B ne dépasse pas le rayon, 0,04 mm. Cette distance est la longueur $MH$, où $H$ est le projeté orthogonal de $M$ sur la droite B.

La [machine à mesurer tridimensionnelle](mmt-incertitude-mesure.md) (MMT) transforme cette phrase en un programme en quatre actes :
:::

::: niveau BAC+1
Sur le plan, le cadre ◎ │ Ø 0,08 │ B signifie : « l'axe de l'alésage 2 reste dans un cylindre de diamètre $t = 0{,}08$ mm dont l'axe est la droite B ».

Un point est dans ce cylindre quand sa distance à la droite B est au plus $t/2 = 0{,}04$ mm. Sur la [MMT](mmt-incertitude-mesure.md), la phrase devient un programme en quatre actes :
:::

::: niveau BAC+2
Sur le plan, ◎ │ Ø 0,08 │ B est une phrase : « l'axe de l'alésage 2 reste dans un cylindre de diamètre 0,08 mm autour de l'axe B ». Sur la [MMT](mmt-incertitude-mesure.md), cette phrase devient un programme en quatre actes :
:::

<!-- zone-niveau quatre-actes : Terminale → BAC+2 -->
::: niveau Terminale
1. **Palper la référence.** La bille de la machine touche l'alésage 1 en quelques points (on dit **palper**) ; on en déduit une droite parfaite, l'axe B.
2. **Ajuster l'élément contrôlé.** Dans chaque coupe de l'alésage 2, les 8 points palpés ne sont jamais exactement sur un cercle. On choisit le cercle « le plus proche » : celui qui rend la plus petite possible la somme des carrés des écarts entre chaque point et le cercle. C'est la méthode des **moindres carrés**.
3. **Calculer l'écart.** On mesure la distance de chaque centre de l'alésage 2 à l'axe B. Sur le carter, le plus éloigné est à 0,041 mm, juste au-delà du rayon 0,04 mm.
4. **Décider.** On tient compte de l'incertitude de mesure. Sur le carter, elle vaut $U = 3$ µm : avec un résultat aussi proche de la limite, la pièce n'est prouvée ni bonne, ni mauvaise.

Deux notions sont nouvelles. L'option mathématiques complémentaires de terminale applique les moindres carrés à une droite, la droite des moindres carrés d'un nuage de points ; l'ajustement d'un cercle ou d'un cylindre est hors programme du lycée : il relève du supérieur.

En physique-chimie, une mesure s'accompagne de son incertitude-type $u$. Le contrôle industriel prend une marge plus large, l'**incertitude élargie** $U$, le plus souvent égale au double de $u$ : c'est une notion du supérieur, absente des programmes du lycée, vue au cours sur l'[incertitude sur MMT](mmt-incertitude-mesure.md). Ici $U = 3$ µm correspond à $u ≈ 1{,}5$ µm.
:::

::: niveau BAC+1
1. Palper la référence (l'alésage 1) et construire son **élément associé**, la droite parfaite B, ajustée sur les centres des sections.
2. Palper l'élément contrôlé (l'alésage 2) et ajuster dans chaque section le cercle qui minimise la somme des carrés des écarts radiaux : la méthode des [moindres carrés](../fil-5-algorithmique/moindres-carres.md), appliquée à un cercle dont le centre et le rayon sont les trois inconnues.
3. Calculer l'écart $e_k$ de chaque centre à l'axe B et garder le plus grand : $e_{\max} = 0{,}041$ mm sur le carter.
4. Décider avec la [règle de décision](decision-conformite-capabilite-mesure.md) de l'ISO 14253-1 et l'incertitude élargie $U = k\,u_c$, avec $k = 2$ (GUM) ; ici $U = 3$ µm.
:::

::: niveau BAC+2
1. palper la référence et construire son élément parfait, ici l'axe B ;
2. palper l'élément contrôlé et ajuster sa forme parfaite, ici un cylindre, par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) ;
3. calculer l'écart de cet élément à la zone de tolérance ;
4. décider, avec la [règle de décision](decision-conformite-capabilite-mesure.md) et l'incertitude $U$.
:::

```mermaid
flowchart TB
    A1["1. Palper la référence :<br/>axe B parfait"] --> A2["2. Palper l'élément :<br/>cylindre ajusté"]
    A2 --> A3["3. Écart de l'axe<br/>réel à l'axe B"]
    A3 --> A4{"4. Valeur ± U<br/>face à la zone"}
    A4 --> C["Conforme<br/>prouvé"]
    A4 --> N["Non conforme<br/>prouvé"]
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
Le programme pose la pièce comme dans son montage réel : les références du plan servent à construire le repère de la pièce, dans lequel la machine exprime ensuite tous les points palpés.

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
| élément associé | forme parfaite ajustée sur les points palpés | cylindre des moindres carrés |
| critère d'association | règle de l'ajustement | moindres carrés, ou zone minimale |
| section | coupe de l'alésage où l'on palpe un cercle | 8 points par section |
| axe extrait | ligne des centres des sections | 5 centres sur l'alésage 2 |
| écart $e$ | distance d'un centre réel à l'axe de référence | 0,041 mm |
| valeur de coaxialité | diamètre du plus petit cylindre autour de B qui contient l'axe | $2e = 0{,}082$ mm |
| effet de levier | erreur d'angle d'une référence amplifiée par la distance | 2 µm sur 40 mm donnent 22 µm à 440 mm |

> **À retenir** : la MMT reconstruit les axes et plans parfaits à partir de points réels, par un ajustement de moindres carrés, puis mesure l'écart à la zone de tolérance. Le verdict applique la règle de décision : un résultat géométrique ne vaut rien sans son incertitude.

# Les formules

## L'élément associé

Dans chaque section, on palpe $n$ points et l'on ajuste le cercle des moindres carrés, de centre $(a \,; b)$ et de rayon $R$ :

$$\min_{a,\, b,\, R} \ \sum_{i=1}^{n} \left( \sqrt{(x_i - a)^2 + (y_i - b)^2} - R \right)^2$$

L'axe extrait passe par les centres des sections. Pour une référence, on ajuste en plus une droite sur ces centres, encore par moindres carrés : c'est l'axe B.

**Sur le schéma.**

- **Sections.** On en palpe plusieurs, réparties sur toute la longueur de l'alésage, 8 points chacune.
- **Angle de départ.** Il tourne de 15° d'une section à l'autre.
- **Interprétation.** Le nombre et la place des points décident de ce que la machine voit : ainsi, une forme à lobes ne tombe pas toujours sous les mêmes points.

![Stratégie de palpage : 1. trois sections le long de l'alésage, 8 points chacune ; 2. vues de bout superposées : l'angle de départ tourne de 15° d'une section à l'autre, pour ne pas toucher toujours les mêmes lobes](img/cgm-sections.svg)

## La valeur de coaxialité

Dans chaque section $k$ de l'élément contrôlé, on calcule la distance $e_k$ de son centre $(x_k \,; y_k)$ au point de l'axe B dans le même plan, $(x_{B,k} \,; y_{B,k})$, par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) :

$$e_k = \sqrt{(x_k - x_{B,k})^2 + (y_k - y_{B,k})^2}$$

La zone est un cylindre de diamètre $t$ centré sur B. L'axe est dedans si son point le plus éloigné l'est, donc :

$$2 \, e_{\max} \leq t$$

**Ce que cela représente.**

- **Données.** L'axe B prolongé jusqu'à l'alésage 2, et les centres des 5 sections de l'alésage 2.
- **Méthode.** On calcule chaque écart $e_k$, puis on garde le plus grand : $e_{\max} = \max_k e_k$.
- **Résultat.** L'axe est dans la zone si $e_{\max} \leq t / 2$, soit $2\,e_{\max} \leq t$.
- **Interprétation.** Le centre le plus éloigné décide. La machine affiche $2\,e_{\max}$, pour comparer directement au diamètre de la zone.

::: demonstration Pourquoi on compare 2 e max au diamètre

**Données.** Une zone cylindrique de diamètre $t$ d'axe B ; des centres à des distances $e_1, \ldots, e_5$ de B.

**Raisonnement.** Démonstration directe : un point est dans un cylindre quand sa distance à l'axe ne dépasse pas le rayon.

Le rayon de la zone est la moitié de son diamètre :

$$r = \frac{t}{2}$$

L'axe extrait est dans la zone quand chacun de ses points y est :

$$e_k \leq \frac{t}{2} \quad \text{pour tout } k$$

Tous les écarts sont inférieurs ou égaux à $\frac{t}{2}$ si et seulement si le plus grand l'est, car $e_k \leq e_{\max}$ pour tout $k$ :

$$e_{\max} \leq \frac{t}{2}$$

On multiplie les deux membres par 2, un nombre strictement positif, ce qui conserve l'inégalité et donne une condition équivalente :

$$2\,e_{\max} \leq t$$

**Conclusion.** L'axe est dans la zone si et seulement si $2\,e_{\max} \leq t$ : la valeur affichée se compare directement au diamètre de la zone.

:::

![Coaxialité vue de côté, écarts très agrandis : l'axe de référence B est ajusté sur les sections de l'alésage 1, puis prolongé jusqu'à l'alésage 2 ; dans chaque section de l'alésage 2, on mesure la distance e du centre réel à l'axe B ; la zone est un cylindre de rayon t / 2 autour de B ; conforme si 2 e max ≤ t](img/cgm-coax.svg)

## La décision

Une tolérance géométrique n'a qu'une limite haute $t$, car la valeur idéale est 0. Pour un résultat $x$ d'incertitude $U$ :

$$\text{conformité prouvée si } x + U \leq t$$

$$\text{non-conformité prouvée si } x - U > t$$

Entre les deux, le résultat est dans la zone d'incertitude, comme au cours sur la [décision de conformité](decision-conformite-capabilite-mesure.md).

| Symbole | Signification | Exemple sur le carter |
|---|---|---|
| $(a \,; b)$, $R$ | centre et rayon du cercle ajusté dans une section | une section de l'alésage 2 |
| $e_k$ | écart du centre de la section $k$ à l'axe B | 0,021 à 0,041 mm |
| $e_{\max}$ | plus grand écart | 0,041 mm |
| $2 e_{\max}$ | valeur de coaxialité affichée | 0,082 mm |
| $t$ | diamètre de la zone | 0,08 mm |
| $U$ | incertitude élargie du programme | 3 µm |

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

La rugosité, vue au cours sur l'[état de surface](etat-surface-rugosite.md), intervient aussi : la bille du palpeur ne descend pas au fond des stries, et le logiciel filtre le profil palpé avant d'ajuster les formes.

# Exemple travaillé

**La coaxialité des alésages du carter.** Le plan impose ◎ │ Ø 0,08 │ B sur l'alésage 2, B étant l'axe de l'alésage 1. Le budget de ce programme, construit sur une pièce étalon comme au cours sur la MMT, donne $U = 3$ µm pour une mesure. Que conclure ?

**Étape 1, la référence.** On palpe l'alésage 1 en 3 sections de 8 points, réparties sur ses 40 mm. On ajuste un cercle par section, puis une droite sur les 3 centres : c'est l'axe B.

**Étape 2, l'élément contrôlé.** On palpe l'alésage 2 en 5 sections de 8 points, l'angle de départ tournant de 15° d'une section à l'autre, et l'on ajuste un cercle par section.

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

$$x - U = 0{,}082 - 0{,}003 = 0{,}079 \leq 0{,}08$$

La non-conformité n'est pas prouvée.

$$x + U = 0{,}082 + 0{,}003 = 0{,}085 > 0{,}08$$

La conformité ne l'est pas non plus : le résultat est dans la zone d'incertitude.

**Étape 5, mesurer mieux.** On répète le programme 4 fois et l'on garde la moyenne : 0,077 mm. La répétabilité est divisée par 2 et le budget donne $U = 2$ µm :

$$x + U = 0{,}077 + 0{,}002 = 0{,}079 \leq 0{,}08$$

La conformité est prouvée, de justesse. Près d'une limite, le verdict se joue sur la stratégie de mesure : c'est pour cela que l'on construit le budget d'incertitude avant le contrôle.

![Exemple : coaxialité de l'alésage 2 ; 1. écarts e des 5 sections à l'axe B : 0,021 ; 0,034 ; 0,041 ; 0,037 ; 0,029 mm ; e max = 0,041 ; 2. valeur 2e = 0,082 mm ± 0,003 : à cheval sur la limite 0,08, zone d'incertitude ; moyenne de 4 mesures : 0,077 ± 0,002, conformité prouvée](img/cgm-graphe-ex.svg)

**Sur le graphe.**

- **À gauche.** Seule la section 3 dépasse la ligne $t/2 = 0{,}04$.
- **Barre orange.** La première mesure, 0,082 ± 0,003, chevauche la limite 0,080.
- **Barre verte.** La moyenne de 4 mesures, 0,077 ± 0,002, reste tout entière à gauche de la limite.
- **Interprétation.** Une meilleure stratégie de mesure suffit à sortir de la zone d'incertitude.

# Pièges classiques

> **Piège classique** : ignorer le critère d'association. Le logiciel peut ajuster les formes par moindres carrés ou par zone minimale (la zone la plus serrée possible). Sur une forme imparfaite, les deux critères donnent des axes un peu différents, donc des verdicts différents. On écrit toujours le critère utilisé dans le rapport.

> **Piège n°2** : palper la référence à la hâte. L'axe B fixe le repère de toute la mesure ; une petite erreur d'angle sur B, prolongée jusqu'à l'élément contrôlé, devient un grand décalage (exercice 3). La référence se palpe avec autant de soin que l'élément contrôlé.

> **Piège n°3** : décider sans incertitude sur un écart de quelques micromètres. Avec 0,082 mm pour une zone de 0,08, la pièce n'est ni bonne ni mauvaise tant que $U$ vaut 3 µm. Les zones géométriques sont fines : la règle de décision n'est pas une option.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un rapport de contrôle

Un rapport de MMT affiche : « ⊥ │ 0,05 │ A ; résultat 0,041 mm ; incertitude 2 µm ». Quel est le verdict selon ISO 14253-1 ? Et si le résultat avait été 0,049 mm ?

**Solution**

Avec 0,041 mm, la conformité est prouvée : même majoré de son incertitude, le résultat reste dans la zone. Avec 0,049 mm, ni la conformité ni la non-conformité ne sont prouvées : zone d'incertitude.

::: demonstration

**Données.** Zone $t = 0{,}05$ mm ; $U = 0{,}002$ mm ; résultats 0,041 et 0,049 mm.

**Raisonnement.** Raisonnement par disjonction de cas : on applique la règle de décision à une seule limite haute.

Cas $x = 0{,}041$ mm : le résultat majoré reste sous la limite.

$$x + U = 0{,}041 + 0{,}002 = 0{,}043 \leq 0{,}05$$

Cas $x = 0{,}049$ mm : le résultat majoré dépasse la limite.

$$x + U = 0{,}049 + 0{,}002 = 0{,}051 > 0{,}05$$

Le résultat minoré, lui, reste sous la limite.

$$x - U = 0{,}049 - 0{,}002 = 0{,}047 \leq 0{,}05$$

**Conclusion.** 0,041 mm : conformité prouvée ; 0,049 mm : zone d'incertitude, rien n'est prouvé.

:::

```python run
t, U = 0.05, 0.002
for x in (0.041, 0.049):
    if x + U <= t:
        verdict = "conformité prouvée"
    elif x - U > t:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    print(f"{x:.3f} ± {U:.3f} : {verdict}")
```

![Exercice 1 : perpendicularité, zone 0,05 mm, incertitude 2 µm ; 0,041 ± 0,002 reste sous 0,05 : conformité prouvée ; 0,049 ± 0,002 déborde 0,05 : zone d'incertitude](img/cgm-graphe-ex1.svg)

**Sur le graphe.**

- **Barre verte.** 0,041 ± 0,002 est loin de la limite.
- **Barre orange.** 0,049 ± 0,002 la traverse.
- **Interprétation.** Plus le résultat est proche de la limite, plus l'incertitude décide du verdict.

## Exercice 2 — Le piège des lobes

Un alésage de rayon moyen 25 mm présente trois lobes de ± 5 µm. On le palpe avec 3 points à 120°, puis avec 12 points répartis. Que voit la machine selon l'angle de départ ?

**Solution**

Avec 3 points à 120°, la machine voit toujours un cercle parfait, et son diamètre peut être faux de 10 µm dans un sens ou dans l'autre : +10 µm en partant de 0°, −10 µm en partant de 60°, juste en partant de 30°.

Avec 12 points, le diamètre est juste et le défaut de forme apparaît : 10 µm en partant de 0°, ≈ 8,7 µm en partant de 10°.

Remède : plus de points, une répartition qui n'est pas un multiple du nombre de lobes, et des angles de départ décalés entre sections.

::: demonstration

**Données.** Rayon $r(\theta) = R + a\cos(3\theta)$ avec $R = 25$ mm et $a = 5$ µm ; 3 points aux angles $\theta_0$, $\theta_0 + 120°$, $\theta_0 + 240°$.

**Raisonnement.** Démonstration directe : on utilise la périodicité du cosinus.

En un point $\theta_0 + 120° \times k$, le triple de l'angle vaut :

$$3(\theta_0 + 120° \times k) = 3\theta_0 + 360° \times k$$

Le cosinus est périodique de période 360°, donc les trois points sont à la même hauteur de lobe :

$$r = R + a\cos(3\theta_0)$$

Les trois points sont à la même distance du centre : ils sont sur un cercle de ce rayon, et la machine voit un cercle parfait. L'erreur sur le diamètre vaut le double de l'écart de rayon :

$$\Delta D = 2a\cos(3\theta_0)$$

Pour $\theta_0 = 0°$, $\cos 0 = 1$ :

$$\Delta D = 2 \times 5 \times 1 = +10 \text{ µm}$$

Pour $\theta_0 = 60°$, $\cos 180° = -1$ :

$$\Delta D = 2 \times 5 \times (-1) = -10 \text{ µm}$$

**Conclusion.** Avec 3 points à 120° sur 3 lobes, la machine voit un cercle parfait dont le diamètre est faux de $2a\cos(3\theta_0)$, jusqu'à ± 10 µm.

:::

```python run
import math

R, a = 25000.0, 5.0            # rayon moyen et amplitude des lobes, en µm


def radius(theta):
    return R + a * math.cos(3 * theta)


def measure(n, start_deg):
    points = []
    for k in range(n):
        theta = math.radians(start_deg) + 2 * math.pi * k / n
        r = radius(theta)
        points.append((r * math.cos(theta), r * math.sin(theta)))
    cx = sum(p[0] for p in points) / n     # centre (exact ici, par symétrie)
    cy = sum(p[1] for p in points) / n
    distances = [math.hypot(x - cx, y - cy) for x, y in points]
    diameter_error = 2 * sum(distances) / n - 2 * R
    form_error = max(distances) - min(distances)
    return diameter_error, form_error


for n, start_deg in ((3, 0), (3, 60), (3, 30), (12, 0), (12, 10)):
    diameter_error, form_error = measure(n, start_deg)
    print(f"{n:2d} points, départ {start_deg:2d}° :"
          f" écart sur le Ø {diameter_error:+.1f} µm,"
          f" défaut de forme vu {form_error:.1f} µm")
```

![Exercice 2 : alésage à trois lobes de ± 5 µm, très exagérés ; 1. 3 points sur les bosses : cercle parfait, Ø trop grand de 10 µm ; 2. 3 points dans les creux : cercle parfait, Ø trop petit de 10 µm ; 3. 12 points répartis : Ø juste, défaut de forme de 10 µm visible ; cercle calculé en orange](img/cgm-graphe-ex2.svg)

**Sur le graphe.**

- **À gauche.** Les trois points rouges sont sur les bosses : le cercle orange passe par eux et sort de l'alésage.
- **Au milieu.** Ils sont dans les creux : le cercle est trop petit.
- **À droite.** Les douze points suivent les lobes, et le cercle orange passe entre eux.
- **Interprétation.** Le nombre de points doit « voir » le nombre de lobes, sinon le défaut se cache.

## Exercice 3 — Le programme du carter (exercice pivot : réception du carter)

Le programme de contrôle du carter palpe la face A en 16 points, l'alésage 1 (référence B, longueur 40 mm) en 3 sections de 8 points, et l'alésage 2, à 440 mm du milieu de l'alésage 1, en 5 sections. Les centres des sections extrêmes de l'alésage 1 sont connus à ± 1 µm.

1. Au pire, de combien l'axe B mesuré peut-il être décalé au niveau de l'alésage 2 ?
2. Le programme donne une perpendicularité de 0,031 mm pour l'alésage 1 (zone 0,05) et une coaxialité de 0,082 mm pour l'alésage 2 (zone 0,08), avec $U = 3$ µm. Quels verdicts ?
3. Comment réduire l'effet du premier point ?

![Exercice 3 : programme de contrôle du carter ; face A palpée en 16 points ; alésage 1 (référence B) palpé en 3 sections de 8 points sur ses 40 mm ; alésage 2 palpé en 5 sections de 8 points ; les deux alésages sont distants de 440 mm](img/cgm-programme.svg)

**Solution**

1. Au pire, l'axe B se décale de 22 µm au niveau de l'alésage 2 : plus de la moitié du rayon de la zone de coaxialité, 40 µm. Une erreur de 1 µm sur chaque centre de la référence pèse 22 µm sur le verdict.
2. La perpendicularité est prouvée conforme. La coaxialité est dans la zone d'incertitude, comme dans l'exemple : on mesure plusieurs fois avant de trancher.
3. On répartit les sections de l'alésage 1 sur toute sa longueur et l'on palpe plus de points par section, ce qui resserre les centres. Mieux encore, le bureau d'études peut prendre pour référence l'axe commun des deux alésages (noté A-B sur le plan) : l'arbre s'appuie sur les deux, et l'effet de levier disparaît.

::: demonstration

**Données.** Centres extrêmes de l'alésage 1 distants de 40 mm, connus à ± 1 µm ; alésage 2 à 440 mm du milieu de l'alésage 1 ; résultats 0,031 mm (zone 0,05) et 0,082 mm (zone 0,08), $U = 0{,}003$ mm.

**Raisonnement.** Démonstration directe : un agrandissement de Thalès pour l'effet de levier, puis la règle de décision.

On note $\delta = 1$ µm l'erreur sur un centre, $\ell = 40$ mm l'écart entre les deux centres et $L = 440$ mm la distance du milieu de l'alésage 1 à l'alésage 2.

Au pire, un centre est trop haut de $\delta$ et l'autre trop bas de $\delta$. Sur la longueur $\ell$, l'axe B penche de :

$$\delta + \delta = 2\delta = 2 \text{ µm sur } 40 \text{ mm}$$

Par [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md), les décalages sont proportionnels aux distances au milieu de l'alésage 1, où l'axe mesuré croise l'axe vrai :

$$\frac{d}{L} = \frac{2\delta}{\ell}$$

On isole $d$ en multipliant les deux membres par $L$ :

$$d = \frac{2\delta L}{\ell} = \frac{2 \times 1 \times 440}{40} = 22 \text{ µm}$$

Pour la perpendicularité ($x = 0{,}031$ mm, $t = 0{,}05$ mm), le résultat majoré reste sous la limite :

$$x + U = 0{,}031 + 0{,}003 = 0{,}034 \leq 0{,}05$$

Pour la coaxialité ($x = 0{,}082$ mm, $t = 0{,}08$ mm), le résultat minoré est sous la limite, le résultat majoré au-dessus :

$$x - U = 0{,}079 \leq t = 0{,}08 < 0{,}085 = x + U$$

**Conclusion.** L'axe B peut se décaler de 22 µm au niveau de l'alésage 2 ; la perpendicularité est prouvée conforme, la coaxialité est dans la zone d'incertitude.

:::

```python run
delta = 1                            # erreur sur un centre, en µm
ell = 40                             # écart entre les deux centres, en mm
L = 440                              # du milieu de l'alésage 1, en mm
tilt = 2 * delta / ell               # pente de l'axe B, en µm par mm
offset = tilt * L
print(f"décalage de l'axe B à 440 mm : {offset:.0f} µm")
U = 0.003
features = (("perpendicularité", 0.031, 0.05), ("coaxialité", 0.082, 0.08))
for name, x, t in features:
    if x + U <= t:
        verdict = "conformité prouvée"
    elif x - U > t:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    print(f"{name} : {x:.3f} ± {U} pour {t} -> {verdict}")
```

![Exercice 3 : effet de levier, écarts très agrandis ; les centres des sections extrêmes de l'alésage 1, distantes de 40 mm, sont connus à ± 1 µm ; au pire, l'axe B penche de 2 µm sur 40 mm ; prolongé à 440 mm, il se décale de 22 µm, plus de la moitié du rayon de zone 40 µm](img/cgm-graphe-ex3.svg)

**Sur le graphe.**

- **Points violets.** Les deux centres de l'alésage 1, décalés de ± 1 µm.
- **Axe violet.** L'axe B mesuré, qui passe par eux.
- **Segment rouge.** Prolongé sur 440 mm, l'axe mesuré s'écarte de 22 µm de l'axe vrai.
- **Interprétation.** Une petite erreur près de la référence devient grande loin d'elle : c'est l'effet de levier.

# Ce qu'il faut retenir

- Un contrôle géométrique sur MMT se fait en quatre actes : références, élément contrôlé, écart à la zone, décision avec $U$.
- Les éléments parfaits sont ajustés sur les points palpés par moindres carrés ; on note le critère dans le rapport.
- La coaxialité se lit comme un diamètre : on la compare directement au diamètre de la zone.
  - $\boldsymbol{2 \, e_{\max} \leq t}$
- Une tolérance géométrique n'a qu'une limite haute ; la conformité est prouvée si le résultat majoré de son incertitude y reste.
  - $\boldsymbol{x + U \leq t}$
- La référence se palpe avec soin : une erreur d'angle sur elle est multipliée par la distance à l'élément contrôlé.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Programmer un contrôle | références, élément, écart, décision | Ce que la notion représente |
| Ajuster un élément | cercle et droite des moindres carrés | Les formules |
| Évaluer une coaxialité | $2 e_{\max} \leq t$ | Les formules |
| Décider | $x + U \leq t$ ; $x - U > t$ | Exercice 1 |
| Éviter les lobes invisibles | plus de points, angles décalés | Exercice 2 |
| Mesurer l'effet d'une référence | décalage = distance × pente | Exercice 3 |

# Ressources et liens

- [Vidéos : contrôle de coaxialité sur machine à mesurer tridimensionnelle (YouTube)](https://www.youtube.com/results?search_query=contr%C3%B4le+coaxialit%C3%A9+MMT+machine+%C3%A0+mesurer+tridimensionnelle)
- [Vidéos : cotation ISO GPS et contrôle tridimensionnel (YouTube)](https://www.youtube.com/results?search_query=cotation+ISO+GPS+contr%C3%B4le+tridimensionnel)
- [ISO 1101, spécification géométrique des produits, tolérancement géométrique](https://www.iso.org/fr/standard/66777.html)
- [Wikipédia, machine à mesurer tridimensionnelle](https://fr.wikipedia.org/wiki/Machine_%C3%A0_mesurer_tridimensionnelle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
