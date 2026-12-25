---
id: Timmy-IND-ABE-CNIV-001
titre: Critères, niveaux et flexibilité
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, criteres, flexibilite, comparaison-offres]
ordre: 4
resume: Une fonction de service ne se vérifie que si elle porte des chiffres. On la caractérise par un critère mesurable, un niveau avec sa limite d'acceptation et une classe de flexibilité, de F0 (impératif) à F3 (très négociable). Ces trois données servent ensuite à noter les offres des fournisseurs, critère par critère, puis à les comparer par une note pondérée.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN 16271 (expression fonctionnelle du besoin) et NF EN 1325 (vocabulaire du management par la valeur)** · **Vient de** : [Les fonctions de service et leur hiérarchie](fonctions-de-service.md) · **Sert à** : [Le cahier des charges fonctionnel](cahier-des-charges-fonctionnel.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 2 « Déterminer le besoin d'un client dans un cas industriel en collaboration » ; composante essentielle « En déterminant les paramètres caractéristiques correspondant au besoin » ; référentiel du métier : NF EN 16271 et NF EN 1325

**À la fin de ce cours, vous saurez :**

- remplacer un mot vague par un critère qui se mesure (exercice 1) ;
- fixer un niveau, sa limite et sa flexibilité (exercices 2 et 3) ;
- situer une offre par rapport au niveau demandé (exercice 4) ;
- comparer des offres sans vous laisser tromper par une moyenne (exercices 5 et 6) ;
- écrire une exigence de bruit que personne ne peut contester (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : une fonction sans chiffre ne se vérifie pas

Le [cours précédent](fonctions-de-service.md) a listé les treize fonctions du moyen de palettisation d'AeroRive. La première fonction principale (FP1) porte sur les palettes européennes (EUR). Elle s'écrit : « constituer des palettes EUR à partir des cartons de la ligne 3 ». Le tri croisé a donné un poids à six de ces fonctions.

Cette phrase ne dit pas combien de palettes sortent en une heure, ni quelle hauteur elles atteignent. Deux fournisseurs peuvent la lire de deux façons. À la réception, personne ne pourra dire si la machine livrée la remplit.

Vous allez donc **caractériser** chaque fonction : dire ce que l'on mesure, la valeur attendue et la marge acceptée. Avec ces chiffres, le besoin devient une exigence vérifiable. Ils servent aussi à comparer les offres.

::: facile
Une fonction dit ce que la machine doit faire.
Il lui manque 2 réponses : **combien** et **à quelle vitesse**.
Les chiffres permettent de vérifier la machine livrée.
On ajoute donc des **chiffres** à chaque fonction.
:::

## Critère, niveau, flexibilité : les trois mots de la caractérisation

La norme NF EN 16271 décrit la caractérisation des fonctions dans le cahier des charges fonctionnel. On en retient trois notions, avec leur sens usuel en bureau d'études.

- **Critère d'appréciation.** La grandeur que l'on observe pour juger si la fonction est remplie : une cadence, une masse, une durée, une surface.
- **Niveau.** La valeur visée pour ce critère, avec son unité. Il s'accompagne d'une **limite d'acceptation**, la valeur au-delà de laquelle le besoin n'est plus satisfait.
- **Flexibilité.** La marge de négociation laissée au fournisseur sur ce niveau. On la note par une classe, de F0 (aucune marge) à F3 (marge forte).

Une fonction peut porter plusieurs critères. FP1, par exemple, se juge à la fois par la cadence et par la hauteur de la palette.

::: facile
Le **critère** dit ce que l'on mesure.
Le **niveau** dit la valeur attendue.
La **limite** dit jusqu'où on accepte un écart.
La **flexibilité** dit si l'on peut discuter ce chiffre.
:::

## Un critère se vérifie à la réception

Un critère doit se mesurer le jour de la réception. L'instrument et la méthode sont connus des deux parties. « Machine fiable » ne se mesure pas. « Disponibilité d'au moins 95 % sur 10 jours de production » se mesure.

Cette mesure prépare la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md) : chaque critère deviendra un essai de réception. Un critère flou deviendra un litige avec le fournisseur.

::: facile
On mesure chaque critère le **jour de la réception**.
On choisit l'outil de mesure à l'avance.
Le mot **fiable** reste trop vague pour une mesure.
Une durée en minutes se mesure.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | Les critères chiffrés… | Quoi faire |
|---|---|---|
| On compare plusieurs offres | **aident** : toutes sont jugées avec la même règle | écrire les notes avant d'ouvrir les offres |
| On prépare la réception | **aident** : l'essai est déjà décrit | noter l'instrument à côté du niveau |
| On ne sait pas encore quelle valeur demander | **gênent** : un nombre inventé écarte de bonnes offres | demander aux fournisseurs ce qu'ils savent faire |
| On veut tout classer F0 | **gênent** : plus rien ne se négocie, le prix monte | garder F0 pour ce qui arrête la ligne ou met en danger |
| Une seule offre reste | **gênent** : la note ne compare plus rien | vérifier les limites, une par une |

::: facile
Les chiffres servent à comparer.
Un chiffre inventé fait plus de mal que pas de chiffre.
On demande l'impératif pour très peu de choses.
:::

# Les règles et les outils

## Règle 1 : choisir un critère mesurable

Cette règle évite une dispute le jour de la livraison. Pour chaque fonction, on se demande : « À quoi verra-t-on, à la réception, qu'elle est remplie ? » La réponse est une grandeur, avec son unité et sa méthode de mesure.

- **Une grandeur, pas un adjectif.** « Rapide » devient une cadence en palettes/h ; « compact » devient une surface au sol en m².
- **Une seule grandeur par critère.** Si la fonction se juge de deux façons, on écrit deux critères.
- **Une méthode de mesure.** Chronomètre, plan d'implantation, sonomètre au poste de l'opérateur, relevé des arrêts sur 10 jours.

![Caractérisation d'une fonction de service : la fonction FP1 (constituer des palettes EUR à partir des cartons de la ligne 3) porte un critère (cadence de palettes au nouveau format), un niveau (24 palettes par heure au moins), une limite d'acceptation (24 palettes par heure) et une flexibilité (F0, nulle)](img/cr-caracterisation.svg)

**Sur le schéma.**

- **Case violette.** La fonction FP1, reprise telle quelle du cours précédent, sans aucun chiffre.
- **Case bleue.** Le critère : la cadence de palettes au nouveau format, une grandeur que l'on mesure au chronomètre à la réception.
- **Case verte.** Le niveau, au moins 24 palettes/h, et sa limite d'acceptation, égale au niveau.
- **Case orange.** La classe de flexibilité F0 : le niveau est impératif.
- **Interprétation.** La fonction ne change pas ; on lui ajoute de quoi la vérifier et la négocier.

## Règle 2 : fixer le niveau et sa limite

Cette règle évite de refuser une bonne machine pour un écart sans importance. Le niveau se déduit de la production, comme dans le [premier cours du fil](besoin-bete-a-cornes.md). Il dit aussi le sens de l'exigence : **minimum** (« au moins », pour une cadence) ou **maximum** (« au plus », pour une durée ou une surface).

La hauteur de la palette chargée en donne un exemple. Elle vaut la hauteur de la palette vide plus celle des couches de cartons :

$$H = h_p + n \times h_c$$

Ici $h_p$ est la hauteur de la palette EUR, $n$ le nombre de couches et $h_c$ la hauteur d'un carton.

**Ce que cela représente.**

- **Données.** $h_p = 144$ mm ; format actuel : $n = 5$ couches et $h_c = 200$ mm ; nouveau format : $n = 6$ couches et $h_c = 160$ mm.
- **Résultat.** $H = 144 + 5 \times 200 = 1\,144$ mm et $H' = 144 + 6 \times 160 = 1\,104$ mm.
- **Interprétation.** Les clients et les camions acceptent déjà 1 144 mm : on fixe ce maximum, que le nouveau format respecte avec 40 mm de marge.

La **limite d'acceptation** borne l'écart toléré. Pour un critère maximum, comme le temps de changement de format, elle est au-dessus du niveau. Pour un critère minimum, comme la disponibilité, elle est au-dessous. Quand aucun écart n'est permis, limite et niveau sont égaux. L'intervalle qui va du niveau à la limite s'appelle la **tolérance**.

## Règle 3 : classer la flexibilité, de F0 à F3

Cette règle évite de payer cher une exigence dont personne n'a besoin. La flexibilité dit au fournisseur s'il peut proposer moins bien que le niveau. On utilise ici quatre classes, les plus courantes dans les cahiers des charges.

| Classe | Flexibilité | Ce qu'elle dit au fournisseur | Exemple (moyen de palettisation) |
|---|---|---|---|
| F0 | nulle | niveau impératif : limite égale au niveau | cadence, masse des cartons, hauteur de palette |
| F1 | faible | peu négociable : limite proche du niveau | disponibilité, niveau sonore |
| F2 | moyenne | négociable : limite plus éloignée | changement de format, maintenance, nettoyage |
| F3 | forte | très négociable : simple souhait | durée de formation de l'opérateur |

On réserve F0 aux critères dont l'écart rend le produit inutilisable ou dangereux. Mettre F0 partout ferme la porte à des offres moins chères qui satisfont pourtant le besoin.

Appliquée au moyen de palettisation, la caractérisation donne le tableau suivant. Les valeurs viennent des données de la ligne 3 et des souhaits de l'atelier.

| Fonction | Critère | Niveau | Limite | Classe |
|---|---|---|---|---|
| FP1 : constituer des palettes EUR | cadence au format actuel | ≥ 30 palettes/h | 30 palettes/h | F0 |
| FP1 | cadence au nouveau format | ≥ 24 palettes/h | 24 palettes/h | F0 |
| FP1 | hauteur de palette chargée | ≤ 1 144 mm | 1 144 mm | F0 |
| FP1 | disponibilité sur 10 jours | ≥ 95 % | 93 % | F1 |
| FP2 (fonction principale) : permettre au cariste d'évacuer les palettes | palettes pleines en attente | ≥ 2 palettes | 1 palette | F1 |
| FP3 (fonction principale) : transmettre les palettes à la filmeuse | débord des cartons hors de 1 200 × 800 mm | 0 mm | 0 mm | F0 |
| FC1 (fonction contrainte) : permettre la conduite | durée de formation de l'opérateur | ≤ 2 jours | 4 jours | F3 |
| FC2 (fonction contrainte) : permettre l'entretien | maintenance préventive | ≤ 2 h par semaine | 3 h par semaine | F2 |
| FC3 (fonction contrainte) : s'adapter au convoyeur amont | cadence d'arrivée des cartons acceptée | ≥ 24 cartons/min | 24 cartons/min | F0 |
| FC4 (fonction contrainte) : utiliser l'énergie électrique | tension d'alimentation | 400 V triphasé | même valeur | F0 |
| FC5 (fonction contrainte) : résister à l'ambiance | température de fonctionnement | de 5 à 30 °C | mêmes valeurs | F0 |
| FC6 (fonction contrainte) : protéger les personnes | niveau sonore au poste | ≤ 75 dB(A) | 78 dB(A) | F1 |
| FC6 | exigences de sécurité des machines | conformité | conformité | F0 |
| FC7 (fonction contrainte) : s'implanter sur le sol | encombrement au sol | ≤ 25 m² | 30 m² | F2 |
| FC8 (fonction contrainte) : accepter les deux formats | masse d'un carton | de 8 à 12 kg | 8 kg et 12 kg | F0 |
| FC8 | temps de changement de format | ≤ 15 min | 20 min | F2 |
| FC9 (fonction contrainte) : permettre le nettoyage | temps de nettoyage par poste | ≤ 20 min | 30 min | F2 |
| FC10 (fonction contrainte) : utiliser l'air comprimé | pression d'alimentation | 6 bar | même valeur | F0 |

Deux critères du tableau sont nouveaux. La **disponibilité** est la part du temps d'ouverture pendant laquelle la machine est en état de produire. Le **niveau sonore** se mesure en décibels pondérés A, notés dB(A), au sonomètre.

**À savoir.** Le mot disponibilité a deux autres définitions. L'une part des [temps de panne et de réparation](../fil-3-acquisition-et-integration/maintenance-moyen-neuf.md#regle-4-verifier-que-le-plan-laisse-la-machine-produire). L'autre est un des [trois taux du TRS](../fil-3-acquisition-et-integration/calculer-capacite-ligne.md#regle-4-calculer-le-trs-puis-ses-trois-taux), le taux de rendement synthétique. Leurs résultats diffèrent : la formule choisie s'écrit au contrat.

FC5 a reçu un poids nul au tri croisé, et pourtant son critère de température de fonctionnement est classé F0. Le poids dit l'attention à donner au critère ; la flexibilité dit ce qui se négocie.

## Règle 4 : situer une offre entre le niveau et la limite

Cette règle évite de juger un écart « à l'œil ». Une offre annonce une valeur $x$ pour chaque critère. On la compare au niveau $x_N$ par l'**écart relatif** :

$$e = \frac{x - x_N}{x_N}$$

On compare ensuite cet écart à celui de la limite $x_L$, que l'on note $e_L$. Leur rapport $r$ dit quelle part de la tolérance l'offre consomme :

$$r = \frac{e}{e_L} = \frac{x - x_N}{x_L - x_N}$$

La seconde écriture se déduit de la première :

:::: calcul Simplification du rapport r
- [3] L'écart de la limite s'écrit comme celui de l'offre, avec $x_L$ à la place de $x$ :

  $$e_L = \frac{x_L - x_N}{x_N}$$

- [2] On écrit le quotient des deux écarts :

  $$r = \frac{e}{e_L} = \frac{x - x_N}{x_N} \div \frac{x_L - x_N}{x_N}$$

- [4] Diviser par une fraction revient à multiplier par son inverse, ce qui suppose $x_L \neq x_N$ :

  $$r = \frac{x - x_N}{x_N} \times \frac{x_N}{x_L - x_N}$$

- [4] Le facteur $x_N$, non nul, est en haut et en bas : on simplifie par $x_N$.
- [1] Résultat :

  $$r = \frac{x - x_N}{x_L - x_N}$$

::::

Le rapport $r$ convient pour un minimum comme pour un maximum. Pour la disponibilité, la limite est sous le niveau : le dénominateur devient négatif et compense le signe de l'écart. Si $r \leq 0$, l'offre atteint le niveau. Entre 0 et 1, elle reste dans la tolérance. Au-delà de 1, elle sort de la limite d'acceptation.

**Ce que cela représente.**

- **Données.** Temps de changement de format : niveau $x_N = 15$ min, limite $x_L = 20$ min ; l'offre P annonce $x = 17$ min.
- **Résultat.** $r = (17 - 15)/(20 - 15) = 0{,}4$ : l'offre consomme 40 % de la tolérance.
- **Interprétation.** L'offre est acceptable, mais pas au niveau visé : elle perdra des points à la notation.

![Fenêtre de tolérance du temps de changement de format : niveau 15 minutes, limite d'acceptation 20 minutes ; note 4 jusqu'à 15 min, note 3 jusqu'à 16,7 min, note 2 jusqu'à 18,3 min, note 1 jusqu'à 20 min, note 0 au-delà ; offre P à 17 min (note 2) et offre à 16 min (note 3)](img/cr-fenetre.svg)

**Sur le graphe.**

- **Trait vert pointillé.** Le niveau, 15 min : en dessous, l'offre reçoit la note 4.
- **Trait rouge pointillé.** La limite d'acceptation, 20 min : au-delà, la note tombe à 0.
- **Bandes bleue, cyan et orange.** Les trois tiers de la tolérance, d'environ 1,67 min chacun, notés 3, 2 et 1 ; leurs bornes, 16,7 et 18,3 min, sont graduées en gras.
- **Points violets.** L'offre P, à 17 min, tombe dans la bande cyan (note 2) ; une offre à 16 min tomberait dans la bande bleue (note 3).
- **Interprétation.** La largeur de la fenêtre traduit la flexibilité : en F0, elle est nulle.

## Règle 5 : noter chaque critère, puis pondérer

Cette règle évite de choisir l'offre du fournisseur le plus sympathique. AeroRive note chaque critère sur 4, à partir de $r$. C'est une règle d'entreprise, fixée avant d'ouvrir les offres.

| Position de l'offre | Note $n_i$ |
|---|---|
| niveau atteint : $r \leq 0$ | 4 |
| premier tiers de la tolérance : $0 < r \leq 1/3$ | 3 |
| deuxième tiers : $1/3 < r \leq 2/3$ | 2 |
| dernier tiers : $2/3 < r \leq 1$ | 1 |
| hors limite : $r > 1$ | 0, à négocier |
| hors limite sur un critère F0 | offre éliminée |

Pour un critère F0, $x_L = x_N$ et $r$ n'existe pas. On compare alors $x$ au niveau : atteint, la note vaut 4 ; manqué, l'offre est éliminée, quelles que soient ses autres notes.

On combine les notes avec les poids $w_i$ du tri croisé, ramenés aux critères comparés pour que leur somme vaille 1. La **note globale** et la **satisfaction** valent :

$$N = \sum_i w_i \, n_i \qquad S = \frac{N}{4}$$

La satisfaction $S$ va de 0 à 1. C'est le numérateur de la valeur $V = S / C$ vue dans le premier cours du fil.

**Ce que cela représente.**

- **Données.** Deux critères pesant $w_1 = 0{,}6$ et $w_2 = 0{,}4$, notés $n_1 = 4$ et $n_2 = 2$.
- **Résultat.** $N = 0{,}6 \times 4 + 0{,}4 \times 2 = 3{,}2$ et $S = 3{,}2 / 4 = 0{,}8$.
- **Interprétation.** L'offre satisfait le besoin à 80 % au sens de cette grille ; ce chiffre ne vaut que pour comparer des offres notées de la même façon.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Critère d'appréciation | grandeur observée pour juger une fonction | cadence au nouveau format |
| Niveau $x_N$ | valeur visée, avec son unité et son sens | ≥ 24 palettes/h |
| Limite d'acceptation $x_L$ | valeur au-delà de laquelle le besoin n'est plus satisfait | 20 min pour le changement de format |
| Classe F0 à F3 | flexibilité : nulle, faible, moyenne, forte | F0 pour la cadence |
| $e = (x - x_N)/x_N$ | écart relatif d'une offre au niveau | $\approx 0{,}133$ pour 17 min |
| $r = (x - x_N)/(x_L - x_N)$ | part de la tolérance consommée | $0{,}4$ pour 17 min |
| $n_i$ | note d'un critère, de 0 à 4 | 2 pour 17 min |
| $w_i$ | poids du critère, issu du tri croisé | 0,15 pour le changement de format |
| $N = \sum w_i n_i$ | note globale pondérée, sur 4 | 2,80 pour l'offre P |
| $S = N/4$ | satisfaction du besoin, de 0 à 1 | 0,70 pour l'offre P |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et validation<br/>bête à cornes"] --> B["Milieu extérieur<br/>diagramme pieuvre"]
    B --> C["Fonctions de service<br/>et tri croisé"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
    D --> F["Notation<br/>des offres"]
    E --> G["Consultation<br/>des fournisseurs"]
```

Ce cours reprend les fonctions et les poids du cours précédent. Il leur ajoute critères, niveaux et classes, qui formeront le cœur du cahier des charges fonctionnel.

La notation des offres sert lors de la consultation des fournisseurs, traitée dans [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md). Chaque critère deviendra un essai de réception du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md). Un critère F0 manqué est un risque majeur du projet, à suivre dans le registre des [risques](../../management-de-projet/fil-4-pilotage/risques.md).

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Besoin et consultation**. Il reçoit l'événement `Fonctions de service priorisées`. Il transmet l'événement `Critères d'acceptation définis` : chaque critère, son niveau, sa limite et sa classe.

# Exemple travaillé

AeroRive reçoit une première offre, l'offre P. On la juge sur cinq critères, un par fonction pesée dans l'[exercice 5 du cours précédent](fonctions-de-service.md#exercice-5-six-fonctions-a-hierarchiser). Les poids du tri croisé y sont repris tels quels : 35 %, 35 %, 15 %, 10 % et 5 %.

| Critère | Fonction | Niveau | Limite | Classe | Poids $w_i$ | Offre P |
|---|---|---|---|---|---|---|
| C1 cadence au nouveau format | FP1 | ≥ 24 palettes/h | 24 palettes/h | F0 | 0,35 | 25 palettes/h |
| C2 niveau sonore au poste | FC6 | ≤ 75 dB(A) | 78 dB(A) | F1 | 0,35 | 76,5 dB(A) |
| C3 temps de changement de format | FC8 | ≤ 15 min | 20 min | F2 | 0,15 | 17 min |
| C4 durée de formation de l'opérateur | FC1 | ≤ 2 jours | 4 jours | F3 | 0,10 | 3 jours |
| C5 maintenance préventive | FC2 | ≤ 2 h par semaine | 3 h par semaine | F2 | 0,05 | 1,5 h par semaine |

FC5 pèse 0 % : elle ne change pas la note, mais ses critères F0 restent contrôlés.

**Étape 1, contrôler le critère F0.** L'offre annonce 25 palettes/h pour un niveau de 24 : $25 \geq 24$. L'offre n'est pas éliminée et C1 reçoit la note 4.

**Étape 2, calculer $r$ pour les autres critères.** On applique la règle 4, $r_i = (x_i - x_{N,i})/(x_{L,i} - x_{N,i})$, critère par critère :

$$r_2 = \frac{76{,}5 - 75}{78 - 75} = 0{,}5 \qquad r_3 = \frac{17 - 15}{20 - 15} = 0{,}4$$

Les deux derniers critères donnent :

$$r_4 = \frac{3 - 2}{4 - 2} = 0{,}5 \qquad r_5 = \frac{1{,}5 - 2}{3 - 2} = -0{,}5$$

**Étape 3, noter.** La grille de la règle 5 donne $n_2 = 2$, $n_3 = 2$, $n_4 = 2$ et $n_5 = 4$, car $r_5 \leq 0$.

**Étape 4, pondérer.** On somme les produits poids × note :

:::: calcul Note globale de l'offre P
- [2] On applique $N = \sum_i w_i \, n_i$ aux cinq critères :

  $$N = 0{,}35 \times 4 + 0{,}35 \times 2 + 0{,}15 \times 2 + 0{,}10 \times 2 + 0{,}05 \times 4$$

- [3] Les cinq produits valent $1{,}40$ ; $0{,}70$ ; $0{,}30$ ; $0{,}20$ et $0{,}20$.
- [4] On les additionne de proche en proche : $1{,}40 + 0{,}70 = 2{,}10$, puis $2{,}10 + 0{,}30 = 2{,}40$, puis $2{,}40 + 0{,}20 + 0{,}20 = 2{,}80$.
- [1] Résultat :

  $$N = 2{,}80$$

::::

**Ce que cela représente.**

- **Données.** Notes $4$, $2$, $2$, $2$, $4$ ; poids $0{,}35$, $0{,}35$, $0{,}15$, $0{,}10$, $0{,}05$.
- **Résultat.** $N = 2{,}80$ et $S = 2{,}80 / 4 = 0{,}70$.
- **Interprétation.** L'offre P est recevable ; son point faible est le bruit, sur un critère qui pèse 35 % : c'est le premier sujet à négocier.

Ce programme note une offre. Remplacez les niveaux, les limites et l'offre par les vôtres :

```python run
WEIGHTS = [0.35, 0.35, 0.15, 0.10, 0.05]
LEVELS = [24, 75, 15, 2, 2]
LIMITS = [24, 78, 20, 4, 3]
OFFER_P = [25, 76.5, 17, 3, 1.5]
IS_MINIMUM = [True, False, False, False, False]
NOTE_MAX = 4
# (upper bound of r, note), rule 5
NOTE_GRID = [(0, 4), (1 / 3, 3), (2 / 3, 2), (1, 1)]

def grade(value, level, limit, is_minimum):
    """Return the 0-4 note, or None when a rigid (F0) criterion is missed."""
    if limit == level:
        reached = value >= level if is_minimum else value <= level
        return NOTE_MAX if reached else None
    ratio = (value - level) / (limit - level)
    for bound, note in NOTE_GRID:
        if ratio <= bound:
            return note
    return 0

criteria = zip(OFFER_P, LEVELS, LIMITS, IS_MINIMUM)
notes = [grade(*criterion) for criterion in criteria]
print("Notes de l'offre P :", notes)
if None in notes:
    print("Offre P éliminée : un critère F0 est manqué")
else:
    global_note = sum(weight * note for weight, note in zip(WEIGHTS, notes))
    satisfaction = global_note / NOTE_MAX
    line = f"Note globale N = {global_note:.2f} sur {NOTE_MAX}"
    print(line.replace(".", ","))
    print(f"Satisfaction S = {satisfaction:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : écrire un critère qui ne se mesure pas.
>
> **Copie fautive.** « La machine sera fiable et facile à nettoyer. »
>
> **Diagnostic.** Avec quel instrument le vérifie-t-on le jour de la réception ? Aucun.
>
> **Correction.** « Disponibilité d'au moins 95 % sur 10 jours » et « nettoyage en 20 min au plus, au chronomètre ».

> **Piège n°2** : additionner les notes avant de regarder les critères F0.
>
> **Copie fautive.** « L'offre A a 2,60 et l'offre B a 2,45, donc on achète A. »
>
> **Diagnostic.** L'offre A manque la cadence imposée. La moyenne a caché ce défaut.
>
> **Correction.** On contrôle d'abord les F0. Une offre qui en manque un sort de la comparaison.

> **Piège n°3** : se tromper de sens.
>
> **Copie fautive.** « Disponibilité : 94 % pour 95 % demandés. L'écart est négatif, donc c'est mieux. »
>
> **Diagnostic.** Une disponibilité se veut haute. Un écart négatif est ici un manque.
>
> **Correction.** On utilise $r$, qui tient compte du sens : $r = (94 - 95)/(93 - 95) = 0{,}5$. L'offre consomme la moitié de la tolérance.

> **Piège n°4** : oublier les conditions de la mesure.
>
> **Copie fautive.** « Niveau sonore de 75 dB(A) au plus. »
>
> **Diagnostic.** Machine seule, ou avec le reste de l'atelier ? À vide, ou en production ? Chacun choisira ce qui l'arrange.
>
> **Correction.** « 75 dB(A) au plus, au poste de l'opérateur, machine en production, tout le reste de l'atelier arrêté. »

> **Piège n°5** : écrire la règle de notation après avoir lu les offres.
>
> **Copie fautive.** Le fournisseur préféré est second. On augmente le poids du critère où il est bon.
>
> **Diagnostic.** La grille ne compare plus, elle justifie un choix déjà fait.
>
> **Correction.** Les niveaux, les limites, les poids et la grille de notes sont datés **avant** l'ouverture des offres.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remplacer les mots vagues

**Difficulté : 1/5**

Voici cinq souhaits de l'atelier pour un chariot qui transporte des bacs :

- **a.** « Il doit être léger à pousser. »
- **b.** « Il doit porter 150 kg. »
- **c.** « Il doit être maniable. »
- **d.** « Il doit être solide. »
- **e.** « Il doit être beau. »

1. Quel souhait est déjà un critère avec son niveau ?
2. Proposer, pour a, c et d, une grandeur et un moyen de la mesurer.
3. Que faire de e ?

**Solution**

1. Le souhait **b**. Il manque seulement le sens : « au moins 150 kg ».

2. Par exemple :

| Souhait | Grandeur | Moyen de mesure |
|---|---|---|
| a. léger à pousser | effort pour démarrer, en newtons, chariot chargé | dynamomètre |
| c. maniable | largeur de couloir pour faire demi-tour, en mètres | mètre ruban |
| d. solide | nombre de passages sur un seuil de 10 mm sans casse | comptage |

3. C'est une fonction d'estime. On ne la mesure pas avec un instrument : on interroge les utilisateurs, ou on la retire.

## Exercice 2 — Au moins ou au plus ?

**Difficulté : 2/5**

Voici quatre critères d'une pompe de chantier.

| Critère | Niveau | Limite |
|---|---|---|
| débit | 12 m³/h | 11 m³/h |
| masse | 25 kg | 28 kg |
| autonomie | 8 h | 8 h |
| bruit | 70 dB(A) | 66 dB(A) |

1. Pour chaque critère, dire si le niveau est un minimum ou un maximum.
2. Une ligne contient une erreur. Laquelle ?
3. Quel critère est de classe F0 ? Comment le voit-on ?

**Solution**

1. Débit et autonomie : des minimums, « au moins ». Masse et bruit : des maximums, « au plus ».

2. Le **bruit**. La limite doit être moins bonne que le niveau, donc plus bruyante. Les deux valeurs sont inversées : niveau 66 dB(A), limite 70 dB(A).

3. L'**autonomie** : la limite est égale au niveau, donc aucun écart n'est permis.

**À retenir.** Minimum : la limite est au-dessous du niveau. Maximum : elle est au-dessus.

## Exercice 3 — Une feuille entre les couches

**Difficulté : 2/5**

Un fournisseur propose de poser une feuille de 3 mm entre deux couches de cartons, pour stabiliser la palette. La hauteur de la palette chargée est un critère F0 : 1 144 mm au plus. La palette vide mesure 144 mm.

1. Calculer la hauteur au format actuel (5 couches de 200 mm) et au nouveau format (6 couches de 160 mm).
2. La proposition est-elle acceptable ?
3. Que peut proposer le fournisseur ?

**Solution**

1. Entre $n$ couches, il y a $n - 1$ feuilles. Format actuel : $144 + 5 \times 200 + 4 \times 3 = 1\,156$ mm. Nouveau format : $144 + 6 \times 160 + 5 \times 3 = 1\,119$ mm.

2. Non. Le format actuel dépasse de 12 mm, et un critère F0 ne se négocie pas.

3. Il peut garder les feuilles pour le nouveau format, qui laisse 25 mm. Pour le format actuel, il doit stabiliser la palette autrement.

**Attention.** Compter 5 feuilles pour 5 couches est l'erreur habituelle : il n'y a rien à poser au-dessus de la dernière.

## Exercice 4 — Situer une offre dans la tolérance

**Difficulté : 3/5**

Le fournisseur Q annonce un changement de format en 16 min, une disponibilité de 93,5 % et un encombrement de 30 m². Les niveaux et les limites sont ceux de la règle 3.

1. Calculer $r$ pour chaque critère.
2. Chaque valeur respecte-t-elle sa limite ?
3. Noter chaque critère sur 4.

**Solution**

| Critère | Calcul de $r$ | $r$ | Note |
|---|---|---|---|
| changement de format | $(16 - 15)/(20 - 15)$ | 0,2 | 3 |
| disponibilité | $(93{,}5 - 95)/(93 - 95)$ | 0,75 | 1 |
| encombrement | $(30 - 25)/(30 - 25)$ | 1 | 1 |

Les trois valeurs respectent leur limite, car aucun $r$ ne dépasse 1. L'encombrement est pile à la limite : c'est accepté.

**À retenir.** Il manque 1,5 point de disponibilité, et l'on a déjà perdu trois quarts de la tolérance. Un petit écart peut être grave si la tolérance est étroite.

## Exercice 5 — Choisir entre deux offres

**Difficulté : 4/5**

AeroRive compare deux offres, A et B, avec les critères de l'exemple travaillé.

| Critère | Poids | Offre A | Offre B |
|---|---|---|---|
| C1 cadence (F0, ≥ 24 palettes/h) | 0,35 | 22 | 26 |
| C2 niveau sonore (≤ 75 dB(A), limite 78) | 0,35 | 73 | 76,5 |
| C3 changement de format (≤ 15 min, limite 20) | 0,15 | 12 | 19 |
| C4 formation (F3, ≤ 2 jours, limite 4) | 0,10 | 2 | 5 |
| C5 maintenance (≤ 2 h par semaine, limite 3) | 0,05 | 1 | 1,5 |

1. Contrôler le critère F0.
2. Calculer la note globale des deux offres, comme si aucune n'était éliminée.
3. Quelle offre retenir ?
4. Le fournisseur B ramène la formation à 3 jours. Que devient sa note ?

**Solution**

1. A annonce 22 palettes/h pour 24 demandées : **éliminée**. B passe.

2. A obtient 0, 4, 4, 4 et 4, donc $N_A = 4 \times (1 - 0{,}35) = 2{,}60$. Pour B, les valeurs de $r$ sont 0,5 ; 0,8 ; 1,5 et $-0{,}5$. Les notes valent 4, 2, 1, 0 et 4 :

$$N_B = 0{,}35 \times 4 + 0{,}35 \times 2 + 0{,}15 \times 1 + 0{,}10 \times 0 + 0{,}05 \times 4 = 2{,}45$$

3. **B**, malgré sa note plus basse. La formation dépasse sa limite, mais elle est classée F3 : on négocie.

4. À 3 jours, $r = 0{,}5$ et la note passe de 0 à 2. B gagne $0{,}10 \times 2 = 0{,}20$ et atteint **2,65**, soit une satisfaction de $2{,}65/4 \approx 0{,}66$.

![Offres A et B face aux niveaux et limites des cinq critères : cadence 22 et 26 palettes/h pour un niveau de 24 ; niveau sonore 73 et 76,5 dB(A) ; changement de format 12 et 19 min ; formation 2 et 5 jours ; maintenance 1 et 1,5 h par semaine](img/cr-pivot-offres.svg)

**Sur le graphe.**

- **Bande vert pâle.** Elle va du niveau à la limite : c'est la tolérance.
- **Ligne C1.** Pas de bande, car le critère est F0. Le point bleu est du mauvais côté.
- **Interprétation.** A est meilleure sur quatre critères, et elle manque le seul qui ne se négocie pas.

![Notes globales pondérées : offre A, 2,60 sur 4 mais éliminée ; offre B, 2,45 sur 4, retenue](img/cr-pivot-notes.svg)

**Sur le graphe.**

- **Barre pâle.** La note de A, calculée seulement pour comparer.
- **Segment violet.** La cadence apporte 1,40 à B et rien à A.
- **Interprétation.** Une bonne moyenne peut cacher une machine qui ne tient pas la ligne.

## Exercice 6 — Cinq centièmes d'écart

**Difficulté : 4/5**

Une offre C arrive. Elle annonce 24 palettes/h, 75,9 dB(A), 19 min, 5 jours et 2,5 h par semaine. L'offre B, négociée, vaut 2,65.

1. Calculer la note globale de C. Quelle offre passe en tête ?
2. Le sonomètre du fournisseur est juste à 1 dB près. Que devient la note de C si le bruit réel est de 76,9 dB(A) ?
3. Que devient celle de B si son bruit réel est de 75,5 dB(A), et non de 76,5 ?
4. Que dire à la réunion ?

**Solution**

1. Les valeurs de $r$ sont 0,3 ; 0,8 ; 1,5 et 0,5. Les notes valent 4, 3, 1, 0 et 2 :

$$N_C = 1{,}40 + 1{,}05 + 0{,}15 + 0 + 0{,}10 = 2{,}70$$

   C passe en tête, de 0,05.

2. À 76,9 dB(A), $r \approx 0{,}63$ et la note passe de 3 à 2. Il reste $2{,}70 - 0{,}35 = 2{,}35$.

3. À 75,5 dB(A), $r \approx 0{,}17$ et la note passe de 2 à 3 : $2{,}65 + 0{,}35 = 3{,}00$.

4. Un seul décibel d'erreur déplace une note de 0,35, sept fois l'écart entre B et C. **La grille ne sait pas les départager.** On demande une mesure de bruit faite de la même façon chez les deux fournisseurs, puis on recalcule.

**À retenir.** Une note avec deux décimales n'est pas précise au centième. Avant de conclure, on change une donnée de son incertitude et l'on regarde si l'ordre tient.

## Exercice 7 — Deux bruits qui s'ajoutent (exercice pivot : logarithme)

**Difficulté : 5/5**

Au poste de l'opérateur, l'atelier fait déjà 75 dB(A), machine arrêtée. L'offre P annonce 76,5 dB(A) pour la machine **seule**. La limite est de 78 dB(A).

Un niveau sonore se calcule avec l'intensité du son, $I$, c'est-à-dire la puissance reçue par unité de surface :

$$L = 10 \log_{10}\!\left(\frac{I}{I_0}\right)$$

où $I_0$ est une intensité de référence. Quand deux machines tournent, leurs **intensités** s'additionnent, pas leurs décibels.

1. Exprimer $I/I_0$ en fonction de $L$.
2. Passer de 75 à 78 dB(A) : par combien l'intensité est-elle multipliée ? Comparer avec l'écart relatif de la règle 4.
3. Exprimer, en symboles, le niveau total $L$ de deux bruits $L_1$ et $L_2$.
4. Calculer le niveau au poste quand la machine P tourne. La limite est-elle tenue ?
5. Quel bruit la machine seule peut-elle faire au plus ?
6. Réécrire le critère.

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : $\log_{10}(x) = y$ équivaut à $x = 10^{y}$.

**Solution**

1. On divise par 10, puis on prend la puissance de 10 : $I/I_0 = 10^{L/10}$.

2. Le rapport des deux intensités vaut $10^{(78 - 75)/10} = 10^{0{,}3} \approx 2{,}0$. L'écart relatif, lui, vaut $3/75 = 4$ %. « 4 % de plus » cache **deux fois plus** d'intensité.

3. Les intensités s'additionnent, puis on revient aux décibels :

$$L = 10 \log_{10}\!\left(10^{L_1/10} + 10^{L_2/10}\right)$$

4. Avec 75 et 76,5 :

$$L = 10 \log_{10}\!\left(10^{7{,}5} + 10^{7{,}65}\right) \approx 78{,}8 \text{ dB(A)}$$

   **La limite est dépassée**, alors que la machine seule la respecte.

5. On cherche $L_2$ pour un total de 78 :

$$L_2 = 10 \log_{10}\!\left(10^{7{,}8} - 10^{7{,}5}\right) \approx 75{,}0 \text{ dB(A)}$$

   Deux bruits égaux de 75 donnent 78 : on retrouve la question 2.

6. Deux écritures évitent le litige :

   - « machine seule : 75 dB(A) au plus, au poste, en production » ;
   - ou « machine et atelier ensemble : 78 dB(A) au plus, au poste ».

**Décision.** AeroRive choisit la première : le fournisseur n'est responsable que de sa machine, et l'essai se fait aussi chez lui. L'offre P doit gagner 1,5 dB(A).

Ce programme additionne des niveaux sonores. Remplacez les valeurs par celles de votre poste :

```python run
from math import log10

WORKSHOP_DB = 75.0
MACHINE_DB = 76.5
LIMIT_DB = 78.0

def add_levels(*levels):
    """Additionne les intensités, puis revient aux décibels."""
    return 10 * log10(sum(10 ** (level / 10) for level in levels))

total = add_levels(WORKSHOP_DB, MACHINE_DB)
print(f"au poste : {total:.1f} dB(A)".replace(".", ","))
allowed = 10 * log10(10 ** (LIMIT_DB / 10) - 10 ** (WORKSHOP_DB / 10))
print(f"machine seule, au plus : {allowed:.1f} dB(A)".replace(".", ","))
```

![Exercice 7 : niveau sonore total au poste selon le bruit de la machine seule, avec un atelier à 75 dB(A) ; la courbe atteint la limite de 78 pour une machine à 75, et 78,8 pour l'offre P à 76,5](img/cr-ex-bruit.svg)

**Sur le graphe.**

- **Courbe bleue.** À gauche, elle reste collée à 75 : une machine silencieuse ne change rien.
- **Point vert.** Une machine à 75 dB(A) atteint pile la limite.
- **Point orange.** L'offre P se trouve au-dessus du trait rouge.
- **Interprétation.** Un niveau sans ses conditions de mesure ne veut rien dire.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « La machine doit être compacte. » Quelle grandeur mesurer à la place ?
2. Une disponibilité a un niveau de 95 % et une limite de 93 %. Le niveau est-il un minimum ou un maximum ?
3. Que veut dire la classe F0 ?
4. Niveau 10 min, limite 14 min, offre 12 min. Que vaut $r$ ?
5. Une offre a la meilleure note, mais manque un critère F0. Peut-on la choisir ? Répondez par oui ou non et justifiez.

**Solution**

1. **Une surface au sol, en m².** À revoir : [Règle 1](#regle-1-choisir-un-critere-mesurable).
2. **Un minimum.** La limite est au-dessous du niveau. À revoir : [Règle 2](#regle-2-fixer-le-niveau-et-sa-limite).
3. **Aucune marge.** La limite est égale au niveau. À revoir : [Règle 3](#regle-3-classer-la-flexibilite-de-f0-a-f3).
4. **0,5.** $(12 - 10)/(14 - 10) = 0{,}5$. À revoir : [Règle 4](#regle-4-situer-une-offre-entre-le-niveau-et-la-limite).
5. **Non.** La moyenne cache le défaut. À revoir : [Règle 5](#regle-5-noter-chaque-critere-puis-ponderer).

## L'essentiel

- Un critère est une grandeur, avec son unité, son instrument et ses conditions de mesure.
- Le niveau dit la valeur visée. La limite dit la moins bonne valeur acceptée.
- F0 : impératif. F3 : simple souhait.
- La part de la tolérance consommée par une offre :
  - $\boldsymbol{r = \dfrac{x - x_N}{x_L - x_N}}$
- On contrôle les F0, puis on note, puis on pondère :
  - $\boldsymbol{N = \sum_i w_i \, n_i}$
- Un petit écart entre deux notes ne départage pas deux offres.
- Image mentale : une porte et un couloir. Le critère F0 est une porte, on passe ou on ne passe pas. Les autres sont un couloir, où l'on est plus ou moins loin de l'entrée.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Rendre une fonction vérifiable | une grandeur + une unité + un instrument + des conditions | Règle 1, piège 4 |
| Placer la limite | minimum : au-dessous du niveau ; maximum : au-dessus | Règle 2, exercice 2 |
| Dire ce qui se négocie | F0 impératif, F1 peu, F2 moyennement, F3 souhait | Règle 3 |
| Situer une offre | (offre − niveau) ÷ (limite − niveau) | Règle 4 |
| Lire ce résultat | 0 ou moins : niveau atteint ; de 0 à 1 : accepté ; plus de 1 : hors limite | Règle 4 |
| Comparer des offres | éliminer sur les F0, puis additionner poids × note | Règle 5 |
| Juger si l'écart est réel | changer une donnée de son incertitude et recalculer | Exercice 6 |
| Additionner deux bruits | deux bruits égaux : 3 dB de plus ; sinon, additionner les intensités | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : tableau des fonctions, critères, niveaux et classes de flexibilité.
- [*Bruit : définitions*, Institut national de recherche et de sécurité (INRS)](https://www.inrs.fr/risques/bruit/definitions.html) : décibel pondéré A, sonomètre et addition des niveaux sonores.

## Vidéos et liens

- [Vidéos : critère, niveau et flexibilité (YouTube)](https://www.youtube.com/results?search_query=crit%C3%A8re+niveau+flexibilit%C3%A9+cahier+des+charges+fonctionnel)
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
