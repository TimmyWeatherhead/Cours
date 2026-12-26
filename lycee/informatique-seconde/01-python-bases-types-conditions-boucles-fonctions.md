---
id: Timmy-INF-2DE-PBAS-001
titre: Programmation Python (1) — types, variables, conditions, boucles, fonctions
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, python, types, variables, conditions, boucles, fonctions]
ordre: 1
resume: Python est le langage de SNT : des variables typées (int, float, str, bool), des conditions (if, elif, else), des boucles (for, while) et des fonctions (def, return). On écrit un programme comme on rembobine un calcul : étape par étape, en vérifiant à chaque fois.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [programmation et robotique en 3e](../../college/technologie-3eme/09-programmation-robotique.md) (SI… ALORS, TANTQUE… FAIRE sur l'automate M221) · [équations et calcul littéral](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) · **Sert à** : [listes, dictionnaires, tuples](02-python-listes-dictionnaires-tuples.md) · [données structurées CSV/JSON](07-donnees-structurees-csv-json-tables.md) · [algorithmes de recherche et de tri](08-algorithmes-recherche-tri-complexite.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : variables, instructions conditionnelles, boucles et fonctions en Python

**À la fin de ce cours, vous saurez :**

- donner le type d'une valeur et la convertir (exercice 1) ;
- écrire une condition avec plusieurs seuils (exercice 2) ;
- utiliser le quotient et le reste d'une division (exercice 3) ;
- répéter un calcul avec une boucle (exercices 4 et 5) ;
- écrire une fonction qui renvoie un résultat (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les variables et les types

Un programme manipule des données. Une **variable** est une étiquette que l'on colle sur une valeur stockée en mémoire. En Python, chaque valeur porte un **type** : `int` (entier, ex. $2025$), `float` (nombre décimal, ex. $3{,}5$), `str` (texte, ex. `"SNT"`), `bool` (booléen : `True` ou `False`).

L'**affectation** se note `=` : `note = 14` se lit « note prend la valeur 14 ». Attention : `=` n'est pas le test d'égalité (qui s'écrit `==`).

![Les quatre types de base : int 2025, float 3,5, str 'SNT', bool True/False ; type(x) renvoie le type de x](img/01-types-base.svg)

::: facile
Une variable est une **étiquette** sur une valeur.
`=` affecte : `x = 5` se lit « x prend la valeur 5 ».
Quatre types de base : `int`, `float`, `str`, `bool`.
`type(x)` renvoie le type de la valeur de `x`.
:::

## Les conditions : tester avant d'agir

Un programme ne se déroule pas toujours en ligne droite : il **teste** une condition et choisit un bloc. En Python :

```python
if note >= 16:
    app = "TB"
elif note >= 14:
    app = "B"
elif note >= 12:
    app = "AB"
elif note >= 10:
    app = "P"
else:
    app = "AJ"
```

Chaque bloc est **indenté** (décalé de 4 espaces) : l'indentation définit le bloc, elle remplace les accolades d'autres langages. Les opérateurs de comparaison sont `==`, `!=`, `<`, `<=`, `>`, `>=`.

::: facile
Un programme peut choisir.
`if` pose une question.
La réponse est vraie ou fausse.
Le bloc décalé s'exécute si la réponse est vraie.
`else` contient ce qu'on fait sinon.
:::

## Les boucles : répéter sans recopier

Quand une action se répète, on écrit une **boucle**. `for i in range(1, 101):` fait parcourir à `i` les entiers de 1 à 100 (100 exclu). `while condition:` répète le bloc **tant que** la condition est vraie. Il faut que la condition devienne fausse un jour, sinon la boucle ne s'arrête jamais.

![La boucle for : range(1, 101) fait parcourir i de 1 à 100 ; la somme vaut 5050, comme la formule n(n+1)/2 = 100×101/2](img/01-boucle-for.svg)

::: facile
Une boucle répète un bloc.
`for` répète un nombre de fois connu.
`while` répète tant qu'une condition est vraie.
`range(1, 4)` donne 1, 2 et 3.
:::

## Les fonctions : nommer un morceau de programme

Une **fonction** est un morceau de programme nommé, avec des **paramètres** en entrée et une valeur renvoyée par `return` : `def ttc(ht): return ht * 1.20` définit la fonction `ttc`, appelée ensuite par `ttc(250)`.

Nommer un calcul, c'est exactement le geste du chapitre de 3e « remonter une formule » : on donne un nom à un enchaînement d'opérations pour le réutiliser.

::: facile
Une **fonction** se déclare avec `def`, s'appelle par son nom.
`return` renvoie la valeur calculée.
Une boucle `for` parcourt une plage ; `while` répète tant que.
Toujours indenter le corps des blocs.
:::

# Les formules

| Construction | Syntaxe | Exemple | Effet |
|---|---|---|---|
| Affectation | `x = valeur` | `note = 14` | `note` vaut 14 |
| Conversion | `int(...)`, `float(...)`, `str(...)` | `int("2025")` | vaut 2025 (int) |
| Test | `if c:` / `elif c:` / `else:` | voir ci-dessus | choisit un bloc |
| Boucle bornée | `for i in range(a, b):` | `range(1, 101)` | $i$ de $a$ à $b-1$ |
| Boucle tant que | `while c:` | `while b != 0:` | répète tant que $c$ |
| Fonction | `def f(p): ... return r` | `def ttc(ht): return ht * 1.20` | `ttc(250)` vaut $300{,}0$ |
| Division entière, reste | `//` et `%` | `2025 // 10`, `2025 % 10` | $202$ et $5$ |

**Opérateurs usuels.** Arithmétiques : `+`, `-`, `*`, `/` (division décimale), `//` (quotient entier), `%` (reste), `**` (puissance). Comparaison : `==`, `!=`, `<`, `<=`, `>`, `>=`. Logiques : `and`, `or`, `not`.

## Le regard du Système international

- La mémoire de l'ordinateur se mesure en **octets** : $1\,\text{o} = 8\,\text{bits}$ ; les tailles de fichiers se lisent en ko, Mo, Go ($1\,\text{ko} = 1\,000\,\text{o}$ ; en mémoire on compte aussi en kibioctets, $1\,\text{Kio} = 1\,024\,\text{o}$). Les **préfixes SI** k, M, G sont des puissances de 10 : $1\,\text{kbit/s} = 1000\,\text{bit/s}$. Le **débit** se mesure en bit/s (BIPM : la seconde s est l'unité de base du SI, $1\,\text{Hz} = 1\,\text{s}^{-1}$, https://www.bipm.org/fr/measurement-units/si-base-units).
- Un programme s'exécute dans le **temps**, mesuré en secondes (s, unité de base du SI). On convertit avant de calculer : $1\,\text{h} = 3600\,\text{s}$, $1\,\text{min} = 60\,\text{s}$, $1\,\text{km} = 1000\,\text{m}$.
- Tableau d'homogénéité des formules du chapitre :

| Formule | Vérification | Résultat |
|---|---|---|
| $v = d / t$ | m / s | m/s ✓ |
| $d = v \times t$ | (m/s) × s | m ✓ |
| $1\,\text{km/h} = 1000\,\text{m} / 3600\,\text{s}$ | m / s | m/s ✓ ($90\,\text{km/h} = 25\,\text{m/s}$) |
| $E = P \times t$ | W × s | J ✓ ($1\,\text{J} = 1\,\text{W·s}$) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e technologie : SI...ALORS,<br/>TANTQUE (automate M221)"] --> B["2de SNT :<br/>if, elif, else"]
    B --> C["for / while<br/>(ch. 1)"]
    C --> D["def, return :<br/>les fonctions (ch. 1)"]
    D --> E["listes, dictionnaires,<br/>tuples (ch. 2)"]
    E --> F["recherche, tris,<br/>complexité (ch. 8)"]
```

En 3e, le programme du M221 utilisait SI… ALORS et TANTQUE… FAIRE ([chapitre 9 de technologie](../../college/technologie-3eme/09-programmation-robotique.md)) : ce chapitre traduit ces mêmes idées en Python. Les fonctions généralisent le geste « remonter une formule » ([chapitre 6 de maths 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)) : un calcul nommé, réutilisable, vérifiable.

# Exemple travaillé

**Prix TTC et mentions.** Un commerçant vend des articles avec une TVA de $20\,\%$. Écrire une fonction `ttc(ht)` qui calcule le prix TTC, et une fonction `mention(note)` qui renvoie l'appréciation. Appliquer à $ht = 250\,\text{EUR}$ et aux notes $[8 ; 11 ; 13 ; 15 ; 17]$.

**Étape 1, la fonction ttc.** La TVA de $20\,\%$ signifie « ajouter $20\,\%$ du prix HT » : $ttc = ht \times 1{,}20$.

$$ttc(250) = 250 \times 1{,}20 = 300{,}0\,\text{EUR}$$

**Étape 2, contrôle par l'autre chemin.** $20\,\%$ de 250 vaut $250 \times 0{,}20 = 50$ ; donc $250 + 50 = 300\,\text{EUR}$ ✓ (et $ttc(100) = 120{,}0\,\text{EUR}$).

**Étape 3, la fonction mention.** Des `if`/`elif` en cascade, du plus grand seuil au plus petit :

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def ttc(ht):
    return ht * 1.20
def mention(note):
    if note >= 16:
        return "TB"
    elif note >= 14:
        return "B"
    elif note >= 12:
        return "AB"
    elif note >= 10:
        return "P"
    return "AJ"
print("ttc(250) =", fr(ttc(250), 1), "EUR ; ttc(100) =", fr(ttc(100), 1),
      "EUR")
notes = [8, 11, 13, 15, 17]
for n in notes:
    print("note", n, "->", mention(n))
```

**Étape 4, lecture des résultats.** `ttc(250)` affiche $300{,}0$ et `ttc(100)` affiche $120{,}0$ ; les notes donnent AJ, P, AB, B, TB.

![La droite ttc = 1,2 × ht de 0 à 300 EUR, de pente 1,2 : le point (250 ; 300,0) donne ttc(250) = 300,0 EUR](img/01-graphe-ttc.svg)

**Sur le graphe.**

- **Droite.** Le prix TTC est **proportionnel** au prix HT (fil 1) : une droite passant par l'origine, de pente $1{,}2$.
- **Lecture.** On monte à $ht = 250\,\text{EUR}$ sur l'axe horizontal, on rejoint la droite, on lit $300{,}0\,\text{EUR}$ sur l'axe vertical.
- **Interprétation.** La pente $1{,}2$ est le « coefficient de TVA » : c'est le même $1{,}2$ que dans la fonction `ttc`.

**Étape 5, interpréter.** Une fonction est un contrat : on donne une entrée, elle rend une sortie. Ici le contrat est « × 1,20 », lisible à la fois dans le code et sur le graphe.

# Pièges classiques

> **Piège classique** : confondre `=` et `==`. `x = 5` affecte ; `x == 5` teste l'égalité et renvoie un booléen. Dans un `if`, écrire `if x = 5:` est une erreur de syntaxe. **Détection** : le test d'égalité est toujours `==`.

> **Piège n°2** : oublier l'indentation. En Python, le bloc après `if`, `for`, `while`, `def` se repère à l'indentation (4 espaces). Un bloc non indenté sort de la boucle. **Détection** : chaque `:` ouvre un bloc indenté.

> **Piège n°3** : confondre `/` et `//`. `7 / 2` vaut $3{,}5$ (float) ; `7 // 2` vaut $3$ (quotient entier). **Détection** : penser « division décimale » ou « division entière » avant d'écrire.

> **Piège n°4** : `float("3,5")` échoue. Python lit le point décimal, pas la virgule : `float("3,5")` lève une erreur. Dans le **code**, on écrit toujours `3.5` ; la virgule française n'apparaît que dans les affichages. **Détection** : à l'intérieur des guillemets du code, point obligatoire.

> **Piège n°5** : oublier `return`. Une fonction sans `return` renvoie `None` (rien), et `None + 1` fait échouer le programme. **Détection** : une fonction qui calcule quelque chose doit finir par `return`.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Types et conversions

Quel est le type de `2025`, de `3.5`, de `"SNT"`, de `True` ? Convertir : `int("2025")`, `float("3.5")`, `str(42)`, `bool(0)`.

**Solution.** `type(2025)` → `int` ; `type(3.5)` → `float` ; `type("SNT")` → `str` ; `type(True)` → `bool`. Conversions : `int("2025")` vaut l'entier $2025$ ; `float("3.5")` vaut $3{,}5$ ; `str(42)` vaut le texte `"42"` ; `bool(0)` vaut `False` (0 est « faux »).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print(type(2025).__name__, type(3.5).__name__, type("SNT").__name__,
      type(True).__name__)
print("int('2025') =", int("2025"), "; float('3.5') =", fr(float("3.5"), 1),
      "; str(42) =", str(42), "; bool(0) =", bool(0))
```

::: demonstration
**Données.** Une valeur Python $x$.

**On cherche.** Son type et les conversions usuelles.

**Raisonnement.** Démonstration directe : chaque valeur a un type unique ; `int`, `float`, `str`, `bool` convertissent quand la conversion a un sens (texte d'entier → entier, texte de décimal à point → décimal).

**Conclusion.** $type(x) \in \{\text{int}, \text{float}, \text{str}, \text{bool}\}$. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — La fonction mention

Qu'affichent `mention(13)`, `mention(9)`, `mention(16)` avec la fonction de l'exemple ?

**Solution.** Parcours des seuils de haut en bas : 13 est entre 12 et 14 → `"AB"` ; 9 est sous 10 → `"AJ"` ; 16 atteint le premier seuil → `"TB"`.

```python run
def mention(note):
    if note >= 16:
        return "TB"
    elif note >= 14:
        return "B"
    elif note >= 12:
        return "AB"
    elif note >= 10:
        return "P"
    return "AJ"
print("mention(13) =", mention(13), "; mention(9) =", mention(9),
      "; mention(16) =", mention(16))
```

::: demonstration
**Données.** Une note $n$ et des seuils $s_1 > s_2 > s_3 > s_4$.

**On cherche.** L'appréciation.

**Raisonnement.** Démonstration directe : les `elif` testent les seuils par ordre décroissant ; le premier vrai gagne. Si aucun n'est vrai, le `else` s'exécute.

**Conclusion.** La condition s'écrit $s_4 \leq n < s_3 \Rightarrow$ appréciation 3, etc. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Division entière et reste

Calculer `2025 // 10` et `2025 % 10`. À quoi servent-ils ?

**Solution.** `2025 // 10` = $202$ (quotient) et `2025 % 10` = $5$ (reste) : on a $2025 = 202 \times 10 + 5$. Le reste donne le **dernier chiffre** en base 10 ; le quotient « enlève » ce chiffre.

```python run
print("2025 // 10 =", 2025 // 10, "; 2025 % 10 =", 2025 % 10)
print("2025 = 202 x 10 + 5")
```

::: demonstration
**Données.** Deux entiers $a$ et $b$, $b > 0$.

**On cherche.** $q = a // b$ et $r = a \% b$.

**Raisonnement.** Démonstration directe : division euclidienne : il existe un unique couple $(q, r)$ tel que $a = b \times q + r$ avec $0 \leq r < b$. Alors $q = \lfloor a/b \rfloor$ et $r = a - b\,q$.

**Conclusion.** $a = b\,(a // b) + (a \% b)$. Analyse d'unités : sans unité (entiers).
:::

## Exercice 4 (×3) — Somme des entiers de 1 à 100

Calculer la somme $S = 1 + 2 + \dots + 100$ avec une boucle `for`, puis avec la formule $S = n(n+1)/2$. Comparer.

**Solution.** Boucle : `s = 0 ; for i in range(1, 101): s += i` donne $S = 5050$. Formule : $S = 100 \times 101 / 2 = 5050$ ✓. Les deux chemins donnent le même résultat.

```python run
s = 0
for i in range(1, 101):
    s += i
print("boucle : somme de 1 a 100 =", s, "; formule n(n+1)/2 =", 100 * 101 // 2)
```

::: demonstration
**Données.** Un entier $n \geq 1$.

**On cherche.** $S = \sum_{i=1}^{n} i$.

**Raisonnement.** Démonstration directe : on écrit $S$ en avant et en arrière : $2S = (1 + n) + (2 + (n-1)) + \dots + (n + 1) = n \times (n+1)$, chaque parenthèse valant $n+1$.

**Conclusion.** $S = \dfrac{n(n+1)}{2}$. Analyse d'unités : sans unité.
:::

## Exercice 5 (×3) — Table de multiplication

Afficher le plus grand produit de la table de 7 (`7 × 10`) et la somme des produits de 1 à 10.

**Solution.** Plus grand produit : $7 \times 10 = 70$. Somme : $7 \times (1 + 2 + \dots + 10) = 7 \times 55 = 385$ (avec la formule de l'exercice 4, $10 \times 11 / 2 = 55$).

```python run
print("7 x 10 =", 7 * 10, "; somme de la table de 7 (1..10) =",
      7 * sum(range(1, 11)))
```

::: demonstration
**Données.** Un entier $k$ et un entier $n$.

**On cherche.** La somme $\sum_{i=1}^{n} k \times i$.

**Raisonnement.** Démonstration directe : on factorise par $k$ : $\sum k\,i = k \sum i = k \times \dfrac{n(n+1)}{2}$.

**Conclusion.** Somme de la table de $k$ : $\dfrac{k\,n(n+1)}{2}$. Analyse d'unités : sans unité.
:::

## Exercice 6 (×4, pivot SI inter-matières : vitesse et durée) — km/h en m/s

Une voiture roule à $90\,\text{km/h}$. Convertir en m/s, puis calculer la distance parcourue en $40\,\text{s}$. Rappeler les conversions SI : $1\,\text{km} = 1000\,\text{m}$, $1\,\text{h} = 3600\,\text{s}$.

**Solution.** $v = 90\,\text{km/h} = \dfrac{90000\,\text{m}}{3600\,\text{s}} = 25{,}0\,\text{m/s}$ (même formule $v = d/t$ qu'en physique-chimie). Distance : $d = v \times t = 25{,}0 \times 40 = 1000{,}0\,\text{m} = 1{,}0\,\text{km}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v_ms = 90 * 1000 / 3600
print("90 km/h =", fr(v_ms, 1), "m/s car 90000 m / 3600 s")
d = v_ms * 40
print("en 40 s : d = v x t =", fr(d, 1), "m =", fr(d / 1000, 1), "km")
```

::: demonstration
**Données.** Une vitesse $v$ en km/h, une durée $t$ en s.

**On cherche.** $v$ en m/s et $d = v\,t$.

**Raisonnement.** Démonstration directe : $1\,\text{km/h} = \dfrac{1000\,\text{m}}{3600\,\text{s}} = \dfrac{1}{3{,}6}\,\text{m/s}$. Donc $v_{m/s} = v_{km/h} / 3{,}6$. Puis $d = v \times t$ (m/s × s = m).

**Conclusion.** $90\,\text{km/h} = 25\,\text{m/s}$ ; $d = 1000\,\text{m}$. Analyse d'unités : (m/s) × s = m ✓.
:::

## Exercice 7 (×5, généralisation) — L'algorithme d'Euclide

Écrire une fonction `pgcd(a, b)` avec une boucle `while` (algorithme d'Euclide), appliquée à $252$ et $105$. Combien d'étapes ?

**Solution.** Tant que $b \neq 0$, on remplace $(a, b)$ par $(b, a \% b)$ : $252 = 2 \times 105 + 42$ ; $105 = 2 \times 42 + 21$ ; $42 = 2 \times 21 + 0$. Le pgcd vaut $21$, atteint en $3$ étapes.

```python run
def pgcd(a, b):
    etapes = 0
    while b != 0:
        a, b = b, a % b
        etapes += 1
    return a, etapes
g, n = pgcd(252, 105)
print("pgcd(252, 105) =", g, "en", n, "etapes")
```

::: demonstration
**Données.** Deux entiers $a \geq b > 0$.

**On cherche.** $pgcd(a, b)$.

**Raisonnement.** Démonstration directe : invariant : $pgcd(a, b) = pgcd(b, a \% b)$ car tout diviseur commun de $a$ et $b$ divise $a - b\,q = r$. Terminaison : la suite des restes $r$ vérifie $0 \leq r < b$, elle est strictement décroissante d'entiers positifs, donc elle atteint 0.

**Conclusion.** Quand $b = 0$, $a$ est le pgcd. Analyse d'unités : sans unité.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que vaut `range(1, 5)`, nombre par nombre ?
2. Quelle différence entre `=` et `==` ?
3. Que valent `17 // 5` et `17 % 5` ?
4. Que renvoie une fonction qui n'a pas de `return` ?
5. À quoi sert l'indentation ?

**Solution**

1. 1, 2, 3, 4 : la borne de droite est exclue. À revoir : [Les boucles : répéter sans recopier](#les-boucles-repeter-sans-recopier).
2. `=` range une valeur dans une variable. `==` compare deux valeurs. À revoir : [Pièges classiques](#pieges-classiques).
3. 3 et 2, car $17 = 3 \times 5 + 2$. À revoir : [Exercice 3 (×2) — Division entière et reste](#exercice-3-2-division-entiere-et-reste).
4. `None`, c'est-à-dire rien. À revoir : [Pièges classiques](#pieges-classiques).
5. Elle montre quelles lignes appartiennent au bloc. À revoir : [Les conditions : tester avant d'agir](#les-conditions-tester-avant-d-agir).

## L'essentiel

- Une **variable** (`x = 5`) mémorise une valeur typée : `int`, `float`, `str`, `bool`.
- `if / elif / else` teste ; `for i in range(a, b)` parcourt ; `while c:` répète tant que.
- `def f(p): ... return r` définit une **fonction** ; l'indentation (4 espaces) définit les blocs.
- `//` quotient entier, `%` reste, `/` division décimale ; dans le code, le décimal s'écrit avec un **point**.
- Toujours vérifier un résultat par un second chemin (boucle vs formule, conversion SI).

# Récapitulatif / antisèche

| Ce que je veux faire | Syntaxe | Exemple |
|---|---|---|
| Affecter une valeur | `x = 14` | `note = 14` |
| Tester | `if c: ... elif ...: ... else: ...` | `if note >= 10:` |
| Parcourir une plage | `for i in range(1, 101):` | somme de 1 à 100 |
| Répéter tant que | `while b != 0:` | pgcd d'Euclide |
| Définir une fonction | `def f(p): return r` | `def ttc(ht): return ht * 1.20` |
| Quotient / reste | `a // b`, `a % b` | `2025 // 10 = 202`, `2025 % 10 = 5` |
| Convertir km/h → m/s | `v / 3,6` | `90 km/h = 25,0 m/s` |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : variables, conditions, boucles et fonctions.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Variables », université Paris Cité](https://python.sdv.u-paris.fr/02_variables/) : types et conversions.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Tests », université Paris Cité](https://python.sdv.u-paris.fr/06_tests/) : conditions et indentation.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Boucles et comparaisons », université Paris Cité](https://python.sdv.u-paris.fr/05_boucles_comparaisons/) : boucles `for` et `while`.
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, « Fonctions », université Paris Cité](https://python.sdv.u-paris.fr/10_fonctions/) : paramètres et `return`.
- [Fondation Python, *Le tutoriel Python*, « D'autres outils de contrôle de flux », en français](https://docs.python.org/fr/3/tutorial/controlflow.html) : documentation officielle de Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
