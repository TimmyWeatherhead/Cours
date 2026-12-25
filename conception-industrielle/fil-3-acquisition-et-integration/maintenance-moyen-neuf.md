---
id: Timmy-IND-ACQ-MMOY-001
titre: Préparer la maintenance d'un moyen neuf
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, maintenance, gmao, dossier-technique, pieces-de-rechange, immobilisation]
metiers: [Maintenance, Acquisition de moyens industriels, Méthodes, Automatisme]
ordre: 6
resume: Une machine se répare avec des schémas, des pièces et des gens formés, et tout cela se prépare avant la réception. Le cours apprend à demander le dossier technique, à créer la fiche de la machine dans la GMAO, à écrire un plan préventif, à choisir les pièces à garder, à vérifier une formation et à préparer la fiche d'immobilisation pour la comptabilité.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN 13306 (terminologie de la maintenance), et plan comptable général 2026 (immobilisations)** · **Vient de** : [Analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md) · **Sert à** : [Estimation](../../management-de-projet/fil-4-pilotage/estimation.md), [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Produire » et « Intégrer » ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), maintien en condition et exploitation

**À la fin de ce cours, vous saurez :**

- demander et vérifier le dossier technique d'une machine (exercices 1 et 6) ;
- transformer une durée de vie en date de remplacement (exercices 2 et 7) ;
- juger une attestation de formation (exercice 3) ;
- remplir une fiche d'immobilisation avec la comptabilité (exercice 4) ;
- choisir les pièces à garder en magasin (exercice 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## La première panne arrive un dimanche

Votre voiture neuve s'arrête au bord de la route. Dans la boîte à gants, vous trouvez le carnet, la taille des pneus, le numéro du garage. Quelqu'un y a pensé pour vous.

Pour une machine d'atelier, personne n'y pense si le client ne le demande pas. Le jour de la réception, tout marche et tout le monde est content. Six mois plus tard, un dimanche à 22 h, un technicien ouvre l'armoire et cherche un schéma.

Il se pose toujours les quatre mêmes questions :

![Quatre questions et leurs réponses : comment est-elle faite (schémas, plans, programmes), quand agir (plan préventif), avec quoi (pièces, références, délais), qui sait faire (formation essayée sur la machine) ; tout se retrouve dans la fiche de la machine](img/maint-questions.svg)

**Sur le schéma.**

- **Quatre cases.** Chaque réponse vient du fournisseur, et se demande dans le contrat.
- **Barre grise.** La **gestion de maintenance assistée par ordinateur (GMAO)** est le logiciel qui garde l'histoire de chaque machine : pannes, entretiens, pièces.
- **Interprétation.** Une réponse rangée dans la boîte de réception d'un chef de projet n'existe pas pour le technicien de nuit.

::: facile
Une machine neuve tombera en panne un jour.
Ce jour-là, il faut 4 réponses.
Comment elle est faite. Quand agir. Avec quoi. Qui sait faire.
On les demande avant de payer.
:::

## Trois façons d'entretenir

On pense souvent que plus on entretient, mieux c'est. Pourtant, changer une pièce saine coûte du temps, et le remontage peut créer une panne. On choisit donc organe par organe :

- le **correctif** : on répare après la panne ;
- le **préventif systématique** : on change à date fixe, avant l'usure ;
- le **préventif conditionnel** : on surveille, et l'on agit quand une mesure dépasse un seuil.

![Trois questions en cascade : si la panne n'est pas grave, on l'attend ; si elle est grave et qu'on la voit venir, on surveille ; si on ne la voit pas venir mais que l'organe s'use, on le change à date fixe](img/maint-politique.svg)

**Sur le schéma.**

- **Vert.** Un voyant de confort peut griller. On le changera.
- **Bleu.** Un roulement chauffe et vibre avant de casser : il prévient.
- **Orange.** Une courroie ou une ventouse s'use d'une façon régulière.
- **Interprétation.** Reste un dernier cas : une panne grave, imprévisible, sans usure. L'entretien n'y peut rien. On garde la pièce, ou l'on double l'organe.

::: facile
Panne sans gravité : on attend et on répare.
Panne qui prévient : on surveille.
Pièce qui s'use : on la change avant.
Tout changer tout le temps ne sert à rien.
:::

## Quand cette préparation aide, quand elle gêne

| Situation | La préparation… | Quoi faire |
|---|---|---|
| Machine unique dont dépend une ligne | **aide** : chaque heure d'arrêt coûte cher | la commencer dès la consultation |
| Outil simple, remplacé en une heure | **gêne** : 40 pages pour une perceuse | une ligne dans la GMAO suffit |
| Plan préventif recopié de la notice | **gêne** : la notice ignore votre cadence | convertir en heures ou en cycles réels |
| Tout repose sur le contrat du fournisseur | **ne suffit pas** : il met deux jours à venir | former deux personnes aux premiers gestes |

::: facile
On prépare beaucoup pour une machine importante.
On prépare peu pour un petit outil.
L'effort suit le coût de la panne.
:::

> **À retenir** : une machine n'est vraiment livrée que lorsque vos équipes peuvent la réparer sans rappeler son constructeur à chaque question.

# Les règles et les outils

## Règle 1 : commander le dossier technique avec la machine

Cette règle évite le fournisseur payé qui « enverra les schémas dès que possible ».

Le dossier se demande dans la consultation, avec un format et une date. On le reçoit **avant** la réception, pour l'essayer pendant les essais.

| Document | Ce qu'on exige | Comment on le vérifie |
|---|---|---|
| Schémas électriques et pneumatiques | état réel après montage, format modifiable | suivre trois fils au hasard, du schéma à l'armoire |
| Nomenclature des pièces | référence du **fabricant de la pièce**, délai, prix | commander une pièce sans passer par le fournisseur |
| Plans des pièces d'usure | cotes, matière, traitement | faire chiffrer une pièce par l'atelier |
| Programmes sources | fichiers commentés, version, mots de passe remis | recharger la sauvegarde pendant l'essai |
| Entretien | gestes, fréquences, outils, temps | faire réaliser un geste par un technicien |
| Dépannage | liste des défauts, cause probable, geste | provoquer deux défauts et suivre la page |

Ce dossier n'est pas le **dossier technique du fabricant** au sens des règles européennes, qu'il garde pour les autorités. Le cours [Sécurité des machines et marquage CE](securite-machine-marquage-ce.md) fait la différence. Le vôtre vient du contrat : ce qui n'y est pas écrit n'est pas dû, notice mise à part.

## Règle 2 : créer la fiche GMAO avant la première panne

Cette règle évite trois ans d'histoire notés sous « divers atelier ».

On découpe la machine en arbre, et l'on s'arrête à la pièce que l'on commande.

![Un arbre : la ligne 3 contient la cellule de palettisation L3-PAL, elle-même découpée en robot, préhenseur, convoyeur et sécurité ; sous le préhenseur, les ventouses portent le code L3-PAL-PRE-01](img/maint-arborescence.svg)

**Sur le schéma.**

- **Bleu.** La machine, avec le code peint aussi sur sa plaque.
- **Violet.** Les ensembles : c'est là que l'on range les pannes.
- **Orange.** L'article que l'on remplace.
- **Interprétation.** Un arbre trop fin décourage : personne ne cherche la bonne vis parmi 900. Trop grossier, il ne dit plus ce qui casse.

La fiche contient au moins :

- **l'identité** : code, nom, lieu, fabricant, numéro de série ;
- **les dates** : mise en service, fin de garantie ;
- **le suivi** : criticité, compteur, plan préventif ;
- **les moyens** : pièces, documents, consignes de sécurité.

La **criticité** dit dans quel ordre on répond quand deux machines tombent en panne. Une échelle A, B, C suffit : A arrête un client, B gêne une ligne, C peut attendre.

## Règle 3 : écrire un plan préventif que l'on peut tenir

Cette règle évite le plan de 80 lignes, coché le vendredi sans être fait.

Chaque ligne dit le geste, la fréquence, l'état de la machine, le temps, la compétence et la trace. « Vérifier le préhenseur » n'est pas un geste. « Regarder les 8 ventouses, changer celles qui sont fendues » en est un.

La notice donne souvent une durée de vie en cycles. On la convertit :

$$T = \frac{N}{c \times h}$$

- $T$ : la durée avant remplacement, en jours de production ;
- $N$ : la durée de vie annoncée, en cycles ;
- $c$ : la cadence, en cycles par heure ;
- $h$ : les heures de production par jour.

On arrondit toujours **vers le bas**, à une période que l'atelier sait tenir.

**Ce que cela représente.**

- **Données.** Des ventouses tiennent $N = 900\,000$ cycles. La cellule fait $c = 1\,200$ cycles par heure, pendant $h = 14$ h par jour.
- **Résultat.** $T = \dfrac{900\,000}{1\,200 \times 14} \approx 53{,}6$ jours, soit 10,7 semaines de 5 jours.
- **Interprétation.** On écrit « toutes les 10 semaines ». Écrire « tous les ans », comme pour une machine lente, donnerait plusieurs pannes par an.

## Règle 4 : vérifier que le plan laisse la machine produire

Cette règle évite un plan parfait qui prend tout le temps de production.

La **disponibilité** est la part du temps où la machine peut produire :

$$D = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$$

- $D$ : la disponibilité, sans unité ;
- $\text{MTBF}$ : le temps moyen de bon fonctionnement entre deux pannes, en h ;
- $\text{MTTR}$ : le temps moyen pour réparer, en h, recherche et attente comprises.

Le contrat doit dire si les arrêts **prévus** comptent. Sans cette phrase, le fournisseur et le client calculent deux nombres différents, tous deux de bonne foi.

**À savoir.** Le même mot a deux autres définitions. L'une est la part du [temps d'ouverture](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md#regle-3-classer-la-flexibilite-de-f0-a-f3) où la machine est en état de produire. L'autre est le [premier taux du TRS](calculer-capacite-ligne.md#regle-4-calculer-le-trs-puis-ses-trois-taux), le taux de rendement synthétique. On écrit donc la formule au contrat, pas seulement le mot.

**Ce que cela représente.**

- **Données.** Une panne toutes les 40 h, réparée en 2 h.
- **Résultat.** $D = 40/42 \approx 95{,}2\ \%$.
- **Interprétation.** Diviser le temps de réparation par deux fait gagner autant que doubler le temps entre deux pannes. Un bon schéma vaut donc parfois mieux qu'une pièce plus chère.

## Règle 5 : garder une pièce quand son absence coûte plus qu'elle

Cette règle évite deux magasins : celui qui manque de tout, et celui qui garde un moteur dont la machine est partie depuis dix ans.

Pour chaque pièce, on compare deux coûts annuels :

$$A = n \times d \times a \qquad G = g \times P$$

- $A$ : le coût annuel d'arrêt si l'on ne garde pas la pièce, en € ;
- $n$ : le nombre moyen de pannes de cette pièce par an ;
- $d$ : le délai pour la recevoir, en heures de production ;
- $a$ : le coût d'une heure d'arrêt, en € ;
- $G$ : le coût annuel de la garder ;
- $g$ : la part du prix que coûte un an de stockage, souvent fixée par l'entreprise ;
- $P$ : le prix de la pièce.

Si $A > G$, on la garde. Sinon, on cherche une autre réponse : un prêt du fournisseur, un délai garanti, une réparation provisoire.

Une pièce qui assure la **sécurité** ne passe pas par ce calcul. Sans elle, la machine ne redémarre pas.

## Règle 6 : reconnaître une formation qui a servi

Cette règle évite la feuille de présence signée par douze personnes, dont neuf n'ont jamais touché la machine.

L'employeur forme à la sécurité, et complète cette formation quand l'équipement évolue ([article R4323-3](https://code.travail.gouv.fr/code-du-travail/r4323-3)). L'attestation rangée dans le dossier contient :

| Rubrique | Exemple |
|---|---|
| Qui | nom, équipe, employeur |
| Quoi | machine, version du programme, liste des **gestes** appris |
| Comment on le sait | geste fait seul, devant le formateur |
| Quand, avec qui | dates, durée, formateur |
| Limite | ce que la personne n'est **pas** encore autorisée à faire |

On forme au moins une personne par équipe, plus une. L'attestation ne remplace ni l'habilitation électrique ni l'autorisation de conduite. Le cours [Prévenir les risques d'un chantier](prevention-chantier.md) les présente.

## Règle 7 : donner à la comptabilité les bonnes lignes

Cette règle évite une machine enregistrée au prix de la facture, sans son installation, et deux ans trop tard.

Une **immobilisation corporelle** est un bien physique que l'entreprise garde et utilise au-delà de l'année. Elle apparaît à l'actif, puis son coût se répartit sur sa durée d'utilisation : c'est l'**amortissement**. Le [plan comptable général](https://www.anc.gouv.fr/plan-comptable-general-0) en fixe les règles (articles 213-8, 214-9 et 214-12).

| Dépense | Dans le coût de la machine ? |
|---|---|
| prix d'achat, remise déduite | oui |
| transport, installation, raccordement, essais avant mise en service | oui, ce sont des coûts directs pour la faire fonctionner |
| formation par un organisme extérieur, nécessaire à la mise en service | **au choix** de l'entreprise |
| contrat d'entretien annuel | non, c'est une charge |

L'amortissement commence en général à la **mise en service**. La méthode la plus simple répartit le coût à parts égales :

$$A_n = \frac{V}{D_u}$$

- $A_n$ : l'amortissement d'une année complète, en € ;
- $V$ : le coût d'acquisition, en € ;
- $D_u$ : la durée d'utilisation prévue, en années.

Une partie importante, remplacée plus souvent que le reste, se suit à part : c'est un **composant**. Celui qui connaît la machine doit le signaler. La comptabilité ne peut pas deviner que les vérins durent cinq ans et le bâti quinze.

La **fiche d'immobilisation** relie les deux mondes. Elle porte le code GMAO, le numéro de série, le coût détaillé, la date de mise en service, la durée prévue et les composants. Elle nomme aussi la machine remplacée, à sortir des comptes.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| GMAO | logiciel de gestion de la maintenance | fiche L3-PAL |
| Criticité | importance d'une machine pour la production | A, B ou C |
| $T$ | durée avant remplacement, en jours de production | 53,6 jours |
| $N$, $c$, $h$ | cycles de vie, cycles par heure, heures par jour | 900 000 ; 1 200 ; 14 |
| $D$ | disponibilité | 95,2 % |
| MTBF, MTTR | temps moyen entre pannes, temps moyen de réparation | 40 h ; 2 h |
| $A$, $G$ | coût annuel sans la pièce, coût pour la garder | en € |
| $V$, $D_u$ | coût d'acquisition, durée d'utilisation | en €, en années |
| Composant | partie amortie à part | vérins changés tous les 5 ans |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Contrat"] --> B["Dossier technique"]
    B --> C["Essais de réception"]
    B --> D["Fiche GMAO"]
    D --> E["Plan préventif<br/>et pièces"]
    C --> F["Formation<br/>essayée"]
    C --> G["Fiche<br/>d'immobilisation"]
    E --> H["Production"]
    F --> H
```

L'[AMDEC du moyen neuf](amdec-moyen-neuf-chantier-reception.md) a listé les pannes graves. On les reprend une à une : chacune devient un geste préventif, une pièce en magasin, ou une page de dépannage. La [fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md) donne les outils pour choisir la date.

Les pannes notées dans la GMAO servent ensuite aux projets suivants. La prochaine demande de machine commencera par elles, au lieu de commencer par des souvenirs.

# Exemple travaillé

AeroRive prépare l'arrivée de sa cellule de palettisation. Elle doit être disponible au moins 95 % du temps, pour 3 080 h de production par an : deux postes de 7 h, 220 jours.

**Étape 1, écrire le plan.** Le technicien part de la notice et de l'AMDEC :

| Geste | Fréquence | Temps | Par an |
|---|---|---|---|
| Regarder les 8 ventouses et l'étanchéité | chaque jour | 5 min | 220 fois |
| Changer les ventouses | 10 semaines | 30 min | 5 fois |
| Essayer portes et barrière, noter le résultat | chaque mois | 30 min | 11 fois |
| Graisser le robot | chaque année | 4 h | 1 fois |
| Vérifier que la sauvegarde se recharge | chaque trimestre | 15 min | 4 fois |

**Étape 2, compter la charge.**

$$18{,}3 + 2{,}5 + 5{,}5 + 4 + 1 = 31{,}3 \text{ h par an}$$

**Étape 3, comparer au droit à l'arrêt.** Une disponibilité de 95 % permet $0{,}05 \times 3\,080 = 154$ h d'arrêt par an. Si l'entretien se fait pendant la production et compte comme un arrêt, il reste $154 - 31{,}3 = 122{,}7$ h pour les pannes.

**Étape 4, préparer la date.** Trois semaines avant la réception, l'équipe regarde où elle en est :

| Attendu | État | Décision |
|---|---|---|
| Schémas de l'état réel | reçus, deux fils faux sur trois suivis | à corriger avant réception |
| Programmes sources | sauvegarde rechargée avec succès | accepté |
| Pièces | ventouses reçues, 6 semaines d'attente pour un capteur | commander aujourd'hui |
| Formation | une seule équipe formée | seconde session avant le démarrage |
| Fiche d'immobilisation | coût d'installation manquant | le demander aux travaux |

**Ce que cela représente.**

- **Données.** 31,3 h d'entretien par an, 154 h d'arrêt permises.
- **Résultat.** L'entretien prend $31{,}3/154 \approx 20\ \%$ du droit à l'arrêt.
- **Interprétation.** Le plan est tenable. Le vrai danger est ailleurs : avec un schéma faux, chaque panne durera plus longtemps que prévu.

Ce programme refait le compte. Mettez-y vos gestes :

```python run
HOURS = 3080
TARGET = 0.95

plan = {
    "ventouses, contrôle": (220, 5),
    "ventouses, échange": (5, 30),
    "portes et barrière": (11, 30),
    "graissage": (1, 240),
    "sauvegarde": (4, 15),
}

total = sum(times * minutes for times, minutes in plan.values()) / 60
allowed = (1 - TARGET) * HOURS
print(f"entretien : {total:.1f} h par an".replace(".", ","))
print(f"arrêt permis : {allowed:.0f} h par an")
print(f"reste pour les pannes : {allowed - total:.1f} h".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : accepter les schémas « avant montage ».
>
> **Copie fautive.** « Le schéma est complet, signé et daté. Dossier accepté. »
>
> **Diagnostic.** Le monteur a déplacé deux fils sur site. Le papier décrit une autre machine.
>
> **Correction.** On suit trois fils au hasard, armoire ouverte et consignée. Une erreur renvoie le dossier.

> **Piège n°2** : recopier la fréquence de la notice.
>
> **Copie fautive.** « Changer tous les ans, comme indiqué. »
>
> **Diagnostic.** La notice suppose un poste de 8 h. L'atelier en fait 14, à pleine cadence.
>
> **Correction.** On repart des cycles ou des heures, et l'on convertit avec sa propre cadence.

> **Piège n°3** : se contenter des références du fournisseur.
>
> **Copie fautive.** « Capteur, référence MP-0147, voir Mécapont. »
>
> **Diagnostic.** Il faut passer par lui, à son prix et à son délai, même pour une pièce courante.
>
> **Correction.** La nomenclature donne la marque et la référence du fabricant de la pièce.

> **Piège n°4** : confondre présence et compétence.
>
> **Copie fautive.** « Les douze ont signé la feuille, tout le monde est formé. »
>
> **Diagnostic.** Écouter une heure n'apprend pas à redémarrer un robot bloqué.
>
> **Correction.** Chacun fait le geste seul, une fois, devant le formateur. L'attestation liste ces gestes.

> **Piège n°5** : oublier l'ancienne machine.
>
> **Copie fautive.** « La nouvelle est enregistrée, dossier clos. »
>
> **Diagnostic.** L'ancienne reste dans les comptes, dans la GMAO et dans le stock de pièces.
>
> **Correction.** La même fiche demande sa sortie, le retrait de son plan préventif et le tri de ses pièces.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À qui va ce papier ?

**Difficulté : 1/5**

Ranger chaque élément dans la fiche GMAO, l'attestation de formation ou la fiche d'immobilisation.

- **a.** Durée d'utilisation prévue : 10 ans.
- **b.** Changer le filtre toutes les 500 h.
- **c.** « Sait remplacer une ventouse seul. »
- **d.** Coût du transport : 3 500 €.
- **e.** Référence du capteur de porte.
- **f.** « Pas encore autorisée à modifier le programme. »

**Solution**

| Document | Éléments |
|---|---|
| Fiche GMAO | b, e |
| Attestation de formation | c, f |
| Fiche d'immobilisation | a, d |

**À retenir.** Le code de la machine figure sur les trois. C'est lui qui les relie.

## Exercice 2 — De la notice au calendrier

**Difficulté : 2/5**

Un vérin est donné pour 5 000 000 de cycles. La machine fait 600 cycles par heure, 16 h par jour, 5 jours par semaine.

1. Combien de cycles fait-elle par jour ?
2. Après combien de jours de production faut-il changer le vérin ?
3. Convertir en semaines, puis proposer une période simple.
4. La cadence passe à 900 cycles par heure. Que devient cette période ?

**Solution**

1. $600 \times 16 = 9\,600$ cycles.

2. $5\,000\,000/9\,600 \approx 520{,}8$ jours.

3. $520{,}8/5 \approx 104$ semaines de production. Avec 44 semaines travaillées par an, cela fait un peu plus de 2 ans. On écrit « tous les 2 ans », soit 88 semaines.

4. La durée est divisée par 1,5 : environ 69 semaines. « Tous les 2 ans » devient trop long. On passe à **un an et demi** au plus, soit 66 semaines.

**À retenir.** Une hausse de cadence change aussi le plan préventif. On l'oublie presque toujours.

## Exercice 3 — Une attestation à refuser

**Difficulté : 3/5**

Le fournisseur remet cette attestation :

> Formation cellule robotisée, une demi-journée, 11 participants des équipes de jour. Contenu : présentation générale, questions. Tous les participants ont été satisfaits.

L'atelier tourne aussi la nuit, avec quatre opérateurs et un technicien.

1. Citer quatre manques.
2. Écrire deux lignes de gestes à vérifier, une pour un opérateur et une pour un technicien.
3. Combien de personnes de nuit former au minimum, avec la règle « une par équipe, plus une » appliquée aux techniciens ?
4. Le fournisseur propose de former « plus tard, quand la cellule tournera ». Que répondre ?

**Solution**

1. Personne n'est nommé. Aucun geste n'est listé. Rien ne montre que quelqu'un sait faire. L'équipe de nuit est absente.

2. Deux gestes :
   - **Opérateur.** Libérer un carton coincé en suivant la page de la notice, puis redémarrer.
   - **Technicien.** Remplacer un capteur de porte, essayer la porte, noter l'essai.

3. Deux techniciens capables d'intervenir la nuit : celui de l'équipe, et un remplaçant venu d'une autre équipe.

4. Non. La première nuit est justement celle où les questions arrivent. La formation fait partie des conditions de mise en service.

## Exercice 4 — La fiche d'immobilisation

**Difficulté : 3/5**

Une étuve neuve est mise en service le 1ᵉʳ juillet 2027. L'entreprise clôt ses comptes le 31 décembre. Elle prévoit de l'utiliser 10 ans et compte en mois.

| Dépense | Montant |
|---|---|
| Prix catalogue | 180 000 € |
| Remise de 5 % | − 9 000 € |
| Transport | 3 500 € |
| Installation et raccordement | 12 000 € |
| Essais avant mise en service | 4 500 € |
| Formation par un organisme extérieur | 4 000 € |
| Contrat d'entretien annuel | 6 000 € |

1. L'entreprise compte la formation en charge. Calculer le coût d'acquisition.
2. Calculer l'amortissement d'une année complète, puis celui de 2027.
3. Que deviendrait le coût si l'entreprise rattachait la formation ?
4. La ventilation, qui coûte 30 000 €, devra être remplacée dans 5 ans. Que signaler à la comptabilité ? Recalculer l'amortissement annuel.

**Solution**

1. $180\,000 - 9\,000 + 3\,500 + 12\,000 + 4\,500 = 191\,000$ €. Le contrat d'entretien n'entre pas.

2. $191\,000/10 = 19\,100$ € par an. En 2027, l'étuve sert 6 mois : $19\,100 \times 6/12 = 9\,550$ €.

3. $191\,000 + 4\,000 = 195\,000$ €. Ce choix se décide avec la comptabilité, pas machine par machine.

4. La ventilation est un **composant**, amorti sur 5 ans :

$$\frac{191\,000 - 30\,000}{10} + \frac{30\,000}{5} = 16\,100 + 6\,000 = 22\,100 \text{ € par an}$$

**À retenir.** Le technicien n'a pas à connaître la comptabilité. Il doit seulement dire ce qui durera moins longtemps.

## Exercice 5 — Trois pièces, une étagère

**Difficulté : 4/5**

Une heure d'arrêt coûte 500 €. La machine tourne 3 080 h par an, 14 h par jour. Garder une pièce un an coûte 20 % de son prix.

| Pièce | Prix | Taux de panne par heure | Délai |
|---|---|---|---|
| Capteur de position | 120 € | $5 \times 10^{-5}$ | 1 jour |
| Variateur | 1 800 € | $10^{-5}$ | 40 jours |
| Bras complet | 38 000 € | $2 \times 10^{-6}$ | 40 jours |

1. Pour chaque pièce, calculer le nombre moyen de pannes par an.
2. Calculer le coût annuel d'arrêt sans stock, puis le coût annuel de garde.
3. Que garde-t-on ?
4. Pour la pièce que l'on ne garde pas, proposer une autre protection.
5. Le contact de sécurité de la porte coûte 90 € et ne tombe presque jamais en panne. Faut-il refaire le calcul ?

**Solution**

1. et 2. On multiplie le taux par 3 080 h, puis par le délai en heures et par 500 € :

| Pièce | Pannes par an | Sans stock | Garde |
|---|---|---|---|
| Capteur | 0,154 | $0{,}154 \times 14 \times 500 = 1\,078$ € | 24 € |
| Variateur | 0,0308 | $0{,}0308 \times 560 \times 500 = 8\,624$ € | 360 € |
| Bras | 0,00616 | $0{,}00616 \times 560 \times 500 \approx 1\,725$ € | 7 600 € |

3. Le capteur et le variateur. Garder le bras coûterait plus de quatre fois le risque qu'il couvre.

4. Un prêt sous 48 h prévu au contrat, ou un accord avec un autre site qui possède le même robot.

5. Non. Sans ce contact, la cellule ne doit pas produire. On en garde un.

## Exercice 6 — L'essai de 60 heures

**Difficulté : 4/5**

Pendant un essai de 60 h, la machine s'arrête six fois :

| Arrêt | Nombre | Durée de chacun |
|---|---|---|
| Bourrage de cartons | 4 | 15 min |
| Capteur déréglé | 1 | 1 h |
| Programme perdu après une coupure, aucune sauvegarde sur place | 1 | 3 h |

Le contrat demande une disponibilité de 95 %, tous arrêts compris.

1. Calculer la disponibilité observée.
2. Combien d'heures d'arrêt étaient permises ?
3. Supprimer les quatre bourrages suffirait-il ?
4. Avec une sauvegarde sur place, le troisième arrêt aurait duré 30 min. Recalculer.
5. Quel document du dossier aurait changé le résultat ?

**Solution**

1. Les arrêts durent $4 \times 0{,}25 + 1 + 3 = 5$ h. $D = 55/60 \approx 91{,}7\ \%$ : refusé.

2. $0{,}05 \times 60 = 3$ h.

3. Non. Il resterait 4 h d'arrêt, soit $56/60 \approx 93{,}3\ \%$.

4. Les arrêts tombent à $1 + 1 + 0{,}5 = 2{,}5$ h : $D = 57{,}5/60 \approx 95{,}8\ \%$. L'exigence est tenue.

5. La sauvegarde du programme, avec la page qui explique comment la recharger.

**À retenir.** Le bourrage est l'arrêt le plus fréquent. Le plus coûteux était un fichier manquant.

## Exercice 7 — Changer, oui, mais quoi ? (exercice pivot : fiabilité)

**Difficulté : 5/5**

Une machine tourne 14 h par jour, 5 jours par semaine. On veut une fiabilité d'au moins 0,90 entre deux remplacements, pour deux organes :

- une courroie, qui s'use : $R(t) = e^{-(t/\eta)^\beta}$, avec $\beta = 3$ et $\eta = 4\,000$ h ;
- un capteur, qui tombe en panne au hasard : $R(t) = e^{-t/\theta}$, avec $\theta = 20\,000$ h.

**Rappel.** Dans la loi de Weibull, $\beta > 1$ décrit une usure et $\beta = 1$ une panne sans mémoire. Voir le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md).

1. Exprimer le temps $t_r$ où la fiabilité de la courroie vaut $r$.
2. Le calculer pour $r = 0{,}90$, puis proposer une période en semaines.
3. Calculer la fiabilité du capteur au bout de cette période.
4. Un capteur a déjà fonctionné 10 000 h. Quelle est la probabilité qu'il tienne encore 1 820 h ? Comparer à un capteur neuf.
5. Que mettre dans le plan préventif pour chaque organe ?

![Exercice 7 : la fiabilité de la courroie reste proche de 1 puis chute, et passe sous 0,90 à 1 889 h ; celle du capteur baisse lentement dès le départ](img/maint-ex-fiabilite.svg)

**Sur le schéma.**

- **Courbe orange.** La courroie ne casse presque jamais au début, puis l'usure arrive.
- **Courbe bleue.** Le capteur a la même chance de tomber en panne chaque jour, neuf ou vieux.
- **Interprétation.** À 1 889 h, les deux courbes sont presque au même niveau. Leur avenir est pourtant très différent.

**Solution**

1. On résout $e^{-(t_r/\eta)^\beta} = r$. On prend le logarithme, puis la racine :

$$\left(\frac{t_r}{\eta}\right)^{\beta} = -\ln r$$

   On isole le temps :

$$t_r = \eta\,(-\ln r)^{1/\beta}$$

2. $t_r = 4\,000 \times (0{,}1054)^{1/3} \approx 1\,889$ h. La machine fait 70 h par semaine : $1\,889/70 \approx 27$ semaines. On choisit **26 semaines**, soit 1 820 h.

3. $R(1\,820) = e^{-0{,}091} \approx 0{,}913$.

4. La probabilité cherchée est un rapport :

$$\frac{R(11\,820)}{R(10\,000)} = e^{-(11\,820 - 10\,000)/20\,000} = e^{-0{,}091} \approx 0{,}913$$

   C'est exactement celle d'un capteur neuf.

5. La courroie : la changer toutes les 26 semaines. Le capteur : **ne pas** le changer à date fixe, car le remplaçant ne serait pas plus sûr. On en garde un en magasin, avec la page qui explique le réglage.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Nora affirme : « Changer toutes les pièces chaque année évite les pannes. » Vrai ou faux ? Justifiez.
2. Comment vérifie-t-on un schéma électrique et une sauvegarde pendant la réception ?
3. Une pièce tient 840 000 cycles. La machine en fait 1 000 par heure, 14 h par jour. Après combien de jours la changer ?
4. L'installation d'une machine entre-t-elle dans son coût d'acquisition ?
5. Cette question vient du cours de fiabilité. Une machine a une MTBF de 95 h et un MTTR de 5 h. Quelle est sa disponibilité ?

**Solution**

1. **Faux.** Une pièce sans usure n'est pas plus sûre neuve, et chaque remontage peut créer une panne. À revoir : [Trois façons d'entretenir](#trois-facons-d-entretenir).
2. **Suivre quelques fils au hasard, recharger la sauvegarde.** À revoir : [Règle 1](#regle-1-commander-le-dossier-technique-avec-la-machine).
3. **60 jours de production.** $840\,000/(1\,000 \times 14)$. À revoir : [Règle 3](#regle-3-ecrire-un-plan-preventif-que-l-on-peut-tenir).
4. **Oui.** C'est un coût direct pour la faire fonctionner. À revoir : [Règle 7](#regle-7-donner-a-la-comptabilite-les-bonnes-lignes).
5. **95 %.** $95/100$. À revoir : [Règle 4](#regle-4-verifier-que-le-plan-laisse-la-machine-produire).

## L'essentiel

- On demande le dossier au contrat, et l'on s'en sert pendant les essais.
- La fiche GMAO existe avant la première panne, et s'arrête à la pièce que l'on commande.
- Une durée en cycles se convertit avec sa propre cadence :
  - $\boldsymbol{T = \dfrac{N}{c \times h}}$
- On gagne de la disponibilité en espaçant les pannes, ou en réparant plus vite :
  - $\boldsymbol{D = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}}$
- On garde une pièce quand son absence coûte plus que sa place.
- Une formation se prouve par un geste réussi.
- La comptabilité a besoin du coût complet, de la date de mise en service et des composants.
- Image mentale : adopter un chien. Le jour de la fête compte peu. On demande le carnet de vaccination, la marque des croquettes, le numéro du vétérinaire, et qui le sort le soir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir comment entretenir | grave ? prévisible ? s'use ? | Trois façons |
| Accepter un dossier technique | suivre trois fils, recharger, commander une pièce | Règle 1 |
| Créer une fiche GMAO | arbre jusqu'à la pièce commandée, criticité A, B, C | Règle 2 |
| Fixer une fréquence | cycles ÷ (cadence × heures par jour), arrondi vers le bas | Règle 3 |
| Vérifier un plan préventif | heures d'entretien comparées à l'arrêt permis | Règle 4 |
| Garder ou non une pièce | pannes × délai × coût d'arrêt, comparé au coût de garde | Règle 5 |
| Juger une formation | noms, gestes faits seul, limites | Règle 6 |
| Remplir la fiche d'immobilisation | achat, transport, installation, essais ; composants à part | Règle 7 |
| Dater un remplacement | échelle × (−ln fiabilité) puissance 1/β, seulement si l'organe s'use | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Organisation de la maintenance (Institut national de recherche et de sécurité, INRS)](https://www.inrs.fr/risques/maintenance.html) : préparation et prévention.
- [Maintenance : des activités à risques, ED 123 (INRS)](https://www.inrs.fr/media.html?refINRS=ED%20123) : pourquoi préparer l'intervention.
- [Réussir l'acquisition d'une machine, ED 6231 (INRS)](https://www.inrs.fr/media.html?refINRS=ED%206231) : dossier de maintenance à demander, pièces, délai d'intervention.
- [Plan comptable général, version au 1ᵉʳ janvier 2026 (Autorité des normes comptables)](https://www.anc.gouv.fr/plan-comptable-general-0) : coût d'acquisition (213-8), composants (214-9), début de l'amortissement (214-12).
- [Formation à la sécurité et équipements de travail, article R4323-3 (Code du travail numérique)](https://code.travail.gouv.fr/code-du-travail/r4323-3) : formation complétée quand l'équipement évolue.

## Vidéos et liens

- [Vidéos : créer un plan de maintenance préventive dans une GMAO (YouTube)](https://www.youtube.com/results?search_query=GMAO+plan+de+maintenance+pr%C3%A9ventive)
- [Vidéos : disponibilité, MTBF et MTTR (YouTube)](https://www.youtube.com/results?search_query=disponibilit%C3%A9+MTBF+MTTR+maintenance)
- [Analyse des modes de défaillance d'une fabrication](../fil-2-analyse-technique/amdec-processus-fabrication.md) : relier une panne à un contrôle.
