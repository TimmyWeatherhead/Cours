---
id: Timmy-PHY-1RE-MLOI-001
titre: Mouvement : vecteurs, lois de Newton, chute libre
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, mouvement, référentiel, vecteur vitesse, accélération, lois de Newton, chute libre, gravitation]
ordre: 5
resume: Dans un référentiel, le mouvement d'un point M se décrit par son vecteur position OM, sa vitesse v = dOM/dt et son accélération a = dv/dt. Les lois de Newton relient les forces à l'accélération : somme des forces = m a. En chute libre, a = g : la vitesse croît linéairement (v = g t) et l'altitude suit une parabole (z = h − ½ g t²) ; la durée de chute depuis h vaut t = √(2h/g).
---

> **Fil rouge 3 (mouvement et interactions) et 2 (constitution et transformations)** · **Vient de** : [mouvement, référentiels et vitesse (2de)](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md) · [forces, inertie, gravitation (2de)](../physique-chimie-seconde/08-forces-inertie-gravitation.md) · **Sert à** : [travail, énergies et conservation (1re)](06-energie-travail-conservation.md) · [ondes et signaux (1re)](07-ondes-signaux-spectres.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Mouvement et interactions » : vecteur variation de vitesse, lien entre cette variation et la somme des forces, rôle de la masse

> **Au-delà du programme** · en première, on écrit la relation approchée $m\,\dfrac{\Delta \vec{v}}{\Delta t} = \sum \vec{F}$ entre deux instants voisins. Les dérivées, le vecteur accélération et les équations horaires de la chute libre sont au programme de terminale.

**À la fin de ce cours, vous saurez :**

- calculer un poids (exercice 1) ;
- trouver la durée et la vitesse d'une chute libre (exercices 2 et 3) ;
- étudier un lancer vertical (exercice 4) ;
- calculer une distance de freinage (exercice 5) ;
- relier forces et accélération, puis vérifier un amortisseur (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Décrire un mouvement : position, vitesse, accélération

Pour décrire le mouvement d'un point M (par exemple le centre d'une caisse sur le convoyeur), on choisit un **référentiel** (sol de l'atelier, ou cabine du robot) muni d'un repère. La **position** est le vecteur $\overrightarrow{OM}$ ; la **vitesse** est sa dérivée :

$$\vec{v} = \frac{d\,\overrightarrow{OM}}{dt} \qquad \text{et} \qquad \vec{a} = \frac{d\,\vec{v}}{dt}$$

- $\vec{v}$ dit où va le point et à quelle allure (m/s) ;
- $\vec{a}$ dit comment la vitesse change (m/s²) : accélération, freinage, virage.

::: facile
La vitesse dit comment la position change.
L'accélération dit comment la vitesse change.
La vitesse se mesure en m/s.
L'accélération se mesure en m/s².
:::

## Les lois de Newton relient forces et mouvement

- **Première loi (principe d'inertie).** Si la somme des forces est nulle, le mouvement est rectiligne uniforme (vitesse constante).
- **Deuxième loi (principe fondamental de la dynamique, PFD).** Dans un référentiel galiléen :

$$\sum \vec{F} = m\,\vec{a}$$

- **Troisième loi (action-réaction).** Si A exerce sur B une force $\vec{F}_{A/B}$, alors B exerce sur A la force opposée : $\vec{F}_{B/A} = -\vec{F}_{A/B}$.

![1. Inertie : somme des forces nulle, vitesse constante. 2. PFD : somme F = m a. 3. Action-réaction : F(A/B) = −F(B/A). Exemple : caisse de 20 kg, poids P = 196 N compensé par le convoyeur](img/05-newton.svg)

::: facile
La vitesse dit où va la caisse.
L'accélération dit si elle accélère ou freine.
Sans force, elle avance tout droit.
La somme des forces donne l'accélération.
Action et réaction sont opposées.
:::

## La chute libre : seule la pesanteur agit

Quand on lâche une caisse (la ventouse du robot s'ouvre), seul son poids $\vec{P} = m\vec{g}$ agit (on néglige les frottements de l'air). L'axe $Oz$ étant vertical vers le haut, le PFD donne :

$$a_z = -g \qquad \text{donc} \qquad v_z(t) = v_{0z} - g\,t \qquad \text{et} \qquad z(t) = z_0 + v_{0z}\,t - \frac{1}{2}g\,t^2$$

Pour un lâcher sans vitesse initiale depuis la hauteur $h$ : $v_z(t) = -gt$ (la vitesse croît linéairement) et $z(t) = h - \frac{1}{2}g t^2$ (parabole). La caisse touche le sol ($z = 0$) au bout de :

$$t = \sqrt{\frac{2h}{g}} \qquad \text{avec une vitesse} \qquad v = g\,t = \sqrt{2gh}$$

::: facile
En chute libre, seul le poids agit.
La vitesse augmente de 9,81 m/s chaque seconde.
La masse n'a aucun effet sur la durée.
Depuis 2 m, la chute dure 0,64 s.
:::

> **À retenir** : dans un référentiel galiléen, $\sum\vec{F} = m\vec{a}$ ; en chute libre, $a = g$, $v = gt$ et $t_{chute} = \sqrt{2h/g}$.

# Les formules

## Le vecteur vitesse et le vecteur accélération

$$\vec{v} = \frac{d\,\overrightarrow{OM}}{dt} \qquad \vec{a} = \frac{d\,\vec{v}}{dt}$$

**Ce que cela représente.**

- **Données.** La trajectoire $M(t)$ dans un référentiel.
- **Résultat.** $\vec{v}$ tangent à la trajectoire, de norme la vitesse $v$ (m/s) ; $\vec{a}$ donne le changement de vitesse.
- **Interprétation.** En ligne droite à vitesse constante, $\vec{v}$ est constant et $\vec{a} = \vec{0}$ (inertie).
- **Unités.** m/s et m/s² ✓.

## Le principe fondamental de la dynamique

$$\sum \vec{F} = m\,\vec{a}$$

**Ce que cela représente.**

- **Données.** Les forces $\vec{F}_i$ appliquées à un objet de masse $m$.
- **Résultat.** Leur somme vectorielle égale $m\vec{a}$.
- **Interprétation.** Pour une caisse de 20 kg en équilibre sur le convoyeur : $\vec{P} + \vec{R} = \vec{0}$, donc $R = P = mg = 20 \times 9{,}81 = 196$ N.

::: demonstration Le PFD appliqué à la chute libre
**Données.** Un objet de masse $m$ lâché sans vitesse initiale, soumis à son seul poids $\vec{P} = m\vec{g}$ ; axe $Oz$ vertical vers le haut, $g = 9{,}81\ \text{m/s}^2$.

**On cherche.** $\vec{a}$, $v_z(t)$ et $z(t)$.

**Raisonnement.** Démonstration directe : on applique le PFD, puis on intègre deux fois.
**Étape 1, accélération.** $\sum\vec{F} = \vec{P} = m\vec{g}$ et $\vec{g} = -g\,\vec{u_z}$, donc $m\vec{a} = -mg\,\vec{u_z}$, d'où $\vec{a} = -g\,\vec{u_z}$ : $a_z = -g$.

:::: calcul Intégration du mouvement de chute libre
- [4] $a_z = \dfrac{dv_z}{dt} = -g$, donc $v_z(t) = v_z(0) - g\,t$.
- [3] Lâcher sans vitesse initiale : $v_z(0) = 0$, donc $v_z(t) = -g\,t$.
- [2] $v_z = \dfrac{dz}{dt}$, donc $z(t) = z(0) - \dfrac{1}{2}g\,t^2$.
- [1] Avec $z(0) = h$ : $z(t) = h - \dfrac{1}{2}g\,t^2$.
::::

**Étape 2, durée de chute.** Le sol est à $z = 0$ : $0 = h - \frac{1}{2}g t^2$, donc $t = \sqrt{2h/g}$.

**Conclusion.** $a_z = -g$, $v_z(t) = -gt$, $z(t) = h - \frac{1}{2}g t^2$, et la durée de chute vaut $t = \sqrt{2h/g}$ (vitesse d'arrivée $v = \sqrt{2gh}$).

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)
:::

## La chute libre : durée et vitesse d'arrivée

$$t = \sqrt{\frac{2h}{g}} \qquad v = \sqrt{2gh}$$

**Ce que cela représente.**

- **Données.** La hauteur de chute $h$ (m) et $g = 9{,}81\ \text{m/s}^2$.
- **Résultat.** $t$ en s, $v$ en m/s.
- **Interprétation.** Depuis $h = 2{,}0$ m : $t = \sqrt{4{,}0/9{,}81} = 0{,}64$ s et $v = \sqrt{39{,}24} = 6{,}26$ m/s.
- **Unités.** $\sqrt{\text{m}/(\text{m/s}^2)} = \text{s}$ ✓ ; $\sqrt{\text{m}^2/\text{s}^2} = \text{m/s}$ ✓.

## Le poids

$$\vec{P} = m\,\vec{g} \qquad P = m\,g$$

**Ce que cela représente.**

- **Données.** La masse $m$ (kg) et l'intensité de la pesanteur $g = 9{,}81\ \text{N/kg}$ (m/s²).
- **Résultat.** $P$ en newtons (N) ; $\vec{P}$ vertical, vers le bas.
- **Interprétation.** Une caisse de 20 kg pèse $P = 196$ N : c'est la force que le convoyeur doit compenser pour la porter.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\overrightarrow{OM}$ | vecteur position (m) | position de la caisse sur le convoyeur |
| $\vec{v}$ | vecteur vitesse (m/s) | 1,2 m/min = 0,020 m/s du convoyeur |
| $\vec{a}$ | vecteur accélération (m/s²) | −g en chute libre |
| $m$ | masse (kg) | 20 kg |
| $\vec{P}$ | poids (N) | 196 N |
| $g$ | intensité de la pesanteur | 9,81 N/kg |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Unités dérivées utiles ici : le **newton** $1\,\text{N} = 1\,\text{kg·m·s}^{-2}$, le **pascal** $1\,\text{Pa} = 1\,\text{N/m}^2$, et les unités de cinématique m/s et m/s².

**Exemple — le convoyeur de la cellule de palettisation avance à 1,2 m/min.** On convertit **avant** de calculer : $1{,}2\,\text{m/min} = 1{,}2/60 = 0{,}020\,\text{m/s}$. Un carton parcourt $d = 2{,}0\,\text{m}$ : durée $\Delta t = d/v = 2{,}0/0{,}020 = 100\,\text{s}$. **Vérification** en unités usuelles : $2{,}0\,\text{m}/(1{,}2\,\text{m/min}) = 1{,}67\ \text{min}$ et $1{,}67 \times 60 = 100\,\text{s}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\vec{v} = d\overrightarrow{OM}/dt$ ; $\vec{a} = d\vec{v}/dt$ | position en m, $t$ en s | $\text{m}/\text{s}$ ; $(\text{m/s})/\text{s} = \text{m/s}^2$ ✓ |
| $\sum \vec{F} = m\,\vec{a}$ | $F$ en N, $m$ en kg, $a$ en m/s² | $\text{kg} \times \text{m·s}^{-2} = \text{N}$ ✓ |
| $t = \sqrt{2h/g}$ ; $v = \sqrt{2gh}$ | $h$ en m, $g$ en m/s² | $\sqrt{\text{m}/(\text{m/s}^2)} = \text{s}$ ; $\sqrt{(\text{m/s}^2)\cdot\text{m}} = \text{m/s}$ ✓ |
| $\vec{P} = m\,\vec{g}$ ; $P = m\,g$ | $m$ en kg, $g$ en N/kg (= m/s²) | $\text{kg} \times \text{N/kg} = \text{N}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $v = d/\Delta t$ exige $d$ en mètres et $\Delta t$ en secondes pour un résultat en m/s. Une vitesse arrivée en m/min ou km/h se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : mouvement<br/>v = d/t"] --> B["1re : vecteurs v et a<br/>lois de Newton"]
    C["2de : forces, poids<br/>P = m g"] --> B
    B --> D["Chute libre<br/>t = √(2h/g)"]
    B --> E["ch6 : travail du poids<br/>W = m g h"]
    E --> F["ch7 : ondes<br/>v = λ f"]
```

En seconde, vous avez décrit un mouvement uniforme par $v = d/t$ et étudié les forces et le poids ([cours de 2de](../physique-chimie-seconde/08-forces-inertie-gravitation.md)). Ce chapitre passe aux **vecteurs** : la vitesse et l'accélération ont une direction et un sens, et les lois de Newton deviennent vectorielles.

Ce cours sert au [chapitre 06](06-energie-travail-conservation.md) : le travail du poids fait varier l'énergie cinétique de la caisse en chute, et au [chapitre 07](07-ondes-signaux-spectres.md). Une onde avance à vitesse constante, comme un mobile en mouvement rectiligne uniforme.

# Exemple travaillé

**Le robot à ventouses de la cellule de palettisation lâche une caisse de m = 20 kg depuis une hauteur h = 2,0 m au-dessus du convoyeur.** Calculer la durée de la chute et la vitesse d'arrivée de la caisse. ($g = 9{,}81\ \text{m/s}^2$)

**Étape 1, le modèle.** On néglige les frottements de l'air : la caisse est en **chute libre**, avec $a_z = -g$ et $v_z(0) = 0$.

**Étape 2, la durée de chute.**

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times 2{,}0}{9{,}81}} = \sqrt{0{,}4077} = 0{,}6385 \approx 0{,}64\ \text{s}$$

**Étape 3, la vitesse d'arrivée.**

$$v = g\,t = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 2{,}0} = \sqrt{39{,}24} = 6{,}26\ \text{m/s}$$

**Étape 4, vérification par l'énergie.** L'énergie cinétique acquise vaut $E_c = \frac{1}{2}m v^2 = \frac{1}{2} \times 20 \times 39{,}24 = 392$ J, égale au travail du poids $mgh = 20 \times 9{,}81 \times 2{,}0 = 392$ J ✓ (conservation de l'énergie, chapitre 06).

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

g, h, m = 9.81, 2.0, 20.0
t = math.sqrt(2 * h / g)
v = math.sqrt(2 * g * h)
Ec = 0.5 * m * v * v
print("t = sqrt(2h/g) =", fr(t, 4), "s  (0,64 s)")
print("v = sqrt(2gh) =", fr(v, 2), "m/s  (6,26 m/s)")
print("Ec = 1/2 m v2 =", fr(Ec, 1), "J  = m g h =", fr(m * g * h, 1), "J")
```

![1. Chute libre depuis h = 2,0 m : v(t) = g t, droite de pente 9,81 m/s² ; à t = 0,64 s, v = 6,26 m/s. 2. z(t) = h − ½ g t², parabole ; le sol z = 0 est atteint à t = 0,64 s](img/05-chute-v-t.svg)

**Sur le graphe.**

- **Panneau 1.** $v(t) = gt$ est une droite de pente $g = 9{,}81\ \text{m/s}^2$ ; le point marqué se lit à $t = 0{,}64$ s et $v = 6{,}26$ m/s ✓ (étapes 2-3).
- **Panneau 2.** $z(t) = h - \frac{1}{2}gt^2$ est une parabole ; elle coupe le sol ($z = 0$) à $t = 0{,}64$ s ✓.
- **Interprétation.** La vitesse augmente linéairement pendant que l'altitude diminue en parabole : c'est la signature de la chute libre.

# Pièges classiques

> **Piège classique** : oublier que la vitesse d'arrivée dépend de la hauteur, pas de la masse. $v = \sqrt{2gh}$ ne contient pas $m$ : une caisse de 20 kg et une de 2 kg tombant de 2,0 m arrivent à la même vitesse (sans frottements). **Détection** : dans $t = \sqrt{2h/g}$ et $v = \sqrt{2gh}$, aucune masse n'apparaît.

> **Piège n°2** : confondre vitesse et accélération en chute libre. L'accélération vaut $g = 9{,}81\ \text{m/s}^2$ **constante** ; c'est la vitesse qui augmente ($v = gt$). Dire « la vitesse vaut 9,81 » est faux. **Détection** : $g$ est une accélération (m/s²), $v$ une vitesse (m/s).

> **Piège n°3** : appliquer le PFD sans le poids, ou avec un mauvais signe. En chute libre verticale, $m a_z = -mg$ (le poids est vers le bas, l'axe vers le haut) : $a_z = -g$, pas $+g$. Avec le mauvais signe, la caisse « monterait » en accélérant. **Détection** : projeter le PFD sur l'axe $Oz$ et écrire le signe de chaque force.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Poids d'une caisse

**Difficulté : 1/5**

Une caisse a une masse $m = 20$ kg. Calculer la valeur de son poids $P$. ($g = 9{,}81\ \text{N/kg}$)

**Solution**

$$P = m\,g = 20 \times 9{,}81 = 196{,}2 \approx 196\ \text{N}$$

Le poids est vertical, vers le bas.

::: demonstration
**Données.** $m = 20$ kg ; $g = 9{,}81$ N/kg.

**On cherche.** $P$.

**Raisonnement.** Démonstration directe : par définition du poids, $P = mg$.

**Conclusion.** $P = 196$ N. Unités : kg × N/kg = N ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, g = 20.0, 9.81
print("P = m g =", fr(m * g, 1), "N  (196 N)")
```

## Exercice 2 — Durée d'une chute libre

**Difficulté : 2/5**

Un outil tombe d'une étagère à $h = 1{,}25$ m. Au bout de combien de temps touche-t-il le sol ?

**Solution**

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times 1{,}25}{9{,}81}} = \sqrt{0{,}2548} = 0{,}505 \approx 0{,}51\ \text{s}$$

::: demonstration
**Données.** $h = 1{,}25$ m ; $g = 9{,}81$ m/s².

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : en chute libre, $z = h - \frac{1}{2}gt^2$ ; au sol $z = 0$, donc $t = \sqrt{2h/g}$.

**Conclusion.** $t = 0{,}51$ s.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

h, g = 1.25, 9.81
t = math.sqrt(2 * h / g)
print("t = sqrt(2h/g) =", fr(t, 3), "s  (0,51 s)")
```

## Exercice 3 — Vitesse d'arrivée et énergie cinétique

**Difficulté : 3/5**

La caisse de l'exemple ($m = 20$ kg, $h = 2{,}0$ m) touche le convoyeur. Calculer sa vitesse d'arrivée $v$ et son énergie cinétique $E_c = \frac{1}{2}m v^2$. Vérifier que $E_c = mgh$.

**Solution**

$$v = \sqrt{2gh} = \sqrt{39{,}24} = 6{,}26\ \text{m/s} \qquad E_c = \frac{1}{2} \times 20 \times 6{,}26^2 = 392\ \text{J}$$

Vérification : $mgh = 20 \times 9{,}81 \times 2{,}0 = 392$ J $= E_c$ ✓.

::: demonstration
**Données.** $m = 20$ kg ; $h = 2{,}0$ m ; $g = 9{,}81$ m/s².

**On cherche.** $v$ et $E_c$.

**Raisonnement.** Démonstration directe : $v = \sqrt{2gh}$ puis $E_c = \frac{1}{2}mv^2 = mgh$.

**Conclusion.** $v = 6{,}26$ m/s ; $E_c = 392$ J = $mgh$ ✓. Unités : m/s, J ✓.
:::

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, h, g = 20.0, 2.0, 9.81
v = math.sqrt(2 * g * h)
Ec = 0.5 * m * v * v
print("v = sqrt(2gh) =", fr(v, 2), "m/s")
print("Ec = 1/2 m v2 =", fr(Ec, 1), "J  = m g h =", fr(m * g * h, 1), "J")
```

## Exercice 4 — Lancer vertical vers le haut

**Difficulté : 3/5**

On lance un outil vers le haut depuis $z_0 = 2{,}0$ m avec $v_{0z} = 3{,}0$ m/s.

1. À quel instant atteint-il son altitude maximale ? Quelle est cette altitude ?
2. À quel instant retombe-t-il au sol ($z = 0$) ?

**Solution**

1. Au sommet, $v_z = 0$ : $0 = v_{0z} - g t_s$, donc $t_s = v_{0z}/g = 3{,}0/9{,}81 = 0{,}306$ s. Alors $z_{max} = z_0 + v_{0z} t_s - \frac{1}{2}g t_s^2 = 2{,}0 + 3{,}0 \times 0{,}306 - 4{,}905 \times 0{,}0935 = 2{,}46$ m.
2. Au sol : $0 = 2{,}0 + 3{,}0\,t - 4{,}905\,t^2$. Le trinôme $4{,}905t^2 - 3{,}0t - 2{,}0 = 0$ a pour racine positive $t = \dfrac{3{,}0 + \sqrt{9{,}0 + 39{,}24}}{9{,}81} = \dfrac{3{,}0 + 6{,}95}{9{,}81} = 1{,}01$ s.

::: demonstration
**Données.** $z_0 = 2{,}0$ m ; $v_{0z} = 3{,}0$ m/s ; $g = 9{,}81$ m/s².

**On cherche.** $t_s$, $z_{max}$, et l'instant d'arrivée au sol.

**Raisonnement.** Démonstration directe : $v_z = v_{0z} - gt$, $z = z_0 + v_{0z}t - \frac{1}{2}gt^2$ ; sommet à $v_z = 0$, sol à $z = 0$.

**Conclusion.** $t_s = 0{,}306$ s ; $z_{max} = 2{,}46$ m ; arrivée au sol à $t = 1{,}01$ s.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

g, z0, v0 = 9.81, 2.0, 3.0
ts = v0 / g
zmax = z0 + v0 * ts - 0.5 * g * ts * ts
# racine positive de 0.5 g t^2 - v0 t - z0 = 0
t_sol = (v0 + math.sqrt(v0 * v0 + 2 * g * z0)) / g
print("sommet : t = v0/g =", fr(ts, 3), "s ;  zmax =", fr(zmax, 2), "m")
print("sol : t =", fr(t_sol, 3), "s  (1,01 s)")
```

## Exercice 5 — Freinage d'une caisse sur le convoyeur

**Difficulté : 4/5**

Une caisse arrive sur le convoyeur à $v_0 = 2{,}0$ m/s et freine avec une accélération constante $a = -4{,}0$ m/s². Calculer la distance d'arrêt $d$ et la durée du freinage.

**Solution**

En mouvement rectiligne uniforme accéléré : $v(t) = v_0 + at$. L'arrêt a lieu quand $v = 0$ : $t_f = v_0/|a| = 2{,}0/4{,}0 = 0{,}5$ s. La distance vaut :

$$d = v_0 t_f + \frac{1}{2}a t_f^2 = 2{,}0 \times 0{,}5 - \frac{1}{2} \times 4{,}0 \times 0{,}25 = 1{,}0 - 0{,}5 = 0{,}50\ \text{m}$$

(ou $d = v_0^2/(2|a|) = 4{,}0/8{,}0 = 0{,}50$ m ✓).

::: demonstration
**Données.** $v_0 = 2{,}0$ m/s ; $a = -4{,}0$ m/s².

**On cherche.** $d$ et $t_f$.

**Raisonnement.** Démonstration directe : $v = v_0 + at$ ; à l'arrêt $v = 0$ ; $d = v_0 t_f + \frac{1}{2}a t_f^2$.

**Conclusion.** $t_f = 0{,}5$ s ; $d = 0{,}50$ m. Unités : s, m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

v0, a = 2.0, -4.0
tf = -v0 / a
d = v0 * tf + 0.5 * a * tf * tf
print("t_f = v0/|a| =", fr(tf, 2), "s ;  d = v0.tf + 1/2 a tf2 =", fr(d, 2),
      "m")
print("verif : d = v0^2/(2|a|) =", fr(v0 * v0 / (2 * abs(a)), 2), "m")
```

## Exercice 6 — PFD sur une caisse tirée

**Difficulté : 4/5**

Le robot tire horizontalement une caisse de $m = 20$ kg avec une force $F = 50$ N. Les frottements valent $f = 30$ N (opposés au mouvement).

1. Calculer l'accélération $a$ de la caisse (PFD horizontal).
2. Au bout de 3,0 s (partant du repos), quelle est sa vitesse ?
3. Quelles sont les deux forces d'action-réaction entre le robot et la caisse ?

**Solution**

1. PFD horizontal : $F - f = m a$, donc $a = (50 - 30)/20 = 1{,}0$ m/s².
2. $v = a t = 1{,}0 \times 3{,}0 = 3{,}0$ m/s.
3. Le robot exerce sur la caisse $\vec{F}_{robot/caisse}$ (50 N vers l'avant) ; la caisse exerce sur le robot $\vec{F}_{caisse/robot} = -\vec{F}_{robot/caisse}$ (50 N vers l'arrière).

::: demonstration
**Données.** $m = 20$ kg ; $F = 50$ N ; $f = 30$ N.

**On cherche.** $a$, $v(3)$ et les actions-réactions.

**Raisonnement.** Démonstration directe : PFD selon l'axe du mouvement, $F - f = ma$ ; 3e loi pour les actions-réactions.

**Conclusion.** $a = 1{,}0$ m/s² ; $v(3{,}0\ \text{s}) = 3{,}0$ m/s ; $\vec{F}_{caisse/robot} = -\vec{F}_{robot/caisse}$. Unités : N/kg = m/s² ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, F, f = 20.0, 50.0, 30.0
a = (F - f) / m
v = a * 3.0
print("a = (F-f)/m =", fr(a, 2), "m/s2 ;  v(3 s) = a.t =", fr(v, 1), "m/s")
```

## Exercice 7 — Lâcher de caisse et arrêt amorti sur le convoyeur (exercice pivot : mécanique de la cellule)

**Difficulté : 5/5**

Dans la cellule de palettisation, le robot à ventouses peut lâcher accidentellement une caisse de $m = 20$ kg depuis $h = 2{,}0$ m. Un amortisseur placé sous la caisse l'arrête en s'écrasant sur $d = 0{,}50$ m.

![1. Le robot à ventouses au-dessus du convoyeur lâche une caisse de 20 kg à h = 2,0 m. 2. Les calculs : t = 0,64 s, v = 6,26 m/s, Ec = 392 J ; arrêt sur 0,50 m : a = 39,2 m/s², force du pare-chocs R = 981 N](img/05-pivot-robot.svg)

**Rappel.** Le poids vaut $P = mg$ et la chute libre donne $t = \sqrt{2h/g}$, $v = \sqrt{2gh}$ ([forces et gravitation, cours de 2de](../physique-chimie-seconde/08-forces-inertie-gravitation.md)) ; l'énergie cinétique vaut $E_c = \frac{1}{2}mv^2$ ([énergie, travail et puissance, cours de 2de](../physique-chimie-seconde/09-energie-travail-puissance.md)).

1. Calculer la durée de chute $t$ et la vitesse d'arrivée $v$ de la caisse.
2. Calculer l'énergie cinétique $E_c$ à l'arrivée. Quelle énergie l'amortisseur doit-il dissiper pendant qu'il s'écrase ?
3. L'arrêt se fait avec une décélération constante. Calculer sa valeur $a$, puis la force $R$ exercée par l'amortisseur. Ne pas oublier le poids.
4. Décision : l'amortisseur supporte 800 N. Convient-il ?

**Solution**

1. **Chute libre.**

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{4{,}0}{9{,}81}} = 0{,}64\ \text{s} \qquad v = \sqrt{2gh} = \sqrt{39{,}24} = 6{,}26\ \text{m/s}$$

2. **Énergie cinétique.**

$$E_c = \frac{1}{2}m v^2 = \frac{1}{2} \times 20 \times 39{,}24 = 392\ \text{J} = mgh \;✓$$

   Pendant l'arrêt, la caisse descend encore de 0,50 m : le poids fournit $20 \times 9{,}81 \times 0{,}50 = 98$ J de plus. L'amortisseur doit donc dissiper $392 + 98 = 490$ J.

3. **Arrêt sur d = 0,50 m.** Avec $v^2 = v_0^2 + 2a d$ et $v = 0$ à l'arrivée :

$$a = -\frac{v^2}{2d} = -\frac{39{,}24}{1{,}0} = -39{,}2\ \text{m/s}^2 $$

   La somme des forces vaut $m|a| = 20 \times 39{,}24 = 785$ N, vers le haut. Or cette somme est $R - P$, donc :

$$R = m|a| + mg = 785 + 196 = 981\ \text{N}$$

   Contrôle par l'énergie : $R \times d = 981 \times 0{,}50 = 490$ J ✓.

4. **Décision.** $981$ N $> 800$ N : **l'amortisseur ne convient pas**. En oubliant le poids, on aurait trouvé 785 N et accepté à tort. Pour rester sous 800 N, il faut $|a| \leq 800/20 - 9{,}81 = 30{,}2\ \text{m/s}^2$, soit une course $d \geq 39{,}24/(2 \times 30{,}2) = 0{,}65$ m.

::: demonstration
**Données.** $m = 20$ kg ; $h = 2{,}0$ m ; $d = 0{,}50$ m ; $g = 9{,}81$ m/s² ; amortisseur prévu pour 800 N.

**On cherche.** $t$, $v$, $E_c$, $a$, $R$, et la décision.

**Raisonnement.** Démonstration directe : chute libre ($t = \sqrt{2h/g}$, $v = \sqrt{2gh}$), énergie ($E_c = \frac{1}{2}mv^2$), arrêt uniforme ($v^2 = 2|a|d$), puis deuxième loi de Newton ($R - mg = m|a|$).
**Étape 1, chute.** $t = 0{,}6385$ s ≈ 0,64 s ; $v = 6{,}26$ m/s.
**Étape 2, énergie.** $E_c = 392$ J.
**Étape 3, arrêt.** $a = -39{,}2$ m/s² ; $R = 785 + 196 = 981$ N.
**Étape 4, décision.** 981 N > 800 N : l'amortisseur ne convient pas.

**Conclusion.** $t = 0{,}64$ s ; $v = 6{,}26$ m/s ; $E_c = 392$ J ; $R = 981$ N > 800 N, il faut une course d'au moins 0,65 m. Unités : s, m/s, J, m/s², N ✓.

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, h, d, g = 20.0, 2.0, 0.50, 9.81
t = math.sqrt(2 * h / g)
v = math.sqrt(2 * g * h)
Ec = 0.5 * m * v * v
a = v * v / (2 * d)
R = m * (a + g)
d_min = v * v / (2 * (800 / m - g))
print("t =", fr(t, 2), "s ;  v =", fr(v, 2), "m/s ;  Ec =", fr(Ec, 1), "J")
print("a = v2/(2d) =", fr(a, 1), "m/s2")
print("R = m(a + g) =", fr(R, 0), "N, limite 800 N")
print("Course minimale :", fr(d_min, 2), "m")
```

**Sur le schéma.**

- **Interprétation.** Le dessin montre la caisse à h = 2,0 m au-dessus du convoyeur. Les valeurs du panneau de calcul (t = 0,64 s, v = 6,26 m/s, Ec = 392 J, R = 981 N) sont celles du calcul. Le poids et la force R s'opposent : seule leur différence freine la caisse.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que dit la deuxième loi de Newton ?
2. La somme des forces est nulle. Quel est le mouvement ?
3. Deux caisses de 2 kg et 20 kg tombent de la même hauteur, sans frottement. Laquelle arrive en premier ?
4. Combien vaut l'accélération en chute libre ?
5. Une force de 20 N agit seule sur 20 kg. Quelle est l'accélération ?

**Solution**

1. La somme des forces vaut la masse multipliée par l'accélération. À revoir : [Les lois de Newton relient forces et mouvement](#les-lois-de-newton-relient-forces-et-mouvement).
2. L'objet reste au repos, ou va tout droit à vitesse constante. À revoir : [Les lois de Newton relient forces et mouvement](#les-lois-de-newton-relient-forces-et-mouvement).
3. Elles arrivent ensemble : la masse n'apparaît pas dans $t = \sqrt{2h/g}$. À revoir : [Pièges classiques](#pieges-classiques).
4. 9,81 m/s², vers le bas, pendant toute la chute. À revoir : [La chute libre : seule la pesanteur agit](#la-chute-libre-seule-la-pesanteur-agit).
5. $20/20 = 1{,}0\,\text{m/s}^2$. À revoir : [Exercice 6 — PFD sur une caisse tirée](#exercice-6-pfd-sur-une-caisse-tiree).

## L'essentiel

- Vecteurs cinématiques :
  - $\boldsymbol{\vec{v} = \dfrac{d\,\overrightarrow{OM}}{dt} \qquad \vec{a} = \dfrac{d\,\vec{v}}{dt}}$
- Lois de Newton : inertie, action-réaction, et le PFD :
  - $\boldsymbol{\sum \vec{F} = m\,\vec{a}}$
- Poids :
  - $\boldsymbol{P = m\,g \qquad g = 9{,}81\ \text{N/kg}}$
- Chute libre (axe Oz vers le haut) :
  - $\boldsymbol{a_z = -g \qquad v_z = -gt \qquad z = h - \dfrac{1}{2}g\,t^2}$
- Durée de chute et vitesse d'arrivée :
  - $\boldsymbol{t = \sqrt{\dfrac{2h}{g}} \qquad v = \sqrt{2gh}}$
- Image mentale : la parabole de la chute et la droite de la vitesse, coupées au sol à t = 0,64 s dans l'exemple.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Poids d'un objet | $P = mg$ | Exercice 1 |
| Durée d'une chute libre | $t = \sqrt{2h/g}$ | Exemple, exercice 2 |
| Vitesse d'arrivée en chute libre | $v = \sqrt{2gh}$ | Exemple, exercice 3 |
| Énergie cinétique | $E_c = \frac{1}{2}mv^2 = mgh$ en chute | Exercice 3 |
| Altitude en fonction du temps | $z = z_0 + v_{0z}t - \frac{1}{2}gt^2$ | Exercice 4 |
| Distance d'arrêt à accélération constante | $d = v_0^2/(2\lvert a \rvert )$ | Exercice 5 |
| Accélération par le PFD | $a = \sum F / m$ | Exercice 6 |
| Force d'arrêt d'un pare-chocs | $F = m v^2/(2d)$ | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : lien entre la variation de vitesse et la somme des forces.
- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : deuxième loi de Newton et mouvement dans un champ de pesanteur uniforme.
- [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) : énoncé des trois lois.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Trajectories » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/traj.html) : durée et vitesse en chute libre.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — lois de Newton et chute libre, cours de première](https://www.youtube.com/results?search_query=lois+de+Newton+chute+libre+PFD+cours+premi%C3%A8re)
- [YouTube — mouvement rectiligne uniformément varié, vitesse et position](https://www.youtube.com/results?search_query=mouvement+rectiligne+uniform%C3%A9ment+vari%C3%A9+v%3Dv0%2Bat)
- [Forces, inertie, gravitation — cours de 2de](../physique-chimie-seconde/08-forces-inertie-gravitation.md)
- [Mouvement, référentiels, vitesse — cours de 2de](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md)
