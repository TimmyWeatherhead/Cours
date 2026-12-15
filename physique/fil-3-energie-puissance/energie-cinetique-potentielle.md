---
id: Timmy-PHY-ENE-ECIN-001
titre: Énergie cinétique, énergie mécanique et conservation
niveau: intermediaire
classe: Première
tags: [premiere, énergie cinétique, théorème de l'énergie cinétique, énergie mécanique, conservation, frottement]
ordre: 3
resume: L'énergie cinétique Ec = ½ m v² varie de la somme des travaux des forces (théorème de l'énergie cinétique). L'énergie mécanique Em = Ec + Epp se conserve si seules des forces conservatives travaillent ; les frottements la font diminuer, et l'énergie perdue part en chaleur.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [travail d'une force et énergie potentielle](travail-energie.md) (1ère), [mouvement rectiligne uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (fil 2) · outil maths : [racine carrée et second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [puissance et rendement](puissance-rendement.md) (Tle), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT)

# Ce que la notion représente

## L'énergie cinétique, l'énergie du mouvement

<!-- zone-niveau energie-cinetique : 3ème → Première -->
::: niveau 3ème
Un objet de masse $m$ qui se déplace à la vitesse $v$ possède une **énergie cinétique** $E_c$ : c'est l'énergie liée à son mouvement, exprimée en joules (J). C'est aussi l'énergie qu'il faudra lui retirer pour l'arrêter : celle que dissipent les freins d'un chariot, celle qu'un carter de protection doit absorber si un outil se brise.

Elle se calcule avec la relation $E_c = \frac{1}{2} \times m \times v^2$, la masse en kilogrammes (kg) et la vitesse en mètres par seconde (m/s). Exemple du cours : une pièce de 2 kg qui file à 2 m/s a une énergie cinétique de

$$E_c = \frac{1}{2} \times 2 \times 2^2 = 4 \text{ J}$$

À 4 m/s, elle a

$$E_c = \frac{1}{2} \times 2 \times 4^2 = 16 \text{ J}$$

La vitesse a été multipliée par 2, l'énergie par 4 : l'énergie cinétique dépend du **carré** de la vitesse.
:::

::: niveau Seconde
Un système de masse $m$, modélisé par un point, dont la vitesse a pour valeur $v$, possède une **énergie cinétique** $E_c$, en joules (J). C'est l'énergie qu'il faudra lui retirer pour l'arrêter : celle que dissipent les freins d'un chariot, celle qu'un carter de protection doit absorber si un outil se brise.

Au collège, on a vu la relation $E_c = \frac{1}{2} \, m \, v^2$, avec $m$ en kg et $v$ en m/s. Exemple du cours : une pièce de 2 kg a une énergie cinétique de 4 J à 2 m/s et de 16 J à 4 m/s ; deux fois plus vite, c'est quatre fois plus d'énergie, car l'énergie dépend du **carré** de la vitesse. La valeur $v$ est celle du vecteur vitesse étudié en Seconde. Le programme de Seconde n'étudie pas l'énergie en mécanique : en Première, on utilisera l'énergie cinétique pour faire des bilans, en comparant l'énergie cinétique d'un objet en deux points de sa trajectoire.
:::

::: niveau Première
Un objet de masse $m$ qui se déplace à la vitesse $v$ possède une **énergie cinétique** $E_c$. C'est l'énergie qu'il faudra lui retirer pour l'arrêter : celle que dissipent les freins d'un chariot, celle qu'un carter de protection doit absorber si un outil se brise.

En 3ème, on a vu qu'elle dépend du **carré** de la vitesse. En Première, on l'utilise pour faire des bilans : on compare l'énergie cinétique d'un objet en deux points de sa trajectoire.
:::

![Parabole Ec = v² pour une pièce de 2 kg : 4 J à 2 m/s, 16 J à 4 m/s](img/ecp-ec.svg)

::: facile
Un objet qui bouge a une **énergie cinétique**.
Plus il va vite, plus cette énergie est grande.
2 fois plus vite, c'est 4 fois plus d'énergie.
Pour arrêter l'objet, il faut lui retirer cette énergie.
:::

## Le théorème de l'énergie cinétique

<!-- zone-niveau theoreme-energie-cinetique : 3ème → Première -->
::: niveau 3ème
Une force peut donner de l'énergie à un objet qui se déplace, ou lui en retirer. Quand elle pousse dans le sens du mouvement, elle lui en donne, et l'objet va plus vite ; quand elle s'oppose au mouvement, comme celle des freins, elle lui en retire, et l'objet ralentit. Si l'énergie donnée par une force est exactement reprise par une autre, la vitesse ne change pas.

Pour une force de valeur constante, dirigée selon le déplacement, l'énergie transférée se calcule en multipliant la valeur de la force, en newtons (N), par la distance parcourue, en mètres : le résultat est en joules. Exemple du cours (exercice 3) : un chariot de 300 kg roule à 1,5 m/s ; son énergie cinétique vaut

$$E_c = \frac{1}{2} \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

Une force de freinage de 150 N lui retire 150 J à chaque mètre parcouru : il s'arrête quand les 337,5 J sont retirés, après $337{,}5 \div 150 = 2{,}25$ m.

L'énergie transférée par une force s'appelle le **travail** de cette force, et la règle « la variation de l'énergie cinétique est égale à la somme des travaux des forces » s'appelle le **théorème de l'énergie cinétique**. Le travail d'une force et ce théorème ne sont pas au programme de 3e : ils sont étudiés en Première.
:::

::: niveau Seconde
En Seconde, le principe d'inertie a montré que la vitesse d'un système change quand les forces qui s'exercent sur lui ne se compensent pas. On peut le dire aussi avec l'énergie : une force dont le point d'application se déplace transfère de l'énergie au système. Ce transfert s'appelle le **travail** de la force, noté $W$, en joules. Pour une force constante dirigée selon le déplacement, il vaut la valeur de la force multipliée par la longueur du déplacement : il est compté positivement si la force est dans le sens du mouvement (travail **moteur**), négativement si elle s'y oppose (travail **résistant**). Une force perpendiculaire au déplacement, comme le poids d'un chariot qui roule sur un sol horizontal, ne travaille pas.

Le **théorème de l'énergie cinétique** dit où va cette énergie : entre deux points $A$ et $B$, la variation de l'énergie cinétique d'un objet est égale à la somme des travaux de toutes les forces qui s'exercent sur lui. Si la somme des travaux est positive, l'objet accélère ; si elle est négative, il ralentit ; si elle est nulle, comme lorsque les forces se compensent, sa vitesse ne change pas. Exemple du cours (exercice 3) : un chariot de 300 kg qui roule à 1,5 m/s a une énergie cinétique de 337,5 J ; une force de freinage de 150 N, opposée au mouvement, a un travail de $-150$ J par mètre parcouru, et le chariot s'arrête après $337{,}5 \div 150 = 2{,}25$ m. Le travail d'une force et ce théorème ne sont pas au programme de Seconde : ils sont étudiés en Première, où le travail s'écrit avec le produit scalaire de la force et du déplacement.
:::

::: niveau Première
Le cours précédent a montré qu'une force transfère de l'énergie par son **travail**. Le **théorème de l'énergie cinétique** dit où va cette énergie : entre deux points $A$ et $B$, la variation de l'énergie cinétique d'un objet est égale à la somme des travaux de toutes les forces qui s'exercent sur lui.

Si la somme des travaux est positive, l'objet accélère ; si elle est négative, il ralentit ; si elle est nulle, sa vitesse ne change pas. On retrouve la caisse du cours précédent, montée à vitesse constante : le travail de l'opérateur compensait exactement celui du poids.
:::

![Chariot poussé de A à B : sa vitesse passe de vA à vB ; Ec(B) − Ec(A) = W(F) + W(P) + W(R), avec W(P) = W(R) = 0 sur un sol horizontal](img/ecp-tec.svg)

::: facile
Les forces donnent de l'énergie à l'objet, ou en prennent.
Si elles en donnent, l'objet va plus vite.
Si elles en prennent, l'objet ralentit.
:::

## L'énergie mécanique et sa conservation

<!-- zone-niveau energie-mecanique : 3ème → Première -->
::: niveau 3ème
Un objet placé en hauteur possède une énergie liée à sa position, appelée **énergie potentielle** : plus il est haut, plus elle est grande. Pendant une chute, elle se convertit en énergie cinétique : l'objet perd de la hauteur et gagne de la vitesse. Comme l'énergie se conserve, la somme des deux reste **constante** s'il n'y a pas de frottement ; cette somme s'appelle l'**énergie mécanique**.

Exemple du cours : un mouton de presse de 8 kg est levé à 0,50 m, puis lâché sans vitesse. Son énergie potentielle se calcule en multipliant son poids, $P = m \times g = 8 \times 9{,}81 = 78{,}48$ N, par sa hauteur : $78{,}48 \times 0{,}50 = 39{,}24$ J. Au départ, il n'a que cette énergie de position ; après 0,25 m de chute, il a 19,62 J d'énergie potentielle et 19,62 J d'énergie cinétique ; à l'impact, 39,24 J d'énergie cinétique. La somme vaut toujours 39,24 J. Ce calcul de l'énergie potentielle et le nom d'énergie mécanique ne sont pas au programme de 3e : ils sont étudiés en Première.
:::

::: niveau Seconde
Un système placé près de la surface de la Terre possède une **énergie potentielle de pesanteur** $E_{pp}$, qui dépend de son altitude $z$ : plus il est haut, plus elle est grande. Elle vaut $E_{pp} = m \, g \, z$, en joules, l'altitude $z$ étant mesurée sur un axe vertical vers le haut, depuis une origine choisie. L'**énergie mécanique** est la somme $E_m = E_c + E_{pp}$. Pendant une chute libre, étudiée en Seconde, seul le poids agit : l'énergie potentielle se convertit en énergie cinétique, et leur somme reste **constante**.

Exemple du cours : un mouton de presse de 8 kg, lâché sans vitesse à 0,50 m au-dessus du point d'impact, a au départ $E_{pp} = 8 \times 9{,}81 \times 0{,}50 = 39{,}24$ J ; après 0,25 m de chute, 19,62 J d'énergie potentielle et 19,62 J d'énergie cinétique ; à l'impact, 39,24 J d'énergie cinétique. Le poids est une force **conservative** : son travail ne dépend que des positions de départ et d'arrivée, pas du chemin suivi. L'énergie potentielle de pesanteur, l'énergie mécanique et les forces conservatives ne sont pas au programme de Seconde : elles sont étudiées en Première.
:::

::: niveau Première
L'**énergie mécanique** d'un objet est la somme de son énergie cinétique et de son énergie potentielle de pesanteur. Pendant une chute sans frottement, seule une force conservative travaille : le poids. L'énergie potentielle se convertit alors en énergie cinétique, et leur somme reste **constante**.
:::

![Chute du mouton de 8 kg depuis 0,50 m : à chaque instant, Epp diminue, Ec augmente, et leur somme reste égale à 39,24 J](img/ecp-echange.svg)

<!-- zone-niveau frottements : 3ème → Première -->
::: niveau 3ème
Avec des frottements, ce n'est plus vrai. Les frottements s'opposent au mouvement : ils retirent de l'énergie à l'objet, et cette énergie part en **chaleur**. L'énergie se conserve toujours, mais une partie change de forme et chauffe les pièces.

Exemple du cours (exercice 2) : une pièce de 5 kg part sans vitesse du haut d'une glissière de 1,2 m de dénivelé. En haut, son énergie potentielle vaut $5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Sans frottement, elle arriverait en bas avec 58,86 J d'énergie cinétique ; le frottement de la glissière lui retire 8 J, il ne lui reste que $58{,}86 - 8 = 50{,}86$ J, et les 8 J ont chauffé la glissière et la pièce. C'est un bilan énergétique, comme au collège : l'énergie de départ se partage entre l'énergie utile (ici l'énergie cinétique) et l'énergie perdue en chaleur. Le calcul de l'énergie retirée par une force de frottement, son travail, est étudié en Première.
:::

::: niveau Seconde
Avec des frottements, ce n'est plus vrai. La force de frottement s'oppose au déplacement : son travail, l'énergie qu'elle transfère, est **résistant**, c'est-à-dire négatif. Elle retire de l'énergie mécanique, qui part en **chaleur**.

Exemple du cours (exercice 2) : une pièce de 5 kg part sans vitesse du haut d'une glissière de 1,2 m de dénivelé, avec $E_{pp} = 5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Le frottement de la glissière a un travail de $-8$ J sur la descente : en bas, l'énergie cinétique vaut $58{,}86 - 8 = 50{,}86$ J au lieu de 58,86 J. La variation de l'énergie mécanique, ici $-8$ J, est égale au travail des forces non conservatives, comme le frottement. Ce bilan n'est pas au programme de Seconde : il est étudié en Première.
:::

::: niveau Première
Avec des frottements, ce n'est plus vrai. Les frottements ont un travail résistant : ils retirent de l'énergie mécanique, qui part en **chaleur**. La variation de l'énergie mécanique est alors égale au travail des forces non conservatives.
:::

![Pièce de 5 kg au bas d'un plan incliné : sans frottement, 58,86 J d'Epp deviennent 58,86 J d'Ec ; avec frottement, il ne reste que 50,86 J, et 8 J partent en chaleur](img/ecp-pertes.svg)

> **À retenir** : la somme des travaux fait varier l'énergie cinétique. Sans frottement, l'énergie mécanique se conserve ; avec frottement, elle diminue, et la différence part en chaleur.

::: facile
On ajoute l'énergie du mouvement et l'énergie de la hauteur.
On obtient l'**énergie mécanique**.
Sans frottement, elle reste la même.
Avec frottement, une part se perd en chaleur.
:::

```mermaid
flowchart TB
    A["Énergie mécanique au départ<br/>Em = Ec + Epp"] --> Q{"Des forces non<br/>conservatives travaillent ?"}
    Q -->|"non"| C["Em constante :<br/>Epp devient Ec"]
    Q -->|"oui, frottements"| D["Em diminue :<br/>ΔEm = W(f) < 0"]
    D --> H["Chaleur"]
```

# Les formules

## Énergie cinétique et théorème de l'énergie cinétique

L'énergie cinétique d'un objet de masse $m$ en translation à la vitesse $v$ vaut :

$$E_c = \frac{1}{2} \, m \, v^2$$

Le théorème de l'énergie cinétique s'écrit, entre deux points $A$ et $B$ :

$$\Delta E_c = E_c(B) - E_c(A) = \sum W_{AB}(\vec{F})$$

**Ce que cela représente.**

- **Données.** Un chariot de 300 kg qui roule à 1,5 m/s et une force de freinage constante de 150 N.
- **Méthode.** L'énergie cinétique finale est nulle : $0 - \dfrac{1}{2} \, m \, v^2 = -F \, d$, soit $0 - \dfrac{1}{2} \times 300 \times 1{,}5^2 = -150 \times d$.
- **Résultat.** $d = 2{,}25$ m : la force de freinage retire 150 J par mètre parcouru.
- **Interprétation.** À vitesse doublée, l'énergie à dissiper est quatre fois plus grande, donc, à force de freinage égale, la distance de freinage aussi.

## Énergie mécanique

L'énergie mécanique est la somme des deux énergies :

$$E_m = E_c + E_{pp} = \frac{1}{2} \, m \, v^2 + m \, g \, z$$

Si seules des forces conservatives travaillent, comme le poids, l'énergie mécanique se conserve :

$$\Delta E_m = 0$$

Sinon, sa variation est égale à la somme des travaux des forces non conservatives, comme les frottements :

$$\Delta E_m = \sum W_{AB}(\vec{F}_{\text{nc}})$$

**Ce que cela représente.**

- **Données.** Un objet qui tombe d'une hauteur $h$ sans vitesse initiale et sans frottement.
- **Méthode.** On écrit la conservation entre le départ et l'impact : $m \, g \, h = \dfrac{1}{2} \, m \, v^2$.
- **Résultat.** On isole $v$ : $v = \sqrt{2 \, g \, h}$, qui ne dépend pas de la masse.
- **Interprétation.** Pour une hauteur quatre fois plus grande, la vitesse d'impact n'est que deux fois plus grande.

![Courbe v = √(2 g h) : ≈ 1,98 m/s pour 0,2 m, ≈ 3,96 m/s pour 0,8 m](img/ecp-graphe-ex1.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $E_c$ | énergie cinétique, en J | pièce qui file sur un convoyeur |
| $v$ | vitesse, en m/s | 1,5 m/s pour un chariot |
| $E_{pp}$ | énergie potentielle de pesanteur, en J | mouton levé avant la frappe |
| $E_m$ | énergie mécanique, en J | somme $E_c + E_{pp}$ |
| $\sum W$ | somme des travaux des forces, en J | traction, poids, frottements |
| $\vec{F}_{\text{nc}}$ | force non conservative | frottement, freinage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Travail d'une force<br/>(1ère)"] --> N["Énergie cinétique,<br/>énergie mécanique (1ère)"]
    K["Chute libre<br/>(fil 2, 1ère)"] --> N
    N --> R["Puissance et<br/>rendement (Tle)"]
    N --> D["Dynamique du solide<br/>Ec = ½ J ω² (BUT)"]
    click T href "travail-energie.md"
    click K href "../fil-2-mouvement/mrua-chute-libre.md"
    click R href "puissance-rendement.md"
    click D href "../fil-2-mouvement/dynamique-solide.md"
```

Le [travail](travail-energie.md) chiffrait l'énergie transférée par chaque force ; le théorème de l'énergie cinétique dit ce qu'elle devient. La vitesse d'impact $v = \sqrt{2 \, g \, h}$ se retrouve ici sans équation horaire, alors que la [chute libre](../fil-2-mouvement/mrua-chute-libre.md) du fil 2 l'obtenait en éliminant le temps.

En Terminale, on s'intéresse au **rythme** auquel l'énergie passe : c'est la [puissance](puissance-rendement.md). Au BUT, la [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) étend l'énergie cinétique aux pièces en rotation, avec le moment d'inertie.

# Exemple travaillé

**Un mouton de presse de masse 8 kg est lâché sans vitesse et tombe de 0,50 m avant de frapper le porte-outil.** On néglige d'abord les frottements du guidage. On cherche la vitesse d'impact. L'axe $z$ est vertical vers le haut, avec l'origine au point d'impact.

**Étape 1, énergie mécanique au départ.** Le mouton est immobile à $z = 0{,}50$ m :

$$E_m(A) = 0 + m \, g \, z_A = 8 \times 9{,}81 \times 0{,}50 = 39{,}24 \text{ J}$$

**Étape 2, conservation.** Seul le poids travaille : l'énergie mécanique se conserve. À l'impact, $z = 0$, donc toute l'énergie est cinétique : $E_c(B) = 39{,}24$ J.

**Étape 3, vitesse d'impact.**

La hauteur de chute est $h = z_A = 0{,}50$ m :

$$v = \sqrt{2 \, g \, h} = \sqrt{2 \times 9{,}81 \times 0{,}50} = \sqrt{9{,}81} \approx 3{,}13 \text{ m/s}$$

**Étape 4, vérification.** On recalcule l'énergie cinétique avec $v^2 = 9{,}81$ :

$$E_c = \frac{1}{2} \, m \, v^2 = \frac{1}{2} \times 8 \times 9{,}81 = 39{,}24 \text{ J}$$

On retrouve l'énergie de départ ✓.

**Avec frottement.** Si le guidage prélève 2 J, l'énergie mécanique diminue de 2 J : il reste $E_c = 39{,}24 - 2 = 37{,}24$ J à l'impact, et $v = \sqrt{2 \, E_c / m} = \sqrt{2 \times 37{,}24 / 8} \approx 3{,}05$ m/s.

![Mouton de 8 kg : Epp décroît de 39,24 J à 0, Ec croît de 0 à 39,24 J, Em reste constante ; v ≈ 3,13 m/s à l'impact](img/ecp-graphe-ex.svg)

**Sur le graphe.**

- **Droite violette.** L'énergie potentielle diminue linéairement avec la hauteur de chute.
- **Droite orange.** L'énergie cinétique augmente du même nombre de joules.
- **Interprétation.** La droite verte, l'énergie mécanique, reste horizontale : l'énergie change de forme sans se perdre.

# Pièges classiques

> **Piège classique** : croire que doubler la vitesse double l'énergie. $E_c$ dépend du **carré** de la vitesse : deux fois plus vite, c'est quatre fois plus d'énergie à dissiper, et quatre fois plus de distance de freinage à force égale.

> **Piège n°2** : écrire la conservation de l'énergie mécanique avec des frottements. Dès qu'un frottement travaille, $E_m$ **diminue**. Écrire qu'elle se conserve donne des vitesses trop grandes.
>
> Le bon réflexe : faire l'inventaire des forces, et se demander lesquelles travaillent.

> **Piège n°3** : changer de référence d'altitude en cours de calcul. $E_{pp}$ dépend du zéro choisi. On le fixe une fois pour toutes, souvent au point le plus bas, et on s'y tient.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La pièce qui tombe d'un établi

Une pièce de masse 2 kg tombe sans vitesse initiale d'un établi haut de 0,8 m. On néglige les frottements de l'air.

1. Établir l'expression de la vitesse d'impact en fonction de $g$ et de $h$.
2. Calculer la vitesse d'impact et l'énergie cinétique à l'impact.
3. Avec quelle vitesse tomberait-elle d'une hauteur quatre fois plus petite ?

**Solution**

1. La conservation de l'énergie mécanique entre le départ et l'impact donne $v = \sqrt{2 \, g \, h}$ (voir la démonstration).

2. Application numérique :

   $$v = \sqrt{2 \times 9{,}81 \times 0{,}8} = \sqrt{15{,}696} \approx 3{,}96 \text{ m/s}$$

   L'énergie cinétique à l'impact est égale à l'énergie potentielle de départ : $E_c = 2 \times 9{,}81 \times 0{,}8 \approx 15{,}70$ J.

3. Pour $h' = 0{,}2$ m, la hauteur est divisée par 4 et la vitesse par $\sqrt{4} = 2$ : $v' \approx 1{,}98$ m/s.

::: demonstration

**Données.** $m = 2$ kg ; $h = 0{,}8$ m ; $g = 9{,}81$ N/kg ; vitesse initiale nulle ; pas de frottement.

**Système.** La pièce, dans le référentiel de l'atelier. Seul le poids travaille : l'énergie mécanique se conserve.

:::: calcul Vitesse d'impact après une chute
- [3] On prend l'origine de l'altitude au sol et on écrit la conservation entre le départ $A$ et l'impact $B$ :

  $$E_c(A) + E_{pp}(A) = E_c(B) + E_{pp}(B)$$

- [4] Au départ, la vitesse est nulle, donc $E_c(A) = 0$, et $z_A = h$, donc $E_{pp}(A) = m \, g \, h$ ; à l'impact, $z_B = 0$, donc $E_{pp}(B) = 0$.
- [2] Il reste une égalité entre l'énergie potentielle de départ et l'énergie cinétique d'arrivée :

  $$m \, g \, h = \frac{1}{2} \, m \, v^2$$

- [4] On divise les deux membres par $m$, non nulle, puis on les multiplie par 2 :

  $$v^2 = 2 \, g \, h$$

- [4] La vitesse est positive, donc on garde la racine carrée positive :

  $$v = \sqrt{2 \, g \, h}$$

- [1] Application numérique :

  $$v = \sqrt{2 \times 9{,}81 \times 0{,}8} = \sqrt{15{,}696} \approx 3{,}96 \text{ m/s}$$

::::

**Énergie cinétique à l'impact.** Elle est égale à l'énergie potentielle de départ :

$$E_c(B) = m \, g \, h = 2 \times 9{,}81 \times 0{,}8 = 15{,}696 \text{ J} \approx 15{,}70 \text{ J}$$

**Hauteur divisée par 4.** On remplace $h$ par $\dfrac{h}{4}$ dans la formule :

$$v' = \sqrt{2 \, g \, \frac{h}{4}} = \frac{\sqrt{2 \, g \, h}}{2} \approx 1{,}98 \text{ m/s}$$

**Conclusion.** La pièce touche le sol à environ 3,96 m/s avec environ 15,70 J d'énergie cinétique ; d'une hauteur quatre fois plus petite, elle irait deux fois moins vite.

:::

```python run
from math import sqrt
m = 2      # masse de la pièce, en kg
h = 0.8    # hauteur de chute, en m
g = 9.81   # N/kg
height_ratio = 4   # hauteur divisée par 4 (question 3)
Epp = m * g * h
v = sqrt(2 * g * h)
Ec = 0.5 * m * v ** 2
v_lower = sqrt(2 * g * h / height_ratio)
print(f"v = {v:.2f} m/s ; Ec = {Ec:.2f} J ; Epp de départ = {Epp:.2f} J")
print(f"hauteur divisée par 4 : v = {v_lower:.2f} m/s")
```

![Courbe v = √(2 g h) : ≈ 1,98 m/s pour 0,2 m, ≈ 3,96 m/s pour 0,8 m](img/ecp-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la courbe de la racine carrée : elle monte vite au début, puis de moins en moins vite.
- **Les deux points orange.** De 0,2 m à 0,8 m, la hauteur est multipliée par 4 et la vitesse par 2.
- **Interprétation.** La masse n'intervient pas dans la vitesse : une pièce de 2 kg et une pièce de 20 kg arrivent à la même vitesse, mais la seconde a dix fois plus d'énergie.

## Exercice 2 — La glissière de chargement

Une pièce de 5 kg part sans vitesse du haut d'une glissière de chargement de 1,2 m de dénivelé. Le frottement de la glissière a un travail de $-8$ J sur la descente.

1. Calculer l'énergie potentielle de la pièce en haut de la glissière, l'origine étant prise en bas.
2. Calculer son énergie cinétique en bas de la glissière.
3. En déduire sa vitesse en bas. Comparer avec la vitesse sans frottement.

**Solution**

1. $E_{pp} = m \, g \, h = 5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J.

2. Le frottement est une force non conservative : $\Delta E_m = W(\vec{f}) = -8$ J. En bas, $E_{pp} = 0$, donc $E_c = E_{pp}(A) + W(\vec{f}) = 58{,}86 - 8 = 50{,}86$ J.

3. On isole la vitesse dans $E_c = \frac{1}{2} \, m \, v^2$ :

   $$v = \sqrt{\frac{2 \, E_c}{m}} = \sqrt{\frac{2 \times 50{,}86}{5}} \approx 4{,}51 \text{ m/s}$$

   Sans frottement, $v = \sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85$ m/s. Les 8 J perdus coûtent environ 0,34 m/s.

::: demonstration

**Données.** $m = 5$ kg ; $h = 1{,}2$ m ; $W(\vec{f}) = -8$ J ; vitesse initiale nulle.

**Inventaire.** Le poids, conservatif ; la réaction normale, qui ne travaille pas ; le frottement, non conservatif.

**Bilan d'énergie mécanique.** Seul le frottement modifie l'énergie mécanique :

$$E_m(B) - E_m(A) = W_{AB}(\vec{f})$$

En haut, $E_m(A) = 0 + m \, g \, h = 58{,}86$ J. En bas, $E_m(B) = E_c(B) + 0$. On remplace :

$$E_c(B) = m \, g \, h + W_{AB}(\vec{f}) = 58{,}86 - 8 = 50{,}86 \text{ J}$$

**Vitesse en bas.**

:::: calcul Vitesse à partir de l'énergie cinétique
- [3] On part de la définition de l'énergie cinétique :

  $$E_c = \frac{1}{2} \, m \, v^2$$

- [4] On multiplie les deux membres par 2, puis on les divise par $m$, non nulle :

  $$v^2 = \frac{2 \, E_c}{m}$$

- [4] La vitesse est positive, donc on garde la racine carrée positive.
- [2] La vitesse s'écrit :

  $$v = \sqrt{\frac{2 \, E_c}{m}}$$

- [1] Application numérique :

  $$v = \sqrt{\frac{2 \times 50{,}86}{5}} = \sqrt{20{,}344} \approx 4{,}51 \text{ m/s}$$

::::

**Sans frottement.** $v_0 = \sqrt{2 \, g \, h} = \sqrt{23{,}544} \approx 4{,}85$ m/s ; l'écart vaut $4{,}85 - 4{,}51 \approx 0{,}34$ m/s.

**Conclusion.** La pièce arrive en bas à environ 4,51 m/s, contre environ 4,85 m/s sans frottement.

:::

```python run
from math import sqrt
m = 5        # masse de la pièce, en kg
h = 1.2      # dénivelé de la glissière, en m
g = 9.81     # N/kg
W_f = -8     # travail du frottement, en J
Epp = m * g * h
Ec = Epp + W_f
v = sqrt(2 * Ec / m)
v0 = sqrt(2 * g * h)
speed_loss = v0 - v
print(f"Epp = {Epp:.2f} J ; Ec en bas = {Ec:.2f} J")
print(f"v = {v:.2f} m/s ; sans frottement : {v0:.2f} m/s ; écart : {speed_loss:.2f} m/s")
```

![Glissière de 1,2 m avec frottement : Epp décroît de 58,86 J à 0, Ec croît jusqu'à 50,86 J, Em décroît de 58,86 J à 50,86 J](img/ecp-graphe-ex2.svg)

**Sur le graphe.**

- **Droite violette.** L'énergie potentielle tombe à zéro en bas de la glissière.
- **Droite verte en pointillés.** L'énergie mécanique perd 8 J sur la descente : c'est le travail du frottement.
- **Interprétation.** L'énergie cinétique finale, 50,86 J, est plus petite que l'énergie potentielle de départ. Les 8 J manquants ont chauffé la glissière et la pièce.

## Exercice 3 — Le freinage du chariot (exercice pivot : distance d'arrêt)

Un chariot de manutention de 300 kg roule à 1,5 m/s sur un sol horizontal. Il freine jusqu'à l'arrêt ; la force de freinage est constante, de valeur 150 N, opposée au mouvement.

![Chariot de 300 kg à 1,5 m/s, force de freinage de 150 N opposée au mouvement, distance de freinage d jusqu'à l'arrêt](img/ecp-montage.svg)

1. Calculer l'énergie cinétique à éliminer.
2. Faire l'inventaire des forces et indiquer lesquelles travaillent.
3. Calculer la distance de freinage avec le théorème de l'énergie cinétique.
4. Un système de récupération récupère 60 % de l'énergie cinétique. Combien de joules sont récupérés, et combien partent en chaleur ?

**Solution**

1. L'énergie cinétique à éliminer vaut :

   $$E_c = \frac{1}{2} \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

2. Le poids et la réaction du sol sont verticaux, perpendiculaires au déplacement horizontal : ils ne travaillent pas. Seule la force de freinage travaille, et son travail est résistant.

3. Le théorème de l'énergie cinétique donne $0 - E_c(A) = -F \, d$, soit $0 - 337{,}5 = -150 \times d$, donc $d = 2{,}25$ m.

4. Récupéré : $0{,}60 \times 337{,}5 = 202{,}5$ J. En chaleur : $337{,}5 - 202{,}5 = 135$ J. Sans récupération, les 337,5 J chaufferaient les freins.

::: demonstration

**Données.** $m = 300$ kg ; $v_A = 1{,}5$ m/s ; $v_B = 0$ ; $F = 150$ N, constante, opposée au déplacement.

**Énergie cinétique initiale.**

$$E_c(A) = \frac{1}{2} \, m \, v_A^2 = \frac{1}{2} \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

**Inventaire.** $\vec{P}$ et $\vec{R}$ sont perpendiculaires au déplacement : $W(\vec{P}) = W(\vec{R}) = 0$. La force de freinage est opposée au déplacement : $W(\vec{F}) = -F \times d$.

**Distance de freinage.**

:::: calcul Distance de freinage
- [3] On applique le théorème de l'énergie cinétique entre le début du freinage $A$ et l'arrêt $B$ :

  $$E_c(B) - E_c(A) = W(\vec{P}) + W(\vec{R}) + W(\vec{F})$$

- [4] À l'arrêt, $E_c(B) = 0$ ; les travaux du poids et de la réaction sont nuls.
- [2] Il reste :

  $$0 - E_c(A) = -F \times d$$

- [4] On multiplie les deux membres par $-1$, puis on les divise par $F$, non nulle :

  $$d = \frac{E_c(A)}{F}$$

- [1] Application numérique :

  $$d = \frac{337{,}5}{150} = 2{,}25 \text{ m}$$

::::

**Récupération.**

$$E_{\text{récupérée}} = 0{,}60 \times E_c(A) = 0{,}60 \times 337{,}5 = 202{,}5 \text{ J}$$

On retranche l'énergie récupérée de l'énergie cinétique :

$$E_{\text{chaleur}} = E_c(A) - E_{\text{récupérée}} = 337{,}5 - 202{,}5 = 135 \text{ J}$$

**Conclusion.** Le chariot s'arrête en 2,25 m ; un système de récupération à 60 % récupère 202,5 J, et 135 J partent en chaleur.

:::

```python run
m = 300      # masse du chariot, en kg
v = 1.5      # vitesse avant freinage, en m/s
F = 150      # force de freinage, en N
recovered_share = 0.60   # part de l'énergie récupérée
Ec = 0.5 * m * v ** 2
d = Ec / F
E_recovered = recovered_share * Ec
E_heat = Ec - E_recovered
print(f"Ec = {Ec:.1f} J ; distance de freinage d = {d:.2f} m")
print(f"récupérés : {E_recovered:.1f} J ; chaleur : {E_heat:.1f} J")
```

![Énergie cinétique du chariot pendant le freinage : de 337,5 J à 0 sur 2,25 m ; 202,5 J récupérés, 135 J en chaleur](img/ecp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite orange.** L'énergie cinétique diminue de 150 J à chaque mètre : la pente vaut $-150$ J/m, l'opposé de la force de freinage $F = 150$ N.
- **Barre de droite.** Les 337,5 J se partagent entre l'énergie récupérée, 202,5 J, et la chaleur, 135 J.
- **Interprétation.** À 3 m/s, l'énergie serait de 1 350 J et la distance de 9 m : quatre fois plus. C'est pourquoi la vitesse des chariots est limitée dans les allées de l'atelier.

# Ce qu'il faut retenir

- L'énergie cinétique dépend du carré de la vitesse.
  - $\boldsymbol{E_c = \dfrac{1}{2} \, m \, v^2}$
- Théorème de l'énergie cinétique : la somme des travaux des forces fait varier l'énergie cinétique.
  - $\boldsymbol{\Delta E_c = \sum W_{AB}(\vec{F})}$
- L'énergie mécanique se conserve si seules des forces conservatives travaillent ; sinon, elle varie du travail des forces non conservatives.
  - $\boldsymbol{E_m = E_c + E_{pp}}$
  - $\boldsymbol{\Delta E_m = \sum W_{AB}(\vec{F}_{\text{nc}})}$
- Après une chute sans frottement d'une hauteur $h$, la vitesse ne dépend pas de la masse.
  - $\boldsymbol{v = \sqrt{2 \, g \, h}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une énergie cinétique | $E_c = \frac{1}{2} \, m \, v^2$ | Les formules |
| Relier forces et vitesse | $\Delta E_c = \sum W$ | Les formules |
| Vitesse après une chute | $v = \sqrt{2 \, g \, h}$, sans frottement | Exercice 1 |
| Bilan avec frottement | $\Delta E_m = W(\vec{f})$ | Exercice 2 |
| Vitesse à partir de $E_c$ | $v = \sqrt{2 \, E_c / m}$ | Exercice 2 |
| Distance de freinage | $d = E_c / F$, force constante | Exercice 3 |

# Ressources et liens

- [Vidéos : théorème de l'énergie cinétique, 1ère (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+l%27%C3%A9nergie+cin%C3%A9tique+1%C3%A8re)
- [Vidéos : conservation de l'énergie mécanique (YouTube)](https://www.youtube.com/results?search_query=conservation+de+l%27%C3%A9nergie+m%C3%A9canique+1%C3%A8re)
- [Vidéos : énergie mécanique et frottements (YouTube)](https://www.youtube.com/results?search_query=non+conservation+%C3%A9nergie+m%C3%A9canique+frottements)
- [Vidéos : distance de freinage et énergie cinétique (YouTube)](https://www.youtube.com/results?search_query=distance+de+freinage+%C3%A9nergie+cin%C3%A9tique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
