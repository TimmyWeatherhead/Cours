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
print(temps / 60, "min")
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

## Exercice 1 — Lire une boucle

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

## Exercice 2 — La boucle qui cherche √10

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
print("x final :", x, "  tours :", tours)
print("racine de 10 :", round(10**0.5, 3))
```

![La courbe y = x² et la ligne y = 10 ; les essais de 0 à 3 par pas de 0,5 (carré inférieur à 10) et l'arrêt à 3,5 (carré 12,25) ; la solution √10 ≈ 3,162 entre 3 et 3,5](img/boucles-graphe-ex2.svg)

**Sur le graphe.**

- **Points verts.** Les essais où $x^2 < 10$ : la boucle continue.
- **Point orange.** $3{,}5^2 = 12{,}25 \geq 10$ : le premier au-dessus de la ligne, la boucle s'arrête.
- **Solution exacte.** La courbe croise la ligne en $\sqrt{10} \approx 3{,}162$.
- **Interprétation.** La boucle a encadré la solution entre 3 et 3,5, sans la trouver.

## Exercice 3 — Trier un lot de pièces (exercice pivot : contrôle qualité)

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
   print("taux :", 100 * conformes / len(cotes), "%")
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
print("taux bornes comprises :", taux, "%")
print("taux bornes exclues :", 100 * strict / len(cotes), "%")
print("moyenne :", round(sum(cotes) / len(cotes), 3), "mm")
print("lot accepté" if taux >= 90 else "lot refusé")
```

![Les 10 cotes du lot en fonction du numéro de pièce, avec la bande de tolérance de 24,8 à 25,2 mm : 8 points dans la bande (dont deux sur les bornes), 25,3 au-dessus et 24,7 en dessous](img/boucles-graphe-ex3.svg)

**Sur le graphe.**

- **Points.** Une pièce par point, dans l'ordre où la boucle les lit ; la bande verte est la tolérance $[24{,}8 \,;\, 25{,}2]$.
- **Dans la bande.** Huit points, dont deux exactement sur les bornes (pièces 3 et 4).
- **Hors bande.** La pièce 6 sort par le haut (25,3), la pièce 9 par le bas (24,7).
- **Interprétation.** La dispersion déborde des deux côtés, alors que le centre du nuage reste proche de 25.

**Une boucle et une condition suffisent à trier un lot ; mais c'est l'écriture exacte de la condition, `<` ou `<=`, qui fait le contrat qualité.**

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
| Répéter $n$ fois une action | `for i in range(n)` | Les formules, exemple travaillé |
| Répéter jusqu'à une cible | `while condition` | Les formules, exercice 2 |
| Cumuler une somme | initialiser avant, cumuler dedans, lire après | Exemple travaillé |
| Suivre un programme à la main | tableau d'état, une ligne par tour | Exercice 1 |
| Compter des pièces conformes | boucle + condition + compteur | Exercice 3 |
| Éviter la boucle infinie | une condition qui finit par devenir fausse, `<` plutôt que `!=` | Piège classique |

# Ressources et liens

- [YouTube — boucles for et while en Python, seconde](https://www.youtube.com/results?search_query=boucle+for+while+python+seconde)
- [YouTube — algorithmique et organigrammes, cours et exemples](https://www.youtube.com/results?search_query=algorithmique+organigramme+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
