---
id: Timmy-NSI-3EM-DON-006
titre: Données structurées : tableaux et fichiers CSV
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, données, tableau, CSV, ligne, colonne, cellule, tri, filtre, tableur]
ordre: 6
resume: Une donnée structurée est organisée en tableau : lignes, colonnes, cellules. Le format CSV (comma-separated values) stocke un tableau dans un fichier texte : une ligne par enregistrement, les valeurs séparées par des points-virgules. En Python, une liste de listes représente le tableau ; on peut trier, filtrer, chercher. Exemple : le relevé des masses des cartons de la cellule de palettisation.
---

> **Fil rouge 4 (données & hasard) et 5 (logique)** · **Vient de** : [Scratch vers Python](05-scratch-vers-python.md), [binaire et octet](01-binaire-octet-conversions.md) (taille du fichier) · **Sert à** : [recherche et tri](07-recherche-tri-algorithmes.md) → SNT 2de (tableaux, CSV, JSON) · [statistiques](../mathematiques-3eme/08-statistiques.md) (maths) · [objets communicants](../technologie-3eme/08-objets-communicants-iot.md) (relevés IoT)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · structuration et traitement des données : données structurées, fichier CSV, calculs, filtre et tri dans un tableur

# Ce que la notion représente

## Organiser des données en tableau

Un relevé de la cellule de palettisation : chaque carton a un numéro, une masse, une heure de passage. On range cela en **tableau** : chaque **ligne** est un carton (un enregistrement), chaque **colonne** est une propriété (numéro, masse, heure), et chaque case est une **cellule**.

| numero | masse_kg | heure |
|---|---|---|
| 1 | 12,0 | 08:01 |
| 2 | 12,1 | 08:02 |
| 3 | 11,9 | 08:03 |

En Python, un tableau se représente par une **liste de listes** :

```python run
releve = [
    ["numero", "masse_kg", "heure"],
    [1, 12.0, "08:01"],
    [2, 12.1, "08:02"],
    [3, 11.9, "08:03"],
]
print("ligne d'en-tête :", releve[0])
print("ligne 2 :", releve[2])
print("masse du carton 2 (colonne 1, ligne 2) :", releve[2][1], "kg")
```

**Indexation.** `releve[2][1]` = ligne d'index 2, colonne d'index 1. **Les index commencent à 0** : la première ligne de données est `releve[1]` (la ligne 0 est l'en-tête).

::: facile
Tableau = liste de listes en Python.
tableau[i][j] = ligne i, colonne j — les index commencent à 0.
:::

## Le format CSV

Un fichier **CSV** (« comma-separated values », ici séparateur point-virgule) stocke un tableau en texte brut : une ligne par enregistrement, les valeurs séparées par `;`, la première ligne souvent l'en-tête :

```csv
numero;masse_kg;heure
1;12,0;08:01
2;12,1;08:02
3;11,9;08:03
```

En Python, le module `csv` lit ce fichier. Taille du fichier : un caractère = 1 octet (chapitre 2) ; ce fichier fait environ 60 o.

## Trier et filtrer

- **Trier** par masse croissante : on réordonne les lignes.
- **Filtrer** : on ne garde que les lignes qui vérifient un test (ex. : masse > 12,05 kg).

# Les formules

## Parcourir, trier, filtrer un tableau

```python
# parcourir
for ligne in tableau:
    print(ligne[1])

# filtrer (liste en compréhension)
lignes_filtrees = [l for l in tableau[1:] if l[1] > 12.05]

# trier par la colonne j
tableau_trie = sorted(tableau[1:], key=lambda l: l[j])
```

**Ce que cela représente.**

- **Données.** Le relevé de 3 cartons ci-dessus.
- **Méthode.** `releve[1:]` = toutes les lignes sauf l'en-tête. Filtre : garder les masses > 12,05 kg.
- **Résultat.** Seul le carton 2 (12,1 kg) est retenu.
- **Interprétation.** Le filtre repère les cartons trop lourds (problème de remplissage).

| Élément | Signification | Exemple |
|---|---|---|
| `tableau[i]` | la ligne i | `releve[1]` = [1, 12.0, "08:01"] |
| `tableau[i][j]` | la cellule (i, j) | `releve[2][1]` = 12.1 |
| `tableau[1:]` | toutes les lignes sauf la 0 | données sans l'en-tête |
| `len(tableau)` | nombre de lignes | 4 |
| `sorted(t, key=...)` | trier | `key=lambda l: l[1]` |

## Le regard du Système international

- Taille d'un fichier CSV : nombre de caractères × 1 octet (ASCII/UTF-8, chapitre 2) ; 1 ko = 1024 o (chapitre 1).
- Les nombres dans le fichier utilisent la virgule décimale française dans le texte affiché ; dans le code Python, le point (`12.0`).
- BIPM (unités SI) : les colonnes de grandeurs physiques portent leur unité dans l'en-tête : `masse_kg`, `duree_s`.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Octet : taille des fichiers<br/>(ch. 1-2)"] --> C["CSV : tableau en texte<br/>(1 caractère = 1 o)"]
    P["Python : listes<br/>(ch. 5)"] --> T["Tableau = liste de listes"]
    T --> F["Filtrer, trier (ch. 7)"]
    T --> S["Statistiques (maths ch. 8)"]
    T --> I["Relevés des objets connectés<br/>(techno ch. 8)"]
```

Les chapitres 1-2 ont dit combien « coûte » un caractère ; ce chapitre organise les caractères en **tableau**. Le [chapitre 8 de maths](../mathematiques-3eme/08-statistiques.md) fait des statistiques sur ces tableaux.

# Exemple travaillé

**Trouver le carton le plus lourd d'un relevé de 5 cartons.**

```python run
releve = [
    ["numero", "masse_kg"],
    [1, 12.0], [2, 12.1], [3, 11.9], [4, 12.2], [5, 12.0],
]
donnees = releve[1:]
i_max = 0
for i in range(1, len(donnees)):
    if donnees[i][1] > donnees[i_max][1]:
        i_max = i
print("carton le plus lourd : numero", donnees[i_max][0], ", masse", donnees[i_max][1], "kg")
```

**Étape 1, préparer.** `donnees = releve[1:]` enlève l'en-tête.

**Étape 2, parcourir.** On garde l'index du maximum (i_max) ; on compare chaque masse.

**Étape 3, résultat.** Carton 4, masse 12,2 kg. Vérification : max(12,0 ; 12,1 ; 11,9 ; 12,2 ; 12,0) = 12,2 ✓.

![1. Le tableau des 5 cartons. 2. Le parcours : i_max progresse jusqu'au carton 4 (12,2 kg)](img/donnees-exemple-max.svg)

**Sur le graphe.** Le panneau 2 montre la comparaison à chaque ligne : la barre du maximum monte jusqu'à 12,2 kg.

**Étape 4, interpréter.** Le carton 4 dépasse 12,2 kg : alerte remplissage (à envoyer au contrôle, comme dans l'exercice 4 du chapitre 3).

# Pièges classiques

> **Piège 1** : oublier que les index commencent à 0. `releve[1]` est la **première ligne de données**, pas l'en-tête — ou l'inverse selon le tableau **Détection :** afficher `tableau[0]` pour voir ce que contient la ligne 0.

> **Piège 2** : confondre ligne et colonne. `t[i][j]` : i = ligne (premier indice), j = colonne (deuxième) **Détection :** t[ligne][colonne], comme une bataille navale (B5 = colonne B, ligne 5).

> **Piège 3** : oublier l'en-tête dans les calculs. Trier tout le tableau mélange l'en-tête avec les données : il faut exclure la ligne 0 (`tableau[1:]`) **Détection :** l'en-tête contient du texte, les données des nombres.

> **Piège 4** : le séparateur CSV. En France, le séparateur est souvent `;` (la virgule sert de décimale) ; ailleurs `,`. Un fichier « 12,5;13,0 » mal lu donne deux nombres faux **Détection :** ouvrir le fichier dans un tableur pour voir le séparateur.

> **Piège 5** : confondre texte et nombre. Dans le CSV, « 12,1 » est du texte ; pour calculer, il faut le convertir en nombre (Python : `float(...)` avec le point) **Détection :** une erreur « cannot multiply string » dénonce un texte non converti.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Lire un tableau (×1)

```python run
t = [["a", "b"], [1, 2], [3, 4]]
print("t[0] =", t[0])
print("t[2][0] =", t[2][0])
print("t[1][1] =", t[1][1])
print("len(t) =", len(t))
```

Qu'affiche ce programme ?

**Solution.** t[0] = ['a', 'b'] ; t[2][0] = 3 ; t[1][1] = 2 ; len(t) = 3.

::: demonstration

**Données.** Tableau t à 3 lignes.

**On cherche.** Les cellules demandées.

**Raisonnement.** t[i][j] = ligne i, colonne j (index à partir de 0).

**Conclusion.** t[2][0] = 3 (ligne 3, colonne 1) ✓.

:::

## Exercice 2 — Parcourir et sommer (×2)

Somme des masses du relevé de 3 cartons du cours (12,0 + 12,1 + 11,9).

**Solution.**

```python run
releve = [[1, 12.0], [2, 12.1], [3, 11.9]]
somme = 0
for ligne in releve:
    somme += ligne[1]
print("somme des masses =", somme, "kg")
print("moyenne =", somme / len(releve), "kg")
```

Somme = 36,0 kg ; moyenne = 12,0 kg.

::: demonstration

**Données.** Masses m_i.

**On cherche.** S = Σ m_i et la moyenne.

**Raisonnement.** S = m_1 + m_2 + m_3 ; moyenne = S / n (n = 3, [maths ch. 8](../mathematiques-3eme/08-statistiques.md)).

**Conclusion.** S = 36,0 kg ; moyenne = 12,0 kg ✓.

:::

## Exercice 3 — Filtrer les cartons trop lourds (×3)

Garder uniquement les cartons de masse > 12,05 kg dans le relevé de 5 cartons de l'exemple.

**Solution.**

```python run
releve = [[1, 12.0], [2, 12.1], [3, 11.9], [4, 12.2], [5, 12.0]]
filtre = [l for l in releve if l[1] > 12.05]
print("cartons trop lourds :", filtre)
```

Résultat : cartons 2 (12,1) et 4 (12,2).

::: demonstration

**Données.** Seuil s = 12,05 kg.

**On cherche.** Les lignes avec masse > s.

**Raisonnement.** Filtre : garder l si l[1] > s (l[1] = masse, colonne 1).

**Conclusion.** Liste filtrée = [[2, 12.1], [4, 12.2]] ✓.

:::

![Le tableau filtré : seuls les cartons 2 et 4 (masses > 12,05 kg) sont gardés](img/donnees-ex3-filtre.svg)

**Sur le graphe.** Les lignes 2 et 4 sont surlignées ; les autres sont barrées.

## Exercice 4 — Trier un relevé par heure puis par numéro (×4, exercice pivot : cellule de palettisation)

Le relevé des passages de cartons contient des lignes dans le désordre :

```python run
releve = [
    ["numero", "masse_kg", "heure"],
    [3, 11.9, "08:03"],
    [1, 12.0, "08:01"],
    [2, 12.1, "08:02"],
]
donnees = releve[1:]
trie = sorted(donnees, key=lambda l: l[2])   # tri par heure (colonne 2)
print("trié par heure :")
for l in trie:
    print(l)
print("vérification : heures dans l'ordre croissant ?", [l[2] for l in trie])
```

1. Quel est le résultat du tri ?
2. Pourquoi faut-il trier `releve[1:]` et pas `releve` tout entier ?

**Solution.**

1. Trié par heure : [1, 12.0, 08:01], [2, 12.1, 08:02], [3, 11.9, 08:03] — l'ordre chronologique.
2. Parce que la ligne 0 est l'en-tête (du texte) : la mélanger aux nombres provoquerait une erreur ou un ordre faux.

::: demonstration

**Données.** Tableau avec en-tête, clé de tri = colonne j.

**On cherche.** Le tableau trié.

**Raisonnement.** `sorted(donnees, key=lambda l: l[j])` trie les lignes selon la colonne j ; l'en-tête est exclu avec `[1:]`.

**Conclusion.** Tri stable et correct sur les données seules ✓.

:::

## Exercice 5 — Taille d'un fichier CSV en lettres (×5, synthèse)

Un relevé CSV comporte $n$ lignes de données, chaque ligne de $c$ caractères (séparateurs compris), plus une ligne d'en-tête de $c$ caractères, plus un caractère de fin de ligne « \n » par ligne.

1. Exprimer la taille $T$ en octets en fonction de $n$ et $c$. (1 caractère = 1 o, chapitre 2.)
2. Application : la cellule enregistre 1000 cartons, 20 caractères par ligne. Calculer $T$ en o puis en ko.
3. À un débit de 9600 bit/s (liaison série), quel temps d'envoi ?

**Solution.**

1. Nombre total de lignes = $n + 1$ (en-tête) ; chaque ligne = $c$ caractères + 1 pour « \n » : $T = (n + 1)(c + 1)$ octets.
2. $T = 1001 \times 21 = 21\,021\,o = 21\,021/1024 \approx 20{,}5\,ko$.
3. En bits : $21\,021 \times 8 = 168\,168\,bit$ ; $t = 168\,168 / 9600 = 17{,}52\,s$.

::: demonstration

**Théorème.** Taille CSV : $T = (n+1)(c+1)$ octets ; temps d'envoi $t = \dfrac{8T}{D}$ (D en bit/s).

**Démonstration.** Chaque ligne occupe c caractères + 1 caractère de saut de ligne. Il y a n lignes de données + 1 en-tête. La conversion o → bit se fait par × 8 **avant** la division par le débit (chapitre 1) ✓.

**Analyse d'unités.** o × 8 = bit ; bit / (bit/s) = s ✓.

:::

```python run
n, c = 1000, 20
T = (n + 1) * (c + 1)
D = 9600
t = 8 * T / D
print(f"T = ({n}+1)×({c}+1) = {T} o = {T/1024:.1f} ko")
print(f"t = 8×{T}/{D} = {t:.2f} s")
```

# Ce qu'il faut retenir

- **Tableau** = lignes × colonnes ; en Python, **liste de listes** ; `t[i][j]` = ligne i, colonne j, **index à partir de 0**.
- **CSV** : tableau en texte, valeurs séparées par `;` (France), 1 caractère = 1 octet.
- **Filtrer** : garder les lignes qui vérifient un test ; **trier** : `sorted(t, key=...)` ; exclure l'en-tête (`t[1:]`).
- Taille CSV : $T = (n+1)(c+1)$ octets pour $n$ lignes de $c$ caractères.
- Les nombres du CSV sont du **texte** : les convertir (`float`) avant de calculer.
- Image mentale : un tableur dont chaque case est adressée (ligne, colonne).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une cellule | `t[i][j]` (index 0) | Exercice 1 |
| Parcourir un tableau | `for ligne in tableau:` | Exercice 2 |
| Filtrer | `[l for l in t if test]` | Exercice 3 |
| Trier | `sorted(t[1:], key=lambda l: l[j])` | Exercice 4 |
| Taille d'un CSV | $(n+1)(c+1)$ octets | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [éduscol — SNT seconde (données structurées, CSV)](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)
- [Python — module csv (documentation officielle)](https://docs.python.org/fr/3/library/csv.html)
- [YouTube — tableaux, listes, CSV en Python, collège](https://www.youtube.com/results?search_query=tableaux+listes+CSV+python+coll%C3%A8ge+cours)
- [Statistiques (maths 3e, ch. 8)](../mathematiques-3eme/08-statistiques.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
