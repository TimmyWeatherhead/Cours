---
id: Timmy-PHY-2DE-MREF-001
titre: Mouvement et référentiels : vecteur vitesse, accélération
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, mouvement, référentiel, trajectoire, vitesse, m/s, km/h, accélération, chute libre, MRU]
ordre: 7
resume: Décrire un mouvement exige un référentiel (le labo, la Terre…). La vitesse v = d/Δt (en m/s ; 1 m/s = 3,6 km/h) décrit un déplacement ; l'accélération a = Δv/Δt (en m/s²) décrit son changement. En chute libre, a = g = 9,81 m/s² : v = g·t et h = ½g·t².
---

> **Fil rouge 2 (grandeurs & mesures SI) et 1 (proportionnalité)** · **Vient de** : [proportionnalité — vitesse m/s ↔ km/h](../../college/mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md) (3e maths) · [chaîne d'énergie : le tapis du convoyeur](../../college/technologie-3eme/02-chaine-energie.md) (3e technologie) · **Sert à** : [forces et principe d'inertie](08-forces-inertie-gravitation.md) · [énergie cinétique](09-energie-travail-puissance.md) · [ondes et signaux](10-ondes-signaux-lumiere.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Mouvement et interactions » : référentiel, relativité du mouvement, trajectoire, vitesse moyenne, mouvement rectiligne uniforme ou non uniforme, cas de la chute libre à une dimension

> **Au-delà du programme** · l'accélération et les formules $h = \frac{1}{2} g t^2$ et $v^2 = 2gh$ sont au programme de terminale. En seconde, on décrit la chute libre par la variation du vecteur vitesse.

**À la fin de ce cours, vous saurez :**

- convertir une vitesse et calculer une vitesse moyenne (exercice 1) ;
- calculer une durée de parcours (exercice 2) ;
- lire un graphique distance selon temps (exercice 3) ;
- trouver une distance de freinage de deux façons (exercice 4) ;
- décrire une chute libre (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un référentiel, une trajectoire

« Le carton avance » — par rapport à quoi ? Toujours préciser le **référentiel** : le sol du laboratoire (référentiel terrestre), la cabine d'ascenseur, le Soleil… Dans le référentiel du labo, le carton du convoyeur a une **trajectoire rectiligne**. Dans un référentiel lié au carton, il est immobile.

::: facile
Toujours dire par rapport à quoi on observe.
Le référentiel du labo = le sol (référentiel terrestre).
La trajectoire est la courbe décrite par le point.
La vitesse dit combien de mètres par seconde.
:::

## Vitesse et accélération

La **vitesse** $v$ (en m/s) mesure le déplacement par unité de temps : $v = \dfrac{d}{\Delta t}$ (vitesse moyenne). Si elle est constante, le mouvement est **rectiligne uniforme** (MRU) et $d = v \times t$. L'**accélération** $a$ (en m/s²) mesure le changement de vitesse : $a = \dfrac{\Delta v}{\Delta t}$. En **chute libre** (seul le poids agit), $a = g = 9{,}81\,m/s^2$ : la vitesse augmente de 9,81 m/s chaque seconde.

::: facile
La vitesse est la distance divisée par la durée.
Elle se mesure en m/s.
L'accélération dit comment la vitesse change.
En freinage, l'accélération est négative.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Vitesse moyenne | $v$ | $v = \dfrac{d}{\Delta t}$ | m/s |
| MRU | $d$ | $d = v \times t$ | m |
| Accélération | $a$ | $a = \dfrac{\Delta v}{\Delta t}$ | m/s² |
| Chute libre | $v$, $h$ | $v = g\,t$ ; $h = \dfrac{1}{2} g\, t^2$ ; $v^2 = 2\,g\,h$ | m/s, m |

**Conversion indispensable.** $1\,km/h = \dfrac{1000\,m}{3600\,s} = \dfrac{1}{3{,}6}\,m/s$ : pour passer de km/h à m/s, on **divise par 3,6** ; de m/s à km/h, on **multiplie par 3,6**. À faire avant le calcul.

## Le regard du Système international

Unités de base mobilisées ici : le **mètre (m)** et la **seconde (s)** (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units). Unités dérivées : m/s (vitesse), m/s² (accélération).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $v = d/\Delta t$ | m / s | m/s ✓ |
| $d = v \, t$ | (m/s) × s | m ✓ |
| $a = \Delta v/\Delta t$ | (m/s) / s | m/s² ✓ |
| $h = \frac{1}{2} g\, t^2$ | (m/s²) × s² | m ✓ |
| $v^2 = 2 g h$ | (m/s²) × m | (m/s)² ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Proportionnalité 3e maths<br/>vitesse km/h <-> m/s"] --> B["7 · Mouvement :<br/>v = d/dt, a = dv/dt"]
    T["Tapis du convoyeur<br/>(3e techno, ch. 2)"] --> B
    B --> C["8 · Forces, inertie"]
    B --> D["9 · Ec = 1/2 m v^2"]
    B --> E["10 · f = 1/T, lambda = c/f"]
```

En 3e, la proportionnalité donnait distance = vitesse × temps (fil 1) et la conversion km/h ↔ m/s. Ce chapitre formalise : $v = d/\Delta t$ définit la vitesse, $a = \Delta v/\Delta t$ l'accélération, et la chute libre en est l'exemple clé (g = 9,81 m/s²). Le chapitre 9 traduira la vitesse en énergie cinétique.

# Exemple travaillé

**Le carton du convoyeur, puis une goutte d'eau en chute libre.** Le convoyeur de l'atelier déplace un carton de $d = 3{,}0\,m$ en $\Delta t = 2{,}5\,s$ à vitesse constante. Une goutte tombe de $h = 2{,}0\,m$.

**Étape 1, vitesse du carton.** $v = d/\Delta t = 3{,}0/2{,}5 = 1{,}20\,m/s = 1{,}20 \times 3{,}6 = 4{,}32\,km/h$.

**Étape 2, chute libre : durée et vitesse finales.** Deux chemins : $h = \frac{1}{2} g t^2$ donne $t = \sqrt{2h/g} = \sqrt{4{,}0/9{,}81} = 0{,}6386\,s$ ; et $v^2 = 2gh$ donne $v = \sqrt{2 \times 9{,}81 \times 2{,}0} = 6{,}2642\,m/s$ (identique à $v = g\,t = 9{,}81 \times 0{,}6386$ ✓). Soit $6{,}2642 \times 3{,}6 = 22{,}55\,km/h$.

**Étape 3, vérification.** $h = \frac{1}{2} \times 9{,}81 \times 0{,}6386^2 = 2{,}0\,m$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
d, dt = 3.0, 2.5
v = d / dt
print("v = d/dt =", fr(d, 1), "/", fr(dt, 1), "=", fr(v, 2), "m/s =",
      fr(v * 3.6, 2), "km/h")
g = 9.81
h = 2.0
t = (2 * h / g) ** 0.5
vch = g * t
print("chute h = 2,0 m : t = (2h/g)^0,5 =", fr(t, 4), "s ; v = g.t =",
      fr(vch, 4), "m/s =", fr(vch * 3.6, 2), "km/h")
print("chemin 2 : v = (2gh)^0,5 =", fr((2 * g * h) ** 0.5, 4), "m/s")
```

![Graphe d(t) du convoyeur : droite de pente v = 1,20 m/s ; points 2,5 s → 3,0 m et 10 s → 12,0 m](img/07-mru-d-t.svg)

![Graphe v(t) de la chute libre : droite v = g·t de pente 9,81 m/s² ; à t = 0,6386 s, v = 6,2642 m/s ; aire du triangle = 2,0 m = h](img/07-chute-v-t.svg)

**Sur le graphe.**

- **Graphe d(t).** Pente de la droite $= v = 1{,}20\,m/s$ : à $t = 10\,s$, on lit $d = 12{,}0\,m$ ; pour $d = 9\,m$, on lit $t = 7{,}50\,s$.
- **Graphe v(t).** Pente $= g = 9{,}81\,m/s^2$ ; l'**aire du triangle** sous la droite vaut la distance : $\frac{1}{2} \times 0{,}6386 \times 6{,}2642 = 2{,}0\,m = h$ ✓.
- **Interprétation.** Vitesse constante → droite en d(t) ; accélération constante → droite en v(t), et la distance est l'aire sous v(t).

**Étape 4, freinage.** Le même carton, lancé à $v_0 = 1{,}20\,m/s$, s'arrête en $\Delta t = 0{,}80\,s$ : $a = (0 - 1{,}20)/0{,}80 = -1{,}50\,m/s^2$ (négatif : la vitesse diminue).

**Étape 5, interpréter.** Toute la cinématique de l'atelier (tapis, vérins, chutes) se ramène à ces trois formules : $d = v\,t$, $v = g\,t$, $h = \frac{1}{2} g t^2$.

# Pièges classiques

> **Piège classique** : km/h et m/s mélangés. 90 km/h = 25,0 m/s (diviser par 3,6), pas 90 m/s. **Détection** : convertir avant le calcul ; $1\,km/h = 1/3{,}6\,m/s$.

> **Piège n°2** : d = v×t avec une vitesse qui change. En freinage ou en chute libre, $v$ varie : $d = v\,t$ n'est valable qu'en MRU (v constante). Sinon, passer par l'aire sous v(t) ou $h = \frac{1}{2} g t^2$. **Détection** : le mouvement est-il uniforme ?

> **Piège n°3** : oublier que Δt = t₂ − t₁. Si le départ est à $t_1 = 2\,s$, alors $\Delta t = t_2 - 2$. **Détection** : écrire les deux instants.

> **Piège n°4** : confondre vitesse et accélération. v en m/s (le déplacement), a en m/s² (le changement de vitesse). En chute libre, v augmente de 9,81 m/s **par seconde**. **Détection** : l'unité.

> **Piège n°5** : signe de l'accélération en freinage. a = −1,50 m/s² (négatif) : la vitesse diminue. Une accélération négative ne veut pas dire « reculer ». **Détection** : a a le signe de Δv.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Conversions et vitesse moyenne

**Difficulté : 1/5**

1. Convertir 90 km/h en m/s, et 5,0 m/s en km/h.
2. Une voiture parcourt 100 m en 8,0 s. Quelle est sa vitesse moyenne en m/s puis en km/h ?

**Solution.** 1. $90/3{,}6 = 25{,}0\,m/s$ ; $5{,}0 \times 3{,}6 = 18{,}0\,km/h$. 2. $v = 100/8{,}0 = 12{,}50\,m/s = 45{,}0\,km/h$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("90 km/h =", fr(90 / 3.6, 1), "m/s ; 5,0 m/s =", fr(5.0 * 3.6, 1),
      "km/h")
print("100 m en 8,0 s : v =", fr(100 / 8.0, 2), "m/s =",
      fr(100 / 8.0 * 3.6, 1), "km/h")
```

::: demonstration
**Données.** Une vitesse en km/h (ou m/s) ; une distance $d$ et une durée $\Delta t$.

**On cherche.** La vitesse en m/s.

**Raisonnement.** Démonstration directe : $1\,km = 1000\,m$ et $1\,h = 3600\,s$, donc $1\,km/h = 1000/3600\,m/s = 1/3{,}6\,m/s$ ; et $v = d/\Delta t$.

**Conclusion.** $v_{m/s} = v_{km/h}/3{,}6$ ; $v = d/\Delta t$. Analyse d'unités : m/s ✓.
:::

## Exercice 2 — Temps de parcours du tapis

**Difficulté : 2/5**

Le convoyeur avance à $v = 1{,}20\,m/s$ sur une longueur de 6,0 m. Un carton est déposé toutes les 5,0 s.

1. Quel temps met un carton à parcourir le convoyeur ?
2. Quelle est la cadence (nombre de cartons par seconde) ?

**Solution.** 1. $t = d/v = 6{,}0/1{,}20 = 5{,}00\,s$. 2. Cadence $= 1/5{,}0 = 0{,}20\,carton/s$ (un carton toutes les 5 s).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v = 1.2
print("tapis à 1,20 m/s : t = d/v = 6,0/1,20 =", fr(6.0 / v, 2),
      "s ; cadence = 1/5,0 s =", fr(1 / 5.0, 2), "carton/s")
```

::: demonstration
**Données.** Vitesse constante $v$, distance $d$, période $T$.

**On cherche.** $t$ et la cadence.

**Raisonnement.** Démonstration directe : MRU : $d = v\,t$, donc $t = d/v$ (formule remontée, maths 3e ch. 6) ; la cadence est l'inverse de la période : $c = 1/T$.

**Conclusion.** $t = d/v$ ; $c = 1/T$. Analyse d'unités : m/(m/s) = s ; 1/s ✓.
:::

## Exercice 3 — Lecture du graphe d(t)

**Difficulté : 3/5**

Sur le graphe de l'exemple (droite $d = 1{,}20\,t$) :

1. Lire la distance parcourue à $t = 10\,s$.
2. Lire le temps mis pour parcourir $d = 9\,m$.

**Solution.** 1. $d = 1{,}20 \times 10 = 12{,}0\,m$. 2. $t = 9/1{,}20 = 7{,}50\,s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v = 1.2
print("lecture d(t) : pente =", fr(v, 2), "m/s ; d(10 s) =", fr(v * 10, 1),
      "m ; t(9 m) =", fr(9 / v, 2), "s")
```

::: demonstration
**Données.** MRU de vitesse $v$.

**On cherche.** $d(t)$ et $t(d)$.

**Raisonnement.** Démonstration directe : $d = v\,t$ : la droite passe par l'origine, de pente $v$ ; on lit indifféremment dans un sens ou dans l'autre (proportionnalité, fil 1).

**Conclusion.** $d = v\,t$ et $t = d/v$. Analyse d'unités : m et s ✓.
:::

## Exercice 4 — Pivot SI inter-matières : distance de freinage

**Difficulté : 4/5**

Le carton du convoyeur (lien [chaîne d'énergie, 3e technologie](../../college/technologie-3eme/02-chaine-energie.md)) arrive à $v_0 = 1{,}20\,m/s$ et freine jusqu'à l'arrêt en $\Delta t = 0{,}80\,s$. Calculer l'accélération, puis la distance de freinage par deux chemins : $d = v_0^2/(2|a|)$ (formule remontée, [équations 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)) et l'aire du triangle sous v(t).

**Solution.** $a = (0 - 1{,}20)/0{,}80 = -1{,}50\,m/s^2$. Chemin 1 : $d = 1{,}20^2/(2 \times 1{,}50) = 1{,}44/3{,}0 = 0{,}48\,m$. Chemin 2 : aire $= \frac{1}{2} \times 0{,}80 \times 1{,}20 = 0{,}48\,m$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v0, dt = 1.2, 0.80
a = (0 - v0) / dt
d1 = v0 * v0 / (2 * abs(a))
d2 = 0.5 * dt * v0
print("a = (0 - 1,20)/0,80 =", fr(a, 2), "m/s2")
print("d = v0^2/(2|a|) =", fr(d1, 2), "m ; chemin 2 aire triangle =",
      fr(d2, 2), "m")
```

![Graphe v(t) du freinage : droite de (0 ; 1,20 m/s) à (0,80 s ; 0) ; aire du triangle = 0,48 m = distance de freinage](img/07-freinage.svg)

**Sur le graphe.**

- **Interprétation.** La droite descendante coupe l'axe en $t = 0{,}80\,s$ ; l'aire du triangle vaut 0,48 m, identique au calcul par $v_0^2/(2|a|)$.

::: demonstration
**Données.** Vitesse initiale $v_0$, accélération constante $a$, durée d'arrêt $\Delta t$.

**On cherche.** La distance de freinage $d$.

**Raisonnement.** Démonstration directe : $v(t) = v_0 + a\,t$ s'annule à $t = -v_0/a$ ; la distance est l'aire sous v(t) : $d = \frac{1}{2} v_0 \, (-v_0/a) = -v_0^2/(2a) = v_0^2/(2|a|)$ (a < 0).

**Conclusion.** $d = v_0^2/(2|a|)$. Analyse d'unités : (m/s)²/(m/s²) = m ✓.
:::

## Exercice 5 — Petite chute libre

**Difficulté : 2/5**

Une goutte tombe de $h = 0{,}80\,m$ (chute libre, $g = 9{,}81\,m/s^2$). Calculer la durée de chute $t$ et la vitesse à l'arrivée $v$.

**Solution.** $t = \sqrt{2h/g} = \sqrt{1{,}60/9{,}81} = 0{,}404\,s$ ; $v = g\,t = 9{,}81 \times 0{,}404 = 3{,}96\,m/s$ (aussi $v = \sqrt{2gh} = \sqrt{15{,}696} = 3{,}96\,m/s$ ✓).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
g = 9.81
h = 0.80
t = (2 * h / g) ** 0.5
print("chute h = 0,80 m : t =", fr(t, 3), "s ; v = g.t =", fr(g * t, 2), "m/s")
```

::: demonstration
**Données.** Hauteur $h$, accélération $g$.

**On cherche.** $t$ et $v$.

**Raisonnement.** Démonstration directe : $h = \frac{1}{2} g t^2$ donne $t = \sqrt{2h/g}$ ; $v = g\,t$ et $v^2 = 2gh$.

**Conclusion.** $t = \sqrt{2h/g}$, $v = \sqrt{2gh}$. Analyse d'unités : √((m)/(m/s²)) = s ; √(m²/s²) = m/s ✓.
:::

## Exercice 6 — Tableau v(t) en chute libre

**Difficulté : 3/5**

Compléter le tableau de la chute libre ($v = g\,t$) :

| $t$ (s) | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $v$ (m/s) | 0 | ? | ? | ? | ? |

Quelle est l'accélération entre chaque intervalle ?

**Solution.** $v = 9{,}81 \times t$ : 0 ; 9,81 ; 19,62 ; 29,43 ; 39,24 m/s. Entre chaque intervalle de 1 s, $\Delta v = 9{,}81\,m/s$, donc $a = 9{,}81\,m/s^2$ (constant).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
g = 9.81
for t in (0, 1, 2, 3, 4):
    print("t =", t, "s : v = g.t =", fr(g * t, 2), "m/s")
print("a = dv/dt entre chaque intervalle =", fr(g, 2), "m/s2 (constant)")
```

::: demonstration
**Données.** Chute libre : $a = g$ constante.

**On cherche.** $v(t)$.

**Raisonnement.** Démonstration directe : $a = \Delta v/\Delta t = g$ constant, donc $v(t) = g\,t$ (v part de 0).

**Conclusion.** $v = g\,t$, droite de pente $g$. Analyse d'unités : (m/s²)×s = m/s ✓.
:::

## Exercice 7 — Généralisation littérale : MRU et chute libre

**Difficulté : 5/5**

1. MRU : exprimer littéralement $d$ en fonction de $v$ et $t$, puis $t$ en fonction de $d$ et $v$. Application : $v = 1{,}20\,m/s$, $t = 10\,s$ → $d$ ; $d = 3{,}0\,m$ → $t$.
2. Chute libre : exprimer $t$, $v$ en fonction de $h$ et $g$ ; application : $h = 2{,}0\,m$.
3. Ouverture vers le chapitre 9 : l'énergie cinétique d'un carton de masse $m$ à la vitesse $v$ vaut $E_c = \frac{1}{2} m v^2$ — la vitesse au carré.

**Solution.**

1. $d = v\,t$ ; $t = d/v$. Application : $d = 1{,}20 \times 10 = 12{,}0\,m$ ; $t = 3{,}0/1{,}20 = 2{,}50\,s$.
2. $t = \sqrt{2h/g}$ ; $v = \sqrt{2gh} = g\,t$. Application : $t = 0{,}6386\,s$, $v = 6{,}2642\,m/s$.
3. $E_c = \frac{1}{2} m v^2$ (chapitre 9).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
g = 9.81
v, t, d = 1.2, 10.0, 3.0
print("MRU : d = v.t =", fr(v * t, 1), "m ; t = d/v =", fr(d / v, 2), "s")
h = 2.0
tc = (2 * h / g) ** 0.5
print("chute : t = (2h/g)^0,5 =", fr(tc, 4), "s ; v = g.t =", fr(g * tc, 4),
      "m/s ; v^2 = 2gh =", fr(2 * g * h, 2), "(m/s)^2")
```

::: demonstration
**Données.** MRU de vitesse $v$ ; chute libre d'accélération $g$ et de hauteur $h$.

**On cherche.** Les lois littérales.

**Raisonnement.** Démonstration directe : MRU : $v = d/t$ constant, donc $d = v\,t$. Chute libre : $a = g$, donc $v = g\,t$ et $h = \frac{1}{2} g t^2$ (aire sous v(t)), d'où $t = \sqrt{2h/g}$ et $v^2 = 2gh$.

**Conclusion.** $d = v\,t$, $t = d/v$, $t = \sqrt{2h/g}$, $v = \sqrt{2gh}$. Analyse d'unités : m, s, m/s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi faut-il préciser le référentiel ?
2. Convertissez 72 km/h en m/s.
3. Comment reconnaît-on un mouvement uniforme sur le graphique $d(t)$ ?
4. Que donne l'aire sous la courbe $v(t)$ ?
5. En chute libre, de combien augmente la vitesse chaque seconde ?

**Solution**

1. Parce que le mouvement en dépend : le carton avance pour le sol, il est immobile pour le tapis. À revoir : [Un référentiel, une trajectoire](#un-referentiel-une-trajectoire).
2. $72/3{,}6 = 20\,m/s$. À revoir : [Exercice 1 — Conversions et vitesse moyenne](#exercice-1-conversions-et-vitesse-moyenne).
3. C'est une droite ; sa pente est la vitesse. À revoir : [Exercice 3 — Lecture du graphe d(t)](#exercice-3-lecture-du-graphe-d-t).
4. La distance parcourue. À revoir : [Exercice 4 — Pivot SI inter-matières : distance de freinage](#exercice-4-pivot-si-inter-matieres-distance-de-freinage).
5. De 9,81 m/s. À revoir : [Vitesse et accélération](#vitesse-et-acceleration).

## L'essentiel

- Toujours un **référentiel** (le labo = terrestre) ; la **trajectoire** dépend du référentiel.
- **Vitesse** : $v = d/\Delta t$ en m/s ; conversion : $1\,m/s = 3{,}6\,km/h$ (diviser par 3,6 pour passer km/h → m/s).
- **MRU** (v constante) : $d = v \times t$ ; graphe d(t) = droite de pente v.
- **Accélération** : $a = \Delta v/\Delta t$ en m/s² ; négative en freinage.
- **Chute libre** : $a = g = 9{,}81\,m/s^2$ ; $v = g\,t$, $h = \frac{1}{2} g t^2$, $v^2 = 2gh$ ; graphe v(t) = droite de pente g, l'aire = h.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Vitesse moyenne | $v = d/\Delta t$ | m/s | Exemple, ex. 1 |
| Conversion km/h ↔ m/s | ÷ 3,6 ou × 3,6 | — | Ex. 1 |
| MRU | $d = v\,t$ ; $t = d/v$ | m, s | Exemple, ex. 2-3 |
| Accélération | $a = \Delta v/\Delta t$ | m/s² | Ex. 4 (pivot) |
| Distance de freinage | $d = v_0^2/(2\lvert a \rvert )$ | m | Ex. 4 |
| Chute libre | $t = \sqrt{2h/g}$ ; $v = \sqrt{2gh}$ | s, m/s | Exemple, ex. 5-7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : description du mouvement et vecteur vitesse.
- [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) : vitesse moyenne, mouvement uniformément accéléré et chute libre.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : définitions du mètre et de la seconde.

## Vidéos et liens

- [Proportionnalité, vitesse km/h ↔ m/s — 3e maths](../../college/mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)
- [Équations : remonter une formule — 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)
- [Chaîne d'énergie, tapis convoyeur — 3e technologie](../../college/technologie-3eme/02-chaine-energie.md)
