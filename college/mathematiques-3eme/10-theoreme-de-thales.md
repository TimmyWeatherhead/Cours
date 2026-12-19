---
id: Timmy-MAT-3EM-TTHA-001
titre: Le théorème de Thalès
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, théorème de Thalès, agrandissement réduction, réciproque, échelles, mesure indirecte]
ordre: 10
resume: Dans la configuration de Thalès (deux droites sécantes en A, (BD) // (CE)), les rapports AB/AD, AC/AE et BD/CE sont égaux. C'est la machine à calculer des longueurs inconnues — mesure d'un arbre par son ombre, cote sur un plan à l'échelle — et la réciproque teste si deux droites sont parallèles.
---

> **Fil rouge 3 (géométrie & formes)** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md) (ch. 2, rapports) et [racines carrées](04-racines-carrees.md) (ch. 4, longueurs) · **Sert à** : [cosinus](11-trigonometrie-cosinus.md) (ch. 11) → [géométrie dans l'espace](12-geometrie-dans-l-espace.md) (ch. 12) → [rotation](13-transformations-rotation.md) (ch. 13)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · théorème de Thalès et sa réciproque, agrandissement et réduction, effets sur les aires et les volumes

# Ce que la notion représente

## Deux droites sécantes et un parallélisme

Prenons deux droites sécantes en un point $A$. Sur la première, deux points $B$ et $C$ ; sur la seconde, deux points $D$ et $E$. Si les segments $[BD]$ et $[CE]$ sont **parallèles**, alors les triangles $ABD$ et $ACE$ ont les mêmes angles : ils sont **semblables** — même forme, tailles proportionnelles. Le **théorème de Thalès** dit que les rapports de longueurs sont égaux :

$$\frac{AB}{AD} = \frac{AC}{AE} = \frac{BD}{CE}$$

![Configuration de Thalès : A, B, C alignés ; A, D, E alignés ; (BD) // (CE) ; AB = 2, AC = 5, AD = 3, AE = 7,5 ; k = AC/AB = 2,5](img/thales-config.svg)

**Lecture concrète.** Le grand triangle $ACE$ est un **agrandissement** du petit $ABD$, de coefficient $k = \frac{AC}{AB} = \frac{5}{2} = 2{,}5$ : chaque longueur du grand vaut $k$ fois la longueur correspondante du petit. Ici $CE = 2{,}5 \times BD$, avec $BD = \sqrt{13} \approx 3{,}606$ et $CE = \sqrt{81{,}25} \approx 9{,}014$ (vérifié : $2{,}5 \times 3{,}606 \approx 9{,}014$ ✓).

::: facile
Deux sécantes coupées par deux droites parallèles.
Les trois rapports de longueurs sont égaux.
Le grand triangle est un agrandissement du petit.
Coefficient k : longueurs du grand = k × celles du petit.
:::

## Pourquoi des rapports égaux ? L'intuition

L'agrandissement de coefficient $k$ envoie chaque point $M$ sur un point $M'$ tel que $AM' = k \times AM$, dans la même direction. Il conserve les directions : une droite et son image sont parallèles. C'est exactement la situation : $B$ et $C$ sont sur la même droite issue de $A$, donc $AC = k \times AB$ ; de même pour $D$, $E$. Et le segment $[BD]$ a pour image $[CE]$, donc $CE = k \times BD$. Les trois rapports valent donc tous $1/k$ ou $k$ selon le sens de lecture.

::: facile
Un agrandissement conserve les directions.
Donc (BD) et son image (CE) sont parallèles.
Et chaque longueur est multipliée par k.
:::

## La réciproque : reconnaître un parallélisme

Si dans la même configuration les rapports sont égaux, $\frac{AB}{AD} = \frac{AC}{AE}$, alors les droites $(BD)$ et $(CE)$ **sont** parallèles. C'est la réciproque du théorème de Thalès : elle sert à **démontrer** qu'un parallélisme existe, pas seulement à calculer.

![Réciproque de Thalès : AB = 4, AC = 10, AD = 2, AE = 5 ; AB/AC = 0,4 = AD/AE, donc (BD) // (CE)](img/thales-reciproque.svg)

::: facile
Rapports égaux → droites parallèles.
La réciproque sert à démontrer un parallélisme.
On calcule les deux rapports, on compare.
S'ils sont égaux : (BD) // (CE).
:::

# Les formules

## Le théorème de Thalès (configuration « triangle »)

**Données.** Deux droites sécantes en $A$ ; $B$, $C$ sur la première ; $D$, $E$ sur la seconde ; $(BD) \parallel (CE)$.

**Conclusion.**

$$\frac{AB}{AD} = \frac{AC}{AE} = \frac{BD}{CE}$$

**Ce que cela représente.** Le rapport commun mesure le « grossissement » entre les deux triangles. Si on pose $k = \dfrac{AC}{AB} = \dfrac{AE}{AD} = \dfrac{CE}{BD}$, alors $k$ est le coefficient d'agrandissement (si $k > 1$) ou de réduction (si $k < 1$). Pour trouver une longueur inconnue, on écrit l'égalité des deux rapports qui la contiennent, en croix (chapitre 1) :

$$AC = \frac{AB \times AE}{AD} \qquad \text{ou} \qquad CE = \frac{BD \times AC}{AB}$$

## La réciproque

**Données.** Même configuration, et $\dfrac{AB}{AD} = \dfrac{AC}{AE}$ (points dans le même ordre).

**Conclusion.** $(BD) \parallel (CE)$.

## Effets de l'agrandissement-réduction sur aires et volumes

Si un agrandissement de coefficient $k$ transforme une figure en une autre :

- les **longueurs** sont multipliées par $k$ ;
- les **aires** sont multipliées par $k^2$ ;
- les **volumes** sont multipliés par $k^3$.

**Exemple d'échelle** (même notion que la [maquette à l'échelle du projet](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)). Un plan à l'échelle $1/50$ est une réduction de coefficient $k = 1/50$ : une pièce de $6\ \text{m} \times 4\ \text{m}$ ($24\ \text{m}^2$) y figure comme un rectangle de $12\ \text{cm} \times 8\ \text{cm}$, soit $96\ \text{cm}^2$. Contrôle : $24\ \text{m}^2 = 240\,000\ \text{cm}^2$, et $240\,000 \times (1/50)^2 = 240\,000 / 2500 = 96\ \text{cm}^2$ ✓.

![Plan à l'échelle 1/50 : la pièce de 6 m × 4 m (24 m²) devient un rectangle de 12 cm × 8 cm (96 cm²) sur le plan](img/thales-echelle.svg)

## Le regard du Système international

Les rapports de Thalès sont des **rapports de deux longueurs** : si les deux longueurs sont dans la même unité, le rapport est **sans unité** (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)). C'est pourquoi $k = 2{,}5$ n'a pas d'unité, et pourquoi une échelle « 1/50 » est un nombre pur.

| Formule | Grandeurs | Homogénéité |
|---|---|---|
| $k = AC/AB$ | deux longueurs (m) | m/m = 1 : sans unité ✓ |
| $CE = BD \times AC / AB$ | longueurs (m ou mm) | m × m/m = m ✓ |
| aire × $k^2$ | aire en m², $k$ pur | m² × 1 = m² ✓ |
| échelle 1/50 | plan en cm, réel en m | 1 cm plan = 50 cm = 0,5 m réel ✓ (convertir avant) |

**Règle.** Dans un rapport de Thalès, les deux longueurs comparées doivent être **dans la même unité** (comme les cotes lues sur un plan, qui deviennent les critères chiffrés du [CdCF](../technologie-3eme/04-representation-fonctionnelle.md)) : on convertit avant de calculer (ex. : 12 cm = 0,12 m). Une longueur inconnue trouvée par Thalès sort dans l'unité des données.

::: facile
k = rapport de deux longueurs, sans unité.
Longueurs × k, aires × k², volumes × k³.
Même unité des deux côtés d'un rapport.
Échelle 1/50 = réduction de coefficient 1/50.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ch. 1 · Proportionnalité<br/>produit en croix"] --> B["Ch. 10 · Thalès<br/>rapports égaux"]
    B --> C["Ch. 11 · Cosinus<br/>triangle rectangle"]
    C --> D["Ch. 12 · Espace<br/>sections // base"]
    B --> E["Ch. 13 · Rotation<br/>conservation"]
    D --> F["2de · Vecteurs<br/>et coordonnées"]
```

Le produit en croix du chapitre 1 sert à résoudre l'égalité des rapports de Thalès. La réciproque de Thalès sera réinvestie au chapitre 12 (sections parallèles à la base d'une pyramide ou d'un cône) et les agrandissements préparent les transformations du chapitre 13.

# Exemple travaillé

**Quelle est la hauteur d'un arbre ?** On plante un poteau vertical de $2\ \text{m}$ ; son ombre au sol mesure $1{,}5\ \text{m}$. Au même moment, l'ombre de l'arbre mesure $9\ \text{m}$. Quelle est la hauteur $h$ de l'arbre ?

**Étape 1, reconnaître la configuration.** Les rayons du soleil sont parallèles ; le poteau et l'arbre sont verticaux (perpendiculaires au sol). Les deux triangles (poteau, ombre) et (arbre, ombre) ont un angle droit et un angle commun (direction du soleil) : ils sont semblables, donc la configuration de Thalès s'applique.

**Étape 2, écrire les rapports.**

$$\frac{h}{9} = \frac{2}{1{,}5}$$

**Étape 3, résoudre en croix** (chapitre 1) :

$$h = \frac{2 \times 9}{1{,}5} = \frac{18}{1{,}5} = 12\ \text{m}$$

**Étape 4, vérifier par un second chemin.** L'angle du soleil vaut $\theta$ avec $\tan\theta = 2/1{,}5 = 4/3$, donc $\theta \approx 53{,}13°$. Alors $h = 9 \times \tan\theta = 9 \times 4/3 = 12\ \text{m}$ ✓.

```python run
import math
h = 2 * 9 / 1.5                      # chemin 1 : Thalès en croix
theta = math.atan(2 / 1.5)           # angle du soleil
h2 = 9 * math.tan(theta)              # chemin 2 : trigonométrie
print("h (Thalès) =", h, "m | h (angle", round(math.degrees(theta), 2), "deg) =", h2, "m")
```

![Mesure d'un arbre par l'ombre : poteau de 2 m, ombre 1,5 m ; arbre, ombre 9 m ; h = 2 × 9 / 1,5 = 12 m](img/thales-ombre.svg)

**Sur le graphe.** Les deux triangles rectangles ont leurs hypothénuses parallèles (rayons du soleil) ; le rapport hauteur/ombre vaut $2/1{,}5 = 4/3$ dans les deux, d'où $h = 9 \times 4/3 = 12$ m.

**Étape 5, interpréter.** La mesure indirecte (par l'ombre) évite de grimper : une règle et un mètre ruban suffisent, à condition que le poteau et l'objet soient verticaux et que les deux ombres soient mesurées **au même moment** (le soleil bouge).

# Pièges classiques

> **Piège 1 — Mettre les rapports à l'envers.** On écrit $AB/AD = AC/AE$, pas $AB/AC = AD/AE$ (ce deuxième est vrai aussi, mais il faut alors lire « petit sur grand » des deux côtés : $AB/AC = AD/AE = 1/k$). L'erreur classique est de mélanger : $AB/AD = AE/AC$. Détection : écrire d'abord « petit triangle sur grand triangle » des deux côtés, ou « côté connu sur côté inconnu ».

> **Piège 2 — Oublier que les longueurs d'un rapport doivent être dans la même unité.** $AB = 2\ \text{m}$ et $AD = 30\ \text{cm}$ : le rapport $2/30$ est faux ; il faut $AD = 0{,}30\ \text{m}$, donc $AB/AD = 2/0{,}3$. Détection : surligner l'unité de chaque longueur avant d'écrire le rapport.

> **Piège 3 — Appliquer la réciproque avec les points dans le désordre.** La réciproque exige $AB/AD = AC/AE$ avec $B$, $C$ d'un même côté de $A$ et $D$, $E$ de l'autre, dans le **même ordre** (B et D « proches » de A, C et E « loin »). Si $AB/AC = AD/AE$, c'est équivalent, mais $AB/AC = AE/AD$ ne conclut pas. Détection : un croquis rapide avec les points dans l'ordre.

> **Piège 4 — Croire que Thalès donne des angles.** Thalès ne parle que de **longueurs** ; pour les angles, on dira que les triangles sont semblables (mêmes angles), mais on ne calcule pas d'angle avec Thalès — c'est le chapitre 11 (cosinus) qui s'en charge. Détection : se demander « est-ce que je cherche une longueur ou un angle ? ».

> **Piège 5 — Oublier le carré sur les aires.** Un agrandissement de $k = 3$ multiplie les longueurs par 3, mais les aires par $3^2 = 9$, pas par 3. Exemple : un plan 1/100 : 1 cm² sur le plan = $100^2 = 10\,000\ \text{cm}^2 = 1\ \text{m}^2$ en réel. Détection : compter les dimensions (longueur = 1 dimension, aire = 2, volume = 3).

# Exercices corrigés

Sept exercices, de ×1 à ×5. Chaque solution est suivie d'un bloc `::: demonstration` **100 % symbolique** testé par le bloc `python run`.

## Exercice 1 (×1) — Calcul direct de Thalès

Dans la configuration de Thalès, on donne $AB = 3\ \text{cm}$, $AC = 7\ \text{cm}$, $AD = 4{,}5\ \text{cm}$. Calculer $AE$.

**Solution.** On écrit l'égalité des rapports « petit sur grand » :

$$\frac{AB}{AC} = \frac{AD}{AE}$$

En croix : $AB \times AE = AC \times AD$, donc

$$AE = \frac{AC \times AD}{AB} = \frac{7 \times 4{,}5}{3} = \frac{31{,}5}{3} = 10{,}5\ \text{cm}$$

Vérification : $AB/AC = 3/7 \approx 0{,}4286$ et $AD/AE = 4{,}5/10{,}5 = 3/7$ ✓ (mêmes rapports).

```python run
AB, AC, AD = 3, 7, 4.5
AE = AC * AD / AB
print("AE =", AE, "cm | contrôle : AB/AC =", AB/AC, "= AD/AE =", AD/AE)
```

::: demonstration
**Thalès en lettres.** Si $(BD) \parallel (CE)$, les triangles $ABD$ et $ACE$ sont semblables, donc $\dfrac{AB}{AC} = \dfrac{AD}{AE}$. En croix : $AB \times AE = AC \times AD$, d'où $AE = \dfrac{AC \times AD}{AB}$ (avec $AB 
eq 0$). **Analyse d'unités** : le produit $AC \times AD$ est en m², divisé par $AB$ en m redonne des m : $AE$ sort bien en m (ou cm, selon les données).
:::

## Exercice 2 (×2) — La réciproque teste un parallélisme

On a $AB = 4\ \text{cm}$, $AC = 10\ \text{cm}$, $AD = 6\ \text{cm}$, $AE = 15\ \text{cm}$, avec $B$, $C$ sur une droite issue de $A$ et $D$, $E$ sur une autre. Les droites $(BD)$ et $(CE)$ sont-elles parallèles ?

**Solution.** On calcule les deux rapports « petit sur grand » :

$$\frac{AB}{AC} = \frac{4}{10} = 0{,}4 \qquad \frac{AD}{AE} = \frac{6}{15} = 0{,}4$$

Les rapports sont égaux : par la **réciproque** de Thalès, $(BD) \parallel (CE)$ ✓.

```python run
print("AB/AC =", 4/10, "| AD/AE =", 6/15, "| égaux :", 4/10 == 6/15)
```

::: demonstration
**Réciproque en lettres.** Si $\dfrac{AB}{AC} = \dfrac{AD}{AE}$ (même ordre des points), alors les triangles $ABD$ et $ACE$ ont un angle commun en $A$ et des côtés adjacents proportionnels : ils sont semblables, donc l'angle en $B$ égale l'angle en $C$, et les droites $(BD)$ et $(CE)$ sont parallèles (angles correspondants égaux). **Unités** : les rapports sont sans unité, la conclusion porte sur des droites.
:::

## Exercice 3 (×3) — Agrandissement : longueurs et aires

Le triangle $ACE$ est l'agrandissement du triangle $ABD$ de coefficient $k = 2{,}5$. On donne $BD = 3{,}6\ \text{cm}$ et l'aire de $ABD$ vaut $6\ \text{cm}^2$. Calculer **a)** $CE$ ; **b)** l'aire de $ACE$.

**Solution.**

**a)** Les longueurs sont multipliées par $k$ : $CE = k \times BD = 2{,}5 \times 3{,}6 = 9\ \text{cm}$.

**b)** Les aires sont multipliées par $k^2 = 2{,}5^2 = 6{,}25$ : aire de $ACE = 6 \times 6{,}25 = 37{,}5\ \text{cm}^2$.

```python run
k, BD, aire = 2.5, 3.6, 6.0
print("CE =", k * BD, "cm | aire ACE =", aire * k**2, "cm² (k² =", k**2, ")")
```

::: demonstration
**Effet de k sur longueurs et aires, en lettres.** Un agrandissement de coefficient $k > 0$ multiplie chaque longueur par $k$. Une aire s'exprime comme un produit de deux longueurs (ex. : rectangle $L \times l$), donc elle est multipliée par $k \times k = k^2$. **Analyse d'unités** : $k$ est sans unité, donc l'aire garde son unité (cm² × 1 = cm²).
:::

## Exercice 4 (×4) — Hauteur d'un pylône par son ombre (exercice pivot : topographie)

Un topographe plante une mire verticale de $1{,}80\ \text{m}$ ; son ombre mesure $2{,}40\ \text{m}$. Au même instant, l'ombre d'un pylône électrique mesure $36\ \text{m}$. **a)** Quelle est la hauteur du pylône ? **b)** Vérifiez par l'angle du soleil.

**Solution.**

**a)** Configuration de Thalès (rayons du soleil parallèles, mire et pylône verticaux) :

$$\frac{h}{36} = \frac{1{,}80}{2{,}40} \quad\Longrightarrow\quad h = \frac{1{,}80 \times 36}{2{,}40} = \frac{64{,}8}{2{,}4} = 27\ \text{m}$$

**b)** $\tan\theta = 1{,}80/2{,}40 = 0{,}75$, donc $\theta \approx 36{,}87°$, et $h = 36 \times \tan\theta = 36 \times 0{,}75 = 27\ \text{m}$ ✓.

```python run
import math
h = 1.80 * 36 / 2.40
theta = math.atan(1.80 / 2.40)
print("h (Thalès) =", h, "m | h (angle", round(math.degrees(theta), 2), "deg) =",
      36 * math.tan(theta), "m")
```

::: demonstration
**Mesure indirecte par ombre, en lettres.** Si un objet vertical de hauteur $H$ a une ombre $o$ et qu'un autre objet vertical de hauteur $h$ a une ombre $o'$ au même instant, alors $\dfrac{h}{o'} = \dfrac{H}{o}$ (Thalès), donc $h = \dfrac{H \times o'}{o}$. **Analyse d'unités** : m × m / m = m ✓.
:::

## Exercice 5 (×3) — Plan à l'échelle 1/200

Un atelier de 30 m² est dessiné sur un plan à l'échelle $1/200$. **a)** Une cote réelle de 8,40 m mesure combien sur le plan ? **b)** Quelle surface représente le plan de l'atelier ?

**Solution.**

**a)** Échelle $1/200$ : 1 unité sur le plan = 200 unités en réel. $8{,}40\ \text{m} = 840\ \text{cm}$ au réel, donc sur le plan : $840 / 200 = 4{,}2\ \text{cm}$.

**b)** L'aire réelle $30\ \text{m}^2 = 300\,000\ \text{cm}^2$ devient, par $k^2 = (1/200)^2 = 1/40\,000$ : $300\,000 / 40\,000 = 7{,}5\ \text{cm}^2$ sur le plan.

```python run
print("cote plan :", 840 / 200, "cm")
print("aire plan :", 300000 / (200**2), "cm²")
print("contrôle inverse : 4,2 cm ->", 4.2 * 200 / 100, "m ; 7,5 cm² ->",
      7.5 * 200**2 / 10000, "m²")
```

::: demonstration
**Échelle en lettres.** Un plan à l'échelle $1/n$ est une réduction de coefficient $k = 1/n$ : longueur plan = longueur réelle $/ n$ (mêmes unités), aire plan = aire réelle $/ n^2$. **Analyse d'unités** : après conversion dans la même unité (cm), le rapport est sans unité ; l'aire plan sort en cm².
:::

## Exercice 6 (×4) — Section d'un cône de fraisage (exercice pivot : usinage)

Une fraise conique a un rayon de base $R = 30\ \text{mm}$ et une hauteur $H = 80\ \text{mm}$. On usine une gorge circulaire à la hauteur $h = 20\ \text{mm}$ **du sommet**. Quel est le rayon $r$ de cette section ? (La section d'un cône par un plan parallèle à la base est un cercle, et Thalès s'applique dans le triangle axial.)

**Solution.** Dans le triangle axial, la section à la hauteur $h$ du sommet forme un petit triangle semblable au grand, de coefficient $k = h/H$ :

$$\frac{r}{R} = \frac{h}{H} \quad\Longrightarrow\quad r = R \times \frac{h}{H} = 30 \times \frac{20}{80} = 30 \times 0{,}25 = 7{,}5\ \text{mm}$$

La gorge à usiner a donc un rayon de **7,5 mm** (diamètre 15 mm).

```python run
R, H, h = 30, 80, 20
r = R * h / H
print("r =", r, "mm | contrôle : r/R =", r/R, "= h/H =", h/H)
```

::: demonstration
**Section parallèle à la base d'un cône, en lettres.** Un cône de sommet $S$, de hauteur $H$ et de rayon de base $R$ est coupé par un plan parallèle à la base à la distance $h$ de $S$. Le triangle axial donne, par Thalès, $\dfrac{r}{R} = \dfrac{h}{H}$, donc $r = R \times \dfrac{h}{H}$. **Analyse d'unités** : m × m/m = m (ici mm) ✓. Ce sera réinvesti au chapitre 12 (volumes de cônes tronqués).
:::

## Exercice 7 (×5) — Agrandissement : longueurs, aires, volumes (synthèse)

**Énoncé.** Soit un agrandissement de coefficient $k > 0$. **1.** Démontrer en lettres que les longueurs sont multipliées par $k$, les aires par $k^2$, les volumes par $k^3$. **2.** Application : $k = 2$, une figure a pour aire $10\ \text{cm}^2$ et un solide a pour volume $30\ \text{cm}^3$. Quelles sont l'aire et le volume de leurs images ? **3.** Ouverture : au chapitre 12, on verra les sections parallèles à la base ; en 2de, les homothéties dans le plan repéré.

**Solution.**

1. Voir la démonstration ci-dessous.
2. Aire image : $10 \times 2^2 = 40\ \text{cm}^2$ ; volume image : $30 \times 2^3 = 240\ \text{cm}^3$.

```python run
k = 2
print("aire image =", 10 * k**2, "cm² | volume image =", 30 * k**3, "cm³")
# vérification par un agrandissement concret : pavé 2 x 3 x 5 -> k = 2
L, l, h = 2, 3, 5
print("pavé :", L*l*h, "cm³ ->", (2*L)*(2*l)*(2*h), "cm³ | aires :", 2*(L*l), "->",
      4 * 2 * (L*l), "cm² (face Lxl)")
```

::: demonstration
**Coefficients k, k², k³, en lettres.** Un agrandissement de rapport $k$ envoie chaque segment de longueur $L$ sur un segment de longueur $kL$ (définition). Une aire est un produit de deux longueurs (ou une somme de tels produits), donc chaque aire est multipliée par $k \times k = k^2$. Un volume est un produit de trois longueurs (ou une somme), donc multiplié par $k^3$. **Analyse d'unités** : $k$ sans unité, donc m → m, m² → m², m³ → m³. **Interprétation** : si $k < 1$ (réduction), les aires diminuent plus vite que les longueurs.
:::

# Ce qu'il faut retenir

- **Configuration de Thalès** : deux sécantes en $A$, $(BD) \parallel (CE)$ ⟹ $\dfrac{AB}{AD} = \dfrac{AC}{AE} = \dfrac{BD}{CE}$.
- **Réciproque** : rapports égaux (même ordre) ⟹ $(BD) \parallel (CE)$.
- **Agrandissement/réduction** de coefficient $k$ : longueurs ×$k$, aires ×$k^2$, volumes ×$k^3$. $k$ est sans unité.
- Pour calculer une longueur inconnue : égalité des deux rapports + produit en croix (ch. 1).
- Toujours **même unité** dans un rapport ; convertir avant.
- Mesures indirectes (ombre, plan à l'échelle 1/n) = Thalès en action (atelier GMP).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Où |
|---|---|---|
| Calculer une longueur inconnue | $AE = AC \times AD / AB$ (en croix) | Ex. 1 |
| Démontrer un parallélisme | réciproque : $AB/AC = AD/AE$ | Ex. 2 |
| Agrandissement de k | longueurs ×k, aires ×k², volumes ×k³ | Ex. 3, 7 |
| Mesurer une hauteur à distance | $h = H \times o'/o$ (ombres) | Exemple ; ex. 4 |
| Lire un plan à l'échelle 1/n | longueur plan = réelle/n ; aire plan = réelle/n² | Ex. 5 |
| Section d'un cône // base | $r = R \times h/H$ | Ex. 6 (pivot) |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de mathématiques)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Mathovore — théorème de Thalès 3e](https://mathovore.fr/le-theoreme-de-thales-cours-maths-31)
- [Vidéo — Yvan Monka : Thalès et réciproque (3e)](https://www.youtube.com/results?search_query=yvan+monka+thal%C3%A8s+3%C3%A8me+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
- Chapitre précédent : [probabilités](09-probabilites-fluctuation.md) · suivant : [trigonométrie, cosinus](11-trigonometrie-cosinus.md)
