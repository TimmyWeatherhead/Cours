---
titre: Mouvement rectiligne uniformément accéléré et chute libre
niveau: intermediaire
classe: Première
tags: [premiere, accélération, mouvement uniformément accéléré, chute libre, deuxième loi de Newton, profil trapézoïdal]
ordre: 3
resume: Quand la variation de vitesse est la même à chaque seconde, le mouvement est uniformément accéléré. Trois relations donnent la vitesse et la position ; la chute libre en est le cas le plus simple, et le profil trapézoïdal des axes de machine en est l'application quotidienne à l'atelier.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md) (2nde) · outil maths : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (même classe) · **Sert à** : [mouvement dans le champ de pesanteur et sur un plan incliné](mouvement-parabolique-plan-incline.md) (Tle), [cinématique du point et du solide](cinematique-point-solide.md) (BUT)

# Ce que la notion représente

## Une vitesse qui varie régulièrement

En Seconde, on a vu que le vecteur vitesse d'un système peut varier, en valeur ou en direction. On s'intéresse ici au cas le plus simple : un système modélisé par un point se déplace **en ligne droite**, et sa vitesse augmente (ou diminue) **de la même quantité pendant chaque seconde**.

On appelle **accélération** la variation de vitesse par unité de temps :

$$a = \frac{\Delta v}{\Delta t}$$

Elle s'exprime en mètres par seconde par seconde, notés m/s². Une accélération de 5 m/s² signifie que la vitesse gagne 5 m/s à chaque seconde.

Lorsque $a$ garde la même valeur pendant tout le mouvement, celui-ci est dit **rectiligne uniformément accéléré**, ou **uniformément ralenti** si la vitesse diminue. En Terminale, l'accélération sera définie comme la dérivée de la vitesse par rapport au temps.

::: facile
La vitesse d'un objet change.
L'**accélération** dit de combien elle change en 1 seconde.
Elle se mesure en m/s².
Parfois, l'accélération reste la même.
On dit alors que le mouvement est **uniformément accéléré**.
:::

## Pourquoi l'accélération reste constante : la deuxième loi de Newton

La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), dans sa forme approchée vue en Première, relie la somme des forces à la variation du vecteur vitesse :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Si la somme des forces est **constante** et dirigée selon la trajectoire, la variation de vitesse par seconde est elle aussi constante : le mouvement est uniformément accéléré. C'est le cas d'un chariot de machine poussé par un moteur qui fournit un effort constant.

::: facile
La **2e loi de Newton** relie les forces et la vitesse.
Les forces restent les mêmes.
Alors la vitesse change de la même quantité chaque seconde.
L'accélération reste la même.
:::

## La chute libre

Un objet est en **chute libre** lorsqu'il n'est soumis qu'à son poids : les frottements de l'air sont négligeables devant le poids, ce qui est le cas pour un objet compact qui tombe de faible hauteur. La deuxième loi de Newton donne alors :

$$m \, \vec{g} \approx m \, \frac{\Delta \vec{v}}{\Delta t} \quad \Longrightarrow \quad a = g \approx 9{,}81 \text{ m/s}^2$$

La masse se simplifie : dans le vide, **tous les objets tombent avec la même accélération**, quelle que soit leur masse. Une vis et un carter lâchés ensemble touchent le sol en même temps, tant que l'air ne freine ni l'un ni l'autre.

::: facile
Un objet tombe.
Seul son poids agit sur lui.
C'est la **chute libre**.
Son accélération vaut environ 9,81 m/s².
Dans le vide, tous les objets tombent de la même façon.
:::

## Le profil trapézoïdal d'un axe de machine

Le déplacement d'un axe de machine à commande numérique se fait en trois phases : une accélération constante jusqu'à la vitesse de travail, un palier à vitesse constante, puis une décélération constante jusqu'à l'arrêt. Le graphe de la vitesse en fonction du temps a la forme d'un **trapèze**.

![Profil trapézoïdal d'un axe : la vitesse monte en 0,2 s jusqu'à 1 m/s, reste constante 0,3 s, puis redescend en 0,2 s ; la position décrit un arc de parabole, une droite, puis un arc de parabole jusqu'à 0,5 m](img/mru-trapeze.svg)

```mermaid
flowchart TB
    F["Somme des forces<br/>constante"] --> A["Accélération<br/>constante"]
    A --> V["v(t) : une droite"]
    A --> X["x(t) : une parabole"]
    V --> D["Distance = aire<br/>sous v(t)"]
    A --> C["Cas particulier :<br/>chute libre, a = g"]
```

> **À retenir** : un mouvement rectiligne est uniformément accéléré lorsque la vitesse varie de la même quantité à chaque seconde. Le graphe de la vitesse est une droite, celui de la position un arc de parabole. La chute libre en est un exemple, avec une accélération égale à g, la même pour tous les objets.

::: facile
Un axe de machine bouge en 3 phases.
1. Il accélère.
2. Il garde la même vitesse.
3. Il ralentit jusqu'à l'arrêt.
Le graphique de la vitesse a la forme d'un **trapèze**.
:::

# Les formules

## Les trois relations du mouvement uniformément accéléré

On oriente l'axe $(Ox)$ dans le sens du mouvement initial. À l'instant $t = 0$, le système est en $x_0$ avec la vitesse $v_0$.

$$v(t) = v_0 + a \, t$$

$$x(t) = x_0 + v_0 \, t + \frac{1}{2} \, a \, t^2$$

$$v^2 - v_0^2 = 2 \, a \, (x - x_0)$$

**Ce que cela représente.**

- **Données.** Une vitesse initiale $v_0$ et une accélération $a$ constante pendant une durée $t$.
- **Méthode.** La vitesse gagne $a$ chaque seconde : $v = v_0 + a \, t$. La distance est l'**aire sous la droite** $v(t)$ : rectangle $v_0 \, t$ plus triangle $a \, t^2 / 2$.
- **Résultat.** $x - x_0 = v_0 \, t + a \, t^2 / 2$ ; en éliminant $t$ entre $v(t)$ et $x(t)$ : $v^2 - v_0^2 = 2 \, a \, (x - x_0)$.
- **Interprétation.** La troisième relation sert quand l'énoncé donne une distance sans durée. On la retrouvera avec le théorème de l'énergie cinétique.

![Vitesse v(t) = 0,4 + 2 t pendant 1 s : l'aire sous la droite vaut 1,4 m, somme d'un rectangle de 0,4 m (terme v0 t) et d'un triangle de 1,0 m (terme a t² / 2)](img/mru-aire.svg)

On retrouve le lien de la [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md) vu en mathématiques : la vitesse est la dérivée de la position, et l'on vérifie que la dérivée de $x_0 + v_0 t + \frac{1}{2} a t^2$ est bien $v_0 + a t$.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | accélération, en m/s² | axe de machine : 5 m/s² |
| $v_0$ | vitesse à l'instant initial, en m/s | axe lancé à 1 m/s |
| $v(t)$ | vitesse à l'instant $t$, en m/s | vitesse de travail atteinte |
| $x(t)$ | position à l'instant $t$, en m | distance parcourue si $x_0 = 0$ |
| $g$ | intensité de la pesanteur, en m/s² | 9,81 m/s² en France |
| $\Delta x$ | distance parcourue, en m | distance d'arrêt d'urgence |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vitesse instantanée,<br/>vecteur vitesse (2nde)"] --> M["Mouvement<br/>uniformément accéléré (1ère)"]
    N["Deuxième loi<br/>de Newton (1ère)"] --> M
    D["Dérivée<br/>(maths, 1ère)"] --> M
    M --> P["Mouvement parabolique,<br/>plan incliné (Tle)"]
    M --> C["Cinématique<br/>(BUT)"]
```

En Seconde, on [estimait la vitesse instantanée](mouvement-vitesse-instantanee.md) et l'on repérait une variation du vecteur vitesse. Ici, cette variation est **régulière**, et trois relations suffisent à décrire tout le mouvement. La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md) explique pourquoi : une somme de forces constante produit une accélération constante.

En Terminale, on combinera deux mouvements selon deux axes perpendiculaires, l'un uniforme et l'autre uniformément accéléré, pour décrire le [mouvement parabolique](mouvement-parabolique-plan-incline.md) d'un projectile ou la glissade sur un plan incliné. Au BUT, la [cinématique](cinematique-point-solide.md) généralisera ces relations au solide et aux lois de mouvement des machines.

# Exemple travaillé

**Arrêt d'urgence d'un axe de machine.** Un axe se déplace à 1 m/s. Au signal d'arrêt d'urgence, il décélère à 5 m/s². Quelle distance parcourt-il avant de s'arrêter, et en combien de temps ? Cette distance fixe la zone de sécurité à prévoir autour de la machine.

**Étape 1, relever les données.** On oriente l'axe dans le sens du mouvement. La vitesse diminue, donc l'accélération est **négative** :

$$v_0 = 1 \text{ m/s} \qquad v = 0 \qquad a = -5 \text{ m/s}^2$$

**Étape 2, choisir la relation.** On cherche une distance, et la durée n'est pas donnée : on utilise la relation sans le temps.

$$v^2 - v_0^2 = 2 \, a \, \Delta x$$

**Étape 3, calculer la distance d'arrêt.**

$$0 - 1^2 = 2 \times (-5) \times \Delta x \quad \Longrightarrow \quad \Delta x = \frac{-1}{-10} = 0{,}1 \text{ m}$$

**Étape 4, calculer la durée.** D'après $v = v_0 + a \, t$ :

$$t = \frac{v - v_0}{a} = \frac{0 - 1}{-5} = 0{,}2 \text{ s}$$

**Étape 5, contrôler.** L'aire du triangle sous la courbe de vitesse redonne la distance :

$$\frac{1}{2} \times 0{,}2 \times 1 = 0{,}1 \text{ m}$$

L'axe s'arrête en 10 cm et en 0,2 s.

![Arrêt d'urgence : la vitesse passe de 1 m/s à 0 en 0,2 s, avec une pente de −5 m/s² ; l'aire du triangle sous la droite vaut 0,1 m, la distance d'arrêt](img/mru-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse décroît en ligne droite, de 1 m/s à 0, avec une pente de −5 m/s² : c'est la décélération constante.
- **Aire orange.** Le triangle sous la droite a une aire de 0,1 m.
- **Interprétation.** L'aire confirme, par une méthode indépendante, la distance d'arrêt obtenue avec la relation sans le temps.

# Pièges classiques

> **Piège classique** : oublier le signe de l'accélération. Quand l'axe $(Ox)$ est orienté dans le sens du mouvement, un freinage correspond à une accélération **négative**. Écrire $+5$ m/s² pour un freinage donne une vitesse qui augmente, ce que le calcul fait vite apparaître comme absurde.

> **Piège n°2** : confondre accélération et vitesse. Une accélération de 5 m/s² ne signifie pas que l'on va à 5 m/s, mais que la vitesse gagne 5 m/s **à chaque seconde**. Après 0,2 s de poussée, l'axe n'est qu'à 1 m/s.

> **Piège n°3** : appliquer la relation $d = v \times t$ de la [vitesse moyenne](mouvements-vitesse-moyenne.md) à un mouvement accéléré. Elle n'est valable qu'à vitesse constante. Pour un mouvement uniformément accéléré, on utilise les trois relations, ou l'aire sous la courbe de vitesse.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une pièce tombe de l'établi

Une pièce compacte de 200 g glisse du bord d'un établi haut de 0,80 m et tombe verticalement. On néglige les frottements de l'air ; on prend $g = 9{,}81$ m/s².

1. Justifier que le mouvement de la pièce est une chute libre, uniformément accélérée.
2. Calculer la vitesse de la pièce lorsqu'elle touche le sol.
3. Calculer la durée de la chute.
4. Une pièce de 2 kg tomberait-elle plus vite ?

**Solution**

1. La pièce n'est soumise qu'à son poids, force constante et verticale : c'est une chute libre. D'après la deuxième loi de Newton, son accélération est constante et vaut $g$.

2. On oriente l'axe vers le bas, avec $v_0 = 0$ et $\Delta x = 0{,}80$ m. La relation sans le temps donne :

   $$v = \sqrt{2 \, g \, \Delta x} = \sqrt{2 \times 9{,}81 \times 0{,}80} \approx 3{,}96 \text{ m/s}$$

3. D'après $v = g \, t$ :

   $$t = \frac{v}{g} = \frac{3{,}96}{9{,}81} \approx 0{,}40 \text{ s}$$

4. Non : la masse se simplifie dans la deuxième loi de Newton. Les deux pièces ont la même accélération $g$ et touchent le sol en même temps, à la même vitesse.

::: demonstration

**Données.** $v_0 = 0$ ; $\Delta x = 0{,}80$ m ; $g = 9{,}81$ m/s².

**Étape 1, accélération.** Seul le poids agit ; la deuxième loi de Newton donne :

$$m \, \vec{a} = m \, \vec{g}$$

On divise les deux membres par la masse $m$, non nulle :

$$\vec{a} = \vec{g} \quad \text{donc} \quad a = g$$

**Étape 2, vitesse au sol.** Relation sans le temps, avec $v_0 = 0$ :

$$v^2 - v_0^2 = 2 \, g \, \Delta x$$

On remplace $v_0$ par 0 :

$$v^2 = 2 \, g \, \Delta x$$

La vitesse est positive : on prend la racine carrée des deux membres.

$$v = \sqrt{2 \, g \, \Delta x}$$

Application numérique :

$$v = \sqrt{2 \times 9{,}81 \times 0{,}80} \approx 3{,}96 \text{ m/s}$$

**Étape 3, durée.** On part de l'expression de la vitesse, avec $v_0 = 0$ :

$$v = v_0 + g \, t = g \, t$$

On divise les deux membres par $g$ :

$$t = \frac{v}{g} = \frac{3{,}96}{9{,}81} \approx 0{,}404 \text{ s}$$

**Contrôle par la position.**

$$\Delta x = \frac{1}{2} \, g \, t^2 = \frac{1}{2} \times 9{,}81 \times 0{,}404^2 \approx 0{,}80 \text{ m}$$

**Conclusion.** $v \approx 3{,}96$ m/s et $t \approx 0{,}40$ s, quelle que soit la masse $m$, qui se simplifie.

:::

```python run
from math import sqrt
g, h = 9.81, 0.80
v = sqrt(2 * g * h)
t = v / g
print(f"vitesse au sol : {v:.2f} m/s ; durée : {t:.3f} s")
print(f"contrôle : x = g t² / 2 = {0.5 * g * t**2:.3f} m")
for k in range(5):
    tk = 0.1 * k
    print(f"t = {tk:.1f} s : x = {0.5 * g * tk**2:.3f} m ; v = {g * tk:.2f} m/s")
```

![Chute de la pièce : positions toutes les 0,1 s de plus en plus espacées ; la vitesse est une droite de pente 9,81 m/s² qui atteint 3,96 m/s à 0,40 s ; l'aire sous la droite vaut 0,8 m](img/mru-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** Les positions relevées toutes les 0,1 s sont de plus en plus espacées : la pièce parcourt chaque intervalle plus vite que le précédent.
- **À droite.** La vitesse croît en ligne droite, avec une pente $g$ ; l'aire orange entre 0 et 0,40 s vaut 0,8 m.
- **Interprétation.** L'aire sous la courbe de vitesse redonne la hauteur de l'établi : le calcul est cohérent.

## Exercice 2 — Une course trop courte pour un palier

Un axe doit parcourir 90 mm. Son accélération et sa décélération sont limitées à 3 m/s², et sa vitesse à 0,6 m/s. Le programmeur prévoit un profil trapézoïdal.

1. Calculer la distance nécessaire pour atteindre 0,6 m/s depuis l'arrêt.
2. La décélération étant symétrique, l'axe peut-il atteindre sa vitesse maximale et la garder sur un palier ?
3. Sinon, quelle vitesse maximale l'axe atteint-il réellement, et quelle est la durée du déplacement ?

**Solution**

1. Avec la relation sans le temps :

   $$\Delta x = \frac{v^2}{2 \, a} = \frac{0{,}6^2}{2 \times 3} = 0{,}06 \text{ m} = 60 \text{ mm}$$

2. Il faut 60 mm pour accélérer et autant pour s'arrêter, soit 120 mm, plus que les 90 mm disponibles. Il n'y a **pas de palier** : le profil est un triangle, l'axe accélère sur la moitié de la course puis freine aussitôt.

3. L'axe accélère sur 45 mm :

   $$v_{\max} = \sqrt{2 \times 3 \times 0{,}045} \approx 0{,}52 \text{ m/s}$$

   Chaque phase dure $0{,}52 / 3 \approx 0{,}173$ s ; le déplacement dure environ 0,35 s.

::: demonstration

**Données.** $v_0 = 0$ ; $v = 0{,}6$ m/s ; $a = 3$ m/s² ; course $L = 0{,}090$ m.

**Étape 1, distance d'accélération.** Relation sans le temps :

$$v^2 - v_0^2 = 2 \, a \, \Delta x$$

On remplace $v_0$ par 0 :

$$v^2 = 2 \, a \, \Delta x$$

On divise les deux membres par $2 \, a$ :

$$\Delta x = \frac{v^2}{2 \, a}$$

Application numérique :

$$\Delta x = \frac{0{,}6^2}{2 \times 3} = 0{,}06 \text{ m}$$

**Étape 2, comparaison.** Accélérer puis freiner demande $2 \, \Delta x = 0{,}12$ m, plus que $L = 0{,}090$ m : pas de palier.

**Étape 3, vitesse maximale.** L'axe accélère sur $L / 2$ :

$$v_{\max}^2 - 0 = 2 \, a \, \frac{L}{2}$$

Le 2 du numérateur et le 2 du dénominateur se simplifient :

$$v_{\max}^2 = a \, L$$

On prend la racine carrée des deux membres, la vitesse étant positive :

$$v_{\max} = \sqrt{a \, L}$$

Application numérique :

$$v_{\max} = \sqrt{3 \times 0{,}090} \approx 0{,}520 \text{ m/s}$$

**Étape 4, durée.** Pendant l'accélération, $v_{\max} = a \, t_1$ ; on divise par $a$ :

$$t_1 = \frac{v_{\max}}{a}$$

Le freinage dure autant que l'accélération :

$$t = 2 \, t_1 = 2 \times \frac{0{,}520}{3} \approx 0{,}35 \text{ s}$$

**Contrôle par l'aire du triangle.**

$$L = \frac{1}{2} \, t \, v_{\max} = \frac{1}{2} \times 0{,}346 \times 0{,}520 \approx 0{,}090 \text{ m}$$

**Conclusion.** Profil triangulaire : $v_{\max} \approx 0{,}52$ m/s et $t \approx 0{,}35$ s.

:::

```python run
from math import sqrt
a, vmax, course = 3, 0.6, 0.090
d_acc = vmax**2 / (2 * a)
print(f"distance pour atteindre 0,6 m/s : {d_acc * 1000:.0f} mm ; accélérer puis freiner : {2 * d_acc * 1000:.0f} mm")
if 2 * d_acc > course:
    v = sqrt(2 * a * course / 2)
    t = 2 * v / a
    print(f"pas de palier : v max réelle = {v:.3f} m/s ; durée = {t:.3f} s")
    print(f"contrôle, aire du triangle : {0.5 * t * v * 1000:.1f} mm")
```

![Course de 90 mm : le trapèze prévu exigerait 120 mm ; le profil réel est un triangle qui culmine à 0,52 m/s à 0,17 s et s'arrête à 0,35 s, d'aire 90 mm](img/mru-graphe-ex2.svg)

**Sur le graphe.**

- **Trapèze gris.** C'est le profil prévu : il monterait jusqu'à la vitesse maximale, en rouge, mais son aire dépasserait la course.
- **Triangle bleu.** C'est le profil réel : il culmine à 0,52 m/s, et son aire orange vaut exactement 90 mm.
- **Interprétation.** Sur une course trop courte, l'axe n'atteint jamais sa vitesse maximale : il accélère puis freine aussitôt.

## Exercice 3 — Le déplacement d'un axe de machine (exercice pivot : usinage)

L'axe X d'une machine à commande numérique déplace un chariot qui, avec sa pièce, a une masse de 40 kg. Pour une course de 300 mm, le constructeur impose une accélération et une décélération de 5 m/s² et une vitesse de travail de 1 m/s. On néglige les frottements.

![Axe X d'une machine à commande numérique : le moteur entraîne une vis à billes qui déplace le chariot de 40 kg portant la pièce sur une course de 300 mm, avec a ≤ 5 m/s² et v ≤ 1 m/s](img/mru-montage.svg)

1. Calculer la durée et la distance de la phase d'accélération.
2. En déduire la distance parcourue pendant le palier à 1 m/s, puis sa durée.
3. Calculer la durée totale du déplacement.
4. Calculer la valeur de la force motrice que la vis à billes exerce sur le chariot pendant la phase d'accélération, puis pendant le palier.

**Solution**

1. La durée de l'accélération est $t_1 = 1 / 5 = 0{,}2$ s, et la distance parcourue vaut :

   $$d_1 = \frac{1}{2} \times 5 \times 0{,}2^2 = 0{,}1 \text{ m} = 100 \text{ mm}$$

2. La décélération, symétrique, consomme aussi 100 mm. Il reste $300 - 100 - 100 = 100$ mm pour le palier, parcourus à 1 m/s en 0,1 s.

3. La durée totale vaut $0{,}2 + 0{,}1 + 0{,}2 = 0{,}5$ s.

4. Pendant l'accélération, d'après la deuxième loi de Newton, $F = m \, a = 40 \times 5 = 200$ N. Pendant le palier, la vitesse est constante et les frottements sont négligés : d'après le principe d'inertie, la force motrice est nulle. Pendant la décélération, la vis retient le chariot avec une force de 200 N dirigée vers l'arrière.

::: demonstration

**Données.** $m = 40$ kg ; $L = 0{,}3$ m ; $a = 5$ m/s² ; $v = 1$ m/s ; frottements négligés.

**Étape 1, phase d'accélération.** Avec $v_0 = 0$, la vitesse vaut $v = a \, t_1$ en fin de phase ; on divise par $a$ :

$$t_1 = \frac{v}{a}$$

On reporte dans l'expression de la position :

$$d_1 = \frac{1}{2} \, a \, t_1^2 = \frac{1}{2} \, a \, \frac{v^2}{a^2}$$

On simplifie par $a$ :

$$d_1 = \frac{v^2}{2 \, a}$$

Application numérique :

$$t_1 = \frac{1}{5} = 0{,}2 \text{ s} \qquad d_1 = \frac{1^2}{2 \times 5} = 0{,}1 \text{ m}$$

**Étape 2, palier.** La décélération est symétrique de l'accélération :

$$d_2 = L - 2 \, d_1$$

Le palier est parcouru à vitesse constante, $d_2 = v \, t_2$ ; on divise par $v$ :

$$t_2 = \frac{d_2}{v}$$

Application numérique :

$$d_2 = 0{,}3 - 2 \times 0{,}1 = 0{,}1 \text{ m} \qquad t_2 = \frac{0{,}1}{1} = 0{,}1 \text{ s}$$

**Étape 3, durée totale.**

$$t = 2 \, t_1 + t_2 = 2 \times 0{,}2 + 0{,}1 = 0{,}5 \text{ s}$$

**Étape 4, force motrice.** Deuxième loi de Newton sur l'axe du mouvement :

$$F = m \, a = 40 \times 5 = 200 \text{ N}$$

**Conclusion.** $t = 0{,}5$ s ; $F = 200$ N pendant l'accélération, $F = 0$ pendant le palier.

:::

```python run
m, a, v, course = 40, 5, 1.0, 0.300
t1 = v / a
d1 = 0.5 * a * t1**2
d2 = course - 2 * d1
t2 = d2 / v
print(f"accélération : {t1:.2f} s sur {d1 * 1000:.0f} mm")
print(f"palier : {t2:.2f} s sur {d2 * 1000:.0f} mm")
print(f"durée totale : {2 * t1 + t2:.2f} s")
print(f"force motrice : {m * a:.0f} N à l'accélération, 0 N au palier, {-m * a:.0f} N au freinage")
```

![Profil de la course de 300 mm : 0,2 s d'accélération sur 100 mm avec une force de 200 N, 0,1 s de palier sur 100 mm sans force, 0,2 s de décélération sur 100 mm avec −200 N ; la position atteint 0,3 m à 0,5 s](img/mru-graphe-ex3.svg)

**Sur le graphe.**

- **En haut.** Les trois aires colorées sous le trapèze de vitesse valent chacune 100 mm.
- **En bas.** La position décrit un arc de parabole, une droite au palier, puis un arc qui s'aplatit jusqu'à 0,3 m.
- **Forces.** Le moteur ne pousse ou ne retient le chariot que pendant les phases où la vitesse varie.
- **Interprétation.** L'accélération et la décélération consomment à elles deux les deux tiers de la course.

# Ce qu'il faut retenir

- L'accélération est la variation de vitesse par unité de temps ; elle est constante dans un mouvement uniformément accéléré.
  - $\boldsymbol{a = \dfrac{\Delta v}{\Delta t}}$
- La vitesse varie en ligne droite, la position suit un arc de parabole.
  - $\boldsymbol{v(t) = v_0 + a \, t}$
  - $\boldsymbol{x(t) = x_0 + v_0 \, t + \tfrac{1}{2} \, a \, t^2}$
- Quand la durée n'est pas connue, on relie directement vitesse et distance.
  - $\boldsymbol{v^2 - v_0^2 = 2 \, a \, (x - x_0)}$
- En chute libre, l'accélération est la même pour tous les objets, quelle que soit leur masse.
  - $\boldsymbol{a = g \approx 9{,}81 \text{ m/s}^2}$
- La distance parcourue est l'aire sous la courbe de la vitesse ; pour un axe de machine, c'est l'aire du trapèze.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse après une durée | $v = v_0 + a \, t$ | Les formules |
| Calculer une distance après une durée | $x = x_0 + v_0 t + \frac{1}{2} a t^2$ | Les formules |
| Relier vitesse et distance sans la durée | $v^2 - v_0^2 = 2 \, a \, \Delta x$ | Exemple travaillé |
| Calculer une distance d'arrêt | $\Delta x = v_0^2 / (2 \lvert a \rvert)$ | Exemple travaillé |
| Étudier une chute libre | $a = g$, $v = \sqrt{2 g h}$ | Exercice 1 |
| Savoir si un palier existe | comparer $2 \times v^2 / (2a)$ à la course | Exercice 2 |
| Calculer la force qui accélère un chariot | $F \approx m \, \Delta v / \Delta t$ | Exercice 3 |

# Ressources et liens

- [Vidéos : mouvement rectiligne uniformément accéléré en Première (YouTube)](https://www.youtube.com/results?search_query=mouvement+rectiligne+uniform%C3%A9ment+acc%C3%A9l%C3%A9r%C3%A9+premi%C3%A8re+physique)
- [Vidéos : la chute libre et la deuxième loi de Newton (YouTube)](https://www.youtube.com/results?search_query=chute+libre+deuxi%C3%A8me+loi+de+Newton+premi%C3%A8re)
- [Vidéos : profil de vitesse trapézoïdal d'un axe de machine (YouTube)](https://www.youtube.com/results?search_query=profil+de+vitesse+trap%C3%A9zo%C3%AFdal+axe+commande+num%C3%A9rique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
