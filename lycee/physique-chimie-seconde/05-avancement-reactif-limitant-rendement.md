---
id: Timmy-PHY-2DE-AREA-001
titre: Avancement x, réactif limitant et rendement d'une réaction
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, avancement, tableau d'avancement, réactif limitant, x_max, rendement, proportions stœchiométriques]
ordre: 5
resume: Le rapport commun des proportions stœchiométriques du chapitre 4 s'appelle l'avancement x (en mol). Le tableau d'avancement suit chaque espèce : n_i = n₀ − ν_i·x pour un réactif, n_i = ν_i·x pour un produit. La réaction s'arrête à x_max = min(n₀/ν) : le réactif qui atteint zéro le premier est le limitant. Le rendement η = obtenu/théorique mesure les pertes.
---

> **Fil rouge 5 (logique) et 2 (grandeurs SI)** · **Vient de** : [l'équation bilan et les proportions stœchiométriques](04-reaction-chimique-equation-bilan.md) · [solutions C = n/V](03-solutions-concentration-molaire.md) · [énergie et rendement — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · **Sert à** : chapitre suivant (structure électronique) ; dosages et synthèses

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Constitution et transformations de la matière » : stœchiométrie, réactif limitant d'une transformation chimique totale

> **Au-delà du programme** · le programme de seconde s'arrête au réactif limitant. L'avancement $x$, le tableau d'avancement et le rendement sont au programme de la spécialité de première : ce chapitre y prépare.

**À la fin de ce cours, vous saurez :**

- remplir un tableau d'avancement (exercices 1 et 6) ;
- trouver le réactif limitant (exercice 2) ;
- lire un graphique des quantités de matière (exercice 3) ;
- calculer un rendement (exercice 4) ;
- reconnaître un mélange stœchiométrique et généraliser (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'avancement x : où en est la réaction ?

Au chapitre 4, on a vu que $\dfrac{n_A}{a} = \dfrac{n_B}{b} = \dfrac{n_C}{c} = \dfrac{n_D}{d}$. Ce rapport commun s'appelle l'**avancement** de la réaction, noté $x$, en **mol**. Il dit « combien de fois » la réaction « de base » $a$ A + $b$ B → $c$ C + $d$ D a eu lieu.

À l'avancement $x$ :

$$n_A = n_{0A} - a\,x \qquad n_B = n_{0B} - b\,x \qquad n_C = c\,x \qquad n_D = d\,x$$

::: facile
L'avancement x compte la réaction (en mol).
Un réactif : n = n₀ − ν·x (il diminue).
Un produit : n = ν·x (il apparaît).
La réaction s'arrête quand un réactif atteint 0.
:::

## Le réactif limitant et x_max

Les quantités doivent rester positives : $x \leq n_{0A}/a$ et $x \leq n_{0B}/b$. La réaction s'arrête à :

$$x_{max} = \min\left(\frac{n_{0A}}{a}, \frac{n_{0B}}{b}\right)$$

Le réactif qui réalise ce minimum s'épuise le premier : c'est le **réactif limitant**. L'autre est en **excès** (il en reste). Si $n_{0A}/a = n_{0B}/b$, le mélange est **stœchiométrique** : aucun reste.

::: facile
Le réactif limitant est épuisé en premier.
Il arrête la réaction.
L'avancement atteint alors x max.
L'autre réactif est en excès : il en reste.
:::

## Le rendement

En pratique, on récupère moins que prévu (pertes au transvasement, réaction incomplète) : le **rendement** compare :

$$\eta = \frac{n_{obtenue}}{n_{théorique}} = \frac{m_{obtenue}}{m_{théorique}} \leq 1$$

avec $n_{théorique} = c \, x_{max}$ (produit) — même idée que le rendement énergétique de la [3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md).

::: facile
Le rendement compare ce que l'on obtient au maximum possible.
Il s'écrit en pourcentage.
Un rendement de 80 % veut dire : 80 g sur 100 g.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Avancement | $x$ | rapport commun $n_i/\nu_i$ | mol |
| Réactif à l'avancement $x$ | $n_i$ | $n_i = n_{0i} - \nu_i\,x$ | mol |
| Produit à l'avancement $x$ | $n_j$ | $n_j = \nu_j\,x$ | mol |
| Avancement maximal | $x_{max}$ | $x_{max} = \min(n_{0i}/\nu_i)$ sur les réactifs | mol |
| Rendement | $\eta$ | $\eta = n_{obt}/n_{théo} = m_{obt}/m_{théo}$ | sans unité (ou %) |

## Le regard du Système international

- $x$ et $x_{max}$ sont en **mol** (quantité de matière, unité de base SI) ; $\eta$ est **sans unité** (rapport de deux mol, ou de deux kg).
- $n_{0i}$ se calcule à partir des données : $n = m/M$ (solide, chapitre 2) ou $n = C \times V$ (solution, chapitre 3, $V$ en L).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $n_i = n_{0i} - \nu_i x$ | mol − (sans unité × mol) | mol ✓ |
| $x_{max} = \min(n_{0i}/\nu_i)$ | mol / sans unité | mol ✓ |
| $\eta = n_{obt}/n_{théo}$ | mol / mol | sans unité ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["4 · Équation bilan<br/>proportions n_i/nu_i"] --> B["5 · Avancement x,<br/>x_max, limitant, rendement"]
    C["3 · n0 = C.V (solution)"] --> B
    D["2 · n0 = m/M (solide)"] --> B
    B --> E["Dosages, synthèses<br/>(1re spécialité)"]
    F["Rendement énergétique<br/>(3e techno, ch. 6)"] --> B
```

Le chapitre 4 donnait les proportions ; ce chapitre les fait vivre : à chaque instant, $x$ dit où en est la réaction, et $x_{max}$ dit où elle s'arrête. Le rendement relie le laboratoire (ce qu'on récupère) à la théorie (ce que l'équation prévoit) — même notion que le rendement d'une chaîne d'énergie en technologie de 3e.

# Exemple travaillé

**Neutralisation acide-base au labo.** On mélange $V = 200\,mL$ d'acide chlorhydrique à $C = 0{,}50\,mol/L$ et $m = 2{,}40\,g$ de soude NaOH. Équation : $\text{HCl} + \text{NaOH} \rightarrow \text{NaCl} + \text{H}_2\text{O}$ (coefficients 1,1,1,1).

**Étape 1, les quantités initiales.** $n_{HCl} = C \times V = 0{,}50 \times 0{,}200 = 0{,}1000\,mol$ (V converti en L avant). $n_{NaOH} = m/M = 2{,}40/39{,}998 = 0{,}0600\,mol$.

**Étape 2, l'avancement maximal.** $x_{max} = \min(0{,}1000/1 ; 0{,}0600/1) = 0{,}0600\,mol$. **NaOH est le réactif limitant** (il s'épuise le premier) ; HCl est en excès.

**Étape 3, le tableau à x_max.** n(HCl) restant $= 0{,}1000 - 0{,}0600 = 0{,}0400\,mol$ ; n(NaOH) restant $= 0$ ; n(NaCl) formé $= 0{,}0600\,mol$.

**Étape 4, masse théorique de NaCl et rendement.** $m_{théo} = 0{,}0600 \times 58{,}44 = 3{,}5066\,g$. On ne récupère en réalité que $m_{obt} = 2{,}80\,g$ (pertes au transvasement) :

$$\eta = \frac{2{,}80}{3{,}5066} = 0{,}798 \approx 79{,}8\,\%$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C, V = 0.50, 0.200
n_HCl = C * V
n_NaOH = 2.40 / 39.998
print("n(HCl) = C.V =", fr(n_HCl, 4), "mol ; n(NaOH) = m/M =", fr(n_NaOH, 5),
      "mol")
x_max = min(n_HCl / 1, n_NaOH / 1)
print("x_max = min(n/nu) =", fr(x_max, 5), "mol -> NaOH limitant")
print("reste HCl =", fr(n_HCl - x_max, 4), "mol ; NaCl formé =", fr(x_max, 4),
      "mol")
m_theo = x_max * 58.44
print("m théorique NaCl =", fr(m_theo, 4), "g ; m obtenue = 2,80 g")
print("rendement eta = m/m_theo =", fr(2.80 / m_theo * 100, 1), "%")
```

![Tableau d'avancement de HCl + NaOH → NaCl + H₂O : initial (0,1000 ; 0,0600), en cours (0,1000−x ; 0,0600−x), final à x_max = 0,0600 mol (reste 0,0400 mol de HCl) ; rendement 79,8 %](img/05-tableau-avancement.svg)

**Sur le graphe (tableau).** Chaque colonne suit une espèce : les réactifs descendent (pente −ν), les produits montent (pente +ν). La réaction s'arrête quand la première droite de réactif touche zéro : ici NaOH à $x_{max} = 0{,}0600\,mol$.

**Étape 5, interpréter.** Le rendement 79,8 % < 100 % est normal au labo : une partie du produit reste sur les parois du bécher. En industrie, on cherche à pousser η vers 1.

# Pièges classiques

> **Piège classique** : confondre limitant et excès. Le limitant est celui qui donne le **plus petit** rapport $n_0/\nu$ — pas celui qui a la plus petite masse. **Détection** : comparer $n_{0A}/a$ et $n_{0B}/b$ en mol, pas les masses en g.

> **Piège n°2** : oublier les coefficients dans x_max. $x_{max} = \min(n_{0A}/a, n_{0B}/b)$, pas $\min(n_{0A}, n_{0B})$. **Détection** : écrire les ν au dénominateur.

> **Piège n°3** : penser que tout réactif disparaît. Seul le limitant atteint 0 ; l'autre reste (excès). **Détection** : calculer le reste $n_0 - \nu \, x_{max}$.

> **Piège n°4** : inverser le rendement. $\eta = m_{obtenue}/m_{théorique}$ (obtenu au numérateur), jamais l'inverse — sinon η > 1. **Détection** : η ≤ 1 toujours.

> **Piège n°5** : x négatif ou supérieur à x_max. Dans le tableau, $x$ va de 0 à $x_{max}$ seulement ; un n négatif est impossible. **Détection** : vérifier que chaque n du tableau final est ≥ 0.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Compléter un tableau d'avancement

**Difficulté : 1/5**

Pour $\text{CH}_4 + 2\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$, avec $n_0(\text{CH}_4) = 0{,}50\,mol$ et $n_0(\text{O}_2) = 1{,}20\,mol$, donner les quatre quantités à $x = 0{,}30\,mol$.

**Solution.** $n(CH_4) = 0{,}50 - 0{,}30 = 0{,}20\,mol$ ; $n(O_2) = 1{,}20 - 2 \times 0{,}30 = 0{,}60\,mol$ ; $n(CO_2) = 0{,}30\,mol$ ; $n(H_2O) = 2 \times 0{,}30 = 0{,}60\,mol$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
x = 0.30
print("à x =", fr(x, 2), "mol : n(CH4) =", fr(0.50 - x, 2), "; n(O2) =",
      fr(1.20 - 2 * x, 2),
      "; n(CO2) =", fr(x, 2), "; n(H2O) =", fr(2 * x, 2), "mol")
```

::: demonstration
**Données.** $n_{0A}$, $n_{0B}$ ; coefficients $a$, $b$, $c$, $d$ ; avancement $x$.

**On cherche.** Les $n_i$ à l'avancement $x$.

**Raisonnement.** Démonstration directe : chaque fois que la réaction « de base » avance de $x$ mol, elle consomme $a \, x$ de A et $b \, x$ de B, et produit $c \, x$ de C et $d \, x$ de D.

**Conclusion.** $n_A = n_{0A} - a x$, $n_B = n_{0B} - b x$, $n_C = c x$, $n_D = d x$. Analyse d'unités : mol ✓.
:::

## Exercice 2 — Le réactif limitant

**Difficulté : 2/5**

On mélange $n_0(\text{HCl}) = 0{,}20\,mol$ et $n_0(\text{NaOH}) = 0{,}15\,mol$ pour $\text{HCl} + \text{NaOH} \rightarrow \text{NaCl} + \text{H}_2\text{O}$.

1. Qui est le réactif limitant ? 2. Quelle est $x_{max}$ ? 3. Que reste-t-il ?

**Solution.**

1. $n_{HCl}/1 = 0{,}20$ et $n_{NaOH}/1 = 0{,}15$ : le plus petit est NaOH → **NaOH limitant**.
2. $x_{max} = 0{,}15\,mol$.
3. Reste HCl : $0{,}20 - 0{,}15 = 0{,}05\,mol$ ; NaCl produit : $0{,}15\,mol$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_HCl, n_NaOH = 0.20, 0.15
x_max = min(n_HCl / 1, n_NaOH / 1)
print("x_max =", fr(x_max, 2), "mol ; limitant :",
      "NaOH" if n_NaOH < n_HCl else "HCl")
print("reste HCl =", fr(n_HCl - x_max, 2), "mol ; NaCl produit =",
      fr(x_max, 2), "mol")
```

::: demonstration
**Données.** Réactifs A, B de coefficients $a$, $b$ ; quantités initiales $n_{0A}$, $n_{0B}$.

**On cherche.** Le limitant et $x_{max}$.

**Raisonnement.** Démonstration directe : la réaction exige $n_A \geq a x$ et $n_B \geq b x$ (positivité), donc $x \leq n_{0A}/a$ et $x \leq n_{0B}/b$ ; le minimum est atteint par le réactif au plus petit rapport.

**Conclusion.** $x_{max} = \min(n_{0A}/a, n_{0B}/b)$ ; le limitant est l'argument du min. Analyse d'unités : mol ✓.
:::

## Exercice 3 — Lecture graphique n(x)

**Difficulté : 3/5**

Sur le graphe n(x) de l'exemple (CH₄ + 2 O₂, $n_0(CH_4) = 0{,}50\,mol$, $n_0(O_2) = 1{,}20\,mol$) :

1. Lire $x_{max}$ et dire qui est limitant.
2. Quelle quantité de O₂ reste à la fin ?

**Solution.**

1. La droite $n(CH_4) = 0{,}50 - x$ coupe l'axe des x en $x = 0{,}50\,mol$ (avant celle de O₂, qui atteindrait zéro à $x = 0{,}60$) : $x_{max} = 0{,}50\,mol$, **CH₄ limitant**.
2. O₂ restant : $1{,}20 - 2 \times 0{,}50 = 0{,}20\,mol$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for x in (0.0, 0.25, 0.50):
    print("x =", fr(x, 2), ": n(CH4) =", fr(0.50 - x, 2), "; n(O2) =",
          fr(1.20 - 2 * x, 2), "; n(CO2) =", fr(x, 2))
print("x_max (CH4 épuisé) =", fr(0.50 / 1, 2), "mol ; O2 restant =",
      fr(1.20 - 2 * 0.50, 2), "mol")
```

![Graphe n(x) : n(CH₄) = 0,50−x et n(O₂) = 1,20−2x descendent, n(CO₂) = x monte ; x_max = 0,50 mol où CH₄ s'épuise, O₂ restant 0,20 mol](img/05-graphe-x.svg)

**Sur le graphe.**

- **Deux droites descendantes.** CH₄ (pente −1) atteint zéro à x = 0,50 mol ; O₂ (pente −2) atteindrait zéro à x = 0,60 mol.
- **La réaction s'arrête au premier zéro** : x_max = 0,50 mol, CH₄ limitant, O₂ en excès (0,20 mol restant).
- **La droite montante.** n(CO₂) = x vaut 0,50 mol à la fin.

::: demonstration
**Données.** $n_{0A}$, $n_{0B}$, coefficients $a$, $b$.

**On cherche.** $x_{max}$ lu graphiquement.

**Raisonnement.** Démonstration directe : $n_A(x) = n_{0A} - a x$ s'annule en $x = n_{0A}/a$ ; $n_B(x)$ en $x = n_{0B}/b$ ; la première droite à toucher zéro fixe $x_{max}$.

**Conclusion.** $x_{max} = \min(n_{0A}/a, n_{0B}/b)$, lu à l'intersection avec l'axe des abscisses. Analyse d'unités : mol ✓.
:::

## Exercice 4 — Pivot SI inter-matières : rendement d'un dépôt de cuivre

**Difficulté : 4/5**

Dans un bécher, on verse $V = 100\,mL$ d'une solution de sulfate de cuivre à $C = 0{,}10\,mol/L$ (lien [chapitre 3](03-solutions-concentration-molaire.md) : $n = C \, V$). On ajoute un clou de fer (excès) : du cuivre métallique se dépose (réaction $\text{Cu}^{2+} + \text{Fe} \rightarrow \text{Cu} + \text{Fe}^{2+}$).

1. Calculer $n(\text{Cu}^{2+})$ initial et la masse théorique de cuivre ($M = 63{,}55\,g/mol$).
2. On récupère $m = 0{,}50\,g$ de cuivre. Calculer le rendement (même notion que le [rendement énergétique, 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)).

**Solution.**

1. $V = 0{,}100\,L$ ; $n = 0{,}10 \times 0{,}100 = 0{,}0100\,mol$ ; $m_{théo} = 0{,}0100 \times 63{,}55 = 0{,}6355\,g$ (Cu²⁺ limitant, Fe en excès).
2. $\eta = 0{,}50/0{,}6355 = 0{,}787 \approx 78{,}7\,\%$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_Cu = 0.10 * 0.100            # C.V : 100 mL à 0,10 mol/L de CuSO4
m_theo = n_Cu * 63.55
print("n(Cu2+) = C.V =", fr(n_Cu, 4), "mol ; m théorique de Cu =",
      fr(m_theo, 4), "g")
print("m déposée = 0,50 g ; rendement eta =", fr(0.50 / m_theo * 100, 1), "%")
```

::: demonstration
**Données.** Quantité initiale $n_0$ du réactif limitant ; coefficients tous égaux à 1 ; masse molaire $M$ ; masse obtenue $m_{obt}$.

**On cherche.** $\eta$.

**Raisonnement.** Démonstration directe : ici les coefficients valent 1. Le réactif limitant donne $x_{max} = n_0$, puis il se forme $n_0$ moles de cuivre, donc $m_{théo} = n_0 \, M$ ; enfin $\eta = m_{obt}/m_{théo}$.

**Conclusion.** $\eta = m_{obt}/(n_0 M)$ dans ce cas ; avec d'autres coefficients, voir l'exercice 7. Analyse d'unités : g / (mol × g/mol) = sans unité ✓.
:::

## Exercice 5 — Mélange stœchiométrique

**Difficulté : 2/5**

Pour $2\,\text{H}_2 + \text{O}_2 \rightarrow 2\,\text{H}_2\text{O}$, on mélange $n_0(\text{H}_2) = 0{,}60\,mol$ et $n_0(\text{O}_2) = 0{,}30\,mol$. Le mélange est-il stœchiométrique ? Que vaut $x_{max}$ ? Reste-t-il quelque chose ?

**Solution.** $n_{H_2}/2 = 0{,}60/2 = 0{,}30$ et $n_{O_2}/1 = 0{,}30$ : égaux → **mélange stœchiométrique**. $x_{max} = 0{,}30\,mol$ ; aucun reste (0 mol de H₂ et 0 mol de O₂ restants).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_H2, n_O2 = 0.60, 0.30
print("n(H2)/2 =", fr(n_H2 / 2, 2), "; n(O2)/1 =", fr(n_O2 / 1, 2),
      "-> égaux : mélange stœchiométrique")
print("x_max =", fr(min(n_H2 / 2, n_O2 / 1), 2), "mol ; aucun reste :",
      fr(n_H2 - 2 * 0.30, 2), "et", fr(n_O2 - 0.30, 2), "mol")
```

::: demonstration
**Données.** $n_{0A}/a$ et $n_{0B}/b$.

**On cherche.** Si le mélange est stœchiométrique.

**Raisonnement.** Démonstration directe : stœchiométrique = les deux rapports sont égaux : $n_{0A}/a = n_{0B}/b$, auquel cas $x_{max}$ les épuise tous les deux en même temps.

**Conclusion.** Mélange stœchiométrique ssi $n_{0A}/a = n_{0B}/b$ ; alors aucun réactif ne reste. Analyse d'unités : mol ✓.
:::

## Exercice 6 — Tableau complet

**Difficulté : 3/5**

Pour $4\,\text{Al} + 3\,\text{O}_2 \rightarrow 2\,\text{Al}_2\text{O}_3$, avec $n_0(\text{Al}) = 0{,}40\,mol$ et $n_0(\text{O}_2) = 0{,}45\,mol$ :

1. Qui est limitant ? 2. $x_{max}$ ? 3. Quantités finales des 3 espèces. 4. Masse d'alumine produite ($M = 101{,}96\,g/mol$).

**Solution.**

1. $0{,}40/4 = 0{,}100$ et $0{,}45/3 = 0{,}150$ : **Al limitant**.
2. $x_{max} = 0{,}1000\,mol$.
3. Al restant 0 ; O₂ restant $0{,}45 - 3 \times 0{,}100 = 0{,}150\,mol$ ; Al₂O₃ produit $2 \times 0{,}100 = 0{,}200\,mol$.
4. $m = 0{,}200 \times 101{,}96 = 20{,}392\,g$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
x_max = min(0.40 / 4, 0.45 / 3)
print("4 Al + 3 O2 -> 2 Al2O3 : x_max = min(0,40/4 ; 0,45/3) =", fr(x_max, 4),
      "mol (Al limitant)")
print("O2 restant =", fr(0.45 - 3 * x_max, 3), "mol ; n(Al2O3) =",
      fr(2 * x_max, 3), "mol")
print("m(Al2O3) =", fr(2 * x_max * 101.96, 3), "g")
```

::: demonstration
**Données.** $n_{0A}$, $n_{0B}$, coefficients ; $M$ du produit.

**On cherche.** Limitant, $x_{max}$, restes, masse produite.

**Raisonnement.** Démonstration directe : $x_{max} = \min(n_{0A}/a, n_{0B}/b)$ ; restes $= n_{0i} - \nu_i x_{max}$ ; produit $= \nu \, x_{max}$, masse $= \nu \, x_{max} \, M$.

**Conclusion.** Voir formules ci-dessus. Analyse d'unités : mol, puis mol × g/mol = g ✓.
:::

## Exercice 7 — Généralisation littérale : avancement et rendement

**Difficulté : 5/5**

Pour $a\,\text{A} + b\,\text{B} \rightarrow c\,\text{C} + d\,\text{D}$, avec $n_{0A}$ et $n_{0B}$ connus :

1. Exprimer littéralement $x_{max}$, le réactif limitant, les quantités finales et le rendement $\eta$ (masse $m_{obt}$ obtenue de C).
2. Application : retrouver l'exemple travaillé (HCl + NaOH, $n_{HCl} = 0{,}1000\,mol$, $n_{NaOH} = 0{,}0600\,mol$, $m_{obt}(\text{NaCl}) = 2{,}80\,g$).
3. Ouverture : toutes les réactions de ce chapitre sont **totales**, elles vont jusqu'à $x_{max}$. À quoi sert $x_{max}$ dans un dosage, en première ?

**Solution.**

1. $x_{max} = \min(n_{0A}/a, n_{0B}/b)$ ; limitant = argument du min ; restes $n_{0i} - \nu_i x_{max}$ ; $n_C = c \, x_{max}$ ; $\eta = m_{obt}/(c \, x_{max} \, M_C)$.
2. $x_{max} = \min(0{,}1000, 0{,}0600) = 0{,}0600\,mol$ (NaOH limitant) ; $\eta = 2{,}80/(1 \times 0{,}0600 \times 58{,}44) = 2{,}80/3{,}5066 \approx 79{,}8\,\%$ ✓.
3. Les dosages (1re spécialité) utilisent un mélange stœchiométrique : à l'équivalence, les deux réactifs s'épuisent en même temps.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def x_max_general(n0A, a, n0B, b):
    return min(n0A / a, n0B / b)
print("a A + b B -> c C + d D : x_max = min(n0A/a ; n0B/b)")
print("application exemple :", fr(x_max_general(0.1000, 1, 0.06000, 1), 5),
      "mol")
n_NaOH = 2.40 / 39.998
print("rendement : eta = n_obtenue / (c * x_max) =",
      fr((2.80 / 58.44) / n_NaOH * 100, 1), "%")
```

::: demonstration
**Données.** Équation $a\,\text{A} + b\,\text{B} \rightarrow c\,\text{C} + d\,\text{D}$ ; $n_{0A}$, $n_{0B}$ ; $m_{obt}$ de C.

**On cherche.** $x_{max}$, les restes, $\eta$.

**Raisonnement.** Démonstration directe : positivité : $x \leq n_{0A}/a$ et $x \leq n_{0B}/b$, donc $x_{max} = \min(\ldots)$ ; à $x_{max}$, $n_C = c \, x_{max}$, $m_{théo} = c \, x_{max} \, M_C$, d'où $\eta = m_{obt}/m_{théo}$.

**Conclusion.** $x_{max} = \min(n_{0A}/a, n_{0B}/b)$, $\eta = \dfrac{m_{obt}}{c \, x_{max} \, M_C} \leq 1$. Analyse d'unités : g/(mol × g/mol) = sans unité ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que veut dire « réactif limitant » ?
2. Pour CH₄ + 2 O₂, on a 1 mol de CH₄ et 1 mol de O₂. Qui est limitant ?
3. Quelle est l'unité de l'avancement ?
4. On attend 10 g et on obtient 8 g. Quel est le rendement ?
5. Un rendement peut-il dépasser 1 ?

**Solution**

1. C'est le réactif épuisé le premier : il arrête la réaction. À revoir : [Le réactif limitant et x_max](#le-reactif-limitant-et-x-max).
2. O₂ : $1/2 = 0{,}5$ est plus petit que $1/1 = 1$. À revoir : [Exercice 2 — Le réactif limitant](#exercice-2-le-reactif-limitant).
3. La mole. À revoir : [L'avancement x : où en est la réaction ?](#l-avancement-x-ou-en-est-la-reaction).
4. $8/10 = 0{,}80$, soit 80 %. À revoir : [Le rendement](#le-rendement).
5. Non. S'il dépasse 1, le produit est impur ou mal séché, ou le calcul est faux. À revoir : [Le rendement](#le-rendement).

## L'essentiel

- **Avancement** $x$ (mol) : $n_{réactif} = n_0 - \nu \, x$ ; $n_{produit} = \nu \, x$.
- **Avancement maximal** : $x_{max} = \min(n_{0i}/\nu_i)$ sur les réactifs ; le réactif au min est le **limitant**, l'autre est en excès.
- Mélange **stœchiométrique** : $n_{0A}/a = n_{0B}/b$ (aucun reste).
- **Rendement** : $\eta = m_{obt}/m_{théo} = n_{obt}/n_{théo} \leq 1$ (souvent exprimé en %).
- Tableau d'avancement : 3 lignes (initial, en cours à x, final à x_max), une colonne par espèce.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| n à l'avancement x | $n = n_0 - \nu x$ (réactif) ; $n = \nu x$ (produit) | mol | Exemple, ex. 1 |
| Avancement maximal | $x_{max} = \min(n_{0i}/\nu_i)$ | mol | Exemple, ex. 2, 6 |
| Réactif limitant | argument du min ci-dessus | — | Ex. 2, 3, 6 |
| Lecture graphique n(x) | x_max à la première droite à zéro | mol | Ex. 3 |
| Rendement | $\eta = m_{obt}/m_{théo}$ | % | Exemple, ex. 4, 7 |
| n₀ d'une solution | $n_0 = C \, V$ ($V$ en L) | mol | Ex. 4 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : réactif limitant et transformation totale.
- [Commission internationale des masses atomiques, *Standard Atomic Weights* (en anglais)](https://ciaaw.org/atomic-weights.htm) : masses atomiques utilisées pour les masses molaires.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Énergie, conversions, rendement — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)
- [Solutions et C = n/V (chapitre 3)](03-solutions-concentration-molaire.md)
