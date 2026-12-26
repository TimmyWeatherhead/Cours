---
id: Timmy-INF-TLE-BDON-001
titre: Bases de données avancées : optimisation, index, requêtes coûteuses et NoSQL
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, bases de données, SQL, index, optimisation, jointure, NoSQL, JSON, clé-valeur, graphe]
ordre: 4
resume: Sur la base de production de la cellule de palettisation (table EVENEMENT de 10 000 lignes), un index sur la date transforme une recherche de O(n) en O(log n + k). On optimise les jointures (O(n + m) avec index, pas O(n × m)), on agrège avec GROUP BY, et l'on complète le relationnel par du NoSQL (documents JSON pour les capteurs, base graphe pour les postes).
---

> **Fil rouge 5 (logique & algorithmique) et 4 (données & confiance)** · **Vient de** : [modèle relationnel et algèbre relationnelle en 1re](../informatique-premiere/01-modele-relationnel-algebre.md) · [SQL : sélection, jointures en 1re](../informatique-premiere/02-sql-selection-jointures.md) · [SQL : agrégats et GROUP BY en 1re](../informatique-premiere/03-sql-agregats-groupes.md) · **Sert à** : [calcul distribué et big data](08-calcul-distribue-big-data.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Bases de données » : services rendus par un système de gestion de bases de données, dont l'efficacité de traitement des requêtes, et requêtes avec `JOIN`

> **Au-delà du programme** · les index, la clause `GROUP BY` et les bases non relationnelles (NoSQL) vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- mesurer le coût d'une recherche sans index (exercice 1) ;
- construire un index et dire quand il est utile (exercices 2 et 5) ;
- relier deux tables sans tout croiser (exercice 3) ;
- regrouper et additionner (exercice 4) ;
- enregistrer des mesures en JSON et convertir leurs unités (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une table de 10 000 lignes ralentit sans index

Le poste de supervision enregistre chaque événement signalé par l'automate M221 (colis déposé, défaut constaté) dans une table `EVENEMENT` qui atteint vite 10 000 lignes. La requête « quels défauts le 2026-12-02 ? » parcourt toute la table si aucun index n'existe sur `date` : 10 000 comparaisons.

Un **index** est une structure auxiliaire (souvent un arbre B) qui associe chaque valeur de la colonne indexée à ses lignes. La recherche devient un accès direct, puis la lecture des seules lignes trouvées. Le gain est grand quand peu de lignes répondent. Ici, la moitié des lignes porte cette date : un vrai logiciel préférerait lire toute la table.

![Table EVENEMENT de 10 000 lignes : sans index, 10 000 comparaisons pour trouver 5 000 lignes ; avec un index sur date, 1 accès au dictionnaire, coût O(log n + k) avec k = 5 000](img/04-index.svg)

::: facile
Sans index, on lit toutes les lignes.
Un index ressemble à celui d'un livre.
Il donne directement les bonnes pages.
Il est utile quand peu de lignes répondent.
:::

## Jointures et agrégats : ne pas croiser bêtement

Une **jointure** entre `COLIS` (5 lignes) et `PALETTE` (3 lignes) coûte $O(n \times m) = 15$ comparaisons en produit cartésien naïf, mais $O(n + m)$ avec une table de hachage (un dictionnaire) sur la clé `id_palette`. Un **agrégat** `GROUP BY etat` avec `SUM(masse_kg)` calcule ensuite la masse totale par état de palette.

![Jointure COLIS ⋈ PALETTE sur id_palette (5 lignes obtenues par index) puis GROUP BY etat : masse totale OK = 18 + 22 + 19 + 24 = 83 kg, KO = 18 kg ; la jointure par index coûte O(n + m), pas O(n × m)](img/04-jointure-groupby.svg)

::: facile
Une grosse table se lit lentement sans index.

L'index donne les lignes directement.

La jointure relie 2 tables par une clé.

Le regroupement rassemble les lignes par groupe.
:::

## Le NoSQL complète le relationnel

Toutes les données ne tiennent pas dans des tables. Les relevés de capteurs (pression, débit, température) sont des **documents JSON** (base clé-valeur ou documentaire), et les liaisons entre postes tiennent naturellement dans une **base orientée graphe**. Le choix dépend de la donnée : lignes rigides et requêtes SQL → relationnel ; documents souples → NoSQL documentaire ; relations nombreuses → NoSQL graphe.

```mermaid
flowchart TB
    A["données de la cellule"] --> B["lignes rigides : palettes, colis, défauts"]
    A --> C["documents souples : relevés capteurs"]
    A --> D["liaisons : postes et convoyeurs"]
    B --> E["SQL relationnel<br/>(PALETTE, COLIS, EVENEMENT)"]
    C --> F["NoSQL documentaire<br/>(JSON clé-valeur)"]
    D --> G["NoSQL graphe<br/>(sommets et arêtes)"]
```

::: facile
Le format JSON (texte pour échanger des données) associe des noms et des valeurs.
Chaque document peut avoir sa propre forme.
Une base de graphes garde des liens.
On choisit selon les données.
:::

> **À retenir** : un index abaisse le coût d'une recherche de $O(n)$ à $O(\log n + k)$ ; une jointure se fait par index en $O(n+m)$, pas en $O(n \times m)$. Le NoSQL (documents JSON, graphes) stocke ce que le relationnel modéliserait mal.

# Les formules

## Le coût d'une recherche avec et sans index

Sans index, la recherche d'une valeur dans une table de $n$ lignes parcourt tout : $C_{\text{sans}} = O(n)$ comparaisons. Avec un index (arbre B) sur la colonne, on localise la valeur en $O(\log n)$, puis on lit les $k$ lignes trouvées :

$$C_{\text{sans}} = O(n) \qquad C_{\text{avec}} = O(\log n + k)$$

**Ce que cela représente.**

- **Données.** Table `EVENEMENT` de $n = 10\,000$ lignes, recherche de la date « 2026-12-02 » ($k = 5\,000$ lignes).
- **Résultat.** Sans index : 10 000 comparaisons ; avec index : 1 accès, puis 5 000 lectures.
- **Interprétation.** L'index échange de la mémoire contre du temps. Avec $k = 5\,000$, le gain reste faible. Avec l'index (date, type) de l'exemple travaillé, $k = 10$ : le gain est alors très grand.

::: demonstration Coût logarithmique de l'index
**Données.** Un index sous forme d'arbre binaire équilibré sur $n$ valeurs.

**On cherche.** Le nombre de comparaisons pour localiser une valeur.

**Raisonnement.** Démonstration par récurrence (hauteur de l'arbre).
**Étape 1.** À chaque nœud, la comparaison élimine un sous-arbre : on descend d'un niveau.
**Étape 2.** Un arbre équilibré de $n$ nœuds a $\lfloor \log_2 n \rfloor + 1$ niveaux ([chapitre 2](02-arbres-graphes.md)).

**Conclusion.** La localisation coûte $O(\log n)$ comparaisons, puis $k$ lectures pour les $k$ résultats. Analyse d'unités : sans unité (opérations).

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## La jointure par index et l'agrégation

Soit deux tables de tailles $n$ et $m$. Leur jointure sur une clé coûte $O(n + m)$ par table de hachage. Chaque ligne de la première trouve sa partenaire en $O(1)$, en moyenne. Avec un index en arbre, le coût est $O(n \log m)$ ; le produit cartésien naïf coûtait $O(n \times m)$. L'agrégation `GROUP BY` parcourt le résultat de la jointure une fois :

$$C_{\text{jointure indexée}} = O(n + m) \qquad C_{\text{GROUP BY}} = O(n + m)$$

**Ce que cela représente.**

- **Données.** `COLIS` ($n = 5$) et `PALETTE` ($m = 3$), index sur `PALETTE.id_palette`.
- **Résultat.** Jointure en 5 accès + 3 lectures ; `GROUP BY etat` donne OK : 83 kg, KO : 18 kg.
- **Interprétation.** Sur de grosses tables, la différence entre $O(n \times m)$ et $O(n + m)$ peut séparer des minutes et des millisecondes.

## La taille d'une table et d'un document JSON

La taille d'une table se compte en octets, somme des tailles de ses lignes. Un document JSON se mesure à sa longueur en caractères (1 caractère ≈ 1 octet en UTF-8 pour l'ASCII) :

$$T_{\text{table}} = \sum_{i=1}^{n} T_{\text{ligne } i} \;(\text{o}) \qquad T_{\text{JSON}} = \text{longueur du texte} \;(\text{o})$$

**Ce que cela représente.**

- **Données.** Le document des capteurs : `{"pression_ventouse_Pa": -59000, "debit_air_m3h": 0.5, "temperature_degC": 23}`.
- **Résultat.** 78 octets en JSON.
- **Interprétation.** Le NoSQL stocke des documents compacts, sans schéma de table imposé : pratique pour les relevés de capteurs de l'automate M221.

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$, $m$ | tailles de deux tables | 10 000 événements, 3 palettes |
| $k$ | nombre de lignes trouvées | 5 000 événements du 2026-12-02 |
| $C_{\text{sans}}, C_{\text{avec}}$ | coûts de recherche | $O(n)$ vs $O(\log n + k)$ |
| $T_{\text{table}}, T_{\text{JSON}}$ | tailles en octets | 78 o pour le document capteurs |
| `GROUP BY` | agrégation par groupe | masse totale par état de palette |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des tailles en octets (1 o = 8 bit), des pressions en pascals (unité dérivée : $1\,\text{Pa} = 1\,\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}$), des débits en $\text{m}^3/\text{s}$ et des températures en kelvins.

**Les relevés des capteurs de la cellule de palettisation.** Le capteur de dépression des ventouses affiche $-59\,\text{kPa}$ ; la pression se stocke en pascals, unité SI. On convertit **avant** le stockage et le calcul : $-59\,\text{kPa} = -59 \times 1000\,\text{Pa} = -59\,000\,\text{Pa}$. Le débitmètre d'air affiche $0{,}5\,\text{m}^3/\text{h}$ : $1\,\text{h} = 3600\,\text{s}$, donc $0{,}5\,\text{m}^3/\text{h} = \frac{0{,}5}{3600}\,\text{m}^3/\text{s} \approx 1{,}39 \times 10^{-4}\,\text{m}^3/\text{s} = 0{,}000139\,\text{m}^3/\text{s}$. Le thermomètre affiche $23\,^{\circ}\text{C}$ : $T(\text{K}) = 23 + 273{,}15 = 296{,}15\,\text{K}$.

$$-59\,\text{kPa} = -59\,000\,\text{Pa} \qquad 0{,}5\,\text{m}^3/\text{h} = 0{,}000139\,\text{m}^3/\text{s} \qquad 23\,^{\circ}\text{C} = 296{,}15\,\text{K}$$

Vérifications : $-59\,000\,\text{Pa} \div 1000 = -59\,\text{kPa}$ ✓ ; $0{,}000139\,\text{m}^3/\text{s} \times 3600\,\text{s} = 0{,}5\,\text{m}^3$ ✓ (par heure) ; $296{,}15\,\text{K} - 273{,}15 = 23\,^{\circ}\text{C}$ ✓. (Le convoyeur de 48 W et le robot à ventouses de l'atelier complètent le tableau : $1\,\text{W} = 1\,\text{J}/\text{s}$.)

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $C_{\text{sans}} = O(n)$ | sans unité (opérations) | parcours de n lignes ✓ |
| $C_{\text{avec}} = O(\log n + k)$ | sans unité | log + lectures ✓ |
| $C_{\text{jointure}} = O(n + m)$ | sans unité | n accès + m lectures ✓ |
| $T_{\text{table}} = \sum T_{\text{ligne}}$ | octets | somme d'octets = octets ✓ |
| $p$ en Pa | $\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}$ | 1 kPa = 1000 Pa ✓ |
| $Q$ en $\text{m}^3/\text{s}$ | $\text{m}^3 \cdot \text{s}^{-1}$ | $\text{m}^3/\text{h} \div 3600 = \text{m}^3/\text{s}$ ✓ |
| $T$ en K | kelvin (unité de base) | °C + 273,15 = K ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir en unité SI (Pa, m³/s, K, o) **avant** le calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re : modèle relationnel<br/>et SQL"] --> B["terminale : index<br/>et optimisation"]
    B --> C["terminale : NoSQL<br/>(JSON, graphe)"]
    C --> D["ch. 8 : big data,<br/>MapReduce (ch. 8)"]
    B --> E["ch. 7 : protocoles<br/>IoT (MQTT)"]
```

En [1re](../informatique-premiere/01-modele-relationnel-algebre.md), vous avez posé le modèle relationnel et ses opérateurs ; en [SQL](../informatique-premiere/02-sql-selection-jointures.md) et [agrégats](../informatique-premiere/03-sql-agregats-groupes.md), vous avez écrit les requêtes. Ce chapitre passe à l'échelle de la cellule : 10 000 événements, des index, des jointures optimisées. Le NoSQL prépare le [chapitre 8](08-calcul-distribue-big-data.md) (big data, stockage distribué) et le [chapitre 7](07-objets-connectes-protocoles.md) (objets connectés, relevés de capteurs en JSON).

# Exemple travaillé

**Lister les défauts graves (gravité ≥ 3) du 2026-12-02 dans la table EVENEMENT de 10 000 lignes, avec un index sur (date, type), puis agréger par gravité.**

**Étape 1, construire la table et l'index.** On simule la table par une liste de dictionnaires (en production, ce serait un SGBD SQL) :

```python run
evenements = [{"id": i, "date": "2026-12-02" if i <= 5000 else "2026-12-03",
               "type": "defaut" if i % 500 == 0 else "colis",
               "gravite": (i // 500) % 5 + 1 if i % 500 == 0 else 0}
              for i in range(1, 10001)]

comptees = [0]
def recherche_lineaire(table, cle, valeur):
    trouve = []
    for ligne in table:
        comptees[0] += 1
        if ligne[cle] == valeur:
            trouve.append(ligne)
    return trouve

res = recherche_lineaire(evenements, "date", "2026-12-02")
print("linéaire :", len(res), "lignes,", comptees[0], "comparaisons")
```

**Étape 2, indexer et chercher directement.** L'index est un dictionnaire qui envoie chaque couple (date, type) vers ses lignes :

```python run
evenements = [{"id": i, "date": "2026-12-02" if i <= 5000 else "2026-12-03",
               "type": "defaut" if i % 500 == 0 else "colis",
               "gravite": (i // 500) % 5 + 1 if i % 500 == 0 else 0}
              for i in range(1, 10001)]

index = {}
for ligne in evenements:
    index.setdefault((ligne["date"], ligne["type"]), []).append(ligne)

defauts_jour = index.get(("2026-12-02", "defaut"), [])
print("avec index :", len(defauts_jour), "défauts, 1 accès au dictionnaire")

graves = {}
for e in defauts_jour:
    if e["gravite"] >= 3:
        graves[e["gravite"]] = graves.get(e["gravite"], 0) + 1
print("défauts graves par gravité :", graves)
```

**Étape 3, lire le résultat.** 10 défauts le 2026-12-02, dont 6 graves : gravité 3 → 2, gravité 4 → 2, gravité 5 → 2. Sans index, la recherche avait coûté 10 000 comparaisons ; avec l'index, 1 accès.

**Étape 4, stocker les relevés capteurs en NoSQL (JSON) et convertir en SI.**

```python run
import json

def fr(x, nd=6):
    return format(x, "." + str(nd) + "f").replace(".", ",")

capteurs = {"pression_ventouse_Pa": -59000, "debit_air_m3h": 0.5,
            "temperature_degC": 23}
q_m3s = capteurs["debit_air_m3h"] / 3600
t_k = capteurs["temperature_degC"] + 273.15
blob = json.dumps(capteurs)
print("débit :", fr(q_m3s, 6), "m3/s ; température :", fr(t_k, 2), "K")
print("document JSON :", len(blob), "octets ; dépression :",
      fr(capteurs["pression_ventouse_Pa"] / 1000, 0), "kPa")
```

**Sur le schéma.**

- **Données lues.** 10 défauts, 6 graves (2 de gravité 3, 2 de gravité 4, 2 de gravité 5) ; document de 78 octets ; −59 000 Pa, 0,000139 m³/s, 296,15 K.
- **Vérification du calcul.** 10 000 comparaisons sans index contre 1 accès avec ✓ ; $0{,}5/3600 = 0{,}000139$ m³/s ✓ ; $23 + 273{,}15 = 296{,}15$ K ✓ ; $-59\,000/1000 = -59$ kPa ✓.
- **Interprétation.** L'index évite de lire les 9 990 lignes inutiles ; le JSON stocke les relevés en 78 octets, prêts à être envoyés à la supervision.

**Étape 5, interpréter pour l'atelier.** Le poste de supervision répond aussitôt « 6 défauts graves le 2 décembre ». Il affiche aussi la dépression des ventouses en kPa lisible (−59 kPa) à partir du stockage en Pa.

![Exemple travaillé : table EVENEMENT indexée (10 défauts le 2026-12-02, 6 graves), document JSON des capteurs de 78 octets avec conversions SI, base graphe des 5 postes et 12 arêtes](img/04-nosql.svg)

# Pièges classiques

> **Piège classique** : croire qu'un index accélère tout. Un index sur une colonne accélère les recherches sur **cette** colonne, mais ralentit les insertions (l'index doit être mis à jour) et occupe de la mémoire. Indexer toutes les colonnes est contre-productif. **Détection** : n'indexer que les colonnes des `WHERE`, `JOIN` et `ORDER BY` fréquents (ici `date`, `id_palette`).

> **Piège n°2** : faire une jointure en produit cartésien ($O(n \times m)$). `COLIS` × `PALETTE` fait $5 \times 3 = 15$ lignes dont 10 absurdes ; avec 10 000 événements et 500 palettes, ce serait $5 \times 10^6$ lignes. **Détection** : toujours joindre sur la clé étrangère avec un index (`JOIN ... ON`), jamais `CROSS JOIN` seul.

> **Piège n°3** : mettre du relationnel là où le NoSQL convient mieux. Forcer des relevés de capteurs imbriqués (table CAPTEUR_RELEVE avec une ligne par mesure) ralentit les écritures massives ; un document JSON par capteur, ou une base temporelle, est plus adapté. **Détection** : données rigides et requêtes complexes → SQL ; documents souples, écritures massives, graphe de liaisons → NoSQL.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Recherche linéaire sur EVENEMENT

**Difficulté : 1/5**

La table `EVENEMENT` contient 10 000 lignes. Combien de comparaisons coûte la recherche de toutes les lignes de date « 2026-12-02 » sans index ? Combien de lignes sont trouvées ? Vérifier en Python.

**Solution**

```python run
evenements = [{"id": i,
              "date": "2026-12-02" if i <= 5000 else "2026-12-03"} for i in range(1,
              10001)]
comptees = [0]

trouve = []
for ligne in evenements:
    comptees[0] += 1
    if ligne["date"] == "2026-12-02":
        trouve.append(ligne)

print("lignes trouvées :", len(trouve), "; comparaisons :", comptees[0])
```

5 000 lignes trouvées en 10 000 comparaisons : coût $O(n)$ avec $n = 10\,000$.

::: demonstration Parcours complet en O(n)
**Données.** Une table de $n$ lignes, une condition sur une colonne non indexée.

**On cherche.** Le nombre de comparaisons.

**Raisonnement.** Démonstration directe.
**Étape 1.** Sans index, chaque ligne doit être lue et testée une fois.

**Conclusion.** $C = n$ comparaisons, donc $O(n)$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 2 — Index et accès direct

**Difficulté : 2/5**

Construire un index (dictionnaire) sur la colonne `date` de la table `EVENEMENT`, puis retrouver les lignes du « 2026-12-02 ». Combien d'accès au dictionnaire faut-il ? Quelle est la complexité $O(\log n + k)$ avec $k$ résultats ?

**Solution**

```python run
evenements = [{"id": i,
              "date": "2026-12-02" if i <= 5000 else "2026-12-03"} for i in range(1,
              10001)]

index = {}
for ligne in evenements:
    index.setdefault(ligne["date"], []).append(ligne)

res = index.get("2026-12-02", [])
print("avec index :", len(res), "lignes, 1 accès au dictionnaire")
```

1 accès au dictionnaire, puis $k = 5\,000$ lignes à lire. Un dictionnaire localise la date en $O(1)$, en moyenne. Un index en arbre demanderait $O(\log n)$, soit une quinzaine de comparaisons pour $n = 10\,000$. Le coût total est $O(\log n + k)$.

::: demonstration L'index localise puis lit
**Données.** Un index sur une colonne de $n$ valeurs distinctes au plus.

**On cherche.** Le coût d'une recherche égalitaire.

**Raisonnement.** Démonstration directe.
**Étape 1.** L'index (arbre B ou table de hachage) localise la valeur en $O(\log n)$ (ou $O(1)$ en moyenne).
**Étape 2.** On lit ensuite les $k$ lignes pointées.

**Conclusion.** $C = O(\log n + k)$, bien meilleur que $O(n)$ quand $k \ll n$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 3 — Jointure par index

**Difficulté : 3/5**

Joindre `COLIS` (5 lignes) et `PALETTE` (3 lignes) sur `id_palette` avec un index sur `PALETTE.id_palette`. Combien d'accès coûte la jointure ? Comparer avec le produit cartésien ($5 \times 3 = 15$ lignes).

**Solution**

```python run
palettes = [{"id_palette": 1, "etat": "OK"}, {"id_palette": 2, "etat": "OK"},
            {"id_palette": 3, "etat": "KO"}]
colis = [{"id_colis": 101, "id_palette": 1, "masse_kg": 18},
         {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
         {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
         {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
         {"id_colis": 105, "id_palette": 3, "masse_kg": 18}]

index_p = {p["id_palette"]: p for p in palettes}
jointure = [{**c, "etat": index_p[c["id_palette"]]["etat"]} for c in colis]
print("jointure par index :", len(jointure), "lignes (5 accès + 3 lectures)")
print("produit cartésien :", len(colis) * len(palettes),
      "lignes dont 10 absurdes")
```

Jointure par index : 5 accès + 3 lectures = $O(n + m) = 8$ opérations, contre 15 pour le produit cartésien.

::: demonstration Jointure indexée en O(n + m)
**Données.** Tables $R$ ($n$ lignes) et $S$ ($m$ lignes), index sur la clé de $S$.

**On cherche.** Le coût de $R \bowtie S$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque ligne de $R$ trouve sa partenaire dans $S$ par l'index en $O(\log m)$ (ou $O(1)$ par hachage).
**Étape 2.** Le total est $n$ accès, soit $O(n \log m)$, ou $O(n + m)$ avec une table de hachage, construction comprise.

**Conclusion.** Par hachage, $C = O(n + m)$, bien meilleur que $O(n \times m)$. Analyse d'unités : sans unité.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 4 — GROUP BY et agrégat

**Difficulté : 3/5**

Après la jointure de l'exercice 3, calculer avec un `GROUP BY etat` la masse totale de colis par état de palette (`SUM(masse_kg)`). Donner le résultat et le coût.

**Solution**

```python run
palettes = [{"id_palette": 1, "etat": "OK"}, {"id_palette": 2, "etat": "OK"},
            {"id_palette": 3, "etat": "KO"}]
colis = [{"id_colis": 101, "id_palette": 1, "masse_kg": 18},
         {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
         {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
         {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
         {"id_colis": 105, "id_palette": 3, "masse_kg": 18}]

index_p = {p["id_palette"]: p for p in palettes}
jointure = [{**c, "etat": index_p[c["id_palette"]]["etat"]} for c in colis]

totaux = {}
for j in jointure:
    totaux[j["etat"]] = totaux.get(j["etat"], 0) + j["masse_kg"]
print("masse totale par état (kg) :", totaux)
```

Résultat : OK = 18 + 22 + 19 + 24 = 83 kg ; KO = 18 kg. Le `GROUP BY` parcourt les 5 lignes de la jointure une fois : $O(n + m)$.

::: demonstration L'agrégat parcourt une fois
**Données.** Une table de $p$ lignes après jointure, un champ de groupe.

**On cherche.** Le coût de `GROUP BY champ` avec `SUM`.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque ligne est lue une fois et ajoutée à l'accumulateur de son groupe (dictionnaire).

**Conclusion.** $C = O(p)$ ; ici $p = 5$. Analyse d'unités : kg pour le résultat.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 5 — Taille d'une table et d'un index

**Difficulté : 4/5**

La table `EVENEMENT` a 10 000 lignes de 40 octets chacune. Calculer sa taille en octets puis en ko (1 ko = 1000 o).

L'index sur `date` comporte 2 valeurs distinctes pointant chacune vers une liste de 5 000 lignes : estimer sa taille (2 clés de 10 o + 10 000 pointeurs de 8 o). Quel pourcentage de la table cela représente-t-il ?

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n = 10000
taille_ligne_o = 40
taille_table_o = n * taille_ligne_o
print("table :", taille_table_o, "o =", fr(taille_table_o / 1000, 0), "ko")

taille_index_o = 2 * 10 + 10000 * 8
print("index :", taille_index_o, "o =", fr(taille_index_o / 1000, 1), "ko")
print("rapport index/table :", fr(100.0 * taille_index_o / taille_table_o, 1),
      "%")
```

Table : 400 000 o = 400 ko. Index : 80 020 o = 80,0 ko, soit environ 20 % de la table. C'est le prix, en mémoire, de la rapidité.

::: demonstration L'index a un coût mémoire
**Données.** $n$ lignes, $p$ pointeurs de $t_p$ octets, $v$ valeurs distinctes de $t_c$ octets.

**On cherche.** La taille de l'index.

**Raisonnement.** Démonstration directe.
**Étape 1.** L'index stocke $v$ clés et $n$ pointeurs (un par ligne).
**Étape 2.** $T_{\text{index}} = v \times t_c + n \times t_p$.

**Conclusion.** Ici $T = 2 \times 10 + 10\,000 \times 8 = 80\,020\,\text{o}$, soit 20 % de la table. Analyse d'unités : octets.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 6 — NoSQL documentaire : relevés de capteurs en JSON

**Difficulté : 4/5**

Stocker en JSON (module `json`) les relevés des 3 capteurs de la cellule : pression des ventouses, débit d'air, température.

Donner la pression en Pa et en kPa, le débit en m³/h et en m³/s, la température en °C et en K. Quelle taille fait le document en octets ?

**Solution**

```python run
import json

def fr(x, nd=6):
    return format(x, "." + str(nd) + "f").replace(".", ",")

capteurs = {"pression_ventouse_Pa": -59000, "debit_air_m3h": 0.5,
            "temperature_degC": 23}
q_m3s = capteurs["debit_air_m3h"] / 3600
t_k = capteurs["temperature_degC"] + 273.15
blob = json.dumps(capteurs)
print("débit :", fr(q_m3s, 6), "m3/s ; température :", fr(t_k, 2), "K")
print("document JSON :", len(blob), "octets ; dépression :",
      fr(capteurs["pression_ventouse_Pa"] / 1000, 0), "kPa")
```

Document de 78 octets ; −59 000 Pa = −59 kPa ; 0,5 m³/h = 0,000139 m³/s ; 23 °C = 296,15 K. Vérifications : −59 000 / 1000 = −59 ✓ ; 0,000139 × 3600 ≈ 0,5 ✓ ; 296,15 − 273,15 = 23 ✓.

::: demonstration Conversion SI des capteurs
**Données.** $-59\,\text{kPa}$, $0{,}5\,\text{m}^3/\text{h}$, $23\,^{\circ}\text{C}$.

**On cherche.** Les valeurs en unités SI (Pa, m³/s, K).

**Raisonnement.** Démonstration directe.
**Étape 1.** $1\,\text{kPa} = 1000\,\text{Pa}$ : $-59 \times 1000 = -59\,000\,\text{Pa}$.
**Étape 2.** $1\,\text{h} = 3600\,\text{s}$ : $0{,}5/3600 = 0{,}000139\,\text{m}^3/\text{s}$. Température : $T = 23 + 273{,}15 = 296{,}15\,\text{K}$.

**Conclusion.** Conversion faite avant le calcul, dans les unités SI. Analyse d'unités : Pa, m³/s, K.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

## Exercice 7 — Supervision complète de la cellule de palettisation (exercice pivot : bases de données)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) produit une table `EVENEMENT` de 10 000 lignes et des relevés de capteurs. On veut une supervision complète : défauts graves du jour avec index, agrégat par gravité, document JSON des capteurs converti en SI, et base graphe des postes.

![Supervision de la cellule : 1. base SQL EVENEMENT indexée (10 défauts le 2026-12-02, 6 graves). 2. base NoSQL JSON des capteurs (78 octets) : -59000 Pa = -59 kPa, 0,5 m³/h = 0,000139 m³/s, 23 °C = 296,15 K. 3. la cellule avec convoyeur 48 W, robot, M221, palette de 6 colis ; vérifications des conversions SI](img/04-pivot-cellule.svg)

1. Avec un index sur (date, type), compter les défauts du 2026-12-02 et agréger les graves (gravité ≥ 3) par gravité. Comparer le coût avec/sans index.
2. Stocker les relevés des 3 capteurs en JSON et convertir en SI (Pa, m³/s, K) ; donner la taille du document.
3. Stocker le graphe des 5 postes (C1, C2, R, P, S) en liste d'adjacence orientée ; combien d'arêtes orientées ?

**Rappel.** En [1re](../informatique-premiere/03-sql-agregats-groupes.md), `GROUP BY` avec `SUM`, `COUNT` agrège les lignes d'une requête SQL ; ici on le simule en Python sur des listes de dictionnaires. Les conversions SI (kPa → Pa, m³/h → m³/s, °C → K) se font avant tout calcul, comme dans [le chapitre 2](02-arbres-graphes.md).

**Solution**

```python run
import json

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

evenements = []
for i in range(1, 10001):
    type_e = "defaut" if i % 500 == 0 else "colis"
    gravite = (i // 500) % 5 + 1 if type_e == "defaut" else 0
    evenements.append({"id": i,
                      "date": "2026-12-02" if i <= 5000 else "2026-12-03",
                       "type": type_e, "gravite": gravite})

index = {}
for e in evenements:
    index.setdefault((e["date"], e["type"]), []).append(e)
defauts_jour = index.get(("2026-12-02", "defaut"), [])
print("défauts du 2026-12-02 :", len(defauts_jour),
      "(1 accès avec index, 10000 comparaisons sans)")

graves = {}
for e in defauts_jour:
    if e["gravite"] >= 3:
        graves[e["gravite"]] = graves.get(e["gravite"], 0) + 1
print("défauts graves par gravité :", graves)

capteurs = {"pression_ventouse_Pa": -59000, "debit_air_m3h": 0.5,
            "temperature_degC": 23}
q_m3s = capteurs["debit_air_m3h"] / 3600
t_k = capteurs["temperature_degC"] + 273.15
blob = json.dumps(capteurs)
print("débit :", fr(q_m3s, 6), "m3/s ; température :", fr(t_k, 2), "K")
print("document JSON :", len(blob), "octets ; dépression :",
      fr(capteurs["pression_ventouse_Pa"] / 1000, 0), "kPa")

postes = {"C1": ["C2", "R"], "C2": ["C1", "R", "P"], "R": ["C1", "C2", "P"],
          "P": ["C2", "R", "S"], "S": ["P"]}
print("base graphe :", len(postes), "sommets,",
      sum(len(v) for v in postes.values()), "arêtes orientées")
```

1. 10 défauts le 2026-12-02, dont 6 graves : 2 pour chacune des gravités 3, 4 et 5 ; index : 1 accès contre 10 000 comparaisons ✓.
2. Document de 78 octets ; −59 000 Pa = −59 kPa, 0,5 m³/h = 0,000139 m³/s, 23 °C = 296,15 K ✓.
3. Base graphe : 5 sommets, 12 arêtes orientées ✓.

::: demonstration Supervision complète de la cellule
**Données.** Table de 10 000 événements, 3 capteurs, graphe de 5 postes.

**On cherche.** Le tableau de bord de la cellule.

**Raisonnement.** Démonstration directe.
**Étape 1.** L'index (date, type) donne les 10 défauts du jour en 1 accès ; le GROUP BY gravité ≥ 3 en donne 6 graves.
**Étape 2.** Le JSON stocke les capteurs en 78 o ; conversions SI : Pa, m³/s, K.
**Étape 3.** La liste d'adjacence stocke le graphe en 12 arêtes orientées.

**Conclusion.** Supervision : 10 défauts (6 graves), −59 kPa, 0,000139 m³/s, 296,15 K, 5 postes. Analyse d'unités : o, Pa, m³/s, K, sans unité pour les comptages.

**Source.** [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf)
:::

**Indexer pour accélérer, agréger pour résumer, convertir en SI pour mesurer, et choisir le bon stockage (SQL ou NoSQL) : voilà la supervision de la cellule de palettisation.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de lignes lit une recherche sans index dans 10 000 lignes ?
2. À quel moment un index fait-il vraiment gagner du temps ?
3. Quel est l'inconvénient d'un index ?
4. Combien de lignes donne le produit cartésien de 5 colis et 3 palettes ?
5. Quel stockage choisir pour des mesures de forme variable ?

**Solution**

1. 10 000. À revoir : [Exercice 1 — Recherche linéaire sur EVENEMENT](#exercice-1-recherche-lineaire-sur-evenement).
2. Quand peu de lignes répondent à la question. À revoir : [Le coût d'une recherche avec et sans index](#le-cout-d-une-recherche-avec-et-sans-index).
3. Il prend de la place et ralentit les ajouts. À revoir : [Pièges classiques](#pieges-classiques).
4. $5 \times 3 = 15$. À revoir : [Exercice 3 — Jointure par index](#exercice-3-jointure-par-index).
5. Des documents JSON. À revoir : [Le NoSQL complète le relationnel](#le-nosql-complete-le-relationnel).

## L'essentiel

- Un **index** abaisse une recherche de $O(n)$ à :
  - $\boldsymbol{C_{\text{avec}} = O(\log n + k)}$ (localisation en $\log n$, puis $k$ lectures)
- Une **jointure** sur clé indexée coûte $O(n + m)$, pas $O(n \times m)$ :
  - $\boldsymbol{C_{\text{jointure}} = O(n + m)}$ ; le `GROUP BY` parcourt une fois le résultat
- La taille se compte en octets : $\boldsymbol{T_{\text{table}} = \sum T_{\text{ligne}}}$ (1 ko = 1000 o)
- Le **NoSQL** stocke des documents JSON (capteurs) et des graphes (postes) quand le relationnel serait lourd.
- Image mentale : l'index est le sommaire d'un livre — on y va directement, au lieu de feuilleter toutes les pages.
- En atelier GMP : table EVENEMENT de 10 000 lignes indexée sur (date, type), 10 défauts le 2026-12-02 dont 6 graves. Capteurs en JSON (78 o) : −59 kPa, 0,000139 m³/s, 296,15 K.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Accélérer une recherche sur une colonne | index, $O(\log n + k)$ | Les formules, exercices 1-2 |
| Joindre deux tables proprement | index sur la clé étrangère, $O(n+m)$ | Exercice 3 |
| Résumer par groupe | GROUP BY + SUM/COUNT, $O(p)$ | Exercice 4 |
| Mesurer un stockage | tailles en octets, 1 ko = 1000 o | Exercice 5 |
| Stocker des relevés souples | document JSON (NoSQL), conversions SI | Exercice 6 |
| Superviser toute la cellule | SQL indexé + NoSQL + graphe | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : bases de données relationnelles et langage SQL.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 8 sur le stockage et les index, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch8_Storage_Indexing_Overview.pdf) : rôle et coût des index.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 10 sur les index en arbre, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch10_Tree_Index.pdf) : index en arbre B.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf) : jointures et regroupements.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 8259, *le format JSON*, en anglais](https://www.rfc-editor.org/rfc/rfc8259) : format des documents JSON.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — index et optimisation de requêtes SQL, terminale NSI](https://www.youtube.com/results?search_query=index+optimisation+requetes+SQL+EXPLAIN+NSI+terminale)
- [YouTube — jointure hash join nested loop expliquées](https://www.youtube.com/results?search_query=jointure+hash+join+nested+loop+SQL+explication+cours)
- [YouTube — bases NoSQL, documents JSON, clés-valeurs, graphes](https://www.youtube.com/results?search_query=bases+NoSQL+documents+JSON+cle+valeur+graphe+cours+NSI)
