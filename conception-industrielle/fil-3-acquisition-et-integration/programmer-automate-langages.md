---
id: Timmy-IND-ACQ-APIL-001
titre: Programmer un automate, des entrées aux sorties
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, automatisme, automate, langage-ladder, texte-structure, capteur-4-20-ma]
metiers: [Acquisition de moyens industriels, Automatisme, Maintenance, Méthodes]
ordre: 18
resume: Un automate refait sa ronde cent fois par seconde, relit tout son programme et ne se souvient que de ce qu'on lui demande de retenir. Le cours apprend à lister les entrées et les sorties, à choisir un langage, à garder un ordre en mémoire, à compter une pièce une seule fois, à lire un capteur analogique et à repérer un fil coupé.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme IEC 61131-3 (langages de programmation des automates), édition 2025** · **Vient de** : [Automatismes d'une machine](automatismes-grafcet-modes-marche.md), [Capteurs et mesure](../../physique/fil-5-electricite-signaux/capteurs-mesure.md) · **Sert à** : [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md), [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.08 « Ingénierie des systèmes cyberphysiques » (systèmes automatisés industriels, mise en œuvre d'un système de commande)

**À la fin de ce cours, vous saurez :**

- classer les signaux d'une machine et leur donner un type (exercice 1) ;
- garder un ordre en mémoire, avec un arrêt prioritaire (exercices 2 et 5) ;
- convertir un signal de 4 à 20 mA et repérer un fil coupé (exercice 3) ;
- compter des pièces sans en oublier ni en inventer (exercice 4) ;
- vérifier une condition et régler un filtre (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Le cours précédent, [Automatismes d'une machine](automatismes-grafcet-modes-marche.md), dit **ce que** la machine doit faire. Celui-ci dit comment l'automate le fait. Les fonctions qui protègent les personnes ont leurs propres circuits et leurs propres règles.

# Ce que la méthode représente

## Le gardien fait sa ronde

La nuit, un gardien fait le tour d'un musée. Il note sur son carnet quelles portes sont ouvertes. De retour au bureau, il lit le carnet et décide. Puis il appuie sur les bons interrupteurs. Et il repart.

Si une porte s'ouvre juste après son passage, il ne le sait pas. Son carnet dit « fermée ». Il le découvrira au tour suivant.

Un **automate programmable industriel** (API) travaille ainsi. Il copie toutes les entrées dans sa mémoire, exécute le programme avec cette copie, puis envoie toutes les sorties. Un tour s'appelle un **cycle** et dure quelques millisecondes.

![Ronde de l'automate en trois temps : lire les entrées et les copier, calculer tout le programme avec la copie, écrire les sorties ; puis recommencer, ici toutes les 10 millisecondes](img/api-ronde.svg)

**Sur le schéma.**

- **Lire.** Les entrées sont photographiées toutes ensemble. Cette copie s'appelle l'**image des entrées**.
- **Calculer.** Le programme ne regarde jamais le capteur, seulement la copie.
- **Écrire.** Les sorties partent toutes ensemble, à la fin.
- **Interprétation.** Pendant un tour, rien ne change sous les yeux du programme. C'est ce qui le rend prévisible.

::: facile
L'automate fait une ronde.
Il note l'état des capteurs.
Il décide avec ses notes.
Il donne ses ordres.
Puis il recommence, 100 fois par seconde.
:::

## Un programme relu en entier à chaque tour

Une recette de cuisine se lit une fois, ligne après ligne. Un programme d'automate se relit **en entier, à chaque tour**. « Si le carton est là, ajouter 1 » s'exécute donc 60 fois pendant que le carton passe.

Deux conséquences surprennent les débutants :

- ce que l'on ne garde pas en mémoire est oublié au tour suivant ;
- ce que l'on écrit deux fois dans le même tour ne garde que la **dernière** valeur.

::: facile
Le programme est relu à chaque tour.
Il retient seulement ce que l'on met en mémoire.
La dernière ligne écrite gagne.
:::

## Plusieurs écritures pour une même idée

La norme IEC 61131-3 décrit plusieurs langages. Ils savent dire les mêmes choses, à des lecteurs différents.

| Langage | Ressemble à | Quand il aide | Quand il gêne |
|---|---|---|---|
| **LD**, schéma à contacts (*ladder*) | un schéma électrique | conditions simples, dépannage de nuit | longs calculs |
| **FBD**, blocs reliés | un schéma de traitement du signal | mesures, régulation | suites d'étapes |
| **ST**, texte structuré | un programme informatique | calculs, tableaux, comptages | lecteur non formé |
| **SFC**, suite d'étapes | un Grafcet | cycle de la machine | conditions permanentes |

Un vrai programme les mélange : le cycle en SFC, les conditions en LD, les calculs en ST. Une liste d'instructions, le langage IL, figure encore dans d'anciennes machines. Le sommaire de l'édition 2025 de la norme ne la contient plus.

::: facile
Il existe plusieurs langages.
Le premier ressemble à un schéma électrique.
Un autre ressemble à du texte.
On choisit celui que le dépanneur sait lire.
:::

> **À retenir** : lire, calculer, écrire, et recommencer. Tout ce qui doit durer plus d'un tour se met en mémoire, exprès.

# Les règles et les outils

## Règle 1 : donner un nom et un type à chaque signal

Cette règle évite le programme où personne ne sait plus ce que fait l'entrée numéro 5.

On remplit un tableau avant d'écrire la première ligne :

| Nom | Adresse | Type | Vaut 1, ou mesure… | Si le fil est coupé |
|---|---|---|---|---|
| `dcy` | `%IX0.0` | `BOOL` | on appuie sur Départ | 0 : pas de départ |
| `ar_ok` | `%IX0.1` | `BOOL` | le bouton d'arrêt est **relâché** | 0 : arrêt |
| `cel` | `%IX0.2` | `BOOL` | un carton coupe le faisceau | 0 : carton non vu |
| `i_poids` | `%IW2` | `INT` | courant de la balance, en µA | 0 : défaut signalé |
| `CONVOYEUR` | `%QX0.0` | `BOOL` | le moteur tourne | le moteur s'arrête |
| `compte` | mémoire | `INT` | nombre de cartons | sans objet |

- `%I` désigne une entrée, `%Q` une sortie, `%M` une mémoire. La suite dépend du constructeur.
- `BOOL` vaut 0 ou 1. `INT` est un entier, `REAL` un nombre à virgule, `TIME` une durée, écrite `T#3s`.

Dans le programme, on n'écrit que les **noms**. Si l'on déplace un fil, on change une ligne du tableau, et rien d'autre.

## Règle 2 : câbler l'arrêt pour qu'un fil coupé arrête

Cette règle évite le bouton d'arrêt qui ne répond plus, et que l'on découvre le jour où l'on en a besoin.

Un bouton a l'un de ces deux contacts :

- **NO**, normalement ouvert : le courant passe quand on appuie ;
- **NF**, normalement fermé : le courant passe tant que l'on n'appuie **pas**.

| | On n'appuie pas | On appuie | Fil coupé |
|---|---|---|---|
| départ, contact NO | 0 | 1 | 0 : ne démarre pas |
| arrêt, contact NO | 0 | 1 | 0 : **ne s'arrête plus** |
| arrêt, contact NF | 1 | 0 | 0 : s'arrête |

On choisit donc NO pour le départ et NF pour l'arrêt. L'entrée d'arrêt vaut 1 quand tout va bien. Son nom doit le dire : `ar_ok`, pas `arret`.

Cela vaut pour l'arrêt de production. L'arrêt d'urgence coupe l'énergie par un [circuit séparé](fiabilite-commandes-securite.md).

## Règle 3 : garder un ordre en mémoire, arrêt prioritaire

Cette règle évite la machine qui ne tourne que tant que l'on garde le doigt sur le bouton.

On appuie une demi-seconde, et le convoyeur doit tourner une heure. La sortie se maintient elle-même : c'est l'**auto-maintien**. On écrit, avec $m$ la mémoire de marche :

$$m_k = (d_k \text{ ou } m_{k-1}) \text{ et } a_k$$

- $m_k$ : la marche au tour $k$ ; $m_{k-1}$, celle du tour précédent ;
- $d_k$ : le bouton de départ ;
- $a_k$ : l'arrêt relâché (1 quand tout va bien).

![Schéma à contacts de l'auto-maintien : le contact dcy et le contact marche sont en parallèle, suivis en série du contact ar_ok, puis de la bobine marche](img/api-maintien.svg)

**Sur le schéma.**

- **Deux branches en parallèle.** Un **ou** : départ, ou déjà en marche.
- **Contact en série.** Un **et** : rien ne passe si l'arrêt n'est pas relâché.
- **Bobine à droite.** Le résultat, gardé pour le tour suivant.
- **Interprétation.** Le contact `ar_ok` est placé après le croisement. Il coupe donc les deux branches : l'arrêt gagne toujours.

::: demonstration L'auto-maintien garde l'ordre, et l'arrêt est prioritaire

**Données.** La règle $m_k = (d_k \text{ ou } m_{k-1}) \text{ et } a_k$, où chaque valeur est 0 ou 1.

**On cherche.** La valeur de $m_k$ selon les deux boutons.

**Raisonnement.** Raisonnement par disjonction de cas, sur l'arrêt puis sur le départ.

**Étape 1, on arrête.** Si $a_k = 0$, l'expression « … et 0 » vaut 0. Donc $m_k = 0$, même si l'on appuie aussi sur Départ.

**Étape 2, on démarre.** Si $a_k = 1$ et $d_k = 1$, la parenthèse vaut 1, donc $m_k = 1$.

**Étape 3, on ne touche à rien.** Si $a_k = 1$ et $d_k = 0$, la parenthèse vaut $m_{k-1}$. Donc $m_k = m_{k-1}$ : l'état ne change pas.

**Conclusion.** La mémoire passe à 1 au départ, y reste, et retombe à 0 dès que l'arrêt est demandé ou que son fil est coupé. C'est un état logique, sans unité.

**Source.** [Lesson 19, *PLC Programming Techniques*, Southern Illinois University, cours ET 438b (en anglais), exemple du démarreur à trois fils](https://www.engr.siu.edu/staff/spezia/NewWeb438B/Lecture%20Notes/Lesson%2019_et438b.pdf)

:::

Après une coupure de courant, $m$ doit valoir 0 : la machine attend un nouvel ordre. On règle donc cette mémoire comme **non conservée**.

## Règle 4 : compter des fronts, pas des tours

Cette règle évite le compteur qui annonce 60 cartons quand il en passe un.

Le carton reste longtemps devant la cellule, par rapport à un tour. Il faut réagir au **changement**, de 0 à 1. On l'appelle un **front montant** :

$$f_k = s_k \text{ et non } s_{k-1}$$

- $s_k$ : le signal du capteur au tour $k$ ;
- $f_k$ : le front, qui vaut 1 pendant un seul tour.

![Chronogramme : deux cartons passent devant la cellule ; le signal reste à 1 pendant six puis cinq tours ; le front ne vaut 1 qu'au premier tour de chaque passage ; sans front on compte 11, avec front on compte 2](img/api-front.svg)

**Sur le schéma.**

- **Ligne du haut.** Le signal de la cellule, relevé à chaque tour.
- **Ligne du bas.** Le front : une impulsion par carton.
- **Interprétation.** Compter le signal donne 11. Compter les fronts donne 2, le bon résultat.

::: demonstration Un carton donne exactement un front

**Données.** Avant le carton, le signal vaut 0. Il vaut 1 aux tours $i$, $i+1$, …, $j$, puis revient à 0.

**On cherche.** Le nombre de tours où $f_k = 1$.

**Raisonnement.** Raisonnement par disjonction de cas, tour par tour.

**Étape 1, le premier tour.** Au tour $i$, on a $s_i = 1$ et $s_{i-1} = 0$. Donc $f_i = 1$.

**Étape 2, les tours suivants.** De $i+1$ à $j$, le signal valait déjà 1 au tour d'avant. Donc $f_k = 0$.

**Étape 3, hors du passage.** Quand $s_k = 0$, l'expression « 0 et … » vaut 0.

**Conclusion.** Un seul tour donne $f_k = 1$. Le compteur augmente de 1 par carton, quel que soit le temps de passage, à condition que le signal dure plus d'un tour.

**Source.** [Lesson 19, *PLC Programming Techniques*, Southern Illinois University, cours ET 438b (en anglais), instruction « One Shot »](https://www.engr.siu.edu/staff/spezia/NewWeb438B/Lecture%20Notes/Lesson%2019_et438b.pdf)

:::

Le vide entre deux cartons doit durer plus d'un tour, lui aussi. Sinon, l'automate voit un seul long carton.

## Règle 5 : lire un capteur de 4 à 20 mA

Cette règle évite de lire « 0 kg » alors que la balance est débranchée.

Beaucoup de capteurs envoient un courant : 4 mA pour le bas de l'échelle, 20 mA pour le haut. On remonte à la grandeur par une proportion :

$$x = x_{\min} + \frac{I - 4}{16} \, (x_{\max} - x_{\min})$$

- $x$ : la grandeur mesurée, entre $x_{\min}$ et $x_{\max}$ ;
- $I$ : le courant, en mA ;
- 16 : l'écart entre 4 et 20 mA.

![Droite de conversion d'une balance de 0 à 40 kg : 4 mA pour 0 kg, 8,8 mA pour 12 kg, 20 mA pour 40 kg ; sous 3,6 mA, une zone rouge signale un défaut](img/api-courant.svg)

**Ce que cela représente.**

- **Données.** Une balance de 0 à 40 kg envoie 8,8 mA.
- **Résultat.** $x = \dfrac{8{,}8 - 4}{16} \times 40 = 12$ kg.
- **Interprétation.** Un tapis vide donne 4 mA, un fil coupé donne 0. On peut enfin distinguer « rien » de « en panne ».

Le programme teste donc le courant **avant** de convertir. Sous un seuil placé un peu plus bas que 4 mA, par exemple 3,6 mA, il signale un défaut au lieu d'afficher un poids.

## Règle 6 : écrire chaque sortie à un seul endroit

Cette règle évite la vanne qui « ne marche qu'un jour sur deux ».

Si deux lignes écrivent la même sortie, la dernière efface la première. Le programme est juste à chaque ligne, et faux au total.

On calcule d'abord des mémoires intermédiaires : `marche_auto`, `marche_manuelle`, `defaut`. Puis une seule ligne, à la fin, commande la sortie :

```text
CONVOYEUR := (marche_auto OR marche_manuelle) AND NOT defaut;
```

Quand le moteur ne tourne pas, le dépanneur lit cette ligne et voit lequel des trois mots le bloque.

## Règle 7 : vérifier les conditions par une table

Cette règle évite les parenthèses oubliées.

Dans un texte, `AND` est calculé avant `OR`, comme la multiplication avant l'addition. Ces deux lignes ne disent pas la même chose :

| `dcy` | `m` | `ar_ok` | `(dcy OR m) AND ar_ok` | `dcy OR m AND ar_ok` |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | **0** | **1** |

Sur la dernière ligne, on appuie sur Départ pendant que l'arrêt est demandé. La seconde écriture démarre la machine.

Une condition à $n$ entrées a $2^n$ lignes. À 3 entrées, 8 lignes s'essaient à la main. À 10 entrées, il y en a 1 024 : on découpe la condition en morceaux.

## Règle 8 : surveiller ce qui n'arrive pas

Cette règle évite la machine arrêtée sans aucun message.

Chaque ordre attend une réponse. Un bloc `TON` compte le temps : sa sortie passe à 1 si son entrée est restée à 1 pendant la durée réglée.

- **Mouvement trop long.** Le vérin est commandé, le capteur ne répond pas en 2 s : « vérin 3 non sorti ».
- **Attente trop longue.** Aucun carton depuis 30 s : « attente d'un carton ».
- **Capteurs contradictoires.** « Ouvert » et « fermé » valent 1 ensemble : l'un des deux est faux.

## Règle 9 : livrer un programme que l'on peut reprendre

Cette règle évite de racheter le programme de sa propre machine.

À la réception, on demande :

1. le programme **source**, avec ses commentaires, et pas seulement celui qui tourne ;
2. le tableau des entrées et des sorties à jour ;
3. les mots de passe et les droits de modification ;
4. la version du logiciel qui ouvre le fichier ;
5. une sauvegarde restaurée devant nous, sur un automate vide.

Ensuite, chaque modification laisse une trace : la date, l'auteur, la raison et la version. Le cours [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md) explique qui peut se brancher, et comment.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| API | automate programmable industriel | dans l'armoire |
| Cycle, $t_a$ | un tour : lire, calculer, écrire | 10 ms |
| Image des entrées | copie des entrées, faite au début du tour | le carnet du gardien |
| NO, NF | contact normalement ouvert, normalement fermé | départ, arrêt |
| Auto-maintien | une sortie qui se garde elle-même à 1 | `marche` |
| Front montant | passage de 0 à 1 | un carton arrive |
| $I$ | courant d'un capteur analogique (mA) | 8,8 mA |
| `TON` | bloc qui retarde le passage à 1 | alarme après 2 s |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Capteurs<br/>et mesure"] --> C["Programme<br/>de l'automate"]
    B["Grafcet et<br/>modes"] --> C
    C --> D["Essais de<br/>réception"]
    C --> E["Réseau et<br/>cybersécurité"]
    F["Circuit de<br/>sécurité"] -.-> C
```

Le [Grafcet](automatismes-grafcet-modes-marche.md) dit la suite des gestes, et le programme la réalise. Le trait en pointillé vient du circuit de sécurité : il **informe** le programme, sans dépendre de lui.

Le même cours calcule le retard de l'automate, entre un et deux tours. Ici, on s'occupe de ce qui se passe **pendant** ces tours.

# Exemple travaillé

AeroRive fait défiler des cartons sur un convoyeur, à 0,4 m/s. Un carton mesure 240 mm. Au douzième, le convoyeur s'arrête et un voyant s'allume. L'automate fait un tour en 10 ms.

**Étape 1, lister.** Quatre entrées : `dcy`, `ar_ok` (contact NF), `cel`, la cellule, et `raz`, le bouton qui remet le compteur à zéro. Deux sorties : `CONVOYEUR` et `VOYANT_LOT`.

**Étape 2, estimer le nombre de tours.** Un carton reste $240/0{,}4 = 600$ ms devant la cellule, soit **60 tours**. Sans front, le compteur atteindrait 12 en 120 ms, au premier carton.

**Étape 3, écrire.** Chaque ligne suit une règle :

```text
front     := cel AND NOT cel_avant;               (* règle 4 *)
cel_avant := cel;

IF raz THEN
    compte := 0;
ELSIF front THEN
    compte := compte + 1;
END_IF;

lot_fini   := compte >= 12;
marche     := (dcy OR marche) AND ar_ok AND NOT lot_fini;  (* 3 *)

CONVOYEUR  := marche;                             (* règle 6 *)
VOYANT_LOT := lot_fini;
```

**Étape 4, vérifier l'ordre des lignes.** `cel_avant` est mis à jour **après** le calcul du front. Dans l'autre sens, les deux valeurs seraient toujours égales, et le front ne vaudrait jamais 1.

**Étape 5, essayer à la main.**

| Essai | Ce que l'on attend |
|---|---|
| on débranche le fil de `ar_ok` | le convoyeur s'arrête |
| on appuie sur `dcy` et sur l'arrêt ensemble | il ne démarre pas |
| on laisse la main devant la cellule | le compteur augmente de 1, pas plus |
| on coupe le courant, puis on le remet | il reste arrêté |
| lot fini, on appuie sur `dcy` | il refuse, tant que l'on n'a pas fait `raz` |

**Ce que cela représente.**

- **Données.** 60 tours par carton, 12 cartons par lot.
- **Résultat.** La cellule vaut 1 pendant $12 \times 60 = 720$ tours, et le front pendant 12 tours seulement.
- **Interprétation.** Les cinq essais prennent dix minutes. Chacun correspond à une panne ou à un geste qui arrivera un jour.

Ce programme joue le rôle de l'automate. Il compte les cartons de deux façons :

```python run
CYCLE = 10            # ms
PRESENT = 60          # tours devant la cellule
GAP = 40              # tours entre deux cartons


def cell(scan):
    """Image de la cellule : 1 quand un carton passe."""
    return scan % (PRESENT + GAP) < PRESENT


running = False
before = False
scans_seen = boxes = 0
scan = 0
while boxes < 12:
    start = scan == 0         # bouton pressé un seul tour
    stop_ok = True
    signal = cell(scan)
    edge = signal and not before
    before = signal
    running = (start or running) and stop_ok
    if running:
        scans_seen += signal
        boxes += edge
    scan += 1

print(f"sans front : {scans_seen}")
print(f"avec front : {boxes}")
seconds = f"{scan * CYCLE / 1000:.1f}".replace(".", ",")
print(f"douzième carton vu après {seconds} s")
```

Le programme s'arrête à l'arrivée du douzième carton : la cellule a déjà été vue à 1 pendant 11 passages complets, plus un tour.

# Pièges classiques

> **Piège classique** : croire que le programme attend.
>
> **Copie fautive.** « La ligne 3 attend que le vérin soit sorti, puis on passe à la ligne 4. »
>
> **Diagnostic.** Rien n'attend. Toutes les lignes sont exécutées à chaque tour.
>
> **Correction.** On garde l'étape en cours en mémoire, avec un Grafcet.

> **Piège n°2** : compter sans front.
>
> **Copie fautive.** « Si `cel` vaut 1, j'ajoute 1. »
>
> **Diagnostic.** Un carton reste 60 tours : on compte 60.
>
> **Correction.** On compte le passage de 0 à 1.

> **Piège n°3** : câbler l'arrêt avec un contact ouvert.
>
> **Copie fautive.** « Le bouton d'arrêt marche, je l'ai essayé. »
>
> **Diagnostic.** Il marche tant que le fil est entier. Un fil coupé ressemble à « personne n'appuie ».
>
> **Correction.** Contact fermé au repos, et l'on essaie aussi en débranchant le fil.

> **Piège n°4** : écrire deux fois la même sortie.
>
> **Copie fautive.** « Une ligne pour le mode automatique, une autre pour le mode manuel. »
>
> **Diagnostic.** En automatique, la ligne du manuel écrit 0 juste après.
>
> **Correction.** Une mémoire par mode, une seule ligne pour la sortie.

> **Piège n°5** : confier la protection d'une personne au programme.
>
> **Copie fautive.** « La porte est ouverte, donc le programme arrête la lame. »
>
> **Diagnostic.** Une sortie collée ou une modification de la veille suffit à l'en empêcher.
>
> **Correction.** Un [circuit de sécurité](fiabilite-commandes-securite.md) coupe l'énergie. Le programme affiche la raison.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le portail du parking

**Difficulté : 1/5**

Un portail a une télécommande, une cellule qui voit les voitures, deux fins de course, un moteur à deux sens, un voyant et un compteur de passages. La durée d'ouverture se règle.

1. Classer : entrée, sortie ou mémoire.
2. Donner un type à chacun : `BOOL`, `INT` ou `TIME`.
3. La cellule empêche le portail de se fermer sur une voiture. Que doit valoir son signal quand son fil est coupé ?

**Solution**

| Signal | Nature | Type |
|---|---|---|
| télécommande, cellule, deux fins de course | entrées | `BOOL` |
| ouvrir, fermer, voyant | sorties | `BOOL` |
| compteur de passages | mémoire | `INT` |
| durée d'ouverture | mémoire réglable | `TIME` |

3. Il vaut 0 quand le fil est coupé. Ce **0** doit donc vouloir dire « voiture présente ». Le portail reste ouvert, et quelqu'un signale la panne.

**À retenir.** Un moteur à deux sens demande deux sorties. On interdit de les commander ensemble.

## Exercice 2 — Huit tours à la main

**Difficulté : 2/5**

On suit $m_k = (d_k \text{ ou } m_{k-1}) \text{ et } a_k$ pendant huit tours. Au départ, $m_0 = 0$.

| Tour | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| départ $d$ | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| arrêt relâché $a$ | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

1. Compléter la ligne $m$.
2. Que se passe-t-il au tour 6 ?
3. Refaire avec $m_k = d_k \text{ ou } (m_{k-1} \text{ et } a_k)$. Où est le danger ?

**Solution**

| Tour | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| arrêt prioritaire | 0 | 1 | 1 | 1 | 0 | **0** | 0 | 0 |
| départ prioritaire | 0 | 1 | 1 | 1 | 0 | **1** | 1 | 1 |

2. On appuie sur Départ pendant que l'arrêt est demandé. La machine reste arrêtée.

3. Avec la seconde écriture, elle démarre au tour 6, puis elle continue au tour 7. L'arrêt était pourtant demandé.

![Exercice 2 : chronogramme sur huit tours ; avec l'arrêt prioritaire la marche va du tour 2 au tour 4 ; avec le départ prioritaire elle reprend au tour 6 alors que l'arrêt est demandé](img/api-ex-tours.svg)

**À retenir.** Une parenthèse déplacée suffit à changer la priorité. Le cas « les deux boutons ensemble » s'essaie toujours.

## Exercice 3 — Le capteur de pression

**Difficulté : 2/5**

Un capteur mesure de 0 à 10 bar et envoie de 4 à 20 mA.

1. Quelle pression correspond à 11,2 mA ?
2. Quel courant attend-on à 6 bar ?
3. L'automate lit 2 mA. Que donne la formule ? Que faut-il afficher ?
4. Le capteur est remplacé par un modèle de 0 à 16 bar, sans toucher au programme. La pression vaut 8 bar. Qu'affiche l'écran ?

**Solution**

1. $p = \dfrac{11{,}2 - 4}{16} \times 10 = 4{,}5$ bar.

2. $I = 4 + 16 \times \dfrac{6}{10} = 13{,}6$ mA.

3. La formule donne $-1{,}25$ bar, ce qui n'a pas de sens. Le courant est sous 4 mA : on affiche « **capteur en défaut** », et la machine prend l'état prévu dans ce cas.

4. Le nouveau capteur envoie $4 + 16 \times 8/16 = 12$ mA. Le programme croit à un capteur de 10 bar et affiche **5 bar**. L'écart est de 3 bar, sans aucune alarme.

**À retenir.** Un courant trop faible se détecte. Une mauvaise échelle ne se détecte pas : on vérifie un point connu après chaque remplacement.

## Exercice 4 — Des étiquettes qui disparaissent

**Difficulté : 3/5**

Un convoyeur avance à 0,5 m/s. L'automate fait un tour en 20 ms. La cellule voit des boîtes de 200 mm de long, puis des étiquettes de 15 mm.

1. Pendant combien de tours une boîte est-elle vue ? Que donne un compteur sans front ?
2. Une étiquette est-elle toujours vue ?
3. On double la vitesse. Quelle part des étiquettes est vue ?
4. Quel vide minimal faut-il entre deux boîtes, à 0,5 m/s ?
5. Une boîte déformée fait clignoter la cellule : 1, 0, puis 1. Que compte l'automate ? Proposer un remède.

**Solution**

1. La boîte reste $200/500 = 0{,}4$ s, soit $400/20 = 20$ tours. Sans front, on compte **20** au lieu de 1.

2. L'étiquette reste $15/500 = 0{,}03$ s, soit 30 ms. C'est plus qu'un tour de 20 ms : elle est **toujours vue**.

3. À 1 m/s, elle reste 15 ms. Une lecture tombe dans cet intervalle 15 fois sur 20 : on en voit **75 %**.

4. Le vide doit durer plus de 20 ms, donc mesurer plus de $0{,}5 \times 20 = 10$ mm.

5. Il compte **2**, car il voit deux fronts. On peut accepter le retour à 0 seulement s'il dure 60 ms, par exemple, avec un bloc de temporisation. Le vide entre deux boîtes doit alors durer plus longtemps que ce délai.

**À retenir.** Le front règle le comptage, pas la vitesse. Un signal plus court qu'un tour demande une entrée rapide.

## Exercice 5 — La pompe qui ne démarre pas

**Difficulté : 3/5**

Un fournisseur livre ces lignes pour une pompe. Le bouton d'arrêt a un contact NO, et `manuel` vaut 0 en mode automatique.

```text
pompe := dcy OR pompe AND NOT arret;
IF pompe THEN
    demarrages := demarrages + 1;
END_IF;
pompe := manuel;
```

1. Pourquoi la pompe ne tourne-t-elle jamais en automatique ?
2. Relever trois autres défauts.
3. Écrire un programme corrigé. La pompe doit aussi s'arrêter si la cuve est vide : `niveau_ok` vaut alors 0.

**Solution**

1. La dernière ligne écrit `manuel`, donc 0, à chaque tour. Elle efface le résultat de la première.

2. Trois autres défauts :

   - `AND` passe avant `OR` : le départ est prioritaire sur l'arrêt ;
   - le contact d'arrêt est ouvert au repos : un fil coupé empêche d'arrêter ;
   - `demarrages` augmente à chaque tour, pas à chaque démarrage.

3. On sépare les modes, et l'on écrit la sortie une fois :

```text
auto  := (dcy OR auto) AND ar_ok AND niveau_ok;
main  := manuel AND ar_ok AND niveau_ok;
POMPE := auto OR main;

IF POMPE AND NOT pompe_avant THEN
    demarrages := demarrages + 1;
END_IF;
pompe_avant := POMPE;
```

**À retenir.** Quatre défauts en cinq lignes, et aucun message d'erreur. Le logiciel vérifie l'orthographe, pas l'intention.

## Exercice 6 — Deux capteurs sur trois

**Difficulté : 4/5**

Un four a trois thermostats, `a`, `b` et `c`. Chacun vaut 1 si le four est assez chaud. Un seul peut tomber en panne sans que l'on s'en aperçoive. On décide « chaud » si **au moins deux** valent 1.

1. Écrire la table et compter les lignes à 1.
2. Montrer que `a·b + b·c + a·c` convient. Le point veut dire **et**, le plus veut dire **ou**.
3. Le thermostat `a` reste bloqué à 1. Que devient la condition ? Et s'il reste bloqué à 0 ?
4. Que faut-il ajouter pour ne pas rester longtemps avec un capteur en panne ?
5. Peut-on s'en servir pour protéger une personne ?

**Solution**

1. Sur $2^3 = 8$ lignes, quatre donnent 1 :

   | `a` | `b` | `c` | chaud |
   |---|---|---|---|
   | 0 | 0 | 0 | 0 |
   | 0 | 0 | 1 | 0 |
   | 0 | 1 | 0 | 0 |
   | 0 | 1 | 1 | **1** |
   | 1 | 0 | 0 | 0 |
   | 1 | 0 | 1 | **1** |
   | 1 | 1 | 0 | **1** |
   | 1 | 1 | 1 | **1** |

2. Chaque produit vaut 1 si deux capteurs précis valent 1. La somme vaut donc 1 dès qu'une paire est à 1, c'est-à-dire dès que deux capteurs au moins valent 1.

3. Bloqué à 1 : il reste `b + c`, un seul des deux suffit. Bloqué à 0 : il reste `b·c`, il faut les deux. Dans les deux cas, si `b` et `c` sont d'accord, la décision reste **juste**.

4. Une alarme « thermostats en désaccord » si les trois valeurs ne sont pas identiques pendant plus d'une minute. Sans elle, la première panne passe inaperçue, et la deuxième trompe le vote.

5. Pas dans un automate ordinaire. Une fonction de sécurité demande un niveau de fiabilité démontré, sur un matériel prévu pour cela.

**À retenir.** Un vote cache une panne. C'est utile à condition de la signaler.

## Exercice 7 — Une balance qui tremble (exercice pivot : la suite géométrique)

**Difficulté : 5/5**

La mesure d'une balance tremble. À chaque tour de 10 ms, le programme lisse la valeur affichée $y$ vers la valeur lue $x$ :

$$y_k = y_{k-1} + \alpha \, (x - y_{k-1})$$

Un carton de 12 kg arrive sur la balance vide. On prend $\alpha = 0{,}1$, avec $y_0 = 0$ et $x = 12$.

**Rappel.** Une suite géométrique est multipliée par le même nombre à chaque pas. Voir le cours [Suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md).

1. On note $e_k = x - y_k$ l'erreur. Montrer que $e_k = (1 - \alpha)\, e_{k-1}$.
2. Quelle part de l'erreur reste-t-il après 10 tours ?
3. Combien de tours faut-il pour passer sous 5 % ? Combien de temps ?
4. Le carton reste 200 ms sur la balance. Quel poids lit-on à la fin ? Quelle valeur de $\alpha$ laisserait 5 % d'erreur ?
5. Une mise à jour porte le tour à 20 ms. Que devient la mesure avec ce nouvel $\alpha$ ?

**Solution**

1. On remplace : $e_k = x - y_{k-1} - \alpha\,(x - y_{k-1}) = (1-\alpha)\,e_{k-1}$. L'erreur est une suite géométrique, donc $e_k = (1-\alpha)^k\, e_0$.

2. $0{,}9^{10} \approx 0{,}35$ : il reste **35 %** de l'erreur.

3. On cherche $0{,}9^k \leq 0{,}05$, donc $k \geq \ln 0{,}05/\ln 0{,}9 \approx 28{,}4$. Il faut **29 tours**, soit 290 ms.

4. En 200 ms, on fait 20 tours. Il reste $0{,}9^{20} \approx 12$ %, et l'on lit $12 \times 0{,}878 \approx 10{,}5$ kg. Pour 5 %, il faut $\alpha = 1 - 0{,}05^{1/20} \approx 0{,}14$.

5. On ne fait plus que 10 tours en 200 ms. Il reste $0{,}86^{10} \approx 22$ % : on lit environ 9,3 kg. **Personne n'a touché à la balance ni au filtre.**

![Exercice 7 : poids affiché en fonction du temps pour un carton de 12 kg ; en 200 ms, alpha 0,1 donne 10,5 kg, alpha 0,14 donne 11,4 kg, et alpha 0,14 avec un tour de 20 ms donne 9,3 kg](img/api-ex-filtre.svg)

**À retenir.** Un filtre lisse et retarde. Son effet dépend de la durée du tour : on l'exécute donc dans une tâche à **période fixe**.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Karim affirme : « Le programme voit le capteur changer dès qu'il change. » Vrai ou faux ? Justifiez.
2. Pourquoi le bouton d'arrêt a-t-il un contact fermé au repos ?
3. Une pièce reste 150 ms devant la cellule, un tour dure 10 ms. Combien compte-t-on sans front ? Avec front ?
4. Une jauge de 0 à 100 % envoie 12 mA. Que vaut la mesure ?
5. Cette question vient du cours sur le Grafcet. Que faut-il pour franchir une transition ?

**Solution**

1. **Faux.** Il lit une copie, faite au début du tour. À revoir : [Le gardien fait sa ronde](#le-gardien-fait-sa-ronde).
2. **Pour qu'un fil coupé arrête la machine**, comme si l'on appuyait. À revoir : [Règle 2](#regle-2-cabler-l-arret-pour-qu-un-fil-coupe-arrete).
3. **15 sans front, 1 avec front.** À revoir : [Règle 4](#regle-4-compter-des-fronts-pas-des-tours).
4. **50 %**, le milieu entre 4 et 20 mA. À revoir : [Règle 5](#regle-5-lire-un-capteur-de-4-a-20-ma).
5. **L'étape d'avant active et la condition vraie.** À revoir : [Automatismes d'une machine](automatismes-grafcet-modes-marche.md).

## L'essentiel

- Lire, calculer, écrire, recommencer. Le programme travaille sur une copie.
- Tout le programme est relu à chaque tour : rien n'attend.
- Départ : contact ouvert. Arrêt : contact fermé, prioritaire.
- L'ordre se garde en mémoire :
  - $\boldsymbol{m_k = (d_k \text{ ou } m_{k-1}) \text{ et } a_k}$
- On compte des fronts, pas des tours.
- Un capteur de 4 à 20 mA distingue zéro et panne :
  - $\boldsymbol{x = x_{\min} + \dfrac{I - 4}{16} \, (x_{\max} - x_{\min})}$
- Une sortie s'écrit à un seul endroit.
- La protection des personnes ne dépend pas de ce programme.
- Image mentale : le gardien, son carnet et sa ronde.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Préparer | tableau : nom, adresse, type, fil coupé | Règle 1 |
| Câbler l'arrêt | contact NF, entrée à 1 au repos | Règle 2 |
| Garder un ordre | `m := (dcy OR m) AND ar_ok` | Règle 3 |
| Compter | `front := s AND NOT s_avant` | Règle 4 |
| Lire une mesure | $(I - 4)/16$ fois l'échelle ; défaut sous 3,6 mA | Règle 5 |
| Éviter les conflits | une seule ligne par sortie | Règle 6 |
| Vérifier une condition | table de $2^n$ lignes | Règle 7 |
| Expliquer un arrêt | temporisation et message | Règle 8 |
| Réceptionner | source, tableau, droits, sauvegarde restaurée | Règle 9 |

# Ressources et liens

## Sources du cours

- [Lesson 18, *Programmable Logic Controllers*, Southern Illinois University, cours ET 438b (en anglais)](https://www.engr.siu.edu/staff/spezia/NewWeb438B/Lecture%20Notes/Lesson%2018_et438b.pdf) : les phases d'un tour et les cartes d'entrées et de sorties.
- [Lesson 19, *PLC Programming Techniques*, même cours (en anglais)](https://www.engr.siu.edu/staff/spezia/NewWeb438B/Lecture%20Notes/Lesson%2019_et438b.pdf) : contacts, auto-maintien d'un moteur, front montant.
- [La norme IEC 61131-3, concepts et notions de base (Éduscol STI)](https://sti.eduscol.education.fr/ressources_pedagogiques/la-norme-iec-61131-3-concepts-et-notions-de-base-langages-de-programmation) : les langages, avec un exemple industriel. Cette page date de 2013.
- [IEC 61131-3:2025 (boutique AFNOR, en anglais)](https://www.boutique.afnor.org/en-gb/standard/iec-6113132025/programmable-controllers-part-3-programming-languages/xs304903/444755) : l'édition en vigueur, payante.

## Vidéos et liens

- [Vidéos : langage ladder et auto-maintien (YouTube)](https://www.youtube.com/results?search_query=automate+langage+ladder+auto-maintien+cours)
- [Vidéos : front montant dans un automate (YouTube)](https://www.youtube.com/results?search_query=automate+front+montant+compteur+cours)
- [Asservissements](../../physique/fil-5-electricite-signaux/asservissements.md) : tenir une valeur constante.
- [Mise en conformité d'une machine en service](mise-en-conformite-machine-en-service.md) : ce qu'une modification du programme peut changer.
