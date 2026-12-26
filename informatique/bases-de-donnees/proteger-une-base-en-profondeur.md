---
id: Timmy-INF-BDD-PROF-001
titre: Protéger une base en profondeur, clés, traces et anonymat
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, sécurité, chiffrement, clé, journal, anonymisation, vie privée]
metiers: [Bases de données]
ordre: 9
resume: Les droits sont bien réglés, les requêtes sont préparées, et pourtant les fiches sortent. Un disque part à la benne, une copie de test traîne, un export sans noms permet de reconnaître son voisin. Ce cours montre quoi chiffrer, où ranger la clé, comment rendre un journal difficile à falsifier, et comment mesurer l'anonymat d'une table.
---

> **Fil rouge Bases de données** · **Vient de** : [protéger une base](proteger-une-base.md), [données justes et vie privée](qualite-donnees-vie-privee.md), [clés, signatures et certificats](../securite/cles-signatures-certificats.md) · **Sert à** : [réagir à un incident](../securite/reagir-a-un-incident.md), [sauvegarder et dimensionner](sauvegarder-dimensionner.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R6.Admin.05 « Administration des bases de données » ; compétence « Gérer », niveau 2, « AC24.02 : Assurer la sécurité des données (intégrité et confidentialité) »

**À la fin de ce cours, vous saurez :**

- relier chaque protection à la menace qu'elle arrête (exercice 1) ;
- changer une clé sans tout rechiffrer (exercice 2) ;
- voir ce qu'une colonne chiffrée laisse deviner (exercice 3) ;
- repérer un journal modifié (exercice 4) ;
- mesurer l'anonymat d'une table, et ses limites (exercices 5 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**Avant de commencer.** Ce cours suppose réglés les droits, les requêtes préparées et les règles de ligne. Il ajoute les barrières suivantes, pour le jour où l'une des premières cède.

# Ce que la notion représente

## Le coffre dans la maison fermée

Une maison a une clôture, une porte, une alarme et un coffre. Le voleur qui passe la clôture trouve encore trois obstacles. Si le coffre est ouvert avec la clé posée dessus, il ne sert à rien.

Une base se protège de la même façon. On suit les données sur leur trajet, et l'on cherche où elles sont **lisibles**.

![Les données voyagent de l'application au serveur, puis au disque et aux copies ; sous chaque étape, une menace et sa protection](img/prof-trajet.svg)

**Sur le schéma.**

- **Réseau.** On écoute la ligne : on chiffre la connexion.
- **Serveur.** Un administrateur curieux lit tout : on chiffre certaines colonnes avant l'envoi.
- **Disque.** On vole la machine : on chiffre le disque.
- **Copies.** Un export traîne : on retire ou on floute les données.
- **Interprétation.** Chaque barrière arrête une menace, et laisse passer les autres.

::: facile
Une seule barrière finit par céder.
On en place donc plusieurs.
Chacune arrête un danger différent.
:::

## Chiffrer ne supprime pas le secret

Chiffrer un milliard de fiches, c'est échanger un gros secret contre un petit : la **clé**. Tout dépend ensuite de l'endroit où dort cette clé.

Dans la même base que les données, elle part avec elles. On la confie donc à un **coffre de clés** : un service à part, qui ouvre pour certains programmes seulement, et qui note chaque ouverture.

::: facile
Le chiffrement cache les données.
La clé les ouvre.
On range la clé loin des données.
:::

## Retirer le nom ne suffit pas

Une table sans noms contient encore une date de naissance, un sexe et une ville. En 2000, une chercheuse a croisé la date de naissance, le sexe et le code postal. Selon elle, ces trois informations désignaient sans doute une seule personne pour 87 % des habitants des États-Unis.

On appelle **quasi-identifiants** ces colonnes banales qui, réunies, désignent une personne.

::: facile
Une date de naissance est banale.
Une ville aussi.
Ensemble, elles peuvent montrer 1 seule personne.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Chiffrement en transit | la ligne est illisible | connexion chiffrée entre l'application et la base |
| Chiffrement au repos | le disque est illisible | un disque volé |
| Clé de données | elle chiffre les fiches | une clé par table |
| Clé maîtresse | elle chiffre les clés de données | gardée dans le coffre |
| Journal d'audit | la liste de qui a lu ou changé quoi | « 9 h 12, Zoé, table paie » |
| Quasi-identifiant | une colonne qui aide à reconnaître | date de naissance |
| $k$-anonymat | chacun se confond avec au moins $k - 1$ autres | $k = 5$ |

::: facile
En transit : pendant le voyage.
Au repos : sur le disque.
Audit : la liste de qui a fait quoi.
:::

# Les règles et les outils

## Choisir le niveau de chiffrement

| Où l'on chiffre | Menace arrêtée | Ce qui reste visible |
|---|---|---|
| la connexion | l'écoute du réseau | tout, sur le serveur |
| le disque | le vol de la machine ou d'un disque | tout, dès que le serveur tourne |
| la sauvegarde | la copie perdue | rien sans la clé |
| la colonne, dans l'application | un administrateur, une copie de la base | le reste des colonnes |

Le dernier niveau est le plus fort et le plus gênant. La base ne sait plus trier, additionner ni chercher dans une colonne qu'elle ne lit pas. On le réserve donc à quelques colonnes.

## L'enveloppe : une clé qui garde d'autres clés

1. Chaque table a sa **clé de données**. Elle chiffre les fiches.
2. La **clé maîtresse**, dans le coffre, chiffre ces clés de données.
3. La base range les clés de données **chiffrées**, à côté des fiches.

Pour lire, le programme demande au coffre d'ouvrir la clé de la table. Pour changer la clé maîtresse, on rechiffre seulement les petites clés.

![La clé maîtresse reste dans le coffre ; elle ouvre trois clés de données, et chacune ouvre une table](img/prof-enveloppe.svg)

**Sur le schéma.**

- **À gauche.** Le coffre et sa clé maîtresse.
- **Au milieu.** Trois petites clés, rangées chiffrées.
- **À droite.** Les tables, bien plus lourdes.
- **Interprétation.** Jeter la petite clé d'une table rend illisibles cette table et toutes ses copies. C'est une façon d'effacer jusque dans les sauvegardes.

## Ajouter du hasard, garder une recherche

Un bon chiffrement ajoute une valeur au hasard à chaque fois. Le même texte donne alors deux résultats différents, et personne ne voit que deux fiches se ressemblent.

Comment retrouver « Durand » dans ces conditions ? On ajoute une colonne avec une **empreinte à clé** du nom. La recherche calcule la même empreinte et compare. Cette colonne permet l'égalité seulement, et laisse voir les répétitions : on la garde pour les valeurs peu répétées, comme un numéro ou un courriel.

## Un journal difficile à falsifier

Un journal rangé dans la base peut être effacé par celui qu'il accuse. Deux règles :

- on l'envoie tout de suite sur une **autre machine**, tenue par d'autres personnes ;
- on **enchaîne** les lignes. Chaque ligne contient l'empreinte de la précédente.

Modifier une ligne ancienne change son empreinte. Toutes les lignes suivantes deviennent fausses, sauf à les refaire toutes. Il suffit donc de garder ailleurs la dernière empreinte.

## Mesurer l'anonymat

On regroupe les personnes qui ont les mêmes quasi-identifiants. La taille du **plus petit** groupe donne $k$.

- Pour augmenter $k$, on **généralise** : une tranche d'âge au lieu d'une date, un département au lieu d'une ville.
- On supprime les lignes trop rares.

La CNIL (Commission nationale de l'informatique et des libertés) demande de vérifier trois choses. Peut-on isoler une personne ? Peut-on relier deux tables sur la même personne ? Peut-on déduire une information nouvelle sur elle ? Le nombre $k$ répond surtout à la première.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Protéger une base<br/>(BAC+2)"] --> C["Protéger une base<br/>en profondeur (BAC+3)"]
    B["Données justes<br/>et vie privée (BAC+2)"] --> C
    K["Clés et signatures<br/>(BAC+2)"] --> C
    C --> D["Réagir à un incident<br/>(BAC+3)"]
    C --> E["Sauvegarder et dimensionner<br/>(BAC+3)"]
```

# Exemple travaillé

**Le cabinet de kinésithérapie.** Un logiciel garde le nom, le téléphone, la date de naissance et les notes de soin de 12 000 patients. Une école demande des statistiques par âge.

**Étape 1, le trajet.** Les fiches passent par le réseau, le serveur, le disque, la sauvegarde de nuit et l'export pour l'école. Cela fait cinq endroits à protéger.

**Étape 2, les barrières générales.** On chiffre la connexion, le disque et la sauvegarde. La gêne est faible, donc on ne discute pas.

**Étape 3, la colonne sensible.** Les notes de soin sont chiffrées par l'application. Personne ne trie ni n'additionne des notes : la perte est petite.

**Étape 4, les traces.** Chaque lecture d'une fiche part sur une autre machine, en lignes enchaînées. Une alerte sonne si un compte lit plus de 200 fiches en une heure.

**Étape 5, l'export.** L'école veut des âges. On envoie un tableau de nombres par tranche de dix ans. On fusionne les tranches de moins de cinq personnes. Aucune fiche ne sort.

Le programme suivant enchaîne un petit journal, puis cherche une ligne falsifiée. Son empreinte est un jouet : en vrai, on utilise une fonction éprouvée comme SHA-256.

```python run
def seal(previous, line):
    """A teaching digest: use SHA-256 for real."""
    value = previous
    for letter in line:
        value = (value * 1000003 + ord(letter)) % (2 ** 61 - 1)
    return value


def build(lines):
    """Each seal depends on every line before it."""
    seals, last = [], 7
    for line in lines:
        last = seal(last, line)
        seals.append(last)
    return seals


def first_problem(lines, seals):
    last = 7
    for number, (line, known) in enumerate(zip(lines, seals), 1):
        last = seal(last, line)
        if last != known:
            return number
    return None


log = ["9h12 Zoé lit fiche 40", "9h15 Max lit fiche 812",
       "9h16 Max exporte 12000 fiches", "9h40 Zoé change fiche 40"]
seals = build(log)
kept_elsewhere = seals[-1]
print("journal intact :", first_problem(log, seals) is None)
forged = log.copy()
forged[2] = "9h16 Max lit fiche 813"
print("ligne modifiée, trouvée à la ligne", first_problem(forged, seals))
new_seals = build(forged)
print("tout refait, le journal semble bon :",
      first_problem(forged, new_seals) is None)
print("mais la copie extérieure le trahit :",
      new_seals[-1] != kept_elsewhere)
```

# Pièges classiques

> **Piège classique** : compter sur le disque chiffré contre un pirate. **Copie fautive :** « La base est chiffrée au repos, l'injection ne donne rien. » **Diagnostic :** le serveur allumé déchiffre pour tous ceux qui ont le droit de lire. **Correction :** le disque chiffré protège du vol de matériel, et de lui seul.

> **Piège n°2** : ranger la clé à côté. **Copie fautive :** « La clé est dans la table `parametres`. » **Diagnostic :** la copie de la base contient les fiches et la clé. **Correction :** un coffre de clés, avec ses propres droits.

> **Piège n°3** : tester avec les vraies fiches. **Copie fautive :** « Je copie la base sur mon portable, juste pour l'essai. » **Diagnostic :** les protections restent sur le serveur, les données partent. **Correction :** des fiches inventées, de même forme.

> **Piège n°4** : appeler anonyme un code. **Copie fautive :** « J'ai remplacé le nom par 4821, c'est anonyme. » **Diagnostic :** une table de correspondance ou un recoupement suffit à revenir au nom. **Correction :** c'est un pseudonyme, et la donnée reste personnelle.

> **Piège n°5** : garder des traces que personne ne lit. **Copie fautive :** « On enregistre tout, on est tranquille. » **Diagnostic :** la fuite de mars se découvre en novembre. **Correction :** quelques alertes simples, essayées une fois par mois.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle barrière ?

**Difficulté : 1/5**

**Énoncé.** Donnez la protection qui aurait limité les dégâts.

1. Un vieux disque du serveur est revendu sans être effacé.
2. Un administrateur lit les salaires de ses collègues.
3. Le wifi d'un hôtel enregistre les échanges d'un commercial.
4. Un compte volé lit 50 000 fiches en une nuit.

**Solution**

1. **Le chiffrement du disque.** Sans la clé, il ne contient que du bruit.
2. **Le chiffrement de la colonne par l'application.** Les droits ne suffisent pas : l'administrateur les règle lui-même.
3. **Le chiffrement de la connexion.**
4. **Une limite et une alerte.** Le compte avait le droit de lire. Seule la quantité est anormale.

## Exercice 2 — Changer la clé

**Difficulté : 2/5**

**Énoncé.** Une base de 2 To contient 500 tables, chacune avec une clé de données de 32 octets. Le serveur relit et rechiffre 0,5 Go/s.

1. Sans enveloppe, combien de temps pour tout rechiffrer ?
2. Avec une enveloppe, quelle quantité rechiffre-t-on quand la clé **maîtresse** change ?
3. Une clé de **données** a fuité, celle d'une table de 10 Go. Que faire, et en combien de temps ?
4. Le pirate avait déjà copié cette table. La nouvelle clé change-t-elle quelque chose pour lui ?

**Solution**

1. **4 000 s, soit 67 minutes.** $2\,000 / 0{,}5 = 4\,000$.
2. **16 000 octets.** $500 \times 32$. C'est instantané.
3. **Créer une clé, puis rechiffrer cette table** : $10 / 0{,}5 = 20$ s. Les 499 autres ne bougent pas.
4. **Non.** Sa copie s'ouvre toujours avec l'ancienne clé. Changer de clé protège l'avenir. Pour le passé, on traite l'incident et on prévient les personnes concernées.

## Exercice 3 — Ce que dit une colonne chiffrée

**Difficulté : 3/5**

**Énoncé.** Une entreprise de 1 000 personnes chiffre la colonne « service », sans hasard : le même mot donne toujours le même code. On lit `x7` 620 fois, `q2` 250 fois et `m9` 130 fois. Tout le monde sait que l'atelier compte 620 personnes, la vente 250 et les bureaux 130.

1. Que découvre-t-on, sans la clé ?
2. Une collègue a pour code `m9`. Que sait-on d'elle ?
3. Comment éviter cette fuite ?
4. Que perd-on ?

**Solution**

1. **Toute la colonne.** On compare les nombres : `x7` est l'atelier, `q2` la vente, `m9` les bureaux.
2. **Elle travaille dans les bureaux.** La clé n'a servi à rien.
3. **Avec une valeur au hasard à chaque chiffrement.** Les 1 000 codes deviennent tous différents.
4. **Les recherches et les bilans sur cette colonne.** L'application doit tout déchiffrer pour compter. Une empreinte à clé ne réglerait rien : elle montrerait les mêmes répétitions.

## Exercice 4 — Le journal retouché

**Difficulté : 3/5**

**Énoncé.** Un journal enchaîné compte 10 000 lignes. Une personne modifie la ligne 7 000.

1. À partir de quelle ligne le contrôle échoue-t-il ?
2. Cette personne a tous les droits sur la machine. Peut-elle cacher son geste ?
3. On note chaque soir la dernière empreinte sur une autre machine. Que change cette habitude ?
4. Elle supprime les 100 dernières lignes de la journée, avant le soir. Est-ce visible ?

**Solution**

1. **7 000.** Son empreinte change, et toutes celles qui suivent aussi.
2. **Oui.** Elle recalcule les 3 001 dernières empreintes. Le journal redevient cohérent.
3. **Elle ne peut plus toucher aux jours passés.** La valeur gardée ailleurs ne correspondrait plus.
4. **Non, pas par la chaîne.** Un journal coupé reste cohérent. Il faut envoyer chaque ligne tout de suite, et s'étonner d'un silence ou d'un numéro manquant.

## Exercice 5 — Quel est ce $k$ ?

**Difficulté : 4/5**

**Énoncé.** Huit patients, sans leur nom :

| Âge | Code postal | Diagnostic |
|---|---|---|
| 34 | 69003 | asthme |
| 36 | 69007 | diabète |
| 38 | 69003 | asthme |
| 52 | 69100 | grippe |
| 57 | 69120 | diabète |
| 59 | 69100 | asthme |
| 61 | 38000 | diabète |
| 66 | 38100 | diabète |

1. Que vaut $k$ avec l'âge et le code postal exacts ?
2. On garde la tranche de dix ans et le département. Formez les groupes et donnez $k$.
3. Votre voisine a 63 ans et habite Grenoble (38). Elle est dans la table. Que savez-vous d'elle ?
4. Que faire de ce groupe ?

**Solution**

1. **1.** Chaque ligne est seule de son espèce.
2. **$k = 2$.** Les trentenaires du 69 sont 3, les cinquantenaires du 69 sont 3, les sexagénaires du 38 sont 2. Le plus petit groupe décide.
3. **Elle est diabétique.** On ignore laquelle des deux lignes est la sienne, mais les deux disent la même chose. C'est une déduction, le troisième point de la CNIL.
4. **Le fusionner ou le retirer.** On peut aussi exiger plusieurs diagnostics différents dans chaque groupe.

## Exercice 6 — Relire un projet

**Difficulté : 4/5**

**Énoncé.** Un hôpital écrit : « Les données de test sont anonymisées. On remplace le nom par l'empreinte SHA-256 du numéro de sécurité sociale. L'équipe d'essai reçoit la table complète, avec la date d'entrée, la date de naissance et la commune. »

1. Le numéro compte 13 chiffres et une clé calculée. Combien de valeurs au plus ? Un ordinateur en essaie un milliard par seconde. Combien de temps pour toutes les essayer ?
2. Que vaut donc cette « anonymisation » ?
3. Même sans numéro, que reste-t-il ?
4. Proposez mieux pour des essais.

**Solution**

1. **$10^{13}$ valeurs, essayées en 10 000 s**, soit 2 h 47 min. Les numéros possibles sont en fait bien moins nombreux, car ils contiennent le mois et le département.
2. **Rien de solide.** On retrouve chaque numéro par essais. Une empreinte **à clé**, avec la clé dans un coffre, ferait un vrai pseudonyme.
3. **Trois quasi-identifiants.** Une personne connue du voisinage se retrouve avec sa commune et ses dates.
4. **Des patients inventés**, avec les mêmes formats, des cas rares et des erreurs volontaires. L'équipe teste mieux, et aucune personne réelle n'est exposée.

## Exercice 7 — Seul dans sa case (exercice pivot : probabilités)

**Difficulté : 5/5**

**Énoncé.** Une ville compte $n = 20\,000$ habitants. On publie une table avec deux colonnes, qui offrent $C$ combinaisons. Pour simplifier, chaque habitant tombe dans une case au hasard, toutes les cases ayant les mêmes chances, indépendamment des autres.

**Rappel.** Le cours [probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) montre que les probabilités d'événements indépendants se multiplient.

1. Démontrez que la probabilité d'être seul dans sa case vaut $p = \left(1 - \dfrac{1}{C}\right)^{n - 1}$.
2. On publie la date de naissance exacte et le sexe : environ $C = 36\,500 \times 2$. Combien d'habitants sont seuls ?
3. On publie l'année de naissance et le sexe : $C = 200$. Que devient ce nombre ?
4. Un responsable choisit $C = 4\,000$, « car chaque case contient 5 personnes en moyenne ». A-t-il raison d'être tranquille ?

**Solution**

1. **On regarde les autres, un par un.**

::: demonstration

**Données.** $n$ habitants, $C$ cases. Chacun tombe dans une case au hasard, avec la probabilité $\dfrac{1}{C}$ pour chaque case, indépendamment des autres.

**On cherche.** La probabilité $p$ qu'un habitant choisi soit seul dans sa case, sans unité.

**Raisonnement.** Démonstration directe : on fixe la case de cet habitant, puis on écarte tous les autres.

:::: calcul Personne d'autre dans ma case
- [3] Un autre habitant tombe dans cette case avec la probabilité $\dfrac{1}{C}$. Il l'évite avec la probabilité $1 - \dfrac{1}{C}$.
- [4] Il y a $n - 1$ autres habitants, et leurs tirages sont indépendants. Les probabilités se multiplient.
- [1] Tous l'évitent avec la probabilité :

  $$p = \left(1 - \frac{1}{C}\right)^{n - 1}$$

::::

**Conclusion.** La probabilité d'être seul vaut $(1 - 1/C)^{n-1}$ (sans unité). Elle grandit avec le nombre de cases.

:::

2. **Environ 15 200 habitants.** $p = (1 - 1/73\,000)^{19\,999} = 0{,}76$. Les trois quarts de la ville sont reconnaissables avec deux colonnes banales.

3. **Personne, en pratique.** $p$ vaut environ $3 \times 10^{-44}$. Chaque case contient 100 personnes en moyenne.

4. **Non.** $p = (1 - 1/4\,000)^{19\,999} = 0{,}0067$, donc environ 135 habitants restent seuls. La moyenne cache les petites cases. On compte la vraie taille du plus petit groupe.

![Part des habitants seuls dans leur case selon le nombre de cases : presque zéro à 200 cases, 0,7 % à 4 000, 76 % à 73 000](img/prof-ex-seul.svg)

**Sur le graphe.**

- **Axe horizontal.** Le nombre de cases est multiplié par 10 à chaque trait.
- **Point vert.** 200 cases : personne n'est seul.
- **Point orange.** 4 000 cases : 0,7 % des habitants.
- **Point rouge.** 73 000 cases : 76 %.
- **Interprétation.** Le passage est brutal. Entre une année et une date de naissance, l'anonymat disparaît.

```python run
from collections import Counter
from random import Random

PEOPLE = 20000


def alone(cells):
    return (1 - 1 / cells) ** (PEOPLE - 1)


for cells in (200, 4000, 73000):
    share = alone(cells)
    print(f"{cells} cases : {share * 100:.2f} % seuls,".replace(".", ","),
          "soit", round(PEOPLE * share), "habitants")

draw = Random(7)
for cells in (4000, 73000):
    boxes = Counter(draw.randrange(cells) for _ in range(PEOPLE))
    single = sum(1 for size in boxes.values() if size == 1)
    print(f"tirage avec {cells} cases :", single, "habitants seuls")
```

**Ce que cela représente.**

- **Données.** 20 000 habitants et $C$ combinaisons publiées.
- **Méthode.** On calcule $p = (1 - 1/C)^{n-1}$, puis $n\,p$.
- **Résultat.** $n\,p \approx 0$ pour 200 cases, $n\,p \approx 135$ pour 4 000 cases, $n\,p \approx 15\,200$ pour 73 000 cases.
- **Interprétation.** Les vraies naissances ne sont pas réparties également. Les personnes très âgées, peu nombreuses, sont encore plus exposées.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. De quoi protège un disque chiffré, et de quoi ne protège-t-il pas ?
2. Pourquoi deux étages de clés ?
3. Pourquoi ajouter du hasard au chiffrement d'une colonne ?
4. Comment lit-on $k$ dans une table ?
5. Une fuite est confirmée. Quel cours donne les gestes à faire ?

**Solution**

1. **Du vol de matériel, mais pas d'un compte volé.** À revoir : [Choisir le niveau de chiffrement](#choisir-le-niveau-de-chiffrement).
2. **Pour changer la clé maîtresse sans relire toute la base.** À revoir : [L'enveloppe](#l-enveloppe-une-cle-qui-garde-d-autres-cles).
3. **Pour cacher les répétitions.** À revoir : [Exercice 3](#exercice-3-ce-que-dit-une-colonne-chiffree).
4. **C'est la taille du plus petit groupe.** À revoir : [Mesurer l'anonymat](#mesurer-l-anonymat).
5. **Réagir à un incident.** À revoir : [réagir à un incident](../securite/reagir-a-un-incident.md).

## L'essentiel

- On suit la donnée, et l'on cherche où elle est lisible.
- La clé dort loin des données.
- Une clé maîtresse garde les petites clés.
- Le journal part ailleurs, tout de suite.
- Un code à la place du nom n'est qu'un pseudonyme.
- Une moyenne cache le plus petit groupe.
- Deux formules :
  - $\boldsymbol{k = \min(\text{taille des groupes})}$ pour l'anonymat
  - $\boldsymbol{p = (1 - 1/C)^{n-1}}$ pour la part de personnes seules
- Image mentale : le coffre dans la maison fermée.

# Récapitulatif / antisèche

| Danger | Barrière | Question à poser |
|---|---|---|
| Écoute du réseau | connexion chiffrée | est-elle obligatoire, ou seulement possible ? |
| Disque ou serveur volé | disque chiffré | où est la clé au démarrage ? |
| Administrateur curieux | colonne chiffrée par l'application | qui ouvre le coffre ? |
| Compte volé | limites et alertes | au bout de combien de fiches ? |
| Trace effacée | journal extérieur, enchaîné | qui peut l'effacer ? |
| Copie de test | fiches inventées | reste-t-il une vraie personne ? |
| Export | groupes assez grands | quelle est la taille du plus petit ? |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R6.Admin.05.
- [CNIL, l'anonymisation de données personnelles](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles) : les trois critères et les techniques.
- [CNIL, guide de la sécurité des données personnelles](https://www.cnil.fr/fr/guide-de-la-securite-des-donnees-personnelles) : chiffrement, traces, sauvegardes et essais.
- [Documentation de PostgreSQL : les options de chiffrement](https://www.postgresql.org/docs/current/encryption-options.html) : ce que chaque niveau protège, en anglais.
- [L. Sweeney, *Simple Demographics Often Identify People Uniquely* (2000)](https://dataprivacylab.org/projects/identifiability/paper1.pdf) : l'étude des 87 %, en anglais.
- [L. Sweeney, *k-anonymity: a model for protecting privacy* (2002)](https://dataprivacylab.org/dataprivacy/projects/kanonymity/kanonymity.pdf) : la définition de $k$, en anglais.

## Vidéos et liens

- [Module pgcrypto de PostgreSQL](https://www.postgresql.org/docs/current/pgcrypto.html) : chiffrer une colonne, avec ses limites.
- [Vidéos : anonymisation et pseudonymisation (YouTube)](https://www.youtube.com/results?search_query=anonymisation+pseudonymisation+donnees+personnelles+cnil)
