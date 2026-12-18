---
id: Timmy-MAT-LIN-SLIM-001
titre: Suites arithmétiques, géométriques et limites
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, suites, arithmétique, géométrique, limites, convergence, algorithme de seuil]
ordre: 5
resume: Ajouter toujours la même quantité ou multiplier toujours par le même nombre : deux escaliers qui décrivent cadences, amortissements et niveaux de cuve. La limite dit si un processus s'envole ou se stabilise, et à quel niveau.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md), [dérivation](derivation-vitesse.md) · **Sert à** : [exponentielle et logarithme](exponentielle-logarithme.md), [intégrales](integrales.md), [équations différentielles](equations-differentielles.md), [boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · suites : raisonnement par récurrence, limite finie ou infinie, suite convergente, divergente, limite de qⁿ, opérations et comparaison, algorithme de seuil · les suites arithmétiques et géométriques et leurs sommes sont au programme de spécialité de première (BO n° 14 du 2 avril 2026)

# Ce que la notion représente

## Une suite, c'est une fonction des entiers

Beaucoup de grandeurs d'atelier ne changent pas en continu, mais **d'une étape à la suivante** : la cadence de l'heure $n$, la valeur d'une machine l'année $n$, le niveau d'une cuve la semaine $n$.

<!-- zone-niveau definition-suite : Seconde → Terminale -->
::: niveau Seconde
Une **suite** est une liste de nombres rangés dans l'ordre et numérotés $u_0, u_1, u_2, \dots$ C'est comme une fonction $n \mapsto u_n$ qui n'accepte que les entiers $0, 1, 2, \dots$ Son graphique n'est pas une courbe, mais des **points séparés**, d'abscisses $0, 1, 2, \dots$

Souvent, une même règle fait passer d'un terme au suivant, à partir de $u_0$ :

$$u_0 = 300 \qquad u_1 = 300 + 15 = 315 \qquad u_2 = 315 + 15 = 330$$

:::

::: niveau Première
Une **suite** $(u_n)$ est une fonction définie sur $\mathbb{N}$ : à chaque entier $n$, elle associe un réel $u_n$, le **terme de rang $n$**. Sa représentation graphique est le **nuage des points** $(n \,;\, u_n)$, et non une courbe.

On la définit de façon **explicite**, par une formule en $n$, ou **par récurrence** : on donne $u_0$ et la règle qui donne $u_{n+1}$ à partir de $u_n$.

$$u_n = 300 + 15n \qquad \text{ou} \qquad u_0 = 300 \text{ et } u_{n+1} = u_n + 15$$

:::

::: niveau Terminale
Une **suite** est une liste de nombres numérotés $u_0, u_1, u_2, \dots$ : une fonction définie seulement sur les entiers. Sa représentation graphique n'est pas une courbe, mais un **nuage de points** séparés, d'abscisses $0, 1, 2, \dots$

On la décrit souvent par la règle qui fait passer d'un terme au suivant (une **relation de récurrence**), à partir du premier terme $u_0$.
:::

::: facile
Certaines grandeurs changent étape par étape.
Par exemple, la valeur d'une machine chaque année.
On écrit les valeurs dans l'ordre : $u_0$, $u_1$, $u_2$…
Cette liste s'appelle une **suite**.
Sur un graphique, on voit des points séparés.
:::

## Ajouter toujours la même quantité : la suite arithmétique

Une ligne démarre à 300 pièces/h et gagne 15 pièces/h à chaque heure : 300, 315, 330, 345… On **ajoute** toujours le même nombre $r = 15$, la **raison**. Les points sont alignés : c'est la version « en escalier » d'une fonction affine.

(Suites arithmétiques et géométriques sont vues en première ; la terminale étudie leurs limites.)

::: facile
Une machine fait 300 pièces par heure.
Chaque heure, elle en fait 15 de plus.
On **ajoute** toujours le même nombre.
Ce nombre s'appelle la **raison**.
C'est une **suite arithmétique**. Ses points forment une droite.
:::

## Multiplier toujours par le même nombre : la suite géométrique

<!-- zone-niveau suite-geometrique : Seconde → Terminale -->
::: niveau Seconde
On **multiplie** maintenant à chaque étape par le même **coefficient multiplicateur** $q$, comme pour les évolutions en pourcentage du chapitre [proportionnalité](proportionnalite-fonctions.md).

Une cadence de 120 pièces/h augmente de 8 % chaque heure :

$$q = 1 + \frac{8}{100} = 1{,}08 \qquad 120 \times 1{,}08 = 129{,}6 \qquad 129{,}6 \times 1{,}08 = 139{,}968$$

Les hausses **grandissent** : $9{,}6$ puis $10{,}368$.

Une machine de 100 000 € perd 12 % de sa valeur par an :

$$q = 1 - \frac{12}{100} = 0{,}88 \qquad 100\,000 \times 0{,}88 = 88\,000 \qquad 88\,000 \times 0{,}88 = 77\,440$$

Les baisses **rapetissent** : 12 000 € puis 10 560 €. La valeur se rapproche de 0 sans jamais l'atteindre.
:::

::: niveau Première
Une suite est **géométrique** de raison $q$ si l'on passe d'un terme au suivant en multipliant par $q$ : $u_{n+1} = q \times u_n$, d'où $u_n = u_0 \times q^n$.

- **$q = 1{,}08$ (+8 % par heure).** $u_n = 120 \times 1{,}08^n$ ; comme $u_0 > 0$ et $q > 1$, la suite est croissante et ses marches **grandissent**.
- **$q = 0{,}88$ (−12 % par an).** $V_n = 100\,000 \times 0{,}88^n$ ; comme $0 < q < 1$, la suite est décroissante, ses marches **rapetissent** et la valeur s'écrase vers 0.

C'est la répétition des pourcentages composés du chapitre [proportionnalité](proportionnalite-fonctions.md).
:::

::: niveau Terminale
On **multiplie** maintenant à chaque étape par un même nombre $q$ :

- **$q = 1{,}08$.** Une cadence de 120 pièces/h augmente de 8 % chaque heure : chaque marche vaut 8 % de la hauteur déjà atteinte, donc les marches **grandissent**.
- **$q = 0{,}88$.** Une machine perd 12 % de sa valeur par an : les marches **rapetissent**, la valeur s'écrase vers 0 sans jamais l'atteindre.

C'est la répétition des pourcentages composés du chapitre [proportionnalité](proportionnalite-fonctions.md).
:::

::: facile
Cette fois, on **multiplie** toujours par le même nombre $q$.
C'est une **suite géométrique**.
Si $q$ est plus grand que 1, les valeurs grandissent de plus en plus vite.
Si $q$ est entre 0 et 1, les valeurs se rapprochent de 0.
:::

## Où va la suite ? La limite

Pour un processus répété indéfiniment, la question pratique est : **est-ce que ça s'envole, ou est-ce que ça se stabilise ?**

<!-- zone-niveau limite-suite : Seconde → Terminale -->
::: niveau Seconde
On calcule les termes pour des rangs $n$ de plus en plus grands. Pour la valeur de la machine, $V_n = 100\,000 \times 0{,}88^n$ :

$$V_5 \approx 52\,773 \qquad V_{10} \approx 27\,850 \qquad V_{37} \approx 883 < 1\,000$$

Les valeurs se rapprochent de 0 autant qu'on veut. Pour la cadence $120 \times 1{,}08^n$, au contraire, les valeurs grandissent sans fin. En terminale, on dira que la première suite **converge** vers sa **limite** 0 et que la seconde **diverge**.
:::

::: niveau Première
On observe les termes quand $n$ devient grand, au tableur ou avec un algorithme : c'est une **approche intuitive** de la limite.

- **Limite finie.** Si les termes $u_n$ deviennent aussi proches qu'on veut d'un réel $\ell$, la suite **tend vers** $\ell$. Exemple : $100\,000 \times 0{,}88^n$ tend vers 0.
- **Limite infinie.** Si les termes finissent par dépasser n'importe quel nombre, la suite tend vers $+\infty$. Exemple : $120 \times 1{,}08^n$.

Les définitions précises sont étudiées en terminale.
:::

::: niveau Terminale
- **Convergence.** La suite $(u_n)$ **converge** vers un réel $\ell$, sa **limite**, si tout intervalle ouvert contenant $\ell$ contient tous les termes $u_n$ à partir d'un certain rang. On note $\lim\limits_{n \to +\infty} u_n = \ell$.
- **Divergence.** Une suite qui ne converge pas **diverge** : elle peut tendre vers $+\infty$ (tout intervalle $]A \,; +\infty[$ contient tous les termes à partir d'un certain rang) ou n'avoir aucune limite.
:::

```mermaid
flowchart TB
    U["Suite uₙ :<br/>une valeur par étape"] --> A["+ r à chaque étape :<br/>arithmétique"]
    U --> G["× q à chaque étape :<br/>géométrique"]
    A --> D1["r > 0 : s'envole<br/>(en ligne droite)"]
    G --> D2["q > 1 : s'envole<br/>(de plus en plus vite)"]
    G --> C["0 < q < 1 :<br/>s'écrase vers 0"]
```

> **À retenir** : arithmétique = **on ajoute** la même raison $r$, escalier aux marches égales ; géométrique = **on multiplie** par la même raison $q$, escalier aux marches proportionnelles à la hauteur. La limite dit où va la suite quand $n$ devient très grand.

::: facile
On regarde la suite très loin.
Parfois, les valeurs se rapprochent d'un nombre.
Ce nombre s'appelle la **limite**.
On dit que la suite **converge**.
Parfois, les valeurs grandissent sans fin.
On dit que la suite **diverge**.
:::

# Les formules

## Suite arithmétique

La règle de passage, puis la formule directe (on a ajouté $r$ exactement $n$ fois depuis $u_0$) :

$$u_{n+1} = u_n + r$$

$$u_n = u_0 + n\,r$$

**Ce que cela représente.**

- **Données.** La cadence $u_n = 300 + 15n$, de premier terme $u_0 = 300$ et de raison $r = 15$.
- **Méthode.** La 6ᵉ heure correspond à $n = 5$, car on part de $n = 0$ ; on applique $u_n = u_0 + n\,r$.
- **Résultat.** $u_5 = 300 + 5 \times 15 = 375$.
- **Interprétation.** Chaque marche monte de 15 : les points sont sur une droite de pente 15 (dessin).

![Suite arithmétique u(n) = 300 + 15n pour n de 0 à 5 : 300, 315, 330, 345, 360, 375 ; points alignés, marches toutes de 15](img/suites-arith.svg)

## Suite géométrique

$$u_{n+1} = q \times u_n$$

$$u_n = u_0 \times q^n$$

**Ce que cela représente.**

- **Données.** Panneau 1 : $u_n = 120 \times 1{,}08^n$. Panneau 2 : $V_n = 100\,000 \times 0{,}88^n$.
- **Méthode.** Chaque marche vaut $u_{n+1} - u_n = (q - 1)\,u_n$ : une part fixe de la hauteur atteinte.
- **Résultat.** Panneau 1 : $u_1 - u_0 = 0{,}08 \times 120 = 9{,}6$, puis $u_5 - u_4 \approx 13{,}1$. Panneau 2 : $V_1 - V_0 = -0{,}12 \times 100\,000 = -12\,000$, puis $V_{10} - V_9 \approx -3\,800$.
- **Interprétation.** Les marches grandissent quand $q > 1$ et rapetissent quand $0 < q < 1$.

![1. u(n) = 120 × 1,08ⁿ pour n de 0 à 8 : marches de plus en plus hautes. 2. V(n) = 100 000 × 0,88ⁿ pour n de 0 à 10 : marches de plus en plus petites, la valeur s'écrase vers 0](img/suites-geom.svg)

## Sommes de termes

Somme des $n$ premiers termes d'une suite arithmétique : le nombre de termes, fois la moyenne du premier et du dernier.

$$u_0 + u_1 + \dots + u_{n-1} = \frac{n\,(u_0 + u_{n-1})}{2}$$

Somme des $n$ premiers termes d'une suite géométrique ($q \neq 1$) :

$$u_0 + u_1 + \dots + u_{n-1} = u_0 \times \frac{1 - q^n}{1 - q}$$

**Ce que cela représente.**

- **Données.** L'escalier 2, 3, 4, 5, 6 et le même escalier **retourné** par-dessus (dessin).
- **Méthode.** Chaque colonne fait $2 + 6 = 8$, et il y a 5 colonnes : les deux escaliers remplissent un rectangle.
- **Résultat.** Le rectangle vaut $5 \times 8 = 40$ ; un seul escalier en vaut la moitié :

  $$2 + 3 + 4 + 5 + 6 = \frac{5\,(2 + 6)}{2} = 20$$

- **Interprétation.** C'est la formule : nombre de termes × moyenne du premier et du dernier.

![Deux escaliers 2, 3, 4, 5, 6 (bleu) et 6, 5, 4, 3, 2 (orange) emboîtés forment un rectangle de 5 colonnes de hauteur 8, soit 40 ; la somme cherchée est la moitié, 20](img/suites-somme-arith.svg)

## Limites

Pour une suite géométrique $q^n$ :

$$-1 < q < 1 \;\Longrightarrow\; q^n \to 0$$

$$q > 1 \;\Longrightarrow\; q^n \to +\infty$$

Une suite qui mélange les deux gestes, $u_{n+1} = q\,u_n + b$ avec $0 < q < 1$ (on dit **arithmético-géométrique**), ne tend pas vers 0 : elle se stabilise au niveau $\ell$ où ce qu'on perd compense ce qu'on ajoute. Ce niveau est le seul nombre qui vérifie :

$$\ell = q\,\ell + b$$

$$\ell = \frac{b}{1 - q}$$

Pour le prouver, on étudie la **suite auxiliaire** $v_n = u_n - \ell$ : elle vérifie $v_{n+1} = q\,v_n$, donc elle est géométrique et $v_n = v_0\,q^n \to 0$. Ainsi $u_n = \ell + (u_0 - \ell)\,q^n$ tend vers $\ell$ (démonstration de l'exercice 6).

**Ce que cela représente.**

- **Données.** Trois suites : $120 \times 1{,}08^n$ ; $100 \times 0{,}88^n$ ; le niveau d'une cuve qui perd 4 % par semaine et reçoit 15 L, $u_{n+1} = 0{,}96\,u_n + 15$.
- **Méthode.** On applique les limites de $q^n$ et, pour la cuve, $\ell = \dfrac{b}{1 - q}$ avec $b = 15$ et $q = 0{,}96$.
- **Résultat.** La première tend vers $+\infty$, la deuxième vers 0, et la cuve vers :

  $$\ell = \frac{15}{1 - 0{,}96} = \frac{15}{0{,}04} = 375 \text{ L}$$

- **Interprétation.** La cuve se stabilise à 375 L, qu'on parte de 500 L (elle descend) ou de 200 L (elle monte) : c'est la suite de l'exercice 6.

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

$$S \approx 120 \times \frac{1 - 1{,}4693}{-0{,}08} \approx 704 \text{ pièces}$$

**Étape 4, comparer.** Sans montée en cadence, on produirait $5 \times 120 = 600$ pièces. Les 8 % par heure rapportent **104 pièces** sur la journée de 5 heures : c'est la valeur chiffrée de la formation.

```python run
FIRST_RATE = 120      # parts in the first hour
GROWTH_FACTOR = 1.08  # +8 % per hour
HOURS = 5

rate = FIRST_RATE
total = 0
for hour in range(HOURS):
    print(f"heure {hour + 1} : u{hour} = {rate:.1f} pièces")
    total += rate
    rate *= GROWTH_FACTOR
flat_total = HOURS * FIRST_RATE
print(f"total sur {HOURS} h : {total:.0f} pièces "
      f"(contre {flat_total} sans montée en cadence)")
```

![1. Les cadences u(n) = 120 × 1,08ⁿ pour les heures 1 à 5 (120 ; 129,6 ; 140,0 ; 151,2 ; 163,3), au-dessus du niveau constant de 120 ; le gain de chaque heure est hachuré. 2. La production cumulée : 704 pièces contre 600 au bout de 5 h, soit 104 de plus](img/suites-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Chaque barre est la cadence $u_n = 120 \times 1{,}08^n$ d'une heure ; la partie hachurée au-dessus de 120 est le gain : 0 ; 9,6 ; 20,0 ; 31,2 ; 43,3.
- **Somme des gains.** $0 + 9{,}6 + 20{,}0 + 31{,}2 + 43{,}3 \approx 104$ pièces.
- **Panneau 2.** La production cumulée s'écarte peu à peu de la droite $120\,n$ : $704 = 600 + 104$ au bout de 5 h.
- **Interprétation.** La formation fait gagner de plus en plus chaque heure.

# Pièges classiques

> **Piège classique** : confondre raison ajoutée et raison multipliée. « +8 pièces par heure » est arithmétique ($r = 8$) ; « +8 % par heure » est géométrique ($q = 1{,}08$). Le verbe décide : « ajoute » → arithmétique, « multiplie » ou « augmente de x % » → géométrique.

> **Piège n°2** : se tromper d'indice. Si l'on part de $u_0$, la 6ᵉ heure est $u_5 = u_0 \times q^5$, pas $q^6$. Écrire $u_0$, puis compter les multiplications.

> **Piège n°3** : confondre « converge » et « atteint ». $100\,000 \times 0{,}88^n$ tend vers 0, mais ne vaut jamais 0 : après 12 ans il reste encore 21 567 €. La limite dit **où** l'on va, pas **quand** on y arrive.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Montée en régime d'une ligne

**Difficulté : 1/5**

Une ligne démarre à 300 pièces/h et gagne 15 pièces/h chaque heure, pendant 6 heures.

1. Quelle est la cadence pendant la 6ᵉ heure ?
2. Combien de pièces sont produites en 6 heures ?

**Solution**

1. **Suite arithmétique**, $u_0 = 300$, $r = 15$. La 6ᵉ heure est le terme $u_5$ :

   $$u_5 = 300 + 5 \times 15 = 375 \text{ pièces/h}$$

2. **Somme de 6 termes**, de $u_0$ à $u_5$ :

   $$S = \frac{6\,(300 + 375)}{2} = 2\,025 \text{ pièces}$$

   Vérification : $300 + 315 + 330 + 345 + 360 + 375 = 2\,025$ ✓.

::: demonstration

**Données.** $u_0 = 300$ pièces/h, gain de 15 pièces/h chaque heure, 6 heures.

**On cherche.** $u_5$ et la somme $u_0 + \dots + u_5$.

**Raisonnement.** Démonstration directe : on reconnaît une suite arithmétique, puis on applique la formule de la somme de termes consécutifs.

**Étape 1.** On passe d'une heure à la suivante en ajoutant 15 : $u_{n+1} = u_n + 15$, donc $(u_n)$ est arithmétique de raison $r = 15$ et $u_n = 300 + 15n$.

**Étape 2.** La 6ᵉ heure correspond à $n = 5$ :

$$u_5 = 300 + 15 \times 5 = 375$$

**Étape 3.** La somme de termes consécutifs d'une suite arithmétique vaut le nombre de termes fois la moyenne du premier et du dernier :

$$u_0 + \dots + u_5 = 6 \times \frac{300 + 375}{2} = 3 \times 675 = 2\,025$$

**Conclusion.** La cadence de la 6ᵉ heure est 375 pièces/h et la ligne produit 2 025 pièces en 6 heures.

:::

```python run
FIRST_RATE = 300  # parts per hour
STEP = 15         # parts per hour gained each hour
HOURS = 6

rates = [FIRST_RATE + STEP * n for n in range(HOURS)]
last_rate = rates[-1]
formula_total = HOURS * (rates[0] + last_rate) // 2
print("cadences :", rates)
print("u5 =", last_rate, " somme =", sum(rates), " formule :", formula_total)
```

![1. Les cadences 300, 315, 330, 345, 360, 375 pièces/h des heures 1 à 6, alignées, marches de 15. 2. La production cumulée : 300, 615, 945, 1290, 1650, 2025 pièces](img/suites-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Les six barres montent régulièrement de 15 ; leur hauteur moyenne est la moyenne de la première et de la dernière :

  $$\frac{300 + 375}{2} = 337{,}5$$

- **Total.** Six heures à 337,5 pièces/h en moyenne : $6 \times 337{,}5 = 2\,025$ pièces.
- **Panneau 2.** La production cumulée monte de plus en plus vite : chaque heure produit 15 pièces de plus que la précédente.
- **Interprétation.** Le total se lit comme une aire : nombre d'heures × hauteur moyenne.

## Exercice 2 — Production d'une nouvelle ligne sur un an

**Difficulté : 2/5**

Une nouvelle ligne produit 2 000 pièces le premier mois, puis 5 % de plus chaque mois que le mois précédent. On note $p_n$ la production du mois $n$, avec $p_1 = 2\,000$.

1. Quelle est la nature de la suite $(p_n)$ ? Exprimer $p_n$ en fonction de $n$.
2. Combien de pièces la ligne produit-elle le 12ᵉ mois ?
3. Combien de pièces produit-elle en tout sur les 12 premiers mois ?

**Solution**

1. **Multiplier par le même nombre.** Ajouter 5 %, c'est multiplier par $1{,}05$ : $(p_n)$ est géométrique de raison $q = 1{,}05$ et de premier terme $p_1 = 2\,000$, donc $p_n = 2\,000 \times 1{,}05^{\,n-1}$.

2. **Le 12ᵉ mois.**

   $$p_{12} = 2\,000 \times 1{,}05^{11} \approx 3\,421 \text{ pièces}$$

3. **Somme de termes géométriques.**

   $$p_1 + \dots + p_{12} = 2\,000 \times \frac{1 - 1{,}05^{12}}{1 - 1{,}05} \approx 31\,834 \text{ pièces}$$

   Sans la hausse, on aurait produit $12 \times 2\,000 = 24\,000$ pièces : la progression apporte près de 7 800 pièces de plus.

::: demonstration

**Données.** $p_1 = 2\,000$ et $p_{n+1} = 1{,}05\,p_n$ pour tout $n \ge 1$.

**On cherche.** L'expression de $p_n$, la valeur de $p_{12}$ et la somme $S = p_1 + \dots + p_{12}$.

**Raisonnement.** Démonstration directe : on reconnaît une suite géométrique, puis on applique la formule de la somme de ses premiers termes.

**Étape 1.** Chaque terme s'obtient en multipliant le précédent par $1{,}05$ : la suite est géométrique de raison $q = 1{,}05$, et $p_n = p_1 \times q^{\,n-1} = 2\,000 \times 1{,}05^{\,n-1}$.

**Étape 2.** Pour $n = 12$ :

$$p_{12} = 2\,000 \times 1{,}05^{11} \approx 3\,420{,}68$$

**Étape 3.** La somme des 12 premiers termes d'une suite géométrique de raison $q \neq 1$ vaut premier terme fois $\dfrac{1 - q^{12}}{1 - q}$ :

$$S = 2\,000 \times \frac{1 - 1{,}05^{12}}{1 - 1{,}05} \approx 31\,834{,}25$$

**Conclusion.** $p_n = 2\,000 \times 1{,}05^{\,n-1}$ ; la ligne produit environ 3 421 pièces le 12ᵉ mois et environ 31 834 pièces sur l'année.

:::

```python run
production = [2000 * 1.05 ** (n - 1) for n in range(1, 13)]
print(f"12e mois : {production[-1]:.2f} pièces")
print(f"total sur 12 mois : {sum(production):.2f} pièces")
formule = 2000 * (1 - 1.05 ** 12) / (1 - 1.05)
print(f"formule de la somme : {formule:.2f} pièces")
```

![Douze barres de production, de 2 000 pièces le premier mois à 3 421 pièces le 12ᵉ mois, chaque barre valant 1,05 fois la précédente](img/suites-production.svg)

**Sur le graphe.**

- **Barres.** Chaque barre vaut 1,05 fois la précédente : elles montent un peu plus à chaque mois.
- **Première et dernière.** 2 000 pièces le premier mois, environ 3 421 le 12ᵉ.
- **Somme.** L'aire totale des barres représente les 31 834 pièces de l'année.
- **Interprétation.** Une croissance de 5 % par mois fait presque doubler la production en un an.

## Exercice 3 — Dépréciation d'un équipement

**Difficulté : 3/5**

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
INITIAL_VALUE = 100_000  # euros
KEPT_FRACTION = 0.88     # -12 % per year
THRESHOLD = 1_000        # 1 % of the purchase value, in euros

value, years = INITIAL_VALUE, 0
while value >= THRESHOLD:  # ends: 0 < KEPT_FRACTION < 1
    value *= KEPT_FRACTION
    years += 1
print(f"n = {years} ans : V = {value:.0f} €")
```

   Il faut **37 ans** ($V_{36} \approx 1\,003$ €, $V_{37} \approx 883$ €). La convergence vers 0 est lente.

::: demonstration

**Données.** $V_0 = 100\,000$ €, perte de 12 % par an.

**On cherche.** $V_5$, $V_{10}$, la limite de $(V_n)$ et le premier $n$ tel que $V_n < 1\,000$.

**Raisonnement.** Démonstration directe : on reconnaît une suite géométrique de raison comprise entre −1 et 1, puis le logarithme résout l'inéquation.

**Étape 1.** Perdre 12 %, c'est multiplier par $1 - 0{,}12 = 0{,}88$ : $V_{n+1} = 0{,}88\,V_n$, donc $(V_n)$ est géométrique de raison $0{,}88$ et $V_n = 100\,000 \times 0{,}88^n$. La calculatrice donne $0{,}88^5 \approx 0{,}52773$ et $0{,}88^{10} \approx 0{,}27850$, d'où $V_5 \approx 52\,773$ et $V_{10} \approx 27\,850$.

**Étape 2.** Comme $-1 < 0{,}88 < 1$, $\lim\limits_{n \to +\infty} 0{,}88^n = 0$, et par produit par $100\,000$ :

$$\lim_{n \to +\infty} V_n = 0$$

**Étape 3.** On cherche $n$ tel que :

$$100\,000 \times 0{,}88^n < 1\,000$$

On divise les deux membres par $100\,000$, positif :

$$0{,}88^n < 0{,}01$$

La fonction $\ln$ est strictement croissante sur $]0 \,; +\infty[$ : elle conserve l'ordre. Avec $\ln(q^n) = n \ln q$ :

$$n\,\ln(0{,}88) < \ln(0{,}01)$$

On divise par $\ln(0{,}88)$, qui est **négatif** : le sens de l'inégalité change.

$$n > \frac{\ln(0{,}01)}{\ln(0{,}88)} \approx 36{,}02$$

$n$ est un entier, donc le premier qui convient est $n = 37$.

**Conclusion.** $V_5 \approx 52\,773$ €, $V_{10} \approx 27\,850$ € ; la valeur tend vers 0 sans l'atteindre ($V_{12} \approx 21\,567$ €) et passe sous 1 000 € à partir de $n = 37$ ans.

:::

```python run
from math import floor, log

INITIAL_VALUE = 100_000  # euros
KEPT_FRACTION = 0.88     # -12 % per year
THRESHOLD_RATIO = 0.01   # 1 % of the purchase value


def value(years):
    """Resale value in euros after the given number of years."""
    return INITIAL_VALUE * KEPT_FRACTION**years


bound = log(THRESHOLD_RATIO) / log(KEPT_FRACTION)
first_year = floor(bound) + 1
print("V5 =", round(value(5)), " V10 =", round(value(10)),
      " V12 =", round(value(12)))
year_before = first_year - 1
print(f"seuil : {bound:.2f} → n = {first_year} ; "
      f"V{year_before} = {value(year_before):.0f}  "
      f"V{first_year} = {value(first_year):.0f}")
```

![La valeur V(n) = 100 000 × 0,88ⁿ pour n de 0 à 40 : 52 773 € à 5 ans, 27 850 € à 10 ans, 21 567 € à 12 ans ; elle passe sous 1 000 € (1 %) à 37 ans](img/suites-graphe-ex2.svg)

**Sur le graphe.**

- **Allure.** La valeur chute vite les premières années, puis de plus en plus lentement : les points se couchent sur l'axe sans jamais le toucher.
- **À 12 ans.** $V_{12} = 100\,000 \times 0{,}88^{12} \approx 21\,567$ €, encore nettement au-dessus de zéro.
- **Ligne des 1 000 €.** Franchie seulement à $n = 37$ ans.
- **Interprétation.** Une suite géométrique de raison $0 < q < 1$ tend vers 0 sans l'atteindre.

## Exercice 4 — Temps moyen par pièce selon la taille du lot

**Difficulté : 3/5**

Avant chaque lot, le réglage d'une presse prend 120 min ; ensuite chaque pièce demande 2 min. Pour un lot de $n$ pièces, le temps moyen par pièce est donc

$$T_n = \frac{120 + 2n}{n} = 2 + \frac{120}{n} \qquad (n \ge 1)$$

1. Calculer $T_{10}$ et $T_{60}$.
2. Montrer que la suite $(T_n)$ est décroissante.
3. Déterminer la limite de $T_n$. L'interpréter.
4. À partir de quelle taille de lot le temps moyen descend-il à 2,5 min par pièce ?

**Solution**

1. **Valeurs.** $T_{10} = 2 + 12 = 14$ min et $T_{60} = 2 + 2 = 4$ min.

2. **Différence de deux termes consécutifs.**

   $$T_{n+1} - T_n = \frac{120}{n + 1} - \frac{120}{n} = \frac{-120}{n(n + 1)} < 0$$

   La suite est décroissante : plus le lot est grand, plus le temps par pièce baisse.

3. **Limite.** $\dfrac{120}{n}$ tend vers 0 quand $n$ tend vers $+\infty$, donc $T_n$ tend vers **2 min** : le réglage se répartit sur de plus en plus de pièces, mais on ne descend jamais sous le temps d'usinage d'une pièce.

4. **Seuil.** $T_n \le 2{,}5$ équivaut à $\dfrac{120}{n} \le 0{,}5$, c'est-à-dire $n \ge 240$ : il faut des lots d'au moins **240 pièces**.

::: demonstration

**Données.** $T_n = 2 + \dfrac{120}{n}$ pour tout entier $n \ge 1$.

**On cherche.** $T_{10}$, $T_{60}$, le sens de variation de $(T_n)$, sa limite et le plus petit $n$ tel que $T_n \le 2{,}5$.

**Raisonnement.** Démonstration directe : on étudie le signe de $T_{n+1} - T_n$, puis on utilise la limite de $\dfrac{1}{n}$ et on résout une inéquation.

**Étape 1.** $T_{10} = 2 + 12 = 14$ et $T_{60} = 2 + 2 = 4$.

**Étape 2.** Pour $n \ge 1$, on réduit au même dénominateur :

$$T_{n+1} - T_n = \frac{120\,n - 120\,(n + 1)}{n\,(n + 1)} = \frac{-120}{n\,(n + 1)}$$

Le dénominateur est positif, donc $T_{n+1} - T_n < 0$ : la suite est strictement décroissante.

**Étape 3.** On sait que $\dfrac{1}{n}$ tend vers 0 ; par produit par 120 puis somme avec 2, $T_n$ tend vers 2.

**Étape 4.** Pour $n \ge 1$, on retranche 2 aux deux membres de $T_n \le 2{,}5$ :

$$\frac{120}{n} \le 0{,}5$$

puis on multiplie par $n > 0$ et on divise par $0{,}5$ : $n \ge 240$.

**Conclusion.** $T_{10} = 14$ min et $T_{60} = 4$ min ; la suite est décroissante, de limite 2 min ; le temps moyen descend à 2,5 min dès les lots de 240 pièces.

:::

```python run
def temps_moyen(n):
    return 2 + 120 / n


print(f"T(10) = {temps_moyen(10):.1f} min, T(60) = {temps_moyen(60):.1f} min")
print("décroissante sur 1..1000 :", all(temps_moyen(n + 1) < temps_moyen(n) for n in range(1, 1000)))
n = 1
while temps_moyen(n) > 2.5:
    n += 1
print(f"premier lot à 2,5 min ou moins : {n} pièces ; T(100 000) = {temps_moyen(100_000):.4f} min")
```

![Les points (n ; T(n)) pour des lots de 10 à 300 pièces : de 14 min pour 10 pièces à 4 min pour 60 pièces, puis 2,5 min pour 240 pièces ; ils descendent vers la droite de la limite, 2 min](img/suites-lot.svg)

**Sur le graphe.**

- **Points.** Ils descendent vite pour les petits lots, puis de moins en moins.
- **Droite verte.** La limite, 2 min : les points s'en approchent sans jamais l'atteindre.
- **Point orange.** (240 ; 2,5) : à partir de ce lot, le temps moyen est sous la ligne des 2,5 min.
- **Interprétation.** Augmenter le lot au-delà de 240 pièces fait peu gagner : la courbe est presque à plat.

## Exercice 5 — Une suite croissante et majorée

**Difficulté : 4/5**

On définit la suite $(u_n)$ par $u_0 = 1$ et, pour tout entier naturel $n$, $u_{n+1} = \sqrt{2\,u_n + 3}$.

1. Calculer $u_1$ et $u_2$ à $10^{-3}$ près.
2. Démontrer par récurrence que, pour tout $n$, $1 \le u_n \le u_{n+1} \le 3$.
3. En déduire que la suite converge, puis déterminer sa limite.

**Solution**

1. **Calcul.** $u_1 = \sqrt{5} \approx 2{,}236$ et $u_2 = \sqrt{2\sqrt{5} + 3} \approx 2{,}734$.

2. **Récurrence.** La propriété est vraie pour $n = 0$ : $1 \le 1 \le 2{,}236 \le 3$. Si elle est vraie au rang $n$, on applique à $1 \le u_n \le u_{n+1} \le 3$ la fonction $f : x \mapsto \sqrt{2x + 3}$, croissante sur $[0 \,; +\infty[$ : $\sqrt{5} \le u_{n+1} \le u_{n+2} \le \sqrt{9} = 3$, et $\sqrt{5} \ge 1$. Elle est vraie au rang $n + 1$.

3. **Limite.** La suite est croissante et majorée par 3 : elle converge vers un réel $\ell$. Comme $f$ est continue, $\ell = \sqrt{2\ell + 3}$, donc $\ell^2 - 2\ell - 3 = 0$, soit $(\ell - 3)(\ell + 1) = 0$. La limite est positive : **$\ell = 3$**.

::: demonstration

**Données.** $u_0 = 1$ et $u_{n+1} = f(u_n)$ avec $f(x) = \sqrt{2x + 3}$ pour $x \ge 0$.

**On cherche.** $u_1$ et $u_2$, l'encadrement $1 \le u_n \le u_{n+1} \le 3$, puis la limite de la suite.

**Raisonnement.** Démonstration par récurrence pour l'encadrement, puis démonstration directe : une suite croissante et majorée converge, et sa limite est un point fixe de $f$ continue.

**Étape 1.** $u_1 = \sqrt{5} \approx 2{,}236$ et $u_2 = \sqrt{2\sqrt{5} + 3} \approx 2{,}734$.

**Étape 2 (initialisation).** Pour $n = 0$ : $u_0 = 1$ et $u_1 = \sqrt{5} \approx 2{,}236$, donc $1 \le u_0 \le u_1 \le 3$.

**Étape 3 (hérédité).** On suppose $1 \le u_n \le u_{n+1} \le 3$ pour un entier $n$. La fonction $f$ est croissante sur $[0 \,; +\infty[$, comme composée de $x \mapsto 2x + 3$ et de la racine carrée, toutes deux croissantes. Elle conserve donc l'ordre :

$$f(1) \le f(u_n) \le f(u_{n+1}) \le f(3)$$

soit $\sqrt{5} \le u_{n+1} \le u_{n+2} \le 3$ ; comme $\sqrt{5} \ge 1$, la propriété est vraie au rang $n + 1$.

**Étape 4.** La suite est croissante et majorée par 3 : d'après le théorème de la limite monotone, elle converge vers un réel $\ell$ avec $1 \le \ell \le 3$.

**Étape 5.** La fonction $f$ est continue en $\ell$ ; en passant à la limite dans $u_{n+1} = f(u_n)$, on obtient $\ell = \sqrt{2\ell + 3}$, donc $\ell^2 = 2\ell + 3$, soit $(\ell - 3)(\ell + 1) = 0$. Comme $\ell \ge 1$, $\ell = 3$.

**Conclusion.** $u_1 \approx 2{,}236$ et $u_2 \approx 2{,}734$ ; pour tout $n$, $1 \le u_n \le u_{n+1} \le 3$ ; la suite converge vers 3.

:::

```python run
from math import sqrt
u = 1.0
for n in range(9):
    print(f"u({n}) = {u:.3f}")
    u = sqrt(2 * u + 3)
print(f"écart à 3 après 30 termes : {3 - u:.2e}")
```

![Les termes u(0) = 1, u(1) ≈ 2,236, u(2) ≈ 2,734, puis les suivants, montent de moins en moins sous la droite y = 3, majorant et limite](img/suites-racine.svg)

**Sur le graphe.**

- **Points bleus.** Chaque terme est au-dessus du précédent : la suite est croissante.
- **Droite verte.** Aucun point ne la dépasse : 3 est un majorant.
- **Accumulation.** Les points se tassent sous la droite : la suite converge vers 3.
- **Interprétation.** Croissante et majorée suffit pour converger ; l'équation $\ell = \sqrt{2\ell + 3}$ donne la valeur de la limite.

## Exercice 6 — Niveau d'une cuve de fluide de coupe

**Difficulté : 4/5**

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
INITIAL_VOLUME = 500  # litres
KEPT_FRACTION = 0.96  # -4 % per week
WEEKLY_TOP_UP = 15    # litres
PUMP_MINIMUM = 400    # litres

volume, week = INITIAL_VOLUME, 0
while volume >= PUMP_MINIMUM:  # ends: the limit 375 L is below 400 L
    volume = KEPT_FRACTION * volume + WEEKLY_TOP_UP
    week += 1
print(f"semaine {week} : u = {volume:.1f} L")
```

   Le volume passe sous 400 L à la **semaine 40** ($u_{40} \approx 399{,}4$ L). On peut le vérifier : l'écart au niveau d'équilibre est multiplié par 0,96 chaque semaine, donc $u_n = 375 + 125 \times 0{,}96^n$.

4. **Apport minimal.** Le niveau d'équilibre vaut $\frac{b}{0{,}04}$ ; il faut qu'il soit au moins 400 L.

   $$\frac{b}{0{,}04} \ge 400$$

   $$b \ge 0{,}04 \times 400 = 16 \text{ L par semaine}$$

   Avec 16 L, le volume descend vers 400 L sans jamais passer en dessous, mais sans aucune marge. Avec 18 L, il se stabilise à

   $$\frac{18}{0{,}04} = 450\text{ L}$$

::: demonstration

**Données.** $u_0 = 500$ L, $u_{n+1} = 0{,}96\,u_n + 15$ ; seuil de la pompe 400 L.

**On cherche.** La limite de $(u_n)$, la première semaine sous 400 L et l'apport minimal $b$.

**Raisonnement.** Démonstration directe : une suite auxiliaire géométrique donne la forme explicite, puis une disjonction de cas sur le niveau d'équilibre donne l'apport minimal.

**Étape 1.** On pose $v_n = u_n - 375$. Alors :

$$v_{n+1} = 0{,}96\,u_n + 15 - 375 = 0{,}96\,(u_n - 375) = 0{,}96\,v_n$$

$(v_n)$ est géométrique de raison 0,96 et de premier terme $v_0 = 125$, donc $u_n = 375 + 125 \times 0{,}96^n$.

**Étape 2.** Comme $0 < 0{,}96 < 1$, $0{,}96^n \to 0$, donc $\lim\limits_{n \to +\infty} u_n = 375$.

**Étape 3.** $u_n < 400$ équivaut à $125 \times 0{,}96^n < 25$, donc à $0{,}96^n < 0{,}2$, et comme $\ln(0{,}96) < 0$ :

$$n > \frac{\ln(0{,}2)}{\ln(0{,}96)} \approx 39{,}4$$

$n$ est un entier, donc le premier qui convient est $n = 40$.

**Étape 4.** Avec un apport $b$, le niveau d'équilibre vaut $\ell = \dfrac{b}{0{,}04}$ et, comme à l'étape 1, $u_n = \ell + (500 - \ell)\,0{,}96^n$. Si $\ell > 500$ (soit $b > 20$), alors $(500 - \ell)\,0{,}96^n \ge 500 - \ell$, donc $u_n \ge 500 > 400$ pour tout $n$. Si $\ell \le 500$, alors $u_n \ge \ell$ pour tout $n$ ; il suffit donc que $\ell \ge 400$, soit $b \ge 16$. Si $b < 16$, $u_n$ tend vers $\ell < 400$ et finit par passer sous le seuil.

**Conclusion.** Le volume tend vers 375 L et passe sous 400 L à la semaine 40 ; il faut un apport d'au moins 16 L par semaine, et 18 L le stabilisent à 450 L avec 50 L de marge.

:::

```python run
from math import log

INITIAL_VOLUME = 500   # litres
KEPT_FRACTION = 0.96   # -4 % per week
LOSS_RATE = 0.04       # 1 - KEPT_FRACTION
PUMP_MINIMUM = 400     # litres
WEEKS_SIMULATED = 500


def equilibrium(top_up):
    """Level where the weekly loss equals the top-up, in litres."""
    return top_up / LOSS_RATE


def volume(week, top_up=15):
    """Volume in litres after the given number of weeks."""
    level = equilibrium(top_up)
    return level + (INITIAL_VOLUME - level) * KEPT_FRACTION**week


ratio = (PUMP_MINIMUM - equilibrium(15)) / (INITIAL_VOLUME - equilibrium(15))
print("u1 =", round(volume(1), 1), " u2 =", round(volume(2), 1),
      " u39 =", round(volume(39), 1), " u40 =", round(volume(40), 1))
print("seuil :", round(log(ratio) / log(KEPT_FRACTION), 2))
for top_up in (15, 16, 18):
    lowest = min(volume(week, top_up) for week in range(WEEKS_SIMULATED))
    print(f"apport {top_up} L : minimum sur {WEEKS_SIMULATED} semaines"
          f" = {lowest:.1f} L, limite {equilibrium(top_up):.0f} L")
```

![Volume de la cuve semaine par semaine, de 0 à 80, en partant de 500 L : apport 15 L, il tend vers 375 L et passe sous 400 L à la semaine 40 ; apport 16 L, il tend vers 400 L ; apport 18 L, il tend vers 450 L ; ligne rouge à 400 L, minimum de la pompe](img/suites-graphe-ex3.svg)

**Sur le graphe.**

- **15 L (orange).** La courbe descend lentement vers $\ell = 15/0{,}04 = 375$ L et coupe la ligne des 400 L à la semaine 40, au bout de 9 mois.
- **16 L (violet).** Limite $16/0{,}04 = 400$ L : la courbe frôle les 400 L par le haut.
- **18 L (vert).** Limite $18/0{,}04 = 450$ L : 50 L de marge.
- **Interprétation.** La panne arrive si lentement qu'on ne la voit pas venir : seule la limite permet de la prévoir.

**Décision : on programme un apport de 18 L par semaine, qui stabilise la cuve à 450 L, au lieu des 15 L actuels qui la mèneraient sous le seuil de la pompe en 40 semaines.**

## Exercice 7 — Rinçage d'un bac de dégraissage (exercice pivot : traitement de surface)

**Difficulté : 5/5**

Avant peinture, les pièces passent dans un bac de rinçage de 200 L. Au départ, l'eau du bac contient 5 g/L de dégraissant.

À chaque cycle, on vidange 40 L du mélange, puis on remplit avec 40 L d'eau de rinçage qui contient elle-même 0,1 g/L de dégraissant. Le bac est jugé propre sous **0,5 g/L**. On note $c_n$ la concentration après $n$ cycles, avec $c_0 = 5$.

![Bac de rinçage de 200 L à 5 g/L de dégraissant au départ ; à chaque cycle, on vidange 40 L du mélange, puis on remplit avec 40 L d'eau de rinçage à 0,1 g/L ; objectif : moins de 0,5 g/L](img/suites-rincage.svg)

1. Montrer que $c_{n+1} = 0{,}8\,c_n + 0{,}02$.
2. On pose $v_n = c_n - 0{,}1$. Montrer que $(v_n)$ est géométrique, puis que $c_n = 0{,}1 + 4{,}9 \times 0{,}8^n$.
3. Quelle est la limite de $(c_n)$ ? L'eau du bac peut-elle redevenir aussi propre que l'eau de rinçage ?
4. Après combien de cycles le bac est-il propre ? Quel volume d'eau de rinçage aura-t-on utilisé ?

**Rappel.** La fonction logarithme népérien $\ln$ est strictement croissante sur $]0 \,; +\infty[$ et, pour tout $a > 0$ et tout entier $n$, $\ln(a^n) = n \ln a$ ; si $0 < a < 1$, alors $\ln a < 0$ (voir le cours [Exponentielle et logarithme](exponentielle-logarithme.md)).

**Solution**

1. **Bilan de matière.** Après la vidange, il reste 160 L à $c_n$ g/L, soit $160\,c_n$ g ; on ajoute $40 \times 0{,}1 = 4$ g. Dans 200 L :

   $$c_{n+1} = \frac{160\,c_n + 4}{200} = 0{,}8\,c_n + 0{,}02$$

2. **Suite auxiliaire.**

   $$v_{n+1} = c_{n+1} - 0{,}1 = 0{,}8\,c_n - 0{,}08 = 0{,}8\,(c_n - 0{,}1) = 0{,}8\,v_n$$

   $(v_n)$ est géométrique de raison $0{,}8$ et de premier terme $v_0 = 4{,}9$, donc $v_n = 4{,}9 \times 0{,}8^n$ et $c_n = 0{,}1 + 4{,}9 \times 0{,}8^n$.

3. **Limite.** $0 < 0{,}8 < 1$, donc $0{,}8^n$ tend vers 0 et $c_n$ tend vers **0,1 g/L**. Comme $4{,}9 \times 0{,}8^n > 0$, on a toujours $c_n > 0{,}1$ : le bac s'approche de la propreté de l'eau de rinçage sans jamais l'atteindre.

4. **Seuil.** On résout $c_n < 0{,}5$, soit $0{,}8^n < \dfrac{0{,}4}{4{,}9}$. On applique $\ln$, croissante, puis on divise par $\ln 0{,}8 < 0$, ce qui inverse l'inégalité :

   $$n > \frac{\ln(0{,}4 / 4{,}9)}{\ln 0{,}8} \approx 11{,}23$$

   Il faut **12 cycles**, soit $12 \times 40 = 480$ L d'eau de rinçage.

::: demonstration

**Données.** Bac de 200 L ; $c_0 = 5$ g/L ; à chaque cycle, vidange de 40 L puis apport de 40 L à 0,1 g/L ; seuil de propreté 0,5 g/L.

**On cherche.** La relation de récurrence, l'expression de $c_n$, sa limite, puis le plus petit $n$ tel que $c_n < 0{,}5$.

**Raisonnement.** Démonstration directe : un bilan de masse donne la relation ; la suite auxiliaire $v_n = c_n - 0{,}1$ est géométrique ; le logarithme résout l'inéquation de seuil.

**Étape 1.** Après la vidange, le bac contient 160 L à la concentration $c_n$, soit $160\,c_n$ grammes ; l'apport ajoute $40 \times 0{,}1 = 4$ grammes, et le volume revient à 200 L. Donc :

$$c_{n+1} = \frac{160\,c_n + 4}{200} = 0{,}8\,c_n + 0{,}02$$

**Étape 2.** Pour tout $n$, on remplace $c_{n+1}$ :

$$v_{n+1} = 0{,}8\,c_n + 0{,}02 - 0{,}1 = 0{,}8\,(c_n - 0{,}1) = 0{,}8\,v_n$$

$(v_n)$ est géométrique de raison $0{,}8$ et de premier terme $v_0 = 5 - 0{,}1 = 4{,}9$, donc $c_n = v_n + 0{,}1 = 0{,}1 + 4{,}9 \times 0{,}8^n$.

**Étape 3.** Comme $-1 < 0{,}8 < 1$, $0{,}8^n$ tend vers 0, donc $c_n$ tend vers $0{,}1$ ; et $4{,}9 \times 0{,}8^n > 0$ donne $c_n > 0{,}1$ pour tout $n$.

**Étape 4.** $c_n < 0{,}5$ équivaut à $4{,}9 \times 0{,}8^n < 0{,}4$, soit $0{,}8^n < \dfrac{4}{49}$. La fonction $\ln$ est strictement croissante, donc l'inégalité équivaut à $n \ln 0{,}8 < \ln \dfrac{4}{49}$. Comme $\ln 0{,}8 < 0$, on divise en changeant le sens :

$$n > \frac{\ln(4/49)}{\ln 0{,}8} \approx 11{,}23$$

Le plus petit entier qui convient est $n = 12$.

**Conclusion.** $c_{n+1} = 0{,}8\,c_n + 0{,}02$ et $c_n = 0{,}1 + 4{,}9 \times 0{,}8^n$ ; la concentration tend vers 0,1 g/L sans l'atteindre ; le bac est propre après 12 cycles, qui consomment 480 L d'eau de rinçage.

:::

```python run
from math import log
c = 5.0
n = 0
while c >= 0.5:
    c = 0.8 * c + 0.02
    n += 1
print(f"propre après {n} cycles : c = {c:.3f} g/L, eau utilisée {40 * n} L")
print(f"seuil par le logarithme : n > {log(0.4 / 4.9) / log(0.8):.2f}")
print(f"formule au cycle 12 : {0.1 + 4.9 * 0.8 ** 12:.3f} g/L")
```

![Les concentrations c(n) de 0 à 14 cycles : 5 g/L au départ, puis une baisse rapide ; c(12) ≈ 0,44 g/L est le premier point sous la ligne du seuil de 0,5 g/L ; les points s'approchent de la limite de 0,1 g/L](img/suites-rincage-graphe.svg)

**Sur le graphe.**

- **Points bleus.** La concentration baisse fort au début : chaque cycle retire 20 % de l'écart à 0,1 g/L.
- **Ligne orange.** Le seuil de 0,5 g/L : le 11ᵉ point est encore au-dessus (0,52), le 12ᵉ en dessous (0,44).
- **Ligne verte.** La limite, 0,1 g/L : les points s'en approchent sans l'atteindre.
- **Interprétation.** Au-delà de 12 cycles, chaque cycle gagne de moins en moins : rincer plus longtemps gaspille de l'eau.

**Une suite arithmético-géométrique se ramène à une suite géométrique ; le logarithme donne ensuite le nombre de cycles.**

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
| Totaliser une production | somme arithmétique ou géométrique | Exemple, exercices 1 et 2 |
| Savoir si ça s'envole ou s'écrase | comparer $q$ à 1 | Exercice 3 |
| Étudier les variations d'une suite | signe de $u_{n+1} - u_n$ | Exercice 4 |
| Prouver une convergence | croissante et majorée (récurrence), puis point fixe | Exercice 5 |
| Trouver un niveau d'équilibre | $\ell = \frac{b}{1 - q}$ | Exercices 6 et 7 |
| Résoudre $q^n < s$ | $n > \frac{\ln s}{\ln q}$ si $0 < q < 1$ | Exercice 7 |
| Trouver la première étape sous un seuil | boucle `while` | Exercices 3, 4, 6 et 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer la limite d'une suite avec les opérations](https://youtu.be/v7hD6s3thp8)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer une limite par encadrement](https://youtu.be/OdzYjz_vQbw)
- [YouTube — suites arithmétiques et géométriques](https://www.youtube.com/results?search_query=suites+arithm%C3%A9tiques+g%C3%A9om%C3%A9triques+cours)
- [YouTube — limites de suites, terminale](https://www.youtube.com/results?search_query=limites+de+suites+terminale+cours)
- [YouTube — algorithme de seuil, suites](https://www.youtube.com/results?search_query=algorithme+de+seuil+suite+python)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
