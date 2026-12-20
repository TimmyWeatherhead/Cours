---
id: Timmy-IND-ABE-MEXT-001
titre: Le milieu extérieur et le diagramme pieuvre
niveau: intermediaire
classe: BAC+1
tags: [but-gmp, analyse-fonctionnelle, milieu-exterieur, diagramme-pieuvre, cycle-de-vie]
ordre: 2
resume: Un produit vit dans un atelier, au contact de personnes, de matières, d'autres machines et d'énergies. On découpe sa vie en situations, on liste pour chacune les éléments du milieu extérieur, puis le diagramme pieuvre relie ces éléments au produit par des fonctions principales et des fonctions contraintes.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : NF EN 16271, norme française (NF) reprenant la norme européenne (EN) d'expression fonctionnelle du besoin, et NF EN 17952 (analyse fonctionnelle)** · **Vient de** : [Le besoin et sa validation : la bête à cornes](besoin-bete-a-cornes.md) · **Sert à** : [Les fonctions de service et leur hiérarchie](fonctions-de-service.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 1 « Déterminer le besoin d'un client dans un cas simple » ; ressource R1.04 « Ingénierie de construction mécanique » ; situation d'apprentissage et d'évaluation (SAÉ) « Analyse de produit grand public » du semestre 1 ; référentiel du métier : NF EN 1325 et NF EN 16271

**À la fin de ce cours, vous saurez :**

- distinguer une fonction principale d'une fonction contrainte (exercice 1) ;
- calculer le nombre de paires à examiner, et le réduire en triant la liste (exercices 2 à 4) ;
- contrôler une pieuvre et trouver ce qui manque (exercice 5) ;
- tracer la pieuvre complète d'une machine et décider si elle est prête (exercice 6) ;
- estimer combien d'éléments ont été oubliés (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations servent à approfondir : vous pouvez les passer à la première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : une machine ne vit pas seule

Le besoin d'AeroRive est validé : il faut constituer des palettes de cartons sans port de charge. Le futur moyen de palettisation reste pourtant une case vide. On ne sait pas encore avec quoi il sera en contact.

Or une machine pensée seulement pour produire devient vite pénible au quotidien. Le carter se démonte mal pour le nettoyage. L'armoire électrique bloque l'allée du cariste, et le changement de format prend une heure. Chacun de ces défauts vient d'un oubli : on a ignoré une partie de l'environnement du produit.

Ce cours répond à cet oubli en deux temps. On liste d'abord tout ce qui entoure le produit, à chaque moment de sa vie. On relie ensuite cet entourage au produit par des fonctions, sur un dessin appelé diagramme pieuvre.

::: facile
Une machine touche des **personnes**, des **matières** et d'autres machines.
Un oubli dans cette liste coûte cher plus tard.
On fait donc la **liste complète** de ce qui entoure la machine.
:::

## Le cycle de vie : le produit traverse plusieurs situations

Le **cycle de vie** d'un produit va de sa livraison à son démantèlement. On le découpe en **situations de vie** : des moments où le produit est utilisé d'une seule façon, avec le même entourage.

Pour un moyen de production, on retrouve presque toujours les mêmes situations : livraison et installation, production normale, changement de format, nettoyage, maintenance, arrêt et démantèlement. La production normale occupe presque tout le temps. Les autres situations durent peu, mais elles décident souvent du confort de l'atelier.

::: facile
La vie d'une machine a plusieurs **moments**.
On l'installe, puis elle produit.
On la règle, on la nettoie, on la répare.
À la fin, on la démonte.
Chaque moment s'appelle une **situation de vie**.
:::

## Le milieu extérieur : ce qui entoure le produit

Dans une situation de vie donnée, le **milieu extérieur** est l'ensemble de ce qui agit sur le produit ou subit son action. Chacune de ses parties est un **élément du milieu extérieur (EME)** : une personne, une matière, une autre machine, une énergie, l'ambiance, le sol, une exigence de sécurité.

Le diagramme pieuvre de la méthode APTE (application aux techniques d'entreprise) place le produit au centre et ces éléments autour. Les liens entre eux sont les **fonctions de service** : ce que le produit doit faire pour son entourage. Le cours suivant apprend à les classer.

::: facile
Le **milieu extérieur** est tout ce qui touche la machine.
On dessine la machine au centre.
On dessine son entourage autour.
On trace des traits entre la machine et son entourage.
Ces traits sont les **fonctions**.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | La pieuvre… | Quoi faire |
|---|---|---|
| Machine en contact avec des personnes et d'autres machines | **aide** : elle montre les contacts oubliés | une pieuvre par situation de vie importante |
| Produit que l'on remplace à l'identique | **aide un peu** | vérifier seulement ce qui a changé autour de lui |
| Discussion entre métiers différents | **aide** : un dessin se lit plus vite qu'un texte | la tracer en réunion, au tableau |
| Petite pièce avec deux ou trois contacts | **gêne** : le dessin n'apprend rien | écrire la liste des fonctions |
| Solution déjà choisie | **gêne** : la question n'est plus « quoi », mais « comment » | passer à l'[analyse interne](../fil-2-analyse-technique/analyse-fonctionnelle-interne.md) |

::: facile
La pieuvre sert à ne rien oublier.
Elle est utile pour une machine entourée de monde.
Pour une petite pièce, une liste suffit.
:::

# Les règles et les outils

## Règle 1 : découper la vie du produit en situations

Cette règle évite de ne penser qu'à la production. On parcourt la vie du produit dans l'ordre chronologique. On ouvre une nouvelle situation dès que l'entourage du produit change : une autre personne intervient, une autre matière arrive, une énergie est coupée.

![Cycle de vie du moyen de palettisation : six situations de vie, livraison et installation, puis production normale reliée au changement de format, au nettoyage et à la maintenance, puis arrêt et démantèlement ; la production normale et la maintenance sont encadrées en bleu](img/me-cycle-de-vie.svg)

**Sur le schéma.**

- **Flèches noires.** Elles suivent la vie du produit, de la livraison et l'installation (S1) jusqu'à l'arrêt et au démantèlement (S6).
- **Flèches grises doubles.** Le changement de format (S3), le nettoyage (S4) et la maintenance (S5) partent de la production normale (S2) et y reviennent.
- **Cadres bleus.** La production normale et la maintenance sont les deux pieuvres tracées dans ce cours.
- **Interprétation.** Chaque case porte des exemples d'éléments différents : un seul diagramme ne peut pas décrire les six situations.

Au minimum, on trace la pieuvre de la production normale et celle de la maintenance. Les autres se tracent dès qu'elles apportent un élément nouveau, comme les poussières d'emballage au nettoyage.

## Règle 2 : lister les éléments sans citer de solution

Cette règle évite deux erreurs : oublier un voisin de la machine, et cacher une solution dans la liste. Pour chaque situation, on passe en revue sept familles d'éléments.

| Famille | Question à se poser | Exemples chez AeroRive |
|---|---|---|
| Personnes | qui agit sur le produit ou à côté de lui ? | opérateur de conditionnement, technicien de maintenance, cariste |
| Matières | qu'est-ce que le produit reçoit ou rend ? | cartons, palettes EUR (palettes européennes) |
| Autres équipements | quelle machine est en contact ? | convoyeur à rouleaux amont, transpalette électrique, filmeuse |
| Énergies | qu'est-ce qui est disponible dans l'atelier ? | 400 V triphasé, air comprimé à 6 bar |
| Ambiance | dans quel air le produit travaille-t-il ? | poussières d'emballage, 5 à 30 °C |
| Sol | sur quoi le produit repose-t-il ? | dalle de l'atelier |
| Exigences de sécurité | quelles règles protègent les personnes ? | exigences de sécurité des machines |

Un élément du milieu extérieur existe **avant** le produit et **quelle que soit** la solution choisie. Ce test écarte les solutions déguisées.

- **« Air comprimé à 6 bar » est un élément.** Le réseau existe déjà dans l'atelier, que la machine l'utilise ou non.
- **« Ventouses de préhension » n'en est pas un.** Elles n'existent que si l'on choisit une solution à ventouses.
- **« Service des achats » n'en est pas un en production.** Il signe la commande, mais il ne touche jamais le produit pendant qu'il palettise.

La masse et la cadence des cartons viennent du cours précédent : 12 kg et 20 cartons par minute. Elles accompagnent l'élément « cartons » dans la liste.

## Règle 3 : tracer la pieuvre, fonctions principales et fonctions contraintes

Cette règle évite de mélanger ce que le produit doit faire et ce qu'il doit supporter. Le diagramme pieuvre relie le produit à ses éléments par deux sortes de traits.

- **Fonction principale (FP).** Elle relie **deux** éléments du milieu extérieur **par l'intermédiaire du produit**. Le produit sert de pont entre eux : c'est sa raison d'être.
- **Fonction contrainte (FC).** Elle relie le produit à **un seul** élément. Le produit doit s'adapter à cet élément, le respecter ou lui résister.

Les deux sortes sont des **fonctions de service**. La norme NF EN 16271 réserve le mot « contrainte », employé seul, à une limite imposée au concepteur. Une fonction contrainte, elle, reste un service rendu à un élément.

Chaque fonction s'écrit avec un verbe à l'infinitif, sans solution, comme le but de la bête à cornes. Par exemple, « permettre au cariste d'évacuer les palettes pleines » est une fonction principale. « Utiliser l'énergie électrique 400 V triphasé » est une fonction contrainte.

![Principe du diagramme pieuvre : le produit au centre ; FP1 (fonction principale, en bleu) relie l'élément A à l'élément B en passant par le produit ; FC1 (vers C) et FC2 (vers D), fonctions contraintes en orange, relient le produit à un seul élément](img/me-pieuvre-principe.svg)

**Sur le schéma.**

- **Trait bleu FP1 (fonction principale).** Il part de l'élément A, entre dans le produit et ressort vers l'élément B : les deux moitiés portent la même étiquette.
- **Traits orange FC1 (contrainte) et FC2 (contrainte).** Chacun relie le produit à un seul élément, C ou D.
- **Ellipse violette.** Le produit, désigné sans technologie.
- **Interprétation.** Pour reconnaître la sorte de fonction, on compte les éléments touchés par le trait : deux pour une FP, un pour une FC.

## Règle 4 : examiner toutes les paires d'éléments

Cette règle évite d'oublier une fonction principale. Une telle fonction relie deux éléments. On prend donc les éléments **deux par deux**, et pour chaque paire on demande : « le produit doit-il agir entre ces deux éléments ? »

Avec $n$ éléments, le nombre de paires vaut :

$$N_p = \frac{n(n - 1)}{2}$$

::: demonstration Le nombre de paires

**Données.** Un ensemble de $n$ éléments, avec $n \geq 2$.

**On cherche.** Le nombre $N_p$ de paires différentes.

**Raisonnement.** Démonstration directe : on compte les choix, puis on retire les doublons.

:::: calcul Compter les choix

- [3] On choisit un premier élément parmi $n$, puis un second parmi les $n - 1$ autres :

  $$C = n(n - 1)$$

- [4] Ce nombre compte la paire (A, B), puis la paire (B, A), alors que c'est la même. Chaque paire est comptée deux fois :

  $$C = 2 N_p$$

- [1] On divise par 2 :

  $$N_p = \frac{n(n - 1)}{2}$$

::::

**Conclusion.** Pour $n$ éléments, il y a $n(n-1)/2$ paires à examiner.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, partie I.4.3, nombre d'arêtes du graphe complet](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** La liste brute compte 13 éléments. Après le tri de la règle 2, il en reste 11.
- **Résultat.** $N_p = 13 \times 12 / 2 = 78$ paires avant le tri, et $N_p = 11 \times 10 / 2 = 55$ après.
- **Interprétation.** Écarter deux éléments inutiles évite 23 questions. On trie donc la liste **avant** d'examiner les paires.

![Nombre de paires à examiner, n(n − 1)/2, pour n = 2 à 13 éléments du milieu extérieur : 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66 et 78 ; la barre orange n = 11 (55 paires) est la pieuvre de production normale, la barre grise n = 13 (78 paires) la liste brute](img/me-paires.svg)

**Sur le graphe.**

- **Barres bleues.** Elles montent de plus en plus vite : 10 paires pour 5 éléments, 45 pour 10.
- **Barre orange.** La pieuvre de production normale, $n = 11$ et 55 paires.
- **Barre grise.** La liste brute avant tri, $n = 13$ et 78 paires.
- **Interprétation.** Le nombre de paires croît comme le carré de $n$ : doubler la liste multiplie environ par quatre le travail d'examen.

## Règle 5 : contrôler la pieuvre par un double comptage

Cette règle évite de valider un dessin faux ou incomplet. Elle tient en deux contrôles.

**Premier contrôle : aucun élément seul.** Chaque élément porte au moins une fonction. Sinon, il est inutile, ou l'on a oublié une fonction.

**Second contrôle : les deux comptes sont égaux.** On note $d_i$ le nombre de fonctions qui touchent l'élément $i$, $N_{FP}$ le nombre de fonctions principales et $N_{FC}$ le nombre de fonctions contraintes. On doit trouver :

$$\sum_i d_i = 2N_{FP} + N_{FC}$$

::: demonstration Pourquoi les deux comptes sont égaux

**Données.** Une pieuvre avec $N_{FP}$ fonctions principales et $N_{FC}$ fonctions contraintes. Une fonction principale touche deux éléments, une fonction contrainte un seul.

**On cherche.** La somme des nombres $d_i$.

**Raisonnement.** Démonstration directe : on compte de deux façons les contacts entre une fonction et un élément.

:::: calcul Compter les contacts

- [3] Élément par élément, l'élément $i$ apporte $d_i$ contacts :

  $$K = \sum_i d_i$$

- [3] Fonction par fonction, une fonction principale apporte 2 contacts, une fonction contrainte 1 :

  $$K = 2N_{FP} + N_{FC}$$

- [4] On a compté les mêmes contacts, donc les deux nombres $K$ sont égaux.

- [1] On obtient l'égalité cherchée :

  $$\sum_i d_i = 2N_{FP} + N_{FC}$$

::::

**Conclusion.** Si les deux comptes diffèrent, une fonction est mal classée ou mal dessinée.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, théorème I.1, même double comptage pour les arêtes d'un graphe](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

Attention : le second contrôle ne voit pas un élément oublié. Il faut toujours faire les deux.

On retrouve ici la somme des degrés d'un [graphe](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md).

## Règle 6 : dire combien de fois chaque contact se produit

Cette règle évite de traiter de la même façon un contact par an et un contact toutes les deux minutes. À la cadence $c_p$, en palettes par heure, le temps disponible par palette vaut, en secondes :

$$t_p = \frac{3\,600}{c_p}$$

Sur un poste de durée $T$, en heures, le contact se répète $T \times c_p$ fois.

**Ce que cela représente.**

- **Données.** $c_p = 30$ palettes par heure, calculée dans le cours précédent, et un poste de 7 h.
- **Résultat.** $t_p = 3\,600/30 = 120$ s, et $7 \times 30 = 210$ palettes par poste.
- **Interprétation.** Le cariste vient 210 fois par poste : son passage doit être facile. Une panne rare accepte, elle, quelques vis à démonter.

Ces durées ne sont pas encore des exigences. Le cours [Critères, niveaux et flexibilité](criteres-niveaux-flexibilite.md) les transformera en critères chiffrés.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Cycle de vie | de la livraison au démantèlement du produit | six situations de vie |
| Situation de vie | moment où l'entourage du produit reste le même | production normale, maintenance |
| Élément du milieu extérieur | ce qui agit sur le produit ou subit son action | cartons, cariste, air comprimé à 6 bar |
| Fonction principale (FP) | relie deux éléments par l'intermédiaire du produit | permettre au cariste d'évacuer les palettes |
| Fonction contrainte (FC) | relie le produit à un seul élément | utiliser l'énergie électrique 400 V triphasé |
| $n$ | nombre d'éléments de la situation | 11 en production normale |
| $N_p = \dfrac{n(n - 1)}{2}$ | nombre de paires à examiner | 55 paires |
| $d_i$ | nombre de fonctions qui touchent l'élément $i$ | 3 pour les palettes EUR |
| $\sum d_i = 2N_{FP} + N_{FC}$ | contrôle du décompte | $14 = 2 \times 3 + 8$ |
| $t_p = 3\,600 / c_p$ | temps disponible par palette, en secondes | 120 s |
| $N_{\text{poste}} = T \times c_p$ | palettes par poste de durée $T$ (en h) | 210 palettes |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et validation<br/>bête à cornes"] --> B["Milieu extérieur<br/>diagramme pieuvre"]
    B --> C["Fonctions de service<br/>et contraintes"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
    B --> F["Parties prenantes<br/>du projet"]
```

Le [cours précédent](besoin-bete-a-cornes.md) a validé le besoin et nommé le produit sans solution. Ce cours lui donne un entourage : les situations de vie, leurs éléments et les fonctions qui les relient. La fonction principale de production prolonge le but de la bête à cornes.

Le cours suivant, [Les fonctions de service et leur hiérarchie](fonctions-de-service.md), reprend les fonctions de chaque pieuvre, les rédige et les classe. Les personnes de la liste sont aussi des [parties prenantes](../../management-de-projet/fil-1-predictif/parties-prenantes.md) du projet : elles valideront le cahier des charges.

## En conception logicielle : les événements du projet

La conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*) découpe un projet en zones qui ont chacune leur vocabulaire : les [contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md). Ce cours reste dans le contexte **Besoin et consultation**, ouvert par la bête à cornes.

Il reçoit l'événement `Besoin qualifié`. Il transmet l'événement `Milieu décrit` : les situations de vie, leurs éléments et les fonctions qui les relient.

# Exemple travaillé

AeroRive prépare la pieuvre de la situation maintenance. Le technicien de maintenance remplace les pièces d'usure pendant que la ligne 3 est arrêtée.

**Étape 1, lister les candidats.** La grille de la règle 2 donne 7 candidats : technicien de maintenance, opérateur de conditionnement, cartons, pièces de rechange, énergie électrique, air comprimé, exigences de sécurité des machines.

**Étape 2, trier.** La ligne est arrêtée et vidée : les cartons sont absents. L'opérateur reste hors de la zone consignée. On garde donc 5 éléments.

**Étape 3, compter les paires.** Avec $n = 5$, la règle 4 donne :

$$N_p = \frac{n(n - 1)}{2} = \frac{5 \times 4}{2} = 10$$

**Étape 4, examiner les paires.** Trois paires appellent une fonction principale, toutes autour du technicien. On les repère M1 à M3, avec M pour maintenance. Les codes FP et FC sont réservés à la liste du moyen de palettisation, commune à tout le fil.

- **M1 (technicien, pièces de rechange).** Permettre au technicien de remplacer les pièces d'usure.
- **M2 (technicien, énergie électrique).** Permettre au technicien de consigner l'énergie électrique. Consigner, c'est couper l'énergie et verrouiller la coupure avant d'intervenir.
- **M3 (technicien, air comprimé).** Permettre au technicien de purger l'air comprimé.

Les 7 autres paires n'en appellent pas. Les exigences de sécurité ne sont pas une matière sur laquelle le produit agit. Elles donnent une fonction contrainte, M4 « respecter les exigences de sécurité des machines ».

Le cours suivant résume M1 à M3 en une seule fonction de la liste commune : la fonction contrainte FC2 (permettre au technicien d'entretenir le poste).

![Pieuvre de la situation maintenance : cinq éléments, technicien de maintenance, pièces de rechange, énergie électrique 400 V, air comprimé 6 bar et exigences de sécurité des machines ; fonctions repérées M1 à M4 ; trois fonctions principales M1 à M3 en bleu partent du technicien, une fonction contrainte M4 en orange relie le produit aux exigences de sécurité](img/me-pieuvre-maintenance.svg)

**Sur le schéma.**

- **Traits bleus.** M1, M2 et M3 partent tous du technicien et ressortent vers les pièces, l'énergie électrique et l'air comprimé.
- **Trait orange.** M4 relie le produit aux seules exigences de sécurité.
- **Texte rouge.** Les deux candidats écartés : l'opérateur et les cartons.
- **Interprétation.** Le technicien porte trois fonctions : la maintenance se conçoit autour de lui.

**Étape 5, contrôler.** Le technicien porte 3 fonctions et chacun des 4 autres éléments en porte une :

$$\sum d_i = 3 + 1 + 1 + 1 + 1 = 7 = 2 \times 3 + 1$$

**Ce que cela représente.**

- **Données.** $N_{FP} = 3$, $N_{FC} = 1$, et chaque $d_i \geq 1$.
- **Résultat.** $\sum d_i = 7$ dans les deux calculs, et $3 + 1 = 4$ fonctions.
- **Interprétation.** Aucun élément n'est seul et les comptes sont égaux : la pieuvre de la maintenance est juste, avec 4 fonctions.

Le programme fait les deux contrôles. Remplacez les listes par celles de votre produit :

```python run
from itertools import combinations

ELEMENTS = ["technicien", "pièces de rechange", "énergie électrique",
            "air comprimé", "exigences de sécurité"]
MAIN_FUNCTIONS = {"M1": ("technicien", "pièces de rechange"),
                  "M2": ("technicien", "énergie électrique"),
                  "M3": ("technicien", "air comprimé")}
CONSTRAINTS = {"M4": "exigences de sécurité"}

pairs = list(combinations(ELEMENTS, 2))

degree = {element: 0 for element in ELEMENTS}
for first, second in MAIN_FUNCTIONS.values():
    degree[first] += 1
    degree[second] += 1
for element in CONSTRAINTS.values():
    degree[element] += 1

degree_sum = sum(degree.values())
expected_sum = 2 * len(MAIN_FUNCTIONS) + len(CONSTRAINTS)
missing = [element for element, count in degree.items() if count == 0]
function_count = len(MAIN_FUNCTIONS) + len(CONSTRAINTS)

print(f"Paires à examiner : {len(pairs)}")
print(f"Somme des d_i : {degree_sum}, 2 FP + FC = {expected_sum}")
if missing:
    print(f"Éléments sans fonction : {missing}")
else:
    print("Chaque élément porte une fonction")
print(f"Fonctions de la situation : {function_count}")
```

# Pièges classiques

> **Piège classique** : mettre une solution dans le milieu extérieur.
>
> **Copie fautive.** Éléments : « cartons, palettes, pince à ventouses, barrière immatérielle ».
>
> **Diagnostic.** Demandez « existe-t-il déjà dans l'atelier, même sans la machine ? ». La pince et la barrière n'existent pas : ce sont des morceaux de la future machine.
>
> **Correction.** On garde « cartons » et « palettes ». La barrière devient un besoin : protéger les personnes présentes autour du poste.

> **Piège n°2** : tracer une seule pieuvre pour toute la vie du produit.
>
> **Copie fautive.** Le technicien, les pièces de rechange et les cartons sont sur le même dessin.
>
> **Diagnostic.** Demandez « sont-ils présents au même moment ? ». Pendant la maintenance, la ligne est vide.
>
> **Correction.** Deux situations de vie, donc deux pieuvres.

> **Piège n°3** : appeler « principale » une fonction importante.
>
> **Copie fautive.** « Protéger les personnes est vital, donc c'est une fonction principale. »
>
> **Diagnostic.** Le mot parle du nombre d'éléments reliés, pas de l'importance. Ici, le trait touche un seul élément.
>
> **Correction.** C'est une fonction contrainte. Elle peut compter plus qu'une fonction principale : le [cours suivant](fonctions-de-service.md) apprend à les classer.

> **Piège n°4** : écrire « la sécurité » ou « l'esthétique » comme élément.
>
> **Copie fautive.** Élément : « sécurité ». Fonction : « assurer la sécurité ».
>
> **Diagnostic.** Personne ne peut montrer du doigt la sécurité, ni vérifier cette phrase.
>
> **Correction.** On écrit un élément réel : les exigences de sécurité des machines, un texte que l'on peut ouvrir.

> **Piège n°5** : s'arrêter quand les deux comptes sont égaux.
>
> **Copie fautive.** « $\sum d_i = 2N_{FP} + N_{FC}$, donc la pieuvre est complète. »
>
> **Diagnostic.** Un élément sans aucune fonction ajoute 0 au compte : l'égalité reste vraie.
>
> **Correction.** On vérifie aussi que chaque $d_i$ vaut au moins 1. Un élément absent de la liste, lui, ne se voit dans aucun calcul : on relit la grille de la règle 2.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La pieuvre d'une machine à café

**Difficulté : 1/5**

Voici cinq fonctions d'une machine à café, en situation d'utilisation :

- **a.** permettre à l'utilisateur de remplir sa tasse de café ;
- **b.** utiliser l'électricité de la prise 230 V ;
- **c.** rester stable sur le plan de travail ;
- **d.** permettre à l'utilisateur de jeter le marc ;
- **e.** protéger l'utilisateur de la chaleur.

1. Pour chaque fonction, nommer les éléments du milieu extérieur qu'elle touche.
2. Dire s'il s'agit d'une fonction principale (FP) ou d'une fonction contrainte (FC).
3. Vérifier le décompte avec la règle 5.

**Solution**

1. et 2.

| Fonction | Éléments touchés | Sorte |
|---|---|---|
| a | utilisateur et tasse | FP |
| b | prise électrique | FC |
| c | plan de travail | FC |
| d | utilisateur et marc | FP |
| e | utilisateur | FC |

3. L'utilisateur porte 3 fonctions (a, d et e). Les quatre autres éléments en portent une chacun : $3 + 4 = 7$. De l'autre côté, $2 \times 2 + 3 = 7$. Les deux comptes sont égaux, et aucun élément n'est seul.

![Exercice 1 : la machine à café au centre, reliée à l'utilisateur, à la tasse, au marc, à la prise et au plan de travail par deux fonctions principales et trois fonctions contraintes](img/me-ex-cafe.svg)

**Sur le schéma.**

- **Traits bleus.** Les fonctions a et d traversent la machine : on lit leur lettre des deux côtés.
- **Traits orange.** Ils s'arrêtent à la machine.
- **Interprétation.** L'utilisateur porte le plus de traits. C'est avec lui qu'il faut essayer la machine en premier.

## Exercice 2 — Les paires d'un poste de vissage

**Difficulté : 2/5**

On étudie le moyen de vissage des carters, vu dans le cours précédent. En production normale, on retient 8 éléments.

1. Combien de paires faut-il examiner ?
2. On ajoute un 9e élément, le poste de contrôle voisin. Combien de paires de plus ?
3. Montrer que l'ajout d'un élément à une liste de $n$ éléments ajoute toujours $n$ paires.

**Solution**

1. $8 \times 7/2 = 28$ paires.

2. $9 \times 8/2 = 36$ paires, donc 8 de plus.

3. Le nouvel élément forme une paire avec chacun des $n$ anciens : cela fait $n$ paires nouvelles. Les anciennes paires ne changent pas. Avec la formule, on retrouve la même chose :

$$\frac{(n + 1)n}{2} - \frac{n(n - 1)}{2} = \frac{n\big((n + 1) - (n - 1)\big)}{2} = n$$

**À retenir.** Un élément inutile coûte d'autant plus cher que la liste est déjà longue.

## Exercice 3 — Trier une liste trop longue

**Difficulté : 2/5**

On garde le même moyen de vissage, en **production normale**. Un collègue propose 10 éléments :

- opérateur, technicien de maintenance, comptable ;
- carters, vis, convoyeur ;
- air comprimé à 6 bar, ambiance de l'atelier ;
- visseuse électrique, bras articulé.

1. Écarter les éléments qui n'ont pas leur place, et donner la raison.
2. Combien de paires le tri évite-t-il ?
3. Le collègue répond : « les vis aussi sont une solution, on pourrait coller ». A-t-il raison ?

**Solution**

1. Quatre éléments sortent :

   - la visseuse et le bras articulé : des solutions, qui n'existent pas sans la machine ;
   - le technicien de maintenance : il appartient à une autre situation de vie ;
   - le comptable : il ne touche jamais la machine.

2. Avant : $10 \times 9/2 = 45$ paires. Après, avec 6 éléments : $6 \times 5/2 = 15$. On en évite 30, soit les deux tiers.

3. Non, pas ici : le plan du carter **impose** les 4 vis. Elles existent avant la machine, donc elles font partie du milieu extérieur. Sa remarque serait juste si l'on concevait aussi le carter.

## Exercice 4 — Le changement de format

**Difficulté : 3/5**

Dans deux ans, la ligne 3 passera du carton de 12 kg au carton de 8 kg. Un élève liste 6 éléments pour la situation « changement de format » : opérateur, cartons de 12 kg, cartons de 8 kg, palettes, énergie électrique, exigences de sécurité des machines.

1. Faut-il garder deux éléments pour les cartons ?
2. Combien de paires l'élève examine-t-il en trop ?
3. Le changement dure 10 min. La cadence est de 30 palettes par heure, à 40 cartons par palette. Combien de palettes et de cartons ne sont pas produits ?
4. Il y aurait un changement par jour, 220 jours par an. Combien d'heures de production perdrait-on par an ? Que faut-il écrire dans la pieuvre ?

**Solution**

1. Non. C'est la même matière, dans deux tailles. Un seul élément suffit : « cartons, 12 kg ou 8 kg ». Donc $n = 5$.

2. $6 \times 5/2 - 5 \times 4/2 = 15 - 10 = 5$ paires en trop.

3. Le temps par palette vaut $3\,600/30 = 120$ s. En 10 min, soit 600 s, on perd $600/120 = 5$ palettes, donc $5 \times 40 = 200$ cartons.

4. $10 \times 220 = 2\,200$ min, soit environ 37 heures par an : plus de cinq postes de 7 h. La situation mérite donc sa propre pieuvre, avec une fonction comme « permettre à l'opérateur de passer d'un carton à l'autre ».

## Exercice 5 — Trouver l'erreur

**Difficulté : 3/5**

Un élève a tracé la pieuvre de la situation **nettoyage** du moyen de palettisation. Ses 6 éléments : opérateur, poussières, eau de lavage, énergie électrique, règles de sécurité, sol. Ses fonctions :

- **N1**, principale : permettre à l'opérateur d'enlever les poussières ;
- **N2**, principale : résister à l'eau de lavage ;
- **N3**, principale : permettre à l'opérateur de couper l'énergie électrique ;
- **N4**, contrainte : respecter les règles de sécurité des machines.

1. Calculer les deux comptes de la règle 5. Que constate-t-on ?
2. Trouver la fonction mal classée, et refaire le calcul.
3. La pieuvre est-elle complète maintenant ? Proposer une fonction.

**Solution**

1. L'opérateur porte 2 fonctions ; les poussières, l'eau, l'énergie et les règles en portent une ; le sol aucune. La somme vaut $2 + 4 = 6$. De l'autre côté, $2 \times 3 + 1 = 7$. Les deux comptes diffèrent : il y a une erreur.

2. **N2** ne touche que l'eau : c'est une fonction contrainte. On trouve alors $2 \times 2 + 2 = 6$, et les comptes sont égaux.

3. Non : **le sol n'a aucune fonction**. L'égalité ne le montrait pas. On ajoute N5, « laisser le sol accessible au nettoyage ». Le compte devient $2 + 5 = 7$, égal à $2 \times 2 + 3$, et chaque élément porte au moins une fonction.

![Exercice 5 : la pieuvre du nettoyage corrigée, avec deux fonctions principales N1 et N3 et trois fonctions contraintes N2, N4 et N5](img/me-ex-nettoyage.svg)

**Sur le schéma.**

- **Traits bleus.** N1 et N3 partent tous les deux de l'opérateur.
- **Trait N5.** Sans lui, la machine pourrait reposer sur un grand socle creux, impossible à nettoyer dessous.
- **Interprétation.** Chaque contrôle a trouvé une erreur différente : le compte a trouvé N2, l'élément seul a trouvé N5.

## Exercice 6 — La pieuvre de la production normale

**Difficulté : 4/5**

Le bureau des méthodes prépare la pieuvre du moyen de palettisation en production normale. La liste brute compte 13 candidats :

- **Personnes et services.** Opérateur de conditionnement, technicien de maintenance, cariste et son transpalette, service des achats.
- **Matières et équipements.** Cartons, palettes EUR, convoyeur amont, filmeuse.
- **Énergies et milieu.** Énergie électrique 400 V, air comprimé à 6 bar, ambiance, sol de l'atelier, exigences de sécurité des machines.

1. Quels candidats écarter ? Combien de paires reste-t-il à examiner ?
2. Trouver les fonctions principales.
3. Donner une fonction contrainte pour chaque élément qui n'a encore rien. Les cartons en portent une aussi : laquelle ?
4. Faire les deux contrôles. La pieuvre est-elle prête pour le cours suivant ?

**Solution**

1. Le technicien appartient à la situation maintenance. Le service des achats ne touche jamais la machine. Il reste $n = 11$ éléments, donc 55 paires au lieu de 78.

2. Trois paires demandent une action de la machine, toutes autour des palettes. Leurs codes serviront dans tout le fil :

   - **FP1 (cartons, palettes).** Constituer des palettes à partir des cartons de la ligne 3.
   - **FP2 (cariste, palettes).** Permettre au cariste d'évacuer les palettes pleines.
   - **FP3 (filmeuse, palettes).** Transmettre les palettes pleines à la filmeuse.

3. Les codes FC2 (maintenance) et FC9 (nettoyage) manquent : ils appartiennent à d'autres situations de vie.

| Fonction (élément) | Énoncé |
|---|---|
| FC1 (opérateur) | permettre à l'opérateur de conduire la palettisation |
| FC3 (convoyeur amont) | s'adapter au convoyeur amont de la ligne 3 |
| FC4 (énergie électrique) | utiliser l'énergie électrique 400 V triphasé |
| FC5 (ambiance) | résister à l'ambiance de l'atelier : poussières, 5 à 30 °C |
| FC6 (exigences de sécurité) | protéger les personnes présentes autour du poste |
| FC7 (sol) | s'implanter sur le sol existant de l'atelier |
| FC8 (cartons) | accepter les deux formats de carton, 12 kg puis 8 kg |
| FC10 (air comprimé) | utiliser l'air comprimé à 6 bar |

4. Les palettes portent 3 fonctions, les cartons 2 et les 9 autres éléments une chacun : $3 + 2 + 9 = 14$. De l'autre côté, $2 \times 3 + 8 = 14$. Aucun élément n'est seul. La pieuvre compte 11 fonctions.

**Décision.** Elle est prête. On la relit une dernière fois avec l'opérateur et le cariste avant de continuer : ils voient chaque jour ce qui peut manquer.

![Pieuvre de la production normale : onze éléments autour du moyen de palettisation, 55 paires examinées, trois fonctions principales en bleu et huit fonctions contraintes en orange ; technicien de maintenance et service des achats écartés](img/me-pieuvre-production.svg)

**Sur le schéma.**

- **Traits bleus.** FP1, FP2 et FP3 finissent tous aux palettes.
- **Traits orange.** Huit contraintes. Les cartons portent aussi FC8.
- **Texte rouge.** Les deux candidats écartés.
- **Interprétation.** En production, tout passe par les palettes : c'est autour d'elles que les solutions seront comparées.

## Exercice 7 — Combien d'éléments avons-nous oubliés ? (exercice pivot : probabilités)

**Difficulté : 5/5**

Deux groupes listent les éléments du milieu extérieur d'une même machine, chacun dans une salle, sans se parler. Le groupe A en trouve 12, le groupe B en trouve 10, et 8 éléments sont dans les deux listes.

On note $N$ le nombre total d'éléments, inconnu, $a$ et $b$ les nombres trouvés par A et par B, et $m$ le nombre d'éléments communs. On suppose que les groupes travaillent de façon indépendante, et que tous les éléments sont aussi faciles à trouver.

1. Combien d'éléments différents a-t-on trouvés en tout ?
2. Quelle part des éléments de B le groupe A a-t-il aussi trouvée ? Pourquoi cette part donne-t-elle une idée de ce que A trouve dans l'ensemble ?
3. En déduire que $N \approx \dfrac{a\,b}{m}$, puis calculer $N$ et le nombre d'oublis.
4. Si les groupes s'étaient parlé, ils auraient pu avoir 10 éléments communs. Que donnerait la formule ? Que faut-il en conclure ?
5. Un troisième groupe trouve chaque élément avec la probabilité 0,7. Quelle est la probabilité qu'un élément échappe aux trois groupes ?

**Rappel.** [Probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : pour des événements indépendants, on multiplie les probabilités.

**Solution**

1. $12 + 10 - 8 = 14$ éléments : on retire une fois les 8 qui sont comptés deux fois.

2. $8/10 = 80$ %. La liste de B est comme un sondage : A ne l'a pas vue. S'il a trouvé 80 % de ce sondage, il a sans doute trouvé environ 80 % de tout.

3. A trouve une part $m/b$ de l'ensemble, donc $a \approx N \times m/b$. On isole $N$ :

$$N \approx \frac{a\,b}{m}$$

   Avec les nombres, $N \approx 12 \times 10/8 = 15$. On en connaît 14 : il en manque **environ un**.

4. $12 \times 10/10 = 12$ : la formule annoncerait zéro oubli. En se parlant, les groupes se copient, et le calcul rassure à tort. **Il faut donc lister séparément, puis comparer.**

5. A manque un élément avec la probabilité 0,2. B en trouve $8/12 \approx 0{,}67$, donc en manque un avec la probabilité 0,33. Les trois groupes le manquent avec la probabilité $0{,}2 \times 0{,}33 \times 0{,}3 \approx 0{,}02$, soit 2 %. Sur 15 éléments, cela fait 0,3 oubli en moyenne au lieu de 1.

**Décision.** On fait venir une personne d'un autre métier : le cariste ou l'agent de nettoyage. Une heure de son temps coûte moins qu'un oubli découvert à l'installation.

Cette estimation reste grossière. Le programme recommence l'expérience 20 000 fois avec 15 éléments, et regarde ce que la formule annonce. Changez les probabilités de chaque groupe :

```python run
import random

random.seed(3)
TOTAL, CHANCE_A, CHANCE_B = 15, 0.8, 0.67
TRIALS = 20000

estimates = []
for _ in range(TRIALS):
    found_a = {i for i in range(TOTAL) if random.random() < CHANCE_A}
    found_b = {i for i in range(TOTAL) if random.random() < CHANCE_B}
    common = len(found_a & found_b)
    if common:
        estimates.append(len(found_a) * len(found_b) / common)

close = sum(abs(value - TOTAL) <= 1 for value in estimates)
mean = sum(estimates) / len(estimates)
print(f"estimation moyenne : {mean:.1f}".replace(".", ","))
print(f"à 1 élément près : {100 * close / len(estimates):.0f} % des cas")
```

La formule tombe à un élément près environ 6 fois sur 10. Elle dit s'il manque « presque rien » ou « beaucoup », pas un nombre exact.

![Exercice 7 : deux ensembles qui se recoupent, 4 éléments trouvés par A seul, 8 par les deux groupes, 2 par B seul, et environ 1 élément oublié par tous](img/me-ex-oublis.svg)

**Sur le schéma.**

- **Partie commune.** Plus elle est grande, plus les listes sont complètes.
- **Texte rouge.** L'élément que personne n'a vu. On ne connaît pas son nom, on sait seulement qu'il existe sans doute.
- **Interprétation.** Deux listes faites séparément donnent une information de plus qu'une réunion : leur écart mesure ce qui manque.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Utiliser l'air comprimé de l'atelier » : fonction principale ou fonction contrainte ? Justifiez par une phrase.
2. Une caméra de détection, choisie par le fabricant, fait-elle partie du milieu extérieur de la machine ? Répondez par oui ou non et justifiez.
3. Une situation compte 7 éléments. Combien de paires faut-il examiner ?
4. Une pieuvre a 2 fonctions principales et 5 fonctions contraintes. Combien vaut la somme des $d_i$ ?
5. Les deux comptes sont égaux. Quel contrôle reste-t-il à faire ?

**Solution**

1. **Fonction contrainte.** Elle touche un seul élément, l'air comprimé. À revoir : [Règle 3](#regle-3-tracer-la-pieuvre-fonctions-principales-et-fonctions-contraintes).
2. **Non.** Elle n'existe pas sans la machine : c'est une solution. À revoir : [Règle 2](#regle-2-lister-les-elements-sans-citer-de-solution).
3. **21 paires.** $7 \times 6/2 = 21$. À revoir : [Règle 4](#regle-4-examiner-toutes-les-paires-d-elements).
4. **9.** $2 \times 2 + 5 = 9$. À revoir : [Règle 5](#regle-5-controler-la-pieuvre-par-un-double-comptage).
5. **Vérifier que chaque élément porte au moins une fonction.** À revoir : [Règle 5](#regle-5-controler-la-pieuvre-par-un-double-comptage).

## L'essentiel

- On découpe la vie du produit en situations, et l'on trace une pieuvre pour chaque situation importante.
- Un élément du milieu extérieur existe avant le produit et quelle que soit la solution.
- Une fonction principale relie deux éléments à travers le produit. Une fonction contrainte n'en touche qu'un.
- On trie la liste, puis on examine toutes les paires :
  - $\boldsymbol{N_p = \dfrac{n(n - 1)}{2}}$
- On contrôle par un double comptage, et l'on vérifie qu'aucun élément n'est seul :
  - $\boldsymbol{\sum d_i = 2N_{FP} + N_{FC}}$
- La cadence donne le temps disponible par palette, en secondes :
  - $\boldsymbol{t_p = \dfrac{3\,600}{c_p}}$
- Image mentale : une pieuvre au milieu de l'atelier. Un bras seul tient une chose ; deux bras ensemble font passer un objet de l'une à l'autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Découper la vie du produit | une nouvelle situation dès que l'entourage change | Règle 1 |
| Lister l'entourage | grille des sept familles | Règle 2 |
| Repérer une solution cachée | « existe-t-il déjà dans l'atelier, sans le produit ? » | Règle 2 |
| Distinguer FP et FC | deux éléments touchés : FP ; un seul : FC | Règle 3 |
| Savoir combien de paires examiner | nombre d'éléments × (ce nombre − 1) ÷ 2 | Règle 4 |
| Contrôler la pieuvre | somme des fonctions par élément = 2 × FP + FC, et aucun élément seul | Règle 5 |
| Trouver le temps par palette | 3 600 ÷ cadence par heure, en secondes | Règle 6 |
| Estimer les oublis | deux listes séparées : taille de A × taille de B ÷ éléments communs | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : phases de vie, éléments du milieu extérieur, fonctions principales et contraintes. Ce guide demande même une fonction contrainte pour chaque élément.
- [Mathieu Sablik, *Graphe et langage*, université de Toulouse (PDF)](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : nombre de paires et double comptage.

## Vidéos et liens

- [Vidéos : diagramme pieuvre, fonctions principales et contraintes (YouTube)](https://www.youtube.com/results?search_query=diagramme+pieuvre+fonction+principale+fonction+contrainte)
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
