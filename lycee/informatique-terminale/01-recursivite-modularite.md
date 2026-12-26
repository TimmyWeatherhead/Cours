---
id: Timmy-INF-TLE-RMOD-001
titre: Récursivité, modularité, paquets et bibliothèques : structurer un programme d'atelier
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, récursivité, pile d'appels, modularité, paquets, bibliothèques]
ordre: 1
resume: Un problème qui se décompose en sous-problèmes identiques se résout par récursivité : une fonction qui s'appelle elle-même, avec un cas de base et une pile d'appels. Pour ne pas tout réécrire, on découpe son code en modules et on importe des paquets (bibliothèques) ; dans la cellule de palettisation, le poste de supervision compte ainsi les colis d'une arborescence de production.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [piles, files et arbres en 1re](../informatique-premiere/04-structures-donnees-piles-files-arbres.md) · [fonctions Python en 2de](../informatique-seconde/01-python-bases-types-conditions-boucles-fonctions.md) · **Sert à** : [arbres et graphes](02-arbres-graphes.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Langages et programmation » : écrire un programme récursif et analyser son fonctionnement, utiliser des bibliothèques, créer des modules simples et les documenter

**À la fin de ce cours, vous saurez :**

- écrire une fonction récursive avec son cas de base (exercices 1, 3 et 4) ;
- compter les appels et estimer la mémoire utilisée (exercices 1 et 6) ;
- accélérer un calcul (exercices 2 et 6) ;
- démontrer une formule par récurrence (exercices 1, 3, 5 et 6) ;
- parcourir une arborescence et mesurer un paquet (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un grand problème se décompose en problèmes identiques plus petits

Dans la cellule de palettisation de l'atelier GMP, le poste de supervision lit les données de l'automate M221. Il range chaque palette produite dans une arborescence de dossiers : `production/2026-12-02/palette_2/colis`, et ainsi de suite.

Compter tous les colis de la production, c'est compter les colis de chaque palette, qui se comptent eux-mêmes comme des mini-productions. Le problème « compter les colis d'un dossier » se décompose en problèmes identiques « compter les colis des sous-dossiers ».

::: facile
Un gros problème se coupe en petits problèmes pareils.

Chaque petit problème ressemble au grand.

On les résout tous de la même façon.

Le programme de l'atelier compte ainsi les colis.
:::

## Une fonction qui s'appelle elle-même : la récursivité

La **récursivité** consiste à définir une fonction qui s'appelle elle-même pour résoudre un sous-problème plus petit. Toute fonction récursive comporte deux parties indispensables :

- le **cas de base** : la condition qui arrête la récursion et renvoie une valeur directement (sans appel) ;
- le **cas récursif** : l'appel de la fonction sur un problème strictement plus petit.

```mermaid
flowchart TB
    A["problème de taille n"] --> B{"cas de base atteint ?"}
    B -- "oui" --> C["valeur directe"]
    B -- "non" --> D["appel récursif<br/>sur taille n − 1"]
    D --> A
    C --> E["la valeur remonte<br/>jusqu'au premier appel"]
```

::: facile
Une fonction récursive s'appelle elle-même.
Le problème devient plus petit à chaque appel.
Le cas de base arrête les appels.
Sans cas de base, le programme plante.
:::

## La pile d'appels mémorise chaque appel en attente

Chaque appel de fonction empile un **cadre d'appel** (arguments, variables locales, adresse de retour) sur la **pile d'appels** (structure dernier entré, premier sorti (LIFO), vue en [1re](../informatique-premiere/04-structures-donnees-piles-files-arbres.md)).

Tant que la fonction s'appelle elle-même, la pile grandit ; quand le cas de base est atteint, les valeurs remontent et les cadres se dépilent un par un. Si la récursion ne s'arrête jamais, la pile déborde : Python lève `RecursionError` (profondeur limitée à environ 1000 appels par défaut).

![La pile d'appels de factorielle(4) : 5 cadres empilés de factorielle(4) à factorielle(0) = 1 (cas de base), la valeur 24 remonte ; bilan 5 appels (n + 1), profondeur 5 cadres, mémoire 5 × 256 o = 1280 o](img/01-pile-appels.svg)

::: facile
Chaque appel pousse un cadre sur la pile.

La pile est dernier entré, premier sorti (LIFO).

Trop d'appels remplissent la pile.

Le programme plante alors.
:::

## Modularité, paquets et bibliothèques : réutiliser au lieu de réécrire

Un **module** est un fichier `.py` contenant des fonctions ; un **paquet** (paquetage, « package ») regroupe plusieurs modules dans un dossier avec un fichier `__init__.py`.

Une **bibliothèque** (ou API, « interface de programmation ») est l'ensemble des fonctions qu'un paquet met à disposition. Plutôt que de réécrire le pilotage du convoyeur, le poste de l'opérateur importe le paquet `palettisation` déjà écrit et testé : `import palettisation`.

::: facile
Un module est un fichier de fonctions.

Un paquet regroupe plusieurs modules.

Le poste importe le paquet palettisation.

Il réutilise le code déjà écrit.
:::

> **À retenir** : une fonction récursive décompose le problème jusqu'au cas de base, et chaque appel occupe un cadre dans la pile d'appels. Un paquet regroupe des modules réutilisables que l'on importe au lieu de réécrire.

# Les formules

## La définition par récurrence

La factorielle se définit par récurrence : le produit des $n$ premiers entiers se ramène au produit des $n-1$ premiers, jusqu'au cas de base :

$$n! = n \times (n-1)! \quad \text{pour } n \geq 1, \qquad 0! = 1$$

**Ce que cela représente.**

- **Données.** Un entier $n \geq 0$.
- **Méthode.** Pour $n \geq 1$, on multiplie $n$ par le résultat de l'appel récursif sur $n-1$ ; pour $n = 0$, on renvoie 1 directement.
- **Résultat.** $5! = 5 \times 4! = 5 \times 4 \times 3 \times 2 \times 1 = 120$.
- **Interprétation.** La définition « descend » de $n$ jusqu'à 0, puis le résultat « remonte » en se multipliant : c'est exactement le mouvement de la pile d'appels.

::: demonstration Le produit des n premiers entiers
**Données.** La définition $0! = 1$ et $n! = n \times (n-1)!$ pour $n \geq 1$.

**On cherche.** Montrer que $n! = 1 \times 2 \times \cdots \times n$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** Pour $n = 0$, $0! = 1$, et le produit vide vaut 1 : la propriété est vraie.
**Étape 2, hérédité.** Supposons $(n-1)! = 1 \times \cdots \times (n-1)$. Alors $n! = n \times (n-1)! = n \times 1 \times \cdots \times (n-1) = 1 \times \cdots \times n$.

**Conclusion.** Pour tout $n \geq 0$, $n! = 1 \times 2 \times \cdots \times n$. Analyse d'unités : sans unité (un produit de nombres).

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Le nombre d'appels et la mémoire de la pile

Comptons les appels de la factorielle récursive. Notons $A(n)$ le nombre d'appels pour calculer $n!$ :

$$A(0) = 1 \quad \text{et} \quad A(n) = A(n-1) + 1 \quad \text{pour } n \geq 1, \qquad \text{donc} \qquad A(n) = n + 1$$

Chaque appel occupe un cadre de $t_{\text{cadre}}$ octets dans la pile ; la mémoire totale vaut :

$$M(n) = A(n) \times t_{\text{cadre}} = (n+1)\, t_{\text{cadre}}$$

**Ce que cela représente.**

- **Données.** $n = 5$ et $t_{\text{cadre}} = 256\,\text{o}$ (cadre d'appel) dans l'exemple.
- **Méthode.** On compte les appels ($A(5) = 6$) puis on multiplie par la taille d'un cadre.
- **Résultat.** $M(5) = 6 \times 256\,\text{o} = 1536\,\text{o}$.
- **Interprétation.** La récursivité coûte de la mémoire : à la profondeur maximale (1000), la pile occupe $1001 \times 256\,\text{o} = 256\,256\,\text{o}$, soit environ $256\,\text{ko}$. Les 256 octets par cadre sont une valeur d'exemple : la vraie taille dépend de Python et de la machine.

::: demonstration Nombre d'appels de la factorielle
**Données.** $A(0) = 1$ et $A(n) = A(n-1) + 1$ pour $n \geq 1$.

**On cherche.** $A(n)$ en fonction de $n$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** $A(0) = 1 = 0 + 1$ : la formule $A(n) = n+1$ est vraie pour $n = 0$.
**Étape 2, hérédité.** Supposons $A(n-1) = n$. Alors $A(n) = A(n-1) + 1 = n + 1$.

**Conclusion.** Pour tout $n \geq 0$, $A(n) = n+1$ appels, et la mémoire de la pile vaut $M(n) = (n+1)\,t_{\text{cadre}}$. Analyse d'unités : $A(n)$ sans unité, $M(n)$ en octets.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## La complexité : compter les opérations élémentaires

La **complexité** compte les opérations élémentaires en fonction de la taille $n$. La factorielle naïve fait $n$ multiplications : complexité **linéaire** $O(n)$. L'exponentiation rapide calcule $x^n$ en divisant $n$ par 2 à chaque appel : au plus $2\log_2 n + 1$ multiplications, complexité **logarithmique** $O(\log n)$ :

$$C_{\text{rapide}}(n) \leq 2\log_2 n + 1$$

**Ce que cela représente.**

- **Données.** $x = 2$, $n = 10$.
- **Méthode.** La version naïve multiplie $n$ fois ; la version rapide élève au carré les résultats intermédiaires.
- **Résultat.** $2^{10} = 1024$ en 10 multiplications (naïf) contre 5 (rapide).
- **Interprétation.** Diviser la taille par 2 à chaque étape fait gagner un temps considérable sur les grands $n$.

## La taille d'un paquet

La taille d'un paquet se mesure comme la somme des tailles de ses modules, en octets (o) :

$$T_{\text{paquet}} = \sum_{i=1}^{m} T_i$$

**Ce que cela représente.**

- **Données.** Le paquet `palettisation` : 6 modules de tailles $T_i$ en octets.
- **Résultat.** $T_{\text{paquet}} = 120 + 4096 + 8192 + 16384 + 2048 + 1024 = 31\,864\,\text{o}$.
- **Interprétation.** Un kilooctet vaut 1 000 octets, donc $31\,864\,\text{o} = 31{,}9\,\text{ko}$. Certains logiciels comptent en kibioctets, avec $1\,\text{Kio} = 1\,024\,\text{o}$. Le même paquet y pèse $31{,}1\,\text{Kio}$.

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$ | taille du problème | 5 colis à traiter |
| $A(n)$ | nombre d'appels récursifs (sans unité) | $A(5) = 6$ |
| $t_{\text{cadre}}$ | taille d'un cadre d'appel | $256\,\text{o}$ |
| $M(n)$ | mémoire de la pile d'appels | $M(5) = 1536\,\text{o}$ |
| $T_{\text{paquet}}$ | taille d'un paquet | $31\,864\,\text{o} = 31{,}9\,\text{ko}$ |

## Le regard du Système international

Le Système international compte 7 unités de base (BIPM, [unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)). Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des tailles en octets et des durées en secondes.

L'octet n'est pas une unité SI, mais il se convertit en bits ($1\,\text{o} = 8\,\text{bit}$, le bit étant sans dimension), et un débit se lit en $\text{bit}/\text{s}$, c'est-à-dire en $\text{s}^{-1}$. La puissance du convoyeur s'exprime en watts, unité dérivée du SI : $1\,\text{W} = 1\,\text{kg}\cdot\text{m}^2\cdot\text{s}^{-3}$, et l'énergie en joules : $1\,\text{J} = 1\,\text{W}\cdot\text{s} = 1\,\text{kg}\cdot\text{m}^2\cdot\text{s}^{-2}$.

**L'énergie du convoyeur sur une heure.** Dans la cellule de palettisation, le convoyeur est donné pour $48\,\text{W}$ sur sa plaque signalétique ; il tourne $1\,\text{h}$. On convertit **avant** le calcul la durée en unité SI : $1\,\text{h} = 3600\,\text{s}$. Puis :

$$E = P \times t = 48\,\text{W} \times 3600\,\text{s} = 172\,800\,\text{J} = 172{,}8\,\text{kJ}$$

Vérification : $172\,800\,\text{J} \div 3600\,\text{s} = 48\,\text{W}$ ✓ — on retrouve la puissance annoncée. (Le robot à ventouses et l'automate M221 sont alimentés sur le même réseau de l'atelier.)

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $n! = n \times (n-1)!$ | sans unité | nombre × nombre = nombre ✓ |
| $A(n) = n + 1$ | sans unité | entier + entier = entier ✓ |
| $M(n) = (n+1)\,t_{\text{cadre}}$ | $n$ sans unité, $t_{\text{cadre}}$ en o | sans unité × o = o ✓ |
| $T_{\text{paquet}} = \sum_{i=1}^{m} T_i$ | chaque $T_i$ en o | une somme d'octets est en octets ✓ |
| $E = P \times t$ | $P$ en W, $t$ en s | $\text{W} \times \text{s} = \text{kg}\cdot\text{m}^2\cdot\text{s}^{-2} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée qui arrive dans une autre unité (h, ko, g…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : fonctions<br/>Python"] --> B["1re : piles<br/>(LIFO)"]
    B --> C["terminale :<br/>récursivité"]
    C --> D["arbres, graphes<br/>(chapitre 2)"]
    C --> E["diviser pour régner<br/>(chapitre 3)"]
    C --> F["paquets et<br/>bibliothèques"]
```

En [seconde](../informatique-seconde/01-python-bases-types-conditions-boucles-fonctions.md), vous avez écrit des fonctions qui s'exécutent du haut vers le bas. En [première](../informatique-premiere/04-structures-donnees-piles-files-arbres.md), vous avez vu la pile, structure dernier entré premier sorti : c'est exactement la structure de la pile d'appels.

Ce chapitre fait le lien : la récursivité empile des appels comme on empile des assiettes. Elle sert ensuite aux [arbres et graphes](02-arbres-graphes.md) (parcours récursifs) et au [diviser pour régner](03-diviser-regner-plus-courts-chemins.md), où chaque appel travaille sur une moitié du problème.

# Exemple travaillé

**Compter les colis d'une arborescence et mesurer le paquet « palettisation » installé sur le poste de l'opérateur.** L'automate M221 a exporté l'arborescence suivante ; le poste de l'opérateur héberge le paquet `palettisation` composé de 6 modules.

![Arborescence exportée par l'automate M221 : production/ contient les dates 2026-12-02 et 2026-12-03 ; 2026-12-02 contient palette_2 (3 colis, 1 défaut) et palette_3 (1 colis, 2 défauts) ; 2026-12-03 contient palette_4 (2 colis, 0 défaut) ; le total est 6 colis et 3 défauts](img/01-arborescence-colis.svg)

**Étape 1, écrire la fonction récursive.** On parcourt le dictionnaire ; la clé `colis` compte les éléments de sa liste, tout autre dictionnaire déclenche un appel récursif :

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

arbo = {
    "production": {
        "2026-12-02": {
            "palette_2": {"colis": ["c101", "c102", "c104"],
                "defauts": ["d2"]},
            "palette_3": {"colis": ["c105"], "defauts": ["d4", "d5"]},
        },
        "2026-12-03": {
            "palette_4": {"colis": ["c201", "c202"], "defauts": []},
        },
    }
}

appels = 0

def compter_colis(dossier):
    global appels
    appels += 1
    total = 0
    for cle, contenu in dossier.items():
        if cle == "colis":
            total += len(contenu)
        elif isinstance(contenu, dict):
            total += compter_colis(contenu)
    return total

nb = compter_colis(arbo)
print("colis comptés :", nb)
print("appels récursifs :", appels)
```

**Étape 2, lire le résultat.** 6 colis, en 7 appels (1 pour `production`, 2 pour les dates, 3 pour les palettes, 1 pour la racine). La profondeur maximale de la pile est 4 cadres.

**Étape 3, mesurer le paquet.** On additionne les tailles des 6 modules :

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

tailles_o = {"__init__.py": 120, "convoyeur.py": 4096, "robot.py": 8192,
             "automate_m221.py": 16384, "capteurs.py": 2048, "utils.py": 1024}
total_o = sum(tailles_o.values())
print("taille du paquet :", total_o, "o")
print("soit", fr(total_o / 1000, 1), "ko")
```

**Étape 4, vérifier la conversion.** $31\,864 \div 1\,000 = 31{,}864$, arrondi à $31{,}9\,\text{ko}$ ✓. En kibioctets, on divise par 1 024 et on trouve $31{,}1\,\text{Kio}$.

![Exemple travaillé : à gauche l'arborescence qui donne 6 colis en 7 appels, à droite le paquet palettisation dont les 6 modules totalisent 31 864 octets soit 31,9 ko](img/01-exemple-paquet.svg)

**Sur le schéma.**

- **Données lues.** 6 colis, 7 appels, 31 864 o = 31,9 ko.
- **Vérification du calcul.** $3 + 1 + 2 = 6$ colis ✓ ; $120 + 4096 + 8192 + 16384 + 2048 + 1024 = 31\,864$ ✓ ; $31\,864 / 1\,000 = 31{,}9$ ko ✓.
- **Interprétation.** La récursivité a parcouru toute l'arborescence sans boucle imbriquée écrite à la main ; le paquet tient en 31,9 ko, négligeable devant la mémoire du poste.

**Étape 5, interpréter pour l'atelier.** Le poste de supervision peut ainsi afficher « 6 colis produits » sans parcourir chaque palette à la main. La taille du paquet justifie de l'installer sur le poste de l'opérateur plutôt que de réécrire ses fonctions.

# Pièges classiques

> **Piège classique** : oublier le cas de base. Une fonction récursive sans condition d'arrêt s'appelle indéfiniment ; Python lève `RecursionError: maximum recursion depth exceeded` quand la pile d'appels déborde (environ 1000 cadres). **Détection** : écrire le cas de base en premier, et le tester seul (par exemple `factorielle(0)` renvoie 1).

> **Piège n°2** : croire que la récursivité ne coûte rien. Chaque appel empile un cadre ($t_{\text{cadre}}$ octets) : la factorielle de 5 occupe déjà $6 \times 256\,\text{o} = 1536\,\text{o}$, et une récursion de profondeur 1000 occupe environ $256\,\text{ko}$. **Détection** : compter les appels avec un compteur global et mesurer la profondeur.

> **Piège n°3** : confondre kilooctet et kibioctet. $1\,\text{ko}$ vaut $1\,000\,\text{o}$ et $1\,\text{Kio}$ vaut $1\,024\,\text{o}$. Le même paquet pèse donc 31,9 ko ou 31,1 Kio. **Détection** : si un logiciel affiche un nombre plus petit que prévu, il compte sans doute en kibioctets.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Factorielle récursive

**Difficulté : 1/5**

On définit la factorielle par $0! = 1$ et $n! = n \times (n-1)!$ pour $n \geq 1$. Écrire en Python la fonction récursive `factorielle(n)` avec un compteur d'appels, puis donner $5!$ et le nombre d'appels $A(5)$.

**Solution**

```python run
appels = 0

def factorielle(n):
    global appels
    appels += 1
    if n == 0:
        return 1
    return n * factorielle(n - 1)

print("5! =", factorielle(5))
print("appels pour n = 5 :", appels)
```

$5! = 120$ et $A(5) = 6$ appels (n = 5, 4, 3, 2, 1, 0), conformément à $A(n) = n+1$.

::: demonstration Nombre d'appels A(n) = n + 1
**Données.** $A(0) = 1$ et $A(n) = A(n-1) + 1$.

**On cherche.** $A(n)$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** $A(0) = 1 = 0 + 1$.
**Étape 2, hérédité.** Si $A(n-1) = n$, alors $A(n) = n + 1$.

**Conclusion.** $A(n) = n+1$ appels. Analyse d'unités : sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 2 — Puissance naïve contre puissance rapide

**Difficulté : 2/5**

Pour calculer $2^{10}$, on peut multiplier 10 fois par 2 (méthode naïve), ou utiliser $2^{10} = (2^5)^2$ et calculer $2^5$ récursivement (exponentiation rapide). Écrire les deux fonctions en Python avec un compteur de multiplications, et comparer pour $n = 10$. Quelle est la complexité de chaque méthode ?

**Solution**

```python run
def puissance_naive(x, n):
    resultat = 1
    for _ in range(n):
        resultat *= x
    return resultat

def puissance_rapide(x, n, compteur):
    if n == 0:
        return 1
    if n % 2 == 0:
        demi = puissance_rapide(x, n // 2, compteur)
        compteur[0] += 1
        return demi * demi
    compteur[0] += 1
    return x * puissance_rapide(x, n - 1, compteur)

print("2^10 naïve =", puissance_naive(2, 10), "(10 multiplications)")
c = [0]
print("2^10 rapide =", puissance_rapide(2, 10, c), "en", c[0],
      "multiplications")
```

La méthode naïve fait $n$ multiplications (complexité $O(n)$) ; la méthode rapide en fait 5 pour $n = 10$ (complexité $O(\log n)$).

::: demonstration La puissance rapide divise la taille par deux
**Données.** $x^n$ avec $n \geq 1$.

**On cherche.** Le nombre de multiplications de l'exponentiation rapide.

**Raisonnement.** Démonstration directe.
**Étape 1.** Si $n$ est pair, $x^n = (x^{n/2})^2$ : un appel sur $n/2$ plus 1 multiplication. Si $n$ est impair, $x^n = x \times x^{n-1}$ : 1 multiplication, puis $n-1$ pair.
**Étape 2.** La taille est divisée par 2 à chaque niveau pair : il y a au plus $\log_2 n$ niveaux, et au plus 2 multiplications par niveau.

**Conclusion.** $C_{\text{rapide}}(n) \leq 2\log_2 n + 1$ multiplications. Analyse d'unités : sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 3 — Somme récursive des masses de colis

**Difficulté : 3/5**

Les 5 colis d'une palette pèsent 18, 22, 19, 24 et 18 kg. Écrire une fonction récursive `somme(liste)` qui renvoie la somme des éléments (cas de base : liste vide → 0), donner la masse totale, et calculer la profondeur maximale de la pile d'appels.

**Solution**

```python run
def somme(liste):
    if not liste:
        return 0
    return liste[0] + somme(liste[1:])

print("somme([18, 22, 19, 24, 18]) =", somme([18, 22, 19, 24, 18]), "kg")
```

La masse totale vaut $18 + 22 + 19 + 24 + 18 = 101\,\text{kg}$. La profondeur maximale est 6 cadres (5 appels récursifs plus l'appel initial), car chaque appel retire un élément de la liste.

::: demonstration Somme récursive et profondeur
**Données.** Une liste de $n$ nombres.

**On cherche.** La somme et la profondeur de pile.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** La liste vide renvoie 0 : somme vraie, profondeur 1.
**Étape 2, hérédité.** Pour une liste de $n$ éléments, `somme` renvoie le premier plus la somme des $n-1$ restants ; la profondeur augmente de 1 à chaque appel.

**Conclusion.** La somme des $n$ éléments est renvoyée en $n+1$ appels, profondeur $n+1$. Analyse d'unités : la somme est en kg, la profondeur sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 4 — Palindrome récursif

**Difficulté : 3/5**

Un mot est un palindrome s'il se lit pareil dans les deux sens (« radar »). Écrire une fonction récursive `est_palindrome(mot)` qui compare le premier et le dernier caractère, puis s'appelle sur le mot intérieur. Tester avec « radar » et « colis ».

**Solution**

```python run
def est_palindrome(mot):
    if len(mot) <= 1:
        return True
    if mot[0] != mot[-1]:
        return False
    return est_palindrome(mot[1:-1])

print("radar :", est_palindrome("radar"))
print("colis :", est_palindrome("colis"))
```

« radar » renvoie `True` (cas de base atteint au milieu), « colis » renvoie `False` dès la première comparaison (c ≠ s). Le cas de base (mot de 0 ou 1 lettre) garantit l'arrêt.

::: demonstration Arrêt du palindrome récursif
**Données.** Un mot de $n$ lettres.

**On cherche.** Montrer que la récursion termine.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque appel récursif porte sur un mot de $n-2$ lettres.
**Étape 2.** La longueur décroît strictement : on atteint 0 ou 1 en au plus $\lceil n/2 \rceil$ appels, ce qui déclenche le cas de base.

**Conclusion.** La fonction termine toujours, en au plus $\lceil n/2 \rceil + 1$ appels. Analyse d'unités : sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 5 — Tours de Hanoï

**Difficulté : 4/5**

Dans le jeu des tours de Hanoï, on déplace $n$ disques d'un piquet A vers un piquet C. Un piquet B sert d'intermédiaire. On ne pose jamais un grand disque sur un petit.

La fonction récursive `hanoi(n, source, intermediaire, destination)` déplace $n-1$ disques vers l'intermédiaire, déplace le plus gros, puis déplace les $n-1$ vers la destination. Combien de déplacements pour $n = 4$ ? Démontrer la formule $D(n) = 2^n - 1$.

**Solution**

```python run
def hanoi(n, source, intermediaire, destination, deplacements):
    if n == 1:
        deplacements.append((source, destination))
        return
    hanoi(n - 1, source, destination, intermediaire, deplacements)
    deplacements.append((source, destination))
    hanoi(n - 1, intermediaire, source, destination, deplacements)

dep = []
hanoi(4, "A", "B", "C", dep)
print("Hanoi 4 disques :", len(dep), "deplacements")
print("formule 2^4 - 1 =", 2**4 - 1)
print("premiers :", dep[:3])
```

Pour $n = 4$, on obtient 15 déplacements, conformément à $D(4) = 2^4 - 1 = 15$.

::: demonstration Formule des tours de Hanoï
**Données.** $D(1) = 1$ et $D(n) = 2\,D(n-1) + 1$.

**On cherche.** $D(n) = 2^n - 1$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** $D(1) = 1 = 2^1 - 1$.
**Étape 2, hérédité.** Si $D(n-1) = 2^{n-1} - 1$, alors $D(n) = 2(2^{n-1} - 1) + 1 = 2^n - 1$.

**Conclusion.** $D(n) = 2^n - 1$ déplacements ; la complexité est **exponentielle** $O(2^n)$. Analyse d'unités : sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 6 — Mémoïsation de Fibonacci et mémoire de la pile

**Difficulté : 4/5**

La suite de Fibonacci ($F_0 = 0$, $F_1 = 1$, $F_n = F_{n-1} + F_{n-2}$) se programme naïvement en récursivité. Combien d'appels faut-il pour $F_{20}$ ? On ajoute ensuite une **mémoïsation** (dictionnaire `memo` qui mémorise les résultats déjà calculés) : combien de valeurs sont alors calculées ? Enfin, avec des cadres de $256\,\text{o}$, quelle mémoire occupe une pile de profondeur 1000 ?

**Solution**

```python run
appels_naif = 0
def fib_naif(n):
    global appels_naif
    appels_naif += 1
    if n <= 1:
        return n
    return fib_naif(n - 1) + fib_naif(n - 2)

memo = {}
def fib_memo(n):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

print("fib(20) naïf =", fib_naif(20), "en", appels_naif, "appels")
print("fib(20) memo =", fib_memo(20), "avec", len(memo), "valeurs calculées")

profondeur_max = 1000
taille_cadre_o = 256
total_o = (profondeur_max + 1) * taille_cadre_o
print("pile max :", total_o, "o =",
      format(total_o / 1000, ".1f").replace(".", ","), "ko")
```

La version naïve fait 21 891 appels pour $F_{20}$ (on montre que $A(n) = 2F_{n+1} - 1$) ; la version mémoïsée ne calcule que 19 valeurs (de $F_2$ à $F_{20}$), chacune une seule fois. La pile de profondeur 1000 occupe $1001 \times 256\,\text{o} = 256\,256\,\text{o} \approx 256{,}3\,\text{ko}$.

::: demonstration Appels de Fibonacci naïf
**Données.** $A(0) = A(1) = 1$ et $A(n) = A(n-1) + A(n-2) + 1$.

**On cherche.** $A(n)$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1.** On vérifie que $A(n) = 2F_{n+1} - 1$ pour $n = 0$ et $n = 1$ : $2F_1 - 1 = 1$ et $2F_2 - 1 = 1$.
**Étape 2, hérédité.** Si la formule vaut jusqu'au rang $n-1$, alors $A(n) = (2F_n - 1) + (2F_{n-1} - 1) + 1 = 2(F_n + F_{n-1}) - 1 = 2F_{n+1} - 1$.

**Conclusion.** $A(20) = 2F_{21} - 1 = 2 \times 10946 - 1 = 21\,891$ appels. Analyse d'unités : sans unité pour $A$, octets pour la mémoire.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

## Exercice 7 — Bilan récursif de la cellule de palettisation (exercice pivot : automatisme)

**Difficulté : 5/5**

La cellule de palettisation comprend un convoyeur de $48\,\text{W}$, un robot à ventouses et un automate M221 qui exporte chaque soir l'arborescence de production. Le poste de l'opérateur importe le paquet `palettisation` (6 modules). On veut un bilan récursif complet.

![La cellule de palettisation : 1. le convoyeur de 48 W amène les colis c101, c102, c104. 2. le robot à ventouses les dépose sur la palette (6 colis au total). 3. l'automate M221 enregistre l'arborescence de production (6 colis, 3 défauts) ; le panneau de droite donne le bilan : 6 colis en 6 appels, paquet de 31 864 o = 31,9 ko, énergie sur 1 h = 48 W × 3600 s = 172 800 J = 172,8 kJ](img/01-pivot-cellule.svg)

1. Écrire la fonction récursive qui compte les colis et les défauts de l'arborescence exportée par l'automate M221, et donner le nombre d'appels.
2. Calculer la taille du paquet `palettisation` en octets puis en kilooctets.
3. Convertir $1\,\text{h}$ en secondes, calculer l'énergie consommée par le convoyeur de $48\,\text{W}$ en une heure, et vérifier l'homogénéité du calcul.

**Rappel.** En [1re](../informatique-premiere/04-structures-donnees-piles-files-arbres.md), la pile est la structure dernier entré, premier sorti (LIFO) : chaque appel récursif y empile un cadre jusqu'au cas de base. En [2de](../informatique-seconde/01-python-bases-types-conditions-boucles-fonctions.md), une fonction Python se déclare avec `def` et s'appelle par son nom.

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

arbo = {
    "2026-12-02": {
        "palette_2": {"colis": ["c101", "c102", "c104"], "defauts": ["d2"]},
        "palette_3": {"colis": ["c105"], "defauts": ["d4", "d5"]},
    },
    "2026-12-03": {
        "palette_4": {"colis": ["c201", "c202"], "defauts": []},
    },
}

appels = 0

def compter(dossier, cle):
    global appels
    appels += 1
    total = 0
    for nom, contenu in dossier.items():
        if nom == cle and isinstance(contenu, list):
            total += len(contenu)
        elif isinstance(contenu, dict):
            total += compter(contenu, cle)
    return total

nb_colis = compter(arbo, "colis")
print("colis :", nb_colis, "en", appels, "appels")
nb_defauts = compter(arbo, "defauts")
print("défauts :", nb_defauts, "; appels en tout :", appels)

tailles_o = [120, 4096, 8192, 16384, 2048, 1024]
total_o = sum(tailles_o)
print("paquet :", total_o, "o =", fr(total_o / 1000, 1), "ko")

print("convoyeur : 48 W x 3600 s =", fr(48.0 * 3600.0, 0), "J =",
      fr(48.0 * 3600.0 / 1000, 1), "kJ")
```

1. La fonction compte 6 colis en 6 appels : 1 pour la racine, 2 pour les dates et 3 pour les palettes. Compter les 3 défauts demande 6 appels de plus, soit 12 en tout. L'exemple travaillé en demandait 7, car son dictionnaire a un niveau `production` de plus. Vérification : $3 + 1 + 2 = 6$ colis ✓ et $1 + 2 + 0 = 3$ défauts ✓.
2. $T_{\text{paquet}} = 31\,864\,\text{o} = 31{,}9\,\text{ko}$ (car $1\,\text{ko} = 1000\,\text{o}$) ✓.
3. $1\,\text{h} = 3600\,\text{s}$ ; $E = 48\,\text{W} \times 3600\,\text{s} = 172\,800\,\text{J} = 172{,}8\,\text{kJ}$. Homogénéité : $\text{W} \times \text{s} = \text{J}$ ✓, et $172\,800\,\text{J} / 3600\,\text{s} = 48\,\text{W}$ ✓.

::: demonstration Bilan récursif de la cellule
**Données.** L'arborescence de l'automate M221, le paquet de 6 modules, le convoyeur de $48\,\text{W}$.

**On cherche.** Le nombre de colis, la taille du paquet, l'énergie horaire.

**Raisonnement.** Démonstration directe.
**Étape 1.** La récursion parcourt chaque dictionnaire : les clés `colis` et `defauts` comptent leurs listes, les autres clés provoquent un appel récursif.
**Étape 2.** La somme des tailles vaut $31\,864\,\text{o}$ ; la conversion binaire donne $31{,}9\,\text{ko}$.
**Étape 3.** $1\,\text{h} = 3600\,\text{s}$ ; $E = P \times t = 172\,800\,\text{J}$, homogène en $\text{W}\cdot\text{s} = \text{J}$.

**Conclusion.** Bilan : 6 colis, 3 défauts, 12 appels, paquet de $31{,}9\,\text{ko}$, énergie $172{,}8\,\text{kJ}$ par heure. Analyse d'unités : J pour l'énergie, o pour les tailles, sans unité pour les comptages.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf)
:::

**Compter une arborescence par récursivité, mesurer son paquet en octets et convertir l'énergie du convoyeur en SI : voilà le tableau de bord de la cellule de palettisation.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les deux parties d'une fonction récursive ?
2. Combien d'appels fait `factorielle(5)` ?
3. Que se passe-t-il si le cas de base manque ?
4. À quoi sert la mémoïsation ?
5. Quelle différence entre un module et un paquet ?

**Solution**

1. Le cas de base et l'appel récursif sur un problème plus petit. À revoir : [Une fonction qui s'appelle elle-même : la récursivité](#une-fonction-qui-s-appelle-elle-meme-la-recursivite).
2. $5 + 1 = 6$. À revoir : [Exercice 1 — Factorielle récursive](#exercice-1-factorielle-recursive).
3. La pile d'appels se remplit et Python lève `RecursionError`. À revoir : [Pièges classiques](#pieges-classiques).
4. À garder les résultats déjà calculés, pour les réutiliser. À revoir : [Exercice 6 — Mémoïsation de Fibonacci et mémoire de la pile](#exercice-6-memoisation-de-fibonacci-et-memoire-de-la-pile).
5. Un module est un fichier de fonctions. Un paquet regroupe plusieurs modules. À revoir : [Modularité, paquets et bibliothèques : réutiliser au lieu de réécrire](#modularite-paquets-et-bibliotheques-reutiliser-au-lieu-de-reecrire).

## L'essentiel

- Une fonction **récursive** comporte un cas de base et un appel récursif sur un problème plus petit :
  - $\boldsymbol{n! = n \times (n-1)! \text{ pour } n \geq 1,\quad 0! = 1}$
- Chaque appel empile un cadre sur la **pile d'appels** (LIFO) :
  - $\boldsymbol{A(n) = n + 1}$ appels et $\boldsymbol{M(n) = (n+1)\,t_{\text{cadre}}}$ de mémoire
- La **mémoïsation** évite de recalculer : $F_{20}$ passe de 21 891 à 19 calculs.
- Un **paquet** se mesure comme la somme de ses modules :
  - $\boldsymbol{T_{\text{paquet}} = \sum_{i=1}^{m} T_i}$ en octets, avec $1\,\text{ko} = 1000\,\text{o}$
- Image mentale : une pile d'assiettes (les cadres d'appel), la dernière posée est la première retirée.
- En atelier GMP : compter les colis d'une arborescence exportée par l'automate M221, mesurer le paquet `palettisation`, convertir l'énergie du convoyeur ($48\,\text{W} \times 3600\,\text{s} = 172{,}8\,\text{kJ}$).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Résoudre un problème qui se décompose | fonction récursive : cas de base + appel | Ce que la notion représente |
| Compter les appels récursifs | $A(n) = n+1$ | Les formules, exercice 1 |
| Évaluer la mémoire de la pile | $M(n) = (n+1)\,t_{\text{cadre}}$ | Les formules, exercice 6 |
| Gagner du temps sur $x^n$ | exponentiation rapide, $O(\log n)$ | Exercice 2 |
| Mesurer un paquet | $T_{\text{paquet}} = \sum T_i$ en o, diviser par 1 000 pour des ko | Exemple travaillé, exercice 7 |
| Convertir une énergie | $E = P \times t$ en W × s = J | Le regard du Système international |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : récursivité, modularité et mise au point des programmes.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Recursion », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf) : récursivité, tours de Hanoï et calcul rapide des puissances.
- [Fondation Python, *Le tutoriel Python*, « Modules », en français](https://docs.python.org/fr/3/tutorial/modules.html) : modules et paquets en Python.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : kilooctets et kibioctets.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — récursivité en Python, terminale NSI](https://www.youtube.com/results?search_query=recursivite+python+NSI+terminale)
- [YouTube — pile d'appels et RecursionError en Python](https://www.youtube.com/results?search_query=pile+appels+recursion+error+python+cours)
- [YouTube — modules, paquets et bibliothèques Python](https://www.youtube.com/results?search_query=modules+paquets+pip+python+cours+terminale)
