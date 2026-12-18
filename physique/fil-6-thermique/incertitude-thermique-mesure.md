---
id: Timmy-PHY-THE-ITHE-001
titre: Incertitude thermique de mesure
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, dilatation, incertitude, loi rectangulaire, budget d'incertitude, conformité, température de référence]
ordre: 3
resume: Une cote se définit à 20 °C. Mesurée plus chaud, une pièce en acier comparée à un étalon en carbure paraît trop grande de L Δα (θ − 20). On corrige cet écart, puis on compte ce qui reste incertain, u = √((L Δα u θ)² + (L α e u δ)²), dans le budget d'incertitude avant de déclarer la pièce conforme.
---

> **Fil rouge 6 (thermique)** · **Vient de** : [dilatation thermique](dilatation-thermique.md) (Tle) et [chaleur et transferts](chaleur-transferts.md) (BUT) · outil maths : [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md) · **Sert à** : la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) du fil 7 de mathématiques

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R2.08 « Métrologie » (incertitude de mesure, conformité), vue en 1re année, et R3.07 « Métrologie » (protocole de mesure)

# Ce que la notion représente

**Place dans les programmes.** Les programmes de physique-chimie de la voie générale (2019) traitent l'incertitude-type dès la Seconde, par une approche statistique (évaluation de type A) ; la Première ajoute l'évaluation par une autre approche que statistique (type B), et la Terminale les incertitudes-types composées, à l'aide d'une formule fournie. La Terminale étudie aussi les transferts thermiques, la capacité thermique et la loi phénoménologique de Newton, qui servent à l'exercice 3. Ces programmes ne traitent ni la dilatation thermique, ni la loi rectangulaire $u = a / \sqrt{3}$, ni l'incertitude élargie, ni la décision de conformité : ce cours de 2e année de BUT GMP les présente ; la dilatation est vue en avance dans le cours [dilatation thermique](dilatation-thermique.md) de ce site, rangé en Terminale.

## Une cote se définit à 20 °C

<!-- zone-niveau cote-a-20-degres : Terminale → BAC+2 -->
::: niveau Terminale
Sur un **dessin de définition**, le plan qui décrit une pièce à fabriquer, chaque **cote** est une dimension avec sa valeur, par exemple le diamètre d'un arbre. Toutes ces cotes sont données pour une pièce à **20 °C** : c'est la température de référence fixée par la norme ISO 1. Préciser une température est indispensable, car un solide qui chauffe s'allonge un peu : c'est la **dilatation thermique**. L'allongement $\Delta L$ est proportionnel à la longueur $L$, à l'écart de température $\Delta\theta$ et à un coefficient $\alpha$ propre au matériau : $\Delta L = \alpha \, L \, \Delta\theta$. Pour l'acier, $\alpha = 12 \times 10^{-6}$ par °C : une barre d'acier de 1 m s'allonge de 12 µm à chaque degré, un micromètre (1 µm) valant un millième de millimètre.

Exemple du cours : un arbre en acier mesure 50 mm à 20 °C ; à 23 °C, il est plus long de $12 \times 10^{-6} \times 50 \times 3 = 0{,}0018$ mm, soit 1,8 µm. C'est très peu, mais la tolérance d'un arbre de 50 mm de la classe de précision IT6, courante pour un arbre usiné avec soin, ne fait que 16 µm. Dans un atelier, la pièce, l'**étalon** (la pièce de référence sur laquelle on règle l'instrument) et l'instrument ne sont presque jamais à 20 °C : la température devient une **source d'erreur**, au même titre que celles que l'on apprend à identifier en physique-chimie lors d'une mesure.

La dilatation thermique n'est pas au programme de physique-chimie de Terminale : le cours [dilatation thermique](dilatation-thermique.md) de ce site la présente en avance, et elle est reprise après le bac, en BUT GMP, dans ce cours de 2e année.
:::

::: niveau BAC+1
Le cours [dilatation thermique](dilatation-thermique.md) a établi la loi $\Delta L = \alpha \, L \, \Delta\theta$. Toutes les cotes d'un dessin de définition sont données à **20 °C**, la température de référence de la norme ISO 1 : une cote décrit la pièce à 20 °C, et non dans l'état où on la mesure. Un arbre en acier de 50 mm, $\alpha = 12 \times 10^{-6}$ par °C, mesure 50 mm à 20 °C ; à 23 °C, il est plus long de $12 \times 10^{-6} \times 50\,000 \times 3 = 1{,}8$ µm.

En 1re année, le cours [chaleur et transferts](chaleur-transferts.md) a montré qu'une pièce ne prend la température de l'air qui l'entoure qu'avec retard, selon une constante de temps $\tau = m \, c / (h \, S)$ : dans l'exercice 3, une pièce de 20 kg d'acier met ≈ 61 min à perdre ≈ 63 % de son écart de température. Dans un atelier, la pièce, l'étalon et l'instrument ne sont donc presque jamais à 20 °C : la température devient une **source d'erreur** à traiter comme les autres, ce que fait ce cours de 2e année.
:::

::: niveau BAC+2
Toutes les cotes d'un dessin de définition sont données à **20 °C**, la température de référence de la norme ISO 1. Un arbre de 50 mm mesure 50 mm à 20 °C ; à 23 °C, il est plus long de 1,8 µm. Dans un atelier, la pièce, l'étalon et l'instrument ne sont presque jamais à 20 °C : la température devient une **source d'erreur** à traiter comme les autres.
:::

::: facile
Une cote est donnée pour une pièce à 20 °C.
Une pièce plus chaude est un peu plus longue.
L'écart est très petit, de l'ordre du micromètre.
Il compte quand la tolérance est serrée.
:::

## Ce qui compte : la différence entre pièce et étalon

<!-- zone-niveau difference-piece-etalon : Terminale → BAC+2 -->
::: niveau Terminale
À l'atelier, on mesure presque toujours par **comparaison**. Un **comparateur** est un instrument qui lit un très petit écart de longueur, au micromètre près. On le règle d'abord sur un étalon de 50 mm : il affiche alors 0. On met ensuite la pièce à la place de l'étalon : il affiche l'écart entre la pièce et l'étalon, par exemple − 22,5 µm si la pièce est un peu plus petite que 50 mm.

Si la pièce et l'étalon sont du même matériau et à la même température, ils s'allongent de la même quantité en chauffant : l'écart lu ne change pas. Avec deux matériaux différents, il change. Exemple du cours, dans un atelier à 23 °C, soit 3 °C au-dessus de 20 °C, en exprimant 50 mm en micromètres (50 000 µm) : une pièce en acier s'allonge de $12 \times 10^{-6} \times 50\,000 \times 3 = 1{,}8$ µm ; un étalon en carbure, matériau très dur et moins dilatable, de coefficient $5 \times 10^{-6}$ par °C, ne s'allonge que de $5 \times 10^{-6} \times 50\,000 \times 3 = 0{,}75$ µm. La pièce paraît donc trop grande de $1{,}8 - 0{,}75 = 1{,}05$ µm. Tout se joue sur deux différences :

- la différence des **coefficients de dilatation** de la pièce, $\alpha_p$, et de l'étalon, $\alpha_e$, notée $\Delta\alpha = \alpha_p - \alpha_e$ : ici $12 \times 10^{-6} - 5 \times 10^{-6} = 7 \times 10^{-6}$ par °C ;
- la différence de **température** $\delta$ entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude : avec un étalon plus froid de 0,5 °C que la pièce, l'écart lu grandit encore d'environ $5 \times 10^{-6} \times 50\,000 \times 0{,}5 \approx 0{,}13$ µm.
:::

::: niveau BAC+1
On mesure presque toujours par **comparaison** : le comparateur est réglé à zéro sur un étalon de 50 mm, puis on lit l'écart de la pièce. Si la pièce et l'étalon sont du même matériau et à la même température, la loi $\Delta L = \alpha \, L \, \Delta\theta$ leur donne le même allongement : leur écart reste juste. Sinon, à 23 °C, une pièce en acier ($\alpha_p = 12 \times 10^{-6}$ par °C) s'allonge de 1,8 µm et un étalon en carbure ($\alpha_e = 5 \times 10^{-6}$ par °C) de 0,75 µm : la pièce paraît trop grande de 1,05 µm. Tout se joue sur deux différences :

- la différence de **coefficient de dilatation** $\Delta\alpha = \alpha_p - \alpha_e$, ici $7 \times 10^{-6}$ par °C pour une pièce en acier et un étalon en carbure ;
- la différence de **température** $\delta$ entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude et n'a pas encore rejoint, par les transferts thermiques vus en 1re année, la température de l'étalon.
:::

::: niveau BAC+2
On mesure presque toujours par **comparaison** : l'instrument est réglé sur un étalon, puis on lit l'écart de la pièce. Si la pièce et l'étalon sont du même matériau et à la même température, ils grandissent ensemble et leur écart reste juste. Tout se joue sur deux différences :

- la différence de **coefficient de dilatation** $\Delta\alpha$, entre une pièce en acier et un étalon en carbure par exemple ;
- la différence de **température** $\delta$ entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude.
:::

![Comparaison d'une pièce et d'un étalon chauffés ensemble : de même matériau, ils grandissent de la même quantité et leur écart ne change pas ; une pièce en acier, α = 12 × 10⁻⁶, grandit plus qu'un étalon en carbure, α = 5 × 10⁻⁶ : leur écart change ; dessin exagéré](img/inc-comparaison.svg)

```mermaid
flowchart TB
    T["Température<br/>de l'atelier"] --> P["Pièce<br/>dilatée"]
    T --> E["Étalon<br/>dilaté"]
    P --> D["Écart lu<br/>au comparateur"]
    E --> D
    D --> C["Correction<br/>vers 20 °C"]
    C --> U["Incertitude<br/>restante"]
```

> **À retenir** : la mesure par comparaison corrige d'elle-même la dilatation commune ; seules restent la différence de matériaux et la différence de températures.

::: facile
On compare la pièce à une pièce modèle, l'étalon.
Les 2 pièces grandissent quand il fait chaud.
Si elles sont faites du même métal, l'écart reste le même.
Avec 2 métaux différents, l'écart change un peu.
:::

## Corriger, puis compter ce qui reste

<!-- zone-niveau corriger-puis-compter : Terminale → BAC+2 -->
::: niveau Terminale
La part connue de l'erreur se **corrige** : on mesure la température de l'atelier, 23 °C, on calcule l'écart qu'elle produit, 1,05 µm, et on le retire de la lecture. Mais la température n'est connue qu'à 2 °C près : elle se trouve quelque part entre 21 °C et 25 °C, sans valeur plus probable qu'une autre. De même, l'écart entre pièce et étalon n'est connu qu'entre deux bornes. Il reste donc un doute, que l'on chiffre, comme en physique-chimie, par une **incertitude-type**.

On ne dispose pas ici d'une série de mesures de la température : l'incertitude-type ne s'obtient pas par une approche statistique (évaluation de type A), mais par une autre approche (évaluation de type B), vue dès la Première. Pour une grandeur connue seulement entre deux bornes, on admet que l'incertitude-type vaut la demi-largeur de l'intervalle divisée par $\sqrt{3}$ : $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C. Cette règle, appelée loi rectangulaire, n'est pas au programme de physique-chimie de Terminale ; la partie « Les formules » de ce cours la présente. Comme chaque degré déplace la lecture de 0,35 µm (1,05 µm pour 3 °C), ce doute laisse sur la longueur une incertitude-type d'environ $0{,}35 \times 1{,}15 \approx 0{,}40$ µm.

La mesure a d'autres sources d'incertitude : la **répétabilité** (les lectures varient un peu quand on recommence, ce que chiffre l'écart type d'une série de mesures, évaluation de type A ; ici 0,5 µm) et l'**étalon** lui-même (incertitude-type 0,4 µm). Le **budget d'incertitude** est le tableau qui rassemble toutes ces incertitudes-types ; on les combine ensuite en une seule, comme les incertitudes-types composées de Terminale, à l'aide d'une formule fournie dans la partie « Les formules ». L'expression « budget d'incertitude » n'est pas au programme de Terminale : elle vient de la métrologie, reprise après le bac, en BUT GMP, dans ce cours de 2e année.
:::

::: niveau BAC+1
Depuis le lycée, on sait évaluer une incertitude-type par une approche statistique (type A) ou par une autre approche (type B), et composer des incertitudes-types à l'aide d'une formule. La métrologie range ces outils dans un **budget d'incertitude** : le tableau des sources d'incertitude de la mesure, chacune avec son incertitude-type, combinées par la racine de la somme des carrés.

La part connue de l'erreur thermique se **corrige** : à 23 °C, on retire 1,05 µm à la lecture. La part mal connue reste : la température n'est connue qu'entre 21 °C et 25 °C, l'écart $\delta$ entre pièce et étalon qu'à ± 0,5 °C. Chacune devient une **incertitude-type** de type B, par la loi rectangulaire $u = a / \sqrt{3}$, présentée dans la partie « Les formules » et dans le cours [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md) de 2e année : $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C. Cette part entre dans le budget de la mesure avec la répétabilité et l'étalon.
:::

::: niveau BAC+2
La part connue de l'erreur se **corrige** : on mesure la température et on calcule l'écart. La part mal connue reste : la température exacte et l'écart entre pièce et étalon ne sont connus qu'entre deux bornes. Cette part devient une **incertitude-type**, qui entre dans le budget d'incertitude de la mesure avec la répétabilité et l'étalon.
:::

::: facile
On calcule l'erreur due à la chaleur et on la retire.
Un petit doute reste, car la température bouge.
Ce doute s'ajoute aux autres doutes de la mesure.
:::

# Les formules

## L'écart thermique entre pièce et étalon

Une pièce de coefficient $\alpha_p$ à la température $\theta$, comparée à un étalon de coefficient $\alpha_e$ plus froid de $\delta$, paraît trop grande de :

$$\Delta L = L \left[\alpha_p (\theta - 20) - \alpha_e (\theta - \delta - 20)\right] = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta$$

avec $\Delta\alpha = \alpha_p - \alpha_e$. On corrige la lecture en lui retirant $\Delta L$.

**Ce que cela représente.**

- **Données.** Arbre en acier de 50 mm, $\alpha_p = 12 \times 10^{-6}$ par °C ; étalon en carbure, $\alpha_e = 5 \times 10^{-6}$ par °C ; atelier à 23 °C, $\delta$ estimé nul.
- **Méthode.** $L \, \Delta\alpha = 50\,000 \times 7 \times 10^{-6} = 0{,}35$ µm par °C, multiplié par l'écart à 20 °C.
- **Résultat.** $\Delta L = 0{,}35 \times 3 = 1{,}05$ µm : la lecture est trop grande de 1,05 µm.
- **Interprétation.** Le micromètre paraît petit, mais une tolérance IT6 sur 50 mm ne fait que 16 µm : l'erreur en prend plus de 6 %.

## La loi rectangulaire

Quand on sait seulement qu'une grandeur est comprise entre $x - a$ et $x + a$, sans valeur plus probable, son incertitude-type vaut :

$$u = \frac{a}{\sqrt{3}}$$

**Ce que cela représente.**

- **Données.** L'atelier est à 23 °C ± 2 °C : $a = 2$ °C.
- **Méthode.** On divise la demi-étendue par $\sqrt{3} \approx 1{,}732$.
- **Résultat.** $u_\theta = 2 / 1{,}732 \approx 1{,}15$ °C.
- **Interprétation.** L'incertitude-type est plus petite que la borne : elle joue le rôle d'un écart type, comparable à celui des mesures répétées.

![Loi rectangulaire : on sait seulement que la température est entre 21 °C et 25 °C, soit 23 °C ± 2 °C, sans valeur plus probable ; l'incertitude-type vaut u = 2 / √3 ≈ 1,15 °C](img/inc-rectangulaire.svg)

## L'incertitude thermique et le budget

Après correction, il reste les incertitudes sur $\theta$ et sur $\delta$. Elles se composent comme des écarts types indépendants :

$$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

puis entrent dans le budget complet, avec un facteur d'élargissement $k = 2$ :

$$u_c = \sqrt{u_{\text{therm}}^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

**Ce que cela représente.**

- **Données.** $u_\theta \approx 1{,}15$ °C ; $\delta$ connu à ± 0,5 °C, donc $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}29$ °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm.
- **Méthode.** On calcule chaque contribution en micromètres, puis la racine de la somme des carrés.
- **Résultat.** $0{,}35 \times 1{,}15 \approx 0{,}40$ µm et $0{,}25 \times 0{,}29 \approx 0{,}07$ µm, donc $u_{\text{therm}} \approx 0{,}41$ µm ; $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- **Interprétation.** La température moyenne pèse autant que l'étalon : dans l'atelier, elle compte parmi les premières sources d'incertitude.

![Budget d'incertitude du contrôle d'un arbre Ø 50 dans l'atelier : température moyenne ≈ 0,40 µm, écart pièce-étalon ≈ 0,07 µm, répétabilité 0,50 µm, étalon 0,40 µm ; incertitude composée u c ≈ 0,76 µm, élargie U ≈ 1,52 µm](img/inc-budget.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $L$ | longueur mesurée, en µm | 50 000 µm pour un arbre Ø 50 |
| $\alpha_p$, $\alpha_e$ | coefficients de dilatation de la pièce et de l'étalon, par °C | acier : $12 \times 10^{-6}$ ; carbure : $5 \times 10^{-6}$ ; aluminium : $23 \times 10^{-6}$ |
| $\Delta\alpha$ | différence $\alpha_p - \alpha_e$ | $7 \times 10^{-6}$ par °C pour acier et carbure |
| $\theta$ | température de la pièce, en °C | 23 °C ± 2 °C dans l'atelier |
| $\delta$ | écart de température entre pièce et étalon, en °C | ± 0,5 °C après stabilisation |
| $u_\theta$, $u_\delta$ | incertitudes-types sur $\theta$ et $\delta$ | ≈ 1,15 °C et ≈ 0,29 °C |
| $u_c$, $U$ | incertitude composée, incertitude élargie | ≈ 0,76 µm et ≈ 1,52 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dilatation<br/>thermique (Tle)"] --> N["Incertitude thermique<br/>de mesure (BUT)"]
    C["Chaleur et<br/>transferts (BUT)"] --> N
    G["Budget d'incertitude<br/>(maths fil 7)"] --> N
    K["Capteurs<br/>de mesure (fil 5)"] --> N
    N --> R["Décision de<br/>conformité (maths fil 7)"]
    N --> M["Incertitude<br/>en MMT (maths fil 7)"]
    click D href "dilatation-thermique.md"
    click C href "chaleur-transferts.md"
    click G href "../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md"
    click K href "../fil-5-electricite-signaux/capteurs-mesure.md"
    click R href "../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md"
    click M href "../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md"
```

La [dilatation thermique](dilatation-thermique.md) donnait $\Delta L = \alpha L \Delta\theta$ ; le cours [chaleur et transferts](chaleur-transferts.md) disait combien de temps une pièce chaude met à revenir à la température de l'air. Ce cours les met au service de la mesure : la température est relevée par un [capteur](../fil-5-electricite-signaux/capteurs-mesure.md), et son incertitude entre dans le [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md).

Le résultat sert à la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) selon l'ISO 14253-1 : une pièce n'est déclarée conforme que si tout l'intervalle de mesure tient dans les [cotes limites](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md). Le même raisonnement vaut pour une [machine à mesurer tridimensionnelle](../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md). Ce cours termine le fil 6.

# Exemple travaillé

**Un arbre Ø 50 en acier est contrôlé dans l'atelier, au comparateur réglé sur un étalon en carbure.** L'atelier est à 23 °C ± 2 °C ; la pièce et l'étalon, posés côte à côte depuis une heure, diffèrent de ± 0,5 °C au plus. On cherche la correction et l'incertitude thermique.

**Étape 1, la sensibilité.**

$$L \, \Delta\alpha = 50\,000 \times (12 - 5) \times 10^{-6} = 0{,}35 \text{ µm par °C}$$

**Étape 2, la correction.**

$$\Delta L = 0{,}35 \times (23 - 20) = 1{,}05 \text{ µm}$$

La lecture est trop grande de 1,05 µm ; on la retire.

**Étape 3, les incertitudes-types.**

$$u_\theta = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ °C} \qquad u_\delta = \frac{0{,}5}{\sqrt{3}} \approx 0{,}29 \text{ °C}$$

**Étape 4, l'incertitude thermique.**

$$u_{\text{therm}} \approx \sqrt{(0{,}35 \times 1{,}155)^2 + (0{,}25 \times 0{,}289)^2} \approx \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41 \text{ µm}$$

La température moyenne fournit presque toute l'incertitude thermique ; l'écart entre pièce et étalon pèse peu, parce que $L \, \alpha_e = 0{,}25$ µm par °C et que $\delta$ est bien connu.

![Correction thermique d'un arbre en acier comparé à un étalon en carbure : L Δα = 0,35 µm par °C ; à 23 °C, la correction vaut 1,05 µm ; la température, connue entre 21 et 25 °C, laisse la correction entre 0,35 et 1,75 µm](img/inc-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La correction croît de 0,35 µm par degré au-dessus de 20 °C.
- **Le point rouge.** À 23 °C, la correction vaut 1,05 µm.
- **La bande orange.** La température, connue entre 21 et 25 °C, laisse la correction entre 0,35 et 1,75 µm : c'est cette marge qui devient l'incertitude.

# Pièges classiques

> **Piège classique** : corriger la dilatation de la pièce seule. Avec un comparateur réglé sur un étalon, seule la différence $\Delta\alpha$ compte : corriger avec $\alpha_p = 12 \times 10^{-6}$ au lieu de $7 \times 10^{-6}$ surestime la correction de ≈ 71 %.

> **Piège n°2** : prendre la borne pour l'incertitude-type. 23 °C ± 2 °C donne $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C, pas 2 °C : l'erreur grossit tout le budget.

> **Piège n°3** : mesurer une pièce qui sort de la machine. Elle peut garder plusieurs degrés d'avance sur l'étalon pendant plus d'une heure ; il faut la laisser se stabiliser sur le marbre, ou mesurer sa température.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une pièce en aluminium contre un étalon en acier

**Difficulté : 1/5**

**Énoncé.** On compare une longueur de 100 mm d'une pièce en aluminium, $\alpha_p = 23 \times 10^{-6}$ par °C, à un étalon en acier, $\alpha_e = 12 \times 10^{-6}$ par °C. La pièce et l'étalon sont à la même température, celle de l'atelier : 22 °C ± 1 °C.

1. Calculer $L \, \Delta\alpha$ en µm par °C.
2. De combien la lecture est-elle trop grande à 22 °C ?
3. Calculer l'incertitude-type sur la température, puis sa contribution en micromètres.

**Solution**

1. **Sensibilité.** $L \, \Delta\alpha = 100\,000 \times 11 \times 10^{-6} = 1{,}1$ µm par °C.
2. **Correction.** $1{,}1 \times (22 - 20) = 2{,}2$ µm : on retire 2,2 µm à la lecture.
3. **Incertitude.** $u_\theta = 1 / \sqrt{3} \approx 0{,}577$ °C, donc $1{,}1 \times 0{,}577 \approx 0{,}635$ µm.

::: demonstration

**Données.** $L = 100\,000$ µm ; $\alpha_p = 23 \times 10^{-6}$ par °C ; $\alpha_e = 12 \times 10^{-6}$ par °C ; $\theta = 22$ °C ± 1 °C ; $\delta = 0$.

**On cherche.** La correction à apporter à la lecture et la contribution de la température à l'incertitude.

**Raisonnement.** Démonstration directe : on applique la formule de l'écart thermique avec $\delta = 0$, puis la loi rectangulaire.

**Étape 1, sensibilité.** $\Delta\alpha = 23 \times 10^{-6} - 12 \times 10^{-6} = 11 \times 10^{-6}$ par °C, d'où $L \, \Delta\alpha = 1{,}1$ µm par °C.

**Étape 2, correction.** Avec $\delta = 0$, l'écart thermique vaut :

$$\Delta L = L \, \Delta\alpha \, (\theta - 20) = 1{,}1 \times 2 = 2{,}2 \text{ µm}$$

**Étape 3, incertitude.** La température est connue à ± 1 °C, sans valeur plus probable :

$$u_\theta = \frac{1}{\sqrt{3}} \approx 0{,}577 \text{ °C} \qquad L \, \Delta\alpha \, u_\theta \approx 1{,}1 \times 0{,}577 \approx 0{,}635 \text{ µm}$$

**Conclusion.** La lecture est trop grande de 2,2 µm, qu'on retire ; il reste une incertitude-type d'environ 0,635 µm due à la température.

:::

```python run
from math import sqrt

LENGTH_UM = 100_000
ALPHA_PART = 23e-6
ALPHA_GAUGE = 12e-6
TEMPERATURE_C = 22
HALF_RANGE_C = 1


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = LENGTH_UM * (ALPHA_PART - ALPHA_GAUGE)
u_theta = HALF_RANGE_C / sqrt(3)
print(f"sensibilité : {fr(sensitivity, 1)} µm par °C")
print(f"correction : {fr(sensitivity * (TEMPERATURE_C - 20), 1)} µm")
print(f"u_theta = {fr(u_theta)} °C -> contribution {fr(sensitivity * u_theta)} µm")
```

![Exercice 1 : écart de lecture en fonction de la température de l'atelier, droite de pente 1,1 µm par °C qui passe par 0 à 20 °C ; 2,2 µm à 22 °C ; la bande 21-23 °C donne de 1,1 à 3,3 µm](img/inc-aluminium.svg)

**Sur le graphe.**

- **La droite bleue.** L'écart vaut zéro à 20 °C, la température de référence, et croît de 1,1 µm par degré.
- **Le point rouge.** À 22 °C, la lecture est trop grande de 2,2 µm.
- **Interprétation.** La bande grisée montre ce que l'on ignore : entre 21 et 23 °C, l'écart vaut de 1,1 à 3,3 µm ; l'incertitude-type en résume l'ampleur.

## Exercice 2 — Le choix de l'étalon

**Difficulté : 2/5**

On contrôle une cote de 50 mm dans l'atelier, à 23 °C ± 2 °C, la pièce et l'étalon différant de ± 0,5 °C au plus. Coefficients : acier $12 \times 10^{-6}$, carbure $5 \times 10^{-6}$, aluminium $23 \times 10^{-6}$ par °C.

1. Calculer $u_{\text{therm}}$ pour une pièce en acier et un étalon en acier.
2. Même calcul avec un étalon en carbure.
3. Même calcul pour une pièce en aluminium et un étalon en acier. Quel couple choisir ?

**Solution**

1. $\Delta\alpha = 0$ : seul le terme en $\delta$ reste, $50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}17$ µm.

2. $\Delta\alpha = 7 \times 10^{-6}$ : $u_{\text{therm}} \approx \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.

3. $\Delta\alpha = 11 \times 10^{-6}$ : $L \, \Delta\alpha \, u_\theta = 0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $L \, \alpha_e \, u_\delta \approx 0{,}173$ µm, donc $u_{\text{therm}} \approx 0{,}66$ µm. L'étalon du même matériau que la pièce donne la plus petite incertitude.

::: demonstration

**Données.** $L = 50\,000$ µm ; $u_\theta = 2 / \sqrt{3} \approx 1{,}155$ °C ; $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}289$ °C.

**On cherche.** L'incertitude thermique $u_{\text{therm}}$ pour chacun des trois couples pièce-étalon.

**Raisonnement.** Démonstration directe : pour chaque couple, on calcule $\Delta\alpha$, puis on applique la formule de $u_{\text{therm}}$ (partie « Les formules »).

:::: calcul Incertitude thermique pour chaque couple
- [3] Pour chaque couple, on compose les deux contributions :

  $$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

- [4] Acier et acier : $\Delta\alpha = 0$ et $L \, \alpha_e \, u_\delta = 50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}173$ µm.
- [4] Acier et carbure : $0{,}35 \times 1{,}155 \approx 0{,}404$ µm et $0{,}25 \times 0{,}289 \approx 0{,}072$ µm, d'où $\sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.
- [4] Aluminium et acier : $0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $0{,}60 \times 0{,}289 \approx 0{,}173$ µm, d'où $\sqrt{0{,}635^2 + 0{,}173^2} \approx 0{,}66$ µm.
- [1] L'incertitude thermique vaut ≈ 0,17 µm, ≈ 0,41 µm et ≈ 0,66 µm.

::::

**Conclusion.** Sur ces trois couples, l'incertitude thermique grandit avec $\Delta\alpha$ : ≈ 0,17 µm pour $\Delta\alpha = 0$, ≈ 0,41 µm pour $7 \times 10^{-6}$ par °C, puis ≈ 0,66 µm pour $11 \times 10^{-6}$ par °C. Un étalon du même matériau que la pièce est le meilleur choix.

:::

```python run
from math import hypot, sqrt

LENGTH = 50000                  # L, in µm
TEMPERATURE_BOUND = 2           # θ known to ± 2 °C
OFFSET_BOUND = 0.5              # δ known to ± 0.5 °C
STEEL = 12e-6                   # α, per °C
CARBIDE = 5e-6                  # α, per °C
ALUMINIUM = 23e-6               # α, per °C
PAIRS = (
    ("acier / acier", STEEL, STEEL),
    ("acier / carbure", STEEL, CARBIDE),
    ("aluminium / acier", ALUMINIUM, STEEL),
)

u_theta = TEMPERATURE_BOUND / sqrt(3)
u_delta = OFFSET_BOUND / sqrt(3)
for name, alpha_part, alpha_standard in PAIRS:
    temperature_term = LENGTH * (alpha_part - alpha_standard) * u_theta
    offset_term = LENGTH * alpha_standard * u_delta
    u_therm = hypot(temperature_term, offset_term)
    print(f"{name} : u therm = {u_therm:.2f} µm")
```

![Incertitude thermique du contrôle d'une cote de 50 mm dans l'atelier, 23 °C ± 2 °C, écart pièce-étalon ± 0,5 °C : pièce et étalon en acier, ≈ 0,17 µm ; pièce acier et étalon carbure, ≈ 0,41 µm ; pièce aluminium et étalon acier, ≈ 0,66 µm](img/inc-graphe-ex1.svg)

**Sur le graphe.**

- **Les barres orange.** L'incertitude thermique grandit avec la différence de coefficients $\Delta\alpha$.
- **La première barre.** Avec $\Delta\alpha = 0$, il ne reste que l'effet de l'écart $\delta$ entre pièce et étalon.
- **Interprétation.** Choisir l'étalon du matériau de la pièce divise l'incertitude thermique par ≈ 2,4 par rapport au carbure.

## Exercice 3 — La pièce qui sort de la machine

**Difficulté : 3/5**

Une pièce de 20 kg d'acier ($c = 460$ J/(kg·K)) sort d'usinage à 28 °C dans un atelier à 20 °C. Posée sur le marbre, elle échange avec l'air : $h S = 2{,}5$ W/K. On veut contrôler une cote de 200 mm.

1. Calculer la constante de temps du refroidissement.
2. Au bout de combien de temps la pièce est-elle à 20,5 °C ?
3. De combien la cote de 200 mm est-elle trop grande à la sortie, puis à 20,5 °C ?

**Solution**

1. $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s, soit ≈ 61 min.

2. $\theta(t) = 20 + 8 \, e^{-t/\tau}$ ; on veut $8 \, e^{-t/\tau} = 0{,}5$, soit $t = \tau \ln 16 \approx 10\,200$ s, soit ≈ 170 min.

3. $\Delta L = 12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm, soit 19,2 µm à la sortie ; $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm, soit 1,2 µm à 20,5 °C.

::: demonstration

**Données.** $m = 20$ kg ; $c = 460$ J/(kg·K) ; $h S = 2{,}5$ W/K ; de 28 °C vers 20 °C ; $L = 200$ mm ; $\alpha = 12 \times 10^{-6}$ par °C.

**On cherche.** La constante de temps $\tau$, la durée d'attente jusqu'à 20,5 °C et l'erreur sur la cote.

**Raisonnement.** Démonstration directe : de la loi phénoménologique de Newton (cours [chaleur et transferts](chaleur-transferts.md)), avec $h S$ et la température de l'air constantes, à la durée d'attente, puis la loi de dilatation donne l'erreur.

:::: calcul Constante de temps
- [3] Le refroidissement suit un premier ordre :

  $$\theta(t) = \theta_{\text{air}} + (\theta_0 - \theta_{\text{air}}) \, e^{-t/\tau} \qquad \tau = \frac{m \, c}{h \, S}$$

- [4] $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s.
- [1] La constante de temps vaut 3 680 s, soit ≈ 61 min.

::::

:::: calcul Durée d'attente
- [3] On cherche $t$ tel que l'écart à l'air, $\theta(t) - 20 = 8 \, e^{-t/\tau}$, vaille 0,5 °C :

  $$8 \, e^{-t/\tau} = 0{,}5$$

- [4] On divise les deux membres par 8 :

  $$e^{-t/\tau} = \frac{0{,}5}{8} = \frac{1}{16}$$

- [4] On prend le logarithme népérien des deux membres, qui sont strictement positifs, et on utilise $\ln \dfrac{1}{16} = - \ln 16$ :

  $$- \frac{t}{\tau} = - \ln 16$$

- [3] On multiplie les deux membres par $- \tau$ :

  $$t = \tau \ln 16$$

- [4] Application numérique, avec $\ln 16 \approx 2{,}773$ : $t \approx 3\,680 \times 2{,}773 \approx 10\,200$ s.
- [1] Il faut attendre ≈ 10 200 s, soit ≈ 170 min.

::::

:::: calcul Erreur sur la cote
- [3] On applique la loi de dilatation :

  $$\Delta L = \alpha \, L \, (\theta - 20)$$

- [4] À 28 °C : $12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm ; à 20,5 °C : $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm.
- [1] La cote est trop grande de 19,2 µm à la sortie, de 1,2 µm à 20,5 °C.

::::

**Conclusion.** Avec $\tau \approx 61$ min, la pièce n'atteint 20,5 °C qu'au bout de ≈ 170 min ; l'erreur sur la cote passe de 19,2 µm à 1,2 µm.

:::

```python run
from math import log

MASS = 20                       # m, in kg
SPECIFIC_HEAT = 460             # c, in J/(kg·K)
EXCHANGE = 2.5                  # h S, in W/K
AIR_TEMPERATURE = 20            # in °C
START_TEMPERATURE = 28          # in °C
TARGET_TEMPERATURE = 20.5       # in °C
ALPHA = 12e-6                   # steel, per °C
LENGTH = 200                    # in mm
SECONDS_PER_MINUTE = 60
MICROMETRES_PER_MM = 1000

tau = MASS * SPECIFIC_HEAT / EXCHANGE
start_gap = START_TEMPERATURE - AIR_TEMPERATURE
target_gap = TARGET_TEMPERATURE - AIR_TEMPERATURE
waiting_time = tau * log(start_gap / target_gap)
tau_minutes = tau / SECONDS_PER_MINUTE
waiting_minutes = waiting_time / SECONDS_PER_MINUTE
time_constant = f"τ = {tau:.0f} s = {tau_minutes:.0f} min"
print(f"{time_constant} ; attente : {waiting_minutes:.0f} min")
for temperature in (START_TEMPERATURE, TARGET_TEMPERATURE):
    gap = temperature - AIR_TEMPERATURE
    elongation = ALPHA * LENGTH * gap * MICROMETRES_PER_MM
    print(f"à {temperature} °C : ΔL = {elongation:.1f} µm")
```

![Refroidissement d'une pièce de 20 kg d'acier sortie à 28 °C dans un atelier à 20 °C : θ(t) = 20 + 8 e^(−t/τ) avec τ ≈ 61 min ; elle n'est à 20,5 °C qu'au bout de t ≈ 170 min ; la cote de 200 mm est trop grande de 19,2 µm à la sortie et de 1,2 µm à 20,5 °C](img/inc-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe rouge.** La pièce refroidit vite au début, puis de plus en plus lentement.
- **Le point orange.** À $\tau \approx 61$ min, elle a perdu ≈ 63 % de son écart.
- **La bande verte.** 20,5 °C ne sont atteints qu'au bout de ≈ 170 min, presque trois heures.
- **Interprétation.** Mesurer à la sortie de la machine fausse la cote de 19,2 µm : il faut attendre, ou corriger avec la température mesurée.

## Exercice 4 — Où gagner sur le budget d'incertitude

**Difficulté : 3/5**

**Énoncé.** On contrôle un diamètre de 120 mm d'une pièce en acier, $\alpha_p = 12 \times 10^{-6}$ par °C, par comparaison à un étalon en carbure, $\alpha_e = 5 \times 10^{-6}$ par °C. On a $u_{\text{rép}} = 0{,}6$ µm et $u_{\text{étalon}} = 0{,}5$ µm, avec $k = 2$.

1. Dans l'atelier, la température est connue à ± 3 °C et l'écart pièce-étalon $\delta$ à ± 1 °C. Calculer $u_{\text{therm}}$, $u_c$ et $U$.
2. Quelle source pèse le plus ?
3. En salle de métrologie, la température est connue à ± 0,5 °C et $\delta$ à ± 0,2 °C. Recalculer $U$.

**Solution**

1. **Atelier.** $L \, \Delta\alpha = 0{,}84$ µm/°C et $L \, \alpha_e = 0{,}6$ µm/°C ; $u_\theta \approx 1{,}732$ °C et $u_\delta \approx 0{,}577$ °C ; contributions ≈ 1,455 et ≈ 0,346 µm ; $u_{\text{therm}} \approx 1{,}496$ µm, $u_c \approx 1{,}687$ µm, $U \approx 3{,}37$ µm.
2. **Source dominante.** La température moyenne : 1,455 µm, plus que la répétabilité et l'étalon réunis.
3. **Salle de métrologie.** Contributions ≈ 0,242 et ≈ 0,069 µm, $u_{\text{therm}} \approx 0{,}252$ µm, $u_c \approx 0{,}821$ µm, $U \approx 1{,}64$ µm : l'incertitude élargie est divisée par environ 2.

::: demonstration

**Données.** $L = 120\,000$ µm ; $\Delta\alpha = 7 \times 10^{-6}$ par °C ; $\alpha_e = 5 \times 10^{-6}$ par °C ; $u_{\text{rép}} = 0{,}6$ µm ; $u_{\text{étalon}} = 0{,}5$ µm ; $k = 2$ ; demi-étendues 3 °C et 1 °C, puis 0,5 °C et 0,2 °C.

**On cherche.** L'incertitude élargie dans les deux locaux et la source dominante.

**Raisonnement.** Démonstration directe : on convertit chaque demi-étendue en incertitude-type, on la multiplie par sa sensibilité, puis on compose les contributions indépendantes.

**Étape 1, sensibilités.** $L \, \Delta\alpha = 120\,000 \times 7 \times 10^{-6} = 0{,}84$ µm/°C et $L \, \alpha_e = 120\,000 \times 5 \times 10^{-6} = 0{,}6$ µm/°C.

**Étape 2, atelier.** $u_\theta = 3 / \sqrt{3} \approx 1{,}732$ °C et $u_\delta = 1 / \sqrt{3} \approx 0{,}577$ °C, d'où :

$$u_{\text{therm}} = \sqrt{(0{,}84 \times 1{,}732)^2 + (0{,}6 \times 0{,}577)^2} \approx \sqrt{1{,}455^2 + 0{,}346^2} \approx 1{,}496 \text{ µm}$$

Puis $u_c = \sqrt{1{,}496^2 + 0{,}6^2 + 0{,}5^2} \approx 1{,}687$ µm et $U = 2 u_c \approx 3{,}37$ µm.

**Étape 3, salle de métrologie.** $u_\theta \approx 0{,}289$ °C et $u_\delta \approx 0{,}115$ °C, d'où des contributions ≈ 0,242 µm et ≈ 0,069 µm, $u_{\text{therm}} \approx 0{,}252$ µm et :

$$u_c = \sqrt{0{,}252^2 + 0{,}6^2 + 0{,}5^2} \approx 0{,}821 \text{ µm} \qquad U \approx 1{,}64 \text{ µm}$$

**Conclusion.** Dans l'atelier, la température moyenne domine le budget et $U \approx 3{,}37$ µm ; en salle de métrologie, $U \approx 1{,}64$ µm, et ce sont alors la répétabilité et l'étalon qui pèsent le plus.

:::

```python run
from math import sqrt

LENGTH_UM = 120_000
DELTA_ALPHA = 7e-6
ALPHA_GAUGE = 5e-6
U_REPEAT = 0.6
U_GAUGE = 0.5
K = 2
ROOMS = {"atelier": (3, 1), "salle de métrologie": (0.5, 0.2)}


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


for room, (half_theta, half_delta) in ROOMS.items():
    c_theta = LENGTH_UM * DELTA_ALPHA * half_theta / sqrt(3)
    c_delta = LENGTH_UM * ALPHA_GAUGE * half_delta / sqrt(3)
    u_therm = sqrt(c_theta ** 2 + c_delta ** 2)
    u_c = sqrt(u_therm ** 2 + U_REPEAT ** 2 + U_GAUGE ** 2)
    print(f"{room} : {fr(c_theta)} et {fr(c_delta)} µm ; u_therm = {fr(u_therm)} µm ; "
          f"u_c = {fr(u_c)} µm ; U = {fr(K * u_c, 2)} µm")
```

![Exercice 4 : budgets d'incertitude comparés ; atelier : température moyenne ≈ 1,455 µm, écart pièce-étalon ≈ 0,346 µm, répétabilité 0,6 µm, étalon 0,5 µm, U ≈ 3,37 µm ; salle de métrologie : ≈ 0,242 µm, ≈ 0,069 µm, 0,6 µm, 0,5 µm, U ≈ 1,64 µm](img/inc-budgets.svg)

**Sur le schéma.**

- **Les barres de l'atelier.** La barre de la température moyenne écrase les trois autres.
- **Les barres de la salle.** La température moyenne passe sous la répétabilité et l'étalon.
- **Interprétation.** Pour réduire une incertitude, on s'attaque d'abord à la plus grosse contribution : ici, la stabilité thermique du local.

## Exercice 5 — Attendre ou corriger

**Difficulté : 4/5**

**Énoncé.** On contrôle une longueur de 300 mm d'une pièce en acier avec un étalon en acier, $\alpha = 12 \times 10^{-6}$ par °C, posé depuis longtemps sur le marbre. La pièce arrive de l'usinage plus chaude que l'étalon de $\delta_0 = 10$ °C. Son écart à l'étalon décroît selon $\delta(t) = 10 \, e^{-t/\tau}$, avec $\tau = 3\,000$ s.

1. Sans correction, l'erreur de lecture vaut $L \, \alpha \, \delta$. Calculer cette erreur à l'arrivée de la pièce.
2. On veut une erreur de 0,5 µm au plus sans correction. Combien de temps faut-il attendre ?
3. On mesure plutôt $\delta$ avec deux thermomètres de contact, à ± 0,2 °C près, et on corrige tout de suite. Calculer l'incertitude-type qui reste. Quelle méthode choisir ?

**Solution**

1. **À l'arrivée.** $L \, \alpha = 300\,000 \times 12 \times 10^{-6} = 3{,}6$ µm/°C, donc l'erreur vaut $3{,}6 \times 10 = 36$ µm.
2. **Attente.** Il faut $\delta \le 0{,}5 / 3{,}6 \approx 0{,}139$ °C, soit $t = 3\,000 \ln (10 / 0{,}139) = 3\,000 \ln 72 \approx 12\,830$ s, environ 3 h 34 min.
3. **Correction.** $u_\delta = 0{,}2 / \sqrt{3} \approx 0{,}115$ °C, donc $3{,}6 \times 0{,}115 \approx 0{,}416$ µm, sous 0,5 µm : corriger évite plus de 3 h 30 d'attente.

::: demonstration

**Données.** $L = 300\,000$ µm ; $\alpha = 12 \times 10^{-6}$ par °C pour la pièce et l'étalon ; $\delta(t) = 10 \, e^{-t/\tau}$ ; $\tau = 3\,000$ s ; erreur admise 0,5 µm ; thermomètres à ± 0,2 °C.

**On cherche.** L'erreur à l'arrivée, l'attente nécessaire sans correction, puis l'incertitude après correction.

**Raisonnement.** Démonstration directe : avec $\Delta\alpha = 0$, seul le terme en $\delta$ de l'écart thermique reste ; on résout l'inéquation sur $\delta(t)$ avec le logarithme, puis on applique la loi rectangulaire.

**Étape 1, erreur à l'arrivée.** Avec $\Delta\alpha = 0$, l'écart thermique se réduit à $L \, \alpha \, \delta = 3{,}6 \, \delta$ µm, soit 36 µm pour $\delta = 10$ °C.

**Étape 2, attente.** On veut $3{,}6 \times 10 \, e^{-t/\tau} \le 0{,}5$. La fonction $t \mapsto e^{-t/\tau}$ décroît, donc :

$$e^{-t/\tau} \le \frac{0{,}5}{36} = \frac{1}{72} \quad \Longleftrightarrow \quad t \ge \tau \ln 72 \approx 12\,830 \text{ s}$$

**Étape 3, correction.** On retire $3{,}6 \, \delta_{\text{mesuré}}$ à la lecture. Il reste l'incertitude sur $\delta$, connu à ± 0,2 °C :

$$u = L \, \alpha \, \frac{0{,}2}{\sqrt{3}} \approx 3{,}6 \times 0{,}115 \approx 0{,}416 \text{ µm}$$

**Conclusion.** Sans correction, il faut attendre environ 12 830 s, plus de 3 h 30 ; en mesurant l'écart de température et en corrigeant, on contrôle tout de suite avec une incertitude-type d'environ 0,416 µm.

:::

```python run
from math import exp, log, sqrt

LENGTH_UM = 300_000
ALPHA = 12e-6
DELTA_0_C = 10
TAU_S = 3000
MAX_ERROR_UM = 0.5
THERMOMETER_HALF_RANGE_C = 0.2


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = LENGTH_UM * ALPHA
print(f"erreur à l'arrivée : {fr(sensitivity * DELTA_0_C, 1)} µm")
wait = TAU_S * log(sensitivity * DELTA_0_C / MAX_ERROR_UM)
print(f"attente sans correction : {fr(wait, 0)} s, soit {fr(wait / 3600, 2)} h")
print(f"vérification : erreur après attente {fr(sensitivity * DELTA_0_C * exp(-wait / TAU_S))} µm")
u_corrected = sensitivity * THERMOMETER_HALF_RANGE_C / sqrt(3)
print(f"avec correction immédiate : u = {fr(u_corrected)} µm")
```

![Exercice 5 : erreur de lecture sans correction en fonction du temps d'attente, 36 µm à l'arrivée puis décroissance exponentielle ; elle passe sous 0,5 µm à ≈ 12 830 s ; avec correction immédiate, l'incertitude-type vaut ≈ 0,416 µm dès l'arrivée](img/inc-attente.svg)

**Sur le graphe.**

- **La courbe bleue.** L'erreur sans correction décroît comme l'écart de température : 36 µm au départ, divisée par $e$ toutes les 3 000 s.
- **Le point rouge.** Elle passe sous 0,5 µm au bout d'environ 12 830 s.
- **Interprétation.** La droite verte de la correction est déjà sous la limite à l'arrivée : mesurer la température coûte moins cher qu'attendre.

## Exercice 6 — Le contrôle d'un arbre Ø 50 g6

**Difficulté : 4/5**

Un arbre Ø 50 g6 en acier doit avoir des écarts entre − 25 µm et − 9 µm, soit un diamètre de 49,975 à 49,991 mm. On le contrôle au comparateur, réglé sur un étalon en carbure de 50 mm. Le budget comprend la répétabilité, $u_{\text{rép}} = 0{,}5$ µm, et l'étalon, $u_{\text{étalon}} = 0{,}4$ µm ; on prend $k = 2$.

![Contrôle d'un arbre Ø 50 g6 en acier par comparaison : un comparateur sur colonne est réglé sur un étalon en carbure, puis on mesure l'écart de l'arbre ; deux thermomètres donnent la température de la pièce et de l'étalon](img/inc-montage.svg)

1. Dans l'atelier, à 23 °C ± 2 °C et $\delta$ à ± 0,5 °C, le comparateur lit − 22,5 µm. Calculer la mesure corrigée, $u_c$ et $U$. La pièce est-elle conforme ?
2. Que conclurait-on en oubliant la correction ?
3. En salle de métrologie, à 20 °C ± 0,2 °C et $\delta$ à ± 0,1 °C, on lit − 23,6 µm. Conclure.

**Solution**

1. La correction vaut 1,05 µm : mesure corrigée $- 22{,}5 - 1{,}05 = - 23{,}55$ µm. Avec $u_{\text{therm}} \approx 0{,}41$ µm, $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm. L'intervalle va de ≈ − 25,07 à ≈ − 22,03 µm : il chevauche la limite − 25 µm. On ne peut prouver ni la conformité ni la non-conformité.

2. Sans correction, l'intervalle va de ≈ − 24,02 à ≈ − 20,98 µm, entièrement dans la tolérance : on déclarerait à tort la pièce conforme.

3. $u_{\text{therm}} \approx \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm, $u_c \approx 0{,}64$ µm, $U \approx 1{,}28$ µm. L'intervalle va de ≈ − 24,88 à ≈ − 22,32 µm, entièrement dans la tolérance : la conformité est prouvée.

::: demonstration

**Données.** Tolérance de − 25 à − 9 µm ; $L \, \Delta\alpha = 0{,}35$ µm par °C ; $L \, \alpha_e = 0{,}25$ µm par °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm ; $k = 2$.

**On cherche.** Pour chaque cas, l'intervalle $x \pm U$ et sa position par rapport à la tolérance.

**Raisonnement.** Démonstration directe : on corrige la lecture, on compose les incertitudes-types, puis on compare l'intervalle aux limites de la tolérance (ISO 14253-1).

:::: calcul Mesure corrigée dans l'atelier
- [3] On retire la correction thermique de la lecture :

  $$x_{\text{corr}} = x_{\text{lu}} - L \, \Delta\alpha \, (\theta - 20)$$

- [4] $x_{\text{corr}} = - 22{,}5 - 0{,}35 \times 3 = - 23{,}55$ µm.
- [1] La mesure corrigée vaut − 23,55 µm.

::::

:::: calcul Incertitude élargie dans l'atelier
- [3] On compose les quatre contributions :

  $$u_c = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

- [4] $u_c \approx \sqrt{0{,}404^2 + 0{,}072^2 + 0{,}5^2 + 0{,}4^2} \approx \sqrt{0{,}579} \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- [2] Intervalle : de $- 23{,}55 - 1{,}52 = - 25{,}07$ µm à $- 23{,}55 + 1{,}52 = - 22{,}03$ µm.
- [1] L'intervalle chevauche la limite − 25 µm : la décision est impossible.

::::

:::: calcul Lecture sans correction
- [3] On garde la lecture brute avec la même incertitude :

  $$x_{\text{lu}} - U \leq x \leq x_{\text{lu}} + U$$

- [4] $- 22{,}5 - 1{,}52 = - 24{,}02$ µm et $- 22{,}5 + 1{,}52 = - 20{,}98$ µm.
- [1] L'intervalle tient dans la tolérance : la conclusion « conforme » serait fausse.

::::

:::: calcul Mesure en salle de métrologie
- [3] Mêmes relations, avec $u_\theta = 0{,}2 / \sqrt{3}$ et $u_\delta = 0{,}1 / \sqrt{3}$ ; à 20 °C, la correction est nulle.
- [4] $u_{\text{therm}} \approx \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm ; $u_c \approx \sqrt{0{,}043^2 + 0{,}5^2 + 0{,}4^2} \approx 0{,}64$ µm ; $U \approx 1{,}28$ µm.
- [2] Intervalle : de ≈ − 24,88 µm à ≈ − 22,32 µm.
- [1] L'intervalle tient entièrement dans la tolérance : la conformité est prouvée.

::::

**Conclusion.** Dans l'atelier, la mesure corrigée − 23,55 µm, avec $U \approx 1{,}52$ µm, donne un intervalle qui chevauche la limite : on ne peut pas décider. Sans correction, on déclarerait à tort la pièce conforme. En salle, − 23,6 µm avec $U \approx 1{,}28$ µm prouve la conformité.

:::

```python run
from math import hypot, sqrt

LOWER_LIMIT = -25               # tolerance, lower deviation in µm
UPPER_LIMIT = -9                # tolerance, upper deviation in µm
SENSITIVITY = 0.35              # L Δα, in µm per °C
STANDARD_SENSITIVITY = 0.25     # L α e, in µm per °C
U_REPEATABILITY = 0.5           # in µm
U_STANDARD = 0.4                # in µm
REFERENCE_TEMPERATURE = 20      # in °C
COVERAGE_FACTOR = 2             # k


def decide(reading, temperature, temperature_bound, offset_bound):
    correction = SENSITIVITY * (temperature - REFERENCE_TEMPERATURE)
    corrected = reading - correction
    u_theta = temperature_bound / sqrt(3)
    u_delta = offset_bound / sqrt(3)
    u_therm = hypot(SENSITIVITY * u_theta, STANDARD_SENSITIVITY * u_delta)
    u_combined = sqrt(u_therm**2 + U_REPEATABILITY**2 + U_STANDARD**2)
    expanded = COVERAGE_FACTOR * u_combined
    low, high = corrected - expanded, corrected + expanded
    if LOWER_LIMIT <= low and high <= UPPER_LIMIT:
        verdict = "conforme"
    elif high < LOWER_LIMIT or low > UPPER_LIMIT:
        verdict = "non conforme"
    else:
        verdict = "indécidable"
    interval = f"de {low:.2f} à {high:.2f}"
    print(f"{corrected:.2f} ± {expanded:.2f} µm : {interval}, {verdict}")


decide(-22.5, 23, 2, 0.5)       # workshop, corrected
decide(-22.5, 20, 2, 0.5)       # workshop, correction forgotten
decide(-23.6, 20, 0.2, 0.1)     # metrology room
```

![Décision de conformité de l'arbre Ø 50 g6, écarts de − 25 à − 9 µm : dans l'atelier, mesure corrigée − 23,55 µm, U ≈ 1,52 µm, intervalle de ≈ − 25,07 à ≈ − 22,03 µm à cheval sur la limite ; sans correction, − 22,5 µm, intervalle de ≈ − 24,02 à ≈ − 20,98 µm, conformité prouvée à tort ; en salle, − 23,6 µm, U ≈ 1,28 µm, intervalle de ≈ − 24,88 à ≈ − 22,32 µm, conformité prouvée](img/inc-graphe-ex3.svg)

**Sur le graphe.**

- **La bande verte.** La tolérance g6, de − 25 à − 9 µm.
- **L'intervalle orange.** La mesure corrigée de l'atelier déborde de la bande à gauche : la décision est impossible.
- **L'intervalle rouge.** Sans correction, l'intervalle paraît dans la bande : c'est une fausse conformité.
- **L'intervalle bleu.** En salle, l'incertitude plus petite et la mesure sans correction tiennent dans la bande.
- **Interprétation.** Près d'une limite, la température décide : corriger évite une erreur, la salle de métrologie permet de conclure.

## Exercice 7 — Accepter ou refuser un arbre Ø 80 g5 (exercice pivot : la correction change le verdict)

**Difficulté : 5/5**

**Énoncé.** Un arbre en acier, $\alpha_p = 12 \times 10^{-6}$ par °C, doit mesurer Ø 80 g5 : écarts de − 23 µm à − 10 µm. On le contrôle au comparateur, réglé sur un étalon en carbure de 80 mm, $\alpha_e = 5 \times 10^{-6}$ par °C, d'incertitude-type 0,3 µm. L'atelier est à 24 °C ± 1 °C, et l'écart pièce-étalon $\delta$ est connu à ± 0,3 °C. Cinq lectures successives donnent, en µm : − 9,0 ; − 8,6 ; − 8,8 ; − 9,2 ; − 8,4. On prend $k = 2$ et on suit la règle de décision de l'ISO 14253-1 : on accepte la pièce seulement si tout l'intervalle $[x - U \, ; x + U]$ est dans la tolérance.

![Exercice 7 : contrôle de l'arbre Ø 80 g5 en acier au comparateur, réglé sur un étalon en carbure de 80 mm ; atelier à 24 °C ± 1 °C ; cinq lectures entre − 9,2 et − 8,4 µm](img/inc-arbre-g5.svg)

**Rappel.** [Échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : la moyenne de $n$ valeurs indépendantes varie $\sqrt{n}$ fois moins qu'une valeur seule ; l'incertitude-type de la moyenne vaut $s / \sqrt{n}$, où $s$ est l'écart type estimé avec $n - 1$.

**Rappel.** [Cotes limites et tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md) : la cote est conforme si elle est comprise entre ses deux écarts, ici − 23 µm et − 10 µm.

1. Calculer la moyenne des lectures, leur écart type $s$, puis $u_{\text{rép}} = s / \sqrt{5}$.
2. Calculer la correction thermique et la mesure corrigée.
3. Calculer $u_c$ et $U$.
4. Conclure avec et sans la correction.

**Solution**

1. **Répétabilité.** Moyenne − 8,8 µm ; $s = \sqrt{0{,}4 / 4} \approx 0{,}316$ µm ; $u_{\text{rép}} \approx 0{,}141$ µm.
2. **Correction.** $L \, \Delta\alpha = 80\,000 \times 7 \times 10^{-6} = 0{,}56$ µm/°C ; correction $0{,}56 \times 4 = 2{,}24$ µm ; mesure corrigée $- 8{,}8 - 2{,}24 = - 11{,}04$ µm.
3. **Budget.** Température : $0{,}56 \times 0{,}577 \approx 0{,}323$ µm ; écart pièce-étalon : $0{,}4 \times 0{,}173 \approx 0{,}069$ µm ; $u_c = \sqrt{0{,}323^2 + 0{,}069^2 + 0{,}141^2 + 0{,}3^2} \approx 0{,}468$ µm et $U \approx 0{,}94$ µm.
4. **Verdict.** Corrigé : $[- 11{,}98 \, ; - 10{,}10]$ µm, entièrement dans $[- 23 \, ; - 10]$ : la pièce est conforme. Sans correction : $[- 9{,}74 \, ; - 7{,}86]$ µm, entièrement au-dessus de − 10 µm : on la refuserait à tort.

**Décision : accepter l'arbre ; mesure corrigée − 11,04 µm ± 0,94 µm, dans la tolérance g5.**

::: demonstration

**Données.** $L = 80\,000$ µm ; $\Delta\alpha = 7 \times 10^{-6}$ par °C ; $\alpha_e = 5 \times 10^{-6}$ par °C ; $\theta = 24$ °C ± 1 °C ; $\delta$ à ± 0,3 °C ; cinq lectures ; $u_{\text{étalon}} = 0{,}3$ µm ; $k = 2$ ; tolérance de − 23 µm à − 10 µm.

**On cherche.** La mesure corrigée, son incertitude élargie, et le verdict de conformité avec et sans correction.

**Raisonnement.** Démonstration directe : on estime la répétabilité par l'écart type de la moyenne, on corrige l'écart thermique, on compose le budget, puis on compare l'intervalle $[x - U \, ; x + U]$ aux limites de la tolérance.

**Étape 1, répétabilité.** La moyenne vaut $- 44 / 5 = - 8{,}8$ µm. Les écarts à la moyenne sont − 0,2 ; 0,2 ; 0 ; − 0,4 ; 0,4, dont les carrés font 0,4 au total :

$$s = \sqrt{\frac{0{,}4}{5 - 1}} \approx 0{,}316 \text{ µm} \qquad u_{\text{rép}} = \frac{s}{\sqrt{5}} \approx 0{,}141 \text{ µm}$$

**Étape 2, correction.** On estime $\delta$ nul et on retire l'écart thermique $L \, \Delta\alpha \, (\theta - 20) = 0{,}56 \times 4 = 2{,}24$ µm. La mesure corrigée vaut $- 11{,}04$ µm.

**Étape 3, budget.** $u_\theta = 1 / \sqrt{3} \approx 0{,}577$ °C et $u_\delta = 0{,}3 / \sqrt{3} \approx 0{,}173$ °C. Avec $L \, \alpha_e = 0{,}4$ µm/°C :

$$u_c = \sqrt{(0{,}56 \times 0{,}577)^2 + (0{,}4 \times 0{,}173)^2 + 0{,}141^2 + 0{,}3^2} \approx 0{,}468 \text{ µm}$$

Puis $U = 2 \, u_c \approx 0{,}94$ µm.

**Étape 4, verdict.** Corrigé, l'intervalle va de $- 11{,}04 - 0{,}94 \approx - 11{,}98$ à $- 11{,}04 + 0{,}94 \approx - 10{,}10$ µm : ses deux bornes sont entre − 23 et − 10 µm. Sans correction, il irait de ≈ − 9,74 à ≈ − 7,86 µm, au-dessus de − 10 µm.

**Conclusion.** L'arbre est conforme, avec une marge de 0,10 µm seulement ; oublier la correction de 2,24 µm aurait fait refuser une bonne pièce.

:::

```python run
from math import sqrt
from statistics import mean, stdev

LENGTH_UM = 80_000
DELTA_ALPHA = 7e-6
ALPHA_GAUGE = 5e-6
TEMPERATURE_C = 24
HALF_THETA_C = 1
HALF_DELTA_C = 0.3
U_GAUGE = 0.3
K = 2
READINGS_UM = (-9.0, -8.6, -8.8, -9.2, -8.4)
TOLERANCE_UM = (-23, -10)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def verdict(low, high):
    lower_limit, upper_limit = TOLERANCE_UM
    if lower_limit <= low and high <= upper_limit:
        return "conforme"
    if high < lower_limit or low > upper_limit:
        return "non conforme"
    return "indécidable"


average = mean(READINGS_UM)
u_repeat = stdev(READINGS_UM) / sqrt(len(READINGS_UM))
correction = LENGTH_UM * DELTA_ALPHA * (TEMPERATURE_C - 20)
corrected = average - correction
c_theta = LENGTH_UM * DELTA_ALPHA * HALF_THETA_C / sqrt(3)
c_delta = LENGTH_UM * ALPHA_GAUGE * HALF_DELTA_C / sqrt(3)
u_c = sqrt(c_theta ** 2 + c_delta ** 2 + u_repeat ** 2 + U_GAUGE ** 2)
expanded = K * u_c
print(f"moyenne {fr(average)} µm ; s = {fr(stdev(READINGS_UM), 3)} µm ; u_rép = {fr(u_repeat, 3)} µm")
print(f"correction {fr(correction)} µm ; mesure corrigée {fr(corrected)} µm")
print(f"u_c = {fr(u_c, 3)} µm ; U = {fr(expanded)} µm")
for label, value in (("corrigé", corrected), ("sans correction", average)):
    low, high = value - expanded, value + expanded
    print(f"{label} : [{fr(low)} ; {fr(high)}] µm -> {verdict(low, high)}")
```

![Exercice 7 : tolérance g5 de l'arbre Ø 80, de − 23 µm à − 10 µm ; intervalle corrigé de − 11,98 à − 10,10 µm, dans la tolérance ; intervalle sans correction de − 9,74 à − 7,86 µm, au-dessus de la limite − 10 µm ; correction 2,24 µm](img/inc-arbre-g5-graphe.svg)

**Sur le graphe.**

- **La bande verte.** C'est la tolérance g5, de − 23 µm à − 10 µm.
- **L'intervalle rouge.** Sans correction, toute la mesure tombe au-dessus de − 10 µm : refus.
- **Interprétation.** L'intervalle bleu, corrigé de 2,24 µm, rentre entièrement dans la bande : la correction thermique change le verdict.

# Ce qu'il faut retenir

- Les cotes se définissent à 20 °C ; en comparaison, seules comptent la différence de matériaux et la différence de températures.
  - $\boldsymbol{\Delta L = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta}$
- Une grandeur connue seulement entre deux bornes suit la loi rectangulaire.
  - $\boldsymbol{u = \dfrac{a}{\sqrt{3}}}$
- On corrige l'écart connu, puis on compte l'incertitude qui reste.
  - $\boldsymbol{u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}}$
- Une pièce n'est conforme que si tout l'intervalle de mesure tient dans la tolérance.
  - $\boldsymbol{U = 2 \, u_c}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Corriger une lecture faite hors de 20 °C | $\Delta L = L \Delta\alpha (\theta - 20)$ | Exemple travaillé |
| Transformer une borne en incertitude-type | $u = a / \sqrt{3}$ | Les formules |
| Corriger une lecture et chiffrer l'incertitude de température | $L \Delta\alpha (\theta - 20)$, $u = a / \sqrt{3}$ | Exercice 1 |
| Choisir un étalon | même matériau que la pièce, $\Delta\alpha = 0$ | Exercice 2 |
| Savoir quand mesurer une pièce chaude | $t = \tau \ln(\Delta\theta_0 / \Delta\theta)$ | Exercice 3 |
| Trouver la source qui domine un budget | comparer les contributions $c_i \, u_i$ | Exercice 4 |
| Choisir entre attendre et corriger | $u = L \alpha \, a_\delta / \sqrt{3}$ | Exercice 5 |
| Décider de la conformité | intervalle $x \pm U$ dans la tolérance | Exercices 6 et 7 |
| Estimer la répétabilité | $u_{\text{rép}} = s / \sqrt{n}$ | Exercice 7 |

# Ressources et liens

- [Vidéos : température de référence 20 °C en métrologie (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+temp%C3%A9rature+de+r%C3%A9f%C3%A9rence+20+%C2%B0C+dilatation)
- [Vidéos : incertitude de type B, loi rectangulaire (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+B+loi+rectangulaire+racine+de+3)
- [Vidéos : budget d'incertitude GUM (YouTube)](https://www.youtube.com/results?search_query=budget+incertitude+GUM+m%C3%A9trologie)
- [Vidéos : déclaration de conformité ISO 14253-1 (YouTube)](https://www.youtube.com/results?search_query=ISO+14253-1+conformit%C3%A9+incertitude+de+mesure)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
