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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » et niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En formalisant la démarche à accomplir avec des outils pertinents » ; ressources « Ingénierie de construction mécanique » R1.04 et R2.05 (semestres 1 et 2) ; référentiel du métier : NF EN 12973 et NF EN 1325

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

![Principe du diagramme FAST : de gauche à droite, une fonction de service (violet), des fonctions techniques (bleu) et des solutions constructives (vert) ; on lit « comment ? » vers la droite, « pourquoi ? » vers la gauche et « quand ? » verticalement ; deux solutions séparées par « ou » sont des alternatives](img/fast-principe.svg)

**Sur le schéma.**

- **Case violette.** La fonction de service, à gauche, écrite avec un verbe et un complément.
- **Cases bleues.** Les fonctions techniques, numérotées selon leur rang : la première fonction technique (FT1), ses sous-fonctions FT11 (première) et FT12 (deuxième), puis FT2 (deuxième fonction).
- **Cases vertes.** Les solutions constructives, désignées par un nom, toujours dans la dernière colonne.
- **Flèches bleue et violette.** « Comment ? » se lit vers la droite, « pourquoi ? » vers la gauche.
- **Flèche orange.** « Quand ? » relie deux fonctions de même rang, FT11 et FT12.
- **Rond orange « ou ».** Il sépare deux solutions possibles pour la même fonction FT2.
- **Interprétation.** Chaque branche se lit comme une chaîne de « comment », de la fonction de service jusqu'au composant.

::: facile
Vers la droite, on se demande **comment** faire.
Vers la gauche, on se demande **pourquoi** le faire.
Les 2 lectures doivent donner la même chaîne.
Une case mal placée se voit tout de suite.
:::

# Les règles et les outils

## Règle 1 — Lire de gauche à droite : « comment ? » et « pourquoi ? »

On construit l'arbre en posant « comment ? » à chaque case, jusqu'à obtenir un composant. On le vérifie ensuite en posant « pourquoi ? » de droite à gauche.

- **Une case a un seul parent.** La réponse au « pourquoi ? » est unique : c'est la case de gauche.
- **Une case peut avoir plusieurs enfants.** Il faut souvent plusieurs actions pour en réaliser une.
- **Le niveau se lit dans le numéro.** FT2 (saisir le carton) est la deuxième fonction de premier rang ; FT21 (créer le vide) est la première sous-fonction de FT2.

La profondeur n'est pas fixée. On s'arrête quand la case de droite désigne un composant qu'un fournisseur sait livrer et que l'on sait régler.

## Règle 2 — Lire verticalement : « quand ? », « et », « ou »

Les cases qui ont le même parent sont empilées. La lecture verticale répond à **quand ?** : ces fonctions se font-elles en même temps, ou l'une après l'autre ?

- **« Et ».** Les fonctions empilées sont toutes nécessaires. FT21 (créer le vide) et FT23 (contrôler la prise) se font pendant la même saisie.
- **« Ou ».** Deux cases séparées par « ou » sont des alternatives : une seule sera retenue. On garde l'alternative écartée en pointillés, pour garder la trace du choix.
- **Ordre vertical.** On empile les fonctions dans l'ordre où elles se produisent, quand cet ordre existe.

La lecture « quand ? » prépare le calcul du temps de cycle (règle 5). Deux fonctions successives ajoutent leurs durées ; deux fonctions simultanées ne comptent que pour la plus longue.

## Règle 3 — Écrire les cases : un verbe, un nom, une solution par branche

Les cases s'écrivent selon trois règles. L'arbre reste ainsi lisible, et chaque case se vérifie.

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

## Règle 4 — Chiffrer une branche terminale : la force d'une ventouse

Une solution n'est retenue que si ses performances chiffrées suffisent. Prenons FT22 (maintenir le carton). Une ventouse plaquée sur le carton subit, d'un côté, la pression atmosphérique et, de l'autre, une pression plus basse. La différence $\Delta p$ crée une **force de maintien**, comme la pression d'un gaz sur le piston d'un [vérin](../../physique/fil-4-matiere-contrainte/pression-fluides.md) :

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

## Règle 5 — Chiffrer le temps de cycle par branche

Le FAST découpe aussi le cycle du robot, car chaque fonction de premier rang prend un temps. La lecture « quand ? » dit comment additionner ces temps.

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

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| FAST | arbre fonction de service, fonctions techniques, solutions constructives | FAST de FP1 |
| Fonction technique (FT) | action interne au produit, écrite avec un verbe | FT2 saisir le carton |
| Solution constructive | composant ou programme, écrit avec un nom | générateur de vide Venturi |
| « Comment ? » / « pourquoi ? » | lecture vers la droite / vers la gauche | créer le vide / saisir le carton |
| « Quand ? », « et », « ou » | lecture verticale : simultanéité, fonctions toutes nécessaires, alternatives | Venturi ou pompe à vide |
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

## Contexte borné DDD : relier le pourquoi au comment

La conception pilotée par le domaine (DDD, de l'anglais *Domain-Driven Design*) vient du logiciel. Elle découpe un projet en **contextes bornés** : dans chacun, un responsable tient un modèle, et chaque mot n'y a qu'un sens. Le cours [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) présente cette notion, appelée aussi contexte délimité.

Ce cours reçoit l'`Architecture fonctionnelle interne`, publiée par le cours précédent. Il appartient au contexte borné **Conception de la cellule**. Le bureau d'études d'AeroRive y tient les liens entre fonctions de service, fonctions techniques, choix de conception et conditions d'activation.

**Entrée.** `Architecture fonctionnelle interne`. **Sortie publiée.** `Architecture fonctionnelle candidate`, révisée et reliée aux codes des fonctions de service et des fonctions techniques. Elle devient une entrée du modèle SADT et IDEF0, puis de l'analyse des défaillances.

**Invariant.** Un invariant est une règle qui doit rester vraie à chaque révision. Ici, chaque fonction terminale répond à un « comment ? » relié, en remontant, à un « pourquoi ? ». Une idée de solution seule ne crée pas une fonction validée.

# Exemple travaillé

Le bureau des méthodes d'AeroRive construit le FAST de FP1 avant la revue de conception avec l'intégrateur du robot.

**Étape 1 — Poser la fonction de service.** On recopie FP1 du cahier des charges fonctionnel : « constituer des palettes EUR à partir des cartons de la ligne 3 ». On la place seule, à gauche.

**Étape 2 — Demander « comment ? ».** Le cours précédent a déjà répondu : amener le carton (FT1), le saisir (FT2), le déplacer et le déposer (FT3), fournir une palette vide (FT4), compter et piloter la palettisation (FT5).

**Étape 3 — Descendre jusqu'aux composants.** On répète « comment ? » jusqu'à une solution par branche (règle 3). On reprend les 6 fonctions de second rang du cours précédent. On compte les fonctions techniques, 5 de premier rang et 6 de second rang :

$$5 + 6 = 11$$

FT1 et FT2 ont des enfants ; les autres fonctions sont des branches terminales. Il en reste $11 - 2 = 9$, donc 9 solutions retenues, une par branche.

**Étape 4 — Vérifier par « pourquoi ? ».** Pourquoi un vacuostat ? Pour contrôler la prise. Pourquoi contrôler la prise ? Pour saisir le carton. Pourquoi saisir le carton ? Pour constituer la palette. La chaîne remonte à FP1 sans rupture.

**Étape 5 — Chiffrer les branches sensibles.** La règle 4 donne le nombre de ventouses :

$$n \geq \frac{s\,m\,(g + a)}{\Delta p \times S} = \frac{355{,}4}{117{,}8} \approx 3{,}02$$

On retient 4 ventouses. La règle 5 donne un cycle de 2,2 s pour 2,5 s disponibles.

**Ce que cela représente.**

- **Données.** 11 fonctions techniques, 9 branches terminales ; $n \geq 3{,}02$ ; $T = 2{,}2$ s et $t_d = 2{,}5$ s.
- **Méthode.** On compte une solution par branche terminale, puis on compare : $n = 4 \geq 3{,}02$ et $T = 2{,}2 < 2{,}5$ s.
- **Résultat.** 9 solutions, 4 ventouses de 50 mm, marge de cycle $2{,}5 - 2{,}2 = 0{,}3$ s.
- **Interprétation.** Le FAST de FP1 est complet et chiffré : l'intégrateur peut lancer les plans du préhenseur.

Quelques lignes de Python refont les calculs :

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

> **Piège classique** : écrire une solution dans une case de fonction. « Ventouser le carton » ou « vacuostat » à la place de « contrôler la prise » impose la solution avant de l'avoir choisie.
>
> La pince à fourche de l'exercice 3 n'aurait jamais été comparée, et la décision n'aurait laissé aucune trace.
>
> Moyen de détection : chaque case bleue commence par un verbe à l'infinitif et ne cite aucun composant ; chaque case verte est un nom.

> **Piège n°2** : confondre « quand ? » et « comment ? ». Placer « déplacer le carton » à droite de « saisir le carton » en fait un moyen de la saisie.
>
> La lecture « pourquoi ? » montre l'erreur : on ne déplace pas le carton pour le saisir. Ces deux fonctions se suivent dans le temps ; elles sont empilées sous FP1, en FT2 puis FT3.
>
> Moyen de détection : lire chaque case de droite à gauche avec « pourquoi ? » ; une réponse absurde signale une fonction mal placée.

> **Piège n°3** : dimensionner la branche terminale avec le poids seul. Sans accélération ni coefficient de sécurité, on trouve $n \geq \dfrac{117{,}7}{117{,}8} \approx 1{,}0$, donc une seule ventouse.
>
> Au premier départ rapide, le carton tombe. Sur un carton couvert de poussières d'emballage, un peu d'air fuit aussi, et la dépression baisse.
>
> Moyen de détection : écrire la force à fournir sous la forme $s\,m\,(g + a)$, et vérifier le seuil du vacuostat (exercice 2).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La branche « amener les cartons » et son accumulation

On trace la branche FT1 du FAST de FP1. On dispose des cases suivantes, dans le désordre : « butée », « accumuler les cartons », « détecter le carton », « convoyeur d'accumulation à rouleaux », « arrêter le carton », « capteur de présence ».

Le robot peut s'arrêter jusqu'à 30 s, le temps que l'opérateur réarme un défaut de prise. Pendant ce temps, la ligne 3 continue de livrer. Au nouveau format, les cartons arrivent à 24 cartons/min et mesurent 400 mm dans le sens du convoyage.

1. Classez les cases en fonctions et en solutions, puis tracez la branche FT1.
2. Calculez la longueur d'accumulation que le convoyeur doit offrir.

**Solution.**

Les fonctions sont les trois cases qui commencent par un verbe : FT11 accumuler les cartons, FT12 arrêter le carton, FT13 détecter le carton. Les solutions, dans le même ordre, sont le convoyeur d'accumulation à rouleaux, la butée et le capteur de présence.

Pendant 30 s, il arrive $24 \times 30 / 60 = 12$ cartons. Mis bout à bout, ils occupent $12 \times 0{,}4 = 4{,}8$ m. Le convoyeur doit offrir au moins 4,8 m d'accumulation.

::: demonstration

**Données.** Arrêt de $t = 30$ s ; cadence $c_c = 24$ cartons/min ; longueur d'un carton $\ell = 0{,}4$ m.

**On cherche.** La longueur d'accumulation $L$.

**Raisonnement.** Démonstration directe : on compte les cartons arrivés pendant l'arrêt, puis on les aligne sur le convoyeur.

**Étape 1, la relation.** Les cartons arrivent à cadence constante ; ils se rangent bout à bout, sans écart, sur le convoyeur d'accumulation :

$$L = c_c \times \frac{t}{60} \times \ell$$

**Étape 2, le calcul.** On détaille l'application numérique.

:::: calcul Longueur d'accumulation
- [2] On compte d'abord les cartons arrivés pendant l'arrêt :

  $$N = c_c \times \frac{t}{60}$$

- [4] La cadence est en cartons par minute et l'arrêt en secondes : on divise $t$ par 60 pour l'exprimer en minutes, $\dfrac{30}{60} = 0{,}5$ min.
- [3] Application numérique : $N = 24 \times 0{,}5 = 12$ cartons.
- [3] Les cartons sont bout à bout, donc la longueur est le produit du nombre de cartons par la longueur d'un carton : $L = N \times \ell$.
- [4] Application numérique, avec $\ell = 400$ mm $= 0{,}4$ m : $L = 12 \times 0{,}4$.
- [1] Résultat :

  $$L = 4{,}8\ \text{m}$$

::::

**Conclusion.** Le convoyeur d'accumulation doit offrir au moins 4,8 m pour absorber un arrêt de 30 s au nouveau format.

:::

```python run
STOP_S = 30
CARTONS_PER_MINUTE = 24
CARTON_LENGTH_M = 0.4
SECONDS_PER_MINUTE = 60

stop_minutes = STOP_S / SECONDS_PER_MINUTE
carton_count = CARTONS_PER_MINUTE * stop_minutes
length = carton_count * CARTON_LENGTH_M
print(f"Cartons arrivés pendant l'arrêt : {carton_count:.0f}")
print(f"Longueur d'accumulation : {length:.1f} m".replace(".", ","))
```

## Exercice 2 — Régler le vacuostat de la branche FT23

Le préhenseur porte 4 ventouses de diamètre 50 mm. Le vacuostat de FT23 (contrôler la prise) doit arrêter le robot si la dépression devient trop faible pour tenir le carton de 12 kg. On garde $s = 2$, $g = 9{,}81$ m/s² et $a = 5$ m/s².

1. Calculez la dépression minimale $\Delta p_{\min}$ qui tient encore le carton.
2. Proposez un seuil de réglage pour le vacuostat, sachant que la dépression nominale vaut 0,6 bar.

**Solution.**

Il faut $4 \times \Delta p \times S \geq 355{,}4$ N, avec $S \approx 1{,}963 \times 10^{-3}$ m². On en tire $\Delta p_{\min} \approx 45\,260$ Pa, soit environ 0,45 bar.

Contre-calcul : il ne faut que 3,02 ventouses sur 4, donc la dépression peut baisser dans le même rapport, $0{,}6 \times 3{,}02 / 4 \approx 0{,}45$ bar.

On règle le vacuostat à 0,5 bar. Ce seuil est au-dessus de 0,45 bar, donc le robot s'arrête avant que le carton ne glisse. Il reste sous 0,6 bar, donc une petite fuite sur un carton poussiéreux ne déclenche pas d'arrêt inutile.

::: demonstration

**Données.** $n = 4$ ventouses, $d = 0{,}05$ m, $m = 12$ kg, $g = 9{,}81$ m/s², $a = 5$ m/s², $s = 2$ ; dépression nominale $0{,}6$ bar.

**On cherche.** La dépression minimale $\Delta p_{\min}$, puis un seuil de réglage.

**Raisonnement.** Démonstration directe : on écrit la condition de maintien de la règle 4, puis on isole $\Delta p$.

**Étape 1, la condition.** Les 4 ventouses doivent fournir la force à tenir, multipliée par le coefficient de sécurité :

$$n \times \Delta p \times S \geq s\,m\,(g + a)$$

**Étape 2, la résolution.** On isole $\Delta p$ pas à pas.

:::: calcul Dépression minimale
- [3] Surface d'une ventouse, disque de diamètre $d$ : $S = \dfrac{\pi d^2}{4} = \dfrac{\pi \times 0{,}05^2}{4} \approx 1{,}963 \times 10^{-3}$ m².
- [3] Force à tenir : $s\,m\,(g + a) = 2 \times 12 \times (9{,}81 + 5) = 2 \times 12 \times 14{,}81 \approx 355{,}4$ N.
- [2] La condition devient :

  $$4 \times 1{,}963 \times 10^{-3} \times \Delta p \geq 355{,}4$$

- [4] On calcule le coefficient de $\Delta p$ : $4 \times 1{,}963 \times 10^{-3} = 7{,}854 \times 10^{-3}$ m².
- [4] On divise les deux membres par $7{,}854 \times 10^{-3}$, qui est positif : le sens de l'inégalité ne change pas.

  $$\Delta p \geq \frac{355{,}4}{7{,}854 \times 10^{-3}}$$

- [4] Application numérique, avec la force non arrondie $355{,}44$ N : $\dfrac{355{,}44}{7{,}854 \times 10^{-3}} \approx 45\,256$ Pa, et $1$ bar $= 100\,000$ Pa.
- [1] Résultat :

  $$\Delta p_{\min} \approx 45\,260\ \text{Pa} \approx 0{,}45\ \text{bar}$$

::::

**Étape 3, le seuil.** Or $0{,}45 < 0{,}5 < 0{,}6$ bar : un seuil de 0,5 bar arrête le robot avant la perte de prise, sans gêner le fonctionnement nominal.

**Conclusion.** La dépression minimale vaut environ 0,45 bar ; on règle le vacuostat à 0,5 bar.

:::

```python run
import math

CUPS = 4
CUP_DIAMETER_M = 0.05
CARTON_MASS_KG = 12
GRAVITY = 9.81
LIFT_ACCELERATION = 5
SAFETY_FACTOR = 2
PA_PER_BAR = 100_000
NOMINAL_BAR = 0.6
SWITCH_BAR = 0.5


def french(value, decimals):
    return f"{value:.{decimals}f}".replace(".", ",")


cup_area = math.pi * CUP_DIAMETER_M ** 2 / 4
needed_force = SAFETY_FACTOR * CARTON_MASS_KG * (GRAVITY + LIFT_ACCELERATION)
total_area = CUPS * cup_area
min_drop_pa = needed_force / total_area
min_drop_bar = min_drop_pa / PA_PER_BAR
threshold_ok = min_drop_bar < SWITCH_BAR < NOMINAL_BAR

print(f"Dépression minimale : {min_drop_pa:,.0f} Pa".replace(",", " ")
      + f", soit {french(min_drop_bar, 2)} bar")
verdict = "convenable" if threshold_ok else "à revoir"
print(f"Seuil de {french(SWITCH_BAR, 1)} bar {verdict}")
```

## Exercice 3 — Ventouses ou pince à fourche ? (exercice pivot : décision)

L'intégrateur propose deux façons de réaliser FT2, « saisir le carton ». Le robot a une charge utile de 40 kg ; le carton actuel pèse 12 kg ; au nouveau format, il faut un cycle d'au plus 2,5 s.

Le cahier des charges fonctionnel fixe cette cadence avec la flexibilité F0 : aucun écart n'est accepté (voir [Critères, niveaux et flexibilité](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md)).

- **Option A, maintenir par le dessus.** Générateur de vide, 4 ventouses de 50 mm, vacuostat. Préhenseur de 15 kg. Saisir : 0,65 s ; déposer : 0,35 s.
- **Option B, porter par le dessous.** Fourche à dents glissée sous le carton, presseur à vérin, capteur dans la pince. Préhenseur de 24 kg. Saisir : 1,00 s ; déposer : 0,70 s, retrait de la fourche compris.

Dans les deux cas, le déplacement prend 0,60 s à l'aller et 0,60 s au retour.

1. Tracez le FAST de FT2 avec les deux options séparées par « ou ».
2. Calculez, pour chaque option, la charge portée par le robot et le temps de cycle.
3. Choisissez une option et justifiez par les chiffres.

**Solution.**

![FAST de la fonction FT2, saisir le carton, avec deux alternatives : maintenir le carton par le dessus (générateur de vide Venturi, 4 ventouses de 50 mm, vacuostat ; préhenseur de 15 kg, cycle 2,2 s) ou porter le carton par le dessous (fourche à dents, presseur à vérin, capteur dans la pince ; préhenseur de 24 kg, cycle 2,9 s, au-dessus de 2,5 s)](img/fast-pivot.svg)

**Sur le schéma.**

- **Case violette.** FT2, la fonction à réaliser, placée à gauche : elle joue ici le rôle de racine.
- **Rond orange « ou ».** Il sépare les deux options : une seule sera construite.
- **Cases bleues et vertes.** Chaque option a trois fonctions, et une solution par fonction.
- **Cadre bleu.** Option A : 27 kg portés, cycle de 2,2 s, retenue.
- **Cadre rouge.** Option B : 36 kg portés, cycle de 2,9 s, écartée.
- **Interprétation.** Les deux branches remplissent la même fonction ; seuls les chiffres les départagent.

Option A : le robot porte $15 + 12 = 27$ kg, soit 67,5 % de sa charge utile ; le cycle vaut 2,2 s. Option B : il porte $24 + 12 = 36$ kg, soit 90 % ; le cycle vaut 2,9 s.

L'option B dépasse les 2,5 s du nouveau format : elle ne donnerait que $60 / 2{,}9 \approx 20{,}7$ cartons/min, au lieu de 24. On retient l'option A. Dans le FAST de FP1, l'option B restera en pointillés, avec la raison de son rejet.

::: demonstration

**Données.** Charge utile $C_u = 40$ kg ; carton $m = 12$ kg ; temps disponible $t_d = 2{,}5$ s. Option A : préhenseur 15 kg, saisir 0,65 s, déposer 0,35 s. Option B : préhenseur 24 kg, saisir 1,00 s, déposer 0,70 s. Déplacement : 0,60 s à l'aller et au retour.

**On cherche.** La charge portée et le cycle de chaque option, puis le choix.

**Raisonnement.** Raisonnement par disjonction de cas : l'option A, puis l'option B ; ces deux cas couvrent toutes les propositions de l'intégrateur.

**Étape 1, la relation.** Les branches saisir, déplacer et déposer se suivent ; le retour se fait en même temps que la détection, plus courte. On additionne donc :

$$T = t_{\text{saisir}} + t_{\text{aller}} + t_{\text{déposer}} + t_{\text{retour}}$$

**Étape 2, les deux cas.** On calcule chaque option et on la compare aux deux limites.

:::: calcul Charge et cycle des deux options
- [3] Cas A, charge portée : $15 + 12 = 27$ kg, et $\dfrac{27}{40} = 0{,}675$, soit 67,5 % de la charge utile.
- [3] Cas A, cycle : $T_A = 0{,}65 + 0{,}60 + 0{,}35 + 0{,}60 = 2{,}20$ s.
- [4] On compare au temps disponible : $2{,}20 \leq 2{,}5$ s, avec une marge de $2{,}5 - 2{,}20 = 0{,}30$ s.
- [3] Cas B, charge portée : $24 + 12 = 36$ kg, et $\dfrac{36}{40} = 0{,}90$, soit 90 % de la charge utile.
- [3] Cas B, cycle : $T_B = 1{,}00 + 0{,}60 + 0{,}70 + 0{,}60 = 2{,}90$ s.
- [4] On compare : $2{,}90 > 2{,}5$ s ; la cadence possible vaut $\dfrac{60}{2{,}90} \approx 20{,}7$ cartons/min, moins que 24.
- [4] Les deux options restent sous la charge utile, car $27 \leq 40$ et $36 \leq 40$ : la charge ne les départage pas.
- [1] Résultat :

  $$T_A = 2{,}2\ \text{s} \leq 2{,}5\ \text{s} < T_B = 2{,}9\ \text{s}$$

::::

**Étape 3, la décision.** Or le critère de cadence au nouveau format est de flexibilité F0, donc non négociable : l'option B est éliminée, l'option A tient le critère.

**Conclusion.** On retient l'option A, par ventouses : 27 kg portés, cycle de 2,2 s et marge de 0,3 s ; la pince à fourche, à 2,9 s, est écartée.

:::

```python run
PAYLOAD_KG = 40
CARTON_MASS_KG = 12
SECONDS_PER_MINUTE = 60
CARTONS_PER_MINUTE = 24
MOVE_OUT_S = 0.60
MOVE_BACK_S = 0.60
PERCENT = 100
OPTIONS = {
    "A (ventouses)": {"gripper_kg": 15, "grasp_s": 0.65, "release_s": 0.35},
    "B (fourche)": {"gripper_kg": 24, "grasp_s": 1.00, "release_s": 0.70},
}


def french(value, decimals):
    return f"{value:.{decimals}f}".replace(".", ",")


available = SECONDS_PER_MINUTE / CARTONS_PER_MINUTE
for name, option in OPTIONS.items():
    load = option["gripper_kg"] + CARTON_MASS_KG
    load_share = load / PAYLOAD_KG * PERCENT
    cycle = (option["grasp_s"] + MOVE_OUT_S
             + option["release_s"] + MOVE_BACK_S)
    rate = SECONDS_PER_MINUTE / cycle
    kept = cycle <= available and load <= PAYLOAD_KG
    verdict = "retenue" if kept else "écartée"
    print(f"Option {name} : {load} kg ({french(load_share, 1)} %), "
          f"cycle {french(cycle, 1)} s, "
          f"{french(rate, 1)} cartons/min -> {verdict}")
```

# Ce qu'il faut retenir

- Le diagramme FAST relie une fonction de service aux fonctions techniques, puis aux solutions constructives.

- On le lit « comment ? » vers la droite, « pourquoi ? » vers la gauche, « quand ? » verticalement.

- Une fonction s'écrit avec un verbe à l'infinitif, une solution avec un nom ; une seule solution par branche terminale.

- « Ou » sépare des alternatives ; on garde l'alternative écartée en pointillés, avec sa raison.

- Chaque branche terminale se chiffre : force de la ventouse, nombre de ventouses.

  - $\boldsymbol{F = \Delta p \times S}$

  - $\boldsymbol{n \times F \geq s\,m\,(g + a)}$

- Les branches successives ajoutent leurs durées ; les simultanées ne comptent que pour la plus longue.

  - $\boldsymbol{T = \sum t_i \leq t_d = \dfrac{60}{c_c}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Descendre de la fonction de service au composant | poser « comment ? » vers la droite | Règle 1 |
| Vérifier qu'une case est bien placée | poser « pourquoi ? » vers la gauche | Règle 1 |
| Ranger des fonctions de même rang | « quand ? », « et », « ou » | Règle 2 |
| Écrire une case | verbe à l'infinitif (fonction), nom (solution) | Règle 3 |
| Repérer une fonction trop large | deux solutions sur une même branche terminale | Règle 3 |
| Calculer la force d'une ventouse | $F = \Delta p \times S$, $S = \pi d^2 / 4$ | Règle 4 |
| Calculer le nombre de ventouses | $n \geq s\,m\,(g + a) / F$, arrondi à l'entier supérieur | Règle 4 |
| Vérifier le temps de cycle | somme des branches successives, comparée à $60 / c_c$ | Règle 5 |
| Choisir entre deux alternatives | chiffrer chaque branche « ou » sur les critères F0 | Exercice 3 |

# Ressources et liens

- [Le diagramme FAST en analyse fonctionnelle](https://www.youtube.com/results?search_query=diagramme+FAST+analyse+fonctionnelle)
- [Fonctions techniques et solutions constructives](https://www.youtube.com/results?search_query=fonction+technique+solution+constructive+FAST)
- [Calculer la force de maintien d'une ventouse](https://www.youtube.com/results?search_query=calcul+force+ventouse+d%C3%A9pression+pr%C3%A9henseur)
- [Générateur de vide à effet Venturi](https://www.youtube.com/results?search_query=g%C3%A9n%C3%A9rateur+de+vide+venturi+fonctionnement)
- [NF EN 12973, management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-12973/value-management/fa164076/84790)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
