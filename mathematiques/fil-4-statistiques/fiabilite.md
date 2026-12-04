---
titre: Fiabilité : R(t), MTBF et la courbe en baignoire
niveau: avance
tags: [but-gmp, fiabilité, MTBF, taux de défaillance, Weibull, maintenance]
ordre: 7
resume: La probabilité de survie d'un équipement dans le temps — R(t) = exp(−λt), MTBF, taux de défaillance, loi de Weibull — la même logique statistique appliquée au temps.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [estimation et tests (F115)](estimation-tests-hypothese.md) · [calcul intégral — intégrales impropres (F211)](estimation-tests-hypothese.md) · **Sert à** : maintenance préventive, sûreté de fonctionnement, dimensionnement de parcs machines (BUT)

# Ce que la notion représente

La capabilité juge une machine sur **une cote** ; la fiabilité la juge sur **le temps** : combien d'heures avant la panne ? La réponse statistique est une **probabilité de survie** $R(t)$ qui décroît de 1 à 0.

```mermaid
flowchart LR
    J["Jeunesse :<br/>taux de défaillance décroissant<br/>(défauts de fabrication qui disparaissent)"] --> U["Vie utile :<br/>taux constant λ<br/>(pannes au hasard → loi exponentielle)"] --> V["Usure :<br/>taux croissant<br/>(fin de vie → maintenance)"]
```

> **À retenir** : en vie utile, les pannes arrivent **au hasard** et à rythme constant λ — c'est la même indépendance que les tirages de la loi binomiale, appliquée au temps.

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

**Énoncé.** Un robot de palettisation a $\lambda = 10^{-4}$ /h en vie utile. Une intervention préventive coûte 500 € ; une panne en production coûte 8 000 € (arrêt, rebut, urgence).

1. Probabilité de panne pendant une année de production (4 000 h) ?
2. Le responsable envisage une intervention préventive tous les 2 000 h. Comparer, sur 4 000 h : le coût du préventif (2 interventions) contre le coût attendu du curatif (probabilité de panne × 8 000 €).
3. Faut-il prévenir plus souvent ? Quel raisonnement tient compte du vrai compromis ?

**Solution**

1. $F(4000) = 1 - e^{-0{,}4} \approx 0{,}33$ : environ 33 % de risque de panne dans l'année.
2. Préventif : $2 \times 500 = 1\,000$ €. Curatif attendu : $0{,}33 \times 8\,000 = 2\,640$ €. Le préventif gagne sur cet horizon (1 000 € contre 2 640 € en espérance).
3. Trop d'interventions gaspillent (coût fixe × fréquence), trop peu exposent au curatif. Le compromis s'optimise : avec des interventions tous les $T$, le coût attendu par heure est $\frac{500}{T} + \lambda \cdot 8\,000$ (pannes restantes au hasard), et si l'intervention **remet à neuf** le composant, le risque entre deux interventions devient $1 - e^{-\lambda T} \approx \lambda T$ — d'où un optimum à équilibrer sur les données réelles. **C'est exactement le raisonnement d'un plan de maintenance préventive, fondé sur la fiabilité estimée statistiquement.**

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
| Planifier le préventif | comparer coût préventif et espérance de curatif | Exercice 2 |

# Ressources et liens

- [YouTube — fiabilité MTBF loi exponentielle](https://www.youtube.com/results?search_query=fiabilit%C3%A9+MTBF+loi+exponentielle+cours)
- [YouTube — loi de Weibull maintenance](https://www.youtube.com/results?search_query=loi+de+Weibull+maintenance+fiabilit%C3%A9)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
