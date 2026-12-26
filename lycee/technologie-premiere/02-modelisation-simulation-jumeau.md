---
id: Timmy-TEC-1RE-MSIM-001
titre: Modélisation, simulation et jumeau numérique
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, modélisation, simulation, jumeau numérique, Euler, pas de temps, co-simulation, écart relatif]
ordre: 2
resume: Un système se décrit par des modèles : géométrique (CAO), comportemental (équations de la physique) puis numérique (simulation pas à pas). Le jumeau numérique est le modèle relié en continu au système réel par ses capteurs. On discrétise le temps (méthode d'Euler, pas Δt), on choisit un pas assez fin (v Δt ≤ Δx) et on valide le modèle par l'écart relatif avec le réel. Fil rouge : le convoyeur de la cellule (v = 0,30 m/s, démarrage en 2 s, x = 2,70 m à t = 10 s simulé, 2,68 m mesuré).
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [CAO et maquettage numérique (2de)](../technologie-seconde/05-cao-maquettage-numerique.md) · [chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [automatique : Grafcet, API, scrutation (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [chaîne d'énergie (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) · **Sert à** : [asservissements et correcteurs PID](04-automatique-regulation-pid.md) · [conduite de projet technologique](09-projet-technologique.md)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · modélisation et simulation : associer un modèle à un système, simuler son comportement, comparer les résultats de la simulation aux mesures

> **Au-delà du programme** · La méthode d'Euler est présentée ici de façon concrète, pas à pas. Elle est étudiée en détail après le bac.

**À la fin de ce cours, vous saurez :**

- distinguer un modèle, une simulation et un jumeau numérique ;
- avancer un calcul pas à pas avec la méthode d'Euler (exercices 1, 2 et 6) ;
- choisir un pas de temps assez fin (exercice 3) ;
- comparer un modèle et une mesure par l'écart relatif (exercices 4 et 7) ;
- calculer une énergie cinétique et une puissance (exercice 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois niveaux de modèle pour un même système

La cellule de palettisation existe sous trois formes de **modèle** : le **modèle géométrique**, le **modèle comportemental** et le **modèle numérique**.

- **Géométrique.** Un fichier de CAO (conception assistée par ordinateur) donne les formes, les cotes et la masse.
- **Comportemental.** Des équations de la mécanique donnent le mouvement : $P = F v$, $E_c = \frac{1}{2} m v^2$.
- **Numérique.** Un programme fait avancer le temps pas à pas.

 Aucun modèle n'est « le vrai » : chacun répond à une question (encombrement ? temps de cycle ? consommation ?).

::: facile
Le modèle géométrique montre la forme.
Le modèle comportemental donne les équations.
Le modèle numérique calcule pas à pas.
Chaque modèle répond à une question.
:::

## La simulation découpe le temps en pas Δt

Un ordinateur ne calcule pas en continu : il avance d'un **pas de temps** $\Delta t$ à chaque itération. La **méthode d'Euler** approche la vitesse et la position à l'instant suivant :

$$v_{k+1} = v_k + a \, \Delta t \qquad x_{k+1} = x_k + v_k \, \Delta t$$

Plus $\Delta t$ est petit, plus le résultat est proche du continu — mais plus le calcul est long. On appelle **maille** $\Delta x$ la plus petite distance que l'on veut voir. Le pas se règle avec un **critère de résolution** : $v \, \Delta t \leq \Delta x$. Ainsi, le mobile ne saute aucune maille.

::: facile
Le temps est coupé en petits morceaux.
Chaque morceau s'appelle un pas.
À chaque pas, on calcule la vitesse et la position.
Un pas court donne un résultat plus juste.
Il demande aussi plus de calculs.
:::

## Le jumeau numérique relie le modèle au réel

Le **jumeau numérique (digital twin)** est le modèle numérique **connecté au système réel**. Les capteurs (chapitre 3 de 2de) envoient leurs mesures (position, température, courant), le modèle se met à jour, puis peut prédire (usure, dérive, prochaine panne) ou commander (réglage optimal). La boucle est : **réel → capteurs → jumeau → prédiction → action sur le réel**.

![Quatre cadres reliés en boucle : le convoyeur réel envoie ses mesures aux capteurs, qui donnent leurs valeurs au jumeau numérique ; sa prévision aide à la décision, qui agit sur le convoyeur](img/02-jumeau-boucle.svg)

::: facile
Le jumeau numérique est une copie virtuelle du système réel.
Les capteurs envoient les mesures au jumeau.
Le jumeau met à jour le modèle.
Le jumeau prédit et propose un réglage.
On revient au réel par une action.
:::

> **À retenir** : simuler, c'est faire avancer le temps par petits pas $\Delta t$ ; un modèle se valide toujours en le comparant au réel par l'écart relatif $e_r = |s - r|/r \times 100$.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Pas de temps | $\Delta t$ | choisi par l'utilisateur | s |
| Méthode d'Euler (vitesse) | $v_{k+1}$ | $v_{k+1} = v_k + a \, \Delta t$ | m/s |
| Méthode d'Euler (position) | $x_{k+1}$ | $x_{k+1} = x_k + v_k \, \Delta t$ | m |
| Critère de résolution | — | $v \, \Delta t \leq \Delta x$ | m |
| Écart relatif modèle/réel | $e_r$ | $e_r = \dfrac{\lvert s - r \rvert }{r} \times 100$ | % |
| Énergie cinétique | $E_c$ | $E_c = \dfrac{1}{2} m v^2$ | J |
| Puissance mécanique | $P$ | $P = F \, v$ | W |
| Accélération moyenne | $a$ | $a = \dfrac{\Delta v}{\Delta t}$ | m/s² |

## La méthode d'Euler avance le temps d'un pas

Partant de $v_k$ et $x_k$ à l'instant $t_k$, on obtient l'instant $t_{k+1} = t_k + \Delta t$ par :

$$v_{k+1} = v_k + a_k \, \Delta t \qquad x_{k+1} = x_k + v_k \, \Delta t$$

**Ce que cela représente.**

- **Données.** Un convoyeur de masse $m = 12\,\text{kg}$ (carton), accélération $a = 0{,}15\,\text{m/s}^2$, pas $\Delta t = 0{,}1\,\text{s}$, conditions initiales $v_0 = 0$, $x_0 = 0$.
- **Méthode.** À chaque pas, la vitesse gagne $a \, \Delta t = 0{,}015\,\text{m/s}$ ; la position avance de $v_k \, \Delta t$.
- **Résultat.** Après $k = 20$ pas ($t = 2\,\text{s}$), $v = 0{,}30\,\text{m/s}$ et $x = 0{,}285\,\text{m}$. Le calcul exact donne $\frac{1}{2} a t^2 = 0{,}30\,\text{m}$ : Euler est en retard de 15 mm.
- **Interprétation.** La méthode d'Euler remplace la courbe par de petits segments droits. Si on divise $\Delta t$ par 10, l'erreur est divisée par 10 environ.

::: demonstration Choisir un pas assez fin
**Données.** Vitesse $v$, pas de temps $\Delta t$, taille de maille $\Delta x$.

**On cherche.** La condition pour que la simulation ne saute aucune maille.

**Raisonnement.** Démonstration directe : le mobile ne doit pas parcourir plus d'une maille par pas.
**Étape 1, l'inégalité.** $v \, \Delta t \leq \Delta x$ garantit qu'entre deux pas, le mouvement reste résolu par la grille.
**Étape 2, application.** Avec $v = 0{,}30\,\text{m/s}$ et $\Delta x = 0{,}05\,\text{m}$, il faut $\Delta t \leq 0{,}05/0{,}30 = 0{,}167\,\text{s}$ : le pas de $0{,}1\,\text{s}$ convient.

**Conclusion.** La condition s'écrit $v \, \Delta t \leq \Delta x$ (m). Analyse d'unités : (m/s) × s = m ✓.

**Source.** [Vincent Legat, *Méthodes numériques*, cours 7 : équations différentielles, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/epl1104/annotated-2526-slides/epl1104-cours7-2526.pdf)
:::

## L'écart relatif valide le modèle contre le réel

Si la simulation donne $s$ et le capteur du réel donne $r$ pour la même grandeur :

$$e_r = \frac{|s - r|}{r} \times 100$$

**Ce que cela représente.**

- **Données.** Position du carton à $t = 10\,\text{s}$ : simulée $s = 2{,}70\,\text{m}$, mesurée $r = 2{,}68\,\text{m}$.
- **Résultat.** $e_r = \dfrac{|2{,}70 - 2{,}68|}{2{,}68} \times 100 = \dfrac{0{,}02}{2{,}68} \times 100 = 0{,}746\,\% \approx 0{,}75\,\%$ (valeur approchée).
- **Interprétation.** Ici, l'équipe a choisi deux seuils. Sous 1 %, l'accord est bon à cet instant. Au-delà de 5 %, on révise les hypothèses : frottements, rendement.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $\Delta t$ | pas de temps de la simulation | 0,1 s |
| $v_k$, $x_k$ | vitesse et position au pas $k$ | 0,30 m/s ; 2,70 m |
| $a$ | accélération | 0,15 m/s² au démarrage |
| $\Delta x$ | taille de maille du critère de résolution | 0,05 m |
| $e_r$ | écart relatif modèle/réel (%) | 0,75 % à t = 10 s |
| $s$, $r$ | valeur simulée, valeur mesurée | 2,70 m ; 2,68 m |

## Le regard du Système international

Les formules de la simulation s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : $1\text{N} = 1\text{kg·m·s}^{-2}$, $1\text{J} = 1\text{N·m} = 1\text{kg·m}^2\text{s}^{-2}$, $1\text{W} = 1\text{J/s}$.

**La vitesse du convoyeur, convertie avant la simulation.** La cellule fait avancer le carton à $18\text{ m/min}$ : en unités SI, avant la méthode d'Euler,

$$v = 18\,\text{m/min} = \frac{18}{60}\,\text{m/s} = 0{,}30\,\text{m/s}$$

Le pas de temps reste en secondes, $\Delta t = 0{,}1\text{ s}$, et chaque pas d'Euler est homogène :

$$x_{k+1} = x_k + v_k\,\Delta t \quad : \quad \text{m} = \text{m} + \frac{\text{m}}{\text{s}} \times \text{s} \;✓$$

Vérification après $k = 20$ pas ($t = 2\text{ s}$) : $v = a\,t = 0{,}15 \times 2 = 0{,}30\,\text{m/s}$ et le calcul exact donne $x = \frac{1}{2} a t^2 = 0{,}30\,\text{m}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\Delta t$ | s (unité de base) | s ✓ |
| $v_{k+1} = v_k + a\,\Delta t$ | $v$ en m/s, $a$ en m/s², $\Delta t$ en s | $\frac{\text{m}}{\text{s}} + \frac{\text{m}}{\text{s}^2} \times \text{s} = \frac{\text{m}}{\text{s}}$ ✓ |
| $x_{k+1} = x_k + v_k\,\Delta t$ | $x$ en m | $\text{m} + \frac{\text{m}}{\text{s}} \times \text{s} = \text{m}$ ✓ |
| $v\,\Delta t \leq \Delta x$ | $v$ en m/s, $\Delta x$ en m | $\frac{\text{m}}{\text{s}} \times \text{s} = \text{m}$ ✓ |
| $e_r = \dfrac{\lvert s - r \rvert }{r} \times 100$ | $s$, $r$ en m | $\frac{\text{m}}{\text{m}} = 1$ : % ✓ |
| $E_c = \dfrac{1}{2} m v^2$ | $m$ en kg, $v$ en m/s | $\text{kg} \times \frac{\text{m}^2}{\text{s}^2} = \text{J}$ ✓ |
| $P = F\,v$ | $F$ en N, $v$ en m/s | $\text{N} \times \frac{\text{m}}{\text{s}} = \frac{\text{J}}{\text{s}} = \text{W}$ ✓ |
| $a = \dfrac{\Delta v}{\Delta t}$ | $\Delta v$ en m/s, $\Delta t$ en s | $\frac{\text{m/s}}{\text{s}} = \frac{\text{m}}{\text{s}^2}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (m/min, tr/min, kWh, mbar, °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : CAO, chaîne info,<br/>API (ch. 3, 4, 5)"] --> B["1re : modèles,<br/>simulation, jumeau"]
    B --> C["Régulation PID (ch. 4) :<br/>le modèle aide au réglage"]
    B --> D["Projet (ch. 9) :<br/>le jumeau valide la recette"]
```

La CAO de 2de donnait le modèle géométrique ; la chaîne d'information donnait les capteurs qui alimentent le jumeau. Ce chapitre ajoute le modèle comportemental et la boucle de validation modèle/réel, utilisée par la [régulation](04-automatique-regulation-pid.md) puis par la recette du [projet](09-projet-technologique.md).

# Exemple travaillé

**Simuler le démarrage du convoyeur de la cellule et valider le modèle.** Le convoyeur accélère à $a = 0{,}15\,\text{m/s}^2$ jusqu'à $v_{max} = 0{,}30\,\text{m/s}$ (atteinte à $t = 2\,\text{s}$), puis roule à vitesse constante. Pas de simulation $\Delta t = 0{,}01\,\text{s}$. Calculer analytiquement la position à $t = 10\,\text{s}$, la simuler par Euler, et comparer à la mesure $r = 2{,}68\,\text{m}$.

**Étape 1, le temps pour atteindre v_max.** $t_{acc} = \dfrac{v_{max}}{a} = \dfrac{0{,}30}{0{,}15} = 2\,\text{s}$.

**Étape 2, la position analytique à t = 10 s.** Phase accélérée : $x_1 = \dfrac{1}{2} a t_{acc}^2 = \dfrac{1}{2} \times 0{,}15 \times 4 = 0{,}30\,\text{m}$. Phase à vitesse constante (8 s) : $x_2 = 0{,}30 \times 8 = 2{,}40\,\text{m}$. Total :

$$x(10) = 0{,}30 + 2{,}40 = 2{,}70\,\text{m}$$

**Étape 3, la simulation d'Euler (Δt = 0,01 s).** À chaque pas, la position avance de $v \Delta t$. Puis la vitesse gagne $a \Delta t$, sans dépasser $v_{max}$. Après 1 000 pas (10 s), on trouve $x_{sim} = 2{,}6985\,\text{m} \approx 2{,}70\,\text{m}$. Le retard d'Euler vaut $\frac{1}{2} a \, \Delta t \, t_{acc} = 0{,}0015\,\text{m}$ : il est négligeable ici.

**Étape 4, l'écart relatif.**

$$e_r = \frac{|2{,}70 - 2{,}68|}{2{,}68} \times 100 = 0{,}75\,\% \;✓$$

L'écart est inférieur à 1 % : le modèle est bon à cet instant. Avant de le valider, on le compare aussi au démarrage et à l'arrêt.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

a, v_max, dt, t_max = 0.15, 0.30, 0.01, 10.0
x, v, t = 0.0, 0.0, 0.0
while t < t_max - 1e-9:
    x = x + v * dt
    v = min(v_max, v + a * dt)
    t = t + dt
x_ana = 0.5 * a * 2**2 + v_max * (t_max - 2)
r = 2.68
er = abs(round(x, 2) - r) / r * 100
print("Euler : x(10 s) =", fr(x, 3), "m ; analytique =", fr(x_ana, 2), "m")
print("mesure r =", fr(r, 2), "m ; ecart relatif e_r =", fr(er, 2),
      "% (moins de 1 %)")
```

![À gauche, la position du carton : une courbe jusqu'à 2 s, puis une droite, et le point mesuré à 2,68 m à 10 s. À droite, un zoom sur le démarrage : la ligne brisée d'Euler avec un pas de 0,5 s passe sous la courbe exacte](img/02-graphe-trajectoire.svg)

**Sur le graphe.**

- **Courbe.** Jusqu'à $t = 2\,\text{s}$, la position est un arc de parabole $x = \frac{1}{2} a t^2$ (pente croissante) ; ensuite une droite de pente $0{,}30\,\text{m/s}$.
- **Lecture.** À $t = 10\,\text{s}$, la courbe simulée passe par $2{,}70\,\text{m}$ ; le point mesuré est à $2{,}68\,\text{m}$ : l'écart se lit à l'œil, $0{,}02\,\text{m}$.
- **Interprétation.** $e_r = 0{,}75\,\%$ : le modèle est proche du réel à cet instant. À droite, le zoom montre l'effet d'un pas trop grand : avec 0,5 s, Euler prend 75 mm de retard.

# Pièges classiques

> **Piège classique** : prendre un pas de temps trop grand. Avec $\Delta t = 1\,\text{s}$ et $a = 0{,}15\,\text{m/s}^2$, Euler ne fait que 2 pas en 2 s. Il donne $x(2) = 0 + 0{,}15 = 0{,}15\,\text{m}$ au lieu de $0{,}30\,\text{m}$ : deux fois trop peu. **Détection** : vérifier le critère $v \, \Delta t \leq \Delta x$ et diviser $\Delta t$ par 10 pour voir si le résultat change.

> **Piège n°2** : confondre modèle et jumeau numérique. Un fichier de simulation ouvert une fois est un modèle. Le jumeau numérique est **connecté en continu** aux capteurs du réel et se met à jour toutes les 10 ms ( [chaîne d'information 2de](../technologie-seconde/03-chaine-information-capteurs-can.md)). **Détection** : un jumeau répond à la question « que se passe-t-il maintenant ? ».

> **Piège n°3** : valider un modèle sur un seul point. Un écart relatif de 0,75 % à $t = 10\,\text{s}$ ne dit rien de la phase de freinage. **Détection** : comparer sur au moins trois régimes (démarrage, régime établi, arrêt) avant de conclure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un pas d'Euler

**Difficulté : 1/5**

$v_0 = 0$, $a = 2\,\text{m/s}^2$, $\Delta t = 0{,}5\,\text{s}$. Calculer $v_1$ et $x_1$.

**Solution**

$$v_1 = 0 + 2 \times 0{,}5 = 1\,\text{m/s} \qquad x_1 = 0 + 0 \times 0{,}5 = 0\,\text{m}$$

(Au premier pas, la position n'avance pas encore : Euler « explicite » utilise $v_k$.)

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v, x, a, dt = 0.0, 0.0, 2.0, 0.5
x = x + v * dt
v = v + a * dt
print("v1 =", fr(v, 1), "m/s ; x1 =", fr(x, 1), "m (vitesse de depart nulle)")
```

::: demonstration
**Données.** $v_0 = 0$, $a = 2\,\text{m/s}^2$, $\Delta t = 0{,}5\,\text{s}$.

**On cherche.** $v_1$, $x_1$.

**Raisonnement.** Démonstration directe : $v_1 = v_0 + a \Delta t$ ; $x_1 = x_0 + v_0 \Delta t$.

**Conclusion.** $v_1 = 1\,\text{m/s}$ ; $x_1 = 0\,\text{m}$. Analyse d'unités : m/s² × s = m/s ✓ ; m/s × s = m ✓.
:::

## Exercice 2 — Cinq pas d'Euler

**Difficulté : 2/5**

$v_0 = 1\,\text{m/s}$, $a = 0{,}4\,\text{m/s}^2$, $\Delta t = 0{,}5\,\text{s}$, $x_0 = 0$. Calculer $v_5$ et $x_5$ à la main.

**Solution**

- $v_5 = v_0 + 5 a \Delta t = 1 + 5 \times 0{,}4 \times 0{,}5 = 1 + 1 = 2\,\text{m/s}$.
- $x_5 = x_0 + \Delta t \sum_{k=0}^{4} v_k = 0{,}5 \times (1 + 1{,}2 + 1{,}4 + 1{,}6 + 1{,}8) = 0{,}5 \times 7 = 3{,}5\,\text{m}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v, x, a, dt = 1.0, 0.0, 0.4, 0.5
for k in range(5):
    x = x + v * dt
    v = v + a * dt
print("x5 =", fr(x, 2), "m ; v5 =", fr(v, 2), "m/s")
```

::: demonstration
**Données.** $v_0$, $a$, $\Delta t$, 5 pas.

**On cherche.** $v_5$, $x_5$.

**Raisonnement.** Démonstration directe : itération d'Euler, la vitesse est une suite arithmétique, la position la somme des vitesses.

**Conclusion.** $v_5 = 2\,\text{m/s}$ ; $x_5 = 3{,}5\,\text{m}$. Analyse d'unités : m/s ✓, m ✓.
:::

## Exercice 3 — Critère de résolution

**Difficulté : 3/5**

$v = 2\,\text{m/s}$, maille $\Delta x = 0{,}1\,\text{m}$. Quel pas de temps maximal $\Delta t_{max}$ respecte $v \Delta t \leq \Delta x$ ? Le pas $\Delta t = 0{,}1\,\text{s}$ convient-il ?

**Solution**

$$\Delta t_{max} = \frac{\Delta x}{v} = \frac{0{,}1}{2} = 0{,}05\,\text{s}$$

$0{,}1\,\text{s} > 0{,}05\,\text{s}$ : le pas de 0,1 s **ne convient pas** ; il faut $\Delta t \leq 0{,}05\,\text{s}$.

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("dt max = 0,1 / 2 =", fr(0.1 / 2, 3),
      "s ; 0,1 s dépasse : pas trop grand")
```

::: demonstration
**Données.** $v = 2\,\text{m/s}$, $\Delta x = 0{,}1\,\text{m}$.

**On cherche.** $\Delta t_{max}$.

**Raisonnement.** Démonstration directe : $\Delta t \leq \Delta x / v$.

**Conclusion.** $\Delta t_{max} = 0{,}05\,\text{s}$. Analyse d'unités : m / (m/s) = s ✓.
:::

## Exercice 4 — Écart relatif modèle/réel

**Difficulté : 3/5**

Un capteur mesure une force de traction $r = 80\,\text{N}$ ; le modèle prévoit $s = 84\,\text{N}$. Calculer $e_r$ et conclure (seuil de validation 5 %).

**Solution**

$$e_r = \frac{|84 - 80|}{80} \times 100 = \frac{4}{80} \times 100 = 5\,\%$$

$e_r = 5\,\%$ : à la limite du seuil, le modèle est **accepté avec réserve** (revoir l'hypothèse sur les frottements).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("e_r = |84 - 80| / 80 x 100 =", fr(abs(84 - 80) / 80 * 100, 1),
      "% (seuil 5 %)")
```

::: demonstration
**Données.** $s = 84\,\text{N}$, $r = 80\,\text{N}$.

**On cherche.** $e_r$.

**Raisonnement.** Démonstration directe : $e_r = |s - r|/r \times 100$.

**Conclusion.** $e_r = 5\,\%$. Analyse d'unités : N/N = 1 ✓.
:::

## Exercice 5 — Énergie cinétique du carton

**Difficulté : 4/5**

Le carton de $12\,\text{kg}$ avance à $v = 0{,}30\,\text{m/s}$ sur le convoyeur. Calculer son énergie cinétique $E_c = \frac{1}{2} m v^2$ et la puissance mécanique $P = F v$ si la force de traction vaut $F = 36\,\text{N}$. Ces deux résultats mesurent-ils la même chose ?

**Solution**

$$E_c = \frac{1}{2} \times 12 \times 0{,}30^2 = 6 \times 0{,}09 = 0{,}54\,\text{J}$$

$$P = 36 \times 0{,}30 = 10{,}8\,\text{W}$$

$E_c = 0{,}54\,\text{J}$ (énergie embarquée) et $P = 10{,}8\,\text{W}$ (débit d'énergie pour maintenir le mouvement contre les frottements). Ils ne mesurent donc pas la même chose : l'un est une énergie, l'autre une énergie par seconde. En 1 s, le moteur fournit 10,8 J, soit 20 fois l'énergie du carton.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, v, F = 12, 0.30, 36
Ec = 0.5 * m * v * v
P = F * v
print("Ec = 1/2 x 12 x 0,30^2 =", fr(Ec, 2), "J ; P = 36 x 0,30 =", fr(P, 1),
      "W")
```

::: demonstration
**Données.** $m = 12\,\text{kg}$, $v = 0{,}30\,\text{m/s}$, $F = 36\,\text{N}$.

**On cherche.** $E_c$ puis $P$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2} m v^2$ ; $P = F v$.

**Conclusion.** $E_c = 0{,}54\,\text{J}$ ; $P = 10{,}8\,\text{W}$. Analyse d'unités : kg × (m/s)² = J ✓ ; N × m/s = W ✓.
:::

## Exercice 6 — Simulation complète avec deux régimes

**Difficulté : 4/5**

Reprendre l'exemple travaillé ($a = 0{,}15\,\text{m/s}^2$, $v_{max} = 0{,}30\,\text{m/s}$, $\Delta t = 0{,}01\,\text{s}$) : simuler jusqu'à $t = 10\,\text{s}$, afficher $x$ à $t = 2\,\text{s}$ et $t = 10\,\text{s}$, et comparer au calcul analytique ($0{,}30\,\text{m}$ et $2{,}70\,\text{m}$).

**Solution**

Boucle Euler : à $t = 2\,\text{s}$ (200 pas), $x = 0{,}2985\,\text{m} \approx 0{,}30\,\text{m}$ ; à $t = 10\,\text{s}$ (1 000 pas), $x = 2{,}6985\,\text{m} \approx 2{,}70\,\text{m}$. L'écart avec l'analytique vient de la discrétisation de la phase accélérée (erreur $\approx \frac{1}{2} a \Delta t \times t_{acc} = 0{,}0015\,\text{m}$ au total).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
a, v_max, dt = 0.15, 0.30, 0.01
x, v, t = 0.0, 0.0, 0.0
x2 = None
while t < 10.0 - 1e-9:
    x = x + v * dt
    v = min(v_max, v + a * dt)
    t = t + dt
    if abs(t - 2.0) < 1e-9:
        x2 = x
print("x(2 s) =", fr(x2, 3), "m (analytique 0,30 m) ; x(10 s) =", fr(x, 3),
      "m (analytique 2,70 m)")
```

::: demonstration
**Données.** $a$, $v_{max}$, $\Delta t = 0{,}01\,\text{s}$, $t_{max} = 10\,\text{s}$.

**On cherche.** $x(2)$ et $x(10)$ par Euler.

**Raisonnement.** Démonstration directe : itération d'Euler avec saturation de la vitesse à $v_{max}$.

**Conclusion.** $x(2) \approx 0{,}30\,\text{m}$ ; $x(10) \approx 2{,}70\,\text{m}$, conforme à l'analytique. Analyse d'unités : m ✓.
:::

## Exercice 7 — Jumeau numérique du convoyeur (exercice pivot : simulation)

**Difficulté : 5/5**

On veut le jumeau numérique du convoyeur de la cellule. Le modèle reçoit en continu la position mesurée $r(t)$ par le capteur (CAN 12 bits, scrutation 10 ms) et la compare à sa simulation. Données : $a = 0{,}15\,\text{m/s}^2$, $v_{max} = 0{,}30\,\text{m/s}$, $\Delta t = 0{,}01\,\text{s}$. À $t = 10\,\text{s}$, le capteur mesure $r = 2{,}68\,\text{m}$. Le convoyeur freine ensuite jusqu'à l'arrêt, en perdant $0{,}30\,\text{m/s}$ par seconde ($a_f = 0{,}30\,\text{m/s}^2$).

![Le carton de 12 kg avance sur le convoyeur à 0,30 m/s ; le capteur le situe à 2,68 m, le modèle à 2,70 m, soit un écart de 20 mm](img/02-pivot-jumeau.svg)

1. Simuler la position à $t = 10\,\text{s}$ et calculer l'écart relatif $e_r$ avec $r = 2{,}68\,\text{m}$. L'écart est-il acceptable (seuil 1 %) ?
2. Calculer la distance de freinage de $v_{max}$ à 0 avec $a_f = 0{,}30\,\text{m/s}^2$ : $d_f = v_{max}^2/(2 a_f)$.
3. Le capteur a un quantum de position $q = \Delta x_{max}/2^{12}$ avec $\Delta x_{max} = 5\,\text{m}$ : calculer $q$ en mm. L'écart $|s - r|$ est-il supérieur au quantum ?

**Rappel.** La méthode d'Euler et l'écart relatif sont définis dans ce cours ; le quantum du CAN dans [chaîne d'information (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) : $q = U_{max}/2^n$.

**Solution**

1. Simulation (exercice 6) : $s = 2{,}70\,\text{m}$ à $t = 10\,\text{s}$. Écart relatif :

   $$e_r = \frac{|2{,}70 - 2{,}68|}{2{,}68} \times 100 = 0{,}75\,\% < 1\,\% \;✓$$

   **L'écart est acceptable.** Un seul point ne suffit pas pour valider tout le modèle.

2. Distance de freinage :

   $$d_f = \frac{v_{max}^2}{2 a_f} = \frac{0{,}30^2}{2 \times 0{,}30} = \frac{0{,}09}{0{,}60} = 0{,}15\,\text{m} = 150\,\text{mm}$$

3. Quantum : $q = \dfrac{5}{2^{12}} = \dfrac{5}{4096} = 1{,}2207\,\text{mm} \approx 1{,}22\,\text{mm}$. L'écart absolu $|s - r| = 0{,}02\,\text{m} = 20\,\text{mm}$ est bien supérieur à $q$ : la différence simulé/mesuré n'est pas un artefact du CAN.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
a, v_max, dt = 0.15, 0.30, 0.01
x, v, t = 0.0, 0.0, 0.0
while t < 10.0 - 1e-9:
    x = x + v * dt
    v = min(v_max, v + a * dt)
    t = t + dt
r = 2.68
er = abs(round(x, 2) - r) / r * 100
df = v_max ** 2 / (2 * 0.30)
q = 5 / 2**12 * 1000
print("s =", fr(x, 2), "m ; r =", fr(r, 2), "m ; e_r =", fr(er, 2),
      "% (moins de 1 %)")
print("distance freinage d_f =", fr(df * 1000, 0), "mm ; quantum q =",
      fr(q, 2), "mm ; |s-r| =", fr((round(x, 2) - r) * 1000, 0), "mm > q")
```

::: demonstration
**Données.** $a = 0{,}15\,\text{m/s}^2$, $v_{max} = 0{,}30\,\text{m/s}$, $\Delta t = 0{,}01\,\text{s}$, $r = 2{,}68\,\text{m}$, $a_f = 0{,}30\,\text{m/s}^2$, CAN 12 bits sur 5 m.

**On cherche.** $s$, $e_r$, $d_f$, $q$.

**Raisonnement.** Démonstration directe : Euler pour $s$ ; $e_r = |s-r|/r \times 100$ ; freinage uniforme $v^2 = v_0^2 - 2 a_f d$ avec $v = 0$ ; $q = \Delta x_{max}/2^n$.
**Étape 1, simulation.** $s = 2{,}70\,\text{m}$ à $t = 10\,\text{s}$.
**Étape 2, écart relatif.** $e_r = 0{,}75\,\% < 1\,\%$ : écart acceptable.
**Étape 3, freinage.** $d_f = v_{max}^2/(2 a_f) = 0{,}15\,\text{m}$.
**Étape 4, quantum.** $q = 5/4096\,\text{m} = 1{,}22\,\text{mm} < 20\,\text{mm} = |s-r|$.

**Conclusion.** $s = 2{,}70\,\text{m}$, $e_r = 0{,}75\,\%$, $d_f = 150\,\text{mm}$, $q = 1{,}22\,\text{mm}$. Analyse d'unités : m ✓, % ✓, mm ✓.

**Source.** [Vincent Legat, *Méthodes numériques*, cours 7 : équations différentielles, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/epl1104/annotated-2526-slides/epl1104-cours7-2526.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quels sont les trois modèles d'un même système ?
2. Que calcule la méthode d'Euler à chaque pas ?
3. Quel pas maximal pour une vitesse de 0,30 m/s et une maille de 0,05 m ?
4. Comment compare-t-on un modèle au réel ?
5. Quelle différence entre un modèle et un jumeau numérique ?

**Solution**

1. Le modèle géométrique, le modèle comportemental et le modèle numérique. À revoir : [Trois niveaux de modèle pour un même système](#trois-niveaux-de-modele-pour-un-meme-systeme).
2. La vitesse et la position à l'instant suivant. À revoir : [La méthode d'Euler avance le temps d'un pas](#la-methode-d-euler-avance-le-temps-d-un-pas).
3. $0{,}05/0{,}30 = 0{,}167\,\text{s}$. À revoir : [La simulation découpe le temps en pas Δt](#la-simulation-decoupe-le-temps-en-pas-t).
4. Avec l'écart relatif, en pourcentage de la valeur mesurée. À revoir : [L'écart relatif valide le modèle contre le réel](#l-ecart-relatif-valide-le-modele-contre-le-reel).
5. Le jumeau reçoit en continu les mesures du système réel. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Trois modèles : géométrique (CAO), comportemental (équations), numérique (simulation pas à pas).
- La simulation avance par pas $\Delta t$ (Euler) :
  - $\boldsymbol{v_{k+1} = v_k + a \, \Delta t}$
  - $\boldsymbol{x_{k+1} = x_k + v_k \, \Delta t}$
- Critère de résolution :
  - $\boldsymbol{v \, \Delta t \leq \Delta x}$
- Le modèle se valide contre le réel :
  - $\boldsymbol{e_r = \dfrac{|s - r|}{r} \times 100\,\%}$
- Le jumeau numérique = modèle + capteurs en continu + prédiction.
- Fil rouge : convoyeur simulé à 2,70 m à t = 10 s, mesuré 2,68 m, $e_r = 0{,}75\,\%$.
- Image mentale : une copie virtuelle de la machine, alimentée en direct par ses capteurs, qui prédit avant d'agir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Avancer la simulation d'un pas | Euler : $v_{k+1} = v_k + a \Delta t$ ; $x_{k+1} = x_k + v_k \Delta t$ | Ex. 1, 2 |
| Choisir un pas assez fin | $v \Delta t \leq \Delta x$ | Ex. 3 |
| Valider modèle vs réel | $e_r = \lvert s-r\rvert/r \times 100$ | Exemple, ex. 4, 7 |
| Énergie d'un mobile | $E_c = \frac{1}{2} m v^2$ ; $P = F v$ | Ex. 5 |
| Distance de freinage | $d_f = v^2/(2a)$ | Ex. 7 |
| Quantum d'un CAN | $q = U_{max}/2^n$ | Ex. 7 |

# Ressources et liens

## Sources du cours

- [Vincent Legat, *Méthodes numériques*, cours 7 : équations différentielles, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/epl1104/annotated-2526-slides/epl1104-cours7-2526.pdf) : méthode d'Euler et taille de l'erreur.
- [NIST, *Use Case Scenarios for Digital Twin Implementation Based on ISO 23247*, AMS 400-2 (en anglais)](https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.400-2.pdf) : définition d'un jumeau numérique.
- [Ministère de l'Éducation nationale, *Programmes de spécialité de première STI2D*, BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) : modélisation et simulation en première STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [CAO et maquettage numérique (2de)](../technologie-seconde/05-cao-maquettage-numerique.md) · [chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md)
- [Cours — méthode d'Euler, simulation numérique (recherche YouTube)](https://www.youtube.com/results?search_query=m%C3%A9thode+d%27Euler+simulation+num%C3%A9rique+cours)
- [Cours — jumeau numérique, digital twin industriel (recherche YouTube)](https://www.youtube.com/results?search_query=jumeau+num%C3%A9rique+digital+twin+industrie+cours)
