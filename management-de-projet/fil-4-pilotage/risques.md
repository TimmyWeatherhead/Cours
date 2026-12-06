---
titre: Risques et incertitudes : payer l'imprévu avant qu'il n'arrive
niveau: intermediaire
tags: [transversal, risques, incertitude]
ordre: 3
resume: Le registre des risques chiffre chaque menace identifiée (probabilité × impact), l'espérance monétaire (EMV) dimensionne la réserve pour imprévus et les quatre réponses (éviter, réduire, transférer, accepter) font baisser l'exposition. Le cours distingue aussi les deux réserves du PMBOK et le suivi mensuel du registre.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMBOK (PMI), domaine « incertitude »** · **Vient de** : [Estimation](estimation.md), [EVM — valeur acquise](evm.md) · **Sert à** : [Portefeuille de projets](portefeuille.md), [PMBOK et domaines de pratique](../fil-1-predictif/pmbok.md)

# Ce que la méthode représente

## Le problème : un budget qui ne prévoit que le soleil

L'[estimation](estimation.md) chiffre ce qu'on voit : les lots, les quantités, les prix du marché. Mais un chantier de dix mois traverse aussi ce qu'on ne voit pas encore : un fournisseur qui lâche, un sol plus mou que prévu, une autorisation qui traîne. Un budget « au plus juste » sans réserve casse au premier aléa ; à l'inverse, une réserve « au doigt » (5 % partout, quel que soit le projet) immobilise de la trésorerie sans prouver qu'elle couvre les menaces réelles. La gestion des risques remplace ces deux extrêmes par un chiffrage : chaque menace identifiée reçoit une probabilité et un impact, et la somme de ces chiffrages dimensionne la réserve — exactement dans l'esprit du fil rouge 4 : décider avec des chiffres, pas avec des impressions.

::: facile
Le budget compte ce qu'on voit.
Pendant le projet, des imprévus arrivent.
Il faut donc prévoir les **risques**.
:::

## Risque, problème, incertitude : trois mots, trois décisions

Un **risque** est un événement incertain, identifié et chiffré, qui n'est pas encore arrivé : tant qu'il n'est pas là, on a le choix — l'éviter, le réduire, le transférer, l'accepter. Un **problème** (le PMBOK dit « issue ») est un risque déclenché : l'événement a eu lieu, le choix sur sa survenue est perdu, il reste à payer et à réagir — c'est le rôle de la réserve pour imprévus. Une **incertitude** est ce qu'on n'a pas identifié ou pas su quantifier : aucune réponse planifiée ne peut la viser, parce qu'on ne sait pas d'elle ni la probabilité ni l'impact ; seule une réserve détenue plus haut, la réserve de gestion, peut l'amortir. Cette distinction n'est pas de la sémantique : elle décide *qui* décide et *quelle* poche d'argent paye.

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

> **À retenir** : un risque est un événement incertain identifié et chiffré *avant* qu'il n'arrive ; un problème est un risque arrivé qu'on paye ; une incertitude est ce qu'on n'a pas vu — et que seule une réserve de gestion, placée au-dessus de la ligne de base, peut amortir.

::: facile
Un **risque** peut arriver plus tard.
On peut encore agir avant.
Un **problème** est déjà arrivé.
Une **incertitude** est une valeur mal connue.
:::

# Les règles et les indicateurs

## Règle 1 — Le registre des risques : un tableau vivant, noté probabilité × impact

Cette règle prévient l'échec le plus banal : la « liste des risques » rédigée au lancement, rangée dans un classeur et jamais rouverte. Un registre utile est une pièce de pilotage, revue à chaque comité, avec pour chaque ligne : la menace formulée (« le fournisseur unique de charpente fait faillite »), sa cause, une probabilité, un impact, une criticité, la réponse choisie, son propriétaire et son déclencheur. La probabilité et l'impact se notent sur une grille à trois niveaux, pour forcer des choix comparables d'une ligne à l'autre :

$$\text{criticité} = P \times I$$

![Grille probabilité × impact 3 × 3 : les 8 risques du chantier sont positionnés ; R1 fournisseur unique en rouge (criticité 45 k€), R2 autorisation, R3 sol, R4 météo et R5 équipe en orange (10 à 18 k€), R6 acier, R7 livraison et R8 réseaux en vert (moins de 10 k€)](img/risques-grille.svg)

Ce que cela représente : la grille est une carte de chasse. En abscisse l'impact (mineur : moins de 25 k€ ou 5 jours ; moyen : 25 à 75 k€ ; majeur : plus de 75 k€), en ordonnée la probabilité (faible : 10 %, moyenne : 30 %, forte : 50 %). Le fond des cellules dégrade du vert au rouge quand la criticité monte, et la position d'un point dit la réponse attendue : en haut à droite, on répond obligatoirement ; en bas à gauche, on peut accepter. Sur les 8 risques du chantier d'exemple, R1 (fournisseur unique : 0,50 × 90 = 45 k€) est le seul en zone rouge ; R6, R7 et R8 (criticité sous 10 k€) se tolèrent en l'état — jusqu'à ce qu'ils bougent, ce que la règle 6 surveille.

## Règle 2 — L'EMV : chiffrer la réserve risque par risque, pas au doigt

Cette règle prévient la réserve « plaquée » (un pourcentage unique) et la réserve symbolique qui saute au premier arbitrage. L'espérance monétaire d'un risque (expected monetary value, EMV) vaut sa probabilité multipliée par son impact :

$$\text{EMV} = P \times I$$

On la calcule pour chaque ligne du registre, puis on somme. Voici le registre complet des 8 risques du chantier, photo brute au lancement :

| # | Menace | P | Impact (k€) | Criticité = EMV (k€) |
|---|---|---|---|---|
| R1 | Fournisseur unique de charpente défaillant | 0,50 | 90 | 45 |
| R2 | Autorisation d'exploitation retardée de 2 mois | 0,30 | 60 | 18 |
| R3 | Sol porteur insuffisant découvert en excavation | 0,10 | 150 | 15 |
| R4 | Météo défavorable sur les coulages de béton | 0,50 | 20 | 10 |
| R5 | Résorption de l'équipe (départ du chef de chantier) | 0,30 | 40 | 12 |
| R6 | Hausse du prix de l'acier (+15 %) | 0,30 | 30 | 9 |
| R7 | Retard de livraison du pont roulant | 0,10 | 40 | 4 |
| R8 | Coordination des réseaux (électricité, informatique) ratée | 0,30 | 20 | 6 |

On vérifie une ligne au hasard : EMV de R1 = 0,50 × 90 = 45 k€. Puis la somme :

$$\text{EMV cumulé} = 45 + 18 + 15 + 10 + 12 + 9 + 4 + 6 = 119\ \text{ k€}$$

Ce nombre se lit : *en moyenne*, ces 8 menaces coûteront 119 k€ au projet si rien ne change. Ce n'est pas le scénario du pire (la somme des impacts vaut 450 k€), ni le scénario du meilleur (0 k€) : c'est la moyenne pondérée de tous les tirages possibles. C'est sur ce registre **brut** qu'on choisit les réponses (règle 3) ; la réserve pour imprévus sera dimensionnée ensuite sur ce qui **reste** après réponses (règle 5).

![Espérance monétaire des 8 risques : barres de 45, 18, 15, 10, 12, 9, 4 et 6 k€, colorées par zone de criticité, dont la somme vaut 119 k€](img/risques-emv.svg)

Ce que cela représente : chaque barre est la « facture moyenne » d'une menace — R1 pèse à lui seul 45 k€, soit plus du tiers de l'exposition totale. La somme des barres (119 k€) est l'exposition brute du chantier : c'est elle qu'on attaque avec les réponses, et elle rend compte de chaque euro de réserve demandé.

## Règle 3 — Quatre réponses, chacune payée au prix juste

Cette règle prévient les réponses réflexes (« assurons tout ! ») aussi bien que l'absence de réponse (accepter par oubli). Chaque risque majeur reçoit l'une des quatre réponses, et la réponse se justifie par un calcul : son coût doit rester inférieur à ce qu'elle fait économiser en espérance.

- **Éviter** supprime la cause. R3 (sol porteur) : une étude géotechnique anticipée fait retenir un radier dès la conception, pour 8 k€ d'études et de béton supplémentaires — le risque de 150 k€ disparaît. On paye 8 k€ certains pour effacer un EMV de 15 k€ : gagnant en espérance, et surtout on supprime un sinistre qui aurait été ingérable.
- **Réduire** fait baisser $P$, $I$ ou les deux. R4 (météo) : bâches et créneaux de coulage réservés à l'avance, pour 3 k€ — l'impact passe de 20 à 12 k€, l'EMV de 10 à 6 k€. R5 (équipe) : une doublure formée au poste clé, pour 2 k€ — la probabilité passe de 0,30 à 0,15, l'EMV de 12 à 6 k€.
- **Transférer** fait porter le sinistre par un tiers, contre un prix connu. R1 (fournisseur unique) : une garantie de substitution coûte une prime de 12 k€, franchise 8 k€. L'arbre de décision ci-dessous compare les deux options.
- **Accepter** garde le risque, couvert par la réserve. R2, R6, R7 et R8 restent au registre : aucune réponse n'est moins chère que leur EMV, et leur criticité est sous la zone rouge.

![Arbre de décision du risque R1 : souscrire la garantie (prime 12 k€, franchise 8 k€) donne un coût espéré de 16 k€ contre 45 k€ en restant seul — la branche verte est retenue](img/risques-arbre.svg)

Ce que cela représente : le carré est la décision, les cercles sont le hasard, et chaque feuille porte son coût complet (prime incluse). Sans garantie : $0{,}50 \times 90 + 0{,}50 \times 0 = 45$ k€. Avec garantie : $0{,}50 \times (12 + 8) + 0{,}50 \times 12 = 16$ k€. On choisit 16 contre 45 : le transfert économise 29 k€ d'espérance *et* remplace un sinistre de 90 k€, ingérable pour la trésorerie, par un coût connu de 12 k€. Un transfert ne supprime pas le risque : il le déplace et le rend facturable.

## Règle 4 — Penser second ordre : les risques qui se déclenchent ensemble

Cette règle prévient le calcul naïf qui additionne des EMV en supposant tous les risques indépendants. Or deux risques partagent souvent une cause : ils se déclenchent ensemble, et leurs impacts ne s'additionnent pas — ils se potentialisent. Exemple du chantier : si l'autorisation (R2) glisse de deux mois, les coulages de béton tombent en hiver, ce qui rend la météo (R4) bien plus probable et le planning plus rigide. Avec corrélation :

$$P(\text{R4} \mid \text{R2}) = 0{,}70 \qquad P(\text{R2} \cap \text{R4}) = P(\text{R2}) \times P(\text{R4} \mid \text{R2}) = 0{,}30 \times 0{,}70 = 0{,}21$$

contre 0,15 en supposant l'indépendance. Et l'impact combiné n'est pas $60 + 12 = 72$ k€ mais $60 + 12 + 25 = 97$ k€, les 25 k€ de décompression du planning s'ajoutant dès que les deux tombent ensemble.

![Scénario combiné R2 × R4 : la cause commune (autorisation repoussée → coulages en hiver) porte la probabilité conjointe de 0,15 à 0,21 et l'impact combiné de 72 à 97 k€ ; l'espérance bouge peu, la queue de distribution s'épaissit](img/risques-correlation.svg)

Ce que cela représente : l'espérance du scénario combiné, $0{,}21 \times 97 \approx 20$ k€, reste du même ordre que la somme naïve des EMV séparés (18 + 6 = 24 k€) : *la moyenne se conserve à peu près*. Ce qui change, c'est la queue : au lieu de deux sinistres séparés de 72 k€ au total, on subit un sinistre unique de 97 k€ — et la simulation (exemple travaillé, étape 5) montrera le P90 monter de 108 à environ 120 k€. La leçon : la somme des EMV dimensionne la moyenne de la réserve ; ce sont les corrélations qui décident de la taille de la queue, donc de la capacité de trésorerie réellement nécessaire.

## Règle 5 — Deux réserves, deux lignes de base (PMBOK)

Cette règle prévient la confusion qui fait prêter à la direction de l'argent du projet — ou l'inverse. Le PMBOK distingue deux poches :

$$\text{ligne de base} = \text{coût direct} + \text{réserve pour imprévus}$$

$$\text{budget autorisé} = \text{ligne de base} + \text{réserve de gestion}$$

La **réserve pour imprévus** couvre les risques *identifiés* du registre, après réponses ; elle est *dans* la ligne de base, et le chef de projet la dépense sans autorisation supplémentaire. La **réserve de gestion** couvre les incertitudes non identifiées et les changements ; elle est *hors* ligne de base, détenue par la direction, et y toucher est une décision de gouvernance.

![Cascade des réserves : coût direct 1 225 k€ + réserve pour imprévus 55 k€ = ligne de base 1 280 k€, puis + réserve de gestion 65 k€ = budget autorisé 1 345 k€ ; les réserves sont visibles, chiffrées et séparées](img/risques-cascade.svg)

Ce que cela représente : sur le chantier, les réponses coûtent 25 k€ (radier 8 + prime 12 + bâches 3 + doublure 2), qui rejoignent le coût direct : 1 200 + 25 = 1 225 k€. Le registre résiduel (R1 franchise, R2, R4 réduit, R5 réduit, R6, R7, R8) vaut 4 + 18 + 6 + 6 + 9 + 4 + 6 = 53 k€ d'EMV, arrondi à 55 k€ de réserve pour imprévus : la ligne de base vaut 1 225 + 55 = 1 280 k€. Au-dessus, la direction place une réserve de gestion de 5 % ≈ 65 k€ : budget autorisé 1 345 k€. Conséquence directe sur l'[EVM](evm.md) : quand la météo déclenche R4 et coûte 12 k€ payés sur la réserve, le projet reste *dans sa ligne de base* — pas de CV structurel, pas d'avenant. Si l'argent de la gestion est touché, c'est que l'imprévu dépassait le chiffrage : le signal remonte alors à ceux qui décident du budget.

## Règle 6 — Suivre le registre : revue mensuelle, classement, déclencheurs

Cette règle prévient le registre-musée : un risque noté au lancement ne vaut plus rien six mois plus tard si sa probabilité a changé. La revue mensuelle du registre re-note $P$ et $I$ de chaque ligne, ferme les risques arrivés à échéance ou traités, ouvre les nouveaux, et regarde le classement : un risque qui monte (comme R6, prix de l'acier, passé en cours de chantier de 0,30 à 0,50, criticité 9 → 15 k€) doit être retraité avant d'atteindre la zone rouge. Chaque risque accepté ou surveillé porte un **déclencheur** (trigger) : une borne observable, datée, qui transforme le risque en action sans nouvelle réunion.

![Revue du mois 7 : R6 monte au classement (P 0,30 → 0,50, criticité 9 → 15 k€) et porte son déclencheur « indice acier +10 % → commander ferme » ; R2 et R4 restent surveillés avec leurs propres bornes](img/risques-trigger.svg)

Ce que cela représente : un déclencheur est un capteur placé sur la cause du risque, pas sur ses conséquences. « Si l'indice acier dépasse +10 %, commander ferme le lot charpente » se vérifie en cinq minutes chaque mois ; attendre le sinistre pour décider coûterait l'écart entier entre le prix bloqué et le prix du marché. La revue mensuelle est aussi le moment où l'on recalcule l'EMV cumulé : c'est lui qui dit si la réserve pour imprévus reste à la bonne taille.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain (extension d'entrepôt) |
|---|---|---|
| Risque | événement incertain identifié, pas encore arrivé | fournisseur unique défaillant |
| Problème (« issue ») | risque déclenché, à payer et à réagir | météo : 12 k€ payés sur la réserve |
| Incertitude | ce qu'on n'a pas identifié ni quantifié | découverte en cours de chantier |
| Registre des risques | tableau vivant : menace, P, I, réponse, trigger, propriétaire | 8 lignes au lancement, 9 en cours |
| $P \times I$ | criticité, en k€ ou en jours | R1 : 0,50 × 90 = 45 k€ |
| EMV | espérance monétaire d'un risque | R2 : 0,30 × 60 = 18 k€ |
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
    C --> E["PMBOK<br/>domaine « incertitude »"]
```

Le chapitre s'appuie sur les deux maillons précédents. L'[estimation](estimation.md) fournit les unités et les bases de chiffrage : un impact se chiffre en k€ avec les mêmes prix que le devis, et un impact en jours se convertit en k€ avec le coût du jour de retard (pénalités comprises). L'[EVM — valeur acquise](evm.md) fournit le contrôle dans le temps : une fois la réserve intégrée à la ligne de base, un risque déclenché et payé dessus ne crée pas de CV structurel — et si les indices CPI/SPI se dégradent *malgré* la réserve, c'est le signal que l'exposition avait été sous-estimée.

Dans la suite du fil, le registre devient un objet de gouvernance. Le [Portefeuille de projets](portefeuille.md) consolide les expositions : deux projets portant chacun 100 k€ d'EMV ne valent pas 200 k€ de trésorerie bloquée si leurs risques sont indépendants, et l'arbitrage de portefeuille compare des projets dont les réserves sont justifiées, pas déclarées. Enfin, le [PMBOK et domaines de pratique](../fil-1-predictif/pmbok.md) rattache tout ce chapitre à son domaine de performance « incertitude » : le registre, les réserves et les réponses y sont des pratiques standard à adapter, pas à réciter.

# Exemple travaillé

Chantier d'extension d'un entrepôt logistique : 10 mois, estimation de base 1 200 k€ (gros œuvre, charpente métallique, couverture, quais, réseaux). Huit risques ont été identifiés en revue de lancement — fournisseur unique de charpente, autorisation administrative d'exploitation, sol, météo, résorption de l'équipe, prix de l'acier, livraison du pont roulant, coordination des réseaux.

**Étape 1 — Identifier.** La revue de lancement réunit chef de projet, conduite de travaux, achats et exploitation. Chaque menace est formulée en « si… alors… » et rattachée à sa cause (voir la grille du dessin 1).

**Étape 2 — Évaluer.** Chaque ligne reçoit $P$ et $I$ sur la grille 3 × 3, et sa criticité $P \times I$ : le tableau de la règle 2 donne l'exposition brute, 119 k€ d'EMV cumulé, avec R1 (45 k€) largement au-dessus du lot.

**Étape 3 — Répondre.** Les quatre réponses de la règle 3 sont posées et chiffrées : éviter R3 (radier, 8 k€), réduire R4 et R5 (bâches 3 k€, doublure 2 k€), transférer R1 (garantie : prime 12 k€, franchise 8 k€, EMV résiduel 4 k€), accepter R2, R6, R7, R8. Coût total des actions : $8 + 3 + 2 + 12 = 25$ k€. Exposition résiduelle :

$$\text{EMV résiduel} = 4 + 18 + 6 + 6 + 9 + 4 + 6 = 53\ \text{ k€}$$

**Étape 4 — Dimensionner les réserves.** Réserve pour imprévus = 53 k€, arrondi à 55 k€, dans la ligne de base :

$$\text{ligne de base} = 1\,200 + 25 + 55 = 1\,280\ \text{ k€}$$

$$\text{budget autorisé} = 1\,280 + 65 = 1\,345\ \text{ k€}$$

La direction place 65 k€ de réserve de gestion (≈ 5 %) au-dessus de la ligne de base — la cascade du dessin 5.

**Étape 5 — Tester par la simulation.** La somme des EMV donne la moyenne ; la simulation Monte Carlo donne la distribution, donc le besoin de trésorerie au P90 :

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

def percentile(t, p):
    return t[int(p / 100 * (len(t) - 1))]

def simule(risques, correlation=False, n=50000):
    totaux = []
    for _ in range(n):
        imp = {nom: (i if random.random() < p else 0.0) for nom, p, i in risques}
        if correlation:
            if imp.get("R1 fournisseur", 0) > 0 and random.random() < 0.4:
                imp["R6 acier"] = 50.0          # défaillance → marché tendu, acier +25 %
            if imp["R2 autorisation"] > 0 and imp["R4 météo"] > 0:
                imp["R2 autorisation"] += 25.0  # autorisation repoussée → coulages en hiver
            # Simplification : R4 garde P = 0,5 ; avec P(R4 | R2) = 0,70 (règle 4), le P90 monterait vers 127
        totaux.append(sum(imp.values()))
    totaux.sort()
    return (sum(totaux) / n, percentile(totaux, 50),
            percentile(totaux, 90), percentile(totaux, 99))

for nom, risques, corr in [("Registre brut          ", BRUT, False),
                           ("Registre brut corrélé   ", BRUT, True),
                           ("Après réponses          ", POST, False),
                           ("Après réponses, corrélé ", POST, True)]:
    m, p50, p90, p99 = simule(risques, corr)
    print(f"{nom} EMV {m:6.1f} | P50 {p50:6.1f} | P90 {p90:6.1f} | P99 {p99:6.1f}")
```

Avec 50 000 tirages, les valeurs ne bougent que de quelques k€ d'une graine à l'autre ; l'ordre de grandeur est stable : registre brut — moyenne ≈ 119 k€, P50 ≈ 110, P90 ≈ 210, P99 ≈ 330 ; registre brut corrélé (R1 qui lâche entraîne l'acier) — P90 ≈ 245 ; après réponses — moyenne ≈ 53 k€ (l'EMV calculé à l'étape 3 ✓), P90 ≈ 108, P99 ≈ 150 ; après réponses avec corrélation R2 × R4 — P90 ≈ 120. Deux lectures : les 25 k€ d'actions font baisser le P90 de moitié (210 → 108) — c'est le prix de la sérénité, rentable en espérance ; et la corrélation épaissit la queue (108 → 120) sans changer la moyenne — c'est exactement ce que la règle 4 annonçait.

**Étape 6 — Suivre sur dix mois.** Le registre vit avec le chantier : réponses contractées, un risque déclenché, un nouveau risque ouvert, un classement qui bouge.

![Frise des dix mois du chantier : R3 évité au mois 2, R1 transféré au mois 3, un nouveau risque (transporteurs) au mois 4, R4 météo déclenché au mois 5 (12 k€ sur la réserve), R2 clos au mois 6, R6 qui monte au mois 7, surcoût acier de 18 k€ au mois 9, réception au mois 10 avec 9 risques clos](img/risques-frise.svg)

Le pointage mensuel du registre donne la série exacte suivante (nombre de risques ouverts, nombre de risques clos depuis le lancement, EMV des risques ouverts) :

| Mois | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ouverts | 8 | 7 | 6 | 7 | 6 | 5 | 5 | 3 | 2 | 0 |
| Clos (cumul) | 0 | 1 | 2 | 2 | 3 | 4 | 4 | 6 | 7 | 9 |
| EMV ouverts (k€) | 119 | 94 | 49 | 58 | 52 | 34 | 40 | 30 | 24 | 0 |

On vérifie deux étapes : au mois 2, R3 est évité et clos, l'EMV tombe de 119 à 104, puis les réductions de R4 (−4) et R5 (−6) le portent à 94 k€ ✓ ; au mois 7, la revue re-note R6 (P 0,30 → 0,50), l'EMV remonte de 34 à 40 k€ ✓. Au mois 4, un risque nouveau apparaît (tension sur les transporteurs, EMV 9 k€) : le registre doit s'ouvrir en cours de route, pas seulement au lancement. En fin de chantier, la réserve pour imprévus a été consommée de 12 k€ (météo, mois 5) et de 18 k€ (surcoût acier, mois 9) : 30 k€ sur 55, le reliquat de 25 k€ est restitué — une réserve n'est pas un budget à dépenser.

![Graphe exact du suivi des risques sur 10 mois : barres bleues des risques ouverts (8 au mois 1, 0 au mois 10), ligne verte des risques clos cumulés (0 → 9) et ligne orange de l'EMV des risques ouverts (119 → 0 k€, avec les remontées des mois 4 et 7)](img/risques-suivi-10mois.svg)

**Sur le graphe.** La ligne orange part de 119 k€ et descend par paliers qui sont exactement les événements de la frise : −15 (R3 évité) et −10 (réductions R4 et R5) au mois 2, −45 (R1 transféré) au mois 3, +9 (nouveau risque transporteurs) au mois 4, −6 (R4 déclenché puis clos) au mois 5, −18 (R2 clos) au mois 6, +6 (R6 remonte) au mois 7 — deux remontées, visibles comme des accidents sur une descente —, puis la pente finale jusqu'à 0. Les barres bleues et la ligne verte racontent la même histoire par les effectifs : 8 ouverts au départ, 9 clos à la réception.

# Pièges classiques

> **Piège classique** : chiffrer l'impact au coût direct seulement, en oubliant ce que le retard entraîne. R2 « autorisation retardée » chiffrée 60 k€ de surcoûts directs paraît couverte par la réserve ; mais le scénario combiné de la règle 4 ajoute 25 k€ de décompression du planning, et le sinistre réel vaut 97 k€. Moyen de détection : pour chaque impact, demander « que se passe-t-il *ensuite* ? » — pénalités, décompression, équipes en attente — et chiffrer la chaîne, pas seulement le premier maillon.

> **Piège n°2** : additionner les EMV de risques corrélés comme s'ils étaient indépendants, et croire la queue couverte. Sur le registre après réponses, la somme des EMV (53 k€) donne une réserve de 55 k€ ; mais au P90 corrélé, le besoin simulé monte à ≈ 120 k€ — la couverture totale (55 + 65 = 120 k€) tombe juste, sans marge. Moyen de détection : simuler, ne pas seulement sommer ; et lister explicitement les causes communes entre risques (marché, saison, même fournisseur, même équipe).

> **Piège n°3** : traiter la réserve comme un budget à dépenser. À mi-chantier, 25 k€ de réserve subsistent ; une équipe qui « profite » des marges quelconques pour anticiper des achats hors périmètre transforme une provision en coût certain. Contre-exemple chiffré : anticiper un aménagement de bureaux pour 15 k€ « puisqu'il reste de la réserve » consomme 27 % de la provision pour un EMV évité de zéro — et le jour où deux risques tombent ensemble (scénario à 97 k€), il manque exactement ces 15 k€. Moyen de détection : toute dépense de réserve doit référencer une ligne du registre, sinon elle remonte comme alerte de gouvernance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Noter et chiffrer un sous-registre

Le sous-projet « voirie et réseaux » du chantier a identifié quatre risques : (A) déviation provisoire non prévue, P = 0,30, impact 40 k€ ; (B) contre-ordre du gestionnaire de réseau, P = 0,20, impact 60 k€ ; (C) pluies sur la couche de forme, P = 0,50, impact 10 k€ ; (D) erreur de relevé des réseaux existants, P = 0,10, impact 80 k€.

1. Calculez la criticité de chaque risque.
2. Classez-les et dites lesquels exigent une réponse planifiée (criticité ≥ 10 k€).
3. Calculez l'EMV cumulé et proposez la réserve pour imprévus du sous-projet.

**Solution.**

$$A = 0{,}30 \times 40 = 12\ \text{ k€} \qquad B = 0{,}20 \times 60 = 12\ \text{ k€} \qquad C = 0{,}50 \times 10 = 5\ \text{ k€} \qquad D = 0{,}10 \times 80 = 8\ \text{ k€}$$

Classement : A et B ex æquo (12 k€), puis D (8 k€), puis C (5 k€). A et B dépassent le seuil de 10 k€ : ils exigent une réponse planifiée (par exemple pré-contrater la déviation, et engager le dialogue réglementaire avec le gestionnaire de réseau dès le lancement). D et C se surveillent avec un déclencheur chacun. L'EMV cumulé :

$$\text{EMV cumulé} = 12 + 12 + 5 + 8 = 37\ \text{ k€}$$

Réserve proposée : 40 k€ (arrondie au multiple de 5 au-dessus). Vérification : 37 k€ d'EMV pour un sous-projet de l'ordre de 300 k€ représente 12 % — élevé mais cohérent, la voirie concentre les aléas de réseau. ✓

![Exercice 1 : barres de criticité triées — A 12 k€, B 12 k€, D 8 k€, C 5 k€ — avec le seuil de réponse planifiée à 10 k€ ; seules les barres A et B le dépassent](img/risques-ex1-graphe.svg)

**Sur le graphe.** Les deux barres orange (A et B) franchissent la ligne du seuil à 10 k€ : ce sont elles qui justifient des actions budgétées, et à elles seules elles portent 24 k€ sur 37 — 65 % de l'exposition du sous-projet. Les barres vertes (D et C) restent sous le seuil : on les accepte, mais on leur colle un déclencheur, car une barre verte peut devenir orange si $P$ ou $I$ bouge — c'est le travail de la revue mensuelle.

## Exercice 2 — Transférer, réduire ou accepter un risque de pénalités

Le pont roulant du chantier (risque R7 dans une version antérieure du registre) expose le projet à des pénalités de retard : P = 0,25, impact 200 k€. Trois options : (a) accepter ; (b) assurance retard, prime 20 k€, franchise 40 k€ ; (c) clause de pénalités inverses chez le fournisseur + pré-contrat d'un fournisseur de secours, coût fixe 25 k€, qui fait tomber P à 0,05.

1. Calculez l'EMV de l'option (a).
2. Calculez le coût espéré des options (b) et (c).
3. Quelle option retenez-vous ? Que reste-t-il comme risque résiduel ?

**Solution.**

$$\text{(a) accepter : } \text{EMV} = 0{,}25 \times 200 = 50\ \text{ k€}$$

$$\text{(b) transférer : } 20 + 0{,}25 \times 40 = 20 + 10 = 30\ \text{ k€}$$

$$\text{(c) réduire : } 25 + 0{,}05 \times 200 = 25 + 10 = 35\ \text{ k€}$$

On retient (b), 30 k€, contre 35 k€ pour (c) et 50 k€ pour accepter. Vérification : le transfert économise 20 k€ d'espérance par rapport à l'acceptation, et surtout écrase le sinistre de 200 k€ — un montant qui aurait dépassé la réserve de gestion entière (65 k€) du chantier. Le risque résiduel est la franchise : 40 k€ en cas de sinistre, EMV 10 k€ — une ligne « R7 résiduel » reste donc au registre, couverte par la réserve pour imprévus. ✓

![Exercice 2 : comparaison des trois options — accepter 50 k€, réduire 35 k€, transférer 30 k€ ; la barre verte du transfert est la moins chère en espérance et supprime le sinistre de 200 k€](img/risques-ex2-graphe.svg)

**Sur le graphe.** Les trois barres ordonnent les options par coût espéré : le transfert (30 k€, en vert) gagne contre la réduction (35 k€) et l'acceptation (50 k€). Attention à la lecture : ces nombres sont des *espérances*, pas des coûts certains — l'option (a) coûte 0 k€ dans trois quarts des tirages et 200 k€ sinon, quand l'option (b) coûte 20 k€ à coup sûr. C'est exactement l'écart entre une moyenne et une queue de distribution que la règle 4 a mis en évidence : ici le sinistre de 200 k€ dépasse la capacité des réserves, ce qui départage le transfert même si la réduction n'était pas si loin en espérance.

## Exercice 3 — Arbitrer les réserves face au scénario combiné (exercice pivot : décision)

Après réponses, le registre du chantier vaut 53 k€ d'EMV ; la ligne de base est de 1 280 k€ (dont 55 k€ de réserve pour imprévus) et la direction a placé 65 k€ de réserve de gestion. La simulation donne, après réponses : P90 ≈ 108 k€ (risques supposés indépendants) et P90 ≈ 120 k€ avec la corrélation R2 × R4 ; le P99 approche 150 k€. Un membre du comité propose de ramener la réserve de gestion à 45 k€ pour financer un autre projet.

1. Quelle couverture totale offrent les deux réserves aujourd'hui ? Et si la gestion tombait à 45 k€ ?
2. La couverture actuelle tient-elle au P90 indépendant ? au P90 corrélé ? au P99 ?
3. Décidez : garder 65 k€ de gestion, les ramener à 45 k€, ou les monter — et dites ce que les réserves ne couvriront jamais.

**Solution.** 1. Aujourd'hui : 55 + 65 = 120 k€. Avec une gestion à 45 k€ : 55 + 45 = 100 k€. 2. Au P90 indépendant, le besoin est ≈ 108 k€ : la couverture actuelle tient (120 − 108 = 12 k€ de marge) ✓, la version à 100 k€ ne tient pas (découvert de 8 k€) ✗. Au P90 corrélé, le besoin monte à ≈ 120 k€ : la couverture actuelle tombe *juste*, sans marge — c'est précisément le scénario où l'autorisation glisse et entraîne la météo. Au P99 (≈ 150 k€), aucune des deux configurations ne tient. 3. Décision : **garder les 65 k€ de gestion**, et ne pas chercher à couvrir le P99 par de l'argent dormant — monter la gestion à, disons, 85 k€ pour viser le P99 immobiliserait 20 k€ de plus en permanence pour un événement qui reste rare, quand une décision de périmètre (phaser la mise en service, reporter les quais secondaires) réduit le sinistre lui-même. En revanche, le scénario combiné R2 × R4 est écrit noir sur blanc au registre avec son déclencheur : si l'autorisation n'est pas instruite au 15 du mois 4, le phasage est activé et le sinistre de 97 k€ est évité à la source. La règle de gouvernance qui en sort : les réserves couvrent le P90 des risques *identifiés* ; au-delà, on décide (réduire le périmètre, phaser, renégocier), on ne provisionne pas.

![Exercice 3 : le besoin de trésorerie simulé (P90 indépendant 108 k€, P90 corrélé 120 k€, P99 150 k€) face aux couvertures — réserve pour imprévus 55 k€ seule, puis 120 k€ avec la gestion ; la zone rouge marque le découvert au P99](img/risques-ex3-decision.svg)

**Sur le graphe.** Les deux barres horizontales bleues mesurent les couvertures (55 k€ pour la réserve d'imprévus seule, 120 k€ avec la gestion) ; les trois repères verticaux sont les besoins simulés. Le P90 indépendant (108) tombe sous la couverture de 120, avec 12 k€ de marge ; le P90 corrélé (120) arrive exactement au bord — zéro marge ; le P99 (150) dépasse de 30 k€ et entre dans la zone rouge : aucun montage de réserves raisonnable ne le couvre, c'est un problème de décision. C'est la lecture à présenter au comité : « les réserves couvrent l'aléa identifié au P90 ; le scénario extrême se traite par le périmètre et par les déclencheurs, pas par de la trésorerie immobilisée ».

# Ce qu'il faut retenir

- Un risque est identifié et chiffré avant d'arriver ; un problème est un risque arrivé ; une incertitude est ce qu'on n'a pas vu.

  - $\\boldsymbol{\\text{criticité} = P \\times I}$

- L'espérance monétaire chiffre chaque menace et sommée, elle dimensionne la réserve pour imprévus.

  - $\\boldsymbol{\\text{EMV} = P \\times I}$

  - $\\boldsymbol{\\text{réserve pour imprévus} = \\sum \\text{EMV des risques résiduels}}$

- Chaque risque majeur reçoit l'une des quatre réponses, payée au prix juste : éviter, réduire, transférer, accepter.

  - $\\boldsymbol{\\text{coût de la réponse} \\lt \\text{EMV évité}}$

- Deux risques qui partagent une cause se déclenchent ensemble : l'espérance bouge peu, la queue s'épaissit.

  - $\\boldsymbol{P(\\text{A} \\cap \\text{B}) = P(\\text{A}) \\times P(\\text{B} \\mid \\text{A})}$

- Deux réserves, deux décideurs : l'imprévu dans la ligne de base, la gestion au-dessus, à la direction.

  - $\\boldsymbol{\\text{ligne de base} = \\text{coût direct} + \\text{réserve pour imprévus}}$

  - $\\boldsymbol{\\text{budget autorisé} = \\text{ligne de base} + \\text{réserve de gestion}}$

- La simulation donne ce que la somme ne dit pas : le besoin de trésorerie au P90.

  - $\\boldsymbol{P_{90} = \\text{besoin couvert par l'ensemble des réserves}}$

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
