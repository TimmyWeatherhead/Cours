---
id: Timmy-IND-ATE-SIDE-001
titre: SADT et IDEF0 : modéliser les activités
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, sadt, idef0, actigramme]
ordre: 3
resume: Le FAST dit par quelles solutions la cellule réalise ses fonctions ; la méthode SADT montre ce que la cellule fait à la matière d'œuvre, ce qui la commande et ce qui la porte. On trace le diagramme A-0 de la cellule de palettisation, on le décompose en quatre boîtes, puis on vérifie que les flèches, les débits et les temps se conservent d'un niveau à l'autre.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : méthode SADT (Structured Analysis and Design Technique) et sa forme normalisée IDEF0 (Integration Definition for Function Modeling), norme `IEEE Std 1320.1-1998` de l'Institute of Electrical and Electronics Engineers (IEEE)** · **Vient de** : [Le diagramme FAST](diagramme-fast.md), méthode Function Analysis System Technique (FAST) · **Sert à** : [Le diagramme de blocs : flux et interfaces](diagramme-de-blocs.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En formalisant la démarche à accomplir avec des outils pertinents » ; ressources R3.05 et R4.05 « Ingénierie de construction mécanique » ; référentiel du métier : modèle IDEF0, norme `IEEE Std 1320.1-1998`

# Ce que la méthode représente

## Le problème : décrire ce que fait la cellule, pas ses pièces

AeroRive a choisi un robot polyarticulé pour palettiser les cartons de la ligne 3. Le [diagramme FAST](diagramme-fast.md) a relié chaque fonction de service aux fonctions techniques, puis aux constituants : convoyeur, robot, préhenseur, magasin, automate.

Le FAST laisse pourtant une question ouverte. Dans quel ordre la cellule traite-t-elle les cartons ? Qu'est-ce qui entre, qu'est-ce qui sort, et à quel débit ? Qui commande chaque étape ?

La **méthode SADT** répond à ces questions. Elle décrit le système comme une suite d'**activités** qui transforment une matière d'œuvre. Elle montre ensuite, pour chaque activité, ce qui la commande et ce qui la réalise.

::: facile
Le diagramme précédent relie les fonctions aux pièces de la machine.
Il reste à dire **ce que fait** la machine, étape par étape.
On veut voir ce qui **entre**, ce qui **sort**, et qui **commande**.
La méthode de ce cours dessine ces étapes avec des **boîtes** et des **flèches**.
:::

## D'où vient la méthode : SADT, puis IDEF0

SADT signifie « Structured Analysis and Design Technique », technique d'analyse et de conception structurées. Douglas T. Ross l'a proposée dans les années 1970, pour décrire des systèmes complexes par des schémas emboîtés.

L'armée de l'air américaine en a tiré un langage plus strict, IDEF0, dans son programme de fabrication intégrée par ordinateur. Ce langage a été publié en 1993 comme norme fédérale, la publication 183 des Federal Information Processing Standards (FIPS). Cette publication a été retirée en 2008.

La référence actuelle est la norme `IEEE Std 1320.1-1998`, confirmée en 2004. L'IEEE la classe aujourd'hui parmi ses normes inactives : elle reste la description officielle du langage, sans être révisée. En France, les manuels de sciences de l'ingénieur gardent le nom SADT et ses notations ; l'industrie parle plutôt d'IDEF0.

::: facile
La méthode est née aux **États-Unis** dans les années 1970.
Son nom veut dire **technique d'analyse structurée**.
Une **norme américaine** a ensuite fixé ses règles.
La méthode et la norme utilisent les **mêmes boîtes** et les **mêmes flèches**.
:::

## Activité, matière d'œuvre, valeur ajoutée

Une **activité** est une action qui change l'état d'une matière d'œuvre. On l'écrit, comme une fonction, par un verbe à l'infinitif suivi de cette matière d'œuvre : « palettiser les cartons ».

La **matière d'œuvre** est ce que l'activité transforme ou déplace : des cartons, des palettes, une information. Elle peut être un produit, de l'énergie ou une donnée.

La **valeur ajoutée** est ce que la matière d'œuvre gagne en traversant l'activité. Un carton posé à sa place sur une palette vaut plus, pour AeroRive, qu'un carton en bout de convoyeur : il est prêt à partir chez le client.

::: facile
Une **activité** est une action, écrite avec un verbe : palettiser les cartons.
La **matière d'œuvre** est ce que l'action change : ici, les cartons.
Le carton sur la palette vaut plus que le carton sur le convoyeur.
Ce gain s'appelle la **valeur ajoutée**.
:::

# Les règles et les outils

## Règle 1 — La boîte d'activité et ses quatre côtés

Chaque activité se dessine dans une **boîte** rectangulaire. Le texte de la boîte est un verbe à l'infinitif suivi de la matière d'œuvre. Son numéro s'écrit en bas à droite.

Chaque côté de la boîte a un rôle fixé. Une flèche ne change jamais de côté selon le goût de celui qui dessine.

- **À gauche, l'entrée.** La matière d'œuvre entrante, celle que l'activité va transformer : les cartons fermés, les palettes vides.
- **À droite, les sorties.** La matière d'œuvre avec sa valeur ajoutée, puis les pertes et nuisances (bruit, chaleur, air détendu) et les comptes rendus envoyés au pupitre.
- **En haut, les données de contrôle.** Elles déclenchent ou règlent l'activité sans être transformées par elle.
- **En bas, le support.** Le système qui réalise l'activité : un convoyeur, un robot, un opérateur. IDEF0 l'appelle « mécanisme ».

Les manuels de sciences de l'ingénieur classent les données de contrôle en quatre familles, notées par une lettre.

- **W, énergie.** L'énergie que l'activité consomme : 400 V triphasé, air comprimé à 6 bar.
- **C, configuration.** Ce qui choisit le mode de travail : la recette du format de carton, le plan de palettisation.
- **R, réglage.** Les valeurs ajustées à la mise au point : positions de prise, vitesses, hauteurs.
- **E, exploitation.** Les ordres de l'opérateur ou de la supervision : marche, arrêt, nombre de palettes demandé.

IDEF0 ne connaît pas ces quatre lettres : il parle seulement de contrôles. Les codes **ICOM (Input, Control, Output, Mechanism)**, soit entrée, contrôle, sortie et mécanisme, numérotent les flèches de chaque côté. On note I1, I2 les entrées, C1 à C4 les contrôles, O1 à O4 les sorties et M1 le support.

![Boîte d'activité de la méthode SADT : un verbe à l'infinitif suivi de la matière d'œuvre ; entrée à gauche (matière d'œuvre entrante, en bleu) ; données de contrôle en haut (W énergie, C configuration, R réglage, E exploitation, en orange) ; sorties à droite (matière d'œuvre avec valeur ajoutée en vert, pertes et nuisances en gris, comptes rendus en cyan) ; support en bas (le système qui réalise l'activité, en violet)](img/sadt-boite.svg)

**Sur le schéma.**

- **Flèche bleue, à gauche.** La matière d'œuvre entrante : c'est elle que l'activité transforme.
- **Flèches orange, en haut.** Les quatre données de contrôle W, C, R et E ; elles ressortent de l'activité inchangées.
- **Flèches de droite.** En vert, la matière d'œuvre avec sa valeur ajoutée ; en gris, les pertes et nuisances ; en cyan, les comptes rendus.
- **Flèche violette, en bas.** Le support, c'est-à-dire le système qui réalise l'activité.
- **Interprétation.** Le texte de la boîte ne nomme aucun constituant : le robot n'apparaît que sous la boîte, comme support.

## Règle 2 — Le diagramme A-0 : le contexte de l'activité

Le premier diagramme d'une étude porte une seule boîte, numérotée 0 : l'activité globale du système. On l'appelle **diagramme A-0** (« A moins zéro »). Il fixe la frontière de l'étude : tout ce qui traverse cette frontière est une **flèche frontière**.

IDEF0 demande d'écrire aussi sur le A-0 l'**objectif** de l'étude et le **point de vue** adopté. Ici, l'objectif est de vérifier les débits et les temps ; le point de vue est celui du bureau des méthodes.

Pour la cellule, l'activité globale est « palettiser les cartons ». Les débits des flèches se déduisent de la cadence de la ligne. Le débit horaire des cartons $Q_c$ vaut :

$$Q_c = c_c \times 60$$

Ici $c_c$ est la cadence en cartons par minute. Chaque palette compte $n_c$ cartons, donc le débit de palettes vaut $Q_p = Q_c / n_c$.

**Ce que cela représente.**

- **Données.** $c_c = 20$ cartons/min ; $n_c = 5 \times 8 = 40$ cartons par palette.
- **Méthode.** On passe à l'heure, puis on divise par le nombre de cartons d'une palette : $Q_c = 20 \times 60$ et $Q_p = \dfrac{Q_c}{40}$.
- **Résultat.** $Q_c = 1\,200$ cartons/h et $Q_p = \dfrac{1\,200}{40} = 30$ palettes/h.
- **Interprétation.** La flèche I1 porte 1 200 cartons par heure ; les flèches I2 et O1 portent 30 palettes par heure, vides à l'entrée, pleines à la sortie.

![Diagramme A-0 de la cellule : la boîte 0 « Palettiser les cartons » reçoit à gauche I1 cartons fermés (1 200 cartons/h) et I2 palettes vides (30 palettes/h), en haut C1 (W) énergie 400 V et air 6 bar, C2 (C) recette du format, C3 (R) réglages, C4 (E) ordres du pupitre ; elle rend à droite O1 palettes pleines (30 palettes/h), O2 cartons écartés, O3 comptes rendus, O4 pertes (bruit, chaleur, air détendu) ; en bas M1 cellule robotisée de palettisation ; 11 flèches frontières](img/sadt-a-moins-0.svg)

**Sur le schéma.**

- **Entrées, à gauche.** En bleu, I1 : 1 200 cartons fermés par heure ; en brun, I2 : 30 palettes vides par heure.
- **Contrôles, en orange.** C1 (W) l'énergie électrique et l'air comprimé ; C2 (C) la recette du format ; C3 (R) les réglages ; C4 (E) les ordres du pupitre.
- **Sorties, à droite.** En vert, O1 : 30 palettes pleines par heure ; en rouge, O2 : les cartons écartés ; en cyan, O3 : les comptes rendus ; en gris, O4 : les pertes, dont l'air détendu.
- **Support, en violet.** M1, la cellule robotisée, avec son convoyeur, son robot, son préhenseur, son magasin et son automate.
- **Interprétation.** Le diagramme compte 11 flèches frontières ; chaque diagramme de détail devra les retrouver toutes.

## Règle 3 — La décomposition : de 3 à 6 boîtes par diagramme

On détaille ensuite la boîte 0 dans un nouveau diagramme, appelé **A0**. Il contient de **3 à 6 boîtes**, numérotées A1, A2, A3… Avec moins de trois boîtes, on n'apprend presque rien. Au-delà de six, le diagramme ne se lit plus d'un coup d'œil et l'on perd le fil des flèches.

Les boîtes se placent **en escalier**, de la plus dominante en haut à gauche à la moins dominante en bas à droite. Une boîte domine une autre quand elle lui fournit sa matière d'œuvre ou ses contrôles.

Chaque diagramme porte en bas son **nœud**, c'est-à-dire son numéro : A-0, A0, A2. La numérotation suit la profondeur. Le détail de la boîte A2 est le diagramme A2, dont les boîtes s'appellent A21, A22, A23. Le détail de A23 contiendrait A231, A232, et ainsi de suite.

Pour la cellule, le diagramme A0 compte quatre boîtes.

- **A1, alimenter les cartons.** Le convoyeur d'accumulation amène chaque carton contre la butée ; le capteur signale sa présence.
- **A2, saisir et déplacer.** Le robot prend le carton avec le préhenseur à ventouses et le porte au-dessus de la palette.
- **A3, constituer la couche.** Le robot pose le carton à la place que donne le plan de palettisation ; l'automate compte cartons et couches.
- **A4, gérer les palettes vides et pleines.** Le magasin place une palette vide au poste libre ; la table de sortie évacue la palette pleine vers la filmeuse.

## Règle 4 — Les flèches se retrouvent d'un niveau à l'autre

Le diagramme A0 détaille la boîte 0 : il doit donc échanger avec l'extérieur exactement les mêmes flèches qu'elle. Chaque flèche frontière du A-0 réapparaît sur le bord du A0, avec son code ICOM. C'est la **règle de conservation des flèches**.

On contrôle cette règle par un comptage. On note $N$ le nombre de flèches frontières d'un diagramme :

$$N = n_I + n_C + n_O + n_M$$

Ici $n_I$, $n_C$, $n_O$ et $n_M$ comptent les entrées, les contrôles, les sorties et les supports. Le compte du diagramme parent et celui du diagramme de détail doivent être égaux.

**Ce que cela représente.**

- **Données.** Sur le A-0 : 2 entrées, 4 contrôles, 4 sorties, 1 support.
- **Méthode.** On additionne les quatre comptes : $N = 2 + 4 + 4 + 1$.
- **Résultat.** $N_{A\text{-}0} = 11$ ; sur le A0, on retrouve I1, I2, C1 à C4, O1 à O4 et M1, donc $N_{A0} = 11 = N_{A\text{-}0}$.
- **Interprétation.** Aucune flèche ne s'est perdue ni ajoutée : le A0 détaille bien la même activité.

Une flèche peut se diviser à l'intérieur du diagramme : C1, l'énergie, alimente les quatre boîtes. Elle compte pourtant une seule fois sur le bord.

La matière d'œuvre se conserve aussi. Un carton qui entre ressort soit sur une palette, soit dans les cartons écartés. Avec $Q_r$ le débit des cartons écartés, le **bilan de flux** s'écrit :

$$Q_c = Q_p \times n_c + Q_r$$

![Diagramme A0 de la cellule en escalier : A1 alimenter les cartons, A2 saisir et déplacer, A3 constituer la couche, A4 gérer les palettes vides et pleines ; flèches internes : carton en butée 1 200/h (A1 vers A2), carton présenté 1 200/h (A2 vers A3), palette complète 30/h (A3 vers A4), palette vide en poste 30/h (A4 vers A3) ; les 11 flèches frontières du diagramme A-0 se retrouvent : I1, I2, C1 à C4, O1 à O4 et M1](img/sadt-a0.svg)

**Sur le schéma.**

- **Escalier des boîtes.** A1 en haut à gauche, puis A2, A3 et A4 vers le bas à droite.
- **Flèches bleues.** Les cartons : I1 entre dans A1, puis « carton en butée » et « carton présenté » passent à 1 200 par heure.
- **Flèches brunes.** Les palettes vides : I2 entre dans A4, qui rend à A3 une palette vide en poste, 30 fois par heure.
- **Flèches vertes.** La palette complète passe de A3 à A4, puis sort en O1 : 30 palettes pleines par heure.
- **Flèches orange et violettes.** C1 à C4 descendent du bord haut ; M1 monte du bord bas et se divise vers chaque support.
- **Interprétation.** On retrouve les 11 codes du A-0 sur le bord ; le bilan des cartons s'écrit $1\,200 = 30 \times 40 + 0$ en marche normale.

## Règle 5 — Le temps alloué à chaque boîte

Chaque boîte doit traiter sa matière d'œuvre au rythme de la ligne. Le **temps disponible par carton** $t_d$ se déduit du débit. Le Lean appelle ce rythme imposé par le client le [*takt time*](../../management-de-projet/fil-3-qualite-lean/lean.md) :

$$t_d = \frac{3\,600}{Q_c}$$

Une boîte qui demande un temps $t_b$ par carton a un **taux de charge** $\rho = t_b / t_d$. Elle tient la cadence si $\rho \leq 1$. Quand deux boîtes ont le même support, elles se partagent son temps : on additionne leurs durées.

Les temps du robot sont ceux du cycle chiffré dans le [diagramme FAST](diagramme-fast.md), regroupés par activité. A2 couvre le retour au convoyeur (0,60 s), la prise (0,65 s) et l'aller (0,60 s), soit 1,85 s. A3 couvre la dépose, soit 0,35 s.

**Ce que cela représente.**

- **Données.** $Q_c = 1\,200$ cartons/h aujourd'hui et $1\,440$ cartons/h demain ; le robot porte A2 (1,85 s) et A3 (0,35 s).
- **Méthode.** On additionne les temps du robot, puis on divise par $t_d$ : $t_b = 1{,}85 + 0{,}35 = 2{,}2$ s et $t_d = \dfrac{3\,600}{1\,200} = 3$ s.
- **Résultat.** $\rho = \dfrac{2{,}2}{3} \approx 0{,}73$ aujourd'hui ; demain $t_d = \dfrac{3\,600}{1\,440} = 2{,}5$ s et $\rho = \dfrac{2{,}2}{2{,}5} = 0{,}88$.
- **Interprétation.** Le robot tient les deux cadences ; demain, il ne lui reste que 0,3 s de marge par carton.

La boîte A4 travaille à l'échelle de la palette. Pendant qu'un poste se remplit, l'autre doit être vidé et rechargé : A4 dispose de $n_c \times t_d$, soit $40 \times 3 = 120$ s aujourd'hui.

![Temps de cycle du robot par carton comparé au temps disponible : A2 1,85 s et A3 0,35 s, soit 2,2 s ; aujourd'hui 2,2 s pour 3 s ; demain 2,2 s pour 2,5 s (marge 0,3 s) ; si le robot pose aussi les palettes vides (20 s par palette), 2,7 s pour 3 s aujourd'hui et 2,53 s pour 2,5 s demain : la boîte A2 est alors trop chargée](img/sadt-temps.svg)

**Sur le graphe.**

- **Barres bleues et orange.** A2 dure 1,85 s et A3, étiquetée au-dessus de la barre orange, 0,35 s : le robot travaille 2,2 s par carton.
- **Traits verts.** Le temps disponible par carton : 3 s aujourd'hui, 2,5 s demain.
- **Barres rouges.** Si le robot pose aussi les palettes vides, 20 s par palette s'ajoutent, réparties sur 40 cartons aujourd'hui (0,5 s), sur 60 cartons demain (0,33 s).
- **Dernière ligne.** $2{,}53$ s dépasse 2,5 s : la barre franchit le trait vert, la valeur s'affiche en rouge.
- **Interprétation.** Confier les palettes au robot passe aujourd'hui, mais casse la cadence de demain : c'est l'objet de l'exercice pivot.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| Activité | verbe à l'infinitif + matière d'œuvre, dans une boîte | « palettiser les cartons » |
| Entrée (I) | matière d'œuvre transformée, côté gauche | I1 cartons fermés, I2 palettes vides |
| Contrôle (C) | donnée qui déclenche ou règle, côté haut | W énergie, C configuration, R réglage, E exploitation |
| Sortie (O) | matière d'œuvre avec valeur ajoutée, pertes, comptes rendus, côté droit | O1 palettes pleines |
| Support (M) | système qui réalise l'activité, côté bas | M1 cellule robotisée |
| A-0, A0, A2, A21 | numéros des diagrammes et des boîtes | A0 compte A1 à A4 |
| $Q_c = c_c \times 60$ | débit horaire de cartons | 1 200 cartons/h |
| $Q_p = Q_c / n_c$ | débit horaire de palettes | 30 palettes/h |
| $Q_c = Q_p \times n_c + Q_r$ | bilan de flux des cartons | $1\,200 = 30 \times 40 + 0$ |
| $N = n_I + n_C + n_O + n_M$ | nombre de flèches frontières | 11 |
| $t_d = 3\,600 / Q_c$ | temps disponible par carton | 3 s, puis 2,5 s |
| $\rho = t_b / t_d$ | taux de charge d'une boîte | 0,73, puis 0,88 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fil 1 : cahier des charges<br/>fonctionnel, offre B"] --> B["Fonctions techniques<br/>analyse interne"]
    B --> C["Diagramme FAST<br/>fonctions et solutions"]
    C --> D["SADT et IDEF0<br/>activités et flux"]
    D --> E["Diagramme de blocs<br/>flux et interfaces"]
    E --> F["Vers l'AMDEC<br/>défaillances"]
```

Le FAST a dit comment chaque fonction technique est réalisée. Ce cours a ordonné les activités de la cellule et chiffré leurs flux. Le [diagramme de blocs](diagramme-de-blocs.md) reprendra ces flux entre les constituants, avec leurs interfaces physiques.

Les flèches de sortie annoncent aussi la suite du fil. La flèche O2, cartons écartés, est la trace d'une défaillance : l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) partira de là. Les diagrammes d'activité du langage UML (Unified Modeling Language), vus dans [UML 2 par la pratique](../../informatique/uml/uml2-par-la-pratique.md), décrivent, pour un logiciel, des enchaînements proches.

## Contexte borné DDD : décrire les activités et leurs flux

La conception pilotée par le domaine (DDD, de l'anglais *Domain-Driven Design*) vient du logiciel. Elle découpe un projet en **contextes bornés** : dans chacun, un responsable tient un modèle, et chaque mot n'y a qu'un sens. Le cours [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) présente cette notion, appelée aussi contexte délimité.

Ce cours reçoit l'`Architecture fonctionnelle candidate` du [diagramme FAST](diagramme-fast.md) et appartient au contexte borné **Conception de la cellule**. Le bureau d'études d'AeroRive y tient le modèle des activités. Pour chaque boîte, il note les entrées, les sorties, les contrôles et les mécanismes, avec les quantités et les temps qui servent à vérifier la capacité.

**Entrée.** `Architecture fonctionnelle candidate`. **Sortie publiée.** `Décomposition d'activités équilibrée`, remise au diagramme de blocs pour préciser les flux physiques et les interfaces.

**Invariant.** Un invariant est une règle qui doit rester vraie à chaque révision. Ici, une décomposition conserve les entrées, les sorties et les contrôles de son parent : c'est la règle 4. Toute différence reçoit un nom : une transformation, une information supplémentaire ou une frontière changée.

# Exemple travaillé

Le bureau des méthodes d'AeroRive modélise la cellule avant la réception. Il veut vérifier que la décomposition tient les débits et les temps, aujourd'hui à 20 cartons/min.

**Étape 1 — Tracer le A-0.** L'activité globale s'écrit « palettiser les cartons ». On place les 11 flèches frontières de la règle 2 : I1, I2 ; C1 à C4 ; O1 à O4 ; M1.

**Étape 2 — Chiffrer les flèches.** La règle 2 donne $Q_c = 1\,200$ cartons/h sur I1 et $Q_p = 30$ palettes/h sur I2 et sur O1.

**Étape 3 — Décomposer.** Le diagramme A0 reçoit les quatre boîtes A1 à A4 de la règle 3, en escalier. Les flèches internes portent les débits : 1 200 cartons/h de A1 à A2 et de A2 à A3, 30 palettes/h entre A3 et A4.

**Étape 4 — Vérifier la conservation.** On compte les codes du bord du A0 : $N_{A0} = 2 + 4 + 4 + 1 = 11 = N_{A\text{-}0}$. En marche normale, aucun carton n'est écarté :

$$Q_p \times n_c + Q_r = 30 \times 40 + 0 = 1\,200 = Q_c$$

**Étape 5 — Vérifier les temps.** Le robot porte A2 et A3 : $\rho = 2{,}2 / 3 \approx 0{,}73$. Le fournisseur annonce pour A4 un échange de palette en 45 s : 25 s pour évacuer la palette pleine, 20 s pour poser la palette vide.

$$\rho_{A4} = \frac{t_{A4}}{n_c \times t_d} = \frac{45}{40 \times 3} = \frac{45}{120} = 0{,}375$$

**Ce que cela représente.**

- **Données.** A4 demande $t_{A4} = 25 + 20 = 45$ s par palette ; un poste se remplit en $40 \times 3 = 120$ s.
- **Méthode.** On divise le temps demandé par le temps disponible : $\rho_{A4} = \dfrac{45}{120}$.
- **Résultat.** $\rho_{A4} = 0{,}375 \leq 1$.
- **Interprétation.** Le magasin et la table de sortie ont largement le temps : la boîte A4 ne freinera pas la ligne.

Le calcul se refait en Python :

```python run
SECONDS_PER_HOUR = 3600
MINUTES_PER_HOUR = 60
CARTONS_PER_MINUTE = 20
LAYERS_PER_PALLET = 5
CARTONS_PER_LAYER = 8
REJECTED_PER_HOUR = 0
ARROWS = {"inputs": 2, "controls": 4, "outputs": 4, "mechanisms": 1}
ROBOT_TIMES_S = {"A2": 1.85, "A3": 0.35}
FULL_PALLET_REMOVAL_S = 25
EMPTY_PALLET_PLACING_S = 20


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


cartons_per_pallet = LAYERS_PER_PALLET * CARTONS_PER_LAYER
cartons_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
pallets_per_hour = (cartons_per_hour - REJECTED_PER_HOUR) / cartons_per_pallet
balance = pallets_per_hour * cartons_per_pallet + REJECTED_PER_HOUR
boundary_arrows = sum(ARROWS.values())
available_s = SECONDS_PER_HOUR / cartons_per_hour
robot_s = sum(ROBOT_TIMES_S.values())
robot_load = robot_s / available_s
a4_time_s = FULL_PALLET_REMOVAL_S + EMPTY_PALLET_PLACING_S
a4_available_s = cartons_per_pallet * available_s
a4_load = a4_time_s / a4_available_s

print(f"Débit de cartons : {cartons_per_hour} cartons/h, "
      f"palettes : {fr(pallets_per_hour, 0)} palettes/h")
print(f"Bilan : {fr(pallets_per_hour, 0)} x {cartons_per_pallet} "
      f"+ {REJECTED_PER_HOUR} = {fr(balance, 0)} cartons/h")
print(f"Flèches frontières : {boundary_arrows}")
print(f"Robot : {fr(robot_s, 1)} s pour {fr(available_s, 0)} s, "
      f"taux de charge {fr(robot_load)}")
print(f"A4 : {a4_time_s} s pour {fr(a4_available_s, 0)} s, "
      f"taux de charge {fr(a4_load, 3)}")
```

# Pièges classiques

> **Piège classique** : écrire un constituant dans la boîte. « Robot » ou « convoyeur à rouleaux » nomme un support, et sa place est sous la boîte.
>
> Le diagramme devient alors une liste de pièces, et l'on ne voit plus ce qui arrive aux cartons.
>
> Moyen de détection : chaque boîte commence par un verbe à l'infinitif suivi d'une matière d'œuvre ; le nom d'un constituant ne figure que sous une flèche du bas.

> **Piège n°2** : dessiner un contrôle comme une entrée. La recette du format, tracée à gauche de A3, laisse croire que la boîte transforme la recette.
>
> L'erreur se propage au comptage : on trouve 3 entrées et 3 contrôles au lieu de 2 et 4, et la comparaison des niveaux devient fausse.
>
> Moyen de détection : se demander si l'activité modifie la flèche. Si elle ressort inchangée, comme une recette ou une énergie de commande, la flèche va en haut.

> **Piège n°3** : perdre une flèche en descendant d'un niveau. On oublie souvent les pertes (O4) ou les comptes rendus (O3), qui semblent secondaires.
>
> Le diagramme de détail ne décrit alors plus la même activité que son parent. Or la flèche O4, l'air détendu du générateur de vide, sert à calculer la consommation d'air.
>
> Moyen de détection : lister les codes ICOM du parent, puis les cocher un à un sur le bord du diagramme de détail ; les deux comptes $N$ doivent être égaux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Retrouver les cartons écartés par le bilan de flux

Un poste de 7 h s'achève. Les comptes rendus O3 de l'automate donnent 8 400 cartons entrés en I1 et 208 palettes pleines de 40 cartons sorties en O1. Une palette en cours porte 25 cartons.

1. Écrivez le bilan de flux des cartons sur le poste.
2. Calculez le nombre de cartons écartés et leur part des cartons entrés.
3. Calculez le débit moyen de palettes pleines du poste.

**Solution.**

Le bilan s'écrit : cartons entrés = cartons sur les palettes pleines + cartons sur la palette en cours + cartons écartés. On trouve $r = 8\,400 - 208 \times 40 - 25 = 55$ cartons écartés, soit $55 / 8\,400 \approx 0{,}65\,\%$ des cartons entrés.

Le débit moyen vaut $208 / 7 \approx 29{,}7$ palettes par heure, un peu en dessous des 30 palettes/h nominales.

::: demonstration

**Données.** $E = 8\,400$ cartons entrés ; $P = 208$ palettes pleines ; $n_c = 40$ cartons par palette ; $e = 25$ cartons sur la palette en cours ; durée $T = 7$ h.

**On cherche.** Le nombre $r$ de cartons écartés, la part $\tau = r / E$ et le débit moyen $Q_p = P / T$.

**Raisonnement.** Démonstration directe. Hypothèse : la cellule ne contient aucun carton au début du poste. Un carton entré ne disparaît pas : il est sur une palette pleine, sur la palette en cours ou écarté.

**Étape 1, le bilan.** On écrit la conservation des cartons sur le poste :

$$E = P \times n_c + e + r$$

**Étape 2, les cartons écartés.** On isole $r$, puis on remplace par les valeurs :

:::: calcul Nombre de cartons écartés
- [2] On part du bilan :

  $$E = P \times n_c + e + r$$

- [4] On retranche $P \times n_c + e$ aux deux membres : l'égalité est conservée.

  $$r = E - P \times n_c - e$$

- [3] Les cartons des palettes pleines valent $P \times n_c = 208 \times 40 = 8\,320$.
- [4] On soustrait : $8\,400 - 8\,320 = 80$, puis $80 - 25 = 55$.
- [1] Résultat :

  $$r = 55$$

::::

**Étape 3, la part des cartons écartés.** On divise par le nombre de cartons entrés :

$$\tau = \frac{r}{E} = \frac{55}{8\,400} \approx 0{,}0065$$

**Étape 4, le débit moyen.** On divise les palettes pleines par la durée du poste :

$$Q_p = \frac{P}{T} = \frac{208}{7} \approx 29{,}7$$

**Conclusion.** Le poste a écarté 55 cartons, soit environ 0,65 % des cartons entrés ; il a sorti en moyenne 29,7 palettes pleines par heure.

:::

```python run
CARTONS_IN = 8400
FULL_PALLETS = 208
CARTONS_PER_PALLET = 40
CARTONS_ON_CURRENT = 25
SHIFT_HOURS = 7
PERCENT = 100


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


cartons_on_full = FULL_PALLETS * CARTONS_PER_PALLET
rejected = CARTONS_IN - cartons_on_full - CARTONS_ON_CURRENT
rejected_share = rejected / CARTONS_IN
mean_pallets_per_hour = FULL_PALLETS / SHIFT_HOURS

print(f"Cartons sur les palettes pleines : {cartons_on_full}")
print(f"Cartons écartés : {rejected}")
print(f"Part des cartons écartés : {fr(rejected_share * PERCENT)} %")
print(f"Débit moyen : {fr(mean_pallets_per_hour, 1)} palettes/h")
```

## Exercice 2 — Détailler la boîte A2 et compter ses flèches

On détaille la boîte A2 « saisir et déplacer » dans le diagramme A2. Le fournisseur du robot donne trois temps, tirés du cycle du FAST.

Positionner le préhenseur sur le carton prend 0,85 s : retour de 0,60 s et descente de 0,25 s. Créer le vide et contrôler la prise au vacuostat prend 0,15 s. Transférer le carton au-dessus de la palette prend 0,85 s : montée de 0,25 s et aller de 0,60 s. La boîte A3 dure 0,35 s.

Sur le diagramme A0, la boîte A2 reçoit le carton en butée, les contrôles C1 (W) et C3 (R), le support « robot et préhenseur ». Elle rend le carton présenté, O2 et O4.

1. Numérotez les boîtes du diagramme A2.
2. Combien de flèches frontières le diagramme A2 doit-il porter ?
3. Vérifiez que le cycle du robot vaut 2,2 s et calculez la marge par carton à 24 cartons/min.

**Solution.**

Les boîtes s'appellent A21 « positionner le préhenseur », A22 « créer le vide et contrôler la prise », A23 « transférer le carton ». La flèche O2, cartons écartés, sort de A22 : c'est le vacuostat qui détecte une prise ratée.

Le diagramme A2 porte $N = 1 + 2 + 3 + 1 = 7$ flèches frontières. Le robot travaille $0{,}85 + 0{,}15 + 0{,}85 + 0{,}35 = 2{,}2$ s par carton ; à 24 cartons/min, il dispose de 2,5 s, donc la marge vaut 0,3 s.

::: demonstration

**Données.** Temps de A21, A22, A23 : 0,85 s, 0,15 s, 0,85 s ; temps de A3 : 0,35 s ; cadence $c_c = 24$ cartons/min. Flèches de A2 : 1 entrée, 2 contrôles, 3 sorties, 1 support.

**On cherche.** Le nombre $N$ de flèches frontières du diagramme A2, le cycle $t_b$ du robot et la marge $m = t_d - t_b$.

**Raisonnement.** Démonstration directe : on applique la conservation des flèches (règle 4), puis le temps alloué (règle 5).

**Étape 1, les flèches.** Le diagramme A2 détaille la boîte A2 : il porte les mêmes flèches qu'elle.

$$N = n_I + n_C + n_O + n_M = 1 + 2 + 3 + 1 = 7$$

**Étape 2, le temps de A2.** Les trois boîtes du diagramme A2 s'enchaînent sur le même robot : leurs temps s'ajoutent.

$$t_{A2} = t_{A21} + t_{A22} + t_{A23} = 0{,}85 + 0{,}15 + 0{,}85 = 1{,}85$$

**Étape 3, le cycle et la marge.** Le robot porte aussi A3 ; on calcule le temps disponible, puis la marge.

:::: calcul Marge du robot à 24 cartons/min
- [2] Le cycle du robot additionne A2 et A3 :

  $$t_b = t_{A2} + t_{A3} = 1{,}85 + 0{,}35 = 2{,}2$$

- [3] Le débit de cartons vaut $Q_c = c_c \times 60 = 24 \times 60 = 1\,440$ cartons/h.
- [4] Une heure compte 3 600 s : on divise par le débit pour obtenir le temps d'un carton.

  $$t_d = \frac{3\,600}{1\,440} = 2{,}5$$

- [4] La marge est la différence entre le temps disponible et le temps utilisé : $m = t_d - t_b = 2{,}5 - 2{,}2$.
- [1] Résultat :

  $$m = 0{,}3$$

::::

**Conclusion.** Le diagramme A2 porte 7 flèches frontières ; le robot travaille 2,2 s par carton et garde 0,3 s de marge à 24 cartons/min.

:::

```python run
SECONDS_PER_HOUR = 3600
MINUTES_PER_HOUR = 60
SUB_TIMES_S = {"A21": 0.85, "A22": 0.15, "A23": 0.85}
A3_TIME_S = 0.35
CARTONS_PER_MINUTE = 24
A2_ARROWS = {"inputs": 1, "controls": 2, "outputs": 3, "mechanisms": 1}


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


boundary_arrows = sum(A2_ARROWS.values())
a2_time_s = sum(SUB_TIMES_S.values())
cycle_s = a2_time_s + A3_TIME_S
cartons_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
available_s = SECONDS_PER_HOUR / cartons_per_hour
margin_s = available_s - cycle_s

print(f"Flèches frontières du diagramme A2 : {boundary_arrows}")
print(f"A2 : {fr(a2_time_s, 2)} s, cycle du robot : {fr(cycle_s)} s")
print(f"Débit : {cartons_per_hour} cartons/h")
print(f"Temps disponible : {fr(available_s)} s, marge : {fr(margin_s)} s")
```

## Exercice 3 — Juger une décomposition proposée (exercice pivot : décision)

La cadence passera demain à 24 cartons/min, avec des palettes de 6 couches de 10 cartons. Un stagiaire propose un diagramme A0 en trois boîtes.

- **A1, alimenter les cartons**, sur le convoyeur d'accumulation.
- **A2, saisir, déplacer, constituer la couche et poser les palettes vides**, par le robot. Poser une palette vide prend 20 s au robot.
- **A3, évacuer les palettes pleines**, par la table de sortie.

Sur le bord de son diagramme, on lit I1, I2, C1 à C4, O1, O2, O3 et M1.

1. Les flèches du A-0 sont-elles conservées ? Laquelle manque ?
2. Vérifiez le bilan de flux des cartons, sans carton écarté.
3. Calculez le taux de charge de A2. La boîte tient-elle la cadence ?
4. Quelle décomposition retenez-vous ?

**Solution.**

Le bord porte 10 flèches au lieu de 11 : la flèche O4, les pertes, a disparu. Le bilan des cartons tient : $24 \times 60 = 1\,440$ cartons/h entrent, et 24 palettes/h de 60 cartons emportent $24 \times 60 + 0 = 1\,440$ cartons/h.

La boîte A2 demande $2{,}2 + 20/60 \approx 2{,}53$ s par carton pour 2,5 s disponibles : $\rho \approx 1{,}01 > 1$, elle est trop chargée. Son nom aligne aussi quatre verbes : il cache donc plusieurs activités.

On retient la décomposition en quatre boîtes du cours. La boîte A4, portée par le magasin et la table, gère les palettes ; le robot redescend à $\rho = 0{,}88$, avec 0,3 s de marge.

::: demonstration

**Données.** $c_c = 24$ cartons/min ; $n_c = 6 \times 10 = 60$ cartons ; $Q_p = 24$ palettes/h. Le robot travaille 2,2 s par carton et pose une palette vide en 20 s. Flèches lues : 2 entrées, 4 contrôles, 3 sorties, 1 support.

**On cherche.** Le nombre $N$ de flèches du A0 proposé, le bilan des cartons et le taux de charge $\rho$ de A2.

**Raisonnement.** Démonstration directe pour les flèches et le bilan, puis raisonnement par disjonction de cas : le robot pose les palettes, ou la boîte A4 s'en charge.

**Étape 1, les flèches.** On compte les flèches lues sur le bord du diagramme proposé :

$$N = n_I + n_C + n_O + n_M = 2 + 4 + 3 + 1 = 10$$

Or le A-0 en compte 11 ; la sortie qui manque est O4, les pertes.

**Étape 2, le bilan.** Sans carton écarté, les cartons sortent tous sur palettes :

$$Q_p \times n_c + Q_r = 24 \times 60 + 0 = 1\,440 = Q_c$$

**Étape 3, cas 1 : le robot pose les palettes.** Les 20 s de la pose se répartissent sur les 60 cartons de la palette.

:::: calcul Taux de charge de A2 dans la proposition du stagiaire
- [3] Temps de pose ramené à un carton : $\dfrac{t_v}{n_c} = \dfrac{20}{60} \approx 0{,}333$ s, avec $t_v$ le temps de pose d'une palette vide.
- [2] Temps du robot par carton :

  $$t_b = t_{A2} + t_{A3} + \frac{t_v}{n_c} = 2{,}2 + \frac{20}{60} \approx 2{,}533$$

- [4] Temps disponible : $t_d = \dfrac{3\,600}{Q_c} = \dfrac{3\,600}{24 \times 60} = \dfrac{3\,600}{1\,440} = 2{,}5$ s.
- [4] On divise le temps demandé par le temps disponible : $\rho = \dfrac{t_b}{t_d} = \dfrac{2{,}533}{2{,}5}$.
- [1] Résultat :

  $$\rho \approx 1{,}013 > 1$$

::::

La boîte A2 ne tient donc pas la cadence de demain.

**Étape 4, cas 2 : la boîte A4 pose les palettes.** Le robot ne garde que A2 et A3 :

$$\rho = \frac{t_{A2} + t_{A3}}{t_d} = \frac{2{,}2}{2{,}5} = 0{,}88$$

Or $0{,}88 \leq 1$ : le robot tient la cadence, avec $2{,}5 - 2{,}2 = 0{,}3$ s de marge.

**Conclusion.** Le diagramme proposé perd la flèche O4 et charge le robot à environ 101 %. On retient le A0 en quatre boîtes : A4 gère les palettes, et le robot reste chargé à 88 %.

:::

```python run
SECONDS_PER_HOUR = 3600
MINUTES_PER_HOUR = 60
CARTONS_PER_MINUTE = 24
LAYERS_PER_PALLET = 6
CARTONS_PER_LAYER = 10
REJECTED_PER_HOUR = 0
ROBOT_CYCLE_S = 2.2
PALLET_PLACING_S = 20
PROPOSED_ARROWS = {"inputs": 2, "controls": 4, "outputs": 3, "mechanisms": 1}
CONTEXT_ARROWS = 11
MAX_LOAD = 1


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


proposed = sum(PROPOSED_ARROWS.values())
missing = CONTEXT_ARROWS - proposed
cartons_per_pallet = LAYERS_PER_PALLET * CARTONS_PER_LAYER
cartons_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
pallets_per_hour = cartons_per_hour / cartons_per_pallet
balance = pallets_per_hour * cartons_per_pallet + REJECTED_PER_HOUR
placing_per_carton_s = PALLET_PLACING_S / cartons_per_pallet
time_with_pallets_s = ROBOT_CYCLE_S + placing_per_carton_s
available_s = SECONDS_PER_HOUR / cartons_per_hour
load_with_pallets = time_with_pallets_s / available_s
load_robot_only = ROBOT_CYCLE_S / available_s
margin_s = available_s - ROBOT_CYCLE_S

arrows_verdict = "une flèche manque" if missing > 0 else "complet"
load_verdict = "trop chargé" if load_with_pallets > MAX_LOAD else "tient"
print(f"Flèches : {proposed} sur {CONTEXT_ARROWS} -> {arrows_verdict}")
print(f"Bilan : {fr(pallets_per_hour, 0)} x {cartons_per_pallet} "
      f"+ {REJECTED_PER_HOUR} = {fr(balance, 0)} cartons/h")
print(f"Robot avec palettes : {fr(time_with_pallets_s, 3)} s, "
      f"rho = {fr(load_with_pallets, 3)} -> {load_verdict}")
print(f"Robot seul : rho = {fr(load_robot_only)}, marge {fr(margin_s, 1)} s")
```

# Ce qu'il faut retenir

- La méthode SADT et sa forme normalisée IDEF0 décrivent un système par ses activités : un verbe à l'infinitif suivi d'une matière d'œuvre, dans une boîte.

- Chaque côté de la boîte a un rôle : entrée à gauche, sorties à droite, contrôles W, C, R, E en haut, support en bas.

- Le diagramme A-0 fixe le contexte ; le diagramme A0 le détaille en 3 à 6 boîtes A1, A2…, placées en escalier.

- Les flèches frontières et la matière d'œuvre se conservent d'un niveau à l'autre.

  - $\boldsymbol{N = n_I + n_C + n_O + n_M}$

  - $\boldsymbol{Q_c = Q_p \times n_c + Q_r}$

- Chaque boîte doit tenir le rythme de la ligne ; les boîtes d'un même support additionnent leurs temps.

  - $\boldsymbol{t_d = \dfrac{3\,600}{Q_c}}$

  - $\boldsymbol{\rho = \dfrac{t_b}{t_d} \leq 1}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Nommer une activité | verbe à l'infinitif + matière d'œuvre | Règle 1 |
| Placer une flèche | transformée : à gauche ; inchangée : en haut ; système : en bas | Règle 1 |
| Fixer le contexte | diagramme A-0, une boîte numérotée 0 | Règle 2 |
| Chiffrer les flèches | $Q_c = c_c \times 60$, $Q_p = Q_c / n_c$ | Règle 2 |
| Détailler une boîte | 3 à 6 boîtes, en escalier, numéros A1, A21… | Règle 3 |
| Contrôler un niveau | même $N$ et mêmes codes ICOM que le parent | Règle 4 |
| Vérifier les débits | $Q_c = Q_p \times n_c + Q_r$ | Règle 4 |
| Juger une boîte trop chargée | $\rho = t_b / t_d \leq 1$ | Règle 5 |

# Ressources et liens

- [SADT : actigramme et diagramme A-0](https://www.youtube.com/results?search_query=SADT+actigramme+A-0)
- [IDEF0 : modélisation des activités](https://www.youtube.com/results?search_query=IDEF0+mod%C3%A9lisation+activit%C3%A9s)
- [`IEEE Std 1320.1-1998`, langage de modélisation fonctionnelle IDEF0 (IEEE)](https://standards.ieee.org/ieee/1320.1/2003)
- [Publication FIPS 183, Integration Definition for Function Modeling, retirée en 2008, NIST (National Institute of Standards and Technology)](https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub183.pdf)
