---
id: Timmy-INF-TLE-CDIS-001
titre: Calcul distribué, big data, MapReduce : traiter les masses de la cellule de palettisation
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, calcul distribué, big data, MapReduce, cluster, réplication, latence, tolérance aux pannes]
ordre: 8
resume: Quand les données de la cellule de palettisation (10 000 événements, exports de plusieurs Go) dépassent une machine, on répartit le calcul sur un cluster : le paradigme MapReduce (map → shuffle → reduce) découpe le travail, la réplication ×2 tolère la panne d'un nœud, et l'on mesure les coûts en octets, bit/s, secondes et joules.
---

> **Fil rouge 5 (logique & algorithmique) et 4 (données & confiance)** · **Vient de** : [diviser pour régner et plus courts chemins](03-diviser-regner-plus-courts-chemins.md) · [bases de données avancées, NoSQL](04-bases-de-donnees-avancees.md) · [objets connectés, MQTT/LoRaWAN](07-objets-connectes-protocoles.md) · **Sert à** : [projets logiciels : tests, intégration continue, qualité](09-projets-logiciels-qualite.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Algorithmique » : méthode « diviser pour régner » et coût d'exécution d'un algorithme

> **Au-delà du programme** · le calcul réparti sur plusieurs machines, MapReduce et la réplication vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- suivre les trois phases de MapReduce (exercices 1 et 2) ;
- calculer un temps de transfert (exercice 3) ;
- mesurer le gain du parallélisme (exercice 4) ;
- prévoir la place utile et l'effet d'une panne (exercice 5) ;
- estimer l'énergie d'un calcul et faire un bilan (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trop de données pour une seule machine

La cellule de palettisation produit 10 000 événements. Une grande entreprise compte des centaines de cellules et garde des années de mesures : une seule machine peine alors à tout traiter. L'exemple du cours reste petit pour que l'on puisse suivre le calcul.

Il tiendrait sans peine sur un seul ordinateur. Le **calcul distribué** répartit les données et le calcul sur un **cluster** de $n$ nœuds reliés par un réseau rapide (ici 1 Gbit/s). Le **big data** désigne ces volumes (données massives) qu'aucun serveur seul ne traite assez vite.

## MapReduce : map, shuffle, reduce

Le paradigme **MapReduce** découpe un traitement agrégatif en trois phases : **map** (chaque nœud transforme chaque ligne en paires clé-valeur, ex. `(gravité, 1)`), **shuffle** (les paires sont réparties par clé vers les bons nœuds), **reduce** (chaque nœud agrège ses paires, ex. somme). Le wordcount (compter les mots d'un texte) et le comptage par gravité suivent exactement ce schéma.

![MapReduce sur 10 000 événements : MAP produit (gravité, 1), SHUFFLE regroupe par gravité, REDUCE somme et trouve 2 000 défauts pour chaque gravité de 1 à 5 ; wordcount du texte exporté : colis 3, défaut 3, palette 2, ok 2](img/08-mapreduce.svg)

::: facile
Chaque machine reçoit un paquet de lignes.
Elle écrit une étiquette pour chaque ligne.
On range les étiquettes pareilles ensemble.
On compte chaque tas.
:::

## Stockage distribué, réplication et pannes

Les données sont **répliquées** (copiées) sur plusieurs nœuds (facteur 2) : si un nœud tombe en panne, ses données et ses tâches sont recalculées ailleurs. Un cluster de 3 nœuds de 1 To offre 3,0 To bruts mais 1,5 To utiles avec une réplication ×2.

La **latence** du réseau (20 ms = 0,020 s aller, entre des machines éloignées) limite le parallélisme. Dans une même salle, elle est bien plus petite. Mais découper en tâches trop petites peut coûter plus cher en communication qu'en calcul.

![Cluster de calcul de la cellule : 3 nœuds de 1 To et 250 W chacun, interconnectés à 1 Gbit/s = 10⁹ bit/s ; stockage 3 × 1 To = 3,0 To bruts, réplication ×2 donc 1,5 To utiles ; la panne du nœud 3 (33 % du cluster) fait recalculer ses 333 tâches sur 1000 ailleurs](img/08-cluster.svg)

::: facile
Trop de données pour un ordinateur seul.

On répartit sur plusieurs machines reliées.

Chaque machine calcule sa part.

Les résultats sont rassemblés à la fin.
:::

```mermaid
flowchart TB
    A["données massives<br/>(10 000 événements, Go)"] --> B["découpage en blocs<br/>répartis sur n nœuds"]
    B --> C["MAP : (clé, valeur)<br/>localement"]
    C --> D["SHUFFLE : tri par clé<br/>sur le réseau"]
    D --> E["REDUCE : agrégation<br/>par clé"]
    E --> F["résultat global"]
```

::: facile
Chaque fichier existe en 2 exemplaires.
Les 2 copies sont sur 2 machines.
Une machine peut tomber en panne.
L'autre copie reste disponible.
:::

> **À retenir** : MapReduce = map (paires clé-valeur) → shuffle (répartition par clé) → reduce (agrégation) ; le stockage est répliqué pour tolérer les pannes. On mesure les coûts en o, bit/s, s (latence) et J (énergie du cluster).

# Les formules

## Le paradigme MapReduce

Pour agréger des enregistrements selon une clé $k$ : map envoie $(k, v)$ ; shuffle regroupe ; reduce calcule l'agrégat (somme, compte, max…) :

$$\text{map}(x) = (k(x), v(x)) \qquad \text{reduce}(k) = \bigoplus_{x : k(x)=k} v(x)$$

**Ce que cela représente.**

- **Données.** 10 000 événements avec une gravité de 1 à 5.
- **Résultat.** map → 10 000 paires (gravité, 1) ; reduce → 2 000 défauts pour chaque gravité de 1 à 5.
- **Interprétation.** Chaque nœud travaille sur son bloc en parallèle ; le réseau ne transporte que les paires triées par clé.

## Le speedup et la latence

Si $n$ tâches de durée $\tau$ chacune sont réparties sur $p$ nœuds avec une latence aller $L$, le temps total vaut environ $n\tau/p$ plus les communications. Le **speedup** mesure le gain :

$$t_{\text{séq}} = n\,\tau \qquad t_{\text{par}} \approx \frac{n\,\tau}{p} + L \qquad S = \frac{t_{\text{séq}}}{t_{\text{par}}}$$

**Ce que cela représente.**

- **Données.** 1000 tâches, latence aller $L = 20\,\text{ms} = 0{,}020\,\text{s}$, $p = 10$ nœuds, $\tau = L$ (tâche = un aller réseau).
- **Résultat.** $t_{\text{séq}} = 20{,}0\,\text{s}$ ; $t_{\text{par}} = 100 \times 0{,}020 + 0{,}020 = 2{,}02\,\text{s}$ ; speedup $S \approx 9{,}9$.
- **Interprétation.** Plus les tâches sont grosses, plus le speedup se rapproche de $p$ ; la latence domine pour de petites tâches.

::: demonstration Le speedup est inférieur à p
**Données.** $n$ tâches identiques de durée $\tau$ sur $p$ nœuds, latence $L$.

**On cherche.** $S = t_{\text{séq}} / t_{\text{par}}$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $t_{\text{séq}} = n\tau$ ; $t_{\text{par}} = (n/p)\tau + L$ (une barrière de synchronisation).
**Étape 2.** $S = n\tau / ((n/p)\tau + L) = p / (1 + pL/(n\tau)) < p$.

**Conclusion.** $S < p$ : dans ce modèle, le parallélisme ne divise jamais le temps par plus que le nombre de nœuds, et la latence réduit le gain. Analyse d'unités : secondes.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Stockage distribué et réplication

La capacité utile d'un cluster de $n$ nœuds de capacité $C$ chacun, avec un facteur de réplication $r$, vaut :

$$C_{\text{utile}} = \frac{n \times C}{r}$$

**Ce que cela représente.**

- **Données.** $n = 3$ nœuds de $C = 1\,\text{To} = 10^{12}\,\text{o}$, réplication $r = 2$.
- **Résultat.** $C_{\text{utile}} = 3{,}0/2 = 1{,}5\,\text{To}$.
- **Interprétation.** La moitié du stockage sert de copie de secours : c'est le prix de la tolérance aux pannes (1 nœud sur 3 en panne = 33 %, données sauvées par la réplique).

## Taille, débit et temps de transfert

Un fichier de $T_f$ octets se transfère à un débit $D$ (bit/s) en $t = 8T_f/D$ secondes. L'énergie d'un cluster de $n$ nœuds de puissance $P$ chacun pendant ce temps vaut $E = n P t$ :

$$t = \frac{8\,T_f}{D}\,\text{s} \qquad E = n\,P\,t\,\text{J}$$

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$, $p$ | nœuds du cluster | 3 nœuds de calcul |
| $T_f$ | taille d'un fichier (o) | export de 1 Go = $10^9$ o |
| $D$ | débit du réseau (bit/s) | 1 Gbit/s = $10^9$ bit/s |
| $L$ | latence aller (s) | 20 ms = 0,020 s |
| $S$ | speedup (sans unité) | 9,9× sur 10 nœuds |
| $r$, $C_{\text{utile}}$ | réplication, capacité utile | ×2, 1,5 To |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des tailles en octets (1 o = 8 bit), des débits en bit/s ($\text{s}^{-1}$), des durées en secondes (1 ms = $10^{-3}$ s) et des énergies en joules.

Deux conventions coexistent pour les préfixes de taille. La convention **décimale** sert aux disques et aux réseaux : 1 Go = $10^9$ o et 1 Gbit/s = $10^9$ bit/s. La convention **binaire** sert à la mémoire vive : 1 Gio = $2^{30}$ o = 1 073 741 824 o, et 1 Kio = 1 024 o. Il faut toujours préciser laquelle on utilise.

**Le transfert de l'export de la cellule de palettisation.** Le cluster de la cellule reçoit un export de 1 Go sur son interconnexion à 1 Gbit/s. On convertit **avant** le calcul avec la convention décimale des réseaux : $1\,\text{Go} = 10^9\,\text{o} = 8 \times 10^9\,\text{bit}$ et $1\,\text{Gbit}/\text{s} = 10^9\,\text{bit}/\text{s}$. Le temps de transfert vaut :

$$t = \frac{8 \times 10^9\,\text{bit}}{10^9\,\text{bit}/\text{s}} = 8{,}0\,\text{s}$$

(avec la convention binaire, 1 Gio = $2^{30}$ o donnerait $t = 8{,}6\,\text{s}$). Le cluster de 3 nœuds consomme $P = 250\,\text{W}$ chacun pendant le transfert (convoyeur 48 W, robot à ventouses et automate M221 tournent en parallèle sur le même atelier) :

$$E = n \times P \times t = 3 \times 250\,\text{W} \times 8{,}0\,\text{s} = 6\,000\,\text{J}$$

Vérifications : $8{,}0\,\text{s} \times 10^9\,\text{bit}/\text{s} \div 8 = 10^9\,\text{o}$ ✓ ; $6\,000\,\text{J} \div 8{,}0\,\text{s} \div 3 = 250\,\text{W}$ par nœud ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\text{reduce}(k) = \bigoplus v(x)$ | valeurs $v$ de même type | somme de 1 = entier ✓ |
| $S = t_{\text{séq}}/t_{\text{par}}$ | sans unité (ratio) | s ÷ s ✓ |
| $C_{\text{utile}} = nC/r$ | octets | To ÷ sans unité = To ✓ |
| $t = 8T_f/D$ | o et bit/s | bit ÷ bit/s = s ✓ |
| $E = nPt$ | W × s × sans unité | J ✓ |
| $L = 20\,\text{ms} = 0{,}020\,\text{s}$ | ms → s | $10^{-3}$ s ✓ |

**Règle.** On n'additionne et on n'égale que des grandeurs de **même unité**. On convertit **avant** le calcul : 1 Go = $10^9$ o et 1 ms = $10^{-3}$ s. Pour les tailles, on précise la convention, décimale ou binaire.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["ch. 3 : diviser<br/>pour régner"] --> B["ch. 8 : MapReduce<br/>sur un cluster"]
    A --> C["ch. 4 : NoSQL,<br/>JSON, graphes"]
    C --> B
    B --> D["ch. 9 : déploiement,<br/>tests, CI du projet"]
    A --> E["ch. 7 : capteurs IoT<br/>(données massives)"]
```

Le [diviser pour régner](03-diviser-regner-plus-courts-chemins.md) divisait un problème sur **une** machine ; MapReduce applique la même idée à **n** machines : map = régner localement, shuffle = combiner via le réseau. Les [données massives](04-bases-de-donnees-avancees.md) stockées en NoSQL et les [capteurs IoT](07-objets-connectes-protocoles.md) en sont les sources. Le [chapitre 9](09-projets-logiciels-qualite.md) montrera comment déployer et tester ce calcul distribué en continu.

# Exemple travaillé

**Traiter l'export de 10 000 événements de la cellule de palettisation par MapReduce, puis transférer 1 Go de résultats agrégés à 1 Gbit/s.**

**Étape 1, MapReduce : compter les défauts par gravité.**

```python run
from collections import Counter

evenements = [{"id": i, "gravite": (i % 5) + 1} for i in range(1, 10001)]

# chaque nœud reçoit un bloc d'événements
blocs = [evenements[i::3] for i in range(3)]

# map : une paire (gravité, 1) par événement
paires = [[(e["gravite"], 1) for e in bloc] for bloc in blocs]

# shuffle : les paires de même clé vont ensemble
tas = {}
for liste in paires:
    for cle, valeur in liste:
        tas.setdefault(cle, []).append(valeur)

# reduce : une somme par clé
groupes = {cle: sum(valeurs) for cle, valeurs in tas.items()}
print("défauts par gravité (MapReduce) :", dict(sorted(groupes.items())))
print("total :", sum(groupes.values()))

texte = "palette ok colis colis défaut palette ok colis défaut défaut"
print("wordcount :", dict(Counter(texte.split())))
```

**Étape 2, transfert de 1 Go à 1 Gbit/s et énergie du cluster.**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

taille_o = 10**9
debit = 10**9
t = taille_o * 8 / debit
print("1 Go =", int(taille_o), "o =", int(taille_o * 8),
      "bits ; à 1 Gbit/s : t =", fr(t, 1), "s")

n = 3
E = n * 250.0 * t
print("cluster 3 x 250 W pendant t : E =", fr(E, 1), "J")
print("vérification :", fr(E / t / n, 0), "W par nœud ?",
      round(E / t / n) == 250)
```

**Étape 3, latence et parallélisation.**

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

latence_ms = 20
print("latence aller :", fr(latence_ms / 1000, 3), "s = 20 ms")
t_seq = 1000 * latence_ms / 1000
t_par = (1000 / 10 + 1) * latence_ms / 1000
print("1000 tâches : séquentiel", fr(t_seq, 1), "s ; 10 nœuds :", fr(t_par, 2),
      "s ; speedup", fr(t_seq / t_par, 1), "x")
```

![Exemple travaillé : MapReduce (2000 défauts par gravité), transfert de 1 Go en 8,0 s à 1 Gbit/s, latence 20 ms = 0,020 s, 1000 tâches en 20,0 s sur une machine, contre 2,02 s sur 10 nœuds (speedup 9,9×)](img/08-exemple.svg)

**Sur le schéma.**

- **Données lues.** 2 000 défauts par gravité ; wordcount colis 3, defaut 3 ; t = 8,0 s ; E = 6000 J ; latence 0,020 s ; speedup 9,9×.
- **Vérification du calcul.** $5 \times 2000 = 10\,000$ ✓ ; $8 \times 10^9 / 10^9 = 8{,}0\,\text{s}$ ✓ ; $3 \times 250 \times 8 = 6\,000\,\text{J}$ ✓ ; $20{,}0 / 2{,}02 \approx 9{,}9$ ✓.
- **Interprétation.** Le cluster traite l'export en parallèle ; le transfert de 1 Go prend à lui seul 8 s.

**Étape 4, interpréter pour l'atelier.** Avec 10 nœuds, 1000 petites tâches passent de 20,0 s à 2,02 s. Si chaque tâche attendait en plus sa propre réponse du réseau, le temps doublerait. D'où des blocs de données assez gros (MapReduce) plutôt que des appels unitaires.

# Pièges classiques

> **Piège classique** : croire que « plus de nœuds = plus vite » sans limite. Le speedup est borné par $p$, et la latence réduit encore le gain. Les 1000 tâches de 20 ms prennent 2,02 s sur 10 nœuds et 0,22 s sur 100 nœuds : le gain est de 91, et non de 100. Toute partie impossible à partager le limite aussi (loi d'Amdahl). **Détection** : calculer $S = t_{\text{séq}}/t_{\text{par}}$ et regarder si les tâches sont assez grosses.

> **Piège n°2** : oublier la réplication. Sans copie des données, la panne d'un nœud (33 % du cluster de 3) perd ses données et bloque ses tâches. **Détection** : choisir un facteur $r \geq 2$ et diviser la capacité utile par $r$ (3,0 To bruts → 1,5 To utiles).

> **Piège n°3** : mélanger les conventions de taille. 1 Go = $10^9$ o (décimal, disques/réseaux) mais 1 Gio = $2^{30}$ o (binaire, RAM). Un transfert de « 1 Go » dure 8,0 s ou 8,6 s selon la convention. **Détection** : toujours écrire l'unité exacte (Go ou Gio, ko ou Kio) et convertir avant le calcul.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — MapReduce : défauts par gravité

**Difficulté : 1/5**

Sur 10 000 événements de gravité $(i \bmod 5) + 1$, simuler MapReduce en Python (map → groupes → reduce) et donner le nombre de défauts par gravité et le total.

**Solution**

```python run
evenements = [{"id": i, "gravite": (i % 5) + 1} for i in range(1, 10001)]

# chaque nœud reçoit un bloc d'événements
blocs = [evenements[i::3] for i in range(3)]

# map : une paire (gravité, 1) par événement
paires = [[(e["gravite"], 1) for e in bloc] for bloc in blocs]

# shuffle : les paires de même clé vont ensemble
tas = {}
for liste in paires:
    for cle, valeur in liste:
        tas.setdefault(cle, []).append(valeur)

# reduce : une somme par clé
groupes = {cle: sum(valeurs) for cle, valeurs in tas.items()}
print("défauts par gravité :", dict(sorted(groupes.items())))
print("total :", sum(groupes.values()))
```

On trouve 2 000 défauts pour chaque gravité, soit au total 10 000 ✓.

::: demonstration MapReduce compte exactement
**Données.** $n$ enregistrements avec une clé $k$.

**On cherche.** Le compte par clé.

**Raisonnement.** Démonstration directe.
**Étape 1.** map transforme chaque ligne en $(k, 1)$.
**Étape 2.** reduce somme les 1 de chaque groupe : le compte du groupe.

**Conclusion.** Chaque groupe de taille $g$ reçoit $g$ ; ici chaque gravité apparaît $10\,000/5 = 2000$ fois. Analyse d'unités : sans unité.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 2 — Wordcount d'un export

**Difficulté : 2/5**

Appliquer le même paradigme au texte « palette ok colis colis defaut palette ok colis defaut defaut » : map chaque mot en (mot, 1), reduce par somme. Quel mot revient le plus ?

**Solution**

```python run
from collections import Counter

texte = "palette ok colis colis défaut palette ok colis défaut défaut"
compte = Counter(texte.split())
print("wordcount :", dict(compte))
print("mot le plus fréquent :", compte.most_common(1)[0][0])
```

colis et defaut ex æquo (3 chacun), puis palette et ok (2 chacun).

::: demonstration Le wordcount est un MapReduce
**Données.** Un texte de $n$ mots.

**On cherche.** La fréquence de chaque mot.

**Raisonnement.** Démonstration directe.
**Étape 1.** map : chaque mot → (mot, 1).
**Étape 2.** shuffle : tous les (mot, 1) de même mot au même nœud ; reduce : somme.

**Conclusion.** `Counter` réalise exactement ce schéma en une machine. Analyse d'unités : sans unité.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 3 — Transfert de 1 Go à 1 Gbit/s

**Difficulté : 3/5**

Un export de 1 Go (décimal : $10^9$ o) se transfère à 1 Gbit/s ($10^9$ bit/s). Calculer le temps en secondes. Et avec la convention binaire (1 Gio = $2^{30}$ o) ? Quelle énergie consomme un cluster de 3 nœuds de 250 W pendant ce transfert ?

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

taille_o = 10**9
debit = 10**9
t = taille_o * 8 / debit
print("1 Go =", int(taille_o), "o ; t =", fr(t, 1), "s")
t_bin = 2**30 * 8 / debit
print("1 Gio (binaire) : t =", fr(t_bin, 1), "s")

E = 3 * 250.0 * t
print("cluster 3 x 250 W pendant", fr(t, 1), "s : E =", fr(E, 1), "J")
```

$t = 8{,}0\,\text{s}$ (décimal) ou $8{,}6\,\text{s}$ (binaire) ; $E = 3 \times 250 \times 8 = 6\,000\,\text{J}$.

::: demonstration Temps de transfert
**Données.** $T_f$ octets, débit $D$ bit/s.

**On cherche.** $t$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le fichier fait $8T_f$ bits.
**Étape 2.** $t = 8T_f / D$.

**Conclusion.** $t = 8{,}0\,\text{s}$ ; $E = nPt = 6\,000\,\text{J}$. Analyse d'unités : bit ÷ bit/s = s, W × s = J.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 4 — Latence et speedup

**Difficulté : 3/5**

La latence aller du réseau du cluster est de 20 ms. 1000 tâches y sont exécutées : calculer le temps séquentiel et le temps sur 10 nœuds, puis le speedup. On compte un aller du réseau, à la fin, pour rassembler les résultats. Pourquoi le gain reste-t-il sous 10 ?

**Solution**

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

L = 20 / 1000
t_seq = 1000 * L
t_par = 1000 / 10 * L + L
print("latence :", fr(L, 3), "s ; séquentiel :", fr(t_seq, 1),
      "s ; 10 nœuds :", fr(t_par, 2), "s")
print("speedup :", fr(t_seq / t_par, 1), "x")
```

$t_{\text{séq}} = 20{,}0\,\text{s}$, $t_{\text{par}} = 2{,}0 + 0{,}020 = 2{,}02\,\text{s}$, speedup 9,9×. L'aller du réseau pour rassembler les résultats empêche d'atteindre 10.

::: demonstration Speedup borné par p
**Données.** $n$ tâches de durée $\tau$ sur $p$ nœuds, latence $L$.

**On cherche.** $S$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $t_{\text{par}} = (n/p)\tau + L$.
**Étape 2.** $S = n\tau / ((n/p)\tau + L) = p/(1 + pL/(n\tau)) \leq p$.

**Conclusion.** $S \leq p$ : la latence réduit toujours le gain. Analyse d'unités : s.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 5 — Capacité utile avec réplication

**Difficulté : 4/5**

Le cluster de la cellule comporte 3 nœuds de 1 To ($10^{12}$ o) chacun. Avec une réplication ×2, quelle est la capacité utile ? Si un nœud tombe en panne, quel pourcentage du cluster est touché et combien de tâches (sur 1000) doivent être recalculées ?

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n = 3
C = 10**12
r = 2
print("brut :", fr(n * C / 10**12, 1), "To ; utile (x2) :",
      fr(n * C / r / 10**12, 1), "To")
print("panne de 1 nœud sur", n, ":", round(100 / n),
      "% ; tâches a recalculer :", int(1000 / n))
```

3,0 To bruts → 1,5 To utiles ; panne = 33 % du cluster, 333 tâches à recalculer ailleurs grâce aux répliques.

::: demonstration La réplication divise la capacité utile
**Données.** $n$ nœuds de $C$ octets, facteur $r$.

**On cherche.** $C_{\text{utile}}$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque bloc existe en $r$ exemplaires : le stockage total $nC$ est divisé par $r$.
**Étape 2.** La panne d'un nœud ne perd rien : les $r-1$ autres exemplaires sont rangés sur d'autres nœuds.

**Conclusion.** $C_{\text{utile}} = nC/r = 1{,}5\,\text{To}$. Analyse d'unités : octets (To = $10^{12}$ o).

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 6 — Coût énergétique d'un traitement distribué

**Difficulté : 4/5**

Le traitement MapReduce de l'export de la cellule dure 8,0 s sur le cluster de 3 nœuds de 250 W. Calculer l'énergie en joules, vérifier l'homogénéité (W × s = J), et la convertir en kWh (1 kWh = 3,6 × 10⁶ J). Comparer avec l'énergie du convoyeur de 48 W pendant le même temps.

**Solution**

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t = 8.0
E_cluster = 3 * 250.0 * t
E_convoyeur = 48.0 * t
print("cluster : E = 3 x 250 W x", fr(t, 1), "s =", fr(E_cluster, 1), "J =",
      fr(E_cluster / 3.6e6, 6), "kWh")
print("convoyeur 48 W : E =", fr(E_convoyeur, 1), "J")
print("rapport cluster/convoyeur :", fr(E_cluster / E_convoyeur, 1), "x")
print("vérification :", fr(E_cluster / t / 3, 0), "W par nœud ?",
      round(E_cluster / t / 3) == 250)
```

$E_{\text{cluster}} = 6\,000\,\text{J} = 0{,}001667\,\text{kWh}$ ; convoyeur : $384\,\text{J}$ ; le cluster consomme 15,6× plus que le convoyeur pendant le même temps.

::: demonstration Énergie du cluster
**Données.** $n = 3$ nœuds, $P = 250\,\text{W}$, $t = 8{,}0\,\text{s}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $E = nPt = 6\,000\,\text{J}$, homogène en W·s = J.
**Étape 2.** $1\,\text{kWh} = 3{,}6\times10^6\,\text{J}$ : $E = 0{,}001667\,\text{kWh}$.

**Conclusion.** Vérification : $6\,000/8/3 = 250\,\text{W}$ ✓. Analyse d'unités : J, kWh.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

## Exercice 7 — Traitement distribué complet de la cellule de palettisation (exercice pivot : big data)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) génère 10 000 événements et un export de 1 Go. On veut le traitement distribué complet : MapReduce des défauts, wordcount de l'export, transfert à 1 Gbit/s, énergie du cluster, latence et panne.

![Traitement distribué de la cellule : l'automate M221 exporte 10 000 événements vers le cluster de 3 nœuds (MapReduce → 2000 défauts par gravité, stockage 3,0 To bruts / 1,5 To utiles avec réplication ×2) ; transfert de 1 Go en 8,0 s à 1 Gbit/s, cluster 3 × 250 W donc E = 6000 J ; latence 20 ms, speedup 9,9× ; panne d'un nœud = 33 %, 333 tâches recalculées](img/08-pivot-cellule.svg)

1. MapReduce : compter les 10 000 événements par gravité ; wordcount du texte « palette ok colis colis defaut palette ok colis defaut defaut ».
2. Transfert : 1 Go à 1 Gbit/s → temps en s ; énergie du cluster de 3 nœuds de 250 W (en J, vérifiée en W).
3. Latence 20 ms : 1000 tâches en séquentiel puis sur 10 nœuds (speedup) ; panne d'un nœud sur 3 : pourcentage et tâches recalculées.

**Rappel.** Le [diviser pour régner](03-diviser-regner-plus-courts-chemins.md) coupait le problème sur une machine ; ici MapReduce le répartit sur un cluster. Les conversions SI (Go, Gbit/s, ms, W, J) suivent la règle du [chapitre 7](07-objets-connectes-protocoles.md) : 1 Go = $10^9$ o (décimal réseau), 1 ms = $10^{-3}$ s, convertir avant de calculer.

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

from collections import Counter

# 1. MapReduce + wordcount
evenements = [{"gravite": (i % 5) + 1} for i in range(1, 10001)]
groupes = {}
for e in evenements:
    groupes[e["gravite"]] = groupes.get(e["gravite"], 0) + 1
print("MapReduce :", dict(sorted(groupes.items())))
texte = "palette ok colis colis défaut palette ok colis défaut défaut"
print("wordcount :", dict(Counter(texte.split())))

# 2. transfert et energie
taille_o = 10**9
debit = 10**9
t = taille_o * 8 / debit
E = 3 * 250.0 * t
print("transfert 1 Go : t =", fr(t, 1), "s ; E = 3 x 250 W x t =", fr(E, 1),
      "J")
print("vérification :", fr(E / t / 3, 0), "W par nœud ?",
      round(E / t / 3) == 250)

# 3. latence, speedup, panne
L = 20 / 1000
t_seq = 1000 * L
t_par = 1000 / 10 * L + L
print("latence :", fr(L, 3), "s ; séquentiel :", fr(t_seq, 1), "s")
print("10 nœuds :", fr(t_par, 2), "s ; speedup", fr(t_seq / t_par, 1), "x")
print("panne 1 nœud sur 3 :", round(100 / 3), "% ; tâches recalculées :",
      int(1000 / 3))
```

1. 2 000 défauts par gravité ; wordcount colis 3, defaut 3, palette 2, ok 2 ✓.
2. $t = 8{,}0\,\text{s}$ ; $E = 6\,000\,\text{J}$ ; vérification 250 W/nœud ✓.
3. Latence 0,020 s ; 20,0 s → 2,02 s, speedup 9,9× ; panne 33 %, 333 tâches recalculées ✓.

::: demonstration Bilan big data de la cellule
**Données.** 10 000 événements, export 1 Go, cluster 3 × (1 To, 250 W), réseau 1 Gbit/s, latence 20 ms.

**On cherche.** Le traitement distribué complet.

**Raisonnement.** Démonstration directe.
**Étape 1.** MapReduce répartit le comptage par gravité sur les nœuds : 2000 par gravité.
**Étape 2.** Le transfert de 1 Go dure $t = 8T_f/D = 8{,}0\,\text{s}$ ; l'énergie vaut $E = nPt = 6\,000\,\text{J}$.
**Étape 3.** La latence (0,020 s) borne le speedup à $p$ ; la réplication ×2 sauve la panne d'un nœud (33 %).

**Conclusion.** Bilan : 2000 défauts/gravité, 8,0 s, 6000 J, speedup 9,9×, panne tolérée. Analyse d'unités : o, bit/s, s, J, To.

**Source.** [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf)
:::

**MapReduce répartit, la réplication protège, le réseau cadence : la cellule de palettisation traite ses masses de données de bout en bout.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois phases de MapReduce ?
2. Combien de temps faut-il pour transférer 1 Go à 1 Gbit/s ?
3. Le gain peut-il dépasser le nombre de machines ?
4. Quelle place utile offrent 3 disques de 1 To avec deux copies ?
5. Quelle différence entre 1 Go et 1 Gio ?

**Solution**

1. Map, shuffle et reduce. À revoir : [MapReduce : map, shuffle, reduce](#mapreduce-map-shuffle-reduce).
2. $8 \times 10^9 / 10^9 = 8\,\text{s}$. À revoir : [Exercice 3 — Transfert de 1 Go à 1 Gbit/s](#exercice-3-transfert-de-1-go-a-1-gbit-s).
3. Non, dans ce modèle il reste inférieur à $p$. À revoir : [Le speedup et la latence](#le-speedup-et-la-latence).
4. 1,5 To. À revoir : [Exercice 5 — Capacité utile avec réplication](#exercice-5-capacite-utile-avec-replication).
5. 1 Go vaut $10^9$ octets, 1 Gio vaut $2^{30}$ octets. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- **MapReduce** : $\boldsymbol{\text{map}(x) = (k(x), v(x))}$, shuffle par clé, $\boldsymbol{\text{reduce}(k) = \bigoplus v(x)}$.
- **Speedup** : $\boldsymbol{S = t_{\text{séq}}/t_{\text{par}} \leq p}$ ; la latence $L$ (en s) réduit le gain.
- **Stockage répliqué** : $\boldsymbol{C_{\text{utile}} = nC/r}$ (3 nœuds × 1 To, ×2 → 1,5 To).
- **Transfert et énergie** : $\boldsymbol{t = 8T_f/D}$ (s), $\boldsymbol{E = nPt}$ (J) ; 1 Go = $10^9$ o (décimal), 1 Gbit/s = $10^9$ bit/s, 1 ms = $10^{-3}$ s.
- Image mentale : le cluster est une coopérative — chaque nœud moissonne son champ, le tri se fait à la gare centrale (shuffle), et la coopérative compte à la fin.
- En atelier GMP : 10 000 événements → 2000 défauts par gravité ; 1 Go transféré en 8,0 s, cluster 3 × 250 W = 6000 J. Latence 20 ms, speedup 9,9× sur 10 nœuds.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Agréger des masses de données | MapReduce : map → shuffle → reduce | Les formules, ex. 1-2 |
| Mesurer le gain du parallélisme | speedup $S \leq p$, latence $L$ en s | Exercice 4 |
| Transférer un gros fichier | $t = 8T_f/D$ s | Exercice 3 |
| Tolérer une panne | réplication $r$, $C_{\text{utile}} = nC/r$ | Exercice 5 |
| Chiffrer le coût énergétique | $E = nPt$ J, 1 kWh = 3,6 MJ | Exercice 6, SI |

# Ressources et liens

## Sources du cours

- [Jeffrey Dean et Sanjay Ghemawat, *MapReduce: Simplified Data Processing on Large Clusters*, 2004, copie du MIT, en anglais](https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf) : phases map, shuffle et reduce, reprise après une panne.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : méthode « diviser pour régner » et coût des algorithmes.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : gigaoctets et gibioctets.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — MapReduce expliqué (map, shuffle, reduce), big data](https://www.youtube.com/results?search_query=MapReduce+explique+map+shuffle+reduce+big+data+cours)
- [YouTube — loi d'Amdahl, speedup et latence en calcul distribué](https://www.youtube.com/results?search_query=loi+Amdahl+speedup+latence+calcul+distribue+cours)
- [YouTube — clusters, réplication, tolérance aux pannes (HDFS)](https://www.youtube.com/results?search_query=cluster+replication+tolerance+pannes+HDFS+explication+cours)
