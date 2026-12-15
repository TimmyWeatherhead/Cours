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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » (apprentissage critique « Situer les éléments d'un système simple et leurs interactions, dans l'espace, dans le temps ») et niveau 2 « Proposer des solutions dans un cas complexe » ; ressources R1.04 « Ingénierie de construction mécanique » et R1.08 « Ingénierie des systèmes cyberphysiques » ; référentiel du métier : NF EN 1325 et NF EN 17952

# Ce que la méthode représente

## Le problème : des constituants qui doivent se parler

AeroRive a retenu le robot polyarticulé du fil 1. Les cours précédents ont découpé ses fonctions techniques, puis ses activités avec l'analyse fonctionnelle descendante et sa forme normalisée. Il reste une question de câbleur et de tuyauteur : quels constituants échangent quoi ?

Le robot reçoit de l'énergie électrique. Le préhenseur reçoit de l'air comprimé. Le capteur du convoyeur prévient l'automate qu'un carton attend. Un oubli dans ces échanges coûte cher sur le chantier. Il manque un câble, le tuyau est trop petit, ou bien personne n'envoie le signal attendu.

Le **diagramme de blocs** dessine ces échanges. Chaque constituant y devient un bloc ; chaque échange, une flèche typée. Il répond à l'apprentissage critique « Situer les éléments d'un système simple et leurs interactions » de la compétence « Développer ».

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

# Les règles et les outils

## Règle 1 — Tracer la frontière, les blocs et des flux codés

On trace d'abord un cadre en pointillé : la frontière. On y place les blocs, puis on dessine chaque flux d'un bloc à l'autre. Le code des traits est le même dans tout le cours.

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

## Règle 2 — Lire une chaîne d'énergie et une chaîne d'information

Dans un système automatisé, les blocs se rangent en deux chaînes, déjà rencontrées en sciences de l'ingénieur au lycée et dans le cours [Formes d'énergie, conversions et chaîne d'énergie](../../physique/fil-3-energie-puissance/energies-conversions.md). La **chaîne d'énergie** fait le travail ; la **chaîne d'information** la commande. Chaque maillon porte un verbe.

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

## Règle 3 — Chaque lien est une interface à spécifier

Un lien du diagramme n'est pas fini tant qu'il n'a pas sa fiche. Cette fiche donne trois renseignements.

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

## Règle 4 — Rendements en série : le bilan de puissance

Chaque bloc d'une chaîne d'énergie perd une partie de la puissance qu'il reçoit. Son **rendement** $\eta$ est le rapport de la puissance qu'il fournit à la puissance qu'il absorbe. Or chaque bloc reçoit ce que le précédent lui fournit, et le cours [Puissance, couple et rendement d'une chaîne](../../physique/fil-3-energie-puissance/puissance-rendement.md) en tire la règle : les rendements se multiplient.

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

## Règle 5 — L'air du générateur de vide : un débit moyen

Le générateur de vide à effet Venturi consomme de l'air comprimé tant que le distributeur l'alimente. Son débit $q_v$ est donné en normolitres par minute. Il ne fonctionne qu'une partie du cycle, pendant la durée $t_v$, en secondes. Le débit compte par minute, la durée en secondes : on divise par 60. Le volume d'air par cycle vaut :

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

## Tableau des symboles et termes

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

## Contexte borné DDD : publier les interfaces physiques

La conception pilotée par le domaine (DDD, de l'anglais *Domain-Driven Design*) vient du logiciel. Elle découpe un projet en **contextes bornés** : dans chacun, un responsable tient un modèle, et chaque mot n'y a qu'un sens. Le cours [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) présente cette notion, appelée aussi contexte délimité.

Ce cours reçoit la `Décomposition d'activités équilibrée` du cours [SADT et IDEF0](sadt-idef0.md). Il appartient au contexte borné **Conception de la cellule**. Le bureau d'études y tient les constituants et leurs interfaces de matière, d'énergie et d'information. Chaque flux possède une direction, une unité, un débit ou une condition, et des limites de responsabilité.

**Entrée.** `Décomposition d'activités équilibrée`. **Sortie publiée.** `Baseline d'interfaces`, c'est-à-dire la liste de référence des interfaces, consommée par l'[AMDEC de conception](vers-amdec.md) et le dossier d'intégration.

**Invariant.** Un invariant est une règle qui doit rester vraie à chaque révision. Ici, un flux transmis entre deux constituants garde sa référence, sa valeur et son état de configuration jusqu'à l'essai qui le vérifie. Chaque interface entre le fournisseur et le site a aussi un propriétaire désigné.

# Exemple travaillé

Le bureau des méthodes prépare la commande de la cellule. Il spécifie trois interfaces critiques au rythme d'aujourd'hui, 20 cartons par minute.

**Étape 1 — Choisir les interfaces.** On retient les trois liens dont dépend la prise du carton : armoire → robot (énergie électrique), unité d'air → préhenseur (énergie pneumatique), robot → préhenseur (énergie mécanique).

**Étape 2 — Charge sur la bride.** La règle 3 donne $m_p = m_g + m_c = 15 + 12 = 27$ kg, sous les 40 kg de charge utile.

**Étape 3 — Puissance électrique.** À 20 cartons par minute, le fournisseur annonce 1,5 kW utiles en moyenne. Le rendement de la chaîne reste 0,734 (règle 4) :

$$P_a = \frac{1{,}5}{0{,}7344} \approx 2{,}04\ \text{kW}$$

**Étape 4 — Air du préhenseur.** La règle 5 donne $q_m \approx 85{,}3$ NL/min, pour 100 NL/min disponibles.

**Ce que cela représente.**

- **Données.** $q_m = 85{,}3$ NL/min demandés ; $q_d = 100$ NL/min disponibles.
- **Méthode.** On calcule la réserve : $q_d - q_m = 100 - 85{,}3$.
- **Résultat.** La réserve vaut $14{,}7$ NL/min, soit $\dfrac{14{,}7}{100} \approx 14{,}7\,\%$ du disponible.
- **Interprétation.** Les trois interfaces tiennent aujourd'hui. La réserve d'air reste faible : il faudra vérifier le passage à 24 cartons par minute.

Quelques lignes de Python refont le calcul :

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

> **Piège classique** : tracer des traits sans nature. Un trait noir entre l'unité d'air et le préhenseur ne dit ni la pression ni le débit.
>
> Le fournisseur du préhenseur choisit alors son générateur de vide sans connaître l'air disponible. Le problème apparaît à la mise en service.
>
> Moyen de détection : chaque trait porte une couleur, un style de trait et une étiquette ; chaque interface a sa ligne dans le tableau nature, grandeur, valeur.

> **Piège n°2** : oublier les flux qui traversent la frontière. Les 16 liens internes sont dessinés, mais l'arrivée d'air à 6 bar manque.
>
> Personne ne vérifie alors que le réseau d'air de l'atelier suffit. On le découvre le jour de la mise en service.
>
> Moyen de détection : chaque fonction de service qui fait entrer ou sortir un flux doit avoir sa flèche. Ici : les trois fonctions principales, et les fonctions contraintes de l'opérateur, du convoyeur amont, de l'énergie électrique et de l'air comprimé.

> **Piège n°3** : vérifier l'air au seul rythme d'aujourd'hui. À 20 cartons par minute, le générateur de vide demande 85,3 NL/min et le compresseur suffit.
>
> À 24 cartons par minute, la demande monte à 102,4 NL/min, au-delà des 100 NL/min disponibles. La fonction contrainte des deux formats de carton les impose pourtant tous les deux.
>
> Moyen de détection : faire chaque bilan pour chaque format du cahier des charges et garder le cas le plus défavorable.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les interfaces du circuit de vide

On isole le circuit de vide de la cellule. Il compte quatre blocs : le distributeur, le générateur de vide, les ventouses et le vacuostat. Le vacuostat est branché sur le circuit des ventouses.

1. Combien de paires de blocs faut-il examiner ?
2. Listez les liens internes et les liens qui traversent la frontière du circuit, avec leur nature.
3. Combien d'interfaces faut-il spécifier ?

**Solution.**

Avec $n = 4$ blocs, il y a $\dfrac{4 \times 3}{2} = 6$ paires.

Trois paires échangent un flux : distributeur → générateur (énergie pneumatique, air à 6 bar), générateur → ventouses (énergie pneumatique, vide), ventouses → vacuostat (information, niveau de vide).

Quatre liens traversent la frontière : réseau d'air → distributeur (énergie), automate → distributeur (information, ordre), vacuostat → automate (information, « vide atteint ») et ventouses ↔ carton (matière). Il faut donc spécifier $3 + 4 = 7$ interfaces.

::: demonstration

**Données.** $n = 4$ blocs ; 3 liens internes ; 4 liens qui traversent la frontière.

**On cherche.** Le nombre de paires $N_p$, puis le nombre d'interfaces $N_i$.

**Raisonnement.** Démonstration directe : on applique les formules des règles 1 et 3.

**Étape 1, les paires.** Chaque bloc s'apparie avec les $n - 1$ autres, et chaque paire est comptée deux fois :

:::: calcul Nombre de paires de blocs
- [2] On part de la formule de la règle 1 :

  $$N_p = \frac{n(n - 1)}{2}$$

- [3] On remplace $n$ par 4 : le produit vaut $4 \times 3 = 12$.
- [4] On divise par 2, car la paire « distributeur, générateur » est la même que la paire « générateur, distributeur ».
- [1] Résultat :

  $$N_p = \frac{4 \times 3}{2} = 6$$

::::

**Étape 2, le tri des paires.** Sur ces 6 paires, 3 portent un flux. Les 3 autres ne se parlent pas : distributeur et ventouses, distributeur et vacuostat, générateur et vacuostat.

**Étape 3, les interfaces.** On ajoute les liens externes aux liens internes :

$$N_i = N_{\text{int}} + N_{\text{ext}} = 3 + 4 = 7$$

**Conclusion.** Il faut examiner 6 paires et spécifier 7 interfaces, dont 4 à la frontière du circuit de vide.

:::

```python run
BLOCKS = ["distributeur", "générateur", "ventouses", "vacuostat"]
INTERNAL_LINKS = [
    ("distributeur", "générateur"),
    ("générateur", "ventouses"),
    ("ventouses", "vacuostat"),
]
EXTERNAL_LINKS = [
    ("réseau d'air", "distributeur"),
    ("automate", "distributeur"),
    ("vacuostat", "automate"),
    ("ventouses", "carton"),
]

block_count = len(BLOCKS)
pair_count = block_count * (block_count - 1) // 2
interface_count = len(INTERNAL_LINKS) + len(EXTERNAL_LINKS)

print(f"Paires à examiner : {pair_count}")
print(f"Interfaces à spécifier : {interface_count}")
```

## Exercice 2 — Le bilan de puissance du convoyeur d'accumulation

Le convoyeur d'accumulation tourne en continu, deux postes de 7 h, 220 jours par an. Sa chaîne d'énergie comprend un variateur ($\eta_1 = 0{,}97$), un moteur asynchrone ($\eta_2 = 0{,}80$), un réducteur à roue et vis ($\eta_3 = 0{,}65$) et une transmission par chaîne ($\eta_4 = 0{,}95$). Les rouleaux demandent $P_u = 0{,}25$ kW.

1. Calculez le rendement de la chaîne et la puissance absorbée.
2. On remplace le réducteur par un réducteur à engrenages parallèles de rendement 0,95. Quelle énergie AeroRive économise-t-elle par an ?

**Solution.**

$\eta = 0{,}97 \times 0{,}80 \times 0{,}65 \times 0{,}95 \approx 0{,}479$, donc $P_a = 0{,}25 / 0{,}479 \approx 0{,}522$ kW.

Avec le nouveau réducteur, $\eta' \approx 0{,}700$ et $P_a' \approx 0{,}357$ kW. Le gain vaut environ 0,165 kW pendant $2 \times 7 \times 220 = 3\,080$ h, soit environ 507 kWh par an.

::: demonstration

**Données.** $\eta_1 = 0{,}97$ ; $\eta_2 = 0{,}80$ ; $\eta_3 = 0{,}65$, puis $\eta_3' = 0{,}95$ ; $\eta_4 = 0{,}95$ ; $P_u = 0{,}25$ kW ; 3 080 h de marche par an.

**On cherche.** $\eta$, $P_a$, puis l'énergie économisée $E$ en kilowattheures par an.

**Raisonnement.** Démonstration directe : on applique la règle 4 aux deux chaînes, puis on multiplie l'écart de puissance par la durée de marche.

**Étape 1, rendement actuel.** Les quatre blocs sont en série, donc leurs rendements se multiplient :

:::: calcul Rendement de la chaîne actuelle
- [2] On écrit le produit des rendements :

  $$\eta = \eta_1 \times \eta_2 \times \eta_3 \times \eta_4$$

- [3] On multiplie les deux premiers : $0{,}97 \times 0{,}80 = 0{,}776$.
- [4] On multiplie par le rendement du réducteur : $0{,}776 \times 0{,}65 = 0{,}5044$.
- [4] On multiplie par le rendement de la chaîne : $0{,}5044 \times 0{,}95 = 0{,}47918$.
- [1] Résultat :

  $$\eta \approx 0{,}479$$

::::

**Étape 2, puissance absorbée.** On divise la puissance utile par le rendement :

$$P_a = \frac{0{,}25}{0{,}47918} \approx 0{,}522\ \text{kW}$$

**Étape 3, nouvelle chaîne.** Seul le réducteur change. On remplace 0,65 par 0,95 dans le produit :

$$\eta' = 0{,}776 \times 0{,}95 \times 0{,}95 \approx 0{,}700$$

On en déduit la nouvelle puissance absorbée :

$$P_a' = \frac{0{,}25}{0{,}70034} \approx 0{,}357\ \text{kW}$$

**Étape 4, énergie économisée.** Le convoyeur tourne $2 \times 7 \times 220 = 3\,080$ h par an. L'énergie économisée est l'écart de puissance multiplié par cette durée :

$$E = (0{,}5217 - 0{,}3570) \times 3\,080 \approx 507\ \text{kWh}$$

**Conclusion.** La chaîne actuelle a un rendement de 0,479 et absorbe 0,522 kW ; le réducteur à engrenages économise environ 507 kWh par an.

:::

```python run
from math import prod

CURRENT_EFFICIENCIES = [0.97, 0.80, 0.65, 0.95]    # drive, motor, worm gear, chain
NEW_EFFICIENCIES = [0.97, 0.80, 0.95, 0.95]        # parallel-shaft gear instead
USEFUL_POWER_KW = 0.25
HOURS_PER_YEAR = 2 * 7 * 220                       # 2 shifts of 7 h, 220 days


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


efficiency = prod(CURRENT_EFFICIENCIES)
absorbed_power = USEFUL_POWER_KW / efficiency
new_efficiency = prod(NEW_EFFICIENCIES)
new_absorbed_power = USEFUL_POWER_KW / new_efficiency
saved_power = absorbed_power - new_absorbed_power
saved_energy = saved_power * HOURS_PER_YEAR

print(f"Rendement actuel : {fr(efficiency)}, puissance absorbée : {fr(absorbed_power)} kW")
print(f"Nouveau rendement : {fr(new_efficiency)}, "
      f"puissance absorbée : {fr(new_absorbed_power)} kW")
print(f"Énergie économisée : {saved_energy:.0f} kWh par an")
```

## Exercice 3 — La cellule à 24 cartons par minute (exercice pivot : décision)

AeroRive passera à 24 cartons par minute. Le robot garde son cycle de 2,2 s ; le temps disponible par carton tombe à 2,5 s. Le fournisseur annonce 1,8 kW utiles au bras, avec les rendements de la règle 4. Le générateur de vide consomme 160 NL/min pendant 1,6 s par cycle. Le compresseur dispose encore de 100 NL/min.

Le fournisseur propose de supprimer le pré-vide : l'automate ouvre le distributeur au contact du carton seulement. Le robot attend alors le signal « vide atteint » 0,30 s après le contact, au lieu de 0,15 s. L'alimentation tombe à $1{,}6 - 0{,}35 + 0{,}15 = 1{,}4$ s par cycle.

1. Tracez le diagramme de blocs de la cellule et comptez ses interfaces par nature.
2. Faites le bilan d'énergie électrique du robot et le bilan d'air sur une heure.
3. Faut-il acheter un compresseur plus gros, ou accepter la proposition du fournisseur ?

**Solution.**

Le diagramme compte 9 blocs et 22 interfaces : 8 d'énergie, 5 de matière, 9 d'information.

![Diagramme de blocs de la cellule robotisée : 9 blocs dans la frontière (sécurité, pupitre, automate programmable, armoire électrique, robot 4 axes, unité d'air, convoyeur d'accumulation, préhenseur à ventouses, zone palettes) ; 16 liens internes et 6 liens qui traversent la frontière, soit 22 interfaces : 8 flux d'énergie en orange, 5 flux de matière en vert épais, 9 flux d'information en bleu pointillé](img/bloc-cellule.svg)

**Sur le schéma.**

- **Cadre gris en pointillé.** La frontière de la cellule : 9 blocs dedans ; réseau 400 V, ligne 3, opérateur, air 6 bar, cariste et filmeuse dehors.
- **Traits orange.** Les 8 flux d'énergie : 400 V vers le robot, le convoyeur et la zone palettes, 24 V vers l'automate, 6 bar, mouvement du bras, plus les deux entrées d'énergie.
- **Traits verts épais.** Les 5 flux de matière : les cartons de la ligne 3 au préhenseur puis aux palettes, les palettes échangées avec le cariste et celles qui partent vers la filmeuse.
- **Pointillés bleus.** Les 9 flux d'information, presque tous reliés à l'automate ; les petits arcs marquent un croisement sans connexion.
- **Flèche de la ligne 3.** Elle porte deux fonctions de service : constituer les palettes et s'adapter au convoyeur amont.
- **Interprétation.** Les 6 flèches qui traversent la frontière portent donc 7 fonctions de service du fil 1 : les trois fonctions principales, l'opérateur, le convoyeur amont, le 400 V et l'air comprimé.

Le robot absorbe $1{,}8 / 0{,}7344 \approx 2{,}45$ kW, soit 2,45 kWh en une heure. Le générateur de vide demanderait 6 144 NL par heure, plus que les $100 \times 60 = 6\,000$ NL disponibles. Sans pré-vide, il n'en demande plus que 5 376 NL, et le cycle passe à 2,35 s, sous les 2,5 s. On accepte la proposition : le compresseur actuel suffit.

![Débit d'air moyen du générateur de vide comparé au débit disponible de 100 NL/min : 85,3 NL/min aujourd'hui (20 cartons/min, alimentation 1,6 s par cycle), 102,4 NL/min demain (24 cartons/min, 1,6 s), 89,6 NL/min demain sans pré-vide (24 cartons/min, 1,4 s)](img/bloc-air.svg)

**Sur le graphe.**

- **Barre verte de gauche.** Aujourd'hui, 85,3 NL/min, sous la droite violette des 100 NL/min disponibles.
- **Barre rouge.** Demain avec pré-vide, 102,4 NL/min : la barre dépasse la droite violette.
- **Barre verte de droite.** Demain sans pré-vide, 89,6 NL/min, avec 10,4 NL/min de réserve.
- **Interprétation.** Changer l'instant de l'ordre « ouvrir le distributeur » règle le problème d'air sans toucher au compresseur.

::: demonstration

**Données.** $c_c = 24$ cartons/min ; $P_u = 1{,}8$ kW ; $\eta = 0{,}96 \times 0{,}90 \times 0{,}85$ ; $q_v = 160$ NL/min ; $t_v = 1{,}6$ s, puis $1{,}4$ s ; $q_d = 100$ NL/min. Cycle de 2,2 s, attente supplémentaire de 0,15 s, temps disponible de 2,5 s. Le diagramme compte 16 liens internes et 6 liens qui traversent la frontière.

**On cherche.** Le nombre d'interfaces, l'énergie électrique et le volume d'air sur une heure, puis la décision.

**Raisonnement.** Démonstration directe : on applique la règle 3, puis les règles 4 et 5 sur une heure. On compare enfin au débit disponible et au temps disponible.

**Étape 1, les interfaces.** On additionne les liens internes et externes, puis on contrôle le total par nature :

$$N_i = 16 + 6 = 22$$

Par nature, on retrouve $8 + 5 + 9 = 22$ : 8 d'énergie, 5 de matière, 9 d'information.

**Étape 2, énergie électrique.** Le rendement vaut $0{,}96 \times 0{,}90 \times 0{,}85 = 0{,}7344$. On divise la puissance utile par ce rendement :

$$P_a = \frac{1{,}8}{0{,}7344} \approx 2{,}45\ \text{kW}$$

Sur une heure, l'énergie vaut donc $2{,}45 \times 1 = 2{,}45$ kWh.

**Étape 3, air avec pré-vide.** On calcule le volume d'air sur une heure, avec $24 \times 60 = 1\,440$ cycles :

:::: calcul Volume d'air par heure, avec pré-vide
- [2] On part du volume par cycle de la règle 5 :

  $$V_c = \frac{q_v \times t_v}{60}$$

- [3] On divise par 60, car $q_v$ est donné par minute et $t_v$ en secondes : $V_c = \dfrac{160 \times 1{,}6}{60} = \dfrac{256}{60} \approx 4{,}267$ NL.
- [3] En une heure, la cellule fait $24 \times 60 = 1\,440$ cycles.
- [4] On multiplie : $1\,440 \times \dfrac{256}{60} = 24 \times 256 = 6\,144$.
- [1] Résultat :

  $$V_h = 6\,144\ \text{NL}$$

::::

Contrôle par un autre chemin : le générateur est alimenté 1,6 s sur 2,5 s, soit 64 % du temps, et $0{,}64 \times 160 \times 60 = 6\,144$ NL.

Le compresseur fournit au plus $100 \times 60 = 6\,000$ NL par heure. Or $6\,144 > 6\,000$, donc l'air manque.

**Étape 4, air sans pré-vide.** On reprend le calcul avec la nouvelle durée d'alimentation :

:::: calcul Volume d'air par heure, sans pré-vide
- [3] Le distributeur ne s'ouvre plus pendant les 0,35 s de pré-vide : $1{,}6 - 0{,}35 = 1{,}25$ s.
- [4] La mise sous vide dure 0,30 s au lieu de 0,15 s : on ajoute $0{,}30 - 0{,}15 = 0{,}15$ s, d'où $t_v' = 1{,}4$ s.
- [2] On reprend le volume sur une heure avec $t_v' = 1{,}4$ s :

  $$V_h' = 1\,440 \times \frac{160 \times 1{,}4}{60}$$

- [4] On simplifie : $\dfrac{1\,440}{60} = 24$, puis $24 \times 160 \times 1{,}4 = 24 \times 224$.
- [1] Résultat :

  $$V_h' = 5\,376\ \text{NL}$$

::::

Or $5\,376 \leq 6\,000$, avec $6\,000 - 5\,376 = 624$ NL de réserve par heure.

**Étape 5, temps de cycle.** Le robot attend le vide 0,30 s au lieu de 0,15 s, soit 0,15 s de plus à chaque prise :

$$t = 2{,}2 + 0{,}15 = 2{,}35\ \text{s}$$

Or $2{,}35 \leq 2{,}5$, donc la cadence de 24 cartons par minute reste tenue, avec 0,15 s de marge.

**Conclusion.** La cellule a 22 interfaces à spécifier. Le robot consomme 2,45 kWh par heure. Sans pré-vide, l'air tombe à 5 376 NL par heure pour 6 000 NL disponibles, et le cycle dure 2,35 s. On accepte la proposition et l'on garde le compresseur.

:::

```python run
CARTONS_PER_MINUTE = 24
USEFUL_POWER_KW = 1.8
DRIVE_EFF, MOTOR_EFF, GEAR_EFF = 0.96, 0.90, 0.85
VENTURI_FLOW_NL_PER_MIN = 160    # while the valve feeds it
FEED_WITH_PREVACUUM_S = 1.6
FEED_WITHOUT_PREVACUUM_S = 1.4
AVAILABLE_FLOW_NL_PER_MIN = 100
ROBOT_CYCLE_S = 2.2
EXTRA_VACUUM_WAIT_S = 0.15      # 0.30 s instead of 0.15 s
INTERNAL_LINKS, EXTERNAL_LINKS = 16, 6
ENERGY_FLOWS, MATTER_FLOWS, INFORMATION_FLOWS = 8, 5, 9
SECONDS_PER_MINUTE = 60
MINUTES_PER_HOUR = 60
ONE_HOUR = 1                    # h


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def thousands(value):
    return f"{value:,.0f}".replace(",", " ")


# Step 1: interfaces
interface_count = INTERNAL_LINKS + EXTERNAL_LINKS
count_by_nature = ENERGY_FLOWS + MATTER_FLOWS + INFORMATION_FLOWS

# Step 2: electrical energy over one hour
efficiency = DRIVE_EFF * MOTOR_EFF * GEAR_EFF
absorbed_power = USEFUL_POWER_KW / efficiency
energy_per_hour = absorbed_power * ONE_HOUR

# Steps 3 and 4: air over one hour, with and without pre-vacuum
cycles_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
volume_with = VENTURI_FLOW_NL_PER_MIN * FEED_WITH_PREVACUUM_S / SECONDS_PER_MINUTE
volume_without = VENTURI_FLOW_NL_PER_MIN * FEED_WITHOUT_PREVACUUM_S / SECONDS_PER_MINUTE
air_with = cycles_per_hour * volume_with
air_without = cycles_per_hour * volume_without
available_air = AVAILABLE_FLOW_NL_PER_MIN * MINUTES_PER_HOUR
air_reserve = available_air - air_without

# Step 5: cycle time
cycle_time = ROBOT_CYCLE_S + EXTRA_VACUUM_WAIT_S
time_per_carton = SECONDS_PER_MINUTE / CARTONS_PER_MINUTE

print(f"Interfaces : {interface_count} (par nature : {count_by_nature})")
print(f"Énergie électrique du robot : {fr(energy_per_hour)} kWh par heure")
print(f"Air avec pré-vide : {thousands(air_with)} NL/h, "
      f"disponible : {thousands(available_air)} NL/h")
print(f"Air sans pré-vide : {thousands(air_without)} NL/h, "
      f"réserve : {thousands(air_reserve)} NL/h")
print(f"Cycle : {fr(cycle_time)} s pour {fr(time_per_carton, 1)} s disponibles")

air_ok = air_without <= available_air
cycle_ok = cycle_time <= time_per_carton
if air_ok and cycle_ok:
    print("Décision : supprimer le pré-vide, garder le compresseur")
else:
    print("Décision : acheter un compresseur plus gros")
```

# Ce qu'il faut retenir

- Le diagramme de blocs dessine les constituants de la solution et les flux qui les relient, dans une frontière.

- Chaque flux a une nature : matière (vert épais), énergie (orange), information (bleu pointillé).

- Chaque lien est une interface à spécifier : nature, grandeur, valeur.

  - $\boldsymbol{N_p = \dfrac{n(n - 1)}{2}}$

  - $\boldsymbol{N_i = N_{\text{int}} + N_{\text{ext}}}$

- La chaîne d'énergie alimente, distribue, convertit, transmet et agit ; la chaîne d'information acquiert, traite et communique.

- Dans une chaîne en série, les rendements se multiplient.

  - $\boldsymbol{\eta = \eta_1 \times \eta_2 \times \cdots \times \eta_k}$

  - $\boldsymbol{P_a = \dfrac{P_u}{\eta}}$

- L'air d'un générateur de vide se compte en débit moyen, à comparer au débit disponible pour chaque format.

  - $\boldsymbol{q_m = c_c \times \dfrac{q_v \times t_v}{60}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Délimiter le système étudié | frontière en pointillé, milieu extérieur dehors | Règle 1 |
| Ne pas oublier de lien | examiner les $n(n - 1)/2$ paires de blocs | Règle 1 |
| Coder les flux | vert épais, orange, bleu pointillé | Règle 1 |
| Ranger les blocs d'un système automatisé | chaînes d'énergie et d'information | Règle 2 |
| Spécifier un lien | fiche nature, grandeur, valeur | Règle 3 |
| Vérifier les liens externes | une flèche par fonction de service | Pièges classiques |
| Calculer la puissance à prendre au réseau | $\eta = \prod \eta_i$, puis $P_a = P_u / \eta$ | Règle 4 |
| Vérifier l'air comprimé | $q_m = c_c \times q_v \times t_v / 60$ comparé au disponible | Règle 5 |

# Ressources et liens

- [Diagramme de blocs internes SysML, exemples](https://www.youtube.com/results?search_query=diagramme+de+blocs+internes+SysML)
- [Chaîne d'énergie et chaîne d'information d'un système automatisé](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+cha%C3%AEne+d%27information+syst%C3%A8me+automatis%C3%A9)
- [Générateur de vide à effet Venturi : principe et consommation d'air](https://www.youtube.com/results?search_query=g%C3%A9n%C3%A9rateur+de+vide+venturi+consommation+air)
- [Rendement d'une chaîne de transmission de puissance](https://www.youtube.com/results?search_query=rendement+cha%C3%AEne+de+transmission+de+puissance)
- [SysML, spécification de l'Object Management Group](https://www.omg.org/spec/SysML)
- [NF EN 17952, analyse fonctionnelle : caractéristiques fondamentales (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-17952/value-management-function-analysis-basic-characteristics-requirements-and-g/fa202577/420838)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
