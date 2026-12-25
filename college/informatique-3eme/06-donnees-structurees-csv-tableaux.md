---
id: Timmy-NSI-3EM-DON-006
titre: Données structurées : tableaux et fichiers CSV
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, données, tableau, CSV, ligne, colonne, cellule, tri, filtre, tableur]
ordre: 6
resume: Une liste de courses, un carnet de notes, un relevé de température : dès que l'on a beaucoup d'informations, on les range dans un tableau. Ce cours montre comment nommer une case, écrire une formule de tableur, trier sans tout mélanger, filtrer, et enregistrer le tout dans un fichier que tous les logiciels savent lire.
---

> **Fil rouge 4 (données et hasard) et 5 (logique et algorithmique)** · **Vient de** : [de Scratch à Python](05-scratch-vers-python.md), [texte, images et sons](02-encodage-texte-images-sons.md) · **Sert à** : [recherche et tri](07-recherche-tri-algorithmes.md), [statistiques](../mathematiques-3eme/08-statistiques.md), [objets communicants](../technologie-3eme/08-objets-communicants-iot.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · structuration et traitement des données : données structurées, fichier CSV, calculs, filtre et tri dans un tableur

**À la fin de ce cours, vous saurez :**

- lire et écrire un tableau, avec l'adresse de chaque case (exercices 1 et 2) ;
- écrire une formule de tableur et la recopier (exercice 3) ;
- trier et filtrer sans abîmer les données (exercices 4 et 5) ;
- prévoir la taille d'un fichier de mesures (exercice 6) ;
- tirer une décision d'un tableau (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Refaites les tableaux dans un tableur : c'est là que l'on apprend.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une ligne par chose, une colonne par question

Vous notez la météo de la semaine. Chaque jour, vous répondez aux deux mêmes questions : quelle température ? combien de pluie ? Un tableau range ces réponses.

![Tableau de la météo : colonnes A jour, B température, C pluie ; la ligne 4, mercredi, est colorée, la colonne B aussi, et la cellule B4 contient 11](img/donnees-tableau.svg)

**Sur le schéma.**

- **Ligne verte.** Tout ce que l'on sait du mercredi. On l'appelle un **enregistrement**.
- **Colonne bleue.** Toutes les températures. Son titre, en haut, s'appelle un **descripteur**.
- **Interprétation.** La **cellule** B4 est au croisement de la colonne B et de la ligne 4. Elle contient 11.

C'est comme la bataille navale : une lettre, puis un nombre.

::: facile
1 ligne décrit 1 jour.
1 colonne répond à 1 question.
1 case s'appelle une **cellule**.
B4 veut dire : colonne B, ligne 4.
:::

## Trier : changer l'ordre

Trier, c'est ranger les lignes dans un nouvel ordre : du plus froid au plus chaud, ou de A à Z. Toutes les lignes restent là. Seule leur place change.

Chaque ligne se déplace **en entier**. La pluie du mercredi doit suivre le mercredi.

::: facile
Trier, c'est changer l'ordre.
Toutes les lignes sont encore là.
La ligne entière se déplace.
:::

## Filtrer : cacher ce qui n'intéresse pas

Sur un site de vêtements, vous cochez « taille 38 ». Les autres articles disparaissent de l'écran, mais ils existent toujours. C'est un **filtre** : il garde les lignes qui répondent oui à une question.

![Trois versions du tableau : l'original, le tableau trié du plus froid au plus chaud, et le tableau filtré avec seulement les deux jours sans pluie](img/donnees-tri-filtre.svg)

**Sur le schéma.**

- **Au milieu.** Trié : cinq lignes, dans un autre ordre.
- **À droite.** Filtré : deux lignes, les jours sans pluie.
- **Interprétation.** Le tri répond à « qui est premier ? ». Le filtre répond à « qui est concerné ? ».

::: facile
Filtrer, c'est poser une question.
On garde les lignes qui répondent « oui ».
Les autres lignes sont cachées.
:::

## Le fichier CSV : un tableau en texte

Votre tableau est dans un tableur, votre ami en utilise un autre. Le format **CSV** met tout le monde d'accord : c'est du simple texte. Ses lettres viennent de l'anglais et veulent dire « valeurs séparées par des virgules ».

```text
jour;température;pluie
lundi;14;0
mardi;16;2
mercredi;11;12
jeudi;12;5
vendredi;17;0
```

Chaque ligne du fichier est une ligne du tableau. En France, on sépare souvent les valeurs par un **point-virgule**, car la virgule sert déjà dans les nombres comme 12,5.

::: facile
CSV (valeurs séparées par des virgules) est un format.
Le tableau y est écrit en texte.
1 ligne du texte est 1 ligne du tableau.
Un point-virgule sépare les cases.
:::

# Les formules

## Calculer dans un tableur

Une formule commence toujours par le signe `=`. Elle utilise des adresses, et non des nombres : si une cellule change, le résultat change tout seul.

| Je veux | Formule | Résultat sur la météo |
|---|---|---|
| le total de pluie | `=SOMME(C2:C6)` | 19 |
| la température moyenne | `=MOYENNE(B2:B6)` | 14 |
| la plus haute température | `=MAX(B2:B6)` | 17 |
| la plus basse | `=MIN(B2:B6)` | 11 |
| le nombre de jours sans pluie | `=NB.SI(C2:C6;0)` | 2 |

L'écriture `B2:B6` se lit « de B2 à B6 ».

**Ce que cela représente.**

- **Données.** Cinq températures : 14, 16, 11, 12 et 17 degrés.
- **Résultat.** La somme vaut 70, et $70 \div 5 = 14$ degrés en moyenne.
- **Interprétation.** Seul le lundi a eu exactement 14 degrés. La moyenne résume la semaine, elle ne décrit pas chaque jour.

## Recopier une formule

On écrit `=B2*C2` dans la cellule D2, puis on tire vers le bas. Le tableur adapte les lignes : D3 reçoit `=B3*C3`, D4 reçoit `=B4*C4`. On écrit une formule, on en obtient cent.

Pour bloquer une adresse, on ajoute des dollars : `$F$1` reste F1 partout.

## Le même travail en Python

En Python, une liste contient les lignes, et chaque ligne est une petite liste. Attention : on compte **à partir de 0**.

```python run
weather = [
    ["lundi", 14, 0],
    ["mardi", 16, 2],
    ["mercredi", 11, 12],
    ["jeudi", 12, 5],
    ["vendredi", 17, 0],
]
print("troisième ligne :", weather[2])
print("sa température :", weather[2][1])
dry_days = [row[0] for row in weather if row[2] == 0]
print("jours sans pluie :", dry_days)
```

La ligne `dry_days` se lit : « le nom du jour, pour chaque ligne du tableau, si la pluie vaut 0 ». C'est un filtre.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Texte et octets<br/>chapitre 2"] --> C["Tableaux et CSV<br/>ce cours"]
    P["Python<br/>chapitre 5"] --> C
    C --> R["Recherche et tri<br/>chapitre 7"]
    C --> S["Statistiques<br/>mathématiques"]
```

- **Avant.** Le [chapitre 2](02-encodage-texte-images-sons.md) donne le poids d'un texte, donc celui d'un fichier CSV.
- **Après.** Le [chapitre 7](07-recherche-tri-algorithmes.md) montre comment l'ordinateur s'y prend pour trier. Les [statistiques](../mathematiques-3eme/08-statistiques.md) font parler les nombres.

# Exemple travaillé

**La situation.** Reprenons la météo. Lina veut faire du vélo quand il ne pleut pas, et de préférence quand il fait doux. Quel jour aurait été le meilleur ?

**Étape 1, enregistrer.** Le tableau est dans le fichier `meteo.csv`, montré plus haut.

**Étape 2, ouvrir.** Le tableur demande quel est le séparateur : on choisit le point-virgule. Chaque valeur va dans sa cellule.

**Étape 3, filtrer.** On garde les lignes où la pluie vaut 0 : lundi et vendredi.

**Étape 4, trier.** On range ces lignes de la plus chaude à la plus froide : vendredi (17), puis lundi (14).

**Étape 5, conclure.** Le meilleur jour était **vendredi**.

**Étape 6, vérifier avec un programme.** Il lit le texte du fichier, puis il fait le même travail.

```python run
text = """jour;température;pluie
lundi;14;0
mardi;16;2
mercredi;11;12
jeudi;12;5
vendredi;17;0"""

best_day = ""
best_temperature = -100
for line in text.split("\n")[1:]:          # on saute les titres
    day, temperature, rain = line.split(";")
    if int(rain) == 0 and int(temperature) > best_temperature:
        best_day = day
        best_temperature = int(temperature)
print("meilleur jour :", best_day, "avec", best_temperature, "degrés")
```

Le mot `int` transforme un texte en nombre entier. Dans un fichier CSV, tout est du texte au départ, même 17.

# Pièges classiques

> **Piège classique** : trier une seule colonne.
>
> **Copie fautive.** On sélectionne seulement les températures, puis on trie.
>
> **Diagnostic.** Les températures bougent, les jours restent. Le lundi reçoit la température du mercredi : le tableau est faux, et rien ne le signale.
>
> **Correction.** On sélectionne **tout** le tableau avant de trier.

> **Piège n°2** : écrire le nombre au lieu de l'adresse.
>
> **Copie fautive.** `=14+16+11+12+17`
>
> **Diagnostic.** Si l'on corrige une température, le total ne change pas.
>
> **Correction.** `=SOMME(B2:B6)`

> **Piège n°3** : mettre l'unité dans la cellule.
>
> **Copie fautive.** Écrire « 14 degrés » dans B2.
>
> **Diagnostic.** Le tableur y voit un texte. Il ne peut plus faire la moyenne.
>
> **Correction.** On écrit 14, et l'on met l'unité dans le titre : « température (°C) ».

> **Piège n°4** : confondre une case vide et un zéro.
>
> **Copie fautive.** Le capteur était en panne jeudi, on écrit 0 degré.
>
> **Diagnostic.** La moyenne baisse à cause d'un froid qui n'a jamais existé.
>
> **Correction.** On laisse la case vide : le tableur ne la compte pas.

> **Piège n°5** : mal compter les lignes.
>
> **Copie fautive.** « Le tableau a 6 lignes, donc 6 jours. »
>
> **Diagnostic.** La première ligne contient les titres.
>
> **Correction.** $6 - 1 = 5$ jours.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Bataille navale

**Difficulté : 1/5**

**Énoncé.** On utilise le tableau de la météo, avec les titres en ligne 1.

1. Que contient la cellule C5 ? Et A3 ?
2. Quelle est l'adresse du nombre 17 ?
3. Combien y a-t-il d'enregistrements ? De descripteurs ?

**Solution**

1. C5 est la pluie du jeudi : **5**. A3 contient **mardi**.
2. 17 est la température du vendredi : colonne B, ligne 6, donc **B6**.
3. **5 enregistrements** (les jours) et **3 descripteurs** (jour, température, pluie).

## Exercice 2 — Réparer un fichier CSV

**Difficulté : 2/5**

**Énoncé.** Un élève a tapé la liste de ses livres.

```text
titre;auteur;pages
Vendredi ou la Vie sauvage;Michel Tournier;190
Le Horla, Guy de Maupassant, 90
Vingt mille lieues sous les mers;Jules Verne
Claude Gueux;Victor Hugo;cent
```

1. Trouvez l'erreur de chacune des trois dernières lignes.
2. Combien de points-virgules chaque ligne doit-elle contenir ?

**Solution**

1. **Ligne 3 :** des virgules au lieu de points-virgules. Tout irait dans la première case. **Ligne 4 :** il manque le nombre de pages. **Ligne 5 :** « cent » est un mot, il faut écrire 100 pour pouvoir calculer.
2. **Deux.** Pour 3 colonnes, il faut 2 séparateurs. Si l'on ne connaît pas le nombre de pages, on écrit quand même le second point-virgule, et la case reste vide.

## Exercice 3 — Le goûter de la classe

**Difficulté : 2/5**

**Énoncé.** Voici le tableau des achats.

| | A | B | C | D |
|---|---|---|---|---|
| **1** | produit | prix (€) | quantité | total (€) |
| **2** | jus | 1,80 | 4 | |
| **3** | gâteau | 3,50 | 2 | |
| **4** | fruits | 2,40 | 3 | |

1. Quelle formule écrire en D2 ? Que devient-elle en D4 ?
2. Calculez les trois totaux, puis la dépense totale. Quelle formule la donne ?
3. On achète finalement 6 jus. Quelles cellules changent ?

**Solution**

1. En D2 : `=B2*C2`. Recopiée en D4 : `=B4*C4`.
2. $1{,}80 \times 4 = 7{,}20$ ; $3{,}50 \times 2 = 7{,}00$ ; $2{,}40 \times 3 = 7{,}20$. La dépense est de $7{,}20 + 7{,}00 + 7{,}20 = 21{,}40$ €. Formule : `=SOMME(D2:D4)`.
3. On change seulement **C2**. Le total D2 passe à 10,80 € et la dépense à 25,00 €, sans rien retaper.

## Exercice 4 — La course

**Difficulté : 3/5**

**Énoncé.** Six élèves ont couru 60 mètres. Les temps sont en secondes.

| prénom | classe | temps |
|---|---|---|
| Ana | 3A | 9,8 |
| Bilal | 3B | 9,1 |
| Chloé | 3A | 8,9 |
| Dan | 3B | 10,2 |
| Elsa | 3A | 9,4 |
| Farid | 3B | 9,3 |

1. Triez du plus rapide au plus lent.
2. Filtrez les élèves de 3A qui ont mis moins de 9,5 secondes.
3. Quelle est la meilleure classe, si l'on compare les moyennes ?

**Solution**

1. Le plus rapide a le temps le plus **petit** : Chloé (8,9), Bilal (9,1), Farid (9,3), Elsa (9,4), Ana (9,8), Dan (10,2).
2. Deux questions, reliées par « et » : **Chloé et Elsa**. Ana est en 3A, mais elle a mis 9,8 secondes.
3. 3A : $(9{,}8 + 8{,}9 + 9{,}4) \div 3 = 28{,}1 \div 3 \approx 9{,}37$ s. 3B : $(9{,}1 + 10{,}2 + 9{,}3) \div 3 = 28{,}6 \div 3 \approx 9{,}53$ s. La **3A** est un peu plus rapide.

```python run
runners = [
    ["Ana", "3A", 9.8], ["Bilal", "3B", 9.1], ["Chloé", "3A", 8.9],
    ["Dan", "3B", 10.2], ["Elsa", "3A", 9.4], ["Farid", "3B", 9.3],
]


def time_of(runner):
    return runner[2]


print("ordre :", [runner[0] for runner in sorted(runners, key=time_of)])
for group in ("3A", "3B"):
    times = [runner[2] for runner in runners if runner[1] == group]
    average = sum(times) / len(times)
    print(group, ":", f"{average:.2f}".replace(".", ","), "s")
```

L'écriture `key=time_of` dit au tri quelle colonne regarder.

## Exercice 5 — Le tri bizarre

**Difficulté : 3/5**

**Énoncé.** Un tableur trie une colonne et donne : 10, 100, 25, 9.

1. L'ordre est-il celui des nombres ? Comment le tableur a-t-il réfléchi ?
2. D'où vient l'erreur, et comment la réparer ?
3. On range des photos par nom : « photo du 05-03-2026 », « photo du 12-01-2026 ». L'ordre obtenu est-il celui du temps ? Proposez une meilleure façon d'écrire la date.

**Solution**

1. Non. Il a rangé des **textes**, lettre par lettre, comme dans un dictionnaire. « 1 » vient avant « 2 », qui vient avant « 9 ».
2. Les cellules contiennent du texte. On les convertit en nombres : l'ordre devient 9, 10, 25, 100.
3. Non : « 05 » passe avant « 12 », alors que mars vient après janvier. On écrit **l'année, puis le mois, puis le jour** : 2026-01-12 et 2026-03-05. L'ordre du dictionnaire est alors celui du temps.

```python run
print("textes  :", sorted(["9", "10", "100", "25"]))
print("nombres :", sorted([9, 10, 100, 25]))
print("dates   :", sorted(["2026-03-05", "2026-01-12"]))
```

## Exercice 6 — La mémoire du capteur

**Difficulté : 4/5**

**Énoncé.** Un capteur mesure la température d'une serre toutes les 10 secondes. Il ajoute à chaque fois une ligne au fichier, par exemple `08:00:00;21,5`. À la fin de chaque ligne se cache un caractère de plus, le retour à la ligne. Chaque caractère prend 1 octet.

1. Combien d'octets prend une ligne ?
2. Combien de lignes sont écrites en une journée ?
3. Quelle est la taille du fichier d'une journée, en ko ?
4. La carte mémoire contient 1 Go. Sera-t-elle pleine avant la fin de l'année ?

**Solution**

1. L'heure prend 8 caractères, le point-virgule 1, la température 4, le retour à la ligne 1 : $8 + 1 + 4 + 1 = 14$ octets.
2. Une journée dure $24 \times 3\,600 = 86\,400$ secondes. On divise par 10 : **8 640 lignes**.
3. $8\,640 \times 14 = 120\,960$ octets, soit environ **121 ko**.
4. En un an : $365 \times 120\,960 = 44\,150\,400$ octets, soit environ 44 Mo. **Non**, la carte contient 1 000 Mo : elle suffit pour plus de 22 ans.

```python run
line = "08:00:00;21,5\n"
lines_per_day = 24 * 3600 // 10
day_size = len(line) * lines_per_day
print("octets par ligne :", len(line))
print("par jour :", round(day_size / 1000), "ko")
print("par an :", round(365 * day_size / 1_000_000), "Mo")
print("durée de la carte :", 1_000_000_000 // (365 * day_size), "ans")
```

## Exercice 7 — Pourquoi la machine s'arrête (exercice pivot : maintenance)

**Difficulté : 5/5**

**Rappel.** Un pourcentage se calcule en divisant la partie par le total. Voir [proportionnalité et pourcentages](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Énoncé.** Dans une biscuiterie, on note chaque arrêt de la machine à cartons. Les causes sont en colonne A, les durées en minutes en colonne B, à partir de la ligne 2.

| cause | durée |
|---|---|
| bourrage | 4 |
| capteur | 12 |
| bourrage | 6 |
| réglage | 30 |
| bourrage | 5 |
| capteur | 8 |
| bourrage | 4 |
| bourrage | 6 |

1. Pour chaque cause, comptez les arrêts et additionnez les durées.
2. Quelle cause est la plus **fréquente** ? Laquelle coûte le plus de **temps** ?
3. Calculez la part de chaque cause dans le temps perdu, en pourcentage.
4. Le budget permet une seule réparation. Changer le capteur supprime tous ses arrêts. Modifier le guide des cartons supprime la moitié du temps de bourrage. Que choisir ?
5. Quelqu'un ajoute une ligne « capteur ; 800 ». Que faire ?

**Solution**

1. On filtre une cause à la fois, ou l'on utilise deux formules : `=NB.SI(A2:A9;"bourrage")` et `=SOMME.SI(A2:A9;"bourrage";B2:B9)`.

| Cause | Nombre d'arrêts | Temps perdu |
|---|---|---|
| bourrage | 5 | $4 + 6 + 5 + 4 + 6 = 25$ min |
| capteur | 2 | $12 + 8 = 20$ min |
| réglage | 1 | 30 min |

2. La plus fréquente est le **bourrage**. La plus coûteuse en temps est le **réglage**, avec un seul arrêt.

3. Le total est de 75 minutes. Bourrage : $25 \div 75 \approx 33$ %. Capteur : $20 \div 75 \approx 27$ %. Réglage : $30 \div 75 = 40$ %.

4. Le capteur fait gagner 20 minutes. Le guide en fait gagner $25 \div 2 = 12{,}5$. On choisit **le capteur**, même si le bourrage agace plus souvent les opérateurs.

![Deux graphiques en barres : par nombre d'arrêts, le bourrage domine avec 5 ; par temps perdu, le réglage domine avec 30 minutes](img/donnees-arrets.svg)

**Sur le graphique.**

- **À gauche.** Le nombre d'arrêts : le bourrage est premier.
- **À droite.** Le temps perdu : il passe deuxième.
- **Interprétation.** Le même tableau donne deux classements. Avant de décider, on choisit ce que l'on veut réduire : les arrêts ou le temps.

5. **Vérifier, sans effacer tout de suite.** 800 minutes font plus de 13 heures : c'est sûrement une faute de frappe, 8 ou 80. On demande à la personne qui l'a notée. Si personne ne sait, on écarte la ligne, et on l'écrit dans le compte rendu.

```python run
stops = [
    ("bourrage", 4), ("capteur", 12), ("bourrage", 6), ("réglage", 30),
    ("bourrage", 5), ("capteur", 8), ("bourrage", 4), ("bourrage", 6),
]
total = sum(minutes for cause, minutes in stops)
for name in ("bourrage", "capteur", "réglage"):
    durations = [minutes for cause, minutes in stops if cause == name]
    share = round(100 * sum(durations) / total)
    print(f"{name} : {len(durations)} fois,", end=" ")
    print(f"{sum(durations)} min, {share} %")
print("temps perdu :", total, "min")
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle cellule est à droite de C7 ? Et en dessous ?
2. Un tableau de 40 lignes est filtré, et 12 lignes s'affichent. Combien de lignes sont perdues ?
3. On recopie `=A2+B2` trois lignes plus bas. Que devient la formule ?
4. Pourquoi sélectionner tout le tableau avant de trier ?
5. Cette question vient du chapitre 2. Combien d'octets prend « été;24 » en UTF-8 ?

**Solution**

1. **D7** à droite, **C8** en dessous. À revoir : [Une ligne par chose](#une-ligne-par-chose-une-colonne-par-question).
2. **Aucune.** Les 28 autres sont cachées. À revoir : [Filtrer](#filtrer-cacher-ce-qui-n-interesse-pas).
3. `=A5+B5`. À revoir : [Recopier une formule](#recopier-une-formule).
4. **Pour que chaque ligne reste entière.** À revoir : [Trier](#trier-changer-l-ordre).
5. **8 octets.** Il y a 6 caractères, dont deux « é » qui prennent 2 octets chacun : $4 + 4 = 8$. À revoir : [texte, images et sons](02-encodage-texte-images-sons.md).

## L'essentiel

- Une ligne décrit une chose, une colonne répond à une question.
- Une cellule a une adresse : une lettre pour la colonne, un nombre pour la ligne.
- Une formule commence par `=` et utilise des adresses.
- Trier change l'ordre, filtrer cache des lignes. Les deux gardent les lignes entières.
- Un fichier CSV est un tableau écrit en texte, avec un séparateur entre les cases.
- Image mentale : une fiche par personne, rangée dans une boîte. Trier, c'est reclasser les fiches ; filtrer, c'est en sortir quelques-unes.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Désigner une case | lettre puis nombre : B4 | Exercice 1 |
| Échanger un tableau | fichier CSV, séparateur `;` | Exercice 2 |
| Calculer un total | `=SOMME(B2:B6)` | Les formules, exercice 3 |
| Compter sous condition | `=NB.SI(plage;valeur)` | Exercice 7 |
| Additionner sous condition | `=SOMME.SI(plage;valeur;nombres)` | Exercice 7 |
| Trouver le premier | trier tout le tableau | Exercice 4 |
| Garder certaines lignes | filtrer | Exercice 4 |
| Écrire une date qui se trie bien | année-mois-jour | Exercice 5 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : fichier CSV, calculs, filtre et tri.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 4180, *le format CSV* (2005)](https://www.rfc-editor.org/rfc/rfc4180) : une ligne par enregistrement, une ligne de titres facultative.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)

## Vidéos et liens

- [Vidéo — Mondher Labidi : trier des données dans un tableur, 3e](https://youtu.be/gqw2kiCgAnI)
- [Vidéo — Collège Simone-Veil de Châteaurenard : apprendre le tableur](https://youtu.be/iIANwhmxHQw)
- [Vidéo — En 1 minute : un fichier CSV, c'est quoi ?](https://youtu.be/7Od-gg01MVE)
- [Des milliers de fichiers CSV publics à explorer (data.gouv.fr)](https://www.data.gouv.fr/)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
