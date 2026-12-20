---
id: Timmy-IND-ATE-DBLO-001
titre: Le diagramme de blocs : flux et interfaces
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, diagramme-de-blocs, chaine-energie, interfaces, sysml]
ordre: 4
resume: Le diagramme de blocs montre les constituants d'une solution et les flux de matière, d'énergie et d'information qui les relient. Chaque lien devient une interface à spécifier. On y lit les chaînes d'énergie et d'information de la cellule de palettisation, on fait le bilan de puissance par les rendements en série et l'on vérifie que l'air du générateur de vide tient dans le débit disponible.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : langage de modélisation des systèmes SysML, diagrammes de blocs ; normes françaises (NF) reprenant des normes européennes (EN), NF EN 1325 (vocabulaire du management par la valeur) et NF EN 17952 (analyse fonctionnelle)** · **Vient de** : [SADT (analyse fonctionnelle descendante) et IDEF0 (sa forme normalisée) : modéliser les activités](sadt-idef0.md) · **Sert à** : [Des fonctions techniques à l'AMDEC (analyse des modes de défaillance, de leurs effets et de leur criticité)](vers-amdec.md), [UML (langage de modélisation unifié) 2 par la pratique](../../informatique/uml/uml2-par-la-pratique.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » (apprentissage critique « Situer les éléments d'un système simple et leurs interactions, dans l'espace, dans le temps ») et niveau 2 « Proposer des solutions dans un cas complexe » ; ressources R1.04 « Ingénierie de construction mécanique » et R1.08 « Ingénierie des systèmes cyberphysiques » ; référentiel du métier : NF EN 1325 et NF EN 17952

**À la fin de ce cours, vous saurez :**

- reconnaître un flux de matière, d'énergie ou d'information (exercice 1) ;
- compter les liens et n'en oublier aucun (exercices 2 et 3) ;
- calculer la puissance à prendre au réseau (exercice 4) ;
- vérifier qu'il y a assez d'air comprimé (exercices 5 et 6) ;
- gagner du temps sur la mise sous vide (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : des constituants qui doivent se parler

AeroRive a retenu le robot polyarticulé du fil 1. Les cours précédents ont découpé ses fonctions techniques, puis ses activités avec l'analyse fonctionnelle descendante et sa forme normalisée. Il reste une question de câbleur et de tuyauteur : quels constituants échangent quoi ?

Le robot reçoit de l'énergie électrique. Le préhenseur reçoit de l'air comprimé. Le capteur du convoyeur prévient l'automate qu'un carton attend. Un oubli dans ces échanges coûte cher sur le chantier. Il manque un câble, le tuyau est trop petit, ou bien personne n'envoie le signal attendu.

Le **diagramme de blocs** dessine ces échanges. Chaque constituant y devient un bloc ; chaque échange, une flèche typée.

::: facile
La cellule compte **plusieurs machines**.
Ces machines **échangent** de l'énergie, des cartons et des signaux.
Le **diagramme de blocs** dessine ces échanges.
Chaque machine devient une **case**.
Chaque échange devient une **flèche**.
:::

## Bloc, flux, interface : les mots du diagramme

Pour lire un diagramme de blocs, il faut trois mots.

- **Bloc.** Un constituant de la solution, ou un groupe de constituants traité comme un tout : le robot, l'armoire électrique, le préhenseur.
- **Flux.** Ce qui circule d'un bloc à l'autre. Il est de trois natures : **matière** (cartons, palettes), **énergie** (électrique, pneumatique, mécanique) ou **information** (signal de capteur, ordre, recette).
- **Interface.** La frontière commune à deux blocs, là où passe un flux. On la spécifie comme un contrat : nature du flux, grandeur mesurée, valeur.

La **frontière du système** entoure tous les blocs étudiés. Les éléments du milieu extérieur restent dehors : le réseau 400 V, la ligne 3, le cariste. Une flèche qui traverse la frontière est une interface externe ; elle correspond à une fonction de service du fil 1.

::: facile
Un **bloc** est une machine ou une partie de machine.
Un **flux** est ce qui passe d'un bloc à l'autre.
Le flux transporte de la **matière**, de l'**énergie** ou de l'**information**.
L'**interface** est l'endroit où le flux passe.
La **frontière** sépare la cellule de ce qui l'entoure.
:::

## Du diagramme de blocs au langage SysML

Les bureaux d'études modélisent souvent leurs systèmes avec le langage de modélisation des systèmes (SysML), publié par l'Object Management Group (OMG). La version 1 étend le langage de modélisation unifié des informaticiens, UML. La version 2, publiée en 2025, a son propre noyau mais garde les blocs et leurs connexions.

SysML sépare deux vues qui correspondent à ce cours.

- **Diagramme de définition de blocs.** Il dit de quoi la cellule est faite : la cellule se compose d'un robot, d'un préhenseur, d'un convoyeur, et ainsi de suite.
- **Diagramme de blocs internes.** Il dit comment ces parties sont reliées : des ports sur chaque bloc et des connecteurs qui portent les flux.

Le diagramme de blocs de ce cours est un diagramme de blocs internes dessiné à la main. Le cours [UML 2 par la pratique](../../informatique/uml/uml2-par-la-pratique.md) présente les diagrammes de classes et de composants, très proches de ces deux vues.

::: facile
Les ingénieurs utilisent un **langage de dessin** commun pour les systèmes.
Un premier dessin dit **de quoi** la cellule est faite.
Un second dessin dit **comment** les parties sont reliées.
Ce cours dessine le **second**.
:::

## Quand ce diagramme aide, quand il gêne

| Situation | Le diagramme de blocs… | Quoi faire |
|---|---|---|
| Plusieurs fournisseurs livrent chacun une partie | **aide** : chaque lien dit qui apporte quoi | écrire un responsable par lien |
| On cherche une panne | **aide** : on suit le flux d'un bloc à l'autre | contrôler à l'entrée, puis à la sortie de chaque bloc |
| On veut expliquer l'ordre des gestes | **gêne** : il ne montre pas le temps | tracer une frise, vue dans le [cours FAST](diagramme-fast.md) |
| On veut câbler | **gêne** : il ne donne ni les bornes ni les sections | passer au schéma électrique |

::: facile
Ce diagramme montre qui est relié à qui.
Il aide à trouver une **panne**.
Il ne remplace pas le plan de câblage.
:::

# Les règles et les outils

## Règle 1 : tracer la frontière, les blocs et les flux

Cette règle évite le câble ou le tuyau que personne n'a prévu. On trace d'abord un cadre en pointillé : la frontière. On y place les blocs, puis on dessine chaque flux d'un bloc à l'autre. Le code des traits est le même dans tout le cours.

- **Flux de matière.** Trait vert épais. Il suit le trajet de la matière d'œuvre, ici le carton, de la ligne 3 à la palette.
- **Flux d'énergie.** Trait orange continu, avec la forme d'énergie écrite dessus : « 400 V », « 6 bar », « mouvement ».
- **Flux d'information.** Trait bleu pointillé. Une flèche à deux pointes signale un échange dans les deux sens.

Entre $n$ blocs, le nombre de paires possibles $N_p$ vaut :

$$N_p = \frac{n(n - 1)}{2}$$

Chaque bloc peut s'apparier avec les $n - 1$ autres, ce qui donne $n(n - 1)$ couples ordonnés. Chaque paire y figure deux fois, d'où la division par 2. Puis on examine chaque paire, une à une. Les deux blocs échangent-ils un flux ? On a déjà fait ce travail sur les éléments du milieu extérieur dans le [diagramme pieuvre](../fil-1-analyse-besoin/milieu-exterieur-pieuvre.md).

Les 9 blocs ne recopient pas les 9 constituants de l'[analyse interne](analyse-fonctionnelle-interne.md). Les deux postes, le magasin et la table de sortie forment ici la zone palettes. L'armoire électrique et l'unité d'air apparaissent, car elles portent l'énergie.

**Ce que cela représente.**

- **Données.** La cellule compte $n = 9$ blocs : sécurité, pupitre, automate, armoire, robot, unité d'air, convoyeur, préhenseur, zone palettes.
- **Méthode.** On applique la formule des paires : $N_p = \dfrac{9 \times 8}{2}$.
- **Résultat.** $N_p = 36$ paires à examiner une à une.
- **Interprétation.** Le diagramme de la cellule n'en relie que 16 : un tableau des 36 paires évite d'oublier un lien.

![Diagramme de blocs de la cellule robotisée : 9 blocs dans la frontière (sécurité, pupitre, automate programmable, armoire électrique, robot 4 axes, unité d'air, convoyeur d'accumulation, préhenseur à ventouses, zone palettes) ; 16 liens internes et 6 liens qui traversent la frontière, soit 22 interfaces : 8 flux d'énergie en orange, 5 flux de matière en vert épais, 9 flux d'information en bleu pointillé](img/bloc-cellule.svg)

**Sur le schéma.**

- **Cadre gris en pointillé.** La frontière : 9 blocs dedans. Dehors : le réseau, la ligne 3, l'opérateur, l'air, le cariste et la filmeuse.
- **Traits orange.** Les 8 flux d'énergie : le courant, l'air à 6 bar et le mouvement du bras.
- **Traits verts épais.** Les 5 flux de matière : les cartons, puis les palettes.
- **Pointillés bleus.** Les 9 flux d'information, presque tous reliés à l'automate. Un petit arc marque un croisement sans connexion.
- **Interprétation.** Si l'automate s'arrête, presque tous les pointillés se taisent. Le vert montre le chemin du carton.

## Règle 2 : lire la chaîne d'énergie et la chaîne d'information

Cette règle évite de chercher dans le moteur une panne qui vient du capteur. Dans un système automatisé, les blocs se rangent en deux chaînes, déjà rencontrées en sciences de l'ingénieur au lycée et dans le cours [Formes d'énergie, conversions et chaîne d'énergie](../../physique/fil-3-energie-puissance/energies-conversions.md). La **chaîne d'énergie** fait le travail ; la **chaîne d'information** la commande. Chaque maillon porte un verbe.

- **Chaîne d'énergie.** Alimenter, distribuer, convertir, transmettre, agir sur la matière d'œuvre.
- **Chaîne d'information.** Acquérir l'état du système, traiter, communiquer les ordres et les messages.

L'automate programmable industriel (API) est le cœur de la chaîne d'information. Ses ordres arrivent aux blocs « distribuer » de chaque chaîne d'énergie : variateurs pour les moteurs, distributeur pour l'air.

![Chaîne d'information et chaînes d'énergie de la cellule de palettisation : acquérir (capteur de présence carton, vacuostat, barrière immatérielle), traiter (automate programmable), communiquer (pupitre, liaison vers le robot) ; chaîne électrique du robot, 400 V, variateurs, servomoteurs, réducteurs, bras ; chaîne pneumatique du préhenseur, air 6 bar, distributeur, générateur de vide à effet Venturi, tuyaux, ventouses ; matière d'œuvre : le carton passe du convoyeur à la palette](img/bloc-chaines.svg)

**Sur le schéma.**

- **Cases bleues.** La chaîne d'information : capteur de présence carton, vacuostat et barrière immatérielle, puis l'automate, puis le pupitre et la liaison vers le robot.
- **Première rangée orange.** La chaîne électrique du robot : du réseau 400 V aux variateurs, aux servomoteurs, aux réducteurs, puis au bras.
- **Seconde rangée orange.** La chaîne pneumatique : l'air à 6 bar passe par le distributeur, puis le générateur de vide à effet Venturi crée le vide des ventouses.
- **Trait vert.** La matière d'œuvre : le carton arrêté en butée finit déposé sur la palette.
- **Pointillés bleus.** Les ordres descendent vers les deux blocs « distribuer » ; les comptes rendus remontent vers « acquérir ».
- **Interprétation.** Les deux chaînes d'énergie agissent ensemble sur le même carton : le bras le déplace, les ventouses le tiennent.

## Règle 3 : écrire une fiche pour chaque lien

Cette règle évite deux pièces qui ne se branchent pas l'une sur l'autre. Un lien du diagramme n'est pas fini tant qu'il n'a pas sa fiche. Cette fiche donne trois renseignements.

- **Nature.** Matière, énergie électrique, énergie pneumatique, énergie mécanique ou information.
- **Grandeur.** Ce que l'on mesure : tension, pression, débit, masse, signal.
- **Valeur.** Le nombre et son unité, tiré du cahier des charges ou du constituant choisi.

Le normolitre (NL) est un litre d'air ramené aux conditions normales de pression et de température. Les fournisseurs d'air comprimé l'utilisent pour comparer des débits pris à des pressions différentes.

| Interface | Nature | Grandeur | Valeur |
|---|---|---|---|
| réseau → armoire | énergie électrique | tension | 400 V triphasé |
| réseau d'air → unité d'air | énergie pneumatique | pression | 6 bar |
| unité d'air → préhenseur | énergie pneumatique | débit pendant la prise | 160 NL/min |
| robot → préhenseur | énergie mécanique | charge sur la bride | 40 kg au plus |
| convoyeur → préhenseur | matière | masse du carton | 12 kg aujourd'hui, 8 kg demain |
| préhenseur → automate | information | signal « vide atteint » | tout-ou-rien, 24 V |

Le nombre d'interfaces $N_i$ est la somme des liens internes $N_{\text{int}}$ et des liens qui traversent la frontière $N_{\text{ext}}$ :

$$N_i = N_{\text{int}} + N_{\text{ext}}$$

**Ce que cela représente.**

- **Données.** Le préhenseur pèse $m_g = 15$ kg ; il porte un carton de $m_c = 12$ kg ; le robot accepte une charge utile $Q = 40$ kg.
- **Méthode.** La masse portée par la bride est la somme des deux : $m_p = m_g + m_c = 15 + 12$.
- **Résultat.** $m_p = 27$ kg, et $m_p \leq Q$ car $27 \leq 40$.
- **Interprétation.** L'interface « robot → préhenseur » est respectée, avec 13 kg de réserve. Avec le carton de 8 kg de demain, la réserve grandit encore.

## Règle 4 : multiplier les rendements

Cette règle évite une alimentation trop faible et une armoire qui surchauffe. Chaque bloc d'une chaîne d'énergie perd une partie de la puissance qu'il reçoit.

Son **rendement** $\eta$ est le rapport de la puissance qu'il fournit à la puissance qu'il absorbe. Or chaque bloc reçoit ce que le précédent lui fournit, et le cours [Puissance, couple et rendement d'une chaîne](../../physique/fil-3-energie-puissance/puissance-rendement.md) en tire la règle : les rendements se multiplient.

$$\eta = \eta_1 \times \eta_2 \times \cdots \times \eta_k$$

La puissance à prendre au réseau, la **puissance absorbée** $P_a$, se déduit de la puissance utile $P_u$ demandée au dernier bloc :

$$P_a = \frac{P_u}{\eta}$$

![Bilan de puissance de la chaîne d'énergie du robot : puissance absorbée 2,45 kW, 2,35 kW après les variateurs (rendement 0,96), 2,12 kW après les servomoteurs (0,90), 1,80 kW utiles après les réducteurs (0,85) ; rendement global 0,734 ; pertes 0,10, 0,24 et 0,32 kW](img/bloc-rendement.svg)

**Sur le graphe.**

- **Barre orange de gauche.** La puissance absorbée, 2,45 kW, prise au réseau par l'armoire.
- **Rectangles rouges en pointillé.** Les pertes de chaque bloc : 0,10 kW dans les variateurs, 0,24 kW dans les servomoteurs, 0,32 kW dans les réducteurs.
- **Barre verte.** La puissance utile au bras, 1,80 kW, en moyenne sur le cycle.
- **Arrondis.** Les trois pertes arrondies totalisent 0,66 kW ; la perte exacte, $2{,}451 - 1{,}800 \approx 0{,}651$ kW, s'arrondit à 0,65 kW.
- **Interprétation.** Les réducteurs perdent le plus. Un meilleur rendement y rapporte donc davantage.

**Ce que cela représente.**

- **Données.** À 24 cartons par minute, le fournisseur annonce $P_u = 1{,}8$ kW en moyenne ; $\eta_1 = 0{,}96$ (variateurs), $\eta_2 = 0{,}90$ (servomoteurs), $\eta_3 = 0{,}85$ (réducteurs).
- **Méthode.** On multiplie les rendements, puis on divise : $\eta = 0{,}96 \times 0{,}90 \times 0{,}85 \approx 0{,}734$ et $P_a = \dfrac{1{,}8}{0{,}7344}$.
- **Résultat.** $P_a \approx 2{,}45$ kW, dont $2{,}45 - 1{,}80 = 0{,}65$ kW de pertes.
- **Interprétation.** Plus d'un quart de la puissance prise au réseau, $\dfrac{P_a - P_u}{P_a} = 1 - \eta \approx 26{,}6\,\%$, chauffe la chaîne : l'armoire doit évacuer cette chaleur.

## Règle 5 : calculer l'air en débit moyen

Cette règle évite d'acheter un compresseur inutile, ou d'en manquer. Le générateur de vide à effet Venturi consomme de l'air comprimé tant que le distributeur l'alimente.

Son débit $q_v$ est donné en normolitres par minute. Il ne fonctionne qu'une partie du cycle, pendant la durée $t_v$, en secondes. Le débit compte par minute, la durée en secondes : on divise par 60. Le volume d'air par cycle vaut :

$$V_c = \frac{q_v \times t_v}{60}$$

Le débit moyen $q_m$ demandé au réseau d'air s'obtient en multipliant par le nombre de cycles par minute $c_c$, égal à la cadence des cartons :

$$q_m = c_c \times V_c$$

On compare $q_m$ au débit que le compresseur peut encore fournir.

La durée $t_v$ se lit sur le cycle du robot, chiffré dans la [technique d'analyse fonctionnelle et systématique (FAST)](diagramme-fast.md). Du contact à la dépose, on compte 0,15 s de mise sous vide et 0,25 s de montée. S'y ajoutent 0,60 s d'aller et 0,25 s de descente, soit 1,25 s.

Le pré-vide commence plus tôt. Il démarre 0,35 s avant le contact, à la fin du retour, et couvre la descente.

**Ce que cela représente.**

- **Données.** $q_v = 160$ NL/min, $t_v = 1{,}6$ s par cycle (0,35 s de pré-vide à l'approche, puis 1,25 s du contact à la dépose), $c_c = 20$ cartons/min aujourd'hui.
- **Méthode.** On calcule le volume par cycle, puis le débit moyen : $V_c = \dfrac{160 \times 1{,}6}{60} \approx 4{,}27$ NL et $q_m = 20 \times 4{,}267$.
- **Résultat.** $q_m \approx 85{,}3$ NL/min, soit $85{,}3 \times 60 = 5\,120$ NL par heure.
- **Interprétation.** Le compresseur de l'atelier dispose encore de 100 NL/min : aujourd'hui, le besoin de la cellule est couvert, avec 14,7 NL/min de réserve.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| Bloc | constituant, ou groupe de constituants, de la solution | robot 4 axes, unité d'air |
| Flux | ce qui circule entre deux blocs : matière, énergie, information | carton, 400 V, « vide atteint » |
| Interface | lien entre deux blocs, spécifié par nature, grandeur, valeur | unité d'air → préhenseur : 160 NL/min |
| Frontière | cadre qui sépare le système de son milieu extérieur | enceinte de la cellule |
| Chaîne d'énergie | alimenter, distribuer, convertir, transmettre, agir | 400 V → variateurs → servomoteurs → réducteurs → bras |
| Chaîne d'information | acquérir, traiter, communiquer | capteurs → automate → robot et pupitre |
| $N_p = n(n - 1)/2$ | nombre de paires de blocs à examiner | 36 paires pour 9 blocs |
| $N_i = N_{\text{int}} + N_{\text{ext}}$ | nombre d'interfaces | 16 + 6 = 22 |
| $m_p = m_g + m_c \leq Q$ | masse portée par la bride (préhenseur et carton) face à la charge utile | 15 + 12 = 27 kg, sous 40 kg |
| $\eta = \eta_1 \times \eta_2 \times \cdots$ | rendement d'une chaîne en série | $0{,}96 \times 0{,}90 \times 0{,}85 \approx 0{,}734$ |
| $P_a = P_u / \eta$ | puissance absorbée | 2,45 kW pour 1,8 kW utiles |
| $q_m = c_c \times q_v \times t_v / 60$ | débit d'air moyen du générateur de vide | 85,3 NL/min aujourd'hui |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonctions techniques<br/>de la solution"] --> B["Diagramme FAST<br/>fonctions et solutions"]
    B --> C["SADT et IDEF0<br/>activités"]
    C --> D["Diagramme de blocs<br/>flux et interfaces"]
    D --> E["Vers l'AMDEC<br/>défaillances"]
    D --> F["SysML<br/>blocs internes"]
```

Le diagramme de blocs reprend les constituants nommés dans le diagramme FAST et les activités du modèle IDEF0 (Integration Definition for Function Modeling). Il ajoute ce qui leur manquait : les liens physiques entre constituants, chiffrés.

Ces liens servent au cours suivant. L'AMDEC examine chaque bloc et chaque interface : que se passe-t-il si le vide n'est pas atteint ? Les blocs en série se traitent comme les rendements : leurs fiabilités se multiplient, comme le montre le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md).

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Conception de la cellule**. Il reçoit l'événement `Décomposition d'activités équilibrée`. Il transmet `Baseline d'interfaces` : la liste de référence des liens, avec leur nature, leur valeur et leur responsable.

# Exemple travaillé

Le bureau des méthodes prépare la commande de la cellule. Il spécifie trois interfaces critiques au rythme d'aujourd'hui, 20 cartons par minute.

**Étape 1, choisir les interfaces.** On retient les trois liens dont dépend la prise du carton : armoire → robot (énergie électrique), unité d'air → préhenseur (énergie pneumatique), robot → préhenseur (énergie mécanique).

**Étape 2, charge sur la bride.** La règle 3 donne $m_p = m_g + m_c = 15 + 12 = 27$ kg, sous les 40 kg de charge utile.

**Étape 3, puissance électrique.** À 20 cartons par minute, le fournisseur annonce 1,5 kW utiles en moyenne. Le rendement de la chaîne reste 0,734 (règle 4) :

$$P_a = \frac{1{,}5}{0{,}7344} \approx 2{,}04\ \text{kW}$$

**Étape 4, air du préhenseur.** La règle 5 donne $q_m \approx 85{,}3$ NL/min, pour 100 NL/min disponibles.

**Ce que cela représente.**

- **Données.** $q_m = 85{,}3$ NL/min demandés ; $q_d = 100$ NL/min disponibles.
- **Méthode.** On calcule la réserve : $q_d - q_m = 100 - 85{,}3$.
- **Résultat.** La réserve vaut $14{,}7$ NL/min, soit $\dfrac{14{,}7}{100} \approx 14{,}7\,\%$ du disponible.
- **Interprétation.** Les trois interfaces tiennent aujourd'hui. La réserve d'air reste faible : il faudra vérifier le passage à 24 cartons par minute.

Ce programme refait le calcul. Remplacez la cadence, les rendements et les débits par les vôtres :

```python run
GRIPPER_MASS_KG = 15
CARTON_MASS_KG = 12
PAYLOAD_KG = 40
USEFUL_POWER_KW = 1.5
DRIVE_EFF, MOTOR_EFF, GEAR_EFF = 0.96, 0.90, 0.85
VENTURI_FLOW_NL_PER_MIN = 160    # while the valve feeds it
FEED_TIME_S = 1.6
CARTONS_PER_MINUTE = 20
AVAILABLE_FLOW_NL_PER_MIN = 100
SECONDS_PER_MINUTE = 60
PERCENT = 100

def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")

carried_mass = GRIPPER_MASS_KG + CARTON_MASS_KG
efficiency = DRIVE_EFF * MOTOR_EFF * GEAR_EFF
absorbed_power = USEFUL_POWER_KW / efficiency
volume_per_cycle = VENTURI_FLOW_NL_PER_MIN * FEED_TIME_S / SECONDS_PER_MINUTE
mean_flow = CARTONS_PER_MINUTE * volume_per_cycle
reserve = AVAILABLE_FLOW_NL_PER_MIN - mean_flow
reserve_percent = PERCENT * reserve / AVAILABLE_FLOW_NL_PER_MIN

print(f"Charge sur la bride : {carried_mass} kg (maximum {PAYLOAD_KG} kg)")
print(f"Rendement : {fr(efficiency, 4)}, puissance absorbée : {fr(absorbed_power)} kW")
print(f"Air : {fr(mean_flow, 1)} NL/min, réserve : {fr(reserve, 1)} NL/min")
print(f"Réserve : {fr(reserve_percent, 1)} % du débit disponible")
```

# Pièges classiques

> **Piège classique** : tracer un trait sans dire ce qui passe dedans.
>
> **Copie fautive.** Un trait noir relie l'unité d'air au préhenseur.
>
> **Diagnostic.** Quelle pression ? Quel débit ? Le fournisseur choisira au hasard.
>
> **Correction.** Trait orange, étiquette « 6 bar, 160 NL/min pendant la prise ».

> **Piège n°2** : oublier ce qui traverse la frontière.
>
> **Copie fautive.** Les 16 liens internes sont dessinés. L'arrivée d'air de l'atelier manque.
>
> **Diagnostic.** D'où vient l'air ? Personne n'a vérifié que l'atelier en a assez.
>
> **Correction.** On reprend les fonctions de service une par une : chacune qui fait entrer ou sortir quelque chose a sa flèche.

> **Piège n°3** : vérifier seulement aujourd'hui.
>
> **Copie fautive.** « 85 NL/min demandés, 100 disponibles : c'est bon. »
>
> **Diagnostic.** Et à 24 cartons/min ? Il faut 102,4 NL/min.
>
> **Correction.** On refait chaque bilan pour chaque format, et l'on garde le pire.

> **Piège n°4** : multiplier la puissance par le rendement dans le mauvais sens.
>
> **Copie fautive.** « Puissance prise au réseau : $1{,}8 \times 0{,}734 = 1{,}32$ kW. »
>
> **Diagnostic.** La machine rendrait plus qu'elle ne reçoit. C'est impossible.
>
> **Correction.** On **divise** : $1{,}8/0{,}734 \approx 2{,}45$ kW. La puissance absorbée est toujours la plus grande.

> **Piège n°5** : faire la moyenne des rendements.
>
> **Copie fautive.** « 0,96, 0,90 et 0,85 : la moyenne est 0,90. »
>
> **Diagnostic.** Chaque bloc perd une part de ce que le précédent lui laisse. Les pertes s'ajoutent.
>
> **Correction.** On multiplie : 0,734. Un rendement global est toujours plus petit que le plus mauvais des blocs.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les flux d'un vélo électrique

**Difficulté : 1/5**

Voici sept liens d'un vélo à assistance électrique :

- **a.** batterie → moteur ;
- **b.** capteur de pédalage → contrôleur ;
- **c.** pédales → chaîne ;
- **d.** contrôleur → moteur, « aide niveau 2 » ;
- **e.** prise de courant → batterie ;
- **f.** contrôleur → écran, « charge 60 % » ;
- **g.** moteur → roue.

1. Dire la nature de chaque lien : matière, énergie ou information.
2. Quels liens traversent la frontière du vélo ?
3. Dans quel ordre l'énergie passe-t-elle de la prise à la roue ?

**Solution**

1. Énergie : a, c, e et g. Information : b, d et f. Aucun flux de matière : un vélo ne transforme pas de matière, il transporte une personne.

2. Le lien **e** seulement. Le cycliste n'est pas dans la liste, mais il pousse sur les pédales et lit l'écran : deux autres liens à ajouter.

3. Prise, batterie, moteur, roue. On retrouve les verbes de la règle 2 : alimenter, convertir, agir.

## Exercice 2 — Les liens du circuit de vide

**Difficulté : 2/5**

Le circuit de vide compte quatre blocs : le distributeur, le générateur de vide, les ventouses et le vacuostat. Le vacuostat est branché du côté des ventouses.

1. Combien de paires de blocs faut-il examiner ?
2. Citer les liens internes, puis les liens qui sortent du circuit.
3. Combien d'interfaces faut-il décrire ?

**Solution**

1. $\dfrac{4 \times 3}{2} = 6$ paires.

2. Les liens :

| Lien | Nature | Place |
|---|---|---|
| distributeur → générateur | énergie, air à 6 bar | interne |
| générateur → ventouses | énergie, vide | interne |
| ventouses → vacuostat | information, niveau de vide | interne |
| réseau d'air → distributeur | énergie | frontière |
| automate → distributeur | information, ordre | frontière |
| vacuostat → automate | information, « vide atteint » | frontière |
| ventouses ↔ carton | matière | frontière |

3. $3 + 4 = 7$ interfaces.

**À retenir.** Un petit circuit a plus de liens avec l'extérieur qu'à l'intérieur. C'est là que les fournisseurs se renvoient la balle.

## Exercice 3 — Compléter les fiches de liens

**Difficulté : 2/5**

Le dossier du fournisseur contient ces quatre lignes :

| Lien | Nature | Valeur |
|---|---|---|
| armoire → convoyeur | énergie | 400 V |
| unité d'air → préhenseur | énergie | air comprimé |
| robot → préhenseur | mouvement | 40 kg |
| automate → pupitre | information | à voir |

1. Quelles lignes ne permettent pas de commander ou de câbler ?
2. Poser une question au fournisseur pour chacune.
3. Le préhenseur pèse 15 kg et le carton 12 kg. La troisième ligne est-elle respectée ?

**Solution**

1. La deuxième n'a ni pression ni débit. La quatrième ne dit rien.

2. « Quelle pression et quel débit faut-il au préhenseur pendant la prise ? » et « Quels messages le pupitre affiche-t-il, et par quelle liaison ? »

3. Oui : $15 + 12 = 27$ kg, sous 40 kg. On ajoute « au plus » dans la fiche, sinon 40 kg ressemble à la masse réelle.

**À retenir.** « À voir » n'est pas une valeur. Si l'on ne sait pas encore, on écrit qui répond et pour quelle date.

## Exercice 4 — Changer le réducteur du convoyeur

**Difficulté : 3/5**

Le convoyeur tourne 3 080 h par an. Ses rouleaux demandent 0,25 kW. Sa chaîne d'énergie compte quatre blocs :

| Bloc | Rendement |
|---|---|
| variateur | 0,97 |
| moteur | 0,80 |
| réducteur à roue et vis | 0,65 |
| transmission par chaîne | 0,95 |

1. Calculer le rendement global et la puissance prise au réseau.
2. On peut monter un réducteur à engrenages de rendement 0,95. Quelle est la nouvelle puissance ?
3. Combien d'énergie gagne-t-on par an ?
4. Le kilowattheure coûte 0,15 € et le réducteur 300 € de plus. En combien de temps est-il remboursé ?

**Solution**

1. $\eta = 0{,}97 \times 0{,}80 \times 0{,}65 \times 0{,}95 \approx 0{,}479$, donc $P_a = 0{,}25/0{,}479 \approx 0{,}522$ kW.

2. $\eta' = 0{,}97 \times 0{,}80 \times 0{,}95 \times 0{,}95 \approx 0{,}700$, donc $P_a' \approx 0{,}357$ kW.

3. $(0{,}5217 - 0{,}3570) \times 3\,080 \approx 507$ kWh.

4. $507 \times 0{,}15 \approx 76$ € par an, donc $300/76 \approx 3{,}9$ ans.

**Attention.** À l'achat, le choix est bon. Remplacer un réducteur qui marche, avec le démontage et l'arrêt, le serait beaucoup moins.

## Exercice 5 — L'air à 24 cartons par minute

**Difficulté : 4/5**

AeroRive passera à 24 cartons/min, soit 2,5 s par carton. Le robot met 2,2 s. Le générateur de vide consomme 160 NL/min, pendant 1,6 s par cycle. Le compresseur peut encore fournir 100 NL/min.

Le fournisseur propose de supprimer le **pré-vide** : les 0,35 s d'aspiration avant le contact. Le vide met alors 0,30 s à s'établir, au lieu de 0,15 s.

1. Calculer le débit d'air moyen avec le pré-vide.
2. Calculer la nouvelle durée d'aspiration, puis le nouveau débit.
3. Le cycle du robot tient-il encore dans 2,5 s ?
4. Faut-il acheter un compresseur plus gros ?

**Solution**

1. $24 \times \dfrac{160 \times 1{,}6}{60} = 102{,}4$ NL/min : il manque 2,4 NL/min.

2. On retire 0,35 s et l'on ajoute 0,15 s d'attente : 1,4 s. Le débit tombe à $24 \times \dfrac{160 \times 1{,}4}{60} = 89{,}6$ NL/min.

3. $2{,}2 + 0{,}15 = 2{,}35$ s : oui, il reste 0,15 s.

4. **Non**, pas pour cette raison. On accepte la proposition. Mais la marge de temps est divisée par deux : l'exercice 7 cherche mieux.

![Débit d'air moyen du générateur de vide comparé au débit disponible de 100 NL/min : 85,3 NL/min aujourd'hui (20 cartons/min, alimentation 1,6 s par cycle), 102,4 NL/min demain (24 cartons/min, 1,6 s), 89,6 NL/min demain sans pré-vide (24 cartons/min, 1,4 s)](img/bloc-air.svg)

**Sur le graphe.**

- **Droite violette.** Le débit disponible, 100 NL/min.
- **Barre rouge.** Demain, avec le pré-vide : elle dépasse.
- **Interprétation.** Changer un instant d'ouverture suffit, sans acheter de machine.

## Exercice 6 — Chercher les fuites avant d'acheter

**Difficulté : 4/5**

Un soir, toutes les machines sont arrêtées et le compresseur est coupé. Le réservoir et les tuyaux contiennent 500 L. La pression passe pourtant de 7 à 6 bar en 12 min.

1. Combien d'air s'est échappé, en normolitres ? On prend une pression atmosphérique de 1 bar et une température constante.
2. Quel est le débit de fuite ?
3. Le réseau reste sous pression toute l'année, 8 760 h. Le compresseur consomme 0,12 kWh par mètre cube d'air. Combien coûtent les fuites, à 0,15 € le kilowattheure ?
4. On répare la moitié des fuites. L'air suffit-il à 24 cartons/min, en gardant le pré-vide ?

**Solution**

1. À température constante, un litre à 1 bar de plus contient un normolitre de plus. On a donc perdu $500 \times (7 - 6) = 500$ NL.

2. $500/12 \approx 41{,}7$ NL/min.

3. $41{,}7 \times 60 \times 8\,760 \approx 21{,}9$ millions de NL, soit 21 900 m³. Cela fait environ 2 630 kWh et **394 € par an**.

4. On récupère $41{,}7/2 \approx 20{,}8$ NL/min. Le disponible passe à 120,8 NL/min, pour 102,4 demandés : **oui**.

**À retenir.** Une petite fuite qui siffle jour et nuit consomme autant qu'une machine. Cet essai du soir ne demande qu'un manomètre et une montre.

## Exercice 7 — Rapprocher le générateur de vide (exercice pivot : exponentielle et logarithme)

**Difficulté : 5/5**

Sans pré-vide, la dépression monte vite, puis de plus en plus lentement. On la note :

$$p(t) = p_m \left(1 - e^{-t/\tau}\right)$$

La dépression finale vaut $p_m = 0{,}6$ bar. Le temps $\tau$ est proportionnel au volume d'air à vider. Le vacuostat donne le signal à $p_s = 0{,}5$ bar, atteint en 0,30 s.

1. Exprimer l'instant $t_s$ du signal en fonction de $\tau$, $p_m$ et $p_s$.
2. Calculer $\tau$.
3. Aujourd'hui, le générateur est à 1,5 m des ventouses, par un tuyau de 8 mm de diamètre intérieur. Ventouses et raccords contiennent 30 mL. Calculer le volume à vider.
4. On rapproche le générateur à 0,5 m. Calculer le nouveau volume, puis le nouvel instant du signal.
5. Que deviennent le cycle et le débit d'air de l'exercice 5 ?
6. Un technicien règle le vacuostat à 0,58 bar « pour plus de sécurité », sans rapprocher le générateur. Que se passe-t-il ?

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : $\ln$ défait l'exponentielle, donc $\ln(e^x) = x$.

**Solution**

1. On écrit $p(t_s) = p_s$, puis on isole l'exponentielle :

$$e^{-t_s/\tau} = 1 - \frac{p_s}{p_m} = \frac{p_m - p_s}{p_m}$$

   On prend le logarithme des deux membres, puis on change les signes :

$$t_s = \tau \ln\left(\frac{p_m}{p_m - p_s}\right)$$

2. $\tau = 0{,}30/\ln(6) \approx 0{,}167$ s.

3. La section du tuyau vaut $\pi \times 4^2 \approx 50{,}3$ mm², soit 50,3 mL par mètre. Le volume est $1{,}5 \times 50{,}3 + 30 \approx 105$ mL.

4. $0{,}5 \times 50{,}3 + 30 \approx 55$ mL. Le temps $\tau$ est multiplié par $55/105 \approx 0{,}52$, donc $t_s$ aussi : $0{,}30 \times 0{,}52 \approx 0{,}16$ s.

5. Le signal arrive 0,14 s plus tôt. Le cycle revient à $2{,}35 - 0{,}14 = 2{,}21$ s. L'aspiration dure 1,26 s, et le débit tombe à environ 80 NL/min.

6. $\ln(0{,}6/0{,}02) = \ln(30) \approx 3{,}40$, donc $t_s \approx 0{,}57$ s. Le cycle passe à $2{,}2 + 0{,}57 - 0{,}15 = 2{,}62$ s : la cadence est perdue.

**Décision.** On monte le générateur près des ventouses, sur le préhenseur. On gagne sur les deux tableaux, le temps et l'air, pour un mètre de tuyau en moins. On garde le seuil à 0,5 bar.

Ce programme donne l'instant du signal. Remplacez la longueur et le seuil par les vôtres :

```python run
from math import log, pi

P_MAX = 0.6
TAU_PER_ML = 0.30 / log(6) / (1.5 * pi * 16 + 30)

def signal_time(length_m, threshold_bar):
    """Instant où le vacuostat donne le signal, en secondes."""
    volume_ml = length_m * pi * 4**2 + 30
    return TAU_PER_ML * volume_ml * log(P_MAX / (P_MAX - threshold_bar))

for length, threshold in ((1.5, 0.5), (0.5, 0.5), (1.5, 0.58)):
    time = signal_time(length, threshold)
    cycle = 2.2 + time - 0.15
    line = f"{length} m, {threshold} bar : {time:.2f} s, cycle {cycle:.2f} s"
    print(line.replace(".", ","))
```

![Exercice 7 : dépression en fonction du temps ; avec 1,5 m de tuyau, le seuil de 0,5 bar est atteint à 0,30 s ; avec 0,5 m, à 0,16 s](img/bloc-ex-vide.svg)

**Sur le graphe.**

- **Courbes.** Elles montent vite, puis s'aplatissent sous 0,6 bar sans l'atteindre.
- **Ligne rouge.** Le seuil du vacuostat. Le temps se lit à chaque croisement.
- **Interprétation.** Plus le seuil est près de 0,6 bar, plus l'attente s'allonge. Moins il y a d'air à vider, plus elle raccourcit.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un capteur prévient l'automate qu'un carton est là. Est-ce un flux de matière, d'énergie ou d'information ?
2. Un système compte 5 blocs. Combien de paires faut-il examiner ?
3. Quels sont les trois renseignements d'une fiche de lien ?
4. Deux blocs en série ont pour rendements 0,9 et 0,8. Que vaut le rendement de l'ensemble ?
5. Une machine fournit 2 kW avec un rendement de 0,8. Prend-elle plus ou moins de 2 kW au réseau ? Donnez la valeur.

**Solution**

1. **Information.** À revoir : [Bloc, flux, interface](#bloc-flux-interface-les-mots-du-diagramme).
2. **10.** $5 \times 4/2 = 10$. À revoir : [Règle 1](#regle-1-tracer-la-frontiere-les-blocs-et-les-flux).
3. **Nature, grandeur, valeur.** À revoir : [Règle 3](#regle-3-ecrire-une-fiche-pour-chaque-lien).
4. **0,72.** $0{,}9 \times 0{,}8$. À revoir : [Règle 4](#regle-4-multiplier-les-rendements).
5. **Plus : 2,5 kW.** $2/0{,}8 = 2{,}5$. À revoir : [Règle 4](#regle-4-multiplier-les-rendements).

## L'essentiel

- Un bloc est un constituant. Un flux est ce qui passe : matière, énergie ou information.
- On examine toutes les paires, puis ce qui traverse la frontière :
  - $\boldsymbol{N_p = \dfrac{n(n - 1)}{2}}$
- Chaque lien a sa fiche : nature, grandeur, valeur.
- Dans une chaîne, les rendements se multiplient, et l'on divise pour trouver la puissance absorbée :
  - $\boldsymbol{\eta = \eta_1 \times \eta_2 \times \cdots \times \eta_k}$ et $\boldsymbol{P_a = \dfrac{P_u}{\eta}}$
- L'air se compare en débit moyen, pour chaque format :
  - $\boldsymbol{q_m = c_c \times \dfrac{q_v \times t_v}{60}}$
- Image mentale : une maison. Les pièces sont les blocs. Les portes, les prises et les interphones sont les liens, et le compteur est à la frontière.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Dire ce qui passe dans un lien | matière, énergie ou information | Règle 1 |
| N'oublier aucun lien | tableau des $n(n - 1)/2$ paires, puis la frontière | Règle 1 |
| Ranger les blocs d'une machine | alimenter, distribuer, convertir, transmettre, agir ; acquérir, traiter, communiquer | Règle 2 |
| Commander une pièce sans surprise | fiche : nature, grandeur, valeur, responsable | Règle 3 |
| Calculer la puissance au réseau | puissance utile ÷ produit des rendements | Règle 4 |
| Vérifier l'air comprimé | cycles par minute × débit × durée en secondes ÷ 60 | Règle 5 |
| Mesurer les fuites | volume × baisse de pression ÷ durée, machines arrêtées | Exercice 6 |
| Faire le vide plus vite | réduire le volume entre le générateur et les ventouses | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*OMG Systems Modeling Language (SysML)*, Object Management Group (en anglais)](https://www.omg.org/spec/SysML) : versions du langage, diagrammes de blocs.

## Vidéos et liens

- [Vidéos : chaîne d'énergie et chaîne d'information (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+cha%C3%AEne+d%27information+syst%C3%A8me+automatis%C3%A9)
- [Vidéos : générateur de vide à effet Venturi (YouTube)](https://www.youtube.com/results?search_query=g%C3%A9n%C3%A9rateur+de+vide+venturi+consommation+air)
- [NF EN 17952, analyse fonctionnelle : caractéristiques fondamentales (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-17952/value-management-function-analysis-basic-characteristics-requirements-and-g/fa202577/420838)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
