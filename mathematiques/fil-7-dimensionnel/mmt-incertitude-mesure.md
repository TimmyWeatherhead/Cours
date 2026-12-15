---
id: Timmy-MAT-DIM-MINC-001
titre: Mesurer sur une MMT : stratégie de palpage et incertitude
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, MMT, ISO 15530-3, ISO 10360, palpage, moindres carrés]
ordre: 4
resume: Une machine à mesurer tridimensionnelle palpe quelques points et calcule la forme qui passe au plus près. Son incertitude se construit en mesurant une pièce étalon dans les mêmes conditions (ISO 15530-3) ; le nombre et la place des points, et la température, pèsent autant que la machine elle-même.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [budget d'incertitude GUM](incertitude-gum-budget.md) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · [écart type](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · **Sert à** : [décision de conformité](decision-conformite-capabilite-mesure.md), [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » et R1.03 « Mathématiques appliquées et outils scientifiques » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place de la machine à mesurer tridimensionnelle, de la stratégie de mesure et de l'incertitude, n'a pas pu être relu)

# Ce que la notion représente

## Des points, puis une forme calculée

<!-- zone-niveau points-palpes : Terminale → BAC+2 -->
::: niveau Terminale
Pour mesurer le diamètre d'un arbre, on peut le serrer dans un palmer : l'instrument lit directement la cote. Une **MMT** (machine à mesurer tridimensionnelle) travaille autrement.

- **Le palpeur.** Un portique déplace une tige terminée par une petite bille.
- **Le palpage.** Chaque fois que la bille touche la pièce, la machine enregistre les coordonnées $(x \,; y \,; z)$ du point touché, dans un repère orthonormé de l'espace lié à la machine, comme en géométrie dans l'espace.

Sur l'arbre Ø 50 mm de ce cours, le programme palpe 4 points par section, sur 3 sections : la machine ne connaît de la pièce que ces 12 points, et rien entre eux.
:::

::: niveau BAC+1
Une **MMT** (machine à mesurer tridimensionnelle) ne lit pas un diamètre comme un palmer ou un pied à coulisse. Un portique déplace un palpeur à bille ; à chaque contact avec la pièce, la machine enregistre les coordonnées $(x \,; y \,; z)$ du point touché, dans son propre repère.

Pour l'arbre Ø 50 mm, le programme palpe 4 points par section sur 3 sections, soit 12 points : c'est tout ce que la machine saura de la pièce.
:::

::: niveau BAC+2
Une **MMT** (machine à mesurer tridimensionnelle) ne lit pas un diamètre comme un palmer. Un portique déplace un palpeur à bille ; à chaque contact avec la pièce, la machine enregistre les coordonnées $(x \,; y \,; z)$ du point touché.
:::

<!-- zone-niveau forme-calculee : Terminale → BAC+2 -->
::: niveau Terminale
Puis elle **calcule** la forme parfaite qui passe au plus près des points : un cercle, un plan, un cylindre.

Dans une section de l'arbre, on se place dans un repère orthonormé du plan. Un cercle a un centre $(a \,; b)$ et un rayon $R$. Le point palpé $(x_i \,; y_i)$ est à la distance $d_i = \sqrt{(x_i - a)^2 + (y_i - b)^2}$ du centre ; son écart au cercle vaut $d_i - R$.

Les points ne tombent jamais tous sur un même cercle. La machine choisit donc $a$, $b$ et $R$ qui rendent la **somme des carrés des écarts** la plus petite possible : c'est la **méthode des moindres carrés**. Le diamètre affiché est $2R$, celui du cercle calculé : ce n'est pas une lecture directe.

Cette méthode n'est pas au programme de la spécialité de terminale générale. L'option mathématiques complémentaires de terminale (« Droite des moindres carrés ») et le programme de terminale technologique la présentent pour une droite, jamais pour un cercle, et on la retrouve en BUT dans le cours [moindres carrés](../fil-5-algorithmique/moindres-carres.md).

Exemple : une section a trois bosses et trois creux de ± 10 µm.

- **Avec 3 points à 120°.** Chacun tombe sur une bosse : le cercle passe exactement par les trois, tous les écarts sont nuls et le défaut est invisible.
- **Avec 12 points.** Trois tombent au fond des creux : les écarts au cercle calculé atteignent 10 µm et le défaut apparaît.
:::

::: niveau BAC+1
Puis elle **calcule** l'élément géométrique qui passe au plus près des points : un cercle, un plan, un cylindre. Pour un cercle de centre $(a \,; b)$ et de rayon $R$, l'écart d'un point est $d_i - R$, où $d_i$ est sa distance au centre.

La machine choisit $a$, $b$ et $R$ qui minimisent la somme des carrés de ces écarts. C'est la méthode des [moindres carrés](../fil-5-algorithmique/moindres-carres.md), vue pour une droite au fil 5, appliquée ici à un cercle. Le diamètre affiché est $2R$.

Sur une section à trois lobes de ± 10 µm, 3 points à 120° tombent tous sur les bosses : écarts nuls, défaut invisible. Avec 12 points, trois touchent le fond des creux et les écarts atteignent 10 µm.
:::

::: niveau BAC+2
Puis elle **calcule** l'élément géométrique qui passe au plus près des points : un cercle, un plan, un cylindre. Le diamètre affiché est celui de ce cercle calculé.
:::

![Une machine à mesurer tridimensionnelle : un portique déplace un palpeur à bille qui touche l'arbre en quelques points ; la machine calcule le cercle qui passe au plus près de ces points, et en déduit le diamètre](img/mmt-machine.svg)

::: facile
Une machine à mesurer touche la pièce avec une petite bille.
Elle enregistre la position de chaque point touché.
Avec ces points, l'ordinateur calcule une forme parfaite.
Par exemple, un cercle ou un cylindre.
:::

## Quatre familles de sources

<!-- zone-niveau quatre-familles : Terminale → BAC+2 -->
::: niveau Terminale
En physique-chimie, on a vu qu'une mesure n'est jamais exacte : on lui associe une **incertitude-type**.

- **Évaluation de type A.** Par la statistique, avec l'écart type d'une série de mesures répétées.
- **Évaluation de type B.** Autrement, à partir d'une donnée du constructeur ou d'un certificat.

Sur une MMT, les causes de cette incertitude se rangent en quatre familles :

- la **machine** : ses axes et son palpeur ont de petits défauts. Le constructeur garantit une erreur maximale $E = 1{,}8 + L/300$ µm, contrôlée selon la norme ISO 10360 : pour une longueur $L = 300$ mm, $E = 2{,}8$ µm ;
- la **stratégie** : combien de points, où, sur combien de sections. Trois points à 120° peuvent cacher un défaut de forme de 10 µm ;
- la **pièce** : défauts de forme, rugosité, bridage, et surtout **température**. L'acier se dilate : un arbre de 50 mm mesuré à 25 °C au lieu de 20 °C est plus gros de ≈ 2,9 µm ;
- l'**étalon** : une pièce de référence dont le diamètre est certifié par un laboratoire, 49,9830 mm ± 0,8 µm. En la mesurant, on vérifie toute la chaîne.
:::

::: niveau BAC+1
L'incertitude d'une mesure sur MMT vient de quatre familles. Chacune donne une incertitude-type, évaluée par la statistique sur des mesures répétées (type A) ou à partir d'un document, notice ou certificat (type B) :

- la **machine** : défauts de ses axes et de son palpeur ; son erreur maximale tolérée $E = 1{,}8 + L/300$ µm, soit 2,8 µm à 300 mm, est vérifiée selon la norme ISO 10360 ;
- la **stratégie** : combien de points, où, sur combien de sections ; elle se lit dans la dispersion des mesures répétées ;
- la **pièce** : défauts de forme, rugosité, bridage, et surtout **température** : à 25 °C au lieu de 20 °C, un arbre en acier de 50 mm grossit de ≈ 2,9 µm ;
- l'**étalon** : la pièce de référence certifiée, 49,9830 mm ± 0,8 µm, qui sert à vérifier toute la chaîne.
:::

::: niveau BAC+2
L'incertitude d'une mesure sur MMT vient de quatre familles :

- la **machine** : défauts de ses axes et de son palpeur, vérifiés par la norme ISO 10360 ;
- la **stratégie** : combien de points, où, sur combien de sections ;
- la **pièce** : défauts de forme, rugosité, bridage, et surtout **température** ;
- l'**étalon** : la pièce de référence qui sert à vérifier toute la chaîne.
:::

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
| ISO 15530-3 | méthode d'incertitude par comparaison à une pièce étalon | $U \approx 3{,}2$ µm |

> **À retenir** : une MMT ne mesure pas une cote, elle l'estime à partir de quelques points. On obtient son incertitude en mesurant plusieurs fois une pièce étalon dans les mêmes conditions que la pièce réelle ; l'erreur annoncée par le constructeur ne parle que de la machine seule.

# Les formules

## Le cercle des moindres carrés

Les points palpés ne tombent jamais exactement sur un cercle. La machine choisit le centre $(a \,; b)$ et le rayon $R$ qui rendent la somme des carrés des écarts la plus petite possible, comme la droite des [moindres carrés](../fil-5-algorithmique/moindres-carres.md) du fil 5 :

$$\min_{a,\, b,\, R} \ \sum_{i=1}^{n} \left( \sqrt{(x_i - a)^2 + (y_i - b)^2} - R \right)^2$$

Le diamètre annoncé est $2R$. Les écarts des points à ce cercle mesurent le **défaut de forme**.

**Sur le schéma.**

- **Section.** Elle a trois lobes de ± 10 µm, très agrandis.
- **Trois points à 120°.** Chacun tombe sur une bosse : le cercle orange passe exactement par les trois, et le défaut de forme est invisible.
- **Douze points.** Trois tombent au fond des creux : les écarts au cercle atteignent 10 µm et le défaut apparaît.
- **Interprétation.** Le nombre et la place des points décident de ce que la machine peut voir.

![Une section à trois lobes, très exagérés : 1. avec 3 points à 120°, tous tombent sur une bosse ; le cercle calculé est parfait, le défaut de forme est invisible. 2. Avec 12 points, les creux sont touchés et le défaut de forme apparaît dans les écarts au cercle](img/mmt-lobes.svg)

## L'incertitude par comparaison à un étalon

La norme ISO 15530-3 fait mesurer $n$ fois une pièce étalon, de valeur certifiée connue, avec le même programme que les pièces de série. On en tire trois incertitudes-types :

- $u_{\text{cal}}$, celle du certificat de l'étalon, divisée par son facteur $k$ ;
- $u_p$, la répétabilité du programme : l'écart type $s$ des $n$ mesures, car une pièce de série ne sera mesurée qu'une fois ;
- $u_b$, celle de la correction du biais $b$ : le biais est estimé par une moyenne de $n$ mesures, donc à $s / \sqrt{n}$ près ; on le retranche ensuite des mesures.

S'y ajoute $u_w$ pour ce qui distingue la pièce de série de l'étalon (température, matière, forme). Elles se combinent comme dans le [GUM](incertitude-gum-budget.md) :

$$U = k \sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2} \qquad k = 2$$

**Ce que cela représente.**

- **Données.** $u_{\text{cal}} = 0{,}4$ µm, $u_p = 1{,}5$ µm, $u_b \approx 0{,}34$ µm, $u_w \approx 0$.
- **Méthode.** Somme des carrés, racine, puis $k = 2$ : $U = 2\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2}$.
- **Résultat.** $u_c \approx 1{,}59$ µm et $U \approx 3{,}2$ µm.
- **Interprétation.** La répétabilité écrase les deux autres sources. $u_w$ est négligeable, car la pièce et l'étalon sont du même acier et à la même température.

![Incertitude par comparaison à une pièce étalon (ISO 15530-3) : u_cal = 0,4 µm (certificat de l'étalon), u_p = 1,5 µm (répétabilité d'une mesure), u_b ≈ 0,34 µm (correction du biais) ; u_c ≈ 1,59 µm ; U ≈ 3,2 µm](img/mmt-budget.svg)

## Moyenner pour réduire $u_p$

Une pièce de série mesurée une seule fois porte toute la répétabilité $s$. Si on la mesure $n$ fois et qu'on garde la moyenne, la part de la répétabilité devient :

$$u_p = \frac{s}{\sqrt{n}}$$

C'est l'incertitude-type de type A d'une moyenne de $n$ mesures, établie dans le [budget GUM](incertitude-gum-budget.md).

**Ce que cela représente.**

- **Données.** $s = 1{,}5$ µm.
- **Méthode.** $u_p = s / \sqrt{n}$ pour $n = 1$, 4 et 20 mesures.
- **Résultat.** $u_p = 1{,}5$ ; $0{,}75$ ; $\approx 0{,}34$ µm.
- **Interprétation.** La courbe s'aplatit vite : passer de 20 à 40 mesures ne ferait gagner que ≈ 0,1 µm. Au-delà de quelques mesures, il vaut mieux agir sur une autre source.

![Si l'on mesure chaque pièce n fois et qu'on garde la moyenne, la part de la répétabilité u_p = s / √n baisse : 1,5 µm pour une mesure, 0,75 µm pour 4, ≈ 0,34 µm pour 20 ; au-delà, le gain devient faible](img/mmt-points.svg)

| Symbole | Signification | Exemple sur l'arbre Ø 50 |
|---|---|---|
| $E$ | erreur maximale tolérée de la machine (ISO 10360) | $1{,}8 + L/300$ µm |
| $u_{\text{cal}}$ | incertitude-type du certificat de l'étalon | 0,8 / 2 = 0,4 µm |
| $u_p$ | répétabilité d'une mesure, $s$ | 1,5 µm |
| $b$, $u_b$ | biais mesuré sur l'étalon, incertitude de sa correction $s / \sqrt{n}$ | 0,6 µm ; ≈ 0,34 µm |
| $u_w$ | écarts entre pièce et étalon (température, matière) | négligeable ici |
| $U$ | incertitude élargie, $k = 2$ | ≈ 3,2 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    G["Budget GUM<br/>(BUT)"] --> M["MMT, incertitude<br/>ISO 15530-3 (BUT)"]
    L["Moindres carrés<br/>(fil 5)"] --> M
    S["Écart type,<br/>répétabilité (fil 4)"] --> M
    M --> D["Décision de<br/>conformité (BUT)"]
    M --> C["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Ce cours applique le [budget GUM](incertitude-gum-budget.md) à un instrument qui calcule au lieu de lire. Le calcul lui-même est un ajustement par [moindres carrés](../fil-5-algorithmique/moindres-carres.md), et la répétabilité est l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) d'une série de mesures.

Avec $U$ en main, la [décision de conformité](decision-conformite-capabilite-mesure.md) dira si une pièce mesurée près d'une limite peut être acceptée. Le dernier maillon, le [contrôle géométrique sur MMT](controle-geometrique-mmt.md), reprendra les mêmes points palpés pour juger une coaxialité ou une perpendicularité.

# Exemple travaillé

**Qualifier le programme de l'arbre Ø 50 g6.** On dispose d'une pièce étalon de diamètre certifié 49,9830 mm ± 0,8 µm ($k = 2$). On la mesure 20 fois avec le programme de série (4 points par section, 3 sections) : moyenne 49,9836 mm, écart type $s = 1{,}5$ µm. Quelle incertitude attribuer à une mesure de série ?

**Étape 1, le biais.** C'est la moyenne $\bar{x}$ des mesures de l'étalon moins sa valeur certifiée $x_{\text{cert}}$ :

$$b = \bar{x} - x_{\text{cert}} = 49{,}9836 - 49{,}9830 = 0{,}0006 \text{ mm} = 0{,}6 \text{ µm}$$

La machine lit 0,6 µm trop haut : on retranchera 0,6 µm à chaque mesure de série.

**Étape 2, l'étalon.** On divise l'incertitude élargie $U_{\text{cert}}$ du certificat par son facteur $k = 2$ :

$$u_{\text{cal}} = \frac{U_{\text{cert}}}{k} = \frac{0{,}8}{2} = 0{,}4 \text{ µm}$$

**Étape 3, la répétabilité.** Une pièce de série ne sera mesurée qu'une fois : elle porte tout l'écart type.

$$u_p = s = 1{,}5 \text{ µm}$$

**Étape 4, la correction du biais.** Le biais est la moyenne de 20 mesures moins la valeur certifiée ; cette moyenne n'est connue qu'à $s / \sqrt{20}$ près :

$$u_b = \frac{s}{\sqrt{n}} = \frac{1{,}5}{\sqrt{20}} \approx 0{,}34 \text{ µm}$$

**Étape 5, combiner et élargir.** La pièce et l'étalon sont identiques et à 20 °C, donc $u_w \approx 0$ :

:::: calcul Incertitude élargie du programme de série
- [3] On écrit la combinaison sans $u_w$ :

  $$U = 2\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2}$$

- [4] On calcule les carrés, en µm² :

  $$u_{\text{cal}}^2 = 0{,}4^2 = 0{,}16 \qquad u_p^2 = 1{,}5^2 = 2{,}25 \qquad u_b^2 = \frac{1{,}5^2}{20} = 0{,}1125$$

- [2] On additionne sous la racine :

  $$U = 2\sqrt{0{,}16 + 2{,}25 + 0{,}1125} = 2\sqrt{2{,}5225}$$

- [4] La racine vaut $u_c \approx 1{,}59$ µm, puis on multiplie par $k = 2$.
- [1] Résultat :

  $$U \approx 3{,}2 \text{ µm}$$

::::

**Étape 6, conclure.** Toute mesure de série s'énonce « valeur lue − 0,6 µm, ± 3,2 µm ($k = 2$) ». La tolérance de l'arbre est de 16 µm, soit 5 fois $U$ : la MMT convient. En mesurant chaque pièce 4 fois, $u_p$ tomberait à 0,75 µm et $U$ à ≈ 1,8 µm.

![Exemple : 20 mesures de la pièce étalon, de 49,9811 à 49,9867 mm, moyenne 49,9836 mm ; le diamètre certifié est 49,9830 mm ; le biais vaut 0,6 µm, on le retranche des mesures futures](img/mmt-graphe-ex.svg)

**Sur le graphe.**

- **Points violets.** Les vingt mesures s'étalent de 49,9811 à 49,9867 mm : c'est la répétabilité.
- **Tirets violets.** Leur moyenne, 49,9836 mm.
- **Flèche orange.** Elle va du trait vert de la valeur certifiée à la moyenne : c'est le biais de 0,6 µm.
- **Interprétation.** La dispersion des points est bien plus grande que le biais : la répétabilité domine le budget.

# Pièges classiques

> **Piège classique** : prendre l'erreur du constructeur pour l'incertitude de mesure. $E$ (ISO 10360) décrit la machine seule, sur des étalons, dans des conditions idéales.
>
> L'incertitude d'un contrôle réel ajoute la stratégie, la pièce et la température : dire « la machine est précise à 2 µm, donc la mesure aussi » est une erreur de méthode.

> **Piège n°2** : palper trop peu de points sur une forme imparfaite. Trois points à 120° sur une section à trois lobes donnent un cercle parfait : le défaut de forme passe inaperçu. On répartit plus de points, ou l'on décale la répartition d'une section à l'autre.

> **Piège n°3** : oublier la température. Un arbre en acier de 50 mm mesuré à 25 °C au lieu de 20 °C est plus gros d'environ $\Delta D = D \, \alpha \, \Delta\theta = 50\,000 \times 11{,}5 \times 10^{-6} \times 5 \approx 2{,}9$ µm, presque autant que $U$ dans l'exemple. On mesure en salle à 20 °C, on laisse la pièce s'y stabiliser, ou l'on corrige la dilatation.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Corriger le biais et énoncer la mesure

**Difficulté : 1/5**

**Énoncé.** Le programme de l'exemple travaillé a un biais de 0,6 µm et une incertitude élargie $U = 3{,}2$ µm ($k = 2$). Sur un arbre de série, la MMT affiche 49,9836 mm. La tolérance Ø 50 g6 va de 49,975 à 49,991 mm.

1. Corriger le biais.
2. Écrire le résultat avec son incertitude, puis l'intervalle qu'il définit.
3. Cet intervalle est-il entièrement dans la tolérance ?

**Solution**

1. **Correction.** La machine lit 0,6 µm trop haut : $49{,}9836 - 0{,}0006 = 49{,}9830$ mm.
2. **Résultat.** $\varnothing = 49{,}9830 \pm 0{,}0032$ mm ($k = 2$), soit l'intervalle de 49,9798 à 49,9862 mm.
3. **Verdict.** $49{,}975 \leq 49{,}9798$ et $49{,}9862 \leq 49{,}991$ : l'intervalle entier est dans la tolérance, l'arbre est accepté sans doute.

::: demonstration

**Données.** Lecture 49,9836 mm ; biais $b = 0{,}6$ µm ; $U = 3{,}2$ µm ; tolérance de 49,975 à 49,991 mm.

**On cherche.** La valeur corrigée, son intervalle et le verdict.

**Raisonnement.** Démonstration directe : on retranche le biais, puis on encadre par $\pm U$ et l'on compare les bornes à la tolérance.

**Étape 1, la correction.** En mm, $0{,}6$ µm vaut 0,0006 :

$$49{,}9836 - 0{,}0006 = 49{,}9830 \text{ mm}$$

**Étape 2, l'intervalle.** On ajoute et on retranche $U = 0{,}0032$ mm :

$$49{,}9830 - 0{,}0032 = 49{,}9798 \qquad 49{,}9830 + 0{,}0032 = 49{,}9862$$

**Étape 3, la comparaison.** Les deux bornes sont dans la tolérance :

$$49{,}975 \leq 49{,}9798 \qquad 49{,}9862 \leq 49{,}991$$

**Conclusion.** L'arbre vaut $49{,}9830 \pm 0{,}0032$ mm ; même au pire de l'incertitude, il reste dans la tolérance g6.

:::

```python run
READING_MM = 49.9836
BIAS_UM = 0.6
EXPANDED_UM = 3.2
LOWER_MM = 49.975
UPPER_MM = 49.991
UM_PER_MM = 1000


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")


corrected = READING_MM - BIAS_UM / UM_PER_MM
low = corrected - EXPANDED_UM / UM_PER_MM
high = corrected + EXPANDED_UM / UM_PER_MM
print(f"valeur corrigée : {fr(corrected)} mm")
print(f"intervalle : de {fr(low)} à {fr(high)} mm")
inside = LOWER_MM <= low and high <= UPPER_MM
print("verdict :", "accepté sans doute" if inside else "zone de doute")
```

![Exercice 1 : tolérance g6 de 49,975 à 49,991 mm ; lecture 49,9836 mm ; biais retranché 0,6 µm ; valeur corrigée 49,9830 mm ; intervalle ± U de 49,9798 à 49,9862 mm, entièrement dans la tolérance](img/mmt-biais.svg)

**Sur le graphe.**

- **Bande verte.** C'est la tolérance g6, de 49,975 à 49,991 mm.
- **Flèche orange.** Le biais de 0,6 µm est retranché de la lecture.
- **Barre violette.** C'est l'intervalle $\pm U$ autour de la valeur corrigée.
- **Interprétation.** La barre tient tout entière dans la bande : la décision ne dépend pas de l'incertitude.

## Exercice 2 — Vérifier la machine

**Difficulté : 2/5**

Le constructeur garantit une erreur maximale $E = 1{,}8 + L/300$ µm, avec $L$ en millimètres. On mesure un étalon de 300 mm et l'on trouve un écart de 1,2 µm. La machine est-elle dans sa tolérance ? Et avec un écart de 3,5 µm ?

**Solution**

À 300 mm, l'erreur tolérée vaut 2,8 µm. Un écart de 1,2 µm est dessous : la machine est conforme. Un écart de 3,5 µm dépasse 2,8 µm : la machine a dérivé, il faut la faire recalibrer avant de s'en servir.

::: demonstration

**Données.** $E(L) = 1{,}8 + L / 300$ µm ; $L = 300$ mm ; écarts mesurés 1,2 et 3,5 µm.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la valeur de la fonction affine en $L = 300$, puis on compare chaque écart.

On remplace $L$ par 300 :

$$E(300) = 1{,}8 + \frac{300}{300} = 2{,}8 \text{ µm}$$

Cas de l'écart de 1,2 µm :

$$1{,}2 \leq 2{,}8$$

Cas de l'écart de 3,5 µm :

$$3{,}5 > 2{,}8$$

**Conclusion.** Avec 1,2 µm, la machine est conforme ; avec 3,5 µm, elle dépasse son erreur tolérée de 2,8 µm et doit être recalibrée.

:::

```python run
BASE_ERROR = 1.8  # µm, error at zero length
LENGTH_PER_MICRON = 300  # mm of length per extra µm of error
STANDARD_LENGTH = 300  # mm
MEASURED_DEVIATIONS = (1.2, 3.5)  # µm


def max_permissible_error(length):
    """Maximum permissible error (µm) for a length in mm (ISO 10360)."""
    return BASE_ERROR + length / LENGTH_PER_MICRON


error_limit = max_permissible_error(STANDARD_LENGTH)
print(f"E(300) = {error_limit:.1f} µm")
for deviation in MEASURED_DEVIATIONS:
    verdict = "conforme" if deviation <= error_limit else "à recalibrer"
    print(f"écart {deviation} µm -> {verdict}")
```

![Exercice 2 : erreur maximale tolérée de la MMT, E = 1,8 + L / 300 µm, selon la longueur L ; à 300 mm elle vaut 2,8 µm ; un écart mesuré de 1,2 µm est dessous (machine conforme), un écart de 3,5 µm est au-dessus (machine à recalibrer)](img/mmt-graphe-ex1.svg)

**Sur le graphe.**

- **Droite verte.** Elle monte avec la longueur : plus l'étalon est long, plus l'erreur tolérée est grande.
- **À 300 mm.** Le point vert, 1,2 µm, est dans la zone verte ; le point rouge, 3,5 µm, est au-dessus de la droite.
- **Interprétation.** La vérification se fait toujours à une longueur donnée : la même erreur peut être bonne sur 600 mm et mauvaise sur 100 mm.

## Exercice 3 — Plus de points

**Difficulté : 3/5**

On mesure l'alésage Ø 50 H7 avec deux programmes, chacun répété 10 fois sur la pièce étalon pour estimer leur dispersion. Le programme A palpe 4 points et donne $s = 2{,}0$ µm ; le programme B palpe 16 points répartis et donne $s = 1{,}0$ µm. L'étalon a toujours $u_{\text{cal}} = 0{,}4$ µm.

En production, chaque pièce est mesurée une seule fois. Comparer l'incertitude élargie $U$ des deux programmes. Le programme B vaut-il le temps supplémentaire ?

**Solution**

Le programme A donne $U \approx 4{,}3$ µm, le programme B $U \approx 2{,}2$ µm : B divise $U$ presque par deux. Sur une tolérance H7 de 25 µm, le rapport $T/U$ passe de ≈ 5,9 à ≈ 11, et la zone où l'on ne peut pas décider rétrécit d'autant.

Ici la répétabilité domine le budget, donc palper plus de points paie. Le programme B montre aussi les défauts de forme que 4 points laissent passer.

::: demonstration

**Données.** $u_{\text{cal}} = 0{,}4$ µm ; $s_A = 2{,}0$ µm, $s_B = 1{,}0$ µm ; 10 répétitions sur l'étalon ; une mesure par pièce ; $T = 25$ µm.

**Raisonnement.** Démonstration directe : on établit le même budget pour chaque programme, puis on compare.

Pour une mesure unique, la répétabilité compte en entier, et le biais est estimé sur 10 mesures :

$$u_p = s \qquad u_b = \frac{s}{\sqrt{10}} \qquad U = 2\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2}$$

Pour le programme A, la correction du biais vaut :

$$u_b^A = \frac{2{,}0}{\sqrt{10}} \approx 0{,}63 \text{ µm}$$

On combine et on élargit :

$$U^A = 2\sqrt{0{,}4^2 + 2{,}0^2 + \left(\frac{2{,}0}{\sqrt{10}}\right)^2} = 2\sqrt{4{,}56} \approx 4{,}3 \text{ µm}$$

Pour le programme B, de même :

$$u_b^B = \frac{1{,}0}{\sqrt{10}} \approx 0{,}32 \text{ µm}$$

On combine et on élargit :

$$U^B = 2\sqrt{0{,}4^2 + 1{,}0^2 + \left(\frac{1{,}0}{\sqrt{10}}\right)^2} = 2\sqrt{1{,}26} \approx 2{,}2 \text{ µm}$$

On rapporte la tolérance à chaque incertitude :

$$\frac{T}{U^A} \approx \frac{25}{4{,}27} \approx 5{,}9 \qquad \frac{T}{U^B} \approx \frac{25}{2{,}24} \approx 11$$

**Conclusion.** $U^A \approx 4{,}3$ µm et $U^B \approx 2{,}2$ µm : le programme B double presque le rapport $T/U$ et vaut le temps supplémentaire.

:::

```python run
from math import sqrt

U_CAL = 0.4  # µm, standard uncertainty of the certificate
STANDARD_RUNS = 10  # measurements of the reference part
TOLERANCE = 25  # µm, H7 tolerance at 50 mm
COVERAGE_FACTOR = 2
PROGRAMS = (("A", 2.0), ("B", 1.0))  # (name, standard deviation s in µm)

for name, std_dev in PROGRAMS:
    u_p = std_dev
    u_b = std_dev / sqrt(STANDARD_RUNS)
    variance = U_CAL ** 2 + u_p ** 2 + u_b ** 2
    expanded = COVERAGE_FACTOR * sqrt(variance)
    ratio = TOLERANCE / expanded
    print(f"programme {name} : u_b = {u_b:.2f} µm, U = {expanded:.1f} µm, T/U = {ratio:.1f}")
```

![Exercice 3 : alésage palpé en 4 points (programme A, s = 2,0 µm) ou en 16 points répartis (programme B, s = 1,0 µm) ; pour une mesure, u_p = s et l'incertitude élargie vaut U ≈ 4,3 µm pour A et U ≈ 2,2 µm pour B](img/mmt-graphe-ex2.svg)

**Sur le graphe.**

- **Programme A.** Les quatre points rouges laissent de grands arcs non palpés.
- **Programme B.** Les seize points suivent tout le tour.
- **Barres de $U$.** Celle du programme B est presque deux fois plus courte.
- **Interprétation.** Plus de points, c'est à la fois moins de dispersion et moins de défauts cachés.

## Exercice 4 — Le cercle de quatre points à 90°

**Difficulté : 3/5**

**Énoncé.** On palpe une section de l'arbre en quatre points à 0°, 90°, 180° et 270°. Les distances au centre théorique valent, en mm :

- **À 0°.** $r_1 = 25{,}004$ ;
- **À 90°.** $r_2 = 24{,}995$ ;
- **À 180°.** $r_3 = 24{,}996$ ;
- **À 270°.** $r_4 = 25{,}003$.

Pour quatre points également répartis et de petits écarts, on admet que le cercle des moindres carrés a pour rayon $R = (r_1 + r_2 + r_3 + r_4)/4$ et pour centre $a = (r_1 - r_3)/2$, $b = (r_2 - r_4)/2$.

1. Calculer le diamètre $2R$ et le centre $(a \,;\, b)$.
2. Calculer l'écart de chaque point au cercle, $e_i = r_i - (R + a\cos\varphi_i + b\sin\varphi_i)$.
3. Que montrent ces écarts ?

**Solution**

1. **Cercle.** $R = 99{,}998 / 4 = 24{,}9995$ mm, donc $2R = 49{,}999$ mm ; centre $a = 0{,}004$ mm et $b = -0{,}004$ mm.
2. **Écarts.** $e_1 = +0{,}5$ µm, $e_2 = -0{,}5$ µm, $e_3 = +0{,}5$ µm, $e_4 = -0{,}5$ µm.
3. **Lecture.** Le centre est décalé de $\sqrt{4^2 + 4^2} \approx 5{,}7$ µm : c'est un défaut de position, pas de forme. Les écarts alternent + et − : la section est légèrement ovale, d'une circularité d'environ 1 µm.

::: demonstration

**Données.** $r_1 = 25{,}004$ ; $r_2 = 24{,}995$ ; $r_3 = 24{,}996$ ; $r_4 = 25{,}003$ mm, aux angles 0°, 90°, 180° et 270°.

**On cherche.** Le cercle des moindres carrés et les écarts des points.

**Raisonnement.** Démonstration directe : on applique les formules admises, puis on retranche le cercle de chaque distance mesurée.

**Étape 1, le rayon.** On fait la moyenne des quatre distances :

$$R = \frac{25{,}004 + 24{,}995 + 24{,}996 + 25{,}003}{4} = \frac{99{,}998}{4} = 24{,}9995 \text{ mm}$$

**Étape 2, le centre.** On fait la demi-différence des points opposés :

$$a = \frac{25{,}004 - 24{,}996}{2} = 0{,}004 \qquad b = \frac{24{,}995 - 25{,}003}{2} = -0{,}004$$

**Étape 3, les écarts.** À 0°, $\cos 0 = 1$ et $\sin 0 = 0$, donc le cercle passe à $R + a$ :

$$e_1 = 25{,}004 - (24{,}9995 + 0{,}004) = 0{,}0005 \text{ mm}$$

À 90°, le cercle passe à $R + b$ :

$$e_2 = 24{,}995 - (24{,}9995 - 0{,}004) = -0{,}0005 \text{ mm}$$

De même, à 180° le cercle passe à $R - a$ et à 270° à $R - b$, ce qui donne $e_3 = +0{,}0005$ et $e_4 = -0{,}0005$ mm.

**Conclusion.** Le diamètre vaut 49,999 mm ; le décalage du centre, environ 5,7 µm, n'est pas un défaut de forme ; les écarts de ± 0,5 µm, alternés, révèlent un léger ovale.

:::

```python run
from math import cos, sin, radians, hypot

ANGLES_DEG = [0, 90, 180, 270]
RADII_MM = [25.004, 24.995, 24.996, 25.003]
UM_PER_MM = 1000


def fr(value, digits=1):
    return f"{value:+.{digits}f}".replace(".", ",").replace("-", "−")


radius = sum(RADII_MM) / len(RADII_MM)
center_x = (RADII_MM[0] - RADII_MM[2]) / 2
center_y = (RADII_MM[1] - RADII_MM[3]) / 2
print(f"diamètre : {2 * radius:.3f} mm".replace(".", ","))
print(f"centre : ({fr(center_x * UM_PER_MM)} ; {fr(center_y * UM_PER_MM)}) µm")
print(f"décalage du centre : {hypot(center_x, center_y) * UM_PER_MM:.1f} µm".replace(".", ","))
for angle, measured in zip(ANGLES_DEG, RADII_MM):
    phi = radians(angle)
    circle = radius + center_x * cos(phi) + center_y * sin(phi)
    print(f"écart à {angle}° : {fr((measured - circle) * UM_PER_MM)} µm")
```

![Exercice 4 : section palpée en 4 points à 0°, 90°, 180° et 270° ; distances 25,004 ; 24,995 ; 24,996 ; 25,003 mm ; cercle des moindres carrés de diamètre 49,999 mm, centre décalé de (0,004 ; −0,004) mm ; écarts au cercle + 0,5 ; − 0,5 ; + 0,5 ; − 0,5 µm : léger ovale](img/mmt-quatre.svg)

**Sur le graphe.**

- **Cercle gris.** C'est le cercle théorique, centré sur l'origine.
- **Cercle bleu.** C'est le cercle des moindres carrés, décalé de 4 µm en $x$ et de −4 µm en $y$ ; les écarts sont très agrandis.
- **Points.** Les écarts au cercle bleu alternent : dehors à 0° et 180°, dedans à 90° et 270°.
- **Interprétation.** Le cercle sépare le défaut de position, son centre, du défaut de forme, les écarts qui restent.

## Exercice 5 — Combien de mesures par pièce ?

**Difficulté : 4/5**

**Énoncé.** On reprend le budget de l'exemple travaillé : $u_{\text{cal}} = 0{,}4$ µm, $s = 1{,}5$ µm, $u_b^2 = 0{,}1125$ µm², $u_w \approx 0$. Chaque pièce de série est maintenant mesurée $n$ fois, et l'on garde la moyenne : $u_p = s / \sqrt{n}$. On contrôle un alésage Ø 50 H6, de tolérance 16 µm, et l'on veut $U$ au plus égal au huitième de la tolérance.

1. Exprimer $U$ en fonction de $n$.
2. Trouver le plus petit $n$ qui donne $U \leq 2$ µm.
3. Peut-on atteindre $U \leq 1$ µm en mesurant plus ?

**Solution**

1. **Formule.** $U(n) = 2\sqrt{0{,}2725 + 2{,}25 / n}$ µm.
2. **Nombre de mesures.** Il faut $2{,}25 / n \leq 0{,}7275$, soit $n \geq 3{,}09$ : $n = 4$, qui donne $U \approx 1{,}83$ µm. Avec 3 mesures, $U \approx 2{,}02$ µm, juste au-dessus.
3. **Limite.** Quand $n$ grandit, $U$ décroît vers $2\sqrt{0{,}2725} \approx 1{,}04$ µm sans jamais l'atteindre : 1 µm est impossible. Il faudrait un meilleur étalon ou plus de mesures de l'étalon.

::: demonstration

**Données.** $u_{\text{cal}}^2 = 0{,}16$ µm² ; $u_b^2 = 0{,}1125$ µm² ; $s^2 = 2{,}25$ µm² ; $k = 2$ ; objectif $U \leq 16 / 8 = 2$ µm.

**On cherche.** $U(n)$, le plus petit $n$ tel que $U(n) \leq 2$, et la limite de $U(n)$.

**Raisonnement.** Démonstration directe : on écrit le budget en fonction de $n$, on résout une inéquation, puis on calcule une limite.

**Étape 1, le budget.** Seule la répétabilité dépend de $n$ :

$$U(n) = 2\sqrt{0{,}16 + \frac{2{,}25}{n} + 0{,}1125} = 2\sqrt{0{,}2725 + \frac{2{,}25}{n}}$$

**Étape 2, l'inéquation.** Les deux membres de $U(n) \leq 2$ sont positifs ; on divise par 2 et on élève au carré :

$$0{,}2725 + \frac{2{,}25}{n} \leq 1$$

On isole $n$, qui est positif :

$$\frac{2{,}25}{n} \leq 0{,}7275 \qquad n \geq \frac{2{,}25}{0{,}7275} \approx 3{,}09$$

Le plus petit entier qui convient est 4 :

$$U(3) = 2\sqrt{1{,}0225} \approx 2{,}02 \qquad U(4) = 2\sqrt{0{,}835} \approx 1{,}83$$

**Étape 3, la limite.** Quand $n$ tend vers l'infini, $2{,}25 / n$ tend vers 0 :

$$\lim_{n \to +\infty} U(n) = 2\sqrt{0{,}2725} \approx 1{,}04 \text{ µm}$$

Comme $U(n)$ décroît vers 1,04 µm, on a toujours $U(n) > 1{,}04 > 1$.

**Conclusion.** Quatre mesures par pièce suffisent pour $U \leq 2$ µm ; aucune répétition ne descendra sous 1,04 µm, car l'étalon et la correction du biais restent.

:::

```python run
from math import sqrt

U_CAL_SQ = 0.16          # µm²
U_BIAS_SQ = 0.1125       # µm²
DEVIATION_SQ = 2.25      # s², µm²
COVERAGE_FACTOR = 2
TOLERANCE_UM = 16
TARGET_RATIO = 8


def expanded(count):
    return COVERAGE_FACTOR * sqrt(U_CAL_SQ + U_BIAS_SQ + DEVIATION_SQ / count)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


target = TOLERANCE_UM / TARGET_RATIO
count = 1
while expanded(count) > target:
    count += 1
for n in (1, count - 1, count):
    print(f"n = {n} : U ≈ {fr(expanded(n))} µm")
print(f"plus petit n pour U ≤ {fr(target, 0)} µm : {count}")
print(f"limite quand n grandit : {fr(COVERAGE_FACTOR * sqrt(U_CAL_SQ + U_BIAS_SQ))} µm")
```

![Exercice 5 : incertitude élargie U(n) = 2 √(0,2725 + 2,25 / n) selon le nombre n de mesures par pièce ; 3,18 µm pour n = 1, 2,02 pour n = 3, 1,83 pour n = 4 ; objectif 2 µm atteint à partir de n = 4 ; asymptote 1,04 µm](img/mmt-repetitions.svg)

**Sur le graphe.**

- **Points bleus.** Ce sont les valeurs de $U(n)$ pour $n$ de 1 à 10.
- **Tirets rouges.** L'objectif de 2 µm est franchi entre $n = 3$ et $n = 4$.
- **Tirets violets.** L'asymptote à 1,04 µm, que la courbe ne franchit jamais.
- **Interprétation.** Répéter coûte du temps pour un gain qui s'épuise : au-delà de 4 mesures, c'est l'étalon qu'il faut améliorer.

## Exercice 6 — La pièce sortie de l'usinage

**Difficulté : 4/5**

Dans l'exemple, une pièce sort de la machine-outil et arrive à 24 °C, alors que l'étalon est à 20 °C. On ne corrige pas la dilatation.

1. Quelle erreur la température peut-elle causer sur le diamètre ?
2. Ajoutée au budget comme une erreur bornée, que devient $U$ ?

![Exercice 6 : la pièce arrive à 24 °C au lieu de 20 °C ; l'erreur de dilatation possible, 2,3 µm, ajoutée au budget comme une erreur bornée donne u_w ≈ 1,33 µm, presque autant que la répétabilité ; U passe de ≈ 3,2 à ≈ 4,1 µm](img/mmt-graphe-ex3.svg)

**Solution**

1. La dilatation peut atteindre 2,3 µm : les trois quarts de $U$, pour une seule source oubliée.
2. L'incertitude passe de ≈ 3,2 à ≈ 4,1 µm, soit ≈ 30 % de plus.

La bonne réponse n'est pas d'élargir $U$ mais de supprimer la cause : laisser la pièce se stabiliser à 20 °C, ou corriger la dilatation par le calcul.

::: demonstration

**Données.** Diamètre 50 mm d'acier, $\alpha = 11{,}5 \times 10^{-6}$ par °C ; écart de 4 °C ; budget de l'exemple, $u_c^2 = 2{,}5225$ µm².

**Raisonnement.** Démonstration directe : on chiffre la dilatation, on l'ajoute au budget comme une erreur bornée, puis on compare.

La dilatation d'un diamètre $D = 50\,000$ µm pour un écart de température $\Delta\theta = 4$ °C vaut :

$$\Delta D = D \, \alpha \, \Delta\theta = 50\,000 \times 11{,}5 \times 10^{-6} \times 4 = 2{,}3 \text{ µm}$$

Bornée à $\pm a$ avec $a = 2{,}3$ µm, elle donne une incertitude-type de type B (loi rectangulaire, $u = a / \sqrt{3}$, démontrée dans le [budget GUM](incertitude-gum-budget.md)) :

$$u_w = \frac{a}{\sqrt{3}} = \frac{2{,}3}{\sqrt{3}} \approx 1{,}33 \text{ µm}$$

On l'ajoute à la somme des carrés de l'exemple :

$$u_c'^2 = u_c^2 + u_w^2 = 2{,}5225 + \frac{2{,}3^2}{3} \approx 4{,}29$$

On prend la racine, puis on élargit :

$$U' = 2\sqrt{u_c'^2} \approx 2\sqrt{4{,}29} \approx 4{,}1 \text{ µm}$$

On compare à l'incertitude sans dilatation :

$$\frac{U'}{U} = \sqrt{\frac{u_c'^2}{u_c^2}} \approx \sqrt{\frac{4{,}29}{2{,}5225}} \approx 1{,}3$$

**Conclusion.** La dilatation peut fausser le diamètre de 2,3 µm, et $U$ passe de ≈ 3,2 à ≈ 4,1 µm, soit ≈ 30 % de plus.

:::

```python run
from math import sqrt

DIAMETER = 50_000  # µm
ALPHA_STEEL = 11.5e-6  # per °C
TEMPERATURE_GAP = 4  # °C
U_CAL = 0.4  # µm
STD_DEV = 1.5  # µm
STANDARD_RUNS = 20
COVERAGE_FACTOR = 2

expansion = DIAMETER * ALPHA_STEEL * TEMPERATURE_GAP
u_w = expansion / sqrt(3)
u_b = STD_DEV / sqrt(STANDARD_RUNS)
variance_before = U_CAL ** 2 + STD_DEV ** 2 + u_b ** 2
variance_after = variance_before + u_w ** 2
expanded_before = COVERAGE_FACTOR * sqrt(variance_before)
expanded_after = COVERAGE_FACTOR * sqrt(variance_after)
increase = 100 * (expanded_after / expanded_before - 1)
temperature_share = 100 * u_w ** 2 / variance_after
print(f"dilatation : {expansion:.1f} µm, u_w = {u_w:.2f} µm")
print(f"U : {expanded_before:.1f} -> {expanded_after:.1f} µm (+{increase:.0f} %)")
print(f"part de la température dans u_c² : {temperature_share:.0f} %")
```

**Sur le graphe.**

- **Barre rouge.** La température, presque aussi longue que la barre violette de la répétabilité.
- **Part de la température.** Avec $u_w^2 \approx 1{,}76$ µm² sur ≈ 4,29 µm², elle pèse à elle seule ≈ 41 % de la somme des carrés.
- **Interprétation.** C'est la source la plus facile à supprimer : il suffit de laisser la pièce refroidir.

## Exercice 7 — La dérive de la machine au fil de la journée (exercice pivot : planifier les requalifications)

**Difficulté : 5/5**

**Énoncé.** Le programme de l'exemple travaillé a, sans dérive, $u_c^2 = 2{,}5225$ µm². Mais la salle se réchauffe au cours de la journée. Le métrologue mesure la pièce étalon toutes les deux heures et note le biais $b$ :

| Heure $t$ | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|
| Biais $b$ (µm) | 0,2 | 0,6 | 1,1 | 1,4 | 1,9 |

Le biais est corrigé à chaque requalification, puis il dérive jusqu'à la suivante. On veut garder $U \leq 3{,}5$ µm.

![Exercice 7 : la MMT mesure la pièce étalon à 8, 10, 12, 14 et 16 h ; le biais monte de 0,2 à 1,9 µm à mesure que la salle se réchauffe ; entre deux requalifications espacées de Δ heures, la dérive non corrigée s'accumule](img/mmt-derive.svg)

**Rappel.** [La droite des moindres carrés](../fil-5-algorithmique/moindres-carres.md) $y = \alpha x + \beta$ a pour pente $\alpha = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$ et passe par le point moyen $(\bar{x} \,;\, \bar{y})$.

**Rappel.** [Une erreur bornée](incertitude-gum-budget.md) entre $-a$ et $+a$, sans valeur plus probable qu'une autre, suit une loi rectangulaire d'incertitude-type $a / \sqrt{3}$.

1. Calculer la droite des moindres carrés $b = \alpha t + \beta$. Quelle vitesse de dérive donne-t-elle ?
2. Entre deux requalifications espacées de $\Delta$ heures, la dérive non corrigée est au plus $\alpha \Delta$ ; par prudence, on la traite comme une erreur bornée à $\pm \alpha \Delta$. Écrire $U$ en fonction de $\Delta$.
3. Quel intervalle $\Delta$ maximal garde $U \leq 3{,}5$ µm ? Proposer un planning.

**Solution**

1. **Droite.** $\bar{t} = 12$ h, $\bar{b} = 1{,}04$ µm ; $\alpha = 8{,}4 / 40 = 0{,}21$ µm/h et $\beta = 1{,}04 - 0{,}21 \times 12 = -1{,}48$ µm. La machine dérive d'environ 0,21 µm par heure.
2. **Budget.** La dérive s'ajoute comme une erreur bornée : $u_d = 0{,}21 \, \Delta / \sqrt{3}$, d'où $U(\Delta) = 2\sqrt{2{,}5225 + (0{,}21 \, \Delta)^2 / 3}$.
3. **Intervalle.** $U \leq 3{,}5$ donne $\Delta \leq 6{,}06$ h. Une seule requalification à 8 h laisserait 8 h de dérive jusqu'à 16 h : $U \approx 3{,}72$ µm, trop. Avec une seconde à 14 h, on reste sous 6 h, et $U \approx 3{,}49$ µm.

**Décision : requalifier la MMT sur l'étalon à 8 h et à 14 h, et corriger le biais mesuré à chaque fois ; l'incertitude reste sous 3,5 µm toute la journée.**

::: demonstration

**Données.** Cinq couples $(t \,;\, b)$ ; $u_c^2 = 2{,}5225$ µm² sans dérive ; $k = 2$ ; objectif $U \leq 3{,}5$ µm.

**On cherche.** La vitesse de dérive $\alpha$, la fonction $U(\Delta)$ et l'intervalle maximal $\Delta$.

**Raisonnement.** Démonstration directe : les moindres carrés donnent la vitesse de dérive, la loi rectangulaire la transforme en incertitude-type, puis on résout une inéquation.

**Étape 1, les moyennes.** On fait la moyenne des heures puis des biais :

$$\bar{t} = \frac{60}{5} = 12 \qquad \bar{b} = \frac{5{,}2}{5} = 1{,}04$$

**Étape 2, la pente.** Les écarts $t_i - \bar{t}$ valent −4 ; −2 ; 0 ; 2 ; 4 et les écarts $b_i - \bar{b}$ valent −0,84 ; −0,44 ; 0,06 ; 0,36 ; 0,86 :

$$\sum (t_i - \bar{t})(b_i - \bar{b}) = 3{,}36 + 0{,}88 + 0 + 0{,}72 + 3{,}44 = 8{,}4$$

On divise par la somme des carrés des écarts d'heures :

$$\alpha = \frac{8{,}4}{16 + 4 + 0 + 4 + 16} = \frac{8{,}4}{40} = 0{,}21 \text{ µm/h}$$

La droite passe par le point moyen :

$$\beta = \bar{b} - \alpha \, \bar{t} = 1{,}04 - 0{,}21 \times 12 = -1{,}48$$

**Étape 3, le budget avec dérive.** Une dérive bornée par $\alpha \Delta$ donne $u_d = \alpha \Delta / \sqrt{3}$, qui s'ajoute aux autres sources :

$$U(\Delta) = 2\sqrt{2{,}5225 + \frac{(0{,}21 \, \Delta)^2}{3}}$$

**Étape 4, l'intervalle maximal.** On divise $U \leq 3{,}5$ par 2, puis on élève au carré :

$$2{,}5225 + \frac{0{,}0441 \, \Delta^2}{3} \leq 3{,}0625$$

On isole $\Delta^2$, puis on prend la racine, $\Delta$ étant positif :

$$\Delta^2 \leq \frac{3 \times 0{,}54}{0{,}0441} \approx 36{,}7 \qquad \Delta \leq 6{,}06 \text{ h}$$

**Étape 5, les plannings.** On calcule $U$ pour 8 h puis 6 h sans requalification :

$$U(8) = 2\sqrt{2{,}5225 + 0{,}9408} \approx 3{,}72 \qquad U(6) = 2\sqrt{2{,}5225 + 0{,}5292} \approx 3{,}49$$

**Conclusion.** La machine dérive de 0,21 µm/h ; il faut la requalifier au moins toutes les 6 h, par exemple à 8 h et à 14 h, pour garder $U \leq 3{,}5$ µm.

:::

```python run
from math import sqrt

HOURS = [8, 10, 12, 14, 16]
BIASES_UM = [0.2, 0.6, 1.1, 1.4, 1.9]
BASE_VARIANCE = 2.5225     # µm², sans dérive
COVERAGE_FACTOR = 2
TARGET_UM = 3.5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


mean_t = sum(HOURS) / len(HOURS)
mean_b = sum(BIASES_UM) / len(BIASES_UM)
covariation = sum((t - mean_t) * (b - mean_b) for t, b in zip(HOURS, BIASES_UM))
variation = sum((t - mean_t) ** 2 for t in HOURS)
slope = covariation / variation
intercept = mean_b - slope * mean_t
print(f"dérive α = {fr(slope)} µm/h, β = {fr(intercept)} µm")


def expanded(interval_h):
    return COVERAGE_FACTOR * sqrt(BASE_VARIANCE + (slope * interval_h) ** 2 / 3)


max_interval = sqrt(3 * ((TARGET_UM / COVERAGE_FACTOR) ** 2 - BASE_VARIANCE)) / slope
print(f"intervalle maximal : {fr(max_interval)} h")
for interval in (8, 6):
    print(f"requalification toutes les {interval} h : U ≈ {fr(expanded(interval))} µm")
```

![Exercice 7 : à gauche, biais mesuré 0,2 ; 0,6 ; 1,1 ; 1,4 ; 1,9 µm à 8, 10, 12, 14 et 16 h, droite des moindres carrés b = 0,21 t − 1,48 ; à droite, U selon l'intervalle Δ entre requalifications : 3,49 µm à 6 h, 3,72 µm à 8 h ; limite 3,5 µm franchie à Δ ≈ 6,06 h](img/mmt-derive-graphe.svg)

**Sur le graphe.**

- **Points et droite, à gauche.** Les cinq biais s'alignent presque sur la droite des moindres carrés, de pente 0,21 µm/h.
- **Courbe violette, à droite.** C'est $U$ selon l'intervalle entre deux requalifications.
- **Tirets rouges.** La limite de 3,5 µm coupe la courbe vers 6,06 h.
- **Points.** 6 h, en vert, est sous la limite ; 8 h, en rouge, au-dessus.
- **Interprétation.** La droite transforme cinq contrôles en une vitesse de dérive, et le budget transforme cette vitesse en un planning de requalification.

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
| Énoncer une mesure de série | lecture − biais, $\pm U$, comparé à la tolérance | Exercice 1 |
| Vérifier la machine | écart sur étalon ≤ $E$ (ISO 10360) | Exercice 2 |
| Chiffrer l'incertitude d'un programme | $U = k\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}$ | Exemple travaillé |
| Choisir un programme | comparer $U$ des deux programmes | Exercice 3 |
| Séparer position et forme | cercle de 4 points : centre, rayon, écarts | Exercice 4 |
| Choisir le nombre de mesures | plus petit $n$ tel que $U(n) \leq$ objectif | Exercice 5 |
| Traiter la température | stabiliser ou corriger ; sinon $u_w = \Delta / \sqrt{3}$ | Exercice 6 |
| Planifier les requalifications | dérive par moindres carrés, $u_d = \alpha \Delta / \sqrt{3}$ | Exercice 7 |

# Ressources et liens

- [Vidéos : machine à mesurer tridimensionnelle, principe (YouTube)](https://www.youtube.com/results?search_query=machine+%C3%A0+mesurer+tridimensionnelle+MMT+principe)
- [Vidéos : stratégie de palpage sur MMT (YouTube)](https://www.youtube.com/results?search_query=strat%C3%A9gie+de+palpage+MMT+m%C3%A9trologie)
- [ISO 15530-3, incertitude de mesure sur MMT par pièce étalonnée](https://www.iso.org/fr/standard/53627.html)
- [Wikipédia, machine à mesurer tridimensionnelle](https://fr.wikipedia.org/wiki/Machine_%C3%A0_mesurer_tridimensionnelle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
