---
id: Timmy-MAT-3EM-STAT-001
titre: "Statistiques : moyenne, médiane, étendue"
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, statistiques, moyenne, médiane, étendue, fréquence, grandeurs SI, contrôle qualité]
ordre: 8
resume: Dans une entreprise de dix personnes, le salaire moyen est de 2 500 euros. Pourtant, neuf salariés sur dix gagnent moins. Personne n'a menti, mais quelqu'un a choisi le nombre qui l'arrange. Ce cours apprend à résumer une liste de nombres, et surtout à ne pas se faire avoir par un résumé.
---

> **Fil rouge 4 (données et hasard)** · **Point de départ du fil** · **Vient de** : [fractions](02-nombres-rationnels-calcul-fractionnaire.md), [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md) · **Sert à** : [probabilités](09-probabilites-fluctuation.md), [mesures et incertitudes](../physique-chimie-3eme/10-mesures-incertitudes-ordres-grandeur.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · organisation et gestion de données : effectifs, fréquences, moyenne, médiane, étendue, histogrammes pour des classes de même amplitude

**À la fin de ce cours, vous saurez :**

- calculer une moyenne et une étendue (exercices 1 et 3) ;
- utiliser des effectifs et des fréquences (exercice 2) ;
- trouver une médiane et la comparer à la moyenne (exercice 4) ;
- lire un histogramme et repérer un graphique trompeur (exercices 5 et 6) ;
- éviter un piège de comparaison (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La moyenne : partager à égalité

Trois amis ont 2, 3 et 7 bonbons. Ils mettent tout en commun, puis partagent : $12 \div 3 = 4$ bonbons chacun. La **moyenne** est 4.

Remarquez que personne n'avait 4 bonbons au départ. La moyenne n'est pas forcément une valeur de la liste.

![Trois piles de 2, 3 et 7 bonbons ; après partage, trois piles de 4](img/donnees-partage.svg)

**Sur le schéma.**

- **À gauche.** Les piles de départ.
- **À droite.** Les piles après le partage.
- **Interprétation.** Ce qui dépasse la moyenne remplit exactement ce qui manque.

::: facile
2 + 3 + 7 = 12 bonbons.
12 divisé par 3 amis, cela fait 4.
La moyenne est 4 bonbons.
:::

## La médiane : la valeur du milieu

On range les valeurs de la plus petite à la plus grande. La **médiane** coupe la liste en deux groupes de même taille : la moitié des valeurs est en dessous, l'autre moitié au-dessus.

- **Nombre impair de valeurs.** C'est celle du milieu.
- **Nombre pair de valeurs.** On prend le milieu entre les deux valeurs centrales.

::: facile
On range les nombres : 2, 3, 7.
Le nombre du milieu est 3.
La médiane est 3.
:::

## L'étendue : du plus petit au plus grand

L'**étendue** est la différence entre la plus grande et la plus petite valeur. Elle dit si les valeurs sont serrées ou dispersées. Deux villes peuvent avoir 15 °C de moyenne sur l'année : l'une varie de 10 à 20 °C, l'autre de −10 à 35 °C. On ne s'y habille pas pareil !

::: facile
Le plus grand : 7. Le plus petit : 2.
7 − 2 = 5.
L'étendue est 5.
:::

# Les formules

## Moyenne et fréquence

$$\text{moyenne} = \frac{\text{somme des valeurs}}{\text{effectif total}}$$

L'**effectif** compte combien de fois une valeur apparaît. La **fréquence** est la part de cette valeur dans le total :

$$\text{fréquence} = \frac{\text{effectif}}{\text{effectif total}}$$

On l'écrit en fraction, en décimal ou en pourcentage. La somme de toutes les fréquences vaut 1, soit 100 %.

## Moyenne avec effectifs ou coefficients

Quand une valeur revient plusieurs fois, on la multiplie par son effectif.

**Ce que cela représente.**

- **Données.** Dans une classe, 10 élèves ont 1 frère ou sœur, 6 en ont 2, 4 en ont 3.
- **Résultat.** $(10 \times 1 + 6 \times 2 + 4 \times 3) \div 20 = 34 \div 20 = 1{,}7$.
- **Interprétation.** Le résultat est plus près de 1, car c'est la valeur la plus fréquente.

::: demonstration Pourquoi on multiplie par les effectifs

**Données.** Une valeur $u$ apparaît $m$ fois, une valeur $v$ apparaît $n$ fois. Il n'y a pas d'autre valeur.

**On cherche.** La moyenne de toute la liste.

**Raisonnement.** Démonstration directe : on écrit la liste complète, puis on regroupe.

**Étape 1, compter.** La liste contient $m + n$ valeurs.

**Étape 2, additionner.** Ajouter $m$ fois le nombre $u$, c'est calculer $m \times u$. De même, les autres valeurs donnent $n \times v$.

**Étape 3, diviser.** On divise la somme par le nombre de valeurs :

$$\text{moyenne} = \frac{m \times u + n \times v}{m + n}$$

**Conclusion.** Chaque valeur compte autant de fois qu'elle apparaît. La moyenne a la même unité que les valeurs : des euros, des minutes ou des degrés.

**Source.** [Ministère de l'Éducation nationale, *Interpréter, représenter et traiter des données*, ressource de mathématiques du cycle 4, pages 5 et 6](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitre564036pdf-77637.pdf) : la moyenne pondérée et ses reformulations.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    F["Fractions<br/>chapitre 2"] --> S["Statistiques<br/>ce cours"]
    P["Pourcentages<br/>chapitre 1"] --> S
    S --> H["Probabilités<br/>chapitre 9"]
    S --> M["Mesures<br/>physique-chimie, chapitre 10"]
```

- **Avant.** Une fréquence est une [fraction](02-nombres-rationnels-calcul-fractionnaire.md) d'un total.
- **Après.** Quand on répète une expérience, les fréquences se rapprochent des [probabilités](09-probabilites-fluctuation.md).

# Exemple travaillé

**La situation.** Une petite entreprise emploie dix personnes. Voici les salaires mensuels en euros : 1 500 ; 1 500 ; 1 600 ; 1 600 ; 1 700 ; 1 800 ; 1 900 ; 2 000 ; 2 400 ; 9 000. L'annonce d'embauche dit : « salaire moyen, 2 500 € ». Que faut-il en penser ?

**Étape 1, la moyenne.** La somme vaut 25 000 €. $25\,000 \div 10 = 2\,500$ €. L'annonce dit vrai.

**Étape 2, la médiane.** Il y a 10 valeurs, déjà rangées. Les deux du milieu sont la 5e et la 6e : 1 700 et 1 800. La médiane est 1 750 €.

**Étape 3, l'étendue.** $9\,000 - 1\,500 = 7\,500$ €.

**Étape 4, comprendre.** Neuf personnes sur dix gagnent **moins** que la moyenne. Un seul salaire, celui du patron, la tire vers le haut.

**Étape 5, tester.** Si ce salaire passait à 19 000 €, la moyenne monterait à 3 500 €. La médiane resterait à 1 750 €.

**Étape 6, conclure.** Pour savoir ce que gagne une personne « au milieu », la médiane est plus honnête. Pour savoir combien l'entreprise dépense, la moyenne est utile.

![Dix salaires rangés : neuf petites barres et une très grande ; la moyenne passe au-dessus des neuf premières](img/donnees-salaires.svg)

**Sur le graphique.**

- **Ligne rouge.** La moyenne, 2 500 €.
- **Ligne verte.** La médiane, 1 750 €.
- **Interprétation.** Un grand écart entre les deux signale quelques valeurs très différentes des autres.

```python run
from statistics import mean, median

salaries = [1500, 1500, 1600, 1600, 1700, 1800, 1900, 2000, 2400, 9000]
for boss in (9000, 19000):
    data = salaries[:-1] + [boss]
    print(f"patron {boss} € : moyenne {mean(data):.0f} €,",
          f"médiane {median(data):.0f} €")
below = sum(1 for value in salaries if value < mean(salaries))
print("salariés sous la moyenne :", below, "sur", len(salaries))
```

# Pièges classiques

> **Piège classique** : chercher la médiane sans ranger.
>
> **Copie fautive.** « Dans 7 ; 2 ; 3, la médiane est 2. »
>
> **Diagnostic.** On a pris la valeur écrite au milieu.
>
> **Correction.** On range d'abord : 2 ; 3 ; 7. La médiane est 3.

> **Piège n°2** : oublier les effectifs.
>
> **Copie fautive.** « La moyenne de 1, 2 et 3 frères et sœurs est 2. »
>
> **Diagnostic.** On a compté chaque valeur une seule fois.
>
> **Correction.** On multiplie par les effectifs : on trouve 1,7.

> **Piège n°3** : croire que la moitié des gens est au-dessus de la moyenne.
>
> **Copie fautive.** « La moyenne est 2 500 €, donc un salarié sur deux gagne plus. »
>
> **Diagnostic.** C'est la définition de la **médiane**.
>
> **Correction.** Ici, un seul salarié sur dix dépasse la moyenne.

> **Piège n°4** : faire la moyenne de deux moyennes.
>
> **Copie fautive.** « 10 élèves ont 12 de moyenne, 30 élèves ont 8 : ensemble, 10. »
>
> **Diagnostic.** Les groupes n'ont pas la même taille.
>
> **Correction.** $(10 \times 12 + 30 \times 8) \div 40 = 9$.

> **Piège n°5** : ignorer l'axe d'un graphique.
>
> **Copie fautive.** « La barre est deux fois plus haute, donc c'est deux fois plus. »
>
> **Diagnostic.** L'axe ne commence peut-être pas à zéro.
>
> **Correction.** On lit les nombres avant de regarder les barres.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une semaine de sommeil

**Difficulté : 1/5**

**Énoncé.** Sami a dormi 8 h, 7 h, 9 h, 6 h, 8 h, 10 h et 8 h.

1. Calculez la moyenne.
2. Trouvez la médiane et l'étendue.

**Solution**

1. $56 \div 7 = 8$ h.
2. On range : 6 ; 7 ; 8 ; **8** ; 8 ; 9 ; 10. La médiane est 8 h. L'étendue est $10 - 6 = 4$ h.

## Exercice 2 — Combien de livres ?

**Difficulté : 2/5**

**Énoncé.** On demande à 40 élèves combien de livres ils ont lus cet été.

| Nombre de livres | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Nombre d'élèves | 6 | 10 | 12 | 8 | 4 |

1. Vérifiez l'effectif total.
2. Quelle est la fréquence des élèves qui ont lu 2 livres ?
3. Quel pourcentage des élèves a lu au moins 2 livres ?
4. Calculez la moyenne.
5. Trouvez la médiane.

**Solution**

1. $6 + 10 + 12 + 8 + 4 = 40$.
2. $12 \div 40 = 0{,}30$, soit 30 %.
3. $12 + 8 + 4 = 24$ élèves : $24 \div 40 = 60$ %.
4. $(0 + 10 + 24 + 24 + 16) \div 40 = 74 \div 40 = 1{,}85$ livre.
5. Il faut la 20e et la 21e valeur. Les 16 premiers élèves ont lu 0 ou 1 livre, les 12 suivants en ont lu 2. La médiane est **2**.

## Exercice 3 — La note qui compte triple

**Difficulté : 3/5**

**Énoncé.** Inès a eu 14 au contrôle (coefficient 3), 12 aux interrogations (coefficient 2) et 16 en participation (coefficient 1).

1. Calculez sa moyenne avec les coefficients.
2. Calculez la moyenne sans les coefficients. Pourquoi est-elle différente ?
3. Quelle note aurait-il fallu au contrôle pour avoir 15 ?

**Solution**

1. $(14 \times 3 + 12 \times 2 + 16 \times 1) \div 6 = 82 \div 6 \approx 13{,}7$.
2. $42 \div 3 = 14$. Sans les coefficients, le 16 compte autant que le contrôle.
3. Le total doit valoir $15 \times 6 = 90$. Les deux autres notes apportent 40. Il manque 50, soit $50 \div 3 \approx 16{,}7$.

## Exercice 4 — Le bus du matin

**Difficulté : 3/5**

**Énoncé.** Pendant 8 jours, un élève note la durée de son trajet en minutes : 13 ; 11 ; 16 ; 12 ; 15 ; 12 ; 18 ; 14.

1. Calculez la médiane et la moyenne.
2. Le neuvième jour, le bus tombe en panne : 63 minutes. Recalculez les deux.
3. Laquelle décrit le mieux un trajet ordinaire ?
4. Pour arriver à l'heure presque tous les jours, laquelle des deux utiliseriez-vous ?

**Solution**

1. On range : 11 ; 12 ; 12 ; 13 ; 14 ; 15 ; 16 ; 18. La médiane est 13,5 min. La moyenne est $111 \div 8 \approx 13{,}9$ min.
2. La médiane devient la 5e valeur : **14 min**. La moyenne devient $174 \div 9 \approx 19{,}3$ min.
3. La **médiane** : elle a à peine bougé. Tous les trajets ordinaires durent moins de 19,3 min.
4. **Aucune** : avec la médiane, on serait en retard un jour sur deux. On regarde plutôt les grandes valeurs, et l'on prévoit environ 18 minutes.

## Exercice 5 — Du temps devant un écran

**Difficulté : 3/5**

**Énoncé.** On interroge 60 élèves sur leur temps d'écran quotidien, en heures.

| Durée | de 0 à 1 h | de 1 à 2 h | de 2 à 3 h | de 3 à 4 h |
|---|---|---|---|---|
| Effectif | 10 | 18 | 20 | 12 |

1. Dessinez l'histogramme : une barre par classe, collées les unes aux autres.
2. On ne connaît pas les durées exactes. On remplace chacune par le milieu de sa classe. Estimez la moyenne.
3. Quel pourcentage des élèves dépasse 2 h ?
4. Dans quelle classe se trouve la médiane ?

**Solution**

1. Quatre barres de même largeur, de hauteurs 10, 18, 20 et 12.
2. $(10 \times 0{,}5 + 18 \times 1{,}5 + 20 \times 2{,}5 + 12 \times 3{,}5) \div 60 = 124 \div 60 \approx 2{,}1$ h, soit environ 2 h 04 min.
3. $32 \div 60 \approx 53$ %.
4. On cherche la 30e et la 31e valeur. Les deux premières classes contiennent 28 élèves. La médiane est donc **entre 2 et 3 h**.

## Exercice 6 — Le graphique qui exagère

**Difficulté : 4/5**

**Énoncé.** Une marque affiche deux barres : « Notre batterie dure trois fois plus longtemps ! » La barre du concurrent monte à 50 heures, la sienne à 52 heures. L'axe vertical commence à 49.

1. Mesurez la hauteur des deux barres, en unités de l'axe. Quel est le rapport ?
2. Calculez la vraie augmentation, en pourcentage.
3. Le test a porté sur 4 batteries de chaque marque. Marque : 44, 50, 54 et 60 h. Concurrent : 49, 50, 50 et 51 h. Calculez les moyennes, les étendues et les médianes.
4. Vous partez en randonnée pour 48 heures, sans prise de courant. Quelle batterie choisir ?

**Solution**

1. $52 - 49 = 3$ et $50 - 49 = 1$. Le rapport est 3 : c'est le « trois fois » de la publicité.
2. $2 \div 50 = 4$ %. La batterie dure **4 % de plus**.
3. Marque : moyenne 52, étendue 16, médiane 52. Concurrent : moyenne 50, étendue 2, médiane 50.
4. Celle du **concurrent** : ses quatre batteries ont dépassé 48 h. Une de celles de la marque s'est arrêtée à 44 h. La régularité compte plus ici que la moyenne. Avec quatre essais seulement, on reste prudent.

![Deux graphiques des mêmes nombres : avec un axe qui part de 49, l'écart semble énorme ; avec un axe qui part de 0, il est à peine visible](img/donnees-axe.svg)

**Sur le schéma.**

- **À gauche.** L'axe commence à 49.
- **À droite.** L'axe commence à 0.
- **Interprétation.** Les nombres sont les mêmes. Seul le dessin a changé.

## Exercice 7 — Meilleure partout, moins bonne au total ? (exercice pivot : données)

**Difficulté : 5/5**

**Rappel.** Un pourcentage est une part d'un total : 9 réussites sur 10 tirs font 90 %. Voir [proportionnalité et pourcentages](01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Énoncé.** Léa et Noé jouent au basket. Voici leurs tirs de la saison.

| | Tirs de près | Tirs de loin |
|---|---|---|
| Léa | 9 réussis sur 10 | 30 réussis sur 90 |
| Noé | 72 réussis sur 90 | 3 réussis sur 10 |

1. Calculez le taux de réussite de chacun, de près puis de loin. Qui est meilleur ?
2. Calculez le taux de réussite global de chacun. Qui semble meilleur ?
3. Expliquez cette contradiction.
4. Il reste une seconde, et le tir se fait de loin. À qui donner le ballon ?
5. On imagine que chacun tire 50 fois de près et 50 fois de loin, avec les mêmes taux. Quels seraient leurs taux globaux ?
6. Un hôpital a un taux de guérison plus faible qu'un autre. Quelle question faut-il poser avant de conclure ?

**Solution**

1. De près : Léa 90 %, Noé 80 %. De loin : Léa environ 33 %, Noé 30 %. **Léa** est meilleure dans les deux cas.

2. Léa : $39 \div 100 = 39$ %. Noé : $75 \div 100 = 75$ %. **Noé** semble bien meilleur.

3. Ils n'ont pas tiré du même endroit. Léa a tenté 90 tirs difficiles, Noé 90 tirs faciles. Le taux global compare surtout la **difficulté** de leurs tirs.

4. À **Léa** : de loin, elle réussit un peu plus souvent.

5. Léa : 45 + 16,7, soit environ 62 %. Noé : 40 + 15, soit 55 %. À conditions égales, Léa repasse devant.

6. « Reçoit-il des malades plus graves ? » Un hôpital spécialisé dans les cas difficiles peut soigner mieux et afficher un taux plus faible. On compare les malades de même gravité.

![Léa est devant de près et de loin, mais Noé est devant au total](img/donnees-tireurs.svg)

**Sur le graphique.**

- **De près, de loin.** La barre de Léa est la plus haute.
- **Au total.** Celle de Noé la dépasse largement.
- **Interprétation.** Le total mélange deux situations qui n'ont pas le même poids chez chacun.

```python run
shots = {"Léa": {"près": (9, 10), "loin": (30, 90)},
         "Noé": {"près": (72, 90), "loin": (3, 10)}}

for player, zones in shots.items():
    rates = [made / tried for made, tried in zones.values()]
    total = sum(made for made, _ in zones.values())
    attempts = sum(tried for _, tried in zones.values())
    print(f"{player} : près {rates[0]:.0%}, loin {rates[1]:.0%},"
          .replace("%", " %"), f"total {total / attempts * 100:.0f} %,",
          f"à conditions égales {sum(rates) / 2 * 100:.0f} %")
```

**La leçon.** Un seul nombre résume, donc il cache. Avant de comparer deux totaux, on vérifie qu'ils mélangent les mêmes choses dans les mêmes proportions.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle est la moyenne de 5, 9 et 10 ?
2. Quelle est la médiane de 8 ; 3 ; 12 ; 5 ?
3. Dans une classe de 25 élèves, 10 viennent à vélo. Quelle est la fréquence en pourcentage ?
4. Pourquoi la moyenne et la médiane peuvent-elles être très différentes ?
5. Cette question vient du chapitre 7. Avec $f(x) = 4x - 3$, quelle est l'image de 2 ?

**Solution**

1. **8**, car $24 \div 3 = 8$. À revoir : [La moyenne : partager à égalité](#la-moyenne-partager-a-egalite).
2. **6,5** : on range 3 ; 5 ; 8 ; 12, puis on prend le milieu de 5 et 8. À revoir : [La médiane : la valeur du milieu](#la-mediane-la-valeur-du-milieu).
3. **40 %.** À revoir : [Moyenne et fréquence](#moyenne-et-frequence).
4. **Quelques valeurs très grandes ou très petites** déplacent la moyenne, presque pas la médiane. À revoir : [l'exemple travaillé](#exemple-travaille).
5. **5.** À revoir : [fonctions affines](07-fonctions-affines.md).

## L'essentiel

- La moyenne partage le total à égalité.
- La médiane est au milieu de la liste **rangée**.
- L'étendue mesure la dispersion : le plus grand moins le plus petit.
- Une fréquence est une part du total. Toutes ensemble, elles font 100 %.
- Une valeur extrême tire la moyenne, mais presque pas la médiane.
- Avant de comparer, on regarde les effectifs, l'axe du graphique et ce que l'on mélange.
- Image mentale : des piles de bonbons que l'on remet à la même hauteur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une moyenne | somme ÷ effectif total | Exercice 1 |
| Utiliser des effectifs | multiplier avant d'additionner | Exercice 2 |
| Tenir compte des coefficients | diviser par leur somme | Exercice 3 |
| Trouver une médiane | ranger, puis prendre le milieu | Exercice 4 |
| Estimer avec des classes | milieu de chaque classe | Exercice 5 |
| Vérifier un graphique | lire le début de l'axe | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Interpréter, représenter et traiter des données*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitre564036pdf-77637.pdf) : moyenne, médiane, étendue, regroupement en classes.

## Vidéos et liens

- [Vidéo — Yvan Monka : calculer une moyenne, une médiane, une étendue](https://youtu.be/aO3pb-FEsbk)
- [Vidéo — Hedacademy : moyenne, médiane et étendue](https://youtu.be/wUsl0Yj84gM)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
