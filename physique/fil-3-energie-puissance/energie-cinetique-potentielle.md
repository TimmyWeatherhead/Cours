---
id: Timmy-PHY-ENE-ECIN-001
titre: Énergie cinétique, énergie mécanique et conservation
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, énergie cinétique, théorème de l'énergie cinétique, énergie mécanique, conservation, frottement]
metiers: [Conception mécanique et calcul, Méthodes, Qualité]
ordre: 3
resume: Un objet qui bouge a une énergie cinétique, Ec = ½ m v² : 2 fois plus vite, c'est 4 fois plus d'énergie. Les forces la font varier par leur travail. Quand seul le poids travaille, l'énergie mécanique se conserve ; quand un frottement freine l'objet, une partie devient de la chaleur. On en déduit une vitesse d'impact, une distance d'arrêt ou la longueur d'une rampe.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [travail d'une force et énergie potentielle](travail-energie.md) (1ère), [mouvement rectiligne uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (fil 2) · outil mathématique : [racine carrée et second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [puissance et rendement](puissance-rendement.md) (Tle), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « L'énergie : conversions et transferts », partie « Aspects énergétiques des phénomènes mécaniques » : énergie cinétique, énergie potentielle de pesanteur, énergie mécanique, théorème de l'énergie cinétique

**À la fin de ce cours, vous saurez :**

- calculer une énergie cinétique, puis la vitesse qui donne une énergie voulue (exercice 1) ;
- utiliser la conservation de l'énergie mécanique (exercices 2 et 4) ;
- faire le bilan d'un mouvement avec frottement (exercices 3 et 4) ;
- appliquer le théorème de l'énergie cinétique pour trouver une distance ou une vitesse (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'énergie cinétique, l'énergie du mouvement

<!-- zone-niveau energie-cinetique : 3ème → Première -->
::: niveau 3ème
Un objet de masse $m$ qui se déplace à la vitesse $v$ possède une **énergie cinétique** $E_c$ : c'est l'énergie liée à son mouvement, exprimée en joules (J). C'est aussi l'énergie qu'il faut lui retirer pour l'arrêter. Les freins d'un chariot la transforment en chaleur.

Elle se calcule avec la relation $E_c = \frac{1}{2} \times m \times v^2$, la masse en kilogrammes (kg) et la vitesse en mètres par seconde (m/s). Exemple du cours : une pièce de 2 kg qui file à 2 m/s a une énergie cinétique de

$$E_c = \frac{1}{2} \times 2 \times 2^2 = 4 \text{ J}$$

À 4 m/s, elle a

$$E_c = \frac{1}{2} \times 2 \times 4^2 = 16 \text{ J}$$

La vitesse a été multipliée par 2, l'énergie par 4 : l'énergie cinétique dépend du **carré** de la vitesse.
:::

::: niveau Seconde
Un système de masse $m$, modélisé par un point, dont la vitesse a pour valeur $v$, possède une **énergie cinétique** $E_c$, en joules (J). C'est l'énergie qu'il faut lui retirer pour l'arrêter. Les freins d'un chariot la transforment en chaleur.

Au collège, on a vu la relation $E_c = \frac{1}{2} \, m \, v^2$, avec $m$ en kg et $v$ en m/s. Exemple du cours : une pièce de 2 kg a une énergie cinétique de 4 J à 2 m/s et de 16 J à 4 m/s. À vitesse double, l'énergie est multipliée par 4, car elle dépend du **carré** de la vitesse.

La valeur $v$ est celle du vecteur vitesse étudié en Seconde. Le programme de Seconde ne traite pas l'énergie en mécanique. En Première, on compare l'énergie cinétique d'un objet en deux points de sa trajectoire.
:::

::: niveau Première
Un objet de masse $m$ qui se déplace à la vitesse $v$ possède une **énergie cinétique** $E_c$. C'est l'énergie qu'il faut lui retirer pour l'arrêter. Les freins d'un chariot la transforment en chaleur. Le carter de protection d'une machine doit absorber celle d'un morceau d'outil éjecté.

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
Une force peut donner de l'énergie à un objet qui se déplace, ou lui en retirer.

- Quand elle pousse dans le sens du mouvement, elle lui en donne.
- Quand elle s'oppose au mouvement, comme celle des freins, elle lui en retire.
- Si l'énergie donnée par une force est exactement reprise par une autre, l'objet retrouve sa vitesse de départ.

Prenons une force de valeur constante, dirigée le long du déplacement. L'énergie transférée est la valeur de la force, en newtons (N), multipliée par la distance, en mètres. Le résultat est en joules. Exemple du cours (exercice 6) : un chariot de 300 kg roule à 1,5 m/s. Son énergie cinétique vaut

$$E_c = \frac{1}{2} \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

Une force de freinage de 150 N lui retire 150 J à chaque mètre parcouru. Il s'arrête quand les 337,5 J sont retirés, après $337{,}5 \div 150 = 2{,}25$ m.

L'énergie transférée par une force s'appelle le **travail** de cette force. L'énergie cinétique varie de la somme des travaux des forces : c'est le **théorème de l'énergie cinétique**. Ces deux notions ne sont pas au programme de 3e : elles sont étudiées en Première.
:::

::: niveau Seconde
En Seconde, le principe d'inertie a montré que la vitesse d'un système change quand les forces ne se compensent pas. On peut le dire aussi avec l'énergie. Une force dont le point d'application se déplace transfère de l'énergie au système : c'est le **travail** de la force, noté $W$, en joules.

Pour une force constante dirigée le long du déplacement, le travail est la valeur de la force multipliée par la distance :

- il est compté positivement si la force est dans le sens du mouvement (travail **moteur**) ;
- il est compté négativement si elle s'y oppose (travail **résistant**) ;
- il est nul si la force est perpendiculaire au déplacement, comme le poids d'un chariot sur un sol horizontal.

Le **théorème de l'énergie cinétique** dit où va cette énergie. Entre deux points $A$ et $B$, la variation de l'énergie cinétique est égale à la somme des travaux de toutes les forces. Si cette somme est positive, l'objet va plus vite en $B$ qu'en $A$ ; si elle est négative, il va moins vite.

Exemple du cours (exercice 6) : un chariot de 300 kg à 1,5 m/s a 337,5 J d'énergie cinétique. Une force de freinage de 150 N a un travail de $-150$ J par mètre. Le chariot s'arrête après $337{,}5 \div 150 = 2{,}25$ m. Le travail et ce théorème sont étudiés en Première.
:::

::: niveau Première
Le [cours précédent](travail-energie.md) a montré qu'une force transfère de l'énergie par son **travail**. Le **théorème de l'énergie cinétique** dit où va cette énergie. Entre deux points $A$ et $B$, la variation de l'énergie cinétique d'un objet est égale à la somme des travaux de toutes les forces qui s'exercent sur lui.

- Si la somme des travaux est positive, l'objet va plus vite en $B$ qu'en $A$.
- Si elle est négative, il va moins vite.
- Si elle est nulle, il a la même vitesse en $A$ et en $B$.

On retrouve la caisse du cours précédent, montée à vitesse constante : le travail de l'opérateur compensait exactement celui du poids.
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
Un objet placé en hauteur possède une énergie liée à sa position, l'**énergie potentielle** : plus il est haut, plus elle est grande. Pendant une chute, elle se convertit en énergie cinétique. Sans frottement, la somme des deux reste **constante** ; cette somme s'appelle l'**énergie mécanique**.

Exemple du cours : le mouton d'une presse est la masse qu'on lève, puis qu'on laisse tomber sur l'outil. Celui-ci a une masse de 8 kg et part de 0,50 m, sans vitesse. Son énergie potentielle est son poids, $P = m \times g = 8 \times 9{,}81 = 78{,}48$ N, multiplié par sa hauteur : $78{,}48 \times 0{,}50 = 39{,}24$ J.

| Moment | Énergie potentielle | Énergie cinétique | Somme |
|---|---|---|---|
| départ | 39,24 J | 0 J | 39,24 J |
| après 0,25 m de chute | 19,62 J | 19,62 J | 39,24 J |
| impact | 0 J | 39,24 J | 39,24 J |

Le calcul de l'énergie potentielle et le nom d'énergie mécanique sont étudiés en Première.
:::

::: niveau Seconde
Près de la surface de la Terre, un système possède une **énergie potentielle de pesanteur** $E_{pp}$ : plus il est haut, plus elle est grande. Elle vaut $E_{pp} = m \, g \, z$, en joules. L'altitude $z$ se mesure sur un axe vertical vers le haut, depuis une origine choisie.

L'**énergie mécanique** est la somme $E_m = E_c + E_{pp}$. Pendant une chute libre, étudiée en Seconde, seul le poids agit : l'énergie potentielle se convertit en énergie cinétique, et leur somme reste **constante**.

Exemple du cours : le mouton d'une presse est la masse qui tombe sur l'outil. Celui-ci a une masse de 8 kg et part de 0,50 m, sans vitesse, avec $E_{pp} = 8 \times 9{,}81 \times 0{,}50 = 39{,}24$ J. Après 0,25 m de chute, il a 19,62 J de chaque énergie. À l'impact, il a 39,24 J d'énergie cinétique.

Le poids est une force **conservative** : son travail ne dépend que des positions de départ et d'arrivée, pas du chemin suivi. Ces notions sont étudiées en Première.
:::

::: niveau Première
L'**énergie mécanique** d'un objet est la somme de son énergie cinétique et de son énergie potentielle de pesanteur.

Une force est **conservative** quand son travail ne dépend que du point de départ et du point d'arrivée, pas du chemin suivi. C'est le cas du poids. Pendant une chute sans frottement, seul le poids travaille. L'énergie potentielle se convertit alors en énergie cinétique, et leur somme reste **constante**.
:::

![Chute du mouton de 8 kg depuis 0,50 m : à chaque instant, Epp diminue, Ec augmente, et leur somme reste égale à 39,24 J](img/ecp-echange.svg)

<!-- zone-niveau frottements : 3ème → Première -->
::: niveau 3ème
Quand un frottement freine l'objet, ce n'est plus vrai. Il lui retire de l'énergie, qui devient de la **chaleur**. L'énergie totale se conserve toujours, mais une partie change de forme et chauffe les pièces.

Exemple du cours (exercice 3) : une pièce de 5 kg part sans vitesse du haut d'une glissière, 1,2 m plus haut que l'arrivée. En haut, son énergie potentielle vaut $5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Sans frottement, elle arriverait en bas avec 58,86 J d'énergie cinétique.

Le frottement lui retire 8 J. Il lui reste $58{,}86 - 8 = 50{,}86$ J, et les 8 J ont chauffé la glissière et la pièce. C'est un bilan énergétique, comme au collège. Le calcul de l'énergie retirée par un frottement est étudié en Première.
:::

::: niveau Seconde
Quand un frottement freine l'objet, ce n'est plus vrai. La force s'oppose au déplacement : son travail, l'énergie qu'elle transfère, est négatif. Elle retire de l'énergie mécanique, qui devient de la **chaleur**.

Exemple du cours (exercice 3) : une pièce de 5 kg part sans vitesse du haut d'une glissière, 1,2 m plus haut que l'arrivée. Elle a $E_{pp} = 5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J. Le travail du frottement vaut $-8$ J. En bas, l'énergie cinétique vaut donc $58{,}86 - 8 = 50{,}86$ J.

L'énergie mécanique a varié de $-8$ J : c'est le travail du frottement, une force **non conservative**. Ce bilan est étudié en Première.
:::

::: niveau Première
Quand un frottement freine l'objet, ce n'est plus vrai. Son travail est résistant : il retire de l'énergie mécanique, qui devient de la **chaleur**. Ce travail dépend de la longueur du chemin : le frottement est une force **non conservative**.

La variation de l'énergie mécanique est égale au travail des forces non conservatives. Elle peut aussi être positive : un opérateur qui lève une caisse augmente son énergie mécanique.
:::

![Pièce de 5 kg au bas d'un plan incliné : sans frottement, 58,86 J d'Epp deviennent 58,86 J d'Ec ; avec frottement, il ne reste que 50,86 J, et 8 J partent en chaleur](img/ecp-pertes.svg)

```mermaid
flowchart TB
    A["Énergie mécanique au départ<br/>Em = Ec + Epp"] --> Q{"Un frottement<br/>freine l'objet ?"}
    Q -->|"non, seul le poids travaille"| C["Em constante :<br/>Epp devient Ec"]
    Q -->|"oui"| D["Em diminue :<br/>ΔEm = W(f) < 0"]
    D --> H["Chaleur"]
```

> **À retenir** : la somme des travaux fait varier l'énergie cinétique. Quand seul le poids travaille, l'énergie mécanique se conserve ; quand un frottement freine l'objet, elle diminue, et la différence devient de la chaleur.

::: facile
On ajoute l'énergie du mouvement et l'énergie de la hauteur.
On obtient l'**énergie mécanique**.
Sans frottement, elle reste la même.
Avec un frottement, une part devient de la chaleur.
:::

# Les formules

Dans tout le cours, l'objet est modélisé par un point qui porte toute sa masse. Les vitesses sont mesurées par rapport à l'atelier.

## Énergie cinétique et théorème de l'énergie cinétique

L'énergie cinétique d'un objet de masse $m$ qui avance à la vitesse $v$ vaut :

$$E_c = \frac{1}{2} \, m \, v^2$$

- $E_c$ est l'énergie cinétique, en joules (J) ;
- $m$ est la masse, en kilogrammes (kg) ;
- $v$ est la vitesse, en mètres par seconde (m/s).

Le théorème de l'énergie cinétique s'écrit, entre deux points $A$ et $B$ :

$$\Delta E_c = E_c(B) - E_c(A) = \sum W_{AB}(\vec{F})$$

- $\Delta E_c$ (« delta E c ») est la variation de l'énergie cinétique : la valeur à l'arrivée moins la valeur au départ ;
- $\sum W_{AB}(\vec{F})$ est la somme des travaux de **toutes** les forces entre $A$ et $B$, en joules.

Par exemple, une force de 10 N pousse un objet sur 2 m, dans le sens du mouvement. Si elle travaille seule, l'énergie cinétique augmente de $10 \times 2 = 20$ J.

**Ce que cela représente.**

- **Données.** Un chariot de 300 kg qui roule à 1,5 m/s et une force de freinage constante de 150 N.
- **Méthode.** À l'arrêt, l'énergie cinétique est nulle : $0 - \frac{1}{2} \, m \, v^2 = -F \, d$, soit $-337{,}5 = -150 \times d$.
- **Résultat.** $d = 337{,}5 / 150 = 2{,}25$ m : la force de freinage retire 150 J par mètre parcouru.
- **Interprétation.** À vitesse double, l'énergie à retirer est 4 fois plus grande. Avec la même force de freinage, la distance aussi.

::: demonstration Le théorème de l'énergie cinétique

**Données.** Un objet de masse $m$ avance en ligne droite de $A$ à $B$, sur une distance $d$, sans faire demi-tour. Toutes les forces sont constantes. On note $F$ la somme de leurs coordonnées le long du mouvement.

**On cherche.** Le lien entre les vitesses $v_A$ et $v_B$ et la somme des travaux.

**Raisonnement.** Démonstration directe : on part de la relation entre les vitesses et la distance, puis on fait apparaître l'énergie cinétique.

**Outil (Terminale).** La deuxième loi de Newton : la somme des forces est égale à la masse multipliée par l'accélération, soit $F = m \, a$. L'accélération $a$ est donc constante.

:::: calcul Des vitesses aux énergies
- [3] Le mouvement est uniformément accéléré. Le cours sur ce [mouvement](../fil-2-mouvement/mrua-chute-libre.md#la-relation-sans-le-temps) a démontré la relation sans le temps :

  $$v_B^2 - v_A^2 = 2 \, a \, d$$

- [4] On multiplie les deux membres par $m / 2$ :

  $$\frac{1}{2} \, m \, v_B^2 - \frac{1}{2} \, m \, v_A^2 = m \, a \, d$$

- [2] On remplace $m \, a$ par $F$ :

  $$\frac{1}{2} \, m \, v_B^2 - \frac{1}{2} \, m \, v_A^2 = F \, d$$

- [4] Pour chaque force, seule la coordonnée le long du mouvement travaille. $F \, d$ est donc la somme des travaux.
- [1] Résultat :

  $$E_c(B) - E_c(A) = \sum W_{AB}(\vec{F})$$

::::

**Conclusion.** La variation d'énergie cinétique, en joules, est la somme des travaux. Le facteur 1/2 vient de la relation sans le temps. Le théorème reste vrai pour une trajectoire courbe et des forces qui varient : on l'admet en Première.

**Source.** [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020, « Théorème de l'énergie cinétique », relations (10) à (14), pour la preuve du cas général](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf)

:::

## Énergie mécanique

L'énergie mécanique est la somme des deux énergies :

$$E_m = E_c + E_{pp} = \frac{1}{2} \, m \, v^2 + m \, g \, z$$

- $E_{pp}$ est l'énergie potentielle de pesanteur, en joules ;
- $g = 9{,}81$ N/kg est l'intensité de la pesanteur ;
- $z$ est l'altitude, en mètres, sur un axe vertical vers le haut dont on choisit l'origine, souvent au point le plus bas.

Si le poids est la seule force qui travaille, l'énergie mécanique se conserve :

$$\Delta E_m = 0$$

Sinon, sa variation est égale à la somme des travaux des forces non conservatives, notées $\vec{F}_{\text{nc}}$ :

$$\Delta E_m = \sum W_{AB}(\vec{F}_{\text{nc}})$$

Un frottement qui freine a un travail négatif : $E_m$ diminue. Un opérateur qui lève une charge a un travail positif : $E_m$ augmente.

**Ce que cela représente.**

- **Données.** Un objet qui tombe d'une hauteur $h$, sans vitesse initiale et sans frottement.
- **Méthode.** On écrit la conservation entre le départ et l'impact : $m \, g \, h = \frac{1}{2} \, m \, v^2$.
- **Résultat.** On isole $v$ : $v = \sqrt{2 \, g \, h}$, qui ne dépend pas de la masse. L'[exercice 2](#exercice-2-la-piece-qui-tombe-d-un-etabli) détaille ce calcul.
- **Interprétation.** Pour une hauteur 4 fois plus grande, la vitesse d'impact n'est que 2 fois plus grande.

![Courbe v = √(2 g h) : ≈ 1,98 m/s pour 0,2 m, ≈ 3,96 m/s pour 0,8 m](img/ecp-graphe-ex1.svg)

::: demonstration La variation de l'énergie mécanique

**Données.** Un objet de masse $m$ va de $A$, d'altitude $z_A$, à $B$, d'altitude $z_B$. Il subit son poids $\vec{P}$ et des forces non conservatives $\vec{F}_{\text{nc}}$. Les autres forces, comme la réaction normale d'un support, sont perpendiculaires au déplacement et ne travaillent pas.

**On cherche.** La variation $\Delta E_m = E_m(B) - E_m(A)$.

**Raisonnement.** Démonstration directe : on écrit le théorème de l'énergie cinétique, puis on remplace le travail du poids par une variation d'énergie potentielle.

:::: calcul Du théorème de l'énergie cinétique à l'énergie mécanique
- [3] Le théorème de l'énergie cinétique donne :

  $$\Delta E_c = W_{AB}(\vec{P}) + \sum W_{AB}(\vec{F}_{\text{nc}})$$

- [4] Le [travail du poids](travail-energie.md#le-travail-du-poids) ne dépend que des altitudes :

  $$W_{AB}(\vec{P}) = m \, g \, z_A - m \, g \, z_B = -\Delta E_{pp}$$

- [2] On remplace :

  $$\Delta E_c = -\Delta E_{pp} + \sum W_{AB}(\vec{F}_{\text{nc}})$$

- [4] On ajoute $\Delta E_{pp}$ aux deux membres. À gauche, $\Delta E_c + \Delta E_{pp}$ est la variation de la somme $E_c + E_{pp}$.
- [1] Résultat :

  $$\Delta E_m = \sum W_{AB}(\vec{F}_{\text{nc}})$$

::::

**Conclusion.** La variation d'énergie mécanique, en joules, est le travail des forces non conservatives. Si ce travail est nul, $\Delta E_m = 0$ : l'énergie mécanique se conserve.

**Source.** [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020, « Théorème de l'énergie mécanique », relations (15) à (19)](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $E_c$ | énergie cinétique, en J | 337,5 J pour un chariot de 300 kg à 1,5 m/s |
| $v$ | vitesse, en m/s | 1,5 m/s pour un chariot |
| $E_{pp}$ | énergie potentielle de pesanteur, en J | mouton levé avant la frappe : 39,24 J |
| $E_m$ | énergie mécanique, en J | somme $E_c + E_{pp}$ |
| $\Delta$ | variation : arrivée moins départ | $\Delta E_c = -337{,}5$ J pour un arrêt |
| $\sum W$ | somme des travaux des forces, en J | traction, poids, frottements |
| $\vec{F}_{\text{nc}}$ | force non conservative | frottement, freinage, poussée d'un opérateur |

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

**Le mouton d'une presse, une masse de 8 kg, est lâché sans vitesse et tombe de 0,50 m avant de frapper le porte-outil.** On néglige d'abord les frottements du guidage. On cherche la vitesse d'impact, avec $g = 9{,}81$ N/kg. L'axe $z$ est vertical vers le haut, avec l'origine au point d'impact.

**Étape 1, énergie mécanique au départ.** En $A$, le mouton est immobile à $z_A = 0{,}50$ m :

$$E_m(A) = 0 + m \, g \, z_A = 8 \times 9{,}81 \times 0{,}50 = 39{,}24 \text{ J}$$

**Étape 2, conservation.** Seul le poids travaille : l'énergie mécanique se conserve. À l'impact, en $B$, $z = 0$, donc toute l'énergie est cinétique : $E_c(B) = 39{,}24$ J.

**Étape 3, vitesse d'impact.** On isole $v$ dans $E_c(B) = \frac{1}{2} \, m \, v^2$ :

$$v = \sqrt{\frac{2 \, E_c(B)}{m}} = \sqrt{\frac{2 \times 39{,}24}{8}} = \sqrt{9{,}81} \approx 3{,}13 \text{ m/s}$$

**Étape 4, vérification.** La formule de la chute doit donner la même vitesse, avec $h = z_A$ :

$$v = \sqrt{2 \, g \, h} = \sqrt{2 \times 9{,}81 \times 0{,}50} = \sqrt{9{,}81} \approx 3{,}13 \text{ m/s}$$

**Étape 5, avec frottement.** Le guidage frotte et retire 2 J pendant la chute. Il reste $E_c(B) = 39{,}24 - 2 = 37{,}24$ J :

$$v = \sqrt{\frac{2 \, E_c(B)}{m}} = \sqrt{\frac{2 \times 37{,}24}{8}} \approx 3{,}05 \text{ m/s}$$

![Mouton de 8 kg : Epp décroît de 39,24 J à 0, Ec croît de 0 à 39,24 J, Em reste constante ; v ≈ 3,13 m/s à l'impact](img/ecp-graphe-ex.svg)

**Sur le graphe.**

- **Droite violette.** L'énergie potentielle diminue linéairement avec la hauteur de chute.
- **Droite orange.** L'énergie cinétique augmente du même nombre de joules.
- **Interprétation.** La droite verte, l'énergie mécanique sans frottement, reste horizontale : l'énergie change de forme sans se perdre.

# Pièges classiques

> **Piège classique** : croire que doubler la vitesse double l'énergie. **Copie fautive :** « le chariot a 337,5 J à 1,5 m/s, donc 675 J à 3 m/s ». **Diagnostic :** l'énergie cinétique dépend du **carré** de la vitesse. **Correction :** l'énergie est multipliée par 4, soit 1 350 J. À force de freinage égale, la distance d'arrêt aussi.

> **Piège n°2** : écrire la conservation de l'énergie mécanique malgré un frottement. **Copie fautive :** « la glissière descend de 1,2 m, donc $v = \sqrt{2 \, g \, h} \approx 4{,}85$ m/s ». **Diagnostic :** le frottement travaille, et $E_m$ diminue. **Correction :** on liste les forces, on cherche celles qui travaillent, puis on écrit $\Delta E_m = W(\vec{f})$. On trouve 4,51 m/s (exercice 3).

> **Piège n°3** : changer d'origine des altitudes en cours de calcul. **Copie fautive :** « au départ $E_{pp} = 39{,}24$ J ; à l'arrivée $z = -0{,}50$ m, donc $E_{pp} = -39{,}24$ J et $E_c = 78{,}48$ J ». **Diagnostic :** l'origine est en bas au départ, puis en haut à l'arrivée. **Correction :** on la fixe une fois. Ici, $E_c = 39{,}24$ J.

> **Piège n°4** : laisser la vitesse en km/h. **Copie fautive :** « un chariot élévateur de 2 000 kg roule à 10 km/h, donc $E_c = 0{,}5 \times 2\,000 \times 10^2 = 100\,000$ J ». **Diagnostic :** la formule demande des m/s. **Correction :** $10 / 3{,}6 \approx 2{,}78$ m/s, et $E_c \approx 7\,700$ J, environ 13 fois moins.

> **Piège n°5** : oublier le signe d'un travail résistant. **Copie fautive :** « $0 - 337{,}5 = 150 \times d$, donc $d = -2{,}25$ m ». **Diagnostic :** une distance n'est jamais négative. **Correction :** la force de freinage s'oppose au mouvement, son travail vaut $-150 \times d$, et $d = 2{,}25$ m.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'énergie cinétique d'un chariot poussé

**Difficulté : 1/5**

Un opérateur pousse un chariot de 80 kg à la vitesse de 1,2 m/s.

1. Calculer l'énergie cinétique du chariot.
2. À quelle vitesse son énergie cinétique atteindrait-elle 100 J ?

**Solution**

1. **Énergie cinétique.** On applique la formule :

   $$E_c = \frac{1}{2} \, m \, v^2 = 0{,}5 \times 80 \times 1{,}2^2 = 57{,}6 \text{ J}$$

2. **Vitesse.** On multiplie les deux membres de $E_c = \frac{1}{2} \, m \, v^2$ par $2 / m$ :

   $$v^2 = \frac{2 \, E_c}{m}$$

   La vitesse est positive : on prend la racine carrée.

   $$v = \sqrt{\frac{2 \, E_c}{m}} = \sqrt{\frac{2 \times 100}{80}} = \sqrt{2{,}5} \approx 1{,}58 \text{ m/s}$$

![Exercice 1 : énergie cinétique du chariot de 80 kg en fonction de sa vitesse, Ec = 40 v² ; 57,6 J à 1,2 m/s ; 100 J atteints à 1,58 m/s](img/ecp-chariot.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne l'énergie cinétique pour chaque vitesse : c'est une parabole.
- **Les deux points.** 57,6 J à 1,2 m/s, puis 100 J à environ 1,58 m/s.
- **Interprétation.** La vitesse est multipliée par 1,32 environ, et l'énergie par $1{,}32^2 \approx 1{,}74$ : l'énergie augmente plus vite que la vitesse.

## Exercice 2 — La pièce qui tombe d'un établi

**Difficulté : 2/5**

Une pièce de masse 2 kg tombe sans vitesse initiale d'un établi haut de 0,8 m. On néglige les frottements de l'air. On prend $g = 9{,}81$ N/kg.

1. Établir l'expression de la vitesse d'impact $v$ en fonction de $g$ et de la hauteur $h$.
2. Calculer la vitesse et l'énergie cinétique à l'impact.
3. À quelle vitesse toucherait-elle le sol en tombant d'une hauteur 4 fois plus petite ?

**Solution**

1. **Formule.** La conservation de l'énergie mécanique entre le départ et l'impact donne $v = \sqrt{2 \, g \, h}$ (voir la démonstration).

2. **À l'impact.** On remplace par les valeurs :

   $$v = \sqrt{2 \times 9{,}81 \times 0{,}8} = \sqrt{15{,}696} \approx 3{,}96 \text{ m/s}$$

   L'énergie cinétique est égale à l'énergie potentielle de départ : $E_c = m \, g \, h = 2 \times 9{,}81 \times 0{,}8 \approx 15{,}70$ J.

3. **Hauteur divisée par 4.** La vitesse est divisée par $\sqrt{4} = 2$ : $3{,}96 / 2 = 1{,}98$ m/s.

::: demonstration

**Données.** Une pièce de masse $m$ tombe d'une hauteur $h$, sans vitesse initiale et sans frottement. L'origine des altitudes est au sol.

**On cherche.** La vitesse $v$ à l'impact, puis la vitesse $v'$ pour une hauteur $h / 4$.

**Raisonnement.** Démonstration directe : seul le poids travaille, donc l'énergie mécanique est la même au départ $A$ et à l'impact $B$.

:::: calcul Vitesse d'impact après une chute
- [3] On écrit la conservation :

  $$E_c(A) + E_{pp}(A) = E_c(B) + E_{pp}(B)$$

- [4] Au départ, la vitesse est nulle, donc $E_c(A) = 0$, et $z_A = h$, donc $E_{pp}(A) = m \, g \, h$. À l'impact, $z_B = 0$, donc $E_{pp}(B) = 0$.
- [2] Il reste une égalité entre l'énergie potentielle de départ et l'énergie cinétique d'arrivée :

  $$m \, g \, h = \frac{1}{2} \, m \, v^2$$

- [4] On divise les deux membres par $m$, non nulle, puis on les multiplie par 2 :

  $$v^2 = 2 \, g \, h$$

- [1] La vitesse est positive, donc on garde la racine carrée positive :

  $$v = \sqrt{2 \, g \, h}$$

::::

**Hauteur divisée par 4.** On remplace $h$ par $h / 4$, et $\sqrt{4} = 2$ :

$$v' = \sqrt{\frac{2 \, g \, h}{4}} = \frac{\sqrt{2 \, g \, h}}{2} = \frac{v}{2}$$

**Conclusion.** La vitesse d'impact, en m/s, ne dépend pas de la masse. Pour une hauteur 4 fois plus petite, elle est 2 fois plus petite.

:::

![Courbe v = √(2 g h) : ≈ 1,98 m/s pour 0,2 m, ≈ 3,96 m/s pour 0,8 m](img/ecp-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la courbe de la racine carrée : elle monte vite au début, puis de moins en moins vite.
- **Les deux points orange.** De 0,2 m à 0,8 m, la hauteur est multipliée par 4 et la vitesse par 2.
- **Interprétation.** Une pièce de 2 kg et une pièce de 20 kg arrivent à la même vitesse. Mais la seconde a 10 fois plus d'énergie.

## Exercice 3 — La glissière de chargement

**Difficulté : 3/5**

Une pièce de 5 kg part sans vitesse du haut d'une glissière de chargement. Le haut est 1,2 m au-dessus du bas : c'est le **dénivelé**. Le frottement de la glissière a un travail de $-8$ J sur la descente. On prend $g = 9{,}81$ N/kg.

1. Calculer l'énergie potentielle de la pièce en haut de la glissière, l'origine étant prise en bas.
2. Calculer son énergie cinétique en bas de la glissière.
3. En déduire sa vitesse en bas. Comparer avec la vitesse sans frottement.

**Solution**

1. **Énergie potentielle.** $E_{pp} = m \, g \, h = 5 \times 9{,}81 \times 1{,}2 = 58{,}86$ J.

2. **Énergie cinétique.** Le frottement est une force non conservative : $\Delta E_m = W(\vec{f}) = -8$ J. En bas, $E_{pp} = 0$, donc $E_c = 58{,}86 - 8 = 50{,}86$ J.

3. **Vitesse.** On isole la vitesse dans $E_c = \frac{1}{2} \, m \, v^2$ :

   $$v = \sqrt{\frac{2 \, E_c}{m}} = \sqrt{\frac{2 \times 50{,}86}{5}} \approx 4{,}51 \text{ m/s}$$

   Sans frottement, la vitesse vaudrait $\sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85$ m/s. Les 8 J perdus coûtent $4{,}85 - 4{,}51 = 0{,}34$ m/s.

::: demonstration

**Données.** Une pièce de masse $m$ part sans vitesse du haut $A$, à la hauteur $h$ au-dessus du bas $B$. Le travail du frottement est $W(\vec{f})$.

**On cherche.** La vitesse $v$ en bas, en une seule formule.

**Raisonnement.** Démonstration directe : on écrit la variation de l'énergie mécanique. Le poids est conservatif, la réaction normale ne travaille pas : seul le frottement fait varier $E_m$.

:::: calcul Vitesse en bas d'une glissière
- [3] La variation d'énergie mécanique est le travail du frottement :

  $$E_m(B) - E_m(A) = W(\vec{f})$$

- [4] En haut, la vitesse est nulle : $E_m(A) = m \, g \, h$. En bas, l'altitude est nulle : $E_m(B) = \frac{1}{2} \, m \, v^2$.
- [2] On remplace :

  $$\frac{1}{2} \, m \, v^2 = m \, g \, h + W(\vec{f})$$

- [4] On multiplie les deux membres par $2 / m$ :

  $$v^2 = 2 \, g \, h + \frac{2 \, W(\vec{f})}{m}$$

- [1] La vitesse est positive :

  $$v = \sqrt{2 \, g \, h + \frac{2 \, W(\vec{f})}{m}}$$

::::

**Conclusion.** Avec $W(\vec{f}) = -8$ J, on trouve $v = \sqrt{23{,}544 - 3{,}2} \approx 4{,}51$ m/s. Sans frottement, on retrouve $\sqrt{2 \, g \, h}$. Avec frottement, la vitesse dépend de la masse.

:::

![Glissière de 1,2 m avec frottement : Epp décroît de 58,86 J à 0, Ec croît jusqu'à 50,86 J, Em décroît de 58,86 J à 50,86 J](img/ecp-graphe-ex2.svg)

On a tracé le cas d'une pente et d'un frottement constants : les énergies varient alors en ligne droite.

**Sur le graphe.**

- **Droite violette.** L'énergie potentielle tombe à zéro en bas de la glissière.
- **Droite verte en pointillés.** L'énergie mécanique perd 8 J sur la descente : c'est le travail du frottement.
- **Interprétation.** L'énergie cinétique finale, 50,86 J, est plus petite que l'énergie potentielle de départ. Les 8 J manquants ont chauffé la glissière et la pièce.

## Exercice 4 — Le mouton-pendule d'un essai de choc

**Difficulté : 3/5**

Au laboratoire, on mesure la résistance d'un acier aux chocs avec un mouton-pendule. Un marteau de 20 kg, lâché sans vitesse, descend et casse un petit barreau d'acier, l'**éprouvette**, au point le plus bas. Il remonte ensuite de l'autre côté.

Au départ, le centre du marteau est 1,2 m au-dessus du point de choc. Après le choc, il remonte à 0,5 m. On néglige les frottements de l'axe et de l'air, la masse du bras et l'énergie emportée par les morceaux. On prend $g = 9{,}81$ N/kg.

1. Calculer l'énergie potentielle du marteau au départ et au sommet de la remontée, l'origine étant prise au point de choc.
2. Calculer la vitesse du marteau juste avant le choc.
3. Quelle énergie l'éprouvette a-t-elle absorbée en se rompant ?

**Solution**

1. **Énergies potentielles.** Au départ, $E_{pp} = 20 \times 9{,}81 \times 1{,}2 \approx 235{,}4$ J ; au sommet de la remontée, $E_{pp} = 20 \times 9{,}81 \times 0{,}5 = 98{,}1$ J.

2. **Vitesse au choc.** Entre le départ et le choc, seul le poids travaille : la force du bras reste perpendiculaire au déplacement. L'énergie mécanique se conserve :

   $$v = \sqrt{2 \, g \, h} = \sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85 \text{ m/s}$$

3. **Énergie absorbée.** Au départ et au sommet de la remontée, la vitesse est nulle : $E_m = E_{pp}$. Avant et après le choc, $E_m$ se conserve. Toute la baisse a donc lieu pendant le choc :

   $$\Delta E_m = 98{,}1 - 235{,}4 = -137{,}3 \text{ J}$$

   L'éprouvette a absorbé 137,3 J.

![Exercice 4 : mouton-pendule ; le marteau de 20 kg part de 1,2 m au-dessus du point de choc, frappe l'éprouvette à ≈ 4,85 m/s, puis remonte à 0,5 m ; énergie absorbée ≈ 137,3 J](img/ecp-mouton.svg)

**Sur le schéma.**

- **À gauche.** Le marteau part de 1,2 m : il a 235,4 J d'énergie potentielle et pas d'énergie cinétique.
- **En bas.** Juste avant le choc, toute cette énergie est devenue cinétique : 4,85 m/s.
- **À droite.** Il ne remonte qu'à 0,5 m, soit 98,1 J.
- **Interprétation.** La différence, 137,3 J, est l'énergie qu'il a fallu pour casser l'éprouvette. À dimensions égales, plus elle est grande, mieux l'acier résiste aux chocs.

## Exercice 5 — Une pièce lancée sur une rampe avec frottement

**Difficulté : 4/5**

Une pièce de 2 kg est lancée à 3 m/s vers le haut d'une rampe rectiligne inclinée de 20° sur l'horizontale. Le long de la rampe, une force de frottement de valeur constante 4 N s'oppose au mouvement. On prend $g = 9{,}81$ N/kg.

1. Faire l'inventaire des forces et donner le travail de chacune sur une montée de longueur $d$.
2. Avec le théorème de l'énergie cinétique, calculer la distance $d$ parcourue avant l'arrêt.
3. À quelle hauteur la pièce s'arrête-t-elle ? Quelle énergie le frottement a-t-il convertie en chaleur ?

**Solution**

1. **Forces.** La pièce monte de $d \sin 20°$. Trois forces s'exercent sur elle :

   - le poids travaille : $W(\vec{P}) = -m \, g \, d \sin 20° \approx -6{,}71 \, d$ ;
   - le frottement travaille : $W(\vec{f}) = -4 \, d$ ;
   - la réaction normale de la rampe, perpendiculaire au déplacement, ne travaille pas.

2. **Distance.** Au départ, $E_c = 0{,}5 \times 2 \times 3^2 = 9$ J. À l'arrêt, elle est nulle : $0 - 9 = -(6{,}71 + 4) \, d$, d'où $d = 9 / 10{,}71 \approx 0{,}840$ m.

3. **Bilan.** La hauteur vaut $0{,}840 \times \sin 20° \approx 0{,}287$ m. La chaleur vaut $4 \times 0{,}840 = 3{,}36$ J. Le poids a pris le reste, $6{,}71 \times 0{,}840 \approx 5{,}64$ J : c'est l'énergie potentielle gagnée. On vérifie : $5{,}64 + 3{,}36 = 9$ J.

::: demonstration

**Données.** Une pièce de masse $m$ est lancée en $A$ à la vitesse $v_A$ et s'arrête en $B$, avec $AB = d$. La rampe est inclinée de $\alpha$ sur l'horizontale. Le frottement a une valeur constante $f$.

**On cherche.** La distance $d$ parcourue jusqu'à l'arrêt.

**Raisonnement.** Démonstration directe : on écrit le théorème de l'énergie cinétique entre $A$ et $B$ avec le travail de chaque force, puis on isole $d$.

**Étape 1, travaux.** Dans le triangle rectangle formé par la rampe, la hauteur gagnée est $d \sin \alpha$. Le travail du poids vaut donc $W(\vec{P}) = m \, g \, (z_A - z_B) = -m \, g \, d \sin \alpha$. Le frottement est opposé au déplacement : $W(\vec{f}) = -f \, d$.

**Étape 2, théorème de l'énergie cinétique.** La vitesse en $B$ est nulle.

:::: calcul Isoler la distance d'arrêt
- [3] On écrit le théorème entre $A$ et $B$ :

  $$0 - \frac{1}{2} \, m \, v_A^2 = -m \, g \, d \sin \alpha - f \, d$$

- [4] On multiplie les deux membres par $-1$, puis on met $d$ en facteur :

  $$\frac{1}{2} \, m \, v_A^2 = (m \, g \sin \alpha + f) \, d$$

- [1] La parenthèse n'est pas nulle. On divise :

  $$d = \frac{m \, v_A^2}{2 \, (m \, g \sin \alpha + f)}$$

::::

**Conclusion.** Avec les valeurs de l'énoncé, $m \, g \sin \alpha \approx 6{,}71$ N et $d \approx 0{,}840$ m. La pièce s'arrête 0,287 m plus haut.

:::

Le programme refait le calcul. Changez la vitesse, la pente ou le frottement pour voir l'effet sur la distance.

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
slope_sine = sin(radians(SLOPE_DEG))
weight_along_slope = MASS_KG * GRAVITY * slope_sine
distance = start_energy / (weight_along_slope + FRICTION_N)
height = distance * slope_sine
potential = weight_along_slope * distance
heat = FRICTION_N * distance
print(f"poids le long de la rampe : {fr(weight_along_slope, 2)} N")
print(f"distance avant l'arrêt : {fr(distance)} m")
print(f"hauteur : {fr(height)} m")
print(f"Epp gagnée : {fr(potential, 2)} J ; chaleur : {fr(heat, 2)} J")
```

![Exercice 5 : pièce de 2 kg lancée à 3 m/s vers le haut d'une rampe à 20°, frottement de 4 N ; elle s'arrête après ≈ 0,840 m, à ≈ 0,287 m de hauteur ; les 9 J du départ deviennent 5,64 J d'énergie potentielle et 3,36 J de chaleur](img/ecp-rampe.svg)

**Sur le schéma.**

- **La flèche bleue.** La vitesse de lancement, 3 m/s, le long de la rampe.
- **Les deux flèches qui freinent.** La partie du poids qui agit le long de la rampe, 6,71 N, et le frottement, 4 N. Toutes deux sont dirigées vers le bas de la pente.
- **Interprétation.** Sans frottement, la pièce irait plus loin, à $9 / 6{,}71 \approx 1{,}34$ m. Le frottement prend $3{,}36 / 9 \approx 37$ % de l'énergie de départ.

## Exercice 6 — Le freinage du chariot

**Difficulté : 4/5**

Un chariot de manutention de 300 kg roule à 1,5 m/s sur un sol horizontal. Il freine jusqu'à l'arrêt. La force de freinage est constante, de valeur 150 N, opposée au mouvement. On néglige les autres frottements.

![Chariot de 300 kg à 1,5 m/s, force de freinage de 150 N opposée au mouvement, distance de freinage d jusqu'à l'arrêt](img/ecp-montage.svg)

1. Calculer l'énergie cinétique à éliminer.
2. Faire l'inventaire des forces et indiquer lesquelles travaillent.
3. Calculer la distance de freinage avec le théorème de l'énergie cinétique.
4. Un système de récupération récupère 60 % de l'énergie cinétique. Combien de joules sont récupérés, et combien partent en chaleur ?

**Solution**

1. **Énergie à éliminer.** Elle vaut :

   $$E_c = \frac{1}{2} \, m \, v^2 = 0{,}5 \times 300 \times 1{,}5^2 = 337{,}5 \text{ J}$$

2. **Forces.** Le poids et la réaction du sol sont verticaux, perpendiculaires au déplacement horizontal : ils ne travaillent pas. Seule la force de freinage travaille, et son travail est résistant.

3. **Distance.** Le théorème de l'énergie cinétique donne $0 - 337{,}5 = -150 \times d$, donc $d = 337{,}5 / 150 = 2{,}25$ m.

4. **Récupération.** Le système récupère $0{,}60 \times 337{,}5 = 202{,}5$ J. Il reste $337{,}5 - 202{,}5 = 135$ J, qui partent en chaleur. Sans récupération, les 337,5 J chaufferaient les freins.

::: demonstration

**Données.** Un chariot de masse $m$ roule à la vitesse $v$ sur un sol horizontal. Une force de freinage constante, de valeur $F$, s'oppose au mouvement jusqu'à l'arrêt.

**On cherche.** La distance de freinage $d$ en fonction de $v$.

**Raisonnement.** Démonstration directe : on applique le théorème de l'énergie cinétique entre le début du freinage et l'arrêt.

:::: calcul Distance de freinage
- [3] Le poids et la réaction du sol ne travaillent pas. À l'arrêt, l'énergie cinétique est nulle :

  $$0 - \frac{1}{2} \, m \, v^2 = -F \, d$$

- [4] On multiplie les deux membres par $-1$, puis on les divise par $F$, non nulle.
- [1] Résultat :

  $$d = \frac{m \, v^2}{2 \, F}$$

::::

**Conclusion.** La distance de freinage, en mètres, est proportionnelle au **carré** de la vitesse. Si la vitesse double, la distance est multipliée par 4.

:::

Le programme compare plusieurs vitesses. Changez la masse ou la force de freinage.

```python run
MASS_KG = 300
BRAKING_FORCE_N = 150

for speed in [1.0, 1.5, 2.0, 3.0]:
    kinetic_energy = 0.5 * MASS_KG * speed ** 2
    distance = kinetic_energy / BRAKING_FORCE_N
    line = f"{speed:.1f} m/s : {kinetic_energy:.1f} J, {distance:.2f} m"
    print(line.replace(".", ","))
```

![Énergie cinétique du chariot pendant le freinage : de 337,5 J à 0 sur 2,25 m ; 202,5 J récupérés, 135 J en chaleur](img/ecp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite orange.** L'énergie cinétique diminue de 150 J à chaque mètre : la pente vaut $-150$ J/m, l'opposé de la force de freinage $F = 150$ N.
- **Barre de droite.** Les 337,5 J se partagent entre l'énergie récupérée, 202,5 J, et la chaleur, 135 J.
- **Interprétation.** À 3 m/s, l'énergie serait de 1 350 J et la distance de 9 m, soit 4 fois plus. Le chemin parcouru avant que le conducteur ne freine s'ajoute à cette distance.

## Exercice 7 — La longueur d'une rampe à rouleaux (exercice pivot : protéger les colis)

**Difficulté : 5/5**

En fin de ligne, des colis de 10 kg descendent par gravité une rampe à rouleaux inclinée de 5° sur l'horizontale. Ils y entrent à 0,5 m/s. Les rouleaux freinent chaque colis par une force de valeur constante 4 N, opposée au mouvement.

Pour ne pas abîmer leur contenu, les colis doivent arriver en bas à 1,5 m/s au plus. On modélise un colis par un point et on prend $g = 9{,}81$ N/kg.

![Exercice 7 : rampe à rouleaux de longueur L inclinée de 5° ; colis de 10 kg entrant à 0,5 m/s en haut ; frottement des rouleaux de 4 N ; vitesse maximale en bas 1,5 m/s ; dénivelé L sin 5°](img/ecp-rouleaux.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), le côté opposé à un angle vaut l'hypoténuse multipliée par le sinus de cet angle. Une rampe de longueur $L$ inclinée de $\alpha$ descend donc de $L \sin \alpha$.

**Rappel.** [La fonction racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,; +\infty[$. Pour une vitesse positive, $v \leq 1{,}5$ équivaut donc à $v^2 \leq 2{,}25$.

1. Exprimer le travail du poids et celui du frottement sur toute la rampe, en fonction de $L$.
2. Avec le théorème de l'énergie cinétique, exprimer $v^2$ en bas de la rampe en fonction de $L$.
3. En déduire la longueur maximale de la rampe, au centimètre.
4. Le bureau d'études propose une rampe de 2 m. Calculer la vitesse d'arrivée et conclure.

**Solution**

1. **Travaux.** Le colis descend de $L \sin 5°$, donc $W(\vec{P}) = m \, g \, L \sin 5° \approx 8{,}55 \, L$. Le frottement s'oppose au mouvement : $W(\vec{f}) = -4 \, L$. La réaction normale ne travaille pas.

2. **Vitesse en bas.** Le théorème de l'énergie cinétique s'écrit :

   $$0{,}5 \times 10 \times v^2 - 0{,}5 \times 10 \times 0{,}5^2 = (8{,}55 - 4) \, L$$

   On divise par 5, puis on ajoute 0,25 aux deux membres :

   $$v^2 = 0{,}25 + 0{,}91 \, L$$

3. **Longueur maximale.** La limite $v^2 \leq 2{,}25$ donne $0{,}91 \, L \leq 2$. Or $2 / 0{,}91 \approx 2{,}198$. On arrondit vers le bas pour rester sous la limite : $L \leq 2{,}19$ m.

4. **Rampe de 2 m.** $v^2 = 0{,}25 + 0{,}91 \times 2 = 2{,}07$, donc $v \approx 1{,}44$ m/s : sous la limite de 1,5 m/s.

**Décision : retenir la rampe de 2 m.** Les colis arrivent à 1,44 m/s, et la rampe est 19 cm plus courte que la longueur maximale.

::: demonstration

**Données.** Un colis de masse $m$ entre en haut, en $A$, à la vitesse $v_A$. Il sort en bas, en $B$, à la vitesse $v_B$. La rampe a une longueur $L$ et une pente $\alpha$. Le frottement a une valeur constante $f$, plus petite que $m \, g \sin \alpha$. La vitesse admise en bas est $v_{\text{max}}$.

**On cherche.** La vitesse $v_B$, puis la plus grande longueur admise.

**Raisonnement.** Démonstration directe : on écrit le théorème de l'énergie cinétique entre $A$ et $B$, on isole $v_B^2$, puis on traduit la limite de vitesse en inéquation sur $L$.

:::: calcul De la vitesse limite à la longueur limite
- [3] Le poids est moteur, le frottement résistant :

  $$\frac{1}{2} \, m \, v_B^2 - \frac{1}{2} \, m \, v_A^2 = (m \, g \sin \alpha - f) \, L$$

- [4] On multiplie les deux membres par $2 / m$, puis on ajoute $v_A^2$ :

  $$v_B^2 = v_A^2 + \frac{2 \, (m \, g \sin \alpha - f)}{m} \, L$$

- [3] La limite $v_B \leq v_{\text{max}}$ équivaut à $v_B^2 \leq v_{\text{max}}^2$, car les vitesses sont positives :

  $$\frac{2 \, (m \, g \sin \alpha - f)}{m} \, L \leq v_{\text{max}}^2 - v_A^2$$

- [4] La force $m \, g \sin \alpha - f$ est positive : on divise sans changer le sens de l'inégalité.
- [1] Résultat :

  $$L \leq \frac{m \, (v_{\text{max}}^2 - v_A^2)}{2 \, (m \, g \sin \alpha - f)}$$

::::

**Conclusion.** Avec les valeurs de l'énoncé, le second membre vaut $20 / 9{,}1 \approx 2{,}198$ m : la rampe mesure au plus 2,19 m.

:::

Le programme compare plusieurs longueurs. Changez la pente, la masse ou le frottement pour étudier une autre rampe.

```python run
from math import floor, radians, sin, sqrt

PARCEL_MASS_KG = 10
SLOPE_DEG = 5
ENTRY_SPEED = 0.5         # m/s
FRICTION_N = 4
GRAVITY = 9.81            # N/kg
MAX_EXIT_SPEED = 1.5      # m/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


weight_along_slope = PARCEL_MASS_KG * GRAVITY * sin(radians(SLOPE_DEG))
net_force = weight_along_slope - FRICTION_N
gain_per_metre = 2 * net_force / PARCEL_MASS_KG
squares_gap = MAX_EXIT_SPEED ** 2 - ENTRY_SPEED ** 2
max_length = floor(100 * squares_gap / gain_per_metre) / 100
print(f"v² = {fr(ENTRY_SPEED ** 2)} + {fr(gain_per_metre)} L")
print(f"longueur maximale : {fr(max_length)} m")
for length in [1.0, 1.5, 2.0, 2.5]:
    exit_speed = sqrt(ENTRY_SPEED ** 2 + gain_per_metre * length)
    verdict = "acceptée" if exit_speed <= MAX_EXIT_SPEED else "refusée"
    print(f"rampe de {fr(length, 1)} m : {fr(exit_speed)} m/s, {verdict}")
```

![Exercice 7 : vitesse d'arrivée des colis en fonction de la longueur de la rampe, v = √(0,25 + 0,91 L) ; 0,5 m/s pour L = 0 ; 1,44 m/s pour L = 2 m ; la limite de 1,5 m/s est atteinte pour L ≈ 2,198 m, d'où L au plus égale à 2,19 m](img/ecp-rouleaux-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse d'arrivée croît avec la longueur, de moins en moins vite : c'est une courbe de racine carrée.
- **La droite rouge.** La limite de 1,5 m/s. La courbe l'atteint pour $L \approx 2{,}198$ m.
- **Le point vert.** La rampe de 2 m donne 1,44 m/s, sous la limite.
- **Interprétation.** Les rouleaux absorbent $4 / 8{,}55 \approx 47$ % du travail du poids. Sans ce frottement, la rampe ne pourrait mesurer que 1,16 m.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. L'intensité de la pesanteur vaut 9,81 N/kg.

1. Une pièce de 4 kg file à 3 m/s. Calculez son énergie cinétique.
2. Hugo affirme : « Lâchée de la même hauteur, sans frottement, une pièce 2 fois plus lourde touche le sol 2 fois plus vite. » Vrai ou faux ? Justifiez par une phrase.
3. Une caisse part sans vitesse du haut d'une glissière, avec 100 J d'énergie potentielle. En bas, l'altitude est nulle et la caisse a 85 J d'énergie cinétique. Quel est le travail du frottement ?
4. Un chariot lancé à 1 m/s s'arrête en 2 m. Avec la même force de freinage, quelle distance lui faut-il à 3 m/s ?
5. Cette question vient du cours précédent. On monte une caisse de 10 kg de 2 m. Calculez le travail de son poids.

**Solution**

1. **18 J.** On calcule la moitié de 4, multipliée par le carré de 3. À revoir : [Énergie cinétique et théorème de l'énergie cinétique](#energie-cinetique-et-theoreme-de-l-energie-cinetique).
2. **Faux : elles arrivent à la même vitesse.** La masse se simplifie dans la conservation de l'énergie mécanique. À revoir : [Énergie mécanique](#energie-mecanique).
3. **−15 J.** L'énergie mécanique passe de 100 J à 85 J : sa variation est le travail du frottement. À revoir : [L'énergie mécanique et sa conservation](#l-energie-mecanique-et-sa-conservation).
4. **18 m.** La vitesse est multipliée par 3, donc l'énergie et la distance par 9. À revoir : [exercice 6](#exercice-6-le-freinage-du-chariot).
5. **−196,2 J.** Le poids vaut 98,1 N et s'oppose à la montée de 2 m. À revoir : [le travail du poids](travail-energie.md#le-travail-du-poids).

## L'essentiel

- L'énergie cinétique, en joules, dépend du carré de la vitesse, en m/s.
  - $\boldsymbol{E_c = \dfrac{1}{2} \, m \, v^2}$
- Théorème de l'énergie cinétique : la somme des travaux de toutes les forces fait varier l'énergie cinétique.
  - $\boldsymbol{\Delta E_c = \sum W_{AB}(\vec{F})}$
- L'énergie mécanique est la somme de l'énergie cinétique et de l'énergie potentielle de pesanteur.
  - $\boldsymbol{E_m = E_c + E_{pp}}$
- Elle se conserve si seul le poids travaille. Sinon, elle varie du travail des forces non conservatives.
  - $\boldsymbol{\Delta E_m = \sum W_{AB}(\vec{F}_{\text{nc}})}$
- Après une chute sans frottement ni vitesse initiale, d'une hauteur $h$, la vitesse ne dépend pas de la masse.
  - $\boldsymbol{v = \sqrt{2 \, g \, h}}$
- Image mentale : deux verres d'eau. Pendant une chute, on verse le verre « hauteur » dans le verre « vitesse » ; le frottement est l'eau renversée à côté.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une énergie cinétique | $E_c = \frac{1}{2} \, m \, v^2$, en kg et m/s, résultat en J | Les formules |
| Passer des km/h aux m/s | diviser par 3,6 | Pièges classiques |
| Trouver une vitesse à partir de l'énergie cinétique | $v = \sqrt{2 \, E_c / m}$ | Exercice 1 |
| Choisir la méthode | seul le poids travaille : $E_m$ se conserve ; sinon, compter les travaux | Les formules |
| Trouver la vitesse après une chute de hauteur $h$ | $v = \sqrt{2 \, g \, h}$, sans frottement ni vitesse initiale | Exercice 2 |
| Faire un bilan avec un frottement $\vec{f}$ | $E_m(B) = E_m(A) + W(\vec{f})$, avec $W(\vec{f}) < 0$ | Exercice 3 |
| Mesurer l'énergie absorbée par un choc | baisse de $E_m$ entre deux positions sans vitesse | Exercice 4 |
| Trouver la distance d'arrêt en montant une pente d'angle $\alpha$ | $d = E_c / (m \, g \sin \alpha + f)$ | Exercice 5 |
| Trouver une distance de freinage à plat | $d = E_c / F$, force de freinage $F$ constante | Exercice 6 |
| Limiter la vitesse en bas d'une rampe | $v^2$ en fonction de la longueur, puis inéquation, arrondie vers le bas | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf) : preuves « Le théorème de l'énergie cinétique » et « La variation de l'énergie mécanique ».

## Vidéos et liens

- [Vidéo — Paul Olivier : le théorème de l'énergie cinétique et le travail d'une force, Première](https://www.youtube.com/watch?v=vXk08RxOSlg)
- [Vidéo — Paul Olivier : théorème de l'énergie cinétique, exercice, Première](https://www.youtube.com/watch?v=Auwn5yXcEAY)
- [Vidéo — Paul Olivier : conservation de l'énergie mécanique, spécialité de Première](https://www.youtube.com/watch?v=iZOExcuGMUg)
- [Vidéos : théorème de l'énergie cinétique, 1ère (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+l%27%C3%A9nergie+cin%C3%A9tique+1%C3%A8re)
- [Vidéos : conservation de l'énergie mécanique (YouTube)](https://www.youtube.com/results?search_query=conservation+de+l%27%C3%A9nergie+m%C3%A9canique+1%C3%A8re)
- [Vidéos : énergie mécanique et frottements (YouTube)](https://www.youtube.com/results?search_query=non+conservation+%C3%A9nergie+m%C3%A9canique+frottements)
- [Vidéos : distance de freinage et énergie cinétique (YouTube)](https://www.youtube.com/results?search_query=distance+de+freinage+%C3%A9nergie+cin%C3%A9tique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
