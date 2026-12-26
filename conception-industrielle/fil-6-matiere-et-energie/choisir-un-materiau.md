---
id: Timmy-IND-MEN-ASHB-002
titre: Choisir un matériau avec un calcul, pas avec une habitude
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, choix d'un matériau, carte d'ashby, indice de performance, rigidité, masse]
metiers: [Conception mécanique et calcul, Méthodes, Outillage]
ordre: 2
resume: Pour alléger une pièce, faut-il passer à l'aluminium ? Sur un tirant, il ne fait presque rien gagner. Sur un bras fléchi, il enlève 40 % de la masse. La réponse dépend de la façon dont la pièce travaille. Ce cours trouve le bon critère par le calcul, le lit sur une carte, puis ajoute le prix, la température et le bon sens.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [traitements thermiques](traitements-thermiques-aciers.md), [contraintes de flexion](../../resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md) (résistance des matériaux), [choix multicritère](../../lycee/technologie-seconde/08-materiaux-avances-choix-multicritere.md) (seconde) · **Sert à** : [bruit dans l'atelier](bruit-atelier.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressource R4.03 « Science des Matériaux » : « Sélection des matériaux, cartes d'Ashby », « Stratégie de sélection des matériaux »

**À la fin de ce cours, vous saurez :**

- dire comment une pièce travaille, et quel critère en découle (exercice 1) ;
- comparer deux matériaux en masse, en taille et en prix (exercices 2 à 4) ;
- éliminer les candidats impossibles (exercice 5) ;
- vérifier qu'un classement résiste à un changement d'avis (exercice 6) ;
- lire une carte à échelle logarithmique (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les valeurs et les prix de ce cours sont des ordres de grandeur, pour s'exercer. Avant de commander, on prend la fiche du fournisseur.

# Ce que la notion représente

## Le match par catégories

Qui est le plus fort, un poids lourd ou un poids léger ? La question n'a de sens qu'à poids égal. En boxe, on compare donc par catégories.

Pour un matériau, c'est pareil. L'acier est trois fois plus rigide que l'aluminium, et trois fois plus lourd. À **masse égale**, qui gagne ? Cela dépend de l'épreuve.

::: facile
L'acier est 3 fois plus rigide.
Il est aussi 3 fois plus lourd.
On compare donc à masse égale.
:::

## Tirer, fléchir, couvrir

![Trois façons de travailler : un tirant étiré, une poutre fléchie, un panneau chargé](img/ashb-epreuves.svg)

**Sur le schéma.**

- **Tirant.** On tire dans l'axe. Toute la matière travaille pareil.
- **Poutre.** On fléchit. La matière loin du milieu travaille plus.
- **Panneau.** La largeur est imposée, et l'on ne choisit que l'épaisseur.
- **Interprétation.** Un matériau léger permet une section plus haute. En flexion, la hauteur compte énormément : le léger prend l'avantage.

::: facile
Tirer : toute la matière travaille.
Plier : le bord travaille plus.
Un matériau léger permet une pièce plus épaisse.
:::

## Trois questions, dans l'ordre

1. **Éliminer.** Supporte-t-il la température, l'eau, le contact avec un aliment ? Un seul « non » suffit.
2. **Classer.** Parmi ceux qui restent, lequel donne la pièce la plus légère, ou la moins chère ?
3. **Vérifier.** Sait-on l'acheter, l'usiner, le souder, le recycler ?

::: facile
D'abord, on élimine.
Ensuite, on classe.
Enfin, on vérifie qu'on sait le fabriquer.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Module de Young $E$ | la rigidité du matériau | acier : 210 GPa |
| Masse volumique $\rho$ | la masse d'un mètre cube | aluminium : 2 700 kg/m³ |
| Indice de performance | le nombre à rendre maximal | $\sqrt{E}/\rho$ |
| Contrainte de choix | une condition obligatoire | tenir 200 °C |
| Carte d'Ashby | un graphe où chaque matériau est une tache | $E$ selon $\rho$ |

::: facile
Indice : la note du matériau pour cette épreuve.
Contrainte : une condition obligatoire.
Carte : un dessin pour comparer d'un coup d'œil.
:::

# Les règles et les outils

## Trouver l'indice d'une poutre

On veut une poutre de longueur $L$, de section carrée, qui fléchit de moins de $\delta$ sous une force $F$. Sa masse la plus petite est proportionnelle à $\dfrac{\rho}{\sqrt{E}}$. On cherche donc le plus grand :

$$M = \frac{\sqrt{E}}{\rho}$$

::: demonstration L'indice d'une poutre rigide

**Données.** La flèche vaut $\delta = \dfrac{F L^3}{k E I}$, où $k$ dépend des appuis ($k = 3$ pour une poutre encastrée d'un côté). Pour un carré de surface $S$, $I = \dfrac{S^2}{12}$.

**On cherche.** La masse $m$ la plus petite qui respecte la flèche, et la part du matériau dans cette masse.

**Raisonnement.** Démonstration directe : on tire la surface de la flèche, puis on la place dans la masse.

:::: calcul Éliminer la surface
- [3] On remplace $I$ : $\delta = \dfrac{12\,F L^3}{k E S^2}$, donc $S = \sqrt{\dfrac{12\,F L^3}{k\,E\,\delta}}$.
- [3] La masse vaut $m = \rho\,L\,S$.
- [4] On sépare ce qui est imposé de ce que l'on choisit.
- [1] On obtient :

  $$m = L\,\sqrt{\frac{12\,F L^3}{k\,\delta}} \times \frac{\rho}{\sqrt{E}}$$

::::

**Conclusion.** La masse est en kilogrammes. Tout le reste étant fixé, la poutre la plus légère a le plus grand $\sqrt{E}/\rho$.

**Source.** [Université de Cambridge (DoITPoMS), optimisation des propriétés des matériaux](https://www.doitpoms.ac.uk/tlplib/optimisation-biomaterials/index.php)

:::

## Les indices les plus utiles

| La pièce | Limitée par la rigidité | Limitée par la résistance |
|---|---|---|
| Tirant | $E/\rho$ | $R_e/\rho$ |
| Poutre, section libre | $E^{1/2}/\rho$ | $R_e^{2/3}/\rho$ |
| Panneau, épaisseur libre | $E^{1/3}/\rho$ | $R_e^{1/2}/\rho$ |

Pour la pièce la **moins chère**, on remplace $\rho$ par $\rho$ multiplié par le prix au kilogramme.

## Cinq matériaux pour s'exercer

| Matériau | $E$ (GPa) | $\rho$ (Mg/m³) | $E/\rho$ | $E^{1/2}/\rho$ | $E^{1/3}/\rho$ |
|---|---|---|---|---|---|
| Acier | 210 | 7,85 | 26,8 | 1,85 | 0,76 |
| Aluminium | 70 | 2,70 | 25,9 | 3,10 | 1,53 |
| Titane | 114 | 4,43 | 25,7 | 2,41 | 1,09 |
| Composite à fibres de carbone | 70 | 1,60 | 43,8 | 5,23 | 2,58 |
| Épicéa, dans le sens des fibres | 11 | 0,45 | 24,4 | 7,37 | 4,94 |

Une surprise : en traction, l'acier, l'aluminium, le titane et le bois se valent presque.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Traitements thermiques<br/>(BAC+2)"] --> C["Choisir un matériau<br/>(BAC+2)"]
    B["Contraintes de flexion<br/>(BAC+1)"] --> C
    C --> D["Bruit dans l'atelier<br/>(BAC+3)"]
```

# Exemple travaillé

**Un bras de 1 m.** Un bras encastré porte 100 N à son bout, et ne doit pas fléchir de plus de 1 mm. Sa section est un carré plein.

**Étape 1, la flèche.** $I = \dfrac{F L^3}{3 E \delta} = \dfrac{100 \times 1}{3 \times E \times 0{,}001}$. Pour l'acier : $1{,}59 \times 10^{-7}$ m⁴.

**Étape 2, le côté.** $a = (12\,I)^{1/4}$, soit 37 mm en acier, et 49 mm en aluminium.

**Étape 3, la masse.** $\rho\,a^2 L$ : 10,8 kg en acier, 6,5 kg en aluminium.

**Étape 4, vérifier avec l'indice.** $10{,}8 \times 1{,}85/3{,}10 = 6{,}4$ kg. L'indice suffisait, à l'arrondi près.

**Étape 5, prendre du recul.** Le bois gagne, avec 2,7 kg. Mais son côté atteint 78 mm, il travaille avec l'humidité, et l'on ne sait pas y tarauder un filetage précis. L'indice classe, et le concepteur décide.

```python run
MATERIALS = {
    "acier": (210e9, 7850),
    "aluminium": (70e9, 2700),
    "titane": (114e9, 4430),
    "carbone": (70e9, 1600),
    "épicéa": (11e9, 450),
}
FORCE, LENGTH, SAG = 100, 1.0, 0.001


def lightest_beam(young, density):
    """Side in mm and mass in kg of a square cantilever."""
    inertia = FORCE * LENGTH ** 3 / (3 * young * SAG)
    side = (12 * inertia) ** 0.25
    return 1000 * side, density * side ** 2 * LENGTH


results = [(lightest_beam(e, rho), name)
           for name, (e, rho) in MATERIALS.items()]
results.sort(key=lambda item: item[0][1])
for (side, mass), name in results:
    print(f"{name:10} côté {side:3.0f} mm, masse {mass:5.1f} kg"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : comparer les modules seuls. **Copie fautive :** « L'acier est trois fois plus rigide, donc meilleur. » **Diagnostic :** on oublie la masse, et la liberté de grossir la pièce. **Correction :** écrire l'indice de l'épreuve.

> **Piège n°2** : garder la même section. **Copie fautive :** « Même pièce en aluminium : trois fois plus légère. » **Diagnostic :** elle fléchit trois fois plus. **Correction :** recalculer la section, puis comparer.

> **Piège n°3** : oublier la forme. **Copie fautive :** « L'acier est éliminé. » **Diagnostic :** un tube en acier bat souvent un carré plein en aluminium. **Correction :** comparer des formes que l'on sait fabriquer.

> **Piège n°4** : lire un composite comme un métal. **Copie fautive :** « 140 GPa dans tous les sens. » **Diagnostic :** la rigidité suit les fibres, et chute en travers. **Correction :** demander la valeur dans le sens de l'effort.

> **Piège n°5** : compter le kilogramme sans l'usinage. **Copie fautive :** « L'acier coûte trois fois moins cher. » **Diagnostic :** sur une pièce très usinée, la matière pèse peu dans le prix. **Correction :** chiffrer la pièce finie.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle épreuve ?

**Difficulté : 1/5**

**Énoncé.** Donnez l'épreuve et l'indice, pour une pièce légère.

1. Le câble d'un pont roulant, qui ne doit pas casser.
2. Une étagère qui ne doit pas s'affaisser, de largeur imposée.
3. Un bras de robot qui doit rester précis.

**Solution**

1. **Tirant, résistance : $R_e/\rho$.**
2. **Panneau, rigidité : $E^{1/3}/\rho$.**
3. **Poutre, rigidité : $E^{1/2}/\rho$.** La précision demande de la rigidité, et non de la résistance.

## Exercice 2 — De l'acier à l'aluminium

**Difficulté : 2/5**

**Énoncé.** On remplace une poutre carrée pleine en acier par une poutre en aluminium, avec la même flèche.

1. Quel est le rapport des masses ?
2. De combien augmente la surface de la section ? Et le côté ?
3. Où cela peut-il gêner ?

**Solution**

1. **0,60.** $1{,}85/3{,}10$. On gagne 40 %.
2. **Surface × 1,73, côté × 1,32.** $\sqrt{210/70} = \sqrt{3}$, puis sa racine.
3. **Le passage.** Un bras 32 % plus haut touche peut-être un carter. Les vis et les roulements changent aussi.

## Exercice 3 — Le tirant têtu

**Difficulté : 3/5**

**Énoncé.** Un tirant de 2 m ne doit pas s'allonger de plus de 1 mm sous 20 kN.

1. Calculez la section en acier, puis sa masse.
2. Faites de même en aluminium.
3. Que retenir ? Quand l'aluminium gagnerait-il vraiment ?

**Solution**

1. **190 mm² et 3,0 kg.** $S = \dfrac{F L}{E\,\Delta L} = \dfrac{20\,000 \times 2}{210 \times 10^9 \times 0{,}001}$.
2. **571 mm² et 3,1 kg.** La section triple, la masse volumique est divisée par trois.
3. **Aucun gain de masse.** Avec un critère de résistance, l'indice $R_e/\rho$ change la donne : un aluminium à 260 MPa donne 96, contre 45 pour un acier à 355 MPa.

## Exercice 4 — Léger, mais à quel prix ?

**Difficulté : 3/5**

**Énoncé.** On prend 1,20 €/kg pour l'acier, 4 €/kg pour l'aluminium et 40 €/kg pour le composite.

1. Avec les masses de l'exemple (10,8 ; 6,5 et 3,8 kg), calculez le prix de matière de chaque bras.
2. Sur une machine, chaque kilogramme gagné économise 5 €. Que choisir ?
3. Dans un avion, il en économise 500. Que choisir ?

**Solution**

1. **13 €, 26 € et 152 €.**
2. **L'aluminium.** Il coûte 13 € de plus, et fait gagner $4{,}3 \times 5 = 21{,}50$ €. Le composite coûte 139 € de plus, pour 35 €.
3. **Le composite.** $7{,}0 \times 500 = 3\,500$ € de gain, pour 139 € de matière en plus, et une fabrication plus chère à chiffrer.

![Coût total de chaque bras selon la valeur d'un kilogramme gagné](img/ashb-ex-prix.svg)

**Sur le graphe.**

- **Droites.** Le prix de matière, plus la valeur de chaque kilogramme transporté.
- **Interprétation.** Le meilleur choix change selon la valeur du kilogramme : acier d'abord, puis aluminium, puis composite.

## Exercice 5 — Le grand tri

**Difficulté : 4/5**

**Énoncé.** Une palette porte des pièces dans une étuve à 200 °C, en atmosphère humide. On hésite entre acier, inox, aluminium, titane, composite à résine époxy ordinaire, bois et nylon.

1. Lesquels éliminez-vous, et pourquoi ?
2. Le budget exclut le titane. Il reste quoi ?
3. La palette est un panneau, qui doit rester plat et léger. Lequel choisir ?
4. Que vérifier avant de commander ?

**Solution**

1. **Bois, nylon et composite ordinaire** : 200 °C les abîme. **Acier nu** : il rouille, sauf protection qui tienne à chaud.
2. **Inox et aluminium.**
3. **L'aluminium.** Son indice $E^{1/3}/\rho$ vaut deux fois celui de l'inox, proche de l'acier.
4. **Sa résistance à 200 °C.** Un aluminium durci perd une grande part de sa résistance dans la durée. On regarde la fiche, et l'on prévoit la dilatation : 23 µm par mètre et par degré.

## Exercice 6 — Une note qui ne tremble pas

**Difficulté : 4/5**

**Énoncé.** On note trois matériaux de 0 à 10.

| | Masse | Prix | Fabrication |
|---|---|---|---|
| Acier | 3 | 10 | 9 |
| Aluminium | 6 | 7 | 8 |
| Composite | 10 | 1 | 4 |

1. Calculez les notes avec les poids 40, 30 et 30 %.
2. Refaites avec 60, 20 et 20 %.
3. Que dire au client ?

**Solution**

1. **6,9 pour l'acier, 6,9 pour l'aluminium et 5,5 pour le composite.** Égalité en tête.
2. **5,6, 6,6 et 7,0.** Le composite passe devant.
3. **Le classement dépend des poids.** On ne cache pas ce résultat. On demande au client ce que vaut vraiment un kilogramme, puis on calcule en euros, comme à l'exercice 4.

## Exercice 7 — La règle sur la carte (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** Une carte d'Ashby place chaque matériau à la position $X = \log \rho$ et $Y = \log E$.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) donne $\log(ab) = \log a + \log b$ et $\log(a^n) = n \log a$.

1. Démontrez que les matériaux de même indice $M = \sqrt{E}/\rho$ sont alignés, et donnez la pente.
2. Quelle est la pente pour un tirant ? Pour un panneau ?
3. On fait glisser la droite de pente 2 qui passe par l'acier. Quels matériaux restent au-dessus ?
4. Pourquoi une échelle logarithmique ?

**Solution**

1. **On prend le logarithme de l'indice.**

::: demonstration

**Données.** $M = \dfrac{E^{1/2}}{\rho}$, avec $E$, $\rho$ et $M$ strictement positifs, et $M$ fixé.

**On cherche.** La relation entre $Y = \log E$ et $X = \log \rho$.

**Raisonnement.** Démonstration directe : on prend le logarithme, puis on isole $Y$.

:::: calcul Une droite sur la carte
- [3] $\log M = \dfrac{1}{2}\,\log E - \log \rho = \dfrac{Y}{2} - X$.
- [4] On multiplie par 2, puis on isole $Y$.
- [1] On reconnaît une droite :

  $$Y = 2X + 2 \log M$$

::::

**Conclusion.** La pente vaut 2, sans unité. Un meilleur indice donne une droite parallèle, placée plus haut.

:::

2. **1 et 3.** $E/\rho$ donne $Y = X + \log M$. $E^{1/3}/\rho$ donne $Y = 3X + 3 \log M$.

3. **Les quatre autres.** Le titane, l'aluminium, le composite et l'épicéa ont tous un indice supérieur à 1,85. Plus ils sont loin de la droite, plus la poutre est légère.

4. **Les valeurs vont du simple au cent-millième.** Une mousse a un module de 0,01 GPa, le diamant de 1 000 GPa. Avec une échelle ordinaire, presque tous les points s'écraseraient dans un coin.

![Carte à échelles logarithmiques du module selon la masse volumique, avec la droite de pente 2 passant par l'acier](img/ashb-ex-carte.svg)

**Sur le graphe.**

- **Droite rouge.** Toutes les poutres aussi légères que celle en acier.
- **Points.** Au-dessus de la droite, on gagne en masse.
- **Interprétation.** On pose une règle, on la fait glisser vers le haut à gauche, et l'on regarde qui sort en dernier.

```python run
from math import log10

MATERIALS = {"acier": (210, 7.85), "aluminium": (70, 2.70),
             "titane": (114, 4.43), "carbone": (70, 1.60),
             "épicéa": (11, 0.45)}
PARTS = {"tirant": 1, "poutre": 2, "panneau": 3}


def height_above_steel(name, slope):
    """Vertical gap on the log map, above the steel line."""
    e0, r0 = MATERIALS["acier"]
    e, r = MATERIALS[name]
    return log10(e / e0) - slope * log10(r / r0)


for part, slope in PARTS.items():
    print(f"{part}, pente {slope} :")
    for name in MATERIALS:
        gap = height_above_steel(name, slope)
        ratio = 10 ** (-gap / slope)
        print(f"  {name:10} masse × {ratio:.2f}"
              .replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Deux propriétés par matériau.
- **Méthode.** On trace $Y = 2X + 2 \log M$.
- **Résultat.** $M = 7{,}37 > 1{,}85$ pour l'épicéa : la poutre est quatre fois plus légère.
- **Interprétation.** Un trait de règle compare cent matériaux en une seconde, et explique pourquoi les premiers avions étaient en bois.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi comparer à masse égale ?
2. Quel indice pour une poutre rigide et légère ?
3. Que fait-on avant de classer ?
4. Que représente une droite sur une carte d'Ashby ?
5. L'acier choisi doit être plus dur. Quel cours lire ?

**Solution**

1. **Un matériau lourd et rigide ne donne pas forcément la meilleure pièce.** À revoir : [Le match par catégories](#le-match-par-categories).
2. **$\sqrt{E}/\rho$.** À revoir : [Trouver l'indice d'une poutre](#trouver-l-indice-d-une-poutre).
3. **On élimine ceux qui ne respectent pas une condition obligatoire.** À revoir : [Trois questions, dans l'ordre](#trois-questions-dans-l-ordre).
4. **Des matériaux de même performance.** À revoir : [Exercice 7](#exercice-7-la-regle-sur-la-carte-exercice-pivot-logarithme).
5. **Les traitements thermiques.** À revoir : [traitements thermiques des aciers](traitements-thermiques-aciers.md).

## L'essentiel

- La façon dont la pièce travaille donne le critère.
- On élimine, on classe, on vérifie.
- En traction, les métaux courants se valent en rigidité par kilogramme.
- En flexion, le léger gagne, si l'on a la place.
- Le prix du kilogramme gagné tranche.
- Trois formules :
  - $\boldsymbol{E/\rho}$ pour un tirant
  - $\boldsymbol{\sqrt{E}/\rho}$ pour une poutre
  - $\boldsymbol{E^{1/3}/\rho}$ pour un panneau
- Image mentale : les catégories de poids en boxe.

# Récapitulatif / antisèche

| Étape | Question | Outil |
|---|---|---|
| Fonction | tirer, fléchir ou couvrir ? | un croquis avec l'effort |
| Condition | que ne faut-il jamais ? | une liste de « non » |
| Objectif | léger, ou pas cher ? | l'indice |
| Liberté | que puis-je changer ? | la section, l'épaisseur |
| Classement | qui est au-dessus de la droite ? | la carte |
| Décision | sait-on le faire, et à quel prix ? | le devis de la pièce finie |

# Ressources et liens

## Sources du cours

- [Université de Cambridge (DoITPoMS), optimisation des propriétés des matériaux](https://www.doitpoms.ac.uk/tlplib/optimisation-biomaterials/index.php) : les indices et les cartes, en anglais.
- [Institut de technologie du Massachusetts (MIT), propriétés de matériaux courants](https://web.mit.edu/course/3/3.11/www/modules/props.pdf) : un tableau de valeurs, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : choix d'un matériau et cartes d'Ashby (YouTube)](https://www.youtube.com/results?search_query=choix+materiau+carte+ashby+indice+de+performance+cours+francais)
- [Comparer des critères et des niveaux](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md) : fixer les conditions obligatoires avec le client.
