---
titre: Parties prenantes : qui décide, qui bloque, qui aide
niveau: intermediaire
classe: BAC+2
tags: [transversal, parties-prenantes, communication]
ordre: 7
resume: Identifier exhaustivement les acteurs d'un projet, les classer par pouvoir et intérêt, communiquer au bon rythme et verrouiller qui décide avec un RACI. Ce dernier maillon du fil prédictif traite la première cause d'échec des projets : les gens, pas le planning.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK, domaine « parties prenantes »** · **Vient de** : [PMBOK et domaines de pratique](pmbok.md), [Cycle de vie](cycle-de-vie.md) · **Sert à** : refermer le fil prédictif — le [portefeuille de projets](../fil-4-pilotage/portefeuille.md) et les [approches hybrides](../fil-4-pilotage/hybrides.md) gouvernent à leur tour des parties prenantes
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (communication et organisation du projet) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « parties prenantes »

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

## Exercice 1 — Registre et canaux d'une ligne d'embouteillage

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

![Graphe — Exercice 1 : les canaux passent de 36 à 9 acteurs, à 55 à 11 et à 78 à 13 ; deux acteurs de plus créent 19 canaux supplémentaires](img/parties-prenantes-exo1-graphe.svg)

**Sur le graphe.**

- **Barres.** $c(9) = 36$, $c(11) = 55$ et $c(13) = 78$.
- **Écart.** De la première à la deuxième barre, +19 canaux : plus de la moitié de la première barre.
- **Interprétation.** La croissance en $n^2$ surprend toujours : +22 % d'acteurs donnent +53 % de canaux.

## Exercice 2 — Le circuit de validation qui fait glisser le projet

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

![Graphe — Exercice 2 : 72 jours de validation séquentielle contre 12 jours en RACI, 60 jours gagnés, soit 480 k€ à 8 k€ par jour](img/parties-prenantes-exo2-graphe.svg)

**Sur le graphe.**

- **Barre orange.** 72 jours : $6 \times 4 \times 3$.
- **Barre verte.** 12 jours : $4 \times 3$.
- **Interprétation.** $72 / 12 = 6$, le nombre de valideurs : en séquentiel chaque valideur ajouté allonge la durée, en parallèle il ne change rien.

## Exercice 3 — Le client pilote qui menace de bloquer (exercice pivot : décision)

Le jalon de lancement en série est dans 4 semaines. Le client pilote clé (30 % du volume) n'a pas signé le plan de qualification, et son doute est connu. S'il bloque au jalon : 15 jours ouvrés de retard à 12 k€ par jour, soit 180 k€.

Trois options :

- **A**, réunions formelles avec les 5 clients pilotes : accord en 10 jours ouvrés de plus, le jalon glisse de 2 semaines, mais le risque de blocage tombe à 0 % ;
- **B**, atelier ciblé de 2 jours avec le client clé et essais complémentaires (6 k€) : la probabilité de blocage passe de 30 % à 5 % ;
- **C**, ne rien faire et traiter l'objection au jalon.

1. Calculer la dépense attendue des trois options.
2. Classer les options et choisir.
3. Qui doit décider, et à quel moment ?

![Dessin — Exercice 3 : trois cartes d'options, A 120 k€ certains, B 15 k€ attendus avec badge décision retenue, C 54 k€ attendus avec un pire cas à 180 k€](img/parties-prenantes-exo3-decision.svg)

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
| Choisir face à un influenceur | Espérance de chaque option, avant le jalon | Exercice 3 |

# Ressources et liens

- [Rechercher : stakeholder analysis power interest grid](https://www.youtube.com/results?search_query=stakeholder+analysis+power+interest+grid+project+management)
- [Rechercher : plan de communication de projet](https://www.youtube.com/results?search_query=plan+de+communication+projet+management)
- [Rechercher : RACI matrix project management](https://www.youtube.com/results?search_query=RACI+matrix+project+management+explained)
- [Rechercher : PMBOK domaine parties prenantes](https://www.youtube.com/results?search_query=pmbok+stakeholder+performance+domain)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
