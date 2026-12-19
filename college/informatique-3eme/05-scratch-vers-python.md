---
id: Timmy-NSI-3EM-PYT-005
titre: De Scratch à Python
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, scratch, python, blocs, fonctions, événements, indentation, print, input]
ordre: 5
resume: Scratch programme par blocs colorés ; Python s'écrit en lignes de texte indentées. Les mêmes idées : événements (« quand le drapeau est cliqué » → fonction main), mouvements, conditions (« si » → if), boucles (« répéter » → for / while), variables. Python s'exécute ici dans la page avec les blocs ```python run. Le robot de la cellule se programme avec les deux langages.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [boucles et variables](04-boucles-variables.md), [séquence et condition](03-algorithmes-sequence-condition.md) · **Sert à** : [données structurées et CSV](06-donnees-structurees-csv-tableaux.md), [recherche et tri](07-recherche-tri-algorithmes.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md) → SNT/NSI 2de (bases de Python) · [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : écrire, mettre au point et exécuter un programme par blocs

# Ce que la notion représente

## Deux langages, mêmes idées

**Scratch** programme par **blocs** que l'on emboîte (comme des Lego). **Python** s'écrit en **texte**, ligne par ligne, avec l'**indentation** (les espaces en début de ligne) qui dit quelles instructions sont « dans » un bloc. Le tableau de correspondance :

| Scratch (bloc) | Python (texte) |
|---|---|
| quand le drapeau vert est cliqué | `def main():` puis appel, ou code au niveau 0 |
| avancer de 10 pas | `avancer(10)` |
| si <(x) < (50)> alors | `if x < 50:` |
| répéter 10 fois | `for i in range(10):` |
| attendre jusqu'à ce que <...> | `while not (...):` |
| mettre [compteur ▼] à 0 | `compteur = 0` |
| dire [Bonjour] pendant 2 secondes | `print("Bonjour")` |

::: facile
Scratch = blocs à emboîter. Python = texte indenté.
« répéter 10 fois » → `for i in range(10):`
« si … alors » → `if …:`
Les deux langages résolvent les mêmes problèmes.
:::

## Un programme Python dans la page

Les blocs ` ```python run ` de ce cours s'exécutent dans ta page (comme Pyodide) : modifie le code et relance pour voir. Exemple :

```python run
print("Bonjour la cellule de palettisation !")
```

## Fonctions et événements

En Scratch, tout part du bloc « quand le drapeau est cliqué ». En Python, on définit une **fonction** (un bloc nommé réutilisable) puis on l'appelle :

```python run
def saluer(nom):
    print("Bonjour", nom)

saluer("Timmy")   # appelle la fonction
saluer("cellule M221")
```

# Les formules

## Structures Python de base

```python
# commentaire
variable = valeur            # affectation (← en pseudo-code)
print(variable)                # afficher
x = int(input("..."))         # lire un nombre au clavier

if condition:                 # si … alors
    instruction
else:                         # sinon
    instruction

for i in range(n):             # répéter n fois (i de 0 à n-1)
    instruction

while condition:              # tant que
    instruction
```

**Ce que cela représente.**

- **Données.** Le robot de la cellule doit saluer 3 opérateurs.
- **Méthode.** Une boucle `for` appelle la fonction `saluer` 3 fois.
- **Résultat.** Trois lignes « Bonjour … » s'affichent.
- **Interprétation.** `range(3)` produit 0, 1, 2 : la boucle fait 3 tours.

| Élément | Rôle | Exemple |
|---|---|---|
| `=` | affectation | `compteur = 0` |
| `==` | test d'égalité | `if capteur == 1:` |
| `print(...)` | afficher | `print(total)` |
| `input(...)` | lire | `n = int(input("nb ? "))` |
| `for i in range(n):` | répéter n fois | `for i in range(12):` |
| `while cond:` | tant que | `while stock >= 20:` |
| `def f(x):` | définir une fonction | `def saluer(nom):` |
| indentation (4 espaces) | dire « dans le bloc » | lignes sous le `if` |

## Le regard du Système international

- Python calcule avec des nombres sans unité ; pour les grandeurs réelles, on garde l'unité dans le nom de la variable (`duree_s`, `prix_EUR`) — unités SI : m, kg, s, A, K, mol, cd (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Virgule décimale : en Python, le point est obligatoire (`3.14`), même si le texte du cours utilise la virgule française (`3,14`) — c'est la syntaxe du langage, pas une faute.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Scratch (blocs)"] -->|"mêmes idées"| P["Python (texte indenté)"]
    P --> C["Conditions : if / else"]
    P --> B["Boucles : for / while"]
    P --> F["Fonctions : def"]
    C --> O["Objets programmables (ch. 8)<br/>automate M221"]
    B --> D["Données structurées (ch. 6)"]
```

Les chapitres 3 et 4 ont écrit des algorithmes en pseudo-code ; ce chapitre les traduit en **Python**, le langage textuel utilisé ensuite (SNT 2de, NSI lycée). Le [chapitre 9 de la technologie](../technologie-3eme/09-programmation-robotique.md) applique ces boucles au robot à ventouses.

# Exemple travaillé

**Compter les cartons d'une palette en Python.** 5 couches de 12 cartons : écrire le programme, l'exécuter, vérifier.

```python run
total = 0
for couche in range(5):          # 5 couches (0 à 4)
    for carton in range(12):    # 12 cartons par couche
        total += 1
print("cartons sur la palette :", total)
print("vérification : 5 × 12 =", 5 * 12)
```

**Étape 1, lire le code.** Deux boucles imbriquées : la boucle externe tourne 5 fois, l'interne 12 fois à chaque tour.

**Étape 2, le résultat.** 60 cartons, vérifié par 5 × 12 ✓.

**Étape 3, avec une condition.** N'empiler que si le carton est présent :

```python run
capteurs = [1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1]   # 12 capteurs de la couche
empiles = 0
for c in capteurs:
    if c == 1:
        empiles += 1
print("cartons réellement empilés :", empiles, "sur 12")
```

![1. Les blocs Scratch « répéter 12 fois » et « si capteur = 1 ». 2. Le code Python équivalent avec for et if, résultat 60 cartons](img/python-exemple-cartons.svg)

**Sur le graphe.** Le panneau 1 montre les blocs Scratch ; le panneau 2 le Python équivalent et le résultat.

**Étape 4, interpréter.** `range(5)` va de 0 à 4 (5 valeurs) : en Python, les boucles commencent souvent à 0 — piège classique.

# Pièges classiques

> **Piège 1** : oublier les deux-points `:`. En Python, `if x > 0` sans `:` est une erreur de syntaxe **Détection :** chaque `if`, `for`, `while`, `def` se termine par `:`.

> **Piège 2** : oublier l'indentation. Les lignes « dans » le bloc doivent être décalées (4 espaces) **Détection :** Python refuse de compiler sans indentation cohérente.

> **Piège 3** : confondre `=` et `==`. `x = 5` affecte ; `x == 5` teste. Dans un `if`, c'est `==` **Détection :** dans un test, chercher `==`.

> **Piège 4** : `range(n)` va de 0 à n−1. `for i in range(12)` fait bien 12 tours, mais i vaut 0…11, pas 1…12 **Détection :** pour i de 1 à 12, écrire `range(1, 13)`.

> **Piège 5** : le point décimal dans le code. Python exige `3.14`, pas `3,14` (la virgule sépare les arguments) **Détection :** dans le code, toujours le point ; dans le texte du cours, la virgule française.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Premier programme (×1)

Écrire un programme qui affiche le prix TTC de 2 pièces à 25 € HT (TVA 20 %).

**Solution.**

```python run
prix_HT = 25
n = 2
prix_TTC = n * prix_HT * 1.20
print("prix TTC =", prix_TTC, "€")
```

Résultat : 60 €.

::: demonstration

**Données.** n = 2, prix_HT = 25 €, TVA = 20 % = 0,20.

**On cherche.** Le prix TTC.

**Raisonnement.** TTC = HT × (1 + 0,20) = HT × 1,20.

**Conclusion.** prix_TTC = n × prix_HT × 1,20 = 60 € ✓.

:::

## Exercice 2 — Condition en Python (×2)

Lire un nombre au clavier et afficher « carton OK » s'il pèse 12 kg, « carton à contrôler » sinon. (Simulé ici avec une variable.)

**Solution.**

```python run
poids = 12
if poids == 12:
    print("carton OK")
else:
    print("carton à contrôler")
```

::: demonstration

**Données.** poids, seuil 12.

**On cherche.** Le message.

**Raisonnement.** `if poids == 12:` teste l'égalité ; sinon le bloc `else` s'exécute.

**Conclusion.** Deux chemins exclusifs ✓.

:::

## Exercice 3 — Boucle for, somme des 12 cartons (×3)

Chaque carton pèse 12 kg. Calculer la masse d'une couche de 12 cartons avec une boucle.

**Solution.**

```python run
masse_couche = 0
for i in range(12):
    masse_couche += 12
print("masse de la couche :", masse_couche, "kg")
print("vérification : 12 × 12 =", 12 * 12, "kg")
```

::: demonstration

**Données.** 12 cartons de 12 kg.

**On cherche.** La masse totale.

**Raisonnement.** Accumulateur : masse ← 0 ; répéter 12 fois : masse ← masse + 12.

**Conclusion.** masse = 12 × 12 = 144 kg ✓.

:::

## Exercice 4 — Boucle while, seuil de stock (×4, exercice pivot : cellule de palettisation)

Reprendre l'exercice 4 du chapitre 4 en Python : stock = 100, tant que stock ≥ 20, retirer 12 (une palette). Afficher le stock final et le nombre de palettes.

**Solution.**

```python run
stock = 100
palettes = 0
while stock >= 20:
    stock -= 12
    palettes += 1
print("palettes =", palettes, "; stock final =", stock)
```

Résultat : palettes = 7, stock final = 16 ✓.

::: demonstration

**Données.** stock = 100, seuil 20, retrait 12.

**On cherche.** stock final et palettes.

**Raisonnement.** Après p palettes, stock = 100 − 12p ; arrêt quand 100 − 12p < 20, soit p ≥ 7. Stock final = 16.

**Conclusion.** `while stock >= 20:` tourne 7 fois ✓.

:::

## Exercice 5 — Fonction et boucle en lettres (×5, synthèse)

1. Écrire une fonction `prix_TTC(n, p)` qui renvoie le prix TTC de n pièces à p € (TVA 20 %), avec remise 10 % si le total dépasse 100 €.
2. L'appeler pour (3, 25) et (10, 25).
3. Généraliser : la fonction `puissance2(n)` qui renvoie 2ⁿ par une boucle. Vérifier pour n = 10.

**Solution.**

```python run
def prix_TTC(n, p):
    total = n * p * 1.20
    if total > 100:
        total = total * 0.90
    return total

def puissance2(n):
    r = 1
    for _ in range(n):
        r *= 2
    return r

print("(3, 25) ->", prix_TTC(3, 25), "€")      # 90, pas de remise
print("(10, 25) ->", prix_TTC(10, 25), "€")     # 300 -> 270 €
print("2^10 =", puissance2(10), "(attendu 1024)")
```

::: demonstration

**Théorème.** `prix_TTC(n, p)` = 1,20 n p si 1,20 n p ≤ 100, sinon 1,08 n p. `puissance2(n)` = 2ⁿ.

**Démonstration.** Voir chapitre 3 (prix) et chapitre 4 (récurrence : r_{k+1} = 2 r_k, r_0 = 1, donc r_n = 2ⁿ) ✓.

:::

# Ce qu'il faut retenir

- Scratch (blocs) et Python (texte indenté) : **mêmes idées** (séquence, condition, boucle, variable, fonction).
- Python : `=` affecte, `==` teste ; `:` après if/for/while/def ; indentation de 4 espaces ; `print()` affiche ; `input()` lit.
- `for i in range(n):` va de **0 à n−1** ; `range(1, n+1)` de 1 à n.
- `while cond:` tant que la condition est vraie — la variable du test doit évoluer.
- `def ma_fonction(x):` définit un bloc réutilisable.
- Dans le code, le **point** décimal (`3.14`) ; dans le texte du cours, la **virgule** (`3,14`).
- Image mentale : le code Python est une recette écrite, avec des retraits pour les « sous-étapes ».

# Récapitulatif / antisèche

| Ce que je veux faire | En Scratch | En Python |
|---|---|---|
| Au démarrage | quand ⚑ cliqué | `def main():` ou code direct |
| Afficher | dire … | `print(…)` |
| Lire | demander … | `input(…)` |
| Affecter | mettre [x] à … | `x = …` |
| Tester | si <…> alors | `if …:` (avec `==`) |
| Répéter n fois | répéter n fois | `for i in range(n):` |
| Tant que | attendre jusqu'à / répéter jusqu'à | `while …:` |
| Fonction | bloc « définir » | `def f(x):` |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Scratch — le site officiel (programmer par blocs)](https://scratch.mit.edu/)
- [Python — la documentation officielle en français](https://docs.python.org/fr/3/)
- [YouTube — Python pour débutants, boucles for while, fonctions](https://www.youtube.com/results?search_query=python+d%C3%A9butant+boucle+for+while+fonction+cours)
- [Programmation et robotique (technologie 3e, ch. 9)](../technologie-3eme/09-programmation-robotique.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
