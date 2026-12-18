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

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « L'énergie : conversions et transferts », partie « Aspects énergétiques des phénomènes mécaniques » : énergie cinétique, énergie potentielle de pesanteur, énergie mécanique, théorème de l'énergie cinétique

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

Pour une force de valeur constante, dirigée selon le déplacement, l'énergie transférée se calcule en multipliant la valeur de la force, en newtons (N), par la distance parcourue, en mètres : le résultat est en joules. Exemple du cours (exercice 6) : un chariot de 300 kg roule à 1,5 m/s ; son énergie cinétique vaut

$$E_c = \frac{1}{2} \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

Une force de freinage de 150 N lui retire 150 J à chaque mètre parcouru : il s'arrête quand les 337,5 J sont retirés, après $337{,}5 \div 150 = 2{,}25$ m.

L'énergie transférée par une force s'appelle le **travail** de cette force, et la règle « la variation de l'énergie cinétique est égale à la somme des travaux des forces » s'appelle le **théorème de l'énergie cinétique**. Le travail d'une force et ce théorème ne sont pas au programme de 3e : ils sont étudiés en Première.
:::

::: niveau Seconde
En Seconde, le principe d'inertie a montré que la vitesse d'un système change quand les forces qui s'exercent sur lui ne se compensent pas. On peut le dire aussi avec l'énergie : une force dont le point d'application se déplace transfère de l'énergie au système. Ce transfert s'appelle le **travail** de la force, noté $W$, en joules. Pour une force constante dirigée selon le déplacement, il vaut la valeur de la force multipliée par la longueur du déplacement : il est compté positivement si la force est dans le sens du mouvement (travail **moteur**), négativement si elle s'y oppose (travail **résistant**). Une force perpendiculaire au déplacement, comme le poids d'un chariot qui roule sur un sol horizontal, ne travaille pas.

Le **théorème de l'énergie cinétique** dit où va cette énergie : entre deux points $A$ et $B$, la variation de l'énergie cinétique d'un objet est égale à la somme des travaux de toutes les forces qui s'exercent sur lui. Si la somme des travaux est positive, l'objet accélère ; si elle est négative, il ralentit ; si elle est nulle, comme lorsque les forces se compensent, sa vitesse ne change pas. Exemple du cours (exercice 6) : un chariot de 300 kg qui roule à 1,5 m/s a une énergie cinétique de 337,5 J ; une force de freinage de 150 N, opposée au mouvement, a un travail de $-150$ J par mètre parcouru, et le chariot s'arrête après $337{,}5 \div 150 = 2{,}25$ m. Le travail d'une force et ce théorème ne sont pas au programme de Seconde : ils sont étudiés en Première, où le travail s'écrit avec le produit scalaire de la force et du déplacement.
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

Exemple du cours (exercice 3) : une pièce de 5 kg part sans vitesse du haut d'une glissière de 1,2 m de dénivelé. En haut, son énergie potentielle vaut $5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Sans frottement, elle arriverait en bas avec 58,86 J d'énergie cinétique ; le frottement de la glissière lui retire 8 J, il ne lui reste que $58{,}86 - 8 = 50{,}86$ J, et les 8 J ont chauffé la glissière et la pièce. C'est un bilan énergétique, comme au collège : l'énergie de départ se partage entre l'énergie utile (ici l'énergie cinétique) et l'énergie perdue en chaleur. Le calcul de l'énergie retirée par une force de frottement, son travail, est étudié en Première.
:::

::: niveau Seconde
Avec des frottements, ce n'est plus vrai. La force de frottement s'oppose au déplacement : son travail, l'énergie qu'elle transfère, est **résistant**, c'est-à-dire négatif. Elle retire de l'énergie mécanique, qui part en **chaleur**.

Exemple du cours (exercice 3) : une pièce de 5 kg part sans vitesse du haut d'une glissière de 1,2 m de dénivelé, avec $E_{pp} = 5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Le frottement de la glissière a un travail de $-8$ J sur la descente : en bas, l'énergie cinétique vaut $58{,}86 - 8 = 50{,}86$ J au lieu de 58,86 J. La variation de l'énergie mécanique, ici $-8$ J, est égale au travail des forces non conservatives, comme le frottement. Ce bilan n'est pas au programme de Seconde : il est étudié en Première.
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

## Exercice 1 — L'énergie cinétique d'un chariot poussé

**Difficulté : 1/5**

**Énoncé.** Un opérateur pousse un chariot de 80 kg à la vitesse de 1,2 m/s.

1. Calculer l'énergie cinétique du chariot.
2. Quelle vitesse faudrait-il pour que son énergie cinétique atteigne 100 J ?

**Solution**

1. **Énergie cinétique.** $E_c = 0{,}5 \times 80 \times 1{,}2^2 = 57{,}6$ J.
2. **Vitesse.** De $E_c = 0{,}5 \, m \, v^2$, on tire $v = \sqrt{2 \, E_c / m} = \sqrt{2 \times 100 / 80} \approx 1{,}58$ m/s.

::: demonstration

**Données.** $m = 80$ kg ; $v = 1{,}2$ m/s ; énergie visée : 100 J.

**On cherche.** L'énergie cinétique, puis la vitesse qui donne 100 J.

**Raisonnement.** Démonstration directe : on applique la définition de l'énergie cinétique, puis on l'inverse pour isoler $v$.

**Étape 1, énergie cinétique.**

$$E_c = \frac{1}{2} \, m \, v^2 = 0{,}5 \times 80 \times 1{,}44 = 57{,}6 \text{ J}$$

**Étape 2, isoler la vitesse.** On multiplie les deux membres de $E_c = \frac{1}{2} \, m \, v^2$ par $2 / m$, puis on prend la racine carrée, car $v > 0$ :

$$v^2 = \frac{2 \, E_c}{m} \qquad v = \sqrt{\frac{2 \, E_c}{m}}$$

**Étape 3, application numérique.**

$$v = \sqrt{\frac{2 \times 100}{80}} = \sqrt{2{,}5} \approx 1{,}58 \text{ m/s}$$

**Conclusion.** Le chariot a 57,6 J d'énergie cinétique ; il en aurait 100 J à 1,58 m/s environ.

:::

```python run
from math import sqrt

MASS_KG = 80
SPEED_MS = 1.2
TARGET_ENERGY_J = 100


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


kinetic_energy = 0.5 * MASS_KG * SPEED_MS ** 2
target_speed = sqrt(2 * TARGET_ENERGY_J / MASS_KG)
print(f"Ec = {fr(kinetic_energy, 1)} J")
print(f"vitesse pour {TARGET_ENERGY_J} J : {fr(target_speed)} m/s")
```

![Exercice 1 : énergie cinétique du chariot de 80 kg en fonction de sa vitesse, Ec = 40 v² ; 57,6 J à 1,2 m/s ; 100 J atteints à 1,58 m/s](img/ecp-chariot.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne l'énergie cinétique pour chaque vitesse : c'est une parabole.
- **Les deux points.** 57,6 J à 1,2 m/s, puis 100 J à 1,58 m/s.
- **Interprétation.** Pour presque doubler l'énergie, il suffit d'augmenter la vitesse d'un tiers environ.

## Exercice 2 — La pièce qui tombe d'un établi

**Difficulté : 2/5**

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

## Exercice 3 — La glissière de chargement

**Difficulté : 3/5**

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

## Exercice 4 — Le mouton-pendule d'un essai de choc

**Difficulté : 3/5**

**Énoncé.** Au laboratoire, on mesure la résistance d'un acier aux chocs avec un mouton-pendule : un marteau de 20 kg, lâché sans vitesse, descend et casse une éprouvette au point le plus bas, puis remonte de l'autre côté. Au départ, le centre du marteau est 1,2 m au-dessus du point de choc ; après le choc, il remonte à 0,5 m. On néglige les frottements de l'axe et de l'air ; $g = 9{,}81$ N/kg.

1. Calculer l'énergie potentielle du marteau au départ et à l'arrivée, l'origine étant prise au point de choc.
2. Calculer la vitesse du marteau juste avant le choc.
3. Quelle énergie l'éprouvette a-t-elle absorbée en se rompant ?

**Solution**

1. **Énergies potentielles.** Au départ, $E_{pp} = 20 \times 9{,}81 \times 1{,}2 \approx 235{,}4$ J ; à l'arrivée, $20 \times 9{,}81 \times 0{,}5 \approx 98{,}1$ J.
2. **Vitesse au choc.** Sans frottement, l'énergie mécanique se conserve : $v = \sqrt{2 \, g \, h} = \sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85$ m/s.
3. **Énergie absorbée.** L'énergie mécanique a baissé de $235{,}4 - 98{,}1 \approx 137{,}3$ J : c'est l'énergie absorbée par la rupture.

::: demonstration

**Données.** $m = 20$ kg ; $h_1 = 1{,}2$ m ; $h_2 = 0{,}5$ m ; $g = 9{,}81$ N/kg ; départ sans vitesse ; vitesse nulle au sommet de la remontée.

**On cherche.** La vitesse juste avant le choc et l'énergie absorbée par l'éprouvette.

**Raisonnement.** Démonstration directe : hors du choc, seul le poids travaille, donc l'énergie mécanique se conserve ; la seule perte d'énergie mécanique a lieu pendant la rupture.

**Étape 1, énergies potentielles.**

$$E_{pp,1} = m \, g \, h_1 = 20 \times 9{,}81 \times 1{,}2 \approx 235{,}4 \text{ J} \qquad E_{pp,2} = m \, g \, h_2 = 20 \times 9{,}81 \times 0{,}5 \approx 98{,}1 \text{ J}$$

**Étape 2, vitesse avant le choc.** Entre le départ et le point de choc, $E_m$ se conserve. Au départ, $E_m = m \, g \, h_1$ ; au point de choc, $E_m = \frac{1}{2} \, m \, v^2$ :

$$\frac{1}{2} \, m \, v^2 = m \, g \, h_1 \qquad v = \sqrt{2 \, g \, h_1} = \sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85 \text{ m/s}$$

**Étape 3, énergie absorbée.** Après le choc, $E_m$ se conserve encore jusqu'au sommet de la remontée, où elle vaut $m \, g \, h_2$. La variation d'énergie mécanique pendant le choc vaut donc :

$$\Delta E_m = m \, g \, (h_2 - h_1) = 20 \times 9{,}81 \times (0{,}5 - 1{,}2) \approx -137{,}3 \text{ J}$$

**Conclusion.** Le marteau frappe à 4,85 m/s ; l'éprouvette absorbe 137,3 J en se rompant.

:::

```python run
from math import sqrt

HAMMER_MASS_KG = 20
GRAVITY = 9.81            # N/kg
START_HEIGHT_M = 1.2
RISE_HEIGHT_M = 0.5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


start_energy = HAMMER_MASS_KG * GRAVITY * START_HEIGHT_M
end_energy = HAMMER_MASS_KG * GRAVITY * RISE_HEIGHT_M
impact_speed = sqrt(2 * GRAVITY * START_HEIGHT_M)
print(f"Epp au départ : {fr(start_energy)} J ; à l'arrivée : {fr(end_energy)} J")
print(f"vitesse avant le choc : {fr(impact_speed, 2)} m/s")
print(f"énergie absorbée par l'éprouvette : {fr(start_energy - end_energy)} J")
```

![Exercice 4 : mouton-pendule ; le marteau de 20 kg part de 1,2 m au-dessus du point de choc, frappe l'éprouvette à ≈ 4,85 m/s, puis remonte à 0,5 m ; énergie absorbée ≈ 137,3 J](img/ecp-mouton.svg)

**Sur le schéma.**

- **À gauche.** Le marteau part de 1,2 m : il a 235,4 J d'énergie potentielle et pas d'énergie cinétique.
- **En bas.** Au point de choc, toute cette énergie est devenue cinétique : 4,85 m/s.
- **À droite.** Il ne remonte qu'à 0,5 m, soit 98,1 J.
- **Interprétation.** La différence, 137,3 J, mesure la ténacité de l'acier : plus elle est grande, mieux le métal résiste aux chocs.

## Exercice 5 — Une pièce lancée sur une rampe avec frottement

**Difficulté : 4/5**

**Énoncé.** Une pièce de 2 kg est lancée à 3 m/s vers le haut d'une rampe rectiligne inclinée de 20° sur l'horizontale. Le long de la rampe, une force de frottement de valeur constante 4 N s'oppose au mouvement ; $g = 9{,}81$ N/kg.

1. Faire l'inventaire des forces et donner le travail de chacune sur une montée de longueur $d$.
2. Avec le théorème de l'énergie cinétique, calculer la distance $d$ parcourue avant l'arrêt.
3. À quelle hauteur la pièce s'arrête-t-elle ? Quelle énergie le frottement a-t-il convertie en chaleur ?

**Solution**

1. **Forces.** Le poids travaille, $W(\vec{P}) = -m \, g \, d \sin 20°$ ; le frottement aussi, $W(\vec{f}) = -f \, d$ ; la réaction normale de la rampe, perpendiculaire au déplacement, ne travaille pas.
2. **Distance.** $0 - 0{,}5 \times 2 \times 3^2 = -(6{,}71 + 4) \, d$, d'où $d = 9 / 10{,}71 \approx 0{,}840$ m.
3. **Bilan.** Hauteur : $0{,}840 \times \sin 20° \approx 0{,}287$ m ; chaleur : $4 \times 0{,}840 \approx 3{,}36$ J. Les 9 J du départ se partagent en 5,64 J d'énergie potentielle et 3,36 J de chaleur.

::: demonstration

**Données.** $m = 2$ kg ; $v_A = 3$ m/s ; $v_B = 0$ ; $\alpha = 20°$ ; $f = 4$ N ; $g = 9{,}81$ N/kg.

**On cherche.** La distance $d = AB$ parcourue jusqu'à l'arrêt.

**Raisonnement.** Démonstration directe : on écrit le théorème de l'énergie cinétique entre le lancement $A$ et l'arrêt $B$, avec le travail de chaque force, puis on isole $d$.

**Étape 1, travaux.** Le poids est vertical ; le déplacement fait un angle de $90° + \alpha$ avec lui, ce qui donne $W(\vec{P}) = -m \, g \, d \sin \alpha$. Le frottement est opposé au déplacement : $W(\vec{f}) = -f \, d$. La réaction normale est perpendiculaire au déplacement : $W(\vec{R}_N) = 0$.

**Étape 2, théorème de l'énergie cinétique.**

$$E_c(B) - E_c(A) = W(\vec{P}) + W(\vec{f}) \qquad 0 - \frac{1}{2} \, m \, v_A^2 = -(m \, g \sin \alpha + f) \, d$$

On isole $d$ :

$$d = \frac{m \, v_A^2}{2 \, (m \, g \sin \alpha + f)}$$

**Étape 3, application numérique.** $m \, g \sin \alpha = 2 \times 9{,}81 \times 0{,}342 \approx 6{,}71$ N :

$$d \approx \frac{2 \times 9}{2 \times (6{,}71 + 4)} = \frac{9}{10{,}71} \approx 0{,}840 \text{ m}$$

**Étape 4, bilan d'énergie.** Hauteur atteinte : $h = d \sin \alpha \approx 0{,}287$ m, donc $E_{pp} = m \, g \, h \approx 5{,}64$ J. Chaleur : $f \, d \approx 3{,}36$ J. Vérification : $5{,}64 + 3{,}36 = 9$ J, l'énergie cinétique de départ.

**Conclusion.** La pièce monte de 0,840 m le long de la rampe, soit 0,287 m de hauteur ; le frottement a converti 3,36 J en chaleur.

:::

```python run
from math import radians, sin

MASS_KG = 2
LAUNCH_SPEED = 3          # m/s
SLOPE_DEG = 20
FRICTION_N = 4
GRAVITY = 9.81            # N/kg


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


start_energy = 0.5 * MASS_KG * LAUNCH_SPEED ** 2
weight_along_slope = MASS_KG * GRAVITY * sin(radians(SLOPE_DEG))
distance = start_energy / (weight_along_slope + FRICTION_N)
height = distance * sin(radians(SLOPE_DEG))
potential = MASS_KG * GRAVITY * height
heat = FRICTION_N * distance
print(f"composante du poids le long de la rampe : {fr(weight_along_slope, 2)} N")
print(f"distance avant l'arrêt : {fr(distance)} m ; hauteur : {fr(height)} m")
print(f"bilan : Epp = {fr(potential, 2)} J + chaleur = {fr(heat, 2)} J = {fr(potential + heat, 2)} J")
```

![Exercice 5 : pièce de 2 kg lancée à 3 m/s vers le haut d'une rampe à 20°, frottement de 4 N ; elle s'arrête après ≈ 0,840 m, à ≈ 0,287 m de hauteur ; les 9 J du départ deviennent 5,64 J d'énergie potentielle et 3,36 J de chaleur](img/ecp-rampe.svg)

**Sur le schéma.**

- **La flèche bleue.** La vitesse de lancement, 3 m/s, le long de la rampe.
- **Les deux flèches qui freinent.** La composante du poids le long de la rampe, 6,71 N, et le frottement, 4 N, toutes deux vers le bas de la pente.
- **Interprétation.** Sans frottement, la pièce irait plus loin, à $9 / 6{,}71 \approx 1{,}34$ m : le frottement lui prend plus d'un tiers de son énergie.

## Exercice 6 — Le freinage du chariot

**Difficulté : 4/5**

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

## Exercice 7 — La longueur d'une rampe à rouleaux (exercice pivot : protéger les colis)

**Difficulté : 5/5**

**Énoncé.** En fin de ligne, des colis de 10 kg descendent par gravité une rampe à rouleaux inclinée de 5° sur l'horizontale. Ils y entrent à 0,5 m/s. Les rouleaux freinent chaque colis par une force de valeur constante 4 N, opposée au mouvement. Pour ne pas abîmer leur contenu, les colis doivent arriver en bas à 1,5 m/s au plus. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : rampe à rouleaux de longueur L inclinée de 5° ; colis de 10 kg entrant à 0,5 m/s en haut ; frottement des rouleaux de 4 N ; vitesse maximale en bas 1,5 m/s ; dénivelé L sin 5°](img/ecp-rouleaux.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), le côté opposé à un angle vaut l'hypoténuse multipliée par le sinus de cet angle : une rampe de longueur $L$ inclinée de $\alpha$ descend de $L \sin \alpha$.

**Rappel.** [La fonction racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,; +\infty[$ : pour des vitesses positives, $v \leq 1{,}5$ équivaut à $v^2 \leq 2{,}25$.

1. Exprimer le travail du poids et celui du frottement sur toute la rampe, en fonction de $L$.
2. Avec le théorème de l'énergie cinétique, exprimer $v^2$ en bas de la rampe en fonction de $L$.
3. En déduire la longueur maximale de la rampe.
4. Le bureau d'études propose une rampe de 2 m. Calculer la vitesse d'arrivée et conclure.

**Solution**

1. **Travaux.** Le colis descend de $L \sin 5°$ : $W(\vec{P}) = m \, g \, L \sin 5° \approx 8{,}55 \, L$ ; $W(\vec{f}) = -4 \, L$.
2. **Vitesse en bas.** $0{,}5 \times 10 \times v^2 - 0{,}5 \times 10 \times 0{,}5^2 = (8{,}55 - 4) \, L$, d'où $v^2 = 0{,}25 + 0{,}91 \, L$.
3. **Longueur maximale.** $v^2 \leq 2{,}25$ donne $0{,}91 \, L \leq 2$, soit $L \leq 2{,}20$ m environ.
4. **Rampe de 2 m.** $v^2 = 0{,}25 + 1{,}82 = 2{,}07$, donc $v \approx 1{,}44$ m/s : sous la limite de 1,5 m/s.

**Décision : retenir la rampe de 2 m ; les colis arrivent à 1,44 m/s, sous la limite de 1,5 m/s, et la longueur maximale de 2,20 m laisse une marge de 20 cm.**

::: demonstration

**Données.** $m = 10$ kg ; $\alpha = 5°$ ; $v_A = 0{,}5$ m/s ; $f = 4$ N ; $g = 9{,}81$ N/kg ; limite $v_B \leq 1{,}5$ m/s.

**On cherche.** La vitesse en bas de la rampe en fonction de sa longueur $L$, puis la plus grande longueur admissible.

**Raisonnement.** Démonstration directe : on écrit le théorème de l'énergie cinétique entre le haut $A$ et le bas $B$ de la rampe, on isole $v_B^2$, puis on traduit la limite de vitesse en inéquation sur $L$.

**Étape 1, dénivelé et travaux.** Le triangle rectangle formé par la rampe donne un dénivelé $h = L \sin \alpha$. Le poids est moteur, le frottement résistant, la réaction normale ne travaille pas :

$$W(\vec{P}) = m \, g \, L \sin \alpha \approx 10 \times 9{,}81 \times 0{,}0872 \times L \approx 8{,}55 \, L \qquad W(\vec{f}) = -f \, L = -4 \, L$$

**Étape 2, théorème de l'énergie cinétique.**

$$\frac{1}{2} \, m \, v_B^2 - \frac{1}{2} \, m \, v_A^2 = (m \, g \sin \alpha - f) \, L$$

On multiplie par $2 / m$ et on isole $v_B^2$ :

$$v_B^2 = v_A^2 + \frac{2 \, (m \, g \sin \alpha - f)}{m} \, L \approx 0{,}25 + 0{,}91 \, L$$

**Étape 3, longueur maximale.** La racine carrée est croissante, donc $v_B \leq 1{,}5$ équivaut à $v_B^2 \leq 2{,}25$ :

$$0{,}25 + 0{,}91 \, L \leq 2{,}25 \qquad L \leq \frac{2}{0{,}91} \approx 2{,}20 \text{ m}$$

**Étape 4, rampe de 2 m.**

$$v_B^2 \approx 0{,}25 + 0{,}91 \times 2 = 2{,}07 \qquad v_B \approx 1{,}44 \text{ m/s}$$

**Conclusion.** La rampe doit mesurer au plus 2,20 m ; avec 2 m, les colis arrivent à 1,44 m/s.

:::

```python run
from math import radians, sin, sqrt

PARCEL_MASS_KG = 10
SLOPE_DEG = 5
ENTRY_SPEED = 0.5         # m/s
FRICTION_N = 4
GRAVITY = 9.81            # N/kg
MAX_EXIT_SPEED = 1.5      # m/s
PROPOSED_LENGTH_M = 2.0


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


net_force = PARCEL_MASS_KG * GRAVITY * sin(radians(SLOPE_DEG)) - FRICTION_N
slope_coefficient = 2 * net_force / PARCEL_MASS_KG          # v² = v0² + coefficient × L
max_length = (MAX_EXIT_SPEED ** 2 - ENTRY_SPEED ** 2) / slope_coefficient
exit_speed = sqrt(ENTRY_SPEED ** 2 + slope_coefficient * PROPOSED_LENGTH_M)
print(f"force nette le long de la rampe : {fr(net_force)} N ; v² = {fr(ENTRY_SPEED ** 2)} + {fr(slope_coefficient)} L")
print(f"longueur maximale : {fr(max_length)} m")
print(f"rampe de {fr(PROPOSED_LENGTH_M, 1)} m : arrivée à {fr(exit_speed)} m/s")
```

![Exercice 7 : vitesse d'arrivée des colis en fonction de la longueur de la rampe, v = √(0,25 + 0,91 L) ; 0,5 m/s pour L = 0 ; 1,44 m/s pour L = 2 m ; la limite de 1,5 m/s est atteinte pour L ≈ 2,20 m](img/ecp-rouleaux-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse d'arrivée croît avec la longueur, de moins en moins vite : c'est une racine carrée.
- **La droite rouge.** La limite de 1,5 m/s, atteinte pour une rampe de 2,20 m.
- **Le point vert.** La rampe de 2 m donne 1,44 m/s, sous la limite.
- **Interprétation.** Le frottement des rouleaux absorbe près de la moitié du travail du poids : sans lui, la rampe ne pourrait mesurer que 1,17 m.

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
| Vitesse pour une énergie donnée | $v = \sqrt{2 \, E_c / m}$ | Exercice 1 |
| Vitesse après une chute | $v = \sqrt{2 \, g \, h}$, sans frottement | Exercice 2 |
| Bilan avec frottement | $\Delta E_m = W(\vec{f})$ | Exercice 3 |
| Vitesse à partir de $E_c$ | $v = \sqrt{2 \, E_c / m}$ | Exercice 3 |
| Mesurer une énergie absorbée | baisse de $E_m$ entre deux hauteurs | Exercice 4 |
| Distance d'arrêt sur une pente | $\Delta E_c = W(\vec{P}) + W(\vec{f})$ | Exercice 5 |
| Distance de freinage | $d = E_c / F$, force constante | Exercice 6 |
| Dimensionner une rampe | $v^2$ en fonction de $L$, puis inéquation | Exercice 7 |

# Ressources et liens

- [Vidéos : théorème de l'énergie cinétique, 1ère (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+l%27%C3%A9nergie+cin%C3%A9tique+1%C3%A8re)
- [Vidéos : conservation de l'énergie mécanique (YouTube)](https://www.youtube.com/results?search_query=conservation+de+l%27%C3%A9nergie+m%C3%A9canique+1%C3%A8re)
- [Vidéos : énergie mécanique et frottements (YouTube)](https://www.youtube.com/results?search_query=non+conservation+%C3%A9nergie+m%C3%A9canique+frottements)
- [Vidéos : distance de freinage et énergie cinétique (YouTube)](https://www.youtube.com/results?search_query=distance+de+freinage+%C3%A9nergie+cin%C3%A9tique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
