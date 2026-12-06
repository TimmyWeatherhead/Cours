---
titre: L'incertitude de mesure : le GUM et le budget d'incertitude
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, GUM, incertitude-type, budget d'incertitude, loi rectangulaire, JCGM 100]
ordre: 3
resume: Aucune mesure n'est exacte. Le GUM transforme chaque source d'erreur en une incertitude-type, les combine par la racine de la somme des carrés, puis élargit le résultat pour couvrir 95 % : on énonce une valeur avec son incertitude, et le budget montre où progresser.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [chaînes de cotes, méthode RSS](chaine-de-cotes-extremes-rss.md) (Tle) · [écart-type](../fil-4-statistiques/statistiques-descriptives.md) et [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4) · [fonctions de plusieurs variables](../fil-1-linearite/fonctions-plusieurs-variables.md) (fil 1) · **Sert à** : [incertitude sur MMT](mmt-incertitude-mesure.md), [décision de conformité](decision-conformite-capabilite-mesure.md) (BUT)

# Ce que la notion représente

## Une mesure a toujours un flou

Le palmer affiche 49,984 mm. Est-ce le vrai diamètre de l'arbre ? Pas exactement. L'affichage s'arrête au micromètre, le palmer lui-même a un petit défaut que son étalonnage a mesuré, la pièce est un peu plus chaude que 20 °C et s'est dilatée, et deux mesures de suite ne donnent pas la même valeur. Chaque cause ajoute un peu de **flou** autour de la valeur affichée.

Le **GUM** (*Guide pour l'expression de l'incertitude de mesure*, document JCGM 100 du Bureau international des poids et mesures) fixe une méthode commune à tous les laboratoires : lister les sources, chiffrer chacune par une **incertitude-type** $u_i$, les combiner, puis énoncer le résultat comme un intervalle.

![Mesurer le diamètre d'un arbre au palmer : quatre sources d'incertitude ; la résolution de l'affichage (1 µm), l'étalonnage du palmer (± 1 µm), la température de la pièce (± 1 °C), la répétabilité (5 mesures qui diffèrent un peu)](img/gum-sources.svg)

::: facile
On mesure un arbre avec un palmer.
Le nombre affiché est un peu différent du vrai diamètre.
Plusieurs causes créent cette différence.
Un guide officiel donne une méthode pour calculer ce flou.
:::

## Erreur et incertitude

L'**erreur** est l'écart entre la valeur mesurée et la vraie valeur : on ne la connaît jamais, sinon on la corrigerait. L'**incertitude** est la largeur de l'intervalle où la vraie valeur se trouve très probablement : elle, on peut l'estimer. Un résultat de mesure complet s'écrit donc :

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

Il se lit : la vraie valeur a environ 95 % de chances d'être entre 49,9822 et 49,9858 mm.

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
La vraie valeur est dans cet intervalle 95 fois sur 100.
:::

## Le vocabulaire

| Terme | Signification | Exemple au palmer |
|---|---|---|
| incertitude-type $u_i$ | écart-type attribué à une source | étalonnage : 0,58 µm |
| type A | $u_i$ tirée de mesures répétées | 5 mesures : 0,54 µm |
| type B | $u_i$ tirée d'une autre information (certificat, notice, bornes) | résolution : 0,29 µm |
| incertitude composée $u_c$ | combinaison de toutes les $u_i$ | 0,90 µm |
| facteur d'élargissement $k$ | multiplicateur qui fixe la probabilité couverte | $k = 2$, environ 95 % |
| incertitude élargie $U$ | demi-largeur de l'intervalle annoncé | 1,8 µm |
| budget d'incertitude | tableau de toutes les sources et de leur poids | 4 lignes, part de chacune |

> **À retenir** : une mesure s'énonce toujours avec son incertitude. Chaque source devient une incertitude-type ; on les combine par la racine de la somme des carrés, comme les tolérances de la méthode RSS ; on multiplie par $k = 2$ pour couvrir environ 95 %.

# Les formules

## Type B : une erreur bornée

Quand on sait seulement qu'une erreur est comprise entre $-a$ et $+a$, sans valeur plus probable qu'une autre, on la modélise par une **loi rectangulaire**. Son écart-type vaut :

$$u = \frac{a}{\sqrt{3}}$$

Pour l'étalonnage du palmer, garanti à ± 1 µm :

$$u_{\text{étal}} = \frac{1}{\sqrt{3}} \approx 0{,}58 \text{ µm}$$

Pour la résolution $r$ d'un affichage, l'erreur d'arrondi est au plus une demi-résolution, $a = r/2$ :

$$u_{\text{rés}} = \frac{r}{2\sqrt{3}} = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

**Ce que cela représente.** Le rectangle orange va de $-a$ à $+a$ : toutes les erreurs y sont également probables. Les traits violets sont à $\pm a/\sqrt{3} \approx \pm 0{,}58\,a$ : c'est l'écart-type du rectangle, plus petit que $a$ parce que les erreurs proches de 0 sont aussi fréquentes que les erreurs extrêmes.

![Évaluation de type B : une erreur dont on sait seulement qu'elle est entre −a et +a suit une loi rectangulaire ; son écart-type vaut a / √3, soit 0,58 a ; pour l'étalonnage ± 1 µm du palmer, u = 0,58 µm](img/gum-rect.svg)

## Type A : des mesures répétées

Quand on répète la mesure $n$ fois, on calcule l'[écart-type](../fil-4-statistiques/statistiques-descriptives.md) $s$ de la série. On retient la **moyenne** des mesures, et l'incertitude de cette moyenne est plus petite que $s$ :

$$s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2}$$

$$u = \frac{s}{\sqrt{n}}$$

Pour 5 mesures avec $s = 1{,}2$ µm :

$$u_{\text{rép}} = \frac{1{,}2}{\sqrt{5}} \approx 0{,}54 \text{ µm}$$

**Ce que cela représente.** Les cinq points violets s'étalent sur 3,2 µm ; la barre claire montre $\pm s$, la dispersion d'une mesure isolée. La barre foncée, plus courte, montre $\pm s/\sqrt{5}$ : la moyenne de cinq mesures est plus sûre qu'une seule, c'est le $\sigma/\sqrt{n}$ de l'[échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md).

![Évaluation de type A : cinq mesures du même diamètre, 49,9826 à 49,9858 mm ; moyenne 49,9840 mm ; écart-type s = 1,2 µm ; l'incertitude de la moyenne vaut s / √5 = 0,54 µm, plus petite que s](img/gum-typea.svg)

## Combiner et élargir

Les sources sont indépendantes : comme pour la [méthode RSS](chaine-de-cotes-extremes-rss.md), ce sont leurs carrés qui s'additionnent :

$$u_c = \sqrt{\sum_{i} u_i^2}$$

Si la grandeur mesurée $y$ est calculée à partir de plusieurs grandeurs, $y = f(x_1, \ldots, x_m)$, chaque $u(x_i)$ est d'abord multipliée par la [dérivée partielle](../fil-1-linearite/fonctions-plusieurs-variables.md) qui dit combien elle pèse sur $y$ :

$$u_c^2(y) = \sum_{i=1}^{m} \left( \frac{\partial f}{\partial x_i} \right)^2 u^2(x_i)$$

On élargit enfin l'intervalle pour couvrir environ 95 % :

$$U = k \, u_c \qquad k = 2$$

**Ce que cela représente.** La cloche est centrée sur la valeur mesurée, avec un écart-type $u_c = 0{,}90$ µm. La bande violette, à $\pm u_c$, ne couvre que 68 % des cas ; la bande orange, à $\pm 2 u_c$, en couvre 95 % : c'est l'incertitude élargie $U$, celle qu'on écrit à côté du résultat.

![Incertitude élargie : la valeur vraie suit une cloche centrée sur la mesure 49,9840 mm, d'écart-type u_c = 0,90 µm ; à ± u_c on couvre 68 %, à ± 2 u_c = ± 1,8 µm on couvre 95 % : c'est l'incertitude élargie U avec k = 2](img/gum-elargi.svg)

| Symbole | Signification | Exemple au palmer |
|---|---|---|
| $a$ | demi-largeur d'une erreur bornée | ± 1 µm (étalonnage) |
| $a / \sqrt{3}$ | incertitude-type de type B, loi rectangulaire | 0,58 µm |
| $r / (2\sqrt{3})$ | incertitude-type due à la résolution $r$ | 0,29 µm |
| $s / \sqrt{n}$ | incertitude-type de type A, moyenne de $n$ mesures | 0,54 µm |
| $u_c = \sqrt{\sum u_i^2}$ | incertitude composée | 0,90 µm |
| $U = k \, u_c$ | incertitude élargie, $k = 2$ | 1,8 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Chaînes de cotes,<br/>RSS (Tle)"] --> G["GUM, budget<br/>d'incertitude (BUT)"]
    S["Écart-type, loi<br/>normale (fil 4)"] --> G
    F["Dérivées partielles<br/>(fil 1)"] --> G
    G --> M["Incertitude<br/>sur MMT (BUT)"]
    G --> D["Décision de<br/>conformité (BUT)"]
```

Le budget d'incertitude reprend la racine de la somme des carrés des [chaînes de cotes](chaine-de-cotes-extremes-rss.md), cette fois pour les erreurs d'une **mesure**. Il s'appuie sur l'écart-type et la loi normale du fil 4, et, quand la grandeur est calculée, sur la différentielle des [fonctions de plusieurs variables](../fil-1-linearite/fonctions-plusieurs-variables.md).

Le maillon suivant applique la même méthode à la [machine à mesurer tridimensionnelle](mmt-incertitude-mesure.md). Puis la [décision de conformité](decision-conformite-capabilite-mesure.md) dira quoi faire d'une pièce mesurée près d'une limite, quand l'intervalle $\pm U$ chevauche cette limite.

# Exemple travaillé

**Le diamètre de l'arbre Ø 50 g6.** On mesure l'arbre au palmer numérique, de résolution 1 µm, étalonné à ± 1 µm. La pièce en acier ($\alpha = 11{,}5 \times 10^{-6}$ par °C) est à 20 °C à ± 1 °C près. Cinq mesures donnent une moyenne de 49,9840 mm avec $s = 1{,}2$ µm. Établir le budget d'incertitude et énoncer le résultat.

**Étape 1, la résolution.**

$$u_1 = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

**Étape 2, l'étalonnage.**

$$u_2 = \frac{1}{\sqrt{3}} \approx 0{,}58 \text{ µm}$$

**Étape 3, la température.** Pour 1 °C d'écart, un diamètre de 50 mm, soit 50 000 µm, varie de :

$$50\,000 \times 11{,}5 \times 10^{-6} \times 1 = 0{,}575 \text{ µm}$$

L'écart de température est borné à ± 1 °C, loi rectangulaire :

$$u_3 = \frac{0{,}575}{\sqrt{3}} \approx 0{,}33 \text{ µm}$$

**Étape 4, la répétabilité.**

$$u_4 = \frac{1{,}2}{\sqrt{5}} \approx 0{,}54 \text{ µm}$$

**Étape 5, combiner.**

$$u_c = \sqrt{0{,}29^2 + 0{,}58^2 + 0{,}33^2 + 0{,}54^2} = \sqrt{0{,}81} \approx 0{,}90 \text{ µm}$$

**Étape 6, élargir et énoncer.**

$$U = 2 \times 0{,}90 \approx 1{,}8 \text{ µm}$$

$$\varnothing = 49{,}9840 \text{ mm} \pm 0{,}0018 \text{ mm} \quad (k = 2)$$

On écrit la valeur avec autant de décimales que l'incertitude : écrire 49,98402 mm ferait croire à une précision qui n'existe pas.

![Exemple : budget d'incertitude du palmer ; incertitudes-types : résolution 0,29 µm, étalonnage 0,58 µm, température 0,33 µm, répétabilité 0,54 µm ; part dans u_c² : 10 %, 41 %, 14 %, 35 % ; u_c = 0,90 µm, U = 1,8 µm](img/gum-graphe-ex.svg)

**Sur le graphe.** La barre orange de l'étalonnage et la barre violette de la répétabilité sont les plus longues ; dans la colonne de droite, elles pèsent à elles deux 76 % de $u_c^2$. Pour réduire l'incertitude, il faut un palmer mieux étalonné ou plus de mesures ; changer pour un affichage plus fin, la barre bleue, ne gagnerait presque rien.

# Pièges classiques

> **Piège classique** : confondre erreur et incertitude. On ne retranche pas l'incertitude de la mesure : 49,9840 ± 0,0018 ne veut pas dire que le vrai diamètre est 49,9822. L'incertitude dit seulement jusqu'où la vraie valeur peut se trouver.

> **Piège n°2** : prendre la demi-résolution comme incertitude-type. Pour une résolution de 1 µm, $u$ vaut $1/(2\sqrt{3}) \approx 0{,}29$ µm, pas 0,5 µm. Une erreur bornée se divise toujours par $\sqrt{3}$.

> **Piège n°3** : donner $U$ sans dire $k$. « ± 1,8 µm » seul est ambigu : est-ce $k = 1$ (68 %) ou $k = 2$ (95 %) ? Le GUM impose d'écrire le facteur d'élargissement avec le résultat ; en mécanique, on utilise $k = 2$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La source qui domine

Un comparateur est étalonné à ± 2 µm et sa résolution est de 1 µm. Calculer l'incertitude-type de chaque source, puis leur combinaison.

**Solution**

$$u_{\text{étal}} = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ µm}$$

$$u_{\text{rés}} = \frac{1}{2\sqrt{3}} \approx 0{,}29 \text{ µm}$$

$$u_c = \sqrt{1{,}15^2 + 0{,}29^2} = \sqrt{1{,}42} \approx 1{,}19 \text{ µm}$$

Sans la résolution, on aurait 1,15 µm : elle n'ajoute que 3 %. Avec la somme des carrés, une source quatre fois plus petite qu'une autre compte à peine.

![Exercice 1 : comparateur ; étalonnage u = 1,15 µm, résolution u = 0,29 µm ; combinées à angle droit, elles donnent 1,19 µm : la résolution n'ajoute presque rien](img/gum-graphe-ex1.svg)

**Sur le graphe.** Le pas orange de l'étalonnage et le petit pas bleu de la résolution sont à angle droit ; la flèche violette qui les combine est presque aussi longue que le pas orange seul : 1,19 contre 1,15 µm.

## Exercice 2 — Vérifier le budget par simulation

Reprendre le budget du palmer. Tirer chaque source au hasard selon sa loi (rectangulaire pour la résolution, l'étalonnage et la température, normale pour la répétabilité), additionner, et recommencer 100 000 fois. Comparer l'écart-type et l'intervalle à 95 % au calcul du GUM.

```python run
import random, statistics

rng = random.Random(1)
x = []
for _ in range(100_000):
    resolution = rng.uniform(-0.5, 0.5)        # µm, demi-résolution
    etalonnage = rng.uniform(-1.0, 1.0)        # µm
    temperature = rng.uniform(-0.575, 0.575)   # µm, 50 mm × 11,5e-6 × 1 °C
    repetabilite = rng.gauss(0, 1.2 / 5 ** 0.5)  # µm, s / racine de n
    x.append(resolution + etalonnage + temperature + repetabilite)

x.sort()
print("u_c simulée :", round(statistics.stdev(x), 2), "µm")
print("intervalle à 95 % :", round(x[2_500], 2), "à", round(x[97_500], 2), "µm")
```

**Solution**

La simulation donne un écart-type de 0,90 µm, comme le calcul, et un intervalle à 95 % de −1,75 à +1,75 µm, très proche de $\pm U = \pm 1{,}8$ µm. Cette méthode, dite de **Monte-Carlo**, est décrite dans le document JCGM 101, compagnon du GUM. Elle ne suppose ni que le modèle est linéaire ni que le résultat suit une loi normale : on s'en sert pour contrôler un budget, ou quand le calcul par les dérivées devient douteux.

![Exercice 2 : histogramme de 100 000 erreurs simulées en tirant les quatre sources au hasard ; il épouse la cloche d'écart-type 0,90 µm du calcul GUM ; 95 % des valeurs sont entre −1,75 et +1,75 µm](img/gum-graphe-ex2.svg)

**Sur le graphe.** L'histogramme violet suit de près la cloche orange du calcul GUM : la somme de quatre sources, dont trois rectangulaires, ressemble déjà à une loi normale. Les barres grises des deux bords sont les 5 % qui sortent de $\pm 1{,}75$ µm.

## Exercice 3 — Le bon instrument (exercice pivot : contrôle de réception)

On voudrait contrôler l'arbre Ø 50 g6 (tolérance 16 µm) avec un pied à coulisse : résolution 0,01 mm, étalonné à ± 0,015 mm, dans un atelier à 20 ± 2 °C ; trois mesures d'une cale de 25 mm donnent $s = 8$ µm. Établir le budget en micromètres et conclure.

![Exercice 3 : 1. pied à coulisse, résolution 0,01 mm, étalonné à ± 0,015 mm. 2. Incertitude élargie : pied à coulisse U ≈ 20 µm, palmer U ≈ 1,8 µm, à comparer à la tolérance de 16 µm de l'arbre g6 : le pied à coulisse est plus flou que toute la tolérance](img/gum-graphe-ex3.svg)

**Solution**

Résolution de 10 µm :

$$u_1 = \frac{10}{2\sqrt{3}} \approx 2{,}9 \text{ µm}$$

Étalonnage à ± 15 µm :

$$u_2 = \frac{15}{\sqrt{3}} \approx 8{,}7 \text{ µm}$$

Température, ± 2 °C sur 25 mm :

$$u_3 = \frac{25\,000 \times 11{,}5 \times 10^{-6} \times 2}{\sqrt{3}} \approx 0{,}33 \text{ µm}$$

Répétabilité, 3 mesures :

$$u_4 = \frac{8}{\sqrt{3}} \approx 4{,}6 \text{ µm}$$

Combinaison et élargissement :

$$u_c = \sqrt{2{,}9^2 + 8{,}7^2 + 0{,}33^2 + 4{,}6^2} = \sqrt{104{,}8} \approx 10{,}2 \text{ µm}$$

$$U = 2 \times 10{,}2 \approx 20 \text{ µm}$$

L'intervalle $\pm U$ fait 41 µm de large, plus que toute la tolérance de 16 µm : le pied à coulisse ne peut pas dire si un arbre g6 est bon. Il faut le palmer de l'exemple ($U = 1{,}8$ µm) ou une machine à mesurer.

**Sur le graphe.** La barre verte est la tolérance de l'arbre, 16 µm. La barre rouge du pied à coulisse, $2U$ = 41 µm, est plus de deux fois plus large : sa seule incertitude déborde de la tolérance. La petite barre violette du palmer, 3,6 µm, tient plus de quatre fois dans la tolérance.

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
| Combiner les sources | $u_c = \sqrt{\sum u_i^2}$ | Les formules |
| Énoncer un résultat | valeur $\pm U$, $U = 2 u_c$, $k = 2$ | Exemple travaillé |
| Contrôler un budget | simulation de Monte-Carlo | Exercice 2 |
| Choisir un instrument | comparer $2U$ à la tolérance | Exercice 3 |

# Ressources et liens

- [Vidéos : incertitude de mesure, méthode GUM (YouTube)](https://www.youtube.com/results?search_query=incertitude+de+mesure+GUM+incertitude+type)
- [Vidéos : budget d'incertitude, exemple en métrologie (YouTube)](https://www.youtube.com/results?search_query=budget+d%27incertitude+m%C3%A9trologie+exemple)
- [BIPM, le GUM : JCGM 100:2008 (PDF officiel en français)](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)
- [Wikipédia, incertitude de mesure](https://fr.wikipedia.org/wiki/Incertitude_de_mesure)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
