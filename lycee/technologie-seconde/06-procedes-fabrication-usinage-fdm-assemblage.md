---
id: Timmy-TEC-2DE-PFAB-001
titre: Procédés de fabrication — usinage, impression 3D, assemblage
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, procédés, usinage, fraisage, Vc, N, Vf, puissance de coupe, impression 3D, assemblage, couple de serrage]
ordre: 6
resume: Trois procédés pour fabriquer la cellule : le fraisage (on règle N = 1000 Vc/(πD), l'avance Vf = fz z N, le temps t = L/Vf, la puissance P = Fc Vc en m/s), l'impression 3D (vu au chapitre 5) et l'assemblage par vissage (couple C = K F d). Unités : m/min, tr/min, mm/min, mm/dent, W, N·m.
---

> **Fil rouge 1 (linéarité & proportionnalité) et 2 (grandeurs SI)** · **Vient de** : [remonter une formule : Vc = πDN/1000 (maths 3e)](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) · [matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md) · [chaîne d'énergie](02-chaine-energie-preactionneurs-actionneurs.md) · [CAO et maquettage numérique](05-cao-maquettage-numerique.md) · **Sert à** : [matériaux avancés](08-materiaux-avances-choix-multicritere.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · compétences de calcul : utiliser une relation entre grandeurs, convertir des unités

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». Le réglage d'une fraiseuse et le couple de serrage sont étudiés en STI2D et en BUT.

**À la fin de ce cours, vous saurez :**

- choisir entre enlever, ajouter et assembler de la matière ;
- régler une fraiseuse (exercices 1 et 2) ;
- calculer un temps d'usinage (exercice 3) ;
- calculer une puissance et un débit de copeaux (exercices 4 et 6) ;
- calculer un couple de serrage (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois familles de procédés

Pour fabriquer les pièces de la cellule, on choisit un **procédé** : **enlèvement de matière** (usinage : fraisage, tournage), **ajout de matière** (impression 3D, chapitre 5), **assemblage** (vissage, soudage, collage). Le choix dépend du matériau, de la précision et du coût.

::: facile
Usinage : on enlève de la matière (copeaux).
Impression 3D : on ajoute de la matière couche par couche.
Assemblage : on réunit des pièces (vis, soudure, colle).
Chaque procédé a ses grandeurs de réglage.
:::

## Le fraisage : régler la broche et l'avance

En **fraisage**, une fraise de diamètre $D$ tourne à $N$ tours par minute (tr/min). La **vitesse de coupe** à la périphérie vaut $V_c = \dfrac{\pi D N}{1000}$ (m/min, $D$ en mm — la formule qu'on sait inverser depuis la 3e).

L'**avance** de la table vaut $V_f = f_z \times z \times N$ où $f_z$ est l'avance par dent (mm/dent) et $z$ le nombre de dents. La broche développe la **puissance de coupe** $P = F_c \times V_c$ ($V_c$ en **m/s**).

![Une fraise verticale tourne et creuse une rainure de 2 mm de profondeur dans une pièce en aluminium ; elle avance de 1 592 mm/min, soit 200 mm en 7,54 s](img/06-fraisage-rainure.svg)

::: facile
La fraise tourne et la pièce avance.
On choisit la vitesse du bord de la dent.
Elle dépend du matériau et de l'outil.
Puis on règle l'avance de la table.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Fréquence de broche | $N$ | $N = \dfrac{1000 \, V_c}{\pi D}$ ($D$ en mm) | tr/min |
| Avance de la table | $V_f$ | $V_f = f_z \times z \times N$ | mm/min |
| Temps d'usinage | $t$ | $t = \dfrac{L}{V_f}$ | min (× 60 → s) |
| Puissance de coupe | $P$ | $P = F_c \times V_c$ avec $V_c$ en m/s | W |
| Section enlevée | $A$ | $A = a_p \times a_e$ (profondeur × largeur) | mm² |
| Débit de copeaux | $Q$ | $Q = A \times V_f$ | mm³/min |
| Couple de serrage | $C$ | $C = K \times F \times d$ ($d$ en m) | N·m |

## Le regard du Système international

- Le **tr/min** n'est pas SI : $1\,\text{tr/min} = \dfrac{2\pi}{60}\,\text{rad/s}$. La formule $N = 1000 V_c/(\pi D)$ mélange m/min et mm : le facteur 1000 fait le pont (m = 1000 mm), c'est pourquoi $D$ s'y exprime en mm.
- Dans $P = F_c V_c$, $V_c$ doit être en **m/s** : $250\,\text{m/min} = 250/60 = 4{,}1667\,\text{m/s}$. Le **N·m** est l'unité du couple (et du joule) : dans $C = K F d$, $d$ en mètres.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $N = 1000 V_c/(\pi D)$ | (m/min) × 1000 / mm | tr/min ✓ |
| $V_f = f_z z N$ | (mm/dent) × dent × (tr/min) | mm/min ✓ |
| $t = L/V_f$ | mm / (mm/min) | min ✓ |
| $P = F_c V_c$ | N × m/s | W ✓ |
| $C = K F d$ | sans unité × N × m | N·m ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["CAO (ch. 5) :<br/>pièce modélisée, STL"] --> B["Procédés (ch. 6) :<br/>fraisage, impression 3D, vissage"]
    B --> C["Matériaux (ch. 8) :<br/>le procédé dépend du matériau"]
```

Le carter du convoyeur (chapitre 5) est usiné dans un bloc d'aluminium. On règle la fraiseuse (N, Vf), on calcule le temps et la puissance, puis on assemble le carter au châssis par des vis M8.

# Exemple travaillé

**Quel réglage pour fraiser une rainure de 200 mm dans le carter en aluminium ?** Fraise de $D = 12\,\text{mm}$ à $z = 3$ dents, $f_z = 0{,}08\,\text{mm/dent}$, $V_c = 250\,\text{m/min}$ imposée par le fabricant. La rainure a une profondeur $a_p = 2\,\text{mm}$. On prend une force de coupe moyenne $F_c = 150\,\text{N}$, valeur d'exemple. Calculer $N$, $V_f$, le temps d'usinage de la rainure, et la puissance de coupe.

**Étape 1, la fréquence de broche.** On inverse la formule de la vitesse de coupe (vue en maths 3e) :

$$N = \frac{1000 \times V_c}{\pi D} = \frac{1000 \times 250}{\pi \times 12} = \frac{250\,000}{37{,}699} = 6631{,}5\,\text{tr/min} \approx 6631\,\text{tr/min}$$

**Étape 2, l'avance.** $V_f = f_z \times z \times N = 0{,}08 \times 3 \times 6631{,}5 = 1591{,}55\,\text{mm/min} = 1{,}5915\,\text{m/min}$.

**Étape 3, le temps d'usinage.** $t = L/V_f = 200/1591{,}55 = 0{,}12566\,\text{min} = 7{,}54\,\text{s}$.

**Étape 4, la puissance de coupe.** Conversion d'abord : $V_c = 250/60 = 4{,}1667\,\text{m/s}$. Donc :

$$P = F_c \times V_c = 150 \times 4{,}1667 = 625{,}0\,\text{W} = 0{,}625\,\text{kW}$$

Contrôle par l'autre chemin : $P = F_c \times \pi D_{m} N/60 = 150 \times \pi \times 0{,}012 \times 6631{,}5/60 = 625{,}0\,\text{W}$ ✓, avec $D_m$ le diamètre en mètres.

**Étape 5, interpréter.** La coupe demande $625\,\text{W}$. Si la machine a un rendement de 0,7, son moteur absorbe $625/0{,}7 \approx 893\,\text{W}$ : une fraiseuse de 1,5 kW suffit. La rainure de 200 mm prend 7,54 s à cette avance.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Vc, D, z, fz = 250, 12, 3, 0.08
N = 1000 * Vc / (math.pi * D)
Vf = fz * z * N
t = 200 / Vf * 60
P = 150 * (Vc / 60)
print("N =", fr(N, 1), "tr/min ; Vf =", fr(Vf, 2), "mm/min =",
      fr(Vf / 1000, 4), "m/min")
print("t rainure 200 mm =", fr(t, 2), "s ; P coupe = Fc x Vc/60 =", fr(P, 1),
      "W = ", fr(P / 1000, 2), "kW)")
```

![Une droite donne le temps selon la longueur : 7,54 s pour 200 mm ; une droite pointillée, deux fois moins raide, correspond à une avance doublée](img/06-graphe-temps.svg)

**Sur le graphe.**

- **Droite.** $t = L/V_f$ : proportionnelle à la longueur, de pente $1/V_f$ (avec $V_f = 1591{,}55\,\text{mm/min}$).
- **Lecture.** Pour $L = 200\,\text{mm}$, on lit $t = 7{,}54\,\text{s}$.
- **Interprétation.** Avancer deux fois plus vite (Vf doublée) diviserait le temps par deux. Mais chaque dent couperait un copeau deux fois plus épais, et la fraise pourrait casser.

# Pièges classiques

> **Piège classique** : vc en m/min dans P = Fc Vc. Il faut des m/s : $250\,\text{m/min} = 4{,}1667\,\text{m/s}$. Sans la conversion, on trouve $P = 150 \times 250 = 37\,500\,\text{W}$, soit 60 fois trop. **Détection** : W = N × m/s.

> **Piège n°2** : fz contre f. $f_z$ est l'avance **par dent** (mm/dent) ; $V_f = f_z \, z \, N$. Avec $f_z = 0{,}08$, $z = 3$, $N = 6631$, oublier $z$ donne $V_f = 530\,\text{mm/min}$ au lieu de $1591{,}55$. **Détection** : compter les dents.

> **Piège n°3** : D en m dans N = 1000 Vc/(πD). La formule d'atelier prend $D$ en **mm** (le 1000 fait le pont m↔mm). Avec $D = 0{,}012$, on trouve environ $6\,630\,000$ tr/min, faux d'un facteur 1000. **Détection** : l'unité de la formule.

> **Piège n°4** : t en min pris pour des secondes. $t = L/V_f$ avec $V_f$ en mm/min donne des **minutes** : $0{,}12566\,\text{min} = 7{,}54\,\text{s}$. **Détection** : min × 60 = s.

> **Piège n°5** : d en mm dans C = K F d. Le couple est en N·m : $d$ en mètres. M10 ($d = 10\,\text{mm}$) avec $F = 8000\,\text{N}$, $K = 0{,}2$ : $C = 0{,}2 \times 8000 \times 0{,}010 = 16\,\text{N·m}$, pas 16 000. **Détection** : N·mm ÷ 1000 = N·m.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Fréquence de broche pour l'acier

**Difficulté : 1/5**

On fraise de l'acier à $V_c = 180\,\text{m/min}$ avec une fraise de $D = 20\,\text{mm}$. Calculer $N$.

**Solution.** $N = 1000 \times 180/(\pi \times 20) = 180\,000/62{,}832 = 2864{,}8\,\text{tr/min} \approx 2865\,\text{tr/min}$ (la même formule est retournée en maths 3e).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
N = 1000 * 180 / (math.pi * 20)
print("Vc = 180 m/min, D = 20 mm : N =", fr(N, 1), "tr/min (approche",
      fr(N, 0), ")")
```

::: demonstration
**Données.** $V_c$ (m/min), $D$ (mm).

**On cherche.** $N$.

**Raisonnement.** Démonstration directe : $V_c = \pi D N/1000$ (D en mm) donc $N = 1000 V_c/(\pi D)$.

**Conclusion.** $N = 1000 V_c/(\pi D)$ (tr/min). Analyse d'unités : (m/min)×1000/mm = 1/min = tr/min ✓.
:::

## Exercice 2 — Avance d'une fraise 4 dents

**Difficulté : 2/5**

Une fraise à $z = 4$ dents tourne à $N = 1500\,\text{tr/min}$ avec $f_z = 0{,}10\,\text{mm/dent}$. Calculer $V_f$.

**Solution.** $V_f = 0{,}10 \times 4 \times 1500 = 600\,\text{mm/min} = 0{,}6\,\text{m/min}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("fz = 0,1 mm/dent, z = 4, N = 1500 tr/min : Vf =", fr(0.1 * 4 * 1500, 1),
      "mm/min")
```

::: demonstration
**Données.** $f_z$ (mm/dent), $z$, $N$ (tr/min).

**On cherche.** $V_f$.

**Raisonnement.** Démonstration directe : chaque tour fait avancer la table de $f_z \times z$ mm ; $V_f = f_z z N$.

**Conclusion.** $V_f = f_z z N$ (mm/min). Analyse d'unités : (mm/dent) × dent × (tr/min) = mm/min ✓.
:::

## Exercice 3 — Temps d'usinage

**Difficulté : 3/5**

Avec $V_f = 600\,\text{mm/min}$, usiner une longueur $L = 350\,\text{mm}$. Calculer $t$ en minutes puis en secondes.

**Solution.** $t = 350/600 = 0{,}5833\,\text{min} = 35\,\text{s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("L = 350 mm a Vf = 600 mm/min : t =", fr(350 / 600 * 60, 1), "s")
```

::: demonstration
**Données.** $L$ (mm), $V_f$ (mm/min).

**On cherche.** $t$ en min et s.

**Raisonnement.** Démonstration directe : $t = L/V_f$ (min) ; $t_s = 60 L/V_f$.

**Conclusion.** $t = L/V_f$ (min). Analyse d'unités : mm/(mm/min) = min ✓ ; min × 60 = s ✓.
:::

## Exercice 4 — Puissance de coupe

**Difficulté : 4/5**

Une fraise travaille sous $F_c = 500\,\text{N}$ à $V_c = 120\,\text{m/min}$. Calculer la puissance en W (attention à l'unité de $V_c$). Que donne le calcul sans conversion ?

**Solution.** $V_c = 120/60 = 2\,\text{m/s}$ ; $P = 500 \times 2 = 1000\,\text{W} = 1\,\text{kW}$. Sans conversion : $500 \times 120 = 60\,000$ « W », faux d'un facteur 60.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Vc = 120  # m/min
P = 500 * (Vc / 60)
print("Fc = 500 N, Vc = 120 m/min =", fr(Vc / 60, 1), "m/s : P =", fr(P, 1),
      "W ; si on oublie /60 :", fr(500 * Vc, 0), "(faux, facteur 60)")
```

::: demonstration
**Données.** $F_c$ (N), $V_c$ (m/min).

**On cherche.** $P$ en W.

**Raisonnement.** Démonstration directe : $P = F_c V_c$ avec $V_c$ en m/s ; $1\,\text{m/min} = 1/60\,\text{m/s}$.

**Conclusion.** $P = F_c \, V_c/60$ (W). Analyse d'unités : N × m/s = W ✓.
:::

## Exercice 5 — Couple de serrage d'une vis M10

**Difficulté : 3/5**

On serre une vis M10 ($d = 10\,\text{mm}$) avec une précontrainte $F = 8000\,\text{N}$ et un coefficient de serrage $K = 0{,}20$. Ce coefficient tient compte des frottements du filet et de la tête. Calculer le couple de serrage en N·m, puis en N·mm.

**Solution.** $C = K F d = 0{,}20 \times 8000 \times 0{,}010 = 16\,\text{N·m} = 16\,000\,\text{N·mm}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C = 0.20 * 8000 * 10 / 1000
print("M10 (d = 10 mm), F = 8000 N, K = 0,20 : C =", fr(C, 1),
      "N.m ; en N.mm :", fr(C * 1000, 0))
```

::: demonstration
**Données.** $K$ (sans unité), $F$ (N), $d$ (m).

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $C = K F d$ est une formule d'atelier, réglée sur des essais. Le couple est proportionnel à la tension $F$ et au diamètre $d$.

**Conclusion.** $C = K F d$ (N·m) $= 1000 K F d$ (N·mm, $d$ en mm). Analyse d'unités : N × m = N·m ✓.
:::

## Exercice 6 — Débit de copeaux

**Difficulté : 4/5**

Dans l'exemple, la rainure a la largeur de la fraise ($a_e = 12\,\text{mm}$) et une profondeur $a_p = 2\,\text{mm}$. La fraise avance à $V_f = 1591{,}55\,\text{mm/min}$. Calculer le débit de copeaux en cm³/min, puis en cm³/s.

**Solution.** $A = a_p \times a_e = 2 \times 12 = 24\,\text{mm}^2$. Puis $Q = A V_f = 24 \times 1591{,}55 = 38\,197\,\text{mm}^3\text{/min}$, soit $38{,}20\,\text{cm}^3\text{/min}$ ou $0{,}64\,\text{cm}^3\text{/s}$. Contrôle : la rainure a un volume de $24 \times 200 = 4800\,\text{mm}^3$, enlevé en $4800/38\,197 = 0{,}1257\,\text{min}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Q = 2 * 12 * 1591.5494 / 1000
print("Q =", fr(Q, 2), "cm3/min =", fr(Q / 60, 2), "cm3/s")
print("temps de la rainure :", fr(24 * 200 / 1000 / Q * 60, 2), "s")
```

::: demonstration
**Données.** $a_p$ et $a_e$ (mm), $V_f$ (mm/min).

**On cherche.** $Q$ en mm³/min.

**Raisonnement.** Démonstration directe : en 1 minute, la fraise avance de $V_f$ millimètres. Elle enlève un pavé de section $a_p \times a_e$ et de longueur $V_f$.

**Conclusion.** $Q = a_p \, a_e \, V_f$ (mm³/min). Analyse d'unités : mm² × mm/min = mm³/min ✓.
:::

## Exercice 7 — Le réglage complet d'une fraiseuse

**Difficulté : 5/5**

Généraliser : fraise $D$ (mm), $z$ dents, $f_z$ (mm/dent), matériau imposant $V_c$ (m/min), longueur $L$ (mm), force de coupe $F_c$ (N). La vis, de diamètre $d_v$, est serrée à $F$ (N) avec le coefficient $K$. Donner $N$, $V_f$, $t$, $P$, $C$. Application : l'exemple travaillé + vis M8 ($K = 0{,}20$, $F = 5000\,\text{N}$).

**Solution.** $N = 1000 V_c/(\pi D)$ ; $V_f = f_z z N$ ; $t = 60 L/V_f$ (s) ; $P = F_c V_c/60$ (W) ; $C = K F d_v/1000$ (N·m). Application : $N \approx 6631\,\text{tr/min}$, $V_f = 1591{,}55\,\text{mm/min}$, $t = 7{,}54\,\text{s}$, $P = 625{,}0\,\text{W}$, $C = 0{,}2 \times 5000 \times 8/1000 = 8\,\text{N·m}$. **Ouverture** : le choix de l'aluminium plutôt que l'acier vient du chapitre 8 (matériaux).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Vc, D, z, fz, L, Fc, K, F, d = 250, 12, 3, 0.08, 200, 150, 0.20, 5000, 8
N = 1000 * Vc / (math.pi * D)
Vf = fz * z * N
t = L / Vf * 60
P = Fc * Vc / 60
C = K * F * d / 1000
print("N =", fr(N, 0), "tr/min ; Vf =", fr(Vf, 2), "mm/min ; t =", fr(t, 2),
      "s ; P =", fr(P, 1), "W ; C =", fr(C, 1), "N.m")
```

::: demonstration
**Données.** $D$, $z$, $f_z$, $V_c$, $L$, $F_c$, $K$, $F$, $d_v$.

**On cherche.** $N$, $V_f$, $t$, $P$, $C$.

**Raisonnement.** Démonstration directe : $V_c = \pi D N/1000$ ; $V_f = f_z z N$ ; $t = L/V_f$ ; $P = F_c V_c$ (SI) ; $C = K F d$.

**Conclusion.** $N = 1000V_c/(\pi D)$ ; $V_f = f_z z N$ ; $t = 60L/V_f$ ; $P = F_c V_c/60$ ; $C = K F d_v/1000$. Analyse d'unités : tr/min ✓, mm/min ✓, s ✓, W ✓, N·m ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans quelle unité met-on la vitesse de coupe pour calculer une puissance ?
2. À quelle vitesse avance une fraise de 4 dents à 1 500 tr/min et 0,10 mm par dent ?
3. Combien de temps faut-il pour usiner 350 mm à 600 mm/min ?
4. Quel couple faut-il pour une vis M10 serrée à 8 000 N avec K = 0,20 ?
5. Quelle différence entre usinage et impression 3D ?

**Solution**

1. En mètres par seconde. À revoir : [Pièges classiques](#pieges-classiques).
2. $0{,}10 \times 4 \times 1\,500 = 600\,\text{mm/min}$. À revoir : [Exercice 2 — Avance d'une fraise 4 dents](#exercice-2-avance-d-une-fraise-4-dents).
3. $350/600 \approx 0{,}583\,\text{min}$, soit 35 s. À revoir : [Exercice 3 — Temps d'usinage](#exercice-3-temps-d-usinage).
4. $0{,}20 \times 8\,000 \times 0{,}010 = 16\,\text{N·m}$. À revoir : [Exercice 5 — Couple de serrage d'une vis M10](#exercice-5-couple-de-serrage-d-une-vis-m10).
5. L'usinage enlève de la matière, l'impression en ajoute. À revoir : [Trois familles de procédés](#trois-familles-de-procedes).

## L'essentiel

- Fraisage : $N = 1000 V_c/(\pi D)$ ($D$ en mm) ; $V_f = f_z z N$ ; $t = L/V_f$ (min) ; $P = F_c V_c$ avec $V_c$ en **m/s** ; $Q = A V_f$.
- Assemblage : $C = K F d$ avec $d$ en m → N·m.
- Impression 3D : voir chapitre 5 ($n = \lceil H/e \rceil$, $t = L_{fil}/v$).
- Fil rouge : rainure 200 mm en alu, fraise 12 mm/3 dents → $N \approx 6631\,\text{tr/min}$, $V_f = 1591{,}55\,\text{mm/min}$, $t = 7{,}54\,\text{s}$, $P = 625\,\text{W}$ ; vis M8 à 5000 N → $C = 8\,\text{N·m}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Régler la broche | $N = 1000 V_c/(\pi D)$ | tr/min | Ex. 1, exemple |
| Régler l'avance | $V_f = f_z z N$ | mm/min | Ex. 2 |
| Temps d'usinage | $t = L/V_f$ × 60 | s | Ex. 3, exemple |
| Puissance de coupe | $P = F_c \times V_c/60$ | W | Ex. 4, piège 1 |
| Couple de serrage | $C = K F d$ (d en m) | N·m | Ex. 5, piège 5 |
| Débit de copeaux | $Q = A V_f$ | mm³/min | Ex. 6 |

# Ressources et liens

## Sources du cours

- [*Les paramètres de coupe*, cours d'analyse de fabrication, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F6_Les_param_coupe.pdf) : vitesse de coupe, avance par dent, profondeur de passe.
- [*Fasteners*, cours d'optomécanique, université de l'Arizona (en anglais)](https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/08/20-Fasteners.pdf) : couple de serrage, formule T = K D P.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : mètre, seconde, newton et watt.

## Vidéos et liens

- [Vitesse de coupe : formule et inversion (maths 3e)](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)
- [Matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md)
- [Cours — fraisage, Vc, Vf, puissance de coupe (recherche YouTube)](https://www.youtube.com/results?search_query=fraisage+vitesse+de+coupe+avance+puissance+cours)
