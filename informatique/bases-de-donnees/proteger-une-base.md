---
id: Timmy-INF-BDD-SECU-001
titre: Protéger une base de données, droits, injections et journal
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, sécurité, droits, rôles, injection SQL, déclencheur, mot de passe]
metiers: [Bases de données]
ordre: 4
resume: Une zone de recherche, un nom un peu étrange, et la page affiche les fiches de tout le monde. L'application n'est pas en panne, elle a obéi à un texte qu'elle n'aurait jamais dû exécuter. Ce cours montre comment fermer cette porte, donner à chacun les seuls droits utiles, et garder une trace de ce qui a changé.
---

> **Fil rouge Bases de données** · **Vient de** : [regrouper et comparer en langage de requêtes](sql-groupes-fenetres-vues.md), [transactions et accès simultanés](transactions-acces-simultanes.md) · **Sert à** : [données justes et vie privée](qualite-donnees-vie-privee.md), [sauvegarder et dimensionner](sauvegarder-dimensionner.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.02 : Assurer la sécurité des données (intégrité et confidentialité) »

**À la fin de ce cours, vous saurez :**

- donner à chaque compte les seuls droits utiles, par des rôles (exercices 1 et 2) ;
- reconnaître une injection SQL et la rendre impossible (exercice 3) ;
- limiter un compte à ses propres lignes (exercice 4) ;
- garder une trace fiable des changements (exercice 5) ;
- relire le code d'une application et ranger les mots de passe (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Plusieurs barrières, l'une derrière l'autre

Un immeuble a une porte d'entrée, des portes d'appartement et des tiroirs fermés. Si l'une cède, les autres tiennent. Une base se protège de la même façon.

![Quatre barrières emboîtées : connexion, droits, lignes, puis les données ; un journal garde la trace](img/drt-barrieres.svg)

**Sur le schéma.**

- **Connexion.** La base vérifie qui se présente.
- **Droits.** Elle vérifie la table et l'action demandées.
- **Lignes.** Elle peut encore limiter les lignes visibles.
- **Journal.** Il n'arrête personne, mais il permet de comprendre après coup.
- **Interprétation.** Chaque barrière limite les dégâts quand la précédente a cédé.

::: facile
Une base a plusieurs portes.
Chaque porte pose une question différente.
Si 1 porte cède, les autres protègent encore.
:::

## Le strict nécessaire

Un technicien consulte les machines et ajoute des interventions. Il n'efface rien. Son compte reçoit donc le droit de lire et d'ajouter, et rien d'autre. C'est le principe du **moindre privilège**.

Il protège contre la malveillance, et plus souvent contre l'erreur. Un `DELETE` lancé par mégarde est refusé, sans dégât.

::: facile
On donne à chacun les droits dont il a besoin.
On s'arrête là.
Une erreur fait alors moins de dégâts.
:::

## Quand une saisie devient un ordre

Une page demande un nom, puis cherche la fiche. Le programme colle le texte saisi dans sa requête. Si la saisie contient un morceau de SQL (*Structured Query Language*, langage de requêtes), la base l'exécute. C'est l'**injection SQL**.

![À gauche, la saisie collée est lue comme un ordre et toutes les fiches sortent ; à droite, elle est lue comme un nom et aucune ne sort](img/drt-injection.svg)

**Sur le schéma.**

- **En haut.** La même saisie étrange arrive des deux côtés.
- **À gauche.** Elle est mêlée au texte de l'ordre. La base ne peut plus les distinguer.
- **À droite.** L'ordre et la valeur voyagent séparément. La base cherche une personne qui porte ce nom bizarre, et n'en trouve pas.
- **Interprétation.** Le remède consiste à séparer, et non à filtrer les caractères.

::: facile
Une saisie est une donnée.
Elle doit rester une donnée.
On envoie l'ordre et la donnée séparément.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| compte | identité utilisée pour se connecter | `lea` |
| rôle | groupe de droits que l'on donne à des comptes | `technicien` |
| moindre privilège | donner seulement les droits utiles | lire, sans effacer |
| requête à paramètres | ordre où les valeurs sont envoyées à part | `WHERE nom = $1` |
| déclencheur | code lancé par la base quand une table change | remplir un journal |
| empreinte | résultat d'un calcul que l'on ne sait pas inverser | mot de passe rangé |

::: facile
Rôle : un paquet de droits.
Déclencheur : un réflexe de la base.
Empreinte : une trace qui permet de vérifier un mot de passe.
:::

# Les règles et les outils

## Donner des droits par des rôles

On crée le rôle, on lui donne des droits, puis on y place les comptes :

```sql
CREATE ROLE technicien;
GRANT SELECT ON machine TO technicien;
GRANT SELECT, INSERT ON intervention TO technicien;
GRANT technicien TO lea, hugo;
```

`REVOKE` retire ce que `GRANT` a donné. Quand Hugo change de métier, un seul ordre suffit : `REVOKE technicien FROM hugo;`.

L'application a, elle aussi, son compte. Ce compte ne doit être ni le propriétaire des tables, ni l'administrateur. Ainsi, une faille du programme ne permet pas de supprimer une table.

## Séparer l'ordre et les valeurs

Le code dangereux colle la saisie dans le texte :

```text
"SELECT * FROM personne WHERE nom = '" + saisie + "'"
```

Le code sûr laisse un emplacement et donne la valeur à part. Le signe dépend de l'outil : `%s`, `?` ou `$1`.

```text
execute("SELECT * FROM personne WHERE nom = %s", (saisie,))
```

Un emplacement remplace une **valeur**, jamais un nom de table ou de colonne. Pour un tri choisi par l'utilisateur, le programme compare la demande à une liste autorisée.

Un outil de correspondance entre objets et tables, ou ORM (*Object-Relational Mapping*), utilise des paramètres par défaut. La protection disparaît si l'on y écrit une requête brute par collage.

## Limiter les lignes

Un droit porte sur une table entière. Pour limiter les lignes, PostgreSQL propose des **règles de ligne** :

```sql
ALTER TABLE intervention ENABLE ROW LEVEL SECURITY;

CREATE POLICY ses_interventions ON intervention
USING (technicien = current_user);
```

La condition s'ajoute à chaque requête. Un compte sans règle qui l'autorise ne voit aucune ligne. Le propriétaire de la table et l'administrateur, eux, voient tout : une raison de plus pour que l'application utilise un autre compte.

## Garder une trace

Un déclencheur écrit dans le journal à chaque changement :

```sql
CREATE FUNCTION noter_stock() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = ''
AS $corps$
BEGIN
  INSERT INTO public.journal (compte, article, avant, apres)
  VALUES (session_user, NEW.article, OLD.quantite, NEW.quantite);
  RETURN NEW;
END;
$corps$;

CREATE TRIGGER suivi_stock
AFTER UPDATE OF quantite ON stock
FOR EACH ROW EXECUTE FUNCTION noter_stock();
```

`SECURITY DEFINER` lance la fonction avec les droits de son propriétaire. Les comptes remplissent donc le journal sans avoir le droit d'y écrire eux-mêmes. `session_user` donne le compte connecté ; `current_user` donnerait le propriétaire de la fonction.

## Ranger un mot de passe

On ne range **jamais** un mot de passe. On range son empreinte, calculée par une fonction volontairement lente, comme Argon2id ou bcrypt. On y ajoute un **sel** : une valeur au hasard, différente pour chaque compte. Deux personnes qui ont le même mot de passe ont alors deux empreintes différentes.

Pour un mot de passe tiré au hasard, avec $n$ signes possibles et $L$ caractères, l'**entropie** $b$ se compte en bits :

$$b = L \log_2 n$$

La CNIL (Commission nationale de l'informatique et des libertés) retient un niveau minimal de 80 bits pour un mot de passe utilisé seul. Douze caractères parmi 99 signes donnent 79,6 bits, et quatorze parmi 62 donnent 83,4 bits.

::: demonstration L'entropie d'un mot de passe au hasard

**Données.** Un mot de passe de $L$ caractères. Chacun est tiré au hasard parmi $n$ signes, indépendamment des autres.

**On cherche.** Le nombre de bits $b$ tel que $2^b$ soit le nombre de mots de passe possibles.

**Raisonnement.** Démonstration directe : on compte les possibilités, puis on passe au logarithme.

:::: calcul Compter, puis changer d'échelle
- [3] Chaque caractère offre $n$ choix. Les choix sont indépendants, donc ils se multiplient.
- [4] Le nombre de mots de passe vaut $K = n^L$.
- [4] On cherche $b$ tel que $2^b = n^L$. On prend le logarithme en base 2 : $b = \log_2\left(n^L\right)$.
- [1] Le logarithme d'une puissance fait descendre l'exposant :

  $$b = L \log_2 n$$

::::

**Conclusion.** L'entropie vaut $L \log_2 n$ bits. Elle est proportionnelle à la longueur.

**Source.** [CNIL, mots de passe : une nouvelle recommandation pour maîtriser sa sécurité](https://www.cnil.fr/fr/mots-de-passe-une-nouvelle-recommandation-pour-maitriser-sa-securite).

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Transactions<br/>(BAC+2)"] --> B["Index et requêtes rapides<br/>(BAC+2)"]
    B --> C["Protéger une base<br/>(BAC+2)"]
    C --> D["Bases orientées graphe<br/>(BAC+2)"]
```

Les [vues](sql-groupes-fenetres-vues.md) cachent des colonnes. Les [transactions](transactions-acces-simultanes.md) écrivent le changement et sa trace ensemble. Dans une [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), l'accès à la base se trouve à un seul endroit du code : c'est là que l'on vérifie les paramètres.

# Exemple travaillé

**Combien d'ordres faut-il pour donner ses droits à tout un atelier ?** L'atelier compte 40 techniciens, 6 planificateurs et 2 chefs.

**Étape 1, les droits par métier.** Un droit est une action sur une table.

| Rôle | `machine` | `intervention` | `ordre` | Droits |
|---|---|---|---|---|
| technicien | lire | lire, ajouter | aucun | 3 |
| planificateur | lire | lire | lire, ajouter, changer | 5 |
| chef | lire | lire, ajouter, changer | lire, ajouter, changer | 7 |

**Étape 2, compte par compte.** On additionne les droits de chacun :

$$40 \times 3 + 6 \times 5 + 2 \times 7 = 120 + 30 + 14 = 164$$

**Étape 3, avec des rôles.** Le chef reçoit les deux autres rôles, plus un droit : changer une intervention.

![48 comptes répartis en trois rôles, chaque rôle portant ses droits](img/drt-roles.svg)

**Sur le schéma.**

- **À gauche.** Les personnes, qui changent souvent.
- **Au milieu.** Les rôles, qui changent peu.
- **À droite.** Les droits, écrits une seule fois.
- **Interprétation.** Le rôle sépare deux questions : qui est cette personne, et que fait ce métier ?

Il faut 9 droits, 2 rôles donnés au rôle chef, et 48 comptes à placer : $9 + 2 + 48 = 59$ éléments au lieu de 164.

**Étape 4, un changement.** Les techniciens doivent maintenant lire les ordres. Sans rôle, on modifie 40 comptes. Avec un rôle, un seul ordre suffit : `GRANT SELECT ON ordre TO technicien;`.

```python run
ROLE_RIGHTS = {
    "technicien": {("lire", "machine"), ("lire", "intervention"),
                   ("ajouter", "intervention")},
    "planificateur": {("lire", "machine"), ("lire", "intervention"),
                      ("lire", "ordre"), ("ajouter", "ordre"),
                      ("changer", "ordre")},
    "chef": {("changer", "intervention")},
}
INCLUDED_ROLES = {"chef": ["technicien", "planificateur"]}
ACCOUNTS = {"technicien": 40, "planificateur": 6, "chef": 2}


def effective_rights(role):
    """Rights of a role, with those of the roles it contains."""
    rights = set(ROLE_RIGHTS[role])
    for included in INCLUDED_ROLES.get(role, []):
        rights |= effective_rights(included)
    return rights


one_by_one = sum(count * len(effective_rights(role))
                 for role, count in ACCOUNTS.items())
with_roles = (sum(len(rights) for rights in ROLE_RIGHTS.values())
              + sum(len(roles) for roles in INCLUDED_ROLES.values())
              + sum(ACCOUNTS.values()))
for role in ROLE_RIGHTS:
    print(role, ":", len(effective_rights(role)), "droits")
print("compte par compte :", one_by_one)
print("avec des rôles :", with_roles)
print("un technicien peut-il effacer une machine ?",
      "oui" if ("effacer", "machine") in effective_rights("technicien")
      else "non")
```

# Pièges classiques

> **Piège classique** : filtrer au lieu de séparer. **Copie fautive :** « J'enlève les apostrophes de la saisie, donc je suis protégé. » **Diagnostic :** monsieur D'Almeida disparaît, et un champ numérique n'a pas besoin d'apostrophe pour être détourné. **Correction :** des requêtes à paramètres, partout.

> **Piège n°2** : connecter l'application en administrateur. **Copie fautive :** « Comme ça, je n'ai plus d'erreur de droits. » **Diagnostic :** toute faille du programme ouvre alors la base entière. **Correction :** un compte limité aux tables et aux actions utiles.

> **Piège n°3** : cacher le bouton. **Copie fautive :** « Le bouton Supprimer est invisible pour les techniciens, donc c'est interdit. » **Diagnostic :** la demande peut partir sans le bouton. **Correction :** vérifier le droit sur le serveur, et dans la base.

> **Piège n°4** : confondre chiffrement et empreinte. **Copie fautive :** « Je chiffre les mots de passe, et je garde la clé dans la base. » **Diagnostic :** celui qui vole la base vole aussi la clé. **Correction :** une empreinte lente et salée, que personne ne sait inverser.

> **Piège n°5** : écrire le mot de passe de la base dans le code. **Copie fautive :** « Le dépôt est privé. » **Diagnostic :** l'historique garde tout, et le dépôt peut changer de mains. **Correction :** une variable d'environnement ou un coffre à secrets. Si un secret a fui, on le remplace.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui peut faire quoi ?

**Difficulté : 1/5**

**Énoncé.** On reprend les trois rôles de l'exemple travaillé. Dites si la base accepte ou refuse.

1. Léa, technicienne, ajoute une intervention.
2. Léa corrige l'intervention qu'elle vient d'ajouter.
3. Inès, planificatrice, lit les interventions.
4. Paul, chef, efface une machine.

**Solution**

1. **Accepté.** Le rôle technicien contient cet ajout.
2. **Refusé.** Ajouter et changer sont deux droits différents.
3. **Accepté.** Le droit de lire est dans son rôle.
4. **Refusé.** Aucun rôle ne permet d'effacer, même celui du chef.

**Une remarque.** Le refus du cas 2 est un choix d'organisation. S'il gêne le travail, on change le rôle, après en avoir parlé avec l'atelier.

## Exercice 2 — Le tableau de bord

**Difficulté : 2/5**

**Énoncé.** Un tableau de bord affiche le nombre d'interventions par machine. Un prestataire l'installe et demande le mot de passe de l'administrateur.

1. Que répondez-vous ?
2. Écrivez les ordres pour un rôle `tableau_de_bord`. Il ne doit pas voir le nom des techniciens.
3. Le contrat finit. Que faites-vous ?

**Solution**

1. **Non.** Le tableau de bord lit un résumé. Il n'a besoin ni d'écrire, ni de tout voir.
2. **Une vue, puis un droit sur la vue seule :**

```sql
CREATE VIEW intervention_par_machine AS
SELECT machine_id, count(*) AS nombre
FROM intervention
GROUP BY machine_id;

CREATE ROLE tableau_de_bord LOGIN;
GRANT SELECT ON intervention_par_machine TO tableau_de_bord;
```

Le mot de passe se définit à part, hors du fichier partagé.

3. **On ferme l'accès le jour même :** `ALTER ROLE tableau_de_bord NOLOGIN;`. On retire ensuite ses droits, puis le rôle.

## Exercice 3 — Trouver la faille

**Difficulté : 3/5**

**Énoncé.** Un programme de l'atelier contient ces deux lignes :

```text
execute("SELECT * FROM piece WHERE reference = '" + reference + "'")
execute("SELECT * FROM piece ORDER BY " + colonne)
```

1. Écrivez le texte reçu par la base si la référence saisie est `' OR '1'='1`.
2. Que renvoie-t-elle ?
3. Corrigez la première ligne.
4. Pourquoi la même correction ne suffit-elle pas pour la seconde ? Que faire ?

**Solution**

1. **La saisie ferme l'apostrophe et ajoute une condition :**

```sql
SELECT * FROM piece WHERE reference = '' OR '1'='1'
```

2. **Toutes les pièces**, car la seconde condition est toujours vraie.
3. **Un paramètre :** `execute("SELECT * FROM piece WHERE reference = %s", (reference,))`.
4. **Un nom de colonne n'est pas une valeur.** Un paramètre trierait selon un texte constant, donc sans effet. On compare la demande à une liste autorisée, et l'on refuse le reste.

```python run
ALLOWED_SORTS = {"référence": "reference", "stock": "quantite"}


def glued(reference):
    """Dangerous version: the input becomes part of the order."""
    return "SELECT * FROM piece WHERE reference = '" + reference + "'"


def separated(reference):
    """Safe version: the order never changes, the value is apart."""
    return "SELECT * FROM piece WHERE reference = %s", (reference,)


def sort_order(choice):
    if choice not in ALLOWED_SORTS:
        raise ValueError(f"tri refusé : {choice}")
    return "SELECT * FROM piece ORDER BY " + ALLOWED_SORTS[choice]


for value in ("P-100", "' OR '1'='1"):
    print("collé :", glued(value))
    print("séparé :", separated(value))
print(sort_order("stock"))
try:
    sort_order("quantite; suite inattendue")
except ValueError as error:
    print(error)
```

## Exercice 4 — Chacun ses interventions

**Difficulté : 3/5**

**Énoncé.** Chaque technicien doit voir seulement ses interventions. Le chef voit tout.

1. Un simple `GRANT` suffit-il ?
2. Écrivez la règle du chef, en plus de celle du cours.
3. L'application se connecte avec un seul compte, `appli`, pour tout le monde. La règle fondée sur `current_user` fonctionne-t-elle encore ?
4. Comment vérifier que la protection marche ?

**Solution**

1. **Non.** `GRANT SELECT` ouvre toute la table.
2. **Une seconde règle, pour son rôle.** Quand plusieurs règles s'appliquent, une seule suffit pour voir la ligne :

```sql
CREATE POLICY tout_pour_le_chef ON intervention
TO chef
USING (true);
```

3. **Non.** Pour la base, tout le monde s'appelle `appli`. L'application doit alors indiquer la personne au début de chaque transaction. La règle lit cette valeur :

```sql
SELECT set_config('app.technicien', $1, true);   -- $1: 'lea'

CREATE POLICY ses_lignes ON intervention
USING (technicien = current_setting('app.technicien', true));
```

Le nom passe lui aussi par un paramètre. La valeur `true` efface le réglage à la fin de la transaction. La personne suivante, sur la même connexion, n'hérite donc pas du nom de Léa.

4. **On essaie ce qui doit échouer.** Un test se connecte au nom de Léa, demande une intervention de Hugo et vérifie que le résultat est vide.

## Exercice 5 — Le journal du stock

**Difficulté : 4/5**

**Énoncé.** On utilise le déclencheur du cours. Le stock de gants vaut 10.

1. Ana en retire 3 et valide. Qu'écrit le journal ?
2. Bilal en retire 4, puis annule sa transaction. Qu'écrit le journal ?
3. L'application utilise un seul compte. Que contient la colonne `compte` ? Que proposez-vous ?
4. Qui doit pouvoir lire, changer ou effacer le journal ?

**Solution**

1. **Une ligne :** compte `ana`, article `gants`, avant 10, après 7.
2. **Rien.** Le déclencheur travaille dans la même transaction, donc sa ligne est annulée aussi.

![L'ordre change le stock, le déclencheur remplit le journal, dans une seule transaction](img/drt-ex-journal.svg)

**Sur le schéma.**

- **Cadre bleu.** Les deux écritures vont ensemble.
- **Interprétation.** Le journal décrit exactement les changements réels. Pour repérer les tentatives refusées, on consulte plutôt les messages du serveur.

3. **Toujours `appli`.** Le journal ne dit plus qui a agi. Comme à l'exercice 4, l'application indique la personne, et le déclencheur note cette valeur.
4. **Lire :** les personnes chargées du contrôle. **Changer ou effacer :** personne parmi les comptes courants. L'administrateur, lui, peut toujours le faire. Pour un suivi sensible, on copie donc le journal sur une autre machine, gérée par d'autres.

Un journal contient des noms. On fixe une durée de conservation, et on informe les personnes.

## Exercice 6 — Relire du code d'application

**Difficulté : 4/5**

**Énoncé.** Une application affiche les 200 derniers ordres avec le nom de leur client. Le code utilise un ORM :

```text
ordres = Ordre.derniers(200)
pour chaque ordre : afficher(ordre.numero, ordre.client.nom)
recherche = base.brut("SELECT * FROM ordre WHERE ref = '" + saisie + "'")
```

1. `ordre.client` lance une requête à chaque tour. Combien de requêtes au total pour la liste ?
2. Chaque aller-retour vers la base prend 2 ms. Combien de temps perd-on ?
3. Comment n'en faire qu'une ou deux ?
4. La troisième ligne est-elle sûre, puisqu'elle passe par l'ORM ?

**Solution**

1. **Deux cent une :** une pour la liste, puis une par ordre. Ce défaut s'appelle le problème **N + 1**.
2. **Environ 0,4 s**, car $201 \times 2 = 402$ ms, sans compter le travail de la base.
3. **On demande les clients en même temps**, par une [jointure](jointures-sql.md) ou par une seconde requête groupée. Tous les ORM courants ont une option pour cela. Deux requêtes prennent 4 ms d'allers-retours.
4. **Non.** La fonction `brut` transmet le texte tel quel. Il faut lui donner un paramètre.

**La leçon.** Un ORM écrit du SQL à votre place. Affichez ce SQL pendant le développement : le nombre de requêtes et les textes collés se voient tout de suite.

## Exercice 7 — Combien de temps résiste un mot de passe ? (exercice pivot : suites)

**Difficulté : 5/5**

**Énoncé.** Un voleur a copié la table des empreintes. Il essaie les mots de passe possibles un par un, dans un ordre quelconque.

Il y en a $K$, tous aussi probables, et il fait $v$ essais par seconde. Une fonction rapide permet $v = 10^{10}$ essais par seconde. Une fonction lente limite à $v = 10^4$. Ces deux vitesses sont des ordres de grandeur choisis pour l'exercice.

**Rappel.** Le cours [suites arithmétiques et géométriques](../../mathematiques/fil-1-linearite/suites-limites.md) donne la somme $1 + 2 + \dots + K = K(K + 1)/2$.

1. Démontrez le nombre moyen d'essais.
2. Un mot de passe est fait de 8 lettres minuscules au hasard. Calculez $b$, puis la durée moyenne pour chaque vitesse.
3. Même question pour 14 caractères parmi 62, avec la fonction rapide.
4. Pourquoi « Marseille2026 ! » résiste-t-il beaucoup moins que son calcul ne le dit ?

**Solution**

::: demonstration

**Données.** $K$ mots de passe possibles, tous de probabilité $1/K$. Le voleur les essaie l'un après l'autre, sans répétition.

**On cherche.** Le nombre moyen d'essais $E$.

**Raisonnement.** Démonstration directe : on calcule une moyenne sur toutes les positions possibles.

:::: calcul Moyenne des positions
- [3] Le bon mot de passe peut être à la position 1, 2, et ainsi de suite jusqu'à $K$. Chaque position a la même probabilité $1/K$.
- [4] La moyenne vaut donc $E = \dfrac{1 + 2 + \dots + K}{K}$.
- [4] On remplace la somme arithmétique : $E = \dfrac{1}{K} \times \dfrac{K(K + 1)}{2}$.
- [1] On simplifie par $K$ :

  $$E = \frac{K + 1}{2}$$

::::

**Conclusion.** Il faut en moyenne $(K + 1)/2$ essais (sans unité), soit la moitié des possibilités.

:::

La durée moyenne vaut donc $T \approx K / (2v)$, avec $K = 2^b$.

:::: calcul Huit lettres minuscules
- [3] $n = 26$ et $L = 8$.
- [2] $b = 8 \times \log_2 26 \approx 37{,}6$ bits, et $K = 26^8 \approx 2{,}09 \times 10^{11}$.
- [4] Fonction rapide : $T \approx 2{,}09 \times 10^{11} / (2 \times 10^{10}) \approx 10{,}4$ s.
- [4] Fonction lente : $T \approx 2{,}09 \times 10^{11} / (2 \times 10^{4}) \approx 1{,}04 \times 10^7$ s.
- [1] On convertit en jours, à 86 400 s par jour :

  $$T \approx 121 \text{ jours}$$

::::

La fonction lente multiplie le temps par un million. Elle laisse le temps de prévenir et de changer les mots de passe.

3. **Quatorze caractères parmi 62.** $b \approx 83{,}4$ bits. Même avec la fonction rapide, il faut environ 20 millions d'années.

![Entropie selon la longueur pour 26, 62 et 99 signes : 8 lettres donnent 38 bits, 12 caractères parmi 99 ou 14 parmi 62 atteignent environ 80 bits](img/drt-ex-bits.svg)

**Sur le graphe.**

- **Trois droites.** Plus il y a de signes possibles, plus la pente est forte.
- **Point rouge.** Huit lettres restent loin du repère.
- **Points vert et orange.** Deux façons d'arriver autour de 80 bits.
- **Interprétation.** Ajouter quelques caractères vaut un clavier plus riche.

4. **Il n'est pas tiré au hasard.** Un nom de ville, une année et un point d'exclamation forment un modèle connu. Le voleur essaie ces modèles en premier. La formule vaut seulement pour un tirage au hasard, comme celui d'un gestionnaire de mots de passe.

```python run
from math import log2

FAST, SLOW = 1e10, 1e4                 # guesses per second
DAY, YEAR = 86_400, 86_400 * 365.25


def readable(seconds):
    if seconds < DAY:
        return f"{seconds:.1f} s".replace(".", ",")
    if seconds < YEAR:
        return f"{seconds / DAY:.0f} jours"
    return f"{seconds / YEAR:.1e} ans".replace(".", ",")


for symbols, length in ((26, 8), (62, 12), (99, 12), (62, 14)):
    choices = symbols ** length
    bits = f"{length * log2(symbols):.1f}".replace(".", ",")
    print(f"{length} caractères parmi {symbols} : {bits} bits,",
          "rapide", readable(choices / 2 / FAST) + ",",
          "lente", readable(choices / 2 / SLOW))
```

**Ce que cela représente.**

- **Données.** Un nombre de signes $n$, une longueur $L$ et une vitesse $v$.
- **Méthode.** On calcule $K = n^L$, puis $T \approx K/(2v)$.
- **Résultat.** Pour huit lettres, $T \approx 10$ s ou $T \approx 121$ jours selon la fonction.
- **Interprétation.** L'utilisateur choisit $K$, le développeur choisit $v$. Les deux comptent.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi donner les droits à des rôles plutôt qu'à des personnes ?
2. Pourquoi filtrer les apostrophes ne protège-t-il pas d'une injection ?
3. Que devient la ligne du journal si la transaction est annulée ?
4. Que range-t-on à la place d'un mot de passe ?
5. Une règle de ligne filtre sur la colonne `technicien`. La table est grande. Que vérifiez-vous pour que la page reste rapide ?

**Solution**

1. **On change le rôle une seule fois pour tous.** À revoir : [Donner des droits par des rôles](#donner-des-droits-par-des-roles).
2. **La saisie reste mêlée à l'ordre.** Il faut les séparer. À revoir : [Séparer l'ordre et les valeurs](#separer-l-ordre-et-les-valeurs).
3. **Elle est annulée aussi.** À revoir : l'exercice 5.
4. **Une empreinte lente, avec un sel.** À revoir : [Ranger un mot de passe](#ranger-un-mot-de-passe).
5. **Qu'un index existe sur `technicien`**, car la condition s'ajoute à chaque requête. À revoir : [index et requêtes rapides](index-requetes-rapides.md).

## L'essentiel

- Plusieurs barrières : la connexion, les droits, les lignes, et un journal.
- Chaque compte reçoit le strict nécessaire, par un rôle.
- Une saisie passe toujours par un paramètre.
- L'application utilise un compte limité, jamais celui de l'administrateur.
- Le changement et sa trace sont dans la même transaction.
- Un mot de passe se range sous forme d'empreinte lente et salée.
- Une formule pour comparer des mots de passe tirés au hasard :
  - $\boldsymbol{b = L \log_2 n}$ bits
- Image mentale : l'immeuble. Un badge pour la porte, une clé pour l'appartement, et un registre à l'accueil.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Donner un droit à un métier | `GRANT … TO rôle` | Donner des droits par des rôles |
| Retirer un accès | `REVOKE`, puis `NOLOGIN` | Exercice 2 |
| Cacher des colonnes | une vue, et un droit sur la vue | Exercice 2 |
| Cacher des lignes | `CREATE POLICY … USING (…)` | Limiter les lignes |
| Utiliser une saisie | requête à paramètres | Séparer l'ordre et les valeurs |
| Laisser choisir un tri | liste autorisée | Exercice 3 |
| Suivre les changements | déclencheur et table de journal | Garder une trace |
| Ranger un mot de passe | Argon2id ou bcrypt, avec un sel | Ranger un mot de passe |
| Juger un mot de passe | $b = L \log_2 n$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Documentation de PostgreSQL : les droits](https://www.postgresql.org/docs/current/ddl-priv.html)
- [Documentation de PostgreSQL : les règles de ligne](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) : règles, propriétaire et administrateur.
- [Documentation de PostgreSQL : les déclencheurs en PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql-trigger.html)
- [Documentation de PostgreSQL : créer une fonction](https://www.postgresql.org/docs/current/sql-createfunction.html) : `SECURITY DEFINER` et `search_path`.
- [OWASP : éviter les injections SQL](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) : paramètres et listes autorisées.
- [OWASP : ranger les mots de passe](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) : fonctions lentes, sel et réglages.
- [CNIL : mots de passe, une nouvelle recommandation](https://www.cnil.fr/fr/mots-de-passe-une-nouvelle-recommandation-pour-maitriser-sa-securite) : entropie de 80 bits et exemples.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [ANSSI : recommandations sur l'authentification et les mots de passe](https://messervices.cyber.gouv.fr/guides/recommandations-relatives-lauthentification-multifacteur-et-aux-mots-de-passe)
- [Vidéos : injection SQL et requêtes préparées (YouTube)](https://www.youtube.com/results?search_query=injection+sql+requete+preparee+cours)
