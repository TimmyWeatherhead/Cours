---
titre: Trigonométrie du triangle rectangle : cos, sin, tan
niveau: debutant
classe: 3ème
tags: [3eme, cosinus, sinus, tangente, angle, projection, effort incliné]
ordre: 1
resume: Décomposer un effort incliné ou une pente avec le cosinus, le sinus et la tangente du triangle rectangle, puis retrouver un angle à partir de deux longueurs.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : [radians et cercle trigonométrique](radians-cercle-trigo.md) → [formules d'addition](formules-addition.md) → [nombres complexes](nombres-complexes.md) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) · sert aussi au [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2)

# Ce que la notion représente

## Un effort incliné ne pousse pas tout droit

Quand on tire une caisse avec une poignée inclinée, une partie de l'effort la fait **avancer**, et une autre partie la **soulève**. Plus la poignée est relevée, moins l'effort sert à avancer. À l'atelier, c'est partout : un vérin monté de biais, un poids posé sur une rampe, un outil qui attaque la pièce en biais.

Pour savoir combien d'effort part dans chaque direction, on **décompose** l'effort en deux morceaux perpendiculaires. Les deux morceaux et l'effort forment un **triangle rectangle** : l'effort en est le plus grand côté, les morceaux sont les deux autres.

![Un effort F de 500 N incliné de 30° sur l'horizontale, décomposé en une partie horizontale de 433 N qui fait avancer et une partie verticale de 250 N qui soulève ; les trois flèches forment un triangle rectangle](img/trigo-triangle-decomposition.svg)

## Le triangle rectangle et ses trois côtés

Dans un triangle rectangle, le côté en face de l'angle droit est le plus long : c'est l'**hypoténuse**. Les deux autres côtés se nomment **par rapport à l'angle qu'on regarde**, ici l'angle $\hat{A}$ :

- le côté **adjacent** à $\hat{A}$ touche le sommet A, sans être l'hypoténuse ;
- le côté **opposé** à $\hat{A}$ est en face de A : il ne le touche pas.

Si on regarde l'autre angle aigu, $\hat{C}$, les deux noms s'**échangent** : le côté adjacent à $\hat{A}$ est opposé à $\hat{C}$ (dessin 2). C'est la source de la plupart des erreurs.

![1. Le triangle ABC rectangle en B, vu depuis l'angle A : hypoténuse AC, côté adjacent AB, côté opposé BC. 2. Le même triangle vu depuis l'angle C : l'hypoténuse ne change pas, mais adjacent et opposé s'échangent](img/trigo-triangle-cotes.svg)

## Trois rapports qui ne dépendent que de l'angle

Agrandir un triangle rectangle sans changer ses angles multiplie tous ses côtés par le même nombre (c'est [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)). Les **rapports** entre deux côtés, eux, ne changent pas : ils ne dépendent **que de l'angle**. On leur donne un nom : cosinus, sinus et tangente.

C'est ce qui les rend si utiles : connaître l'angle suffit pour connaître la proportion d'effort dans chaque direction, quelle que soit la taille de l'effort.

```mermaid
flowchart TB
    T["Triangle rectangle<br/>angle A choisi"] --> H["Hypoténuse<br/>le plus long"]
    T --> D["Adjacent<br/>touche A"]
    T --> O["Opposé<br/>en face de A"]
    D --> C["cos A =<br/>adjacent / hyp."]
    O --> S["sin A =<br/>opposé / hyp."]
    O --> TG["tan A =<br/>opposé / adjacent"]
```

> **À retenir** : le **cosinus** dit quelle part de l'effort va dans la direction voulue, le **sinus** quelle part va de côté. Un effort incliné de 30° ne pousse qu'à 87 % dans sa direction, car $\cos 30° \approx 0{,}87$.

# Les formules

## Cosinus : la part qui va dans la direction

$$\cos\hat{A} = \frac{\text{côté adjacent}}{\text{hypoténuse}}$$

Le cosinus est un nombre **sans unité**, entre 0 et 1 pour un angle aigu. Multiplié par l'hypoténuse, il redonne le côté adjacent : $\text{adjacent} = \text{hypoténuse} \times \cos\hat{A}$. Pour un effort $F$ incliné d'un angle $\theta$, la part utile vaut $F\cos\theta$.

## Sinus : la part qui va de côté

$$\sin\hat{A} = \frac{\text{côté opposé}}{\text{hypoténuse}}$$

De même, $\text{opposé} = \text{hypoténuse} \times \sin\hat{A}$, et la part perpendiculaire d'un effort vaut $F\sin\theta$.

**Ce que cela représente.** On prend un triangle rectangle dont l'hypoténuse mesure exactement **1**. Alors le côté adjacent mesure $\cos\hat{A}$ et le côté opposé $\sin\hat{A}$ : le cosinus et le sinus **sont** des longueurs (dessin 1). Quand l'angle grandit, le côté adjacent rétrécit et le côté opposé grandit (dessin 2). Et puisque c'est un triangle rectangle, Pythagore donne une relation toujours vraie :

$$\cos^2\hat{A} + \sin^2\hat{A} = 1$$

Par exemple, avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ :

$$0{,}866^2 + 0{,}5^2 \approx 0{,}75 + 0{,}25 = 1$$

![1. Un triangle rectangle d'hypoténuse 1 et d'angle 30° : le côté adjacent mesure cos 30° ≈ 0,87, le côté opposé sin 30° = 0,5. 2. Le même triangle pour 10°, 30°, 50° et 70° : plus l'angle grandit, plus le côté adjacent (cosinus) rétrécit et plus le côté opposé (sinus) grandit](img/trigo-triangle-unite.svg)

## Tangente : la pente

$$\tan\hat{A} = \frac{\text{côté opposé}}{\text{côté adjacent}} = \frac{\sin\hat{A}}{\cos\hat{A}}$$

La tangente compare les deux côtés de l'angle droit : c'est une **pente**, ce dont on monte quand on avance de 1.

**Ce que cela représente.** Sur une rampe, on avance de 1 à l'horizontale et on monte de $\tan\hat{A}$. À 45°, on monte autant qu'on avance : $\tan 45° = 1$. Plus l'angle approche de 90°, plus la pente devient raide et la tangente grande (dessin). Une pente de 10 %, notée sur les panneaux routiers, est une tangente de 0,1, soit un angle d'environ 5,7°.

![Une rampe : on avance de 1 et on monte de tan A. Pour 20°, la montée vaut 0,36 ; pour 45°, elle vaut 1 ; pour 60°, elle vaut 1,73](img/trigo-triangle-tangente.svg)

## Retrouver l'angle

Si on connaît deux côtés, on retrouve l'angle avec les touches $\arccos$, $\arcsin$ ou $\arctan$ de la calculatrice (souvent notées $\cos^{-1}$, $\sin^{-1}$, $\tan^{-1}$), **en mode degrés** :

$$\tan\hat{A} = 0{,}3 \iff \hat{A} = \arctan 0{,}3 \approx 16{,}7°$$

Valeurs à connaître :

| Angle | 30° | 45° | 60° |
|---|---|---|---|
| $\cos$ | $\frac{\sqrt{3}}{2} \approx 0{,}87$ | $\frac{\sqrt{2}}{2} \approx 0{,}71$ | $0{,}5$ |
| $\sin$ | $0{,}5$ | $\frac{\sqrt{2}}{2} \approx 0{,}71$ | $\frac{\sqrt{3}}{2} \approx 0{,}87$ |
| $\tan$ | $\approx 0{,}58$ | $1$ | $\approx 1{,}73$ |

| Rapport | Ce qu'il donne | Exemple GMP |
|---|---|---|
| $\cos\hat{A}$ | part **le long** de la direction voulue | effort utile d'un vérin incliné |
| $\sin\hat{A}$ | part **perpendiculaire** | effort repris par le guidage |
| $\tan\hat{A}$ | pente : montée pour une avancée de 1 | chanfrein, fraisure, rampe |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore<br/>(fil 2)"] --> N["cos, sin, tan<br/>triangle rectangle"]
    T["Thalès<br/>(fil 2)"] --> N
    N --> R["Radians et<br/>cercle trigo"]
    N --> PS["Produit scalaire<br/>(fil 2)"]
    R --> V["Complexes,<br/>vibrations"]
```

[Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) reliait les trois **longueurs** d'un triangle rectangle ; [Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) disait que les proportions ne changent pas quand on agrandit. La trigonométrie ajoute l'**angle** : avec un seul côté et un angle, on retrouve tout le triangle.

La suite du fil étend cette idée. Le [cercle trigonométrique](radians-cercle-trigo.md) fait tourner l'hypoténuse de longueur 1 au-delà de 90° ; le [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) généralise $F\cos\theta$ à deux vecteurs quelconques ; les [nombres complexes](nombres-complexes.md) et les [vibrations](transmissions-engrenages-vibrations.md) font tourner l'angle avec le temps.

# Exemple travaillé

**Tirer une caisse avec une poignée inclinée.** Un opérateur tire une caisse avec un effort de 500 N, par une poignée inclinée de 30° sur l'horizontale. Quelle part de l'effort fait avancer la caisse, et quelle part la soulève ?

**Étape 1, repérer le triangle.** L'effort de 500 N est l'**hypoténuse** (dessin du début). La part horizontale est le côté **adjacent** à l'angle de 30° ; la part verticale est le côté **opposé**.

**Étape 2, la part qui fait avancer.** Adjacent = hypoténuse × cosinus :

$$F_h = 500 \times \cos 30° \approx 500 \times 0{,}866 \approx 433 \text{ N}$$

**Étape 3, la part qui soulève.** Opposé = hypoténuse × sinus :

$$F_v = 500 \times \sin 30° = 500 \times 0{,}5 = 250 \text{ N}$$

**Étape 4, vérifier avec Pythagore.** Les deux parts sont les côtés de l'angle droit :

$$\sqrt{433^2 + 250^2} = \sqrt{187\,489 + 62\,500} = \sqrt{249\,989} \approx 500 \text{ N} \;✓$$

**Étape 5, et si on change l'angle ?** On trace les deux parts pour tous les angles de 0° à 90°.

![Les courbes de la part horizontale 500 cos θ (bleu) et de la part verticale 500 sin θ (orange) pour θ de 0° à 90° ; en 30°, 433 N et 250 N ; les deux courbes se croisent en 45° à 354 N](img/trigo-triangle-graphe-ex.svg)

**Sur le graphe.** À 0°, la poignée est horizontale : tout l'effort fait avancer ($500 \cos 0° = 500$ N) et rien ne soulève ($500 \sin 0° = 0$). À 90°, c'est l'inverse. Entre les deux, la part horizontale (bleu) descend et la part verticale (orange) monte. En 30°, on lit nos valeurs, 433 N et 250 N. Les deux courbes se croisent en 45°, où les deux parts sont égales :

$$500 \times \cos 45° = 500 \times \frac{\sqrt{2}}{2} \approx 354 \text{ N}$$

La courbe bleue descend lentement au début : entre 0° et 30°, on ne perd que $500 - 433 = 67$ N. Relever un peu la poignée coûte peu ; la relever beaucoup coûte cher.

# Pièges classiques

> **Piège classique** : confondre adjacent et opposé. Tout dépend de l'angle qu'on regarde : le côté adjacent à $\hat{A}$ est l'opposé de $\hat{C}$ (dessin des côtés). Avant d'écrire un rapport, nomme les trois côtés **pour l'angle choisi**.

> **Piège n°2** : prendre un cosinus pour un angle. $\cos 30° \approx 0{,}87$ est un **rapport sans unité**, pas un angle de 0,87°. Pour revenir à l'angle, on utilise $\arccos$ : $\arccos 0{,}87 \approx 30°$.

> **Piège n°3** : calculer en radians sans le savoir. Si la calculatrice est en mode radians, $\cos 30$ donne $0{,}154$ au lieu de $0{,}866$. Contrôle rapide : $\cos 60$ doit donner exactement $0{,}5$ en degrés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Largeur d'une fraisure

Une fraisure est le logement conique d'une vis à tête fraisée. Son demi-angle vaut 45° et sa profondeur 3 mm. De combien s'élargit-elle de chaque côté, à la surface ? Même question avec un demi-angle de 30°.

**Solution**

1. **Repérer le triangle.** Dans la coupe, le flanc de la fraisure forme un triangle rectangle : la profondeur (3 mm) est le côté **adjacent** au demi-angle, l'élargissement est le côté **opposé**. Le rapport des deux est une tangente :

   $$\tan\alpha = \frac{\text{élargissement}}{\text{profondeur}} \qquad \text{donc} \qquad \text{élargissement} = 3 \times \tan\alpha$$

2. **À 45°.** $\tan 45° = 1$ :

   $$3 \times 1 = 3 \text{ mm}$$

3. **À 30°.** $\tan 30° \approx 0{,}577$ :

   $$3 \times 0{,}577 \approx 1{,}73 \text{ mm}$$

   Une fraisure plus pointue (30°) s'élargit moins vite qu'une fraisure à 45°.

![1. Coupe d'une fraisure de profondeur 3 mm et de demi-angle α : l'élargissement est le côté opposé. 2. La courbe de l'élargissement 3 tan α pour α de 0° à 60° : 1,73 mm à 30°, 3 mm à 45°, 5,2 mm à 60°](img/trigo-triangle-graphe-ex1.svg)

**Sur le graphe.** La courbe exacte $3\tan\alpha$ part de 0 (une fraisure de demi-angle nul serait un simple trou droit) et monte de plus en plus vite. On lit 1,73 mm à 30° et 3 mm à 45°. À 60°, $3 \times \tan 60° \approx 3 \times 1{,}732 \approx 5{,}2$ mm : la tangente grandit vite quand l'angle approche de 90°, et une fraisure très ouverte devient très large.

## Exercice 2 — Angle d'une rampe de chargement

Une rampe permet de monter un chariot sur un quai de 1,2 m de haut. Elle part à 4 m du quai, à l'horizontale.

1. Calculer l'angle de la rampe.
2. Calculer sa longueur.
3. Les chariots de l'atelier ne montent pas au-delà de 20° : la rampe convient-elle ?

**Solution**

1. **Angle.** On connaît le côté opposé à l'angle (la hauteur, 1,2 m) et le côté adjacent (l'avancée, 4 m) : c'est une tangente.

   $$\tan\alpha = \frac{1{,}2}{4} = 0{,}3$$

   $$\alpha = \arctan 0{,}3 \approx 16{,}7°$$

2. **Longueur.** La rampe est l'hypoténuse. Par Pythagore :

   $$L = \sqrt{4^2 + 1{,}2^2} = \sqrt{16 + 1{,}44} = \sqrt{17{,}44} \approx 4{,}18 \text{ m}$$

   Contrôle par le cosinus :

   $$L = \frac{4}{\cos 16{,}7°} \approx \frac{4}{0{,}958} \approx 4{,}18\text{ m} \;✓$$

3. **Contrôle.** $16{,}7° < 20°$ : la rampe convient. La limite de 20° correspond à une pente $\tan 20° \approx 0{,}36$, soit une hauteur de $4 \times 0{,}36 \approx 1{,}46$ m pour la même avancée.

![La courbe de la pente tan α pour α de 0° à 30° : la pente 0,3 correspond à 16,7°, et l'angle limite 20° à une pente de 0,36](img/trigo-triangle-graphe-ex2.svg)

**Sur le graphe.** On lit la courbe de $\tan\alpha$ **à l'envers** : on part de la pente 0,3 sur l'axe vertical, on rejoint la courbe, et on descend sur l'axe des angles : 16,7°. C'est exactement ce que fait la touche $\arctan$. La limite des chariots, 20°, est plus à droite, à la pente 0,36 : il reste de la marge.

## Exercice 3 — Retenir un chariot sur un banc incliné (exercice pivot : conception)

**Énoncé.** Un banc d'essai est incliné de 20°. Un chariot de 200 N (son poids, vertical) y est retenu par un vérin **parallèle au plan incliné**. Les roulements du chariot reprennent l'effort perpendiculaire au plan.

![Le banc incliné de 20° : le chariot, son poids P = 200 N vertical, décomposé en une part le long du plan, P sin 20° ≈ 68 N, retenue par le vérin, et une part perpendiculaire au plan, P cos 20° ≈ 188 N, reprise par les roulements ; l'angle de 20° se retrouve entre le poids et la perpendiculaire au plan](img/trigo-triangle-banc.svg)

1. Quelle part du poids le vérin doit-il retenir ?
2. Quelle part s'appuie sur les roulements ?
3. Le vérin développe 100 N. Convient-il à 20° ? Jusqu'à quel angle peut-on incliner le banc ?

**Solution**

1. **Le long du plan.** L'angle entre le poids (vertical) et la perpendiculaire au plan vaut aussi 20° : deux angles dont les côtés sont perpendiculaires deux à deux sont égaux (dessin). Dans le triangle des efforts, la part le long du plan est **opposée** à cet angle :

   $$F_{\text{vérin}} = 200 \times \sin 20° \approx 200 \times 0{,}342 \approx 68{,}4 \text{ N}$$

2. **Perpendiculaire au plan.** C'est le côté **adjacent** :

   $$F_{\text{roulements}} = 200 \times \cos 20° \approx 200 \times 0{,}940 \approx 187{,}9 \text{ N}$$

   Contrôle : $68{,}4^2 + 187{,}9^2 \approx 4\,679 + 35\,306 = 39\,985 \approx 200^2$ ✓.

3. **Le vérin.** À 20°, $68{,}4 < 100$ N : il tient. L'angle limite est celui où la part le long du plan atteint 100 N :

   $$200 \times \sin\alpha = 100 \iff \sin\alpha = 0{,}5 \iff \alpha = 30°$$

   À 30°, le vérin travaille à sa limite, **sans aucune marge**. En pratique, on choisit un actionneur 1,5 à 2 fois plus fort que l'effort calculé : pour un banc réglable jusqu'à 30°, il faut un vérin de 150 à 200 N.

![Les courbes de la part retenue par le vérin, 200 sin α (orange), et de la part sur les roulements, 200 cos α (bleu), pour α de 0° à 60° ; en 20°, 68,4 N et 187,9 N ; la ligne des 100 N du vérin coupe la courbe orange en 30°](img/trigo-triangle-graphe-ex3.svg)

**Sur le graphe.** La courbe orange, $200\sin\alpha$, est l'effort que le vérin doit retenir ; elle monte avec l'angle. La ligne violette à 100 N est la force du vérin : tant que la courbe orange reste dessous, il tient. Elles se croisent en 30°. La courbe bleue, $200\cos\alpha$, descend : plus le banc est incliné, moins les roulements sont chargés.

**Le vérin se choisit avec le sinus, les roulements avec le cosinus** : la décomposition fixe les deux cahiers des charges.

# Ce qu'il faut retenir

- Les côtés se nomment pour l'angle choisi : hypoténuse, adjacent, opposé.
- Trois rapports qui ne dépendent que de l'angle :
  - $\boldsymbol{\cos\hat{A} = \dfrac{\text{adjacent}}{\text{hypoténuse}}}$
  - $\boldsymbol{\sin\hat{A} = \dfrac{\text{opposé}}{\text{hypoténuse}}}$
  - $\boldsymbol{\tan\hat{A} = \dfrac{\text{opposé}}{\text{adjacent}}}$
- Décomposer un effort $F$ incliné de $\theta$ :
  - $\boldsymbol{F\cos\theta}$ dans la direction voulue
  - $\boldsymbol{F\sin\theta}$ perpendiculairement
- Pythagore relie les deux :
  - $\boldsymbol{\cos^2\hat{A} + \sin^2\hat{A} = 1}$
- Image mentale : le triangle d'hypoténuse 1, dont les côtés sont le cosinus et le sinus.
- En GMP : efforts inclinés, rampes, chanfreins et fraisures, angles d'outils.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décomposer un effort incliné | $F\cos\theta$ et $F\sin\theta$ | Exemple travaillé |
| Calculer une largeur à partir d'une profondeur | $\tan\alpha = \frac{\text{opposé}}{\text{adjacent}}$ | Exercice 1 |
| Retrouver un angle | $\arctan$, $\arccos$, $\arcsin$ en degrés | Exercice 2 |
| Dimensionner un vérin | part le long du mouvement, puis marge | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Cosinus, sinus, tangente (3ème)](https://www.youtube.com/results?search_query=yvan+monka+cosinus+sinus+tangente+3%C3%A8me)
- [YouTube — décomposer une force sur un plan incliné](https://www.youtube.com/results?search_query=d%C3%A9composer+une+force+plan+inclin%C3%A9)
- [Ilemaths — exercices de trigonométrie](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
