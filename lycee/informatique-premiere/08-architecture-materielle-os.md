---
id: Timmy-INF-1RE-AMAT-001
titre: Architecture matérielle, processeur, mémoire et système d'exploitation
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, architecture, von Neumann, processeur, mémoire, OS, processus, ordonnancement]
ordre: 8
resume: Un ordinateur suit le modèle de von Neumann : un processeur (unité centrale de traitement, CPU) échange avec la mémoire et les entrées-sorties via des bus. Le système d'exploitation (OS) gère les processus, la mémoire et les périphériques : l'automate M221 de la cellule de palettisation est un petit calculateur embarqué de ce type.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [binaire, hexadécimal, encodage en 2de](../informatique-seconde/03-binaire-hexadecimal-encodage-caracteres.md) · [objets connectés en 2de](../informatique-seconde/09-ihm-web-objets-connectes-donnees-personnelles.md) · [graphes et plus courts chemins](07-graphes-parcours-dijkstra.md) · **Sert à** : [réseaux, routage, protocoles](09-reseaux-routage-protocoles.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation », et puissances de 2 : boucles, fonctions, listes en Python

> **Au-delà du programme** · l'architecture de von Neumann et le rôle du système d'exploitation sont au programme de numérique et sciences informatiques (NSI) de première. Les processus et l'ordonnancement sont au programme de NSI de terminale. La pagination va plus loin.

**À la fin de ce cours, vous saurez :**

- nommer les parties d'un ordinateur (exercice 1) ;
- calculer une taille de mémoire (exercices 2 et 5) ;
- suivre un petit programme machine (exercice 3) ;
- simuler le partage du processeur (exercices 4 et 7) ;
- distinguer langage compilé et langage interprété (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le modèle de von Neumann

Presque tous les ordinateurs — du PC de supervision au microcontrôleur de l'**automate M221** — suivent le modèle de **von Neumann** (1945). Un **processeur** (unité centrale de traitement, « central processing unit » ou CPU) exécute un programme stocké en **mémoire**. Il échange avec les **entrées-sorties** (capteurs, écran, réseau) via des **bus** (fils qui transportent adresses, données et commandes) :

![Le modèle de von Neumann : le processeur (CPU avec UAL et registres) au centre, la mémoire (RAM) et les entrées-sorties reliées par trois bus — adresses (32 fils → 4 Gio adressables), données (64 bits = 8 o), commandes](img/08-vonneumann.svg)

Le processeur contient l'**UAL** (unité arithmétique et logique) qui calcule, et des **registres** (petites mémoires très rapides) comme le **compteur ordinal** (CO). Celui-ci donne l'adresse de la prochaine instruction. La mémoire vive (RAM, « random access memory ») contient le programme et les données ; elle est **volatile** (elle s'efface hors tension).

::: facile
Un ordinateur a 3 grandes parties.

Le processeur calcule.

La mémoire garde le programme et les données.

Les entrées-sorties relient le monde (capteurs, écran).

Tout passe par des bus, des fils communs.
:::

## La mémoire : une hiérarchie de vitesses

Plus la mémoire est rapide, plus elle est chère et petite. D'où une **pyramide** : registres (dans le CPU), cache L1/L2, RAM, disque SSD :

![La pyramide mémoire : registres (quelques octets, ~1 ns), cache L1/L2 (quelques Mo, ~10 ns), RAM (quelques Go, ~100 ns), SSD (centaines de Go, ~0,1 ms) ; plus on monte, plus c'est rapide et petit](img/08-memoire.svg)

Les tailles se comptent en **octets**. Le préfixe k vaut 1 000 : $1\,\text{ko} = 10^3\,\text{o}$. Pour la mémoire, on utilise aussi les préfixes binaires : $1\,\text{Kio} = 2^{10}\,\text{o} = 1\,024\,\text{o}$. Windows écrit « Ko » pour 1 024 octets, d'où les confusions (voir [chapitre 3 de 2de](../informatique-seconde/03-binaire-hexadecimal-encodage-caracteres.md)).

::: facile
Une mémoire rapide coûte cher.
Elle est donc petite.
Les registres sont les plus rapides.
Le disque est lent, mais il garde tout.
:::

## Le système d'exploitation (OS)

L'**OS** (« operating system » : Windows, Linux, Android…) est le logiciel qui fait le lien entre le matériel et les programmes. Il gère les **processus** (programmes en cours d'exécution), la mémoire, les fichiers, les périphériques et les droits des utilisateurs. Sans OS, chaque programme devrait parler directement au matériel.

Un **processus** passe par des états : **prêt** (attend le CPU), **élu** (en cours d'exécution), **bloqué** (attend une entrée-sortie, ex. un capteur). L'**ordonnancement** (scheduling) décide quel processus élu le CPU à chaque instant — par exemple le **tourniquet** (round-robin) : chaque processus a un quantum de temps (ex. 10 ms). Puis passe à la fin de la file.

::: facile
Le système d'exploitation dirige l'ordinateur.
Il lance les programmes.
Il partage le processeur entre eux.
Chacun travaille un court instant, puis laisse la place.
:::

> **À retenir** : von Neumann = processeur + mémoire + entrées-sorties reliés par des bus ; la mémoire est une pyramide (registres → cache → RAM → SSD). L'OS gère les processus (prêt/élu/bloqué) et partage le CPU par ordonnancement.

# Les formules

## Adressage et capacité mémoire

Une mémoire de $n$ bits d'adresse peut adresser $2^n$ octets. Une RAM de 16 Gio (préfixe binaire) contient :

$$16\,\text{Gio} = 16 \times 2^{30}\,\text{o} = 17\,179\,869\,184\,\text{o} \approx 1{,}72 \times 10^{10}\,\text{o}$$

et une adresse sur 32 bits donne $2^{32}\,\text{o} = 4\,\text{Gio}$ adressables :

$$2^{32}\,\text{o} = 4\,294\,967\,296\,\text{o} = 4\,\text{Gio}$$

**Ce que cela représente.**

- **Données.** Bus d'adresses de 32 bits ; RAM de 16 Gio ; disque SSD de 500 Go (SI, $10^9$).
- **Méthode.** $2^{32} = 4\,\text{Gio}$ : le bus 32 bits ne peut adresser que 4 Gio, même si la RAM fait 16 Gio (il faudrait 34 bits : $2^{34} = 16\,\text{Gio}$).
- **Résultat.** 16 Gio = 17 179 869 184 o ; 500 Go (SI) = $5 \times 10^{11}$ o = 500 000 000 000 o ; en binaire 500 Go ≈ 465,7 Gio.
- **Interprétation.** Attention aux préfixes : Gio et Go diffèrent de 7 % — toujours préciser.

::: demonstration Capacité adressable
**Données.** Un bus de $n$ bits d'adresse.

**On cherche.** La capacité adressable en octets.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque fil d'adresse vaut 0 ou 1 : il y a $2^n$ combinaisons d'adresses.
**Étape 2.** Chaque adresse désigne un octet (mémoire adressée par octet).

**Conclusion.** Capacité $= 2^n\,\text{o}$. Analyse d'unités : $2^n$ (sans unité) × 1 o = o ✓. Pour $n = 32$ : $2^{32}\,\text{o} = 4\,\text{Gio}$.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « Paging », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)
:::

## Le cycle du processeur et les registres

Le processeur exécute chaque instruction en trois temps (**cycle fetch-decode-execute**) : 1. lire l'instruction à l'adresse du CO ; 2. la décoder ; 3. l'exécuter (calcul UAL, lecture/écriture mémoire) et incrémenter le CO. En **assembleur**, un programme simple (somme de deux nombres) s'écrit :

```text
LOAD  A, 10      ; registre A <- mémoire[10]
ADD   A, 11      ; A <- A + mémoire[11]
STORE 12, A      ; mémoire[12] <- A
```

## Les processus et l'ordonnancement

Un programme est un fichier **passif** ; un **processus** est ce programme **en cours d'exécution** (avec son état, sa mémoire, ses registres). États : prêt → élu → bloqué → prêt… Le tourniquet attribue un quantum $q$ (en ms) à chaque processus de la file :

$$\text{temps de réponse} \leq (n-1)\,q + t_{\text{processus}}$$

(où $n$ = nombre de processus prêts, $t_{\text{processus}}$ = durée du processus, supposée au plus égale à un quantum).

![Les états d'un processus : prêt, élu (dans le CPU), bloqué (attend une E/S) ; le tourniquet fait tourner la file des processus prêts avec un quantum de 10 ms](img/08-processus.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| CPU / UAL | processeur / unité arithmétique et logique | microcontrôleur de l'automate M221 |
| CO (PC) | compteur ordinal, adresse de l'instruction | — |
| RAM | mémoire vive, volatile | 16 Gio sur le PC de supervision |
| $2^n$ o | capacité adressable sur $n$ bits | $2^{32}$ o = 4 Gio |
| processus | programme en cours d'exécution | tâche « régulation ventouse » |
| quantum $q$ | tranche de temps du tourniquet | 10 ms |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, l'octet ($\text{o}$) n'est pas une unité SI mais l'unité usuelle de la mémoire ($1\,\text{o} = 8\,\text{bit}$). Le temps se mesure en secondes ($\text{s}$) — convertir les ms — et la fréquence d'horloge en hertz, unité dérivée du SI : $1\,\text{Hz} = 1\,\text{s}^{-1}$.

**Le quantum de l'automate M221, converti en secondes.** Le tourniquet de l'ordonnanceur de l'automate M221 attribue un quantum de $q = 10\,\text{ms}$ à chaque processus. On convertit en secondes **avant** de borner le temps de réponse :

$$q = 10\,\text{ms} = 10 \times 10^{-3}\,\text{s} = 0{,}010\,\text{s}$$

$$\text{temps de réponse} \leq (n-1)\,q + t_{\text{processus}} = 3 \times 0{,}010\,\text{s} + t = 0{,}030\,\text{s} + t \;✓$$

pour $n = 4$ processus prêts. Vérification : $3 \times 10\,\text{ms} = 30\,\text{ms} = 0{,}030\,\text{s}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| capacité $= 2^n\,\text{o}$ | octet (o), $1\,\text{o} = 8\,\text{bit}$ | $2^n$ combinaisons × 1 o = o ✓ |
| $16\,\text{Gio} = 16 \times 2^{30}\,\text{o} = 17\,179\,869\,184\,\text{o}$ | o (préfixe binaire) | $16 \times 1\,073\,741\,824 = 17\,179\,869\,184$ ✓ |
| $2^{32}\,\text{o} = 4\,\text{Gio}$ ; 500 Go (SI) $= 5 \times 10^{11}\,\text{o}$ | o (préfixes : Gio binaire, Go SI $= 10^9$) | $2^{32} = 4\,294\,967\,296$ ; $10^9 \times 500 = 5 \times 10^{11}$ ✓ |
| temps de réponse $\leq (n-1)\,q + t_{\text{processus}}$ | $q$, $t$ en s (SI) | s + s = s : 10 ms → 0,010 s avant le calcul ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $3\,\text{s} + 10\,\text{ms}$ n'a pas de sens sans conversion. Une donnée qui arrive dans une autre unité (ms, Gio, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : binaire,<br/>octets, tailles"] --> B["1re : architecture<br/>von Neumann (ch. 8)"]
    B --> C["mémoire : registres,<br/>cache, RAM, SSD (ch. 8)"]
    C --> D["OS : processus,<br/>ordonnancement (ch. 8)"]
    D --> E["Réseaux : TCP/IP,<br/>routage (ch. 9)"]
```

[En 2de](../informatique-seconde/03-binaire-hexadecimal-encodage-caracteres.md), nous avons codé les données en binaire et compté les tailles en octets. Ce chapitre donne la **machine** qui lit ces octets : processeur, mémoire, bus, et le logiciel système (OS) qui partage la machine entre plusieurs programmes. L'automate M221 de la cellule de palettisation est un calculateur embarqué de cette architecture. [Le chapitre 9](09-reseaux-routage-protocoles.md) montrera comment ces machines communiquent en réseau.

# Exemple travaillé

**L'automate M221 pilote la cellule de palettisation avec trois tâches : lire le capteur de pression (10 ms), réguler la ventouse (20 ms), rafraîchir l'IHM (50 ms).** On suppose qu'il les exécute en tourniquet, avec un quantum de 10 ms.

C'est un modèle : un automate réel travaille plutôt par cycles, et répète sans arrêt lire les entrées, calculer, écrire les sorties.

**Étape 1, le schéma de l'architecture.** M221 = microcontrôleur (CPU + RAM + entrées TOR + liaison réseau) relié aux capteurs (pression en Pa, vitesse en m/s) et aux actionneurs (ventouses, moteur du convoyeur), plus l'IHM sur le réseau.

**Étape 2, simuler l'ordonnancement en Python.** Trois processus, quantum 10 ms, durées d'exécution 10, 20, 50 ms :

```python run
from collections import deque

def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

taches = deque([
    ("pression", 10),
    ("ventouse", 20),
    ("IHM", 50),
])
quantum = 10
temps = 0
ordre = []
while taches:
    nom, reste = taches.popleft()
    execute = min(quantum, reste)
    ordre.append((nom, temps, execute))
    temps += execute
    reste -= execute
    if reste > 0:
        taches.append((nom, reste))
for nom, t0, dur in ordre:
    print("t =", fr(t0, 0), "ms :", nom, "pendant", fr(dur, 0), "ms")
print("fin à t =", fr(temps, 0),
      "ms ; toutes les tâches sont faites en un cycle de", fr(temps, 0), "ms")
```

**Étape 3, lire le résultat.** Le tourniquet exécute la pression de 0 à 10 ms : elle est finie. Puis la ventouse de 10 à 20 ms, l'IHM de 20 à 30 ms, et la ventouse de 30 à 40 ms : elle est finie. L'IHM garde ensuite le processeur jusqu'à 80 ms. Total : $10 + 20 + 50 = 80$ ms.

![Schéma de la cellule : l'automate M221 (microcontrôleur) relié au capteur de pression (Pa), au capteur de vitesse (m/s), aux ventouses et au moteur du convoyeur, et à l'IHM par le réseau ; ordonnancement : pression de 0 à 10 ms, ventouse de 10 à 20 ms puis de 30 à 40 ms, IHM le reste du temps, jusqu'à 80 ms](img/08-exemple-m221.svg)

**Sur le schéma.**

- **Lecture.** La tâche pression (10 ms) occupe le CPU de t=0 à t=10 ms ✓ ; la ventouse (20 ms) est coupée en deux tranches de 10 ms (quantum) ✓.
- **Vérification.** Somme des durées = 10 + 20 + 50 = 80 ms = temps total ✓.
- **Interprétation.** Le tourniquet garantit qu'aucune tâche n'attend plus de $(n-1) q$ avant son tour. Ici la pression finit à 10 ms, et la ventouse à 40 ms car elle a besoin de deux tours.

**Étape 4, interpréter pour l'atelier.** La boucle de régulation de la pression de ventouse doit répondre vite. Avec un quantum de 10 ms, le pire temps de réponse est de 30 ms. C'est acceptable pour une ventouse (réponse en 0,030 s), mais pas pour un arrêt d'urgence.

La sécurité des personnes passe par des composants dédiés, indépendants de ce programme.

# Pièges classiques

> **Piège classique** : confondre programme et processus. Le programme (fichier `.py`, `.exe`) est passif, stocké sur le disque ; le processus est son instance en mémoire vive, avec ses registres et son état. Lancer deux fois le même programme = deux processus distincts. **Détection** : « programme » = fichier, « processus » = exécution en cours (visible dans le gestionnaire des tâches).

> **Piège n°2** : confondre RAM et stockage. La RAM est volatile et rapide (accès ~100 ns) ; le SSD est persistant mais lent (~0,1 ms). Un programme « ouvert » est dans la RAM ; « enregistré » est sur le SSD. **Détection** : éteindre la machine efface la RAM, pas le SSD.

> **Piège n°3** : croire qu'un cœur de CPU exécute plusieurs processus en même temps. Un cœur exécute **un** processus à la fois ; c'est l'ordonnancement rapide (quantum de quelques ms) qui crée l'illusion du parallélisme. Le vrai parallélisme demande plusieurs cœurs. **Détection** : la somme des temps CPU ne dépasse pas le temps réel × nombre de cœurs.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le schéma de von Neumann

**Difficulté : 1/5**

Nommer les quatre blocs du modèle de von Neumann et les trois bus. Que transporte chaque bus ?

**Solution**

Blocs : unité arithmétique et logique, unité de commande (toutes deux dans le processeur), mémoire, entrées-sorties (clavier, écran, capteurs, réseau). Bus : **données** (les valeurs), **adresses** (où lire/écrire), **commandes** (lire ou écrire, interruption…).

```python run
blocs = ["processeur (CPU + UAL + registres)", "mémoire (RAM)",
         "entrées-sorties"]
bus = {"données": "les valeurs échangées",
       "adresses": "où lire/écrire en mémoire",
       "commandes": "l'ordre (lecture, écriture, interruption)"}
print("blocs :", blocs)
for b, role in bus.items():
    print("bus de", b, ":", role)
```

::: demonstration
**Données.** Le modèle de von Neumann.

**On cherche.** Pourquoi un bus d'adresses séparé du bus de données.

**Raisonnement.** Démonstration directe : le processeur doit dire **où** avant de dire **quoi** ; séparer les deux bus permet de les utiliser en parallèle et d'adresser $2^n$ octets avec $n$ fils d'adresse.

**Conclusion.** Trois bus : adresses ($2^n$ o adressables), données (souvent 64 bits = 8 o), commandes. Analyse d'unités : o pour les données, sans unité pour les adresses.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
:::

## Exercice 2 — Adressage et tailles mémoire

**Difficulté : 2/5**

1. Un bus de 32 bits d'adresse : combien d'octets adressables ? Exprimer en Gio.
2. Une RAM de 16 Gio : combien d'octets exactement ?
3. Un SSD annoncé « 500 Go » (préfixe SI) : combien d'octets, et combien de Gio environ ?

**Solution**

1. $2^{32}\,\text{o} = 4\,294\,967\,296\,\text{o} = 4\,\text{Gio}$. 2. $16 \times 2^{30} = 17\,179\,869\,184\,\text{o}$. 3. $500 \times 10^9 = 5\times 10^{11}\,\text{o}$ ; en Gio : $5\times 10^{11} / 2^{30} \approx 465{,}7\,\text{Gio}$.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

print("32 bits →", 2**32, "o =", fr(2**32 / 2**30, 0), "Gio")
print("16 Gio =", 16 * 2**30, "o")
print("500 Go (SI) =", 500 * 10**9, "o =", fr(500 * 10**9 / 2**30, 1), "Gio")
```

::: demonstration
**Données.** Bus de $n$ bits d'adresse ; préfixes binaire (ko = 1024 o) et SI (ko = 1000 o).

**On cherche.** Les conversions.

**Raisonnement.** Démonstration directe : capacité $= 2^n$ o ; conversion Gio = o / $2^{30}$, Go (SI) = o / $10^9$.

**Conclusion.** $2^{32}$ o = 4 Gio ; 16 Gio = 17 179 869 184 o ; 500 Go = 465,7 Gio. Analyse d'unités : o ✓ (1 o = 8 bits).

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « Paging », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)
:::

## Exercice 3 — Exécuter un programme assembleur

**Difficulté : 3/5**

Mémoire : [10] = 7, [11] = 5, [12] = 0. Registres : A = 0, CO = 0. Exécuter :

```text
0: LOAD  A, 10
1: ADD   A, 11
2: STORE 12, A
3: HALT
```

Donner A et mémoire[12] à la fin, et le rôle du CO.

**Solution**

LOAD : A = mémoire[10] = 7. ADD : A = 7 + mémoire[11] = 12. STORE : mémoire[12] = 12. HALT : arrêt. Le CO (compteur ordinal) vaut 0, 1, 2, 3 au fil des instructions : il donne l'adresse de l'instruction courante.

```python run
memoire = {10: 7, 11: 5, 12: 0}
A = 0
CO = 0
programme = [("LOAD", "A", 10), ("ADD", "A", 11), ("STORE", 12, "A"),
             ("HALT", None, None)]
for instruction in programme:
    op, dest, src = instruction
    if op == "LOAD":
        A = memoire[src]
    elif op == "ADD":
        A = A + memoire[src]
    elif op == "STORE":
        memoire[dest] = A
    print("CO =", CO, op, "→ A =", A, "; memoire[12] =", memoire[12])
    CO += 1
    if op == "HALT":
        break
print("résultat : mémoire[12] =", memoire[12], "= 7 + 5")
```

::: demonstration
**Données.** Mémoire, registres, programme en assembleur.

**On cherche.** L'état final.

**Raisonnement.** Démonstration directe : le cycle fetch-decode-execute lit l'instruction à l'adresse du CO, la décode, l'exécute, incrémente le CO.

**Conclusion.** mémoire[12] = 12 ; le CO a parcouru 0 → 3. Analyse d'unités : sans unité (entiers).

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
:::

## Exercice 4 — États d'un processus et tourniquet

**Difficulté : 3/5**

Trois processus P1 (durée 30 ms), P2 (10 ms), P3 (20 ms) sont prêts à t = 0. Quantum q = 10 ms. Simuler le tourniquet : dans quel ordre et à quels instants chaque processus termine-t-il ?

**Solution**

Tourniquet : t=0-10 P1 (reste 20), t=10-20 P2 (termine à t=20), t=20-30 P3 (reste 10). Puis t=30-40 P1 (reste 10), t=40-50 P3 (termine à t=50), t=50-60 P1 (termine à t=60). Fin à t = 60 ms.

```python run
from collections import deque

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

file = deque([("P1", 30), ("P2", 10), ("P3", 20)])
q = 10
t = 0
while file:
    nom, reste = file.popleft()
    dur = min(q, reste)
    print("t =", fr(t, 0), "->", nom, "execute", fr(dur, 0), "ms (reste",
          reste - dur, ")")
    t += dur
    reste -= dur
    if reste > 0:
        file.append((nom, reste))
    else:
        print("   ", nom, "termine à t =", fr(t, 0), "ms")
print("fin à t =", fr(t, 0), "ms")
```

::: demonstration
**Données.** $n$ processus prêts, quantum $q$.

**On cherche.** Le temps de fin du dernier processus.

**Raisonnement.** Démonstration directe : le tourniquet exécute chaque processus prêt par tranches de $q$ ; la somme des durées est conservée.

**Conclusion.** Temps total = somme des durées = 60 ms ; temps de réponse de P1 (le premier) = 10 ms. Analyse d'unités : ms = 10⁻³ s ✓.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
:::

## Exercice 5 — Mémoire virtuelle et pagination

**Difficulté : 4/5**

Un OS adresse 4 Gio d'espace virtuel par processus, avec des pages de 4 Kio. 1. Combien de pages ? 2. Si chaque page fait 4 o dans la table des pages, quelle taille fait cette table ? 3. Pourquoi la mémoire virtuelle permet-elle d'exécuter un programme plus grand que la RAM ?

**Solution**

1. $2^{32}\,\text{o} / 2^{12}\,\text{o} = 2^{20} = 1\,048\,576$ pages. 2. Table : $2^{20} \times 4\,\text{o} = 4\,\text{Mio}$. 3. Seules les pages utiles sont chargées en RAM (pagination à la demande) : le disque fait office de « RAM lente » (swap).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

espace = 2**32
page = 4 * 2**10
nb_pages = espace // page
print("4 Gio / 4 Kio =", nb_pages, "pages = 2^20 =", fr(2**20, 0))
print("table des pages :", nb_pages * 4, "o =", fr(nb_pages * 4 / 2**20, 0),
      "Mio")
```

::: demonstration
**Données.** Espace virtuel $2^{32}$ o, pages de $2^{12}$ o.

**On cherche.** Le nombre de pages.

**Raisonnement.** Démonstration directe : l'adresse virtuelle se coupe en numéro de page (bits de poids fort) et déplacement dans la page (bits de poids faible).
**Étape 1.** 32 bits d'adresse = 20 bits de numéro de page + 12 bits de déplacement.
**Étape 2.** Nombre de pages = $2^{20}$.

**Conclusion.** $2^{20}$ pages de 4 Kio ; table des pages de 4 Mio. Analyse d'unités : o ✓.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « Paging », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf)
:::

## Exercice 6 — Compilé contre interprété

**Difficulté : 4/5**

1. Citer la chaîne de compilation d'un programme C (source → … → exécutable). 2. Pourquoi Python est-il « interprété » ? 3. Comparer temps de développement et temps d'exécution. 4. Lequel choisir pour l'automate M221 (temps réel) ?

**Solution**

1. Chaîne : source `.c` → préprocesseur → compilateur (produit `.s`) → assembleur (produit `.o`) → éditeur de liens → exécutable. 2. Python : le code source est traduit en instructions intermédiaires (bytecode), que l'interpréteur exécute une par une ; aucun exécutable natif n'est produit. 3. Interprété : développement plus rapide (pas de compilation), exécution plus lente (traduction à chaque exécution) ; compilé : l'inverse. 4. Pour le temps réel de l'automate M221 : un langage compilé (C) ou un automate programmé en langage à contacts (ladder) avec des tâches à période fixe. L'interprété pur est à éviter pour les boucles de régulation rapides.

```python run
etapes = ["source .c", "préprocesseur", "compilateur → .s", "assembleur → .o",
          "éditeur de liens → exécutable"]
print("chaîne de compilation C :", " → ".join(etapes))
print("Python : bytecode exécuté par l'interpréteur, pas d'exécutable natif")
```

::: demonstration
**Données.** Deux familles de langages.

**On cherche.** Le compromis développement / exécution.

**Raisonnement.** Démonstration directe : la compilation traduit une fois pour toutes en langage machine (rapide à l'exécution) ; l'interprétation traduit à chaque exécution (lent, mais souple).

**Conclusion.** Compilé = rapide à l'exécution, lent à développer ; interprété = inverse. Analyse d'unités : sans unité.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
:::

## Exercice 7 — Ordonnancement de l'automate M221 de la cellule (exercice pivot : OS)

**Difficulté : 5/5**

L'automate M221 de la cellule de palettisation exécute trois tâches périodiques :

- **T1**, lecture du capteur de pression : période 10 ms, durée 4 ms ;
- **T2**, régulation de la ventouse : période 20 ms, durée 12 ms ;
- **T3**, rafraîchissement de l'IHM : période 50 ms, durée 30 ms.

Quantum du tourniquet : q = 10 ms.

![L'automate M221 et la cellule : 1. M221 (CPU + RAM + entrées TOR + Ethernet) relié au capteur de pression (Pa), au capteur de vitesse (m/s), aux ventouses et au moteur du convoyeur, et à l'IHM. 2. Le diagramme de Gantt du tourniquet : T1 finit à 4 ms, T2 à 26 ms, T3 à 46 ms](img/08-pivot-m221.svg)

1. Simuler le tourniquet pour une seule exécution de chaque tâche : donner le diagramme de Gantt.
2. Combien T1 (capteur de pression) attend-elle au plus avant son tour ? Quand T2 se termine-t-elle ?
3. Les périodes peuvent-elles être respectées ? Calculer la charge du processeur.

**Rappel.** [Le chapitre 7](07-graphes-parcours-dijkstra.md) a modélisé le réseau de la cellule (M221 ↔ capteurs ↔ IHM) ; ici on s'intéresse au **calculateur** M221 lui-même et à son ordonnancement. En 2de, [le chapitre 9](../informatique-seconde/09-ihm-web-objets-connectes-donnees-personnelles.md) présentait les objets connectés de la cellule.

**Solution**

1. Les trois tâches sont prêtes à t = 0 et on les exécute une fois chacune, dans l'ordre T1, T2, T3 :
   - de 0 à 4 ms : T1, qui se termine ;
   - de 4 à 14 ms : T2, il lui reste 2 ms ;
   - de 14 à 24 ms : T3, il lui reste 20 ms ;
   - de 24 à 26 ms : T2, qui se termine ;
   - de 26 à 46 ms : T3, qui se termine.
2. T1 attend au plus 2 quanta avant son tour, soit 20 ms. Elle répond donc en 24 ms au plus. T2 se termine ici à 26 ms.
3. Non. T1 devrait repartir à 10 ms, alors que T2 occupe le processeur. Le problème est plus profond : la charge vaut $\frac{4}{10} + \frac{12}{20} + \frac{30}{50} = 1{,}6$. Il faudrait 160 % du processeur. Aucun ordre ne peut convenir : il faut des tâches plus courtes, ou des périodes plus longues.

```python run
from collections import deque

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# tâches : nom, période, durée
taches = [("T1 pression", 10, 4), ("T2 ventouse", 20, 12), ("T3 IHM", 50, 30)]
# une exécution de chaque tâche
file = deque([(nom, duree, 0) for nom, periode, duree in taches])
q = 10
t = 0
gantt = []
while t < 60:
    if not file:
        break
    nom, reste, _ = file.popleft()
    tranche = min(q, reste)
    gantt.append((t, nom, tranche))
    t += tranche
    reste -= tranche
    if reste > 0:
        file.append((nom, reste, 0))
for t0, nom, dur in gantt:
    print("t =", fr(t0, 0), "-", fr(t0 + dur, 0), "ms :", nom, "(", fr(dur, 0),
          "ms )")
charge = sum(duree / periode for nom, periode, duree in taches)
print("charge du processeur =", fr(charge, 1), "(au plus 1 pour tenir)")
```

::: demonstration
**Données.** Trois tâches périodiques, quantum $q = 10$ ms.

**On cherche.** Si les périodes peuvent être respectées.

**Raisonnement.** Démonstration directe.
**Étape 1.** La tâche T1 occupe le processeur 4 ms toutes les 10 ms, soit 40 % du temps. T2 en occupe $12/20 = 60$ %, et T3 $30/50 = 60$ %.
**Étape 2.** Ces parts s'ajoutent, car un cœur exécute une seule tâche à la fois : $0{,}4 + 0{,}6 + 0{,}6 = 1{,}6$.
**Étape 3.** Un processeur dispose de 100 % de son temps. La demande le dépasse, donc du retard s'accumule, quel que soit l'ordre choisi.

**Conclusion.** Les périodes ne peuvent pas être respectées. Il faut une charge au plus égale à 1. Analyse d'unités : ms / ms = sans unité ✓.

**Source.** [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf)
:::

**Avant de choisir un ordonnancement, on calcule la charge : au-delà de 100 %, aucun ordre ne tient les délais.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel est le rôle du compteur ordinal ?
2. Combien d'octets peut-on adresser avec 20 bits ?
3. Quelle mémoire s'efface quand on coupe le courant ?
4. Quels sont les trois états d'un processus ?
5. Quatre processus se partagent le processeur, quantum 10 ms. Combien attend-on au plus avant son tour ?

**Solution**

1. Il donne l'adresse de la prochaine instruction. À revoir : [Le modèle de von Neumann](#le-modele-de-von-neumann).
2. $2^{20} = 1\,048\,576$ octets, soit 1 Mio. À revoir : [Adressage et capacité mémoire](#adressage-et-capacite-memoire).
3. La mémoire vive (RAM). À revoir : [Pièges classiques](#pieges-classiques).
4. Prêt, élu, bloqué. À revoir : [Le système d'exploitation (OS)](#le-systeme-d-exploitation-os).
5. $3 \times 10 = 30$ ms. À revoir : [Les processus et l'ordonnancement](#les-processus-et-l-ordonnancement).

## L'essentiel

- Modèle de von Neumann : processeur (CPU + UAL + registres, dont le CO) + mémoire (RAM) + entrées-sorties, reliés par les bus **données**, **adresses**, **commandes** :
  - $\boldsymbol{\text{capacité adressable} = 2^n\,\text{o}}$ pour un bus de $n$ bits d'adresse
- Pyramide mémoire : registres → cache → RAM (volatile, ~100 ns) → SSD (persistant, ~0,1 ms) ; tailles en o ($1\,\text{Kio} = 1\,024\,\text{o}$, $1\,\text{ko} = 1\,000\,\text{o}$) :
  - $\boldsymbol{16\,\text{Gio} = 16 \times 2^{30} = 17\,179\,869\,184\,\text{o}}$
- Cycle du processeur : fetch → decode → execute (CO incrémenté) ; assembleur : `LOAD`, `ADD`, `STORE`, `HALT`.
- OS = gestionnaire de processus : états **prêt / élu / bloqué** ; ordonnancement **tourniquet** (quantum $q$) :
  - $\boldsymbol{\text{temps de réponse} \leq (n-1)\,q + t_{\text{processus}}}$
- Mémoire virtuelle : pages de 4 Kio, $2^{32}$ o → $2^{20}$ pages, table de 4 Mio.
- Compilé (chaîne source → exécutable, rapide) vs interprété (Python, souple) ; temps réel → compilé ou priorités matérielles.
- Image mentale : la mémoire est une pyramide, le CPU un lecteur qui exécute instruction par instruction.
- En atelier GMP : l'automate M221 (microcontrôleur) pilote la cellule de palettisation ; on vérifie que la charge de ses tâches reste inférieure à 100 %.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule / notion | Section |
|---|---|---|
| Nommer l'architecture | von Neumann : CPU + RAM + E/S + bus | Exercice 1 |
| Convertir des tailles | $2^n$ o adressables ; 1 Kio = 1 024 o | Exercice 2 |
| Lire un programme machine | LOAD / ADD / STORE / HALT, CO | Exercice 3 |
| Simuler l'ordonnancement | tourniquet, quantum 10 ms | Exercice 4 |
| Dimensionner la pagination | $2^{32}/2^{12} = 2^{20}$ pages | Exercice 5 |
| Choisir un langage | compilé vs interprété | Exercice 6 |
| Ordonnancer l'automate M221 | tâches T1/T2/T3, Gantt, périodes | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : modèle de von Neumann et systèmes d'exploitation.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : processus et ordonnancement.
- [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « CPU Scheduling », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf) : tourniquet et temps de réponse.
- [Remzi et Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, université du Wisconsin, chapitre « Paging », en anglais](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf) : pagination.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : préfixes kibi, mébi et gibi.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — architecture de von Neumann expliquée, première NSI](https://www.youtube.com/results?search_query=architecture+von+Neumann+CPU+memoire+bus+NSI+premiere)
- [YouTube — processus et ordonnancement (tourniquet), première NSI](https://www.youtube.com/results?search_query=processus+ordonnancement+tourniquet+systeme+exploitation+NSI)
