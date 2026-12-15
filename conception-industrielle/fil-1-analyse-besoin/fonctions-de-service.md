---
id: Timmy-IND-ABE-FSER-001
titre: Les fonctions de service et leur hiérarchie
niveau: intermediaire
classe: BAC+1
tags: [but-gmp, analyse-fonctionnelle, fonctions-de-service, tri-croise]
ordre: 3
resume: Chaque relation du diagramme pieuvre devient une fonction de service, écrite avec un verbe à l'infinitif et sans aucune solution. On distingue les fonctions principales des fonctions contraintes, on les repère par des codes, puis le tri croisé les compare deux à deux pour leur donner un poids et repérer celles qui méritent le plus d'attention.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN) : NF EN 16271 (expression fonctionnelle du besoin) et NF EN 1325 (vocabulaire du management par la valeur)** · **Vient de** : [Le milieu extérieur et le diagramme pieuvre](milieu-exterieur-pieuvre.md) · **Sert à** : [Critères, niveaux et flexibilité](criteres-niveaux-flexibilite.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 1 « Déterminer le besoin d'un client dans un cas simple » ; ressource R1.04 « Ingénierie de construction mécanique » ; situation d'apprentissage et d'évaluation (SAÉ) « Analyse de produit grand public » du semestre 1 ; référentiel du métier : NF EN 1325 et NF EN 16271

# Ce que la méthode représente

## Le problème : une pieuvre ne suffit pas à acheter

Le cours précédent a tracé le diagramme pieuvre du moyen de palettisation d'AeroRive. Autour du produit, on lit les cartons de la ligne 3, les palettes européennes (EUR), l'opérateur, le cariste et son transpalette, la filmeuse, les énergies, les poussières d'emballage. Le technicien de maintenance apparaît sur une autre pieuvre, celle de la situation maintenance.

Un trait sur un dessin ne dit pas encore ce que le fournisseur doit garantir. Le trait entre le produit et le sol, par exemple, peut vouloir dire « supporter la machine » ou « s'implanter sans travaux ». Deux fournisseurs liraient deux choses différentes.

On transforme donc chaque relation en une phrase précise : une **fonction de service**. Puis on classe ces phrases, car elles n'ont pas toutes le même poids pour AeroRive.

::: facile
Le diagramme pieuvre montre tout ce qui entoure la machine.
Un trait seul reste trop vague pour un fournisseur.
On écrit donc une **phrase** pour chaque trait.
Puis on range ces phrases de la plus importante à la moins importante.
:::

## La fonction de service : une action attendue, exprimée en finalité

Une **fonction de service** est une action attendue du produit pour répondre à un élément du besoin d'un utilisateur. C'est le sens que lui donne le vocabulaire normalisé du management par la valeur (NF EN 1325). Elle s'exprime seulement en termes de finalité : elle dit le résultat à obtenir, jamais le moyen technique.

- **Elle est vue de l'extérieur.** On la constate sans ouvrir la machine : les palettes sortent, l'opérateur conduit le poste, le sol supporte la charge.
- **Elle relie le produit à son milieu extérieur.** Chaque complément de la phrase est un élément du diagramme pieuvre.
- **Elle ne dit pas comment.** Une pince, un plateau à rouleaux ou une personne pourraient la remplir.

La norme NF EN 16271 range ces fonctions dans l'expression fonctionnelle du besoin. Le futur cahier des charges se construit à partir d'elles.

::: facile
Une **fonction de service** dit le travail attendu de la machine.
Elle dit le **résultat**, pas la technique.
On peut la vérifier en regardant la machine travailler.
:::

## Pourquoi hiérarchiser les fonctions

Le moyen de palettisation compte treize fonctions de service. Le budget, le temps d'étude et l'attention des fournisseurs ne se répartissent pas en treize parts égales.

Une erreur sur la constitution des palettes arrête la ligne 3. Une erreur sur le nettoyage gêne l'équipe une fois par jour. On veut donc savoir où concentrer les critères chiffrés, les essais de réception et les questions posées aux fournisseurs.

Le **tri croisé** répond à cette question. Il compare les fonctions deux par deux, ce qui est plus simple que de les classer toutes d'un coup. Chacune reçoit ensuite un **poids** en pourcentage.

::: facile
Certaines fonctions comptent plus que d'autres.
On compare les fonctions **par paires**.
Chaque fonction reçoit un **poids** sur 100.
Les fonctions lourdes reçoivent le plus d'attention.
:::

# Les règles et les outils

## Règle 1 — Formuler une fonction de service : six contrôles

Une fonction mal écrite crée un malentendu avec le fournisseur. On relit chaque phrase avec six contrôles.

- **Le produit est le sujet sous-entendu.** On écrit « Constituer des palettes… », et l'on lit « Le moyen de palettisation doit constituer des palettes… ».
- **Le verbe est à l'infinitif.** Il dit une action : constituer, protéger, résister, accepter.
- **Les compléments sont des éléments du milieu extérieur.** On retrouve chacun d'eux sur le diagramme pieuvre.
- **Aucune solution n'apparaît.** « Saisir les cartons par ventouses » décrit déjà un préhenseur.
- **Une fonction par phrase.** Deux verbes reliés par « et » donnent deux fonctions.
- **Pas de négation.** « Ne pas blesser l'opérateur » devient « protéger l'opérateur », qui se vérifie par un essai.

Les quantités (20 cartons/min, 12 kg) ne vont pas dans la phrase. Elles deviendront des **critères** et des **niveaux** au [cours suivant](criteres-niveaux-flexibilite.md).

## Règle 2 — Fonctions principales et fonctions contraintes, repérées par des codes

On distingue deux sortes de fonctions de service.

- **Fonction principale (FP).** Elle relie, à travers le produit, deux éléments du milieu extérieur. C'est la raison d'être du produit : le produit agit sur l'un au profit de l'autre.
- **Fonction contrainte (FC).** Elle relie le produit à un seul élément du milieu extérieur. Elle dit comment le produit doit s'adapter à cet élément.

On repère chaque fonction par un **code** formé de son type et de son numéro : première fonction principale (FP1), première fonction contrainte (FC1), deuxième fonction contrainte (FC2), etc. Le code sert à citer la fonction dans le tri croisé, le cahier des charges et les essais de réception.

La liste du moyen de palettisation réunit les pieuvres de toutes les situations de vie vues au cours précédent. La production normale donne trois fonctions principales et huit fonctions contraintes. La maintenance et le nettoyage en ajoutent chacun une. Le groupe de travail retient donc 3 fonctions principales et 10 fonctions contraintes, soit 13 fonctions.

| Code | Fonction de service | Élément du milieu extérieur |
|---|---|---|
| FP1 (principale) | Constituer des palettes EUR à partir des cartons de la ligne 3. | cartons de la ligne 3 et palettes EUR |
| FP2 (principale) | Permettre au cariste d'évacuer les palettes pleines. | cariste et son transpalette, palettes EUR |
| FP3 (principale) | Transmettre les palettes pleines à la filmeuse. | filmeuse, palettes EUR |
| FC1 (contrainte) | Permettre à l'opérateur de conditionnement de conduire la palettisation. | opérateur de conditionnement |
| FC2 (contrainte) | Permettre au technicien de maintenance d'entretenir le poste. | technicien de maintenance |
| FC3 (contrainte) | S'adapter au convoyeur amont de la ligne 3. | convoyeur à rouleaux de la ligne 3 |
| FC4 (contrainte) | Utiliser l'énergie électrique 400 V triphasé. | réseau électrique de l'atelier |
| FC5 (contrainte) | Résister à l'ambiance de l'atelier. | poussières d'emballage, 5 à 30 °C |
| FC6 (contrainte) | Protéger les personnes présentes autour du poste. | personnes autour du poste, exigences de sécurité des machines |
| FC7 (contrainte) | S'implanter sur le sol existant de l'atelier. | sol de l'atelier |
| FC8 (contrainte) | Accepter les deux formats de carton de la ligne 3. | carton actuel de 12 kg et futur carton de 8 kg |
| FC9 (contrainte) | Permettre le nettoyage du poste par l'équipe de conditionnement. | règles de propreté de l'atelier et de protection des composants |
| FC10 (contrainte) | Utiliser l'air comprimé à 6 bar. | réseau d'air comprimé de l'atelier |

FC2 résume en une phrase les trois fonctions de la pieuvre de maintenance : remplacer les pièces d'usure, consigner l'énergie électrique et purger l'air comprimé.

![Liste des fonctions de service du moyen de palettisation, réunie à partir des pieuvres de toutes les situations de vie : trois fonctions principales en bleu, FP1 des cartons de la ligne 3 aux palettes EUR, FP2 du cariste aux palettes, FP3 de la filmeuse aux palettes ; dix fonctions contraintes FC1 à FC10 relient le produit à l'opérateur, au technicien de maintenance, au convoyeur amont, à l'énergie 400 V, à l'ambiance, aux exigences de sécurité des machines, au sol, aux deux formats de carton, au nettoyage et à l'air comprimé 6 bar](img/fs-pieuvre-fonctions.svg)

**Sur le schéma.**

- **Traits bleus.** FP1, FP2 et FP3 partent des cartons, du cariste et de la filmeuse, traversent le produit et arrivent aux palettes EUR : chacune relie deux éléments.
- **Traits du haut.** FC1 à FC5 relient chacun le produit à un seul élément : opérateur en orange, technicien en brun, convoyeur amont en rose, énergie électrique en vert, ambiance en cyan.
- **Traits du bas.** FC6 en rouge pour les exigences de sécurité des machines, FC7 en gris pour le sol, FC8 en violet pour les formats de carton. FC9, en noir, vise le nettoyage ; FC10, en vert, l'air comprimé.
- **Ligne du bas.** Elle rappelle la situation de vie d'où vient chaque fonction : production normale, maintenance ou nettoyage.
- **Interprétation.** On compte $3 + 10 = 13$ fonctions : chaque trait des pieuvres a reçu une phrase et un code.

## Règle 3 — Fonctions d'usage et fonctions d'estime

Une fonction de service peut répondre à deux sortes d'attente.

- **Fonction d'usage.** Elle satisfait la partie rationnelle du besoin : constituer des palettes, résister à la poussière. On la mesure.
- **Fonction d'estime.** Elle satisfait une attente subjective : plaire, rassurer, donner une image. Sur une machine à café, « plaire au regard du client » en est une.

Les treize fonctions du moyen de palettisation sont des fonctions d'usage. Un bien d'équipement a rarement des fonctions d'estime. Une ligne visitée par les clients lors de leurs audits peut pourtant en avoir une, comme « donner une image soignée de l'atelier ».

::: facile
Une fonction d'**usage** rend un service utile.
Une fonction d'**estime** fait plaisir ou donne une belle image.
Une machine d'usine a surtout des fonctions d'usage.
:::

## Règle 4 — Le tri croisé : comparer chaque paire de fonctions

Le groupe de travail compare chaque fonction à chacune des autres. Pour chaque paire, il désigne la fonction la plus importante pour le besoin et lui donne une **note** :

- **0** : les deux fonctions ont la même importance ; aucune ne marque de point ;
- **1** : la gagnante est légèrement supérieure ;
- **2** : elle est moyennement supérieure ;
- **3** : elle est nettement supérieure.

Le résultat s'écrit dans une grille en escalier. Chaque case contient le code de la gagnante et sa note. Avec $n$ fonctions, le nombre de comparaisons vaut :

$$C = \frac{n(n - 1)}{2}$$

Chaque fonction se compare aux $n - 1$ autres, ce qui donne $n(n - 1)$ comparaisons. Mais chaque paire est alors comptée deux fois, d'où la division par 2. On reconnaît le nombre de façons de choisir 2 fonctions parmi $n$, noté $\binom{n}{2}$.

**Ce que cela représente.**

- **Données.** $n = 4$ fonctions dans l'exemple travaillé, $n = 13$ pour la liste complète du moyen de palettisation.
- **Méthode.** On applique la formule : $C = \dfrac{4 \times 3}{2}$ puis $C = \dfrac{13 \times 12}{2}$.
- **Résultat.** $C = 6$ comparaisons pour 4 fonctions, et $C = 78$ comparaisons pour 13 fonctions.
- **Interprétation.** Le nombre de comparaisons croît à peu près comme $n^2 / 2$ : au-delà d'une dizaine de fonctions, on trie d'abord les plus discutées.

![Tri croisé de quatre fonctions du moyen de palettisation : six comparaisons ; FP1 et FC6 totalisent 3 points chacune, FC8 2 points et FC5 0 point, sur une somme de 8, soit des poids de 37,5 %, 37,5 %, 25 % et 0 %](img/fs-tri-croise-principe.svg)

**Sur le schéma.**

- **Case de la ligne FP1, colonne FC5.** On y lit « FP1 2 » en bleu : constituer les palettes est moyennement plus important que résister à l'ambiance.
- **Case « égal 0 », écrite en gris.** Le groupe juge FP1 et FC6 d'égale importance : aucune des deux ne marque de point.
- **Colonne Total.** On additionne les notes de chaque fonction, où qu'elles soient dans la grille : $3 + 0 + 3 + 2 = 8$ points.
- **Interprétation.** La grille compte $\dfrac{4 \times 3}{2} = 6$ cases, une par paire de fonctions.

## Règle 5 — Le poids d'une fonction et son histogramme

On note $N_i$ le total de points de la fonction $i$, et $S$ la somme des totaux de toutes les fonctions. Le **poids** $w_i$ de la fonction $i$, en pourcentage, vaut :

$$w_i = \frac{N_i}{S} \times 100$$

La formule suppose $S > 0$, c'est-à-dire au moins une comparaison gagnée. Si toutes les paires sont à égalité, aucun poids n'est défini.

La somme des poids vaut toujours 100 %, car la somme des $N_i$ vaut $S$ :

$$\sum_i w_i = \frac{\sum_i N_i}{S} \times 100 = \frac{S}{S} \times 100 = 100$$

Quand on arrondit les poids, on annonce la précision. Puis on vérifie que la somme des valeurs affichées reste égale ou très proche de 100 %.

On trace ensuite l'**histogramme des poids**, les fonctions rangées de la plus lourde à la plus légère. La hauteur de chaque barre est proportionnelle au poids.

![Histogramme des poids des quatre fonctions de l'exemple, à l'échelle : FP1 37,5 %, FC6 37,5 %, FC8 25 % et FC5 0 %](img/fs-histogramme-exemple.svg)

**Sur le graphe.**

- **Barre bleue et barre rouge.** FP1 et FC6 montent chacune à $w = \dfrac{3}{8} \times 100 = 37{,}5$ %.
- **Barre violette.** FC8 monte à $w = \dfrac{2}{8} \times 100 = 25$ %.
- **Étiquette cyan.** FC5 reste à 0 % : elle a perdu toutes ses comparaisons.
- **Interprétation.** Deux fonctions portent $37{,}5 + 37{,}5 = 75$ % du poids ; les critères de ces fonctions demandent le plus de soin.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Fonction de service | action attendue du produit, exprimée en finalité | protéger les personnes présentes autour du poste |
| Fonction principale (FP) | relie deux éléments du milieu extérieur à travers le produit | FP1 : constituer des palettes EUR à partir des cartons |
| Fonction contrainte (FC) | adapte le produit à un seul élément du milieu extérieur | FC5 : résister à l'ambiance de l'atelier |
| Fonction d'usage | satisfait la partie rationnelle du besoin | les treize fonctions du moyen de palettisation |
| Fonction d'estime | satisfait une attente subjective | donner une image soignée de l'atelier |
| Tri croisé | comparaison des fonctions deux à deux, notée de 0 à 3 | grille en escalier |
| $n$ | nombre de fonctions comparées | 4 dans l'exemple, 6 dans l'exercice pivot |
| $C = n(n - 1)/2$ | nombre de comparaisons | 6 pour 4 fonctions, 15 pour 6 |
| $N_i$ | total de points de la fonction $i$ | $N_{FP1} = 3$ dans l'exemple |
| $S$ | somme des totaux | $S = 8$ dans l'exemple |
| $w_i = N_i / S \times 100$ | poids de la fonction $i$, en % | $w_{FP1} = 37{,}5$ % |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Milieu extérieur<br/>diagramme pieuvre"] --> B["Fonctions de service<br/>FP et FC codées"]
    B --> C["Tri croisé<br/>poids des fonctions"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
```

Les fonctions viennent du [diagramme pieuvre](milieu-exterieur-pieuvre.md) : un trait, une phrase, un code. Le tri croisé ajoute à chaque fonction son poids.

Le [cours suivant](criteres-niveaux-flexibilite.md) donne à chaque fonction des critères chiffrés, des niveaux et une flexibilité. Les poids y servent à doser l'effort : une fonction lourde reçoit des critères nombreux et peu de flexibilité. Le tout entrera dans le [cahier des charges fonctionnel](cahier-des-charges-fonctionnel.md).

Le groupe de travail qui note les comparaisons réunit les [parties prenantes](../../management-de-projet/fil-1-predictif/parties-prenantes.md) du projet : production, maintenance, sécurité, achats.

## Contexte borné DDD : exprimer et prioriser les fonctions

Ce passage emprunte ses mots à une méthode venue de l'informatique : la conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*). Le cours d'informatique [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) la présente.

Un contexte borné est une partie du projet où chaque mot garde un seul sens. Un événement, lui, est un résultat qu'un module annonce au module suivant quand son travail est fini, comme un compte rendu qu'on transmet.

Ce module reçoit l'événement `Milieu décrit`, publié par le cours précédent. Il appartient au contexte borné **Besoin et consultation**. Dans ce contexte, le demandeur nomme les services attendus et les contraintes. Il garde leurs codes FP et FC, puis il note les arbitrages du tri croisé.

**Entrée.** `Milieu décrit`. **Sortie publiée.** L'événement `Fonctions de service priorisées`. Il porte les fonctions, leur justification, leur poids et les cas d'usage concernés. Le contexte des critères y ajoute ensuite le critère, le niveau et la flexibilité.

L'invariant est la règle qui reste vraie d'un bout à l'autre du module. Ici, chaque fonction reste écrite du point de vue du service rendu. Elle ne glisse jamais un robot, un capteur ou une autre solution.

# Exemple travaillé

AeroRive réunit son groupe de travail : le responsable des méthodes, un opérateur de conditionnement, un technicien de maintenance et l'animateur sécurité. Ils partent du diagramme pieuvre.

**Étape 1 — Écrire une fonction par trait.** Chaque relation reçoit une phrase qui passe les six contrôles de la règle 1. On obtient la liste de la règle 2 : trois fonctions principales et dix fonctions contraintes.

**Étape 2 — Choisir les fonctions à trier d'abord.** Le groupe commence par les quatre fonctions les plus discutées en réunion : FP1, FC5, FC6 et FC8. Le tri porte donc sur $\dfrac{4 \times 3}{2} = 6$ paires.

**Étape 3 — Noter les six paires.** Le groupe argumente chaque comparaison, puis s'accorde sur une note.

| Paire | Gagnante | Note | Argument du groupe |
|---|---|---|---|
| FP1 et FC5 | FP1 | 2 | sans palettes, la ligne s'arrête |
| FP1 et FC6 | égalité | 0 | le groupe refuse de placer la production avant la sécurité, ou l'inverse |
| FP1 et FC8 | FP1 | 1 | le futur carton n'arrive que dans deux ans |
| FC5 et FC6 | FC6 | 2 | un accident pèse plus qu'une usure prématurée |
| FC5 et FC8 | FC8 | 2 | changer de machine dans deux ans ruinerait l'investissement |
| FC6 et FC8 | FC6 | 1 | la sécurité passe avant l'évolution du format |

**Étape 4 — Additionner et calculer les poids.** On obtient $N_{FP1} = 2 + 1 = 3$, $N_{FC5} = 0$, $N_{FC6} = 2 + 1 = 3$ et $N_{FC8} = 2$. La somme des totaux vaut :

$$S = N_{FP1} + N_{FC5} + N_{FC6} + N_{FC8} = 3 + 0 + 3 + 2 = 8$$

Contre-calcul : chaque note va à une seule fonction, donc $S$ est aussi la somme des six notes du tableau, $2 + 0 + 1 + 2 + 2 + 1 = 8$.

Voici le calcul des quatre poids :

:::: calcul Poids des quatre fonctions de l'exemple
- [3] La règle 5 donne le poids de la fonction $i$ :

  $$w_i = \frac{N_i}{S} \times 100 = N_i \times \frac{100}{8}$$

- [4] Or $\dfrac{100}{8} = 12{,}5$ exactement : chaque poids vaut 12,5 fois le total, sans arrondi.
- [3] Pour FP1 et FC6, avec un total de 3 : $w = 3 \times 12{,}5 = 37{,}5$.
- [3] Pour FC8, avec un total de 2 : $w_{FC8} = 2 \times 12{,}5 = 25$.
- [4] Pour FC5, le total est nul, donc $w_{FC5} = 0 \times 12{,}5 = 0$.
- [1] Résultat, en pourcentage :

  $$w_{FP1} = w_{FC6} = 37{,}5 \quad w_{FC8} = 25 \quad w_{FC5} = 0$$

::::

**Ce que cela représente.**

- **Données.** $N_{FP1} = 3$, $N_{FC5} = 0$, $N_{FC6} = 3$, $N_{FC8} = 2$ et $S = 8$.
- **Méthode.** On applique la règle 5 : $w_{FP1} = \dfrac{3}{8} \times 100$, et de même pour les trois autres.
- **Résultat.** $w_{FP1} = w_{FC6} = 37{,}5$ %, $w_{FC8} = 25$ % et $w_{FC5} = 0$ %. Ces valeurs sont exactes : $37{,}5 + 37{,}5 + 25 + 0 = 100$.
- **Interprétation.** FP1 et FC6 recevront les critères les plus détaillés. FC5 reste dans la liste : son poids nul veut dire que les autres fonctions passent avant elle. Elle n'est pas inutile pour autant.

Le calcul se vérifie en quelques lignes :

```python run
FUNCTIONS = ["FP1", "FC5", "FC6", "FC8"]
COMPARISONS = {
    ("FP1", "FC5"): ("FP1", 2),
    ("FP1", "FC6"): (None, 0),
    ("FP1", "FC8"): ("FP1", 1),
    ("FC5", "FC6"): ("FC6", 2),
    ("FC5", "FC8"): ("FC8", 2),
    ("FC6", "FC8"): ("FC6", 1),
}

PERCENT = 100

function_count = len(FUNCTIONS)
comparison_count = function_count * (function_count - 1) // 2
print(f"Comparaisons : {comparison_count}")

totals = {name: 0 for name in FUNCTIONS}
for winner, mark in COMPARISONS.values():
    if winner is not None:  # None: tie, no point for anyone
        totals[winner] += mark
total_sum = sum(totals.values())
weights = {name: totals[name] / total_sum * PERCENT for name in FUNCTIONS}

for name in FUNCTIONS:
    unit = "points" if totals[name] > 1 else "point"
    line = f"{name} : {totals[name]} {unit}, poids {weights[name]:g} %"
    print(line.replace(".", ","))
weight_sum = sum(weights.values())
print(f"Somme des totaux : {total_sum}, somme des poids : {weight_sum:g} %")
```

# Pièges classiques

> **Piège classique** : glisser une solution ou un chiffre dans la phrase. « Saisir les cartons de 12 kg par ventouses à 20 cartons par minute » mêle une solution et deux niveaux.
>
> Le fournisseur d'un palettiseur à couches, qui pousse des rangées entières, ne peut plus répondre. Les niveaux, eux, ne peuvent plus recevoir de flexibilité.
>
> Moyen de détection : barrer tous les nombres et tous les noms de composants ; la phrase restante doit garder son sens.

> **Piège n°2** : supprimer une fonction parce que son poids vaut 0 %. Dans l'exemple, FC5 (résister à l'ambiance) n'a gagné aucune comparaison.
>
> Pourtant, une machine qui s'encrasse dans les poussières d'emballage s'arrêtera. Un poids nul signifie seulement que les autres fonctions passent avant.
>
> Moyen de détection : vérifier que chaque fonction de la liste se retrouve dans le cahier des charges, quel que soit son poids.

> **Piège n°3** : présenter des poids arrondis sans le dire. Avec $S = 11$, les poids $\dfrac{7}{11}$, $\dfrac{3}{11}$ et $\dfrac{1}{11}$ ne tombent pas juste.
>
> Un lecteur qui additionne des valeurs arrondies trouve parfois 99,9 % ou 100,1 % et croit à une erreur de calcul.
>
> Moyen de détection : écrire la précision (« arrondis au dixième ») et vérifier la somme des valeurs exactes, qui vaut toujours 100 %.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Corriger des formulations et compter les comparaisons

Un stagiaire propose cinq fonctions pour le moyen de palettisation.

- a. « Saisir les cartons avec une pince à ventouses. »
- b. « Ne pas tomber en panne. »
- c. « Utiliser le 400 V et l'air comprimé et résister à la poussière. »
- d. « Le robot doit protéger l'opérateur. »
- e. « Palettisation des cartons. »

1. Pour chaque phrase, indiquez le contrôle de la règle 1 qui n'est pas respecté, puis proposez une écriture correcte.
2. Le groupe veut trier les treize fonctions de la règle 2. Combien de comparaisons faut-il ?
3. Chaque comparaison demande 2 minutes de discussion. Quelle durée faut-il prévoir ?

**Solution.**

- **a.** Elle contient une solution, la pince à ventouses. Écriture correcte : FP1, « Constituer des palettes EUR à partir des cartons de la ligne 3 ».
- **b.** Elle contient une négation et décrit une performance, pas une action. On ne la réécrit pas en fonction : la disponibilité deviendra un critère de FP1 au cours suivant.
- **c.** Elle contient trois fonctions. On écrit FC4, « Utiliser l'énergie électrique 400 V triphasé », FC10, « Utiliser l'air comprimé à 6 bar », et FC5, « Résister à l'ambiance de l'atelier ».
- **d.** Le sujet est écrit alors qu'il doit rester sous-entendu, et il nomme une solution, le robot. Écriture correcte : FC6, « Protéger les personnes présentes autour du poste ».
- **e.** Elle n'a pas de verbe. Écriture correcte : FP1.

Pour $n = 13$ fonctions, il faut $C = \dfrac{13 \times 12}{2} = 78$ comparaisons, soit $78 \times 2 = 156$ minutes de réunion, c'est-à-dire 2 h 36 min.

::: demonstration

**Données.** $n = 13$ fonctions ; 2 minutes par comparaison.

**On cherche.** Le nombre $C$ de comparaisons, puis la durée $D$ de la réunion.

**Raisonnement.** Démonstration directe : on dénombre les paires de fonctions, puis on multiplie par la durée d'une comparaison.

**Étape 1, le nombre de comparaisons.** On compte les paires de fonctions distinctes :

:::: calcul Nombre de comparaisons pour 13 fonctions
- [3] Chaque fonction se compare aux $n - 1 = 12$ autres, ce qui donne des paires ordonnées :

  $$n(n - 1) = 13 \times 12 = 156$$

- [4] La paire (FP1, FC5) et la paire (FC5, FP1) sont la même comparaison : chaque paire est comptée deux fois.
- [3] On divise donc le nombre de paires ordonnées par 2 :

  $$C = \frac{n(n - 1)}{2} = \frac{156}{2}$$

- [1] Résultat :

  $$C = 78$$

::::

**Étape 2, la durée.** On note $d = 2$ min la durée d'une comparaison. Les comparaisons se suivent, donc leurs durées s'additionnent :

$$D = C \times d = 78 \times 2 = 156 \text{ min}$$

**Étape 3, la conversion.** Une heure compte 60 minutes, et $156 = 2 \times 60 + 36$, donc la réunion dure 2 h 36 min. Contre-calcul : $156 / 60 = 2{,}6$ h, et $0{,}6 \times 60 = 36$ min.

**Conclusion.** Le tri croisé des treize fonctions demande 78 comparaisons, soit 156 minutes de réunion, ou 2 h 36 min.

:::

```python run
FUNCTION_COUNT = 13
MINUTES_PER_COMPARISON = 2
MINUTES_PER_HOUR = 60

ordered_pairs = FUNCTION_COUNT * (FUNCTION_COUNT - 1)
comparisons = ordered_pairs // 2
duration = comparisons * MINUTES_PER_COMPARISON
hours, minutes = divmod(duration, MINUTES_PER_HOUR)
print(f"Comparaisons : {comparisons}")
print(f"Durée de la réunion : {duration} min, soit {hours} h {minutes} min")
```

## Exercice 2 — Tri croisé d'un moyen de vissage

On reprend le moyen de vissage des carters du [premier cours du fil](besoin-bete-a-cornes.md). Le groupe retient quatre fonctions.

- **FP1.** Assembler les carters avec leurs vis serrées au couple.
- **FC1.** Soulager le poignet de l'opérateur.
- **FC2.** Enregistrer le couple de chaque vis pour le contrôle qualité.
- **FC3.** Accepter les deux références de carter de la ligne.

Les comparaisons donnent les résultats suivants. FP1 l'emporte sur FC1 (note 2), sur FC2 (note 2) et sur FC3 (note 3). FC1 l'emporte sur FC2 (note 1) et sur FC3 (note 2). Enfin, FC2 l'emporte sur FC3 (note 1).

1. Vérifiez que le nombre de comparaisons est complet.
2. Calculez le total et le poids de chaque fonction, arrondi au dixième.
3. Vérifiez la somme des poids.

**Solution.**

Avec $n = 4$, il faut $\dfrac{4 \times 3}{2} = 6$ comparaisons : l'énoncé en donne bien 6.

Les totaux sont $N_{FP1} = 7$, $N_{FC1} = 3$, $N_{FC2} = 1$ et $N_{FC3} = 0$, d'où $S = 11$. Les poids, arrondis au dixième, valent 63,6 %, 27,3 %, 9,1 % et 0 %. Les valeurs arrondies totalisent 100,0 %, et les valeurs exactes 100 %.

::: demonstration

**Données.** Six comparaisons notées ; $n = 4$ fonctions.

**On cherche.** Les totaux $N_i$, la somme $S$ et les poids $w_i$.

**Raisonnement.** Démonstration directe : on additionne les notes de chaque fonction, puis on applique la formule du poids.

**Étape 1, nombre de comparaisons.** On applique la règle 4 avec $n = 4$ :

$$C = \frac{n(n - 1)}{2} = \frac{4 \times 3}{2} = 6$$

L'énoncé donne six comparaisons, donc la liste est complète.

**Étape 2, totaux.** FP1 gagne trois comparaisons, notées 2, 2 et 3 :

$$N_{FP1} = 2 + 2 + 3 = 7$$

FC1 gagne deux comparaisons, notées 1 et 2 :

$$N_{FC1} = 1 + 2 = 3$$

FC2 gagne une seule comparaison, donc $N_{FC2} = 1$ ; FC3 n'en gagne aucune, donc $N_{FC3} = 0$.

**Étape 3, somme des totaux.** On additionne les quatre totaux :

$$S = N_{FP1} + N_{FC1} + N_{FC2} + N_{FC3} = 7 + 3 + 1 + 0 = 11$$

Contre-calcul : la somme des six notes de l'énoncé vaut aussi $2 + 2 + 3 + 1 + 2 + 1 = 11$.

**Étape 4, poids.** On applique la formule du poids à chaque fonction, avec $S = 11$ :

:::: calcul Poids des quatre fonctions du moyen de vissage
- [3] La règle 5 donne le poids de la fonction $i$ :

  $$w_i = \frac{N_i}{S} \times 100$$

- [4] Ici $S = 11$ ne divise pas 100 : les poids ne tombent pas juste, et l'on arrondit au dixième en l'annonçant.
- [3] Pour FP1, avec $N_{FP1} = 7$ :

  $$w_{FP1} = \frac{7}{11} \times 100 = \frac{700}{11} \approx 63{,}6$$

- [3] Pour FC1, avec $N_{FC1} = 3$ :

  $$w_{FC1} = \frac{3}{11} \times 100 = \frac{300}{11} \approx 27{,}3$$

- [3] Pour FC2, avec $N_{FC2} = 1$ :

  $$w_{FC2} = \frac{1}{11} \times 100 = \frac{100}{11} \approx 9{,}1$$

- [4] Pour FC3, le total est nul, donc $w_{FC3} = \dfrac{0}{11} \times 100 = 0$.
- [1] Résultat, arrondi au dixième :

  $$w_{FP1} \approx 63{,}6 \quad w_{FC1} \approx 27{,}3 \quad w_{FC2} \approx 9{,}1 \quad w_{FC3} = 0$$

::::

**Étape 5, vérification.** La somme des valeurs arrondies vaut :

$$63{,}6 + 27{,}3 + 9{,}1 + 0 = 100{,}0$$

Les valeurs exactes, elles, ont la même somme sans arrondi :

$$\frac{700}{11} + \frac{300}{11} + \frac{100}{11} + 0 = \frac{1\,100}{11} = 100$$

**Conclusion.** Les poids valent environ 63,6 % pour FP1, 27,3 % pour FC1, 9,1 % pour FC2 et 0 % pour FC3 ; ils totalisent 100 %.

:::

```python run
FUNCTIONS = ["FP1", "FC1", "FC2", "FC3"]
COMPARISONS = {
    ("FP1", "FC1"): ("FP1", 2),
    ("FP1", "FC2"): ("FP1", 2),
    ("FP1", "FC3"): ("FP1", 3),
    ("FC1", "FC2"): ("FC1", 1),
    ("FC1", "FC3"): ("FC1", 2),
    ("FC2", "FC3"): ("FC2", 1),
}

PERCENT = 100
DECIMALS = 1  # weights rounded to the tenth

function_count = len(FUNCTIONS)
expected = function_count * (function_count - 1) // 2
print(f"Comparaisons attendues : {expected}, données : {len(COMPARISONS)}")

totals = {name: 0 for name in FUNCTIONS}
for winner, mark in COMPARISONS.values():
    if winner is not None:  # None: tie, no point for anyone
        totals[winner] += mark
total_sum = sum(totals.values())
rounded = {
    name: round(totals[name] / total_sum * PERCENT, DECIMALS)
    for name in FUNCTIONS
}

for name in FUNCTIONS:
    unit = "points" if totals[name] > 1 else "point"
    line = f"{name} : {totals[name]} {unit}, poids {rounded[name]:g} %"
    print(line.replace(".", ","))
rounded_sum = sum(rounded.values())
line = f"S = {total_sum}, somme des poids arrondis : {rounded_sum:.1f} %"
print(line.replace(".", ","))
```

## Exercice 3 — Hiérarchiser six fonctions du moyen de palettisation (exercice pivot : décision)

Le groupe de travail d'AeroRive élargit le tri croisé à six fonctions : FP1, FC1, FC2, FC5, FC6 et FC8. Les six comparaisons de l'exemple travaillé sont conservées. Voici l'ensemble des notes.

| Paire | Gagnante | Note | Paire | Gagnante | Note |
|---|---|---|---|---|---|
| FP1 et FC1 | FP1 | 2 | FC1 et FC6 | FC6 | 2 |
| FP1 et FC2 | FP1 | 2 | FC1 et FC8 | égalité | 0 |
| FP1 et FC5 | FP1 | 2 | FC2 et FC5 | FC2 | 1 |
| FP1 et FC6 | égalité | 0 | FC2 et FC6 | FC6 | 2 |
| FP1 et FC8 | FP1 | 1 | FC2 et FC8 | FC8 | 1 |
| FC1 et FC2 | FC1 | 1 | FC5 et FC6 | FC6 | 2 |
| FC1 et FC5 | FC1 | 1 | FC5 et FC8 | FC8 | 2 |
| | | | FC6 et FC8 | FC6 | 1 |

1. Vérifiez que les 15 comparaisons sont toutes présentes.
2. Calculez le total et le poids de chaque fonction, puis vérifiez la somme des poids.
3. Tracez l'histogramme des poids.
4. Quelles fonctions méritent le plus d'attention dans le cahier des charges ? Justifiez.

**Solution.**

Avec $n = 6$, il faut $\dfrac{6 \times 5}{2} = 15$ comparaisons : le tableau en contient bien 15.

Les totaux valent $N_{FP1} = 7$, $N_{FC1} = 2$, $N_{FC2} = 1$, $N_{FC5} = 0$, $N_{FC6} = 7$ et $N_{FC8} = 3$, d'où $S = 20$. Les poids sont exacts, sans arrondi : 35 %, 10 %, 5 %, 0 %, 35 % et 15 %, de somme 100 %.

![Tri croisé de six fonctions du moyen de palettisation : quinze comparaisons ; totaux FP1 7, FC1 2, FC2 1, FC5 0, FC6 7, FC8 3, somme 20 ; poids 35 %, 10 %, 5 %, 0 %, 35 % et 15 %](img/fs-tri-croise-pivot.svg)

**Sur le schéma.**

- **Ligne FP1, en bleu.** Quatre cases gagnées, notées 2, 2, 2 et 1, et une égalité avec FC6 : $N_{FP1} = 7$.
- **Cases écrites en rouge.** FC6 gagne quatre comparaisons, notées 2, 2, 2 et 1 : $N_{FC6} = 7$.
- **Cases « égal 0 », écrites en gris.** Deux égalités, FP1 contre FC6 et FC1 contre FC8 : elles ne rapportent aucun point.
- **Interprétation.** La grille compte $\dfrac{6 \times 5}{2} = 15$ cases et la colonne Total donne $S = 20$.

![Histogramme des poids des six fonctions de l'exercice pivot, à l'échelle : FP1 35 %, FC6 35 %, FC8 15 %, FC1 10 %, FC2 5 % et FC5 0 % ; les trois premières réunissent 85 % du poids total](img/fs-histogramme-pivot.svg)

**Sur le graphe.**

- **Barres bleue et rouge.** FP1 et FC6 montent à $w = \dfrac{7}{20} \times 100 = 35$ %.
- **Barre violette.** FC8 atteint $w = \dfrac{3}{20} \times 100 = 15$ %.
- **Barres orange et brune.** FC1 à 10 % et FC2 à 5 % ; FC5, en cyan, reste à 0 %.
- **Accolade verte.** FP1, FC6 et FC8 réunissent $35 + 35 + 15 = 85$ % du poids.
- **Interprétation.** Trois fonctions sur six portent 85 % du poids : l'effort de spécification va d'abord vers elles.

Décision : FP1, FC6 et FC8 recevront les critères les plus détaillés, peu de flexibilité et des essais de réception propres à chacune. FC8 rappelle l'évolution du besoin vue au [premier cours](besoin-bete-a-cornes.md) : le futur carton de 8 kg doit être exigé dès l'achat. FC1, FC2 et FC5 restent au cahier des charges, avec des niveaux courants.

::: demonstration

**Données.** Quinze comparaisons notées ; $n = 6$ fonctions.

**On cherche.** Les totaux $N_i$, la somme $S$, les poids $w_i$, puis la part des trois fonctions les plus lourdes.

**Raisonnement.** Démonstration directe : on additionne les notes de chaque fonction, on applique la formule du poids, puis on compare les poids.

**Étape 1, nombre de comparaisons.** On applique la règle 4 avec $n = 6$ :

$$C = \frac{n(n - 1)}{2} = \frac{6 \times 5}{2} = 15$$

Le tableau compte quinze paires, toutes distinctes, donc aucune comparaison ne manque.

**Étape 2, totaux des deux fonctions de tête.** FP1 gagne contre FC1, FC2, FC5 et FC8 :

$$N_{FP1} = 2 + 2 + 2 + 1 = 7$$

FC6 gagne contre FC1, FC2, FC5 et FC8 :

$$N_{FC6} = 2 + 2 + 2 + 1 = 7$$

**Étape 3, totaux des autres fonctions.** FC8 gagne contre FC2 et FC5 :

$$N_{FC8} = 1 + 2 = 3$$

FC1 gagne contre FC2 et FC5, donc $N_{FC1} = 1 + 1 = 2$. FC2 gagne seulement contre FC5, donc $N_{FC2} = 1$. FC5 ne gagne rien, donc $N_{FC5} = 0$.

**Étape 4, somme des totaux.** On additionne les six totaux :

$$S = \sum_i N_i = 7 + 2 + 1 + 0 + 7 + 3 = 20$$

Contre-calcul : les quinze notes du tableau ont la même somme, $2 + 2 + 2 + 0 + 1 + 1 + 1 + 2 + 0 + 1 + 2 + 1 + 2 + 2 + 1 = 20$.

**Étape 5, poids.** On applique la formule du poids à chaque fonction, avec $S = 20$ :

:::: calcul Poids des six fonctions du moyen de palettisation
- [3] La règle 5 donne le poids de la fonction $i$ :

  $$w_i = \frac{N_i}{S} \times 100 = N_i \times \frac{100}{20}$$

- [4] Or $\dfrac{100}{20} = 5$ exactement : chaque poids vaut 5 fois le total, sans arrondi.
- [3] Pour FP1 et FC6, avec un total de 7 : $w = 7 \times 5 = 35$.
- [3] Pour FC8, avec un total de 3 : $w_{FC8} = 3 \times 5 = 15$.
- [4] Pour FC1, $w_{FC1} = 2 \times 5 = 10$ ; pour FC2, $w_{FC2} = 1 \times 5 = 5$ ; pour FC5, $w_{FC5} = 0 \times 5 = 0$.
- [1] Résultat, en pourcentage :

  $$w_{FP1} = w_{FC6} = 35 \quad w_{FC8} = 15 \quad w_{FC1} = 10 \quad w_{FC2} = 5 \quad w_{FC5} = 0$$

::::

**Étape 6, vérification.** La somme des poids vaut :

$$\sum_i w_i = 35 + 10 + 5 + 0 + 35 + 15 = 100$$

**Étape 7, la décision.** Les trois fonctions les plus lourdes réunissent :

$$w_{FP1} + w_{FC6} + w_{FC8} = 35 + 35 + 15 = 85$$

La moitié des fonctions porte 85 % du poids. Or les poids servent à doser l'effort de spécification. Cet effort va donc d'abord vers FP1, FC6 et FC8.

**Conclusion.** Les poids valent 35 % pour FP1 et FC6, 15 % pour FC8, 10 % pour FC1, 5 % pour FC2 et 0 % pour FC5. FP1, FC6 et FC8 portent 85 % du poids : elles méritent le plus d'attention au cahier des charges.

:::

```python run
FUNCTIONS = ["FP1", "FC1", "FC2", "FC5", "FC6", "FC8"]
COMPARISONS = {
    ("FP1", "FC1"): ("FP1", 2), ("FP1", "FC2"): ("FP1", 2),
    ("FP1", "FC5"): ("FP1", 2), ("FP1", "FC6"): (None, 0),
    ("FP1", "FC8"): ("FP1", 1), ("FC1", "FC2"): ("FC1", 1),
    ("FC1", "FC5"): ("FC1", 1), ("FC1", "FC6"): ("FC6", 2),
    ("FC1", "FC8"): (None, 0), ("FC2", "FC5"): ("FC2", 1),
    ("FC2", "FC6"): ("FC6", 2), ("FC2", "FC8"): ("FC8", 1),
    ("FC5", "FC6"): ("FC6", 2), ("FC5", "FC8"): ("FC8", 2),
    ("FC6", "FC8"): ("FC6", 1),
}
TOP_COUNT = 3
PERCENT = 100

function_count = len(FUNCTIONS)
expected = function_count * (function_count - 1) // 2
print(f"Comparaisons attendues : {expected}, données : {len(COMPARISONS)}")

totals = {name: 0 for name in FUNCTIONS}
for winner, mark in COMPARISONS.values():
    if winner is not None:  # None: tie, no point for anyone
        totals[winner] += mark
total_sum = sum(totals.values())
weights = {name: totals[name] / total_sum * PERCENT for name in FUNCTIONS}

# Heaviest first; sorted() keeps the list order between equal weights.
ranking = sorted(FUNCTIONS, key=weights.get, reverse=True)
for name in ranking:
    unit = "points" if totals[name] > 1 else "point"
    print(f"{name} : {totals[name]} {unit}, poids {weights[name]:g} %")
print(f"S = {total_sum}, somme des poids : {sum(weights.values()):g} %")

top = ranking[:TOP_COUNT]
top_weight = sum(weights[name] for name in top)
print(f"Fonctions prioritaires : {', '.join(top)}, {top_weight:g} % du poids")
```

# Ce qu'il faut retenir

- Une fonction de service est une action attendue du produit, exprimée en finalité : un verbe à l'infinitif, des compléments pris dans le milieu extérieur, aucune solution.

- Une fonction principale relie deux éléments du milieu extérieur à travers le produit ; une fonction contrainte adapte le produit à un seul élément.

- On repère les fonctions par des codes FP1, FC1… et l'on distingue fonctions d'usage et fonctions d'estime.

- Le tri croisé compare chaque paire de fonctions avec une note de 0 à 3.

  - $\boldsymbol{C = \dfrac{n(n - 1)}{2}}$

- Le poids d'une fonction est sa part du total des points ; la somme des poids vaut 100 %, et tout arrondi s'annonce.

  - $\boldsymbol{w_i = \dfrac{N_i}{S} \times 100}$

- Un poids nul ne retire pas la fonction du cahier des charges : il dit seulement qu'elle passe après les autres.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Écrire une fonction | verbe à l'infinitif, compléments du milieu extérieur, aucune solution | Règle 1 |
| Repérer une solution cachée | barrer les nombres et les composants | Pièges classiques |
| Classer une fonction | deux éléments : FP ; un seul élément : FC | Règle 2 |
| Nommer une fonction dans les documents | codes FP1, FC1… | Règle 2 |
| Compter les comparaisons | $C = n(n - 1)/2$ | Règle 4 |
| Noter une paire | 0 égalité, 1 légèrement, 2 moyennement, 3 nettement | Règle 4 |
| Calculer un poids | $w_i = N_i / S \times 100$ | Règle 5 |
| Décider où porter l'effort | histogramme trié, fonctions de tête | Exercice 3 |

# Ressources et liens

- [Fonctions de service : fonctions principales et fonctions contraintes](https://www.youtube.com/results?search_query=fonctions+de+service+fonction+principale+fonction+contrainte)
- [Tri croisé et hiérarchisation des fonctions](https://www.youtube.com/results?search_query=tri+crois%C3%A9+hi%C3%A9rarchisation+des+fonctions+analyse+fonctionnelle)
- [Méthode APTE (application aux techniques d'entreprise), analyse fonctionnelle du besoin](https://www.youtube.com/results?search_query=m%C3%A9thode+APTE+analyse+fonctionnelle+du+besoin)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel, Association française de normalisation (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
