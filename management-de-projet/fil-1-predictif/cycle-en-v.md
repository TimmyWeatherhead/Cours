---
titre: Cycle en V : décomposer les exigences, valider en miroir
niveau: intermediaire
tags: [industrie, cycle-en-v, validation]
ordre: 2
resume: Le cycle en V relie chaque niveau d'exigences à son niveau d'essais : la descente décompose les besoins du client, la remontée prouve qu'ils sont satisfaits. C'est le squelette des projets industriels prédictifs, de la machine spéciale au système embarqué.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : ISO/IEC/IEEE 15288 (ingénierie système)** · **Vient de** : [Cycle de vie d'un projet](cycle-de-vie.md) · **Sert à** : [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)

# Ce que la méthode représente

## Le problème que le V résout

Le cycle de vie d'un projet décrit des phases : on exprime le besoin, on conçoit, on réalise, on essaie, on réceptionne. Le modèle Waterfall les aligne en cascade : chaque phase se termine avant que la suivante ne commence. Sur le terrain industriel, cette cascade a un défaut qui coûte cher : elle ne dit pas **qui prouve quoi, et quand**. Un intégrateur de machines spéciales découvre typiquement le problème à la réception : la machine fonctionne, mais elle ne fait pas ce que le client attendait, et personne ne sait dire quelle phrase du cahier des charges est violée, ni à quel moment le malentendu s'est glissé dans les plans.

Le cycle en V, né de l'ingénierie système pour les programmes de systèmes embarqués (défense, puis automobile et machine spéciale), répond à ce défaut par une règle simple : **chaque niveau de description a son niveau de preuve**. On ne descend dans le détail qu'à condition de savoir comment on remontra. Le V n'est donc pas une cascade redevenue à la mode : c'est un contrat de preuve entre deux descentes — celle des exigences à gauche, celle des essais à droite.

::: facile
Un projet a plusieurs phases.
On exprime le besoin, on conçoit, on réalise, on teste.
Si on teste seulement à la fin, on trouve les erreurs trop tard.
Le **cycle en V** prévoit un test pour chaque étape.
:::

## La descente : décomposer sans perdre le besoin

La branche gauche du V décompose, du général au particulier. On part des besoins du client, on les traduit en exigences chiffrées (le dossier de spécification), on en déduit l'architecture du système (quels sous-ensembles, quelles interfaces), puis la conception détaillée (plans de pièces, programmes d'automatisme). La question posée à chaque niveau est toujours la même : *que faut-il pour satisfaire le niveau au-dessus ?* Si une exigence du haut ne se retrouve nulle part en bas, elle sera oubliée ; si un détail du bas ne remonte à rien en haut, il est une spéculation coûteuse.

::: facile
Le côté gauche du V descend.
On part du besoin du client.
On le découpe en parties de plus en plus petites.
:::

## La remontée : prouver, pas expliquer

La branche droite remonte les preuves dans l'ordre inverse. Les essais unitaires vérifient la conception détaillée, les essais d'intégration vérifient l'architecture, les essais de qualification (FAT, chez le fournisseur) valident le dossier de spécification, et l'acceptation client (SAT, sur le site) valide les besoins initiaux. Un défaut détecté en bas n'est pas seulement réparé : il interroge le document d'en face. C'est ce qui distingue le V d'un simple planning d'essais — chaque flèche horizontale dit « cet essai vérifie ce document signé ».

```mermaid
flowchart TB
    B["Besoins du client<br/>valeurs mesurables"] --> E["Exigences<br/>dossier de spécification"]
    E --> A["Architecture<br/>du système"]
    A --> D["Conception détaillée<br/>des sous-ensembles"]
    D --> F["Réalisation<br/>fabrication"]
    F --> U["Essais unitaires<br/>vérifient la conception"]
    U --> I["Essais d'intégration<br/>vérifient l'architecture"]
    I --> Q["FAT<br/>valide la spécification"]
    Q --> S["SAT / acceptation<br/>valide les besoins"]
```

![Le cycle en V : à gauche la descente des besoins vers la conception détaillée, à droite la remontée des essais unitaires vers l'acceptation, avec quatre flèches en miroir qui relient chaque document à l'essai qui le valide](img/cycle-en-v-schema.svg)

> **À retenir** : le cycle en V n'est pas un planning, c'est un contrat de preuve. Chaque flèche horizontale dit « cet essai vérifie ce document » ; si la paire n'existe pas, le niveau n'est pas maîtrisé et la réception devient un examen de rattrapage.

::: facile
Le côté droit du V remonte.
On teste chaque partie.
Puis on teste l'ensemble.
Chaque test **prouve** qu'une étape de gauche est bien faite.
:::

# Les règles et les indicateurs

## Règle 1 — Une exigence qui ne se teste pas n'est pas une exigence

Cette règle prévient l'échec le plus coûteux du V : le litige de réception. Un besoin comme « la machine doit être fiable » ne peut être ni satisfait ni violé, car rien ne permet de trancher ; il restera matière à discussion au moment exact où le projet doit se clore. La règle impose donc de réécrire chaque besoin en phrase **impérative, chiffrée et conditionnée**, puis de la numéroter : c'est le passage du cahier des charges au dossier de spécification. La numérotation (EX-001, EX-002…) paraît bureaucratique ; elle est en réalité ce qui permet de parler d'une exigence en réunion sans la réécrire, et de la retrouver dans tous les documents.

![Panorama en deux panneaux : à gauche la demande floue du client avec trois questions ouvertes, à droite les exigences numérotées EX-014, EX-015, EX-016 du dossier de spécification, chacune reliée à son essai](img/cycle-en-v-exigences.svg)

Ce que cela représente. Le dessin montre la traduction : « rapide » devient « cadence ≥ 60 sachets/min » et gagne un essai dédié. La règle de lecture est simple : une exigence sans essai possible n'est pas une exigence, c'est un souhait ; et un essai sans exigence en face est un coût sans objet.

## Règle 2 — Valider en miroir, niveau par niveau

Cette règle prévient l'empilement de défauts. Si l'on saute un niveau de preuve — des sous-ensembles jamais essayés seuls, assemblés directement pour la FAT — chaque défaut d'un sous-ensemble se cache derrière ceux des autres, et le diagnostic à la FAT prend des semaines. La règle impose donc le miroir : on ne remonte un niveau que lorsque le niveau du dessous est prouvé, preuve à l'appui (PV d'essai signé). Le miroir se lit dans les deux sens : un essai qui échoue rouvre le document d'en face, pas seulement la pièce.

![Quatre lignes en miroir : besoins du client vers SAT, dossier de spécification vers FAT, architecture vers essais d'intégration, conception détaillée vers essais unitaires, chaque flèche marquée valide ou vérifie](img/cycle-en-v-miroir.svg)

Ce que cela représente. Le dessin se lit comme un plan de campagne : la remontée est l'image inversée de la descente, au niveau près. Les cases de droite contiennent des PV signés, pas des impressions ; c'est la différence entre *prouver* et *expliquer*.

## Règle 3 — Spécification et plan de vérification naissent ensemble

Cette règle prévient le V rétrofité, celui qu'on dessine après coup pour remplir un dossier. Le dossier de spécification et le plan de vérification s'écrivent **en même temps** et se relisent en revue croisée : l'ingénieur essais lit les exigences et demande, pour chacune, « comment veux-tu que je la mesure ? ». Les deux documents sont gelés ensemble au même jalon. Après le gel, toute évolution passe par une demande de modification chiffrée (impact délai, coût, essais) ou par une dérogation écrite acceptée par le client — jamais par un courriel d'accord verbal.

![Le dossier de spécification et le plan de vérification en vis-à-vis, reliés par un jalon de gel en losange, avec en dessous la matrice de traçabilité qui relie chaque exigence à ses essais](img/cycle-en-v-spec-essais.svg)

Ce que cela représente. Le dessin montre le couple inséparable : gauche et droite du V se préparent avant de se parcourir. La matrice de traçabilité, en bas, est le filet : chaque ligne relie une exigence EX-xxx aux essais qui la vérifient, et une ligne vide signale un trou avant qu'il ne coûte des semaines.

## Indicateurs : couverture, écart et ratio de campagne

Trois chiffres suffisent pour piloter un V. Le **taux de couverture** mesure si le filet est complet : la proportion d'exigences reliées à au moins un essai.

$$\text{Couverture} = \frac{\text{exigences couvertes par un essai}}{\text{exigences totales}}$$

La **campagne d'essais** se suit comme un petit projet, avec son plan cumulé et son réalisé cumulé, semaine par semaine.

$$\text{Écart} = \text{Plan cumulé} - \text{Réalisé cumulé}$$

$$\text{Ratio d'avancement} = \frac{\text{Réalisé cumulé}}{\text{Plan cumulé}}$$

Un ratio inférieur à 1 signifie que la campagne traîne : chaque semaine d'écart se paye au niveau suivant (installation, mise en production), car le planning du client était calé sur la fin de la FAT.

```python run
plan  = [8, 20, 36, 56, 80, 104, 124, 140, 150, 156, 160, 160]
reel  = [6, 16, 30, 48, 70,  92, 118, 138, 150, 157, 160, 160]
for s, (p, r) in enumerate(zip(plan, reel), 1):
    print(f"S{s:02d}  plan {p:3d}  réalisé {r:3d}  écart {p-r:3d}  ratio {r/p:.2f}")
```

Le calcul donne : ratio minimal de 0,75 en S1 (le banc d'essai n'est prêt qu'en milieu de semaine), écart maximal de 12 exigences en S6, retour à l'équilibre en S9 et une exigence d'avance en S10.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Exigence | besoin traduit en valeur mesurable et numérotée | EX-014 : cadence ≥ 60 sachets/min |
| Dossier de spécification | document qui liste et chiffre les exigences | 240 exigences de la machine d'ensachage |
| Plan de vérification | document qui décrit essais, moyens, critères | 168 essais sur banc FAT instrumenté |
| Matrice de traçabilité | tableau exigence ↔ essai | EX-016 → INT-03 |
| FAT | essais de qualification chez le fournisseur | machine complète sur banc, 12 semaines |
| SAT | essais d'acceptation chez le client | 2 semaines de production témoin |
| PV d'essais | preuve signée d'un essai | PV FAT-07 : 61,4 sachets/min relevés |
| Jalon de gel | date où le dossier de spécification est figé | M3 : spécifications gelées |
| Dérogation | écart accepté par écrit au dossier gelé | tolérance de soudure élargie, signée client |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cycle de vie<br/>et Waterfall"] --> V["Cycle en V<br/>décomposer, valider en miroir"]
    V --> P["PRINCE2<br/>gouvernance par jalons"]
    V --> SG["Stage-Gate<br/>portes de décision"]
    V --> H["Approches hybrides<br/>V par sous-ensembles"]
```

Le cycle en V est le deuxième maillon du fil prédictif : le cycle de vie donne les phases, le V leur donne leur **règle de preuve**. Le Waterfall aligne les phases mais laisse chaque équipe décider seule de ce qui mérite vérification ; le V verrouille cette question à la source, niveau par niveau. C'est pourquoi tout le fil 1 s'appuie sur lui : sans paires document/essai, les jalons des méthodes suivantes ne protégent rien.

Le V fournit le squelette technique que [PRINCE2](prince2.md) habille de gouvernance : les jalons de gel et de qualification du V deviennent les points de décision où les rôles PRINCE2 (comité de pilotage, assurance projet) autorisent ou non la suite. [Stage-Gate](stage-gate.md) le transpose côté produit : les portes go/kill s'appuient sur les niveaux de preuve du V pour décider d'investir ou d'arrêter. Dans les deux cas, la règle tient : on ne franchit une porte qu'avec des PV, pas des promesses.

# Exemple travaillé

Une PME de machine spéciale doit livrer une machine d'ensachage pour la ligne de conditionnement d'un client agroalimentaire. Contrat : 900 k€, livraison à M14, pénalité de retard de 8 k€ par semaine calendée.

![Le terrain du projet : à gauche l'atelier du fournisseur avec la machine complète et le banc FAT, à droite le site du client avec la ligne de conditionnement et les essais SAT](img/cycle-en-v-machine.svg)

**Étape 1 — Écrire le dossier de spécification.** Le cahier des charges du client compte 22 pages de souhaits. Le chef de projet les traduit avec le bureau d'études en 240 exigences numérotées : 62 proviennent du client, 28 sont réglementaires (sécurité machines, conformité CE), 150 sont internes (fabricabilité, maintenance). Chacune est impérative, chiffrée et conditionnée : EX-014 « cadence ≥ 60 sachets/min sur sachets de 500 g » et non « machine rapide ». Le client signe le dossier à M2.

**Étape 2 — Décomposer jusqu'à la conception détaillée.** L'architecture retient 6 sous-ensembles : préhension, convoyeur d'alimentation, tête d'ensachage, table de sortie, automate, pupitre. Chaque exigence système est déclinée en exigences de sous-ensemble dans le dossier de spécification. La conception détaillée produit plans et programmes ; le gel technique intervient à M3, après la revue de conception où l'ingénieur essais a déjà lu les 240 exigences.

**Étape 3 — Préparer la preuve.** Le plan de vérification naît avec la spécification : 168 essais, chacun relié à ses exigences dans la matrice de traçabilité. La couverture vaut 240/240 = 100 % : aucune exigence sans essai, aucun essai sans exigence. La campagne FAT porte sur les 160 exigences de niveau système, planifiées sur 12 semaines ; les 80 autres sont prouvées aux niveaux unitaires et intégration.

**Étape 4 — Fabriquer et remonter le V.** Vérification arithmétique : 32 exigences couvertes par les essais unitaires, 48 par les essais d'intégration, 160 par la FAT — 32 + 48 + 160 = 240. ✓ Chaque niveau est clos par des PV signés avant de remonter au suivant ; deux dérogations écrites sont accordées en cours de route (tolérance d'usinage et peinture), chacune chiffrée et signée par le client.

**Étape 5 — Suivre la campagne FAT.** Le plan prévoit 160 exigences clôturées en 12 semaines, avec un pic de charge au milieu. Le réalisé démarre lentement (banc hydraulique prêt en milieu de S1), l'écart creuse jusqu'à la S6, puis le chef de projet installe un second poste d'essais la nuit ; la campagne finit à la date prévue.

![Graphe exact de la campagne FAT : cumul du plan contre celui du réalisé sur 12 semaines, écart maximal de 12 exigences en S6 marqué par un crochet et une flèche d'appel](img/cycle-en-v-campagne.svg)

**Sur le graphe.** En S6, le plan prévoit 104 exigences clôturées, le réalisé en compte 92 : l'écart vaut 104 − 92 = 12, soit 12/160 = 7,5 % du total. Le ratio d'avancement vaut 92/104 = 0,88 : la campagne tourne à 88 % de sa cadence prévue. Le rattrapage se lit en S7 : +26 exigences en une semaine contre +20 prévues, grâce au second poste. En S10, le réalisé (157) dépasse le plan (156) ; les 12 semaines tiennent, la pénalité de 8 k€/semaine est évitée. ✓

# Pièges classiques

> **Piège classique** : écrire des exigences incontestables mais invérifiables. « La machine doit être fiable » ne peut être ni prouvé ni violé : sur les 240 exigences du dossier, 38 (soit 38/240 ≈ 16 %) arrivent sans valeur ni condition de mesure. À la FAT, aucun PV ne peut les clôturer — le client conteste la réception, la penalité court. Détection : balayer la matrice de traçabilité au jalon de gel ; toute exigence sans essai associé bloque le gel, ou devient explicitement « souhait non contractuel ».

> **Piège n°2** : dessiner le V après coup. La conception avance, puis on rédige le dossier de spécification « pour compléter le dossier », et les essais sont inventés pour coller aux plans déjà usinés. La traçabilité devient une fiction : 0 exigence liée à un essai avant le premier plan d'usinage. Détection : comparer la date de signature du dossier de spécification à celle des premiers plans ; si le dossier suit la conception, la FAT se transforme en examen de rattrapage où chaque défaut coûte environ trente fois son coût en conception.

> **Piège n°3** : figer la cascade — interdire tout retour. Un V dirigé en cascade pure refuse de rouvrir une exigence quand les essais la contredisent ; l'équipe « termine d'abord, négociera ensuite ». Résultat typique : une impossibilité d'architecture découverte à l'intégration, déjà usinée partout, coûte 6 semaines de reprise au lieu de 6 jours en conception. Détection : un jalon de gel sans revue de faisabilité en amont, et un planning sans revue de conception intermédiaire ; le V n'interdit pas le retour, il le rend traçable et chiffré.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Couvrir les exigences d'essais

Le plan de vérification de la machine d'ensachage retient 120 exigences pour la campagne FAT, réparties en trois domaines : mécanique 60, automatisme 40, sécurité 20. Les essais planifiés couvrent 54 exigences mécaniques, 34 automatismes et 8 de sécurité.

1. Calculer le taux de couverture global de la campagne.
2. Calculer le taux de couverture de chaque domaine.
3. Quel domaine traiter en priorité avant le jalon FAT, et pourquoi ?

**Solution.** La couverture globale compte les exigences couvertes : 54 + 34 + 8 = 96, sur 120.

$$\text{Couverture} = \frac{96}{120} = 0{,}80$$

Par domaine :

- mécanique : 54/60 = 0,90 ;
- automatisme : 34/40 = 0,85 ;
- sécurité : 8/20 = 0,40.

La priorité va à la sécurité : 40 % de couverture, c'est 12 exigences de sécurité sans preuve prévue. Ce ne sont pas des exigences comme les autres — une non-conformité de sécurité bloque la mise en service, expose le fournisseur sur son plan de prévention et peut interdire la déclaration de conformité. On ajoute 4 essais de sécurité (verrouillages, arrêts d'urgence) avant le gel du plan de vérification, quitte à reporter 2 essais de confort.

![Graphe exact de l'exercice 1 : pour chaque domaine, exigences couvertes en bleu et sans essai en orange, avec l'alerte sécurité à 40 % de couverture](img/cycle-en-v-ex1-couverture.svg)

**Sur le graphe.** Les barres bleues donnent les couvertes : 54 (mécanique), 34 (automatisme), 8 (sécurité). Le total bleu vaut 54 + 34 + 8 = 96, soit 96/120 = 80 % de couverture globale. ✓ La barre orange de la sécurité (12 exigences sans essai) domine toutes les autres : c'est le trou dans le filet que l'exercice fait détecter avant la FAT, pas après.

## Exercice 2 — Suivre la campagne d'essais

La campagne FAT d'un projet frère suit ce plan cumulé sur 8 semaines (120 exigences) : 10, 25, 45, 70, 90, 108, 118, 120. À la fin de la S4, le réalisé cumulé vaut 58 exigences (8, 20, 36, 58 par semaine).

1. Calculer l'écart plan-réalisé en S4, en exigences puis en pourcentage du total.
2. Calculer le ratio d'avancement de la campagne.
3. Quelle cadence faudrait-il en S5 pour tenir le plan (90 exigences) ? Est-ce plausible sans action ?

**Solution.** 1) L'écart en S4 vaut 70 − 58 = 12 exigences, soit 12/120 = 10 % du total.

2) Le ratio d'avancement vaut :

$$\text{Ratio} = \frac{58}{70} \approx 0{,}83$$

La campagne tourne à 83 % de sa cadence prévue.

3) Tenir le plan exige 90 − 58 = 32 exigences en S5. Or la meilleure semaine réalisée est la S4 avec +22 ; le plan lui-même ne demande jamais plus de +25. Une semaine à +32 sans moyen supplémentaire est irréaliste : il faut une action (second poste d'essais, banc supplémentaire) ou une renégociation de la fin de campagne, avant que l'écart ne se propage à l'installation chez le client.

![Graphe exact de l'exercice 2 : plan cumulé sur 8 semaines en bleu, réalisé sur 4 semaines en orange, écart de 12 exigences en S4 marqué par un crochet](img/cycle-en-v-ex2-plan-realise.svg)

**Sur le graphe.** En S4, le plan atteint 70 et le réalisé 58 : l'écart de 12 exigences vaut 12/120 = 10 % du total. ✓ Le ratio 58/70 ≈ 0,83 se lit comme l'épaisseur entre les deux courbes relative au plan. La courbe du plan monte vers 120 ; chaque semaine d'écart non traitée se reporte intégralement sur la date de fin, calée sur S8.

## Exercice 3 — Choisir la bonne forme de V (exercice pivot : décision)

Votre bureau d'études doit équiper un client d'une machine d'assemblage à préhension innovante : budget 900 k€, livraison visée à M14. Deux options sont chiffrées.

![Situation de décision de l'exercice 3 : option A, V complet avec exigences gelées à M0 et risque de refonte à la FAT ; option B, prototype de préhension avant le gel, puis V par sous-ensembles](img/cycle-en-v-ex3-decision.svg)

- **Option A — V complet** : exigences gelées à M0, FAT à M10, réception à M14. Si la préhension innovante ne tient pas (probabilité estimée à 40 % par les bureaux d'études), l'impossibilité est découverte à la FAT : refonte de +270 k€ (+30 % du budget) et +5 mois.
- **Option B — prototype d'abord** : essai de principe de la préhension (60 k€, 2 mois), puis V par sous-ensembles ; FAT à M12, livraison à M14. Si le prototype échoue (même probabilité de 40 %), on redéfinit la préhension : +40 k€ et +2 mois, sans machine à démonter.

1. Calculer le surcoût espéré et le retard espéré de l'option A.
2. Calculer le surcoût espéré et le retard espéré de l'option B.
3. Recommander une option au comité de pilotage et préciser quelles parties du V restent non négociables dans les deux cas.

**Solution.** 1) Option A : le surcoût espéré est la probabilité d'échec multipliée par son coût.

$$\text{Surcoût espéré A} = 0{,}40 \times 270 = 108\ \text{k€}$$

Le retard espéré vaut 0,40 × 5 = 2,0 mois.

2) Option B : les 60 k€ du prototype sont dépensés quoi qu'il arrive ; l'échec ajoute 40 k€ avec la même probabilité.

$$\text{Surcoût espéré B} = 60 + 0{,}40 \times 40 = 76\ \text{k€}$$

Le retard espéré vaut 0,40 × 2 = 0,8 mois.

3) Recommandation : l'option B. Elle économise 108 − 76 = 32 k€ de surcoût espéré et 2,0 − 0,8 = 1,2 mois de retard espéré, pour une livraison visée identique ; surtout, elle borne le risque (au pire +40 k€ et +2 mois) au lieu de l'exposer au pire cas de A (+270 k€, +5 mois, avec pénalités de 8 k€/semaine en plus). Mais la recommandation n'est pas « moins de V » : les exigences de sécurité et réglementaires restent gelées dès M0 dans les deux options, et le V reste appliqué intégralement aux cinq autres sous-ensembles. On ne relâche le gel que sur le seul sous-ensemble techniquement incertain, testé avant gel. C'est la leçon de l'exercice : le V complet est le bon outil quand la technologie est maîtrisée ; il devient une caricature quand on l'applique uniformément à une partie du système qui, elle, demande d'apprendre avant de figer.

![Graphe exact de la correction : surcoût espéré de 108 k€ pour l'option A contre 76 k€ pour la B, retard espéré de 2,0 mois contre 0,8 mois](img/cycle-en-v-ex3-couts.svg)

**Sur le graphe.** Les barres orange (option A) valent 0,40 × 270 = 108 k€ et 0,40 × 5 = 2,0 mois ; les barres vertes (option B) valent 60 + 0,40 × 40 = 76 k€ et 0,40 × 2 = 0,8 mois. ✓ L'écart de 32 k€ (108 − 76) et de 1,2 mois fait pencher la décision vers B sans éliminer A : si la probabilité d'échec tombait à 15 %, le surcoût espéré de A passerait à 0,15 × 270 ≈ 41 k€, sous les 60 k€ du prototype — le V complet redeviendrait défendable, c'est le chiffre, pas le principe, qui tranche.

# Ce qu'il faut retenir

- Le cycle en V relie chaque niveau de description à son niveau de preuve : la descente décompose, la remontée prouve.

  - **$\boldsymbol{\text{une flèche du V} = \text{un essai qui vérifie un document signé}}$**

- Une exigence ne vaut que si un essai peut la clore ; sinon c'est un souhait, et la réception en fera un litige.

  - **$\boldsymbol{\text{Couverture} = \dfrac{\text{exigences couvertes par un essai}}{\text{exigences totales}}}$**

- La campagne d'essais se pilote comme un petit projet : plan cumulé, réalisé cumulé, écart, ratio.

  - **$\boldsymbol{\text{Écart} = \text{Plan cumulé} - \text{Réalisé cumulé}}$**

  - **$\boldsymbol{\text{Ratio d'avancement} = \dfrac{\text{Réalisé cumulé}}{\text{Plan cumulé}}}$**

- Spécification et plan de vérification naissent ensemble et se gèlent ensemble ; après le gel, tout écart passe par une modification ou une dérogation écrite.

  - **$\boldsymbol{\text{ligne vide de traçabilité} = \text{gel refusé}}$**

- Le V brille quand la technologie est maîtrisée ; il devient une caricature quand on le fige uniformément sur une partie du système qui demande d'apprendre d'abord.

  - **$\boldsymbol{\text{Surcoût espéré} = p_{\text{échec}} \times \text{coût de refonte}}$**

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Traduire un besoin flou en exigence pilotable | phrase impérative, chiffrée, numérotée (EX-xxx) | Règle 1 |
| S'assurer que rien ne sera oublié à la réception | matrice de traçabilité exigence ↔ essai | Règle 3 |
| Savoir si le filet de preuve est complet | Couverture = exigences couvertes / exigences totales | Indicateurs |
| Décider quand geler la spécification | jalon de gel, revue croisée spécification/plan d'essais | Règle 3 |
| Remonter le V sans empiler les défauts | miroir : unitaires → intégration → FAT → SAT, PV signés | Règle 2 |
| Suivre une campagne d'essais | Écart = plan − réalisé ; Ratio = réalisé/plan | Indicateurs |
| Choisir entre V complet et V assoupli | surcoût espéré = p(échec) × coût de refonte | Exercice 3 |
| Détecter un V rétrofité ou une cascade figée | dates de signature, revue de conception, pièges | Pièges |

# Ressources et liens

- [Vidéos : le cycle en V en ingénierie système](https://www.youtube.com/results?search_query=cycle+en+V+ing%C3%A9nierie+syst%C3%A8me)
- [Vidéos : vérification et validation, la différence](https://www.youtube.com/results?search_query=v%C3%A9rification+validation+cycle+en+V)
- [Vidéos : essais FAT et SAT de machines industrielles](https://www.youtube.com/results?search_query=FAT+SAT+essais+machine+industrielle)
- [Vidéos : matrice de traçabilité des exigences](https://www.youtube.com/results?search_query=matrice+de+tra%C3%A7abilit%C3%A9+exigences)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
