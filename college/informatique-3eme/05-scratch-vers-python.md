---
id: Timmy-NSI-3EM-PYT-005
titre: De Scratch à Python
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, scratch, python, blocs, fonctions, événements, indentation, print, input]
ordre: 5
resume: Vous savez déjà programmer avec les blocs de Scratch. Python dit la même chose avec des lignes de texte. Ce cours traduit les blocs un par un, montre les trois règles d'écriture à respecter, et apprend à fabriquer ses propres instructions. Tous les programmes se lancent dans la page, et vous pouvez les modifier.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [séquence et condition](03-algorithmes-sequence-condition.md), [boucles et variables](04-boucles-variables.md) · **Sert à** : [données et tableaux](06-donnees-structurees-csv-tableaux.md), [recherche et tri](07-recherche-tri-algorithmes.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md), [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : écrire, mettre au point et exécuter un programme par blocs

**À la fin de ce cours, vous saurez :**

- lire un petit programme Python et prévoir ce qu'il affiche (exercices 1 et 3) ;
- traduire des blocs Scratch en Python (exercices 2 et 5) ;
- réparer les erreurs d'écriture les plus fréquentes (exercice 4) ;
- fabriquer une fonction et l'utiliser (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Lancez chaque programme, puis changez un nombre et relancez.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux langues pour dire la même chose

« Bonjour » et « Hello » veulent dire la même chose. Seule la langue change. C'est pareil ici : **Scratch** utilise des blocs de couleur, **Python** utilise du texte. Les idées sont les mêmes : ranger une valeur, choisir, répéter.

![À gauche, des blocs Scratch : mettre total à 0, répéter 5 fois ajouter 2 à total, dire total ; à droite, les quatre lignes de Python qui font la même chose](img/python-blocs.svg)

**Sur le schéma.**

- **À gauche.** Les blocs Scratch, emboîtés.
- **À droite.** Python : une ligne pour un bloc.
- **Interprétation.** Les deux programmes affichent 10. Les mots de Python sont en anglais, car le langage est utilisé dans le monde entier.

::: facile
Scratch utilise des blocs.
Python utilise du texte.
Les 2 langages ont les mêmes idées.
1 bloc devient 1 ligne.
:::

## Le décalage remplace la forme du bloc

Dans Scratch, le bloc « répéter » a la forme d'une pince : on voit ce qu'il contient. En Python, il n'y a pas de pince. On **décale** les lignes vers la droite, de quatre espaces. Ce décalage s'appelle l'**indentation**.

```python run
for turn in range(3):
    print("Hip hip hip")
    print("Hourra !")
print("Fin de la fête")
```

Les deux lignes décalées sont répétées trois fois. La dernière n'est pas décalée : elle n'est faite qu'une fois. Le mot `print` veut dire « afficher ».

::: facile
Les lignes décalées sont **dans** la boucle.
Les lignes sans décalage sont **après** la boucle.
On décale avec 4 espaces.
:::

## Fabriquer sa propre instruction

Dans Scratch, on peut créer « mes blocs ». En Python, cela s'appelle une **fonction**. C'est comme une machine : on y met une valeur, elle travaille, et elle rend un résultat.

![Une machine nommée double : on y met 5, elle rend 10](img/python-fonction.svg)

**Sur le schéma.**

- **Flèche de gauche.** La valeur que l'on donne.
- **Boîte.** Le travail à faire, écrit une seule fois.
- **Interprétation.** Une fois la machine construite, on s'en sert autant de fois que l'on veut.

```python run
def double(number):
    return number * 2


print(double(5))
print(double(21))
```

Le mot `def` construit la machine, et `return` donne ce qu'elle rend.

::: facile
Une **fonction** est une machine.
On lui donne un nombre.
Elle rend un autre nombre.
On la construit 1 fois, on l'utilise souvent.
:::

# Les formules

## Le dictionnaire Scratch et Python

| En Scratch | En Python |
|---|---|
| mettre score à 0 | `score = 0` |
| ajouter 1 à score | `score = score + 1` |
| dire Bonjour | `print("Bonjour")` |
| si … alors | `if score > 10:` |
| sinon | `else:` |
| répéter 10 fois | `for turn in range(10):` |
| répéter jusqu'à ce que score = 10 | `while score != 10:` |
| définir mon bloc | `def my_block():` |

Attention à l'avant-dernière ligne : Scratch dit quand **s'arrêter**, Python dit quand **continuer**. La question est donc à l'envers.

## Les trois règles d'écriture

- **Les deux-points.** Une ligne qui commence par `if`, `else`, `for`, `while` ou `def` finit par `:`.
- **Le décalage.** Les lignes qui suivent les deux-points sont décalées de quatre espaces.
- **Les guillemets.** Un texte s'écrit entre guillemets : `"Bonjour"`. Un nombre et un nom de variable n'en ont pas.

## Compter avec range

Le mot `range` fabrique une suite de nombres entiers. Il commence à 0, et il s'arrête **avant** le nombre donné.

| Écriture | Nombres obtenus | Tours |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | 5 |
| `range(1, 6)` | 1, 2, 3, 4, 5 | 5 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 | 5 |

Dans la dernière ligne, le troisième nombre est le pas : on avance de 2 en 2.

## Les calculs

| Calcul | En Python | Exemple |
|---|---|---|
| multiplier | `*` | `6 * 7` donne 42 |
| diviser | `/` | `7 / 2` donne `3.5` |
| quotient entier | `//` | `7 // 2` donne 3 |
| reste de la division | `%` | `7 % 2` donne 1 |
| puissance | `**` | `2 ** 5` donne 32 |

Python écrit les nombres à l'anglaise, avec un **point** : `3.5` et non 3,5.

**Ce que cela représente.**

- **Données.** On partage 17 bonbons entre 5 enfants.
- **Résultat.** `17 // 5` donne 3 et `17 % 5` donne 2, car $17 = 5 \times 3 + 2$.
- **Interprétation.** Chaque enfant a 3 bonbons, et il en reste 2. Un nombre est pair quand son reste par 2 vaut 0.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Condition et boucles<br/>chapitres 3 et 4"] --> P["Python<br/>ce cours"]
    P --> D["Tableaux de données<br/>chapitre 6"]
    P --> T["Recherche et tri<br/>chapitre 7"]
    P --> O["Objets programmables<br/>chapitre 8"]
```

- **Avant.** Les chapitres [3](03-algorithmes-sequence-condition.md) et [4](04-boucles-variables.md) ont écrit des algorithmes en français.
- **Après.** Tous les cours suivants utilisent Python. Au lycée, c'est aussi le langage des cours de mathématiques.

# Exemple travaillé

**La situation.** Voici un programme de calcul, comme au brevet : « Choisir un nombre. Ajouter 3. Multiplier par 2. Enlever le nombre de départ. » Traduisons-le en Python, puis cherchons son secret.

**Étape 1, essayer à la main avec 4.** $4 + 3 = 7$, puis $7 \times 2 = 14$, puis $14 - 4 = 10$.

**Étape 2, traduire ligne par ligne.** On garde le nombre de départ dans une variable, car on en a besoin à la fin.

```python run
start = 4
result = start + 3
result = result * 2
result = result - start
print("résultat :", result)
```

**Étape 3, en faire une fonction.** On pourra ainsi essayer beaucoup de nombres sans recopier.

```python run
def program(start):
    result = start + 3
    result = result * 2
    return result - start


for number in range(6):
    print(number, "donne", program(number))
```

**Étape 4, observer.** Les résultats sont 6, 7, 8, 9, 10, 11. On dirait que le programme ajoute toujours 6.

**Étape 5, prouver.** Six essais ne prouvent rien. On appelle $x$ le nombre de départ :

$$2 \times (x + 3) - x = 2x + 6 - x = x + 6$$

**Étape 6, conclure.** Le programme ajoute 6, quel que soit le nombre choisi. L'ordinateur a donné l'idée, le calcul littéral a donné la preuve.

# Pièges classiques

> **Piège classique** : oublier les deux-points.
>
> **Copie fautive.** `if age > 12`
>
> **Diagnostic.** Python affiche « SyntaxError » (erreur d'écriture) et ne lance rien.
>
> **Correction.** `if age > 12:`

> **Piège n°2** : oublier le décalage.
>
> **Copie fautive.** La ligne qui suit `for turn in range(3):` commence tout à gauche.
>
> **Diagnostic.** Python affiche « IndentationError » (erreur de décalage).
>
> **Correction.** Quatre espaces au début de chaque ligne à répéter.

> **Piège n°3** : croire que range va jusqu'au bout.
>
> **Copie fautive.** `range(1, 10)` pour compter de 1 à 10.
>
> **Diagnostic.** Il s'arrête avant 10 : on obtient 1 à 9.
>
> **Correction.** `range(1, 11)`

> **Piège n°4** : mettre une virgule dans un nombre.
>
> **Copie fautive.** `price = 3,50`
>
> **Diagnostic.** Python ne signale pas d'erreur : il range deux nombres, 3 et 50. Le calcul suivant sera faux.
>
> **Correction.** `price = 3.50`

> **Piège n°5** : confondre le nom et le texte.
>
> **Copie fautive.** `print("score")` pour connaître le score.
>
> **Diagnostic.** Avec les guillemets, l'écran affiche le mot « score ».
>
> **Correction.** `print(score)` affiche la valeur rangée dans la variable.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Que va-t-il afficher ?

**Difficulté : 1/5**

**Énoncé.** Répondez d'abord sur une feuille, puis lancez le programme.

```python run
a = 3
b = a + 4
a = 10
print(a)
print(b)
print("b")
print(b * 2)
```

**Solution**

L'écran affiche **10**, **7**, **b**, **14**.

- La variable a vaut 10 à la fin : l'ancienne valeur, 3, est perdue.
- La variable b garde 7 : le calcul a été fait quand a valait 3.
- Avec les guillemets, on voit la lettre b.
- $7 \times 2 = 14$.

## Exercice 2 — Relier les deux langages

**Difficulté : 2/5**

**Énoncé.** Associez chaque phrase de Scratch à une ligne de Python.

| Scratch | Python |
|---|---|
| 1. ajouter 5 à points | A. `while points < 50:` |
| 2. mettre points à 5 | B. `if points == 50:` |
| 3. si points = 50 alors | C. `points = 5` |
| 4. répéter jusqu'à ce que points soit au moins 50 | D. `points = points + 5` |

**Solution**

**1 D, 2 C, 3 B, 4 A.**

La ligne 4 est la plus difficile. « Jusqu'à ce que points soit au moins 50 » veut dire que l'on continue tant que points est plus petit que 50.

## Exercice 3 — Compter avec range

**Difficulté : 2/5**

**Énoncé.**

1. Quels nombres donne `range(4)` ? Et `range(3, 7)` ?
2. Écrivez la suite 1, 2, 3, …, 12 avec `range`.
3. Écrivez la suite 5, 10, 15, 20 avec `range`.
4. Combien de tours fait `for i in range(100):` ?

**Solution**

1. `range(4)` donne 0, 1, 2, 3. `range(3, 7)` donne 3, 4, 5, 6.
2. `range(1, 13)`, car le dernier nombre n'est pas compris.
3. `range(5, 21, 5)`. On peut écrire 25 au lieu de 21 : la suite s'arrête avant 25.
4. **100 tours**, de 0 à 99.

```python run
print(list(range(4)), list(range(3, 7)))
print(list(range(5, 21, 5)))
```

Le mot `list` sert à montrer tous les nombres d'un coup.

## Exercice 4 — Cinq erreurs à réparer

**Difficulté : 3/5**

**Énoncé.** Ce programme doit faire payer l'entrée d'une piscine : 2,50 € avant 12 ans, 4 € sinon. Il contient cinq erreurs. Trouvez-les.

```text
age = 12
if age < 12
    price = 2,50
else:
price = 4
if age = 12:
    Print("Bon anniversaire peut-être !")
print(price, "€")
```

**Solution**

1. Ligne 2 : il manque les deux-points, `if age < 12:`.
2. Ligne 3 : il faut un point, `price = 2.50`.
3. Ligne 5 : `price = 4` doit être décalé, car il est dans le `else`.
4. Ligne 6 : pour comparer, il faut deux signes égal, `if age == 12:`.
5. Ligne 7 : `print` s'écrit sans majuscule.

```python run
age = 12
if age < 12:
    price = 2.50
else:
    price = 4
if age == 12:
    print("Bon anniversaire peut-être !")
print(price, "€")
```

## Exercice 5 — Le jeu du buzz

**Difficulté : 3/5**

**Énoncé.** Des amis comptent à tour de rôle : 1, 2, 3… Quand le nombre est un multiple de 3, on dit « buzz » à la place.

1. Comment reconnaître un multiple de 3 avec `%` ?
2. Écrivez le programme qui joue de 1 à 10.
3. Combien de fois dit-on « buzz » de 1 à 100 ?

**Solution**

1. Le reste de la division par 3 vaut 0 : `number % 3 == 0`.
2. On met un test dans une boucle. Il y a donc deux décalages.

```python run
for number in range(1, 11):
    if number % 3 == 0:
        print("buzz")
    else:
        print(number)
```

3. $100 = 3 \times 33 + 1$ : il y a **33 multiples** de 3. On le vérifie avec un compteur :

```python run
count = 0
for number in range(1, 101):
    if number % 3 == 0:
        count = count + 1
print("buzz :", count)
```

## Exercice 6 — Le sapin d'étoiles

**Difficulté : 4/5**

**Énoncé.** En Python, `"*" * 5` donne cinq étoiles. On veut dessiner un sapin : 1 étoile sur la première ligne, 3 sur la deuxième, 5 sur la troisième, et ainsi de suite.

1. Combien d'étoiles sur la ligne 4 ? Sur la ligne numéro $n$ ?
2. Écrivez une fonction `tree(height)` qui dessine un sapin de la hauteur voulue.
3. Combien d'étoiles en tout pour 4 lignes ? Pour 5 lignes ? Que remarquez-vous ?

**Solution**

1. On ajoute 2 étoiles à chaque ligne : 1, 3, 5, **7**. Pour la ligne $n$, il y en a $2 \times n - 1$. Vérification avec la ligne 4 : $2 \times 4 - 1 = 7$.

2. Pour centrer, on met des espaces avant les étoiles : beaucoup en haut, aucun en bas.

```python run
def tree(height):
    total = 0
    for row in range(1, height + 1):
        stars = 2 * row - 1
        print(" " * (height - row) + "*" * stars)
        total = total + stars
    return total


print("étoiles :", tree(4))
print("étoiles :", tree(5))
```

3. $1 + 3 + 5 + 7 = 16$, et $16 + 9 = 25$. On reconnaît $4 \times 4$ et $5 \times 5$ : le total semble être le carré de la hauteur. Essayez avec 10 : vous devez trouver 100.

## Exercice 7 — Le contrôle des cartons (exercice pivot : contrôle de qualité)

**Difficulté : 5/5**

**Rappel.** Deux tests indépendants s'écrivent l'un après l'autre, et non l'un dans le « sinon » de l'autre. Voir l'exercice 7 du cours [séquence et condition](03-algorithmes-sequence-condition.md).

**Énoncé.** Une balance pèse des cartons de biscuits. Un carton est bon entre 11,8 kg et 12,2 kg, limites comprises. Voici neuf pesées, en kilogrammes : 12,0 ; 12,1 ; 11,5 ; 12,3 ; 12,1 ; 12,4 ; 11,6 ; 12,5 ; 12,0.

1. Écrivez une fonction `is_good(weight)` qui répond vrai ou faux.
2. Comptez les cartons refusés.
3. Trois refus **de suite** arrêtent la machine. Il faut un second compteur. Quand doit-il revenir à 0 ?
4. Au bout de combien de cartons la machine s'arrête-t-elle ?
5. Pourquoi ne pas s'arrêter dès le premier refus ?

**Solution**

1. On combine deux tests avec « et », qui s'écrit `and` en Python :

```python
def is_good(weight):
    return weight >= 11.8 and weight <= 12.2
```

2. Les pesées refusées sont 11,5 ; 12,3 ; 12,4 ; 11,6 et 12,5 : **5 refus** sur 9.

3. **Il revient à 0 à chaque bon carton**, car la série est cassée. Le compteur total, lui, ne revient jamais à 0.

4. Après 11,5 et 12,3, la série vaut 2. Le carton de 12,1 kg est bon : elle retombe à 0. Puis 12,4, 11,6 et 12,5 donnent 1, 2, 3. La machine s'arrête au **huitième carton**.

![Les neuf pesées et la zone acceptée entre 11,8 et 12,2 kg ; les cartons 6, 7 et 8 sont hors zone à la suite](img/python-controle.svg)

**Sur le graphique.**

- **Bande verte.** Les masses acceptées.
- **Points rouges.** Les refus : deux à la suite, puis trois à la suite.
- **Interprétation.** Le neuvième carton n'est jamais pesé : la machine s'est arrêtée au huitième.

5. **Un seul refus peut être un hasard** : un biscuit cassé, une boîte mal remplie. Trois de suite montrent un vrai problème, qui va continuer si personne n'intervient.

```python run
def is_good(weight):
    return weight >= 11.8 and weight <= 12.2


weights = [12.0, 12.1, 11.5, 12.3, 12.1, 12.4, 11.6, 12.5, 12.0]
refused = 0
streak = 0                    # refus à la suite
for rank in range(len(weights)):
    if is_good(weights[rank]):
        streak = 0
    else:
        refused = refused + 1
        streak = streak + 1
    if streak == 3:
        print("arrêt au carton", rank + 1)
        break
print("refus avant l'arrêt :", refused)
```

Les crochets rangent plusieurs valeurs dans une seule variable : c'est une **liste**, étudiée au [chapitre 6](06-donnees-structurees-csv-tableaux.md). Le mot `break` fait sortir de la boucle.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Comment écrit-on « ajouter 3 à vies » en Python ?
2. Combien de tours fait `for i in range(8):` ? Quelle est la dernière valeur de i ?
3. Que donne `20 % 6` ?
4. Que rend `mystery(4)`, si la fonction contient `return x * x - 1` et si `x` reçoit 4 ?
5. Cette question vient du chapitre 4. On part de 50 et l'on enlève 8 à chaque tour, tant que le nombre est positif. Combien de tours ?

**Solution**

1. `vies = vies + 3`. À revoir : [Le dictionnaire Scratch et Python](#le-dictionnaire-scratch-et-python).
2. **8 tours**, et la dernière valeur est **7**. À revoir : [Compter avec range](#compter-avec-range).
3. **2**, car $20 = 6 \times 3 + 2$. À revoir : [Les calculs](#les-calculs).
4. **15**, car $4 \times 4 - 1 = 15$. À revoir : [Fabriquer sa propre instruction](#fabriquer-sa-propre-instruction).
5. **7 tours** : 42, 34, 26, 18, 10, 2, puis $-6$. À revoir : [boucles et variables](04-boucles-variables.md).

## L'essentiel

- Scratch et Python disent les mêmes choses, l'un avec des blocs, l'autre avec du texte.
- Les deux-points annoncent un bloc, et le décalage montre ce qu'il contient.
- Un seul signe égal range une valeur, deux signes égal comparent.
- `range(n)` commence à 0 et s'arrête avant n : cela fait n tours.
- Une fonction se construit avec `def` et rend son résultat avec `return`.
- Image mentale : une fonction est une machine à jus. On y met des oranges, on récupère du jus, et l'on n'a pas besoin de regarder dedans.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Afficher | `print(...)` | Exercice 1 |
| Traduire un bloc Scratch | le dictionnaire | Les formules, exercice 2 |
| Compter de 1 à n | `range(1, n + 1)` | Exercice 3 |
| Comprendre un message d'erreur | vérifier deux-points, décalage, point, égal | Exercice 4 |
| Reconnaître un multiple | `number % 3 == 0` | Exercice 5 |
| Réutiliser un calcul | `def` et `return` | Exercices 6 et 7 |
| Exiger deux conditions | `and` | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Fondation Python, *Le tutoriel Python*, en français, partie 3](https://docs.python.org/fr/3/tutorial/introduction.html) : le rôle du décalage.
- [Fondation Python, *Le tutoriel Python*, en français, partie 4](https://docs.python.org/fr/3/tutorial/controlflow.html) : `if`, `for`, `range` et les fonctions.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)

## Vidéos et liens

- [Vidéo — Monsieur Techno : apprendre Python, de Scratch à Python](https://youtu.be/yP5KkHkv18A)
- [Vidéo — Yvan Monka : utiliser les boucles en Python](https://youtu.be/i_imOJ9Vw0U)
- [Scratch, le site officiel](https://scratch.mit.edu/)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
