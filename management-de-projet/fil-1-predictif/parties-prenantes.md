---
id: Timmy-MGT-PRE-PPRE-001
titre: Parties prenantes : qui décide, qui bloque, qui aide
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [transversal, parties-prenantes, communication]
ordre: 7
resume: Un projet bien planifié peut échouer parce qu'une personne a été oubliée. Le cours apprend à lister les acteurs, à les classer selon leur pouvoir et leur intérêt, à prévoir la communication et à écrire qui approuve chaque livrable.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Vient de** : [PMBOK et domaines de performance](pmbok.md), [Cycle de vie](cycle-de-vie.md) · **Sert à** : [Contrats et achats](contrats-achats.md), [Portefeuille de projets](../fil-4-pilotage/portefeuille.md), [Approches hybrides](../fil-4-pilotage/hybrides.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « parties prenantes »

**À la fin de ce cours, vous saurez :**

- contrôler un tableau RACI et corriger ses défauts (exercice 1) ;
- compter les canaux de communication et réduire leur nombre (exercices 2 et 5) ;
- calculer le temps gagné par une relecture bien organisée (exercice 3) ;
- vérifier qu'un plan de communication tient dans un agenda (exercice 4) ;
- choisir quoi faire face à un acteur qui risque de bloquer (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Un planning parfait ne suffit pas

Une usine remplace une ligne de conditionnement. Le budget est tenu, le planning aussi. Le jour du démarrage, le service sécurité refuse de signer : personne ne lui avait demandé son avis. La ligne attend six semaines.

Une **partie prenante** est une personne ou un groupe que le projet touche, ou qui peut agir sur lui. Le responsable de la sécurité en est une. Le voisin qui entendra les camions aussi.

La méthode tient en cinq étapes, que l'on reprend à chaque jalon :

```mermaid
flowchart TB
    ID["1. Lister<br/>le registre"] --> CL["2. Classer<br/>pouvoir et intérêt"]
    CL --> CO["3. Prévoir la communication<br/>message, moyen, fréquence"]
    CO --> RA["4. Dire qui approuve<br/>tableau RACI"]
    RA --> OP["5. Traiter les oppositions<br/>qui perd quoi"]
    OP -->|"au jalon suivant"| CL
```

::: facile
Une **partie prenante** est une personne que le projet touche.
Elle peut aider le projet.
Elle peut aussi le bloquer.
Il faut donc connaître toutes ces personnes, dès le début.
:::

## Le registre : la liste de tout le monde

Le **registre des parties prenantes** est la liste des acteurs, avec leur rôle. Pour ne pas en oublier, on cherche quelqu'un dans chacun de ces cinq rôles :

| Rôle | Ce qu'il fait | Dans l'usine du cours |
|---|---|---|
| Décideur | paie et arbitre | direction |
| Contributeur | travaille pour le projet | production, maintenance, achats, ressources humaines (RH), fournisseurs |
| Valideur | donne un accord obligatoire | service hygiène, sécurité, environnement (HSE) ; qualité |
| Influenceur | son avis pèse, sans signature | comité social et économique (CSE), clients pilotes |
| Touché | subit les effets | voisinage |

Cela fait 11 acteurs. La question qui ferme la liste est : « **qui peut empêcher la mise en service, par la loi, par un contrat ou par une règle de l'entreprise ?** »

Les valideurs sont les plus dangereux à oublier. Ils ne demandent rien, et un jour on a besoin de leur signature.

Certains avis sont prévus par la loi. En France, dans les entreprises d'au moins 50 salariés, l'employeur consulte le CSE avant d'introduire une nouvelle technologie (article L2312-8 du Code du travail).

::: facile
On écrit le nom de toutes les personnes touchées.
Cette liste s'appelle le **registre**.
On note le rôle de chacun.
On cherche surtout ceux qui doivent signer.
:::

## La matrice : à qui donner du temps

Le chef de projet ne peut pas voir 11 acteurs chaque semaine. La **matrice pouvoir / intérêt** l'aide à choisir. Elle pose deux questions :

- **Pouvoir.** Cette personne peut-elle décider, payer ou bloquer ?
- **Intérêt.** Le projet compte-t-il beaucoup pour elle ?

Les deux réponses donnent quatre cases, et une conduite à tenir dans chacune :

| | Intérêt faible | Intérêt fort |
|---|---|---|
| **Pouvoir fort** | satisfaire : répondre à ses exigences, sans la noyer d'informations | gérer de près : l'associer aux décisions |
| **Pouvoir faible** | surveiller : réagir au premier signe | tenir informée : donner des nouvelles régulières |

![Matrice pouvoir / intérêt des 11 parties prenantes : direction, production, HSE et qualité en « gérer de près », CSE et clients pilotes en « satisfaire », maintenance, achats, RH et fournisseurs en « tenir informé », voisinage en « surveiller »](img/parties-prenantes-matrice.svg)

**Sur le schéma.**

- **En haut à droite.** Quatre acteurs, qui prennent le plus de temps au chef de projet.
- **HSE.** Le service ne s'intéresse qu'à la sécurité, mais il peut tout arrêter : on le place avec les acteurs à gérer de près.
- **Interprétation.** La matrice ne dit pas qui est important en général. Elle dit à qui donner du temps maintenant.

> **À retenir** : le registre évite d'oublier quelqu'un, la matrice évite de perdre son temps.

::: facile
On classe les personnes avec 2 questions.
A-t-elle du **pouvoir** sur le projet ?
A-t-elle de l'**intérêt** pour le projet ?
On passe plus de temps avec celles qui ont les 2.
:::

## Quand la méthode aide, quand elle gêne

| Situation | La méthode… | Quoi faire |
|---|---|---|
| Plusieurs services, des signatures obligatoires | **aide** : elle montre les accords à demander tôt | les cinq étapes |
| Une équipe de 4 personnes dans le même bureau | **gêne** : les tableaux prennent plus de temps que la discussion | une réunion courte chaque jour |
| Un conflit ouvert entre deux directeurs | **ne suffit pas** : un tableau ne règle pas un conflit | le porter au comité de pilotage |
| Un produit dont le client change souvent d'avis | **aide peu** : la matrice vieillit vite | faire participer le client à chaque cycle, avec [Scrum](../fil-2-agilite/scrum.md) |

::: facile
La méthode sert quand beaucoup de personnes sont concernées.
Dans une petite équipe, il suffit de se parler.
Les tableaux ne remplacent pas une discussion.
:::

# Les règles et les indicateurs

## Règle 1 : écrire le plan de communication

Cette règle évite de prévenir les gens « quand on y pense ». Chaque acteur du registre reçoit une ligne avec quatre réponses : quel message, par quel moyen, à quelle fréquence, et qui parle.

| Acteur | Message | Moyen | Fréquence | Qui parle |
|---|---|---|---|---|
| Direction | écarts, décisions à prendre | comité de pilotage | une fois par mois | chef de projet |
| Production | arrêts prévus, formation | point de 15 min | chaque jour | chef de projet |
| HSE | preuves de conformité | revue et dossier signé | à chaque livrable | chef de projet |
| Fournisseurs | commandes, retards | réunion et écrit | chaque semaine | achats |
| CSE | emploi, conditions de travail | réunion | aux jalons | direction |
| Voisinage | travaux, camions, horaires | courrier | à chaque phase | direction |

Le comité de pilotage est la réunion où la direction arbitre. La dernière colonne compte autant que les autres : si le chef de projet parle à tout le monde, il n'a plus le temps de conduire le projet.

On vérifie ensuite que le plan est tenable. Pour un acteur à qui l'on parle $f$ fois par mois, pendant $d$ heures, la charge est $f \times d$. La charge du mois est leur somme :

$$Q = f_1 \times d_1 + f_2 \times d_2 + \dots + f_n \times d_n$$

**Ce que cela représente.**

- **Données.** La production prend 20 points de 0,25 h par mois. La direction prend 1 réunion de 4 h, préparation comprise.
- **Résultat.** $Q = 20 \times 0{,}25 + 1 \times 4 = 9$ h par mois.
- **Interprétation.** On compare $Q$ au temps disponible. Un plan trop lourd est abandonné au bout de deux mois.

## Règle 2 : un seul approbateur par livrable

Cette règle évite le document envoyé « à tous pour avis », que chacun croit validé par un autre. Le tableau **RACI** donne une lettre à chaque acteur, pour chaque livrable :

- **R** : il réalise ;
- **A** : il approuve, et il est **seul** à le faire ;
- **C** : il est consulté avant la décision ;
- **I** : il est informé après.

![Tableau RACI de 8 livrables : le chef de projet réalise 6 livrables, la direction en approuve 5, HSE approuve le dossier de conformité et le procès-verbal de mise en service, la qualité approuve le plan de qualification](img/parties-prenantes-raci.svg)

**Sur le schéma.**

- **Chaque ligne.** Un seul A. C'est le premier contrôle à faire.
- **Colonne HSE.** Elle approuve deux livrables : le dossier de conformité et le procès-verbal (PV) de mise en service.
- **Interprétation.** Le chef de projet (CDP) réalise beaucoup, mais n'approuve rien ici. Celui qui rédige n'est pas celui qui approuve.

## Règle 3 : demander ce que chacun perd

Cette règle évite de découvrir une opposition trop tard. Quelqu'un qui s'oppose a souvent une raison : le projet lui retire quelque chose. On cherche cette perte, puis on prépare une réponse.

| Acteur | Ce qu'il perd | Réponse possible |
|---|---|---|
| Production | 3 semaines de ligne arrêtée | fabriquer un stock d'avance |
| Opérateurs | leurs habitudes, parfois leur poste | formation avant l'arrivée de la ligne |
| Ancien fournisseur | un contrat d'entretien de 90 k€ par an | l'inviter à proposer l'entretien de la nouvelle ligne |
| Voisinage | le calme : 12 camions de plus par jour | horaires écrits dans le contrat de transport |

Ces discussions ont lieu avant les travaux. Après, il n'y a plus rien à négocier.

## Règle 4 : limiter les canaux

Cette règle évite les projets où l'on passe son temps à se mettre d'accord. Un **canal** est une paire d'acteurs qui doivent se parler. Si chacun des $n$ acteurs parle à tous les autres, le nombre de canaux est :

$$c(n) = \frac{n\,(n - 1)}{2}$$

La formule est démontrée dans l'exercice 5.

**Ce que cela représente.**

- **Données.** 11 acteurs.
- **Résultat.** $c(11) = (11 \times 10)/2 = 55$ canaux.
- **Interprétation.** Un acteur de plus ajoute 11 canaux d'un coup, car il parle à tous ceux qui sont déjà là.

![Le nombre de canaux n(n−1)/2 grimpe plus vite que la droite des délais de validation : 10 canaux à 5 acteurs, 28 à 8, 55 à 11](img/parties-prenantes-canaux.svg)

**Sur le graphe.**

- **Courbe bleue.** Les canaux : la pente augmente avec $n$.
- **Droite orange.** Une relecture l'un après l'autre, à 3 jours par personne : elle monte régulièrement.
- **Interprétation.** On ne peut pas empêcher la courbe de monter. On peut choisir qui parle à qui.

## Règle 5 : chiffrer un oubli

Cette règle évite de traiter la communication comme un détail. Si l'on découvre un blocage au dernier moment, le coût est :

$$C = J \times m + K$$

où $J$ est le nombre de jours de retard, $m$ la marge perdue par jour et $K$ le coût des corrections.

**Ce que cela représente.**

- **Données.** 10 jours de retard, 5 k€ de marge perdue par jour, 20 k€ de corrections.
- **Résultat.** $C = 10 \times 5 + 20 = 70$ k€.
- **Interprétation.** On compare ce nombre au prix d'une réunion. C'est l'argument qui fait accepter le temps de communication.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| Registre | liste des acteurs et de leur rôle | 11 acteurs |
| Valideur | acteur dont l'accord est obligatoire | HSE |
| Plan de qualification | essais qui prouvent que la ligne fabrique bon | approuvé par la qualité |
| Comité de pilotage | réunion où la direction arbitre | une fois par mois |
| RACI | réalise, approuve, consulté, informé | un seul A par ligne |
| $n$ | nombre d'acteurs | 11 |
| $c(n)$ | nombre de canaux | 55 |
| $f$, $d$ | fréquence par mois, durée en heures | 20 fois 0,25 h |
| $Q$ | charge de communication, en h par mois | 9 h |
| $J$, $m$, $K$ | jours de retard, marge perdue par jour, corrections | 30 j, 18 k€, 85 k€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    CY["Cycle de vie<br/>phases et jalons"] --> PP["Parties prenantes<br/>registre, matrice, RACI"]
    PB["PMBOK<br/>7 domaines"] --> PP
    PP --> CA["Contrats et achats<br/>l'accord avec le fournisseur"]
    PP --> PORT["Portefeuille<br/>les directeurs à convaincre"]
    PP --> HY["Hybrides<br/>deux façons de travailler"]
```

Ce cours prolonge deux maillons :

- **[Cycle de vie](cycle-de-vie.md).** Ses jalons disent quand relire la matrice.
- **[PMBOK](pmbok.md).** Il fait des parties prenantes un de ses 7 domaines de performance.

Il prépare la suite :

- **[Contrats et achats](contrats-achats.md).** Avec un fournisseur, l'accord s'écrit dans un contrat.
- **[Portefeuille de projets](../fil-4-pilotage/portefeuille.md).** Chaque projet a son directeur, et tous veulent le même argent.
- **[Approches hybrides](../fil-4-pilotage/hybrides.md).** Il faut faire travailler ensemble des équipes qui n'ont pas les mêmes habitudes.

# Exemple travaillé

L'usine du cours remplace sa ligne de conditionnement : budget 1 240 k€, durée 9 mois. La nouvelle ligne produira 2 500 unités de plus par jour, avec une marge de 7,20 € par unité.

**Étape 1, lister.** La première liste compte trois noms : direction, production, achats. Le chef de projet pose la question « qui peut empêcher la mise en service ? ». HSE et la qualité apparaissent. En cherchant les cinq rôles, il arrive à 11 acteurs.

**Étape 2, classer.** La matrice place 4 acteurs à gérer de près. HSE est invité au comité de pilotage dès les études, pas pour la mise en service.

**Étape 3, organiser.** Le plan de communication donne les fournisseurs aux achats, le CSE et le voisinage à la direction. Le RACI donne un approbateur à chacun des 8 livrables.

**Étape 4, chiffrer l'oubli.** Une autre usine du groupe avait oublié HSE. Elle l'a découvert à la mise en service : 6 semaines de retard, soit 30 jours ouvrés, 40 k€ de protections et 45 k€ de nouveaux essais.

La marge perdue par jour vaut $2\,500 \times 7{,}20 = 18\,000$ €, soit 18 k€. Le coût de l'oubli est donc :

$$C = J \times m + K = 30 \times 18 + (40 + 45) = 540 + 85 = 625\ \text{k€}$$

C'est la moitié du budget : $625/1\,240 \approx 0{,}504$. Une réunion de 2 heures avec 4 personnes payées 55 € de l'heure aurait coûté $2 \times 4 \times 55 = 440$ €.

![Coût cumulé du retard HSE : 18 k€ par jour de marge manquée plus les corrections de 40 k€ au jour 10 et 45 k€ au jour 20, jusqu'à 625 k€ au jour 30, contre l'enveloppe de 1 240 k€](img/parties-prenantes-retard-hse.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle monte de 18 k€ par jour. Les deux marches sont les corrections.
- **Pointillés verts.** La marge perdue seule : 540 k€.
- **Interprétation.** Les protections étaient de toute façon nécessaires. Posées pendant les travaux, elles n'auraient pas arrêté la ligne : l'oubli a vraiment coûté les 540 k€ de marge.

# Pièges classiques

> **Piège classique** : ne lister que ceux qui décident.
>
> **Copie fautive.** « Parties prenantes : direction, production, achats. »
>
> **Diagnostic.** Personne ne remplit le rôle de valideur. La signature manquera à la fin.
>
> **Correction.** On cherche au moins un nom pour chacun des cinq rôles.

> **Piège n°2** : faire la matrice une seule fois.
>
> **Copie fautive.** « Matrice établie au lancement, classée au dossier. »
>
> **Diagnostic.** Un client déçu par un essai passe de « satisfaire » à « gérer de près » en un jour.
>
> **Correction.** On relit la matrice à chaque jalon, et on note ce qui a changé.

> **Piège n°3** : mettre deux approbateurs pour faire plaisir.
>
> **Copie fautive.** « Plan d'implantation : A pour la direction, A pour la production. »
>
> **Diagnostic.** S'ils ne sont pas d'accord, plus personne ne décide.
>
> **Correction.** Un seul A. L'autre devient C : son avis est demandé avant la décision.

> **Piège n°4** : confondre consulté et informé.
>
> **Copie fautive.** « HSE : I sur le choix de la machine. »
>
> **Diagnostic.** HSE apprend le choix quand la commande est partie. Son avis ne peut plus rien changer.
>
> **Correction.** C si l'avis peut modifier la décision, I sinon.

> **Piège n°5** : faire relire les uns après les autres.
>
> **Copie fautive.** Un dossier passe chez 8 personnes, 3 jours chacune : $8 \times 3 = 24$ jours pour une version.
>
> **Diagnostic.** Le délai augmente avec le nombre de relecteurs.
>
> **Correction.** Tous relisent en même temps : 3 jours. L'approbateur tranche ensuite entre les remarques.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrôler un RACI

**Difficulté : 1/5**

Un chef de projet présente ce tableau :

| Livrable | Chef de projet | Direction | HSE | Qualité | Production |
|---|---|---|---|---|---|
| Cahier des charges | R | A | C | C | C |
| Plan d'implantation | R | A | C | I | A |
| Dossier de formation | R | I | I | C | C |
| PV de réception | R | I | A | C | C |

1. Compter les A de chaque ligne.
2. Quelles lignes ne respectent pas la règle 2 ?
3. Proposer une correction pour chacune.

**Solution**

1. Dans l'ordre des lignes : 1, 2, 0 et 1.

2. Le plan d'implantation a deux approbateurs. Le dossier de formation n'en a aucun.

3. **Plan d'implantation** : la direction garde le A, la production passe en C. **Dossier de formation** : la production devient A, car ce sont ses opérateurs que l'on forme.

![Exercice 1, grille RACI des quatre livrables : cahier des charges et PV de réception avec un seul A, en vert ; plan d'implantation avec deux A (direction et production) et dossier de formation sans A, en rouge ; 2 lignes sur 4 à corriger](img/parties-prenantes-raci-controle.svg)

**Sur le schéma.**

- **Lignes vertes.** Un seul A.
- **Lignes rouges.** Deux A, ou aucun.
- **Interprétation.** Le contrôle prend une minute et ne demande pas de connaître le projet. On le fait avant d'envoyer le tableau.

## Exercice 2 — Deux acteurs de plus

**Difficulté : 2/5**

Un projet de ligne d'embouteillage a 9 acteurs, qui se parlent tous. Pendant les études, deux acteurs oubliés arrivent : le bureau de contrôle, dont l'accord est obligatoire, et une association de riverains. Chaque canal prend 2 h par mois, à 60 € de l'heure.

1. Calculer le nombre de canaux avec 9 acteurs, puis avec 11.
2. Combien de canaux s'ajoutent ? Combien coûtent-ils par mois ?
3. Quel rôle fallait-il chercher pour trouver le bureau de contrôle dès le début ?

**Solution**

1. $c(9) = (9 \times 8)/2 = 36$ et $c(11) = (11 \times 10)/2 = 55$.

2. $55 - 36 = 19$ canaux de plus. Un canal coûte $2 \times 60 = 120$ € par mois, donc $19 \times 120 = 2\,280$ € par mois.

3. Le rôle de **valideur**.

![Exercice 2 : les canaux passent de 36 à 9 acteurs, à 55 à 11 et à 78 à 13 ; deux acteurs de plus créent 19 canaux supplémentaires](img/parties-prenantes-exo1-graphe.svg)

**Sur le graphe.**

- **De 9 à 11 acteurs.** 19 canaux de plus.
- **De 11 à 13 acteurs.** $78 - 55 = 23$ canaux de plus, pour le même nombre de nouveaux venus.
- **Interprétation.** Plus le projet est grand, plus un nouvel acteur coûte cher en coordination. Il faut les trouver tôt, puis organiser les échanges.

## Exercice 3 — Relire l'un après l'autre, ou ensemble

**Difficulté : 3/5**

Six personnes relisent un dossier de qualification. Chacune met 4 jours. Le dossier passe par 3 versions. Chaque jour de retard au lancement coûte 8 k€ de marge.

1. Aujourd'hui, chacun relit après le précédent. Calculer la durée totale, en jours.
2. On choisit un approbateur et 5 personnes consultées, qui relisent toutes en même temps. Calculer la nouvelle durée.
3. Calculer la marge préservée, en k€.
4. On ajoute une septième personne. Que deviennent les deux durées ?

**Solution**

1. $6 \times 4 \times 3 = 72$ jours.

2. $4 \times 3 = 12$ jours.

3. $72 - 12 = 60$ jours gagnés, soit $60 \times 8 = 480$ k€.

4. L'un après l'autre : $7 \times 4 \times 3 = 84$ jours. Ensemble : toujours 12 jours.

![Exercice 3 : 72 jours de relecture l'un après l'autre contre 12 jours ensemble, 60 jours gagnés, soit 480 k€ à 8 k€ par jour](img/parties-prenantes-exo2-graphe.svg)

**Sur le graphe.**

- **Barre orange.** 72 jours : elle grandit avec le nombre de relecteurs.
- **Barre verte.** 12 jours : elle n'en dépend pas.
- **Interprétation.** Le travail de chacun n'a pas changé. Seule l'attente a disparu.

## Exercice 4 — Le plan tient-il dans l'agenda ?

**Difficulté : 3/5**

Un chef de projet garde 28 h par mois pour communiquer. Un mois compte 20 jours ouvrés et 4 semaines, et le projet dure 9 mois. Voici son plan :

| Acteur | Fréquence | Durée (h) |
|---|---|---|
| Production | chaque jour | 0,25 |
| Achats | chaque semaine | 1 |
| Fournisseurs | chaque semaine | 1,5 |
| Maintenance | 2 fois par mois | 1,5 |
| Direction | 1 fois par mois | 4 |
| Qualité | 4 fois en 9 mois | 4,5 |
| HSE | 5 fois en 9 mois | 3,6 |
| Clients pilotes | 4 fois en 9 mois | 9 |

1. Calculer la charge mensuelle de chaque ligne, en heures.
2. Calculer le total. Le plan est-il tenable ?
3. On confie les fournisseurs au service achats. Que devient la charge du chef de projet ?

**Solution**

1. On multiplie la fréquence par mois par la durée. Pour les trois dernières lignes, on divise par 9 :

| Acteur | Calcul | Charge (h) |
|---|---|---|
| Production | $20 \times 0{,}25$ | 5 |
| Achats | $4 \times 1$ | 4 |
| Fournisseurs | $4 \times 1{,}5$ | 6 |
| Maintenance | $2 \times 1{,}5$ | 3 |
| Direction | $1 \times 4$ | 4 |
| Qualité | $4 \times 4{,}5 / 9$ | 2 |
| HSE | $5 \times 3{,}6 / 9$ | 2 |
| Clients pilotes | $4 \times 9 / 9$ | 4 |

2. $5 + 4 + 6 + 3 + 4 + 2 + 2 + 4 = 30$ h. Non : il manque 2 h chaque mois.

3. $30 - 6 = 24$ h. Le plan tient, avec 4 h de réserve pour les imprévus.

![Exercice 4, barre exacte empilée de la charge mensuelle de communication du chef de projet, en heures : production 5, achats 4, fournisseurs 6, maintenance 3, direction 4, qualité 2, HSE 2, clients pilotes 4, total 30 h au-delà de la limite de 28 h ; après délégation des fournisseurs aux achats, 24 h](img/parties-prenantes-charge-com.svg)

**Sur le graphe.**

- **Barre du haut.** Elle dépasse la ligne rouge de 2 h.
- **Barre du bas.** Sans les fournisseurs, elle s'arrête avant.
- **Interprétation.** Donner toute une ligne à quelqu'un d'autre marche mieux que raccourcir toutes les réunions.

## Exercice 5 — Choisir qui parle à qui

**Difficulté : 4/5**

Un projet compte 11 acteurs. Le chef de projet propose deux cercles :

- un noyau de 5 acteurs, qui se parlent tous ;
- 6 autres acteurs, qui parlent chacun à une seule personne du noyau.

Un canal coûte 120 € par mois et le projet dure 9 mois.

1. Démontrer la formule des canaux $c(n) = n(n-1)/2$.
2. Calculer le nombre de canaux avec les deux cercles.
3. Calculer l'économie sur 9 mois, par rapport à un réseau où tous se parlent.
4. À partir de combien d'acteurs un réseau où tous se parlent dépasse-t-il 100 canaux ?

**Solution**

1. La démonstration est dans le bloc ci-dessous.

2. Le noyau compte $(5 \times 4)/2 = 10$ canaux. On ajoute 6 canaux vers l'extérieur : 16 canaux.

3. Le réseau complet en compte 55. On évite $55 - 16 = 39$ canaux, soit $39 \times 120 = 4\,680$ € par mois et $4\,680 \times 9 = 42\,120$ € sur le projet.

4. On essaie : $c(14) = (14 \times 13)/2 = 91$ et $c(15) = (15 \times 14)/2 = 105$. Comme $c(n)$ augmente avec $n$, c'est à partir de 15 acteurs.

::: demonstration

**Données.** $n$ acteurs. Chacun parle à tous les autres. Un canal relie deux acteurs, et il est le même dans les deux sens.

**On cherche.** Le nombre de canaux $c(n)$.

**Raisonnement.** Démonstration directe. On compte les canaux depuis chaque acteur, puis on corrige ce que l'on a compté deux fois.

:::: calcul Compter les canaux sans les compter deux fois

- [4] Un acteur a $n - 1$ canaux, un vers chacun des autres.

- [4] Pour les $n$ acteurs, on compte donc $n\,(n-1)$.

- [4] Le canal entre Anne et Boris est compté deux fois : depuis Anne, puis depuis Boris. C'est vrai pour tous les canaux.

- [3] Le compte vaut donc deux fois le nombre cherché :

  $$2\,c(n) = n\,(n - 1)$$

- [1] On divise par 2 :

  $$c(n) = \frac{n\,(n - 1)}{2}$$

::::

**Conclusion.** Un réseau où $n$ acteurs se parlent tous compte $n(n-1)/2$ canaux.

:::

![Exercice 5, graphe exact du nombre de canaux n(n − 1)/2 d'un réseau complet, de 2 à 16 acteurs : 55 canaux à 11 acteurs, 105 à 15 au-delà de la limite de 100 en tirets rouges ; l'organisation en cercles ramène 11 acteurs à 16 canaux](img/parties-prenantes-cercles.svg)

**Sur le graphe.**

- **Courbe bleue.** Tous se parlent.
- **Point vert.** Les deux cercles : les mêmes 11 acteurs, avec 16 canaux.
- **Interprétation.** Personne n'est exclu : chacun garde un interlocuteur. Le risque se déplace vers le noyau, qui doit vraiment transmettre.

## Exercice 6 — Un client qui risque de bloquer

**Difficulté : 4/5**

Le lancement en série est dans 4 semaines. Le plus gros client n'a pas signé le plan de qualification. S'il bloque, le lancement prend 15 jours ouvrés de retard, à 12 k€ par jour. La probabilité de blocage est estimée à 0,30.

- **Option A.** Réunir tous les clients. Le lancement est repoussé de 10 jours, mais il n'y a plus de risque.
- **Option B.** Organiser un atelier de 2 jours avec ce client, pour 6 k€. La probabilité de blocage tombe à 0,05.
- **Option C.** Attendre.

1. Calculer le coût d'un blocage, en k€.
2. Calculer le coût moyen attendu de chaque option : dépense certaine + probabilité × coût du blocage.
3. Quelle option choisir ?
4. À partir de quelle probabilité de blocage l'atelier ne servirait-il plus à rien, s'il la ramène toujours à 0,05 ?

![Exercice 6 : trois cartes d'options, A 120 k€ certains, B 15 k€ attendus avec la mention décision retenue, C 54 k€ attendus avec un pire cas à 180 k€](img/parties-prenantes-exo3-decision.svg)

**Solution**

1. $15 \times 12 = 180$ k€.

2. On calcule chaque option, en k€ :

| Option | Dépense certaine | Risque | Coût attendu |
|---|---|---|---|
| A | $10 \times 12 = 120$ | 0 | 120 |
| B | 6 | $0{,}05 \times 180 = 9$ | 15 |
| C | 0 | $0{,}30 \times 180 = 54$ | 54 |

3. **L'option B.** Elle coûte le moins en moyenne et garde la date. Le comité de pilotage doit la décider cette semaine : dans 4 semaines, il sera trop tard.

4. L'option C coûte autant que B quand $p \times 180 = 15$, soit $p = 15/180 \approx 0{,}083$. En dessous, mieux vaut attendre.

**Sur le schéma.**

- **Carte C.** Elle paraît gratuite, mais son pire cas vaut 180 k€.
- **Carte A.** Elle supprime le risque, et paie 120 k€ pour cela.
- **Interprétation.** L'estimation de 0,30 est loin du seuil de 0,083 : même si elle est mal connue, l'atelier reste le bon choix.

## Exercice 7 — Quatre signatures sur cinq (exercice pivot : loi binomiale)

**Difficulté : 5/5**

Le lancement demande la signature d'au moins 4 clients pilotes sur 5. Sans action, chaque client signe avec une probabilité de 0,8, sans influence des autres. Si le lancement est bloqué, le retard coûte 180 k€.

Un atelier avec un client coûte 4 k€ et porte sa probabilité à 0,95. Le comité hésite entre aucun atelier, 3 ateliers et 5 ateliers.

1. On note $X$ le nombre de clients qui signent sans atelier. Quelle loi suit $X$ ?
2. Calculer la probabilité d'obtenir au moins 4 signatures sans atelier, puis le coût attendu du blocage.
3. Refaire le calcul avec 5 ateliers, en ajoutant leur prix.
4. Refaire le calcul avec 3 ateliers. Peut-on encore utiliser la loi binomiale ?
5. Quelle option choisir ?

![Exercice 7 : cinq cartes de clients pilotes devant le jalon de lancement, chacune avec sa probabilité de signature 0,8 sans atelier et 0,95 avec atelier à 4 k€ ; règle du jalon : au moins 4 signatures sur 5, sinon 180 k€ de retard](img/parties-prenantes-clients-jalon.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : on répète $n$ fois la même épreuve, sans influence entre elles, avec la probabilité de succès $p$. La probabilité d'obtenir $k$ succès est :

$$P(X = k) = \binom{n}{k}\,p^k\,(1 - p)^{n - k}$$

**Solution**

1. $X$ suit la loi binomiale de paramètres 5 et 0,8.

2. On ajoute les probabilités de 4 et de 5 signatures :

$$P(X \geq 4) = 5 \times 0{,}8^4 \times 0{,}2 + 0{,}8^5 \approx 0{,}410 + 0{,}328 \approx 0{,}737$$

   Le lancement est bloqué avec une probabilité de 0,263. Coût attendu : $0{,}263 \times 180 \approx 47{,}3$ k€.

3. Avec $p = 0{,}95$ :

$$5 \times 0{,}95^4 \times 0{,}05 + 0{,}95^5 \approx 0{,}204 + 0{,}774 \approx 0{,}977$$

   Les ateliers coûtent $5 \times 4 = 20$ k€. Coût attendu : $20 + 0{,}023 \times 180 \approx 24{,}1$ k€.

4. Non : les clients n'ont plus tous la même probabilité. On sépare trois cas :

| Cas | Calcul | Probabilité |
|---|---|---|
| les 5 signent | $0{,}95^3 \times 0{,}8^2$ | 0,549 |
| un client avec atelier refuse | $3 \times 0{,}05 \times 0{,}95^2 \times 0{,}8^2$ | 0,087 |
| un client sans atelier refuse | $2 \times 0{,}2 \times 0{,}8 \times 0{,}95^3$ | 0,274 |

   Le total vaut environ 0,910. Coût attendu : $12 + 0{,}090 \times 180 \approx 28{,}3$ k€.

5. **Les 5 ateliers.** Leur coût attendu, 24,1 k€, est le plus bas.

Ce programme essaie toutes les réponses possibles des clients. Cherchez s'il vaut mieux 4 ateliers que 5 :

```python run
from itertools import product

NEEDED, BLOCK_COST, WORKSHOP = 4, 180, 4       # signatures, k€, k€


def success(probabilities):
    total = 0
    for answers in product([True, False], repeat=len(probabilities)):
        if sum(answers) >= NEEDED:
            weight = 1
            for p, signs in zip(probabilities, answers):
                weight *= p if signs else 1 - p
            total += weight
    return total


for workshops in (0, 3, 5):
    clients = [0.95] * workshops + [0.8] * (5 - workshops)
    chance = success(clients)
    cost = workshops * WORKSHOP + (1 - chance) * BLOCK_COST
    line = f"{workshops} ateliers : lancement {chance:.3f}, coût {cost:.1f} k€"
    print(line.replace(".", ","))
```

![Exercice 7, barres exactes de la loi du nombre de signatures sur 5 clients : sans atelier, loi binomiale de paramètre 0,8, P(X = 4) = 0,410 et P(X = 5) = 0,328 ; avec 5 ateliers, paramètre 0,95, P(X = 4) = 0,204 et P(X = 5) = 0,774 ; zone du jalon franchi à partir de 4 signatures ; probabilités de passer 0,737 et 0,977](img/parties-prenantes-loi-signatures.svg)

**Sur le graphe.**

- **Barres bleues.** Sans atelier, on obtient souvent 3 ou 4 signatures.
- **Barres vertes.** Avec 5 ateliers, les 5 signatures deviennent le cas le plus fréquent.
- **Interprétation.** Chaque client paraît sûr à 80 %, mais l'ensemble échoue une fois sur quatre. Il faut regarder le total, pas chaque client.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Citez les cinq rôles d'un registre des parties prenantes. Lequel oublie-t-on le plus dangereusement ?
2. Un acteur a beaucoup de pouvoir et peu d'intérêt pour le projet. Quelle conduite tenir ?
3. Dans un tableau RACI, une ligne compte deux A. Pourquoi est-ce un défaut ?
4. Huit acteurs se parlent tous. Calculez le nombre de canaux.
5. Cinq personnes relisent un document, 2 jours chacune. Calculez la durée d'une relecture l'un après l'autre, puis ensemble.

**Solution**

1. **Décideur, contributeur, valideur, influenceur, touché.** Le valideur : sans sa signature, le projet s'arrête à la fin. À revoir : [Le registre](#le-registre-la-liste-de-tout-le-monde).
2. **Satisfaire.** On répond à ses exigences sans le noyer d'informations. À revoir : [La matrice](#la-matrice-a-qui-donner-du-temps).
3. **Si les deux ne sont pas d'accord, personne ne décide.** On garde un A et l'autre passe en C. À revoir : [Règle 2](#regle-2-un-seul-approbateur-par-livrable).
4. **28.** $(8 \times 7)/2 = 28$. À revoir : [Règle 4](#regle-4-limiter-les-canaux).
5. **10 jours, puis 2 jours.** $5 \times 2 = 10$. À revoir : [Exercice 3](#exercice-3-relire-l-un-apres-l-autre-ou-ensemble).

## L'essentiel

- Le registre contient au moins un nom pour chacun des cinq rôles.
- Une question ferme la liste : qui peut empêcher la mise en service ?
- La matrice dit à qui donner du temps. On la relit à chaque jalon.
- Chaque livrable a un seul approbateur.
- On cherche ce que chacun perd avant le début des travaux.
- Les canaux augmentent plus vite que le nombre d'acteurs :
  - $\boldsymbol{c(n) = \dfrac{n\,(n-1)}{2}}$
- Un oubli découvert tard coûte les jours perdus et les corrections :
  - $\boldsymbol{C = J \times m + K}$
- Image mentale : avant un mariage, on écrit la liste des invités, on choisit qui s'occupe de chacun, et on ne découvre pas le maire le jour même.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lister sans oublier | cinq rôles : décideur, contributeur, valideur, influenceur, touché | Le registre |
| Choisir à qui donner du temps | matrice pouvoir / intérêt, quatre cases | La matrice |
| Prévoir la communication | message, moyen, fréquence, qui parle | Règle 1 |
| Vérifier que le plan est tenable | additionner fréquence par mois × durée, comparer au temps disponible | Règle 1 |
| Dire qui approuve | RACI : compter les A, exactement un par ligne | Règle 2 |
| Prévenir une opposition | chercher ce que chacun perd, préparer une réponse | Règle 3 |
| Compter les canaux | $n(n-1)/2$ si tous se parlent | Règle 4 |
| Réduire les canaux | un noyau qui se parle + un canal par acteur extérieur | Exercice 5 |
| Raccourcir une relecture | tout le monde en même temps, puis un approbateur | Exercice 3 |
| Chiffrer un oubli | jours de retard × marge par jour + corrections | Règle 5 |
| Comparer des options face à un blocage | dépense certaine + probabilité × coût du blocage | Exercice 6 |
| Calculer la chance d'avoir « au moins k accords » | loi binomiale si tous ont la même probabilité, sinon séparer les cas | Exercice 7 |

# Ressources et liens

## Sources du cours

- [NASA, *Systems Engineering Handbook*, partie « Stakeholder Expectations Definition » (en anglais)](https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/) : définition d'une partie prenante, et conseil de les lister tôt.
- [Code du travail, article L2312-8](https://code.travail.gouv.fr/code-du-travail/l2312-8) : consultation du CSE sur les nouvelles technologies.
- [INRS, acquisition d'une machine : ce qu'il faut retenir](https://www.inrs.fr/risques/acquisition-machine/ce-qu-il-faut-retenir.html) : vérifier la conformité avant la mise en service.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : la matrice pouvoir / intérêt et le RACI (YouTube)](https://www.youtube.com/results?search_query=parties+prenantes+projet+matrice+pouvoir+int%C3%A9r%C3%AAt+RACI)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
