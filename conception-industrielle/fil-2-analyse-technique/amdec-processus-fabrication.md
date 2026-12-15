---
id: Timmy-IND-ATE-APRO-001
titre: AMDEC procédé : maîtriser les risques d'une fabrication
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, amdec, procédé, fabrication, qualité]
ordre: 6
resume: Le contexte de fabrication AeroRive possède la gamme, l'AMDEC procédé, le plan de contrôle et les résultats des lots de supports aéronautiques. Le cours suit la pièce de la réception matière à l'emballage, puis transmet les exigences de format, d'identification et de flux au contexte d'intégration.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN IEC 60812, reprise d'une norme de la Commission électrotechnique internationale (IEC), analyse des modes de défaillance et de leurs effets ; Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) ; Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, fiches du répertoire national des certifications professionnelles (RNCP) 39056 puis 42534)** · **Vient de** : [Des fonctions techniques à l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC)](vers-amdec.md) · **Sert à** : [AMDEC moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md), [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Développer » et « Produire », ressources de conception, méthodes, qualité et production industrielle ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), conception de systèmes mécaniques industriels complexes

# Ce que la méthode représente

## Introduction accessible : analyser la façon de fabriquer

Un produit peut être bien conçu et pourtant sortir non conforme de l'atelier. Une erreur de réglage, une opération oubliée ou un contrôle mal défini suffit à créer un défaut. L'AMDEC procédé demande : à chaque étape de fabrication, comment l'opération pourrait-elle manquer son objectif, qu'est-ce que cela provoquerait, et comment l'équipe le verrait-elle ?

Le fil rouge suit une entreprise fictive qui fabrique un support de rail de siège pour l'industrie aéronautique. La pièce n'est pas déclarée critique pour le vol ; les caractéristiques et les chiffres servent uniquement à apprendre la méthode. La gamme comprend la réception d'un lopin d'aluminium, le débit, l'usinage, l'ébavurage, le lavage, le contrôle dimensionnel, le marquage et l'emballage.

::: facile
Une gamme décrit les étapes pour fabriquer une pièce.
On utilise l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC).
Une AMDEC procédé cherche ce qui peut rater à chaque étape.
L'équipe prévoit comment éviter le défaut ou le détecter.
:::

## Choisir le bon objet d'analyse

Une AMDEC commence par un périmètre écrit. Sans cette limite, deux groupes analysent des objets différents et comparent des lignes qui ne répondent pas aux mêmes questions.

| Analyse | Objet principal | Question typique |
|---|---|---|
| AMDEC produit ou conception | La pièce ou le système conçu | La conception peut-elle ne pas satisfaire une fonction ou une exigence ? |
| AMDEC procédé | Les opérations qui fabriquent ou transforment le produit | Une opération peut-elle créer ou laisser passer un défaut ? |
| AMDEC moyen | La machine ou l'équipement de production | Le moyen peut-il perdre sa fonction, arrêter la ligne ou produire une dérive ? |

Ce cours étudie les opérations de fabrication du support. Prenons une perceuse qui perd sa position : cette dérive relève de l'[AMDEC moyen](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md). Le trou décalé qu'elle crée relève de l'AMDEC procédé.

Si la position du trou rend la pièce impropre à sa fonction, l'[AMDEC produit](vers-amdec.md) la traite aussi. Les analyses communiquent leurs résultats, mais ne fusionnent pas leurs périmètres.

L'AMDEC procédé ne remplace ni l'analyse de risques pour la sécurité au travail ni une procédure de conformité du moyen. Prenons un équipement neuf visé à partir du 20 janvier 2027. L'analyse de fabrication de la pièce y reste distincte des obligations du fabricant de la machine, fixées par le règlement (UE) 2023/1230.

::: facile
Le produit, le procédé et la machine sont 3 objets différents.
On écrit le périmètre avant d'ouvrir la grille.
Une même défaillance peut demander plusieurs analyses liées.
:::

## Décrire la gamme avant de chercher les défaillances

Le groupe commence par observer le travail réel et rassembler les documents qui décrivent la fabrication :

- le plan et ses révisions, les spécifications client et les caractéristiques à contrôler ;
- la gamme opératoire, les instructions, les paramètres autorisés et les temps de cycle ;
- les moyens, outils, logiciels, gabarits et moyens de mesure ;
- les compétences et autorisations requises pour chaque poste ;
- les non-conformités, retouches, rebuts, arrêts et retours d'expérience disponibles ;
- les étapes externalisées, transferts, attentes et conditions de stockage.

La gamme est ensuite découpée en opérations observables. Une étape trop large, comme « usiner la pièce », masque les mécanismes de défaut. On la sépare par exemple en montage, positionnement du repère, perçage, fraisurage, changement d'outil et contrôle en cours d'opération.

::: facile
On observe la fabrication telle qu'elle se déroule.
Chaque ligne décrit une opération assez précise.
Un changement d'outil ou de réglage peut être une étape à part.
:::

## Constituer un groupe qui connaît le travail

L'AMDEC procédé est un travail d'équipe. Le pilote prépare le périmètre, anime les séances et suit le plan d'action. Les personnes de fabrication décrivent la réalité de l'opération. La qualité apporte les exigences et les résultats de contrôle. Les méthodes expliquent la gamme et les paramètres. La maintenance précise l'état des moyens.

La logistique décrit l'identification et les transferts. Le fournisseur d'un procédé spécial contribue aux opérations qu'il réalise.

L'équipe garde les faits séparés des hypothèses. « L'opérateur oublie souvent » n'est pas une cause suffisamment précise ; « le réglage de l'origine est recopié manuellement depuis une feuille sans contrôle de révision » décrit une condition vérifiable.

Les personnes ne sont pas notées dans l'AMDEC : on analyse les tâches, les moyens, l'information et les conditions du système de travail.

::: facile
Les personnes qui font le travail participent à l'analyse.
On décrit les conditions de travail et les moyens.
On cherche à améliorer le procédé, pas à désigner un coupable.
:::

## Conduire l'analyse en huit passages

L'AMDEC devient plus régulière si l'équipe suit le même ordre de travail. Elle ne commence pas par remplir les notes : elle établit d'abord le périmètre et les faits.

1. **Définir l'objet et les limites.** Nommer le produit, la famille, l'atelier, les équipes, la période et les interfaces exclues.
2. **Rassembler les exigences.** Lire le plan, les spécifications, les exigences de traçabilité, les limites de procédé et les documents à remettre.
3. **Décrire la séquence réelle.** Marcher le flux, observer les gestes et noter les attentes, transferts, changements de série et reprises.
4. **Définir les fonctions par opération.** Écrire le résultat attendu, avec la référence technique ou qualité qui le décrit.
5. **Rechercher les modes.** Demander ce qui peut ne pas être fait, être fait incorrectement, ou être fait au mauvais moment.
6. **Écrire causes et effets.** Relier chaque mode à une cause vérifiable et à l'effet sur l'opération suivante, le produit et le client.
7. **Évaluer contrôles et priorités.** Coter selon l'échelle locale, consigner les preuves et appliquer les règles de priorité.
8. **Affecter, vérifier et mettre à jour.** Suivre les actions, contrôler leur efficacité et réviser l'analyse après changement ou incident.

À chaque passage, le groupe conserve une trace de ses décisions. Si une donnée manque, la ligne reste provisoire avec un propriétaire et une date d'obtention. Une hypothèse non vérifiée n'est pas réécrite en fait au moment de la clôture.

| Point de préparation | Exemple de preuve d'entrée |
|---|---|
| Révision du produit | Plan client approuvé et nomenclature correspondante |
| Révision du procédé | Gamme signée, instructions de poste et programmes identifiés |
| Historique | Relevé de rebuts, retouches et dérogations sur une période définie |
| Moyens de contrôle | Liste des instruments, statut d'étalonnage et méthode associée |
| Changement récent | Compte rendu de modification et vérification de première pièce |
| Compétences | Matrice de qualification des personnes affectées aux opérations |

::: facile
On observe la gamme avant de donner des notes.
Chaque hypothèse reçoit une vérification.
Une ligne provisoire garde un responsable et une date.
:::

# Les formules

## Construire une ligne : fonction, mode, effet, cause et contrôle

Une ligne correspond à un mode de défaillance d'une opération. Elle s'écrit comme une chaîne de raisonnement :

| Élément | Question | Exemple de l'opération de perçage |
|---|---|---|
| Opération | Quelle étape est étudiée ? | Percer les trous d'assemblage |
| Fonction de l'opération | Quel résultat doit-elle produire ? | Produire des trous aux positions et diamètres spécifiés |
| Mode de défaillance | Comment le résultat peut-il être incorrect ? | Trou décalé |
| Effet | Que se passe-t-il si le défaut atteint l'étape suivante ou le client ? | La pièce ne s'assemble pas au gabarit client |
| Cause | Quelle condition rend le mode possible ? | Le mauvais repère de pièce est chargé dans la commande |
| Prévention actuelle | Qu'est-ce qui réduit la probabilité d'apparition ? | Programme validé et verrouillé par référence |
| Détection actuelle | Qu'est-ce qui détecte le mode avant l'étape suivante ? | Mesure de première pièce sur machine tridimensionnelle |

Chaque mode a sa propre ligne. Si deux causes produisent le même mode, le groupe les sépare lorsque leur fréquence, leurs contrôles ou leurs actions diffèrent. Si un mode a plusieurs effets, l'équipe consigne l'effet le plus éloigné dans la chaîne et, lorsque c'est nécessaire, les effets intermédiaires.

::: demonstration Décrire une ligne sans confondre cause et effet
**Données.** À l'opération de perçage, le trou est décalé parce qu'un repère incorrect est utilisé. Le client ne peut pas monter la pièce.

**On cherche.** Le mode, la cause et l'effet.

**Raisonnement.** Démonstration directe : on remonte de la conséquence observée vers la manière dont elle apparaît, puis vers la condition qui peut la produire.

**Étape 1.** « Pièce impossible à assembler » décrit l'effet chez le client.

**Étape 2.** « Trou décalé » décrit le mode visible sur la pièce.

**Étape 3.** « Mauvais repère chargé » décrit la cause possible au poste.

**Conclusion.** Une ligne cohérente se lit : le mauvais repère peut décaler le trou, ce qui empêche le montage client.
:::

## Coter et hiérarchiser sans donner une fausse précision

La cotation aide le groupe à organiser la discussion. Elle ne transforme pas un jugement en mesure physique. Les échelles doivent être écrites avant la cotation, avec des critères observables adaptés au procédé. Les échelles ci-dessous sont pédagogiques ; une entreprise les remplace par ses règles approuvées.

| Note | Gravité de l'effet | Occurrence de la cause | Non-détection avant l'étape suivante |
|---|---|---|---|
| 1 | Écart mineur corrigé au poste, sans retouche de pièce | Cas isolé, jamais observé dans l'historique disponible | Contrôle automatique qui bloque le défaut avant transfert |
| 2 | Retouche simple ou arrêt court, sans livraison non conforme | Rare, quelques cas documentés | Contrôle défini à fréquence régulière, résultat enregistré |
| 3 | Rebut, retouche lourde ou blocage d'un lot | Répétition visible dans l'historique | Contrôle par échantillonnage ou après plusieurs opérations |
| 4 | Effet important pour le client, le programme ou la sécurité | Cause répétée ou favorisée par des conditions fréquentes | Aucun contrôle efficace avant détection par l'étape suivante ou le client |

Le groupe peut calculer un indice conventionnel :

$$C = G \times O \times D$$

où $G$ est la gravité, $O$ l'occurrence et $D$ la difficulté de détection. Ici, une valeur élevée de $D$ signifie que le défaut échappe facilement aux contrôles. Certaines organisations utilisent d'autres noms, d'autres échelles ou d'autres règles de priorité : on conserve donc toujours la définition à côté du résultat, pour que la note garde son sens.

Un indice n'est pas une probabilité ni une preuve de conformité. Deux lignes de même produit peuvent avoir des combinaisons différentes. Une faible occurrence ou une bonne détection ne compense pas mécaniquement la gravité.

Les risques liés à la sécurité, aux exigences réglementaires ou aux caractéristiques critiques suivent les règles de décision de l'entreprise et les textes applicables.

::: facile
Les notes servent à décider où regarder d'abord.
Elles restent des estimations.
Le groupe explique chaque note par un fait ou une hypothèse.
:::

## Définir les actions puis vérifier leur effet

Une action vise une cause, une prévention ou un contrôle. Elle doit avoir :

- un résultat attendu et un critère de fermeture ;
- un responsable qui possède l'autorité et les moyens ;
- une échéance liée au prochain lot ou au prochain jalon ;
- une preuve de réalisation et une preuve d'efficacité ;
- une cotation résiduelle après observation du procédé modifié.

Une formation seule n'est pas une preuve d'efficacité. Le groupe vérifie que l'instruction a été comprise, que l'erreur est détectée ou rendue impossible, et que le procédé reste maîtrisé dans les conditions réelles. Une action qui change le contrôle peut diminuer la difficulté de détection ; elle ne diminue pas automatiquement la gravité intrinsèque de l'effet.

La criticité résiduelle est recotée après mise en place et vérification de l'action. Une action non mise en œuvre n'est pas prise en compte dans la cotation résiduelle. Un risque accepté conserve son propriétaire, sa justification, son échéance de réexamen et l'autorité qui l'a accepté.

::: demonstration Recalculer l'indice après une action
**Données.** Pour un trou décalé, le groupe a retenu $G=3$, $O=3$, $D=3$. Il ajoute une vérification automatique de l'identifiant du programme avant usinage. Après les premiers lots, l'équipe observe $O=2$ et $D=1$. L'effet potentiel reste le même.

**On cherche.** Les indices initial et résiduel.

**Raisonnement.** Démonstration directe : on applique la même convention de cotation avant et après action. Seules les notes justifiées par les résultats du contrôle changent.

**Étape 1.** Avant action, $C = G \times O \times D = 3 \times 3 \times 3 = 27$.

**Étape 2.** Après action observée, $C' = G \times O' \times D' = 3 \times 2 \times 1 = 6$.

**Étape 3.** La gravité reste à 3, car le défaut aurait toujours le même effet s'il échappait au nouveau contrôle.

**Conclusion.** L'indice passe de 27 à 6 selon l'échelle choisie. Cette baisse ne vaut que si les résultats des lots confirment l'efficacité du verrouillage et du contrôle.
:::

## Prévenir, détecter et contenir : trois fonctions différentes

La prévention agit avant que la cause ne produise le mode. La détection reconnaît le mode avant qu'il n'atteigne l'étape suivante. Le confinement, lui, limite la propagation une fois le défaut découvert, en bloquant les pièces déjà produites. Aucune des trois ne remplace les autres.

| Réponse | Moment | Exemple |
|---|---|---|
| Prévenir | Avant l'apparition | Programme référencé automatiquement à l'ordre de fabrication |
| Détecter | Après apparition, avant transfert | Contrôle du premier trou avant la poursuite du lot |
| Contenir | Après découverte | Bloquer et identifier toutes les pièces depuis le dernier contrôle valide |

Pour une caractéristique importante, le plan de contrôle précise quoi mesurer, sur quelle pièce, avec quel moyen, à quelle fréquence, selon quel critère et quelle réaction en cas d'écart. Une ligne AMDEC sans réaction définie au contrôle laisse l'opérateur sans règle lorsque le résultat sort de la tolérance.

::: facile
Prévenir évite le défaut.
Détecter repère le défaut avant l'étape suivante.
Contenir empêche un défaut découvert de se propager.
:::

## Passer de l'AMDEC au plan de contrôle

L'AMDEC décrit les scénarios ; le plan de contrôle donne les consignes exécutables au poste et aux responsables qualité. Pour chaque caractéristique retenue, l'équipe raccorde la ligne AMDEC au contrôle réel.

| Champ du plan de contrôle | Décision nécessaire |
|---|---|
| Étape et caractéristique | Où et quoi vérifier ? |
| Spécification | Quelle valeur, plage, classe ou état est attendu ? |
| Moyen et méthode | Avec quel instrument et quelle instruction ? |
| Échantillonnage | Sur quelle pièce, à quel moment et à quelle fréquence ? |
| Responsable | Qui exécute, qui vérifie et qui décide en cas d'écart ? |
| Enregistrement | Où conserver la valeur, l'identité de pièce et la révision utilisée ? |
| Réaction | Arrêter, isoler, prévenir, trier ou reprendre selon quelle règle ? |
| Réexamen | Quel résultat déclenche une revue de l'AMDEC ? |

Un résultat conforme ne prouve que la caractéristique mesurée dans les conditions de l'essai. Il ne prouve pas automatiquement toutes les caractéristiques du produit ni la stabilité à long terme. Les fréquences de contrôle s'appuient sur les exigences, le risque, les capacités et les données de fabrication ; elles ne sont pas choisies uniquement pour alléger le temps de cycle.

L'équipe vérifie aussi la chaîne des instruments : l'instrument doit être adapté à la tolérance, son statut doit être valide et la méthode doit permettre de répéter la mesure. Si deux équipes lisent les mêmes pièces différemment, le système de mesure devient lui-même un sujet d'analyse.

::: facile
Rappel : analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC).
L'AMDEC dit pourquoi un contrôle est utile.
Le plan de contrôle dit comment le faire.
Une réaction écrite aide quand un résultat sort de la règle.
:::

## Approfondissement : arbitrer lorsque les notes sont incertaines (BAC+5)

Dans une étude avancée, les notes d'occurrence et de détection reposent parfois sur peu de données. Le groupe évite de présenter une cotation ponctuelle comme une vérité exacte. Il peut conserver une plage de notes, un niveau de confiance et la source de l'estimation.

| Ligne | G | O estimée | D estimée | Informations disponibles |
|---|---|---|---|---|
| Mauvaise version de programme | 3 | 2 à 3 | 2 à 4 | 1 incident connu, journal partiel |
| Bavure non retirée | 2 | 2 | 1 à 2 | Retouches consignées sur deux lots |
| Perte d'identification du bac | 3 | 1 à 3 | 3 à 4 | Aucun historique exploitable |

Le produit des notes ne suffit pas pour classer les trois scénarios. L'équipe compare aussi la gravité, la qualité des données, la possibilité de contenir le défaut, la robustesse des contrôles et l'effort requis pour apprendre. La ligne de perte d'identification peut mériter une action de collecte d'information avant qu'un chiffre moyen ne la place trop bas.

Une analyse de sensibilité consiste à recalculer la priorité avec les bornes plausibles. Si le classement change selon une note incertaine, le groupe l'indique et définit une mesure de réduction d'incertitude. Une campagne de mesure, un essai d'aptitude, une étude de répétabilité ([maîtrise statistique des procédés (MSP) et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md)) ou une surveillance temporaire peuvent fournir des données plus solides.

Les interactions entre opérations demandent aussi de remonter la chaîne. Un contrôle peut être efficace isolément, mais devenir inopérant si l'identification de lot se perd au transfert. La revue examine alors les dépendances : outil → programme → pièce → mesure → enregistrement → libération du lot. Les ruptures d'interface deviennent des lignes ou des actions propres.

::: demonstration Vérifier si une priorité résiste aux hypothèses
**Données.** Pour la perte d'identification, $G=3$, $O$ est entre 1 et 3, et $D$ entre 3 et 4. Pour une bavure, $G=2$, $O=2$, $D=2$.

**On cherche.** Si une seule valeur d'indice donne un classement robuste.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule les deux bornes de la première ligne, puis l'indice de la seconde. La comparaison signale si les hypothèses peuvent renverser l'ordre.

**Étape 1.** Les notes sont positives, donc le produit croît quand $O$ ou $D$ croît : ses extrêmes sont atteints aux bornes. La perte d'identification vaut au minimum $G \times O_{\min} \times D_{\min} = 3 \times 1 \times 3 = 9$ et au maximum $G \times O_{\max} \times D_{\max} = 3 \times 3 \times 4 = 36$.

**Étape 2.** La bavure vaut $2 \times 2 \times 2 = 8$.

**Étape 3.** Même la borne basse de la première ligne reste supérieure dans ces échelles. En revanche, la largeur de l'intervalle justifie de mieux documenter l'occurrence et les moyens de détection.

**Conclusion.** Le classement reste prioritaire sous les hypothèses étudiées ; la décision de collecte de données est conservée.
:::

L'analyse avancée ne remplace pas le jugement responsable. Elle rend visible l'incertitude, permet de justifier la décision et signale où un essai ou un retour d'expérience apporterait le plus d'information.

## Animer et maintenir l'analyse au poste

Une personne seule qui remplit des cases ne produit pas une AMDEC procédé utile. L'équipe réunit les compétences qui voient les étapes sous des angles différents : méthodes, production, qualité, maintenance, conception produit et, selon l'opération, métrologie ou santé-sécurité. L'animateur garde le périmètre et le vocabulaire stables ; le propriétaire de la gamme répond des décisions et des actions.

Une revue peut suivre huit passes courtes :

1. **Fixer le périmètre.** Nommer le produit, la révision, le site, la ligne, les équipes et les limites de l'étude.
2. **Confirmer les exigences.** Relier chaque caractéristique importante aux plans, spécifications, tolérances, règles de traçabilité et critères client qui s'appliquent.
3. **Vérifier la gamme réelle.** Marcher le flux et confirmer les opérations, transferts, attentes, changements de série, reprises et contrôles réellement utilisés.
4. **Décrire la fonction d'étape.** Indiquer la transformation, l'information ou la protection attendue à chaque opération.
5. **Chercher les défaillances.** Pour chaque opération, explorer perte, dégradation, excès, inversion, omission, erreur d'identification et propagation vers l'étape suivante.
6. **Évaluer et décider.** Décrire les éléments probants, noter selon l'échelle locale, appliquer les règles d'escalade et choisir des actions dans l'ordre des risques et obligations.
7. **Transférer au poste.** Mettre à jour instruction, plan de contrôle, maintenance, réaction aux écarts, formation et enregistrements.
8. **Vérifier l'efficacité.** Examiner les résultats de lots ou d'essais convenus, les dérives et les incidents ; maintenir ouvertes les hypothèses non démontrées.

La revue ne cherche pas un accord artificiel sur chaque chiffre. Si une personne cote l'occurrence à 2 et une autre à 4, le compte rendu capture la définition de l'échelle, les données consultées et la raison du désaccord.

Le pilote choisit la suite : vérifier les incidents, conduire une observation, lancer une étude de mesure ou retenir provisoirement la valeur prudente définie par les règles internes.

| Événement déclencheur | Mise à jour à considérer |
|---|---|
| Changement de matière, fournisseur ou définition produit | Réviser les modes, causes, caractéristiques et preuves affectés |
| Nouvelle machine, nouvel outil ou nouvelle version de programme | Réexaminer la gamme, la validation de démarrage et les interfaces avec l'AMDEC moyen |
| Dérive du procédé ou résultat hors tolérance | Isoler le produit concerné, vérifier la réaction, les lots exposés et la maîtrise de la cause |
| Modification du plan de contrôle ou de la fréquence | Confirmer que le risque, la [capabilité du procédé](../../mathematiques/fil-4-statistiques/msp-capabilite.md) et les exigences justifient le changement |
| Incident, réclamation, rebut ou reprise répétée | Rapprocher les données de l'analyse, revoir la cotation et ouvrir une action si nécessaire |
| Action terminée | Vérifier une preuve d'installation puis une preuve de performance en production représentative |

La fréquence ne se décide pas en fonction du seul coût de contrôle. Une mesure à 100 % peut manquer une erreur si le montage ou l'instrument est mal adapté. À l'inverse, un prélèvement peut suffire pour un paramètre stable et démontré, dans un cadre qualité donné.

Le choix dépend de l'exigence, de la capacité observée, de la détection, de la gravité d'échappée et des règles client. Si la caractéristique est spéciale ou soumise à une validation particulière, l'équipe reprend les obligations et documents applicables avant d'approuver une réduction de contrôle.

### Approfondissement : maîtriser les interfaces et la preuve (BAC+5)

Une chaîne de fabrication combine parfois plusieurs propriétaires. Le bureau méthodes définit le programme et l'opérateur sélectionne la référence. La maintenance protège la configuration, le service qualité libère le lot et le système d'information conserve l'historique. Une ligne « mauvaise version utilisée » ne sera maîtrisée que si les interfaces entre ces rôles sont décrites et vérifiables.

Pour une action d'identification automatique, l'ingénieur peut construire une matrice de preuve plutôt qu'annoncer « risque supprimé » :

| Question | Preuve possible | Limite à documenter |
|---|---|---|
| La bonne révision est-elle chargée ? | Enregistrement du numéro de programme lié à l'ordre de fabrication | Vérifier la révision de la gamme maître et son approbation |
| Le programme bloque-t-il une référence incompatible ? | Essai avec un identifiant valide puis un identifiant erroné | Tester les variantes, les reprises et le mode dégradé |
| La traçabilité suit-elle la pièce ? | Échantillon de dossier de fabrication complet | Confirmer la conservation après transfert et reconditionnement |
| La réaction à l'écart fonctionne-t-elle ? | Test de blocage, alerte et mise en quarantaine | Définir qui peut autoriser le redémarrage |
| La mesure reste-t-elle valable ? | Enregistrement de statut et vérification périodique de l'instrument | Contrôler dérive, étendue, résolution et répétabilité |

Une preuve montre un résultat dans un périmètre, un état de configuration et une date donnés. Elle ne s'étend pas automatiquement à une autre référence, un autre site ou une version logicielle modifiée. À chaque changement, le responsable vérifie quels essais restent représentatifs et si les critères d'acceptation ont changé.

Le niveau BAC+5 consiste à arbitrer entre risque, coût, capacité, robustesse et information encore manquante. L'équipe évite de comparer uniquement la somme des produits $G\times O\times D$. Une gravité élevée, une cause inconnue ou une barrière dépendante d'une même source d'énergie peut exiger une décision particulière, même si le total arithmétique paraît faible.

Pour rendre l'arbitrage défendable, l'équipe documente les options rejetées, les hypothèses, les personnes responsables, les échéances, le risque résiduel, les conditions d'arrêt et le fait qui déclenchera une nouvelle revue.

::: facile
Une équipe écrit la gamme telle qu'elle est réellement utilisée.
Elle relie les causes aux contrôles et aux réactions prévues.
Après une modification ou un incident, elle revoit les lignes touchées.
Une action n'est close qu'après une preuve adaptée.
:::

## Lien avec le règlement des moyens neufs

Ce cours porte sur le procédé qui fabrique la pièce.

Il ne déclare pas la machine conforme au règlement (UE) 2023/1230. Pour une machine neuve mise sur le marché ou en service à partir du 20 janvier 2027, le fabricant porte l'évaluation de conformité applicable et la documentation technique. L'AMDEC procédé de l'utilisateur ne remplace pas ces tâches. [Règlement (UE) 2023/1230, articles 10, 21, 24, 25 et 54](https://eur-lex.europa.eu/eli/reg/2023/1230/en)

Le groupe peut néanmoins constater qu'une étape de fabrication dépend d'une fonction de la machine : sélection du programme, bridage, aspiration, mesure ou arrêt en cas d'écart. Il transmet cette information à l'équipe d'intégration ou au responsable de l'AMDEC moyen. Le point de passage contient la cause, l'effet, la preuve actuelle, l'action demandée et le responsable de réponse.

Au niveau BAC+5, la revue vérifie les frontières entre procédé utilisateur, moyen fourni, intégration de plusieurs ensembles et installation sur site. L'équipe ne choisit pas le responsable légal à partir d'une simple ligne AMDEC : elle décrit le périmètre factuel et fait valider la répartition des obligations par les acteurs compétents.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    A["Support aéronautique<br/>définition et exigences"] --> B["Gamme de fabrication<br/>opérations"]
    B --> C["AMDEC procédé<br/>causes et contrôles"]
    C --> D["Plan de contrôle<br/>réaction et preuve"]
    D --> E["Cartons identifiés<br/>formats et besoins de flux"]
    E --> G["AMDEC moyen<br/>machine et intégration"]
    F["CdCF de la cellule<br/>AeroRive"] --> H["Conception de la cellule<br/>AMDEC produit"]
    H --> G
    G --> I["Acquisition et chantier<br/>Fil 3"]
    D --> J["Résultats des lots<br/>et amélioration"]
```

Le cours précédent [Des fonctions techniques à l'AMDEC](vers-amdec.md) étudie la cellule de palettisation conçue par Mécapont comme son produit. Ici, l'équipe étudie séparément le procédé qui usine et emballe les supports manipulés par cette cellule. Le lien entre les contextes passe par les formats de carton, l'identification, la traçabilité et les besoins de flux.

Si une cause relève du moyen, la ligne est liée à l'[AMDEC du moyen](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md), qui analyse la machine. Les exigences et essais de la cellule restent liés au [cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md).

Une fois les notes posées, l'AMDEC transmet des contrôles au plan de surveillance, des actions aux responsables, et des hypothèses à la revue des [risques](../../management-de-projet/fil-4-pilotage/risques.md). Les résultats des lots ramènent ensuite de nouvelles données à l'équipe.

## Contexte borné DDD : procédé de fabrication

Un **contexte borné** vient de la conception pilotée par le domaine (DDD, de l'anglais « Domain-Driven Design ») : une équipe y tient un modèle, et chaque mot n'y a qu'un sens. Le cours [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) présente cette notion.

Le contexte méthodes/production/qualité est la référence pour la gamme réellement exécutée, les opérations, les caractéristiques du produit, les contrôles, les lots et la réaction aux écarts. Une cause relevant d'un moyen est transmise au propriétaire de sa conception ou de son intégration ; l'AMDEC procédé ne change pas elle-même une configuration de machine.

**Entrées.** Définition et révision du support, exigences produit, séquence de fabrication, formats de carton et règles d'identification. **Sorties.** `Gamme et contrôle définis`, risques procédé affectés, critères d'arrêt ou de confinement, retours de lots et besoins d'identification et de manutention transmis au contexte moyen.

**Invariant.** Un résultat de mesure appartient au lot, à l'opération et au plan de contrôle appliqué.

Un changement de plan, de matière ou de programme garde sa date d'effet : les enregistrements anciens ne sont pas recalculés comme s'ils venaient de la nouvelle version. Les événements de production alimentent la revue de procédé et, lorsqu'ils révèlent une cause liée au moyen, la revue du [fil 3](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md).

# Exemple travaillé

## Cas fil rouge : fabriquer un support de rail

Le fabricant fictif reçoit un lopin matière identifié, usine quatre perçages et deux surfaces d'appui, ébavure, lave, contrôle et emballe le support. Les cotes d'exemple ne décrivent aucune pièce réelle.

L'exigence illustrée est la position de quatre trous par rapport à une référence de la pièce. Le document de fabrication prévoit une tolérance de position de 0,20 mm et une mesure de première pièce.

L'équipe choisit l'opération « régler et lancer le perçage ». Elle décrit le mode « position des trous hors tolérance », l'effet « la pièce ne s'assemble pas dans le gabarit client », et une cause « mauvais repère ou mauvaise version du programme chargé ».

Le contrôle actuel mesure la première pièce seulement. Le défaut d'une pièce suivante peut donc se propager si l'outil glisse ou si le réglage change.

| Élément de la ligne | État initial |
|---|---|
| Fonction de l'opération | Percer les trous au bon diamètre et à la bonne position |
| Mode | Position des trous hors tolérance |
| Effet | Assemblage impossible, arrêt du lot, retouche ou rebut |
| Cause | Repère ou version de programme incorrect |
| Prévention | Revue de la version, réglage par opérateur qualifié |
| Détection | Mesure de première pièce, puis contrôle périodique |
| G, O, D | 3, 3, 3 selon l'échelle locale |
| C | 27, indice conventionnel de priorité |

L'équipe propose trois actions. Premièrement, l'ordre de fabrication associe automatiquement la référence pièce à la version approuvée du programme. Deuxièmement, le premier article est contrôlé après chaque changement de série ou d'outil. Troisièmement, le plan de réaction bloque le lot depuis le dernier contrôle conforme si une mesure sort de la tolérance.

Le responsable méthodes est propriétaire de l'association programme-référence. La qualité valide la caractéristique et la méthode de mesure. Le chef d'équipe vérifie le blocage du lot. Chaque action a une date de fin avant la production série et une preuve d'efficacité : journal de programme, rapports de première pièce et exercice de simulation de réaction.

## Revue de la cotation après une campagne pilote

Après la série pilote, le contrôle automatique empêche le mauvais programme et les mesures de 30 pièces restent conformes. Les chiffres ci-dessous sont des données de formation, pas un taux industriel certifié. L'occurrence $O$ passe de 3 à 1 selon l'échelle du cours ; la non-détection $D$ passe de 3 à 1. La gravité reste à 3.

:::: calcul Cotation illustrative après action
- [2] On part de la définition de l'indice résiduel : $C' = G' \times O' \times D'$.
- [3] L'indice initial vaut $C = 3 \times 3 \times 3 = 27$.
- [3] La gravité ne change pas : $G' = 3$.
- [3] La prévention vérifiée fait passer l'occurrence retenue à $O' = 1$.
- [3] Le contrôle de première pièce et le verrouillage font passer la non-détection à $D' = 1$.
- [4] On multiplie les trois notes résiduelles : $C' = 3 \times 1 \times 1$.
- [1] Résultat : $C' = 3$, sous le seuil interne d'exemple de 8.
::::

Le groupe n'efface pas la ligne. Il enregistre le risque résiduel, le résultat de la série pilote et le contrôle de maintien. Si la version du programme change, l'analyse revient en revue.

# Pièges classiques

> **Piège classique : mélanger le mode, la cause et l'effet.** « L'opérateur a mal fait » ne décrit ni la défaillance de l'opération ni la conséquence.  
> **Détection :** relire la chaîne en demandant séparément comment la pièce est incorrecte, pourquoi et avec quel impact.

> **Piège n°2 : analyser toute la gamme dans une seule ligne.** Une ligne « usinage défaillant » ne permet pas de choisir une action.  
> **Détection :** découper la gamme jusqu'à ce qu'une opération ait une fonction et un résultat observable.

> **Piège n°3 : confondre contrôle et prévention.** Un contrôle qui trouve un défaut n'empêche pas sa création.  
> **Détection :** identifier le moment où chaque action agit : avant l'apparition, avant transfert, ou après découverte.

> **Piège n°4 : croire que le produit des notes mesure un risque absolu.** L'indice dépend des échelles et peut masquer des profils différents.  
> **Détection :** conserver les notes séparées, afficher les critères de priorité et examiner les effets graves indépendamment du produit.

> **Piège n°5 : baisser la gravité après avoir ajouté un contrôle.** Le défaut conserve le même effet s'il traverse le contrôle.  
> **Détection :** vérifier si l'action change réellement la conception ou la conséquence, ou si elle ne fait que prévenir/détecter.

> **Piège n°6 : fermer une action quand elle est achetée.** Un capteur neuf ou une formation planifiée ne prouve pas l'efficacité.  
> **Détection :** exiger une preuve de réalisation puis une preuve de fonctionnement sur le procédé réel.

> **Piège n°7 : utiliser cette AMDEC pour déclarer une machine CE.** Elle analyse un procédé de fabrication et ne remplit pas toutes les obligations réglementaires du fabricant.  
> **Détection :** séparer les registres de preuves du procédé utilisateur et ceux de la conformité du moyen.

# Exercices corrigés

Les sept exercices suivent le même lot pilote de supports de rail. Les données sont fictives et créées pour ce cours. Chaque exercice reprend l'étape précédente ; les notes ne sont pas des statistiques certifiées.

## Exercice 1 — Décrire la gamme sans oublier de transfert

La gamme initiale comporte débit, usinage, ébavurage, lavage, contrôle et emballage. Les pièces attendent 24 h dans un bac ouvert entre lavage et contrôle. La référence du programme d'usinage est recopiée à la main.

1. Réécrivez la gamme en opérations observables.
2. Où ajouteriez-vous la vérification du programme et le contrôle du bac ?
3. Quel document demanderiez-vous avant d'analyser les défaillances ?

::: demonstration
**Données.** Six intitulés couvrent la gamme, mais ils ne décrivent ni le chargement du programme ni l'attente après lavage.

**On cherche.** Une suite d'étapes permettant de repérer des modes séparés.

**Raisonnement.** Démonstration directe : on découpe les opérations quand le but, le moyen ou la cause possible change.

**Étape 1.** Séparer d'abord la réception matière et l'identification, le débit, le montage, puis le chargement et la validation du programme. Viennent ensuite l'usinage, le contrôle première pièce et l'usinage du lot. La gamme se termine par l'ébavurage, le lavage, le séchage, l'identification du bac, l'attente protégée, le contrôle final et l'emballage.

**Étape 2.** Vérifier le programme avant l'usinage. Contrôler le bac et le temps d'attente au transfert entre lavage et contrôle.

**Étape 3.** Demander la gamme à jour, les instructions, le plan et ses révisions, le plan de contrôle et la liste des équipements.

**Conclusion.** La gamme doit inclure les transferts et attentes où l'identification ou l'état de la pièce peut se perdre.
:::

## Exercice 2 — Écrire un mode, une cause et un effet

Au contrôle final, un trou est parfois hors position. Un relevé montre que deux programmes ont des noms très proches. Le gabarit client ne peut pas accepter la pièce.

1. Écrivez un mode de défaillance.
2. Proposez deux causes distinctes à analyser séparément.
3. Formulez un effet local puis un effet client.

::: demonstration
**Données.** Le défaut mesuré est la position du trou ; deux versions de programme peuvent être confondues.

**On cherche.** Deux lignes AMDEC possibles.

**Raisonnement.** Démonstration directe : le mode décrit l'écart de la pièce. Chaque cause correspond à une condition distincte.

**Étape 1.** Mode : « position du trou hors tolérance ».

**Étape 2.** Cause A : version de programme incorrecte sélectionnée. Cause B : origine de pièce mal prise après un montage décalé.

**Étape 3.** Effet local : le trou ne suit pas le référentiel du plan. Effet client : la pièce ne s'assemble pas au gabarit et le lot est bloqué.

**Conclusion.** Les deux causes deviennent des lignes distinctes car elles demandent des préventions et des détections différentes.
:::

## Exercice 3 — Donner une cotation justifiée

L'équipe retient pour la cause « mauvaise version du programme » $G=3$, $O=3$, $D=3$. Pour une bavure détectée au contrôle visuel avant emballage, elle propose $G=2$, $O=2$, $D=1$.

1. Calculez les indices conventionnels.
2. Expliquez pourquoi la première ligne reste prioritaire.
3. Quel élément de preuve manque pour transformer les notes en décision robuste ?

::: demonstration
**Données.** Les deux triplets sont définis selon l'échelle de ce cours.

**On cherche.** Les produits et leur interprétation.

**Raisonnement.** Démonstration directe : on calcule les indices, puis on revient aux effets et aux critères qui justifient chaque note.

**Étape 1.** On applique $C = G \times O \times D$. Programme : $C = 3 \times 3 \times 3 = 27$. Bavure : $C = 2 \times 2 \times 1 = 4$.

**Étape 2.** Le trou hors position peut bloquer l'assemblage, et le défaut peut échapper aux contrôles. La bavure est repérée avant expédition dans ce scénario.

**Étape 3.** Ajouter les historiques, mesures, résultats de contrôle ou une hypothèse validée par l'équipe. Les notes seules ne donnent pas la base factuelle.

**Conclusion.** Le premier scénario mérite un plan d'action prioritaire ; le classement reste lié aux faits et aux règles internes.
:::

## Exercice 4 — Distinguer prévention, détection et confinement

L'équipe veut empêcher le chargement du mauvais programme. Elle propose trois actions :

- (a) associer l'ordre de fabrication au fichier approuvé ;
- (b) mesurer le premier article après chaque changement ;
- (c) bloquer le lot depuis la dernière mesure conforme si une pièce échoue.

Classez chaque action et indiquez la preuve à collecter.

::: demonstration
**Données.** Trois actions sont proposées pour la même cause.

**On cherche.** Leur fonction et leur vérification.

**Raisonnement.** Démonstration directe : on classe les actions selon le moment où elles limitent le défaut.

On place chaque action sur la chronologie du défaut, avec le tableau « Prévenir, détecter et contenir ».

:::: calcul Classement des trois actions selon leur moment
- [3] Action (a) : elle agit avant que la cause ne produise le mode, puisque le fichier est choisi par l'ordre de fabrication.
- [4] Le moment « avant l'apparition » correspond à la ligne « Prévenir » du tableau : (a) est une prévention.
- [3] Action (b) : elle agit après l'apparition d'un réglage faux, mais avant le transfert du lot.
- [4] Le moment « avant transfert » correspond à la ligne « Détecter » : (b) est une détection.
- [3] Action (c) : elle agit après la découverte d'une pièce hors tolérance.
- [4] Le moment « après découverte » correspond à la ligne « Contenir » : (c) est un confinement.
- [1] Résultat : (a) prévention, (b) détection, (c) confinement.

::::

**Étape 1.** L'association automatique du fichier prévient la sélection incorrecte. Preuve : test de correspondance référence-version.

**Étape 2.** La mesure du premier article détecte un réglage incorrect avant le lot. Preuve : rapports de mesure après chaque changement.

**Étape 3.** Le blocage du lot contient les pièces produites après le dernier contrôle valide. Preuve : exercice de traçabilité et enregistrement de quarantaine.

**Conclusion.** Les trois fonctions sont complémentaires ; aucune n'est appelée à tort « prévention » à elle seule.
:::

## Exercice 5 — Choisir un contrôle adapté

Le diamètre d'un trou est une caractéristique définie par le plan. L'équipe hésite entre contrôle visuel, calibre et mesure tridimensionnelle. Le contrôle final est prévu sur un [échantillon](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) de 1 pièce sur 10.

1. Quelle information manque pour décider entre ces moyens ?
2. Pourquoi un contrôle par échantillon peut-il ne pas détecter une dérive entre deux prélèvements ?
3. Quelle réaction écrite doit accompagner un résultat hors tolérance ?

::: demonstration
**Données.** Le plan fixe une caractéristique, mais la tolérance, l'incertitude et l'aptitude des moyens de mesure ne sont pas indiquées.

**On cherche.** Les données nécessaires et la réaction à l'écart.

**Raisonnement.** Démonstration directe : un moyen de mesure ne convient que si sa résolution, son incertitude et sa méthode permettent de décider par rapport à la tolérance.

**Étape 1.** Consulter la tolérance du plan, le référentiel de mesure, l'incertitude, la répétabilité et la compétence de l'opérateur.

**Étape 2.** Une dérive peut commencer juste après un contrôle et produire plusieurs pièces avant le prochain prélèvement.

**Étape 3.** Définir l'arrêt ou la mise en quarantaine, l'identification des pièces depuis le dernier résultat conforme, la notification qualité et les conditions de reprise.

**Conclusion.** Le plan de contrôle décrit le moyen et la réaction, pas seulement la fréquence.
:::

## Exercice 6 — Vérifier l'action après un lot pilote

Avant action, la ligne « programme incorrect » vaut $G=3$, $O=3$, $D=3$. Après l'association automatique et la mesure du premier article, l'équipe propose $G=3$, $O=1$, $D=1$. Un seul lot de 8 pièces a été produit.

1. Calculez l'indice résiduel proposé.
2. La preuve d'un seul lot suffit-elle à déclarer l'action durable ?
3. Proposez un plan de surveillance.

::: demonstration
**Données.** La gravité reste à 3 ; les autres notes proposées diminuent. Le lot pilote contient 8 pièces.

**On cherche.** Le calcul et le complément de preuve.

**Raisonnement.** Démonstration directe : le produit se calcule selon l'échelle, mais l'acceptation d'une action demande une preuve d'efficacité représentative.

**Étape 1.** $C' = G \times O' \times D' = 3 \times 1 \times 1 = 3$.

**Étape 2.** Un seul lot ne couvre pas nécessairement les changements de série, les opérateurs, les arrêts-reprises ou les mises à jour de programme.

**Étape 3.** Surveiller les premières pièces de plusieurs séries, vérifier le verrouillage de version, enregistrer les résultats et réexaminer l'action après une période convenue.

**Conclusion.** L'indice 3 est provisoire jusqu'à l'observation d'un nombre de situations représentatif selon la règle de l'entreprise.
:::

## Exercice 7 — Arbitrer un plan d'action sous budget

Trois actions sont chiffrées : verrouillage du programme, 6 k€ ; contrôle automatique en cours d'usinage, 18 k€ ; nouveau gabarit de positionnement, 11 k€. Le budget disponible est de 20 k€. Le verrouillage et le gabarit peuvent être combinés. L'analyse indique que le contrôle automatique seul ne traite pas la cause du mauvais repère.

1. Proposez une combinaison sous budget.
2. Comparez-la au contrôle automatique seul.
3. Quelle décision et quelle réserve devez-vous enregistrer ?

::: demonstration
**Données.** Les coûts sont 6, 18 et 11 k€. La combinaison verrouillage-gabarit coûte $6+11$ k€.

**On cherche.** Une action combinée, son coût et sa limite.

**Raisonnement.** Raisonnement par disjonction de cas : on compare les coûts et les mécanismes ciblés, sans assimiler le prix à une mesure du risque.

**Étape 1.** Verrouillage plus gabarit : $6+11=17$ k€, donc sous le budget de 20 k€.

**Étape 2.** Le contrôle automatique coûte 18 k€, mais l'analyse dit qu'il ne supprime pas la cause. Il peut détecter une dérive et rester utile comme barrière complémentaire.

**Étape 3.** Le groupe documente le choix, le responsable, le calendrier, le test d'efficacité et le risque résiduel. Il ne ferme pas la ligne avant preuve.

**Conclusion.** La combinaison à 17 k€ traite directement sélection et positionnement. Le contrôle automatique est réévalué en complément selon le risque résiduel et les exigences internes.
:::

# Ce qu'il faut retenir

- L'AMDEC procédé étudie les opérations qui fabriquent le produit, pas la seule pièce ni la seule machine.
- Chaque ligne relie une opération, une fonction, un mode, une cause, un effet, une prévention et une détection.
- Les cotations sont définies à l'avance, justifiées par des faits et accompagnées de leurs limites.
- Prévention, détection et confinement répondent à des moments différents de la défaillance.
- Une action a un responsable, une échéance, une preuve de réalisation et un critère d'efficacité.
- L'indice résiduel est recalculé après vérification ; il ne signifie pas que le risque disparaît.
- L'AMDEC procédé utilisateur ne remplace pas la procédure de conformité du fabricant d'un moyen neuf.

# Récapitulatif / antisèche

| Question | Réponse courte |
|---|---|
| Quel est l'objet ? | Les opérations d'une gamme de fabrication |
| Quelle unité d'analyse ? | Un mode de défaillance d'une opération |
| Comment décrire la ligne ? | Fonction, mode, effet, cause, prévention, détection |
| À quoi sert $C=G\times O\times D$ ? | À hiérarchiser selon une échelle locale, pas à mesurer un risque absolu |
| Qu'est-ce qu'une action complète ? | Résultat, responsable, date, preuve et vérification d'efficacité |
| Quand baisser la note résiduelle ? | Après mise en place et preuve de fonctionnement |
| Quel lien avec la conformité CE ? | Transmettre les informations utiles ; ne pas prétendre que l'AMDEC vaut procédure de conformité |

# Ressources et liens

- [NF EN IEC 60812 — analyse des modes de défaillance et de leurs effets (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106)
- [Règlement (UE) 2023/1230 — texte officiel EUR-Lex](https://eur-lex.europa.eu/eli/reg/2023/1230/en)
- [AMDEC processus : méthode et exemple](https://qualitexpert-dz.com/amdec/methode-amdec-processus/)
- [AMDEC et applications industrielles](https://www.info-industrielle.fr/aeronautique/amdec-applications/)
- [AMDEC : exercices corrigés, source d'inspiration uniquement](https://lecoursgratuit.com/exercices-corriges-amdec-analyse-des-modes-de-defaillance-de-leurs-effets-et-de-leur-criticite/)
- [AMDEC du moyen neuf, du chantier et de la réception — suite du fil rouge](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)
- [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)
