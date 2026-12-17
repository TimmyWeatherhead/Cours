---
id: Timmy-MGT-PRE-WCHE-001
titre: Waterfall et chemin critique : séquencer quand tout se tient
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [industrie, waterfall, planning]
ordre: 3
resume: Le séquencement prédictif complet — phases en cascade, réseau de tâches, calcul du chemin critique avec dates au plus tôt et au plus tard, marges totales et libres, diagramme de Gantt — appliqué à l'installation d'une ligne de conditionnement de 70 jours.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK (PMI), ordonnancement** · **Vient de** : [Cycle en V](cycle-en-v.md) · **Sert à** : [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel » (planification : PERT, Gantt, chemin critique) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « échéancier »

# Ce que la méthode représente

## Le problème que le séquencement résout

Le [cycle en V](cycle-en-v.md) dit **quoi** valider à chaque niveau. Il ne dit pas **quand** chaque tâche peut démarrer, ni **combien de retard** elle peut prendre sans décaler la fin.

Or un chantier d'installation n'est pas une file de tâches égales. Certaines en bloquent dix autres ; d'autres peuvent glisser de deux semaines sans conséquence.

Le modèle en cascade (Waterfall) répond avec deux outils complémentaires :

- la **cascade de phases** : on n'ouvre une phase que lorsque la précédente est terminée et validée ;
- le **réseau de tâches** : les dépendances sont dessinées, et l'on calcule sur ce réseau le chemin critique.

La cascade n'est pas une caricature à abattre. Quand les phases s'empilent physiquement, le séquencement strict est la réalité du chantier : on ne monte pas une machine avant le génie civil, on ne câble pas avant le montage.

L'erreur est de l'imposer là où les tâches sont indépendantes.

::: facile
Certaines tâches doivent attendre la fin d'autres tâches.
On les fait donc en **cascade**, l'une après l'autre.
On veut savoir quand chaque tâche peut commencer.
On veut aussi savoir quel retard chaque tâche peut prendre.
:::

## Le réseau de tâches : dessiner les dépendances

Chaque tâche est un nœud qui porte sa durée. Chaque flèche se lit « ne peut commencer que si ».

Le modèle de base est la dépendance fin-début : B démarre quand A finit. D'autres liens existent (début-début, avec avance), mais un réseau propre en fin-début suffit pour tout calculer (dessin 1).

```mermaid
flowchart TB
    A["A Préparation local<br/>10 j"] --> D["D Génie civil<br/>15 j"]
    B["B Commande équipements<br/>30 j"] --> C["C Réception<br/>5 j"]
    C --> E["E Montage mécanique<br/>10 j"]
    D --> E
    E --> F["F Câblage<br/>8 j"]
    E --> G["G Automatisme<br/>12 j"]
    F --> H["H Paramétrage<br/>4 j"]
    G --> H
    H --> I["I QI<br/>3 j"]
    H --> K["K Formation<br/>4 j"]
    I --> J["J QO<br/>5 j"]
    J --> L["L Lancement<br/>1 j"]
    K --> L
```

Ce réseau est celui de l'exemple travaillé. Il compte 12 tâches, deux départs (le local et la commande des équipements), une jonction au montage mécanique et deux qualifications en fin de chantier : la qualification d'installation (QI) puis la qualification opérationnelle (QO).

> **À retenir** : le chemin critique est la chaîne de dépendances la plus longue du réseau. C'est elle qui fixe la durée du projet, et aucune de ses tâches ne tolère un jour de retard.

::: facile
Chaque tâche a une durée.
Une flèche dit : B commence quand A est finie.
On obtient un **réseau de tâches**.
Les tâches sans marge forment le **chemin critique**.
:::

# Les règles et les indicateurs

## Les dates au plus tôt : quand peut-on démarrer ?

On note $ES$ (*early start*) le début au plus tôt d'une tâche, $EF$ (*early finish*) sa fin au plus tôt et $d$ sa durée. Le calcul va de gauche à droite.

- Une tâche sans prédécesseur démarre au jour 0.
- Une tâche qui a des prédécesseurs démarre au **maximum** de leurs fins au plus tôt : c'est la règle de la jonction.
- Sa fin au plus tôt vaut $EF = ES + d$.

$$ES_{\text{E}} = \max(EF_{\text{C}},\ EF_{\text{D}})$$

Le montage E ne peut commencer que lorsque la réception C **et** le génie civil D sont terminés.

**Ce que cela représente.**

- **Données.** La réception C finit au jour 35, le génie civil D au jour 25.
- **Méthode.** On prend le dernier arrivé : $ES_{\text{E}} = \max(35,\ 25)$.
- **Résultat.** Le montage démarre au jour $ES_{\text{E}} = 35$.
- **Interprétation.** Les dates au plus tôt décrivent le chantier pressé, où chaque équipe enchaîne dès qu'elle le peut. Rien ne peut finir avant (dessin 2).

![Réseau de tâches du chantier de conditionnement avec dates au plus tôt affichées sur chaque nœud, chemin critique B → C → E → G → H → I → J → L en rouge et 70 jours de durée totale](img/waterfall-reseau.svg)

**Sur le schéma.**

- **Nœuds.** Chaque nœud affiche sa durée, puis $ES$ et $EF$ : par exemple « ES 35 · EF 45 » pour le montage.
- **Chaîne rouge.** B → C → E → G → H → I → J → L, de durée 70 jours.
- **Interprétation.** La fin au plus tôt du lancement, $EF_{\text{L}} = 70$, est la durée minimale du projet.

## Les dates au plus tard et la marge totale

On note $LS$ (*late start*) et $LF$ (*late finish*) le début et la fin au plus tard. Le calcul va de droite à gauche, à partir de la date de fin.

- La dernière tâche finit au plus tard à la durée du projet.
- Une tâche qui a des successeurs finit au plus tard au **minimum** de leurs débuts au plus tard.
- Son début au plus tard vaut $LS = LF - d$.

La **marge totale** $MT$ d'une tâche est le retard qu'elle peut prendre sans décaler la fin du projet :

$$MT = LS - ES = LF - EF$$

Une tâche de marge totale nulle est sur le **chemin critique**.

**Ce que cela représente.**

- **Données.** La formation K démarre au plus tôt au jour 61 ; elle doit finir au plus tard au jour 69, pour que le lancement L démarre.
- **Méthode.** $LS_{\text{K}} = 69 - 4 = 65$, puis $MT_{\text{K}} = 65 - 61$.
- **Résultat.** La formation dispose de $MT_{\text{K}} = 4$ jours de marge.
- **Interprétation.** La marge est un stock de temps qui se consomme en silence. Quatre jours de retard ne changent rien ; le cinquième décale tout le chantier.

Le pilotage du chantier consiste donc à suivre les marges restantes, pas seulement les dates (dessin 3).

## La marge libre : le retard sans gêner personne

La **marge libre** $ML$ est plus stricte : c'est le retard qu'une tâche peut prendre **sans décaler aucune autre tâche**. Pour une tâche qui a des successeurs :

$$ML = \min\left(ES_{\text{successeurs}}\right) - EF$$

La marge libre n'est jamais supérieure à la marge totale. Elle lui est inférieure quand la marge est **partagée** avec les tâches qui suivent sur la même branche.

**Ce que cela représente.**

- **Données.** La préparation A finit au plus tôt au jour 10 ; son seul successeur, le génie civil D, démarre au plus tôt au jour 10.
- **Méthode.** $ML_{\text{A}} = ES_{\text{D}} - EF_{\text{A}} = 10 - 10$, alors que $MT_{\text{A}} = 20 - 10 = 10$.
- **Résultat.** $ML_{\text{A}} = 0$ jour pour $MT_{\text{A}} = 10$ jours.
- **Interprétation.** Les 10 jours de marge appartiennent à la branche A → D. Si A les consomme, D n'en a plus aucun.

La formation K, elle, a $ML_{\text{K}} = ES_{\text{L}} - EF_{\text{K}} = 69 - 65 = 4$ jours, égale à sa marge totale : son successeur L attend déjà la fin de la qualification J.

La marge libre dit qui paie le retard : la tâche seule, tant qu'elle reste dans sa marge libre ; les tâches suivantes au-delà ; le projet entier au-delà de la marge totale.

## Le diagramme de Gantt : le réseau vu dans le temps

Le diagramme de Gantt reporte le réseau sur un calendrier. Chaque tâche est une barre ; les marges sont hachurées derrière les barres ; le chemin critique est mis en évidence.

C'est le document de pilotage du chantier, mais il **dérive** du réseau. Si les dépendances changent, on recalcule le réseau, puis le Gantt ; jamais l'inverse (dessin 3).

![Diagramme de Gantt du chantier de conditionnement : les 12 tâches en barres bleues, les 8 tâches du chemin critique surlignées en rouge, les marges en hachuré gris derrière les barres non critiques (génie civil 10 jours, câblage 4 jours, formation 4 jours), durée totale 70 jours](img/waterfall-gantt.svg)

**Sur le schéma.**

- **Drapeaux.** Les 8 tâches marquées ⚑ ont une marge totale nulle.
- **Hachures.** 10 jours derrière A et D, qui se partagent la même marge ; 4 jours derrière F et K.
- **Interprétation.** La ligne pointillée du jour 70 est calculée par le réseau, pas choisie.

## Le raccourcissement : compression et chevauchement

Quand la durée critique est trop longue, deux leviers existent.

La **compression** (*crashing*) ajoute des moyens sur une tâche critique, contre un coût par jour gagné :

$$c = \frac{\text{coût de l'accélération}}{\text{nombre de jours gagnés}}$$

Le **chevauchement** (*fast-tracking*) fait se recouvrir deux tâches critiques successives, contre un risque de reprise. Câbler pendant que le montage se termine fait gagner quelques jours, mais oblige à refaire du câblage si le montage est corrigé.

Les règles de choix :

- on comprime d'abord la tâche critique au **plus faible coût par jour gagné** ;
- on recalcule le chemin critique après chaque compression, car une autre chaîne peut devenir critique ;
- on ne chevauche que des tâches dont la reprise reste réversible et bon marché (dessin 4).

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| $ES$ / $EF$ | Début / fin au plus tôt | Montage E : ES 35, EF 45 |
| $LS$ / $LF$ | Début / fin au plus tard | Formation K : LS 65, LF 69 |
| $MT$ | Marge totale, en jours | Génie civil D : 10 jours |
| $ML$ | Marge libre, en jours | Câblage F : 4 jours ; préparation A : 0 jour |
| Chemin critique | Chaîne la plus longue, marge nulle | B → C → E → G → H → I → J → L |
| Compression | Accélération payante d'une tâche critique | Commande expresse : 2 000 € par jour |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>quoi valider"] --> W["Waterfall et chemin critique<br/>quand et combien de marge"]
    W --> P["PRINCE2<br/>gouverner par étapes"]
    W --> SG["Stage-Gate<br/>décider aux portes"]
```

Le réseau donne une horloge au [cycle en V](cycle-en-v.md). Le V dit que la qualification opérationnelle J valide les exigences du client. Le réseau dit qu'elle démarre au jour 64, et qu'aucun retard n'est pardonné aux 6 tâches critiques qui la précèdent.

La pensée en phases et en preuves reste celle du V ; l'apport du réseau est le calcul des marges.

[PRINCE2](prince2.md) gouverne ensuite ces cascades : chaque étape est un paquet de tâches avec ses tolérances de délai et de coût. Un planning à marges calculées rend ces tolérances vérifiables.

[Stage-Gate](stage-gate.md) reprend la même logique aux portes : la porte d'entrée en développement exige un planning critique crédible, c'est-à-dire un réseau, pas une liste de souhaits.

# Exemple travaillé

Une usine de boissons installe une ligne de conditionnement. Le réseau compte 12 tâches, durées en jours ouvrés (dessin 1). La direction veut produire en 70 jours.

**Étape 1 — Dates au plus tôt, de gauche à droite.**

- A : 0 → 10 ; B : 0 → 30.
- D suit A : 10 → 25. C suit B : 30 → 35.
- E attend le dernier des deux : $\max(25,\ 35) = 35$, donc 35 → 45.
- F : 45 → 53 ; G : 45 → 57.
- H attend le dernier : $\max(53,\ 57) = 57$, donc 57 → 61.
- I : 61 → 64 ; K : 61 → 65 ; J suit I : 64 → 69.
- L attend J et K : $\max(69,\ 65) = 69$, donc 69 → 70.

**Étape 2 — Dates au plus tard, de droite à gauche.**

- L : LF 70, LS 69. J : LF 69, LS 64. K : LF 69, LS 65.
- I : LF 64, LS 61. H : LF $\min(61,\ 65) = 61$, LS 57.
- G : LF 57, LS 45. F : LF 57, LS 49.
- E : LF $\min(49,\ 45) = 45$, LS 35.
- C : LF 35, LS 30. B : LF 30, LS 0.
- D : LF 35, LS 20. A : LF 20, LS 10.

**Étape 3 — Marges et chemin critique.** Les marges totales valent $MT = LS - ES$ :

- A : $10 - 0 = 10$ ; D : $20 - 10 = 10$ ;
- F : $49 - 45 = 4$ ; K : $65 - 61 = 4$ ;
- toutes les autres tâches : 0.

Le chemin critique est **B → C → E → G → H → I → J → L**. La somme de ses durées vaut $30 + 5 + 10 + 12 + 4 + 3 + 5 + 1 = 70$ jours : c'est bien la durée du projet. ✓

**Étape 4 — Lire les marges comme des risques.** Le génie civil peut glisser de 10 jours, à condition que la préparation n'ait rien consommé : leur marge est commune. Le câblage et la formation tolèrent 4 jours chacun.

Tout retard sur une tâche critique se reporte en entier sur la mise en production. La surveillance se concentre sur la commande B : c'est la tâche critique la plus longue, et elle dépend d'un fournisseur extérieur (dessin 2).

**Étape 5 — Raccourcir si le marché l'exige.** La direction demande 64 jours. Trois leviers sont chiffrés :

- commande expresse B : de 30 à 24 jours, à 2 000 € par jour gagné ;
- automatisme G confié à un prestataire : de 12 à 9 jours, à 2 800 € par jour ;
- montage E par une équipe doublée : de 10 à 7 jours, à 3 500 € par jour.

:::: calcul Le coût de chaque scénario à 64 jours

- [2] Le coût d'un levier est le coût par jour multiplié par les jours gagnés :

  $$\text{coût} = c \times n$$

- [3] Commande expresse seule, 6 jours gagnés :

  $$6 \times 2\,000 = 12\,000\ \text{€}$$

- [4] Automatisme et montage réunis, $3 + 3 = 6$ jours gagnés :

  $$3 \times 2\,800 + 3 \times 3\,500 = 8\,400 + 10\,500$$

- [3] Le second scénario coûte donc :

  $$8\,400 + 10\,500 = 18\,900\ \text{€}$$

- [1] Résultat :

  $$12\,000\ \text{€} < 18\,900\ \text{€}$$

::::

La commande expresse seule suffit. Le chemin critique recalculé vaut $24 + 5 + 10 + 12 + 4 + 3 + 5 + 1 = 64$ jours. La branche A → D finit au jour 25, avant la réception au jour 29 : elle ne devient pas critique (dessin 4).

![Arbitrage crashing : trois barres de coût par jour gagné (commande expresse 2 000 €/jour, automatisme 2 800 €/jour, montage doublé 3 500 €/jour) et le total de chaque scénario ; la commande expresse seule atteint 64 jours pour 12 000 euros](img/waterfall-crashing.svg)

**Sur le schéma.**

- **Barres.** Elles se lisent en euros par jour gagné ; la plus courte est la commande expresse, à 2 000 €.
- **Totaux.** 12 000 € pour B ; $8\,400 + 10\,500 = 18\,900$ € pour G et E réunis.
- **Interprétation.** G et E ne servent que si le fournisseur refuse la commande expresse.

Suivi de chantier : où en est-on au jour 30 ? La préparation A a pris 3 jours de retard, le génie civil D 1 jour, la commande B 2 jours. Le programme refait le calcul au plus tôt avec ces retards.

```python run
# Recalcul au plus tôt du chantier avec les retards constatés au jour 30
durations = {"A": 10, "B": 30, "C": 5, "D": 15, "E": 10, "F": 8,
             "G": 12, "H": 4, "I": 3, "K": 4, "J": 5, "L": 1}
predecessors = {"A": [], "B": [], "C": ["B"], "D": ["A"], "E": ["C", "D"],
                "F": ["E"], "G": ["E"], "H": ["F", "G"], "I": ["H"],
                "K": ["H"], "J": ["I"], "L": ["J", "K"]}
delays = {"A": 3, "D": 1, "B": 2}


def finish_dates(extra):
    finish = {}
    for task in durations:  # tâches rangées dans l'ordre des dépendances
        start = max((finish[p] for p in predecessors[task]), default=0)
        finish[task] = start + durations[task] + extra.get(task, 0)
    return finish


planned = finish_dates({})
actual = finish_dates(delays)
print(f"fin prévue : jour {planned['L']}")
print(f"génie civil D : fin au jour {actual['D']} (réception C au jour {actual['C']})")
print(f"fin recalculée : jour {actual['L']} ; glissement : {actual['L'] - planned['L']} j")
```

La branche A → D a perdu $3 + 1 = 4$ de ses 10 jours de marge : elle finit au jour 29, avant la réception retardée au jour 37. La commande B, elle, n'avait aucune marge : ses 2 jours de retard repoussent la fin de 70 à 72 jours.

C'est toute la différence entre du bruit et une alerte.

# Pièges classiques

> **Piège classique** : prendre la tâche la plus longue pour la tâche critique. Le chemin critique est une propriété du **réseau**, pas des durées prises une à une.
>
> Contre-exemple : raccourcir le génie civil D de 15 à 5 jours ne fait gagner aucun jour, car le montage E attend toujours la réception C, au jour 35.
>
> Détection : recalculer le chemin critique après chaque modification, jamais raisonner tâche par tâche.

> **Piège n°2** : annoncer la date au plus tôt comme un engagement. Le chemin critique au plus tôt ne contient **aucune réserve** : un jour de pluie sur une tâche critique, et l'engagement est rompu.
>
> Un chantier réaliste garde une réserve de projet, ici 5 à 7 jours sur 70 (7 à 10 %), placée **en fin de réseau**, et s'engage sur la date qui l'inclut.
>
> Détection : si la date annoncée est égale à la somme des durées critiques, il n'y a aucune réserve.

> **Piège n°3** : dessiner le Gantt à la main, sans réseau derrière. Un tel Gantt invente des chevauchements impossibles, comme un câblage F qui démarre avant la fin du montage E, ou des marges fantômes.
>
> Le calcul au plus tôt et au plus tard donne des dates **démontrables** ; le Gantt décoratif ne survit pas à la première revue de chantier.
>
> Détection : prendre trois tâches au hasard et vérifier que chaque début est le maximum des fins de ses prédécesseurs réels.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les dates au plus tôt d'un changement d'outil

**Difficulté : 1/5**

Le changement d'outil d'une presse compte quatre tâches :

- A Démontage, 3 h ;
- B Réglage du nouvel outil, 5 h, après A ;
- C Nettoyage de la table, 2 h, après A ;
- D Essais, 4 h, après B et C.

1. Calculer les dates de début et de fin au plus tôt de chaque tâche.
2. Donner la durée du changement d'outil et son chemin critique.
3. De combien d'heures le nettoyage C peut-il glisser sans retarder les essais ?

**Solution.**

1. **Dates au plus tôt.** A : 0 → 3 ; B : 3 → 8 ; C : 3 → 5 ; D démarre au plus grand des deux, $\max(8\,;\,5) = 8$, et finit à 12.

2. **Durée.** 12 h, par le chemin critique A → B → D : $3 + 5 + 4 = 12$.

3. **Marge de C.** C finit à 5 h et D attend 8 h : C peut glisser de 3 h.

::: demonstration

**Données.** Durées A = 3, B = 5, C = 2, D = 4 h ; liens A → B, A → C, B → D, C → D.

**On cherche.** Les dates au plus tôt, la durée et la marge de C.

**Raisonnement.** Démonstration directe : une tâche démarre au plus tôt à la plus grande des fins au plus tôt de ses prédécesseurs (règle du max) ; elle finit à son début plus sa durée.

Début et fin de B et de C, qui suivent tous deux A :

$$ES_B = ES_C = EF_A = 3 \qquad EF_B = 3 + 5 = 8 \qquad EF_C = 3 + 2 = 5$$

Jonction en D, règle du max :

$$ES_D = \max(8\,;\,5) = 8 \qquad EF_D = 8 + 4 = 12$$

La marge de C est l'écart entre le début de D et la fin de C : $8 - 5 = 3$ h.

**Conclusion.** Le changement d'outil dure 12 h, par le chemin critique A → B → D ; le nettoyage C a 3 h de marge.

:::

```python run
TASKS = {"A": (3, []), "B": (5, ["A"]), "C": (2, ["A"]), "D": (4, ["B", "C"])}

finish = {}
for name, (duration, before) in TASKS.items():   # ordre déjà topologique
    start = max((finish[p] for p in before), default=0)
    finish[name] = start + duration
    print(f"{name} : début {start} h, fin {finish[name]} h")
print(f"durée totale : {max(finish.values())} h")
print(f"marge de C : {finish['D'] - TASKS['D'][0] - finish['C']} h")
```

![Exercice 1, Gantt exact du changement d'outil de 0 à 12 h : A de 0 à 3 h, B de 3 à 8 h et D de 8 à 12 h en rouge (chemin critique) ; C de 3 à 5 h en bleu, suivi de 3 h de marge hachurée jusqu'à 8 h](img/waterfall-changement-outil.svg)

**Sur le graphe.**

- **Barres rouges.** A, B et D s'enchaînent sans trou : c'est le chemin critique de 12 h.
- **Barre bleue.** C finit à 5 h ; la zone hachurée montre ses 3 h de marge avant les essais.
- **Interprétation.** Accélérer le nettoyage ne sert à rien : seul le réglage B, critique, raccourcit l'arrêt de la presse.

## Exercice 2 — Calculer un chemin critique sur un petit réseau

**Difficulté : 2/5**

On installe un convoyeur entre deux ateliers. Les tâches sont :

- A Tranchée, 5 j ; B Commande du convoyeur, 8 j ;
- C Pose du câble, 3 j, après A ; D Montage du convoyeur, 6 j, après B ;
- E Raccordement, 2 j, après C et D ; F Essais, 4 j, après E.

1. Calculer les dates au plus tôt et la durée du projet.
2. Calculer les dates au plus tard et les marges totales.
3. Identifier le chemin critique et le vérifier par la somme des durées.

**Solution.**

1. Au plus tôt : A 0 → 5 ; B 0 → 8 ; C 5 → 8 ; D 8 → 14. E attend le dernier : $\max(8,\ 14) = 14$, donc 14 → 16. F : 16 → 20. Le projet dure 20 jours.

2. Au plus tard : F (16 ; 20), E (14 ; 16), D (8 ; 14), C (11 ; 14), B (0 ; 8), A (6 ; 11). Les marges totales valent 6 jours pour A et C, 0 pour les autres.

3. Le chemin critique est **B → D → E → F**. La tranchée et le câble se partagent 6 jours de marge (dessin 5).

::: demonstration

**Données.** Durées $d_{\text{A}} = 5$, $d_{\text{B}} = 8$, $d_{\text{C}} = 3$, $d_{\text{D}} = 6$, $d_{\text{E}} = 2$, $d_{\text{F}} = 4$ ; liens A → C, B → D, C → E, D → E, E → F.

**On cherche.** La durée du projet et la marge totale de chaque tâche.

**Raisonnement.** Démonstration directe : on applique la règle de la jonction au plus tôt, puis la règle du minimum au plus tard.

Le raccordement attend la fin de C et de D :

$$ES_{\text{E}} = \max(EF_{\text{C}},\ EF_{\text{D}}) = \max(5 + 3,\ 8 + 6) = 14$$

La fin du projet s'en déduit :

$$EF_{\text{F}} = 14 + 2 + 4 = 20$$

Au plus tard, la pose du câble doit finir quand le raccordement doit commencer :

$$LF_{\text{C}} = LS_{\text{E}} = 20 - 4 - 2 = 14$$

Sa marge totale est donc :

$$MT_{\text{C}} = LF_{\text{C}} - EF_{\text{C}} = 14 - 8 = 6$$

La tranchée doit finir quand la pose doit commencer :

$$MT_{\text{A}} = LS_{\text{C}} - EF_{\text{A}} = (14 - 3) - 5 = 6$$

Sur la branche B → D, le même calcul donne une marge nulle :

$$MT_{\text{D}} = LS_{\text{E}} - EF_{\text{D}} = 14 - 14 = 0$$

**Conclusion.** Le projet dure 20 jours ; le chemin critique est B → D → E → F, de durée $8 + 6 + 2 + 4 = 20$ jours, et A et C ont 6 jours de marge totale.

:::

```python run
durations = {"A": 5, "B": 8, "C": 3, "D": 6, "E": 2, "F": 4}
predecessors = {"A": [], "B": [], "C": ["A"], "D": ["B"], "E": ["C", "D"], "F": ["E"]}
successors = {t: [s for s in durations if t in predecessors[s]] for t in durations}

early_finish = {}
for task in durations:
    start = max((early_finish[p] for p in predecessors[task]), default=0)
    early_finish[task] = start + durations[task]
project = max(early_finish.values())

late_start = {}
for task in reversed(list(durations)):
    finish = min((late_start[s] for s in successors[task]), default=project)
    late_start[task] = finish - durations[task]

print(f"durée du projet : {project} jours")
for task in durations:
    margin = late_start[task] - (early_finish[task] - durations[task])
    print(f"{task} : marge totale {margin} j{' (critique)' if margin == 0 else ''}")
```

![Gantt de l'exercice 2 : convoyeur en 20 jours, chemin critique B → D → E → F en rouge, tranchée et câble en bleu avec 6 jours de marge hachurée](img/waterfall-ex1-gantt.svg)

**Sur le schéma.**

- **Barres rouges.** Commande, montage, raccordement et essais se suivent sans espace : aucune marge entre elles.
- **Barres bleues.** La tranchée et le câble sont suivis de 6 jours hachurés avant le raccordement.
- **Interprétation.** La somme $8 + 6 + 2 + 4 = 20$ jours retrouve la durée du projet.

## Exercice 3 — Suivre la consommation des marges

**Difficulté : 3/5**

Sur le chantier de conditionnement (70 jours), le câblage F démarre au jour 45 avec 4 jours de marge. Le câblage prend 2 jours de retard, puis l'automatisme G, critique, en prend 1.

1. Le retard du câblage décale-t-il le paramétrage H ?
2. Quel est l'effet du retard de l'automatisme ?
3. Conclure sur la date de mise en production.

**Solution.**

1. Le câblage finit au jour $53 + 2 = 55$, avant la fin de l'automatisme au jour 57. Le paramétrage démarre toujours au jour 57 ; il reste 2 jours de marge au câblage.

2. L'automatisme finit au jour 58 au lieu de 57. Le paramétrage démarre au jour 58, et toute la fin de la chaîne critique glisse d'un jour.

3. La mise en production passe du jour 70 au jour 71. Seul le retard de la tâche critique compte ; le câblage a consommé en silence la moitié de sa marge (dessin 6).

::: demonstration

**Données.** $EF_{\text{F}} = 53$ avec un retard de 2 jours ; $EF_{\text{G}} = 57$ avec un retard de 1 jour ; durée prévue 70 jours.

**On cherche.** La nouvelle date de début du paramétrage H et la nouvelle fin du projet.

**Raisonnement.** Démonstration directe : on applique la règle de la jonction en H avec les fins retardées.

Le câblage retardé finit au jour :

$$EF'_{\text{F}} = 53 + 2 = 55$$

L'automatisme retardé finit au jour :

$$EF'_{\text{G}} = 57 + 1 = 58$$

Le paramétrage attend le dernier des deux :

$$ES'_{\text{H}} = \max(55,\ 58) = 58$$

Toutes les tâches suivantes sont critiques, donc la fin glisse du même écart :

$$70 + (58 - 57) = 71$$

**Conclusion.** Le paramétrage démarre au jour 58 et la mise en production passe au jour 71 : seul le jour de retard critique se reporte sur la fin.

:::

```python run
early_finish_wiring, delay_wiring = 53, 2
early_finish_automation, delay_automation = 57, 1
planned_end = 70

start_setup = max(early_finish_wiring + delay_wiring,
                  early_finish_automation + delay_automation)
remaining_margin = early_finish_automation - (early_finish_wiring + delay_wiring)
print(f"début du paramétrage : jour {start_setup}")
print(f"marge restante du câblage avant le retard de G : {remaining_margin} j")
print(f"mise en production : jour {planned_end + start_setup - early_finish_automation}")
```

![Graphe de l'exercice 3 : marges restantes des tâches F et G au fil des jours, la marge du câblage qui descend de 4 à 2 jours sans effet projet, puis le retard critique de l'automatisme qui décale la fin de 1 jour](img/waterfall-ex2-graphe.svg)

**Sur le graphe.**

- **Ligne bleue.** La marge du câblage descend de 4 à 2 jours au jour 53 ; la fin reste au jour 70.
- **Ligne rouge.** La marge de l'automatisme est nulle dès le départ : le retard du jour 57 n'a rien pour l'absorber.
- **Interprétation.** $4 - 2 = 2$ jours de marge restent au câblage ; le projet glisse de $0 + 1 = 1$ jour.

## Exercice 4 — Qui paie le retard ? Marge totale et marge libre

**Difficulté : 3/5**

Un réseau de cinq tâches, en jours :

- A Plans, 4 j ; B Approvisionnement, 12 j ;
- C Usinage, 3 j, après A ; D Contrôle, 2 j, après C ;
- E Montage, 5 j, après B et D.

1. Calculer les dates au plus tôt, la durée et les dates au plus tard.
2. Calculer la marge totale et la marge libre de A, C et D.
3. A prend 2 jours de retard : qui en subit l'effet ? Et si C en prend 4 ?

**Solution.**

1. **Dates.** Au plus tôt : A 0 → 4, C 4 → 7, D 7 → 9, B 0 → 12, E $\max(12\,;\,9) = 12$ → 17. Durée 17 jours, chemin critique B → E. Au plus tard : E 12 → 17, D 10 → 12, C 7 → 10, A 3 → 7.

2. **Marges.** Marges totales : 3 jours pour A, C et D, une marge **partagée** par la branche. Marges libres : 0 pour A, 0 pour C, 3 pour D.

3. **Retards.** Avec 2 jours de retard, A décale C et D, mais pas E : la branche consomme 2 de ses 3 jours. Avec 4 jours de retard, C dépasse la marge totale d'un jour : E et le projet glissent d'un jour, à 18 jours.

::: demonstration

**Données.** A = 4, B = 12, C = 3, D = 2, E = 5 jours ; liens A → C → D → E et B → E.

**On cherche.** Les dates, les marges totales $MT = LS - ES$ et les marges libres $ML = \min(ES_{\text{successeurs}}) - EF$.

**Raisonnement.** Démonstration directe : passe aller avec la règle du max, passe retour avec la règle du min, puis formules des marges.

Passe aller, puis jonction en E :

$$EF_D = 4 + 3 + 2 = 9 \qquad ES_E = \max(12\,;\,9) = 12 \qquad EF_E = 17$$

Passe retour depuis $LF_E = 17$ : $LS_E = 12$, puis $LS_D = 12 - 2 = 10$, $LS_C = 10 - 3 = 7$ et $LS_A = 7 - 4 = 3$.

Marges totales, toutes égales sur la branche :

$$MT_A = 3 - 0 = 3 \qquad MT_C = 7 - 4 = 3 \qquad MT_D = 10 - 7 = 3$$

Marges libres : $ML_A = ES_C - EF_A = 4 - 4 = 0$, $ML_C = ES_D - EF_C = 7 - 7 = 0$ et $ML_D = ES_E - EF_D = 12 - 9 = 3$.

**Conclusion.** Le projet dure 17 jours ; A, C et D partagent 3 jours de marge totale, que seule D possède en marge libre : un retard de A ou de C se reporte sur la suite de la branche.

:::

```python run
TASKS = {"A": (4, []), "B": (12, []), "C": (3, ["A"]), "D": (2, ["C"]),
         "E": (5, ["B", "D"])}
successors = {t: [s for s, (_, before) in TASKS.items() if t in before] for t in TASKS}

early = {}
for name, (duration, before) in TASKS.items():
    early[name] = max((early[p] + TASKS[p][0] for p in before), default=0)
end = max(early[t] + TASKS[t][0] for t in TASKS)
late = {}
for name in reversed(list(TASKS)):
    finish = min((late[s] for s in successors[name]), default=end)
    late[name] = finish - TASKS[name][0]
print(f"durée : {end} jours")
for name in "ACD":
    free = min(early[s] for s in successors[name]) - early[name] - TASKS[name][0]
    print(f"{name} : marge totale {late[name] - early[name]} j, marge libre {free} j")
```

![Exercice 4, Gantt exact du réseau de 0 à 18 jours : B de 0 à 12 et E de 12 à 17 en rouge (chemin critique) ; A de 0 à 4, C de 4 à 7 et D de 7 à 9 en bleu, puis 3 jours de marge hachurée de 9 à 12, placés après D ; en orange, C retardé de 4 jours finit à 11, D à 13 et E glisse à 18](img/waterfall-marge-partagee.svg)

**Sur le graphe.**

- **Hachures.** Les 3 jours de marge sont tous au bout de la branche, après D : c'est la seule tâche qui les a en marge libre.
- **Barres orange.** Un retard de 4 jours sur C pousse D au-delà du jour 12 et décale E d'un jour.
- **Interprétation.** La marge totale appartient à la branche, pas à chaque tâche : celui qui la consomme en premier la prend aux suivants.

## Exercice 5 — Comprimer jusqu'à ce que deux chemins soient critiques

**Difficulté : 4/5**

On reprend le convoyeur de l'exercice 2, mais la pose du câble demande 4 jours : A Tranchée 5 j ; B Commande 8 j ; C Câble 4 j, après A ; D Montage 6 j, après B ; E Raccordement 2 j, après C et D ; F Essais 4 j, après E.

Le client veut le convoyeur en 13 jours. Quatre leviers sont chiffrés :

- commande expresse B : de 8 à 5 jours, 400 € par jour gagné ;
- montage doublé D : de 6 à 4 jours, 600 € par jour ;
- essais en deux équipes F : de 4 à 3 jours, 900 € par jour ;
- raccordement préparé E : de 2 à 1 jour, 1 500 € par jour.

1. Calculer la durée initiale et la longueur de la branche A → C → E → F.
2. Comprimer au moindre coût, en recalculant les chemins après chaque levier, jusqu'à 13 jours. Quel est le coût ?
3. Pourquoi est-il impossible de descendre à 12 jours avec ces leviers ?

**Solution.**

1. **Départ.** B → D → E → F dure $8 + 6 + 2 + 4 = 20$ jours ; A → C → E → F en dure $5 + 4 + 2 + 4 = 15$.

2. **Compression.** On prend les leviers dans l'ordre des coûts. B (−3 j, 1 200 €) : 17 jours.

   D (−2 j, 1 200 €) : 15 jours ; les deux branches valent alors 9 jours avant E, et toutes deux sont critiques. F (−1 j, 900 €) : 14 jours. E (−1 j, 1 500 €) : 13 jours. Coût total : 4 800 €.

3. **Plancher.** À 13 jours, B, D, E et F sont au bout de leurs leviers. Pour gagner un jour de plus, il faudrait raccourcir les deux branches à la fois ; or A et C n'ont aucun levier.

::: demonstration

**Données.** Durées A = 5, B = 8, C = 4, D = 6, E = 2, F = 4 jours ; leviers B −3 (400 €/j), D −2 (600 €/j), F −1 (900 €/j), E −1 (1 500 €/j) ; objectif 13 jours.

**On cherche.** La suite des compressions, leur coût, et le plancher atteignable.

**Raisonnement.** Démonstration directe : la durée est le maximum des deux branches avant E, plus E et F ; on comprime la tâche critique la moins chère, puis on recalcule.

Durée initiale :

$$\max(5 + 4\,;\,8 + 6) + 2 + 4 = 14 + 6 = 20$$

Après B (−3) puis D (−2), les deux branches sont égales :

$$\max(9\,;\,5 + 4) + 2 + 4 = 15$$

Gagner encore un jour sur la seule branche B → D ne servirait plus à rien. On comprime donc les tâches communes F puis E :

$$9 + 1 + 3 = 13 \qquad 3 \times 400 + 2 \times 600 + 900 + 1\,500 = 4\,800 \text{ €}$$

**Conclusion.** Le convoyeur tient 13 jours pour 4 800 € ; au-delà, les deux branches sont critiques et la branche A → C, sans levier, fixe le plancher.

:::

```python run
DURATIONS = {"A": 5, "B": 8, "C": 4, "D": 6, "E": 2, "F": 4}
LEVERS = [("B", 3, 400), ("D", 2, 600), ("F", 1, 900), ("E", 1, 1500)]   # tâche, jours, €/jour
TARGET = 13


def length(d):
    return max(d["A"] + d["C"], d["B"] + d["D"]) + d["E"] + d["F"]


durations = dict(DURATIONS)
cost = 0
print(f"départ : {length(durations)} jours")
for task, days, price in sorted(LEVERS, key=lambda lever: lever[2]):
    for _ in range(days):
        if length(durations) <= TARGET:
            break
        before = length(durations)
        durations[task] -= 1
        if length(durations) == before:    # jour sans effet : on annule
            durations[task] += 1
            break
        cost += price
    shown = f"{cost:,}".replace(",", " ")
    print(f"après {task} : {length(durations)} jours, coût cumulé {shown} €")
```

![Exercice 5, graphe exact de la durée du projet en jours en fonction du coût cumulé de compression en euros, de 0 à 5 000 € : 20 jours au départ ; 17 après B (1 200 €) ; 15 après D (2 400 €), où les deux branches deviennent critiques (point violet) ; 14 après F (3 300 €) ; 13 après E (4 800 €) ; objectif 13 jours en tirets verts](img/waterfall-compression-convoyeur.svg)

**Sur le graphe.**

- **Premiers segments.** B puis D font gagner 5 jours pour 2 400 € : la pente est forte, les jours sont bon marché.
- **Point violet.** À 15 jours, les deux branches sont critiques ; chaque jour coûte désormais plus cher.
- **Derniers segments.** F et E gagnent les deux derniers jours pour 2 400 € de plus.
- **Interprétation.** Le coût d'un jour gagné croît toujours avec la compression : chaque nouvelle demande du client doit être rechiffrée, pas extrapolée.

## Exercice 6 — Tenir une date imposée

**Difficulté : 4/5**

La direction commerciale a promis la première production au **jour 60**. Le réseau initial donne 70 jours. Quatre leviers sont chiffrés :

- commande expresse B : de 30 à 24 jours, à 2 000 € par jour gagné ;
- montage doublé E : de 10 à 7 jours, à 3 500 € par jour ;
- automatisme sous-traité G : de 12 à 9 jours, à 2 800 € par jour ;
- essais renforcés J : de 5 à 3 jours, à 4 000 € par jour.

1. Combien de jours faut-il gagner sur le chemin critique ?
2. Classer les leviers par coût par jour gagné et les cumuler jusqu'à l'objectif.
3. Décider, chiffrer, et vérifier que le chemin critique recalculé tient 60 jours (dessin 7).

**Solution.**

1. Il faut gagner $70 - 60 = 10$ jours sur le chemin critique B → C → E → G → H → I → J → L.

2. Par coût croissant : B (6 jours au plus), G (3 jours), E (3 jours), J (2 jours). B et G donnent 9 jours ; il manque un jour, que l'on prend sur E, moins cher que J.

3. On active B en entier, G en entier et un seul jour de E, pour 23 900 €. Le chemin critique recalculé dure 60 jours, sans aucune réserve.

Accélérer E de ses 3 jours donnerait 58 jours pour 7 000 € de plus. Ces 2 jours de réserve sont une décision à soumettre à la direction, pas le coût minimal demandé.

::: demonstration

**Données.** Durée initiale 70 jours, objectif 60 jours ; coûts par jour gagné $c_{\text{B}} = 2\,000$, $c_{\text{G}} = 2\,800$, $c_{\text{E}} = 3\,500$, $c_{\text{J}} = 4\,000$ € ; gains possibles 6, 3, 3 et 2 jours.

**On cherche.** Le plan de compression de 10 jours au coût minimal, et sa durée critique.

**Raisonnement.** Démonstration directe : on cumule les leviers dans l'ordre des coûts croissants, en recalculant la durée critique à chaque cran.

Le nombre de jours à gagner vaut :

$$70 - 60 = 10$$

Les deux leviers les moins chers apportent :

$$6 + 3 = 9 < 10$$

Il manque donc un jour, pris sur E, le moins cher des leviers restants :

$$c_{\text{E}} = 3\,500 < c_{\text{J}} = 4\,000$$

Le coût total du plan est :

$$6 \times 2\,000 + 3 \times 2\,800 + 1 \times 3\,500 = 23\,900$$

La durée critique recalculée est :

$$24 + 5 + 9 + 9 + 4 + 3 + 5 + 1 = 60$$

Les autres branches restent plus courtes : A → D finit au jour 25, avant la réception au jour 29, et le câblage (8 jours) reste plus court que l'automatisme accéléré (9 jours).

**Conclusion.** Le plan B + G + 1 jour de E tient exactement 60 jours, pour un coût minimal de 23 900 €, sans aucune réserve.

:::

```python run
levers = [("B", 2000, 6), ("G", 2800, 3), ("E", 3500, 3), ("J", 4000, 2)]
to_gain, cost, duration = 70 - 60, 0, 70
for name, unit_cost, max_days in sorted(levers, key=lambda lever: lever[1]):
    days = min(max_days, to_gain)
    if days == 0:
        break
    to_gain -= days
    cost += days * unit_cost
    duration -= days
    print(f"levier {name} : {days} j gagnés à {unit_cost} €/j -> {duration} jours, {cost} €")
print(f"réserve de 2 jours en plus sur E : {2 * 3500} €")
```

![Situation de l'exercice 6 : les quatre leviers de raccourcissement classés par coût par jour gagné, les choix B, G puis un seul jour de E cochés pour 10 jours gagnés à 23 900 euros, et le chemin critique recalculé à 60 jours, sans réserve](img/waterfall-ex3-situation.svg)

**Sur le schéma.**

- **Leviers cochés.** B, G et E totalisent $6 + 3 + 3 = 12$ jours possibles ; on n'en active que 10.
- **Coût.** $12\,000 + 8\,400 + 3\,500 = 23\,900$ €.
- **Interprétation.** Le levier J, le plus cher, et les 2 jours restants de E forment la seule réserve disponible en cas d'imprévu (dessin 8).

![Graphe de l'exercice 6 : durées du chemin critique au fil des compressions, 70 jours au départ, 64 après B, 61 après B et G, 60 après un jour de E, la ligne cible à 60 jours atteinte au troisième levier et l'option à 58 jours en pointillés](img/waterfall-ex3-graphe.svg)

**Sur le graphe.**

- **Escalier bleu.** La durée descend de 70 à 64, puis 61, puis 60 jours : $70 - 6 = 64$ ; $64 - 3 = 61$ ; $61 - 1 = 60$.
- **Ligne rouge.** La cible de 60 jours est atteinte au troisième cran.
- **Interprétation.** Les pointillés montrent l'option à 58 jours : 2 jours de réserve, payés 7 000 € de plus.

## Exercice 7 — Sur quelle date s'engager pour le chantier de conditionnement ? (exercice pivot : chemin critique et loi normale)

**Difficulté : 5/5**

Le chemin critique du chantier de conditionnement compte 8 tâches, pour 70 jours en durées probables. Le chef de projet fait estimer chacune en trois points, optimiste $a$, probable $m$ et pessimiste $b$ :

| Tâche | $a$ | $m$ | $b$ |
|---|---|---|---|
| B Commande | 26 | 30 | 40 |
| C Réception | 4 | 5 | 6 |
| E Montage | 8 | 10 | 14 |
| G Automatisme | 10 | 12 | 20 |
| H Paramétrage | 3 | 4 | 5 |
| I QI | 3 | 3 | 3 |
| J QO | 4 | 5 | 8 |
| L Lancement | 1 | 1 | 1 |

On estime la durée moyenne d'une tâche par $\mu = (a + 4m + b)/6$ et son écart type par $\sigma = (b - a)/6$. On admet que les tâches sont indépendantes, que la durée $T$ du chemin critique suit une loi normale, de moyenne la somme des $\mu$ et de variance la somme des $\sigma^2$, et que les autres branches restent sans effet.

1. Calculer la moyenne et l'écart type de $T$.
2. Quelle est la probabilité de finir en 70 jours ou moins ?
3. Sur quelle date s'engager pour tenir dans 90 % des cas ? Comparer à la réserve de 7 à 10 % du piège n° 2.

![Exercice 7 : chemin critique du chantier, à l'échelle des durées probables : B 30 j, C 5 j, E 10 j, G 12 j, H 4 j, I 3 j, J 5 j, L 1 j, soit 70 jours ; sous chaque tâche, ses estimations optimiste et pessimiste ; B (26 à 40) et G (10 à 20) ont les plus larges fourchettes](img/waterfall-chemin-incertain.svg)

**Rappel.** [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : si $T$ suit $\mathcal{N}(\mu, \sigma^2)$, alors $Z = (T - \mu)/\sigma$ suit la loi normale centrée réduite ; $P(Z \leq 1{,}28) \approx 0{,}90$.

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : l'espérance d'une somme de variables aléatoires est la somme de leurs espérances.

**Solution.**

1. **Moyenne et écart type.** $\mu_T = 31 + 5 + 10{,}33 + 13 + 4 + 3 + 5{,}33 + 1 \approx 72{,}67$ jours. Variance : $9{,}89$, d'où $\sigma_T \approx 3{,}14$ jours. Les fourchettes dissymétriques de B, G et J poussent la moyenne 2,67 jours au-delà de 70.

2. **70 jours.** $Z = (70 - 72{,}67)/3{,}14 \approx -0{,}85$ : $P(T \leq 70) \approx 0{,}20$. Annoncer 70 jours, c'est perdre son engagement quatre fois sur cinq.

3. **Engagement.** $72{,}67 + 1{,}28 \times 3{,}14 \approx 76{,}7$ : on s'engage au **jour 77**, avec une probabilité de 0,92 de tenir. C'est une réserve de 7 jours, 10 % de 70 : le haut de la fourchette du piège n° 2.

**Décision : on s'engage auprès de la production sur le jour 77, avec une réserve de 7 jours placée en fin de réseau, et pas sur le jour 70. On suit en priorité la commande B et l'automatisme G, qui portent 83 % de la variance : réduire leur incertitude, c'est rapprocher la date d'engagement.**

::: demonstration

**Données.** Les 8 triplets $(a, m, b)$ du tableau ; $\mu = (a + 4m + b)/6$ ; $\sigma = (b - a)/6$ ; $T$ normale ; quantile à 90 % : 1,28.

**On cherche.** $\mu_T$, $\sigma_T$, $P(T \leq 70)$ et la date tenue dans 90 % des cas.

**Raisonnement.** Démonstration directe : on somme les moyennes et les variances des tâches, on centre et on réduit $T$, puis on inverse la relation pour le quantile.

Moyennes des tâches, puis leur somme :

$$\mu_T = 31 + 5 + 10{,}33 + 13 + 4 + 3 + 5{,}33 + 1 \approx 72{,}67$$

Les variances viennent surtout de B, $(14/6)^2 \approx 5{,}44$, et de G, $(10/6)^2 \approx 2{,}78$ ; leur somme avec celles des autres tâches donne :

$$\sigma_T^2 \approx 9{,}89 \qquad \sigma_T \approx 3{,}14$$

On centre et on réduit 70 jours :

$$Z = \frac{70 - 72{,}67}{3{,}14} \approx -0{,}85 \qquad P(T \leq 70) \approx 0{,}20$$

On inverse pour 90 % : $t = \mu_T + 1{,}28\,\sigma_T \approx 76{,}7$, arrondi par excès au jour 77. B et G pèsent $(5{,}44 + 2{,}78)/9{,}89 \approx 83$ % de la variance.

**Conclusion.** La durée du chemin critique vaut 72,67 jours en moyenne, avec un écart type de 3,14 jours ; 70 jours n'est tenu qu'une fois sur cinq, et le jour 77 est tenu dans 90 % des cas.

:::

```python run
import math

ESTIMATES = {"B": (26, 30, 40), "C": (4, 5, 6), "E": (8, 10, 14),
             "G": (10, 12, 20), "H": (3, 4, 5), "I": (3, 3, 3),
             "J": (4, 5, 8), "L": (1, 1, 1)}
PROMISE = 70          # jours
Z_90 = 1.2816


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def normal_cdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


mean = sum((a + 4 * m + b) / 6 for a, m, b in ESTIMATES.values())
variance = sum(((b - a) / 6) ** 2 for a, m, b in ESTIMATES.values())
std = math.sqrt(variance)
print(f"moyenne {fr(mean, 2)} j, écart type {fr(std, 2)} j")
print(f"P(T <= {PROMISE}) = {fr(normal_cdf((PROMISE - mean) / std), 2)}")
commitment = math.ceil(mean + Z_90 * std)
print(f"engagement à 90 % : jour {commitment}, "
      f"P = {fr(normal_cdf((commitment - mean) / std), 2)}")
heavy = sum(((b - a) / 6) ** 2 for a, m, b in (ESTIMATES["B"], ESTIMATES["G"]))
print(f"part de B et G dans la variance : {fr(100 * heavy / variance, 0)} %")
```

![Exercice 7, densité exacte de la loi normale de la durée T du chemin critique, moyenne 72,67 jours, écart type 3,14 jours, de 60 à 86 jours : aire bleue à gauche de 70 jours, 0,20 ; tirets rouges à 70 jours, durée probable ; tirets verts au jour 77, engagement, 92 % de l'aire à sa gauche ; réserve de 7 jours entre les deux](img/waterfall-engagement.svg)

**Sur le graphe.**

- **Aire bleue.** À gauche de 70 jours, il n'y a que 20 % de l'aire : la date probable n'est pas une date sûre.
- **Tirets verts.** Le jour 77 laisse 92 % de l'aire à sa gauche.
- **Écart entre les deux.** Les 7 jours de réserve achètent 72 points de probabilité.
- **Interprétation.** Additionner les durées probables donne la date la plus optimiste ; l'engagement se lit sur la loi de la somme.

# Ce qu'il faut retenir

- La durée du projet est fixée par la chaîne de dépendances la plus longue, pas par la tâche la plus longue.

  - $\boldsymbol{\text{Durée} = \max_{\text{chemins}} \sum d_i}$

- La date de début d'une jonction est le maximum des fins au plus tôt de ses prédécesseurs.

  - $\boldsymbol{ES = \max(EF_{\text{prédécesseurs}})}$

- La marge totale mesure le retard tolérable de chaque tâche ; marge nulle = chemin critique.

  - $\boldsymbol{MT = LS - ES}$

- La marge libre est le retard qui ne gêne aucune autre tâche ; elle est plus petite quand la marge est partagée sur une branche.

  - $\boldsymbol{ML = \min(ES_{\text{successeurs}}) - EF}$

- Un raccourcissement se choisit au coût par jour gagné, sur le chemin critique recalculé.

  - $\boldsymbol{c = \dfrac{\text{coût de l'accélération}}{\text{nombre de jours gagnés}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quand une tâche peut démarrer | Dates au plus tôt, règle du max aux jonctions | Les règles |
| Savoir de combien une tâche peut glisser | Marge totale $MT = LS - ES$ | Les règles |
| Savoir si un retard gêne la tâche suivante | Marge libre $ML = \min(ES_{\text{successeurs}}) - EF$ | Les règles |
| Trouver la durée minimale du chantier | Chemin critique : somme des durées critiques | Les règles |
| Raccourcir le chantier au moindre coût | Compression triée par coût par jour gagné | Les règles |
| Chevaucher deux tâches critiques | Chevauchement, si la reprise est réversible | Les règles |
| Protéger une date d'engagement | Réserve projet en fin de réseau (7 à 10 %) | Piège n°2 |
| Savoir si le chantier dérive | Suivre les marges restantes, pas seulement les dates | Exemple travaillé |
| Dater un petit réseau | règle du max aux jonctions ; durée = fin de la dernière tâche | Exercice 1 |
| Savoir qui paie un retard | marge totale partagée par la branche, marge libre en bout de branche | Exercice 4 |
| Comprimer quand deux chemins sont critiques | comprimer les tâches communes, ou les deux branches à la fois | Exercice 5 |
| Choisir une date d'engagement | $\mu_T + 1{,}28\,\sigma_T$, avec $\mu = (a + 4m + b)/6$ et $\sigma = (b - a)/6$ | Exercice 7 |

# Ressources et liens

- [Chercher « critical path method tutorial » sur YouTube](https://www.youtube.com/results?search_query=critical+path+method+tutorial)
- [Chercher « chemin critique PERT calcul » sur YouTube](https://www.youtube.com/results?search_query=chemin+critique+PERT+calcul)
- [Chercher « crashing and fast tracking » sur YouTube](https://www.youtube.com/results?search_query=crashing+and+fast+tracking+project+management)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
