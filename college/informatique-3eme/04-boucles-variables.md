---
id: Timmy-NSI-3EM-BOU-004
titre: Boucles et variables
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, boucle, tant que, répéter, pour, variable, accumulateur, initialisation]
ordre: 4
resume: Une boucle répète des instructions : « tant que » une condition est vraie, ou « répéter n fois ». Une variable est une boîte qui stocke une valeur qu'on peut changer (initialisation, incrémentation). Exemple : compter les 12 cartons d'une couche de la cellule de palettisation, ou calculer la somme 1 + 2 + … + 100.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [séquence et condition](03-algorithmes-sequence-condition.md) · **Sert à** : [Scratch vers Python](05-scratch-vers-python.md), [recherche et tri](07-recherche-tri-algorithmes.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md) · [maths ch. 6 : équations et boucles](../mathematiques-3eme/06-equations-calcul-litteral.md) (rembobiner) · [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : variables, boucles « répéter … fois » et « répéter jusqu'à … »

# Ce que la notion représente

## La variable : une boîte étiquetée

Une **variable** est une zone mémoire avec un **nom** (une étiquette) qui contient une **valeur**. On peut changer la valeur : c'est une boîte, pas un nombre figé.

```
compteur ← 0        ← initialisation : la boîte vaut 0
compteur ← compteur + 1   ← incrémentation : on ajoute 1
```

Après ces deux lignes, compteur vaut 1.

::: facile
Une **variable** = une boîte avec un nom et une valeur.
On change sa valeur avec ← (ex. : c ← c + 1).
:::

## La boucle « répéter n fois »

Pour répéter une action un nombre connu de fois :

```
répéter 12 fois
    empiler un carton
fin répéter
```

La cellule de palettisation empile **12 cartons par couche** : la boucle fait le travail à ta place, sans copier 12 fois la ligne.

## La boucle « tant que »

Quand on ne sait pas combien de fois répéter à l'avance, on teste une condition :

```
tant que <condition vraie> faire
    <instructions>
fin tant que
```

Exemple : `tant que le capteur ne détecte pas de carton faire attendre fin tant que` — la boucle s'arrête dès que le carton arrive. **Attention** : si la condition reste toujours vraie, la boucle ne s'arrête jamais (boucle infinie) — piège n°4.

## L'accumulateur

Pour **additionner** des valeurs dans une boucle, on utilise un accumulateur : une variable initialisée à 0, à laquelle on ajoute à chaque tour.

```
somme ← 0
pour i allant de 1 à 100
    somme ← somme + i
fin pour
```

Résultat : somme = 1 + 2 + … + 100 = 5050.

::: facile
**Boucle « répéter n fois »** : nombre de tours connu (12 cartons).
**Boucle « tant que »** : on teste une condition à chaque tour.
**Accumulateur** : variable initialisée à 0, à laquelle on ajoute dans la boucle.
:::

```mermaid
flowchart TB
    I["Initialiser<br/>compteur ← 0"] --> T{"Condition<br/>vraie ?"}
    T -->|"oui"| A["Action<br/>compteur ← compteur + 1"]
    A --> T
    T -->|"non"| F["Fin de boucle"]
```

> **À retenir** : une boucle répète ; la variable stocke et évolue ; initialiser avant la boucle évite les erreurs.

# Les formules

## Structures de boucle (pseudo-code)

```
répéter n fois
    instruction
fin répéter
```

```
tant que <condition> faire
    instruction
fin tant que
```

```
pour i allant de a à b
    instruction
fin pour
```

**Ce que cela représente.**

- **Données.** On veut la somme des entiers de 1 à 100.
- **Méthode.** Accumulateur : somme ← 0, puis pour i de 1 à 100 : somme ← somme + i.
- **Résultat.** somme = 5050 (formule de Gauss : $\frac{100 \times 101}{2} = 5050$ ✓).
- **Interprétation.** La boucle remplace 100 additions écrites à la main.

| Élément | Rôle | Exemple |
|---|---|---|
| variable | stocke une valeur changeante | `compteur` |
| initialisation | valeur de départ | `compteur ← 0` |
| incrémentation | +1 à chaque tour | `compteur ← compteur + 1` |
| accumulateur | somme dans une boucle | `somme ← somme + i` |

## Le regard du Système international

- Les variables stockent des nombres sans unité (compteurs) ou avec unité (prix en €, durées en s) : l'unité va dans le commentaire ou le nom (`prix_EUR`, `duree_s`), jamais dans le calcul brut (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units pour les unités SI des grandeurs réelles).
- Le nombre d'opérations d'une boucle se compte : répéter n fois = n exécutions.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Condition (ch. 3)"] --> T["Boucle « tant que »"]
    R["Répétition connue"] --> P["Boucle « répéter n fois » / « pour »"]
    T --> V["Variable, accumulateur"]
    P --> V
    V --> PY["Python (ch. 5) : for, while"]
    V --> A["Automate M221 (ch. 8)"]
```

La condition du [chapitre 3](03-algorithmes-sequence-condition.md) sert à **tester** dans la boucle « tant que » ; la boucle « répéter » sert pour les 12 cartons de la couche. Les deux se traduisent en Python au chapitre 5 (`for`, `while`).

# Exemple travaillé

**Compter les cartons d'une palette.** La cellule empile 12 cartons par couche et 5 couches par palette. Écrire l'algorithme qui calcule le nombre total de cartons, avec une boucle.

**Étape 1, initialiser.** total ← 0.

**Étape 2, boucler sur les couches.** pour couche allant de 1 à 5 : répéter 12 fois : total ← total + 1.

**Étape 3, calculer.** total = 5 × 12 = 60 cartons.

```python run
total = 0
for couche in range(1, 6):
    for _ in range(12):
        total += 1
print(f"5 couches × 12 cartons = {total} cartons")
print(f"vérification directe : 5 × 12 = {5*12}")
```

![1. Une palette : 5 couches de 12 cartons. 2. Le compteur : total ← total + 1 répété 60 fois, résultat 60](img/boucles-exemple-palette.svg)

**Sur le graphe.** Le panneau 2 montre la boucle imbriquée : 5 tours de la boucle externe, 12 de l'interne, 60 au total.

**Étape 4, interpréter.** Une palette = 60 cartons de 12 kg = 720 kg : c'est la charge que le chariot élévateur doit prévoir (lien [technologie ch. 1](../technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md)).

# Pièges classiques

> **Piège 1** : oublier d'initialiser. `compteur ← compteur + 1` sans `compteur ← 0` avant : la boîte n'existe pas encore **Détection :** toujours initialiser avant la boucle.

> **Piège 2** : la boucle infinie. `tant que compteur < 10 faire …` sans jamais changer compteur : la condition reste vraie **Détection :** dans une boucle « tant que », la variable du test doit évoluer à chaque tour.

> **Piège 3** : compter de 1 au lieu de 0. `pour i de 1 à 12` fait 12 tours, mais beaucoup de langages commencent à 0 : `pour i de 0 à 11` fait aussi 12 tours **Détection :** vérifier le nombre de tours avec un petit exemple (n = 2).

> **Piège 4** : incrémenter après le test. Tester puis incrémenter, ou l'inverse, change le résultat d'une unité **Détection :** faire une table de traçage sur 3 tours.

> **Piège 5** : confondre « répéter n fois » et « tant que ». Si n est connu → répéter ; si n dépend d'un capteur → tant que **Détection :** demander « je sais combien de tours à l'avance ? »

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Table de traçage (×1)

```
DEBUT
    x ← 1
    répéter 3 fois
        x ← x × 2
    fin répéter
    afficher x
FIN
```

Valeur affichée ? Donner la table de traçage.

**Solution.** Tours : x = 1 → 2 → 4 → 8. Affichage : **8**.

::: demonstration

**Données.** x initialisé à 1, boucle de 3 tours, x ← 2x.

**On cherche.** x final.

**Raisonnement.** Après k tours, x = 2^k (récurrence). Après 3 tours : x = 2³ = 8.

**Conclusion.** Affichage : 8 ✓.

:::

```python run
x = 1
for tour in range(3):
    x = x * 2
    print(f"tour {tour+1} : x = {x}")
print("affiché :", x)
```

## Exercice 2 — Somme avec accumulateur (×2)

Calculer avec une boucle la somme des entiers de 1 à 50. (Vérification : formule de Gauss $\frac{n(n+1)}{2}$.)

**Solution.** somme ← 0 ; pour i de 1 à 50 : somme ← somme + i. Résultat : somme = 50 × 51 / 2 = **1275**.

::: demonstration

**Données.** n = 50.

**On cherche.** S = 1 + 2 + … + n.

**Raisonnement.** Par récurrence (ou formule de Gauss) : S = n(n+1)/2.

**Conclusion.** S = 50 × 51 / 2 = 1275 ✓.

:::

```python run
somme = 0
for i in range(1, 51):
    somme += i
print("boucle : somme =", somme, "; Gauss : 50×51/2 =", 50*51//2)
```

## Exercice 3 — Compter les cartons (×3)

La cellule compte les cartons avec un capteur : à chaque carton, le compteur augmente de 1. Écrire l'algorithme « tant que le bouton « arrêt » n'est pas pressé : attendre un carton, puis compteur ← compteur + 1 ».

**Solution.**

```
DEBUT
    compteur ← 0
    tant que arret == 0 faire
        attendre carton        ← capteur passe à 1
        compteur ← compteur + 1
    fin tant que
    afficher compteur
FIN
```

::: demonstration

**Données.** capteur carton (0/1), bouton arrêt (0/1).

**On cherche.** le nombre de cartons comptés.

**Raisonnement.** Tant que arrêt = 0, on attend un carton (capteur = 1) et on incrémente. La boucle s'arrête quand arrêt = 1.

**Conclusion.** compteur = nombre de cartons passés ✓.

:::

```python run
capteurs = [1, 1, 1, 0, 1, 0]   # cartons vus (1) ou non (0)
compteur = 0
for c in capteurs:
    if c == 1:
        compteur += 1
print("cartons comptés :", compteur)
```

## Exercice 4 — Boucle tant que, seuil de stock (×4, exercice pivot : cellule de palettisation)

Le stock de cartons de la cellule diminue de 12 à chaque palette. S'il reste moins de 20 cartons, on commande. Écrire l'algorithme « tant que stock ≥ 20 : fabriquer une palette (stock ← stock − 12) ; puis commander 100 cartons ». Donner le stock final et le nombre de palettes fabriquées si on part de 100 cartons.

**Solution.**

```
DEBUT
    stock ← 100
    palettes ← 0
    tant que stock ≥ 20 faire
        stock ← stock - 12
        palettes ← palettes + 1
    fin tant que
    commander 100
    afficher stock, palettes
FIN
```

Tours : 100 → 88 → 76 → 64 → 52 → 40 → 28 → 16 (stop, 16 < 20). palettes = 7, stock final = **16**.

::: demonstration

**Données.** stock initial 100, retrait 12 par palette, seuil 20.

**On cherche.** Le stock final et le nombre de palettes.

**Raisonnement.** La boucle tourne tant que stock ≥ 20. Après p palettes, stock = 100 − 12p. Condition d'arrêt : 100 − 12p < 20, soit 12p > 80, p > 6,67 : le plus petit p entier est 7. Stock final = 100 − 84 = 16.

**Conclusion.** 7 palettes, stock final 16, puis commande ✓.

:::

```python run
stock, palettes = 100, 0
while stock >= 20:
    stock -= 12
    palettes += 1
print(f"palettes = {palettes} ; stock final = {stock} ; commande de 100 -> stock = {stock + 100}")
```

![La boucle : stock 100 → 88 → … → 16 (7 palettes), puis commande de 100 cartons](img/boucles-ex4-stock.svg)

**Sur le graphe.** Chaque tour fait baisser le stock de 12 ; la boucle s'arrête sous le seuil 20.

## Exercice 5 — Puissance en lettres, boucle infinie évitée (×5, synthèse)

On veut calculer $2^n$ par une boucle.

1. Écrire l'algorithme : resultat ← 1, répéter n fois : resultat ← resultat × 2.
2. Table de traçage pour n = 5. Résultat ?
3. Variante « tant que » : tant que i < n faire resultat ← resultat × 2 ; i ← i + 1. Pourquoi faut-il initialiser i ← 0 ?
4. Généralisation : montrer qu'après k tours, resultat = 2^k (récurrence).

**Solution.**

1. Voir ci-dessus.
2. n = 5 : resultat = 1 → 2 → 4 → 8 → 16 → 32. Résultat **32** = 2⁵ ✓.
3. Si i n'est pas initialisé, le test `i < n` n'a pas de sens (ou boucle infinie) : **i ← 0** est obligatoire.
4. Initialisation : après 0 tour, resultat = 1 = 2⁰. Hérédité : si resultat = 2^k après k tours, après k+1 tours resultat = 2^k × 2 = 2^{k+1}. Donc après n tours, resultat = 2^n.

::: demonstration

**Théorème (récurrence).** L'algorithme « resultat ← 1 ; répéter n fois resultat ← 2 × resultat » donne resultat = 2^n.

**Démonstration.** Notons $r_k$ la valeur après k tours. Initialisation : $r_0 = 1 = 2^0$. Hérédité : $r_{k+1} = 2\,r_k = 2 \times 2^k = 2^{k+1}$. Conclusion : $r_n = 2^n$ ✓.

**Interprétation.** C'est la définition même de la puissance : multiplier par 2, n fois. **Analyse** : la boucle « tant que » exige une variable de test (i) initialisée et incrémentée, sinon boucle infinie.

:::

```python run
n = 5
r = 1
for k in range(n):
    r *= 2
    print(f"tour {k+1} : r = {r} = 2^{k+1}")
i, r2 = 0, 1
while i < n:
    r2 *= 2
    i += 1
print("variante tant que : r =", r2)
```

# Ce qu'il faut retenir

- **Variable** = boîte nommée ; `x ← x + 1` incrémente ; **initialiser avant** la boucle.
- **Boucle « répéter n fois »** (ou `pour i de 1 à n`) : n tours connus.
- **Boucle « tant que <condition> »** : la variable du test doit évoluer, sinon boucle infinie.
- **Accumulateur** : somme ← 0, puis somme ← somme + valeur à chaque tour.
- Puissance : multiplier par 2 n fois donne $2^n$.
- Image mentale : une boucle, c'est « refaire la même action tant que… ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Répéter n fois | `répéter n fois … fin répéter` | Exercice 1 |
| Répéter selon un test | `tant que … faire … fin tant que` | Exercice 4 |
| Sommer une suite | accumulateur `somme ← somme + i` | Exercice 2 |
| Stocker un résultat | variable `x ← …` | Les formules |
| Calculer 2ⁿ | boucle ×2, n fois | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [YouTube — boucles tant que, pour, variables, collège](https://www.youtube.com/results?search_query=boucle+tant+que+pour+variable+algorithme+coll%C3%A8ge)
- [Séquence et condition (NSI 3e, ch. 3)](03-algorithmes-sequence-condition.md)
- [Programmation et robotique (technologie 3e, ch. 9)](../technologie-3eme/09-programmation-robotique.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
