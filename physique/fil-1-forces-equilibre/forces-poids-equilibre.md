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

**À la fin de ce cours, vous saurez :**

- faire l'inventaire des forces qui agissent sur un objet (exercices 2, 4, 5 et 6) ;
- calculer un poids et le représenter par une flèche à l'échelle (exercices 1 et 3) ;
- trouver une force inconnue sur un objet immobile : appui, câble ou cale (exercices 2, 4, 5 et 6) ;
- peser un objet avec un ressort étalonné (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Actions mécaniques et forces

Votre sac de cours tire sur votre épaule. Votre pied pousse un ballon. Un aimant attire un clou sans le toucher. À chaque fois, un objet agit sur un autre.

On dit que le premier exerce sur le second une **action mécanique**. Une action mécanique peut mettre un objet en mouvement, modifier son mouvement, le déformer, ou au contraire le maintenir immobile. On distingue deux familles :

- les **actions de contact** n'existent que si les deux objets se touchent. Exemples : le pied qui pousse le ballon, la table qui porte un livre, ou, à l'atelier, le câble qui tient une charge ;
- les **actions à distance** s'exercent sans contact. Exemples : l'attraction de la Terre, l'action d'un aimant.

Pour raisonner sur une action mécanique, le physicien la **modélise par une force**. Une force est caractérisée par quatre éléments, que l'on représente par un **segment fléché** :

- son **point d'application** : l'endroit où s'exerce l'action, c'est l'origine de la flèche ;
- sa **direction** : la droite qui porte la flèche (verticale, horizontale, inclinée) ;
- son **sens** : vers le haut ou vers le bas, vers la gauche ou vers la droite ;
- sa **valeur**, exprimée en **newtons** (symbole N) et mesurée avec un **dynamomètre**, un appareil à ressort. Sur un schéma, la longueur de la flèche est proportionnelle à la valeur, selon une échelle que l'on indique toujours, par exemple 1 cm pour 20 N.

![1. Une flèche de force : point d'application, direction, sens et longueur proportionnelle à la valeur. 2. Pièce posée sur une table : le poids P vers le bas, la réaction R de la table vers le haut, même longueur](img/frc-fleche.svg)

::: facile
Un objet peut agir sur un autre objet.
Il peut le toucher, comme une main qui pousse.
Il peut agir de loin, comme un aimant.
On dessine cette action avec une flèche : une **force**.
La valeur d'une force se mesure en **newtons**, avec le symbole N.
:::

## Le diagramme objet-interaction

Avant de dessiner la moindre flèche, on choisit le **système étudié** : c'est l'objet dont on veut comprendre le comportement. Puis on fait l'inventaire de tout ce qui agit sur lui.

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

La Terre attire vers elle tous les objets situés à son voisinage. Cette action à distance est modélisée par une force appelée **poids**, notée $\vec{P}$. La petite flèche au-dessus de la lettre rappelle qu'une force a une direction et un sens. Sans la flèche, $P$ désigne seulement sa valeur, en newtons.

Ses caractéristiques sont toujours les mêmes :

- son point d'application est le **centre de gravité** de l'objet ;
- sa direction est la **verticale** du lieu ;
- son sens est **vers le bas**, vers le centre de la Terre.

Il ne faut pas confondre le poids et la **masse**. La masse, exprimée en kilogrammes (kg), mesure la quantité de matière qui constitue l'objet : elle se mesure avec une balance et ne dépend pas du lieu.

Une pièce de 5 kg a la même masse à Paris, au sommet du mont Blanc ou sur la Lune. Le poids, exprimé en newtons, est une force : il dépend du lieu, parce que l'attraction n'est pas la même partout. Sur la Lune, il est environ six fois plus petit que sur Terre.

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

Deux sacs identiques, pris ensemble, sont attirés deux fois plus fort qu'un seul. Le poids est donc **proportionnel** à la masse :

$$P = m \times g$$

Le coefficient $g$ est l'**intensité de la pesanteur** du lieu, en newtons par kilogramme (N/kg). Sur Terre, $g \approx 9{,}81$ N/kg : chaque kilogramme est attiré avec une force de 9,81 N.

La masse doit être en **kilogrammes** pour obtenir un poids en newtons. Si elle est donnée en grammes, on la divise d'abord par 1 000 : 500 g font 0,5 kg.

Certains énoncés arrondissent $g$ à 9,8 ou à 10 N/kg. Prenez alors la valeur de l'énoncé.

Par exemple, pour une pièce de 5 kg :

$$P = 5 \times 9{,}81 = 49{,}05 \approx 49{,}1 \text{ N}$$

**Ce que cela représente.**

- **Données.** La masse $m$ de l'objet, en kg, et l'intensité de la pesanteur $g$, en N/kg.
- **Résultat.** $P = m \times g$ : si $m$ double, $P$ double.
- **Interprétation.** Le graphique de $P$ en fonction de $m$ est une droite qui passe par l'origine. On y lit 49,1 N pour 5 kg et 117,7 N pour 12 kg.

![Droite P = 9,81 × m passant par l'origine ; 5 kg donnent 49,1 N, 12 kg donnent 117,7 N](img/frc-poids.svg)

::: demonstration Du quotient P/m à la formule P = m × g

**Données.** On pèse plusieurs objets au même endroit. L'expérience montre que le quotient du poids $P$ par la masse $m$ est le même pour tous. On note $g$ ce quotient.

**On cherche.** L'expression de $P$, puis celle de $m$.

**Raisonnement.** Démonstration directe : on part de la définition de $g$ et on multiplie les deux membres par la masse.

**Étape 1, écrire la définition de g.** La masse n'est pas nulle, donc le quotient existe :

$$g = \frac{P}{m}$$

**Étape 2, isoler le poids.** On multiplie les deux membres par $m$ :

$$P = m \times g$$

**Étape 3, retrouver la masse.** On divise les deux membres par $g$, qui n'est pas nul :

$$m = \frac{P}{g}$$

**Conclusion.** Le poids, en newtons, est proportionnel à la masse, en kilogrammes. Le coefficient de proportionnalité est $g$, en N/kg.

**Source.** [Ministère de l'Éducation nationale, La relation mathématique entre poids, masse et intensité de la pesanteur, Éduscol, décembre 2018](https://eduscol.education.gouv.fr/sites/default/files/document/ra18c4phchrelation-poids-masse1044112pdf-76539.pdf)

:::

## Un objet immobile : les forces se compensent

Un objet est posé sur un support et reste immobile. Deux forces verticales agissent sur lui : son poids, vers le bas, et la réaction du support, vers le haut. Elles se compensent, donc leurs valeurs sont égales :

$$R = P$$

Quand il y a plus de deux forces verticales, la règle est la même : **le total vers le haut est égal au total vers le bas**.

Pour le voir sur un schéma, on place les flèches **bout à bout**. On trace la première, puis la seconde à partir de la pointe de la première. Si l'on revient au point de départ, les forces se compensent.

**Ce que cela représente.**

- **Données.** Un objet dont le poids vaut 118 N, et la réaction de son support.
- **Méthode.** On place les flèches bout à bout. Si l'on revient au point de départ, $R = P$.
- **Résultat.** Premier dessin : $R = P = 118$ N, on revient au départ. Second dessin : $R = 59$ N, il reste 59 N vers le bas.
- **Interprétation.** Dans le premier cas, l'objet reste immobile. Dans le second, le support est trop faible : l'objet se met à descendre.

![1. P puis R bout à bout : on revient au départ, les forces se compensent. 2. R plus courte que P : il reste 59 N vers le bas, les forces ne se compensent pas](img/frc-somme.svg)

::: demonstration Deux forces qui se compensent ont la même valeur

**Données.** Un objet immobile, soumis seulement à son poids $\vec{P}$ et à la réaction $\vec{R}$ de son support.

**On cherche.** Le lien entre les valeurs $R$ et $P$.

**Raisonnement.** Démonstration directe. On utilise un outil de Seconde, la somme de deux vecteurs : additionner deux forces, c'est placer leurs flèches bout à bout. On utilise aussi la première loi de Newton : un objet qui reste immobile est soumis à des forces dont la somme est nulle.

**Étape 1, écrire que la somme est nulle.** L'objet reste immobile :

$$\vec{P} + \vec{R} = \vec{0}$$

**Étape 2, isoler la réaction.** On ajoute à chaque membre l'opposé de $\vec{P}$ :

$$\vec{R} = -\vec{P}$$

**Étape 3, comparer les valeurs.** Deux vecteurs opposés ont la même direction, des sens contraires et la même longueur :

$$R = P$$

**Conclusion.** La réaction est verticale, vers le haut, et sa valeur en newtons est celle du poids.

**Source.** [T. Pardoen, LEPL1201, cours 2 : Lois de Newton, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $m$ | masse, en kg | 12 kg indiqués sur le bon de pesée |
| $g$ | intensité de la pesanteur, 9,81 N/kg sur Terre | la même pour toutes les pièces de l'atelier |
| $P$ | valeur du poids, en N | 117,7 N pour la pièce de 12 kg |
| $R$ | valeur de la réaction d'un appui, en N | la table qui porte la pièce |
| $T$ | valeur de la tension d'un câble, c'est-à-dire de la force qu'il exerce, en N | le câble d'un palan, l'appareil qui soulève les charges |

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

**Une pièce d'aluminium de masse 12 kg repose, immobile, sur la table d'une fraiseuse, une machine qui taille le métal.** On cherche les caractéristiques de la force exercée par la table sur la pièce, et on veut représenter les forces à l'échelle 1 cm pour 20 N.

**Étape 1, faire l'inventaire des actions.** Le système étudié est la pièce. Deux objets agissent sur elle : la Terre, à distance, et la table, par contact. Le diagramme objet-interaction compte donc deux traits, et la pièce est soumise à deux forces : son poids $\vec{P}$ et la réaction $\vec{R}$ de la table.

**Étape 2, calculer la valeur du poids.** La masse est bien en kilogrammes, on applique directement $P = m \times g$ :

$$P = 12 \times 9{,}81 = 117{,}72 \approx 117{,}7 \text{ N}$$

**Étape 3, écrire que les forces se compensent.** On sait que la pièce est immobile. Or un objet immobile est soumis à des forces qui se compensent. Donc la réaction a la même direction que le poids (verticale), le sens opposé (vers le haut) et la même valeur :

$$R = P = 117{,}7 \text{ N}$$

**Étape 4, représenter les forces à l'échelle.** Avec 1 cm pour 20 N, la longueur de chaque flèche est :

$$\frac{117{,}7}{20} \approx 5{,}9 \text{ cm}$$

![Pièce de 12 kg sur la table, échelle 1 cm pour 20 N : P = 117,7 N vers le bas depuis le centre, R = 117,7 N vers le haut depuis le contact, deux flèches de 5,9 cm](img/frc-graphe-ex.svg)

**Sur le schéma.**

- **Les deux flèches.** Elles mesurent 5,9 cm : même longueur, donc même valeur, 117,7 N.
- **Points d'application.** Le poids part du centre de gravité de la pièce, la réaction du milieu de la surface de contact.
- **Comparer les flèches.** Elles ne commencent pas à la même hauteur : on compare leurs longueurs, pas la hauteur de leurs pointes.
- **Interprétation.** La table n'exerce pas une force fixée à l'avance : elle s'adapte à ce qu'on pose dessus. Avec une pièce de 24 kg, la réaction serait deux fois plus grande.

# Pièges classiques

> **Piège classique** : confondre masse et poids.
>
> **Copie fautive.** « La pièce pèse 5 kg, donc la table pousse avec une force de 5 kg. »
>
> **Diagnostic.** 5 kg est une masse. Une force s'exprime toujours en newtons.
>
> **Correction.** Le poids vaut $5 \times 9{,}81 \approx 49{,}1$ N, donc la table pousse avec 49,1 N.

> **Piège n°2** : oublier de convertir les grammes.
>
> **Copie fautive.** « Pour une pomme de 200 g, $P = 200 \times 9{,}81 = 1\,962$ N. »
>
> **Diagnostic.** C'est le poids d'un objet de 200 kg : impossible pour une pomme. La masse doit être en kilogrammes.
>
> **Correction.** 200 g font 0,2 kg, donc $P = 0{,}2 \times 9{,}81 \approx 2{,}0$ N.

> **Piège n°3** : oublier une force, ou en inventer une.
>
> **Copie fautive.** « Le ballon roule, donc son élan est une force. »
>
> **Diagnostic.** Aucun objet n'exerce « l'élan » ou « la vitesse » : ce ne sont pas des forces.
>
> **Correction.** On fait le diagramme objet-interaction : un trait par objet qui agit, une force par trait, et rien d'autre.

> **Piège n°4** : croire qu'un appui pousse toujours avec une force égale au poids de l'objet.
>
> **Copie fautive.** « J'appuie avec 30 N sur une pièce dont le poids vaut 39 N. La table pousse avec 39 N. »
>
> **Diagnostic.** Il y a trois forces, pas deux : la main compte aussi.
>
> **Correction.** Le total vers le haut est égal au total vers le bas : $39 + 30 = 69$ N.

> **Piège n°5** : dessiner des flèches de longueurs différentes pour deux forces qui se compensent.
>
> **Copie fautive.** Sur un objet immobile, une flèche de 5,9 cm vers le bas et une flèche de 4 cm vers le haut.
>
> **Diagnostic.** À l'échelle 1 cm pour 20 N, ces flèches veulent dire 118 N et 80 N : l'objet devrait descendre.
>
> **Correction.** Même valeur, donc même longueur : 5,9 cm pour les deux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. On prend $g = 9{,}81$ N/kg sur Terre.

## Exercice 1 — Le poids d'une clé dynamométrique

**Difficulté : 1/5**

Une clé dynamométrique sert à serrer une vis avec la bonne force. Celle-ci a une masse de 2,5 kg.

1. Calculez la valeur de son poids, en newtons.
2. On représente ce poids à l'échelle 1 cm pour 10 N. Calculez la longueur de la flèche.

**Solution**

1. **Poids.** La masse est en kilogrammes, on applique la formule : $P = 2{,}5 \times 9{,}81 = 24{,}525$, soit environ 24,5 N.
2. **Flèche.** Chaque centimètre représente 10 N : $24{,}5 \div 10 = 2{,}45$ cm. La flèche est verticale, vers le bas, et part du centre de gravité de la clé.

![Exercice 1 : clé dynamométrique de 2,5 kg ; poids P = 24,5 N, flèche verticale vers le bas partant du centre de gravité, longue de 2,45 cm à l'échelle 1 cm pour 10 N](img/frc-cle.svg)

**Sur le schéma.**

- **Point noir.** C'est le centre de gravité de la clé, point d'application du poids.
- **Flèche violette.** Elle est verticale, vers le bas, longue de 2,45 cm.
- **Règle.** Elle rappelle l'échelle : 1 cm pour 10 N.
- **Interprétation.** Une flèche de force donne quatre informations : point, direction, sens et valeur.

## Exercice 2 — La caisse suspendue au palan

**Difficulté : 2/5**

Un palan est un appareil qui soulève les charges avec un câble. Il tient une caisse de 8 kg, immobile au-dessus du sol. On néglige la masse du câble.

1. Citez les deux objets qui agissent sur la caisse.
2. Calculez la valeur du poids de la caisse.
3. Donnez la direction, le sens et la valeur de la force exercée par le câble.
4. On accroche une seconde caisse de 8 kg à la première. Tout est immobile. Calculez la nouvelle tension du câble du palan.

**Solution**

1. **Inventaire.** Le système est la caisse. La Terre agit à distance : c'est le poids $\vec{P}$. Le câble agit par contact : c'est la tension $\vec{T}$.
2. **Poids.** $P = 8 \times 9{,}81 = 78{,}48$, soit environ 78,5 N.
3. **Tension.** On sait que la caisse est immobile, donc les deux forces se compensent. La tension est verticale, vers le haut, et $T = P \approx 78{,}5$ N.
4. **Deux caisses.** La masse suspendue double, donc le poids double, et la tension aussi : $T = 16 \times 9{,}81 \approx 157{,}0$ N.

![Caisse de 8 kg suspendue, immobile, au câble du palan : T = 78,5 N vers le haut, P = 78,5 N vers le bas, flèches de même longueur](img/frc-graphe-ex1.svg)

**Sur le schéma.**

- **Flèches orange et violette.** La tension et le poids ont la même longueur : 78,5 N chacune.
- **Points d'application.** La tension part du point d'attache, le poids part du centre de la caisse.
- **Interprétation.** Le câble tire exactement autant que la Terre : c'est pour cela que la caisse ne bouge pas.

## Exercice 3 — La même pièce sur la Lune

**Difficulté : 3/5**

On emporte sur la Lune une pièce de masse 5 kg. Là-bas, l'intensité de la pesanteur vaut 1,62 N/kg.

1. Donnez la masse de la pièce sur la Lune. Justifiez par une phrase.
2. Calculez son poids sur Terre, puis son poids sur la Lune.
3. Par combien le poids est-il divisé quand on passe de la Terre à la Lune ?
4. Léo affirme : « Avec une pièce de 20 kg, le poids serait divisé par un autre nombre. » Vrai ou faux ? Justifiez.

**Solution**

1. **Masse.** 5 kg. La masse mesure une quantité de matière, elle ne dépend pas du lieu.
2. **Poids.** Sur Terre, $5 \times 9{,}81 = 49{,}05$, soit environ 49,1 N. Sur la Lune, $5 \times 1{,}62 = 8{,}1$ N.
3. **Quotient.** $49{,}05 \div 8{,}1 \approx 6{,}1$ : le poids est divisé par environ 6,1.
4. **Faux.** Pour 20 kg, les deux poids sont multipliés par 4, donc leur quotient ne change pas. La démonstration le montre pour toutes les masses.

::: demonstration

**Données.** Une masse $m$ non nulle ; $g_T$ et $g_L$, intensités de la pesanteur sur Terre et sur la Lune ; $P_T$ et $P_L$, les deux poids.

**On cherche.** Le quotient des deux poids, pour n'importe quelle masse.

**Raisonnement.** Démonstration directe : on remplace chaque poids par son expression, puis on simplifie la fraction.

**Étape 1, remplacer.** La masse est la même dans les deux lieux :

$$\frac{P_T}{P_L} = \frac{m \times g_T}{m \times g_L}$$

**Étape 2, simplifier.** La masse est un facteur commun, non nul, en haut et en bas :

$$\frac{P_T}{P_L} = \frac{g_T}{g_L}$$

**Étape 3, calculer.** On remplace par les valeurs :

$$\frac{P_T}{P_L} = \frac{9{,}81}{1{,}62} \approx 6{,}1$$

**Conclusion.** La masse a disparu : le poids de n'importe quel objet est environ 6,1 fois plus petit sur la Lune. Ce quotient n'a pas d'unité.

:::

Le programme ci-dessous fait le calcul pour trois masses. Vous n'avez pas besoin de comprendre tout le code : changez seulement les nombres de la liste `MASSES_KG`, puis exécutez.

```python run
MASSES_KG = [1, 5, 20]
GRAVITY_EARTH = 9.81     # N/kg
GRAVITY_MOON = 1.62      # N/kg


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


for mass in MASSES_KG:
    earth = mass * GRAVITY_EARTH
    moon = mass * GRAVITY_MOON
    print(f"{mass} kg : Terre {fr(earth, 2)} N, Lune {fr(moon, 2)} N,",
          f"quotient {fr(earth / moon)}")
```

![Barres du poids de la même pièce de 5 kg : 49,1 N sur Terre, 8,1 N sur la Lune](img/frc-graphe-ex2.svg)

**Sur le graphe.**

- **Les deux barres.** Elles représentent le poids d'une **même** masse de 5 kg, sur la Terre et sur la Lune.
- **Barre de la Lune.** Elle est environ 6 fois plus courte, comme le rapport $9{,}81 / 1{,}62 \approx 6{,}1$.
- **Interprétation.** La masse s'exprime en kilogrammes et ne change pas ; le poids s'exprime en newtons et dépend de $g$.

## Exercice 4 — Appuyer sur une pièce posée

**Difficulté : 3/5**

Une pièce de 4 kg est posée sur l'établi, la table de travail de l'atelier. Pour la tenir, un technicien appuie dessus, verticalement vers le bas, avec une force de 30 N. La pièce reste immobile.

1. Citez les trois objets qui agissent sur la pièce, avec le sens de chaque force.
2. Calculez le poids de la pièce.
3. Calculez la valeur $R$ de la force exercée par l'établi.

**Solution**

1. **Inventaire.** La Terre (poids $\vec{P}$, vers le bas), la main (force $\vec{F}$, vers le bas) et l'établi (réaction $\vec{R}$, vers le haut).
2. **Poids.** $P = 4 \times 9{,}81 = 39{,}24$, soit environ 39,2 N.
3. **Réaction.** On sait que la pièce est immobile. Donc le total vers le haut est égal au total vers le bas : $R = P + F = 39{,}24 + 30 = 69{,}24$, soit environ 69,2 N.

![Exercice 4 : pièce de 4 kg sur l'établi ; poids P = 39,2 N et force de la main F = 30 N vers le bas ; réaction de l'établi R = 69,2 N vers le haut, aussi longue que P et F mises bout à bout](img/frc-appui.svg)

**Sur le schéma.**

- **Flèches violette et rouge.** Le poids et la force de la main, toutes deux vers le bas.
- **Flèche orange.** La réaction de l'établi, vers le haut, aussi longue que les deux autres mises bout à bout.
- **Interprétation.** Un appui ne porte pas « le poids » : il fournit la force qu'il faut pour que tout se compense.

## Exercice 5 — Deux caisses accrochées l'une sous l'autre

**Difficulté : 4/5**

Un palan tient, immobile, une caisse A de 12 kg. Sous la caisse A, un second câble tient une caisse B de 5 kg. La masse des câbles est négligée : un câble tire alors avec la même valeur à ses deux bouts.

On note $T_1$ la tension du câble du haut et $T_2$ celle du câble placé entre A et B.

1. Le système étudié est la caisse B. Calculez $T_2$.
2. Le système étudié est la caisse A. Citez les trois forces qu'elle subit, avec leur sens.
3. Calculez $T_1$.
4. Retrouvez $T_1$ en prenant comme système l'ensemble des deux caisses.

**Solution**

1. **Caisse B.** Son poids est vers le bas, $T_2$ est vers le haut. Les deux forces se compensent : $T_2 = 5 \times 9{,}81 = 49{,}05$, soit environ 49,1 N.
2. **Caisse A.** $T_1$ est vers le haut. Son poids $P_A$ est vers le bas. Le câble du bas la tire aussi vers le bas, avec la valeur $T_2$.
3. **Câble du haut.** $P_A = 12 \times 9{,}81 = 117{,}72$ N, donc $T_1 = 117{,}72 + 49{,}05 = 166{,}77$, soit environ 166,8 N.
4. **Ensemble.** Imaginez les deux caisses dans un même sac. On ne compte que ce qui agit de l'extérieur : la Terre et le câble du haut. La masse totale est 17 kg, donc $T_1 = 17 \times 9{,}81 = 166{,}77$ N. C'est le même résultat.
   - **Pourquoi $T_2$ disparaît.** Le câble entre A et B est dans le sac. Il tire A vers le bas et B vers le haut avec la même valeur, donc ses deux effets s'annulent.

::: demonstration

**Données.** Deux masses $m_A$ et $m_B$ ; l'intensité de la pesanteur $g$ ; des câbles de masse négligée ; tout est immobile.

**On cherche.** Pourquoi les deux façons de calculer $T_1$ donnent toujours le même résultat.

**Raisonnement.** Démonstration directe : on écrit l'équilibre de chaque caisse en symboles, puis on compare avec l'équilibre de l'ensemble.

**Étape 1, la caisse B.** Le total vers le haut est égal au total vers le bas :

$$T_2 = m_B \times g$$

**Étape 2, la caisse A.** Le câble du bas et le poids tirent vers le bas :

$$T_1 = m_A \times g + T_2$$

**Étape 3, remplacer et factoriser.** On remplace $T_2$ par son expression, puis on met $g$ en facteur :

$$T_1 = m_A \times g + m_B \times g = (m_A + m_B) \times g$$

**Conclusion.** On obtient le poids de l'ensemble, en newtons : c'est ce que donne directement le système formé des deux caisses.

:::

Changez les masses dans le programme : les deux calculs de $T_1$ restent toujours égaux.

```python run
MASS_A_KG = 12
MASS_B_KG = 5
GRAVITY = 9.81           # N/kg


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


lower_tension = MASS_B_KG * GRAVITY
upper_tension = MASS_A_KG * GRAVITY + lower_tension
whole_system = (MASS_A_KG + MASS_B_KG) * GRAVITY
print(f"caisse B seule : T2 = {fr(lower_tension)} N")
print(f"caisse A seule : T1 = {fr(upper_tension)} N")
print(f"ensemble : T1 = {fr(whole_system)} N")
```

![Exercice 5 : caisse A de 12 kg sous le palan, caisse B de 5 kg sous A ; câble du haut T1 = 166,8 N, câble du bas T2 = 49,1 N ; poids P_A = 117,7 N et P_B = 49,1 N](img/frc-caisses.svg)

**Sur le schéma.**

- **À gauche, la caisse B.** $T_2$ vers le haut compense son poids.
- **Au milieu, la caisse A.** $T_1$ vers le haut compense son poids plus la traction $T_2$ du câble du bas.
- **À droite, l'ensemble.** Le câble intérieur disparaît : $T_1$ compense les deux poids.
- **Interprétation.** Le choix du système décide des forces à compter : une force intérieure ne figure jamais dans l'inventaire.

## Exercice 6 — Le carter sur deux cales

**Difficulté : 4/5**

Un carter est une boîte en métal qui protège un mécanisme. Pour le contrôler, on pose ce carter de 18 kg sur deux cales identiques. Elles sont à la même distance $a$ de part et d'autre de son milieu.

![Carter de 18 kg posé sur deux cales identiques, à égale distance a du milieu, sur le marbre de contrôle](img/frc-montage.svg)

1. Citez les trois objets qui agissent sur le carter, avec le sens de chaque force.
2. Calculez la valeur du poids du carter.
3. Calculez la force exercée par chaque cale.
4. On remplace les deux cales par trois cales, qui portent chacune la même part. Calculez la force exercée par chaque cale.

**Solution**

1. **Inventaire.** La Terre (poids $\vec{P}$, appliqué au milieu, vers le bas), la cale de gauche (réaction $\vec{R_1}$, vers le haut) et la cale de droite (réaction $\vec{R_2}$, vers le haut).
2. **Poids.** $P = 18 \times 9{,}81 = 176{,}58$, soit environ 176,6 N.
3. **Deux cales.** On sait que le carter est immobile, donc $R_1 + R_2 = P$. Les cales sont à la même distance du milieu : elles portent autant l'une que l'autre. Chaque cale pousse donc avec $176{,}58 \div 2 = 88{,}29$, soit environ 88,3 N.
4. **Trois cales.** Le poids est partagé en trois : $176{,}58 \div 3 = 58{,}86$, soit environ 58,9 N.

![Le carter et ses trois forces : P = 176,6 N au milieu vers le bas, R1 = R2 = 88,3 N sous les cales vers le haut ; bout à bout, P puis R1 puis R2 reviennent au départ](img/frc-graphe-ex3.svg)

**Sur le schéma.**

- **Flèches orange.** Chacune mesure la moitié de la flèche violette : chaque cale porte la moitié du poids.
- **Encadré.** Les flèches placées bout à bout reviennent au point de départ : la somme des forces est nulle.
- **Interprétation.** Si l'on rapprochait une cale du milieu, elle porterait plus que l'autre ; ce partage se calcule avec la notion de moment, en [statique du solide](statique-solide-liaisons.md).

## Exercice 7 — Peser une pièce avec un peson à ressort (exercice pivot : choisir le palan)

**Difficulté : 5/5**

L'atelier a deux palans : l'un porte au plus 8 kg, l'autre 10 kg. Il faut connaître la masse d'une pièce pour choisir. On utilise un peson : un ressort gradué qui s'allonge quand on y accroche un objet. On l'étalonne d'abord, c'est-à-dire qu'on note son allongement avec des masses connues :

| Masse (kg) | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| Allongement (cm) | 2,0 | 3,9 | 5,9 | 7,9 | 9,8 |

Accrochée au peson, la pièce allonge le ressort de 8,6 cm.

![Exercice 7 : à gauche, le ressort à vide, son extrémité en face du zéro de la règle ; à droite, la pièce accrochée tire le ressort avec son poids P et l'allonge de 8,6 cm](img/frc-peson.svg)

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ont un quotient constant, le coefficient de proportionnalité ; leur représentation graphique est une droite qui passe par l'origine.

**Rappel.** [La moyenne d'une série](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est la somme des valeurs divisée par leur nombre.

1. Calculez le poids de chacune des cinq masses d'étalonnage.
2. Pour chaque masse, calculez le quotient de l'allongement par le poids, au dix-millième.
3. L'allongement est-il proportionnel au poids ? Justifiez avec les quotients.
4. Calculez la moyenne $k$ de ces cinq quotients, au dix-millième.
5. Calculez le poids de la pièce, puis sa masse.
6. Quel palan faut-il utiliser ?

**Solution**

1. **Poids.** 19,62 N ; 39,24 N ; 58,86 N ; 78,48 N ; 98,10 N.
2. **Quotients.** 0,1019 ; 0,0994 ; 0,1002 ; 0,1007 ; 0,0999 cm/N.
3. **Proportionnel.** Oui : les quotients sont presque égaux. Les petits écarts viennent de la lecture de la règle.
4. **Coefficient.** La somme des cinq quotients vaut 0,5021, donc $k = 0{,}5021 \div 5 \approx 0{,}1004$ cm/N.
5. **Pièce.** L'allongement vaut $k \times P$. On connaît le produit, on cherche un facteur, donc on divise : $P = 8{,}6 \div 0{,}1004 \approx 85{,}7$ N. On divise ensuite par $g$ : $m = 85{,}7 \div 9{,}81 \approx 8{,}7$ kg.
   - **Vérification.** 8,6 cm est entre 7,9 cm (8 kg) et 9,8 cm (10 kg). La masse doit être entre 8 et 10 kg : 8,7 kg convient.
6. **Palan.** 8,7 kg dépasse la limite de 8 kg et reste sous celle de 10 kg.

**Décision : lever la pièce avec le palan de 10 kg ; le palan de 8 kg serait en surcharge.**

Le programme refait tout le calcul. Changez seulement l'allongement `PART_STRETCH_CM` pour peser une autre pièce.

```python run
GRAVITY = 9.81                       # N/kg
MASSES_KG = [2, 4, 6, 8, 10]
STRETCHES_CM = [2.0, 3.9, 5.9, 7.9, 9.8]
PART_STRETCH_CM = 8.6
HOIST_LIMITS_KG = [8, 10]


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weights = []
for mass in MASSES_KG:
    weights.append(mass * GRAVITY)
ratios = []
for k in range(5):
    ratios.append(STRETCHES_CM[k] / weights[k])
# valeur retenue, au dix-millième
coefficient = round(sum(ratios) / len(ratios), 4)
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

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. Sur Terre, l'intensité de la pesanteur vaut 9,81 N/kg.

1. Un livre est posé, immobile, sur une table. Citez les deux objets qui agissent sur lui.
2. On emporte sur la Lune un outil de 3 kg. Inès affirme : « Sa masse devient plus petite. » Vrai ou faux ? Justifiez par une phrase.
3. Calculez le poids, sur Terre, d'un sac de 6 kg.
4. Une lampe est suspendue, immobile, à un fil. Son poids vaut 20 N.
   - **Question a.** Donnez la valeur de la force exercée par le fil sur la lampe.
   - **Question b.** Donnez le sens de cette force.
5. Cette question vient du cours sur la proportionnalité. L'allongement d'un ressort est proportionnel au poids accroché. Pour 6 N, il s'allonge de 3 cm. De combien s'allonge-t-il pour 10 N ?

**Solution**

1. **La Terre et la table.** La Terre attire le livre à distance, la table le pousse vers le haut par contact. À revoir : [Le diagramme objet-interaction](#le-diagramme-objet-interaction).
2. **Faux : sa masse reste 3 kg.** La quantité de matière ne change pas ; c'est le poids qui devient plus petit. À revoir : [Le poids, une action à distance](#le-poids-une-action-a-distance).
3. **Environ 58,9 N.** On multiplie la masse par $g$ : 6 fois 9,81 font 58,86. À revoir : [Le poids est proportionnel à la masse](#le-poids-est-proportionnel-a-la-masse).
4. **20 N, vers le haut.** À revoir : [Un objet immobile : les forces se compensent](#un-objet-immobile-les-forces-se-compensent).
   - **Réponse a.** La lampe est immobile, donc le fil tire avec la même valeur que le poids : 20 N.
   - **Réponse b.** Le poids est vers le bas, donc la force du fil est vers le haut.
5. **5 cm.** Pour 1 N, l'allongement est de 0,5 cm ; pour 10 N, il est de 5 cm. À revoir : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

## L'essentiel

- Une force se dessine par une flèche : point d'application, direction, sens et valeur en newtons.
- Pour faire l'inventaire, on choisit le système, puis on compte une force par objet qui agit sur lui.
- Le poids est vertical, vers le bas, et proportionnel à la masse :
  - $\boldsymbol{P = m \times g}$
  - $\boldsymbol{g \approx 9{,}81 \text{ N/kg sur Terre}}$
- La masse, en kilogrammes, est la même partout. Le poids, en newtons, dépend du lieu.
- Un objet immobile est soumis à des forces qui se compensent. S'il est posé sur un appui :
  - $\boldsymbol{R = P}$
- Avec plusieurs forces verticales, le total vers le haut est égal au total vers le bas.
- Image mentale : les flèches mises bout à bout ramènent au point de départ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Faire l'inventaire des forces | diagramme objet-interaction : une force par objet qui agit | Ce que la notion représente |
| Représenter une force | flèche : point, direction, sens, longueur à l'échelle | Ce que la notion représente |
| Calculer un poids | $P = m \times g$, avec $m$ en kg | Les formules |
| Retrouver une masse | $m = \frac{P}{g}$ | Les formules, exercice 7 |
| Dessiner un poids à l'échelle | longueur = valeur ÷ newtons par centimètre | Exercice 1 |
| Trouver la réaction d'un support | objet immobile : $R = P$ | Exemple travaillé |
| Trouver la tension d'un câble | charge immobile : $T = P$ | Exercice 2 |
| Comparer deux astres | quotient des poids = quotient des $g$ | Exercice 3 |
| Équilibrer plusieurs forces verticales | total vers le haut = total vers le bas | Exercices 4 et 6 |
| Choisir le système étudié | ne compter que les forces extérieures | Exercice 5 |
| Peser avec un ressort étalonné | allongement proportionnel au poids : $P = \frac{x}{k}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *La relation mathématique entre poids, masse et intensité de la pesanteur*, Éduscol, décembre 2018](https://eduscol.education.gouv.fr/sites/default/files/document/ra18c4phchrelation-poids-masse1044112pdf-76539.pdf) : preuve « Du quotient P/m à la formule P = m × g ».
- [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) : preuve « Deux forces qui se compensent ont la même valeur ».

## Vidéos et liens

- [CEA : La gravitation, vidéo avec son texte (pourquoi le poids change sur la Lune, et pas la masse)](https://www.cea.fr/multimedia/Pages/videos/culture-scientifique/physique-chimie/gravitation.aspx)
- [Vidéos : modéliser une action par une force, 3ème (YouTube)](https://www.youtube.com/results?search_query=mod%C3%A9liser+une+action+par+une+force+3%C3%A8me)
- [Vidéos : le diagramme objet-interaction (YouTube)](https://www.youtube.com/results?search_query=diagramme+objet+interaction+3%C3%A8me)
- [Vidéos : la différence entre masse et poids (YouTube)](https://www.youtube.com/results?search_query=masse+et+poids+3%C3%A8me+physique)
- [Vidéos : objet en équilibre, forces qui se compensent (YouTube)](https://www.youtube.com/results?search_query=forces+qui+se+compensent+%C3%A9quilibre+3%C3%A8me)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
