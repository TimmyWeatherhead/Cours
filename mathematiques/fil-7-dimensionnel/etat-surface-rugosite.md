---
id: Timmy-MAT-DIM-ESUR-001
titre: État de surface et rugosité : Ra, Rz et ce qu'ils changent
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, état de surface, rugosité, Ra, Rz, Rq, rugosimètre, procédé]
ordre: 7
resume: Vue de très près, une surface usinée est un relief de sillons et de creux. Le rugosimètre en relève le profil, que l'on résume par Ra, la hauteur moyenne des écarts, et Rz, la hauteur des pics et des creux. Ces paramètres décident du frottement, de l'étanchéité et de la durée de vie, et ils imposent le procédé de finition.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [intégrales](../fil-1-linearite/integrales.md) (fil 1) · [écart type](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · **Sert à** : [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources de 1re année R1.07 et R2.08 « Métrologie » et R1.03, R2.04 « Mathématiques appliquées et outils scientifiques » ; le contenu détaillé de ces fiches n'a pas été relu : la place de l'état de surface et du rugosimètre en métrologie reste à confirmer · la valeur moyenne d'une fonction est au programme de spécialité de terminale (BO spécial n° 8 du 25 juillet 2019), partie « Calcul intégral »

# Ce que la notion représente

## Un relief invisible à l'œil

<!-- zone-niveau relief-microscopique : Terminale → BAC+2 -->
::: niveau Terminale
Sur un arbre de transmission, la **portée** est la partie qui reçoit un roulement ; on la finit par **rectification**, à la meule. Elle paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques **micromètres**.

Un micromètre, noté µm, vaut un millième de millimètre : $1 \text{ µm} = 0{,}001 \text{ mm} = 10^{-6} \text{ m}$. C'est l'ordre de grandeur des tolérances de l'arbre : son diamètre Ø 50 g6 n'a droit qu'à 16 µm, soit 0,016 mm, d'écart entre la plus petite et la plus grande cote permises. Le relief compte donc autant que la cote.

L'**état de surface** décrit ce relief. Deux arbres au même diamètre peuvent avoir des états de surface dix fois différents : l'un tournera des années dans son roulement, l'autre grippera.
:::

::: niveau BAC+1
Une portée d'arbre rectifiée paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques micromètres ($1 \text{ µm} = 10^{-3} \text{ mm}$). C'est l'ordre de grandeur de l'intervalle de tolérance de l'arbre Ø 50 g6, 16 µm : le relief se mesure avec les mêmes moyens de métrologie que les cotes.

L'**état de surface** décrit ce relief. Deux arbres au même diamètre peuvent avoir des états de surface dix fois différents : l'un tournera des années dans son roulement, l'autre grippera.
:::

::: niveau BAC+2
Une portée d'arbre rectifiée paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques micromètres. L'**état de surface** décrit ce relief. Deux arbres au même diamètre peuvent avoir des états de surface dix fois différents : l'un tournera des années dans son roulement, l'autre grippera.
:::

::: facile
Une pièce semble lisse.
Au microscope, on voit des creux et des pics.
Ces creux et ces pics sont très petits.
L'**état de surface** décrit ce relief.
:::

## Du relief au profil, puis à deux nombres

<!-- zone-niveau profil-courbe : Terminale → BAC+2 -->
::: niveau Terminale
Le **rugosimètre** promène une pointe très fine, le **palpeur**, le long d'une ligne de la surface, sur 4 mm. À chaque position $x$, en millimètres, il enregistre la hauteur $y$ du relief, en micromètres. On obtient une fonction $x \mapsto y(x)$ définie sur l'intervalle $[0 ; 4]$ ; sa courbe s'appelle le **profil**.

Attention aux deux unités : l'abscisse est en millimètres, l'ordonnée en micromètres, mille fois plus petits. Le dessin du profil agrandit donc énormément les hauteurs. Sur la portée de l'exemple, la courbe reste entre −2,8 µm et +2,4 µm.
:::

::: niveau BAC+1
Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface, sur la longueur d'évaluation $L = 4$ mm. Il enregistre la hauteur $y$ du relief, en µm, en fonction de la position $x$, en mm : c'est le **profil**, une fonction $y$ définie sur $[0 ; L]$.

Les deux axes n'ont pas la même unité, le µm étant mille fois plus petit que le mm : pour voir le relief, on dessine les hauteurs à une échelle bien plus grande que les longueurs.
:::

::: niveau BAC+2
Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface. Il enregistre la hauteur $y$ du relief en fonction de la position $x$ : c'est le **profil**.
:::

<!-- zone-niveau resume-ra-rz : Terminale → BAC+2 -->
::: niveau Terminale
On ne garde pas toute la courbe : on la résume par deux nombres. On trace d'abord la **ligne moyenne**, l'horizontale $y = 0$ placée de sorte que le profil ait autant d'aire au-dessus qu'en dessous.

- **Ra.** C'est la **valeur moyenne**, sur $[0 ; 4]$, de la fonction $x \mapsto |y(x)|$, la distance entre le profil et la ligne moyenne. La valeur moyenne d'une fonction est au programme de spécialité de Terminale, avec le calcul intégral : $R_a = \dfrac{1}{4} \displaystyle\int_0^{4} |y(x)| \, \mathrm{d}x$.
- **Aire.** Comme $|y|$ est positive, l'intégrale est l'aire entre la courbe de $|y|$ et l'axe des abscisses ; Ra est la hauteur du rectangle de longueur 4 qui a la même aire. Sur la portée de l'exemple, le rugosimètre affiche $R_a = 0{,}74$ µm.
- **Rz.** Il regarde les extrêmes. On coupe les 4 mm en 5 tronçons de 0,8 mm ; dans chacun, on ajoute la hauteur du plus haut pic et la profondeur du plus profond creux, puis on fait la moyenne des 5 résultats. Sur l'exemple, les 5 hauteurs, arrondies au dixième, ont pour somme 20,6 µm : $R_z \approx 20{,}6 / 5 = 4{,}12$, soit $R_z \approx 4{,}1$ µm.

Le dessin de définition de la pièce impose la valeur à ne pas dépasser avec un symbole en forme de racine carrée : √ Ra 0,8 veut dire « Ra au plus 0,8 µm ».

Ce symbole relève du dessin technique, pas des mathématiques : il n'est ni au programme de mathématiques du lycée, ni à celui de la spécialité « Ingénierie, innovation et développement durable » (2I2D) de STI2D, qui ne parlent pas d'état de surface. Ici, il suffit de savoir le lire comme ci-dessus.
:::

::: niveau BAC+1
On ne garde pas toute la courbe : on la résume par des paramètres. **Ra** est la valeur moyenne de $|y|$ sur $[0 ; L]$, calculée par une intégrale.

**Rz** est la moyenne, sur 5 sections de 0,8 mm, de la hauteur du plus haut pic plus la profondeur du plus profond creux. Sur la portée de l'exemple, $R_a = 0{,}74$ µm et $R_z \approx 4{,}1$ µm. Le plan impose ces paramètres avec un symbole en forme de racine carrée, par exemple √ Ra 0,8.
:::

::: niveau BAC+2
On ne garde pas toute la courbe : on la résume par des paramètres, surtout **Ra** et **Rz**, que le plan impose avec un symbole en forme de racine carrée.
:::

```mermaid
flowchart TB
    S["Surface usinée :<br/>sillons, creux, pics"] --> P["Profil y(x)<br/>relevé au rugosimètre"]
    P --> A["Ra : hauteur<br/>moyenne des écarts"]
    P --> Z["Rz : hauteur<br/>pic + creux"]
    A --> F["Fonction : frottement,<br/>étanchéité, fatigue"]
    Z --> F
```

::: facile
Un **rugosimètre** passe une pointe fine sur la pièce.
Il dessine la hauteur du relief : c'est le **profil**.
On résume ce profil avec 2 nombres.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| profil | hauteur du relief le long d'une ligne | courbe $y(x)$ en µm |
| ligne moyenne | droite qui partage le profil en aires égales dessus et dessous | $y = 0$ |
| longueur de base $\lambda_c$ | longueur d'une section, aussi longueur du filtre | 0,8 mm |
| longueur d'évaluation | longueur totale exploitée, 5 sections en général | 4 mm |
| Ra | hauteur moyenne des écarts à la ligne moyenne | 0,74 µm |
| Rz | moyenne, sur les 5 sections, de la hauteur pic + creux | ≈ 4,1 µm |
| Rq | moyenne quadratique des écarts, l'écart type du profil | 0,91 µm |

> **À retenir** : Ra est une moyenne, il lisse les extrêmes ; Rz mesure les pics et les creux. Deux profils de même Ra peuvent avoir des Rz très différents : Ra seul ne suffit pas à décrire une surface.

![Du relief au profil : 1. la portée d'un arbre semble lisse ; à la loupe, le palpeur du rugosimètre suit une ligne de la surface. 2. Le profil relevé y(x), en micromètres, sur les 2 premiers millimètres des 4 mm ; les écarts au profil moyen sont coloriés ; Ra est la hauteur moyenne de ces écarts, ici 0,74 µm](img/rug-profil.svg)

# Les formules

## Ra, une moyenne d'aire

On place la ligne moyenne en $y = 0$. Sur la longueur d'évaluation $L$, Ra est la valeur moyenne de $|y|$, calculée par une [intégrale](../fil-1-linearite/integrales.md) :

$$R_a = \frac{1}{L} \int_0^{L} |y(x)| \, \mathrm{d}x$$

**Ce que cela représente.**

- **Données.** Le profil $y(x)$ sur la longueur $L$, ligne moyenne en $y = 0$.
- **Méthode.** On met bout à bout les aires coloriées, au-dessus comme en dessous : $A = \int_0^L |y(x)| \, \mathrm{d}x$.
- **Résultat.** $R_a = A / L$ : la hauteur du rectangle de longueur $L$ qui a la même aire.
- **Interprétation.** Sans la valeur absolue, les aires au-dessus et en dessous s'annuleraient, et l'on trouverait toujours 0 : c'est la définition même de la ligne moyenne.

## Rq, l'écart type du profil

Si l'on prend la moyenne des carrés au lieu des valeurs absolues, on obtient Rq, qui est l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) des hauteurs du profil :

$$R_q = \sqrt{\frac{1}{L} \int_0^{L} y(x)^2 \, \mathrm{d}x}$$

**Ce que cela représente.**

- **Données.** Un pic de 10 µm et un écart de 1 µm.
- **Méthode.** On compare leurs poids : $10 / 1 = 10$ dans Ra, $10^2 / 1^2 = 100$ dans Rq.
- **Résultat.** $R_q \geq R_a$ toujours ; pour un profil d'usinage courant, $R_q \approx 1{,}25\,R_a$.
- **Interprétation.** Les carrés donnent plus de poids aux grands écarts : Rq voit les pics que Ra écrase.

## Rz, la hauteur pic + creux

On découpe la longueur d'évaluation en 5 sections. Dans chaque section $i$, on additionne la hauteur $Z_{p,i}$ du plus haut pic et la profondeur $Z_{v,i}$ du plus profond creux, mesurées depuis la ligne moyenne. Rz est la moyenne de ces 5 hauteurs :

$$R_z = \frac{1}{5} \sum_{i=1}^{5} \left( Z_{p,i} + Z_{v,i} \right)$$

**Ce que cela représente.**

- **Données.** Les 5 hauteurs de l'exemple, arrondies au dixième : 3,8 ; 4,8 ; 3,5 ; 4,6 et 3,9 µm.
- **Méthode.** On fait leur moyenne : $R_z = (3{,}8 + 4{,}8 + 3{,}5 + 4{,}6 + 3{,}9) / 5$.
- **Résultat.** $R_z \approx 20{,}6 / 5 \approx 4{,}1$ µm, à cause des hauteurs arrondies.
- **Interprétation.** Pour des surfaces usinées courantes, Rz vaut de 4 à 7 fois Ra ; un rapport bien plus grand signale des pics ou des rayures isolés.

![Rz sur 5 sections de 0,8 mm : dans chaque section, on additionne le plus haut pic et le plus profond creux, mesurés depuis la ligne moyenne ; Rz est la moyenne des 5 hauteurs, ici ≈ 4,1 µm, pour un Ra de 0,74 µm](img/rug-rz.svg)

## Chaque procédé a sa plage de Ra

**Sur le schéma.**

- **Échelle.** Elle est logarithmique : chaque graduation double la précédente, comme les valeurs normalisées de Ra (0,1 ; 0,2 ; 0,4 ; 0,8 ; 1,6 ; 3,2 ; 6,3 µm).
- **Procédés.** Le tournage courant donne de 1,6 à 6,3 µm ; la rectification de 0,2 à 0,8 µm ; le rodage et le polissage descendent sous 0,2 µm.
- **Interprétation.** Exiger un Ra, c'est donc choisir le procédé de finition.

![Ordres de grandeur de Ra selon le procédé, sur une échelle logarithmique : rodage et polissage 0,05 à 0,2 µm ; rectification 0,2 à 0,8 µm ; tournage et fraisage fins 0,8 à 1,6 µm ; électroérosion 1,6 à 4 µm ; tournage et fraisage 1,6 à 6,3 µm](img/rug-procedes.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $y(x)$ | hauteur du profil à la position $x$ | en µm, $x$ en mm |
| $L$ | longueur d'évaluation | 4 mm, soit 5 × 0,8 mm |
| $\lambda_c$ | longueur de base (filtre) | 0,8 mm |
| $R_a$ | moyenne des $\lvert y \rvert$ | 0,74 µm |
| $R_q$ | moyenne quadratique, écart type du profil | 0,91 µm |
| $Z_{p,i}$, $Z_{v,i}$ | plus haut pic, plus profond creux de la section $i$ | ≈ 2,1 et ≈ 1,7 µm (section 1) |
| $R_z$ | moyenne des 5 hauteurs pic + creux | ≈ 4,1 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Tolérancement<br/>ISO 1101 (Tle)"] --> R["État de surface :<br/>Ra, Rz (BUT)"]
    I["Intégrale,<br/>valeur moyenne (fil 1)"] --> R
    E["Moyenne,<br/>écart type (fil 4)"] --> R
    R --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Après la taille ([cotes](tolerances-cotes-limites.md)) et la géométrie ([ISO 1101](tolerancement-geometrique-iso-1101.md)), l'état de surface descend à la plus petite échelle du plan. Ra est la valeur moyenne d'une fonction, calculée par une [intégrale](../fil-1-linearite/integrales.md) ; Rq est l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) du profil, exactement comme pour une série de mesures.

La rugosité gêne aussi la mesure : une bille de palpeur de MMT de quelques millimètres « survole » les creux et ne voit que les sommets. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) en tiendra compte dans le choix du palpeur et du nombre de points.

# Exemple travaillé

**La portée de roulement de l'arbre.** Sur l'arbre Ø 50 g6 du fil rouge, la portée qui reçoit la bague intérieure du roulement porte le symbole √ Ra 0,8 sur le plan. On la contrôle au rugosimètre.

**Étape 1, pourquoi 0,8 µm.** Une portée tournée à Ra 3,2 µm garde des pics qui s'écrasent au montage et pendant le rodage. Sur un arbre tourné, le diamètre utile peut perdre 2 à 4 µm, soit jusqu'au quart de la tolérance g6 de 16 µm.

Une portée polie à Ra 0,1 coûterait beaucoup plus cher sans gain pour un roulement. Ra 0,8 est le compromis, obtenu par **rectification**.

**Étape 2, les conditions de mesure.** Pour un Ra attendu entre 0,1 et 2 µm, la norme fixe la longueur de base $\lambda_c = 0{,}8$ mm, et la longueur d'évaluation :

$$L = 5 \times 0{,}8 = 4 \text{ mm}$$

**Étape 3, Ra.** Le rugosimètre calcule l'intégrale sur les 4 mm et affiche $R_a = 0{,}74$ µm. Comme $0{,}74 \leq 0{,}8$, la portée est conforme.

**Étape 4, Rz pour vérifier.** Il affiche aussi $R_z \approx 4{,}1$ µm :

:::: calcul Rapport Rz / Ra de la portée
- [3] On compare les deux paramètres par leur quotient :

  $$\frac{R_z}{R_a}$$

- [4] On garde Rz avec deux décimales, calculé sur les hauteurs arrondies au dixième : $R_z \approx 20{,}6 / 5 = 4{,}12$ µm.
- [2] On remplace par les valeurs :

  $$\frac{R_z}{R_a} \approx \frac{4{,}12}{0{,}74}$$

- [4] La division donne 5,56…, que l'on arrondit au dixième.
- [1] Résultat :

  $$\frac{R_z}{R_a} \approx 5{,}6$$

::::

Le rapport est dans la plage habituelle de 4 à 7 : pas de pic isolé. Si l'on avait trouvé $R_z = 20$ µm avec le même Ra, une rayure ou une bavure aurait échappé à Ra.

![Exemple : profil relevé sur la portée de roulement, 4 mm en 5 sections de 0,8 mm ; Ra = 0,74 µm, sous la limite 0,8 µm ; Rz ≈ 4,1 µm, soit ≈ 5,6 fois Ra : pas de pic isolé](img/rug-graphe-ex.svg)

**Sur le graphe.**

- **Profil bleu.** Il oscille autour de la ligne moyenne, entre −2,8 et +2,4 µm.
- **Tirets gris.** Ils marquent les 5 sections de 0,8 mm.
- **Aires coloriées.** Entre le profil et la ligne moyenne, elles donnent Ra.
- **Interprétation.** Aucune pointe ne sort nettement des autres : le rapport Rz / Ra le confirme.

# Pièges classiques

> **Piège classique** : croire que Ra mesure la profondeur des sillons. Ra est une moyenne : une ondulation douce et une surface lisse marquée de rares pointes profondes peuvent avoir le même Ra. Pour voir les extrêmes, on regarde Rz ou le profil lui-même.

> **Piège n°2** : comparer deux Ra mesurés dans des conditions différentes. Le rugosimètre filtre les grandes ondulations avec la longueur de base $\lambda_c$ ; changer $\lambda_c$ ou la longueur d'évaluation change le Ra affiché. Un Ra n'a de sens qu'avec ses conditions de mesure.

> **Piège n°3** : exiger une surface très fine « par sécurité ». Ra 0,1 partout au lieu de Ra 0,8 impose un polissage coûteux, et une surface trop lisse retient mal l'huile : elle peut gripper. L'état de surface se choisit pour la fonction, comme une tolérance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ra à partir de dix hauteurs

**Difficulté : 1/5**

**Énoncé.** Le rugosimètre relève dix hauteurs régulièrement espacées sur une portée, en µm, déjà comptées depuis la ligne moyenne : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3.

1. Vérifier que la moyenne des hauteurs est nulle.
2. Calculer Ra comme la moyenne des valeurs absolues.
3. La portée respecte-t-elle √ Ra 0,8 ?

**Solution**

1. **Moyenne.** Les hauteurs positives totalisent 4,3 µm, les négatives −4,3 µm : la moyenne vaut 0. C'est bien la ligne moyenne.
2. **Ra.** La somme des valeurs absolues vaut 8,6 µm, donc $R_a = 8{,}6 / 10 = 0{,}86$ µm.
3. **Verdict.** $0{,}86 > 0{,}8$ : la portée n'est pas conforme.

::: demonstration

**Données.** Dix hauteurs, en µm : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3 ; limite Ra 0,8 µm.

**On cherche.** La moyenne des hauteurs, puis Ra.

**Raisonnement.** Démonstration directe : pour des points régulièrement espacés, la valeur moyenne de $|y|$ sur la longueur se remplace par la moyenne des $|y_k|$.

**Étape 1, la moyenne des hauteurs.** On regroupe les positives puis les négatives :

$$1{,}4 + 0{,}6 + 1{,}1 + 0{,}9 + 0{,}3 = 4{,}3$$

Les négatives donnent la même somme au signe près :

$$-0{,}9 - 1{,}5 - 0{,}4 - 1{,}2 - 0{,}3 = -4{,}3$$

Le total est nul, donc la moyenne aussi.

**Étape 2, Ra.** On ajoute les valeurs absolues, soit $4{,}3 + 4{,}3 = 8{,}6$, puis on divise par le nombre de points :

$$R_a = \frac{8{,}6}{10} = 0{,}86 \text{ µm}$$

**Conclusion.** $R_a = 0{,}86$ µm, au-dessus de la limite 0,8 µm : la portée est refusée.

:::

```python run
HEIGHTS_UM = [1.4, -0.9, 0.6, -1.5, 1.1, -0.4, 0.9, -1.2, 0.3, -0.3]
RA_LIMIT_UM = 0.8

mean_height = sum(HEIGHTS_UM) / len(HEIGHTS_UM)
ra = sum(abs(height) for height in HEIGHTS_UM) / len(HEIGHTS_UM)
verdict = "conforme" if ra <= RA_LIMIT_UM else "non conforme"
print(f"moyenne des hauteurs : {abs(mean_height):.2f} µm".replace(".", ","))
print(f"Ra = {ra:.2f} µm".replace(".", ","))
print(f"√ Ra 0,8 : {verdict}")
```

![Exercice 1 : dix hauteurs relevées depuis la ligne moyenne : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3 µm ; leurs valeurs absolues ont pour moyenne Ra = 0,86 µm, au-dessus de la limite 0,8 µm](img/rug-dix.svg)

**Sur le graphe.**

- **Barres bleues.** Ce sont les dix hauteurs, au-dessus et en dessous de la ligne moyenne.
- **Tirets violets.** Ils sont à ± 0,86 µm : c'est Ra.
- **Tirets rouges.** Ils marquent la limite ± 0,8 µm, un peu plus serrée.
- **Interprétation.** Ra est la hauteur moyenne des barres, mesurée sans tenir compte de leur sens.

## Exercice 2 — Un profil en dents de scie

**Difficulté : 2/5**

Un profil a la forme d'une dent de scie régulière : crêtes à +6 µm, creux à −6 µm, droites entre les deux, une période de 0,2 mm. Calculer Ra et Rz.

**Solution**

$R_a = 3$ µm et $R_z = 12$ µm, soit $R_z = 4 R_a$, dans la plage habituelle.

::: demonstration

**Données.** Profil triangulaire de crêtes à +6 µm et de creux à −6 µm, période 0,2 mm.

**Raisonnement.** Démonstration directe : on calcule l'intégrale de $|y|$ sur un motif qui se répète, puis on lit Rz.

On note $c = 6$ µm la hauteur de crête et $p = 0{,}2$ mm la période. Par symétrie, la ligne moyenne est $y = 0$. Sur un quart de période, de 0 à $p/4 = 0{,}05$ mm, $|y|$ monte en ligne droite de 0 à $c$. L'intégrale est l'aire d'un triangle de base $p/4$ et de hauteur $c$ :

$$\int_0^{p/4} |y| \, \mathrm{d}x = \frac{1}{2} \times \frac{p}{4} \times c = \frac{0{,}05 \times 6}{2} = 0{,}15 \text{ µm·mm}$$

Le profil répète ce triangle sur chaque quart de période, donc la moyenne sur tout le profil est la moyenne sur un quart :

$$R_a = \frac{4}{p} \times \frac{1}{2} \times \frac{p}{4} \times c = \frac{c}{2} = \frac{0{,}15}{0{,}05} = 3 \text{ µm}$$

Chaque section de 0,8 mm contient quatre périodes, donc une crête à $+c$ et un creux à $-c$ :

$$R_z = c + c = 2c = 6 + 6 = 12 \text{ µm}$$

**Conclusion.** $R_a = 3$ µm, la moitié de la crête, et $R_z = 12$ µm.

:::

```python run
SAMPLE_COUNT = 100_000
PROFILE_LENGTH_MM = 1.0
PERIOD_MM = 0.2
CREST_UM = 6.0
MIDDLE_OF_PERIOD = 0.5  # crête au milieu de la période

heights_um = []
for index in range(SAMPLE_COUNT):
    position_mm = index / SAMPLE_COUNT * PROFILE_LENGTH_MM
    # position dans la période, de 0 à 1
    phase = position_mm % PERIOD_MM / PERIOD_MM
    distance_to_middle = abs(phase - MIDDLE_OF_PERIOD)
    # dent de scie : −6 aux bords de la période, +6 au milieu
    height_um = CREST_UM * (1 - 4 * distance_to_middle)
    heights_um.append(height_um)

# par symétrie, la ligne moyenne est y = 0
ra = sum(abs(height) for height in heights_um) / SAMPLE_COUNT
rz = max(heights_um) - min(heights_um)
print(f"Ra = {ra:.2f} µm")
print(f"Rz = {rz:.1f} µm")
```

![Exercice 2 : profil triangulaire de crêtes à +6 µm et de creux à −6 µm ; les écarts au profil moyen forment des triangles ; leur hauteur moyenne vaut la moitié de la crête : Ra = 3 µm ; Rz = 6 + 6 = 12 µm](img/rug-graphe-ex1.svg)

**Sur le graphe.**

- **Triangles coloriés.** Entre la dent de scie et la ligne moyenne, leur hauteur moyenne vaut 3 µm, la moitié de la crête.
- **Tirets violets.** Ils sont à ± 3 µm : c'est Ra.
- **Flèche orange.** Elle couvre toute la hauteur, de −6 à +6 µm : c'est Rz.
- **Interprétation.** Pour un profil triangulaire, Ra vaut exactement la moitié de la crête.

## Exercice 3 — Même Ra, surfaces différentes

**Difficulté : 3/5**

Deux profils ont pratiquement le même Ra, ≈ 1 µm. Le profil A est une sinusoïde d'amplitude $\pi/2 \approx 1{,}57$ µm et de période 1 mm. Le profil B est lisse sur 95 % de sa longueur, avec une pointe triangulaire de 21 µm de haut, large de 0,05 mm, chaque millimètre.

Calculer Rq et Rz pour chacun. Les deux profils se répètent chaque millimètre : on prend ici pour Rz la hauteur entre le plus haut pic et le plus profond creux sur une période de 1 mm. Quel profil est le plus dangereux pour un joint ?

**Solution**

Pour A, $R_q \approx 1{,}11$ µm et $R_z \approx 3{,}1$ µm ; pour B, $R_q \approx 2{,}66$ µm et $R_z = 21$ µm, près de sept fois plus. Les carrés de Rq donnent tout leur poids aux pointes, comme l'écart type voit les valeurs extrêmes qu'une moyenne écrase.

Le profil B est le plus dangereux : ses pointes usent la lèvre d'un joint et amorcent des fissures de fatigue. Ra seul ne les aurait pas montrées.

::: demonstration Le profil sinusoïdal A

**Données.** $y(x) = a \sin\left(\dfrac{2\pi x}{p}\right)$ avec $a = \pi / 2$ µm et $p = 1$ mm.

**Raisonnement.** Démonstration directe par le calcul intégral sur une demi-période, où $y \geq 0$.

La fonction $|y|$ est périodique de période $p/2$, donc sa valeur moyenne sur le profil est sa valeur moyenne sur $[0 ; p/2]$, où $|y| = y$ : l'intégrale divisée par $p / 2$.

$$R_a = \frac{2}{p} \int_0^{p/2} a \sin\left(\frac{2\pi x}{p}\right) \mathrm{d}x$$

Une primitive de $\sin\left(\frac{2\pi x}{p}\right)$ est $-\frac{p}{2\pi} \cos\left(\frac{2\pi x}{p}\right)$ :

$$R_a = \frac{2a}{p} \times \frac{p}{2\pi} \left[ -\cos\left(\frac{2\pi x}{p}\right) \right]_0^{p/2}$$

Le crochet vaut $-\cos \pi + \cos 0 = 2$ :

$$R_a = \frac{2a}{p} \times \frac{p}{2\pi} \times 2 = \frac{2a}{\pi}$$

Avec $a = \pi / 2$, on retrouve le Ra annoncé :

$$R_a = \frac{2}{\pi} \times \frac{\pi}{2} = 1 \text{ µm}$$

Comme $\sin^2 \theta = \frac{1 - \cos 2\theta}{2}$ et que $\cos 2\theta$ a une valeur moyenne nulle sur une période, la moyenne de $\sin^2$ vaut $\frac{1}{2}$ ; donc $R_q^2 = \frac{a^2}{2}$ et :

$$R_q = \frac{a}{\sqrt{2}} = \frac{\pi / 2}{\sqrt{2}} \approx 1{,}11 \text{ µm}$$

La crête est à $+a$ et le creux à $-a$ :

$$R_z = 2a = \pi \approx 3{,}1 \text{ µm}$$

**Conclusion.** Pour le profil A, $R_a = 1$ µm, $R_q \approx 1{,}11$ µm et $R_z = \pi \approx 3{,}1$ µm ; le programme confirme ces valeurs.

:::

::: demonstration Le profil à pointes B

**Données.** Sur une période $\ell = 1$ mm, une pointe triangulaire de hauteur $h = 21$ µm et de base $w = 0{,}05$ mm, et $y = 0$ ailleurs.

**Raisonnement.** Démonstration directe : on place la ligne moyenne, puis on calcule les aires et les moyennes sur une période.

La ligne moyenne est la valeur moyenne $m$ de $y$, aire du triangle divisée par $\ell$ :

$$m = \frac{h w}{2 \ell} = \frac{21 \times 0{,}05}{2 \times 1} = 0{,}525 \text{ µm}$$

Les écarts $y - m$ ont une moyenne nulle, donc l'aire au-dessus de la ligne moyenne égale l'aire en dessous, et $R_a$ vaut deux fois l'aire au-dessus divisée par $\ell$. Au-dessus de $m$ reste le haut de la pointe, un triangle semblable de hauteur $h - m$ et de base $w \frac{h - m}{h}$ :

$$R_a = \frac{2}{\ell} \times \frac{1}{2} \times w \frac{h - m}{h} \times (h - m) = \frac{w (h - m)^2}{h \ell} = \frac{0{,}05 \times 20{,}475^2}{21} \approx 0{,}998 \text{ µm}$$

C'est le Ra ≈ 1 µm de l'énoncé. Pour Rq, l'écart type vérifie $R_q^2 = \overline{y^2} - m^2$. Sur la pointe, $y$ est affine sur chaque moitié de base, donc $\int y^2 \, \mathrm{d}x = 2 \times \frac{w}{2} \times \frac{h^2}{3} = \frac{w h^2}{3}$ :

$$R_q = \sqrt{\frac{w h^2}{3 \ell} - m^2} = \sqrt{\frac{0{,}05 \times 21^2}{3} - 0{,}525^2} = \sqrt{7{,}074\,375} \approx 2{,}66 \text{ µm}$$

Le plus haut pic est à $h - m$ au-dessus de la ligne moyenne, le plus profond creux, la partie lisse, à $m$ en dessous :

$$R_z = (h - m) + m = h = 21 \text{ µm}$$

**Conclusion.** Pour le profil B, $R_a \approx 0{,}998$ µm, soit ≈ 1 µm comme A, mais $R_q \approx 2{,}66$ µm et $R_z = 21$ µm.

:::

```python run
import math

SAMPLE_COUNT = 200_000
PROFILE_LENGTH_MM = 1.0  # une période de A, une pointe de B
AMPLITUDE_A_UM = math.pi / 2
PEAK_HEIGHT_B_UM = 21.0
PEAK_CENTER_B_MM = 0.5
PEAK_HALF_WIDTH_B_MM = 0.025  # pointe large de 0,05 mm


def roughness_parameters(heights_um):
    count = len(heights_um)
    mean_line = sum(heights_um) / count
    deviations = [height - mean_line for height in heights_um]
    ra = sum(abs(deviation) for deviation in deviations) / count
    mean_square = sum(deviation ** 2 for deviation in deviations) / count
    rq = math.sqrt(mean_square)
    # Rz pris sur une période, comme dans l'énoncé
    rz = max(deviations) - min(deviations)
    return round(ra, 2), round(rq, 2), round(rz, 1)


profile_a = []
profile_b = []
for index in range(SAMPLE_COUNT):
    position_mm = index / SAMPLE_COUNT * PROFILE_LENGTH_MM
    angle = 2 * math.pi * position_mm / PROFILE_LENGTH_MM
    profile_a.append(AMPLITUDE_A_UM * math.sin(angle))
    distance_mm = abs(position_mm - PEAK_CENTER_B_MM)
    if distance_mm < PEAK_HALF_WIDTH_B_MM:
        height_um = PEAK_HEIGHT_B_UM * (1 - distance_mm / PEAK_HALF_WIDTH_B_MM)
    else:
        height_um = 0.0
    profile_b.append(height_um)

print("A : Ra, Rq, Rz =", roughness_parameters(profile_a))
print("B : Ra, Rq, Rz =", roughness_parameters(profile_b))
```

![Exercice 3 : deux profils de même Ra ≈ 1 µm ; A, une sinusoïde d'amplitude ≈ 1,57 µm : Rq ≈ 1,11 µm, Rz ≈ 3,1 µm ; B, une surface lisse à 95 % avec une pointe de 21 µm par millimètre : Rq ≈ 2,66 µm, Rz = 21 µm](img/rug-graphe-ex2.svg)

**Sur le graphe.**

- **Échelle.** Les deux profils sont dessinés à la même échelle.
- **Sinusoïde bleue.** Elle reste sous 2 µm.
- **Profil rouge.** Presque plat, il monte à 21 µm à chaque pointe.
- **Interprétation.** Des trois paramètres affichés sous chaque profil, seul Ra est identique.

## Exercice 4 — Une rayure que Ra ne voit pas

**Difficulté : 3/5**

**Énoncé.** La portée d'un joint à lèvre exige Ra ≤ 0,4 µm et Rz ≤ 2,5 µm. Le rugosimètre affiche Ra = 0,35 µm et donne, pour chacune des 5 sections, le plus haut pic $Z_p$ et le plus profond creux $Z_v$, en µm :

| Section | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $Z_p$ | 1,1 | 1,2 | 1,0 | 1,1 | 1,2 |
| $Z_v$ | 1,0 | 0,9 | 1,1 | 1,0 | 4,6 |

1. Calculer Rz. La portée est-elle conforme ?
2. Calculer le rapport Rz / Ra. Que signale-t-il ?
3. Que vaudrait Rz sans la section 5 ?

**Solution**

1. **Rz.** Les hauteurs pic + creux valent 2,1 dans les quatre premières sections et 5,8 dans la cinquième ; $R_z = 14{,}2 / 5 = 2{,}84$ µm, au-dessus de 2,5. Ra est bon, mais la portée est refusée.
2. **Le rapport.** $2{,}84 / 0{,}35 \approx 8{,}1$, au-delà de la plage habituelle de 4 à 7 : un défaut isolé, ici une rayure profonde de 4,6 µm dans la section 5.
3. **Sans la section 5.** Rz vaudrait 2,1 µm, et le rapport $2{,}1 / 0{,}35 = 6$ : une surface saine.

::: demonstration

**Données.** Ra = 0,35 µm ; limites Ra ≤ 0,4 et Rz ≤ 2,5 µm ; les 5 couples $(Z_{p,i} \,;\, Z_{v,i})$ du tableau.

**On cherche.** Rz, le rapport Rz / Ra et le verdict.

**Raisonnement.** Démonstration directe : on applique la formule de Rz section par section, puis on compare le rapport à la plage des surfaces usinées courantes.

**Étape 1, les hauteurs par section.** $Z_{p,i} + Z_{v,i}$ vaut :

$$1{,}1 + 1{,}0 = 2{,}1 \qquad 1{,}2 + 0{,}9 = 2{,}1 \qquad 1{,}0 + 1{,}1 = 2{,}1 \qquad 1{,}1 + 1{,}0 = 2{,}1 \qquad 1{,}2 + 4{,}6 = 5{,}8$$

**Étape 2, Rz.** On fait la moyenne des cinq hauteurs :

$$R_z = \frac{4 \times 2{,}1 + 5{,}8}{5} = \frac{14{,}2}{5} = 2{,}84 > 2{,}5$$

**Étape 3, le rapport.** On divise par Ra :

$$\frac{R_z}{R_a} = \frac{2{,}84}{0{,}35} \approx 8{,}1 > 7$$

**Étape 4, sans la section 5.** Les quatre hauteurs restantes valent toutes 2,1 :

$$\frac{2{,}1}{0{,}35} = 6$$

**Conclusion.** Ra seul aurait accepté la pièce ; Rz la refuse, et le rapport 8,1 désigne un creux isolé, la rayure de la section 5.

:::

```python run
PEAKS_UM = [1.1, 1.2, 1.0, 1.1, 1.2]
VALLEYS_UM = [1.0, 0.9, 1.1, 1.0, 4.6]
RA_UM = 0.35
RA_LIMIT_UM = 0.4
RZ_LIMIT_UM = 2.5
USUAL_RATIO_MAX = 7


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


heights = [peak + valley for peak, valley in zip(PEAKS_UM, VALLEYS_UM)]
rz = sum(heights) / len(heights)
ratio = rz / RA_UM
print("hauteurs :", " ; ".join(fr(height, 1) for height in heights))
print(f"Rz = {fr(rz)} µm, Ra = {fr(RA_UM)} µm")
conform = RA_UM <= RA_LIMIT_UM and rz <= RZ_LIMIT_UM
print("portée :", "conforme" if conform else "refusée")
print(f"Rz / Ra = {fr(ratio, 1)}", "(défaut isolé)" if ratio > USUAL_RATIO_MAX else "")
rz_without_scratch = sum(heights[:-1]) / (len(heights) - 1)
print(f"sans la section 5 : Rz / Ra = {fr(rz_without_scratch / RA_UM, 1)}")
```

![Exercice 4 : hauteurs pic + creux des 5 sections : 2,1 ; 2,1 ; 2,1 ; 2,1 ; 5,8 µm ; Rz = 2,84 µm dépasse la limite 2,5 µm alors que Ra = 0,35 µm respecte 0,4 µm ; la section 5 porte une rayure de 4,6 µm de profondeur](img/rug-rayure.svg)

**Sur le graphe.**

- **Barres bleues.** Ce sont les hauteurs pic + creux des sections 1 à 4, toutes à 2,1 µm.
- **Barre rouge.** La section 5 monte à 5,8 µm, à cause d'un creux de 4,6 µm.
- **Tirets.** Rz = 2,84 µm, en violet, dépasse la limite 2,5 µm, en rouge.
- **Interprétation.** Une seule rayure suffit à faire fuir un joint ; Ra, qui moyenne tout le profil, la dilue.

## Exercice 5 — L'avance qui fixe la rugosité en tournage

**Difficulté : 4/5**

**Énoncé.** En tournage, l'outil a un bec arrondi de rayon $r = 0{,}8$ mm et avance de $f$ mm à chaque tour. Il laisse une suite d'arcs de cercle de largeur $f$. Près du creux, on remplace chaque arc par la parabole $y = x^2 / (2r)$, pour $x$ entre $-f/2$ et $f/2$.

1. Montrer que la hauteur totale du profil vaut $R_t = f^2 / (8r)$.
2. Montrer que la ligne moyenne est à la hauteur $R_t / 3$, puis que $R_a = 4 R_t / (9\sqrt{3})$.
3. En déduire l'avance maximale pour un tournage fin à Ra ≤ 1,6 µm.

**Solution**

1. **Hauteur totale.** Au bord de l'arc, $y = (f/2)^2 / (2r) = f^2 / (8r)$.
2. **Ligne moyenne et Ra.** La valeur moyenne de la parabole sur l'arc vaut $R_t / 3$ ; l'aire des écarts donne $R_a = 4 R_t / (9\sqrt{3}) \approx 0{,}257 \, R_t$, soit $R_a = f^2 / (18\sqrt{3} \, r) \approx f^2 / (31{,}2 \, r)$.
3. **Avance maximale.** $f \leq \sqrt{18\sqrt{3} \times 0{,}8 \times 0{,}0016} \approx 0{,}20$ mm/tr. Le profil a alors une hauteur totale $R_t \approx 6{,}2$ µm, soit environ 3,9 fois Ra.

::: demonstration

**Données.** Rayon de bec $r = 0{,}8$ mm ; avance $f$ ; profil $y = x^2 / (2r)$ sur $[-f/2 \,;\, f/2]$ ; Ra visé 1,6 µm, soit 0,0016 mm.

**On cherche.** $R_t$, la ligne moyenne, Ra en fonction de $f$, puis l'avance maximale.

**Raisonnement.** Démonstration directe : on calcule des [intégrales](../fil-1-linearite/integrales.md) sur un seul arc, car le profil le répète à chaque tour.

**Étape 1, la hauteur totale.** On note $a = f/2$. Le creux est en $x = 0$, les crêtes en $x = \pm a$ :

$$R_t = \frac{a^2}{2r} = \frac{f^2}{8r}$$

**Étape 2, la ligne moyenne.** C'est la valeur moyenne de $y$ sur l'arc :

$$\bar{y} = \frac{1}{2a} \int_{-a}^{a} \frac{x^2}{2r} \, \mathrm{d}x = \frac{1}{2a} \times \frac{2a^3}{6r} = \frac{a^2}{6r} = \frac{R_t}{3}$$

**Étape 3, Ra.** On pose $u = x / a$, ce qui ramène l'écart à la ligne moyenne à $R_t \, (u^2 - 1/3)$ pour $u$ dans $[-1 \,;\, 1]$. Par symétrie, on intègre sur $[0 \,;\, 1]$. L'écart change de signe en $u_0 = 1/\sqrt{3}$ :

$$\int_0^{u_0} \left(\frac{1}{3} - u^2\right) \mathrm{d}u = \frac{u_0}{3} - \frac{u_0^3}{3} = \frac{2 u_0}{9}$$

La seconde partie donne la même aire :

$$\int_{u_0}^{1} \left(u^2 - \frac{1}{3}\right) \mathrm{d}u = \frac{1 - u_0^3}{3} - \frac{1 - u_0}{3} = \frac{2 u_0}{9}$$

On ajoute les deux aires, avec $u_0 = 1/\sqrt{3}$ :

$$R_a = R_t \times \frac{4 u_0}{9} = \frac{4}{9\sqrt{3}} \, R_t = \frac{f^2}{18\sqrt{3} \, r}$$

**Étape 4, l'avance maximale.** On résout $f^2 \leq 18\sqrt{3} \, r \, R_a$, avec des longueurs en mm :

$$f \leq \sqrt{31{,}18 \times 0{,}8 \times 0{,}0016} \approx 0{,}1998 \text{ mm/tr}$$

À cette avance, la hauteur totale vaut :

$$R_t = \frac{9\sqrt{3}}{4} \, R_a \approx 3{,}9 \times 1{,}6 \approx 6{,}2 \text{ µm}$$

**Conclusion.** Ra croît comme le carré de l'avance ; avec un bec de 0,8 mm, on ne dépasse pas 0,20 mm/tr pour un tournage fin à 1,6 µm.

:::

```python run
from math import sqrt

NOSE_RADIUS_MM = 0.8
TARGET_RA_MM = 0.0016          # 1,6 µm
UM_PER_MM = 1000
SAMPLE_COUNT = 100_000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


max_feed = sqrt(18 * sqrt(3) * NOSE_RADIUS_MM * TARGET_RA_MM)
total_height = max_feed**2 / (8 * NOSE_RADIUS_MM)

# contrôle numérique : Ra du profil parabolique à cette avance
half = max_feed / 2
xs = [-half + (index + 0.5) * max_feed / SAMPLE_COUNT for index in range(SAMPLE_COUNT)]
ys = [x**2 / (2 * NOSE_RADIUS_MM) for x in xs]
mean_line = sum(ys) / SAMPLE_COUNT
ra = sum(abs(y - mean_line) for y in ys) / SAMPLE_COUNT

print(f"avance maximale : {fr(max_feed, 4)} mm/tr")
print(f"Rt = {fr(total_height * UM_PER_MM)} µm")
print(f"Ra recalculé sur le profil : {fr(ra * UM_PER_MM)} µm")
print(f"Rt / Ra = {fr(total_height / ra)}")
```

![Exercice 5 : profil laissé par un bec de rayon 0,8 mm à l'avance 0,20 mm/tr, très agrandi en hauteur ; arcs de largeur f ; hauteur totale Rt = f² / (8 r) ≈ 6,2 µm ; ligne moyenne à Rt / 3 au-dessus des creux ; Ra = 1,6 µm](img/rug-tournage.svg)

**Sur le graphe.**

- **Courbe bleue.** Ce sont trois arcs laissés par l'outil, un par tour ; les hauteurs sont très agrandies.
- **Ligne violette.** C'est la ligne moyenne, au tiers de la hauteur totale à partir des creux.
- **Zones coloriées.** Les écarts à la ligne moyenne ; leur hauteur moyenne vaut Ra = 1,6 µm.
- **Interprétation.** Doubler l'avance multiplie Ra par quatre : la finition se règle d'abord par l'avance.

## Exercice 6 — Choisir la finition

**Difficulté : 4/5**

L'arbre du carter porte trois zones : la portée de roulement, Ra 0,8 exigé ; la portée du joint à lèvre, Ra 0,4 exigé ; le corps, sans exigence particulière. L'atelier dispose du tournage (Ra 2,5), du tournage fin (Ra 1,2), de la rectification (Ra 0,6) et de la superfinition (Ra 0,15).

1. Affecter le procédé le moins coûteux à chaque zone.
2. Le tournage fin peut-il suffire pour la portée du joint ?

![Exercice 6 : l'arbre du carter et ses trois zones ; la portée de roulement exige Ra 0,8 µm, la portée du joint à lèvre Ra 0,4 µm, le corps de l'arbre n'a pas d'exigence particulière (Ra 3,2 µm par défaut)](img/rug-arbre.svg)

**Solution**

1. On rectifie la portée de roulement ; on rectifie puis on superfinit la portée du joint ; le tournage suffit pour le corps.
2. Non : le tournage fin donne un Ra trois fois trop grand. Le contrôle ne « rattrape » pas un état de surface : c'est la gamme d'usinage qui doit prévoir le bon procédé. La portée du joint est la plus chère de l'arbre, car elle demande deux opérations de finition.

::: demonstration

**Données.** Limites : 0,8 µm (roulement), 0,4 µm (joint), 3,2 µm par défaut (corps). Procédés, du moins fin au plus fin : 2,5 ; 1,2 ; 0,6 ; 0,15 µm.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque zone, on cherche le procédé le moins fin dont le Ra passe sous la limite.

Cas de la portée de roulement. Le tournage fin ne passe pas, la rectification passe :

$$1{,}2 > 0{,}8 \qquad 0{,}6 \leq 0{,}8$$

Cas de la portée du joint. La rectification ne passe pas, seule la superfinition passe :

$$0{,}6 > 0{,}4 \qquad 0{,}15 \leq 0{,}4$$

Cas du corps. Le tournage passe déjà :

$$2{,}5 \leq 3{,}2$$

Pour la question 2, on compare le tournage fin à la limite du joint :

$$\frac{1{,}2}{0{,}4} = 3$$

**Conclusion.** Rectification pour le roulement, superfinition pour le joint, tournage pour le corps ; le tournage fin donne un Ra trois fois trop grand pour le joint.

:::

```python run
# Ra obtenu par chaque procédé, en µm, du moins fin au plus fin
PROCESS_RA_UM = {"tournage": 2.5, "tournage fin": 1.2,
                 "rectification": 0.6, "superfinition": 0.15}
# Ra maximal exigé pour chaque zone, en µm
ZONE_LIMIT_UM = {"portée de roulement": 0.8, "portée du joint": 0.4,
                 "corps": 3.2}

for zone, limit in ZONE_LIMIT_UM.items():
    passing = [name for name, ra in PROCESS_RA_UM.items() if ra <= limit]
    choice = passing[0] if passing else "aucun procédé"
    print(f"{zone} (Ra ≤ {limit}) : {choice}")

fine_turning_ra = PROCESS_RA_UM["tournage fin"]
seal_limit = ZONE_LIMIT_UM["portée du joint"]
ratio = fine_turning_ra / seal_limit
print(f"tournage fin / limite du joint = {ratio:.0f}")
```

![Exercice 6 : Ra obtenu par chaque procédé de l'atelier (tournage 2,5 ; tournage fin 1,2 ; rectification 0,6 ; superfinition 0,15 µm) face aux exigences : la portée de roulement (Ra ≤ 0,8) accepte la rectification et la superfinition ; la portée de joint (Ra ≤ 0,4) n'accepte que la superfinition](img/rug-graphe-ex3.svg)

**Sur le graphe.**

- **Tirets verticaux.** Ce sont les limites des deux portées, 0,4 et 0,8 µm.
- **Point vert.** La superfinition est à gauche des deux limites.
- **Point orange.** La rectification passe sous 0,8 mais pas sous 0,4.
- **Points rouges.** Les deux tournages restent à droite des deux limites.
- **Interprétation.** Chaque limite élimine des procédés : la plus sévère impose le plus coûteux.

## Exercice 7 — Régler l'avance de finition de la portée (exercice pivot : réglage de la finition)

**Difficulté : 5/5**

**Énoncé.** La portée de roulement de l'arbre, longue de 30 mm, exige Ra ≤ 0,8 µm. On la finit au tour avec un bec de rayon $r = 0{,}8$ mm, à 1 200 tr/min. D'après l'exercice 5, le Ra théorique vaut $f^2 / (18\sqrt{3} \, r)$.

L'atelier tourne aujourd'hui à $f = 0{,}10$ mm/tr. Sur 8 pièces, le rugosimètre a donné, en µm : 0,52 ; 0,58 ; 0,49 ; 0,61 ; 0,55 ; 0,57 ; 0,50 ; 0,58. Le réglage est sûr si la moyenne des Ra plus trois écarts types reste sous 0,8 µm. La machine se règle par pas de 0,01 mm/tr.

![Exercice 7 : la portée de roulement de 30 mm, finie au tour par un outil de bec 0,8 mm qui avance de f à chaque tour ; Ra exigé 0,8 µm ; à 1 200 tr/min, une passe dure 30 / (f × 1 200) minutes](img/rug-reglage.svg)

**Rappel.** [La moyenne et l'écart type](../fil-4-statistiques/statistiques-descriptives.md) d'une série : $\bar{x}$ est la somme des valeurs divisée par leur nombre ; l'écart type $\sigma$ est la racine de la moyenne des carrés des écarts à $\bar{x}$.

**Rappel.** [La fonction carré](../fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,;\, +\infty[$ : pour $f \geq 0$, $f^2 \leq k$ équivaut à $f \leq \sqrt{k}$.

1. Calculer la moyenne et l'écart type des 8 Ra. Le réglage actuel est-il sûr ?
2. Calculer le Ra théorique à 0,10 mm/tr. On admet que l'écart entre la moyenne mesurée et la théorie reste le même quand l'avance change : que vaut-il ?
3. Quelle est la plus grande avance réglable qui reste sûre ?
4. Quel temps de passe gagne-t-on par pièce ? Faut-il changer le réglage ?

**Solution**

1. **La série.** $\bar{x} = 4{,}40 / 8 = 0{,}55$ µm et $\sigma = 0{,}04$ µm. $0{,}55 + 3 \times 0{,}04 = 0{,}67 \leq 0{,}8$ : le réglage est sûr, avec de la marge.
2. **L'écart à la théorie.** À 0,10 mm/tr, le Ra théorique vaut environ 0,40 µm. La surface réelle est plus rugueuse de $0{,}55 - 0{,}40 = 0{,}15$ µm, à cause des vibrations et de l'usure de l'outil.
3. **L'avance maximale.** Il faut un Ra théorique d'au plus $0{,}8 - 0{,}12 - 0{,}15 = 0{,}53$ µm, d'où $f \leq 0{,}115$ mm/tr : on règle 0,11 mm/tr. À 0,12 mm/tr, on prévoirait $0{,}58 + 0{,}15 + 0{,}12 = 0{,}85 > 0{,}8$.
4. **Le gain.** Une passe dure 15 s à 0,10 mm/tr et environ 13,6 s à 0,11 mm/tr : on gagne 1,4 s par pièce.

**Décision : régler la finition à 0,11 mm/tr ; Ra moyen prévu 0,64 µm, 0,76 µm avec trois écarts types, sous 0,8 ; on vérifie Ra sur les premières pièces.**

::: demonstration

**Données.** Huit Ra mesurés à $f = 0{,}10$ mm/tr ; limite 0,8 µm ; $r = 0{,}8$ mm ; Ra théorique $f^2 / (18\sqrt{3} \, r)$ ; portée de 30 mm à 1 200 tr/min ; pas de réglage 0,01 mm/tr.

**On cherche.** La moyenne et l'écart type, l'écart à la théorie, l'avance maximale sûre et le gain de temps.

**Raisonnement.** Démonstration directe : la série donne la dispersion, la formule de l'exercice 5 donne l'effet de l'avance, et l'on combine les deux sous la limite.

**Étape 1, la moyenne.** On ajoute les huit valeurs :

$$\bar{x} = \frac{4{,}40}{8} = 0{,}55 \text{ µm}$$

**Étape 2, l'écart type.** Les écarts à 0,55 valent −0,03 ; 0,03 ; −0,06 ; 0,06 ; 0 ; 0,02 ; −0,05 ; 0,03. La somme de leurs carrés vaut 0,0128 :

$$\sigma = \sqrt{\frac{0{,}0128}{8}} = \sqrt{0{,}0016} = 0{,}04 \text{ µm}$$

Le critère de sûreté du réglage actuel donne :

$$0{,}55 + 3 \times 0{,}04 = 0{,}67 \leq 0{,}8$$

**Étape 3, l'écart à la théorie.** Avec $18\sqrt{3} \approx 31{,}18$ et des longueurs en mm :

$$R_{a,\text{th}} = \frac{0{,}10^2}{31{,}18 \times 0{,}8} \approx 0{,}00040 \text{ mm} = 0{,}40 \text{ µm}$$

L'écart vaut donc $0{,}55 - 0{,}40 = 0{,}15$ µm.

**Étape 4, l'avance maximale.** On veut $R_{a,\text{th}} + 0{,}15 + 3 \times 0{,}04 \leq 0{,}8$, soit $R_{a,\text{th}} \leq 0{,}53$ µm. Comme $f \geq 0$ et que le carré est croissant :

$$f \leq \sqrt{31{,}18 \times 0{,}8 \times 0{,}00053} \approx 0{,}115 \text{ mm/tr}$$

Au pas de 0,01, on retient 0,11. On contrôle 0,11 puis 0,12, en ajoutant l'écart 0,15 et la marge 0,12 au Ra théorique :

$$0{,}49 + 0{,}15 + 0{,}12 = 0{,}76 \leq 0{,}8 \qquad 0{,}58 + 0{,}15 + 0{,}12 = 0{,}85 > 0{,}8$$

**Étape 5, le temps de passe.** L'outil parcourt $f \times 1\,200$ mm par minute :

$$t_{0,10} = \frac{30}{0{,}10 \times 1\,200} = 0{,}25 \text{ min} = 15 \text{ s} \qquad t_{0,11} = \frac{30}{0{,}11 \times 1\,200} \approx 13{,}6 \text{ s}$$

**Conclusion.** L'avance 0,11 mm/tr reste sûre, avec 0,76 µm au pire contre 0,8 exigé, et fait gagner 1,4 s par pièce ; 0,12 mm/tr dépasserait la limite.

:::

```python run
from math import sqrt
from statistics import mean, pstdev

MEASURED_RA_UM = [0.52, 0.58, 0.49, 0.61, 0.55, 0.57, 0.50, 0.58]
CURRENT_FEED = 0.10        # mm/tr
NOSE_RADIUS_MM = 0.8
RA_LIMIT_UM = 0.8
SIGMA_COUNT = 3
FEED_STEP = 0.01           # mm/tr
LENGTH_MM = 30.0
SPEED_RPM = 1200
UM_PER_MM = 1000
SECONDS_PER_MINUTE = 60


def theoretical_ra_um(feed):
    return feed**2 / (18 * sqrt(3) * NOSE_RADIUS_MM) * UM_PER_MM


def pass_time_s(feed):
    return LENGTH_MM / (feed * SPEED_RPM) * SECONDS_PER_MINUTE


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


average = mean(MEASURED_RA_UM)
sigma = pstdev(MEASURED_RA_UM)
margin = SIGMA_COUNT * sigma
offset = round(average - theoretical_ra_um(CURRENT_FEED), 2)
print(f"moyenne {fr(average)} µm, écart type {fr(sigma)} µm, pire cas {fr(average + margin)} µm")
print(f"Ra théorique à 0,10 : {fr(theoretical_ra_um(CURRENT_FEED))} µm, écart {fr(offset)} µm")

steps = 1
while theoretical_ra_um((steps + 1) * FEED_STEP) + offset + margin <= RA_LIMIT_UM:
    steps += 1
best_feed = steps * FEED_STEP
for feed in (best_feed, best_feed + FEED_STEP):
    worst = theoretical_ra_um(feed) + offset + margin
    print(f"f = {fr(feed)} mm/tr : pire cas {fr(worst)} µm")
gain = pass_time_s(CURRENT_FEED) - pass_time_s(best_feed)
print(f"avance retenue {fr(best_feed)} mm/tr, gain {fr(gain, 1)} s par pièce")
```

![Exercice 7 : Ra en fonction de l'avance ; courbe théorique f² / (31,18 × 0,8) ; courbe prévue en ajoutant l'écart 0,15 et trois écarts types 0,12 ; à 0,10 mm/tr, 0,67 µm ; à 0,11 mm/tr, 0,76 µm sous la limite 0,8 ; à 0,12 mm/tr, 0,85 µm au-dessus ; avance maximale 0,115 mm/tr](img/rug-reglage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est le Ra théorique, une parabole en fonction de l'avance.
- **Courbe violette.** C'est le pire cas prévu, la courbe bleue relevée de 0,15 + 0,12 = 0,27 µm.
- **Tirets rouges.** La limite 0,8 µm coupe la courbe violette vers 0,115 mm/tr.
- **Points.** 0,10 et 0,11 sont sous la limite, en vert ; 0,12 la dépasse, en rouge.
- **Interprétation.** La marge statistique et l'écart à la théorie coûtent une partie de l'avance ; sans eux, la théorie seule aurait autorisé 0,14 mm/tr et des pièces refusées.

# Ce qu'il faut retenir

- L'état de surface décrit le relief microscopique ; le rugosimètre en relève le profil, résumé par Ra et Rz.
- Ra est la valeur moyenne de $|y|$ sur la longueur d'évaluation, une intégrale.
  - $\boldsymbol{R_a = \dfrac{1}{L} \displaystyle\int_0^{L} |y(x)| \, \mathrm{d}x}$
- Rz moyenne les hauteurs pic + creux de 5 sections ; il vaut en général de 4 à 7 fois Ra.
  - $\boldsymbol{R_z = \dfrac{1}{5} \displaystyle\sum_{i=1}^{5} (Z_{p,i} + Z_{v,i})}$
- Un même Ra peut cacher des pointes : on vérifie Rz, ou Rq, l'écart type du profil.
- Le Ra exigé choisit le procédé de finition ; il se fixe pour la fonction, avec ses conditions de mesure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un symbole d'état de surface | √ Ra 0,8 : Ra maximal en µm | Exemple travaillé |
| Calculer Ra | $\frac{1}{L} \int_0^L \lvert y \rvert \, \mathrm{d}x$ | Les formules |
| Calculer Ra à partir de points relevés | moyenne des $\lvert y_k \rvert$ | Exercice 1 |
| Calculer Ra d'un profil périodique | aire sur un motif : dent de scie $R_a = c/2$ | Exercice 2 |
| Calculer Rz | moyenne des 5 hauteurs pic + creux | Les formules |
| Détecter des pics isolés | comparer Rz (ou Rq) à Ra | Exercice 3 |
| Repérer une rayure | Rz section par section, Rz / Ra > 7 | Exercice 4 |
| Régler l'avance en tournage | $R_a \approx f^2 / (31{,}2 \, r)$ | Exercice 5 |
| Fixer les conditions de mesure | $\lambda_c = 0{,}8$ mm, $L = 4$ mm pour Ra de 0,1 à 2 µm | Exemple travaillé |
| Choisir la finition | plage de Ra de chaque procédé | Exercice 6 |
| Régler un procédé avec une marge statistique | théorie + écart mesuré + $3\sigma \leq$ limite | Exercice 7 |

# Ressources et liens

- [Vidéos : rugosité, paramètres Ra et Rz (YouTube)](https://www.youtube.com/results?search_query=rugosit%C3%A9+Ra+Rz+%C3%A9tat+de+surface)
- [Vidéos : mesure au rugosimètre (YouTube)](https://www.youtube.com/results?search_query=rugosim%C3%A8tre+mesure+%C3%A9tat+de+surface)
- [Wikipédia, rugosité](https://fr.wikipedia.org/wiki/Rugosit%C3%A9)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
