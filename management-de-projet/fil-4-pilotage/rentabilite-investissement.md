---
id: Timmy-MGT-PIL-RINV-001
titre: Rentabilité d'un investissement (coût global, temps de retour, VAN)
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, investissement, rentabilite, van, budget]
metiers: [Acquisition de moyens industriels, Achats industriels, Chef de projet]
ordre: 7
resume: Une machine de 200 000 € fait gagner 60 000 € par an. Faut-il l'acheter ? Le cours apprend à compter les vrais flux d'argent, à calculer le temps de retour et la valeur actuelle nette, à comparer des machines qui ne rapportent rien, à écrire un dossier de budget que l'on peut décider, puis à sortir proprement l'ancien moyen.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [Négociation et coût complet d'achat](../fil-1-predictif/negociation-cout-complet.md), [Estimation](estimation.md), [Suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) · **Sert à** : [Portefeuille de projets](portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; référentiel comptable : plan comptable général, version au 1er janvier 2026

**À la fin de ce cours, vous saurez :**

- calculer un temps de retour et une valeur d'aujourd'hui (exercices 1 et 2) ;
- choisir entre deux projets, ou entre deux machines qui ne rapportent rien (exercices 3 et 5) ;
- corriger un dossier de budget (exercice 4) ;
- organiser la sortie de l'ancien moyen (exercice 6) ;
- trouver le seuil où un projet perd de l'argent (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les calculs du cours sont faits **avant impôt**, pour rester lisibles. Dans une entreprise, le service financier donne le taux et ajoute l'effet de l'impôt.

# Ce que la méthode représente

## De l'argent maintenant, contre de l'argent plus tard

Vous isolez votre maison pour 6 000 €. Votre facture baisse de 1 000 € par an. Au bout de 6 ans, vous avez récupéré votre mise. Après, vous gagnez.

Un **investissement** est cela : une grosse dépense aujourd'hui, contre des économies ou des recettes pendant des années. Une seule question compte : « ce qui rentre dépasse-t-il ce qui sort, et assez vite ? »

Valmétal, notre usine fictive, étudie une machine à 200 k€. Elle ferait économiser 60 k€ par an pendant 5 ans, puis se revendrait 20 k€.

![Deux courbes d'argent cumulé partent de −200 k€ : la courbe simple passe par zéro à 3,3 ans et finit à +120 k€ ; la courbe actualisée à 8 % passe par zéro à 4,0 ans et finit à +53 k€](img/renta-cumul.svg)

**Sur le graphe.**

- **Départ.** On commence à −200 k€ : l'argent est sorti.
- **Courbe verte.** On additionne simplement ce qui rentre.
- **Courbe bleue.** On tient compte du temps : un euro lointain compte moins.
- **Interprétation.** Les deux courbes finissent au-dessus de zéro. Le projet rapporte, et la bleue dit de combien.

::: facile
On paie beaucoup aujourd'hui.
On gagne un peu chaque année.
On cherche quand la mise est récupérée.
On cherche aussi combien il reste à la fin.
:::

## Pourquoi un euro de demain vaut moins

On vous doit 100 €. Préférez-vous les recevoir ce soir ou dans 5 ans ? Ce soir. Vous pourriez les placer, ou ne pas emprunter. Et dans 5 ans, rien ne garantit qu'on vous paiera.

L'entreprise pense de même. Elle fixe un **taux d'actualisation**, par exemple 8 % : ce que son argent doit rapporter au minimum en un an.

![Six barres qui baissent : 100 € aujourd'hui, puis 92,6 €, 85,7 €, 79,4 €, 73,5 € et 68,1 € pour 100 € reçus dans un à cinq ans, au taux de 8 %](img/renta-actualisation.svg)

**Sur le graphe.**

- **Chaque barre.** Ce que valent **aujourd'hui** 100 € reçus plus tard.
- **La dernière.** Celui qui place 68,1 € à 8 % retrouve 100 € dans 5 ans.
- **Interprétation.** On compte ici ce que l'argent aurait pu faire ailleurs. L'inflation est un autre sujet.

::: facile
100 € aujourd'hui valent plus que 100 € dans 5 ans.
On peut les utiliser tout de suite.
Le taux dit combien on perd à attendre.
:::

## Quand ce calcul aide, quand il gêne

| Situation | Le calcul de rentabilité… | Quoi faire |
|---|---|---|
| Machine qui réduit des coûts mesurés | **aide** | comparer avec et sans la machine |
| Mise en sécurité obligatoire | **gêne** : on ne demande pas si la loi est rentable | comparer les façons d'obéir, au coût le plus bas |
| Produit tout neuf, ventes inconnues | **aide peu** : les flux sont des souhaits | petit essai d'abord, puis calcul |
| Deux machines qui rendent le même service | **aide**, sans recettes | comparer les coûts globaux actualisés |

::: facile
Le calcul aide à choisir.
Il ne sert à rien si les chiffres sont inventés.
Une obligation de sécurité ne se discute pas.
:::

> **À retenir** : on additionne des sommes d'argent qui entrent et sortent vraiment, chacune ramenée à sa valeur d'aujourd'hui.

# Les règles et les indicateurs

## Règle 1 : compter les flux, avec et sans le projet

Cette règle évite un dossier brillant où l'on économise deux salaires qui continueront d'être payés.

Un **flux** est une somme qui entre ou sort de la caisse. On compare deux futurs, avec et sans le projet, et l'on garde la différence.

| À compter | À ne pas compter |
|---|---|
| achat, transport, installation, formation | l'**amortissement** : aucune somme ne sort, l'achat est déjà compté |
| économies réelles d'énergie, de rebuts, de sous-traitance | l'étude déjà payée : elle est perdue, projet ou non |
| entretien et énergie de la nouvelle machine | une part des frais du siège, qui ne changera pas |
| revente et démontage, ancien et nouveau | le temps gagné que personne n'utilisera |

La dernière ligne fâche souvent. Gagner deux heures par jour ne fait entrer d'argent que si ces heures servent : production vendue, heures supplémentaires évitées, embauche évitée.

## Règle 2 : calculer le temps de retour

Cette règle évite d'immobiliser l'argent plus longtemps que l'entreprise ne peut l'attendre.

Le **temps de retour** est la durée au bout de laquelle la mise est récupérée. Quand les économies sont les mêmes chaque année :

$$T_r = \frac{I}{F}$$

- $T_r$ : le temps de retour, en années ;
- $I$ : l'investissement de départ ;
- $F$ : le flux annuel, supposé constant.

**Ce que cela représente.**

- **Données.** $I = 200$ k€ et $F = 60$ k€ par an.
- **Résultat.** $T_r = 200/60 \approx 3{,}3$ ans.
- **Interprétation.** C'est un indicateur de **prudence** : plus il est court, moins on s'expose. Il ne dit rien de ce que l'on gagne ensuite.

## Règle 3 : ramener chaque somme à aujourd'hui

Cette règle évite d'additionner des euros de 2027 et des euros de 2032 comme s'ils étaient pareils.

Placer une somme $V$ au taux $i$ donne $V(1 + i)$ après un an, puis $V(1 + i)^t$ après $t$ années. **Actualiser**, c'est faire le chemin inverse :

$$V = \frac{F_t}{(1 + i)^t}$$

- $V$ : la valeur aujourd'hui ;
- $F_t$ : la somme reçue dans $t$ années ;
- $i$ : le taux d'actualisation.

**Ce que cela représente.**

- **Données.** La revente de $F_5 = 20$ k€, dans 5 ans, avec $i = 0{,}08$.
- **Résultat.** $V = 20/1{,}08^5 \approx 13{,}6$ k€.
- **Interprétation.** Une revente lointaine pèse peu. Une erreur sur elle change rarement la décision.

## Règle 4 : décider avec la valeur actuelle nette

Cette règle évite de préférer un petit projet rapide à un grand projet qui rapporte deux fois plus.

La **valeur actuelle nette (VAN)** additionne tous les flux actualisés, mise de départ comprise :

$$\text{VAN} = -I + \frac{F_1}{1 + i} + \frac{F_2}{(1 + i)^2} + \dots + \frac{F_n}{(1 + i)^n}$$

Quand le flux annuel $F$ est constant, la somme est celle d'une suite géométrique. Elle vaut $F \times a_n$, avec le **coefficient d'annuité** :

$$a_n = \frac{1 - (1 + i)^{-n}}{i}$$

- $n$ : le nombre d'années ;
- $a_n$ : ce que vaut aujourd'hui 1 € reçu chaque année pendant $n$ ans.

**Ce que cela représente.**

- **Données.** $I = 200$, $F = 60$, revente de 20 en k€, $n = 5$ et $i = 0{,}08$.
- **Résultat.** $a_5 \approx 3{,}993$, donc $\text{VAN} = -200 + 60 \times 3{,}993 + 13{,}6 \approx 53$ k€.
- **Interprétation.** Le projet rend la mise, paie les 8 % attendus, et laisse 53 k€ de plus en valeur d'aujourd'hui.

La règle de décision est simple :

- $\text{VAN} > 0$ : le projet crée de la valeur ;
- $\text{VAN} < 0$ : l'argent serait mieux employé ailleurs ;
- deux projets possibles, un seul réalisable, même durée : on prend la plus grande VAN.

On cite aussi le **taux de rentabilité interne (TRI)**, le taux qui rendrait la VAN nulle. Ici, environ 17 %. Il se compare au taux de l'entreprise, sans remplacer la VAN : il ne dit pas combien d'euros on gagne.

## Règle 5 : comparer des coûts quand rien ne rentre

Cette règle évite de renoncer au calcul parce qu'un compresseur « ne rapporte rien ».

Quand deux machines rendent le même service, on compare leur **coût global actualisé** :

$$G = I + D \times a_n$$

- $G$ : le coût global, en valeur d'aujourd'hui ;
- $D$ : les dépenses annuelles, énergie et entretien.

Le plus petit gagne, si les deux durent aussi longtemps. Sinon, on ramène chacun à un **coût annuel équivalent** :

$$A = \frac{G}{a_n}$$

**Ce que cela représente.**

- **Données.** Une pompe coûte $I = 10$ k€, puis $D = 3$ k€ par an pendant 5 ans, à 8 %.
- **Résultat.** $G = 10 + 3 \times 3{,}993 \approx 22$ k€ et $A = 22/3{,}993 \approx 5{,}5$ k€ par an.
- **Interprétation.** La pompe coûte autant qu'un loyer de 5,5 k€ par an. On peut la comparer à une pompe qui durerait 9 ans.

## Règle 6 : chercher où le projet casse

Cette règle évite un seul scénario, toujours optimiste, présenté comme une certitude.

Une VAN se calcule avec des paris : économies, durée, date de démarrage. On les fait bouger un par un, et l'on cherche le **seuil** où la VAN devient nulle. Ensuite, on pose la question qui compte : « est-il possible que nous soyons sous ce seuil ? »

Pour Valmétal, l'exercice 7 trouve 46,7 k€ d'économies par an. Si le meilleur mois observé donne 40 k€ en rythme annuel, la VAN de 53 k€ ne vaut plus grand-chose.

## Règle 7 : écrire un dossier que l'on peut décider

Cette règle évite la réunion où le directeur demande : « et sinon, on fait quoi ? »

![Six cases : quel problème, quelles options dont ne rien faire, combien par année avec la réserve, quel gain, que se passe-t-il si l'on se trompe, que faut-il décider](img/renta-dossier.svg)

**Sur le schéma.**

- **Bleu.** Le problème et les options. « Ne rien faire » en est toujours une, avec son coût.
- **Violet.** L'argent, année par année.
- **Orange.** Le seuil de la règle 6.
- **Vert.** Une phrase : « nous demandons 215 k€, avant le 15 mars, sous la responsabilité de… ».
- **Interprétation.** Un dossier tient en deux pages. Les calculs vont en annexe.

Trois mots se confondent dans le budget :

| Mot | Ce que c'est | Exemple |
|---|---|---|
| **Engagé** | commandé : on ne peut plus reculer sans frais | commande signée en mars |
| **Facturé** | le fournisseur demande l'argent | 30 % à la commande |
| **Payé** | la somme est sortie de la caisse | 60 jours plus tard |

On sépare aussi l'**investissement**, comme l'achat de la machine, et l'**exploitation**, comme son entretien. Ce sont souvent deux budgets, tenus par deux personnes. Une machine moins chère à l'achat déplace parfois la dépense chez l'autre.

La **réserve** se justifie par des risques nommés, pas par un « + 10 % » discret. Le cours [Risques](risques.md) montre comment la calculer.

## Règle 8 : sortir l'ancien moyen, dans le même projet

Cette règle évite la vieille machine sous bâche, au fond de l'atelier, encore assurée et encore dans les comptes.

La sortie a son budget, son responsable et sa date :

1. **Arrêter.** Consigner la machine, vider les fluides, retirer les programmes et les données.
2. **Choisir.** Vendre, garder pour pièces, ou détruire.
3. **Vérifier le droit de vendre.** Il est interdit de vendre ou de louer un équipement non conforme aux règles qui le concernent (Code du travail, article L4311-3). Le vendeur d'une machine d'occasion remet un certificat de conformité.
4. **Tracer.** Acte de vente, ou bordereau de déchets.
5. **Fermer.** Sortie de la fiche d'immobilisation, de la gestion de maintenance, de l'assurance et du stock de pièces.

La **valeur nette comptable** est ce qui reste à amortir : le coût d'achat moins les amortissements déjà passés. Elle ne dit pas ce que la machine vaut sur le marché. Vendre en dessous fait apparaître une perte dans les comptes, sans qu'aucun argent sorte.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| $I$ | investissement de départ | 200 k€ |
| $F$, $F_t$ | flux annuel, flux de l'année $t$ | 60 k€ |
| $T_r$ | temps de retour | 3,3 ans |
| $i$ | taux d'actualisation | 8 % |
| $a_n$ | coefficient d'annuité | 3,993 pour 5 ans |
| VAN | valeur actuelle nette | + 53 k€ |
| TRI | taux qui rend la VAN nulle | 17 % |
| $G$, $A$, $D$ | coût global, coût annuel équivalent, dépenses par an | 22 ; 5,5 ; 3 k€ |
| Valeur nette comptable | coût d'achat moins amortissements passés | 27 k€ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    EST["Estimation<br/>combien ça coûte"] --> VAN["Rentabilité<br/>faut-il le faire ?"]
    NEG["Coût complet<br/>quelle offre ?"] --> VAN
    RIS["Risques<br/>et si on se trompe ?"] --> VAN
    VAN --> POR["Portefeuille<br/>lequel d'abord ?"]
    VAN --> SOR["Sortie<br/>de l'ancien moyen"]
```

Le [coût complet](../fil-1-predictif/negociation-cout-complet.md) choisit entre deux offres. La rentabilité choisit entre acheter et ne pas acheter. Elle ajoute deux idées : ce que la machine fait **gagner**, et le temps.

Le [portefeuille](portefeuille.md) reçoit ensuite tous les projets rentables. Il n'y a jamais assez d'argent ni de monde pour tous. Une VAN positive est donc un droit d'entrée, pas un accord.

# Exemple travaillé

Valmétal sous-traite l'ébavurage de ses pièces. Une machine permettrait de le faire sur place. Le chef de projet prépare le dossier, avec un taux de 8 % donné par la direction financière.

**Étape 1, poser les flux, avec et sans.** En k€ :

| Ligne | Montant |
|---|---|
| Machine | − 170 |
| Installation et formation | − 30 |
| Sous-traitance évitée, par an | + 88 |
| Énergie, outils et entretien, par an | − 28 |
| Revente en fin de cinquième année | + 20 |

La mise vaut $I = 200$ k€ et le flux annuel $F = 88 - 28 = 60$ k€.

**Étape 2, construire l'échéancier.** On suppose que l'argent rentre en fin d'année :

| Année | Flux | Diviseur | Flux actualisé | Cumul |
|---|---|---|---|---|
| 0 | − 200 | 1 | − 200,0 | − 200,0 |
| 1 | 60 | 1,0800 | 55,6 | − 144,4 |
| 2 | 60 | 1,1664 | 51,4 | − 93,0 |
| 3 | 60 | 1,2597 | 47,6 | − 45,4 |
| 4 | 60 | 1,3605 | 44,1 | − 1,3 |
| 5 | 80 | 1,4693 | 54,4 | 53,2 |

**Étape 3, lire les indicateurs.** Temps de retour simple : 3,3 ans. En tenant compte du taux, la mise est récupérée juste après la fin de l'année 4. VAN : 53 k€.

**Étape 4, tester.** Le chef de projet essaie trois mauvaises nouvelles, une à la fois :

| Mauvaise nouvelle | VAN |
|---|---|
| installation 30 k€ plus chère | + 23 k€ |
| machine arrêtée au bout de 4 ans, revendue 20 k€ | + 13 k€ |
| économies de 35 k€ par an au lieu de 60 | − 47 k€ |

**Étape 5, décider.** Les deux premières ne changent pas la réponse. La troisième, oui. Avant de signer, Valmétal fait ébavurer 500 pièces chez le constructeur, pour mesurer le temps réel par pièce.

**Ce que cela représente.**

- **Données.** 200 k€ sortis, 60 k€ par an, 5 ans.
- **Résultat.** $\text{VAN} \approx 53$ k€, positive.
- **Interprétation.** Le projet est bon, à condition que les économies existent. L'essai coûte peu et porte sur le seul nombre qui peut tout renverser.

Ce programme refait l'échéancier, puis calcule le TRI. Changez les flux :

```python run
def npv(rate, flows):
    """Valeur actuelle nette ; flows[0] est la mise de départ."""
    return sum(flow / (1 + rate) ** t for t, flow in enumerate(flows))

def internal_rate(flows):
    """Taux qui annule la VAN, par dichotomie."""
    low, high = 0.0, 1.0
    for _ in range(60):
        middle = (low + high) / 2
        if npv(middle, flows) > 0:
            low = middle
        else:
            high = middle
    return low

flows = [-200, 60, 60, 60, 60, 80]
total = 0
for year, flow in enumerate(flows):
    total += flow / 1.08 ** year
    print(f"année {year} : cumul actualisé {total:.1f} k€".replace(".", ","))

print(f"TRI : {100 * internal_rate(flows):.1f} %".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : compter l'achat et l'amortissement.
>
> **Copie fautive.** « Achat 200 k€, puis 40 k€ d'amortissement par an : le projet perd de l'argent. »
>
> **Diagnostic.** L'amortissement répartit dans les comptes une somme déjà payée. L'achat est compté deux fois.
>
> **Correction.** Pour la VAN, on garde l'achat et l'on oublie l'amortissement.

> **Piège n°2** : choisir sur le temps de retour seul.
>
> **Copie fautive.** « 2 ans contre 3,3 ans : le premier est meilleur. »
>
> **Diagnostic.** Le temps de retour ne regarde pas ce qui se passe après. Le second peut rapporter dix ans.
>
> **Correction.** On calcule la VAN des deux. Le temps de retour sert de garde-fou.

> **Piège n°3** : compter l'argent déjà dépensé.
>
> **Copie fautive.** « Nous avons mis 15 k€ dans l'étude, il faut la rentabiliser. »
>
> **Diagnostic.** Ces 15 k€ sont partis dans les deux cas.
>
> **Correction.** On regarde devant : ce qui reste à payer, ce qui reste à gagner.

> **Piège n°4** : transformer des minutes en euros.
>
> **Copie fautive.** « 20 minutes par jour et par personne, cela fait 30 k€ par an. »
>
> **Diagnostic.** Personne n'est moins payé, et rien de plus n'est vendu.
>
> **Correction.** On écrit à quoi serviront ces minutes. Sans réponse, le gain reste une ligne de texte.

> **Piège n°5** : oublier la fin de l'ancienne machine.
>
> **Copie fautive.** Le dossier ne prévoit ni démontage, ni évacuation.
>
> **Diagnostic.** La facture arrive après le budget, et l'espace promis reste occupé.
>
> **Correction.** La sortie est une ligne du projet, avec un responsable et une date.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'éclairage de l'atelier

**Difficulté : 1/5**

Remplacer l'éclairage coûte 48 k€. La facture d'électricité baisse de 14 k€ par an, et l'on évite 2 k€ de lampes par an.

1. Quel est le flux annuel ?
2. Calculer le temps de retour.
3. L'entreprise accepte 4 ans au plus. Le projet passe-t-il ce filtre ?

**Solution**

1. $14 + 2 = 16$ k€ par an.

2. $T_r = 48/16 = 3$ ans.

3. Oui. Il reste à calculer la VAN pour savoir ce qu'il rapporte.

## Exercice 2 — Une promesse à trois ans

**Difficulté : 2/5**

Un client propose de payer 10 000 € dans 3 ans, ou 8 600 € aujourd'hui. L'entreprise utilise un taux de 6 %.

1. Calculer la valeur d'aujourd'hui des 10 000 €.
2. Que choisir ?
3. Vérifier en plaçant 8 600 € pendant 3 ans à 6 %.
4. Avec un taux de 4 %, le choix change-t-il ?

**Solution**

1. $V = 10\,000/1{,}06^3 \approx 8\,396$ €.

2. Les 8 600 € tout de suite : ils valent 204 € de plus.

3. $8\,600 \times 1{,}06^3 \approx 10\,243$ €, plus que 10 000 €.

4. $10\,000/1{,}04^3 \approx 8\,890$ €. Oui : à 4 %, mieux vaut attendre.

**À retenir.** Le taux n'est pas un détail de calcul. Il peut renverser la décision.

## Exercice 3 — Rapide ou durable ?

**Difficulté : 3/5**

Deux projets coûtent chacun 100 k€. X rapporte 50 k€ par an pendant 3 ans. Y rapporte 30 k€ par an pendant 6 ans. Le taux est de 8 %, avec $a_3 \approx 2{,}577$ et $a_6 \approx 4{,}623$.

1. Calculer les temps de retour.
2. Calculer les VAN.
3. Un seul projet est possible, une seule fois. Lequel choisir ?
4. X pourrait en fait être refait à l'identique tous les 3 ans. Comparer les gains annuels équivalents, $\text{VAN}/a_n$.

**Solution**

1. X : $100/50 = 2$ ans. Y : $100/30 \approx 3{,}3$ ans.

2. X : $-100 + 50 \times 2{,}577 \approx 28{,}9$ k€. Y : $-100 + 30 \times 4{,}623 \approx 38{,}7$ k€.

3. Y, qui crée presque 10 k€ de plus.

4. X : $28{,}9/2{,}577 \approx 11{,}2$ k€ par an. Y : $38{,}7/4{,}623 \approx 8{,}4$ k€ par an. Si X peut être refait, il devient le meilleur.

**À retenir.** Avant de comparer deux VAN de durées différentes, on demande ce que l'on fera ensuite.

## Exercice 4 — Le dossier à corriger

**Difficulté : 4/5**

Un collègue présente ce dossier, en k€, pour une machine utilisée 6 ans. Le taux est de 8 %, avec $a_6 \approx 4{,}623$.

| Ligne | Montant |
|---|---|
| Étude déjà payée | − 15 |
| Machine installée | − 200 |
| Matière économisée, par an | + 45 |
| Temps gagné par deux opérateurs, qui restent au même poste, par an | + 30 |
| Énergie, par an | − 5 |
| Amortissement, par an | − 33 |

1. Quelles lignes faut-il retirer, et pourquoi ?
2. Recalculer la mise, le flux annuel et le temps de retour.
3. Calculer la VAN. Que conclure ?
4. On découvre que le temps gagné évite une embauche partielle de 10 k€ par an, prévue au budget. Recalculer.
5. Que demanderiez-vous comme preuve avant d'accepter cette dernière ligne ?

**Solution**

1. Trois lignes. L'étude est déjà payée. L'amortissement compterait la machine deux fois. Le temps gagné ne fait entrer aucun argent, puisque les salaires restent les mêmes.

2. $I = 200$ k€ et $F = 45 - 5 = 40$ k€ par an, donc $T_r = 5$ ans.

3. $\text{VAN} = -200 + 40 \times 4{,}623 \approx -15$ k€. Tel quel, le projet est refusé.

4. $F = 50$ k€, donc $\text{VAN} = -200 + 50 \times 4{,}623 \approx +31$ k€. Le projet devient acceptable.

5. Le budget où l'embauche était inscrite, et l'accord écrit de celui qui y renonce.

**À retenir.** Toute la décision tient dans une ligne de 10 k€. C'est elle que l'on vérifie.

## Exercice 5 — Deux compresseurs

**Difficulté : 4/5**

Deux compresseurs rendent le même service. Le taux est de 8 %, avec $a_4 \approx 3{,}312$ et $a_8 \approx 5{,}747$.

| Compresseur | Achat | Dépenses par an | Durée |
|---|---|---|---|
| P | 30 k€ | 12 k€ | 4 ans |
| Q | 50 k€ | 8 k€ | 8 ans |

1. Calculer le coût global actualisé de chacun.
2. Pourquoi ne peut-on pas comparer ces deux nombres directement ?
3. Calculer les coûts annuels équivalents, puis choisir.
4. L'usine déménage dans 4 ans, et Q se revendrait alors 15 k€. Refaire le choix.

**Solution**

1. $G_P = 30 + 12 \times 3{,}312 \approx 69{,}7$ k€. $G_Q = 50 + 8 \times 5{,}747 \approx 96{,}0$ k€.

2. P ne rend le service que pendant 4 ans, Q pendant 8.

3. $A_P = 69{,}7/3{,}312 \approx 21{,}1$ k€ par an. $A_Q = 96{,}0/5{,}747 \approx 16{,}7$ k€ par an. On choisit **Q**, qui économise 4,4 k€ par an.

4. Sur 4 ans, la revente vaut aujourd'hui $15/1{,}08^4 \approx 11{,}0$ k€. Le coût de Q devient $50 + 8 \times 3{,}312 - 11{,}0 \approx 65{,}5$ k€. Q reste devant P, de peu : environ 4 k€ sur 4 ans.

## Exercice 6 — Que faire de l'ancienne ?

**Difficulté : 4/5**

Une presse a coûté 90 k€. Elle est amortie sur 10 ans, à parts égales, et sert depuis 7 ans. La démonter coûte 4 k€. Un acheteur en offre 15 k€. Elle n'est plus conforme : la remettre en état coûterait 18 k€. Un ferrailleur en donne 1,5 k€.

1. Calculer la valeur nette comptable.
2. Un collègue refuse de vendre à 15 k€, « parce qu'on perdrait 12 k€ ». Répondre.
3. L'acheteur propose de la prendre « en l'état, sans papier ». Peut-on accepter ?
4. Calculer le flux de chaque solution permise, puis choisir.
5. Lister quatre choses à fermer après la sortie.

**Solution**

1. $90 - 7 \times 9 = 27$ k€.

2. Les 12 k€ sont un écart dans les comptes. L'argent de la presse est sorti il y a 7 ans. La seule question est ce que l'on peut en tirer aujourd'hui.

3. Non. La loi interdit de vendre un équipement non conforme, même si l'acheteur est d'accord.

4. Vendre après remise en état : $15 - 18 - 4 = -7$ k€. Ferrailler : $1{,}5 - 4 = -2{,}5$ k€. On ferraille, avec les preuves d'évacuation.

5. La fiche d'immobilisation, le plan d'entretien, l'assurance, les pièces de rechange. On pense aussi aux programmes et aux données.

## Exercice 7 — Le seuil et l'essai (exercice pivot : décision)

**Difficulté : 5/5**

On reprend la machine de Valmétal : $I = 200$ k€, une revente $R = 20$ k€ après $n = 5$ ans, un taux $i = 8\ \%$, $a_5 \approx 3{,}993$. L'économie annuelle $E$ n'est pas sûre.

**Rappel.** La somme des $n$ premiers termes d'une suite géométrique de raison $q \neq 1$ et de premier terme $u$ vaut $u\,\dfrac{1 - q^n}{1 - q}$. Voir le cours [Suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md).

1. Montrer que $\dfrac{1}{1 + i} + \dots + \dfrac{1}{(1 + i)^n} = \dfrac{1 - (1 + i)^{-n}}{i}$.
2. Exprimer l'économie $E_0$ qui rend la VAN nulle, puis la calculer.
3. L'équipe envisage trois cas : 35 k€ (probabilité 0,25), 60 k€ (0,50) et 70 k€ (0,25). Calculer les trois VAN, puis leur moyenne.
4. Un essai à 8 k€ dirait à l'avance si l'on est dans le premier cas. On n'achèterait alors pas. Que rapporte l'essai en moyenne ?
5. Que décider ?

![Exercice 7 : la VAN augmente avec l'économie annuelle ; elle vaut −47 k€ pour 35 k€, zéro pour 46,7 k€ et +53 k€ pour 60 k€](img/renta-ex-seuil.svg)

**Sur le graphe.**

- **Droite bleue.** Chaque k€ d'économie en plus par an ajoute presque 4 k€ de VAN.
- **Point violet.** Le seuil. À gauche, le projet perd de l'argent.
- **Interprétation.** L'équipe espère 60. Elle a une marge de 13 k€ par an avant de perdre.

**Solution**

1. C'est la somme de $n$ termes d'une suite géométrique, de premier terme et de raison $q = \dfrac{1}{1 + i}$. Comme $i > 0$, on a bien $q \neq 1$ :

$$q\,\frac{1 - q^n}{1 - q}$$

   Or $\dfrac{q}{1 - q} = \dfrac{1}{(1 + i) - 1} = \dfrac{1}{i}$, d'où le résultat, avec $q^n = (1 + i)^{-n}$.

2. On écrit que la VAN est nulle :

$$-I + E_0\,a_n + \frac{R}{(1 + i)^n} = 0$$

   On isole l'économie :

$$E_0 = \frac{I - R\,(1 + i)^{-n}}{a_n}$$

   En nombres, $E_0 = (200 - 13{,}6)/3{,}993 \approx 46{,}7$ k€ par an.

3. Les VAN valent environ −46,6, +53,2 et +93,1 k€. La moyenne :

$$0{,}25 \times (-46{,}6) + 0{,}50 \times 53{,}2 + 0{,}25 \times 93{,}1 \approx 38{,}2 \text{ k€}$$

4. Une fois sur quatre, l'essai évite de perdre 46,6 k€. Il vaut en moyenne $0{,}25 \times 46{,}6 \approx 11{,}7$ k€, pour un coût de 8 k€.

5. **Faire l'essai, puis acheter s'il est bon.** Le gain moyen passe de 38,2 à $38{,}2 + 11{,}7 - 8 \approx 41{,}9$ k€. Surtout, on ne risque plus que 8 k€ dans le mauvais cas, au lieu de 47.

**À retenir.** Une information a un prix : ce qu'elle évite de perdre. Si aucun résultat ne pouvait changer la décision, l'essai ne vaudrait rien.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Inès affirme : « Le projet au temps de retour le plus court rapporte toujours le plus. » Vrai ou faux ? Justifiez.
2. Un investissement de 90 k€ fait gagner 25 k€ par an et coûte 7 k€ d'entretien par an. Quel est son temps de retour ?
3. Combien valent aujourd'hui 1 100 € reçus dans un an, au taux de 10 % ?
4. L'amortissement entre-t-il dans la VAN calculée avant impôt ?
5. Cette question vient du cours sur le coût complet. Citez deux dépenses qui n'apparaissent pas dans le prix d'achat.

**Solution**

1. **Faux.** Le temps de retour ignore tout ce qui rentre ensuite. À revoir : [Règle 2](#regle-2-calculer-le-temps-de-retour).
2. **5 ans.** $90/(25 - 7)$. À revoir : [Règle 2](#regle-2-calculer-le-temps-de-retour).
3. **1 000 €.** $1\,100/1{,}10$. À revoir : [Règle 3](#regle-3-ramener-chaque-somme-a-aujourd-hui).
4. **Non.** Aucune somme ne sort de la caisse. À revoir : [Règle 1](#regle-1-compter-les-flux-avec-et-sans-le-projet).
5. **L'énergie et l'entretien**, par exemple, ou encore l'installation et le démontage. À revoir : [Négociation et coût complet d'achat](../fil-1-predictif/negociation-cout-complet.md).

## L'essentiel

- On compte l'argent qui entre et sort de la caisse, avec et sans le projet.
- Le temps de retour mesure la prudence :
  - $\boldsymbol{T_r = \dfrac{I}{F}}$
- Un euro lointain se divise par $(1 + i)$ pour chaque année d'attente.
- La VAN décide : positive, le projet crée de la valeur :
  - $\boldsymbol{\text{VAN} = -I + F_1/(1 + i) + \dots + F_n/(1 + i)^n}$
- Sans recettes, on compare des coûts globaux, ou des coûts annuels si les durées diffèrent.
- On cherche le seuil où le projet perd, puis on vérifie ce nombre-là.
- L'ancienne machine sort dans le même projet, avec le même soin.
- Image mentale : planter un pommier. On paie l'arbre cette année, on attend, on récolte. Avant de creuser, on goûte une pomme.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Trier les lignes d'un dossier | l'argent sort-il de la caisse, et seulement si l'on fait le projet ? | Règle 1 |
| Savoir quand la mise est récupérée | mise ÷ flux annuel | Règle 2 |
| Ramener une somme à aujourd'hui | somme ÷ (1 + taux) puissance années | Règle 3 |
| Savoir si un projet crée de la valeur | somme des flux actualisés, moins la mise | Règle 4 |
| Aller plus vite avec un flux constant | flux × coefficient d'annuité | Règle 4 |
| Comparer deux machines sans recettes | coût global, divisé par le coefficient d'annuité | Règle 5 |
| Tester un projet | chercher l'économie qui rend la VAN nulle | Règle 6 |
| Écrire un dossier de budget | problème, options, coûts, gains, seuil, décision | Règle 7 |
| Sortir une machine | arrêter, choisir, vérifier, tracer, fermer | Règle 8 |
| Savoir si un essai vaut son prix | probabilité × perte évitée, comparée à son coût | Exercice 7 |

# Ressources et liens

## Sources du cours

- [La politique d'investissement, leçon 5 (université numérique Aunege)](https://moodle.luniversitenumerique.fr/pluginfile.php/4241/mod_resource/content/0/Lecon_5_AUNEGE_La_politique_dinvestissement.pdf) : flux, VAN, délai de récupération, investissements sans recettes, annuité équivalente.
- [Plan comptable général, version au 1ᵉʳ janvier 2026 (Autorité des normes comptables)](https://www.anc.gouv.fr/plan-comptable-general-0) : coût d'acquisition et amortissement.
- [Code du travail, article L4311-3](https://code.travail.gouv.fr/code-du-travail/l4311-3) : interdiction de vendre un équipement non conforme.
- [Les machines d'occasion, ED 113 (Institut national de recherche et de sécurité)](https://www.inrs.fr/media.html?refINRS=ED%20113) : règles de la revente.

## Vidéos et liens

- [Vidéos : valeur actuelle nette et temps de retour (YouTube)](https://www.youtube.com/results?search_query=valeur+actuelle+nette+temps+de+retour+investissement)
- [Vidéos : écrire un dossier d'investissement industriel (YouTube)](https://www.youtube.com/results?search_query=dossier+investissement+industriel+rentabilit%C3%A9)
- [Préparer la maintenance d'un moyen neuf](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-moyen-neuf.md) : la fiche d'immobilisation, côté atelier.

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
