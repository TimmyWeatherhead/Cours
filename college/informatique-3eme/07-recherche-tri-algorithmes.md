---
id: Timmy-NSI-3EM-TRI-007
titre: Rechercher et trier : les algorithmes classiques
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, recherche linéaire, tri par sélection, complexité, nombre d'opérations, boucle]
ordre: 7
resume: Rechercher un élément dans un tableau : on balaie les cases une par une (recherche linéaire), au pire n comparaisons. Trier un tableau : le tri par sélection échange le plus petit élément restant avec la première case non triée. On compte le nombre d'opérations pour comparer les algorithmes (complexité).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [boucles et variables](04-boucles-variables.md), [données structurées](06-donnees-structurees-csv-tableaux.md) · **Sert à** : [objets programmables](08-objets-programmables-capteurs-actionneurs.md) (détection de carton), [réseaux](09-reseaux-web-objets-communicants.md) → NSI 1re/tle (tri fusion, complexité, Dijkstra) · [maths ch. 14](../mathematiques-3eme/14-algorithmique-programmation.md) (dichotomie en 2de)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · algorithmique et programmation : parcourir et traiter une liste, instructions conditionnelles et itératives

> **Au-delà du programme** · Le tri par sélection et le comptage des opérations préparent le lycée. En 3ème, on trie avec un tableur et on parcourt une liste.

# Ce que la notion représente

## Rechercher : la recherche linéaire

Pour trouver un carton de masse 12,2 kg dans un relevé non trié, on balaie les lignes une par une, de la première à la dernière, jusqu'à trouver (ou atteindre la fin). C'est la **recherche linéaire** (ou séquentielle) : simple, et au pire $n$ comparaisons pour $n$ éléments.

```python run
releve = [12.0, 12.1, 11.9, 12.2, 12.0]
cible = 12.2
trouve = -1
for i in range(len(releve)):
    if releve[i] == cible:
        trouve = i
        break
print("12,2 kg trouvé à l'index", trouve, "(ligne", trouve + 1, ")")
```

## Trier : le tri par sélection

Le **tri par sélection** : à chaque tour, on cherche le plus petit élément de la partie non triée et on l'échange avec la première case non triée. Exemple avec [4, 1, 3] :

- tour 1 : plus petit = 1 (index 1), échange avec index 0 → [1, 4, 3]
- tour 2 : plus petit de [4, 3] = 3 (index 2), échange avec index 1 → [1, 3, 4] ✓

```python run
def tri_selection(t):
    t = t[:]                      # copie
    n = len(t)
    for i in range(n - 1):
        i_min = i
        for j in range(i + 1, n):
            if t[j] < t[i_min]:
                i_min = j
        t[i], t[i_min] = t[i_min], t[i]   # échange
    return t

print(tri_selection([4, 1, 3, 2, 5]))
print("vérification :", sorted([4, 1, 3, 2, 5]))
```

::: facile
**Recherche linéaire** : on balaie, au pire n comparaisons.
**Tri par sélection** : on échange le plus petit restant avec la case courante.
:::

## Compter les opérations (complexité)

Pour comparer les algorithmes, on compte les **opérations élémentaires** (comparaisons, échanges) en fonction de la taille $n$ :

- recherche linéaire : au pire $n$ comparaisons, soit de l'ordre de $n$ ;
- tri par sélection : environ $\frac{n(n-1)}{2}$ comparaisons, soit de l'ordre de $n^2$.

Un tri de 1000 éléments demande donc environ 500 000 comparaisons : 100 fois plus que 100 éléments (qui en demandent 4 950). C'est la **complexité** de l'algorithme.

```mermaid
flowchart TB
    R["Recherche linéaire<br/>n comparaisons max"] --> C["Complexité en O(n)"]
    T["Tri par sélection<br/>≈ n²/2 comparaisons"] --> C2["Complexité en O(n²)"]
    C --> E["Assez rapide même pour<br/>de grands tableaux"]
    C2 --> F["Devient lent quand n grandit<br/>(1000 éléments = 500 000 opérations)"]
```

> **À retenir** : recherche linéaire = balayer (O(n)) ; tri par sélection = échanger le plus petit (O(n²)) ; on compte les opérations pour comparer.

# Les formules

## Nombre d'opérations

- Recherche linéaire, pire cas : $C_{max} = n$ comparaisons.
- Tri par sélection : comparaisons $= (n-1) + (n-2) + \dots + 1 = \dfrac{n(n-1)}{2}$.

**Ce que cela représente.**

- **Données.** Un relevé de $n = 1000$ masses de cartons.
- **Méthode.** Recherche linéaire du carton 12,2 kg : au pire 1000 comparaisons. Tri par sélection : $\frac{1000 \times 999}{2} = 499\,500$ comparaisons.
- **Résultat.** Le tri coûte environ 500 fois plus cher que la recherche.
- **Interprétation.** Sur de grandes données, le choix de l'algorithme change tout (d'où les algorithmes rapides du lycée : tri fusion en O(n log n), dichotomie en O(log n)).

| Algorithme | Opérations (pire cas) | Ordre de grandeur |
|---|---|---|
| Recherche linéaire | $n$ | $n$ |
| Tri par sélection | $\dfrac{n(n-1)}{2}$ | $n^2$ |

## Le regard du Système international

- Les « opérations » sont des unités abstraites (pas d'unité SI) ; les données du tableau portent leurs unités (kg, s…) dans l'en-tête du CSV (BIPM pour les grandeurs SI : https://www.bipm.org/fr/measurement-units/si-base-units).
- Le temps d'exécution se mesure en secondes (s, unité SI) : sur un ordinateur, 500 000 comparaisons prennent une fraction de seconde, mais 10⁹ éléments ne tiendraient pas en mémoire.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Boucles (ch. 4)"] --> R["Recherche linéaire<br/>(balayer)"]
    B --> T["Tri par sélection<br/>(échanger)"]
    T --> C["Complexité : compter<br/>les opérations en n"]
    C --> D["Dichotomie (2de, maths ch. 6)<br/>O(log n)"]
    R --> A["Détection de carton<br/>(ch. 8)"]
```

Les boucles du [chapitre 4](04-boucles-variables.md) sont le moteur de ces algorithmes. En 2de, la [dichotomie](../mathematiques-3eme/06-equations-calcul-litteral.md) (fil 5) fait une recherche en O(log n) dans un tableau **trié** — d'où l'intérêt de savoir trier.

# Exemple travaillé

**Trier le relevé des 5 masses et trouver la médiane.** Masses : [12,0 ; 12,1 ; 11,9 ; 12,2 ; 12,0].

**Étape 1, trier.** Tri par sélection (ou `sorted`) : [11,9 ; 12,0 ; 12,0 ; 12,1 ; 12,2].

**Étape 2, médiane.** Avec 5 valeurs, la médiane est la 3ᵉ valeur triée : **12,0 kg**.

```python run
masses = [12.0, 12.1, 11.9, 12.2, 12.0]
trie = sorted(masses)
print("trié :", trie)
mediane = trie[len(trie) // 2]
print("médiane (3e valeur sur 5) :", mediane, "kg")
```

![1. Les 5 masses triées : 11,9 ; 12,0 ; 12,0 ; 12,1 ; 12,2. 2. La médiane = 3e valeur = 12,0 kg](img/tri-exemple-mediane.svg)

**Sur le graphe.** Après tri, la médiane se lit au milieu du tableau.

**Étape 3, interpréter.** La moitié des cartons pèse moins de 12,0 kg, l'autre moitié plus : la médiane résume le relevé (avec la moyenne, [maths ch. 8](../mathematiques-3eme/08-statistiques.md)).

# Pièges classiques

> **Piège 1** : chercher dans un tableau non trié avec la dichotomie. La dichotomie exige un tableau **trié** ; sinon le résultat est faux **Détection :** trier d'abord, ou utiliser la recherche linéaire.

> **Piège 2** : oublier le pire cas. « La recherche linéaire trouve vite » : oui si l'élément est au début, non s'il est en dernier (n comparaisons) **Détection :** compter le pire cas pour comparer les algorithmes.

> **Piège 3** : croire que O(n²) est « toujours lent ». Pour n = 10, n² = 100 : instantané. C'est quand n grandit (10⁶) que n² explose **Détection :** calculer n² pour n = 10, 100, 1000, 10⁶.

> **Piège 4** : modifier le tableau en triant (perte de l'ordre initial). `sorted(t)` renvoie une copie ; `t.sort()` modifie sur place **Détection :** choisir selon qu'on veut garder l'original.

> **Piège 5** : confondre complexité (nombre d'opérations) et temps réel. La complexité est théorique ; le temps dépend de la machine **Détection :** mesurer avec `time` pour le temps réel, compter les opérations pour la théorie.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Recherche linéaire (×1)

Dans [5, 3, 8, 1], à quel index trouve-t-on 8 ? Combien de comparaisons ?

**Solution.**

```python run
t = [5, 3, 8, 1]
for i in range(len(t)):
    if t[i] == 8:
        print("8 trouvé à l'index", i, "en", i + 1, "comparaisons")
        break
```

Index 2, en 3 comparaisons.

::: demonstration

**Données.** Tableau de n éléments, valeur cherchée v.

**On cherche.** L'index de v et le nombre de comparaisons.

**Raisonnement.** On compare v à chaque élément dans l'ordre ; on s'arrête au premier égal. Pire cas (v absent ou en dernier) : n comparaisons.

**Conclusion.** Recherche linéaire : au plus n comparaisons ✓.

:::

## Exercice 2 — Tri par sélection à la main (×2)

Trier [3, 1, 2] par sélection. Détailler les échanges.

**Solution.** Tour 1 : plus petit = 1 (index 1), échange avec index 0 → [1, 3, 2]. Tour 2 : plus petit de [3, 2] = 2 (index 2), échange avec index 1 → [1, 2, 3] ✓.

::: demonstration

**Données.** Tableau [a, b, c].

**On cherche.** Le tableau trié.

**Raisonnement.** À chaque tour i, on échange t[i] avec le minimum de t[i:]. Après le tour i, les i+1 premières cases sont triées.

**Conclusion.** Après n−1 tours, le tableau est trié ✓.

:::

```python run
def tri_selection(t):
    t = t[:]
    for i in range(len(t) - 1):
        i_min = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[i_min] = t[i_min], t[i]
        print(f"tour {i+1} : {t}")
    return t
print("résultat :", tri_selection([3, 1, 2]))
```

## Exercice 3 — Compter les comparaisons (×3)

Combien de comparaisons fait le tri par sélection sur un tableau de n = 10 éléments ? Et la recherche linéaire dans le pire cas ?

**Solution.** Tri : $\frac{10 \times 9}{2} = 45$ comparaisons. Recherche linéaire, pire cas : 10 comparaisons.

::: demonstration

**Données.** n = 10.

**On cherche.** C_tri et C_rech.

**Raisonnement.** C_tri = (n−1) + (n−2) + … + 1 = n(n−1)/2 = 45. C_rech = n = 10.

**Conclusion.** Le tri coûte ici 4,5 fois plus de comparaisons que la recherche ✓.

:::

```python run
n = 10
print("tri par sélection :", n * (n - 1) // 2, "comparaisons")
print("recherche linéaire pire cas :", n, "comparaisons")
```

## Exercice 4 — Recherche d'un carton défectueux (×4, exercice pivot : cellule de palettisation)

La cellule relève les masses de 1000 cartons dans un tableau (simulé ici par 10). Un carton est déclaré défectueux si sa masse dépasse 12,5 kg. Écrire le programme qui trouve le premier carton défectueux (recherche linéaire) et compte combien il y en a au total.

**Solution.**

```python run
# simulation déterministe : 10 masses, seuil 12,5 kg
import random
random.seed(1)
masses = [round(12 + random.uniform(-0.3, 0.8), 2) for _ in range(10)]
print("relevé simulé :", masses)
premier, nb = -1, 0
for i, m in enumerate(masses):
    if m > 12.5:
        nb += 1
        if premier == -1:
            premier = i
print("premier défectueux : index", premier, "; total :", nb, "sur", len(masses))
```

::: demonstration

**Données.** Tableau de n masses, seuil s = 12,5 kg.

**On cherche.** Le premier index avec m > s, et le compte total.

**Raisonnement.** Balayage linéaire : si m_i > s, incrémenter le compte ; si c'est le premier, retenir i. Complexité : n comparaisons.

**Conclusion.** Recherche linéaire en O(n), compteur d'occurrences ✓.

:::

```python run
# version déterministe pour le cours
masses = [12.0, 12.6, 12.1, 12.8, 12.0, 11.9, 12.7, 12.2, 12.0, 12.1]
premier, nb = -1, 0
for i, m in enumerate(masses):
    if m > 12.5:
        nb += 1
        if premier == -1:
            premier = i
print("premier défectueux : index", premier, "(masse", masses[premier], "kg) ; total :", nb)
```

![Le relevé de 10 masses ; les cartons > 12,5 kg (12,6 ; 12,8 ; 12,7) sont marqués ; le premier est à l'index 1](img/tri-ex4-defaut.svg)

**Sur le graphe.** Les masses dépassant le seuil 12,5 kg sont surlignées en rouge.

## Exercice 5 — Complexité en lettres (×5, synthèse)

1. Montrer que $1 + 2 + \dots + (n-1) = \dfrac{n(n-1)}{2}$ (indice : écrire la somme S dans les deux sens et additionner).
2. En déduire le nombre de comparaisons du tri par sélection pour n éléments.
3. Comparer : pour n = 1000, combien de comparaisons pour le tri ? Si chaque comparaison prend 1 µs (10⁻⁶ s), quel temps total ?

**Solution.**

1. $S = 1 + 2 + \dots + (n-1)$ et $S = (n-1) + (n-2) + \dots + 1$. En additionnant membre à membre : $2S = n + n + \dots + n$ ($n-1$ fois) $= n(n-1)$, donc $S = \frac{n(n-1)}{2}$.
2. Le tri par sélection fait S comparaisons : $\frac{n(n-1)}{2}$.
3. Pour n = 1000 : $S = \frac{1000 \times 999}{2} = 499\,500$ comparaisons. Temps : $499\,500 \times 10^{-6}\,s \approx 0{,}5\,s$.

::: demonstration

**Théorème (somme de Gauss).** $\sum_{k=1}^{n-1} k = \dfrac{n(n-1)}{2}$.

**Démonstration.** Soit $S = \sum_{k=1}^{n-1} k$. Alors $2S = \sum_{k=1}^{n-1} (k + (n-k)) = \sum_{k=1}^{n-1} n = n(n-1)$, donc $S = \frac{n(n-1)}{2}$ ✓.

**Interprétation.** Le tri par sélection est en O(n²) : le temps croît comme le carré de la taille. **Analyse d'unités** : comparaisons sans unité ; µs = 10⁻⁶ s (unité SI) ✓.

:::

```python run
n = 1000
S = n * (n - 1) // 2
print(f"n = {n} : comparaisons = {S} ; temps à 1 µs/comparaison = {S*1e-6:.3f} s")
print(f"formule de Gauss : 1+...+{n-1} = {S}")
```

## Exercice 6 — Recherche dans un tableau trié, comparaison (×3)

On a trié le relevé : [11,9 ; 12,0 ; 12,0 ; 12,1 ; 12,2]. On cherche 12,1.

1. Par recherche linéaire, combien de comparaisons faut-il ?
2. En remarquant que le tableau est trié, proposer une méthode plus rapide (la dichotomie, vue en maths) : couper l'intervalle en deux à chaque étape. Combien d'étapes au pire pour 5 éléments ?
3. Comparer avec la recherche linéaire.

**Solution.**

1. 12,1 est à l'index 3 : 4 comparaisons (pire cas : 5).
2. Dichotomie : on teste le milieu (index 2 : 12,0 < 12,1), on garde la moitié droite [12,1 ; 12,2], on teste le milieu (12,1) : trouvé en 2 comparaisons. Au pire pour n éléments : environ $\log_2 n$ étapes.
3. Linéaire : jusqu'à n comparaisons ; dichotomie : $\log_2 n$ — bien plus rapide sur de grands tableaux triés.

::: demonstration

**Données.** Tableau trié de n éléments, valeur cherchée v.

**On cherche.** Le nombre d'étapes de la dichotomie.

**Raisonnement.** À chaque étape, l'intervalle restant est divisé par 2. Après k étapes, il reste au plus $rac{n}{2^k}$ éléments. On s'arrête quand il en reste 1 : $rac{n}{2^k} \leq 1$, soit $2^k \geq n$, donc $k \geq \log_2 n$.

**Conclusion.** La dichotomie demande au plus $\lceil \log_2 n 
ceil$ comparaisons, contre n pour la linéaire (tableau trié obligatoire) ✓.

:::

```python run
import math
n = 5
print("recherche linéaire pire cas :", n, "comparaisons")
print("dichotomie : ⌈log2(5)⌉ =", math.ceil(math.log2(n)), "comparaisons")
```

## Exercice 7 — Complexité en lettres, somme des échanges (×5, synthèse)

Le tri par sélection échange deux éléments à chaque tour (au plus).

1. Combien d'échanges au total pour un tableau de n éléments ?
2. En déduire le nombre total d'opérations (comparaisons + échanges) du tri par sélection, en fonction de n.
3. Application : pour n = 100, calculer les comparaisons et les échanges. Pourquoi dit-on que le tri par sélection est « en O(n²) » ?

**Solution.**

1. Un échange par tour, et il y a $n - 1$ tours : $n - 1$ échanges.
2. Comparaisons : $rac{n(n-1)}{2}$ ; échanges : $n - 1$. Total : $rac{n(n-1)}{2} + (n-1) = rac{(n-1)(n+2)}{2}$, qui est de l'ordre de $rac{n^2}{2}$.
3. Pour n = 100 : comparaisons = 4 950 ; échanges = 99 ; total = 5 049. Quand n est grand, le terme en $n^2$ domine : d'où la notation O(n²).

::: demonstration

**Théorème.** Le tri par sélection effectue $rac{n(n-1)}{2}$ comparaisons et $n-1$ échanges.

**Démonstration.** Au tour i (de 0 à n−2), on balaie les $n - i - 1$ éléments restants : comparaisons totales $= \sum_{i=0}^{n-2} (n-i-1) = (n-1) + (n-2) + \dots + 1 = rac{n(n-1)}{2}$ (Gauss). Un échange par tour : $n - 1$ échanges. Le total $rac{(n-1)(n+2)}{2} \sim rac{n^2}{2}$ quand n est grand, d'où O(n²) ✓.

:::

```python run
n = 100
comp = n * (n - 1) // 2
ech = n - 1
print(f"n = {n} : comparaisons = {comp}, échanges = {ech}, total = {comp + ech}")
print(f"terme dominant : n²/2 = {n*n//2} -> O(n²)")
```

# Ce qu'il faut retenir

- **Recherche linéaire** : balayer les cases ; au pire $\boldsymbol{n}$ comparaisons (O(n)).
- **Tri par sélection** : échanger le plus petit restant avec la case courante ; $\boldsymbol{\frac{n(n-1)}{2}}$ comparaisons (O(n²)).
- **Complexité** : on compte les opérations en fonction de n pour comparer les algorithmes.
- Somme de Gauss : $\boldsymbol{1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}}$.
- La dichotomie (2de) recherche en O(log n) **dans un tableau trié**.
- Image mentale : trier, c'est choisir le plus petit, encore et encore.

# Récapitulatif / antisèche

| Ce que je veux faire | Algorithme | Coût (pire cas) |
|---|---|---|
| Trouver une valeur | recherche linéaire | n comparaisons |
| Trier un tableau | tri par sélection | n(n−1)/2 comparaisons |
| Compter les opérations | formule en n | complexité |
| Somme 1+…+(n−1) | Gauss | n(n−1)/2 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programmes de mathématiques et de technologie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [YouTube — recherche linéaire et tri par sélection, collège](https://www.youtube.com/results?search_query=recherche+lin%C3%A9aire+tri+par+s%C3%A9lection+algorithme+cours)
- [YouTube — complexité, O(n), O(n²) expliqué simplement](https://www.youtube.com/results?search_query=complexit%C3%A9+O%28n%29+O%28n%C2%B2%29+expliqu%C3%A9+simplement)
- [Données structurées (NSI 3e, ch. 6)](06-donnees-structurees-csv-tableaux.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
