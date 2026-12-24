---
id: Timmy-MAT-DIM-MINC-001
titre: Mesurer sur une MMT : stratégie de palpage et incertitude
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, MMT, ISO 15530-3, ISO 10360, palpage, moindres carrés]
metiers: [Qualité, Qualité fournisseurs, Acquisition de moyens industriels]
ordre: 4
resume: Une machine à mesurer tridimensionnelle touche la pièce en quelques points, puis calcule une cote. Jusqu'où peut-on croire ce résultat ? Ce cours montre comment choisir les points, corriger la machine avec une pièce étalon et chiffrer l'incertitude. Il sert à régler un programme de contrôle, à tenir compte de la température et à planifier les vérifications de la machine.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [budget d'incertitude](incertitude-gum-budget.md) · [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5) · [écart type](../fil-4-statistiques/ecart-type-dispersion.md) (fil 4) · **Sert à** : [décision de conformité](decision-conformite-capabilite-mesure.md), [contrôle géométrique](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » et R1.03 « Mathématiques appliquées et outils scientifiques » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place de la machine à mesurer tridimensionnelle, de la stratégie de mesure et de l'incertitude, n'a pas pu être relu)

**À la fin de ce cours, vous saurez :**

- corriger le biais d'une machine et énoncer une mesure avec son incertitude (exercice 1) ;
- comparer un écart à l'erreur maximale tolérée de la machine (exercice 2) ;
- établir le budget d'incertitude d'un programme de mesure (exercices 3 et 5) ;
- lire un cercle calculé et dire ce que ses points ne montrent pas (exercice 4) ;
- chiffrer l'effet de la température et de la dérive (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des points, puis une forme calculée

<!-- zone-niveau points-palpes : Terminale → BAC+2 -->
::: niveau Terminale
Pour mesurer le diamètre d'un arbre, on peut le serrer dans un palmer : l'instrument lit directement la cote. Une **MMT** (machine à mesurer tridimensionnelle) travaille autrement.

- **Le palpeur.** Un portique déplace une tige terminée par une petite bille.
- **Le palpage.** À chaque contact, la machine enregistre les coordonnées $(x \,; y \,; z)$ du point touché. Le repère est orthonormé et lié à la machine, comme en géométrie dans l'espace.

Sur l'arbre Ø 50 mm de ce cours, le programme palpe 4 points par section, sur 3 sections. La machine ne connaît de la pièce que ces 12 points, et rien entre eux.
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

Dans une section de l'arbre, on se place dans un repère orthonormé du plan. Un cercle a un centre $(x_c \,; y_c)$ et un rayon $R$. Le point palpé $(x_i \,; y_i)$ est à la distance $d_i = \sqrt{(x_i - x_c)^2 + (y_i - y_c)^2}$ du centre ; son écart au cercle vaut $d_i - R$.

Les points ne tombent jamais tous sur un même cercle. La machine choisit donc $x_c$, $y_c$ et $R$ qui rendent la **somme des carrés des écarts** la plus petite possible : c'est la **méthode des moindres carrés**. Le diamètre affiché est $2R$, celui du cercle calculé : ce n'est pas une lecture directe.

Cette méthode n'est pas au programme de la spécialité de terminale générale. L'option mathématiques complémentaires de terminale (« Droite des moindres carrés ») et le programme de terminale technologique la présentent pour une droite, jamais pour un cercle. On la retrouve en BUT dans le cours [moindres carrés](../fil-5-algorithmique/moindres-carres.md).

Exemple : une section a trois bosses et trois creux de ± 10 µm.

- **Avec 3 points à 120°.** Chacun tombe sur une bosse : le cercle passe exactement par les trois, tous les écarts sont nuls. Le défaut est invisible, et le diamètre calculé est trop grand de 20 µm.
- **Avec 12 points.** Trois tombent au fond des creux : les écarts au cercle calculé atteignent 10 µm et le défaut apparaît.
:::

::: niveau BAC+1
Puis elle **calcule** l'élément géométrique qui passe au plus près des points : un cercle, un plan, un cylindre. Pour un cercle de centre $(x_c \,; y_c)$ et de rayon $R$, l'écart d'un point est $d_i - R$, où $d_i$ est sa distance au centre.

La machine choisit $x_c$, $y_c$ et $R$ qui minimisent la somme des carrés de ces écarts. C'est la méthode des [moindres carrés](../fil-5-algorithmique/moindres-carres.md), vue pour une droite au fil 5, appliquée ici à un cercle. Le diamètre affiché est $2R$.

Sur une section à trois lobes de ± 10 µm, 3 points à 120° tombent tous sur les bosses : écarts nuls, défaut invisible, diamètre trop grand de 20 µm. Avec 12 points, trois touchent le fond des creux et les écarts atteignent 10 µm.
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

- la **machine** : défauts de ses axes et de son palpeur. Son erreur maximale tolérée $E = 1{,}8 + L/300$ µm ($L$ en mm), soit 2,8 µm à 300 mm, est vérifiée selon la norme ISO 10360 ;
- la **stratégie** : combien de points, où, sur combien de sections ; elle se lit dans la dispersion des mesures répétées ;
- la **pièce** : défauts de forme, rugosité, bridage, et surtout **température**. À 25 °C au lieu de 20 °C, un arbre en acier de 50 mm grossit de ≈ 2,9 µm ;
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
| biais $b$ | moyenne des mesures de l'étalon moins sa valeur certifiée | 0,6 µm |
| répétabilité | dispersion de mesures refaites dans les mêmes conditions, chiffrée par leur écart type $s$ | 1,5 µm |
| incertitude élargie $U$ | demi-largeur de l'intervalle annoncé, soit $k$ fois l'incertitude-type totale ; $k = 2$ pour ≈ 95 % | ≈ 3,2 µm |
| ISO 15530-3 | méthode d'incertitude par comparaison à une pièce étalon | $U \approx 3{,}2$ µm |

> **À retenir** :
>
> - **Une estimation.** Une MMT ne lit pas une cote : elle la calcule à partir de quelques points.
> - **Son incertitude.** On l'obtient en mesurant plusieurs fois une pièce étalon, dans les mêmes conditions que la pièce réelle.
> - **L'erreur du constructeur.** Elle ne parle que de la machine seule.

::: facile
Une **pièce étalon** est une pièce de référence.
Un laboratoire a mesuré son diamètre avec soin.
On mesure cette pièce avec notre machine.
Le **biais** est l'écart moyen avec la bonne valeur.
On enlève ce biais aux mesures suivantes.
:::

# Les formules

## Le cercle des moindres carrés

Les points palpés ne tombent jamais exactement sur un cercle. La machine choisit le cercle qui rend la somme des carrés des écarts la plus petite possible. C'est l'idée de la droite des [moindres carrés](../fil-5-algorithmique/moindres-carres.md) du fil 5 :

$$\min_{x_c,\, y_c,\, R} \ \sum_{i=1}^{q} \left( \sqrt{(x_i - x_c)^2 + (y_i - y_c)^2} - R \right)^2$$

- $(x_i \,; y_i)$ : les $q$ points palpés, avec $q \geq 3$ ;
- $(x_c \,; y_c)$ et $R$ : le centre et le rayon cherchés ;
- la racine carrée : la distance $d_i$ du point $i$ au centre.

Une fois le centre trouvé, le rayon est la moyenne des distances $d_i$. Le centre, lui, n'a pas de formule exacte en général : le logiciel l'améliore par essais successifs. Le diamètre annoncé est $2R$.

Les écarts des points à ce cercle renseignent sur le **défaut de forme**, mais seulement aux endroits palpés.

**Sur le schéma.**

- **Section.** Elle a trois lobes de ± 10 µm, très agrandis.
- **Trois points à 120°.** Chacun tombe sur une bosse : le cercle orange passe exactement par les trois. Le défaut est invisible, et le diamètre est trop grand de $2 \times 10 = 20$ µm.
- **Quatre points à 90° (non dessinés).** Ils ne suffisent pas non plus : le cercle calculé se décale de 10 µm et passe encore exactement par les quatre.
- **Douze points.** Trois tombent au fond des creux : les écarts au cercle atteignent 10 µm et le défaut apparaît.
- **Interprétation.** Le nombre et la place des points décident de ce que la machine peut voir.

![Une section à trois lobes, très exagérés : 1. avec 3 points à 120°, tous tombent sur une bosse ; le cercle calculé est parfait, le défaut de forme est invisible. 2. Avec 12 points, les creux sont touchés et le défaut de forme apparaît dans les écarts au cercle](img/mmt-lobes.svg)

::: demonstration Le meilleur rayon est la moyenne des distances

**Données.** Un centre fixé ; les distances $d_1, \ldots, d_q$ des $q$ points à ce centre ; leur moyenne $\bar{d}$.

**On cherche.** Le rayon $R$ qui rend la plus petite possible la somme $S(R) = \sum (d_i - R)^2$.

**Raisonnement.** Démonstration directe : on fait apparaître la moyenne $\bar{d}$, puis on lit le minimum.

:::: calcul La somme des carrés selon R
- [3] On écrit chaque écart avec la moyenne :

  $$d_i - R = (d_i - \bar{d}) + (\bar{d} - R)$$

- [4] On élève au carré et on additionne. La somme des $d_i - \bar{d}$ est nulle, donc le double produit disparaît.
- [4] Le terme $(\bar{d} - R)^2$ ne dépend pas de $i$ : il apparaît $q$ fois.
- [1] On obtient :

  $$S(R) = \sum_{i=1}^{q} (d_i - \bar{d})^2 + q\,(\bar{d} - R)^2$$

::::

Le premier terme ne dépend pas de $R$. Le second est positif ou nul, et il s'annule seulement pour $R = \bar{d}$.

**Conclusion.** Pour un centre donné, le meilleur rayon est la moyenne des distances des points au centre, dans l'unité des coordonnées. Il reste à chercher le meilleur centre, ce que le logiciel fait par essais successifs.

**Source.** [Xavier Gendre, *Introduction à la statistique exploratoire*, université de Toulouse, 2012, chapitre 3, démonstration sur la régression linéaire](https://www.math.univ-toulouse.fr/~xgendre/ens/l3sid/StatExplo.pdf) : le même calcul, fait pour une droite.

:::

## L'incertitude par comparaison à un étalon

La norme ISO 15530-3 fait mesurer plusieurs fois une pièce étalon, de valeur certifiée connue. On garde le programme des pièces de série, et l'on démonte puis remonte l'étalon entre deux mesures. La norme demande au moins 20 mesures en tout.

On note $N$ le nombre de mesures de l'étalon et $s$ leur écart type. La norme distingue quatre incertitudes-types :

- $u_{\text{cal}}$, celle de l'étalon : l'incertitude élargie du certificat, divisée par son facteur $k$ ;
- $u_p$, celle du mode opératoire : ici $u_p = s$, car une pièce de série ne sera mesurée qu'une fois ;
- $u_b$, celle de la correction du biais $b$ : le biais vient d'une moyenne de $N$ mesures, donc $u_b = s / \sqrt{N}$ ;
- $u_w$, celle des différences entre les pièces et l'étalon : dilatation, matière, forme.

On retranche $b$ de chaque lecture, puis on combine comme dans le Guide pour l'expression de l'incertitude de mesure ([GUM](incertitude-gum-budget.md)) :

$$U = k \sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2} \qquad k = 2$$

**Conditions.** Les quatre erreurs sont indépendantes. L'étalon ressemble aux pièces (taille, matière, forme), et il est mesuré dans les mêmes conditions. Le facteur 2 donne environ 95 % si l'erreur totale suit à peu près une loi normale.

**Ce que cela représente.**

- **Données.** $u_{\text{cal}} = 0{,}4$ µm, $u_p = 1{,}5$ µm, $u_b \approx 0{,}34$ µm, $u_w \approx 0$.
- **Méthode.** Somme des carrés, racine, puis $k = 2$ : $U = 2\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2}$.
- **Résultat.** $u_c \approx 1{,}59$ µm et $U \approx 3{,}2$ µm.
- **Interprétation.** La répétabilité domine : elle fait 89 % de la somme des carrés. $u_w$ est négligé, car la pièce et l'étalon sont du même acier et à la même température.

![Incertitude par comparaison à une pièce étalon (ISO 15530-3) : u_cal = 0,4 µm (certificat de l'étalon), u_p = 1,5 µm (répétabilité d'une mesure), u_b ≈ 0,34 µm (correction du biais) ; u_c ≈ 1,59 µm ; U ≈ 3,2 µm](img/mmt-budget.svg)

::: demonstration D'où viennent les termes de U

**Données.** Une lecture $m$ sur une pièce de série, d'incertitude-type $u_p$ ; la moyenne $\bar{m}$ de $N$ lectures de l'étalon, chacune d'écart type $s$ ; sa valeur certifiée $m_{\text{cert}}$, d'incertitude-type $u_{\text{cal}}$. Les erreurs sont indépendantes.

**On cherche.** L'incertitude élargie du résultat corrigé $y$.

**Raisonnement.** Démonstration directe : on écrit le résultat corrigé, puis on additionne les variances.

**Étape 1, le résultat corrigé.** Le biais est $b = \bar{m} - m_{\text{cert}}$. On le retranche de la lecture :

$$y = m - b = m - \bar{m} + m_{\text{cert}}$$

**Étape 2, les variances.** Pour des erreurs indépendantes, la variance d'une somme ou d'une différence est la somme des variances.

:::: calcul Incertitude-type du résultat corrigé
- [3] La moyenne de $N$ lectures indépendantes a pour variance $s^2 / N$ : c'est $u_b^2$.
- [4] Les coefficients de $m$, $\bar{m}$ et $m_{\text{cert}}$ sont 1, −1 et 1. Leurs carrés valent 1 : le signe moins ne change rien.
- [2] On additionne les trois variances :

  $$u_c^2 = u_p^2 + \frac{s^2}{N} + u_{\text{cal}}^2$$

- [4] Les pièces diffèrent un peu de l'étalon. Cette erreur, de moyenne nulle, ajoute la variance $u_w^2$.
- [1] Résultat :

  $$u_c^2 = u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2$$

::::

**Étape 3, élargir.** On multiplie l'incertitude-type $u_c$ par le facteur d'élargissement $k$ :

$$U = k\,u_c$$

**Conclusion.** On retrouve la formule annoncée. $U$ a l'unité de la mesure, ici le micromètre.

**Source.** [Bureau international des poids et mesures (BIPM), *Guide pour l'expression de l'incertitude de mesure*, document 100 de 2008, paragraphes 4.2.3, 5.1.2 et 6.2.1](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)

:::

## Moyenner pour réduire la répétabilité

Une pièce de série mesurée une seule fois porte toute la répétabilité $s$. Si on la mesure $n$ fois et qu'on garde la moyenne, la part de la répétabilité devient :

$$u_p = \frac{s}{\sqrt{n}}$$

- $s$ : l'écart type d'une mesure seule ;
- $n$ : le nombre de mesures de **chaque pièce**, à ne pas confondre avec $N$, le nombre de mesures de l'étalon.

**Condition.** Les mesures sont indépendantes. Une erreur commune à toutes, comme une pièce trop chaude ou un étalon mal certifié, ne diminue pas quand on moyenne.

**Ce que cela représente.**

- **Données.** $s = 1{,}5$ µm.
- **Méthode.** $u_p = s / \sqrt{n}$ pour $n = 1$, 4 et 20 mesures.
- **Résultat.** $u_p = 1{,}5$ ; $0{,}75$ ; $\approx 0{,}34$ µm.
- **Interprétation.** La courbe s'aplatit vite : passer de 20 à 40 mesures ne ferait gagner que ≈ 0,1 µm. Au-delà de quelques mesures, il vaut mieux agir sur une autre source.

![Si l'on mesure chaque pièce n fois et qu'on garde la moyenne, la part de la répétabilité u_p = s / √n baisse : 1,5 µm pour une mesure, 0,75 µm pour 4, ≈ 0,34 µm pour 20 ; au-delà, le gain devient faible](img/mmt-points.svg)

::: demonstration L'écart type d'une moyenne

**Données.** $n$ mesures indépendantes $m_1, \ldots, m_n$ d'une même pièce, chacune d'écart type $s$ ; leur moyenne $\bar{m}$.

**On cherche.** L'écart type de $\bar{m}$.

**Raisonnement.** Démonstration directe : on additionne les variances, puis on divise par $n$.

:::: calcul Variance de la moyenne
- [3] Les mesures sont indépendantes, donc leurs variances s'additionnent :

  $$V(m_1 + \cdots + m_n) = n\,s^2$$

- [4] Diviser une somme par $n$ divise sa variance par $n^2$ :

  $$V(\bar{m}) = \frac{n\,s^2}{n^2} = \frac{s^2}{n}$$

- [1] On prend la racine carrée :

  $$u_p = \frac{s}{\sqrt{n}}$$

::::

**Conclusion.** L'écart type de la moyenne est $\sqrt{n}$ fois plus petit que celui d'une mesure, dans la même unité.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure*, document 100 de 2008, paragraphe 4.2.3](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)

:::

| Symbole | Signification | Exemple sur l'arbre Ø 50 |
|---|---|---|
| $(x_c \,; y_c)$, $R$ | centre et rayon du cercle calculé | diamètre annoncé $2R$ |
| $E$ | erreur maximale tolérée de la machine (ISO 10360) | $1{,}8 + L/300$ µm |
| $u_{\text{cal}}$ | incertitude-type du certificat de l'étalon | 0,8 / 2 = 0,4 µm |
| $u_p$ | répétabilité : $s$ pour une mesure, $s / \sqrt{n}$ pour la moyenne de $n$ mesures de la pièce | 1,5 µm |
| $b$, $u_b$ | biais mesuré sur l'étalon, incertitude de sa correction $s / \sqrt{N}$ ($N$ mesures de l'étalon) | 0,6 µm ; ≈ 0,34 µm |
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

Ce cours applique le [budget GUM](incertitude-gum-budget.md) à un instrument qui calcule au lieu de lire. Le calcul lui-même est un ajustement par [moindres carrés](../fil-5-algorithmique/moindres-carres.md), et la répétabilité est l'[écart type](../fil-4-statistiques/ecart-type-dispersion.md) d'une série de mesures.

Avec $U$ en main, la [décision de conformité](decision-conformite-capabilite-mesure.md) dira si une pièce mesurée près d'une limite peut être acceptée. Le dernier maillon, le [contrôle géométrique sur MMT](controle-geometrique-mmt.md), reprendra les mêmes points palpés pour juger une coaxialité ou une perpendicularité.

# Exemple travaillé

**Qualifier le programme de l'arbre Ø 50 g6.**

On dispose d'une pièce étalon de diamètre certifié 49,9830 mm ± 0,8 µm ($k = 2$). On la mesure 20 fois avec le programme de série (4 points par section, 3 sections), en la démontant à chaque fois. La moyenne vaut 49,9836 mm et l'écart type $s = 1{,}5$ µm.

Quelle incertitude attribuer à une mesure de série ?

**Étape 1, le biais.** C'est la moyenne $\bar{m}$ des mesures de l'étalon moins sa valeur certifiée $m_{\text{cert}}$ :

$$b = \bar{m} - m_{\text{cert}} = 49{,}9836 - 49{,}9830 = 0{,}0006 \text{ mm} = 0{,}6 \text{ µm}$$

La machine lit en moyenne 0,6 µm trop haut : on retranchera 0,6 µm à chaque mesure de série.

**Étape 2, l'étalon.** On divise l'incertitude élargie $U_{\text{cert}}$ du certificat par son facteur $k = 2$ :

$$u_{\text{cal}} = \frac{U_{\text{cert}}}{k} = \frac{0{,}8}{2} = 0{,}4 \text{ µm}$$

**Étape 3, la répétabilité.** Une pièce de série ne sera mesurée qu'une fois : elle porte tout l'écart type.

$$u_p = s = 1{,}5 \text{ µm}$$

**Étape 4, la correction du biais.** Le biais est la moyenne de 20 mesures moins la valeur certifiée ; cette moyenne n'est connue qu'à $s / \sqrt{20}$ près :

$$u_b = \frac{s}{\sqrt{N}} = \frac{1{,}5}{\sqrt{20}} \approx 0{,}34 \text{ µm}$$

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

**Étape 6, conclure.** Toute mesure de série s'énonce « valeur lue − 0,6 µm, ± 3,2 µm ($k = 2$) ». La tolérance de l'arbre est de 16 µm, soit 5 fois $U$. L'usage est de demander au moins 4 fois ([décision de conformité](decision-conformite-capabilite-mesure.md)) : la MMT convient.

En mesurant chaque pièce 4 fois, $u_p$ tomberait à 0,75 µm et $U$ à ≈ 1,8 µm.

```python run
from math import sqrt

MEAN_MM = 49.9836
CERTIFIED_MM = 49.9830
CERTIFICATE_UM = 0.8   # expanded uncertainty, k = 2
STD_DEV_UM = 1.5
STANDARD_RUNS = 20


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


bias = (MEAN_MM - CERTIFIED_MM) * 1000
u_cal = CERTIFICATE_UM / 2
u_b = STD_DEV_UM / sqrt(STANDARD_RUNS)
print(f"biais : {fr(bias, 1)} µm ; u_cal = {fr(u_cal, 1)} µm ; u_b ≈ {fr(u_b)} µm")
for runs in (1, 4):
    u_p = STD_DEV_UM / sqrt(runs)
    u_c = sqrt(u_cal ** 2 + u_p ** 2 + u_b ** 2)
    print(f"{runs} mesure(s) par pièce : u_c ≈ {fr(u_c)} µm, U ≈ {fr(2 * u_c, 1)} µm")
```

![Exemple : 20 mesures de la pièce étalon, de 49,9811 à 49,9867 mm, moyenne 49,9836 mm ; le diamètre certifié est 49,9830 mm ; le biais vaut 0,6 µm, on le retranche des mesures futures](img/mmt-graphe-ex.svg)

**Sur le graphe.**

- **Points violets.** Les vingt mesures s'étalent de 49,9811 à 49,9867 mm : c'est la répétabilité.
- **Tirets violets.** Leur moyenne, 49,9836 mm.
- **Flèche orange.** Elle va du trait vert de la valeur certifiée à la moyenne : c'est le biais de 0,6 µm.
- **Interprétation.** La dispersion des points est bien plus grande que le biais : la répétabilité domine le budget.

# Pièges classiques

> **Piège classique** : prendre l'erreur du constructeur pour l'incertitude de mesure.
>
> - **Copie fautive.** « Pour 50 mm, $E \approx 2{,}0$ µm, donc ma mesure est juste à 2,0 µm près. »
> - **Diagnostic.** $E$ (ISO 10360) décrit la machine seule, sur des étalons, dans les conditions fixées par le constructeur.
> - **Correction.** Un contrôle réel ajoute la stratégie, la pièce et la température. Dans l'exemple, $U$ vaut 3,2 µm.

> **Piège n°2** : palper trop peu de points sur une forme imparfaite.
>
> - **Copie fautive.** « Les écarts au cercle sont nuls, donc la section est ronde. »
> - **Diagnostic.** Un cercle passe toujours par 3 points. Sur trois lobes, 4 points à 90° donnent aussi des écarts nuls.
> - **Correction.** On répartit plus de points, par exemple 12, et on décale leur position d'une section à l'autre.

> **Piège n°3** : oublier la température.
>
> - **Copie fautive.** « L'arbre sort de la machine-outil à 25 °C, je le mesure tout de suite. »
> - **Diagnostic.** Avec $\alpha = 11{,}5 \times 10^{-6}$ par °C, valeur usuelle pour l'acier, le diamètre de 50 mm grossit de $50\,000 \times 11{,}5 \times 10^{-6} \times 5 \approx 2{,}9$ µm : presque $U$.
> - **Correction.** On laisse la pièce revenir à 20 °C, ou l'on corrige la dilatation.

> **Piège n°4** : recopier l'incertitude du certificat sans la diviser.
>
> - **Copie fautive.** « Le certificat donne ± 0,8 µm, donc $u_{\text{cal}} = 0{,}8$ µm. »
> - **Diagnostic.** Ce ± 0,8 µm est une incertitude élargie, avec $k = 2$. Le budget additionne des incertitudes-types.
> - **Correction.** $u_{\text{cal}} = 0{,}8 / 2 = 0{,}4$ µm. Sans la division, $U$ passerait de 3,2 à 3,5 µm.

> **Piège n°5** : diviser la répétabilité par le nombre de mesures de l'étalon.
>
> - **Copie fautive.** « L'étalon a été mesuré 20 fois, donc $u_p = 1{,}5 / \sqrt{20} \approx 0{,}34$ µm. »
> - **Diagnostic.** Ces 20 mesures précisent le biais, pas la pièce de série, qui n'est mesurée qu'une fois.
> - **Correction.** $u_p = s = 1{,}5$ µm. Avec l'erreur, on annoncerait 1,2 µm au lieu de 3,2 µm.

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
3. **Verdict.** $49{,}975 \leq 49{,}9798$ et $49{,}9862 \leq 49{,}991$ : l'intervalle entier est dans la tolérance. L'arbre est déclaré conforme.

::: demonstration

**Données.** Lecture $m = 49{,}9836$ mm ; biais $b = 0{,}6$ µm ; $U = 3{,}2$ µm ; tolérance de $L_{\min} = 49{,}975$ à $L_{\max} = 49{,}991$ mm.

**On cherche.** La valeur corrigée $y$, son intervalle et le verdict.

**Raisonnement.** Démonstration directe : on retranche le biais, puis on encadre par $\pm U$ et l'on compare les bornes à la tolérance.

**Étape 1, les formules.** La valeur corrigée est la lecture moins le biais :

$$y = m - b$$

L'intervalle est tout entier dans la tolérance si ses deux bornes y sont :

$$L_{\min} \leq y - U \qquad y + U \leq L_{\max}$$

**Étape 2, la correction.** En mm, $b$ vaut 0,0006 :

$$y = 49{,}9836 - 0{,}0006 = 49{,}9830 \text{ mm}$$

**Étape 3, l'intervalle.** On retranche et on ajoute $U = 0{,}0032$ mm :

$$49{,}9830 - 0{,}0032 = 49{,}9798 \qquad 49{,}9830 + 0{,}0032 = 49{,}9862$$

**Étape 4, la comparaison.** Les deux bornes sont dans la tolérance :

$$49{,}975 \leq 49{,}9798 \qquad 49{,}9862 \leq 49{,}991$$

**Conclusion.** L'arbre vaut $49{,}9830 \pm 0{,}0032$ mm. L'intervalle, prévu pour environ 95 % des cas, est tout entier dans la tolérance g6 : l'arbre est conforme.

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
print("verdict :", "conforme" if inside else "zone de doute")
```

![Exercice 1 : tolérance g6 de 49,975 à 49,991 mm ; lecture 49,9836 mm ; biais retranché 0,6 µm ; valeur corrigée 49,9830 mm ; intervalle ± U de 49,9798 à 49,9862 mm, entièrement dans la tolérance](img/mmt-biais.svg)

**Sur le graphe.**

- **Bande verte.** C'est la tolérance g6, de 49,975 à 49,991 mm.
- **Flèche orange.** Le biais de 0,6 µm est retranché de la lecture.
- **Barre violette.** C'est l'intervalle $\pm U$ autour de la valeur corrigée.
- **Interprétation.** La barre tient tout entière dans la bande : l'incertitude ne change pas la décision.

## Exercice 2 — Vérifier la machine

**Difficulté : 2/5**

**Énoncé.** Le constructeur garantit une erreur maximale $E = 1{,}8 + L/300$ µm, avec $L$ en millimètres. On mesure un étalon de 300 mm et l'on trouve 1,2 µm d'écart avec sa valeur certifiée. À cette longueur, la machine est-elle dans sa tolérance ? Et avec un écart de 3,5 µm ? On néglige l'incertitude de l'étalon.

**Solution**

À 300 mm, l'erreur tolérée vaut 2,8 µm. Un écart de 1,2 µm est dessous : la machine est conforme à cette longueur. Un écart de 3,5 µm dépasse 2,8 µm : elle est hors tolérance. On ne s'en sert plus avant d'avoir trouvé la cause et de l'avoir fait régler.

Un seul point ne suffit pas pour toute la machine : la vérification complète se fait à plusieurs longueurs et dans plusieurs directions.

::: demonstration

**Données.** $E(L) = E_0 + L / L_0$, avec $E_0 = 1{,}8$ µm et $L_0 = 300$ mm par µm ; $L = 300$ mm ; écarts mesurés $e$ de 1,2 et 3,5 µm.

**On cherche.** Si chaque écart est au plus égal à l'erreur tolérée.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la valeur de la fonction affine en $L = 300$ mm, puis on compare chaque écart.

:::: calcul L'erreur tolérée à 300 mm
- [3] La machine est dans sa tolérance si l'écart $e$ vérifie :

  $$e \leq E(L) = E_0 + \frac{L}{L_0}$$

- [4] On remplace $L$ et $L_0$ par 300 mm, et $E_0$ par 1,8 µm. Le quotient $L / L_0$ vaut 1 µm.
- [1] L'erreur tolérée vaut :

  $$E(300) = 1{,}8 + \frac{300}{300} = 2{,}8 \text{ µm}$$

::::

Cas de l'écart de 1,2 µm :

$$1{,}2 \leq 2{,}8$$

Cas de l'écart de 3,5 µm :

$$3{,}5 > 2{,}8$$

**Conclusion.** À 300 mm, un écart de 1,2 µm est accepté ; un écart de 3,5 µm dépasse l'erreur tolérée de 2,8 µm.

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
print(f"E(300) = {error_limit:.1f} µm".replace(".", ","))
for deviation in MEASURED_DEVIATIONS:
    verdict = "conforme" if deviation <= error_limit else "hors tolérance"
    print(f"écart {deviation} µm : {verdict}".replace(".", ","))
```

![Exercice 2 : erreur maximale tolérée de la MMT, E = 1,8 + L / 300 µm, selon la longueur L ; à 300 mm elle vaut 2,8 µm ; un écart mesuré de 1,2 µm est dessous (conforme), un écart de 3,5 µm est au-dessus (hors tolérance)](img/mmt-graphe-ex1.svg)

**Sur le graphe.**

- **Droite verte.** Elle monte avec la longueur : plus l'étalon est long, plus l'erreur tolérée est grande.
- **À 300 mm.** Le point vert, 1,2 µm, est dans la zone verte ; le point rouge, 3,5 µm, est au-dessus de la droite.
- **Interprétation.** La vérification se fait toujours à une longueur donnée : une erreur de 3 µm est acceptée sur 600 mm ($E = 3{,}8$ µm) et refusée sur 100 mm ($E \approx 2{,}1$ µm).

## Exercice 3 — Plus de points

**Difficulté : 3/5**

**Énoncé.** Pour l'alésage Ø 50 H7 (tolérance 25 µm), on compare deux programmes. Lors d'un premier essai, chacun est répété 10 fois sur une bague étalon. Le programme A palpe 4 points et donne $s = 2{,}0$ µm ; le programme B palpe 16 points répartis et donne $s = 1{,}0$ µm. L'étalon a pour incertitude-type $u_{\text{cal}} = 0{,}4$ µm.

En production, chaque pièce est mesurée une seule fois, à 20 °C : on néglige $u_w$. Comparer l'incertitude élargie $U$ des deux programmes. Le programme B vaut-il le temps supplémentaire ?

**Solution**

Le programme A donne $U \approx 4{,}3$ µm, le programme B $U \approx 2{,}2$ µm : B divise $U$ presque par deux. Sur une tolérance H7 de 25 µm, le rapport $T/U$ passe de ≈ 5,9 à ≈ 11, et la zone où l'on ne peut pas décider rétrécit d'autant.

Ici la répétabilité domine le budget, donc palper plus de points paie. Le programme B montre aussi des défauts de forme que 4 points laissent passer.

Cet essai sert à choisir. Avant la production, on refait au moins 20 mesures avec le programme retenu, comme le demande la norme.

::: demonstration

**Données.** $u_{\text{cal}} = 0{,}4$ µm ; $s_A = 2{,}0$ µm, $s_B = 1{,}0$ µm ; $N = 10$ répétitions sur l'étalon ; une mesure par pièce ; $k = 2$ ; tolérance $T = 25$ µm.

**On cherche.** $U$ et le rapport $T / U$ de chaque programme.

**Raisonnement.** Démonstration directe : on établit le même budget pour chaque programme, puis on compare.

Pour une mesure unique, la répétabilité compte en entier, et le biais est estimé sur 10 mesures :

$$u_p = s \qquad u_b = \frac{s}{\sqrt{N}} \qquad U = k\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2}$$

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
    text = f"programme {name} : u_b = {u_b:.2f} µm, U = {expanded:.1f} µm"
    print(f"{text}, T/U = {ratio:.1f}".replace(".", ","))
```

![Exercice 3 : alésage palpé en 4 points (programme A, s = 2,0 µm) ou en 16 points répartis (programme B, s = 1,0 µm) ; pour une mesure, u_p = s et l'incertitude élargie vaut U ≈ 4,3 µm pour A et U ≈ 2,2 µm pour B](img/mmt-graphe-ex2.svg)

**Sur le graphe.**

- **Programme A.** Les quatre points rouges laissent de grands arcs non palpés.
- **Programme B.** Les seize points suivent tout le tour.
- **Barres de $U$.** Celle du programme B est presque deux fois plus courte.
- **Interprétation.** Plus de points, c'est à la fois moins de dispersion et moins de défauts cachés, mais une mesure plus longue.

## Exercice 4 — Le cercle de quatre points à 90°

**Difficulté : 3/5**

**Énoncé.** On palpe une section de l'arbre en quatre points à 0°, 90°, 180° et 270°. Les distances au centre théorique valent, en mm :

- **À 0°.** $r_1 = 25{,}004$ ;
- **À 90°.** $r_2 = 24{,}995$ ;
- **À 180°.** $r_3 = 24{,}996$ ;
- **À 270°.** $r_4 = 25{,}003$.

Pour quatre points également répartis et de petits écarts, on admet que le cercle des moindres carrés a pour rayon $R = (r_1 + r_2 + r_3 + r_4)/4$ et pour centre $x_c = (r_1 - r_3)/2$, $y_c = (r_2 - r_4)/2$. Le même programme a une répétabilité $s = 1{,}5$ µm.

1. Calculer le diamètre $2R$ et le centre $(x_c \,;\, y_c)$.
2. Calculer l'écart de chaque point au cercle, $e_i = r_i - (R + x_c\cos\varphi_i + y_c\sin\varphi_i)$, où $\varphi_i$ est l'angle du point.
3. Peut-on conclure que la section est ovale ?

**Solution**

1. **Cercle.** $R = 99{,}998 / 4 = 24{,}9995$ mm, donc $2R = 49{,}999$ mm ; centre $x_c = 0{,}004$ mm et $y_c = -0{,}004$ mm.
2. **Écarts.** $e_1 = +0{,}5$ µm, $e_2 = -0{,}5$ µm, $e_3 = +0{,}5$ µm, $e_4 = -0{,}5$ µm.
3. **Lecture.** Non, pas avec ces seuls points. Les écarts font penser à un ovale, mais ils sont plus petits que la répétabilité de 1,5 µm. De plus, avec 4 points, ils alternent toujours + et −.

Le centre est décalé de $\sqrt{4^2 + 4^2} \approx 5{,}7$ µm. C'est la position de la pièce dans le repère, pas un défaut de forme. Pour juger la forme, il faut palper plus de points et répéter la mesure.

::: demonstration

**Données.** $r_1 = 25{,}004$ ; $r_2 = 24{,}995$ ; $r_3 = 24{,}996$ ; $r_4 = 25{,}003$ mm, aux angles 0°, 90°, 180° et 270° ; répétabilité $s = 1{,}5$ µm.

**On cherche.** Le cercle des moindres carrés et les écarts des points.

**Raisonnement.** Démonstration directe : on applique les formules admises, et on simplifie l'écart avec les lettres avant de remplacer.

**Étape 1, l'écart à 0°.** Le cosinus vaut 1 et le sinus 0 : le cercle passe à $R + x_c$.

:::: calcul L'écart du premier point
- [3] On remplace $R$ et $x_c$ par leurs formules :

  $$e_1 = r_1 - \frac{r_1 + r_2 + r_3 + r_4}{4} - \frac{r_1 - r_3}{2}$$

- [4] On met tout sur 4. Le coefficient de $r_1$ est $4 - 1 - 2 = 1$, celui de $r_3$ est $-1 + 2 = 1$, ceux de $r_2$ et $r_4$ valent $-1$.
- [1] Résultat :

  $$e_1 = \frac{r_1 - r_2 + r_3 - r_4}{4}$$

::::

**Étape 2, les autres écarts.** Le même calcul donne, à 90°, 180° et 270° :

$$e_2 = -e_1 \qquad e_3 = e_1 \qquad e_4 = -e_1$$

Les signes alternent donc toujours, quelles que soient les quatre distances.

**Étape 3, le cercle en nombres.** On fait la moyenne des quatre distances :

$$R = \frac{25{,}004 + 24{,}995 + 24{,}996 + 25{,}003}{4} = \frac{99{,}998}{4} = 24{,}9995 \text{ mm}$$

On fait la demi-différence des points opposés :

$$x_c = \frac{25{,}004 - 24{,}996}{2} = 0{,}004 \qquad y_c = \frac{24{,}995 - 25{,}003}{2} = -0{,}004$$

**Étape 4, les écarts en nombres.**

$$e_1 = \frac{25{,}004 - 24{,}995 + 24{,}996 - 25{,}003}{4} = \frac{0{,}002}{4} = 0{,}0005 \text{ mm}$$

**Conclusion.** Le diamètre vaut 49,999 mm et le centre est décalé d'environ 5,7 µm. Les écarts de ± 0,5 µm sont plus petits que la répétabilité : ils ne prouvent pas un défaut de forme.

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
shift = hypot(center_x, center_y) * UM_PER_MM
print(f"décalage du centre : {shift:.1f} µm".replace(".", ","))
for angle, measured in zip(ANGLES_DEG, RADII_MM):
    phi = radians(angle)
    circle = radius + center_x * cos(phi) + center_y * sin(phi)
    print(f"écart à {angle}° : {fr((measured - circle) * UM_PER_MM)} µm")
```

![Exercice 4 : section palpée en 4 points à 0°, 90°, 180° et 270° ; distances 25,004 ; 24,995 ; 24,996 ; 25,003 mm ; cercle des moindres carrés de diamètre 49,999 mm, centre décalé de (0,004 ; −0,004) mm ; écarts au cercle + 0,5 ; − 0,5 ; + 0,5 ; − 0,5 µm : ovale possible, non prouvé](img/mmt-quatre.svg)

**Sur le graphe.**

- **Cercle gris.** C'est le cercle théorique, centré sur l'origine.
- **Cercle bleu.** C'est le cercle des moindres carrés, décalé de 4 µm en $x$ et de −4 µm en $y$ ; les écarts sont très agrandis.
- **Points.** Les écarts au cercle bleu alternent : dehors à 0° et 180°, dedans à 90° et 270°.
- **Interprétation.** Le calcul sépare la position de la section, donnée par le centre, de sa forme, que renseignent les écarts.

## Exercice 5 — Combien de mesures par pièce ?

**Difficulté : 4/5**

**Énoncé.** On reprend le budget de l'exemple travaillé : $u_{\text{cal}} = 0{,}4$ µm, $s = 1{,}5$ µm, $u_b^2 = 0{,}1125$ µm² (étalon mesuré $N = 20$ fois), $u_w \approx 0$. Chaque pièce de série est maintenant mesurée $n$ fois, de façon indépendante, et l'on garde la moyenne : $u_p = s / \sqrt{n}$.

On contrôle un alésage Ø 50 H6, de tolérance 16 µm, et l'on veut $U$ au plus égal au huitième de la tolérance.

1. Exprimer $U$ en fonction de $n$.
2. Trouver le plus petit $n$ qui donne $U \leq 2$ µm.
3. Peut-on atteindre $U \leq 1$ µm en mesurant plus ?

**Solution**

1. **Formule.** $U(n) = 2\sqrt{0{,}2725 + 2{,}25 / n}$ µm.
2. **Nombre de mesures.** Il faut $2{,}25 / n \leq 0{,}7275$, soit $n \geq 3{,}09$ : $n = 4$, qui donne $U \approx 1{,}83$ µm. Avec 3 mesures, $U \approx 2{,}02$ µm, juste au-dessus.
3. **Limite.** Quand $n$ grandit, $U$ décroît vers $2\sqrt{0{,}2725} \approx 1{,}04$ µm sans jamais l'atteindre : 1 µm est impossible. Il faudrait un meilleur étalon, ou plus de mesures de l'étalon.

::: demonstration

**Données.** $u_{\text{cal}}^2 = 0{,}16$ µm² ; $u_b^2 = 0{,}1125$ µm² ; $s^2 = 2{,}25$ µm² ; $k = 2$ ; objectif $U_{\max} = 16 / 8 = 2$ µm.

**On cherche.** $U(n)$, le plus petit $n$ tel que $U(n) \leq U_{\max}$, et la limite de $U(n)$.

**Raisonnement.** Démonstration directe : on écrit le budget en fonction de $n$, on résout une inéquation, puis on calcule une limite.

**Étape 1, le budget.** Seule la répétabilité dépend de $n$. On note $V_0 = u_{\text{cal}}^2 + u_b^2$ la partie fixe :

$$U(n) = k\sqrt{V_0 + \frac{s^2}{n}}$$

**Étape 2, l'inéquation.** On cherche $n$ tel que $U(n) \leq U_{\max}$.

:::: calcul Isoler n
- [3] Les deux membres sont positifs : on divise par $k$ et on élève au carré :

  $$V_0 + \frac{s^2}{n} \leq \left(\frac{U_{\max}}{k}\right)^2$$

- [4] On retranche $V_0$. Le membre de droite doit rester positif, sinon il n'y a pas de solution :

  $$\frac{s^2}{n} \leq \left(\frac{U_{\max}}{k}\right)^2 - V_0$$

- [1] On multiplie par $n$, positif, puis on divise par le membre de droite :

  $$n \geq \frac{s^2}{(U_{\max}/k)^2 - V_0}$$

::::

**Étape 3, la limite.** Quand $n$ tend vers l'infini, $s^2 / n$ tend vers 0 en décroissant :

$$\lim_{n \to +\infty} U(n) = k\sqrt{V_0}$$

**Étape 4, en nombres.** La partie fixe vaut $V_0 = 0{,}16 + 0{,}1125 = 0{,}2725$ µm² :

$$n \geq \frac{2{,}25}{1 - 0{,}2725} = \frac{2{,}25}{0{,}7275} \approx 3{,}09$$

Le plus petit entier qui convient est 4. On le vérifie :

$$U(3) = 2\sqrt{1{,}0225} \approx 2{,}02 \qquad U(4) = 2\sqrt{0{,}835} \approx 1{,}83$$

La limite vaut :

$$2\sqrt{0{,}2725} \approx 1{,}04 \text{ µm}$$

**Conclusion.** Quatre mesures par pièce suffisent pour $U \leq 2$ µm. Aucune répétition ne descendra sous 1,04 µm, car l'étalon et la correction du biais restent.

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

**Énoncé.** On reprend l'arbre et le budget de l'exemple travaillé. Les pièces arrivent de l'atelier sans attendre, et personne ne relève leur température. On sait seulement qu'elle est comprise entre 16 et 24 °C, alors que l'étalon est à 20 °C. L'acier a pour coefficient de dilatation $\alpha = 11{,}5 \times 10^{-6}$ par °C.

1. Quelle erreur la température peut-elle causer, au plus, sur le diamètre ?
2. On l'ajoute au budget comme une erreur bornée. Que devient $U$ ?
3. Que faire si l'on sait que la pièce est à 24 °C ?

![Exercice 6 : la pièce arrive entre 16 et 24 °C au lieu de 20 °C ; l'erreur de dilatation possible, ± 2,3 µm, ajoutée au budget comme une erreur bornée donne u_w ≈ 1,33 µm, presque autant que la répétabilité ; U passe de ≈ 3,2 à ≈ 4,1 µm](img/mmt-graphe-ex3.svg)

**Solution**

1. **Erreur.** Elle peut atteindre 2,3 µm, dans un sens ou dans l'autre : près des trois quarts de $U$ pour une seule source oubliée.
2. **Budget.** L'incertitude passe de ≈ 3,2 à ≈ 4,1 µm, soit ≈ 30 % de plus.
3. **Température connue.** L'erreur n'est plus inconnue : le diamètre lu est trop grand de 2,3 µm. On retranche 2,3 µm, comme pour un biais, au lieu d'élargir $U$.

La meilleure réponse est de supprimer la cause : laisser la pièce revenir à 20 °C avant de la mesurer.

::: demonstration

**Données.** Diamètre $D = 50$ mm d'acier, $\alpha = 11{,}5 \times 10^{-6}$ par °C ; écart de température d'au plus $\Delta\theta = 4$ °C ; budget de l'exemple, $u_c^2 = 2{,}5225$ µm² ; $k = 2$.

**On cherche.** La dilatation maximale $\Delta D$ et la nouvelle incertitude élargie $U'$.

**Raisonnement.** Démonstration directe : on chiffre la dilatation, on l'ajoute au budget comme une erreur bornée, puis on compare.

**Étape 1, les formules.** La dilatation est proportionnelle au diamètre et à l'écart de température :

$$\Delta D = D \, \alpha \, \Delta\theta$$

L'erreur est comprise entre $-\Delta D$ et $+\Delta D$, sans valeur plus probable qu'une autre. Son incertitude-type est celle d'une loi rectangulaire, démontrée dans le [budget d'incertitude](incertitude-gum-budget.md) :

$$u_w = \frac{\Delta D}{\sqrt{3}}$$

On ajoute son carré à la somme de l'exemple, puis on élargit :

$$U' = k\sqrt{u_c^2 + u_w^2}$$

**Étape 2, la dilatation en nombres.** Avec $D = 50\,000$ µm :

$$\Delta D = 50\,000 \times 11{,}5 \times 10^{-6} \times 4 = 2{,}3 \text{ µm}$$

**Étape 3, le budget en nombres.** L'incertitude-type vaut :

$$u_w = \frac{2{,}3}{\sqrt{3}} \approx 1{,}33 \text{ µm}$$

La somme des carrés devient :

$$2{,}5225 + \frac{2{,}3^2}{3} \approx 4{,}29$$

L'incertitude élargie devient :

$$U' \approx 2\sqrt{4{,}29} \approx 4{,}1 \text{ µm}$$

On compare à l'incertitude sans dilatation :

$$\frac{U'}{U} \approx \sqrt{\frac{4{,}29}{2{,}5225}} \approx 1{,}3$$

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
text = (f"dilatation : {expansion:.1f} µm, u_w = {u_w:.2f} µm\n"
        f"U : de {expanded_before:.1f} à {expanded_after:.1f} µm (+{increase:.0f} %)")
print(text.replace(".", ","))
print(f"part de la température dans u_c² : {temperature_share:.0f} %")
```

**Sur le graphe.**

- **Barre rouge.** La température, presque aussi longue que la barre violette de la répétabilité.
- **Part de la température.** Avec $u_w^2 \approx 1{,}76$ µm² sur ≈ 4,29 µm², elle pèse à elle seule ≈ 41 % de la somme des carrés.
- **Interprétation.** C'est la source la plus facile à supprimer : il suffit de laisser la pièce revenir à 20 °C.

## Exercice 7 — La dérive de la machine au fil de la journée (exercice pivot : planifier les requalifications)

**Difficulté : 5/5**

**Énoncé.** Le programme de l'exemple travaillé a, sans dérive, $u_c^2 = 2{,}5225$ µm². Mais la salle se réchauffe au cours de la journée de travail, de 8 h à 16 h. Toutes les deux heures, le métrologue mesure 20 fois la pièce étalon. Il note le biais $b$, moyenne des 20 mesures moins la valeur certifiée :

| Heure $t$ | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|
| Biais $b$ (µm) | 0,2 | 0,6 | 1,1 | 1,4 | 1,9 |

**Requalifier** la machine, c'est refaire ces 20 mesures et corriger le nouveau biais. Entre deux requalifications, le biais dérive sans être corrigé. On veut garder $U \leq 3{,}5$ µm.

![Exercice 7 : la MMT mesure la pièce étalon à 8, 10, 12, 14 et 16 h ; le biais monte de 0,2 à 1,9 µm à mesure que la salle se réchauffe ; entre deux requalifications espacées de Δ heures, la dérive non corrigée s'accumule](img/mmt-derive.svg)

**Rappel.** [La droite des moindres carrés](../fil-5-algorithmique/moindres-carres.md) $b = v\,t + b_0$ passe par le point moyen $(\bar{t} \,;\, \bar{b})$. Sa pente $v$ vaut $\sum (t_i - \bar{t})(b_i - \bar{b})$ divisé par $\sum (t_i - \bar{t})^2$.

**Rappel.** [Une erreur bornée](incertitude-gum-budget.md) entre $-a$ et $+a$, sans valeur plus probable qu'une autre, suit une loi rectangulaire d'incertitude-type $a / \sqrt{3}$.

1. Calculer la droite des moindres carrés $b = v\,t + b_0$. Quelle vitesse de dérive donne-t-elle ?
2. Entre deux requalifications espacées de $\Delta$ heures, la dérive non corrigée est au plus $v \Delta$. On la traite comme une erreur bornée entre $-v \Delta$ et $+v \Delta$. Écrire $U$ en fonction de $\Delta$.
3. Quel intervalle $\Delta$ maximal garde $U \leq 3{,}5$ µm ? Proposer un planning.

**Solution**

1. **Droite.** $\bar{t} = 12$ h, $\bar{b} = 1{,}04$ µm ; $v = 8{,}4 / 40 = 0{,}21$ µm/h et $b_0 = 1{,}04 - 0{,}21 \times 12 = -1{,}48$ µm. La machine dérive d'environ 0,21 µm par heure.
2. **Budget.** La dérive s'ajoute comme une erreur bornée : $u_d = 0{,}21 \, \Delta / \sqrt{3}$, d'où $U(\Delta) = 2\sqrt{2{,}5225 + (0{,}21 \, \Delta)^2 / 3}$.
3. **Intervalle.** $U \leq 3{,}5$ donne $\Delta \leq 6{,}06$ h. Une seule requalification à 8 h laisserait 8 h de dérive jusqu'à 16 h : $U \approx 3{,}72$ µm, trop. Avec une seconde à 14 h, on ne dépasse jamais 6 h, et $U \approx 3{,}49$ µm au plus.

La marge est mince : 3,49 pour 3,5. La vitesse $v$ vient d'une seule journée. On la contrôle les jours suivants, et on resserre le planning si elle augmente.

**Décision : on requalifie la MMT sur l'étalon à 8 h et à 14 h, et on corrige le biais à chaque fois. L'incertitude reste alors sous 3,5 µm toute la journée.**

::: demonstration

**Données.** Cinq couples $(t \,;\, b)$ ; $u_c^2 = 2{,}5225$ µm² sans dérive ; $k = 2$ ; objectif $U_{\max} = 3{,}5$ µm.

**On cherche.** La vitesse de dérive $v$, la fonction $U(\Delta)$ et l'intervalle maximal.

**Raisonnement.** Démonstration directe : les moindres carrés donnent la vitesse de dérive, la loi rectangulaire la transforme en incertitude-type, puis on résout une inéquation.

**Étape 1, la droite.** D'après le rappel, la pente est :

$$v = \frac{\sum (t_i - \bar{t})(b_i - \bar{b})}{\sum (t_i - \bar{t})^2}$$

La droite passe par le point moyen :

$$b_0 = \bar{b} - v \, \bar{t}$$

**Étape 2, le budget avec dérive.** Une erreur bornée entre $-v \Delta$ et $+v \Delta$ a pour incertitude-type $u_d = v \Delta / \sqrt{3}$. Elle s'ajoute aux autres sources :

$$U(\Delta) = k\sqrt{u_c^2 + \frac{(v \, \Delta)^2}{3}}$$

En réalité, la dérive va dans un seul sens, de 0 à $v \Delta$. La moyenne de son carré est la même, $(v \Delta)^2 / 3$ : le calcul reste valable.

**Étape 3, l'intervalle maximal.** On cherche $\Delta$ tel que $U(\Delta) \leq U_{\max}$.

:::: calcul Isoler Δ
- [3] Les deux membres sont positifs : on divise par $k$ et on élève au carré :

  $$u_c^2 + \frac{v^2 \Delta^2}{3} \leq \left(\frac{U_{\max}}{k}\right)^2$$

- [4] On retranche $u_c^2$, puis on multiplie par $3 / v^2$, positif :

  $$\Delta^2 \leq \frac{3}{v^2} \left[ \left(\frac{U_{\max}}{k}\right)^2 - u_c^2 \right]$$

- [1] On prend la racine, $\Delta$ étant positif :

  $$\Delta \leq \frac{\sqrt{3}}{v} \sqrt{\left(\frac{U_{\max}}{k}\right)^2 - u_c^2}$$

::::

**Étape 4, la droite en nombres.** On fait la moyenne des heures puis des biais :

$$\bar{t} = \frac{60}{5} = 12 \qquad \bar{b} = \frac{5{,}2}{5} = 1{,}04$$

Les écarts des heures valent −4 ; −2 ; 0 ; 2 ; 4. Ceux des biais valent −0,84 ; −0,44 ; 0,06 ; 0,36 ; 0,86. La somme des produits est :

$$3{,}36 + 0{,}88 + 0 + 0{,}72 + 3{,}44 = 8{,}4$$

On divise par la somme des carrés des écarts d'heures :

$$v = \frac{8{,}4}{16 + 4 + 0 + 4 + 16} = \frac{8{,}4}{40} = 0{,}21 \text{ µm/h}$$

L'ordonnée à l'origine vaut :

$$b_0 = 1{,}04 - 0{,}21 \times 12 = -1{,}48 \text{ µm}$$

**Étape 5, l'intervalle en nombres.** Le carré de 3,5 / 2 vaut 3,0625 :

$$\Delta^2 \leq \frac{3 \times (3{,}0625 - 2{,}5225)}{0{,}21^2} = \frac{1{,}62}{0{,}0441} \approx 36{,}7 \qquad \Delta \leq 6{,}06 \text{ h}$$

**Étape 6, les plannings.** On calcule $U$ pour 8 h puis 6 h sans requalification :

$$U(8) = 2\sqrt{2{,}5225 + 0{,}9408} \approx 3{,}72 \qquad U(6) = 2\sqrt{2{,}5225 + 0{,}5292} \approx 3{,}49$$

**Conclusion.** La machine dérive de 0,21 µm/h. Il faut la requalifier au moins toutes les 6 h, par exemple à 8 h et à 14 h, pour garder $U \leq 3{,}5$ µm.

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
covariation = sum((t - mean_t) * (b - mean_b)
                  for t, b in zip(HOURS, BIASES_UM))
variation = sum((t - mean_t) ** 2 for t in HOURS)
slope = covariation / variation
intercept = mean_b - slope * mean_t
print(f"dérive v = {fr(slope)} µm/h, b0 = {fr(intercept)} µm")


def expanded(interval_h):
    return COVERAGE_FACTOR * sqrt(BASE_VARIANCE + (slope * interval_h) ** 2 / 3)


room = (TARGET_UM / COVERAGE_FACTOR) ** 2 - BASE_VARIANCE
max_interval = sqrt(3 * room) / slope
print(f"intervalle maximal : {fr(max_interval)} h")
for interval in (8, 6):
    result = fr(expanded(interval))
    print(f"requalification toutes les {interval} h : U ≈ {result} µm")
```

![Exercice 7 : à gauche, biais mesuré 0,2 ; 0,6 ; 1,1 ; 1,4 ; 1,9 µm à 8, 10, 12, 14 et 16 h, droite des moindres carrés b = 0,21 t − 1,48 ; à droite, U selon l'intervalle Δ entre requalifications : 3,49 µm à 6 h, 3,72 µm à 8 h ; limite 3,5 µm franchie à Δ ≈ 6,06 h](img/mmt-derive-graphe.svg)

**Sur le graphe.**

- **Points et droite, à gauche.** Les cinq biais s'alignent presque sur la droite des moindres carrés, de pente 0,21 µm/h.
- **Courbe violette, à droite.** C'est $U$ selon l'intervalle entre deux requalifications.
- **Tirets rouges.** La limite de 3,5 µm coupe la courbe vers 6,06 h.
- **Points.** 6 h, en vert, est sous la limite ; 8 h, en rouge, au-dessus.
- **Interprétation.** La droite transforme cinq contrôles en une vitesse de dérive, et le budget transforme cette vitesse en un planning de requalification.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Le certificat d'un étalon donne 30,0000 mm ± 1,0 µm, avec un facteur d'élargissement de 2. La MMT le mesure 20 fois et trouve 30,0012 mm en moyenne. Quel est le biais ? Quelle est l'incertitude-type de l'étalon ?
2. Un budget contient trois incertitudes-types : 1 µm, 2 µm et 2 µm. Quelle est l'incertitude élargie, avec un facteur 2 ?
3. La répétabilité d'un programme est de 2,0 µm. On mesure chaque pièce 16 fois et on garde la moyenne. Que devient cette part de l'incertitude ?
4. On palpe 3 points sur une section, et tous les écarts au cercle calculé sont nuls. La section est-elle ronde ?
5. Cette question vient du cours sur le budget d'incertitude. Une erreur est comprise entre −3 et +3 µm, sans valeur plus probable qu'une autre. Quelle est son incertitude-type ?

**Solution**

1. **1,2 µm et 0,5 µm.** Le biais est 30,0012 − 30,0000. L'incertitude du certificat se divise par 2. À revoir : [Exemple travaillé](#exemple-travaille).
2. **6 µm.** La somme des carrés vaut 1 + 4 + 4 = 9, sa racine 3, et 2 × 3 = 6. À revoir : [L'incertitude par comparaison à un étalon](#l-incertitude-par-comparaison-a-un-etalon).
3. **0,5 µm.** On divise 2,0 par la racine de 16, soit 4. À revoir : [Moyenner pour réduire la répétabilité](#moyenner-pour-reduire-la-repetabilite).
4. **On ne peut pas le dire.** Un cercle passe toujours par 3 points non alignés : les écarts sont nuls quelle que soit la forme. À revoir : [Le cercle des moindres carrés](#le-cercle-des-moindres-carres).
5. **1,7 µm environ.** On divise 3 par la racine de 3. À revoir : [Budget d'incertitude](incertitude-gum-budget.md).

## L'essentiel

- Une MMT palpe des points et calcule la forme des moindres carrés. Le nombre et la place des points décident des défauts qu'elle voit.
- Biais mesuré sur l'étalon, à retrancher de chaque lecture :
  - $\boldsymbol{b = \bar{m} - m_{\text{cert}}}$
- Incertitude élargie, avec un facteur $k$ de 2 pour environ 95 % :
  - $\boldsymbol{U = k \sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}}$
- Répétabilité quand on garde la moyenne de $n$ mesures indépendantes de la pièce :
  - $\boldsymbol{u_p = \frac{s}{\sqrt{n}}}$
- L'erreur du constructeur (ISO 10360) décrit la machine seule ; l'incertitude d'un contrôle se mesure sur une pièce étalon (ISO 15530-3).
- Une température connue se corrige ; une température inconnue entre dans le budget, et peut y peser lourd.
- À quoi cela sert : régler un programme de contrôle, choisir le nombre de mesures, planifier les requalifications.
- Image mentale : trois points posés sur trois bosses. Le cercle calculé est parfait, la pièce ne l'est pas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Comprendre le diamètre affiché | deux fois le rayon du cercle des moindres carrés | Les formules |
| Voir un défaut de forme | plus de points, bien répartis ; se méfier de 3 ou 4 points | Les formules, exercice 4 |
| Énoncer une mesure de série | lecture − biais, puis $\pm U$, et comparer les deux bornes à la tolérance | Exercice 1 |
| Vérifier la machine | écart sur étalon $\leq E$ (ISO 10360), à la longueur de l'étalon | Exercice 2 |
| Chiffrer l'incertitude d'un programme | $U = k\sqrt{u_{\text{cal}}^2 + u_p^2 + u_b^2 + u_w^2}$ : étalon, répétabilité, biais, différences entre pièce et étalon | Exemple travaillé |
| Choisir un programme | comparer $U$, et le rapport tolérance / $U$ | Exercice 3 |
| Choisir le nombre de mesures par pièce | plus petit $n$ tel que $U(n)$ ne dépasse pas l'objectif, avec $u_p = s / \sqrt{n}$ | Exercice 5 |
| Traiter la température | connue : corriger $\Delta D = D\,\alpha\,\Delta\theta$ ; inconnue : $u_w = \Delta D / \sqrt{3}$ | Exercice 6 |
| Planifier les requalifications | vitesse de dérive $v$ par moindres carrés, puis $u_d = v \Delta / \sqrt{3}$, avec $\Delta$ la durée entre deux requalifications | Exercice 7 |

# Ressources et liens

## Sources du cours

- [BIPM, *Guide pour l'expression de l'incertitude de mesure*, document 100 de 2008](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) : preuves « D'où viennent les termes de U » et « L'écart type d'une moyenne ».
- [Xavier Gendre, *Introduction à la statistique exploratoire*, université de Toulouse, 2012](https://www.math.univ-toulouse.fr/~xgendre/ens/l3sid/StatExplo.pdf) : preuve « Le meilleur rayon est la moyenne des distances ».
- [Craig Shakarji, *Least-Squares Fitting Algorithms of the NIST Algorithm Testing System*, 1998](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821955) : la somme à minimiser pour un cercle, et sa recherche par essais successifs (en anglais).
- [ISO 15530-3:2011, incertitude de mesure sur MMT avec des pièces étalonnées](https://www.iso.org/fr/standard/53627.html) : les quatre incertitudes-types et les 20 mesures au moins, lues dans l'[extrait public de la norme](https://cdn.standards.iteh.ai/samples/53627/ca714ef0592c46efa6095076a893bf06/ISO-15530-3-2011.pdf).

## Vidéos et liens

- [Vidéo — IUT Acy Métrologie : 0 MMT Choix palpeur](https://youtu.be/GEU3qcOy7D0)
- [Vidéo — IUT Acy Métrologie : 3 MMT Palpage plan](https://youtu.be/94PmyrsXDkY)
- [Vidéo — IUT Acy Métrologie : 4 MMT Palpage cylindre](https://youtu.be/1WLm0nieZDc)
- [YouTube — machine à mesurer tridimensionnelle, principe](https://www.youtube.com/results?search_query=machine+%C3%A0+mesurer+tridimensionnelle+MMT+principe)
- [YouTube — stratégie de palpage sur MMT](https://www.youtube.com/results?search_query=strat%C3%A9gie+de+palpage+MMT+m%C3%A9trologie)
- [Wikipédia, machine à mesurer tridimensionnelle](https://fr.wikipedia.org/wiki/Machine_%C3%A0_mesurer_tridimensionnelle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
