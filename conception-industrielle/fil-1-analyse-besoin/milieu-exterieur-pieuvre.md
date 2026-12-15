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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 1 « Déterminer le besoin d'un client dans un cas simple » ; ressource R1.04 « Ingénierie de construction mécanique » ; situation d'apprentissage et d'évaluation (SAÉ) « Analyse de produit grand public » du semestre 1 ; référentiel du métier : NF EN 1325 et NF EN 16271

# Ce que la méthode représente

## Le problème : une machine ne vit pas seule

Le besoin d'AeroRive est validé : il faut constituer des palettes de cartons sans port de charge. Le futur moyen de palettisation reste pourtant une case vide. On ne sait pas encore avec quoi il sera en contact.

Or une machine pensée seulement pour produire devient vite pénible au quotidien. Le carter se démonte mal pour le nettoyage. L'armoire électrique bloque l'allée du cariste, et le changement de format prend une heure. Chacun de ces défauts vient d'un oubli : on a ignoré une partie de l'environnement du produit.

Ce cours répond à cet oubli en deux temps. On fait d'abord l'inventaire de tout ce qui entoure le produit, à chaque moment de sa vie. On relie ensuite cet entourage au produit par des fonctions, sur un dessin appelé diagramme pieuvre.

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

Le diagramme pieuvre de la méthode APTE (application aux techniques d'entreprise) place le produit au centre et ces éléments autour. Les liens entre eux sont les **fonctions de service** : ce que le produit doit faire pour son entourage. Ce sont elles que le cours suivant classera et hiérarchisera.

::: facile
Le **milieu extérieur** est tout ce qui touche la machine.
On dessine la machine au centre.
On dessine son entourage autour.
On trace des traits entre la machine et son entourage.
Ces traits sont les **fonctions**.
:::

# Les règles et les outils

## Règle 1 — Découper le cycle de vie en situations de vie

On parcourt la vie du produit dans l'ordre chronologique. On ouvre une nouvelle situation dès que l'entourage du produit change : une autre personne intervient, une autre matière arrive, une énergie est coupée.

![Cycle de vie du moyen de palettisation : six situations de vie, livraison et installation, puis production normale reliée au changement de format, au nettoyage et à la maintenance, puis arrêt et démantèlement ; la production normale et la maintenance sont encadrées en bleu](img/me-cycle-de-vie.svg)

**Sur le schéma.**

- **Flèches noires.** Elles suivent la vie du produit, de la livraison et l'installation (S1) jusqu'à l'arrêt et au démantèlement (S6).
- **Flèches grises doubles.** Le changement de format (S3), le nettoyage (S4) et la maintenance (S5) partent de la production normale (S2) et y reviennent.
- **Cadres bleus.** La production normale et la maintenance sont les deux pieuvres tracées dans ce cours.
- **Interprétation.** Chaque case porte des exemples d'éléments différents : un seul diagramme ne peut pas décrire les six situations.

Au minimum, on trace la pieuvre de la production normale et celle de la maintenance. Les autres se tracent dès qu'elles apportent un élément nouveau, comme les poussières d'emballage au nettoyage.

## Règle 2 — Lister les éléments du milieu extérieur sans solution

Pour chaque situation, on passe en revue sept familles d'éléments. Avec cette grille, on n'oublie rien.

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

## Règle 3 — Tracer la pieuvre : fonctions principales et fonctions contraintes

Le diagramme pieuvre relie le produit à ses éléments par deux sortes de traits.

- **Fonction principale (FP).** Elle relie **deux** éléments du milieu extérieur **par l'intermédiaire du produit**. Le produit sert de pont entre eux : c'est sa raison d'être.
- **Fonction contrainte (FC).** Elle relie le produit à **un seul** élément. Le produit doit s'adapter à cet élément, le respecter ou lui résister.

Les deux sortes sont des **fonctions de service**. La norme NF EN 16271 réserve le mot « contrainte », employé seul, à une limite imposée au concepteur. Une fonction contrainte, elle, reste un service rendu à un élément.

Chaque fonction s'écrit avec un verbe à l'infinitif, sans solution, comme le but de la bête à cornes. Par exemple, « permettre au cariste d'évacuer les palettes pleines » est une fonction principale. « Utiliser l'énergie électrique 400 V triphasé » est une fonction contrainte.

![Principe du diagramme pieuvre : le produit au centre ; FP1 (fonction principale, en bleu) relie l'élément A à l'élément B en passant par le produit ; FC1 (vers C) et FC2 (vers D), fonctions contraintes en orange, relient le produit à un seul élément](img/me-pieuvre-principe.svg)

**Sur le schéma.**

- **Trait bleu FP1 (fonction principale).** Il part de l'élément A, entre dans le produit et ressort vers l'élément B : les deux moitiés portent la même étiquette.
- **Traits orange FC1 (contrainte) et FC2 (contrainte).** Chacun relie le produit à un seul élément, C ou D.
- **Ellipse violette.** Le produit, désigné sans technologie.
- **Interprétation.** Pour distinguer les deux sortes de fonctions, on compte les éléments touchés par le trait : deux pour une FP, un pour une FC.

## Règle 4 — Dénombrer les paires à examiner

Une fonction principale relie deux éléments. Pour n'en oublier aucune, on examine **toutes les paires** d'éléments de la situation. Pour chaque paire, on se demande : « le produit doit-il agir entre ces deux éléments ? »

Avec $n$ éléments, le nombre de paires est le nombre de combinaisons de 2 éléments parmi $n$, noté $\binom{n}{2}$ et lu « 2 parmi $n$ » :

$$N_p = \binom{n}{2} = \frac{n(n - 1)}{2}$$

La formule se retrouve en comptant les choix un à un.

:::: calcul Nombre de paires parmi n éléments
- [3] On choisit d'abord un élément : il y a $n$ choix.
- [3] On choisit ensuite son partenaire parmi les $n - 1$ restants.
- [4] Un élément ne forme pas de paire avec lui-même : c'est pourquoi il reste $n - 1$ choix, et non $n$.
- [2] On obtient $n(n - 1)$ couples ordonnés, comme (A, B) puis (B, A).
- [4] La paire (A, B) est la même que la paire (B, A) : chaque paire est comptée deux fois.
- [1] On divise par 2 :

  $$N_p = \frac{n(n - 1)}{2}$$

::::

**Ce que cela représente.**

- **Données.** La situation production normale compte $n = 11$ éléments après tri, et la liste brute en comptait 13.
- **Méthode.** On applique la formule aux deux listes : $N_p = \dfrac{11 \times 10}{2}$ et $N_p = \dfrac{13 \times 12}{2}$.
- **Résultat.** $N_p = 55$ paires après tri, contre $N_p = 78$ sur la liste brute.
- **Interprétation.** Écarter deux éléments inutiles supprime 23 paires à examiner : le tri de la règle 2 se fait avant le dénombrement.

![Nombre de paires à examiner, n(n − 1)/2, pour n = 2 à 13 éléments du milieu extérieur : 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66 et 78 ; la barre orange n = 11 (55 paires) est la pieuvre de production normale, la barre grise n = 13 (78 paires) la liste brute](img/me-paires.svg)

**Sur le graphe.**

- **Barres bleues.** Elles montent de plus en plus vite : 10 paires pour 5 éléments, 45 pour 10.
- **Barre orange.** La pieuvre de production normale, $n = 11$ et 55 paires.
- **Barre grise.** La liste brute avant tri, $n = 13$ et 78 paires.
- **Interprétation.** Le nombre de paires croît comme le carré de $n$ : doubler la liste multiplie environ par quatre le travail d'examen.

## Règle 5 — Contrôler l'exhaustivité et décompter les fonctions

Une pieuvre est **exhaustive** quand chaque élément du milieu extérieur porte au moins une fonction. Un élément sans fonction est soit inutile, soit le signe d'une fonction oubliée.

On note $d_i$ le nombre de fonctions qui touchent l'élément $i$, $N_{FP}$ le nombre de fonctions principales et $N_{FC}$ le nombre de fonctions contraintes. Une FP touche deux éléments et une FC un seul, donc :

$$\sum_{i=1}^{n} d_i = 2N_{FP} + N_{FC}$$

On obtient cette égalité en comptant deux fois les extrémités des traits.

:::: calcul Somme des d_i
- [3] On compte les bouts de traits qui arrivent sur les éléments, élément par élément : on trouve $\sum d_i$.
- [3] On les compte ensuite fonction par fonction.
- [4] Une FP a deux bouts sur des éléments, A et B : elle apporte 2 au total.
- [4] Une FC a un bout sur le produit et un seul sur un élément : elle apporte 1.
- [2] Fonction par fonction, le total vaut donc $2N_{FP} + N_{FC}$.
- [1] Les deux décomptes portent sur les mêmes bouts de traits :

  $$\sum_{i=1}^{n} d_i = 2N_{FP} + N_{FC}$$

::::

Cette égalité contrôle le décompte. Elle rappelle la somme des degrés d'un [graphe](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md), égale à deux fois le nombre d'arêtes. Le nombre total de fonctions de la situation vaut $N_F = N_{FP} + N_{FC}$.

Une interaction se qualifie aussi par sa fréquence. À 30 palettes par heure, le temps disponible par palette vaut :

$$t_p = \frac{3\,600}{c_p}$$

**Ce que cela représente.**

- **Données.** Cadence $c_p = 30$ palettes par heure, calculée dans le cours précédent ; un poste dure 7 h.
- **Méthode.** On divise les secondes d'une heure par la cadence : $t_p = \dfrac{3\,600}{30}$. On multiplie ensuite la durée du poste $T$ par la cadence : $N_{\text{poste}} = T \times c_p$.
- **Résultat.** $t_p = 120$ s, et $N_{\text{poste}} = 7 \times 30 = 210$ palettes par poste.
- **Interprétation.** Le lien entre le cariste et les palettes revient 210 fois par poste : c'est une interaction forte, à garder dans la pieuvre.

Ces durées ne sont pas encore des exigences. Le cours [Critères, niveaux et flexibilité](criteres-niveaux-flexibilite.md) les transformera en critères chiffrés.

## Tableau des symboles et termes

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

## Contexte borné DDD : décrire le milieu et les situations

Ce passage emprunte ses mots à une méthode venue de l'informatique : la conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*). Le cours d'informatique [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) la présente.

Un contexte borné est une partie du projet où chaque mot garde un seul sens. Un événement, lui, est un résultat qu'un module annonce au module suivant quand son travail est fini, comme un compte rendu qu'on transmet.

Ce module reçoit l'événement `Besoin qualifié`, publié par le cours précédent. Il appartient au contexte borné **Besoin et consultation**. Le groupe de travail d'AeroRive y tient le modèle des situations de vie. Ce modèle décrit les personnes, les matières, les machines, les énergies et les règles en contact avec le système à concevoir.

**Entrée.** `Besoin qualifié`. **Sortie publiée.** L'événement `Milieu décrit`, avec ses frontières, ses situations et ses interlocuteurs. Le contexte suivant transforme ces relations en fonctions de service.

L'invariant est la règle qui reste vraie d'un bout à l'autre du module. Ici, chaque relation importante du système avec l'extérieur reste visible dans au moins une situation. Et une pieuvre ne choisit pas encore la solution technique.

# Exemple travaillé

AeroRive prépare la pieuvre de la situation maintenance. Le technicien de maintenance remplace les pièces d'usure pendant que la ligne 3 est arrêtée.

**Étape 1 — Lister les candidats.** La grille de la règle 2 donne 7 candidats : technicien de maintenance, opérateur de conditionnement, cartons, pièces de rechange, énergie électrique, air comprimé, exigences de sécurité des machines.

**Étape 2 — Trier.** La ligne est arrêtée et vidée : les cartons sont absents. L'opérateur reste hors de la zone consignée. On garde donc 5 éléments.

**Étape 3 — Dénombrer les paires.** Avec $n = 5$, la règle 4 donne :

$$N_p = \frac{n(n - 1)}{2} = \frac{5 \times 4}{2} = 10$$

**Étape 4 — Examiner les paires.** Trois paires appellent une fonction principale, toutes autour du technicien. On les repère M1 à M3, avec M pour maintenance. Les codes FP et FC sont réservés à la liste du moyen de palettisation, commune à tout le fil.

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

**Étape 5 — Contrôler.** Le technicien porte 3 fonctions et chacun des 4 autres éléments en porte une :

$$\sum d_i = 3 + 1 + 1 + 1 + 1 = 7 = 2 \times 3 + 1$$

**Ce que cela représente.**

- **Données.** $N_{FP} = 3$, $N_{FC} = 1$, et chaque $d_i \geq 1$.
- **Méthode.** On compare la somme des $d_i$ à $2N_{FP} + N_{FC}$, puis on additionne : $N_F = 3 + 1$.
- **Résultat.** $\sum d_i = 7$ dans les deux calculs, et $N_F = 4$ fonctions.
- **Interprétation.** La pieuvre est exhaustive et le décompte est juste : la situation maintenance compte 4 fonctions.

Le programme refait l'examen et le contrôle :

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
    print("Pieuvre exhaustive")
print(f"Fonctions de la situation : {function_count}")
```

# Pièges classiques

> **Piège classique** : mettre une solution dans le milieu extérieur. « Pince à ventouses » ou « barrière immatérielle » sont des organes de machine. Aucun des deux n'existe dans l'atelier avant elle.
>
> La pieuvre décrit alors un robot précis, et les autres solutions disparaissent avant d'avoir été comparées.
>
> Moyen de détection : pour chaque élément, demander « existe-t-il déjà dans l'atelier, même sans le produit ? ». Si la réponse est non, l'élément est une solution.

> **Piège n°2** : tracer une seule pieuvre pour toute la vie du produit. Le technicien, les pièces de rechange et les cartons se retrouvent sur le même dessin.
>
> Le dessin cache alors que la consignation et la production ne se font jamais en même temps. La pieuvre devient illisible.
>
> Moyen de détection : si deux éléments ne sont jamais présents ensemble, ils appartiennent à deux situations de vie différentes.

> **Piège n°3** : écrire une fonction principale qui ne touche qu'un élément. « Résister aux poussières d'emballage » ne relie l'ambiance à aucun autre élément.
>
> C'est une fonction contrainte. La classer comme principale fausse le décompte et, plus tard, la hiérarchie des fonctions.
>
> Moyen de détection : vérifier l'égalité $\sum d_i = 2N_{FP} + N_{FC}$ ; une FP mal classée la rend fausse.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dénombrer les paires d'un poste de vissage

Reprenez le moyen de vissage des carters du cours précédent. En production normale, on retient 8 éléments : opérateur, carters, vis, convoyeur, énergie électrique, air comprimé, ambiance, exigences de sécurité des machines.

1. Combien de paires faut-il examiner pour trouver les fonctions principales ?
2. On ajoute un 9e élément, le poste de contrôle voisin. Combien de paires de plus ?
3. Montrez qu'en général, ajouter un élément à une liste de $n$ ajoute $n$ paires.

**Solution.**

Avec 8 éléments, $N_p = \dfrac{8 \times 7}{2} = 28$ paires. Avec 9, $N_p = \dfrac{9 \times 8}{2} = 36$ paires, soit 8 de plus : le nouvel élément forme une paire avec chacun des 8 anciens.

::: demonstration

**Données.** $n = 8$ éléments, puis $n + 1 = 9$.

**On cherche.** $N_p(8)$, $N_p(9)$, puis la différence $N_p(n + 1) - N_p(n)$ pour tout $n$.

**Raisonnement.** Démonstration directe : on applique la formule de la règle 4, puis on développe la différence.

**Étape 1, la formule.** Le nombre de paires de $n$ éléments vaut :

$$N_p(n) = \frac{n(n - 1)}{2}$$

**Étape 2, application numérique.** Pour $n = 8$, puis pour $n = 9$ :

$$N_p(8) = \frac{8 \times 7}{2} = 28$$

On fait de même avec 9 éléments :

$$N_p(9) = \frac{9 \times 8}{2} = 36$$

**Étape 3, la différence générale.** On calcule $N_p(n + 1) - N_p(n)$ pour un entier $n \geq 1$ quelconque :

:::: calcul Paires ajoutées par un nouvel élément
- [2] On écrit les deux nombres de paires avec la formule de la règle 4 :

  $$N_p(n + 1) - N_p(n) = \frac{(n + 1)n}{2} - \frac{n(n - 1)}{2}$$

- [4] Les deux fractions ont le même dénominateur 2 : on soustrait les numérateurs.
- [3] Le facteur $n$ est commun aux deux numérateurs : on le met en facteur.

  $$N_p(n + 1) - N_p(n) = \frac{n\big((n + 1) - (n - 1)\big)}{2}$$

- [4] On supprime les parenthèses : $(n + 1) - (n - 1) = n + 1 - n + 1 = 2$.
- [3] La parenthèse vaut 2, le numérateur vaut $2n$ : $\dfrac{2n}{2} = n$.
- [4] On simplifie par 2, ce qui est permis car $2 \neq 0$.
- [1] Résultat :

  $$N_p(n + 1) - N_p(n) = n$$

::::

**Étape 4, vérification.** Pour $n = 8$, la formule donne 8, et $36 - 28 = 8$.

**Conclusion.** Il faut examiner 28 paires, puis 36 avec le poste de contrôle. Un 9e élément ajoute donc 8 paires ; en général, le $(n + 1)$-ième élément en ajoute $n$.

:::

```python run
from math import comb

ELEMENT_COUNT = 8

pairs_before = comb(ELEMENT_COUNT, 2)
pairs_after = comb(ELEMENT_COUNT + 1, 2)
added_pairs = pairs_after - pairs_before

print(f"Paires avec {ELEMENT_COUNT} éléments : {pairs_before}")
print(f"Paires avec {ELEMENT_COUNT + 1} éléments : {pairs_after}")
print(f"Paires ajoutées : {added_pairs}")
```

## Exercice 2 — La situation changement de format

Dans deux ans, la ligne 3 passera du carton de 12 kg au carton de 8 kg, avec des palettes de 6 couches de 10 cartons. Un élève liste 6 éléments pour la situation changement de format : opérateur, cartons de 12 kg, cartons de 8 kg, palettes EUR, énergie électrique, exigences de sécurité des machines.

1. Faut-il garder deux éléments pour les deux formats de carton ? Concluez sur $n$.
2. Combien de paires l'élève a-t-il examinées en trop ?
3. Le changement de format dure 10 min, à la cadence actuelle de 30 palettes par heure. Combien de palettes et de cartons ne sont pas produits ?

**Solution.**

Les deux formats sont la même matière, les cartons, dans deux états. Le produit ne les voit jamais ensemble pendant la production. On fusionne : $n = 5$ éléments.

Avec 6 éléments, l'élève examinait 15 paires ; avec 5, il en faut 10. Il en a examiné 5 en trop.

Le temps par palette vaut 120 s ; 10 min font 600 s, soit 5 palettes, donc 200 cartons non produits.

::: demonstration

**Données.** $n = 6$ puis $n = 5$ ; $c_p = 30$ palettes par heure ; 40 cartons par palette au format actuel ; arrêt de 10 min.

**On cherche.** Le bon nombre d'éléments $n$, l'écart de paires, puis le nombre de palettes et de cartons perdus.

**Raisonnement.** Démonstration directe : on applique les formules des règles 4 et 5.

**Étape 1, les paires.** Les deux formats de carton ne sont jamais présents ensemble : ils forment un seul élément, donc $n = 5$. On part de la liste de l'élève :

$$N_p(6) = \frac{6 \times 5}{2} = 15$$

La liste corrigée en compte moins :

$$N_p(5) = \frac{5 \times 4}{2} = 10$$

D'après l'exercice 1, l'écart vaut $n = 5$, et l'on a bien $15 - 10 = 5$.

**Étape 2, le temps par palette.** La règle 5 donne :

$$t_p = \frac{3\,600}{c_p} = \frac{3\,600}{30} = 120 \text{ s}$$

**Étape 3, les palettes perdues.** On divise la durée de l'arrêt par le temps par palette.

:::: calcul Palettes non produites pendant 10 min
- [4] On convertit l'arrêt en secondes, l'unité de $t_p$ : $10 \times 60 = 600$ s.
- [3] Le nombre de palettes perdues vaut la durée de l'arrêt $\Delta t$ divisée par $t_p$ : $N_{\text{pal}} = \dfrac{\Delta t}{t_p}$.
- [2] On remplace : $\dfrac{600}{120}$.
- [4] Les secondes se simplifient : le résultat est un nombre de palettes.
- [1] Résultat :

  $$N_{\text{pal}} = \frac{600}{120} = 5$$

::::

**Étape 4, les cartons perdus.** Chaque palette compte 40 cartons :

$$N_{\text{cartons}} = 40 \times N_{\text{pal}} = 40 \times 5 = 200$$

On retrouve ce nombre par la cadence des cartons : 20 cartons par minute pendant 10 min donnent aussi 200 cartons.

**Conclusion.** On garde un seul élément « cartons » et $n = 5$ : l'élève a examiné 5 paires en trop. Le changement de format coûte 5 palettes, soit 200 cartons non produits.

:::

```python run
from math import comb

LISTED_ELEMENTS = 6
KEPT_ELEMENTS = 5
PALLETS_PER_HOUR = 30
CARTONS_PER_PALLET = 40
CHANGEOVER_MINUTES = 10
SECONDS_PER_HOUR = 3600
SECONDS_PER_MINUTE = 60
MINUTES_PER_HOUR = 60

extra_pairs = comb(LISTED_ELEMENTS, 2) - comb(KEPT_ELEMENTS, 2)
time_per_pallet = SECONDS_PER_HOUR / PALLETS_PER_HOUR
changeover_seconds = CHANGEOVER_MINUTES * SECONDS_PER_MINUTE
lost_pallets = changeover_seconds / time_per_pallet
lost_cartons = lost_pallets * CARTONS_PER_PALLET

cartons_per_minute = PALLETS_PER_HOUR * CARTONS_PER_PALLET / MINUTES_PER_HOUR
check_cartons = cartons_per_minute * CHANGEOVER_MINUTES

print(f"Paires en trop : {extra_pairs}")
print(f"Temps par palette : {time_per_pallet:.0f} s")
print(f"Palettes perdues : {lost_pallets:.0f}, "
      f"cartons perdus : {lost_cartons:.0f}")
print(f"Contrôle par la cadence des cartons : {check_cartons:.0f} cartons")
```

## Exercice 3 — La pieuvre de la production normale (exercice pivot : décision)

Le bureau des méthodes prépare la pieuvre de la situation production normale du moyen de palettisation. Sa liste brute compte 13 candidats.

- **Personnes et services.** Opérateur de conditionnement, technicien de maintenance, cariste et transpalette électrique, service des achats.
- **Matières et équipements.** Cartons, palettes EUR, convoyeur amont, filmeuse.
- **Énergies et milieu.** Énergie électrique 400 V, air comprimé 6 bar, ambiance, sol de l'atelier, exigences de sécurité des machines.

1. Quels candidats écarter ? Combien de paires le tri évite-t-il ?
2. Tracez la pieuvre : trouvez les fonctions principales et les fonctions contraintes.
3. Contrôlez l'exhaustivité et le décompte, puis décidez si la pieuvre est prête pour le cours suivant.

**Solution.**

On écarte deux candidats. Le technicien de maintenance n'intervient pas en production : il appartient à la situation maintenance. Le service des achats ne touche jamais le produit. Il reste $n = 11$ éléments, donc 55 paires au lieu de 78 : le tri en évite 23.

L'examen des 55 paires donne trois fonctions principales, toutes autour des palettes. Leurs codes sont ceux de la liste commune du fil, que le cours suivant complète.

- **FP1 (cartons, palettes EUR).** Constituer des palettes EUR à partir des cartons de la ligne 3, en 5 couches de 8 cartons aujourd'hui.
- **FP2 (cariste, palettes EUR).** Permettre au cariste d'évacuer les palettes pleines, une toutes les 120 s.
- **FP3 (filmeuse, palettes EUR).** Transmettre les palettes pleines à la filmeuse, cartons dans l'emprise de 1 200 × 800 mm.

Chaque autre élément donne une fonction contrainte. Deux codes manquent : FC2 (maintenance du poste) et FC9 (nettoyage du poste) appartiennent à d'autres situations de vie.

| Fonction (élément) | Énoncé |
|---|---|
| FC1 (opérateur) | permettre à l'opérateur de conditionnement de conduire la palettisation |
| FC3 (convoyeur amont) | s'adapter au convoyeur amont de la ligne 3 |
| FC4 (énergie électrique) | utiliser l'énergie électrique 400 V triphasé |
| FC5 (ambiance) | résister à l'ambiance de l'atelier : poussières d'emballage, 5 à 30 °C |
| FC6 (exigences de sécurité) | protéger les personnes présentes autour du poste |
| FC7 (sol de l'atelier) | s'implanter sur le sol existant de l'atelier |
| FC8 (cartons) | accepter les deux formats de carton de la ligne 3, 12 kg puis 8 kg |
| FC10 (air comprimé) | utiliser l'air comprimé à 6 bar |

![Pieuvre de la situation production normale du moyen de palettisation : onze éléments du milieu extérieur gardés sur treize candidats, 55 paires examinées ; trois fonctions principales FP1 à FP3 en bleu passent par le produit, huit fonctions contraintes en orange, FC1 opérateur, FC3 convoyeur amont, FC4 énergie 400 V, FC5 ambiance, FC6 exigences de sécurité des machines, FC7 sol, FC8 deux formats de carton, FC10 air comprimé 6 bar ; technicien de maintenance et service des achats écartés](img/me-pieuvre-production.svg)

**Sur le schéma.**

- **Traits bleus.** FP1, FP2 et FP3 entrent dans le produit depuis les cartons, le cariste et la filmeuse, puis ressortent toutes vers les palettes EUR.
- **Traits orange.** Huit fonctions contraintes, une par élément ; les cartons portent aussi FC8, les deux formats de carton.
- **Texte rouge.** Les deux candidats écartés et la raison de leur retrait.
- **Interprétation.** En production, tout passe par les palettes : elles portent les trois fonctions principales.

Les palettes portent 3 fonctions, les cartons 2 et les 9 autres éléments une chacun. La somme vaut $3 + 2 + 9 = 14$, égale à $2 \times 3 + 8$. Aucun élément n'est sans fonction : la pieuvre est exhaustive, avec 11 fonctions. Elle est prête pour le cours suivant.

::: demonstration

**Données.** 13 candidats, 2 écartés ; $N_{FP} = 3$, $N_{FC} = 8$ ; $d = 3$ pour les palettes, $d = 2$ pour les cartons, $d = 1$ pour les 9 autres ; $c_p = 30$ palettes par heure.

**On cherche.** Le nombre de paires évitées, le contrôle du décompte, le nombre de fonctions et la fréquence de FP2.

**Raisonnement.** Démonstration directe : on applique les règles 4 et 5, puis on compare les deux membres de l'égalité de contrôle.

**Étape 1, les paires.** Avant le tri :

$$N_p(13) = \frac{13 \times 12}{2} = 78$$

Après le retrait de deux candidats :

$$N_p(11) = \frac{11 \times 10}{2} = 55$$

Le tri évite donc $78 - 55 = 23$ paires.

**Étape 2, la somme des $d_i$.** On additionne les fonctions portées par chaque élément :

$$\sum d_i = 3 + 2 + 9 \times 1 = 14$$

**Étape 3, le contrôle.** Chaque FP touche deux éléments et chaque FC un seul :

$$2N_{FP} + N_{FC} = 2 \times 3 + 8 = 14$$

Les deux membres sont égaux, et chaque $d_i \geq 1$ : aucun élément n'est oublié.

**Étape 4, le décompte.** Le nombre total de fonctions vaut :

$$N_F = N_{FP} + N_{FC} = 3 + 8 = 11$$

**Étape 5, la fréquence de FP2.** Le temps disponible par palette vaut $t_p = \dfrac{3\,600}{c_p} = \dfrac{3\,600}{30} = 120$ s. Sur un poste de durée $T = 7$ h :

$$N_{\text{poste}} = T \times c_p = 7 \times 30 = 210$$

**Conclusion.** On garde 11 éléments sur 13, ce qui évite 23 paires sur 78. La pieuvre compte 3 fonctions principales et 8 fonctions contraintes, soit 11 fonctions. Le contrôle donne 14 des deux côtés. FP2 revient toutes les 120 s, 210 fois par poste. La pieuvre est donc prête pour le cours suivant.

:::

```python run
from math import comb

DISCARDED = ["technicien de maintenance", "service des achats"]
ELEMENTS = ["opérateur", "cariste", "cartons", "palettes",
            "convoyeur amont", "filmeuse", "énergie électrique",
            "air comprimé", "ambiance", "sol", "exigences de sécurité"]
MAIN_FUNCTIONS = {"FP1": ("cartons", "palettes"),
                  "FP2": ("cariste", "palettes"),
                  "FP3": ("filmeuse", "palettes")}
CONSTRAINTS = {"FC1": "opérateur", "FC3": "convoyeur amont",
               "FC4": "énergie électrique", "FC5": "ambiance",
               "FC6": "exigences de sécurité", "FC7": "sol",
               "FC8": "cartons", "FC10": "air comprimé"}
PALLETS_PER_HOUR = 30
SHIFT_HOURS = 7
SECONDS_PER_HOUR = 3600

candidate_count = len(ELEMENTS) + len(DISCARDED)
raw_pairs = comb(candidate_count, 2)
kept_pairs = comb(len(ELEMENTS), 2)
avoided_pairs = raw_pairs - kept_pairs

degree = {element: 0 for element in ELEMENTS}
for first, second in MAIN_FUNCTIONS.values():
    degree[first] += 1
    degree[second] += 1
for element in CONSTRAINTS.values():
    degree[element] += 1

degree_sum = sum(degree.values())
expected_sum = 2 * len(MAIN_FUNCTIONS) + len(CONSTRAINTS)
exhaustive = min(degree.values()) >= 1
function_count = len(MAIN_FUNCTIONS) + len(CONSTRAINTS)

time_per_pallet = SECONDS_PER_HOUR / PALLETS_PER_HOUR
pallets_per_shift = PALLETS_PER_HOUR * SHIFT_HOURS
ready = exhaustive and degree_sum == expected_sum

print(f"Éléments gardés : {len(ELEMENTS)} sur {candidate_count}")
print(f"Paires : {kept_pairs} au lieu de {raw_pairs}, "
      f"soit {avoided_pairs} évitées")
print(f"Somme des d_i : {degree_sum}, 2 FP + FC = {expected_sum}")
print("Pieuvre exhaustive" if exhaustive else "Élément sans fonction")
print(f"Fonctions : {len(MAIN_FUNCTIONS)} FP + {len(CONSTRAINTS)} FC "
      f"= {function_count}")
print(f"FP2 toutes les {time_per_pallet:.0f} s, "
      f"{pallets_per_shift} fois par poste")
print("Pieuvre prête pour le cours suivant" if ready
      else "Pieuvre à reprendre")
```

# Ce qu'il faut retenir

- On découpe la vie du produit en situations de vie, et l'on trace au moins la pieuvre de la production normale et celle de la maintenance.

- Un élément du milieu extérieur existe avant le produit et quelle que soit la solution : personnes, matières, autres équipements, énergies, ambiance, sol, exigences de sécurité.

- Une fonction principale relie deux éléments par l'intermédiaire du produit ; une fonction contrainte relie le produit à un seul élément.

- Pour trouver les fonctions principales, on examine toutes les paires d'éléments.

  - $\boldsymbol{N_p = \dfrac{n(n - 1)}{2}}$

- Une pieuvre est exhaustive quand chaque élément porte au moins une fonction ; le décompte se contrôle.

  - $\boldsymbol{\sum d_i = 2N_{FP} + N_{FC}}$

  - $\boldsymbol{N_F = N_{FP} + N_{FC}}$

- La cadence qualifie la fréquence d'une interaction.

  - $\boldsymbol{t_p = \dfrac{3\,600}{c_p}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Découper la vie du produit | situations de vie, de la livraison au démantèlement | Règle 1 |
| Lister l'entourage sans oubli | grille des sept familles d'éléments | Règle 2 |
| Repérer une solution cachée | « l'élément existe-t-il déjà dans l'atelier ? » | Pièges classiques |
| Distinguer FP et FC | deux éléments touchés ou un seul | Règle 3 |
| Savoir combien de paires examiner | $N_p = n(n - 1)/2$ | Règle 4 |
| Contrôler la pieuvre | chaque $d_i \geq 1$ et $\sum d_i = 2N_{FP} + N_{FC}$ | Règle 5 |
| Qualifier la fréquence d'un lien | $t_p = 3\,600 / c_p$ | Règle 5 |

# Ressources et liens

- [Diagramme pieuvre : fonctions principales et fonctions contraintes](https://www.youtube.com/results?search_query=diagramme+pieuvre+fonction+principale+fonction+contrainte)
- [Cycle de vie et situations de vie d'un produit (analyse fonctionnelle)](https://www.youtube.com/results?search_query=cycle+de+vie+produit+analyse+fonctionnelle+pieuvre)
- [Méthode APTE, analyse fonctionnelle du besoin](https://www.youtube.com/results?search_query=m%C3%A9thode+APTE+analyse+fonctionnelle+du+besoin)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel, Association française de normalisation (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
