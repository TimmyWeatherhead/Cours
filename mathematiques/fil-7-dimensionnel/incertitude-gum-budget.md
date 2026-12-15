---
id: Timmy-MAT-DIM-IGUM-001
titre: L'incertitude de mesure : le GUM et le budget d'incertitude
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, GUM, incertitude-type, budget d'incertitude, loi rectangulaire, JCGM 100]
ordre: 3
resume: Aucune mesure n'est exacte. Le GUM transforme chaque source d'erreur en une incertitude-type, les combine par la racine de la somme des carrés, puis élargit le résultat pour couvrir environ 95 % : on énonce une valeur avec son incertitude, et le budget montre où progresser.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [chaînes de cotes, méthode RSS](chaine-de-cotes-extremes-rss.md) (Tle) · [écart type](../fil-4-statistiques/statistiques-descriptives.md) et [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4) · [fonctions de plusieurs variables](../fil-1-linearite/fonctions-plusieurs-variables.md) (fil 1) · **Sert à** : [incertitude sur MMT](mmt-incertitude-mesure.md), [décision de conformité](decision-conformite-capabilite-mesure.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » et R1.03 « Mathématiques appliquées et outils scientifiques » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place de l'incertitude de mesure, du budget d'incertitude et de la loi normale, n'a pas pu être relu)

# Ce que la notion représente

## Une mesure a toujours un flou

Le palmer affiche 49,984 mm. Est-ce le vrai diamètre de l'arbre ? Pas exactement. Plusieurs causes s'en mêlent :

- l'affichage s'arrête au micromètre ;
- le palmer a un petit défaut, que son étalonnage a mesuré ;
- la pièce est un peu plus chaude que 20 °C et s'est dilatée ;
- deux mesures de suite ne donnent pas la même valeur.

<!-- zone-niveau flou-mesure : Terminale → BAC+2 -->
::: niveau Terminale
Chaque cause ajoute un peu de **flou** autour de la valeur affichée.

En physique-chimie de Terminale, ce flou se chiffre par une **incertitude-type** $u$. C'est un écart type : la même notion que l'écart type d'une série de mesures, ou d'une variable aléatoire en mathématiques.

Exemple : les cinq mesures du palmer vont de 49,9826 à 49,9858 mm et ont un écart type $s = 1{,}2$ µm. Une mesure isolée s'écarte donc typiquement de l'ordre de 1,2 µm de la moyenne.

Le programme de physique-chimie donne déjà deux façons d'obtenir une incertitude-type :

- **par les statistiques** sur des mesures répétées, comme les cinq mesures du palmer ;
- **par une autre information**, comme la notice ou le certificat de l'instrument (ici, palmer garanti à ± 1 µm).

Le **GUM** (*Guide pour l'expression de l'incertitude de mesure*, document JCGM 100 du Comité commun pour les guides en métrologie, diffusé par le Bureau international des poids et mesures) en fait une méthode commune à tous les laboratoires : lister les sources, chiffrer chacune par une incertitude-type $u_i$, les combiner, puis énoncer le résultat comme un intervalle.

Ce budget complet n'est pas au programme du lycée : il est traité après le bac, dans la version BAC+1 de ce cours.
:::

::: niveau BAC+1
Chaque cause ajoute un peu de **flou** autour de la valeur affichée.

Ce flou se chiffre par une **incertitude-type** $u_i$, qui est un écart type. On l'obtient de deux façons : par les statistiques sur des mesures répétées (type A ; pour les cinq mesures du palmer, $s = 1{,}2$ µm), ou par une autre information, comme le certificat d'étalonnage (type B ; ici ± 1 µm).

Le **GUM** (*Guide pour l'expression de l'incertitude de mesure*, document JCGM 100 du Comité commun pour les guides en métrologie, diffusé par le Bureau international des poids et mesures) fixe une méthode commune à tous les laboratoires : lister les sources, chiffrer chacune par une incertitude-type $u_i$, les combiner, puis énoncer le résultat comme un intervalle.
:::

::: niveau BAC+2
Chaque cause ajoute un peu de **flou** autour de la valeur affichée.

Le **GUM** (*Guide pour l'expression de l'incertitude de mesure*, document JCGM 100 du Comité commun pour les guides en métrologie, diffusé par le Bureau international des poids et mesures) fixe une méthode commune à tous les laboratoires : lister les sources, chiffrer chacune par une **incertitude-type** $u_i$, les combiner, puis énoncer le résultat comme un intervalle.
:::

![Mesurer le diamètre d'un arbre au palmer : quatre sources d'incertitude ; la résolution de l'affichage (1 µm), l'étalonnage du palmer (± 1 µm), la température de la pièce (± 1 °C), la répétabilité (5 mesures qui diffèrent un peu)](img/gum-sources.svg)

::: facile
On mesure un arbre avec un palmer.
Le nombre affiché est un peu différent du vrai diamètre.
Plusieurs causes créent cette différence.
Un guide officiel donne une méthode pour calculer ce flou.
:::

## Erreur et incertitude

<!-- zone-niveau erreur-incertitude : Terminale → BAC+2 -->
::: niveau Terminale
L'**erreur** est l'écart entre la valeur mesurée et la vraie valeur : on ne la connaît jamais, sinon on la corrigerait. L'**incertitude** dit jusqu'où la vraie valeur peut se trouver autour de la mesure : elle, on peut l'estimer.

Pour le palmer, l'erreur totale a un écart type $u_c \approx 0{,}90$ µm. En mécanique, on annonce un intervalle de deux écarts types de chaque côté, $U = 2 u_c \approx 1{,}8$ µm, soit 0,0018 mm :

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

Il se lit : la vraie valeur a environ 95 % de chances d'être entre 49,9822 et 49,9858 mm.

D'où vient ce « 95 % » ? L'inégalité de Bienaymé-Tchebychev, au programme de mathématiques de Terminale, donne, pour $\delta = 2\sigma$ :

$$P(|X - E(X)| \geq 2\sigma) \leq \frac{\sigma^2}{(2\sigma)^2} = 0{,}25$$

- **Toute loi.** Au moins 75 % des erreurs restent donc dans $\pm 2\sigma$.
- **Courbe en cloche.** Quand l'erreur suit la **loi normale**, la part monte à $\approx 95{,}4$ % : c'est le « environ 95 % ».
- **Programme.** Ni l'incertitude élargie $U$ ni la loi normale ne sont au programme du lycée : en physique-chimie de Terminale, on compare l'écart à la valeur de référence à l'incertitude-type $u$ elle-même. Elles seront vues après le bac (BAC+1).
:::

::: niveau BAC+1
L'**erreur** est l'écart entre la valeur mesurée et la vraie valeur : on ne la connaît jamais, sinon on la corrigerait. L'**incertitude** est la largeur de l'intervalle où la vraie valeur se trouve très probablement : elle, on peut l'estimer. Un résultat de mesure complet s'écrit donc :

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

Il se lit : la vraie valeur a environ 95 % de chances d'être entre 49,9822 et 49,9858 mm. Ce « 95 % » vient de la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) : pour $X$ normale d'écart type $\sigma$, $P(|X - \mu| \leq 2\sigma) \approx 0{,}954$, et ici $\sigma = u_c \approx 0{,}90$ µm, donc $2\sigma \approx 1{,}8$ µm.
:::

::: niveau BAC+2
L'**erreur** est l'écart entre la valeur mesurée et la vraie valeur : on ne la connaît jamais, sinon on la corrigerait. L'**incertitude** est la largeur de l'intervalle où la vraie valeur se trouve très probablement : elle, on peut l'estimer. Un résultat de mesure complet s'écrit donc :

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

Il se lit : la vraie valeur a environ 95 % de chances d'être entre 49,9822 et 49,9858 mm.
:::

```mermaid
flowchart TB
    S["Sources : résolution,<br/>étalonnage, température,<br/>répétabilité"] --> U["Une incertitude-type<br/>uᵢ par source"]
    U --> C["Combinaison :<br/>u_c = √(Σ uᵢ²)"]
    C --> E["Élargissement :<br/>U = k × u_c, k = 2"]
    E --> R["Résultat :<br/>valeur ± U"]
```

::: facile
L'**erreur** est l'écart avec la vraie valeur.
On ignore toujours la vraie valeur.
L'**incertitude** donne un intervalle autour de la mesure.
La vraie valeur est dans cet intervalle environ 95 fois sur 100.
:::

## Le vocabulaire

<!-- zone-niveau vocabulaire : Terminale → BAC+2 -->
::: niveau Terminale
| Terme | Ce qu'il veut dire en Terminale | Exemple au palmer |
|---|---|---|
| incertitude-type $u_i$ | écart type de l'erreur due à une source (physique-chimie) | étalonnage : $\approx 0{,}58$ µm |
| évaluation statistique (type A) | $u_i$ tirée de mesures répétées, comme en physique-chimie | 5 mesures : $\approx 0{,}54$ µm |
| autre évaluation (type B) | $u_i$ tirée d'une autre information : notice, certificat, bornes | résolution : $\approx 0{,}29$ µm |
| incertitude composée $u_c$ | écart type de l'erreur totale ; les variances de sources indépendantes s'additionnent (mathématiques : variance d'une somme de variables indépendantes) | $\sqrt{0{,}29^2 + 0{,}58^2 + 0{,}33^2 + 0{,}54^2} \approx 0{,}90$ µm, et non la somme des $u_i$, $\approx 1{,}73$ µm |
| facteur d'élargissement $k$ | nombre d'écarts types annoncés de chaque côté ; sa probabilité vient de la loi normale (hors programme du lycée, vue à BAC+1) | $k = 2$, environ 95 % |
| incertitude élargie $U$ | demi-largeur de l'intervalle annoncé, $U = k\,u_c$ (hors programme du lycée) | $\approx 1{,}8$ µm |
| budget d'incertitude | tableau de toutes les sources et de leur part dans $u_c^2$ | 4 lignes, part de chacune |
:::

::: niveau BAC+1
| Terme | Signification | Exemple au palmer |
|---|---|---|
| incertitude-type $u_i$ | écart type de l'erreur due à une source | étalonnage : $\approx 0{,}58$ µm |
| type A | $u_i = s / \sqrt{n}$, tirée de mesures répétées | 5 mesures : $\approx 0{,}54$ µm |
| type B | $u_i$ tirée d'une autre information (certificat, notice, bornes) | résolution : $\approx 0{,}29$ µm |
| incertitude composée $u_c$ | $u_c^2 = \sum u_i^2$ : les variances de sources indépendantes s'additionnent | $\approx 0{,}90$ µm |
| facteur d'élargissement $k$ | nombre d'écarts types annoncés ; $k = 2$ couvre $\approx 95$ % d'une loi normale | $k = 2$, environ 95 % |
| incertitude élargie $U$ | demi-largeur de l'intervalle annoncé, $U = k\,u_c$ | $\approx 1{,}8$ µm |
| budget d'incertitude | tableau de toutes les sources et de leur poids | 4 lignes, part de chacune |
:::

::: niveau BAC+2
| Terme | Signification | Exemple au palmer |
|---|---|---|
| incertitude-type $u_i$ | écart type attribué à une source | étalonnage : $\approx 0{,}58$ µm |
| type A | $u_i$ tirée de mesures répétées | 5 mesures : $\approx 0{,}54$ µm |
| type B | $u_i$ tirée d'une autre information (certificat, notice, bornes) | résolution : $\approx 0{,}29$ µm |
| incertitude composée $u_c$ | combinaison de toutes les $u_i$ | $\approx 0{,}90$ µm |
| facteur d'élargissement $k$ | multiplicateur qui fixe la probabilité couverte | $k = 2$, environ 95 % |
| incertitude élargie $U$ | demi-largeur de l'intervalle annoncé | $\approx 1{,}8$ µm |
| budget d'incertitude | tableau de toutes les sources et de leur poids | 4 lignes, part de chacune |
:::

> **À retenir** : une mesure s'énonce toujours avec son incertitude. Chaque source devient une incertitude-type ; on les combine par la racine de la somme des carrés, comme les tolérances de la méthode RSS ; on multiplie par $k = 2$ pour couvrir environ 95 %.

# Les formules

## Type B : une erreur bornée

Quand on sait seulement qu'une erreur est comprise entre $-a$ et $+a$, sans valeur plus probable qu'une autre, on la modélise par une **loi rectangulaire**. Son écart type vaut :

$$u = \frac{a}{\sqrt{3}}$$

Pour l'étalonnage du palmer, garanti à ± 1 µm :

$$u_{\text{étal}} = \frac{1}{\sqrt{3}} \approx 0{,}58 \text{ µm}$$

Pour la résolution $r$ d'un affichage, l'erreur d'arrondi est au plus une demi-résolution, $a = r/2$ :

$$u_{\text{rés}} = \frac{r}{2\sqrt{3}} = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

**Ce que cela représente.**

- **Données.** Une erreur comprise entre $-a$ et $+a$, toutes les valeurs également probables.
- **Méthode.** L'écart type d'une loi uniforme sur $[-a\,;\,a]$ vaut $u = a / \sqrt{3}$.
- **Résultat.** $u \approx 0{,}58\,a$, soit $u_{\text{étal}} \approx 0{,}58$ µm pour $a = 1$ µm.
- **Interprétation.** Le rectangle orange va de $-a$ à $+a$ ; les traits violets, à $\approx \pm 0{,}58\,a$, sont plus proches du centre, car les petites erreurs sont aussi fréquentes que les grandes.

::: demonstration L'écart type d'une loi rectangulaire

**Données.** $X$ suit la loi uniforme sur $[-a\,;\,a]$, de densité $f(x) = \dfrac{1}{2a}$.

**Raisonnement.** Démonstration directe par le calcul intégral : la variance est l'espérance de $X^2$, car $X$ est centrée.

La loi est symétrique autour de 0, donc $E(X) = 0$ et la variance vaut :

$$V(X) = \int_{-a}^{a} x^2 \, \frac{1}{2a} \, dx$$

Une primitive de $x^2$ est $x^3 / 3$ :

$$V(X) = \frac{1}{2a} \left[ \frac{x^3}{3} \right]_{-a}^{a}$$

On remplace par les bornes :

$$V(X) = \frac{1}{2a} \times \frac{a^3 - (-a)^3}{3} = \frac{1}{2a} \times \frac{2a^3}{3}$$

On simplifie par $2a$ :

$$V(X) = \frac{a^2}{3}$$

L'écart type est la racine carrée de la variance :

$$u = \sqrt{\frac{a^2}{3}} = \frac{a}{\sqrt{3}}$$

**Conclusion.** Une erreur bornée à $\pm a$, uniforme, a pour incertitude-type $u = a / \sqrt{3}$.

:::

![Évaluation de type B : une erreur dont on sait seulement qu'elle est entre −a et +a suit une loi rectangulaire ; son écart type vaut a / √3, soit ≈ 0,58 a ; pour l'étalonnage ± 1 µm du palmer, u ≈ 0,58 µm](img/gum-rect.svg)

## Type A : des mesures répétées

Quand on répète la mesure $n$ fois, on calcule l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) $s$ de la série. On retient la **moyenne** des mesures, et l'incertitude de cette moyenne est plus petite que $s$ :

$$s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2}$$

$$u = \frac{s}{\sqrt{n}}$$

Pour 5 mesures avec $s = 1{,}2$ µm :

$$u_{\text{rép}} = \frac{1{,}2}{\sqrt{5}} \approx 0{,}54 \text{ µm}$$

**Ce que cela représente.**

- **Données.** Cinq mesures étalées sur 3,2 µm, d'écart type $s = 1{,}2$ µm.
- **Méthode.** On divise par la racine du nombre de mesures : $u = s / \sqrt{n}$.
- **Résultat.** $u = 1{,}2 / \sqrt{5} \approx 0{,}54$ µm.
- **Interprétation.** La barre claire montre $\pm s$, la dispersion d'une mesure isolée ; la barre foncée, plus courte, celle de la moyenne. C'est le $\sigma / \sqrt{n}$ de l'[échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md).

![Évaluation de type A : cinq mesures du même diamètre, 49,9826 à 49,9858 mm ; moyenne 49,9840 mm ; écart type s = 1,2 µm ; l'incertitude de la moyenne vaut s / √5 ≈ 0,54 µm, plus petite que s](img/gum-typea.svg)

## Combiner et élargir

Les sources sont indépendantes : comme pour la [méthode RSS](chaine-de-cotes-extremes-rss.md), ce sont leurs carrés qui s'additionnent :

$$u_c = \sqrt{\sum_{i} u_i^2}$$

Si la grandeur mesurée $y$ est calculée à partir de plusieurs grandeurs, $y = f(x_1, \ldots, x_m)$, chaque $u(x_i)$ est d'abord multipliée par la [dérivée partielle](../fil-1-linearite/fonctions-plusieurs-variables.md) qui dit combien elle pèse sur $y$ :

$$u_c^2(y) = \sum_{i=1}^{m} \left( \frac{\partial f}{\partial x_i} \right)^2 u^2(x_i)$$

On élargit enfin l'intervalle pour couvrir environ 95 % :

$$U = k \, u_c \qquad k = 2$$

**Ce que cela représente.**

- **Données.** Une cloche centrée sur la mesure, d'écart type $u_c \approx 0{,}90$ µm.
- **Méthode.** On multiplie par le facteur d'élargissement : $U = k \, u_c$ avec $k = 2$.
- **Résultat.** $U = 2 \times 0{,}90 \approx 1{,}8$ µm.
- **Interprétation.** La bande violette, à $\pm u_c$, ne couvre que $\approx 68$ % des cas ; la bande orange, à $\pm U$, en couvre $\approx 95$ %. C'est $U$ qu'on écrit à côté du résultat.

![Incertitude élargie : la valeur vraie suit une cloche centrée sur la mesure 49,9840 mm, d'écart type u_c ≈ 0,90 µm ; à ± u_c on couvre ≈ 68 %, à ± 2 u_c ≈ ± 1,8 µm on couvre ≈ 95 % : c'est l'incertitude élargie U avec k = 2](img/gum-elargi.svg)

| Symbole | Signification | Exemple au palmer |
|---|---|---|
| $a$ | demi-largeur d'une erreur bornée | ± 1 µm (étalonnage) |
| $a / \sqrt{3}$ | incertitude-type de type B, loi rectangulaire | $\approx 0{,}58$ µm |
| $r / (2\sqrt{3})$ | incertitude-type due à la résolution $r$ | $\approx 0{,}29$ µm |
| $s / \sqrt{n}$ | incertitude-type de type A, moyenne de $n$ mesures | $\approx 0{,}54$ µm |
| $u_c = \sqrt{\sum u_i^2}$ | incertitude composée | $\approx 0{,}90$ µm |
| $U = k \, u_c$ | incertitude élargie, $k = 2$ | $\approx 1{,}8$ µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Chaînes de cotes,<br/>RSS (Tle)"] --> G["GUM, budget<br/>d'incertitude (BUT)"]
    S["Écart type, loi<br/>normale (fil 4)"] --> G
    F["Dérivées partielles<br/>(fil 1)"] --> G
    G --> M["Incertitude<br/>sur MMT (BUT)"]
    G --> D["Décision de<br/>conformité (BUT)"]
```

Le budget d'incertitude reprend la racine de la somme des carrés des [chaînes de cotes](chaine-de-cotes-extremes-rss.md), cette fois pour les erreurs d'une **mesure**. Il s'appuie sur l'écart type et la loi normale du fil 4, et, quand la grandeur est calculée, sur la différentielle des [fonctions de plusieurs variables](../fil-1-linearite/fonctions-plusieurs-variables.md).

Le maillon suivant applique la même méthode à la [machine à mesurer tridimensionnelle](mmt-incertitude-mesure.md). Puis la [décision de conformité](decision-conformite-capabilite-mesure.md) dira quoi faire d'une pièce mesurée près d'une limite, quand l'intervalle $\pm U$ chevauche cette limite.

# Exemple travaillé

**Le diamètre de l'arbre Ø 50 g6.** On mesure l'arbre au palmer numérique, de résolution 1 µm, étalonné à ± 1 µm. La pièce en acier ($\alpha = 11{,}5 \times 10^{-6}$ par °C) est à 20 °C à ± 1 °C près. Cinq mesures donnent une moyenne de 49,9840 mm avec $s = 1{,}2$ µm. Établir le budget d'incertitude et énoncer le résultat.

**Étape 1, la résolution.**

$$u_1 = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

**Étape 2, l'étalonnage.**

$$u_2 = \frac{1}{\sqrt{3}} \approx 0{,}58 \text{ µm}$$

**Étape 3, la température.** Un diamètre $D$ qui s'échauffe de $\Delta\theta$ varie de $\Delta D = D\,\alpha\,\Delta\theta$. Pour 1 °C d'écart, un diamètre de 50 mm, soit 50 000 µm, varie de :

$$\Delta D = 50\,000 \times 11{,}5 \times 10^{-6} \times 1 = 0{,}575 \text{ µm}$$

L'écart de température est borné à ± 1 °C, loi rectangulaire :

$$u_3 = \frac{\Delta D}{\sqrt{3}} = \frac{0{,}575}{\sqrt{3}} \approx 0{,}33 \text{ µm}$$

**Étape 4, la répétabilité.**

$$u_4 = \frac{1{,}2}{\sqrt{5}} \approx 0{,}54 \text{ µm}$$

**Étape 5, combiner.**

:::: calcul Incertitude composée du palmer
- [3] Les quatre sources sont indépendantes : on additionne leurs carrés.

  $$u_c^2 = u_1^2 + u_2^2 + u_3^2 + u_4^2$$

- [4] On calcule chaque carré avec les valeurs non arrondies, en µm² :

  $$u_1^2 \approx 0{,}083 \qquad u_2^2 \approx 0{,}333 \qquad u_3^2 \approx 0{,}110 \qquad u_4^2 \approx 0{,}288$$

- [2] On additionne :

  $$u_c^2 \approx 0{,}81 \text{ µm}^2$$

- [4] Une incertitude est positive : on prend la racine carrée positive.
- [1] Résultat :

  $$u_c \approx \sqrt{0{,}81} \approx 0{,}90 \text{ µm}$$

::::

**Étape 6, élargir et énoncer.**

$$U = k\,u_c = 2 \times 0{,}90 \approx 1{,}8 \text{ µm}$$

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

On écrit la valeur avec autant de décimales que l'incertitude : écrire 49,98402 mm ferait croire à une précision qui n'existe pas.

![Exemple : budget d'incertitude du palmer ; incertitudes-types : résolution ≈ 0,29 µm, étalonnage ≈ 0,58 µm, température ≈ 0,33 µm, répétabilité ≈ 0,54 µm ; part dans u_c² : ≈ 10 %, ≈ 41 %, ≈ 14 %, ≈ 35 % ; u_c ≈ 0,90 µm, U ≈ 1,8 µm](img/gum-graphe-ex.svg)

**Sur le graphe.**

- **Barres les plus longues.** L'étalonnage, en orange, et la répétabilité, en violet.
- **Colonne de droite.** Elles pèsent à elles deux $\approx 41 + 35 = 76$ % de $u_c^2$.
- **Barre bleue.** La résolution ne pèse que $\approx 10$ %.
- **Interprétation.** Pour réduire l'incertitude, il faut un palmer mieux étalonné ou plus de mesures ; un affichage plus fin ne gagnerait presque rien.

# Pièges classiques

> **Piège classique** : confondre erreur et incertitude. On ne retranche pas l'incertitude de la mesure : 49,9840 ± 0,0018 ne veut pas dire que le vrai diamètre est 49,9822. L'incertitude dit seulement jusqu'où la vraie valeur peut se trouver.

> **Piège n°2** : prendre la demi-résolution comme incertitude-type. Pour une résolution de 1 µm, $u$ vaut $1/(2\sqrt{3}) \approx 0{,}29$ µm, pas 0,5 µm. Une erreur bornée se divise toujours par $\sqrt{3}$.

> **Piège n°3** : donner $U$ sans dire $k$. « ± 1,8 µm » seul est ambigu : est-ce $k = 1$ ($\approx 68$ %) ou $k = 2$ ($\approx 95$ %) ? Le GUM demande d'écrire le facteur d'élargissement avec le résultat ; en mécanique, on utilise $k = 2$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quatre mesures d'une cale

**Difficulté : 1/5**

**Énoncé.** On mesure quatre fois la même cale au micromètre d'atelier : 25,003 ; 25,001 ; 25,004 ; 25,000 mm.

1. Calculer la moyenne $\bar{x}$.
2. Calculer l'écart type expérimental $s$, en µm.
3. En déduire l'incertitude-type de type A sur la moyenne.

**Solution**

1. **Moyenne.** $\bar{x} = 100{,}008 / 4 = 25{,}002$ mm.
2. **Écart type.** Les écarts à la moyenne valent 1, −1, 2 et −2 µm ; $s = \sqrt{10 / 3} \approx 1{,}83$ µm.
3. **Incertitude-type.** $u = s / \sqrt{4} = s / 2 \approx 0{,}91$ µm.

::: demonstration

**Données.** Quatre mesures : 25,003 ; 25,001 ; 25,004 ; 25,000 mm ; $n = 4$.

**On cherche.** $\bar{x}$, $s$ et $u = s / \sqrt{n}$.

**Raisonnement.** Démonstration directe : on applique les formules de type A du cours.

**Étape 1, la moyenne.** On ajoute les quatre valeurs et on divise par 4 :

$$\bar{x} = \frac{25{,}003 + 25{,}001 + 25{,}004 + 25{,}000}{4} = \frac{100{,}008}{4} = 25{,}002 \text{ mm}$$

**Étape 2, l'écart type.** Les écarts à 25,002 mm valent, en µm, 1 ; −1 ; 2 ; −2. La somme de leurs carrés vaut $1 + 1 + 4 + 4 = 10$ µm², et l'on divise par $n - 1 = 3$ :

$$s = \sqrt{\frac{10}{3}} \approx 1{,}83 \text{ µm}$$

**Étape 3, l'incertitude de la moyenne.** On divise par $\sqrt{4} = 2$ :

$$u = \frac{1{,}83}{2} \approx 0{,}91 \text{ µm}$$

**Conclusion.** La cale mesure en moyenne 25,002 mm, avec une incertitude-type de répétabilité d'environ 0,91 µm.

:::

```python run
from math import sqrt
from statistics import mean, stdev

MEASURES_MM = [25.003, 25.001, 25.004, 25.000]
UM_PER_MM = 1000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


average = mean(MEASURES_MM)
deviation_um = stdev(MEASURES_MM) * UM_PER_MM      # divise par n − 1
uncertainty_um = deviation_um / sqrt(len(MEASURES_MM))
print(f"moyenne : {fr(average, 3)} mm")
print(f"écart type s ≈ {fr(deviation_um)} µm")
print(f"incertitude de la moyenne u ≈ {fr(uncertainty_um)} µm")
```

![Exercice 1 : quatre mesures d'une cale, 25,003 ; 25,001 ; 25,004 ; 25,000 mm ; moyenne 25,002 mm ; écart type s ≈ 1,83 µm ; incertitude de la moyenne u = s / 2 ≈ 0,91 µm](img/gum-cale.svg)

**Sur le graphe.**

- **Points bleus.** Ce sont les quatre mesures, en µm au-dessus de 25 mm.
- **Ligne violette.** C'est la moyenne, 25,002 mm.
- **Barre claire.** Elle montre $\pm s$, la dispersion d'une mesure isolée.
- **Barre foncée.** Elle montre $\pm u$, deux fois plus courte : la moyenne de quatre mesures est plus sûre qu'une seule.
- **Interprétation.** Répéter la mesure réduit l'incertitude de la moyenne, mais seulement comme $1 / \sqrt{n}$.

## Exercice 2 — La source qui domine

**Difficulté : 2/5**

Un comparateur est étalonné à ± 2 µm et sa résolution est de 1 µm. Calculer l'incertitude-type de chaque source, puis leur combinaison.

**Solution**

L'étalonnage donne $\approx 1{,}15$ µm, la résolution $\approx 0{,}29$ µm, et leur combinaison $\approx 1{,}19$ µm. Sans la résolution, on aurait $\approx 1{,}15$ µm : elle n'ajoute que $\approx 3$ %. Avec la somme des carrés, une source quatre fois plus petite qu'une autre compte à peine.

::: demonstration

**Données.** Étalonnage $a = 2$ µm ; résolution $r = 1$ µm.

**Raisonnement.** Démonstration directe : deux évaluations de type B, puis la combinaison quadratique.

L'étalonnage est une erreur bornée à $\pm 2$ µm :

$$u_{\text{étal}} = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ µm}$$

La résolution donne une erreur bornée à une demi-résolution :

$$u_{\text{rés}} = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

On additionne les carrés :

$$u_c^2 = u_{\text{étal}}^2 + u_{\text{rés}}^2 = \frac{4}{3} + \frac{1}{12} = \frac{17}{12} \approx 1{,}42$$

On prend la racine carrée positive :

$$u_c \approx 1{,}19 \text{ µm}$$

La résolution multiplie l'incertitude par :

$$\frac{u_c}{u_{\text{étal}}} = \sqrt{\frac{17/12}{4/3}} = \sqrt{\frac{17}{16}} \approx 1{,}03$$

Elle l'augmente donc d'environ 3 %.

**Conclusion.** $u_{\text{étal}} \approx 1{,}15$ µm, $u_{\text{rés}} \approx 0{,}29$ µm et $u_c \approx 1{,}19$ µm : la résolution n'ajoute qu'environ 3 %.

:::

```python run
from math import sqrt

CALIBRATION_HALF_WIDTH = 2  # µm, comparator calibrated to ± 2 µm
RESOLUTION = 1  # µm, display step

u_calibration = CALIBRATION_HALF_WIDTH / sqrt(3)
u_resolution = RESOLUTION / (2 * sqrt(3))
u_combined = sqrt(u_calibration ** 2 + u_resolution ** 2)
increase_percent = 100 * (u_combined / u_calibration - 1)
print(f"étalonnage : {u_calibration:.2f} µm")
print(f"résolution : {u_resolution:.2f} µm")
print(f"combinée : {u_combined:.2f} µm (+{increase_percent:.0f} %)")
```

![Exercice 2 : comparateur ; étalonnage u ≈ 1,15 µm, résolution u ≈ 0,29 µm ; combinées à angle droit, elles donnent ≈ 1,19 µm : la résolution n'ajoute presque rien](img/gum-graphe-ex1.svg)

**Sur le graphe.**

- **Pas orange.** L'étalonnage, $\approx 1{,}15$ µm.
- **Petit pas bleu.** La résolution, $\approx 0{,}29$ µm, à angle droit.
- **Flèche violette.** Leur combinaison, $\approx 1{,}19$ µm.
- **Interprétation.** L'hypoténuse est presque aussi longue que le grand côté seul.

## Exercice 3 — Vérifier le budget par simulation

**Difficulté : 3/5**

Reprendre le budget du palmer. Tirer chaque source au hasard selon sa loi (rectangulaire pour la résolution, l'étalonnage et la température, normale pour la répétabilité), additionner, et recommencer 100 000 fois. Comparer l'écart type et l'intervalle à 95 % au calcul du GUM.

**Solution**

La simulation donne un écart type de $\approx 0{,}90$ µm, comme le calcul, et un intervalle à 95 % de $\approx -1{,}75$ à $\approx +1{,}75$ µm, très proche de $\pm U \approx \pm 1{,}8$ µm.

Cette méthode, dite de **Monte-Carlo**, est décrite dans le document JCGM 101, compagnon du GUM. Elle ne suppose ni que le modèle est linéaire ni que le résultat suit une loi normale. On s'en sert pour contrôler un budget, ou quand le calcul par les dérivées devient douteux.

::: demonstration Ce que la simulation doit retrouver

**Données.** Quatre sources indépendantes : uniformes de demi-largeurs 0,5, 1 et 0,575 µm, normale d'écart type $1{,}2 / \sqrt{5}$ µm.

**Raisonnement.** Démonstration directe : la variance d'une somme de variables indépendantes est la somme des variances.

Chaque loi uniforme de demi-largeur $a$ a pour variance $a^2 / 3$ ; la loi normale a pour variance le carré de son écart type :

$$V = \frac{0{,}5^2}{3} + \frac{1^2}{3} + \frac{0{,}575^2}{3} + \frac{1{,}2^2}{5}$$

On calcule chaque terme, en µm² :

$$V \approx 0{,}0833 + 0{,}3333 + 0{,}1102 + 0{,}2880 \approx 0{,}815$$

L'écart type de la somme est la racine carrée :

$$\sigma \approx \sqrt{0{,}815} \approx 0{,}90 \text{ µm}$$

**Conclusion.** La simulation doit retrouver un écart type d'environ 0,90 µm, égal à $u_c$ ; son intervalle à 95 % se compare à $\pm U \approx \pm 1{,}8$ µm.

:::

```python run
import random
import statistics

DRAW_COUNT = 100_000
RESOLUTION_HALF_WIDTH = 0.5  # µm, half of the 1 µm display step
CALIBRATION_HALF_WIDTH = 1.0  # µm, calibrated to ± 1 µm
DIAMETER = 50_000  # µm
EXPANSION_COEFFICIENT = 11.5e-6  # per °C, steel
TEMPERATURE_HALF_WIDTH = 1  # °C
STANDARD_DEVIATION = 1.2  # µm, s of the repeated measurements
MEASUREMENT_COUNT = 5

expansion_per_degree = DIAMETER * EXPANSION_COEFFICIENT  # µm per °C
temperature_half_width = expansion_per_degree * TEMPERATURE_HALF_WIDTH
u_repeatability = STANDARD_DEVIATION / MEASUREMENT_COUNT ** 0.5

rng = random.Random(1)
errors = []
for _ in range(DRAW_COUNT):
    resolution = rng.uniform(-RESOLUTION_HALF_WIDTH, RESOLUTION_HALF_WIDTH)
    calibration = rng.uniform(-CALIBRATION_HALF_WIDTH, CALIBRATION_HALF_WIDTH)
    temperature = rng.uniform(-temperature_half_width, temperature_half_width)
    repeatability = rng.gauss(0, u_repeatability)
    errors.append(resolution + calibration + temperature + repeatability)

errors.sort()
lower_index = DRAW_COUNT // 40  # 2.5 % of the draws in each tail
upper_index = DRAW_COUNT - lower_index
u_simulated = statistics.stdev(errors)
print("u_c simulée :", round(u_simulated, 2), "µm")
print("intervalle à 95 % :", round(errors[lower_index], 2), "à",
      round(errors[upper_index], 2), "µm")
```

![Exercice 3 : histogramme de 100 000 erreurs simulées en tirant les quatre sources au hasard ; il épouse la cloche d'écart type ≈ 0,90 µm du calcul GUM ; 95 % des valeurs sont entre ≈ −1,75 et ≈ +1,75 µm](img/gum-graphe-ex2.svg)

**Sur le graphe.**

- **Histogramme violet.** Il suit de près la cloche orange du calcul GUM.
- **Barres grises des bords.** Ce sont les 5 % qui sortent de $\approx \pm 1{,}75$ µm.
- **Interprétation.** La somme de quatre sources, dont trois rectangulaires, ressemble déjà à une loi normale.

## Exercice 4 — Un entraxe mesuré sur piges

**Difficulté : 3/5**

**Énoncé.** Pour mesurer l'entraxe $E$ de deux alésages, on y place deux piges de diamètres $d_1$ et $d_2$, puis on mesure la cote extérieure $L$ par-dessus les piges. On a alors $E = L - (d_1 + d_2)/2$.

Les mesures donnent $L = 92{,}046$ mm, $d_1 = 12{,}002$ mm et $d_2 = 11{,}998$ mm. Les incertitudes-types valent $u(L) = 3$ µm et $u(d_1) = u(d_2) = 1$ µm.

1. Calculer $E$.
2. Calculer les dérivées partielles de $E$ par rapport à $L$, $d_1$ et $d_2$.
3. En déduire $u_c(E)$ et l'incertitude élargie $U$. Quelle source domine ?

**Solution**

1. **Entraxe.** $E = 92{,}046 - 24{,}000 / 2 = 80{,}046$ mm.
2. **Coefficients.** $\partial E / \partial L = 1$ ; $\partial E / \partial d_1 = \partial E / \partial d_2 = -1/2$.
3. **Incertitude.** $u_c = \sqrt{9 + 0{,}25 + 0{,}25} = \sqrt{9{,}5} \approx 3{,}08$ µm, et $U \approx 6{,}2$ µm. La mesure de $L$ pèse 9 µm² sur 9,5 µm², soit 95 % : c'est elle qu'il faut améliorer.

::: demonstration

**Données.** $E = L - (d_1 + d_2)/2$ ; $L = 92{,}046$ mm, $d_1 = 12{,}002$ mm, $d_2 = 11{,}998$ mm ; $u(L) = 3$ µm, $u(d_1) = u(d_2) = 1$ µm.

**On cherche.** $E$, $u_c(E)$ et $U$.

**Raisonnement.** Démonstration directe : on applique la loi de propagation du GUM, chaque incertitude étant multipliée par sa [dérivée partielle](../fil-1-linearite/fonctions-plusieurs-variables.md).

**Étape 1, l'entraxe.** On remplace par les valeurs mesurées :

$$E = 92{,}046 - \frac{12{,}002 + 11{,}998}{2} = 92{,}046 - 12{,}000 = 80{,}046 \text{ mm}$$

**Étape 2, les dérivées partielles.** $E$ est une fonction affine de chaque variable :

$$\frac{\partial E}{\partial L} = 1 \qquad \frac{\partial E}{\partial d_1} = -\frac{1}{2} \qquad \frac{\partial E}{\partial d_2} = -\frac{1}{2}$$

**Étape 3, la combinaison.** On ajoute les carrés des contributions, en µm² :

$$u_c^2 = 1^2 \times 3^2 + \left(\frac{1}{2}\right)^2 \times 1^2 + \left(\frac{1}{2}\right)^2 \times 1^2 = 9 + 0{,}25 + 0{,}25 = 9{,}5$$

On prend la racine, puis on élargit avec $k = 2$ :

$$u_c = \sqrt{9{,}5} \approx 3{,}08 \text{ µm} \qquad U = 2 \times 3{,}08 \approx 6{,}2 \text{ µm}$$

**Conclusion.** $E = 80{,}046 \pm 0{,}006$ mm ($k = 2$) ; la cote $L$ fait 95 % de $u_c^2$, les piges presque rien.

:::

```python run
from math import sqrt

OUTSIDE_MM = 92.046
PIN_1_MM = 12.002
PIN_2_MM = 11.998
U_OUTSIDE_UM = 3.0
U_PIN_UM = 1.0
COVERAGE_FACTOR = 2
SENSITIVITIES = {"L": 1.0, "d1": -0.5, "d2": -0.5}
UNCERTAINTIES_UM = {"L": U_OUTSIDE_UM, "d1": U_PIN_UM, "d2": U_PIN_UM}


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


center_distance = OUTSIDE_MM - (PIN_1_MM + PIN_2_MM) / 2
contributions = {name: (SENSITIVITIES[name] * UNCERTAINTIES_UM[name]) ** 2
                 for name in SENSITIVITIES}
variance = sum(contributions.values())
combined = sqrt(variance)
print(f"E = {fr(center_distance, 3)} mm")
for name, part in contributions.items():
    print(f"{name} : {fr(part)} µm², soit {part / variance:.0%}".replace("%", " %"))
print(f"u_c ≈ {fr(combined)} µm, U ≈ {fr(COVERAGE_FACTOR * combined, 1)} µm")
```

![Exercice 4 : entraxe mesuré sur deux piges de diamètres 12,002 et 11,998 mm ; cote extérieure L = 92,046 mm par-dessus les piges ; E = L − (d1 + d2) / 2 = 80,046 mm ; contributions à u_c² : L 9 µm² (95 %), chaque pige 0,25 µm² ; u_c ≈ 3,08 µm](img/gum-piges.svg)

**Sur le graphe.**

- **Vue de la pièce.** Les deux piges dans les alésages, la cote $L$ par-dessus et l'entraxe $E$ entre les centres.
- **Barres.** La contribution de $L$, 9 µm², écrase celles des piges, 0,25 µm² chacune.
- **Interprétation.** Le coefficient $-1/2$ divise par quatre le poids des piges dans $u_c^2$ : c'est l'instrument qui mesure $L$ qu'il faut améliorer.

## Exercice 5 — Le rayon d'un arc mesuré par corde et flèche

**Difficulté : 4/5**

**Énoncé.** Pour contrôler le rayon $R$ d'une came, on mesure une corde $c = 40$ mm au pied à coulisse, avec $u(c) = 0{,}01$ mm, et la flèche $h = 2$ mm au comparateur, avec $u(h) = 0{,}002$ mm. La géométrie donne :

$$R = \frac{c^2}{8h} + \frac{h}{2}$$

1. Calculer $R$.
2. Calculer les dérivées partielles $\partial R / \partial c$ et $\partial R / \partial h$ au point mesuré.
3. En déduire $u_c(R)$ et $U$. Quelle mesure domine, alors que son incertitude est cinq fois plus petite ?

**Solution**

1. **Rayon.** $R = 1\,600 / 16 + 1 = 101$ mm.
2. **Coefficients.** $\partial R / \partial c = c / (4h) = 5$ et $\partial R / \partial h = -c^2 / (8h^2) + 1/2 = -49{,}5$.
3. **Incertitude.** Les contributions valent $5 \times 0{,}01 = 0{,}05$ mm pour la corde et $49{,}5 \times 0{,}002 = 0{,}099$ mm pour la flèche ; $u_c \approx 0{,}111$ mm et $U \approx 0{,}22$ mm. La flèche domine : une petite flèche amplifie près de 50 fois son erreur.

::: demonstration

**Données.** $c = 40$ mm, $u(c) = 0{,}01$ mm ; $h = 2$ mm, $u(h) = 0{,}002$ mm ; $R = c^2 / (8h) + h/2$.

**On cherche.** $R$, ses coefficients de sensibilité, $u_c(R)$ et $U$.

**Raisonnement.** Démonstration directe : le modèle n'est pas linéaire, on le linéarise au point mesuré par ses [dérivées partielles](../fil-1-linearite/fonctions-plusieurs-variables.md), puis on applique la loi de propagation.

**Étape 1, le rayon.** On remplace par les valeurs mesurées :

$$R = \frac{40^2}{8 \times 2} + \frac{2}{2} = \frac{1\,600}{16} + 1 = 101 \text{ mm}$$

**Étape 2, la dérivée par rapport à $c$.** $h$ est fixé :

$$\frac{\partial R}{\partial c} = \frac{2c}{8h} = \frac{c}{4h} = \frac{40}{8} = 5$$

**Étape 3, la dérivée par rapport à $h$.** $c$ est fixé, et la dérivée de $1/h$ est $-1/h^2$ :

$$\frac{\partial R}{\partial h} = -\frac{c^2}{8h^2} + \frac{1}{2} = -\frac{1\,600}{32} + 0{,}5 = -49{,}5$$

**Étape 4, la combinaison.** On ajoute les carrés des contributions, en mm² :

$$u_c^2 = (5 \times 0{,}01)^2 + (49{,}5 \times 0{,}002)^2 = 0{,}0025 + 0{,}009801 = 0{,}012301$$

On prend la racine, puis on élargit avec $k = 2$ :

$$u_c \approx 0{,}111 \text{ mm} \qquad U \approx 0{,}22 \text{ mm}$$

**Conclusion.** $R = 101{,}00 \pm 0{,}22$ mm ($k = 2$) ; la flèche fait environ 80 % de $u_c^2$ : il vaut mieux mesurer une corde plus longue, pour une flèche plus grande.

:::

```python run
from math import sqrt

CHORD_MM = 40.0
SAG_MM = 2.0
U_CHORD_MM = 0.01
U_SAG_MM = 0.002
COVERAGE_FACTOR = 2


def radius(chord, sag):
    return chord**2 / (8 * sag) + sag / 2


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


d_chord = CHORD_MM / (4 * SAG_MM)
d_sag = -CHORD_MM**2 / (8 * SAG_MM**2) + 0.5
part_chord = (d_chord * U_CHORD_MM) ** 2
part_sag = (d_sag * U_SAG_MM) ** 2
combined = sqrt(part_chord + part_sag)
print(f"R = {fr(radius(CHORD_MM, SAG_MM), 2)} mm")
print(f"∂R/∂c = {fr(d_chord, 1)}, ∂R/∂h = {fr(d_sag, 1)}")
print(f"part de la flèche : {part_sag / (part_chord + part_sag):.0%}".replace("%", " %"))
print(f"u_c ≈ {fr(combined)} mm, U ≈ {fr(COVERAGE_FACTOR * combined, 2)} mm")
```

![Exercice 5 : arc de rayon R ≈ 101 mm ; corde c = 40 mm, flèche h = 2 mm ; R = c² / (8 h) + h / 2 ; contributions : corde 5 × 0,01 = 0,05 mm, flèche 49,5 × 0,002 = 0,099 mm ; u_c ≈ 0,111 mm, U ≈ 0,22 mm](img/gum-fleche.svg)

**Sur le graphe.**

- **Arc bleu.** C'est le profil de la came, avec la corde $c$ et la flèche $h$, très agrandie.
- **Barres.** La contribution de la flèche, 0,099 mm, vaut deux fois celle de la corde, 0,05 mm.
- **Interprétation.** Le coefficient $-49{,}5$ amplifie l'erreur de la flèche : un modèle non linéaire peut rendre dominante la mesure la plus précise.

## Exercice 6 — Le bon instrument

**Difficulté : 4/5**

On voudrait contrôler l'arbre Ø 50 g6 (tolérance 16 µm) avec un pied à coulisse : résolution 0,01 mm, étalonné à ± 0,015 mm, dans un atelier à 20 ± 2 °C ; trois mesures d'une cale de 25 mm donnent $s = 8$ µm. Établir le budget en micromètres et conclure.

![Exercice 6 : 1. pied à coulisse, résolution 0,01 mm, étalonné à ± 0,015 mm. 2. Incertitude élargie : pied à coulisse U ≈ 20 µm, palmer U ≈ 1,8 µm, à comparer à la tolérance de 16 µm de l'arbre g6 : le pied à coulisse est plus flou que toute la tolérance](img/gum-graphe-ex3.svg)

**Solution**

Le budget donne $u_c \approx 10{,}2$ µm et $U \approx 20$ µm. L'intervalle $\pm U$ fait $\approx 41$ µm de large, plus que toute la tolérance de 16 µm : le pied à coulisse ne peut pas dire si un arbre g6 est bon. Il faut le palmer de l'exemple ($U \approx 1{,}8$ µm) ou une machine à mesurer.

::: demonstration

**Données.** Résolution 10 µm ; étalonnage ± 15 µm ; ± 2 °C sur 25 mm d'acier ($\alpha = 11{,}5 \times 10^{-6}$ par °C) ; $s = 8$ µm sur 3 mesures ; tolérance 16 µm.

**Raisonnement.** Démonstration directe : on chiffre chaque source, on combine, on élargit, puis on compare à la tolérance.

La résolution de 10 µm donne :

$$u_1 = \frac{10}{2\sqrt{3}} \approx 2{,}9 \text{ µm}$$

L'étalonnage à ± 15 µm donne :

$$u_2 = \frac{15}{\sqrt{3}} \approx 8{,}7 \text{ µm}$$

La dilatation $\Delta L = L\,\alpha\,\Delta\theta$ de 25 000 µm pour 2 °C est bornée ; on la divise par $\sqrt{3}$ :

$$u_3 = \frac{\Delta L}{\sqrt{3}} = \frac{25\,000 \times 11{,}5 \times 10^{-6} \times 2}{\sqrt{3}} \approx 0{,}33 \text{ µm}$$

La répétabilité sur 3 mesures donne :

$$u_4 = \frac{8}{\sqrt{3}} \approx 4{,}6 \text{ µm}$$

On additionne les carrés :

$$u_c^2 = u_1^2 + u_2^2 + u_3^2 + u_4^2 = \frac{100}{12} + 75 + \frac{0{,}575^2}{3} + \frac{64}{3} \approx 8{,}33 + 75 + 0{,}11 + 21{,}33 \approx 104{,}8$$

On prend la racine carrée, puis on élargit avec $k = 2$ :

$$u_c \approx 10{,}2 \text{ µm} \qquad U = k\,u_c \approx 2 \times 10{,}2 \approx 20 \text{ µm}$$

La largeur de l'intervalle annoncé dépasse la tolérance :

$$2U \approx 41 \text{ µm} > 16 \text{ µm}$$

**Conclusion.** Avec $U \approx 20$ µm, le pied à coulisse est plus flou que toute la tolérance de 16 µm : il ne convient pas pour contrôler un arbre g6.

:::

```python run
from math import sqrt

RESOLUTION = 10  # µm, 0.01 mm
CALIBRATION_HALF_WIDTH = 15  # µm, ± 0.015 mm
GAUGE_LENGTH = 25_000  # µm, 25 mm gauge block
EXPANSION_COEFFICIENT = 11.5e-6  # per °C, steel
TEMPERATURE_HALF_WIDTH = 2  # °C
STANDARD_DEVIATION = 8  # µm
MEASUREMENT_COUNT = 3
COVERAGE_FACTOR = 2
TOLERANCE = 16  # µm, shaft Ø 50 g6

expansion_per_degree = GAUGE_LENGTH * EXPANSION_COEFFICIENT  # µm per °C
thermal_half_width = expansion_per_degree * TEMPERATURE_HALF_WIDTH
uncertainties = {
    "résolution": RESOLUTION / (2 * sqrt(3)),
    "étalonnage": CALIBRATION_HALF_WIDTH / sqrt(3),
    "température": thermal_half_width / sqrt(3),
    "répétabilité": STANDARD_DEVIATION / sqrt(MEASUREMENT_COUNT),
}
for source, value in uncertainties.items():
    print(f"{source} : {value:.2f} µm")
sum_of_squares = sum(value ** 2 for value in uncertainties.values())
u_combined = sqrt(sum_of_squares)
expanded = COVERAGE_FACTOR * u_combined
interval_width = 2 * expanded
print(f"u_c = {u_combined:.1f} µm, U = {expanded:.0f} µm, "
      f"2U = {interval_width:.0f} µm")
if interval_width > TOLERANCE:
    print(f"2U dépasse la tolérance de {TOLERANCE} µm")
else:
    print("2U tient dans la tolérance")
```

**Sur le graphe.**

- **Barre verte.** La tolérance de l'arbre, 16 µm.
- **Barre rouge.** Le pied à coulisse, $2U \approx 41$ µm : plus de deux fois plus large que la tolérance.
- **Petite barre violette.** Le palmer, $2U \approx 3{,}6$ µm : elle tient plus de quatre fois dans la tolérance.
- **Interprétation.** Un instrument se choisit en comparant son $2U$ à la tolérance à contrôler.

## Exercice 7 — Une bague mesurée à 26 °C (exercice pivot : contrôle en atelier non climatisé)

**Difficulté : 5/5**

**Énoncé.** L'alésage d'une bague en acier est coté Ø 80 H7, soit de 80,000 à 80,030 mm à 20 °C. En plein été, l'atelier est à 26 °C : la moyenne de 5 mesures vaut 80,0332 mm, avec $s = 1{,}5$ µm. On admet que l'instrument est compensé en température.

Les sources d'incertitude sont les suivantes :

- **Température de la pièce.** $\theta = 26$ °C à ± 1 °C près.
- **Dilatation.** $\alpha = 11{,}5 \times 10^{-6}$ par °C, connu à ± $1 \times 10^{-6}$ par °C près.
- **Étalonnage.** L'instrument est étalonné à ± 2 µm.

Les trois bornes suivent des lois rectangulaires.

![Exercice 7 : bague Ø 80 H7 en acier mesurée à 26 °C ; à chaud l'alésage est plus grand ; la correction ramène la mesure à 20 °C ; tolérance de 80,000 à 80,030 mm ; mesure brute 80,0332 mm, au-dessus de la limite](img/gum-bague.svg)

**Rappel.** [Une grandeur proportionnelle](../fil-1-linearite/proportionnalite-fonctions.md) à une autre varie dans le même rapport : l'allongement d'une pièce est proportionnel à sa longueur et à l'écart de température, $\Delta D = D \, \alpha \, \Delta\theta$.

**Rappel.** [La loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) : si $X$ suit $\mathcal{N}(\mu, \sigma)$, alors $Z = (X - \mu)/\sigma$ suit $\mathcal{N}(0, 1)$, et $P(X > b) = P(Z > (b - \mu)/\sigma)$.

1. Faut-il rebuter la bague sur la mesure brute ?
2. Ramener la mesure à 20 °C.
3. Établir le budget d'incertitude du diamètre corrigé : $u_c$ et $U$.
4. La valeur vraie suit une loi normale centrée sur la valeur corrigée, d'écart type $u_c$. Quelle est la probabilité qu'elle dépasse 80,030 mm ? Conclure.

**Solution**

1. **Mesure brute.** 80,0332 dépasse 80,030 : on serait tenté de rebuter. Mais la tolérance vaut à 20 °C, et la bague chaude est dilatée.
2. **Correction.** $\Delta D = 80\,000 \times 11{,}5 \times 10^{-6} \times 6 = 5{,}52$ µm ; $D_{20} = 80{,}0332 - 0{,}0055 \approx 80{,}0277$ mm.
3. **Budget.** Température 0,53 µm, coefficient $\alpha$ 0,28 µm, étalonnage 1,15 µm, répétabilité 0,67 µm ; $u_c \approx 1{,}46$ µm, $U \approx 2{,}9$ µm.
4. **Risque.** La marge à la limite vaut $80{,}030 - 80{,}0277 = 2{,}3$ µm, soit $2{,}3 / 1{,}46 \approx 1{,}58$ écart type : $P \approx 5{,}6$ %. La bague est dans la tolérance, mais à moins de $U$ de la limite.

**Décision : ne pas rebuter la bague ; corrigée à 20 °C, elle vaut 80,0277 ± 0,0029 mm, avec un risque d'environ 6 % d'être hors tolérance : on la remesure au laboratoire à 20 °C avant de la livrer.**

::: demonstration

**Données.** $D \approx 80\,000$ µm ; $\Delta\theta = 26 - 20 = 6$ °C ; bornes ± 1 °C, ± $10^{-6}$ par °C, ± 2 µm ; $s = 1{,}5$ µm sur 5 mesures ; mesure brute 80,0332 mm ; limite haute 80,030 mm.

**On cherche.** Le diamètre à 20 °C, son incertitude et la probabilité de dépasser la limite.

**Raisonnement.** Démonstration directe : on corrige l'effet de la température par proportionnalité, on chiffre chaque source par la loi de propagation du GUM, puis on calcule une probabilité par la loi normale centrée réduite.

**Étape 1, la correction.** La dilatation est proportionnelle au diamètre et à l'écart de température :

$$\Delta D = D \, \alpha \, \Delta\theta = 80\,000 \times 11{,}5 \times 10^{-6} \times 6 = 5{,}52 \text{ µm}$$

On retire cette dilatation à la mesure brute :

$$D_{20} = 80{,}0332 - 0{,}00552 \approx 80{,}0277 \text{ mm}$$

**Étape 2, les sources liées à la température.** $\Delta D$ dépend de $\theta$ avec le coefficient $D \alpha$, et de $\alpha$ avec le coefficient $D \, \Delta\theta$ :

$$u_\theta = D \, \alpha \times \frac{1}{\sqrt{3}} = 0{,}92 \times 0{,}577 \approx 0{,}53 \text{ µm}$$

Le coefficient de dilatation, borné à $\pm 10^{-6}$ par °C, donne :

$$u_\alpha = D \, \Delta\theta \times \frac{10^{-6}}{\sqrt{3}} = 0{,}48 \times 0{,}577 \approx 0{,}28 \text{ µm}$$

**Étape 3, les sources de l'instrument.** L'étalonnage suit une loi rectangulaire, la répétabilité est de type A :

$$u_{\text{étal}} = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ µm} \qquad u_{\text{rép}} = \frac{1{,}5}{\sqrt{5}} \approx 0{,}67 \text{ µm}$$

**Étape 4, la combinaison.** On ajoute les carrés, en µm², puis on prend la racine :

$$u_c^2 \approx 0{,}282 + 0{,}077 + 1{,}333 + 0{,}450 = 2{,}142 \qquad u_c \approx 1{,}46 \text{ µm}$$

L'incertitude élargie vaut alors :

$$U = 2 \times 1{,}46 \approx 2{,}9 \text{ µm}$$

**Étape 5, la probabilité.** On centre et on réduit la limite haute :

$$z = \frac{80{,}030 - 80{,}0277}{0{,}00146} \approx \frac{2{,}3}{1{,}46} \approx 1{,}58$$

La table de la loi normale donne :

$$P(Z > 1{,}58) \approx 0{,}056$$

**Conclusion.** La mesure brute aurait rebuté une bonne pièce ; corrigée, la bague est dans la tolérance, mais avec un risque d'environ 5,6 % d'être hors tolérance, car la marge de 2,3 µm est plus petite que $U \approx 2{,}9$ µm.

:::

```python run
from math import sqrt
from statistics import NormalDist

RAW_MEAN_MM = 80.0332
UPPER_LIMIT_MM = 80.030
DIAMETER_UM = 80_000
EXPANSION_PER_C = 11.5e-6
EXPANSION_BOUND_PER_C = 1e-6
TEMPERATURE_GAP_C = 6.0
TEMPERATURE_BOUND_C = 1.0
CALIBRATION_BOUND_UM = 2.0
DEVIATION_UM = 1.5
MEASURE_COUNT = 5
COVERAGE_FACTOR = 2
UM_PER_MM = 1000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


correction_um = DIAMETER_UM * EXPANSION_PER_C * TEMPERATURE_GAP_C
corrected_mm = RAW_MEAN_MM - correction_um / UM_PER_MM
budget = {
    "température": DIAMETER_UM * EXPANSION_PER_C * TEMPERATURE_BOUND_C / sqrt(3),
    "coefficient α": DIAMETER_UM * TEMPERATURE_GAP_C * EXPANSION_BOUND_PER_C / sqrt(3),
    "étalonnage": CALIBRATION_BOUND_UM / sqrt(3),
    "répétabilité": DEVIATION_UM / sqrt(MEASURE_COUNT),
}
combined = sqrt(sum(u**2 for u in budget.values()))
margin_um = (UPPER_LIMIT_MM - corrected_mm) * UM_PER_MM
risk = 1 - NormalDist().cdf(margin_um / combined)

raw_verdict = "au-dessus de la limite" if RAW_MEAN_MM > UPPER_LIMIT_MM else "dans la tolérance"
print(f"mesure brute : {raw_verdict}")
print(f"correction {fr(correction_um)} µm, diamètre à 20 °C ≈ {fr(corrected_mm, 4)} mm")
for name, u in budget.items():
    print(f"  {name} : {fr(u)} µm")
print(f"u_c ≈ {fr(combined)} µm, U ≈ {fr(COVERAGE_FACTOR * combined, 1)} µm")
print(f"marge {fr(margin_um, 1)} µm, risque de dépasser la limite ≈ {fr(100 * risk, 1)} %")
```

![Exercice 7 : diamètre de la bague en µm au-dessus de 80 mm ; mesure brute 33,2 ; correction de dilatation − 5,52 ; valeur à 20 °C 27,7 ; cloche d'écart type u_c ≈ 1,46 µm ; intervalle ± U ≈ ± 2,9 µm de 24,8 à 30,6 ; limite haute 30 ; aire au-delà de la limite ≈ 5,6 %](img/gum-bague-graphe.svg)

**Sur le graphe.**

- **Point rouge.** La mesure brute, 33,2 µm au-dessus de 80 mm, est hors tolérance.
- **Flèche orange.** La correction de dilatation la ramène de 5,52 µm, à 27,7 µm.
- **Cloche violette.** C'est la loi de la valeur vraie, d'écart type 1,46 µm ; l'intervalle $\pm U$ dépasse la limite haute.
- **Aire rouge.** La part de la cloche au-delà de 30 µm vaut environ 5,6 %.
- **Interprétation.** Corriger la température évite un faux rebut ; l'incertitude, elle, dit s'il faut encore douter.

# Ce qu'il faut retenir

- Un résultat de mesure s'écrit toujours avec son incertitude élargie et son facteur $k$.
- Une erreur bornée à $\pm a$ donne une incertitude-type de type B.
  - $\boldsymbol{u = \dfrac{a}{\sqrt{3}}}$
- $n$ mesures répétées donnent une incertitude-type de type A sur leur moyenne.
  - $\boldsymbol{u = \dfrac{s}{\sqrt{n}}}$
- Les sources se combinent par la racine de la somme des carrés, puis on élargit.
  - $\boldsymbol{u_c = \sqrt{\textstyle\sum u_i^2}}$
  - $\boldsymbol{U = 2 \, u_c}$
- Le budget montre les sources dominantes : c'est sur elles qu'il faut agir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Chiffrer une erreur bornée | $u = a / \sqrt{3}$ | Les formules |
| Chiffrer une résolution | $u = r / (2\sqrt{3})$ | Les formules |
| Exploiter des mesures répétées | $u = s / \sqrt{n}$ | Les formules |
| Calculer moyenne, $s$ et $u$ d'une série | $u = s / \sqrt{n}$ | Exercice 1 |
| Combiner les sources | $u_c = \sqrt{\sum u_i^2}$ | Les formules |
| Voir la source qui domine | comparer les $u_i^2$ | Exercice 2 |
| Énoncer un résultat | valeur $\pm U$, $U = 2 u_c$, $k = 2$ | Exemple travaillé |
| Contrôler un budget | simulation de Monte-Carlo | Exercice 3 |
| Propager dans un modèle affine | coefficients $\partial f / \partial x_i$ constants | Exercice 4 |
| Propager dans un modèle non linéaire | dérivées partielles au point mesuré | Exercice 5 |
| Choisir un instrument | comparer $2U$ à la tolérance | Exercice 6 |
| Corriger la température et chiffrer le risque | $\Delta D = D \alpha \Delta\theta$, $P(Z > z)$ | Exercice 7 |

# Ressources et liens

- [Vidéos : incertitude de mesure, méthode GUM (YouTube)](https://www.youtube.com/results?search_query=incertitude+de+mesure+GUM+incertitude+type)
- [Vidéos : budget d'incertitude, exemple en métrologie (YouTube)](https://www.youtube.com/results?search_query=budget+d%27incertitude+m%C3%A9trologie+exemple)
- [BIPM, le GUM : JCGM 100:2008 (PDF officiel en français)](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)
- [Wikipédia, incertitude de mesure](https://fr.wikipedia.org/wiki/Incertitude_de_mesure)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
