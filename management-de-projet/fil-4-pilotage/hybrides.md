---
id: Timmy-MGT-PIL-HYBR-001
titre: Approches hybrides : le prédictif pour le cadre, l'agile pour le contenu
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [transversal, hybride, gouvernance]
ordre: 5
resume: Un distributeur automatique, c'est une machine et un logiciel. La machine se prépare avec un plan fixe, le logiciel s'améliore toutes les quatre semaines. Le cours apprend à choisir la méthode de chaque partie, à relier les dates promises au rythme de l'équipe, et à savoir qui décide de quoi.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [Valeur acquise](evm.md), [Portefeuille de projets](portefeuille.md), [Scrum](../fil-2-agilite/scrum.md), [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : [OKR](okr.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R5.08 et R6.05 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R5.MPI.13 « Management » ; référentiels du métier : PMBOK Guide 8e édition (PMI, 2025) et Guide Scrum (2020)

**À la fin de ce cours, vous saurez :**

- calculer si une équipe agile peut tenir une date promise (exercice 1) ;
- choisir la méthode de chaque partie d'un projet (exercice 2) ;
- mesurer l'avancement de tout le projet dans la même unité (exercice 3) ;
- dire quelle réunion prend quelle décision (exercice 4) ;
- garder une marge, réagir à un retard et juger une prévision (exercices 5 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Une seule méthode ne suffit pas toujours

Vous organisez un mariage. La salle et la date se réservent un an avant : changer coûterait très cher. La musique et le plan de table, eux, bougent jusqu'à la dernière semaine, et c'est normal. Vous suivez deux méthodes à la fois, sans y penser.

L'entreprise Valram fabrique un distributeur automatique. C'est le même problème :

- **La machine** (capot, froid, monnayeur) : un moule coûte 90 k€. Une fois coupé dans l'acier, on ne le change plus. Il faut un **plan fixe**, comme dans le [cycle en V](../fil-1-predictif/cycle-en-v.md). On dit aussi « prédictif ».
- **Le logiciel** (écran, application) : les clients disent ce qu'ils veulent en l'essayant. On travaille par périodes courtes, les **sprints**, comme en [Scrum](../fil-2-agilite/scrum.md). C'est une méthode **agile**.

Une approche **hybride** utilise les deux dans le même projet : un plan fixe pour ce qui coûte cher à changer, des sprints pour le reste.

![Le projet Valram dure 15 mois : deux mois de préparation, onze mois où le logiciel avance en 12 sprints pendant que la machine suit un plan fixe, deux mois de mise en service ; trois livraisons communes](img/hybrides-projet.svg)

**Sur le schéma.**

- **Bande verte.** Douze sprints de quatre semaines. Le contenu est revu à chaque fois.
- **Bande bleue.** La machine avance étape par étape.
- **Interprétation.** Trois livraisons relient les deux bandes : à ces dates, le logiciel doit fonctionner sur la machine. C'est là que les projets hybrides réussissent ou se perdent.

::: facile
Un projet peut avoir 2 parties très différentes.
La machine suit un plan fixe.
Le logiciel change souvent.
On utilise 2 méthodes : c'est une approche **hybride**.
:::

## L'agile coincé entre deux plans

Il existe une mauvaise version de l'hybride. On décide tout au début, on fait douze sprints sans rien changer, puis on découvre à la fin que le client voulait autre chose. On a gardé les réunions de l'agile, pas son intérêt.

Le signe qui ne trompe pas : **la liste de travail n'a pas changé** depuis le premier mois.

```mermaid
flowchart TB
    A["Dates et budget<br/>fixés au début"] --> B["Un sprint"]
    B --> C["Montrer<br/>aux utilisateurs"]
    C --> D{"Faut-il changer<br/>la liste ?"}
    D -->|oui| E["Changer l'ordre,<br/>ajouter, retirer"]
    D -->|non| B
    E --> B
    C --> F["Livraison<br/>à la date promise"]
```

::: facile
Faire des sprints ne suffit pas.
Il faut écouter les utilisateurs.
Puis il faut changer la liste de travail.
Si la liste ne change jamais, la méthode ne sert à rien.
:::

## Quand cette approche aide, quand elle gêne

| Situation | L'hybride… | Quoi faire |
|---|---|---|
| Machine et logiciel dans le même produit | **aide** : chaque partie a son rythme | plan fixe et sprints, avec des livraisons communes |
| Client qui exige une date et un prix, mais hésite sur les détails | **aide** | figer la date et le prix, laisser bouger le contenu |
| Petit projet, une seule équipe | **gêne** : deux organisations pour peu de monde | choisir une seule méthode |
| Tout est connu d'avance et réglementé | **gêne** : les sprints n'apportent rien | un plan fixe |
| Comité qui veut décider de chaque détail | **gêne** : les deux réunions se contredisent | régler d'abord qui décide de quoi |

::: facile
L'hybride sert quand 2 parties sont très différentes.
Pour un petit projet, 1 seule méthode suffit.
:::

# Les règles et les indicateurs

## Règle 1 : choisir la méthode pour chaque partie

Cette règle évite de choisir par habitude. Pour chaque partie du projet, on pose deux questions :

1. **Combien coûte un changement tardif ?** Refaire un moule : des mois. Changer un écran : deux jours.
2. **Sait-on déjà ce qu'il faut ?** Une règle de sécurité est écrite. Le goût des utilisateurs se découvre.

![Quatre cas selon le coût d'un changement tardif et la clarté du besoin : plan fixe pour le moule, agile pour l'application, essayer puis figer pour le logiciel du monnayeur, au plus simple pour les étiquettes](img/hybrides-choix.svg)

**Sur le schéma.**

- **En haut à gauche.** Besoin connu, changement cher : plan fixe.
- **En bas à droite.** Besoin flou, changement bon marché : agile.
- **En haut à droite.** Le cas difficile : on ne sait pas, et se tromper coûte cher. On essaie sur un modèle d'essai, puis on fige.
- **Interprétation.** La question n'est pas « quelle méthode aime-t-on ? », mais « que se passe-t-il si l'on se trompe ? ».

## Règle 2 : séparer deux réunions

Cette règle évite que tout le monde décide de tout. Deux réunions ont chacune leurs sujets :

![Le comité de pilotage décide du budget, des dates, des risques et des contrats ; la revue de sprint décide de l'ordre des fonctions et de ce que l'on retire](img/hybrides-gouvernance.svg)

**Sur le schéma.**

- **À gauche.** Le **cadre** : ce que l'on a promis au client et l'argent.
- **À droite.** Le **contenu** : ce que l'on fabrique, et dans quel ordre.
- **Interprétation.** Le comité ne trie pas les fonctions de l'application. La revue ne change pas une date promise. Si un sujet touche les deux, la revue prépare les choix possibles et le comité tranche.

## Règle 3 : traduire les dates en points

Cette règle évite de promettre une date sans calcul. Le comité parle en dates. L'équipe agile mesure son travail en **points** : un nombre donné à chaque tâche selon sa taille. Sa **vélocité** $V$ est le nombre de points finis par sprint, en moyenne.

S'il reste $N$ sprints avant la date, l'équipe peut finir environ :

$$F = V \times N$$

Si le travail restant $B$ dépasse $F$, il n'y a que trois solutions : retirer du contenu, déplacer la date, ou ajouter du monde.

![Travail restant et travail faisable : avec 210 points, l'équipe finit au sprint 12,25, après la date ; avec 176 points, au sprint 11,4, avant la date](img/hybrides-prevision.svg)

**Ce que cela représente.**

- **Données.** À la fin du sprint 7, il reste 210 points. L'équipe en finit 40 par sprint, et la date promise est la fin du sprint 12.
- **Résultat.** $F = 40 \times (12 - 7) = 200$ points : il en manque 10.
- **Interprétation.** Le retard se voit plus de quatre mois avant la date. Il suffit aujourd'hui de retirer quelques fonctions peu utiles.

## Règle 4 : garder une marge, car la vélocité varie

Cette règle évite de jouer la date à pile ou face. Un sprint finit 35 points, le suivant 45. Si l'on remplit exactement $V \times N$ points, on n'a qu'**une chance sur deux** d'y arriver.

Pour avoir de bonnes chances, le travail restant ne doit pas dépasser :

$$B_{\max} = N V - z\,\sigma\sqrt{N}$$

$\sigma$ est l'écart type de la vélocité, qui mesure ses variations. $z$ dépend des chances voulues : 1,28 pour 90 %, 1,645 pour 95 %.

::: demonstration D'où vient la marge

**Données.** $N$ sprints indépendants. Chacun finit un nombre de points de moyenne $V$ et d'écart type $\sigma$. Leur somme $S$ suit à peu près une loi normale. Le nombre $z$ est tel qu'une loi normale centrée réduite dépasse $-z$ avec la probabilité voulue $p$.

**On cherche.** Le plus grand travail $B$ que l'on finit avec la probabilité $p$.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de la somme, puis on utilise $z$.

:::: calcul Isoler le travail maximal

- [3] Les moyennes s'ajoutent, et les variances aussi car les sprints sont indépendants :

  $$E(S) = N V \qquad \operatorname{Var}(S) = N \sigma^2$$

- [4] L'écart type de la somme est la racine de la variance :

  $$\sigma_S = \sigma \sqrt{N}$$

- [4] La somme dépasse $E(S) - z\,\sigma_S$ avec la probabilité $p$. On peut donc finir $B$ si :

  $$B \leq E(S) - z\,\sigma_S$$

- [1] On remplace la moyenne et l'écart type :

  $$B_{\max} = N V - z\,\sigma\sqrt{N}$$

::::

**Conclusion.** Le travail maximal, en points, est la moyenne moins une marge. Cette marge grandit comme la racine du nombre de sprints.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, variance d'une somme et loi normale](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

**Ce que cela représente.**

- **Données.** $N = 5$ sprints, $V = 40$, $\sigma = 5$, et 90 % de chances voulues.
- **Résultat.** $B_{\max} = 200 - 1{,}28 \times 5 \times \sqrt{5} \approx 185$ points.
- **Interprétation.** La marge est de 15 points, moins d'un demi-sprint. C'est le prix d'une date fiable.

## Règle 5 : mesurer tout le projet avec la même unité

Cette règle évite deux tableaux qui se contredisent. La machine compte des étapes, le logiciel des points. On traduit les deux en **valeur acquise** $EV$ : la part du budget qui correspond au travail **fini**, comme dans le cours [Valeur acquise](evm.md).

Pour le logiciel :

$$EV = \frac{\text{points finis}}{\text{points prévus}} \times \text{budget de la partie}$$

Une tâche compte seulement si elle est finie : testée, relue, installée. « Presque finie » compte zéro.

On additionne ensuite toutes les parties, puis on calcule l'indice de coût $CPI = EV/AC$, où $AC$ est le coût réel.

![Travail fini et travail payé, en jours-homme : le logiciel est à l'équilibre, la machine a un indice de 0,87, le projet entier de 0,94](img/hybrides-consolidation.svg)

**Ce que cela représente.**

- **Données.** Logiciel : 280 points finis sur 490, pour un budget de 1 568 jours-homme. Il a coûté 896 jours-homme. Machine : $EV = 610$ et $AC = 700$.
- **Résultat.** $EV = 280/490 \times 1\,568 = 896$ pour le logiciel. Pour le projet : $CPI = (896 + 610)/(896 + 700) \approx 0{,}94$.
- **Interprétation.** Le surcoût vient de la machine. Sans ce tableau commun, l'équipe du logiciel croirait que tout va bien.

## Règle 6 : vérifier que la liste de travail change

Cette règle évite l'agile de façade. À chaque livraison, on mesure la part des points ajoutés, retirés ou déplacés :

$$c = \frac{\text{points ajoutés, retirés ou déplacés}}{\text{points restants}}$$

Il n'y a pas de bonne valeur officielle. Les deux extrêmes sont des signaux :

- **presque 0 %** : on n'écoute pas les utilisateurs, ou l'on n'ose pas changer ;
- **plus de la moitié** : on ne sait pas encore ce que l'on veut, et il vaut mieux essayer en petit.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple de Valram |
|---|---|---|
| Prédictif (plan fixe) | on prévoit tout, puis on exécute | le moule du capot |
| Agile | on avance par petites périodes, en s'adaptant | l'application |
| Sprint | période de travail courte et de durée fixe | 4 semaines |
| Liste de travail (*backlog*) | tout ce qui reste à faire, dans l'ordre | 210 points |
| Point | taille d'une tâche, choisie par l'équipe | une tâche de 5 points |
| $V$, $\sigma$ | vélocité moyenne, écart type de la vélocité | 40 et 5 points |
| $N$ | sprints avant la date | 5 |
| $F$, $B$ | points faisables, points restants | 200 et 210 |
| $z$ | nombre d'écarts types de marge | 1,28 pour 90 % |
| $EV$, $AC$, $CPI$ | travail fini, travail payé, indice de coût | 1 506, 1 596 et 0,94 |
| Comité de pilotage | réunion qui décide du cadre | chaque mois |
| Revue de sprint | réunion qui regarde le résultat et adapte le contenu | toutes les 4 semaines |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Valeur acquise<br/>mesurer"] --> H["Approches hybrides<br/>relier deux méthodes"]
    P["Portefeuille<br/>choisir les projets"] --> H
    S["Scrum et PRINCE2<br/>deux méthodes"] --> H
    H --> O["OKR<br/>relier à la stratégie"]
```

Ce cours réunit plusieurs étapes déjà vues :

- **[Valeur acquise](evm.md)** donne l'unité commune.
- **[Estimation](estimation.md)** a déjà montré la marge avec l'écart type. Ici, elle s'applique à des sprints.
- **[Scrum](../fil-2-agilite/scrum.md)** apporte la vélocité et la revue de sprint, **[PRINCE2](../fil-1-predictif/prince2.md)** le comité de pilotage.

Le cours suivant, les [OKR](okr.md), monte d'un étage : il relie les projets au but de l'entreprise. Ses points mensuels se glissent dans les réunions décrites ici.

# Exemple travaillé

Valram est à la fin du sprint 7. Le logiciel compte 490 points en tout, et 280 sont finis. La livraison 3 est promise pour la fin du sprint 12.

**Étape 1, faire le point sur les coûts.** La règle 5 donne un indice de 0,94. Le comité avait fixé une tolérance de 10 % : on reste dedans. Il demande quand même un plan à l'équipe de la machine, dont l'indice vaut 0,87.

**Étape 2, vérifier la date.** Il reste 210 points et 5 sprints. L'équipe peut en finir 200 en moyenne. Quelles sont ses chances ? Le programme les calcule pour plusieurs quantités de travail. Mettez votre vélocité pour vos propres projets :

```python run
from math import sqrt
from statistics import NormalDist

VELOCITY, SIGMA, SPRINTS = 40, 5, 5
capacity = NormalDist(VELOCITY * SPRINTS, SIGMA * sqrt(SPRINTS))

for backlog in (210, 200, 190, 185, 176):
    chance = 1 - capacity.cdf(backlog)
    print(f"{backlog} points restants : {100 * chance:.0f} % de chances")
```

Avec 210 points, l'équipe n'a que 19 chances sur 100. Promettre la date serait un mensonge.

**Étape 3, préparer les choix à la revue de sprint.** L'équipe et les utilisateurs relisent la liste. Trois fonctions, 34 points en tout, sont agréables mais peuvent attendre. Les retirer laisse 176 points, et les chances montent à 98 %.

**Étape 4, décider à la bonne réunion.** La revue retire les 34 points : c'est du contenu. Le comité est informé, et garde la date et le budget. Personne n'a fait d'heures supplémentaires.

**Étape 5, vérifier la règle 6.** Les points retirés représentent $34/210 \approx 16$ % de la liste. Elle vit, sans être bouleversée.

Une question reste : la vélocité de 40 vient de sept sprints seulement. Est-elle fiable ? C'est l'exercice 7.

# Pièges classiques

> **Piège classique** : garder les sprints et figer la liste.
>
> **Copie fautive.** « Nous sommes agiles : le contenu des douze sprints est fixé depuis janvier. »
>
> **Diagnostic.** C'est un plan fixe découpé en tranches. Les avis des utilisateurs arrivent, mais rien ne change.
>
> **Correction.** À chaque livraison, on mesure la part de la liste qui a bougé. Si elle est proche de 0 %, on demande pourquoi.

> **Piège n°2** : tenir deux tableaux d'avancement.
>
> **Copie fautive.** « Le logiciel est à 85 % », écrit dans le planning du comité.
>
> **Diagnostic.** Le même jour, l'équipe compte 280 points finis sur 490, soit 57 %. Deux tableaux, deux vérités.
>
> **Correction.** Un seul chiffre, calculé à partir des points finis.

> **Piège n°3** : compter les tâches presque finies.
>
> **Copie fautive.** « Cinq tâches sont à 90 %, donc on a fait quatre tâches et demie. »
>
> **Diagnostic.** Les derniers 10 % sont souvent les essais, là où les problèmes apparaissent.
>
> **Correction.** Finie : on compte tous les points. Pas finie : zéro.

> **Piège n°4** : promettre la moyenne.
>
> **Copie fautive.** « 40 points par sprint, 5 sprints : on promet 200 points. »
>
> **Diagnostic.** Une fois sur deux, l'équipe en finira moins.
>
> **Correction.** On retire une marge : 185 points pour 9 chances sur 10.

> **Piège n°5** : comparer la vélocité de deux équipes.
>
> **Copie fautive.** « L'équipe B fait 60 points, l'équipe A seulement 40 : B travaille mieux. »
>
> **Diagnostic.** Chaque équipe choisit la taille de ses points. C'est comme comparer des prix en euros et en dollars.
>
> **Correction.** On compare une équipe à elle-même, d'un sprint à l'autre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tenir la date ?

**Difficulté : 1/5**

Une équipe finit 30 points par sprint. Il reste 150 points, et 4 sprints avant la date promise.

1. Combien de points peut-elle finir avant la date ?
2. Combien de sprints faudrait-il pour tout finir ?
3. Citer les trois solutions possibles, avec un chiffre pour deux d'entre elles.

**Solution**

1. $30 \times 4 = 120$ points.

2. $150/30 = 5$ sprints : un de trop.

3. Retirer 30 points de la liste ; déplacer la date d'un sprint ; ajouter du monde. La troisième est la moins sûre : les nouveaux doivent d'abord apprendre, et l'équipe ralentit pour les aider.

![Exercice 1 : 150 points à faire, 120 faisables en 4 sprints, 150 en 5 sprints](img/hybrides-ex-sprints.svg)

**Sur le graphe.**

- **Barre bleue.** Il lui manque 30 points pour atteindre la barre orange.
- **Interprétation.** Même avec 5 sprints, les deux barres sont égales : il n'y a aucune marge. Un sprint un peu lent suffit à manquer la date.

## Exercice 2 — Quelle méthode pour quelle partie ?

**Difficulté : 2/5**

Le projet comprend six parties :

- **a.** le moule du capot, 90 k€ ;
- **b.** le logiciel du monnayeur, qui doit être certifié ;
- **c.** l'application pour téléphone ;
- **d.** le dossier réglementaire ;
- **e.** le lien avec un site de paiement, dont le fonctionnement change souvent ;
- **f.** les étiquettes des produits.

1. Pour chaque partie, répondre aux deux questions de la règle 1.
2. En déduire la méthode.
3. Que faire pour la partie **b** ?

**Solution**

1. et 2.

| Partie | Changer tard coûte… | Le besoin est… | Méthode |
|---|---|---|---|
| a, moule | cher : il faut recouper l'acier | connu | plan fixe |
| b, monnayeur | cher : nouvelle certification | flou au début | essayer, puis figer |
| c, application | peu | flou | agile |
| d, dossier | cher : il faut tout redéposer | connu, écrit dans les textes | plan fixe |
| e, paiement | peu | flou : il change | agile |
| f, étiquettes | peu | connu | au plus simple |

3. On fait quelques sprints avec un monnayeur d'essai, sans demander la certification. Quand le logiciel ne change presque plus, on le fige et on envoie le dossier.

Le schéma de la règle 1 montre la place des six parties.

## Exercice 3 — Annoncé ou prouvé ?

**Difficulté : 3/5**

Une partie logicielle a un budget de 100 k€ pour 200 points. À mi-parcours, le plan prévoyait 100 points finis. Le responsable annonce « 70 % d'avancement ». La liste montre 90 points finis et 50 points « presque finis ». On a dépensé 55 k€.

1. Calculer la valeur acquise et l'avancement prouvé.
2. D'où vient sans doute le chiffre de 70 % ?
3. Calculer l'indice de coût et l'indice de délai $SPI = EV/PV$, où $PV$ est la valeur du travail prévu.
4. Calculer le coût final prévu, si le rendement ne change pas.

**Solution**

1. $EV = 90/200 \times 100 = 45$ k€, soit 45 % d'avancement.

2. $(90 + 50)/200 = 70$ %. Le responsable a compté les tâches presque finies comme finies.

3. $CPI = 45/55 \approx 0{,}82$ et $SPI = 45/50 = 0{,}90$. La partie coûte trop cher et a du retard.

4. $100/0{,}82 \approx 122$ k€, donc 22 k€ de trop.

![Exercice 3 : 70 k€ annoncés, 45 k€ prouvés, 55 k€ dépensés](img/hybrides-ex-avancement.svg)

**Sur le graphe.**

- **Barre grise et barre orange.** Avec le chiffre annoncé, on croit avoir produit plus que l'on n'a dépensé.
- **Barre verte et barre orange.** Avec le chiffre prouvé, c'est l'inverse.
- **Interprétation.** Le même projet passe de « tout va bien » à « il faut agir ». Seule la façon de compter a changé.

## Exercice 4 — Qui décide ?

**Difficulté : 3/5**

Pour chaque situation, dire si la décision appartient à la revue de sprint, au comité de pilotage, ou aux deux. Justifier.

- **a.** Les utilisateurs veulent le paiement sans contact avant la carte de fidélité.
- **b.** Le client demande d'avancer la livraison 2 de trois semaines.
- **c.** Il faut retirer 20 points pour tenir la date promise.
- **d.** Il faut retirer le lecteur de billets, écrit dans le contrat.
- **e.** Un développeur propose de changer de base de données, sans effet sur les dates ni sur les coûts.
- **f.** Il faut une personne de plus pendant trois mois.

**Solution**

| Situation | Réunion | Pourquoi |
|---|---|---|
| a | revue | c'est l'ordre du contenu |
| b | comité, après l'avis de la revue | une date promise change ; l'équipe dit d'abord ce qui tiendrait |
| c | revue | du contenu, et la date ne bouge pas |
| d | comité, puis le client | le contrat change |
| e | revue, ou l'équipe seule | un choix technique sans effet sur le cadre |
| f | comité | c'est du budget |

**À retenir.** Les situations **c** et **d** se ressemblent : on retire quelque chose. La différence est la promesse. Tant que le contrat tient, l'équipe décide. Dès qu'une promesse change, le comité décide.

## Exercice 5 — Acheter de la sécurité

**Difficulté : 4/5**

Une équipe finit en moyenne 42 points par sprint, avec un écart type de 6. Il reste 168 points et 4 sprints.

1. Quelles sont ses chances de finir à temps ?
2. Calculer l'écart type du total sur 4 sprints.
3. Combien de points retirer pour avoir 95 % de chances ?
4. Le client propose au choix : retirer ces points, ou accorder un sprint de plus. Quelles seraient les chances avec 5 sprints et 168 points ?
5. Que choisir si un sprint coûte 40 k€ ?

**Solution**

1. $42 \times 4 = 168$ : exactement la moyenne, donc **une chance sur deux**.

2. $6 \times \sqrt{4} = 12$ points.

3. $B_{\max} = 168 - 1{,}645 \times 12 \approx 148$. Il faut retirer 20 points.

4. Moyenne : 210. Écart type : $6\sqrt{5} \approx 13{,}4$. Le travail est à $(210 - 168)/13{,}4 \approx 3{,}1$ écarts types sous la moyenne : les chances dépassent 99 %.

5. On demande au client ce que valent les 20 points pour lui. S'ils valent moins de 40 k€, on les retire, ou on les livre plus tard. Le sprint de plus apporte aussi 42 points de capacité, bien plus que nécessaire.

![Exercice 5 : la courbe des points finis en 4 sprints est centrée sur 168 ; la zone verte au-dessus de 148 points représente 95 % des cas](img/hybrides-ex-marge.svg)

**Sur le graphe.**

- **Trait rouge.** Il coupe la courbe en deux moitiés égales.
- **Zone verte.** Tous les cas où l'équipe finit au moins 148 points.
- **Interprétation.** Retirer 20 points, 12 % du travail, fait passer les chances de 50 à 95 %.

## Exercice 6 — Le fournisseur est en retard

**Difficulté : 4/5**

À la fin du sprint 8, le fournisseur de l'électronique annonce 12 semaines de retard. La livraison 3 est promise à la fin du sprint 12. Les essais finaux ont besoin de cette électronique. L'équipe a encore 3 sprints de travail possible sans elle, à 40 points par sprint.

Le service commercial estime qu'une livraison en retard fait perdre 150 k€ de ventes. Si l'application sort à l'heure, seules 40 % de ces ventes sont perdues. Préparer deux livraisons au lieu d'une coûte 30 k€.

1. Convertir le retard en sprints. Quand les essais finaux pourront-ils finir ?
2. Combien de points peut-on finir sans l'électronique ?
3. Comparer le coût de deux choix : tout décaler, ou couper la livraison en 3a (application) et 3b (machine).
4. Quelle réunion décide ? Que faut-il dire au client ?

**Solution**

1. $12/4 = 3$ sprints. Les essais finissent au sprint $12 + 3 = 15$.

2. $3 \times 40 = 120$ points. L'équipe n'est pas bloquée tout de suite.

3. Tout décaler : 150 k€. Couper : $30 + 0{,}4 \times 150 = 90$ k€. **Couper** fait gagner 60 k€.

4. Le comité, car une date promise change. La revue de sprint choisit ensuite ce qui entre dans 3a. Au client, on dit trois choses : l'application arrive à la date promise, la machine trois sprints plus tard, et voici comment on suit le fournisseur.

![Exercice 6 : l'application 3a sort à la fin du sprint 12 ; les pièces de la machine arrivent avec 3 sprints de retard, et les essais 3b finissent au sprint 15](img/hybrides-ex-livraison.svg)

**Sur le schéma.**

- **Barre orange.** Le retard touche seulement la machine.
- **Barre verte.** L'application respecte la date.
- **Interprétation.** On a pu couper parce que les deux parties sont séparées. Si l'application ne marchait que sur la vraie machine, il n'y aurait aucun choix.

## Exercice 7 — Peut-on croire la vélocité ? (exercice pivot : estimation)

**Difficulté : 5/5**

Les sept sprints de Valram ont fini 33, 45, 39, 40, 41, 35 et 47 points. Il reste 176 points et 5 sprints.

1. Calculer la moyenne $\bar{V}$ et l'écart type estimé $s$.
2. Calculer l'intervalle de confiance à 95 % de la vraie vélocité moyenne. Pour 7 mesures, la loi de Student donne $t = 2{,}447$.
3. L'exemple trouvait 98 % de chances, en supposant la moyenne de 40 exactement connue. Pourquoi est-ce trop optimiste ?
4. Pour prévoir $N$ sprints à partir de $n$ sprints mesurés, l'écart type devient $s\sqrt{N + N^2/n}$. Le calculer.
5. Combien d'écarts types séparent 176 de la moyenne prévue ? La loi de Student donne alors environ 92 %. Faut-il changer la décision de l'exemple ?

**Rappel.** [Estimation et tests](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : l'écart type estimé divise par $n - 1$, et l'intervalle de confiance d'une moyenne est $\bar{V} \pm t\,s/\sqrt{n}$.

**Solution**

1. $\bar{V} = 280/7 = 40$. Les écarts valent $-7$, 5, $-1$, 0, 1, $-5$ et 7, et la somme de leurs carrés vaut 150. Donc $s = \sqrt{150/6} = 5$.

2. La marge vaut $2{,}447 \times 5/\sqrt{7} \approx 4{,}6$. L'intervalle est $[35{,}4\,;\,44{,}6]$.

3. La vraie moyenne pourrait être 36. Sur 5 sprints, cela ferait 180 points au lieu de 200. L'exemple comptait le hasard des prochains sprints, pas notre ignorance de la moyenne.

4. $5 \times \sqrt{5 + 25/7} \approx 14{,}6$ points, au lieu de 11,2.

5. $(200 - 176)/14{,}6 \approx 1{,}64$. Avec 92 %, la date reste bien défendue : **on garde la décision**. On dit plutôt « 9 chances sur 10 » que « 98 % ».

Ce programme compare les deux calculs. Il simule la loi de Student, absente de la bibliothèque standard :

```python run
import random
from math import sqrt
from statistics import NormalDist, mean, stdev

random.seed(1)
velocities = [33, 45, 39, 40, 41, 35, 47]
BACKLOG, SPRINTS = 176, 5
n, v, s = len(velocities), mean(velocities), stdev(velocities)

simple = NormalDist(v * SPRINTS, s * sqrt(SPRINTS))
gap = (v * SPRINTS - BACKLOG) / (s * sqrt(SPRINTS + SPRINTS ** 2 / n))


def student(degrees):
    """Une valeur tirée selon la loi de Student."""
    squares = sum(random.gauss(0, 1) ** 2 for _ in range(degrees))
    return random.gauss(0, 1) / sqrt(squares / degrees)


TRIALS = 100000
ok = sum(student(n - 1) < gap for _ in range(TRIALS))
print(f"moyenne {v:.0f}, écart type {s:.0f}")
print(f"moyenne supposée connue : {100 * (1 - simple.cdf(BACKLOG)):.0f} %")
print(f"moyenne estimée : environ {100 * ok / TRIALS:.0f} %")
```

![Exercice 7 : sept sprints entre 33 et 47 points, moyenne de 40, intervalle de confiance de 35,4 à 44,6](img/hybrides-ex-intervalle.svg)

**Sur le graphe.**

- **Points orange.** Les mesures. Quatre sur sept sont hors de la bande, et c'est normal.
- **Bande bleue.** Elle parle de la moyenne, pas des sprints un par un.
- **Interprétation.** Avec sept mesures, on connaît la vitesse à 5 points près. Au bout de vingt sprints, la bande serait environ deux fois plus étroite.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un changement tardif coûte cher, et le besoin est bien connu. Quelle méthode choisir ?
2. Il reste 90 points, 3 sprints et une vélocité de 25. Combien de points manque-t-il ?
3. Une tâche de 8 points est finie à 95 %. Combien de points compte-t-on ?
4. Le client veut changer la date de livraison. Quelle réunion décide ?
5. Le travail restant est exactement égal à la vélocité fois le nombre de sprints. Quelles sont les chances de finir à temps ?

**Solution**

1. **Un plan fixe.** À revoir : [Règle 1](#regle-1-choisir-la-methode-pour-chaque-partie).
2. **15 points.** $90 - 25 \times 3 = 15$. À revoir : [Règle 3](#regle-3-traduire-les-dates-en-points).
3. **Zéro.** Elle n'est pas finie. À revoir : [Règle 5](#regle-5-mesurer-tout-le-projet-avec-la-meme-unite).
4. **Le comité de pilotage**, après l'avis de l'équipe. À revoir : [Règle 2](#regle-2-separer-deux-reunions).
5. **Environ une sur deux.** À revoir : [Règle 4](#regle-4-garder-une-marge-car-la-velocite-varie).

## L'essentiel

- Plan fixe pour ce qui coûte cher à changer, agile pour ce que l'on découvre en chemin.
- Le comité décide des dates et du budget. La revue de sprint décide du contenu.
- Une date se traduit en points :
  - $\boldsymbol{F = V \times N}$
- On garde une marge, car la vélocité varie :
  - $\boldsymbol{B_{\max} = N V - z\,\sigma\sqrt{N}}$
- Un seul tableau pour tout le projet, où seul le travail fini compte :
  - $\boldsymbol{EV = \dfrac{\text{points finis}}{\text{points prévus}} \times \text{budget}}$
- Si la liste de travail ne change jamais, l'agile ne sert à rien.
- Image mentale : le mariage. La salle et la date sont réservées, le plan de table change jusqu'au dernier moment.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir une méthode | coût d'un changement tardif + clarté du besoin | Règle 1 |
| Savoir qui décide | une promesse change : comité ; sinon : revue de sprint | Règle 2, exercice 4 |
| Savoir si la date tient | vélocité × sprints restants, comparé aux points restants | Règle 3 |
| Promettre avec 9 chances sur 10 | moyenne − 1,28 × écart type × racine du nombre de sprints | Règle 4 |
| Avancement d'une partie agile | points finis ÷ points prévus × budget | Règle 5 |
| Indice de tout le projet | additionner les EV, additionner les AC, diviser | Règle 5 |
| Vérifier que l'agile est réel | part de la liste changée à chaque livraison | Règle 6 |
| Réagir à un retard de fournisseur | livrer d'abord ce qui n'en dépend pas | Exercice 6 |
| Juger une vélocité | intervalle de confiance sur les sprints mesurés | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ken Schwaber et Jeff Sutherland, *Le Guide Scrum*, 2020 (PDF)](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-French.pdf) : sprint, revue de sprint, liste de travail, définition du travail fini.
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014 (PDF)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : variance d'une somme, loi normale, loi de Student.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : gestion de projet hybride, agile et prédictif (YouTube)](https://www.youtube.com/results?search_query=gestion+de+projet+hybride+agile+predictif)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
