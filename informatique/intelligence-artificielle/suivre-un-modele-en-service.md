---
id: Timmy-INF-IAR-MLOP-003
titre: Suivre un modèle en service, quand le monde change sans prévenir
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, apprentissage automatique, dérive, surveillance, déploiement, reproductibilité]
metiers: [Développement avec l'IA, Applications métier, Méthodes]
ordre: 3
resume: Le modèle marchait très bien en janvier. En juin, il se trompe une fois sur trois, et aucun voyant ne s'est allumé. Le code n'a pas bougé, le monde a changé. Ce cours apprend à mesurer ce changement, à retrouver comment un modèle a été fabriqué, à le remplacer sans risque, et à savoir combien de cas vérifier avant de s'inquiéter.
---

> **Fil rouge Intelligence artificielle** · **Vient de** : [apprendre par l'exemple](apprendre-par-l-exemple.md), [réseaux de neurones](reseaux-de-neurones.md), [intégration et déploiement continus](../architecture/integration-deploiement-continus.md) · **Sert à** : [réagir à un incident](../securite/reagir-a-un-incident.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Admin.08 « Techniques d'intelligence artificielle » : « Sensibilisation au passage à l'échelle des techniques et algorithmes », complément sur la surveillance d'un modèle, qui n'est pas nommée dans ce programme

**À la fin de ce cours, vous saurez :**

- dire ce qui a changé quand un modèle se dégrade (exercice 1) ;
- mesurer une dérive des données (exercices 2 et 3) ;
- éviter qu'un modèle fausse ses propres données (exercice 4) ;
- remplacer un modèle sans risque, au bon moment (exercices 5 et 6) ;
- calculer combien de cas vérifier (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le vieux plan de la ville

Vous avez un plan de 2010. Il est propre, bien plié, sans une tache. Pourtant, il vous envoie dans une rue devenue piétonne. Le plan n'est pas abîmé : la ville a changé.

Un modèle est un plan du passé. Il décrit le monde des exemples qui l'ont formé. Quand le monde s'en éloigne, on parle de **dérive**. Le programme ne plante pas. Il répond, avec la même assurance, et se trompe.

::: facile
Le plan est propre, mais la ville a changé.
Un modèle vieillit pareil.
Il répond toujours, mais il se trompe.
:::

## Deux dérives différentes

- **Les entrées changent.** Un nouveau fournisseur livre des pièces plus épaisses. Le modèle n'en a jamais vu.
- **La règle change.** Les mêmes pièces arrivent, et le client accepte maintenant des rayures qu'il refusait.

On voit la première tout de suite, en regardant les entrées. La seconde demande de connaître la vraie réponse, parfois des semaines plus tard.

![Répartition des températures du four à l'entraînement et ce mois-ci ; la seconde a glissé vers le chaud](img/mlop-derive.svg)

**Sur le schéma.**

- **Barres bleues.** Les températures vues pendant l'entraînement.
- **Barres orange.** Celles de ce mois-ci.
- **Interprétation.** Le four travaille plus chaud. Le modèle entre en terrain mal connu.

::: facile
Cas 1 : les entrées changent.
Cas 2 : la bonne réponse change.
Le 1er se voit vite, le 2e plus tard.
:::

## La recette, le four et les ingrédients

Un gâteau est raté. Pour comprendre, il faut la recette, les ingrédients et la température du four. S'il manque une seule information, on ne peut pas le refaire.

Pour un modèle, on garde donc **trois choses ensemble** : le code, les données et les réglages. Avec elles, on refabrique le même modèle, et l'on sait ce qui a changé.

::: facile
Le code est la recette.
Les données sont les ingrédients.
Les réglages sont la température du four.
On garde les 3.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Dérive des données | les entrées ne ressemblent plus aux exemples | four plus chaud |
| Dérive de la règle | la bonne réponse a changé | client plus tolérant |
| Référence | la répartition au moment de l'entraînement | 25 % par classe |
| Registre de modèles | la liste des versions, avec leur origine | v7, données de mars |
| Déploiement en ombre | le nouveau modèle répond, sans être écouté | deux semaines d'essai |
| Retour arrière | remettre la version précédente | en une minute |

::: facile
Dérive : le monde change.
Ombre : le nouveau modèle s'entraîne sans décider.
Retour arrière : on remet l'ancien.
:::

# Les règles et les outils

## Mesurer une dérive

On coupe une variable en classes. On compare la part $r_i$ de chaque classe à l'entraînement et la part $a_i$ aujourd'hui. L'**indice de stabilité** résume l'écart :

$$I = \sum_i (a_i - r_i)\,\ln\frac{a_i}{r_i}$$

- Chaque terme est positif ou nul : si $a_i > r_i$, les deux facteurs sont positifs. Sinon, ils sont tous deux négatifs.
- $I = 0$ quand rien n'a bougé.
- Repères courants : sous 0,1, tout va bien. De 0,1 à 0,25, on regarde. Au-delà, on agit. Ce sont des habitudes, et non des lois.

Une classe vide donnerait un logarithme infini. On met au moins une petite part, 0,1 % par exemple.

## Surveiller quatre étages

| Étage | Question | Délai |
|---|---|---|
| Service | répond-il, et vite ? | secondes |
| Entrées | ressemblent-elles aux exemples ? | heures |
| Sorties | alerte-t-il plus que d'habitude ? | heures |
| Vérité | avait-il raison ? | jours ou semaines |

Les trois premiers préviennent. Le quatrième seul prouve.

## Remplacer sans risque

1. **Refabriquer** le modèle avec un seul programme, à partir du code, des données et des réglages notés.
2. **Comparer** au modèle en place, sur les mêmes cas récents.
3. **Mettre en ombre** : il répond, on note, personne ne l'écoute.
4. **Ouvrir un peu** : 5 % des cas, puis 50 %, puis tous.
5. **Garder l'ancien** prêt à revenir.

Pour les usages dits à haut risque, le règlement européen sur l'intelligence artificielle (2024/1689) demande notamment des journaux et une surveillance humaine. Garder cette trace dès le premier jour coûte peu.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Apprendre par l'exemple<br/>(BAC+3)"] --> C["Suivre un modèle<br/>en service (BAC+3)"]
    B["Déploiement continu<br/>(BAC+3)"] --> C
    C --> D["Réagir à un incident<br/>(BAC+3)"]
```

# Exemple travaillé

**Un four, un modèle, un doute.** Un modèle prévoit les pièces à retoucher d'après la température du four. À l'entraînement, chaque classe de température contenait 25 % des pièces. Ce mois-ci, on trouve 10, 20, 30 et 40 %.

**Étape 1, les termes.**

| Classe | Avant $r$ | Maintenant $a$ | $(a - r)\ln(a/r)$ |
|---|---|---|---|
| froid | 0,25 | 0,10 | 0,137 |
| tiède | 0,25 | 0,20 | 0,011 |
| chaud | 0,25 | 0,30 | 0,009 |
| très chaud | 0,25 | 0,40 | 0,070 |

**Étape 2, la somme.** $I \approx 0{,}228$. On est dans la zone « on regarde ».

**Étape 3, chercher la cause.** L'atelier a changé de brûleur le 3 du mois. La dérive est réelle et durable.

**Étape 4, demander la vérité.** On contrôle à la main 100 pièces de la classe « très chaud ». Le modèle se trompe sur 18, contre 8 avant.

**Étape 5, décider.** On ajoute les pièces du mois aux exemples, on refabrique, on met en ombre deux semaines. En attendant, un opérateur vérifie les pièces très chaudes.

```python run
from math import log


def stability(reference, current):
    """Sum of (a - r) ln(a / r) over the classes."""
    total = 0
    for r, a in zip(reference, current):
        a, r = max(a, 0.001), max(r, 0.001)
        total += (a - r) * log(a / r)
    return total


REFERENCE = [0.25, 0.25, 0.25, 0.25]
MONTHS = {
    "février": [0.24, 0.26, 0.25, 0.25],
    "avril": [0.18, 0.24, 0.28, 0.30],
    "juin": [0.10, 0.20, 0.30, 0.40],
    "août": [0.02, 0.08, 0.30, 0.60],
}
for month, shares in MONTHS.items():
    index = stability(REFERENCE, shares)
    if index < 0.1:
        verdict = "stable"
    elif index < 0.25:
        verdict = "à regarder"
    else:
        verdict = "agir"
    print(f"{month} : {index:.3f}, {verdict}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : surveiller le serveur et oublier le modèle. **Copie fautive :** « Il répond en 20 ms, tout est vert. » **Diagnostic :** il répond vite, et faux. **Correction :** suivre aussi les entrées, les sorties et la vérité.

> **Piège n°2** : réentraîner sans regarder. **Copie fautive :** « Il dérive, donc on relance sur les données du mois. » **Diagnostic :** un capteur était en panne, et le modèle apprend ses erreurs. **Correction :** chercher la cause d'abord.

> **Piège n°3** : écraser l'ancien modèle. **Copie fautive :** « modele_final_v2_bon.bin. » **Diagnostic :** plus de retour possible, et personne ne sait d'où il vient. **Correction :** un registre, avec un numéro et une origine.

> **Piège n°4** : croire qu'une dérive des entrées prouve une erreur. **Copie fautive :** « L'indice vaut 0,3, le modèle est mort. » **Diagnostic :** il se débrouille peut-être très bien. **Correction :** l'indice déclenche une vérification, et la vérité tranche.

> **Piège n°5** : calculer une variable de deux façons. **Copie fautive :** « En moyenne sur une heure à l'entraînement, sur une minute en service. » **Diagnostic :** le modèle reçoit autre chose que ce qu'il connaît. **Correction :** le même code pour les deux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qu'est-ce qui a bougé ?

**Difficulté : 1/5**

**Énoncé.** Entrées, règle, ou programme ? Dites aussi qui prévenir.

1. Un capteur envoie maintenant des degrés Fahrenheit.
2. Le client accepte un défaut qu'il refusait.
3. Une mise à jour arrondit les masses au kilogramme.
4. L'entreprise vend désormais dans un pays plus froid.

**Solution**

1. **Entrées.** La maintenance corrige le capteur : réentraîner serait une faute.
2. **Règle.** La qualité donne les nouvelles réponses, puis on refabrique.
3. **Programme.** L'équipe de développement revient en arrière.
4. **Entrées.** Le changement est réel et durable : on récolte de nouveaux exemples.

## Exercice 2 — Deux classes

**Difficulté : 2/5**

**Énoncé.** À l'entraînement, 50 % des pièces étaient petites et 50 % grandes. Aujourd'hui, 40 % et 60 %.

1. Calculez l'indice de stabilité.
2. Faut-il agir ?
3. Et si l'on passait à 20 % et 80 % ?

**Solution**

1. **0,041.** $-0{,}1 \times \ln 0{,}8 + 0{,}1 \times \ln 1{,}2 \approx 0{,}022 + 0{,}018$.
2. **Non.** On reste sous 0,1.
3. **0,42 : oui.** $-0{,}3 \ln 0{,}4 + 0{,}3 \ln 1{,}6 \approx 0{,}275 + 0{,}141$.

## Exercice 3 — Trente voyants rouges

**Difficulté : 3/5**

**Énoncé.** Un modèle a 60 variables. Chaque jour, on compare chacune à sa référence, avec un test qui sonne à tort 5 fois sur 100.

1. Combien de fausses alertes attend-on par jour, si rien ne change ?
2. Que fera l'équipe au bout d'un mois ?
3. Proposez trois améliorations.

**Solution**

1. **Trois.** $60 \times 0{,}05$.
2. **Elle ne regardera plus.** Une alarme quotidienne devient un bruit de fond.
3. **On trie.**
   - Surveiller surtout les cinq variables qui pèsent le plus.
   - Attendre trois jours de suite avant d'alerter.
   - Écrire dans chaque alerte ce qu'il faut faire.

## Exercice 4 — Le modèle qui se donne raison

**Difficulté : 3/5**

**Énoncé.** Un modèle repère les pièces suspectes. Elles sont jetées sans contrôle. Chaque mois, on réentraîne avec les pièces du mois, et l'on note « mauvaise » toute pièce jetée.

1. Que se passe-t-il quand il se trompe sur une bonne pièce ?
2. Comment évolue-t-il au fil des mois ?
3. Comment casser ce cercle ?

**Solution**

1. **Personne ne le sait.** La pièce est jetée, et devient un exemple de « mauvaise pièce ».
2. **Il devient de plus en plus sévère.** Il apprend ses propres erreurs, et les confirme.
3. **Contrôler vraiment une petite part, tirée au hasard.** Par exemple 5 % des pièces jetées, et 1 % des pièces acceptées. Ce contrôle coûte un peu. Il est la seule source de vérité.

## Exercice 5 — Deux semaines dans l'ombre

**Difficulté : 4/5**

**Énoncé.** Le nouveau modèle répond en ombre sur 2 000 pièces, toutes contrôlées. Les deux modèles sont d'accord sur 1 900 pièces. Sur les 100 autres, le nouveau a raison 68 fois.

1. Pourquoi regarder surtout les désaccords ?
2. Le nouveau est-il meilleur, ou chanceux ?
3. Parmi les 32 erreurs du nouveau, 9 concernent une pièce de sécurité. Que décidez-vous ?

**Solution**

1. **Quand ils sont d'accord, ils ont raison ou tort ensemble.** Cela ne les départage pas.
2. **Meilleur.** Avec deux modèles de même qualité, on attendrait 50, avec un écart type de $\sqrt{100 \times 0{,}25} = 5$. Le score de 68 se trouve à 3,6 écarts types.
3. **On ne bascule pas pour ces pièces.** Une moyenne meilleure peut cacher un recul grave. On garde l'ancien sur la sécurité, et l'on cherche pourquoi le nouveau s'y trompe.

## Exercice 6 — Tous les combien ?

**Difficulté : 4/5**

**Énoncé.** Un modèle vieillit. Après $t$ jours, ses erreurs coûtent $5t$ euros par jour de plus. Refabriquer et vérifier un modèle coûte 900 €. On recommence tous les $T$ jours.

1. Combien coûtent les erreurs pendant un cycle ?
2. Écrivez le coût moyen par jour.
3. Calculez-le pour 10, 19 et 40 jours.
4. Que change une refabrication automatique, à 100 € ?

**Solution**

1. **$2{,}5\,T^2$ euros.** C'est l'aire d'un triangle de base $T$ et de hauteur $5T$.
2. **$2{,}5\,T + \dfrac{900}{T}$.**
3. **115 €, 95 € et 122,50 €.** Le minimum se trouve à $\sqrt{900/2{,}5} \approx 19$ jours, là où les deux parts sont égales.
4. **Tous les 6 jours, pour 32 € par jour.** Automatiser permet de recommencer plus souvent, et de payer trois fois moins.

![Coût moyen par jour selon la durée entre deux refabrications, minimal à 19 jours](img/mlop-ex-cycle.svg)

**Sur le graphe.**

- **Courbe bleue.** Refabriquer coûte 900 €.
- **Courbe verte.** Refabriquer coûte 100 €.
- **Interprétation.** Autour du minimum, la courbe est plate. Tous les 15 ou 25 jours, on perd peu : on choisit un rythme commode.

## Exercice 7 — Combien de pièces vérifier ? (exercice pivot : loi binomiale)

**Difficulté : 5/5**

**Énoncé.** Le modèle a raison dans 90 % des cas. On veut le vérifier chaque mois, sur $n$ pièces tirées au hasard, et connaître ce taux à 3 points près.

**Rappel.** Le cours [loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) montre qu'une moyenne reste à moins de 1,96 écart type de sa vraie valeur 95 fois sur 100. Pour $n$ essais de probabilité $p$, le nombre de succès a pour variance $n\,p\,(1 - p)$.

1. Démontrez la formule qui donne $n$.
2. Calculez $n$ pour 3 points, puis pour 1 point.
3. Ce mois-ci, 340 pièces sur 400 sont bien classées. Le modèle s'est-il dégradé ?
4. Vérifier une pièce prend 3 min. Que proposez-vous ?

**Solution**

1. **On part de l'écart type de la proportion.**

::: demonstration

**Données.** $n$ vérifications indépendantes, une probabilité $p$ de bonne réponse, une marge $e > 0$.

**On cherche.** Le plus petit $n$ pour que la proportion observée soit à moins de $e$ de $p$, 95 fois sur 100.

**Raisonnement.** Démonstration directe : on calcule l'écart type de la proportion, puis on impose la marge.

:::: calcul Isoler le nombre de cas
- [3] Le nombre de succès a pour écart type $\sqrt{n\,p\,(1 - p)}$. On divise par $n$ : la proportion a pour écart type $\sqrt{\dfrac{p\,(1 - p)}{n}}$.
- [3] On veut $1{,}96\,\sqrt{\dfrac{p\,(1 - p)}{n}} \leq e$.
- [4] Les deux membres sont positifs : on peut élever au carré, puis multiplier par $n/e^2$.
- [1] On obtient :

  $$n \geq \frac{1{,}96^2\,p\,(1 - p)}{e^2}$$

::::

**Conclusion.** Le nombre $n$ est sans unité. Il suit le **carré** de la précision : trois fois plus fin demande neuf fois plus de cas.

:::

2. **385, puis 3 458.** $3{,}8416 \times 0{,}09/0{,}0009 \approx 384{,}2$.

3. **Oui, très probablement.** La proportion vaut 85 %. Avec 400 pièces, la marge est de 2,9 points autour de 90. On est en dehors, à 3,3 écarts types.

4. **385 pièces demandent 19 h par mois.** C'est beaucoup, et réparti sur vingt jours, c'est une heure par jour. On peut aussi vérifier davantage là où une erreur coûte cher, et moins ailleurs.

![Marge d'incertitude selon le nombre de cas vérifiés ; 3 points à 385 cas](img/mlop-ex-marge.svg)

**Sur le graphe.**

- **Courbe bleue.** La marge, en points.
- **Point rouge.** 385 cas pour 3 points.
- **Interprétation.** Les cent premiers cas apprennent beaucoup. Les mille suivants affinent à peine.

```python run
import math
import random

random.seed(4)


def cases_needed(p, margin):
    return math.ceil(1.96 ** 2 * p * (1 - p) / margin ** 2)


for points in (5, 3, 1):
    print(f"à {points} points près :"
          f" {cases_needed(0.9, points / 100)} cas")

n = cases_needed(0.9, 0.03)
inside = 0
for _ in range(4000):
    good = sum(random.random() < 0.9 for _ in range(n))
    inside += abs(good / n - 0.9) <= 0.03
print(f"simulation : {100 * inside / 4000:.0f} % des mois"
      " dans la marge")
spread = math.sqrt(0.9 * 0.1 / 400)
print(f"340 sur 400 : écart de {(0.9 - 0.85) / spread:.1f}"
      " écarts types".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un taux de 90 % et une marge de 3 points.
- **Méthode.** On impose $1{,}96\,\sqrt{p\,(1 - p)/n} \leq e$.
- **Résultat.** $n = 385$ vérifications par mois.
- **Interprétation.** Sans ce calcul, on s'inquiète d'un mauvais jour, ou l'on rate une vraie chute.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi un modèle se dégrade-t-il sans que son code change ?
2. Quelles trois choses garder pour refabriquer un modèle ?
3. L'indice de stabilité vaut 0,3. Que fait-on ?
4. À quoi sert le déploiement en ombre ?
5. Le modèle donne soudain des réponses absurdes, et l'on soupçonne une attaque. Quel cours lire ?

**Solution**

1. **Le monde s'éloigne de ses exemples.** À revoir : [Le vieux plan de la ville](#le-vieux-plan-de-la-ville).
2. **Le code, les données et les réglages.** À revoir : [La recette, le four et les ingrédients](#la-recette-le-four-et-les-ingredients).
3. **On cherche la cause, et l'on vérifie des cas à la main.** À revoir : [Mesurer une dérive](#mesurer-une-derive).
4. **À comparer sans risque, sur de vrais cas.** À revoir : [Remplacer sans risque](#remplacer-sans-risque).
5. **Réagir à un incident.** À revoir : [réagir à un incident](../securite/reagir-a-un-incident.md).

## L'essentiel

- Un modèle est un plan du passé.
- On surveille le service, les entrées, les sorties et la vérité.
- Une dérive se comprend avant de se corriger.
- On garde toujours l'ancien modèle à portée de main.
- Un petit contrôle au hasard vaut mieux qu'une grande certitude.
- Trois formules :
  - $\boldsymbol{I = \sum (a_i - r_i)\,\ln(a_i/r_i)}$ pour la dérive
  - $\boldsymbol{n \geq 1{,}96^2\,p\,(1 - p)/e^2}$ pour la vérification
  - $\boldsymbol{T = \sqrt{K/c}}$ pour le rythme, avec un coût moyen $c\,T + K/T$
- Image mentale : le plan de 2010 dans la ville d'aujourd'hui.

# Récapitulatif / antisèche

| Je vois | J'en déduis | Je fais |
|---|---|---|
| Les entrées glissent | le monde ou un capteur a changé | chercher la cause |
| Les alertes doublent | entrée fausse, ou vraie crise | regarder dix cas |
| La vérité baisse, entrées stables | la règle a changé | demander au métier |
| Tout est vert, le client se plaint | on surveille la mauvaise chose | mesurer ce qu'il vit |
| Le nouveau est meilleur en moyenne | recul possible sur un groupe | comparer groupe par groupe |
| Tout va mal | peu importe la cause | revenir à l'ancien, puis chercher |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Admin.08.
- [Google, livraison continue et automatisation pour l'apprentissage automatique](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) : les étapes, du fait main à l'automatique, en anglais.
- [Institut de mesure américain (NIST), gestion des risques de l'intelligence artificielle](https://www.nist.gov/itl/ai-risk-management-framework) : une méthode publique, en anglais.
- [Union européenne, règlement 2024/1689 sur l'intelligence artificielle](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R1689) : le texte officiel.

## Vidéos et liens

- [Vidéos : MLOps et dérive des données (YouTube)](https://www.youtube.com/results?search_query=mlops+derive+des+donnees+surveillance+modele+francais)
- [Observabilité et fiabilité](../architecture/observabilite-fiabilite.md) : surveiller un service, avec ou sans intelligence artificielle.
