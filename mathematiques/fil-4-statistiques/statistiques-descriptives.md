---
titre: Statistiques descriptives : moyenne, médiane, écart-type
niveau: debutant
classe: 3ème
tags: [3eme, statistiques, moyenne, médiane, écart-type, contrôle qualité]
ordre: 1
resume: Décrire une série de mesures par quelques nombres : le centre (moyenne, médiane) et la dispersion (étendue, écart-type). C'est le premier outil du contrôle qualité, celui qui permet de comparer deux machines.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Point de départ du fil** · **Sert à** : [probabilités simples](probabilites-simples.md), [loi normale](loi-normale-echantillonnage.md) (l'écart-type devient son paramètre σ), [estimation et tests](estimation-tests-hypothese.md), [MSP et capabilité](msp-capabilite.md), [budget d'incertitude](../fil-7-dimensionnel/incertitude-gum-budget.md) (fil 7)

# Ce que la notion représente

## Résumer une série par deux idées

Quand on contrôle cinq pièces, on obtient cinq nombres : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Personne ne retient une liste. On la résume par deux idées :

- **le centre** : autour de quelle valeur les mesures se regroupent-elles ? C'est le rôle de la **moyenne** et de la **médiane** ;
- **la dispersion** : à quel point les mesures s'écartent-elles de ce centre ? C'est le rôle de l'**étendue** et de l'**écart-type**.

## La moyenne, un point d'équilibre

Posez les cinq mesures comme des masses égales sur une règle graduée. La règle tient en équilibre sur un seul point : la moyenne. À cet endroit, les écarts des mesures placées à gauche compensent exactement ceux des mesures placées à droite.

## La médiane, la valeur du milieu

On range les mesures dans l'ordre, et on prend celle du milieu. La médiane ne regarde que l'**ordre** des valeurs, pas leur grandeur : une mesure aberrante, même énorme, ne la déplace presque pas. La moyenne, elle, est tirée par cette valeur.

## La dispersion : même moyenne ne veut pas dire même qualité

Deux lots peuvent avoir la même moyenne et des qualités très différentes. Le lot 24,98 · 25,00 · 25,02 et le lot 24,80 · 25,00 · 25,20 ont tous deux une moyenne de 25,00 mm ; le second est dix fois plus dispersé. L'**étendue** (plus grande valeur moins plus petite) donne une idée rapide de cette dispersion ; l'**écart-type** la mesure finement, en tenant compte de toutes les valeurs.

```mermaid
flowchart TB
    S["Série de mesures"] --> C["Centre"]
    S --> D["Dispersion"]
    C --> M["Moyenne :<br/>point d'équilibre"]
    C --> E["Médiane :<br/>valeur du milieu"]
    D --> T["Étendue :<br/>max − min"]
    D --> G["Écart-type σ :<br/>écart typique au centre"]
```

> **À retenir** : la moyenne dit **où l'on vise**, l'écart-type dit **à quel point on est régulier**. Pour juger une production, il faut toujours les deux.

# Les formules

## La moyenne

Pour $n$ mesures $x_1, x_2, \ldots, x_n$ :

$$\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n} = \frac{1}{n}\sum_{i=1}^{n} x_i$$

Le symbole $\sum$ (« somme ») se lit : additionner toutes les valeurs $x_i$, de $i = 1$ à $i = n$.

**Ce que cela représente.** Sur le dessin, les cinq diamètres sont posés sur une règle. Les écarts à 25,00 valent −0,03 et −0,01 à gauche, +0,02, +0,01 et +0,01 à droite. À gauche, ils totalisent −0,04 ; à droite, +0,04. La somme des écarts est nulle : la règle tient en équilibre sur 25,00, la moyenne.

![Cinq diamètres posés sur une règle en équilibre sur un triangle placé en 25,00 ; les écarts −0,03 et −0,01 à gauche compensent +0,02, +0,01 et +0,01 à droite](img/desc-equilibre.svg)

## La médiane

On **range** les $n$ valeurs dans l'ordre croissant :

- si $n$ est impair, la médiane est la valeur du rang $\frac{n+1}{2}$ ;
- si $n$ est pair, c'est la moyenne des deux valeurs du milieu, de rangs $\frac{n}{2}$ et $\frac{n}{2} + 1$.

**Ce que cela représente.** Les cinq couples de serrage 8,2 · 7,9 · 8,1 · 12,5 · 8,0 N·m, une fois rangés, laissent deux valeurs de chaque côté de 8,1 : c'est la médiane. La valeur 12,5, très éloignée, tire la moyenne jusqu'à 8,94, alors que quatre mesures sur cinq sont inférieures à 8,3.

![Les cinq couples rangés dans des cases, de 7,9 à 12,5, la case du rang 3 (8,1) en évidence ; sur une droite graduée, la médiane 8,1 reste au milieu du paquet, la moyenne 8,94 est tirée vers la valeur aberrante 12,5](img/desc-mediane.svg)

## L'étendue et l'écart-type

$$\text{étendue} = x_{\max} - x_{\min}$$

$$\sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2}$$

On calcule l'écart de chaque mesure à la moyenne, on l'élève au carré (pour que les écarts négatifs ne compensent plus les positifs), on fait la moyenne de ces carrés, puis on prend la racine carrée pour revenir à l'unité des mesures. La quantité sous la racine, $\sigma^2$, s'appelle la **variance**.

**Ce que cela représente.** Le dessin construit l'écart-type de l'exemple travaillé. Les écarts à la moyenne valent +2, −3, +1, −1 et +1 centièmes de mm. Sur chacun on construit un carré : aires 4, 9, 1, 1 et 1, soit 16 en tout. Le **carré moyen** a pour aire

$$\sigma^2 = \frac{16}{5} = 3{,}2$$

et l'écart-type est son côté :

$$\sigma = \sqrt{3{,}2} \approx 1{,}79 \text{ centième de mm} \approx 0{,}018 \text{ mm}$$

![Cinq carrés construits sur les écarts +2, −3, +1, −1, +1 centièmes, d'aires 4, 9, 1, 1, 1 ; à droite, le carré moyen d'aire 16/5 = 3,2, de côté √3,2 ≈ 1,79 : c'est l'écart-type](img/desc-carres.svg)

**Ce que cela représente aussi.** Le deuxième dessin reprend les deux lots de même moyenne. Le cadre pointillé va de $\bar{x} - \sigma$ à $\bar{x} + \sigma$. Pour le lot A, les écarts sont −0,02, 0 et +0,02 :

$$\sigma_A = \sqrt{\frac{0{,}02^2 + 0 + 0{,}02^2}{3}} \approx 0{,}016 \text{ mm}$$

Pour le lot B, ils sont dix fois plus grands, donc $\sigma_B \approx 0{,}163$ mm : le cadre est dix fois plus large.

![Lot A (24,98 ; 25,00 ; 25,02) et lot B (24,80 ; 25,00 ; 25,20) sur la même droite graduée : même moyenne 25,00, cadre de x̄ − σ à x̄ + σ dix fois plus large pour B (σ ≈ 0,163 mm contre 0,016 mm)](img/desc-lots.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x_i$ | la $i$-ème mesure | un diamètre, un couple de serrage |
| $n$ | nombre de mesures | 5 pièces prélevées |
| $\bar{x}$ | moyenne | la cote autour de laquelle la machine produit |
| médiane | valeur du milieu, après tri | repère qui résiste aux erreurs de saisie |
| étendue | $x_{\max} - x_{\min}$ | dispersion rapide, cartes de contrôle |
| $\sigma$ | écart-type | régularité de la machine |
| $\sigma^2$ | variance | moyenne des carrés des écarts |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Statistiques<br/>descriptives"] --> P["Probabilités<br/>simples"]
    P --> B["Loi binomiale"]
    N --> L["Loi normale :<br/>σ devient un paramètre"]
    B --> L
    L --> E["Estimation, tests<br/>(BUT)"]
    L --> C["MSP, capabilité<br/>(BUT)"]
```

C'est le **premier maillon du fil rouge 4**, celui qui mène au cœur du métier : contrôler une production, décider si une machine est bien réglée, choisir une tolérance. Les [probabilités](probabilites-simples.md) transforment ensuite les fréquences observées en chances de tirer une pièce défectueuse. La [loi normale](loi-normale-echantillonnage.md) reprend la moyenne et l'écart-type comme ses deux paramètres, et explique pourquoi environ 68 % des pièces tombent entre $\bar{x} - \sigma$ et $\bar{x} + \sigma$. Au BUT, [l'estimation](estimation-tests-hypothese.md) dira ce qu'on peut affirmer de toute la production à partir de quelques pièces, et la [capabilité](msp-capabilite.md) comparera directement $6\sigma$ à l'intervalle de tolérance.

# Exemple travaillé

**On contrôle un alésage de diamètre nominal 25 mm sur 5 pièces : 25,02 · 24,97 · 25,01 · 24,99 · 25,01 mm. Calculer la moyenne, la médiane, l'étendue et l'écart-type.**

**Étape 1, la moyenne.** On additionne les cinq mesures et on divise par 5 :

$$\bar{x} = \frac{25{,}02 + 24{,}97 + 25{,}01 + 24{,}99 + 25{,}01}{5}$$

$$\bar{x} = \frac{125{,}00}{5} = 25{,}00 \text{ mm}$$

**Étape 2, la médiane.** On range les valeurs : 24,97 · 24,99 · **25,01** · 25,01 · 25,02. Avec $n = 5$, la médiane est au rang 3 : 25,01 mm.

**Étape 3, l'étendue.**

$$25{,}02 - 24{,}97 = 0{,}05 \text{ mm}$$

**Étape 4, l'écart-type.** Les écarts à la moyenne sont +0,02, −0,03, +0,01, −0,01, +0,01. La somme de leurs carrés vaut

$$0{,}0004 + 0{,}0009 + 0{,}0001 + 0{,}0001 + 0{,}0001 = 0{,}0016$$

donc

$$\sigma = \sqrt{\frac{0{,}0016}{5}} = \sqrt{0{,}00032} \approx 0{,}0179 \text{ mm}$$

**Étape 5, interpréter.** La machine vise juste (moyenne 25,00 mm) et elle est régulière : ses pièces s'écartent typiquement de 0,018 mm de la cote visée.

![Les cinq diamètres sur une droite graduée de 24,96 à 25,03 : moyenne 25,00 (trait plein), médiane 25,01 (pointillé), cadre de x̄ − σ = 24,982 à x̄ + σ = 25,018, étendue de 24,97 à 25,02](img/desc-graphe-ex.svg)

**Sur le graphe.** Chaque point est une pièce (25,01 apparaît deux fois, les points sont empilés). La moyenne, 25,00, est au centre de gravité des points ; la médiane, 25,01, est un peu à droite parce que trois pièces sur cinq sont au-dessus de 25,00. Le cadre de $\bar{x} - \sigma$ à $\bar{x} + \sigma$ (24,982 à 25,018) contient trois pièces sur cinq ; la flèche du bas mesure l'étendue, 0,05 mm.

**Diviser par n ou par n − 1.** Ici, on divise par $n$ pour **décrire** les pièces mesurées. Au BUT, pour **estimer** l'écart-type de toute la production à partir d'un échantillon, on divisera par $n - 1$ (voir [estimation et tests](estimation-tests-hypothese.md)).

# Pièges classiques

> **Piège classique** : calculer la médiane sans **ranger** les valeurs. La médiane de 25,02 · 24,97 · 25,01 n'est pas la deuxième valeur de la liste (24,97), mais la valeur du milieu **après tri** : 25,01.

> **Piège n°2** : croire qu'une même moyenne signifie une même qualité. Deux machines peuvent produire à 25,00 mm de moyenne, l'une avec σ = 0,01 mm, l'autre avec σ = 0,10 mm : la seconde produira des rebuts que la première ne produira jamais.

> **Piège n°3** : mal placer la division dans l'écart-type. On divise la somme des carrés par $n$ **sous** la racine : $\sigma = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n}}$, et non $\frac{\sqrt{\sum (x_i - \bar{x})^2}}{n}$. Sans le carré, la somme des écarts vaudrait toujours 0.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une valeur aberrante

Une visseuse produit des couples de serrage mesurés (N·m) : 8,2 · 7,9 · 8,1 · 12,5 · 8,0.

1. Calculer la moyenne, la médiane et l'étendue.
2. La valeur 12,5 est une erreur de saisie. Recalculer sans elle. Que remarque-t-on ?

**Solution**

1. **Avec les cinq valeurs.**

   $$\bar{x} = \frac{8{,}2 + 7{,}9 + 8{,}1 + 12{,}5 + 8{,}0}{5} = \frac{44{,}7}{5} = 8{,}94 \text{ N·m}$$

   Rangées : 7,9 · 8,0 · **8,1** · 8,2 · 12,5, donc médiane 8,1 N·m. Étendue : $12{,}5 - 7{,}9 = 4{,}6$ N·m.

2. **Sans 12,5.**

   $$\bar{x} = \frac{32{,}2}{4} = 8{,}05 \text{ N·m}$$

   Avec 4 valeurs, la médiane est la moyenne des rangs 2 et 3 :

   $$\frac{8{,}0 + 8{,}1}{2} = 8{,}05 \text{ N·m}$$

   L'étendue tombe à $8{,}2 - 7{,}9 = 0{,}3$ N·m. Une seule valeur aberrante a fait dérailler la moyenne (8,94 au lieu de 8,05) et l'étendue (4,6 au lieu de 0,3), alors que la médiane n'a presque pas bougé (8,1 au lieu de 8,05). **Un grand écart entre moyenne et médiane signale une valeur à vérifier.**

![1. Les cinq couples sur une droite de 7,5 à 13 N·m : médiane 8,1, moyenne 8,94 tirée vers 12,5, étendue 4,6. 2. Les quatre couples restants, à l'échelle agrandie dix fois : moyenne et médiane confondues en 8,05, étendue 0,3](img/desc-graphe-ex1.svg)

**Sur le graphe.** En haut, les quatre bonnes mesures forment un paquet serré autour de 8 N·m, et la valeur 12,5 est isolée à droite : la moyenne (pointillé violet) quitte le paquet, la médiane (trait orange) y reste. En bas, sans l'erreur, on agrandit l'échelle dix fois pour séparer les points : moyenne et médiane tombent toutes deux en 8,05, au milieu des quatre mesures.

## Exercice 2 — Vingt pièces regroupées en tableau

On a mesuré 20 diamètres et regroupé les résultats :

| Diamètre (mm) | 24,97 | 24,98 | 24,99 | 25,00 | 25,01 | 25,02 | 25,03 |
|---|---|---|---|---|---|---|---|
| Effectif | 1 | 2 | 4 | 6 | 4 | 2 | 1 |

1. Calculer la moyenne et la médiane.
2. Calculer l'écart-type (travailler en centièmes de mm, en écart à 25,00).
3. Combien de pièces sont entre $\bar{x} - \sigma$ et $\bar{x} + \sigma$ ?

**Solution**

1. **Moyenne.** Chaque valeur compte autant de fois que son effectif. En écart à 25,00, en centièmes :

   $$1 \times (-3) + 2 \times (-2) + 4 \times (-1) + 6 \times 0 + 4 \times 1 + 2 \times 2 + 1 \times 3 = 0$$

   La somme des écarts est nulle, donc $\bar{x} = 25{,}00$ mm. **Médiane** : avec 20 valeurs, c'est la moyenne des rangs 10 et 11. Les effectifs cumulés valent 1, 3, 7, 13… : les rangs 8 à 13 valent 25,00, donc la médiane est 25,00 mm.

2. **Écart-type.** Somme des carrés des écarts, pondérés par les effectifs :

   $$1 \times 9 + 2 \times 4 + 4 \times 1 + 0 + 4 \times 1 + 2 \times 4 + 1 \times 9 = 42$$

   $$\sigma = \sqrt{\frac{42}{20}} = \sqrt{2{,}1} \approx 1{,}45 \text{ centième} \approx 0{,}0145 \text{ mm}$$

3. **Pièces proches du centre.** L'intervalle va de 24,9855 à 25,0145 mm : il contient les valeurs 24,99, 25,00 et 25,01, soit $4 + 6 + 4 = 14$ pièces sur 20, **70 %**.

```python run
diam = [24.97, 24.98, 24.99, 25.00, 25.01, 25.02, 25.03]
eff = [1, 2, 4, 6, 4, 2, 1]
n = sum(eff)
m = sum(d * e for d, e in zip(diam, eff)) / n
var = sum(e * (d - m) ** 2 for d, e in zip(diam, eff)) / n
s = var ** 0.5
dedans = sum(e for d, e in zip(diam, eff) if abs(d - m) <= s)
print(f"n = {n}, moyenne = {m:.3f} mm, écart-type = {s:.4f} mm")
print(f"entre x̄ − σ et x̄ + σ : {dedans} pièces sur {n} ({dedans / n:.0%})")
```

![Histogramme des 20 diamètres de 24,97 à 25,03 mm, effectifs 1, 2, 4, 6, 4, 2, 1 ; moyenne = médiane = 25,00 ; bande de x̄ − σ = 24,9855 à x̄ + σ = 25,0145 contenant les trois barres vertes (14 pièces)](img/desc-graphe-ex2.svg)

**Sur le graphe.** L'histogramme est symétrique autour de 25,00 : c'est pour cela que moyenne et médiane sont confondues. La bande orange va de $\bar{x} - \sigma$ à $\bar{x} + \sigma$ ; les trois barres vertes qu'elle contient totalisent 14 pièces sur 20, soit 70 %. Cette forme en cloche, et cette proportion proche de 68 %, annoncent la [loi normale](loi-normale-echantillonnage.md).

## Exercice 3 — Quelle machine pour une cote serrée ? (exercice pivot : contrôle qualité)

**Énoncé.** Deux centres d'usinage produisent la même cote, 40,00 mm avec une tolérance de ±0,10 mm (de 39,90 à 40,10 mm). On mesure 5 pièces sur chacun.

- Machine A : 40,02 · 39,97 · 40,01 · 39,99 · 40,01 mm
- Machine B : 40,09 · 39,92 · 40,05 · 39,98 · 40,06 mm

1. Calculer la moyenne, l'étendue et l'écart-type de chaque machine.
2. Les 10 pièces sont-elles conformes ? Cela suffit-il à juger les machines ?
3. En pratique, presque toutes les pièces tombent à moins de $3\sigma$ de la moyenne (on le justifiera avec la [loi normale](loi-normale-echantillonnage.md)). Calculer $\bar{x} - 3\sigma$ et $\bar{x} + 3\sigma$ pour chaque machine et conclure.

![Une cote de 40,00 ± 0,10 mm (de 39,90 à 40,10 mm), produite par deux centres d'usinage A et B ; on mesure 5 pièces sur chacun au pied à coulisse. A : 40,02 ; 39,97 ; 40,01 ; 39,99 ; 40,01. B : 40,09 ; 39,92 ; 40,05 ; 39,98 ; 40,06](img/desc-pivot.svg)

**Solution**

1. **Machine A.** Les mesures sont celles de l'exemple travaillé, décalées de 15 mm :

   $$\bar{x}_A = 40{,}00 \text{ mm} \qquad \text{étendue} = 0{,}05 \text{ mm} \qquad \sigma_A \approx 0{,}018 \text{ mm}$$

   **Machine B.**

   $$\bar{x}_B = \frac{200{,}10}{5} = 40{,}02 \text{ mm} \qquad \text{étendue} = 40{,}09 - 39{,}92 = 0{,}17 \text{ mm}$$

   Écarts à 40,02 : +0,07, −0,10, +0,03, −0,04, +0,04. Somme des carrés :

   $$0{,}0049 + 0{,}0100 + 0{,}0009 + 0{,}0016 + 0{,}0016 = 0{,}0190$$

   $$\sigma_B = \sqrt{\frac{0{,}0190}{5}} = \sqrt{0{,}0038} \approx 0{,}062 \text{ mm}$$

2. **Conformité.** Les 10 pièces sont entre 39,90 et 40,10 : toutes conformes. Mais cela ne suffit pas : les pièces de B frôlent les deux limites (39,92 et 40,09). Les moyennes sont presque égales ; c'est la **dispersion** (σ 3,5 fois plus grand pour B) qui fait la différence.

3. **Zone à ±3σ.**

   $$A : 40{,}00 \pm 3 \times 0{,}018 \text{, de } 39{,}946 \text{ à } 40{,}054 \text{ mm}$$

   $$B : 40{,}02 \pm 3 \times 0{,}062 \text{, de } 39{,}835 \text{ à } 40{,}205 \text{ mm}$$

   La zone de A tient largement dans la tolérance. Celle de B déborde des deux côtés : sur une série, B produira des pièces trop petites **et** trop grandes, même si les 5 premières étaient bonnes.

```python run
from statistics import mean, pstdev
machines = {"A": [40.02, 39.97, 40.01, 39.99, 40.01],
            "B": [40.09, 39.92, 40.05, 39.98, 40.06]}
for nom, x in machines.items():
    m, s = mean(x), pstdev(x)
    bas, haut = m - 3 * s, m + 3 * s
    ok = 39.90 <= bas and haut <= 40.10
    print(f"{nom} : moyenne {m:.3f}, σ {s:.4f}, ±3σ de {bas:.3f} à {haut:.3f} -> {'dans' if ok else 'hors'} tolérance")
```

![Les mesures des machines A et B sur une droite de 39,80 à 40,22 mm, avec les limites de tolérance 39,90 et 40,10 en rouge : la zone x̄ ± 3σ de A (39,946 à 40,054) est dans la tolérance, celle de B (39,835 à 40,205) déborde des deux côtés](img/desc-graphe-ex3.svg)

**Sur le graphe.** Les deux traits rouges sont les limites de tolérance. Les points de A sont groupés autour de 40,00, et leur cadre à ±3σ reste loin des limites. Les points de B sont étalés de 39,92 à 40,09 ; leur cadre à ±3σ traverse les deux traits rouges : c'est là que tomberont les futurs rebuts.

**Décision : on usine la cote 40,00 ± 0,10 sur la machine A (zone à ±3σ de 39,946 à 40,054 mm, dans la tolérance) ; la machine B (σ ≈ 0,062 mm, zone de 39,835 à 40,205 mm) est réservée aux cotes larges et part en contrôle (jeux, usure de broche) avant toute cote serrée.**

# Ce qu'il faut retenir

- Le centre d'une série :
  - $\boldsymbol{\bar{x} = \frac{1}{n}\sum x_i}$ : le point d'équilibre
  - médiane : la valeur du milieu **après tri**, insensible aux valeurs aberrantes
- La dispersion :
  - $\boldsymbol{\text{étendue} = x_{\max} - x_{\min}}$
  - $\boldsymbol{\sigma = \sqrt{\frac{1}{n}\sum (x_i - \bar{x})^2}}$ : le côté du carré moyen des écarts
- Image mentale : la moyenne est le point où la règle tient en équilibre, l'écart-type mesure l'étalement des masses autour.
- En GMP : décrire un lot contrôlé, repérer une erreur de saisie, comparer deux machines.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le centre d'une série | $\bar{x} = \frac{1}{n}\sum x_i$ | Les formules |
| Trouver la valeur du milieu | médiane : trier, prendre le milieu | Les formules |
| Mesurer la dispersion rapidement | étendue = max − min | Les formules |
| Mesurer la dispersion finement | $\sigma = \sqrt{\frac{1}{n}\sum(x_i - \bar{x})^2}$ | Exemple travaillé |
| Repérer une valeur aberrante | comparer moyenne et médiane | Exercice 1 |
| Traiter un tableau d'effectifs | pondérer chaque valeur par son effectif | Exercice 2 |
| Choisir une machine | moyenne **et** dispersion, zone à ±3σ | Exercice 3 |

# Ressources et liens

- [YouTube — moyenne, médiane, étendue (3ème)](https://www.youtube.com/results?search_query=moyenne+m%C3%A9diane+%C3%A9tendue+3%C3%A8me+cours)
- [YouTube — écart-type et variance (seconde)](https://www.youtube.com/results?search_query=%C3%A9cart-type+variance+seconde+cours)
- [YouTube — moyenne pondérée par les effectifs](https://www.youtube.com/results?search_query=moyenne+pond%C3%A9r%C3%A9e+effectifs+statistiques)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
