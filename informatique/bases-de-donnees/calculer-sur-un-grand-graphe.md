---
id: Timmy-INF-BDD-GRAN-001
titre: Calculer sur un très grand graphe, une étape à la fois
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, graphe, calcul réparti, Pregel, PageRank, partitionnement, message]
metiers: [Bases de données, Développement avec l'IA]
ordre: 8
resume: Votre graphe compte trois milliards de liens. Un seul serveur ne le garde plus en mémoire, et chaque question fait le tour du réseau. Ce cours montre comment confier un petit calcul à chaque nœud, faire circuler des messages par étapes, couper le graphe au bon endroit, et savoir quand s'arrêter.
---

> **Fil rouge Bases de données** · **Vient de** : [bases orientées graphe](bases-orientees-graphe.md), [répartir une base](repartir-une-base.md), [mesurer l'importance d'un sommet](../../mathematiques/fil-6-graphes-reseaux/graphes-centralite-pagerank.md) (terminale) · **Sert à** : [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 3, « AC34.01 : Capturer et stocker des ensembles volumineux et complexes de données hétérogènes »

**À la fin de ce cours, vous saurez :**

- compter les liens coupés entre deux serveurs (exercice 1) ;
- faire à la main une étape de calcul par messages (exercices 2 et 3) ;
- dire si un graphe tient sur une machine (exercice 4) ;
- soulager un nœud trop célèbre, et réparer une impasse (exercices 5 et 6) ;
- prévoir le nombre d'étapes d'un classement (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**Avant de commencer.** Un **nœud** est un point du graphe. Un **lien** est une flèche entre deux nœuds. Le PageRank donne une note à chaque nœud : on est important si des nœuds importants nous citent.

# Ce que la notion représente

## Penser comme un nœud

Une école veut savoir qui habite le plus loin d'une rumeur. On pourrait dresser une carte complète. On peut aussi donner la même consigne à chaque élève : « Si tu apprends la rumeur, note l'heure, puis préviens tes amis. »

Personne ne voit tout le réseau. Pourtant, à la fin, chacun connaît sa distance. C'est l'idée du modèle **Pregel**, publié par Google en 2010 : on écrit le programme d'**un seul** nœud, et tous l'exécutent en même temps.

![Trois étapes : le nœud A connaît la rumeur, puis B et C la reçoivent, puis D et E ; les messages partent à chaque étape](img/preg-rumeur.svg)

**Sur le schéma.**

- **Étape 0.** Le nœud A connaît la rumeur. Il écrit 0 et prévient ses amis.
- **Étape 1.** B et C reçoivent le message et écrivent 1.
- **Étape 2.** D et E écrivent 2.
- **Interprétation.** Chaque nœud n'a parlé qu'à ses voisins. Le résultat couvre pourtant tout le graphe.

::: facile
Chaque nœud suit la même petite consigne.
Il lit ses messages, calcule, puis prévient ses voisins.
Le grand résultat naît de ces petits gestes.
:::

## La grande étape

Le travail avance par **grandes étapes** (*supersteps* en anglais). Pendant une étape, chaque nœud :

1. lit les messages reçus à l'étape d'avant ;
2. met à jour sa valeur ;
3. envoie des messages le long de ses liens ;
4. s'endort s'il a fini. Un message le réveille.

Entre deux étapes, tout le monde s'attend : c'est la **barrière**. Le calcul s'arrête quand tous les nœuds dorment et que plus rien ne circule.

La barrière simplifie beaucoup le raisonnement. Elle a un prix : le serveur le plus lent donne le rythme à tous les autres.

::: facile
On avance tous ensemble, étape par étape.
On attend le plus lent avant de repartir.
Quand tout le monde dort, c'est fini.
:::

## Un lien coupé coûte un voyage

On partage les nœuds entre plusieurs serveurs. Un lien entre deux nœuds du même serveur ne coûte presque rien. Un lien **coupé** relie deux serveurs : son message passe par le réseau.

Imaginez deux villages séparés par une rivière. Mieux vaut placer chaque famille du même côté que de construire cent ponts.

::: facile
Un message dans le même serveur est rapide.
Un message entre 2 serveurs est lent.
On coupe donc le moins de liens possible.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Grande étape | tous calculent, puis tous s'attendent | étape 3 du classement |
| Message | valeur envoyée le long d'un lien | « ta distance est au plus 4 » |
| Partition | les nœuds confiés à un serveur | 1 million de nœuds |
| Lien coupé | ses deux bouts sont sur deux serveurs | de Lyon vers Lille |
| Combineur | réunit plusieurs messages avant l'envoi | une somme au lieu de mille nombres |
| Point de reprise | copie des valeurs, faite de temps en temps | toutes les 10 étapes |

::: facile
Partition : la part d'un serveur.
Lien coupé : un lien entre 2 serveurs.
Combineur : 1 message au lieu de 1 000.
:::

# Les règles et les outils

## Le programme d'un nœud

Trois problèmes connus tiennent en une ligne chacun.

| Problème | Ce que fait le nœud | Ce qu'il envoie |
|---|---|---|
| Distance depuis A | garde le plus petit nombre reçu | sa distance + 1, si elle vient de baisser |
| Groupes reliés entre eux | garde le plus petit numéro reçu | ce numéro, s'il vient de baisser |
| PageRank | additionne les parts reçues | sa note partagée entre ses liens |

Dans les deux premiers cas, un nœud se tait quand rien n'a changé. Dans le troisième, tous parlent à chaque étape : le calcul coûte bien plus cher.

## Couper au hasard

Le découpage le plus simple prend le numéro du nœud, le mélange, et garde le reste de la division par le nombre de serveurs. Chaque serveur reçoit à peu près autant de nœuds. Mais les amis se retrouvent dispersés.

Avec $P$ serveurs, la part de liens coupés vaut en moyenne :

$$f = 1 - \frac{1}{P}$$

::: demonstration Les liens coupés par un découpage au hasard

**Données.** Un graphe de $A$ liens, et $P$ serveurs. Chaque nœud est placé au hasard, avec les mêmes chances pour tous les serveurs, indépendamment des autres.

**On cherche.** La part moyenne $f$ de liens coupés, sans unité.

**Raisonnement.** Démonstration directe : on étudie un seul lien, puis on fait la moyenne sur tous.

:::: calcul D'un lien à tous les liens
- [3] On place le premier bout du lien. Peu importe le serveur obtenu.
- [3] Le second bout tombe sur le même serveur avec une probabilité $\dfrac{1}{P}$.
- [4] Le lien est donc coupé avec la probabilité $1 - \dfrac{1}{P}$.
- [4] La moyenne d'une somme est la somme des moyennes. On attend $A \left(1 - \dfrac{1}{P}\right)$ liens coupés sur $A$.
- [1] On divise par $A$ :

  $$f = 1 - \frac{1}{P}$$

::::

**Conclusion.** La part de liens coupés vaut $1 - 1/P$ (sans unité). Avec 2 serveurs, c'est la moitié. Avec 100 serveurs, c'est 99 %.

**Source.** [F. Bourse, M. Lelarge et M. Vojnovic, *Balanced Graph Edge Partition*, 2014, formule 6, site de l'École normale supérieure (en anglais)](https://www.di.ens.fr/~fbourse/publications/BGEP.pdf).

:::

Un découpage qui suit les vrais groupes fait bien mieux : une ville, un site d'usine, une équipe. Il demande un calcul de préparation, et ses parts sont moins égales.

## Compter le réseau

On note $A_c$ le nombre de liens coupés et $m$ la taille d'un message. À chaque étape, le réseau transporte au plus :

$$V = A_c \times m$$

Les $P$ serveurs envoient **en même temps**. Si le travail est bien partagé, chacun envoie $V/P$. Avec une carte réseau de débit $D$, une étape demande environ :

$$t = \frac{V}{P\,D}$$

Un **combineur** réduit $V$. Si mille liens partent du même serveur vers le même nœud, il fait la somme sur place et envoie un seul nombre.

## Et si un serveur tombe ?

Un calcul de deux heures sur cent machines a de bonnes chances de rencontrer une panne. Toutes les quelques étapes, chaque serveur écrit donc ses valeurs sur un disque partagé. Après une panne, on repart de ce point de reprise, et non du début.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Bases orientées graphe<br/>(BAC+2)"] --> C["Calculer sur un<br/>très grand graphe (BAC+3)"]
    B["Répartir une base<br/>(BAC+3)"] --> C
    P["Importance d'un sommet<br/>(Terminale)"] --> C
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

# Exemple travaillé

**Classer cent millions de comptes.** Un site compte $N = 10^8$ membres et $A = 3 \times 10^9$ liens « suit ». On veut leur note PageRank, sur $P = 100$ serveurs. Un message pèse 16 octets : le numéro du destinataire et une valeur. Chaque carte réseau envoie $D = 1{,}25$ Go/s.

**Étape 1, les liens coupés.** Au hasard, $f = 1 - 1/100 = 0{,}99$. Cela donne $2{,}97 \times 10^9$ liens coupés.

**Étape 2, le réseau.** $V = 2{,}97 \times 10^9 \times 16 = 4{,}75 \times 10^{10}$ octets, soit 47,5 Go par étape.

**Étape 3, la durée.** Chaque serveur envoie 0,475 Go. Il lui faut $0{,}475 / 1{,}25 = 0{,}38$ s par étape. Pour 50 étapes, cela fait 19 s de réseau.

**Étape 4, un meilleur découpage.** En suivant les pays, on coupe 20 % des liens. Le réseau tombe à 9,6 Go par étape, soit 0,08 s si les parts restent égales.

**Étape 5, la vérification.** Ces durées supposent un partage parfait. En pratique, le serveur le plus chargé décide. On mesure donc le temps de chaque serveur, et pas seulement la moyenne.

Le programme suivant fait tourner un petit PageRank par messages, sur deux serveurs imaginaires.

```python run
LINKS = {"A": "BC", "B": "C", "C": "A", "D": "C"}
SERVER = {"A": 1, "B": 1, "C": 2, "D": 2}
DAMPING = 0.85


def one_step(score):
    """Each node sends its share, then each node adds what it gets."""
    inbox = {node: 0.0 for node in LINKS}
    crossing = 0
    for node, targets in LINKS.items():
        for target in targets:
            inbox[target] += score[node] / len(targets)
            crossing += SERVER[node] != SERVER[target]
    base = (1 - DAMPING) / len(LINKS)
    return {n: base + DAMPING * inbox[n] for n in LINKS}, crossing


score = {node: 1 / len(LINKS) for node in LINKS}
step, gap = 0, 1.0
while gap > 1e-6:
    new, crossing = one_step(score)
    gap = sum(abs(new[n] - score[n]) for n in LINKS)
    score, step = new, step + 1
    if step <= 2:
        text = ", ".join(f"{n} {v:.3f}" for n, v in score.items())
        print(f"étape {step} :", text.replace(".", ","))
print("arrêt après", step, "étapes")
print("notes :", ", ".join(f"{n} {v:.3f}" for n, v in
                           score.items()).replace(".", ","))
print("somme des notes :", round(sum(score.values()), 6))
print("messages entre serveurs, par étape :", crossing)
```

# Pièges classiques

> **Piège classique** : répartir trop tôt. **Copie fautive :** « Un milliard de liens, il me faut dix serveurs. » **Diagnostic :** à 8 octets par lien, cela fait 8 Go. Un ordinateur portable suffit. **Correction :** calculer la taille d'abord, répartir ensuite.

> **Piège n°2** : croire que plus de serveurs vont toujours plus vite. **Copie fautive :** « Je double, donc je divise le temps par deux. » **Diagnostic :** au hasard, presque tous les liens deviennent des messages. **Correction :** mesurer le réseau et l'attente à la barrière.

> **Piège n°3** : ne regarder que la moyenne. **Copie fautive :** « En moyenne, 30 liens par nœud, donc tout va bien. » **Diagnostic :** une célébrité en a cent millions. **Correction :** chercher le nœud le plus chargé, et combiner les messages.

> **Piège n°4** : oublier les impasses. **Copie fautive :** « Ma somme des notes baisse à chaque étape, c'est l'arrondi. » **Diagnostic :** un nœud sans lien sortant garde tout et ne redonne rien. **Correction :** partager sa note entre tous les nœuds.

> **Piège n°5** : utiliser ce calcul pour une question urgente. **Copie fautive :** « Je lance Pregel pour afficher les amis d'un membre. » **Diagnostic :** c'est un calcul de fond sur tout le graphe. **Correction :** une [base orientée graphe](bases-orientees-graphe.md) pour une question sur un seul nœud.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Couper au bon endroit

**Difficulté : 1/5**

**Énoncé.** Deux groupes d'amis : A, B, C se connaissent tous, et D, E, F aussi. Un seul lien relie C à D. Les liens vont dans les deux sens et comptent pour un.

1. Combien y a-t-il de liens ?
2. On place A, B, C sur le serveur 1 et D, E, F sur le serveur 2. Combien de liens coupés ?
3. On place A, C, E sur le serveur 1 et B, D, F sur le serveur 2. Combien de liens coupés ?

![Le même graphe de six amis coupé de deux façons : un seul lien coupé à gauche, cinq liens coupés à droite](img/preg-ex-coupe.svg)

**Sur le graphe.**

- **À gauche.** Chaque groupe reste entier. Un lien rouge traverse.
- **À droite.** On alterne. Cinq liens rouges traversent.
- **Interprétation.** Les deux partages donnent trois nœuds à chaque serveur. Seul le nombre de voyages change.

**Solution**

1. **7** : trois dans chaque groupe, et le lien C-D.
2. **1**, le lien C-D.
3. **5** : A-B, B-C, D-E, E-F et C-D. Seuls A-C et D-F restent à l'intérieur.

## Exercice 2 — Une étape à la main

**Difficulté : 2/5**

**Énoncé.** A cite B et C. B cite C. C cite A. D cite C. Chaque nœud part avec 0,25. L'amortissement vaut $d = 0{,}85$.

1. Quels messages partent, et avec quelle valeur ?
2. Que reçoit chaque nœud ?
3. Calculez les nouvelles notes, avec $\dfrac{1 - d}{4} + d \times \text{reçu}$.
4. Vérifiez la somme.

**Solution**

1. **Cinq messages.** A envoie 0,125 à B et 0,125 à C. B, C et D envoient 0,25 chacun.
2. **A : 0,25. B : 0,125. C : 0,625. D : 0.**
3. **A : 0,25. B : 0,144. C : 0,569. D : 0,0375.** Par exemple, $0{,}0375 + 0{,}85 \times 0{,}625 = 0{,}569$.
4. **1**, aux arrondis près. Chacun redonne tout ce qu'il a : la note totale se conserve.

## Exercice 3 — La rumeur dans l'entreprise

**Difficulté : 3/5**

**Énoncé.** Les liens : A-B, A-C, B-D, C-D, D-E, E-F. On calcule la distance depuis A, par étapes. L'étape 0 est celle où A écrit 0.

1. Donnez la distance de chaque nœud.
2. À quelle étape F écrit-il sa distance ?
3. D reçoit deux messages. Que fait-il ?
4. F prévient E à la fin. Que se passe-t-il ensuite ?

**Solution**

1. **Le chemin le plus court en liens :** A 0, B et C 1, D 2, E 3, F 4.
2. **À l'étape 4.** Une étape fait avancer la rumeur d'un lien.
3. **Il garde le plus petit.** Les deux messages disent 2, il écrit 2 et prévient ses voisins une seule fois.
4. **E reçoit 5, garde 3 et se tait.** Plus aucun message ne circule. Le calcul s'arrête après l'étape 5.

## Exercice 4 — Faut-il vraiment plusieurs serveurs ?

**Difficulté : 3/5**

**Énoncé.** Un graphe compte 200 millions de nœuds et 10 milliards de liens. Un lien occupe 8 octets, un nœud 16 octets.

1. Quelle mémoire faut-il ?
2. Combien de serveurs de 32 Go, sachant que 24 Go sont utilisables ?
3. Un seul serveur de 256 Go existe aussi. Que choisir ?
4. Quand la répartition devient-elle nécessaire ?

**Solution**

1. **83,2 Go.** $10^{10} \times 8 = 80$ Go, et $2 \times 10^8 \times 16 = 3{,}2$ Go.
2. **4.** $83{,}2 / 24 = 3{,}47$, arrondi au-dessus.
3. **Le gros serveur**, sauf raison contraire. Le réseau et la barrière disparaissent, et une panne se gère plus simplement.
4. **Quand le graphe dépasse la plus grosse machine raisonnable**, ou quand il grandit plus vite qu'elle. Avec mille milliards de liens, il faudrait 8 To.

## Exercice 5 — La célébrité

**Difficulté : 4/5**

**Énoncé.** Cent millions de comptes suivent la même chanteuse. Ils sont répartis également sur 100 serveurs. Un message pèse 16 octets, et une carte réseau reçoit 1,25 Go/s.

1. Quel volume arrive sur le serveur de la chanteuse, à chaque étape, sans combineur ?
2. Combien de temps cela prend-il ? Que font les autres serveurs ?
3. Avec un combineur, combien de messages arrivent ?
4. On cherche la **médiane** des valeurs reçues au lieu de la somme. Le combineur marche-t-il encore ?

**Solution**

1. **1,58 Go.** 99 millions de comptes sont sur les autres serveurs : $99 \times 10^6 \times 16 = 1{,}58 \times 10^9$ octets.
2. **1,3 s**, et tous les autres attendent à la barrière.
3. **99** : un par serveur voisin, avec une somme déjà faite. Cela fait 1 584 octets.
4. **Non.** Une somme de sommes est la bonne somme. Une médiane de médianes est souvent fausse. Le combineur vaut pour une somme, un minimum ou un maximum.

## Exercice 6 — L'impasse

**Difficulté : 4/5**

**Énoncé.** Deux pages : A cite B, et B ne cite personne. Elles partent à 0,5. On prend $d = 0{,}85$.

1. Calculez les notes après une étape, puis leur somme.
2. Où est passé le reste ?
3. On partage la note d'une impasse entre toutes les pages. Refaites le calcul.
4. Dans le modèle par messages, B devrait écrire à tout le monde. Comment l'éviter ?

**Solution**

1. **A : 0,075. B : 0,5. Somme : 0,575.** A reçoit 0 et B reçoit 0,5.
2. **Chez B.** Sa note de 0,5 n'est redonnée à personne, donc $0{,}85 \times 0{,}5 = 0{,}425$ disparaît.
3. **A : 0,2875. B : 0,7125. Somme : 1.** Chaque page reçoit en plus 0,25, multiplié par 0,85.
4. **Avec une somme commune.** Pendant l'étape, chaque serveur additionne les notes de ses impasses. À la barrière, on réunit ces sommes en un seul nombre, donné à tous. Pregel appelle cela un **agrégateur**.

## Exercice 7 — Combien d'étapes ? (exercice pivot : suites)

**Difficulté : 5/5**

**Énoncé.** On mesure l'écart entre les notes de l'étape $k$ et les notes finales : $E_k$ est la somme, sur tous les nœuds, des différences en valeur absolue. Chaque nœud a au moins un lien sortant.

**Rappel.** Le cours [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) étudie la suite géométrique : si l'on multiplie par $d$ à chaque étape, on obtient $d^k$ après $k$ étapes. Elle tend vers 0 quand $0 < d < 1$.

1. Démontrez que $E_{k+1} \leq d\,E_k$.
2. Au départ, $E_0 \leq 2$. Combien d'étapes suffisent pour $E_k \leq 10^{-6}$, avec $d = 0{,}85$ ?
3. Même question avec $d = 0{,}5$, puis $d = 0{,}99$.
4. Le nombre d'étapes dépend-il de la taille du graphe ? Qu'est-ce que cela change ?

**Solution**

1. **On suit l'écart le long des liens.**

::: demonstration

**Données.** $x_j$ est la note du nœud $j$ à l'étape $k$, et $y_j$ sa note finale. Le nœud $j$ a $L_j \geq 1$ liens sortants. Une étape calcule $x'_i = \dfrac{1 - d}{N} + d \displaystyle\sum_{j \to i} \dfrac{x_j}{L_j}$. Les notes finales ne bougent plus : elles vérifient la même égalité.

**On cherche.** À montrer que $E_{k+1} \leq d\,E_k$. Ces écarts sont sans unité.

**Raisonnement.** Démonstration directe : on soustrait les deux égalités, puis on additionne sur tous les nœuds.

:::: calcul L'écart se partage, puis se réunit
- [3] On soustrait : $x'_i - y_i = d \displaystyle\sum_{j \to i} \dfrac{x_j - y_j}{L_j}$. Le terme $\dfrac{1 - d}{N}$ disparaît.
- [3] La valeur absolue d'une somme est au plus la somme des valeurs absolues : $\lvert x'_i - y_i \rvert \leq d \displaystyle\sum_{j \to i} \dfrac{\lvert x_j - y_j \rvert}{L_j}$.
- [4] On additionne sur tous les nœuds $i$. Le nœud $j$ apparaît une fois par lien sortant, donc $L_j$ fois.
- [4] Ses $L_j$ parts de $\dfrac{\lvert x_j - y_j \rvert}{L_j}$ redonnent $\lvert x_j - y_j \rvert$.
- [1] Il reste :

  $$E_{k+1} \leq d \sum_j \lvert x_j - y_j \rvert = d\,E_k$$

::::

**Conclusion.** À chaque étape, l'écart est multiplié par $d$ au plus. Donc $E_k \leq d^k E_0$, sans unité.

:::

2. **90 étapes.** On veut $2 \times 0{,}85^k \leq 10^{-6}$. On prend le logarithme : $k \geq \dfrac{\ln(5 \times 10^{-7})}{\ln 0{,}85} = 89{,}3$.

3. **21 étapes, puis 1 444.** Plus $d$ est proche de 1, plus les liens comptent, et plus le calcul est long.

4. **Non**, cette borne ne contient pas $N$. Un graphe mille fois plus grand demande le même nombre d'étapes. Chaque étape, elle, coûte mille fois plus. On peut donc prévoir la durée totale à partir d'une seule étape mesurée.

![L'écart garanti en fonction du nombre d'étapes, pour trois amortissements : une droite descend vite pour 0,5, moins vite pour 0,85, presque pas pour 0,99](img/preg-ex-ecart.svg)

**Sur le graphe.**

- **Axe vertical.** Chaque trait divise l'écart par 100.
- **Droite verte.** Avec 0,5, l'écart passe sous un millionième à l'étape 21.
- **Droite bleue.** Avec 0,85, il faut 90 étapes.
- **Interprétation.** Sur cette échelle, une suite géométrique donne une droite. Sa pente dépend seulement de $d$.

```python run
from math import ceil, log


def enough_steps(damping, start=2.0, goal=1e-6):
    return ceil(log(goal / start) / log(damping))


for damping in (0.5, 0.85, 0.99):
    text = str(damping).replace(".", ",")
    print(f"d = {text} : {enough_steps(damping)} étapes suffisent")

LINKS = {0: [1, 2], 1: [2], 2: [0], 3: [2]}


def step(score, damping):
    new = [(1 - damping) / len(LINKS)] * len(LINKS)
    for node, targets in LINKS.items():
        for target in targets:
            new[target] += damping * score[node] / len(targets)
    return new


final = [0.25] * 4
for _ in range(500):
    final = step(final, 0.85)
score, worst = [1.0, 0, 0, 0], 0.0
for _ in range(20):
    before = sum(abs(a - b) for a, b in zip(score, final))
    score = step(score, 0.85)
    after = sum(abs(a - b) for a, b in zip(score, final))
    worst = max(worst, after / before)
print("plus grand rapport observé :", f"{worst:.2f}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un amortissement $d$ et une précision voulue.
- **Méthode.** On majore l'écart : $E_k \leq 2\,d^k$.
- **Résultat.** 90 étapes pour $d = 0{,}85$ et un millionième.
- **Interprétation.** La borne est prudente : un vrai graphe s'arrête souvent avant.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait un nœud pendant une grande étape ?
2. Quand le calcul s'arrête-t-il ?
3. Quelle part de liens coupe-t-on au hasard avec 10 serveurs ?
4. À quoi sert un combineur ?
5. Une question porte sur un seul nœud. Quel cours donne le bon outil ?

**Solution**

1. **Il lit, calcule, envoie, puis s'endort s'il a fini.** À revoir : [La grande étape](#la-grande-etape).
2. **Quand tous dorment et que plus rien ne circule.** À revoir : [La grande étape](#la-grande-etape).
3. **90 %.** À revoir : [Couper au hasard](#couper-au-hasard).
4. **À réunir plusieurs messages en un seul, avant le réseau.** À revoir : [Exercice 5](#exercice-5-la-celebrite).
5. **Les bases orientées graphe.** À revoir : [bases orientées graphe](bases-orientees-graphe.md).

## L'essentiel

- On écrit le programme d'un nœud, et tous l'exécutent.
- On avance par grandes étapes, avec une barrière.
- Le plus lent donne le rythme.
- Un bon découpage suit les vrais groupes.
- Un grand serveur bat souvent dix petits.
- Trois formules :
  - $\boldsymbol{f = 1 - 1/P}$ pour les liens coupés au hasard
  - $\boldsymbol{t = V / (P\,D)}$ pour le réseau d'une étape
  - $\boldsymbol{E_k \leq d^k\,E_0}$ pour l'écart du PageRank
- Image mentale : la rumeur qui passe d'ami en ami.

# Récapitulatif / antisèche

| Situation | Bon réflexe |
|---|---|
| Le graphe tient sur une machine | rester sur une machine |
| Trop de messages | découper selon les groupes, ajouter un combineur |
| Un serveur traîne | chercher le nœud le plus chargé |
| La somme des notes baisse | traiter les impasses |
| Calcul de plusieurs heures | des points de reprise |
| Une question sur un seul nœud | une base orientée graphe |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Real.10.
- [Google Research, *Pregel: A System for Large-Scale Graph Processing* (2010)](https://research.google/pubs/pregel-a-system-for-large-scale-graph-processing/) : l'article d'origine, en anglais.
- [Université Stanford, *The PageRank Citation Ranking*](http://ilpubs.stanford.edu:8090/422/) : le classement, l'amortissement et les impasses, en anglais.
- [D. Easley et J. Kleinberg, université Cornell, *Networks, Crowds, and Markets*, chapitre 14](https://www.cs.cornell.edu/home/kleinber/networks-book/networks-book-ch14.pdf) : une explication pas à pas, en anglais.
- [F. Bourse, M. Lelarge et M. Vojnovic, *Balanced Graph Edge Partition* (2014)](https://www.di.ens.fr/~fbourse/publications/BGEP.pdf) : ce que coûte un découpage au hasard, en anglais.
- [J. Gonzalez et autres, *PowerGraph* (2012)](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-167.pdf) : le découpage au hasard et les nœuds célèbres, en anglais.
- [J. Leskovec, A. Rajaraman et J. Ullman, *Mining of Massive Datasets*](http://www.mmds.org/) : le livre complet et gratuit, en anglais.

## Vidéos et liens

- [Documentation de Spark GraphX](https://spark.apache.org/docs/latest/graphx-programming-guide.html) : une version de Pregel à essayer, en anglais.
- [Vidéos : PageRank expliqué pas à pas (YouTube)](https://www.youtube.com/results?search_query=pagerank+explication+francais)
