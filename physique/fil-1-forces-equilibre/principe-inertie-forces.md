---
id: Timmy-PHY-FOR-PINE-001
titre: Principe d'inertie et schéma des forces
niveau: debutant
classe: Seconde
tags: [seconde, principe d'inertie, schéma des forces, frottement, décomposition, vitesse constante]
ordre: 2
resume: Dans le référentiel terrestre, un système soumis à des forces qui se compensent est immobile ou en mouvement rectiligne uniforme, et réciproquement. On l'exploite avec le schéma des forces, en projetant chaque force inclinée sur deux axes.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [forces, poids et équilibre](forces-poids-equilibre.md) (3ème) · outil maths : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [lois de Newton et équilibre d'un solide](lois-newton-equilibre.md) (1ère), [vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) (même classe)

# Ce que la notion représente

## Système, référentiel et vecteur vitesse

Décrire un mouvement suppose d'abord de préciser **ce que l'on étudie** et **par rapport à quoi**.

<!-- zone-niveau systeme-referentiel : 3ème → Seconde -->
::: niveau 3ème
Le **système** est l'objet que l'on étudie, comme en 3ème avec le diagramme objet-interaction : ici, par exemple, la pièce de 25 kg poussée par le vérin.

Pour simplifier, on peut remplacer cette pièce par **un seul point** qui porte toute sa masse : un point de 25 kg. On oublie sa forme et sa taille, on ne garde que sa position. Ce n'est pas encore au programme de 3ème : en Seconde, ce point s'appellera un **point matériel**.

Un mouvement se décrit toujours **par rapport à un objet de référence**. Un passager assis dans un train est immobile par rapport à son siège, mais il avance par rapport au quai : c'est la relativité du mouvement, vue au collège. À l'atelier, on décrit les mouvements par rapport au sol, aux bâtis et aux murs. En Seconde, cet objet de référence s'appellera le **référentiel**, ici le **référentiel terrestre**.
:::

::: niveau Seconde
On appelle **système** l'objet étudié ; en Seconde, on le modélise par un **point matériel**, un point unique auquel on attribue toute la masse.

On appelle **référentiel** l'objet de référence par rapport auquel on décrit le mouvement. Pour les machines d'un atelier, on choisit le **référentiel terrestre** : le sol, les bâtis, les murs.
:::

<!-- zone-niveau vecteur-vitesse : 3ème → Seconde -->
::: niveau 3ème
Au collège, on a vu qu'une vitesse a une **direction**, un **sens** et une **valeur**. Sa valeur se calcule en divisant la distance parcourue par la durée du trajet, $v = \dfrac{d}{t}$, et s'exprime en mètres par seconde (m/s).

On peut donc la dessiner comme une force : une **flèche** qui part de l'objet, dans la direction et le sens où il avance, et d'autant plus longue que l'objet va vite. Pour la caisse que le palan descend, la flèche de la vitesse est verticale, vers le bas. En Seconde, cette flèche s'appellera le **vecteur vitesse**, noté $\vec{v}$.

Un mouvement est **rectiligne uniforme** quand l'objet avance en ligne droite et que la valeur de sa vitesse ne change pas : la flèche garde la même direction, le même sens et la même longueur. Sur une suite de photos prises toutes les 0,2 s, l'objet parcourt alors la même distance entre deux photos.
:::

::: niveau Seconde
À chaque instant, la vitesse du système est décrite par un **vecteur vitesse** $\vec{v}$, tangent à la trajectoire, orienté dans le sens du mouvement, de valeur $v$ en m/s. Un mouvement dont la trajectoire est une droite et la valeur de la vitesse constante est dit **rectiligne uniforme** : le vecteur vitesse ne change ni de direction ni de valeur.
:::

::: facile
Le **système** est l'objet étudié.
Le **référentiel** est l'objet de référence, souvent le sol.
On décrit le mouvement par rapport au référentiel.
Le **vecteur vitesse** est une flèche.
Il montre le sens du mouvement et la vitesse.
:::

## Le principe d'inertie

On croit spontanément qu'un objet qui avance a besoin d'une force pour continuer d'avancer. C'est une idée fausse, que Galilée puis Newton ont corrigée. Une pièce lancée sur une glace parfaite continuerait tout droit, à la même vitesse, sans que rien ne la pousse ; si un chariot finit par s'arrêter, c'est que des frottements le freinent.

<!-- zone-niveau principe-inertie : 3ème → Seconde -->
::: niveau 3ème
En 3ème, on a vu qu'un objet **immobile** subit des forces qui **se compensent** : une pièce posée sur une table subit son poids, vers le bas, et la réaction de la table, vers le haut, de même valeur.

La règle va plus loin : un objet qui avance **en ligne droite à vitesse constante** subit lui aussi des forces qui se compensent. Le vérin pousse la pièce de 25 kg à vitesse constante avec une force de 30 N vers l'avant ; le plan la freine avec un frottement de 30 N vers l'arrière. Verticalement, le poids, $25 \times 9{,}81 \approx 245{,}3$ N, est compensé par la réaction du plan, elle aussi d'environ 245,3 N.

La règle marche aussi dans l'autre sens : si les forces se compensent, l'objet reste immobile ou garde un mouvement en ligne droite à vitesse constante. Cette règle n'est pas encore énoncée en 3ème : en Seconde, elle s'appellera le **principe d'inertie**, et on précisera qu'elle s'applique aux mouvements décrits par rapport au sol (le référentiel terrestre).
:::

::: niveau Seconde
Le **principe d'inertie** s'énonce ainsi : dans le référentiel terrestre, si les forces qui s'exercent sur un système **se compensent**, alors ce système est **immobile** ou en **mouvement rectiligne uniforme**, et réciproquement. L'objet immobile étudié en 3ème n'est donc qu'un cas particulier, celui d'une vitesse nulle.
:::

<!-- zone-niveau contraposee-inertie : 3ème → Seconde -->
::: niveau 3ème
On se sert très souvent de la même règle **retournée** : si la vitesse d'un objet change (il accélère, ralentit ou tourne), alors les forces qu'il subit **ne se compensent pas**.

Exemple : une caisse de 40 kg a un poids de $40 \times 9{,}81 = 392{,}4$ N. Si le câble du palan ne la retient plus qu'avec 300 N, il reste $392{,}4 - 300 = 92{,}4$ N vers le bas que rien ne compense : la descente accélère. En Seconde, cette façon de retourner une règle s'appellera la **contraposée**.
:::

::: niveau Seconde
On utilise très souvent la **contraposée** de ce principe : si le vecteur vitesse d'un système varie (le système accélère, ralentit ou change de direction), alors les forces qui s'exercent sur lui **ne se compensent pas**.
:::

::: facile
Les forces se compensent.
Alors l'objet reste immobile.
Ou alors il avance tout droit à vitesse constante.
C'est le **principe d'inertie**.
Un objet qui avance garde son mouvement tout seul.
:::

## Voir la vitesse sur une chronophotographie

Une **chronophotographie** enregistre les positions successives du système à intervalles de temps réguliers, par exemple toutes les 0,2 s.

Si les points sont alignés et **régulièrement espacés**, le système parcourt la même distance pendant chaque intervalle : le mouvement est rectiligne uniforme, et l'on en déduit que les forces se compensent.

Si les écarts augmentent, la valeur de la vitesse augmente : d'après la contraposée du principe d'inertie, les forces ne se compensent pas.

![Chronophotographie toutes les 0,2 s : 1. points également espacés, vitesse constante, forces qui se compensent. 2. écarts qui grandissent, l'objet accélère, les forces ne se compensent pas](img/ine-chrono.svg)

::: facile
On prend une photo de l'objet toutes les 0,2 s.
Cette suite de photos est une **chronophotographie**.
Les points ont le même écart : la vitesse reste la même.
Les écarts grandissent : la vitesse augmente.
Alors les forces ne se compensent pas.
:::

## Le schéma des forces en quatre gestes

Pour exploiter le principe d'inertie, on procède toujours dans le même ordre :

1. **définir le système** et le référentiel (on entoure le système d'un pointillé : seules comptent les forces qu'il **subit**) ;
2. faire l'**inventaire des forces** à l'aide du diagramme objet-interaction vu au collège : le poids, puis une force pour chaque objet en contact ;
3. choisir **deux axes** orthogonaux, en général horizontal et vertical ;
4. écrire que, sur chaque axe, les forces se compensent.

```mermaid
flowchart TB
    I["1. Isoler<br/>l'objet"] --> L["2. Liste<br/>des forces"]
    L --> A["3. Choisir<br/>deux axes"]
    A --> E["4. Chaque axe<br/>se compense"]
    E --> R["Force inconnue<br/>trouvée"]
```

> **À retenir** : dans le référentiel terrestre, un système est immobile ou en mouvement rectiligne uniforme si et seulement si les forces qu'il subit se compensent. Un vecteur vitesse qui varie signale des forces qui ne se compensent pas.

::: facile
On suit 4 étapes.
1. On choisit le système.
2. On fait la liste des forces.
3. On choisit 2 axes.
4. On écrit que les forces se compensent sur chaque axe.
:::

# Les formules

## Le principe d'inertie

On l'écrit avec la somme vectorielle des forces, notée $\sum \vec{F}$ :

$$\vec{v} \text{ constant} \iff \sum \vec{F} = \vec{0}$$

Le symbole $\iff$ se lit « équivaut à » : l'implication est vraie dans les deux sens. Le vecteur vitesse est constant lorsque le système est immobile ($\vec{v} = \vec{0}$) ou en mouvement rectiligne uniforme.

**Ce que cela représente.**

- **Données.** Une chronophotographie : la ligne 1 a des points également espacés, la ligne 2 des écarts qui grandissent.
- **Résultat.** La ligne 1 correspond à $\sum \vec{F} = \vec{0}$ ; la ligne 2 à $\sum \vec{F} \neq \vec{0}$.
- **Interprétation.** On peut lire l'équilibre des forces sur un simple relevé de positions.

## Décomposer une force inclinée

Une force inclinée agit à la fois horizontalement et verticalement. Dans un repère orthonormé, on la remplace par ses deux **coordonnées**, ou composantes, obtenues par projection orthogonale sur les axes ; elles forment avec elle un triangle rectangle. Si $\alpha$ est l'angle entre la force et l'axe horizontal :

$$F_x = F \cos \alpha$$

$$F_y = F \sin \alpha$$

Ce calcul va plus loin que le programme de physique-chimie de Seconde, qui demande seulement de représenter qualitativement la force exercée par un support. Il emprunte aux mathématiques la trigonométrie du triangle rectangle, vue en 3ème.

**Ce que cela représente.**

- **Données.** Une poussée $F$ de 250 N, inclinée de 20° sur l'horizontale.
- **Méthode.** $F$ est l'hypoténuse du triangle rectangle : $F_x = F \cos \alpha$ (côté adjacent) et $F_y = F \sin \alpha$ (côté opposé).
- **Résultat.** $F_x \approx 234{,}9$ N et $F_y \approx 85{,}5$ N, d'après les calculs ci-dessous.
- **Interprétation.** C'est la [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) vue en 3ème, appliquée à une force.

$$F_x = 250 \times \cos 20° \approx 250 \times 0{,}9397 \approx 234{,}9 \text{ N}$$

$$F_y = 250 \times \sin 20° \approx 250 \times 0{,}3420 \approx 85{,}5 \text{ N}$$

![La poussée F = 250 N inclinée de 20° remplacée par Fx ≈ 234,9 N horizontale et Fy ≈ 85,5 N verticale ; le triangle rectangle de côtés adjacent et opposé](img/ine-decomp.svg)

## L'équilibre sur deux axes

Une fois chaque force inclinée décomposée, l'équilibre s'écrit axe par axe : la somme des forces vers la droite égale la somme des forces vers la gauche, et la somme des forces vers le haut égale la somme des forces vers le bas.

$$\sum F_x = 0 \qquad \sum F_y = 0$$

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{v}$ | vitesse (vecteur : valeur et direction) | pièce emportée par un convoyeur |
| $\sum \vec{F}$ | somme vectorielle des forces | bilan de toutes les forces sur la pièce |
| $\alpha$ | angle entre la force et l'axe horizontal | inclinaison d'une poussée ou d'une sangle |
| $F_x$, $F_y$ | composantes horizontale et verticale | ce qui avance, ce qui appuie |
| $f$ | force de frottement, opposée au glissement | pièce qui glisse sur un plan |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    F3["Forces, poids,<br/>équilibre (3ème)"] --> I["Principe d'inertie<br/>(2nde)"]
    T["Trigonométrie<br/>(maths, 3ème)"] --> I
    I --> N["Lois de Newton<br/>(1ère)"]
    N --> F["Frottement,<br/>adhérence (Tle)"]
```

En 3ème, l'équilibre concernait les objets immobiles. Ce cours l'étend aux objets qui avancent **à vitesse constante** : un convoyeur, un palan qui monte régulièrement, un chariot poussé sans à-coups. Il ajoute aussi un outil décisif : la décomposition d'une force inclinée, qui vient de la [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md).

Le frottement n'est pas une notion du programme de physique-chimie de Seconde. On le traite ici comme une force de contact inconnue, que le principe d'inertie permet de calculer.

En Première, les [lois de Newton](lois-newton-equilibre.md) diront ce qui se passe quand les forces ne se compensent pas : la force qui reste fixe la variation de la vitesse. Le cours de Terminale sur le [frottement](frottement-adherence.md) montrera que le frottement ne peut pas dépasser une valeur limite, qui décide si une pièce glisse ou non. Ce modèle, la loi de Coulomb, n'est pas au programme de physique-chimie du lycée : il est étudié en Terminale dans la spécialité sciences de l'ingénieur.

# Exemple travaillé

**Un vérin pousse une pièce de 25 kg sur un plan de glissement, à vitesse constante.** Le vérin exerce une poussée horizontale de 30 N. On cherche la force de frottement et la réaction du plan.

**Étape 1, définir le système.** Le système est la pièce, étudiée dans le référentiel terrestre. Son mouvement est rectiligne uniforme.

**Étape 2, faire l'inventaire des forces.** Le poids $P$ (vertical, vers le bas), la réaction $R$ du plan (verticale, vers le haut), la poussée $F$ du vérin (horizontale, vers l'avant) et le frottement $f$ du plan (horizontal, vers l'arrière, opposé au glissement). Le plan exerce deux actions : il porte la pièce ($R$) et la freine ($f$).

**Étape 3, calculer le poids.**

$$P = 25 \times 9{,}81 = 245{,}25 \approx 245{,}3 \text{ N}$$

**Étape 4, appliquer le principe d'inertie sur chaque axe.** Le mouvement est rectiligne uniforme, donc les forces se compensent. Sur l'axe horizontal :

$$F - f = 0 \quad \Rightarrow \quad f = F = 30 \text{ N}$$

Sur l'axe vertical :

$$R - P = 0 \quad \Rightarrow \quad R = P \approx 245{,}3 \text{ N}$$

![La pièce de 25 kg et ses quatre forces : F = 30 N du vérin vers l'avant, f = 30 N de frottement vers l'arrière, P ≈ 245,3 N vers le bas, R ≈ 245,3 N vers le haut](img/ine-graphe-ex.svg)

**Sur le schéma.**

- **Horizontale.** La poussée $F$ et le frottement $f$ se compensent.
- **Verticale.** Le poids $P$ et la réaction $R$ se compensent.
- **Interprétation.** La poussée du vérin ne sert pas à « faire avancer » la pièce : elle compense le frottement. Plus de 30 N, la pièce accélérerait ; moins, elle ralentirait jusqu'à s'arrêter.

# Pièges classiques

> **Piège classique** : croire qu'un objet qui avance subit une force nette dans le sens du mouvement. À vitesse constante, la somme des forces est **nulle**. La force qui pousse ne fait que compenser les frottements ; elle ne « porte » pas le mouvement.

> **Piège n°2** : penser qu'un objet immobile ne subit aucune force. Une pièce posée subit son poids et la réaction de la table : deux forces qui se compensent. « Immobile » veut dire « forces qui se compensent », pas « aucune force ».

> **Piège n°3** : additionner les intensités sans tenir compte du sens. Une force de 30 N vers la droite et une force de 30 N vers la gauche donnent une somme **nulle**, pas 60 N. On additionne les forces axe par axe, en comptant positivement un sens et négativement l'autre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le palan qui descend une caisse

Un palan descend une caisse de 40 kg **à vitesse constante**.

1. Quelle force le câble exerce-t-il sur la caisse ?
2. Le câble ne tire plus que 300 N. Que se passe-t-il ?

**Solution**

1. Le poids de la caisse vaut :

   $$P = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

   La caisse descend à vitesse constante : les forces se compensent, même si elle descend. La tension vaut donc :

   $$T = P = 392{,}4 \text{ N, vers le haut}$$

2. Il reste une force non compensée, vers le bas :

   $$P - T = 392{,}4 - 300 = 92{,}4 \text{ N}$$

   D'après le principe d'inertie, la vitesse ne peut plus rester constante : la descente **accélère**. C'est exactement ce qui se passe quand le frein d'un palan patine.

::: demonstration

**Données.** $m = 40$ kg ; $g = 9{,}81$ N/kg ; tension réduite à $T' = 300$ N dans la question 2.

**Système.** La caisse, dans le référentiel terrestre. **Forces.** Le poids $\vec{P}$ et la tension $\vec{T}$ du câble, toutes deux verticales.

**Étape 1, descente à vitesse constante.** Le mouvement est rectiligne uniforme ; d'après le principe d'inertie :

$$\vec{T} + \vec{P} = \vec{0}$$

On retranche $\vec{P}$ aux deux membres :

$$\vec{T} = -\vec{P}$$

Deux vecteurs opposés ont la même valeur ; on remplace $P$ par $m \, g$ :

$$T = P = m \, g$$

Application numérique :

$$T = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

**Étape 2, câble à 300 N.** Sur un axe vertical orienté vers le bas :

$$\sum F = P - T'$$

Application numérique :

$$\sum F = 392{,}4 - 300 = 92{,}4 \text{ N}$$

**Conclusion.** $\sum F \neq 0$ : par contraposée du principe d'inertie, le vecteur vitesse varie. La force restante est dirigée vers le bas, dans le sens du mouvement : la descente accélère.

:::

```python run
m, g = 40, 9.81
P = m * g
print(f"descente régulière : T = P = {P:.1f} N")
T = 300
print(f"câble à {T} N : il reste {P - T:.1f} N vers le bas, la caisse accélère")
```

![1. Descente régulière : T = P = 392,4 N, flèches de même longueur. 2. Câble à 300 N : il reste 92,4 N vers le bas, la descente accélère](img/ine-graphe-ex1.svg)

**Sur le schéma.**

- **Dessin 1.** La flèche du câble et celle du poids ont la même longueur.
- **Dessin 2.** La flèche du câble est plus courte : la différence, 92,4 N, est la flèche rouge qui reste.
- **Interprétation.** Le sens du mouvement, ici vers le bas, ne dit rien sur les forces ; seul un **changement** de vitesse révèle une force non compensée.

## Exercice 2 — Pousser un chariot vers le bas

Un opérateur pousse un chariot de 150 kg avec une force de 250 N, inclinée de 20° **sous** l'horizontale. Le chariot avance à vitesse constante.

1. Décomposer la poussée en composantes horizontale et verticale.
2. Calculer la force de frottement.
3. Calculer la réaction du sol.
4. Pourquoi est-il plus facile de tirer un chariot que de le pousser vers le bas ?

**Solution**

1. Avec la décomposition :

   $$F_x = 250 \times \cos 20° \approx 234{,}9 \text{ N}$$

   $$F_y = 250 \times \sin 20° \approx 85{,}5 \text{ N, vers le bas}$$

2. Sur l'axe horizontal, à vitesse constante, le frottement compense la composante horizontale :

   $$f = F_x \approx 234{,}9 \text{ N}$$

3. Sur l'axe vertical, le sol porte le poids **et** la composante verticale de la poussée :

   $$P = 150 \times 9{,}81 = 1\,471{,}5 \text{ N}$$

   $$R = P + F_y \approx 1\,471{,}5 + 85{,}5 \approx 1\,557{,}0 \text{ N}$$

4. En poussant vers le bas, on appuie le chariot contre le sol : la réaction augmente, et avec elle les frottements des roues. En tirant vers le haut, on soulage au contraire le sol. Le cours de Terminale chiffrera cet effet avec la [loi du frottement](frottement-adherence.md) (loi de Coulomb), hors programme de physique-chimie du lycée mais étudiée en Terminale en sciences de l'ingénieur.

::: demonstration

**Données.** $m = 150$ kg ; $g = 9{,}81$ N/kg ; $F = 250$ N ; $\alpha = 20°$ sous l'horizontale ; vitesse constante.

**Système.** Le chariot, dans le référentiel terrestre. **Forces.** $\vec{P}$, $\vec{R}$, $\vec{f}$ et la poussée $\vec{F}$.

**Repère.** Axe $x$ horizontal dans le sens du mouvement, axe $y$ vertical vers le haut.

**Étape 1, coordonnées de la poussée.**

$$F_x = F \cos \alpha = 250 \times \cos 20° \approx 234{,}9 \text{ N}$$

La composante verticale a pour valeur :

$$F_y = F \sin \alpha = 250 \times \sin 20° \approx 85{,}5 \text{ N}$$

La poussée est dirigée vers le bas : sur l'axe $y$, orienté vers le haut, sa coordonnée vaut $-F_y$.

**Étape 2, principe d'inertie sur $x$.**

$$F_x - f = 0$$

On ajoute $f$ aux deux membres, puis on remplace $F_x$ par $F \cos \alpha$ :

$$f = F_x = F \cos \alpha \approx 234{,}9 \text{ N}$$

**Étape 3, principe d'inertie sur $y$.** Les coordonnées sur $y$ valent $R$, $-P$ et $-F_y$ ; le frottement, horizontal, n'en a pas :

$$R - P - F_y = 0$$

:::: calcul Réaction du sol
- [3] On isole $R$ : on ajoute $P$ et $F_y$ aux deux membres :

  $$R = P + F_y$$

- [4] On remplace $P$ par $m \, g$ et $F_y$ par $F \sin \alpha$.
- [2] La réaction du sol s'écrit :

  $$R = m \, g + F \sin \alpha$$

- [1] Application numérique :

  $$R = 150 \times 9{,}81 + 250 \times \sin 20° \approx 1\,471{,}5 + 85{,}5 \approx 1\,557{,}0 \text{ N}$$

::::

**Conclusion.** $f \approx 234{,}9$ N et $R \approx 1\,557{,}0$ N : en poussant vers le bas, l'opérateur appuie le chariot sur le sol.

:::

```python run
from math import cos, sin, radians
m, g, F, a = 150, 9.81, 250, radians(20)
P = m * g
Fx = F * cos(a)                     # vers l'avant
Fy = F * sin(a)                     # vers le bas
f = Fx                              # équilibre sur x
R = P + Fy                          # équilibre sur y : R - P - Fy = 0
print(f"Fx = {Fx:.1f} N ; Fy = {Fy:.1f} N")
print(f"f = {f:.1f} N ; P = {P:.1f} N ; R = {R:.1f} N")
```

![Chariot de 150 kg, toutes les flèches à l'échelle 1 cm pour 125 N : F = 250 N inclinée de 20°, f ≈ 234,9 N, P = 1 471,5 N, R ≈ 1 557,0 N](img/ine-graphe-ex2.svg)

**Sur le schéma.**

- **Échelle.** Toutes les flèches sont à la même échelle.
- **Verticale.** La réaction $R$ est un peu plus longue que le poids $P$ : la différence, ≈ 85,5 N, est la composante verticale de la poussée.
- **Horizontale.** Le frottement $f$, très court à côté du poids, a la même longueur que la composante horizontale de $F$.
- **Interprétation.** Sur chaque axe, les forces forment une paire qui se compense.

## Exercice 3 — La glissière d'alimentation (exercice pivot : manutention)

Entre une presse et un poste de contrôle, les pièces de 2 kg descendent par une glissière inclinée de 10°. On constate qu'elles glissent **à vitesse constante**.

![Glissière inclinée de 10° entre la presse et le poste de contrôle ; une pièce de 2 kg glisse vers le bas à vitesse constante](img/ine-glissiere.svg)

1. Faire la liste des forces qui s'exercent sur une pièce.
2. Choisir des axes adaptés et décomposer le poids.
3. Calculer la force de frottement et la réaction de la glissière.
4. Quelle part du poids le frottement représente-t-il ?

**Solution**

1. Trois forces : le poids $P$ (vertical), la réaction $R$ de la glissière (perpendiculaire à la glissière) et le frottement $f$ (le long de la glissière, opposé au glissement, donc vers le haut de la pente).

2. On choisit un axe **le long** de la pente et un axe **perpendiculaire** à la pente : ainsi, seule une force est inclinée, le poids. L'angle entre le poids et la perpendiculaire à la pente vaut 10°, comme l'angle de la pente. On décompose :

   $$P = 2 \times 9{,}81 = 19{,}62 \text{ N}$$

   $$P_{\text{le long}} = P \sin 10° \approx 19{,}62 \times 0{,}1736 \approx 3{,}41 \text{ N, vers le bas de la pente}$$

   $$P_{\text{perpendiculaire}} = P \cos 10° \approx 19{,}62 \times 0{,}9848 \approx 19{,}32 \text{ N, contre la glissière}$$

3. La pièce glisse à vitesse constante : les forces se compensent sur chaque axe. Le long de la pente :

   $$f = P \sin 10° \approx 3{,}4 \text{ N, vers le haut de la pente}$$

   Perpendiculairement à la pente :

   $$R = P \cos 10° \approx 19{,}3 \text{ N}$$

4. Le rapport vaut :

   $$\frac{f}{P} = \sin 10° \approx 0{,}17$$

   Le frottement ne vaut que ≈ 17 % du poids. Si la glissière était plus lisse, la pièce accélérerait et arriverait trop vite au poste de contrôle ; plus rugueuse, elle s'arrêterait en route.

::: demonstration

**Données.** $m = 2$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 10°$ ; vitesse constante.

**Système.** La pièce, dans le référentiel terrestre, en mouvement rectiligne uniforme. **Forces.** $\vec{P}$, $\vec{R}$ et $\vec{f}$.

**Repère lié à la pente.** Axe $x$ le long de la glissière, vers le bas de la pente ; axe $y$ perpendiculaire, vers l'extérieur.

**Étape 1, coordonnées des forces.** Le poids est perpendiculaire à l'horizontale et l'axe $y$ à la pente : l'angle entre $\vec{P}$ et l'axe $y$ vaut donc $\alpha$ (angles à côtés perpendiculaires). La composante de $\vec{P}$ sur $y$ est le côté adjacent ($P \cos \alpha$), celle sur $x$ le côté opposé ($P \sin \alpha$).

$$\vec{P} \begin{pmatrix} P \sin \alpha \\ -P \cos \alpha \end{pmatrix} \qquad \vec{R} \begin{pmatrix} 0 \\ R \end{pmatrix} \qquad \vec{f} \begin{pmatrix} -f \\ 0 \end{pmatrix}$$

**Étape 2, principe d'inertie.** La pièce avance à vitesse constante :

$$\vec{P} + \vec{R} + \vec{f} = \vec{0}$$

:::: calcul Frottement et réaction le long de la pente
- [3] On additionne les coordonnées sur chaque axe :

  $$\text{sur } x : \; P \sin \alpha + 0 - f = 0 \qquad \text{sur } y : \; -P \cos \alpha + R + 0 = 0$$

- [4] Sur $x$, on ajoute $f$ aux deux membres ; sur $y$, on ajoute $P \cos \alpha$ :

  $$f = P \sin \alpha \qquad R = P \cos \alpha$$

- [2] On remplace $P$ par $m \, g$ :

  $$f = m \, g \sin \alpha \qquad R = m \, g \cos \alpha$$

- [1] Application numérique :

  $$f = 2 \times 9{,}81 \times \sin 10° \approx 3{,}41 \text{ N} \qquad R = 2 \times 9{,}81 \times \cos 10° \approx 19{,}32 \text{ N}$$

::::

**Étape 3, rapport.**

$$\frac{f}{P} = \frac{P \sin \alpha}{P}$$

$P$ est un facteur commun non nul : on simplifie par $P$.

$$\frac{f}{P} = \sin \alpha = \sin 10° \approx 0{,}17$$

**Conclusion.** $f \approx 3{,}4$ N et $R \approx 19{,}3$ N ; le frottement vaut ≈ 17 % du poids, quelle que soit la masse.

:::

```python run
from math import cos, sin, radians
m, g, a = 2, 9.81, radians(10)
P = m * g
f = P * sin(a)   # équilibre le long de la pente
R = P * cos(a)   # équilibre perpendiculairement à la pente
print(f"P = {P:.2f} N ; f = {f:.2f} N ; R = {R:.2f} N ; f/P = {f / P:.2f}")
```

![Les forces sur la pièce dans la glissière : P ≈ 19,6 N vertical, décomposé en ≈ 3,4 N le long de la pente et ≈ 19,3 N perpendiculairement ; f ≈ 3,4 N vers le haut de la pente ; R ≈ 19,3 N perpendiculaire à la glissière](img/ine-graphe-ex3.svg)

**Sur le schéma.**

- **Pointillés violets.** Les composantes du poids : ≈ 3,4 N le long de la pente, ≈ 19,3 N contre la glissière.
- **Flèche rouge.** Le frottement a la même longueur que la petite composante et le sens opposé.
- **Flèche orange.** La réaction a la même longueur que la grande composante.
- **Interprétation.** Avec des axes collés à la pente, l'équilibre se lit en deux paires, comme sur le plan horizontal.

# Ce qu'il faut retenir

- Principe d'inertie : dans le référentiel terrestre, un système est immobile ou en mouvement rectiligne uniforme si et seulement si les forces qu'il subit se compensent.
  - $\boldsymbol{\vec{v} \text{ constant} \iff \sum \vec{F} = \vec{0}}$
- Contraposée : un vecteur vitesse qui varie (accélération, freinage, virage) signale des forces qui ne se compensent pas.
- Méthode : définir le système et le référentiel, faire l'inventaire des forces, choisir deux axes, appliquer le principe d'inertie sur chaque axe.
- Une force inclinée se remplace par ses deux composantes.
  - $\boldsymbol{F_x = F \cos \alpha}$
  - $\boldsymbol{F_y = F \sin \alpha}$
- Sur un plan incliné, on choisit un axe le long de la pente et un axe perpendiculaire.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si les forces se compensent | vitesse constante (points également espacés) | Ce que la notion représente |
| Décomposer une force inclinée | $F_x = F\cos\alpha$, $F_y = F\sin\alpha$ | Les formules |
| Trouver un frottement à vitesse constante | il compense la force motrice : $f = F$ | Exemple travaillé |
| Prévoir l'effet d'une force non compensée | la vitesse change | Exercice 1 |
| Calculer la réaction sous une poussée inclinée | $R = P + F_y$ | Exercice 2 |
| Étudier un plan incliné | axes le long et perpendiculaire à la pente | Exercice 3 |

# Ressources et liens

- [Vidéos : le principe d'inertie en Seconde (YouTube)](https://www.youtube.com/results?search_query=principe+d%27inertie+seconde+physique)
- [Vidéos : faire le bilan des forces, schéma des forces (YouTube)](https://www.youtube.com/results?search_query=bilan+des+forces+seconde)
- [Vidéos : décomposer une force sur deux axes (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9composer+une+force+cos+sin+projection)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
