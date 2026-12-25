---
id: Timmy-MAT-ALG-ABOU-001
titre: Algorithmique et boucles : faire répéter la machine
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, algorithme, boucle, condition, organigramme, Python, contrôle qualité]
metiers: [Programmation machine-outil, Automatisme, Qualité]
ordre: 2
resume: Un ordinateur sait répéter le même geste des milliers de fois sans se tromper. Il faut lui dire quoi répéter et quand s'arrêter. Avec trois briques, la séquence, la condition et la boucle, vous saurez cumuler un temps, trier des pièces ou approcher une solution par essais.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [équations et calcul littéral](equations-calcul-litteral.md) · **Sert à** : [dichotomie](dichotomie.md) (Tle) → [moindres carrés](moindres-carres.md) (BUT), [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4), [boucles en Python](../../informatique/python/boucles-python.md) (BUT)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · algorithmique et programmation : variables et affectation, instruction conditionnelle, boucle bornée, boucle non bornée

**À la fin de ce cours, vous saurez :**

- suivre un programme à la main, tour par tour (exercices 1 et 2) ;
- choisir entre une boucle `for` et une boucle `while` (exercices 1, 4 et 5) ;
- prévoir quand une boucle `while` s'arrête (exercices 3, 4 et 7) ;
- calculer une somme, une moyenne et un maximum en un seul passage (exercice 5) ;
- trier des pièces avec une condition (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Quand la formule ne se remonte plus

<!-- zone-niveau essayer-quand-formule-bloque : 3ème → Seconde -->
::: niveau 3ème
Au cours précédent, on remontait une formule en défaisant ses opérations. Ça ne marche pas toujours. Un réservoir cubique doit contenir 20 litres, soit 20 dm³ : quelle arête lui donner ? Il faut un nombre $x$ tel que $x \times x \times x = 20$, et aucune opération apprise en 3ème ne défait « mettre au cube ».

On peut pourtant **essayer** : $2 \times 2 \times 2 = 8$, trop petit ; $3 \times 3 \times 3 = 27$, trop grand ; l'arête est entre 2 et 3 dm. On essaie 2,5, puis 2,7… À la main, c'est long.

Dans Scratch, le bloc « répéter jusqu'à » fait ces essais à notre place, très vite. Il faut lui dire exactement **quoi répéter** (ajouter un petit pas à $x$) et **quand s'arrêter** (quand le cube atteint 20). Une telle liste d'instructions s'appelle un **algorithme**.
:::

::: niveau Seconde
Au cours précédent, on remontait une formule en défaisant ses opérations. Ça ne marche pas toujours. Un réservoir cubique doit contenir 20 litres, soit 20 dm³ : quelle arête lui donner ? Il faut un nombre $x$ tel que $x^3 = 20$, et aucune opération apprise en 3ème ne défait « mettre au cube ».

On peut pourtant s'en sortir en **essayant** : $2^3 = 8$, trop petit ; $3^3 = 27$, trop grand ; l'arête est entre 2 et 3 dm. On essaie 2,5, puis 2,7… C'est long à la main, mais une machine le fait très vite. Il faut lui dire exactement **quoi répéter** et **quand s'arrêter**. Une telle liste d'instructions s'appelle un **algorithme**.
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

Donner une valeur à une variable s'appelle une **affectation**. On la note $s \leftarrow s + i$ dans un algorithme écrit en français, et `s = s + i` en Python. Les deux se lisent « $s$ prend la valeur $s + i$ » : ce n'est pas une équation.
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

Si chaque tour ajoute la même quantité $r$ à une variable qui valait $v_0$ avant la boucle, elle vaut après $n$ tours :

$$v = v_0 + n \times r$$

- $v_0$ : la valeur de la variable avant la boucle ;
- $r$ : la quantité ajoutée à chaque tour ;
- $n$ : le nombre de tours.

Par exemple, une variable part de 5 et gagne 2 à chaque tour. Après 10 tours, elle vaut $5 + 10 \times 2 = 25$.

::: demonstration La valeur après n tours

**Données.** Une variable vaut $v_0$ avant la boucle. La boucle `for i in range(n)` ajoute $r$ à cette variable à chaque tour.

**On cherche.** La valeur $v$ de la variable après la boucle.

**Raisonnement.** Démonstration directe : on compte les tours, puis les ajouts.

**Étape 1, compter les tours.** La variable `i` prend les valeurs $0, 1, \ldots, n - 1$. De 1 à $n - 1$, il y a $n - 1$ entiers ; avec le 0, cela fait $n$ valeurs, donc $n$ tours.

**Étape 2, compter les ajouts.** Après un tour, la variable vaut $v_0 + r$. Après deux tours, elle vaut $v_0 + 2r$. Chaque tour ajoute $r$ une fois de plus.

**Conclusion.** Après $n$ tours, on a ajouté $n$ fois $r$, donc $v = v_0 + n \times r$, dans l'unité de la variable.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de première générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe632annexe1063168pdf-84156.pdf), « Calcul du terme général d'une suite arithmétique », démonstration au programme. Pour les valeurs de `range(n)` : [Jean-Philippe Préaux, *Bases de programmation en Python*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Boucle for »](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Chapitre2_programmation.pdf)

:::

**Ce que cela représente.**

- **Données.** Une platine, c'est-à-dire une plaque épaisse : 12 s de perçage et 3 s de déplacement par trou, soit $12 + 3 = 15$ s par tour.
- **Méthode.** On suit le programme dans un **tableau d'état** : une ligne par tour, une colonne par variable. À chaque tour, `temps` prend la valeur `temps + 15`. La formule s'applique avec $v_0 = 0$ et $r = 15$.
- **Résultat.** `temps` vaut 15, puis 30, puis 45… (dessin). Après $n$ tours, $T = 15 \times n$, en secondes. Attention : au tour numéro $n$, `i` vaut $n - 1$.
- **Interprétation.** Le tableau d'état rend visible ce que la boucle fait en mémoire, tour après tour.

![1. Une platine de 40 trous en 5 rangées de 8, percés dans l'ordre en aller-retour. 2. Le tableau d'état des trois premiers tours : i = 0, 1, 2 et temps = 15, 30, 45 s](img/boucles-for.svg)

## La boucle non bornée « tant que » : on s'arrête quand c'est fini

Quand on ne sait pas d'avance combien de tours il faudra, on répète **tant qu'une condition est vraie**. C'est une **boucle non bornée**, écrite `while` en Python :

```python
x = 1.0
while x**3 < 20:      # tant que le cube est trop petit...
    x = x + 0.5       # ...on avance d'un pas
print(x)              # premier x tel que x³ ≥ 20
```

Avancer ainsi à petits pas s'appelle un **balayage**. Il marche ici parce que la fonction cube est croissante : quand $x$ grandit, $x^3$ grandit aussi. La boucle s'arrête sur la solution exacte $\alpha$ (lettre grecque « alpha ») ou juste après, à moins d'un pas :

$$\alpha \leq x < \alpha + p$$

Le nombre de tours $n$ est le premier entier qui vérifie :

$$n \geq \frac{\alpha - x_0}{p}$$

- $x_0$ : la valeur de départ, plus petite que $\alpha$ ;
- $p$ : le **pas**, un nombre positif ajouté à chaque tour ;
- $x$ : la valeur de la variable quand la boucle s'arrête.

Par exemple, on cherche $x^2 = 49$ à partir de 0, avec un pas de 2. La solution est $\alpha = 7$ et $7 / 2 = 3{,}5$ : la boucle fait 4 tours et s'arrête à 8.

::: demonstration L'arrêt d'un balayage

**Données.** Une fonction $f$ strictement croissante sur l'intervalle parcouru, une cible $c$ et le nombre $\alpha$ tel que $f(\alpha) = c$. La boucle part de $x_0 < \alpha$ et ajoute $p > 0$ tant que $f(x) < c$.

**On cherche.** La valeur finale de $x$ et le nombre $n$ de tours.

**Raisonnement.** Démonstration directe : on traduit la condition de la boucle en une comparaison entre $x$ et $\alpha$, puis on isole $n$.

**Étape 1, après $k$ tours.** On a ajouté $k$ fois le pas : $x = x_0 + k \times p$.

**Étape 2, l'arrêt.** On compare le dernier essai et celui d'avant.

:::: calcul De la condition au nombre de tours
- [3] Comme $f(\alpha) = c$, la condition $f(x) < c$ s'écrit :

  $$f(x) < f(\alpha)$$

- [4] La fonction $f$ est strictement croissante : les nombres se rangent dans le même ordre que leurs images. La boucle continue donc tant que $x < \alpha$.
- [4] Après $n - 1$ tours, la condition est encore vraie ; après $n$ tours, elle est fausse :

  $$x_0 + (n - 1) \times p < \alpha \leq x_0 + n \times p$$

- [3] La valeur finale est $x = x_0 + n \times p$. L'inégalité de gauche s'écrit donc $x - p < \alpha$, c'est-à-dire $x < \alpha + p$.
- [1] On retire $x_0$, puis on divise par $p$, qui est positif :

  $$n - 1 < \frac{\alpha - x_0}{p} \leq n$$

::::

**Conclusion.** La valeur finale vérifie $\alpha \leq x < \alpha + p$, et $n$ est le premier entier au moins égal à $(\alpha - x_0) / p$. Le nombre $n$ est sans unité.

**Source.** [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A), exemple d'algorithme : encadrer $\sqrt{2}$ par balayage.

:::

**Ce que cela représente.**

- **Données.** La courbe de $x^3$, la ligne $y = 20$ et les essais $x = 1$ ; 1,5 ; 2 ; 2,5 ; 3.
- **Méthode.** Tant que $x^3 < 20$, on avance : $1^3 = 1$, $1{,}5^3 = 3{,}375$, $2^3 = 8$, $2{,}5^3 = 15{,}625$, tous $< 20$.
- **Résultat.** Au cinquième essai, $3^3 = 27 \geq 20$ : la condition est fausse, la boucle s'arrête avec $x = 3$.
- **Interprétation.** La solution exacte, $\alpha \approx 2{,}714$, est entre les deux derniers essais. On l'appelle la **racine cubique** de 20. Avec un pas de 0,01, $(2{,}714 - 1) / 0{,}01 = 171{,}4$ : la boucle ferait 172 tours et s'arrêterait à 2,72.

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

Chaque valeur a un **type** : entier (`40`), nombre à virgule, dit **flottant** (`24.8`), booléen (`True`, `False`) ou chaîne de caractères, c'est-à-dire du texte (`"conforme"`). En Python, la virgule d'un nombre s'écrit avec un point.

| Brique | Rôle | Exemple atelier |
|---|---|---|
| variable | mémoriser une valeur qui change | compteur de pièces, temps cumulé |
| séquence | enchaîner des actions | déplacer, percer, remonter |
| instruction conditionnelle `if` | choisir | « si la cote est hors tolérance, mettre au rebut » |
| boucle bornée `for` | répéter $n$ fois | percer 40 trous |
| boucle non bornée `while` | répéter jusqu'à un but | approcher une valeur cible |

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $n$ | nombre de tours | 40 trous |
| $v_0$ | valeur avant la boucle | temps de mise en place |
| $r$ | quantité ajoutée à chaque tour | 15 s par trou |
| $x_0$ | premier essai d'un balayage | arête de 1 dm |
| $p$ | pas du balayage | 0,01 dm |
| $\alpha$ | solution exacte | arête d'un cube de 20 dm³ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Remonter<br/>une formule"] --> B["Boucles :<br/>essayer, répéter"]
    S["Statistiques<br/>(fil 4)"] --> B
    B --> D["Dichotomie :<br/>couper en deux"]
    D --> M["Moindres carrés :<br/>ajuster"]
```

Le cours sur les [équations](equations-calcul-litteral.md) remontait une formule **exactement**. La boucle résout **par essais**, ce qui marche même quand la formule ne se remonte pas. Les [statistiques](../fil-4-statistiques/statistiques-descriptives.md) du fil 4 s'en servent aussi : pour compter, additionner ou faire une moyenne, la machine utilise des boucles.

La suite rend la boucle plus maligne. La [dichotomie](dichotomie.md) coupe l'intervalle en deux à chaque tour, au lieu d'avancer à petits pas. Sur un intervalle de longueur 1, 10 tours donnent une précision de 0,001 ; un balayage en demanderait jusqu'à 1 000. Les [moindres carrés](moindres-carres.md) utilisent des boucles pour ajuster un modèle à des mesures.

# Bonnes pratiques

- **Écrire l'algorithme en français d'abord.** On le traduit en Python ensuite. Si la phrase n'est pas claire, le programme ne le sera pas non plus.
- **Choisir la boucle par une question.** « Est-ce que je connais le nombre de tours avant de commencer ? » Oui : `for`. Non : `while`.
- **Prévoir l'arrêt avant de lancer.** Pour un `while`, on nomme la variable qui change à chaque tour et qui finit par rendre la condition fausse.
- **Tester sur un petit cas.** On déroule 2 ou 3 tours à la main dans un tableau d'état, puis on compare avec le programme.
- **Donner des noms du métier.** `conformes` et `rebuts` se relisent sans effort ; `a` et `b` demandent de deviner.
- **Prévoir une limite de tours.** Un compteur de tours avec un maximum arrête une boucle `while` mal écrite, au lieu de la laisser tourner sans fin.

# Exemple travaillé

**Temps de cycle d'une platine.** Une platine reçoit 40 trous. Le perçage d'un trou dure 12 s. Après chaque trou, y compris le dernier, l'outil se déplace pendant 3 s. Combien de temps dure le cycle complet ?

**Étape 1, choisir la boucle.** On connaît le nombre de répétitions, 40 : c'est une boucle `for`.

**Étape 2, initialiser avant, cumuler dedans, lire après.**

```python run
temps = 0                   # avant la boucle : on part de zéro
for i in range(40):         # 40 tours, i = 0 à 39
    temps = temps + 12 + 3  # dans la boucle : perçage + déplacement
print(temps, "s")           # après la boucle : on lit le résultat
print(f"{temps / 60:g} min")
```

L'instruction `print` affiche ce qu'on met entre ses parenthèses. Dans un texte précédé de `f`, ce qui est entre accolades est remplacé par sa valeur. Le programme affiche 600 s, soit 10 min.

**Étape 3, vérifier par une formule.** Chaque tour ajoute 15 s, et il y a 40 tours :

$$40 \times (12 + 3) = 40 \times 15 = 600 \text{ s} \;✓$$

![Le temps cumulé après chaque trou, T = 15 × n pour n de 0 à 40 : une suite de points alignés qui atteint 600 s au 40e trou ; 300 s à mi-parcours, au 20e trou](img/boucles-graphe-ex.svg)

**Sur le graphe.**

- **Points.** Chaque point est la valeur de `temps` après un tour ; ils sont alignés sur la droite $T = 15n$.
- **Lectures.** $T(20) = 15 \times 20 = 300$ s et $T(40) = 15 \times 40 = 600$ s.
- **Interprétation.** Chaque tour ajoute la même quantité, 15 s. Avec des trous différents, les marches seraient inégales : la formule ne marcherait plus, mais la boucle, si, en lisant le temps de chaque trou dans une liste.

**Étape 4, interpréter.** À chaque tour, le déplacement prend 3 s sur 15, soit

$$\frac{3}{15} = 20\,\%$$

du cycle. Même avec des déplacements instantanés, on ne gagnerait donc pas plus de 20 % du temps. Le reste se joue sur le perçage.

## Comparatif : une formule, une boucle `for` ou une boucle `while` ?

La platine de 40 trous peut se traiter de trois façons. Aucune n'est toujours la meilleure.

| Critère | Formule | Boucle `for` | Boucle `while` |
|---|---|---|---|
| Nombre de tours connu d'avance | nécessaire | nécessaire | inutile |
| Durées différentes d'un trou à l'autre | ne marche plus | marche, avec une liste | marche, avec une liste |
| Question posée | « combien en tout ? » | « combien en tout, et après chaque trou ? » | « combien de trous avant la pause ? » |
| Risque principal | formule mal choisie | décalage d'un tour | boucle infinie |

La troisième question change le problème : l'opérateur dispose de 8 minutes, soit 480 s, avant la pause. Combien de trous entiers peut-il percer ? On ne connaît pas le nombre de tours, c'est donc une boucle `while`.

```python run
TIME_PER_HOLE = 15    # s
AVAILABLE = 480       # s

elapsed = 0
holes = 0
while elapsed + TIME_PER_HOLE <= AVAILABLE:
    elapsed = elapsed + TIME_PER_HOLE
    holes = holes + 1
print(f"trous percés : {holes} ; temps utilisé : {elapsed} s")
```

Le programme affiche 32 trous et 480 s. La condition teste le temps **après** le trou suivant : on ne commence un trou que s'il peut être fini. Ici, une division suffit pour vérifier : $480 / 15 = 32$. Avec des durées inégales, il faudrait la boucle.

# Pièges classiques

> **Piège classique** : attendre une égalité exacte, et tourner sans fin.
>
> - **Copie fautive.** « Je cherche $x^3 = 20$ par pas de 0,01, avec `while x**3 != 20:`. »
> - **Diagnostic.** `!=` veut dire « différent de ». Or $x^3$ passe de 19,90 à 20,12 environ, sans jamais valoir 20 : la **boucle** est **infinie**.
> - **Correction.** On écrit `while x**3 < 20:`. Il faut une condition qui finit par devenir fausse.

> **Piège n°2** : se tromper d'un tour.
>
> - **Copie fautive.** « `range(40)` s'arrête à 39, donc la boucle fait 39 tours. »
> - **Diagnostic.** Le premier tour a lieu avec `i` égal à 0 : il compte aussi.
> - **Correction.** De 0 à 39, il y a 40 valeurs, donc 40 tours. Pour vérifier, on déroule `range(3)` : 0, 1, 2, soit 3 tours.

> **Piège n°3** : remettre le compteur à zéro dans la boucle.
>
> - **Copie fautive.** La ligne `temps = 0` est écrite **dans** la boucle des 40 trous.
> - **Diagnostic.** Chaque tour efface le travail du précédent : le programme affiche 15 au lieu de 600.
> - **Correction.** On initialise **avant** la boucle, on cumule **dedans**, on lit **après**.

> **Piège n°4** : confondre `=` et `==`.
>
> - **Copie fautive.** « Si $n$ vaut 3, j'écris `if n = 3:`. »
> - **Diagnostic.** Un seul signe **range** une valeur dans la variable. Python refuse cette ligne et signale une erreur de syntaxe.
> - **Correction.** On écrit `if n == 3:`. Deux signes **posent la question** « est-ce égal à 3 ? ».

> **Piège n°5** : mal décaler une ligne. En Python, c'est le décalage qui dit ce qui est dans la boucle.
>
> - **Copie fautive.** La ligne `print(temps)` est décalée sous le `for`, comme le cumul.
> - **Diagnostic.** Elle s'exécute à chaque tour : le programme affiche 40 lignes au lieu d'une.
> - **Correction.** On ramène `print(temps)` contre la marge. Le cumul, lui, reste décalé : sans aucune ligne décalée sous le `for`, Python signale une erreur.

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

**Données.** Durée de mise en place $t_0 = 10$ s ; durée par vis $p = 4$ s ; nombre de vis $n = 12$. Le programme : $t \leftarrow t_0$, puis $n$ fois $t \leftarrow t + p$ (la flèche se lit « prend la valeur »).

**On cherche.** La valeur de $t$ en fin de programme.

**Raisonnement.** Démonstration directe : on suit la variable tour par tour avec des lettres, on regroupe les ajouts, puis on remplace.

**Étape 1, le nombre de tours.** La boucle bornée fait un tour pour chaque valeur $i = 0, 1, \ldots, n - 1$, soit $n$ tours.

**Étape 2, après $k$ tours.** On a ajouté $k$ fois $p$ à la valeur de départ :

$$t = t_0 + k \times p$$

**Étape 3, à la fin.** Le dernier tour est le tour numéro $n$, donc $k = n$ :

$$t = t_0 + n \times p$$

**Étape 4, application numérique.**

$$t = 10 + 12 \times 4 = 10 + 48 = 58$$

Pour $k = 1$ et $k = 2$, la formule de l'étape 2 donne bien 14 et 18.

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
- **Marches.** La marche entre deux barres est la valeur de `i` que le tour ajoute : $+1$, $+2$, $+3$, $+4$.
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

1. **Suivre les essais.** On essaie 0 ; 0,5 ; 1 ; 1,5 ; 2 ; 2,5 ; 3. Leurs carrés sont 0 ; 0,25 ; 1 ; 2,25 ; 4 ; 6,25 ; 9. Ils sont tous inférieurs à 10, donc on continue. Puis $x = 3{,}5$ :

   $$3{,}5^2 = 12{,}25 \ge 10$$

   La condition devient fausse : la boucle s'arrête avec $x = 3{,}5$, après 7 tours (7 ajouts de 0,5).

2. **La boucle dépasse.** Elle s'arrête sur le **premier** essai qui atteint ou dépasse la cible. La vraie solution, $\sqrt{10} \approx 3{,}162$, est entre 3 et 3,5. L'erreur est toujours plus petite qu'un pas, ici 0,5. Un pas de 0,01 donnerait 3,17, mais en 317 tours. Mieux : couper l'intervalle $[3 \,;\, 3{,}5]$ en deux à chaque tour. C'est la [dichotomie](dichotomie.md), le cours suivant.

::: demonstration

**Données.** Pas $p = 0{,}5$ ; cible $c = 10$. Le programme : $x \leftarrow 0$, puis tant que $x^2 < c$, $x \leftarrow x + p$.

**On cherche.** La valeur finale de $x$ et le nombre de tours.

**Raisonnement.** Démonstration directe : on exprime $x$ après $k$ tours, on trouve la condition d'arrêt avec des lettres, puis on remplace.

**Étape 1, après $k$ tours.** On a ajouté $k$ fois le pas :

$$x = k \times p$$

**Étape 2, l'arrêt.** La boucle s'arrête au premier $k$ qui rend la condition fausse :

$$(k \times p)^2 \geq c$$

**Étape 3, encadrer la solution.** On détaille le passage des carrés aux nombres.

:::: calcul De l'encadrement des carrés à celui de la solution
- [3] Au tour numéro $k$, le carré atteint $c$ ; au tour précédent, il était encore plus petit :

  $$\big((k - 1) \times p\big)^2 < c \leq (k \times p)^2$$

- [4] La fonction carré est croissante sur $[0 \,;\, +\infty[$ : des nombres positifs se rangent dans le même ordre que leurs carrés.
- [4] Le nombre positif de carré $c$ est $\sqrt{c}$, donc :

  $$(k - 1) \times p < \sqrt{c} \leq k \times p$$

- [1] La solution est dans le dernier pas fait par la boucle, de largeur $p$.
::::

**Étape 4, application numérique.** Pour $k = 6$, $x = 3$ et on teste :

$$3^2 = 9 < 10$$

La boucle continue. Pour $k = 7$, $x = 3{,}5$ et on teste :

$$3{,}5^2 = 12{,}25 \geq 10$$

La boucle s'arrête, et $3 < \sqrt{10} \leq 3{,}5$.

**Conclusion.** La boucle s'arrête avec $x = 3{,}5$ après 7 tours ; cette valeur dépasse $\sqrt{10}$ de moins d'un pas, 0,5. Tous ces nombres sont sans unité.

:::

```python run
x = 0
turns = 0
while x**2 < 10:
    x = x + 0.5
    turns = turns + 1
print(f"x final : {x:g}   tours : {turns}".replace(".", ","))
print(f"racine de 10 : {10**0.5:.3f}".replace(".", ","))
```

![La courbe y = x² et la ligne y = 10 ; les essais de 0 à 3 par pas de 0,5 (carré inférieur à 10) et l'arrêt à 3,5 (carré 12,25) ; la solution √10 ≈ 3,162 entre 3 et 3,5](img/boucles-graphe-ex2.svg)

**Sur le graphe.**

- **Points verts.** Les essais où $x^2 < 10$ : la boucle continue.
- **Point orange.** $3{,}5^2 = 12{,}25 \geq 10$ : c'est le premier point au-dessus de la ligne, la boucle s'arrête.
- **Solution exacte.** La courbe croise la ligne en $\sqrt{10} \approx 3{,}162$.
- **Interprétation.** La boucle a encadré la solution entre 3 et 3,5, sans la trouver.

## Exercice 4 — Quand changer une meule ?

**Difficulté : 3/5**

**Énoncé.** Une meule neuve mesure 300 mm de diamètre. Pour lui redonner une surface nette, on la **dresse** : chaque dressage retire 0,8 mm de diamètre. On la change dès que son diamètre passe sous 250 mm.

```python
d = 300
n = 0
while d >= 250:
    d = d - 0.8
    n = n + 1
```

1. Que représentent les variables `d` et `n` ?
2. Exprimer $d$ en fonction de $n$, puis trouver par le calcul la valeur de `n` à la sortie de la boucle.
3. Que vaut `d` à la sortie ?

**Solution**

1. **Les variables.** `d` est le diamètre de la meule, en millimètres ; `n` compte les dressages.
2. **Le calcul.** Après $n$ dressages, $d = 300 - 0{,}8n$. La boucle s'arrête au premier $n$ tel que $300 - 0{,}8n < 250$, c'est-à-dire $0{,}8n > 50$, soit $n > 62{,}5$. Donc $n = 63$ : on change la meule après le 63e dressage.
3. **Diamètre final.** $d = 300 - 0{,}8 \times 63 = 249{,}6$ mm.

::: demonstration

**Données.** Diamètre neuf $D_0 = 300$ mm ; perte par dressage $p = 0{,}8$ mm ; limite $L = 250$ mm. Le programme : $d \leftarrow D_0$, $n \leftarrow 0$ ; tant que $d \geq L$ : $d \leftarrow d - p$ et $n \leftarrow n + 1$.

**On cherche.** Les valeurs de $n$ et de $d$ à la sortie de la boucle.

**Raisonnement.** Démonstration directe : on exprime $d$ après $n$ tours, on résout avec des lettres l'inéquation qui arrête la boucle, puis on remplace.

**Étape 1, après $n$ tours.** Chaque tour retire $p$ :

$$d = D_0 - p\,n$$

**Étape 2, l'arrêt.** La boucle s'arrête dès que $d < L$ :

$$D_0 - p\,n < L$$

**Étape 3, isoler $n$.** On ajoute $p\,n$ aux deux membres, puis on leur retire $L$ :

$$D_0 - L < p\,n$$

On divise par $p$, qui est positif : le sens de l'inégalité ne change pas.

$$n > \frac{D_0 - L}{p}$$

**Étape 4, application numérique.**

$$n > \frac{300 - 250}{0{,}8} = 62{,}5$$

Le nombre $n$ est entier : le premier entier qui convient est 63. On remplace dans la formule de $d$ :

$$d = 300 - 0{,}8 \times 63 = 249{,}6$$

Contrôle : pour $n = 62$, $d = 250{,}4 \geq 250$, donc la boucle continuait.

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

En Python, on range ces valeurs dans une **liste**, entre crochets. La boucle `for t in durees:` donne à `t` chaque valeur de la liste, dans l'ordre. (Les listes s'étudient en première ; ici, il suffit de savoir les parcourir.)

1. Écrire un algorithme qui parcourt la liste **une seule fois** et donne trois informations :
   - la durée moyenne ;
   - la durée maximale et le numéro du cycle le plus long ;
   - le nombre de cycles de plus de 60 s.
2. Donner les résultats.
3. Un élève initialise le maximum à 0. Un autre l'initialise à la première durée de la liste. Les deux méthodes donnent-elles ici le même résultat ? Laquelle est la plus sûre ?

**Solution**

1. **L'algorithme.**
   - **Avant la boucle.** Une somme à 0, un compteur à 0, le maximum égal à la première durée et son numéro à 1.
   - **Dans la boucle, pour chaque cycle.** Ajouter la durée à la somme. Si elle dépasse 60, ajouter 1 au compteur. Si elle dépasse le maximum, la garder avec son numéro.
   - **Après la boucle.** Diviser la somme par 12.
2. **Résultats.** La somme vaut 720, donc la moyenne est 60 s. Le maximum est 66 s, au cycle 7. Quatre cycles dépassent 60 s : 61, 63, 66 et 62.
3. **Initialisation.** Ici, toutes les durées sont positives : les deux méthodes trouvent 66. Mais partir de la première valeur marche toujours. Avec des valeurs toutes négatives, comme des écarts sous une cote, partir de 0 donnerait un maximum faux.

::: demonstration

**Données.** Les $n = 12$ durées $t_1, t_2, \ldots, t_n$ de la liste, et le seuil de 60 s.

**On cherche.** La moyenne, le maximum et sa position, le nombre de durées strictement supérieures à 60.

**Raisonnement.** Démonstration directe : on dit ce que contient chaque variable après $k$ tours, puis on déroule la boucle sur la liste.

**Étape 1, la somme.** Au départ, la somme vaut 0. Chaque tour lui ajoute une durée, donc après $k$ tours :

$$S_k = t_1 + t_2 + \ldots + t_k$$

**Étape 2, la moyenne.** Après le dernier tour, on divise par le nombre de durées :

$$\bar{t} = \frac{S_n}{n}$$

**Étape 3, le maximum.** On note $M_k$ la plus grande des $k$ premières durées. Si $t_{k+1} > M_k$, la nouvelle durée devient le maximum ; sinon, il ne change pas. Après le dernier tour, $M_n$ est donc le maximum de toute la liste.

**Étape 4, application numérique de la moyenne.** On additionne les 12 durées :

$$S_n = 58 + 61 + 57 + 63 + 59 + 60 + 66 + 58 + 57 + 62 + 59 + 60 = 720$$

On divise par leur nombre :

$$\bar{t} = \frac{720}{12} = 60 \text{ s}$$

**Étape 5, application au maximum et au compteur.** Le maximum provisoire passe de 58 à 61 (cycle 2), à 63 (cycle 4), puis à 66 (cycle 7). Les durées strictement supérieures à 60 sont 61, 63, 66 et 62 : le compteur vaut 4. Les deux durées égales à 60 ne comptent pas.

**Conclusion.** Moyenne 60 s, maximum 66 s au cycle 7, et 4 cycles de plus de 60 s.

:::

```python run
CYCLES = [58, 61, 57, 63, 59, 60, 66, 58, 57, 62, 59, 60]   # s
THRESHOLD = 60                                              # s

total = 0
slow = 0
longest = CYCLES[0]
longest_index = 1
# enumerate numérote les valeurs : 1, 2, 3...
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
- **Ligne violette.** La moyenne, 60 s. Les écarts au-dessus ($1 + 3 + 6 + 2 = 12$) compensent les écarts au-dessous ($2 + 3 + 1 + 2 + 3 + 1 = 12$).
- **Axe vertical.** Il commence à 50 s, pour montrer les écarts. La barre de 66 s est dessinée deux fois plus haute que celle de 58 s, mais la durée n'est pas double.
- **Barre la plus haute.** Le cycle 7, à 66 s : c'est celui qu'il faut analyser en premier.
- **Interprétation.** Une seule boucle suffit à tirer trois informations d'une liste, si l'on prépare les bonnes variables avant d'y entrer.

## Exercice 6 — Trier un lot de pièces

**Difficulté : 4/5**

**Énoncé.** On mesure le diamètre d'un lot de 10 axes avec un micromètre. La cote demandée est 25 ± 0,2 mm, bornes comprises. Les mesures, en mm, sont :

25,1 ; 24,9 ; 25,2 ; 24,8 ; 25,0 ; 25,3 ; 24,95 ; 25,05 ; 24,7 ; 25,15

![1. Un axe et sa cote 25 ± 0,2 mm, soit de 24,8 à 25,2 mm. 2. L'organigramme du tri : pour chaque cote, si elle est entre 24,8 et 25,2, ajouter 1 aux conformes, sinon ajouter 1 aux rebuts](img/boucles-controle.svg)

1. Écrire l'algorithme qui compte les pièces conformes et calcule le taux de conformité.
2. Donner le résultat. Que deviendrait-il si on écrivait la condition avec `<` au lieu de `<=` ?
3. Le client accepte un lot si au moins 90 % des pièces sont conformes. Le lot est-il accepté ? Que faire ?

**Solution**

1. **L'algorithme.** Une boucle `for` sur les mesures, une condition dans la boucle, deux compteurs initialisés avant :

   ```python run
   sizes = [25.1, 24.9, 25.2, 24.8, 25.0, 25.3, 24.95, 25.05, 24.7, 25.15]
   accepted = 0    # compteur des pièces conformes
   rejected = 0    # compteur des rebuts
   for c in sizes:
       if 24.8 <= c <= 25.2:
           accepted = accepted + 1
       else:
           rejected = rejected + 1
   print("conformes :", accepted, "rebuts :", rejected)
   print(f"taux : {100 * accepted / len(sizes):g} %")
   ```

   `len(sizes)` est le nombre de valeurs de la liste, ici 10.

2. **Le résultat.** Deux pièces sortent de la tolérance : 25,3 (trop grande) et 24,7 (trop petite). Les 8 autres sont conformes :

   $$\text{taux} = \frac{8}{10} = 80\,\%$$

   Les pièces à 25,2 et 24,8 sont **sur** les bornes : elles sont conformes parce que les bornes sont comprises. Avec `<` au lieu de `<=`, elles seraient comptées comme rebuts, et le taux tomberait à

   $$\frac{6}{10} = 60\,\%$$

   Le symbole doit donc traduire exactement la consigne « bornes comprises ».

3. **La décision.** $80\,\% < 90\,\%$ : **le lot est refusé** en l'état.

   - **Livrer.** Toutes les pièces sont déjà mesurées. On met les 2 rebuts de côté, on propose au client les 8 bonnes pièces, puis on cherche la cause.
   - **Diagnostic.** Les deux rebuts sont de part et d'autre de la cote ; la moyenne des mesures, $\bar{c} = 25{,}015$ mm, est proche de 25 mm. C'est donc la **dispersion**, l'écart entre les pièces, qui paraît trop forte.
   - **Action.** Décaler le réglage ne servirait à rien : il ferait sortir plus de pièces d'un côté. On cherche plutôt ce qui change d'une pièce à l'autre, comme des vibrations ou un mauvais serrage de la pièce.

::: demonstration

**Données.** Les $n = 10$ cotes $c$ de la liste, en mm. La cote demandée est $c_0 = 25$ mm, l'écart admis $e = 0{,}2$ mm, bornes comprises. Le lot est accepté si au moins 90 % des pièces sont conformes.

**On cherche.** Le taux de conformité et la décision.

**Raisonnement.** Raisonnement par disjonction de cas : bornes comprises, puis bornes exclues, avant de comparer au seuil.

**Étape 1, la condition.** Une pièce est conforme quand sa cote vérifie :

$$c_0 - e \leq c \leq c_0 + e$$

**Étape 2, le taux.** On note $k$ le nombre de pièces conformes. Le taux $\tau$ (lettre grecque « tau ») est la part des pièces conformes dans le lot :

$$\tau = \frac{k}{n}$$

**Étape 3, application, bornes comprises.** La tolérance va de 24,8 à 25,2 mm. Seules $25{,}3$ et $24{,}7$ en sortent, donc $k = 8$ :

$$\tau = \frac{8}{10} = 0{,}8$$

soit 80 %.

**Étape 4, application, bornes exclues.** Les pièces à 25,2 et 24,8 seraient refusées, donc $k = 6$ :

$$\tau = \frac{6}{10} = 0{,}6$$

soit 60 %.

**Étape 5, comparer au seuil.** Dans les deux cas, le taux est inférieur à 90 %.

**Conclusion.** Le taux de conformité est de 80 % : le lot est refusé.

:::

```python run
sizes = [25.1, 24.9, 25.2, 24.8, 25.0, 25.3, 24.95, 25.05, 24.7, 25.15]
included = 0    # bornes comprises
excluded = 0    # bornes exclues
total = 0
for c in sizes:
    total = total + c
    if 24.8 <= c <= 25.2:
        included = included + 1
    if 24.8 < c < 25.2:
        excluded = excluded + 1
rate = 100 * included / len(sizes)
print(f"taux bornes comprises : {rate:g} %")
print(f"taux bornes exclues : {100 * excluded / len(sizes):g} %")
print(f"moyenne : {total / len(sizes):.3f} mm".replace(".", ","))
if rate >= 90:
    print("lot accepté")
else:
    print("lot refusé")
```

![Les 10 cotes du lot en fonction du numéro de pièce, avec la bande de tolérance de 24,8 à 25,2 mm : 8 points dans la bande (dont deux sur les bornes), 25,3 au-dessus et 24,7 en dessous](img/boucles-graphe-ex3.svg)

**Sur le graphe.**

- **Points.** Une pièce par point, dans l'ordre où la boucle les lit ; la bande verte est la tolérance $[24{,}8 \,;\, 25{,}2]$.
- **Dans la bande.** Huit points, dont deux exactement sur les bornes (pièces 3 et 4).
- **Hors bande.** La pièce 6 sort par le haut (25,3), la pièce 9 par le bas (24,7).
- **Interprétation.** La dispersion déborde des deux côtés, alors que le centre du nuage reste proche de 25.

**Une boucle et une condition suffisent à trier un lot ; mais la condition, `<` ou `<=`, doit traduire exactement la tolérance demandée.**

## Exercice 7 — Régler un tour avant que l'outil ne s'use trop (exercice pivot : usure d'outil)

**Difficulté : 5/5**

**Énoncé.** Un tour usine des axes de diamètre $25 \pm 0{,}2$ mm, bornes comprises. L'outil s'use et enlève de moins en moins de matière : les axes sont de plus en plus gros. La pièce numéro $k$ après un réglage mesure $24{,}85 + 0{,}013k$ mm ; la première mesure donc 24,863 mm.

Chaque pièce est mesurée. Le régleur recentre la machine dès qu'une pièce dépasse un seuil $S$ ; la pièce suivante repart alors à 24,863 mm. Une pièce prend 1 min, un réglage 5 min.

![Exercice 7 : la cote d'un axe sur l'intervalle de tolérance de 24,8 à 25,2 mm ; réglage à 24,85 mm ; l'usure ajoute 0,013 mm par pièce ; le régleur recentre dès qu'une pièce dépasse le seuil S, 25,15 mm ou 25,19 mm ; 1 min par pièce, 5 min par réglage](img/boucles-usure.svg)

**Rappel.** Résoudre une inéquation se fait comme pour une [équation](equations-calcul-litteral.md) : on fait la même opération des deux côtés. Le sens ne change pas quand on ajoute un nombre, ni quand on multiplie ou divise par un nombre positif.

**Rappel.** La [moyenne](../fil-4-statistiques/statistiques-descriptives.md) d'une série est la somme de ses valeurs divisée par leur nombre.

1. Écrire une boucle `while` qui trouve le numéro de la première pièce qui dépasse $S = 25{,}15$ mm.
2. Retrouver ce numéro en résolvant une inéquation.
3. Calculer la cote moyenne des pièces d'un cycle, du premier réglage au suivant.
4. Pour réduire les arrêts, on propose $S = 25{,}19$ mm. Combien de pièces par heure gagne-t-on ? Que se passe-t-il pour la dernière pièce du cycle ? Et si l'on ne compte que les bonnes pièces ?

**Solution**

1. **La boucle.** On part de $k = 0$ et d'une cote mise à 0. Tant que la cote ne dépasse pas $S$, on ajoute 1 à $k$ et on recalcule la cote. La boucle s'arrête à $k = 24$ : la 24e pièce mesure 25,162 mm.
2. **L'inéquation.** $24{,}85 + 0{,}013k > 25{,}15$ donne $0{,}013k > 0{,}3$, puis $k > 23{,}08$. Le premier entier qui convient est 24.
3. **La moyenne.** Les cotes montent régulièrement de 24,863 à 25,162 mm. Leur moyenne est donc celle des deux extrêmes : $(24{,}863 + 25{,}162) / 2 = 25{,}0125$ mm. Elle est presque au centre de la tolérance.
4. **Seuil à 25,19 mm.** L'inéquation donne $k > 26{,}15$, donc le cycle compte 27 pièces.
   - **Toutes les pièces.** La cadence passe de $24 / 29 \times 60 \approx 49{,}66$ à $27 / 32 \times 60 \approx 50{,}63$ pièces par heure : environ 1 de plus.
   - **Dernière pièce.** La 27e mesure 25,201 mm : elle sort de la tolérance.
   - **Bonnes pièces.** Il en reste 26 par cycle, soit $26 / 32 \times 60 = 48{,}75$ par heure. On en perd environ 0,9 par heure au lieu d'en gagner.

::: demonstration

**Données.** Cote de réglage $c_0 = 24{,}85$ mm ; usure par pièce $u = 0{,}013$ mm ; cote de la pièce $k$ : $c_k = c_0 + u\,k$. Tolérance $[24{,}8 \,;\, 25{,}2]$ ; seuil $S = 25{,}15$ ou $25{,}19$ mm ; durée d'une pièce $t_p = 1$ min, d'un réglage $t_r = 5$ min.

**On cherche.** La pièce qui déclenche le réglage, la moyenne d'un cycle et la cadence pour chaque seuil.

**Raisonnement.** Démonstration directe : on résout l'inéquation d'arrêt de la boucle, on exprime une moyenne et une cadence avec des lettres, puis on remplace.

**Étape 1, l'arrêt.** La boucle s'arrête à la première pièce qui vérifie $c_0 + u\,k > S$. On retire $c_0$, puis on divise par $u$, qui est positif :

$$k > \frac{S - c_0}{u}$$

On note $n$ le premier entier qui convient : le cycle compte $n$ pièces.

**Étape 2, la moyenne.** On groupe la première et la dernière pièce, la deuxième et l'avant-dernière, et ainsi de suite. Chaque paire a la même somme, car une cote gagne $u$ quand l'autre le perd. La moyenne est donc celle des deux extrêmes :

$$\bar{c} = \frac{c_1 + c_n}{2}$$

**Étape 3, la cadence.** Un cycle dure $n\,t_p + t_r$ minutes et donne $n$ pièces. Par heure, soit 60 minutes, la cadence $R$ vaut :

$$R = \frac{60\,n}{n\,t_p + t_r}$$

**Étape 4, application au seuil de 25,15 mm.**

$$k > \frac{25{,}15 - 24{,}85}{0{,}013} \approx 23{,}08$$

Donc $n = 24$, et la dernière pièce mesure $24{,}85 + 0{,}013 \times 24 = 25{,}162$ mm. La moyenne vaut :

$$\bar{c} = \frac{24{,}863 + 25{,}162}{2} = 25{,}0125 \text{ mm}$$

La cadence vaut :

$$R = \frac{60 \times 24}{24 + 5} \approx 49{,}66 \text{ pièces par heure}$$

**Étape 5, application au seuil de 25,19 mm.**

$$k > \frac{25{,}19 - 24{,}85}{0{,}013} \approx 26{,}15$$

Donc $n = 27$. Le cycle dure 32 min, soit une cadence d'environ 50,63 pièces par heure. La 27e pièce mesure $24{,}85 + 0{,}013 \times 27 = 25{,}201$ mm, au-dessus de 25,2 mm. Il reste 26 bonnes pièces par cycle :

$$\frac{60 \times 26}{32} = 48{,}75 \text{ bonnes pièces par heure}$$

**Conclusion.** Avec $S = 25{,}15$ mm, la 24e pièce déclenche le réglage, la moyenne vaut 25,0125 mm et toutes les pièces sont bonnes. Le seuil de 25,19 mm produit une pièce hors tolérance à chaque cycle. Il fait baisser la cadence en bonnes pièces de 49,66 à 48,75 par heure.

:::

```python run
START = 24.85          # mm, cote avant la première pièce
WEAR = 0.013           # mm par pièce
UPPER = 25.2           # mm, limite haute
PART_TIME = 1          # min
SETTING_TIME = 5       # min
MINUTES_PER_HOUR = 60


# def crée une fonction : on l'appelle ensuite par son nom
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
    total = 0
    good = 0
    for k in range(1, parts + 1):
        size = START + WEAR * k
        total = total + size
        if size <= UPPER:
            good = good + 1
    minutes = parts * PART_TIME + SETTING_TIME
    rate = parts / minutes * MINUTES_PER_HOUR
    good_rate = good / minutes * MINUTES_PER_HOUR
    print(f"S = {fr(threshold, 2)} : {parts} pièces, "
          f"dernière à {fr(last)} mm")
    print(f"   moyenne {fr(total / parts, 4)} mm")
    print(f"   {fr(rate)} pièces par heure, "
          f"dont {fr(good_rate)} bonnes")
```

Le programme affiche 50,625 et 49,655 pièces par heure ; l'écart est de 0,97.

![Exercice 7 : cote de chaque pièce sur deux cycles ; seuil S = 25,15 (bleu) : la 24e pièce, à 25,162 mm, déclenche le réglage ; seuil S = 25,19 (orange) : la 27e pièce sort à 25,201 mm, au-dessus de la limite 25,2 ; moyenne d'un cycle à S = 25,15 : 25,0125 mm](img/boucles-usure-graphe.svg)

**Sur le graphe.**

- **Points bleus.** Deux cycles avec $S = 25{,}15$ mm : la cote monte de 0,013 mm par pièce, puis retombe après le réglage.
- **Point bleu marqué.** La 24e pièce, à 25,162 mm, juste au-dessus de la ligne violette du seuil.
- **Cercles orange.** Avec $S = 25{,}19$ mm, la montée continue jusqu'à la 27e pièce, à 25,201 mm, au-dessus de la limite rouge.
- **Ligne verte.** La moyenne d'un cycle, 25,0125 mm, presque au centre de la tolérance.
- **Interprétation.** Pour être sûr que la pièce qui déclenche le réglage est bonne, le seuil doit rester au moins 0,013 mm sous la limite : $25{,}2 - 0{,}013 = 25{,}187$ mm au plus.

**Décision : on garde le seuil de 25,15 mm. Celui de 25,19 mm fait sortir une pièce de la tolérance à chaque cycle et donne moins de bonnes pièces par heure.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours ni lancer de programme, puis ouvrez les réponses.

1. Hugo affirme : « `for i in range(6)` donne à `i` les valeurs de 1 à 6. » Vrai ou faux ? Combien de tours fait la boucle ?
2. Avant la boucle, `t` vaut 20. La boucle `for i in range(8)` contient la seule ligne `t = t + 5`. Combien vaut `t` à la fin ?
3. Avant la boucle, `x` vaut 0. La boucle `while x**2 < 30` contient la seule ligne `x = x + 1`. Combien vaut `x` à la fin ?
4. Une pièce est bonne si `39.9 <= c <= 40.1`. On mesure 40,1 ; 39,85 ; 40,0 ; 39,9.
   - **Question a.** Combien de pièces sont bonnes ?
   - **Question b.** Et si l'on écrit `39.9 < c < 40.1` ?
5. Cette question vient du cours sur les équations. Quel est le premier entier $\boldsymbol{n}$ tel que $\boldsymbol{12 + 3n > 50}$ ?

**Solution**

1. **Faux, mais il y a bien 6 tours.** `i` prend les valeurs 0, 1, 2, 3, 4, 5. À revoir : [La boucle bornée](#la-boucle-bornee-pour-un-nombre-de-tours-connu).
2. **60.** Huit tours ajoutent chacun 5 : $\boldsymbol{20 + 8 \times 5 = 60}$. À revoir : [La boucle bornée](#la-boucle-bornee-pour-un-nombre-de-tours-connu).
3. **6.** $\boldsymbol{5^2 = 25}$ est inférieur à 30, la boucle continue ; $\boldsymbol{6^2 = 36}$ ne l'est plus, elle s'arrête. À revoir : [La boucle non bornée](#la-boucle-non-bornee-tant-que-on-s-arrete-quand-c-est-fini).
4. **Tout dépend des bornes.** À revoir : [L'instruction conditionnelle](#l-instruction-conditionnelle-choisir-un-chemin).
   - **Réponse a.** 3 pièces : 40,1 ; 40,0 ; 39,9. Les bornes sont comprises.
   - **Réponse b.** 1 seule pièce : 40,0. Les bornes sont exclues.
5. **13.** On retire 12, puis on divise par 3 : $\boldsymbol{n > 38 / 3}$, et $\boldsymbol{38 / 3 \approx 12{,}67}$. À revoir : [équations et calcul littéral](equations-calcul-litteral.md).

## L'essentiel

- Un algorithme, c'est séquence + instruction conditionnelle + boucle.
- On connaît le nombre de tours : boucle bornée `for`. On s'arrête sur une condition : boucle non bornée `while`.
- `for i in range(n)` fait $n$ tours, avec $i$ allant de 0 à $n - 1$.
- Initialiser avant, cumuler dedans, lire après. Si chaque tour ajoute $r$ à une variable qui valait $v_0$ :
  - $\boldsymbol{v = v_0 + n \times r}$
- `while` répète tant que la condition est vraie. Un balayage de pas $p$ s'arrête juste après la solution $\alpha$ :
  - $\boldsymbol{\alpha \leq x < \alpha + p}$
- Image mentale : l'opérateur qui répète le même geste et coche une case à chaque pièce.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Répéter $n$ fois une action | `for i in range(n)` | Les formules, exercice 1 |
| Répéter jusqu'à une cible | `while condition` | Les formules, exercice 3 |
| Cumuler une somme | initialiser avant, cumuler dedans, lire après | Exemple travaillé, exercice 1 |
| Suivre un programme à la main | tableau d'état, une ligne par tour | Exercice 2 |
| Prévoir l'arrêt d'une boucle `while` | résoudre l'inéquation de la condition | Exercices 4 et 7 |
| Compter les tours d'un balayage | premier entier au moins égal à (solution − départ) / pas | Les formules, exercice 3 |
| Moyenne, maximum et compteur en un passage | préparer les variables avant la boucle | Exercice 5 |
| Compter des pièces conformes | boucle + condition + compteur | Exercice 6 |
| Éviter la boucle infinie | une condition qui finit par devenir fausse, `<` plutôt que `!=` | Piège classique |

# Questions fréquentes (FAQ)

**Pourquoi `range(40)` commence-t-il à 0 ?** Parce que Python compte les tours déjà faits : au premier tour, on en a fait 0. Il y a bien 40 valeurs, de 0 à 39.

**Peut-on toujours remplacer un `for` par un `while` ?** Oui : on crée un compteur, on l'augmente à chaque tour et on s'arrête quand il atteint $n$. L'inverse n'est pas vrai, car un `for` doit connaître son nombre de tours.

**Mon programme ne s'arrête plus : que faire ?** On l'interrompt (Ctrl + C dans un terminal, bouton d'arrêt dans un éditeur). Puis on cherche la variable de la condition : change-t-elle à chaque tour, et dans le bon sens ?

**Pourquoi `0.1 + 0.2` ne donne-t-il pas exactement 0,3 ?** La machine écrit les nombres en base 2 et arrondit. C'est pour cela qu'on ne teste pas une égalité exacte entre deux nombres à virgule.

**Faut-il apprendre Python par cœur ?** Non. Ce qui compte, c'est de reconnaître les trois briques et de savoir les suivre à la main. La syntaxe se retrouve dans une fiche ; le raisonnement, lui, sert dans tous les langages, y compris celui des machines-outils.

**Comment vérifier un programme sans l'exécuter ?** On remplit un tableau d'état : une colonne par variable, une ligne par tour. Si la dernière ligne donne le résultat attendu sur un petit cas, la boucle est bien écrite.

**Une machine à commande numérique utilise-t-elle des boucles ?** Oui, l'idée est la même. Percer tous les trous d'une grille, c'est une boucle bornée. Enlever de la matière, passe après passe, jusqu'à la bonne dimension, c'est une boucle non bornée.

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : preuve « L'arrêt d'un balayage ».
- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de première générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe632annexe1063168pdf-84156.pdf) : preuve « La valeur après n tours ».
- [Jean-Philippe Préaux, *Bases de programmation en Python*, cours de classe préparatoire, site d'Aix-Marseille Université](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Chapitre2_programmation.pdf) : valeurs de `range(n)`, boucles `for` et `while`.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser l'instruction conditionnelle](https://youtu.be/V8BpSU-3qhU)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser les boucles](https://youtu.be/i_imOJ9Vw0U)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Créer un compteur](https://youtu.be/6m04wQqKBBc)
- [YouTube — boucles for et while en Python, seconde](https://www.youtube.com/results?search_query=boucle+for+while+python+seconde)
- [YouTube — algorithmique et organigrammes, cours et exemples](https://www.youtube.com/results?search_query=algorithmique+organigramme+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
