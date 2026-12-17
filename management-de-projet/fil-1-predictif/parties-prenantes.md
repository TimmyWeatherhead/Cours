---
id: Timmy-MGT-PRE-PPRE-001
titre: Parties prenantes : qui décide, qui bloque, qui aide
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [transversal, parties-prenantes, communication]
ordre: 7
resume: Identifier exhaustivement les acteurs d'un projet, les classer par pouvoir et intérêt, communiquer au bon rythme et verrouiller qui décide avec un RACI. Ce dernier maillon du fil prédictif traite la première cause d'échec des projets : les gens, pas le planning.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK, domaine « parties prenantes »** · **Vient de** : [PMBOK et domaines de pratique](pmbok.md), [Cycle de vie](cycle-de-vie.md) · **Sert à** : refermer le fil prédictif — le [portefeuille de projets](../fil-4-pilotage/portefeuille.md) et les [approches hybrides](../fil-4-pilotage/hybrides.md) gouvernent à leur tour des parties prenantes
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (communication et organisation du projet) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « parties prenantes »

# Ce que la méthode représente

## Le projet meurt par les gens, pas par le planning

Les maillons précédents ont outillé le « quoi » :

- le [cycle de vie](cycle-de-vie.md) découpe les phases ;
- [Waterfall et le chemin critique](waterfall-chemin-critique.md) les séquencent ;
- [PRINCE2](prince2.md) et [Stage-Gate](stage-gate.md) encadrent les décisions ;
- le [PMBOK](pmbok.md) range tout dans une boîte à outils.

Sur le terrain, pourtant, la première cause d'échec est rarement un planning mal fait. C'est un acteur oublié qui surgit au pire moment.

La refonte d'un atelier de conditionnement peut être propre sur tous les indicateurs (CPI, SPI, jalons) et s'effondrer à la mise en service : une personne jamais invitée en réunion détient l'avis sans lequel la machine ne peut pas démarrer.

Ce maillon traite le domaine « parties prenantes » du PMBOK : qui gagne, qui perd, qui décide, qui bloque, et à quel rythme on parle à chacun.

::: facile
Un bon planning suffit rarement.
Beaucoup de projets échouent à cause des personnes.
Il faut donc connaître toutes les **parties prenantes**.
Ce sont les personnes que le projet touche.
:::

## Le registre : énumérer sans oublier, puis nommer le rôle

Tout commence par une liste, le **registre des parties prenantes**. On la construit avec une règle de fermeture : on énumère jusqu'à ce que la question « qui peut, par la loi ou par le contrat, empêcher la mise en service ? » ne trouve plus de réponse nouvelle.

Pour la refonte de l'atelier, la liste s'arrête à 11 acteurs, chacun porteur d'un rôle :

| Acteur | Rôle | Ce qu'il apporte ou exige |
|---|---|---|
| Direction | décideur | finance l'enveloppe de 1 240 k€, arbitre les écarts |
| Production | contributeur | fixe la cadence, accueillera la ligne |
| Maintenance | contributeur | implantation, énergie, pièces de rechange |
| Achats | contributeur | contrats fournisseurs, délais |
| Ressources humaines | contributeur | formation, postes de travail |
| Fournisseurs | contributeurs | fournissent et installent la ligne |
| HSE (hygiène, sécurité, environnement) | valideur | avis de conformité de la machine, exigé avant la mise en service |
| Qualité | valideur | plan de qualification, exigé avant la production en série |
| CSE (comité social et économique) | influenceur | consultation obligatoire sur l'introduction d'une nouvelle technologie |
| Clients pilotes | influenceurs | adoptent la nouvelle ligne, ou la rejettent |
| Voisinage | subi | subit le bruit et le trafic des camions |

La règle qui sauve les projets : **un rôle manque dans le registre, un blocage apparaît au jalon final**.

Les valideurs (HSE, qualité) sont les plus dangereux à oublier, car leur accord conditionne des jalons. Les acteurs qui subissent le projet (voisinage) le sont presque autant : ils peuvent saisir un tiers dès le premier désagrément.

::: facile
On fait la liste de toutes les parties prenantes.
Cette liste s'appelle le **registre des parties prenantes**.
On note le rôle de chaque personne.
Une personne oubliée peut bloquer le projet à la fin.
:::

## La matrice pouvoir / intérêt : hiérarchiser l'effort

Onze acteurs, mais pas onze relations de même niveau. Un chef de projet dispose d'environ un jour par semaine pour la communication : il doit choisir où le dépenser.

La **matrice pouvoir / intérêt** croise deux axes : le **pouvoir** (décider, bloquer, financer) et l'**intérêt** (le poids du projet dans les préoccupations de l'acteur). Quatre quadrants donnent quatre stratégies.

```mermaid
flowchart TB
    ID["1. Identifier<br/>registre complet : 11 acteurs"] --> CL["2. Classer<br/>matrice pouvoir / intérêt"]
    CL --> CO["3. Communiquer<br/>plan : message, canal, fréquence"]
    CO --> RA["4. Décider<br/>RACI : un seul A par livrable"]
    RA --> OP["5. Traiter les oppositions<br/>qui perd quoi, qui peut bloquer"]
    OP -->|à chaque jalon| CL
```

![Dessin 1 — Matrice pouvoir / intérêt des 11 parties prenantes : direction, production, HSE et qualité en « gérer de près », CSE et clients pilotes en « satisfaire », maintenance, achats, RH et fournisseurs en « tenir informé », voisinage en « surveiller »](img/parties-prenantes-matrice.svg)

**Sur le schéma.**

- **Gérer de près (4).** Direction, production, HSE, qualité : réunions dédiées, associés aux décisions.
- **Satisfaire (2), tenir informé (4), surveiller (1).** CSE et clients pilotes ; maintenance, achats, RH, fournisseurs ; voisinage.
- **Interprétation.** HSE a un intérêt étroit, limité à son domaine, mais un pouvoir de blocage maximal : un fort pouvoir suffit à monter en « gérer de près ».

> **À retenir** : le registre énumère sans oublier, la matrice hiérarchise l'effort, et un valideur oublié coûte plus cher qu'un décideur mal informé.

::: facile
On classe les personnes avec 2 questions.
A-t-elle du **pouvoir** sur le projet ?
A-t-elle de l'**intérêt** pour le projet ?
On s'occupe surtout des personnes qui ont les 2.
:::

# Les règles et les indicateurs

## Un plan de communication chiffré par partie prenante

La matrice classe ; le plan de communication engage. Sans lui, on communique « quand on y pense », c'est-à-dire jamais au bon moment.

La règle : chaque acteur du registre reçoit une ligne avec **message, canal, fréquence, émetteur**, et une fréquence chiffrée, sinon rien ne se mesure. Le projet dure 9 mois, soit 36 semaines et environ 190 jours ouvrés.

| Acteur | Message clé | Canal | Fréquence | Émetteur |
|---|---|---|---|---|
| Direction | écarts de plus de 5 %, décisions | comité de pilotage, compte rendu de 2 pages | mensuelle (9) | chef de projet |
| Production | cadence, arrêts prévus, formation | point de 15 min et tableau | quotidienne (190) | chef de projet |
| HSE | conformité de la machine, preuves | revue de conformité, dossier signé | à chaque livrable (5) | chef de projet |
| Qualité | plan de qualification, essais | revue qualité | à chaque jalon (4) | chef de projet |
| Maintenance | implantation, énergie, pièces | fiche technique et point | deux fois par mois (18) | ingénieur projet |
| Achats | commandes, délais fournisseurs | registre des achats et point | hebdomadaire (36) | chef de projet |
| Ressources humaines | postes, formation | note et réunion | mensuelle (9) | DRH |
| Fournisseurs | spécifications, pénalités, procès-verbaux | réunion technique et écrits | hebdomadaire (36) | achats |
| CSE | emploi, conditions de travail | réunion d'information et compte rendu | aux jalons (3) | direction |
| Clients pilotes | essais, critères d'acceptation | visite et rapport d'essai | à chaque campagne (4) | chef de projet |
| Voisinage | travaux, trafic, horaires | panneau et courrier | à chaque phase (3) | direction |

**Ce que cela représente.**

- **Données.** Les onze fréquences du tableau, sur 9 mois.
- **Méthode.** $N = 9 + 190 + 5 + 4 + 18 + 36 + 9 + 36 + 3 + 4 + 3$.
- **Résultat.** $N = 317$ communications planifiées.
- **Interprétation.** La fréquence suit le quadrant : quotidienne pour la production (« gérer de près »), trois fois en 9 mois pour le voisinage (« surveiller »), jamais l'inverse.

Le choix de l'**émetteur** compte autant que les chiffres. Si tout part du chef de projet, il devient un goulot : la direction parle au CSE, les achats aux fournisseurs, la DRH aux opérateurs.

## Le RACI : un seul A par livrable

Le plan de communication dit à qui l'on parle ; le RACI dit qui décide. Sur chaque livrable, quatre lettres :

- **R** : réalise le livrable ;
- **A** : l'approuve, et il n'y en a qu'un, sinon personne n'approuve ;
- **C** : est consulté avant la décision ;
- **I** : est informé après.

La règle prévient l'échec le plus banal du terrain : le livrable envoyé « à tous pour avis », que personne ne signe, et que chacun croit validé par un autre.

![Dessin 2 — RACI des 8 livrables : le chef de projet réalise 6 livrables, la direction approuve 5, HSE approuve le dossier conformité et le PV de mise en service, qualité approuve le plan de qualification](img/parties-prenantes-raci.svg)

**Ce que cela représente.**

- **Données.** 8 livrables, chacun avec un seul A : la direction en approuve 5, HSE 2, la qualité 1.
- **Méthode.** On compte les approbations : $5 + 2 + 1 = 8$.
- **Résultat.** $8 = 8 \times 1$ : chaque ligne a exactement un approbateur.
- **Interprétation.** HSE approuve les 2 livrables qui conditionnent la mise en service ; une ligne sans A n'a pas de validation opposable, une ligne à deux A n'a plus de décideur.

Le chef de projet réalise 6 livrables sur 8 : son rôle est de monter, rédiger et tenir les délais, pas de tout approuver.

## L'analyse des oppositions : qui perd quoi

Un acteur ne s'oppose jamais « pour rien » : il perd quelque chose. L'analyser avant, c'est désamorcer l'opposition quand elle coûte une conversation, pas des semaines au jalon.

| Acteur | Ce qu'il perd | Réponse du projet |
|---|---|---|
| Production | 3 semaines de ligne à l'arrêt pendant le montage | stocks tampons, fabrication anticipée |
| Opérateurs (par la DRH et le CSE) | postes transformés, nouvelle cadence | plan de formation, 2 postes créés |
| Fournisseur historique | l'entretien de l'ancienne ligne (90 k€ par an) | contrat de maintenance de la nouvelle ligne |
| Voisinage | 12 camions de plus par jour, bruit des essais | horaires inscrits au contrat, panneau d'information |
| Clients pilotes | une campagne d'essais déplacée | priorité sur la première production |

Chaque ligne est une négociation à mener **avant** les travaux. Le fournisseur qui perd 90 k€ par an sans avoir été reçu devient lent sur les pièces ; l'opérateur informé par la rumeur devient un opposant.

## Indicateur : le coût du silencieux qui bloque au jalon final

Voici le chiffre qui fait voter un budget de communication.

Scénario : l'avis de conformité de HSE n'a jamais été demandé ; il n'y a pas de conflit, seulement un silence. On le découvre au jalon de mise en service. Il faut alors 2 semaines d'analyse des risques, 2 semaines de pose de protections et 2 semaines de nouveaux essais : 6 semaines, soit 30 jours ouvrés.

Chaque jour sans la nouvelle ligne coûte la marge qu'elle aurait produite : 2 500 unités de plus par jour, à 7,2 € de marge unitaire.

:::: calcul Le coût du silence de HSE

- [4] La marge manquée par jour vaut $2\,500 \times 7{,}2 = 18\,000$ €, soit 18 k€.

- [3] Sur 30 jours ouvrés, la marge manquée vaut $30 \times 18 = 540$ k€.

- [3] Les correctifs (protections, nouveaux essais) coûtent $40 + 45 = 85$ k€.

- [2] Le coût total additionne les deux :

  $$C = 540 + 85 = 625\ \text{k€}$$

- [4] On le rapporte à l'enveloppe : $\dfrac{625}{1\,240} \approx 0{,}504$.

- [1] Résultat :

  $$C = 625\ \text{k€} \approx 50{,}4\ \%\ \text{de l'enveloppe}$$

::::

Une réunion de cadrage de 2 heures, à 4 personnes payées 55 € de l'heure, aurait coûté $2 \times 4 \times 55 = 440$ €, soit environ 1 420 fois moins.

La leçon est structurelle : **le coût d'un acteur oublié croît avec le retard de sa découverte**. Quelques centaines d'euros au jalon d'études ; la moitié du budget au jalon final.

## Indicateur : le coût de coordination

Dernière règle, la plus contre-intuitive : communiquer coûte plus vite qu'on ne le croit. Si chacun des $n$ acteurs peut échanger avec tous les autres, le nombre de **canaux** de communication vaut :

$$c(n) = \frac{n(n-1)}{2}$$

**Ce que cela représente.**

- **Données.** 11 acteurs ; chaque canal demande 2 h par mois de mise en cohérence, à 60 € de l'heure.
- **Méthode.** $c(11) = \dfrac{11 \times 10}{2}$, puis le coût mensuel $c(11) \times 2 \times 60$.
- **Résultat.** $c(11) = 55$ canaux, soit $6\,600$ € par mois et $59\,400$ € sur 9 mois.
- **Interprétation.** Près de 4,8 % de l'enveloppe part dans la seule coordination.

![Dessin 3 — La courbe des canaux n(n−1)/2 grimpe plus vite que la droite des délais de validation : 10 canaux à 5 acteurs, 28 à 8, 55 à 11, 105 à 15](img/parties-prenantes-canaux.svg)

**Sur le graphe.**

- **Courbe bleue.** Les canaux croissent comme $n^2$ : 10 à 5 acteurs, 28 à 8, 55 à 11, 105 à 15.
- **Droite orange.** Les jours de validation, à 3 jours par acteur, croissent comme $n$.
- **Interprétation.** Ajouter un interlocuteur ajoute $n$ canaux : réduire le nombre d'acteurs par livrable, c'est le RACI, et c'est de l'arithmétique.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Registre des parties prenantes | Liste complète des acteurs du projet | 11 acteurs, fermée quand plus aucun bloqueur potentiel n'apparaît |
| Rôle | Décideur, contributeur, valideur, influenceur, subi | HSE : valideur, pouvoir de blocage |
| Matrice pouvoir / intérêt | 4 quadrants, 4 stratégies | HSE en « gérer de près » malgré un intérêt étroit |
| Plan de communication | Message, canal, fréquence, émetteur par acteur | 317 communications sur 9 mois |
| RACI | Réalise, approuve (un seul), consulté, informé | 8 livrables, 8 approbations |
| Canaux | Paires d'acteurs qui doivent se parler | $n(n-1)/2$ : 55 à 11 acteurs |
| Silencieux | Acteur qui ne demande rien et peut bloquer | Avis HSE : 625 k€ au jalon final |
| Comité de pilotage | Instance de décision du projet | Mensuel, compte rendu de 2 pages |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    CY["Cycle de vie<br/>phases et jalons"] --> PB["PMBOK<br/>7 domaines de performance"]
    PB --> PP["Parties prenantes<br/>registre, matrice, RACI"]
    PP --> PORT["Fil 4 : portefeuille<br/>gouverner les sponsors"]
    PP --> HY["Fil 4 : hybrides<br/>aligner les acteurs"]
```

**Vient des maillons précédents.** Le [PMBOK](pmbok.md) a nommé « parties prenantes » parmi ses domaines de performance ; ce chapitre l'outille.

Les jalons du [cycle de vie](cycle-de-vie.md) donnent le rythme auquel relire la matrice. Les portes [Stage-Gate](stage-gate.md) donnent les moments où un silencieux fait le plus de dégâts : c'est à une porte que l'avis HSE manquant est découvert.

**Sert à la suite.** Le maillon suivant, [contrats et achats](contrats-achats.md), traite la partie prenante la plus contractuelle : le fournisseur.

La gouvernance de [portefeuille](../fil-4-pilotage/portefeuille.md) est une matrice pouvoir / intérêt portée au niveau de la direction : les sponsors de 20 projets tiennent dans les mêmes 4 quadrants. Les [approches hybrides](../fil-4-pilotage/hybrides.md) doivent aligner des acteurs habitués au prédictif avec des équipes itératives : c'est un problème de parties prenantes avant d'être un problème de méthode.

# Exemple travaillé

**Le cas** : la refonte d'un atelier de conditionnement. Enveloppe 1 240 k€, 9 mois, 3 phases : études (3 mois), travaux (4 mois), mise en service (2 mois).

L'objectif est de passer de 600 à 850 unités par heure, sur 10 heures de production par jour : $250 \times 10 = 2\,500$ unités de plus par jour, à 7,2 € de marge unitaire.

**Étape 1 — Dresser le registre.** Le chef de projet applique la règle de fermeture : « qui peut empêcher la mise en service ? ». Elle fait apparaître HSE et la qualité, absents de la première ébauche, qui ne comptait que la direction et la production.

On obtient les 11 acteurs du tableau : 1 décideur, 5 contributeurs, 2 valideurs, 2 influenceurs et 1 acteur qui subit.

**Étape 2 — Placer les acteurs dans la matrice.** On obtient 4 acteurs à « gérer de près », 2 à « satisfaire », 4 à « tenir informé » et 1 à « surveiller » (dessin 1).

Décision : HSE est invité permanent du comité de pilotage dès la phase d'études. Ce n'est pas pour son intérêt pour le projet, mais pour son pouvoir sur le jalon final.

**Étape 3 — Chiffrer le plan de communication et la coordination.** Une ligne par acteur donne 317 communications sur 9 mois. Le coût de coordination se calcule pour 5 à 15 acteurs :

```python run
# Coût de coordination : c(n) = n(n-1)/2 canaux, 2 h par mois à 60 € par canal
hours_per_channel, hourly_rate, months, envelope = 2, 60, 9, 1_240_000
for n in range(5, 16):
    channels = n * (n - 1) // 2
    monthly = channels * hours_per_channel * hourly_rate
    print(f"n = {n:>2} : {channels:>3} canaux, {monthly:>6} € par mois, {monthly * months:>6} € sur 9 mois")
channels = 11 * 10 // 2
total = channels * hours_per_channel * hourly_rate * months
print(f"projet (n = 11) : {channels} canaux, {total} €, soit {total / envelope:.1%} de l'enveloppe")
```

À 11 acteurs : 55 canaux, 6 600 € par mois, 59 400 € sur 9 mois, soit 4,8 % de l'enveloppe.

**Étape 4 — Écrire le RACI des 8 livrables.** Charte, spécifications, planning, dossier de conformité, plan de qualification, plan de formation, dossier de consultation du CSE, procès-verbal de mise en service (dessin 2). Chaque ligne a un seul approbateur.

**Étape 5 — Traiter les oppositions et le silencieux.** L'analyse « qui perd quoi » est menée en phase d'études, et chaque perte reçoit sa réponse.

La contre-épreuve vient d'une usine sœur : l'avis HSE n'y avait jamais été demandé. Découvert au jalon de mise en service, il a coûté 6 semaines et 625 k€ (dessin 4).

![Dessin 4 — Graphe exact : coût cumulé du retard HSE, 18 k€ par jour de marge manquée plus les correctifs de 40 k€ au jour 10 et 45 k€ au jour 20, jusqu'à 625 k€ au jour 30, contre l'enveloppe de 1 240 k€](img/parties-prenantes-retard-hse.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle monte de 18 k€ par jour, avec deux marches : +40 k€ au jour 10 (protections), +45 k€ au jour 20 (nouveaux essais) ; elle finit à $540 + 85 = 625$ k€ au jour 30.
- **Pointillés verts.** La marge manquée seule, 540 k€ : c'est la part qu'un cadrage HSE en phase d'études aurait évitée.
- **Ligne de l'enveloppe.** 1 240 k€ : le silence a coûté $625 / 1\,240 \approx 50{,}4\ \%$ du budget.
- **Interprétation.** Les correctifs (85 k€) auraient été nécessaires de toute façon, mais posés pendant les travaux, sans arrêter la production.

# Pièges classiques

> **Piège classique** : ne recenser que les décideurs. La liste « direction, production, achats » paraît complète parce qu'elle contient ceux qui paient, mais pas ceux qui signent.
>
> Conséquence mesurée plus haut : l'avis HSE non demandé coûte 625 k€, soit 50,4 % de l'enveloppe.
>
> Détection : relire le registre en cochant les cinq rôles un par un, et poser la question « qui peut, par la loi ou par le contrat, interdire la mise en service ? ».

> **Piège n°2** : figer la matrice une fois pour toutes. Les positions bougent au fil des jalons : le client pilote à « satisfaire » passe à « gérer de près » au premier essai décevant ; le voisinage devient bloquant le jour où les camions dépassent les horaires promis.
>
> Détection : relire la matrice à chaque jalon (4 fois sur ce projet) et noter chaque changement au compte rendu du comité. Une matrice qui n'a pas bougé en 9 mois est une matrice qu'on ne relit pas.

> **Piège n°3** : « tout le monde est consulté ». Un dossier de conformité est envoyé à 8 personnes « pour avis » ; chacune rend en 3 jours et relit la version retouchée par la précédente.
>
> Il faut $8 \times 3 = 24$ jours par version, et 96 jours pour 4 versions. Avec un RACI (un approbateur, des consultés en parallèle) : 3 jours par version, 12 jours en tout, 8 fois plus vite.
>
> Détection : quand le délai de validation d'un livrable dépasse le double de son temps de rédaction, la consultation a remplacé la décision.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Vérifier un RACI

**Difficulté : 1/5**

Sur le projet de nouvelle ligne, le chef de projet présente ce RACI de quatre livrables :

| Livrable | Chef de projet | Direction | HSE | Qualité | Production |
|---|---|---|---|---|---|
| Cahier des charges | R | A | C | C | C |
| Plan d'implantation | R | A | C | I | A |
| Dossier de formation | R | I | I | C | C |
| PV de réception | R | I | A | C | C |

1. Compter les A de chaque ligne.
2. Quelles lignes ne respectent pas la règle du RACI, et quelle part des livrables cela représente-t-il ?
3. Proposer une correction pour chacune.

**Solution.**

1. **Comptage.** Cahier des charges : 1 A ; plan d'implantation : 2 A ; dossier de formation : 0 A ; PV de réception : 1 A.

2. **Lignes fautives.** Le plan d'implantation (deux approbateurs, donc plus de décideur) et le dossier de formation (aucun approbateur, donc pas de validation opposable) : 2 livrables sur 4, soit 50 %.

3. **Corrections.** Plan d'implantation : la direction garde le A, la production passe en C. Dossier de formation : la production, qui forme ses opérateurs, devient A.

::: demonstration

**Données.** Quatre lignes ; nombre de A par ligne : 1, 2, 0, 1.

**On cherche.** Les lignes qui n'ont pas exactement un A, et leur part.

**Raisonnement.** Démonstration directe : la règle exige un A et un seul par ligne ; on compare chaque compte à 1.

Deux comptes diffèrent de 1 : celui du plan d'implantation (2) et celui du dossier de formation (0). Leur part vaut :

$$\frac{2}{4} = 0{,}5$$

Après correction, chaque ligne compte un A, et le total des A égale le nombre de livrables :

$$1 + 1 + 1 + 1 = 4$$

**Conclusion.** Deux livrables sur quatre, soit 50 %, violent la règle ; après correction, il y a 4 A pour 4 livrables.

:::

```python run
RACI = {
    "cahier des charges": "RACCC",
    "plan d'implantation": "RACIA",
    "dossier de formation": "RIICC",
    "PV de réception": "RIACC",
}

faulty = 0
for deliverable, letters in RACI.items():
    approvers = letters.count("A")
    status = "conforme" if approvers == 1 else "à corriger"
    faulty += approvers != 1
    print(f"{deliverable} : {approvers} A, {status}")
print(f"livrables à corriger : {faulty} sur {len(RACI)}, soit {100 * faulty / len(RACI):.0f} %")
```

![Exercice 1, grille RACI des quatre livrables : cahier des charges et PV de réception avec un seul A, en vert ; plan d'implantation avec deux A (direction et production) et dossier de formation sans A, en rouge ; 2 lignes sur 4 à corriger, soit 50 %](img/parties-prenantes-raci-controle.svg)

**Sur le schéma.**

- **Lignes vertes.** Un seul A : la validation a un responsable.
- **Lignes rouges.** Deux A sur le plan d'implantation, aucun sur le dossier de formation.
- **Interprétation.** On contrôle un RACI ligne par ligne, en comptant les A : c'est mécanique, et cela évite les livrables que chacun croit validés par un autre.

## Exercice 2 — Registre et canaux d'une ligne d'embouteillage

**Difficulté : 2/5**

Un projet de nouvelle ligne d'embouteillage a identifié 9 parties prenantes. Deux acteurs apparaissent en phase d'études : le bureau de contrôle (valideur réglementaire) et une association de riverains. Chaque canal coûte, comme dans le cours, 2 h par mois à 60 € de l'heure.

1. Calculer le nombre de canaux à 9, puis à 11 acteurs.
2. Calculer l'augmentation, en canaux et en euros par mois.
3. Quel rôle du registre aurait dû faire identifier le bureau de contrôle dès le départ ?

**Solution.**

1. On trouve 36 canaux à 9 acteurs et 55 canaux à 11 acteurs.

2. L'augmentation vaut 19 canaux, soit 2 280 € par mois de plus. Deux acteurs de plus (+22 %) font croître les canaux de 53 %.

3. Le rôle de **valideur** : un acteur qui détient un avis réglementaire obligatoire entre dans le registre dès sa fermeture, quelle que soit la phase où son avis sera demandé.

::: demonstration

**Données.** $c(n) = \dfrac{n(n-1)}{2}$ ; $n$ passe de 9 à 11 ; un canal coûte $2 \times 60 = 120$ € par mois.

**On cherche.** $c(9)$, $c(11)$, l'augmentation en canaux, son coût mensuel et sa part relative.

**Raisonnement.** Démonstration directe : on applique la formule des canaux aux deux effectifs, puis on compare.

:::: calcul Les canaux de communication

- [3] On applique la formule des canaux à 9 acteurs :

  $$c(9) = \frac{9 \times (9-1)}{2}$$

- [4] On calcule le produit puis la division :

  $$\frac{9 \times 8}{2} = \frac{72}{2} = 36$$

- [3] On applique la même formule à 11 acteurs :

  $$c(11) = \frac{11 \times (11-1)}{2}$$

- [4] On calcule le produit puis la division :

  $$\frac{11 \times 10}{2} = \frac{110}{2} = 55$$

- [3] L'augmentation est la différence des deux :

  $$55 - 36 = 19$$

- [4] Son coût mensuel vaut un canal de 120 € fois 19 :

  $$19 \times 120 = 2\,280$$

- [4] En proportion du nombre de départ :

  $$\frac{19}{36} \approx 0{,}53$$

- [1] Résultat :

  $$c(11) - c(9) = 19 \text{ canaux, soit } 2\,280 \text{ € par mois et } +53\ \%$$

::::

**Conclusion.** Deux acteurs de plus font passer de 36 à 55 canaux (+19, soit +53 %), pour 2 280 € de plus par mois.

:::

```python run
def channels(n):
    return n * (n - 1) // 2


cost_per_channel = 2 * 60
before, after = channels(9), channels(11)
print(f"c(9) = {before} ; c(11) = {after} ; c(13) = {channels(13)}")
print(f"augmentation : {after - before} canaux, {(after - before) * cost_per_channel} € par mois")
print(f"hausse relative : {(after - before) / before:.0%} pour {2 / 9:.0%} d'acteurs en plus")
```

![Graphe — Exercice 2 : les canaux passent de 36 à 9 acteurs, à 55 à 11 et à 78 à 13 ; deux acteurs de plus créent 19 canaux supplémentaires](img/parties-prenantes-exo1-graphe.svg)

**Sur le graphe.**

- **Barres.** $c(9) = 36$, $c(11) = 55$ et $c(13) = 78$.
- **Écart.** De la première à la deuxième barre, +19 canaux : plus de la moitié de la première barre.
- **Interprétation.** La croissance en $n^2$ surprend toujours : +22 % d'acteurs donnent +53 % de canaux.

## Exercice 3 — Le circuit de validation qui fait glisser le projet

**Difficulté : 3/5**

Le dossier de qualification d'un produit est relu par 6 valideurs, qui rendent chacun en 4 jours. Aujourd'hui, la relecture est séquentielle (chacun relit la version retouchée par le précédent) et le dossier passe par 3 versions. Un jour de retard au lancement coûte 8 k€ de marge.

1. Calculer la durée de validation en séquentiel, puis avec un RACI (1 approbateur, 5 consultés en parallèle).
2. Calculer les jours gagnés et leur valeur.
3. Quelle règle du RACI explique l'écart ?

**Solution.**

1. En séquentiel, la validation dure 72 jours ; avec le RACI, 12 jours.

2. On gagne 60 jours, soit 480 k€ de marge préservée : environ 3 mois de retard évité.

3. La règle de l'**approbateur unique** : les consultés s'expriment ensemble, pas les uns après les autres. La durée devient indépendante du nombre de consultés.

::: demonstration

**Données.** $v = 6$ valideurs, $d = 4$ jours par relecture, $k = 3$ versions, 8 k€ par jour de retard.

**On cherche.** Les durées $T_s$ (séquentiel) et $T_p$ (parallèle), puis la valeur des jours gagnés.

**Raisonnement.** Démonstration directe : on compte les relectures successives dans chaque organisation.

En séquentiel, chaque version passe par les 6 valideurs l'un après l'autre :

$$T_s = v \times d \times k = 6 \times 4 \times 3 = 72$$

En parallèle, chaque version ne demande qu'un cycle de relecture :

$$T_p = d \times k = 4 \times 3 = 12$$

Les jours gagnés valent :

$$T_s - T_p = 72 - 12 = 60$$

Leur valeur est :

$$60 \times 8 = 480$$

Le rapport des deux durées est le nombre de valideurs :

$$\frac{T_s}{T_p} = \frac{72}{12} = 6 = v$$

**Conclusion.** Le RACI ramène la validation de 72 à 12 jours : 60 jours gagnés, soit 480 k€ de marge préservée.

:::

```python run
reviewers, days_per_review, versions, daily_margin = 6, 4, 3, 8
sequential = reviewers * days_per_review * versions
parallel = days_per_review * versions
print(f"séquentiel : {sequential} j ; RACI : {parallel} j")
print(f"jours gagnés : {sequential - parallel} ; valeur : {(sequential - parallel) * daily_margin} k€")
print(f"rapport des durées : {sequential // parallel}")
```

![Graphe — Exercice 3 : 72 jours de validation séquentielle contre 12 jours en RACI, 60 jours gagnés, soit 480 k€ à 8 k€ par jour](img/parties-prenantes-exo2-graphe.svg)

**Sur le graphe.**

- **Barre orange.** 72 jours : $6 \times 4 \times 3$.
- **Barre verte.** 12 jours : $4 \times 3$.
- **Interprétation.** $72 / 12 = 6$, le nombre de valideurs : en séquentiel chaque valideur ajouté allonge la durée, en parallèle il ne change rien.

## Exercice 4 — Le plan de communication tient-il dans l'agenda ?

**Difficulté : 3/5**

Le chef de projet dispose d'un jour par semaine pour communiquer, soit 7 h par semaine et 28 h par mois (4 semaines, 20 jours ouvrés). Il émet lui-même toutes les communications suivantes :

| Acteur | Fréquence | Durée par communication (préparation comprise) |
|---|---|---|
| Production | quotidienne | 15 min |
| Achats | hebdomadaire | 1 h |
| Fournisseurs | hebdomadaire | 1 h 30 |
| Maintenance | deux fois par mois | 1 h 30 |
| Direction | mensuelle | 4 h |
| Qualité | 4 jalons en 9 mois | 4 h 30 |
| HSE | 5 livrables en 9 mois | 3 h 36 |
| Clients pilotes | 4 campagnes en 9 mois | 9 h |

1. Calculer la charge mensuelle de chaque ligne, puis le total.
2. Le plan tient-il dans les 28 h ? De combien dépasse-t-il ?
3. Le plan du cours confie les fournisseurs aux achats. Que devient la charge du chef de projet ?

**Solution.**

1. **Charges.** Production $20 \times 0{,}25 = 5$ h ; achats $4 \times 1 = 4$ h ; fournisseurs $4 \times 1{,}5 = 6$ h ; maintenance $2 \times 1{,}5 = 3$ h ; direction 4 h ; qualité $4 \times 4{,}5 / 9 = 2$ h ; HSE $5 \times 3{,}6 / 9 = 2$ h ; clients pilotes $4 \times 9 / 9 = 4$ h. Total : 30 h par mois.

2. **Dépassement.** Non : 30 h pour 28 h disponibles, soit 2 h de trop chaque mois. Un plan qui ne tient pas dans l'agenda sera abandonné en route, en commençant par les acteurs les moins visibles.

3. **Délégation.** Les 6 h des fournisseurs passent aux achats : la charge tombe à 24 h, avec 4 h de marge.

::: demonstration

**Données.** Huit lignes (fréquence, durée) ; 20 jours ouvrés et 4 semaines par mois ; disponibilité 28 h par mois.

**On cherche.** La charge mensuelle totale $Q$, son écart aux 28 h, puis la charge après délégation des fournisseurs.

**Raisonnement.** Démonstration directe : la charge d'une ligne est le nombre de communications par mois multiplié par leur durée ; les fréquences données sur 9 mois sont ramenées au mois.

Les lignes à rythme mensuel ou plus fréquent donnent, en heures :

$$5 + 4 + 6 + 3 + 4 = 22$$

Les lignes données sur 9 mois sont ramenées au mois :

$$\frac{4 \times 4{,}5}{9} + \frac{5 \times 3{,}6}{9} + \frac{4 \times 9}{9} = 2 + 2 + 4 = 8$$

La charge totale vaut $Q = 22 + 8 = 30$ h, soit $30 - 28 = 2$ h de trop. Après délégation des fournisseurs :

$$Q' = 30 - 6 = 24 \leq 28$$

**Conclusion.** Le plan demande 30 h par mois pour 28 h disponibles ; confier les fournisseurs aux achats ramène la charge à 24 h.

:::

```python run
WORKING_DAYS, WEEKS = 20, 4      # par mois
AVAILABLE = 28                   # h par mois
PROJECT_MONTHS = 9

# communications par mois et durée (h)
LINES = {
    "production": (WORKING_DAYS, 0.25),
    "achats": (WEEKS, 1.0),
    "fournisseurs": (WEEKS, 1.5),
    "maintenance": (2, 1.5),
    "direction": (1, 4.0),
    "qualité": (4 / PROJECT_MONTHS, 4.5),
    "HSE": (5 / PROJECT_MONTHS, 3.6),
    "clients pilotes": (4 / PROJECT_MONTHS, 9.0),
}


def fr(value):
    return f"{value:.1f}".replace(".", ",").replace(",0", "")


load = {name: n * hours for name, (n, hours) in LINES.items()}
for name, hours in load.items():
    print(f"{name} : {fr(hours)} h")
total = sum(load.values())
print(f"total : {fr(total)} h pour {AVAILABLE} h, écart {fr(total - AVAILABLE)} h")
print(f"après délégation des fournisseurs : {fr(total - load['fournisseurs'])} h")
```

![Exercice 4, barre exacte empilée de la charge mensuelle de communication du chef de projet, en heures : production 5, achats 4, fournisseurs 6, maintenance 3, direction 4, qualité 2, HSE 2, clients pilotes 4, total 30 h au-delà de la limite de 28 h ; après délégation des fournisseurs aux achats, 24 h](img/parties-prenantes-charge-com.svg)

**Sur le graphe.**

- **Barre du haut.** Les huit charges s'empilent jusqu'à 30 h et dépassent de 2 h la limite rouge.
- **Barre du bas.** Sans les fournisseurs, elle s'arrête à 24 h.
- **Interprétation.** Le choix de l'émetteur règle le problème de charge : déléguer une ligne entière vaut mieux que raccourcir toutes les autres.

## Exercice 5 — Organiser les canaux plutôt que les subir

**Difficulté : 4/5**

Le projet compte 11 acteurs. Si chacun parle à tous, il y a $\dfrac{11 \times 10}{2} = 55$ canaux, à 2 h par mois et 60 € de l'heure chacun.

Le chef de projet propose une organisation en cercles : un noyau de 5 acteurs (chef de projet, direction, production, HSE, qualité) échange en réseau complet ; chacun des 6 autres acteurs n'a qu'un canal, vers son interlocuteur du noyau.

1. Calculer le nombre de canaux de l'organisation en cercles.
2. Calculer l'économie mensuelle, puis sur les 9 mois du projet.
3. Le projet doit s'étendre à de nouveaux acteurs. À partir de combien d'acteurs un réseau complet dépasse-t-il 100 canaux ?

**Solution.**

1. **Cercles.** Le noyau compte $\dfrac{5 \times 4}{2} = 10$ canaux, plus 6 canaux vers l'extérieur : 16 canaux au lieu de 55.

2. **Économie.** Un canal coûte $2 \times 60 = 120$ € par mois. On passe de $55 \times 120 = 6\,600$ € à $16 \times 120 = 1\,920$ € par mois : 4 680 € par mois, soit 42 120 € sur 9 mois.

3. **Seuil de 100 canaux.** Il faut $n(n-1) > 200$. Pour $n = 14$, $14 \times 13 = 182$ ; pour $n = 15$, $15 \times 14 = 210$. Le réseau complet dépasse 100 canaux dès 15 acteurs (105 canaux).

::: demonstration

**Données.** $n = 11$ acteurs ; noyau de 5 ; 6 acteurs extérieurs ; un canal coûte $2 \times 60 = 120$ € par mois ; projet de 9 mois.

**On cherche.** Le nombre de canaux en cercles, l'économie, et le plus petit entier $n$ tel que $\dfrac{n(n-1)}{2} > 100$.

**Raisonnement.** Démonstration directe pour les canaux et l'économie ; pour le seuil, on résout une inéquation du second degré, puis on retient le premier entier qui la vérifie.

Le nombre de canaux en cercles vaut :

$$\frac{5 \times 4}{2} + 6 = 16$$

L'économie mensuelle, puis sur 9 mois, vaut :

$$(55 - 16) \times 120 = 4\,680 \qquad 4\,680 \times 9 = 42\,120$$

On multiplie les deux membres de $\dfrac{n(n-1)}{2} > 100$ par 2, puis on développe :

$$n^2 - n - 200 > 0$$

Le discriminant vaut $\Delta = 1 + 800 = 801$. La racine positive du trinôme est :

$$n_0 = \frac{1 + \sqrt{801}}{2} \approx 14{,}65$$

Le trinôme est positif au-delà de $n_0$ : le premier entier qui convient est 15, et $\dfrac{15 \times 14}{2} = 105$.

**Conclusion.** L'organisation en cercles ramène les canaux de 55 à 16 et économise 42 120 € sur 9 mois ; un réseau complet dépasse 100 canaux dès 15 acteurs.

:::

```python run
import math

ACTORS = 11
CORE = 5
HOURS_PER_CHANNEL, HOURLY_RATE = 2, 60   # h par mois, € de l'heure
MONTHS = 9
LIMIT = 100


def channels(n):
    return n * (n - 1) // 2


def euros(value):
    return f"{value:,} €".replace(",", " ")


full = channels(ACTORS)
circles = channels(CORE) + (ACTORS - CORE)
cost = HOURS_PER_CHANNEL * HOURLY_RATE
print(f"réseau complet : {full} canaux ; en cercles : {circles} canaux")
print(f"économie : {euros((full - circles) * cost)} par mois, "
      f"{euros((full - circles) * cost * MONTHS)} sur {MONTHS} mois")
root = (1 + math.sqrt(1 + 8 * LIMIT)) / 2
first = math.floor(root) + 1
print(f"racine : {root:.2f}".replace(".", ",") + f" ; dès {first} acteurs : {channels(first)} canaux")
```

![Exercice 5, graphe exact du nombre de canaux n(n − 1)/2 d'un réseau complet, de 2 à 16 acteurs : 55 canaux à 11 acteurs, 105 à 15 au-delà de la limite de 100 en tirets rouges ; l'organisation en cercles ramène 11 acteurs à 16 canaux](img/parties-prenantes-cercles.svg)

**Sur le graphe.**

- **Courbe bleue.** Le réseau complet grimpe comme $n^2$ : 55 canaux à 11 acteurs, 105 à 15.
- **Point vert.** Les cercles ramènent les 11 acteurs à 16 canaux, sous la courbe.
- **Interprétation.** Organiser qui parle à qui coupe la croissance en $n^2$ ; c'est la même idée que le RACI, appliquée à toute la communication.

## Exercice 6 — Le client pilote qui menace de bloquer

**Difficulté : 4/5**

Le jalon de lancement en série est dans 4 semaines. Le client pilote clé (30 % du volume) n'a pas signé le plan de qualification, et son doute est connu. S'il bloque au jalon : 15 jours ouvrés de retard à 12 k€ par jour, soit 180 k€.

Trois options :

- **A**, réunions formelles avec les 5 clients pilotes : accord en 10 jours ouvrés de plus, le jalon glisse de 2 semaines, mais le risque de blocage tombe à 0 % ;
- **B**, atelier ciblé de 2 jours avec le client clé et essais complémentaires (6 k€) : la probabilité de blocage passe de 30 % à 5 % ;
- **C**, ne rien faire et traiter l'objection au jalon.

1. Calculer la dépense attendue des trois options.
2. Classer les options et choisir.
3. Qui doit décider, et à quel moment ?

![Dessin — Exercice 6 : trois cartes d'options, A 120 k€ certains, B 15 k€ attendus avec badge décision retenue, C 54 k€ attendus avec un pire cas à 180 k€](img/parties-prenantes-exo3-decision.svg)

**Solution.**

1. A coûte 120 k€ certains, B 15 k€ attendus, C 54 k€ attendus.

2. Le classement est B < C < A : on retient **B**. La dépense certaine de 6 k€ divise par 6 la probabilité de blocage, et le jalon tient.

C paraît gratuite mais cache un pire cas de 180 k€ : c'est le scénario du silencieux du cours. A règle le problème à coup sûr, mais après l'échéance.

3. Le chef de projet propose, le **comité de pilotage décide**, cette semaine, 3 semaines avant le jalon. Le client clé est un influenceur que la direction doit accompagner. On traite une opposition quand elle coûte une conversation, jamais quand elle coûte un jalon.

::: demonstration

**Données.** Coût d'un blocage $B = 180$ k€ ; A : 10 jours certains à 12 k€ ; B : 6 k€ et une probabilité de 0,05 ; C : probabilité de 0,30.

**On cherche.** La dépense attendue $E_A$, $E_B$, $E_C$ de chaque option, et la plus faible.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la dépense attendue de chaque option, puis on compare.

Option A : le glissement est certain.

$$E_A = 10 \times 12 = 120$$

Option B : la dépense certaine s'ajoute à l'espérance du blocage restant.

$$E_B = 6 + 0{,}05 \times 180 = 6 + 9 = 15$$

Option C : seule l'espérance du blocage compte.

$$E_C = 0{,}30 \times 180 = 54$$

On range les trois valeurs :

$$15 < 54 < 120$$

**Conclusion.** $E_B = 15$ k€ $< E_C = 54$ k€ $< E_A = 120$ k€ : l'option B est la moins coûteuse en moyenne, et la seule qui tient le jalon.

:::

```python run
blocking_cost = 15 * 12
expected = {
    "A": 10 * 12,
    "B": 6 + 0.05 * blocking_cost,
    "C": 0.30 * blocking_cost,
}
print(f"coût d'un blocage : {blocking_cost} k€")
for option, value in sorted(expected.items(), key=lambda item: item[1]):
    print(f"option {option} : {value:.0f} k€ attendus")
```

**Sur le schéma.**

- **Carte A.** 120 k€ certains : sûre, mais trop tard.
- **Carte B.** $6 + 9 = 15$ k€ attendus, jalon tenu, avec le badge de décision.
- **Carte C.** 54 k€ attendus, mais un pire cas de 180 k€ en dernière ligne.
- **Interprétation.** On lit les cartes sur deux axes, dépense attendue et date de la décision, jamais sur un seul chiffre.

## Exercice 7 — Faire signer quatre clients pilotes sur cinq (exercice pivot : loi binomiale)

**Difficulté : 5/5**

Le jalon de lancement en série exige qu'au moins 4 des 5 clients pilotes signent le plan de qualification. Sans action, chaque client signe avec la probabilité 0,8, indépendamment des autres. Si le jalon est bloqué, le retard coûte 180 k€.

Un atelier individuel avec un client coûte 4 k€ et porte sa probabilité de signature à 0,95. Le comité hésite entre trois options : aucun atelier, des ateliers avec les 3 clients les plus gros, ou des ateliers avec les 5 clients.

1. Sans atelier, on note $X$ le nombre de clients qui signent. Donner sa loi, puis calculer $P(X \geq 4)$ et le coût espéré du blocage.
2. Avec les 5 ateliers, calculer la probabilité de passer le jalon, puis le coût espéré total.
3. Avec 3 ateliers seulement, calculer la probabilité de passer le jalon et le coût espéré total. Quelle option retenir ?

![Exercice 7 : cinq cartes de clients pilotes devant le jalon de lancement, chacune avec sa probabilité de signature 0,8 sans atelier et 0,95 avec atelier à 4 k€ ; règle du jalon : au moins 4 signatures sur 5, sinon 180 k€ de retard](img/parties-prenantes-clients-jalon.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : le nombre de succès dans $n$ épreuves indépendantes de même probabilité $p$ suit la loi binomiale $\mathcal{B}(n\,;\,p)$, avec $P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$.

**Rappel.** [PMBOK](pmbok.md) : la valeur monétaire espérée (EMV) d'un risque est sa probabilité multipliée par son impact ; on l'ajoute au coût certain d'une option pour la comparer aux autres.

**Solution.**

1. **Sans atelier.** $X$ suit la loi $\mathcal{B}(5\,;\,0{,}8)$. $P(X = 5) = 0{,}8^5 \approx 0{,}328$ et $P(X = 4) = 5 \times 0{,}8^4 \times 0{,}2 \approx 0{,}410$, d'où $P(X \geq 4) \approx 0{,}737$. Le jalon est bloqué avec la probabilité 0,263 : coût espéré $0{,}263 \times 180 \approx 47{,}3$ k€.

2. **Cinq ateliers.** Avec $p = 0{,}95$ : $0{,}95^5 + 5 \times 0{,}95^4 \times 0{,}05 \approx 0{,}977$. Coût espéré : $20 + 0{,}023 \times 180 \approx 24{,}1$ k€.

3. **Trois ateliers.** La loi n'est plus binomiale : 3 clients à 0,95, 2 à 0,8. Tous signent avec la probabilité $0{,}95^3 \times 0{,}8^2 \approx 0{,}549$ ; un seul refuse avec la probabilité $0{,}087 + 0{,}274 = 0{,}361$. Le jalon passe avec la probabilité 0,910 : coût espéré $12 + 0{,}090 \times 180 \approx 28{,}3$ k€.

**Décision : le comité finance les 5 ateliers (20 k€). Leur coût espéré, 24,1 k€, est le plus bas des trois options, et le jalon passe 98 fois sur 100.**

::: demonstration

**Données.** 5 clients indépendants ; probabilité de signature 0,8 sans atelier, 0,95 avec ; atelier 4 k€ ; seuil de 4 signatures ; blocage 180 k€.

**On cherche.** $P(X \geq 4)$ dans les trois options, puis le coût espéré total de chacune.

**Raisonnement.** Démonstration directe : on calcule $P(X \geq 4) = P(X = 4) + P(X = 5)$ par la loi binomiale, ou par les produits de probabilités indépendantes quand les clients n'ont pas la même probabilité ; le coût espéré additionne les ateliers et la probabilité de blocage multipliée par 180 k€.

Sans atelier, avec la loi $\mathcal{B}(5\,;\,0{,}8)$ :

$$P(X \geq 4) = 5 \times 0{,}8^4 \times 0{,}2 + 0{,}8^5 = 0{,}409\,6 + 0{,}327\,68 = 0{,}737\,28$$

Le coût espéré vaut alors $(1 - 0{,}737\,28) \times 180 \approx 47{,}3$ k€. Avec les 5 ateliers, la loi devient $\mathcal{B}(5\,;\,0{,}95)$ :

$$P(X \geq 4) = 5 \times 0{,}95^4 \times 0{,}05 + 0{,}95^5 \approx 0{,}203\,6 + 0{,}773\,8 = 0{,}977\,4$$

Le coût espéré vaut $20 + 0{,}022\,6 \times 180 \approx 24{,}1$ k€. Avec 3 ateliers, on additionne les cas « tous signent », « un client avec atelier refuse » et « un client sans atelier refuse » :

$$0{,}95^3 \times 0{,}8^2 + 3 \times 0{,}05 \times 0{,}95^2 \times 0{,}8^2 + 2 \times 0{,}2 \times 0{,}8 \times 0{,}95^3 \approx 0{,}548\,7 + 0{,}086\,6 + 0{,}274\,4 = 0{,}909\,7$$

Le coût espéré vaut $12 + 0{,}090\,3 \times 180 \approx 28{,}3$ k€.

**Conclusion.** Les coûts espérés valent 47,3 k€ sans atelier, 28,3 k€ avec 3 ateliers et 24,1 k€ avec 5 ateliers : les 5 ateliers sont la meilleure option.

:::

```python run
from itertools import product

N_CLIENTS = 5
P_BASE, P_WORKSHOP = 0.8, 0.95
WORKSHOP_COST = 4      # k€ par client
REQUIRED = 4           # signatures
BLOCK_COST = 180       # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def p_pass(probabilities):
    """Probability that at least REQUIRED independent clients sign."""
    total = 0.0
    for outcome in product([False, True], repeat=len(probabilities)):
        if sum(outcome) >= REQUIRED:
            weight = 1.0
            for p, signs in zip(probabilities, outcome):
                weight *= p if signs else 1 - p
            total += weight
    return total


for workshops in (0, 3, 5):
    probs = [P_WORKSHOP] * workshops + [P_BASE] * (N_CLIENTS - workshops)
    passing = p_pass(probs)
    expected = workshops * WORKSHOP_COST + (1 - passing) * BLOCK_COST
    print(f"{workshops} atelier(s) : P(jalon) = {fr(passing, 4)}, coût espéré {fr(expected, 1)} k€")
```

![Exercice 7, barres exactes de la loi du nombre de signatures sur 5 clients : sans atelier, loi binomiale de paramètre 0,8, P(X = 4) = 0,410 et P(X = 5) = 0,328 ; avec 5 ateliers, paramètre 0,95, P(X = 4) = 0,204 et P(X = 5) = 0,774 ; zone du jalon franchi à partir de 4 signatures ; probabilités de passer 0,737 et 0,977](img/parties-prenantes-loi-signatures.svg)

**Sur le graphe.**

- **Barres bleues.** Sans atelier, la loi est étalée : 4 et 5 signatures totalisent 0,737, et il reste 0,263 de blocage.
- **Barres vertes.** Avec 5 ateliers, presque toute la masse est à 5 signatures : 0,977 de chances de passer.
- **Interprétation.** Le risque de blocage vient de l'addition de petites incertitudes indépendantes ; on le réduit en traitant chaque client, pas seulement le plus gros.

# Ce qu'il faut retenir

- Le registre des parties prenantes ferme la liste des acteurs avec la question « qui peut empêcher la mise en service ? » — pas avec la liste des gens qu'on connaît.

  - $\boldsymbol{5 \text{ rôles} : \text{décideur, contributeur, valideur, influenceur, subi}}$

- La matrice pouvoir / intérêt hiérarchise l'effort de communication : quatre quadrants, quatre stratégies.

  - $\boldsymbol{\text{gérer de près, satisfaire, tenir informé, surveiller}}$

- Un plan de communication ne vaut que chiffré : message, canal, fréquence, émetteur pour chaque acteur.

  - $\boldsymbol{317 \text{ communications planifiées sur 9 mois}}$

- Le nombre de canaux de coordination croît comme le carré du nombre d'acteurs.

  - $\boldsymbol{c(n) = \dfrac{n(n-1)}{2} \quad (c(11) = 55)}$
- Chaque livrable porte exactement un approbateur : le RACI rend la validation opposable et courte.

  - $\boldsymbol{\text{un seul A par livrable} : T_p = d \times k \ \text{au lieu de}\ T_s = v \times d \times k}$
- Un acteur oublié coûte d'autant plus cher qu'on le découvre tard : le silencieux bloque au jalon final.

  - $\boldsymbol{\text{coût} = 30 \text{ j} \times 18 \text{ k€} + 85 \text{ k€} = 625 \text{ k€}}$

- On traite une opposition quand elle coûte une conversation, pas quand elle coûte un jalon.

  - $\boldsymbol{E_B = 6 + 0{,}05 \times 180 = 15 \text{ k€} < 54 \text{ k€} < 120 \text{ k€}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lister les acteurs sans en oublier | Registre fermé par la question du bloqueur | Ce que la méthode représente |
| Nommer le rôle de chacun | Décideur, contributeur, valideur, influenceur, subi | Ce que la méthode représente |
| Prioriser l'effort de communication | Matrice pouvoir / intérêt, 4 quadrants | Dessin 1 |
| Engager la communication | Plan chiffré : message, canal, fréquence, émetteur | Les règles et les indicateurs |
| Rendre une validation opposable | RACI : un seul A par livrable | Dessin 2 |
| Anticiper les oppositions | Tableau « qui perd quoi » + réponse | L'analyse des oppositions |
| Chiffrer le risque d'un oubli | Jours de retard × marge/jour + correctifs | Coût du silencieux |
| Dimensionner la coordination | Canaux $c(n) = n(n-1)/2$ | Dessin 3 |
| Couper une consultation qui dérape | Validation > 2 × temps de rédaction → RACI | Piège n°3 |
| Choisir face à un influenceur | Espérance de chaque option, avant le jalon | Exercice 6 |
| Contrôler un RACI | Compter les A de chaque ligne : exactement 1 | Exercice 1 |
| Vérifier qu'un plan de communication est tenable | Charge = fréquence × durée, ramenée au mois, comparée au temps disponible | Exercice 4 |
| Réduire les canaux | Noyau en réseau complet + un canal par acteur extérieur, ex. 55 → 16 | Exercice 5 |
| Chiffrer le risque d'un vote « au moins k sur n » | Loi binomiale $P(X \geq k)$, puis coût espéré de chaque option | Exercice 7 |

# Ressources et liens

- [Rechercher : stakeholder analysis power interest grid](https://www.youtube.com/results?search_query=stakeholder+analysis+power+interest+grid+project+management)
- [Rechercher : plan de communication de projet](https://www.youtube.com/results?search_query=plan+de+communication+projet+management)
- [Rechercher : RACI matrix project management](https://www.youtube.com/results?search_query=RACI+matrix+project+management+explained)
- [Rechercher : PMBOK domaine parties prenantes](https://www.youtube.com/results?search_query=pmbok+stakeholder+performance+domain)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
