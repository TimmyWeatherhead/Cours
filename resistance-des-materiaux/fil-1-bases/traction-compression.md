---
id: Timmy-RDM-BAS-TCOM-001
titre: Traction et compression : dimensionner une pièce tendue
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, traction, compression, contrainte normale, allongement, condition de résistance, raideur]
ordre: 4
resume: Une pièce dont le torseur de cohésion se réduit à l'effort normal N est tendue ou comprimée. La contrainte σ = N/S est uniforme loin des charges, l'allongement vaut ΔL = N L/(E S) et la barre se comporte comme un ressort de raideur E S/L. On choisit la section pour que σ reste sous Rpe = Re/s et que l'allongement reste acceptable.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [torseur de cohésion](torseur-cohesion.md), [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md) · outil maths : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) (isoler $S$ ou $d$), [trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (tirant incliné) · **Sert à** : [cisaillement](cisaillement.md), treillis et flambement (fil 4), flexion et traction (fil 3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (traction et compression : contrainte normale, loi de Hooke, conditions de résistance et de rigidité) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Une pièce tirée ou poussée dans son axe

Au bout de la flèche de la potence d'atelier, une tige d'acier porte le palan et sa charge de 500 kg. Cette tige est tirée vers le bas par la charge et vers le haut par la flèche : les deux forces sont sur son axe.

On coupe la tige par la pensée et on écrit le [torseur de cohésion](torseur-cohesion.md) en $G$. Il ne reste qu'une composante : l'**effort normal** $N$, porté par $\vec{x}$. Toutes les autres ($T_y$, $T_z$, $M_t$, $M_{fy}$, $M_{fz}$) sont nulles.

On dit alors que la pièce est sollicitée en **traction** si $N > 0$ (elle s'allonge) et en **compression** si $N < 0$ (elle se raccourcit).

::: facile
La tige est tirée dans son axe.
On la coupe par la pensée.
Il ne reste qu'une force intérieure : l'**effort normal** N.
N > 0 : la pièce est tendue (**traction**).
N < 0 : la pièce est écrasée (**compression**).
:::

## La contrainte est la même partout dans la section

L'effort normal $N$ se répartit sur toute la section droite, d'aire $S$. Chaque millimètre carré en porte la même part : c'est la **contrainte normale** $\sigma$, en MPa (N/mm²).

Cette répartition uniforme n'est vraie que **loin des points d'application des charges**. Près d'une chape, d'un filetage ou d'un trou, la contrainte se concentre. C'est le **principe de Saint-Venant**, vu avec les [hypothèses du modèle poutre](hypotheses-modele-poutre.md) : à une distance de l'ordre de la plus grande dimension de la section, l'effet local a disparu.

::: facile
L'effort N se partage sur toute la section.
Chaque mm² porte la même part.
Cette part s'appelle la **contrainte** σ.
Elle se mesure en MPa, c'est-à-dire en N/mm².
Près des charges, c'est moins régulier.
:::

## La barre s'allonge comme un ressort

Dans le domaine élastique, l'[essai de traction](contrainte-deformation-essai-traction.md) a montré que la contrainte est proportionnelle à la déformation : c'est la **loi de Hooke**, $\sigma = E\,\varepsilon$.

Une barre tendue s'allonge donc d'une longueur proportionnelle à l'effort, comme un ressort. Sa **raideur** dépend du matériau ($E$), de la section ($S$) et de la longueur ($L$).

::: facile
La barre s'allonge un peu sous l'effort.
Effort 2 fois plus grand : allongement 2 fois plus grand.
La barre se comporte comme un **ressort**.
Une barre épaisse et courte est raide.
:::

## Dimensionner : assez solide et assez raide

Dimensionner une pièce tendue, c'est choisir sa section. Deux conditions la fixent :

- la **condition de résistance** : la contrainte reste sous la **résistance pratique** $R_{pe} = R_e / s$ ;
- la **condition de rigidité** : l'allongement reste sous une valeur admise par le fonctionnement.

On garde la plus grande des deux sections minimales, puis on arrondit à une dimension du commerce.

```mermaid
flowchart TB
    A["Charges sur<br/>l'axe de la pièce"] --> B["Torseur de cohésion<br/>réduit à N"]
    B --> C["Contrainte<br/>σ = N / S"]
    B --> D["Allongement<br/>ΔL = N L / (E S)"]
    C --> E["Résistance :<br/>σ ≤ Rpe"]
    D --> F["Rigidité :<br/>ΔL ≤ ΔL lim"]
    E --> G["Section<br/>minimale"]
    F --> G
```

> **À retenir** : en traction ou en compression, tout part de l'effort normal $N$. On en tire la contrainte $\sigma = N/S$, qu'on compare à $R_{pe}$, et l'allongement $\Delta L = NL/(ES)$, qu'on compare à la valeur admise.

::: facile
On choisit la section de la pièce.
La contrainte doit rester sous Rpe.
L'allongement doit rester petit.
On prend la section la plus grande des 2.
:::

# Les formules

## La contrainte normale

Loin des charges, la contrainte est uniforme dans la section :

$$\sigma = \frac{N}{S}$$

**Ce que cela représente.**

- **Données.** La tige du palan, de diamètre $d = 10$ mm, transmet $N = F = 4\,905$ N.
- **Méthode.** Aire de la section, puis contrainte :

  $$S = \frac{\pi d^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

- **Résultat.** $\sigma = N/S = 4\,905 / 78{,}54 \approx 62{,}5$ MPa.
- **Interprétation.** Chaque millimètre carré de la tige porte environ 62,5 N, sauf près des extrémités.

![Une tige de 400 mm, de section 78,54 mm² (d = 10 mm), tirée par deux forces de 4 905 N ; zones perturbées près des extrémités ; sur la partie I isolée, la contrainte est uniforme, σ = N / S = 62,5 MPa](img/tra-barre.svg)

## La loi de Hooke et l'allongement

La déformation est l'allongement relatif, et la loi de Hooke la relie à la contrainte :

$$\varepsilon = \frac{\Delta L}{L} \qquad \sigma = E\,\varepsilon$$

On en déduit l'allongement d'une barre de section constante, de longueur $L$, soumise à un effort normal constant :

$$\Delta L = \frac{N L}{E S}$$

::: demonstration

**Données.** Une barre de longueur $L$, de section constante $S$, en matériau de module d'Young $E$, soumise à un effort normal constant $N$, dans le domaine élastique.

**On cherche.** L'allongement $\Delta L$ en fonction de $N$, $L$, $E$ et $S$.

**Raisonnement.** Démonstration directe : on écrit la contrainte, puis la loi de Hooke, puis la définition de la déformation.

**Étape 1, la contrainte.** Loin des charges, la contrainte est uniforme :

$$\sigma = \frac{N}{S}$$

**Étape 2, la loi de Hooke et la définition de la déformation.**

:::: calcul De σ = E ε à l'allongement
- [3] Dans le domaine élastique, la loi de Hooke s'écrit $\sigma = E\,\varepsilon$.
- [4] On divise les deux membres par $E$, qui est non nul :

  $$\varepsilon = \frac{\sigma}{E}$$

- [3] On remplace $\sigma$ par l'expression de l'étape 1 :

  $$\varepsilon = \frac{N}{E S}$$

- [3] Par définition, la déformation est l'allongement relatif : $\varepsilon = \Delta L / L$.
- [4] On multiplie les deux membres par $L$, qui est positif :

  $$\Delta L = \varepsilon\,L$$

- [1] On remplace $\varepsilon$ par son expression :

  $$\Delta L = \frac{N L}{E S}$$

::::

**Conclusion.** Une barre de section constante, sous un effort normal constant, s'allonge de $\Delta L = NL/(ES)$, en mm si $N$ est en N, $L$ en mm, $E$ en MPa et $S$ en mm².

:::

**Ce que cela représente.**

- **Données.** Tige du palan : $N = 4\,905$ N, $L = 400$ mm, $E = 210\,000$ MPa, $S = 78{,}54$ mm².
- **Méthode.** On applique la formule, toutes les longueurs en mm :

  $$\Delta L = \frac{N L}{E S} = \frac{4\,905 \times 400}{210\,000 \times 78{,}54} \approx 0{,}119 \text{ mm}$$

- **Résultat.** $\Delta L \approx 0{,}119$ mm, soit $\varepsilon = \Delta L / L \approx 0{,}000\,30$.
- **Interprétation.** L'allongement est invisible à l'œil : 0,03 % de la longueur.

## La raideur : la barre est un ressort

L'allongement est proportionnel à l'effort : $N = k\,\Delta L$, avec la **raideur**

$$k = \frac{E S}{L}$$

**Ce que cela représente.**

- **Données.** Tige du palan : $E = 210\,000$ MPa, $S = 78{,}54$ mm², $L = 400$ mm.
- **Méthode.** On applique la formule, en N/mm :

  $$k = \frac{E S}{L} = \frac{210\,000 \times 78{,}54}{400} \approx 41\,233 \text{ N/mm}$$

- **Résultat.** $k \approx 41\,233$ N/mm : il faut environ 41 kN pour allonger la tige de 1 mm.
- **Interprétation.** Doubler la longueur divise la raideur par 2 ; doubler la section la multiplie par 2.

![La force F en fonction de l'allongement ΔL de la tige (acier, d = 10 mm, L = 400 mm) : une droite de pente k ≈ 41 233 N/mm ; 4 905 N pour 0,119 mm ; à la limite pratique Rpe × S = 6 152 N, 0,149 mm](img/tra-ressort.svg)

## La condition de résistance et le dimensionnement

La contrainte, en valeur absolue, ne doit pas dépasser la résistance pratique :

$$|\sigma| = \frac{|N|}{S} \leq R_{pe} = \frac{R_e}{s}$$

On en tire la section minimale :

:::: calcul Isoler S dans la condition de résistance
- [3] On part de la condition de résistance :

  $$\frac{|N|}{S} \leq R_{pe}$$

- [4] On multiplie les deux membres par $S$, qui est positif : le sens de l'inégalité ne change pas.

  $$|N| \leq R_{pe}\,S$$

- [4] On divise les deux membres par $R_{pe}$, qui est positif : le sens ne change pas.
- [1] Résultat :

  $$S \geq S_{\min} = \frac{|N|}{R_{pe}}$$

::::

**Ce que cela représente.**

- **Données.** Acier S235 : $R_e = 235$ MPa. Appareil de levage : on choisit $s = 3$. Effort $N = 4\,905$ N.
- **Méthode.** Résistance pratique, puis section minimale :

  $$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}3 \text{ MPa} \qquad S_{\min} = \frac{|N|}{R_{pe}} = \frac{4\,905}{78{,}33} \approx 62{,}6 \text{ mm}^2$$

- **Résultat.** La tige doit avoir au moins $S_{\min} \approx 62{,}6$ mm² de section.
- **Interprétation.** Le coefficient $s = 3$ couvre les chocs au levage, les défauts du matériau et les incertitudes du modèle.

## La condition de rigidité

Quand le fonctionnement impose un allongement maximal $\Delta L_{\lim}$ :

$$\Delta L = \frac{N L}{E S} \leq \Delta L_{\lim}$$

On isole $S$ comme pour la résistance :

:::: calcul Isoler S dans la condition de rigidité
- [3] On part de la condition de rigidité, avec $N > 0$ :

  $$\frac{N L}{E S} \leq \Delta L_{\lim}$$

- [4] On multiplie les deux membres par $S$, qui est positif : le sens de l'inégalité ne change pas.

  $$N L \leq E S\,\Delta L_{\lim}$$

- [4] On divise les deux membres par $E\,\Delta L_{\lim}$, qui est positif : le sens ne change pas.
- [1] Résultat :

  $$S \geq \frac{N L}{E\,\Delta L_{\lim}}$$

::::

**Ce que cela représente.**

- **Données.** On admet $\Delta L_{\lim} = 0{,}2$ mm pour la tige : $N = 4\,905$ N, $L = 400$ mm, $E = 210\,000$ MPa.
- **Méthode.** On applique la formule :

  $$S \geq \frac{N L}{E\,\Delta L_{\lim}} = \frac{4\,905 \times 400}{210\,000 \times 0{,}2} \approx 46{,}7 \text{ mm}^2$$

- **Résultat.** La rigidité demande 46,7 mm², la résistance 62,6 mm² : on retient $S \geq 62{,}6$ mm².
- **Interprétation.** Pour une tige courte en acier, c'est souvent la résistance qui dimensionne.

## Les barres en série

Une barre faite de tronçons de sections, de longueurs ou de matériaux différents s'allonge de la somme des allongements des tronçons :

$$\Delta L = \sum_i \frac{N_i L_i}{E_i S_i}$$

**Ce que cela représente.**

- **Données.** Une tige de 400 mm : 300 mm de diamètre 10 mm ($S_1 = 78{,}54$ mm²), puis 100 mm de diamètre 12 mm ($S_2 = 113{,}1$ mm²), sous $N = 4\,905$ N.
- **Méthode.** On additionne les deux tronçons :

  $$\Delta L = \frac{N L_1}{E S_1} + \frac{N L_2}{E S_2} = \frac{4\,905 \times 300}{210\,000 \times 78{,}54} + \frac{4\,905 \times 100}{210\,000 \times 113{,}1} \approx 0{,}089 + 0{,}021$$

- **Résultat.** $\Delta L \approx 0{,}110$ mm ; la contrainte maximale est dans le tronçon le plus fin.
- **Interprétation.** Comme des ressorts en série : chaque tronçon porte le même effort et ajoute son allongement.

## La compression

Pour une pièce **courte et massive**, les mêmes formules s'appliquent avec $N < 0$ : la contrainte est négative et la pièce se raccourcit ($\Delta L < 0$). La condition de résistance porte sur $|\sigma|$.

Pour une pièce **élancée** (longue et fine), la ruine arrive bien avant : elle fléchit brusquement sur le côté. C'est le **flambement**, étudié au fil 4.

**Ce que cela représente.**

- **Données.** Une cale cylindrique en S235, de diamètre 30 mm et de hauteur 50 mm, porte 20 kN : $N = -20\,000$ N, $S = \pi \times 30^2 / 4 \approx 706{,}9$ mm², $R_{pe} \approx 78{,}3$ MPa ($s = 3$).
- **Méthode.** On applique les mêmes formules avec le signe de $N$ :

  $$\sigma = \frac{N}{S} = \frac{-20\,000}{706{,}9} \approx -28{,}3 \text{ MPa} \qquad \Delta L = \frac{N L}{E S} = \frac{-20\,000 \times 50}{210\,000 \times 706{,}9} \approx -0{,}0067 \text{ mm}$$

- **Résultat.** $|\sigma| \approx 28{,}3$ MPa $\leq 78{,}3$ MPa : la cale tient, et se raccourcit de 0,0067 mm.
- **Interprétation.** Hauteur 50 mm pour 30 mm de diamètre : la cale est courte, le flambement n'est pas à craindre.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $N$ | effort normal (N), positif en traction | 4 905 N dans la tige du palan |
| $S$ | aire de la section droite (mm²) | 78,54 mm² pour un rond de 10 mm |
| $\sigma = N/S$ | contrainte normale (MPa) | 62,5 MPa dans la tige |
| $E$ | module d'Young (MPa) | 210 000 MPa pour l'acier |
| $\Delta L = NL/(ES)$ | allongement (mm) | 0,119 mm pour la tige de 400 mm |
| $k = ES/L$ | raideur (N/mm) | 41 233 N/mm pour la tige |
| $R_{pe} = R_e/s$ | résistance pratique (MPa) | 235 / 3 ≈ 78,3 MPa |
| $S_{\min} = \lvert N \rvert / R_{pe}$ | section minimale (mm²) | 62,6 mm² pour la tige |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torseur de cohésion"] --> T["Traction et<br/>compression"]
    B["Contrainte, déformation,<br/>essai de traction"] --> T
    T --> C["Cisaillement"]
    T --> D["Treillis et<br/>flambement (fil 4)"]
    T --> E["Flexion et<br/>traction (fil 3)"]
```

Ce cours est la **première sollicitation simple** du fil 1. Il utilise directement les deux cours qui le précèdent :

- le [torseur de cohésion](torseur-cohesion.md) donne l'effort normal $N$ dans chaque section ;
- l'[essai de traction](contrainte-deformation-essai-traction.md) donne $E$ pour l'allongement et $R_e$ pour la condition de résistance.

La même démarche (effort intérieur, contrainte, comparaison à une résistance pratique) sert ensuite au [cisaillement](cisaillement.md), avec $\tau$ à la place de $\sigma$.

Au fil 4, les barres d'un treillis sont toutes en traction ou en compression, et les barres comprimées élancées se vérifient au flambement. Au fil 3, on ajoute la contrainte de traction à celle de flexion.

# Exemple travaillé

**La tige de suspension du palan est un rond plein en acier S235, de longueur 400 mm. Elle porte la charge maximale, $F = 4\,905$ N. Avec un coefficient de sécurité $s = 3$, choisir son diamètre, puis calculer sa contrainte et son allongement.**

![La potence d'atelier avec sa flèche de 2 m ; au bout, la tige de suspension porte le palan et la charge de 500 kg, F = 4 905 N ; à droite, la tige isolée de 400 mm, de diamètre d à choisir, tirée par F à chaque bout, N = 4 905 N](img/tra-palan.svg)

**Étape 1, l'effort normal.** On isole la tige : elle est tirée par la charge vers le bas et retenue par la flèche vers le haut. On coupe en une section courante ; la partie basse porte la charge, donc $N = F = 4\,905$ N. Comme $N > 0$, la tige travaille en traction.

**Étape 2, la résistance pratique.** Pour un appareil de levage, on choisit $s = 3$ :

$$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}3 \text{ MPa}$$

**Étape 3, la section minimale.** La condition de résistance donne :

$$S_{\min} = \frac{N}{R_{pe}} = \frac{4\,905}{78{,}33} \approx 62{,}6 \text{ mm}^2$$

**Étape 4, le diamètre minimal.** Pour un rond plein, $S = \pi d^2 / 4$. On isole $d$ :

:::: calcul Diamètre minimal d'un rond plein
- [3] On écrit que l'aire du rond vaut la section minimale :

  $$\frac{\pi d_{\min}^2}{4} = S_{\min}$$

- [4] On multiplie les deux membres par 4, puis on divise par $\pi$ :

  $$d_{\min}^2 = \frac{4 S_{\min}}{\pi}$$

- [4] Un diamètre est positif : on prend la racine carrée positive.

  $$d_{\min} = \sqrt{\frac{4 S_{\min}}{\pi}}$$

- [1] Application numérique :

  $$d_{\min} = \sqrt{\frac{4 \times 62{,}6}{\pi}} \approx 8{,}93 \text{ mm}$$

::::

**Étape 5, le choix.** On prend le diamètre du commerce juste au-dessus : $d = 10$ mm, soit $S \approx 78{,}54$ mm².

**Étape 6, la vérification.** Contrainte réelle, puis allongement :

$$\sigma = \frac{N}{S} = \frac{4\,905}{78{,}54} \approx 62{,}5 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

On applique la formule de l'allongement :

$$\Delta L = \frac{F L}{E S} = \frac{4\,905 \times 400}{210\,000 \times 78{,}54} \approx 0{,}119 \text{ mm}$$

![La contrainte σ = 4F / (π d²) en fonction du diamètre d, de 6 à 16 mm, pour F = 4 905 N ; la droite Rpe = 78,3 MPa coupe la courbe en d min ≈ 8,93 mm ; pour d = 10 mm, σ ≈ 62,5 MPa](img/tra-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\sigma = 4F/(\pi d^2)$ baisse vite quand $d$ augmente : la section croît comme $d^2$.
- **Droite rouge.** C'est $R_{pe} = 78{,}3$ MPa ; elle coupe la courbe en $d_{\min} \approx 8{,}93$ mm.
- **Zone rouge.** À gauche de $d_{\min}$, la tige est trop fine.
- **Point orange.** Avec $d = 10$ mm, $\sigma \approx 62{,}5$ MPa, sous la limite.
- **Interprétation.** Passer de 8,93 à 10 mm met la contrainte environ 20 % sous $R_{pe}$ : $(78{,}3 - 62{,}5)/78{,}3 \approx 0{,}20$.

# Pièges classiques

> **Piège classique** : mélanger les unités. Avec $N$ en N et $S$ en mm², $\sigma$ sort en MPa ; mais $L$ doit alors être en mm. Écrire $L = 0{,}4$ (en m) dans $\Delta L = NL/(ES)$ donne un allongement 1 000 fois trop petit. On convertit tout en N, mm, MPa avant de calculer.

> **Piège n°2** : comparer $\sigma$ à $R_e$ au lieu de $R_{pe}$, ou calculer la section avec le rayon à la place du diamètre. La condition est $|\sigma| \leq R_e / s$, et $S = \pi d^2 / 4 = \pi r^2$ : écrire $\pi d^2$ multiplie la section par 4.

> **Piège n°3** : dimensionner une pièce comprimée élancée avec $|\sigma| \leq R_{pe}$ seulement. Une biellette longue et fine flambe bien avant d'atteindre $R_{pe}$. La condition de résistance ne suffit que pour une pièce courte ; sinon, on vérifie le flambement (fil 4).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une barre étagée en série

Une barre en acier S235 ($E = 210\,000$ MPa) est encastrée en $A$. Le tronçon $AB$ mesure 300 mm, de diamètre 20 mm ; le tronçon $BC$ mesure 200 mm, de diamètre 12 mm. Un collier serré sur la barre en $B$ la tire avec 6 kN, et la charge tire l'extrémité $C$ avec 8 kN, toutes deux selon $+\vec{x}$.

1. Donner l'effort normal $N(x)$ le long de la barre.
2. Calculer la contrainte dans chaque tronçon et vérifier la résistance avec $s = 3$.
3. Calculer l'allongement total de la barre.

**Solution**

1. **Effort normal.** On coupe en une abscisse $x$ et on garde la partie droite (II). Sur $BC$, elle ne porte que 8 kN : $N = 8$ kN. Sur $AB$, elle porte les deux efforts : $N = 14$ kN.
2. **Contraintes.** $S_{AB} \approx 314{,}2$ mm² et $S_{BC} \approx 113{,}1$ mm², d'où $\sigma_{AB} \approx 44{,}6$ MPa et $\sigma_{BC} \approx 70{,}7$ MPa. Les deux restent sous $R_{pe} \approx 78{,}3$ MPa.
3. **Allongement.** $\Delta L \approx 0{,}064 + 0{,}067 \approx 0{,}131$ mm.

::: demonstration

**Données.** $E = 210\,000$ MPa ; $AB$ : $L_1 = 300$ mm, $d_1 = 20$ mm ; $BC$ : $L_2 = 200$ mm, $d_2 = 12$ mm ; 6 000 N en $B$, 8 000 N en $C$ ; $R_{pe} = 235 / 3$ MPa.

**On cherche.** $N(x)$, $\sigma$ dans chaque tronçon, l'allongement total $\Delta L$.

**Raisonnement.** Démonstration directe : l'effort normal par la coupure, puis la contrainte et l'allongement tronçon par tronçon, additionnés comme des ressorts en série.

**Étape 1, l'effort normal $N(x)$.** Le torseur de cohésion vaut les actions extérieures sur la partie droite II :

:::: calcul Effort normal N(x) dans la barre étagée
- [3] Pour $300 < x < 500$, la partie II ne contient que l'extrémité $C$, tirée de 8 000 N selon $+\vec{x}$.
- [4] La résultante de II sur I est portée par $\vec{x}$, sans moment : seul $N$ est non nul, et il vaut la composante selon $\vec{x}$ :

  $$N(x) = 8\,000 \text{ N}$$

- [3] Pour $0 < x < 300$, la partie II contient le collier $B$ et l'extrémité $C$.
- [4] On additionne les deux composantes selon $\vec{x}$ :

  $$N(x) = 6\,000 + 8\,000 = 14\,000 \text{ N}$$

- [4] Les deux valeurs sont positives : toute la barre est en traction.
- [1] Résultat :

  $$N(x) = 14\,000 \text{ N sur } AB \qquad N(x) = 8\,000 \text{ N sur } BC$$

::::

**Étape 2, les sections.** On applique $S = \pi d^2 / 4$ :

$$S_1 = \frac{\pi \times 20^2}{4} \approx 314{,}16 \text{ mm}^2 \qquad S_2 = \frac{\pi \times 12^2}{4} \approx 113{,}10 \text{ mm}^2$$

**Étape 3, les contraintes.** On applique $\sigma = N/S$ dans chaque tronçon :

$$\sigma_{AB} = \frac{14\,000}{314{,}16} \approx 44{,}6 \text{ MPa} \qquad \sigma_{BC} = \frac{8\,000}{113{,}10} \approx 70{,}7 \text{ MPa}$$

Or $R_{pe} = 235 / 3 \approx 78{,}3$ MPa, donc les deux contraintes vérifient la condition de résistance.

**Étape 4, l'allongement de chaque tronçon.** On applique $\Delta L_i = N_i L_i / (E S_i)$ :

$$\Delta L_1 = \frac{14\,000 \times 300}{210\,000 \times 314{,}16} \approx 0{,}0637 \text{ mm}$$

Puis pour le tronçon fin :

$$\Delta L_2 = \frac{8\,000 \times 200}{210\,000 \times 113{,}10} \approx 0{,}0674 \text{ mm}$$

**Étape 5, l'allongement total.** Les tronçons sont en série, on additionne :

$$\Delta L = \Delta L_1 + \Delta L_2 \approx 0{,}0637 + 0{,}0674 \approx 0{,}131 \text{ mm}$$

**Conclusion.** $N = 14$ kN sur $AB$ et 8 kN sur $BC$ ; $\sigma_{AB} \approx 44{,}6$ MPa et $\sigma_{BC} \approx 70{,}7$ MPa, sous $R_{pe} \approx 78{,}3$ MPa ; allongement total $\Delta L \approx 0{,}131$ mm.

:::

```python run
import math
E, Rpe = 210000, 235 / 3
segments = [("AB", 14000, 300, 20), ("BC", 8000, 200, 12)]
total = 0
for name, N, L, d in segments:
    S = math.pi * d**2 / 4
    dL = N * L / (E * S)
    total += dL
    print(f"{name} : S = {S:.2f} mm², sigma = {N / S:.1f} MPa (Rpe = {Rpe:.1f}), dL = {dL:.4f} mm")
print(f"allongement total : {total:.3f} mm")
```

![Barre étagée encastrée en A : AB de 300 mm (d = 20 mm), BC de 200 mm (d = 12 mm), 6 kN en B et 8 kN en C ; N(x) vaut 14 kN sur AB et 8 kN sur BC ; σ(x) vaut 44,6 MPa sur AB et 70,7 MPa sur BC, sous Rpe = 78,3 MPa](img/tra-graphe-ex1.svg)

**Sur le graphe.**

- **Barre.** Les deux tronçons et les deux efforts, à la même échelle que les graphes.
- **Effort normal.** $N(x)$ saute de 14 à 8 kN en $B$, là où l'effort de 6 kN est appliqué.
- **Contrainte.** $\sigma(x)$ monte de 44,6 à 70,7 MPa : l'effort baisse, mais la section baisse plus vite.
- **Interprétation.** Le tronçon fin est le plus chargé ; c'est lui qu'on vérifie en premier.

## Exercice 2 — Même raideur en acier et en aluminium

On veut remplacer la tige d'acier du palan ($E = 210\,000$ MPa, $d = 10$ mm, $L = 400$ mm) par une tige en alliage d'aluminium ($E = 70\,000$ MPa) de même longueur.

1. Calculer la raideur de la tige d'acier.
2. Calculer l'allongement sous $F = 4\,905$ N d'une tige d'aluminium de même diamètre.
3. Quel diamètre faut-il en aluminium pour retrouver la raideur de l'acier ?

**Solution**

1. **Raideur de l'acier.** $k = ES/L \approx 41\,233$ N/mm.
2. **Aluminium de 10 mm.** $k \approx 13\,744$ N/mm, trois fois moins : $\Delta L \approx 0{,}357$ mm, trois fois plus que les 0,119 mm de l'acier.
3. **Même raideur.** Il faut $E_a S_a = E_s S_s$, soit une section trois fois plus grande : $d_a = 10\sqrt{3} \approx 17{,}32$ mm.

::: demonstration

**Données.** $L = 400$ mm ; acier : $E_s = 210\,000$ MPa, $d_s = 10$ mm ; aluminium : $E_a = 70\,000$ MPa ; $F = 4\,905$ N.

**On cherche.** $k_s$, l'allongement $\Delta L_a$ de l'aluminium de 10 mm, le diamètre $d_a$ de même raideur.

**Raisonnement.** Démonstration directe : la formule de la raideur $k = ES/L$, puis l'égalité des raideurs.

**Étape 1, raideur de l'acier.** La section vaut $S_s = \pi \times 10^2 / 4 \approx 78{,}54$ mm², donc :

$$k_s = \frac{E_s S_s}{L} = \frac{210\,000 \times 78{,}54}{400} \approx 41\,233 \text{ N/mm}$$

**Étape 2, aluminium de 10 mm.** Même section, module trois fois plus petit :

$$k_a = \frac{E_a S_s}{L} = \frac{70\,000 \times 78{,}54}{400} \approx 13\,744 \text{ N/mm}$$

On divise l'effort par la raideur :

$$\Delta L_a = \frac{F}{k_a} = \frac{4\,905}{13\,744} \approx 0{,}357 \text{ mm}$$

**Étape 3, même raideur.** On cherche $S_a$ tel que $k_a = k_s$ :

:::: calcul Diamètre d'aluminium de même raideur
- [3] On écrit l'égalité des raideurs, avec la même longueur $L$ :

  $$\frac{E_a S_a}{L} = \frac{E_s S_s}{L}$$

- [4] On multiplie les deux membres par $L > 0$ :

  $$E_a S_a = E_s S_s$$

- [3] On divise par $E_a > 0$ ; le rapport des modules vaut $210\,000 / 70\,000 = 3$ :

  $$S_a = \frac{E_s}{E_a} S_s = 3 \times 78{,}54 \approx 235{,}6 \text{ mm}^2$$

- [4] On remplace $S = \pi d^2 / 4$ des deux côtés de $S_a = 3\,S_s$ :

  $$\frac{\pi d_a^2}{4} = 3 \times \frac{\pi d_s^2}{4}$$

- [3] On multiplie les deux membres par $4 / \pi$, qui est positif :

  $$d_a^2 = 3\,d_s^2$$

- [4] Un diamètre est positif : on prend la racine carrée positive.
- [1] Résultat :

  $$d_a = \sqrt{3} \times 10 \approx 17{,}32 \text{ mm}$$

::::

**Conclusion.** $k_s \approx 41\,233$ N/mm ; l'aluminium de 10 mm s'allonge de 0,357 mm ; il faut $d_a \approx 17{,}32$ mm (en pratique 18 mm) pour la même raideur.

:::

```python run
import math
L, F = 400, 4905
S = math.pi * 10**2 / 4
k_steel = 210000 * S / L
k_alu = 70000 * S / L
d_alu = math.sqrt(4 * (210000 / 70000) * S / math.pi)
print(f"k acier = {k_steel:.0f} N/mm, dL = {F / k_steel:.3f} mm")
print(f"k alu (d = 10) = {k_alu:.0f} N/mm, dL = {F / k_alu:.3f} mm")
print(f"diamètre alu de même raideur : {d_alu:.2f} mm")
```

![La force F en fonction de l'allongement ΔL pour trois tiges de 400 mm : acier d = 10 mm, aluminium d = 10 mm, aluminium d = 17,32 mm (même droite que l'acier) ; sous F = 4 905 N, 0,119 mm pour l'acier et 0,357 mm pour l'aluminium de 10 mm](img/tra-graphe-ex2.svg)

**Sur le graphe.**

- **Droite bleue.** La tige d'acier : pente 41 233 N/mm, 0,119 mm sous 4 905 N.
- **Droite orange.** L'aluminium de même diamètre : pente trois fois plus faible, 0,357 mm sous la même charge.
- **Pointillés verts.** L'aluminium de 17,32 mm se superpose exactement à l'acier.
- **Interprétation.** Ce qui compte pour la raideur est le produit $E S$, pas le matériau seul.

## Exercice 3 — Le tirant de la potence (exercice pivot : tirant de la potence)

Pour soulager la flèche, on la monte **articulée** sur le poteau en $O$ et on la soutient par un **tirant** $BA$ : un rond plein en S235, articulé à ses deux bouts.

$B$ est sur le poteau, 1 m au-dessus de $O$ ; $A$ est au bout de la flèche, à 2 m de $O$. Le palan charge $A$ de $F = 4\,905$ N. On néglige le poids de la flèche et du tirant.

![Montage de l'exercice pivot : la flèche OA de 2 m, articulée sur le poteau en O ; le tirant BA relie le point B du poteau, 1 m au-dessus de O, au bout A de la flèche ; F = 4 905 N en A ; α est l'angle entre le tirant et la flèche](img/tra-tirant.svg)

1. Le tirant est articulé à ses deux bouts et non chargé entre eux. Quelle est la direction de l'effort qu'il exerce ?
2. Par le PFS appliqué à la flèche, calculer l'effort $T$ dans le tirant.
3. Dimensionner le tirant avec $s = 3$ et choisir un diamètre entier en mm.
4. Calculer son allongement.
5. Comment $T$ varie-t-il avec la hauteur d'attache $h = OB$ ?

**Solution**

1. **Direction.** Un solide soumis à deux forces seulement est en équilibre si elles sont opposées et portées par la droite qui joint leurs points d'application : l'effort du tirant est porté par $BA$. Le tirant est en traction pure.
2. **Effort.** $\tan\alpha = 1/2$, d'où $\sin\alpha = 1/\sqrt{5}$. Le moment en $O$ donne $T = F / \sin\alpha = F\sqrt{5} \approx 10\,968$ N.
3. **Section.** $S \geq 140$ mm², $d \geq 13{,}4$ mm : on prend $d = 14$ mm ($S \approx 153{,}9$ mm², $\sigma \approx 71{,}2$ MPa).
4. **Allongement.** $L = \sqrt{5} \approx 2{,}236$ m, $\Delta L \approx 0{,}76$ mm.
5. **Hauteur.** $T = F\sqrt{h^2 + 4}/h$ baisse quand $h$ augmente et tend vers $F$.

::: demonstration

**Données.** $OA = 2$ m ; $OB = h = 1$ m ; $F = 4\,905$ N en $A$ ; tirant S235 : $R_e = 235$ MPa, $E = 210\,000$ MPa ; $s = 3$.

**On cherche.** L'effort $T$ dans le tirant, son diamètre minimal, son allongement.

**Raisonnement.** Démonstration directe : PFS sur la flèche (moment en $O$), puis condition de résistance et formule de l'allongement pour le tirant.

**Étape 1, l'angle.** Le poteau est vertical et la flèche horizontale : le triangle $OAB$ est rectangle en $O$, donc $\tan\alpha = OB/OA = 1/2$. D'après le théorème de Pythagore, l'hypoténuse vaut :

$$AB = \sqrt{OA^2 + OB^2} = \sqrt{2^2 + 1^2} = \sqrt{5} \approx 2{,}236 \text{ m}$$

On en déduit le sinus :

$$\sin\alpha = \frac{OB}{AB} = \frac{1}{\sqrt{5}}$$

**Étape 2, le PFS sur la flèche.** On isole la flèche $OA$. Elle subit l'action du pivot en $O$, la charge $F$ en $A$ et l'effort $T$ du tirant en $A$, dirigé de $A$ vers $B$. Le pivot a un moment nul en $O$ : on écrit les moments en $O$, positifs dans le sens trigonométrique.

:::: calcul Effort dans le tirant T(h)
- [3] La composante verticale de $T$ en $A$ vaut $T\sin\alpha$, vers le haut, avec un bras de levier de 2 m ; la charge $F$ tire vers le bas avec le même bras de levier.
- [4] La composante horizontale de $T$ passe par $O$ : son moment en $O$ est nul.
- [2] Somme des moments en $O$, en N·m :

  $$2\,T\sin\alpha - 2\,F = 0$$

- [4] On ajoute $2F$ aux deux membres :

  $$2\,T\sin\alpha = 2\,F$$

- [4] On divise les deux membres par $2\sin\alpha$, qui est positif :

  $$T = \frac{F}{\sin\alpha}$$

- [3] Pour une hauteur d'attache $h$ quelconque, $AB = \sqrt{h^2 + 4}$ et $\sin\alpha = h / \sqrt{h^2 + 4}$.
- [4] Diviser par une fraction revient à multiplier par son inverse :

  $$T(h) = F \times \frac{\sqrt{h^2 + 4}}{h}$$

- [3] Pour $h = 1$ m, $\sqrt{h^2 + 4} = \sqrt{5}$.
- [1] Résultat :

  $$T = F\sqrt{5} = 4\,905 \times 2{,}236 \approx 10\,968 \text{ N}$$

::::

La somme des forces horizontales donne aussi l'action du pivot : $X_O = T\cos\alpha = 2F = 9\,810$ N, qui comprime la flèche.

**Étape 3, la condition de résistance.** Dans le tirant, $N = T$. La résistance pratique vaut $R_{pe} = 235 / 3 \approx 78{,}33$ MPa :

$$S_{\min} = \frac{N}{R_{pe}} = \frac{T}{R_{pe}} = \frac{10\,968}{78{,}33} \approx 140{,}0 \text{ mm}^2$$

On isole le diamètre dans $S = \pi d^2 / 4$ :

$$d_{\min} = \sqrt{\frac{4 S_{\min}}{\pi}} = \sqrt{\frac{4 \times 140{,}0}{\pi}} \approx 13{,}35 \text{ mm}$$

On choisit $d = 14$ mm, donc $S = \pi \times 14^2 / 4 \approx 153{,}94$ mm². On vérifie :

$$\sigma = \frac{T}{S} = \frac{10\,968}{153{,}94} \approx 71{,}2 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

**Étape 4, l'allongement.** Avec $L = 2\,236$ mm :

$$\Delta L = \frac{T L}{E S} = \frac{10\,968 \times 2\,236}{210\,000 \times 153{,}94} \approx 0{,}759 \text{ mm}$$

**Conclusion.** Le tirant porte $T \approx 10\,968$ N ; il faut $S \geq 140$ mm², soit $d \geq 13{,}4$ mm : on choisit un rond de 14 mm ($\sigma \approx 71{,}2$ MPa), qui s'allonge de 0,76 mm.

:::

```python run
import math
F, Rpe, E = 4905, 235 / 3, 210000
h, a = 1.0, 2.0
L = math.hypot(a, h) * 1000          # mm
T = F * math.hypot(a, h) / h
S_min = T / Rpe
d_min = math.sqrt(4 * S_min / math.pi)
S = math.pi * 14**2 / 4
print(f"T = {T:.0f} N, effort dans la flèche = {T * a / math.hypot(a, h):.0f} N")
print(f"S min = {S_min:.1f} mm², d min = {d_min:.2f} mm")
print(f"d = 14 mm : sigma = {T / S:.1f} MPa, dL = {T * L / (E * S):.3f} mm")
for hh in (0.5, 1, 2, 3):
    print(f"h = {hh} m : T = {F * math.sqrt(hh**2 + 4) / hh:.0f} N")
```

![L'effort dans le tirant T = F √(h² + 4) / h en fonction de la hauteur d'attache h : 10 968 N pour h = 1 m, 6,94 kN pour h = 2 m, 5,90 kN pour h = 3 m ; la courbe tend vers F = 4,905 kN](img/tra-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** L'effort $T(h)$ baisse vite quand on attache le tirant plus haut.
- **Point orange.** Le montage étudié, $h = 1$ m : 10,97 kN, plus de deux fois la charge.
- **Points bleus.** 6,94 kN à 2 m, 5,90 kN à 3 m.
- **Droite grise.** $T$ ne descend jamais sous $F$ : un tirant vertical porterait juste la charge.
- **Interprétation.** Monter le point $B$ allège le tirant, mais allonge le poteau ; $h = 1$ m est un compromis.

**Décision : un tirant en rond de 14 mm en S235, attaché 1 m au-dessus de la flèche ; il travaille à 71,2 MPa et s'allonge de 0,76 mm sous la charge maximale.**

# Ce qu'il faut retenir

- Traction ou compression : le torseur de cohésion se réduit à l'effort normal, positif en traction.
  - $\boldsymbol{N > 0 \text{ traction}, \ N < 0 \text{ compression}}$
- Loin des charges, la contrainte est uniforme (Saint-Venant) :
  - $\boldsymbol{\sigma = N / S}$
- La loi de Hooke donne l'allongement :
  - $\boldsymbol{\Delta L = N L / (E S)}$
- La barre est un ressort de raideur :
  - $\boldsymbol{k = E S / L}$
- Condition de résistance et section minimale :
  - $\boldsymbol{|\sigma| \leq R_{pe} = R_e / s}$
  - $\boldsymbol{S \geq |N| / R_{pe}}$
- Condition de rigidité :
  - $\boldsymbol{\Delta L \leq \Delta L_{\lim}}$
- Barres en série, on additionne les allongements :
  - $\boldsymbol{\Delta L = \sum N_i L_i / (E_i S_i)}$
- Compression : mêmes formules pour une pièce courte ; une pièce élancée se vérifie au flambement.
- Image mentale : la tige du palan, un ressort très raide qui s'allonge de 0,1 mm.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce est tendue ou comprimée | signe de $N$ dans le torseur de cohésion | Ce que la notion représente |
| Calculer la contrainte | $\sigma = N/S$, loin des charges | Les formules |
| Calculer un allongement | $\Delta L = NL/(ES)$, en N, mm, MPa | Les formules |
| Choisir une section | $S \geq \lvert N \rvert / R_{pe}$, puis diamètre du commerce | Exemple travaillé |
| Comparer deux matériaux en raideur | $k = ES/L$ | Exercice 2 |
| Traiter une barre à plusieurs tronçons | $N(x)$ par tronçon, allongements additionnés | Exercice 1 |
| Trouver l'effort dans un tirant | PFS sur la pièce soutenue, moment à l'articulation | Exercice 3 |

# Ressources et liens

- [YouTube — RDM traction compression cours et exercices](https://www.youtube.com/results?search_query=RDM+traction+compression+cours+exercice)
- [YouTube — loi de Hooke et allongement d'une barre](https://www.youtube.com/results?search_query=loi+de+Hooke+allongement+barre+RDM)
- [YouTube — dimensionnement d'un tirant condition de résistance](https://www.youtube.com/results?search_query=dimensionnement+tirant+condition+de+r%C3%A9sistance+RDM)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
