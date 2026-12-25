---
id: Timmy-INF-BDD-ENTR-001
titre: Entrepôt de données, faire des bilans sans ralentir le travail
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, entrepôt, étoile, décisionnel, colonnes, indicateur, moyenne pondérée]
metiers: [Bases de données]
ordre: 4
resume: Chaque lundi à neuf heures, le bilan du directeur fige l'écran des vendeurs. Et quand le chiffre arrive, deux services en donnent deux versions. Un entrepôt de données sépare le travail du jour et les bilans, avec des définitions communes. Ce cours montre comment le construire, pourquoi il lit si vite, et comment un total peut raconter le contraire de ses détails.
---

> **Fil rouge Bases de données** · **Vient de** : [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md), [index et requêtes rapides](index-requetes-rapides.md) · **Sert à** : [mesures en continu](mesures-en-continu.md), [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Admin.11 « Optimisation des données et des systèmes décisionnels » ; compétence « Gérer », niveau 3, « AC34.02 : Préparer et extraire les données pour l'exploitation »

**À la fin de ce cours, vous saurez :**

- séparer ce que l'on mesure de ce qui sert à trier (exercice 1) ;
- interroger un schéma en étoile (exercice 2) ;
- éviter de compter deux fois (exercices 3 et 6) ;
- garder l'histoire d'une machine qui change d'atelier (exercice 4) ;
- estimer le gain d'un rangement en colonnes, et lire un total sans se tromper (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux métiers, deux bases

Un vendeur ouvre une commande, change une ligne et valide. Il lit très peu de données, très souvent. Un directeur demande le chiffre d'affaires par mois sur cinq ans. Il lit presque tout, rarement.

Une seule base sert mal ces deux métiers. On recopie donc les données dans une seconde base, faite pour l'analyse : l'**entrepôt de données**.

![Les bases de production, de maintenance et de ventes alimentent un chargement nocturne, puis l'entrepôt, puis les bilans](img/ent-flux.svg)

**Sur le schéma.**

- **À gauche.** Les bases de travail, une par service.
- **Au milieu.** Un chargement nettoie et rassemble, chaque nuit par exemple.
- **À droite.** L'entrepôt garde l'historique et nourrit les bilans.
- **Interprétation.** Un bilan lourd ne gêne plus personne, et tous les services lisent les mêmes chiffres.

::: facile
1 base sert au travail de tous les jours.
1 autre sert aux bilans.
On copie les données de l'une vers l'autre, la nuit.
:::

## Combien ? Et par quoi ?

Tout bilan se dit de la même façon : « **combien** de minutes d'arrêt, **par** atelier et **par** mois ? ».

Ce que l'on compte est un **fait** : une durée, une quantité, un montant. Ce qui sert à trier est une **dimension** : la date, la machine, la cause. On place les faits au centre et les dimensions autour. Le dessin ressemble à une étoile.

![Au centre, les arrêts avec leur durée et leur coût ; autour, la date, la machine, la cause et l'équipe](img/ent-etoile.svg)

**Sur le schéma.**

- **Au centre.** Une ligne par arrêt, avec ses mesures et ses quatre clés.
- **Autour.** Des tables courtes, avec des mots que tout le monde comprend.
- **Interprétation.** N'importe quelle question « combien, par quoi » suit une ou deux branches.

::: facile
Un fait dit combien.
Une dimension dit par quoi on trie.
Les faits sont au milieu, les dimensions autour.
:::

## Répéter, mais exprès

Dans la dimension « machine », le nom de l'atelier est répété à chaque machine. La [normalisation](normaliser-une-base.md) l'interdirait dans une base de travail. Ici, personne ne modifie à la main : le chargement écrit tout. La répétition évite une jointure et garde des bilans simples à écrire.

::: facile
Dans l'entrepôt, on répète certains mots.
C'est voulu : les bilans sont plus simples.
Un programme se charge de tout tenir à jour.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| fait | événement mesuré | un arrêt de 30 min |
| dimension | axe de tri | la machine |
| grain | ce que représente une ligne de faits | un arrêt, sur une machine |
| mesure additive | nombre que l'on peut additionner partout | une durée |
| chargement | copie nettoyée depuis les bases de travail | chaque nuit |
| lac de données | fichiers bruts, gardés tels quels | un export par jour |

::: facile
Grain : ce que raconte 1 ligne.
Chargement : la copie de la nuit.
Lac : un grand dossier de fichiers bruts.
:::

# Les règles et les outils

## Dire le grain en une phrase

Avant de créer la table, on écrit : « une ligne = … ». Par exemple : « une ligne = un arrêt d'une machine ». Toutes les mesures de la table doivent être vraies à ce niveau. Le coût d'un arrêt convient.

Le budget annuel de la machine ne convient pas : il serait répété à chaque arrêt, puis additionné.

```sql
CREATE TABLE fait_arret (
    date_id    integer NOT NULL REFERENCES dim_date,
    machine_id integer NOT NULL REFERENCES dim_machine,
    cause_id   integer NOT NULL REFERENCES dim_cause,
    equipe_id  integer NOT NULL REFERENCES dim_equipe,
    minutes    integer NOT NULL,
    cout_eur   numeric(10, 2) NOT NULL
);
```

## Additionner ce qui s'additionne

| Mesure | S'additionne ? | À faire |
|---|---|---|
| durée, quantité, montant | oui, sur tous les axes | `sum` |
| stock en fin de journée | oui par magasin, non par jour | prendre le dernier jour, ou une moyenne |
| taux, pourcentage, prix unitaire | non | ranger les deux nombres et diviser à la fin |

On ne range donc jamais un taux seul. On range les pièces fabriquées et les rebuts. L'exercice 7 montre pourquoi.

## Ranger par colonnes

Une base de travail garde chaque ligne ensemble. Une base d'analyse garde chaque **colonne** ensemble.

![En lignes, toutes les cases sont lues ; en colonnes, la seule colonne durée est lue](img/ent-colonnes.svg)

**Sur le schéma.**

- **Question.** On cherche la durée totale.
- **À gauche.** Les durées sont mêlées au reste. La base lit tout.
- **À droite.** Elle lit la seule colonne utile.
- **Interprétation.** Une colonne contient des valeurs qui se ressemblent. Elle se compresse donc très bien.

La table contient $C$ colonnes de même taille. La question en utilise $k$, et la compression divise leur volume par $\tau$. On lit le volume $V'$ au lieu de $V$ :

$$V' = \frac{k}{C\,\tau}\,V$$

::: demonstration Le volume lu en colonnes

**Données.** Une table de $n$ lignes et $C$ colonnes, avec $s$ octets par case. Une question utilise $k$ colonnes. La compression divise leur volume par $\tau$.

**On cherche.** Le volume lu $V'$, en fonction du volume $V$ de la table non compressée.

**Raisonnement.** Démonstration directe : on compte les cases lues dans chaque rangement.

:::: calcul Compter les cases
- [3] En lignes, on lit toutes les cases : $V = n \times C \times s$ octets.
- [3] En colonnes, on lit $k$ colonnes : $n \times k \times s$ octets avant compression.
- [4] La compression divise ce volume par $\tau$ : $V' = \dfrac{n\,k\,s}{\tau}$.
- [4] On écrit $n\,s = \dfrac{V}{C}$, puis on remplace.
- [1] On obtient :

  $$V' = \frac{k}{C\,\tau}\,V$$

::::

**Conclusion.** Le volume lu est multiplié par $k/(C\,\tau)$. Il s'exprime en octets, comme $V$.

**Source.** [Michael Stonebraker et ses coauteurs, *C-Store: A Column-oriented DBMS*, MIT, 2005](https://people.csail.mit.edu/tdanford/6830papers/stonebraker-cstore.pdf).

:::

Le prix à payer se voit à l'écriture. Ajouter une ligne touche toutes les colonnes. On charge donc par gros paquets, et non ligne par ligne.

## Charger, puis recharger sans crainte

Un chargement suit trois étapes : **extraire**, **transformer**, **charger**. On les résume par le sigle ETL (*Extract, Transform, Load*). Beaucoup d'équipes chargent aujourd'hui les données brutes d'abord, puis les transforment en SQL dans l'entrepôt.

Une règle évite la plupart des ennuis : **relancer deux fois donne le même résultat**. Pour cela, on remplace une journée entière dans une [transaction](transactions-acces-simultanes.md) :

```sql
BEGIN;
DELETE FROM fait_arret WHERE date_id = 20260302;
INSERT INTO fait_arret
SELECT date_id, machine_id, cause_id, equipe_id, minutes, cout_eur
FROM arret_nettoye
WHERE date_id = 20260302;
COMMIT;
```

## Le lac, et la maison au bord du lac

Un **lac de données** garde les fichiers bruts, à bas prix. On y range souvent des fichiers **Parquet**, un format en colonnes compressées. On l'organise en trois niveaux : brut, nettoyé, prêt pour les bilans.

Sans catalogue, le lac devient vite un marécage : personne ne sait plus ce que contiennent les fichiers. Des formats de table, comme Apache Iceberg, ajoutent un catalogue, des transactions et des versions. On parle alors de *lakehouse*.

Pour quelques dizaines de gigaoctets, un seul ordinateur suffit souvent. DuckDB, par exemple, interroge des fichiers Parquet en SQL sans serveur.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Regrouper et comparer<br/>(BAC+1)"] --> B["Index et requêtes rapides<br/>(BAC+2)"]
    B --> C["Entrepôt de données<br/>(BAC+3)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

Les [regroupements](sql-groupes-fenetres-vues.md) donnent le langage des bilans. Un [index](index-requetes-rapides.md) aide à trouver peu de lignes ; un rangement en colonnes aide à les additionner toutes.

# Exemple travaillé

**Combien de minutes d'arrêt, par mois et par atelier ?** La table de faits contient huit arrêts. La machine 1 est un tour et la machine 2 une fraiseuse, dans l'atelier Usinage. La machine 3 est une presse, dans l'atelier Formage.

| Date | Machine | Minutes |
|---|---|---|
| 2 mars | 1 | 30 |
| 10 mars | 2 | 90 |
| 17 mars | 3 | 15 |
| 24 mars | 1 | 20 |
| 3 avril | 2 | 40 |
| 9 avril | 3 | 45 |
| 14 avril | 1 | 60 |
| 21 avril | 3 | 20 |

**Étape 1, la requête.** Les mesures viennent du centre, et les critères des branches :

```sql
SELECT d.mois, m.atelier, sum(a.minutes) AS minutes
FROM fait_arret AS a
JOIN dim_date    AS d ON d.date_id = a.date_id
JOIN dim_machine AS m ON m.machine_id = a.machine_id
GROUP BY d.mois, m.atelier
ORDER BY d.mois, m.atelier;
```

**Étape 2, le calcul à la main.** Mars, Usinage : $30 + 90 + 20 = 140$. Mars, Formage : 15. Avril, Usinage : $40 + 60 = 100$. Avril, Formage : $45 + 20 = 65$.

**Étape 3, le contrôle.** Le total des cases vaut $140 + 15 + 100 + 65 = 320$. Le total des huit lignes vaut aussi 320. Aucun arrêt n'est perdu ni compté deux fois.

**Étape 4, la lecture.** L'usinage passe de 140 à 100 minutes. Le formage passe de 15 à 65. Le total bouge peu : 155 minutes en mars, 165 en avril. Seul le détail par atelier montre où agir.

```python run
from collections import defaultdict

MACHINES = {1: "Usinage", 2: "Usinage", 3: "Formage"}
STOPS = [("2026-03-02", 1, 30), ("2026-03-10", 2, 90),
         ("2026-03-17", 3, 15), ("2026-03-24", 1, 20),
         ("2026-04-03", 2, 40), ("2026-04-09", 3, 45),
         ("2026-04-14", 1, 60), ("2026-04-21", 3, 20)]


def total_by(*axes):
    """Add the minutes along the chosen axes."""
    totals = defaultdict(int)
    for day, machine, minutes in STOPS:
        labels = {"mois": day[:7], "atelier": MACHINES[machine]}
        totals[tuple(labels[axis] for axis in axes)] += minutes
    return dict(sorted(totals.items()))


for axes in (("mois", "atelier"), ("mois",), ()):
    for key, minutes in total_by(*axes).items():
        print(*(key or ("total",)), ":", minutes, "min")
```

# Pièges classiques

> **Piège classique** : lancer les bilans sur la base de travail. **Copie fautive :** « La donnée y est déjà, pourquoi copier ? » **Diagnostic :** un bilan lit des millions de lignes et ralentit tout le monde. **Correction :** une réplique pour commencer, puis un entrepôt.

> **Piège n°2** : mélanger deux grains. **Copie fautive :** « J'ajoute les frais de port de la commande sur chaque ligne. » **Diagnostic :** une commande de quatre lignes compte quatre fois les frais. **Correction :** une table de faits par grain.

> **Piège n°3** : faire la moyenne de moyennes. **Copie fautive :** « 6 % en moyenne pour la ligne A, puisqu'elle a 2 % et 10 %. » **Diagnostic :** les deux lots n'ont pas la même taille. **Correction :** additionner, puis diviser.

> **Piège n°4** : écraser l'histoire. **Copie fautive :** « La machine a changé d'atelier, je corrige sa ligne. » **Diagnostic :** tous les anciens arrêts changent d'atelier aussi. **Correction :** une nouvelle ligne, avec des dates de validité.

> **Piège n°5** : laisser chaque service définir ses mots. **Copie fautive :** « Un arrêt commence à 5 minutes chez nous, à 1 minute chez eux. » **Diagnostic :** deux bilans justes se contredisent. **Correction :** une définition écrite, partagée et datée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fait ou dimension ?

**Difficulté : 1/5**

**Énoncé.** Une boutique veut analyser ses ventes. Classez : quantité vendue, ville du magasin, montant payé, jour de la semaine, marque du produit, remise en euros. Puis écrivez le grain.

**Solution**

- **Faits :** quantité vendue, montant payé, remise en euros.
- **Dimensions :** ville du magasin, jour de la semaine, marque du produit.
- **Grain :** « une ligne = un produit, sur un ticket de caisse ».

**Un contrôle.** On dit « par ville », « par jour », « par marque » : ce sont des axes. « Par remise en euros » sonne faux : c'est une mesure.

## Exercice 2 — Interroger l'étoile

**Difficulté : 2/5**

**Énoncé.** Avec les tables du cours, écrivez la requête : « le coût des arrêts par famille de cause, pour l'atelier Usinage, en 2026, du plus cher au moins cher ».

**Solution**

```sql
SELECT c.famille, sum(a.cout_eur) AS cout
FROM fait_arret AS a
JOIN dim_cause   AS c ON c.cause_id = a.cause_id
JOIN dim_machine AS m ON m.machine_id = a.machine_id
JOIN dim_date    AS d ON d.date_id = a.date_id
WHERE m.atelier = 'Usinage' AND d.annee = 2026
GROUP BY c.famille
ORDER BY cout DESC;
```

**La méthode.** « Combien » donne le `sum`. « Par » donne le `GROUP BY`. « Pour » donne le `WHERE`. « Du plus cher » donne le `ORDER BY`.

## Exercice 3 — Le chiffre d'affaires trop beau

**Difficulté : 3/5**

**Énoncé.** Une commande de 100 € contient quatre lignes de 25 €. Le port coûte 10 €. La table de faits a une ligne par produit commandé, et la colonne `port` contient 10 sur chaque ligne.

1. Que donne `sum(port)` pour cette commande ?
2. Donnez deux corrections.
3. Quel contrôle automatique aurait révélé l'erreur ?

**Solution**

1. **Quarante euros**, au lieu de 10.
2. **Une seconde table de faits**, avec une ligne par commande, pour le port. **Ou répartir le port** : 2,50 € par ligne, au prorata du montant. La somme redonne 10 €.
3. **Comparer les totaux** de l'entrepôt et de la base de travail après chaque chargement. Un écart bloque la publication du bilan.

## Exercice 4 — La machine qui déménage

**Difficulté : 3/5**

**Énoncé.** La machine 2 passe de l'atelier Usinage à l'atelier Prototype le 1er avril 2026.

1. On remplace « Usinage » par « Prototype » dans sa ligne. Que devient le bilan de mars de l'exemple travaillé ?
2. Proposez deux lignes de dimension qui gardent l'histoire.
3. Quelle clé la table de faits doit-elle utiliser ?
4. Dans quel cas vaut-il mieux remplacer simplement ?

**Solution**

1. **Il change après coup.** L'usinage tombe de 140 à 50 minutes, et Prototype apparaît avec 90 minutes, avant même d'exister.
2. **Une ligne par période :**

| `machine_cle` | `machine_id` | `atelier` | `valable_du` | `valable_au` |
|---|---|---|---|---|
| 21 | 2 | Usinage | 2020-01-01 | 2026-04-01 |
| 22 | 2 | Prototype | 2026-04-01 | (vide) |

3. **La clé `machine_cle`.** L'arrêt du 10 mars pointe vers la ligne 21, celui du 3 avril vers la ligne 22. Chaque arrêt garde l'atelier de son jour.
4. **Pour corriger une faute de frappe.** Le nom mal écrit n'a jamais été vrai, donc on n'en garde pas l'histoire.

La date de fin est exclue : la période va jusqu'au 1er avril, non compris. Ainsi, aucun jour n'appartient à deux lignes.

## Exercice 5 — Seize gigaoctets, ou un demi ?

**Difficulté : 4/5**

**Énoncé.** Une table compte 100 millions de lignes et 20 colonnes de 8 octets. Un bilan utilise 3 colonnes. Compressées, elles prennent 5 fois moins de place. Le disque lit 2 Go par seconde.

1. Quel volume lit-on avec un rangement en lignes ? En combien de temps ?
2. Même question en colonnes, sans puis avec compression.
3. Une page affiche une ligne entière par son numéro. Quel rangement est meilleur ?

**Solution**

:::: calcul Volumes et durées
- [3] La table entière occupe $V = n\,C\,s$.
- [2] $V = 10^8 \times 20 \times 8 = 1{,}6 \times 10^{10}$ octets, soit 16 Go, lus en 8 s.
- [2] Trois colonnes sur vingt : $16 \times 3/20 = 2{,}4$ Go, lus en 1,2 s.
- [4] Avec la compression, le facteur vaut $\dfrac{k}{C\,\tau} = \dfrac{3}{20 \times 5} = 0{,}03$.
- [1] On lit alors :

  $$V' = 0{,}03 \times 16 = 0{,}48 \text{ Go}$$

::::

La lecture dure 0,24 s, soit 33 fois moins.

![Volume lu : 16 Go en lignes, 2,4 Go avec trois colonnes, 0,48 Go avec trois colonnes compressées](img/ent-ex-volume.svg)

**Sur le graphe.**

- **Barre rouge.** Tout est lu pour trois colonnes utiles.
- **Barre orange.** On évite les 17 autres colonnes.
- **Barre verte.** La compression s'ajoute.
- **Interprétation.** Les deux effets se multiplient.

3. **Le rangement en lignes.** Une seule lecture ramène les 20 valeurs. En colonnes, il faut visiter 20 endroits.

## Exercice 6 — Le chargement lancé deux fois

**Difficulté : 4/5**

**Énoncé.** Le chargement de la nuit ajoute les arrêts du jour par un simple `INSERT`. Il échoue à mi-chemin, et on le relance.

1. Que contient l'entrepôt ?
2. Comment le modifier ?
3. Un technicien corrige aujourd'hui un arrêt d'il y a trois jours. Le bilan le verra-t-il ?
4. Quels trois contrôles ajoutez-vous à la fin du chargement ?

**Solution**

1. **Des doublons.** Les lignes chargées avant l'échec existent deux fois.
2. **Effacer puis charger la journée, dans une transaction.** Relancer donne alors le même résultat.
3. **Non**, si l'on ne recharge que la veille. On recharge par exemple les sept derniers jours. Une autre solution consiste à charger tout ce qui a été modifié depuis le dernier passage.
4. **Trois contrôles simples :** le nombre de lignes, le total des minutes comparé à la source, et l'absence de machine inconnue.

```python run
def load_by_adding(warehouse, day, rows):
    return warehouse + [(day, minutes) for minutes in rows]


def load_by_replacing(warehouse, day, rows):
    """Remove the day, then write it again."""
    kept = [line for line in warehouse if line[0] != day]
    return kept + [(day, minutes) for minutes in rows]


SOURCE = [30, 90, 15]
for load in (load_by_adding, load_by_replacing):
    warehouse = [("lundi", 20)]
    for _ in range(2):                      # the same load, run twice
        warehouse = load(warehouse, "mardi", SOURCE)
    total = sum(minutes for day, minutes in warehouse if day == "mardi")
    verdict = "correct" if total == sum(SOURCE) else "faux"
    print(load.__name__, ":", total, "min,", verdict)
```

## Exercice 7 — Gagner partout et perdre au total (exercice pivot : moyenne pondérée)

**Difficulté : 5/5**

**Énoncé.** Deux lignes fabriquent les mêmes pièces.

| Ligne | Pièce simple | Pièce complexe |
|---|---|---|
| A | 2 rebuts sur 100 | 90 rebuts sur 900 |
| B | 27 rebuts sur 900 | 12 rebuts sur 100 |

**Rappel.** Le cours [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) définit la moyenne pondérée : chaque valeur compte selon son effectif.

1. Calculez le taux de rebut de chaque ligne, par pièce, puis au total.
2. Démontrez que le taux total est la moyenne des taux, pondérée par les quantités.
3. Quelle ligne est la meilleure ? Expliquez.
4. Que donne la moyenne simple des deux taux ? Que faut-il ranger dans l'entrepôt ?

**Solution**

1. **Par pièce, A est meilleure :** 2 % contre 3 %, puis 10 % contre 12 %. **Au total, B semble meilleure :** A a 92 rebuts sur 1 000, soit 9,2 %, et B 39 sur 1 000, soit 3,9 %.

::: demonstration

**Données.** Pour chaque pièce $i$, une quantité fabriquée $n_i > 0$ et un taux de rebut $t_i$. Le nombre de rebuts vaut $r_i = t_i\,n_i$. La quantité totale est $n = n_1 + n_2$.

**On cherche.** Le taux total $T$, en fonction des $t_i$.

**Raisonnement.** Démonstration directe : on divise le total des rebuts par le total des pièces.

:::: calcul Retrouver les poids
- [3] Par définition, $T = \dfrac{r_1 + r_2}{n}$.
- [4] On remplace les rebuts : $T = \dfrac{t_1\,n_1 + t_2\,n_2}{n}$.
- [4] On sépare la fraction en deux parts.
- [1] Chaque taux reçoit pour poids sa part de la production :

  $$T = \frac{n_1}{n}\,t_1 + \frac{n_2}{n}\,t_2$$

::::

**Conclusion.** Le taux total est la moyenne des taux, pondérée par les parts $n_i/n$ (sans unité).

:::

2. **Avec les nombres.** Pour A : $0{,}1 \times 2 + 0{,}9 \times 10 = 9{,}2$ %. Pour B : $0{,}9 \times 3 + 0{,}1 \times 12 = 3{,}9$ %.

3. **A est meilleure, à pièce égale.** Elle reçoit 90 % de pièces complexes, qui ratent plus souvent. Son total reflète ce qu'on lui confie, et non sa qualité. Ce renversement s'appelle le **paradoxe de Simpson**.

![Taux de rebut : A à 2 et 10 pour cent, B à 3 et 12 pour cent ; au total, A à 9,2 et B à 3,9 pour cent](img/ent-ex-rebuts.svg)

**Sur le graphe.**

- **Deux premiers groupes.** La barre bleue est plus basse : A gagne.
- **Dernier groupe.** L'ordre s'inverse.
- **Interprétation.** Avant de comparer deux totaux, on vérifie qu'ils mélangent les mêmes choses.

4. **La moyenne simple donne 6 % pour A et 7,5 % pour B.** Ces nombres ne décrivent aucune production réelle. On range les pièces fabriquées et les rebuts, puis on divise après l'addition :

```sql
SELECT ligne, 100.0 * sum(rebuts) / sum(fabriquees) AS taux
FROM production
GROUP BY ligne;
```

Pour comparer à pièce égale, on applique les deux séries de taux à la **même** répartition, par exemple moitié-moitié. On retrouve alors 6 % et 7,5 %, mais cette fois avec un sens précis.

```python run
PRODUCTION = {
    "A": {"simple": (100, 2), "complexe": (900, 90)},
    "B": {"simple": (900, 27), "complexe": (100, 12)},
}


def shown(value):
    return f"{value:.1f} %".replace(".", ",")


for line, parts in PRODUCTION.items():
    made = sum(count for count, _ in parts.values())
    scrapped = sum(scrap for _, scrap in parts.values())
    rates = {part: 100 * scrap / count
             for part, (count, scrap) in parts.items()}
    weighted = sum(parts[part][0] / made * rate
                   for part, rate in rates.items())
    print("ligne", line, {part: shown(rate)
                          for part, rate in rates.items()})
    print("  total :", shown(100 * scrapped / made),
          "| pondérée :", shown(weighted),
          "| simple :", shown(sum(rates.values()) / len(rates)))
```

**Ce que cela représente.**

- **Données.** Des quantités $n_i$ et des taux $t_i$ par pièce.
- **Méthode.** On calcule $T = (n_1/n)\,t_1 + (n_2/n)\,t_2$.
- **Résultat.** $T_A = 9{,}2$ % et $T_B = 3{,}9$ %, alors que A est meilleure sur chaque pièce.
- **Interprétation.** Un bilan doit permettre d'ouvrir le total et de voir ce qu'il contient.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi séparer la base de travail et l'entrepôt ?
2. Qu'est-ce que le grain d'une table de faits ?
3. Pourquoi une base en colonnes lit-elle moins pour un bilan ?
4. Comment rendre un chargement sans danger si on le relance ?
5. Vous cherchez une seule facture par son numéro dans une base de travail. Quel outil utilisez-vous, et quel cours l'explique ?

**Solution**

1. **Un bilan lit beaucoup et ralentirait le travail du jour.** À revoir : [Deux métiers, deux bases](#deux-metiers-deux-bases).
2. **Ce que représente une ligne.** À revoir : [Dire le grain en une phrase](#dire-le-grain-en-une-phrase).
3. **Elle lit seulement les colonnes utiles, compressées.** À revoir : [Ranger par colonnes](#ranger-par-colonnes).
4. **Remplacer la journée entière dans une transaction.** À revoir : [Charger, puis recharger sans crainte](#charger-puis-recharger-sans-crainte).
5. **Un index.** Le rangement en colonnes n'aide pas à trouver une seule ligne. À revoir : [index et requêtes rapides](index-requetes-rapides.md).

## L'essentiel

- La base de travail sert le jour, l'entrepôt sert les bilans.
- Un fait dit combien, une dimension dit par quoi.
- On écrit le grain avant de créer la table.
- On range des quantités, jamais un taux seul.
- L'histoire se garde avec des dates de validité.
- Un chargement relancé doit donner le même résultat.
- Deux formules pour les bilans :
  - $\boldsymbol{V' = \dfrac{k}{C\,\tau}\,V}$ pour le volume lu
  - $\boldsymbol{T = \dfrac{n_1}{n}\,t_1 + \dfrac{n_2}{n}\,t_2}$ pour un taux total
- Image mentale : la cuisine et le livre de comptes. On cuisine dans l'une, on fait les bilans dans l'autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Faire un bilan sans gêner | entrepôt, ou réplique | Deux métiers, deux bases |
| Organiser les données d'un bilan | faits au centre, dimensions autour | Combien ? Et par quoi ? |
| Éviter un double compte | un seul grain par table | Exercice 3 |
| Garder l'histoire | une ligne par période | Exercice 4 |
| Lire peu de colonnes très vite | rangement en colonnes | Ranger par colonnes |
| Recharger une journée | effacer et charger dans une transaction | Charger, puis recharger |
| Garder des fichiers bruts | lac de données, avec un catalogue | Le lac |
| Calculer un taux global | additionner, puis diviser | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Kimball Group : les techniques de modélisation en étoile](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/) : grain, faits, dimensions et histoire.
- [Michael Stonebraker et ses coauteurs, *C-Store: A Column-oriented DBMS*, MIT, 2005](https://people.csail.mit.edu/tdanford/6830papers/stonebraker-cstore.pdf) : lire seulement les colonnes utiles.
- [Apache Parquet : présentation du format](https://parquet.apache.org/docs/overview/)
- [Apache Iceberg : documentation](https://iceberg.apache.org/docs/latest/) : tables, versions et transactions sur des fichiers.
- [DuckDB : interroger des fichiers Parquet](https://duckdb.org/docs/stable/data/parquet/overview)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Documentation de PostgreSQL : regrouper sur plusieurs axes](https://www.postgresql.org/docs/current/queries-table-expressions.html) : `GROUPING SETS`, `CUBE` et `ROLLUP`.
- [Vidéos : schéma en étoile et entrepôt de données (YouTube)](https://www.youtube.com/results?search_query=entrepot+de+donnees+schema+en+etoile+cours)
