---
id: Timmy-IND-ATE-APRO-001
titre: AMDEC procédé : maîtriser les risques d'une fabrication
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, amdec, procédé, fabrication, qualité]
ordre: 6
resume: Une pièce bien dessinée peut sortir ratée de l'atelier. L'AMDEC procédé prend chaque opération de fabrication et cherche ce qui peut mal se passer, comment l'éviter, comment le voir et quelles pièces bloquer. Le cours suit un support d'aéronautique, du lopin au carton, puis calcule ce qu'un essai prouve et combien de pièces contrôler.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN IEC 60812, reprise d'une norme de la Commission électrotechnique internationale (IEC), analyse des modes de défaillance et de leurs effets ; Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) ; Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, fiches du répertoire national des certifications professionnelles (RNCP) 39056 puis 42534)** · **Vient de** : [Des fonctions techniques à l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC)](vers-amdec.md) · **Sert à** : [AMDEC moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md), [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Développer » et « Produire », ressources de conception, méthodes, qualité et production industrielle ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), conception de systèmes mécaniques industriels complexes

**À la fin de ce cours, vous saurez :**

- choisir la bonne analyse et décrire une gamme sans trou (exercices 1 et 2) ;
- écrire une ligne pour chaque cause (exercice 3) ;
- savoir quelles pièces bloquer après un mauvais contrôle (exercice 4) ;
- dire ce qu'un essai réussi prouve vraiment (exercice 5) ;
- choisir une action et une fréquence de contrôle (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Un bon plan, une mauvaise pièce

AeroRive usine un support en aluminium pour les rails de sièges d'avion. Le plan est juste. Un matin, vingt pièces sortent pourtant avec un trou décalé de 1 mm : l'opérateur a chargé un programme au nom presque identique.

La conception n'y est pour rien. C'est la **façon de fabriquer** qui a laissé passer l'erreur. L'**AMDEC procédé** cherche ces erreurs avant la première pièce. AMDEC veut dire « analyse des modes de défaillance, de leurs effets et de leur criticité ».

Elle prend les opérations une par une et pose trois questions : que peut-on rater ici ? Qu'est-ce que cela change pour la suite ? Comment le verrait-on ?

::: facile
Une pièce peut être bien dessinée et mal fabriquée.
On regarde chaque étape de la fabrication.
On cherche ce qui peut rater.
On cherche aussi comment le voir à temps.
:::

## La gamme, telle qu'elle est vraiment faite

La **gamme** est la liste ordonnée des opérations. Celle du bureau n'est pas toujours celle de l'atelier. On va donc voir, et l'on ajoute ce que le papier oublie : les attentes, les transports, les recopies à la main.

| N° | Opération | Ce que l'on peut perdre |
|---|---|---|
| 10 | recevoir et identifier la matière | le lien avec le certificat matière |
| 20 | débiter le lopin | la longueur |
| 30 | charger le programme et monter la pièce | la bonne version, la bonne position |
| 40 | usiner et percer quatre trous | la position des trous |
| 50 | ébavurer | une arête propre |
| 60 | laver, puis attendre dans un bac | la propreté, l'étiquette |
| 70 | contrôler et marquer | la preuve du contrôle |
| 80 | emballer en carton identifié | le lien entre la pièce et son dossier |

Les opérations 30 et 60 étaient absentes de la gamme écrite. Ce sont justement celles où l'on se trompe.

::: facile
Une **gamme** est la liste des étapes de fabrication.
On va la vérifier dans l'atelier.
On note aussi les attentes et les transports.
:::

## Chercher une condition, jamais un coupable

« L'opérateur s'est trompé » arrête la réflexion. Pourquoi pouvait-il se tromper ? « Deux programmes ont presque le même nom, et le numéro est recopié à la main » : voilà une cause sur laquelle on peut agir.

Autour de la table, il faut ceux qui font le travail et les méthodes, qui écrivent la gamme. La qualité apporte les défauts passés, la maintenance connaît les machines.

::: facile
Une personne se trompe quand le travail le permet.
On change le travail, pas la personne.
Ceux qui fabriquent participent à l'analyse.
:::

## Quand cette analyse aide, quand elle gêne

| Situation | L'AMDEC procédé… | Quoi faire |
|---|---|---|
| On lance une nouvelle pièce | **aide** : la gamme peut encore changer | la mener avant la première série |
| On change de machine, d'outil ou de programme | **aide** : on ne relit que les lignes touchées | noter la date et la raison de la relecture |
| La pièce est mal conçue | **gêne** : on surveille un défaut né ailleurs | revenir à l'[AMDEC produit](vers-amdec.md) |
| La machine tombe en panne | **gêne** : ce n'est pas la même question | passer à l'[AMDEC moyen](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md) |

Cette analyse ne remplace pas non plus l'étude de la sécurité des personnes au poste, qui se fait à part.

::: facile
On fait cette analyse avant la première série.
On la relit après chaque changement.
La sécurité des personnes s'étudie à part.
:::

# Les règles et les outils

## Règle 1 : écrire une ligne pour chaque cause

Cette règle évite une ligne « usinage défaillant », dont on ne peut rien faire. Une ligne se lit comme une phrase : cette cause produit ce défaut, qui a cet effet.

| Colonne | Question | Opération 40, perçage |
|---|---|---|
| Fonction | quel résultat attend-on ? | quatre trous à leur place, à 0,20 mm près |
| Mode | comment peut-on le rater ? | trou décalé |
| Cause | qu'est-ce qui le rend possible ? | mauvaise version du programme |
| Effet | que se passe-t-il ensuite ? | le client ne peut pas monter la pièce |
| Prévention actuelle | qu'est-ce qui évite la cause ? | l'opérateur relit le numéro |
| Détection actuelle | qu'est-ce qui voit le défaut ? | une pièce mesurée sur dix |

Le même trou décalé peut venir d'une pièce mal serrée. C'est une **autre ligne** : la cause change, donc la fréquence et l'action aussi.

## Règle 2 : donner trois notes, avec leurs raisons

Cette règle évite de classer les défauts selon la personne qui parle le plus fort. Les grilles s'écrivent avant la séance. Voici celle du cours.

| Note | Gravité $G$ (effet) | Occurrence $O$ (cause) | Non-détection $D$ |
|---|---|---|---|
| 1 | corrigé au poste | jamais vu | la machine bloque le défaut toute seule |
| 2 | petite retouche | quelques cas notés | contrôle prévu à chaque série |
| 3 | pièce au rebut ou lot bloqué | revient souvent | contrôle de quelques pièces seulement |
| 4 | danger pour une personne, ou effet chez le client après montage | presque chaque semaine | rien avant l'étape suivante |

L'**indice de criticité** est leur produit :

$$C = G \times O \times D$$

On agit si $C \geq 12$, ou si $G = 4$. C'est la règle du [cours précédent](vers-amdec.md), où l'occurrence s'appelait la fréquence $F$.

**Ce que cela représente.**

- **Données.** Trou décalé par un mauvais programme : lot bloqué ($G = 3$), cela revient souvent ($O = 3$), une pièce mesurée sur dix ($D = 3$).
- **Résultat.** $C = 3 \times 3 \times 3 = 27$, au-dessus de 12.
- **Interprétation.** On agit sur cette ligne avant une bavure notée $2 \times 2 \times 1 = 4$, que l'on voit et que l'on retire au poste.

## Règle 3 : prévenir, détecter, contenir

Cette règle évite de croire qu'un contrôle empêche le défaut. Trois réponses existent, à trois moments différents.

| Réponse | Moment | Exemple |
|---|---|---|
| **Prévenir** | avant le défaut | le programme se charge en lisant le code de l'ordre de fabrication |
| **Détecter** | après le défaut, avant de livrer | on mesure le premier trou de chaque série |
| **Contenir** | une fois le défaut trouvé | on bloque toutes les pièces faites depuis le dernier bon contrôle |

On note $k$ le numéro de la dernière pièce mesurée bonne, et $f$ celui de la dernière pièce fabriquée au moment de l'arrêt. Le nombre de pièces à bloquer vaut :

$$N = f - k$$

**Ce que cela représente.**

- **Données.** La pièce 40 est bonne. La pièce 50 est mauvaise, et l'on arrête tout de suite.
- **Résultat.** $N = 50 - 40 = 10$ pièces.
- **Interprétation.** On ignore quand la dérive a commencé. Elle a pu toucher la pièce 41 comme la pièce 49 : toutes sont suspectes.

![Suite de pièces fabriquées de 38 à 52 : contrôle bon à la pièce 40, dérive réelle à la pièce 44, contrôle mauvais à la pièce 50 ; les pièces 41 à 50 sont à bloquer](img/proc-chronologie.svg)

**Sur le schéma.**

- **Carrés verts.** Les pièces sûres, jusqu'au dernier bon contrôle.
- **Carrés orange.** Bonnes ou mauvaises, on ne sait pas. Il faut les mesurer.
- **Carrés rouges.** Les pièces vraiment mauvaises. La dérive a commencé à la pièce 44, mais personne ne l'a vue.
- **Interprétation.** On bloque l'orange **et** le rouge. Plus les contrôles sont espacés, plus la zone est longue.

## Règle 4 : écrire la consigne du poste

Cette règle évite un opérateur seul devant une mauvaise mesure, sans savoir quoi faire. L'AMDEC dit pourquoi l'on contrôle. Le **plan de contrôle** dit comment.

| Question | Réponse pour le perçage |
|---|---|
| Quoi ? | position du trou n° 1 |
| Quelle limite ? | 0,20 mm au plus |
| Avec quoi ? | machine à mesurer tridimensionnelle, vérifiée chaque année |
| Quand ? | première pièce de la série, puis une sur dix |
| Qui ? | l'opérateur mesure, le chef d'équipe décide |
| Où l'écrit-on ? | sur la fiche du lot, avec la version du programme |
| Et si c'est mauvais ? | arrêter, bloquer depuis le dernier bon contrôle, appeler la qualité |

La dernière ligne est la plus oubliée. Un contrôle sans réaction écrite ne sert qu'à constater.

Il faut aussi un instrument assez fin : si deux personnes mesurent la même pièce et trouvent 0,15 puis 0,25 mm, c'est la mesure qu'il faut corriger d'abord. Le cours sur la [maîtrise statistique des procédés](../../mathematiques/fil-4-statistiques/msp-capabilite.md) explique comment le vérifier.

## Règle 5 : savoir ce qu'un essai prouve

Cette règle évite de crier victoire après quelques bonnes pièces. On suppose que chaque pièce a la probabilité $p$ d'être mauvaise, sans lien avec les autres. La probabilité de n'en voir aucune sur $n$ pièces vaut :

$$P = (1 - p)^n$$

On cherche le taux $p$ qui resterait encore crédible, avec une chance sur vingt de nous tromper. On résout donc $(1 - p)^n = 0{,}05$. Pour $p$ petit, $\ln(1 - p) \approx -p$, d'où $-n\,p \approx \ln(0{,}05) \approx -3$ :

$$p \approx \frac{3}{n}$$

On l'appelle la **règle de trois** : zéro défaut sur $n$ pièces veut dire « moins de $3/n$ environ ».

**Ce que cela représente.**

- **Données.** Après l'action, 30 pièces pilotes sont toutes bonnes.
- **Résultat.** $p \approx 3/30 = 0{,}10$, soit 10 %.
- **Interprétation.** L'essai est encourageant, mais il n'exclut pas un défaut sur quinze. Il faudrait 300 pièces pour descendre à 1 %.

## Approfondissement : quand on hésite sur une note (BAC+5)

Pour une pièce nouvelle, l'équipe n'a pas d'historique. Écrire $O = 2$ donnerait une fausse impression de savoir. On garde alors une **plage**, et l'on calcule aux deux bouts.

Perte de l'étiquette du bac : $G = 3$, $O$ entre 1 et 3, $D$ entre 3 et 4. L'indice va de $3 \times 1 \times 3 = 9$ à $3 \times 3 \times 4 = 36$.

Le seuil de 12 tombe dans la plage : on ne sait pas s'il faut agir. La bonne action est donc de **chercher l'information** : compter les étiquettes perdues pendant deux semaines. Si toute la plage avait dépassé 12, on aurait agi sans attendre.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Gamme | liste ordonnée des opérations | 10, 20, 30… |
| Mode | façon de rater l'opération | trou décalé |
| $G$, $O$, $D$ | gravité, occurrence, non-détection, de 1 à 4 | 3, 3, 3 |
| $C = G \times O \times D$ | indice de criticité, de 1 à 64 | 27 |
| Contenir | bloquer les pièces suspectes | pièces 41 à 50 |
| $N = f - k$ | nombre de pièces à bloquer | 10 |
| Plan de contrôle | consigne de mesure et de réaction au poste | première pièce, puis une sur dix |
| $p \approx 3/n$ | taux de défaut encore possible après $n$ bonnes pièces | 10 % après 30 pièces |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["AMDEC produit<br/>la cellule"] --> C["AMDEC moyen<br/>la cellule installée"]
    B["AMDEC procédé<br/>le support usiné"] --> D["Plan de contrôle<br/>du poste"]
    B --> C
    D --> E["Cartons identifiés"]
    E --> C
```

Le [cours précédent](vers-amdec.md) étudiait la cellule de palettisation, conçue par Mécapont. Ici, on étudie ce qui se passe avant elle : la fabrication des supports qu'elle rangera sur palettes.

Les deux se rejoignent par le carton. S'il porte la mauvaise étiquette, la cellule fera une belle palette de mauvaises pièces. Le [fil 3](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md) reprend ce lien au moment d'installer la machine.

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours ouvre un autre [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) : **Méthodes, production et qualité**. Il transmet l'événement `Gamme et contrôle définis` : les formats de carton, les règles d'identification et les risques qui concernent la machine.

Une mesure reste liée à son lot, à son opération et à la version du plan de contrôle. Si le plan change, on ne réécrit pas les anciens résultats.

# Exemple travaillé

Après les vingt pièces ratées, l'équipe reprend l'opération de perçage. Elle veut savoir quoi changer, et quand elle pourra dire que c'est réglé.

**Étape 1, décrire.** Elle va au poste. L'ordre de fabrication porte le numéro du programme. L'opérateur le recopie au clavier. Deux programmes s'appellent SR-104-B et SR-104-D.

**Étape 2, écrire la ligne.** Mode : trou décalé. Cause : mauvaise version du programme. Effet : lot bloqué chez AeroRive, ou pièce impossible à monter chez le client.

**Étape 3, noter.** $G = 3$, $O = 3$ et $D = 3$, donc $C = 27$. On agit.

**Étape 4, choisir.** Elle prend une action pour chaque moment :

| Réponse | Action | Note qui change |
|---|---|---|
| prévenir | lire le code de l'ordre ; le programme se charge seul | $O$ : 3 → 1 |
| détecter | mesurer le premier trou à chaque série et à chaque changement d'outil | $D$ : 3 → 2 |
| contenir | écrire au poste quelles pièces bloquer | aucune |

**Étape 5, prouver.** Elle présente dix fois un mauvais code : la machine refuse dix fois. Puis 30 pièces sont mesurées, toutes bonnes.

**Ce que cela représente.**

- **Données.** $G' = 3$, car un trou décalé reste aussi grave ; $O' = 1$ ; $D' = 2$.
- **Résultat.** $C' = 3 \times 1 \times 2 = 6$, sous le seuil de 12.
- **Interprétation.** La ligne passe sous surveillance. Les 30 pièces ne garantissent que « moins de 10 % » : on continue de noter les mesures des dix prochaines séries.

Ce programme refait les calculs. Remplacez les notes et le nombre de pièces par les vôtres :

```python run
THRESHOLD = 12
GOOD_PIECES = 30

before = {"G": 3, "O": 3, "D": 3}
after = {"G": 3, "O": 1, "D": 2}

def criticality(marks):
    """Produit des trois notes."""
    return marks["G"] * marks["O"] * marks["D"]

for name, marks in (("avant", before), ("après", after)):
    index = criticality(marks)
    verdict = "agir" if index >= THRESHOLD else "surveiller"
    print(f"{name} : C = {index}, {verdict}")

limit = 3 / GOOD_PIECES * 100
print(f"{GOOD_PIECES} bonnes pièces : moins de {limit:.0f} % environ")
```

# Pièges classiques

> **Piège classique** : accuser quelqu'un.
>
> **Copie fautive.** « Cause : erreur de l'opérateur. Action : rappel aux consignes. »
>
> **Diagnostic.** Le prochain opérateur aura les deux mêmes noms sous les yeux.
>
> **Correction.** « Cause : numéro recopié à la main, deux noms presque identiques. » L'action devient évidente.

> **Piège n°2** : appeler un contrôle « prévention ».
>
> **Copie fautive.** « Prévention : contrôle final à 100 %. »
>
> **Diagnostic.** Le contrôle trouve des pièces déjà ratées. On les jette au lieu de les éviter.
>
> **Correction.** Colonne « détection ». La case « prévention » est vide : c'est elle qu'il faut remplir.

> **Piège n°3** : bloquer seulement la pièce mauvaise.
>
> **Copie fautive.** La pièce 50 est hors tolérance. On la met de côté, on règle, on repart.
>
> **Diagnostic.** Et la pièce 49 ? Et la 45 ?
>
> **Correction.** On bloque tout depuis le dernier bon contrôle : de 41 à 50.

> **Piège n°4** : baisser la gravité après l'action.
>
> **Copie fautive.** « Le programme se charge seul, donc $G$ passe à 1. »
>
> **Diagnostic.** Le défaut est plus rare. S'il arrive, la pièce est toujours bonne à jeter.
>
> **Correction.** $O$ baisse, $G$ reste à 3.

> **Piège n°5** : conclure « zéro défaut » après un petit essai.
>
> **Copie fautive.** « 8 pièces bonnes sur 8 : problème réglé. »
>
> **Diagnostic.** Avec 10 % de défauts, on voit 8 bonnes pièces de suite presque une fois sur deux : $0{,}9^8 \approx 0{,}43$.
>
> **Correction.** On écrit « moins de $3/8 \approx 38$ % », et l'on continue de mesurer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Produit, procédé ou moyen ?

**Difficulté : 1/5**

Dans quelle analyse ranger chaque phrase ?

- **a.** Le support casse sous le poids du passager, alors qu'il est conforme au plan.
- **b.** On oublie d'ébavurer une pièce sur cent.
- **c.** La broche de la machine grippe et arrête l'atelier deux jours.
- **d.** L'étiquette du bac se décolle au lavage.
- **e.** Le robot de palettisation est prévu avec des ventouses trop petites.

**Solution**

| Phrase | Analyse | Raison |
|---|---|---|
| a | produit | la pièce est conforme, c'est le plan qui est faux |
| b | procédé | une opération est mal faite |
| c | moyen | la machine ne marche plus |
| d | procédé | une opération fait perdre l'identification |
| e | produit | ici, le produit étudié est la cellule |

**À retenir.** On demande : qu'est-ce qui est à changer ? Le plan, la façon de faire, ou la machine.

## Exercice 2 — Les trous d'une gamme

**Difficulté : 2/5**

Une boulangerie industrielle écrit sa gamme ainsi : peser, pétrir, façonner, cuire, trancher, emballer. En visite, on voit trois choses :

- la pâte attend de 20 à 90 min dans un couloir, selon la charge du four ;
- le numéro de recette est lu sur une ardoise ;
- les pains refroidissent sur une grille, à côté de la porte du quai.

1. Ajouter les opérations oubliées à leur place.
2. Pour chacune, dire ce qui peut se perdre.

**Solution**

1. Lire la recette, peser, pétrir, façonner, **laisser lever**, cuire, **refroidir**, trancher, emballer.

2. Pertes possibles :

| Opération | Ce que l'on peut perdre |
|---|---|
| lire la recette | la bonne recette, si l'ardoise est effacée |
| laisser lever | la régularité : 90 min au lieu de 20 change le volume |
| refroidir | la propreté, la température avant tranchage |

**À retenir.** Une attente est une opération. Si personne ne l'écrit, personne ne la maîtrise.

## Exercice 3 — Deux causes, deux lignes

**Difficulté : 2/5**

Un trou est décalé. On trouve deux causes : le programme peut être le mauvais, ou la pièce peut être serrée de travers parce qu'un copeau reste sous elle.

1. Écrire les deux lignes : mode, cause, effet.
2. Pour la seconde, les notes sont $G = 3$, $O = 2$ et $D = 3$. Faut-il agir ?
3. Proposer une prévention et une détection pour le copeau.
4. Pourquoi ne pas faire une seule ligne ?

**Solution**

1. Même mode, « trou décalé ». Même effet, « lot bloqué ». Causes différentes : « mauvaise version du programme » et « copeau sous la pièce ».

2. $3 \times 2 \times 3 = 18$ : oui.

3. Prévention : un jet d'air sur les appuis avant chaque montage. Détection : un capteur d'appui qui refuse le départ si la pièce ne touche pas les trois points.

4. Le chargement automatique du programme ne fait rien contre un copeau. Avec une seule ligne, on l'aurait crue réglée.

## Exercice 4 — Quelles pièces bloquer ?

**Difficulté : 3/5**

On mesure une pièce sur dix : 10, 20, 30… La mesure prend du temps, et la machine continue pendant ce temps : quand un résultat arrive, trois pièces de plus sont faites. La pièce 40 est bonne, la pièce 50 est mauvaise.

1. Quelles pièces faut-il bloquer ? Combien ?
2. Mesurées une par une, les pièces 41 à 46 sont bonnes, et toutes les suivantes mauvaises. Combien jette-t-on ?
3. Avec une mesure toutes les vingt pièces, combien de pièces aurait-il fallu bloquer ?
4. Une pièce jetée coûte 60 €. Combien cette dérive a-t-elle coûté dans chaque cas ?

**Solution**

1. De 41 à 53 : $53 - 40 = 13$ pièces.

2. De 47 à 53 : 7 pièces.

3. La mesure suivante tombe à la pièce 60, et l'arrêt à 63 : $63 - 40 = 23$ pièces.

4. $7 \times 60 = 420$ €. Dans le second cas, les pièces 47 à 63 sont mauvaises, soit 17 pièces : 1 020 €.

**À retenir.** Contrôler moins souvent ne crée pas plus de dérives. Cela rend chacune plus chère. L'exercice 7 cherche le bon équilibre.

## Exercice 5 — Combien de pièces pour y croire ?

**Difficulté : 4/5**

Après une action, l'équipe a mesuré 30 pièces, toutes bonnes. Le client accepte au plus 1 % de pièces mauvaises.

1. Si le vrai taux était de 5 %, quelle était la chance de voir 30 bonnes pièces ?
2. L'essai permet-il de promettre 1 % au client ?
3. Exprimer, en symboles, le nombre $n$ de bonnes pièces nécessaire pour exclure un taux $p$, avec un risque $\alpha$ de se tromper.
4. Calculer $n$ pour $p = 1$ % et $\alpha = 5$ %. Comparer avec la règle de trois.
5. La série fait 120 pièces. Que proposer ?

**Solution**

1. $0{,}95^{30} \approx 0{,}21$ : une chance sur cinq. L'essai peut donc réussir avec un procédé bien trop mauvais.

2. **Non.** Il exclut seulement les taux au-dessus de 10 % environ.

3. On veut $(1 - p)^n \leq \alpha$. On prend le logarithme, puis on divise par $\ln(1 - p)$, qui est négatif : l'inégalité se retourne.

$$n \geq \frac{\ln(\alpha)}{\ln(1 - p)}$$

4. $n \geq \ln(0{,}05)/\ln(0{,}99) \approx 298{,}1$, donc 299 pièces. La règle de trois donne $3/0{,}01 = 300$.

5. Mesurer toutes les pièces de deux séries et demie. Ou mieux : rendre l'erreur impossible, et tester le **blocage** lui-même. Un mauvais code refusé à chaque essai convainc plus vite que 300 mesures.

## Exercice 6 — Empêcher ou trier ?

**Difficulté : 4/5**

Le budget est de 20 k€. Chaque année, 120 supports partent au rebut, à 60 € pièce : 80 à cause du mauvais programme, 40 à cause d'un copeau.

| Action | Coût | Effet |
|---|---|---|
| A : chargement automatique du programme | 6 k€ | supprime les défauts de programme |
| B : montage avec capteur d'appui | 11 k€ | supprime les défauts dus aux copeaux |
| C : mesure automatique de chaque pièce | 18 k€ | trouve tous les défauts, n'en évite aucun |

1. Quelles combinaisons tiennent dans le budget ?
2. Calculer le coût des rebuts de chaque choix sur trois ans.
3. Comparer A et B ensemble avec C, sur trois ans.
4. Dans quel cas choisirait-on C quand même ?

**Solution**

1. A, B, C, ou A et B ensemble : $6 + 11 = 17$ k€.

2. Aujourd'hui, les rebuts coûtent $120 \times 60 = 7\,200$ € par an, soit 21 600 € sur trois ans. Avec A et B : 0 €. Avec C : toujours 21 600 €.

3. A et B : 17 000 €. C : $18\,000 + 21\,600 = 39\,600$ €.

4. Si une pièce mauvaise livrée mettait quelqu'un en danger ($G = 4$). On ne choisirait plus entre empêcher et trier : il faudrait les deux, et un budget plus grand.

**Attention.** « Supprime » est la promesse du vendeur. On garde donc la mesure du premier trou jusqu'à ce que les résultats le confirment.

## Exercice 7 — Contrôler une pièce sur combien ? (exercice pivot : dérivée et minimum)

**Difficulté : 5/5**

Mesurer une pièce coûte $a = 4$ €. Une dérive arrive en moyenne une fois toutes les $m = 2\,000$ pièces. Une pièce ratée coûte $c = 60$ €. On mesure une pièce sur $n$. Quand une dérive arrive, elle commence n'importe où entre deux mesures : on rate en moyenne $n/2$ pièces.

1. Montrer que le coût moyen par pièce vaut :

$$f(n) = \frac{a}{n} + \frac{c\,n}{2m}$$

2. Calculer $f$ pour une pièce sur 10, puis sur 50.
3. On traite $n$ comme un nombre réel positif. Trouver, en symboles, la valeur qui rend $f$ minimale.
4. La calculer. Combien économise-t-on par rapport à une pièce sur 10, pour 24 000 pièces par an ?
5. Une pièce ratée qui arrive chez le client coûte 2 000 €. Que devient la fréquence ?
6. Que choisir ?

**Rappel.** [Dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) : la dérivée de $1/n$ est $-1/n^2$. Une fonction qui descend puis remonte est minimale là où sa dérivée s'annule.

**Solution**

1. Une mesure sert pour $n$ pièces : $a/n$ par pièce. Une dérive coûte $c \times n/2$ et se répartit sur $m$ pièces : $c\,n/(2m)$ par pièce. On additionne.

2. $f(10) = 0{,}40 + 0{,}15 = 0{,}55$ €. $f(50) = 0{,}08 + 0{,}75 = 0{,}83$ €.

3. On dérive :

$$f'(n) = -\frac{a}{n^2} + \frac{c}{2m}$$

   Elle est négative quand $n$ est petit, positive quand $n$ est grand. Elle s'annule pour :

$$n_0 = \sqrt{\frac{2\,a\,m}{c}}$$

4. $n_0 = \sqrt{2 \times 4 \times 2\,000/60} \approx 16{,}3$. Avec une pièce sur 16, $f(16) = 0{,}25 + 0{,}24 = 0{,}49$ €. On gagne 0,06 € par pièce, soit 1 440 € par an.

5. $n_0 = \sqrt{16\,000/2\,000} \approx 2{,}8$ : il faudrait mesurer une pièce sur trois.

6. Le coût change peu entre 10 et 25 : la courbe est plate autour du minimum. On peut prendre une sur 15, facile à retenir. Mais si les pièces partent chez le client avant le résultat, la question 5 s'applique.

**Décision.** On mesure une pièce sur 15, et l'on ne livre aucun lot avant son dernier bon contrôle. Ainsi, une pièce ratée coûte toujours 60 €, jamais 2 000 €.

Ce programme cherche la meilleure fréquence. Remplacez les trois coûts par les vôtres :

```python run
MEASURE_COST = 4
PIECES_BETWEEN_DRIFTS = 2000

def cost(interval, scrap_cost):
    """Coût moyen par pièce si l'on mesure une pièce sur interval."""
    drift = scrap_cost * interval / (2 * PIECES_BETWEEN_DRIFTS)
    return MEASURE_COST / interval + drift

for scrap_cost in (60, 2000):
    best = min(range(1, 101), key=lambda n: cost(n, scrap_cost))
    price = f"{cost(best, scrap_cost):.2f}".replace(".", ",")
    print(f"rebut à {scrap_cost} € : une sur {best}, {price} € par pièce")
```

![Exercice 7 : coût moyen par pièce selon l'intervalle entre deux mesures ; le coût des mesures baisse, celui des rebuts monte, la somme est minimale vers une pièce sur 16, à 0,49 €](img/proc-ex-frequence.svg)

**Sur le graphe.**

- **Courbe bleue.** Les mesures : moins on en fait, moins elles coûtent.
- **Droite orange.** Les rebuts : plus on attend, plus on en fait.
- **Courbe verte.** La somme. Son point le plus bas est là où les deux autres se croisent.
- **Interprétation.** Autour du minimum, la courbe est presque plate : 12 ou 20 coûtent à peine plus que 16.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une pièce conforme au plan casse à l'usage. Est-ce une question de produit ou de procédé ?
2. Deux causes donnent le même défaut. Combien de lignes écrit-on ?
3. Un contrôle final trouve les pièces ratées. Est-ce de la prévention ? Répondez par oui ou non et justifiez.
4. La pièce 60 est bonne, la pièce 75 est mauvaise, et l'on arrête aussitôt. Combien de pièces bloque-t-on ?
5. On mesure 100 pièces, toutes bonnes. Quel taux de défaut reste possible ?

**Solution**

1. **De produit** : c'est le plan qui est à revoir. À revoir : [Quand cette analyse aide](#quand-cette-analyse-aide-quand-elle-gene).
2. **Deux.** Elles n'ont ni la même fréquence ni la même action. À revoir : [Règle 1](#regle-1-ecrire-une-ligne-pour-chaque-cause).
3. **Non.** Le défaut existe déjà : c'est de la détection. À revoir : [Règle 3](#regle-3-prevenir-detecter-contenir).
4. **15.** $75 - 60$. À revoir : [Règle 3](#regle-3-prevenir-detecter-contenir).
5. **Jusqu'à 3 % environ.** $3/100$. À revoir : [Règle 5](#regle-5-savoir-ce-qu-un-essai-prouve).

## L'essentiel

- On étudie la façon de fabriquer, opération par opération, attentes comprises.
- Une ligne par cause. La cause est une condition, jamais une personne.
- On agit si l'indice atteint 12, ou si quelqu'un est en danger :
  - $\boldsymbol{C = G \times O \times D}$
- Prévenir avant, détecter avant de livrer, contenir depuis le dernier bon contrôle :
  - $\boldsymbol{N = f - k}$
- Zéro défaut sur $n$ pièces ne veut pas dire zéro défaut :
  - $\boldsymbol{p \approx \dfrac{3}{n}}$
- Image mentale : une recette de cuisine. Le livre est bon, mais on peut oublier le sel. On pose le sel sur la table (prévenir), on goûte (détecter), et l'on ne sert pas le plat raté (contenir).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir l'analyse | changer le plan : produit ; la façon de faire : procédé ; la machine : moyen | Exercice 1 |
| Décrire une gamme | aller voir, noter attentes, transports et recopies | La gamme |
| Écrire une cause utile | une condition que l'on peut changer | Piège classique |
| Classer les lignes | gravité × occurrence × non-détection ; agir à 12 ou si gravité 4 | Règle 2 |
| Bloquer les bonnes pièces | tout depuis le dernier bon contrôle | Règle 3 |
| Écrire une consigne de contrôle | quoi, limite, instrument, quand, qui, où, réaction | Règle 4 |
| Lire un essai sans défaut | taux possible ≈ 3 ÷ nombre de pièces | Règle 5 |
| Choisir une fréquence de contrôle | $\sqrt{2\,a\,m/c}$ : mesure, dérive, rebut | Exercice 7 |

# Ressources et liens

## Sources du cours

- [NF EN IEC 60812, octobre 2018, analyse des modes de défaillance et de leurs effets (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106) : mots de la méthode, application aux procédés.

## Vidéos et liens

- [Vidéos : AMDEC procédé et plan de contrôle (YouTube)](https://www.youtube.com/results?search_query=AMDEC+processus+plan+de+contr%C3%B4le+fabrication)
- [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md) : réduire les défauts d'une ligne qui tourne déjà.
