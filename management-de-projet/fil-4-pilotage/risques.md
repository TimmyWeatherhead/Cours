---
titre: Risques et incertitudes : payer l'imprévu avant qu'il n'arrive
niveau: intermediaire
classe: BAC+2
tags: [transversal, risques, incertitude]
ordre: 3
resume: Le registre des risques chiffre chaque menace identifiée (probabilité × impact), l'espérance monétaire (EMV) dimensionne la réserve pour imprévus et les quatre réponses (éviter, réduire, transférer, accepter) font baisser l'exposition. Le cours distingue aussi les deux réserves du PMBOK et le suivi mensuel du registre.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMBOK (PMI), domaine « incertitude »** · **Vient de** : [Estimation](estimation.md), [EVM — valeur acquise](evm.md) · **Sert à** : [Portefeuille de projets](portefeuille.md), [PMBOK et domaines de pratique](../fil-1-predictif/pmbok.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (pilotage d'un projet industriel) ; outils de probabilités des ressources de mathématiques (espérance) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « risques »

# Ce que la méthode représente

## Le problème : un budget qui ne prévoit que le soleil

L'[estimation](estimation.md) chiffre ce qu'on voit : les lots, les quantités, les prix du marché. Mais un chantier de dix mois traverse aussi ce qu'on ne voit pas encore : un fournisseur qui lâche, un sol plus mou que prévu, une autorisation qui traîne.

Deux erreurs opposées guettent le chef de projet :

- **Budget au plus juste.** Sans réserve, il casse au premier aléa.
- **Réserve « au doigt ».** Un même pourcentage partout (5 %, par exemple) immobilise de la trésorerie sans prouver qu'il couvre les menaces réelles.

La gestion des risques remplace ces deux extrêmes par un chiffrage. Chaque menace identifiée reçoit une probabilité et un impact, et la somme de ces chiffrages dimensionne la réserve. C'est l'esprit du fil rouge 4 : décider avec des chiffres, pas avec des impressions.

::: facile
Le budget compte ce qu'on voit.
Pendant le projet, des imprévus arrivent.
Il faut donc prévoir les **risques**.
:::

## Risque, problème, incertitude : trois mots, trois décisions

Le PMBOK distingue trois situations, et chacune appelle une décision différente.

- **Risque.** Un événement incertain, identifié et chiffré, qui n'est pas encore arrivé. Tant qu'il n'est pas là, on a le choix : l'éviter, le réduire, le transférer ou l'accepter.
- **Problème** (le PMBOK dit « issue »). Un risque déclenché : l'événement a eu lieu. Il reste à payer et à réagir, et c'est le rôle de la réserve pour imprévus.
- **Incertitude.** Ce qu'on n'a pas identifié ou pas su quantifier. On n'en connaît ni la probabilité ni l'impact, donc aucune réponse planifiée ne peut la viser.

Seule une réserve détenue plus haut, la réserve de gestion, peut amortir une incertitude. Cette distinction n'est pas une affaire de vocabulaire : elle décide *qui* décide et *quelle* poche d'argent paye.

```mermaid
flowchart TB
    A["Identifier<br/>revue de lancement,<br/>retours d'expérience"] --> B["Évaluer<br/>probabilité × impact"]
    B --> C["Répondre<br/>éviter, réduire,<br/>transférer, accepter"]
    C --> D["Suivre<br/>revue mensuelle<br/>du registre"]
    D --> E{"Déclenchement<br/>(trigger) ?"}
    E -->|non| D
    E -->|oui| F["Problème<br/>payé sur la réserve<br/>pour imprévus"]
    B --> G["Incertitude<br/>ni identifiée,<br/>ni quantifiable"]
    G --> H["Réserve de gestion<br/>détenue par la direction"]
```

> **À retenir** : un risque est un événement incertain identifié et chiffré *avant* qu'il n'arrive ; un problème est un risque arrivé qu'on paye.
>
> Une incertitude est ce qu'on n'a pas vu : seule une réserve de gestion, placée au-dessus de la ligne de base, peut l'amortir.

::: facile
Un **risque** peut arriver plus tard.
On peut encore agir avant.
Un **problème** est déjà arrivé.
Une **incertitude** est une valeur mal connue.
:::

# Les règles et les indicateurs

## Règle 1 — Le registre des risques : un tableau vivant, noté probabilité × impact

Cette règle prévient l'échec le plus banal : la « liste des risques » rédigée au lancement, rangée dans un classeur et jamais rouverte. Un registre utile est une pièce de pilotage, revue à chaque comité.

Chaque ligne du registre porte :

- la menace formulée (« le fournisseur unique de charpente fait faillite ») et sa cause ;
- une probabilité $P$, un impact $I$ et une criticité ;
- la réponse choisie, son propriétaire et son déclencheur.

La probabilité et l'impact se notent sur une grille à trois niveaux, pour forcer des choix comparables d'une ligne à l'autre. La criticité est leur produit :

$$\text{criticité} = P \times I$$

![Grille probabilité × impact 3 × 3 : les 8 risques du chantier sont positionnés ; R1 fournisseur unique en rouge (criticité 45 k€), R2 autorisation, R3 sol, R4 météo et R5 équipe en orange (10 à 18 k€), R6 acier, R7 livraison et R8 réseaux en vert (moins de 10 k€)](img/risques-grille.svg)

**Sur le schéma.**

- **Abscisse.** L'impact : mineur (moins de 25 k€ ou 5 jours), moyen (25 à 75 k€), majeur (plus de 75 k€).
- **Ordonnée.** La probabilité : faible (10 %), moyenne (30 %), forte (50 %).
- **Couleurs.** Le fond passe du vert au rouge quand la criticité monte. En haut à droite, on répond obligatoirement ; en bas à gauche, on peut accepter.
- **Calcul.** R1, le fournisseur unique, est le seul en zone rouge : $0{,}50 \times 90 = 45$ k€.
- **Interprétation.** R6, R7 et R8 (criticité sous 10 k€) se tolèrent en l'état, jusqu'à ce qu'ils bougent : c'est ce que la règle 6 surveille.

## Règle 2 — L'EMV : chiffrer la réserve risque par risque, pas au doigt

Cette règle prévient la réserve « plaquée » (un pourcentage unique) et la réserve symbolique qui saute au premier arbitrage. L'espérance monétaire d'un risque (expected monetary value, EMV) est sa probabilité multipliée par son impact :

$$\text{EMV} = P \times I$$

C'est l'espérance, vue en probabilités, de la variable « coût du risque » : elle vaut $I$ avec la probabilité $P$ et $0$ sinon. On la calcule pour chaque ligne du registre, puis on fait la somme.

Voici le registre complet des 8 risques du chantier, photographie brute au lancement :

| # | Menace | P | Impact (k€) | Criticité = EMV (k€) |
|---|---|---|---|---|
| R1 | Fournisseur unique de charpente défaillant | 0,50 | 90 | 45 |
| R2 | Autorisation d'exploitation retardée de 2 mois | 0,30 | 60 | 18 |
| R3 | Sol porteur insuffisant découvert en excavation | 0,10 | 150 | 15 |
| R4 | Météo défavorable sur les coulages de béton | 0,50 | 20 | 10 |
| R5 | Départ du chef de chantier en cours de projet | 0,30 | 40 | 12 |
| R6 | Hausse du prix de l'acier (+15 %) | 0,30 | 30 | 9 |
| R7 | Retard de livraison du pont roulant | 0,10 | 40 | 4 |
| R8 | Coordination des réseaux (électricité, informatique) ratée | 0,30 | 20 | 6 |

On vérifie une ligne : l'EMV de R1 vaut $0{,}50 \times 90 = 45$ k€. Puis on fait la somme :

$$\text{EMV cumulé} = 45 + 18 + 15 + 10 + 12 + 9 + 4 + 6 = 119\ \text{ k€}$$

**Ce que cela représente.**

- **Données.** Les 8 lignes du registre brut, avant toute réponse.
- **Méthode.** On additionne les espérances : $\sum \text{EMV} = 119$ k€.
- **Résultat.** $E(\text{coût}) = 119$ k€ : en moyenne, ces 8 menaces coûteront 119 k€ au projet si rien ne change.
- **Interprétation.** Ce n'est ni le pire (la somme des impacts vaut 450 k€) ni le meilleur (0 k€) : c'est la moyenne pondérée de tous les tirages possibles.

C'est sur ce registre **brut** qu'on choisit les réponses (règle 3). La réserve pour imprévus sera dimensionnée ensuite sur ce qui **reste** après les réponses (règle 5).

![Espérance monétaire des 8 risques : barres de 45, 18, 15, 10, 12, 9, 4 et 6 k€, colorées par zone de criticité, dont la somme vaut 119 k€](img/risques-emv.svg)

**Sur le graphe.**

- **Barres.** Chaque barre est la « facture moyenne » d'une menace.
- **Poids de R1.** R1 pèse à lui seul 45 k€ : $45 / 119 \approx 38\,\%$ de l'exposition totale.
- **Interprétation.** La somme des barres (119 k€) est l'exposition brute du chantier : c'est elle qu'on attaque avec les réponses, et elle justifie chaque euro de réserve demandé.

## Règle 3 — Quatre réponses, chacune payée au prix juste

Cette règle prévient les réponses réflexes (« assurons tout ! ») aussi bien que l'absence de réponse (accepter par oubli). Chaque risque majeur reçoit l'une des quatre réponses. La réponse se justifie par un calcul : son coût doit rester inférieur à ce qu'elle fait économiser en espérance.

- **Éviter** supprime la cause. R3 (sol porteur) : une étude géotechnique anticipée fait retenir un radier dès la conception, pour 8 k€. On paye 8 k€ certains pour effacer un EMV de 15 k€ et un sinistre de 150 k€ qui aurait été ingérable.
- **Réduire** fait baisser $P$, $I$ ou les deux. R4 (météo) : bâches et créneaux de coulage réservés, pour 3 k€ ; l'impact passe de 20 à 12 k€, l'EMV de 10 à 6 k€.
- **Réduire**, encore. R5 (équipe) : une doublure formée au poste clé, pour 2 k€ ; la probabilité passe de 0,30 à 0,15, l'EMV de 12 à 6 k€.
- **Transférer** fait porter le sinistre par un tiers, contre un prix connu. R1 (fournisseur unique) : une garantie de substitution coûte une prime de 12 k€, avec une franchise de 8 k€.
- **Accepter** garde le risque, couvert par la réserve. R2, R6, R7 et R8 restent au registre : aucune réponse n'est moins chère que leur EMV, et leur criticité est sous la zone rouge.

L'arbre de décision ci-dessous compare les deux options de R1.

![Arbre de décision du risque R1 : souscrire la garantie (prime 12 k€, franchise 8 k€) donne un coût espéré de 16 k€ contre 45 k€ en restant seul — la branche verte est retenue](img/risques-arbre.svg)

**Sur le schéma.**

- **Lecture.** Le carré est la décision, les cercles sont le hasard, et chaque feuille porte son coût complet, prime incluse.
- **Sans garantie.** $0{,}50 \times 90 + 0{,}50 \times 0 = 45$ k€.
- **Avec garantie.** $0{,}50 \times (12 + 8) + 0{,}50 \times 12 = 16$ k€.
- **Interprétation.** On choisit 16 contre 45 : le transfert économise 29 k€ d'espérance et remplace un sinistre de 90 k€, ingérable pour la trésorerie, par un coût connu.

Un transfert ne supprime pas le risque : il le déplace et le rend facturable.

## Règle 4 — Penser second ordre : les risques qui se déclenchent ensemble

Cette règle prévient le calcul naïf qui additionne des EMV en supposant tous les risques indépendants. Or deux risques partagent souvent une cause : ils se déclenchent ensemble, et leurs impacts s'aggravent l'un l'autre.

Exemple du chantier : si l'autorisation (R2) glisse de deux mois, les coulages de béton tombent en hiver. La météo (R4) devient alors bien plus probable, et le planning plus rigide. On mesure ce lien par une probabilité conditionnelle :

$$P_{\text{R2}}(\text{R4}) = 0{,}70$$

La probabilité que les deux tombent ensemble se calcule par la formule des probabilités composées :

$$P(\text{R2} \cap \text{R4}) = P(\text{R2}) \times P_{\text{R2}}(\text{R4}) = 0{,}30 \times 0{,}70 = 0{,}21$$

En supposant l'indépendance, on aurait trouvé $0{,}30 \times 0{,}50 = 0{,}15$. L'impact combiné n'est pas non plus $60 + 12 = 72$ k€ : les 25 k€ de décompression du planning s'ajoutent dès que les deux tombent ensemble.

$$I_{\text{combiné}} = 60 + 12 + 25 = 97\ \text{ k€}$$

![Scénario combiné R2 × R4 : la cause commune (autorisation repoussée → coulages en hiver) porte la probabilité conjointe de 0,15 à 0,21 et l'impact combiné de 72 à 97 k€ ; l'espérance bouge peu, la queue de distribution s'épaissit](img/risques-correlation.svg)

**Ce que cela représente.**

- **Données.** $P(\text{R2} \cap \text{R4}) = 0{,}21$ et un impact combiné de 97 k€.
- **Méthode.** On calcule l'espérance du scénario : $0{,}21 \times 97 \approx 20$ k€, du même ordre que la somme des EMV séparés, $18 + 6 = 24$ k€.
- **Résultat.** La moyenne se conserve à peu près, mais le P90 simulé monte : $\text{P90} \approx 120$ k€ au lieu de $108$ k€ (exemple travaillé, étape 5).
- **Interprétation.** Au lieu de deux sinistres séparés, on subit un sinistre unique de 97 k€.

La somme des EMV dimensionne la moyenne de la réserve ; les corrélations décident de la taille de la queue, donc de la trésorerie réellement nécessaire.

## Règle 5 — Deux réserves, deux lignes de base (PMBOK)

Cette règle prévient la confusion qui fait prêter à la direction de l'argent du projet, ou l'inverse. Le PMBOK distingue deux poches :

$$\text{ligne de base} = \text{coût direct} + \text{réserve pour imprévus}$$

$$\text{budget autorisé} = \text{ligne de base} + \text{réserve de gestion}$$

- **Réserve pour imprévus.** Elle couvre les risques *identifiés* du registre, après les réponses. Elle est *dans* la ligne de base, et le chef de projet la dépense sans autorisation supplémentaire.
- **Réserve de gestion.** Elle couvre les incertitudes non identifiées et les changements. Elle est *hors* ligne de base, détenue par la direction : y toucher est une décision de gouvernance.

![Cascade des réserves : coût direct 1 225 k€ + réserve pour imprévus 55 k€ = ligne de base 1 280 k€, puis + réserve de gestion 65 k€ = budget autorisé 1 345 k€ ; les réserves sont visibles, chiffrées et séparées](img/risques-cascade.svg)

**Sur le graphe.**

- **Coût direct.** Les réponses coûtent $8 + 12 + 3 + 2 = 25$ k€ et rejoignent le coût direct : $1\,200 + 25 = 1\,225$ k€.
- **Réserve pour imprévus.** Le registre résiduel vaut $4 + 18 + 6 + 6 + 9 + 4 + 6 = 53$ k€, arrondi à 55 k€ : la ligne de base vaut $1\,280$ k€.
- **Réserve de gestion.** La direction place environ 5 % au-dessus, soit 65 k€ : le budget autorisé vaut $1\,345$ k€.
- **Interprétation.** Quand la météo déclenche R4 et coûte 12 k€ payés sur la réserve, le projet reste dans sa ligne de base : pas de CV structurel en [EVM](evm.md), pas d'avenant.

Si l'argent de la gestion est touché, l'imprévu dépassait le chiffrage, et le signal remonte à ceux qui décident du budget.

## Règle 6 — Suivre le registre : revue mensuelle, classement, déclencheurs

Cette règle prévient le registre-musée : un risque noté au lancement ne vaut plus rien six mois plus tard si sa probabilité a changé.

La revue mensuelle du registre fait quatre choses :

- elle re-note $P$ et $I$ de chaque ligne ;
- elle ferme les risques arrivés à échéance ou traités ;
- elle ouvre les nouveaux risques ;
- elle regarde le classement, pour retraiter un risque qui monte avant qu'il n'atteigne la zone rouge.

Exemple : R6, le prix de l'acier, passe en cours de chantier de 0,30 à 0,50, et sa criticité de 9 à 15 k€. Chaque risque accepté ou surveillé porte aussi un **déclencheur** (trigger) : une borne observable et datée, qui transforme le risque en action sans nouvelle réunion.

![Revue du mois 7 : R6 monte au classement (P 0,30 → 0,50, criticité 9 → 15 k€) et porte son déclencheur « indice acier +10 % → commander ferme » ; R2 et R4 restent surveillés avec leurs propres bornes](img/risques-trigger.svg)

**Sur le schéma.**

- **Déclencheur.** C'est un capteur placé sur la cause du risque, pas sur ses conséquences : « si l'indice acier dépasse +10 %, commander ferme le lot charpente ».
- **Coût du contrôle.** La borne se vérifie en cinq minutes chaque mois. Attendre le sinistre coûterait l'écart entier entre le prix bloqué et le prix du marché.
- **Interprétation.** La revue mensuelle recalcule aussi l'EMV cumulé : c'est lui qui dit si la réserve pour imprévus reste à la bonne taille.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain (extension d'entrepôt) |
|---|---|---|
| Risque | événement incertain identifié, pas encore arrivé | fournisseur unique défaillant |
| Problème (« issue ») | risque déclenché, à payer et à réagir | météo : 12 k€ payés sur la réserve |
| Incertitude | ce qu'on n'a pas identifié ni quantifié | découverte en cours de chantier |
| Registre des risques | tableau vivant : menace, P, I, réponse, trigger, propriétaire | 8 lignes au lancement, 9 en cours |
| $P \times I$ | criticité, en k€ ou en jours | R1 : 0,50 × 90 = 45 k€ |
| EMV | espérance monétaire d'un risque | R2 : 0,30 × 60 = 18 k€ |
| $P_A(B)$ | probabilité de $B$ sachant $A$ | $P_{\text{R2}}(\text{R4}) = 0{,}70$ |
| Réserve pour imprévus | Σ des EMV résiduels, dans la ligne de base | 55 k€ sur une ligne de base de 1 280 k€ |
| Réserve de gestion | hors ligne de base, détenue par la direction | 65 k€ (≈ 5 %) |
| Éviter / réduire / transférer / accepter | les quatre réponses | radier / bâches / garantie / R6-R7-R8 |
| Risque résiduel | ce qui reste après réponse | franchise de 8 k€ après transfert |
| Déclencheur (trigger) | borne observable qui lance l'action | indice acier +10 % → commander ferme |
| Scénario combiné | risques corrélés qui tombent ensemble | R2 × R4 : impact 97 k€ au lieu de 72 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Estimation<br/>coûts de base,<br/>unités chiffrées"] --> C["Risques et incertitudes<br/>registre, EMV,<br/>réserves"]
    B["EVM — valeur acquise<br/>PV, EV, AC,<br/>EAC"] --> C
    C --> D["Portefeuille de projets<br/>consolider les réserves,<br/>arbitrer"]
    C --> E["PMBOK<br/>domaine « risques »"]
```

Le chapitre s'appuie sur les deux maillons précédents. L'[estimation](estimation.md) fournit les unités et les bases de chiffrage : un impact se chiffre en k€ avec les mêmes prix que le devis. Un impact en jours se convertit en k€ avec le coût du jour de retard, pénalités comprises.

L'[EVM — valeur acquise](evm.md) fournit le contrôle dans le temps. Une fois la réserve intégrée à la ligne de base, un risque déclenché et payé dessus ne crée pas de CV structurel. Si les indices CPI et SPI se dégradent *malgré* la réserve, l'exposition avait été sous-estimée.

Dans la suite du fil, le registre devient un objet de gouvernance. Le [Portefeuille de projets](portefeuille.md) consolide les expositions : deux projets portant chacun 100 k€ d'EMV ne bloquent pas 200 k€ de trésorerie si leurs risques sont indépendants.

Enfin, le [PMBOK et domaines de pratique](../fil-1-predictif/pmbok.md) rattache ce chapitre à son domaine de performance « incertitude » : le registre, les réserves et les réponses y sont des pratiques standard à adapter, pas à réciter.

# Exemple travaillé

Chantier d'extension d'un entrepôt logistique : 10 mois, estimation de base 1 200 k€ (gros œuvre, charpente métallique, couverture, quais, réseaux). Huit risques ont été identifiés en revue de lancement : fournisseur unique de charpente, autorisation d'exploitation, sol, météo, départ du chef de chantier, prix de l'acier, livraison du pont roulant, coordination des réseaux.

**Étape 1 — Identifier.** La revue de lancement réunit le chef de projet, la conduite de travaux, les achats et l'exploitation. Chaque menace est formulée en « si… alors… » et rattachée à sa cause (voir la grille de la règle 1).

**Étape 2 — Évaluer.** Chaque ligne reçoit $P$ et $I$ sur la grille 3 × 3, puis sa criticité $P \times I$. Le tableau de la règle 2 donne l'exposition brute : 119 k€ d'EMV cumulé, avec R1 (45 k€) largement au-dessus du lot.

**Étape 3 — Répondre.** Les quatre réponses de la règle 3 sont posées et chiffrées :

- éviter R3 (radier, 8 k€) ;
- réduire R4 et R5 (bâches 3 k€, doublure 2 k€) ;
- transférer R1 (prime 12 k€, franchise 8 k€, EMV résiduel $0{,}50 \times 8 = 4$ k€) ;
- accepter R2, R6, R7 et R8.

Le coût total des actions vaut $8 + 3 + 2 + 12 = 25$ k€. L'exposition résiduelle est la somme des EMV qui restent :

$$\text{EMV résiduel} = 4 + 18 + 6 + 6 + 9 + 4 + 6 = 53\ \text{ k€}$$

**Étape 4 — Dimensionner les réserves.** La réserve pour imprévus vaut 53 k€, arrondie à 55 k€, dans la ligne de base :

$$\text{ligne de base} = 1\,200 + 25 + 55 = 1\,280\ \text{ k€}$$

La direction place 65 k€ de réserve de gestion (environ 5 %) au-dessus de la ligne de base, comme dans la cascade de la règle 5 :

$$\text{budget autorisé} = 1\,280 + 65 = 1\,345\ \text{ k€}$$

**Étape 5 — Tester par la simulation.** La somme des EMV donne la moyenne. La simulation de Monte-Carlo donne la distribution, donc le besoin de trésorerie au P90 :

```python run
import random
random.seed(42)

# Registre brut : (nom, probabilité, impact k€)
BRUT = [("R1 fournisseur", 0.50, 90), ("R2 autorisation", 0.30, 60),
        ("R3 sol", 0.10, 150), ("R4 météo", 0.50, 20), ("R5 équipe", 0.30, 40),
        ("R6 acier", 0.30, 30), ("R7 livraison", 0.10, 40), ("R8 réseaux", 0.30, 20)]
# Après réponses : R1 réduit à la franchise, R3 supprimé, R4 impact 12, R5 probabilité 0,15
POST = [("R1 franchise", 0.50, 8), ("R2 autorisation", 0.30, 60), ("R4 météo", 0.50, 12),
        ("R5 équipe", 0.15, 40), ("R6 acier", 0.30, 30), ("R7 livraison", 0.10, 40),
        ("R8 réseaux", 0.30, 20)]
DRAWS = 50000
PLANNING_SHOCK = 25.0   # décompression du planning si R2 et R4 tombent ensemble (k€)


def percentile(totals, p):
    return totals[int(p / 100 * (len(totals) - 1))]


def simulate(risks, correlated=False):
    totals = []
    for _ in range(DRAWS):
        cost = {name: (impact if random.random() < p else 0.0) for name, p, impact in risks}
        if correlated:
            if cost.get("R1 fournisseur", 0) > 0 and random.random() < 0.4:
                cost["R6 acier"] = 50.0          # défaillance → marché tendu, acier +25 %
            if cost["R2 autorisation"] > 0 and cost["R4 météo"] > 0:
                cost["R2 autorisation"] += PLANNING_SHOCK
        totals.append(sum(cost.values()))
    totals.sort()
    return (sum(totals) / DRAWS, percentile(totals, 50),
            percentile(totals, 90), percentile(totals, 99))


for label, risks, corr in [("Registre brut          ", BRUT, False),
                           ("Registre brut corrélé   ", BRUT, True),
                           ("Après réponses          ", POST, False),
                           ("Après réponses, corrélé ", POST, True)]:
    mean, p50, p90, p99 = simulate(risks, corr)
    print(f"{label} EMV {mean:6.1f} | P50 {p50:6.1f} | P90 {p90:6.1f} | P99 {p99:6.1f}")
```

Avec 50 000 tirages, les valeurs ne bougent que de quelques k€ d'une graine à l'autre. On obtient :

| Registre | Moyenne (k€) | P50 | P90 | P99 |
|---|---|---|---|---|
| Brut | ≈ 119 | ≈ 110 | ≈ 210 | ≈ 330 |
| Brut, corrélé (R1 entraîne l'acier) | ≈ 131 | ≈ 130 | ≈ 245 | ≈ 350 |
| Après réponses | ≈ 53 | ≈ 50 | ≈ 108 | ≈ 150 |
| Après réponses, corrélé (R2 × R4) | ≈ 57 | ≈ 50 | ≈ 120 | ≈ 167 |

**Ce que cela représente.**

- **Données.** Les registres brut et résiduel, avec ou sans corrélation, tirés 50 000 fois.
- **Méthode.** On compare les P90 : $\text{P90}_{\text{brut}} \approx 210$ k€ contre $\text{P90}_{\text{après}} \approx 108$ k€.
- **Résultat.** La moyenne simulée après réponses retrouve l'EMV calculé à l'étape 3 : $\approx 53$ k€.
- **Interprétation.** Les 25 k€ d'actions divisent le P90 par deux : c'est le prix de la sérénité, rentable en espérance.

La corrélation épaissit la queue (P90 de 108 à 120) en changeant peu la moyenne (de 53 à 57), comme la règle 4 l'annonçait.

**Étape 6 — Suivre sur dix mois.** Le registre vit avec le chantier : des réponses contractées, un risque déclenché, un nouveau risque ouvert, un classement qui bouge.

![Frise des dix mois du chantier : R3 évité au mois 2, R1 transféré au mois 3, un nouveau risque (transporteurs) au mois 4, R4 météo déclenché au mois 5 (12 k€ sur la réserve), R2 clos au mois 6, R6 qui monte au mois 7, surcoût acier de 18 k€ au mois 9, réception au mois 10 avec 9 risques clos](img/risques-frise.svg)

Le pointage mensuel du registre donne la série suivante : nombre de risques ouverts, nombre de risques clos depuis le lancement, EMV des risques ouverts.

| Mois | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ouverts | 8 | 7 | 7 | 8 | 7 | 6 | 6 | 3 | 2 | 0 |
| Clos (cumul) | 0 | 1 | 1 | 1 | 2 | 3 | 3 | 6 | 7 | 9 |
| EMV ouverts (k€) | 119 | 94 | 53 | 62 | 56 | 38 | 44 | 30 | 24 | 0 |

On vérifie les étapes une à une :

- **Mois 2.** R3 est évité et clos, puis R4 et R5 sont réduits : $119 - 15 - 4 - 6 = 94$ k€.
- **Mois 3.** R1 est transféré ; il reste au registre pour sa franchise : $94 - 45 + 4 = 53$ k€.
- **Mois 4.** Un risque nouveau apparaît (tension sur les transporteurs, EMV 9 k€) : $53 + 9 = 62$ k€.
- **Mois 5 à 7.** R4 se déclenche puis est clos ($-6$), R2 est clos ($-18$), R6 est re-noté ($+6$) : $62 - 6 - 18 + 6 = 44$ k€.
- **Mois 8 à 10.** La charpente est montée (R1 clos), R5 et R7 sont clos, puis R8, puis R6 et les transporteurs : $44 - 4 - 6 - 4 = 30$, puis $24$, puis $0$.

Le registre doit donc s'ouvrir en cours de route, pas seulement au lancement.

En fin de chantier, la réserve pour imprévus a été consommée de 12 k€ (météo, mois 5) et de 18 k€ (surcoût acier, mois 9). On a dépensé $12 + 18 = 30$ k€ sur 55 : le reliquat de 25 k€ est restitué, car une réserve n'est pas un budget à dépenser.

![Graphe exact du suivi des risques sur 10 mois : barres bleues des risques ouverts (8 au mois 1, 0 au mois 10), ligne verte des risques clos cumulés (0 → 9) et ligne orange de l'EMV des risques ouverts (119 → 0 k€, avec les remontées des mois 4 et 7)](img/risques-suivi-10mois.svg)

**Sur le graphe.**

- **Ligne orange.** Elle part de 119 k€ et descend par paliers qui sont exactement les événements de la frise.
- **Remontées.** Deux accidents sur la descente : $+9$ k€ au mois 4 (transporteurs) et $+6$ k€ au mois 7 (R6).
- **Barres et ligne verte.** Elles racontent la même histoire par les effectifs : 8 risques ouverts au départ, 9 clos à la réception.
- **Interprétation.** Un registre vivant se lit à sa pente : il doit descendre, et chaque remontée doit avoir une cause écrite au registre.

# Pièges classiques

> **Piège classique** : chiffrer l'impact au coût direct seulement, en oubliant ce que le retard entraîne. R2, « autorisation retardée », chiffrée 60 k€ de surcoûts directs, paraît couverte par la réserve.
>
> Mais le scénario combiné de la règle 4 ajoute 25 k€ de décompression du planning : le sinistre réel vaut 97 k€.
>
> Moyen de détection : pour chaque impact, demander « que se passe-t-il *ensuite* ? » (pénalités, décompression, équipes en attente) et chiffrer la chaîne, pas seulement le premier maillon.

> **Piège n°2** : additionner les EMV de risques corrélés comme s'ils étaient indépendants, et croire la queue couverte. Après réponses, la somme des EMV (53 k€) donne une réserve de 55 k€.
>
> Mais au P90 corrélé, le besoin simulé monte à environ 120 k€ : la couverture totale ($55 + 65 = 120$ k€) tombe juste, sans marge.
>
> Moyen de détection : simuler, ne pas seulement sommer ; et lister les causes communes entre risques (marché, saison, même fournisseur, même équipe).

> **Piège n°3** : traiter la réserve comme un budget à dépenser. À mi-chantier, il reste 25 k€ de réserve, et une équipe en profite pour anticiper des achats hors périmètre.
>
> Contre-exemple chiffré : un aménagement de bureaux de 15 k€ consomme $15 / 55 \approx 27\,\%$ de la provision, pour un EMV évité nul. Le jour où le scénario combiné à 97 k€ tombe, il manque exactement ces 15 k€.
>
> Moyen de détection : toute dépense de réserve doit citer une ligne du registre, sinon elle remonte comme alerte de gouvernance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Noter et chiffrer un sous-registre

Le sous-projet « voirie et réseaux » du chantier a identifié quatre risques :

- (A) déviation provisoire non prévue, P = 0,30, impact 40 k€ ;
- (B) contre-ordre du gestionnaire de réseau, P = 0,20, impact 60 k€ ;
- (C) pluies sur la couche de forme, P = 0,50, impact 10 k€ ;
- (D) erreur de relevé des réseaux existants, P = 0,10, impact 80 k€.

1. Calculez la criticité de chaque risque.
2. Classez-les et dites lesquels exigent une réponse planifiée (criticité ≥ 10 k€).
3. Calculez l'EMV cumulé et proposez la réserve pour imprévus du sous-projet.

**Solution.**

$$A = 0{,}30 \times 40 = 12\ \text{ k€} \qquad B = 0{,}20 \times 60 = 12\ \text{ k€}$$

$$C = 0{,}50 \times 10 = 5\ \text{ k€} \qquad D = 0{,}10 \times 80 = 8\ \text{ k€}$$

Classement : A et B ex æquo (12 k€), puis D (8 k€), puis C (5 k€). A et B dépassent le seuil de 10 k€ : ils exigent une réponse planifiée. Par exemple, on réserve la déviation par contrat dès le lancement, et on ouvre tout de suite le dialogue avec le gestionnaire de réseau.

D et C se surveillent, avec un déclencheur chacun. L'EMV cumulé vaut :

$$\text{EMV cumulé} = 12 + 12 + 5 + 8 = 37\ \text{ k€}$$

Réserve proposée : 40 k€, arrondie au multiple de 5 au-dessus. Pour un sous-projet de l'ordre de 300 k€, cela représente $37 / 300 \approx 12\,\%$ : c'est élevé, mais cohérent, car la voirie concentre les aléas de réseau.

::: demonstration

**Données.** Quatre risques : $(P, I) = (0{,}30\,;\,40)$, $(0{,}20\,;\,60)$, $(0{,}50\,;\,10)$, $(0{,}10\,;\,80)$, en k€.

**On cherche.** La criticité de chaque risque et l'EMV cumulé.

**Raisonnement.** Démonstration directe : on applique la définition $\text{EMV} = P \times I$ à chaque ligne, puis on utilise la linéarité de l'espérance pour la somme.

Pour A, on multiplie la probabilité par l'impact :

$$\text{EMV}_A = 0{,}30 \times 40 = 12$$

On fait de même pour B :

$$\text{EMV}_B = 0{,}20 \times 60 = 12$$

Puis pour C :

$$\text{EMV}_C = 0{,}50 \times 10 = 5$$

Puis pour D :

$$\text{EMV}_D = 0{,}10 \times 80 = 8$$

L'espérance d'une somme est la somme des espérances, même si les risques ne sont pas indépendants :

$$\text{EMV}_{\text{total}} = 12 + 12 + 5 + 8 = 37$$

**Conclusion.** A et B valent 12 k€ (réponse planifiée), D vaut 8 k€ et C 5 k€ (surveillance) ; l'EMV cumulé vaut 37 k€, d'où une réserve de 40 k€.

:::

```python run
risks = {"A": (0.30, 40), "B": (0.20, 60), "C": (0.50, 10), "D": (0.10, 80)}
THRESHOLD = 10  # k€
emv = {name: p * impact for name, (p, impact) in risks.items()}
for name, value in sorted(emv.items(), key=lambda item: -item[1]):
    action = "réponse planifiée" if value >= THRESHOLD else "surveillance"
    print(f"{name} : EMV = {value:.0f} k€ -> {action}")
print(f"EMV cumulé = {sum(emv.values()):.0f} k€")
```

![Exercice 1 : barres de criticité triées — A 12 k€, B 12 k€, D 8 k€, C 5 k€ — avec le seuil de réponse planifiée à 10 k€ ; seules les barres A et B le dépassent](img/risques-ex1-graphe.svg)

**Sur le graphe.**

- **Barres orange.** A et B franchissent la ligne du seuil à 10 k€ : elles justifient des actions budgétées.
- **Poids.** À elles seules, elles portent $24 / 37 \approx 65\,\%$ de l'exposition du sous-projet.
- **Interprétation.** Les barres vertes (D et C) restent sous le seuil : on les accepte, avec un déclencheur, car une barre verte peut passer orange si $P$ ou $I$ bouge.

## Exercice 2 — Transférer, réduire ou accepter un risque de pénalités

Le pont roulant du chantier (risque R7 dans une version antérieure du registre) expose le projet à des pénalités de retard : P = 0,25, impact 200 k€. Trois options :

- (a) accepter ;
- (b) souscrire une assurance retard, prime 20 k€, franchise 40 k€ ;
- (c) imposer des pénalités au fournisseur et réserver un fournisseur de secours, pour un coût fixe de 25 k€, ce qui fait tomber P à 0,05.

1. Calculez l'EMV de l'option (a).
2. Calculez le coût espéré des options (b) et (c).
3. Quelle option retenez-vous ? Que reste-t-il comme risque résiduel ?

**Solution.**

$$\text{(a) accepter : } \text{EMV} = 0{,}25 \times 200 = 50\ \text{ k€}$$

$$\text{(b) transférer : } 20 + 0{,}25 \times 40 = 30\ \text{ k€}$$

$$\text{(c) réduire : } 25 + 0{,}05 \times 200 = 35\ \text{ k€}$$

On retient (b) : 30 k€, contre 35 k€ pour (c) et 50 k€ pour accepter. Le transfert économise 20 k€ d'espérance par rapport à l'acceptation. Surtout, il écrase le sinistre de 200 k€, qui aurait dépassé à lui seul la réserve de gestion du chantier (65 k€).

Le risque résiduel est la franchise : 40 k€ en cas de sinistre, soit un EMV de $0{,}25 \times 40 = 10$ k€. Une ligne « R7 résiduel » reste donc au registre, couverte par la réserve pour imprévus.

::: demonstration

**Données.** $P = 0{,}25$, $I = 200$ k€ ; (b) prime 20, franchise 40 ; (c) coût fixe 25, nouvelle probabilité $0{,}05$.

**On cherche.** Le coût espéré de chaque option.

**Raisonnement.** Démonstration directe : le coût d'une option est un coût certain plus l'espérance du coût aléatoire qui reste.

Pour (a), aucun coût certain ; il reste tout l'impact :

$$C_a = 0{,}25 \times 200 = 50$$

Pour (b), on paye la prime ; en cas de sinistre, il ne reste que la franchise :

$$C_b = 20 + 0{,}25 \times 40 = 20 + 10 = 30$$

Pour (c), on paye le coût fixe ; le sinistre reste entier, mais devient rare :

$$C_c = 25 + 0{,}05 \times 200 = 25 + 10 = 35$$

On compare les trois coûts espérés :

$$C_b = 30 < C_c = 35 < C_a = 50$$

**Conclusion.** L'option (b) est la moins chère en espérance (30 k€) et laisse un risque résiduel de 40 k€, d'EMV 10 k€.

:::

```python run
P, IMPACT = 0.25, 200
options = {
    "(a) accepter": P * IMPACT,
    "(b) transférer": 20 + P * 40,
    "(c) réduire": 25 + 0.05 * IMPACT,
}
for name, cost in sorted(options.items(), key=lambda item: item[1]):
    print(f"{name} : coût espéré = {cost:.0f} k€")
print(f"EMV résiduel de la franchise = {P * 40:.0f} k€")
```

![Exercice 2 : comparaison des trois options — accepter 50 k€, réduire 35 k€, transférer 30 k€ ; la barre verte du transfert est la moins chère en espérance et supprime le sinistre de 200 k€](img/risques-ex2-graphe.svg)

**Sur le graphe.**

- **Classement.** Le transfert (30 k€, en vert) gagne contre la réduction (35 k€) et l'acceptation (50 k€).
- **Attention.** Ces nombres sont des *espérances*, pas des coûts certains. L'option (a) coûte 0 k€ dans trois tirages sur quatre et 200 k€ sinon ; l'option (b) coûte 20 k€ à coup sûr.
- **Interprétation.** C'est l'écart entre une moyenne et une queue de distribution, vu à la règle 4. Le sinistre de 200 k€ dépasse la capacité des réserves : cela départage le transfert, même si la réduction n'était pas loin en espérance.

## Exercice 3 — Arbitrer les réserves face au scénario combiné (exercice pivot : décision)

Après réponses, le registre du chantier vaut 53 k€ d'EMV. La ligne de base est de 1 280 k€, dont 55 k€ de réserve pour imprévus, et la direction a placé 65 k€ de réserve de gestion.

La simulation donne, après réponses : P90 ≈ 108 k€ (risques supposés indépendants) et P90 ≈ 120 k€ avec la corrélation R2 × R4 ; le P99 approche 150 k€. Un membre du comité propose de ramener la réserve de gestion à 45 k€ pour financer un autre projet.

1. Quelle couverture totale offrent les deux réserves aujourd'hui ? Et si la gestion tombait à 45 k€ ?
2. La couverture actuelle tient-elle au P90 indépendant ? au P90 corrélé ? au P99 ?
3. Décidez : garder 65 k€ de gestion, les ramener à 45 k€, ou les monter ; et dites ce que les réserves ne couvriront jamais.

**Solution.**

1. Aujourd'hui, la couverture vaut $55 + 65 = 120$ k€. Avec une gestion à 45 k€, elle tomberait à $55 + 45 = 100$ k€.
2. Au P90 indépendant (≈ 108 k€), la couverture actuelle tient avec 12 k€ de marge ; la version à 100 k€ ne tient pas (découvert de 8 k€). Au P90 corrélé (≈ 120 k€), la couverture actuelle tombe *juste*, sans marge. Au P99 (≈ 150 k€), aucune des deux ne tient.
3. Décision : **garder les 65 k€ de gestion**, sans chercher à couvrir le P99 par de l'argent dormant.

Monter la gestion à 85 k€ pour viser le P99 immobiliserait 20 k€ de plus en permanence, pour un événement rare. Une décision de périmètre réduit mieux le sinistre lui-même : phaser la mise en service, reporter les quais secondaires.

Le scénario combiné R2 × R4 est écrit au registre avec son déclencheur. Si l'autorisation n'est pas instruite au 15 du mois 4, le phasage est activé, et le sinistre de 97 k€ est évité à la source.

La règle de gouvernance qui en sort : les réserves couvrent le P90 des risques *identifiés*. Au-delà, on décide (réduire le périmètre, phaser, renégocier), on ne provisionne pas.

::: demonstration

**Données.** Réserve pour imprévus $R_i = 55$ k€, réserve de gestion $R_g = 65$ k€ (ou 45), besoins simulés 108, 120 et 150 k€.

**On cherche.** La marge $M = R_i + R_g - B$ pour chaque besoin $B$.

**Raisonnement.** Démonstration directe : une configuration tient si et seulement si sa marge est positive ou nulle.

On calcule d'abord les deux couvertures :

$$R_i + R_g = 55 + 65 = 120 \qquad R_i + 45 = 100$$

Au P90 indépendant, on retranche le besoin de chaque couverture :

$$120 - 108 = 12 \geq 0 \qquad 100 - 108 = -8 < 0$$

Au P90 corrélé, la marge de la configuration actuelle s'annule :

$$120 - 120 = 0$$

Au P99, la marge est négative :

$$120 - 150 = -30 < 0$$

**Conclusion.** La couverture de 120 k€ tient au P90, de justesse si les risques sont corrélés ; celle de 100 k€ ne tient pas ; aucune ne tient au P99, qui relève d'une décision de périmètre.

:::

```python run
CONTINGENCY = 55
needs = {"P90 indépendant": 108, "P90 corrélé": 120, "P99": 150}
for management in (65, 45):
    cover = CONTINGENCY + management
    for label, need in needs.items():
        margin = cover - need
        verdict = "tient" if margin >= 0 else "découvert"
        print(f"gestion {management} k€ | couverture {cover} k€ | {label} : marge {margin:+d} k€ ({verdict})")
```

![Exercice 3 : le besoin de trésorerie simulé (P90 indépendant 108 k€, P90 corrélé 120 k€, P99 150 k€) face aux couvertures — réserve pour imprévus 55 k€ seule, puis 120 k€ avec la gestion ; la zone rouge marque le découvert au P99](img/risques-ex3-decision.svg)

**Sur le graphe.**

- **Barres bleues.** Elles mesurent les couvertures : 55 k€ pour la réserve pour imprévus seule, 120 k€ avec la gestion.
- **Repères verticaux.** Le P90 indépendant (108) tombe sous la couverture, avec 12 k€ de marge ; le P90 corrélé (120) arrive exactement au bord.
- **Zone rouge.** Le P99 (150) dépasse de 30 k€ : aucun montage de réserves raisonnable ne le couvre.
- **Interprétation.** La phrase à dire au comité : « les réserves couvrent l'aléa identifié au P90 ; le scénario extrême se traite par le périmètre et par les déclencheurs, pas par de la trésorerie immobilisée ».

# Ce qu'il faut retenir

- Un risque est identifié et chiffré avant d'arriver ; un problème est un risque arrivé ; une incertitude est ce qu'on n'a pas vu.

  - $\boldsymbol{\text{criticité} = P \times I}$

- L'espérance monétaire chiffre chaque menace et sommée, elle dimensionne la réserve pour imprévus.

  - $\boldsymbol{\text{EMV} = P \times I}$

  - $\boldsymbol{\text{réserve pour imprévus} = \sum \text{EMV des risques résiduels}}$

- Chaque risque majeur reçoit l'une des quatre réponses, payée au prix juste : éviter, réduire, transférer, accepter.

  - $\boldsymbol{\text{coût de la réponse} \lt \text{EMV évité}}$

- Deux risques qui partagent une cause se déclenchent ensemble : l'espérance bouge peu, la queue s'épaissit.

  - $\boldsymbol{P(\text{A} \cap \text{B}) = P(\text{A}) \times P(\text{B} \mid \text{A})}$

- Deux réserves, deux décideurs : l'imprévu dans la ligne de base, la gestion au-dessus, à la direction.

  - $\boldsymbol{\text{ligne de base} = \text{coût direct} + \text{réserve pour imprévus}}$

  - $\boldsymbol{\text{budget autorisé} = \text{ligne de base} + \text{réserve de gestion}}$

- La simulation donne ce que la somme ne dit pas : le besoin de trésorerie au P90.

  - $\boldsymbol{P_{90} = \text{besoin couvert par l'ensemble des réserves}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer risque, problème, incertitude | les trois définitions + qui décide | Ce que la méthode représente |
| Tenir un registre utile | menace, cause, P, I, criticité, réponse, trigger, propriétaire | Règle 1 |
| Comparer les risques | grille 3 × 3, criticité = P × I | Règle 1 |
| Dimensionner la réserve pour imprévus | EMV = P × I, somme sur le registre résiduel | Règles 2 et 5 |
| Traiter un risque majeur | éviter / réduire / transférer / accepter, coût vs EMV évité | Règle 3 |
| Repérer les risques corrélés | cause commune, probabilité conditionnelle, scénario combiné | Règle 4 |
| Séparer les poches d'argent | ligne de base = direct + imprévus ; + gestion = budget autorisé | Règle 5 |
| Garder le registre vivant | revue mensuelle, classement, déclencheurs | Règle 6 |
| Tester la capacité de trésorerie | simulation Monte Carlo, P90 du besoin | Exemple travaillé |

# Ressources et liens

- [Gestion des risques de projet : registre et grille probabilité-impact](https://www.youtube.com/results?search_query=gestion+des+risques+projet+registre+grille+probabilit%C3%A9+impact)
- [Expected Monetary Value (EMV) et réserve pour imprévus — PMP](https://www.youtube.com/results?search_query=expected+monetary+value+EMV+PMP+contingency+reserve)
- [Réserve pour imprévus vs réserve de gestion (PMBOK)](https://www.youtube.com/results?search_query=contingency+reserve+vs+management+reserve+PMBOK)
- [Simulation Monte Carlo des risques de projet](https://www.youtube.com/results?search_query=monte+carlo+simulation+risk+management+project)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
