---
id: Timmy-MAT-ALG-ABOU-001
titre: Algorithmique et boucles : faire répéter la machine
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, algorithme, boucle, condition, organigramme, Python, contrôle qualité]
ordre: 2
resume: Quand une formule ne se remonte plus à la main, on fait essayer la machine. Séquence, condition et boucle suffisent pour compter des pièces conformes, cumuler un temps de cycle ou approcher une solution par essais.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [équations et calcul littéral](equations-calcul-litteral.md) · **Sert à** : [dichotomie](dichotomie.md) (Tle) → [moindres carrés](moindres-carres.md) (BUT), [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4), programmation des commandes numériques

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · algorithmique et programmation : variables et affectation, instruction conditionnelle, boucle bornée, boucle non bornée

# Ce que la notion représente

## Quand la formule ne se remonte plus

<!-- zone-niveau essayer-quand-formule-bloque : 3ème → Seconde -->
::: niveau 3ème
Au cours précédent, on remontait une formule en défaisant ses opérations. Ça ne marche pas toujours. Un réservoir cubique doit contenir 20 litres, soit 20 dm³ : quelle arête lui donner ? Il faut un nombre $x$ tel que $x \times x \times x = 20$, et aucune opération apprise en 3ème ne défait « mettre au cube ».

On peut pourtant **essayer** : $2 \times 2 \times 2 = 8$, trop petit ; $3 \times 3 \times 3 = 27$, trop grand ; l'arête est entre 2 et 3 dm. On essaie 2,5, puis 2,7… À la main, c'est long.

Dans Scratch, le bloc « répéter jusqu'à » fait ces essais à notre place, très vite, à condition de lui dire exactement **quoi répéter** (ajouter un petit pas à $x$) et **quand s'arrêter** (quand le cube atteint 20). Une telle liste d'instructions s'appelle un **algorithme**.
:::

::: niveau Seconde
Au cours précédent, on remontait une formule en défaisant ses opérations. Ça ne marche pas toujours. Un réservoir cubique doit contenir 20 litres, soit 20 dm³ : quelle arête lui donner ? Il faut un nombre $x$ tel que $x^3 = 20$, et aucune opération apprise en 3ème ne défait « mettre au cube ».

On peut pourtant s'en sortir en **essayant** : $2^3 = 8$, trop petit ; $3^3 = 27$, trop grand ; la réponse est entre 2 et 3. On essaie 2,5, puis 2,7… C'est long à la main, mais une machine fait ça très vite, à condition de lui dire exactement **quoi répéter** et **quand s'arrêter**. C'est ce qu'on appelle un **algorithme**.
:::

::: facile
Parfois, la formule est trop difficile à défaire.
On **essaie** alors des nombres.
On se rapproche de la réponse petit à petit.
C'est long à la main.
Un ordinateur le fait très vite.
:::

## Trois briques suffisent

<!-- zone-niveau trois-briques : 3ème → Seconde -->
::: niveau 3ème
Tout algorithme, du petit script Scratch au programme d'une machine-outil, est fait de trois briques déjà rencontrées sous forme de blocs :

- la **séquence** : des blocs empilés, exécutés dans l'ordre, de haut en bas ;
- l'**instruction conditionnelle** : le bloc « si … alors … sinon », pour choisir entre deux chemins ;
- la **boucle** : le bloc « répéter 40 fois », quand on connaît le nombre de tours (en Seconde : **boucle bornée**), ou le bloc « répéter jusqu'à … », quand on s'arrête sur une condition (**boucle non bornée**).

Attention au sens : « répéter jusqu'à $x^3 \geq 20$ » revient à « répéter **tant que** $x^3 < 20$ ». Python n'a que la seconde forme, `while`.
:::

::: niveau Seconde
Tout algorithme, du plus simple au programme d'une commande numérique, est fait de trois briques :

- la **séquence** : des instructions exécutées dans l'ordre, l'une après l'autre ;
- l'**instruction conditionnelle** : « si… alors… sinon… », pour choisir entre deux chemins ;
- la **boucle** : répéter un bloc d'instructions, un nombre de fois fixé à l'avance (**boucle bornée**) ou tant qu'une condition est vraie (**boucle non bornée**).
:::

<!-- zone-niveau variable-affectation : 3ème → Seconde -->
::: niveau 3ème
Les valeurs que l'algorithme manipule sont rangées dans des **variables**, comme dans Scratch : une boîte qui porte un nom (`temps`, `x`, `conformes`) et dont le contenu peut changer à chaque tour.

Le bloc « mettre temps à 0 » range 0 dans la boîte ; le bloc « ajouter 15 à temps » la fait passer de 0 à 15, puis de 15 à 30. Ranger une valeur dans une variable s'appelle une **affectation**.

En Python, « ajouter 15 à temps » s'écrit `temps = temps + 15` et se lit « temps prend la valeur temps + 15 ». Ce n'est pas une équation : aucun nombre $t$ ne vérifie $t = t + 15$.
:::

::: niveau Seconde
Les valeurs que l'algorithme manipule sont rangées dans des **variables** : une boîte qui porte un nom (`temps`, `x`, `conformes`) et dont le contenu peut changer à chaque tour.

Donner une valeur à une variable s'appelle une **affectation**. En Python, `s = s + i` se lit « $s$ prend la valeur $s + i$ » : ce n'est pas une équation.
:::

::: facile
Un **algorithme** est une suite d'instructions.
Il utilise 3 briques.
La **séquence** : les instructions, l'une après l'autre.
La **condition** : si… alors… sinon…
La **boucle** : on répète des instructions.
Une **variable** est une boîte avec un nom. Son contenu peut changer.
:::

## Un organigramme pour voir le chemin

<!-- zone-niveau organigramme-fleche-remonte : 3ème → Seconde -->
::: niveau 3ème
Avant d'écrire le programme, on dessine souvent son **organigramme** : des cases pour les actions, des losanges pour les questions, des flèches pour le chemin. Dans Scratch, une boucle est un bloc qui en entoure d'autres ; dans l'organigramme, c'est une flèche qui **remonte** vers la question.

Pour percer $n = 40$ trous : le compteur part de 0 ; tant que la réponse à « compteur < 40 ? » est oui, on perce un trou et on ajoute 1 au compteur. Après le 40e trou, le compteur vaut 40, la réponse devient non : fin. C'est « répéter 40 fois », dessiné à plat.
:::

::: niveau Seconde
Avant d'écrire le programme, on dessine souvent son **organigramme** : des cases pour les actions, des losanges pour les décisions, des flèches pour le chemin. La boucle se voit tout de suite : c'est une flèche qui **remonte**.
:::

```mermaid
flowchart TB
    D["Départ"] --> I["compteur = 0"]
    I --> C{"compteur<br/>< n ?"}
    C -->|"oui"| A["Action :<br/>percer un trou"]
    A --> K["compteur =<br/>compteur + 1"]
    K --> C
    C -->|"non"| F["Fin"]
```

> **À retenir** : un algorithme, c'est **séquence + condition + boucle**. La boucle remplace l'astuce de calcul par la répétition disciplinée d'un geste simple, jusqu'à ce que le travail soit fait.

::: facile
Un **organigramme** est le dessin d'un algorithme.
Les cases sont les actions.
Les losanges sont les questions.
Les flèches montrent le chemin.
Une flèche qui revient en arrière montre une boucle.
:::

# Les formules

## La boucle bornée « pour » : un nombre de tours connu

Quand on sait d'avance combien de fois répéter (40 trous à percer, 10 pièces à mesurer), on utilise une **boucle bornée**, écrite `for` en Python :

```python
for i in range(n):    # i prend les valeurs 0, 1, 2, ..., n-1
    ...               # le bloc décalé est répété n fois
```

`range(n)` fournit les **n** entiers de 0 à $n - 1$. La variable `i` sert de compteur : elle dit à quel tour on en est.

**Ce que cela représente.**

- **Données.** Une platine : 12 s de perçage et 3 s de déplacement par trou, soit $12 + 3 = 15$ s par tour.
- **Méthode.** On suit le programme dans un **tableau d'état** : une ligne par tour, une colonne par variable ; à chaque tour, `temps` prend la valeur `temps + 15`, soit $T_i = T_{i-1} + 15$.
- **Résultat.** `temps` vaut 15, puis 30, puis 45… (dessin) : après le tour numéro $i$, $T = 15 \times (i + 1)$.
- **Interprétation.** Le tableau d'état rend visible ce que la boucle fait en mémoire, tour après tour.

![1. Une platine de 40 trous en 5 rangées de 8, percés dans l'ordre en aller-retour. 2. Le tableau d'état des trois premiers tours : i = 0, 1, 2 et temps = 15, 30, 45 s](img/boucles-for.svg)

## La boucle non bornée « tant que » : on s'arrête quand c'est fini

Quand on ne sait pas d'avance combien de tours il faudra, on répète **tant qu'**une condition est vraie, avec une **boucle non bornée**, écrite `while` en Python :

```python
x = 1.0
while x**3 < 20:      # tant que le cube est trop petit...
    x = x + 0.5       # ...on avance d'un pas
print(x)              # premier x tel que x³ ≥ 20
```

**Ce que cela représente.**

- **Données.** La courbe de $x^3$, la ligne $y = 20$ et les essais $x = 1$ ; 1,5 ; 2 ; 2,5 ; 3.
- **Méthode.** Tant que $x^3 < 20$, on avance : $1^3 = 1$, $1{,}5^3 = 3{,}375$, $2^3 = 8$, $2{,}5^3 = 15{,}625$, tous $< 20$.
- **Résultat.** Au cinquième essai, $3^3 = 27 \geq 20$ : la condition est fausse, la boucle s'arrête avec $x = 3$.
- **Interprétation.** La **racine cubique** $\sqrt[3]{20} \approx 2{,}714$ est entre les deux derniers essais. Avec un pas de 0,01, la boucle ferait 172 tours et s'arrêterait à 2,72.

![La courbe y = x³ et la ligne y = 20 ; les essais de la boucle à x = 1 ; 1,5 ; 2 ; 2,5 (cube inférieur à 20, on continue) et x = 3 (cube 27, on s'arrête) ; la solution exacte, ≈ 2,714, est entre 2,5 et 3](img/boucles-while.svg)

## L'instruction conditionnelle : choisir un chemin

Une condition compare des valeurs et renvoie vrai ou faux (une valeur **booléenne**). Elle sert à décider (`if`) et à arrêter une boucle (`while`) :

```python
if 24.8 <= cote <= 25.2:     # la cote est dans la tolérance
    conformes = conformes + 1
else:
    rebuts = rebuts + 1
```

Les symboles comptent : `<=` (inférieur **ou égal**) inclut la borne, `<` l'exclut.

| Brique | Rôle | Exemple atelier |
|---|---|---|
| variable | mémoriser une valeur qui change | compteur de pièces, temps cumulé |
| séquence | enchaîner des actions | déplacer, percer, remonter |
| instruction conditionnelle `if` | choisir | « si la cote est hors tolérance, mettre au rebut » |
| boucle bornée `for` | répéter $n$ fois | percer 40 trous |
| boucle non bornée `while` | répéter jusqu'à un but | approcher une valeur cible |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Remonter<br/>une formule"] --> B["Boucles :<br/>essayer, répéter"]
    S["Statistiques<br/>(fil 4)"] --> B
    B --> D["Dichotomie :<br/>couper en deux"]
    D --> M["Moindres carrés :<br/>ajuster"]
```

Le cours sur les [équations](equations-calcul-litteral.md) remontait une formule **exactement**. La boucle résout **par essais**, ce qui marche même quand la formule ne se remonte pas. Les [statistiques](../fil-4-statistiques/statistiques-descriptives.md) du fil 4 rejoignent ici : compter, additionner, faire une moyenne, ce sont des boucles.

La suite rend la boucle plus maligne. La [dichotomie](dichotomie.md) garde la même boucle `while`, mais au lieu d'avancer à petits pas, elle coupe l'intervalle en deux à chaque tour : 20 tours suffisent là où il en faudrait des milliers. Les [moindres carrés](moindres-carres.md) utilisent des boucles pour ajuster un modèle à des mesures.

# Exemple travaillé

**Temps de cycle d'une platine.** Une platine reçoit 40 trous. Le perçage d'un trou dure 12 s, et le déplacement vers le trou suivant 3 s. Combien de temps dure le cycle complet ?

**Étape 1, choisir la boucle.** On connaît le nombre de répétitions, 40 : c'est une boucle `for`.

**Étape 2, initialiser avant, cumuler dedans, lire après.**

```python run
temps = 0                   # avant la boucle : on part de zéro
for i in range(40):         # 40 tours, i = 0 à 39
    temps = temps + 12 + 3  # dans la boucle : perçage + déplacement
print(temps, "s")           # après la boucle : on lit le résultat
print(f"{temps / 60:g} min")
```

Le programme affiche 600 s, soit 10 min.

**Étape 3, vérifier par une formule.** Chaque tour ajoute 15 s, et il y a 40 tours :

$$40 \times (12 + 3) = 40 \times 15 = 600 \text{ s} \;✓$$

![Le temps cumulé après chaque trou, T = 15 × n pour n de 0 à 40 : une suite de points alignés qui atteint 600 s au 40e trou ; 300 s à mi-parcours, au 20e trou](img/boucles-graphe-ex.svg)

**Sur le graphe.**

- **Points.** Chaque point est la valeur de `temps` après un tour ; ils sont alignés sur la droite $T = 15n$.
- **Lectures.** $T(20) = 15 \times 20 = 300$ s et $T(40) = 15 \times 40 = 600$ s.
- **Interprétation.** Chaque tour ajoute la même quantité, 15 s. Avec des trous différents, les marches seraient inégales : la formule ne marcherait plus, mais la boucle, si, en lisant le temps de chaque trou dans une liste.

**Étape 4, interpréter.** Le déplacement compte pour

$$\frac{3}{15} = 20\,\%$$

du cycle. Optimiser l'ordre de perçage pour raccourcir les déplacements est un vrai levier de productivité.

# Pièges classiques

> **Piège classique** : la boucle infinie. Dans un `while`, si rien ne change la condition, la boucle ne s'arrête jamais.
>
> Autre cas : attendre une égalité exacte. Avec `while x**3 != 20:` et un pas de 0,01, $x^3$ passe de $\approx 19{,}90$ à $\approx 20{,}12$ sans jamais valoir 20 exactement : la boucle tourne sans fin. On écrit plutôt `while x**3 < 20:`.

> **Piège n°2** : le décalage d'un tour. `for i in range(40)` fait **40** tours, avec `i` de 0 à 39. Croire qu'il en fait 39 ou 41 fausse le compte. Pour vérifier, on fait tourner l'algorithme à la main avec `range(2)` ou `range(3)`.

> **Piège n°3** : initialiser au mauvais endroit. Si `temps = 0` est écrit **dans** la boucle, le compteur est remis à zéro à chaque tour, et le programme affiche 15 au lieu de 600. Règle : initialiser **avant**, cumuler **dedans**, lire **après**.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le temps de vissage d'un robot

**Difficulté : 1/5**

**Énoncé.** Un robot met 10 s à se mettre en place, puis pose 12 vis, à raison de 4 s par vis. On calcule le temps total avec ce programme :

```python
t = 10
for i in range(12):
    t = t + 4
```

1. Combien de tours fait la boucle ?
2. Que vaut `t` après le premier tour ? Après le deuxième ?
3. Que vaut `t` à la fin ? Retrouver ce résultat par un seul calcul.

**Solution**

1. **Nombre de tours.** `range(12)` donne les valeurs de 0 à 11 : 12 tours, un par vis.
2. **Premiers tours.** $t = 10 + 4 = 14$, puis $t = 14 + 4 = 18$.
3. **Valeur finale.** Chaque tour ajoute 4 : $t = 10 + 12 \times 4 = 58$ s.

::: demonstration

**Données.** $t \leftarrow 10$, puis 12 fois $t \leftarrow t + 4$.

**On cherche.** La valeur de $t$ en fin de programme.

**Raisonnement.** Démonstration directe : on suit la variable tour par tour, puis on regroupe les ajouts.

**Étape 1.** La boucle bornée fait un tour pour chaque valeur $i = 0, 1, \ldots, 11$, soit 12 tours.

**Étape 2.** Après $k$ tours, on a ajouté $k$ fois 4 : $t = 10 + 4k$. Pour $k = 1$ et $k = 2$, on trouve 14 et 18.

**Étape 3.** Après les 12 tours :

$$t = 10 + 4 \times 12 = 10 + 48 = 58$$

**Conclusion.** Le vissage complet dure 58 s.

:::

```python run
SETUP = 10        # s
PER_SCREW = 4     # s
SCREWS = 12

t = SETUP
for i in range(SCREWS):
    t = t + PER_SCREW
print(f"temps total : {t} s")
print(f"calcul direct : {SETUP + SCREWS * PER_SCREW} s")
```

![Exercice 1 : la valeur de t après chaque tour de boucle, de 0 à 12 tours : 10 s au départ, puis 4 s de plus à chaque vis, jusqu'à t = 58 s au 12e tour](img/boucles-vis.svg)

**Sur le graphe.**

- **Premier point.** Le départ, avant la boucle : $t = 10$ s.
- **Points suivants.** Ils montent tous de la même marche, 4 s par tour.
- **Dernier point.** Au 12e tour, $t = 58$ s.
- **Interprétation.** Ajouter toujours la même quantité donne des points alignés : la boucle calcule ici une fonction affine.

## Exercice 2 — Lire une boucle

**Difficulté : 2/5**

Que vaut `s` après ce programme ?

```python
s = 0
for i in range(5):
    s = s + i
```

**Solution**

1. **Lister les valeurs de `i`.** `range(5)` donne 0, 1, 2, 3, 4 : cinq tours.
2. **Suivre `s` tour par tour.**

   | Tour | `i` | `s` après le tour |
   |---|---|---|
   | 1 | 0 | 0 |
   | 2 | 1 | 1 |
   | 3 | 2 | 3 |
   | 4 | 3 | 6 |
   | 5 | 4 | 10 |

   $$s = 0 + 1 + 2 + 3 + 4 = 10$$

   Attention : il y a bien cinq termes, mais le premier est 0. C'est la somme des entiers de 0 à 4, pas de 1 à 5 (qui ferait 15).

::: demonstration

**Données.** L'algorithme : $s \leftarrow 0$, puis pour $i$ allant de 0 à 4, $s \leftarrow s + i$.

**On cherche.** La valeur de $s$ en fin d'algorithme.

**Raisonnement.** Démonstration directe : on déroule la boucle bornée tour par tour.

**Étape 1.** La boucle bornée fait un tour pour chacune des valeurs $i = 0, 1, 2, 3, 4$, soit 5 tours.

**Étape 2.** Chaque tour ajoute $i$ à $s$, et $s$ vaut 0 au départ, donc :

$$s = 0 + 0 + 1 + 2 + 3 + 4$$

On additionne de gauche à droite : $0 + 1 = 1$, $1 + 2 = 3$, $3 + 3 = 6$, $6 + 4 = 10$.

$$s = 10$$

**Conclusion.** En fin d'algorithme, $s = 10$.

:::

```python run
s = 0
for i in range(5):
    s = s + i
    print("i =", i, "  s =", s)
print("valeur finale de s :", s)
```

![La valeur de s après chacun des cinq tours : 0, 1, 3, 6, 10 ; chaque marche a la hauteur de i](img/boucles-graphe-ex1.svg)

**Sur le graphe.**

- **Barres.** La valeur de `s` après chaque tour : 0, 1, 3, 6, 10.
- **Marches.** La marche entre deux barres vaut `i` : $s_{i} = s_{i-1} + i$, soit $+1$, $+2$, $+3$, $+4$.
- **Interprétation.** Les marches grandissent : ce n'est plus une droite comme dans l'exemple, où l'on ajoutait toujours 15.

## Exercice 3 — La boucle qui cherche √10

**Difficulté : 3/5**

On cherche un nombre $x$ tel que $x^2 = 10$ avec la boucle :

```python
x = 0
while x**2 < 10:
    x = x + 0.5
```

1. Quelle est la valeur finale de `x`, et combien de tours fait la boucle ?
2. Pourquoi cette valeur est-elle au-dessus de $\sqrt{10}$ ? Comment faire mieux ?

**Solution**

1. **Suivre les essais.** On essaie 0 ; 0,5 ; 1 ; 1,5 ; 2 ; 2,5 ; 3 : leurs carrés (0 ; 0,25 ; 1 ; 2,25 ; 4 ; 6,25 ; 9) sont tous inférieurs à 10, donc on continue. Puis $x = 3{,}5$ :

   $$3{,}5^2 = 12{,}25 \ge 10$$

   La condition devient fausse : la boucle s'arrête avec $x = 3{,}5$, après 7 tours (7 ajouts de 0,5).

2. **La boucle dépasse.** Elle s'arrête sur le **premier** essai qui dépasse la cible. La vraie solution, $\sqrt{10} \approx 3{,}162$, est entre 3 et 3,5 : l'erreur peut aller jusqu'à un pas, 0,5. Un pas de 0,01 donnerait 3,17, mais en 317 tours. Mieux : couper l'intervalle $[3 ; 3{,}5]$ en deux à chaque tour. C'est la [dichotomie](dichotomie.md), le cours suivant.

::: demonstration

**Données.** $x \leftarrow 0$, puis tant que $x^2 < 10$, $x \leftarrow x + 0{,}5$.

**On cherche.** La valeur finale de $x$ et le nombre de tours.

**Raisonnement.** Démonstration directe : on exprime $x$ après $k$ tours, puis on teste la condition aux deux tours qui encadrent l'arrêt.

**Étape 1.** Après $k$ tours, $x = 0{,}5k$. La boucle continue tant que $(0{,}5k)^2 < 10$.

**Étape 2.** Pour $k = 6$ :

$$x = 3$$

On calcule son carré et on le compare à 10 :

$$x^2 = 9 < 10$$

la boucle fait donc un tour de plus.

**Étape 3.** Pour $k = 7$ :

$$x = 3{,}5$$

On calcule son carré et on le compare à 10 :

$$x^2 = 12{,}25 \geq 10$$

la condition est fausse, la boucle s'arrête.

**Étape 4.** Comme $9 < 10 < 12{,}25$ et que la fonction carré est croissante sur $[0 ; +\infty[$, on a $3 < \sqrt{10} < 3{,}5$.

**Conclusion.** La boucle s'arrête avec $x = 3{,}5$ après 7 tours ; cette valeur dépasse $\sqrt{10}$ d'au plus un pas de 0,5.

:::

```python run
x = 0
tours = 0
while x**2 < 10:
    x = x + 0.5
    tours = tours + 1
print(f"x final : {x:g}   tours : {tours}".replace(".", ","))
print(f"racine de 10 : {10**0.5:.3f}".replace(".", ","))
```

![La courbe y = x² et la ligne y = 10 ; les essais de 0 à 3 par pas de 0,5 (carré inférieur à 10) et l'arrêt à 3,5 (carré 12,25) ; la solution √10 ≈ 3,162 entre 3 et 3,5](img/boucles-graphe-ex2.svg)

**Sur le graphe.**

- **Points verts.** Les essais où $x^2 < 10$ : la boucle continue.
- **Point orange.** $3{,}5^2 = 12{,}25 \geq 10$ : le premier au-dessus de la ligne, la boucle s'arrête.
- **Solution exacte.** La courbe croise la ligne en $\sqrt{10} \approx 3{,}162$.
- **Interprétation.** La boucle a encadré la solution entre 3 et 3,5, sans la trouver.

## Exercice 4 — Quand changer une meule ?

**Difficulté : 3/5**

**Énoncé.** Une meule neuve mesure 300 mm de diamètre. Chaque dressage lui retire 0,8 mm de diamètre. On la change dès que son diamètre passe sous 250 mm.

```python
d = 300
n = 0
while d >= 250:
    d = d - 0.8
    n = n + 1
```

1. Que comptent les variables `d` et `n` ?
2. Exprimer $d$ en fonction de $n$, puis trouver par le calcul la valeur de `n` à la sortie de la boucle.
3. Que vaut `d` à la sortie ?

**Solution**

1. **Les variables.** `d` est le diamètre de la meule ; `n` compte les dressages.
2. **Le calcul.** Après $n$ dressages, $d = 300 - 0{,}8n$. La boucle s'arrête au premier $n$ tel que $300 - 0{,}8n < 250$, c'est-à-dire $0{,}8n > 50$, soit $n > 62{,}5$. Donc $n = 63$.
3. **Diamètre final.** $d = 300 - 0{,}8 \times 63 = 249{,}6$ mm.

::: demonstration

**Données.** $d \leftarrow 300$, $n \leftarrow 0$ ; tant que $d \geq 250$ : $d \leftarrow d - 0{,}8$ et $n \leftarrow n + 1$.

**On cherche.** Les valeurs de $n$ et de $d$ à la sortie de la boucle.

**Raisonnement.** Démonstration directe : on exprime $d$ après $n$ tours, puis on résout l'inéquation qui arrête la boucle.

**Étape 1.** Chaque tour retire 0,8 et ajoute 1 à $n$, donc après $n$ tours :

$$d = 300 - 0{,}8n$$

**Étape 2.** La boucle s'arrête dès que $d < 250$ :

$$300 - 0{,}8n < 250$$

**Étape 3.** On retire 300 des deux membres :

$$-0{,}8n < -50$$

**Étape 4.** On divise par $-0{,}8$, qui est négatif : le sens de l'inégalité change.

$$n > 62{,}5$$

**Étape 5.** $n$ est entier : le premier entier qui convient est 63. Contrôle : pour $n = 62$, $d = 250{,}4 \geq 250$ ; pour $n = 63$, $d = 249{,}6 < 250$.

**Conclusion.** La boucle s'arrête avec $n = 63$ et $d = 249{,}6$ mm.

:::

```python run
NEW_DIAMETER = 300    # mm
PER_DRESSING = 0.8    # mm
LIMIT = 250           # mm

d = NEW_DIAMETER
n = 0
while d >= LIMIT:
    d = d - PER_DRESSING
    n = n + 1
print(f"n = {n} dressages ; d = {d:.1f} mm".replace(".", ","))
```

![Exercice 4 : diamètre de la meule après n dressages, d = 300 − 0,8 n (mm), pour n de 0 à 70 ; la limite 250 mm est franchie au 63e dressage, d = 249,6 mm ; au 62e, d = 250,4 mm](img/boucles-meule.svg)

**Sur le graphe.**

- **Points bleus.** Le diamètre après chaque dressage, sur la droite $d = 300 - 0{,}8n$.
- **Ligne rouge.** La limite de 250 mm.
- **Point orange.** Le 63e dressage, le premier sous la ligne : la boucle s'arrête là.
- **Interprétation.** La boucle trouve par essais ce que l'inéquation donne en trois lignes ; les deux méthodes se contrôlent l'une l'autre.

## Exercice 5 — Analyser des temps de cycle

**Difficulté : 4/5**

**Énoncé.** Une cellule d'usinage enregistre les durées de ses 12 derniers cycles, en secondes :

58 ; 61 ; 57 ; 63 ; 59 ; 60 ; 66 ; 58 ; 57 ; 62 ; 59 ; 60

1. Écrire un algorithme qui parcourt la liste et calcule, en un seul passage : la durée moyenne, la durée maximale et le numéro du cycle le plus long, et le nombre de cycles de plus de 60 s.
2. Donner les résultats.
3. Un élève initialise le maximum à 0. Un autre l'initialise à la première durée de la liste. Les deux méthodes donnent-elles ici le même résultat ? Laquelle est la plus sûre ?

**Solution**

1. **L'algorithme.**
   - **Avant la boucle.** Une somme à 0, un compteur à 0, le maximum égal à la première durée et son numéro à 1.
   - **Dans la boucle, pour chaque cycle.** Ajouter la durée à la somme ; si elle dépasse 60, ajouter 1 au compteur ; si elle dépasse le maximum, la garder avec son numéro.
   - **Après la boucle.** Diviser la somme par 12.
2. **Résultats.** La somme vaut 720, donc la moyenne est 60 s. Le maximum est 66 s, au cycle 7. Quatre cycles dépassent 60 s : 61, 63, 66 et 62.
3. **Initialisation.** Ici, toutes les durées sont positives : les deux méthodes trouvent 66. Mais partir de la première valeur marche toujours, même pour des valeurs négatives (un écart à une cote, par exemple) ; partir de 0 donnerait alors un maximum faux.

::: demonstration

**Données.** Les 12 durées de la liste.

**On cherche.** La moyenne, le maximum et sa position, le nombre de durées strictement supérieures à 60.

**Raisonnement.** Démonstration directe : on déroule la boucle en tenant à jour une somme, un compteur et le plus grand élément vu.

**Étape 1, la somme.** On additionne les 12 durées :

$$58 + 61 + 57 + 63 + 59 + 60 + 66 + 58 + 57 + 62 + 59 + 60 = 720$$

**Étape 2, la moyenne.**

$$\bar{t} = \frac{720}{12} = 60 \text{ s}$$

**Étape 3, le maximum.** Le maximum provisoire passe de 58 à 61 (cycle 2), à 63 (cycle 4), puis à 66 (cycle 7) ; aucune durée suivante ne dépasse 66.

**Étape 4, le compteur.** Les durées strictement supérieures à 60 sont 61, 63, 66 et 62 : le compteur vaut 4. Les deux durées égales à 60 ne comptent pas.

**Conclusion.** Moyenne 60 s, maximum 66 s au cycle 7, et 4 cycles de plus de 60 s.

:::

```python run
CYCLES = [58, 61, 57, 63, 59, 60, 66, 58, 57, 62, 59, 60]   # s
THRESHOLD = 60                                              # s

total = 0
slow = 0
longest = CYCLES[0]
longest_index = 1
for number, duration in enumerate(CYCLES, start=1):
    total = total + duration
    if duration > THRESHOLD:
        slow = slow + 1
    if duration > longest:
        longest = duration
        longest_index = number
print(f"moyenne : {total / len(CYCLES):g} s")
print(f"maximum : {longest} s au cycle {longest_index}")
print(f"cycles de plus de {THRESHOLD} s : {slow}")
```

![Exercice 5 : les 12 temps de cycle en secondes (58, 61, 57, 63, 59, 60, 66, 58, 57, 62, 59, 60) ; la moyenne 60 s en ligne violette ; 4 cycles au-dessus de 60 s en orange ; le maximum 66 s au cycle 7](img/boucles-cycles.svg)

**Sur le graphe.**

- **Barres orange.** Les 4 cycles de plus de 60 s, que le compteur a trouvés.
- **Ligne violette.** La moyenne, 60 s : les barres qui la dépassent compensent celles qui restent dessous.
- **Barre la plus haute.** Le cycle 7, à 66 s : c'est celui qu'il faut analyser en premier.
- **Interprétation.** Une seule boucle suffit à tirer trois informations d'une liste, si l'on prépare les bonnes variables avant d'y entrer.

## Exercice 6 — Trier un lot de pièces

**Difficulté : 4/5**

**Énoncé.** Un lot de 10 axes est contrôlé au micromètre. La cote demandée est 25 ± 0,2 mm, bornes comprises. Les mesures, en mm, sont :

25,1 ; 24,9 ; 25,2 ; 24,8 ; 25,0 ; 25,3 ; 24,95 ; 25,05 ; 24,7 ; 25,15

![1. Un axe et sa cote 25 ± 0,2 mm, soit de 24,8 à 25,2 mm. 2. L'organigramme du tri : pour chaque cote, si elle est entre 24,8 et 25,2, ajouter 1 aux conformes, sinon ajouter 1 aux rebuts](img/boucles-controle.svg)

1. Écrire l'algorithme qui compte les pièces conformes et calcule le taux de conformité.
2. Donner le résultat. Que deviendrait-il si on écrivait la condition avec `<` au lieu de `<=` ?
3. Le client accepte un lot si au moins 90 % des pièces sont conformes. Le lot est-il accepté ? Que faire ?

**Solution**

1. **L'algorithme.** Une boucle `for` sur les mesures, une condition dans la boucle, deux compteurs initialisés avant :

   ```python run
   cotes = [25.1, 24.9, 25.2, 24.8, 25.0, 25.3, 24.95, 25.05, 24.7, 25.15]
   conformes = 0
   rebuts = 0
   for c in cotes:
       if 24.8 <= c <= 25.2:
           conformes = conformes + 1
       else:
           rebuts = rebuts + 1
   print("conformes :", conformes, "rebuts :", rebuts)
   print(f"taux : {100 * conformes / len(cotes):g} %")
   ```

2. **Le résultat.** Deux pièces sortent de la tolérance : 25,3 (trop grande) et 24,7 (trop petite). Les 8 autres sont conformes :

   $$\text{taux} = \frac{8}{10} = 80\,\%$$

   Les pièces à 25,2 et 24,8 sont **sur** les bornes : elles sont conformes parce que les bornes sont comprises. Avec `<` au lieu de `<=`, elles seraient comptées comme rebuts, et le taux tomberait à

   $$\frac{6}{10} = 60\,\%$$

   Le choix du symbole, c'est la traduction exacte du contrat qualité.

3. **La décision.** $80\,\% < 90\,\%$ : **le lot est refusé** en l'état.

   - **Livrer.** On trie le lot à 100 % pour livrer les 8 bonnes pièces, puis on cherche la cause.
   - **Diagnostic.** Les deux rebuts sont de part et d'autre de la cote ; le réglage moyen est bon, $\bar{c} = 25{,}015$ mm : c'est la **dispersion** qui est trop forte.
   - **Action.** Regarder l'usure de l'outil, les vibrations ou le bridage, plutôt que de décaler le réglage.

::: demonstration

**Données.** Dix cotes en mm ; une cote est conforme si $24{,}8 \leq c \leq 25{,}2$ ; le lot est accepté si au moins 90 % des pièces sont conformes.

**On cherche.** Le taux de conformité et la décision.

**Raisonnement.** Raisonnement par disjonction de cas : bornes comprises, puis bornes exclues, avant de comparer au seuil.

**Étape 1.** On teste chaque cote. Sont hors tolérance $25{,}3 > 25{,}2$ et $24{,}7 < 24{,}8$. Les 8 autres vérifient la double inégalité, y compris $25{,}2$ et $24{,}8$, car les bornes sont comprises.

**Étape 2.** Le taux de conformité est :

$$\frac{8}{10} = 0{,}8$$

soit 80 %.

**Étape 3.** Avec des inégalités strictes, 25,2 et 24,8 seraient refusées et le taux serait :

$$\frac{6}{10} = 0{,}6$$

soit 60 %.

**Étape 4.** On compare au seuil : $80\,\% < 90\,\%$.

**Conclusion.** Le taux de conformité est de 80 % : le lot est refusé.

:::

```python run
cotes = [25.1, 24.9, 25.2, 24.8, 25.0, 25.3, 24.95, 25.05, 24.7, 25.15]
large = sum(1 for c in cotes if 24.8 <= c <= 25.2)
strict = sum(1 for c in cotes if 24.8 < c < 25.2)
taux = 100 * large / len(cotes)
print(f"taux bornes comprises : {taux:g} %")
print(f"taux bornes exclues : {100 * strict / len(cotes):g} %")
print(f"moyenne : {sum(cotes) / len(cotes):.3f} mm".replace(".", ","))
print("lot accepté" if taux >= 90 else "lot refusé")
```

![Les 10 cotes du lot en fonction du numéro de pièce, avec la bande de tolérance de 24,8 à 25,2 mm : 8 points dans la bande (dont deux sur les bornes), 25,3 au-dessus et 24,7 en dessous](img/boucles-graphe-ex3.svg)

**Sur le graphe.**

- **Points.** Une pièce par point, dans l'ordre où la boucle les lit ; la bande verte est la tolérance $[24{,}8 \,;\, 25{,}2]$.
- **Dans la bande.** Huit points, dont deux exactement sur les bornes (pièces 3 et 4).
- **Hors bande.** La pièce 6 sort par le haut (25,3), la pièce 9 par le bas (24,7).
- **Interprétation.** La dispersion déborde des deux côtés, alors que le centre du nuage reste proche de 25.

**Une boucle et une condition suffisent à trier un lot ; mais c'est l'écriture exacte de la condition, `<` ou `<=`, qui fait le contrat qualité.**

## Exercice 7 — Régler un tour avant que l'outil ne s'use trop (exercice pivot : usure d'outil)

**Difficulté : 5/5**

**Énoncé.** Un tour usine des axes de cote $25 \pm 0{,}2$ mm. À cause de l'usure de l'outil, la pièce numéro $k$ après un réglage mesure $24{,}85 + 0{,}013k$ mm : la première mesure 24,863 mm.

Le régleur recentre la machine dès qu'une pièce mesurée dépasse un seuil $S$ ; la pièce suivante repart alors à 24,863 mm. Une pièce prend 1 min, un réglage 5 min.

![Exercice 7 : la cote d'un axe sur l'intervalle de tolérance de 24,8 à 25,2 mm ; réglage à 24,85 mm ; l'usure ajoute 0,013 mm par pièce ; le régleur recentre dès qu'une pièce dépasse le seuil S, 25,15 mm ou 25,19 mm ; 1 min par pièce, 5 min par réglage](img/boucles-usure.svg)

**Rappel.** Résoudre une inéquation se fait comme pour une [équation](equations-calcul-litteral.md) : on fait la même opération des deux côtés, et le sens ne change pas quand on ajoute un nombre ou qu'on multiplie par un nombre positif.

**Rappel.** La [moyenne](../fil-4-statistiques/statistiques-descriptives.md) d'une série est la somme de ses valeurs divisée par leur nombre.

1. Écrire une boucle `while` qui trouve le numéro de la première pièce qui dépasse $S = 25{,}15$ mm.
2. Retrouver ce numéro en résolvant une inéquation.
3. Calculer la cote moyenne des pièces d'un cycle, du premier réglage au suivant.
4. Pour réduire les arrêts, on propose $S = 25{,}19$ mm. Combien de pièces par heure gagne-t-on ? Que se passe-t-il pour la dernière pièce du cycle ?

**Solution**

1. **La boucle.** On part de $k = 0$ et d'une cote nulle ; tant que la cote ne dépasse pas $S$, on ajoute 1 à $k$ et on recalcule la cote. La boucle s'arrête à $k = 24$ : la 24e pièce mesure 25,162 mm.
2. **L'inéquation.** $24{,}85 + 0{,}013k > 25{,}15$ donne $0{,}013k > 0{,}3$, puis $k > 23{,}08$. Le premier entier qui convient est 24.
3. **La moyenne.** Les cotes montent régulièrement de 24,863 à 25,162 mm : leur moyenne est celle des deux extrêmes, $(24{,}863 + 25{,}162) / 2 = 25{,}0125$ mm, presque au centre de la tolérance.
4. **Seuil à 25,19 mm.** $k > 26{,}15$, donc le cycle compte 27 pièces. Le rendement passe de $24 / 29 \times 60 \approx 49{,}7$ à $27 / 32 \times 60 \approx 50{,}6$ pièces par heure. Mais la 27e pièce mesure 25,201 mm : elle sort de la tolérance.

::: demonstration

**Données.** Cote de la pièce $k$ : $24{,}85 + 0{,}013k$ mm ; tolérance $[24{,}8 \,;\, 25{,}2]$ ; seuil $S = 25{,}15$ ou $25{,}19$ mm ; 1 min par pièce, 5 min par réglage.

**On cherche.** La pièce qui déclenche le réglage, la moyenne d'un cycle et le rendement pour chaque seuil.

**Raisonnement.** Démonstration directe : on résout l'inéquation d'arrêt de la boucle, on calcule une moyenne, puis on compare deux rendements.

**Étape 1, l'inéquation.** La boucle s'arrête à la première pièce qui vérifie :

$$24{,}85 + 0{,}013k > 25{,}15$$

**Étape 2, on retire 24,85 des deux côtés.**

$$0{,}013k > 0{,}3$$

**Étape 3, on divise par 0,013, qui est positif.**

$$k > 23{,}08$$

Le premier entier qui convient est $k = 24$, de cote $24{,}85 + 0{,}013 \times 24 = 25{,}162$ mm.

**Étape 4, la moyenne.** On groupe la 1re et la 24e pièce, la 2e et la 23e, et ainsi de suite : chaque paire a la même somme, $24{,}863 + 25{,}162 = 50{,}025$. Les 12 paires donnent une somme de $12 \times 50{,}025 = 600{,}3$ mm, d'où la moyenne :

$$\frac{600{,}3}{24} = 25{,}0125 \text{ mm}$$

**Étape 5, le rendement à 25,15 mm.** Un cycle dure $24 + 5 = 29$ min pour 24 pièces : $24 / 29 \times 60 \approx 49{,}7$ pièces par heure.

**Étape 6, le seuil à 25,19 mm.** Le même calcul donne $0{,}013k > 0{,}34$, soit $k > 26{,}15$ : $k = 27$. Le cycle dure 32 min pour 27 pièces, soit environ 50,6 pièces par heure. La 27e pièce mesure $24{,}85 + 0{,}013 \times 27 = 25{,}201$ mm, au-dessus de 25,2 mm.

**Conclusion.** Avec $S = 25{,}15$ mm, la 24e pièce déclenche le réglage, la moyenne vaut 25,0125 mm et toutes les pièces sont bonnes. Le seuil de 25,19 mm ne gagne qu'environ 0,9 pièce par heure et produit une pièce hors tolérance à chaque cycle.

:::

```python run
START = 24.85          # mm, cote avant la première pièce
WEAR = 0.013           # mm par pièce
UPPER = 25.2           # mm, limite haute
PART_TIME = 1          # min
SETTING_TIME = 5       # min
MINUTES_PER_HOUR = 60


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


def cycle(threshold):
    k = 0
    size = 0
    while size <= threshold:
        k = k + 1
        size = START + WEAR * k
    return k, size

for threshold in (25.15, 25.19):
    parts, last = cycle(threshold)
    sizes = [START + WEAR * k for k in range(1, parts + 1)]
    rate = parts / (parts * PART_TIME + SETTING_TIME) * MINUTES_PER_HOUR
    print(f"S = {fr(threshold, 2)} : {parts} pièces, dernière à {fr(last)} mm, moyenne {fr(sum(sizes) / parts, 4)} mm")
    print(f"   {fr(rate, 1)} pièces par heure ; dernière pièce bonne : {'oui' if last <= UPPER else 'non'}")
```

![Exercice 7 : cote de chaque pièce sur deux cycles ; seuil S = 25,15 (bleu) : la 24e pièce, à 25,162 mm, déclenche le réglage ; seuil S = 25,19 (orange) : la 27e pièce sort à 25,201 mm, au-dessus de la limite 25,2 ; moyenne d'un cycle à S = 25,15 : 25,0125 mm](img/boucles-usure-graphe.svg)

**Sur le graphe.**

- **Points bleus.** Deux cycles avec $S = 25{,}15$ mm : la cote monte de 0,013 mm par pièce, puis retombe après le réglage.
- **Point bleu marqué.** La 24e pièce, à 25,162 mm, juste au-dessus de la ligne violette du seuil.
- **Cercles orange.** Avec $S = 25{,}19$ mm, la montée continue jusqu'à la 27e pièce, à 25,201 mm, au-dessus de la limite rouge.
- **Ligne verte.** La moyenne d'un cycle, 25,0125 mm, presque au centre de la tolérance.
- **Interprétation.** Le seuil doit laisser au moins un pas d'usure de marge sous la limite de tolérance.

**Décision : on garde le seuil de 25,15 mm ; le seuil de 25,19 mm ne gagne qu'environ une pièce par heure et fait sortir une pièce de la tolérance à chaque cycle.**

# Ce qu'il faut retenir

- Un algorithme, c'est séquence + instruction conditionnelle + boucle.
- Boucle bornée `for` quand le nombre de tours est connu, boucle non bornée `while` quand on s'arrête sur une condition.
- `for i in range(n)` fait $n$ tours, avec $i$ allant de 0 à $n - 1$.
- `while condition` répète tant que la condition est vraie.
- Initialiser avant, cumuler dedans, lire après.
- La boucle résout par essais ce que la formule ne sait pas remonter ; elle s'arrête sur le premier essai qui dépasse.
- Image mentale : l'opérateur qui répète le même geste et coche une case à chaque pièce.
- En GMP : temps de cycle, tri de pièces, programmes de commande numérique, calculs numériques.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Répéter $n$ fois une action | `for i in range(n)` | Les formules, exercice 1 |
| Répéter jusqu'à une cible | `while condition` | Les formules, exercice 3 |
| Cumuler une somme | initialiser avant, cumuler dedans, lire après | Exemple travaillé |
| Suivre un programme à la main | tableau d'état, une ligne par tour | Exercice 2 |
| Prévoir l'arrêt d'une boucle `while` | résoudre l'inéquation de la condition | Exercices 4 et 7 |
| Moyenne, maximum et compteur en un passage | préparer les variables avant la boucle | Exercice 5 |
| Compter des pièces conformes | boucle + condition + compteur | Exercice 6 |
| Éviter la boucle infinie | une condition qui finit par devenir fausse, `<` plutôt que `!=` | Piège classique |

# Ressources et liens

- [YouTube — boucles for et while en Python, seconde](https://www.youtube.com/results?search_query=boucle+for+while+python+seconde)
- [YouTube — algorithmique et organigrammes, cours et exemples](https://www.youtube.com/results?search_query=algorithmique+organigramme+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
