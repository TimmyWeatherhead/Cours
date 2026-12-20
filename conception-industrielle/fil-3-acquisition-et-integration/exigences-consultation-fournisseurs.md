---
id: Timmy-IND-ACQ-CCON-001
titre: Consulter les fournisseurs avec des exigences vérifiables
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, acquisition, exigences, consultation, depouillement]
metiers: [Acquisition de moyens industriels, Achats industriels, Chef de projet]
ordre: 2
resume: Deux fournisseurs promettent 104 et 101 pièces par heure, et aucun des deux ne tiendra le besoin. Ce cours apprend à écrire des exigences qu'un fournisseur peut tenir et qu'un essai peut prouver, à dire qui en répond, à fixer un budget et à annoncer la grille avant d'ouvrir les offres. Il montre aussi pourquoi on élimine avant de noter. Le cas suit la fonderie Alucast et sa cabine de ressuage.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN 16271 (expression fonctionnelle du besoin et cahier des charges fonctionnel)** · **Vient de** : [Réceptionner une demande de moyen industriel](reception-demande-moyen.md), [Le cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) · **Sert à** : [analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md), [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 3 « Déterminer le besoin d'un client dans un cas industriel » ; composante essentielle « En traduisant de façon pertinente et exhaustive les caractéristiques attendues en exigences techniques » ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), conduite de projet industriel

**À la fin de ce cours, vous saurez :**

- corriger une grille de notation avant de l'envoyer (exercice 1) ;
- écrire une exigence vérifiable et dire qui en répond (exercices 2 et 3) ;
- dépouiller des offres en deux passes (exercice 4) ;
- ramener deux promesses de cadence au même scénario (exercice 5) ;
- fixer un budget à partir de projets comparables, et éviter qu'une offre écartée change le classement (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration de la règle 5 peut attendre une seconde lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## 104 contre 101 : deux chiffres qui ne disent pas la même chose

La direction d'Alucast a signé la note d'opportunité du [cours précédent](reception-demande-moyen.md) : le poste de ressuage doit être sécurisé. Elle a envoyé un courrier à deux fournisseurs, avec une phrase : « cadence de 100 culasses par heure ».

Les offres reviennent. A promet **104 pièces par heure**, B en promet **101**. On serait tenté de prendre A.

En lisant les petites lignes, on découvre autre chose. A a mesuré pendant 30 minutes, sans changer de modèle de pièce, en comptant aussi les pièces ratées. B compte seulement les bonnes pièces, mais ne compte pas les changements de modèle.

Or Alucast en fait deux par heure. Sur une vraie heure, aucune des deux machines ne fera 100 bonnes pièces.

Le problème n'est pas chez les fournisseurs. Il est dans la phrase envoyée : elle ne disait ni quoi compter, ni pendant combien de temps, ni dans quelles conditions.

::: facile
Une offre répond à la question posée.
Si la question est floue, les réponses ne se comparent pas.
La question doit dire quoi mesurer et comment.
Elle se prépare avant d'écrire aux fournisseurs.
:::

## Du besoin à l'exigence

Un **besoin** dit ce qui doit changer : « que personne ne soit sous la cabine pendant un mouvement ». Une **exigence** est une phrase qu'un fournisseur peut signer et qu'un essai peut prouver. Elle réunit cinq éléments :

| Élément | Question | Exemple d'Alucast |
|---|---|---|
| Obligation | que doit faire le moyen ? | traiter les culasses au ressuage |
| Valeur | combien, dans quel sens ? | au moins 100 bonnes culasses par heure |
| Conditions | sur quelles pièces, avec quels arrêts ? | trois modèles, deux changements par heure compris |
| Preuve | quel essai, combien de temps ? | une heure d'essai sur site, pièces comptées |
| Responsable | qui la tient, qui la vérifie ? | le fournisseur la tient, les méthodes la vérifient |

Le [cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) range ces exigences en trois parties. Ce cours s'occupe de ce qui se passe autour : les rendre solides, les attribuer, puis comparer les offres de façon loyale.

::: facile
Le besoin dit ce qui doit changer.
L'exigence dit comment on saura que c'est fait.
Elle a une valeur, des conditions et un essai.
Elle a aussi un responsable.
:::

## À qui appartient une exigence ?

Une machine neuve n'est jamais seule. Elle reçoit l'électricité et l'air du site, prend les pièces d'un convoyeur et les rend à un autre poste. Une exigence peut donc appartenir à trois endroits :

- **au moyen** : ce que le fournisseur maîtrise seul, comme le temps d'arrêt de sa cabine ;
- **au site** : ce que l'acheteur doit fournir, comme l'air comprimé à 6 bar au bon endroit ;
- **à une interface** : ce qui se passe entre deux équipements, comme le passage du chariot du convoyeur à la cabine.

Une cadence de ligne est une exigence de **système** : elle dépend de tous les maillons. On ne peut pas la demander au seul fournisseur de la cabine.

::: facile
Le fournisseur répond de sa machine.
L'acheteur répond de l'atelier.
Entre les deux, on écrit qui fait quoi.
Sinon, chacun accuse l'autre.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | La méthode… | Quoi faire |
|---|---|---|
| Plusieurs fournisseurs, une machine faite sur mesure | **aide** : les offres deviennent comparables | écrire les exigences et la grille avant d'envoyer |
| Une machine branchée entre deux postes existants | **aide** : les interfaces trouvent un responsable | tenir une liste des interfaces |
| Une machine de catalogue, choisie sur fiche | **gêne** : trop lourd pour un achat simple | vérifier la fiche contre trois ou quatre exigences clés |
| L'acheteur dessine lui-même la solution | **gêne** : il devient concepteur | décrire le résultat attendu, pas les plans |

Le dernier cas compte. L'INRS (Institut national de recherche et de sécurité) le rappelle : celui qui impose des plans de fabrication devient concepteur, avec les responsabilités du fabricant.

::: facile
Pour une machine simple, on vérifie 3 ou 4 points.
On ne dessine pas la machine à la place du fournisseur.
Celui qui dessine en devient responsable.
:::

# Les règles et les outils

## Règle 1 : écrire chaque exigence pour qu'un essai la tranche

Cette règle évite de découvrir un désaccord le jour de la réception. Avant d'envoyer, on lit chaque exigence avec six questions :

1. Une seule obligation par phrase ?
2. Une valeur, avec son unité et son sens (au moins, au plus) ?
3. Les conditions : pièces, durée, arrêts compris ou non ?
4. Une personne extérieure peut-elle dire « tenu » ou « pas tenu » avec l'essai prévu ?
5. La phrase laisse-t-elle le fournisseur choisir sa solution ?
6. Ne contredit-elle pas une autre exigence ?

Un adjectif ne passe jamais la question 4. « Robuste », « facile à nettoyer », « rapide » deviennent une durée, un nombre de cycles, une tâche chronométrée.

Les exigences de sécurité demandent une prudence de plus. Un chiffre comme « temps d'arrêt d'au plus 100 ms » se vérifie à l'essai. Mais il ne prouve pas à lui seul que la machine est sûre. La conformité reste l'affaire du fabricant et de son analyse des risques.

## Règle 2 : attribuer chaque exigence, et chercher le maillon faible

Cette règle évite la phrase « ce n'est pas chez nous ». Chaque exigence reçoit une ligne : à qui elle appartient (moyen, site, interface), qui la tient, qui la vérifie, avec quelle preuve.

Pour une cadence de ligne, on regarde chaque maillon. Une suite de postes ne va pas plus vite que le plus lent :

$$c_{ligne} = \min(c_1, c_2, \dots, c_n)$$

Ici $c_1$ à $c_n$ sont les cadences des postes, en pièces par heure. Le poste le plus lent s'appelle le **goulot**.

**Ce que cela représente.**

- **Données.** Convoyeur d'arrivée : 120 culasses par heure. Cabine neuve : 104. Contrôle visuel après la cabine : 98.
- **Résultat.** $c_{ligne} = \min(120, 104, 98) = 98$ culasses par heure.
- **Interprétation.** La cabine tient ses 100, et la ligne n'y arrive pas. Le contrôle visuel est le goulot : c'est à Alucast d'agir, pas au fournisseur.

![Cadences des trois postes de la ligne de ressuage : convoyeur 120, cabine 104, contrôle visuel 98 culasses par heure ; le besoin est de 100 ; le contrôle visuel, sous le besoin, est le goulot](img/exi-chaine.svg)

**Sur le graphe.**

- **Barres bleues.** Les postes qui dépassent le besoin.
- **Barre rouge.** Le goulot, sous le besoin.
- **Trait vert pointillé.** Le besoin de 100 culasses par heure.
- **Interprétation.** Si l'on demande « 100 par heure pour la ligne » au seul fournisseur de la cabine, il ne pourra jamais le prouver, et ce ne sera pas sa faute.

## Règle 3 : fixer un budget à partir de projets comparables

Cette règle évite de découvrir le prix en ouvrant les offres. Avant de consulter, on fixe une **enveloppe** : la somme au-delà de laquelle on ne s'engagera pas sans revenir vers la direction.

La méthode la plus simple part de projets comparables. On les ramène d'abord à la même chose : même périmètre, même durée. Puis on prend leur moyenne $\bar{C}$, et l'on ajoute une marge $m$ pour ce qui est nouveau :

$$C_e = \bar{C} \times (1 + m)$$

**Ce que cela représente.**

- **Données.** Deux postes comparables ont coûté 120 et 135 k€ sur sept ans, achat et entretien compris. Marge : $m = 10$ %, car la cabine qui monte et descend est moins courante.
- **Résultat.** $\bar{C} = (120 + 135)/2 = 127{,}5$ k€, puis $C_e = 127{,}5 \times 1{,}10 \approx 140$ k€.
- **Interprétation.** L'enveloppe est un garde-fou, pas un prix à atteindre. Une offre à 95 k€ qui manque une exigence impérative sera écartée, comme une offre à 180 k€.

L'[estimation par analogie](../../management-de-projet/fil-4-pilotage/estimation.md) a ses pièges. Deux comparables, c'est peu : on le dit dans la note, avec l'écart entre eux.

## Règle 4 : annoncer la grille avant d'ouvrir les offres

Cette règle évite de choisir d'abord et de justifier ensuite. Le dossier envoyé aux fournisseurs contient la grille qui servira à les classer :

- **les exigences éliminatoires**, classées F0 : elles ne reçoivent pas de note, elles écartent ;
- **les critères notés**, avec leur poids $w_i$, qui totalisent 1 ;
- **la façon de noter** chaque critère, de 0 à 4.

On vérifie la somme des poids avant l'envoi : une grille à 1,1 donnerait plus de 4 sur 4 à une offre parfaite.

Dans les achats publics français, les critères sont annoncés, et leur pondération est obligatoire dès la procédure formalisée. Dans une entreprise privée, c'est un choix, et un bon choix : un fournisseur écarté comprend pourquoi, et l'acheteur peut le montrer.

## Règle 5 : écarter d'abord, noter ensuite

Cette règle évite qu'une offre impossible change le classement des autres. Le dépouillement se fait en deux passes.

**Première passe.** Chaque offre est comparée aux exigences F0. Pour chaque ligne, trois réponses seulement : « tenue », « pas tenue », « à clarifier ». Une offre qui ne tient pas une F0 sort. Une réponse floue n'est jamais lue comme un oui : on pose la même question, par écrit, à tous.

**Seconde passe.** Les offres restantes sont notées. Pour le coût, une règle courante donne 4 à la moins chère et rapporte les autres à elle. Une offre de coût $C$ reçoit :

$$n_C = 4 \times \frac{C_{min}}{C}$$

Ici $C_{min}$ est le coût de l'offre la moins chère encore en course. La note globale reste celle du [cours sur les critères](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md) :

$$N = \sum_i w_i \, n_i$$

Cette règle de coût cache un piège : la note d'une offre dépend des **autres** offres. Pour deux offres A et B, l'écart de note dépend de $C_{min}$, et donc d'une troisième offre. La démonstration le montre.

::: demonstration L'écart entre deux offres dépend de la moins chère

**Données.** Deux offres A et B, de coûts $C_A < C_B$. Le coût pèse $w$ et se note avec $n_C = 4\,C_{min}/C$. Sur les autres critères, B a une avance $\Delta > 0$ en note globale.

**On cherche.** L'écart $N_A - N_B$ en fonction de $C_{min}$.

**Raisonnement.** Démonstration directe. On écrit les deux notes globales, puis on regroupe.

:::: calcul L'écart en fonction du coût le plus bas

- [2] Seul le coût sépare A de B en faveur de A ; les autres critères donnent $\Delta$ à B :

  $$N_A - N_B = w \times \frac{4\,C_{min}}{C_A} - w \times \frac{4\,C_{min}}{C_B} - \Delta$$

- [3] On met $4\,w\,C_{min}$ en facteur :

  $$N_A - N_B = 4\,w\,C_{min} \left(\frac{1}{C_A} - \frac{1}{C_B}\right) - \Delta$$

- [4] On réduit les deux fractions au même dénominateur :

  $$\frac{1}{C_A} - \frac{1}{C_B} = \frac{C_B - C_A}{C_A \, C_B}$$

- [1] Résultat :

  $$N_A - N_B = \frac{4\,w\,(C_B - C_A)}{C_A \, C_B} \, C_{min} - \Delta$$

::::

**Conclusion.** L'écart est une fonction affine de $C_{min}$, sans unité, de coefficient positif. Si une troisième offre très bon marché fait baisser $C_{min}$, l'avance de A fond, et le classement entre A et B peut s'inverser.

:::

D'où l'ordre des passes. On écarte d'abord les offres qui ne tiennent pas une F0. On calcule $C_{min}$ ensuite, sur les seules offres restantes.

## Règle 6 : figer une version, répondre la même chose à tous

Cette règle évite qu'un fournisseur gagne parce qu'il a eu une information de plus. Le jour de l'envoi, on fige une **version de référence** du dossier : exigences, plans, grille, calendrier.

Chaque question d'un fournisseur reçoit une réponse écrite. Si la réponse change le dossier, tous les fournisseurs la reçoivent, avec un numéro de version. Un registre garde la question, la réponse, la date et l'accusé de réception.

Une exigence modifiée après la remise des offres rend la comparaison fausse. On redemande alors les offres sur la nouvelle version, au lieu de corriger une case en silence.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (Alucast) |
|---|---|---|
| Exigence | phrase qu'un fournisseur peut signer et qu'un essai peut prouver | au moins 100 bonnes culasses par heure, changements compris |
| Interface | ce qui se passe entre deux équipements | chariot passé du convoyeur à la cabine |
| Goulot | le poste le plus lent d'une ligne | contrôle visuel, 98 par heure |
| $c_{ligne} = \min(c_i)$ | cadence d'une suite de postes | 98 culasses par heure |
| $\bar{C}$, $m$ | coût moyen des comparables, marge | 127,5 k€ et 10 % |
| $C_e = \bar{C}\,(1 + m)$ | enveloppe | 140 k€ |
| F0 | exigence éliminatoire | cadence, temps d'arrêt |
| $w_i$, $n_i$ | poids et note d'un critère, de 0 à 4 | 0,30 et 4 pour le coût de A |
| $n_C = 4\,C_{min}/C$ | note de coût, rapportée à la moins chère | 3,64 pour B |
| $N = \sum w_i n_i$ | note globale, de 0 à 4 | 3,30 pour A |
| Version de référence | état figé du dossier envoyé | dossier du 2 avril, version 1 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Réceptionner la demande<br/>note d'opportunité signée"] --> B["Exigences et consultation<br/>écrire, attribuer, comparer"]
    C["Fil 1 : cahier des charges<br/>fonctionnel"] --> B
    B --> D["Contrats et achats<br/>le contrat signé"]
    B --> E["Moyen neuf : chantier,<br/>essais, réception"]
```

Ce cours prend la note d'opportunité du [cours précédent](reception-demande-moyen.md) et l'outil du [cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md). Il en sort un fournisseur choisi, avec des exigences qu'un essai pourra trancher.

Le contrat se signe avec [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md). Les essais et la réception suivent dans l'[AMDEC du moyen neuf](amdec-moyen-neuf-chantier-reception.md). Chaque exigence écrite ici y deviendra une ligne d'essai.

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours ferme le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Besoin et consultation**. Il reçoit `Besoin qualifié`. Il transmet `Dossier de consultation figé`, puis `Offre retenue`. Une exigence garde son numéro toute sa vie : on ne la réécrit pas, on crée une version nouvelle.

# Exemple travaillé

Le bureau des méthodes d'Alucast prépare la consultation de la cabine.

**Étape 1, réécrire les exigences.** La phrase « cadence de 100 culasses par heure » devient : « au moins 100 bonnes culasses par heure, sur les trois modèles, deux changements de modèle compris, mesurées pendant une heure d'essai sur site ».

Le temps d'arrêt devient : « au plus 100 ms entre l'appui sur l'arrêt d'urgence et l'arrêt de la cabine, mesuré dix fois ».

**Étape 2, attribuer.** L'air à 6 bar et le sol sont au site. Le passage du chariot est une interface : Alucast fournit le plan du convoyeur, le fournisseur adapte son entrée. Le goulot du contrôle visuel reste à Alucast.

**Étape 3, fixer l'enveloppe.** La règle 3 donne 140 k€ sur sept ans.

**Étape 4, annoncer la grille.** Deux exigences F0 : la cadence et le temps d'arrêt. Cinq critères notés : coût global sur sept ans (poids 0,30), disponibilité promise (0,25), qualité du dossier de sécurité (0,20), délai (0,15), service après-vente (0,10). La somme vaut 1.

**Étape 5, première passe.** Trois offres arrivent. L'offre C, la moins chère à 118 k€, promet 95 culasses par heure : elle sort, sans note. Les offres A (132 k€) et B (145 k€) tiennent les deux F0.

**Étape 6, seconde passe.** On calcule les notes de coût sur les offres restantes : $C_{min} = 132$ k€.

| Critère (poids) | A | B |
|---|---|---|
| Coût global (0,30) | $4 \times 132/132 = 4$ | $4 \times 132/145 \approx 3{,}64$ |
| Disponibilité (0,25) | 3 | 4 |
| Dossier de sécurité (0,20) | 3 | 1 |
| Délai (0,15) | 3 | 4 |
| Service après-vente (0,10) | 3 | 3 |

$$N_A = 0{,}30 \times 4 + 0{,}25 \times 3 + 0{,}20 \times 3 + 0{,}15 \times 3 + 0{,}10 \times 3 = 3{,}30$$

$$N_B = 0{,}30 \times 3{,}64 + 0{,}25 \times 4 + 0{,}20 \times 1 + 0{,}15 \times 4 + 0{,}10 \times 3 \approx 3{,}19$$

![Notes globales des offres A et B, décomposées critère par critère ; A totalise 3,30 et B 3,19 ; le coût donne 1,20 à A et 1,09 à B ; le dossier de sécurité donne 0,60 à A et 0,20 à B](img/exi-grille.svg)

**Sur le graphe.**

- **Une couleur par critère.** La hauteur de chaque morceau est le poids multiplié par la note.
- **Morceau violet.** Le dossier de sécurité : c'est là que B perd.
- **Interprétation.** B est meilleure sur trois critères sur cinq, et pourtant A gagne. Le graphe montre pourquoi, sans débat.

**Étape 7, répondre.** A est retenue. B reçoit une réponse : « dossier de sécurité incomplet, critère annoncé dans la grille ». C reçoit : « cadence promise de 95 culasses par heure, sous l'exigence éliminatoire de 100 ». Le dossier, la grille et les notes sont archivés.

Ce programme refait le dépouillement. Changez les offres pour le vôtre :

```python run
WEIGHTS = (0.30, 0.25, 0.20, 0.15, 0.10)
MIN_RATE = 100     # culasses par heure, exigence F0
OFFERS = {         # coût (k€), cadence, notes hors coût
    "A": (132, 104, (3, 3, 3, 3)),
    "B": (145, 101, (4, 1, 4, 3)),
    "C": (118, 95, (3, 3, 4, 2)),
}

kept = {k: v for k, v in OFFERS.items() if v[1] >= MIN_RATE}
for name in OFFERS:
    if name not in kept:
        print(f"{name} : écartée, cadence {OFFERS[name][1]} par heure")
cheapest = min(cost for cost, _, _ in kept.values())
for name, (cost, _, notes) in kept.items():
    marks = (4 * cheapest / cost,) + notes
    total = sum(w * n for w, n in zip(WEIGHTS, marks))
    print(f"{name} : note globale {total:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : écrire une valeur sans ses conditions.
>
> **Copie fautive.** « Cadence : 100 pièces par heure. »
>
> **Diagnostic.** Bonnes ou toutes ? Sur combien de temps ? Avec les changements de modèle ?
>
> **Correction.** « Au moins 100 bonnes pièces par heure, deux changements compris, sur une heure d'essai sur site. »

> **Piège n°2** : demander au fournisseur ce qui dépend de l'atelier.
>
> **Copie fautive.** « Le fournisseur garantit 100 pièces par heure en sortie de ligne. »
>
> **Diagnostic.** Le contrôle visuel, qui n'est pas à lui, plafonne à 98.
>
> **Correction.** Une exigence pour sa machine, une pour chaque interface, et Alucast traite son goulot.

> **Piège n°3** : noter une exigence F0 au lieu d'écarter.
>
> **Copie fautive.** « Cadence de 95 au lieu de 100 : note 2 sur 4. L'offre reste en tête. »
>
> **Diagnostic.** Une F0 est une porte, pas une note.
>
> **Correction.** L'offre sort à la première passe, quelle que soit sa note.

> **Piège n°4** : calculer la note de coût avec une offre écartée.
>
> **Copie fautive.** « Le coût le plus bas est 118 k€, celui de l'offre C. »
>
> **Diagnostic.** C est écartée. Son prix ne doit plus peser sur les autres.
>
> **Correction.** Écarter, puis prendre le coût le plus bas parmi les offres restantes.

> **Piège n°5** : répondre à un seul fournisseur.
>
> **Copie fautive.** Un appel du fournisseur A : « Oui, le sol peut porter 15 t. » Personne ne prévient B.
>
> **Diagnostic.** A a chiffré avec une donnée que B n'a pas.
>
> **Correction.** Réponse écrite, version 2 du dossier, envoyée à tous.

# Exercices corrigés

## Exercice 1 — Une grille qui fait 110

**Difficulté : 1/5**

Un collègue propose six critères, notés en points : coût 35, disponibilité 25, dossier de sécurité 20, délai 15, service 10, environnement 5. Une offre reçoit les notes 4, 3, 2, 3, 4 et 1.

1. Calculer la somme des points.
2. Le collègue calcule la note globale en divisant par 100. Que trouve-t-il ? Quelle note aurait une offre parfaite ?
3. Corriger la grille sans changer l'importance relative des critères, puis recalculer.

**Solution**

1. $35 + 25 + 20 + 15 + 10 + 5 = 110$ points.

2. $(35 \times 4 + 25 \times 3 + 20 \times 2 + 15 \times 3 + 10 \times 4 + 5 \times 1)/100 = 345/100 = 3{,}45$. Une offre parfaite aurait $4 \times 110/100 = 4{,}4$ sur 4 : impossible.

3. On divise chaque poids par 110. Les rapports entre critères ne changent pas :

$$N = \frac{345}{110} \approx 3{,}14$$

**À retenir.** Retirer 10 points « au hasard » change les priorités. Diviser par la somme les garde.

## Exercice 2 — « Sûre, facile à entretenir et rapide »

**Difficulté : 2/5**

Un dossier dit : « La cabine doit être sûre, facile à entretenir et rapide. »

1. Pourquoi aucune de ces trois exigences ne passe-t-elle la règle 1 ?
2. Réécrire les exigences sur la vitesse et sur l'entretien, avec une valeur, des conditions et une preuve.
3. Que faire de « sûre » ?

**Solution**

1. Ce sont des adjectifs. Aucun essai ne peut dire « tenu » ou « pas tenu ».

2. Deux réécritures possibles :

   - « Au moins 100 bonnes culasses par heure, trois modèles, deux changements compris, mesurées pendant une heure sur site. »
   - « Changer le joint de porte en 20 minutes au plus, à un technicien, avec les outils du site, machine consignée. Preuve : une démonstration chronométrée. »

3. On décrit les situations dangereuses et les tâches des opérateurs. On demande au fabricant ses preuves de conformité, et l'on ajoute des valeurs mesurables comme le temps d'arrêt. « Sûre » ne se chiffre pas en une phrase.

**À retenir.** Chaque adjectif cache une question : laquelle, combien, comment le prouver.

## Exercice 3 — Machine, site ou interface ?

**Difficulté : 3/5**

Voici six exigences de la consultation :

- (a) air comprimé à 6 bar au point de raccordement ;
- (b) au plus 100 ms entre l'arrêt d'urgence et l'arrêt de la cabine ;
- (c) passage du chariot du convoyeur à la cabine sans choc ;
- (d) sol capable de porter la cabine ;
- (e) notice d'instructions en français ;
- (f) 100 bonnes culasses par heure en sortie de ligne.

Le convoyeur fait 120 culasses par heure, la cabine 104 et le contrôle visuel 98.

1. Ranger chaque exigence : moyen, site ou interface.
2. Qui peut tenir (f) ? Calculer la cadence de la ligne.
3. Que doit faire Alucast avant de signer le contrat ?

**Solution**

1. Moyen : (b) et (e). Site : (a) et (d). Interface : (c). Système : (f), qui dépend de tous.

2. Personne seul. $c_{ligne} = \min(120, 104, 98) = 98$ culasses par heure.

3. Traiter le goulot du contrôle visuel : un second contrôleur aux heures chargées, ou un poste mieux éclairé. Pour (c), écrire une fiche d'interface : qui fournit le plan, qui adapte, comment on vérifie.

**À retenir.** Une exigence sans propriétaire finit en dispute le jour de la réception.

## Exercice 4 — Quatre offres, deux passes

**Difficulté : 3/5**

Une autre fonderie consulte pour un poste de contrôle d'étanchéité. Exigences F0 : au moins 60 pièces par heure, au plus 150 ms pour l'arrêt d'urgence. Poids : coût 0,30, disponibilité 0,25, dossier 0,20, délai 0,15, service 0,10. Enveloppe : 115 k€.

| Offre | Coût | Cadence | Arrêt | Notes hors coût |
|---|---|---|---|---|
| A | 110 k€ | 65 | 120 ms | 3, 4, 2, 3 |
| B | 98 k€ | 58 | 140 ms | 4, 2, 4, 4 |
| C | 105 k€ | 62 | 210 ms | 3, 3, 3, 3 |
| D | 115 k€ | 61 | 140 ms | 4, 3, 4, 2 |

1. Faire la première passe.
2. Calculer la note de coût et la note globale des offres restantes.
3. Quelle offre retenir ? Respecte-t-elle l'enveloppe ?
4. Recalculer avec $C_{min} = 98$ k€, l'erreur du piège n°4. Le classement change-t-il ici ?

**Solution**

1. B sort : 58 pièces par heure, sous 60. C sort : 210 ms, au-dessus de 150. A et D restent.

2. $C_{min} = 110$ k€. A : note de coût 4. D : $4 \times 110/115 \approx 3{,}83$.

$$N_A = 0{,}30 \times 4 + 0{,}25 \times 3 + 0{,}20 \times 4 + 0{,}15 \times 2 + 0{,}10 \times 3 = 3{,}35$$

$$N_D = 0{,}30 \times 3{,}83 + 0{,}25 \times 4 + 0{,}20 \times 3 + 0{,}15 \times 4 + 0{,}10 \times 2 \approx 3{,}55$$

3. **D**, avec 3,55. Son coût est pile sur l'enveloppe de 115 k€ : aucune marge pour un avenant, à surveiller.

4. Avec 98 k€ : $N_A \approx 3{,}22$ et $N_D \approx 3{,}42$. D reste devant, mais l'écart a bougé. Avec d'autres chiffres, il aurait pu s'inverser.

**À retenir.** L'offre la moins chère, B, n'est même pas notée : elle ne fait pas le travail demandé.

## Exercice 5 — 104 ou 101 ?

**Difficulté : 4/5**

On revient aux offres de l'ouverture. Le besoin : au moins 100 bonnes culasses par heure, sur une heure, avec deux changements de modèle. Un changement dure de 4 à 7 minutes, selon le modèle.

- A annonce 104 pièces par heure de marche, mesurées 30 minutes sans changement. Elle rate 3 % des pièces.
- B annonce 101 bonnes pièces par heure de marche, changements non comptés.

1. Combien de bonnes pièces A fait-elle par heure de marche ?
2. Calculer le temps de marche dans l'heure, pour des changements de 4 min puis de 7 min.
3. Combien de bonnes pièces chaque offre fait-elle sur une heure, dans les deux cas ?
4. Quelle cadence de marche faudrait-il pour tenir 100 dans le pire cas ?
5. Que faire avant de choisir ?

**Solution**

1. $104 \times 0{,}97 \approx 100{,}9$ bonnes pièces par heure de marche.

2. $60 - 2 \times 4 = 52$ min, ou $60 - 2 \times 7 = 46$ min.

3. Pour 52 min, A fait $100{,}9 \times 52/60 \approx 87{,}4$ et B fait $101 \times 52/60 \approx 87{,}5$. Pour 46 min, A fait $100{,}9 \times 46/60 \approx 77{,}3$ et B fait $101 \times 46/60 \approx 77{,}4$. Aucune ne tient 100.

4. Il faut 100 bonnes pièces en 46 min de marche, soit $100 \times 60/46 \approx 130$ bonnes pièces par heure de marche.

5. Poser la même question écrite aux deux : leur résultat sur le scénario de référence. Puis vérifier le besoin lui-même : faut-il vraiment deux changements par heure ? Grouper les modèles en ferait gagner un.

![Exercice 5 : bonnes culasses sur une heure avec deux changements de modèle ; A et B font environ 87 avec des changements de 4 minutes et 77 avec des changements de 7 minutes ; le besoin est de 100](img/exi-ex-cadence.svg)

**Sur le graphe.**

- **Barres claires.** Changements courts, de 4 minutes.
- **Barres foncées.** Changements longs, de 7 minutes.
- **Trait vert.** Le besoin de 100.
- **Interprétation.** L'écart entre 104 et 101 disparaît. Ce qui compte, c'est le temps perdu aux changements, que personne n'avait chiffré.

**À retenir.** Deux chiffres se comparent seulement s'ils mesurent la même chose, dans les mêmes conditions.

## Exercice 6 — Quatre projets comparables

**Difficulté : 4/5**

Pour fixer l'enveloppe, l'acheteur réunit quatre projets voisins. Le besoin se compte sur sept ans, achat et entretien compris.

| Projet | Ce que l'on sait |
|---|---|
| P1 | achat 78 k€, entretien 6 k€ par an |
| P2 | achat 93 k€, entretien 6 k€ par an |
| P3 | « 120 k€ sur cinq ans » : achat 100 k€, entretien 4 k€ par an |
| P4 | « 210 k€ », dont un convoyeur de 78 k€ que la cabine n'aura pas |

1. Ramener chaque projet à sept ans, sans convoyeur.
2. Calculer l'enveloppe avec une marge de 10 %.
3. Un collègue fait la moyenne des chiffres bruts : 120, 135, 120 et 210. Que trouve-t-il ? Quelle erreur commet-il ?

**Solution**

1. On ajoute sept années d'entretien, et l'on retire ce qui n'est pas une cabine :

   - P1 : $78 + 7 \times 6 = 120$ k€ ;
   - P2 : $93 + 7 \times 6 = 135$ k€ ;
   - P3, compté sur cinq ans, se recalcule sur sept : $100 + 7 \times 4 = 128$ k€ ;
   - P4 : $210 - 78 = 132$ k€.

2. Moyenne : $(120 + 135 + 128 + 132)/4 = 128{,}75$ k€. Enveloppe : $128{,}75 \times 1{,}10 \approx 141{,}6$ k€.

3. $(120 + 135 + 120 + 210)/4 = 146{,}25$ k€, puis $\times 1{,}10 \approx 160{,}9$ k€. Il ajoute un convoyeur inutile et mélange cinq et sept ans : l'enveloppe gonfle de 19 k€.

**À retenir.** Une moyenne de chiffres qui ne mesurent pas la même chose ne mesure rien.

## Exercice 7 — L'offre qui n'était pas là (exercice pivot : fonctions affines)

**Difficulté : 5/5**

Deux offres A et B restent en course : A coûte 100 k€, et B, plus soignée, en coûte 125. Le coût pèse $w = 0{,}4$ et se note avec la règle 5. Sur les autres critères, B a une avance $\Delta = 0{,}25$.

1. Calculer les notes de coût et l'écart $N_A - N_B$ si $C_{min} = 100$ k€.
2. Une offre D arrive à 70 k€. Elle est conforme, mais ses autres notes sont faibles : elle finit dernière. Recalculer l'écart entre A et B.
3. Avec la démonstration de la règle 5, écrire l'écart comme une fonction affine de $C_{min}$. Pour quelle valeur s'annule-t-il ?
4. Une semaine plus tard, on découvre que D ne tient pas une exigence F0. Que devient le classement ?
5. Proposer une règle de notation du coût qui évite ce problème.

**Rappel.** [Proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : une fonction affine $f(x) = a\,x + b$ s'annule pour $x = -b/a$, et change de signe à cet endroit.

**Solution**

1. A reçoit 4, B reçoit $4 \times 100/125 = 3{,}2$. L'écart vaut $0{,}4 \times (4 - 3{,}2) - 0{,}25 = 0{,}07$ : **A devant**.

2. A reçoit $4 \times 70/100 = 2{,}8$, B reçoit $4 \times 70/125 = 2{,}24$. L'écart vaut $0{,}4 \times 0{,}56 - 0{,}25 = -0{,}026$ : **B devant**. Une offre classée dernière a inversé les deux premières.

3. Le coefficient vaut :

$$\frac{4 \times 0{,}4 \times (125 - 100)}{100 \times 125} = 0{,}0032 \text{ par k€}$$

   L'écart s'écrit donc $f(C_{min}) = 0{,}0032 \, C_{min} - 0{,}25$. Il s'annule pour $C_{min} = 0{,}25/0{,}0032 \approx 78{,}1$ k€. Sous ce prix, B passe devant.

4. D sort à la première passe. $C_{min}$ remonte à 100 k€ et A repasse devant. Le résultat a changé deux fois sans qu'A ni B ne bouge. Le classement ne mesurait pas que A et B.

5. Noter le coût par rapport à une **référence fixe**, annoncée dans la grille. Par exemple, $n_C = 4 \times 100/C$, plafonnée à 4. L'écart entre A et B ne dépend plus de personne d'autre.

![Exercice 7 : écart de note entre A et B en fonction du coût le plus bas ; la droite monte de moins 0,09 à 50 k€ jusqu'à 0,07 à 100 k€ ; elle coupe zéro à 78,1 k€ ; à 70 k€, B est devant ; à 100 k€, A est devant](img/exi-ex-renversement.svg)

Ce programme cherche le prix d'une offre inconnue qui inverserait votre classement :

```python run
WEIGHT = 0.4       # poids du coût
COST_A = 100       # k€
COST_B = 125       # k€
LEAD_B = 0.25      # avance de B sur les autres critères


def gap(cheapest):
    mark_a = 4 * cheapest / COST_A
    mark_b = 4 * cheapest / COST_B
    return WEIGHT * (mark_a - mark_b) - LEAD_B


for cheapest in (100, 90, 80, 70):
    leader = "A" if gap(cheapest) > 0 else "B"
    line = f"coût le plus bas {cheapest} k€ : écart {gap(cheapest):+.3f}"
    print(f"{line}, {leader} devant".replace(".", ","))
slope = 4 * WEIGHT * (COST_B - COST_A) / (COST_A * COST_B)
print(f"bascule à {LEAD_B / slope:.1f} k€".replace(".", ","))
```

**Sur le graphe.**

- **Droite violette.** L'écart entre A et B, selon le coût le plus bas.
- **Zone orange.** A est devant.
- **Zone bleue.** B est devant.
- **Interprétation.** A et B ne changent pas. Seule une troisième offre déplace le point sur la droite.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Cadence : 50 pièces par heure. » Quelles informations manquent ?
2. Trois postes font 80, 65 et 90 pièces par heure. Quelle est la cadence de la ligne ?
3. Deux comparables coûtent 90 et 110 k€. Quelle enveloppe avec une marge de 10 % ?
4. Une offre manque une exigence F0 de peu. Quelle note lui donner ?
5. Un fournisseur pose une question qui change le dossier. À qui répondez-vous ?

**Solution**

1. **Bonnes ou toutes, sur quelle durée, avec quels arrêts, et quel essai.** À revoir : [Règle 1](#regle-1-ecrire-chaque-exigence-pour-qu-un-essai-la-tranche).
2. **65 pièces par heure.** La plus lente. À revoir : [Règle 2](#regle-2-attribuer-chaque-exigence-et-chercher-le-maillon-faible).
3. **110 k€.** $(90 + 110)/2 \times 1{,}10$. À revoir : [Règle 3](#regle-3-fixer-un-budget-a-partir-de-projets-comparables).
4. **Aucune.** Elle sort à la première passe. À revoir : [Règle 5](#regle-5-ecarter-d-abord-noter-ensuite).
5. **À tous**, par écrit, avec une nouvelle version. À revoir : [Règle 6](#regle-6-figer-une-version-repondre-la-meme-chose-a-tous).

## L'essentiel

- Une exigence a une valeur, des conditions, un essai et un responsable.
- Chaque exigence appartient au moyen, au site ou à une interface. Une ligne va au rythme de son goulot :
  - $\boldsymbol{c_{ligne} = \min(c_1, \dots, c_n)}$
- L'enveloppe vient de comparables ramenés au même périmètre :
  - $\boldsymbol{C_e = \bar{C} \times (1 + m)}$
- La grille est annoncée avant les offres ; ses poids totalisent 1.
- On écarte d'abord, on note ensuite :
  - $\boldsymbol{N = \sum_i w_i \, n_i}$
- Une réponse à un fournisseur est une réponse à tous.
- Image mentale : un concours de cuisine. Le sujet, le temps et le barème sont lus à voix haute avant de commencer. Un plat cru est éliminé avant la dégustation, et sa note ne fausse pas celles des autres.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Écrire une exigence | obligation, valeur, conditions, preuve, responsable | Règle 1 |
| Repérer un adjectif dangereux | demander « quel essai dira tenu ou pas tenu ? » | Règle 1 |
| Dire qui répond | moyen, site ou interface, pour chaque ligne | Règle 2 |
| Trouver la cadence d'une ligne | la cadence du poste le plus lent | Règle 2 |
| Fixer un budget | comparables ramenés au même périmètre, moyenne, marge | Règle 3 |
| Préparer la comparaison | F0 éliminatoires, poids qui totalisent 1, envoyés avec le dossier | Règle 4 |
| Dépouiller | écarter sur les F0, puis noter les offres restantes | Règle 5 |
| Noter le coût sans effet de bord | référence fixe, annoncée d'avance | Exercice 7 |
| Comparer deux promesses | les ramener au même scénario d'essai | Exercice 5 |
| Garder la comparaison loyale | version figée, réponses écrites à tous | Règle 6 |

# Ressources et liens

## Sources du cours

- [INRS, *Réussir l'acquisition d'une machine ou d'un équipement de travail*, brochure ED 6231 (PDF)](https://inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6231.pdf) : cahier des charges annexé à la commande, rédacteur qui devient concepteur s'il impose des plans.
- [INRS, *Acquisition d'une machine*, page « Contenu du cahier des charges »](https://www.inrs.fr/risques/acquisition-machine/contenu-cahier-charges.html) : conditions de réception, responsable du marquage CE, critères d'évaluation des fournisseurs.
- [Préfecture de la Loire-Atlantique, fiche « Examen des candidatures et des offres » (PDF)](https://www.loire-atlantique.gouv.fr/contenu/telechargement/62645/455950/file/MP7_Examen%20des%20candidatures%20et%20des%20offres.pdf) : pondération des critères dans les achats publics, règle 4.

## Vidéos et liens

- [Estimation](../../management-de-projet/fil-4-pilotage/estimation.md) : estimer un coût par analogie, et ses limites.
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
