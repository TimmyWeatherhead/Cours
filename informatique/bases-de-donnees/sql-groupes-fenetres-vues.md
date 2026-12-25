---
id: Timmy-INF-BDD-GFEN-001
titre: SQL, regrouper, comparer et réutiliser une requête
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, base de données, SQL, agrégat, regroupement, sous-requête, fonction de fenêtre, vue]
metiers: [Bases de données, Maintenance]
ordre: 3
resume: Quelle machine s'arrête le plus ? Quelle part du temps perdu vient des casses ? La semaine s'améliore-t-elle ? Une liste d'arrêts contient déjà les réponses. Ce cours apprend à regrouper des lignes, à comparer chacune à l'ensemble, à suivre un total jour après jour, et à garder une bonne requête sous un nom.
---

> **Fil rouge Bases de données** · **Vient de** : [jointures en langage de requêtes](jointures-sql.md) · **Sert à** : [normaliser une base](normaliser-une-base.md), [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 1 ; « AC14.01 : Mettre à jour et interroger une base de données relationnelle (en requêtes directes ou à travers une application) » ; ressource R2.06 « Exploitation d'une base de données » (semestre 2), « SQL avancé (Structured Query Language) »

**À la fin de ce cours, vous saurez :**

- filtrer des lignes ou des groupes, au bon moment (exercice 1) ;
- comparer chaque ligne à une moyenne (exercices 2 et 4) ;
- calculer une part et un cumul (exercice 3) ;
- garder la première ligne de chaque groupe (exercice 5) ;
- lisser une série, et choisir la méthode la moins coûteuse (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Le langage SQL](#le-langage-sql), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une liste d'arrêts, beaucoup de questions

Un atelier note chaque arrêt de machine dans la table `arret`. Voici la semaine du 2 mars 2026 :

| id | jour | machine | cause | duree_min |
|---|---|---|---|---|
| 1 | lun. 2 | Tour | casse | 30 |
| 2 | lun. 2 | Tour | réglage | 20 |
| 3 | mar. 3 | Fraiseuse | casse | 90 |
| 4 | mar. 3 | Tour | réglage | 10 |
| 5 | mer. 4 | Presse | capteur | 15 |
| 6 | mer. 4 | Fraiseuse | réglage | 30 |
| 7 | jeu. 5 | Tour | casse | 60 |
| 8 | jeu. 5 | Presse | capteur | 25 |
| 9 | ven. 6 | Fraiseuse | casse | 40 |
| 10 | ven. 6 | Presse | réglage | 20 |

Dix lignes se lisent d'un coup d'œil. Avec dix mille, on pose des questions à la base. Elles sont de trois sortes :

- **Résumer.** Combien de minutes par machine ?
- **Comparer.** Quels arrêts durent plus que la moyenne ?
- **Suivre.** Où en est le total, jour après jour ?

Chaque sorte a son outil : le regroupement, la sous-requête et la fonction de fenêtre.

::: facile
Une liste contient 10 arrêts.
On veut un total par machine.
On range les lignes en petits tas.
Puis on additionne dans chaque tas.
:::

## Regrouper, c'est faire des tas

`GROUP BY machine` range les lignes par machine, puis résume chaque tas en **une seule** ligne. Le résultat a autant de lignes qu'il y a de machines différentes.

![Dix arrêts rangés en trois groupes : Tour 120 minutes, Fraiseuse 160 minutes, Presse 60 minutes ; la Presse est écartée par le filtre supérieur à 100](img/grp-etapes.svg)

**Sur le schéma.**

- **À gauche.** Les dix lignes, une couleur par machine.
- **Au milieu.** Trois groupes, avec leur compte et leur total.
- **À droite.** Un filtre sur les groupes : seuls ceux qui dépassent 100 minutes restent.
- **Interprétation.** Après le regroupement, les arrêts un par un ont disparu. On ne peut plus demander leur jour.

::: facile
Au départ : 10 lignes.
Après le regroupement : 3 lignes, 1 par machine.
Le détail des arrêts a disparu du résultat.
:::

## Une fenêtre garde le détail

Parfois, on veut le total **et** le détail. Une **fonction de fenêtre** calcule sur plusieurs lignes, mais laisse chaque ligne à sa place. On regarde l'ensemble par une fenêtre, sans rien fusionner.

![Minutes d'arrêt par jour en barres : 50, 100, 45, 85, 60 ; courbe du total cumulé : 50, 150, 195, 280, 340](img/grp-fenetre.svg)

**Sur le graphe.**

- **Barres bleues.** Le total de chaque jour.
- **Courbe orange.** Le cumul depuis lundi.
- **Interprétation.** Les cinq jours restent visibles. Chacun reçoit une valeur de plus, calculée avec les jours d'avant.

::: facile
Le regroupement fait 1 ligne avec plusieurs.
La fenêtre garde toutes les lignes.
Elle ajoute une colonne à côté.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| agrégat | calcul qui résume plusieurs lignes | `SUM(duree_min)` |
| groupe | lignes qui ont la même valeur | les 4 arrêts du tour |
| sous-requête | requête écrite dans une autre | la moyenne générale |
| expression de table (CTE, *Common Table Expression*) | sous-requête à laquelle on donne un nom, avec `WITH` | `par_machine` |
| fonction de fenêtre | calcul sur des lignes voisines, sans les fusionner | cumul, rang |
| vue | requête enregistrée sous un nom | `bilan_machine` |

::: facile
Agrégat : 1 nombre pour résumer un tas.
Fenêtre : 1 nombre de plus sur chaque ligne.
Vue : une question que l'on garde sous un nom.
:::

# Le langage SQL

## Regrouper et filtrer

```sql
SELECT machine, COUNT(*) AS nb, SUM(duree_min) AS total
FROM arret
WHERE cause <> 'capteur'
GROUP BY machine
HAVING SUM(duree_min) > 100;
```

La base lit les morceaux dans cet ordre, qui n'est pas celui de l'écriture :

1. `FROM` prend la table.
2. `WHERE` écarte des **lignes**.
3. `GROUP BY` forme les groupes.
4. `HAVING` écarte des **groupes**.
5. `SELECT` calcule les colonnes demandées.
6. `ORDER BY` range le résultat.

Cet ordre explique presque toutes les erreurs. `WHERE` ne connaît pas encore les totaux. `HAVING` ne voit plus les lignes.

Une règle suit : chaque colonne du `SELECT` est soit dans `GROUP BY`, soit dans un agrégat. Demander `jour` ici n'aurait pas de sens, car un groupe a plusieurs jours.

## Comparer avec une sous-requête

Une **sous-requête** s'écrit entre parenthèses. Ici, elle rend un seul nombre, la moyenne :

```sql
SELECT machine, jour, duree_min
FROM arret
WHERE duree_min > (SELECT AVG(duree_min) FROM arret);
```

La moyenne vaut $340 / 10 = 34$ minutes. Trois arrêts la dépassent : 90, 60 et 40.

Quand les parenthèses s'empilent, on ne lit plus rien. `WITH` permet de nommer chaque étape, puis de l'utiliser comme une table :

```sql
WITH par_jour AS (
    SELECT jour, SUM(duree_min) AS total
    FROM arret
    GROUP BY jour
)
SELECT AVG(total) AS moyenne_par_jour
FROM par_jour;
```

La réponse est $340 / 5 = 68$ minutes par jour.

## Regarder par une fenêtre

Une fonction de fenêtre se reconnaît au mot `OVER`. Les parenthèses qui suivent décrivent la fenêtre :

| Écriture | Ce que la fenêtre contient |
|---|---|
| `SUM(x) OVER ()` | toutes les lignes |
| `SUM(x) OVER (PARTITION BY machine)` | les lignes de la même machine |
| `SUM(x) OVER (ORDER BY jour ROWS UNBOUNDED PRECEDING)` | la ligne et toutes celles d'avant |
| `AVG(x) OVER (ORDER BY jour ROWS 2 PRECEDING)` | la ligne et les deux d'avant |
| `RANK() OVER (ORDER BY x DESC)` | le rang de la ligne |

Le cumul de la semaine s'écrit :

```sql
WITH par_jour AS (
    SELECT jour, SUM(duree_min) AS total
    FROM arret
    GROUP BY jour
)
SELECT jour, total,
       SUM(total) OVER (ORDER BY jour ROWS UNBOUNDED PRECEDING) AS cumul
FROM par_jour
ORDER BY jour;
```

Les fenêtres se calculent **après** `WHERE`, `GROUP BY` et `HAVING`. On ne peut donc pas les filtrer dans la même requête : on passe par `WITH`.

## Garder une requête : la vue

Une **vue** enregistre une requête sous un nom. On l'interroge ensuite comme une table :

```sql
CREATE VIEW bilan_machine AS
SELECT machine, COUNT(*) AS nb, SUM(duree_min) AS total
FROM arret
GROUP BY machine;

SELECT machine FROM bilan_machine WHERE total > 100;
```

Une vue ne range aucune donnée. Elle relance la requête à chaque lecture, donc elle est toujours à jour.

PostgreSQL propose aussi la **vue matérialisée**, qui garde le résultat. Elle se lit plus vite, mais elle vieillit : il faut lancer `REFRESH MATERIALIZED VIEW` pour la mettre à jour.

## Moyenne des groupes et moyenne générale

Un groupe $i$ contient $n_i$ lignes, de moyenne $m_i$. La moyenne générale $m$ de toutes les lignes n'est pas la moyenne des $m_i$. Il faut tenir compte de la taille des groupes :

$$m = \frac{n_1\,m_1 + n_2\,m_2 + \dots + n_k\,m_k}{n_1 + n_2 + \dots + n_k}$$

Les machines ont pour moyennes 30, 53,3 et 20 minutes. Leur moyenne simple donne 34,4 minutes, alors que la vraie moyenne vaut 34.

::: demonstration La moyenne générale à partir des groupes

**Données.** Des lignes réparties en $k$ groupes. Le groupe $i$ a $n_i$ lignes, de somme $S_i$ et de moyenne $m_i$. Chaque ligne est dans un seul groupe.

**On cherche.** La moyenne $m$ de toutes les lignes.

**Raisonnement.** Démonstration directe : on retrouve les sommes à partir des moyennes.

:::: calcul Repasser par les sommes
- [3] La moyenne d'un groupe est sa somme divisée par son effectif : $m_i = S_i / n_i$.
- [4] On en tire la somme de chaque groupe : $S_i = n_i\,m_i$.
- [4] Chaque ligne compte une fois, donc la somme totale est $S = S_1 + \dots + S_k$ et l'effectif total $n = n_1 + \dots + n_k$.
- [1] La moyenne générale est leur quotient :

  $$m = \frac{S}{n} = \frac{n_1\,m_1 + \dots + n_k\,m_k}{n_1 + \dots + n_k}$$

::::

**Conclusion.** La moyenne générale est la moyenne des groupes pondérée par leur effectif, dans la même unité que les valeurs, ici la minute.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, théorème 19.4.6, page 873](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf), le même résultat écrit avec des probabilités.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Concevoir une base<br/>(BAC+1)"] --> B["Jointures SQL<br/>(BAC+1)"]
    B --> C["Regrouper et comparer<br/>(BAC+1)"]
    C --> D["Normaliser une base<br/>(BAC+2)"]
```

Les [jointures](jointures-sql.md) réunissent les bonnes lignes. Ce cours les résume. Le même tableau d'arrêts sert ensuite à la [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md), pour décider quelle machine surveiller.

# Exemple travaillé

**Quelle machine fait perdre le plus de temps, et quelle part du total représente-t-elle ?**

**Étape 1, un total par machine.** Le regroupement donne trois lignes : Tour 120 minutes, Fraiseuse 160, Presse 60.

**Étape 2, la part.** Il faut diviser chaque total par le total général. Une fenêtre vide `OVER ()` le donne sur chaque ligne :

```sql
WITH par_machine AS (
    SELECT machine, COUNT(*) AS nb, SUM(duree_min) AS total
    FROM arret
    GROUP BY machine
)
SELECT machine, nb, total,
       ROUND(100.0 * total / SUM(total) OVER (), 1) AS part
FROM par_machine
ORDER BY total DESC;
```

On écrit `100.0` et non `100`. Sinon, la division de deux entiers supprime les décimales dans PostgreSQL et SQLite.

**Étape 3, le calcul à la main.** Notons $t$ le total d'une machine et $T$ le total général. Pour la fraiseuse :

$$p = \frac{100\,t}{T} = \frac{100 \times 160}{340} \approx 47{,}1\ \%$$

| machine | nb | total | part |
|---|---|---|---|
| Fraiseuse | 3 | 160 | 47,1 |
| Tour | 4 | 120 | 35,3 |
| Presse | 3 | 60 | 17,6 |

**Étape 4, la vérification.** Les effectifs donnent $3 + 4 + 3 = 10$ arrêts. Les parts donnent $47{,}1 + 35{,}3 + 17{,}6 = 100$ %.

**Ce que l'on conclut.** Le tour s'arrête plus souvent, mais la fraiseuse coûte plus de temps. Le classement dépend de la question : le nombre d'arrêts, ou leur durée.

Le programme suivant fait à la main le regroupement et la fenêtre :

```python run
STOPS = [("Tour", "casse", 30), ("Tour", "réglage", 20),
         ("Fraiseuse", "casse", 90), ("Tour", "réglage", 10),
         ("Presse", "capteur", 15), ("Fraiseuse", "réglage", 30),
         ("Tour", "casse", 60), ("Presse", "capteur", 25),
         ("Fraiseuse", "casse", 40), ("Presse", "réglage", 20)]


def french(value):
    return f"{value:.1f}".replace(".", ",")


# GROUP BY machine: one list of durations per machine
groups = {}
for machine, _cause, minutes in STOPS:
    groups.setdefault(machine, []).append(minutes)

# SUM(total) OVER (): the same grand total beside every row
grand_total = sum(sum(durations) for durations in groups.values())
ranking = sorted(groups.items(), key=lambda item: -sum(item[1]))
for machine, durations in ranking:
    total = sum(durations)
    share = french(100 * total / grand_total)
    print(f"{machine} : {len(durations)} arrêts, {total} min, {share} %")

means = [sum(d) / len(d) for d in groups.values()]
print("moyenne des trois moyennes :", french(sum(means) / len(means)))
print("vraie moyenne :", french(grand_total / len(STOPS)))
```

# Pièges classiques

> **Piège classique** : mettre un total dans `WHERE`. **Copie fautive :** « `WHERE SUM(duree_min) > 100`. » **Diagnostic :** `WHERE` agit avant le regroupement, aucun total n'existe encore. **Correction :** `HAVING SUM(duree_min) > 100`.

> **Piège n°2** : faire la moyenne des moyennes. **Copie fautive :** « Les machines ont 30, 53,3 et 20 minutes de moyenne, donc l'atelier est à 34,4. » **Diagnostic :** le tour a plus d'arrêts que les autres. **Correction :** repartir des lignes, ou pondérer par l'effectif.

> **Piège n°3** : filtrer avant de calculer une part. **Copie fautive :** « J'ajoute `WHERE total > 100` : la fraiseuse passe à 57,1 %. » **Diagnostic :** la fenêtre ne voit plus la presse, le total tombe à 280. **Correction :** calculer la part dans un premier `WITH`, filtrer ensuite.

> **Piège n°4** : oublier `ROWS` dans un cumul. **Copie fautive :** « `SUM(x) OVER (ORDER BY jour)` avance ligne par ligne. » **Diagnostic :** sans `ROWS`, toutes les lignes du même jour reçoivent ensemble le même cumul. **Correction :** écrire `ROWS UNBOUNDED PRECEDING`, avec un tri sans égalité.

> **Piège n°5** : prendre une vue pour une copie. **Copie fautive :** « J'ai une vue, je peux vider la table. » **Diagnostic :** la vue relit la table à chaque fois. **Correction :** pour garder un résultat, créer une table ou une vue matérialisée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Avant ou après les groupes ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque demande, dites s'il faut `WHERE` ou `HAVING`, puis donnez la réponse.

1. Le total par machine, sans compter les réglages.
2. Les machines qui ont eu au moins quatre arrêts.
3. Les machines dont le total des casses dépasse 100 minutes.

**Solution**

1. **`WHERE cause <> 'réglage'`.** On écarte des lignes. Reste : Tour 90, Fraiseuse 130, Presse 40.
2. **`HAVING COUNT(*) >= 4`.** On écarte des groupes. Reste : le tour.
3. **Les deux.** `WHERE cause = 'casse'`, puis `HAVING SUM(duree_min) > 100`. Le tour a 90 minutes de casse, la fraiseuse 130 : seule la fraiseuse reste.

## Exercice 2 — Plus long que d'habitude

**Difficulté : 2/5**

**Énoncé.** On cherche les arrêts plus longs que la moyenne **de leur propre machine**.

1. Quelles sont les trois moyennes ?
2. Écrivez la requête avec une fenêtre.
3. Quels arrêts obtient-on ?

**Solution**

1. **Tour 30, Fraiseuse 53,3 et Presse 20 minutes**, car $120 / 4 = 30$, $160 / 3 \approx 53{,}3$ et $60 / 3 = 20$.
2. **Une fenêtre par machine, puis un filtre :**

```sql
WITH compare AS (
    SELECT id, machine, duree_min,
           AVG(duree_min) OVER (PARTITION BY machine) AS moyenne
    FROM arret
)
SELECT id, machine, duree_min
FROM compare
WHERE duree_min > moyenne;
```

3. **Trois arrêts :** le n° 3 (fraiseuse, 90), le n° 7 (tour, 60) et le n° 8 (presse, 25). L'arrêt n° 1 dure exactement 30 minutes : il n'est pas **plus** long que la moyenne.

**À remarquer.** L'arrêt n° 9 dure 40 minutes. Il dépasse la moyenne générale, mais pas celle de la fraiseuse.

## Exercice 3 — Les causes qui comptent

**Difficulté : 2/5**

**Énoncé.** Le chef d'atelier veut savoir par quelle cause commencer.

1. Calculez le total par cause, puis sa part.
2. Écrivez la requête qui ajoute le cumul, de la plus grande cause à la plus petite.
3. Combien de causes faut-il traiter pour couvrir 80 % du temps perdu ?

**Solution**

1. **Casse 220, réglage 80, capteur 40 minutes.** Les parts sont 64,7 %, 23,5 % et 11,8 %.
2. **Un regroupement, puis une fenêtre triée :**

```sql
WITH par_cause AS (
    SELECT cause, SUM(duree_min) AS total
    FROM arret
    GROUP BY cause
)
SELECT cause, total,
       SUM(total) OVER (ORDER BY total DESC, cause
                        ROWS UNBOUNDED PRECEDING) AS cumul
FROM par_cause
ORDER BY total DESC, cause;
```

![Causes en barres : casse 220, réglage 80, capteur 40 ; cumul 220, 300, 340](img/grp-ex-pareto.svg)

**Sur le graphe.**

- **Barres.** Les causes, de la plus lourde à la plus légère.
- **Courbe.** Le temps couvert si l'on traite les causes dans cet ordre.
- **Interprétation.** Le cumul atteint $300 / 340 \approx 88{,}2$ % à la deuxième cause.

3. **Deux.** La casse seule couvre 64,7 %, ce qui ne suffit pas.

## Exercice 4 — Les notes de deux classes

**Difficulté : 3/5**

**Énoncé.** La classe A a 30 élèves et 12 de moyenne. La classe B a 10 élèves et 16 de moyenne. Une requête rend `AVG(moyenne)` sur les deux classes.

1. Quel nombre rend-elle ? Quelle est la vraie moyenne des 40 élèves ?
2. Corrigez la requête, avec la table `classe(nom, effectif, moyenne)`.
3. Dans quel cas les deux nombres sont-ils égaux ?

**Solution**

:::: calcul Moyenne des quarante élèves
- [2] La requête rend $(12 + 16) / 2 = 14$.
- [3] La vraie moyenne pondère par l'effectif : $m = \dfrac{n_A\,m_A + n_B\,m_B}{n_A + n_B}$.
- [4] On remplace : $m = \dfrac{30 \times 12 + 10 \times 16}{30 + 10} = \dfrac{520}{40}$.
- [1] Donc :

  $$m = 13$$

::::

La requête corrigée :

```sql
SELECT SUM(effectif * moyenne) * 1.0 / SUM(effectif) AS vraie_moyenne
FROM classe;
```

**L'égalité.** Les deux nombres sont égaux si les classes ont le même effectif, ou la même moyenne.

## Exercice 5 — Le pire arrêt de chaque machine

**Difficulté : 3/5**

**Énoncé.** On veut, pour chaque machine, son arrêt le plus long **avec sa cause et son jour**.

1. Pourquoi `SELECT machine, MAX(duree_min), cause … GROUP BY machine` ne convient-il pas ?
2. Écrivez la requête avec un rang par machine.
3. Le tour a finalement deux arrêts de 60 minutes. Que rendent `ROW_NUMBER` et `RANK` ?

**Solution**

1. **La colonne `cause` n'est ni regroupée ni résumée.** PostgreSQL refuse la requête. SQLite accepte cette écriture avec `MAX`, mais elle ne marche pas ailleurs.
2. **On numérote les arrêts dans chaque machine, du plus long au plus court :**

```sql
WITH classement AS (
    SELECT machine, jour, cause, duree_min,
           ROW_NUMBER() OVER (PARTITION BY machine
                              ORDER BY duree_min DESC, id) AS rang
    FROM arret
)
SELECT machine, jour, cause, duree_min
FROM classement
WHERE rang = 1
ORDER BY duree_min DESC;
```

Le résultat : Fraiseuse 90 (casse, mardi), Tour 60 (casse, jeudi), Presse 25 (capteur, jeudi).

3. **`ROW_NUMBER` rend une seule des deux lignes**, celle du plus petit `id`. **`RANK`, avec un tri sur la durée seule, rend les deux** : elles ont toutes les deux le rang 1. On choisit selon la question : « un exemple » ou « tous les ex æquo ».

## Exercice 6 — Lisser la semaine

**Difficulté : 4/5**

**Énoncé.** Les minutes d'arrêt par jour valent 50, 100, 45, 85 et 60. On veut une moyenne sur trois jours : le jour même et les deux précédents.

1. Calculez les cinq valeurs. Que se passe-t-il lundi et mardi ?
2. Écrivez la colonne SQL.
3. Le mercredi n'a aucun arrêt une autre semaine, donc aucune ligne. Qu'est-ce qui devient faux ?

**Solution**

1. **50, 75, 65, 76,7 et 63,3.** Pour jeudi : $(100 + 45 + 85) / 3 \approx 76{,}7$. Lundi n'a qu'une valeur, mardi deux : la fenêtre est incomplète, et la moyenne porte sur moins de jours.
2. **Une fenêtre de trois lignes :**

```sql
AVG(total) OVER (ORDER BY jour ROWS 2 PRECEDING)
```

![Barres des minutes par jour et courbe de la moyenne sur trois jours : 50, 75, 65, 76,7 et 63,3](img/grp-ex-glissante.svg)

**Sur le graphe.**

- **Barres.** Les valeurs du jour, très irrégulières.
- **Courbe.** La moyenne bouge moins.
- **Interprétation.** Le pic du mardi pèse encore sur mercredi et jeudi. Une moyenne glissante réagit avec du retard.

3. **`ROWS` compte des lignes, pas des jours.** Le jeudi irait chercher lundi. On part d'une table des jours ouvrés, avec un [`LEFT JOIN`](jointures-sql.md#les-jointures-externes-left-right-et-full-join) et `COALESCE(total, 0)`.

```python run
DAILY = [50, 100, 45, 85, 60]
WIDTH = 3

for position, minutes in enumerate(DAILY):
    window = DAILY[max(0, position - WIDTH + 1):position + 1]
    mean = sum(window) / len(window)
    text = f"{mean:.1f}".replace(".", ",")
    print(f"jour {position + 1} : {minutes} min, moyenne {text}",
          f"sur {len(window)} jour(s)")
```

## Exercice 7 — Le prix d'un cumul (exercice pivot : coût d'un calcul)

**Difficulté : 5/5**

**Énoncé.** Deux requêtes donnent le même cumul. La première relance une sous-requête pour chaque ligne :

```sql
SELECT a.id,
       (SELECT SUM(b.duree_min) FROM arret AS b WHERE b.id <= a.id) AS cumul
FROM arret AS a;
```

La seconde utilise `SUM(duree_min) OVER (ORDER BY id ROWS UNBOUNDED PRECEDING)`.

**Rappel.** Dans une [suite arithmétique](../../mathematiques/fil-1-linearite/suites-limites.md), les termes augmentent toujours du même nombre.

1. Démontrez le nombre $A$ de valeurs additionnées par la première méthode pour $n$ lignes.
2. La seconde ajoute une seule valeur par ligne. Comparez pour 10, 100 et 10 000 lignes.
3. Une machine additionne 100 millions de valeurs par seconde. Combien de temps prend chaque méthode pour un million de lignes ?

**Solution**

::: demonstration

**Données.** Une table de $n$ lignes, numérotées de 1 à $n$. Pour la ligne $k$, la sous-requête additionne les $k$ premières valeurs.

**On cherche.** Le nombre total $A$ de valeurs additionnées.

**Raisonnement.** Démonstration directe : on écrit la somme deux fois, dans les deux sens.

:::: calcul Additionner les tailles
- [3] La ligne 1 lit 1 valeur, la ligne 2 en lit 2, et ainsi de suite : $A = 1 + 2 + \dots + n$.
- [4] On écrit la même somme à l'envers : $A = n + (n - 1) + \dots + 1$.
- [4] On ajoute les deux écritures, terme à terme. Chaque paire vaut $n + 1$, et il y en a $n$ : $2\,A = n\,(n + 1)$.
- [1] On divise par 2 :

  $$A = \frac{n\,(n + 1)}{2}$$

::::

**Conclusion.** La première méthode additionne $n\,(n + 1)/2$ valeurs, contre $n$ pour la fenêtre (nombre de valeurs, sans unité).

:::

:::: calcul Comparaison
- [2] Pour $n = 10$ : 55 contre 10. Pour $n = 100$ : 5 050 contre 100.
- [2] Pour $n = 10\,000$ : 50 005 000 contre 10 000.
- [3] Le rapport des deux vaut $A / n = (n + 1)/2$. Il grandit avec la table.
- [4] Pour $n = 10^6$, la première méthode additionne $A \approx 5 \times 10^{11}$ valeurs. Avec $v = 10^8$ valeurs par seconde, elle prend $t = A / v$.
- [1] On obtient :

  $$t \approx \frac{5 \times 10^{11}}{10^8} = 5\,000 \text{ s}$$

::::

La première méthode prend environ 1 h 23 min. La fenêtre prend $10^6 / 10^8 = 0{,}01$ s.

![Nombre d'additions selon le nombre de lignes : une courbe qui monte jusqu'à 5 050 pour la sous-requête, une droite presque plate à 100 pour la fenêtre](img/grp-ex-cout.svg)

**Sur le graphe.**

- **Courbe rouge.** La sous-requête : doubler les lignes multiplie le travail par 4 environ.
- **Droite verte.** La fenêtre : doubler les lignes double le travail.
- **Interprétation.** Sur dix lignes d'essai, la différence ne se voit pas. Elle apparaît le jour où la table grandit.

```python run
def subquery_reads(rows):
    """Values added when every row starts again from the first one."""
    return rows * (rows + 1) // 2


for rows in (10, 100, 10_000):
    print(f"{rows} lignes : {subquery_reads(rows)} contre {rows}")
rows = 1_000_000
speed = 100_000_000
print("un million de lignes :", round(subquery_reads(rows) / speed),
      "s contre", str(rows / speed).replace(".", ","), "s")
```

**Ce que cela représente.**

- **Données.** Une table de $n$ lignes, et $v = 10^8$ additions par seconde.
- **Méthode.** On compte les valeurs lues, puis on calcule $t = A / v$.
- **Résultat.** Pour un million de lignes, $t \approx 5\,000$ s contre 0,01 s.
- **Interprétation.** Ce modèle ne compte que les additions. Il ignore la lecture du disque et le tri, mais l'écart est trop grand pour changer de sens.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence entre `WHERE` et `HAVING` ?
2. Une table de 500 ventes concerne 12 magasins. Combien de lignes rend `GROUP BY magasin` ? Et `SUM(prix) OVER (PARTITION BY magasin)` ?
3. Pourquoi écrire `100.0 * total` plutôt que `100 * total` ?
4. Que devient une vue quand on ajoute une ligne à la table ?
5. On veut le total des ventes de chaque magasin, même ceux qui n'ont rien vendu. Quelle jointure du cours [jointures en langage de requêtes](jointures-sql.md) faut-il avant le regroupement ?

**Solution**

1. **`WHERE` écarte des lignes avant le regroupement, `HAVING` écarte des groupes après.** À revoir : [Regrouper et filtrer](#regrouper-et-filtrer).
2. **Douze lignes au plus, puis 500.** La fenêtre garde toutes les lignes. À revoir : [Une fenêtre garde le détail](#une-fenetre-garde-le-detail).
3. **Pour garder les décimales.** À revoir : [Exemple travaillé](#exemple-travaille).
4. **Elle en tient compte à la lecture suivante.** À revoir : [Garder une requête](#garder-une-requete-la-vue).
5. **Un `LEFT JOIN`, avec les magasins à gauche.** À revoir : [Jointures et agrégats](jointures-sql.md#jointures-et-agregats).

## L'essentiel

- `GROUP BY` résume chaque groupe en une ligne. Le détail disparaît.
- L'ordre de lecture explique tout : `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`.
- Une sous-requête donne une valeur de comparaison. `WITH` lui donne un nom.
- `OVER` ajoute un calcul sans fusionner les lignes : part, cumul, rang, moyenne glissante.
- La moyenne générale se pondère :
  - $\boldsymbol{m = \dfrac{n_1\,m_1 + \dots + n_k\,m_k}{n_1 + \dots + n_k}}$
- Une vue garde la question. Elle ne garde pas la réponse.
- Image mentale : un relevé de compte. Chaque opération reste visible, avec le solde à côté.

# Récapitulatif / antisèche

| Ce que je veux faire | SQL | Section |
|---|---|---|
| Un total par groupe | `SUM(x) … GROUP BY g` | Regrouper et filtrer |
| Écarter des lignes | `WHERE` | Exercice 1 |
| Écarter des groupes | `HAVING` | Exercice 1 |
| Comparer à la moyenne générale | `x > (SELECT AVG(x) …)` | Comparer avec une sous-requête |
| Comparer à la moyenne du groupe | `AVG(x) OVER (PARTITION BY g)` | Exercice 2 |
| Calculer une part | `100.0 * x / SUM(x) OVER ()` | Exemple travaillé |
| Calculer un cumul | `SUM(x) OVER (ORDER BY t ROWS UNBOUNDED PRECEDING)` | Exercice 3 |
| Première ligne de chaque groupe | `ROW_NUMBER() OVER (PARTITION BY g ORDER BY …)`, puis `= 1` | Exercice 5 |
| Lisser une série | `AVG(x) OVER (ORDER BY t ROWS 2 PRECEDING)` | Exercice 6 |
| Garder une requête | `CREATE VIEW nom AS …` | Garder une requête |

# Ressources et liens

## Sources du cours

- [Documentation de PostgreSQL : les fonctions de fenêtre, leçon](https://www.postgresql.org/docs/current/tutorial-window.html) : `OVER`, `PARTITION BY`, effet de `ORDER BY`.
- [Documentation de PostgreSQL : les requêtes `WITH`](https://www.postgresql.org/docs/current/queries-with.html)
- [Documentation de PostgreSQL : les vues matérialisées](https://www.postgresql.org/docs/current/rules-materializedviews.html)
- [Documentation de SQLite : les fonctions de fenêtre](https://www.sqlite.org/windowfunctions.html)
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : théorème 5.1.1 (somme des entiers) et théorème 19.4.6 (moyenne par groupes).
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [SQLite Fiddle : essayer ces requêtes dans le navigateur](https://sqlite.org/fiddle/)
- [Vidéos : fonctions de fenêtre en SQL (YouTube)](https://www.youtube.com/results?search_query=fonctions+de+fenetre+sql+over+partition+by)
