---
titre: Mesurer sur une MMT : stratégie de palpage et incertitude
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, MMT, ISO 15530-3, ISO 10360, palpage, moindres carrés]
ordre: 4
resume: Une machine à mesurer tridimensionnelle palpe quelques points et calcule la forme qui passe au plus près. Son incertitude se construit en mesurant une pièce étalon dans les mêmes conditions (ISO 15530-3) ; le nombre et la place des points, et la température, pèsent autant que la machine elle-même.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [budget d'incertitude GUM](incertitude-gum-budget.md) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · [écart-type](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · **Sert à** : [décision de conformité](decision-conformite-capabilite-mesure.md), [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

# Ce que la notion représente

## Des points, puis une forme calculée

Une **MMT** (machine à mesurer tridimensionnelle) ne lit pas un diamètre comme un palmer. Un portique déplace un palpeur à bille ; à chaque contact avec la pièce, la machine enregistre les coordonnées $(x \,; y \,; z)$ du point touché. Puis elle **calcule** l'élément géométrique qui passe au plus près des points : un cercle, un plan, un cylindre. Le diamètre affiché est celui de ce cercle calculé.

![Une machine à mesurer tridimensionnelle : un portique déplace un palpeur à bille qui touche l'arbre en quelques points ; la machine calcule le cercle qui passe au plus près de ces points, et en déduit le diamètre](img/mmt-machine.svg)

::: facile
Une machine à mesurer touche la pièce avec une petite bille.
Elle enregistre la position de chaque point touché.
Avec ces points, l'ordinateur calcule une forme parfaite.
Par exemple, un cercle ou un cylindre.
:::

## Quatre familles de sources

L'incertitude d'une mesure sur MMT vient de quatre familles :

- la **machine** : défauts de ses axes et de son palpeur, vérifiés par la norme ISO 10360 ;
- la **stratégie** : combien de points, où, sur combien de sections ;
- la **pièce** : défauts de forme, rugosité, bridage, et surtout **température** ;
- l'**étalon** : la pièce de référence qui sert à vérifier toute la chaîne.

```mermaid
flowchart TB
    M["Machine, palpeur<br/>(ISO 10360)"] --> U["Incertitude U<br/>(ISO 15530-3)"]
    S["Stratégie :<br/>nombre, place des points"] --> U
    P["Pièce : forme,<br/>température"] --> U
    E["Pièce étalon<br/>certifiée"] --> U
    U --> D["Résultat : cote ± U,<br/>puis décision"]
```

::: facile
Le flou de la mesure vient de 4 familles.
La **machine** et ses petits défauts.
La **méthode** : le nombre et la place des points.
La **pièce** : sa forme et sa température.
La **pièce de référence**, qui sert à vérifier la machine.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| MMT | machine à mesurer tridimensionnelle (en anglais CMM) | portique à palpeur |
| palpage | prise d'un point par contact du palpeur | 4 points par section |
| élément associé | forme idéale calculée à partir des points | cercle des moindres carrés |
| $E$ (ISO 10360) | erreur maximale tolérée de la machine, donnée par le constructeur | $1{,}8 + L/300$ µm |
| pièce étalon | pièce semblable, au diamètre certifié par un laboratoire | 49,9830 mm ± 0,8 µm |
| biais $b$ | écart moyen entre la MMT et la valeur certifiée | 0,6 µm |
| ISO 15530-3 | méthode d'incertitude par comparaison à une pièce étalon | $U = 3{,}2$ µm |

> **À retenir** : une MMT ne mesure pas une cote, elle l'estime à partir de quelques points. On obtient son incertitude en mesurant plusieurs fois une pièce étalon dans les mêmes conditions que la pièce réelle ; l'erreur annoncée par le constructeur ne parle que de la machine seule.

# Les formules

## Le cercle des moindres carrés

Les points palpés ne tombent jamais exactement sur un cercle. La machine choisit le centre $(a \,; b)$ et le rayon $R$ qui rendent la somme des carrés des écarts la plus petite possible, comme la droite des [moindres carrés](../fil-5-algorithmique/moindres-carres.md) du fil 5 :

$$\min_{a,\, b,\, R} \ \sum_{i=1}^{n} \left( \sqrt{(x_i - a)^2 + (y_i - b)^2} - R \right)^2$$

Le diamètre annoncé est $2R$. Les écarts des points à ce cercle mesurent le **défaut de forme**.

**Ce que cela représente.** La section dessinée a trois lobes de ± 10 µm, très agrandis. Avec trois points à 120°, chacun tombe sur une bosse : le cercle orange passe exactement par les trois, et le défaut de forme est invisible. Avec douze points, trois tombent au fond des creux : les écarts au cercle atteignent 10 µm et le défaut apparaît. Le nombre et la place des points décident de ce que la machine peut voir.

![Une section à trois lobes, très exagérés : 1. avec 3 points à 120°, tous tombent sur une bosse ; le cercle calculé est parfait, le défaut de forme est invisible. 2. Avec 12 points, les creux sont touchés et le défaut de forme apparaît dans les écarts au cercle](img/mmt-lobes.svg)

## L'incertitude par comparaison à un étalon

La norme ISO 15530-3 fait mesurer $n$ fois une pièce étalon, de valeur certifiée connue, avec le même programme que les pièces de série. On en tire trois incertitudes-types :

- $u_{\text{cal}}$, celle du certificat de l'étalon, divisée par son facteur $k$ ;
- $u_p$, la répétabilité du programme : l'écart-type $s$ des $n$ mesures, car une pièce de série ne sera mesurée qu'une fois ;
- $u_b$, celle de la correction du biais $b$ : le biais est estimé par une moyenne de $n$ mesures, donc à $s / \sqrt{n}$ près ; on le retranche ensuite des mesures.

S'y ajoute $u_w$ pour ce qui distingue la pièce de série de l'étalon (température, matière, forme). Elles se combinent comme dans le [GUM](incertitude-gum-budget.md) :

$$U = k \sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2} \qquad k = 2$$

**Ce que cela représente.** Dans l'exemple, la barre violette de la répétabilité, 1,5 µm, écrase l'étalon (0,4 µm) et la correction du biais (0,34 µm). Leur combinaison donne $u_c = 1{,}59$ µm, et $U = 3{,}2$ µm. Ici $u_w$ est négligeable, car la pièce et l'étalon sont du même acier et à la même température.

![Incertitude par comparaison à une pièce étalon (ISO 15530-3) : u_cal = 0,4 µm (certificat de l'étalon), u_p = 1,5 µm (répétabilité d'une mesure), u_b = 0,34 µm (correction du biais) ; u_c = 1,59 µm ; U = 3,2 µm](img/mmt-budget.svg)

## Moyenner pour réduire $u_p$

Une pièce de série mesurée une seule fois porte toute la répétabilité $s$. Si on la mesure $n$ fois et qu'on garde la moyenne, la part de la répétabilité devient :

$$u_p = \frac{s}{\sqrt{n}}$$

**Ce que cela représente.** Avec $s = 1{,}5$ µm, $u_p$ vaut 1,5 µm pour une mesure, 0,75 µm pour 4 et 0,34 µm pour 20. La courbe s'aplatit vite : passer de 20 à 40 mesures ne ferait gagner que 0,1 µm. Au-delà de quelques mesures, il vaut mieux agir sur une autre source.

![Si l'on mesure chaque pièce n fois et qu'on garde la moyenne, la part de la répétabilité u_p = s / √n baisse : 1,5 µm pour une mesure, 0,75 µm pour 4, 0,34 µm pour 20 ; au-delà, le gain devient faible](img/mmt-points.svg)

| Symbole | Signification | Exemple sur l'arbre Ø 50 |
|---|---|---|
| $E$ | erreur maximale tolérée de la machine (ISO 10360) | $1{,}8 + L/300$ µm |
| $u_{\text{cal}}$ | incertitude-type du certificat de l'étalon | 0,8 / 2 = 0,4 µm |
| $u_p$ | répétabilité d'une mesure, $s$ | 1,5 µm |
| $b$, $u_b$ | biais mesuré sur l'étalon, incertitude de sa correction $s / \sqrt{n}$ | 0,6 µm ; 0,34 µm |
| $u_w$ | écarts entre pièce et étalon (température, matière) | négligeable ici |
| $U$ | incertitude élargie, $k = 2$ | 3,2 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    G["Budget GUM<br/>(BUT)"] --> M["MMT, incertitude<br/>ISO 15530-3 (BUT)"]
    L["Moindres carrés<br/>(fil 5)"] --> M
    S["Écart-type,<br/>répétabilité (fil 4)"] --> M
    M --> D["Décision de<br/>conformité (BUT)"]
    M --> C["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Ce cours applique le [budget GUM](incertitude-gum-budget.md) à un instrument qui calcule au lieu de lire. Le calcul lui-même est un ajustement par [moindres carrés](../fil-5-algorithmique/moindres-carres.md), et la répétabilité est l'[écart-type](../fil-4-statistiques/statistiques-descriptives.md) d'une série de mesures.

Avec $U$ en main, la [décision de conformité](decision-conformite-capabilite-mesure.md) dira si une pièce mesurée près d'une limite peut être acceptée. Le dernier maillon, le [contrôle géométrique sur MMT](controle-geometrique-mmt.md), reprendra les mêmes points palpés pour juger une coaxialité ou une perpendicularité.

# Exemple travaillé

**Qualifier le programme de l'arbre Ø 50 g6.** On dispose d'une pièce étalon de diamètre certifié 49,9830 mm ± 0,8 µm ($k = 2$). On la mesure 20 fois avec le programme de série (4 points par section, 3 sections) : moyenne 49,9836 mm, écart-type $s = 1{,}5$ µm. Quelle incertitude attribuer à une mesure de série ?

**Étape 1, le biais.**

$$b = 49{,}9836 - 49{,}9830 = 0{,}0006 \text{ mm} = 0{,}6 \text{ µm}$$

La machine lit 0,6 µm trop haut : on retranchera 0,6 µm à chaque mesure de série.

**Étape 2, l'étalon.**

$$u_{\text{cal}} = \frac{0{,}8}{2} = 0{,}4 \text{ µm}$$

**Étape 3, la répétabilité.** Une pièce de série ne sera mesurée qu'une fois : elle porte tout l'écart-type.

$$u_p = s = 1{,}5 \text{ µm}$$

**Étape 4, la correction du biais.** Le biais est la moyenne de 20 mesures moins la valeur certifiée ; cette moyenne n'est connue qu'à $s / \sqrt{20}$ près :

$$u_b = \frac{1{,}5}{\sqrt{20}} \approx 0{,}34 \text{ µm}$$

**Étape 5, combiner et élargir.** La pièce et l'étalon sont identiques et à 20 °C, donc $u_w \approx 0$ :

$$U = 2\sqrt{0{,}4^2 + 1{,}5^2 + 0{,}34^2} = 2\sqrt{2{,}52} \approx 3{,}2 \text{ µm}$$

**Étape 6, conclure.** Toute mesure de série s'énonce « valeur lue − 0,6 µm, ± 3,2 µm ($k = 2$) ». La tolérance de l'arbre est de 16 µm, soit 5 fois $U$ : la MMT convient. En mesurant chaque pièce 4 fois, $u_p$ tomberait à 0,75 µm et $U$ à 1,8 µm.

![Exemple : 20 mesures de la pièce étalon, de 49,9811 à 49,9867 mm, moyenne 49,9836 mm ; le diamètre certifié est 49,9830 mm ; le biais vaut 0,6 µm, on le retranche des mesures futures](img/mmt-graphe-ex.svg)

**Sur le graphe.** Les vingt points violets s'étalent de 49,9811 à 49,9867 mm : c'est la répétabilité. Leur moyenne, en tirets violets, est décalée de 0,6 µm à droite du trait vert de la valeur certifiée : c'est le biais, la flèche orange.

# Pièges classiques

> **Piège classique** : prendre l'erreur du constructeur pour l'incertitude de mesure. $E$ (ISO 10360) décrit la machine seule, sur des étalons, dans des conditions idéales. L'incertitude d'un contrôle réel ajoute la stratégie, la pièce et la température : dire « la machine est précise à 2 µm, donc la mesure aussi » est une erreur de méthode.

> **Piège n°2** : palper trop peu de points sur une forme imparfaite. Trois points à 120° sur une section à trois lobes donnent un cercle parfait : le défaut de forme passe inaperçu. On répartit plus de points, ou l'on décale la répartition d'une section à l'autre.

> **Piège n°3** : oublier la température. Un arbre en acier de 50 mm mesuré à 25 °C au lieu de 20 °C est plus gros d'environ $50\,000 \times 11{,}5 \times 10^{-6} \times 5 \approx 2{,}9$ µm, presque autant que $U$ dans l'exemple. On mesure en salle à 20 °C, on laisse la pièce s'y stabiliser, ou l'on corrige la dilatation.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Vérifier la machine

Le constructeur garantit une erreur maximale $E = 1{,}8 + L/300$ µm, avec $L$ en millimètres. On mesure un étalon de 300 mm et l'on trouve un écart de 1,2 µm. La machine est-elle dans sa tolérance ? Et avec un écart de 3,5 µm ?

**Solution**

$$E = 1{,}8 + \frac{300}{300} = 2{,}8 \text{ µm}$$

Un écart de 1,2 µm est sous 2,8 µm : la machine est conforme. Un écart de 3,5 µm dépasse 2,8 µm : la machine a dérivé, il faut la faire recalibrer avant de s'en servir.

![Exercice 1 : erreur maximale tolérée de la MMT, E = 1,8 + L / 300 µm, selon la longueur L ; à 300 mm elle vaut 2,8 µm ; un écart mesuré de 1,2 µm est dessous (machine conforme), un écart de 3,5 µm est au-dessus (machine à recalibrer)](img/mmt-graphe-ex1.svg)

**Sur le graphe.** La droite verte monte avec la longueur : plus l'étalon est long, plus l'erreur tolérée est grande. À 300 mm, le point vert (1,2 µm) est dans la zone verte, le point rouge (3,5 µm) au-dessus de la droite.

## Exercice 2 — Plus de points

On mesure l'alésage Ø 50 H7 avec deux programmes, chacun répété 10 fois sur la pièce étalon pour estimer leur dispersion. Le programme A palpe 4 points et donne $s = 2{,}0$ µm ; le programme B palpe 16 points répartis et donne $s = 1{,}0$ µm. L'étalon a toujours $u_{\text{cal}} = 0{,}4$ µm. En production, chaque pièce est mesurée une seule fois. Comparer l'incertitude élargie $U$ des deux programmes. Le programme B vaut-il le temps supplémentaire ?

**Solution**

Pour une mesure unique, la répétabilité compte en entier : $u_p = s$. La correction du biais, estimée sur 10 répétitions, a pour incertitude $u_b = s / \sqrt{10}$.

$$u_b^A = \frac{2{,}0}{\sqrt{10}} \approx 0{,}63 \text{ µm}$$

$$u_c^A = \sqrt{0{,}4^2 + 2{,}0^2 + 0{,}63^2} = \sqrt{4{,}56} \approx 2{,}14 \text{ µm}$$

$$U^A = 2 \times 2{,}14 \approx 4{,}3 \text{ µm}$$

$$u_b^B = \frac{1{,}0}{\sqrt{10}} \approx 0{,}32 \text{ µm}$$

$$u_c^B = \sqrt{0{,}4^2 + 1{,}0^2 + 0{,}32^2} = \sqrt{1{,}26} \approx 1{,}12 \text{ µm}$$

$$U^B = 2 \times 1{,}12 \approx 2{,}2 \text{ µm}$$

Le programme B divise $U$ presque par deux. Sur une tolérance H7 de 25 µm, le rapport $T/U$ passe de 5,8 à 11 : la zone d'incertitude, où l'on ne peut pas décider, rétrécit d'autant. Ici la répétabilité domine le budget, donc palper plus de points paie. Le programme B montre aussi les défauts de forme que 4 points laissent passer.

![Exercice 2 : alésage palpé en 4 points (programme A, s = 2,0 µm) ou en 16 points répartis (programme B, s = 1,0 µm) ; pour une mesure, u_p = s et l'incertitude élargie vaut U = 4,3 µm pour A et 2,2 µm pour B](img/mmt-graphe-ex2.svg)

**Sur le graphe.** Les quatre points rouges du programme A laissent de grands arcs non palpés ; les seize du programme B suivent tout le tour. Sous chaque alésage, la barre de $U$ du programme B est presque deux fois plus courte.

## Exercice 3 — La pièce sortie de l'usinage (exercice pivot : contrôle en production)

Dans l'exemple, une pièce sort de la machine-outil et arrive à 24 °C, alors que l'étalon est à 20 °C. On ne corrige pas la dilatation.

1. Quelle erreur la température peut-elle causer sur le diamètre ?
2. Ajoutée au budget comme une erreur bornée, que devient $U$ ?

![Exercice 3 : la pièce arrive à 24 °C au lieu de 20 °C ; l'erreur de dilatation possible, 2,3 µm, ajoutée au budget comme une erreur bornée donne u_w = 1,33 µm, presque autant que la répétabilité ; U passe de 3,2 à 4,1 µm](img/mmt-graphe-ex3.svg)

**Solution**

1. Pour 4 °C d'écart :

$$50\,000 \times 11{,}5 \times 10^{-6} \times 4 \approx 2{,}3 \text{ µm}$$

C'est les trois quarts de $U$, pour une seule source oubliée.

2. Traitée comme une erreur bornée à ± 2,3 µm :

$$u_w = \frac{2{,}3}{\sqrt{3}} \approx 1{,}33 \text{ µm}$$

$$U = 2\sqrt{2{,}52 + 1{,}33^2} = 2\sqrt{4{,}29} \approx 4{,}1 \text{ µm}$$

L'incertitude passe de 3,2 à 4,1 µm, soit 30 % de plus. La bonne réponse n'est pas d'élargir $U$ mais de supprimer la cause : laisser la pièce se stabiliser à 20 °C, ou corriger la dilatation par le calcul.

**Sur le graphe.** La barre rouge de la température est presque aussi longue que la barre violette de la répétabilité. Dans la somme des carrés, elle pèse à elle seule 41 % de $u_c^2$, alors qu'on peut la supprimer en laissant la pièce refroidir.

# Ce qu'il faut retenir

- Une MMT palpe des points et calcule la forme des moindres carrés ; le nombre et la place des points décident des défauts qu'elle voit.
- L'erreur du constructeur (ISO 10360) décrit la machine ; l'incertitude d'un contrôle (ISO 15530-3) se mesure sur une pièce étalon.
  - $\boldsymbol{U = k \sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}}$
- Mesurer une pièce $n$ fois et garder la moyenne divise la répétabilité par $\sqrt{n}$.
  - $\boldsymbol{u_p = \dfrac{s}{\sqrt{n}}}$
- On corrige le biais mesuré sur l'étalon, et l'on surveille la température : elle peut dominer tout le budget.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Comprendre le diamètre affiché | cercle des moindres carrés | Les formules |
| Voir un défaut de forme | plus de points, bien répartis | Les formules |
| Vérifier la machine | écart sur étalon ≤ $E$ (ISO 10360) | Exercice 1 |
| Chiffrer l'incertitude d'un programme | $U = k\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}$ | Exemple travaillé |
| Choisir un programme | comparer $U$ des deux programmes | Exercice 2 |
| Traiter la température | stabiliser ou corriger ; sinon $u_w = \Delta / \sqrt{3}$ | Exercice 3 |

# Ressources et liens

- [Vidéos : machine à mesurer tridimensionnelle, principe (YouTube)](https://www.youtube.com/results?search_query=machine+%C3%A0+mesurer+tridimensionnelle+MMT+principe)
- [Vidéos : stratégie de palpage sur MMT (YouTube)](https://www.youtube.com/results?search_query=strat%C3%A9gie+de+palpage+MMT+m%C3%A9trologie)
- [ISO 15530-3, incertitude de mesure sur MMT par pièce étalonnée](https://www.iso.org/fr/standard/53627.html)
- [Wikipédia, machine à mesurer tridimensionnelle](https://fr.wikipedia.org/wiki/Machine_%C3%A0_mesurer_tridimensionnelle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
