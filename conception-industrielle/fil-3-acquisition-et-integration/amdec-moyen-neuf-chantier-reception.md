---
id: Timmy-IND-ACQ-AMOY-001
titre: AMDEC du moyen neuf, chantier et réception
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, amdec, moyen-industriel, machine-neuve, chantier, reception, reglement-machines]
ordre: 3
resume: Une machine neuve peut être parfaite et son arrivée ratée. L'AMDEC du moyen cherche ce qui peut mal se passer dans la machine, puis pendant la livraison, le levage, les raccordements et les essais. Le cours suit la cellule AeroRive jusqu'à la production, et sépare la réception par le client de la conformité due par le fabricant.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN IEC 60812, reprise d'une norme de la Commission électrotechnique internationale (IEC), analyse des modes de défaillance et de leurs effets (AMDE) et de leur criticité (AMDEC) ; règlement (UE) 2023/1230 pour les machines neuves concernées à partir du 20 janvier 2027** · **Vient de** : [Consulter les fournisseurs avec des exigences vérifiables](exigences-consultation-fournisseurs.md), [Le cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md), [Des fonctions techniques à l'AMDEC](../fil-2-analyse-technique/vers-amdec.md), [AMDEC procédé de fabrication](../fil-2-analyse-technique/amdec-processus-fabrication.md) · **Sert à** : [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md), [Waterfall et chemin critique](../../management-de-projet/fil-1-predictif/waterfall-chemin-critique.md), [Risques](../../management-de-projet/fil-4-pilotage/risques.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Développer », « Produire » et « Intégrer » ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), analyse des systèmes industriels, maîtrise des risques, intégration et mise en service

**À la fin de ce cours, vous saurez :**

- distinguer une machine livrée, installée, reçue et autorisée à produire (exercice 1) ;
- écrire une ligne d'analyse pour une machine ou pour son chantier (exercice 2) ;
- donner ou refuser un feu vert, et trier les réserves (exercices 3 et 4) ;
- trouver où gagner un jour dans un arrêt de production (exercice 5) ;
- lire le résultat d'un essai et vérifier un levage (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Acheter une machine, c'est préparer son arrivée

Le camion est là. La cellule de palettisation sort de sa caisse, et le responsable travaux demande : « Le sol tient combien ? » Personne ne sait. La machine est parfaite, et le chantier s'arrête.

L'**AMDEC moyen** cherche ces situations avant qu'elles n'arrivent. AMDEC veut dire « analyse des modes de défaillance, de leurs effets et de leur criticité ». Le **moyen**, ici, est la machine neuve, avec tout ce qui la relie à l'usine.

On regarde deux choses :

- **la machine en service** : que se passe-t-il chez nous si une fonction manque, se dégrade ou se déclenche au mauvais moment ?
- **son arrivée** : que peut-on rater en la livrant, en la levant, en la raccordant ou en l'essayant ?

::: facile
Une bonne machine peut arriver dans un atelier mal préparé.
On cherche ce qui peut rater dans la machine.
On cherche aussi ce qui peut rater pendant l'installation.
On le fait avant l'arrivée du camion.
:::

## Cinq états, cinq décisions

On dit souvent « la machine est là, donc c'est bon ». Or être là est le premier état, pas le dernier.

![Cinq états successifs d'une machine neuve : livrée, installée, reçue, autorisée à produire, chantier clos ; sous chaque état, la question à laquelle il répond ; un dossier de conformité du fabricant, à part, doit être présent avant toute mise en service](img/moyen-etats.svg)

**Sur le schéma.**

- **Cases bleues.** Les états se suivent. Chacun demande sa propre preuve.
- **Case violette.** Le dossier de conformité vient du fabricant. Il ne sort d'aucun essai du client.
- **Interprétation.** Passer une case ne donne pas la suivante. Une machine reçue peut encore attendre ses opérateurs formés.

::: facile
Une machine livrée n'est pas encore prête.
Il y a 5 états à passer.
Chaque état demande une preuve.
Une personne désignée décide à chaque fois.
:::

## La conformité, une affaire à part

Pour une machine neuve mise sur le marché à partir du **20 janvier 2027**, le texte européen est le [règlement (UE) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj). Il demande au fabricant d'évaluer les risques, de constituer un dossier technique, de signer une déclaration de conformité et d'apposer le marquage CE.

Trois confusions coûtent cher :

- une réception réussie ne rend pas la machine conforme ;
- une AMDEC ne remplace pas l'évaluation des risques du fabricant ;
- celui qui modifie fortement une machine peut **devenir** son fabricant, avec les mêmes obligations.

En cas de doute sur ce dernier point, on demande à une personne compétente avant de modifier, pas après.

::: facile
Le **fabricant** prouve que sa machine respecte la loi.
Le **client** vérifie qu'elle fait ce qu'il a commandé.
Ce sont 2 vérifications différentes.
Il faut les deux.
:::

## Quand cette analyse aide, quand elle gêne

| Situation | L'AMDEC moyen… | Quoi faire |
|---|---|---|
| La date de livraison n'est pas encore signée | **aide** : on peut encore préparer le sol et le réseau | la mener dès le choix de l'offre |
| Plusieurs entreprises travaillent en même temps | **aide** : chaque raccordement trouve un responsable | inviter les travaux, la sécurité et le fournisseur |
| Le problème vient du dessin de la machine | **gêne** : le client ne peut pas le corriger | renvoyer à l'[AMDEC produit](../fil-2-analyse-technique/vers-amdec.md) du fournisseur |
| On veut s'en servir comme plan de sécurité du chantier | **gêne** : ce plan a ses propres règles | le faire à part, avec le service sécurité |

::: facile
On commence dès que l'on a choisi la machine.
On n'attend pas la livraison.
La sécurité du chantier a son propre plan.
:::

# Les règles et les outils

## Règle 1 : séparer la machine et son chantier

Cette règle évite une grille de deux cents lignes où personne ne retrouve les siennes. On tient deux listes, avec les mêmes colonnes.

| | Liste « machine » | Liste « chantier » |
|---|---|---|
| On part de | chaque fonction de la machine | chaque étape de l'installation |
| Exemple de mode | la mauvaise recette se charge | le sol ne supporte pas la charge |
| Effet | palette à refaire | levage annulé, camion à renvoyer |
| Qui agit | maintenance, production, fournisseur | travaux, sécurité, réseau, fournisseur |
| Quand la ferme-t-on ? | après un essai de panne | avant l'étape qui en dépend |

Une ligne se lit toujours de la même façon : cette cause produit ce mode, qui a cet effet, et l'on sait qui agit avant quelle date.

## Règle 2 : donner trois notes, comme dans les cours précédents

Cette règle évite que chaque service ait sa propre grille. On garde celle du projet : gravité $G$, fréquence $F$ et non-détection $D$, de 1 à 4.

| Note | Gravité sur le chantier | Fréquence | Non-détection |
|---|---|---|---|
| 1 | quelques minutes perdues | jamais vu | bloqué automatiquement |
| 2 | une demi-journée perdue | vu une fois | vérifié et noté avant l'étape |
| 3 | un jalon déplacé, une réparation | vu plusieurs fois, ou on ne sait pas | vérifié par hasard, ou trop tard |
| 4 | une personne en danger | presque à chaque chantier | rien avant l'accident |

$$C = G \times F \times D$$

On agit si $C \geq 12$, ou si $G = 4$. Quand on ne sait pas, on note 3 en fréquence. L'ignorance n'est pas une bonne nouvelle.

**Ce que cela représente.**

- **Données.** Sol trop faible : jalon déplacé ($G = 3$), vu une fois ($F = 2$), découvert le jour du levage ($D = 3$).
- **Résultat.** $C = 3 \times 2 \times 3 = 18$, au-dessus de 12.
- **Interprétation.** On demande la vérification du sol maintenant, pas la semaine de la livraison.

## Règle 3 : préparer chaque raccordement comme un petit contrat

Cette règle évite la phrase « on croyait que c'était vous ». Un raccordement, ou **interface**, est un endroit où deux responsabilités se touchent. Pour chacun, on écrit qui fournit, qui vérifie et avec quelle preuve.

| Raccordement | Qui fournit | Qui vérifie | Preuve |
|---|---|---|---|
| Sol et ancrages | travaux AeroRive | bureau d'études structure | note de calcul signée |
| Passage et levage | entreprise de levage | service sécurité | plan de levage |
| Électricité, 400 V | maintenance AeroRive | Mécapont | mesure au coffret |
| Air comprimé, 6 bar | maintenance AeroRive | Mécapont | débit mesuré au point de branchement |
| Réseau informatique | service informatique | Mécapont | échange d'un message d'essai |

Le premier se calcule vite. Un appui de surface $S$ qui pousse avec une force $N$ exerce sur le sol une pression :

$$p = \frac{N}{S}$$

**Ce que cela représente.**

- **Données.** Le fabricant annonce $N = 12$ kN sous une platine carrée de 0,20 m de côté.
- **Résultat.** $p = \dfrac{12\,000}{0{,}20^2} = 300\,000$ Pa, soit 300 kPa.
- **Interprétation.** Si la dalle accepte 250 kPa, cette platine est trop petite. Avec 0,25 m de côté, on tombe à 192 kPa.

**Attention.** Ce calcul sert à savoir quoi demander. La dalle peut aussi se fissurer ou se percer. Un spécialiste des structures donne la réponse et la signe.

## Règle 4 : ouvrir une porte seulement avec ses preuves

Cette règle évite de lever une machine parce que « le camion est déjà là ». Entre deux étapes, on place une **porte** : une liste courte de preuves, et une personne qui dit oui ou non.

| Porte | On ne passe pas sans… |
|---|---|
| Faire partir la machine | essai en usine réussi, date d'arrêt confirmée |
| La lever | sol vérifié, plan de levage, zone vide, autorisations signées |
| La mettre sous tension | raccordements contrôlés, protections en place |
| L'essayer | programme enregistré, protocole accepté des deux côtés |
| La faire produire | dossier du fabricant présent, opérateurs formés, aucune réserve bloquante |

Un point ouvert ne bloque que les étapes qui **dépendent** de lui. Sans adresse réseau, on peut lever la machine. On ne peut pas essayer la traçabilité.

## Règle 5 : essayer deux fois, et essayer les pannes

Cette règle évite une démonstration où tout est choisi pour réussir.

| | Essai en usine | Essai sur site |
|---|---|---|
| Nom anglais | FAT, *factory acceptance test* | SAT, *site acceptance test* |
| Où | chez le fournisseur | chez le client |
| On y cherche | ce qui coûte moins cher à corriger avant transport | ce qui dépend du sol, de l'air, du réseau, des gens |
| Exemples | formats, recettes, arrêts d'urgence | cadence réelle, échanges avec la traçabilité |

Chaque essai s'écrit avant d'être fait : ce que l'on demande, comment on mesure, la valeur attendue, la version du programme.

On ajoute toujours des **pannes volontaires** : étiquette illisible, recette incompatible, air coupé. Une machine qui réussit vingt cartons parfaits n'a encore rien prouvé sur les jours difficiles.

## Règle 6 : fermer une réserve avec une preuve

Cette règle évite les réserves que tout le monde oublie après la fête de fin de chantier. Une **réserve** est un défaut écrit au moment de la réception. Elle porte un responsable, une date et l'essai qui permettra de la fermer.

On la classe en répondant à deux questions :

- quelqu'un peut-il être blessé, ou la machine ne tient-elle pas une exigence ? Elle est **bloquante** ;
- sinon, on peut produire, avec une solution provisoire écrite.

## Approfondissement : deux protections qui tombent ensemble (BAC+5)

La cellule compare la recette à l'étiquette lue. La traçabilité relit la même étiquette à la sortie. Sur le papier, voilà deux protections.

Mais elles utilisent le même lecteur et le même réseau. Si le lecteur se salit, les deux disparaissent en même temps. On parle de **cause commune**.

Pour la trouver, on pose une question à chaque paire de protections : que partagent-elles ? Une alimentation, un capteur, un programme, une personne ? Puis on coupe cet élément pendant l'essai, et l'on regarde ce qui reste.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Moyen | machine de production, avec ses raccordements | cellule de palettisation |
| Interface | endroit où deux responsabilités se touchent | air comprimé |
| $G$, $F$, $D$ | gravité, fréquence, non-détection, de 1 à 4 | 3, 2, 3 |
| $C = G \times F \times D$ | criticité, de 1 à 64 | 18 |
| $p = N/S$ | pression sous un appui, en pascals | 192 kPa |
| FAT, SAT | essai de réception en usine, puis sur site | 20 cartons, puis une journée |
| Réception | le client accepte la machine, avec ou sans réserves | signée par les deux parties |
| Réserve | défaut écrit, à corriger | marquage d'un câble absent |
| Coactivité | plusieurs activités au même endroit en même temps | levage et passage de chariots |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cahier des charges<br/>et offre retenue"] --> D["AMDEC moyen<br/>et chantier"]
    B["AMDEC produit<br/>de la cellule"] --> D
    C["AMDEC procédé<br/>des supports"] --> D
    D --> E["Site prêt,<br/>machine installée"]
    E --> F["Essais et réception"]
    F --> G["Production et maintenance"]
```

AeroRive a choisi l'offre B de l'intégrateur fictif **Mécapont** : un robot articulé dans une cellule fermée. Le [cahier des charges](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) donne les exigences à vérifier. L'[AMDEC produit](../fil-2-analyse-technique/vers-amdec.md) donne les pannes de la cellule. L'[AMDEC procédé](../fil-2-analyse-technique/amdec-processus-fabrication.md) donne les cartons qu'elle recevra.

Voici ce que le projet a fixé. Ces valeurs sont inventées pour le cours.

| Donnée | Valeur |
|---|---|
| Cadence demandée | 20 cartons/min, soit 30 palettes/h de 40 cartons |
| Disponibilité demandée | au moins 95 % |
| Arrêt de production accordé | 6 jours |
| Porte de l'atelier | 3,2 m de haut |
| Masse du robot à lever | 1 200 kg |

Ce cours ferme le fil de la conception. Le [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md) relie chaque exigence à son essai. Le cours sur les [contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md) explique ce que la réception déclenche : le paiement du solde et le début de la garantie.

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours est le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Acquisition et intégration sur site**. Il reçoit `Offre retenue`, `Configuration de référence publiée` et `Gamme et contrôle définis`.

Il publie, dans l'ordre, `Site déclaré prêt`, `Installation vérifiée`, `Réception contractuelle décidée`, `Production autorisée` et `Chantier clôturé`. Ce sont cinq événements, car un programme qui n'en garderait qu'un perdrait les réserves.

# Exemple travaillé

La livraison est prévue dans trois semaines. Le relevé du sol dit que la dalle est bien plane. Le chef de projet veut confirmer la date.

**Étape 1, chercher ce qui manque.** Plane ne veut pas dire solide. Le relevé donne la forme de la dalle, pas la charge qu'elle accepte.

**Étape 2, écrire la ligne.** Mode : la dalle ne supporte pas le robot. Cause : capacité jamais demandée. Effet : levage annulé, camion renvoyé, arrêt de production perdu. $C = 3 \times 2 \times 3 = 18$ : on agit.

**Étape 3, demander les deux chiffres.** Mécapont annonce 12 kN au plus par platine, robot en mouvement. Le bureau d'études accepte 250 kPa sur cette dalle.

**Étape 4, comparer.** Avec une platine de côté $a$, la pression vaut $N/a^2$. Elle doit rester sous la limite $p_{\max}$ :

$$a \geq \sqrt{\frac{N}{p_{\max}}} = \sqrt{\frac{12\,000}{250\,000}} \approx 0{,}219 \text{ m}$$

Les platines prévues font 0,20 m. Mécapont les remplace par des platines de 0,25 m.

**Étape 5, recalculer après la preuve.** Le bureau d'études signe la note avec les nouvelles platines.

**Ce que cela représente.**

- **Données.** $G' = 3$, car un sol trop faible resterait aussi gênant ; $F' = 1$ ; $D' = 1$, car la note signée est exigée à la porte « lever ».
- **Résultat.** $C' = 3 \times 1 \times 1 = 3$, sous le seuil de 12.
- **Interprétation.** La ligne se ferme, et le chef de projet peut confirmer la date. Il l'aurait fait trois semaines plus tôt en lisant « dalle plane » : c'était le piège.

Ce programme compare les platines. Remplacez la force et la limite par les vôtres :

```python run
from math import sqrt

FORCE = 12_000
LIMIT = 250_000

side = sqrt(FORCE / LIMIT)
print(f"côté minimal : {side * 100:.1f} cm".replace(".", ","))

for plate in (0.20, 0.25, 0.30):
    pressure = FORCE / plate ** 2
    verdict = "accepté" if pressure <= LIMIT else "refusé"
    print(f"{plate * 100:.0f} cm : {pressure / 1000:.0f} kPa, {verdict}")
```

# Pièges classiques

> **Piège classique** : prendre la date de livraison pour un feu vert.
>
> **Copie fautive.** « Le camion arrive mardi, donc on lève mardi. »
>
> **Diagnostic.** Le camion ne sait pas si le sol est vérifié.
>
> **Correction.** On lève quand les preuves de la porte sont là. Sinon, on déplace le camion.

> **Piège n°2** : croire qu'une réception réussie rend la machine conforme.
>
> **Copie fautive.** « L'essai sur site est signé, on peut se passer de la déclaration. »
>
> **Diagnostic.** L'essai répond au contrat. La déclaration répond à la loi.
>
> **Correction.** Sans dossier du fabricant, la machine reste à l'arrêt, même si elle tient la cadence.

> **Piège n°3** : écrire « à la charge du site ».
>
> **Copie fautive.** « Air comprimé : à la charge du site. »
>
> **Diagnostic.** Quel débit, à quel endroit, pour quand, vérifié par qui ?
>
> **Correction.** « 160 NL/min à 6 bar au coffret, mesurés par la maintenance avant l'arrêt. »

> **Piège n°4** : essayer seulement quand tout va bien.
>
> **Copie fautive.** Vingt cartons neufs, bien étiquetés : essai réussi.
>
> **Diagnostic.** Et le carton sans étiquette ? Et la mauvaise recette ?
>
> **Correction.** Pour chaque ligne grave de l'AMDEC, on provoque la panne et l'on regarde la réaction.

> **Piège n°5** : rattraper un retard sur les vérifications.
>
> **Copie fautive.** « On a perdu un jour : on saute le contrôle des raccordements. »
>
> **Diagnostic.** Le contrôle est court et protège des personnes. Le retard vient d'ailleurs.
>
> **Correction.** On sort du chemin critique ce qui peut se préparer avant l'arrêt.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Où en est la machine ?

**Difficulté : 1/5**

Pour chaque phrase, dire le dernier état atteint : livrée, installée, reçue, autorisée à produire ou chantier clos.

- **a.** La machine est dans sa caisse, dans la cour.
- **b.** Les essais sur site sont signés avec deux réserves. Les opérateurs ne sont pas formés.
- **c.** Tout est boulonné, raccordé et contrôlé. Les essais commencent demain.
- **d.** Elle produit depuis un mois. Une réserve reste ouverte.
- **e.** La dernière réserve est levée, le dossier est rangé.

**Solution**

| Phrase | État | Ce qui manque pour le suivant |
|---|---|---|
| a | livrée | la poser, la raccorder, contrôler |
| b | reçue | former les opérateurs |
| c | installée | réussir les essais |
| d | autorisée à produire | lever la réserve |
| e | chantier clos | rien |

**À retenir.** « Elle est là » ne veut pas dire « elle peut produire ».

## Exercice 2 — La mauvaise recette

**Difficulté : 2/5**

La cellule connaît deux formats de carton. L'opérateur choisit la recette sur un écran. Un matin, il garde celle de la veille : les cartons sont posés au mauvais endroit, la palette est à refaire.

1. Écrire la ligne : mode, cause, effet.
2. Proposer une prévention et une détection.
3. Pour prouver que le blocage marche, combien de couples carton et recette faut-il essayer ? Combien doivent être refusés ?
4. Même question avec cinq formats.

**Solution**

1. Mode : recette qui ne correspond pas au carton. Cause : choix à la main, que rien ne compare au carton. Effet : palette à refaire.

2. Prévention : la recette se charge avec l'ordre de fabrication. Détection : le lecteur compare l'étiquette et la recette, et bloque avant le premier carton.

3. $2 \times 2 = 4$ couples. 2 sont bons, 2 doivent être refusés.

4. $5 \times 5 = 25$ couples, dont $25 - 5 = 20$ à refuser. L'essai se prépare : on ne l'improvise plus.

## Exercice 3 — Lever mardi ?

**Difficulté : 2/5**

Nous sommes lundi soir. Le levage est prévu mardi à 8 h.

| Point | État |
|---|---|
| Chemin du camion | libre, vérifié |
| Plan de levage | accepté |
| Note de calcul du sol | attendue mercredi |
| Adresse réseau | pas encore donnée |
| Atelier voisin | des chariots passeront pendant le levage |

1. Quels points empêchent de lever ?
2. Quel point peut attendre, et jusqu'à quelle porte ?
3. Que décider ce soir ?
4. Le transporteur dit : « Un report coûte 900 €. » Que répondre ?

**Solution**

1. La note du sol et le passage des chariots. Les deux peuvent blesser quelqu'un.

2. L'adresse réseau. Elle bloquera la porte « essayer », pas le levage.

3. Reporter à jeudi. Demander la note pour mercredi midi, et faire signer à l'atelier voisin une heure sans chariots.

4. Que 900 € est le prix connu d'un jour de retard. Le prix d'un robot couché ne l'est pas.

## Exercice 4 — Trois réserves

**Difficulté : 3/5**

La cellule traite 20 cartons par minute. Après l'essai sur site, trois défauts restent :

- **R1.** Le repère d'un câble manque dans l'armoire.
- **R2.** Une alarme « étiquette illisible » arrête la cellule une fois tous les 200 cartons. L'opérateur relance en 30 s.
- **R3.** La référence des ventouses manque dans le dossier de maintenance.

La production veut démarrer demain.

1. Combien d'alarmes R2 compte-t-on par heure de marche ?
2. Quelle part du temps cela fait-il perdre ? Comparer avec la disponibilité demandée, 95 %.
3. Classer les trois réserves : bloquante ou non.
4. Que proposer à la production ?

**Solution**

1. $20 \times 60 = 1\,200$ cartons par heure, donc $1\,200/200 = 6$ alarmes.

2. Entre deux alarmes, la cellule marche 10 min, puis s'arrête 0,5 min. La disponibilité vaut $10/10{,}5 \approx 95{,}2$ %. L'exigence est tenue, mais il ne reste presque rien pour toutes les autres pannes.

3. R1 et R3 : non bloquantes, à corriger sous une semaine. R2 : **bloquante**. À la première vraie panne, on passera sous 95 %.

4. Démarrer avec R1 et R3 ouvertes. Pour R2, régler le lecteur, puis refaire passer 2 000 cartons. Sans réglage, on attendrait 10 alarmes. Une ou deux montreraient un net progrès.

**À retenir.** « Une fois sur 200 » paraît rare. À cette cadence, c'est toutes les dix minutes.

## Exercice 5 — Gagner un jour sur l'arrêt

**Difficulté : 4/5**

L'atelier accorde 6 jours d'arrêt. Voici les tâches :

| Tâche | Durée | Commence après |
|---|---|---|
| A : vider la zone | 1 jour | début |
| B : poser les ancrages | 2 jours | début |
| C : lever et poser la cellule | 1 jour | A et B |
| D : raccorder l'électricité et l'air | 2 jours | C |
| E : raccorder le réseau | 1 à 3 jours | C |
| F : vérifier l'installation | 1 jour | D et E |

1. Calculer la durée si E prend 1 jour. Quelle est la marge ?
2. Même question si E prend 3 jours.
3. Deux actions sont possibles. P1 : préparer le réseau avant l'arrêt, pour 1 200 € ; E prend alors 1 jour à coup sûr. P2 : poser les ancrages le week-end précédent, pour 2 500 € ; B sort de l'arrêt. Un jour de dépassement coûte 8 000 €. Que faire ?
4. Quelqu'un propose de supprimer F. Que répondre ?

**Rappel.** [Waterfall et chemin critique](../../management-de-projet/fil-1-predictif/waterfall-chemin-critique.md) : quand deux tâches avancent en même temps, la plus longue commande la suite.

**Solution**

1. C attend la plus longue de A et B, soit 2 jours. F attend la plus longue de D et E, soit 2 jours :

$$T = \max(A, B) + C + \max(D, E) + F = 2 + 1 + 2 + 1 = 6 \text{ jours}$$

   La marge est nulle.

2. $2 + 1 + 3 + 1 = 7$ jours : un jour de dépassement, 8 000 €.

3. On compare :

| Choix | Coût | Durée | Marge |
|---|---|---|---|
| rien | 0 € | 6 ou 7 jours | 0, ou un dépassement |
| P1 | 1 200 € | 6 jours | 0 |
| P2 | 2 500 € | 5 ou 6 jours | 1 ou 0 jour |
| P1 et P2 | 3 700 € | 5 jours | 1 jour |

   On prend **les deux**. Le total reste inférieur à la moitié du prix d'un seul jour perdu.

4. F contrôle les raccordements avant la mise sous tension. Le supprimer gagnerait un jour en exposant une personne.

![Exercice 5 : planning de l'arrêt en jours ; sans préparation et avec un réseau long, la fin tombe au jour 7, après la limite de 6 jours ; avec les deux préparations, la fin tombe au jour 5](img/moyen-ex-planning.svg)

**Sur le schéma.**

- **Barres orange.** Les tâches qui commandent la durée.
- **Barres grises.** Celles qui attendent les autres.
- **Trait rouge.** La fin de l'arrêt accordé.
- **Interprétation.** En haut, ancrages et réseau commandent la durée : ce sont eux que l'on prépare avant.

## Exercice 6 — Une journée d'essai à lire

**Difficulté : 4/5**

L'essai sur site dure 8 h. On relève trois arrêts, de 6, 4 et 9 min. La cellule a posé 9 000 cartons. Le contrat demande trois choses : une disponibilité d'au moins 95 %, 20 cartons par minute de marche, et 30 palettes par heure en moyenne. Une palette porte 40 cartons.

1. Calculer la disponibilité.
2. Calculer la cadence pendant la marche, puis le nombre de palettes par heure d'essai.
3. Quelles exigences sont tenues ?
4. Vérifier que les 30 palettes par heure sont impossibles dès que la cellule s'arrête, même à 20 cartons par minute.
5. Que faire du résultat, et que corriger dans le contrat ?

**Solution**

1. Durée totale : $8 \times 60 = 480$ min. Arrêts : 19 min. Marche : 461 min.

$$A = \frac{461}{480} \approx 96{,}0 \text{ \%}$$

2. Cadence : $9\,000/461 \approx 19{,}5$ cartons par minute. Palettes : $9\,000/40 = 225$, soit $225/8 \approx 28{,}1$ par heure.

3. La disponibilité seulement.

4. À 20 cartons par minute sans aucun arrêt, on fait $20 \times 60/40 = 30$ palettes par heure. Avec une disponibilité de 95 %, il en reste $30 \times 0{,}95 = 28{,}5$.

5. La cadence manque de 0,5 carton par minute : c'est une réserve, avec un nouvel essai. L'exigence de 30 palettes par heure « en moyenne » contredit celle des 95 %. Les deux parties écrivent : 30 palettes par heure **de marche**.

**À retenir.** Un essai vérifie aussi le contrat. Deux exigences qui se contredisent se voient souvent le jour où l'on compte.

## Exercice 7 — Lever le robot (exercice pivot : cosinus et forces)

**Difficulté : 5/5**

Le robot pèse $m = 1\,200$ kg. On le lève par deux points distants de $d = 1{,}60$ m, avec deux élingues de même longueur réunies au crochet. On note $h$ la hauteur entre le crochet et les deux points, et $\beta$ l'angle de chaque élingue avec la verticale. Chaque élingue accepte 9 810 N au plus. On prend $g = 9{,}81$ N/kg.

1. Le robot est immobile. En écrivant l'équilibre des forces verticales, montrer que la tension d'une élingue vaut :

$$T = \frac{m\,g}{2\cos\beta}$$

2. Que devient $T$ quand $\beta$ s'approche de 90° ?
3. Exprimer $\tan\beta$ avec $d$ et $h$.
4. Quel angle maximal les élingues acceptent-elles ?
5. En déduire la hauteur $h$ minimale.
6. Le palan monte son crochet à 3,00 m du sol. Les points d'accrochage sont à 1,90 m, et il faut lever de 0,10 m. Peut-on lever ?
7. À un autre endroit, une poutre limite le crochet à 2,40 m. Que proposer ?

**Rappel.** [Trigonométrie dans le triangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : le cosinus est le côté adjacent divisé par l'hypoténuse, la tangente est l'opposé divisé par l'adjacent.

**Solution**

1. Chaque élingue tire vers le haut avec la part verticale $T\cos\beta$. Les deux portent le poids : $2\,T\cos\beta = m\,g$. On divise par $2\cos\beta$.

2. $\cos\beta$ s'approche de 0, donc $T$ devient immense. Des élingues presque horizontales casseraient, quelle que soit leur taille.

3. Dans le triangle rectangle formé par le crochet, le milieu et un point : $\tan\beta = \dfrac{d/2}{h}$.

4. On veut $T \leq T_{\max}$, donc :

$$\cos\beta \geq \frac{m\,g}{2\,T_{\max}} = \frac{11\,772}{19\,620} = 0{,}6$$

   Soit $\beta \leq 53{,}1$°.

5. Si $\cos\beta = 0{,}6$, alors $\sin\beta = 0{,}8$ et $\tan\beta = 4/3$. Donc $h \geq \dfrac{0{,}80}{4/3} = 0{,}60$ m.

6. $h = 3{,}00 - 1{,}90 - 0{,}10 = 1{,}00$ m. Alors $\tan\beta = 0{,}8$, $\beta \approx 38{,}7$° et $T \approx 7\,540$ N. **Oui**, les élingues suffisent.

7. $h = 0{,}40$ m : $\beta \approx 63{,}4$° et $T \approx 13\,160$ N, bien trop. L'Institut national de recherche et de sécurité (INRS) interdit d'ailleurs tout angle supérieur à 60°. On ajoute une poutre de levage, appelée **palonnier** : les élingues du bas redeviennent verticales, et chacune porte la moitié du poids, 5 886 N.

**Décision.** On lève au premier endroit. Le plan de levage reste écrit par une personne compétente, qui compte aussi les secousses et l'état des élingues.

Ce programme donne la tension selon la hauteur libre. Remplacez la masse et la distance par les vôtres :

```python run
from math import atan2, cos, degrees

MASS = 1200
SPACING = 1.60
LIMIT = 9810

def tension(height):
    """Angle avec la verticale et tension d'une élingue."""
    angle = atan2(SPACING / 2, height)
    return degrees(angle), MASS * 9.81 / (2 * cos(angle))

for height in (1.00, 0.60, 0.40):
    angle, force = tension(height)
    verdict = "accepté" if force <= LIMIT + 1 else "refusé"
    line = f"h = {height:.2f} m : {angle:.1f}°, {force:.0f} N, {verdict}"
    print(line.replace(".", ","))
```

![Exercice 7 : à gauche, crochet haut de 1,00 m, angle 38,7 degrés, tension 7 540 N, accepté ; à droite, crochet haut de 0,40 m, angle 63,4 degrés, tension 13 160 N, refusé](img/moyen-ex-elingues.svg)

**Sur le schéma.**

- **Traits verts.** Crochet haut : les élingues tirent surtout vers le haut.
- **Traits rouges.** Crochet bas : elles tirent surtout sur les côtés, l'une contre l'autre.
- **Interprétation.** La masse est la même des deux côtés. Seul l'angle fait presque doubler la tension.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une machine a réussi son essai sur site. Est-elle pour autant conforme à la loi ? Répondez par oui ou non et justifiez.
2. Quelles trois choses écrit-on pour chaque raccordement ?
3. Un point est ouvert. Arrête-t-on tout le chantier ?
4. Un appui pousse avec 9 000 N sur 0,09 m². Quelle est la pression ?
5. Deux tâches de 2 et 5 jours avancent en même temps. Combien de temps attend la suivante ?

**Solution**

1. **Non.** L'essai répond au contrat. La conformité relève du fabricant. À revoir : [La conformité, une affaire à part](#la-conformite-une-affaire-a-part).
2. **Qui fournit, qui vérifie, avec quelle preuve.** À revoir : [Règle 3](#regle-3-preparer-chaque-raccordement-comme-un-petit-contrat).
3. **Non.** Seulement les étapes qui en dépendent. À revoir : [Règle 4](#regle-4-ouvrir-une-porte-seulement-avec-ses-preuves).
4. **100 kPa.** $9\,000/0{,}09$. À revoir : [Règle 3](#regle-3-preparer-chaque-raccordement-comme-un-petit-contrat).
5. **5 jours.** La plus longue commande. À revoir : [Exercice 5](#exercice-5-gagner-un-jour-sur-l-arret).

## L'essentiel

- Livrée, installée, reçue, autorisée, chantier clos : cinq états, cinq preuves.
- On tient deux listes, la machine et son chantier, avec les mêmes trois notes :
  - $\boldsymbol{C = G \times F \times D}$
- Chaque raccordement a un fournisseur, un vérificateur et une preuve. Pour le sol :
  - $\boldsymbol{p = \dfrac{N}{S}}$
- On essaie en usine puis sur site, et l'on provoque les pannes graves.
- La réception répond au contrat, le marquage CE à la loi.
- Image mentale : un piano à livrer au troisième étage. Le piano est parfait. On mesure quand même l'escalier, on prévient les voisins, et l'on joue quelques notes avant de signer.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Dire où en est une machine | livrée, installée, reçue, autorisée, chantier clos | Cinq états |
| Trouver les risques d'un chantier | deux listes : machine et installation | Règle 1 |
| Éviter un oubli entre deux équipes | qui fournit, qui vérifie, quelle preuve | Règle 3 |
| Vérifier un appui au sol | force ÷ surface, comparée à la limite signée | Règle 3 |
| Donner un feu vert | liste de preuves, une personne décide | Règle 4 |
| Écrire un essai | demande, mesure, valeur attendue, version, pannes volontaires | Règle 5 |
| Classer une réserve | danger ou exigence manquée : bloquante | Règle 6 |
| Gagner du temps d'arrêt | préparer avant ce qui commande la durée | Exercice 5 |
| Vérifier un levage à deux élingues | poids ÷ (2 × cosinus de l'angle avec la verticale) | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : obligations du fabricant, modification importante, date d'application.
- [NF EN IEC 60812, octobre 2018, analyse des modes de défaillance et de leurs effets (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106) : mots de la méthode.
- [Mémento de l'élingueur, ED 6178 (Institut national de recherche et de sécurité, INRS)](https://www.inrs.fr/media.html?refINRS=ED%206178) : angle des élingues avec la verticale, 60° au plus.

## Vidéos et liens

- [Vidéos : essais FAT et SAT d'une machine industrielle (YouTube)](https://www.youtube.com/results?search_query=FAT+SAT+r%C3%A9ception+machine+industrielle)
- [Stage-Gate](../../management-de-projet/fil-1-predictif/stage-gate.md) : d'autres portes, pour décider de continuer un projet.
