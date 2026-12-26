---
id: Timmy-INF-1RE-MREL-001
titre: Modèle relationnel et algèbre relationnelle : structurer les données de l'atelier
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, bases de données, modèle relationnel, algèbre relationnelle, clés, SQL]
ordre: 1
resume: Une base de données relationnelle remplace les fichiers CSV éclatés : des tables (relations) reliées par des clés primaire et étrangère, que l'on interroge avec l'algèbre relationnelle (sélection, projection, jointure). Dans la cellule de palettisation, elle relie palettes, colis et défauts.
---

> **Fil rouge 5 (logique & algorithmique) et 4 (données & hasard)** · **Vient de** : [données structurées CSV/JSON en 2de](../informatique-seconde/07-donnees-structurees-csv-json-tables.md) · [listes et dictionnaires en 2de](../informatique-seconde/02-python-listes-dictionnaires-tuples.md) · **Sert à** : [SQL : sélection, filtres, jointures](02-sql-selection-jointures.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · parties « Vocabulaire ensembliste et logique » et « Algorithmique et programmation » : ensembles, produit cartésien, listes en Python

> **Au-delà du programme** · le modèle relationnel, les clés et les requêtes sont au programme de numérique et sciences informatiques (NSI) de terminale. Ce cours les prépare dès la première avec un exemple d'atelier.

**À la fin de ce cours, vous saurez :**

- trouver les clés primaires et étrangères d'un schéma (exercices 1 et 6) ;
- calculer le nombre de lignes d'un croisement et d'une jointure (exercices 2 et 5) ;
- écrire une sélection et une projection (exercice 3) ;
- relier deux tables par une clé (exercice 4) ;
- modéliser une petite base complète (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un seul fichier CSV ne suffit plus à l'atelier

Dans la cellule de palettisation de l'atelier GMP, le convoyeur amène des colis ; le robot à ventouses les dépose sur une palette ; l'automate M221 pilote l'ensemble et enregistre chaque événement.

En seconde, nous avons empilé tout cela dans un seul fichier CSV : une ligne par colis, avec la date de la palette, son état, et le défaut éventuellement constaté.

Mais une palette porte typiquement 12 colis, et le CSV répétait alors 12 fois les mêmes données de palette (date, masse totale, état). Pire : si l'opérateur corrige une faute dans le libellé d'un type de défaut, il faut la corriger sur toutes les lignes. Le fichier unique mélange des informations de natures différentes et devient vite incohérent.

::: facile
Un seul fichier mélange tout.

Une palette a 12 colis.

Le fichier répète 12 fois la même palette.

Une correction se fait partout à la main.

C'est le signe qu'il faut plusieurs tableaux.
:::

## Le modèle relationnel : des tables reliées par des clés

Le **modèle relationnel**, imaginé par Edgar Frank Codd en 1970, remplace le fichier unique par plusieurs **relations** (des tables), reliées entre elles par des **clés** :

- une **relation** $R$ est une table ; chaque **attribut** (colonne) a un nom et un **domaine** (entier, texte, date, nombre décimal) ;
- un **tuple** (ligne) est un enregistrement ; deux tuples distincts ne peuvent pas avoir la même valeur de clé primaire ;
- une **clé primaire** (notée PK, « primary key ») est un attribut, ou un groupe d'attributs, qui identifie chaque tuple sans ambiguïté : `id_palette` dans la table des palettes ;
- une **clé étrangère** (FK, « foreign key ») est un attribut d'une table qui fait référence à la clé primaire d'une autre table : `id_palette` dans la table des colis dit « ce colis appartient à cette palette ».

Pour la cellule de palettisation, le schéma relationnel s'écrit (la clé primaire est soulignée, la clé étrangère est en italique) :

```text
PALETTE(id_palette, date_prod, nb_colis, masse_totale_kg, etat)
COLIS(id_colis, id_palette, longueur_mm, largeur_mm, hauteur_mm, masse_kg)
DEFAUT(id_defaut, id_colis, type_defaut, heure, gravite)
```

![Schéma relationnel de la cellule de palettisation : PALETTE (id_palette PK, date_prod, nb_colis, masse_totale_kg, etat), COLIS (id_colis PK, id_palette FK, longueur_mm, largeur_mm, hauteur_mm, masse_kg), DEFAUT (id_defaut PK, id_colis FK, type_defaut, heure, gravite) ; les flèches FK partent de COLIS.id_palette vers PALETTE.id_palette et de DEFAUT.id_colis vers COLIS.id_colis](img/01-schema-relationnel.svg)

Chaque table porte une seule « sorte » d'objets : les palettes, les colis, les défauts. La liaison se fait par les clés étrangères, jamais en répétant du texte.

::: facile
Chaque tableau décrit une seule chose.
Une ligne décrit un objet.
La clé primaire est le numéro unique de l'objet.
La clé étrangère recopie ce numéro dans un autre tableau.
Les deux tableaux sont alors reliés.
:::

## L'algèbre relationnelle : le langage des requêtes avant SQL

Avant le langage SQL que nous écrirons au chapitre suivant, les informaticiens ont défini un langage formel pour interroger les relations : l'**algèbre relationnelle**. Elle comporte six opérateurs utiles :

- $\sigma$ **sélection** : garde seulement les tuples qui vérifient une condition (filtre de lignes) ;
- $\pi$ **projection** : garde seulement certaines colonnes ;
- $\rho$ **renommage** : renomme une relation ou un attribut ;
- $\times$ **produit cartésien** : combine chaque tuple d'une table avec chaque tuple d'une autre ;
- $\bowtie$ **jointure** : produit cartésien suivi d'une sélection sur l'égalité des clés (le cas utile) ;
- $\div$ **division** : « tous les … tels que … ».

```mermaid
flowchart TB
    A["Tables du modèle<br/>relationnel"] --> B["σ sélection<br/>(les lignes)"]
    A --> C["π projection<br/>(les colonnes)"]
    B --> D["⋈ jointure<br/>(relier les tables)"]
    C --> D
    D --> E["Résultat :<br/>une relation"]
```

> **À retenir** : une base de données relationnelle réunit plusieurs tables reliées par des clés. Une requête combine des opérateurs d'algèbre relationnelle. SQL traduit ces opérateurs « en phrases ».

::: facile
Une base de données a plusieurs tableaux.

Les tableaux se relient par des clés.

Une clé primaire identifie une ligne.

Une clé étrangère pointe vers une autre table.

On interroge avec des opérateurs simples.
:::

# Les formules

## Le schéma relationnel et les cardinalités

La **cardinalité** d'une relation $R$, notée $|R|$, est son nombre de tuples (de lignes) :

$$|R| = \text{nombre de tuples de } R$$

**Ce que cela représente.**

- **Données.** Une relation $R$ de $n$ tuples et une relation $S$ de $m$ tuples.
- **Méthode.** Le produit cartésien $R \times S$ accole chaque tuple de $R$ à chaque tuple de $S$ : il y a $n$ choix pour le premier, $m$ pour le second.
- **Résultat.** $|R \times S| = |R| \times |S| = n \times m$.
- **Interprétation.** Avec 3 palettes et 12 colis, le produit cartésien PALETTE × COLIS compte $3 \times 12 = 36$ tuples — presque tous faux, c'est pourquoi on préfère la jointure.

::: demonstration Cardinalité du produit cartésien
**Données.** Deux relations finies $R$ et $S$, de cardinalités $n = |R|$ et $m = |S|$.

**On cherche.** $|R \times S|$.

**Raisonnement.** Démonstration directe.
**Étape 1, définition du produit cartésien.** $R \times S = \{(r, s) : r \in R \text{ et } s \in S\}$.
**Étape 2, décompte.** Pour chaque tuple $r$ de $R$ (il y en a $n$), il existe exactement $m$ couples $(r, s)$ avec $s \in S$. Les couples sont deux à deux distincts.
**Étape 3, conclusion du décompte.** $|R \times S| = n \times m$.

**Conclusion.** $|R \times S| = |R| \times |S|$. Analyse d'unités : sans unité (un nombre de tuples).

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## La sélection σ et la projection π

La **sélection** $\sigma_C(R)$ garde les tuples de $R$ qui vérifient la condition $C$ ; la **projection** $\pi_{A_1,\dots,A_k}(R)$ garde seulement les attributs $A_1, \dots, A_k$ (les doublons sont éliminés dans le résultat) :

$$\sigma_{\text{masse\_kg} > 20}(\text{COLIS})$$

$$\pi_{\text{id\_colis},\,\text{masse\_kg}}(\text{COLIS})$$

**Ce que cela représente.**

- **Données.** La table COLIS avec 12 tuples, dont 5 de masse supérieure à $20\,\text{ kg}$.
- **Méthode.** $\sigma_{\text{masse\_kg} > 20}$ filtre les lignes ; $\pi$ ne garde que les colonnes demandées.
- **Résultat.** $|\sigma_{\text{masse\_kg} > 20}(\text{COLIS})| = 5$ et la projection renvoie 2 colonnes sur les mêmes tuples.
- **Interprétation.** Toute sélection réduit (ou conserve) le nombre de lignes : $|\sigma_C(R)| \leq |R|$, avec égalité si tous les tuples vérifient $C$.

::: demonstration La sélection ne crée pas de tuple
**Données.** Une relation $R$ et une condition $C$.

**On cherche.** Majorer $|\sigma_C(R)|$.

**Raisonnement.** Démonstration directe.
**Étape 1, définition.** $\sigma_C(R) = \{t \in R : C(t)\}$ est un sous-ensemble de $R$.
**Étape 2, inclusion.** Tout tuple de $\sigma_C(R)$ est un tuple de $R$ : $\sigma_C(R) \subseteq R$.

**Conclusion.** $|\sigma_C(R)| \leq |R|$. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## La jointure naturelle ⋈

La **jointure naturelle** $R \bowtie S$ relie les tuples de $R$ et de $S$ qui ont la même valeur sur les attributs de même nom. En pratique, ce sont la clé étrangère et la clé primaire :

$$R \bowtie S = \sigma_{R.A = S.A}(R \times S)$$

**Ce que cela représente.**

- **Données.** PALETTE (3 tuples) et COLIS (12 tuples), avec COLIS.id_palette clé étrangère vers PALETTE.id_palette.
- **Méthode.** On fait le produit cartésien (36 tuples), puis on ne garde que les 12 tuples où les id_palette coïncident.
- **Résultat.** $|\text{PALETTE} \bowtie \text{COLIS}| = 12$, jamais 36 : la jointure « recolle » les tables au lieu de les croiser bêtement.
- **Interprétation.** C'est l'opération qui donne son nom au modèle **relationnel** : les relations sont reliées par les clés.

![Les six opérateurs de l'algèbre relationnelle : σ sélection garde 5 lignes sur 12, π projection garde 2 colonnes, ρ renommage, × produit cartésien 3×12 = 36 tuples, ⋈ jointure recolle sur la clé et donne 12 tuples, ÷ division « tous les »](img/01-operateurs.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $R$ | une relation (table) | PALETTE |
| $\|R\|$ | cardinalité, nombre de tuples | $\|\text{COLIS}\| = 12$ |
| $\sigma_C(R)$ | sélection selon la condition $C$ | colis de masse $> 20\,\text{ kg}$ |
| $\pi_{A}(R)$ | projection sur l'attribut $A$ | liste des id_colis |
| $R \times S$ | produit cartésien | $3 \times 12 = 36$ tuples |
| $R \bowtie S$ | jointure naturelle sur les attributs communs | palettes avec leurs colis |
| PK / FK | clé primaire / clé étrangère | id_palette / id_palette dans COLIS |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, pas d'unité dérivée : les cardinalités $\|R\|$ sont des nombres **sans unité**, mais les attributs des tables portent des unités SI. La colonne `masse_kg` est en kilogrammes ($\text{kg}$, unité de base).

**La pesée du convoyeur s'affiche en grammes.** Le capteur de la cellule de palettisation affiche la masse d'un colis en grammes : $24\,500\,\text{g}$. La table COLIS, elle, stocke `masse_kg` en kilogrammes, et la sélection filtre avec $\sigma_{\text{masse\_kg} > 20}$. On convertit **avant** la comparaison :

$$24\,500\,\text{g} = 24\,500 \times 10^{-3}\,\text{kg} = 24{,}5\,\text{kg} > 20\,\text{kg} \;✓$$

Vérification : $24{,}5\,\text{kg} \times 1000 = 24\,500\,\text{g}$ — le colis est bien gardé par la sélection. Comparer $24\,500$ (en g) à $20$ (en kg) sans convertir n'aurait aucun sens.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\|R\|$ = nombre de tuples de $R$ | sans unité | un décompte est un nombre entier ✓ |
| $\|R \times S\| = \|R\| \times \|S\|$ | sans unité | $n \times m$ : nombre × nombre = nombre ✓ |
| $\|\sigma_C(R)\| \leq \|R\|$ | sans unité | sous-ensemble : cardinal ≤ cardinal ✓ |
| $\pi_{A_1,\dots,A_k}(R)$ | unités des attributs projetés | la projection conserve les unités des colonnes gardées ✓ |
| $R \bowtie S = \sigma_{R.A = S.A}(R \times S)$ | $R.A$ et $S.A$ dans la même unité $U$ | l'égalité de clés exige $U = U$ : une clé en g ne se joint pas à une clé en kg sans conversion ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $3\,\text{m} + 2\,\text{s}$ n'a pas de sens. Une donnée qui arrive dans une autre unité (g, mm, ms…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : CSV, JSON,<br/>liste de dicts"] --> B["1re : modèle<br/>relationnel"]
    B --> C["algèbre relationnelle<br/>(σ, π, ⋈)"]
    C --> D["SQL : SELECT,<br/>WHERE, JOIN (ch. 2)"]
    D --> E["SQL avancé : GROUP BY,<br/>requêtes imbriquées (ch. 3)"]
```

En seconde, [le chapitre 7](../informatique-seconde/07-donnees-structurees-csv-json-tables.md) lisait un CSV dans une liste de dictionnaires : une seule table, plate, sans lien.

Ce chapitre pose le modèle qui structure plusieurs tables et leurs liens : c'est le modèle relationnel, avec ses clés. [Le chapitre 2](02-sql-selection-jointures.md) en donnera la traduction en SQL (`SELECT`, `WHERE`, `JOIN`), et [le chapitre 3](03-sql-agregats-groupes.md) les requêtes d'agrégation (`GROUP BY`, `HAVING`) et les requêtes imbriquées.

# Exemple travaillé

**Quels colis de plus de 20 kg ont été palettisés le 2 décembre 2026, et sur quelle palette ?** On dispose des deux relations :

```text
PALETTE : (1, "2026-12-01", 12, 216, "OK") ; (2, "2026-12-02", 10, 190, "OK") ; (3, "2026-12-02", 14, 252, "KO")
COLIS   : (101, 1, 400, 300, 200, 18) ; (102, 1, 400, 300, 200, 22) ; (103, 2, 500, 400, 300, 19) ;
          (104, 2, 400, 300, 200, 24) ; (105, 3, 600, 400, 300, 18)
```

(Attributs de COLIS : id_colis, id_palette, longueur_mm, largeur_mm, hauteur_mm, masse_kg.)

**Étape 1, écrire la requête en algèbre relationnelle.** On sélectionne d'abord les palettes du 2 décembre, on joint avec les colis, on sélectionne les masses supérieures à $20\,\text{ kg}$, on projette sur les colonnes utiles :

$$\pi_{\text{id\_palette},\,\text{id\_colis},\,\text{masse\_kg}}\Big(\sigma_{\text{masse\_kg} > 20}\big(\sigma_{\text{date\_prod} = \text{« 2026-12-02 »}}(\text{PALETTE}) \bowtie \text{COLIS}\big)\Big)$$

**Étape 2, dérouler à la main.** $\sigma_{\text{date\_prod} = \text{« 2026-12-02 »}}(\text{PALETTE})$ garde les palettes 2 et 3. La jointure avec COLIS donne 3 tuples (les colis 103 et 104 pour la palette 2, le colis 105 pour la palette 3). La sélection masse $> 20\,\text{kg}$ ne garde que le colis **104** (palette 2, 24 kg).

**Étape 3, vérifier en Python.** On traduit les tables en listes de dictionnaires et on applique les opérateurs un par un :

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01", "nb_colis": 12,
     "masse_totale_kg": 216, "etat": "OK"},
    {"id_palette": 2, "date_prod": "2026-12-02", "nb_colis": 10,
     "masse_totale_kg": 190, "etat": "OK"},
    {"id_palette": 3, "date_prod": "2026-12-02", "nb_colis": 14,
     "masse_totale_kg": 252, "etat": "KO"},
]
colis = [
    {"id_colis": 101, "id_palette": 1, "longueur_mm": 400, "largeur_mm": 300,
     "hauteur_mm": 200, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "longueur_mm": 400, "largeur_mm": 300,
     "hauteur_mm": 200, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "longueur_mm": 500, "largeur_mm": 400,
     "hauteur_mm": 300, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "longueur_mm": 400, "largeur_mm": 300,
     "hauteur_mm": 200, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "longueur_mm": 600, "largeur_mm": 400,
     "hauteur_mm": 300, "masse_kg": 18},
]

# σ date_prod = "2026-12-02" sur PALETTE
palettes_du_jour = [p for p in palettes if p["date_prod"] == "2026-12-02"]
print("palettes du 2026-12-02 :", [p["id_palette"] for p in palettes_du_jour])

# jointure PALETTE ⋈ COLIS sur id_palette
jointure = [
    {**c, "date_prod": p["date_prod"]}
    for p in palettes_du_jour
    for c in colis
    if c["id_palette"] == p["id_palette"]
]
print("jointure :", len(jointure), "tuples (cardinalite)")

# σ masse_kg > 20 puis π id_palette, id_colis, masse_kg
resultat = [
    {"id_palette": j["id_palette"], "id_colis": j["id_colis"],
     "masse_kg": j["masse_kg"]}
    for j in jointure
    if j["masse_kg"] > 20
]
for r in resultat:
    print("colis", r["id_colis"], "sur palette", r["id_palette"], ":",
          fr(r["masse_kg"], 0), "kg")
print("cardinalité du résultat :", len(resultat))
```

**Étape 4, lire le résultat.** Un seul tuple : (palette 2, colis 104, 24 kg). Le colis 102 (22 kg) est écarté car sa palette date du 1er décembre : la condition sur la date l'élimine. Filtrer avant ou après la jointure donne le même résultat, mais filtrer avant demande moins de travail.

![Table du résultat de la requête composée : une ligne, (id_palette = 2, id_colis = 104, masse_kg = 24) ; le colis 102 (22 kg, palette 1) est barré car écarté par la sélection sur la date](img/01-requete-composee.svg)

**Sur le schéma.**

- **Données lues.** Le résultat comporte exactement 1 tuple, avec masse_kg = 24 kg.
- **Vérification du calcul.** $24 > 20$ ✓ et la palette 2 a bien date_prod = « 2026-12-02 » ✓. Le colis 102 a masse 22 kg > 20 mais sa palette 1 date du 1er décembre, donc $\sigma_{\text{date}}$ l'élimine avant la jointure.
- **Interprétation.** La requête lit « parmi les palettes du 2 décembre, les colis de plus de 20 kg ». La sélection sur PALETTE réduit d'abord la jointure de 5 à 3 tuples (colis 103, 104, 105), puis la sélection sur la masse n'en garde qu'un.

**Étape 5, interpréter pour l'atelier.** Sur la palette 2 du 2 décembre, un seul colis dépasse 20 kg : le colis 104 (24 kg, cotes 400 × 300 × 200 mm). Le robot à ventouses devra régler sa dépression (en Pa) en conséquence — la masse du colis pilote la force de préhension, voir [chaîne d'énergie en 3e](../../college/technologie-3eme/02-chaine-energie.md).

# Pièges classiques

> **Piège classique** : confondre produit cartésien $\times$ et jointure $\bowtie$. Avec 3 palettes et 12 colis, PALETTE × COLIS fait 36 tuples dont 24 absurdes (un colis attribué à la mauvaise palette) ; la jointure n'en garde que 12. **Détection** : dès qu'on combine deux tables reliées par une clé, c'est $\bowtie$ (ou `JOIN` en SQL), jamais $\times$ seul.

> **Piège n°2** : oublier que la projection π élimine les doublons. $\pi_{\text{id\_palette}}(\text{COLIS})$ sur 12 colis répartis sur 3 palettes renvoie 3 tuples, pas 12. **Détection** : compter les valeurs distinctes, pas les lignes.

> **Piège n°3** : violer l'intégrité référentielle. Si COLIS contient un tuple avec id_palette = 99 alors qu'aucune palette 99 n'existe, la base est incohérente : une clé étrangère doit toujours pointer vers un tuple existant. **Détection** : la contrainte FOREIGN KEY de SQL refuse ce tuple à l'insertion.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Clés d'un schéma de bibliothèque

**Difficulté : 1/5**

La bibliothèque de l'atelier gère ses ouvrages avec deux tables :

```text
OUVRAGE(id_ouvrage, titre, auteur, annee)
EXEMPLAIRE(id_exemplaire, id_ouvrage, etat)
```

1. Quelles sont les clés primaires de chaque table ?
2. Quelle est la clé étrangère ? De quelle table pointe-t-elle vers quelle table ?
3. Quel est le domaine de l'attribut `annee` ?

**Solution**

1. La clé primaire de OUVRAGE est `id_ouvrage` ; celle de EXEMPLAIRE est `id_exemplaire` : chacune identifie un tuple sans ambiguïté.
2. La clé étrangère est `EXEMPLAIRE.id_ouvrage` : elle pointe vers la clé primaire `OUVRAGE.id_ouvrage` et dit « cet exemplaire est un exemplaire de cet ouvrage ».
3. Le domaine de `annee` est l'ensemble des entiers (par exemple 2026).

```python run
ouvrage = {"id_ouvrage": 1, "titre": "Usinage", "auteur": "D. Mercier",
           "annee": 2026}
exemplaire = {"id_exemplaire": 101, "id_ouvrage": 1, "etat": "neuf"}
print("PK OUVRAGE : id_ouvrage ; PK EXEMPLAIRE : id_exemplaire")
print("FK : EXEMPLAIRE.id_ouvrage =", exemplaire["id_ouvrage"],
      "→ OUVRAGE.id_ouvrage =", ouvrage["id_ouvrage"])
print("annee est un entier :", isinstance(ouvrage["annee"], int))
```

::: demonstration Unicité de la clé primaire
**Données.** Une relation $R$ avec une clé primaire $K$.

**On cherche.** Montrer que deux tuples distincts n'ont pas la même valeur de $K$.

**Raisonnement.** Démonstration par l'absurde.
**Étape 1, hypothèse.** Supposons deux tuples distincts $t_1 \neq t_2$ avec $K(t_1) = K(t_2)$.
**Étape 2, contradiction.** La clé primaire identifie chaque tuple : deux tuples ayant la même valeur de $K$ seraient le même tuple, donc $t_1 = t_2$, ce qui contredit $t_1 \neq t_2$.

**Conclusion.** La valeur de la clé primaire est unique dans la relation. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 2 — Cardinalités et produit cartésien

**Difficulté : 2/5**

On a $|\text{PALETTE}| = 3$, $|\text{COLIS}| = 12$ et $|\text{DEFAUT}| = 5$. Calculer :

1. $|\text{PALETTE} \times \text{COLIS}|$ ;
2. $|\text{PALETTE} \bowtie \text{COLIS}|$ sachant que chaque colis appartient à exactement une palette ;
3. $|\sigma_{\text{etat} = \text{« KO »}}(\text{PALETTE})|$ sachant qu'une seule palette a l'état « KO ».

**Solution**

1. $|\text{PALETTE} \times \text{COLIS}| = 3 \times 12 = 36$ tuples.
2. La jointure recolle chaque colis à sa palette : $|\text{PALETTE} \bowtie \text{COLIS}| = 12$ tuples.
3. La sélection garde 1 tuple : cardinalité 1.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n_palette, n_colis, n_defaut = 3, 12, 5
print("|PALETTE x COLIS| =", n_palette * n_colis, "tuples (produit cartésien)")
print("|PALETTE ⋈ COLIS| =", n_colis,
      "tuples (jointure, chaque colis a 1 palette)")
print("|σ etat=KO (PALETTE)| = 1 tuple")
```

::: demonstration Cardinalité de la jointure
**Données.** $R$ et $S$ reliées par une clé étrangère $S.B$ vers la clé primaire $R.A$, chaque tuple de $S$ pointant vers un tuple de $R$.

**On cherche.** $|R \bowtie S|$.

**Raisonnement.** Démonstration directe.
**Étape 1, définition.** $R \bowtie S$ garde les couples $(r, s)$ de $R \times S$ tels que $s.B = r.A$.
**Étape 2, bijection.** À chaque tuple $s$ de $S$ correspond exactement un tuple $r$ de $R$ (celui dont la clé vaut $s.B$), donc un seul couple $(r, s)$.

**Conclusion.** $|R \bowtie S| = |S|$. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 3 — Sélection puis projection sur COLIS

**Difficulté : 3/5**

Avec la table COLIS de l'exemple (colis 101 à 105, masses 18, 22, 19, 24, 18 kg), écrire en algèbre relationnelle puis appliquer :

1. $\sigma_{\text{masse\_kg} \geq 20}(\text{COLIS})$ : quels colis ?
2. $\pi_{\text{id\_colis},\,\text{masse\_kg}}$ du résultat : quelles colonnes restent ?

**Solution**

1. Les colis de masse $\geq 20\,\text{ kg}$ sont le 102 (22 kg) et le 104 (24 kg) : 2 tuples.
2. La projection garde les colonnes id_colis et masse_kg : le résultat a 2 tuples à 2 colonnes.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

colis = [
    {"id_colis": 101, "id_palette": 1, "masse_kg": 18},
    {"id_colis": 102, "id_palette": 1, "masse_kg": 22},
    {"id_colis": 103, "id_palette": 2, "masse_kg": 19},
    {"id_colis": 104, "id_palette": 2, "masse_kg": 24},
    {"id_colis": 105, "id_palette": 3, "masse_kg": 18},
]
lourds = [c for c in colis if c["masse_kg"] >= 20]
print("σ masse_kg >= 20 :",
      [(c["id_colis"], fr(c["masse_kg"], 0)) for c in lourds])
projection = [(c["id_colis"], c["masse_kg"]) for c in lourds]
print("π id_colis, masse_kg :", projection, "->", len(projection),
      "tuples x 2 colonnes")
```

::: demonstration Composition σ puis π
**Données.** Une relation $R$, une condition $C$, une liste d'attributs $A$.

**On cherche.** La relation $\pi_A(\sigma_C(R))$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $\sigma_C(R) = \{t \in R : C(t)\}$, donc $|\sigma_C(R)| \leq |R|$.
**Étape 2.** $\pi_A$ applique une fonction surjective de $\sigma_C(R)$ vers l'ensemble des valeurs de $A$ présentes, en éliminant les doublons.

**Conclusion.** $\pi_A(\sigma_C(R))$ a au plus $|\sigma_C(R)|$ tuples, souvent moins (doublons supprimés). Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 4 — Jointure DEFAUT ⋈ COLIS

**Difficulté : 3/5**

La table DEFAUT contient : (1, 101, « arrachement », « 08:12 », 2), (2, 104, « ventouse sale », « 09:47 », 3), (3, 104, « arrachement », « 10:03 », 2). Jointure DEFAUT ⋈ COLIS sur id_colis :

1. Combien de tuples dans le résultat ?
2. Quels tuples ont le type_defaut « arrachement » ?

**Solution**

1. Chaque défaut pointe vers un colis existant (101 ou 104) : la jointure donne 3 tuples, enrichis des colonnes de COLIS.
2. Les tuples 1 et 3, soit 2 tuples « arrachement » (colis 101 à 08:12 et colis 104 à 10:03).

```python run
defauts = [
    {"id_defaut": 1, "id_colis": 101, "type_defaut": "arrachement",
     "heure": "08:12", "gravite": 2},
    {"id_defaut": 2, "id_colis": 104, "type_defaut": "ventouse sale",
     "heure": "09:47", "gravite": 3},
    {"id_defaut": 3, "id_colis": 104, "type_defaut": "arrachement",
     "heure": "10:03", "gravite": 2},
]
colis = {101: {"masse_kg": 18}, 104: {"masse_kg": 24}}
jointure = [{**d,
            "masse_kg": colis[d["id_colis"]]["masse_kg"]} for d in defauts]
print("|DEFAUT ⋈ COLIS| =", len(jointure), "tuples")
arrachements = [d for d in jointure if d["type_defaut"] == "arrachement"]
print("arrachements :",
      [(d["id_defaut"], d["id_colis"], d["heure"]) for d in arrachements])
```

::: demonstration Jointure et enrichissement
**Données.** $D$ (défauts) avec clé étrangère id_colis vers $C$ (colis).

**On cherche.** $D \bowtie C$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque tuple $d$ de $D$ a un id_colis qui existe dans $C$ (intégrité référentielle), donc un unique $c$ tel que $d.id\_colis = c.id\_colis$.
**Étape 2.** Le couple $(d, c)$ forme un tuple de la jointure, avec toutes les colonnes de $D$ et de $C$.

**Conclusion.** $|D \bowtie C| = |D|$ et chaque tuple est « enrichi » des attributs du colis. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 5 — Produit cartésien contre jointure

**Difficulté : 4/5**

On calcule PALETTE × DEFAUT avec $|\text{PALETTE}| = 3$ et $|\text{DEFAUT}| = 5$. Les 5 défauts portent sur les colis 101, 102 (palette 1), 103 (palette 2), 104 (palette 2), 105 (palette 3).

1. Combien de tuples dans PALETTE × DEFAUT ? Combien ont un colis qui appartient réellement à la palette du tuple ?
2. Quelle opération de l'algèbre relationnelle donne exactement les bons couples ?

**Solution**

1. $|\text{PALETTE} \times \text{DEFAUT}| = 3 \times 5 = 15$ tuples. Seuls les 5 couples où la palette du défaut (via le colis) coïncide avec la palette du tuple sont cohérents : 5 bons, 10 faux.
2. C'est la jointure en deux temps : $\text{PALETTE} \bowtie \text{COLIS} \bowtie \text{DEFAUT}$ (ou $\text{PALETTE} \bowtie (\text{COLIS} \bowtie \text{DEFAUT})$), qui ne garde que les 5 bons tuples.

```python run
palettes = [1, 2, 3]
defauts = [("d1", 101), ("d2", 102), ("d3", 103), ("d4", 104), ("d5", 105)]
colis_palette = {101: 1, 102: 1, 103: 2, 104: 2, 105: 3}

produit = [(p, d, c) for p in palettes for (d, c) in defauts]
print("|PALETTE x DEFAUT| =", len(produit), "tuples")
bons = [t for t in produit if colis_palette[t[2]] == t[0]]
print("couples cohérents (palette du colis = palette) :", len(bons), "->",
      [(t[0], t[1]) for t in bons])
```

::: demonstration Le produit cartésien contient la jointure
**Données.** $R$, $S$, $T$ avec clés étrangères de $T$ vers $S$ et de $S$ vers $R$.

**On cherche.** Les tuples « cohérents » de $R \times T$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Un tuple $(r, t)$ de $R \times T$ est cohérent si la clé de $t$ mène (par $S$) à $r$.
**Étape 2.** La condition s'écrit $t.id\_colis \in \pi_{id\_colis}(\sigma_{id\_palette = r}(S))$, c'est exactement la définition de la double jointure $R \bowtie S \bowtie T$.

**Conclusion.** Les tuples cohérents de $R \times T$ sont ceux de $R \bowtie S \bowtie T$ : la jointure est un produit cartésien filtré. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 6 — Intégrité référentielle et suppression

**Difficulté : 4/5**

On veut supprimer la palette 2 de PALETTE. COLIS contient encore les colis 103 et 104 qui la référencent (id_palette = 2).

1. Que refuse la contrainte de clé étrangère ? Pourquoi ?
2. Quelles sont les deux politiques possibles pour la suppression (avec ou sans cascade) ?
3. Laquelle choisir pour la cellule de palettisation, où l'historique des défauts doit être conservé ?

**Solution**

1. La contrainte FOREIGN KEY refuse la suppression : tant que des colis référencent la palette 2, la supprimer laisserait des clés étrangères « orphelines » (intégrité référentielle violée).
2. Deux politiques : (a) refuser la suppression (RESTRICT) ; (b) supprimer en cascade (ON DELETE CASCADE), qui efface aussi les colis 103 et 104 — et alors les défauts qui les référencent, etc.
3. Pour la cellule, on choisit le refus (ou l'archivage) : l'historique de production (palettes, colis, défauts) est une trace qualité à conserver ; on marque plutôt la palette « archivée » (etat = « ARCHIVE »).

```python run
colis = [
    {"id_colis": 103, "id_palette": 2},
    {"id_colis": 104, "id_palette": 2},
]

# politique RESTRICT : la suppression de la palette 2 est refusee
orphelins = [c for c in colis if c["id_palette"] == 2 ]
print("RESTRICT :", len(orphelins),
      "colis deviendraient orphelins → suppression refusée")

# politique CASCADE : on supprimerait aussi les colis references
print("CASCADE : on supprimerait", len(orphelins),
      "colis avec la palette 2 (historique perdu)")
```

::: demonstration Intégrité référentielle
**Données.** Une table $S$ avec clé étrangère $B$ vers la clé primaire $A$ de $R$.

**On cherche.** La condition pour que la base reste cohérente.

**Raisonnement.** Démonstration directe.
**Étape 1, définition.** L'intégrité référentielle exige : pour tout tuple $s$ de $S$, il existe un tuple $r$ de $R$ tel que $s.B = r.A$.
**Étape 2, conséquence sur les suppressions.** Si l'on supprime un tuple $r$ de $R$, tout tuple $s$ tel que $s.B = r.A$ viole la contrainte. Il faut donc le supprimer aussi (cascade), ou refuser la suppression de $r$.

**Conclusion.** $\forall s \in S,\ \exists r \in R : s.B = r.A$ ; aucune clé étrangère ne pointe dans le vide. Analyse d'unités : sans unité.

**Source.** [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf)
:::

## Exercice 7 — Base de production de la cellule de palettisation (exercice pivot : modèle relationnel)

**Difficulté : 5/5**

La cellule de palettisation de l'atelier GMP comprend un convoyeur, un robot à ventouses et un automate M221. L'automate enregistre les palettes produites, les colis déposés, les défauts constatés et l'état de ses capteurs. On veut modéliser tout cela en une base relationnelle.

![La cellule de palettisation : 1. le convoyeur amène les colis (101, 102, 104). 2. le robot à ventouses les dépose sur la palette 2. 3. l'automate M221 pilote la cellule et enregistre palettes, colis, défauts et capteurs dans la base](img/01-pivot-cellule.svg)

Tables proposées :

```text
PALETTE(id_palette, date_prod, nb_colis, masse_totale_kg, etat)
COLIS(id_colis, id_palette, longueur_mm, largeur_mm, hauteur_mm, masse_kg)
DEFAUT(id_defaut, id_colis, type_defaut, heure, gravite)
CAPTEUR(id_capteur, nom, type, unite, seuil)
```

1. Donner le schéma relationnel complet avec clés primaires (soulignées) et clés étrangères, et dessiner les liens.
2. Écrire en algèbre relationnelle : « les défauts de gravité au moins 3 constatés sur les colis de la palette du 2026-12-02 ».
3. Avec $|\text{PALETTE}| = 3$ et $|\text{CAPTEUR}| = 6$, calculer $|\text{PALETTE} \times \text{CAPTEUR}|$ et expliquer pourquoi aucune jointure n'est possible entre ces deux tables.

**Rappel.** En seconde, [le chapitre 7 sur les données structurées](../informatique-seconde/07-donnees-structurees-csv-json-tables.md) montrait qu'une liste de dictionnaires Python est une table plate. Ici, plusieurs tables se relient par des clés étrangères pour éviter les répétitions.

**Solution**

1. Schéma relationnel (PK soulignée, FK en italique) :

```text
PALETTE(id_palette, date_prod, nb_colis, masse_totale_kg, etat)
COLIS(id_colis, *id_palette*, longueur_mm, largeur_mm, hauteur_mm, masse_kg)
DEFAUT(id_defaut, *id_colis*, type_defaut, heure, gravite)
CAPTEUR(id_capteur, nom, type, unite, seuil)
```

Liens : COLIS.id_palette → PALETTE.id_palette ; DEFAUT.id_colis → COLIS.id_colis. CAPTEUR est indépendante : elle décrit les capteurs de l'automate M221 (pression de ventouse en Pa, température en °C, débit en m³/h), sans lien avec les palettes.

2. La requête composée :

$$\pi_{\text{id\_defaut},\,\text{type\_defaut},\,\text{heure}}\Big(\sigma_{\text{gravite} \geq 3}\big(\text{DEFAUT} \bowtie \sigma_{\text{date\_prod} = \text{« 2026-12-02 »}}(\text{PALETTE}) \bowtie \text{COLIS}\big)\Big)$$

3. $|\text{PALETTE} \times \text{CAPTEUR}| = 3 \times 6 = 18$ tuples, tous absurdes : PALETTE et CAPTEUR n'ont aucun attribut commun, donc aucune jointure naturelle n'est définie (la jointure sur attribut vide serait le produit cartésien lui-même). Les capteurs ne « appartiennent » à aucune palette.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

palettes = [
    {"id_palette": 1, "date_prod": "2026-12-01"},
    {"id_palette": 2, "date_prod": "2026-12-02"},
    {"id_palette": 3, "date_prod": "2026-12-02"},
]
colis = [
    {"id_colis": 101, "id_palette": 1},
    {"id_colis": 104, "id_palette": 2},
    {"id_colis": 105, "id_palette": 3},
]
defauts = [
    {"id_defaut": 2, "id_colis": 104, "type_defaut": "ventouse sale",
     "heure": "09:47", "gravite": 3},
    {"id_defaut": 4, "id_colis": 105, "type_defaut": "bourrage",
     "heure": "11:20", "gravite": 4},
    {"id_defaut": 5, "id_colis": 101, "type_defaut": "arrachement",
     "heure": "08:12", "gravite": 2},
]
capteurs = ["pression_ventouse", "temperature", "debit_air",
            "vitesse_convoyeur", "niveau_palette", "etat_robot"]

pal_du_jour = [p["id_palette"] for p in palettes if p["date_prod"] == "2026-12-02"]
colis_du_jour = [c["id_colis"] for c in colis if c["id_palette"] in pal_du_jour]
res = [d for d in defauts if d["id_colis"] in colis_du_jour and d["gravite"] >= 3]
print("palettes du 2026-12-02 :", pal_du_jour, "; colis :", colis_du_jour)
print("défauts gravite >= 3 sur ces colis :",
      [(d["id_defaut"], d["type_defaut"], d["heure"]) for d in res])
print("|PALETTE x CAPTEUR| =", len(palettes) * len(capteurs),
      "tuples, aucun joignable (pas d'attribut commun)")
```

::: demonstration Requête composée sur trois tables
**Données.** PALETTE, COLIS, DEFAUT reliées par deux clés étrangères en chaîne.

**On cherche.** Les défauts graves des colis des palettes d'une date donnée.

**Raisonnement.** Démonstration directe.
**Étape 1.** $\sigma_{date}(PALETTE)$ réduit PALETTE aux palettes du jour (2 et 3).
**Étape 2.** La jointure avec COLIS ne garde que les colis de ces palettes (104, 105) ; celle avec DEFAUT ne garde que leurs défauts.
**Étape 3.** La sélection gravite $\geq 3$ élimine le défaut 5 (gravite 2, colis 101 de la palette 1 de toute façon écartée) ; il reste les défauts 2 et 4.

**Conclusion.** Le résultat est $\{(2, \text{« ventouse sale »}, 09{:}47), (4, \text{« bourrage »}, 11{:}20)\}$. Analyse d'unités : gravite sans unité, heure en h. **Source.** [Éduscol, programme et ressources NSI — bases de données](https://eduscol.education.gouv.fr/5664/programmes-et-ressources-en-numerique-et-sciences-informatiques-voie-g)
:::

**Modéliser la cellule en tables reliées, c'est poser les bonnes clés : chaque donnée n'est écrite qu'une fois, et chaque requête devient une combinaison d'opérateurs.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quoi sert une clé primaire ?
2. À quoi sert une clé étrangère ?
3. Combien de lignes compte le produit cartésien de 4 lignes par 6 lignes ?
4. Quelle opération garde certaines lignes, et laquelle garde certaines colonnes ?
5. Pourquoi préférer une jointure à un produit cartésien ?

**Solution**

1. Elle identifie chaque ligne sans ambiguïté. À revoir : [Le modèle relationnel : des tables reliées par des clés](#le-modele-relationnel-des-tables-reliees-par-des-cles).
2. Elle désigne une ligne d'une autre table. À revoir : [Exercice 1 — Clés d'un schéma de bibliothèque](#exercice-1-cles-d-un-schema-de-bibliotheque).
3. $4 \times 6 = 24$. À revoir : [Exercice 2 — Cardinalités et produit cartésien](#exercice-2-cardinalites-et-produit-cartesien).
4. La sélection garde des lignes. La projection garde des colonnes. À revoir : [La sélection σ et la projection π](#la-selection-et-la-projection).
5. Elle ne garde que les couples de lignes réellement liés. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Une **relation** est une table : attributs (colonnes, typés) et tuples (lignes) :
  - $\boldsymbol{|R| = \text{nombre de tuples de } R}$
- Une **clé primaire** identifie chaque tuple ; une **clé étrangère** référence une clé primaire d'une autre table :
  - $\boldsymbol{\text{FK } S.B \rightarrow \text{PK } R.A \ \text{ équivaut à }\  \forall s \in S,\ \exists r \in R : s.B = r.A}$
- Les opérateurs de l'algèbre relationnelle :
  - $\boldsymbol{\sigma_C(R)}$ sélection · $\boldsymbol{\pi_A(R)}$ projection · $\boldsymbol{R \bowtie S = \sigma_{R.A=S.A}(R \times S)}$ jointure
  - $\boldsymbol{|R \times S| = |R| \times |S|}$ et $\boldsymbol{|R \bowtie S| = |S|}$ quand chaque tuple de $S$ joint avec un seul tuple de $R$
- La projection élimine les doublons ; la sélection ne crée jamais de tuple ($|\sigma_C(R)| \leq |R|$).
- Image mentale : des tableaux reliés par des flèches de clés, comme les pièces d'un mécano.
- En atelier GMP : la base de production de la cellule de palettisation (palettes, colis, défauts, capteurs de l'automate M221).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Filtrer des lignes | $\sigma_C(R)$ | Les formules, exercice 3 |
| Garder des colonnes | $\pi_{A_1,\dots,A_k}(R)$ | Les formules, exercice 3 |
| Relier deux tables par une clé | $R \bowtie S$ | Exemple travaillé, exercice 4 |
| Compter les tuples d'un croisement | $\|R \times S\| = \|R\| \times \|S\|$ | Exercice 2 |
| Relier trois tables en chaîne | $R \bowtie S \bowtie T$ | Exercice 7 (pivot) |
| Garantir la cohérence des liens | contrainte FOREIGN KEY | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : modèle relationnel et requêtes.
- [Serge Abiteboul, Richard Hull et Victor Vianu, *Foundations of Databases*, Inria, chapitre 4 sur les requêtes et l'algèbre relationnelle, en anglais](http://webdam.inria.fr/Alice/pdfs/Chapter-4.pdf) : opérateurs de l'algèbre relationnelle.
- [Raghu Ramakrishnan et Johannes Gehrke, *Database Management Systems*, université du Wisconsin, chapitre 5 sur le langage SQL, en anglais](https://pages.cs.wisc.edu/~dbbook/openAccess/thirdEdition/slides/slides3ed-english/Ch5_SQL.pdf) : passage au langage SQL.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — modèle relationnel, clés primaire et étrangère, première NSI](https://www.youtube.com/results?search_query=modele+relationnel+cle+primaire+cle+etrangere+NSI+premiere)
- [YouTube — algèbre relationnelle, sélection projection jointure](https://www.youtube.com/results?search_query=algebre+relationnelle+selection+projection+jointure+cours)
