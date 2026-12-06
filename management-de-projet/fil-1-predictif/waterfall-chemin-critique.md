---
titre: Waterfall et chemin critique : séquencer quand tout se tient
niveau: intermediaire
tags: [industrie, waterfall, planning]
ordre: 3
resume: Le séquencement prédictif complet — phases en cascade, réseau de tâches, calcul du chemin critique avec dates au plus tôt et au plus tard, marges totales et libres, diagramme de Gantt — appliqué à l'installation d'une ligne de conditionnement de 70 jours.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK (PMI), ordonnancement** · **Vient de** : [Cycle en V](cycle-en-v.md) · **Sert à** : [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)

# Ce que la méthode représente

## Le problème que le séquencement résout

Le [cycle en V](cycle-en-v.md) définit **quoi** valider à chaque étape ; il ne dit pas **quand** chaque tâche peut démarrer ni **combien de retard** chaque tâche peut prendre sans décaler la fin. Or un chantier d'installation n'est pas une file de tâches égales : certaines en bloquent dix autres, d'autres peuvent glisser de deux semaines sans conséquence. LeWaterfall répond par deux outils qui se complètent : la **cascade de phases** (on n'ouvre une phase que la précédente est terminée et validée) et le **réseau de tâches** (les dépendances dessinées, sur lequel on calcule le chemin critique).

La cascade n'est pas une caricature à abattre : quand les phases sont physiquement cumulatives — on ne monte pas une machine avant le génie civil, on ne câble pas avant le montage, on ne qualifie pas avant le câblage —, le séquencement strict est la réalité du chantier, pas une contrainte administrative. L'erreur est de l'imposer là où les tâches sont indépendantes.

::: facile
Certaines tâches doivent attendre la fin d'autres tâches.
On les fait donc en **cascade**, l'une après l'autre.
On veut savoir quand chaque tâche peut commencer.
On veut aussi savoir quel retard chaque tâche peut prendre.
:::

## Le réseau de tâches : dessiner les dépendances

Chaque tâche est un nœud avec sa durée ; chaque flèche dit « ne peut commencer que si ». Le modèle de base est la dépendance fin-début : B démarre quand A finit. Les autres (début-début, avec avance) existent, mais un réseau propre en fin-début suffit à calculer tout le reste (dessin 1).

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

Ce réseau est celui de l'exemple travaillé : 12 tâches, un démarrage à deux branches (le local et la commande des équipements), une jonction au montage mécanique, et deux qualifications en fin de chantier.

> **À retenir** : le chemin critique est la chaîne de dépendances la plus longue du réseau — c'est elle qui fixe la durée du projet, et toute tâche qui la compose ne tolère aucun jour de retard.

::: facile
Chaque tâche a une durée.
Une flèche dit : B commence quand A est finie.
On obtient un **réseau de tâches**.
Les tâches sans marge forment le **chemin critique**.
:::

# Les règles et les indicateurs

## Les dates au plus tôt : quand peut-on démarrer ?

La date au plus tôt se calcule de gauche à droite. Une tâche sans prédécesseur démarre au jour 0 ; une tâche avec prédécesseurs démarre au **maximum** des fins au plus tôt de ses prédécesseurs — c'est la règle de la jonction.

$$ES_{\text{E}} = \max(EF_{\text{C}},\ EF_{\text{D}})$$

Sur le réseau de l'exemple : le montage E ne peut commencer que quand la réception C **et** le génie civil D sont terminés. Si C finit au jour 35 et D au jour 25, E démarre à $\max(35, 25) = 35$. La règle du maximum est ce qui rend le réseau réaliste : on attend toujours le dernier arrivé.

Ce que cela représente : les dates au plus tôt dessinent le scénario du chantier pressé, celui où chaque équipe enchaîne dès qu'elle le peut. C'est la borne inférieure de la durée : rien ne peut finir avant (dessin 2).

![Réseau de tâches du chantier de conditionnement avec dates au plus tôt affichées sur chaque nœud, chemin critique B → C → E → G → H → I → J → L en rouge et 70 jours de durée totale](img/waterfall-reseau.svg)

## Les dates au plus tard et la marge totale

La date au plus tard se calcule en sens inverse, à partir de la fin imposée. La marge totale d'une tâche est le retard qu'elle peut prendre sans décaler la fin du projet :

$$MT = LS - ES = LF - EF$$

Une tâche à marge nulle est sur le **chemin critique**. Sur l'exemple, la formation K finit au plus tard le jour 69 pour que le lancement L démarre ; elle démarre au plus tôt le jour 61 : sa marge vaut $65 - 61 = 4$ jours. Le génie civil D, lui, dispose de $35 - 25 = 10$ jours de marge.

Ce que cela représente : la marge est un stock de temps. Elle se consomme silencieusement — une tâche peut prendre 4 jours de retard sans que rien ne bouge dans le planning, puis la cinquième journée décale tout. La gestion du risque du chantier, c'est le suivi des marges restantes, pas seulement des dates (dessin 3).

## La marge libre : le retard sans dommage pour les autres tâches

La marge libre est plus restrictive : le retard qu'une tâche peut prendre **sans décaler aucune autre tâche**.

$$ML = ES_{\text{successeur}} - EF$$

Sur l'exemple, la formation K a une marge libre de $ES_{\text{L}} - EF_{\text{K}} = 69 - 65 = 4$ jours, égale à sa marge totale : son successeur L attend déjà, au jour 69, la fin de la chaîne critique qui passe par J. La marge libre n'est jamais supérieure à la marge totale ; elle lui est inférieure quand la tâche alimente plusieurs successeurs dont un est tendu. C'est elle qui dit à qui le retard est facturé : à la tâche elle-même (libre) ou au projet entier (au-delà).

## Le diagramme de Gantt : le réseau vu dans le temps

Le Gantt translate le réseau sur un calendrier : une barre par tâche, les marges en hachuré derrière chaque barre, le chemin critique surligné. C'est le document de pilotage du chantier — mais c'est un dérivé du réseau : si les dépendances changent, le Gantt recalculé change, jamais l'inverse (dessin 3).

![Diagramme de Gantt du chantier de conditionnement : les 12 tâches en barres bleues, les 8 tâches du chemin critique surlignées en rouge, les marges en hachuré gris derrière les barres non critiques (génie civil 10 jours, câblage 4 jours, formation 4 jours), durée totale 70 jours](img/waterfall-gantt.svg)

## Le raccourcissement : crashing et fast-tracking

Quand la durée critique est trop longue, deux leviers existent. Le **crashing** ajoute des ressources sur une tâche critique, contre un coût par jour gagné :

$$\text{Coût/jour} = \frac{\text{coût de l'accélération}}{\text{jours gagnés}}$$

Le **fast-tracking** fait se chevaucher deux tâches critiques séquentielles, contre un risque de reprise : câbler pendant que le montage finit, c'est gagner 3 jours, mais risquer de refaire du câblage si le montage se corrige. La règle de choix : on craque d'abord la tâche critique la **moins chère par jour gagné**, et on ne fast-track que les chevauchements à conséquence réversible (dessin 4).

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| ES / EF | Début / fin au plus tôt | Montage E : ES 35, EF 45 |
| LS / LF | Début / fin au plus tard | Formation K : LS 65, LF 69 |
| MT | Marge totale, en jours | Génie civil D : 10 jours |
| ML | Marge libre, en jours | Câblage F : 4 jours |
| Chemin critique | Chaîne la plus longue, marge nulle | B → C → E → G → H → I → J → L |
| Crashing | Accélération payante d'une tâche critique | Commande expresse : 2 000 €/jour |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>quoi valider"] --> W["Waterfall et chemin critique<br/>quand et combien de marge"]
    W --> P["PRINCE2<br/>gouverner par étapes"]
    W --> SG["Stage-Gate<br/>décider aux portes"]
```

Waterfall prolonge le [cycle en V](cycle-en-v.md) en lui donnant une horloge. Le V dit que la qualification opérationnelle J valide les exigences ; le réseau dit qu'elle démarre au jour 64 et qu'aucun jour de retard sur les 8 tâches qui la précèdent ne lui est pardonné. La pensée en phases et en validation reste celle du V ; l'apport de Waterfall est le calcul des marges.

Vers la suite du fil, [PRINCE2](prince2.md) gouverne exactement ces cascades : chaque stage est un paquet de tâches avec ses tolérances temps/coût, et le planning à marge calculée est ce qui rend les tolérances vérifiables. [Stage-Gate](stage-gate.md) réutilise la même logique aux portes : la gate d'entrée en développement exige un planning critique credible — c'est-à-dire un réseau, pas une liste de souhaits.

# Exemple travaillé

Une usine de boissons installe une ligne de conditionnement. 12 tâches, durées en jours ouvrés, réseau de la section « Ce que la méthode représente ». Objectif : produire en 70 jours.

**Étape 1 — Dates au plus tôt, de gauche à droite.** A démarre à 0 et finit à 10 ; B démarre à 0 et finit à 30. D suit A : $10 + 15 = 25$. C suit B : $30 + 5 = 35$. E attend le dernier des deux : $\max(25, 35) = 35$, finit à 45. F : 45 → 53 ; G : 45 → 57. H attend le max : $\max(53, 57) = 57$, finit à 61. I : 61 → 64 ; K : 61 → 65. J suit I : 64 → 69. L attend le max de J et K : $\max(69, 65) = 69$, finit à 70. ✓

**Étape 2 — Dates au plus tard, de droite à gauche.** L doit finir à 70, donc démarrer à 69. J : LF 69, LS 64. I : LF 64, LS 61. K : LF 69 (le lancement), LS 65. H : LF 61, LS 57. G : LF 57, LS 45. F : LF 57, LS 49. E : LF 45, LS 35. C : LF 35, LS 30. B : LF 30, LS 0. D : LF 35 (le début de E), LS 20. A : LF 20, LS 10. ✓

**Étape 3 — Marges et chemin critique.** MT de chaque tâche : A $20-10=10$ ; B $0$ ; C $0$ ; D $35-25=10$ ; E $0$ ; F $57-53=4$ ; G $0$ ; H $0$ ; I $0$ ; J $0$ ; K $65-61=4$ ; L $0$. Le chemin critique est **B → C → E → G → H → I → J → L**, durée 70 jours. ✓ Vérification : la somme des durées critiques vaut $30+5+10+12+4+3+5+1 = 70$. ✓

**Étape 4 — Lire les marges comme des risques.** Le génie civil peut glisser de 10 jours sans conséquence ; le câblage et la formation de 4 jours chacun. Tout retard sur les 8 tâches critiques se reporte intégralement sur la mise en production. La surveillance du chantier se concentre sur la commande des équipements B : c'est la tâche critique la plus longue et la moins maîtrisable (fournisseur extérieur) (dessin 2).

**Étape 5 — Raccourcir si le marché l'exige.** La direction demande 64 jours. Options chiffrées : commande expresse des équipements, $30 \to 24$ jours à 2 000 € par jour gagné ; équipe de montage doublée, $10 \to 7$ jours à 3 500 €/jour ; automatisme confié à un prestataire, $12 \to 9$ jours à 2 800 €/jour. Le premier levier vaut $12 \, 000\ €$ pour 6 jours ; les deux suivants se cumulent sur le même chemin : $7 \times 3\,500 + 3 \times 2\,800 = 24\,500 + 8\,400 = 32\,900\ €$ pour 6 jours. La commande expresse seule suffit : elle amène la durée à $70 - 6 = 64$ jours pour 12 000 € (dessin 4).

![Arbitrage crashing : trois barres de coût par jour gagné (commande expresse 2 000 €/jour, automatisme 2 800 €/jour, montage doublé 3 500 €/jour) et le total de chaque scénario ; la commande expresse seule atteint 64 jours pour 12 000 euros](img/waterfall-crashing.svg)

**Sur le graphe.** Les barres se lisent en euros par jour gagné. La barre la plus courte est la commande expresse (2 000 €/jour) ; les scénarios cumulés n'ajoutent des jours gagnés qu'en allongeant la barre totale. Vérification par le calcul : le scénario « commande seule » retire 6 jours à B, le chemin critique devient $24+5+10+12+4+3+5+1 = 64$ jours ✓, pour $6 \times 2\,000 = 12\,000\ €$. Les deux autres leviers donnent le même gain pour 32 900 € : ils ne sont justifiés que si la commande expresse est refusée par le fournisseur.

Suivi de chantier : où en sont les marges après 30 jours ?

```python run
# Marges restantes au jour 30 du chantier
plan = {  # tâche : (debut_prevu, fin_prevue, marge_totale)
    'A Préparation local'    : (0, 10, 10),
    'B Commande équipements' : (0, 30, 0),
    'C Réception'            : (30, 35, 0),
    'D Génie civil'          : (10, 25, 10),
    'E Montage mécanique'    : (35, 45, 0),
    'F Câblage'              : (45, 53, 4),
    'G Automatisme'          : (45, 57, 0),
    'H Paramétrage'          : (57, 61, 0),
    'I QI'                   : (61, 64, 0),
    'K Formation'            : (61, 65, 4),
    'J QO'                   : (64, 69, 0),
    'L Lancement'            : (69, 70, 0),
}
retards_reels = {'A Préparation local': 3, 'B Commande équipements': 2, 'D Génie civil': 1}
jour = 30
for t, (es, ef, mt) in plan.items():
    retard = retards_reels.get(t, 0)
    marge_restante = mt - max(0, retard)
    etat = 'TERMINEE' if ef + retard <= jour else ('EN COURS' if es + retard <= jour else 'A VENIR')
    alerte = ' ← CRITIQUE SANS MARGE' if marge_restante == 0 and etat != 'TERMINEE' else ''
    print(f"{t:24s} {etat:9s} retard {retard} j ; marge restante {max(marge_restante,0)} j{alerte}")
```

Le programme affiche la marge restante de chaque tâche au jour 30. La commande B a pris 2 jours de retard **sans alerte de marge** — mais sa marge est nulle : ces 2 jours sont déjà reportés sur la fin du chantier, qui passe de 70 à 72 jours si rien ne change. La préparation A a perdu 3 de ses 10 jours de marge sans dommage : c'est la différence entre une alerte et du bruit.

# Pièges classiques

> **Piège classique** : prendre la tâche la plus longue pour la tâche critique. La commande B (30 j) est la plus longue, mais une tâche de 25 jours hors du chemin le plus long peut avoir 10 jours de marge. Le chemin critique est une propriété du **réseau**, pas des durées individuelles. Contre-exemple : raccourcir D (génie civil) de 15 à 5 jours ne raccourcit pas le projet d'un jour — E attend toujours C qui finit au jour 35. Détection : recalculer la durée du chemin après chaque compression, jamais raisonner « tâche par tâche ».

> **Piège n°2** : fixer la date de fin au plus tôt et la traiter comme un engagement. Le chemin critique au plus tôt ne contient **aucune réserve** : un seul jour de pluie sur le génie civil critique et l'engagement est cassé. Un chantier réaliste se donne une réserve projet (ici 5 à 7 jours sur 70, soit 10 %) placée **en fin de réseau**, et s'engage sur la date avec réserve. Détection : comparer la date annoncée à la somme des durées critiques — si elles sont égales, il n'y a aucune réserve.

> **Piège n°3** : lire le Gantt comme un contrat et le remplir après coup. Un Gantt dessiné à la main « pour le client » sans réseau derrière invente des chevauchements impossibles (le câblage F démarrant avant le montage E) ou des marges fantômes. Le calcul au plus tôt / au plus tard donne des dates **démontrables** ; le Gantt décoratif ne survit pas à la première revue de chantier. Détection : reprendre trois tâches au hasard et vérifier que leur début est le max des fins de leurs prédécesseurs réels.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer un chemin critique sur un mini-réseau

L'installation d'un convoyeur entre deux ateliers : A Tranchée (5 j) ; B Commande du convoyeur (8 j) ; C Pose du câble (3 j, après A) ; D Montage du convoyeur (6 j, après B) ; E Raccordement (2 j, après C et D) ; F Essais (4 j, après E). Calculer durée, marges, chemin critique.

1. Calculer les dates au plus tôt.
2. Calculer les dates au plus tard et les marges.
3. Identifier le chemin critique et le vérifier par la somme des durées.

**Solution complète.**

1. ES/EF : A 0→5 ; B 0→8 ; C 5→8 ; D 8→14 ; E $\max(8,14)=14$→16 ; F 16→20. Durée : 20 jours. ✓
2. F : LS 16, LF 20. E : LF 16, LS 14, MT 0. C : LF 14, LS 11, MT $11-5=6$ j. D : LF 14, LS 8, MT 0. A : LF 11, LS 6, MT $6-0=6$ j. B : LF 8, LS 0, MT 0. ✓
3. Chemin critique : **B → D → E → F**, $8+6+2+4 = 20$ jours = durée du projet. ✓ Les tâches A et C portent 6 jours de marge chacune (dessin 5).

![Gantt de l'exercice 1 : convoyeur en 20 jours, chemin critique B → D → E → F en rouge, tranchée et câble en bleu avec 6 jours de marge hachurée](img/waterfall-ex1-gantt.svg)

**Sur le graphe.** Les barres rouges (commande, montage, raccordement, essais) se touchent sans espace : c'est la lecture du chemin critique, aucune marge entre elles. Les barres bleues (tranchée, câble) sont suivies d'un hachuré gris de 6 jours — la marge totale se lit comme la distance entre la fin de la barre et la barre critique suivante. Vérification : $8 + 6 + 2 + 4 = 20$. ✓

## Exercice 2 — Suivre la consommation des marges

Sur le chantier de conditionnement (70 jours), le câblage F a 4 jours de marge et démarre au jour 45. Le câblage prend 2 jours de retard, puis l'automatisme G (critique) en prend 1. Le projet glisse-t-il ? De combien ?

1. Vérifier l'effet du retard du câblage.
2. Calculer l'effet du retard de l'automatisme.
3. Conclure sur la date de mise en production.

**Solution complète.**

1. F finit au lieu de 53 à $53 + 2 = 55$ : sa marge tombe de 4 à 2 jours, H démarre toujours au jour 57. **Aucun effet sur la fin.** ✓
2. G critique + 1 jour : H démarre à 58, toute la chaîne critique glisse d'1 jour, fin à 71. ✓
3. Mise en production au jour 71 au lieu de 70 : seul le retard de la tâche critique compte ; le câblage a « mangé » silencieusement la moitié de sa marge (dessin 6).

![Graphe de l'exercice 2 : marges restantes des tâches F et G au fil des jours, la marge du câblage qui descend de 4 à 2 jours sans effet projet, puis le retard critique de l'automatisme qui décale la fin de 1 jour](img/waterfall-ex2-graphe.svg)

**Sur le graphe.** La ligne bleue (marge du câblage) descend de 4 à 2 jours au jour 53 et la fin reste à 70 jours — c'est la marge qui absorbe. La ligne rouge (marge de l'automatisme) est à zéro depuis le départ : le jour de retard constaté au jour 57 n'a rien pour l'absorber, et la fin passe de 70 à 71 jours. Le calcul vérifie la lecture : $4 - 2 = 2$ jours de marge restante côté câblage ; $0 + 1 = 1$ jour de glissement côté critique. ✓

## Exercice 3 — Tenir une date imposée (exercice pivot : décision)

La direction commerciale a promis la première production au **jour 60**. Le réseau initial donne 70 jours. Le fournisseur propose : commande expresse B $30 \to 24$ à 2 000 €/jour ; montage doublé E $10 \to 7$ à 3 500 €/jour ; automatisme G $12 \to 9$ à 2 800 €/jour ; essais renforcés J $5 \to 3$ à 4 000 €/jour. Construire le plan à 60 jours au coût minimal, et dire ce qu'on abandonne (dessin 7).

1. Calculer les jours à gagner sur le chemin critique.
2. Ordonner les leviers par coût par jour gagné et tester leur cumul.
3. Décider, chiffrer le coût, et vérifier que le chemin critique recalculé tient 60 jours.

**Solution complète.**

1. Il manque $70 - 60 = 10$ jours sur le chemin critique B → C → E → G → H → I → J → L. ✓
2. Par coût croissant : B (2 000 €/j, 6 j max), G (2 800 €/j, 3 j max), E (3 500 €/j, 3 j max), J (4 000 €/j, 2 j max). B + G = $6 + 3 = 9$ jours pour $12\,000 + 8\,400 = 20\,400\ €$ : il manque 1 jour. Ajouter E (3 500 €) : 10 jours gagnés pour $20\,400 + 3\,500 = 23\,900\ €$. J, le plus cher, n'est pas nécessaire. ✓
3. E n'est accéléré que d'un jour, de 10 à 9. Chemin critique recalculé : B 24 + C 5 + E 9 + G 9 + H 4 + I 3 + J 5 + L 1 = **60 jours**. ✓ La date promise tient au coût minimal de 23 900 €, mais sans aucune réserve. Accélérer E de ses 3 jours donnerait 58 jours pour $23\,900 + 2 \times 3\,500 = 30\,900\ €$ : 7 000 € pour acheter 2 jours de réserve. C'est une décision à soumettre à la direction, pas le coût minimal demandé ; ce qu'on abandonne, c'est le levier J et toute marge de sécurité.

![Situation de l'exercice 3 : les quatre leviers de raccourcissement classés par coût par jour gagné, les choix B, G puis un seul jour de E cochés pour 10 jours gagnés à 23 900 euros, et le chemin critique recalculé à 60 jours, sans réserve](img/waterfall-ex3-situation.svg)

**Sur le graphe.** Les quatre barres de levier sont triées par coût unitaire croissant ; les trois cochées (B, G, E) totalisent $6 + 3 + 3 = 12$ jours potentiels dont on n'active que 10 : E n'est accéléré que d'un jour sur trois. La vérification finale : $60 \leq 60$, sans marge, et le coût $6 \times 2\,000 + 3 \times 2\,800 + 1 \times 3\,500 = 23\,900\ €$. ✓ Les 2 jours restants de E (7 000 €), puis le levier J (essais renforcés), le plus cher au jour, restent disponibles si un imprévu survient (dessin 8).

![Graphe de l'exercice 3 : durées du chemin critique au fil des compressions, 70 jours au départ, 64 après B, 61 après B et G, 60 après un jour de E, la ligne cible à 60 jours atteinte au troisième levier et l'option à 58 jours en pointillés](img/waterfall-ex3-graphe.svg)

**Sur le graphe.** L'escalier bleu descend de 70 à 64, 61 puis 60 jours à chaque levier activé ; il atteint la ligne cible rouge au troisième cran, avec un seul jour de montage accéléré. La lecture se vérifie par les sommes : $70-6=64$ ; $64-3=61$ ; $61-1=60$. ✓ Les pointillés montrent l'option à 58 jours : 2 jours de réserve, payés 7 000 € de plus.

# Ce qu'il faut retenir

- La durée du projet est fixée par la chaîne de dépendances la plus longue, pas par la tâche la plus longue.

  - $\boldsymbol{\text{Durée} = \max_{\text{chemins}} \sum d_i}$

- La date de début d'une jonction est le maximum des fins au plus tôt de ses prédécesseurs.

  - $\boldsymbol{ES = \max(EF_{\text{prédécesseurs}})}$

- La marge totale mesure le retard tolérable de chaque tâche ; marge nulle = chemin critique.

  - $\boldsymbol{MT = LS - ES}$

- Un raccourcissement se choisit au coût par jour gagné, sur le chemin critique recalculé.

  - $\boldsymbol{\text{Coût/jour} = \dfrac{\text{coût d'accélération}}{\text{jours gagnés}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quand une tâche peut démarrer | Dates au plus tôt, règle du max aux jonctions | Les règles |
| Savoir de combien une tâche peut glisser | Marge totale $MT = LS - ES$ | Les règles |
| Trouver la durée minimale du chantier | Chemin critique : somme des durées critiques | Les règles |
| Raccourcir le chantier au moindre coût | Crashing trié par coût/jour gagné | Les règles |
| Chevaucher deux tâches critiques | Fast-tracking, si la reprise est réversible | Les règles |
| Protéger une date d'engagement | Réserve projet en fin de réseau (≈ 10 %) | Piège n°2 |
| Savoir si le chantier dérive | Suivre les marges restantes, pas seulement les dates | Exemple travaillé |

# Ressources et liens

- [Chercher « critical path method tutorial » sur YouTube](https://www.youtube.com/results?search_query=critical+path+method+tutorial)
- [Chercher « chemin critique PERT calcul » sur YouTube](https://www.youtube.com/results?search_query=chemin+critique+PERT+calcul)
- [Chercher « crashing and fast tracking » sur YouTube](https://www.youtube.com/results?search_query=crashing+and+fast+tracking+project+management)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
