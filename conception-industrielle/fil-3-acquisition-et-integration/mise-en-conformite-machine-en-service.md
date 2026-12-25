---
id: Timmy-IND-ACQ-MCON-001
titre: Mettre en conformité une machine en service
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, securite-machine, mise-en-conformite, audit, plan-action, protection-provisoire]
metiers: [Acquisition de moyens industriels, Maintenance, Méthodes, Automatisme, Chef de projet]
ordre: 11
resume: Un tour de 1988 fonctionne très bien, et c'est peut-être le plus dangereux de l'atelier. Le cours apprend à trouver le texte qui s'applique à une machine déjà en service, à relever les écarts sans les juger trop vite, puis à les classer. Il montre comment protéger les personnes dès aujourd'hui et tenir un plan d'action jusqu'à la preuve finale.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : Code du travail (articles R4322-1 et R4324-1 à R4324-23) et guide ED 6289 de l'Institut national de recherche et de sécurité (INRS) sur l'amélioration des machines en service** · **Vient de** : [Sécurité des machines et marquage CE](securite-machine-marquage-ce.md), [Préparer la maintenance d'un moyen neuf](maintenance-moyen-neuf.md) · **Sert à** : [Arrêter, céder ou éliminer un moyen](arreter-ceder-eliminer-moyen.md), [Ergonomie d'un poste de travail](ergonomie-poste-travail.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Produire » et « Intégrer » ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), maîtrise des risques, intégration et mise en service

**À la fin de ce cours, vous saurez :**

- trouver les règles d'une machine selon son âge (exercice 1) ;
- écrire un écart vérifiable et le classer (exercices 2 et 3) ;
- choisir une protection provisoire qui protège (exercice 4) ;
- comparer la mise en conformité et le remplacement (exercice 5) ;
- construire et ordonner un plan d'action (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les textes ont été vérifiés en décembre 2026. Le cours traite des machines fixes : les appareils de levage et les engins mobiles ont des règles en plus. Un audit réel se fait avec une personne compétente.

# Ce que la méthode représente

## L'escalier sans rampe

Vous habitez une vieille maison. L'escalier n'a pas de rampe. Personne n'est jamais tombé, et tout le monde a pris l'habitude de longer le mur. Un jour, un ami de passage descend dans le noir.

Une vieille machine ressemble à cet escalier. Ceux qui la connaissent évitent le danger sans y penser. L'intérimaire du lundi, lui, ne le voit pas.

**Mettre en conformité**, c'est installer la rampe. Et en attendant le menuisier, c'est allumer la lumière et tendre une corde.

![Trois temps d'une mise en conformité : l'audit trouve les écarts, la protection provisoire agit le jour même, le plan d'action pose la solution définitive et la prouve](img/mcon-temps.svg)

**Sur le schéma.**

- **Bleu, l'audit.** Il compare la machine à une règle écrite.
- **Orange, le provisoire.** Il n'attend ni devis ni budget.
- **Vert, le définitif.** Il a une date et une preuve.
- **Interprétation.** Le temps orange est celui qu'on oublie. C'est pourtant pendant ce temps que les gens travaillent.

::: facile
Une vieille machine peut être dangereuse.
On cherche les défauts.
On protège les gens tout de suite.
On répare ensuite pour de bon.
:::

## Ce que l'on compare, et à quoi

Le cours sur le [marquage CE](securite-machine-marquage-ce.md) regarde une machine **neuve** : le fabricant déclare, l'acheteur vérifie. Ici, la machine tourne depuis des années. Il n'y a plus de vendeur en face, et l'**employeur** répond de son état.

Trois mots reviennent sans cesse :

- la **règle** : le texte qui s'applique à cette machine-là ;
- le **constat** : ce que l'on voit, mesure ou essaie ;
- l'**écart** : la différence entre les deux.

« Cette machine est vieille » n'est pas un écart. « Le carter des courroies manque, la main atteint la poulie » en est un.

::: facile
La règle dit ce qui est demandé.
Le constat dit ce qu'on voit.
L'écart est la différence.
Une vieille machine peut être en règle.
:::

## Quand l'audit aide, quand il ne suffit pas

| Situation | L'audit de conformité… | Quoi faire |
|---|---|---|
| Machine ancienne, jamais revue | **aide** : il donne une liste claire | audit complet, puis plan |
| Machine récente dont on a shunté une porte | **aide**, mais la cause est ailleurs | comprendre pourquoi la porte gênait |
| Accident qui vient d'arriver | **ne suffit pas** : il faut analyser l'accident | mettre à l'arrêt, puis chercher les causes |
| Machine à remplacer dans deux mois | **aide encore** : on y travaille d'ici là | protections provisoires, ou arrêt |

::: facile
L'audit donne une liste d'écarts.
Pour savoir pourquoi, on parle avec les opérateurs.
Une machine utilisée doit être sûre.
:::

> **À retenir** : tant que quelqu'un travaille sur la machine, elle doit protéger. Le plan d'action organise les réparations. Il n'autorise pas à attendre sans protection.

# Les règles et les outils

## Règle 1 : trouver le texte par la date

Cette règle évite de réclamer un marquage CE à un tour de 1988.

La machine doit rester conforme aux règles de sa **mise en service**, notice comprise ([article R4322-1](https://code.travail.gouv.fr/code-du-travail/r4322-1)). Pour une machine fixe, l'INRS résume ainsi :

| Première mise en service, à l'état neuf | Règles techniques |
|---|---|
| avant 1993 | articles R4324-1 à R4324-23 du Code du travail |
| 1993 et 1994 | ces articles, **ou** les règles européennes si la machine est marquée CE |
| de 1995 au 19 janvier 2027 | règles européennes de l'époque, avec marquage CE |
| à partir du 20 janvier 2027 | règlement (UE) 2023/1230 |

**Attention autour du 20 janvier 2027.** Pour une machine achetée, le règlement regarde la **mise sur le marché**, donc la première fourniture. Une machine fournie en décembre 2026 et démarrée en mars 2027 reste sous la directive 2006/42/CE. La mise en service ne compte que pour une machine fabriquée pour son propre usage.

Un carter ajouté à un tour de 1988 ne lui donne pas droit au marquage CE. Il le rend conforme aux articles qui le concernent.

Une norme parue hier ne rend pas illégale une machine d'avant-hier. Elle montre en revanche ce que l'on sait faire aujourd'hui. Pour choisir une solution, on s'en inspire.

## Règle 2 : auditer le travail, pas seulement la machine

Cette règle évite l'audit fait machine arrêtée, un vendredi soir, sans l'opérateur.

On observe toutes les phases : production, réglage, nettoyage, dépannage, changement d'outil. Les protections gênent surtout pendant les quatre dernières.

L'équipe comprend au moins une personne qui utilise la machine, une qui la répare et une qui peut décider. Trois questions ouvrent bien l'entretien :

- « Montrez-moi ce qui se passe quand ça bloque. »
- « Qu'est-ce que vous démontez souvent ? »
- « Que dites-vous à un nouveau de ne jamais faire ? »

La dernière réponse est souvent la liste des écarts.

::: facile
On regarde la machine en marche.
On regarde aussi le nettoyage et les pannes.
On demande aux gens ce qu'ils font.
Ils connaissent les vrais dangers.
:::

## Règle 3 : passer les dix points

Cette règle évite un rapport de trente pages sur la peinture, muet sur l'arrêt d'urgence.

Pour une machine d'avant 1993, ces dix points suivent les articles du Code du travail. Ils servent aussi de premier tri pour les autres.

| N° | Ce qu'on vérifie | Article |
|---|---|---|
| 1 | courroies, poulies et arbres inaccessibles | [R4324-1](https://code.travail.gouv.fr/code-du-travail/r4324-1) |
| 2 | outil et pièce en mouvement protégés pendant le travail | [R4324-2](https://code.travail.gouv.fr/code-du-travail/r4324-2) |
| 3 | protecteurs solides, difficiles à ôter ou à neutraliser | [R4324-3](https://code.travail.gouv.fr/code-du-travail/r4324-3) |
| 4 | aucun démarrage sans action volontaire, même au retour du courant | [R4324-8](https://code.travail.gouv.fr/code-du-travail/r4324-8) |
| 5 | un arrêt à chaque poste, prioritaire sur la marche | [R4324-14](https://code.travail.gouv.fr/code-du-travail/r4324-14) |
| 6 | arrêt d'urgence visible et accessible | [R4324-15](https://code.travail.gouv.fr/code-du-travail/r4324-15) |
| 7 | avertissements lisibles et compris | [R4324-16](https://code.travail.gouv.fr/code-du-travail/r4324-16) |
| 8 | séparation de chaque énergie | [R4324-18](https://code.travail.gouv.fr/code-du-travail/r4324-18) |
| 9 | énergies accumulées que l'on peut évacuer | [R4324-20](https://code.travail.gouv.fr/code-du-travail/r4324-20) |
| 10 | installation électrique sûre | [R4324-21](https://code.travail.gouv.fr/code-du-travail/r4324-21) |

Le point 6 a des exceptions, par exemple si l'arrêt d'urgence n'arrête pas plus vite que l'arrêt normal. On écrit alors pourquoi il manque.

L'inspection du travail peut demander une vérification par un organisme accrédité ([article R4722-5](https://code.travail.gouv.fr/code-du-travail/r4722-5)). Rien n'empêche l'entreprise de le faire d'elle-même, pour une machine complexe.

## Règle 4 : écrire un écart que l'on peut revérifier

Cette règle évite la ligne « sécurité à revoir », que personne ne sait solder.

Une fiche d'écart tient en six cases :

1. **Où** : machine, poste, phase de travail.
2. **Constat** : un fait, une mesure ou un essai, avec photo.
3. **Texte** : l'article, ou la page de la notice.
4. **Situation dangereuse** : qui peut être blessé, en faisant quoi.
5. **Gravité et probabilité** : les deux notes de la règle 5.
6. **Preuve de fin** : l'essai qui dira que l'écart est soldé.

La sixième case s'écrit **pendant** l'audit. Si l'on ne sait pas comment vérifier la réparation, le constat est encore flou.

## Règle 5 : classer les écarts sans en effacer

Cette règle évite de commencer par les autocollants, parce qu'ils sont faciles.

On reprend la note du cours sur le marquage CE, avec des échelles de 1 à 4 :

$$R = G \times P$$

- $R$ : la note de risque, de 1 à 16 ;
- $G$ : la gravité, de 1 (bleu) à 4 (mort) ;
- $P$ : la probabilité, de 1 (très rare) à 4 (chaque jour).

**Deux garde-fous.**

- **La note donne l'ordre, pas le droit d'ignorer.** Une note de 2 reste un écart. Le texte n'a pas de seuil.
- **La gravité 4 passe devant.** Si une blessure très grave est possible et que l'accès est libre, on agit le jour même, quelle que soit la note.

**Ce que cela représente.**

- **Données.** Un mandrin de tour sans protecteur peut happer une manche : $G = 4$. L'opérateur s'en approche plusieurs fois par semaine : $P = 3$.
- **Résultat.** $R = 4 \times 3 = 12$.
- **Interprétation.** Un pictogramme effacé vaut $2 \times 2 = 4$. On le refait aussi, mais après.

## Règle 6 : protéger dès aujourd'hui

Cette règle évite l'accident « entre le devis et la livraison ».

![Quatre protections provisoires, de la plus sûre à la plus fragile : arrêter et consigner la machine, fermer l'accès avec un protecteur fixe, réduire l'usage à une tâche et à des personnes formées, puis prévenir avec une consigne](img/mcon-provisoire.svg)

**Sur le schéma.**

- **Arrêter.** Plus d'exposition. C'est le choix normal devant un danger grave.
- **Fermer.** Une tôle vissée suffit parfois, si elle ne crée pas un autre danger.
- **Réduire.** Une seule tâche, à vitesse lente, par des personnes nommées et formées.
- **Prévenir.** Une consigne accompagne les autres mesures. Seule, elle repose sur la mémoire.
- **Interprétation.** On part du haut. On ne descend d'une marche que si l'on peut écrire pourquoi.

Une protection provisoire a quatre attributs : un **responsable**, une **vérification** avant de reprendre, une **date de fin**, et un contrôle chaque semaine. Sans date, elle devient définitive.

Si des salariés travaillent sur une machine sans protecteur et que le danger est grave et imminent, l'inspection du travail peut faire arrêter l'activité ([article L4731-1](https://code.travail.gouv.fr/code-du-travail/l4731-1)). Mieux vaut prendre la décision soi-même, un jour plus tôt.

## Règle 7 : écrire un plan qui se termine

Cette règle évite le tableau de suivi où tout est « en cours » depuis deux ans.

| Colonne | Mauvais exemple | Bon exemple |
|---|---|---|
| mesure | améliorer la sécurité | protecteur de mandrin avec contact d'arrêt |
| responsable | la maintenance | un nom |
| date | dès que possible | 30 avril |
| budget | à voir | 1,8 k€, accord n° … |
| protection provisoire | attention | tour consigné |
| preuve | fait | essai : ouvrir en marche, le mandrin s'arrête |

Pour voir si le plan va assez vite, on additionne chaque note multipliée par le temps qu'elle dure :

$$X = \sum R_i\,t_i$$

- $X$ : l'exposition cumulée, en « points × semaines » ;
- $R_i$ : la note de l'écart $i$ ;
- $t_i$ : le nombre de semaines avant sa réduction.

**Ce que cela représente.**

- **Données.** Le mandrin est noté 12, et la pièce arrive dans 6 semaines.
- **Résultat.** Sans rien faire, $X = 12 \times 6 = 72$. Si une protection ramène la note à 4 le premier jour, $X = 4 \times 6 = 24$.
- **Interprétation.** Le provisoire a divisé l'exposition par 3, sans avancer la livraison d'un seul jour.

Ce nombre est un outil de classe, pour comparer deux plans. Il ne figure dans aucun texte.

## Règle 8 : modifier sans créer un nouveau danger

Cette règle évite la grille qui protège la main et cache la pièce, donc que l'on retire.

Avant d'agir, on se demande si la modification est la bonne réponse. Supprimer l'opération, changer de procédé ou remplacer la machine sont aussi des solutions.

Ensuite :

1. **Interroger d'abord le fabricant** : il possède les calculs d'origine.
2. **Écrire un cahier des charges**, avec les réglages, le nettoyage et la maintenance.
3. **Refaire l'analyse des risques** autour de ce qui change.
4. **Garder un dossier de modification** : description, schémas, risques évalués, notice complétée.
5. **Vérifier si la modification est substantielle.** Le cours [Sécurité des machines et marquage CE](securite-machine-marquage-ce.md) donne les trois conditions. Si elles sont réunies, on devient le fabricant de la machine entière. La réparation et l'entretien courants ne comptent pas.

L'INRS appelle cette démarche **CADRE** : coordonner, analyser, dialoguer, réaliser, exploiter ([guide ED 6289](https://www.inrs.fr/media.html?refINRS=ED%206289)).

## Règle 9 : prouver, former, puis surveiller

Cette règle évite la machine conforme le jour de la réception, et shuntée le mois d'après.

- **Prouver.** On rejoue l'essai écrit dans chaque fiche, avec l'opérateur, puis on signe.
- **Former.** La formation est complétée quand l'équipement change ([article R4323-3](https://code.travail.gouv.fr/code-du-travail/r4323-3)). La maintenance et les intérimaires en font partie.
- **Écrire.** Fiche de poste, notice, plan de maintenance et document unique d'évaluation des risques sont mis à jour.
- **Surveiller.** Un essai rapide des protections entre dans la ronde de l'équipe. Une protection contournée se traite comme une panne : on cherche la cause.

## Approfondissement : les vérifications fixées par la loi

Une fois la machine en règle, il faut vérifier qu'elle le **reste**. Il existe trois niveaux :

| Vérification | Par qui | Quand |
|---|---|---|
| **D'usage** | l'opérateur | à la prise de poste, après un changement de fabrication |
| **Générale périodique** | une personne qualifiée, de l'entreprise ou non | à la fréquence du texte |
| **De mise ou remise en service** | une personne qualifiée | après installation, déménagement ou grosse réparation |

La vérification générale périodique ne vise qu'une **liste** d'équipements. Voici quelques fréquences, relevées dans le guide ED 828 de l'INRS (septembre 2026) :

| Équipement | Fréquence |
|---|---|
| certaines presses, massicots, compacteurs à déchets | 3 mois |
| chariot élévateur, nacelle élévatrice | 6 mois |
| pont roulant installé à demeure, élingues | 12 mois |

Pour une machine absente de la liste, l'employeur fixe lui-même une fréquence, selon l'usage et la notice. L'INRS conseille au moins une fois par an.

Le résultat va dans le **registre de sécurité**. Une anomalie notée sans suite prouve seulement que l'on savait. On écrit donc l'action, la date et le nom, comme à la règle 7.

**Exemple.** Une presse est vérifiée le 10 janvier. Les visites suivantes tombent au plus tard les 10 avril, 10 juillet et 10 octobre. Si l'atelier est fermé du 1er au 20 avril, on vérifie **avant** la fermeture, et la date suivante avance aussi.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Écart | différence entre la règle et le constat | carter absent |
| Protecteur | obstacle matériel devant un danger | carter vissé |
| Protection provisoire | mesure prise en attendant la solution finale | machine consignée |
| Consigner | couper une énergie, verrouiller et vérifier | cadenas sur le sectionneur |
| Shunter | neutraliser une sécurité | aimant sur un contact de porte |
| $R$, $G$, $P$ | note de risque, gravité, probabilité | $12 = 4 \times 3$ |
| $X$ | exposition cumulée, en points × semaines | 72 |
| $t_i$ | semaines avant réduction de l'écart $i$ | 6 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Machine<br/>en service"] --> B["Audit :<br/>règle et constat"]
    B --> C["Protection<br/>provisoire"]
    B --> D["Garder<br/>ou remplacer ?"]
    D --> E["Plan d'action"]
    D --> F["Arrêt<br/>et sortie"]
    E --> G["Essai, preuve,<br/>formation"]
    G --> A
```

La flèche du bas remonte. Une machine conforme s'use, change de production et change d'équipe. L'audit revient donc, comme l'entretien.

Si le plan coûte trop cher, le cours [Arrêter, céder ou éliminer un moyen](arreter-ceder-eliminer-moyen.md) prend la suite. Et si les opérateurs contournent une protection parce qu'elle les fatigue, la réponse se trouve dans [Ergonomie d'un poste de travail](ergonomie-poste-travail.md).

# Exemple travaillé

AeroRive garde un tour conventionnel T-3, mis en service neuf en 1988. Il sert trois jours par semaine. Les valeurs sont inventées.

**Étape 1, trouver le texte.** La machine date d'avant 1993 et n'est pas marquée CE. Les articles R4324-1 à R4324-23 s'appliquent.

**Étape 2, auditer.** Le tourneur, une électricienne et le chef d'atelier observent une série complète, puis un nettoyage. Ils relèvent six écarts :

| N° | Constat | Article | $G$ | $P$ | $R$ |
|---|---|---|---|---|---|
| 1 | mandrin sans protecteur | R4324-2 | 4 | 3 | 12 |
| 2 | arrêt d'urgence hors de portée | R4324-15 | 3 | 3 | 9 |
| 3 | sectionneur derrière une armoire | R4324-18 | 4 | 2 | 8 |
| 4 | redémarrage seul au retour du courant | R4324-8 | 4 | 2 | 8 |
| 5 | carter de courroies absent | R4324-1 | 3 | 2 | 6 |
| 6 | pictogrammes effacés | R4324-16 | 2 | 2 | 4 |

**Étape 3, protéger le jour même.** Une manche peut être happée, et l'accès est libre. Le tour est consigné. Les pièces urgentes passent sur un autre tour.

**Étape 4, planifier.** L'équipe obtient ces délais :

| Écart | Mesure | Coût | Fin |
|---|---|---|---|
| 5 | carter vissé | 0,3 k€ | semaine 1 |
| 6 | pictogrammes neufs | 0,1 k€ | semaine 1 |
| 2 | arrêt d'urgence au poste | 0,9 k€ | semaine 2 |
| 3 | sectionneur cadenassable, accessible | 0,5 k€ | semaine 2 |
| 4 | relais qui empêche le redémarrage | 0,6 k€ | semaine 2 |
| 1 | protecteur de mandrin avec contact | 1,8 k€ | semaine 6 |

Le total est de 4,2 k€. Un tour neuf équivalent coûterait 38 k€ : on garde la machine.

**Étape 5, reprendre avec prudence.** En fin de semaine 2, cinq écarts sont soldés. Un écran fixe provisoire est monté devant le mandrin, essayé, puis accepté pour une seule famille de pièces. La note de l'écart 1 passe à $4 \times 1 = 4$. Le tour reprend.

**Étape 6, prouver.** En semaine 6, on ouvre le protecteur définitif pendant la rotation : le mandrin s'arrête, et ne repart pas à la fermeture. Le tourneur signe l'essai avec l'équipe. La fiche de poste et le document unique sont mis à jour.

**Ce que cela représente.**

- **Données.** Six écarts, six dates, deux semaines d'arrêt, quatre semaines avec un écran provisoire.
- **Résultat.** Sans protection, $X = 132$ points × semaines. Avec l'arrêt puis l'écran, $X = 4 \times 4 = 16$.
- **Interprétation.** Les travaux sont les mêmes dans les deux cas. Seule la protection en attendant change le résultat.

![Exposition restante du tour semaine après semaine : sans protection, elle descend de 47 à 37, puis à 12 jusqu'à la semaine 6 ; avec l'arrêt puis l'écran, elle vaut 0 pendant deux semaines, puis 4](img/mcon-exposition.svg)

**Sur le graphe.**

- **Rouge.** Les écarts disparaissent un par un, mais le plus grave attend six semaines.
- **Vert.** La machine arrêtée n'expose personne. L'écran prend ensuite le relais.
- **Interprétation.** L'aire sous chaque courbe est l'exposition cumulée $X$.

Ce programme calcule les deux expositions :

```python run
# écart : (note, semaine de fin)
GAPS = {
    "mandrin": (12, 6),
    "arrêt d'urgence": (9, 2),
    "sectionneur": (8, 2),
    "redémarrage": (8, 2),
    "courroies": (6, 1),
    "pictogrammes": (4, 1),
}
STOP_WEEKS = 2  # tour consigné
SCREEN_SCORE = 4  # mandrin derrière l'écran provisoire


def exposure(gaps):
    return sum(score * weeks for score, weeks in gaps.values())


without = exposure(GAPS)
last_week = max(weeks for _, weeks in GAPS.values())
protected = SCREEN_SCORE * (last_week - STOP_WEEKS)
print(f"Note totale au départ : {sum(s for s, _ in GAPS.values())}")
print(f"Sans protection : {without} points x semaines")
print(f"Avec arrêt puis écran : {protected} points x semaines")
print(f"Rapport : {without / protected:.1f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : croire que l'ancienneté protège.
>
> **Copie fautive.** « Elle tourne depuis 1988 sans accident, donc elle est sûre. »
>
> **Diagnostic.** L'absence d'accident parle du passé et des habitués. Elle ne dit rien du prochain intérimaire.
>
> **Correction.** On compare la machine aux articles qui s'appliquent, point par point.

> **Piège n°2** : exiger une déclaration CE pour une machine d'avant 1993.
>
> **Copie fautive.** « Écart majeur : absence de marquage CE sur le tour de 1988. »
>
> **Diagnostic.** Ces règles n'existaient pas à sa mise en service. Le vrai texte est ailleurs.
>
> **Correction.** On cite les articles R4324-1 à R4324-23, puis on relève les vrais écarts.

> **Piège n°3** : prendre une consigne pour une protection.
>
> **Copie fautive.** « Mesure provisoire : rappeler aux opérateurs de faire attention. »
>
> **Diagnostic.** Ils font déjà attention. Le danger reste à portée de main.
>
> **Correction.** On arrête, on ferme l'accès ou l'on réduit l'usage. La consigne vient en complément.

> **Piège n°4** : laisser le provisoire vieillir.
>
> **Copie fautive.** « Écran provisoire posé en 2024. En cours. »
>
> **Diagnostic.** Personne ne possède la suite, et l'écran n'a pas été conçu pour durer.
>
> **Correction.** Date de fin, responsable, contrôle chaque semaine. À la date, on arrête la machine ou l'on pose le définitif.

> **Piège n°5** : solder un écart parce que la pièce est posée.
>
> **Copie fautive.** « Contact de porte installé. Écart clos. »
>
> **Diagnostic.** On n'a pas ouvert la porte en marche. Le contact est peut-être mal raccordé.
>
> **Correction.** On rejoue l'essai écrit dans la fiche, et l'on note le résultat.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel texte pour quelle machine ?

**Difficulté : 1/5**

Toutes ces machines sont fixes. Donner les règles techniques de chacune.

- **a.** Une perceuse à colonne de 1979.
- **b.** Une fraiseuse marquée CE, mise en service en 2012.
- **c.** Une plieuse mise en service en 1994.
- **d.** Une cellule neuve fournie en mars 2027.
- **e.** La perceuse **a**, sur laquelle on vient de poser un carter neuf.

**Solution**

| Machine | Règles |
|---|---|
| a | articles R4324-1 à R4324-23 |
| b | règles européennes de 2012, donc la directive 2006/42/CE |
| c | les deux sont possibles : on cherche le marquage CE et les papiers |
| d | règlement (UE) 2023/1230, car elle est fournie après le 20 janvier 2027 |
| e | toujours les articles R4324-1 à R4324-23 |

**À retenir.** On cherche la date de première mise en service à l'état neuf, pas celle de l'arrivée dans votre atelier.

## Exercice 2 — Constat ou opinion ?

**Difficulté : 2/5**

Un audit contient ces lignes :

1. « Presse en mauvais état général. »
2. « Le bouton d'arrêt d'urgence est masqué par une palette. »
3. « Le convoyeur est dangereux. »
4. « Machine arrêtée, le manomètre indique encore 6 bar après coupure de l'air. »
5. « Les opérateurs ne font pas attention. »

Dire lesquelles sont des constats, puis réécrire les trois autres.

**Solution**

Les lignes **2** et **4** sont des constats : on peut les vérifier demain matin. La 4 touche aux énergies accumulées, article R4324-20.

Les réécritures demandent de retourner voir. Par exemple :

- **Ligne 1.** « Deux vis sur quatre manquent au carter gauche, qui bouge à la main. »
- **Ligne 3.** « Entre la bande et le rouleau de renvoi, une main passe, convoyeur en marche. »
- **Ligne 5.** « Trois fois en une heure, l'opérateur passe la main sous l'écran pour retirer un copeau. »

La dernière réécriture change la solution. On ne cherche plus à punir : on cherche comment évacuer les copeaux.

## Exercice 3 — Classer sans oublier

**Difficulté : 3/5**

Une scie circulaire d'atelier présente quatre écarts :

| Écart | $G$ | $P$ |
|---|---|---|
| A : capot de lame absent | 4 | 4 |
| B : bouton d'arrêt décoloré | 2 | 2 |
| C : câble dénudé derrière l'armoire, zone accessible | 4 | 1 |
| D : bruit de roulement, vibrations faibles | 1 | 4 |

1. Calculer les notes.
2. Classer les écarts avec la seule note. Que remarque-t-on ?
3. Appliquer les garde-fous de la règle 5.
4. Un collègue propose de ne pas traiter les notes inférieures à 5. Répondre.

**Solution**

1. A : 16. B : 4. C : 4. D : 4.

2. A vient en tête. B, C et D sont à égalité, alors qu'un câble dénudé peut tuer.

3. La gravité 4 passe devant. A et C se traitent le jour même : scie consignée, alimentation coupée. B et D suivent.

4. Un écart à la règle reste à corriger, quelle que soit sa note. Et le seuil de 5 effacerait ici le câble. La note sert à choisir par quoi commencer.

**À retenir.** Un produit de deux notes cache parfois la gravité. On regarde toujours les deux facteurs.

## Exercice 4 — En attendant la pièce

**Difficulté : 3/5**

Pour chaque écart, une protection provisoire est proposée. Dire si elle convient. Sinon, en proposer une autre.

- **a.** Une porte de machine s'ouvre sans arrêter le robot. Proposition : une affichette « ne pas ouvrir ».
- **b.** Un carter de courroies est cassé. Proposition : une tôle vissée, vérifiée par la maintenance, jusqu'au 15 mai.
- **c.** L'arrêt d'urgence d'une presse ne répond plus. Proposition : travailler à deux, l'un surveille l'autre.
- **d.** Le protecteur d'une meuleuse est retiré, car il gêne sur les grandes pièces. Proposition : gants et lunettes.

**Solution**

- **a.** Non. L'affichette informe, le danger reste. On condamne la porte avec des vis, robot consigné pour toute entrée. À défaut, on arrête.
- **b.** Oui. L'accès est fermé, la mesure est vérifiée et datée. On note qui contrôle la tôle chaque semaine.
- **c.** Non. Le collègue n'arrêtera pas la presse. Elle est consignée jusqu'à la réparation.
- **d.** Non. Des lunettes n'arrêtent pas un disque qui éclate. On remet le protecteur, et l'on interdit les grandes pièces sur ce poste. Puis on cherche une machine adaptée.

## Exercice 5 — Mettre en conformité, ou remplacer ?

**Difficulté : 3/5**

Une plieuse demande 9 k€ de mise en conformité. Elle coûte ensuite 3 k€ d'entretien par an, et ne vaudra plus rien dans 5 ans. Une plieuse neuve coûte 38 k€, avec 1 k€ d'entretien par an. Elle se revendra 8 k€ au bout de 5 ans. On n'actualise pas.

1. Calculer le coût de chaque solution sur 5 ans.
2. Un second devis porte la mise en conformité à 22 k€. Le choix change-t-il ?
3. Pour quel coût de mise en conformité les deux solutions sont-elles égales ?
4. « Alors on ne fait rien, c'est encore moins cher. » Répondre.

**Solution**

1. Garder : $9 + 5 \times 3 = 24$ k€. Remplacer : $38 + 5 \times 1 - 8 = 35$ k€. On garde.

2. Garder coûte alors $22 + 15 = 37$ k€, contre 35 k€. L'écart est faible, mais il change de sens. La machine neuve apporte en plus sa garantie et sa précision.

3. Il faut $C + 15 = 35$, donc $C = 20$ k€.

4. Ne rien faire n'est pas une solution permise tant que la machine sert. La vraie troisième voie est l'arrêt : on compare avec la sous-traitance, puis on sort la machine.

## Exercice 6 — Un plan à réparer

**Difficulté : 4/5**

Voici un plan d'action présenté en réunion, le 1er mars :

| Écart | $R$ | Mesure | Qui | Date | Provisoire | Preuve |
|---|---|---|---|---|---|---|
| Lame accessible | 16 | capot | maintenance | dès que possible | consigne orale | — |
| Sectionneur bloqué | 8 | remplacer | Inès | 15 mars | machine débranchée pour les interventions | essai de coupure |
| Notice absente | 3 | en réécrire une | Paul | 30 avril | — | notice affichée |

1. Relever quatre défauts de la première ligne.
2. La réécrire.
3. Pourquoi la deuxième ligne est-elle correcte ?
4. Quelle question poser à Paul sur la notice ?
5. Le plan dit : « Avancement : 2 écarts sur 3 soldés, soit 67 %. » Si la lame est l'écart restant, quel meilleur indicateur proposer ?

**Solution**

1. Pas de nom, pas de date, une consigne orale en guise de protection, aucune preuve prévue. La mesure est aussi trop vague.

2. « Capot réglable avec outil pour le retirer. Karim, 22 mars, 0,6 k€. **Provisoire** : scie consignée depuis le 1er mars, débit confié à la scie B. **Preuve** : lame inaccessible au doigt d'essai, capot en place, essai signé avec l'opérateur. »

3. Elle a un nom, une date et une preuve. Son provisoire supprime le danger pendant les interventions : on débranche, et l'on garde la prise sous les yeux.

4. « L'as-tu demandée au fabricant ? » Une notice d'origine vaut mieux qu'une notice devinée. S'il a disparu, on l'écrit avec les opérateurs, et la maintenance la relit.

5. La part de la note qui reste : $16/27 \approx 59$ %. Deux lignes sur trois sont soldées, et plus de la moitié du risque est encore là.

## Exercice 7 — Par quoi commencer ? (exercice pivot : ordonnancement)

**Difficulté : 5/5**

Une seule technicienne doit corriger trois écarts, l'un après l'autre. Un écart garde sa note jusqu'à la fin de sa réparation.

| Écart | Note $R$ | Durée $d$, en semaines |
|---|---|---|
| A | 16 | 4 |
| B | 8 | 1 |
| C | 12 | 2 |

**Rappel.** Ordonnancer, c'est choisir l'ordre et les dates de tâches qui partagent une ressource. Voir le cours [Ordonnancement et méthode PERT](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md).

1. Calculer l'exposition cumulée $X$ dans l'ordre des notes : A, C, B.
2. Deux réparations se suivent, $i$ puis $j$, et commencent à la date $t$. Montrer qu'il vaut mieux faire $i$ en premier si $R_i/d_i > R_j/d_j$.
3. En déduire le meilleur ordre, et calculer son exposition.
4. Une protection provisoire ramène A à la note 4 dès le premier jour. Quelle est alors la meilleure exposition ?
5. A est un danger grave et immédiat. A-t-on le droit d'appliquer l'ordre de la question 3 sans protection ?

**Solution**

1. A finit à la semaine 4, C à la semaine 6, B à la semaine 7 :

$$X = 16 \times 4 + 12 \times 6 + 8 \times 7 = 64 + 72 + 56 = 192$$

2. Les autres tâches ne changent pas de date. On compare donc ces deux-là.

   Avec $i$ d'abord : $X_1 = R_i\,(t + d_i) + R_j\,(t + d_i + d_j)$.

   Avec $j$ d'abord : $X_2 = R_j\,(t + d_j) + R_i\,(t + d_i + d_j)$.

   La différence vaut $X_1 - X_2 = R_j\,d_i - R_i\,d_j$. Elle est négative si $R_i\,d_j > R_j\,d_i$. En divisant par $d_i\,d_j$, qui est positif, on obtient $R_i/d_i > R_j/d_j$.

3. Les rapports valent 4 pour A, 8 pour B et 6 pour C. L'ordre est B, C, A :

$$X = 8 \times 1 + 12 \times 3 + 16 \times 7 = 8 + 36 + 112 = 156$$

4. Le rapport de A devient $4/4 = 1$ : il reste dernier. $X = 8 + 36 + 4 \times 7 = 72$.

5. **Non.** Ce calcul classe des travaux, il n'autorise aucune exposition. On arrête d'abord la machine, ou l'on ferme l'accès. Ensuite, l'ordre B, C, A devient raisonnable.

![Exercice 7 : note restante selon les semaines ; l'ordre A, C, B donne une aire de 192, l'ordre B, C, A une aire de 156, et le même ordre avec une protection provisoire sur A une aire de 72](img/mcon-ex-ordre.svg)

**Sur le graphe.**

- **Rouge.** On attaque la plus grosse note, et tout le reste attend 4 semaines.
- **Bleu.** Les réparations rapides et utiles passent devant.
- **Vert.** Même ordre, avec une protection sur A dès le départ.
- **Interprétation.** Changer l'ordre fait gagner 36 points × semaines. Protéger tout de suite en fait gagner 84 de plus.

**À retenir.** On protège d'abord, on ordonne ensuite. Pour l'ordre, on divise la note par la durée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Sami affirme : « Le tour de 1988 n'a pas de marquage CE, il est donc hors la loi. » Vrai ou faux ? Justifiez.
2. De quoi est fait un écart ?
3. Un écart noté 9 dure 4 semaines. Quelle est son exposition cumulée ?
4. Citez deux protections provisoires qui valent mieux qu'une consigne.
5. Cette question vient du cours sur le marquage CE. Dans quel ordre réduit-on un risque ?

**Solution**

1. **Faux.** Il relève des articles R4324-1 à R4324-23, et peut y être conforme. À revoir : [Règle 1](#regle-1-trouver-le-texte-par-la-date).
2. **D'une règle et d'un constat qui ne concordent pas.** À revoir : [Ce que l'on compare, et à quoi](#ce-que-l-on-compare-et-a-quoi).
3. **36 points × semaines** : $9 \times 4$. À revoir : [Règle 7](#regle-7-ecrire-un-plan-qui-se-termine).
4. **Arrêter et consigner, ou fermer l'accès.** Réduire l'usage compte aussi. À revoir : [Règle 6](#regle-6-proteger-des-aujourd-hui).
5. **Supprimer, protéger, informer.** À revoir : [Sécurité des machines et marquage CE](securite-machine-marquage-ce.md).

## L'essentiel

- L'employeur répond de l'état d'une machine en service.
- La date de première mise en service donne le texte. En 2027, pour une machine achetée, c'est la date de fourniture.
- Un écart s'écrit avec un constat, un article et l'essai qui le soldera.
- La note donne l'ordre. Elle n'efface aucun écart :
  - $\boldsymbol{R = G \times P}$
- Danger grave et accès libre : on arrête le jour même.
- Une protection provisoire a un responsable, un contrôle et une date de fin.
- Pour comparer deux plans :
  - $\boldsymbol{X = \sum R_i\,t_i}$
- Un écart est soldé quand l'essai est réussi, pas quand la pièce est posée.
- Image mentale : l'escalier sans rampe. On allume la lumière ce soir, on pose la rampe samedi.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir le texte | avant 1993, 1993-1994, depuis 1995, depuis le 20 janvier 2027 | Règle 1 |
| Préparer l'audit | toutes les phases, avec opérateur et maintenance | Règle 2 |
| Contrôler la machine | dix points, dix articles | Règle 3 |
| Rédiger un écart | où, constat, texte, situation, notes, preuve | Règle 4 |
| Classer | gravité × probabilité, gravité 4 devant | Règle 5 |
| Protéger en attendant | arrêter, fermer, réduire, prévenir | Règle 6 |
| Suivre un plan | nom, date, budget, provisoire, preuve ; note × durée | Règle 7 |
| Modifier | fabricant, cahier des charges, risques, dossier | Règle 8 |
| Clore | essai rejoué, formation, documents, ronde | Règle 9 |

# Ressources et liens

## Sources du cours

- [Amélioration des machines en service, guide ED 6289 (INRS)](https://www.inrs.fr/media.html?refINRS=ED%206289) : démarche CADRE, dossier de modification, tableau des règles par date.
- [Les machines d'occasion, fiche ED 113 (INRS)](https://www.inrs.fr/media.html?refINRS=ED%20113) : règles par date, à jour du règlement de 2027.
- [Maintien en état de conformité, article R4322-1 du Code du travail](https://code.travail.gouv.fr/code-du-travail/r4322-1) : règles de la mise en service, notice comprise.
- [Équipements sûrs, même modifiés, article L4321-1 du Code du travail](https://code.travail.gouv.fr/code-du-travail/l4321-1) : obligation générale de l'employeur.
- [Caractéristiques des protecteurs, article R4324-3 du Code du travail](https://code.travail.gouv.fr/code-du-travail/r4324-3) : solides, difficiles à neutraliser, placés à la bonne distance.
- [Arrêt temporaire d'activité, article L4731-1 du Code du travail](https://code.travail.gouv.fr/code-du-travail/l4731-1) : danger grave et imminent.
- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : machines fournies à partir du 20 janvier 2027 (articles 3, 18 et 52).
- [Principales vérifications périodiques, ED 828 (INRS, septembre 2026)](https://www.inrs.fr/media.html?refINRS=ED%20828) : fréquences par équipement.
- [Vérifications initiales et périodiques des machines (INRS)](https://www.inrs.fr/accueil/risques/utilisation-machines/verifications-initiales-periodiques.html) : les trois niveaux et le registre.

## Vidéos et liens

- [Vidéos : mise en conformité d'une machine ancienne (YouTube)](https://www.youtube.com/results?search_query=mise+en+conformit%C3%A9+machine+ancienne+s%C3%A9curit%C3%A9)
- [Vidéos : sécurité au tour et protecteur de mandrin (YouTube)](https://www.youtube.com/results?search_query=protecteur+de+mandrin+tour+conventionnel+s%C3%A9curit%C3%A9)
- [AMDEC du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md) : l'analyse des modes de défaillance, de leurs effets et de leur criticité, pour les pannes.
