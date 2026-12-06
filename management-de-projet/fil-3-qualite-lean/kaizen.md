---
titre: Kaizen : améliorer un peu, tous les jours, avec ceux qui font
niveau: intermediaire
tags: [industrie, kaizen, amelioration-continue]
ordre: 2
resume: La boucle d'amélioration continue par petits pas — chantier kaizen de 5 jours, PDCA, 5 pourquoi, SMED et standardisation — appliquée à la réduction du temps de changement d'une série de montage de 45 à 12 minutes, avec carte de contrôle avant/après.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : Toyota Production System, Masaaki Imai** · **Vient de** : [Lean](lean.md) · **Sert à** : [Lean Six Sigma](lean-six-sigma.md), [CMMI](cmmi.md)

# Ce que la méthode représente

## Le problème que le kaizen résout

Le cours [Lean](lean.md) a donné la carte : où sont les gaspillages, où passe la valeur. Mais une carte ne fait pas avancer. Un atelier de montage qui change de série en 45 minutes perd, à 2 changements par jour, $2 \times 33 = 66$ minutes de production par jour — 11 % de deux équipes de 8 h. Le kaizen est la démarche qui transforme le diagnostic en mouvement : des **petits pas**, faits **par ceux qui font**, **tous les jours**, puis figés dans un standard écrit jusqu'au prochain pas.

La différence avec un projet d'amélioration classique n'est pas la taille du gain mais le moteur : un projet Six Sigma mobilise des experts sur des semaines pour un saut chiffré ; un kaizen mobilise l'équipe elle-même sur des heures pour un pas modeste — mais tous les jours, sur tous les postes. Les deux se complètent, ils ne se remplacent pas (le fil le montrera avec [Lean Six Sigma](lean-six-sigma.md)).

::: facile
Une carte montre les problèmes.
Elle fait peu avancer à elle seule.
Le **kaizen** fait de petits progrès chaque jour.
Ce sont les opérateurs qui proposent ces progrès.
:::

## Le PDCA : la boucle d'un pas d'amélioration

Chaque pas de kaizen suit la même boucle : Planifier (observer, mesurer, émettre une hypothèse), Faire (essayer sur une machine, un jour), Vérifier (comparer les mesures avant/après), Agir (standardiser si c'est mieux, dérouler ailleurs, ou abandonner honnêtement).

```mermaid
flowchart TB
    P["Plan<br/>observer au gemba<br/>mesurer, hypothèse"] --> D["Do<br/>essayer sur 1 poste<br/>1 jour"]
    D --> C["Check<br/>comparer avant / après<br/>chiffres, pas impressions"]
    C --> A{"Amélioré ?"}
    A -- "oui" --> S["Standardiser<br/>écrire, afficher, former"]
    A -- "non" --> P
    S --> P
```

La boucle n'a pas de fin par accident : c'est sa définition. Le standard d'aujourd'hui est le point de départ de demain — [CMMI](cmmi.md) appellera cette mécanique « amélioration des processus » à l'échelle d'une organisation.

> **À retenir** : un pas de kaizen n'est terminé que lorsque le nouveau fonctionnement est écrit dans un standard et vérifié par des mesures — sinon il s'efface en trois semaines.

::: facile
Chaque progrès suit 4 étapes.
1. On **prévoit** : on observe et on mesure.
2. On **fait** : on essaie en petit.
3. On **vérifie** : on mesure le résultat.
4. On **agit** : on garde la bonne solution.
Puis on recommence.
:::

## Le chantier kaizen de 5 jours

L'unité de travail du kaizen est le **chantier** : une semaine, une équipe mixte (2 opérateurs, 1 chef d'équipe, 1 méthodes, 1 maintenance), un objectif chiffré unique. Le déroulé type (dessin 2) :

```mermaid
flowchart TB
    J1["Jour 1<br/>formation, objectif chiffré<br/>état des lieux"] --> J2["Jour 2<br/>observation au gemba<br/>chronométrage"]
    J2 --> J3["Jour 3<br/>analyse 5 pourquoi<br/>idées, choix"]
    J3 --> J4["Jour 4<br/>essais sur la machine<br/>mesures"]
    J4 --> J5["Jour 5<br/>standard écrit<br/>présentation à la direction"]
```

Le jour 5 se termine par une présentation des opérateurs eux-mêmes à la direction : c'est le garde-fou contre le « kaizen de bureau », fait par les méthodes seuls dans un salon.

::: facile
Un **chantier kaizen** dure 1 semaine.
Une petite équipe mixte y travaille.
Elle observe, essaie et mesure.
Le 5e jour, les opérateurs présentent le résultat à la direction.
:::

## Le SMED : l'exemple emblématique

Le changement de série se décompose en **opérations internes** (machine arrêtée obligatoirement : débrasage, montage du nouvel outillage) et **opérations externes** (réalisables machine en marche : préparer les pièces, apporter l'outillage). La règle SMED tient en deux mouvements : séparer puis convertir (dessin 3).

1. **Séparer** : déplacer en externe tout ce qui ne demande pas l'arrêt. Sur l'atelier de montage, l'outillage et les premières pièces étaient cherchés **pendant** l'arrêt : 13 minutes déplacées hors arrêt sans un euro investi.
2. **Convertir** : rendre internes les opérations restantes plus rapides — attaches rapides au lieu de boulons, préréglage hors machine sur un gabarit.

![Décomposition SMED du changement de série : avant, 32 minutes internes en rouge et 13 minutes externes mal placées dans la zone machine arrêtée ; après, 12 minutes internes et la préparation déplacée en zone machine en marche, de 45 à 12 minutes](img/kaizen-smed.svg)

Ce que cela représente : le temps de changement n'est pas une fatalité technique, c'est une somme d'habitudes. La mesure avant/après le prouve — et la carte de contrôle montre que le gain **tient** dans le temps, ce qui est la vraie difficulté (dessin 4).

::: facile
On change d'outil sur une machine.
Pendant ce temps, la machine est arrêtée.
On prépare le plus de choses possible avant l'arrêt.
On rend le reste plus rapide.
Le changement d'outil devient beaucoup plus court.
:::

# Les règles et les indicateurs

## Le standard écrit : la mémoire du pas

Un standard est une photographie du meilleur moyen connu, **aujourd'hui** : les étapes, les temps attendus, les points de contrôle. Il a trois usages : former un nouvel arrivant, détecter une dérive (le temps réel s'écarte du standard), servir de base au prochain kaizen. Un standard non daté n'est pas un standard ; un standard daté depuis plus d'un an sans révision n'est pas vivant.

Ce que cela représente : le standard est le tiret du chronomètre. Sur l'atelier de montage, le standard après chantier annonce 12 minutes ; la carte de contrôle des changements suivants permet de dire, mesure par mesure, si le standard est tenu ou s'il se dégrade déjà (dessin 4).

## La carte de contrôle : vérifier que le gain tient

Les 10 changements chronométrés avant chantier donnent une moyenne de 45,7 minutes et une dispersion mesurée par l'écart-type :

$$\sigma = \sqrt{\frac{1}{n}\sum (x_i - \bar{x})^2} = 1{,}8 \text{ min}$$

Les limites naturelles du processus, à $\pm 3\sigma$, valent $\bar{x} + 3\sigma = 45{,}7 + 5{,}4 = 51{,}1$ et $\bar{x} - 3\sigma = 40{,}3$. Après chantier, la moyenne tombe à 12,0 minutes avec $\sigma = 0{,}7$ : les limites deviennent 10,0 et 14,0. Le processus a changé de monde — c'est le « Check » du PDCA, et c'est chiffré (dessin 4).

## Les 5 pourquoi : remonter à la cause, pas au coupable

Un essai de série rate son réglage, 6 minutes perdues. Pourquoi ? Le gabarit était mal posé. Pourquoi ? Le repère était masqué par des copeaux. Pourquoi ? Pas de soufflette au poste. Pourquoi ? L'outillage de nettoyage est en dotation commune, au fond de l'atelier. Pourquoi ? Personne n'a jamais listé le matériel d'un poste dans le standard. Contre-mesure : un standard de poste avec liste d'outillage — pas « faire attention au réglage ».

Ce que cela représente : cinq questions valent mieux qu'une consigne. La chaîne s'arrête quand la contre-mesure est **de l'organisation ou du matériel**, jamais de l'attention humaine : « faire attention » n'est pas un standard.

## Le takt time : la cadence imposée par le client

Le [Lean](lean.md) a posé le takt time ; le kaizen le réutilise comme cible de chaque pas d'amélioration :

$$\text{Takt} = \frac{\text{temps disponible}}{\text{demande client}}$$

Avec 440 minutes disponibles et 800 pièces demandées : $\text{Takt} = 440 \times 60 / 800 = 33$ secondes. Tout poste au-dessus de 33 s est un candidat au prochain chantier ; le temps de changement de série, lui, se traite à part parce qu'il ne se produit pas à chaque pièce — mais il pèse sur le temps réellement disponible, et c'est ainsi que le SMED augmente la capacité sans machine neuve.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| PDCA | Planifier, Faire, Vérifier, Agir | Boucle du chantier SMED |
| Gemba | Le lieu réel du travail | 6 h d'observation au poste le jour 2 |
| Interne / externe | Opérations machine arrêtée / en marche | 32 min internes avant chantier |
| Standard | Meilleur moyen connu, écrit et daté | 12 min affichées au poste |
| $\bar{x} \pm 3\sigma$ | Limites naturelles du processus | Après chantier : 10,0 à 14,0 min |
| Takt | Cadence imposée par la demande | 33 s par pièce |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean<br/>voir la valeur<br/>repérer les gaspillages"] --> K["Kaizen<br/>faire le premier pas<br/>puis tous les suivants"]
    K --> SS["Lean Six Sigma<br/>les pas qui demandent<br/>des statistiques"]
    K --> C["CMMI<br/>la même discipline<br/>à l'échelle d'un service"]
```

Kaizen est l'exécution du diagnostic. [Lean](lean.md) a identifié le gaspillage — 33 minutes par changement, 11 % de la capacité — ; le chantier kaizen le transforme en 12 minutes standardisées, mesurées et tenues. Les deux font un seul mouvement : sans carte, le kaizen tape au hasard ; sans kaizen, la carte reste affichée au mur.

Vers la suite du fil : quand un pas d'amélioration demande plus qu'un chantier d'une semaine — une variabilité qu'il faut comprendre, une relation de cause à effet à prouver —, il passe la main à [Lean Six Sigma](lean-six-sigma.md) et à sa méthode DMAIC. Et quand la discipline « standardiser, mesurer, améliorer » quitte l'atelier pour devenir la façon dont toute une organisation gère ses processus, elle porte un autre nom : [CMMI](cmmi.md).

# Exemple travaillé

Atelier de montage, changement de série à 45 minutes, 2 changements par jour. Chantier kaizen de 5 jours, objectif affiché : **12 minutes**.

**Étape 1 — Mesurer avant (jour 2).** 10 changements chronométrés : 43, 48, 46, 44, 47, 45, 49, 44, 46, 45. Moyenne :

$$\bar{x} = \frac{43+48+46+44+47+45+49+44+46+45}{10} = \frac{457}{10} = 45{,}7 \text{ min}$$

Écart-type : $\sigma = 1{,}8$ min. Limites naturelles : 40,3 à 51,1 min. ✓ Le processus est stable : le gain devra venir d'un changement de processus, pas d'un « effort ».

**Étape 2 — Décomposer interne / externe (jour 3).** Chronométrage poste par poste : 32 minutes d'opérations internes (débrasage 9, montage outillage 14, réglages 6, essais 3) et 13 minutes d'opérations externes réalisées machine arrêtée (recherche outillage 8, préparation des pièces 5). ✓ $32 + 13 = 45$ min, cohérent avec la moyenne mesurée de 45,7 min.

**Étape 3 — Séparer puis convertir (jour 4).** Outillage et premières pièces préparés machine en marche par le régleur de l'équipe précédente : $-13$ min d'arrêt. Attaches rapides sur les 4 points de brasage : débrasage 9 → 4 min. Préréglage hors machine sur gabarit : montage 14 → 8 min ; réglages 6 → 0 (préréglés). Essais 3 → 0 (gabarit de contrôle externe). Total prévu : $4 + 8 = 12$ min. ✓

**Étape 4 — Vérifier après (jours 4 et 5).** 10 changements après standard : 12, 13, 12, 11, 12, 13, 12, 12, 11, 12. Moyenne 12,0 min ; $\sigma = 0{,}7$ ; limites 10,0 à 14,0. Aucun point hors limites, aucun dérapage au fil des 10 mesures : le standard tient. ✓

![Carte de contrôle des temps de changement : 10 points avant chantier autour de 45,7 minutes avec limites à 40,3 et 51,1, puis 10 points après chantier autour de 12,0 minutes avec limites à 10,0 et 14,0 — deux processus distincts, aucun point hors limites](img/kaizen-carte-controle.svg)

**Sur le graphe.** Les deux nuages de points ne se chevauchent pas : le plus mauvais changement après chantier (13 min) reste très en dessous du meilleur avant chantier (43 min). Les limites se resserrent aussi — de ±5,4 à ±2,1 min autour de la moyenne : le nouveau processus est non seulement plus rapide mais **plus prévisible**, ce qui est la condition pour dimensionner les stocks d'en-cours entre séries. Vérification : $45{,}7 - 12{,}0 = 33{,}7$ min gagnées par changement, soit $2 \times 33{,}7 \approx 67$ min de production récupérées par jour, cohérent avec les 11 % de capacité annoncés en tête de cours. ✓

Carte de contrôle recalculée pas à pas :

```python run
import math

avant = [43, 48, 46, 44, 47, 45, 49, 44, 46, 45]
apres = [12, 13, 12, 11, 12, 13, 12, 12, 11, 12]

def carte(serie, nom):
    m = sum(serie) / len(serie)
    sigma = math.sqrt(sum((x - m) ** 2 for x in serie) / len(serie))
    print(f"{nom} : moyenne {m:.1f} min ; sigma {sigma:.1f} ; limites {m-3*sigma:.1f} a {m+3*sigma:.1f}")
    hors = [x for x in serie if abs(x - m) > 3 * sigma]
    print(f"  points hors limites : {len(hors)}")

carte(avant, "Avant chantier")
carte(apres, "Apres chantier")
print(f"Gain par changement : {sum(avant)/len(avant) - sum(apres)/len(apres):.1f} min")
```

Le programme affiche : avant, moyenne 45,7 min, limites 40,3–51,1, aucun point hors limites ; après, moyenne 12,0 min, limites 10,0–14,0, aucun point hors limites ; gain 33,7 min par changement. Deux processus stables, l'un remplaçant l'autre — c'est la signature d'une amélioration vraie et non d'un coup de chance.

# Pièges classiques

> **Piège classique** : le kaizen fait dans le salon. Les méthodes écrivent la nouvelle gamme au bureau, la communiquent au chef d'atelier, et le chantier de 5 jours devient une note de service. Résultat : le temps de changement passe de 45,7 à 40 minutes — le progrès mesuré vient du seul effet Hawthorne, puis remonte. Détection : qui a chronométré le jour 2 et présenté le jour 5 ? Si ce n'est pas un opérateur, le chantier n'en est pas un.

> **Piège n°2** : standardiser sans mesurer la tenue. Le standard est affiché au jour 5, les applaudissements tombent, et trois mois plus tard le changement repasse à 30 minutes par fuite lente — personne ne l'a vu car personne ne chronomètre plus. Contre-exemple : le temps après chantier monte de 12,0 à 12,4 puis 13,1 min sur les dernières mesures : encore dans les limites (14,0), mais la pente est visible sur la carte. Détection : un point de la carte de contrôle mesuré à chaque changement, affiché au poste.

> **Piège n°3** : chasser plusieurs gaspillages à la fois dans un chantier. L'équipe attaque le temps de changement, la recherche d'outils et la qualité des essais en même temps : 15 contre-mesures déployées, aucune vérifiable, et le jour 5 ne peut pas dire **ce qui a produit le gain**. Règle : un chantier, un objectif chiffré unique. Détection : la présentation du jour 5 peut-elle nommer la contre-mesure qui a enlevé chaque minute ? Ici : −13 min externes, −5 attaches rapides, −6 montage sur gabarit, −6 réglages préréglés, −3 essais sur gabarit de contrôle, soit −33 min sur les 45 chronométrés. ✓

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer un takt time et repérer la surcharge

Une ligne de montage de bouchons : 440 minutes disponibles par jour, demande client de 800 pièces par jour. La station 3 a un temps de cycle de 35 secondes. Le poste tient-il la cadence ? Quel pas de kaizen proposez-vous en priorité ?

1. Calculer le takt time en secondes.
2. Comparer au temps de cycle de la station 3.
3. Quantifier le déficit journalier et conclure.

**Solution complète.**

1. $\text{Takt} = \dfrac{440 \times 60}{800} = \dfrac{26\,400}{800} = 33$ secondes par pièce. ✓
2. Station 3 : 35 s > 33 s : **surcharge de 2 secondes par pièce** — la ligne ne tiendra pas la demande, quelle que soit la motivation de l'opérateur. ✓
3. Déficit : $2 \times 800 = 1\,600$ s = 26,7 min par jour. Le pas kaizen prioritaire : enlever 2 s au poste 3 (un geste, un emplacement, une visseuse en retour élastique) — pas acheter une machine (dessin 5).

![Calcul du takt time de l'exercice 1 : 440 minutes disponibles pour 800 pièces donnent un takt de 33 secondes, la station 3 à 35 secondes dépasse la ligne du takt de 2 secondes, soit 26,7 minutes de déficit par jour](img/kaizen-ex1-takt.svg)

**Sur le graphe.** La ligne rouge du takt (33 s) coupe la barre de la station 3 (35 s) : le dépassement se lit comme la hauteur de la partie orange. Le calcul $800 \times 2 = 1\,600$ s rejoint les 26,7 min affichées. ✓ Les stations 1 et 2 (31 et 32 s) restent sous la ligne : c'est la station 3, et elle seule, qui dimensionne le débit de la ligne.

## Exercice 2 — Décomposer un changement en interne et externe

Un changement de série sur presse dure 38 minutes : débrasage 8, recherche outillage 6, montage outillage 12, préréglage 7, essais 5. L'outillage et les pièces peuvent être préparés pendant que la presse finit la série courante. Quel nouveau temps de changement après avoir déplacé le possible en externe, sans investir ?

1. Classer les opérations en interne et externe.
2. Calculer le nouveau temps d'arrêt.
3. Calculer les pièces récupérées si la presse produit 1 pièce par minute.

**Solution complète.**

1. Interne (machine arrêtée obligatoirement) : débrasage 8, montage 12, préréglage 7, essais 5 = 32 min. Externe possible : recherche outillage 6 min (préparable pendant la série courante). ✓
2. Nouveau temps d'arrêt : $38 - 6 = 32$ minutes. ✓ Aucune autre opération n'est convertible sans investissement — la suite demandera des attaches rapides ou un préréglage hors presse (chantier suivant).
3. $38 - 32 = 6$ minutes d'arrêt en moins à 1 pièce/min = **6 pièces récupérées par changement**, soit à 2 changements/jour, 12 pièces par jour. ✓

![Décomposition de l'exercice 2 : barre de 38 minutes séparée en 32 minutes internes et 6 minutes externes déplacées hors arrêt, le nouveau temps de changement passe à 32 minutes sans investissement](img/kaizen-ex2-sm.svg)

**Sur le graphe.** La barre grise hachurée (6 min, recherche outillage) sort de la zone rouge « machine arrêtée » et rejoint la zone verte « machine en marche » : c'est tout le SMED, un déplacement avant toute conversion. Vérification : $32 + 6 = 38$, la somme ne change pas — seule sa répartition entre arrêt et marche change. ✓

## Exercice 3 — Prioriser les pas suivants (exercice pivot : décision)

Après le chantier SMED réussi, l'équipe remonte trois problèmes. A : changement de gabarit sans gabarit de contrôle, 4 min perdues par série, correctif facile (1 jour). B : pannes d'alimentation pièces, 8 min d'arrêt en moyenne 1 fois par semaine, cause non identifiée, correctif à étudier (2 semaines de méthodes). C : défaut d'alignement qui rejette 1 pièce sur 200, coût 3 € la pièce, 4 000 pièces par jour, correction estimée 3 jours. L'équipe a 5 jours-homme de méthodes sur le mois. Dans quel ordre lancer les pas de kaizen, et pourquoi ? (dessin 6)

1. Chiffrer le coût mensuel de chaque problème.
2. Rapporter chaque coût au coût de résolution en jours-homme.
3. Décider l'ordre et justifier ce qu'on ne fait pas maintenant.

**Solution complète.**

1. A : $4 \times 2 \times 20 = 160$ min/mois ≈ 2,7 h. B : $8 \times 4 = 32$ min/mois. C : $4\,000 \times 20 \times (1/200) = 400$ pièces/mois $\times 3\ € = 1\,200\ €$/mois. ✓
2. Rendement par jour-homme investi : A : 2,7 h gagnées pour 1 JH — faible en absolu mais immédiat. C : 1 200 €/mois pour 3 JH — le plus gros gain mensuel. B : 32 min/mois pour 2 JH de recherche **sans garantie** — le pire rapport coût/bénéfice. ✓
3. Ordre : **C d'abord** (1 200 €/mois récurrents, cause localisée, 3 JH), **A ensuite** (1 JH, libère le gabarit le mois suivant), **B en observation** : on installe d'abord un compteur d'arrêts (1 h de travail) pour fabriquer les données du futur chantier au lieu d'investir 2 JH de méthodes dans une cause inconnue. Ce qu'on ne fait pas : tout traiter dans le mois — 6 JH nécessaires pour 5 disponibles ; l'arbitrage est le cœur du kaizen comme du [portefeuille de projets](../fil-4-pilotage/portefeuille.md) : la capacité est rare, même pour l'amélioration continue.

![Matrice de décision de l'exercice 3 : trois problèmes positionnés par coût mensuel et jours-homme nécessaires, C en haut à droite (1 200 euros par mois, 3 JH) lancé en premier, A ensuite, B en bas à gauche (32 minutes par mois, cause inconnue) mis en observation](img/kaizen-ex3-matrice.svg)

**Sur le graphe.** Le problème C domine : coût mensuel le plus élevé (1 200 €) et résolution certaine en 3 JH. A coûte moins mais ne prend qu'1 JH : bon second pas. B est le seul à combiner faible gain et incertitude — sa place naturelle est la case « observation », qui ne consomme que 1 heure de comptage. Vérification : $3 + 1 + 0{,}1 = 4{,}1$ JH ≤ 5 JH disponibles, le plan tient dans la capacité du mois. ✓

# Ce qu'il faut retenir

- Un pas d'amélioration n'est fini que standardisé et mesuré.

  - $\boldsymbol{\text{Standard daté} = \text{meilleur moyen connu aujourd'hui}}$

- Le temps de changement se réduit en séparant interne et externe, puis en convertissant.

  - $\boldsymbol{T_{\text{arrêt}} = \text{interne} + \text{externe mal placée}}$

- La tenue du gain se vérifie sur une carte de contrôle, pas sur une impression.

  - $\boldsymbol{\bar{x} \pm 3\sigma}$

- La cadence à tenir est imposée par le client, pas par la machine.

  - $\boldsymbol{\text{Takt} = \dfrac{\text{temps disponible}}{\text{demande client}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lancer un pas d'amélioration | Chantier kaizen 5 jours, objectif chiffré unique | Ce que la méthode représente |
| Boucler un pas | PDCA : mesurer avant, essayer, vérifier, standardiser | Ce que la méthode représente |
| Réduire un temps de changement | SMED : séparer interne/externe, puis convertir | Exemple travaillé |
| Vérifier que le gain tient | Carte de contrôle $\bar{x} \pm 3\sigma$ avant/après | Les règles |
| Remonter à une cause réelle | 5 pourquoi, arrêtés à une contre-mesure matérielle | Les règles |
| Cibler le poste à attaquer | Takt = temps disponible / demande client | Les règles |
| Prioriser les pas suivants | Coût mensuel / jours-homme, l'incertain en observation | Exercice 3 |

# Ressources et liens

- [Chercher « kaizen workshop 5 days » sur YouTube](https://www.youtube.com/results?search_query=kaizen+workshop+5+days)
- [Chercher « SMED changement de série » sur YouTube](https://www.youtube.com/results?search_query=SMED+changement+de+série)
- [Chercher « PDCA kaizen expliqué » sur YouTube](https://www.youtube.com/results?search_query=PDCA+kaizen+expliqué)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
