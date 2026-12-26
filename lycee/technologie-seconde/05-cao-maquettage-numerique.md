---
id: Timmy-TEC-2DE-CMAQ-001
titre: CAO et maquettage numérique
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, CAO, maquettage numérique, esquisse, extrusion, STL, slicer, impression 3D, G-code]
ordre: 5
resume: La CAO (conception assistée par ordinateur) part d'une esquisse 2D contrainte, extrude en volumique, assemble les pièces et édite la mise en plan. Le maquettage numérique exporte en STL (50 o par triangle en binaire), découpe en couches (slicer) et pilote l'impression 3D (G-code). On calcule des volumes, des masses, des nombres de couches, des temps d'impression et des tailles de fichiers (o, ko, Mo, Go).
---

> **Fil rouge 2 (grandeurs & mesures SI) et 3 (géométrie & formes)** · **Vient de** : [le projet technique et le maquettage en 3e](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md) · [la représentation fonctionnelle en 3e](../../college/technologie-3eme/04-representation-fonctionnelle.md) · [objet, innovation, écoconception](01-objet-technique-innovation-ecoconception.md) · **Sert à** : [procédés de fabrication](06-procedes-fabrication-usinage-fdm-assemblage.md) · [gestion de projet industriel](09-gestion-projet-industriel.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · compétences de calcul : volume, masse volumique et conversions d'unités

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». L'arrondi supérieur $\lceil x \rceil$ est le plus petit entier supérieur ou égal à $x$.

**À la fin de ce cours, vous saurez :**

- citer les étapes de l'esquisse à la pièce imprimée ;
- calculer un volume et une masse (exercices 1, 2 et 6) ;
- compter les couches d'une impression (exercice 3) ;
- estimer la taille d'un fichier et un temps de dépose (exercices 4 et 5) ;
- chiffrer une pièce complète (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## De l'esquisse à la pièce imprimée

La **CAO** (conception assistée par ordinateur) enchaîne : **esquisse 2D** cotée et contrainte géométriquement, **extrusion** en volume, **assemblage** des pièces (avec leurs liaisons), **mise en plan** (vues, cotes, tolérances). Pour fabriquer, on exporte au format **STL** (la surface découpée en triangles), le **slicer** le découpe en **couches** d'épaisseur $e$ et produit le **G-code** que l'imprimante 3D exécute.

::: facile
On esquisse en 2D avec des cotes.
On extrude pour obtenir le volume.
On assemble les pièces entre elles.
Le slicer découpe le fichier STL (STereoLithography, format d'impression 3D) en couches.
L'imprimante dépose le filament couche par couche.
:::

## Le maquettage numérique remplace la maquette en carton

En 3e, la maquette était en carton à l'échelle. En 2de, la **maquette numérique** est le fichier 3D lui-même : il sert à valider les encombrements, à imprimer un prototype (fabrication additive), et à transmettre au fabricant (fichier STL + plan).

![Six étapes dessinées : esquisse carrée de 50 mm, volume de 20 mm de haut, assemblage avec le capteur, plan coté, surface en triangles, puis 100 couches de 0,2 mm](img/05-pipeline-cao.svg)

::: facile
La maquette numérique est un fichier.
On y vérifie que les pièces tiennent ensemble.
On peut l'imprimer pour l'avoir en main.
On l'envoie aussi au fabricant, avec un plan.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Volume d'un prisme | $V$ | $V = L \times l \times h$ | m³ (SI) ; mm³, cm³ usuels |
| Masse | $m$ | $m = \rho \times V$ | kg |
| Nombre de couches | $n$ | $n = \left\lceil \dfrac{H}{e} \right\rceil$ | sans unité (arrondi **supérieur**) |
| Longueur de filament | $L_{fil}$ | $L_{fil} = \dfrac{V_{imprimé}}{S_{fil}}$ | mm |
| Temps d'impression | $t$ | $t = \dfrac{L_{fil}}{v} = \dfrac{V_{imprimé}}{S_{fil} \, v}$ | s |
| Taille d'un STL binaire | $T$ | $T = 84 + 50 \times n_{tri}$ | o |

## Le regard du Système international

- Conversions usuelles en CAO, à faire **avant** le calcul : $1\,\text{m} = 1000\,\text{mm}$, donc $1\,\text{m}^3 = 10^9\,\text{mm}^3$ et $1\,\text{m}^3 = 10^6\,\text{cm}^3$ ; $1\,\text{cm}^3 = 10^{-6}\,\text{m}^3$ ; masse volumique : $1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$ (l'aluminium 6060 : $\rho = 2700\,\text{kg/m}^3 = 2{,}70\,\text{g/cm}^3$). Fichiers : $1\,\text{ko} = 10^3\,\text{o}$, $1\,\text{Mo} = 10^6\,\text{o}$, $1\,\text{Go} = 10^9\,\text{o}$ (décimal ; la CEI réserve les Gio binaires à $2^{30}$).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $V = L l h$ | m × m × m | m³ ✓ |
| $m = \rho V$ | (kg/m³) × m³ | kg ✓ |
| $L_{fil} = V/S$ | mm³ / mm² | mm ✓ |
| $t = L_{fil}/v$ | mm / (mm/s) | s ✓ |
| $T = 84 + 50 n_{tri}$ | o + o | o ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : projet, CdCF,<br/>maquette échelle (ch. 10)"] --> B["2de : CAO volumique,<br/>STL, slicer, impression 3D"]
    B --> C["Procédés (ch. 6) :<br/>usinage, assemblage"]
    B --> D["Gestion de projet (ch. 9) :<br/>coût matière des prototypes"]
```

Le carter du convoyeur de la cellule est modélisé en CAO (aluminium 6060, $32{,}4\,\text{kg}$). Le support de capteur est imprimé en 3D (PLA, $12{,}4\,\text{g}$) : deux matériaux et deux procédés, avec le même logiciel de CAO au départ.

# Exemple travaillé

**Quel maquettage numérique pour le support de capteur de la cellule ?** Pièce de $50 \times 50 \times 20\,\text{mm}$, imprimée en PLA ($\rho = 1{,}24\,\text{g/cm}^3$) avec un remplissage de 20 %, en couches de $e = 0{,}2\,\text{mm}$. Le filament a un diamètre de $1{,}75\,\text{mm}$ et entre dans la buse à $v = 1{,}5\,\text{mm/s}$.

On néglige les parois pleines, que le slicer ajoute toujours. Calculer le volume imprimé, le nombre de couches, la longueur de filament, le temps d'impression et la masse de la pièce.

**Étape 1, le volume imprimé.** Volume plein : $V = 50 \times 50 \times 20 = 50\,000\,\text{mm}^3 = 50\,\text{cm}^3$. À 20 % de remplissage : $V_{imp} = 0{,}20 \times 50\,000 = 10\,000\,\text{mm}^3 = 10\,\text{cm}^3$.

**Étape 2, le nombre de couches.** $n = \lceil H/e \rceil = \lceil 20/0{,}2 \rceil = 100$ couches (arrondi supérieur obligatoire).

**Étape 3, la longueur de filament.** Section du filament : $S_{fil} = \pi d^2/4 = \pi \times 1{,}75^2/4 = 2{,}4053\,\text{mm}^2$. Longueur : $L_{fil} = V_{imp}/S_{fil} = 10\,000/2{,}4053 = 4157{,}5\,\text{mm} \approx 4{,}16\,\text{m}$.

**Étape 4, le temps d'impression.** $t = L_{fil}/v = 4157{,}5/1{,}5 = 2771{,}7\,\text{s} \approx 46{,}2\,\text{min}$. Contrôle par l'autre chemin : $t = V_{imp}/(S_{fil} \, v) = 10\,000/(2{,}4053 \times 1{,}5) = 2771{,}7\,\text{s}$ ✓. Attention : c'est la vitesse du filament. La buse, elle, se déplace à environ $45\,\text{mm/s}$, car le cordon déposé est bien plus fin que le filament.

**Étape 5, la masse.** $m = \rho \, V_{imp} = 1{,}24 \times 10 = 12{,}4\,\text{g}$. Contrôle en SI : $m = 1240\,\text{kg/m}^3 \times 10^{-5}\,\text{m}^3 = 0{,}0124\,\text{kg} = 12{,}4\,\text{g}$ ✓.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
a, b, H, taux, e = 50, 50, 20, 0.20, 0.2
V = a * b * H
V_imp = V * taux
n = math.ceil(H / e)
S = math.pi / 4 * 1.75 ** 2
L_fil = V_imp / S
t = L_fil / 1.5
m = 1.24 * V_imp / 1000
print("V =", fr(V, 0), "mm3 ; V imprime =", fr(V_imp / 1000, 1),
      "cm3 ; n couches =", n)
print("S filament =", fr(S, 4), "mm2 ; L =", fr(L_fil, 1), "mm ; t = L/1,5 =",
      fr(t, 1), "s (", fr(t / 60, 1), "min)")
print("controle t = V/(S x v) =", fr(V_imp / (S * 1.5), 1), "s ; masse =",
      fr(m, 1), "g")
```

![Deux droites donnent le nombre de couches selon la hauteur ; avec des couches de 0,2 mm, 20 mm demandent 100 couches](img/05-graphe-couches.svg)

**Sur le graphe.**

- **Droite.** $n = H/e = 5H$ : proportionnelle à la hauteur, de pente $1/e = 5$ couches/mm.
- **Lecture.** Pour $H = 20\,\text{mm}$, on lit $n = 100$ couches.
- **Interprétation.** Avec une couche plus épaisse (0,3 mm), on dépose 67 couches au lieu de 100. L'impression est plus rapide, mais les marches se voient davantage.

# Pièges classiques

> **Piège classique** : mm et m dans les volumes. $V$ en mm³ ne se mélange pas avec $\rho$ en kg/m³ : $1\,\text{mm}^3 = 10^{-9}\,\text{m}^3$. Ici $50\,000\,\text{mm}^3 = 5 \times 10^{-5}\,\text{m}^3$. Le nombre sans son unité ne veut rien dire : on convertit d'abord. **Détection** : écrire l'unité à chaque ligne.

> **Piège n°2** : arrondir le nombre de couches à l'entier le plus proche. $H/e = 34/0{,}3 = 113{,}33$ : il faut $\lceil 113{,}33 \rceil = 114$ couches. Avec 113 couches, il manquerait 0,1 mm de hauteur. **Détection** : `ceil`, pas `round`.

> **Piège n°3** : oublier les 84 o d'en-tête du STL binaire. $T = 84 + 50 \times n_{tri}$ : avec $n_{tri} = 50\,000$, $T = 2\,500\,084\,\text{o}$ et non $2\,500\,000$. **Détection** : la formule complète.

> **Piège n°4** : g/cm³ contre kg/m³. $1{,}24\,\text{g/cm}^3 = 1240\,\text{kg/m}^3$ (× 1000). Mélanger les deux fausse la masse d'un facteur 1000. **Détection** : convertir la masse volumique dans l'unité du volume choisi.

> **Piège n°5** : oublier les déplacements à vide. Le temps calculé $t = L_{fil}/v$ ne compte que la dépose de filament ; les déplacements à vide, les parois et la chauffe s'y ajoutent. **Détection** : le slicer affiche le temps total, supérieur à $t$.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Volume d'un prisme

**Difficulté : 1/5**

Un bloc de $200 \times 100 \times 30\,\text{mm}$. Calculer son volume en mm³, cm³ et m³.

**Solution.** $V = 200 \times 100 \times 30 = 600\,000\,\text{mm}^3 = 600\,\text{cm}^3 = 6 \times 10^{-4}\,\text{m}^3$ (car $1\,\text{mm}^3 = 10^{-9}\,\text{m}^3$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
V = 200 * 100 * 30
print("V =", fr(V, 0), "mm3 =", fr(V / 1000, 0), "cm3 = 6e-4 m3 (6 x 10^-4)")
```

::: demonstration
**Données.** $L$, $l$, $h$ en mm.

**On cherche.** $V$ en mm³, cm³, m³.

**Raisonnement.** Démonstration directe : $V = L l h$ ; conversions $1\,\text{cm}^3 = 10^3\,\text{mm}^3$ et $1\,\text{m}^3 = 10^9\,\text{mm}^3$.

**Conclusion.** $V = L l h$ (mm³) $= L l h / 10^3$ (cm³) $= L l h / 10^9$ (m³). Analyse d'unités : mm³ ✓, cm³ ✓, m³ ✓.
:::

## Exercice 2 — Masse d'un bloc d'acier

**Difficulté : 2/5**

Le bloc de l'exercice 1 est en acier ($\rho = 7850\,\text{kg/m}^3$). Calculer sa masse en kg.

**Solution.** $m = \rho V = 7850 \times 6 \times 10^{-4} = 4{,}71\,\text{kg}$. Contrôle : $7{,}85\,\text{g/cm}^3 \times 600\,\text{cm}^3 = 4710\,\text{g} = 4{,}71\,\text{kg}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = 7850 * 600000 * 1e-9
print("acier : m = 7850 kg/m3 x 6e-4 m3 =", fr(m, 2), "kg")
```

::: demonstration
**Données.** $\rho$ en kg/m³, $V$ en m³.

**On cherche.** $m$.

**Raisonnement.** Démonstration directe : $m = \rho V$.

**Conclusion.** $m = \rho V$ (kg). Analyse d'unités : (kg/m³) × m³ = kg ✓.
:::

## Exercice 3 — Nombre de couches avec arrondi supérieur

**Difficulté : 3/5**

Une pièce de $H = 34\,\text{mm}$ est imprimée en couches de $e = 0{,}3\,\text{mm}$. Calculer $H/e$, puis le nombre de couches (arrondi supérieur).

**Solution.** $H/e = 34/0{,}3 = 113{,}33$ ; il faut $n = \lceil 113{,}33 \rceil = 114$ couches. (Avec 113 couches, la pièce serait trop courte de 0,1 mm.)

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = math.ceil(34 / 0.3)
print("H = 34 mm, e = 0,3 mm : H/e =", fr(34 / 0.3, 2), "→ n = ceil =", n,
      "couches (pas d'arrondi bas)")
```

::: demonstration
**Données.** $H$, $e$.

**On cherche.** $n$.

**Raisonnement.** Démonstration directe : $n = \lceil H/e \rceil$ : le plus petit entier $\geq H/e$.

**Conclusion.** $n = \lceil H/e \rceil$. Analyse d'unités : mm/mm = sans unité ✓.
:::

## Exercice 4 — Export STL

**Difficulté : 4/5**

Un maillage de $n_{tri} = 50\,000$ triangles est exporté en STL binaire. Calculer la taille en o, ko, Mo et Go.

**Solution.** $T = 84 + 50 \times 50\,000 = 2\,500\,084\,\text{o} = 2\,500{,}084\,\text{ko} = 2{,}500084\,\text{Mo} \approx 2{,}50\,\text{Mo} = 0{,}0025\,\text{Go}$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 84 + 50 * 50000
print("STL : 84 + 50 x 50000 =", fr(t, 0), "o =", fr(t / 1e3, 3), "ko =",
      fr(t / 1e6, 6), "Mo = 0,0025 Go")
```

::: demonstration
**Données.** $n_{tri}$.

**On cherche.** $T$ en o, ko, Mo, Go.

**Raisonnement.** Démonstration directe : STL binaire : 84 o d'en-tête + 50 o par triangle ; $1\,\text{ko} = 10^3\,\text{o}$, $1\,\text{Mo} = 10^6\,\text{o}$, $1\,\text{Go} = 10^9\,\text{o}$.

**Conclusion.** $T = 84 + 50\,n_{tri}$ (o). Analyse d'unités : o ✓.
:::

## Exercice 5 — Temps de dépose d'un filament

**Difficulté : 2/5**

Une pièce demande $L_{fil} = 2{,}5\,\text{m} = 2500\,\text{mm}$ de filament. Il entre dans la buse à $v = 2\,\text{mm/s}$. Calculer le temps en secondes, puis en minutes.

**Solution.** $t = L_{fil}/v = 2500/2 = 1250\,\text{s} \approx 20{,}8\,\text{min}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = 2500 / 2
print("L = 2,5 m à 2 mm/s : t =", fr(t, 0), "s =", fr(t / 60, 1), "min")
```

::: demonstration
**Données.** $L_{fil}$ (mm), $v$ (mm/s).

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : $t = L_{fil}/v$.

**Conclusion.** $t = L_{fil}/v$ (s). Analyse d'unités : mm / (mm/s) = s ✓.
:::

## Exercice 6 — Masse d'une petite pièce

**Difficulté : 4/5**

Une pièce imprimée de volume $V = 25\,\text{cm}^3$ en PLA ($1{,}24\,\text{g/cm}^3$). Calculer sa masse en g puis en kg, avec un contrôle en unités SI.

**Solution.** $m = 1{,}24 \times 25 = 31\,\text{g} = 0{,}031\,\text{kg}$. Contrôle SI : $1240\,\text{kg/m}^3 \times 25 \times 10^{-6}\,\text{m}^3 = 0{,}031\,\text{kg}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = 1.24 * 25
print("PLA : m = 1,24 g/cm3 x 25 cm3 =", fr(m, 1), "g =", fr(m / 1000, 3),
      "kg ; controle SI : 1240 kg/m3 x 25e-6 m3 =", fr(1240 * 25e-6 * 1000, 1),
      "g")
```

::: demonstration
**Données.** $\rho$ en g/cm³ (et kg/m³), $V$ en cm³ (et m³).

**On cherche.** $m$ en g et kg.

**Raisonnement.** Démonstration directe : $m = \rho V$ ; $1\,\text{g/cm}^3 = 10^{-3}\,\text{kg} / 10^{-6}\,\text{m}^3 = 1000\,\text{kg/m}^3$.

**Conclusion.** $m = \rho V$ (g) $= \rho_{SI} V_{SI}$ (kg). Analyse d'unités : (g/cm³)×cm³ = g ✓ ; (kg/m³)×m³ = kg ✓.
:::

## Exercice 7 — La pièce imprimée quelconque

**Difficulté : 5/5**

Généraliser : pièce $L \times l \times H$, taux de remplissage $r$, couche $e$, filament de diamètre $d$ à la vitesse $v$, masse volumique $\rho$, maillage de $n_{tri}$ triangles. Donner $V$, $n$, $L_{fil}$, $t_{imp}$, $m$ et la taille du STL. Application : l'exemple travaillé + carter ($n_{tri} = 120\,000$).

**Solution.** $V = L l H$ ; $n = \lceil H/e \rceil$ ; $S_{fil} = \pi d^2/4$ ; $L_{fil} = r V / S_{fil}$ ; $t_{imp} = L_{fil}/v$ ; $m = \rho \, r V$ ; $T_{STL} = 84 + 50 n_{tri}$. Application : $V = 50\,000\,\text{mm}^3$, $n = 100$, $L_{fil} = 4157{,}5\,\text{mm}$, $t_{imp} = 2771{,}7\,\text{s}$, $m = 12{,}4\,\text{g}$ ; carter : $T_{STL} = 6\,000\,084\,\text{o}$. **Ouverture** : la même maquette numérique sert à fraiser (chapitre 6) ou à imprimer. Seul le fichier exporté change.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
L, l, h, rho, e, S, v, n_tri = 50, 50, 20, 1.24, 0.2, math.pi / 4 * 1.75 ** 2, 1.5, 120000
V = L * l * h
n = math.ceil(h / e)
L_fil = V * 0.20 / S
t = L_fil / v
m = rho * V * 0.20 / 1000
stl = 84 + 50 * n_tri
print("V =", fr(V, 0), "mm3 ; n =", n, "; L fil =", fr(L_fil, 1), "mm ; t =",
      fr(t, 1), "s ; m =", fr(m, 1), "g ; STL =", fr(stl, 0), "o")
```

::: demonstration
**Données.** $L$, $l$, $H$, $r$, $e$, $d$, $v$, $\rho$, $n_{tri}$.

**On cherche.** $V$, $n$, $L_{fil}$, $t_{imp}$, $m$, $T$.

**Raisonnement.** Démonstration directe : géométrie du prisme ; slicing par couches ; volume de filament = section × longueur ; masse = masse volumique × volume ; STL binaire = 84 + 50 o/triangle.

**Conclusion.** $V = L l H$ ; $n = \lceil H/e \rceil$ ; $L_{fil} = rV/(\pi d^2/4)$ ; $t_{imp} = L_{fil}/v$ ; $m = \rho r V$ ; $T = 84 + 50 n_{tri}$. Analyse d'unités : m³ ✓, sans unité ✓, mm ✓, s ✓, kg ✓, o ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que contient un fichier STL ?
2. Combien de couches faut-il pour 34 mm de haut en 0,3 mm ?
3. Combien vaut 1 g/cm³ en kg/m³ ?
4. Le temps calculé avec la longueur de filament est-il complet ?
5. Quelle est la masse de 10 cm³ de PLA ?

**Solution**

1. La surface de la pièce, découpée en triangles. À revoir : [De l'esquisse à la pièce imprimée](#de-l-esquisse-a-la-piece-imprimee).
2. $34/0{,}3 = 113{,}3$, donc 114 couches. À revoir : [Exercice 3 — Nombre de couches avec arrondi supérieur](#exercice-3-nombre-de-couches-avec-arrondi-superieur).
3. $1\,000\,\text{kg/m}^3$. À revoir : [Le regard du Système international](#le-regard-du-systeme-international).
4. Non : il manque les déplacements à vide et la chauffe. À revoir : [Pièges classiques](#pieges-classiques).
5. $1{,}24 \times 10 = 12{,}4\,\text{g}$. À revoir : [Exemple travaillé](#exemple-travaille).

## L'essentiel

- CAO : esquisse 2D contrainte → volumique → assemblage → mise en plan → STL → slicer (couches) → G-code → impression.
- $V = L l h$ (convertir : $1\,\text{m}^3 = 10^9\,\text{mm}^3$) ; $m = \rho V$ ($1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$) ; $n = \lceil H/e \rceil$ (arrondi supérieur).
- $L_{fil} = V_{imp}/S_{fil}$ ; $t = L_{fil}/v = V_{imp}/(S_{fil} v)$ (deux chemins) ; STL binaire : $T = 84 + 50 n_{tri}$ o.
- Fil rouge : support PLA $50 \times 50 \times 20\,\text{mm}$ → $n = 100$ couches, $t \approx 46\,\text{min}$, $m = 12{,}4\,\text{g}$ ; carter alu → $32{,}4\,\text{kg}$, STL $6\,000\,084\,\text{o}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Volume d'un prisme | $V = L l h$ | m³, mm³, cm³ | Ex. 1 |
| Masse | $m = \rho V$ | kg, g | Ex. 2, 6 |
| Nombre de couches | $n = \lceil H/e \rceil$ | sans unité | Ex. 3, piège 2 |
| Longueur de filament | $L_{fil} = V_{imp}/S_{fil}$ | mm | Exemple, étape 3 |
| Temps d'impression | $t = L_{fil}/v$ | s | Ex. 5, étape 4 |
| Taille STL binaire | $T = 84 + 50 n_{tri}$ | o, ko, Mo, Go | Ex. 4 |

# Ressources et liens

## Sources du cours

- [Archives nationales du Royaume-Uni, registre PRONOM, format STL binaire (en anglais)](https://www.nationalarchives.gov.uk/pronom/fmt/865) : structure du format STL binaire.
- [Ministère de l'Éducation nationale, *Programme de création et innovation technologiques et de sciences de l'ingénieur de seconde*, annexe, 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901570A.htm) : maquette, prototype et prototypage rapide.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : mètre, kilogramme et seconde.

## Vidéos et liens

- [Le projet technique et le maquettage en 3e](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md)
- [Cours — CAO, STL, slicer, impression 3D (recherche YouTube)](https://www.youtube.com/results?search_query=CAO+STL+slicer+impression+3D+cours+technologie)
