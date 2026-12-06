---
titre: Contrôler une tolérance géométrique sur MMT : références, zone et verdict
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, MMT, contrôle géométrique, coaxialité, références, moindres carrés, ISO 14253-1]
ordre: 8
resume: Sur la machine à mesurer, un cadre ISO 1101 devient un programme en quatre actes. On palpe les références et l'on construit leurs axes et plans parfaits, on ajuste l'élément contrôlé par moindres carrés, on mesure son écart à la zone, puis on décide en tenant compte de l'incertitude.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [incertitude sur MMT](mmt-incertitude-mesure.md) · [décision de conformité](decision-conformite-capabilite-mesure.md) · [état de surface](etat-surface-rugosite.md) (BUT) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · **Sert à** : la réception complète d'une pièce ; ce cours ferme le fil 7

# Ce que la notion représente

## Un cadre devient un programme

Sur le plan, ◎ │ Ø 0,08 │ B est une phrase : « l'axe de l'alésage 2 reste dans un cylindre de diamètre 0,08 mm autour de l'axe B ». Sur la [MMT](mmt-incertitude-mesure.md), cette phrase devient un programme en quatre actes :

1. palper la référence et construire son élément parfait, ici l'axe B ;
2. palper l'élément contrôlé et ajuster sa forme parfaite, ici un cylindre, par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) ;
3. calculer l'écart de cet élément à la zone de tolérance ;
4. décider, avec la [règle de décision](decision-conformite-capabilite-mesure.md) et l'incertitude $U$.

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

Le programme pose la pièce comme dans son montage réel : les références du plan deviennent les appuis du contrôle. Une référence mal palpée fausse tout ce qui en dépend, car c'est elle qui fixe le repère de la mesure.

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

**Ce que cela représente.** Le nombre et la place des points décident de ce que la machine voit. On palpe plusieurs sections, réparties sur toute la longueur, et l'on décale l'angle de départ d'une section à l'autre : ainsi, une forme à lobes ne tombe pas toujours sous les mêmes points.

![Stratégie de palpage : 1. trois sections le long de l'alésage, 8 points chacune ; 2. vues de bout superposées : l'angle de départ tourne de 15° d'une section à l'autre, pour ne pas toucher toujours les mêmes lobes](img/cgm-sections.svg)

## La valeur de coaxialité

Dans chaque section $k$ de l'élément contrôlé, on calcule la distance $e_k$ de son centre $(x_k \,; y_k)$ au point de l'axe B dans le même plan, $(x_{B,k} \,; y_{B,k})$, par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) :

$$e_k = \sqrt{(x_k - x_{B,k})^2 + (y_k - y_{B,k})^2}$$

La zone est un cylindre de diamètre $t$ centré sur B. L'axe est dedans si son point le plus éloigné l'est, donc :

$$2 \, e_{\max} \leq t$$

**Ce que cela représente.** L'axe B, ajusté sur l'alésage 1, est prolongé jusqu'à l'alésage 2. Les centres rouges des 5 sections de l'alésage 2 s'en écartent un peu. La zone verte a pour demi-hauteur $t/2$ ; le centre le plus éloigné décide. La machine affiche $2 e_{\max}$, pour comparer directement au diamètre de la zone.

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

$$2 e_{\max} = 2 \times 0{,}041 = 0{,}082 \text{ mm}$$

**Étape 4, la décision.** Sans incertitude, $0{,}082 > 0{,}08$ ferait rebuter le carter. Avec $U = 0{,}003$ mm :

$$x - U = 0{,}082 - 0{,}003 = 0{,}079 \leq 0{,}08$$

La non-conformité n'est pas prouvée.

$$x + U = 0{,}082 + 0{,}003 = 0{,}085 > 0{,}08$$

La conformité ne l'est pas non plus : le résultat est dans la zone d'incertitude.

**Étape 5, mesurer mieux.** On répète le programme 4 fois et l'on garde la moyenne : 0,077 mm. La répétabilité est divisée par 2 et le budget donne $U = 2$ µm :

$$x + U = 0{,}077 + 0{,}002 = 0{,}079 \leq 0{,}08$$

La conformité est prouvée, de justesse. Près d'une limite, le verdict se joue sur la stratégie de mesure : c'est pour cela que l'on construit le budget d'incertitude avant le contrôle.

![Exemple : coaxialité de l'alésage 2 ; 1. écarts e des 5 sections à l'axe B : 0,021 ; 0,034 ; 0,041 ; 0,037 ; 0,029 mm ; e max = 0,041 ; 2. valeur 2e = 0,082 mm ± 0,003 : à cheval sur la limite 0,08, zone d'incertitude ; moyenne de 4 mesures : 0,077 ± 0,002, conformité prouvée](img/cgm-graphe-ex.svg)

**Sur le graphe.** À gauche, seule la section 3 dépasse la ligne $t/2 = 0{,}04$. À droite, la barre orange de la première mesure chevauche la limite 0,080 ; la barre verte de la moyenne de 4 mesures reste tout entière à gauche de la limite.

# Pièges classiques

> **Piège classique** : ignorer le critère d'association. Le logiciel peut ajuster les formes par moindres carrés ou par zone minimale (la zone la plus serrée possible). Sur une forme imparfaite, les deux critères donnent des axes un peu différents, donc des verdicts différents. On écrit toujours le critère utilisé dans le rapport.

> **Piège n°2** : palper la référence à la hâte. L'axe B fixe le repère de toute la mesure ; une petite erreur d'angle sur B, prolongée jusqu'à l'élément contrôlé, devient un grand décalage (exercice 3). La référence se palpe avec autant de soin que l'élément contrôlé.

> **Piège n°3** : décider sans incertitude sur un écart de quelques micromètres. Avec 0,082 mm pour une zone de 0,08, la pièce n'est ni bonne ni mauvaise tant que $U$ vaut 3 µm. Les zones géométriques sont fines : la règle de décision n'est pas une option.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un rapport de contrôle

Un rapport de MMT affiche : « ⊥ │ 0,05 │ A ; résultat 0,041 mm ; incertitude 2 µm ». Quel est le verdict selon ISO 14253-1 ? Et si le résultat avait été 0,049 mm ?

**Solution**

$$0{,}041 + 0{,}002 = 0{,}043 \leq 0{,}05$$

Même majoré de son incertitude, le résultat reste dans la zone : la conformité est prouvée.

$$0{,}049 + 0{,}002 = 0{,}051 > 0{,}05$$

$$0{,}049 - 0{,}002 = 0{,}047 \leq 0{,}05$$

Avec 0,049 mm, ni la conformité ni la non-conformité ne sont prouvées : zone d'incertitude.

![Exercice 1 : perpendicularité, zone 0,05 mm, incertitude 2 µm ; 0,041 ± 0,002 reste sous 0,05 : conformité prouvée ; 0,049 ± 0,002 déborde 0,05 : zone d'incertitude](img/cgm-graphe-ex1.svg)

**Sur le graphe.** La barre verte de 0,041 ± 0,002 est loin de la limite. La barre orange de 0,049 ± 0,002 la traverse.

## Exercice 2 — Le piège des lobes

Un alésage de rayon moyen 25 mm présente trois lobes de ± 5 µm. On le palpe avec 3 points à 120°, puis avec 12 points répartis. Que voit la machine selon l'angle de départ ?

```python run
import math

R, a = 25000.0, 5.0            # rayon moyen et amplitude des lobes, en µm

def rayon(t):
    return R + a * math.cos(3 * t)

def mesure(n, depart):
    pts = []
    for k in range(n):
        t = math.radians(depart) + 2 * math.pi * k / n
        r = rayon(t)
        pts.append((r * math.cos(t), r * math.sin(t)))
    cx = sum(p[0] for p in pts) / n     # centre (exact ici, par symétrie)
    cy = sum(p[1] for p in pts) / n
    d = [math.hypot(x - cx, y - cy) for x, y in pts]
    return 2 * sum(d) / n - 2 * R, max(d) - min(d)

for n, depart in ((3, 0), (3, 60), (3, 30), (12, 0), (12, 10)):
    ecart, forme = mesure(n, depart)
    print(f"{n:2d} points, départ {depart:2d}° : écart sur le Ø {ecart:+.1f} µm, défaut de forme vu {forme:.1f} µm")
```

**Solution**

Le programme affiche :

- 3 points, départ 0° : écart sur le Ø de +10 µm, défaut de forme vu 0 ;
- 3 points, départ 60° : −10 µm, forme 0 ;
- 3 points, départ 30° : 0, forme 0 ;
- 12 points, départ 0° : 0, forme 10 µm ;
- 12 points, départ 10° : 0, forme 8,7 µm.

Le rayon $R + a\cos(3t)$ se répète tous les 120°. Trois points à 120° tombent donc toujours à la même hauteur des lobes : la machine voit un cercle parfait, et son diamètre peut être faux de 10 µm dans un sens ou dans l'autre. Avec 12 points, le diamètre est juste et le défaut de forme apparaît ; il est un peu sous-estimé si les points ne tombent pas exactement sur les sommets. Remède : plus de points, une répartition qui n'est pas un multiple du nombre de lobes, et des angles de départ décalés entre sections.

![Exercice 2 : alésage à trois lobes de ± 5 µm, très exagérés ; 1. 3 points sur les bosses : cercle parfait, Ø trop grand de 10 µm ; 2. 3 points dans les creux : cercle parfait, Ø trop petit de 10 µm ; 3. 12 points répartis : Ø juste, défaut de forme de 10 µm visible ; cercle calculé en orange](img/cgm-graphe-ex2.svg)

**Sur le graphe.** À gauche, les trois points rouges sont sur les bosses : le cercle orange passe par eux et sort de l'alésage. Au milieu, ils sont dans les creux : le cercle est trop petit. À droite, les douze points suivent les lobes, et le cercle orange passe entre eux.

## Exercice 3 — Le programme du carter (exercice pivot : réception du carter)

Le programme de contrôle du carter palpe la face A en 16 points, l'alésage 1 (référence B, longueur 40 mm) en 3 sections de 8 points, et l'alésage 2, à 440 mm du milieu de l'alésage 1, en 5 sections. Les centres des sections extrêmes de l'alésage 1 sont connus à ± 1 µm.

1. Au pire, de combien l'axe B mesuré peut-il être décalé au niveau de l'alésage 2 ?
2. Le programme donne une perpendicularité de 0,031 mm pour l'alésage 1 (zone 0,05) et une coaxialité de 0,082 mm pour l'alésage 2 (zone 0,08), avec $U = 3$ µm. Quels verdicts ?
3. Comment réduire l'effet du premier point ?

![Exercice 3 : programme de contrôle du carter ; face A palpée en 16 points ; alésage 1 (référence B) palpé en 3 sections de 8 points sur ses 40 mm ; alésage 2 palpé en 5 sections de 8 points ; les deux alésages sont distants de 440 mm](img/cgm-programme.svg)

**Solution**

1. Au pire, un centre extrême est trop haut de 1 µm et l'autre trop bas de 1 µm. L'axe B penche alors de 2 µm sur 40 mm. Par [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md), à 440 mm du milieu de l'alésage 1, le décalage vaut :

$$440 \times \frac{2}{40} = 22 \text{ µm}$$

C'est plus de la moitié du rayon de la zone de coaxialité, 40 µm : une erreur de 1 µm sur la référence pèse 22 µm sur le verdict.

2. Perpendicularité :

$$0{,}031 + 0{,}003 = 0{,}034 \leq 0{,}05$$

Conformité prouvée. Coaxialité : $0{,}082 - 0{,}003 = 0{,}079 \leq 0{,}08$ et $0{,}082 + 0{,}003 = 0{,}085 > 0{,}08$ : zone d'incertitude, comme dans l'exemple. On mesure plusieurs fois avant de trancher.

3. On répartit les sections de l'alésage 1 sur toute sa longueur et l'on palpe plus de points par section, ce qui resserre les centres. Mieux encore, le bureau d'études peut prendre pour référence l'axe commun des deux alésages (noté A-B sur le plan) : l'arbre s'appuie sur les deux, et l'effet de levier disparaît.

![Exercice 3 : effet de levier, écarts très agrandis ; les centres des sections extrêmes de l'alésage 1, distantes de 40 mm, sont connus à ± 1 µm ; au pire, l'axe B penche de 2 µm sur 40 mm ; prolongé à 440 mm, il se décale de 22 µm, plus de la moitié du rayon de zone 40 µm](img/cgm-graphe-ex3.svg)

**Sur le graphe.** Les deux points violets de l'alésage 1, décalés de ± 1 µm, donnent l'axe B mesuré, en violet. Prolongé sur 440 mm, il s'écarte de 22 µm de l'axe vrai : c'est le segment rouge.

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
