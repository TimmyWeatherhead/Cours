---
id: Timmy-INF-BDD-QUAL-001
titre: Données justes et vie privée, contrôler, garder, effacer
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, base de données, qualité des données, doublon, RGPD, vie privée, conservation, anonymisation]
metiers: [Bases de données, Qualité]
ordre: 5
resume: Une cliente demande qu'on efface son compte. Elle en a trois, avec trois orthographes, et le service commercial lui écrit encore six mois plus tard. Données fausses et vie privée sont un seul et même sujet, savoir ce que l'on garde et pourquoi. Ce cours montre comment mesurer la qualité d'une table, la corriger, et respecter les personnes qui sont dedans.
---

> **Fil rouge Bases de données** · **Vient de** : [normaliser une base](normaliser-une-base.md), [protéger une base](proteger-une-base.md) · **Sert à** : [entrepôt de données](entrepot-de-donnees.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Gérer », niveau 2 « Optimiser une base de données, interagir avec une application et mettre en œuvre la sécurité » ; « AC24.02 : Assurer la sécurité des données (intégrité et confidentialité) »

**À la fin de ce cours, vous saurez :**

- nommer un défaut et le mesurer en SQL (exercices 1 et 3) ;
- reconnaître une donnée personnelle (exercice 2) ;
- réunir des doublons sans rien perdre (exercice 4) ;
- fixer une durée et répondre à une demande d'effacement (exercice 5) ;
- évaluer un risque de reconnaissance et la taille d'un contrôle (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une donnée juste pour un usage

Une adresse de 2019 suffit pour une statistique par région. Elle ne suffit pas pour livrer un colis demain. La qualité se juge donc toujours **par rapport à un usage**.

On la découpe en six questions.

| Dimension | Question | Défaut typique |
|---|---|---|
| complétude | la valeur est-elle là ? | e-mail vide |
| validité | respecte-t-elle le format ? | code postal à 4 chiffres |
| exactitude | est-elle vraie ? | code valide, mais d'une autre ville |
| unicité | la personne est-elle là une seule fois ? | Durand et DURAND |
| cohérence | deux tables disent-elles la même chose ? | deux dates de naissance |
| fraîcheur | est-elle à jour ? | ancienne adresse |

::: facile
Une donnée est bonne pour un usage précis.
On vérifie qu'elle est là, au bon format, et vraie.
On vérifie aussi qu'elle est unique et à jour.
:::

## Plus on attend, plus cela coûte

Corriger une faute de frappe pendant la saisie prend trois secondes. La corriger après l'envoi de 400 courriers prend une journée. On place donc plusieurs barrières, la plus tôt possible.

![Quatre barrières de gauche à droite : formulaire, contraintes, contrôle de nuit, personne ; le coût d'une erreur augmente](img/qlt-barrieres.svg)

**Sur le schéma.**

- **Formulaire.** Une liste évite les orthographes inventées.
- **Contraintes.** La base refuse une valeur impossible, quel que soit le programme.
- **Contrôle de nuit.** Il mesure des taux et prévient quand ils bougent.
- **Interprétation.** Aucune barrière ne vérifie l'exactitude à elle seule. Il faut parfois demander à la personne.

::: facile
Une erreur corrigée tôt coûte peu.
Une erreur corrigée tard coûte cher.
On contrôle donc dès la saisie.
:::

## Derrière une ligne, une personne

Une **donnée personnelle** concerne une personne que l'on peut reconnaître, directement ou par recoupement. Un nom en est une. Un numéro de badge, une plaque ou une voix aussi.

En Europe, le **RGPD** (règlement général sur la protection des données) fixe les règles. Son idée centrale tient en une phrase : on dit pourquoi on collecte, on prend le nécessaire, et on efface ensuite.

::: facile
Une donnée personnelle parle d'une personne reconnaissable.
On explique pourquoi on la demande.
On l'efface ensuite.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| doublon | deux lignes pour la même personne ou le même objet | Durand et DURAND |
| finalité | but précis et annoncé d'une collecte | livrer une commande |
| minimisation | ne prendre que le nécessaire pour ce but | pas de date de naissance pour livrer |
| pseudonymiser | remplacer le nom par un code, avec une clé à part | client A3F9 |
| anonymiser | rendre toute reconnaissance impossible, sans retour | 412 clients à Lyon |
| registre | liste des traitements de données personnelles | paie, badges, clients |

::: facile
Finalité : le but de la collecte.
Pseudonyme : un code à la place du nom.
Anonyme : la personne est impossible à retrouver.
:::

# Les règles et les outils

## Refuser à l'entrée

Les [contraintes](bases-relationnelles-sql.md) travaillent pour vous, jour et nuit :

```sql
CREATE TABLE client (
    id          bigint PRIMARY KEY,
    nom         text NOT NULL CHECK (nom <> ''),
    email       text CHECK (email LIKE '%_@_%._%'),
    code_postal text CHECK (code_postal ~ '^[0-9]{5}$'),
    mis_a_jour  date NOT NULL
);

CREATE UNIQUE INDEX un_client_par_email ON client (lower(email));
```

Un code postal est un texte : le nombre 01000 deviendrait 1000. Une règle trop sévère a aussi un prix. Si la case est obligatoire et que la personne n'a pas la réponse, elle inventera. Mieux vaut une case vide qu'une valeur fausse.

## Mesurer chaque nuit

```sql
SELECT count(*)                                AS lignes,
       round(100.0 * count(email) / count(*), 1) AS email_rempli,
       count(email) - count(DISTINCT lower(trim(email))) AS en_trop
FROM client;
```

`count(email)` ignore les cases vides, `count(*)` compte tout. On garde ces taux chaque jour. Un taux qui passe de 98 % à 91 % en une nuit signale souvent un programme modifié la veille.

## Additionner les défauts

Chaque colonne est juste à 98 %. Est-ce une bonne table ? Tout dépend de la répartition des défauts.

::: demonstration La part de lignes entièrement justes

**Données.** Une table de $k$ colonnes. La part de lignes en défaut dans la colonne $i$ est $p_i$.

**On cherche.** Un encadrement de la part $J$ de lignes sans aucun défaut.

**Raisonnement.** Démonstration directe : on compte la part $D$ de lignes ayant au moins un défaut, avec $J = 1 - D$.

:::: calcul Encadrer les lignes en défaut
- [3] Une ligne qui a plusieurs défauts est comptée plusieurs fois dans la somme, donc $D \leq p_1 + p_2 + \dots + p_k$.
- [4] Les lignes en défaut dans une seule colonne font partie de $D$, donc $D \geq \max(p_1, \dots, p_k)$.
- [1] Avec $J = 1 - D$, on obtient :

  $$1 - (p_1 + \dots + p_k) \leq J \leq 1 - \max(p_1, \dots, p_k)$$

::::

**Conclusion.** Pour dix colonnes à 2 % de défauts, la part de lignes justes est entre 80 % et 98 %.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT (Massachusetts Institute of Technology), 2018, p. 793](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : inégalité de Boole.

:::

On annonce donc **le taux de lignes utilisables**, et non la moyenne des colonnes.

## Trouver les doublons

On compare après un nettoyage : minuscules, espaces, accents, format du téléphone. Une égalité stricte sur l'e-mail nettoyé est sûre, ou presque. Un nom proche donne seulement un soupçon. Deux personnes peuvent s'appeler Marie Petit dans la même ville : une personne tranche.

## Les règles de la vie privée

Le RGPD demande notamment :

- **un but** précis, annoncé avant la collecte ;
- **une base légale** : consentement, contrat, obligation légale, intérêts vitaux, mission d'intérêt public ou intérêt légitime ;
- **le nécessaire**, et rien de plus ;
- **une durée** de conservation ;
- **une protection** adaptée au risque ;
- **des droits** pour les personnes : consulter, corriger, effacer, s'opposer, récupérer ses données.

On répond à une demande dans un délai d'un mois, que l'on peut prolonger dans certains cas. Une fuite qui présente un risque se déclare à la **CNIL** (Commission nationale de l'informatique et des libertés), si possible en 72 heures.

Les amendes les plus fortes atteignent 20 millions d'euros ou 4 % du chiffre d'affaires mondial, le plus élevé des deux.

Ce cours donne les repères d'un développeur. Une décision réelle se prend avec la personne chargée de la protection des données.

## Donner une fin à chaque donnée

![Quatre étapes : collecte, usage courant, archive, puis suppression ou données anonymes ; chaque passage a une durée](img/qlt-vie.svg)

**Sur le schéma.**

- **Usage courant.** Les personnes du service y accèdent.
- **Archive.** Seulement si une loi ou un litige possible le justifie. Peu de personnes y accèdent.
- **Suppression.** Un programme l'applique à la date prévue.
- **Interprétation.** Une durée écrite dans un document, et appliquée nulle part, ne protège personne.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Normaliser une base<br/>(BAC+2)"] --> C["Données justes et vie privée<br/>(BAC+2)"]
    B["Protéger une base<br/>(BAC+2)"] --> C
    C --> D["Entrepôt de données<br/>(BAC+3)"]
```

[Normaliser](normaliser-une-base.md) évite d'écrire deux fois la même information. [Protéger](proteger-une-base.md) limite qui la lit. Ce cours vérifie qu'elle est juste, et qu'on a le droit de la garder. Un [entrepôt](entrepot-de-donnees.md) recopie ensuite les bonnes données, et aussi les fautes.

# Exemple travaillé

**Combien de clients peut-on vraiment contacter ?** Voici huit lignes d'une table.

| id | nom | e-mail | code postal |
|---|---|---|---|
| 1 | Durand | durand@exemple.fr | 13001 |
| 2 | Petit | petit@exemple.fr | *(vide)* |
| 3 | Moreau | moreau.exemple.fr | 69003 |
| 4 | DURAND | Durand@exemple.fr | 13001 |
| 5 | Leroy | *(vide)* | 31000 |
| 6 | Roux | roux@exemple.fr | 1300 |
| 7 | Petit | p.petit@exemple.fr | 75011 |
| 8 | Blanc | blanc@exemple.fr | 13008 |

**Étape 1, chaque colonne.** L'e-mail est rempli 7 fois sur 8. Il est valide 6 fois : la ligne 3 n'a pas de « @ ». Le code postal est valide 6 fois aussi. Chaque colonne est donc juste à $6/8 = 75\,\%$.

**Étape 2, les lignes.** Les défauts touchent les lignes 2, 3, 5 et 6. Il reste quatre lignes justes :

$$J = \frac{4}{8} = 50\,\%$$

C'est la valeur la plus basse de l'encadrement : $1 - 0{,}25 - 0{,}25 = 0{,}5$.

![Deux tableaux de huit lignes : les mêmes défauts dispersés laissent 4 lignes justes, réunis ils en laissent 6](img/qlt-lignes.svg)

**Sur le schéma.**

- **À gauche.** Nos données : chaque défaut abîme une ligne différente.
- **À droite.** Autant de défauts, réunis sur deux lignes.
- **Interprétation.** Le même taux par colonne donne 50 % ou 75 % de lignes utilisables.

**Étape 3, les doublons.** En minuscules, les e-mails 1 et 4 sont égaux. Il reste **trois clients** joignables par les deux moyens : Durand, P. Petit et Blanc. Les deux « Petit » ont des e-mails différents : on ne les réunit pas.

```python run
import re

CLIENTS = [
    (1, "durand@exemple.fr", "13001"),
    (2, "petit@exemple.fr", None),
    (3, "moreau.exemple.fr", "69003"),
    (4, "Durand@exemple.fr", "13001"),
    (5, None, "31000"),
    (6, "roux@exemple.fr", "1300"),
    (7, "p.petit@exemple.fr", "75011"),
    (8, "blanc@exemple.fr", "13008"),
]


def valid_email(text):
    return bool(text and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", text))


def valid_code(text):
    return bool(text and re.fullmatch(r"[0-9]{5}", text))


def percent(count):
    return f"{100 * count / len(CLIENTS):.1f} %".replace(".", ",")


emails = sum(valid_email(email) for _, email, _ in CLIENTS)
codes = sum(valid_code(code) for _, _, code in CLIENTS)
good = [c for c in CLIENTS if valid_email(c[1]) and valid_code(c[2])]
people = {email.strip().lower() for _, email, _ in good}
print("e-mails valides :", percent(emails))
print("codes valides :", percent(codes))
print("lignes justes :", percent(len(good)))
print("clients distincts :", len(people))
```

# Pièges classiques

> **Piège classique** : confondre valide et vrai. **Copie fautive :** « L'e-mail a le bon format, il est donc correct. » **Diagnostic :** `aaa@aaa.fr` passe aussi. **Correction :** envoyer un message de confirmation.

> **Piège n°2** : rendre toutes les cases obligatoires. **Copie fautive :** « Ainsi, la table sera complète. » **Diagnostic :** on récolte des dates au 01/01/1900 et des téléphones 0000000000. **Correction :** n'exiger que le nécessaire, accepter « inconnu ».

> **Piège n°3** : croire qu'un code suffit. **Copie fautive :** « J'ai remplacé les noms par des numéros, les données sont anonymes. » **Diagnostic :** la table de correspondance existe, et la date de naissance suffit souvent. **Correction :** parler de données **pseudonymes**, toujours protégées par le RGPD.

> **Piège n°4** : oublier les copies. **Copie fautive :** « `DELETE` exécuté, la demande est traitée. » **Diagnostic :** il reste les exports, les journaux, l'entrepôt et les sauvegardes. **Correction :** une liste des endroits, et les effacements rejoués après toute restauration.

> **Piège n°5** : tester avec de vraies personnes. **Copie fautive :** « J'ai copié la base des clients sur mon portable pour essayer. » **Diagnostic :** un portable volé devient une fuite. **Correction :** des données inventées, avec les mêmes formats et les mêmes pièges.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel défaut ?

**Difficulté : 1/5**

**Énoncé.** Nommez la dimension touchée.

1. Une pièce pèse « 12 » dans une table et « 12,4 » dans une autre.
2. Le téléphone contient « voir Paul ».
3. Le client a déménagé il y a deux ans.
4. Le même fournisseur apparaît sous « SARL Martin » et « Martin SARL ».
5. Le code postal 69003 est noté pour une personne qui habite à Lille.

**Solution**

1. **Cohérence.** Deux tables se contredisent.
2. **Validité.** Ce n'est pas un numéro.
3. **Fraîcheur.** La valeur a été vraie.
4. **Unicité.** Un seul fournisseur, deux lignes.
5. **Exactitude.** Le format est bon, la valeur est fausse.

## Exercice 2 — Donnée personnelle ?

**Difficulté : 2/5**

**Énoncé.** Dites si la donnée est personnelle.

1. La température d'un four.
2. L'heure de passage d'un badge numéroté.
3. « 412 clients à Lyon. »
4. Le nombre de pièces ratées par opérateur, avec un code à la place du nom.
5. L'adresse `contact@exemple.fr` d'une entreprise.

**Solution**

1. **Non**, tant qu'on ne la relie pas à la personne qui conduit le four.
2. **Oui.** Le numéro mène à une personne.
3. **Non.** Le groupe est grand et personne n'est reconnaissable.
4. **Oui.** Le code se retrouve, ne serait-ce qu'avec le planning. De plus, suivre des salariés demande de les informer avant.
5. **En général non.** `marie.petit@exemple.fr` en serait une.

## Exercice 3 — Dix colonnes à 98 %

**Difficulté : 3/5**

**Énoncé.** Une table a dix colonnes, chacune juste à 98 %.

1. Encadrez la part de lignes entièrement justes.
2. On suppose les défauts indépendants d'une colonne à l'autre. Quelle est cette part ?
3. On mesure 97 %. Que peut-on en déduire ?

**Solution**

1. **Entre 80 % et 98 %**, car $1 - 10 \times 0{,}02 = 0{,}8$ et $1 - 0{,}02 = 0{,}98$.
2. **Environ 82 %**, car les probabilités se multiplient : $0{,}98^{10} \approx 0{,}817$.
3. **Les défauts sont presque tous sur les mêmes lignes.** Une cause commune est probable : un ancien import, un poste de saisie, une agence. On cherche ce que ces 3 % de lignes ont en commun.

## Exercice 4 — Réunir deux fiches

**Difficulté : 3/5**

**Énoncé.** Les fiches 1 et 4 désignent la même cliente. Chacune a des commandes.

1. Pourquoi ne pas supprimer simplement la fiche 4 ?
2. Écrivez les ordres SQL.
3. Les deux fiches ont des téléphones différents. Lequel garder ?

**Solution**

1. **Ses commandes seraient perdues, ou la suppression refusée** par la clé étrangère.
2. **On déplace, on note, puis on supprime**, dans une seule [transaction](transactions-acces-simultanes.md) :

```sql
BEGIN;
UPDATE commande SET client_id = 1 WHERE client_id = 4;
INSERT INTO fusion (garde_id, retire_id, date_fusion)
VALUES (1, 4, current_date);
DELETE FROM client WHERE id = 4;
COMMIT;
```

3. **Le plus récemment confirmé**, et non le plus récemment écrit : un import peut réécrire une vieille valeur. Dans le doute, on demande à la cliente.

La table `fusion` permet de retrouver l'ancien numéro, imprimé sur une facture ou un colis.

## Exercice 5 — « Effacez-moi »

**Difficulté : 4/5**

**Énoncé.** Une cliente demande l'effacement de ses données. La base contient son compte, ses préférences publicitaires, une facture de l'an dernier et un avis publié.

1. Que faire en premier ?
2. Que fait-on de chaque élément ?
3. Une sauvegarde de la semaine dernière contient encore tout. Que faire ?
4. Comment prouver plus tard que la demande a été traitée ?

**Solution**

1. **Vérifier que la demande vient bien d'elle**, sans réclamer plus de données que nécessaire, et noter la date. Le délai d'un mois commence à la réception.
2. **Chaque but a sa réponse :**
   - compte et préférences : on efface ;
   - facture : on la garde, car la loi impose sa conservation, dans une archive à accès limité ;
   - avis : on l'efface, ou on retire tout ce qui permet de la reconnaître.
3. **On n'ouvre pas la sauvegarde pour la modifier.** Elle disparaît à sa date prévue. On garde la liste des numéros effacés. Après une restauration, on rejoue cette liste avant de rouvrir le service.
4. **Un journal court :** numéro de la demande, date, éléments effacés, éléments gardés et raison. Sans recopier les données effacées.

## Exercice 6 — Reconnaître une personne sans son nom

**Difficulté : 4/5**

**Énoncé.** Un fichier « anonyme » contient la commune, le sexe et la date de naissance. La commune compte 20 000 habitants. On suppose les naissances réparties au hasard sur 80 ans de 365 jours.

1. Combien de combinaisons « sexe et date » existe-t-il ?
2. Quelle est la probabilité qu'un habitant soit seul dans la sienne ?
3. On remplace la date par le mois et l'année, puis par l'année seule. Combien d'habitants par combinaison ?
4. Le groupe compte 125 personnes, et toutes ont la même maladie. Le fichier protège-t-il ?

**Solution**

1. **58 400**, car $2 \times 80 \times 365 = 58\,400$.
2. **Environ 71 %.** Chacun des 19 999 autres doit tomber ailleurs :

$$\left(1 - \frac{1}{58\,400}\right)^{19\,999} \approx 0{,}71$$

3. **Environ 10, puis 125**, car $20\,000/(2 \times 80 \times 12) \approx 10$ et $20\,000/(2 \times 80) = 125$.

![Trois cadres : une personne seule avec la date de naissance, une dizaine avec le mois, 125 avec l'année](img/qlt-ex-reperage.svg)

**Sur le schéma.**

- **À gauche.** La date complète isole souvent une seule personne.
- **À droite.** L'année seule la fond dans un groupe.
- **Interprétation.** Donner moins de détail protège mieux que retirer le nom.

4. **Non.** Savoir que votre voisin est dans le groupe suffit pour connaître sa maladie. Un grand groupe est nécessaire, mais pas suffisant. Il faut aussi que les réponses y soient variées.

## Exercice 7 — Combien de lignes contrôler ? (exercice pivot : loi binomiale)

**Difficulté : 5/5**

**Énoncé.** On relit au hasard $n$ lignes d'une très grande table. Une part $p$ des lignes est en défaut.

**Rappel.** Le cours [probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) montre que la probabilité de ne voir aucun défaut est $(1 - p)^n$.

1. On relit 100 lignes sans trouver de défaut. Peut-on affirmer que moins de 1 % des lignes sont en défaut ?
2. Démontrez que $n = 3/p$ lignes suffisent pour que cette probabilité passe sous 5 %.
3. Donnez le plus petit $n$ exact pour $p = 5\,\%$, 1 % et 0,5 %.
4. On trouve un défaut à la dixième ligne. Que faire ?

**Solution**

1. **Non.** Avec 1 % de défauts, on n'en verrait aucun dans $0{,}99^{100} \approx 37\,\%$ des contrôles. C'est bien trop fréquent pour conclure.

::: demonstration

**Données.** Une part de défauts $p$, avec $0 < p < 1$, et $n$ lignes tirées au hasard, de façon indépendante.

**On cherche.** Un nombre de lignes $n$ tel que $(1 - p)^n \leq 0{,}05$.

**Raisonnement.** Démonstration directe : on majore la probabilité par une exponentielle plus simple.

:::: calcul Taille du contrôle
- [3] La courbe du logarithme est sous sa tangente en 1, donc $\ln(1 - p) \leq -p$.
- [4] On multiplie par $n$, positif : $\ln\left((1 - p)^n\right) \leq -np$.
- [4] On prend l'exponentielle, fonction croissante : $(1 - p)^n \leq e^{-np}$.
- [2] On remplace $n$ par $3/p$ : $e^{-np} = e^{-3} \approx 0{,}0498$.
- [1] La condition est donc remplie :

  $$n \geq \frac{3}{p}$$

::::

**Conclusion.** Relire $3/p$ lignes sans défaut permet d'écarter une part de défauts égale à $p$, avec 5 % de risque d'erreur.

:::

3. **59, 299 et 598 lignes.** On prend l'entier au-dessus de $\ln 0{,}05/\ln(1 - p)$. La règle simple donne 60, 300 et 600 : elle est très proche, et du bon côté.

![La probabilité de ne voir aucun défaut baisse avec le nombre de lignes ; pour 1 % de défauts elle passe sous 5 % à 299 lignes](img/qlt-ex-echantillon.svg)

**Sur le graphe.**

- **Courbe verte.** Un défaut fréquent se voit vite.
- **Courbe bleue.** Un défaut rare demande un long contrôle.
- **Ligne rouge.** Le risque que l'on accepte.
- **Interprétation.** Ne rien trouver ne prouve pas l'absence de défaut. Cela donne une limite, qui dépend de $n$.

4. **On ne s'arrête pas pour autant.** On termine le contrôle prévu, on compte les défauts, puis on cherche leur cause. Choisir $n$ après avoir vu les résultats fausserait la conclusion.

```python run
from math import ceil, log


def lines_to_check(rate, risk=0.05):
    """Smallest sample that would miss every defect with this risk."""
    return ceil(log(risk) / log(1 - rate))


def in_percent(value, digits=1):
    return f"{100 * value:.{digits}f} %".replace(".", ",")


print("100 lignes, 1 % de défauts :", in_percent(0.99 ** 100, 0))
for rate in (0.05, 0.01, 0.005):
    size = lines_to_check(rate)
    assert (1 - rate) ** size <= 0.05 < (1 - rate) ** (size - 1)
    print(f"défauts {in_percent(rate)} : {size} lignes,",
          f"règle simple {round(3 / rate)}")
print("seul dans sa combinaison :",
      in_percent((1 - 1 / 58_400) ** 19_999, 0))
```

**Ce que cela représente.**

- **Données.** Une part de défauts $p$ que l'on veut écarter, et un risque de 5 %.
- **Méthode.** On relit $n = 3/p$ lignes tirées au hasard dans toute la table.
- **Résultat.** Pour écarter 1 % de défauts, $n = 300$.
- **Interprétation.** Les lignes doivent être tirées au hasard. Relire les 300 premières ne dit rien des autres.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence entre une valeur valide et une valeur exacte ?
2. Cinq colonnes ont chacune 3 % de défauts. Encadrez la part de lignes justes.
3. Une base sans les noms, avec un code par personne, est-elle anonyme ?
4. Combien de lignes sans défaut faut-il relire pour écarter 2 % de défauts ?
5. Pourquoi réunir deux fiches dans une seule transaction, et quel cours l'explique ?

**Solution**

1. **Valide : le format est bon. Exacte : la valeur est vraie.** À revoir : [Une donnée juste pour un usage](#une-donnee-juste-pour-un-usage).
2. **Entre 85 % et 97 %**, car $1 - 5 \times 0{,}03 = 0{,}85$. À revoir : [Additionner les défauts](#additionner-les-defauts).
3. **Non, elle est pseudonyme.** À revoir : [Le vocabulaire](#le-vocabulaire) et l'exercice 6.
4. **Cent cinquante**, car $3/0{,}02 = 150$. À revoir : l'exercice 7.
5. **Une panne au milieu laisserait des commandes sans fiche ou deux fiches à moitié réunies.** À revoir : [transactions et accès simultanés](transactions-acces-simultanes.md).

## L'essentiel

- La qualité se juge pour un usage, en six dimensions.
- On contrôle dès la saisie, puis chaque nuit.
- On annonce le taux de lignes utilisables, et non celui des colonnes.
- Une donnée personnelle a un but, une base légale et une date de fin.
- Remplacer un nom par un code ne rend pas anonyme.
- Effacer concerne aussi les exports, les journaux et les sauvegardes.
- Deux formules pour contrôler :
  - $\boldsymbol{1 - (p_1 + \dots + p_k) \leq J \leq 1 - \max p_i}$ pour les lignes justes
  - $\boldsymbol{n = \dfrac{3}{p}}$ pour la taille d'un contrôle
- Image mentale : le réfrigérateur. On sait ce qu'il contient, on lit les dates, on jette à temps.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Refuser une valeur impossible | `NOT NULL`, `CHECK`, `UNIQUE` | Refuser à l'entrée |
| Mesurer les cases vides | `count(email)` comparé à `count(*)` | Mesurer chaque nuit |
| Juger une table entière | $1 - \sum p_i \leq J \leq 1 - \max p_i$ | Additionner les défauts |
| Réunir deux fiches | déplacer, noter, supprimer | Exercice 4 |
| Répondre à une demande | un mois, élément par élément | Exercice 5 |
| Publier sans reconnaître | grands groupes, moins de détail | Exercice 6 |
| Choisir un échantillon | $n = 3/p$, au hasard | Exercice 7 |

# Ressources et liens

## Sources du cours

- [CNIL, RGPD chapitre 2 : les principes](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2) : but, minimisation, durée et base légale.
- [CNIL, RGPD chapitre 3 : les droits des personnes](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3) : délai d'un mois.
- [CNIL, RGPD chapitre 4 : les responsabilités](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4) : registre et déclaration en 72 heures.
- [CNIL, RGPD chapitre 8 : les sanctions](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre8)
- [CNIL, les durées de conservation des données](https://www.cnil.fr/fr/les-durees-de-conservation-des-donnees)
- [CNIL, l'anonymisation de données personnelles](https://www.cnil.fr/fr/lanonymisation-de-donnees-personnelles)
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Vidéos : qualité des données et RGPD pour développeurs (YouTube)](https://www.youtube.com/results?search_query=RGPD+developpeur+base+de+donnees+qualite)
