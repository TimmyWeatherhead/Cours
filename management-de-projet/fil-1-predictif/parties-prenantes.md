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

Les six maillons précédents ont outillé le « quoi » : le [cycle de vie](cycle-de-vie.md) découpe les phases, [Waterfall et le chemin critique](waterfall-chemin-critique.md) séquencent, [PRINCE2](prince2.md) et [Stage-Gate](stage-gate.md) encadrent les décisions, le [PMBOK](pmbok.md) range tout dans une boîte à outils. Mais sur le terrain, la première cause d'échec n'est jamais un planning mal fait : c'est un acteur oublié qui surgit au pire moment. La refonte d'un atelier de conditionnement peut être propre sur tous les indicateurs (CPI, SPI, jalons) et s'effondrer au jalon de mise en service parce qu'une personne qui n'a jamais été invitée à une réunion dispose du seul avis que la loi exige. Ce maillon traite le domaine n° 1 du PMBOK : **parties prenantes** — qui gagne, qui perd, qui décide, qui bloque, et à quel rythme on parle à chacun.

::: facile
Un bon planning suffit rarement.
Beaucoup de projets échouent à cause des personnes.
Il faut donc connaître toutes les **parties prenantes**.
Ce sont les personnes que le projet touche.
:::

## Le caste : énumérer sans en oublier, puis nommer le rôle

Tout commence par une liste — le **caste** — construite avec une règle simple : on énumère jusqu'à ce que la question « qui peut, par la loi ou par le contrat, empêcher la mise en service ? » ne trouve plus de réponse nouvelle. Pour la refonte de l'atelier de conditionnement, la liste s'arrête à 11 acteurs, chacun porteur d'un rôle précis :

| Acteur | Rôle | Ce qu'il apporte ou exige |
|---|---|---|
| Direction | décideur | finance l'enveloppe de 1 240 k€, arbitre les écarts |
| Production | contributeur | spécifie la cadence, accueillera la ligne |
| Maintenance | contributeur | implantation, énergie, pièces de rechange |
| Achats | contributeur | contrats fournisseurs, délais |
| RH (paie et URSSAF) | contributeur | formation, postes, exonérations apprentissage |
| Fournisseurs | contributeurs | fournissent et installent la ligne |
| HSE | valideur | avis de conformité machine, obligatoire pour la mise en service |
| Qualité | valideur | plan de qualification, obligatoire pour le lancement série |
| Comité d'entreprise | influenceur | consultation légale sur l'emploi et les conditions de travail |
| Clients pilotes | influenceurs | adoptent la nouvelle ligne — ou la rejettent |
| Voisinage | subi | subit le bruit et le trafic camions |

La règle qui sauve les projets : **un rôle manque dans le caste, un blocage apparaît au jalon final**. Les valideurs (HSE, qualité) sont les plus dangereux à oublier, car leur accord conditionne légalement des jalons ; les « subis » (voisinage) le sont presque autant, car ils peuvent saisir des tiers dès le premier désagrément.

::: facile
On fait la liste de toutes les parties prenantes.
Cette liste s'appelle le **caste**.
On note le rôle de chaque personne.
Une personne oubliée peut bloquer le projet à la fin.
:::

## La matrice pouvoir / intérêt : hiérarchiser l'effort

Onze acteurs, mais pas onze relations au même niveau : un chef de projet a environ un jour par semaine pour la communication, il faut donc choisir où le dépenser. La **matrice pouvoir / intérêt** croise deux axes : le pouvoir (décider, bloquer, financer) et l'intérêt (le poids du projet dans les préoccupations de l'acteur). Quatre quadrants, quatre stratégies :

```mermaid
flowchart TB
    ID["1. Identifier<br/>caste exhaustif : 11 acteurs"] --> CL["2. Classer<br/>matrice pouvoir / intérêt"]
    CL --> CO["3. Communiquer<br/>plan : message, canal, fréquence"]
    CO --> RA["4. Décider<br/>RACI : un seul R et un seul A par livrable"]
    RA --> OP["5. Traiter les oppositions<br/>qui perd quoi, qui peut bloquer"]
    OP -->|à chaque jalon| CL
```

![Dessin 1 — Matrice pouvoir / intérêt des 11 parties prenantes : direction, production, HSE et qualité en « gérer de près », CSE et clients pilotes en « satisfaire », maintenance, achats, RH et fournisseurs en « tenir informé », voisinage en « surveiller »](img/parties-prenantes-matrice.svg)

Le dessin 1 place les 11 acteurs : 4 en « gérer de près » (direction, production, HSE, qualité), 2 en « satisfaire » (CSE, clients pilotes), 4 en « tenir informé » (maintenance, achats, RH, fournisseurs), 1 en « surveiller » (voisinage). Le point contre-intuitif : HSE a un intérêt modeste — il ne regarde que son domaine — mais un pouvoir de blocage maximal, donc il monte dans le quadrant supérieur droit. On classe sur le **produit des deux axes**, pas sur l'un seulement.

> **À retenir** : le caste énumère sans oublier, la matrice hiérarchise l'effort — et un valideur oublié vaut plus qu'un décideur mal informé.

::: facile
On classe les personnes avec 2 questions.
A-t-elle du **pouvoir** sur le projet ?
A-t-elle de l'**intérêt** pour le projet ?
On s'occupe surtout des personnes qui ont les 2.
:::

# Les règles et les indicateurs

## Un plan de communication chiffré par partie prenante

La matrice classe ; le plan de communication engage. Sans lui, la communication se fait « quand on y pense », c'est-à-dire jamais au bon moment et jamais par la bonne personne. La règle : chaque partie prenante du caste reçoit une ligne avec **message, canal, fréquence, émetteur** — et une fréquence chiffrée, sinon rien ne se mesure. Sur les 9 mois du projet (190 jours ouvrés, 36 semaines) :

| Acteur | Message clé | Canal | Fréquence | Émetteur |
|---|---|---|---|---|
| Direction | écarts > 5 % budget ou délai, décisions | COPIL, compte rendu 2 pages | mensuelle (9) | chef de projet |
| Production | cadence, arrêts prévus, formation | point 15 min + tableau | quotidienne (~190) | chef de projet |
| HSE | conformité machine, preuves | revue de conformité, dossier signé | à chaque livrable (5) | chef de projet |
| Qualité | plan de qualification, essais | revue qualité | à chaque jalon (4) | chef de projet |
| Maintenance | implantation, énergie, pièces | fiche technique + point | bimensuelle (18) | ingénieur projet |
| Achats | commandes, délais fournisseurs | registre achats + point | hebdomadaire (36) | chef de projet |
| RH | postes, formation, primes | note + réunion | mensuelle (9) | DRH |
| Fournisseurs | spécifications, pénalités, PV | réunion technique + écrits | hebdomadaire (36) | achats |
| Comité d'entreprise | emploi, conditions de travail | réunion d'information + CR | aux jalons (3) | direction |
| Clients pilotes | essais, critères d'acceptation | visite + rapport d'essai | à chaque campagne (4) | chef de projet |
| Voisinage | travaux, trafic, horaires | panneau + courrier | à chaque phase (3) | direction |

Le total se vérifie en additionnant les fréquences : 9 + 190 + 5 + 4 + 18 + 36 + 9 + 36 + 3 + 4 + 3 = **317 communications planifiées** sur 9 mois ✓. Deux choix comptent autant que les chiffres. D'abord l'**émetteur** : si tout part du chef de projet, il devient un goulot — la direction parle au CSE, les achats aux fournisseurs, le DRH aux opérateurs. Ensuite la **fréquence** doit suivre le quadrant : quotidien pour la production (« gérer de près »), trois fois en 9 mois pour le voisinage (« surveiller »), pas l'inverse.

## Le RACI : un seul R et un seul A par livrable

Le plan de communication dit à qui l'on parle ; le RACI dit qui décide. Sur chaque livrable, quatre lettres : **R** (réalise), **A** (approuve — un seul, sinon personne n'approuve), **C** (consulté avant décision), **I** (informé après). La règle existe pour prévenir l'échec le plus banal du terrain : le livrable envoyé « à tous pour avis », que personne ne signe officiellement, et que chacun croit validé par quelqu'un d'autre. Huit livrables sur le projet de conditionnement :

![Dessin 2 — RACI des 8 livrables : le chef de projet réalise 6 livrables, la direction approuve 5, HSE approuve le dossier conformité et le PV de mise en service, qualité approuve le plan de qualification](img/parties-prenantes-raci.svg)

Ce que cela représente. Le dessin 2 se lit ligne par ligne : chaque ligne porte exactement un R (bleu) et un A (orange). Le chef de projet réalise 6 livrables sur 8 — le sien est un rôle de montage, de rédaction et de tenue des délais — ; la direction approuve 5 sur 8, car chaque A porte un engagement de l'enveloppe ; HSE approuve les 2 livrables qui conditionnent légalement la mise en service. Vérification : 8 lignes × 1 A = 8 approbations, dont 5 direction + 2 HSE + 1 qualité = 8 ✓. Si une ligne porte deux A, le livrable n'a plus de décideur ; si elle n'en a aucun, il n'a pas de validation opposable.

## L'analyse des oppositions : qui perd quoi

Un acteur ne s'oppose jamais « pour rien » : il perd quelque chose. L'analyser avant, c'est désamorcer l'opposition au moment où elle coûte une conversation, pas au jalon où elle coûte des semaines. Pour la refonte de l'atelier :

| Acteur | Ce qu'il perd | Réponse du projet |
|---|---|---|
| Production | 3 semaines de ligne à l'arrêt pendant le montage | stocks tampons + fabrication anticipée |
| Opérateurs (via RH, CSE) | postes transformés, nouvelle cadence | plan de formation, 2 créations de postes |
| Fournisseur historique | l'entretien de l'ancienne ligne (90 k€/an) | contrat de maintenance de la nouvelle ligne |
| Voisinage | +12 camions par jour, bruit des essais | horaires contractualisés, panneau d'information |
| Clients pilotes | 1 campagne d'essais déplacée | priorité sur la première production |

Chaque ligne est une négociation à mener **avant** les travaux. Le fournisseur qui perd un contrat de 90 k€/an et n'a pas eu d'entretien devient un fournisseur lent sur les pièces ; l'opérateur informé par la rumeur devient un opposant informé.

## Indicateur : le coût du silencieux qui bloque au jalon final

Le chiffre qui fait voter un budget de communication. Scénario : l'avis de conformité machine de HSE n'a jamais été demandé — pas de conflit, juste un silence. Il est découvert au jalon de mise en service. Il faut 2 semaines d'étude de risques complémentaire, 2 semaines de pose des protections et 2 semaines de contre-essais : 6 semaines, soit 30 jours ouvrés. Chaque jour sans la nouvelle ligne coûte la marge qu'elle aurait produit : +2 500 unités/jour × 7,2 € = 18 k€/jour. Le coût se calcule en trois lignes :

$$\text{marge manquée} = 30 \text{ jours} \times 18 \text{ k€} = 540 \text{ k€}$$

$$\text{correctifs} = 40 + 45 = 85 \text{ k€}$$

$$\text{total} = 540 + 85 = 625 \text{ k€}$$

Soit 625 / 1 240 = **50,4 % de l'enveloppe du projet**, détruite par une réunion de cadrage de 2 heures (4 personnes à 55 €/h = 440 €) qui n'a pas eu lieu : un rapport de 625 000 / 440 ≈ 1 420. La leçon n'est pas « HSE est dangereux », elle est structurelle : **le coût d'un acteur oublié croît avec le retard de sa découverte** — quelques centaines d'euros au jalon d'études, la moitié du budget au jalon final.

## Indicateur : le coût de coordination — n(n−1)/2 canaux

Dernière règle, la plus contre-intuitive : communiquer avec plus d'acteurs coûte plus vite qu'on ne croit. Chaque acteur ajouté doit pouvoir échanger avec tous les autres : le nombre de canaux vaut :

$$\text{canaux} = \frac{n(n-1)}{2}$$

À 11 acteurs : 11 × 10 / 2 = 55 canaux. Chaque canal coûte du temps — supposons 2 h/mois de mise en cohérence à 60 €/h : 55 × 2 × 60 = 6 600 €/mois, soit 59 400 € sur 9 mois, près de 5 % de l'enveloppe, rien que pour se parler.

![Dessin 3 — La courbe des canaux n(n−1)/2 grimpe plus vite que la droite des délais de validation : 10 canaux à 5 acteurs, 28 à 8, 55 à 11, 105 à 15](img/parties-prenantes-canaux.svg)

Ce que cela représente. Le dessin 3 superpose deux courbes : les canaux (bleu), qui croissent comme n², et les jours de validation (orange, 3 jours par acteur), qui croissent comme n. L'écart entre les deux est le message : ajouter un valideur ajoute 3 jours, mais ajouter un interlocuteur ajoute n canaux. C'est la justification mathématique du RACI : réduire le nombre d'acteurs impliqués par livrable n'est pas de l'autoritarisme, c'est de l'arithmétique.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Caste | Liste exhaustive des parties prenantes | 11 acteurs, fermée quand plus aucun bloqueur potentiel n'émerge |
| Rôle | Décideur, contributeur, valideur, influenceur, subi | HSE : valideur, pouvoir de blocage légal |
| Matrice pouvoir / intérêt | 4 quadrants, 4 stratégies | HSE en « gérer de près » malgré un intérêt étroit |
| Plan de communication | Message, canal, fréquence, émetteur par acteur | 317 communications planifiées sur 9 mois |
| RACI | Réalise, approuve (1 seul), consulté, informé | 8 livrables, 8 approbations |
| Canaux | Paires d'acteurs qui doivent se parler | n(n−1)/2 : 55 à 11 acteurs |
| Silencieux | Acteur qui ne demande rien et peut bloquer | Accord HSE : 625 k€ au jalon final |
| COPIL | Comité de pilotage, instance de décision | Mensuel, compte rendu 2 pages |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    CY["Cycle de vie<br/>phases et jalons"] --> PB["PMBOK<br/>7 domaines de performance"]
    PB --> PP["Parties prenantes<br/>caste, matrice, RACI"]
    PP --> PORT["Fil 4 : portefeuille<br/>gouverner les sponsors"]
    PP --> HY["Fil 4 : hybrides<br/>aligner les acteurs"]
```

**Vient des maillons précédents.** Ce maillon referme le fil prédictif : cycle de vie, cycle en V, Waterfall et chemin critique, PRINCE2, Stage-Gate, [PMBOK](pmbok.md) — six étapes qui ont construit « définir avant de faire, contrôler ce qui est défini ». Le [PMBOK](pmbok.md) a nommé « parties prenantes » comme premier domaine de performance ; ce chapitre l'outille. Les jalons du [cycle de vie](cycle-de-vie.md) donnent le rythme auquel relire la matrice, et les portes [Stage-Gate](stage-gate.md) donnent les moments où un silencieux fait le plus de dégâts : c'est à une porte que l'accord HSE manquant a été découvert.

**Sert aux derniers maillons du fil, puis au-delà.** Cité en texte, ce que ce maillon prépare : la gouvernance de [portefeuille](../fil-4-pilotage/portefeuille.md) n'est rien d'autre qu'une matrice pouvoir / intérêt portée au niveau de la direction — les sponsors de 20 projets tiennent dans les mêmes 4 quadrants ; et les [approches hybrides](../fil-4-pilotage/hybrides.md) exigent d'aligner des acteurs habitués au prédictif avec des équipes itératives — c'est un problème de parties prenantes avant d'être un problème de méthode. Le fil 2 (agilité) en tirera la même leçon par la porte du *product owner* : le backlog est un caste mis en ordre de priorité.

# Exemple travaillé

**Le cas** : la refonte d'un atelier de conditionnement. Enveloppe 1 240 k€, 9 mois, 3 phases ([cycle de vie](cycle-de-vie.md)) : études (3 mois), travaux (4 mois), mise en service (2 mois). Objectif : passer la cadence de 600 à 850 unités par heure en 2 équipes (10 h de cadence), soit +250 unités/h × 10 h = +2 500 unités par jour, à 7,2 € de marge unitaire.

**Étape 1 — Caste exhaustif (les 11 acteurs et leurs rôles).** Le chef de projet dresse la liste avec la règle de fermeture : « qui peut empêcher la mise en service ? ». Elle produit les valideurs HSE et qualité, absents de la première ébauche qui ne comptait que la direction et la production. Les 11 acteurs et leurs rôles sont ceux du tableau de la première section : 1 décideur, 2 valideurs, 5 contributeurs (production, maintenance, achats, RH, fournisseurs), 2 influenceurs (CSE, clients pilotes), 1 subi (voisinage).

**Étape 2 — Matrice pouvoir / intérêt.** Positionnement des 11 acteurs sur le dessin 1 : 4 en « gérer de près », 2 en « satisfaire », 4 en « tenir informé », 1 en « surveiller ». Décision qui en découle : HSE intègre le COPIL comme invité permanent dès la phase d'études — pas pour l'intérêt qu'il porte au projet, mais pour le pouvoir qu'il détient sur le jalon final.

**Étape 3 — Plan de communication chiffré.** Une ligne par acteur (tableau de la section règles) : 317 communications planifiées sur 9 mois. Le coût de coordination se vérifie au calculateur :

```python run
# Coût de coordination : canaux n(n-1)/2 pour 5 a 15 acteurs
print(" n  canaux   coût/mois (2h x 60 EUR/canal)   coût sur 9 mois")
for n in range(5, 16):
    canaux = n * (n - 1) // 2
    mensuel = canaux * 2 * 60
    print(f"{n:>2}  {canaux:>5}    {mensuel:>6} EUR                {mensuel * 9:>7} EUR")

# Le projet de conditionnement
n = 11
canaux = n * (n - 1) // 2
print(f"\nProjet : n = {n} -> {canaux} canaux, {canaux * 2 * 60} EUR/mois, "
      f"{canaux * 2 * 60 * 9} EUR sur 9 mois")
print(f"Part de l'enveloppe : {canaux * 2 * 60 * 9 / 1240000:.1%}")
```

Le script affiche les canaux 10, 15, 21, 28, 36, 45, 55, 66, 78, 91, 105 pour n = 5 à 15 ; à n = 11 : 55 canaux, 6 600 €/mois, 59 400 € sur 9 mois, soit 4,8 % de l'enveloppe. Vérification : 55 × 120 = 6 600 ✓ ; 6 600 × 9 = 59 400 ✓ ; 59 400 / 1 240 000 = 4,8 % ✓.

**Étape 4 — RACI sur les 8 livrables.** Charte, spécifications, planning, dossier de conformité machine, plan de qualification, plan de formation, dossier de consultation CSE, PV de mise en service (dessin 2). Le chef de projet réalise 6 livrables, la direction approuve 5, HSE 2, qualité 1 — 8 approbations pour 8 lignes ✓.

**Étape 5 — Oppositions et silencieux.** L'analyse « qui perd quoi » est menée en phase d'études et chaque perte reçoit sa réponse (tableau de la section règles). La contre-épreuve raconte ce qui se passe sans elle : dans une usine sœur, l'accord HSE n'avait jamais été demandé ; découvert au jalon de mise en service, il a coûté 6 semaines :

![Dessin 5 — Graphe exact : coût cumulé du retard HSE, 18 k€ par jour de marge manquée plus les correctifs de 40 k€ au jour 10 et 45 k€ au jour 20, jusqu'à 625 k€ au jour 30, contre l'enveloppe de 1 240 k€](img/parties-prenantes-retard-hse.svg)

**Sur le graphe.** La courbe bleue cumule marge manquée et correctifs : elle grimpe à 18 k€ par jour (pente = 2 500 unités × 7,2 €), marque une marche de +40 k€ au jour 10 (protections) et de +45 k€ au jour 20 (contre-essais), et s'arrête à 540 + 85 = 625 k€ au jour 30. La pointillée verte montre la marge seule : l'écart entre les deux courbes, 625 − 540 = 85 k€, est la part qui aurait été évitable même en découvrant le problème en retard, avec un cadrage HSE anticipé. La ligne violette de l'enveloppe (1 240 k€) met le chiffre à l'échelle : 625 / 1 240 = 50,4 % du budget projet, pour une réunion de 440 €.

# Pièges classiques

> **Piège classique** : dresser le caste des décideurs seuls. La liste « direction, production, achats » paraît complète parce qu'elle contient ceux qui paient — mais pas ceux qui signent. Conséquence mesurée plus haut : l'accord HSE non demandé coûte 625 k€, soit 50,4 % de l'enveloppe, découvert au jalon final. Détection : relire le caste avec les cinq rôles cochés un par un, et poser la question « qui peut, par la loi ou par le contrat, interdire la mise en service ? » — si aucune réponse ne figure dans la liste, elle n'est pas fermée.

> **Piège n°2** : figer la matrice une fois pour toutes. Les positions bougent au fil des jalons : le client pilote classé « surveiller » devient « gérer de près » dès le premier essai en demi-teinte ; le voisinage devient bloqueur le jour où les camions dépassent les horaires promis — un recours coûte des mois. Détection : relire la matrice à chaque jalon (4 fois sur le projet) et consigner chaque changement dans le compte rendu de COPIL ; une matrice qui n'a jamais bougé en 9 mois est une matrice qu'on ne relit pas.

> **Piège n°3** : « tout le monde est consulté » — la validation qui explose. Un dossier de conformité envoyé à 8 personnes « pour avis », chacune rendant en 3 jours et lisant la version retouchée du précédent : 8 × 3 = 24 jours par version, et 4 versions de dossier = 96 jours, près de 5 mois. Avec un RACI (1 approbateur, consultés en parallèle) : 3 jours par version, 12 jours au total — 8 fois plus rapide. Détection : mesurer le délai de validation par livrable ; quand il dépasse le double du temps de rédaction du livrable, la consultation a remplacé la décision.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Caste et canaux d'une ligne d'embouteillage

Un projet de nouvelle ligne d'embouteillage a identifié 9 parties prenantes. Deux acteurs supplémentaires apparaissent en phase d'études : le bureau de contrôle (valideur réglementaire) et une association de riverains. L'hypothèse de coût est la même que dans le cours : 2 h/mois par canal à 60 €/h.

1. Calculer le nombre de canaux à 9 puis à 11 acteurs.
2. Calculer l'augmentation en canaux et en euros par mois.
3. Quel rôle du caste aurait dû faire identifier le bureau de contrôle dès le départ ?

**Solution.**

1. À 9 acteurs : 9 × 8 / 2 = 36 canaux. À 11 acteurs : 11 × 10 / 2 = 55 canaux.
2. L'augmentation vaut 55 − 36 = 19 canaux, soit 19 × 2 × 60 = 2 280 €/mois de plus — et le total passe à 55 × 120 = 6 600 €/mois. Vérification : 19 × 120 = 2 280 ✓.
3. Le rôle de **valideur** : un acteur qui détient un avis réglementaire obligatoire doit figurer dans le caste dès la fermeture de la liste, quelle que soit la phase où son avis sera requis.

![Graphe — Exercice 1 : les canaux passent de 36 à 9 acteurs, à 55 à 11 et à 78 à 13 ; deux acteurs de plus créent 19 canaux supplémentaires](img/parties-prenantes-exo1-graphe.svg)

**Sur le graphe.** Les trois barres valent n(n−1)/2 : 36 (9 × 8/2), 55 (11 × 10/2) et 78 (13 × 12/2). L'écart entre la première et la seconde barre, 19 canaux, est plus grand que la moitié de la première barre : ajouter 2 acteurs sur 9 fait croître les canaux de 53 % (19/36 = 0,53), pas de 22 % — la croissance en n² frappe toujours par la deuxième lecture du chiffre.

## Exercice 2 — Le plan de validation qui fait glisser le projet

Le dossier de qualification d'un produit est relu par 6 valideurs. Chacun rend en 4 jours. L'organisation actuelle est séquentielle (chacun relit la version retouchée par le précédent) et le dossier subit 3 versions. Un jour de retard sur le lancement coûte 8 k€ de marge.

1. Calculer la durée de validation en séquentiel, puis en organisé (1 approbateur, 5 consultés en parallèle).
2. Calculer les jours gagnés et leur valeur.
3. Quelle règle du RACI explique l'écart ?

**Solution.**

1. Séquentiel : 6 × 4 × 3 = 72 jours. Organisé : 4 × 3 = 12 jours — un seul cycle de 4 jours par version, les 5 consultés relisent en parallèle.
2. Jours gagnés : 72 − 12 = 60 jours, soit 60 × 8 = 480 k€ de marge préservée. Vérification : l'ordre de grandeur tient — 60 jours ouvrés ≈ 3 mois de retard évité sur un lancement à 8 k€/jour ✓.
3. La règle du **A unique** : une seule personne approuve, les consultés s'expriment ensemble et non les uns après les autres — le temps de validation devient constant, indépendant du nombre de consultés.

![Graphe — Exercice 2 : 72 jours de validation séquentielle contre 12 jours en RACI, 60 jours gagnés, soit 480 k€ à 8 k€ par jour](img/parties-prenantes-exo2-graphe.svg)

**Sur le graphe.** La barre orange mesure 72 jours (6 valideurs × 4 jours × 3 versions) et la barre verte 12 jours (4 jours × 3 versions) : le rapport des deux vaut exactement le nombre de valideurs, 72 / 12 = 6. En séquentiel, chaque valideur ajouté multiplie la durée ; en organisé, il ne change rien — c'est toute la différence entre une file d'attente et une réunion.

## Exercice 3 — Le client pilote qui menace de bloquer (exercice pivot : décision)

Jalon de lancement série dans 4 semaines. Le client pilote clé (30 % du volume) n'a pas signé le plan de qualification et son doute est connu. S'il bloque au jalon : 15 jours ouvrés de retard à 12 k€/jour de marge manquée = 180 k€. Trois options : **A** — réunions formelles avec les 5 clients pilotes : consensus en 10 jours ouvrés de plus, le jalon glisse de 2 semaines, risque de blocage 0 % ; **B** — atelier ciblé de 2 jours avec le client clé et essais complémentaires (6 k€) : probabilité de blocage ramenée de 30 % à 5 % ; **C** — ne rien faire et traiter l'objection au jalon.

1. Calculer la dépense attendue des trois options.
2. Classer les options et choisir.
3. Qui doit décider, et à quel moment ?

![Dessin — Exercice 3 : trois cartes d'options, A 120 k€ certains, B 15 k€ attendus avec badge décision retenue, C 54 k€ attendus avec un pire cas à 180 k€](img/parties-prenantes-exo3-decision.svg)

**Solution.**

1. Option A : le glissement est certain, 10 jours × 12 k€ = 120 k€. Option B : 6 k€ certains plus l'espérance du risque résiduel :

$$E_B = 6 + 0{,}05 \times 180 = 6 + 9 = 15 \text{ k€}$$

Option C : l'espérance du blocage, sans dépense préalable :

$$E_C = 0{,}30 \times 180 = 54 \text{ k€}$$

2. Classement : B (15 k€) < C (54 k€) < A (120 k€). On retient **B** : la dépense certaine de 6 k€ achète une division par 6 de la probabilité de blocage, et le jalon tient. L'option C paraît gratuite mais embarque un pire cas de 180 k€, exactement le scénario du « silencieux » du cours ; l'option A règle le problème à coup sûr, mais après l'échéance — le consensus obtenu arrive avec le jalon déjà glissé de 2 semaines. Vérification : 15 < 54 < 120 ✓.

3. Le chef de projet propose, le **COPIL décide** — c'est un engagement de planning et 6 k€ de budget, dans sa délégation, mais le client clé est un influenceur que la direction doit accompagner : la réunion de décision se tient **cette semaine**, 3 semaines avant le jalon, pas au jalon. C'est la règle générale du chapitre : on traite une opposition quand elle coûte une conversation, jamais quand elle coûte un jalon.

**Sur le graphe.** Les trois cartes comparent deux choses à la fois : la dépense attendue (120, 15, 54 k€) et le moment de la décision. La carte B gagne sur les deux axes ; la carte C affiche un chiffre trois fois plus bas que A mais cache le pire cas (180 k€) en dernière ligne, et la carte A affiche une certitude (0 % de risque) qui est en réalité son défaut : elle est sûre de résoudre le problème trop tard. On lit les cartes en colonne, jamais en comparant un seul chiffre.

# Ce qu'il faut retenir

- Le caste ferme la liste des acteurs avec la question « qui peut empêcher la mise en service ? » — pas avec la liste des gens qu'on connaît.

  - $\boldsymbol{5 \text{ rôles} : \text{décideur, contributeur, valideur, influenceur, subi}}$
- La matrice pouvoir / intérêt hiérarchise l'effort de communication : quatre quadrants, quatre stratégies.

  - $\boldsymbol{\text{gérer de près, satisfaire, tenir informé, surveiller}}$
- Un plan de communication ne vaut que chiffré : message, canal, fréquence, émetteur pour chaque acteur.

  - $\boldsymbol{317 \text{ communications planifiées sur 9 mois}}$
- Le nombre de canaux de coordination croît comme le carré du nombre d'acteurs.

  - $\boldsymbol{\text{canaux} = \frac{n(n-1)}{2} \quad (55 \text{ à } n = 11)}$
- Chaque livrable porte exactement un réalisateur et un approbateur : le RACI rend la validation opposable et courte.

  - $\boldsymbol{1 \text{ seul } A \text{ par livrable} \Rightarrow t_{\text{validation}} = 3 \text{ jours, pas } 3n}$
- Un acteur oublié coûte d'autant plus cher qu'on le découvre tard : le silencieux bloque au jalon final.

  - $\boldsymbol{\text{coût} = 30 \text{ j} \times 18 \text{ k€} + 85 \text{ k€} = 625 \text{ k€}}$
- On traite une opposition quand elle coûte une conversation, pas quand elle coûte un jalon.

  - $\boldsymbol{E_B = 6 + 0{,}05 \times 180 = 15 \text{ k€} < 54 \text{ k€} < 120 \text{ k€}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lister les acteurs sans en oublier | Caste fermé par la question du bloqueur légal | Ce que la méthode représente |
| Nommer le rôle de chacun | Décideur, contributeur, valideur, influenceur, subi | Ce que la méthode représente |
| Prioriser l'effort de communication | Matrice pouvoir / intérêt, 4 quadrants | Dessin 1 |
| Engager la communication | Plan chiffré : message, canal, fréquence, émetteur | Les règles et les indicateurs |
| Rendre une validation opposable | RACI : 1 R, 1 A par livrable | Dessin 2 |
| Anticiper les oppositions | Tableau « qui perd quoi » + réponse | L'analyse des oppositions |
| Chiffrer le risque d'un oubli | Jours de retard × marge/jour + correctifs | Coût du silencieux |
| Dimensionner la coordination | Canaux = n(n−1)/2 | Dessin 3 |
| Couper une consultation qui dérape | Validation > 2 × temps de rédaction → RACI | Piège n°3 |
| Choisir face à un influenceur | Espérance de chaque option, avant le jalon | Exercice 3 |

# Ressources et liens

- [Rechercher : stakeholder analysis power interest grid](https://www.youtube.com/results?search_query=stakeholder+analysis+power+interest+grid+project+management)
- [Rechercher : plan de communication de projet](https://www.youtube.com/results?search_query=plan+de+communication+projet+management)
- [Rechercher : RACI matrix project management](https://www.youtube.com/results?search_query=RACI+matrix+project+management+explained)
- [Rechercher : PMBOK domaine parties prenantes](https://www.youtube.com/results?search_query=pmbok+stakeholder+performance+domain)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
