---
id: Timmy-PHY-FOR-FPOI-001
titre: Forces, poids et équilibre : compter les flèches
niveau: debutant
classe: 3ème
tags: [3eme, force, poids, masse, newton, équilibre, réaction d'appui]
ordre: 1
resume: Une action mécanique se modélise par une force, que l'on représente par une flèche. Le poids vaut P = m × g, et un objet immobile est soumis à des forces qui se compensent, ce qui permet de trouver la force exercée par un appui ou par un câble.
---

> **Fil rouge 1 (forces & équilibre)** · **Point de départ du fil** · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (le poids est proportionnel à la masse) · **Sert à** : [principe d'inertie et schéma des forces](principe-inertie-forces.md) (2nde), [lois de Newton et équilibre](lois-newton-equilibre.md) (1ère)

# Ce que la notion représente

## Actions mécaniques et forces

Quand un objet agit sur un autre, on dit qu'il exerce sur lui une **action mécanique**. Une action mécanique peut mettre un objet en mouvement, modifier son mouvement, le déformer, ou au contraire le maintenir immobile. On distingue deux familles :

- les **actions de contact**, qui n'existent que si les deux objets se touchent : la main qui pousse un chariot, le câble qui tient une charge, la table qui porte une pièce ;
- les **actions à distance**, qui s'exercent sans contact : l'attraction de la Terre, l'action d'un aimant.

Pour raisonner sur une action mécanique, le physicien la **modélise par une force**. Une force est caractérisée par quatre éléments, que l'on représente par un **segment fléché** :

- son **point d'application** : l'endroit où s'exerce l'action, c'est l'origine de la flèche ;
- sa **direction** : la droite qui porte la flèche (verticale, horizontale, inclinée) ;
- son **sens** : vers le haut ou vers le bas, vers la gauche ou vers la droite ;
- sa **valeur**, exprimée en **newtons** (symbole N) et mesurée avec un dynamomètre. Sur un schéma, la longueur de la flèche est proportionnelle à la valeur, selon une échelle que l'on indique toujours, par exemple 1 cm pour 20 N.

![1. Une flèche de force : point d'application, direction, sens et longueur proportionnelle à la valeur. 2. Pièce posée sur une table : le poids P vers le bas, la réaction R de la table vers le haut, même longueur](img/frc-fleche.svg)

::: facile
Un objet peut agir sur un autre objet.
Il peut le toucher, comme une main qui pousse.
Il peut agir de loin, comme un aimant.
On dessine cette action avec une flèche : une **force**.
La valeur d'une force se mesure en **newtons**, avec le symbole N.
:::

## Le diagramme objet-interaction

Avant de dessiner la moindre flèche, on commence toujours de la même façon : on choisit le **système étudié**, c'est-à-dire l'objet dont on veut comprendre le comportement, puis on fait l'inventaire de tout ce qui agit sur lui.

Le **diagramme objet-interaction** sert à cela : on écrit le système au centre et les objets qui interagissent avec lui tout autour. On relie chaque objet au système par un trait plein pour une action de contact, en pointillés pour une action à distance.

```mermaid
flowchart TB
    T["Terre"] -.->|"à distance"| S["Système :<br/>la pièce"]
    A["Table"] -->|"contact"| S
    S --> F["Deux actions,<br/>donc deux forces"]
```

Chaque trait du diagramme deviendra une force sur le schéma. C'est la meilleure garantie de n'en oublier aucune, et de n'en inventer aucune.

::: facile
On choisit l'objet étudié : le **système**.
On écrit le système au centre.
On écrit autour les objets qui agissent sur lui.
On relie chaque objet au système par un trait.
Chaque trait donne une force.
:::

## Le poids, une action à distance

La Terre attire vers elle tous les objets situés à son voisinage. Cette action à distance est modélisée par une force appelée **poids**, notée $\vec{P}$.

Ses caractéristiques sont toujours les mêmes : le point d'application est le **centre de gravité** de l'objet, la direction est la **verticale** du lieu, le sens est **vers le bas** (vers le centre de la Terre).

Il ne faut pas confondre le poids et la **masse**. La masse, exprimée en kilogrammes (kg), mesure la quantité de matière qui constitue l'objet : elle se mesure avec une balance et ne dépend pas du lieu.

Une pièce de 5 kg a la même masse à Paris, au sommet du mont Blanc ou sur la Lune. Le poids, exprimé en newtons, est une force : il dépend du lieu, parce que l'attraction n'est pas la même partout.

::: facile
La Terre attire tous les objets.
Cette force s'appelle le **poids**.
Le poids va vers le bas.
La **masse** est la quantité de matière, en kilogrammes.
La masse reste la même partout. Le poids change selon le lieu.
:::

## Deux forces qui se compensent

Une pièce posée sur une table reste immobile. Pourtant, son poids la tire vers le bas. Si elle ne tombe pas, c'est que la table exerce sur elle une action de contact dirigée vers le haut : c'est la **réaction** de la table, notée $\vec{R}$.

Deux forces qui ont la **même direction**, la **même valeur** et des **sens opposés** se **compensent** : leurs effets s'annulent. Un objet immobile est soumis à des forces qui se compensent.

Ce constat simple est un outil puissant : il permet de calculer une force que l'on ne sait pas mesurer directement, comme la réaction d'un appui ou la tension d'un câble.

> **À retenir** : pour étudier un objet, on choisit le système, on fait l'inventaire des actions qu'il subit (diagramme objet-interaction), puis on modélise chacune par une force. Si l'objet est immobile, les forces se compensent.

::: facile
Une pièce est posée sur une table.
Son poids la tire vers le bas.
La table la pousse vers le haut.
Les 2 forces ont la même valeur.
Elles **se compensent** : la pièce reste immobile.
:::

# Les formules

## Le poids est proportionnel à la masse

La valeur du poids d'un objet se calcule à partir de sa masse :

$$P = m \times g$$

où $g$ est l'**intensité de la pesanteur** du lieu, exprimée en newtons par kilogramme (N/kg). Sur Terre, $g \approx 9{,}81$ N/kg : chaque kilogramme de matière est attiré avec une force de 9,81 N. Attention aux unités : la masse doit être en kilogrammes pour obtenir un poids en newtons.

**Ce que cela représente.**

- **Données.** La masse $m$ de l'objet, en kg, et l'intensité de la pesanteur $g$, en N/kg.
- **Résultat.** $P = m \times g$ : le poids est **proportionnel** à la masse, de coefficient $g$ ; si $m$ double, $P$ double.
- **Interprétation.** Le graphique de $P$ en fonction de $m$ est une droite qui passe par l'origine. On y lit qu'une pièce de 5 kg pèse 49,1 N et une pièce de 12 kg, 117,7 N.

![Droite P = 9,81 × m passant par l'origine ; 5 kg donnent 49,1 N, 12 kg donnent 117,7 N](img/frc-poids.svg)

Par exemple, pour une masse de 5 kg :

$$P = 5 \times 9{,}81 = 49{,}05 \approx 49{,}1 \text{ N}$$

## La condition d'équilibre

Lorsqu'un objet posé sur un support est immobile, son poids $\vec{P}$ et la réaction $\vec{R}$ du support se compensent. On traduit cette phrase par une égalité entre **vecteurs** :

$$\vec{P} + \vec{R} = \vec{0}$$

Pour additionner deux forces sur un schéma, on place les flèches **bout à bout** : on trace la première, puis la seconde à partir de l'extrémité de la première. Si l'on revient au point de départ, la somme est le vecteur nul.

**Ce que cela représente.**

- **Données.** Un objet soumis à son poids, 118 N, et à la réaction de son support.
- **Méthode.** On place les flèches bout à bout : si l'on revient au point de départ, $\vec{P} + \vec{R} = \vec{0}$.
- **Résultat.** Premier dessin : $R = P = 118$ N, donc $\vec{P} + \vec{R} = \vec{0}$. Second dessin : $R = 59$ N, il reste $P - R = 59$ N vers le bas.
- **Interprétation.** Dans le premier cas, l'objet est en équilibre ; dans le second, les forces ne se compensent pas et l'objet se met en mouvement.

![1. P puis R bout à bout : on revient au départ, somme nulle. 2. R plus courte que P : il reste 59 N vers le bas, pas d'équilibre](img/frc-somme.svg)

En valeurs, pour deux forces verticales qui se compensent, la condition d'équilibre s'écrit simplement :

$$R = P$$

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $m$ | masse, en kg | 12 kg indiqués sur le bon de pesée |
| $g$ | intensité de la pesanteur, 9,81 N/kg sur Terre | la même pour toutes les pièces de l'atelier |
| $P$ | valeur du poids, en N | 117,7 N pour la pièce de 12 kg |
| $R$ | valeur de la réaction d'un appui, en N | la table qui porte la pièce |
| $T$ | valeur de la tension d'un câble, en N | le câble du palan |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Proportionnalité<br/>(maths, 3ème)"] --> N["Forces, poids,<br/>équilibre (3ème)"]
    N --> I["Principe d'inertie<br/>(2nde)"]
    I --> L["Lois de Newton<br/>(1ère)"]
    L --> F["Frottement<br/>(Tle)"]
    F --> S["Statique du solide<br/>(BUT)"]
```

Ce cours est le premier maillon du fil 1. On y apprend la démarche qui servira jusqu'au BUT : **choisir le système, faire l'inventaire des actions, modéliser chacune par une force**, puis vérifier que les forces se compensent. Le calcul du poids n'est qu'une [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), et la somme des flèches est une première rencontre avec les [vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md).

En Seconde, le [principe d'inertie](principe-inertie-forces.md) montre que la même condition s'applique à un objet qui se déplace **en ligne droite à vitesse constante**. En Première, les [lois de Newton](lois-newton-equilibre.md) transforment l'équilibre en équations sur deux axes. Au BUT, la [statique du solide](statique-solide-liaisons.md) ajoute les effets de rotation pour vérifier un montage d'usinage complet.

# Exemple travaillé

**Une pièce d'aluminium de masse 12 kg repose sur la table d'une fraiseuse.** On cherche les caractéristiques de la force exercée par la table sur la pièce, et on veut représenter les forces à l'échelle 1 cm pour 20 N.

**Étape 1, faire l'inventaire des actions.** Le système étudié est la pièce. Deux objets agissent sur elle : la Terre, à distance, et la table, par contact. Le diagramme objet-interaction compte donc deux traits, et la pièce est soumise à deux forces : son poids $\vec{P}$ et la réaction $\vec{R}$ de la table.

**Étape 2, calculer la valeur du poids.** La masse est bien en kilogrammes, on applique directement $P = m \times g$ :

$$P = 12 \times 9{,}81 = 117{,}72 \approx 117{,}7 \text{ N}$$

**Étape 3, écrire la condition d'équilibre.** La pièce est immobile, donc les deux forces qu'elle subit se compensent :

$$\vec{P} + \vec{R} = \vec{0}$$

La réaction a donc la même direction que le poids (verticale), le sens opposé (vers le haut) et la même valeur :

$$R = P = 117{,}7 \text{ N}$$

**Étape 4, représenter les forces à l'échelle.** Avec 1 cm pour 20 N, la longueur de chaque flèche est :

$$\frac{117{,}7}{20} \approx 5{,}9 \text{ cm}$$

![Pièce de 12 kg sur la table, échelle 1 cm pour 20 N : P = 117,7 N vers le bas depuis le centre, R = 117,7 N vers le haut depuis le contact, deux flèches de 5,9 cm](img/frc-graphe-ex.svg)

**Sur le schéma.**

- **Les deux flèches.** Elles mesurent 5,9 cm : même longueur, donc même valeur, 117,7 N.
- **Points d'application.** Le poids part du centre de gravité de la pièce, la réaction du milieu de la surface de contact.
- **Interprétation.** La table n'exerce pas une force fixée à l'avance : elle s'adapte à ce qu'on pose dessus. Avec une pièce de 24 kg, la réaction serait deux fois plus grande.

# Pièges classiques

> **Piège classique** : confondre masse et poids. Dans la vie courante, on dit « la pièce pèse 5 kg » ; en physique, on dit que sa **masse** vaut 5 kg et que son **poids** vaut $5 \times 9{,}81 = 49{,}1$ N. Une force s'exprime toujours en newtons : on convertit la masse en poids avant tout calcul de force.

> **Piège n°2** : oublier une force, ou en inventer une. Sur une pièce posée, il y a au moins deux forces : le poids et la réaction de l'appui. Si un câble, une main ou un vérin touche la pièce, il faut l'ajouter.
>
> En revanche, « l'élan » ou « la vitesse » ne sont pas des forces. La méthode sûre est le diagramme objet-interaction : un trait par objet qui agit, une force par trait, et rien d'autre.

> **Piège n°3** : représenter deux forces qui se compensent par des flèches de longueurs différentes. Si l'objet est immobile, les flèches opposées doivent avoir **la même longueur** à l'échelle choisie. Une flèche de 5,9 cm face à une flèche de 4 cm signale une erreur de calcul ou d'échelle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le palan qui monte une caisse

Un palan soulève verticalement une caisse de masse 8 kg, **à vitesse constante**.

1. Faire l'inventaire des actions qui s'exercent sur la caisse.
2. Calculer la valeur du poids de la caisse.
3. Déterminer les caractéristiques de la force exercée par le câble sur la caisse.
4. Le dynamomètre placé sur le câble indique-t-il une autre valeur lorsque le palan s'arrête ?

**Solution**

1. Le système étudié est la caisse. Deux objets agissent sur elle : la Terre (action à distance, le poids $\vec{P}$) et le câble (action de contact, la tension $\vec{T}$).

2. La masse est en kilogrammes, donc :

   $$P = 8 \times 9{,}81 = 78{,}48 \approx 78{,}5 \text{ N}$$

3. Une caisse qui monte en ligne droite à vitesse constante ne gagne ni ne perd de vitesse : les forces qu'elle subit se compensent, comme si elle était immobile (le principe d'inertie, vu en Seconde, le justifiera). La tension du câble est donc verticale, dirigée vers le haut, appliquée au point d'attache, de valeur :

   $$T = P = 78{,}5 \text{ N}$$

4. Non. À l'arrêt, la caisse est immobile : les forces se compensent encore, et $T = 78{,}5$ N. Le dynamomètre indique la même valeur en montée régulière, en descente régulière et à l'arrêt. Sa valeur ne change que pendant un démarrage ou un freinage, lorsque la vitesse varie.

::: demonstration

**Données.** $m = 8$ kg ; $g = 9{,}81$ N/kg ; mouvement rectiligne à vitesse constante.

**Système.** La caisse, dans le référentiel de l'atelier.

**Inventaire.** $\vec{P}$ (Terre, à distance) et $\vec{T}$ (câble, contact).

**Poids.**

$$P = m \times g$$

Application numérique :

$$P = 8 \times 9{,}81$$

On effectue la multiplication :

$$P = 78{,}48 \text{ N} \approx 78{,}5 \text{ N}$$

**Condition d'équilibre.** La vitesse est constante, donc les forces se compensent :

$$\vec{T} + \vec{P} = \vec{0}$$

On isole $\vec{T}$ en retranchant $\vec{P}$ aux deux membres :

$$\vec{T} = -\vec{P}$$

Deux vecteurs opposés ont la même valeur et des sens contraires :

$$T = P$$

**Conclusion.** $T = 78{,}5$ N, verticale, vers le haut.

:::

```python run
m = 8      # masse de la caisse, en kg
g = 9.81   # intensité de la pesanteur, en N/kg
P = m * g
T = P      # vitesse constante : les forces se compensent
print(f"P = {P:.2f} N, donc T = {T:.1f} N vers le haut")
```

![Palan montant une caisse de 8 kg à vitesse constante : T = 78,5 N vers le haut, P = 78,5 N vers le bas, flèches de même longueur](img/frc-graphe-ex1.svg)

**Sur le schéma.**

- **Flèches orange et violette.** La tension et le poids ont la même longueur : 78,5 N chacune.
- **Flèche verte.** En pointillés, elle indique le sens du mouvement ; ce n'est pas une force.
- **Interprétation.** Une vitesse ne « demande » pas de force supplémentaire : tant qu'elle reste constante, les forces se compensent.

## Exercice 2 — La même pièce sur la Lune

Une pièce de masse 5 kg est emportée sur la Lune, où l'intensité de la pesanteur vaut $g_{\text{Lune}} = 1{,}62$ N/kg.

1. Quelle est la masse de la pièce sur la Lune ? Justifier.
2. Calculer la valeur de son poids sur Terre, puis sur la Lune.
3. Combien de fois la pièce est-elle plus facile à soulever sur la Lune ?

**Solution**

1. La masse mesure une quantité de matière : elle ne dépend pas du lieu. Sur la Lune, la masse de la pièce vaut toujours **5 kg**.

2. Sur Terre :

   $$P_{\text{Terre}} = 5 \times 9{,}81 = 49{,}05 \approx 49{,}1 \text{ N}$$

   Sur la Lune :

   $$P_{\text{Lune}} = 5 \times 1{,}62 = 8{,}1 \text{ N}$$

3. On calcule le quotient des deux poids :

   $$\frac{49{,}05}{8{,}1} \approx 6{,}1$$

   La pièce est environ **6 fois plus facile à soulever** sur la Lune, alors que sa quantité de matière n'a pas changé.

::: demonstration

**Données.** $m = 5$ kg ; $g_{\text{Terre}} = 9{,}81$ N/kg ; $g_{\text{Lune}} = 1{,}62$ N/kg.

**Masse.** Elle ne dépend pas du lieu : $m_{\text{Lune}} = m_{\text{Terre}} = 5$ kg.

**Poids sur Terre.**

$$P_{\text{Terre}} = m \times g_{\text{Terre}} = 5 \times 9{,}81 = 49{,}05 \text{ N}$$

**Poids sur la Lune.**

$$P_{\text{Lune}} = m \times g_{\text{Lune}} = 5 \times 1{,}62 = 8{,}1 \text{ N}$$

**Comparaison.** On remplace chaque poids par son expression :

$$\frac{P_{\text{Terre}}}{P_{\text{Lune}}} = \frac{m \times g_{\text{Terre}}}{m \times g_{\text{Lune}}}$$

La masse $m$ est un facteur commun au numérateur et au dénominateur, et elle n'est pas nulle : on simplifie par $m$.

$$\frac{P_{\text{Terre}}}{P_{\text{Lune}}} = \frac{g_{\text{Terre}}}{g_{\text{Lune}}}$$

Application numérique :

$$\frac{P_{\text{Terre}}}{P_{\text{Lune}}} = \frac{9{,}81}{1{,}62} \approx 6{,}1$$

**Conclusion.** Le rapport ne dépend que des deux valeurs de $g$ : il serait le même pour n'importe quel objet.

:::

```python run
m = 5            # masse de la pièce, en kg (la même partout)
g_terre = 9.81   # N/kg
g_lune = 1.62    # N/kg
P_terre = m * g_terre
P_lune = m * g_lune
print(f"Terre : {P_terre:.2f} N ; Lune : {P_lune:.2f} N")
print(f"rapport : {P_terre / P_lune:.1f}")
```

![Barres du poids de la même pièce de 5 kg : 49,1 N sur Terre, 8,1 N sur la Lune](img/frc-graphe-ex2.svg)

**Sur le graphe.**

- **Les deux barres.** Elles représentent le poids d'une **même** masse de 5 kg, sur la Terre et sur la Lune.
- **Barre de la Lune.** Elle est environ 6 fois plus courte, comme le rapport $9{,}81 / 1{,}62 \approx 6{,}1$.
- **Interprétation.** La masse s'exprime en kilogrammes et ne change pas ; le poids s'exprime en newtons et dépend de $g$.

## Exercice 3 — Le carter sur deux cales (exercice pivot : contrôle sur marbre)

Au service contrôle, un carter de masse 18 kg est posé sur deux cales identiques, placées à la même distance $a$ de part et d'autre du milieu du carter.

![Carter de 18 kg posé sur deux cales identiques, à égale distance a du milieu, sur le marbre de contrôle](img/frc-montage.svg)

1. Faire l'inventaire des actions qui s'exercent sur le carter.
2. Calculer la valeur du poids du carter.
3. Déterminer la valeur de la force exercée par chaque cale.
4. Vérifier le résultat en plaçant les flèches bout à bout.

**Solution**

1. Le système étudié est le carter. Trois objets agissent sur lui : la Terre (le poids $\vec{P}$, appliqué au milieu, vers le bas), la cale de gauche (la réaction $\vec{R_1}$, vers le haut) et la cale de droite (la réaction $\vec{R_2}$, vers le haut).

2. La valeur du poids est :

   $$P = 18 \times 9{,}81 = 176{,}58 \approx 176{,}6 \text{ N}$$

3. Le carter est immobile : à elles deux, les réactions compensent le poids :

   $$R_1 + R_2 = P$$

   Les cales sont placées symétriquement par rapport au milieu, où s'applique le poids : aucune n'a de raison de porter plus que l'autre, donc $R_1 = R_2$ et :

   $$R_1 = R_2 = \frac{176{,}6}{2} = 88{,}3 \text{ N}$$

4. On trace $\vec{P}$ vers le bas, puis $\vec{R_1}$ et $\vec{R_2}$ vers le haut, bout à bout : $88{,}3 + 88{,}3 = 176{,}6$ N, on revient au point de départ, la somme est nulle ✓.

::: demonstration

**Données.** $m = 18$ kg ; $g = 9{,}81$ N/kg ; cales symétriques par rapport au centre de gravité.

**Système.** Le carter. **Inventaire.** $\vec{P}$, $\vec{R_1}$, $\vec{R_2}$, toutes verticales.

**Poids.**

$$P = m \times g = 18 \times 9{,}81 = 176{,}58 \text{ N}$$

**Condition d'équilibre.** Le carter est immobile :

$$\vec{P} + \vec{R_1} + \vec{R_2} = \vec{0}$$

Les trois forces sont verticales ; en valeurs (vers le haut compté positivement) :

$$R_1 + R_2 - P = 0$$

On ajoute $P$ aux deux membres :

$$R_1 + R_2 = P$$

**Symétrie.** Les cales sont à la même distance du centre de gravité, donc $R_1 = R_2 = R$ :

On remplace $R_1$ et $R_2$ par $R$ :

$$R + R = P \quad \text{soit} \quad 2 \, R = P$$

On divise les deux membres par 2 :

$$R = \frac{P}{2}$$

Application numérique :

$$R = \frac{176{,}58}{2} = 88{,}29 \text{ N} \approx 88{,}3 \text{ N}$$

**Vérification.** $88{,}29 + 88{,}29 - 176{,}58 = 0$ ✓

**Conclusion.** Chaque cale exerce une force verticale, vers le haut, de 88,3 N.

:::

```python run
m = 18     # masse du carter, en kg
g = 9.81   # N/kg
P = m * g
R = P / 2  # cales symétriques : chacune porte la moitié du poids
print(f"P = {P:.2f} N ; R1 = R2 = {R:.2f} N")
print(f"vérification : R1 + R2 - P = {R + R - P:.2f} N")
```

![Le carter et ses trois forces : P = 176,6 N au milieu vers le bas, R1 = R2 = 88,3 N sous les cales vers le haut ; bout à bout, P puis R1 puis R2 reviennent au départ](img/frc-graphe-ex3.svg)

**Sur le schéma.**

- **Flèches orange.** Chacune mesure la moitié de la flèche violette : chaque cale porte la moitié du poids.
- **Encadré.** Les flèches placées bout à bout reviennent au point de départ : la somme des forces est nulle.
- **Interprétation.** Si l'on rapprochait une cale du milieu, elle porterait plus que l'autre ; ce partage se calcule avec la notion de moment, en [statique du solide](statique-solide-liaisons.md).

# Ce qu'il faut retenir

- Une action mécanique se modélise par une force, représentée par une flèche : point d'application, direction, sens et valeur en newtons.
- Le diagramme objet-interaction donne l'inventaire des actions : une force par objet qui agit sur le système.
- Le poids est vertical, dirigé vers le bas, et proportionnel à la masse ; la masse (kg) ne dépend pas du lieu, le poids (N) dépend de $g$.
  - $\boldsymbol{P = m \times g}$
  - $\boldsymbol{g \approx 9{,}81 \text{ N/kg sur Terre}}$
- Un objet immobile, ou en mouvement rectiligne à vitesse constante, est soumis à des forces qui se compensent.
  - $\boldsymbol{\vec{P} + \vec{R} = \vec{0}}$
- La condition d'équilibre permet de calculer une force inconnue : la réaction d'un appui, la tension d'un câble, la part portée par chaque cale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Faire l'inventaire des forces | diagramme objet-interaction : une force par objet qui agit | Ce que la notion représente |
| Représenter une force | flèche : point, direction, sens, longueur à l'échelle | Ce que la notion représente |
| Calculer un poids | $P = m \times g$, $g \approx 9{,}81$ N/kg | Les formules |
| Trouver la réaction d'un support | équilibre : $R = P$ | Exemple travaillé |
| Trouver la tension d'un câble | vitesse constante ou arrêt : $T = P$ | Exercice 1 |
| Distinguer masse et poids | masse en kg (fixe), poids en N (dépend de $g$) | Exercice 2 |
| Partager un poids sur deux appuis symétriques | $R_1 = R_2 = P / 2$ | Exercice 3 |

# Ressources et liens

- [Vidéos : modéliser une action par une force, 3ème (YouTube)](https://www.youtube.com/results?search_query=mod%C3%A9liser+une+action+par+une+force+3%C3%A8me)
- [Vidéos : le diagramme objet-interaction (YouTube)](https://www.youtube.com/results?search_query=diagramme+objet+interaction+3%C3%A8me)
- [Vidéos : la différence entre masse et poids (YouTube)](https://www.youtube.com/results?search_query=masse+et+poids+3%C3%A8me+physique)
- [Vidéos : objet en équilibre, forces qui se compensent (YouTube)](https://www.youtube.com/results?search_query=forces+qui+se+compensent+%C3%A9quilibre+3%C3%A8me)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
