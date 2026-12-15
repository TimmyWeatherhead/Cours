---
id: Timmy-RDM-BAS-CISA-001
titre: Cisaillement : axes, goupilles et découpage
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, cisaillement, contrainte tangentielle, module de Coulomb, double cisaillement, poinçonnage]
ordre: 5
resume: Deux forces opposées très proches font glisser une section sur sa voisine. On calcule la contrainte tangentielle moyenne τ = T / S, on la compare à la résistance pratique au glissement Rpg = Reg / s, on compte les sections cisaillées (simple ou double cisaillement) et on calcule l'effort de poinçonnage d'une tôle.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [torseur de cohésion](torseur-cohesion.md), [traction et compression](traction-compression.md) · outil maths : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) (isoler $S$ ou $d$) · **Sert à** : [torsion](torsion.md), cisaillement en flexion (fil 2), assemblages

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (cisaillement : contrainte tangentielle, condition de résistance, dimensionnement des axes et des assemblages) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Deux forces opposées très proches

Prenez une cisaille d'atelier. La mâchoire fixe retient la barre vers le haut, la lame mobile la pousse vers le bas, juste à côté. Les deux forces sont opposées, de même intensité $F$, et presque sur la même droite.

La matière située entre les deux lames ne s'allonge pas et ne se plie presque pas : une section **glisse** sur sa voisine. On dit que la barre est **cisaillée**.

![Cisaillement d'une barre entre deux lames : la mâchoire fixe pousse vers le haut et la lame mobile vers le bas, deux forces F opposées très proches ; la section S entre les deux glisse et le torseur de cohésion s'y réduit à T = F](img/cis-definition.svg)

::: facile
Une cisaille a 2 lames.
Une lame pousse vers le bas.
L'autre lame pousse vers le haut.
Les 2 forces sont très proches.
La matière entre les lames glisse.
On dit qu'elle est **cisaillée**.
:::

## La définition par le torseur de cohésion

On coupe la barre par la section $S$ située entre les lames, et on écrit le [torseur de cohésion](torseur-cohesion.md) en son centre de gravité $G$. Une poutre est sollicitée en **cisaillement simple** quand ce torseur se réduit à un effort tranchant $T$ dans le plan de la section :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & 0 \\ T_y & 0 \\ 0 & 0 \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

Dans la suite, on note $T$ la valeur absolue de $T_y$ : son signe dépend seulement du côté de la coupure qu'on isole.

C'est une **sollicitation idéale**. Les deux forces sont décalées d'un petit écart, donc il reste un petit moment de flexion. On l'approche d'autant mieux que les deux forces sont proches : c'est le cas d'un axe, d'une goupille, d'un rivet ou d'une tôle sous un poinçon.

::: facile
On coupe la pièce entre les 2 forces.
Dans la coupure, il reste 1 seul effort : $T$.
$T$ est dans le plan de la coupure.
Pas de traction, pas de flexion, pas de torsion.
C'est un cas idéal, presque atteint dans un axe.
:::

## Le glissement des sections

Isolez par la pensée un petit carré de matière dans la zone cisaillée. Sa face du bas reste en place, sa face du haut glisse de $\delta$. Le carré devient un parallélogramme : les longueurs ne changent presque pas, seul l'angle droit se déforme.

La variation de cet angle droit est l'**angle de glissement** $\gamma$, en radians. Pour de petites déformations, $\gamma \approx \delta / h$.

![Glissement d'un petit élément de matière cisaillé : le carré de hauteur h devient un parallélogramme, la face du haut glisse de δ ; l'angle de glissement γ ≈ δ / h ; la contrainte tangentielle τ agit dans le plan des faces](img/cis-glissement.svg)

::: facile
Un petit carré de matière se penche.
Il devient un parallélogramme.
L'angle qui se ferme s'appelle **γ**.
On le mesure en radians.
:::

## La contrainte tangentielle

En traction, la matière est tirée **perpendiculairement** à la section : c'est la contrainte normale $\sigma$. En cisaillement, elle est frottée **dans le plan** de la section : c'est la **contrainte tangentielle** $\tau$, en MPa.

On calcule une contrainte tangentielle moyenne, en supposant $T$ réparti uniformément sur la section. C'est une **hypothèse simplificatrice** : la vraie répartition n'est pas uniforme : elle est nulle en haut et en bas de la section, et maximale près du centre. Le fil 2 la calculera avec la formule de Jourawski.

```mermaid
flowchart TB
    A["Deux forces opposées<br/>très proches"] --> B["Torseur de cohésion :<br/>seulement T"]
    B --> C["Contrainte moyenne<br/>τ = T / S"]
    C --> D["Condition :<br/>τ ≤ Rpg = Reg / s"]
    D --> E["Diamètre d'un axe,<br/>nombre de goupilles"]
    C --> F["Rupture voulue :<br/>poinçonnage, goupille fusible"]
```

> **À retenir** : en cisaillement, la matière glisse dans le plan de la section ; on compte les sections cisaillées, on calcule $\tau = T / S$ dans chacune, et on la compare à $R_{pg}$ pour résister, ou à $R_g$ pour couper.

::: facile
$\tau$ se lit « tau ».
$\tau$ est une contrainte dans le plan de la coupure.
On la mesure en MPa.
On fait comme si elle était partout pareille.
C'est une approximation.
:::

# Les formules

## La contrainte tangentielle moyenne

Pour une section $S$ (en mm²) qui porte un effort tranchant $T$ (en N) :

$$\tau_{\text{moy}} = \frac{T}{S}$$

**Ce que cela représente.**

- **Données.** Une goupille de diamètre $d = 10$ mm porte $T = 2\,452{,}5$ N dans sa section.
- **Méthode.** On calcule la section, puis le quotient :

  $$S = \frac{\pi d^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

- **Résultat.** $\tau_{\text{moy}} = T / S = 2\,452{,}5 / 78{,}54 \approx 31{,}2$ MPa.
- **Interprétation.** C'est une moyenne : au centre de la section, la contrainte réelle est plus forte (fil 2).

## La loi de Hooke en glissement

Dans le domaine élastique, la contrainte tangentielle est proportionnelle à l'angle de glissement. Le coefficient est le **module de Coulomb** $G$ (ou module d'élasticité transversale), relié à $E$ et $\nu$ :

$$\tau = G\,\gamma \qquad G = \frac{E}{2(1+\nu)}$$

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa et $\nu = 0{,}3$.
- **Méthode.** On remplace dans la formule de $G$ :

  $$G = \frac{E}{2(1+\nu)} = \frac{210\,000}{2 \times 1{,}3} \approx 80\,800 \text{ MPa}$$

- **Résultat.** Sous $\tau = 39{,}2$ MPa, $\gamma = \tau / G = 39{,}2 / 80\,800 \approx 0{,}485 \times 10^{-3}$ rad.
- **Interprétation.** Le glissement est minuscule : un demi-millième de radian, invisible à l'œil.

![Loi de Hooke en glissement pour l'acier S235 : τ = G γ avec G ≈ 80 800 MPa ; la droite atteint Rpg = 39,2 MPa pour γ = 0,485 × 10⁻³ rad et Reg = 117,5 MPa pour γ = 1,45 × 10⁻³ rad](img/cis-hooke.svg)

## La condition de résistance

La pièce résiste si la contrainte tangentielle reste sous la **résistance pratique au glissement** :

$$\tau_{\text{moy}} \leq R_{pg} = \frac{R_{eg}}{s}$$

**Ce que cela représente.**

- **Données.** $R_{eg}$ est la limite élastique au glissement. Les manuels donnent $R_{eg} \approx 0{,}5\,R_e$ pour un acier doux, jusqu'à $0{,}8\,R_e$ pour les aciers durs et les fontes. Ici, S235 et $s = 3$.
- **Méthode.** On applique l'ordre de grandeur, puis le coefficient de sécurité :

  $$R_{pg} = \frac{0{,}5\,R_e}{s} = \frac{0{,}5 \times 235}{3} = \frac{117{,}5}{3} \approx 39{,}2 \text{ MPa}$$

- **Résultat.** $R_{pg} \approx 39{,}2$ MPa, contre $R_{pe} = R_e / s = 235 / 3 \approx 78{,}3$ MPa en traction.
- **Interprétation.** L'acier résiste deux fois moins bien au glissement qu'à la traction. $s = 3$ est un choix pédagogique pour un appareil de levage.

## Simple et double cisaillement

Dans un assemblage, on compte les **sections cisaillées** $n$ : les plans où deux pièces voisines glissent l'une sur l'autre en coupant l'axe. Si l'effort $F$ se partage également entre elles :

$$\tau_{\text{moy}} = \frac{F}{n\,S}$$

**Ce que cela représente.**

- **Données.** Deux tôles à recouvrement et une goupille : $n = 1$ (simple cisaillement). Une chape et un tenon : $n = 2$ (double cisaillement).
- **Méthode.** Pour $p$ rivets ou goupilles identiques, chacun cisaillé dans $n$ plans, on compte $p \times n$ sections : quatre rivets en simple cisaillement donnent $4 \times 1 = 4$ sections.
- **Résultat.** En double cisaillement, $\tau = F / (2S)$ : la contrainte est divisée par 2.
- **Interprétation.** Une chape vaut deux goupilles : c'est pourquoi les axes de levage sont montés en chape.

![Simple et double cisaillement, en coupe : à gauche, deux tôles à recouvrement et une goupille, une seule section cisaillée qui porte F ; à droite, une chape et un tenon, deux sections cisaillées qui portent chacune F/2](img/cis-simple-double.svg)

## Découpage et poinçonnage

Pour couper une tôle, on veut au contraire **dépasser** la résistance de la matière. La pastille de métal chassée par le poinçon s'appelle la **débouchure**. La surface cisaillée est le contour de la découpe (périmètre $p$) multiplié par l'épaisseur $e$. L'effort de coupe vaut :

$$F = R_g \times p \times e$$

**Ce que cela représente.**

- **Données.** $R_g$ est la **résistance à la rupture par cisaillement**. Valeur usuelle pour l'acier doux : $R_g \approx 0{,}8\,R_m$. Trou rond de diamètre $d$ : $p = \pi d$.
- **Méthode.** Pour S235, $R_m = 360$ MPa : $R_g = 0{,}8\,R_m = 0{,}8 \times 360 = 288$ MPa.
- **Résultat.** Trou de 20 mm dans une tôle de 3 mm : $F = R_g \times \pi d \times e = 288 \times \pi \times 20 \times 3 \approx 54\,300$ N.
- **Interprétation.** On compare à la rupture, sans coefficient de sécurité : on veut que la tôle casse.

![Poinçonnage d'un trou de diamètre d dans une tôle d'épaisseur e : le poinçon pousse avec F, la matrice retient ; la surface cisaillée est le cylindre de périmètre π d et de hauteur e, d'aire π d e](img/cis-poinconnage.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $T$ | effort tranchant dans la section (N) | 2 452,5 N dans chaque plan de l'axe de chape |
| $S$ | aire de la section cisaillée (mm²) | $\pi d^2 / 4 = 78{,}5$ mm² pour $d = 10$ mm |
| $\tau$ | contrainte tangentielle (MPa) | 31,2 MPa dans l'axe de chape |
| $\gamma$ | angle de glissement (rad) | $0{,}485 \times 10^{-3}$ rad |
| $G$ | module de Coulomb (MPa) | 80 800 MPa pour l'acier |
| $R_{eg}$ | limite élastique au glissement (MPa) | $0{,}5 \times 235 = 117{,}5$ MPa |
| $R_{pg}$ | résistance pratique au glissement (MPa) | $117{,}5 / 3 \approx 39{,}2$ MPa |
| $n$ | nombre de sections cisaillées | 2 pour une chape |
| $R_g$ | résistance à la rupture par cisaillement (MPa) | $0{,}8 \times 360 = 288$ MPa |
| $p$, $e$ | périmètre de découpe, épaisseur de tôle (mm) | $\pi \times 20 = 62{,}8$ mm ; 3 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torseur de cohésion :<br/>N, T, M"] --> C["Cisaillement :<br/>τ = T / S"]
    B["Traction :<br/>σ = N / S, Re, s"] --> C
    C --> D["Torsion :<br/>τ dans un arbre"]
    C --> E["Fil 2 : τ en flexion<br/>(Jourawski)"]
    C --> F["Assemblages :<br/>rivets, boulons"]
```

Le cisaillement reprend la démarche de la [traction et compression](traction-compression.md) : une contrainte, une condition de résistance, un coefficient de sécurité. La différence est la direction : $\sigma$ perpendiculaire à la section, $\tau$ dans son plan. Le [torseur de cohésion](torseur-cohesion.md) dit laquelle des deux on rencontre.

La contrainte tangentielle revient en [torsion](torsion.md), où elle grandit du centre vers la surface d'un arbre. Au fil 2, on calculera sa vraie répartition dans une poutre fléchie. Les assemblages (rivets, boulons, clavettes) se dimensionnent en comptant les sections cisaillées, comme ici.

# Exemple travaillé

**Le crochet du palan de la potence est relié au palan par une chape. L'axe de la chape, en acier S235, porte la charge maximale $F = 4\,905$ N. On prend $s = 3$ et $R_{eg} \approx 0{,}5\,R_e$. Calculer le diamètre minimal de l'axe, puis choisir un diamètre.**

![Exemple travaillé, coupe de la chape du crochet du palan : l'axe de diamètre d traverse les deux joues de la chape et l'œil du crochet ; la charge F = 4 905 N tire l'œil vers le bas, chaque joue retient F/2 = 2 452,5 N ; deux plans de cisaillement](img/cis-chape.svg)

**Étape 1, compter les sections cisaillées.** L'œil du crochet est entre les deux joues de la chape : l'axe glisse dans deux plans. On admet que la charge se partage également :

$$T = \frac{F}{2} = \frac{4\,905}{2} = 2\,452{,}5 \text{ N}$$

**Étape 2, la résistance pratique au glissement.** On applique $R_{eg} \approx 0{,}5\,R_e$, puis le coefficient de sécurité :

$$R_{pg} = \frac{R_{eg}}{s} = \frac{0{,}5\,R_e}{s} = \frac{0{,}5 \times 235}{3} \approx 39{,}2 \text{ MPa}$$

**Étape 3, la section minimale.** La condition de résistance s'écrit $T / S \leq R_{pg}$. On isole $S$ :

$$S_{\min} = \frac{T}{R_{pg}} = \frac{2\,452{,}5}{39{,}17} \approx 62{,}6 \text{ mm}^2$$

**Étape 4, le diamètre minimal.** Pour un axe plein, $S = \pi d^2 / 4$. On isole $d$ :

:::: calcul Diamètre minimal de l'axe de chape
- [3] On part de la condition de résistance dans un plan :

  $$\frac{T}{S} \leq R_{pg}$$

- [4] On multiplie les deux membres par $S$, puis on les divise par $R_{pg}$ ; ces deux nombres sont positifs, donc le sens de l'inégalité ne change pas :

  $$S \geq \frac{T}{R_{pg}} = S_{\min}$$

- [3] On remplace $S$ par l'aire du disque :

  $$\frac{\pi d^2}{4} \geq S_{\min}$$

- [4] On multiplie les deux membres par 4, puis on divise par $\pi$, positif :

  $$d^2 \geq \frac{4\,S_{\min}}{\pi}$$

- [4] Un diamètre est positif, et la racine carrée est croissante sur les positifs : on prend la racine des deux membres.

  $$d \geq \sqrt{\frac{4\,S_{\min}}{\pi}}$$

- [1] Application numérique :

  $$d \geq \sqrt{\frac{4 \times 62{,}6}{\pi}} \approx 8{,}93 \text{ mm}$$

::::

**Étape 5, le choix.** On choisit $d = 10$ mm, soit $S = \pi d^2 / 4 \approx 78{,}54$ mm² : $\tau = T / S = 2\,452{,}5 / 78{,}54 \approx 31{,}2$ MPa, sous les 39,2 MPa. Avec $d = 12$ mm, plus courant sur un crochet de 500 kg :

$$\tau = \frac{F}{2S} = \frac{4\,905}{2 \times 113{,}1} \approx 21{,}7 \text{ MPa}$$

**Étape 6, et en simple cisaillement ?** Avec une seule section, $S \geq F / R_{pg} = 4\,905 / 39{,}17 \approx 125{,}2$ mm² et $d \geq \sqrt{4S / \pi} \approx 12{,}63$ mm : il faudrait un axe nettement plus gros.

![Contrainte tangentielle τ dans l'axe de la chape en fonction de son diamètre d, sous F = 4 905 N : simple cisaillement τ = F / S et double cisaillement τ = F / (2 S) ; la droite Rpg = 39,2 MPa coupe la courbe du double cisaillement en d = 8,93 mm et celle du simple en d = 12,63 mm ; d = 10 mm donne 31,2 MPa, d = 12 mm donne 21,7 MPa](img/cis-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** En double cisaillement, $\tau = F / (2S)$ décroît comme $1 / d^2$ et passe sous $R_{pg}$ à $d = 8{,}93$ mm.
- **Courbe orange.** En simple cisaillement, la contrainte est double : il faut $d = 12{,}63$ mm.
- **Points violets.** $d = 10$ mm donne 31,2 MPa ; $d = 12$ mm donne 21,7 MPa.
- **Interprétation.** Monter l'axe en chape divise la contrainte par 2 et le diamètre nécessaire par $\sqrt{2}$.

# Pièges classiques

> **Piège classique** : oublier de compter les sections cisaillées. Un axe de chape travaille dans deux plans : $\tau = F / (2S)$. Écrire $\tau = F / S$ surdimensionne l'axe ; à l'inverse, compter deux plans pour un simple recouvrement le sous-dimensionne, et la goupille casse.

> **Piège n°2** : comparer $\tau$ à $R_{pe}$ au lieu de $R_{pg}$. La résistance au glissement est plus faible : $R_{eg} \approx 0{,}5\,R_e$ pour un acier doux. Avec $R_{pe} = 78{,}3$ MPa au lieu de 39,2 MPa, on trouverait une section deux fois trop petite.

> **Piège n°3** : appliquer un coefficient de sécurité à un découpage ou à une goupille fusible. Quand on veut que la matière casse, on compare à la rupture $R_g$, sans $s$. On prend aussi la valeur haute de $R_m$ pour choisir la presse, sinon elle cale.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Goupille de sécurité d'un limiteur de couple

Un convoyeur d'atelier est entraîné par un arbre de diamètre $D = 30$ mm. Le moyeu de la poulie est lié à l'arbre par une goupille cylindrique qui les traverse tous les deux. Le couple de service vaut 120 N·m. Au-delà de 200 N·m, la goupille doit casser pour protéger le motoréducteur.

Le lot de goupilles a été essayé : $R_g = 288$ MPa (soit $0{,}8 \times 360$).

![Exercice 1, coupe d'un limiteur de couple : l'arbre de diamètre D = 30 mm et le moyeu sont traversés par une goupille de diamètre d ; le couple C se transmet par deux sections cisaillées, au rayon D/2, qui portent chacune T = C / D](img/cis-limiteur.svg)

1. Combien de sections sont cisaillées ? Exprimer l'effort tranchant $T$ dans chacune en fonction du couple $C$.
2. Entre quelles valeurs doit être le diamètre $d$ de la goupille ?
3. Choisir un diamètre entier en millimètres et calculer le couple de rupture.

**Solution**

1. **Deux sections**, à la surface de l'arbre, de part et d'autre. Les deux efforts $T$ sont opposés et distants de $D$ : ils forment un couple $C = T \times D$, donc $T = C / D$.
2. **Encadrement.** La goupille ne doit pas casser à 120 N·m : $d > 4{,}21$ mm. Elle doit casser avant 200 N·m : $d \leq 5{,}43$ mm.
3. **Choix.** $d = 5$ mm : la goupille casse à $C_r \approx 169{,}6$ N·m, entre 120 et 200 N·m.

::: demonstration

**Données.** $D = 30$ mm ; $C_s = 120$ N·m $= 120\,000$ N·mm ; $C_{\max} = 200$ N·m $= 200\,000$ N·mm ; $R_g = 288$ MPa ; deux sections cisaillées.

**On cherche.** L'intervalle des diamètres $d$, puis le couple de rupture $C_r(d)$ pour le diamètre choisi.

**Raisonnement.** Démonstration directe : on écrit le couple de rupture $C_r(d)$, puis on l'encadre entre le couple de service et le couple de protection.

**Étape 1, le couple de rupture.** Chaque section casse quand $T = R_g \times S$. Or $C = T \times D$, donc le couple de rupture est :

$$C_r(d) = R_g \times \frac{\pi d^2}{4} \times D$$

**Étape 2, la condition de service.** La goupille ne casse pas à 120 N·m si $C_r(d) > 120\,000$ N·mm.

**Étape 3, la condition de protection.** Elle casse avant 200 N·m si $C_r(d) \leq 200\,000$ N·mm.

:::: calcul Encadrement du diamètre de la goupille
- [3] La fonction $C_r(d) = R_g \times \pi d^2 / 4 \times D$ est croissante pour $d > 0$ : on peut résoudre chaque inéquation sur $d^2$.
- [4] Condition de service : on divise $C_r(d) > C_s$ par $R_g \times D \times \pi / 4$, qui est positif, donc le sens ne change pas :

  $$d^2 > \frac{4\,C_s}{\pi\,R_g\,D}$$

- [4] Application numérique, $C_s = 120\,000$ N·mm :

  $$d^2 > \frac{4 \times 120\,000}{\pi \times 288 \times 30} \approx 17{,}68$$

- [4] La racine carrée est croissante sur les positifs : $d > \sqrt{17{,}68} \approx 4{,}21$ mm.
- [4] Condition de protection $C_r(d) \leq C_{\max}$, même division par un nombre positif :

  $$d^2 \leq \frac{4\,C_{\max}}{\pi\,R_g\,D}$$

- [4] Application numérique, $C_{\max} = 200\,000$ N·mm :

  $$d^2 \leq \frac{4 \times 200\,000}{\pi \times 288 \times 30} \approx 29{,}47$$

- [4] Donc $d \leq \sqrt{29{,}47} \approx 5{,}43$ mm.
- [3] Application numérique pour $d = 5$ mm :

  $$C_r(5) = 288 \times \frac{\pi \times 5^2}{4} \times 30 \approx 169\,646 \text{ N·mm}$$

- [1] Résultat : $4{,}21 < d \leq 5{,}43$ mm, et $C_r(5) \approx 169{,}6$ N·m.

::::

**Conclusion.** Le diamètre doit vérifier $4{,}21 < d \leq 5{,}43$ mm ; avec $d = 5$ mm, la goupille casse à environ 169,6 N·m.

:::

```python run
import math

Rg = 288        # MPa
D = 30          # mm
k = Rg * D * math.pi / 4   # Cr = k * d^2, en N·mm

d_min = math.sqrt(120_000 / k)
d_max = math.sqrt(200_000 / k)
print(f"d mini = {d_min:.2f} mm ; d maxi = {d_max:.2f} mm")
print(f"Cr(5) = {k * 5**2 / 1000:.1f} N·m")
```

![Exercice 1, couple de rupture de la goupille Cr = Rg × π d² / 4 × D en fonction de d, avec Rg = 288 MPa et D = 30 mm ; Cr = 120 N·m pour d = 4,21 mm, Cr = 200 N·m pour d = 5,43 mm ; la goupille de 5 mm casse à 169,6 N·m](img/cis-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Le couple de rupture croît comme $d^2$ : un peu de diamètre en plus, beaucoup de couple en plus.
- **Droites.** La goupille doit casser au-dessus de la droite verte (120 N·m) et au-dessous de la rouge (200 N·m).
- **Point violet.** $d = 5$ mm casse à 169,6 N·m, dans la bande.
- **Interprétation.** La bande est étroite (4,21 à 5,43 mm) : c'est pourquoi on essaie le lot de goupilles.

## Exercice 2 — Poinçonner un trou dans une tôle

On poinçonne un trou de diamètre $d = 20$ mm dans une tôle de S235 d'épaisseur $e = 3$ mm. On prend $R_g \approx 0{,}8\,R_m$. L'atelier a deux presses : 63 kN et 100 kN.

1. Calculer le périmètre et l'aire de la surface cisaillée.
2. Calculer l'effort de poinçonnage avec $R_m = 360$ MPa.
3. La norme garantit $R_m$ entre 360 et 510 MPa. Quelle presse choisir ?

**Solution**

1. **Surface cisaillée.** $p = \pi d \approx 62{,}83$ mm et $A = p \times e \approx 188{,}5$ mm².
2. **Effort minimal.** $R_g = 288$ MPa, donc $F = 288 \times 188{,}5 \approx 54\,300$ N, soit 54,3 kN.
3. **Effort maximal.** Avec $R_m = 510$ MPa, $R_g = 408$ MPa et $F \approx 76{,}9$ kN. La presse de 63 kN calerait sur une tôle dure : on choisit **la presse de 100 kN**.

::: demonstration

**Données.** $d = 20$ mm ; $e = 3$ mm ; $R_m$ entre 360 et 510 MPa ; $R_g \approx 0{,}8\,R_m$ ; presses de 63 et 100 kN.

**On cherche.** L'effort de poinçonnage maximal $F$, pour choisir la presse.

**Raisonnement.** Démonstration directe : on calcule la surface cisaillée, puis l'effort $F = R_g \times p \times e$ pour les deux bornes de $R_m$.

**Étape 1, le périmètre.** Le contour est un cercle de diamètre $d$ :

$$p = \pi d = \pi \times 20 \approx 62{,}83 \text{ mm}$$

**Étape 2, l'aire cisaillée.** C'est le contour multiplié par l'épaisseur :

$$A = p \times e = 62{,}83 \times 3 \approx 188{,}5 \text{ mm}^2$$

**Étape 3, les deux efforts.** On applique $R_g \approx 0{,}8\,R_m$ aux deux bornes de la norme.

:::: calcul Effort de poinçonnage pour les deux bornes de Rm
- [3] Borne basse, $R_m = 360$ MPa :

  $$R_g = 0{,}8\,R_m = 0{,}8 \times 360 = 288 \text{ MPa}$$

- [4] Effort : $F = R_g \times A$ avec $A$ en mm² et $R_g$ en N/mm², donc $F$ en N :

  $$F = R_g \times \pi d \times e = 288 \times \pi \times 20 \times 3 \approx 54\,287 \text{ N}$$

- [3] Borne haute, $R_m = 510$ MPa :

  $$R_g = 0{,}8\,R_m = 0{,}8 \times 510 = 408 \text{ MPa}$$

- [4] Même calcul :

  $$F = R_g \times \pi d \times e = 408 \times \pi \times 20 \times 3 \approx 76\,906 \text{ N}$$

- [4] Comparaison aux presses : $76{,}9 > 63$ mais $76{,}9 < 100$ (en kN).
- [1] Résultat : $F$ entre 54,3 et 76,9 kN ; presse de 100 kN.

::::

**Conclusion.** L'effort de poinçonnage est compris entre 54,3 kN et 76,9 kN : on choisit la presse de 100 kN.

:::

```python run
import math

d = 20      # mm
e = 3       # mm
p = math.pi * d
A = p * e
print(f"périmètre = {p:.2f} mm ; aire = {A:.1f} mm²")
for Rm in (360, 510):
    F = 0.8 * Rm * A
    print(f"Rm = {Rm} MPa : F = {F / 1000:.1f} kN")
```

![Exercice 2, effort de poinçonnage F = Rg × π d × e d'un trou de 20 mm en fonction de l'épaisseur e : Rg = 288 MPa (Rm = 360 MPa) et Rg = 408 MPa (Rm = 510 MPa) ; pour e = 3 mm, 54,3 kN et 76,9 kN, sous la presse de 100 kN, au-dessus de celle de 63 kN](img/cis-graphe-ex2.svg)

**Sur le graphe.**

- **Droites bleue et orange.** L'effort est proportionnel à l'épaisseur, pour chaque valeur de $R_m$.
- **À 3 mm.** On lit 54,3 kN (tôle tendre) et 76,9 kN (tôle dure).
- **Presses.** La droite orange passe au-dessus de 63 kN dès $e \approx 2{,}5$ mm, et sous 100 kN jusqu'à $e \approx 3{,}9$ mm.
- **Interprétation.** On choisit la presse sur la valeur haute de $R_m$ : la presse de 100 kN.

## Exercice 3 — Boulons de la flèche sur le poteau (exercice pivot : assemblage boulonné de la potence)

La flèche de la potence se termine par une platine soudée. Cette platine est serrée sur la face du poteau par 4 boulons identiques, de classe `8.8` (on lit « huit-huit »). La charge au bout de la flèche vaut $F = 4\,905$ N.

On admet que les 4 boulons se partagent également l'effort tranchant $F$, et que le moment $F \times L$ est repris par ailleurs (appui de la platine et traction des boulons, cours sur les assemblages).

![Exercice 3, montage de la flèche sur le poteau : la platine soudée au bout de la flèche est serrée sur la face du poteau par 4 boulons ; la charge F = 4 905 N au bout de la flèche (L = 2 m) cisaille chaque boulon dans le plan de contact platine-poteau](img/cis-montage-ex3.svg)

La classe `8.8` est le nom normalisé de la classe de qualité (norme NF EN ISO 898-1). Le premier 8 donne la résistance à la rupture, $R_m = 8 \times 100 = 800$ MPa. Le second 8 donne le rapport $R_e / R_m = 0{,}8$, donc la limite élastique vaut :

$$R_e = 0{,}8 \times 800 = 640 \text{ MPa}$$

On garde la valeur prudente $R_{eg} \approx 0{,}5\,R_e$, et $s = 3$.

1. Combien de sections cisaillées compte l'assemblage ? Quel effort porte chacune ?
2. Calculer le diamètre minimal des boulons.
3. Vérifier un boulon M6, sur le fût lisse (la partie non filetée de la tige) puis dans le filetage. Dans le filetage, on prend la **section résistante** donnée par la norme, plus petite que celle du fût : 20,1 mm² pour un M6.

**Solution**

1. **Sections.** Chaque boulon traverse 2 pièces, la platine et le poteau : 1 plan de cisaillement. Avec 4 boulons, $n = 4$ sections, et chacune porte $4\,905 / 4 = 1\,226{,}25$ N.
2. **Diamètre.** $R_{pg} = 0{,}5 \times 640 / 3 \approx 106{,}7$ MPa, $S \geq 11{,}5$ mm², donc $d \geq 3{,}83$ mm.
3. **M6.** Fût lisse : $\tau \approx 43{,}4$ MPa. Filetage : $\tau \approx 61{,}0$ MPa. Les deux restent sous 106,7 MPa.

::: demonstration

**Données.** $F = 4\,905$ N ; 4 boulons en simple cisaillement ; classe `8.8` : $R_e = 640$ MPa ; $R_{eg} \approx 0{,}5\,R_e$ ; $s = 3$ ; section résistante d'un M6 : 20,1 mm².

**On cherche.** Le diamètre minimal $d$ des boulons et la contrainte $\tau(d)$ dans un M6.

**Raisonnement.** Démonstration directe : on compte les sections, on calcule $R_{pg}$, puis on résout la condition de résistance sur la fonction $\tau(d)$.

**Étape 1, l'effort par section.** Il y a $n = 4 \times 1 = 4$ sections, qui se partagent $F$ :

$$T = \frac{F}{n} = \frac{4\,905}{4} = 1\,226{,}25 \text{ N}$$

**Étape 2, la résistance pratique au glissement.** On applique l'ordre de grandeur puis le coefficient de sécurité :

$$R_{pg} = \frac{0{,}5\,R_e}{s} = \frac{0{,}5 \times 640}{3} \approx 106{,}7 \text{ MPa}$$

**Étape 3, la condition de résistance sur $\tau(d)$.** On résout $\tau(d) \leq R_{pg}$.

:::: calcul Diamètre minimal des boulons
- [3] La contrainte dans un boulon est une fonction du diamètre :

  $$\tau(d) = \frac{T}{\pi d^2 / 4} = \frac{4\,T}{\pi d^2}$$

- [4] $\tau(d) \leq R_{pg}$ ; on multiplie par $\pi d^2 / (4 R_{pg})$, positif, donc le sens ne change pas :

  $$\frac{\pi d^2}{4} \geq \frac{T}{R_{pg}} = \frac{1\,226{,}25}{106{,}67} \approx 11{,}5 \text{ mm}^2$$

- [4] On multiplie par $4 / \pi$, puis on prend la racine, croissante sur les positifs :

  $$d \geq \sqrt{\frac{4\,T}{\pi\,R_{pg}}}$$

- [4] Application numérique :

  $$d \geq \sqrt{\frac{4 \times 1\,226{,}25}{\pi \times 106{,}67}} \approx 3{,}83 \text{ mm}$$

- [3] Vérification d'un M6 sur le fût lisse, $S = \pi \times 6^2 / 4 \approx 28{,}27$ mm² :

  $$\tau(6) = \frac{T}{S} = \frac{1\,226{,}25}{28{,}27} \approx 43{,}4 \text{ MPa}$$

- [4] Si le plan de cisaillement passe dans le filetage, on prend la section résistante normalisée $S_{\text{rés}}$, 20,1 mm² pour un M6 :

  $$\tau = \frac{T}{S_{\text{rés}}} = \frac{1\,226{,}25}{20{,}1} \approx 61{,}0 \text{ MPa}$$

- [1] Résultat : $d \geq 3{,}83$ mm ; un M6 travaille à 43,4 MPa (fût) ou 61,0 MPa (filetage), sous 106,7 MPa.

::::

**Conclusion.** En cisaillement seul, il faut $d \geq 3{,}83$ mm : des boulons M6 suffisent, avec $\tau \leq 61{,}0$ MPa $\leq R_{pg} \approx 106{,}7$ MPa.

:::

```python run
import math

F = 4905           # N
n = 4              # sections cisaillées
Rpg = 0.5 * 640 / 3
T = F / n
d_min = math.sqrt(4 * T / (math.pi * Rpg))
print(f"Rpg = {Rpg:.1f} MPa ; T = {T:.2f} N ; d mini = {d_min:.2f} mm")
print(f"M6 fût : {T / (math.pi * 6**2 / 4):.1f} MPa")
print(f"M6 filetage : {T / 20.1:.1f} MPa")
print(f"M8 fût : {T / (math.pi * 8**2 / 4):.1f} MPa")
```

![Exercice 3, contrainte tangentielle τ = F / (4 S) dans chaque boulon en fonction de son diamètre d : la droite Rpg = 106,7 MPa (s = 3) est atteinte pour d = 3,83 mm ; un boulon M6 travaille à 43,4 MPa, un M8 à 24,4 MPa](img/cis-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** $\tau = F / (4S)$ décroît comme $1 / d^2$ et coupe $R_{pg} = 106{,}7$ MPa à $d = 3{,}83$ mm.
- **Points violets.** Un M6 travaille à 43,4 MPa, un M8 à 24,4 MPa : larges marges en cisaillement.
- **Interprétation.** Le cisaillement ne limite pas ces boulons. Le moment $F \times L = 4\,905 \times 2 = 9\,810$ N·m, laissé de côté ici, les tend fortement : c'est lui qui fixera leur diamètre réel.

**Décision : en cisaillement, 4 boulons M6 de classe `8.8` suffisent ; on attend la vérification en traction sous le moment de 9 810 N·m avant de figer le diamètre.**

# Ce qu'il faut retenir

- Le cisaillement fait glisser une section sur sa voisine, sous deux forces opposées très proches :
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G \text{ réduit à } T}$
- La contrainte tangentielle moyenne suppose $T$ réparti uniformément (hypothèse simplificatrice) :
  - $\boldsymbol{\tau_{\text{moy}} = T / S}$
- Loi de Hooke en glissement, avec le module de Coulomb :
  - $\boldsymbol{\tau = G\,\gamma}$
  - $\boldsymbol{G = E / (2(1+\nu))}$
- Condition de résistance au glissement, et ordre de grandeur pour un acier doux :
  - $\boldsymbol{\tau_{\text{moy}} \leq R_{pg} = R_{eg} / s}$
  - $\boldsymbol{R_{eg} \approx 0{,}5\,R_e}$
- On compte les sections cisaillées $n$ (chape : 2) :
  - $\boldsymbol{\tau = F / (n\,S)}$
- Pour couper, on compare à la rupture, sans coefficient de sécurité :
  - $\boldsymbol{F = R_g \times p \times e}$
- Image mentale : la cisaille, deux lames qui se croisent tout près l'une de l'autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Reconnaître un cisaillement | torseur de cohésion réduit à $T$ | Ce que la notion représente |
| Calculer la contrainte dans un axe | $\tau = T / S$, $S = \pi d^2 / 4$ | Les formules |
| Calculer la résistance pratique | $R_{pg} = R_{eg} / s$, $R_{eg} \approx 0{,}5\,R_e$ | Les formules |
| Dimensionner un axe de chape | $n = 2$, $d \geq \sqrt{4F / (2 \pi R_{pg})}$ | Exemple travaillé |
| Dimensionner une goupille fusible | $C_r = R_g \times \pi d^2 / 4 \times D$ | Exercice 1 |
| Choisir une presse de poinçonnage | $F = R_g \times \pi d \times e$, $R_m$ maximal | Exercice 2 |
| Dimensionner des boulons cisaillés | $\tau = F / (n S) \leq R_{pg}$ | Exercice 3 |

# Ressources et liens

- [YouTube — RDM : cisaillement simple et contrainte tangentielle](https://www.youtube.com/results?search_query=RDM+cisaillement+simple+contrainte+tangentielle)
- [YouTube — double cisaillement d'un axe de chape](https://www.youtube.com/results?search_query=double+cisaillement+axe+chape+RDM)
- [YouTube — effort de poinçonnage d'une tôle](https://www.youtube.com/results?search_query=effort+de+poin%C3%A7onnage+t%C3%B4le+calcul)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
