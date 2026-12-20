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
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En formalisant la démarche à accomplir avec des outils pertinents » ; ressources R3.05 et R4.05 « Ingénierie de construction mécanique » ; référentiel du métier : modèle IDEF0, norme `IEEE Std 1320.1-1998`

**À la fin de ce cours, vous saurez :**

- placer une flèche du bon côté d'une boîte (exercices 1 et 3) ;
- retrouver une matière perdue avec un bilan (exercice 2) ;
- détailler une boîte sans perdre de flèche (exercice 4) ;
- repérer la boîte qui ralentit la ligne (exercices 5 et 6) ;
- décider où arrêter le détail (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

## Quand cette méthode aide, quand elle gêne

| Situation | La méthode SADT… | Quoi faire |
|---|---|---|
| Plusieurs métiers décrivent le même travail | **aide** : une boîte ne nomme pas de machine | écrire les activités ensemble |
| On cherche où la ligne ralentit | **aide** : chaque flèche porte un débit | comparer le temps de chaque boîte au rythme demandé |
| On veut l'ordre exact, avec des « si » | **gêne** : les flèches montrent les matières, pas les décisions | tracer un diagramme d'activité [UML](../../informatique/uml/uml2-par-la-pratique.md) |
| On détaille tout, partout | **gêne** : les diagrammes se multiplient | détailler seulement la boîte qui pose question |

::: facile
Cette méthode montre ce qui circule.
Elle ne montre pas les décisions.
On détaille seulement la boîte utile.
:::

# Les règles et les outils

## Règle 1 : donner un rôle à chaque côté de la boîte

Cette règle évite les schémas que seul leur auteur comprend. Chaque activité se dessine dans une **boîte** rectangulaire. Le texte de la boîte est un verbe à l'infinitif suivi de la matière d'œuvre. Son numéro s'écrit en bas à droite.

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

## Règle 2 : commencer par une seule boîte, A-0

Cette règle évite d'étudier ce qui est hors du sujet. Le premier diagramme d'une étude porte une seule boîte, numérotée 0 : l'activité globale du système. On l'appelle **diagramme A-0** (« A moins zéro »). Il fixe la frontière de l'étude : tout ce qui traverse cette frontière est une **flèche frontière**.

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

## Règle 3 : détailler en 3 à 6 boîtes

Cette règle évite le schéma géant, collé au mur et jamais relu. On détaille ensuite la boîte 0 dans un nouveau diagramme, appelé **A0**. Il contient de **3 à 6 boîtes**, numérotées A1, A2, A3…

Avec moins de trois boîtes, on n'apprend presque rien. Au-delà de six, le diagramme ne se lit plus d'un coup d'œil et l'on perd le fil des flèches.

Les boîtes se placent **en escalier**, de la plus dominante en haut à gauche à la moins dominante en bas à droite. Une boîte domine une autre quand elle lui fournit sa matière d'œuvre ou ses contrôles.

Chaque diagramme porte en bas son **nœud**, c'est-à-dire son numéro : A-0, A0, A2. La numérotation suit la profondeur. Le détail de la boîte A2 est le diagramme A2, dont les boîtes s'appellent A21, A22, A23. Le détail de A23 contiendrait A231, A232, et ainsi de suite.

Pour la cellule, le diagramme A0 compte quatre boîtes.

- **A1, alimenter les cartons.** Le convoyeur d'accumulation amène chaque carton contre la butée ; le capteur signale sa présence.
- **A2, saisir et déplacer.** Le robot prend le carton avec le préhenseur à ventouses et le porte au-dessus de la palette.
- **A3, constituer la couche.** Le robot pose le carton à la place que donne le plan de palettisation ; l'automate compte cartons et couches.
- **A4, gérer les palettes vides et pleines.** Le magasin place une palette vide au poste libre ; la table de sortie évacue la palette pleine vers la filmeuse.

## Règle 4 : retrouver les mêmes flèches à chaque niveau

Cette règle évite qu'une matière ou une information se perde entre deux dessins. Le diagramme A0 détaille la boîte 0 : il doit donc échanger avec l'extérieur exactement les mêmes flèches qu'elle. Chaque flèche frontière du A-0 réapparaît sur le bord du A0, avec son code ICOM. C'est la **règle de conservation des flèches**.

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

## Règle 5 : donner un temps à chaque boîte

Cette règle évite de découvrir sur place la machine qui bloque toutes les autres. Chaque boîte doit traiter sa matière d'œuvre au rythme de la ligne. Le **temps disponible par carton** $t_d$ se déduit du débit. Le Lean appelle ce rythme imposé par le client le [*takt time*](../../management-de-projet/fil-3-qualite-lean/lean.md) :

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
- **Interprétation.** Confier les palettes au robot passe aujourd'hui, mais casse la cadence de demain : c'est l'objet de l'exercice 5.

## Tableau des symboles et des termes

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

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Conception de la cellule**. Il reçoit l'événement `Architecture fonctionnelle candidate`. Il transmet `Décomposition d'activités équilibrée` : les activités, leurs flèches, leurs débits et leurs temps.

# Exemple travaillé

Le bureau des méthodes d'AeroRive modélise la cellule avant la réception. Il veut vérifier que la décomposition tient les débits et les temps, aujourd'hui à 20 cartons/min.

**Étape 1, tracer le A-0.** L'activité globale s'écrit « palettiser les cartons ». On place les 11 flèches frontières de la règle 2 : I1, I2 ; C1 à C4 ; O1 à O4 ; M1.

**Étape 2, chiffrer les flèches.** La règle 2 donne $Q_c = 1\,200$ cartons/h sur I1 et $Q_p = 30$ palettes/h sur I2 et sur O1.

**Étape 3, décomposer.** Le diagramme A0 reçoit les quatre boîtes A1 à A4 de la règle 3, en escalier. Les flèches internes portent les débits : 1 200 cartons/h de A1 à A2 et de A2 à A3, 30 palettes/h entre A3 et A4.

**Étape 4, vérifier la conservation.** On compte les codes du bord du A0 : $N_{A0} = 2 + 4 + 4 + 1 = 11 = N_{A\text{-}0}$. En marche normale, aucun carton n'est écarté :

$$Q_p \times n_c + Q_r = 30 \times 40 + 0 = 1\,200 = Q_c$$

**Étape 5, vérifier les temps.** Le robot porte A2 et A3 : $\rho = 2{,}2 / 3 \approx 0{,}73$. Le fournisseur annonce pour A4 un échange de palette en 45 s : 25 s pour évacuer la palette pleine, 20 s pour poser la palette vide.

$$\rho_{A4} = \frac{t_{A4}}{n_c \times t_d} = \frac{45}{40 \times 3} = \frac{45}{120} = 0{,}375$$

**Ce que cela représente.**

- **Données.** A4 demande $t_{A4} = 25 + 20 = 45$ s par palette ; un poste se remplit en $40 \times 3 = 120$ s.
- **Méthode.** On divise le temps demandé par le temps disponible : $\rho_{A4} = \dfrac{45}{120}$.
- **Résultat.** $\rho_{A4} = 0{,}375 \leq 1$.
- **Interprétation.** Le magasin et la table de sortie ont largement le temps : la boîte A4 ne freinera pas la ligne.

Ce programme refait les contrôles. Remplacez les débits et les temps par les vôtres :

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

> **Piège classique** : écrire une machine dans la boîte.
>
> **Copie fautive.** Boîte A2 : « robot ».
>
> **Diagnostic.** Que devient le carton ? La boîte ne le dit pas. Le diagramme est une liste de pièces.
>
> **Correction.** Dans la boîte : « saisir et déplacer ». Sous la boîte : « robot et préhenseur ».

> **Piège n°2** : mettre un réglage du côté des entrées.
>
> **Copie fautive.** La recette du format arrive à gauche de A3.
>
> **Diagnostic.** L'activité transforme-t-elle la recette ? Non, elle la lit.
>
> **Correction.** Ce qui ressort inchangé va **en haut**.

> **Piège n°3** : perdre une flèche en descendant d'un niveau.
>
> **Copie fautive.** Le diagramme A0 montre 10 flèches au bord. Le A-0 en avait 11.
>
> **Diagnostic.** Cochez les codes un par un : O4, les pertes, a disparu.
>
> **Correction.** On la rajoute : elle servira à calculer la consommation d'air.

> **Piège n°4** : additionner les temps de deux boîtes qui travaillent en parallèle.
>
> **Copie fautive.** « A1 dure 2 s, A2 dure 1,85 s : il faut 3,85 s par carton. »
>
> **Diagnostic.** Le convoyeur amène le carton suivant **pendant** que le robot porte le premier.
>
> **Correction.** On additionne seulement les boîtes qui ont le **même support**.

> **Piège n°5** : oublier ce qui reste dans la machine.
>
> **Copie fautive.** « 8 400 cartons entrés, 8 320 sur palettes : 80 cartons perdus. »
>
> **Diagnostic.** Où est la palette commencée ?
>
> **Correction.** Entré = sorti + écarté + **encore dedans**. Il reste 25 cartons sur la palette en cours, donc 55 écartés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La boîte d'un lave-linge

**Difficulté : 1/5**

Voici huit éléments : linge sale, linge propre, lave-linge, programme choisi, électricité, bouton « marche », bruit, signal de fin.

1. Quel verbe et quelle matière écrire dans la boîte ?
2. Placer chaque élément à gauche, à droite, en haut ou en bas.
3. L'eau et la lessive : où les mettre ?

**Solution**

1. « Laver le linge ».

2. Les huit éléments :

| Côté | Éléments |
|---|---|
| gauche, entrée | linge sale |
| haut, contrôle | programme (C), électricité (W), bouton « marche » (E) |
| droite, sorties | linge propre, bruit, signal de fin |
| bas, support | lave-linge |

3. À **gauche** : elles ressortent changées, en eau sale. Il faut alors ajouter « eau sale » à droite.

## Exercice 2 — Où sont passés les cartons ?

**Difficulté : 2/5**

À la fin d'un poste de 7 h, l'automate annonce 8 400 cartons entrés et 208 palettes pleines de 40 cartons. Une palette en cours porte 25 cartons. La cellule était vide au début.

1. Écrire le bilan des cartons.
2. Combien de cartons ont été écartés ? Quelle part cela fait-il ?
3. Combien de palettes pleines sort-on par heure ?

**Solution**

1. Entrés = sur palettes pleines + sur la palette en cours + écartés.

2. $8\,400 - 208 \times 40 - 25 = 55$ cartons, soit $55/8\,400 \approx 0{,}65$ %.

3. $208/7 \approx 29{,}7$ palettes par heure, pour 30 demandées.

**À retenir.** Si quelqu'un compte les cartons écartés à la main et en trouve 40, il manque 15 cartons. Le bilan sert à cela : il dit qu'il faut chercher.

## Exercice 3 — Corriger un diagramme

**Difficulté : 2/5**

Un diagramme A0 de poste de peinture contient :

- **a.** une boîte « cabine de peinture » ;
- **b.** une boîte « sécher la pièce », avec « température du four » qui arrive à gauche ;
- **c.** une boîte « peindre la pièce », sans aucune flèche en bas ;
- **d.** neuf boîtes en tout.

1. Quelle règle chaque point oublie-t-il ?
2. Corriger chaque point.

**Solution**

| Point | Règle oubliée | Correction |
|---|---|---|
| a | un verbe dans la boîte (règle 1) | « peindre la pièce » ; la cabine passe en bas |
| b | un réglage va en haut (règle 1) | flèche « température du four » en haut, code R |
| c | qui fait le travail ? (règle 1) | ajouter le support : cabine et peintre |
| d | de 3 à 6 boîtes (règle 3) | regrouper, puis détailler au niveau suivant |

On voit que a et c parlaient de la même activité : après correction, il reste une seule boîte « peindre la pièce ».

## Exercice 4 — Détailler la boîte A2

**Difficulté : 3/5**

La boîte A2, « saisir et déplacer », se détaille en trois gestes :

| Geste | Temps |
|---|---|
| positionner le préhenseur (retour et descente) | 0,85 s |
| créer le vide et contrôler la prise | 0,15 s |
| transférer le carton (montée et aller) | 0,85 s |

Sur le A0, la boîte A2 reçoit le carton en butée, les contrôles C1 et C3, et le support « robot et préhenseur ». Elle rend le carton présenté, O2 (cartons écartés) et O4 (pertes).

1. Numéroter les trois boîtes.
2. Combien de flèches le bord du diagramme A2 doit-il porter ?
3. De quelle boîte sort la flèche O2 ?
4. Le robot fait aussi A3, en 0,35 s. Quelle marge garde-t-il à 24 cartons/min ?

**Solution**

1. A21, A22 et A23.

2. Les mêmes que la boîte A2 : $1 + 2 + 3 + 1 = 7$.

3. De **A22** : c'est en contrôlant la prise que l'on découvre un carton mal tenu.

4. $0{,}85 + 0{,}15 + 0{,}85 + 0{,}35 = 2{,}2$ s, pour $3\,600/1\,440 = 2{,}5$ s disponibles : 0,3 s de marge.

## Exercice 5 — Juger la proposition d'un stagiaire

**Difficulté : 4/5**

Demain, la ligne fera 24 cartons/min, avec 60 cartons par palette. Un stagiaire propose trois boîtes :

- **A1**, alimenter les cartons, par le convoyeur ;
- **A2**, saisir, déplacer, constituer la couche et poser les palettes vides, par le robot ;
- **A3**, évacuer les palettes pleines, par la table de sortie.

Le robot met 20 s pour poser une palette vide. Le bord du diagramme porte I1, I2, C1 à C4, O1, O2, O3 et M1.

1. Quelle flèche manque ?
2. Calculer le taux de charge du robot.
3. La proposition marcherait-elle aujourd'hui, à 20 cartons/min et 40 cartons par palette ?
4. Que répondre au stagiaire ?

**Solution**

1. On compte 10 flèches au lieu de 11 : **O4**, les pertes.

2. Les 20 s se partagent entre 60 cartons : $2{,}2 + 20/60 \approx 2{,}53$ s par carton, pour 2,5 s disponibles. Le taux vaut **101 %** : la ligne prend du retard.

3. Oui : $2{,}2 + 20/40 = 2{,}7$ s pour 3 s, soit 90 %.

4. « Ta solution économise un magasin, et elle marche aujourd'hui. Elle casse dans deux ans, au nouveau format. » On garde quatre boîtes : le magasin pose les palettes, et le robot reste à $2{,}2/2{,}5 = 88$ %.

**À retenir.** Une boîte avec quatre verbes cache souvent une machine trop chargée.

## Exercice 6 — Vingt minutes de panne à la filmeuse

**Difficulté : 4/5**

Après la cellule, la filmeuse traite une palette en 90 s. La table de sortie peut garder 4 palettes pleines. Aujourd'hui, la cellule sort 30 palettes par heure.

1. Calculer le taux de charge de la filmeuse.
2. Elle tombe en panne 20 min. Au bout de combien de temps la table est-elle pleine ?
3. Le cariste pose les palettes suivantes au sol. Combien de palettes attendent à la fin de la panne ?
4. La filmeuse repart à pleine vitesse. En combien de temps rattrape-t-elle le retard ?
5. Demain, la ligne est plus rapide en cartons. Le rattrapage sera-t-il plus long ?

**Solution**

1. La cellule sort une palette toutes les 120 s : $90/120 = 75$ %.

2. $4 \times 2 = 8$ min. Sans place au sol, la ligne 3 s'arrêterait au bout de 8 min.

3. En 20 min, il arrive $30 \times 20/60 = 10$ palettes.

4. La filmeuse peut faire $3\,600/90 = 40$ palettes par heure, et il en arrive 30. Elle rattrape $40 - 30 = 10$ palettes par heure : il faut **1 h**.

5. Non. Demain, on sort 24 palettes par heure, car chaque palette porte 60 cartons. Le retard serait de 8 palettes, rattrapé à raison de 16 par heure : **30 min**.

**À retenir.** Un taux de charge de 75 % semble confortable. Il faut pourtant trois fois la durée de la panne pour s'en remettre.

## Exercice 7 — Jusqu'où détailler ? (exercice pivot : suites géométriques)

**Difficulté : 5/5**

Le bureau des méthodes a 40 h pour tracer les diagrammes. Un diagramme demande 1 h 30. On suppose que chaque boîte se détaille en $r$ boîtes. Le diagramme A0 est le niveau 1.

1. Combien de diagrammes y a-t-il au niveau 1, au niveau 2 et au niveau 3 ?
2. Montrer que le nombre total de diagrammes jusqu'au niveau $p$ vaut :

$$S = \frac{r^p - 1}{r - 1}$$

3. Avec $r = 4$, calculer $S$ pour les niveaux 1 à 4.
4. Jusqu'à quel niveau peut-on aller en 40 h ?
5. On choisit de détailler **une seule** boîte par niveau. Combien de diagrammes pour aller au niveau 4 ?
6. Quelle boîte choisir chez AeroRive ?

**Rappel.** [Suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) : dans une suite géométrique, on passe d'un terme au suivant en multipliant toujours par le même nombre.

**Solution**

1. Un seul diagramme au niveau 1. Il a $r$ boîtes, donc $r$ diagrammes au niveau 2, puis $r^2$ au niveau 3.

2. On écrit la somme, puis la même multipliée par $r$ :

$$S = 1 + r + r^2 + \dots + r^{p-1}$$

$$\text{et} \quad r\,S = r + r^2 + \dots + r^{p-1} + r^p$$

   On soustrait : tous les termes du milieu s'annulent. Il reste $r\,S - S = r^p - 1$, donc $S(r - 1) = r^p - 1$. On divise par $r - 1$, qui n'est pas nul.

3. $S = 1$, puis 5, puis 21, puis 85.

4. 40 h donnent $40/1{,}5 \approx 26$ diagrammes. On s'arrête au **niveau 3** (21 diagrammes). Le niveau 4 demanderait 127 h.

5. **4 diagrammes**, un par niveau : 6 h de travail.

6. La boîte qui pose question. Ici, c'est A2 : le robot est chargé à 88 % demain. A1 et A4 ont de la marge, on ne les détaille pas.

**Décision.** On trace A-0, A0 et A2. Le reste attendra une vraie question.

Ce programme compte les diagrammes et les heures. Remplacez les valeurs par les vôtres :

```python run
BOXES_PER_DIAGRAM = 4
HOURS_PER_DIAGRAM = 1.5
BUDGET_H = 40

total = 0
for level in range(1, 5):
    total += BOXES_PER_DIAGRAM ** (level - 1)
    hours = total * HOURS_PER_DIAGRAM
    verdict = "possible" if hours <= BUDGET_H else "trop long"
    line = f"niveau {level}, total {total} : {hours:g} h, {verdict}"
    print(line.replace(".", ","))
```

![Exercice 7 : nombre total de diagrammes selon le niveau ; 1, 5, 21 puis 85 si l'on détaille tout, 1, 2, 3 puis 4 si l'on détaille une seule boîte ; le budget s'arrête à 26 diagrammes](img/sadt-ex-detail.svg)

**Sur le graphe.**

- **Barres orange.** Tout détailler : chaque niveau multiplie le travail par 4 environ.
- **Barres vertes.** Une seule boîte par niveau : un diagramme de plus à chaque fois.
- **Interprétation.** Le détail coûte cher quand on l'applique partout, et presque rien quand on sait ce que l'on cherche.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. De quel côté de la boîte dessine-t-on l'opérateur qui réalise l'activité ?
2. L'activité lit une recette sans la changer. De quel côté arrive la recette ?
3. Le diagramme A-0 porte 9 flèches. Combien le bord du diagramme A0 doit-il en porter ?
4. Il arrive 1 800 pièces par heure. De combien de secondes dispose-t-on par pièce ?
5. Un robot est chargé à 101 %. La ligne tient-elle la cadence ? Répondez par oui ou non et justifiez.

**Solution**

1. **En bas.** C'est le support. À revoir : [Règle 1](#regle-1-donner-un-role-a-chaque-cote-de-la-boite).
2. **En haut.** C'est un contrôle. À revoir : [Règle 1](#regle-1-donner-un-role-a-chaque-cote-de-la-boite).
3. **9.** Les flèches se conservent. À revoir : [Règle 4](#regle-4-retrouver-les-memes-fleches-a-chaque-niveau).
4. **2 s.** $3\,600/1\,800 = 2$. À revoir : [Règle 5](#regle-5-donner-un-temps-a-chaque-boite).
5. **Non.** Il lui faut plus de temps qu'il n'en a, et le retard grandit. À revoir : [Règle 5](#regle-5-donner-un-temps-a-chaque-boite).

## L'essentiel

- Une boîte = un verbe et une matière. La machine est dessous.
- À gauche ce qui est transformé, en haut ce qui commande, à droite ce qui sort, en bas qui travaille.
- Les flèches du bord se retrouvent à chaque niveau.
- Rien ne disparaît :
  - $\boldsymbol{Q_c = Q_p \times n_c + Q_r}$
- Chaque support doit suivre le rythme :
  - $\boldsymbol{\rho = \dfrac{t_b}{t_d} \leq 1}$
- Image mentale : une carte routière. On regarde le pays entier, puis on agrandit seulement la ville où l'on va. Les routes qui touchent le bord restent les mêmes.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Nommer une boîte | verbe à l'infinitif + matière | Règle 1 |
| Placer une flèche | transformé : gauche ; lu ou consommé comme énergie : haut ; résultat : droite ; qui travaille : bas | Règle 1 |
| Commencer une étude | une seule boîte, A-0, avec son but et son point de vue | Règle 2 |
| Détailler une boîte | de 3 à 6 boîtes, numérotées A1, puis A11 | Règle 3 |
| Vérifier un niveau | mêmes codes au bord que la boîte du dessus | Règle 4 |
| Chercher une perte | entré = sorti + écarté + encore dedans | Règle 4, piège 5 |
| Trouver la boîte trop chargée | temps du support ÷ (3 600 ÷ débit horaire) ; plus de 1 : trop chargé | Règle 5 |
| Calculer un rattrapage | retard ÷ (débit possible − débit d'arrivée) | Exercice 6 |
| Arrêter le détail | détailler seulement la boîte qui pose une question | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*Integration Definition for Function Modeling (IDEF0)*, FIPS 183, NIST, 1993 (PDF, en anglais)](https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub183.pdf) : quatre côtés, diagramme A-0, 3 à 6 boîtes. Publication retirée en 2008.

## Vidéos et liens

- [Vidéos : SADT, actigramme et diagramme A-0 (YouTube)](https://www.youtube.com/results?search_query=SADT+actigramme+A-0)
- [`IEEE Std 1320.1-1998`, langage de modélisation fonctionnelle IDEF0 (IEEE)](https://standards.ieee.org/ieee/1320.1/2003)
