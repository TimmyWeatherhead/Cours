---
id: Timmy-MGT-PRE-CVIE-001
titre: Cycle de vie d'un projet : les phases avant les méthodes
niveau: debutant
classe: BAC+1
filiere: [BUT]
tags: [transversal, cycle-de-vie, fondamentaux]
ordre: 1
resume: Les quatre phases d'un projet, du besoin au bilan, et les jalons où l'on décide de continuer, de recadrer ou d'arrêter. Le cours apprend aussi à chiffrer une équipe, une erreur trouvée tard et les options d'une décision.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Point de départ du fil** · **Sert à** : [Cycle en V](cycle-en-v.md), [Waterfall et chemin critique](waterfall-chemin-critique.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel », partie gestion de projet et indicateurs (travail en équipe, planification, ressources, charge et capacité) ; guides du métier : ISO 21502:2020 et PMBOK Guide, 8e édition (Project Management Institute, 2025)

**À la fin de ce cours, vous saurez :**

- distinguer une phase, un jalon et un livrable, et mesurer les jalons tenus (exercices 1 et 2) ;
- suivre le budget engagé et dire ce qu'il reste à décider (exercice 3) ;
- chiffrer l'intérêt de trouver une erreur tôt, et dire jusqu'où ce calcul est fiable (exercice 4) ;
- calculer la charge d'une équipe qui grossit puis se réduit (exercice 5) ;
- comparer les options d'un jalon avec leur coût espéré (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations servent à approfondir : vous pouvez les passer à la première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Ce qui fait un projet

Réapprovisionner l'entrepôt chaque lundi matin est un **travail courant** : la même tâche revient, sans date de fin. Construire une nouvelle chaîne logistique est un **projet**. Quatre propriétés le montrent, et il les faut toutes :

- **un résultat unique** : il n'existe pas encore, et on ne le refera pas à l'identique ;
- **un début et une fin** : l'effort s'arrête quand le résultat est remis ;
- **un budget à lui** : des moyens chiffrés, votés pour l'occasion ;
- **un livrable** : un résultat précis que l'on remet à quelqu'un.

Le travail courant a lui aussi un budget et des résultats. Ce qui lui manque, c'est le résultat unique et la date de fin.

Ces propriétés servent d'abord à repérer les faux projets. « Améliorer la logistique » est un souhait : pas de date, pas de budget, pas de livrable. « Mettre en service une nouvelle chaîne logistique en 11 mois, pour 480 k€ » est un projet.

::: facile
Un **projet** a 4 caractères.
Son résultat est **unique**.
Il a une date de début et une date de fin.
Il a un **budget** à lui.
Il donne un **livrable** : un résultat qu'on remet à quelqu'un.
Une tâche qui revient chaque semaine est un travail courant.
:::

## Projet, programme, portefeuille

On regroupe souvent les projets. Trois niveaux existent :

- **Projet.** Il produit un livrable : ici, la nouvelle chaîne logistique.
- **Programme.** Il coordonne plusieurs projets liés pour obtenir un bénéfice commun. Le programme « Excellence logistique » réunit la chaîne logistique, le parc de chariots et la formation des magasiniers.
- **Portefeuille.** Il réunit tous les projets et les programmes entre lesquels la direction répartit l'argent et les personnes.

Le bénéfice attendu du programme : faire passer le coût logistique de 14 % à 9 % du chiffre d'affaires. Aucun des trois projets n'y arrive seul. Un logiciel de gestion d'entrepôt (WMS, de l'anglais *warehouse management system*) ne sert à rien si personne ne sait l'utiliser.

Un projet n'appartient pas forcément à un programme : la refonte du site web peut entrer directement dans le portefeuille.

![Fiche d'identité du projet (budget 480 k€, durée M0 → M11, livrable : chaîne logistique basculée et dossier d'exploitation, sponsor : direction générale, chef de projet : Laurence Ferreira) et sa place dans les trois niveaux : le portefeuille de la direction contient le programme « Excellence logistique », qui coordonne le projet de refonte de la chaîne logistique, le projet de parc de manutention et le projet de formation](img/cycle-de-vie-fiche.svg)

**Sur le schéma.**

- **À gauche.** Les quatre propriétés du projet, remplies. M0 est le mois du départ, M11 celui du bilan.
- **À droite.** Les trois niveaux emboîtés. Le projet de ce cours est dans le programme, qui est dans le portefeuille.
- **Interprétation.** Quand l'argent manque, c'est au niveau du portefeuille que l'on choisit ce qui démarre, ce qui attend et ce qui s'arrête.

::: facile
Un **projet** donne un livrable.
Un **programme** regroupe plusieurs projets liés.
Un **portefeuille** regroupe tous les projets et programmes d'une entreprise.
La direction choisit dans le portefeuille où mettre l'argent.
:::

## Les quatre phases

On ne dépense pas 480 k€ d'un coup sur une idée. On avance par morceaux, et chaque morceau apporte l'information qui manque à la décision suivante. C'est le **cycle de vie** du projet.

- **Phase 1, cadrage.** On comprend le besoin, on vérifie que c'est faisable, on chiffre des scénarios. Décision : lancer le projet ou non.
- **Phase 2, planification.** On découpe le travail en lots, on construit le planning, le budget détaillé et la liste des risques. Décision : promettre un délai et un coût.
- **Phase 3, réalisation.** On produit le livrable et on mesure l'écart entre le prévu et le réel. Décision : mettre en service.
- **Phase 4, clôture.** On remet le livrable à ceux qui vont l'utiliser, on chiffre les écarts, on note les leçons. Décision : fermer le projet.

Chaque phase finit par un **jalon** : un point de décision. Au premier, la décision s'appelle souvent **GO / NO-GO** : on y va, ou on n'y va pas.

```mermaid
flowchart TB
    A["Phase 1 · Cadrage<br/>besoin, faisabilité"] --> J1{"Jalon<br/>GO / NO-GO"}
    J1 -->|"GO"| B["Phase 2 · Planification<br/>lots, planning, budget"]
    J1 -->|"NO-GO"| X["Arrêt du projet"]
    B --> J2{"Jalon<br/>plan approuvé"}
    J2 --> C["Phase 3 · Réalisation<br/>faire, mesurer, arbitrer"]
    C --> J3{"Jalon<br/>bascule"}
    J3 --> D["Phase 4 · Clôture<br/>transfert, écarts, leçons"]
    D --> J4{"Jalon<br/>bilan signé"}
```

![Les quatre phases du projet Technoplast sur 11 mois : bandes bleues proportionnelles aux durées (M0→M3, M3→M5, M5→M10, M10→M11), jalons violets aux frontières (GO / NO-GO à M3, plan approuvé à M5, bascule à M10, bilan à M11), budget de chaque phase inscrit dedans (75, 60, 315 et 30 k€), soit un engagé cumulé de 75, 135, 450 puis 480 k€](img/cycle-de-vie-phases.svg)

**Sur le schéma.**

- **Bandes bleues.** Leurs largeurs suivent les durées : 3, 2, 5 et 1 mois.
- **Budgets.** $75 + 60 + 315 + 30 = 480$ k€.
- **Interprétation.** La phase 3 est la plus longue et la plus chère. C'est avant elle que l'on change d'avis à bas prix.

Les noms et le nombre des phases varient d'un guide et d'un métier à l'autre : avant-projet, initialisation, déploiement… Le suivi, lui, n'est pas une phase : on mesure et on corrige du début à la fin.

> **À retenir** : le cycle de vie n'est pas un planning, c'est une suite de décisions.
>
> Chaque phase produit l'information qui manque à la décision suivante.

::: facile
Un projet a souvent 4 phases.
1. On étudie le besoin et on vérifie que c'est possible.
2. On planifie.
3. On réalise.
4. On termine et on fait le bilan.
À la fin de chaque phase, on prend une **décision**.
Ce moment s'appelle un **jalon**.
:::

## Quand ce découpage aide, quand il gêne

Décider par phases suppose que l'on puisse décrire le résultat avant de le construire. Ce n'est pas toujours vrai.

| Situation | Le découpage en quatre phases… | Quoi faire |
|---|---|---|
| Usine, bâtiment, machine : revenir en arrière coûte cher | **aide** : on vérifie avant de s'engager | garder les phases et leurs jalons |
| Appareil soumis à des essais de conformité | **aide**, mais ne dit pas comment prouver | ajouter le [cycle en V](cycle-en-v.md) |
| Logiciel ou produit nouveau, besoin encore flou | **gêne** : on découvre trop tard que le besoin a changé | livrer par petits morceaux avec [Scrum](../fil-2-agilite/scrum.md) |
| Une partie connue, une partie incertaine | **aide** pour la partie connue seulement | une [approche hybride](../fil-4-pilotage/hybrides.md) |

Le risque principal s'appelle l'**effet tunnel** : pendant toute la phase 3, le client ne voit rien, et découvre le résultat à la fin. On le réduit avec des jalons intermédiaires où l'on montre quelque chose qui marche.

::: facile
Les 4 phases marchent bien quand on sait décrire le résultat.
Exemple : construire un atelier.
Elles marchent moins bien quand le besoin change souvent.
Exemple : une application nouvelle.
Dans ce cas, on livre petit à petit.
On montre souvent le résultat au client.
:::

# Les règles et les indicateurs

## Règle 1 : une phase se ferme sur une décision, pas sur une date

Cette règle évite le **jalon fantôme** : la réunion où l'on annonce que « la phase est finie, puisque la date est passée », alors que rien ne prouve que le travail est complet.

Trois mots se croisent à la fin d'une phase :

- **Phase.** Une durée, avec des personnes et un budget.
- **Livrable.** Un objet produit (document, machine, logiciel), que l'on peut relire et contester.
- **Jalon.** Un point de décision, sans durée : une date, des critères et une issue (continuer, recadrer ou arrêter).

![La frontière de fin de cadrage vue trois fois : la bande bleue de la phase (M0 → M3, une durée), le livrable orange (dossier de cadrage relu et signé, un contenu), le jalon violet GO / NO-GO à M3 (une date et des critères) ; trois cartes à droite résument les trois objets](img/cycle-de-vie-jalon-livrable.svg)

**Sur le schéma.**

- **Même instant.** À M3, la phase se termine, le livrable la prouve, le jalon tranche.
- **Question à poser.** « Quel livrable le prouve, et qui l'a relu ? »
- **Interprétation.** Si la réponse est « aucun » ou « personne », la décision sera prise plus tard et plus cher.

L'indicateur de cette règle est le **taux de jalons tenus**. Notons $n$ le nombre de jalons déjà franchis et $n_t$ le nombre de ceux qui l'ont été à la date prévue ou avant :

$$T = \frac{n_t}{n}$$

**Ce que cela représente.**

- **Données.** Par exemple, 8 jalons franchis, dont 6 à l'heure.
- **Résultat.** $T = 6/8 = 0{,}75$, soit 75 %. C'est une proportion, sans unité : 1 veut dire que toutes les dates ont été tenues.
- **Interprétation.** Sous le seuil fixé au départ, on refait le planning des jalons restants au lieu de promettre de rattraper. Le taux ne dit pas quels jalons glissent : il faut aussi regarder la liste.

## Règle 2 : une erreur trouvée tard coûte plus cher

Cette règle évite de bâcler le cadrage « pour démarrer vite ». Prenons une erreur de besoin : le modèle de stock oublie les pics saisonniers. En phase 1, on corrige un document. En phase 3, le logiciel est réglé et les rayonnages sont posés : il faut les reprendre.

On cite souvent la **règle du 1-10-100** : 1 pour corriger tôt, 10 plus tard, 100 à la fin. C'est une image, pas une loi mesurée. En 2004, une équipe de la NASA a comparé trois méthodes de calcul sur des projets aérospatiaux :

![Coût de correction d'une erreur de besoin selon la phase où on la trouve, d'après l'étude de la NASA de 2004, sur une échelle où chaque graduation vaut dix fois la précédente : définition du besoin 1 ; conception de 3 à 8 ; fabrication de 7 à 16 ; essais de 21 à 78 ; exploitation de 29 à plus de 1 500](img/cycle-de-vie-nasa.svg)

**Sur le graphe.**

- **Axe.** Chaque graduation vaut dix fois la précédente : sans cela, les premières barres seraient invisibles.
- **Barres.** L'étude donne des plages, pas des nombres exacts. En exploitation, le coût va de 29 à plus de 1 500 fois le coût initial.
- **Interprétation.** Le sens est net : plus on attend, plus c'est cher. La valeur exacte dépend du projet.

Le résultat n'est pas universel. En 2016, Tim Menzies et ses collègues ont étudié 171 projets de logiciels sans y retrouver cette hausse. Elle est forte quand corriger veut dire démonter, refondre ou réinstaller.

Pour faire un calcul, on choisit un **modèle** : le coût est multiplié par un même facteur $k$ à chaque phase. Si $C_1$ est le coût en phase 1, le coût en phase $n$ vaut :

$$C_n = C_1 \times k^{\,n-1}$$

**Ce que cela représente.**

- **Données.** $C_1$ et $C_n$ sont des coûts, en k€. Le facteur $k$ n'a pas d'unité : c'est une hypothèse, à discuter avec l'équipe.
- **Méthode.** On multiplie par $k$ à chaque phase traversée : $C_2 = C_1 \times k$, puis $C_3 = C_2 \times k$.
- **Résultat.** De la phase 1 à la phase 3, on a multiplié deux fois : $C_3 = C_1 \times k^2$. C'est une [suite géométrique](../../mathematiques/fil-1-linearite/suites-limites.md) de raison $k$.
- **Interprétation.** Le coût ne monte pas d'un même montant à chaque phase : il est multiplié.

Dans ce cours, on prend $k = 10$. Corriger en phase 1 demande quatre jours à un prestataire payé 750 € par jour : $C_1 = 4 \times 750 = 3\,000$ €, soit 3 k€. Le modèle donne ensuite :

| Phase où l'on trouve l'erreur | Calcul | Coût | Part du budget de 480 k€ |
|---|---|---|---|
| 1, cadrage | $3$ | 3 k€ | 0,625 % |
| 2, planification | $3 \times 10$ | 30 k€ | 6,25 % |
| 3, réalisation | $3 \times 10^2$ | 300 k€ | 62,5 % |
| 4, après la mise en service | $3 \times 10^3$ | 3 000 k€ | 625 % |

Au-delà du budget, le modèle dit seulement ceci : corriger coûterait plus cher que refaire le projet. Changez `FACTOR` dans ce programme pour voir combien le résultat dépend de l'hypothèse :

```python run
BUDGET = 480   # k€
BASE = 3       # k€, correction en phase 1
FACTOR = 10    # essayez 2, puis 4


def fr(value):
    return f"{value:g}".replace(".", ",")


for phase in range(1, 5):
    cost = BASE * FACTOR ** (phase - 1)
    share = 100 * cost / BUDGET
    print(f"phase {phase} : {cost} k€, soit {fr(share)} % du budget")
```

## Règle 3 : l'équipe grossit, puis se réduit

Cette règle évite deux gaspillages :

- **Tout le monde dès le premier jour.** On paie des installateurs alors qu'il n'y a rien à installer.
- **Personne ne sort.** Le bureau d'études reste rattaché au projet alors que les plans sont terminés.

L'effectif suit donc une courbe en cloche : une petite équipe au cadrage, l'équipe complète en réalisation, presque plus personne à la clôture. On écrit à l'avance qui entre et qui sort : c'est la **ligne de vie** de l'équipe.

![Ligne de vie de l'équipe du projet Technoplast, phase par phase : en phase 1 la direction, le chef de projet, l'ingénieur méthodes et le contrôleur de gestion ; la phase 2 ajoute planificateurs, acheteurs, bureau d'études et prestataire WMS ; la phase 3 entre conducteurs de travaux, formateurs et opérateurs pilotes, et sort le bureau d'études ; la phase 4 entre l'équipe d'exploitation et sort presque tout le monde, il reste le chef de projet et le contrôleur de gestion](img/cycle-de-vie-ligne-de-vie.svg)

**Sur le schéma.**

- **Lecture.** De gauche à droite, phase par phase : les entrées, puis les sorties.
- **Interprétation.** À chaque passage de phase, on nomme par écrit les arrivants et les partants. Sinon, personne ne sort.

On mesure le travail en **personnes-mois** : une personne pendant un mois. Si la phase $i$ dure $d_i$ mois avec $n_i$ personnes, la **charge** du projet est la somme des charges des phases :

$$Q = \sum_i d_i \times n_i$$

Le signe $\sum$ veut dire « additionner pour toutes les phases ». Exemple : 2 mois à 3 personnes, puis 4 mois à 5 personnes. La charge vaut $2 \times 3 + 4 \times 5 = 26$ personnes-mois.

Sur un graphe de l'effectif en fonction du temps, la charge est l'aire sous la courbe. Multipliée par le coût d'une personne-mois, elle donne le coût de l'équipe.

Pour un travail plus court, on compte en **jours-hommes** : une personne pendant un jour. Un mois compte environ 20 jours travaillés, donc une personne-mois vaut environ 20 jours-hommes.

## Règle 4 : le budget engagé dit ce qu'il reste à décider

Cette règle évite de croire que l'on peut toujours revenir en arrière. Le **budget engagé** est l'argent déjà dépensé, ou promis par contrat. Il se distingue du **budget décaissé**, l'argent réellement sorti du compte. Une commande signée en mars et payée en mai est engagée dès mars, décaissée en mai.

Dans ce cours, on simplifie : à un jalon, les phases terminées sont engagées en entier, les suivantes pas du tout.

Notons $b_i$ le budget de la phase $i$. Au jalon qui ferme la phase $k$, le budget engagé vaut :

$$E_k = b_1 + b_2 + \dots + b_k$$

**Ce que cela représente.**

- **Données.** Au plan approuvé, les phases 1 et 2 sont terminées. Elles ont coûté 75 et 60 k€, sur un budget total $B = 480$ k€.
- **Résultat.** $E_2 = 75 + 60 = 135$ k€. Il reste $B - E_2 = 480 - 135 = 345$ k€ à décider.
- **Interprétation.** Le budget engagé ne mesure pas l'avancement du travail. Pour comparer l'argent et le travail fait, il faut la [valeur acquise](../fil-4-pilotage/evm.md).

## Règle 5 : comparer des options avec leur coût espéré

Cette règle évite de choisir l'option la moins chère « si tout va bien ». Chaque option a un **coût certain** $c$, payé dans tous les cas. Elle a parfois aussi un **aléa** : un événement qui arrive avec la probabilité $p$ et ajoute alors un coût $I$. Le **coût espéré** de l'option vaut :

$$E = c + p \times I$$

**Ce que cela représente.**

- **Données.** Une option coûte 10 k€, avec une chance sur cinq de payer 40 k€ de plus : $c = 10$, $p = 0{,}2$ et $I = 40$.
- **Résultat.** $E = 10 + 0{,}2 \times 40 = 18$ k€.
- **Interprétation.** C'est le coût moyen si l'on prenait la même décision un grand nombre de fois.

On ne paiera jamais 18 k€ : ce sera 10 ou 50. Si 50 k€ mettent l'entreprise en danger, le coût espéré ne suffit pas pour choisir.

Une option a parfois plus de deux issues. On dessine alors un arbre : on multiplie les probabilités le long de chaque branche, puis on ajoute au coût certain la probabilité de chaque issue multipliée par son coût. L'exercice 4 le montre.

::: demonstration Le coût espéré d'une option

**Données.** Une option de coût certain $c$. Un aléa de probabilité $p$, qui ajoute un coût $I$. On note $X$ le coût réel de l'option.

**On cherche.** L'espérance de $X$, notée $E$.

**Raisonnement.** Démonstration directe. L'espérance est la moyenne des valeurs possibles, pondérées par leurs probabilités.

**Étape 1, trouver les valeurs possibles.** L'aléa arrive avec la probabilité $p$, et $X$ vaut alors $c + I$. Sinon, avec la probabilité $1 - p$, $X$ vaut $c$.

**Étape 2, écrire la moyenne pondérée.** On multiplie chaque valeur par sa probabilité, puis on additionne :

$$E = (1 - p) \times c + p \times (c + I)$$

**Étape 3, développer.** On distribue chaque produit :

$$E = c - p\,c + p\,c + p\,I$$

**Étape 4, simplifier.** Les termes $-p\,c$ et $p\,c$ s'annulent :

$$E = c + p\,I$$

**Conclusion.** Le coût espéré est le coût certain, plus la probabilité de l'aléa multipliée par son coût. Il est en k€, comme $c$ et $I$.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « Espérance d'une variable aléatoire »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple dans le projet Technoplast |
|---|---|---|
| Projet | effort unique, daté, avec un budget et un livrable | nouvelle chaîne logistique, 480 k€, 11 mois |
| Programme | projets liés, coordonnés pour un bénéfice commun | « Excellence logistique », 3 projets |
| Portefeuille | projets et programmes entre lesquels la direction arbitre | logistique, site web, atelier d'usinage |
| Phase | durée de travail, avec une équipe et un budget | cadrage, de M0 à M3, 75 k€ |
| Jalon | point de décision : date, critères, issue | GO / NO-GO à M3 |
| Livrable | objet produit, que l'on remet et que l'on relit | dossier de cadrage signé |
| Sponsor | membre de la direction qui porte le projet et arbitre | la directrice générale |
| Bascule | passage de l'ancien fonctionnement au nouveau | mise en service à M10 |
| $T$ | taux de jalons tenus, sans unité | 4 jalons sur 4 |
| $C_n$, $k$ | coût de correction en phase $n$ (k€), facteur par phase | $C_3 = 300$ k€ avec $k = 10$ |
| $Q$ | charge, en personnes-mois | 79 personnes-mois |
| $E_k$ | budget engagé au jalon $k$, en k€ | $E_2 = 135$ k€ |
| $E$ | coût espéré d'une option, en k€ | exercices 4, 6 et 7 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cycle de vie<br/>4 phases, jalons, décisions"] --> V["Cycle en V<br/>prouver chaque niveau"]
    C --> W["Waterfall et chemin critique<br/>ordonner la phase 3"]
    W --> G["PRINCE2 · Stage-Gate<br/>gouverner par étapes"]
```

Le cycle de vie est le premier maillon du fil prédictif : définir avant de faire, puis contrôler ce qui est défini. Les maillons suivants remplissent ce cadre.

- **[Cycle en V](cycle-en-v.md).** Il relie chaque niveau de description à l'essai qui le vérifie.
- **[Waterfall et chemin critique](waterfall-chemin-critique.md).** Ils découpent la phase 3 en tâches, pour trouver celles qui fixent la date de fin.
- **[PRINCE2](prince2.md) et [Stage-Gate](stage-gate.md).** Ils transforment les jalons en étapes contrôlées par un comité.

# Exemple travaillé

Technoplast est une entreprise industrielle inventée de 120 salariés. Elle manque de certaines pièces et en stocke trop d'autres. Sa logistique coûte 14 % du chiffre d'affaires, contre 9 % chez ses concurrents. La direction lance une nouvelle chaîne logistique, confiée à Laurence Ferreira.

**Étape 1, le cadrage (M0 → M3).** Laurence Ferreira fait relever les flux, les stocks et les transporteurs, puis chiffrer trois scénarios. Le magasinier chef relit le dossier et voit que le modèle de stock oublie les pics saisonniers. La correction prend quatre jours à un prestataire, soit 3 k€, dans le budget de la phase.

Au jalon de M3, la direction dit GO au scénario B : nouvel entrepôt, WMS et contrats de transport renégociés, pour 480 k€. Le budget engagé est encore faible :

$$\frac{E_1}{B} = \frac{75}{480} \approx 0{,}156$$

Seuls 15,6 % du budget sont engagés : changer d'avis coûte encore peu.

**Étape 2, la planification (M3 → M5).** Le travail est découpé en cinq lots : rayonnages, WMS, transporteurs, formation, bascule. Une liste décrit les dix risques principaux. Au jalon « plan approuvé » :

$$\frac{E_2}{B} = \frac{75 + 60}{480} = \frac{135}{480} \approx 0{,}281$$

Le comité de pilotage promet une bascule à M10.

**Étape 3, la réalisation (M5 → M10).** L'équipe fait le point chaque semaine sur trois chiffres : jalons, budget, risques. En M7, la commission de sécurité exige des portes coupe-feu : 18 k€ de plus. Le comité regroupe des sessions de formation et gagne 11 k€. L'écart est la différence :

$$18 - 11 = 7 \text{ k€}$$

Le coût final sera de $480 + 7 = 487$ k€, soit $7/480 \approx 1{,}5$ % de plus que prévu. La bascule a lieu à M10, en un week-end.

**Étape 4, la clôture (M10 → M11).** Le magasinier chef réceptionne l'installation et l'équipe d'exploitation prend la main. Le bilan compare le prévu et le réel : coût plus élevé de 1,5 %, quatre jalons tenus sur quatre. Il contient trois leçons, dont celle-ci : toujours tester un modèle de stock sur les pics saisonniers.

**Étape 5, la charge de l'équipe.** L'effectif a été relevé chaque mois. Il compte aussi des salariés prêtés par leur service, qui continue de les payer : leur salaire n'est pas dans les 480 k€.

| Mois | M0 | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Personnes | 1 | 2 | 3 | 5 | 8 | 11 | 12 | 12 | 10 | 9 | 4 | 2 |

![Graphe exact de l'effectif du projet mois par mois : la courbe bleue monte de 1 personne en M0 à un pic de 12 en M6 et M7 au cœur de la réalisation, puis retombe à 4 en M10 et 2 en M11 ; les jalons GO / NO-GO, plan approuvé et bascule sont marqués sur l'axe du temps](img/cycle-de-vie-graphe-charge.svg)

**Sur le graphe.**

- **Charge.** Chaque relevé compte pour un mois. On additionne les trimestres : $6 + 24 + 34 + 15 = 79$ personnes-mois.
- **Moyenne.** $79/12 \approx 6{,}6$ personnes. Le pic, 12 personnes, vaut environ 1,8 fois la moyenne.
- **Interprétation.** La courbe est bien en cloche. Après la bascule, l'effectif passe de 9 à 4, puis à 2 : les membres de l'équipe sont rendus à leurs services.

# Pièges classiques

> **Piège classique** : franchir un jalon parce que la date est passée.
>
> **Copie fautive.** « Nous sommes à M3, donc le cadrage est fini : GO. » Personne n'a relu le dossier.
>
> **Diagnostic.** L'erreur du modèle de stock passe en phase 3. Avec l'hypothèse $k = 10$, la corriger coûte 300 k€ au lieu de 3.
>
> **Correction.** On demande « quel livrable le prouve, et qui l'a relu ? ». Sans réponse claire, on fixe une nouvelle date de jalon et on annonce son coût.

> **Piège n°2** : garder l'équipe complète du début à la fin.
>
> **Copie fautive.** « 12 personnes pendant les 12 mois relevés, c'est plus simple » : $12 \times 12 = 144$ personnes-mois.
>
> **Diagnostic.** Le projet en demande 79. On en paie 65 de trop, soit $65/79 \approx 82$ % de plus.
>
> **Correction.** On écrit la ligne de vie phase par phase, puis on trace l'effectif. Une courbe qui reste plate après la bascule montre des personnes sans rôle.

> **Piège n°3** : sauter la clôture parce que l'équipe part sur le projet suivant.
>
> **Copie fautive.** « L'installation marche, le projet est fini. »
>
> **Diagnostic.** Les leçons ne sont pas écrites. Le projet suivant refait l'erreur et la trouve en phase 2 : 30 k€.
>
> **Correction.** On inscrit le jalon « bilan signé » dans le planning dès le départ. Trois jours de bilan, avec un animateur payé 750 € par jour, coûtent 2,25 k€.

> **Piège n°4** : prendre la règle du 1-10-100 pour une loi.
>
> **Copie fautive.** « Cette erreur coûtera exactement 100 fois plus cher en phase 3. »
>
> **Diagnostic.** Les mesures de la NASA vont de 7 à 16 en fabrication, et l'étude de 171 projets de logiciels ne retrouve pas la hausse.
>
> **Correction.** On écrit « avec l'hypothèse $k = 10$ », puis on refait le calcul avec un facteur plus petit. Si la décision change, on le dit.

> **Piège n°5** : lire l'avancement du travail dans le budget.
>
> **Copie fautive.** « Nous avons dépensé 340 k€ sur 480 : le projet est fait à 71 %. »
>
> **Diagnostic.** Dépenser n'est pas produire. Ici, deux lots sur cinq seulement sont terminés.
>
> **Correction.** On regarde les livrables acceptés. La [valeur acquise](../fil-4-pilotage/evm.md) donne ensuite la mesure exacte.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le taux de jalons tenus d'une cellule de soudage

**Difficulté : 1/5**

La rénovation d'une cellule de soudage compte cinq jalons, tous franchis. Voici leurs dates, en numéros de semaine :

| Jalon | Prévu | Réel |
|---|---|---|
| GO / NO-GO | S6 | S6 |
| Plan approuvé | S12 | S14 |
| Commande du robot | S16 | S16 |
| Réception de la cellule | S30 | S30 |
| Bilan signé | S34 | S35 |

1. Calculer le retard de chaque jalon, en semaines.
2. Calculer le taux de jalons tenus, en pourcentage.
3. Le retard du plan approuvé a-t-il décalé la réception ? Justifier avec une date du tableau.

**Solution**

1. Le retard est la date réelle moins la date prévue : 0, puis $14 - 12 = 2$, puis 0, 0 et $35 - 34 = 1$ semaine.

2. Trois jalons sur cinq sont à l'heure : $T = 3/5 = 0{,}6$, soit 60 %.

3. Non : la réception tombe à S30, comme prévu. La commande du robot est partie à l'heure, à S16.

![Exercice 1, frise exacte des cinq jalons de S0 à S36 : losanges creux aux dates prévues (S6, S12, S16, S30, S34), losanges pleins aux dates réelles ; GO, commande et réception verts (tenus), plan approuvé orange à S14 (+2 semaines) et bilan orange à S35 (+1 semaine) ; taux de jalons tenus 3 / 5 = 60 %](img/cycle-de-vie-jalons-tenus.svg)

**Sur le graphe.**

- **Losanges verts.** Le GO, la commande et la réception tombent sur leur date prévue.
- **Losanges orange.** Le plan approuvé glisse de deux semaines, le bilan d'une.
- **Interprétation.** Un taux de 60 % ne dit pas tout. Ici, les jalons en retard sont des documents : aucun n'a retardé la mise en service.

## Exercice 2 — Reconnaître phases, jalons et livrables

**Difficulté : 2/5**

Le projet « magasin d'outillage » d'une usine va de la semaine S1 à la semaine S33. On relève :

- l'étude de faisabilité et le chiffrage, de S1 à S9 ;
- la décision GO / NO-GO, à S9 ;
- la préparation du plan d'implantation, de S9 à S14 ;
- le plan d'implantation, remis et approuvé à S14 ;
- les travaux, de S14 à S30 ;
- la réception du magasin par le magasinier chef, à S30 ;
- le document de bilan, préparé à partir de S30 et signé à S33.

1. Donner la durée de chacune des quatre phases, en semaines.
2. Citer un élément de la liste qui est un jalon, et deux qui sont des livrables.
3. La direction propose de dire GO à S7, avant la fin de l'étude. Quelle part de l'étude serait supprimée, en pourcentage ?
4. Que lui répondre, en une phrase ?

**Solution**

1. Une durée est la différence entre deux dates : $9 - 1 = 8$, $14 - 9 = 5$, $30 - 14 = 16$ et $33 - 30 = 3$ semaines. Contrôle : $8 + 5 + 16 + 3 = 32$, et $33 - 1 = 32$.

2. La décision GO / NO-GO est un jalon ; la réception aussi. Le plan d'implantation et le document de bilan sont des livrables. Leur approbation ou leur signature est un jalon.

3. On supprimerait $9 - 7 = 2$ semaines sur 8, soit $2/8 = 25$ % de l'étude.

4. « On garde S9, ou on fixe ensemble un nouveau périmètre d'étude qui tient en six semaines ; on ne dit pas GO sur un dossier incomplet. »

![Correction de l'exercice 2 : les quatre phases en bandes bleues sur 32 semaines (8 + 5 + 16 + 3), jalons violets GO / NO-GO à S9, plan approuvé à S14, réception à S30 et bilan à S33](img/cycle-de-vie-ex1-phases.svg)

**Sur le graphe.**

- **Bandes.** Leurs largeurs suivent les durées : 8, 5, 16 et 3 semaines.
- **Losanges.** Un jalon n'a pas de largeur : c'est un instant.
- **Interprétation.** Les travaux occupent la moitié du projet, 16 semaines sur 32. L'étude qui les prépare en vaut un quart.

## Exercice 3 — Ce qu'il reste à décider à chaque jalon

**Difficulté : 3/5**

Le projet Technoplast a un budget de 480 k€, réparti en 75, 60, 315 et 30 k€ sur les quatre phases.

1. Calculer le budget engagé à chacun des quatre jalons, en k€, puis en pourcentage du budget.
2. Quelle somme reste-t-il à décider au jalon « plan approuvé » ?
3. On compare un arrêt au GO / NO-GO et un arrêt à la bascule. Combien de fois le second fait-il perdre plus d'argent ?

**Solution**

1. On ajoute une phase à chaque jalon :

| Jalon | Budget engagé | Part du budget |
|---|---|---|
| GO / NO-GO | 75 k€ | 15,6 % |
| Plan approuvé | $75 + 60 = 135$ k€ | 28,1 % |
| Bascule | $135 + 315 = 450$ k€ | 93,8 % |
| Bilan | $450 + 30 = 480$ k€ | 100 % |

2. Il reste $480 - 135 = 345$ k€ à décider, soit 71,9 % du budget.

3. L'arrêt à la bascule fait perdre 450 k€, l'arrêt au GO / NO-GO 75 k€ : $450/75 = 6$ fois plus.

Ce programme refait le tableau. Remplacez les montants par ceux d'un autre projet :

```python run
phases = {"GO / NO-GO": 75, "plan approuvé": 60,
          "bascule": 315, "bilan": 30}   # k€
budget = sum(phases.values())
engaged = 0
for milestone, amount in phases.items():
    engaged += amount
    share = f"{100 * engaged / budget:.1f}".replace(".", ",")
    print(f"{milestone} : {engaged} k€ engagés, soit {share} %, "
          f"reste {budget - engaged} k€")
```

![Correction de l'exercice 3 : barres bleues des budgets de phase (75, 60, 315, 30 k€) et ligne orange du budget engagé cumulé aux jalons (75 k€ soit 15,6 %, 135 k€ soit 28,1 %, 450 k€ soit 93,8 %, 480 k€ soit 100 %)](img/cycle-de-vie-ex2-budget.svg)

**Sur le graphe.**

- **Ligne orange.** Elle passe de 135 à 450 k€ entre le plan approuvé et la bascule.
- **Phase 3.** Elle engage à elle seule $315/480 \approx 65{,}6$ % du budget.
- **Interprétation.** Un comité qui veut garder le choix décide avant la montée, donc au plus tard au jalon « plan approuvé ».

## Exercice 4 — Faut-il payer une revue de besoin ?

**Difficulté : 3/5**

Avant le GO, l'ingénieur méthodes de Technoplast estime à 0,3 la probabilité que le besoin contienne une erreur. Elle coûte 3 k€ si on la trouve en phase 1, et 300 k€ si on la découvre en phase 3, avec l'hypothèse $k = 10$.

On peut payer une revue de besoin en phase 1, avec deux utilisateurs extérieurs. Elle coûte 6 k€ et trouve l'erreur, si elle existe, dans 80 % des cas.

1. Calculer le coût espéré sans revue, si l'erreur est toujours découverte en phase 3.
2. Calculer le coût espéré avec la revue.
3. On n'est pas sûr des 300 k€. À partir de quel coût de correction en phase 3 la revue est-elle rentable ?
4. D'après la NASA, corriger en fabrication coûte 7 à 16 fois le coût initial. Le résultat de la question 3 est-il atteint sur toute cette plage ?

**Solution**

1. **Sans revue.** $0{,}3 \times 300 = 90$ k€.

2. **Avec revue.** La revue coûte toujours 6 k€. Trois issues sont ensuite possibles, dessinées dans l'arbre sous la solution :

   - Il n'y a pas d'erreur : rien à corriger, 0 k€.
   - L'erreur existe et on la trouve : $0{,}3 \times 0{,}8 \times 3 = 0{,}72$ k€.
   - L'erreur existe et on la manque : $0{,}3 \times 0{,}2 \times 300 = 18$ k€.

   Le total vaut $6 + 0{,}72 + 18 = 24{,}72$ k€, soit 65,28 k€ de moins.

3. **Seuil.** On note $C_3$ le coût de correction en phase 3. Sans revue, le coût espéré est $0{,}3\,C_3$. Avec la revue, il vaut $6 + 0{,}72 + 0{,}06\,C_3$.

   Les deux sont égaux quand $6{,}72 = 0{,}24\,C_3$, donc pour $C_3 = 6{,}72/0{,}24 = 28$ k€. Au-delà, la revue est rentable. La démonstration donne la formule générale.

4. **Plage de la NASA.** Elle donne de $7 \times 3 = 21$ à $16 \times 3 = 48$ k€. Le seuil de 28 k€ est dedans : la revue est rentable dans le haut de la plage, pas dans le bas.

   À 21 k€, la revue fait perdre 1,68 k€ ; à 48 k€, elle fait gagner 4,8 k€. On la paie donc, mais en sachant que le gain n'est pas garanti.

```mermaid
flowchart LR
    R["Revue<br/>6 k€ payés"] -->|"0,7"| N["Pas d'erreur<br/>0 k€ de plus"]
    R -->|"0,3"| E["Erreur dans<br/>le besoin"]
    E -->|"0,8"| T["Trouvée en phase 1<br/>3 k€ de plus"]
    E -->|"0,2"| M["Manquée, vue en phase 3<br/>300 k€ de plus"]
```

**Sur le schéma.**

- **Nombres sur les flèches.** Des probabilités. Celles qui partent d'une même case ont pour somme 1.
- **Trois issues.** Pas d'erreur : $0{,}7$. Trouvée : $0{,}3 \times 0{,}8 = 0{,}24$. Manquée : $0{,}3 \times 0{,}2 = 0{,}06$. La somme vaut bien 1.
- **Interprétation.** L'issue la plus chère n'arrive que 6 fois sur 100, mais elle pèse 18 k€ sur un total de 24,72.

::: demonstration

**Données.** Probabilité de l'erreur $p$, coût en phase 1 $C_1$, coût en phase 3 $C_3$, coût de la revue $c$, taux de détection $d$ ; $p$ et $d$ ne sont pas nuls.

**On cherche.** Le coût $C_3$ à partir duquel la revue est rentable.

**Raisonnement.** Démonstration directe. On écrit les deux coûts espérés, puis on cherche quand le second est le plus petit.

**Étape 1, sans revue.** L'erreur existe avec la probabilité $p$ et coûte $C_3$ :

$$E_0 = p\,C_3$$

**Étape 2, avec la revue.** L'erreur est trouvée avec la probabilité $p\,d$, manquée avec la probabilité $p\,(1 - d)$ :

$$E_r = c + p\,d\,C_1 + p\,(1 - d)\,C_3$$

**Étape 3, comparer.** La revue est rentable quand $E_r$ ne dépasse pas $E_0$ :

:::: calcul Le coût de phase 3 à partir duquel la revue est rentable

- [2] On part de la comparaison des deux coûts :

  $$c + p\,d\,C_1 + p\,(1 - d)\,C_3 \leq p\,C_3$$

- [4] On développe le produit du membre de gauche :

  $$c + p\,d\,C_1 + p\,C_3 - p\,d\,C_3 \leq p\,C_3$$

- [4] On retire $p\,C_3$ aux deux membres :

  $$c + p\,d\,C_1 - p\,d\,C_3 \leq 0$$

- [3] On ajoute $p\,d\,C_3$ aux deux membres :

  $$c + p\,d\,C_1 \leq p\,d\,C_3$$

- [3] On divise par $p\,d$, qui est positif : le sens de l'inégalité ne change pas.

  $$\frac{c}{p\,d} + C_1 \leq C_3$$

- [1] Résultat :

  $$C_3 \geq C_1 + \frac{c}{p\,d}$$

::::

**Étape 4, remplacer par les valeurs.** Avec $C_1 = 3$, $c = 6$, $p = 0{,}3$ et $d = 0{,}8$ :

$$C_1 + \frac{c}{p\,d} = 3 + \frac{6}{0{,}24} = 3 + 25 = 28$$

**Conclusion.** La revue est rentable dès que corriger en phase 3 coûte au moins 28 k€, soit 9,3 fois le coût en phase 1.

:::

```python run
P, DETECTION = 0.3, 0.8          # probabilités
EARLY, REVIEW = 3.0, 6.0         # k€


def fr(value):
    return f"{value:.2f}".replace(".", ",")


for late in (21, 28, 48, 300):   # k€, coût en phase 3
    without = P * late
    missed = P * (1 - DETECTION) * late
    with_review = REVIEW + P * DETECTION * EARLY + missed
    print(f"phase 3 à {late} k€ : sans revue {fr(without)}, "
          f"avec revue {fr(with_review)}")
```

![Exercice 4, graphe exact du coût espéré en k€ en fonction du coût de correction en phase 3, de 0 à 60 k€ : droite rouge sans revue, 0,3 fois le coût ; droite bleue avec revue, 6,72 plus 0,06 fois le coût ; croisement violet à 28 k€, pour 8,4 k€ ; bande grise de 21 à 48 k€, plage de la NASA](img/cycle-de-vie-revue-besoin.svg)

**Sur le graphe.**

- **Droite rouge.** Sans revue, le coût espéré vaut 0,3 fois le coût de l'erreur.
- **Droite bleue.** Elle part de $6 + 0{,}72 = 6{,}72$ k€, puis monte cinq fois moins vite : 0,06 fois le coût de l'erreur.
- **Croisement.** À 28 k€, les deux choix se valent : 8,4 k€ chacun.
- **Interprétation.** La revue est une assurance. Avec $k = 10$, elle est très rentable ; avec les mesures de la NASA, elle l'est souvent, mais pas toujours. Présenter les deux calculs évite de vendre une certitude.

## Exercice 5 — Ce que coûte une équipe qui ne se réduit pas

**Difficulté : 4/5**

Un projet de cellule d'usinage dure 11 mois. Le chef de projet écrit la ligne de vie de l'équipe :

| Phase | Durée (mois) | Effectif |
|---|---|---|
| 1, cadrage | 2 | 2 |
| 2, planification | 2 | 5 |
| 3, réalisation | 6 | 9 |
| 4, clôture | 1 | 3 |

Une personne coûte 5 k€ par mois. Le directeur propose d'affecter les 9 personnes du pic pendant les 11 mois, « pour faire simple ».

1. Calculer la charge de la ligne de vie, en personnes-mois, puis son coût en k€.
2. Calculer la charge et le coût de l'équipe constante de 9 personnes.
3. Quelle part du temps de l'équipe constante est vraiment utile, en pourcentage ?
4. Dans la ligne de vie, 2 des 9 personnes de la phase 3 viennent du bureau d'études. Leurs plans sont terminés après 2 mois, mais le tableau les compte jusqu'à la fin de la phase : leur sortie a été oubliée. Combien coûte cet oubli, et quelle est la charge du projet une fois le tableau corrigé ?

**Solution**

1. **Ligne de vie.** $Q = 2 \times 2 + 2 \times 5 + 6 \times 9 + 1 \times 3 = 4 + 10 + 54 + 3 = 71$ personnes-mois. Le coût vaut $71 \times 5 = 355$ k€.

2. **Équipe constante.** $9 \times 11 = 99$ personnes-mois, soit $99 \times 5 = 495$ k€. C'est 140 k€ de plus, soit $140/355 \approx 39{,}4$ %.

3. **Part utile.** $71/99 \approx 71{,}7$ %. Plus d'un quart du temps payé ne sert à rien.

4. **Sortie oubliée.** Il reste $6 - 2 = 4$ mois à 2 personnes, donc 8 personnes-mois : $8 \times 5 = 40$ k€.

   Le calcul de la question 1 suivait le tableau, oubli compris. Une fois le tableau corrigé, la charge descend à $71 - 8 = 63$ personnes-mois, soit 315 k€.

![Exercice 5, graphe exact de l'effectif en personnes en fonction du mois, de M0 à M11 : marches bleues de la cloche (2, 5, 9 puis 3 personnes), aire de 71 personnes-mois ; tirets rouges du plateau à 9 personnes, aire de 99 personnes-mois ; zone orange entre les deux, 28 personnes-mois soit 140 k€ ; bande violette de M6 à M10, 2 personnes du bureau d'études restées, 40 k€](img/cycle-de-vie-plateau.svg)

**Sur le graphe.**

- **Marches bleues.** L'aire sous les marches est la charge : 71 personnes-mois.
- **Zone orange.** 28 personnes-mois payées sans travail à faire.
- **Bande violette.** Le bureau d'études resté de M6 à M10 : 40 k€.
- **Interprétation.** Chaque date d'entrée et de sortie vaut de l'argent. On l'écrit dans la ligne de vie, puis on la fait respecter.

## Exercice 6 — Trois options à la porte GO / NO-GO

**Difficulté : 4/5**

Au jalon de M3, l'étude de Technoplast révèle un risque : le seul prestataire WMS disponible est surchargé. Trois options sont possibles.

- **Option A, GO immédiat.** Avec une probabilité de 0,45, le prestataire est en retard : 90 k€ et 3 mois de plus.
- **Option B, recadrer.** On prépare un WMS de secours, pour 25 k€ certains. La probabilité du retard tombe à 0,05, avec les mêmes conséquences.
- **Option C, NO-GO.** On arrête, ce qui coûte 45 k€ d'indemnités, et le projet ne rapporte rien.

![Situation de décision de l'exercice 6 : le jalon GO / NO-GO de M3 ouvre trois portes ; option A, GO immédiat avec un risque à p = 0,45 de +90 k€ et +3 mois ; option B, recadrer pour +25 k€ certains avec un risque résiduel p = 0,05 ; option C, NO-GO avec 45 k€ de dédits](img/cycle-de-vie-ex3-decision.svg)

1. Calculer le coût espéré, en k€, des options A, B et C.
2. Calculer le retard espéré, en mois, des options A et B.
3. La probabilité de 0,45 est une estimation. À partir de quelle valeur l'option B coûte-t-elle moins cher que l'option A ?
4. Recommander une option, avec une condition à respecter.

**Solution**

1. On applique $E = c + p\,I$ à chaque option :

$$E_A = 0 + 0{,}45 \times 90 = 40{,}5 \text{ k€}$$

Pour B, il y a un coût certain :

$$E_B = 25 + 0{,}05 \times 90 = 29{,}5 \text{ k€}$$

Pour C, le coût est certain : 45 k€.

2. Le retard se calcule de la même façon : $0{,}45 \times 3 = 1{,}35$ mois pour A, $0{,}05 \times 3 = 0{,}15$ mois pour B.

3. L'option A coûte $90\,p$. Elle dépasse les 29,5 k€ de B quand $p$ est supérieur à $29{,}5/90 \approx 0{,}33$. L'estimation peut donc baisser d'un quart sans changer le choix.

4. **Option B.** Elle coûte 11 k€ de moins que A en moyenne, et réduit le retard espéré. Condition : fixer tout de suite un nouveau jalon à M4, et un plafond de 25 k€ pour l'étude de secours.

![Correction de l'exercice 6 : coût espéré de 40,5 k€ pour l'option A, 29,5 k€ pour la B et 45 k€ pour la C ; retard espéré de 1,35 mois pour A, 0,15 mois pour B et projet annulé pour C](img/cycle-de-vie-ex3-couts.svg)

**Sur le graphe.**

- **À gauche.** B a le coût espéré le plus bas.
- **À droite.** B a aussi le retard espéré le plus court. C n'a pas de retard, puisque le projet est abandonné.
- **Interprétation.** Le pire cas compte aussi : avec B, on paie au plus $25 + 90 = 115$ k€, mais une fois sur vingt. Avec A, on paie 90 k€ presque une fois sur deux.

## Exercice 7 — Rattraper un mois au jalon « plan approuvé » (exercice pivot : décision)

**Difficulté : 5/5**

Au jalon de M5, le planning de Technoplast montre une bascule à M11. La direction l'attend à M10, et un mois de retard coûte 20 k€. Trois tâches restent :

- **R, pose des rayonnages** : 4 mois, à partir de M5 ;
- **P, réglage du WMS** : 3 mois, à partir de M5 ;
- **E, essais et formation** : 2 mois, après la fin de R et de P.

Le comité de pilotage a trois options :

- **Option A, accepter.** On bascule à M11.
- **Option B, chevaucher.** On commence E un mois avant la fin de R, zone par zone. Avec une probabilité $p = 0{,}3$, il faut reprendre une zone : 40 k€ et un demi-mois de retard.
- **Option C, renforcer.** Deux poseurs de plus pendant 3 mois, à 6 k€ par personne et par mois, ramènent R à 3 mois.

1. Trouver la date de bascule de chaque option, sans aléa.
2. Calculer le coût espéré de chaque option, en k€.
3. Jusqu'à quelle probabilité $p$ l'option B reste-t-elle la moins chère ?
4. Quelle décision proposer au comité ?

![Exercice 7 : réseau des tâches restantes à partir du jalon de M5, à l'échelle des mois : R, pose des rayonnages, 4 mois (M5 → M9) ; P, paramétrage du WMS, 3 mois (M5 → M8) ; E, essais intégrés, 2 mois après R et P (M9 → M11) ; chemin critique R → E en rouge, marge de 1 mois sur P ; bascule attendue M10 en tirets verts](img/cycle-de-vie-rattrapage-reseau.svg)

**Rappel.** [Waterfall et chemin critique](waterfall-chemin-critique.md) : le chemin critique est la plus longue suite de tâches qui dépendent l'une de l'autre. Il fixe la date de fin.

**Solution**

1. **Dates.** Sans changement, la suite R puis E dure $4 + 2 = 6$ mois, la suite P puis E dure 5 mois. La plus longue fixe la fin : M11.

   Raccourcir une suite ne suffit pas : il faut vérifier que l'autre ne devient pas la plus longue. Ici, P puis E dure $3 + 2 = 5$ mois, donc la bascule ne peut pas tomber avant M10.

   - **Option B.** R puis E dure $4 + 2 - 1 = 5$ mois. Les deux suites durent 5 mois : M10.
   - **Option C.** R passe à 3 mois, donc R puis E dure $3 + 2 = 5$ mois. Les deux suites durent 5 mois : M10.

2. **Coûts espérés.** L'option A coûte 20 k€ certains. L'aléa de B coûte $40 + 0{,}5 \times 20 = 50$ k€, donc B coûte $0{,}3 \times 50 = 15$ k€. L'option C coûte $2 \times 3 \times 6 = 36$ k€ certains.

3. **Seuil.** B coûte $50\,p$ et A 20 k€. B est la moins chère tant que $p$ est inférieur à $20/50 = 0{,}4$. L'option C, à 36 k€, n'est jamais la moins chère.

4. **Décision : l'option B.** On contrôle chaque zone posée avant d'y lancer les essais. Si les premières zones montrent plus de 40 % de reprises, on revient à A et on annonce M11.

Ce programme permet d'essayer d'autres durées et d'autres coûts :

```python run
START = 5                        # mois du jalon
R, P_WMS, E = 4, 3, 2            # durées en mois
DELAY_COST = 20                  # k€ par mois de retard
REWORK = 40 + 0.5 * DELAY_COST   # k€, coût de l'aléa de B
PROBABILITY = 0.3


def end(r, overlap=0):
    return START + max(r + E - overlap, P_WMS + E)


print(f"A : bascule M{end(R)}, {DELAY_COST} k€")
print(f"B : bascule M{end(R, overlap=1)}, {PROBABILITY * REWORK:.0f} k€")
print(f"C : bascule M{end(R - 1)}, {2 * 3 * 6} k€")
limit = f"{DELAY_COST / REWORK:.1f}".replace(".", ",")
print(f"B est la moins chère tant que p < {limit}")
```

![Exercice 7, graphe exact du coût espéré en k€ en fonction de la probabilité de reprise p, de 0 à 1 : droite bleue de l'option B, 50 p, de 0 à 50 k€ ; tirets orange de l'option A à 20 k€ ; tirets violets de l'option C à 36 k€ ; point vert à p = 0,3, 15 k€ ; croisement A / B à p = 0,4](img/cycle-de-vie-rattrapage-couts.svg)

**Sur le graphe.**

- **Droite bleue.** Le coût espéré de B monte avec $p$ : 15 k€ pour $p = 0{,}3$.
- **Tirets.** A coûte toujours 20 k€, C toujours 36 k€.
- **Interprétation.** Le choix entre A et B dépend d'un seul nombre, $p$. Mieux vaut le mesurer sur les premières zones que débattre des options.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un responsable annonce : « La date du jalon est passée, donc la phase est terminée. » Vrai ou faux ? Justifiez par une phrase.
2. Un projet a un budget de 200 k€, réparti en 20, 30, 130 et 20 k€ sur quatre phases. Quelle somme reste-t-il à décider à la fin de la phase 2 ?
3. Une erreur coûte 2 k€ en phase 1. Avec l'hypothèse d'un coût multiplié par 5 à chaque phase, combien coûte-t-elle en phase 3 ?
4. Une équipe compte 3 personnes pendant 2 mois, puis 6 personnes pendant 4 mois. Calculez sa charge en personnes-mois.
5. Une option coûte 8 k€, avec une probabilité de 0,1 de payer 50 k€ de plus. Calculez son coût espéré.

**Solution**

1. **Faux : une phase se ferme sur une décision.** Il faut un livrable terminé et relu, qui permet de décider. À revoir : [Règle 1](#regle-1-une-phase-se-ferme-sur-une-decision-pas-sur-une-date).
2. **150 k€.** Les phases 1 et 2 engagent $20 + 30 = 50$ k€, et $200 - 50 = 150$. À revoir : [Règle 4](#regle-4-le-budget-engage-dit-ce-qu-il-reste-a-decider).
3. **50 k€.** On traverse deux phases : $2 \times 5^2 = 50$. À revoir : [Règle 2](#regle-2-une-erreur-trouvee-tard-coute-plus-cher).
4. **30 personnes-mois.** $2 \times 3 + 4 \times 6 = 6 + 24 = 30$. À revoir : [Règle 3](#regle-3-l-equipe-grossit-puis-se-reduit).
5. **13 k€.** $8 + 0{,}1 \times 50 = 13$. À revoir : [Règle 5](#regle-5-comparer-des-options-avec-leur-cout-espere).

## L'essentiel

- Un projet a un résultat unique, un début et une fin, un budget et un livrable.
- Un projet donne un livrable, un programme un bénéfice commun. Le portefeuille sert à choisir où mettre l'argent.
- Cadrer, planifier, réaliser, clore : chaque phase se ferme sur une décision prise avec un livrable relu.
- Le découpage en phases convient quand on sait décrire le résultat. Si le besoin bouge, on livre par petits morceaux.
- Une erreur trouvée tard coûte plus cher. Le facteur $k$ est une hypothèse, pas une loi :
  - $\boldsymbol{C_n = C_1 \times k^{\,n-1}}$
- L'équipe grossit puis se réduit. Sa charge est l'aire sous la courbe de l'effectif :
  - $\boldsymbol{Q = \sum_i d_i \times n_i}$
- Le budget engagé à un jalon est la somme des budgets des phases terminées :
  - $\boldsymbol{E_k = b_1 + b_2 + \dots + b_k}$
- Pour comparer des options, on ajoute au coût certain la probabilité de l'aléa multipliée par son coût :
  - $\boldsymbol{E = c + p \times I}$
- Image mentale : un projet est un couloir avec des portes. On n'ouvre la suivante qu'avec le bon dossier en main.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir si c'est un projet | résultat unique, dates, budget, livrable : il faut les quatre | Ce qui fait un projet |
| Choisir entre phases et petites livraisons | résultat facile à décrire : phases ; besoin qui bouge : livraisons courtes | Quand ce découpage aide |
| Fermer une phase | demander « quel livrable le prouve, et qui l'a relu ? » | Règle 1 |
| Mesurer la tenue des dates | jalons à l'heure ÷ jalons franchis | Règle 1 |
| Estimer le coût d'une erreur tardive | coût en phase 1 × facteur, une fois par phase traversée ; essayer deux facteurs | Règle 2 |
| Chiffrer une équipe | additionner durée × effectif pour chaque phase, puis × coût d'une personne-mois | Règle 3 |
| Savoir ce qu'il reste à décider | budget total − budgets des phases terminées | Règle 4 |
| Comparer des options | coût certain + probabilité de l'aléa × coût de l'aléa | Règle 5 |
| Savoir si une revue est rentable | comparer le coût tardif à : coût précoce + prix de la revue ÷ (probabilité de l'erreur × taux de détection) | Exercice 4 |
| Tester une estimation | chercher la valeur qui rend deux options égales, puis dire si on en est loin | Exercices 6 et 7 |
| Rattraper un retard | raccourcir la plus longue suite de tâches, puis comparer les coûts espérés | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : preuve « Le coût espéré d'une option ».
- [J. Stecklein et al., *Error Cost Escalation Through the Project Life Cycle*, NASA, 2004 (en anglais)](https://ntrs.nasa.gov/citations/20100036670) : plages de coût de la règle 2 et de l'exercice 4.
- [T. Menzies et al., *Are Delayed Issues Harder to Resolve?*, 2016 (en anglais)](https://arxiv.org/abs/1609.04886) : étude de 171 projets de logiciels citée dans la règle 2.

## Vidéos et liens

- [D. Arnold et P. Corbel, Le découpage d'un projet en tâches, université Paris-Saclay et AUNEGe : les quatre temps d'un projet, puis le découpage en lots (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/29318/mod_folder/content/0/GdP-chap-3-lecon-2-cours.pdf)
- [Programme du BUT Génie mécanique et productique, annexe 10 : la ressource R2.09 est page 100 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : jalon, livrable et phase, la différence (YouTube)](https://www.youtube.com/results?search_query=jalon+livrable+phase+projet)
- [Vidéos : projet, programme et portefeuille (YouTube)](https://www.youtube.com/results?search_query=diff%C3%A9rence+projet+programme+portefeuille)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
