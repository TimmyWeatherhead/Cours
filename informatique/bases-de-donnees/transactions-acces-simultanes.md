---
id: Timmy-INF-BDD-TRAN-001
titre: Transactions et accès simultanés, pour que rien ne se perde
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, transaction, verrou, isolation, interblocage, concurrence, SQL]
metiers: [Bases de données]
ordre: 2
resume: Deux personnes prennent des gants dans le même stock, à la même seconde. L'ordinateur affiche six paires, il en reste trois. Personne ne s'est trompé, et pourtant le compte est faux. Ce cours montre d'où vient cette erreur, comment une transaction l'empêche, et quel réglage choisir sans bloquer tout le monde.
---

> **Fil rouge Bases de données** · **Vient de** : [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md), [normaliser une base](normaliser-une-base.md) · **Sert à** : [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.02 : Assurer la sécurité des données (intégrité et confidentialité) »

**À la fin de ce cours, vous saurez :**

- grouper des ordres pour qu'ils réussissent ou échouent ensemble (exercice 1) ;
- reconnaître une mise à jour perdue et la corriger (exercices 2 et 6) ;
- choisir un niveau d'isolation (exercice 3) ;
- éviter que deux transactions s'attendent sans fin (exercice 4) ;
- décider si une exécution mélangée est correcte, et prévoir le nombre de reprises (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Tout ou rien

On déplace cinq paires de gants du magasin A vers le magasin B. Il faut deux ordres : retirer cinq d'un côté, ajouter cinq de l'autre. Si le courant se coupe entre les deux, cinq paires disparaissent des comptes.

Une **transaction** réunit ces ordres en un seul bloc :

```sql
BEGIN;
UPDATE stock SET quantite = quantite - 5 WHERE magasin = 'A';
UPDATE stock SET quantite = quantite + 5 WHERE magasin = 'B';
COMMIT;
```

`BEGIN` ouvre le bloc. `COMMIT` valide tout. `ROLLBACK` annule tout, comme si rien n'avait eu lieu. En cas de panne avant `COMMIT`, la base annule d'elle-même au redémarrage.

::: facile
2 ordres vont ensemble.
On les met dans un paquet.
Le paquet passe en entier, ou il est annulé en entier.
:::

## Deux personnes en même temps

Le stock contient 10 paires de gants. Ana en prend 3, Bilal en prend 4. Leur programme fait chacun la même chose : lire la quantité, calculer le reste, écrire le résultat.

![Ana lit 10, Bilal lit 10, Ana écrit 7, Bilal écrit 6 : le stock finit à 6 au lieu de 3](img/trx-perdue.svg)

**Sur le schéma.**

- **Ligne bleue.** Ana lit 10, puis écrit $10 - 3 = 7$.
- **Ligne orange.** Bilal a lu 10 lui aussi. Il écrit $10 - 4 = 6$.
- **Ligne verte.** Le stock passe à 7, puis à 6.
- **Interprétation.** Bilal a effacé le travail d'Ana sans le savoir. C'est une **mise à jour perdue**.

Chaque programme est juste quand il tourne seul. L'erreur vient du mélange. Elle est rare, donc les essais ne la montrent pas. Elle apparaît le jour où dix personnes travaillent ensemble.

::: facile
Les 2 personnes lisent 10.
La première écrit 7.
La seconde écrit 6 par-dessus.
Le retrait de la première est perdu.
:::

## Quatre promesses

Une base sérieuse promet quatre choses, résumées par le sigle ACID :

| Promesse | En clair | Sans elle |
|---|---|---|
| **A**tomicité | tout le bloc, ou rien | cinq paires disparaissent |
| **C**ohérence | les règles écrites restent vraies | un stock négatif |
| **I**solation | chacun travaille comme s'il était seul | une mise à jour perdue |
| **D**urabilité | ce qui est validé survit à une panne | une commande oubliée |

Pour la durabilité, la base écrit d'abord chaque changement dans un **journal**, à la suite. Après une panne, elle relit ce journal. Elle refait ce qui était validé et ignore le reste.

L'isolation, elle, se **règle**. Une isolation parfaite ralentit le travail. C'est le sujet de ce cours.

::: facile
La base fait 4 promesses.
3 ne demandent presque aucun réglage.
La quatrième se règle : à quel point chacun est-il seul ?
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| transaction | groupe d'ordres validé ou annulé en entier | un déplacement de stock |
| verrou | réservation d'une ligne par une transaction | Ana réserve la ligne « gants » |
| interblocage | deux transactions qui s'attendent l'une l'autre | exercice 4 |
| niveau d'isolation | réglage de ce que l'on voit du travail des autres | `SERIALIZABLE` |
| exécution en série | une transaction après l'autre, sans mélange | Ana, puis Bilal |
| reprise | recommencer une transaction refusée | relire, recalculer, réécrire |

::: facile
Verrou : la ligne est réservée, il faut attendre.
Interblocage : 2 personnes s'attendent, et rien n'avance.
Reprise : on recommence depuis le début.
:::

# Les règles et les outils

## Laisser la base calculer

Le remède le plus simple évite la lecture à part. On demande à la base de soustraire elle-même :

```sql
UPDATE stock
SET quantite = quantite - 3
WHERE article = 'gants' AND quantite >= 3;
```

La base réserve la ligne, lit, calcule et écrit d'un seul geste. Si Bilal arrive au même moment, il attend, puis repart de la nouvelle quantité. La condition `quantite >= 3` refuse un stock négatif : l'ordre modifie alors zéro ligne, et le programme le voit.

## Réserver la ligne

Parfois, le calcul se fait dans le programme. On réserve alors la ligne dès la lecture, avec `FOR UPDATE` :

```sql
BEGIN;
SELECT quantite FROM stock WHERE article = 'gants' FOR UPDATE;
-- the program computes the new quantity here
UPDATE stock SET quantite = 7 WHERE article = 'gants';
COMMIT;
```

![Ana verrouille et lit 10, écrit 7 ; Bilal attend, lit 7, écrit 3](img/trx-verrou.svg)

**Sur le schéma.**

- **Ligne bleue.** Ana tient le verrou jusqu'à la fin de sa transaction.
- **Case grise.** Bilal attend. Il ne lit rien pendant ce temps.
- **Interprétation.** Bilal lit 7, et non 10. Le résultat est juste, au prix d'une attente.

PostgreSQL accepte `FOR UPDATE`. SQLite ne le connaît pas : il réserve toute la base pour celui qui écrit.

## Vérifier au moment d'écrire

Une autre idée consiste à ne rien réserver. On ajoute une colonne `version`, qui augmente à chaque changement. On écrit seulement si la version n'a pas bougé :

```sql
UPDATE stock
SET quantite = 7, version = version + 1
WHERE article = 'gants' AND version = 12;
```

Si l'ordre modifie zéro ligne, quelqu'un est passé avant. On relit et on recommence. C'est le verrouillage **optimiste** : on parie que les conflits sont rares. `FOR UPDATE` est dit **pessimiste**.

## Choisir un niveau d'isolation

La norme du langage SQL (*Structured Query Language*, langage de requêtes) définit quatre niveaux. PostgreSQL en propose trois réellement différents :

| Niveau dans PostgreSQL | Ce que la transaction voit | Ce qui peut encore arriver |
|---|---|---|
| `READ COMMITTED` (par défaut) | à chaque ordre, tout ce qui est validé | deux lectures différentes, mise à jour perdue |
| `REPEATABLE READ` | une photo prise au début | deux décisions justes, mais incompatibles (exercice 3) |
| `SERIALIZABLE` | la même photo, sous surveillance | rien de faux, mais des refus à reprendre |

Les deux derniers niveaux peuvent **refuser** une transaction. PostgreSQL répond alors « could not serialize access ». Ce n'est pas une panne : le programme doit recommencer la transaction depuis le début.

## Combien de mélanges possibles ?

Une transaction de $p$ étapes et une autre de $q$ étapes peuvent se mélanger de plusieurs façons. Chacune garde l'ordre de ses propres étapes. Le nombre de mélanges $M$ vaut :

$$M = \frac{(p + q)!}{p!\;q!}$$

Avec deux étapes chacune, lire et écrire, on trouve $M = 24 / (2 \times 2) = 6$. Avec dix étapes chacune, il y en a 184 756. Essayer au hasard ne suffit donc pas pour prouver qu'un programme est juste.

::: demonstration Le nombre de mélanges

**Données.** Une transaction de $p$ étapes, une autre de $q$ étapes. Chaque transaction garde l'ordre de ses étapes.

**On cherche.** Le nombre $M$ de façons de les mélanger.

**Raisonnement.** Démonstration directe : on choisit les places de la première transaction.

:::: calcul Choisir des places
- [3] Le mélange compte $p + q$ places. Il suffit de choisir les $p$ places de la première transaction : l'ordre de ses étapes est imposé, et la seconde remplit le reste.
- [4] Ranger $p$ étapes différentes dans $p + q$ places se fait de $\dfrac{(p + q)!}{q!}$ façons, si l'on compte tous les ordres.
- [4] Chaque choix de places est compté $p!$ fois, une fois par ordre des $p$ étapes. Un seul ordre est permis.
- [1] On divise par $p!$ :

  $$M = \frac{(p + q)!}{p!\;q!}$$

::::

**Conclusion.** Il y a $(p + q)!/(p!\,q!)$ mélanges possibles (nombre sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, règle 15.5.1, page 667](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf).

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Regrouper et comparer<br/>(BAC+1)"] --> B["Normaliser une base<br/>(BAC+2)"]
    B --> C["Transactions<br/>(BAC+2)"]
    C --> D["Bases orientées graphe<br/>(BAC+2)"]
```

La [normalisation](normaliser-une-base.md) évite qu'une information se contredise parce qu'elle est écrite deux fois. Les transactions évitent qu'elle devienne fausse parce qu'on l'écrit à deux. En conception logicielle, un [agrégat](../conception-logicielle/entites-objets-valeurs-agregats.md) réunit justement ce qui doit changer dans une même transaction.

# Exemple travaillé

**Sur les six mélanges possibles d'Ana et Bilal, combien donnent un stock juste ?** Le stock vaut 10. Ana retire 3, Bilal retire 4. Le bon résultat est 3.

**Étape 1, les étapes.** Ana lit ($A_l$), puis écrit ($A_e$). Bilal lit ($B_l$), puis écrit ($B_e$).

**Étape 2, le nombre de mélanges.** Avec $p = 2$ et $q = 2$ :

$$M = \frac{(p + q)!}{p!\;q!} = \frac{4!}{2! \times 2!} = \frac{24}{4} = 6$$

**Étape 3, les six résultats.**

| Mélange | Ana lit | Bilal lit | Dernière écriture | Stock final |
|---|---|---|---|---|
| $A_l$ $A_e$ $B_l$ $B_e$ | 10 | 7 | Bilal | 3 |
| $B_l$ $B_e$ $A_l$ $A_e$ | 6 | 10 | Ana | 3 |
| $A_l$ $B_l$ $A_e$ $B_e$ | 10 | 10 | Bilal | 6 |
| $B_l$ $A_l$ $A_e$ $B_e$ | 10 | 10 | Bilal | 6 |
| $A_l$ $B_l$ $B_e$ $A_e$ | 10 | 10 | Ana | 7 |
| $B_l$ $A_l$ $B_e$ $A_e$ | 10 | 10 | Ana | 7 |

**Étape 4, la conclusion.** Seules les deux exécutions en série donnent 3. Les quatre autres sont fausses : dès que les deux lectures se suivent, une écriture est perdue.

Le programme suivant essaie tous les mélanges, d'abord sans verrou, puis avec :

```python run
from itertools import combinations

START = 10
TAKEN = {"Ana": 3, "Bilal": 4}


def interleavings():
    """Every order of the four steps, each person reading before writing."""
    for places in combinations(range(4), 2):
        yield ["Ana" if step in places else "Bilal" for step in range(4)]


def run(order):
    stock, seen = START, {}
    for person in order:
        if person not in seen:
            seen[person] = stock                     # read
        else:
            stock = seen[person] - TAKEN[person]     # write
    return stock


def run_with_lock(order):
    """The first reader keeps the row until it has written."""
    first = order[0]
    second = "Bilal" if first == "Ana" else "Ana"
    return run([first, first, second, second])


results = [run(order) for order in interleavings()]
print("mélanges :", len(results))
print("stocks sans verrou :", sorted(results))
print("résultats justes :", results.count(3))
locked = [run_with_lock(order) for order in interleavings()]
print("stocks avec verrou :", sorted(locked))
```

# Pièges classiques

> **Piège classique** : croire que `BEGIN` et `COMMIT` suffisent. **Copie fautive :** « J'ai mis la lecture et l'écriture dans une transaction, donc le stock est protégé. » **Diagnostic :** au niveau par défaut de PostgreSQL, deux transactions peuvent lire 10 toutes les deux. **Correction :** `quantite = quantite - 3`, `FOR UPDATE`, ou un niveau plus strict.

> **Piège n°2** : attendre une personne dans une transaction. **Copie fautive :** « J'ouvre la transaction, j'affiche l'écran, et je valide quand l'utilisateur clique. » **Diagnostic :** il part déjeuner, et la ligne reste réservée. **Correction :** ouvrir la transaction après le clic, et vérifier la version.

> **Piège n°3** : traiter un refus comme une panne. **Copie fautive :** « La base affiche une erreur de sérialisation, je préviens l'utilisateur. » **Diagnostic :** la base a évité un résultat faux. **Correction :** recommencer la transaction entière, avec un nombre d'essais limité.

> **Piège n°4** : ne reprendre que l'écriture. **Copie fautive :** « L'ordre a échoué, je relance le même `UPDATE quantite = 7`. » **Diagnostic :** le 7 vient d'une ancienne lecture. **Correction :** relire, recalculer, puis écrire.

> **Piège n°5** : envoyer un courriel dans la transaction. **Copie fautive :** « Le client est prévenu, puis je valide. » **Diagnostic :** si la transaction est annulée ou reprise, le courriel est déjà parti, peut-être deux fois. **Correction :** agir à l'extérieur seulement après `COMMIT`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La panne au mauvais moment

**Difficulté : 1/5**

**Énoncé.** Le magasin A a 20 paires, le magasin B en a 8. On déplace 5 paires dans une transaction. Donnez les deux stocks si la panne arrive :

1. après le premier `UPDATE` ;
2. après le second `UPDATE`, avant `COMMIT` ;
3. après `COMMIT`.

**Solution**

1. **20 et 8.** Le bloc n'est pas validé, donc il est annulé.
2. **20 et 8.** Les deux ordres sont passés, mais rien n'est validé.
3. **15 et 13.** La durabilité garantit le résultat, même si l'écran n'a rien affiché.

**Un contrôle.** Le total vaut 28 dans les trois cas. Un total qui change après un déplacement révèle une transaction oubliée.

## Exercice 2 — Le compteur de vues

**Difficulté : 2/5**

**Énoncé.** Une page compte ses visites. Le programme lit le compteur, ajoute 1, puis écrit. Deux cents visites arrivent, et le compteur n'affiche que 163.

1. Combien de visites sont perdues ? Quelle part cela fait-il ?
2. Corrigez avec un seul ordre.
3. Deux visites en même temps font-elles maintenant deux attentes ou deux erreurs ?

**Solution**

1. **Trente-sept visites**, car $200 - 163 = 37$. Cela fait $37 / 200 = 18{,}5$ %.
2. **La base calcule :**

```sql
UPDATE page SET vues = vues + 1 WHERE id = 7;
```

3. **Une seule attente, aucune erreur.** La première visite réserve la ligne. La seconde attend quelques millisecondes, puis ajoute 1 à la nouvelle valeur.

## Exercice 3 — Deux techniciens d'astreinte

**Difficulté : 3/5**

**Énoncé.** La règle dit : « au moins un technicien d'astreinte ». Léa et Hugo le sont tous les deux. Chacun veut se retirer, au même moment. Le programme compte les techniciens d'astreinte. S'il en trouve au moins deux, il retire celui qui demande.

1. Que se passe-t-il au niveau `REPEATABLE READ` ?
2. Est-ce une mise à jour perdue ?
3. Donnez deux remèdes.

**Solution**

1. **Les deux se retirent.** Chaque transaction voit sa photo du début, avec deux techniciens. Chacune modifie une ligne **différente**, donc rien ne se heurte.
2. **Non.** Aucune écriture n'est effacée. Ce sont deux décisions justes séparément, et fausses ensemble. On parle d'**écriture biaisée** (*write skew*).
3. **Premier remède :** le niveau `SERIALIZABLE`. PostgreSQL refuse l'une des deux transactions. À la reprise, elle ne compte plus qu'un technicien et s'arrête. **Second remède :** réserver toutes les lignes lues.

```sql
BEGIN;
SELECT nom FROM technicien WHERE astreinte ORDER BY nom FOR UPDATE;
-- continue only if at least two rows came back
UPDATE technicien SET astreinte = FALSE WHERE nom = 'Léa';
COMMIT;
```

## Exercice 4 — Personne n'avance

**Difficulté : 3/5**

**Énoncé.** La transaction 1 déplace du stock de A vers B : elle modifie la ligne A, puis la ligne B. La transaction 2 fait l'inverse au même instant.

1. Décrivez le blocage.
2. Que fait PostgreSQL ?
3. Quelle règle simple empêche ce blocage ?
4. Trois transactions modifient chacune deux lignes : A puis B, B puis C, C puis A. Le blocage est-il possible ? Votre règle suffit-elle ?

**Solution**

1. **Chacune tient la ligne que l'autre attend.**

![Transaction 1 tient la ligne A et attend la ligne B ; transaction 2 tient la ligne B et attend la ligne A](img/trx-ex-interblocage.svg)

**Sur le schéma.**

- **Traits pleins.** Les lignes déjà réservées.
- **Flèches rouges.** Les attentes.
- **Interprétation.** En suivant les traits, on revient au point de départ. Cette boucle ne se dénoue pas seule.

2. **Il détecte la boucle et annule l'une des deux.** L'autre continue. Le programme annulé doit reprendre.
3. **Toujours réserver les lignes dans le même ordre**, par exemple par magasin croissant. La transaction 2 commencerait elle aussi par A : elle attendrait, sans rien tenir.
4. **Oui, le blocage est possible à trois.** La règle suffit : la troisième prendrait A, puis C. Avec un ordre commun, on n'attend jamais qu'une ligne plus loin dans l'ordre. Aucune boucle ne peut se refermer.

## Exercice 5 — Un mélange correct ?

**Difficulté : 4/5**

**Énoncé.** On note $l_1(x)$ « la transaction 1 lit $x$ » et $e_1(x)$ « la transaction 1 écrit $x$ ».

Deux étapes sont en **conflit** si elles viennent de transactions différentes, touchent la même donnée, et si l'une au moins écrit. On trace alors une flèche de la première vers la seconde.

Le mélange équivaut à une exécution en série quand le graphe n'a **pas de boucle**.

- Histoire A : $e_1(x)$, $l_2(x)$, $e_2(y)$, $l_3(y)$.
- Histoire B : $l_1(x)$, $l_2(x)$, $e_1(x)$, $e_2(x)$, $e_2(y)$, $l_3(y)$.

1. Tracez le graphe de chaque histoire.
2. Lesquelles sont correctes ? Dans quel ordre en série ?
3. Reconnaissez-vous l'histoire B ?

**Solution**

1. **Histoire A :** 1 → 2 par $x$, et 2 → 3 par $y$. **Histoire B :** $l_1(x)$ précède $e_2(x)$, donc 1 → 2. Mais $l_2(x)$ précède $e_1(x)$, donc 2 → 1. Enfin, 2 → 3 par $y$.

![Histoire A : flèches de T1 vers T2 et de T2 vers T3 ; histoire B : flèches dans les deux sens entre T1 et T2, et de T2 vers T3](img/trx-ex-precedence.svg)

**Sur le schéma.**

- **À gauche.** On peut suivre les flèches jusqu'au bout.
- **À droite.** Les flèches rouges tournent en rond entre 1 et 2.
- **Interprétation.** Chacune devrait passer avant l'autre. C'est impossible en série.

2. **A est correcte**, équivalente à 1, puis 2, puis 3. **B ne l'est pas.**
3. **C'est la mise à jour perdue** d'Ana et Bilal : deux lectures, puis deux écritures.

```python run
def conflicts(history):
    """Arrows (first, second) between transactions in conflict."""
    arrows = set()
    for i, (t1, action1, item1) in enumerate(history):
        for t2, action2, item2 in history[i + 1:]:
            if t1 != t2 and item1 == item2 and "e" in (action1, action2):
                arrows.add((t1, t2))
    return arrows


def serial_order(history):
    arrows = conflicts(history)
    left = sorted({step[0] for step in history})
    order = []
    while left:
        free = [t for t in left
                if not any(b == t and a in left for a, b in arrows)]
        if not free:
            return None                      # a loop remains
        order.append(free[0])
        left.remove(free[0])
    return order


HISTORIES = {
    "A": [(1, "e", "x"), (2, "l", "x"), (2, "e", "y"), (3, "l", "y")],
    "B": [(1, "l", "x"), (2, "l", "x"), (1, "e", "x"), (2, "e", "x"),
          (2, "e", "y"), (3, "l", "y")],
}
for name, history in HISTORIES.items():
    print(f"histoire {name} : flèches {sorted(conflicts(history))},",
          f"ordre {serial_order(history) or 'impossible'}")
```

## Exercice 6 — L'écran resté ouvert

**Difficulté : 4/5**

**Énoncé.** Deux planificateurs ouvrent la fiche du même ordre de fabrication, en version 12. Inès change la date. Marc change la quantité, une minute plus tard. Le programme enregistre toute la fiche.

1. Sans précaution, qu'arrive-t-il à la date d'Inès ?
2. Faut-il choisir `FOR UPDATE` ou une colonne `version` ? Pourquoi ?
3. Écrivez l'ordre de Marc. Combien de lignes modifie-t-il ?
4. Que doit afficher le programme ?

**Solution**

1. **Elle est perdue.** La fiche de Marc contient encore l'ancienne date, et il enregistre tout.
2. **Une colonne `version`.** Avec `FOR UPDATE`, la ligne resterait réservée tant que l'écran est ouvert. Une pause café bloquerait l'atelier.
3. **Il vérifie la version lue :**

```sql
UPDATE ordre_fabrication
SET quantite = 40, version = version + 1
WHERE id = 105 AND version = 12;
```

Inès a déjà porté la version à 13. L'ordre de Marc modifie zéro ligne.

4. **« Cette fiche a changé depuis son ouverture. »** Le programme montre la nouvelle date, garde la saisie de Marc et lui propose de l'appliquer. Une machine peut reprendre seule un calcul ; une décision humaine se relit.

## Exercice 7 — Combien d'essais prévoir ? (exercice pivot : probabilités)

**Difficulté : 5/5**

**Énoncé.** Une transaction optimiste échoue si la ligne change pendant sa durée $d$. Quand la ligne change en moyenne $\lambda$ fois par seconde, au hasard, la probabilité d'échec d'un essai vaut $p = 1 - \mathrm{e}^{-\lambda d}$. Les essais sont indépendants, et l'on recommence jusqu'à réussir.

**Rappel.** Le cours [probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) multiplie les probabilités d'épreuves indépendantes.

1. Démontrez le nombre moyen d'essais $E$ en fonction de $p$.
2. Une vis très demandée change 2 fois par seconde. La transaction dure 50 ms. Calculez $p$ et $E$.
3. Même question pour un écran ouvert 30 s, sur une fiche modifiée toutes les 10 minutes.
4. Et pour cet écran de 30 s, sur la vis ?

**Solution**

::: demonstration

**Données.** Des essais indépendants. Chacun échoue avec la probabilité $p$, où $0 \leq p < 1$. On s'arrête au premier succès.

**On cherche.** Le nombre moyen d'essais $E$.

**Raisonnement.** Démonstration directe : on additionne les probabilités d'atteindre chaque essai.

:::: calcul Compter les essais lancés
- [3] Le premier essai a toujours lieu. L'essai $k$ a lieu si les $k - 1$ premiers ont échoué, avec la probabilité $p^{k - 1}$.
- [4] En moyenne, l'essai $k$ compte donc pour $p^{k-1}$. On additionne : $E = 1 + p + p^2 + p^3 + \dots$
- [4] On multiplie par $p$ : $p\,E = p + p^2 + p^3 + \dots = E - 1$.
- [4] On regroupe : $E - p\,E = 1$, donc $E\,(1 - p) = 1$.
- [1] Comme $p < 1$ :

  $$E = \frac{1}{1 - p}$$

::::

**Conclusion.** Le nombre moyen d'essais vaut $1/(1 - p)$ (sans unité). Il n'a pas de limite quand $p$ s'approche de 1.

:::

On remplace $p$ : $1 - p = \mathrm{e}^{-\lambda d}$, donc $E = \mathrm{e}^{\lambda d}$.

:::: calcul Trois situations
- [3] Tout dépend du produit $\lambda\,d$, le nombre moyen de changements pendant un essai.
- [2] La vis, transaction courte : $\lambda\,d = 2 \times 0{,}05 = 0{,}1$. On trouve $p \approx 9{,}5$ % et $E \approx 1{,}11$ essai.
- [2] La fiche, écran ouvert : $\lambda\,d = 30 / 600 = 0{,}05$. On trouve $p \approx 4{,}9$ % et $E \approx 1{,}05$ essai.
- [4] La vis, écran ouvert : $\lambda\,d = 2 \times 30 = 60$.
- [1] Le nombre moyen d'essais devient :

  $$E = \mathrm{e}^{60} \approx 1{,}1 \times 10^{26}$$

::::

Autrement dit, l'opérateur n'enregistrerait jamais.

![Nombre moyen d'essais selon la probabilité de conflit : 1,1 essai à 9,5 pour cent, 2 essais à 50 pour cent, 5 essais à 80 pour cent, puis une montée sans limite](img/trx-ex-essais.svg)

**Sur le graphe.**

- **Point vert.** La vis avec une transaction courte.
- **Points bleu et orange.** À une chance sur deux, il faut 2 essais ; à 80 %, il en faut 5.
- **Trait rouge.** La courbe monte sans limite près de 1.
- **Interprétation.** L'approche optimiste convient tant que les conflits sont rares. Au-delà, on réserve la ligne, ou on laisse la base calculer.

```python run
from math import exp

CASES = [("vis, 50 ms", 2.0, 0.05), ("fiche, 30 s", 1 / 600, 30.0),
         ("vis, 30 s", 2.0, 30.0)]
for name, changes_per_s, duration_s in CASES:
    mean_changes = changes_per_s * duration_s
    failure = 1 - exp(-mean_changes)
    tries = exp(mean_changes)
    shown = f"{tries:.2f}" if tries < 1000 else f"{tries:.1e}"
    print(f"{name} : échec {100 * failure:.1f} %,".replace(".", ","),
          f"{shown.replace('.', ',')} essai(s)")

# Check of the formula with the first terms of the sum, for p = 0.8
print("somme pour p = 0,8 :", round(sum(0.8 ** k for k in range(200)), 6))
```

**Ce que cela représente.**

- **Données.** Un taux de changement $\lambda$ et une durée $d$.
- **Méthode.** On calcule $p = 1 - \mathrm{e}^{-\lambda d}$, puis $E = 1/(1 - p)$.
- **Résultat.** Pour la transaction courte, $E \approx 1{,}11$ essai.
- **Interprétation.** Raccourcir la transaction est le meilleur réglage : la durée est dans l'exposant.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que devient une transaction interrompue avant `COMMIT` ?
2. Pourquoi `quantite = quantite - 3` est-il plus sûr que lire, calculer, puis écrire ?
3. Combien de mélanges pour une transaction de 3 étapes et une autre de 2 ?
4. Comment éviter un interblocage ?
5. Le stock total est recopié dans une autre table. Quel cours conseille d'éviter cette copie, et que faire si on la garde ?

**Solution**

1. **Elle est annulée en entier.** À revoir : [Tout ou rien](#tout-ou-rien).
2. **La base réserve la ligne pendant tout le calcul.** À revoir : [Laisser la base calculer](#laisser-la-base-calculer).
3. **Dix**, car $5!/(3! \times 2!) = 120 / 12 = 10$. À revoir : [Combien de mélanges possibles ?](#combien-de-melanges-possibles).
4. **Réserver les lignes toujours dans le même ordre.** À revoir : l'exercice 4.
5. **[Normaliser une base](normaliser-une-base.md).** Si on garde la copie, on modifie l'original et la copie dans la même transaction. À revoir : [Tout ou rien](#tout-ou-rien).

## L'essentiel

- Une transaction réussit en entier ou s'annule en entier.
- Deux programmes justes peuvent donner un résultat faux quand leurs étapes se mélangent.
- Premier réflexe : laisser la base calculer dans un seul `UPDATE`.
- Calcul dans le programme : `FOR UPDATE` si la transaction est courte, une colonne `version` si une personne réfléchit.
- Un refus de la base se reprend depuis la lecture.
- Deux formules pour mesurer le risque :
  - $\boldsymbol{M = \dfrac{(p + q)!}{p!\;q!}}$ mélanges
  - $\boldsymbol{E = \dfrac{1}{1 - p}}$ essais en moyenne
- Une transaction courte évite la plupart des ennuis.
- Image mentale : la cabine d'essayage. On ferme le verrou, on se dépêche, on libère la place.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Lier plusieurs ordres | `BEGIN` … `COMMIT` | Tout ou rien |
| Tout annuler | `ROLLBACK` | Tout ou rien |
| Ajouter ou retirer une quantité | `SET q = q - 3 WHERE q >= 3` | Laisser la base calculer |
| Calculer dans le programme | `SELECT … FOR UPDATE` | Réserver la ligne |
| Laisser une personne réfléchir | colonne `version` | Exercice 6 |
| Protéger une règle sur plusieurs lignes | `SERIALIZABLE` et reprise | Exercice 3 |
| Éviter un interblocage | même ordre de réservation partout | Exercice 4 |
| Juger un mélange | graphe sans boucle | Exercice 5 |
| Prévoir les reprises | $E = 1/(1 - p)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Documentation de PostgreSQL : les niveaux d'isolation](https://www.postgresql.org/docs/current/transaction-iso.html) : ce que chaque niveau laisse passer, messages de refus.
- [Documentation de PostgreSQL : les verrous explicites](https://www.postgresql.org/docs/current/explicit-locking.html) : `FOR UPDATE`, interblocages, ordre des verrous.
- [Documentation de PostgreSQL : le journal des écritures](https://www.postgresql.org/docs/current/wal-intro.html)
- [Documentation de SQLite : les verrous de fichier](https://www.sqlite.org/lockingv3.html)
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : règle 15.5.1, choisir des places.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Documentation de PostgreSQL : les transactions, première leçon](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [Vidéos : transactions et verrous en base de données (YouTube)](https://www.youtube.com/results?search_query=transactions+verrous+isolation+base+de+donnees)
