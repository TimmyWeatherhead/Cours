---
id: Timmy-MAT-3EM-RCAR-001
titre: Racines carrées
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, racines carrées, carrés parfaits, simplification, aires SI, encadrement]
ordre: 4
resume: La racine carrée est la réciproque du carré : elle fait redescendre une aire en longueur (m² → m), une section en diamètre (mm² → mm). On apprend à la calculer exactement quand c'est possible (carrés parfaits, simplification k√(b)), à l'encadrer sinon, et à ne jamais la casser en somme. Les calculs conservent les valeurs exactes de bout en bout.
---

> **Fil rouge 2 (grandeurs & mesures, SI) et fil 3 (géométrie)** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md) et [puissances](03-puissances-prefixes-si-ecriture-scientifique.md) (chapitres 2-3) · **Sert à** : [Thalès](10-theoreme-de-thales.md) et [cosinus](11-trigonometrie-cosinus.md) (ch. 10-11) → [géométrie dans l'espace](12-geometrie-dans-l-espace.md) (ch. 12) → racines de polynômes (2de-1re)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · carrés parfaits, racine carrée d'un nombre positif, racines et opérations (produit, quotient), valeur approchée, équations $x^2 = a$

# Ce que la notion représente

## Le carré et sa réciproque : de l'aire au côté

Élever au carré, c'est calculer une **aire** : un carré de côté $a$ a pour aire $a^2$. La **racine carrée** fait le chemin en sens inverse : si un carré a pour aire $A$, son côté vaut $\sqrt{A}$.

$$7^2 = 49 \qquad\Longleftrightarrow\qquad \sqrt{49} = 7$$

C'est exactement le geste de « remonter la formule » du [chapitre 6](06-equations-calcul-litteral.md), appliqué au carré. Les **unités du SI** suivent le même mouvement : l'aire est en m², le côté en m — la racine carrée fait « descendre d'un cran » l'exposant de l'unité : $\sqrt{49\ \text{m}^2} = 7\ \text{m}$. De même pour les sections de pièces mécaniques : une section en mm² donne un diamètre en mm.

**Carrés parfaits.** Un **carré parfait** est le carré d'un entier : 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144… Pour ces nombres, la racine carrée est **exacte** : $\sqrt{144} = 12$. Pour les autres, $\sqrt{a}$ existe toujours (dès que $a \geq 0$) mais n'est pas un entier — on l'**encadre** ou on l'approche.

::: facile
Le carré : côté × côté = aire.
La racine carrée : de l'aire, retrouver le côté.
$\sqrt{49} = 7$ parce que $7 \times 7 = 49$.
49 est un carré parfait : la racine est exacte.
Sinon, on encadre $\sqrt{a}$ entre deux nombres.
:::

## La racine carrée est le côté positif

L'équation $x^2 = 49$ a **deux solutions** : $x = 7$ et $x = -7$, car $(-7)^2 = 49$. Mais le symbole $\sqrt{\phantom{a}}$ désigne **uniquement la solution positive** :

$$x^2 = a \quad (a > 0) \quad\Longleftrightarrow\quad x = \sqrt{a} \ \ \text{ou} \ \ x = -\sqrt{a}$$

C'est une **définition**, pas un calcul : $\sqrt{49} = 7$, jamais $-7$. Et pour $a < 0$, l'équation $x^2 = a$ n'a **aucune solution**, car un carré n'est jamais négatif : $\sqrt{-4}$ n'existe pas (au programme de 3e ; les nombres complexes sont une autre histoire, pour bien plus tard).

![Demi-droite graduée : les deux points −7 et 7, solutions de x² = 49, marqués ; seul 7 est entouré et étiqueté « √49 » : la racine carrée désigne le côté positif](img/racines-demi-droite.svg)

::: facile
$x^2 = a$ a deux solutions : $\sqrt{a}$ et $-\sqrt{a}$.
Le symbole $\sqrt{a}$ veut dire : la solution **positive**.
Si $a$ est négatif : pas de solution du tout.
:::

## Multiplier et diviser des racines

Les racines carrées se **multiplient et se divisent** terme à terme :

$$\sqrt{a} \times \sqrt{b} = \sqrt{a \times b} \qquad\qquad \frac{\sqrt{a}}{\sqrt{b}} = \sqrt{\frac{a}{b}} \quad (b \neq 0)$$

**Pourquoi ?** Parce que $\left(\sqrt{a} \times \sqrt{b}\right)^2 = \left(\sqrt{a}\right)^2 \times \left(\sqrt{b}\right)^2 = a \times b$ (règle $(uv)^2 = u^2v^2$ du [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)) : le produit $\sqrt{a}\sqrt{b}$ est donc **un** nombre positif dont le carré vaut $ab$ — et le seul, car le positif est unique. C'est exactement $\sqrt{ab}$.

**Mais attention, la somme ne passe pas sous la racine** : $\sqrt{a} + \sqrt{b} \neq \sqrt{a + b}$. Contre-exemple à retenir : $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$, alors que $\sqrt{9 + 16} = \sqrt{25} = 5$. La racine carrée « distribue » sur les produits, **jamais sur les sommes**.

::: facile
$\sqrt{a} \times \sqrt{b} = \sqrt{a \times b}$ : oui.
$\sqrt{a} \div \sqrt{b} = \sqrt{a/b}$ : oui.
$\sqrt{a} + \sqrt{b} = \sqrt{a + b}$ : **non, jamais**.
Test : $\sqrt{9} + \sqrt{16} = 7$, mais $\sqrt{25} = 5$.
:::

## Simplifier : sortir les carrés de la racine

Simplifier $\sqrt{a}$, c'est l'écrire $k\sqrt{b}$ avec $b$ le plus petit possible. La méthode : chercher dans $a$ un **facteur carré parfait**, puis le sortir :

$$\sqrt{50} = \sqrt{25 \times 2} = \sqrt{25} \times \sqrt{2} = 5\sqrt{2}$$

La valeur ne change pas : $5\sqrt{2} \approx 7{,}071 = \sqrt{50}$ (égalité exacte, l'approximation n'est là que pour le contrôle). Cette écriture $5\sqrt{2}$ est **exacte**, là où 7,07 est un arrondi — c'est toute la différence entre simplifier et arrondir.

![Rectangle de côtés √2 et √8, d'aire √2 × √8 = √16 = 4, posé à côté du carré 2 × 2 de même aire : le produit des racines recompose la racine du produit](img/racines-produits.svg)

```mermaid
flowchart TB
    D["Définition<br/>√a : côté positif de x² = a"] --> P["Carrés parfaits<br/>racine exacte"]
    D --> E["Encadrement<br/>si a n'est pas un carré parfait"]
    D --> R["Produit et quotient<br/>√a·√b = √(ab)"]
    R --> S["Simplification<br/>√(k²·b) = k√b"]
    S --> G["Géométrie et SI<br/>m² → m, mm² → mm"]
```

> **À retenir** : la racine carrée est une opération, avec ses règles propres — elle passe sous le produit et le quotient, jamais sous la somme ; elle rend le côté positif ; et elle abaisse d'un cran l'exposant des unités du SI. Quand la racine n'est pas exacte, on garde l'écriture exacte $k\sqrt{b}$ et on n'arrondit qu'à la fin.

# Les formules

| Je veux | Formule | Condition | Remarque |
|---|---|---|---|
| retrouver le côté d'un carré | $c = \sqrt{A}$ | $A \geq 0$, en unités d'aire | m² → m |
| résoudre $x^2 = a$ | $x = \sqrt{a}$ ou $x = -\sqrt{a}$ | $a > 0$ | deux solutions |
| carré d'une racine | $\left(\sqrt{a}\right)^2 = a$ | $a \geq 0$ | les opérations se défaisent |
| racine d'un carré | $\sqrt{a^2} = a$ | $a \geq 0$ | le positif est unique |
| produit | $\sqrt{a \times b} = \sqrt{a} \times \sqrt{b}$ | $a, b \geq 0$ | distribue sur × |
| quotient | $\sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$ | $a \geq 0$, $b > 0$ | distribue sur ÷ |
| somme | $\sqrt{a} + \sqrt{b} \neq \sqrt{a+b}$ | — | **piège majeur** |
| simplifier | $\sqrt{k^2 \times b} = k\sqrt{b}$ | $k \geq 0$, $b \geq 0$ | sortir le carré parfait |

## Le regard du Système international

**La racine fait descendre les unités d'un cran.** Une grandeur en unité au carré (m², mm²) a sa racine en unité simple (m, mm) :

| Grandeur de départ | Racine | Unités SI |
|---|---|---|
| aire d'un carré | côté | $\sqrt{\text{m}^2} = \text{m}$ |
| section d'un cylindre | diamètre (via $\sqrt{4A/\pi}$) | $\sqrt{\text{mm}^2} = \text{mm}$ |
| aire massique inversée | épaisseur × racine | $\sqrt{\text{m}^2} = \text{m}$ |

**Homogénéité.** Les formules du tableau se vérifient comme au [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md) : dans $c = \sqrt{A}$, le membre de gauche est une longueur (m) et la racine d'une aire donne $\sqrt{\text{m}^2} = \text{m}$ ✓. De même la **masse volumique surfacique** d'une tôle : $q = \rho \times e$ (kg/m³ × m = kg/m²) ; on l'inverse en $e = \dfrac{q}{\rho}$ puis le côté en $c = \sqrt{A}$ — chaque étape recompose correctement ses unités (exercice 7).

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $\sqrt{a}$ | côté positif dont le carré vaut $a$ | même unité, exposant − 1 | $\sqrt{500\ \text{mm}^2}$ : section → diamètre |
| $A$ | aire, section | m², mm² | section de piston |
| $q$ | masse par unité d'aire (aire massique) | kg/m² | tôle : masse par m² |
| $c$ | côté | m | côté de la tôle |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    R["Racines carrées<br/>(ce chapitre)"] --> T["Thalès et cosinus<br/>(ch. 10-11)"]
    R --> G["Géométrie dans l'espace<br/>(ch. 12) : m³ → m"]
    R --> EQ["Remonter une formule<br/>(ch. 6, fil 5)"]
    R --> PY["Théorème de Pythagore<br/>diagonales et distances"]
    G --> PY2["Pythagore dans l'espace<br/>et racines cubiques (2de)"]
```

Ce chapitre complète la boîte à outils des inverses : fractions ([chapitre 2](02-nombres-rationnels-calcul-fractionnaire.md)) pour diviser, puissances ([chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)) pour les exposants, racines pour les **carrés**. Le [Pythagore : la justification au chapitre 11](11-trigonometrie-cosinus.md) en sera le grand consommateur (une diagonale vaut $\sqrt{a^2 + b^2}$), et la [géométrie dans l'espace](12-geometrie-dans-l-espace.md) prolongera avec $\sqrt{\text{m}^3} = \text{m}$ — la racine cubique, cousine de la racine carrée.

# Exemple travaillé

**La plaque passe-t-elle au four ?** Une plaque d'acier carrée de côté $c = 850$ mm doit entrer dans un four d'ouverture $1200$ mm (test de marge exigé − mesuré ≥ 0, comme à la [recette du CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)). Le chargement se fait **par la diagonale**. La plaque passe-t-elle ?

**Étape 1, la formule.** La diagonale d'un carré de côté $c$ vaut $d = c\sqrt{2}$ (on l'admet ici ; le [Pythagore : la justification au chapitre 11](11-trigonometrie-cosinus.md) la justifiera : $d^2 = c^2 + c^2 = 2c^2$, donc $d = \sqrt{2c^2} = c\sqrt{2}$).

**Étape 2, la valeur exacte.** On garde l'écriture exacte :

$$d = 850\sqrt{2}\ \text{mm}$$

**Étape 3, l'encadrement de $\sqrt{2}$.** On cherche deux carrés qui encadrent 2, de plus en plus près :

$$1{,}41^2 = 1{,}9881 < 2 \qquad 1{,}42^2 = 2{,}0164 > 2 \quad\Longrightarrow\quad 1{,}41 < \sqrt{2} < 1{,}42$$

En resserrant : $1{,}414^2 = 1{,}999396 < 2 < 2{,}002225 = 1{,}415^2$, donc $1{,}414 < \sqrt{2} < 1{,}415$.

**Étape 4, la diagonale, arrondie seulement à la fin.** Avec les deux bornes :

$$850 \times 1{,}414 = 1201{,}9\ \text{mm} \qquad 850 \times 1{,}415 = 1202{,}75\ \text{mm}$$

donc $1201{,}9 < 850\sqrt{2} < 1202{,}75$, et l'encadrement resserré donne $d \approx 1202{,}1$ mm (valeur exacte : $850\sqrt{2}$).

**Étape 5, la décision.** L'ouverture du four est de $1200$ mm et $1201{,}9 > 1200$ même avec l'encadrement le plus bas : **la plaque ne passe pas**, même par la diagonale. Décision : charger par le côté ($850$ mm $< 1200$ mm ✓, ça passe à plat), ou commander une plaque moins grande — mais la diagonale, non. Le contrôle du signe de l'écart ($1201{,}9 - 1200 = 1{,}9$ mm) évite de se tromper de sens dans la comparaison.

```python run
c = 850                    # mm, exact
d = c * 2 ** 0.5           # 2 ** 0.5 = √2, calcul en double précision
print(f"diagonale exacte : 850√2 mm")
print(f"encadrement : {850*1.414:.1f} < d < {850*1.415:.1f}")
print(f"valeur : d ≈ {d:.1f} mm ; four : 1200 mm ; passe : {d < 1200}")
```

![Carré de côté 850 mm avec sa diagonale tracée en violet, comparée à l'ouverture du four de 1200 mm dessinée en dessous : la diagonale (≈ 1202,1 mm) dépasse l'ouverture de 2,1 mm](img/racines-diagonale.svg)

**Sur le graphe.**

- **Carré.** La diagonale traverse du coin au coin : elle est plus longue que le côté, et même que l'ouverture du four.
- **Échelle.** Le dessin est à l'échelle : l'écart de 2 mm entre diagonale et ouverture se voit à peine — d'où l'importance du calcul, un coup d'œil ne suffit pas.
- **Interprétation.** La valeur exacte $850\sqrt{2}$ a servi de référence ; les arrondis ne sont intervenus qu'à la comparaison finale.

**Interprétation.** Ce réflexe — garder l'exact, encadrer la racine, comparer à la fin — est celui des contrôles de cotes : un arrondi trop tôt aurait pu donner $1202$ mm « arrondi » en $1200$, et faire passer la plaque par erreur.

# Pièges classiques

> **Piège 1 — Casser la somme.** $\sqrt{9 + 16} = \sqrt{25} = 5$, mais $\sqrt{9} + \sqrt{16} = 7$. La racine se distribue sur les **produits** ($\sqrt{a\times b} = \sqrt{a}\sqrt{b}$), jamais sur les sommes ni les différences : $\sqrt{a + b} \neq \sqrt{a} + \sqrt{b}$ et $\sqrt{a - b} \neq \sqrt{a} - \sqrt{b}$ **Détection :** la racine ne se distribue que sur un produit ou un quotient, jamais sur une somme.

> **Piège 2 — Oublier la solution négative de $x^2 = a$. L'équation $x^2 = 36$ a deux solutions : $x = 6$ et $x = -6$. Écrire « $x = \sqrt{36}$ » n'en donne qu'une. Mais attention au sens inverse : $\sqrt{36}$ **vaut** 6, jamais $-6$ — le symbole désigne le positif **Détection :** l'équation $x^2 = a$ a deux solutions $\pm\sqrt{a}$ ; le symbole $\sqrt{a}$ seul désigne le positif.

> **Piège 3 — Arrondir la racine avant de finir le calcul. Avec $c = 850$ mm, remplacer $\sqrt{2}$ par $1{,}41$ **avant** de multiplier, puis « arrondir » $1198{,}5$ en $1200$ mm, ferait conclure que la plaque passe — deux arrondis d'affilée ont mangé les 2 mm qui décidaient de tout. Règle du fil : **valeur exacte jusqu'au bout, un seul arrondi final** **Détection :** valeur exacte jusqu'au bout, un seul arrondi final, annoncé.

> **Piège 4 — Mélanger les unités au carré.** $\sqrt{500\ \text{cm}^2}$ est une longueur en cm ($\approx 22{,}4$ cm), pas en m. Si la formule veut des m, on convertit **l'aire d'abord** ($500\ \text{cm}^2 = 0{,}05\ \text{m}^2$), puis on prend la racine ($\sqrt{0{,}05} \approx 0{,}224$ m) — et non l'inverse : $\sqrt{500} \approx 22{,}4$ pris pour des mètres serait cent fois trop grand **Détection :** on convertit l'aire avant de prendre la racine, jamais l'inverse.

> **Piège 5 — Simplifier une somme de racines comme un produit.** $3\sqrt{2} + 5\sqrt{2} = 8\sqrt{2}$ (on compte des « $\sqrt{2}$ », comme des quarts), mais $3\sqrt{2} + 5\sqrt{3}$ ne se simplifie **pas** : les unités de compte sont différentes. Seuls les produits et quotients passent sous la racine **Détection :** une somme de racines ne se simplifie que si les radicandes sont égaux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Carrés parfaits et racines exactes (×1)

1. Calculer : $\sqrt{49}$, $\sqrt{144}$, $\left(\sqrt{6}\right)^2$, $\sqrt{10^4}$.
2. Résoudre $x^2 = 81$.
3. Résoudre $x^2 = 0{,}25$.

**Solution**

1. **Chercher le côté.**

   $$\sqrt{49} = 7 \quad (\text{car } 7 \times 7 = 49) \qquad \sqrt{144} = 12 \quad (\text{car } 12 \times 12 = 144)$$

   $$\left(\sqrt{6}\right)^2 = 6 \quad (\text{le carré défait la racine}) \qquad \sqrt{10^4} = \sqrt{(10^2)^2} = 10^2 = 100$$

2. **Deux solutions.** $x^2 = 81 \iff x = 9$ ou $x = -9$, car $9^2 = 81$ et $(-9)^2 = 81$. Le symbole $\sqrt{81}$ vaut 9 ; l'**équation** a, elle, deux solutions.

3. **Avec des décimaux.** $0{,}5^2 = 0{,}25$, donc $x = 0{,}5$ ou $x = -0{,}5$. Contrôle : $0{,}25 = \frac{1}{4}$, et $\sqrt{\frac{1}{4}} = \frac{1}{2}$ (le quotient passe sous la racine : $\sqrt{1/4} = \sqrt{1}/\sqrt{4} = 1/2$ ✓).

::: demonstration

**Données.** Un nombre $a \geq 0$ et l'équation $x^2 = a$.

**On cherche.** Toutes les solutions de l'équation, et la valeur de $\sqrt{a}$.

**Raisonnement.** Démonstration par disjonction de cas sur le signe de $a$, en utilisant l'unicité du positif.

**Étape 1, si $a > 0$.** Le nombre $\sqrt{a}$ est, **par définition**, l'unique nombre **positif** dont le carré vaut $a$. Alors $-\sqrt{a}$ est aussi solution, car :

$$(-\sqrt{a})^2 = (-1)^2 \times \left(\sqrt{a}\right)^2 = 1 \times a = a$$

(règle $(uv)^2 = u^2v^2$). Et il n'y en a pas d'autres : si $x > 0$ vérifie $x^2 = a$, alors $x = \sqrt{a}$ par unicité du positif ; si $x < 0$, alors $-x > 0$ vérifie $(-x)^2 = x^2 = a$, donc $-x = \sqrt{a}$, soit $x = -\sqrt{a}$.

**Étape 2, si $a = 0$.** $x^2 = 0 \iff x = 0$ : une seule solution, et $\sqrt{0} = 0$.

**Étape 3, si $a < 0$.** Pour tout $x$, $x^2 \geq 0 > a$ : aucune solution.

**Conclusion.** $x^2 = a$ a exactement deux solutions opposées quand $a > 0$, une seule quand $a = 0$, aucune quand $a < 0$. Le symbole $\sqrt{a}$ désigne toujours **la positive**.

:::

```python run
import math
print(math.sqrt(49), math.sqrt(144), math.sqrt(10**4))
print([x for x in (9, -9) if x**2 == 81], [x for x in (0.5, -0.5) if x**2 == 0.25])
```

![Deux demi-droites : x² = 81 avec ses deux solutions 9 et −9, la positive entourée « √81 » ; x² = 0,25 avec 0,5 et −0,5, la positive entourée « √0,25 »](img/racines-graphe-ex1.svg)

**Sur le graphe.**

- **Points.** Les solutions sont symétriques par rapport à 0 : le carré gomme le signe.
- **Entourage.** Seul le point positif porte le nom $\sqrt{a}$ : le symbole, lui, est à valeur unique.
- **Interprétation.** Résoudre une équation et calculer une racine sont deux questions différentes — ne pas confondre les réponses.

## Exercice 2 — Encadrer une racine (×1)

1. Encadrer $\sqrt{50}$ entre deux entiers consécutifs, puis entre deux décimaux au dixième.
2. Encadrer $\sqrt{90}$ entre deux décimaux au dixième.
3. Sans calculatrice, dire si $\sqrt{95}$ est plus proche de 9 ou de 10.

**Solution**

1. **Comparer les carrés, pas les racines.** $7^2 = 49$ et $8^2 = 64$ : comme 50 est entre 49 et 64, $\sqrt{50}$ est entre 7 et 8 (la fonction carré range les positifs dans le même ordre que leurs carrés). Pour le dixième :

   $$7{,}0^2 = 49 \qquad 7{,}1^2 = 50{,}41$$

   $49 < 50 < 50{,}41$, donc :

   $$7 < \sqrt{50} < 7{,}1$$

2. **Même méthode.** $9{,}4^2 = 88{,}36$ et $9{,}5^2 = 90{,}25$ :

   $$88{,}36 < 90 < 90{,}25 \quad\Longrightarrow\quad 9{,}4 < \sqrt{90} < 9{,}5$$

3. **Comparer aux carrés des deux candidats.** $9{,}5^2 = 90{,}25 < 95$ : donc $\sqrt{95} > 9{,}5$, il est plus près de 10 que de 9. (Précision : $9{,}7^2 = 94{,}09 < 95 < 96{,}04 = 9{,}8^2$, donc $9{,}7 < \sqrt{95} < 9{,}8$ : encore plus près de 10.)

::: demonstration

**Données.** Deux nombres positifs $u < v$.

**On cherche.** La comparaison de leurs racines carrées, et la méthode d'encadrement.

**Raisonnement.** Démonstration directe : la fonction carré conserve l'ordre sur les positifs.

**Étape 1, la croissance du carré.** Pour $0 \leq u < v$, on montre $u^2 < v^2$ :

$$v^2 - u^2 = (v - u)(v + u)$$

Or $v - u > 0$ et $v + u > 0$, donc $v^2 - u^2 > 0$ : le carré d'un positif plus grand est plus grand.

**Étape 2, la réciproque.** Contraposée : si $u^2 < v^2$ avec $u, v \geq 0$, alors $u < v$. En appliquant cela à $u = $ entier inférieur et $v = \sqrt{a}$ : si $n^2 < a$, alors $n < \sqrt{a}$.

**Étape 3, l'encadrement.** Chercher un encadrement de $\sqrt{a}$, c'est chercher des carrés **encadrant $a$** :

$$n^2 < a < (n+1)^2 \quad\Longrightarrow\quad n < \sqrt{a} < n+1$$

**Conclusion.** On n'encadre jamais la racine directement : on encadre **le carré**. Plus les carrés sont proches de $a$, plus l'encadrement est serré — c'est la dichotomie du fil 5 qui formalisera ce resserrement.

:::

```python run
for a in (50, 90, 95):
    n = int(a ** 0.5)
    print(f"√{a} : {n} < √{a} < {n+1}   (valeur ≈ {a**0.5:.4f})")
```

![Droite graduée de 7 à 8 : √50 repéré très près de 7 (49 en dessous, 50,41 au-dessus), avec les carrés des bornes écrits sous la droite](img/racines-encadrement.svg)

**Sur le graphe.**

- **Graduations.** Les carrés des bornes (49, 50,41) sont écrits : c'est **leur** comparaison qui place $\sqrt{50}$.
- **Position.** $\sqrt{50} \approx 7{,}071$ est bien plus près de 7 que de 7,1 : l'encadrement au dixième est large mais sûr.
- **Interprétation.** Un encadrement est une **garantie**, pas une valeur : il dit « entre », jamais « égal ».

## Exercice 3 — Produits et quotients de racines (×2)

Calculer exactement :

1. $\sqrt{2} \times \sqrt{8}$
2. $\dfrac{\sqrt{27}}{\sqrt{3}}$
3. $\sqrt{3} \times \sqrt{12}$
4. $\sqrt{\dfrac{4}{9}}$

**Solution**

1. **Tout sous la racine, puis carré parfait.**

   $$\sqrt{2} \times \sqrt{8} = \sqrt{2 \times 8} = \sqrt{16} = 4$$

2. **Le quotient descend sous la racine.**

   $$\frac{\sqrt{27}}{\sqrt{3}} = \sqrt{\frac{27}{3}} = \sqrt{9} = 3$$

3. **Produit qui tombe juste.**

   $$\sqrt{3} \times \sqrt{12} = \sqrt{36} = 6$$

4. **Haut et bas séparément** (comme une conversion du [chapitre 2](02-nombres-rationnels-calcul-fractionnaire.md)) :

   $$\sqrt{\frac{4}{9}} = \frac{\sqrt{4}}{\sqrt{9}} = \frac{2}{3}$$

::: demonstration

**Données.** Des nombres $a \geq 0$ et $b \geq 0$, et $b > 0$ pour le quotient.

**On cherche.** Les règles du produit et du quotient des racines carrées.

**Raisonnement.** Démonstration directe : on montre que le produit proposé est un positif dont le carré vaut $ab$, puis on invoque l'unicité du positif.

**Étape 1, le produit est un candidat.** Posons $u = \sqrt{a} \times \sqrt{b}$. C'est un produit de positifs, donc positif. Son carré :

$$u^2 = \left(\sqrt{a} \times \sqrt{b}\right)^2 = \left(\sqrt{a}\right)^2 \times \left(\sqrt{b}\right)^2 = a \times b$$

(règle $(uv)^2 = u^2v^2$, [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)).

**Étape 2, l'unicité conclut.** $u$ est **le** nombre positif dont le carré vaut $ab$ ; or cette description est exactement celle de $\sqrt{ab}$. Deux nombres positifs de même carré sont égaux, donc :

$$\sqrt{a} \times \sqrt{b} = \sqrt{ab}$$

**Étape 3, le quotient.** Même raisonnement avec $v = \dfrac{\sqrt{a}}{\sqrt{b}}$ (positif dès que $a > 0$) :

$$v^2 = \frac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \frac{a}{b} \quad\Longrightarrow\quad v = \sqrt{\frac{a}{b}}$$

**Conclusion.** Produit et quotient passent sous la racine, par unicité du positif. La somme n'a pas d'équivalent : $(\sqrt{a} + \sqrt{b})^2 = a + b + 2\sqrt{ab} \neq a + b$ — le terme croisé $2\sqrt{ab}$ empêche tout.

:::

```python run
import math
print(math.sqrt(2)*math.sqrt(8), math.sqrt(27)/math.sqrt(3), math.sqrt(3)*math.sqrt(12), math.sqrt(4/9))
```

![Rectangle √2 × √8 d'aire 4 à côté du carré 2 × 2 de même aire : même surface, deux formes, une seule valeur](img/racines-produits.svg)

**Sur le graphe.**

- **Deux formes.** Le rectangle allongé et le carré ont la même aire : $\sqrt{2} \times \sqrt{8} = \sqrt{16} = 4 = 2^2$.
- **Lecture.** Les côtés du carré (2 et 2) sont la « réponse » ; les côtés du rectangle (√2 et √8) sont les « données ».
- **Interprétation.** Le produit des racines recompose la racine du produit : l'aire ne dépend pas de la forme du rectangle.

## Exercice 4 — Simplifier les racines (×2)

Écrire sous la forme $k\sqrt{b}$ avec $b$ le plus petit possible :

1. $\sqrt{50}$
2. $\sqrt{72}$
3. $\sqrt{300}$
4. Comparer $3\sqrt{2}$ et $2\sqrt{3}$.

**Solution**

1. **Sortir le carré parfait 25.**

   $$\sqrt{50} = \sqrt{25 \times 2} = \sqrt{25} \times \sqrt{2} = 5\sqrt{2}$$

2. **Le plus grand carré qui divise 72 est 36.**

   $$\sqrt{72} = \sqrt{36 \times 2} = 6\sqrt{2}$$

   (avec 4 seulement on aurait $\sqrt{72} = 2\sqrt{18}$, exact mais pas terminé : il reste $\sqrt{18} = 3\sqrt{2}$, d'où $6\sqrt{2}$ — mieux vaut chercher le **plus grand** carré d'entrée.)

3. **100 divise 300.**

   $$\sqrt{300} = \sqrt{100 \times 3} = 10\sqrt{3}$$

4. **Comparer les carrés** (positifs dans le même ordre que leurs carrés, exercice 2) :

   $$\left(3\sqrt{2}\right)^2 = 9 \times 2 = 18 \qquad \left(2\sqrt{3}\right)^2 = 4 \times 3 = 12$$

   $18 > 12$, donc $3\sqrt{2} > 2\sqrt{3}$.

::: demonstration

**Données.** Un entier $a \geq 0$ qui s'écrit $a = k^2 \times b$ avec $k \geq 0$ et $b \geq 0$.

**On cherche.** L'écriture $\sqrt{a} = k\sqrt{b}$, et sa validité.

**Raisonnement.** Démonstration directe : la règle du produit appliquée en sens inverse.

**Étape 1, la décomposition.** Si $a = k^2 \times b$, alors, par la règle du produit :

$$\sqrt{a} = \sqrt{k^2 \times b} = \sqrt{k^2} \times \sqrt{b} = k\sqrt{b}$$

car $\sqrt{k^2} = k$ pour $k \geq 0$ (le positif est unique).

**Étape 2, le choix de $b$.** L'écriture est d'autant plus simple que $b$ est petit : on cherche donc le **plus grand carré parfait** qui divise $a$. Si $b$ contient encore un facteur carré $m^2$, on recommence : $k\sqrt{b} = km\sqrt{b/m^2}$.

**Étape 3, la comparaison.** Pour comparer deux écritures $k\sqrt{b}$ et $k'\sqrt{b'}$, on compare leurs **carrés** :

$$\left(k\sqrt{b}\right)^2 = k^2 b \qquad \left(k'\sqrt{b'}\right)^2 = k'^2 b'$$

et, les deux nombres étant positifs, l'ordre des carrés est l'ordre des nombres (exercice 2).

**Conclusion.** Simplifier, c'est sortir les carrés de la racine, un par un, jusqu'à épuisement ; comparer deux racines, c'est comparer leurs carrés. Toutes ces écritures sont **exactes** — aucune approximation n'a été faite.

:::

```python run
import math
for a in (50, 72, 300):
    print(f"√{a} = {math.isqrt(a) if (math.isqrt(a))**2==a else '?'} ... simplification :")
for k, b in ((5,2),(6,2),(10,3)):
    print(f"{k}√{b} = √{k*k*b} = {math.sqrt(k*k*b):.6f}")
print(f"(3√2)² = {(3*math.sqrt(2))**2} ; (2√3)² = {(2*math.sqrt(3))**2}")
```

![Arbre de factorisation : 50 = 25 × 2, le carré 25 sort de la racine sous forme 5, il reste 5√2 ; même schéma pour 72 = 36 × 2 et 300 = 100 × 3](img/racines-simplification.svg)

**Sur le graphe.**

- **Arbres.** Chaque nombre se décompose en **carré × reste** ; seul le carré sort de la racine.
- **Restes.** 2, 2 et 3 ne contiennent plus aucun facteur carré : les écritures sont terminées.
- **Interprétation.** $5\sqrt{2}$, $6\sqrt{2}$ et $10\sqrt{3}$ sont des valeurs **exactes** : on peut les comparer, les additionner entre elles, les élever au carré — sans jamais arrondir.

## Exercice 5 — La section du piston (×3, exercice pivot : usinage)

**Énoncé.** Un vérin hydraulique doit développer sa course sur une section de piston $S = 500\ \text{mm}^2$ (la force du vérin se calcule avec $F = p \times S$ dans la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)).

![Disque de section 500 mm² avec son diamètre cherché ; la formule S = π d²/4 écrite à côté, puis l'inversion d = √(4S/π) avec les unités mm² → mm](img/racines-piston.svg)

1. Rappeler la formule de la section d'un disque de diamètre $d$, puis l'inverser pour obtenir $d$.
2. Calculer $d$ exactement, puis en valeur approchée au dixième de millimètre (arrondi final uniquement).
3. Vérifier en avant, avec la valeur exacte, que la section vaut bien 500 mm².
4. Le fournisseur propose des pistons de 25 mm de diamètre. Quelle section offre-t-il, et quelle erreur relative cela fait-il sur la section ?

**Solution**

1. **La formule et sa réciproque.** La section d'un disque de diamètre $d$ :

$$S = \pi \times \frac{d^2}{4} = \frac{\pi d^2}{4}$$

On **remonte la formule** (geste du [chapitre 6](06-equations-calcul-litteral.md)) : on multiplie par 4, on divise par $\pi$, puis on prend la racine carrée — c'est un carré qu'on défait :

$$d^2 = \frac{4S}{\pi} \quad\Longrightarrow\quad d = \sqrt{\frac{4S}{\pi}}$$

(On ne garde que le positif : un diamètre est une longueur.)

2. **Valeur exacte, puis un seul arrondi.**

$$d = \sqrt{\frac{4 \times 500}{\pi}} = \sqrt{\frac{2000}{\pi}}\ \text{mm}$$

C'est la valeur exacte. Pour l'affichage : $\frac{2000}{\pi} \approx 636{,}62\ \text{mm}^2$, donc :

$$d \approx 25{,}23\ \text{mm} \quad\text{soit, au dixième :}\quad d \approx 25{,}2\ \text{mm}$$

Unités : la section est en mm², la racine donne des mm ✓ ($\sqrt{\text{mm}^2} = \text{mm}$).

3. **Vérification en avant, sans rien réarrondir.** Avec $d^2 = \frac{2000}{\pi}$ exact :

$$S = \frac{\pi d^2}{4} = \frac{\pi}{4} \times \frac{2000}{\pi} = \frac{2000}{4} = 500\ \text{mm}^2 \;✓$$

Le $\pi$ se simplifie **exactement** : la vérification est parfaite, parce qu'aucun arrondi n'est entré dans la chaîne.

4. **La section du piston de 25 mm.**

$$S' = \frac{\pi \times 25^2}{4} = \frac{625\pi}{4} \approx 490{,}87\ \text{mm}^2$$

Erreur relative sur la section :

$$\frac{S' - 500}{500} = \frac{490{,}87 - 500}{500} \approx -0{,}0183 \approx -1{,}8\ \%$$

**Décision** : le piston de 25 mm offre environ 1,8 % de section en moins — acceptable ou non selon la tolérance du cahier des charges ; en tout cas, on l'annonce avec son écart, pas comme « équivalent ».

::: demonstration

**Données.** Une section imposée $S > 0$ ; la formule $S = \frac{\pi d^2}{4}$ reliant section et diamètre.

**On cherche.** Le diamètre $d$, en valeur exacte puis approchée, et le contrôle de la réciproque.

**Raisonnement.** Démonstration directe : on isole $d^2$, puis on prend la racine carrée positive.

**Étape 1, isoler le carré.** On multiplie les deux membres par 4, puis on divise par $\pi$ (non nul) :

$$S = \frac{\pi d^2}{4} \iff d^2 = \frac{4S}{\pi}$$

**Étape 2, la racine positive.** $d$ est une longueur, donc positif : parmi les deux solutions de $d^2 = \frac{4S}{\pi}$, on garde :

$$d = \sqrt{\frac{4S}{\pi}}$$

**Étape 3, les unités.** $S$ en mm² donne $\frac{4S}{\pi}$ en mm², et la racine abaisse l'exposant : $\sqrt{\text{mm}^2} = \text{mm}$. Le résultat est bien un diamètre.

**Étape 4, la réciproque exacte.** En repartant de $d^2 = \frac{4S}{\pi}$ :

$$\frac{\pi d^2}{4} = \frac{\pi}{4} \times \frac{4S}{\pi} = S$$

**Conclusion.** $d = \sqrt{\frac{4S}{\pi}}$ : la racine carrée est l'outil qui défait le carré, et le $\pi$ se simplifie exactement dans la vérification. L'arrondi n'intervient qu'à l'affichage, jamais dans la chaîne.

:::

```python run
from math import pi, sqrt
S = 500
d2 = 4 * S / pi          # valeur exacte du carré du diamètre (en machine)
d = sqrt(d2)
print(f"d = √(2000/π) ≈ {d:.4f} mm, soit 25,2 mm au dixième")
print(f"vérification : S = {pi*d2/4} mm²")
Sp = pi * 25**2 / 4
print(f"piston 25 mm : S' = {Sp:.2f} mm², écart {100*(Sp-500)/500:.1f} %")
```

![Le disque de section 500 mm², son diamètre ≈ 25,2 mm ; à côté, le piston standard de 25 mm avec sa section 490,9 mm² hachurée, l'écart de 1,8 % annoté](img/racines-piston-solution.svg)

**Sur le graphe.**

- **Disque.** La section imposée en bleu, le diamètre calculé en violet.
- **Piston standard.** Légèrement plus petit : la différence de section (9,1 mm²) est invisible à l'œil, d'où le calcul d'erreur relative.
- **Interprétation.** Un écart de 0,2 mm sur un diamètre fait 1,8 % sur une section : les écarts quadratiques s'amplifient — la racine carrée joue dans les deux sens.

## Exercice 6 — Vrai ou faux : les règles à l'épreuve (×4)

**Énoncé.** Pour chaque affirmation, dire si elle est vraie pour **tous** les nombres positifs ou la réfuter par un contre-exemple ; la démonstration est demandée pour les vraies.

1. $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$
2. $\sqrt{a \times b} = \sqrt{a} \times \sqrt{b}$
3. $\left(\sqrt{a}\right)^2 = a$
4. Si $a > b \geq 0$, alors $\sqrt{a} > \sqrt{b}$.
5. $\sqrt{a^2 + b^2} = a + b$

**Solution**

1. **FAUX.** Contre-exemple : $a = 9$, $b = 16$ :

   $$\sqrt{9 + 16} = \sqrt{25} = 5 \qquad \sqrt{9} + \sqrt{16} = 3 + 4 = 7 \qquad 5 \neq 7$$

   Un seul contre-exemple suffit à réfuter une règle « pour tous ».

2. **VRAI.** Démontrée à l'exercice 3 : $(\sqrt{a}\sqrt{b})^2 = ab$ et le positif est unique.

3. **VRAI.** C'est la définition même de $\sqrt{a}$ : le nombre positif dont le carré vaut $a$.

4. **VRAI.** Démontrée à l'exercice 2 (étape 1-2) : sur les positifs, $v^2 - u^2 = (v-u)(v+u) > 0$ dès que $v > u$.

5. **FAUX.** Contre-exemple : $a = 3$, $b = 4$ :

   $$\sqrt{3^2 + 4^2} = \sqrt{25} = 5 \qquad 3 + 4 = 7 \qquad 5 \neq 7$$

   (C'est exactement le triangle 3-4-5 du [Pythagore : la justification au chapitre 11](11-trigonometrie-cosinus.md) : la diagonale est plus courte que la somme des deux côtés — le chemin direct est plus court que le détour.)

::: demonstration

**Données.** Cinq affirmations universelles sur des nombres positifs.

**On cherche.** À les établir ou les réfuter, en distinguant contre-exemple et démonstration.

**Raisonnement.** Une affirmation « pour tout » se **réfute** par un seul contre-exemple ; elle se **démontre** seulement par un raisonnement général.

**Étape 1, la réfutation (1 et 5).** L'affirmation 1 tombe sur $(9\,;\,16)$ : $5 \neq 7$. L'affirmation 5 tombe sur $(3\,;\,4)$ : $5 \neq 7$. Dans les deux cas, le terme qui manque est le même : développer $(\sqrt{a} + \sqrt{b})^2$ donne

$$a + b + 2\sqrt{ab}$$

qui dépasse $a + b$ dès que $a$ et $b$ sont non nuls — la somme des racines est **trop grande**, et $\sqrt{a+b}$ ne peut pas l'égaler.

**Étape 2, la démonstration (2 et 3).** Pour 2 : le produit $\sqrt{a}\sqrt{b}$ est positif et son carré vaut $ab$ ; par unicité du positif de carré donné, il vaut $\sqrt{ab}$. Pour 3 : c'est la définition de $\sqrt{a}$.

**Étape 3, la croissance (4).** Si $a > b \geq 0$, posons $u = \sqrt{b}$ et $v = \sqrt{a}$ : alors $v^2 - u^2 = a - b > 0$ et $v + u > 0$, donc $v - u = \frac{a-b}{v+u} > 0$, soit $\sqrt{a} > \sqrt{b}$.

**Conclusion.** Deux réfutées par contre-exemple, trois démontrées. Le réflexe de 3e : devant une règle avec des racines, **tester** sur $9$ et $16$ (ou $3$ et $4$) avant d'y croire — puis démontrer si le test passe.

:::

```python run
import math
print("1 :", math.sqrt(9+16), "vs", math.sqrt(9)+math.sqrt(16))
print("5 :", math.sqrt(3**2+4**2), "vs", 3+4)
print("2 et 3 : vrais pour tout positif — testés sur 100 tirages :",
      all(abs(math.sqrt(a*b) - math.sqrt(a)*math.sqrt(b)) < 1e-12
          for a in range(1, 101) for b in range(1, 101)))
```

![Deux panneaux : à gauche le contre-exemple 3-4-5 (le triangle : le chemin direct √25 = 5 contre le détour 3 + 4 = 7) ; à droite le produit qui, lui, passe : √9 × √16 = √144 = 12 = 3 × 4](img/racines-vrai-faux.svg)

**Sur le graphe.**

- **Triangle.** Le chemin direct (5) contre le détour (7) : l'inégalité triangulaire se lit sur le dessin.
- **Produit.** Le rectangle $3 \times 4$ et le carré $12 = \sqrt{144}$ : même aire, règle vraie.
- **Interprétation.** La racine « aime » les produits et n'aime pas les sommes : une image à garder pour tout le lycée.

## Exercice 7 — La tôle d'acier : du kilogramme au mètre (×5, synthèse)

**Énoncé.** Une tôle d'acier carrée, d'épaisseur $e = 2$ mm, pèse $m = 47{,}1$ kg. Masse volumique de l'acier : $\rho = 7850$ kg/m³ (mesurée au chapitre [matériaux et essais](../technologie-3eme/05-materiaux-essais.md)).

![Chaîne : masse 47,1 kg → aire 3 m² (via ρ et e) → côté √3 ≈ 1,732 m ; chaque flèche étiquetée par sa formule et son contrôle d'unités kg/m³×m = kg/m², kg/m²×m² = kg, √m² = m](img/racines-tole.svg)

1. Montrer que la masse de la tôle vaut $m = \rho \times e \times A$, où $A$ est son aire. Vérifier l'homogénéité.
2. Calculer l'aire $A$ exactement, puis le côté $c$ de la tôle en valeur exacte.
3. Encadrer $\sqrt{3}$ au millimètre près : trouver deux décimaux au millième dont les carrés encadrent 3.
4. Donner le côté au millimètre, puis vérifier la masse en repartant du côté arrondi : que constate-t-on ?
5. **Synthèse.** La même tôle (même forme carrée, même épaisseur $e = 2$ mm) est fabriquée en **laiton**, de masse volumique $\rho_{\ell} = 8500$ kg/m³, et pèse $m = 42{,}5$ kg. Calculer l'aire **exacte**, puis le côté sous forme $k\sqrt{b}$ **simplifiée** (méthode de l'exercice 4), encadrer le côté au millimètre, et vérifier la cohérence physique : à masse égale, la tôle de laiton doit-elle être plus petite ou plus grande que celle d'acier ?

**Solution**

1. **La formule et ses unités.** La tôle est un pavé mince : volume $= A \times e$, donc :

$$m = \rho \times (A \times e)$$

Homogénéité : kg/m³ × m² × m = kg/m³ × m³ = kg ✓. En regroupant $\rho \times e$ : c'est une **aire massique** $q = \rho e$ en kg/m² (une grandeur quotient du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md)) : $m = q \times A$, la masse est proportionnelle à l'aire.

2. **L'aire, exactement.** Avec $e = 2$ mm $= 0{,}002$ m :

$$A = \frac{m}{\rho \times e} = \frac{47{,}1}{7850 \times 0{,}002} = \frac{47{,}1}{15{,}7} = 3\ \text{m}^2$$

La division tombe **exactement** juste ($15{,}7 \times 3 = 47{,}1$) : aucune approximation n'a été nécessaire. Le côté est la racine de l'aire :

$$c = \sqrt{3}\ \text{m} \quad (\text{valeur exacte})$$

3. **L'encadrement de $\sqrt{3}$ au millième.** On compare les carrés :

$$1{,}732^2 = 2{,}999824 \qquad 1{,}733^2 = 3{,}003289$$

Comme $2{,}999824 < 3 < 3{,}003289$ :

$$1{,}732 < \sqrt{3} < 1{,}733$$

4. **Le côté au millimètre, puis le retour.** $c \approx 1{,}732$ m $= 1732$ mm. **Vérification en repartant du côté arrondi** :

$$m' = \rho \times e \times c'^2 = 15{,}7 \times 1{,}732^2 = 15{,}7 \times 2{,}999824 = 47{,}0972\ \text{kg}$$

On trouve $47{,}0972$ kg au lieu de $47{,}1$ kg : un écart de $0{,}0028$ kg, soit **2,8 g**. Ce n'est pas une erreur de méthode : c'est l'effet inévitable de l'arrondi final, et il est minuscule **parce que** l'arrondi n'a été fait qu'une fois, à la fin. (Avec un arrondi de $\sqrt{3}$ à 1,73 **en route**, on aurait trouvé $15{,}7 \times 2{,}9929 = 46{,}99$ kg : 110 g d'écart, environ quarante fois pire.)

5. **La tôle de laiton, en exact.** D'abord l'aire, avec la même formule et $e = 0{,}002$ m :

$$A_{\ell} = \frac{m}{\rho_{\ell} \times e} = \frac{42{,}5}{8500 \times 0{,}002} = \frac{42{,}5}{17} = 2{,}5\ \text{m}^2$$

La division tombe **exactement** juste ($17 \times 2{,}5 = 42{,}5$). Le côté :

$$c_{\ell} = \sqrt{2{,}5} = \sqrt{\frac{10}{4}} = \frac{\sqrt{10}}{2}\ \text{m} \quad (\text{forme } k\sqrt{b}\text{, avec } k = \tfrac{1}{2},\ b = 10)$$

**Encadrement au millimètre** : $1{,}581^2 = 2{,}499561$ et $1{,}582^2 = 2{,}502724$, donc $2{,}499561 < 2{,}5 < 2{,}502724$ et :

$$1{,}581 < \frac{\sqrt{10}}{2} < 1{,}582 \qquad\text{soit}\qquad c_{\ell} \approx 1581\ \text{mm}$$

**Cohérence physique.** Le laiton est plus dense que l'acier ($8500 > 7850$ kg/m³) : à masse égale, il faut **moins de volume**, donc moins d'aire et un côté plus petit. On vérifie : $A_{\ell} = 2{,}5\ \text{m}^2 < A_{\text{acier}} = 3\ \text{m}^2$ ✓, et $c_{\ell} \approx 1{,}581$ m $< \sqrt{3} \approx 1{,}732$ m ✓. Le contrôle par les grandeurs (comparer avant de calculer) a prévu le résultat — c'est lui qui détecte une erreur de conversion.

::: demonstration

**Données.** Une tôle d'épaisseur $e$, de masse volumique $\rho$, d'aire $A$, de masse $m = \rho e A$ ; une aire carrée $A = c^2$.

**On cherche.** Le côté $c$ en fonction de $m$, $\rho$, $e$, et l'effet d'un arrondi final sur la vérification.

**Raisonnement.** Démonstration directe : on remonte la chaîne $c \to A \to m$, puis on majore l'effet de l'arrondi.

**Étape 1, la remontée.** On isole successivement :

$$A = \frac{m}{\rho\,e} \qquad\text{puis}\qquad c = \sqrt{\frac{m}{\rho\,e}}$$

(chaque étape défait une multiplication : d'abord par $\rho e$, puis le carré).

**Étape 2, les unités.** $\frac{m}{\rho e}$ : kg ÷ (kg/m³ × m) = kg ÷ (kg/m²) = m² ✓ ; puis $\sqrt{\text{m}^2} = \text{m}$ ✓. La chaîne est homogène de bout en bout.

**Étape 3, l'effet de l'arrondi.** Si $c' = c + \varepsilon$ (avec $\varepsilon$ petit, positif ou négatif), la masse recalculée vaut :

$$m' = \rho\,e\,c'^2 = \rho\,e\,(c + \varepsilon)^2 = \rho\,e\,c^2 + 2\rho\,e\,c\,\varepsilon + \rho\,e\,\varepsilon^2 = m + \rho e(2c\varepsilon + \varepsilon^2)$$

L'écart $|m' - m| = \rho e\,|2c\varepsilon + \varepsilon^2|$ est proportionnel à $\varepsilon$ : **un arrondi de la longueur se répercute au double de taux sur la masse** (ici $2c\varepsilon \approx -0{,}00018$ m, d'où environ 2,8 g).

**Conclusion.** $c = \sqrt{\dfrac{m}{\rho e}}$ : deux inverses successifs — division puis racine — chaque étape homogène. Et l'identité $(c+\varepsilon)^2 = c^2 + 2c\varepsilon + \varepsilon^2$ (chapitre 5 en vue !) chiffre pourquoi un arrondi tardif coûte peu et un arrondi précoce coûte cher.

:::

```python run
rho, e, m = 7850, 0.002, 47.1     # SI, exacts
A = m / (rho * e)                 # 3.0 m², exact
c = A ** 0.5                      # √3
print(f"A = {A} m² ; c = √3 ≈ {c:.6f} m")
print(f"encadrement : {1.732**2} < 3 < {1.733**2}")
m_prime = rho * e * 1.732**2      # avec le côté arrondi
print(f"masse recalculée avec 1,732 : {m_prime:.4f} kg (écart {abs(m_prime-m)*1000:.1f} g)")
m_tot = rho * e * 1.73**2
print(f"avec 1,73 (arrondi en route) : {m_tot:.2f} kg (écart {abs(m_tot-m)*1000:.0f} g)")
# Question 5 : tôle de laiton, même épaisseur, m = 42,5 kg
rho_l, m_l = 8500, 42.5
A_l = m_l / (rho_l * e)           # 2.5 m², exact
print(f"question 5 : A_laiton = {A_l} m² (exact) ; c = √2,5 = √10/2 ≈ {(A_l**0.5):.6f} m")
print(f"encadrement : {1.581**2} < 2,5 < {1.582**2} → c ≈ {round(A_l**0.5, 3)} m = {round(A_l**0.5*1000)} mm")
```

![La plaque carrée de côté 1,732 m (encadrée 1,732 < √3 < 1,733) sur une balance à 47,1 kg ; en dessous, les deux vérifications : 47,0972 kg (2,8 g d'écart) avec l'arrondi final, 46,99 kg (110 g) avec l'arrondi en route](img/racines-tole-solution.svg)

**Sur le graphe.**

- **Chaîne.** kg → m² → m : chaque flèche descend d'un étage d'unités, la racine fait le dernier saut.
- **Balances.** Les deux masses recalculées encadrent la vraie : plus l'arrondi est tardif, plus la balance est juste.
- **Interprétation.** Le terme $2c\varepsilon$ de la démonstration explique les 2,8 g : c'est la marque du carré, aperçue ici, démontrée au [chapitre 5](05-developper-factoriser-identites-remarquables.md).

**La racine carrée défait les carrés comme la division défait les produits — et elle fait descendre les unités du SI d'un cran : m² → m, mm² → mm.**

# Ce qu'il faut retenir

- $\sqrt{a}$ est le nombre **positif** dont le carré vaut $a$ ; $x^2 = a$ ($a>0$) a deux solutions : $\pm\sqrt{a}$ ; $\sqrt{a}$ n'existe pas si $a < 0$.
- Carrés parfaits : 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144… racines exactes.
- $\boldsymbol{\left(\sqrt{a}\right)^2 = a}$ et $\boldsymbol{\sqrt{a^2} = a}$ (pour $a \geq 0$).
- Produit et quotient passent sous la racine : $\boldsymbol{\sqrt{a} \times \sqrt{b} = \sqrt{ab}}$ · $\boldsymbol{\frac{\sqrt{a}}{\sqrt{b}} = \sqrt{\frac{a}{b}}}$ ; **jamais la somme**.
- Simplifier : sortir les carrés parfaits — $\boldsymbol{\sqrt{k^2 b} = k\sqrt{b}}$ (ex. $\sqrt{50} = 5\sqrt{2}$, $\sqrt{300} = 10\sqrt{3}$).
- Encadrer $\sqrt{a}$ : encadrer **le carré** ($7^2 < 50 < 7{,}1^2$).
- SI : la racine abaisse l'unité d'un cran ($\sqrt{\text{m}^2} = \text{m}$, $\sqrt{\text{mm}^2} = \text{mm}$) ; section ↔ diamètre : $d = \sqrt{\frac{4S}{\pi}}$.
- Jamais d'arrondi intermédiaire : valeur exacte ($k\sqrt{b}$) jusqu'au bout, un seul arrondi final.
- Image mentale : le carré et sa diagonale — la racine redescend de l'aire au côté.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Retrouver un côté depuis une aire | $c = \sqrt{A}$ | Ce que la notion représente |
| Résoudre $x^2 = a$ | $x = \pm\sqrt{a}$ | Exercice 1 |
| Encadrer une racine | encadrer le carré | Exercice 2 |
| Calculer avec des racines | produit et quotient sous la racine | Exercice 3 |
| Rendre un résultat exact | simplifier en $k\sqrt{b}$ | Exercice 4 |
| Diamètre depuis une section | $d = \sqrt{\frac{4S}{\pi}}$ | Exercice 5 |
| Tester une règle avec racines | contre-exemple (9, 16), puis démonstration | Exercice 6 |
| Côté depuis une masse de tôle | $c = \sqrt{\frac{m}{\rho e}}$ | Exercice 7 |
| Contrôler les unités | $\sqrt{\text{m}^2} = \text{m}$ | Le regard du SI |

# Questions fréquentes (FAQ)

**Pourquoi la racine carrée de 2 n'est-elle pas un nombre « rond » ?**
Parce que 2 n'est pas un carré parfait : aucun rationnel au carré ne donne exactement 2. On garde $\sqrt{2}$ en valeur exacte, ou une valeur approchée annoncée comme telle.

**Peut-on additionner $\sqrt{2} + \sqrt{3}$ ?**
Non : on ne regroupe pas des racines de radicandes différents. $\sqrt{2} + \sqrt{3}$ reste tel quel ; on peut seulement en donner une valeur approchée.

**Que vaut $\sqrt{-4}$ ?**
Rien dans les réels : un carré est toujours positif ou nul, donc aucun nombre réel au carré ne vaut $-4$. $\sqrt{-4}$ n'existe pas dans $\mathbb{R}$.

**Pourquoi $a$ doit-il être positif dans $\sqrt{a}$ ?**
Par définition, la racine carrée est le nombre positif dont le carré vaut $a$. Si $a < 0$, aucun réel ne convient.

**Pourquoi $\sqrt{a^2}$ ne vaut-il pas toujours $a$ ?**
Si : $\sqrt{a^2} = |a|$. Par exemple $\sqrt{(-3)^2} = \sqrt{9} = 3$ et non $-3$. C'est le piège classique de la valeur absolue.

**À quoi sert de simplifier $\sqrt{75}$ en $5\sqrt{3}$ ?**
À écrire le résultat sous la forme exacte la plus courte, avec la plus petite racine possible. C'est exigé dans les contrôles et au brevet.

# Glossaire

| Terme | Définition |
|---|---|
| Carré parfait | entier qui est le carré d'un entier, ex. $9 = 3^2$ |
| Racine carrée | nombre positif dont le carré vaut $a$, noté $\sqrt{a}$ |
| Radicande | nombre $a$ placé sous le signe racine |
| Valeur exacte | écriture avec la racine, ex. $5\sqrt{3}$ |
| Valeur approchée | nombre décimal arrondi, ex. $8{,}66$ |
| Simplifier une racine | écrire $k\sqrt{b}$ avec $b$ le plus petit possible |
| Produit de racines | $\sqrt{a} \times \sqrt{b} = \sqrt{ab}$ pour $a, b \geq 0$ |
| Quotient de racines | $\dfrac{\sqrt{a}}{\sqrt{b}} = \sqrt{\dfrac{a}{b}}$ pour $a \geq 0, b > 0$ |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Racines carrées, cours](https://www.youtube.com/results?search_query=yvan+monka+racines+carr%C3%A9es+3%C3%A8me)
- [Vidéo — Yvan Monka : Simplifier des racines carrées](https://www.youtube.com/results?search_query=yvan+monka+simplifier+racines+carr%C3%A9es)
- [Mathovore — Racines carrées 3e](https://mathovore.fr/la-racine-carree-cours-maths-29)
- [BIPM — Les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
