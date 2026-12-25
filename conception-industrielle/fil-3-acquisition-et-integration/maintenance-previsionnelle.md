---
id: Timmy-IND-ACQ-MPRE-001
titre: Maintenance prévisionnelle, prévoir une panne
niveau: expert
classe: BAC+4
filiere: [ingénieur]
tags: [ingenieur, maintenance, maintenance-predictive, vibrations, probabilites, pronostic]
metiers: [Maintenance, Acquisition de moyens industriels, Automatisme, Méthodes]
ordre: 20
resume: Un ventilateur vibre un peu plus chaque semaine, et l'on veut le réparer avant la casse, mais pas six mois trop tôt. Le cours apprend à choisir ce qui mérite une surveillance, à régler la fréquence des mesures, à prolonger une tendance avec son incertitude, à compter les fausses alarmes et à vérifier que la surveillance rapporte plus qu'elle ne coûte.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme française (NF) reprenant une norme européenne (EN), NF EN 13306 (terminologie de la maintenance)** · **Vient de** : [Préparer la maintenance d'un moyen neuf](maintenance-moyen-neuf.md), [Réseaux industriels et supervision](reseaux-industriels-supervision.md), [Probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) · **Sert à** : [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md), [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)
>
> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · maintien en condition et exploitation ; cours d'ouverture, proposé en complément du parcours

**À la fin de ce cours, vous saurez :**

- choisir les organes qui méritent une surveillance (exercices 1 et 5) ;
- lire une valeur efficace et un facteur de crête (exercices 2 et 3) ;
- régler l'intervalle entre deux mesures (exercice 4) ;
- calculer la part des fausses alarmes (exercice 6) ;
- prévoir une date d'intervention, avec sa fourchette (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les nombres de vibration de ce cours sont inventés pour l'exercice. Pour une vraie machine, les seuils viennent de sa notice, de la norme qui la concerne et de ses propres mesures.

# Ce que la méthode représente

## Les pneus de la voiture

On peut changer ses pneus après l'éclatement. On peut les changer tous les trois ans, usés ou non. On peut aussi mesurer la gomme de temps en temps.

La troisième façon demande un peu plus d'effort, et elle permet de **prévoir**. Il reste 4 mm, on en perd 1 mm par an, et la limite est à 1,6 mm. On a donc un peu plus de deux ans devant soi.

La **maintenance prévisionnelle**, aussi appelée *prédictive*, fait la même chose avec une machine. On mesure un signe d'usure, on prolonge la tendance, et l'on choisit la date des travaux.

![Une courbe de vibration monte avec le temps : le défaut devient visible, puis franchit le seuil d'alerte, puis le seuil d'arrêt ; entre les deux seuils se trouve le délai pour agir](img/pred-delai.svg)

**Sur le schéma.**

- **Point orange.** Le défaut se voit nettement : l'alerte est franchie.
- **Point rouge.** La machine doit s'arrêter, ou elle casse.
- **Interprétation.** Toute la méthode tient dans la durée entre les deux. Si elle est trop courte, on ne prévoit rien.

::: facile
On mesure l'usure de temps en temps.
On regarde à quelle vitesse elle avance.
On calcule la date où il faudra réparer.
On prépare la pièce et l'on choisit le jour.
:::

## Conditionnelle ou prévisionnelle

Les deux surveillent un signe. La différence tient à la question posée.

| | Question | Réponse |
|---|---|---|
| **Conditionnelle** | « Le seuil est-il dépassé ? » | oui ou non, aujourd'hui |
| **Prévisionnelle** | « Quand sera-t-il dépassé ? » | une date, avec une fourchette |

La seconde contient la première. Elle n'a d'intérêt que si l'on **fait** quelque chose de la date : commander, planifier, regrouper deux arrêts.

::: facile
La première façon dit : « c'est le moment ».
La seconde dit : « ce sera dans 3 semaines ».
3 semaines suffisent pour commander la pièce.
:::

## Quand elle aide, quand elle gêne

| Situation | La prévision… | Quoi faire |
|---|---|---|
| Roulement d'un ventilateur unique | **aide** : il vibre avant de casser | mesurer la vibration |
| Filtre qui se bouche | **aide** : la pression monte peu à peu | mesurer la différence de pression |
| Carte électronique | **gêne** : elle casse sans prévenir | garder une carte en stock |
| Ampoule d'un couloir | **gêne** : la panne coûte moins que le capteur | attendre la panne |
| Protection d'une personne | **ne suffit pas** : on ne parie pas sur une date | contrôles obligatoires, à date fixe |

::: facile
Une pièce qui prévient : on la surveille.
Une pièce qui casse d'un coup : on garde sa remplaçante.
Une panne sans conséquence : on l'attend.
:::

> **À retenir** : on ne prévoit que ce qui se dégrade, se mesure et laisse le temps d'agir. S'il manque une des trois conditions, on choisit une autre méthode.

# Les règles et les outils

## Règle 1 : choisir peu de machines, et dire pourquoi

Cette règle évite d'équiper toute l'usine de capteurs que personne ne lit.

Pour chaque organe, on répond à quatre questions :

1. Sa panne coûte-t-elle cher, en argent ou en délai ?
2. Se dégrade-t-il **avant** de casser ?
3. Peut-on mesurer cette dégradation sans démonter ?
4. Le délai entre le signe et la panne dépasse-t-il le temps de réparation, pièce comprise ?

Un seul « non » suffit à écarter l'organe. L'[AMDEC du moyen neuf](amdec-moyen-neuf-chantier-reception.md) donne la première réponse.

## Règle 2 : prendre la référence quand la machine va bien

Cette règle évite de découvrir un jour une valeur que l'on ne peut comparer à rien.

On mesure dès la réception, puis après chaque grosse réparation. On note aussi les conditions :

- le même point, dans la même direction, avec le même capteur ;
- la même vitesse et la même charge ;
- la machine chaude, après la même durée de marche.

Une mesure à 1 500 tr/min ne se compare pas à une mesure à 3 000 tr/min.

## Règle 3 : choisir un indicateur qui voit le défaut

Cette règle évite de surveiller le bon organe avec le mauvais nombre.

Une vibration va dans un sens puis dans l'autre : sa moyenne est nulle. On utilise la **valeur efficace**, aussi appelée RMS, qui mesure sa force :

$$v_{\text{eff}} = \sqrt{\frac{v_1^2 + v_2^2 + \dots + v_n^2}{n}}$$

Un choc bref la change peu. Le **facteur de crête** compare le plus haut pic à la valeur efficace :

$$F_c = \frac{v_{\text{crête}}}{v_{\text{eff}}}$$

- $v_1, \dots, v_n$ : les valeurs relevées, en mm/s ;
- $v_{\text{crête}}$ : la plus grande, sans tenir compte du signe ;
- $F_c$ : sans unité.

![Deux signaux : le premier oscille régulièrement entre plus 3 et moins 3 ; le second oscille entre plus 1 et moins 1 avec un choc à plus 5 et moins 5 ; le second a une valeur efficace plus faible mais un facteur de crête plus grand](img/pred-signaux.svg)

**Sur le schéma.**

- **En haut.** Une vibration forte et régulière, comme celle d'une hélice déséquilibrée.
- **En bas.** Une vibration faible, avec des chocs : une bille passe sur un éclat.
- **Interprétation.** La valeur efficace trouve la machine du bas plus calme. Le facteur de crête signale les chocs.

Un défaut de roulement augmente donc d'abord $F_c$. Plus tard, les chocs deviennent nombreux, la valeur efficace monte, et $F_c$ **redescend**. On suit toujours les deux.

## Règle 4 : fixer deux seuils avant la première alarme

Cette règle évite la discussion à 3 heures du matin devant un écran rouge.

- **Seuil d'alerte** : on vérifie, on commande la pièce, on fixe une date.
- **Seuil d'arrêt** : on arrête la machine.

Pour les vibrations de machines industrielles, la norme ISO 20816-3 propose des zones selon la puissance et la fixation. Elle a remplacé ISO 10816-3, encore citée dans beaucoup de documents. Une limite recopiée sans la bonne classe de machine ne veut rien dire.

Une hausse rapide compte autant qu'un seuil. Une valeur qui double en un mois mérite une visite, même sous l'alerte.

## Règle 5 : mesurer assez souvent pour garder du temps

Cette règle évite de découvrir le défaut la veille de la panne.

On note :

- $d$ : le délai entre le moment où le défaut devient visible et la panne ;
- $L$ : le temps pour agir, c'est-à-dire recevoir la pièce et préparer l'arrêt ;
- $\tau$ : l'intervalle entre deux mesures.

Au pire, le défaut apparaît juste après une mesure. On le voit $\tau$ plus tard, et il reste $d - \tau$. Pour avoir le temps d'agir, il faut :

$$\tau \leq d - L$$

![Frise : le défaut devient visible, la mesure suivante arrive après l'intervalle tau, puis il reste le temps d moins tau avant la panne, qui doit dépasser le temps pour agir L](img/pred-intervalle.svg)

**Ce que cela représente.**

- **Données.** Un filtre se bouche en 6 semaines. Il faut 4 semaines pour le remplacer.
- **Résultat.** $\tau \leq 6 - 4 = 2$ semaines.
- **Interprétation.** Avec un filtre en stock et une semaine de préparation, $\tau$ peut monter à 5 semaines. **Une pièce en magasin remplace des mesures.**

Si $L$ dépasse $d$, aucune fréquence ne convient. On change de méthode. Le délai $d$ varie d'une panne à l'autre : on prend une valeur basse, tirée des pannes connues.

## Règle 6 : prolonger la tendance, avec une fourchette

Cette règle évite la date précise au jour près, et fausse d'un mois.

Une usure régulière monte en ligne droite. Beaucoup de défauts accélèrent, parce que le défaut use la pièce et que l'usure aggrave le défaut. La hausse est alors proportionnelle à la valeur, et la courbe est une exponentielle :

$$x(t) = x_0\, e^{a t}$$

Le temps qui reste avant le seuil $s$ vaut :

$$t_s = \frac{1}{a} \ln \frac{s}{x_0}$$

- $x_0$ : la valeur d'aujourd'hui ; $s$ : le seuil d'arrêt, dans la même unité ;
- $a$ : la vitesse de croissance, par semaine ;
- $t_s$ : le temps restant, en semaines.

::: demonstration Le temps restant quand un défaut s'aggrave tout seul

**Données.** L'indicateur $x$ croît à une vitesse proportionnelle à sa valeur : $x' = a\,x$, avec $a > 0$. Aujourd'hui, $x(0) = x_0 > 0$.

**On cherche.** L'instant $t_s$ où $x$ atteint le seuil $s > x_0$.

**Raisonnement.** Démonstration directe. On résout l'équation différentielle, puis on isole le temps.

:::: calcul La solution, puis l'instant du seuil
- [3] On dérive le produit $x\,e^{-at}$ :

  $$\left(x\,e^{-at}\right)' = x'\,e^{-at} - a\,x\,e^{-at} = 0$$

- [4] Une fonction de dérivée nulle est constante. En $t = 0$, elle vaut $x_0$ :

  $$x(t) = x_0\,e^{at}$$

- [4] On écrit que le seuil est atteint, puis on prend le logarithme :

  $$x_0\,e^{a t_s} = s \quad \text{donc} \quad a\,t_s = \ln \frac{s}{x_0}$$

- [1] On divise par $a$ :

  $$t_s = \frac{1}{a} \ln \frac{s}{x_0}$$
::::

**Conclusion.** $t_s = \dfrac{1}{a} \ln \dfrac{s}{x_0}$, dans l'unité de temps de $1/a$, ici la semaine. La formule vaut tant que la croissance garde la même loi.

**Source.** [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin, théorème 1](https://exo7.emath.fr/cours/ch_equadiff.pdf)

:::

On refait le calcul avec des mesures un peu plus hautes et un peu plus basses. Les deux dates obtenues forment la **fourchette**. On planifie sur la plus proche.

## Règle 7 : compter les fausses alarmes

Cette règle évite l'équipe qui n'écoute plus les alarmes.

Une surveillance se trompe de deux façons. Elle **oublie** un défaut, ou elle **crie** pour rien. On note :

- $p$ : la part des machines qui ont vraiment un défaut ;
- $S$ : la probabilité d'alarme quand le défaut existe ;
- $f$ : la probabilité d'alarme quand tout va bien.

La probabilité qu'une alarme soit vraie vaut :

$$V = \frac{p\,S}{p\,S + (1 - p)\,f}$$

![Deux cents machines : deux ont un défaut, 1,8 déclenche l'alarme ; 198 sont saines, 9,9 déclenchent aussi l'alarme ; environ 15 pour cent des alarmes sont vraies](img/pred-alarmes.svg)

**Ce que cela représente.**

- **Données.** 200 machines, $p = 1$ %, $S = 90$ %, $f = 5$ %.
- **Résultat.** $V = \dfrac{0{,}009}{0{,}009 + 0{,}0495} \approx 0{,}15$.
- **Interprétation.** Le système a l'air bon, et 85 % des alarmes sont fausses. Les machines saines sont si nombreuses que leurs petites erreurs dominent.

::: demonstration La part des alarmes vraies

**Données.** On note $D$ « la machine a un défaut » et $A$ « l'alarme sonne ». On connaît $P(D) = p$, $P_D(A) = S$ et $P_{\overline{D}}(A) = f$.

**On cherche.** $V = P_A(D)$, la probabilité d'un défaut sachant que l'alarme sonne.

**Raisonnement.** Démonstration directe, avec la définition d'une probabilité conditionnelle.

**Étape 1, les alarmes vraies.** $P(A \cap D) = P(D) \times P_D(A) = p\,S$.

**Étape 2, les fausses alarmes.** $P(A \cap \overline{D}) = P(\overline{D}) \times P_{\overline{D}}(A) = (1-p)\,f$.

**Étape 3, toutes les alarmes.** Une machine a un défaut ou n'en a pas. On additionne : $P(A) = p\,S + (1-p)\,f$.

**Étape 4, le rapport.** $P_A(D) = \dfrac{P(A \cap D)}{P(A)}$.

**Conclusion.** $V = \dfrac{p\,S}{p\,S + (1-p)\,f}$, sans unité. Quand $p$ est petit, $V$ dépend surtout de $f$.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, première partie, « Probabilités conditionnelles »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

Le remède est simple : on **confirme** par une seconde mesure, si possible d'une autre nature, avant de démonter.

## Règle 8 : vérifier que la surveillance rapporte

Cette règle évite un beau tableau de bord qui coûte plus que les pannes.

On compare deux coûts annuels, avec $\lambda$ pannes attendues par an :

- sans surveillance : $C_0 = \lambda\,c_p$ ;
- avec surveillance : $C_1 = \lambda\,\big(S\,c_i + (1 - S)\,c_p\big) + c_s$.

Ici, $c_p$ est le coût d'une panne subie, $c_i$ celui d'une intervention préparée et $c_s$ le coût annuel de la surveillance. Ce dernier comprend le temps passé à lire les mesures et à vérifier les fausses alarmes.

## Règle 9 : apprendre de chaque pièce démontée

Cette règle évite de garder dix ans un seuil faux.

- On ouvre la pièce remplacée. Le défaut était-il là ? À quel stade ?
- On écrit la mesure, la date prévue, la date réelle et l'état trouvé.
- Une fois par an, on corrige les seuils et le délai $d$.

Un programme qui **apprend** sur des données, par intelligence artificielle, a besoin de la même chose : des pannes passées, bien décrites. Trois pannes en cinq ans ne suffisent pas. Il se trompe aussi quand la production change : nouvelle vitesse, nouveau produit.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| $v_{\text{eff}}$ | valeur efficace, ou RMS (mm/s) | 2,65 mm/s |
| $F_c$ | facteur de crête, sans unité | 1,9 |
| $d$ | délai entre défaut visible et panne | 6 semaines |
| $L$ | temps pour agir | 4 semaines |
| $\tau$ | intervalle entre deux mesures | 2 semaines |
| $a$ | vitesse de croissance d'un défaut | 0,074 par semaine |
| $S$, $f$ | alarme à raison, alarme à tort (probabilités) | 90 % ; 5 % |
| $V$ | part des alarmes vraies | 15 % |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Plan de<br/>maintenance"] --> C["Prévoir<br/>une panne"]
    B["Réseau et<br/>supervision"] --> C
    C --> D["Date et pièce<br/>commandée"]
    D --> E["Pièce ouverte,<br/>seuil corrigé"]
    E --> C
```

Le [plan de maintenance](maintenance-moyen-neuf.md) dit quels organes surveiller. Le [réseau](reseaux-industriels-supervision.md) apporte les mesures. La boucle du bas est la plus oubliée : ce que l'on trouve dans la pièce corrige la prévision suivante.

# Exemple travaillé

AeroRive surveille le ventilateur de sa cabine de peinture. Sans lui, la cabine s'arrête. La notice donne un seuil d'alerte de 2,8 mm/s et un seuil d'arrêt de 4,5 mm/s. Le roulement est livré en 2 semaines.

| Semaine | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Valeur efficace (mm/s) | 2,0 | 2,3 | 2,7 | 3,1 | 3,6 |

**Étape 1, lire.** L'alerte est franchie entre les semaines 4 et 6. Une seconde mesure, en semaine 6, confirme la hausse.

**Étape 2, choisir la forme.** Les hausses sont de 0,3, 0,4, 0,4 puis 0,5 : elles grandissent. En rapport, elles restent proches de 1,15 à 1,17. La croissance est donc plutôt exponentielle.

**Étape 3, mesurer la croissance.** Entre les semaines 0 et 8 :

$$a = \frac{1}{8} \ln \frac{3{,}6}{2{,}0} \approx 0{,}0735 \text{ par semaine}$$

**Étape 4, prévoir.** On part de la valeur d'aujourd'hui :

$$t_s = \frac{1}{a} \ln \frac{s}{x_0} = \frac{1}{0{,}0735} \ln \frac{4{,}5}{3{,}6} \approx 3{,}0 \text{ semaines}$$

**Étape 5, comparer.** Une droite passant au mieux par les points annonce 4,8 semaines. Elle est trop optimiste, car elle ignore l'accélération.

**Étape 6, décider.** Le roulement met 2 semaines. On le commande aujourd'hui, et l'on prévoit l'arrêt dans **2 semaines**, avant la date calculée. En attendant, on mesure tous les deux jours.

![Mesures de vibration du ventilateur sur huit semaines ; la courbe exponentielle atteint 4,5 mm/s trois semaines plus tard, la droite 4,8 semaines plus tard](img/pred-exemple.svg)

**Ce que cela représente.**

- **Données.** Cinq mesures et deux façons de les prolonger.
- **Résultat.** $t_s \approx 3{,}0$ semaines avec l'exponentielle, contre 4,8 avec la droite.
- **Interprétation.** Commander la pièce en semaine 6, dès l'alerte confirmée, aurait donné deux semaines de marge. Le premier seuil sert à cela.

Ce programme ajuste les deux courbes par la méthode des moindres carrés :

```python run
from math import exp, log

WEEKS = [0, 2, 4, 6, 8]
SPEEDS = [2.0, 2.3, 2.7, 3.1, 3.6]     # valeur efficace, mm/s
STOP = 4.5


def fit_line(xs, ys):
    """Pente et ordonnée à l'origine de la meilleure droite."""
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    top = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = top / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


def french(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


slope, start = fit_line(WEEKS, SPEEDS)
left = (STOP - start) / slope - WEEKS[-1]
print(f"droite : reste {french(left, 1)} semaines")

growth, log_start = fit_line(WEEKS, [log(v) for v in SPEEDS])
left = (log(STOP) - log_start) / growth - WEEKS[-1]
print(f"exponentielle : a = {french(growth, 4)}")
print(f"départ {french(exp(log_start), 2)} mm/s")
print(f"exponentielle : reste {french(left, 1)} semaines")
```

# Pièges classiques

> **Piège classique** : croire qu'un bon détecteur donne de bonnes alarmes.
>
> **Copie fautive.** « Il trouve 90 % des défauts. Une alarme est donc vraie à 90 %. »
>
> **Diagnostic.** On confond « alarme sachant défaut » et « défaut sachant alarme ».
>
> **Correction.** Avec 1 % de machines en défaut et 5 % de fausses alarmes, la réponse est 15 %.

> **Piège n°2** : comparer des mesures prises dans des conditions différentes.
>
> **Copie fautive.** « La vibration a monté de moitié, le roulement est fichu. »
>
> **Diagnostic.** La machine tournait deux fois plus vite.
>
> **Correction.** Même vitesse, même charge, même point, puis on compare.

> **Piège n°3** : suivre un seul indicateur.
>
> **Copie fautive.** « Le facteur de crête redescend, le roulement va mieux. »
>
> **Diagnostic.** Un roulement ne guérit pas. Les chocs sont devenus si nombreux que la valeur efficace a rattrapé le pic.
>
> **Correction.** On lit les deux courbes ensemble.

> **Piège n°4** : donner une date sans fourchette.
>
> **Copie fautive.** « La panne aura lieu le 14 mars. »
>
> **Diagnostic.** Un dixième de millimètre par seconde d'erreur déplace la date de plusieurs semaines.
>
> **Correction.** « Entre 4 et 7 semaines. On intervient avant la quatrième. »

> **Piège n°5** : prévoir sans préparer.
>
> **Copie fautive.** « Nous savions depuis un mois que la pompe allait casser. »
>
> **Diagnostic.** Personne n'a commandé la pièce.
>
> **Correction.** Chaque alerte confirmée ouvre un bon de travail, avec un nom et une date.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Surveiller ou non ?

**Difficulté : 1/5**

Pour chaque organe, choisir : attendre la panne, changer à date fixe, garder une pièce en stock, ou surveiller.

- **a.** Le voyant d'un écran de contrôle, doublé par un message.
- **b.** Le roulement d'une pompe unique, qui chauffe des semaines avant de casser.
- **c.** La carte électronique d'un robot, qui casse sans prévenir.
- **d.** Une courroie bon marché, qui s'use toujours en 8 à 9 mois.
- **e.** Un extincteur.

**Solution**

| Organe | Choix | Raison |
|---|---|---|
| a | attendre la panne | sans conséquence |
| b | surveiller | elle prévient, et la panne coûte cher |
| c | garder une pièce | aucun signe à mesurer |
| d | date fixe, à 7 mois | usure régulière, pièce bon marché |
| e | contrôle obligatoire, à date fixe | protection des personnes |

**À retenir.** Quatre organes sur cinq n'ont pas besoin de capteur. C'est souvent le cas dans une usine.

## Exercice 2 — Fort ou inquiétant ?

**Difficulté : 2/5**

On relève huit valeurs de vibration sur deux machines, en mm/s.

- Machine A : 3, −3, 3, −3, 3, −3, 3, −3.
- Machine B : 1, −1, 1, −1, 1, −1, 5, −5.

1. Calculer la moyenne de chaque série. Que montre-t-elle ?
2. Calculer les deux valeurs efficaces.
3. Calculer les deux facteurs de crête.
4. Quelle machine vibre le plus fort ? Laquelle faut-il ouvrir en premier ?

**Solution**

1. Les deux moyennes valent **0**. Elles ne montrent rien.

2. Pour A : $v_{\text{eff}} = \sqrt{\dfrac{8 \times 9}{8}} = 3$ mm/s. Pour B : $v_{\text{eff}} = \sqrt{\dfrac{6 \times 1 + 2 \times 25}{8}} = \sqrt{7} \approx 2{,}65$ mm/s.

3. Pour A : $F_c = 3/3 = 1$. Pour B : $F_c = 5/2{,}65 \approx 1{,}9$.

4. A vibre le plus fort, de façon régulière. B donne des **chocs**. On compare chacune à sa propre référence, puis on cherche d'abord l'origine des chocs de B.

**À retenir.** Huit valeurs suffisent pour comprendre la formule. Un vrai relevé en contient des milliers.

## Exercice 3 — Une hausse suspecte

**Difficulté : 2/5**

Un technicien compare deux relevés d'un moteur.

| | Janvier | Mars |
|---|---|---|
| Valeur efficace | 1,6 mm/s | 2,4 mm/s |
| Vitesse | 1 500 tr/min | 3 000 tr/min |
| Point de mesure | palier avant | palier avant |
| Moteur | chaud | froid, démarré depuis 2 minutes |

1. De combien la valeur a-t-elle augmenté, en pourcentage ?
2. Peut-on conclure à une usure ? Citer deux raisons.
3. Que demander au technicien ?
4. À 1 500 tr/min et à chaud, il trouve 1,7 mm/s. Que décider ?

**Solution**

1. $2{,}4/1{,}6 = 1{,}5$ : la hausse est de **50 %**.

2. Non. La vitesse a doublé, et le moteur était froid. Chaque différence peut suffire à expliquer la hausse.

3. Refaire la mesure à 1 500 tr/min, moteur chaud. Garder aussi celle de 3 000 tr/min : elle devient la référence **pour cette vitesse**.

4. La hausse n'est plus que de 6 %. On continue la surveillance normale.

**À retenir.** Les conditions font partie de la mesure. On les écrit dans la même ligne.

## Exercice 4 — Toutes les combien de semaines ?

**Difficulté : 3/5**

Un filtre se bouche en 6 semaines après le premier signe. Le filtre neuf arrive en 3 semaines, et il faut 1 semaine pour organiser l'arrêt.

1. Quel est l'intervalle maximal entre deux mesures ?
2. On garde un filtre en stock. Que devient cet intervalle ?
3. Un roulement prévient 10 jours avant la panne. On le mesure une fois par mois, soit tous les 30 jours. Quelle est la probabilité de voir le défaut ?
4. On veut toujours garder 7 jours pour agir sur ce roulement. Quel intervalle faut-il ? Que proposer ?

**Solution**

1. $L = 3 + 1 = 4$ semaines, donc $\tau \leq d - L = 6 - 4 = 2$ semaines.

2. $L = 1$ semaine, donc $\tau \leq 5$ semaines. Il faut deux fois et demie moins de mesures.

3. Le défaut est visible pendant 10 jours. Une mesure tombe dans cette période 10 fois sur 30 : la probabilité vaut **1/3**. Deux défauts sur trois passent inaperçus.

4. $\tau \leq 10 - 7 = 3$ jours. Une ronde tous les 3 jours est lourde. Un capteur **fixe**, relié à la supervision, devient ici raisonnable.

**À retenir.** Le bon intervalle ne dépend pas du calendrier. Il dépend de la vitesse du défaut et de celle du fournisseur.

## Exercice 5 — Combien cela rapporte-t-il ?

**Difficulté : 3/5**

Une pompe tombe en panne une fois tous les deux ans. Une panne subie coûte 12 000 €. Une intervention préparée coûte 2 500 €. La surveillance trouverait 80 % des défauts, pour 1 500 € par an.

1. Calculer le coût annuel sans surveillance.
2. Calculer le coût annuel avec surveillance.
3. À partir de combien de pannes par an la surveillance est-elle rentable ?
4. Une pompe identique tombe en panne une fois tous les dix ans. Que décider ?

**Solution**

1. $C_0 = \lambda\,c_p = 0{,}5 \times 12\,000 = 6\,000$ € par an.

2. Une panne coûte en moyenne $0{,}8 \times 2\,500 + 0{,}2 \times 12\,000 = 4\,400$ €. Donc $C_1 = 0{,}5 \times 4\,400 + 1\,500 = 3\,700$ €. On gagne **2 300 € par an**.

3. Il faut $12\,000\,\lambda > 4\,400\,\lambda + 1\,500$, donc $\lambda > 1\,500/7\,600 \approx 0{,}20$. C'est environ une panne tous les **5 ans**.

4. $\lambda = 0{,}1$ est sous la limite : la surveillance coûterait plus qu'elle ne rapporte. On garde une pièce en stock, sauf si la panne met quelqu'un en danger.

**À retenir.** La même pompe mérite un capteur dans un atelier et pas dans l'autre. C'est la fréquence des pannes qui décide.

## Exercice 6 — L'équipe n'écoute plus

**Difficulté : 4/5**

Un système surveille 500 moteurs. Chaque mois, 2 % ont un défaut. L'alarme sonne pour 95 % des moteurs en défaut et pour 10 % des moteurs sains.

1. Combien d'alarmes par mois ? Combien sont vraies ?
2. Calculer $V$, la part des alarmes vraies.
3. On confirme chaque alarme par une seconde mesure, avec les mêmes performances. On suppose les erreurs indépendantes. Que devient $V$ ?
4. Combien de défauts échappent aux deux mesures, en moyenne ?
5. L'hypothèse d'indépendance est-elle réaliste ? Que faire ?

**Solution**

1. Il y a 10 moteurs en défaut et 490 sains. On attend $9{,}5 + 49 = 58{,}5$ alarmes, dont **9,5 vraies**.

2. $V = \dfrac{p\,S}{p\,S + (1 - p)\,f} = \dfrac{9{,}5}{58{,}5} \approx 16$ %. Cinq visites sur six sont inutiles.

3. Il reste $9{,}5 \times 0{,}95 = 9{,}025$ alarmes vraies et $49 \times 0{,}1 = 4{,}9$ fausses. Donc $V = \dfrac{9{,}025}{13{,}925} \approx 65$ %.

4. $10 - 9{,}025 \approx 1$ défaut par mois. Confirmer réduit les fausses alarmes, mais laisse passer un peu plus de défauts : 1 au lieu de 0,5.

5. Rarement. Un capteur mal fixé se trompe deux fois de la même façon. On confirme donc avec une **autre** grandeur : la température, le bruit ou un examen de l'huile.

![Exercice 6 : 58,5 alarmes à la première mesure, dont 9,5 vraies ; 13,9 alarmes après confirmation, dont 9 vraies ; la part des alarmes vraies passe de 16 à 65 pour cent](img/pred-ex-confirmer.svg)

**À retenir.** Une alarme ignorée ne protège personne. Réduire les fausses alarmes est un travail de sécurité, pas de confort.

## Exercice 7 — Une date et sa fourchette (exercice pivot : le logarithme)

**Difficulté : 5/5**

La vibration d'une pompe vaut 2,0 mm/s en semaine 0 et 2,6 mm/s en semaine 5. Le seuil d'arrêt est de 4,5 mm/s. On suppose une croissance exponentielle. Chaque mesure est juste à 0,1 mm/s près. La pièce arrive en 3 semaines.

**Rappel.** Le logarithme transforme un rapport en différence : $\ln \dfrac{a}{b} = \ln a - \ln b$. Voir le cours [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md).

1. Calculer $a$, puis le temps restant à partir de la semaine 5.
2. Refaire le calcul avec 1,9 puis 2,7, et avec 2,1 puis 2,5. Donner la fourchette.
3. En semaine 10, on mesure 3,4 mm/s. Refaire les trois calculs, entre les semaines 0 et 10.
4. Pourquoi la fourchette se resserre-t-elle ?
5. Quand commander la pièce ? Quand intervenir ?

**Solution**

1. $a = \dfrac{1}{5} \ln \dfrac{2{,}6}{2{,}0} \approx 0{,}0525$. Puis $t_s = \dfrac{1}{0{,}0525} \ln \dfrac{4{,}5}{2{,}6} \approx 10{,}5$ semaines.

2. On trouve 7,3 semaines dans le premier cas et 16,9 dans le second. La fourchette va de **7 à 17 semaines**.

3. Au centre : $a = \dfrac{1}{10} \ln \dfrac{3{,}4}{2{,}0} \approx 0{,}0531$, et $t_s = \dfrac{1}{0{,}0531} \ln \dfrac{4{,}5}{3{,}4} \approx 5{,}3$ semaines. Avec 1,9 et 3,5, on trouve 4,1. Avec 2,1 et 3,3, on trouve 6,9. La fourchette va de **4 à 7 semaines**.

4. L'erreur de 0,1 mm/s ne change pas, mais la hausse mesurée passe de 0,6 à 1,4 mm/s. La pente est donc mieux connue. De plus, on prolonge moins loin.

5. En semaine 10, il reste 4 semaines au plus court, et la pièce en demande 3. On la commande **tout de suite**, et l'on intervient en semaine 13. En semaine 5, rien ne pressait.

![Exercice 7 : deux éventails de prévision ; depuis la semaine 5 le seuil est atteint entre les semaines 12 et 22 ; depuis la semaine 10, entre les semaines 14 et 17](img/pred-ex-fourchette.svg)

**À retenir.** Une prévision se refait à chaque mesure. Plus l'échéance approche, plus elle est précise, et moins il reste de temps pour s'en servir.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Inès affirme : « Avec assez de capteurs, on peut prévoir toutes les pannes. » Vrai ou faux ? Justifiez.
2. Un défaut prévient 8 semaines avant. Il faut 5 semaines pour agir. Quel intervalle choisir ?
3. La valeur efficace est stable et le facteur de crête monte. Que soupçonner ?
4. Pourquoi la plupart des alarmes sont-elles fausses quand les défauts sont rares ?
5. Cette question vient du cours sur les réseaux. Pourquoi envoyer le maximum avec la moyenne ?

**Solution**

1. **Faux.** Certaines pièces cassent sans aucun signe. À revoir : [Règle 1](#regle-1-choisir-peu-de-machines-et-dire-pourquoi).
2. **3 semaines au plus.** À revoir : [Règle 5](#regle-5-mesurer-assez-souvent-pour-garder-du-temps).
3. **Des chocs**, par exemple un roulement qui commence à s'écailler. À revoir : [Règle 3](#regle-3-choisir-un-indicateur-qui-voit-le-defaut).
4. **Les machines saines sont très nombreuses**, et une petite part d'entre elles suffit. À revoir : [Règle 7](#regle-7-compter-les-fausses-alarmes).
5. **La moyenne efface les pointes.** À revoir : [Réseaux industriels et supervision](reseaux-industriels-supervision.md).

## L'essentiel

- On surveille ce qui se dégrade, se mesure et laisse le temps d'agir.
- La référence se prend quand la machine va bien.
- Deux indicateurs : la valeur efficace pour la force, le facteur de crête pour les chocs.
- Intervalle entre deux mesures :
  - $\boldsymbol{\tau \leq d - L}$
- Temps restant quand un défaut accélère :
  - $\boldsymbol{t_s = \dfrac{1}{a} \ln \dfrac{s}{x_0}}$
- Part des alarmes vraies :
  - $\boldsymbol{V = \dfrac{p\,S}{p\,S + (1 - p)\,f}}$
- Une alarme se confirme par une autre grandeur.
- Une date se donne avec sa fourchette, et l'on agit avant la plus proche.
- Image mentale : la gomme du pneu, que l'on mesure avant les vacances.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir un organe | quatre questions, un « non » suffit à écarter | Règle 1 |
| Pouvoir comparer | mesure de référence et conditions | Règle 2 |
| Voir un défaut | $v_{\text{eff}}$ et $F_c$ ensemble | Règle 3 |
| Décider d'avance | seuil d'alerte, seuil d'arrêt | Règle 4 |
| Régler les mesures | $\tau \leq d - L$ | Règle 5 |
| Donner une date | $\ln(s/x_0)/a$, avec fourchette | Règle 6 |
| Juger une alarme | $V$, puis confirmation | Règle 7 |
| Justifier la dépense | $C_0$ contre $C_1$ | Règle 8 |
| Progresser | ouvrir la pièce, corriger les seuils | Règle 9 |

# Ressources et liens

## Sources du cours

- [Younes Debbah, *Mécanique de vibration*, université des Frères Mentouri, Constantine](https://fac.umc.edu.dz/ista/pdf/cours/Cours-TD-Meca6-%20Debbah%20Younes.pdf) : valeur efficace, facteur de crête, alarme tardive.
- [Omar Djebili, *Contribution à la maintenance prédictive par analyse vibratoire*, thèse, université de Reims, 2013](https://theses.fr/2013REIMS030.pdf) : indicateurs de vibration et leur évolution avec le défaut.
- [Fiche de la norme ISO 20816-3:2022 (boutique AFNOR, en anglais)](https://www.boutique.afnor.org/en-gb/standard/iso-2081632022/mechanical-vibration-measurement-and-evaluation-of-machine-vibration-part-3/xs139813/335798) : vibrations des machines industrielles. Norme payante, non lue ici.
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : probabilités conditionnelles.
- [*Équations différentielles*, Exo7](https://exo7.emath.fr/cours/ch_equadiff.pdf) : croissance exponentielle.

## Vidéos et liens

- [Vidéos : analyse vibratoire d'un roulement (YouTube)](https://www.youtube.com/results?search_query=analyse+vibratoire+roulement+maintenance+conditionnelle)
- [Vidéos : probabilités conditionnelles et faux positifs (YouTube)](https://www.youtube.com/results?search_query=faux+positifs+probabilites+conditionnelles+bayes)
- [Capteurs et mesure](../../physique/fil-5-electricite-signaux/capteurs-mesure.md) : justesse et fidélité d'une mesure.
- [Plans d'échantillonnage](../../mathematiques/fil-4-statistiques/plans-echantillonnage-controle-reception.md) : deux autres façons de se tromper.
