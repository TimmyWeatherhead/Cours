---
id: Timmy-MAT-TRI-TTRI-001
titre: Trigonométrie dans le triangle rectangle : cosinus, sinus, tangente
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, cosinus, sinus, tangente, angle, triangle rectangle, force inclinée]
ordre: 1
resume: Dans un triangle rectangle, le cosinus, le sinus et la tangente d'un angle aigu relient cet angle aux longueurs des côtés. On s'en sert pour calculer une longueur, retrouver un angle à la calculatrice et partager une force inclinée en deux parts.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : [radians et cercle trigonométrique](radians-cercle-trigo.md) → [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) · sert aussi au [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 10 du 5 mars 2026) · lignes trigonométriques (cosinus, sinus, tangente) dans le triangle rectangle

# Ce que la notion représente

## Une force inclinée ne tire pas tout droit

Quand on tire une caisse par une poignée inclinée, une partie de la force la fait **avancer** et une autre partie la **soulève**. Plus la poignée est relevée, moins la force sert à avancer.

À l'atelier, on rencontre cette situation partout : un vérin monté de biais, une charge posée sur une rampe, un outil qui attaque la pièce en biais. Les techniciens appellent ces forces des « efforts ».

Pour savoir quelle part de la force va dans chaque direction, on la partage en deux parts perpendiculaires. La flèche de la force et ses deux parts forment un **triangle rectangle** : la force en est le plus grand côté, les deux parts sont les deux autres côtés.

![Une force F de 500 N inclinée de 30° sur l'horizontale, partagée en une part horizontale de 433 N qui fait avancer et une part verticale de 250 N qui soulève ; les trois flèches forment un triangle rectangle](img/trigo-triangle-decomposition.svg)

::: facile
On tire une caisse avec une poignée penchée.
Une partie de la force fait **avancer** la caisse.
Une autre partie **soulève** la caisse.
On coupe la force en 2 parts.
Les 2 parts et la force forment un **triangle rectangle**.
:::

## Les trois côtés d'un triangle rectangle

Dans un triangle rectangle, le côté opposé à l'angle droit est le plus long : c'est l'**hypoténuse**. Les deux autres côtés se nomment **par rapport à l'angle aigu que l'on étudie**. Dans le triangle $ABC$ rectangle en $B$, pour l'angle $\widehat{BAC}$ :

- le **côté adjacent** à l'angle $\widehat{BAC}$ est le côté $[AB]$ : il a pour extrémité le sommet $A$ et ce n'est pas l'hypoténuse ;
- le **côté opposé** à l'angle $\widehat{BAC}$ est le côté $[BC]$ : il est en face du sommet $A$.

Si l'on étudie l'autre angle aigu, $\widehat{BCA}$, les deux noms s'**échangent** : le côté adjacent à $\widehat{BAC}$ est le côté opposé à $\widehat{BCA}$ (dessin 2). C'est la source de la plupart des erreurs.

![1. Le triangle ABC rectangle en B, vu depuis l'angle A : hypoténuse AC, côté adjacent AB, côté opposé BC. 2. Le même triangle vu depuis l'angle C : l'hypoténuse ne change pas, mais adjacent et opposé s'échangent](img/trigo-triangle-cotes.svg)

::: facile
Un triangle rectangle a un angle droit.
Le côté en face de l'angle droit est le plus long.
Ce côté s'appelle l'**hypoténuse**.
On regarde un autre angle, l'angle A.
Le **côté adjacent** touche l'angle A.
Le **côté opposé** est en face de l'angle A.
Attention : avec l'autre angle, ces 2 noms changent de place.
:::

## Des quotients qui ne dépendent que de l'angle

Agrandir un triangle rectangle sans changer ses angles multiplie toutes ses longueurs par le même nombre : c'est la propriété de [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md).

Le **quotient** de deux de ses longueurs, lui, ne change pas : il ne dépend **que de l'angle**. Ces quotients sont le cosinus, le sinus et la tangente de l'angle ; le programme les appelle les **lignes trigonométriques**.

C'est ce qui les rend si utiles. Connaître l'angle suffit pour connaître la proportion de la force dans chaque direction, quelle que soit la valeur de la force.

```mermaid
flowchart TB
    T["Triangle rectangle<br/>angle A étudié"] --> H["Hypoténuse<br/>le plus long"]
    T --> D["Côté adjacent<br/>part de A"]
    T --> O["Côté opposé<br/>en face de A"]
    D --> C["cos A =<br/>adjacent / hyp."]
    O --> S["sin A =<br/>opposé / hyp."]
    O --> TG["tan A =<br/>opposé / adjacent"]
```

> **À retenir** : dans un triangle rectangle, le **cosinus** d'un angle aigu est le quotient du côté adjacent par l'hypoténuse, le **sinus** celui du côté opposé par l'hypoténuse, la **tangente** celui du côté opposé par le côté adjacent. Pour une force inclinée de 30°, la part qui fait avancer vaut environ 87 % de la force, car $\cos 30° \approx 0{,}87$.

::: facile
On prend 2 côtés du triangle.
On divise un côté par l'autre.
Le résultat dépend de l'angle.
Il reste le même si le triangle est plus grand.
Le **cosinus** = côté adjacent divisé par hypoténuse.
Le **sinus** = côté opposé divisé par hypoténuse.
La **tangente** = côté opposé divisé par côté adjacent.
:::

# Les formules

## Le cosinus : la part qui va dans la direction voulue

Dans le triangle $ABC$ rectangle en $B$ :

$$\cos \widehat{BAC} = \frac{\text{côté adjacent à } \widehat{BAC}}{\text{hypoténuse}} = \frac{AB}{AC}$$

Le cosinus est un nombre **sans unité**, compris entre 0 et 1 pour un angle aigu. En multipliant les deux membres par l'hypoténuse, on obtient le côté adjacent :

$$AB = AC \times \cos \widehat{BAC}$$

Pour une force de valeur $F$ inclinée d'un angle $\theta$ sur la direction voulue, la part utile vaut donc $F \times \cos\theta$.

## Le sinus : la part perpendiculaire

$$\sin \widehat{BAC} = \frac{\text{côté opposé à } \widehat{BAC}}{\text{hypoténuse}} = \frac{BC}{AC}$$

De même, $BC = AC \times \sin \widehat{BAC}$, et la part perpendiculaire d'une force vaut $F \times \sin\theta$.

**Ce que cela représente.**

- **Données.** Un triangle rectangle d'hypoténuse $AC = 1$ et d'angle $\widehat{A}$.
- **Méthode.** On remplace l'hypoténuse par 1 dans les quotients : $\cos \widehat{A} = \dfrac{AB}{1} = AB$ et $\sin \widehat{A} = \dfrac{BC}{1} = BC$.
- **Résultat.** Pour $\widehat{A} = 30°$ : $AB = \cos 30° \approx 0{,}87$ et $BC = \sin 30° = 0{,}5$ (dessin 1).
- **Interprétation.** Le cosinus et le sinus **sont** des longueurs : quand l'angle augmente, le côté adjacent raccourcit et le côté opposé s'allonge (dessin 2).

![1. Un triangle rectangle d'hypoténuse 1 et d'angle 30° : le côté adjacent mesure cos 30° ≈ 0,87, le côté opposé sin 30° = 0,5. 2. Le même triangle pour 10°, 30°, 50° et 70° : plus l'angle augmente, plus le côté adjacent (cosinus) raccourcit et plus le côté opposé (sinus) s'allonge](img/trigo-triangle-unite.svg)

## La tangente : la pente

$$\tan \widehat{BAC} = \frac{\text{côté opposé à } \widehat{BAC}}{\text{côté adjacent à } \widehat{BAC}} = \frac{BC}{AB}$$

La tangente compare les deux côtés de l'angle droit : c'est une **pente**, la hauteur dont on monte quand on avance de 1.

**Ce que cela représente.**

- **Données.** Une rampe : on avance de 1 à l'horizontale et on monte de $\tan \widehat{A}$.
- **Méthode.** $\tan \widehat{A} = \dfrac{\text{montée}}{\text{avancée}}$, la pente de la rampe.
- **Résultat.** $\tan 45° = 1$ : on monte autant qu'on avance. Une pente de 10 % donne $\tan \widehat{A} = 0{,}1$, soit $\widehat{A} \approx 5{,}7°$.
- **Interprétation.** Plus l'angle se rapproche de 90°, plus la rampe est raide et plus la tangente est grande (dessin).

![Une rampe : on avance de 1 et on monte de tan A. Pour 20°, la montée vaut 0,36 ; pour 45°, elle vaut 1 ; pour 60°, elle vaut 1,73](img/trigo-triangle-tangente.svg)

## Retrouver un angle à la calculatrice

Si l'on connaît deux côtés, on calcule d'abord le quotient, puis on retrouve l'angle avec la touche Arccos, Arcsin ou Arctan de la calculatrice, **réglée en degrés**. Sur une copie, on écrit :

$$\tan \widehat{A} = 0{,}3 \quad \text{donc, à la calculatrice,} \quad \widehat{A} \approx 16{,}7°$$

Quelques valeurs approchées à reconnaître :

| Angle | 30° | 45° | 60° |
|---|---|---|---|
| $\cos$ | $\approx 0{,}87$ | $\approx 0{,}71$ | $0{,}5$ |
| $\sin$ | $0{,}5$ | $\approx 0{,}71$ | $\approx 0{,}87$ |
| $\tan$ | $\approx 0{,}58$ | $1$ | $\approx 1{,}73$ |

| Symbole | Ce qu'il donne | Exemple à l'atelier |
|---|---|---|
| $\cos \widehat{A}$ | part **le long** de la direction voulue | force utile d'un vérin incliné |
| $\sin \widehat{A}$ | part **perpendiculaire** | force reprise par le guidage |
| $\tan \widehat{A}$ | pente : montée pour une avancée de 1 | chanfrein, fraisure, rampe |

## Approfondissement : cos² + sin² = 1 et les valeurs exactes

Dans le triangle d'hypoténuse 1, les côtés de l'angle droit mesurent $\cos \widehat{A}$ et $\sin \widehat{A}$. Le théorème de Pythagore ([sa démonstration](https://www.demonstrations-mathematiques.com/theoreme-de-pythagore/)) donne donc une égalité vraie pour tout angle aigu :

$$\cos^2 \widehat{A} + \sin^2 \widehat{A} = 1$$

Par exemple, avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ :

$$0{,}866^2 + 0{,}5^2 \approx 0{,}75 + 0{,}25 = 1$$

Les valeurs exactes $\cos 30° = \dfrac{\sqrt{3}}{2}$ et $\cos 45° = \dfrac{\sqrt{2}}{2}$ s'obtiennent avec le triangle équilatéral et le carré ; elles seront utilisées en Première, avec le cercle trigonométrique.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore<br/>(fil 2)"] --> N["cos, sin, tan<br/>triangle rectangle"]
    T["Thalès<br/>(fil 2)"] --> N
    N --> R["Radians et<br/>cercle trigo"]
    N --> PS["Produit scalaire<br/>(fil 2)"]
    R --> V["Complexes,<br/>vibrations"]
```

Le théorème de [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) relie les trois **longueurs** d'un triangle rectangle ; la propriété de [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) dit que les quotients de longueurs ne changent pas quand on agrandit la figure. La trigonométrie ajoute l'**angle** : avec un côté et un angle aigu, on retrouve tout le triangle.

La suite du fil prolonge cette idée. Le [cercle trigonométrique](radians-cercle-trigo.md) fait tourner l'hypoténuse de longueur 1 au-delà de 90° ; le [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) généralise $F \times \cos\theta$ à deux vecteurs quelconques ; les [nombres complexes](nombres-complexes.md) et les [vibrations](transmissions-engrenages-vibrations.md) font varier l'angle avec le temps.

# Exemple travaillé

**Tirer une caisse par une poignée inclinée.** Un opérateur tire une caisse avec une force de 500 N, par une poignée inclinée de 30° sur l'horizontale. Quelle part de la force fait avancer la caisse, et quelle part la soulève ?

**Étape 1, repérer le triangle rectangle.** La flèche de la force, de 500 N, est l'**hypoténuse** (premier dessin). La part horizontale est le côté **adjacent** à l'angle de 30° ; la part verticale est le côté **opposé**.

**Étape 2, la part qui fait avancer.** Le côté adjacent est égal à l'hypoténuse multipliée par le cosinus :

$$F_h = 500 \times \cos 30° \approx 500 \times 0{,}866 \approx 433 \text{ N}$$

**Étape 3, la part qui soulève.** Le côté opposé est égal à l'hypoténuse multipliée par le sinus :

$$F_v = 500 \times \sin 30° = 500 \times 0{,}5 = 250 \text{ N}$$

**Étape 4, contrôler avec le théorème de Pythagore.** Les deux parts sont les côtés de l'angle droit, donc :

$$\sqrt{433^2 + 250^2} = \sqrt{187\,489 + 62\,500} = \sqrt{249\,989} \approx 500 \text{ N}$$

On retrouve bien la valeur de la force.

**Étape 5, et si l'angle change ?** On trace les deux parts en fonction de l'angle, de 0° à 90°.

![Les courbes de la part horizontale 500 cos θ (bleu) et de la part verticale 500 sin θ (orange) pour θ de 0° à 90° ; en 30°, 433 N et 250 N ; les deux courbes se croisent en 45° à 354 N](img/trigo-triangle-graphe-ex.svg)

**Sur le graphe.**

- **À 0°.** La poignée est horizontale : $500 \times \cos 0° = 500$ N font avancer, rien ne soulève. À 90°, c'est l'inverse.
- **En 30°.** On lit les valeurs calculées, 433 N (bleu) et 250 N (orange).
- **En 45°.** Les deux courbes se croisent, les deux parts sont égales :

  $$500 \times \cos 45° \approx 500 \times 0{,}707 \approx 354 \text{ N}$$

- **Interprétation.** La courbe bleue diminue lentement au début : de 0° à 30°, on ne perd que $500 - 433 = 67$ N. Relever un peu la poignée coûte peu ; la relever beaucoup coûte cher.

# Pièges classiques

> **Piège classique** : confondre côté adjacent et côté opposé. Tout dépend de l'angle étudié : le côté adjacent à $\widehat{BAC}$ est le côté opposé à $\widehat{BCA}$ (dessin des côtés). Avant d'écrire un quotient, nommez les trois côtés **pour l'angle choisi**.

> **Piège n°2** : prendre un cosinus pour un angle. $\cos 30° \approx 0{,}87$ est un **nombre sans unité**, pas un angle de 0,87°. Pour revenir à l'angle, on utilise la touche Arccos de la calculatrice : si $\cos \widehat{A} = 0{,}87$, alors $\widehat{A} \approx 30°$.

> **Piège n°3** : calculer avec une calculatrice réglée en radians. En mode radians, $\cos 30$ donne $0{,}154$ au lieu de $0{,}866$. Contrôle rapide : en degrés, $\cos 60$ doit donner exactement $0{,}5$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Largeur d'une fraisure

Une fraisure est le logement conique d'une vis à tête fraisée. Son demi-angle mesure 45° et sa profondeur 3 mm. De combien s'élargit-elle de chaque côté, à la surface ? Même question avec un demi-angle de 30°.

**Solution**

1. **Repérer le triangle rectangle.** Dans la coupe, le flanc de la fraisure forme un triangle rectangle : la profondeur (3 mm) est le côté **adjacent** au demi-angle $\alpha$, l'élargissement est le côté **opposé**. Leur quotient est la tangente de $\alpha$ :

   $$\tan\alpha = \frac{\text{élargissement}}{\text{profondeur}} \qquad \text{donc} \qquad \text{élargissement} = 3 \times \tan\alpha$$

2. **À 45°.** $\tan 45° = 1$ :

   $$3 \times 1 = 3 \text{ mm}$$

3. **À 30°.** $\tan 30° \approx 0{,}577$ :

   $$3 \times 0{,}577 \approx 1{,}73 \text{ mm}$$

   Une fraisure plus pointue (30°) s'élargit moins qu'une fraisure à 45°.

::: demonstration

**Données.** Profondeur $p = 3$ mm ; demi-angle $\alpha = 45°$, puis $\alpha = 30°$.

**On cherche.** L'élargissement $e$ de chaque côté.

**Raisonnement.** Démonstration directe : de la définition de la tangente à la valeur de $e$.

**Étape 1, la ligne trigonométrique.** Dans le triangle rectangle de la coupe, $p$ est le côté adjacent à $\alpha$ et $e$ le côté opposé. On utilise donc la tangente :

$$\tan\alpha = \frac{e}{p}$$

On multiplie les deux membres par $p$, qui n'est pas nul :

$$e = p \times \tan\alpha$$

**Étape 2, demi-angle de 45°.**

$$e = 3 \times \tan 45°$$

On remplace $\tan 45°$ par sa valeur, 1 :

$$e = 3 \times 1 = 3 \text{ mm}$$

**Étape 3, demi-angle de 30°.**

$$e = 3 \times \tan 30°$$

La calculatrice, en mode degrés, donne $\tan 30° \approx 0{,}577$ :

$$e \approx 3 \times 0{,}577 \approx 1{,}73 \text{ mm}$$

**Conclusion.** La fraisure s'élargit de 3 mm de chaque côté avec un demi-angle de 45°, et d'environ 1,73 mm avec un demi-angle de 30°.

:::

```python run
from math import tan, radians

p = 3  # profondeur, en mm
for alpha in (45, 30):
    e = p * tan(radians(alpha))  # Python calcule en radians
    print(f"demi-angle {alpha}° : élargissement {e:.2f} mm")
```

![1. Coupe d'une fraisure de profondeur 3 mm et de demi-angle α : l'élargissement est le côté opposé. 2. La courbe de l'élargissement 3 tan α pour α de 0° à 60° : 1,73 mm à 30°, 3 mm à 45°, 5,2 mm à 60°](img/trigo-triangle-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** Celle de $3 \times \tan\alpha$ part de 0 (une fraisure de demi-angle nul serait un simple trou droit).
- **Lectures.** $3 \times \tan 30° \approx 1{,}73$ mm ; $3 \times \tan 45° = 3$ mm ; $3 \times \tan 60° \approx 3 \times 1{,}732 \approx 5{,}2$ mm.
- **Interprétation.** La tangente augmente très vite quand l'angle se rapproche de 90° : une fraisure très ouverte devient très large.

## Exercice 2 — Angle d'une rampe de chargement

Une rampe permet de monter un chariot sur un quai de 1,2 m de haut. Elle commence à 4 m du quai, mesurés à l'horizontale.

1. Calculer l'angle de la rampe avec le sol, arrondi au dixième de degré.
2. Calculer la longueur de la rampe.
3. Les chariots de l'atelier ne montent pas une rampe de plus de 20° : la rampe convient-elle ?

**Solution**

1. **Angle.** On connaît le côté opposé à l'angle (la hauteur, 1,2 m) et le côté adjacent (l'avancée, 4 m) : on utilise la tangente.

   On remplace par les longueurs de l'énoncé, en mètres :

   $$\tan\alpha = \frac{1{,}2}{4} = 0{,}3$$

   À la calculatrice, $\alpha \approx 16{,}7°$.

2. **Longueur.** La rampe est l'hypoténuse. D'après le théorème de Pythagore :

   $$L = \sqrt{4^2 + 1{,}2^2} = \sqrt{16 + 1{,}44} = \sqrt{17{,}44} \approx 4{,}18 \text{ m}$$

   Contrôle par le cosinus :

   $$L = \frac{4}{\cos 16{,}7°} \approx \frac{4}{0{,}958} \approx 4{,}18 \text{ m}$$

3. **Contrôle.** $16{,}7° < 20°$ : la rampe convient. L'angle limite de 20° correspond à une pente $\tan 20° \approx 0{,}36$, soit une hauteur de $4 \times 0{,}36 \approx 1{,}46$ m pour la même avancée.

::: demonstration

**Données.** Triangle rectangle : hauteur $h = 1{,}2$ m (côté opposé à $\alpha$), avancée $d = 4$ m (côté adjacent à $\alpha$).

**On cherche.** L'angle $\alpha$, puis la longueur $L$ de la rampe.

**Raisonnement.** Démonstration directe : la tangente donne l'angle, le théorème de Pythagore la longueur.

**Étape 1, l'angle.** On connaît le côté opposé et le côté adjacent, donc on utilise la tangente :

$$\tan\alpha = \frac{h}{d}$$

On remplace par les longueurs de l'énoncé, en mètres :

$$\tan\alpha = \frac{1{,}2}{4} = 0{,}3$$

À la calculatrice (touche Arctan, en degrés) : $\alpha \approx 16{,}7°$.

**Étape 2, la longueur.** Le triangle est rectangle, donc d'après le théorème de Pythagore :

$$L^2 = d^2 + h^2$$

On remplace par les longueurs de l'énoncé :

$$L^2 = 4^2 + 1{,}2^2 = 16 + 1{,}44 = 17{,}44$$

$L$ est une longueur, donc positive : on prend la racine carrée.

$$L = \sqrt{17{,}44} \approx 4{,}18 \text{ m}$$

**Étape 3, la comparaison.** $16{,}7° < 20°$.

**Conclusion.** La rampe fait un angle d'environ 16,7° avec le sol et mesure environ 4,18 m ; elle convient aux chariots de l'atelier.

:::

```python run
from math import atan, degrees, sqrt

h, d = 1.2, 4  # hauteur et avancée, en m
alpha = degrees(atan(h / d))
L = sqrt(d**2 + h**2)
print(f"angle : {alpha:.1f}° ; longueur : {L:.2f} m ; convient : {alpha < 20}")
```

![La courbe de la pente tan α pour α de 0° à 30° : la pente 0,3 correspond à 16,7°, et l'angle limite 20° à une pente de 0,36](img/trigo-triangle-graphe-ex2.svg)

**Sur le graphe.**

- **Lecture à l'envers.** On part de la pente 0,3 sur l'axe vertical, on rejoint la courbe, on descend : $\tan\alpha = 0{,}3$ donne $\alpha \approx 16{,}7°$.
- **Calculatrice.** C'est exactement ce que fait la touche Arctan.
- **Limite des chariots.** $\tan 20° \approx 0{,}36 > 0{,}3$ : elle est plus à droite.
- **Interprétation.** $16{,}7° < 20°$ : il reste de la marge.

## Exercice 3 — Retenir un chariot sur un banc incliné (exercice pivot : conception)

**Énoncé.** Un banc d'essai est incliné de 20° sur l'horizontale. Un chariot de poids 200 N (force verticale) y est retenu par un vérin **parallèle au plan incliné**. Les roulements du chariot reprennent la part du poids perpendiculaire au plan.

![Le banc incliné de 20° : le chariot, son poids P = 200 N vertical, partagé en une part le long du plan, P sin 20° ≈ 68 N, retenue par le vérin, et une part perpendiculaire au plan, P cos 20° ≈ 188 N, reprise par les roulements ; l'angle de 20° se retrouve entre le poids et la perpendiculaire au plan](img/trigo-triangle-banc.svg)

1. Quelle part du poids le vérin doit-il retenir ?
2. Quelle part du poids s'appuie sur les roulements ?
3. Le vérin développe une force de 100 N. Convient-il à 20° ? Jusqu'à quel angle peut-on incliner le banc ?

**Solution**

1. **Le long du plan.** L'angle entre le poids (vertical) et la perpendiculaire au plan mesure lui aussi 20° (voir la démonstration). Dans le triangle rectangle des forces, la part le long du plan est le côté **opposé** à cet angle :

   $$F_{\text{vérin}} = 200 \times \sin 20° \approx 200 \times 0{,}342 \approx 68{,}4 \text{ N}$$

2. **Perpendiculaire au plan.** C'est le côté **adjacent** :

   $$F_{\text{roulements}} = 200 \times \cos 20° \approx 200 \times 0{,}9397 \approx 187{,}9 \text{ N}$$

   Contrôle par le théorème de Pythagore : $68{,}4^2 + 187{,}9^2 \approx 4\,679 + 35\,306 = 39\,985$, très proche de $200^2 = 40\,000$.

3. **Le vérin.** À 20°, $68{,}4 \text{ N} < 100$ N : le vérin retient le chariot. L'angle limite est celui pour lequel la part le long du plan atteint 100 N :

   $$200 \times \sin\alpha = 100 \iff \sin\alpha = 0{,}5 \iff \alpha = 30°$$

   À 30°, le vérin travaille à sa limite, **sans aucune marge**. En pratique, on choisit un vérin 1,5 à 2 fois plus fort que la force calculée : pour un banc réglable jusqu'à 30°, il faut un vérin de 150 à 200 N.

::: demonstration

**Données.** Poids $P = 200$ N, vertical ; plan incliné de 20° sur l'horizontale ; vérin de 100 N parallèle au plan.

**On cherche.** Les parts du poids le long du plan et perpendiculairement au plan, puis l'angle limite.

**Raisonnement.** Démonstration directe : la somme des angles d'un triangle donne l'angle de 20°, puis le sinus et le cosinus donnent les deux parts.

**Étape 1, l'angle entre le poids et la perpendiculaire au plan.** On nomme $O$ le pied du plan incliné. La verticale qui passe par le chariot coupe le sol en $H$ et le plan en $K$ (points à ajouter au dessin).

Le triangle $OHK$ a un angle de 20° en $O$ et un angle droit en $H$. La somme des angles d'un triangle vaut 180°, donc :

$$\widehat{OKH} = 180° - 90° - 20° = 70°$$

La perpendiculaire au plan fait un angle de 90° avec le plan, donc l'angle entre la verticale et cette perpendiculaire mesure :

$$90° - 70° = 20°$$

**Étape 2, la part le long du plan.** Dans le triangle rectangle des forces, le poids est l'hypoténuse et la part le long du plan est le côté opposé à l'angle de 20° :

$$F_{\text{vérin}} = P \times \sin 20°$$

Application numérique, avec $\sin 20° \approx 0{,}342$ :

$$F_{\text{vérin}} \approx 200 \times 0{,}342 \approx 68{,}4 \text{ N}$$

**Étape 3, la part perpendiculaire au plan.** C'est le côté adjacent :

$$F_{\text{roulements}} = P \times \cos 20°$$

Application numérique, avec $\cos 20° \approx 0{,}9397$ :

$$F_{\text{roulements}} \approx 200 \times 0{,}9397 \approx 187{,}9 \text{ N}$$

**Étape 4, l'angle limite.** Le vérin tient tant que $200 \times \sin\alpha \leq 100$. À la limite :

$$\sin\alpha = \frac{100}{200} = 0{,}5$$

À la calculatrice (touche Arcsin) : $\alpha = 30°$.

**Conclusion.** Le vérin retient 68,4 N et les roulements portent 187,9 N ; le vérin de 100 N convient jusqu'à 30°, sans marge à cet angle.

:::

```python run
from math import sin, cos, asin, radians, degrees

P = 200  # poids du chariot, en N
F_verin = P * sin(radians(20))
F_roulements = P * cos(radians(20))
alpha_limite = degrees(asin(100 / P))
print(f"vérin : {F_verin:.1f} N ; roulements : {F_roulements:.1f} N")
print(f"angle limite pour un vérin de 100 N : {alpha_limite:.0f}°")
```

![Les courbes de la part retenue par le vérin, 200 sin α (orange), et de la part sur les roulements, 200 cos α (bleu), pour α de 0° à 60° ; en 20°, 68,4 N et 187,9 N ; la ligne des 100 N du vérin coupe la courbe orange en 30°](img/trigo-triangle-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe orange.** $200 \times \sin\alpha$, la force que le vérin doit retenir ; elle augmente avec l'angle.
- **Ligne violette.** La force du vérin, 100 N ; elle coupe la courbe orange en $\alpha = 30°$, car $200 \times \sin 30° = 100$ N.
- **Courbe bleue.** $200 \times \cos\alpha$ diminue : plus le banc est incliné, moins les roulements sont chargés.
- **Interprétation.** Tant que la courbe orange reste sous la ligne violette, le vérin tient.

**Le vérin se choisit avec le sinus, les roulements avec le cosinus** : partager la force en deux donne les deux cahiers des charges.

# Ce qu'il faut retenir

- Les côtés se nomment pour l'angle étudié : hypoténuse, côté adjacent, côté opposé.
- Trois quotients qui ne dépendent que de l'angle :
  - $\boldsymbol{\cos \widehat{A} = \dfrac{\text{adjacent}}{\text{hypoténuse}}}$
  - $\boldsymbol{\sin \widehat{A} = \dfrac{\text{opposé}}{\text{hypoténuse}}}$
  - $\boldsymbol{\tan \widehat{A} = \dfrac{\text{opposé}}{\text{adjacent}}}$
- Partager une force $F$ inclinée de $\theta$ : la part dans la direction voulue, puis la part perpendiculaire :
  - $\boldsymbol{F_{\parallel} = F \times \cos\theta}$
  - $\boldsymbol{F_{\perp} = F \times \sin\theta}$
- Retrouver un angle : touches Arccos, Arcsin, Arctan de la calculatrice, réglée en degrés.
- Image mentale : le triangle d'hypoténuse 1, dont les côtés de l'angle droit mesurent le cosinus et le sinus.
- À l'atelier : forces inclinées, rampes, chanfreins et fraisures, angles d'outils.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Partager une force inclinée | $F \times \cos\theta$ et $F \times \sin\theta$ | Exemple travaillé |
| Calculer une largeur à partir d'une profondeur | $\tan\alpha = \frac{\text{opposé}}{\text{adjacent}}$ | Exercice 1 |
| Retrouver un angle | touche Arctan, Arccos ou Arcsin, en degrés | Exercice 2 |
| Dimensionner un vérin | part le long du mouvement, puis marge | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Trigonométrie : tout le cours en vidéo](https://youtu.be/DfgUYXB5_jg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer un angle avec cosinus, sinus ou tangente](https://youtu.be/md7hgVVKVI0)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une longueur avec cosinus, sinus ou tangente](https://youtu.be/BscM5Iti3zI)
- [Yvan Monka — Cosinus, sinus, tangente (3ème)](https://www.youtube.com/results?search_query=yvan+monka+cosinus+sinus+tangente+3%C3%A8me)
- [YouTube — décomposer une force sur un plan incliné](https://www.youtube.com/results?search_query=d%C3%A9composer+une+force+plan+inclin%C3%A9)
- [Ilemaths — exercices de trigonométrie](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
