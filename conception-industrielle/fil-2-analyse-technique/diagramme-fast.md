---
id: Timmy-IND-ATE-DFAS-001
titre: Le diagramme FAST
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, fast, fonctions-techniques, solutions-constructives]
ordre: 2
resume: Le diagramme FAST relie une fonction de service aux fonctions techniques qui la réalisent, puis aux solutions constructives qui les matérialisent. On le lit « comment ? » vers la droite, « pourquoi ? » vers la gauche et « quand ? » verticalement. Appliqué à la cellule robotisée de palettisation, il sert à dimensionner le préhenseur à ventouses et à vérifier le temps de cycle.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN), NF EN 12973 (management par la valeur) et NF EN 1325 (vocabulaire du management par la valeur)** · **Vient de** : [De la fonction de service à la fonction technique](analyse-fonctionnelle-interne.md) · **Sert à** : [SADT (Structured Analysis and Design Technique) et IDEF0 (Integration Definition for Function Modeling)](sadt-idef0.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » et niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En formalisant la démarche à accomplir avec des outils pertinents » ; ressources « Ingénierie de construction mécanique » R1.04 et R2.05 (semestres 1 et 2) ; référentiel du métier : NF EN 12973 et NF EN 1325

**À la fin de ce cours, vous saurez :**

- distinguer une fonction technique et une solution (exercice 1) ;
- lire un diagramme FAST dans les deux sens et trouver une case mal placée (exercice 2) ;
- chiffrer une branche : longueur, force, réglage (exercices 3 et 4) ;
- choisir entre deux solutions, puis gagner du temps de cycle (exercices 5 et 6) ;
- vérifier qu'une pièce cassée ne fait pas tomber le carton (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : passer du « quoi » au « comment »

AeroRive a retenu l'offre B de son cahier des charges fonctionnel : un robot polyarticulé, de valeur 2,68 contre 2,51 pour le palettiseur à couches. Le fil 1 disait ce que le produit doit faire. Il faut maintenant dire comment la cellule robotisée le fait.

Le [cours précédent](analyse-fonctionnelle-interne.md) a découpé chaque fonction de service en **fonctions techniques**. Reste à les ranger et à vérifier qu'aucune ne manque. Il faut aussi relier chacune à un composant que l'on peut acheter, régler et contrôler.

Le **diagramme FAST** (Function Analysis System Technique, « technique d'analyse fonctionnelle et systématique ») fait ce travail. C'est un arbre couché, qui se lit de gauche à droite. Il part d'une fonction de service et finit sur des composants.

::: facile
AeroRive a choisi un **robot** pour faire ses palettes.
On sait ce que le robot doit faire.
Il faut maintenant dire **comment** il le fait.
Un **diagramme en arbre** range ces réponses de gauche à droite.
:::

## Fonction de service, fonction technique, solution constructive

Le diagramme range trois sortes de cases, dans cet ordre.

- **Fonction de service.** Ce que le produit fait pour l'utilisateur, prise dans le cahier des charges fonctionnel. La fonction principale (FP1) consiste à constituer des palettes européennes (EUR) à partir des cartons de la ligne 3.
- **Fonction technique (FT).** Une action interne au produit, nécessaire pour réaliser la fonction de service : « saisir le carton », « détecter le carton ».
- **Solution constructive.** Le composant ou le programme qui réalise la fonction technique : un générateur de vide, une butée, un capteur.

La fonction de service ne connaît pas la technologie. La fonction technique, elle, dépend de la solution choisie. Avec un palettiseur à couches, on n'aurait jamais écrit « saisir le carton » : on aurait écrit « pousser une rangée de cartons ».

::: facile
La **fonction de service** dit ce que le client obtient.
La **fonction technique** dit ce que la machine fait à l'intérieur.
La **solution** est la pièce qui fait ce travail.
On lit ces 3 cases de gauche à droite.
:::

## Un arbre qui se lit dans les deux sens

Le diagramme répond à deux questions opposées. Vers la droite, on demande **comment ?** : comment saisir le carton ? En créant le vide. Vers la gauche, on demande **pourquoi ?** : pourquoi créer le vide ? Pour saisir le carton.

Les deux lectures se contrôlent l'une l'autre. Si la réponse au « pourquoi ? » ne tombe pas sur la case de gauche, une fonction est mal placée. On retrouve cette double lecture dans la descente et la remontée du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

![Principe du diagramme FAST : de gauche à droite, une fonction de service (violet), des fonctions techniques (bleu) et des solutions constructives (vert) ; on lit « comment ? » vers la droite, « pourquoi ? » vers la gauche et « quand ? » de haut en bas ; deux solutions séparées par « ou » sont des alternatives](img/fast-principe.svg)

**Sur le schéma.**

- **Case violette.** La fonction de service, à gauche, écrite avec un verbe et un complément.
- **Cases bleues.** Les fonctions techniques, numérotées selon leur rang : la première fonction technique (FT1), ses sous-fonctions FT11 (première) et FT12 (deuxième), puis FT2 (deuxième fonction).
- **Cases vertes.** Les solutions constructives, désignées par un nom, toujours dans la dernière colonne.
- **Flèches bleue et violette.** « Comment ? » se lit vers la droite, « pourquoi ? » vers la gauche.
- **Flèche orange.** « Quand ? » relie deux fonctions de même rang : il faut les deux, FT11 et FT12.
- **Rond orange « ou ».** Il sépare deux solutions possibles pour la même fonction FT2.
- **Interprétation.** Chaque branche se lit comme une chaîne de « comment », de la fonction de service jusqu'au composant.

::: facile
Vers la droite, on se demande **comment** faire.
Vers la gauche, on se demande **pourquoi** le faire.
Les 2 lectures doivent donner la même chaîne.
Une case mal placée se voit tout de suite.
:::

## Quand ce diagramme aide, quand il gêne

| Situation | Le diagramme FAST… | Quoi faire |
|---|---|---|
| On cherche plusieurs solutions | **aide** : chaque « comment ? » ouvre un choix | écrire les solutions séparées par « ou » |
| On explique une machine existante | **aide** : chaque pièce a sa raison | partir des pièces et demander « pourquoi ? » |
| Une pièce va être remplacée | **aide** : on voit quelle fonction est touchée | remonter vers la gauche |
| On veut montrer l'ordre des gestes | **gêne** : il ne donne pas le temps | tracer une frise, comme à la règle 5 |
| On veut montrer l'air, le courant, les cartons qui circulent | **gêne** : il ne montre pas les flux | passer au [cours SADT](sadt-idef0.md) |

::: facile
Ce diagramme répond à **pourquoi** et à **comment**.
Il ne montre pas l'ordre des gestes.
Pour le temps, on trace une frise.
:::

# Les règles et les outils

## Règle 1 : demander « comment ? », puis « pourquoi ? »

Cette règle évite les pièces que personne ne sait justifier. On construit l'arbre en posant « comment ? » à chaque case, jusqu'à obtenir un composant. On le vérifie ensuite en posant « pourquoi ? » de droite à gauche.

- **Une case a un seul parent.** La réponse au « pourquoi ? » est unique : c'est la case de gauche.
- **Une case peut avoir plusieurs enfants.** Il faut souvent plusieurs actions pour en réaliser une.
- **Le niveau se lit dans le numéro.** FT2 (saisir le carton) est la deuxième fonction de premier rang ; FT21 (créer le vide) est la première sous-fonction de FT2.

La profondeur n'est pas fixée. On s'arrête quand la case de droite désigne un composant qu'un fournisseur sait livrer et que l'on sait régler.

## Règle 2 : lire de haut en bas, « et » ou « ou »

Cette règle évite de garder deux solutions sans le dire, ou d'en oublier une. Les cases qui ont le même parent sont empilées.

- **« Et ».** C'est le cas normal : toutes les cases empilées sont nécessaires. Pour saisir le carton, il faut créer le vide **et** maintenir le carton **et** contrôler la prise.
- **« Ou ».** Le mot est écrit sur le trait : une seule case sera retenue. On garde l'autre en pointillés, avec la raison du refus.

**Attention.** On appelle aussi cette lecture verticale « quand ? ». Le mot trompe : il ne parle pas de l'heure. Il veut dire « quand on fait l'une, il faut aussi l'autre ».

Pour manger, il faut prendre l'aliment et le porter à la bouche. Les deux gestes se suivent, mais ils ont la même importance.

L'ordre des gestes se montre sur une frise, à la règle 5.

## Règle 3 : écrire un verbe pour une fonction, un nom pour une solution

Cette règle évite de choisir une solution sans s'en rendre compte. Les cases s'écrivent selon trois règles. L'arbre reste ainsi lisible, et chaque case se vérifie.

- **Une fonction s'écrit avec un verbe à l'infinitif.** « Détecter la présence du carton », jamais « détection » ni « capteur ».
- **Une solution s'écrit avec un nom.** « Butée », « vacuostat », « robot polyarticulé à 4 axes ».
- **Une seule solution par branche terminale.** Si deux composants répondent à une fonction, la fonction est encore trop large : on la découpe.

Appliquées à la fonction FP1 de la cellule, ces règles donnent l'arbre suivant.

![Diagramme FAST de la fonction FP1, constituer des palettes EUR à partir des cartons de la ligne 3 : FT1 (amener le carton en position de prise : convoyeur d'accumulation, butée, capteur de présence), FT2 (saisir le carton : générateur de vide Venturi ou pompe à vide écartée, 4 ventouses de 50 mm, vacuostat), FT3 (déplacer et déposer le carton : robot à 4 axes), FT4 (fournir une palette vide : magasin), FT5 (compter et piloter la palettisation : automate programmable industriel (API), recette par format)](img/fast-fp1.svg)

**Sur le schéma.**

- **Case violette.** FP1, la fonction principale, reprise mot pour mot du cahier des charges fonctionnel.
- **Cinq cases bleues de premier rang.** Amener le carton (FT1), le saisir (FT2), le déplacer et le déposer (FT3), fournir une palette vide (FT4), compter et piloter la palettisation (FT5).
- **Branche FT2.** Saisir le carton demande trois fonctions : créer le vide (FT21), maintenir le carton (FT22), contrôler la prise (FT23).
- **Rond orange « ou ».** Le générateur de vide Venturi est retenu ; la pompe à vide électrique, en gris pointillé, est écartée.
- **Cases vertes.** Neuf solutions retenues, une par branche terminale ; la dernière est l'automate programmable industriel (API), avec sa recette par format.
- **Interprétation.** Chaque solution se justifie par une chaîne de « pourquoi » jusqu'à FP1. Ni la table de sortie ni les protections n'y figurent : elles servent d'autres fonctions de service.

## Règle 4 : chiffrer le bout de chaque branche

Cette règle évite un bel arbre dont une pièce ne tient pas la charge. Une solution n'est retenue que si ses performances chiffrées suffisent.

Prenons FT22 (maintenir le carton). Une ventouse plaquée sur le carton subit, d'un côté, la pression atmosphérique et, de l'autre, une pression plus basse. La différence $\Delta p$ crée une **force de maintien**, comme la pression d'un gaz sur le piston d'un [vérin](../../physique/fil-4-matiere-contrainte/pression-fluides.md) :

$$F = \Delta p \times S$$

Ici $\Delta p$ est la dépression utile, en pascals, et $S$ la surface de la ventouse, en mètres carrés. La surface d'un disque de rayon $r = d/2$ vaut $\pi r^2$, soit $S = \dfrac{\pi d^2}{4}$.

**Ce que cela représente.**

- **Données.** $\Delta p = 0{,}6$ bar, soit $60\,000$ Pa, et $d = 50$ mm, soit $0{,}05$ m.
- **Méthode.** On calcule la surface, puis la force : $S = \dfrac{\pi \times 0{,}05^2}{4} \approx 1{,}963 \times 10^{-3}$ m².
- **Résultat.** $F = 60\,000 \times 1{,}963 \times 10^{-3} \approx 117{,}8$ N par ventouse.
- **Interprétation.** Une ventouse retient au repos environ 12 kg ; il en faut plusieurs dès que le carton bouge.

Mais le carton ne reste pas immobile : le robot l'accélère vers le haut au départ de la montée. Le [principe fondamental de la dynamique](../../physique/fil-2-mouvement/dynamique-solide.md), projeté sur la verticale, s'écrit $F_{\text{tot}} - m g = m a$. La force à fournir vaut donc $F_{\text{tot}} = m (g + a)$.

On la multiplie par un **coefficient de sécurité** $s$, pris égal à 2 pour une prise en mouvement. Le nombre de ventouses $n$ doit vérifier :

$$n \times F \geq s \times m \times (g + a)$$

**Ce que cela représente.**

- **Données.** $m = 12$ kg, $g = 9{,}81$ m/s², $a = 5$ m/s² au départ de la montée, $s = 2$, $F \approx 117{,}8$ N.
- **Méthode.** Force à fournir : $s\,m\,(g + a) = 2 \times 12 \times 14{,}81 \approx 355{,}4$ N, puis $n \geq \dfrac{355{,}4}{117{,}8} \approx 3{,}02$.
- **Résultat.** $n \geq 3{,}02$, donc $n = 4$ ventouses, l'entier immédiatement supérieur.
- **Interprétation.** Quatre ventouses disposées en rectangle tiennent le carton de 12 kg, et aussi celui de 8 kg qui en demanderait trois.

![Préhenseur à ventouses : air comprimé à 6 bar, électrovanne, générateur de vide Venturi qui crée une dépression de 0,6 bar, vacuostat réglé à 0,5 bar, 4 ventouses de diamètre 50 mm ; vue de dessus à l'échelle sur le carton de 400 × 300 mm, ventouses à 250 mm et 150 mm d'entraxe, qui restent dans le carton de 400 × 240 mm](img/fast-prehenseur.svg)

**Sur le schéma.**

- **Chaîne de gauche.** L'air à 6 bar, imposé par FC10 (utiliser l'air comprimé à 6 bar), passe par l'électrovanne. Il traverse ensuite le générateur de vide, où l'effet Venturi aspire l'air des ventouses.
- **Case violette.** Le vacuostat mesure la dépression ; il signale une perte de prise sous le seuil de 0,5 bar.
- **Flèche verte.** La dépression utile de 0,6 bar arrive aux quatre ventouses de 50 mm.
- **Vue de dessus, cadre marron.** Le carton actuel de 400 × 300 mm, à l'échelle, avec les ventouses à 250 mm et 150 mm d'entraxe.
- **Tirets cyan.** Le futur carton de 400 × 240 mm : les ventouses, qui s'étendent jusqu'à 75 + 25 = 100 mm de l'axe, restent dans ses 120 mm de demi-largeur.
- **Interprétation.** Le même préhenseur sert aux deux formats, sans changement d'outil : FC8 (accepter les deux formats de carton) est tenue.

## Règle 5 : ranger les gestes sur une frise

Cette règle évite d'additionner des gestes qui se font en même temps. Le FAST donne la liste des gestes, pas leur ordre. On les place donc sur une frise du temps.

- **Fonctions successives.** Leurs durées s'additionnent : $T = t_1 + t_2 + \dots$
- **Fonctions simultanées.** Seule la plus longue compte : $T = \max(t_1\,;\,t_2)$.

Le cycle doit tenir dans le **temps disponible par carton**, $t_d = 60 / c_c$, avec $c_c$ la cadence en cartons par minute. La **marge** vaut $t_d - T$.

![Temps de cycle du robot par branche, à l'échelle : saisir 0,65 s (bleu), déplacer à l'aller 0,60 s et au retour 0,60 s (orange), déposer 0,35 s (vert), soit 2,2 s ; détecter le carton suivant et lire le plan, 0,15 s pendant le retour (violet) ; limites 2,5 s demain et 3 s aujourd'hui, marge de 0,3 s](img/fast-cycle.svg)

**Sur le graphe.**

- **Barre bleue.** FT2 (saisir le carton) : descente 0,25 s, mise sous vide 0,15 s, montée 0,25 s, soit 0,65 s.
- **Barres orange.** FT3 (déplacer et déposer le carton), partie déplacement : 0,60 s à l'aller et 0,60 s au retour.
- **Barre verte.** La dépose, fin de FT3 : descente 0,25 s et coupure du vide 0,10 s, soit 0,35 s.
- **Barre violette.** FT13 (détecter le carton suivant) et FT5 (compter et piloter, ici lire le plan) durent 0,15 s pendant le retour : elles n'allongent pas le cycle.
- **Tirets noir, rouge et vert.** Le cycle de 2,2 s, puis les limites de 2,5 s (24 cartons/min) et de 3 s (20 cartons/min).
- **Interprétation.** La marge de 0,3 s, au nouveau format, se lit entre les tirets noir et rouge.

**Ce que cela représente.**

- **Données.** Saisir $0{,}65$ s, déplacer $0{,}60 + 0{,}60$ s, déposer $0{,}35$ s ; FT13 et FT5 durent $0{,}15$ s pendant le retour ; $c_c = 24$ cartons/min.
- **Méthode.** $T = 0{,}65 + 0{,}60 + 0{,}35 + \max(0{,}60\,;\,0{,}15) = 2{,}2$ s, et $t_d = \dfrac{60}{24} = 2{,}5$ s.
- **Résultat.** La marge vaut $t_d - T = 2{,}5 - 2{,}2 = 0{,}3$ s.
- **Interprétation.** Le cycle tient au nouveau format, mais toute fonction ajoutée en série devra durer moins de 0,3 s.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| FAST | arbre fonction de service, fonctions techniques, solutions constructives | FAST de FP1 |
| Fonction technique (FT) | action interne au produit, écrite avec un verbe | FT2 saisir le carton |
| Solution constructive | composant ou programme, écrit avec un nom | générateur de vide Venturi |
| « Comment ? » / « pourquoi ? » | lecture vers la droite / vers la gauche | créer le vide / saisir le carton |
| « Quand ? », « et », « ou » | lecture de haut en bas : toutes les cases sont nécessaires, sauf si « ou » est écrit | Venturi ou pompe à vide |
| $\Delta p$ | dépression utile, en pascals | $60\,000$ Pa (0,6 bar) |
| $S = \pi d^2 / 4$ | surface d'une ventouse | $1{,}963 \times 10^{-3}$ m² |
| $F = \Delta p \times S$ | force de maintien d'une ventouse | 117,8 N |
| $s$ | coefficient de sécurité | 2 en mouvement |
| $n \times F \geq s\,m\,(g + a)$ | condition sur le nombre de ventouses | $n = 4$ |
| $T$, $t_d$ | temps de cycle, temps disponible par carton | 2,2 s et 2,5 s |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fil 1 : cahier des charges<br/>offre B, robot"] --> B["Fonctions techniques<br/>analyse interne"]
    B --> C["Diagramme FAST<br/>fonctions et solutions"]
    C --> D["SADT et IDEF0<br/>activités et flux"]
    D --> E["Diagramme de blocs<br/>flux et interfaces"]
    E --> F["Des fonctions techniques<br/>à l'AMDEC"]
```

Le cours précédent a tiré les fonctions techniques des fonctions de service. Le FAST les range en arbre et les relie aux constituants de la cellule. Le cours suivant, [SADT et IDEF0](sadt-idef0.md), décrira les mêmes fonctions comme des activités qui transforment des flux de matière et d'information.

Les branches terminales du FAST deviendront ensuite les lignes de l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC). Chaque solution pourra tomber en panne, et le FAST dira quelle fonction de service sera alors touchée. Les [risques](../../management-de-projet/fil-4-pilotage/risques.md) du projet s'en nourrissent aussi.

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Conception de la cellule**. Il reçoit l'événement `Architecture fonctionnelle interne`. Il transmet `Architecture fonctionnelle candidate` : chaque solution, reliée à sa fonction technique et à sa fonction de service.

# Exemple travaillé

Le bureau des méthodes d'AeroRive construit le FAST de FP1 avant la revue de conception avec l'intégrateur du robot.

**Étape 1, poser la fonction de service.** On recopie FP1 du cahier des charges fonctionnel : « constituer des palettes EUR à partir des cartons de la ligne 3 ». On la place seule, à gauche.

**Étape 2, demander « comment ? ».** Le cours précédent a déjà répondu : amener le carton (FT1), le saisir (FT2), le déplacer et le déposer (FT3), fournir une palette vide (FT4), compter et piloter la palettisation (FT5).

**Étape 3, descendre jusqu'aux composants.** On répète « comment ? » jusqu'à une solution par branche (règle 3). On reprend les 6 fonctions de second rang du cours précédent. On compte les fonctions techniques, 5 de premier rang et 6 de second rang :

$$5 + 6 = 11$$

FT1 et FT2 ont des enfants ; les autres fonctions sont des branches terminales. Il en reste $11 - 2 = 9$, donc 9 solutions retenues, une par branche.

**Étape 4, vérifier par « pourquoi ? ».** Pourquoi un vacuostat ? Pour contrôler la prise. Pourquoi contrôler la prise ? Pour saisir le carton. Pourquoi saisir le carton ? Pour constituer la palette. La chaîne remonte à FP1 sans rupture.

**Étape 5, chiffrer les branches sensibles.** La règle 4 donne le nombre de ventouses :

$$n \geq \frac{s\,m\,(g + a)}{\Delta p \times S} = \frac{355{,}4}{117{,}8} \approx 3{,}02$$

On retient 4 ventouses. La règle 5 donne un cycle de 2,2 s pour 2,5 s disponibles.

**Ce que cela représente.**

- **Données.** 11 fonctions techniques, 9 branches terminales ; $n \geq 3{,}02$ ; $T = 2{,}2$ s et $t_d = 2{,}5$ s.
- **Méthode.** On compte une solution par branche terminale, puis on compare : $n = 4 \geq 3{,}02$ et $T = 2{,}2 < 2{,}5$ s.
- **Résultat.** 9 solutions, 4 ventouses de 50 mm, marge de cycle $2{,}5 - 2{,}2 = 0{,}3$ s.
- **Interprétation.** Le FAST de FP1 est complet et chiffré : l'intégrateur peut lancer les plans du préhenseur.

Ce programme refait les calculs. Remplacez la masse, le diamètre et les durées par les vôtres :

```python run
import math

FUNCTIONS_PER_LEVEL = [5, 6]
PARENT_FUNCTIONS = 2
PRESSURE_DROP_PA = 60_000
CUP_DIAMETER_M = 0.05
CARTON_MASS_KG = 12
GRAVITY = 9.81
LIFT_ACCELERATION = 5
SAFETY_FACTOR = 2
GRASP_S = 0.65
MOVE_OUT_S = 0.60
RELEASE_S = 0.35
MOVE_BACK_S = 0.60
DETECT_AND_PLAN_S = 0.15
CARTONS_PER_MINUTE = 24
SECONDS_PER_MINUTE = 60

def french(value, decimals=2):
    return f"{value:.{decimals}f}".replace(".", ",")

function_count = sum(FUNCTIONS_PER_LEVEL)
terminal_count = function_count - PARENT_FUNCTIONS
cup_area = math.pi * CUP_DIAMETER_M ** 2 / 4
cup_force = PRESSURE_DROP_PA * cup_area
needed_force = SAFETY_FACTOR * CARTON_MASS_KG * (GRAVITY + LIFT_ACCELERATION)
cups_needed = needed_force / cup_force
cup_count = math.ceil(cups_needed)
return_time = max(MOVE_BACK_S, DETECT_AND_PLAN_S)
cycle = GRASP_S + MOVE_OUT_S + RELEASE_S + return_time
available = SECONDS_PER_MINUTE / CARTONS_PER_MINUTE
margin = available - cycle

print(f"Fonctions techniques : {function_count} ; "
      f"branches terminales et solutions : {terminal_count}")
print(f"Force par ventouse : {french(cup_force, 1)} N ; "
      f"force à fournir : {french(needed_force, 1)} N")
print(f"Ventouses : n >= {french(cups_needed)}, donc {cup_count}")
print(f"Cycle : {french(cycle, 1)} s ; "
      f"disponible : {french(available, 1)} s ; "
      f"marge : {french(margin, 1)} s")
```

# Pièges classiques

> **Piège classique** : écrire une solution dans une case de fonction.
>
> **Copie fautive.** « FT2 : ventouser le carton. »
>
> **Diagnostic.** La case nomme déjà la ventouse. Personne ne pensera à la fourche, ni à la pince.
>
> **Correction.** « FT2 : saisir le carton. » Le mot « ventouse » va dans la dernière colonne.

> **Piège n°2** : mettre à droite ce qui vient après.
>
> **Copie fautive.** « Saisir le carton » → « déplacer le carton ».
>
> **Diagnostic.** Pourquoi déplace-t-on le carton ? Pas pour le saisir. La lecture de droite à gauche n'a pas de sens.
>
> **Correction.** Les deux cases sont empilées sous FP1 : FT2 et FT3.

> **Piège n°3** : calculer la force avec le poids seul.
>
> **Copie fautive.** « Le carton pèse 118 N, une ventouse tient 118 N : une ventouse suffit. »
>
> **Diagnostic.** Et quand le robot démarre ? Il tire le carton vers le haut, et la force augmente de moitié.
>
> **Correction.** On écrit $s\,m\,(g + a)$, avec l'accélération et le coefficient de sécurité.

> **Piège n°4** : additionner des durées qui se superposent.
>
> **Copie fautive.** « Cycle : $2{,}2 + 0{,}15 = 2{,}35$ s, avec la détection. »
>
> **Diagnostic.** La détection se fait pendant le retour du bras. Elle ne retarde rien.
>
> **Correction.** Gestes qui se suivent : on additionne. Gestes en même temps : on garde le plus long.

> **Piège n°5** : effacer la solution refusée.
>
> **Copie fautive.** La pompe à vide disparaît du diagramme.
>
> **Diagnostic.** Dans deux ans, quelqu'un la proposera de nouveau, et l'on refera l'étude.
>
> **Correction.** On la garde en pointillés, avec une ligne : « écartée : air à 6 bar déjà présent ».

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fonction ou solution ?

**Difficulté : 1/5**

Voici six cases de la branche « amener le carton », en désordre : « butée », « accumuler les cartons », « détecter le carton », « convoyeur à rouleaux », « arrêter le carton », « capteur de présence ».

1. Trier les fonctions et les solutions. À quoi les reconnaît-on ?
2. Relier chaque fonction à sa solution.
3. Un collègue ajoute « détection ». Que lui dire ?

**Solution**

1. Les fonctions commencent par un verbe. Les solutions sont des noms.

2. Les trois branches :

| Fonction | Solution |
|---|---|
| FT11 accumuler les cartons | convoyeur à rouleaux |
| FT12 arrêter le carton | butée |
| FT13 détecter le carton | capteur de présence |

3. « Détection » n'est ni l'un ni l'autre : ce n'est pas un verbe, et l'on ne peut pas l'acheter. Il faut choisir entre l'action et la pièce.

## Exercice 2 — Trouver la case mal placée

**Difficulté : 2/5**

Voici le FAST d'un distributeur de savon, lu de gauche à droite :

- distribuer du savon **→** détecter la main **→** capteur infrarouge ;
- distribuer du savon **→** doser le savon **→** pompe ;
- distribuer du savon **→** stocker le savon **→** prévenir que le savon manque **→** voyant.

1. Lire chaque branche avec « pourquoi ? ».
2. Quelle case est mal placée ? La corriger.
3. La pompe fait défaut. Quelle fonction est touchée ?

**Solution**

1. Pourquoi un capteur ? Pour détecter la main, pour distribuer du savon : cela marche. Pourquoi une pompe ? Pour doser, pour distribuer : cela marche. Pourquoi prévenir que le savon manque ? Pour le **stocker** ? Non.

2. « Prévenir que le savon manque » remonte d'un rang, à côté de « stocker le savon ». Et « stocker » n'a plus de solution : il manque le réservoir.

3. « Doser le savon », donc « distribuer du savon » : le distributeur ne sert plus. Si c'était le voyant, on aurait encore du savon.

## Exercice 3 — Combien de cartons en attente ?

**Difficulté : 2/5**

Le robot peut s'arrêter 30 s, le temps de réarmer un défaut. La ligne 3 continue à 24 cartons/min. Chaque carton mesure 400 mm.

1. Combien de cartons arrivent pendant l'arrêt ?
2. Quelle longueur de convoyeur faut-il pour la branche FT11 ?
3. Le convoyeur proposé mesure 6 m. Quelle durée d'arrêt supporte-t-il ?

**Solution**

1. 30 s valent une demi-minute : $24 \times 0{,}5 = 12$ cartons.

2. $12 \times 0{,}4 = 4{,}8$ m.

3. Il contient $6/0{,}4 = 15$ cartons, soit $15/24 = 0{,}625$ min, environ 37 s.

**À retenir.** 37 s, c'est court. Si l'opérateur est souvent à l'autre bout de l'atelier, on demande un convoyeur plus long ou un signal sonore.

## Exercice 4 — Régler le contrôle de la prise

**Difficulté : 3/5**

Le vacuostat mesure la dépression et arrête le robot si elle devient trop faible. Le préhenseur a 4 ventouses de 50 mm, de surface $S \approx 1{,}963 \times 10^{-3}$ m² chacune. La force à fournir est de 355,4 N.

1. Écrire, en symboles, la dépression minimale.
2. La calculer, en bars.
3. La dépression normale est de 0,6 bar. Où placer le seuil ?
4. Que se passe-t-il avec un seuil à 0,58 bar ? À 0,40 bar ?

**Solution**

1. Les $n$ ventouses doivent fournir la force $F_{\text{tot}}$, donc :

$$\Delta p_{\min} = \frac{F_{\text{tot}}}{n\,S}$$

2. $355{,}4/(4 \times 1{,}963 \times 10^{-3}) \approx 45\,260$ Pa, soit 0,45 bar.

3. Entre 0,45 et 0,6 bar : **0,5 bar** laisse de la place des deux côtés.

4. À 0,58 bar, la moindre fuite sur un carton poussiéreux arrête la ligne pour rien. À 0,40 bar, l'alarme arrive trop tard : le coefficient de sécurité n'est déjà plus tenu.

## Exercice 5 — Ventouses ou fourche ?

**Difficulté : 4/5**

L'intégrateur propose deux solutions pour FT2, « saisir le carton ». Le robot porte 40 kg au plus, le carton pèse 12 kg, et le cycle doit durer au plus 2,5 s (niveau F0).

| | Option A : ventouses, par le dessus | Option B : fourche, par le dessous |
|---|---|---|
| Masse du préhenseur | 15 kg | 24 kg |
| Saisir | 0,65 s | 1,00 s |
| Déposer | 0,35 s | 0,70 s |
| Aller, puis retour | 0,60 s chacun | 0,60 s chacun |

1. Calculer la masse portée et le cycle de chaque option.
2. Laquelle choisir ?
3. Dans quel cas la fourche deviendrait-elle intéressante ?

**Solution**

1. Les gestes se suivent, donc on additionne :

| | Masse portée | Cycle |
|---|---|---|
| A | $15 + 12 = 27$ kg | $0{,}65 + 0{,}60 + 0{,}35 + 0{,}60 = 2{,}2$ s |
| B | $24 + 12 = 36$ kg | $1{,}00 + 0{,}60 + 0{,}70 + 0{,}60 = 2{,}9$ s |

2. **L'option A.** Les deux masses passent, mais B dépasse 2,5 s : elle ne ferait que $60/2{,}9 \approx 20{,}7$ cartons/min, pour 24 demandés.

3. Si les cartons devenaient ouverts, troués ou très poreux : les ventouses ne tiendraient plus. On garde donc B en pointillés, avec cette raison.

![FAST de FT2, saisir le carton : option A par le dessus (générateur de vide, ventouses, vacuostat, cycle 2,2 s, retenue) ou option B par le dessous (fourche, presseur, capteur, cycle 2,9 s, écartée)](img/fast-pivot.svg)

**Sur le schéma.**

- **Rond orange « ou ».** Une seule des deux branches sera construite.
- **Cadres de droite.** Les chiffres qui ont servi à choisir.
- **Interprétation.** Le diagramme garde la trace du choix et de sa raison.

## Exercice 6 — Gagner deux dixièmes

**Difficulté : 4/5**

Le cycle dure 2,2 s. L'intégrateur voudrait descendre à 2,0 s. Il propose trois changements :

- **a.** mettre le vide en route pendant la descente : « saisir » passe de 0,65 à 0,55 s ;
- **b.** accélérer plus fort, à 8 m/s² au lieu de 5 : l'aller et le retour passent de 0,60 à 0,55 s ;
- **c.** un capteur deux fois plus rapide : la détection passe de 0,15 à 0,07 s.

1. Quel changement ne sert à rien ? Pourquoi ?
2. Le changement b est-il possible avec 4 ventouses de 117,8 N ?
3. Quelle accélération maximale ces 4 ventouses supportent-elles ?
4. Calculer le cycle avec a et b, puis la marge au nouveau format.

**Solution**

1. **Le changement c.** La détection se fait pendant le retour, qui est plus long. Elle n'est pas sur le chemin qui fixe la durée.

2. La force à fournir vaut $2 \times 12 \times (9{,}81 + 8) \approx 427$ N. Les 4 ventouses donnent $4 \times 117{,}8 \approx 471$ N. **Oui**, de justesse.

3. On cherche $a$ dans $n\,F = s\,m\,(g + a)$ :

$$a = \frac{n\,F}{s\,m} - g \approx 9{,}8 \text{ m/s}^2$$

4. $0{,}55 + 0{,}55 + 0{,}35 + 0{,}55 = 2{,}0$ s. La marge passe à $2{,}5 - 2{,}0 = 0{,}5$ s, soit 20 % au lieu de 12 %.

**À retenir.** Gagner du temps sur une branche coûte parfois sur une autre. Ici, le temps se paie en force de ventouse : on refait donc les **deux** calculs.

## Exercice 7 — Et si une ventouse lâche ? (exercice pivot : fonction carré)

**Difficulté : 5/5**

Le bord d'une ventouse se déchire : elle ne tient plus rien. Un clapet isole sa conduite, donc les autres gardent leur dépression de 0,6 bar. Le carton pèse 12 kg et le robot accélère à 5 m/s².

1. Exprimer, en symboles, le coefficient de sécurité réel $s$ avec $n$ ventouses de diamètre $d$.
2. Le calculer pour 4, 3, 2 et 1 ventouses de 50 mm.
3. Le carton tombe-t-il avec 3 ventouses ? La règle $s = 2$ est-elle tenue ?
4. On double le diamètre. Par combien le coefficient est-il multiplié ?
5. Quel diamètre garde $s \geq 2$ avec une ventouse perdue ?
6. Les ventouses du commerce font 50, 60 ou 80 mm. Laquelle choisir ? Elles sont à 75 mm de l'axe du carton, et le futur carton a une demi-largeur de 120 mm.

**Rappel.** [Fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : la surface d'un disque varie comme le **carré** de son diamètre.

**Solution**

1. Le coefficient est la force disponible divisée par la force nécessaire :

$$s = \frac{n\,\Delta p\,\pi d^2}{4\,m\,(g + a)}$$

2. La force nécessaire vaut $12 \times 14{,}81 \approx 177{,}7$ N :

| Ventouses | Force | Coefficient |
|---|---|---|
| 4 | 471 N | 2,65 |
| 3 | 353 N | **1,99** |
| 2 | 236 N | 1,33 |
| 1 | 118 N | 0,66 |

3. Non, il ne tombe pas : il faudrait passer sous 1, donc n'avoir plus qu'une ventouse. Mais la règle n'est plus tenue, de très peu.

4. Par **4**, car $(2d)^2 = 4d^2$.

5. On isole $d$ dans la formule, avec $n = 3$ et $s = 2$ :

$$d = \sqrt{\frac{4\,s\,m\,(g + a)}{3\,\pi\,\Delta p}} \approx 50{,}1 \text{ mm}$$

6. 50 mm est juste trop petit. Avec **60 mm**, on obtient 2,86 pour 3 ventouses. Le bord est à $75 + 30 = 105$ mm de l'axe : il reste sur le carton. Avec 80 mm, il serait à 115 mm, trop près du bord.

**Décision.** On demande des ventouses de 60 mm. Elles coûtent à peu près le même prix, et une ventouse déchirée n'oblige plus à arrêter la ligne : on la change à la pause.

Ce programme donne le coefficient de sécurité. Remplacez la masse et le diamètre par les vôtres :

```python run
from math import pi

PRESSURE_PA = 60_000
MASS_KG = 12
ACCELERATION = 9.81 + 5

def safety(cups, diameter_mm):
    """Force disponible divisée par force nécessaire."""
    area = pi * (diameter_mm / 1000) ** 2 / 4
    return cups * PRESSURE_PA * area / (MASS_KG * ACCELERATION)

for diameter in (50, 60, 80):
    four, three = safety(4, diameter), safety(3, diameter)
    line = f"{diameter} mm : {four:.2f} avec 4, {three:.2f} avec 3"
    print(line.replace(".", ","))
```

![Exercice 7 : coefficient de sécurité selon le diamètre, avec 4 ou 3 ventouses ; à 50 mm, 3 ventouses donnent 1,99, juste sous la limite de 2 ; à 60 mm, 2,86](img/fast-ex-ventouses.svg)

**Sur le graphe.**

- **Courbes.** Elles montent de plus en plus vite : c'est l'effet du carré.
- **Point rouge.** À 50 mm et 3 ventouses, on est juste sous la limite.
- **Interprétation.** Dix millimètres de plus suffisent à supporter une ventouse perdue.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans quel sens lit-on « comment ? » : vers la droite ou vers la gauche ?
2. « Arrêter le carton » : fonction ou solution ?
3. Deux cases sont empilées sous le même parent, sans le mot « ou ». Faut-il les deux ? Répondez par oui ou non et justifiez.
4. Deux gestes durent 0,6 s et 0,2 s, en même temps. Quelle durée compte-t-on ?
5. Le calcul donne au moins 3,02 ventouses. Combien en met-on ?

**Solution**

1. **Vers la droite.** À revoir : [Règle 1](#regle-1-demander-comment-puis-pourquoi).
2. **Une fonction.** Elle commence par un verbe. À revoir : [Règle 3](#regle-3-ecrire-un-verbe-pour-une-fonction-un-nom-pour-une-solution).
3. **Oui.** Sans « ou », les cases empilées sont toutes nécessaires. À revoir : [Règle 2](#regle-2-lire-de-haut-en-bas-et-ou-ou).
4. **0,6 s**, la plus longue. À revoir : [Règle 5](#regle-5-ranger-les-gestes-sur-une-frise).
5. **4.** Trois ne suffisent pas. À revoir : [Règle 4](#regle-4-chiffrer-le-bout-de-chaque-branche).

## L'essentiel

- À gauche, la fonction de service. Au milieu, les fonctions techniques. À droite, les solutions.
- Vers la droite : comment ? Vers la gauche : pourquoi ?
- Une fonction est un verbe, une solution est un nom.
- Des cases empilées sont toutes nécessaires, sauf si l'on écrit « ou ».
- On chiffre le bout de chaque branche. Pour une ventouse :
  - $\boldsymbol{F = \Delta p \times S}$ et $\boldsymbol{n \times F \geq s\,m\,(g + a)}$
- Image mentale : un enfant curieux. Il demande « comment ? » jusqu'à toucher une pièce, puis « pourquoi ? » jusqu'à revenir au besoin.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Aller du besoin à la pièce | répéter « comment ? » vers la droite | Règle 1 |
| Vérifier une case | lire « pourquoi ? » vers la gauche ; réponse absurde : case mal placée | Règle 1, exercice 2 |
| Montrer un choix | écrire « ou », garder l'option refusée en pointillés | Règle 2 |
| Écrire une case | verbe à l'infinitif pour une fonction, nom pour une solution | Règle 3 |
| Calculer la force d'une ventouse | dépression (Pa) × surface (m²) | Règle 4 |
| Choisir le nombre de ventouses | sécurité × masse × (pesanteur + accélération) ÷ force d'une ventouse, puis arrondir au-dessus | Règle 4 |
| Calculer un temps de cycle | additionner ce qui se suit, garder le plus long de ce qui se superpose | Règle 5 |
| Gagner du temps | agir seulement sur les gestes qui fixent la durée | Exercice 6 |
| Tester une panne | refaire le calcul avec une pièce en moins | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : fonction technique, lecture du FAST et sens du mot « quand ».

## Vidéos et liens

- [Vidéos : le diagramme FAST (YouTube)](https://www.youtube.com/results?search_query=diagramme+FAST+analyse+fonctionnelle)
- [Vidéos : force de maintien d'une ventouse (YouTube)](https://www.youtube.com/results?search_query=calcul+force+ventouse+d%C3%A9pression+pr%C3%A9henseur)
- [NF EN 12973, management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-12973/value-management/fa164076/84790)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
