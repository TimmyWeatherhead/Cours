---
titre: Dilatation thermique
niveau: intermediaire
classe: Terminale
tags: [terminale, dilatation, coefficient de dilatation, allongement, tolérance, montage par retrait, contrainte thermique]
ordre: 1
resume: Chauffer un solide, c'est l'agrandir dans toutes ses dimensions, trous compris. L'allongement ΔL = α L Δθ est proportionnel à la longueur et à l'écart de température ; empêché, il devient une contrainte σ = E α Δθ. Quelques degrés suffisent à dépasser une tolérance d'ajustement : on mesure à 20 °C, ou on corrige.
---

> **Fil rouge 6 (thermique)** · **Point de départ du fil** · **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3 : les pertes chauffent) · outil maths : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [chaleur et transferts thermiques](chaleur-transferts.md) (BUT), puis l'[incertitude thermique de mesure](incertitude-thermique-mesure.md) (BUT)

# Ce que la notion représente

## Chauffer, c'est agrandir

Quand on chauffe un solide, ses atomes vibrent davantage et s'écartent un peu les uns des autres. Toutes les dimensions de la pièce augmentent : longueur, largeur, diamètre, épaisseur. C'est la **dilatation thermique**.

L'effet est minuscule, mais l'atelier travaille au micromètre. Une barre d'acier de 1 m chauffée de 20 °C à 60 °C s'allonge d'environ un demi-millimètre : c'est vingt fois la tolérance d'un ajustement serré.

![Dilatation d'une barre d'acier de 1 m chauffée de 20 °C à 60 °C : elle s'allonge de ΔL = 12 × 10⁻⁶ × 1 000 × 40 = 0,48 mm ; l'allongement est exagéré sur le dessin](img/dil-barre.svg)

L'allongement dépend de trois choses.

```mermaid
flowchart TB
    L["Longueur L<br/>2 fois plus longue :<br/>2 fois plus d'allongement"] --> D["Allongement ΔL"]
    T["Écart de température Δθ<br/>2 fois plus chaud :<br/>2 fois plus d'allongement"] --> D
    A["Matériau : coefficient α<br/>aluminium : 2 fois l'acier"] --> D
```

> **À retenir** : l'allongement est proportionnel à la longueur, à l'écart de température et au coefficient de dilatation du matériau.

::: facile
Quand on chauffe une pièce en métal, elle grandit un peu.
Plus la pièce est longue, plus elle grandit.
Plus on chauffe, plus elle grandit.
Ce phénomène s'appelle la **dilatation**.
:::

## Un trou s'agrandit aussi

La dilatation agrandit toute la pièce dans la même proportion, comme une photo que l'on agrandit. Le trou d'une plaque percée ne se referme pas : il s'agrandit avec le métal qui l'entoure.

C'est le principe du **montage par retrait** : on chauffe une couronne, son alésage s'agrandit, on la glisse sur l'arbre ; en refroidissant, elle serre l'arbre.

![Une plaque percée chauffée : la plaque et son trou s'agrandissent dans la même proportion ; le trou de 40 mm passe à 40 × (1 + α Δθ) ; dessin exagéré](img/dil-trou.svg)

::: facile
Une plaque chaude devient plus grande.
Son trou devient plus grand aussi.
Tout grandit de la même façon.
:::

## La dilatation empêchée

Si la pièce est bridée et ne peut pas s'allonger, la dilatation se transforme en **contrainte** : la pièce pousse sur ses appuis. Un rail fixé rigidement entre deux montants peut ainsi se comprimer, puis flamber. C'est pourquoi les longues structures ont des **joints de dilatation**.

::: facile
Parfois, la pièce est bloquée entre 2 murs.
Elle reste à la même taille.
Alors elle pousse très fort sur les murs.
:::

# Les formules

## Allongement et dilatation volumique

L'allongement d'une longueur $L$ chauffée de $\Delta\theta$ vaut :

$$\Delta L = \alpha \, L \, \Delta\theta$$

Le volume augmente environ trois fois plus vite :

$$\Delta V \approx 3\alpha \, V \, \Delta\theta$$

**Ce que cela représente.**

- **Données.** Une barre d'acier de 1 m, $\alpha = 12 \times 10^{-6}$ par °C, chauffée de 10 °C.
- **Méthode.** On multiplie le coefficient, la longueur et l'écart de température.
- **Résultat.** $\Delta L = 12 \times 10^{-6} \times 1\,000 \times 10 = 0{,}12$ mm.
- **Interprétation.** L'écart $\Delta\theta$ est le même en degrés Celsius et en kelvins : pas de conversion à faire.

![Coefficients de dilatation linéique et allongement d'une barre de 1 m chauffée de 10 °C : invar 1,2 × 10⁻⁶ par °C, 0,012 mm ; carbure de tungstène 5, 0,05 mm ; acier 12, 0,12 mm ; cuivre 17, 0,17 mm ; aluminium 23, 0,23 mm](img/dil-alpha.svg)

## La contrainte d'une dilatation empêchée

Une pièce bridée garde sa longueur : la loi de Hooke transforme l'allongement empêché en contrainte de compression.

$$\sigma = E \, \frac{\Delta L}{L} = E \, \alpha \, \Delta\theta$$

**Ce que cela représente.**

- **Données.** Un rail d'acier bridé, $E = 210\,000$ MPa, chauffé de 30 °C.
- **Méthode.** On multiplie le module d'Young, le coefficient de dilatation et l'écart de température.
- **Résultat.** $\sigma = 210\,000 \times 12 \times 10^{-6} \times 30 = 75{,}6$ MPa.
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

$$\Delta\theta = 35 - 20 = 15 \text{ °C}$$

**Étape 2, l'agrandissement du diamètre.**

$$\Delta D = 12 \times 10^{-6} \times 50 \times 15 = 0{,}009 \text{ mm} = 9 \text{ µm}$$

**Étape 3, la comparaison avec la tolérance.** La zone de tolérance mesure 25 µm : $9 / 25 = 0{,}36$. La dilatation consomme 36 % de la zone.

Mesuré à 35 °C, l'alésage paraît 9 µm plus grand qu'à 20 °C. Une pièce conforme peut être refusée, ou l'inverse. Deux parades : mesurer pièce et instrument à 20 °C, ou corriger la mesure de 9 µm.

![Écart de diamètre d'un alésage Ø 50 en acier mesuré au-dessus de 20 °C : ΔD = 0,6 µm par °C × (θ − 20) ; à 35 °C, ΔD = 9 µm, soit 36 % de la tolérance de 25 µm](img/dil-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** L'agrandissement du diamètre croît de 0,6 µm par degré au-dessus de 20 °C.
- **Le point orange.** À 35 °C, il vaut 9 µm.
- **Les tirets rouges.** La tolérance H7 mesure 25 µm : un écart de 42 °C l'avalerait entièrement.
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

**Conclusion.** Le rail s'allongerait de 0,72 mm ; bridé, il subit 75,6 MPa, soit 32 % de la limite élastique d'un S235, atteinte vers 93 °C d'écart.

:::

```python run
alpha = 12e-6       # acier, par °C
module = 210000     # module d'Young, en MPa
longueur = 2000     # en mm
ecart = 50 - 20     # en °C
limite = 235        # limite élastique du S235, en MPa

allongement = alpha * longueur * ecart
contrainte = module * alpha * ecart
print(f"allongement libre : {allongement:.2f} mm")
print(f"contrainte : {contrainte:.1f} MPa, soit {100 * contrainte / limite:.0f} % de Re")
print(f"Re atteinte pour Δθ = {limite / (module * alpha):.0f} °C")
```

![Contrainte dans un rail d'acier bridé chauffé : σ = E α Δθ = 2,52 MPa par °C ; pour Δθ = 30 °C, σ = 75,6 MPa ; la limite élastique d'un acier S235, 235 MPa, serait atteinte vers Δθ = 93 °C](img/dil-graphe-ex1.svg)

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
alpha, diametre, ecart = 12e-6, 50, 35 - 20
mini, maxi = 50.000, 50.025

correction = alpha * diametre * ecart
for nom, lecture in (("A", 50.021), ("B", 50.028)):
    cote = lecture - correction
    verdict = "conforme" if mini <= cote <= maxi else "non conforme"
    print(f"pièce {nom} : lue {lecture:.3f}, à 20 °C {cote:.3f} mm -> {verdict}")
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

:::: calcul Agrandissement nécessaire
- [3] L'alésage doit dépasser l'arbre du jeu voulu :

  $$\Delta D = (80{,}00 - 79{,}96) + 0{,}10$$

- [4] $0{,}04 + 0{,}10 = 0{,}14$ mm.
- [1] L'alésage doit s'agrandir de 0,14 mm.

::::

:::: calcul Température de chauffe
- [3] On isole $\Delta\theta$ dans la loi de dilatation :

  $$\Delta\theta = \frac{\Delta D}{\alpha \, D}$$

- [4] $\alpha \, D = 12 \times 10^{-6} \times 79{,}96 \approx 9{,}60 \times 10^{-4}$ mm par °C, et $0{,}14 / 9{,}60 \times 10^{-4} \approx 145{,}9$ °C.
- [2] Température : $20 + 145{,}9 \approx 166$ °C.
- [4] Contact juste : $0{,}04 / 9{,}60 \times 10^{-4} \approx 41{,}7$ °C, soit $20 + 41{,}7 \approx 62$ °C.
- [1] Il faut chauffer la couronne à environ 166 °C ; l'alésage égale l'arbre vers 62 °C.

::::

**Conclusion.** L'alésage doit gagner 0,14 mm : on chauffe la couronne d'environ 146 °C, jusqu'à 166 °C ; dès 62 °C, elle n'est plus serrée.

:::

```python run
alpha = 12e-6        # acier, par °C
alesage = 79.96      # diamètre à 20 °C, en mm
arbre = 80.00        # en mm
jeu = 0.10           # jeu de montage voulu, en mm

par_degre = alpha * alesage
chauffe = (arbre - alesage + jeu) / par_degre
contact = (arbre - alesage) / par_degre
print(f"agrandissement : {arbre - alesage + jeu:.2f} mm")
print(f"chauffer de {chauffe:.0f} °C, soit {20 + chauffe:.0f} °C")
print(f"contact juste à {20 + contact:.0f} °C")
```

![Diamètre de l'alésage de la couronne en fonction de la température : 79,96 mm à 20 °C, croissance de 0,96 µm par °C ; il égale le diamètre de l'arbre, 80,00 mm, vers 62 °C, et atteint 80,10 mm, jeu de 0,10 mm, vers 166 °C](img/dil-graphe-ex3.svg)

**Sur le graphe.**

- **La droite rouge.** Le diamètre de l'alésage croît de 0,96 µm par degré.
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
