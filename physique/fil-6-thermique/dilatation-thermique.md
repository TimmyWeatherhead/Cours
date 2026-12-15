---
id: Timmy-PHY-THE-DTHE-001
titre: Dilatation thermique
niveau: intermediaire
classe: Terminale
tags: [terminale, dilatation, coefficient de dilatation, allongement, tolérance, montage par retrait, contrainte thermique]
ordre: 1
resume: Chauffer un solide, c'est l'agrandir dans toutes ses dimensions, trous compris. L'allongement ΔL = α L Δθ est proportionnel à la longueur et à l'écart de température ; empêché, il devient une contrainte σ = E α Δθ. Quelques degrés suffisent à dépasser une tolérance d'ajustement : on mesure à 20 °C, ou on corrige.
---

> **Fil rouge 6 (thermique)** · **Point de départ du fil** · **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3 : les pertes chauffent) · outil maths : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [chaleur et transferts thermiques](chaleur-transferts.md) (BUT), puis l'[incertitude thermique de mesure](incertitude-thermique-mesure.md) (BUT)

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, aucun programme de physique-chimie de 2019 (Seconde, spécialité de Première, spécialité de Terminale) ne nomme la dilatation thermique. La partie « L'énergie : conversions et transferts » de la Terminale étudie le modèle du gaz parfait, l'énergie interne, la capacité thermique, le premier principe et les transferts thermiques (flux, résistance thermique, loi de Newton), mais pas la dilatation des solides. Les programmes de physique-chimie et mathématiques de la série STI2D (Première et Terminale) ne la nomment pas non plus. La contrainte et le module d'Young ne sont au programme de physique-chimie d'aucune de ces classes : ils viennent du cours de la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) de ce site (fil 4). Ce cours présente donc la dilatation en avance, pour l'atelier ; il ne demande que la proportionnalité et le calcul d'un écart de température.

## Chauffer, c'est agrandir

<!-- zone-niveau agitation-dilatation : Seconde → Terminale -->
::: niveau Seconde
À l'échelle microscopique, on se représente un solide comme un ensemble d'entités (atomes, ions ou molécules) rangées de façon ordonnée et très proches les unes des autres ; en Seconde, ce modèle sert à décrire les changements d'état. Elles ne sont pas immobiles : chacune vibre autour de sa place. Quand on chauffe le solide, ces vibrations deviennent plus fortes, et les entités s'écartent un tout petit peu les unes des autres. Le lien entre la température et le mouvement des entités n'est pas au programme de Seconde : il est vu en Première, pour les fluides dans la voie générale, pour tout corps (l'agitation de ses constituants) en STI2D.

Comme toutes les entités s'écartent, **toutes** les dimensions de la pièce augmentent : sa longueur, sa largeur, son diamètre, son épaisseur. Ce phénomène s'appelle la **dilatation thermique**. Il n'est au programme de physique-chimie d'aucune classe du lycée général : ce cours de Terminale le présente parce que l'atelier le rencontre tous les jours.
:::

::: niveau Première
En Première générale, on relie les grandeurs macroscopiques d'un fluide, comme la température, au comportement microscopique de ses entités ; en Première STI2D, on associe la température d'un corps à l'agitation de ses constituants : plus la température est élevée, plus les entités s'agitent. Dans un solide, les entités sont rangées et restent à leur place, mais elles vibrent autour d'elle. Quand on chauffe le solide, ces vibrations s'amplifient et les entités s'écartent un peu les unes des autres.

Toutes les dimensions de la pièce augmentent alors : longueur, largeur, diamètre, épaisseur. C'est la **dilatation thermique**. Elle ne figure pas au programme de physique-chimie de Première : ce cours de Terminale l'étudie pour ses effets sur les pièces mécaniques.
:::

::: niveau Terminale
Quand on chauffe un solide, ses atomes vibrent davantage et s'écartent un peu les uns des autres. Toutes les dimensions de la pièce augmentent : longueur, largeur, diamètre, épaisseur. C'est la **dilatation thermique**.
:::

<!-- zone-niveau ordre-de-grandeur : Seconde → Terminale -->
::: niveau Seconde
L'effet est minuscule. Exemple du cours : une barre d'acier de 1 m, soit 1 000 mm, chauffée de 20 °C à 60 °C, s'allonge de 0,48 mm, à peine un demi-millimètre ; sa longueur passe de 1 000 mm à 1 000,48 mm.

Pourtant, l'atelier de mécanique travaille au **micromètre** : 1 µm = 0,001 mm = $10^{-6}$ m. Quand on emboîte un arbre dans un trou, chaque diamètre doit rester dans un intervalle très étroit, la **tolérance**. Pour le trou de 50 mm de l'exemple travaillé, cet intervalle mesure 25 µm, soit 0,025 mm. L'allongement de la barre vaut $0{,}48 \div 0{,}025 = 19{,}2$ fois cette tolérance, soit environ vingt fois.

C'est une situation de proportionnalité : une barre deux fois plus longue, de 2 m, s'allongerait deux fois plus, 0,96 mm ; chauffée deux fois moins, de 20 °C à 40 °C, elle s'allongerait deux fois moins, 0,24 mm.
:::

::: niveau Première
L'effet est minuscule : une barre d'acier de 1 m chauffée de 20 °C à 60 °C s'allonge de 0,48 mm. Rapporté à sa longueur, cet allongement ne vaut que $0{,}48 \div 1\,000 = 4{,}8 \times 10^{-4}$, soit ≈ 0,05 %.

Mais l'atelier travaille au micromètre (1 µm = $10^{-6}$ m). Les diamètres d'un arbre et d'un trou emboîtés doivent rester dans un intervalle étroit, la **tolérance** : 25 µm pour le trou de 50 mm de l'exemple travaillé. L'allongement de la barre en vaut $0{,}48 \div 0{,}025 = 19{,}2$ fois, soit environ vingt fois. L'allongement est proportionnel à la longueur et à l'écart de température : 0,96 mm pour 2 m, 0,24 mm pour un échauffement de 20 °C.
:::

::: niveau Terminale
L'effet est minuscule, mais l'atelier travaille au micromètre. Une barre d'acier de 1 m chauffée de 20 °C à 60 °C s'allonge d'environ un demi-millimètre : c'est environ vingt fois la tolérance d'un ajustement serré.
:::

![Dilatation d'une barre d'acier de 1 m chauffée de 20 °C à 60 °C : elle s'allonge de ΔL = 12 × 10⁻⁶ × 1 000 × 40 = 0,48 mm ; l'allongement est exagéré sur le dessin](img/dil-barre.svg)

L'allongement dépend de trois choses.

```mermaid
flowchart TB
    L["Longueur L<br/>2 fois plus longue :<br/>2 fois plus d'allongement"] --> D["Allongement ΔL"]
    T["Écart de température Δθ<br/>2 fois plus chaud :<br/>2 fois plus d'allongement"] --> D
    A["Matériau : coefficient α<br/>aluminium : ≈ 2 fois l'acier"] --> D
```

> **À retenir** : l'allongement est proportionnel à la longueur, à l'écart de température et au coefficient de dilatation du matériau.

::: facile
Quand on chauffe une pièce en métal, elle grandit un peu.
Plus la pièce est longue, plus elle grandit.
Plus on chauffe, plus elle grandit.
Ce phénomène s'appelle la **dilatation**.
:::

## Un trou s'agrandit aussi

<!-- zone-niveau trou-retrait : Seconde → Terminale -->
::: niveau Seconde
La dilatation multiplie **toutes** les longueurs de la pièce par le même nombre, comme une photo que l'on agrandit : pour de l'acier chauffé de 20 °C à 60 °C, ce nombre vaut 1,00048. Le trou d'une plaque percée ne se referme donc pas : il s'agrandit avec le métal qui l'entoure. Un trou de 40 mm de diamètre devient un trou de $40 \times 1{,}00048 = 40{,}0192$ mm.

C'est le principe du **montage par retrait**, qui sert à fixer une couronne (une bague percée) sur un arbre sans vis ni colle. Exemple de l'exercice 3 : à 20 °C, le trou de la couronne, appelé **alésage**, mesure 79,96 mm, et l'arbre 80,00 mm : la couronne ne peut pas entrer. On la chauffe jusqu'à ≈ 166 °C : son alésage atteint ≈ 80,10 mm et elle glisse sur l'arbre. En refroidissant, elle voudrait revenir à 79,96 mm, mais l'arbre l'en empêche : elle le serre très fort.
:::

::: niveau Première
La dilatation multiplie toutes les longueurs de la pièce par le même coefficient, comme une photo que l'on agrandit : 1,00048 pour de l'acier chauffé de 20 °C à 60 °C. Le trou d'une plaque percée ne se referme pas : il s'agrandit avec le métal qui l'entoure, et un trou de 40 mm passe à 40,0192 mm.

C'est le principe du **montage par retrait** : on chauffe une couronne, son alésage (le trou usiné) s'agrandit, on la glisse sur l'arbre ; en refroidissant, elle serre l'arbre. Dans l'exercice 3, un alésage de 79,96 mm doit entrer sur un arbre de 80,00 mm : chauffé à ≈ 166 °C, il mesure ≈ 80,10 mm.
:::

::: niveau Terminale
La dilatation agrandit toute la pièce dans la même proportion, comme une photo que l'on agrandit. Le trou d'une plaque percée ne se referme pas : il s'agrandit avec le métal qui l'entoure.

C'est le principe du **montage par retrait** : on chauffe une couronne, son alésage s'agrandit, on la glisse sur l'arbre ; en refroidissant, elle serre l'arbre.
:::

![Une plaque percée chauffée : la plaque et son trou s'agrandissent dans la même proportion ; le trou de 40 mm passe à 40 × (1 + α Δθ) ; dessin exagéré](img/dil-trou.svg)

::: facile
Une plaque chaude devient plus grande.
Son trou devient plus grand aussi.
Tout grandit de la même façon.
:::

## La dilatation empêchée

<!-- zone-niveau dilatation-empechee : Seconde → Terminale -->
::: niveau Seconde
Parfois, la pièce est **bridée** : fixée entre deux appuis, elle ne peut pas s'allonger. Exemple de l'exercice 1 : un rail d'acier de 2 m, libre, s'allongerait de 0,72 mm entre 20 °C et 50 °C. Bloqué entre deux montants, il garde sa longueur : il pousse sur les montants, et, d'après le principe des actions réciproques vu en Seconde, les montants exercent sur lui des forces opposées, qui le compriment.

Pour comparer des pièces de tailles différentes, on divise la force par l'aire de la section de la pièce : on obtient la **contrainte**, exprimée en mégapascals (1 MPa = 1 N par mm²). Pour un rail d'acier bridé chauffé de 30 °C, elle vaut 75,6 MPa : chaque millimètre carré de la section du rail supporte une force de 75,6 N, quelle que soit la longueur du rail. La contrainte n'est au programme de physique-chimie d'aucune classe du lycée général ; elle est présentée dans le cours de la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) de ce site.

Trop comprimé, un rail long peut **flamber** : il se courbe brusquement sur le côté. C'est pourquoi les longues structures ont des **joints de dilatation** : des espaces laissés libres, où les pièces peuvent s'allonger.
:::

::: niveau Première
Si la pièce est bridée et ne peut pas s'allonger, elle pousse sur ses appuis, qui la compriment en retour. Comme la pression vue en Première générale (en Terminale en STI2D), $P = F / S$, on décrit cet effort par une force divisée par une surface : la **contrainte**, en mégapascals (1 MPa = 1 N/mm² = $10^6$ Pa). Pour un rail d'acier bridé chauffé de 30 °C, elle vaut 75,6 MPa, quelle que soit sa longueur. La contrainte n'est pas au programme de physique-chimie de Première : elle est présentée dans le cours de la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) de ce site.

Un rail fixé rigidement entre deux montants peut ainsi se comprimer, puis **flamber**, c'est-à-dire se courber brusquement sur le côté. C'est pourquoi les longues structures ont des **joints de dilatation**, des espaces où les pièces peuvent s'allonger librement.
:::

::: niveau Terminale
Si la pièce est bridée et ne peut pas s'allonger, la dilatation se transforme en **contrainte** : la pièce pousse sur ses appuis. Un rail fixé rigidement entre deux montants peut ainsi se comprimer, puis flamber. C'est pourquoi les longues structures ont des **joints de dilatation**.
:::

::: facile
Parfois, la pièce est bloquée entre 2 murs.
Elle reste à la même taille.
Alors elle pousse très fort sur les murs.
:::

# Les formules

## Allongement et dilatation volumique

L'allongement d'une longueur $L$ chauffée de $\Delta\theta$ vaut :

$$\Delta L = \alpha \, L \, \Delta\theta$$

La variation relative du volume vaut environ trois fois celle d'une longueur :

$$\Delta V \approx 3\alpha \, V \, \Delta\theta$$

**Ce que cela représente.**

- **Données.** Une barre d'acier de 1 m, $\alpha = 12 \times 10^{-6}$ par °C, chauffée de 10 °C.
- **Méthode.** On multiplie le coefficient, la longueur et l'écart de température.
- **Résultat.** $\Delta L = \alpha \, L \, \Delta\theta = 12 \times 10^{-6} \times 1\,000 \times 10 = 0{,}12$ mm.
- **Interprétation.** L'écart $\Delta\theta$ est le même en degrés Celsius et en kelvins : pas de conversion à faire.

![Coefficients de dilatation linéique et allongement d'une barre de 1 m chauffée de 10 °C : invar 1,2 × 10⁻⁶ par °C, 0,012 mm ; carbure de tungstène 5, 0,05 mm ; acier 12, 0,12 mm ; cuivre 17, 0,17 mm ; aluminium 23, 0,23 mm](img/dil-alpha.svg)

## La contrainte d'une dilatation empêchée

Une pièce bridée garde sa longueur : la loi de Hooke transforme l'allongement empêché en contrainte de compression.

$$\sigma = E \, \frac{\Delta L}{L} = E \, \alpha \, \Delta\theta$$

**Ce que cela représente.**

- **Données.** Un rail d'acier bridé, $E = 210\,000$ MPa, chauffé de 30 °C.
- **Méthode.** On multiplie le module d'Young, le coefficient de dilatation et l'écart de température.
- **Résultat.** $\sigma = E \, \alpha \, \Delta\theta = 210\,000 \times 12 \times 10^{-6} \times 30 = 75{,}6$ MPa.
- **Interprétation.** La contrainte ne dépend pas de la longueur : un rail court bridé souffre autant qu'un rail long.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\alpha$ | coefficient de dilatation linéique, en par °C | acier : $12 \times 10^{-6}$ ; aluminium : $23 \times 10^{-6}$ |
| $L$ | longueur ou diamètre initial | alésage Ø 50 mm |
| $\Delta\theta$ | écart de température, en °C ou en K | de 20 °C à 35 °C : 15 °C |
| $\Delta L$ | allongement | 9 µm sur Ø 50 pour 15 °C |
| $V$, $\Delta V$ | volume et sa variation | réservoir d'huile d'une presse |
| $E$ | module d'Young, en MPa | acier : 210 000 MPa |
| $\sigma$ | contrainte d'une dilatation empêchée, en MPa | 75,6 MPa pour un rail bridé chauffé de 30 °C |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissance et<br/>rendement (fil 3)"] --> N["Dilatation<br/>thermique (Tle)"]
    M["Proportionnalité<br/>(maths)"] --> N
    H["Loi de Hooke<br/>(fil 4)"] --> N
    N --> C["Chaleur et<br/>transferts (BUT)"]
    N --> I["Incertitude thermique<br/>de mesure (BUT)"]
    T["Tolérances<br/>(maths)"] --> I
    click P href "../fil-3-energie-puissance/puissance-rendement.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click H href "../fil-4-matiere-contrainte/hooke-traction.md"
    click C href "chaleur-transferts.md"
    click I href "incertitude-thermique-mesure.md"
    click T href "../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md"
```

Le [fil 3](../fil-3-energie-puissance/puissance-rendement.md) a montré que les pertes d'une machine finissent en chaleur. Ici, cette chaleur change les dimensions des pièces. La relation $\Delta L = \alpha L \Delta\theta$ est une [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ; bloquée, la dilatation rejoint la [loi de Hooke](../fil-4-matiere-contrainte/hooke-traction.md) du fil 4.

Au BUT, le cours [chaleur et transferts](chaleur-transferts.md) explique d'où vient l'écart de température et combien de temps il dure ; l'[incertitude thermique de mesure](incertitude-thermique-mesure.md) chiffre son effet sur le contrôle des [tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md).

# Exemple travaillé

**Un alésage Ø 50 H7 est contrôlé dans l'atelier à 35 °C.** Sa cote est définie à 20 °C, la température de référence des mesures dimensionnelles : de 50,000 à 50,025 mm. La pièce est en acier, $\alpha = 12 \times 10^{-6}$ par °C.

**Étape 1, l'écart de température.**

$$\Delta\theta = \theta - \theta_{20} = 35 - 20 = 15 \text{ °C}$$

**Étape 2, l'agrandissement du diamètre.**

$$\Delta D = \alpha \, D \, \Delta\theta = 12 \times 10^{-6} \times 50 \times 15 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 3, la comparaison avec la tolérance.** La zone de tolérance mesure 25 µm : $9 / 25 = 0{,}36$. La dilatation consomme 36 % de la zone.

Mesuré à 35 °C, l'alésage paraît 9 µm plus grand qu'à 20 °C. Une pièce conforme peut être refusée, ou l'inverse. Deux parades : mesurer pièce et instrument à 20 °C, ou corriger la mesure de 9 µm.

![Écart de diamètre d'un alésage Ø 50 en acier mesuré au-dessus de 20 °C : ΔD = 0,6 µm par °C × (θ − 20) ; à 35 °C, ΔD = 9 µm, soit 36 % de la tolérance de 25 µm](img/dil-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** L'agrandissement du diamètre croît de 0,6 µm par degré au-dessus de 20 °C.
- **Le point orange.** À 35 °C, il vaut 9 µm.
- **Les tirets rouges.** La tolérance H7 mesure 25 µm : un écart de ≈ 42 °C l'avalerait entièrement.
- **Interprétation.** Toutes les cotes d'un dessin sont définies à 20 °C ; une mesure faite à une autre température doit être corrigée.

# Pièges classiques

> **Piège classique** : croire qu'un trou se referme quand le métal chauffe. Tout s'agrandit dans la même proportion, trous compris : c'est le principe du montage par retrait.

> **Piège n°2** : convertir $\Delta\theta$ en kelvins. Un écart de 15 °C est un écart de 15 K : la conversion ne sert que pour une température absolue, par exemple dans la loi du rayonnement.

> **Piège n°3** : dilater une seule des deux pièces d'un ajustement. Un arbre en acier et un alésage en aluminium se dilatent tous les deux, mais pas de la même façon : le jeu change avec la température, selon la différence des coefficients.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le rail bridé

Un rail de guidage en acier de 2 m est fixé rigidement entre deux montants, sans jeu. L'atelier passe de 20 °C à 50 °C. On donne $\alpha = 12 \times 10^{-6}$ par °C et $E = 210\,000$ MPa.

1. De combien le rail s'allongerait-il s'il était libre ?
2. Bridé, quelle contrainte de compression subit-il ?
3. Comparer à la limite élastique d'un acier S235, 235 MPa.

**Solution**

1. $\Delta L = 12 \times 10^{-6} \times 2\,000 \times 30 = 0{,}72$ mm.

2. $\sigma = E \, \Delta L / L = 210\,000 \times 0{,}72 / 2\,000 = 75{,}6$ MPa.

3. $75{,}6 / 235 \approx 0{,}32$ : un tiers de la limite élastique, créé par la seule chaleur. La limite serait atteinte pour $\Delta\theta = 235 / 2{,}52 \approx 93$ °C.

::: demonstration

**Données.** $L = 2\,000$ mm ; $\Delta\theta = 50 - 20 = 30$ °C ; $\alpha = 12 \times 10^{-6}$ par °C ; $E = 210\,000$ MPa ; $R_e = 235$ MPa.

**On cherche.** L'allongement libre $\Delta L$, la contrainte $\sigma$ du rail bridé et le rapport $\sigma / R_e$.

**Raisonnement.** Démonstration directe : des données au résultat, par la loi de dilatation, puis la loi de Hooke.

:::: calcul Allongement libre
- [3] L'allongement vaut :

  $$\Delta L = \alpha \, L \, \Delta\theta$$

- [4] $12 \times 10^{-6} \times 2\,000 \times 30 = 0{,}72$ mm.
- [1] Libre, le rail s'allongerait de 0,72 mm.

::::

:::: calcul Contrainte du rail bridé
- [3] Bridé, l'allongement empêché devient une contrainte :

  $$\sigma = E \, \frac{\Delta L}{L} = E \, \alpha \, \Delta\theta$$

- [4] $210\,000 \times 12 \times 10^{-6} = 2{,}52$ MPa par °C, et $2{,}52 \times 30 = 75{,}6$ MPa.
- [2] Rapport à la limite élastique : $75{,}6 / 235 \approx 0{,}32$.
- [1] Le rail subit 75,6 MPa de compression, un tiers de sa limite élastique.

::::

**Conclusion.** Le rail s'allongerait de 0,72 mm ; bridé, il subit 75,6 MPa, soit ≈ 32 % de la limite élastique d'un S235, atteinte vers 93 °C d'écart.

:::

```python run
ALPHA = 12e-6                   # α, steel, per °C
YOUNG_MODULUS = 210000          # E, in MPa
LENGTH = 2000                   # L, in mm
TEMPERATURE_RISE = 50 - 20      # Δθ, in °C
YIELD_STRENGTH = 235            # Re of an S235 steel, in MPa

free_elongation = ALPHA * LENGTH * TEMPERATURE_RISE
stress_per_degree = YOUNG_MODULUS * ALPHA
stress = stress_per_degree * TEMPERATURE_RISE
yield_ratio = stress / YIELD_STRENGTH
yield_temperature_rise = YIELD_STRENGTH / stress_per_degree
print(f"allongement libre : {free_elongation:.2f} mm")
print(f"contrainte : {stress:.1f} MPa, soit ≈ {100 * yield_ratio:.0f} % de Re")
print(f"Re atteinte pour Δθ ≈ {yield_temperature_rise:.0f} °C")
```

![Contrainte dans un rail d'acier bridé chauffé : σ = E α Δθ = 2,52 MPa par °C ; pour Δθ = 30 °C, σ = 75,6 MPa ; la limite élastique d'un acier S235, 235 MPa, serait atteinte pour Δθ ≈ 93 °C](img/dil-graphe-ex1.svg)

**Sur le graphe.**

- **La droite bleue.** La contrainte croît de 2,52 MPa par degré d'écart.
- **Le point orange.** À 30 °C d'écart, 75,6 MPa.
- **Les tirets rouges.** La limite élastique du S235, atteinte vers 93 °C.
- **Interprétation.** Une structure longue doit pouvoir « respirer » : on prévoit des trous oblongs ou des joints de dilatation.

## Exercice 2 — Corriger une mesure faite à chaud

On contrôle des alésages Ø 50 H7 en acier à 35 °C ; la tolérance, définie à 20 °C, va de 50,000 à 50,025 mm.

1. La pièce A est lue à 50,021 mm. Quelle est sa cote à 20 °C ? Est-elle conforme ?
2. La pièce B est lue à 50,028 mm. Faut-il la refuser ?
3. L'instrument de contrôle, un tampon en acier, est lui aussi à 35 °C. Que se passe-t-il ?

**Solution**

1. La dilatation vaut 9 µm (exemple travaillé). À 20 °C : $50{,}021 - 0{,}009 = 50{,}012$ mm, conforme.

2. À 20 °C : $50{,}028 - 0{,}009 = 50{,}019$ mm. La pièce B est conforme : la refuser sur la mesure brute serait une erreur.

3. Le tampon se dilate du même pourcentage que la pièce. Comparés à la même température, pièce et tampon gardent le même écart qu'à 20 °C : l'effet de la température s'annule presque. Règle d'or : même température pour tout ce que l'on compare.

::: demonstration

**Données.** $D = 50$ mm ; $\Delta\theta = 15$ °C ; $\alpha = 12 \times 10^{-6}$ par °C ; lectures 50,021 et 50,028 mm.

**On cherche.** Les cotes $D_{20}$ des pièces A et B à 20 °C, et leur conformité.

**Raisonnement.** Démonstration directe : on retranche la dilatation calculée par la loi de dilatation, puis on compare aux limites de la tolérance.

:::: calcul Correction des lectures
- [3] La cote à 20 °C vaut la lecture moins la dilatation :

  $$D_{20} = D_{35} - \alpha \, D \, \Delta\theta$$

- [4] $\alpha \, D \, \Delta\theta = 12 \times 10^{-6} \times 50 \times 15 = 0{,}009$ mm.
- [4] Pièce A : $50{,}021 - 0{,}009 = 50{,}012$ mm ; pièce B : $50{,}028 - 0{,}009 = 50{,}019$ mm.
- [1] Les deux cotes à 20 °C sont entre 50,000 et 50,025 mm.

::::

**Tampon.** Un tampon en acier de même diamètre gagne lui aussi $0{,}009$ mm à 35 °C : l'écart entre pièce et tampon est le même qu'à 20 °C.

**Conclusion.** Ramenées à 20 °C, les pièces A et B valent 50,012 et 50,019 mm : toutes deux conformes, alors que B semblait hors tolérance à chaud.

:::

```python run
ALPHA = 12e-6                   # α, steel, per °C
DIAMETER = 50                   # D, in mm
TEMPERATURE_RISE = 35 - 20      # Δθ, in °C
LOWER_LIMIT = 50.000            # smallest diameter at 20 °C, in mm
UPPER_LIMIT = 50.025            # largest diameter at 20 °C, in mm
READINGS = (("A", 50.021), ("B", 50.028))   # diameters read at 35 °C, in mm

correction = ALPHA * DIAMETER * TEMPERATURE_RISE
for part, reading in READINGS:
    size_at_20 = reading - correction
    within = LOWER_LIMIT <= size_at_20 <= UPPER_LIMIT
    verdict = "conforme" if within else "non conforme"
    print(f"pièce {part} : lue {reading:.3f}, "
          f"à 20 °C {size_at_20:.3f} mm -> {verdict}")
```

![Correction des mesures faites à 35 °C : chaque diamètre est diminué de 9 µm ; la pièce A, lue 50,021 mm, vaut 50,012 mm à 20 °C ; la pièce B, lue 50,028 mm hors tolérance, vaut 50,019 mm à 20 °C et est conforme ; tolérance de 50,000 à 50,025 mm](img/dil-graphe-ex2.svg)

**Sur le schéma.**

- **Les points rouges.** Les lectures à 35 °C ; B tombe hors de la bande verte.
- **Les flèches violettes.** La correction de 9 µm ramène chaque lecture à 20 °C.
- **Les points bleus.** Les cotes vraies : toutes deux dans la tolérance.
- **Interprétation.** Sans correction, on aurait mis au rebut une pièce bonne.

## Exercice 3 — Le montage par retrait (exercice pivot : chauffer juste ce qu'il faut)

Une couronne en acier doit être montée sur un arbre de Ø 80,00 mm avec un serrage de 0,04 mm : son alésage mesure 79,96 mm à 20 °C. Pour l'enfiler sans forcer, on veut un jeu de montage de 0,10 mm. On donne $\alpha = 12 \times 10^{-6}$ par °C.

![Montage par retrait : la couronne d'acier, d'alésage 79,96 mm, est chauffée pour s'agrandir au-delà de l'arbre de Ø 80 mm ; elle glisse sur l'arbre avec un jeu de 0,10 mm, puis serre de 0,04 mm en refroidissant](img/dil-montage.svg)

1. De combien l'alésage doit-il s'agrandir ?
2. De combien faut-il chauffer la couronne ? À quelle température ?
3. À quelle température l'alésage égale-t-il juste le diamètre de l'arbre ?

**Solution**

1. Il faut rattraper le serrage puis créer le jeu : $\Delta D = 0{,}04 + 0{,}10 = 0{,}14$ mm.

2. $\Delta\theta = 0{,}14 / (12 \times 10^{-6} \times 79{,}96) \approx 146$ °C : on chauffe la couronne à environ $20 + 146 = 166$ °C. En pratique, on vise 180 à 200 °C pour garder une marge pendant la manutention, sans dépasser la température de revenu de l'acier.

3. $\Delta\theta = 0{,}04 / (12 \times 10^{-6} \times 79{,}96) \approx 42$ °C, soit environ 62 °C.

::: demonstration

**Données.** Alésage à 20 °C : $D = 79{,}96$ mm ; arbre : 80,00 mm ; jeu voulu : 0,10 mm ; $\alpha = 12 \times 10^{-6}$ par °C.

**On cherche.** L'agrandissement $\Delta D$, l'écart de température $\Delta\theta$ et la température de chauffe.

**Raisonnement.** Démonstration directe : des données au résultat, en isolant $\Delta\theta$ dans la loi de dilatation.

:::: calcul Agrandissement nécessaire
- [3] L'alésage doit dépasser l'arbre du jeu voulu :

  $$\Delta D = (80{,}00 - 79{,}96) + 0{,}10$$

- [4] $0{,}04 + 0{,}10 = 0{,}14$ mm.
- [1] L'alésage doit s'agrandir de 0,14 mm.

::::

:::: calcul Température de chauffe
- [3] La loi de dilatation donne $\Delta D = \alpha \, D \, \Delta\theta$ ; on divise les deux membres par $\alpha \, D$, non nul :

  $$\Delta\theta = \frac{\Delta D}{\alpha \, D}$$

- [4] $\alpha \, D = 12 \times 10^{-6} \times 79{,}96 = 9{,}5952 \times 10^{-4} \approx 9{,}60 \times 10^{-4}$ mm par °C, et $\Delta\theta = 0{,}14 / (9{,}5952 \times 10^{-4}) \approx 145{,}9$ °C.
- [2] Température : $20 + 145{,}9 \approx 166$ °C.
- [4] Contact juste : $\Delta\theta = 0{,}04 / (9{,}5952 \times 10^{-4}) \approx 41{,}7$ °C, soit $20 + 41{,}7 \approx 62$ °C.
- [1] Il faut chauffer la couronne à environ 166 °C ; l'alésage égale l'arbre vers 62 °C.

::::

**Conclusion.** L'alésage doit gagner 0,14 mm : on chauffe la couronne d'environ 146 °C, jusqu'à ≈ 166 °C ; dès ≈ 62 °C, elle n'est plus serrée.

:::

```python run
ALPHA = 12e-6                   # α, steel, per °C
BORE = 79.96                    # D, bore diameter at 20 °C, in mm
SHAFT = 80.00                   # shaft diameter, in mm
CLEARANCE = 0.10                # fitting clearance wanted, in mm
REFERENCE_TEMPERATURE = 20      # in °C

interference = SHAFT - BORE
growth = interference + CLEARANCE
growth_per_degree = ALPHA * BORE
heating = growth / growth_per_degree
contact_heating = interference / growth_per_degree
heating_temperature = REFERENCE_TEMPERATURE + heating
contact_temperature = REFERENCE_TEMPERATURE + contact_heating
print(f"agrandissement : {growth:.2f} mm")
print(f"chauffer de ≈ {heating:.0f} °C, soit ≈ {heating_temperature:.0f} °C")
print(f"contact juste à ≈ {contact_temperature:.0f} °C")
```

![Diamètre de l'alésage de la couronne en fonction de la température : 79,96 mm à 20 °C, croissance de ≈ 0,96 µm par °C ; il égale le diamètre de l'arbre, 80,00 mm, à ≈ 62 °C, et atteint 80,10 mm, jeu de 0,10 mm, à ≈ 166 °C](img/dil-graphe-ex3.svg)

**Sur le graphe.**

- **La droite rouge.** Le diamètre de l'alésage croît de ≈ 0,96 µm par degré.
- **Le point noir.** Vers 62 °C, l'alésage égale l'arbre : le serrage a disparu.
- **Le point violet.** Vers 166 °C, le jeu atteint 0,10 mm : on peut monter la couronne.
- **Interprétation.** En refroidissant jusqu'à 20 °C, la couronne revient à 79,96 mm et serre l'arbre de 0,04 mm.

# Ce qu'il faut retenir

- Chauffer un solide agrandit toutes ses dimensions dans la même proportion, trous compris.
  - $\boldsymbol{\Delta L = \alpha \, L \, \Delta\theta}$
- Le volume se dilate environ trois fois plus.
  - $\boldsymbol{\Delta V \approx 3\alpha \, V \, \Delta\theta}$
- Une dilatation empêchée devient une contrainte, indépendante de la longueur.
  - $\boldsymbol{\sigma = E \, \alpha \, \Delta\theta}$
- 1 m d'acier chauffé de 10 °C s'allonge de 0,12 mm : les cotes sont définies à 20 °C, on mesure à 20 °C ou on corrige.
- On compare toujours deux objets à la même température.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un allongement | $\Delta L = \alpha L \Delta\theta$ | Les formules |
| Calculer une variation de volume | $\Delta V \approx 3\alpha V \Delta\theta$ | Les formules |
| Calculer la contrainte d'une pièce bridée | $\sigma = E \alpha \Delta\theta$ | Exercice 1 |
| Corriger une mesure faite à chaud | retrancher $\alpha D \Delta\theta$ | Exercice 2 |
| Choisir une température de montage | $\Delta\theta = \Delta D / (\alpha D)$ | Exercice 3 |

# Ressources et liens

- [Vidéos : la dilatation thermique des solides (YouTube)](https://www.youtube.com/results?search_query=dilatation+thermique+solides+coefficient)
- [Vidéos : montage par retrait, frettage à chaud (YouTube)](https://www.youtube.com/results?search_query=frettage+%C3%A0+chaud+montage+roulement+chauffage)
- [Vidéos : contrainte thermique d'une barre bloquée (YouTube)](https://www.youtube.com/results?search_query=contrainte+thermique+barre+encastr%C3%A9e+dilatation)
- [Vidéos : température de référence 20 °C en métrologie (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+temp%C3%A9rature+de+r%C3%A9f%C3%A9rence+20+%C2%B0C)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
