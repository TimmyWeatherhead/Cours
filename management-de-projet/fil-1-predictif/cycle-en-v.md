---
id: Timmy-MGT-PRE-CYCL-001
titre: Cycle en V : décomposer les exigences, valider en miroir
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [industrie, cycle-en-v, validation]
ordre: 2
resume: Le cycle en V relie chaque document de conception à l'essai qui le prouve. Le cours apprend à écrire une exigence que l'on peut tester, à suivre une campagne d'essais avec deux indicateurs, et à décider ce que l'on signe à la réception d'une machine.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Vient de** : [Cycle de vie d'un projet](cycle-de-vie.md) · **Sert à** : [Waterfall et chemin critique](waterfall-chemin-critique.md), [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel », partie gestion de projet ; référentiel du métier : norme ISO/IEC/IEEE 15288:2023 sur les processus du cycle de vie des systèmes

**À la fin de ce cours, vous saurez :**

- associer chaque document de conception à l'essai qui le prouve (exercice 1) ;
- mesurer la couverture d'un plan d'essais et repérer ce qui manque (exercice 2) ;
- suivre une campagne d'essais et prévoir sa date de fin (exercices 3 et 4) ;
- chiffrer un renfort et le comparer aux pénalités de retard (exercices 4 et 5) ;
- décider quand figer la conception et quand signer un essai (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème que le V résout

Un atelier livre une machine à son client. Elle tourne, mais elle ne fait pas ce que le client attendait. Personne ne sait dire quelle phrase du cahier des charges n'est pas respectée, ni quand l'erreur est entrée dans les plans.

Le [cycle de vie d'un projet](cycle-de-vie.md) donne l'ordre des phases : besoin, conception, réalisation, essais, réception. Il ne dit pas **qui prouve quoi, et quand**.

Le **cycle en V** répond par une règle : **chaque document de conception a son essai**. Dès que l'on écrit un document, on prévoit l'essai qui le vérifiera.

::: facile
Le **cycle en V** sert à prouver qu'un produit est conforme.
On écrit d'abord ce que le produit doit faire.
On prévoit tout de suite l'essai qui le prouvera.
À la fin, on fait les essais un par un.
Chaque document a son essai.
:::

## La descente : du besoin au détail

La branche gauche du V va du général au particulier, en quatre documents :

- **les besoins du client** : ce qu'il veut pouvoir faire ;
- **les exigences** : ces besoins traduits en valeurs mesurables, réunies dans le **dossier de spécification** ;
- **l'architecture** : les sous-ensembles de la machine, et la façon dont ils se raccordent ;
- **la conception détaillée** : les plans de pièces et les programmes.

À chaque niveau, on se demande : *que faut-il pour satisfaire le niveau au-dessus ?*

Une exigence du haut que l'on ne retrouve pas en bas sera oubliée. Un détail du bas qui ne sert aucune exigence coûte de l'argent pour rien.

::: facile
On part du besoin du client.
On le transforme en nombres à respecter.
On découpe la machine en morceaux.
On dessine chaque morceau.
C'est la **descente** du V.
:::

## La remontée : prouver, du détail au besoin

La branche droite fait les essais dans l'ordre inverse, du plus petit morceau à la machine entière :

- **les essais unitaires** : un sous-ensemble seul, comparé à ses plans ;
- **les essais d'intégration** : les sous-ensembles assemblés, comparés à l'architecture ;
- **la recette en usine** (FAT, de l'anglais *factory acceptance test*) : la machine complète, chez le fournisseur, comparée au dossier de spécification ;
- **la recette sur site** (SAT, *site acceptance test*) : la machine installée chez le client, comparée à ses besoins.

Chaque essai se termine par un **procès-verbal** (PV) : un compte rendu signé, avec la valeur mesurée. Si un essai échoue, on répare la pièce, et on relit aussi le document d'en face : l'erreur vient peut-être de lui.

```mermaid
flowchart TB
    B["Besoins du client"] --> E["Exigences<br/>dossier de spécification"]
    E --> A["Architecture<br/>du système"]
    A --> D["Conception détaillée<br/>des sous-ensembles"]
    D --> F["Réalisation"]
    F --> U["Essais unitaires<br/>vérifient la conception"]
    U --> I["Essais d'intégration<br/>vérifient l'architecture"]
    I --> Q["FAT<br/>vérifie la spécification"]
    Q --> S["SAT<br/>valide les besoins"]
```

![Le cycle en V : à gauche la descente des besoins du client vers la conception détaillée, à droite la remontée des essais unitaires vers l'acceptation (SAT), avec quatre flèches vertes en miroir qui relient chaque document à son essai](img/cycle-en-v-schema.svg)

**Sur le schéma.**

- **Flèches bleues.** La descente : chaque document détaille celui du dessus.
- **Flèches orange.** La remontée : chaque essai porte sur un ensemble plus grand que le précédent.
- **Flèches vertes.** Le miroir : elles relient un document à l'essai qui le prouve.
- **Interprétation.** Plus un document est en haut, plus son essai arrive tard. Une erreur dans les besoins se voit donc à la toute fin, quand elle coûte le plus cher.

::: facile
On teste d'abord les petits morceaux.
On teste ensuite les morceaux assemblés.
Puis on teste la machine entière chez le fabricant.
C'est la recette en usine (FAT).
Enfin, on la teste chez le client.
C'est la recette sur site (SAT).
Chaque essai donne un papier signé, le procès-verbal (PV).
:::

## Vérifier ou valider

Les deux mots se ressemblent, mais ils ne posent pas la même question. Le guide d'ingénierie système de la NASA les distingue ainsi :

| | Question | On compare la machine à… | Exemple |
|---|---|---|---|
| **Vérifier** | l'a-t-on bien construite ? | un document : plan, architecture, spécification | la cadence mesurée atteint les 60 sachets par minute écrits |
| **Valider** | a-t-on construit la bonne machine ? | l'usage réel du client | l'opérateur emballe sa production du lundi sans s'arrêter |

Dans le V, les trois premiers essais **vérifient** et le dernier **valide**. Une machine peut être vérifiée et ne pas être validée : elle respecte tout ce qui est écrit, mais le document avait oublié un besoin.

> **À retenir** : le cycle en V n'est pas un planning, c'est une suite de preuves.
>
> Chaque document de la descente a son essai dans la remontée.

::: facile
**Vérifier**, c'est comparer la machine au document.
**Valider**, c'est comparer la machine au besoin du client.
On peut avoir bien suivi un mauvais document.
La machine est alors vérifiée, mais pas validée.
:::

## Quand le V aide, quand il gêne

| Situation | Le cycle en V… | Quoi faire |
|---|---|---|
| Machine, véhicule, appareil de sécurité : il faut des preuves | **aide** : chaque exigence a son essai | l'appliquer en entier |
| Technique connue, besoin stable | **aide** : on peut tout écrire avant de construire | figer les exigences tôt |
| Une partie de la machine n'a jamais été essayée | **gêne** : on découvre à la fin que le principe ne marche pas | essayer cette partie avant de figer (exercice 6) |
| Logiciel dont le besoin change chaque mois | **gêne** : les documents sont faux avant d'être finis | livrer par petits morceaux avec [Scrum](../fil-2-agilite/scrum.md) |
| Machine connue avec un logiciel nouveau | **aide** pour la machine seulement | une [approche hybride](../fil-4-pilotage/hybrides.md) |

Revenir en arrière n'est pas interdit. Le V demande seulement que le retour soit écrit, chiffré et accepté.

::: facile
Le V marche bien quand on sait déjà comment construire.
Il marche bien quand la sécurité compte.
Il marche mal quand l'idée est toute nouvelle.
Dans ce cas, on fait d'abord un petit essai.
:::

# Les règles et les indicateurs

## Règle 1 : une exigence se teste, sinon c'est un souhait

Cette règle évite le litige de réception. « La machine doit être rapide » ne peut être ni prouvé ni contredit : le client et le fournisseur auront chacun leur avis, au moment où il faut payer.

On réécrit donc chaque besoin en une phrase qui contient quatre éléments :

- **un verbe** qui oblige : « la machine emballe », « l'arrêt coupe » ;
- **une valeur** avec son unité et son sens : au moins 60 sachets par minute ;
- **une condition** de mesure : sur des sachets de 500 g ;
- **un numéro** : EX-014, pour « exigence 14 », que l'on cite ensuite partout.

![Panorama en deux panneaux : à gauche la demande floue du client avec trois questions ouvertes, à droite les exigences numérotées EX-014, EX-015 et EX-016 du dossier de spécification, chacune reliée à son essai](img/cycle-en-v-exigences.svg)

**Sur le schéma.**

- **À gauche.** Les mots du client, et la question que chacun laisse ouverte.
- **À droite.** « Rapide » devient « cadence ≥ 60 sachets/min », avec un essai : FAT-07, le septième essai de la recette en usine.
- **Interprétation.** Une exigence sans essai possible est un souhait. Un essai sans exigence coûte du temps sans rien prouver.

## Règle 2 : on ne monte d'un niveau que si celui du dessous est prouvé

Cette règle évite les pannes cachées. Supposons que l'on assemble des sous-ensembles jamais essayés seuls, puis que la machine s'arrête à la FAT. La cause peut être partout, et la recherche prend des semaines.

On ne passe donc au niveau suivant qu'avec les PV du niveau précédent. Si un écart est acceptable, le client l'accepte par écrit : c'est une **dérogation**.

![Quatre lignes en miroir : besoins du client et SAT (valide), dossier de spécification et FAT, architecture et essais d'intégration, conception détaillée et essais unitaires (vérifie pour les trois)](img/cycle-en-v-miroir.svg)

**Sur le schéma.**

- **Lecture.** Chaque ligne est une paire : un document à gauche, son essai à droite.
- **Ordre.** On descend la colonne de gauche, puis on remonte celle de droite.
- **Interprétation.** S'il manque une case à droite, le document en face n'est prouvé par rien.

## Règle 3 : la spécification et le plan d'essais s'écrivent ensemble

Cette règle évite les essais inventés après coup, qui confirment ce que l'on a déjà fabriqué. Le **plan de vérification** décrit les essais, leurs moyens et leurs critères. Il s'écrit en même temps que la spécification.

Au moment de la relecture, la personne chargée des essais demande pour chaque exigence : « comment vais-je la mesurer ? » Une exigence sans réponse est réécrite tout de suite.

Les deux documents sont ensuite figés à la même date : c'est le **jalon de gel**. Après lui, tout changement passe par une demande écrite, avec son coût, son délai et les essais à refaire.

![Le dossier de spécification et le plan de vérification en vis-à-vis, reliés par un jalon de gel en losange, avec en dessous la matrice de traçabilité qui relie chaque exigence à ses essais](img/cycle-en-v-spec-essais.svg)

**Sur le schéma.**

- **En haut.** Les deux documents, figés ensemble au losange violet.
- **En bas.** La **matrice de traçabilité** : un tableau avec une ligne par exigence et la liste de ses essais. UNI, INT et FAT sont les essais unitaires, d'intégration et de recette en usine.
- **Interprétation.** Une ligne vide montre un oubli, au moment où il ne coûte encore presque rien.

## Indicateur 1 : la couverture

La **couverture** dit si le plan d'essais est complet. Notons $N$ le nombre d'exigences et $N_c$ le nombre de celles qui ont au moins un essai prévu :

$$C = \frac{N_c}{N}$$

**Ce que cela représente.**

- **Données.** Par exemple, 50 exigences, dont 45 ont un essai.
- **Résultat.** $C = 45/50 = 0{,}9$, soit 90 %. C'est une proportion, sans unité.
- **Interprétation.** Cinq exigences ne seront jamais prouvées si l'on ne fait rien. On vise 100 % au jalon de gel, et on regarde d'abord les exigences de sécurité.

La couverture parle d'essais **prévus**. Elle ne dit pas s'ils sont faits, ni s'ils sont réussis.

## Indicateurs 2 et 3 : l'écart et le ratio d'avancement

Pendant les essais, on compte les exigences **closes**, celles dont le PV est signé. On compare deux cumuls à la fin de la semaine $t$ : $P_t$, le nombre prévu par le plan, et $R_t$, le nombre réel. L'**écart** est une différence :

$$e_t = P_t - R_t$$

Le **ratio d'avancement** est un quotient :

$$r_t = \frac{R_t}{P_t}$$

**Ce que cela représente.**

- **Données.** À la fin de la semaine 2, le plan prévoit 20 exigences closes, et 16 le sont.
- **Résultat.** $e_2 = 20 - 16 = 4$ exigences et $r_2 = 16/20 = 0{,}8$.
- **Interprétation.** L'écart dit combien d'exigences il faut rattraper. Le ratio dit à quelle vitesse on avance par rapport au plan : 80 %.

Le ratio sert aussi à prévoir. Si le plan est régulier et que la cadence ne change pas, une campagne prévue en $T$ semaines se terminera en :

$$D = \frac{T}{r}$$

Avec un ratio de 0,8, une campagne de 12 semaines en prendra $12/0{,}8 = 15$. L'exercice 4 démontre cette formule.

Dès que le ratio passe sous 1, on cherche la cause et on choisit : ajouter des moyens, ou prévenir le client de la nouvelle date.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| Exigence | besoin traduit en valeur mesurable et numéroté | EX-014 : au moins 60 sachets par minute |
| Dossier de spécification | document qui réunit les exigences | 240 exigences pour la machine d'ensachage |
| Plan de vérification | document qui décrit les essais et leurs critères | 168 essais |
| Matrice de traçabilité | tableau qui relie chaque exigence à ses essais | EX-016 → INT-03 |
| PV | procès-verbal, compte rendu signé d'un essai | PV FAT-07 : 61,4 sachets par minute |
| FAT | recette en usine, chez le fournisseur | machine complète, 12 semaines |
| SAT | recette sur site, chez le client | 2 semaines de production |
| Jalon de gel | date où les deux documents sont figés | troisième mois du projet, noté M3 |
| Dérogation | écart accepté par écrit | tolérance élargie, signée du client |
| $C$ | couverture, sans unité | $240/240 = 1$ |
| $P_t$, $R_t$ | exigences closes, prévues et réelles, en fin de semaine $t$ | 104 et 92 en semaine 6 |
| $e_t$, $r_t$ | écart (en exigences) et ratio (sans unité) | 12 et 0,88 en semaine 6 |
| $T$, $D$ | durée prévue et durée estimée, en semaines | exercice 4 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cycle de vie<br/>phases et jalons"] --> V["Cycle en V<br/>une preuve par document"]
    V --> W["Waterfall et chemin critique<br/>mettre les tâches en ordre"]
    V --> P["PRINCE2<br/>autoriser chaque étape"]
    V --> SG["Stage-Gate<br/>décider à chaque porte"]
    V --> H["Approches hybrides<br/>V pour une partie"]
```

Le [cycle de vie](cycle-de-vie.md) donne les phases et les jalons. Le V ajoute la preuve : on franchit un jalon avec des PV, pas avec des promesses. Les maillons suivants s'en servent :

- **[Waterfall et chemin critique](waterfall-chemin-critique.md).** Les essais deviennent des tâches du planning, avec leurs durées.
- **[PRINCE2](prince2.md).** Le comité autorise l'étape suivante en s'appuyant sur les PV.
- **[Stage-Gate](stage-gate.md).** Chaque porte demande un niveau de preuve avant d'investir davantage.

# Exemple travaillé

Un constructeur de machines, entreprise inventée, doit livrer une machine d'ensachage à une usine agroalimentaire. Le contrat prévoit 900 k€, une livraison au mois M14 et une pénalité de 8 k€ par semaine de retard.

![Le terrain du projet : à gauche l'atelier du fournisseur avec la machine complète et le banc FAT, à droite le site du client avec la ligne de conditionnement et les essais SAT](img/cycle-en-v-machine.svg)

**Étape 1, écrire les exigences.** Le cahier des charges du client contient 22 pages de souhaits. Le bureau d'études les traduit en exigences numérotées : 62 viennent du client, 28 de la réglementation des machines et 150 du fournisseur lui-même (fabrication, entretien).

$$N = 62 + 28 + 150 = 240$$

Le client signe le dossier au mois M2.

**Étape 2, descendre jusqu'aux plans.** L'architecture retient six sous-ensembles : préhension, convoyeur, tête d'ensachage, table de sortie, automate et pupitre. Chaque exigence de la machine est répartie entre eux.

**Étape 3, préparer les preuves.** Le plan de vérification prévoit 168 essais. Un essai peut prouver plusieurs exigences, et chacune des 240 en a au moins un :

$$C = \frac{240}{240} = 1$$

La couverture est de 100 % : les deux documents sont figés au mois M3.

**Étape 4, remonter.** Les essais unitaires closent 32 exigences, les essais d'intégration 48 et la FAT 160 :

$$32 + 48 + 160 = 240$$

Le client accepte deux dérogations écrites, sur une tolérance d'usinage et sur la peinture.

**Étape 5, suivre la FAT.** Le plan prévoit 160 exigences closes en 12 semaines. Voici les cumuls relevés :

| Semaine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plan $P_t$ | 8 | 20 | 36 | 56 | 80 | 104 | 124 | 140 | 150 | 156 | 160 | 160 |
| Réel $R_t$ | 6 | 16 | 30 | 48 | 70 | 92 | 118 | 138 | 150 | 157 | 160 | 160 |

À la fin de la semaine 6, l'écart est le plus grand :

$$e_6 = 104 - 92 = 12$$

Le ratio vaut alors :

$$r_6 = \frac{92}{104} \approx 0{,}88$$

Le chef de projet ouvre un second poste d'essais la nuit. Ce programme calcule l'écart et le ratio de chaque semaine. Remplacez les deux listes par celles d'une autre campagne :

```python run
plan = [8, 20, 36, 56, 80, 104, 124, 140, 150, 156, 160, 160]
real = [6, 16, 30, 48, 70, 92, 118, 138, 150, 157, 160, 160]

for week in range(len(plan)):
    gap = plan[week] - real[week]
    ratio = f"{real[week] / plan[week]:.2f}".replace(".", ",")
    print(f"semaine {week + 1} : écart {gap}, ratio {ratio}")
```

![Graphe exact de la campagne FAT : cumul du plan contre celui du réalisé sur 12 semaines, écart maximal de 12 exigences en S6 marqué par un crochet et une flèche d'appel](img/cycle-en-v-campagne.svg)

**Sur le graphe.**

- **Semaine 6.** L'écart de 12 exigences représente $12/160 = 7{,}5$ % de la campagne.
- **Semaine 7.** Avec le second poste, on clôt $118 - 92 = 26$ exigences, contre $124 - 104 = 20$ prévues.
- **Semaine 10.** Le réel (157) dépasse le plan (156).
- **Interprétation.** La campagne finit à l'heure parce que l'on a agi à la moitié, quand il restait du temps pour rattraper.

# Pièges classiques

> **Piège classique** : écrire une exigence que personne ne peut mesurer.
>
> **Copie fautive.** « EX-031 : la machine doit être fiable. »
>
> **Diagnostic.** Aucun essai ne peut la clore. Si 38 exigences sur 240 sont écrites ainsi, $38/240 \approx 16$ % du dossier se discutera à la réception.
>
> **Correction.** « Sur 40 h de production, la machine s'arrête au plus deux fois. » On a une valeur, une condition et un essai.

> **Piège n°2** : dessiner le V après coup.
>
> **Copie fautive.** Les plans partent à l'atelier en mars, la spécification est signée en mai.
>
> **Diagnostic.** On écrit alors les essais que la machine réussit déjà. Ils ne prouvent plus rien sur le besoin.
>
> **Correction.** On compare les dates de signature : la spécification et le plan de vérification passent avant le premier plan de pièce.

> **Piège n°3** : interdire tout retour en arrière.
>
> **Copie fautive.** « L'exigence est figée, on ne la rouvre pas », alors que les essais d'intégration montrent qu'elle est impossible à tenir.
>
> **Diagnostic.** L'erreur continue vers la FAT, où la corriger demande de démonter la machine.
>
> **Correction.** On écrit une demande de modification avec son coût, son délai et les essais à refaire, puis le client décide.

> **Piège n°4** : lire une couverture de 100 % comme une machine prouvée.
>
> **Copie fautive.** « La couverture est de 100 %, donc la machine est conforme. »
>
> **Diagnostic.** La couverture compte les essais prévus. Au premier jour de la FAT, elle vaut 100 % et aucun PV de la FAT n'est signé.
>
> **Correction.** On donne les deux nombres : la couverture pour le plan, les exigences closes pour les preuves.

> **Piège n°5** : confondre vérifier et valider.
>
> **Copie fautive.** « Tous les essais de la FAT sont réussis : la SAT est inutile. »
>
> **Diagnostic.** La FAT compare la machine au dossier. Si le dossier oublie la poussière de l'usine, la FAT ne peut pas le voir.
>
> **Correction.** On garde une SAT avec les vrais produits, les vrais opérateurs et le vrai atelier.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Répartir les exigences sur les niveaux du V

**Difficulté : 1/5**

Le dossier de la machine d'ensachage compte 240 exigences : 62 du client, 28 de la réglementation et 150 du fournisseur. Elles sont prouvées à trois niveaux : 32 aux essais unitaires, 48 aux essais d'intégration et 160 à la FAT.

1. Vérifier que les deux répartitions donnent bien le même total.
2. Calculer la part de chaque niveau d'essai, en pourcentage.
3. Quel document de la descente les essais d'intégration vérifient-ils ?
4. Quelle part des exigences est prouvée avant la FAT, en pourcentage ?

**Solution**

1. $62 + 28 + 150 = 240$ et $32 + 48 + 160 = 240$ : les deux comptes sont justes.

2. Une part est un effectif divisé par le total : $32/240 \approx 13{,}3$ % pour les essais unitaires, $48/240 = 20$ % pour l'intégration et $160/240 \approx 66{,}7$ % pour la FAT.

3. Ils vérifient l'architecture : on assemble les sous-ensembles et on contrôle qu'ils fonctionnent ensemble.

4. $32 + 48 = 80$ exigences, soit $80/240 \approx 33{,}3$ %.

![Exercice 1, barre empilée exacte des 240 exigences par niveau d'essai : unitaires 32 (13,3 %) en bleu, intégration 48 (20 %) en violet, FAT 160 (66,7 %) en orange ; au-dessus, la même barre par origine : client 62, réglementaires 28, internes 150](img/cycle-en-v-repartition.svg)

**Sur le graphe.**

- **Barre du haut.** Les trois origines remplissent les 240 exigences.
- **Barre du bas.** Les trois niveaux d'essai remplissent la même longueur : aucune exigence n'est oubliée.
- **Interprétation.** Un tiers des preuves se fait avant l'arrivée du client. Il ne les voit que par les PV : ils doivent donc être lisibles et signés.

## Exercice 2 — Trouver ce que le plan d'essais oublie

**Difficulté : 2/5**

Le plan de vérification d'une machine de palettisation retient 120 exigences pour la FAT. On a compté celles qui ont un essai prévu :

| Domaine | Exigences | Avec un essai prévu |
|---|---|---|
| Mécanique | 60 | 54 |
| Automatisme | 40 | 34 |
| Sécurité | 20 | 8 |

1. Calculer la couverture globale, en pourcentage.
2. Calculer la couverture de chaque domaine, en pourcentage.
3. Quel domaine traiter en premier avant le jalon de gel ? Justifier par un nombre et par une conséquence.

**Solution**

1. $N_c = 54 + 34 + 8 = 96$ exigences couvertes sur $N = 120$ :

$$C = \frac{96}{120} = 0{,}8$$

   La couverture globale est de 80 %.

2. Mécanique : $54/60 = 90$ %. Automatisme : $34/40 = 85$ %. Sécurité : $8/20 = 40$ %.

3. La sécurité : $20 - 8 = 12$ exigences n'ont aucun essai prévu. Si un arrêt d'urgence n'est pas prouvé, la machine ne peut pas être mise en service.

![Graphe exact de l'exercice 2 : pour chaque domaine, exigences couvertes en bleu et sans essai en orange, avec l'alerte sécurité à 40 % de couverture](img/cycle-en-v-ex1-couverture.svg)

**Sur le graphe.**

- **Barres bleues.** Les exigences couvertes : 54, 34 et 8.
- **Barres orange.** Celles qui n'ont pas d'essai : 6, 6 et 12.
- **Interprétation.** La moyenne de 80 % cachait le plus petit domaine, qui est aussi le plus grave. On regarde toujours la couverture domaine par domaine.

## Exercice 3 — Lire une campagne à la semaine 4

**Difficulté : 3/5**

Une campagne d'essais doit clore 120 exigences en 8 semaines. Voici les cumuls en fin de semaine :

| Semaine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Plan | 10 | 25 | 45 | 70 | 90 | 108 | 118 | 120 |
| Réel | 8 | 20 | 36 | 58 | | | | |

1. Calculer l'écart à la fin de la semaine 4, en exigences.
2. Calculer le ratio d'avancement à la même date.
3. Combien d'exigences faudrait-il clore pendant la semaine 5 pour revenir sur le plan ?
4. Est-ce réaliste sans moyen supplémentaire ? Justifier par une comparaison avec les semaines passées.

**Solution**

1. $e_4 = 70 - 58 = 12$ exigences, soit $12/120 = 10$ % du total.

2. Le ratio compare les mêmes cumuls :

$$r_4 = \frac{58}{70} \approx 0{,}83$$

3. Le plan prévoit 90 exigences closes à la fin de la semaine 5. Il en faudrait $90 - 58 = 32$ pendant cette semaine.

4. Non. Les semaines passées ont clos 8, puis $20 - 8 = 12$, puis $36 - 20 = 16$, puis $58 - 36 = 22$ exigences. Passer à 32 demande 45 % de plus que la meilleure semaine.

   Il faut donc ajouter un poste d'essais, ou annoncer une nouvelle date.

![Graphe exact de l'exercice 3 : plan cumulé sur 8 semaines en bleu, réalisé sur 4 semaines en orange, écart de 12 exigences en S4 marqué par un crochet](img/cycle-en-v-ex2-plan-realise.svg)

**Sur le graphe.**

- **Crochet.** L'écart de la semaine 4 : 12 exigences.
- **Deux courbes.** L'écart grandit chaque semaine : 2, 5, 9, puis 12.
- **Interprétation.** La cadence augmente, mais moins vite que le plan. Attendre ne suffira pas.

## Exercice 4 — Un poste de nuit contre les pénalités

**Difficulté : 3/5**

Une FAT doit clore 200 exigences en 10 semaines, au rythme régulier de 20 par semaine. Chaque semaine de retard entamée coûte 8 k€. À la fin de la semaine 4, 60 exigences sont closes, soit 15 par semaine.

On peut ouvrir un poste de nuit dès la semaine 5. Il clôt 6 exigences de plus par semaine et coûte 3 k€ par semaine entamée.

1. Calculer le ratio d'avancement à la fin de la semaine 4.
2. Sans poste de nuit, en combien de semaines la campagne finira-t-elle ? En déduire le montant des pénalités.
3. Avec le poste de nuit, en combien de semaines finira-t-elle ?
4. Calculer le coût total avec le poste de nuit, pénalités comprises, et choisir.

**Solution**

1. Le plan prévoyait $4 \times 20 = 80$ exigences : $r_4 = 60/80 = 0{,}75$.

2. $200/15 \approx 13{,}33$ semaines. Le retard est de 3,33 semaines, donc 4 semaines entamées : $4 \times 8 = 32$ k€.

   La formule du cours donne la même durée : $10/0{,}75 \approx 13{,}33$.

3. Il reste $200 - 60 = 140$ exigences, à $15 + 6 = 21$ par semaine : $140/21 \approx 6{,}67$ semaines. La campagne finit à $4 + 6{,}67 = 10{,}67$ semaines.

4. Le poste de nuit dure 7 semaines entamées : $7 \times 3 = 21$ k€. Il reste une semaine de retard entamée : 8 k€. Le total vaut $21 + 8 = 29$ k€.

   On ouvre le poste de nuit : il coûte 3 k€ de moins et livre 2,67 semaines plus tôt.

::: demonstration La durée estimée d'une campagne

**Données.** Une campagne de $N$ exigences, prévue en $T$ semaines à cadence régulière. On a travaillé $t$ semaines à la cadence réelle constante $v$, avec $v$ et $t$ non nuls.

**On cherche.** La durée réelle $D$ de la campagne, en fonction de $T$ et du ratio $r$.

**Raisonnement.** Démonstration directe. On écrit le ratio avec les cadences, puis on remplace.

**Étape 1, écrire les deux cumuls.** Le plan clôt $N/T$ exigences par semaine, donc $P_t = t \times N/T$. Le réel vaut $R_t = t \times v$.

**Étape 2, calculer.** On cherche d'abord la cadence, puis la durée :

:::: calcul La durée en fonction du ratio

- [2] Le ratio est le réel divisé par le plan :

  $$r = \frac{t \times v}{t \times N/T}$$

- [4] On simplifie par $t$ :

  $$r = \frac{v}{N/T}$$

- [3] On multiplie les deux membres par $N/T$ pour isoler la cadence :

  $$v = r \times \frac{N}{T}$$

- [3] Clore $N$ exigences à la cadence $v$ demande $D = N/v$ semaines. On remplace $v$ :

  $$D = \frac{N}{r \times N/T}$$

- [4] On simplifie par $N$ :

  $$D = \frac{1}{r/T}$$

- [1] Résultat :

  $$D = \frac{T}{r}$$

::::

**Conclusion.** La durée estimée est la durée prévue divisée par le ratio. Ici, $10/0{,}75 \approx 13{,}33$ semaines. La formule ne vaut que si le plan est régulier et si la cadence ne change plus.

:::

Ce programme permet d'essayer un autre renfort :

```python run
import math

TOTAL, PLANNED = 200, 10       # exigences, semaines
DONE, WEEK = 60, 4             # situation en fin de semaine 4
EXTRA, NIGHT_COST = 6, 3       # exigences et k€ par semaine de nuit
PENALTY = 8                    # k€ par semaine entamée


def fr(value):
    return f"{value:.2f}".replace(".", ",")


rate = DONE / WEEK
end_alone = TOTAL / rate
end_night = WEEK + (TOTAL - DONE) / (rate + EXTRA)
cost_alone = math.ceil(end_alone - PLANNED) * PENALTY
night = math.ceil(end_night - WEEK) * NIGHT_COST
cost_night = night + math.ceil(end_night - PLANNED) * PENALTY
print(f"sans renfort : {fr(end_alone)} semaines, {cost_alone} k€")
print(f"avec renfort : {fr(end_night)} semaines, {cost_night} k€")
```

![Exercice 4, graphe exact du réalisé cumulé en exigences en fonction de la semaine, de S0 à S14 : plan en tirets gris, 20 par semaine jusqu'à 200 en S10 ; réalisé bleu, 60 en S4 ; prolongement à 15 par semaine en tirets orange jusqu'à 200 en S13,33 ; poste de nuit violet à 21 par semaine jusqu'à 200 en S10,67 ; ligne rouge verticale à S10, date contractuelle](img/cycle-en-v-poste-nuit.svg)

**Sur le graphe.**

- **Tirets gris.** Le plan atteint 200 exigences à la semaine 10.
- **Tirets orange.** À 15 par semaine, on n'y arrive qu'à 13,33 semaines.
- **Droite violette.** Le poste de nuit ramène la fin à 10,67 semaines.
- **Interprétation.** Plus on ouvre tôt, plus la droite violette part de bas et plus elle a de temps pour rejoindre le plan. À la semaine 9, il serait trop tard.

## Exercice 5 — Dimensionner le banc d'essai de la FAT

**Difficulté : 4/5**

La FAT de la machine d'ensachage doit prouver 160 exigences en 12 semaines. Chacune occupe le banc 3 h en moyenne, PV compris. Le banc est disponible 35 h par semaine en journée.

Un poste de nuit ajoute 25 h de banc par semaine, à 70 € de l'heure. Chaque semaine de retard entamée coûte 8 000 €.

1. Calculer la charge de la campagne, en heures de banc.
2. Combien de semaines dure-t-elle en journée seulement ? Quelle pénalité paie-t-on ?
3. Combien de semaines de nuit faut-il au minimum pour finir en 12 semaines ?
4. Comparer le coût de ces nuits à la pénalité, en euros.
5. Au plus tard, le poste de nuit ouvre à la semaine 10. Donner une raison de l'ouvrir avant.

**Solution**

1. $160 \times 3 = 480$ h.

2. $480/35 \approx 13{,}71$ semaines. Le retard est de 1,71 semaine, donc 2 semaines entamées : $2 \times 8\,000 = 16\,000$ €.

3. En 12 semaines, la journée offre $35 \times 12 = 420$ h. Il manque $480 - 420 = 60$ h, soit $60/25 = 2{,}4$ semaines de nuit. On arrondit au-dessus : 3 semaines.

4. $3 \times 25 \times 70 = 5\,250$ €, contre 16 000 € : le poste de nuit coûte environ trois fois moins cher.

5. À la semaine 10, il ne reste presque pas de temps pour refaire un essai raté : les trois nuits apportent 75 h, pour 60 h nécessaires. La marge n'est que de 15 h, soit cinq exigences à reprendre.

![Exercice 5, graphe exact des heures de banc cumulées en fonction de la semaine, de S0 à S14 : charge de 480 h en tirets rouges ; jour seul en bleu, 35 h par semaine, qui atteint 480 h en S13,71 ; avec trois semaines de nuit de S10 à S12, en violet, pente de 60 h par semaine, 480 h atteintes en S11,75, avant S12 ; ligne verte à S12, date contractuelle](img/cycle-en-v-banc-fat.svg)

**Sur le graphe.**

- **Droite bleue.** En journée seulement, les 480 h sont atteintes à 13,71 semaines.
- **Droite violette.** À partir de la fin de la semaine 9, la pente passe de 35 à $35 + 25 = 60$ h par semaine. On finit à 11,75 semaines.
- **Interprétation.** Le calcul donne la date limite, pas la bonne date. On ouvre le poste de nuit dès que le ratio d'avancement reste sous 1.

## Exercice 6 — Figer tout de suite, ou essayer d'abord ?

**Difficulté : 4/5**

Votre bureau d'études conçoit une machine d'assemblage. Le système qui saisit les pièces n'a jamais été essayé : vous estimez à 0,4 la probabilité qu'il ne fonctionne pas. Le budget est de 900 k€ et la livraison est prévue au mois M14. Deux options sont possibles.

![Situation de décision de l'exercice 6 : option A, V complet avec exigences gelées à M0 et risque de refonte à la FAT ; option B, prototype de préhension avant le gel, puis V par sous-ensembles](img/cycle-en-v-ex3-decision.svg)

- **Option A, figer tout de suite.** Si la saisie ne marche pas, on le découvre à la FAT : 270 k€ et 5 mois de plus.
- **Option B, essayer d'abord.** Un prototype de la saisie coûte 60 k€ et tient dans le délai. S'il échoue, on change de principe avant de construire : 40 k€ et 2 mois de plus.

1. Calculer le surcoût espéré de chaque option, en k€.
2. Calculer le retard espéré de chaque option, en mois.
3. Pour quelle probabilité d'échec les deux surcoûts espérés sont-ils égaux ?
4. Quelle option proposer, et quelles exigences figer dès le départ dans tous les cas ?

**Solution**

1. Le [coût espéré](cycle-de-vie.md#regle-5-comparer-des-options-avec-leur-cout-espere) est le coût certain plus la probabilité multipliée par le coût de l'échec :

$$E_A = 0{,}4 \times 270 = 108 \text{ k€}$$

   L'option B paie toujours le prototype :

$$E_B = 60 + 0{,}4 \times 40 = 76 \text{ k€}$$

2. $0{,}4 \times 5 = 2$ mois pour A et $0{,}4 \times 2 = 0{,}8$ mois pour B.

3. On cherche $p$ tel que $270\,p = 60 + 40\,p$. On retire $40\,p$ des deux côtés : $230\,p = 60$, donc $p = 60/230 \approx 0{,}26$.

4. **L'option B.** Elle coûte 32 k€ de moins en moyenne, et son pire cas est de 100 k€ au lieu de 270. Les exigences de sécurité sont figées dès le départ, et les autres sous-ensembles suivent un V complet.

Changez la probabilité pour voir quand l'option A redevient intéressante :

```python run
P = 0.4                        # essayez 0,15
cost_a = P * 270
cost_b = 60 + P * 40
print(f"A : {cost_a:.1f} k€ et {P * 5:.1f} mois".replace(".", ","))
print(f"B : {cost_b:.1f} k€ et {P * 2:.1f} mois".replace(".", ","))
print(f"égalité pour p = {60 / (270 - 40):.2f}".replace(".", ","))
```

![Graphe exact de la correction : surcoût espéré de 108 k€ pour l'option A contre 76 k€ pour la B, retard espéré de 2,0 mois contre 0,8 mois](img/cycle-en-v-ex3-couts.svg)

**Sur le graphe.**

- **À gauche.** Le surcoût espéré : 108 k€ pour A, 76 k€ pour B.
- **À droite.** Le retard espéré : 2 mois pour A, 0,8 mois pour B.
- **Interprétation.** Si l'équipe avait déjà monté ce système dix fois, la probabilité serait proche de zéro et le prototype serait une dépense inutile. C'est l'incertitude qui justifie l'essai.

## Exercice 7 — Signer ou non deux PV à la FAT (exercice pivot : preuve statistique)

**Difficulté : 5/5**

À la FAT de la machine d'ensachage, le client doit signer deux PV :

- **EX-014, cadence d'au moins 60 sachets par minute.** On a mesuré 36 périodes d'une minute : la moyenne est $\bar{x} = 61{,}4$ et l'écart type $s = 1{,}8$ sachet par minute.
- **EX-021, au plus 1 % de sachets rebutés.** Sur 1 200 sachets, 9 sont rebutés.

Un essai ne montre qu'un échantillon. Le client signe donc seulement si l'**intervalle de confiance à 95 %** est tout entier du bon côté du seuil.

1. Calculer l'intervalle de confiance de la cadence. Le client signe-t-il EX-014 ?
2. Calculer l'intervalle de confiance du taux de rebut. Le client signe-t-il EX-021 ?
3. Si le taux mesuré reste à 0,75 %, combien de sachets faut-il essayer pour prouver EX-021 ?
4. Combien de minutes d'essai faut-il ajouter, à 60 sachets par minute ?

![Exercice 7 : la machine d'ensachage sur le banc FAT et les deux PV à signer : EX-014, cadence ≥ 60 sachets/min, 36 lots d'une minute, moyenne 61,4, écart type 1,8 ; EX-021, rebut ≤ 1 %, 9 rebuts sur 1 200 sachets](img/cycle-en-v-pv-fat.svg)

**Rappel.** [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : avec $n$ mesures, $n$ assez grand, les intervalles de confiance à 95 % sont les suivants. Pour une moyenne :

$$\bar{x} \pm 1{,}96 \times \frac{s}{\sqrt{n}}$$

Pour une fréquence $f$ :

$$f \pm 1{,}96 \times \sqrt{\frac{f(1-f)}{n}}$$

**Solution**

1. **EX-014.** La demi-largeur vaut $1{,}96 \times 1{,}8/\sqrt{36} = 1{,}96 \times 0{,}3 \approx 0{,}59$. L'intervalle va de 60,81 à 61,99 sachets par minute. Il est tout entier au-dessus de 60 : le client signe.

2. **EX-021.** La fréquence mesurée vaut $f = 9/1\,200 = 0{,}0075$, soit 0,75 %. La demi-largeur vaut :

$$1{,}96 \times \sqrt{\frac{0{,}0075 \times 0{,}9925}{1\,200}} \approx 0{,}0049$$

   L'intervalle va de 0,26 % à 1,24 %. Il dépasse 1 % : le client ne signe pas encore.

3. **Essai plus long.** La demi-largeur doit descendre à $1 - 0{,}75 = 0{,}25$ %. La démonstration donne l'effectif nécessaire : 4 576 sachets.

4. **Durée.** Il manque $4\,576 - 1\,200 = 3\,376$ sachets, soit $3\,376/60 \approx 56$ minutes.

**Décision.** On signe EX-014. Pour EX-021, on ne refuse pas la machine et on ne signe pas non plus : on prolonge l'essai d'une heure, puis on refait le calcul avec le nouveau taux.

::: demonstration

**Données.** Une fréquence mesurée $f$, un seuil $s_0$ plus grand que $f$, le coefficient $z = 1{,}96$ de l'intervalle à 95 %.

**On cherche.** Le nombre $n$ de mesures à partir duquel l'intervalle est tout entier sous le seuil.

**Raisonnement.** Démonstration directe. On écrit que la borne haute ne dépasse pas le seuil, puis on isole $n$.

:::: calcul Le nombre de mesures nécessaire

- [2] La borne haute ne dépasse pas le seuil :

  $$f + z\sqrt{\frac{f(1-f)}{n}} \leq s_0$$

- [3] On retire $f$ aux deux membres :

  $$z\sqrt{\frac{f(1-f)}{n}} \leq s_0 - f$$

- [3] Les deux membres sont positifs : on les élève au carré sans changer le sens de l'inégalité.

  $$z^2 \times \frac{f(1-f)}{n} \leq (s_0 - f)^2$$

- [4] On multiplie les deux membres par $n$, qui est positif :

  $$z^2 f(1-f) \leq n\,(s_0 - f)^2$$

- [4] On divise les deux membres par $(s_0 - f)^2$, qui est positif :

  $$\frac{z^2 f(1-f)}{(s_0 - f)^2} \leq n$$

- [1] Résultat :

  $$n \geq \frac{z^2 f(1-f)}{(s_0 - f)^2}$$

::::

**Application.** Avec $f = 0{,}0075$ et $s_0 = 0{,}01$ :

$$\frac{1{,}96^2 \times 0{,}0075 \times 0{,}9925}{0{,}0025^2} \approx 4\,575{,}3$$

**Conclusion.** Il faut au moins 4 576 sachets. Plus la fréquence mesurée est proche du seuil, plus l'essai est long : l'écart $s_0 - f$ est au dénominateur, et au carré.

:::

```python run
import math

Z = 1.96
BAGS, REJECTS, LIMIT = 1200, 9, 0.01   # essayez 6 rebuts


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


f = REJECTS / BAGS
half = Z * math.sqrt(f * (1 - f) / BAGS)
needed = math.ceil(Z**2 * f * (1 - f) / (LIMIT - f) ** 2)
print(f"taux mesuré : {fr(100 * f)} %")
print(f"intervalle : {fr(100 * (f - half))} % à {fr(100 * (f + half))} %")
print(f"sachets nécessaires : {needed}")
```

![Exercice 7, graphe exact de la borne haute à 95 % du taux de rebut en % en fonction du nombre de sachets essayés, de 500 à 6 000, pour une fréquence de 0,75 % : courbe bleue décroissante ; 1,24 % à 1 200 sachets (point orange) ; seuil de 1 % en tirets rouges, atteint à 4 576 sachets (point vert) ; fréquence 0,75 % en tirets gris](img/cycle-en-v-borne-rebut.svg)

**Sur le graphe.**

- **Courbe bleue.** La borne haute descend vers 0,75 % quand l'essai s'allonge, de moins en moins vite.
- **Point orange.** À 1 200 sachets, elle vaut 1,24 % : au-dessus du seuil.
- **Point vert.** À 4 576 sachets, elle passe sous 1 %.
- **Interprétation.** Un bon résultat sur un essai court peut être dû au hasard. C'est pourquoi le plan de vérification fixe la durée de chaque essai avant de commencer.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un chef de projet annonce : « La couverture est de 100 %, donc la machine est conforme. » Vrai ou faux ? Justifiez par une phrase.
2. Quel essai du cycle en V vérifie le dossier de spécification ? Dites où il se déroule.
3. Réécrivez « la porte doit se fermer vite » en une exigence que l'on peut tester.
4. Un plan prévoit 50 exigences closes à la fin de la semaine 5, et 40 le sont. Calculez le ratio d'avancement.
5. Avec ce ratio de la question 4, combien de semaines durera une campagne prévue en 16 semaines, si le plan est régulier et que la cadence ne change pas ?

**Solution**

1. **Faux : la couverture compte des essais prévus.** La conformité se prouve avec des essais faits et des PV signés. À revoir : [Indicateur 1](#indicateur-1-la-couverture).
2. **La FAT, chez le fournisseur.** La SAT, chez le client, valide les besoins. À revoir : [La remontée](#la-remontee-prouver-du-detail-au-besoin).
3. **Par exemple : « La porte se ferme en 3 s au plus, sur dix fermetures de suite. »** Il faut une valeur, une unité et une condition de mesure. À revoir : [Règle 1](#regle-1-une-exigence-se-teste-sinon-c-est-un-souhait).
4. **0,8.** $40/50 = 0{,}8$ : on avance à 80 % de la vitesse prévue. À revoir : [Indicateurs 2 et 3](#indicateurs-2-et-3-l-ecart-et-le-ratio-d-avancement).
5. **20 semaines.** $16/0{,}8 = 20$. À revoir : [Indicateurs 2 et 3](#indicateurs-2-et-3-l-ecart-et-le-ratio-d-avancement).

## L'essentiel

- Chaque document de la descente a son essai dans la remontée : plans et essais unitaires, architecture et intégration, spécification et FAT, besoins et SAT.
- Vérifier, c'est comparer à un document. Valider, c'est comparer au besoin réel du client.
- Une exigence contient un verbe, une valeur, une condition et un numéro. Sinon, c'est un souhait.
- La spécification et le plan de vérification s'écrivent et se figent ensemble. Après, tout changement est écrit et chiffré.
- La couverture dit si le plan d'essais est complet :
  - $\boldsymbol{C = \dfrac{N_c}{N}}$
- L'écart et le ratio disent si la campagne tient son rythme :
  - $\boldsymbol{e_t = P_t - R_t}$
  - $\boldsymbol{r_t = \dfrac{R_t}{P_t}}$
- Avec un plan régulier et une cadence constante, le ratio donne la durée estimée :
  - $\boldsymbol{D = \dfrac{T}{r}}$
- Si une partie de la machine est nouvelle, on l'essaie avant de figer.
- Image mentale : le V est une fermeture éclair. Chaque dent de gauche a sa dent à droite, et une dent qui manque ouvre tout.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quel essai prouve quel document | plans : unitaire ; architecture : intégration ; spécification : FAT ; besoins : SAT | La remontée |
| Écrire une exigence | verbe + valeur et unité + condition de mesure + numéro | Règle 1 |
| Vérifier que rien n'est oublié | matrice de traçabilité : aucune ligne sans essai | Règle 3 |
| Savoir quand figer | spécification et plan de vérification relus ensemble, couverture complète | Règle 3 |
| Mesurer la couverture | exigences avec un essai prévu ÷ exigences totales, domaine par domaine | Indicateur 1 |
| Suivre une campagne | écart = prévu − réel ; ratio = réel ÷ prévu, en cumuls | Indicateurs 2 et 3 |
| Prévoir la fin à cadence constante | durée prévue ÷ ratio, ou exigences restantes ÷ cadence | Exercice 4 |
| Comparer un renfort aux pénalités | (semaines de renfort × coût) + (semaines de retard × pénalité), chaque semaine entamée compte | Exercice 4 |
| Dimensionner un banc | charge = exigences × durée d'un essai ; heures qui manquent ÷ heures d'un renfort, arrondi au-dessus | Exercice 5 |
| Choisir entre figer et essayer d'abord | comparer les coûts espérés, puis chercher la probabilité qui les rend égaux | Exercice 6 |
| Signer une exigence mesurée | intervalle de confiance tout entier du bon côté du seuil | Exercice 7 |

# Ressources et liens

## Sources du cours

- [NASA, *Systems Engineering Handbook*, partie « Product Validation » (en anglais)](https://www.nasa.gov/reference/5-4-product-validation) : différence entre vérifier et valider.
- [Commission électrotechnique internationale, norme IEC 62381:2024 (présentation)](https://webstore.iec.ch/en/publication/67572) : essais de recette en usine (FAT) et sur site (SAT) des systèmes d'automatisation.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 : la ressource R2.09 est page 100 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : le cycle en V en ingénierie système (YouTube)](https://www.youtube.com/results?search_query=cycle+en+V+ing%C3%A9nierie+syst%C3%A8me)
- [Vidéos : essais FAT et SAT de machines industrielles (YouTube)](https://www.youtube.com/results?search_query=FAT+SAT+essais+machine+industrielle)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
