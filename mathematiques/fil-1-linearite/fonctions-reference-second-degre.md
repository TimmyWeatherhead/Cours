---
titre: Fonctions de référence et second degré : carré, inverse, racine, parabole
niveau: debutant-intermediaire
tags: [seconde, premiere, fonctions de référence, second degré, parabole, discriminant, optimisation]
ordre: 2
resume: Les quatre courbes à reconnaître (x², 1/x, √x, x³), puis la parabole du second degré : sommet, racines et discriminant, appliqués au meilleur pliage d'une tôle.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md) (3ème) · **Sert à** : [dérivation (1ère)](derivation-vitesse.md) → [exponentielle et logarithme](exponentielle-logarithme.md) → équations différentielles (BUT) · et, quand une équation ne se résout plus à la main, la [dichotomie](../fil-5-algorithmique/dichotomie.md) (fil 5)

# Ce que la notion représente

La fonction affine faisait une droite : la même pente partout. Les autres dépendances de la mécanique ne sont pas droites : une énergie grimpe comme un **carré**, une vitesse de rotation **diminue** quand le diamètre augmente, un volume grandit comme un **cube**. Quatre courbes suffisent à reconnaître la plupart de ces formes.

```mermaid
flowchart TB
    X["x"] --> C["x² · carré<br/>courbe en U<br/>ex. énergie ½mv²"]
    X --> I["1/x · inverse<br/>descend toujours<br/>ex. pression F / S"]
    X --> R["√x · racine<br/>monte de moins en moins<br/>ex. v = √(2gh)"]
    X --> K["x³ · cube<br/>monte très vite<br/>ex. volume a³"]
```

Le **second degré** généralise le carré : toute fonction $f(x) = ax^2 + bx + c$ dessine une **parabole**, la même courbe en U, déplacée, étirée et parfois retournée.

```mermaid
flowchart TB
    F["f(x) = ax² + bx + c"] --> S["Signe de a<br/>a > 0 : minimum<br/>a < 0 : maximum"]
    F --> T["Sommet<br/>x = −b / (2a)<br/>le meilleur point"]
    F --> D["Discriminant<br/>Δ = b² − 4ac<br/>0, 1 ou 2 racines"]
```

> **À retenir** : reconnaître la **forme** d'une dépendance (droite, U, hyperbole, racine, cube) dit déjà l'essentiel : où elle monte, où elle descend, où se trouve son meilleur point.

# Les formules

**Fonctions de référence** (sens de variation) :

| Fonction | Définie pour | Variations | Exemple GMP |
|---|---|---|---|
| $x \mapsto x^2$ | tout $x$ | décroissante sur $]-\infty \,; 0]$, croissante sur $[0 \,; +\infty[$ | énergie cinétique $\tfrac{1}{2}mv^2$, section $\pi d^2/4$ |
| $x \mapsto \dfrac{1}{x}$ | $x \ne 0$ | décroissante sur $]-\infty \,; 0[$ **et** sur $]0 \,; +\infty[$ | $N = \dfrac{1000\,V_c}{\pi D}$, pression $p = F/S$ |
| $x \mapsto \sqrt{x}$ | $x \ge 0$ | croissante | vitesse de chute $v = \sqrt{2gh}$ |
| $x \mapsto x^3$ | tout $x$ | croissante | volume $a^3$, masse à l'échelle $k^3$ |

**Second degré** $f(x) = ax^2 + bx + c$ avec $a \ne 0$ :

$$f(x) = a\,(x - \alpha)^2 + \beta \quad \text{avec } \alpha = -\frac{b}{2a}, \ \beta = f(\alpha) \qquad \text{(forme canonique : sommet } S(\alpha \,; \beta))$$

$$\Delta = b^2 - 4ac \qquad \Delta > 0 : \ x_{1,2} = \frac{-b \pm \sqrt{\Delta}}{2a} \qquad \Delta = 0 : \ x_0 = -\frac{b}{2a} \qquad \Delta < 0 : \text{ aucune racine réelle}$$

Quand il y a deux racines, la forme factorisée est $f(x) = a\,(x - x_1)(x - x_2)$, et le sommet est au milieu des racines.

| Symbole | Signification | Lecture graphique |
|---|---|---|
| $a$ | ouverture et sens du U | $a > 0$ : minimum ; $a < 0$ : maximum |
| $\alpha$, $\beta$ | coordonnées du sommet | le meilleur (ou le pire) point |
| $\Delta$ | nombre de racines | 0, 1 ou 2 points sur l'axe des abscisses |
| $x_1$, $x_2$ | racines | là où $f(x) = 0$ |

En classe : les fonctions de référence et la forme canonique se voient en **2nde**, le discriminant en **1ère** (spécialité).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Droite (3ème)<br/>linéaire, affine"] --> N["Courbes<br/>(2nde, 1ère)<br/>référence<br/>second degré"]
    N --> E1["Dérivation (1ère)<br/>sommet : f′(x) = 0"]
    N --> E2["Exponentielle<br/>une 5e courbe"]
    N --> E3["Dichotomie (fil 5)<br/>si Δ ne suffit pas"]
    E1 --> E4["Optimisation<br/>EDO (BUT)"]
```

La droite avait une pente constante ; la parabole a une pente qui **change**, et son sommet est le point où elle s'annule. La dérivation (1ère) dira exactement cela : $f'(\alpha) = 0$ au sommet. Le second degré est le dernier degré qu'on résout toujours avec une formule simple : dès le degré 3, on passe aux méthodes numériques du fil 5.

# Exemple travaillé

**Distance d'arrêt d'un pont roulant.** À la vitesse $v$ (m/min), la distance d'arrêt est $d(v) = 0{,}01\,v^2 + 0{,}2\,v$ (cm). À quelle vitesse maximale peut-on rouler pour s'arrêter en moins de 3 cm ?

1. **Équation** : $0{,}01\,v^2 + 0{,}2\,v = 3 \iff 0{,}01\,v^2 + 0{,}2\,v - 3 = 0$.
2. **Discriminant** : $\Delta = 0{,}2^2 - 4 \times 0{,}01 \times (-3) = 0{,}04 + 0{,}12 = 0{,}16$, donc $\sqrt{\Delta} = 0{,}4$.
3. **Racines** :

$$v_1 = \frac{-0{,}2 + 0{,}4}{0{,}02} = 10 \qquad v_2 = \frac{-0{,}2 - 0{,}4}{0{,}02} = -30$$

4. **Lecture** : une vitesse est positive, on garde $v = 10$ m/min. Comme $d$ est croissante pour $v \ge 0$, la distance reste sous 3 cm tant que $v \le 10$ m/min.
5. **Vérification** : $d(10) = 0{,}01 \times 100 + 0{,}2 \times 10 = 1 + 2 = 3$ cm ✓.

Le terme en $v^2$ domine aux grandes vitesses : doubler la vitesse fait bien plus que doubler la distance ($d(20) = 8$ cm, pas 6).

# Pièges classiques

> **Piège classique** : développer $(a + b)^2$ en $a^2 + b^2$. Il manque le double produit : $(a + b)^2 = a^2 + 2ab + b^2$. De même, $\sqrt{a + b} \ne \sqrt{a} + \sqrt{b}$ : $\sqrt{9 + 16} = 5$, pas $3 + 4 = 7$.

> **Piège n°2** : dire que $1/x$ est décroissante sur $\mathbb{R}^*$. Elle l'est sur chaque morceau, mais pas d'un morceau à l'autre : $-1 < 1$ et pourtant $\frac{1}{-1} = -1 < \frac{1}{1} = 1$. On compare deux inverses seulement quand les nombres ont le **même signe**.

> **Piège n°3** : garder une racine qui n'a pas de sens physique. L'équation donne deux solutions, le problème parfois une seule (vitesse, longueur, durée positives). Toujours relire la question avant de conclure, comme pour $v_2 = -30$ dans l'exemple.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Comparer sans calculatrice

Comparer, en utilisant seulement le sens de variation des fonctions de référence :

1. $2{,}3^2$ et $2{,}4^2$ ;
2. $\frac{1}{0{,}8}$ et $\frac{1}{0{,}9}$ ;
3. $\sqrt{50}$ et $7$.

**Solution**

1. $0 \le 2{,}3 < 2{,}4$ et le carré est croissant sur $[0 \,; +\infty[$ : $2{,}3^2 < 2{,}4^2$.
2. $0 < 0{,}8 < 0{,}9$ et l'inverse est décroissante sur $]0 \,; +\infty[$ : $\frac{1}{0{,}8} > \frac{1}{0{,}9}$.
3. $7 = \sqrt{49}$ et $49 < 50$ ; la racine est croissante : $\sqrt{50} > 7$.

## Exercice 2 — Forme canonique et racines

Soit $f(x) = 2x^2 - 12x + 10$.

1. Donner le sommet de la parabole et la forme canonique.
2. Calculer les racines et la forme factorisée.
3. Sur quel intervalle a-t-on $f(x) \le 0$ ?

**Solution**

1. **Sommet** :

   $$\alpha = -\frac{-12}{2 \times 2} = 3 \qquad \beta = f(3) = 18 - 36 + 10 = -8$$

   Forme canonique : $f(x) = 2(x - 3)^2 - 8$. Sommet $S(3 \,; -8)$, un minimum car $a = 2 > 0$.

2. **Racines** : $\Delta = 144 - 80 = 64$, donc $\sqrt{\Delta} = 8$.

   $$x_1 = \frac{12 - 8}{4} = 1 \qquad x_2 = \frac{12 + 8}{4} = 5$$

   Forme factorisée : $f(x) = 2(x - 1)(x - 5)$. Le sommet ($x = 3$) est bien au milieu de 1 et 5.

3. **Signe** : la parabole est en U (a > 0) : elle est sous l'axe entre ses racines, donc $f(x) \le 0$ sur $[1 \,; 5]$.

## Exercice 3 — Plier une tôle en gouttière (exercice pivot : conception)

**Énoncé.** Une bande de tôle de 30 cm de large est pliée à angle droit sur ses deux bords, de $x$ cm chacun, pour former une gouttière à section rectangulaire.

1. Exprimer la largeur du fond, puis l'aire $S(x)$ de la section. Pour quelles valeurs de $x$ le pliage a-t-il un sens ?
2. Quelle hauteur de pli donne la section la plus grande ? Quelle est cette section ?
3. Le bureau d'études impose au moins 100 cm² de section. Entre quelles hauteurs de pli doit-on rester ?

**Solution**

1. **Aire** : le fond mesure $30 - 2x$ cm, donc

   $$S(x) = x\,(30 - 2x) = -2x^2 + 30x \ (\text{cm}^2)$$

   Il faut $x > 0$ et $30 - 2x > 0$ : $0 < x < 15$.

2. **Maximum** : $a = -2 < 0$, la parabole a un maximum au sommet.

   $$\alpha = -\frac{30}{2 \times (-2)} = 7{,}5 \text{ cm} \qquad S(7{,}5) = 7{,}5 \times 15 = 112{,}5 \text{ cm}^2$$

   Plis de 7,5 cm et fond de 15 cm : la section idéale est deux fois plus large que haute.

3. **Contrainte** : on réécrit l'inéquation.

   $$-2x^2 + 30x \ge 100 \iff -2x^2 + 30x - 100 \ge 0 \iff x^2 - 15x + 50 \le 0$$

   $\Delta = 225 - 200 = 25$, racines $\frac{15 \pm 5}{2}$, soit 5 et 10. La parabole $x^2 - 15x + 50$ est en U, négative entre ses racines : **$5 \le x \le 10$ cm**.

   C'est une **tolérance de fabrication** : la plieuse peut s'écarter de ±2,5 cm de l'idéal sans sortir du cahier des charges, parce qu'une parabole est plate près de son sommet.

# Ce qu'il faut retenir

- Quatre formes à reconnaître :
  - $\boldsymbol{x^2}$ : courbe en U
  - $\boldsymbol{1/x}$ : hyperbole, descend toujours
  - $\boldsymbol{\sqrt{x}}$ : monte de moins en moins
  - $\boldsymbol{x^3}$ : monte vite
- Second degré $\boldsymbol{f(x) = ax^2 + bx + c}$ :
  - sommet en $\boldsymbol{\alpha = -\dfrac{b}{2a}}$
  - racines par $\boldsymbol{\Delta = b^2 - 4ac}$
  - signe de $a$ = sens du U.
- Une parabole est plate près de son sommet : un optimum tolère de petits écarts.
- Image mentale : la gouttière qu'on plie, trop basse ou trop haute, et le bon pli au milieu.
- En GMP : énergies et sections (carré), vitesses de rotation (inverse), pliage et optimisation (second degré).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Comparer deux nombres | sens de variation de la fonction de référence | Exercice 1 |
| Trouver le meilleur point | sommet $\alpha = -\frac{b}{2a}$, $\beta = f(\alpha)$ | Les formules |
| Résoudre $ax^2 + bx + c = 0$ | $\Delta = b^2 - 4ac$, $x = \frac{-b \pm \sqrt{\Delta}}{2a}$ | Exemple travaillé |
| Factoriser | $a(x - x_1)(x - x_2)$ | Exercice 2 |
| Résoudre une inéquation | signe de $a$ + position des racines | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Fonctions de référence (2nde)](https://www.youtube.com/results?search_query=yvan+monka+fonctions+de+r%C3%A9f%C3%A9rence+seconde)
- [Yvan Monka — Second degré, discriminant (1ère)](https://www.youtube.com/results?search_query=yvan+monka+second+degr%C3%A9+discriminant)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
