---
id: Timmy-MGT-PRE-CYCL-001
titre: Cycle en V : décomposer les exigences, valider en miroir
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [industrie, cycle-en-v, validation]
ordre: 2
resume: Le cycle en V relie chaque niveau d'exigences à son niveau d'essais : la descente décompose les besoins du client, la remontée prouve qu'ils sont satisfaits. C'est le squelette des projets industriels prédictifs, de la machine spéciale au système embarqué.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : ISO/IEC/IEEE 15288 (ingénierie système)** · **Vient de** : [Cycle de vie d'un projet](cycle-de-vie.md) · **Sert à** : [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel » (conduite de projet) et ressources de conception (vérification et validation) ; référentiel du métier : ISO/IEC/IEEE 15288

# Ce que la méthode représente

## Le problème que le V résout

Le cycle de vie d'un projet décrit des phases : on exprime le besoin, on conçoit, on réalise, on essaie, on réceptionne. Le modèle Waterfall les aligne en cascade : chaque phase se termine avant que la suivante ne commence.

Sur le terrain industriel, cette cascade a un défaut coûteux : elle ne dit pas **qui prouve quoi, et quand**. Un intégrateur de machines spéciales le découvre à la réception : la machine fonctionne, mais ne fait pas ce que le client attendait.

Personne ne sait dire quelle phrase du cahier des charges est violée, ni quand le malentendu s'est glissé dans les plans.

Le cycle en V est né de l'ingénierie système, pour les systèmes embarqués (défense, puis automobile et machines spéciales). Il répond par une règle simple : **chaque niveau de description a son niveau de preuve**. On ne descend dans le détail qu'à condition de savoir comment on remontera.

Le V n'est donc pas une cascade redevenue à la mode : c'est un contrat de preuve entre deux branches, celle des exigences à gauche et celle des essais à droite.

## La descente : décomposer sans perdre le besoin

La branche gauche du V décompose, du général au particulier :

- les **besoins du client** ;
- les **exigences chiffrées**, réunies dans le dossier de spécification ;
- l'**architecture** du système : quels sous-ensembles, quelles interfaces ;
- la **conception détaillée** : plans de pièces, programmes d'automatisme.

À chaque niveau, la même question : *que faut-il pour satisfaire le niveau au-dessus ?* Une exigence du haut qu'on ne retrouve nulle part en bas sera oubliée ; un détail du bas qui ne remonte à rien est une spéculation coûteuse.

## La remontée : prouver, pas expliquer

La branche droite remonte les preuves dans l'ordre inverse :

- les **essais unitaires** vérifient la conception détaillée ;
- les **essais d'intégration** vérifient l'architecture ;
- les **essais de qualification** chez le fournisseur (FAT, *Factory Acceptance Test*) valident la spécification ;
- l'**acceptation** sur le site du client (SAT, *Site Acceptance Test*) valide les besoins initiaux.

Un défaut détecté en bas n'est pas seulement réparé : il interroge le document d'en face. Chaque flèche horizontale dit « cet essai vérifie ce document signé » : c'est ce qui distingue le V d'un simple planning d'essais.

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

> **À retenir** : le cycle en V n'est pas un planning, c'est un contrat de preuve. Chaque flèche horizontale dit « cet essai vérifie ce document ».
>
> Si la paire n'existe pas, le niveau n'est pas maîtrisé, et la réception devient un examen de rattrapage.

# Les règles et les indicateurs

## Règle 1 — Une exigence qui ne se teste pas n'est pas une exigence

Cette règle prévient l'échec le plus coûteux du V : le litige de réception. « La machine doit être fiable » ne peut être ni satisfait ni violé : rien ne permet de trancher, et la discussion reviendra au moment exact où le projet doit se clore.

La règle impose donc de réécrire chaque besoin en phrase **impérative, chiffrée et conditionnée**, puis de la numéroter : c'est le passage du cahier des charges au dossier de spécification.

La numérotation (EX-001, EX-002…) paraît bureaucratique. Elle permet pourtant de parler d'une exigence en réunion sans la réécrire, et de la retrouver dans tous les documents.

![Panorama en deux panneaux : à gauche la demande floue du client avec trois questions ouvertes, à droite les exigences numérotées EX-014, EX-015, EX-016 du dossier de spécification, chacune reliée à son essai](img/cycle-en-v-exigences.svg)

**Sur le schéma.**

- **Traduction.** « Rapide » devient « cadence ≥ 60 sachets/min » et gagne un essai dédié.
- **Règle de lecture.** Une exigence sans essai possible est un souhait ; un essai sans exigence en face est un coût sans objet.
- **Interprétation.** Le dossier de spécification se lit comme une liste de choses mesurables, pas comme une liste d'intentions.

## Règle 2 — Valider en miroir, niveau par niveau

Cette règle prévient l'empilement de défauts. Si l'on saute un niveau de preuve, par exemple des sous-ensembles jamais essayés seuls et assemblés directement pour la FAT, chaque défaut se cache derrière les autres : le diagnostic à la FAT prend des semaines.

La règle impose donc le miroir : on ne remonte un niveau que lorsque le niveau du dessous est prouvé, par un procès-verbal (PV) d'essai signé. Le miroir se lit dans les deux sens : un essai qui échoue rouvre le document d'en face, pas seulement la pièce.

![Quatre lignes en miroir : besoins du client vers SAT, dossier de spécification vers FAT, architecture vers essais d'intégration, conception détaillée vers essais unitaires, chaque flèche marquée valide ou vérifie](img/cycle-en-v-miroir.svg)

**Sur le schéma.**

- **Lecture.** Un plan de campagne : la remontée est l'image inversée de la descente, au niveau près.
- **Cases de droite.** Elles contiennent des PV signés, pas des impressions.
- **Interprétation.** C'est la différence entre *prouver* et *expliquer*.

## Règle 3 — Spécification et plan de vérification naissent ensemble

Cette règle prévient le V dessiné après coup pour remplir un dossier. Le dossier de spécification et le plan de vérification s'écrivent **en même temps** et se relisent en revue croisée : l'ingénieur essais lit les exigences et demande, pour chacune, « comment veux-tu que je la mesure ? ».

Les deux documents sont gelés ensemble au même jalon. Après le gel, toute évolution passe par une demande de modification chiffrée (délai, coût, essais), ou par une dérogation écrite acceptée par le client ; jamais par un accord verbal.

![Le dossier de spécification et le plan de vérification en vis-à-vis, reliés par un jalon de gel en losange, avec en dessous la matrice de traçabilité qui relie chaque exigence à ses essais](img/cycle-en-v-spec-essais.svg)

**Sur le schéma.**

- **Couple inséparable.** La gauche et la droite du V se préparent avant de se parcourir.
- **Matrice de traçabilité.** En bas, chaque ligne relie une exigence EX-xxx aux essais qui la vérifient.
- **Interprétation.** Une ligne vide signale un trou avant qu'il ne coûte des semaines.

## Indicateurs : couverture, écart et ratio de campagne

Trois chiffres suffisent pour piloter un V. Le **taux de couverture** mesure si le filet est complet : la proportion d'exigences reliées à au moins un essai.

$$\text{Couverture} = \frac{\text{exigences couvertes par un essai}}{\text{exigences totales}}$$

La **campagne d'essais** se suit comme un petit projet, avec son plan cumulé et son réalisé cumulé, semaine par semaine :

$$\text{Écart} = \text{Plan cumulé} - \text{Réalisé cumulé}$$

$$\text{Ratio d'avancement} = \frac{\text{Réalisé cumulé}}{\text{Plan cumulé}}$$

Un ratio inférieur à 1 signifie que la campagne traîne : chaque semaine d'écart se paye au niveau suivant (installation, mise en production), car le planning du client est calé sur la fin de la FAT.

```python run
plan = [8, 20, 36, 56, 80, 104, 124, 140, 150, 156, 160, 160]
real = [6, 16, 30, 48, 70, 92, 118, 138, 150, 157, 160, 160]
for week, (p, r) in enumerate(zip(plan, real), 1):
    print(f"S{week:02d}  plan {p:3d}  réalisé {r:3d}  écart {p - r:3d}  ratio {r / p:.2f}")
```

**Ce que cela représente.**

- **Données.** Plan et réalisé cumulés de la campagne FAT, sur 12 semaines.
- **Méthode.** On calcule chaque semaine $\text{écart} = \text{plan} - \text{réalisé}$ et $\text{ratio} = \text{réalisé} / \text{plan}$.
- **Résultat.** Ratio minimal $6/8 = 0{,}75$ en S1, écart maximal $104 - 92 = 12$ en S6, équilibre en S9 ($150 = 150$).
- **Interprétation.** En S1, le banc d'essai n'est prêt qu'en milieu de semaine ; en S10, la campagne a une exigence d'avance.

## Tableau des symboles et termes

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

Le cycle en V est le deuxième maillon du fil prédictif : le [cycle de vie](cycle-de-vie.md) donne les phases, le V leur donne leur **règle de preuve**. Le Waterfall aligne les phases, mais laisse chaque équipe décider seule de ce qui mérite vérification ; le V verrouille cette question niveau par niveau.

Le V fournit aussi le squelette technique des méthodes suivantes :

- **[PRINCE2](prince2.md)** l'habille de gouvernance : les jalons de gel et de qualification deviennent les points où le comité de pilotage autorise, ou non, la suite.
- **[Stage-Gate](stage-gate.md)** le transpose au développement de produit : les portes de décision s'appuient sur les niveaux de preuve pour investir ou arrêter.

Dans les deux cas, la règle tient : on ne franchit une porte qu'avec des PV, pas avec des promesses.

# Exemple travaillé

Une PME de machines spéciales doit livrer une machine d'ensachage pour la ligne de conditionnement d'un client agroalimentaire. Contrat : 900 k€, livraison à M14, pénalité de retard de 8 k€ par semaine calendaire.

![Le terrain du projet : à gauche l'atelier du fournisseur avec la machine complète et le banc FAT, à droite le site du client avec la ligne de conditionnement et les essais SAT](img/cycle-en-v-machine.svg)

**Étape 1 — Écrire le dossier de spécification.** Le cahier des charges du client compte 22 pages de souhaits. Avec le bureau d'études, le chef de projet les traduit en 240 exigences numérotées :

$$62 \text{ (client)} + 28 \text{ (réglementaires)} + 150 \text{ (internes)} = 240$$

Les exigences réglementaires couvrent la sécurité des machines et le marquage CE ; les internes, la fabricabilité et la maintenance. Chacune est impérative, chiffrée et conditionnée : EX-014 « cadence ≥ 60 sachets/min sur sachets de 500 g », et non « machine rapide ». Le client signe le dossier à M2.

**Étape 2 — Décomposer jusqu'à la conception détaillée.** L'architecture retient 6 sous-ensembles : préhension, convoyeur d'alimentation, tête d'ensachage, table de sortie, automate, pupitre. Chaque exigence système est déclinée en exigences de sous-ensemble.

La conception détaillée produit plans et programmes. Le gel technique intervient à M3, après la revue de conception où l'ingénieur essais a déjà lu les 240 exigences.

**Étape 3 — Préparer la preuve.** Le plan de vérification naît avec la spécification : 168 essais, chacun relié à ses exigences dans la matrice de traçabilité. La couverture vaut $240/240 = 100\,\%$ : aucune exigence sans essai.

La campagne FAT porte sur les 160 exigences de niveau système, planifiées sur 12 semaines ; les 80 autres sont prouvées aux niveaux unitaire et intégration.

**Étape 4 — Fabriquer et remonter le V.** Les essais unitaires couvrent 32 exigences, les essais d'intégration 48 et la FAT 160 :

$$32 + 48 + 160 = 240$$

Chaque niveau est clos par des PV signés avant de remonter au suivant. Deux dérogations écrites sont accordées en cours de route (tolérance d'usinage et peinture), chacune chiffrée et signée par le client.

**Étape 5 — Suivre la campagne FAT.** Le plan prévoit 160 exigences clôturées en 12 semaines, avec un pic de charge au milieu. Le réalisé démarre lentement (banc hydraulique prêt en milieu de S1) et l'écart se creuse jusqu'en S6.

Le chef de projet installe alors un second poste d'essais la nuit, et la campagne finit à la date prévue.

![Graphe exact de la campagne FAT : cumul du plan contre celui du réalisé sur 12 semaines, écart maximal de 12 exigences en S6 marqué par un crochet et une flèche d'appel](img/cycle-en-v-campagne.svg)

**Sur le graphe.**

- **S6.** Le plan prévoit 104 exigences, le réalisé en compte 92 : l'écart vaut $104 - 92 = 12$, soit $12/160 = 7{,}5\,\%$ du total, et le ratio $92/104 \approx 0{,}88$.
- **S7.** Le rattrapage : $+26$ exigences en une semaine contre $+20$ prévues, grâce au second poste.
- **S10.** Le réalisé (157) dépasse le plan (156).
- **Interprétation.** Les 12 semaines tiennent : la pénalité de 8 k€ par semaine est évitée.

# Pièges classiques

> **Piège classique** : écrire des exigences incontestables mais invérifiables. « La machine doit être fiable » ne peut être ni prouvé ni violé.
>
> Sur les 240 exigences du dossier, 38 (soit $38/240 \approx 16\,\%$) arrivent sans valeur ni condition de mesure. À la FAT, aucun PV ne peut les clôturer : le client conteste la réception, et la pénalité court.
>
> Moyen de détection : balayer la matrice de traçabilité au jalon de gel ; toute exigence sans essai bloque le gel, ou devient explicitement un « souhait non contractuel ».

> **Piège n°2** : dessiner le V après coup. La conception avance, puis on rédige le dossier de spécification « pour compléter le dossier », et l'on invente des essais qui collent aux plans déjà usinés.
>
> La traçabilité devient une fiction : aucune exigence n'est liée à un essai avant le premier plan d'usinage.
>
> Moyen de détection : comparer la date de signature du dossier de spécification à celle des premiers plans ; si le dossier suit la conception, la FAT devient un examen de rattrapage.

> **Piège n°3** : figer la cascade, c'est-à-dire interdire tout retour. Un V dirigé en cascade pure refuse de rouvrir une exigence quand les essais la contredisent.
>
> Une impossibilité d'architecture découverte à l'intégration, déjà usinée partout, coûte alors 6 semaines de reprise au lieu de 6 jours en conception.
>
> Moyen de détection : un jalon de gel sans revue de faisabilité en amont. Le V n'interdit pas le retour : il le rend traçable et chiffré.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Répartir les exigences sur les niveaux du V

**Difficulté : 1/5**

Le dossier de spécification de la machine d'ensachage compte 240 exigences : 62 du client, 28 réglementaires et 150 internes. Le plan de vérification les prouve à trois niveaux du V : 32 aux essais unitaires, 48 aux essais d'intégration et 160 à la FAT.

1. Vérifier que les deux répartitions totalisent bien 240 exigences.
2. Calculer la part de chaque niveau d'essai, en pourcentage.
3. Quelle part des exigences le client ne verra-t-il jamais prouvée sous ses yeux à la FAT ?

**Solution.**

1. **Totaux.** $62 + 28 + 150 = 240$ et $32 + 48 + 160 = 240$ : les deux comptes sont justes.

2. **Parts.** Unitaires $32/240 \approx 13{,}3$ % ; intégration $48/240 = 20$ % ; FAT $160/240 \approx 66{,}7$ %.

3. **Hors FAT.** $32 + 48 = 80$ exigences, soit un tiers, sont prouvées en interne : le client ne les voit que par leurs PV signés. C'est pourquoi chaque niveau se clôt par des PV avant de remonter le V.

::: demonstration

**Données.** Origines 62, 28, 150 ; niveaux d'essai 32, 48, 160 ; total annoncé 240.

**On cherche.** Les deux totaux et la part de chaque niveau.

**Raisonnement.** Démonstration directe : on additionne chaque répartition, puis on divise chaque effectif par le total.

Les deux sommes donnent le même total :

$$62 + 28 + 150 = 240 \qquad 32 + 48 + 160 = 240$$

La part d'un niveau est son effectif divisé par 240 :

$$\frac{32}{240} \approx 0{,}133 \qquad \frac{48}{240} = 0{,}2 \qquad \frac{160}{240} \approx 0{,}667$$

**Conclusion.** Les essais unitaires prouvent 13,3 % des exigences, l'intégration 20 % et la FAT 66,7 % ; un tiers des exigences n'est prouvé que par des PV internes.

:::

```python run
ORIGINS = {"client": 62, "réglementaires": 28, "internes": 150}
LEVELS = {"unitaires": 32, "intégration": 48, "FAT": 160}

total = sum(ORIGINS.values())
print(f"total par origine : {total}, par niveau : {sum(LEVELS.values())}")
for level, count in LEVELS.items():
    print(f"{level} : {count} exigences, {100 * count / total:.1f} %".replace(".", ","))
```

![Exercice 1, barre empilée exacte des 240 exigences par niveau d'essai : unitaires 32 (13,3 %) en bleu, intégration 48 (20 %) en violet, FAT 160 (66,7 %) en orange ; au-dessus, la même barre par origine : client 62, réglementaires 28, internes 150](img/cycle-en-v-repartition.svg)

**Sur le graphe.**

- **Barre du haut.** Les trois origines remplissent les 240 exigences.
- **Barre du bas.** Les trois niveaux d'essai remplissent la même longueur : rien n'est oublié.
- **Interprétation.** Deux tiers des preuves se font devant le client à la FAT ; le tiers restant repose sur la discipline des PV internes.

## Exercice 2 — Couvrir les exigences d'essais

**Difficulté : 2/5**

Le plan de vérification d'une machine de palettisation retient 120 exigences pour la campagne FAT, en trois domaines : mécanique 60, automatisme 40, sécurité 20. Les essais planifiés couvrent 54 exigences mécaniques, 34 d'automatisme et 8 de sécurité.

1. Calculer le taux de couverture global de la campagne.
2. Calculer le taux de couverture de chaque domaine.
3. Quel domaine traiter en priorité avant le jalon FAT, et pourquoi ?

**Solution.**

1. La couverture globale compte les exigences couvertes, $54 + 34 + 8 = 96$, sur 120 :

$$\text{Couverture} = \frac{96}{120} = 0{,}80$$

2. Par domaine : mécanique $54/60 = 0{,}90$ ; automatisme $34/40 = 0{,}85$ ; sécurité $8/20 = 0{,}40$.

3. La priorité va à la sécurité : 40 % de couverture, soit 12 exigences de sécurité sans preuve prévue. Une non-conformité de sécurité bloque la mise en service et peut interdire la déclaration de conformité CE.

On ajoute donc des essais de sécurité (verrouillages, arrêts d'urgence) avant le gel du plan de vérification, quitte à reporter des essais de confort.

::: demonstration

**Données.** Exigences par domaine $n = (60\,;\,40\,;\,20)$, exigences couvertes $c = (54\,;\,34\,;\,8)$.

**On cherche.** La couverture globale et celle de chaque domaine.

**Raisonnement.** Démonstration directe : on applique la définition de la couverture, globalement puis domaine par domaine.

On additionne les exigences couvertes :

$$\sum c_i = 54 + 34 + 8 = 96$$

On additionne les exigences totales :

$$\sum n_i = 60 + 40 + 20 = 120$$

La couverture globale est leur quotient :

$$\frac{96}{120} = 0{,}80$$

Pour la sécurité, on applique la même définition :

$$\frac{8}{20} = 0{,}40$$

Le nombre d'exigences de sécurité sans essai vaut :

$$20 - 8 = 12$$

**Conclusion.** La couverture globale vaut 80 %, celle de la sécurité 40 % seulement, avec 12 exigences sans preuve : c'est le domaine prioritaire.

:::

```python run
domains = {"mécanique": (60, 54), "automatisme": (40, 34), "sécurité": (20, 8)}
total = sum(n for n, _ in domains.values())
covered = sum(c for _, c in domains.values())
print(f"couverture globale = {covered}/{total} = {covered / total:.2f}")
for name, (n, c) in domains.items():
    print(f"{name} : {c}/{n} = {c / n:.2f} ; sans essai : {n - c}")
```

![Graphe exact de l'exercice 2 : pour chaque domaine, exigences couvertes en bleu et sans essai en orange, avec l'alerte sécurité à 40 % de couverture](img/cycle-en-v-ex1-couverture.svg)

**Sur le graphe.**

- **Barres bleues.** Les exigences couvertes : 54, 34 et 8, soit 96 sur 120.
- **Barre orange de la sécurité.** 12 exigences sans essai : la plus grande de toutes.
- **Interprétation.** C'est le trou dans le filet que l'on doit voir avant la FAT, pas après.

## Exercice 3 — Suivre la campagne d'essais

**Difficulté : 3/5**

La campagne FAT d'un projet frère suit ce plan cumulé sur 8 semaines (120 exigences) : 10, 25, 45, 70, 90, 108, 118, 120. À la fin de S4, le réalisé cumulé vaut 8, 20, 36 puis 58 exigences.

1. Calculer l'écart plan-réalisé en S4, en exigences puis en pourcentage du total.
2. Calculer le ratio d'avancement de la campagne.
3. Quelle cadence faudrait-il en S5 pour tenir le plan (90 exigences) ? Est-ce plausible sans action ?

**Solution.**

1. L'écart en S4 vaut $70 - 58 = 12$ exigences, soit $12/120 = 10\,\%$ du total.

2. Le ratio d'avancement vaut :

$$\text{Ratio} = \frac{58}{70} \approx 0{,}83$$

La campagne tourne à 83 % de sa cadence prévue.

3. Tenir le plan exige $90 - 58 = 32$ exigences en S5. Or la meilleure semaine réalisée, S4, a donné $+22$, et le plan lui-même ne demande jamais plus de $+25$.

Une semaine à $+32$ sans moyen supplémentaire est irréaliste : il faut une action (second poste d'essais, banc supplémentaire) ou une renégociation de la fin de campagne, avant que l'écart ne se propage à l'installation chez le client.

::: demonstration

**Données.** Plan cumulé $P = (10, 25, 45, 70, 90, \dots)$, réalisé cumulé $R = (8, 20, 36, 58)$, total 120.

**On cherche.** L'écart et le ratio en S4, puis la cadence nécessaire en S5.

**Raisonnement.** Démonstration directe : on applique les définitions, puis on compare la cadence nécessaire aux cadences observées.

L'écart en S4 est la différence des cumuls :

$$P_4 - R_4 = 70 - 58 = 12$$

Le ratio est leur quotient :

$$\frac{R_4}{P_4} = \frac{58}{70} \approx 0{,}83$$

La cadence nécessaire en S5 est l'écart entre le plan de S5 et le réalisé de S4 :

$$P_5 - R_4 = 90 - 58 = 32$$

La meilleure cadence réalisée est celle de S4 :

$$R_4 - R_3 = 58 - 36 = 22 < 32$$

**Conclusion.** L'écart vaut 12 exigences (10 %), le ratio 0,83 ; il faudrait 32 exigences en S5, bien au-dessus des 22 de la meilleure semaine : une action est nécessaire.

:::

```python run
plan = [10, 25, 45, 70, 90, 108, 118, 120]
real = [8, 20, 36, 58]
TOTAL = 120
gap = plan[3] - real[3]
print(f"écart S4 = {gap} exigences ({gap / TOTAL:.0%}) ; ratio = {real[3] / plan[3]:.2f}")
best = max(b - a for a, b in zip([0] + real, real))
print(f"cadence nécessaire en S5 = {plan[4] - real[3]} ; meilleure semaine réalisée = {best}")
```

![Graphe exact de l'exercice 3 : plan cumulé sur 8 semaines en bleu, réalisé sur 4 semaines en orange, écart de 12 exigences en S4 marqué par un crochet](img/cycle-en-v-ex2-plan-realise.svg)

**Sur le graphe.**

- **S4.** Le plan atteint 70, le réalisé 58 : l'écart de 12 exigences vaut 10 % du total.
- **Ratio.** $58/70 \approx 0{,}83$ se lit comme l'épaisseur entre les deux courbes, rapportée au plan.
- **Interprétation.** Chaque semaine d'écart non traitée se reporte sur la date de fin, calée sur S8.

## Exercice 4 — Un poste de nuit contre les pénalités

**Difficulté : 3/5**

Une campagne FAT doit clôturer 200 exigences en 10 semaines, soit 20 par semaine. La pénalité de retard du contrat vaut 8 k€ par semaine entamée. À la fin de S4, seules 60 exigences sont clôturées : la cadence réelle est de 15 par semaine.

Le chef de projet peut ouvrir, dès S5, un poste de nuit qui ajoute 6 exigences par semaine, pour 3 k€ par semaine entamée.

1. Calculer le ratio d'avancement en S4 et la date de fin si la cadence reste à 15 par semaine.
2. Calculer la date de fin avec le poste de nuit.
3. Comparer les deux coûts, pénalités comprises, et conclure.

**Solution.**

1. **Sans action.** Le plan prévoit 80 exigences en S4 : ratio $60/80 = 0{,}75$. À 15 par semaine, la campagne finit après $200/15 \approx 13{,}33$ semaines : 3,33 semaines de retard, donc 4 semaines entamées et 32 k€ de pénalités.

2. **Avec le poste de nuit.** Il reste 140 exigences à 21 par semaine : $140/21 \approx 6{,}67$ semaines, fin à $4 + 6{,}67 = 10{,}67$ semaines. Le retard tombe à 0,67 semaine : une semaine entamée, 8 k€.

3. **Coûts.** Le poste de nuit dure 7 semaines entamées, $7 \times 3 = 21$ k€ ; total $21 + 8 = 29$ k€, contre 32 k€ sans action. L'écart est faible, mais le poste de nuit livre aussi presque trois semaines plus tôt au client : on l'ouvre.

::: demonstration

**Données.** 200 exigences ; plan 20 par semaine ; réalisé 60 en S4 ; cadence 15 par semaine ; poste de nuit +6 par semaine pour 3 k€ ; pénalité 8 k€ par semaine entamée.

**On cherche.** Le ratio, les dates de fin et les coûts des deux options.

**Raisonnement.** Démonstration directe : durée = exigences restantes / cadence ; une semaine entamée compte pour une semaine entière.

Ratio en S4, puis fin sans action :

$$\frac{60}{4 \times 20} = 0{,}75 \qquad \frac{200}{15} \approx 13{,}33 \text{ semaines}$$

Avec le poste de nuit, il reste $200 - 60 = 140$ exigences à $15 + 6 = 21$ par semaine :

$$4 + \frac{140}{21} \approx 10{,}67 \text{ semaines}$$

Les retards, 3,33 et 0,67 semaine, entament 4 et 1 semaines. Coûts totaux :

$$4 \times 8 = 32 \text{ k€} \qquad 7 \times 3 + 1 \times 8 = 29 \text{ k€}$$

**Conclusion.** Sans action, la campagne finit à 13,33 semaines pour 32 k€ de pénalités ; avec le poste de nuit, à 10,67 semaines pour 29 k€ au total.

:::

```python run
import math

REQUIREMENTS = 200
PLANNED_WEEKS = 10
DONE_WEEK_4 = 60
RATE = 15            # exigences par semaine
NIGHT_RATE = 6       # exigences par semaine en plus
NIGHT_COST = 3.0     # k€ par semaine entamée
PENALTY = 8.0        # k€ par semaine entamée


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


ratio = DONE_WEEK_4 / (4 * REQUIREMENTS / PLANNED_WEEKS)
end_as_is = REQUIREMENTS / RATE
end_night = 4 + (REQUIREMENTS - DONE_WEEK_4) / (RATE + NIGHT_RATE)
cost_as_is = math.ceil(end_as_is - PLANNED_WEEKS) * PENALTY
cost_night = (math.ceil(end_night - 4) * NIGHT_COST
              + math.ceil(end_night - PLANNED_WEEKS) * PENALTY)
print(f"ratio en S4 : {fr(ratio, 2)}")
print(f"sans action : fin à {fr(end_as_is, 2)} semaines, {fr(cost_as_is, 0)} k€")
print(f"poste de nuit : fin à {fr(end_night, 2)} semaines, {fr(cost_night, 0)} k€")
```

![Exercice 4, graphe exact du réalisé cumulé en exigences en fonction de la semaine, de S0 à S14 : plan en tirets gris, 20 par semaine jusqu'à 200 en S10 ; réalisé bleu, 60 en S4 ; prolongement à 15 par semaine en tirets orange jusqu'à 200 en S13,33 ; poste de nuit violet à 21 par semaine jusqu'à 200 en S10,67 ; ligne rouge verticale à S10, date contractuelle](img/cycle-en-v-poste-nuit.svg)

**Sur le graphe.**

- **Tirets gris.** Le plan atteint 200 exigences en S10.
- **Tirets orange.** À 15 par semaine, la campagne ne finit qu'en S13,33 : 4 semaines de pénalités.
- **Droite violette.** Le poste de nuit raidit la pente à 21 par semaine et ramène la fin à S10,67.
- **Interprétation.** Un ratio de 0,75 en S4 annonce un retard d'un tiers de la durée : c'est le bon moment pour agir, pas en S9.

## Exercice 5 — Dimensionner le banc de la FAT

**Difficulté : 4/5**

La FAT de la machine d'ensachage doit prouver 160 exigences en 12 semaines. Un essai occupe le banc 3 h en moyenne par exigence, PV compris. Le banc est disponible 35 h par semaine en journée.

Un poste de nuit peut ajouter 25 h de banc par semaine, pour 70 € de l'heure. La pénalité de retard vaut 8 k€ par semaine entamée.

1. Calculer la charge de la campagne en heures et sa durée avec le seul poste de jour. Quelle pénalité ?
2. Combien de semaines de poste de nuit faut-il au minimum pour finir en 12 semaines ? Au plus tard, quand faut-il l'ouvrir ?
3. Comparer le coût du poste de nuit à la pénalité évitée, puis dire pourquoi on l'ouvre plus tôt en pratique.

**Solution.**

1. **Charge.** $160 \times 3 = 480$ h. De jour seul : $480/35 \approx 13{,}71$ semaines, soit 1,71 semaine de retard, 2 semaines entamées et 16 k€ de pénalités.

2. **Poste de nuit.** Le jour offre $35 \times 12 = 420$ h ; il manque 60 h. À 25 h par semaine, il faut $60/25 = 2{,}4$, donc 3 semaines de nuit : au plus tard de S10 à S12.

3. **Coûts.** $3 \times 25 \times 70 = 5\,250$ € contre 16 000 € de pénalités : le poste de nuit est trois fois moins cher. Ouvert en S10, il ne laisse aucune marge pour refaire un essai raté ; on l'ouvre donc plus tôt, dès que le ratio d'avancement passe sous 1.

::: demonstration

**Données.** 160 exigences ; 3 h par exigence ; 35 h de jour par semaine ; 12 semaines ; poste de nuit 25 h par semaine à 70 € l'heure ; pénalité 8 k€ par semaine entamée.

**On cherche.** La durée de jour seul, le nombre minimal de semaines de nuit et la comparaison des coûts.

**Raisonnement.** Démonstration directe : charge = nombre d'exigences × durée d'essai ; durée = charge / capacité ; un nombre de semaines se compte par excès.

Charge, puis durée avec le seul poste de jour :

$$160 \times 3 = 480 \text{ h} \qquad \frac{480}{35} \approx 13{,}71 \text{ semaines}$$

Heures manquantes en 12 semaines, puis semaines de nuit nécessaires :

$$480 - 35 \times 12 = 60 \text{ h} \qquad \frac{60}{25} = 2{,}4$$

On arrondit par excès à 3 semaines. Le coût du poste de nuit est $3 \times 25 \times 70 = 5\,250$ €.

**Conclusion.** De jour seul, la FAT dure 13,71 semaines et coûte 16 k€ de pénalités ; trois semaines de nuit, au plus tard de S10 à S12, la ramènent à 12 semaines pour 5 250 €.

:::

```python run
import math

REQUIREMENTS = 160
HOURS_PER_REQUIREMENT = 3
DAY_HOURS = 35          # h par semaine
WEEKS = 12
NIGHT_HOURS = 25        # h par semaine
NIGHT_RATE = 70         # € par heure
PENALTY = 8000          # € par semaine entamée


def fr(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


load = REQUIREMENTS * HOURS_PER_REQUIREMENT
day_only = load / DAY_HOURS
penalty = math.ceil(day_only - WEEKS) * PENALTY
missing = load - DAY_HOURS * WEEKS
night_weeks = math.ceil(missing / NIGHT_HOURS)
print(f"charge : {load} h, jour seul : {fr(day_only, 2)} semaines, pénalité {fr(penalty, 0)} €")
print(f"heures manquantes : {missing} h, semaines de nuit : {night_weeks}")
print(f"ouvrir au plus tard en S{WEEKS - night_weeks + 1}")
print(f"coût du poste de nuit : {fr(night_weeks * NIGHT_HOURS * NIGHT_RATE, 0)} €")
```

![Exercice 5, graphe exact des heures de banc cumulées en fonction de la semaine, de S0 à S14 : charge de 480 h en tirets rouges ; jour seul en bleu, 35 h par semaine, qui atteint 480 h en S13,71 ; avec trois semaines de nuit de S10 à S12, en violet, pente de 60 h par semaine, 480 h atteintes en S11,75, avant S12 ; ligne verte à S12, date contractuelle](img/cycle-en-v-banc-fat.svg)

**Sur le graphe.**

- **Droite bleue.** Le seul poste de jour atteint 480 h en S13,71 : trop tard.
- **Ligne violette.** À partir de S10, la pente passe de 35 à 60 h par semaine et touche 480 h en S11,75, juste avant S12.
- **Interprétation.** Ouvrir le poste de nuit au dernier moment ne laisse aucune réserve : le calcul donne la date limite, pas la bonne date.

## Exercice 6 — Choisir la bonne forme de V

**Difficulté : 4/5**

Votre bureau d'études doit équiper un client d'une machine d'assemblage à préhension innovante : budget 900 k€, livraison visée à M14. Deux options sont chiffrées.

![Situation de décision de l'exercice 6 : option A, V complet avec exigences gelées à M0 et risque de refonte à la FAT ; option B, prototype de préhension avant le gel, puis V par sous-ensembles](img/cycle-en-v-ex3-decision.svg)

- **Option A — V complet.** Exigences gelées à M0, FAT à M10, réception à M14. Si la préhension ne tient pas (probabilité estimée à 40 %), l'impossibilité est découverte à la FAT : refonte de 270 k€ (30 % du budget) et 5 mois de retard.
- **Option B — prototype d'abord.** Essai de principe de la préhension (60 k€, 2 mois), puis V par sous-ensembles ; FAT à M12, livraison à M14. Si le prototype échoue (même probabilité), on redéfinit la préhension : 40 k€ et 2 mois de plus, sans machine à démonter.

1. Calculer le surcoût espéré et le retard espéré de l'option A.
2. Calculer le surcoût espéré et le retard espéré de l'option B.
3. Recommander une option au comité de pilotage et préciser quelles parties du V restent non négociables dans les deux cas.

**Solution.**

1. Pour A, le surcoût espéré est la probabilité d'échec multipliée par son coût :

$$\text{Surcoût espéré A} = 0{,}40 \times 270 = 108\ \text{k€} \qquad \text{Retard espéré A} = 0{,}40 \times 5 = 2{,}0\ \text{mois}$$

2. Pour B, les 60 k€ du prototype sont dépensés quoi qu'il arrive ; l'échec ajoute 40 k€ avec la même probabilité :

$$\text{Surcoût espéré B} = 60 + 0{,}40 \times 40 = 76\ \text{k€} \qquad \text{Retard espéré B} = 0{,}40 \times 2 = 0{,}8\ \text{mois}$$

3. Recommandation : **l'option B**. Elle économise $108 - 76 = 32$ k€ de surcoût espéré et $2{,}0 - 0{,}8 = 1{,}2$ mois de retard espéré, pour la même livraison visée. Surtout, elle borne le risque à 40 k€ et 2 mois, au lieu du pire cas de A (270 k€ et 5 mois, plus 8 k€ de pénalité par semaine).

Mais la recommandation n'est pas « moins de V » :

- les exigences de sécurité et réglementaires restent gelées dès M0 dans les deux options ;
- le V reste appliqué intégralement aux cinq autres sous-ensembles.

On ne relâche le gel que sur le seul sous-ensemble techniquement incertain, testé avant le gel. Le V complet est le bon outil quand la technologie est maîtrisée ; il devient une caricature quand on l'impose à une partie qui demande d'apprendre avant de figer.

::: demonstration

**Données.** Probabilité d'échec $p = 0{,}40$ ; A : impact 270 k€ et 5 mois ; B : coût certain 60 k€, impact 40 k€ et 2 mois.

**On cherche.** Les surcoûts et retards espérés des deux options.

**Raisonnement.** Démonstration directe : le surcoût d'une option est son coût certain plus l'espérance de son coût aléatoire, $p \times I$.

Pour A, il n'y a pas de coût certain :

$$E_A = p \times 270 = 0{,}40 \times 270 = 108$$

Pour B, on ajoute le coût du prototype :

$$E_B = 60 + p \times 40 = 60 + 16 = 76$$

On compare les deux surcoûts espérés :

$$E_B = 76 < E_A = 108$$

Les retards espérés se calculent de la même façon :

$$p \times 5 = 2{,}0 \qquad p \times 2 = 0{,}8$$

Enfin, A redeviendrait préférable si $p \times 270 < 60 + p \times 40$, c'est-à-dire si :

$$p < \frac{60}{230} \approx 0{,}26$$

**Conclusion.** Avec $p = 0{,}40$, l'option B coûte 32 k€ et 1,2 mois de moins en espérance ; le V complet ne redeviendrait préférable que pour une probabilité d'échec inférieure à 26 % environ.

:::

```python run
p = 0.40
cost_a, delay_a = p * 270, p * 5
cost_b, delay_b = 60 + p * 40, p * 2
print(f"A : surcoût espéré {cost_a:.0f} k€, retard espéré {delay_a:.1f} mois")
print(f"B : surcoût espéré {cost_b:.0f} k€, retard espéré {delay_b:.1f} mois")
print(f"seuil de probabilité où A redevient préférable : {60 / (270 - 40):.2f}")
```

![Graphe exact de la correction : surcoût espéré de 108 k€ pour l'option A contre 76 k€ pour la B, retard espéré de 2,0 mois contre 0,8 mois](img/cycle-en-v-ex3-couts.svg)

**Sur le graphe.**

- **Barres orange (A).** $0{,}40 \times 270 = 108$ k€ et $0{,}40 \times 5 = 2{,}0$ mois.
- **Barres vertes (B).** $60 + 0{,}40 \times 40 = 76$ k€ et $0{,}40 \times 2 = 0{,}8$ mois.
- **Sensibilité.** Avec une probabilité d'échec de 15 %, A ne coûterait que $0{,}15 \times 270 \approx 41$ k€, contre $60 + 6 = 66$ k€ pour B.
- **Interprétation.** C'est le chiffre, pas le principe, qui tranche : la décision dépend entièrement de la probabilité d'échec estimée.

## Exercice 7 — Signer ou non les PV de deux exigences à la FAT (exercice pivot : preuve statistique)

**Difficulté : 5/5**

À la FAT de la machine d'ensachage, le client doit signer les PV de deux exigences :

- **EX-014.** Cadence d'au moins 60 sachets par minute. On a mesuré 36 lots d'une minute : moyenne $\bar{x} = 61{,}4$ sachets par minute, écart type $s = 1{,}8$.
- **EX-021.** Taux de rebut d'au plus 1 %. Sur 1 200 sachets, 9 sont rebutés.

Le client accepte une exigence si l'intervalle de confiance à 95 % de la grandeur mesurée est entièrement du bon côté du seuil.

1. EX-014 est-elle prouvée ?
2. EX-021 est-elle prouvée ?
3. Si la fréquence de rebut reste à 0,75 %, combien de sachets faut-il pour prouver EX-021, et combien de temps d'essai en plus à 60 sachets par minute ?

![Exercice 7 : la machine d'ensachage sur le banc FAT et les deux PV à signer : EX-014, cadence ≥ 60 sachets/min, 36 lots d'une minute, moyenne 61,4, écart type 1,8 ; EX-021, rebut ≤ 1 %, 9 rebuts sur 1 200 sachets](img/cycle-en-v-pv-fat.svg)

**Rappel.** [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : à 95 %, une moyenne est encadrée par $\bar{x} \pm 1{,}96\,s/\sqrt{n}$ pour $n \geq 30$, et une fréquence $f$ par $f \pm 1{,}96\sqrt{f(1-f)/n}$.

**Rappel.** [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : la moyenne de $n$ mesures fluctue $\sqrt{n}$ fois moins qu'une mesure seule ; pour diviser la demi-largeur d'un intervalle par 2, il faut 4 fois plus de mesures.

**Solution.**

1. **EX-014.** Demi-largeur $1{,}96 \times 1{,}8/6 \approx 0{,}59$ : l'intervalle va de 60,81 à 61,99 sachets par minute, entièrement au-dessus de 60. L'exigence est prouvée.

2. **EX-021.** $f = 9/1\,200 = 0{,}75$ % ; demi-largeur $1{,}96\sqrt{0{,}0075 \times 0{,}9925/1\,200} \approx 0{,}49$ %. La borne haute vaut 1,24 % : au-dessus de 1 %. Le taux mesuré est bon, mais il n'est pas prouvé.

3. **Essai prolongé.** Il faut une demi-largeur d'au plus $1 - 0{,}75 = 0{,}25$ % : $n \geq (1{,}96/0{,}0025)^2 \times 0{,}0075 \times 0{,}9925 \approx 4\,575{,}3$, soit 4 576 sachets. Il en manque 3 376, environ 56 minutes à 60 sachets par minute.

**Décision : on signe le PV d'EX-014. Pour EX-021, on ne refuse pas la machine et on ne signe pas sur une impression : on prolonge l'essai d'une heure, jusqu'à 4 576 sachets, et le PV se signera si la borne haute passe sous 1 %.**

::: demonstration

**Données.** EX-014 : $n = 36$, $\bar{x} = 61{,}4$, $s = 1{,}8$, seuil 60. EX-021 : $n = 1\,200$, 9 rebuts, seuil 1 %. Coefficient 1,96 ; cadence d'essai 60 sachets par minute.

**On cherche.** Les deux intervalles de confiance et l'effectif qui prouverait EX-021.

**Raisonnement.** Démonstration directe : on calcule chaque intervalle et on le compare au seuil ; pour l'effectif, on impose que la demi-largeur ne dépasse pas l'écart entre la fréquence et le seuil, puis on isole $n$.

Intervalle de la cadence, avec $\sqrt{36} = 6$ :

$$61{,}4 - 1{,}96 \times \frac{1{,}8}{6} \approx 60{,}81 \geq 60$$

Intervalle du rebut, avec $f = 0{,}0075$ :

$$0{,}0075 + 1{,}96\sqrt{\frac{0{,}0075 \times 0{,}9925}{1\,200}} \approx 0{,}0124 > 0{,}01$$

On veut $1{,}96\sqrt{f(1-f)/n} \leq 0{,}0025$. Les deux membres sont positifs : on élève au carré, puis on isole $n$ :

$$n \geq \left(\frac{1{,}96}{0{,}0025}\right)^2 \times 0{,}0075 \times 0{,}9925 \approx 4\,575{,}3$$

Il manque $4\,576 - 1\,200 = 3\,376$ sachets, soit $3\,376/60 \approx 56$ minutes.

**Conclusion.** EX-014 est prouvée (borne basse 60,81 sachets par minute) ; EX-021 ne l'est pas encore (borne haute 1,24 %) et demande 4 576 sachets, environ 56 minutes d'essai en plus.

:::

```python run
import math

Z = 1.96
RATE_LOTS, RATE_MEAN, RATE_STD, RATE_MIN = 36, 61.4, 1.8, 60.0
BAGS, REJECTS, REJECT_MAX = 1200, 9, 0.01
TEST_SPEED = 60          # sachets par minute


def fr(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def yes_no(flag):
    return "oui" if flag else "non"


low = RATE_MEAN - Z * RATE_STD / math.sqrt(RATE_LOTS)
print(f"EX-014 : borne basse {fr(low, 2)} sachets/min, prouvée : {yes_no(low >= RATE_MIN)}")
f = REJECTS / BAGS
high = f + Z * math.sqrt(f * (1 - f) / BAGS)
print(f"EX-021 : f = {fr(100 * f, 2)} %, borne haute {fr(100 * high, 2)} %, "
      f"prouvée : {yes_no(high <= REJECT_MAX)}")
needed = math.ceil((Z / (REJECT_MAX - f)) ** 2 * f * (1 - f))
print(f"sachets nécessaires : {fr(needed, 0)}, "
      f"temps en plus : {fr((needed - BAGS) / TEST_SPEED, 0)} min")
```

![Exercice 7, graphe exact de la borne haute à 95 % du taux de rebut en % en fonction du nombre de sachets essayés, de 500 à 6 000, pour une fréquence de 0,75 % : courbe bleue décroissante ; 1,24 % à 1 200 sachets (point orange) ; seuil de 1 % en tirets rouges, atteint à 4 576 sachets (point vert) ; fréquence 0,75 % en tirets gris](img/cycle-en-v-borne-rebut.svg)

**Sur le graphe.**

- **Courbe bleue.** La borne haute descend vers 0,75 % quand le nombre de sachets grandit, comme $1/\sqrt{n}$.
- **Point orange.** À 1 200 sachets, elle vaut encore 1,24 % : le PV ne peut pas être signé.
- **Point vert.** Elle passe sous 1 % à 4 576 sachets, environ une heure d'essai de plus.
- **Interprétation.** À la remontée du V, une exigence n'est prouvée que si l'essai est assez long pour que le hasard ne puisse plus expliquer le résultat.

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
| Choisir entre V complet et V assoupli | surcoût espéré = p(échec) × coût de refonte | Exercice 6 |
| Vérifier la répartition des preuves | part d'un niveau = exigences prouvées à ce niveau / exigences totales | Exercice 1 |
| Rattraper une campagne en retard | fin = exigences restantes / cadence ; coût = renfort + pénalités | Exercice 4 |
| Dimensionner un banc d'essai | charge = exigences × durée d'essai ; semaines de renfort arrondies par excès | Exercice 5 |
| Prouver une exigence chiffrée | intervalle de confiance à 95 % entièrement du bon côté du seuil | Exercice 7 |
| Détecter un V rétrofité ou une cascade figée | dates de signature, revue de conception, pièges | Pièges |

# Ressources et liens

- [Vidéos : le cycle en V en ingénierie système](https://www.youtube.com/results?search_query=cycle+en+V+ing%C3%A9nierie+syst%C3%A8me)
- [Vidéos : vérification et validation, la différence](https://www.youtube.com/results?search_query=v%C3%A9rification+validation+cycle+en+V)
- [Vidéos : essais FAT et SAT de machines industrielles](https://www.youtube.com/results?search_query=FAT+SAT+essais+machine+industrielle)
- [Vidéos : matrice de traçabilité des exigences](https://www.youtube.com/results?search_query=matrice+de+tra%C3%A7abilit%C3%A9+exigences)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
