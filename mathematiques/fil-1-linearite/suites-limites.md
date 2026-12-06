---
titre: Suites arithmétiques, géométriques et limites
niveau: intermediaire
classe: Terminale
tags: [terminale, suites, arithmétique, géométrique, limites, convergence, algorithme de seuil]
ordre: 4
resume: Ajouter toujours la même quantité ou multiplier toujours par le même nombre : deux escaliers qui décrivent cadences, amortissements et niveaux de cuve. La limite dit si un processus s'envole ou se stabilise, et à quel niveau.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md), [dérivation](derivation-vitesse.md) · **Sert à** : [exponentielle et logarithme](exponentielle-logarithme.md), [intégrales](integrales.md), [équations différentielles](equations-differentielles.md), [boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5)

# Ce que la notion représente

## Une suite, c'est une fonction des entiers

Beaucoup de grandeurs d'atelier ne changent pas en continu, mais **d'une étape à la suivante** : la cadence de l'heure $n$, la valeur d'une machine l'année $n$, le niveau d'une cuve la semaine $n$. Une **suite** est une liste de nombres numérotés $u_0, u_1, u_2, \dots$ : c'est une fonction qui n'est définie que sur les entiers. Son graphe n'est pas une courbe, mais une **série de points** séparés.

On la décrit souvent par la règle qui fait passer d'un terme au suivant (une **relation de récurrence**), à partir du premier terme $u_0$.

## Ajouter toujours la même quantité : la suite arithmétique

Une ligne démarre à 300 pièces/h et gagne 15 pièces/h à chaque heure : 300, 315, 330, 345… On **ajoute** toujours le même nombre $r = 15$, la **raison**. Les points sont alignés : c'est la version « en escalier » d'une fonction affine, avec des marches toutes de même hauteur.

## Multiplier toujours par le même nombre : la suite géométrique

Une cadence de 120 pièces/h augmente de 8 % chaque heure : on **multiplie** par $q = 1{,}08$ à chaque étape. Les marches ne sont plus égales : chaque marche vaut 8 % de la hauteur déjà atteinte, donc elles **grandissent**. À l'inverse, une machine qui perd 12 % de sa valeur par an est multipliée par $q = 0{,}88$ : les marches **rapetissent**, la valeur s'écrase vers 0 sans jamais l'atteindre. C'est la répétition des pourcentages composés du chapitre [proportionnalité](proportionnalite-fonctions.md).

## Où va la suite ? La limite

Pour un processus répété indéfiniment, la question pratique est : **est-ce que ça s'envole, ou est-ce que ça se stabilise ?** Si les termes se rapprochent autant qu'on veut d'un nombre $\ell$, la suite **converge** vers $\ell$, sa **limite**. Sinon, elle **diverge** (par exemple vers $+\infty$).

```mermaid
flowchart TB
    U["Suite uₙ :<br/>une valeur par étape"] --> A["+ r à chaque étape :<br/>arithmétique"]
    U --> G["× q à chaque étape :<br/>géométrique"]
    A --> D1["r > 0 : s'envole<br/>(en ligne droite)"]
    G --> D2["q > 1 : s'envole<br/>(de plus en plus vite)"]
    G --> C["0 < q < 1 :<br/>s'écrase vers 0"]
```

> **À retenir** : arithmétique = **on ajoute** la même raison $r$, escalier aux marches égales ; géométrique = **on multiplie** par la même raison $q$, escalier aux marches proportionnelles à la hauteur. La limite dit où va la suite quand $n$ devient très grand.

# Les formules

## Suite arithmétique

La règle de passage, puis la formule directe (on a ajouté $r$ exactement $n$ fois depuis $u_0$) :

$$u_{n+1} = u_n + r$$

$$u_n = u_0 + n\,r$$

**Ce que cela représente.** Sur le dessin, la cadence $u_n = 300 + 15n$ : chaque marche monte de 15, et les points sont sur une droite de pente 15. À la 6ᵉ heure ($n = 5$, car on part de $n = 0$), $u_5 = 300 + 5 \times 15 = 375$.

![Suite arithmétique u(n) = 300 + 15n pour n de 0 à 5 : 300, 315, 330, 345, 360, 375 ; points alignés, marches toutes de 15](img/suites-arith.svg)

## Suite géométrique

$$u_{n+1} = q \times u_n$$

$$u_n = u_0 \times q^n$$

**Ce que cela représente.** Panneau 1 : $u_n = 120 \times 1{,}08^n$, les marches grandissent (+9,6 au début, +13,1 de $u_4$ à $u_5$) car chacune vaut 8 % d'une hauteur plus grande. Panneau 2 : $V_n = 100\,000 \times 0{,}88^n$, les marches rapetissent (−12 000 la première année, −3 800 la dixième) car chacune vaut 12 % d'une valeur qui a déjà baissé.

![1. u(n) = 120 × 1,08ⁿ pour n de 0 à 8 : marches de plus en plus hautes. 2. V(n) = 100 000 × 0,88ⁿ pour n de 0 à 10 : marches de plus en plus petites, la valeur s'écrase vers 0](img/suites-geom.svg)

## Sommes de termes

Somme des $n$ premiers termes d'une suite arithmétique : le nombre de termes, fois la moyenne du premier et du dernier.

$$u_0 + u_1 + \dots + u_{n-1} = \frac{n\,(u_0 + u_{n-1})}{2}$$

Somme des $n$ premiers termes d'une suite géométrique ($q \neq 1$) :

$$u_0 + u_1 + \dots + u_{n-1} = u_0 \times \frac{1 - q^n}{1 - q}$$

**Ce que cela représente.** Pour la somme arithmétique, on pose l'escalier 2, 3, 4, 5, 6 et le même escalier **retourné** par-dessus (dessin) : chaque colonne fait $2 + 6 = 8$, et il y a 5 colonnes. Les deux escaliers remplissent un rectangle de $5 \times 8 = 40$ ; un seul en vaut la moitié, 20. C'est exactement $\frac{5\,(2 + 6)}{2}$.

![Deux escaliers 2, 3, 4, 5, 6 (bleu) et 6, 5, 4, 3, 2 (orange) emboîtés forment un rectangle de 5 colonnes de hauteur 8, soit 40 ; la somme cherchée est la moitié, 20](img/suites-somme-arith.svg)

## Limites

Pour une suite géométrique $q^n$ :

$$-1 < q < 1 \;\Longrightarrow\; q^n \to 0$$

$$q > 1 \;\Longrightarrow\; q^n \to +\infty$$

Une suite qui mélange les deux gestes, $u_{n+1} = q\,u_n + b$ avec $0 < q < 1$, ne tend pas vers 0 : elle se stabilise au niveau $\ell$ où ce qu'on perd compense ce qu'on ajoute.

$$\ell = q\,\ell + b$$

$$\ell = \frac{b}{1 - q}$$

**Ce que cela représente.** Le dessin montre les trois comportements. $120 \times 1{,}08^n$ s'envole ; $100 \times 0{,}88^n$ s'écrase vers 0 ; le niveau d'une cuve qui perd 4 % par semaine et reçoit 15 L ($u_{n+1} = 0{,}96\,u_n + 15$) se stabilise à

$$\frac{15}{0{,}04} = 375\text{ L}$$

qu'on parte de 500 L (il descend) ou de 200 L (il monte). C'est la suite de l'exercice 3.

![Trois comportements : 1. 120 × 1,08ⁿ diverge vers +∞ ; 2. 100 × 0,88ⁿ converge vers 0 ; 3. u(n+1) = 0,96 u(n) + 15 converge vers 375, en partant de 500 comme de 200](img/suites-limites.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $u_0$ | premier terme | cadence de la première heure |
| $r$ | raison arithmétique : ce qu'on ajoute | +15 pièces/h chaque heure |
| $q$ | raison géométrique : ce par quoi on multiplie | ×1,08 (+8 %), ×0,88 (−12 %) |
| $\ell$ | limite : niveau où la suite se stabilise | niveau d'équilibre d'une cuve |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pourcentages composés :<br/>× 1,08 deux fois"] --> G["Suites géométriques :<br/>× 1,08 n fois"]
    G --> E["Exponentielle :<br/>qⁿ devient eᵏᵗ"]
    G --> L["Limites :<br/>converger, diverger"]
    L --> Q["Équations différentielles :<br/>niveau d'équilibre"]
    G --> B["Boucles de seuil<br/>(fil 5)"]
```

Le chapitre [proportionnalité](proportionnalite-fonctions.md) a montré que +8 % deux fois donnent $\times 1{,}08^2$ ; une suite géométrique, c'est $n$ fois, $\times 1{,}08^n$. Quand le temps devient continu au lieu d'avancer heure par heure, $q^n$ devient $e^{kt}$ : c'est le chapitre [exponentielle et logarithme](exponentielle-logarithme.md).

Le niveau d'équilibre $\ell = \frac{b}{1-q}$ annonce les [équations différentielles](equations-differentielles.md) du BUT, où une température ou une vitesse tend vers un régime permanent. Et chercher « la première étape où la suite passe sous un seuil » est un [algorithme de boucle](../fil-5-algorithmique/algorithmique-boucles.md) du fil 5.

# Exemple travaillé

**Montée en cadence d'une machine.** Une machine produit 120 pièces la première heure ; grâce à la montée en compétence des opérateurs, sa cadence augmente de 8 % par heure. Combien de pièces en 5 heures ?

**Étape 1, reconnaître la suite.** On multiplie par 1,08 à chaque heure : suite géométrique, $u_0 = 120$, $q = 1{,}08$.

$$u_n = 120 \times 1{,}08^n$$

**Étape 2, les cadences heure par heure.** $u_0 = 120$ ; $u_1 = 129{,}6$ ; $u_2 \approx 140{,}0$ ; $u_3 \approx 151{,}2$ ; $u_4 \approx 163{,}3$ pièces.

**Étape 3, la production totale.** Cinq heures, donc cinq termes, de $u_0$ à $u_4$ :

$$S = 120 \times \frac{1 - 1{,}08^5}{1 - 1{,}08}$$

$$S = 120 \times \frac{1 - 1{,}4693}{-0{,}08} \approx 704 \text{ pièces}$$

**Étape 4, comparer.** Sans montée en cadence, on produirait $5 \times 120 = 600$ pièces. Les 8 % par heure rapportent **104 pièces** sur la journée de 5 heures : c'est la valeur chiffrée de la formation.

```python run
u, total = 120, 0
for n in range(5):
    print(f"heure {n + 1} : u{n} = {u:.1f} pièces")
    total += u
    u = u * 1.08
print(f"total sur 5 h : {total:.0f} pièces (contre {5 * 120} sans montée en cadence)")
```

![1. Les cadences u(n) = 120 × 1,08ⁿ pour les heures 1 à 5 (120 ; 129,6 ; 140,0 ; 151,2 ; 163,3), au-dessus du niveau constant de 120 ; le gain de chaque heure est hachuré. 2. La production cumulée : 704 pièces contre 600 au bout de 5 h, soit 104 de plus](img/suites-graphe-ex.svg)

**Sur le graphe.** Panneau 1 : chaque barre est la cadence d'une heure ; la partie hachurée au-dessus de 120 est ce que la formation fait gagner, de plus en plus chaque heure (0 ; 9,6 ; 20,0 ; 31,2 ; 43,3). Additionnées, ces parties valent 104 pièces. Panneau 2 : la production cumulée de la suite géométrique s'écarte peu à peu de la droite $120\,n$, jusqu'à 704 contre 600.

# Pièges classiques

> **Piège classique** : confondre raison ajoutée et raison multipliée. « +8 pièces par heure » est arithmétique ($r = 8$) ; « +8 % par heure » est géométrique ($q = 1{,}08$). Le verbe décide : « ajoute » → arithmétique, « multiplie » ou « augmente de x % » → géométrique.

> **Piège n°2** : se tromper d'indice. Si l'on part de $u_0$, la 6ᵉ heure est $u_5 = u_0 \times q^5$, pas $q^6$. Écrire $u_0$, puis compter les multiplications.

> **Piège n°3** : confondre « converge » et « atteint ». $100\,000 \times 0{,}88^n$ tend vers 0, mais ne vaut jamais 0 : après 12 ans il reste encore 21 567 €. La limite dit **où** l'on va, pas **quand** on y arrive.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Montée en régime d'une ligne

Une ligne démarre à 300 pièces/h et gagne 15 pièces/h chaque heure, pendant 6 heures.

1. Quelle est la cadence pendant la 6ᵉ heure ?
2. Combien de pièces sont produites en 6 heures ?

**Solution**

1. **Suite arithmétique**, $u_0 = 300$, $r = 15$. La 6ᵉ heure est le terme $u_5$ :

   $$u_5 = 300 + 5 \times 15 = 375 \text{ pièces/h}$$

2. **Somme de 6 termes**, de $u_0$ à $u_5$ :

   $$S = \frac{6\,(300 + 375)}{2} = 2\,025 \text{ pièces}$$

   Vérification : $300 + 315 + 330 + 345 + 360 + 375 = 2\,025$ ✓.

![1. Les cadences 300, 315, 330, 345, 360, 375 pièces/h des heures 1 à 6, alignées, marches de 15. 2. La production cumulée : 300, 615, 945, 1290, 1650, 2025 pièces](img/suites-graphe-ex1.svg)

**Sur le graphe.** Panneau 1 : les six barres montent régulièrement de 15 ; leur hauteur moyenne est

$$\frac{300 + 375}{2} = 337{,}5$$

et $6 \times 337{,}5 = 2\,025$. Panneau 2 : la production cumulée monte de plus en plus vite, puisque chaque heure produit 15 pièces de plus que la précédente.

## Exercice 2 — Dépréciation d'un équipement

Un équipement de 100 000 € perd 12 % de sa valeur de revente chaque année.

1. Quelle est sa valeur après 5 ans ? Après 10 ans ?
2. Vers quoi tend cette valeur à long terme ?
3. La comptabilité considère sa valeur nulle après 12 ans. Est-ce cohérent avec le modèle ? Au bout de combien d'années passe-t-il sous 1 % de sa valeur d'achat ?

**Solution**

1. **Suite géométrique** $V_n = 100\,000 \times 0{,}88^n$ :

   $$V_5 = 100\,000 \times 0{,}88^5 \approx 52\,773 \text{ €}$$

   $$V_{10} = 100\,000 \times 0{,}88^{10} \approx 27\,850 \text{ €}$$

2. **Limite.** $0 < 0{,}88 < 1$, donc $0{,}88^n \to 0$ : la valeur tend vers **0 €**.

3. **Après 12 ans**, $V_{12} \approx 21\,567$ € : l'équipement garde encore 22 % de sa valeur, l'arrondi à 0 € n'est pas cohérent avec le modèle. Pour le seuil de 1 % (1 000 €), on cherche le premier $n$ tel que $V_n < 1\,000$ avec un **algorithme de seuil** :

```python run
V, n = 100000, 0
while V >= 1000:
    V = V * 0.88
    n = n + 1
print(f"n = {n} ans : V = {V:.0f} €")
```

   Il faut **37 ans** ($V_{36} \approx 1\,003$ €, $V_{37} \approx 883$ €). La convergence vers 0 est lente.

![La valeur V(n) = 100 000 × 0,88ⁿ pour n de 0 à 40 : 52 773 € à 5 ans, 27 850 € à 10 ans, 21 567 € à 12 ans ; elle passe sous 1 000 € (1 %) à 37 ans](img/suites-graphe-ex2.svg)

**Sur le graphe.** La valeur chute vite les premières années, puis de plus en plus lentement : les points se couchent sur l'axe sans jamais le toucher. À 12 ans, le point est encore nettement au-dessus de zéro (21 567 €) ; la ligne des 1 000 € n'est franchie qu'à 37 ans.

## Exercice 3 — Niveau d'une cuve de fluide de coupe (exercice pivot : maintenance)

**Énoncé.** La cuve centrale de fluide de coupe d'un îlot d'usinage contient 500 L. Chaque semaine, elle perd 4 % de son volume (évaporation et entraînement sur les copeaux), puis le technicien ajoute 15 L de fluide neuf. La pompe a besoin d'**au moins 400 L** pour ne pas aspirer d'air.

![Cuve de fluide de coupe : 500 L au départ, perte de 4 % par semaine (évaporation, copeaux), apport de 15 L par semaine ; niveau minimal de la pompe 400 L](img/suites-cuve.svg)

1. Écrire la relation entre le volume $u_{n+1}$ de la semaine $n + 1$ et le volume $u_n$.
2. Calculer $u_1$ et $u_2$. Vers quel niveau le volume se stabilise-t-il ?
3. À partir de quelle semaine le volume passe-t-il sous 400 L ?
4. Quel apport hebdomadaire minimal $b$ garantit qu'on reste toujours au-dessus de 400 L ? Quel apport programmer ?

**Solution**

1. **Perdre 4 %, c'est multiplier par 0,96 ; puis on ajoute 15.**

   $$u_{n+1} = 0{,}96\,u_n + 15 \qquad u_0 = 500$$

2. **Premiers termes.**

   $$u_1 = 0{,}96 \times 500 + 15 = 495 \text{ L}$$

   $$u_2 = 0{,}96 \times 495 + 15 = 490{,}2 \text{ L}$$

   **Niveau d'équilibre** : le volume où la perte compense l'apport.

   $$\ell = \frac{15}{1 - 0{,}96} = \frac{15}{0{,}04} = 375 \text{ L}$$

   Le volume descend vers 375 L : **sous le minimum de la pompe**.

3. **Algorithme de seuil.**

```python run
u, n = 500, 0
while u >= 400:
    u = 0.96 * u + 15
    n = n + 1
print(f"semaine {n} : u = {u:.1f} L")
```

   Le volume passe sous 400 L à la **semaine 40** ($u_{40} \approx 399{,}4$ L). On peut le vérifier : l'écart au niveau d'équilibre est multiplié par 0,96 chaque semaine, donc $u_n = 375 + 125 \times 0{,}96^n$.

4. **Apport minimal.** Le niveau d'équilibre vaut $\frac{b}{0{,}04}$ ; il faut qu'il soit au moins 400 L.

   $$\frac{b}{0{,}04} \ge 400$$

   $$b \ge 0{,}04 \times 400 = 16 \text{ L par semaine}$$

   Avec 16 L, le volume descend vers 400 L sans jamais passer en dessous, mais sans aucune marge. Avec 18 L, il se stabilise à

   $$\frac{18}{0{,}04} = 450\text{ L}$$

![Volume de la cuve semaine par semaine, de 0 à 80, en partant de 500 L : apport 15 L, il tend vers 375 L et passe sous 400 L à la semaine 40 ; apport 16 L, il tend vers 400 L ; apport 18 L, il tend vers 450 L ; ligne rouge à 400 L, minimum de la pompe](img/suites-graphe-ex3.svg)

**Sur le graphe.** Avec 15 L par semaine (orange), la courbe descend lentement vers 375 L et coupe la ligne des 400 L à la semaine 40 : la panne n'arrive qu'au bout de 9 mois, c'est pourquoi on ne la voit pas venir. Avec 16 L (violet), elle frôle les 400 L par le haut. Avec 18 L (vert), elle se stabilise à 450 L, avec 50 L de marge.

**Décision : on programme un apport de 18 L par semaine, qui stabilise la cuve à 450 L, au lieu des 15 L actuels qui la mèneraient sous le seuil de la pompe en 40 semaines.**

# Ce qu'il faut retenir

- Suite arithmétique : on ajoute $r$ à chaque étape :
  - $\boldsymbol{u_n = u_0 + n\,r}$
  - $\boldsymbol{S = \dfrac{n\,(u_0 + u_{n-1})}{2}}$
- Suite géométrique : on multiplie par $q$ à chaque étape :
  - $\boldsymbol{u_n = u_0 \times q^n}$
  - $\boldsymbol{S = u_0 \times \dfrac{1 - q^n}{1 - q}}$
- Limites d'une suite géométrique :
  - $\boldsymbol{q^n \to 0 \text{ si } -1 < q < 1}$
  - $\boldsymbol{q^n \to +\infty \text{ si } q > 1}$
- Perte en pourcentage plus apport fixe : niveau d'équilibre
  - $\boldsymbol{\ell = \dfrac{b}{1 - q}}$
- Image mentale : l'escalier aux marches égales, et l'escalier aux marches proportionnelles à la hauteur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser « + r à chaque étape » | $u_n = u_0 + n\,r$ | Exercice 1 |
| Modéliser « + t % à chaque étape » | $u_n = u_0 \times q^n$, $q = 1 + \frac{t}{100}$ | Exemple travaillé |
| Totaliser une production | somme arithmétique ou géométrique | Exemple, exercice 1 |
| Savoir si ça s'envole ou s'écrase | comparer $q$ à 1 | Exercice 2 |
| Trouver un niveau d'équilibre | $\ell = \frac{b}{1 - q}$ | Exercice 3 |
| Trouver la première étape sous un seuil | boucle `while` | Exercices 2 et 3 |

# Ressources et liens

- [YouTube — suites arithmétiques et géométriques](https://www.youtube.com/results?search_query=suites+arithm%C3%A9tiques+g%C3%A9om%C3%A9triques+cours)
- [YouTube — limites de suites, terminale](https://www.youtube.com/results?search_query=limites+de+suites+terminale+cours)
- [YouTube — algorithme de seuil, suites](https://www.youtube.com/results?search_query=algorithme+de+seuil+suite+python)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
