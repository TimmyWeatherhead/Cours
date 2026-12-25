---
id: Timmy-INF-BDD-NORM-001
titre: Normaliser une base, ranger chaque information une seule fois
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, normalisation, dépendance fonctionnelle, forme normale, redondance, clé candidate]
metiers: [Bases de données]
ordre: 1
resume: Un fournisseur déménage, et sa ville est écrite sur trois mille lignes. On en corrige deux mille neuf cents. Laquelle est juste ? Ce cours apprend à repérer les informations répétées, à découper une table sans rien perdre ni inventer, et à savoir quand une copie est une bonne idée.
---

> **Fil rouge Bases de données** · **Vient de** : [concevoir une base de données](concevoir-une-base.md), [jointures en langage de requêtes](jointures-sql.md) · **Sert à** : [transactions et accès simultanés](transactions-acces-simultanes.md), [données justes et vie privée](qualite-donnees-vie-privee.md), [bases orientées graphe](bases-orientees-graphe.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.01 : Optimiser les modèles de données de l'entreprise »

**À la fin de ce cours, vous saurez :**

- dire quelle colonne en détermine une autre (exercice 1) ;
- découper une table jusqu'à la troisième forme normale (exercices 2 et 3) ;
- trouver toutes les clés d'une table par le calcul (exercice 4) ;
- reconnaître un découpage qui invente des lignes (exercices 5 et 6) ;
- calculer ce qu'un découpage fait gagner, et accepter une copie quand elle est utile (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une seule grande feuille

Un atelier suit ses achats dans une feuille de calcul. Chaque ligne décrit un article commandé :

| commande | date | fournisseur | ville | article | désignation | quantité |
|---|---|---|---|---|---|---|
| C1 | 2 mars | Dupré | Lyon | A10 | Gants | 50 |
| C1 | 2 mars | Dupré | Lyon | A20 | Huile | 4 |
| C1 | 2 mars | Dupré | Lyon | A30 | Vis | 200 |
| C2 | 5 mars | Martel | Lille | A10 | Gants | 30 |
| C2 | 5 mars | Martel | Lille | A20 | Huile | 6 |
| C3 | 9 mars | Dupré | Lyon | A20 | Huile | 10 |

La feuille se lit bien. Mais « Dupré est à Lyon » y est écrit quatre fois. Cette répétition crée trois ennuis :

- **À la modification.** Dupré déménage. Si l'on corrige trois lignes sur quatre, la feuille se contredit.
- **À l'ajout.** Un nouveau fournisseur n'a pas encore de commande. Où écrire sa ville ?
- **À la suppression.** On efface la commande C2. La ville de Martel disparaît avec elle.

**Normaliser**, c'est découper la table pour que chaque fait soit écrit une seule fois.

::: facile
La même information est écrite 4 fois.
On corrige 3 cases et on oublie la dernière.
La feuille dit alors 2 choses différentes.
Le remède : écrire l'information 1 seule fois.
:::

## La dépendance fonctionnelle

Comment repérer ces répétitions ? On cherche les colonnes qui en **déterminent** d'autres. Si je connais le fournisseur, je connais sa ville. On écrit :

$$\text{fournisseur} \to \text{ville}$$

Cette flèche s'appelle une **dépendance fonctionnelle**. Elle veut dire : deux lignes qui ont le même fournisseur ont toujours la même ville. L'inverse est faux, car deux fournisseurs peuvent être à Lyon.

Une dépendance est une **règle du métier**, pas une observation. Dans la feuille, chaque quantité correspond à une seule ligne. Personne n'en conclura que 50 désigne toujours des gants. Les données peuvent prouver qu'une dépendance est fausse, jamais qu'elle est vraie.

![Dépendances de la feuille : la commande donne la date et le fournisseur, le fournisseur donne la ville, l'article donne la désignation, et il faut la commande et l'article pour la quantité](img/nor-dependances.svg)

**Sur le schéma.**

- **Cadre violet.** La clé réunit la commande et l'article.
- **Flèche violette.** Seule la quantité a besoin de toute la clé.
- **Flèche rouge.** La ville dépend du fournisseur, qui dépend de la commande.
- **Interprétation.** Trois sujets sont mélangés dans la feuille : les commandes, les fournisseurs et les articles.

::: facile
Je connais le fournisseur : je connais sa ville.
On écrit une flèche du premier vers la seconde.
Je connais la ville : plusieurs fournisseurs sont possibles.
La flèche va donc dans 1 seul sens.
:::

## Les trois premières formes normales

Une **forme normale** est un niveau de rangement. On les vérifie dans l'ordre :

| Forme | Question à poser | Défaut dans la feuille |
|---|---|---|
| première (1FN) | une seule valeur par case ? | aucun |
| deuxième (2FN) | chaque colonne dépend-elle de **toute** la clé ? | la désignation dépend de l'article seul |
| troisième (3FN) | dépend-elle de la clé **sans détour** ? | la ville passe par le fournisseur |

Une phrase aide à s'en souvenir : chaque colonne dépend de la clé, de toute la clé, et de rien d'autre que la clé.

::: facile
1 : une seule valeur dans chaque case.
2 : la colonne a besoin de toute la clé.
3 : la colonne dépend directement de la clé.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| dépendance fonctionnelle | une valeur en détermine une autre | article → désignation |
| redondance | même fait écrit plusieurs fois | Dupré est à Lyon |
| fermeture | tout ce que l'on peut déduire de quelques colonnes | depuis « commande » : date, fournisseur, ville |
| clé candidate | groupe de colonnes qui détermine tout, sans colonne inutile | commande + article |
| découpage sans perte | une jointure redonne exactement la table de départ | couper au fournisseur |

::: facile
Clé : les colonnes qui permettent de tout retrouver.
Redondance : la même chose écrite plusieurs fois.
Découper : faire 2 petites tables avec 1 grande.
:::

# Les règles et les outils

## Calculer une fermeture

La **fermeture** d'un groupe de colonnes $X$, notée $X^+$, réunit tout ce que l'on peut déduire de $X$. Le calcul se fait en boucle :

1. Partir des colonnes de $X$.
2. Chercher une flèche dont toute la partie gauche est déjà connue. Ajouter sa partie droite.
3. Recommencer tant que quelque chose s'ajoute.

Dans la feuille, on part de la commande. Elle donne la date et le fournisseur, puis le fournisseur donne la ville. On s'arrête là : l'article et la quantité restent inconnus. La commande seule n'est donc pas une clé.

Un groupe est une **clé candidate** si sa fermeture contient toutes les colonnes, et si on ne peut en retirer aucune.

## Découper une table

Pour chaque flèche gênante $X \to Y$ :

1. Créer une table avec $X$ et $Y$. Sa clé est $X$.
2. Retirer $Y$ de la grande table. Y laisser $X$, qui devient une clé étrangère.

Appliquée à la feuille, la méthode donne quatre tables.

![La feuille devient quatre tables : fournisseur, commande, article et ligne, reliées par des clés étrangères](img/nor-decoupe.svg)

**Sur le schéma.**

- **Trois tables simples.** Un sujet chacune : fournisseur, commande, article.
- **Table `ligne`.** Elle garde la clé double et la quantité.
- **Interprétation.** La ville de Dupré n'est plus écrite qu'à un seul endroit.

## Découper sans rien perdre

Un découpage est bon si une jointure redonne la table de départ : ni ligne perdue, ni ligne inventée. Notons $R(X, Y, Z)$ une table à trois groupes de colonnes. Le **théorème de Heath** donne une condition suffisante. Si $X \to Y$, alors :

$$R = R_{XY} \bowtie R_{XZ}$$

Ici, $R_{XY}$ est la table réduite aux colonnes $X$ et $Y$, sans doublon. Le signe $\bowtie$ désigne la jointure sur les colonnes communes, donc sur $X$.

::: demonstration Un découpage sans perte

**Données.** Une table $R(X, Y, Z)$ où $X \to Y$. On la coupe en $R_{XY}$ et $R_{XZ}$, puis on joint les deux morceaux sur $X$ : $J = R_{XY} \bowtie R_{XZ}$.

**On cherche.** À montrer que $J$ contient exactement les lignes de $R$.

**Raisonnement.** Démonstration directe : on montre que rien n'est perdu, puis que rien n'est inventé.

- **Rien n'est perdu.** Soit $(x, y, z)$ une ligne de $R$. Le premier morceau contient $(x, y)$, le second $(x, z)$. Ils ont le même $x$ : la jointure redonne $(x, y, z)$.
- **Rien n'est inventé.** Soit $(x, y, z)$ une ligne de $J$. Le morceau $(x, z)$ vient d'une vraie ligne $(x, y', z)$ de $R$. Le morceau $(x, y)$ vient d'une vraie ligne $(x, y, z')$ de $R$.
- **La dépendance conclut.** Ces deux lignes de $R$ ont le même $x$. Comme $X \to Y$, elles ont le même $y$, donc $y' = y$. La ligne $(x, y, z)$ était bien dans $R$.

**Conclusion.** On a $J = R$ : couper en suivant une dépendance ne perd et n'invente aucune ligne (résultat sans unité).

**Source.** [Sylvain Salvati, *Bases de données avancées*, cours 3, LaBRI, université de Bordeaux](https://www.labri.fr/perso/salvati/downloads/cours/bda/cours3.pdf), critère du découpage sans perte.

:::

## Une forme plus exigeante

La troisième forme normale laisse passer un cas rare, quand plusieurs clés candidates se chevauchent. La **forme normale de Boyce-Codd** (FNBC) le corrige avec une règle unique : à gauche de chaque flèche utile, on trouve toujours une clé, ou un groupe qui la contient.

On peut toujours atteindre la 3FN sans perdre de ligne et en gardant toutes les règles vérifiables dans une seule table. Pour la FNBC, on doit parfois renoncer à une règle (exercice 6). En pratique, on vise la 3FN, puis on regarde ce qui reste.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Concevoir une base<br/>(BAC+1)"] --> B["Jointures SQL<br/>(BAC+1)"]
    B --> C["Normaliser une base<br/>(BAC+2)"]
    C --> D["Bases orientées graphe<br/>(BAC+2)"]
```

Un dessin bien fait dans le cours [concevoir une base](concevoir-une-base.md) donne souvent des tables déjà en 3FN. La normalisation sert de contrôle. Elle sert surtout quand on hérite d'une vieille feuille de calcul. Les [jointures](jointures-sql.md) recollent ensuite les morceaux.

# Exemple travaillé

**Combien de cases évite-t-on en découpant la feuille d'achats ?** On reprend les six lignes, puis on imagine une année entière.

**Étape 1, la clé.** La commande donne la date, le fournisseur et la ville. L'article donne la désignation. Ensemble, ils donnent aussi la quantité. La clé est donc le couple commande et article.

**Étape 2, les défauts.** Trois colonnes dépendent d'une partie de la clé : la date, le fournisseur et la désignation. La ville fait un détour par le fournisseur.

**Étape 3, les tables.**

- `fournisseur(fournisseur, ville)`
- `commande(commande, date, fournisseur)`
- `article(article, designation)`
- `ligne(commande, article, quantite)`

**Étape 4, le compte pour six lignes.** Une table de $n$ lignes et $c$ colonnes contient $n \times c$ cases. La feuille en compte $N_0$ :

$$N_0 = 6 \times 7 = 42 \text{ cases}$$

Les quatre tables ont 2, 3, 3 et 6 lignes :

$$N_1 = 2 \times 2 + 3 \times 3 + 3 \times 2 + 6 \times 3 = 4 + 9 + 6 + 18 = 37 \text{ cases}$$

**Étape 5, le compte pour un an.** On prévoit 500 commandes de 6 lignes, 40 fournisseurs et 800 articles. La feuille aurait $3\,000 \times 7 = 21\,000$ cases. Les quatre tables en ont :

$$N_1 = 40 \times 2 + 500 \times 3 + 800 \times 2 + 3\,000 \times 3 = 12\,180 \text{ cases}$$

Le découpage évite 42 % des cases. Le vrai gain est ailleurs : la ville d'un fournisseur se corrige dans une seule case.

Le programme suivant découpe la feuille, puis la reconstruit par jointure :

```python run
COLUMNS = ("commande", "date", "fournisseur", "ville",
           "article", "designation", "quantite")
SHEET = [
    ("C1", "2 mars", "Dupré", "Lyon", "A10", "Gants", 50),
    ("C1", "2 mars", "Dupré", "Lyon", "A20", "Huile", 4),
    ("C1", "2 mars", "Dupré", "Lyon", "A30", "Vis", 200),
    ("C2", "5 mars", "Martel", "Lille", "A10", "Gants", 30),
    ("C2", "5 mars", "Martel", "Lille", "A20", "Huile", 6),
    ("C3", "9 mars", "Dupré", "Lyon", "A20", "Huile", 10),
]


def project(rows, columns, kept):
    """Keep some columns and remove the duplicates."""
    places = [columns.index(name) for name in kept]
    return {tuple(row[p] for p in places) for row in rows}


order_cols = ("commande", "date", "fournisseur")
line_cols = ("commande", "article", "quantite")
suppliers = project(SHEET, COLUMNS, ("fournisseur", "ville"))
orders = project(SHEET, COLUMNS, order_cols)
items = project(SHEET, COLUMNS, ("article", "designation"))
lines = project(SHEET, COLUMNS, line_cols)

cells = (2 * len(suppliers) + 3 * len(orders)
         + 2 * len(items) + 3 * len(lines))
print("cases de la feuille :", len(SHEET) * len(COLUMNS))
print("cases des quatre tables :", cells)

rebuilt = {(o, day, s, city, a, label, quantity)
           for (o, a, quantity) in lines
           for (o2, day, s) in orders if o2 == o
           for (s2, city) in suppliers if s2 == s
           for (a2, label) in items if a2 == a}
print("feuille retrouvée à l'identique :", rebuilt == set(SHEET))

year_sheet = 500 * 6 * 7
year_tables = 40 * 2 + 500 * 3 + 800 * 2 + 500 * 6 * 3
saved = 100 * (year_sheet - year_tables) / year_sheet
print(f"en un an : {year_sheet} cases contre {year_tables},",
      f"soit {saved:.0f} % de moins")
```

# Pièges classiques

> **Piège classique** : tirer une règle des seules données. **Copie fautive :** « Chaque ville n'a qu'un fournisseur dans la feuille, donc ville → fournisseur. » **Diagnostic :** un deuxième fournisseur lyonnais peut arriver demain. **Correction :** demander la règle à une personne du métier.

> **Piège n°2** : oublier de laisser $X$ dans la grande table. **Copie fautive :** « Je sors fournisseur et ville, et je les retire tous les deux de la commande. » **Diagnostic :** on ne sait plus à qui la commande a été passée. **Correction :** la colonne de gauche reste, comme clé étrangère.

> **Piège n°3** : supprimer une copie qui n'en est pas une. **Copie fautive :** « Le prix est dans `article`, je l'enlève de la ligne de commande. » **Diagnostic :** le prix payé en mars change si le tarif augmente en juin. **Correction :** le prix du jour de l'achat est un autre fait. Il reste sur la ligne.

> **Piège n°4** : découper sur une colonne qui ne détermine rien. **Copie fautive :** « Je coupe la table des affectations par équipe. » **Diagnostic :** la jointure invente des lignes (exercice 5). **Correction :** la colonne commune doit être la clé d'un des deux morceaux.

> **Piège n°5** : numéroter pour régler le problème. **Copie fautive :** « J'ajoute une colonne `id`, donc ma table est en 3FN. » **Diagnostic :** la ville dépend toujours du fournisseur, qui n'est pas la clé. **Correction :** une clé de plus ne supprime aucune répétition.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'emploi du temps

**Difficulté : 1/5**

**Énoncé.** Voici un extrait d'emploi du temps :

| prof | matière | salle | heure |
|---|---|---|---|
| Mme Roy | français | 12 | lundi 8 h |
| M. Diop | anglais | 14 | lundi 8 h |
| Mme Roy | français | 14 | mardi 9 h |

1. La dépendance prof → salle est-elle possible ?
2. Et prof → matière ? Peut-on en être sûr ?
3. Quelle règle de bon sens relie la salle, l'heure et le prof ?

**Solution**

1. **Non.** Mme Roy est en salle 12, puis en salle 14. Un seul contre-exemple suffit.
2. **Possible, mais pas certain.** Le tableau ne la contredit pas. Il faut demander au lycée : un prof peut enseigner deux matières.
3. **(salle, heure) → prof.** À une heure donnée, une salle reçoit un seul cours.

## Exercice 2 — Plusieurs numéros dans une case

**Difficulté : 2/5**

**Énoncé.** La table `contact(id, nom, telephones)` contient dans une case « 0601, 0142 ».

1. Quelle forme normale n'est pas respectée ?
2. Un collègue propose les colonnes `telephone1`, `telephone2` et `telephone3`. Qu'en pensez-vous ?
3. Proposez deux tables.

**Solution**

1. **La première.** La case contient deux valeurs. Chercher un numéro oblige à lire du texte.
2. **Le problème se déplace.** Un quatrième numéro n'a pas de place. Beaucoup de cases restent vides. Et chercher un numéro demande trois tests au lieu d'un.
3. **`contact(id, nom)` et `telephone(contact_id, numero)`.** Une ligne par numéro. La clé de la seconde table est le couple.

## Exercice 3 — Les séances de cinéma

**Difficulté : 2/5**

**Énoncé.** Un cinéma range tout dans `seance(salle, heure, film, duree, places)`. La colonne `places` donne le nombre de fauteuils de la salle.

1. Écrivez les dépendances et trouvez la clé.
2. Quelle colonne dépend d'une partie de la clé ? Laquelle fait un détour ?
3. Découpez en 3FN.
4. Le cinéma refait les sièges d'une salle qui a 120 séances programmées. Combien de cases corriger avant, puis après ?

**Solution**

1. **Trois flèches :** (salle, heure) → film, film → durée, salle → places. La clé est (salle, heure).
2. **`places` dépend de la salle seule** : la 2FN n'est pas respectée. **`duree` passe par le film** : la 3FN non plus.
3. **Trois tables :**

```sql
CREATE TABLE salle  (salle INTEGER PRIMARY KEY, places INTEGER NOT NULL);
CREATE TABLE film   (film TEXT PRIMARY KEY, duree_min INTEGER NOT NULL);
CREATE TABLE seance (
    salle INTEGER NOT NULL REFERENCES salle(salle),
    heure TIMESTAMP NOT NULL,
    film  TEXT NOT NULL REFERENCES film(film),
    PRIMARY KEY (salle, heure)
);
```

4. **Cent vingt cases avant, une seule après.**

## Exercice 4 — Trouver les clés d'un billet de train

**Difficulté : 3/5**

**Énoncé.** Une table décrit des billets avec les colonnes billet, train, date, siège, ligne, départ et arrivée. Les règles sont :

- billet → train, date, siège ;
- train → ligne ;
- ligne → départ, arrivée ;
- (train, date, siège) → billet.

1. Calculez la fermeture de « billet ».
2. Calculez celle de (train, date).
3. Donnez les deux clés candidates.

**Solution**

1. **La fermeture grandit en trois passages.** Le billet donne train, date et siège. Le train donne la ligne. La ligne donne les deux gares.

![Quatre étapes : billet, puis train, date et siège, puis la ligne, puis les deux gares](img/nor-ex-fermeture.svg)

**Sur le schéma.**

- **Chaque flèche.** Un passage de la boucle.
- **Interprétation.** Les sept colonnes sont atteintes. Le billet est donc une clé.

2. **Train, date, ligne, départ, arrivée.** Il manque le siège et le billet : ce couple n'est pas une clé.
3. **« billet » et (train, date, siège).** Le second groupe donne le billet, donc tout le reste. On ne peut rien lui retirer.

```python run
from itertools import combinations

COLUMNS = {"billet", "train", "date", "siege", "ligne", "depart", "arrivee"}
RULES = [({"billet"}, {"train", "date", "siege"}), ({"train"}, {"ligne"}),
         ({"ligne"}, {"depart", "arrivee"}),
         ({"train", "date", "siege"}, {"billet"})]


def closure(start):
    known = set(start)
    grown = True
    while grown:
        grown = False
        for left, right in RULES:
            if left <= known and not right <= known:
                known |= right
                grown = True
    return known


print("depuis train + date :", ", ".join(sorted(closure({"train", "date"}))))
keys = []
for size in range(1, len(COLUMNS) + 1):
    for group in combinations(sorted(COLUMNS), size):
        smaller = any(set(key) <= set(group) for key in keys)
        if not smaller and closure(group) == COLUMNS:
            keys.append(group)
for key in keys:
    print("clé candidate :", " + ".join(key))
```

## Exercice 5 — Les lignes fantômes

**Difficulté : 3/5**

**Énoncé.** La table `affectation(employe, equipe, machine)` contient deux lignes : (Zoé, matin, T1) et (Karim, matin, T2). Un stagiaire la coupe en `R1(employe, equipe)` et `R2(equipe, machine)`.

1. Joignez `R1` et `R2` sur l'équipe. Combien de lignes obtenez-vous ?
2. Quelle dépendance manquait pour que ce découpage soit bon ?
3. Une équipe a $e$ employés, avec une machine différente chacun. Combien de lignes la jointure rend-elle ? Combien sont fausses pour $e = 8$ ?

**Solution**

1. **Quatre lignes au lieu de deux.** Zoé apparaît aussi sur T2, et Karim sur T1.

![Zoé et Karim reliés à l'équipe du matin, elle-même reliée aux machines T1 et T2 : quatre chemins possibles au lieu de deux](img/nor-ex-fantomes.svg)

**Sur le schéma.**

- **À gauche.** Qui est dans quelle équipe.
- **À droite.** Quelle équipe utilise quelle machine.
- **Interprétation.** Tous les chemins passent par « matin ». On ne sait plus qui va avec quelle machine.

2. **Il manquait equipe → employe, ou equipe → machine.** Aucune des deux n'est vraie. Le bon découpage suit employe → equipe et employe → machine : la colonne commune est l'employé.

:::: calcul Compter les lignes fausses
- [3] Dans `R1`, l'équipe a $e$ lignes. Dans `R2`, elle en a $e$ aussi. La jointure forme toutes les paires : $J = e \times e = e^2$.
- [4] Les vraies lignes sont au nombre de $e$. Les fausses sont donc $f = e^2 - e = e\,(e - 1)$.
- [1] Pour $e = 8$ :

  $$f = 8 \times 7 = 56 \text{ lignes fausses}$$

::::

**Interprétation.** On perd de l'information en obtenant **plus** de lignes : 64 au lieu de 8. Ajouter `DISTINCT` n'y change rien.

## Exercice 6 — Un prof par matière et par élève

**Difficulté : 4/5**

**Énoncé.** Dans un centre de soutien, chaque prof enseigne une seule matière. Un élève a un seul prof par matière. La table est `suivi(eleve, matiere, prof)`.

1. Écrivez les deux dépendances et trouvez les deux clés candidates.
2. La table est-elle en 3FN ? En FNBC ?
3. On coupe en `enseigne(prof, matiere)` et `suit(eleve, prof)`. Perd-on des lignes ?
4. Quelle règle la base ne sait-elle plus vérifier seule ?

**Solution**

1. **(eleve, matiere) → prof et prof → matiere.** Les clés sont (eleve, matiere) et (eleve, prof).
2. **En 3FN, oui.** Toutes les colonnes font partie d'une clé, donc aucune colonne hors clé ne pose problème. **En FNBC, non :** « prof » est à gauche d'une flèche sans être une clé.
3. **Non.** La colonne commune, prof, détermine la matière. Le théorème de Heath s'applique.
4. **« Un seul prof par matière et par élève ».** On peut maintenant inscrire Léa avec deux profs de français. Aucune des deux tables ne le voit.

**Que choisir ?** Si cette règle compte, on garde la 3FN et on accepte de répéter la matière. Sinon, on coupe. C'est un choix de métier, à écrire dans la documentation.

## Exercice 7 — Les mesures des capteurs (exercice pivot : maintenance des machines)

**Difficulté : 5/5**

**Énoncé.** Un atelier enregistre les températures de ses machines. Chaque ligne contient l'instant, la valeur et quatre renseignements sur le capteur : son numéro, son nom, son unité et son emplacement. On peut sortir les trois derniers dans une table `capteur`.

**Rappel.** Dans le cours [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md), un capteur envoie des mesures en continu.

1. Dans une table de $n$ lignes, $y$ colonnes dépendent de $x$ colonnes, qui prennent $d$ valeurs différentes. Démontrez le nombre de cases économisées par le découpage.
2. Avec $m$ mesures par capteur, à partir de quel $m$ le découpage est-il gagnant ?
3. Quelle part des cases économise-t-on pour 10 mesures, puis pour une journée à une mesure par minute ?
4. Le tableau de bord recopie quand même le nom du capteur. Est-ce une faute ?

**Solution**

::: demonstration

**Données.** Une table de $n$ lignes. $X$ compte $x$ colonnes et $d$ valeurs différentes. $Y$ compte $y$ colonnes, et $X \to Y$.

**On cherche.** Le nombre $G$ de cases économisées en sortant $Y$ dans une table à part.

**Raisonnement.** Démonstration directe : on compte les cases retirées, puis les cases ajoutées.

:::: calcul Bilan des cases
- [3] On retire $y$ colonnes sur $n$ lignes : $n\,y$ cases en moins.
- [3] La nouvelle table a une ligne par valeur de $X$, donc $d$ lignes de $x + y$ colonnes : $d\,(x + y)$ cases en plus.
- [4] L'économie est la différence des deux.
- [1] On obtient :

  $$G = n\,y - d\,(x + y)$$

::::

**Conclusion.** Le découpage économise $n\,y - d\,(x + y)$ cases (nombre de cases, sans unité).

:::

On passe aux capteurs, avec $x = 1$, $y = 3$ et $n = m\,d$.

:::: calcul Seuil et part économisée
- [3] On remplace : $G = 3\,m\,d - 4\,d = d\,(3\,m - 4)$.
- [4] L'économie est positive si $3\,m - 4 > 0$, donc si $m > 4 / 3 \approx 1{,}33$. Dès **2 mesures** par capteur, on gagne.
- [3] La table de départ a 6 colonnes, donc $6\,m\,d$ cases. La part économisée vaut :

  $$p = \frac{d\,(3\,m - 4)}{6\,m\,d} = \frac{3\,m - 4}{6\,m}$$

- [4] On sépare les deux termes du haut : $p = \dfrac{1}{2} - \dfrac{2}{3\,m}$.
- [2] Pour $m = 10$ : $p = 0{,}5 - 0{,}0667 \approx 43{,}3\ \%$.
- [1] Pour une journée, $m = 24 \times 60 = 1\,440$ :

  $$p = 0{,}5 - \frac{2}{3 \times 1\,440} \approx 49{,}95\ \%$$

::::

![Part des cases économisées selon le nombre de mesures par capteur : la courbe part de zéro à 1,33, vaut 43 pour cent à 10 mesures et s'approche de 50 pour cent](img/nor-ex-gain.svg)

**Sur le graphe.**

- **Point orange.** Le seuil, à 1,33 mesure.
- **Courbe bleue.** Elle monte vite, puis s'aplatit.
- **Ligne rouge.** La limite de 50 %, car trois colonnes sur six partent.
- **Interprétation.** Après quelques dizaines de mesures, presque tout le gain est acquis.

4. **Non, si la copie est calculée.** Un tableau de bord lit beaucoup et n'écrit jamais. Une copie lui évite une jointure. La vraie valeur reste dans `capteur`, et la copie est refaite à heure fixe. On parle de **dénormalisation**.

```python run
def saved_cells(rows, distinct, key_columns, moved_columns):
    return rows * moved_columns - distinct * (key_columns + moved_columns)


SENSORS = 10
for per_sensor in (1, 2, 10, 24 * 60):
    rows = SENSORS * per_sensor
    saved = saved_cells(rows, SENSORS, 1, 3)
    share = f"{100 * saved / (6 * rows):.2f}".replace(".", ",")
    print(f"{per_sensor} mesure(s) : {saved} cases, soit {share} %")
```

**Ce que cela représente.**

- **Données.** Dix capteurs, trois colonnes à sortir, une mesure par minute.
- **Méthode.** On applique $G = n\,y - d\,(x + y)$, puis on divise par le nombre de cases de départ.
- **Résultat.** Sur une journée, $G = 14\,400 \times 3 - 10 \times 4 = 43\,160$ cases.
- **Interprétation.** Avec une seule mesure par capteur, le découpage coûte des cases. On découpe quand même si le nom du capteur peut changer.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que veut dire client → ville ? L'inverse est-il vrai ?
2. Une table a pour clé (élève, livre). La colonne `titre` dépend du livre seul. Quelle forme normale manque ?
3. On connaît A → B et B → C. Que contient la fermeture de A ?
4. On coupe une table sur une colonne commune. Quelle condition évite les lignes inventées ?
5. Une feuille mélange outils et familles. Dans le cours [concevoir une base](concevoir-une-base.md), quel dessin aurait évité ce mélange ?

**Solution**

1. **Un client a une seule ville.** L'inverse est faux : une ville a plusieurs clients. À revoir : [La dépendance fonctionnelle](#la-dependance-fonctionnelle).
2. **La deuxième.** À revoir : [Les trois premières formes normales](#les-trois-premieres-formes-normales).
3. **A, B et C.** À revoir : [Calculer une fermeture](#calculer-une-fermeture).
4. **La colonne commune détermine tout un des deux morceaux.** À revoir : [Découper sans rien perdre](#decouper-sans-rien-perdre).
5. **Deux entités, OUTIL et FAMILLE, reliées par « classer ».** À revoir : [Entité, attribut, identifiant](concevoir-une-base.md#entite-attribut-identifiant).

## L'essentiel

- Une information écrite plusieurs fois finit par se contredire.
- Une dépendance fonctionnelle est une règle du métier. Les données peuvent la réfuter, jamais la prouver.
- Chaque colonne dépend de la clé, de toute la clé, et de rien d'autre que la clé.
- On découpe en suivant une flèche : le découpage est alors sans perte.
  - $\boldsymbol{R = R_{XY} \bowtie R_{XZ}}$ si $X \to Y$
- L'économie de cases se calcule :
  - $\boldsymbol{G = n\,y - d\,(x + y)}$
- Le prix payé n'est pas une copie du tarif : c'est un autre fait.
- Une copie peut être utile pour lire vite, si l'original reste unique.
- Image mentale : un carnet d'adresses commun, plutôt qu'une adresse recopiée sur chaque lettre.

# Récapitulatif / antisèche

| Ce que je veux faire | Méthode | Section |
|---|---|---|
| Repérer une répétition | chercher les flèches X → Y du métier | La dépendance fonctionnelle, exercice 1 |
| Vérifier la 1FN | une seule valeur par case | Exercice 2 |
| Vérifier la 2FN | aucune colonne ne dépend d'une partie de la clé | Exercice 3 |
| Vérifier la 3FN | aucun détour par une colonne hors clé | Exercice 3 |
| Trouver une clé | sa fermeture contient toutes les colonnes | Calculer une fermeture, exercice 4 |
| Découper | une table (X, Y), et X reste dans la grande | Découper une table |
| Éviter les lignes fantômes | couper sur la clé d'un des morceaux | Exercice 5 |
| Vérifier la FNBC | une clé à gauche de chaque flèche | Exercice 6 |
| Chiffrer le gain | $G = n\,y - d\,(x + y)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Sylvain Salvati, *Bases de données avancées*, cours 3, LaBRI, université de Bordeaux](https://www.labri.fr/perso/salvati/downloads/cours/bda/cours3.pdf) : découpage sans perte, forme de Boyce-Codd.
- [*Normalisation : les formes normales*, équipe pédagogique bases de données, université Lyon 1](https://perso.liris.cnrs.fr/marc.plantevit/ENS/LIF10X/CM/C10_Normalisation_2014A.pdf) : formes normales, comparaison de la 3FN et de la FNBC.
- [Jef Wijsen, *Dépendances fonctionnelles et normalisation*, université de Mons, 2023](https://web.umons.ac.be/app/uploads/sites/84/2024/06/FD3NF.pdf) : calcul de la fermeture.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [SQLite Fiddle : essayer ces tables dans le navigateur](https://sqlite.org/fiddle/)
- [Vidéos : dépendances fonctionnelles et formes normales (YouTube)](https://www.youtube.com/results?search_query=dependances+fonctionnelles+formes+normales+base+de+donnees)
