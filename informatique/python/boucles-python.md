---
id: Timmy-INF-PYT-BPYT-001
titre: Les boucles en Python
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, python, algorithmique, boucles, for, while, range, BUT GMP]
metiers: [Automatisme, Développement avec l'IA]
ordre: 0
resume: Percer 40 trous, additionner les temps d'un lot, surveiller un stock heure par heure. Une machine répète ces gestes sans se lasser, à condition de lui dire quoi répéter et quand s'arrêter. Ce cours montre les deux boucles de Python, comment choisir la bonne, et comment prévoir son nombre de tours avant de lancer le programme.
---

> **Fil rouge Python** · **Vient de** : [algorithmique et boucles](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) (Seconde, côté mathématiques) · **Sert à** : [programmation orientée objet](poo.md), [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md), [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource « Informatique » de première année : programmer un calcul en Python ; vocabulaire du lycée (programme de seconde, partie algorithmique et programmation) : variable, affectation, boucle bornée, boucle non bornée ; repère : fiche F116 « Informatique générale » (langage structuré) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- choisir entre une boucle `for` et une boucle `while` (exercices 1, 5 et 7) ;
- donner les valeurs parcourues par `range` et leur nombre (exercices 1 et 3) ;
- prévoir quand une boucle `while` s'arrête (exercices 2, 6 et 7) ;
- cumuler un total, avec une ou deux boucles (exercices 1 et 4) ;
- repérer une boucle qui ne s'arrête jamais (exercice 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Répéter le même geste

À l'atelier, un opérateur répète souvent le même geste : percer 40 trous, mesurer chaque pièce d'un lot, retirer des vis du stock. Écrire 40 fois la même instruction serait long et source d'erreurs.

Une **boucle** est une instruction qui fait exécuter plusieurs fois un même bloc d'instructions. Chaque exécution du bloc s'appelle un **tour** de boucle (on dit aussi une **itération**).

En Python, le bloc répété est le **corps de la boucle**. Ce sont les lignes **décalées** de 4 espaces, sous la ligne qui finit par deux-points `:`. On dit qu'elles sont **indentées**.

::: facile
Une **boucle** répète des instructions.
Chaque répétition est un **tour** de boucle.
En Python, les lignes répétées sont décalées vers la droite.
:::

## Deux boucles, deux situations

Python a deux boucles, avec le vocabulaire du programme de seconde :

- la **boucle bornée** `for` (« pour ») : on connaît **à l'avance** le nombre de tours ;
- la **boucle non bornée** `while` (« tant que ») : on répète **tant qu'une condition est vraie**, sans savoir d'avance combien de tours il faudra.

```mermaid
flowchart TB
    Q{"Le nombre de tours<br/>est-il connu avant ?"}
    Q -->|oui| F["Boucle bornée<br/>for"]
    Q -->|non| W["Boucle non bornée<br/>while"]
    F --> F1["Percer 40 trous,<br/>lire une liste"]
    W --> W1["Vider un stock<br/>jusqu'à un seuil"]
```

Une boucle manipule des **variables**. Donner une valeur à une variable s'appelle une **affectation** : `total = total + t` se lit « `total` prend la valeur `total + t` ». Ce n'est pas une équation. Python calcule d'abord la partie droite, puis range le résultat dans la variable de gauche.

> **À retenir** : nombre de tours connu, boucle bornée `for` ; arrêt sur une condition, boucle non bornée `while`.

::: facile
Python a 2 boucles.
La boucle `for` sert quand on connaît le nombre de tours.
La boucle `while` répète tant qu'une condition est vraie.
Elle s'arrête quand la condition devient fausse.
:::

# Les règles et les outils

## La boucle bornée `for` et la fonction `range`

La forme la plus courante répète un bloc un nombre de fois connu :

```python
for i in range(5):
    print(i)
```

Ce programme affiche 0, 1, 2, 3 et 4, un nombre par ligne. La variable `i` est la **variable de boucle** : elle prend une nouvelle valeur à chaque tour.

`range` fournit les entiers parcourus par la boucle. Sa dernière borne est toujours **exclue** :

| Écriture | Entiers parcourus | Nombre de tours |
|---|---|---|
| `range(n)` | $0, 1, \dots, n - 1$ | $n$ |
| `range(a, b)` | $a, a + 1, \dots, b - 1$ | $b - a$ |
| `range(a, b, p)` | $a, a + p, a + 2p, \dots$, en restant strictement sous $b$ | $\lceil (b - a)/p \rceil$ |

Ici $a < b$ et le pas $p$ est un entier strictement positif. Les crochets $\lceil x \rceil$ désignent la **partie entière supérieure** de $x$ : le plus petit entier supérieur ou égal à $x$. Le nombre de tours $N$ vaut donc :

$$N = \left\lceil \frac{b - a}{p} \right\rceil$$

**Ce que cela représente.**

- **Données.** La boucle `for x in range(2, 10, 3)` a pour bornes $a = 2$ et $b = 10$, et pour pas $p = 3$.
- **Méthode.** On calcule $(b - a)/p = 8/3 \approx 2{,}67$, puis on arrondit à l'entier au-dessus.
- **Résultat.** $N = 3$ tours, pour `x` égal à 2, 5 et 8.
- **Interprétation.** La valeur suivante serait 11 : elle dépasse la borne 10, donc la boucle s'arrête.

::: demonstration Le nombre de tours de range

**Données.** Deux entiers $a < b$ et un pas entier $p > 0$. La boucle parcourt les valeurs $a + kp$, avec $k = 0, 1, 2, \dots$, tant qu'elles sont strictement inférieures à $b$.

**On cherche.** Le nombre $N$ de valeurs parcourues.

**Raisonnement.** Démonstration directe : on traduit la condition « rester sous $b$ » en une condition sur $k$, puis on compte les entiers $k$ possibles.

:::: calcul Compter les valeurs de range
- [3] La valeur numéro $k$ est parcourue si elle reste sous la borne :

  $$a + kp < b$$

- [4] On retire $a$, puis on divise par $p > 0$ ; le sens de l'inégalité ne change pas :

  $$k < \frac{b - a}{p}$$

- [4] Notons $q$ le plus petit entier supérieur ou égal à cette fraction. L'entier $q - 1$ est donc strictement plus petit qu'elle.
- [4] Les entiers $k$ possibles sont $0, 1, \dots, q - 1$. Il y en a $q$.
- [1] Résultat :

  $$N = \left\lceil \frac{b - a}{p} \right\rceil$$

::::

**Conclusion.** La boucle fait $N$ tours, un nombre entier sans unité. Avec $p = 1$, on retrouve $b - a$ ; avec en plus $a = 0$, on retrouve $b$.

**Source.** [Jean-Philippe Préaux, *Bases de programmation en Python*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Boucle for », p. 8](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Chapitre2_programmation.pdf), pour les valeurs parcourues. Le comptage est détaillé ici.

:::

Une boucle `for` parcourt aussi directement les éléments d'une **liste**. Une liste est une suite de valeurs écrites entre crochets, séparées par des virgules :

```python
times = [42, 38, 45, 40, 35]   # machining times, in seconds
for t in times:
    print(t)
```

La variable `t` vaut 42, puis 38, 45, 40 et 35. On n'a pas besoin de connaître la longueur de la liste : la boucle s'arrête seule au dernier élément.

::: facile
`range(5)` donne les nombres 0, 1, 2, 3 et 4.
Le dernier nombre est 4.
La borne 5 est exclue.
La boucle `for` peut aussi lire une liste.
Elle fait 1 tour pour chaque valeur de la liste.
:::

## La boucle non bornée `while`

La boucle `while` répète son corps **tant que** sa condition est vraie. Elle teste la condition **avant** chaque tour :

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

Ce programme affiche 128. On le vérifie avec un **tableau d'état** : une ligne par tour, une colonne par variable.

| Tour | `n` avant le tour | Test `n < 100` | `n` après le tour |
|---|---|---|---|
| 1 | 1 | vrai | 2 |
| 2 | 2 | vrai | 4 |
| 3 | 4 | vrai | 8 |
| 4 | 8 | vrai | 16 |
| 5 | 16 | vrai | 32 |
| 6 | 32 | vrai | 64 |
| 7 | 64 | vrai | 128 |
| fin | 128 | faux | la boucle s'arrête |

![La valeur de n après chaque tour, de 1 au départ à 128 au 7e tour ; la ligne orange n = 100 est franchie au 7e tour](img/bpy-doublement.svg)

**Sur le graphe.**

- **En bleu.** Les tours où la condition est encore vraie : la boucle continue.
- **En vert.** La valeur 128, au 7e tour. Le test `128 < 100` est faux : la boucle s'arrête.
- **Interprétation.** La boucle rend la première valeur qui ne vérifie plus la condition. Ici, 128 dépasse la cible 100.

Le corps d'une boucle `while` doit **modifier** une variable de la condition. Sinon la condition reste vraie et la boucle ne s'arrête jamais : c'est une **boucle infinie**.

Pour prouver qu'une boucle s'arrête, on cherche un **variant** : une quantité qui diminue à chaque tour et ne peut pas diminuer sans fin. Prenons une quantité $S$, qui part de $S_0$ et perd $c > 0$ à chaque tour. La boucle continue tant que $S \geq L$. Avec $S_0 \geq L$, elle fait $N$ tours :

$$N = \left\lfloor \frac{S_0 - L}{c} \right\rfloor + 1$$

Les crochets $\lfloor x \rfloor$ désignent la **partie entière** de $x$ : le plus grand entier inférieur ou égal à $x$.

**Ce que cela représente.**

- **Données.** Un bac contient $S_0 = 50$ joints. On en prend $c = 8$ par heure, tant qu'il en reste au moins $L = 20$.
- **Méthode.** $(S_0 - L)/c = 30/8 = 3{,}75$. La partie entière est 3, et on ajoute 1.
- **Résultat.** $N = 4$ tours. Le stock vaut 42, 34, 26, puis 18.
- **Interprétation.** Le dernier tour fait passer le stock sous 20. C'est ce tour que compte le « + 1 ».

::: demonstration L'arrêt d'une boucle qui diminue une quantité

**Données.** Une quantité $S_0 \geq L$, une baisse $c > 0$ par tour, et une boucle qui continue tant que $S \geq L$.

**On cherche.** Le nombre de tours $N$, et la preuve qu'il est fini.

**Raisonnement.** Démonstration directe : on écrit $S$ après $k$ tours, puis on cherche le premier $k$ pour lequel la condition est fausse.

:::: calcul Premier tour où la condition est fausse
- [3] Chaque tour retire $c$. Après $k$ tours :

  $$S_k = S_0 - k\,c$$

- [3] La boucle fait un tour de plus tant que $S_k \geq L$, c'est-à-dire :

  $$S_0 - k\,c \geq L$$

- [4] On isole $k$ en divisant par $c > 0$ :

  $$k \leq \frac{S_0 - L}{c}$$

- [4] Le plus grand entier $k$ qui convient est la partie entière de cette fraction. C'est le dernier test vrai.
- [4] Le test est donc vrai pour $k = 0$ et jusqu'à cet entier. Chaque test vrai lance un tour : on compte un tour de plus que cet entier.
- [1] Résultat :

  $$N = \left\lfloor \frac{S_0 - L}{c} \right\rfloor + 1$$

::::

**Conclusion.** Le nombre de tours $N$, sans unité, est fini : la boucle s'arrête toujours.

**Source.** [Bertrand Alexis, *Les boucles et les invariants*, cours d'introduction à l'informatique, Université de Liège, 2023, p. 6](https://people.montefiore.uliege.be/abertrand/intro/Session4-boucles_invariants.pdf), pour la méthode du variant. Le calcul du nombre de tours est détaillé ici.

:::

::: facile
La boucle `while` teste une condition avant chaque tour.
Ici, `n` double à chaque tour.
La boucle s'arrête à 128, car 128 dépasse 100.
Le corps de la boucle doit changer `n`.
Sinon, la boucle tourne sans fin.
:::

## Cumuler dans une boucle

Pour additionner des valeurs, on utilise une variable d'**accumulation** (un « accumulateur »). On procède en trois temps :

1. **Initialiser avant** la boucle : `total = 0`.
2. **Cumuler dans** la boucle : `total = total + t`.
3. **Lire après** la boucle : `print(total)`.

Notons $t_1, t_2, \dots, t_n$ les valeurs de la liste et $T_k$ le total après $k$ tours. Le programme applique la règle suivante, avec $T_0 = 0$ :

$$T_k = T_{k-1} + t_k$$

À la fin, l'accumulateur contient la somme de toutes les valeurs :

$$T_n = t_1 + t_2 + \dots + t_n$$

**Ce que cela représente.**

- **Données.** Trois longueurs de barre à scier : 120 mm, 80 mm et 50 mm.
- **Méthode.** On applique $T_k = T_{k-1} + t_k$ en partant de $T_0 = 0$.
- **Résultat.** $T_1 = 120$ mm, $T_2 = 200$ mm, puis $T_3 = 250$ mm.
- **Interprétation.** À chaque tour, le total est juste pour les barres déjà lues. Au dernier tour, il est juste pour toutes.

Cette propriété, vraie à chaque tour, s'appelle un **invariant de boucle**.

::: demonstration L'accumulateur contient la somme

**Données.** Une liste de valeurs $t_1, \dots, t_n$ ; $T_0 = 0$ ; à chaque tour, $T_k = T_{k-1} + t_k$.

**On cherche.** La valeur de l'accumulateur après $n$ tours.

**Raisonnement.** Démonstration par récurrence : on vérifie la propriété avant la boucle, puis on montre que chaque tour la conserve.

:::: calcul L'invariant de l'accumulateur
- [3] Propriété à prouver : après $k$ tours, $T_k$ est la somme des $k$ premières valeurs.
- [4] Avant la boucle, $k = 0$. Aucune valeur n'est lue et $T_0 = 0$ : la propriété est vraie.
- [4] Supposons-la vraie après $k - 1$ tours : $T_{k-1} = t_1 + \dots + t_{k-1}$.
- [3] Le tour numéro $k$ ajoute $t_k$ :

  $$T_k = (t_1 + \dots + t_{k-1}) + t_k$$

- [4] C'est la somme des $k$ premières valeurs. La propriété est donc encore vraie après le tour $k$.
- [1] Elle est vraie au départ et chaque tour la conserve. Après le dernier tour, $k = n$ :

  $$T_n = t_1 + t_2 + \dots + t_n$$

::::

**Conclusion.** En sortie de boucle, l'accumulateur contient la somme des $n$ valeurs, dans leur unité.

**Source.** [Bertrand Alexis, *Les boucles et les invariants*, cours d'introduction à l'informatique, Université de Liège, 2023, p. 5](https://people.montefiore.uliege.be/abertrand/intro/Session4-boucles_invariants.pdf), pour la méthode de l'invariant, appliquée ici à la somme.

:::

::: facile
Pour faire une somme, on utilise un **accumulateur**.
Avant la boucle, on le met à 0.
Dans la boucle, on lui ajoute chaque valeur.
Après la boucle, on lit le résultat.
:::

## Une boucle dans une boucle

Une plaque porte plusieurs rangées de trous. On répète les rangées, et dans chaque rangée on répète les trous. On écrit une boucle **dans le corps** d'une autre : ce sont des **boucles imbriquées**.

```python
for row in range(3):
    for hole in range(4):
        print(row, hole)
```

![Plaque de 3 rangées et 4 trous, numérotés de 1 à 12 dans l'ordre de perçage ; la boucle extérieure choisit la rangée row de 0 à 2, la boucle intérieure le trou hole de 0 à 3](img/bpy-platine.svg)

**Sur le schéma.**

- **En violet.** La boucle extérieure choisit la rangée. Elle fait 3 tours.
- **En bleu.** La boucle intérieure perce les 4 trous de la rangée. Elle recommence à 0 à chaque nouvelle rangée.
- **Interprétation.** Le corps de la boucle intérieure est exécuté une fois par trou, soit 12 fois.

Si la boucle extérieure fait $m$ tours et la boucle intérieure $n$ tours, le corps intérieur est exécuté $N$ fois :

$$N = m \times n$$

**Ce que cela représente.**

- **Données.** La plaque a $m = 3$ rangées de $n = 4$ trous.
- **Résultat.** $N = 3 \times 4 = 12$ trous percés.
- **Interprétation.** Une instruction placée dans la boucle extérieure, mais hors de la boucle intérieure, n'est exécutée que 3 fois. Le décalage de la ligne décide de tout.

::: demonstration Le nombre de tours de deux boucles imbriquées

**Données.** Une boucle extérieure de $m$ tours. À chacun de ces tours, une boucle intérieure de $n$ tours, où $n$ ne change pas.

**On cherche.** Le nombre $N$ d'exécutions du corps intérieur.

**Raisonnement.** Démonstration directe : on additionne les tours intérieurs faits à chaque tour extérieur.

:::: calcul Addition des tours intérieurs
- [3] Chaque tour extérieur apporte $n$ exécutions. Il y a $m$ tours extérieurs :

  $$N = \underbrace{n + n + \dots + n}_{m \text{ termes}}$$

- [4] Une somme de $m$ termes égaux à $n$ est un produit.
- [1] Résultat :

  $$N = m \times n$$

::::

**Conclusion.** Le corps intérieur est exécuté $m \times n$ fois, un nombre sans unité.

**Source.** [*Complexité des algorithmes itératifs*, travaux dirigés n° 2, Algorithmique, programmation et complexité, université Lyon 1, p. 1 et 2](https://perso.liris.cnrs.fr/vincent.nivoliers/lifapc/Supports/TD/td02.pdf), qui fait compter les tours de boucles imbriquées avec des sommes. La preuve est rédigée ici.

:::

::: facile
On peut mettre une boucle dans une autre boucle.
La première choisit la rangée.
La deuxième perce les trous de cette rangée.
3 rangées de 4 trous font 12 trous.
:::

## Choisir sa boucle

Tout dépend de ce qu'on sait du nombre de tours avant de commencer :

| Je veux | Boucle | Pourquoi |
|---|---|---|
| traiter chaque pièce d'un lot | `for` sur la liste | le lot a une taille connue |
| répéter $n$ fois une action | `for i in range(n)` | $n$ est connu |
| parcourir des lignes et des colonnes | deux `for` imbriqués | les deux tailles sont connues |
| atteindre une cible, un seuil | `while condition` | on ne sait pas combien de tours il faudra |

::: facile
Le nombre de tours est connu : on prend `for`.
On attend un seuil : on prend `while`.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Algorithmique et boucles<br/>(Seconde)"] --> B["Boucles en Python<br/>(BAC+1)"]
    B --> C["Objets en Python"]
    B --> D["Dichotomie"]
    B --> E["Moindres carrés"]
```

Le cours d'[algorithmique](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) a posé l'idée de boucle en Seconde. Ce cours fixe l'écriture en Python et prouve le nombre de tours.

La [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) est une boucle `while` qui coupe un intervalle en deux à chaque tour. Les [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) cumulent plusieurs sommes dans une même boucle. La [programmation orientée objet](poo.md) range ensuite les données et leurs boucles dans des classes.

# Exemple travaillé

**Temps total d'un lot.** Un tour à commande numérique usine un lot de 5 pièces. Les temps relevés sont 42 s, 38 s, 45 s, 40 s et 35 s. Quel est le temps total d'usinage, et le temps moyen par pièce ?

**Étape 1, choisir la boucle.** Le lot a 5 pièces, rangées dans une liste : c'est une boucle bornée `for`.

**Étape 2, initialiser avant, cumuler dedans, lire après.**

```python run
def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


times = [42, 38, 45, 40, 35]    # seconds per part
total = 0                       # before the loop
for t in times:                 # one turn per part
    total = total + t           # inside the loop
print("total :", total, "s")    # after the loop
mean = total / len(times)
print("moyenne :", fr(mean, 1), "s")
```

La fonction `len` donne le nombre d'éléments de la liste, ici 5. Donc `total / len(times)` donne le temps moyen, rangé dans la variable `mean` (« moyenne »). La petite fonction `fr` écrit le nombre avec une virgule.

**Étape 3, suivre la variable.** Le tableau d'état donne `total` après chaque tour :

| Tour | `t` | `total` après le tour |
|---|---|---|
| 1 | 42 | 42 |
| 2 | 38 | 80 |
| 3 | 45 | 125 |
| 4 | 40 | 165 |
| 5 | 35 | 200 |

![Le total après chaque tour : 0 au départ, puis 42, 80, 125, 165 et 200 s ; chaque marche a la hauteur du temps ajouté](img/bpy-accumulateur.svg)

**Sur le graphe.**

- **En bleu.** Le total après chaque tour. Il part de 0, la valeur d'initialisation.
- **En orange.** Le temps ajouté par le tour : c'est la hauteur de la marche.
- **Interprétation.** Après le tour 3, le total 125 s est déjà juste pour les trois premières pièces.

**Étape 4, vérifier à la main.**

:::: calcul Temps total et temps moyen
- [3] Le temps total $T$ est la somme des $n$ temps $t_1, \dots, t_n$ :

  $$T = t_1 + t_2 + \dots + t_n$$

- [3] La [moyenne](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est le total divisé par le nombre de pièces :

  $$\bar{t} = \frac{T}{n}$$

- [2] Application numérique, avec $n = 5$ :

  $$T = 42 + 38 + 45 + 40 + 35 = 200 \text{ s}$$

- [4] Contrôle : les écarts des cinq temps à 40 s valent $+2$, $-2$, $+5$, $0$ et $-5$. Leur somme est nulle, comme il se doit pour une moyenne.
- [1] Résultat, le temps moyen par pièce :

  $$\bar{t} = \frac{200}{5} = 40 \text{ s}$$

::::

**Ce que cela représente.**

- **Données.** Cinq temps d'usinage, en secondes.
- **Méthode.** L'accumulateur suit $T_k = T_{k-1} + t_k$, avec $T_0 = 0$.
- **Résultat.** $T = 200$ s et $\bar{t} = 40$ s.
- **Interprétation.** Le programme fonctionne pour un lot de 5 ou de 500 pièces : seule la liste change.

::: facile
La machine usine 5 pièces.
Le temps total est de 200 secondes.
Chaque pièce prend 40 secondes en moyenne.
:::

# Pièges classiques

> **Piège classique** : la borne de `range`. **Copie fautive :** « `range(1, 10)` parcourt les entiers de 1 à 10. » **Diagnostic :** la borne de droite est exclue, la boucle s'arrête à 9. **Correction :** on écrit `range(1, 11)`. On vérifie sur un petit cas : `range(1, 4)` donne 1, 2 et 3.

> **Piège n°2** : la boucle infinie. **Copie fautive :** « `while n < 100:` suivi de `print(n)` seul. » **Diagnostic :** le corps ne modifie pas `n`, donc la condition reste vraie. **Correction :** chaque tour doit rapprocher la variable de la sortie, par exemple avec `n = n * 2`. En cas d'oubli, Ctrl + C arrête le programme.

> **Piège n°3** : l'accumulateur remis à zéro. **Copie fautive :** « `total = 0` est écrit dans la boucle. » **Diagnostic :** le total repart de 0 à chaque tour ; l'exemple travaillé affiche 35 au lieu de 200. **Correction :** on initialise avant la boucle, sans décalage.

> **Piège n°4** : la lecture décalée. **Copie fautive :** « `print(total)` est décalé de 4 espaces. » **Diagnostic :** la ligne fait partie du corps ; on voit défiler 5 totaux intermédiaires au lieu d'un seul. **Correction :** on aligne `print(total)` sur le mot `for`.

> **Piège n°5** : attendre une égalité avec des nombres décimaux. **Copie fautive :** « `while depth != 1.0:` avec un pas de 0,1. » **Diagnostic :** la machine arrondit 0,1 ; la variable saute par-dessus 1 sans jamais l'égaler. **Correction :** on compte les tours avec un entier et `range` (exercice 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La somme des entiers de 1 à 10

**Difficulté : 1/5**

**Énoncé.** On empile des rouleaux de tôle en triangle : 1 rouleau en haut, 2 dessous, et ainsi de suite jusqu'à 10 rouleaux en bas.

1. Écrivez une boucle qui compte les rouleaux.
2. Donnez la formule qui remplace la boucle, pour $n$ rangées.
3. Vérifiez les deux résultats pour 10 rangées.

**Solution**

1. **La boucle.** On connaît les entiers à parcourir, de 1 à 10. C'est une boucle bornée, avec `range(1, 11)` puisque la borne 11 est exclue :

   ```python
   total = 0
   for i in range(1, 11):
       total = total + i
   print(total)
   ```

2. **La formule.** On écrit la somme deux fois, dans un sens puis dans l'autre.

:::: calcul Somme des entiers de 1 à n
- [3] La boucle calcule la somme $s$ :

  $$s = 1 + 2 + \dots + (n - 1) + n$$

- [4] L'addition est commutative : on peut écrire les mêmes termes dans l'ordre inverse.

  $$s = n + (n - 1) + \dots + 2 + 1$$

- [4] On additionne les deux lignes, terme sous terme. Chaque colonne vaut $n + 1$, et il y a $n$ colonnes :

  $$2s = n\,(n + 1)$$

- [3] On divise par 2 :

  $$s = \frac{n\,(n + 1)}{2}$$

- [2] Pour $n = 10$ :

  $$s = \frac{10 \times 11}{2}$$

- [1] Résultat :

  $$s = 55$$

::::

3. **Vérification.** Dans la boucle, `total` vaut 1, 3, 6, 10, 15, 21, 28, 36, 45, puis 55. La boucle et la formule donnent 55 rouleaux.

Le programme suivant fait les deux calculs, puis montre l'erreur de la borne exclue.

```python run
LAST = 10                          # rows of rolls
total = 0
for i in range(1, LAST + 1):       # range(1, 11): 11 is excluded
    total = total + i
print("boucle, de 1 à", LAST, ":", total)
print("formule n(n + 1)/2 :", LAST * (LAST + 1) // 2)
wrong_total = 0
for i in range(1, LAST):           # range(1, 10): stops at 9
    wrong_total = wrong_total + i
print("avec range(1, 10) :", wrong_total)
```

## Exercice 2 — Combien de tours ?

**Difficulté : 2/5**

**Énoncé.** On reprend le programme du cours :

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

1. Exprimez `n` après $k$ tours.
2. Combien de tours fait la boucle, et que vaut `n` à la fin ?
3. Que devient le résultat si la condition est `n <= 128` ?

**Solution**

1. **Après $k$ tours.** Au départ, `n` vaut 1. Chaque tour le multiplie par 2 : les valeurs forment une [suite géométrique](../../mathematiques/fil-1-linearite/suites-limites.md) de raison 2.
2. **L'arrêt.** On cherche le premier $k$ qui rend la condition fausse.

:::: calcul Arrêt de la boucle qui double
- [3] Après $k$ tours, la variable vaut :

  $$n_k = 2^k$$

- [3] La boucle fait un tour de plus tant que $2^k$ reste sous le seuil $S$. Elle s'arrête au premier $k$ tel que :

  $$2^k \geq S$$

- [4] La suite $2^k$ est croissante : une fois le seuil atteint, elle ne redescend pas. Il suffit d'encadrer $S$ par deux puissances de 2 qui se suivent.
- [2] Pour $S = 100$ :

  $$2^6 = 64 < 100 \leq 128 = 2^7$$

- [1] Résultat : la boucle s'arrête après $k = 7$ tours, avec $n = 128$.

::::

3. **Changer la condition.** Le test `128 <= 128` est vrai : la boucle fait un 8e tour et s'arrête sur `n = 256`. Le choix entre `<` et `<=` change le nombre de tours.

```python run
n = 1
turns = 0
while n < 100:
    n = n * 2
    turns = turns + 1
print("n < 100 :", turns, "tours, n =", n)
n = 1
turns = 0
while n <= 128:
    n = n * 2
    turns = turns + 1
print("n <= 128 :", turns, "tours, n =", n)
```

## Exercice 3 — Les trous d'un rail

**Difficulté : 2/5**

**Énoncé.** Une perceuse à commande numérique perce un rail de 200 mm. Le premier trou est à 20 mm du bord gauche, puis il y a un trou tous les 25 mm. L'abscisse d'un trou doit rester strictement inférieure à 200 mm.

1. Écrivez la boucle qui affiche les abscisses des trous.
2. Combien de trous sont percés, et où est le dernier ?
3. Quelle distance reste-t-il entre le dernier trou et le bord droit ?

**Solution**

1. **La boucle.** On part de 20, on avance de 25, on reste sous 200 :

   ```python
   for x in range(20, 200, 25):
       print(x)
   ```

2. **Le nombre de trous.** On applique la formule du nombre de tours.

:::: calcul Nombre de trous et dernière abscisse
- [3] Le nombre de valeurs de `range(a, b, p)` est :

  $$N = \left\lceil \frac{b - a}{p} \right\rceil$$

- [4] La première valeur est $a$, et on ajoute $p$ entre deux valeurs. La dernière a donc reçu $N - 1$ pas :

  $$x_{\text{fin}} = a + (N - 1)\,p$$

- [2] Avec $a = 20$, $b = 200$ et $p = 25$, en mm :

  $$\frac{b - a}{p} = \frac{180}{25} = 7{,}2$$

- [4] On arrondit à l'entier au-dessus : $N = 8$.
- [1] Résultat : 8 trous, et le dernier est à l'abscisse

  $$x_{\text{fin}} = 20 + 7 \times 25 = 195 \text{ mm}$$

::::

3. **La distance au bord.** Il reste $200 - 195 = 5$ mm. C'est peu pour un trou : le programme est juste, mais le plan est à revoir.

![Rail de 200 mm percé de 8 trous aux abscisses 20, 45, 70, 95, 120, 145, 170 et 195 mm ; il reste 5 mm entre le dernier trou et le bord droit](img/bpy-rail.svg)

**Sur le schéma.**

- **En bleu.** Les 8 trous et leurs abscisses.
- **En rouge.** Les 5 mm qui restent au bout du rail.
- **Interprétation.** La boucle fait ce qu'on lui écrit. C'est au concepteur de contrôler la distance au bord.

```python run
LENGTH = 200                       # mm
FIRST = 20                         # mm
STEP = 25                          # mm
count = 0
for x in range(FIRST, LENGTH, STEP):
    count = count + 1
    print("trou", count, ":", x, "mm")
print("nombre de trous :", len(range(FIRST, LENGTH, STEP)))
print("reste au bord :", LENGTH - x, "mm")
```

## Exercice 4 — Le temps de perçage d'une plaque

**Difficulté : 3/5**

**Énoncé.** Une plaque a 3 rangées de 4 trous. Au début de chaque rangée, la machine met 10 s à se placer. Chaque trou demande ensuite 6 s.

1. Écrivez le programme qui calcule le temps total avec deux boucles.
2. Donnez la formule du temps total pour $m$ rangées de $n$ trous.
3. Un élève décale la ligne des 10 s dans la boucle intérieure. Quel temps obtient-il ?

**Solution**

1. **Le programme.** Le placement se fait une fois par rangée : sa ligne est dans la boucle extérieure, avant la boucle intérieure.

   ```python
   total = 0
   for row in range(3):
       total = total + 10
       for hole in range(4):
           total = total + 6
   print(total)
   ```

2. **La formule.** On compte combien de fois chaque ligne est exécutée.

:::: calcul Temps total de perçage
- [3] Notons $d$ le temps de placement et $t$ le temps par trou. Une rangée dure :

  $$T_{\text{rangée}} = d + n\,t$$

- [4] La boucle extérieure répète cette durée $m$ fois :

  $$T = m\,(d + n\,t)$$

- [2] Avec $m = 3$, $n = 4$, $d = 10$ s et $t = 6$ s :

  $$T = 3 \times (10 + 4 \times 6)$$

- [1] Résultat :

  $$T = 102 \text{ s}$$

::::

3. **L'erreur de décalage.** Les 10 s sont alors comptées à chaque trou, soit 12 fois au lieu de 3. Le programme affiche $12 \times (10 + 6) = 192$ s. Python ne signale rien : seul un calcul à la main révèle l'erreur.

```python run
ROWS, HOLES = 3, 4
PLACING, DRILLING = 10, 6          # seconds
total = 0
for row in range(ROWS):
    total = total + PLACING        # once per row
    for hole in range(HOLES):
        total = total + DRILLING   # once per hole
    print("rangée", row + 1, ":", total, "s")
wrong_total = 0
for row in range(ROWS):
    for hole in range(HOLES):
        wrong_total = wrong_total + PLACING + DRILLING
print("mauvais décalage :", wrong_total, "s")
```

## Exercice 5 — La boucle qui ne s'arrête pas

**Difficulté : 3/5**

**Énoncé.** Une fraise descend par passes de 0,1 mm jusqu'à 1 mm de profondeur. Un élève écrit :

```python
depth = 0.0
while depth != 1.0:
    depth = depth + 0.1
```

Le programme ne s'arrête jamais.

1. Montrez que 0,1 n'a pas d'écriture exacte en base 2.
2. Expliquez pourquoi la boucle est infinie.
3. L'élève remplace `!=` par `<`. Combien de passes la fraise fait-elle ?
4. Proposez une écriture sûre.

**Solution**

1. **Le nombre 0,1 en base 2.** La machine range un nombre décimal sous la forme d'un entier divisé par une puissance de 2.

:::: calcul Le nombre 0,1 n'est pas une fraction de dénominateur puissance de 2
- [3] Supposons qu'il existe deux entiers positifs $a$ et $m$ tels que :

  $$\frac{1}{10} = \frac{a}{2^m}$$

- [4] On multiplie les deux membres par $10 \times 2^m$ :

  $$2^m = 10\,a$$

- [4] Le membre de droite est un multiple de 5. Le membre de gauche ne contient que des facteurs 2 : 5 ne le divise pas.
- [1] C'est impossible : 0,1 est donc arrondi dans la machine.

::::

2. **La boucle infinie.** Les arrondis s'ajoutent. Après 10 tours, `depth` vaut 0,9999999999999999. Après 11 tours, il vaut environ 1,1. Il n'est jamais égal à 1, donc la condition `depth != 1.0` reste vraie.
3. **Avec `<`.** Après 10 passes, 0,9999999999999999 est encore inférieur à 1 : la boucle fait une 11e passe. La fraise descend à 1,1 mm, soit 0,1 mm de trop.
4. **L'écriture sûre.** On connaît le nombre de passes : c'est une boucle `for`. On compte avec un entier, et on calcule la profondeur à chaque tour.

```python run
def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


depth = 0.0
passes = 0
while depth < 1.0:                 # not safe with decimals
    depth = depth + 0.1
    passes = passes + 1
    if passes >= 10:
        print("passe", passes, ":", fr(depth, 16), "mm")
print("avec while :", passes, "passes")
for number in range(1, 11):        # safe: integer counter
    depth = number / 10
print("avec for :", number, "passes,", fr(depth, 1), "mm")
```

## Exercice 6 — Le refroidissement d'une pièce

**Difficulté : 4/5**

**Énoncé.** Une pièce sort du four à 200 °C, dans un atelier à 20 °C. Chaque minute, son écart de température avec l'atelier diminue de 10 %. On peut la poser sur le convoyeur quand elle ne dépasse plus 50 °C.

1. Écrivez la boucle qui compte les minutes d'attente.
2. Exprimez la température après $k$ minutes.
3. Trouvez le nombre de minutes par le calcul.

**Solution**

1. **La boucle.** On attend un seuil : c'est une boucle `while`. On continue tant que la pièce est au-dessus de 50 °C.

   ```python
   temperature = 200
   minutes = 0
   while temperature > 50:
       temperature = 20 + (temperature - 20) * 0.9
       minutes = minutes + 1
   ```

2. **La température.** L'écart est multiplié par 0,9 à chaque minute : c'est une suite géométrique.
3. **Le calcul.** On résout l'inéquation avec un [logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md).

:::: calcul Nombre de minutes d'attente
- [3] Notons $\theta_a$ la température de l'atelier, $\theta_0$ celle de départ et $q$ le facteur de baisse, avec $0 < q < 1$ :

  $$\theta_k = \theta_a + (\theta_0 - \theta_a)\,q^k$$

- [3] La boucle s'arrête au premier $k$ tel que $\theta_k \leq \theta_s$, où $\theta_s$ est le seuil :

  $$q^k \leq \frac{\theta_s - \theta_a}{\theta_0 - \theta_a}$$

- [4] La fonction logarithme népérien est croissante : on l'applique aux deux membres. Puis on divise par $\ln q$, qui est négatif, donc le sens change :

  $$k \geq \frac{1}{\ln q}\,\ln\left(\frac{\theta_s - \theta_a}{\theta_0 - \theta_a}\right)$$

- [2] Avec $q = 0{,}9$ et des écarts de 30 °C et 180 °C :

  $$k \geq \frac{\ln(30/180)}{\ln 0{,}9} \approx 17{,}006$$

- [1] Résultat, le premier entier qui convient :

  $$k = 18 \text{ min}$$

::::

**Vérification.** Après 17 minutes, la pièce est à 50,02 °C, juste au-dessus du seuil. Après 18 minutes, elle est à 47,02 °C. Arrondir 17,006 à 17 donnerait une minute de moins : on prend toujours l'entier au-dessus.

![Température de la pièce minute par minute, de 200 °C à 47 °C ; la ligne orange du seuil 50 °C est franchie à la 18e minute](img/bpy-refroidissement.svg)

**Sur le graphe.**

- **En bleu.** La température à la fin de chaque minute, encore au-dessus du seuil.
- **En vert.** La 18e minute : la température passe sous 50 °C et la boucle s'arrête.
- **Interprétation.** La pièce refroidit vite au début, puis de plus en plus lentement.

```python run
from math import log


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


ROOM, START, LIMIT = 20, 200, 50   # degrees Celsius
FACTOR = 0.9
temperature = START
minutes = 0
while temperature > LIMIT:
    temperature = ROOM + (temperature - ROOM) * FACTOR
    minutes = minutes + 1
    if minutes >= 17:
        print(minutes, "min :", fr(temperature, 2), "°C")
bound = log((LIMIT - ROOM) / (START - ROOM)) / log(FACTOR)
print("calcul : k ≥", fr(bound, 3))
```

## Exercice 7 — Le seuil de réapprovisionnement (exercice pivot : gestion de stock)

**Difficulté : 5/5**

**Énoncé.** Un magasin d'atelier a 500 vis en stock. Le poste de montage en prélève 35 par heure. On passe commande dès que le stock passe **sous** 100 vis (voir aussi la [gestion des stocks](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md)).

1. Écrivez la boucle qui compte les heures jusqu'à la commande.
2. Après combien d'heures faut-il commander, et que reste-t-il en stock ?
3. Même question si le poste prélève 40 vis par heure.
4. Que se passe-t-il à 40 vis par heure si l'on écrit `>` au lieu de `>=` ?

**Solution**

1. **La boucle.** On attend un seuil, c'est une boucle `while`. On continue tant que le stock est **supérieur ou égal** à 100 :

   ```python
   stock = 500
   hours = 0
   while stock >= 100:
       stock = stock - 35
       hours = hours + 1
   print(hours, stock)
   ```

2. **Le résultat.** On cherche le premier nombre d'heures $k$ qui fait passer le stock sous le seuil.

::: demonstration

**Données.** Stock initial $S_0 = 500$ vis ; prélèvement $c = 35$ vis par heure ; seuil $L = 100$ vis ; commande dès que le stock est strictement inférieur à $L$.

**On cherche.** Le plus petit entier $k$ tel que le stock passe sous $L$, et le stock à cet instant.

**Raisonnement.** Démonstration directe : on exprime le stock après $k$ heures, on résout l'inéquation du premier degré, puis on prend le plus petit entier solution.

:::: calcul Heure de la commande
- [3] Chaque heure retire $c$ vis. Après $k$ heures :

  $$S_k = S_0 - c\,k$$

- [3] On commande dès que ce stock est sous le seuil :

  $$S_0 - c\,k < L$$

- [4] On retire $S_0$, puis on divise par $-c$, qui est négatif : le sens de l'inégalité change.

  $$k > \frac{S_0 - L}{c}$$

- [2] Avec les données :

  $$k > \frac{400}{35} \approx 11{,}43$$

- [4] Le nombre d'heures est un entier. Le plus petit entier strictement supérieur à 11,43 est 12.
- [2] Stock restant :

  $$S_{12} = 500 - 35 \times 12$$

- [1] Résultat :

  $$k = 12 \text{ h} \qquad S_{12} = 80 \text{ vis}$$

::::

**Conclusion.** Il faut commander après 12 heures, avec 80 vis en stock.

:::

3. **Avec 40 vis par heure.** La fraction tombe juste :

:::: calcul Heure de la commande à 40 vis par heure
- [3] La condition est la même :

  $$k > \frac{S_0 - L}{c}$$

- [2] Avec $c = 40$ :

  $$k > \frac{400}{40} = 10$$

- [4] L'inégalité est stricte : $k = 10$ ne convient pas. À cet instant, il reste exactement 100 vis, et 100 n'est pas sous 100.
- [1] Résultat : on commande après $k = 11$ heures, avec $500 - 40 \times 11 = 60$ vis.

::::

4. **Avec `>`.** À la 10e heure, le test `100 > 100` est faux. La boucle s'arrête une heure trop tôt, à 100 vis.

![Stock de vis heure par heure pour 35 et 40 vis prélevées par heure ; seuil de 100 vis ; commande à 12 h avec 80 vis à 35 par heure, à 11 h avec 60 vis à 40 par heure](img/bpy-stock.svg)

**Sur le graphe.**

- **En bleu.** 35 vis par heure : le stock passe de 115 à 80 à la 12e heure.
- **En violet.** 40 vis par heure : le stock touche 100 à la 10e heure, sans passer dessous.
- **Interprétation.** Le point violet posé sur le seuil montre pourquoi le choix entre `>` et `>=` compte.

```python run
INITIAL_STOCK = 500                # screws
REORDER_LEVEL = 100                # order when the stock is below this
for screws_per_hour in (35, 40):
    stock = INITIAL_STOCK
    hours = 0
    while stock >= REORDER_LEVEL:
        stock = stock - screws_per_hour
        hours = hours + 1
    gap = INITIAL_STOCK - REORDER_LEVEL
    turns = gap // screws_per_hour + 1     # formula of the course
    print(screws_per_hour, "vis/h : commande après", hours, "h,",
          "stock", stock, "vis, formule :", turns)
```

**Ce que cela représente.**

- **Données.** Stock $S_0 = 500$ vis, prélèvement de 35 vis par heure, seuil de 100 vis.
- **Méthode.** La boucle calcule $S_k = S_{k-1} - 35$ tant que $S_{k-1} \geq 100$ : le test porte sur le stock avant le tour.
- **Résultat.** $S_{11} = 115$ et $S_{12} = 80 < 100$ : commande après 12 h.
- **Interprétation.** La boucle et l'inéquation donnent la même heure. Le symbole `>=` traduit la consigne « passe sous 100 ».

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de tours fait `for i in range(3, 20, 4):`, et quelle est la dernière valeur de `i` ?
2. On mesure des pièces jusqu'à trouver la première pièce hors tolérance. Boucle `for` ou boucle `while` ? Justifiez par une phrase.
3. Lina affirme : « Une boucle `while` fait toujours au moins un tour. » Vrai ou faux ?
4. Un programme contient `total = 0` dans le corps de sa boucle `for t in [10, 20, 30]:`, avant `total = total + t`. Qu'affiche `print(total)` après la boucle ?
5. Une boucle de 6 tours contient une boucle de 5 tours.
   - **Question a.** Combien de fois le corps intérieur est-il exécuté ?
   - **Question b.** Combien de fois une ligne placée juste avant la boucle intérieure est-elle exécutée ?

**Solution**

1. **5 tours, et la dernière valeur est 19.** Les valeurs sont 3, 7, 11, 15 et 19 ; la suivante, 23, dépasse 20. À revoir : [La boucle bornée](#la-boucle-bornee-for-et-la-fonction-range).
2. **Une boucle `while`.** On ne sait pas d'avance combien de pièces il faudra mesurer. À revoir : [Choisir sa boucle](#choisir-sa-boucle).
3. **Faux.** La condition est testée avant le premier tour ; si elle est fausse, le corps n'est jamais exécuté. À revoir : [La boucle non bornée](#la-boucle-non-bornee-while).
4. **30.** Le total repart de 0 à chaque tour : il ne garde que la dernière valeur. À revoir : [Cumuler dans une boucle](#cumuler-dans-une-boucle).
5. **On compte les tours de chaque boucle.** À revoir : [Une boucle dans une boucle](#une-boucle-dans-une-boucle).
   - **Réponse a.** 6 fois 5 font 30 exécutions.
   - **Réponse b.** La ligne est dans la boucle extérieure seule : 6 exécutions.

## L'essentiel

- Une boucle répète un bloc d'instructions, le corps de la boucle, décalé de 4 espaces.
- Boucle `for` quand le nombre de tours est connu, boucle `while` quand on attend une condition.
- La borne de droite de `range` est exclue. Le nombre de tours est :
  - $\boldsymbol{N = \lceil (b - a)/p \rceil}$
- La condition d'un `while` est testée avant chaque tour. Le corps doit finir par la rendre fausse.
- Une quantité qui perd $c$ à chaque tour, tant qu'elle vaut au moins $L$, donne :
  - $\boldsymbol{N = \lfloor (S_0 - L)/c \rfloor + 1}$
- Pour cumuler : initialiser avant, cumuler dedans, lire après.
  - $\boldsymbol{T_k = T_{k-1} + t_k}$
- Deux boucles imbriquées multiplient leurs nombres de tours :
  - $\boldsymbol{N = m \times n}$
- On ne teste pas l'égalité de deux nombres décimaux : on compte avec un entier.
- Image mentale : `for` suit une liste de courses, `while` remplit un seau jusqu'au trait.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil Python | Section |
|---|---|---|
| Répéter $n$ fois une action | `for i in range(n):` | Boucle bornée |
| Parcourir les entiers de $a$ à $b$ compris | `for i in range(a, b + 1):` | Piège classique, exercice 1 |
| Avancer de $p$ en $p$ | `for x in range(a, b, p):` | Exercice 3 |
| Traiter chaque élément d'une liste | `for x in values:` | Exemple travaillé |
| Répéter jusqu'à un seuil | `while condition:` | Exercices 2, 6 et 7 |
| Cumuler une somme | `total = 0`, puis `total = total + x` dans la boucle | Exemple travaillé |
| Parcourir des lignes et des colonnes | deux boucles `for` imbriquées | Exercice 4 |
| Avancer d'un pas décimal | compter avec un entier, puis diviser | Exercice 5 |
| Suivre un programme à la main | tableau d'état, une ligne par tour | Boucle non bornée |

# Ressources et liens

## Sources du cours

- [Jean-Philippe Préaux, *Bases de programmation en Python*, cours de classe préparatoire, site d'Aix-Marseille Université](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Chapitre2_programmation.pdf) : valeurs de `range`, boucles `for` et `while`.
- [Bertrand Alexis, *Les boucles et les invariants*, cours d'introduction à l'informatique, Université de Liège, 2023](https://people.montefiore.uliege.be/abertrand/intro/Session4-boucles_invariants.pdf) : preuves « L'arrêt d'une boucle qui diminue une quantité » et « L'accumulateur contient la somme ».
- [*Complexité des algorithmes itératifs*, travaux dirigés, université Lyon 1](https://perso.liris.cnrs.fr/vincent.nivoliers/lifapc/Supports/TD/td02.pdf) : preuve « Le nombre de tours de deux boucles imbriquées ».

## Vidéos et liens

- [Vidéo — jaicompris : la boucle for avec range](https://youtu.be/4AY3YiduC14)
- [Vidéo — jaicompris : la boucle while](https://youtu.be/wlWjpfgaWAA)
- [Documentation officielle de Python : les instructions `for` et `while`, et la fonction `range`](https://docs.python.org/fr/3/tutorial/controlflow.html)
- [Documentation officielle de Python : les nombres à virgule flottante, problèmes et limites](https://docs.python.org/fr/3/tutorial/floatingpoint.html)
- [Patrick Fuchs et Pierre Poulain, *Cours de Python*, Université Paris Cité, chapitre 5 : boucles et comparaisons](https://python.sdv.u-paris.fr/05_boucles_comparaisons/)
- [Algorithmique et boucles, côté mathématiques (Seconde)](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md)
- [Programmation orientée objet en Python](poo.md)
