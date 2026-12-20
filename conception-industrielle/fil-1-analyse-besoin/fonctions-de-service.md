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
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 1 « Déterminer le besoin d'un client dans un cas simple » ; ressource R1.04 « Ingénierie de construction mécanique » ; situation d'apprentissage et d'évaluation (SAÉ) « Analyse de produit grand public » du semestre 1 ; référentiel du métier : NF EN 1325 et NF EN 16271

**À la fin de ce cours, vous saurez :**

- écrire une fonction de service que deux fournisseurs comprennent de la même façon (exercice 1) ;
- reconnaître une fonction d'usage et une fonction d'estime (exercice 2) ;
- comparer les fonctions deux à deux et calculer leur poids (exercices 3 à 5) ;
- dire quand une décision change avec l'avis d'une seule personne (exercice 6) ;
- vérifier que les réponses d'un groupe sont cohérentes (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

## Quand cette méthode aide, quand elle gêne

| Situation | Le classement des fonctions… | Quoi faire |
|---|---|---|
| Budget limité, beaucoup d'attentes | **aide** : il montre où mettre l'argent | trier, puis soigner les premières fonctions |
| Métiers qui ne sont pas d'accord | **aide** : chacun doit donner ses raisons, paire par paire | noter les raisons à côté des notes |
| Trois ou quatre fonctions évidentes | **gêne** : le calcul n'apprend rien | les ranger à la main |
| Plus de dix fonctions | **gêne** : la réunion dure des heures | trier seulement celles qui font débat |
| Obligation de la loi, comme la sécurité | **gêne** si l'on s'en sert pour l'affaiblir | l'obligation reste entière, quel que soit son poids |

::: facile
Classer aide à choisir où dépenser.
Avec 3 ou 4 fonctions, on range à la main.
La loi ne se classe pas.
On la respecte toujours.
:::

# Les règles et les outils

## Règle 1 : écrire une fonction de service, six contrôles

Cette règle évite un malentendu avec le fournisseur.  On relit chaque phrase avec six contrôles.

- **Le produit est le sujet sous-entendu.** On écrit « Constituer des palettes… », et l'on lit « Le moyen de palettisation doit constituer des palettes… ».
- **Le verbe est à l'infinitif.** Il dit une action : constituer, protéger, résister, accepter.
- **Les compléments sont des éléments du milieu extérieur.** On retrouve chacun d'eux sur le diagramme pieuvre.
- **Aucune solution n'apparaît.** « Saisir les cartons par ventouses » décrit déjà un préhenseur.
- **Une fonction par phrase.** Deux verbes reliés par « et » donnent deux fonctions.
- **Pas de négation.** « Ne pas blesser l'opérateur » devient « protéger l'opérateur », qui se vérifie par un essai.

Les quantités (20 cartons/min, 12 kg) ne vont pas dans la phrase. Elles deviendront des **critères** et des **niveaux** au [cours suivant](criteres-niveaux-flexibilite.md).

## Règle 2 : repérer chaque fonction par un code

Cette règle évite de citer la même fonction sous trois noms différents. On distingue d'abord deux sortes de fonctions, vues au cours précédent.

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

## Règle 3 : séparer l'usage et l'estime

Cette règle évite de mesurer ce qui ne se mesure pas. Une fonction de service peut répondre à deux sortes d'attente.

- **Fonction d'usage.** Elle satisfait la partie rationnelle du besoin : constituer des palettes, résister à la poussière. On la mesure.
- **Fonction d'estime.** Elle satisfait une attente subjective : plaire, rassurer, donner une image. Sur une machine à café, « plaire au regard du client » en est une.

Les treize fonctions du moyen de palettisation sont des fonctions d'usage. Un bien d'équipement a rarement des fonctions d'estime. Une ligne visitée par les clients lors de leurs audits peut pourtant en avoir une, comme « donner une image soignée de l'atelier ».

::: facile
Une fonction d'**usage** rend un service utile.
Une fonction d'**estime** fait plaisir ou donne une belle image.
Une machine d'usine a surtout des fonctions d'usage.
:::

## Règle 4 : comparer les fonctions deux à deux

Cette règle évite que la personne qui parle le plus fort décide de l'ordre. L'outil s'appelle le **tri croisé**. Le groupe de travail compare chaque fonction à chacune des autres. Pour chaque paire, il désigne la fonction la plus importante pour le besoin et lui donne une **note** :

- **0** : les deux fonctions ont la même importance ; aucune ne marque de point ;
- **1** : la gagnante est légèrement supérieure ;
- **2** : elle est moyennement supérieure ;
- **3** : elle est nettement supérieure.

Le résultat s'écrit dans une grille en escalier. Chaque case contient le code de la gagnante et sa note. Avec $n$ fonctions, le nombre de comparaisons vaut :

$$C = \frac{n(n - 1)}{2}$$

C'est le nombre de paires, démontré au [cours précédent](milieu-exterieur-pieuvre.md#regle-4-examiner-toutes-les-paires-d-elements).

**Ce que cela représente.**

- **Données.** $n = 4$ fonctions dans l'exemple travaillé, $n = 13$ pour la liste complète du moyen de palettisation.
- **Résultat.** $C = 4 \times 3/2 = 6$ comparaisons pour 4 fonctions, et $C = 13 \times 12/2 = 78$ pour 13.
- **Interprétation.** Le nombre de comparaisons monte vite. Au-delà d'une dizaine de fonctions, on trie seulement les plus discutées.

![Tri croisé de quatre fonctions du moyen de palettisation : six comparaisons ; FP1 et FC6 totalisent 3 points chacune, FC8 2 points et FC5 0 point, sur une somme de 8, soit des poids de 37,5 %, 37,5 %, 25 % et 0 %](img/fs-tri-croise-principe.svg)

**Sur le schéma.**

- **Case de la ligne FP1, colonne FC5.** On y lit « FP1 2 » en bleu : constituer les palettes est moyennement plus important que résister à l'ambiance.
- **Case « égal 0 », écrite en gris.** Le groupe juge FP1 et FC6 d'égale importance : aucune des deux ne marque de point.
- **Colonne Total.** On additionne les notes de chaque fonction, où qu'elles soient dans la grille : $3 + 0 + 3 + 2 = 8$ points.
- **Interprétation.** La grille compte $\dfrac{4 \times 3}{2} = 6$ cases, une par paire de fonctions.

## Règle 5 : calculer le poids de chaque fonction

Cette règle évite de dépenser autant pour toutes les fonctions. On note $N_i$ le total de points de la fonction $i$, et $S$ la somme des totaux de toutes les fonctions. Le **poids** $w_i$ de la fonction $i$, en pourcentage, vaut :

$$w_i = \frac{N_i}{S} \times 100$$

La somme des poids vaut toujours 100 %, car la somme des $N_i$ vaut $S$ :

$$\sum_i w_i = \frac{\sum_i N_i}{S} \times 100 = \frac{S}{S} \times 100 = 100$$

Après un arrondi, la somme affichée peut valoir 99,9 ou 100,1 % : on écrit alors « arrondis au dixième ».

On trace ensuite l'**histogramme des poids**, les fonctions rangées de la plus lourde à la plus légère. La hauteur de chaque barre est proportionnelle au poids.

![Histogramme des poids des quatre fonctions de l'exemple, à l'échelle : FP1 37,5 %, FC6 37,5 %, FC8 25 % et FC5 0 %](img/fs-histogramme-exemple.svg)

**Sur le graphe.**

- **Barre bleue et barre rouge.** FP1 et FC6 montent chacune à $w = \dfrac{3}{8} \times 100 = 37{,}5$ %.
- **Barre violette.** FC8 monte à $w = \dfrac{2}{8} \times 100 = 25$ %.
- **Étiquette cyan.** FC5 reste à 0 % : elle a perdu toutes ses comparaisons.
- **Interprétation.** Deux fonctions portent $37{,}5 + 37{,}5 = 75$ % du poids ; les critères de ces fonctions demandent le plus de soin.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Fonction de service | action attendue du produit, exprimée en finalité | protéger les personnes présentes autour du poste |
| Fonction principale (FP) | relie deux éléments du milieu extérieur à travers le produit | FP1 : constituer des palettes EUR à partir des cartons |
| Fonction contrainte (FC) | adapte le produit à un seul élément du milieu extérieur | FC5 : résister à l'ambiance de l'atelier |
| Fonction d'usage | satisfait la partie rationnelle du besoin | les treize fonctions du moyen de palettisation |
| Fonction d'estime | satisfait une attente subjective | donner une image soignée de l'atelier |
| Tri croisé | comparaison des fonctions deux à deux, notée de 0 à 3 | grille en escalier |
| $n$ | nombre de fonctions comparées | 4 dans l'exemple, 6 dans l'exercice 5 |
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

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Besoin et consultation**. Il reçoit l'événement `Milieu décrit`. Il transmet l'événement `Fonctions de service priorisées` : chaque fonction, son code et son poids.

# Exemple travaillé

AeroRive réunit son groupe de travail : le responsable des méthodes, un opérateur de conditionnement, un technicien de maintenance et l'animateur sécurité. Ils partent du diagramme pieuvre.

**Étape 1, écrire une fonction par trait.** Chaque relation reçoit une phrase qui passe les six contrôles de la règle 1. On obtient la liste de la règle 2 : trois fonctions principales et dix fonctions contraintes.

**Étape 2, choisir les fonctions à trier d'abord.** Le groupe commence par les quatre fonctions les plus discutées en réunion : FP1, FC5, FC6 et FC8. Le tri porte donc sur $\dfrac{4 \times 3}{2} = 6$ paires.

**Étape 3, noter les six paires.** Le groupe argumente chaque comparaison, puis s'accorde sur une note.

| Paire | Gagnante | Note | Argument du groupe |
|---|---|---|---|
| FP1 et FC5 | FP1 | 2 | sans palettes, la ligne s'arrête |
| FP1 et FC6 | égalité | 0 | le groupe refuse de placer la production avant la sécurité, ou l'inverse |
| FP1 et FC8 | FP1 | 1 | le futur carton n'arrive que dans deux ans |
| FC5 et FC6 | FC6 | 2 | un accident pèse plus qu'une usure prématurée |
| FC5 et FC8 | FC8 | 2 | changer de machine dans deux ans ruinerait l'investissement |
| FC6 et FC8 | FC6 | 1 | la sécurité passe avant l'évolution du format |

**Étape 4, additionner et calculer les poids.** On obtient $N_{FP1} = 2 + 1 = 3$, $N_{FC5} = 0$, $N_{FC6} = 2 + 1 = 3$ et $N_{FC8} = 2$. La somme des totaux vaut :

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
- **Résultat.** $w_{FP1} = w_{FC6} = 37{,}5$ %, $w_{FC8} = 25$ % et $w_{FC5} = 0$ %. Ces valeurs sont exactes : $37{,}5 + 37{,}5 + 25 + 0 = 100$.
- **Interprétation.** FP1 et FC6 recevront les critères les plus détaillés. FC5 reste dans la liste : son poids nul veut dire que les autres fonctions passent avant elle. Elle n'est pas inutile pour autant.

Ce programme fait le tri et le calcul. Remplacez les fonctions et les notes par les vôtres :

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

> **Piège classique** : glisser une solution ou un nombre dans la phrase.
>
> **Copie fautive.** « Saisir les cartons de 12 kg par ventouses à 20 cartons par minute. »
>
> **Diagnostic.** Barrez les nombres et les noms de composants : il ne reste rien d'utile. Un palettiseur à couches, qui pousse des rangées entières, ne peut plus répondre.
>
> **Correction.** « Constituer des palettes EUR à partir des cartons de la ligne 3. » Les nombres iront dans les critères.

> **Piège n°2** : supprimer une fonction de poids nul.
>
> **Copie fautive.** « FC5, résister à l'ambiance, a 0 % : on l'enlève. »
>
> **Diagnostic.** Que se passe-t-il si elle n'est pas remplie ? La machine s'encrasse et s'arrête.
>
> **Correction.** Un poids nul veut dire « après les autres ». La fonction reste dans le cahier des charges.

> **Piège n°3** : corriger un poids pour que la somme tombe sur 100.
>
> **Copie fautive.** Les poids arrondis donnent 99,9 %. On ajoute 0,1 à l'un d'eux, sans le dire.
>
> **Diagnostic.** L'écart vient des arrondis, pas du calcul. La somme des valeurs exactes vaut 100 %.
>
> **Correction.** On écrit « arrondis au dixième », et l'on laisse 99,9 %.

> **Piège n°4** : marchander une obligation de sécurité.
>
> **Copie fautive.** « FC6 a seulement 10 % du poids, donc on accepte une protection moins bonne. »
>
> **Diagnostic.** La loi fixe un minimum. Aucun vote ne peut le baisser.
>
> **Correction.** Le poids dit combien d'efforts on met **au-delà** du minimum obligatoire.

> **Piège n°5** : prendre le poids pour une mesure.
>
> **Copie fautive.** « Le calcul prouve que FP1 compte 7 fois plus que FC2. »
>
> **Diagnostic.** Qui a donné les notes ? Un autre groupe aurait trouvé d'autres nombres.
>
> **Correction.** Le poids résume l'avis d'un groupe. On note qui a voté, et l'on vérifie si une note différente change la décision (exercice 6).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Corriger les phrases d'un stagiaire

**Difficulté : 1/5**

Un stagiaire propose cinq fonctions pour le moyen de palettisation :

- **a.** « Saisir les cartons avec une pince à ventouses. »
- **b.** « Ne pas tomber en panne. »
- **c.** « Utiliser le 400 V et l'air comprimé et résister à la poussière. »
- **d.** « Le robot doit protéger l'opérateur. »
- **e.** « Palettisation des cartons. »

1. Pour chaque phrase, dire quel contrôle de la règle 1 n'est pas respecté.
2. Proposer une écriture correcte, quand c'est possible.

**Solution**

| Phrase | Ce qui ne va pas | Écriture correcte |
|---|---|---|
| a | une solution : la pince | FP1 : constituer des palettes EUR à partir des cartons de la ligne 3 |
| b | une négation, et un résultat chiffrable plutôt qu'une action | pas de fonction : la disponibilité sera un critère de FP1 |
| c | trois fonctions dans une phrase | FC4, FC10 et FC5, séparées |
| d | le sujet est écrit, et c'est une solution : le robot | FC6 : protéger les personnes présentes autour du poste |
| e | pas de verbe | FP1 |

**À retenir.** Les phrases **a** et **e** disaient la même chose sans que personne le voie. Bien écrites, elles se rejoignent.

## Exercice 2 — Usage ou estime ?

**Difficulté : 2/5**

Voici six fonctions d'une machine à café de bureau :

- **a.** remplir une tasse de café chaud ;
- **b.** s'accorder avec la décoration de la salle ;
- **c.** résister à un choc de tasse ;
- **d.** donner une image moderne de l'entreprise ;
- **e.** accepter les tasses et les gobelets ;
- **f.** rassurer l'utilisateur sur la propreté de l'eau.

1. Classer chaque fonction : usage ou estime.
2. Comment vérifier une fonction d'usage ? Une fonction d'estime ?
3. La même machine est achetée pour un atelier. Quelles fonctions perdent leur intérêt ?

**Solution**

1. Usage : a, c et e. Estime : b, d et f.

2. Une fonction d'usage se mesure : température du café, hauteur de chute, diamètre des gobelets. Une fonction d'estime se vérifie en interrogeant des utilisateurs, par exemple « 8 personnes sur 10 la trouvent rassurante ».

3. Surtout b et d : personne ne choisit une machine d'atelier pour sa décoration. La fonction f reste utile. La propreté réelle de l'eau, elle, est une fonction d'usage à ajouter : la machine peut rassurer sans être propre.

## Exercice 3 — Combien de temps dure la réunion ?

**Difficulté : 2/5**

Le groupe passe 2 minutes sur chaque comparaison.

1. Combien de temps faut-il pour comparer les 13 fonctions de la règle 2 ?
2. La réunion ne peut pas dépasser 1 heure. Combien de fonctions peut-on trier ?
3. Comment choisir ces fonctions ?

**Solution**

1. $13 \times 12/2 = 78$ comparaisons, donc $78 \times 2 = 156$ min, soit 2 h 36 min.

2. En 60 min, on fait 30 comparaisons. Avec 8 fonctions : $8 \times 7/2 = 28$, cela passe. Avec 9 : $9 \times 8/2 = 36$, c'est trop. On peut trier **8 fonctions**.

3. On retire celles qui ne font pas débat, comme « utiliser le 400 V » : il n'y a rien à choisir. Elles restent dans la liste, sans poids. On garde celles où le groupe hésite.

## Exercice 4 — Le poids des fonctions d'un moyen de vissage

**Difficulté : 3/5**

Pour le moyen de vissage des carters du [premier cours](besoin-bete-a-cornes.md), le groupe retient quatre fonctions :

- **FP1.** Assembler les carters avec leurs vis serrées au couple.
- **FC1.** Soulager le poignet de l'opérateur.
- **FC2.** Enregistrer le couple de chaque vis pour le contrôle qualité.
- **FC3.** Accepter les deux références de carter de la ligne.

FP1 l'emporte sur FC1 (note 2), sur FC2 (note 2) et sur FC3 (note 3). FC1 l'emporte sur FC2 (note 1) et sur FC3 (note 2). FC2 l'emporte sur FC3 (note 1).

1. Le nombre de comparaisons est-il complet ?
2. Calculer le total et le poids de chaque fonction, arrondi au dixième.
3. Vérifier la somme. Que faire de FC3 ?

**Solution**

1. Oui : $4 \times 3/2 = 6$ comparaisons.

2. La somme des totaux vaut $S = 7 + 3 + 1 + 0 = 11$ :

| Fonction | Total | Calcul | Poids |
|---|---|---|---|
| FP1 | $2 + 2 + 3 = 7$ | $7/11 \times 100$ | 63,6 % |
| FC1 | $1 + 2 = 3$ | $3/11 \times 100$ | 27,3 % |
| FC2 | 1 | $1/11 \times 100$ | 9,1 % |
| FC3 | 0 | $0/11 \times 100$ | 0 % |

3. $63{,}6 + 27{,}3 + 9{,}1 = 100$ %. FC3 reste dans la liste : si la machine n'accepte qu'un carter, la moitié de la production ne passe plus.

## Exercice 5 — Six fonctions à hiérarchiser

**Difficulté : 4/5**

Le groupe d'AeroRive compare six fonctions : FP1, FC1, FC2, FC5, FC6 et FC8. Il garde les six notes de l'exemple travaillé.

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

1. Vérifier que toutes les comparaisons sont présentes.
2. Calculer le total et le poids de chaque fonction.
3. Quelles fonctions méritent le plus d'attention ?

**Solution**

1. Il en faut $6 \times 5/2 = 15$ : le tableau en contient 15.

2. La somme des totaux vaut $S = 7 + 7 + 3 + 2 + 1 + 0 = 20$. Chaque point vaut donc $100/20 = 5$ % :

| Fonction | FP1 | FC6 | FC8 | FC1 | FC2 | FC5 |
|---|---|---|---|---|---|---|
| Total | 7 | 7 | 3 | 2 | 1 | 0 |
| Poids | 35 % | 35 % | 15 % | 10 % | 5 % | 0 % |

![Tri croisé de six fonctions du moyen de palettisation : quinze comparaisons ; totaux FP1 7, FC1 2, FC2 1, FC5 0, FC6 7, FC8 3, somme 20 ; poids 35 %, 10 %, 5 %, 0 %, 35 % et 15 %](img/fs-tri-croise-pivot.svg)

**Sur le schéma.**

- **Cases en gris.** Deux égalités, qui ne rapportent aucun point.
- **Colonne Total.** Pour FC6, on additionne les cases rouges de toute la grille : $2 + 2 + 2 + 1 = 7$.
- **Interprétation.** Le total d'une fonction ne se lit pas seulement sur sa ligne : c'est l'erreur la plus fréquente.

3. FP1, FC6 et FC8 réunissent $35 + 35 + 15 = 85$ % du poids.

![Histogramme des poids des six fonctions : FP1 35 %, FC6 35 %, FC8 15 %, FC1 10 %, FC2 5 % et FC5 0 % ; les trois premières réunissent 85 % du poids](img/fs-histogramme-pivot.svg)

**Sur le graphe.**

- **Accolade verte.** La moitié des fonctions porte 85 % du poids.
- **Interprétation.** L'effort va d'abord à ces trois-là.

**Décision.** FP1, FC6 et FC8 recevront les critères les plus détaillés et des essais propres. Le futur carton de 8 kg (FC8) doit donc être exigé dès l'achat. Les autres fonctions restent au cahier des charges, avec des exigences courantes.

## Exercice 6 — Le technicien n'était pas là

**Difficulté : 4/5**

Le technicien de maintenance était absent de la réunion de l'exercice 5. À son retour, il explique que le dernier équipement a coûté 60 heures d'arrêt, faute d'accès aux pièces. Le groupe revoit trois notes sur FC2 (permettre l'entretien du poste) :

- FC1 et FC2 : égalité ;
- FC2 l'emporte sur FC5 avec la note 3 ;
- FC2 l'emporte sur FC8 avec la note 2.

1. Calculer les nouveaux totaux.
2. Calculer les nouveaux poids, arrondis au dixième. Que vaut leur somme ?
3. Qu'est-ce qui change dans la décision ? Qu'est-ce qui ne change pas ?
4. Quelle règle de réunion en tirer ?

**Solution**

1. FC2 gagne $3 + 2 = 5$ points. FC1 perd son point contre FC2 : il lui en reste 1. FC8 perd le sien : il lui en reste 2. FP1 et FC6 gardent 7, FC5 garde 0. La somme vaut $S = 7 + 7 + 5 + 2 + 1 + 0 = 22$.

2. FP1 et FC6 : 31,8 %. FC2 : 22,7 %. FC8 : 9,1 %. FC1 : 4,5 %. FC5 : 0 %. La somme des arrondis vaut 99,9 % : c'est normal.

3. FC2 passe de la cinquième à la troisième place. Elle doit recevoir des critères détaillés, comme un temps maximal pour changer une pièce. FP1 et FC6 restent en tête : cette partie de la décision est solide.

4. On ne vote pas sans les personnes qui vivront avec la machine. Et l'on écrit, à côté de chaque poids, qui était présent.

![Exercice 6 : poids avant et après l'avis du technicien ; FC2 passe de 5 à 22,7 %, FC8 de 15 à 9,1 %, FP1 et FC6 restent en tête](img/fs-ex-avis.svg)

**Sur le graphe.**

- **Barres de FC2.** Trois notes changées suffisent à multiplier son poids par plus de 4.
- **Barres de FP1 et de FC6.** Elles baissent un peu, car le total des points augmente.
- **Interprétation.** Avant de s'appuyer sur un classement, on regarde ce qui bouge quand une note change.

## Exercice 7 — Le groupe tourne-t-il en rond ? (exercice pivot : probabilités)

**Difficulté : 5/5**

Un groupe compare cinq fonctions A, B, C, D et E, sans égalité. Voici les gagnantes : A l'emporte sur les quatre autres. B l'emporte sur C et D. C l'emporte sur D et E. D l'emporte sur E. E l'emporte sur B.

Une **boucle** est un groupe de trois fonctions qu'on ne peut pas ranger : X avant Y, Y avant Z, et pourtant Z avant X.

1. Trouver une boucle dans ces réponses. Pourquoi est-elle gênante ?
2. Combien y a-t-il de groupes de trois fonctions parmi cinq ?
3. Dans un groupe **sans** boucle, une fonction l'emporte sur les deux autres. En déduire que le nombre de boucles vaut :

$$T = \frac{n(n-1)(n-2)}{6} - \sum_i \frac{v_i(v_i - 1)}{2}$$

   où $v_i$ est le nombre de victoires de la fonction $i$.

4. Calculer $T$ ici.
5. Si l'on répondait à pile ou face, quelle serait la probabilité qu'un groupe de trois soit une boucle ? Combien de boucles aurait-on en moyenne ? Comparer.
6. Quelle comparaison faut-il rediscuter en premier ?

**Rappel.** [Probabilités simples](../../mathematiques/fil-4-statistiques/probabilites-simples.md) : quand tous les cas ont la même chance, on divise le nombre de cas favorables par le nombre de cas possibles.

**Solution**

1. B avant C, C avant E, E avant B. On ne peut pas ranger ces trois fonctions : chacune devrait passer devant l'autre. Leur poids ne veut plus dire grand-chose.

2. On choisit trois fonctions dans l'ordre, puis on divise par les 6 ordres possibles : $5 \times 4 \times 3/6 = 10$ groupes.

3. Une fonction qui a $v_i$ victoires l'emporte sur $v_i(v_i - 1)/2$ paires d'autres fonctions (règle 4). Chacune de ces paires forme avec elle un groupe sans boucle. Un groupe sans boucle a une seule gagnante, donc il est compté une seule fois. Il reste les boucles.

4. Victoires : A 4, B 2, C 2, D 1, E 1. La somme vaut $6 + 1 + 1 + 0 + 0 = 8$, donc $T = 10 - 8 = 2$ boucles. La seconde est B, D, E.

5. Trois comparaisons à pile ou face donnent $2^3 = 8$ cas. Deux sont des boucles, une dans chaque sens : la probabilité vaut $2/8 = 0{,}25$. Sur 10 groupes, on attend $10 \times 0{,}25 = 2{,}5$ boucles. Avec 2 boucles, le groupe fait **à peine mieux que le hasard**.

6. **E et B** : cette paire est dans les deux boucles. Si B l'emporte, il n'en reste aucune, et l'ordre devient A, B, C, D, E.

**Décision.** On rediscute cette seule paire avant de calculer les poids. Souvent, une phrase n'avait pas le même sens pour tous.

Ce programme cherche les boucles. Remplacez les victoires par celles de votre groupe :

```python run
from itertools import combinations

WINS = {"A": "BCDE", "B": "CD", "C": "DE", "D": "E", "E": "B"}

def is_loop(group):
    """Dans une boucle, chacune des trois l'emporte une fois."""
    return all(sum(y in WINS[x] for y in group) == 1 for x in group)

loops = [group for group in combinations(WINS, 3) if is_loop(group)]
print(f"boucles : {len(loops)}")
for group in loops:
    print(", ".join(group))
```

![Exercice 7 : flèches de la gagnante vers la perdante entre les fonctions B, C, D et E ; la flèche rouge de E vers B ferme deux boucles](img/fs-ex-boucles.svg)

**Sur le schéma.**

- **Flèches grises.** Elles descendent toutes de B vers E : un ordre existe.
- **Flèche rouge.** Elle remonte de E vers B et ferme les deux boucles. La fonction A, qui gagne partout, n'est pas dessinée.
- **Interprétation.** Une seule réponse suffit à rendre un classement douteux.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Ne pas faire de bruit. » Pourquoi cette phrase n'est-elle pas une bonne fonction ?
2. Une fonction relie le produit à un seul élément du milieu extérieur. Quelle est sa sorte ?
3. On compare 7 fonctions deux à deux. Combien de comparaisons faut-il ?
4. Une fonction a 6 points sur un total de 24. Quel est son poids ?
5. Une fonction a un poids de 0 %. Faut-il la supprimer ? Répondez par oui ou non et justifiez.

**Solution**

1. **Elle contient une négation.** On écrit par exemple « respecter le calme de l'atelier », et le niveau de bruit devient un critère. À revoir : [Règle 1](#regle-1-ecrire-une-fonction-de-service-six-controles).
2. **Une fonction contrainte.** À revoir : [Règle 2](#regle-2-reperer-chaque-fonction-par-un-code).
3. **21.** $7 \times 6/2 = 21$. À revoir : [Règle 4](#regle-4-comparer-les-fonctions-deux-a-deux).
4. **25 %.** $6/24 \times 100 = 25$. À revoir : [Règle 5](#regle-5-calculer-le-poids-de-chaque-fonction).
5. **Non.** Elle passe après les autres, mais elle reste demandée. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Une fonction de service s'écrit avec un verbe à l'infinitif, sans solution, sans nombre et sans négation.
- Deux éléments reliés : fonction principale. Un seul : fonction contrainte.
- On compare les fonctions deux à deux, avec une note de 0 à 3 :
  - $\boldsymbol{C = \dfrac{n(n - 1)}{2}}$
- Le poids est la part des points :
  - $\boldsymbol{w_i = \dfrac{N_i}{S} \times 100}$
- Un poids résume l'avis d'un groupe. Il ne supprime aucune fonction, et il ne baisse aucune obligation.
- Image mentale : un tournoi. Chaque fonction joue contre toutes les autres, et l'on compte les points à la fin.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Écrire une fonction | verbe à l'infinitif + éléments du milieu extérieur, sans solution ni nombre | Règle 1 |
| Repérer une solution cachée | barrer les nombres et les composants, puis relire | Piège 1 |
| Classer une fonction | deux éléments : FP ; un seul : FC | Règle 2 |
| Vérifier une fonction | usage : une mesure ; estime : un avis d'utilisateurs | Règle 3, exercice 2 |
| Compter les comparaisons | nombre de fonctions × (ce nombre − 1) ÷ 2 | Règle 4 |
| Noter une paire | 0 égalité, 1 légèrement, 2 moyennement, 3 nettement | Règle 4 |
| Calculer un poids | points de la fonction ÷ total des points × 100 | Règle 5 |
| Juger si le classement est solide | changer une note et regarder si l'ordre change | Exercice 6 |
| Trouver une réponse incohérente | chercher X avant Y, Y avant Z, Z avant X | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : définition et écriture des fonctions de service, fonctions principales et contraintes.
- [*Compromis complexité, efficacité et coût*, fiche 1.1.3 de technologie, académie de Bordeaux, 2017 (PDF)](https://ent2d.ac-bordeaux.fr/disciplines/sti-lycee/wp-content/uploads/sites/41/2017/10/T.C.-1.1.3.pdf) : tableau de tri croisé, notes de 0 à 3 et poids en pourcentage.

## Vidéos et liens

- [Vidéos : tri croisé et hiérarchisation des fonctions (YouTube)](https://www.youtube.com/results?search_query=tri+crois%C3%A9+hi%C3%A9rarchisation+des+fonctions+analyse+fonctionnelle)
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
