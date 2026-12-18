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

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « Mouvement et interactions » : actions de contact et à distance modélisées par des forces, force de pesanteur P = mg, situations d'équilibre statique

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

## Exercice 1 — Le poids d'une clé dynamométrique

**Difficulté : 1/5**

**Énoncé.** Une clé dynamométrique a une masse de 2,5 kg. On prend $g = 9{,}81$ N/kg.

1. Calculer la valeur de son poids.
2. Représenter ce poids par une flèche à l'échelle 1 cm pour 10 N : quelle longueur faut-il tracer ?

**Solution**

1. **Poids.** $P = 2{,}5 \times 9{,}81 \approx 24{,}5$ N.
2. **Flèche.** $24{,}5 / 10 = 2{,}45$ cm : une flèche verticale, vers le bas, partant du centre de la clé, longue d'environ 2,5 cm.

::: demonstration

**Données.** $m = 2{,}5$ kg ; $g = 9{,}81$ N/kg ; échelle 1 cm pour 10 N.

**On cherche.** La valeur du poids et la longueur de sa flèche.

**Raisonnement.** Démonstration directe : on applique $P = m \times g$, puis la règle de l'échelle.

**Étape 1, le poids.** La masse est en kilogrammes :

$$P = m \times g = 2{,}5 \times 9{,}81 = 24{,}525 \text{ N}$$

**Étape 2, la longueur.** Chaque centimètre représente 10 N :

$$\ell = \frac{24{,}525}{10} \approx 2{,}45 \text{ cm}$$

**Conclusion.** Le poids vaut environ 24,5 N ; on le dessine par une flèche verticale, vers le bas, de 2,45 cm.

:::

```python run
MASS_KG = 2.5
GRAVITY = 9.81           # N/kg
SCALE_N_PER_CM = 10


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
print(f"P = {fr(weight, 1)} N")
print(f"flèche : {fr(weight / SCALE_N_PER_CM)} cm vers le bas")
```

![Exercice 1 : clé dynamométrique de 2,5 kg ; poids P = 24,5 N, flèche verticale vers le bas partant du centre de gravité, longue de 2,45 cm à l'échelle 1 cm pour 10 N](img/frc-cle.svg)

**Sur le schéma.**

- **Point noir.** C'est le centre de gravité de la clé, point d'application du poids.
- **Flèche violette.** Elle est verticale, vers le bas, longue de 2,45 cm.
- **Règle.** Elle rappelle l'échelle : 1 cm pour 10 N.
- **Interprétation.** Une flèche de force donne quatre informations : point, direction, sens et valeur.

## Exercice 2 — Le palan qui monte une caisse

**Difficulté : 2/5**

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

## Exercice 3 — La même pièce sur la Lune

**Difficulté : 3/5**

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

## Exercice 4 — Appuyer sur une pièce posée

**Difficulté : 3/5**

**Énoncé.** Une pièce de 4 kg est posée sur l'établi. Pour la tracer, un technicien appuie dessus, verticalement vers le bas, avec une force $F = 30$ N. La pièce reste immobile.

1. Faire l'inventaire des actions qui s'exercent sur la pièce.
2. Calculer le poids de la pièce.
3. Calculer la force $R$ exercée par l'établi.

**Solution**

1. **Inventaire.** Trois objets agissent : la Terre (poids $\vec{P}$, vers le bas), la main (force $\vec{F}$, vers le bas) et l'établi (réaction $\vec{R}$, vers le haut).
2. **Poids.** $P = 4 \times 9{,}81 \approx 39{,}2$ N.
3. **Réaction.** La pièce est immobile, donc la force vers le haut compense les deux forces vers le bas : $R = P + F \approx 69{,}2$ N.

::: demonstration

**Données.** $m = 4$ kg ; $g = 9{,}81$ N/kg ; $F = 30$ N vers le bas ; pièce immobile.

**On cherche.** $P$, puis $R$.

**Raisonnement.** Démonstration directe : les trois forces sont verticales ; à l'équilibre, ce qui pousse vers le haut égale ce qui pousse vers le bas.

**Étape 1, le poids.**

$$P = 4 \times 9{,}81 = 39{,}24 \text{ N}$$

**Étape 2, l'équilibre.** On compte positivement vers le haut :

$$R - P - F = 0$$

On ajoute $P$ et $F$ aux deux membres :

$$R = P + F = 39{,}24 + 30 = 69{,}24 \text{ N}$$

**Conclusion.** L'établi pousse vers le haut avec environ 69,2 N : plus que le poids, car il compense aussi la main.

:::

```python run
MASS_KG = 4
GRAVITY = 9.81           # N/kg
HAND_FORCE_N = 30        # vers le bas


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
reaction = weight + HAND_FORCE_N    # équilibre : vers le haut = vers le bas
print(f"P = {fr(weight)} N, F = {fr(HAND_FORCE_N)} N")
print(f"R = {fr(reaction)} N vers le haut")
```

![Exercice 4 : pièce de 4 kg sur l'établi ; poids P = 39,2 N et force de la main F = 30 N vers le bas ; réaction de l'établi R = 69,2 N vers le haut, aussi longue que P et F mises bout à bout](img/frc-appui.svg)

**Sur le schéma.**

- **Flèches violette et rouge.** Le poids et la force de la main, toutes deux vers le bas.
- **Flèche orange.** La réaction de l'établi, vers le haut, aussi longue que les deux autres mises bout à bout.
- **Interprétation.** Un appui ne porte pas « le poids » : il fournit la force qu'il faut pour que tout se compense.

## Exercice 5 — Deux caisses accrochées l'une sous l'autre

**Difficulté : 4/5**

**Énoncé.** Un palan tient, immobile, une caisse A de 12 kg. Sous la caisse A, un second câble tient une caisse B de 5 kg. On note $T_1$ la tension du câble du palan et $T_2$ celle du câble entre A et B.

1. En étudiant la caisse B seule, calculer $T_2$.
2. En étudiant la caisse A seule, calculer $T_1$.
3. Retrouver $T_1$ en étudiant l'ensemble des deux caisses.

**Solution**

1. **Caisse B.** Deux forces : son poids $P_B = 5 \times 9{,}81 \approx 49{,}1$ N vers le bas, et $T_2$ vers le haut. Donc $T_2 \approx 49{,}1$ N.
2. **Caisse A.** Trois forces : $T_1$ vers le haut, son poids $P_A \approx 117{,}7$ N et le câble du bas, qui la tire vers le bas avec $T_2$. Donc $T_1 = P_A + T_2 \approx 166{,}8$ N.
3. **Ensemble.** Le câble entre A et B est intérieur au système : il ne compte pas. Il reste $T_1 = P_A + P_B \approx 166{,}8$ N, le même résultat.

::: demonstration

**Données.** $m_A = 12$ kg ; $m_B = 5$ kg ; $g = 9{,}81$ N/kg ; tout est immobile.

**On cherche.** $T_2$ puis $T_1$, de deux façons.

**Raisonnement.** Démonstration directe : on choisit un système, on fait l'inventaire des forces extérieures à ce système, puis on écrit que les forces verticales se compensent.

**Étape 1, la caisse B.** Les forces sont $T_2$ vers le haut et $P_B$ vers le bas :

$$T_2 = P_B = 5 \times 9{,}81 = 49{,}05 \text{ N}$$

**Étape 2, la caisse A.** Elle subit $T_1$ vers le haut, son poids et le câble du bas vers le bas :

$$T_1 = P_A + T_2 = 117{,}72 + 49{,}05 = 166{,}77 \text{ N}$$

**Étape 3, l'ensemble.** Les seules forces extérieures sont $T_1$ et les deux poids :

$$T_1 = (m_A + m_B) \times g = 17 \times 9{,}81 = 166{,}77 \text{ N}$$

**Conclusion.** $T_2 \approx 49{,}1$ N et $T_1 \approx 166{,}8$ N ; le câble du haut porte les deux caisses, celui du bas la seule caisse B.

:::

```python run
MASS_A_KG = 12
MASS_B_KG = 5
GRAVITY = 9.81           # N/kg


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


lower_tension = MASS_B_KG * GRAVITY
upper_tension = MASS_A_KG * GRAVITY + lower_tension
whole_system = (MASS_A_KG + MASS_B_KG) * GRAVITY
print(f"T2 = {fr(lower_tension)} N")
print(f"T1 = {fr(upper_tension)} N")
print(f"vérification avec l'ensemble : {fr(whole_system)} N")
```

![Exercice 5 : caisse A de 12 kg sous le palan, caisse B de 5 kg sous A ; câble du haut T1 = 166,8 N, câble du bas T2 = 49,1 N ; poids P_A = 117,7 N et P_B = 49,1 N](img/frc-caisses.svg)

**Sur le schéma.**

- **À gauche, la caisse B.** $T_2$ vers le haut compense son poids.
- **Au milieu, la caisse A.** $T_1$ vers le haut compense son poids plus la traction $T_2$ du câble du bas.
- **À droite, l'ensemble.** Le câble intérieur disparaît : $T_1$ compense les deux poids.
- **Interprétation.** Le choix du système décide des forces à compter : une force intérieure ne figure jamais dans l'inventaire.

## Exercice 6 — Le carter sur deux cales

**Difficulté : 4/5**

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

## Exercice 7 — Peser une pièce avec un peson à ressort (exercice pivot : choisir le palan)

**Difficulté : 5/5**

**Énoncé.** L'atelier a deux palans : l'un porte au plus 8 kg, l'autre 10 kg. Pour peser une pièce, on se sert d'un peson à ressort qu'on étalonne d'abord avec des masses connues :

| Masse (kg) | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| Allongement (cm) | 2,0 | 3,9 | 5,9 | 7,9 | 9,8 |

Accrochée au peson, la pièce allonge le ressort de 8,6 cm.

![Exercice 7 : un peson à ressort ; une masse accrochée tire le ressort avec son poids ; l'allongement mesuré sur la règle est proportionnel à cette force ; la pièce inconnue allonge le ressort de 8,6 cm](img/frc-peson.svg)

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ont un quotient constant, le coefficient de proportionnalité ; leur représentation graphique est une droite qui passe par l'origine.

**Rappel.** [La moyenne d'une série](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est la somme des valeurs divisée par leur nombre.

1. Calculer le poids de chaque masse d'étalonnage.
2. Calculer le quotient allongement / poids pour chaque mesure, puis leur moyenne $k$. L'allongement est-il proportionnel au poids ?
3. En déduire le poids, puis la masse de la pièce.
4. Quel palan faut-il utiliser ?

**Solution**

1. **Poids.** 19,62 ; 39,24 ; 58,86 ; 78,48 ; 98,1 N.
2. **Quotients.** Environ 0,1019 ; 0,0994 ; 0,1002 ; 0,1007 ; 0,0999 cm/N, de moyenne $k \approx 0{,}1004$ cm/N. Les quotients sont presque égaux : l'allongement est proportionnel au poids, aux erreurs de lecture près.
3. **Pièce.** $P = 8{,}6 / 0{,}1004 \approx 85{,}7$ N, donc $m = 85{,}7 / 9{,}81 \approx 8{,}7$ kg.
4. **Palan.** 8,7 kg dépasse les 8 kg du petit palan : il faut celui de 10 kg.

**Décision : lever la pièce, d'environ 8,7 kg, avec le palan de 10 kg ; le palan de 8 kg serait en surcharge.**

::: demonstration

**Données.** Cinq masses et leurs allongements ; allongement de la pièce 8,6 cm ; $g = 9{,}81$ N/kg ; palans de 8 et 10 kg.

**On cherche.** Le coefficient $k$, le poids et la masse de la pièce, puis le palan.

**Raisonnement.** Démonstration directe : on vérifie la proportionnalité par les quotients, on en prend la moyenne, puis on divise l'allongement de la pièce par ce coefficient.

**Étape 1, les poids.** Chaque poids vaut $m \times 9{,}81$, par exemple pour 2 kg :

$$P = 2 \times 9{,}81 = 19{,}62 \text{ N}$$

**Étape 2, les quotients.** Pour la première mesure :

$$\frac{2{,}0}{19{,}62} \approx 0{,}1019 \text{ cm/N}$$

Les cinq quotients ont pour moyenne :

$$k = \frac{0{,}1019 + 0{,}0994 + 0{,}1002 + 0{,}1007 + 0{,}0999}{5} \approx 0{,}1004 \text{ cm/N}$$

**Étape 3, la pièce.** L'allongement vaut $k \times P$, donc :

$$P = \frac{8{,}6}{0{,}1004} \approx 85{,}7 \text{ N}$$

On divise par $g$ pour retrouver la masse :

$$m = \frac{85{,}7}{9{,}81} \approx 8{,}7 \text{ kg}$$

**Étape 4, le palan.** On compare aux charges maximales : $8 < 8{,}7 \leq 10$.

**Conclusion.** La pièce pèse environ 85,7 N, soit 8,7 kg : seul le palan de 10 kg convient.

:::

```python run
GRAVITY = 9.81                       # N/kg
MASSES_KG = [2, 4, 6, 8, 10]
STRETCHES_CM = [2.0, 3.9, 5.9, 7.9, 9.8]
PART_STRETCH_CM = 8.6
HOIST_LIMITS_KG = [8, 10]


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weights = [mass * GRAVITY for mass in MASSES_KG]
ratios = [stretch / weight for stretch, weight in zip(STRETCHES_CM, weights)]
coefficient = round(sum(ratios) / len(ratios), 4)   # valeur retenue, au dix-millième
print("quotients :", " ; ".join(fr(ratio, 4) for ratio in ratios), "cm/N")
print(f"k ≈ {fr(coefficient, 4)} cm/N")
part_weight = PART_STRETCH_CM / coefficient
part_mass = part_weight / GRAVITY
print(f"pièce : P ≈ {fr(part_weight)} N, m ≈ {fr(part_mass)} kg")
for limit in HOIST_LIMITS_KG:
    verdict = "convient" if part_mass <= limit else "en surcharge"
    print(f"palan de {limit} kg : {verdict}")
```

![Exercice 7 : allongement du ressort en fonction du poids ; les 5 points d'étalonnage (19,62 N ; 2,0 cm) à (98,1 N ; 9,8 cm) sont alignés avec l'origine, k ≈ 0,1004 cm/N ; la pièce, 8,6 cm, correspond à 85,7 N, soit 8,7 kg, entre les limites des palans 78,5 N (8 kg) et 98,1 N (10 kg)](img/frc-peson-graphe.svg)

**Sur le graphe.**

- **Points bleus.** Ce sont les cinq mesures d'étalonnage, presque sur une droite qui passe par l'origine.
- **Droite violette.** Elle a pour coefficient directeur $k \approx 0{,}1004$ cm/N.
- **Point orange.** L'allongement de 8,6 cm se lit à 85,7 N sur l'axe des poids.
- **Bandes.** La pièce dépasse la limite du palan de 8 kg (78,5 N), mais pas celle du palan de 10 kg (98,1 N).
- **Interprétation.** Un ressort étalonné transforme une longueur en force : c'est le principe du dynamomètre.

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
| Dessiner un poids à l'échelle | longueur = valeur / échelle | Exercice 1 |
| Trouver la réaction d'un support | équilibre : $R = P$ | Exemple travaillé |
| Trouver la tension d'un câble | vitesse constante ou arrêt : $T = P$ | Exercice 2 |
| Distinguer masse et poids | masse en kg (fixe), poids en N (dépend de $g$) | Exercice 3 |
| Équilibrer trois forces sur une même ligne | vers le haut = vers le bas : $R = P + F$ | Exercice 4 |
| Choisir le système étudié | ne compter que les forces extérieures | Exercice 5 |
| Partager un poids sur deux appuis symétriques | $R_1 = R_2 = P / 2$ | Exercice 6 |
| Peser avec un ressort étalonné | allongement proportionnel au poids : $P = x / k$ | Exercice 7 |

# Ressources et liens

- [Vidéos : modéliser une action par une force, 3ème (YouTube)](https://www.youtube.com/results?search_query=mod%C3%A9liser+une+action+par+une+force+3%C3%A8me)
- [Vidéos : le diagramme objet-interaction (YouTube)](https://www.youtube.com/results?search_query=diagramme+objet+interaction+3%C3%A8me)
- [Vidéos : la différence entre masse et poids (YouTube)](https://www.youtube.com/results?search_query=masse+et+poids+3%C3%A8me+physique)
- [Vidéos : objet en équilibre, forces qui se compensent (YouTube)](https://www.youtube.com/results?search_query=forces+qui+se+compensent+%C3%A9quilibre+3%C3%A8me)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
