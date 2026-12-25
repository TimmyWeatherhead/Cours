---
id: Timmy-INF-BDD-CONC-001
titre: Concevoir une base de données, du besoin aux tables
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [but-informatique, base de données, modèle conceptuel, entité, association, cardinalité, clé étrangère, Merise]
metiers: [Bases de données]
ordre: 2
resume: Un magasin prête des outils et veut savoir qui a quoi. Avant de créer la moindre table, on dessine les objets et leurs liens, puis on fait relire le dessin par ceux qui connaissent le métier. Ce cours apprend à faire ce dessin, à compter ce qu'il annonce, et à le transformer en tables avec trois règles.
---

> **Fil rouge Bases de données** · **Vient de** : [bases relationnelles et langage de requêtes](bases-relationnelles-sql.md) · **Sert à** : [jointures en langage de requêtes](jointures-sql.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 1 ; « AC14.03 : Concevoir une base de données relationnelle à partir d'un cahier des charges » ; ressource R1.05 « Introduction aux bases de données et SQL » (semestre 1), « modèle conceptuel de données et traduction vers le modèle relationnel »

**À la fin de ce cours, vous saurez :**

- lire et écrire les cardinalités d'un dessin (exercice 1) ;
- vérifier que les nombres annoncés sont possibles (exercice 2) ;
- transformer un dessin en tables (exercices 3 et 5) ;
- choisir une clé primaire qui ne bloque pas le travail (exercice 4) ;
- décider ce qui se passe quand on supprime une ligne, et où ranger un lien facultatif (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Dessiner avant de créer les tables

Le magasin d'outillage d'un atelier prête des fraises et des forets. Aujourd'hui, tout est noté sur un cahier. Le magasinier explique son besoin :

- Chaque outil porte un numéro gravé. Il est rangé dans une famille, et une seule.
- Un employé peut emprunter plusieurs outils. Un même outil sort de nombreuses fois dans l'année.
- On note l'heure de sortie et l'heure de retour.
- Un employé peut avoir un casier, jamais deux. Un casier ne se partage pas.

On pourrait écrire tout de suite les tables. Mais une erreur se verrait tard, quand la base serait pleine. On commence donc par un dessin que le magasinier sait relire : le **modèle conceptuel de données**. La méthode française Merise l'a rendu courant.

![Modèle conceptuel du magasin : FAMILLE reliée à OUTIL par classer, OUTIL relié à EMPLOYÉ par emprunter, EMPLOYÉ relié à CASIER par attribuer, avec les cardinalités](img/mcd-atelier.svg)

**Sur le schéma.**

- **Rectangles bleus.** Les quatre choses que l'on veut suivre.
- **Ovales orange.** Les liens, nommés par un verbe.
- **En rouge.** Combien de fois chaque chose peut être reliée.
- **Interprétation.** Le dessin ne parle ni de table ni de colonne. Le magasinier peut donc le corriger lui-même.

::: facile
On dessine les choses et leurs liens.
La personne du métier relit le dessin.
Corriger un dessin prend 5 minutes.
Corriger une base pleine prend des jours.
:::

## Entité, attribut, identifiant

Une **entité** est une sorte de chose que l'on veut suivre : l'outil, l'employé. Ses **attributs** sont les renseignements utiles : la désignation, le nom. L'**identifiant** est l'attribut qui distingue deux exemplaires. Il est souligné.

Un nom fait un mauvais identifiant. Deux employés peuvent s'appeler Martin, et une personne peut changer de nom. Un numéro, lui, ne sert qu'à désigner : il reste stable.

Comment reconnaître une entité dans un texte ? On cherche les noms dont on veut garder une **liste**. « Outil » en est une. « Heure de sortie » n'en est pas une : c'est un renseignement sur un emprunt.

::: facile
Entité : une sorte de chose, comme l'outil.
Attribut : un renseignement, comme son nom.
Identifiant : le numéro qui le distingue des autres.
:::

## Association et cardinalités

Une **association** relie des entités. Elle peut porter ses propres attributs. L'heure de sortie ne décrit ni l'outil ni l'employé : elle décrit l'emprunt. On l'écrit donc dans l'ovale.

De chaque côté, un couple donne le minimum et le maximum de liens pour **un** exemplaire. C'est la **cardinalité**. La lettre $n$ veut dire « plusieurs, sans limite fixée ».

| Cardinalité | Lecture | Dans le magasin |
|---|---|---|
| 1,1 | toujours un, jamais deux | un outil a une famille |
| 0,1 | aucun ou un | un employé a un casier, ou aucun |
| 0,n | aucun, un ou plusieurs | un employé emprunte des outils |
| 1,n | au moins un | une commande contient des articles |

Le minimum répond à la question « est-ce obligatoire ? ». Le maximum répond à « peut-il y en avoir plusieurs ? ». On pose ces deux questions au magasinier, dans les deux sens, pour chaque lien.

**Attention au côté.** Dans un dessin Merise, la cardinalité s'écrit près de l'entité dont on parle. Dans un [diagramme de classes UML (Unified Modeling Language, langage de modélisation unifié)](../uml/uml2-par-la-pratique.md), elle s'écrit à l'autre bout. Le même couple change donc de place d'un dessin à l'autre.

::: facile
On prend 1 seul outil.
On compte ses familles : toujours 1.
On écrit « 1,1 » près de l'outil.
Puis on prend 1 seule famille, et on recommence.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| entité | sorte de chose à suivre | OUTIL |
| identifiant | attribut qui distingue deux exemplaires | le numéro gravé |
| association | lien entre des entités | emprunter |
| cardinalité | nombre minimal et maximal de liens d'un exemplaire | 0,n |
| clé primaire | colonne, ou groupe de colonnes, qui distingue les lignes d'une table | `outil.id` |
| clé étrangère | colonne qui reprend la clé d'une autre table | `outil.famille_id` |
| table de liaison | table qui range les liens « plusieurs à plusieurs » | `emprunt` |

::: facile
Le dessin a des entités et des associations.
La base a des tables et des clés.
Les 3 règles qui suivent passent de l'un à l'autre.
:::

# Les règles et les outils

## Règle 1 : une entité devient une table

Les attributs deviennent des colonnes, l'identifiant devient la **clé primaire**. L'entité FAMILLE donne ainsi la table `famille(id, nom)`.

```sql
CREATE TABLE famille (
    id  INTEGER PRIMARY KEY,
    nom TEXT NOT NULL UNIQUE
);
```

`NOT NULL` refuse une case vide. `UNIQUE` refuse deux familles de même nom.

## Règle 2 : un maximum de 1 donne une clé étrangère

Un outil a une seule famille. Une colonne suffit donc pour la noter, dans la table `outil`. C'est la **clé étrangère** : elle se place **du côté où le maximum vaut 1**.

```sql
CREATE TABLE outil (
    id          INTEGER PRIMARY KEY,
    designation TEXT NOT NULL,
    famille_id  INTEGER NOT NULL REFERENCES famille(id)
);
```

Le minimum choisit la suite :

- **Minimum 1.** On ajoute `NOT NULL` : un outil sans famille est refusé.
- **Minimum 0.** On laisse la case vide possible.
- **Maximum 1 des deux côtés.** On ajoute `UNIQUE` : deux employés ne peuvent pas recevoir le même casier.

De l'autre côté, on n'ajoute rien. La liste des outils d'une famille se retrouve par une requête.

## Règle 3 : plusieurs des deux côtés donne une table de liaison

Un employé emprunte plusieurs outils, et un outil passe entre plusieurs mains. Aucune colonne seule ne peut ranger ces liens. On crée une **table de liaison** : une ligne par lien, avec les deux clés étrangères et les attributs de l'association.

```sql
CREATE TABLE emprunt (
    outil_id   INTEGER NOT NULL REFERENCES outil(id),
    sorti_le   TIMESTAMP NOT NULL,
    employe_id INTEGER NOT NULL REFERENCES employe(id),
    rendu_le   TIMESTAMP,
    PRIMARY KEY (outil_id, sorti_le)
);
```

**Quelle clé primaire ?** Le plus souvent, le couple des deux clés étrangères convient. Ici, il bloquerait le travail : le même employé reprend souvent le même outil. On choisit donc l'outil et l'heure de sortie, car un outil ne sort pas deux fois au même instant.

## Compter les tables et les clés

Notons $E$ le nombre d'entités, $A_1$ le nombre d'associations rangées par une clé étrangère et $A_n$ le nombre de tables de liaison. Quand chaque association relie deux entités, le nombre de tables $T$ et le nombre de clés étrangères $F$ valent :

$$T = E + A_n$$

Pour les clés étrangères, chaque table de liaison en porte deux :

$$F = A_1 + 2\,A_n$$

Ce compte sert de contrôle. Un écart signale une association oubliée.

## Vérifier les nombres annoncés

Un dessin annonce aussi des quantités. Prenons une association entre $N_A$ exemplaires d'une entité et $N_B$ exemplaires d'une autre. Un exemplaire de la première a entre $a$ et $a'$ liens, un exemplaire de la seconde entre $b$ et $b'$. Le nombre de liens $L$ vérifie :

$$a\,N_A \leq L \leq a'\,N_A \quad \text{et} \quad b\,N_B \leq L \leq b'\,N_B$$

Une cardinalité 1,1 du côté B donne $b = b' = 1$, donc $L = N_B$ exactement. Avec 60 outils, il y a 60 liens « classer ».

![Quatre familles à gauche et six outils à droite, reliés par six traits ; la somme des liens vaut 6 de chaque côté](img/mcd-liens.svg)

**Sur le schéma.**

- **À gauche.** Les familles ont 3, 2, 1 et 0 liens.
- **À droite.** Chaque outil a exactement 1 lien.
- **Interprétation.** On compte les mêmes traits par leurs deux bouts. Les deux totaux sont donc égaux.

::: demonstration Encadrer le nombre de liens

**Données.** $N_A$ exemplaires ont chacun entre $a$ et $a'$ liens. $N_B$ exemplaires ont chacun entre $b$ et $b'$ liens. Chaque lien touche un exemplaire de chaque côté.

**On cherche.** Un encadrement du nombre de liens $L$.

**Raisonnement.** Démonstration directe : on compte les liens par leur bout gauche, puis par leur bout droit.

:::: calcul Compter par les deux bouts
- [3] Notons $d_i$ le nombre de liens de l'exemplaire $i$ de A. Chaque lien part d'un seul exemplaire de A, donc :

  $$L = d_1 + d_2 + \dots + d_{N_A}$$

- [4] Chacun des $N_A$ termes est compris entre $a$ et $a'$. Leur somme vérifie :

  $$a\,N_A \leq L \leq a'\,N_A$$

- [4] Chaque lien arrive aussi sur un seul exemplaire de B. Le même compte à droite donne :

  $$b\,N_B \leq L \leq b'\,N_B$$

- [1] Le nombre $L$ est le même dans les deux comptes, donc :

  $$\max(a\,N_A \,;\, b\,N_B) \leq L \leq \min(a'\,N_A \,;\, b'\,N_B)$$

::::

**Conclusion.** Le nombre de liens est compris entre la plus grande des deux bornes basses et la plus petite des deux bornes hautes (sans unité).

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, lemme 10.1.2](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf), pour l'égalité des deux comptes.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Bases relationnelles<br/>et SQL (Tle)"] --> B["Concevoir une base<br/>(BAC+1)"]
    B --> C["Jointures SQL<br/>(BAC+1)"]
    C --> D["Bases orientées graphe<br/>(BAC+2)"]
```

Le cours [bases relationnelles et SQL](bases-relationnelles-sql.md) donnait des tables déjà prêtes. Celui-ci montre d'où elles viennent. Les [jointures](jointures-sql.md) suivent ensuite les clés étrangères que l'on vient de poser.

# Exemple travaillé

**Quelles tables faut-il au magasin, et combien de lignes auront-elles ?** Le magasin compte 4 familles, 60 outils, 25 employés et 40 casiers. On prévoit 200 emprunts par mois.

**Étape 1, trier les associations.** On regarde le maximum de chaque côté :

| Association | Maximums | Règle | Résultat |
|---|---|---|---|
| classer | n et 1 | règle 2 | `outil.famille_id`, obligatoire |
| attribuer | 1 et 1 | règle 2 | `employe.casier_id`, facultatif et unique |
| emprunter | n et n | règle 3 | table `emprunt` |

**Étape 2, écrire les tables.** Les deux tables qui manquaient :

```sql
CREATE TABLE casier (
    id     INTEGER PRIMARY KEY,
    numero TEXT NOT NULL UNIQUE
);
CREATE TABLE employe (
    id        INTEGER PRIMARY KEY,
    nom       TEXT NOT NULL,
    casier_id INTEGER UNIQUE REFERENCES casier(id)
);
```

![Les cinq tables famille, outil, emprunt, employe et casier, avec une flèche de chaque clé étrangère vers la clé primaire reprise](img/mcd-tables.svg)

**Sur le schéma.**

- **Colonnes soulignées.** Les clés primaires. Celle de `emprunt` réunit deux colonnes.
- **Flèches violettes.** Les clés étrangères, de la table qui note le lien vers celle qui est reprise.
- **Interprétation.** L'ordre de création se lit sur les flèches : une table se crée après celles qu'elle vise.

**Étape 3, contrôler le compte.** Il y a $E = 4$ entités, $A_1 = 2$ clés étrangères simples et $A_n = 1$ table de liaison :

$$T = E + A_n = 4 + 1 = 5 \text{ tables}$$

Les clés étrangères se comptent aussi :

$$F = A_1 + 2\,A_n = 2 + 2 \times 1 = 4 \text{ clés étrangères}$$

Le schéma montre bien 5 tables et 4 flèches.

**Étape 4, prévoir les lignes.** Après un mois, le nombre total de lignes $R$ est la somme des cinq tables :

$$R = 4 + 60 + 25 + 40 + 200 = 329 \text{ lignes}$$

Seule la table `emprunt` grandit. Au bout d'un an, elle aura $12 \times 200 = 2\,400$ lignes, soit $2\,400 / 60 = 40$ sorties par outil en moyenne.

Le programme suivant applique les trois règles à partir des cardinalités :

```python run
ENTITIES = {"famille": 4, "outil": 60, "employe": 25, "casier": 40}
# name: (entity A, (min, max) of A, entity B, (min, max) of B)
MANY = float("inf")
ASSOCIATIONS = {
    "classer": ("famille", (0, MANY), "outil", (1, 1)),
    "attribuer": ("employe", (0, 1), "casier", (0, 1)),
    "emprunter": ("employe", (0, MANY), "outil", (0, MANY)),
}

tables = list(ENTITIES)
foreign_keys = []
for name, (a, card_a, b, card_b) in ASSOCIATIONS.items():
    if card_a[1] == MANY and card_b[1] == MANY:      # rule 3
        tables.append(name)
        foreign_keys += [(name, a, "obligatoire"), (name, b, "obligatoire")]
        continue
    # Rule 2: the key goes where the maximum is 1.
    child, parent, card = (a, b, card_a) if card_a[1] == 1 else (b, a, card_b)
    need = "obligatoire" if card[0] == 1 else "facultative"
    foreign_keys.append((child, parent, need))

print("tables :", len(tables))
print("clés étrangères :", len(foreign_keys))
for child, parent, need in foreign_keys:
    print(f"  {child} vers {parent} : {need}")

loans_per_month = 200
rows = sum(ENTITIES.values()) + loans_per_month
print("lignes après un mois :", rows)
print("sorties par outil en un an :", 12 * loans_per_month // 60)
```

# Pièges classiques

> **Piège classique** : ranger une liste dans une case. **Copie fautive :** « La colonne `outils` de l'employé contient les numéros 12, 15 et 31. » **Diagnostic :** impossible de vérifier que l'outil 15 existe, ni de compter ses sorties simplement. **Correction :** une table de liaison, une ligne par lien.

> **Piège n°2** : mettre la clé étrangère du mauvais côté. **Copie fautive :** « La table `famille` a une colonne `outil_id`. » **Diagnostic :** une famille ne pourrait garder qu'un seul outil. **Correction :** la clé va du côté où le maximum vaut 1, donc dans `outil`.

> **Piège n°3** : lire les cardinalités à l'envers. **Copie fautive :** « 1,1 est écrit près de l'outil, donc une famille a un seul outil. » **Diagnostic :** c'est la lecture d'un diagramme UML. **Correction :** en Merise, le couple parle de l'entité la plus proche.

> **Piège n°4** : croire que `REFERENCES` suffit toujours. **Copie fautive :** « SQLite refusera l'emprunt d'un outil inconnu. » **Diagnostic :** SQLite ne vérifie pas les clés étrangères par défaut. **Correction :** lancer `PRAGMA foreign_keys = ON;` à chaque connexion. PostgreSQL, lui, vérifie toujours.

> **Piège n°5** : prendre le couple des deux clés sans réfléchir. **Copie fautive :** « La clé de `emprunt` est (employé, outil). » **Diagnostic :** un employé ne pourrait emprunter un outil qu'une fois dans sa vie (exercice 4). **Correction :** chercher ce qui ne se répète jamais.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les prêts de la bibliothèque

**Difficulté : 1/5**

**Énoncé.** Un dessin Merise relie ADHÉRENT et EXEMPLAIRE par l'association « a chez lui ». On lit 0,n près de ADHÉRENT et 0,1 près de EXEMPLAIRE.

1. Un adhérent peut-il avoir trois livres chez lui ? Aucun ?
2. Un exemplaire peut-il être chez deux adhérents à la fois ?
3. Dans quelle table va la clé étrangère ? Peut-elle rester vide ?

**Solution**

1. **Oui aux deux questions.** Le minimum 0 permet aucun livre, le maximum $n$ en permet plusieurs.
2. **Non.** Le maximum vaut 1 du côté de l'exemplaire.
3. **Dans `exemplaire`, colonne `adherent_id`.** Le maximum y vaut 1. Le minimum vaut 0, donc la case reste vide quand le livre est en rayon.

## Exercice 2 — Les équipes du club

**Difficulté : 2/5**

**Énoncé.** Un club a 90 joueurs et 6 équipes. Chaque joueur est dans une équipe, et une seule. Une équipe compte de 11 à 18 joueurs.

1. Écrivez les cardinalités des deux côtés.
2. Les nombres annoncés sont-ils possibles ?
3. L'an prochain, le club aura 130 joueurs. Combien d'équipes peut-il former ?

**Solution**

1. **Près de JOUEUR : 1,1. Près de ÉQUIPE : 11,18.** Le maximum peut être un nombre précis.

:::: calcul Encadrer le nombre d'équipes
- [3] Chaque joueur a un seul lien, donc $L = 90$. Du côté des équipes, on doit avoir $11 \times 6 \leq L \leq 18 \times 6$.
- [2] On calcule : $66 \leq 90 \leq 108$. Les nombres sont possibles.
- [3] Avec 130 joueurs et $q$ équipes, la condition devient $11\,q \leq 130 \leq 18\,q$.
- [4] On isole $q$ de chaque côté : $q \leq 130 / 11 \approx 11{,}8$ et $q \geq 130 / 18 \approx 7{,}2$.
- [1] Le nombre d'équipes est entier, donc :

  $$8 \leq q \leq 11$$

::::

**Interprétation.** Le club choisit entre 8 et 11 équipes. Avec 8, elles sont presque pleines ; avec 11, une seule absence durable pose problème.

## Exercice 3 — Le livre de recettes

**Difficulté : 2/5**

**Énoncé.** Une recette a un titre et un seul auteur. Un auteur écrit une ou plusieurs recettes. Une recette utilise plusieurs ingrédients, chacun avec sa quantité. Un ingrédient sert dans plusieurs recettes.

1. Citez les entités et les associations.
2. Où ranger la quantité ?
3. Donnez les tables, puis contrôlez le compte.
4. Le livre a 40 recettes, avec 6 ingrédients en moyenne. Combien de lignes dans la table de liaison ?

**Solution**

1. **Trois entités :** AUTEUR, RECETTE, INGRÉDIENT. **Deux associations :** écrire et utiliser.
2. **Dans l'association « utiliser ».** Deux cents grammes de farine ne décrivent ni la farine seule, ni la recette seule.
3. **Quatre tables :** `auteur(id, nom)`, `recette(id, titre, auteur_id)`, `ingredient(id, nom)` et `utilisation(recette_id, ingredient_id, quantite)`. La clé primaire de `utilisation` est le couple des deux premières colonnes.

Le contrôle : $T = 3 + 1 = 4$ tables et $F = 1 + 2 \times 1 = 3$ clés étrangères.

4. **Deux cent quarante lignes**, car $40 \times 6 = 240$.

**Remarque.** « Un auteur écrit au moins une recette » ne se voit pas dans les tables. Aucune colonne ne l'impose. On l'écrit donc dans les règles de gestion, et le programme la vérifie.

## Exercice 4 — La clé qui bloque

**Difficulté : 3/5**

**Énoncé.** Un collègue a choisi `PRIMARY KEY (employe_id, outil_id)` pour la table `emprunt`. Voici la semaine :

| Ligne | Employé | Outil | Sortie |
|---|---|---|---|
| 1 | Zoé | T12 | lundi 8 h |
| 2 | Karim | T12 | mardi 9 h |
| 3 | Zoé | T12 | jeudi 8 h |
| 4 | Zoé | F03 | jeudi 8 h |
| 5 | Karim | F03 | vendredi 14 h |

1. Quelle ligne est refusée ? Pourquoi ?
2. Combien de lignes cette table pourra-t-elle avoir au plus, avec 25 employés et 60 outils ?
3. La clé (employé, sortie) convient-elle ? Et (outil, sortie) ?

**Solution**

1. **La ligne 3.** Le couple (Zoé, T12) existe déjà à la ligne 1.
2. **Au plus 1 500 lignes**, car il y a $25 \times 60 = 1\,500$ couples possibles. À 200 emprunts par mois, la table bloquerait en moins de 8 mois, et sans doute bien avant.
3. **(employé, sortie) échoue** aux lignes 3 et 4 : Zoé prend deux outils à la même heure. **(outil, sortie) convient :** un outil ne sort pas deux fois au même instant.

```python run
LOANS = [("Zoé", "T12", "lundi 8 h"), ("Karim", "T12", "mardi 9 h"),
         ("Zoé", "T12", "jeudi 8 h"), ("Zoé", "F03", "jeudi 8 h"),
         ("Karim", "F03", "vendredi 14 h")]
CANDIDATES = {"employé + outil": (0, 1), "employé + sortie": (0, 2),
              "outil + sortie": (1, 2)}

for name, columns in CANDIDATES.items():
    seen, refused = set(), []
    for number, loan in enumerate(LOANS, start=1):
        key = tuple(loan[c] for c in columns)
        if key in seen:
            refused.append(number)
        seen.add(key)
    verdict = "convient" if not refused else f"refuse les lignes {refused}"
    print(f"{name} : {verdict}")
```

**Attention.** Une semaine d'essai ne prouve pas qu'une clé est bonne : elle peut seulement montrer qu'elle est mauvaise. C'est la règle du métier qui décide.

## Exercice 5 — Qui encadre qui ?

**Difficulté : 3/5**

**Énoncé.** Dans l'atelier de 25 personnes, un employé a un chef ou aucun. Un chef encadre zéro, une ou plusieurs personnes. Trois employés n'ont pas de chef.

1. Combien d'entités faut-il dessiner ?
2. Où va la clé étrangère ? Combien de cases restent vides ?
3. Dans quel ordre insérer les lignes ?
4. La règle `CHECK (chef_id <> id)` évite-t-elle toutes les situations absurdes ?

**Solution**

1. **Une seule.** Un chef est un employé. L'association « encadrer » relie EMPLOYÉ à lui-même. On écrit un rôle sur chaque trait : « est encadré » (0,1) et « encadre » (0,n).
2. **Dans `employe`, colonne `chef_id`**, car un employé a un chef au plus. Il y a $25 - 3 = 22$ liens, donc 3 cases vides.

```sql
ALTER TABLE employe
    ADD COLUMN chef_id INTEGER REFERENCES employe(id);
```

3. **Les chefs d'abord.** Une clé étrangère vise une ligne qui existe déjà. On commence par les 3 employés sans chef.
4. **Non.** Elle empêche d'être son propre chef. Mais Zoé pourrait encadrer Karim, et Karim encadrer Zoé. Cette boucle passe par deux lignes : un `CHECK` ne regarde qu'une ligne à la fois.

**Pour aller plus loin.** Retrouver les paires employé et chef demande une [jointure d'une table sur elle-même](jointures-sql.md#la-jointure-d-une-table-sur-elle-meme).

## Exercice 6 — Supprimer une famille

**Difficulté : 4/5**

**Énoncé.** La famille « Fraises » a 15 outils, qui totalisent 48 emprunts. Quelqu'un lance `DELETE FROM famille WHERE nom = 'Fraises';`. Chaque clé étrangère peut porter une consigne :

- `ON DELETE RESTRICT` : refuser la suppression tant que des lignes la visent ;
- `ON DELETE CASCADE` : supprimer aussi les lignes qui la visent ;
- `ON DELETE SET NULL` : vider la clé étrangère.

1. Combien de lignes disparaissent si les deux clés sont en `CASCADE` ?
2. Que se passe-t-il si `outil` est en `CASCADE` et `emprunt` en `RESTRICT` ?
3. `SET NULL` est-il possible pour `outil.famille_id` ?
4. Que conseillez-vous au magasin ?

**Solution**

1. **Soixante-quatre lignes** : $1 + 15 + 48 = 64$.

![Une famille entraîne quinze outils, qui entraînent quarante-huit emprunts : soixante-quatre lignes effacées](img/mcd-ex-cascade.svg)

**Sur le schéma.**

- **De gauche à droite.** Chaque étage supprimé entraîne le suivant.
- **Interprétation.** L'historique des 48 emprunts part avec la famille, sans message d'alerte.

2. **Tout est refusé.** La base essaie de supprimer les outils, mais les emprunts les retiennent. Aucune ligne ne disparaît, pas même la famille : la commande réussit en entier ou échoue en entier.
3. **Non.** La colonne est déclarée `NOT NULL`. La vider contredirait la règle « un outil a toujours une famille ».
4. **`RESTRICT` partout.** Pour retirer un outil usé, on ajoute une colonne `retire_le`. L'historique reste lisible.

```python run
FAMILY_TOOLS = 15
LOANS = 48


def delete_family(on_tool, on_loan):
    """Rows removed when the family is deleted, or None when refused."""
    if on_tool == "RESTRICT":
        return None                      # the tools hold the family
    if on_loan == "RESTRICT":
        return None                      # the loans hold the tools
    return 1 + FAMILY_TOOLS + LOANS


for on_tool in ("CASCADE", "RESTRICT"):
    for on_loan in ("CASCADE", "RESTRICT"):
        removed = delete_family(on_tool, on_loan)
        answer = "refusé" if removed is None else f"{removed} lignes effacées"
        print(f"outil {on_tool}, emprunt {on_loan} : {answer}")
```

## Exercice 7 — Où ranger le casier ? (exercice pivot : système d'information de l'usine)

**Difficulté : 5/5**

**Énoncé.** L'association « attribuer » porte 0,1 des deux côtés. L'usine a $N_E = 25$ employés et $N_K = 40$ casiers. Parmi eux, $L = 18$ employés ont un casier. Trois solutions sont possibles :

- une colonne `casier_id` dans `employe` ;
- une colonne `employe_id` dans `casier` ;
- une table à part, `attribution(employe_id, casier_id)`.

**Rappel.** Une [inéquation](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) se divise par un nombre positif sans changer de sens.

1. Combien de cases vides dans chaque solution ?
2. Démontrez à partir de combien de liens la table à part écrit plus de cases que la colonne dans `employe`.
3. Que choisir ici ?
4. L'usine veut maintenant garder l'historique des attributions. Que devient votre choix ?

**Solution**

1. **Sept, vingt-deux et zéro.** Une colonne laisse vide la case de chaque ligne sans lien : $25 - 18 = 7$ et $40 - 18 = 22$. La table à part n'écrit que des liens réels.

::: demonstration

**Données.** $N_E$ employés, $N_K$ casiers avec $N_E < N_K$, et $L$ liens. Chaque employé a un lien au plus.

**On cherche.** Les valeurs de $L$ pour lesquelles la table à part écrit plus de cases.

**Raisonnement.** Démonstration directe : on exprime les deux nombres de cases, puis on les compare.

:::: calcul Comparer les cases écrites
- [3] Une colonne ajoute une case par ligne, vide ou non. Dans `employe`, elle ajoute $C_1 = N_E$ cases.
- [3] La table à part écrit deux clés par lien : $C_2 = 2\,L$ cases.
- [4] Elle en écrit plus quand $C_2 > C_1$, c'est-à-dire $2\,L > N_E$.
- [1] On divise par 2, qui est positif :

  $$L > \frac{N_E}{2}$$

::::

**Conclusion.** La table à part écrit plus de cases dès que plus de la moitié des employés ont un casier (nombre de liens, sans unité).

:::

:::: calcul Application à l'usine
- [2] Le seuil vaut $N_E / 2 = 25 / 2 = 12{,}5$ liens.
- [2] Ici $L = 18$, donc $C_2 = 2 \times 18 = 36$ cases, contre $C_1 = 25$.
- [4] La colonne dans `casier` en ajouterait $N_K = 40$. On range les trois nombres : $25 < 36 < 40$.
- [1] La plus petite valeur est :

  $$C_1 = 25 \text{ cases}$$

::::

3. **La colonne `casier_id` dans `employe`**, avec `UNIQUE`. Elle écrit le moins de cases et évite une jointure de plus.

![Nombre de cases écrites selon le nombre de liens : 25 pour la colonne dans employe, 40 dans casier, et une droite qui monte pour la table à part, avec égalité à 12,5](img/mcd-ex-casiers.svg)

**Sur le graphe.**

- **Droites horizontales.** Une colonne coûte toujours le même nombre de cases.
- **Droite verte.** La table à part coûte 2 cases par lien.
- **Point rouge.** L'égalité, à 12,5 liens.
- **Interprétation.** Pour 18 liens, la colonne dans `employe` est la plus basse. Sous 12 liens, la table à part l'emporterait.

4. **La table à part devient nécessaire.** Avec l'historique, un employé a plusieurs casiers au fil du temps, et un casier plusieurs employés. Les deux maximums passent à $n$ : c'est la règle 3, avec une date de début et une date de fin.

**Ce que cela représente.**

- **Données.** $N_E = 25$ employés, $N_K = 40$ casiers, $L = 18$ liens.
- **Méthode.** On compare $C_1 = N_E$ et $C_2 = 2\,L$, avec le seuil $L = N_E / 2$.
- **Résultat.** $C_1 = 25$ cases contre $C_2 = 36$ cases.
- **Interprétation.** Quelques cases de moins ne changent rien pour 25 personnes. La question 4 pèse plus lourd : le besoin futur décide avant la place.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un dessin montre « 0,1 » près de EMPLOYÉ. Que peut-on dire d'un employé ?
2. Une association a pour maximums $n$ et $n$. Que crée-t-on ?
3. Un dessin a 6 entités, 4 associations avec un maximum de 1, et 2 associations « plusieurs à plusieurs ». Combien de tables et de clés étrangères ?
4. Pourquoi `NOT NULL` traduit-il un minimum de 1 ?
5. Une table a une clé étrangère vide sur certaines lignes. Dans le cours [jointures en langage de requêtes](jointures-sql.md), quelle jointure garde ces lignes ?

**Solution**

1. **Il a un lien au plus, et peut n'en avoir aucun.** À revoir : [Association et cardinalités](#association-et-cardinalites).
2. **Une table de liaison**, avec les deux clés étrangères. À revoir : [Règle 3](#regle-3-plusieurs-des-deux-cotes-donne-une-table-de-liaison).
3. **Huit tables et huit clés étrangères**, car $6 + 2 = 8$ et $4 + 2 \times 2 = 8$. À revoir : [Compter les tables et les clés](#compter-les-tables-et-les-cles).
4. **La case doit être remplie, donc le lien existe toujours.** À revoir : [Règle 2](#regle-2-un-maximum-de-1-donne-une-cle-etrangere).
5. **Un `LEFT JOIN`**, avec cette table à gauche. Une jointure interne les perdrait. À revoir : [les jointures externes](jointures-sql.md#les-jointures-externes-left-right-et-full-join).

## L'essentiel

- On dessine les entités et les associations, puis on fait relire le dessin par les gens du métier.
- Une cardinalité donne le minimum et le maximum de liens pour un seul exemplaire.
- Règle 1 : une entité devient une table.
- Règle 2 : la clé étrangère va du côté où le maximum vaut 1. Un minimum de 1 ajoute `NOT NULL`.
- Règle 3 : plusieurs des deux côtés donne une table de liaison.
- Deux comptes de contrôle :
  - $\boldsymbol{T = E + A_n}$
  - $\boldsymbol{F = A_1 + 2\,A_n}$
- La clé primaire se choisit avec la règle du métier : qu'est-ce qui ne se répète jamais ?
- Image mentale : le plan d'une maison. On déplace un mur au crayon, avant le ciment.

# Récapitulatif / antisèche

| Ce que je lis sur le dessin | Ce que j'écris dans la base | Section |
|---|---|---|
| une entité | une table, son identifiant en `PRIMARY KEY` | Règle 1 |
| 1,1 d'un côté, n de l'autre | clé étrangère `NOT NULL` du côté 1,1 | Règle 2 |
| 0,1 d'un côté, n de l'autre | clé étrangère qui peut rester vide | Règle 2, exercice 1 |
| 0,1 des deux côtés | clé étrangère `UNIQUE`, dans la table la moins nombreuse | Exercice 7 |
| n des deux côtés | table de liaison | Règle 3, exercice 3 |
| un attribut dans l'ovale | une colonne de la table qui note le lien | Exercice 3 |
| une entité reliée à elle-même | clé étrangère vers la même table | Exercice 5 |
| une suppression possible | `ON DELETE RESTRICT`, sauf raison écrite | Exercice 6 |
| des quantités annoncées | vérifier $a\,N_A \leq L \leq a'\,N_A$ | Vérifier les nombres, exercice 2 |

# Ressources et liens

## Sources du cours

- [Fadila Bentayeb et Jérôme Darmont, étude de cas : du modèle entité-association aux tables, université Lyon 2](https://eric.univ-lyon2.fr/jdarmont/docs/old/vb0001/bd-td7.pdf) : les trois règles de passage.
- [Marc Plantevit, le modèle entité-association, université Lyon 1](https://perso.liris.cnrs.fr/marc.plantevit/ENS/LIF10X/CM/C12_EA_2014A.pdf) : cardinalités, rôles et entités faibles.
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : lemme 10.1.2, compter des liens par leurs deux bouts.
- [Documentation de PostgreSQL : les contraintes](https://www.postgresql.org/docs/current/ddl-constraints.html) : clés, `UNIQUE`, `ON DELETE`.
- [Documentation de SQLite : les clés étrangères](https://sqlite.org/foreignkeys.html) : l'activation à chaque connexion.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [SQLite Fiddle : essayer ces tables dans le navigateur](https://sqlite.org/fiddle/)
- [Vidéos : modèle conceptuel de données et cardinalités (YouTube)](https://www.youtube.com/results?search_query=modele+conceptuel+de+donnees+cardinalites+merise)
