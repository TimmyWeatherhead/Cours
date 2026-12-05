---
titre: Fiabilité : R(t), MTBF et la courbe en baignoire
niveau: avance
tags: [but-gmp, fiabilité, MTBF, taux de défaillance, Weibull, maintenance]
ordre: 7
resume: La probabilité de survie d'un équipement dans le temps — R(t) = exp(−λt), MTBF, taux de défaillance, loi de Weibull — la même logique statistique appliquée au temps.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [estimation et tests (F115)](estimation-tests-hypothese.md) · [calcul intégral — intégrales impropres (F211)](../fil-1-linearite/calcul-integral.md) · **Sert à** : maintenance préventive, sûreté de fonctionnement, dimensionnement de parcs machines (BUT)

# Ce que la notion représente

La capabilité juge une machine sur **une cote** ; la fiabilité la juge sur **le temps** : combien d'heures avant la panne ? La réponse statistique est une **probabilité de survie** $R(t)$ qui décroît de 1 à 0.

```mermaid
flowchart LR
    J["Jeunesse :<br/>taux de défaillance décroissant<br/>(défauts de fabrication qui disparaissent)"] --> U["Vie utile :<br/>taux constant λ<br/>(pannes au hasard → loi exponentielle)"] --> V["Usure :<br/>taux croissant<br/>(fin de vie → maintenance)"]
```

> **À retenir** : en vie utile, les pannes arrivent **au hasard** et à rythme constant λ — la loi exponentielle est **sans mémoire** : un composant qui a déjà tourné 1 000 h n'est ni plus ni moins fragile qu'un neuf.

# La formule

Pour un taux de défaillance constant $\lambda$ (loi exponentielle) :

$$R(t) = e^{-\lambda t} \qquad F(t) = 1 - R(t) \qquad \text{MTBF} = \frac{1}{\lambda} \qquad R(\text{MTBF}) = e^{-1} \approx 0{,}37$$

**Généralisation — loi de Weibull** (taux de défaillance qui varie avec le temps) :

$$R(t) = e^{-(t/\eta)^{\beta}} \qquad \begin{cases} \beta < 1 & \text{jeunesse} \\ \beta = 1 & \text{vie utile (exponentielle)} \\ \beta > 1 & \text{usure} \end{cases}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $R(t)$ | probabilité de fonctionner **au-delà** de $t$ | $R(0) = 1$, $R(+\infty) = 0$ |
| $F(t) = 1 - R(t)$ | probabilité de défaillance avant $t$ | l'événement contraire |
| $\lambda$ | taux de défaillance | en /h ; constant en vie utile |
| MTBF | durée moyenne de bon fonctionnement | temps moyen entre deux pannes |
| $\eta$, $\beta$ | échelle et forme de Weibull | $\beta$ décrit le régime d'usure |

La MTBF vient d'une intégrale impropre (fiche F211) : $\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$ — l'intégrale converge parce que $e^{-\lambda t}$ décroît assez vite.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Loi normale : décider<br/>sur une cote (Tle)"] --> Q["Estimation et tests<br/>(F115)"] --> R["MSP : surveiller<br/>la production"] --> N["Fiabilité : décider<br/>sur le temps"] --> E["Maintenance préventive,<br/>sûreté de fonctionnement"]
```

La fiabilité change la **variable** du fil rouge 4 : au lieu de demander "quelle proportion de pièces est conforme ?", on demande "quelle proportion d'équipements survit à $t$ heures ?". Les outils sont les mêmes — probabilité, événement contraire, estimation sur échantillon (on mesure la durée de vie sur quelques composants, jamais sur tous) — mais appliqués au temps. L'intégrale impropre de F211 devient l'outil de calcul de la MTBF.

# Exemple travaillé

Un composant a un taux de défaillance $\lambda = 2 \times 10^{-4}$ /h.

1. **MTBF** : $\dfrac{1}{\lambda} = 5\,000$ h.
2. **Fiabilité à 1000 h** : $R(1000) = e^{-0{,}2} \approx 0{,}82$ — 82 % de chances de dépasser 1 000 h.
3. **Fiabilité à 5000 h** : $R(5000) = e^{-1} \approx 0{,}37$ — même à l'âge de sa MTBF, un composant ne survit que 37 fois sur 100 : la MTBF est une **moyenne**, pas une garantie.

# Pièges classiques

> **Piège classique** : croire qu'un composant "tiendra sa MTBF". $R(\text{MTBF}) = 0{,}37$ : à l'instant MTBF, la probabilité de survie n'est que de 37 %. La MTBF est une moyenne statistique, pas une durée garantie.

> **Piège n°2** : additionner les fiabilités d'une chaîne. Pour un système qui tombe si **un seul** composant tombe (série), c'est le produit : $R_{\text{système}} = R_1 \times R_2 \times \dots$ — et donc le **taux** de défaillance s'additionne : $\lambda_{\text{système}} = \lambda_1 + \lambda_2 + \dots$ Plus de composants = moins fiable, toujours.

> **Piège n°3** : appliquer $R(t) = e^{-\lambda t}$ pendant la période d'usure. La constante λ n'est valable qu'en vie utile (partie plate de la baignoire). Pour l'usure, il faut la loi de Weibull avec $\beta > 1$ — d'où les essais d'estimation (F115) pour déterminer $\beta$ et $\eta$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Probabilités de survie et intégrale

Un capteur a $\lambda = 5 \times 10^{-5}$ /h.

1. Calculer sa fiabilité sur une mission de 2 000 h.
2. Quelle est la probabilité qu'il tombe en panne pendant cette mission ?
3. Retrouver sa MTBF par l'intégrale $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t$.

**Solution**

1. $R(2000) = e^{-5 \times 10^{-5} \times 2000} = e^{-0{,}1} \approx 0{,}905$.
2. $F(2000) = 1 - 0{,}905 = 0{,}095$ : environ 9,5 % de risque de panne pendant la mission.
3. $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{e^{-\lambda t}}{\lambda}\right]_0^{+\infty} = 0 - \left(-\frac{1}{\lambda}\right) = \frac{1}{\lambda} = 20\,000$ h.

## Exercice 2 — Politique de maintenance préventive (exercice pivot)

**Énoncé.** La courroie d'un robot de palettisation s'use : sa durée de vie suit une loi de Weibull de forme $\beta = 3$ et d'échelle $\eta = 5\,000$ h. Une intervention préventive (courroie neuve) coûte 500 € ; une panne en production coûte 8 000 € (arrêt, rebut, urgence).

1. Probabilité que la courroie casse avant 4 000 h (une année de production) si on ne fait rien ?
2. On change la courroie tous les 2 000 h. Probabilité de casse pendant un intervalle de 2 000 h ? Coût attendu sur 4 000 h (2 interventions + pannes) ?
3. Que donnerait la même politique si la panne suivait une loi exponentielle ($\beta = 1$) ?

**Solution**

1. $F(4\,000) = 1 - e^{-(4\,000/5\,000)^3} = 1 - e^{-0{,}512} \approx 0{,}40$ : 40 % de risque de casse dans l'année, soit un coût attendu d'environ $0{,}40 \times 8\,000 = 3\,200$ €.
2. Chaque intervalle repart d'une courroie neuve : $F(2\,000) = 1 - e^{-(0{,}4)^3} = 1 - e^{-0{,}064} \approx 0{,}062$. Sur deux intervalles, on attend environ $2 \times 0{,}062 = 0{,}124$ panne, soit $0{,}124 \times 8\,000 \approx 990$ € ; avec les 2 interventions ($1\,000$ €), le total est d'environ $1\,990$ € : le préventif gagne nettement.
3. Avec $\beta = 1$, le taux de défaillance est constant et la loi est **sans mémoire** : une courroie neuve n'est pas plus sûre qu'une courroie qui a déjà tourné. Changer la pièce ne réduit pas le risque, on paie les interventions pour rien. **Le préventif systématique n'a de sens qu'en période d'usure ($\beta > 1$)** : d'où l'importance d'estimer $\beta$ sur les durées de vie relevées.

# Ce qu'il faut retenir

- $R(t) = e^{-\lambda t}$ en vie utile ; $F(t) = 1 - R(t)$ ; MTBF $= 1/\lambda$.
- $R(\text{MTBF}) \approx 0{,}37$ : la MTBF n'est pas une garantie.
- Système en série : les **taux** s'additionnent ($\lambda_{\text{sys}} = \sum \lambda_i$) — la fiabilité diminue.
- Weibull ($\beta$, $\eta$) généralise aux régimes jeunesse et usure.
- Image mentale : la courbe en baignoire — et le fil rouge 4 qui passe de la cote au temps.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Probabilité de survivre à $t$ | $R(t) = e^{-\lambda t}$ | La formule |
| Probabilité de panne avant $t$ | $F(t) = 1 - e^{-\lambda t}$ | La formule |
| Durée moyenne de bon fonctionnement | MTBF $= 1/\lambda = \int_0^{+\infty} R(t)\,\mathrm{d}t$ | La formule |
| Fiabilité d'un système en série | $\lambda_{\text{sys}} = \sum \lambda_i$ | Pièges classiques |
| Modéliser l'usure | Weibull : $R(t) = e^{-(t/\eta)^{\beta}}$, $\beta > 1$ | La formule |
| Planifier le préventif | seulement si usure ($\beta > 1$) : comparer coût préventif et espérance de curatif | Exercice 2 |

# Ressources et liens

- [YouTube — fiabilité MTBF loi exponentielle](https://www.youtube.com/results?search_query=fiabilit%C3%A9+MTBF+loi+exponentielle+cours)
- [YouTube — loi de Weibull maintenance](https://www.youtube.com/results?search_query=loi+de+Weibull+maintenance+fiabilit%C3%A9)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
