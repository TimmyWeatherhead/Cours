---
id: Timmy-MAT-3EM-DFAC-001
titre: Développer, factoriser et identités remarquables
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, calcul littéral, développer, réduire, factoriser, identités remarquables, distributivité]
ordre: 5
resume: Développer, c'est distribuer ; factoriser, c'est recomposer — deux sens de lecture d'une même égalité. Ce chapitre installe la double distributivité, le facteur commun et les trois identités remarquables, avec leur preuve, et montre qu'elles s'appliquent aux grandeurs du SI comme aux nombres : une aire qui se dilate, un arbre qui perd sa section, une tolérance qui se chiffre en 4Ct.
---

> **Fil rouge 5 (calcul littéral & formules)** · **Vient de** : [puissances](03-puissances-prefixes-si-ecriture-scientifique.md) (ch. 3, règle $(uv)^2 = u^2v^2$) et l'identité $\left(1+\frac{a}{100}\right)\left(1-\frac{a}{100}\right)$ rencontrée en [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md) (ch. 1) · **Sert à** : [équations](06-equations-calcul-litteral.md) (ch. 6, produit nul et remontée de formule) → [fonctions affines](07-fonctions-affines.md) (ch. 7) → second degré et dérivation (lycée)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · calcul littéral : simple et double distributivité, factorisation, identité $a^2 - b^2 = (a - b)(a + b)$

> **Au-delà du programme** · Les identités $(a + b)^2$ et $(a - b)^2$ ne sont pas attendues en fin de 3ème. Elles se retrouvent par la double distributivité et préparent la seconde.

# Ce que la notion représente

## Développer, c'est distribuer

Une expression littérale est une **description de calcul** : $3(2x + 5)$ dit « prends un nombre $x$, multiplie-le par 2, ajoute 5, puis multiplie le tout par 3 ». **Développer**, c'est exécuter cette description avec des symboles : on **distribue** le facteur 3 sur chaque terme de la somme.

$$k(a + b) = k\,a + k\,b$$

Cette égalité n'est pas une recette : c'est la **distributivité** de la multiplication sur l'addition, la même loi qui permet de calculer $3 \times 17$ en passant par $3 \times 10 + 3 \times 7$. Le facteur $k$ est distribué **à chaque terme**, avec son signe :

$$3(2x + 5) = 6x + 15 \qquad -2(x - 4) = -2x + 8$$

Dans le second exemple, le $-2$ se distribue sur $x$ **et** sur $-4$ : $(-2)(x) + (-2)(-4) = -2x + 8$. Le produit de deux nombres négatifs est positif — la règle des signes du chapitre 3 travaille ici à plein temps.

![Distributivité : un rectangle de côtés k et (a + b) coupé en deux, d'aires ka et kb ; à côté, le même rectangle en une seule pièce d'aire k(a + b) — deux descriptions, une seule aire](img/developper-distribue.svg)

::: facile
Développer = distribuer le facteur sur **chaque** terme.
$k(a+b) = ka + kb$ — le signe se distribue avec le nombre.
Contrôle : redévelopper la version factorisée doit redonner l'original.
:::

## Développer deux fois : la double distributivité

Que faire de $(a+b)(c+d)$ ? Chaque facteur est une somme : on distribue **le premier facteur terme à terme**, puis chaque terme obtenu se redistribue :

$$(a+b)(c+d) = a(c+d) + b(c+d) = ac + ad + bc + bd$$

Géométriquement, c'est l'aire d'un rectangle de côtés $a+b$ et $c+d$, coupé en quatre pièces. C'est aussi le geste de l'exercice 7 du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md), où $\left(1+\frac{a}{100}\right)\left(1-\frac{a}{100}\right)$ s'était développé en $1 - \left(\frac{a}{100}\right)^2$.

![Double distributivité : un rectangle de côtés (a + b) et (c + d) coupé en quatre zones d'aires ac, ad, bc et bd ; l'aire totale s'écrit des deux façons](img/developper-double.svg)

Exemple complet, détaillé au niveau du calcul :

$$(x+3)(x+5) = x \times x + x \times 5 + 3 \times x + 3 \times 5 = x^2 + 5x + 3x + 15 = x^2 + 8x + 15$$

**Réduire**, c'est l'étape finale : regrouper les **termes semblables** (même partie littérale) — ici $5x + 3x = 8x$. **Contrôle par substitution** (on remplacera $x$ par une valeur dans chaque exercice) : pour $x = 10$, l'original donne $(10+3)(10+5) = 13 \times 15 = 195$, et le développement $100 + 80 + 15 = 195$ ✓.

::: facile
$(a+b)(c+d) = ac + ad + bc + bd$ : quatre produits, pas deux.
Réduire = regrouper les termes semblables ($3x$ et $5x$ s'additionnent, $x^2$ et $x$ non).
Substituer une valeur dans les deux formes : le contrôle qui ne mente jamais.
:::

## Factoriser : le chemin inverse

La distributivité se lit **dans les deux sens**. De droite à gauche :

$$k\,a + k\,b = k(a + b)$$

**Factoriser**, c'est repérer le **facteur commun** — le facteur qui apparaît dans chaque terme — et le mettre en avant. C'est exactement la mise en facteur du SI : dans $1\,\text{N} = 1\,\text{kg·m/s}^2$, l'écriture factorisée $\text{kg} \times \text{m/s}^2$ est plus courte et dit la structure (une masse, une accélération).

$$6x + 9 = 3 \times 2x + 3 \times 3 = 3(2x + 3) \qquad 5x^2 + 10x = 5x \times x + 5x \times 2 = 5x(x + 2)$$

Le facteur commun peut être **une expression entière** : dans $(x+2) + 3x(x+2)$, le facteur commun est $(x+2)$ lui-même :

$$(x+2) + 3x(x+2) = (x+2)(1 + 3x)$$

**Contrôle systématique** : on redéveloppe la forme factorisée, on doit retrouver la forme initiale — c'est le même aller-retour que vérifier une remise en revenant en arrière ([chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md)).

![Factorisation : deux barres d'aires ka et kb, toutes deux multiples de k ; le facteur k est extrait et sort de la somme, flèche inverse de la distributivité](img/developper-factorise.svg)

::: facile
Factoriser = chercher le facteur commun, le mettre en facteur.
$ka + kb = k(a + b)$ : la distributivité lue à l'envers.
Le facteur commun peut être un nombre, une lettre, ou toute une expression $(x+2)$.
:::

## Les identités remarquables : trois raccourcis à prouver

Certaines doubles distributivités reviennent si souvent qu'on les mémorise **avec leur preuve** — ce sont les identités remarquables :

$$\boldsymbol{(a+b)^2 = a^2 + 2ab + b^2}$$

$$\boldsymbol{(a-b)^2 = a^2 - 2ab + b^2}$$

$$\boldsymbol{(a+b)(a-b) = a^2 - b^2}$$

La preuve de la première tient en une double distributivité (exercice 3) :

$$(a+b)^2 = (a+b)(a+b) = a^2 + ab + ba + b^2 = a^2 + 2ab + b^2$$

Le **terme croisé $2ab$** est le cœur de l'identité : l'oublier est le piège n°1 du chapitre. Contrôle numérique, sans arrondi : $(3+2)^2 = 25$, tandis que $3^2 + 2^2 = 13$ — les deux ne peuvent pas coexister, donc $(a+b)^2 \neq a^2 + b^2$ dès que $ab \neq 0$.

![Identité (a + b)² : un carré de côté (a + b) découpé en quatre pièces — le carré a², le carré b², et deux rectangles ab qui font le double terme 2ab](img/developper-identite-plus.svg)

![Identité (a − b)² : le carré a² amputé de deux bandes ab, mais le coin b² a été retiré deux fois — on le rajoute une fois, d'où le + b² final](img/developper-identite-moins.svg)

La troisième, $(a+b)(a-b) = a^2 - b^2$, est la **différence des carrés** : elle dit qu'un carré auquel on retranche un carré se recompose en un rectangle allongé. C'est elle qui, au [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md), montrait que +$a$ % puis −$a$ % font une **baisse** de $\left(\frac{a}{100}\right)^2$, et qui réduira des fractions de fractions d'atelier.

![Identité (a + b)(a − b) : le carré a² privé du coin b² ; les deux pièces restantes se recomposent en un rectangle de côtés (a + b) et (a − b), d'aire a² − b²](img/developper-identite-diff.svg)

::: facile
$(a+b)^2 = a^2 + 2ab + b^2$ — le terme $2ab$ existe toujours.
$(a-b)^2 = a^2 - 2ab + b^2$ — le $b^2$ final est **positif**.
$(a+b)(a-b) = a^2 - b^2$ — deux facteurs, deux termes.
:::

```mermaid
flowchart TB
    D["Distributivité<br/>k(a+b) = ka + kb"] --> DD["Double distributivité<br/>(a+b)(c+d)"]
    DD --> R["Réduire<br/>regrouper les termes semblables"]
    D --> F["Factoriser<br/>facteur commun"]
    DD --> I["Identités remarquables<br/>(a±b)², (a+b)(a−b)"]
    I --> P["Produit nul<br/>(ch. 6)"]
```

> **À retenir** : développer et factoriser sont les deux sens de lecture de la distributivité. Les identités remarquables sont des double distributivités **avec leur preuve** — le terme croisé $2ab$ en est la pièce centrale, celui qu'il ne faut ni oublier ni inventer.

# Les formules

| Je veux | Formule | Condition | Remarque |
|---|---|---|---|
| développer | $k(a + b) = ka + kb$ | — | le signe se distribue |
| développer double | $(a+b)(c+d) = ac + ad + bc + bd$ | — | quatre produits |
| réduire | regrouper les termes semblables | — | $3x + 5x = 8x$ ; $x^2$ et $x$ ne se mélangent pas |
| factoriser | $ka + kb = k(a + b)$ | $k$ facteur commun | contrôle : redévelopper |
| identité 1 | $(a+b)^2 = a^2 + 2ab + b^2$ | — | terme croisé $2ab$ |
| identité 2 | $(a-b)^2 = a^2 - 2ab + b^2$ | — | $b^2$ positif |
| identité 3 | $(a+b)(a-b) = a^2 - b^2$ | — | différence des carrés |
| faux ami | $(a+b)^2 \neq a^2 + b^2$ | — | le piège majeur (exercice 6) |

## Le regard du Système international

**Les unités se développent et se factorisent comme les nombres.** L'identité $(a+b)^2 = a^2 + 2ab + b^2$ vaut pour des **grandeurs** : si $a$ et $b$ sont des longueurs en m, chaque terme est une aire en m² — $a^2$ en m², $2ab$ en m², $b^2$ en m² ✓. L'homogénéité impose d'ailleurs la condition de validité : $(a+b)^2$ n'a de sens que si $a$ et $b$ ont la **même unité** — on n'additionne pas 3 m et 2 s, donc « $(3\,\text{m} + 2\,\text{s})^2$ » n'existe pas. La même loi vaut pour la factorisation : $2\,\text{kg} \times 3\,\text{m/s}^2 + 5\,\text{kg} \times 1\,\text{m/s}^2 = (2 + 5)\,\text{kg·m/s}^2 = 7\,\text{N}$ — le facteur commun $\text{m/s}^2$ sort de la somme comme un $k$ sort de $ka + kb$.

**Les unités composées sont déjà des écritures factorisées.** $1\,\text{N} = 1\,\text{kg·m/s}^2$ ([BIPM — unités dérivées](https://www.bipm.org/fr/measurement-units)) se lit « un kilogramme fois un mètre par seconde au carré » : la factorisation est dans le nom de l'unité. De même $1\,\text{J} = 1\,\text{N·m} = 1\,\text{kg·m}^2/\text{s}^2$ — et l'exposant $^2$ sur m se développe en $\text{m} \times \text{m}$, exactement comme $a^2 = a \times a$. La force $1\,\text{N}$ s'échange dans la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md).

**L'identité 3 opère sur les vitesses.** Avec $v_1$ et $v_2$ en m/s, $v_2^2 - v_1^2 = (v_2 + v_1)(v_2 - v_1)$ : les deux facteurs portent m/s, le produit porte m²/s² — l'unité de l'énergie massique, celle qu'on retrouvera dans $\frac{1}{2}mv^2$ (J = kg·m²/s²). Factoriser une différence de carrés de vitesses, c'est faire apparaître **la variation de vitesse** $v_2 - v_1$ — le geste que reprendra la dérivation au lycée. L'énergie massique $\frac{1}{2}mv^2$ se retrouve au chapitre [énergie, conversions et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md).

![Le regard du SI : (c + ε)² développe en c² + 2cε + ε², les trois termes en m² ; 7 kg·m/s² factorisé en (2 + 5) kg·m/s² = 7 N ; la différence des carrés de vitesses (v₂ + v₁)(v₂ − v₁) en m²/s²](img/developper-si.svg)

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $c$, $\varepsilon$ | cote nominale, écart (dilatation, jeu) | m, mm | plaque chauffée : $(c+\varepsilon)^2$ |
| $2c\varepsilon$ | terme croisé de l'identité | m² (ou mm²) | la couronne d'aire dominante |
| $D$, $d$, $j$ | alésage, arbre, jeu radial | mm | arbre : $(D - 2j)^2$ |
| $C$, $t$ | cote nominale, tolérance | mm | $(C+t)^2 - (C-t)^2 = 4Ct$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C3["Puissances<br/>(ch. 3)"] --> C5["Développer / factoriser<br/>(ce chapitre)"]
    C1["Proportionnalité<br/>(ch. 1) : (1+a/100)(1−a/100)"] --> C5
    C5 --> C6["Équations, produit nul<br/>(ch. 6, fil 5)"]
    C5 --> C7["Fonctions affines<br/>(ch. 7)"]
    C6 --> LY["Second degré<br/>(2nde, 1re)"]
    C5 --> SI["Homogénéité des formules<br/>unités au carré"]
```

Ce chapitre donne au calcul littéral ses **deux sens de lecture** : développer (exécuter) et factoriser (recomposer). Le [chapitre 6](06-equations-calcul-litteral.md) en fera l'outil de résolution — un membre factorisé en produit ouvre la porte du produit nul — et le [chapitre 7](07-fonctions-affines.md) relira $ax + b$ comme une forme développée dont $a$ et $b$ se lisent d'un coup d'œil. Au lycée, les identités remarquables factoriseront les trinômes du second degré : le terme croisé $2ab$ deviendra le coefficient $b$ de l'équation.

# Exemple travaillé

**La plaque qui se dilate.** Une plaque d'acier carrée de côté $c = 200$ mm chauffe de $\Delta T = 50$ K dans un four de traitement. Le coefficient de dilatation linéique de l'acier vaut $\alpha = 12 \times 10^{-6}\ \text{/K}$ : chaque millimètre s'allonge de $\alpha \times \Delta T$ par kelvin. Quelle aire occupe la plaque chaude ?

**Étape 1, la formule et ses unités.** Le côté grandit de $\varepsilon = \alpha \, c \, \Delta T$ — homogénéité : $\text{/K} \times \text{mm} \times \text{K} = \text{mm}$ ✓. Calcul exact :

$$\varepsilon = 12 \times 10^{-6} \times 200 \times 50 = 12 \times 10^{-6} \times 10\,000 = 0{,}12\ \text{mm}$$

**Étape 2, l'aire, en écriture factorisée d'abord.** Le côté chaud vaut $c + \varepsilon = 200{,}12$ mm, donc :

$$A = (c + \varepsilon)^2 = 200{,}12^2\ \text{mm}^2$$

**Étape 3, l'identité développe sans aucune perte.** On pose $a = c = 200$ et $b = \varepsilon = 0{,}12$ (mêmes unités, la condition du SI ✓) :

$$A = c^2 + 2c\varepsilon + \varepsilon^2 = 40\,000 + 2 \times 200 \times 0{,}12 + 0{,}12^2$$

$$A = 40\,000 + 48 + 0{,}0144 = 40\,048{,}0144\ \text{mm}^2$$

valeur **exacte** — trois termes exacts additionnés, aucun arrondi n'est entré dans la chaîne.

**Étape 4, ce que l'identité révèle.** L'aire a gagné $48{,}0144$ mm², et l'identité **hiérarchise** ce gain : le terme croisé $2c\varepsilon = 48$ mm² fait 99,97 % de l'augmentation, tandis que $\varepsilon^2 = 0{,}0144$ mm² est un terme du **second ordre** — minuscule car c'est un carré d'un nombre petit (le même effet que le $\varepsilon^2$ de la démonstration du [chapitre 4](04-racines-carrees.md), qui chiffrait le coût d'un arrondi).

**Étape 5, la vérification en avant.** On élève 200,12 au carré directement : $200{,}12 \times 200{,}12 = 40\,048{,}0144$ ✓ — les deux chemins (identité et produit direct) tombent sur la même valeur exacte. **Décision** : le plateau de traitement doit absorber 0,12 mm de plus par côté, soit 48 mm² d'aire de dégagement ; c'est le terme $2c\varepsilon$ qui fixe le cahier des charges, pas $\varepsilon^2$.

```python run
from decimal import Decimal as D
alpha = D("12e-6")            # 1/K, exact
c, dT = D("200"), D("50")     # mm, K
eps = alpha * c * dT          # 0.12 mm, exact
A = (c + eps) ** 2            # par l'identité, exact
A2 = D("200.12") ** 2         # par le produit direct, exact
print(f"epsilon = {eps} mm ; A = (c+eps)² = {A} mm²")
print(f"vérification directe : 200,12² = {A2} mm² ; écart {A2 - A}")
print(f"termes : c² = {c*c} ; 2c·eps = {2*c*eps} ; eps² = {eps*eps}")
print(f"part du terme croisé : {2*c*eps/(A - c*c)*100:.2f} %")
```

![La plaque carrée de 200 mm entourée d'une couronne d'épaisseur ε = 0,12 mm (exagérée) ; l'identité (c + ε)² = c² + 2cε + ε² écrite à côté, avec la hiérarchie des termes : 40 000 + 48 + 0,0144 mm²](img/developper-plaque.svg)

**Sur le graphe.**

- **Couronne.** L'aire gagnée se décompose : deux bandes $c\varepsilon$ (les flancs) et un petit carré $\varepsilon^2$ (le coin).
- **Hiérarchie.** $2c\varepsilon = 48$ mm² domine ; $\varepsilon^2 = 0{,}0144$ mm² est invisible à l'échelle du dessin — c'est exactement pourquoi il est dit « du second ordre ».
- **Interprétation.** Développer une grandeur carrée, c'est obtenir **chaque contribution avec son unité** : l'identité est un instrument de mesure des ordres de grandeur.

# Pièges classiques

> **Piège 1** : $(a+b)^2 = a^2 + b^2$. **Faux**, sauf si $ab = 0$ : le terme croisé $2ab$ existe toujours. Contrôle : $(3+2)^2 = 25$ et $3^2 + 2^2 = 13$. La forme fausse est si tentante qu'elle a un nom d'atelier : « le rêve du produit » **Détection :** le terme croisé $2ab$ existe toujours ; contrôle : $(3+2)^2 = 25$ et non $3^2 + 2^2 = 13$.

> **Piège 2** : oublier de distribuer le signe. $-(x - 3) = -x + 3$, pas $-x - 3$ : le facteur caché est $-1$, et il se distribue sur **chaque** terme. De même $-2(x - 4) = -2x + 8$ **Détection :** le moins devant une parenthèse se distribue sur chaque terme : $-(x-3) = -x+3$.

> **Piège 3** : factoriser trop vite. $x^2 + 5x + 6$ ne se factorise pas en $x(x + 5) + 6$ et on s'arrête là : tant que le facteur commun n'est pas **le même pour tous les termes**, ce n'est pas fini (ici, pour la 3e, on saura plus tard le factoriser en $(x+2)(x+3)$ — l'exercice 2 le devine en développant dans l'autre sens) **Détection :** tant qu'aucun facteur commun n'apparaît dans tous les termes, la factorisation n'est pas finie.

> **Piège 4** : « factoriser » une somme de carrés. $x^2 + 9$ ne vaut **pas** $(x+3)^2$, qui se développe en $x^2 + 6x + 9$. Une somme de deux carrés n'a pas de factorisation au programme de 3e — seul le produit $(a+b)(a-b)$ donne une différence de carrés **Détection :** $x^2 + 9$ ne se factorise pas en produit de facteurs réels ; $(x+3)^2$ se développe en $x^2 + 6x + 9$.

> **Piège 5** : appliquer les identités à des unités incompatibles. $(3\,\text{m} + 2\,\text{s})^2$ n'existe pas : l'addition sous le carré exige la même unité, sinon ni $a^2$, ni $2ab$, ni $b^2$ ne sont comparables. L'homogénéité du SI est le garde-fou du calcul littéral **Détection :** on ne développe/additionne que des grandeurs de même unité (m avec m, pas m avec s).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Développer et réduire (×1)

Développer et réduire :

1. $3(2x + 5)$
2. $-2(x - 4)$
3. $5x + 3(x - 2)$

**Solution**

1. **Distribuer le 3 sur chaque terme.**

   $$3(2x + 5) = 3 \times 2x + 3 \times 5 = 6x + 15$$

2. **Le signe se distribue avec le facteur.**

   $$-2(x - 4) = -2 \times x + (-2) \times (-4) = -2x + 8$$

   (le produit $(-2) \times (-4)$ est positif : règle des signes du [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)).

3. **D'abord le produit, puis la réduction.**

   $$5x + 3(x - 2) = 5x + 3x - 6 = 8x - 6$$

**Contrôle par substitution**, $x = 2$ : (1) $3 \times 9 = 27$ et $6 \times 2 + 15 = 27$ ✓ ; (2) $-2 \times (-2) = 4$ et $-4 + 8 = 4$ ✓ ; (3) $10 + 3 \times 0 = 10$ et $16 - 6 = 10$ ✓.

::: demonstration

**Données.** Un facteur $k$ et une somme de deux termes $a + b$.

**On cherche.** La preuve de $k(a + b) = ka + kb$.

**Raisonnement.** Démonstration directe : la distributivité est une **propriété** de la multiplication, pas une convention — on la justifie par l'aire.

**Étape 1, l'aire.** Un rectangle de côtés $k$ et $a + b$ a pour aire $k(a + b)$. Le même rectangle, coupé par une ligne à la distance $a$, se compose de deux pièces d'aires $ka$ et $kb$.

**Étape 2, l'unicité de l'aire.** La même aire s'écrit donc de deux façons :

$$k(a + b) = ka + kb$$

**Étape 3, extension aux signes.** Le cas $k(a - b)$ s'en déduit en posant $b' = -b$ : $k(a + b') = ka + kb'$, soit $k(a-b) = ka - kb$ — la règle des signes garantit que distribuer $k$ négatif donne les bons signes.

**Conclusion.** Développer, c'est appliquer la distributivité : une loi de la multiplication, illustrée par l'aire, valable pour tous les nombres — et pour toutes les grandeurs de même unité.

:::

```python run
x = 2  # substitution de contrôle
print(3*(2*x+5), 6*x+15)      # 27, 27
print(-2*(x-4), -2*x+8)       # 4, 4
print(5*x+3*(x-2), 8*x-6)     # 10, 10
```

![Trois développements de l'exercice 1 fléchés vers leurs réductions 6x + 15, −2x + 8 et 8x − 6, chaque contrôle par substitution x = 2 écrit en dessous des deux formes](img/developper-graphe-ex1.svg)

**Sur le graphe.**

- **Flèches.** Chaque expression passe de la forme « produit » à la forme « somme » : le sens unique du développement.
- **Contrôles.** Les valeurs $x = 2$ donnent le même nombre des deux côtés : l'égalité est vérifiée, pas déclarée.
- **Interprétation.** Deux écritures, un seul nombre : c'est toute la philosophie du calcul littéral.

## Exercice 2 — Double distributivité (×1)

Développer et réduire :

1. $(x + 2)(x + 3)$
2. $(x - 1)(x + 4)$
3. $(2x + 1)(x - 3)$

**Solution**

1. **Quatre produits, puis réduction.**

   $$(x+2)(x+3) = x^2 + 3x + 2x + 6 = x^2 + 5x + 6$$

2. **Le signe moins se distribue.**

   $$(x-1)(x+4) = x^2 + 4x - x - 4 = x^2 + 3x - 4$$

3. **Les coefficients se multiplient avec les lettres.**

   $$(2x+1)(x-3) = 2x^2 - 6x + x - 3 = 2x^2 - 5x - 3$$

**Contrôle par substitution**, $x = 5$ : (1) $7 \times 8 = 56$ et $25 + 25 + 6 = 56$ ✓ ; (2) $4 \times 9 = 36$ et $25 + 15 - 4 = 36$ ✓ ; (3) $11 \times 2 = 22$ et $50 - 25 - 3 = 22$ ✓.

::: demonstration

**Données.** Quatre nombres $a$, $b$, $c$, $d$.

**On cherche.** La preuve de $(a+b)(c+d) = ac + ad + bc + bd$.

**Raisonnement.** Démonstration directe : on applique deux fois la distributivité simple, déjà prouvée par l'aire.

**Étape 1, la première distribution.** On voit $(c+d)$ comme un seul nombre $m$. Alors :

$$(a+b)\,m = am + bm$$

**Étape 2, la seconde distribution.** On redéveloppe chaque morceau avec $m = c + d$ :

$$am = a(c+d) = ac + ad \qquad bm = b(c+d) = bc + bd$$

**Étape 3, la réunion.**

$$(a+b)(c+d) = ac + ad + bc + bd$$

**Conclusion.** La double distributivité n'est pas une règle nouvelle : c'est la distributivité simple appliquée deux fois. L'aire du rectangle à quatre zones en est la preuve dessinée.

:::

```python run
x = 5  # substitution de contrôle
print((x+2)*(x+3), x**2+5*x+6)     # 56, 56
print((x-1)*(x+4), x**2+3*x-4)     # 36, 36
print((2*x+1)*(x-3), 2*x**2-5*x-3) # 22, 22
```

![Le rectangle (x + 2) × (x + 3) en quatre zones d'aires x², 3x, 2x et 6 ; les deux termes semblables 3x et 2x regroupés en 5x, d'où x² + 5x + 6](img/developper-graphe-ex2.svg)

**Sur le graphe.**

- **Zones.** Les quatre produits correspondent aux quatre zones du rectangle : rien n'est oublié quand le dessin guide le calcul.
- **Réduction.** Les deux zones « longues et fines » ($3x$ et $2x$) sont semblables : elles fusionnent en $5x$.
- **Interprétation.** Le contrôle $x = 5$ : l'aire du rectangle $(7 \times 8)$ et la somme des quatre zones coïncident.

## Exercice 3 — Les identités à l'épreuve du calcul exact (×2)

1. Développer $(x + 3)^2$.
2. Développer $(2x - 1)^2$.
3. Développer $(x + 5)(x - 5)$.
4. Calculer chacune des trois expressions pour $x = 1{,}5$, en valeur **exacte**, de deux façons (forme factorisée, forme développée).

**Solution**

1. **Identité 1**, avec $a = x$ et $b = 3$ :

   $$(x+3)^2 = x^2 + 2 \times x \times 3 + 3^2 = x^2 + 6x + 9$$

2. **Identité 2**, avec $a = 2x$ et $b = 1$ :

   $$(2x-1)^2 = (2x)^2 - 2 \times 2x \times 1 + 1^2 = 4x^2 - 4x + 1$$

3. **Identité 3**, différence des carrés :

   $$(x+5)(x-5) = x^2 - 5^2 = x^2 - 25$$

4. **Substitution exacte**, $x = 1{,}5$ :
   - (1) forme factorisée : $(1{,}5 + 3)^2 = 4{,}5^2 = 20{,}25$ ; forme développée : $2{,}25 + 9 + 9 = 20{,}25$ ✓
   - (2) forme factorisée : $(3 - 1)^2 = 2^2 = 4$ ; forme développée : $4 \times 2{,}25 - 6 + 1 = 9 - 6 + 1 = 4$ ✓
   - (3) forme factorisée : $6{,}5 \times (-3{,}5) = -22{,}75$ ; forme développée : $2{,}25 - 25 = -22{,}75$ ✓

   Toutes les valeurs sont exactes : $4{,}5^2 = 20{,}25$ et $6{,}5 \times 3{,}5 = 22{,}75$ tombent juste, aucun arrondi n'est intervenu.

::: demonstration

**Données.** Deux nombres $a$ et $b$.

**On cherche.** La preuve des identités $(a+b)^2 = a^2 + 2ab + b^2$ et $(a-b)^2 = a^2 - 2ab + b^2$.

**Raisonnement.** Démonstration directe : la double distributivité de l'exercice 2, appliquée à un cas particulier.

**Étape 1, la première identité.** On écrit le carré comme un produit, puis on distribue :

$$(a+b)^2 = (a+b)(a+b) = a^2 + ab + ba + b^2$$

**Étape 2, le regroupement.** $ab$ et $ba$ sont le même nombre (commutativité) :

$$(a+b)^2 = a^2 + 2ab + b^2$$

**Étape 3, la seconde identité.** On remplace $b$ par $-b$ dans la première (ou on distribue $(a-b)(a-b)$ directement) :

$$(a-b)^2 = a^2 + a(-b) + (-b)a + (-b)^2 = a^2 - 2ab + b^2$$

car $(-b)^2 = b^2$ : le carré gomme le signe ([chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)).

**Conclusion.** Les trois termes de chaque identité viennent des **trois zones** du rectangle : deux carrés et deux rectangles croisés. Le terme croisé est la pièce que l'oubli du piège n°1 fait disparaître.

:::

```python run
from fractions import Fraction as F
x = F(3, 2)  # 1,5, exact
print("1 :", (x+3)**2, "=", x**2 + 6*x + 9)
print("2 :", (2*x-1)**2, "=", 4*x**2 - 4*x + 1)
print("3 :", (x+5)*(x-5), "=", x**2 - 25)
```

![Les trois identités posées sur l'exercice : (x + 3)² = x² + 6x + 9, (2x − 1)² = 4x² − 4x + 1, (x + 5)(x − 5) = x² − 25 ; en dessous, les trois contrôles exacts à x = 1,5 écrits des deux côtés](img/developper-graphe-ex3.svg)

**Sur le graphe.**

- **Trois formes.** La même mécanique (quatre produits) produit trois silhouettes : carré développé, carré développé, différence de carrés.
- **Contrôles.** À $x = 1{,}5$, forme factorisée et forme développée donnent les mêmes valeurs **exactes** : $20{,}25$, $4$, $-22{,}75$.
- **Interprétation.** Les identités sont des raccourcis de calcul, pas des règles admises : la substitution exacte les re-vérifie à chaque usage.

## Exercice 4 — Factoriser par facteur commun (×2)

Factoriser :

1. $7x + 21$
2. $5x^2 - 10x$
3. $12x + 18$
4. $(x + 2) + 3x(x + 2)$

**Solution**

1. **Le facteur commun est 7.**

   $$7x + 21 = 7 \times x + 7 \times 3 = 7(x + 3)$$

2. **Le facteur commun est $5x$** — les deux termes sont multiples de $5x$ :

   $$5x^2 - 10x = 5x \times x - 5x \times 2 = 5x(x - 2)$$

3. **Le plus grand facteur commun de 12 et 18 est 6.**

   $$12x + 18 = 6(2x + 3)$$

   (avec 2 ou 3, la factorisation serait exacte mais incomplète : il resterait un facteur commun dans la parenthèse — même logique que le « plus grand carré parfait » de la simplification des racines, [chapitre 4](04-racines-carrees.md)).

4. **Le facteur commun est une expression**, $(x+2)$ :

   $$(x+2) + 3x(x+2) = (x+2) \times 1 + (x+2) \times 3x = (x+2)(1 + 3x)$$

**Contrôle par redéveloppement** : (1) $7(x+3) = 7x + 21$ ✓ ; (2) $5x(x-2) = 5x^2 - 10x$ ✓ ; (3) $6(2x+3) = 12x + 18$ ✓ ; (4) $(x+2)(3x+1) = 3x^2 + x + 6x + 2 = 3x^2 + 7x + 2$, et l'original redéveloppé : $(x+2) + 3x^2 + 6x = 3x^2 + 7x + 2$ ✓.

::: demonstration

**Données.** Deux termes $ka$ et $kb$ avec un facteur commun $k$.

**On cherche.** La preuve que $ka + kb = k(a+b)$, et le contrôle par redéveloppement.

**Raisonnement.** Démonstration directe : la distributivité lue de droite à gauche, puis la commutativité.

**Étape 1, la distributivité.** L'égalité $k(a+b) = ka + kb$ est démontrée (exercice 1). Une égalité entre nombres se lit **dans les deux sens** :

$$ka + kb = k(a + b)$$

**Étape 2, identifier le facteur commun.** Écrire chaque terme sous forme de produits : $6x = 3 \times 2x$, $9 = 3 \times 3$ — le facteur $3$ apparaît dans les deux, il sort. Si les décompositions ne montraient **aucun** facteur commun, la factorisation (au sens du facteur commun) serait impossible : c'est un cas, pas un échec.

**Étape 3, le contrôle.** Redévelopper $k(a+b)$ redonne $ka + kb$ : le chemin aller-retour est fermé. Ce contrôle ne dépend d'aucune valeur de $x$ — c'est un contrôle **littéral**, plus fort qu'une substitution.

**Conclusion.** Factoriser, c'est lire la distributivité à l'envers. Le facteur commun peut être un nombre, un monôme, ou une expression entière — la distributivité ne voit pas la différence.

:::

```python run
x = 7  # substitution de contrôle en plus du contrôle littéral
print(7*x+21, 7*(x+3))            # 70, 70
print(5*x**2-10*x, 5*x*(x-2))     # 175, 175
print(12*x+18, 6*(2*x+3))         # 102, 102
print((x+2)+3*x*(x+2), (x+2)*(3*x+1))  # 200, 200
```

![Quatre factorisations fléchées : 7x + 21 → 7(x + 3), 5x² − 10x → 5x(x − 2), 12x + 18 → 6(2x + 3), et (x + 2) + 3x(x + 2) → (x + 2)(3x + 1) où le facteur commun est entouré dans chaque terme](img/developper-factorise.svg)

**Sur le graphe.**

- **Flèches inverses.** Chaque flèche va de la somme vers le produit : le sens factorisation, exactement l'inverse de l'exercice 1.
- **Facteur entouré.** Dans chaque terme, le facteur commun est repéré avant de sortir — c'est le geste à automatiser.
- **Interprétation.** La question 4 montre que le « facteur » peut être une expression : la distributivité ne distingue pas $3$ de $(x+2)$.

## Exercice 5 — L'arbre et le jeu : l'identité au service de la cote (×3, exercice pivot : usinage)

**Énoncé.** Un alésage (trou cylindrique) de diamètre $D = 60$ mm reçoit un arbre tournant (les jeux et tolérances sont des critères du [cahier des charges](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)). Pour que l'arbre tourne sans forcer, son diamètre est réduit d'un **jeu radial** $j = 0{,}05$ mm de chaque côté : son diamètre vaut $d = D - 2j$.

1. Calculer $d$ exactement.
2. Développer $d^2 = (D - 2j)^2$ en fonction de $D$ et $j$, puis calculer $d^2$ **exactement** pour les valeurs de l'énoncé.
3. En déduire la section de l'arbre $S = \dfrac{\pi d^2}{4}$ en valeur exacte, puis la comparer à la section de l'alésage $\dfrac{\pi D^2}{4}$.
4. Retrouver la perte de section par l'identité 3 : $\dfrac{\pi}{4}(D^2 - d^2) = \dfrac{\pi}{4}(D+d)(D-d)$. Que vaut $D - d$ ?
5. En déduire la perte de section relative, et la décision d'atelier.

**Solution**

1. **La cote exacte de l'arbre.**

   $$d = D - 2j = 60 - 2 \times 0{,}05 = 60 - 0{,}1 = 59{,}9\ \text{mm}$$

2. **L'identité 2 développe le carré.** On pose $a = D$ et $b = 2j$ (mêmes unités, mm ✓) :

   $$d^2 = (D - 2j)^2 = D^2 - 2 \times D \times 2j + (2j)^2 = D^2 - 4Dj + 4j^2$$

   Application exacte :

   $$d^2 = 3600 - 4 \times 60 \times 0{,}05 + 4 \times 0{,}0025 = 3600 - 12 + 0{,}01 = 3588{,}01\ \text{mm}^2$$

   Contrôle direct : $59{,}9^2 = 3588{,}01$ ✓ (produit exact, aucune approximation).

3. **La section, en exact.** L'homogénéité : $\dfrac{\pi d^2}{4}$, avec $d^2$ en mm², donne des mm² ✓.

   $$S = \frac{\pi \times 3588{,}01}{4} = 897{,}0025\,\pi\ \text{mm}^2 \approx 2818{,}02\ \text{mm}^2$$

   L'alésage, lui, offre :

   $$\frac{\pi D^2}{4} = \frac{\pi \times 3600}{4} = 900\,\pi \approx 2827{,}43\ \text{mm}^2$$

   Contrôle par les ordres de grandeur : l'arbre (2818 mm²) est **presque** aussi gros que l'alésage (2827 mm²) — un jeu de 0,1 mm de diamètre doit faire une petite différence, et c'est bien ce qu'on trouve ✓.

4. **La perte de section par l'identité 3.** La différence des carrés factorise $D^2 - d^2$ :

   $$\frac{\pi}{4}\left(D^2 - d^2\right) = \frac{\pi}{4}(D + d)(D - d)$$

   Or $D - d = 2j = 0{,}1$ mm : **le jeu total apparaît directement** dans le facteur. Application :

   $$\frac{\pi}{4} \times 119{,}9 \times 0{,}1 = \frac{\pi}{4} \times 11{,}99 = 2{,}9975\,\pi\ \text{mm}^2$$

   et la même valeur par différence des sections : $900\,\pi - 897{,}0025\,\pi = 2{,}9975\,\pi$ ✓ — les deux chemins coïncident **exactement**, comme il se doit.

5. **L'écart relatif et la décision.**

   $$\frac{2{,}9975\,\pi}{900\,\pi} = \frac{2{,}9975}{900} = 0{,}00333055\ldots \approx 0{,}333\ \%$$

   (le $\pi$ se simplifie dans le rapport : le calcul relatif ne le voit jamais). L'arbre perd un tiers de pour-cent de section par rapport à l'alésage — négligeable pour la résistance, **décisif** pour le montage : sans ce jeu, l'arbre ne rentre pas. On annonce : jeu radial 0,05 mm par côté, perte de section 2,9975π mm², soit 0,333 %.

::: demonstration

**Données.** Deux nombres $a$ et $b$.

**On cherche.** La preuve de $(a-b)^2 = a^2 - 2ab + b^2$ par la double distributivité directe.

**Raisonnement.** Démonstration directe : on écrit le carré comme un produit de deux facteurs égaux et on distribue.

**Étape 1, le produit.**

$$(a-b)^2 = (a-b)(a-b)$$

**Étape 2, la double distribution.** Le facteur $(a-b)$ se distribue sur les deux termes de l'autre facteur :

$$(a-b)(a-b) = a \times a + a \times (-b) + (-b) \times a + (-b) \times (-b)$$

**Étape 3, les signes et la réduction.** $a \times (-b) = -ab$, $(-b) \times a = -ab$, $(-b) \times (-b) = b^2$ :

$$(a-b)^2 = a^2 - ab - ab + b^2 = a^2 - 2ab + b^2$$

**Conclusion.** Le signe moins ne touche que le terme croisé : les deux carrés restent positifs. Appliqué à l'atelier : $(D - 2j)^2$ perd son terme croisé $4Dj$ (linéaire en $j$) et ne garde du jeu que son carré $4j^2$ — un terme minuscule, du même second ordre que le $\varepsilon^2$ de la plaque qui se dilate.

:::

```python run
from fractions import Fraction as F
from math import pi
D_, j = F(60), F(5, 100)          # mm, mm — exacts
d = D_ - 2*j                       # 59,9
d2 = d * d                         # 3588,01 exact
print(f"d = {d} mm ; d² = {d2} = {float(d2)} mm²")
print(f"développement : 3600 − 12 + 0,01 = {F(3600) - F(12) + F(1,100)}")
S_arbre = float(d2) / 4 * pi
S_alesage = float(D_**2) / 4 * pi
print(f"S arbre = 897,0025π ≈ {S_arbre:.4f} mm² ; S alésage = 900π ≈ {S_alesage:.4f} mm²")
print(f"perte par identité 3 : π/4 × 119,9 × 0,1 = {pi/4*119.9*0.1:.4f} ≈ 2,9975π = {2.9975*pi:.4f} mm²")
print(f"écart relatif : {2.9975/900*100:.4f} % ≈ 0,333 %")
```

![L'alésage de 60 mm en bleu avec l'arbre de 59,9 mm en orange dedans, le jeu radial de 0,05 mm par côté exagéré et annoté ; à droite, la différence des carrés π/4 × (D + d)(D − d) avec le jeu total 2j = 0,1 mm qui apparaît dans le facteur](img/developper-alesage.svg)

**Sur le graphe.**

- **Jeu exagéré.** Le jeu de 0,05 mm est invisible à l'échelle réelle : le dessin l'exagère pour le rendre lisible, le calcul, lui, reste exact.
- **Deux chemins.** La perte de section calculée par $(D-2j)^2$ et par $(D+d)(D-d)$ donne le même $2{,}9975\pi$ : l'identité 3 est un théorème, pas une approximation.
- **Interprétation.** La factorisation $D^2 - d^2 = (D+d)(D-d)$ remplace une soustraction de grands nombres par un produit où le jeu $2j$ est isolé : c'est la forme « ingénieur » de l'identité.

## Exercice 6 — Vrai ou faux : les identités à l'épreuve (×4)

**Énoncé.** Pour chaque affirmation, dire si elle est vraie pour **tous** les nombres ou la réfuter par un contre-exemple ; la démonstration est demandée pour les vraies.

1. $(a+b)^2 = a^2 + b^2$
2. $(a-b)^2 = a^2 - 2ab + b^2$
3. $(a+b)(a-b) = a^2 - b^2$
4. $x^2 + 25 = (x + 5)^2$
5. $(a+b)^2 - (a-b)^2 = 4ab$

**Solution**

1. **FAUX.** Contre-exemple : $a = 3$, $b = 2$ :

   $$(3+2)^2 = 25 \qquad 3^2 + 2^2 = 13 \qquad 25 \neq 13$$

   La forme vraie est $(a+b)^2 = a^2 + 2ab + b^2$ : l'affirmation oublie le terme croisé.

2. **VRAI.** Démontrée à l'exercice 5 (étapes 1-3) : la double distributivité de $(a-b)(a-b)$ donne $a^2 - 2ab + b^2$, pour tous $a$, $b$.

3. **VRAI.** Démonstration :

   $$(a+b)(a-b) = a^2 - ab + ba - b^2 = a^2 - b^2$$

   car $-ab + ba = 0$ : **les termes croisés se détruisent** — c'est l'identité qui n'a que deux termes.

4. **FAUX.** Contre-exemple : $x = 1$ :

   $$1^2 + 25 = 26 \qquad (1+5)^2 = 36 \qquad 26 \neq 36$$

   En effet $(x+5)^2 = x^2 + 10x + 25$ : il manque le $10x$. Une somme de carrés ne se factorise pas (piège n°4).

5. **VRAI.** Démonstration :

   $$(a+b)^2 - (a-b)^2 = (a^2 + 2ab + b^2) - (a^2 - 2ab + b^2)$$

   On retranche terme à terme : $a^2 - a^2 = 0$, $b^2 - b^2 = 0$, et :

   $$2ab - (-2ab) = 4ab$$

   donc $(a+b)^2 - (a-b)^2 = 4ab$ pour tous $a$, $b$. (Contrôle : $a = 3$, $b = 2$ : $25 - 1 = 24 = 4 \times 3 \times 2$ ✓.)

::: demonstration

**Données.** Des affirmations universelles (« pour tous les nombres ») sur des expressions littérales.

**On cherche.** La méthode : réfuter par un contre-exemple, ou démontrer.

**Raisonnement.** Démonstration par la logique des deux outils.

**Étape 1, réfuter.** Une affirmation « pour tous » tombe dès qu'**un** exemple la contredit : un seul couple $(a, b)$ suffit. C'est le contre-exemple — les questions 1 et 4 en utilisent un chacun.

**Étape 2, démontrer.** Une affirmation vraie doit être prouvée **pour tous** : une substitution, même réussie, ne prouve rien — elle ne fait que ne pas contredire. Les preuves passent par la distributivité, qui vaut pour tous les nombres.

**Étape 3, la question 5 en détail.** La soustraction d'expressions développées se fait **terme à terme**, en changeant tous les signes du membre retranché :

$$- (a^2 - 2ab + b^2) = -a^2 + 2ab - b^2$$

Les termes carrés s'annulent par paires, les termes croisés s'ajoutent : $2ab + 2ab = 4ab$. L'erreur classique ici est d'oublier de retourner le signe de $-2ab$, qui devient $+2ab$.

**Conclusion.** Contre-exemple pour réfuter, distributivité pour démontrer — et le résultat de la question 5 est une identité neuve : la différence des deux carrés développés isole **le double terme croisé**, $4ab$.

:::

```python run
a, b, x = 3, 2, 1
print((a+b)**2, a**2 + b**2)                 # 25, 13 → FAUX
print((a-b)**2, a**2 - 2*a*b + b**2)         # 1, 1 ✓
print((a+b)*(a-b), a**2 - b**2)              # 5, 5 ✓
print(x**2 + 25, (x+5)**2)                   # 26, 36 → FAUX
print((a+b)**2 - (a-b)**2, 4*a*b)            # 24, 24 ✓
```

![Deux panneaux : à gauche les deux affirmations FAUX avec leurs contre-exemples (25 ≠ 13 et 26 ≠ 36) barrés en rouge ; à droite les trois VRAI avec leurs démonstrations résumées, dont (a + b)² − (a − b)² = 4ab entourée](img/developper-vrai-faux.svg)

**Sur le graphe.**

- **Deux colonnes.** FAUX à gauche (contre-exemples chiffrés), VRAI à droite (démonstrations) : la logique de l'exercice 6 du [chapitre 4](04-racines-carrees.md), transposée au calcul littéral.
- **Le terme croisé.** Les deux faux partagent la même cause : un terme croisé oublié ou inventé.
- **Interprétation.** La question 5 fabrique une identité nouvelle à partir de deux connues : le calcul littéral compose ses outils.

## Exercice 7 — Le calcul mental de l'atelier (×5, synthèse)

**Énoncé.** Les identités remarquables permettent des calculs **exacts sans calculatrice**.

1. Calculer $99^2$ en passant par $(100 - 1)^2$.
2. Calculer $102 \times 98$ en passant par $(100 + 2)(100 - 2)$.
3. Calculer $0{,}98^2$ exactement. Que représente le résultat pour le [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md) ?
4. **Généralisation littérale.** Montrer que $(n+1)(n-1) = n^2 - 1$ pour **tout** nombre $n$. En déduire que $n^2 - (n+1)(n-1) = 1$, et vérifier avec $n = 100$.
5. **Retour atelier.** Une cote nominale $C$ tolérée à $\pm t$ donne une section carrée qui varie entre $(C+t)^2$ et $(C-t)^2$. Montrer que l'écart d'aire vaut $4Ct$, puis le calculer exactement pour $C = 100$ mm et $t = 0{,}05$ mm.

**Solution**

1. **Identité 2**, avec $a = 100$, $b = 1$ :

   $$99^2 = (100-1)^2 = 10\,000 - 200 + 1 = 9801$$

2. **Identité 3**, différence des carrés :

   $$102 \times 98 = (100+2)(100-2) = 10\,000 - 4 = 9996$$

3. **Identité 2 sur les décimaux**, avec $a = 1$, $b = 0{,}02$ :

   $$0{,}98^2 = (1 - 0{,}02)^2 = 1 - 0{,}04 + 0{,}0004 = 0{,}9604$$

   C'est **exactement** le coefficient du [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md) : une baisse de 2 %... non — c'est +2 % puis −2 %, dont le coefficient global vaut $1 - (0{,}02)^2 = 0{,}9604$ : une **baisse de 0,04 %**. L'identité $(a-b)^2$ redémontre la règle des évolutions successives de même taux.

4. **La preuve, pour tout $n$.** Double distributivité :

   $$(n+1)(n-1) = n^2 - n + n - 1 = n^2 - 1$$

   les termes croisés $-n + n$ s'annulent **quel que soit $n$** — c'est un argument littéral, il vaut pour tous les nombres. En soustrayant :

   $$n^2 - (n+1)(n-1) = n^2 - (n^2 - 1) = 1$$

   **Vérification**, $n = 100$ : $100^2 - 101 \times 99 = 10\,000 - 9999 = 1$ ✓. Deux carrés consécutifs voisins sont toujours séparés d'un nombre **impair**, et les produits « en gigogne » tombent toujours à 1 du carré central.

5. **L'écart de section par l'identité 3.** La différence des deux sections extrêmes :

   $$(C+t)^2 - (C-t)^2 = \left[(C+t) + (C-t)\right]\left[(C+t) - (C-t)\right] = 2C \times 2t = 4Ct$$

   (l'identité 3 lue **de droite à gauche** : la différence des carrés se factorise, et les termes $t$ s'éliminent dans les facteurs). Application exacte :

   $$4 \times 100 \times 0{,}05 = 20\ \text{mm}^2$$

   Contrôle par développement complet : $(100{,}05)^2 - (99{,}95)^2 = 10\,010{,}0025 - 9990{,}0025 = 20$ ✓ — les deux $\ldots0025$ (les $t^2$) s'éliminent, il ne reste que les termes croisés. L'écart de section dû à la tolérance se calcule **sans développer deux fois** : c'est $4Ct$, linéaire en $t$.

::: demonstration

**Données.** Un nombre quelconque $n$.

**On cherche.** La preuve de $(n+1)(n-1) = n^2 - 1$, valable pour tout $n$.

**Raisonnement.** Démonstration directe : la double distributivité, puis la réduction.

**Étape 1, distribuer.**

$$(n+1)(n-1) = n \times n + n \times (-1) + 1 \times n + 1 \times (-1)$$

**Étape 2, réduire.**

$$(n+1)(n-1) = n^2 - n + n - 1 = n^2 - 1$$

**Étape 3, la portée.** Aucune valeur de $n$ n'a été choisie : l'égalité vaut pour **tout** nombre $n$ — entier, décimal, négatif. C'est la force du littéral : une preuve unique remplace une infinité de vérifications.

**Conclusion.** $(n+1)(n-1) = n^2 - 1$ est l'identité 3 habillée : le « $a$ » y est $n$, le « $b$ » y est 1. Toute application numérique ($102 \times 98$, $0{,}98^2$, la tolérance $4Ct$) n'est que cette égalité lue sur un exemple — l'identité est la règle, les calculs sont ses illustrations.

:::

```python run
print(99**2, 10000 - 200 + 1)                    # 9801, 9801
print(102*98, 10000 - 4)                         # 9996, 9996
print(0.98**2, 1 - 0.04 + 0.0004)                # 0.9604, 0.9604
print(100**2 - 101*99, 1)                        # 1, 1
print((100.05)**2 - (99.95)**2, 4*100*0.05)      # 20.0, 20.0
```

![La droite des nombres autour de 100 : 98, 99, 100, 101, 102 repérés ; les produits gigogne 101 × 99 = 9999 et 102 × 98 = 9996 encadrent le carré 100² = 10 000, à distance 1 puis 4 ; en dessous, la formule de tolérance (C + t)² − (C − t)² = 4Ct](img/developper-graphe-ex7.svg)

**Sur le graphe.**

- **Gigogne.** Chaque produit symétrique autour de 100 tombe à $k^2$ du carré central : la différence des carrés vue depuis la droite des nombres.
- **Tolérance.** Les deux bornes $(C+t)$ et $(C-t)$ sont symétriques : leur écart d'aires vaut $4Ct$, et les $t^2$ s'éliminent — le dessin montre les deux petits carrés égaux qui se compensent.
- **Interprétation.** L'identité 3 fait le pont entre le calcul mental (9996), la théorie ($n^2 - 1$) et le métier ($4Ct$) : trois habillages d'une seule égalité.

**Développer et factoriser sont les deux sens d'une même égalité : le calcul littéral ne fait qu'appliquer la distributivité — et le SI vérifie que chaque terme garde son unité.**

# Ce qu'il faut retenir

- Développer : $k(a+b) = ka + kb$ — le signe se distribue ; $(a+b)(c+d) = ac+ad+bc+bd$ — quatre produits.
- Réduire : regrouper les termes semblables ($3x + 5x = 8x$) ; $x^2$ et $x$ ne se mélangent pas.
- Factoriser : $ka + kb = k(a+b)$ — chercher le facteur commun, nombre, lettre ou expression ; contrôle : redévelopper.
- Identités : $\boldsymbol{(a+b)^2 = a^2 + 2ab + b^2}$ · $\boldsymbol{(a-b)^2 = a^2 - 2ab + b^2}$ · $\boldsymbol{(a+b)(a-b) = a^2 - b^2}$.
- $(a+b)^2 \neq a^2 + b^2$ : le terme croisé $2ab$ existe toujours — le piège n°1.
- Contrôles : substitution (une valeur, les deux formes) et redéveloppement (littéral, plus fort).
- SI : les identités s'appliquent aux grandeurs de même unité ; chaque terme porte son unité ($(c+\varepsilon)^2$ : trois termes en mm²) ; $1\,\text{N} = 1\,\text{kg·m/s}^2$ est déjà une forme factorisée.
- Image mentale : l'aire du rectangle — distribuer, c'est couper ; factoriser, c'est recoller.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Développer une parenthèse | $k(a+b) = ka + kb$ | Exercice 1 |
| Développer deux parenthèses | $(a+b)(c+d) = ac+ad+bc+bd$ | Exercice 2 |
| Développer un carré | identités 1 et 2 | Exercices 3 et 5 |
| Factoriser | facteur commun $ka + kb = k(a+b)$ | Exercice 4 |
| Calculer exactement sans calculatrice | $(100-1)^2$, $(100+2)(100-2)$ | Exercice 7 |
| Chiffrer une dilatation / un jeu | $(c+\varepsilon)^2$, $(D-2j)^2$ | Exemple travaillé, exercice 5 |
| Écart entre deux bornes de tolérance | $(C+t)^2 - (C-t)^2 = 4Ct$ | Exercices 6 et 7 |
| Vérifier une égalité littérale | substitution + redéveloppement | Tous les exercices |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Développer et réduire](https://www.youtube.com/results?search_query=yvan+monka+d%C3%A9velopper+r%C3%A9duire+3%C3%A8me)
- [Vidéo — Yvan Monka : Factoriser](https://www.youtube.com/results?search_query=yvan+monka+factoriser+3%C3%A8me)
- [Vidéo — Yvan Monka : Identités remarquables](https://www.youtube.com/results?search_query=yvan+monka+identit%C3%A9s+remarquables+3%C3%A8me)
- [Mathovore — Développement et identités remarquables 3e](https://mathovore.fr/le-calcul-litteral-et-les-identites-remarquables-cours-maths-25)
- [BIPM — Les unités du SI](https://www.bipm.org/fr/measurement-units)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
