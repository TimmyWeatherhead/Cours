---
id: Timmy-MAT-STA-FIAB-001
titre: Fiabilité : R(t), MTBF et la courbe en baignoire
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, fiabilité, MTBF, taux de défaillance, Weibull, maintenance]
metiers: [Maintenance, Qualité, Acquisition de moyens industriels, Aéronautique, Ferroviaire]
ordre: 7
resume: La fiabilité est la probabilité qu'une machine fonctionne encore après un certain temps. Ce cours apprend à la calculer, à estimer la durée moyenne entre deux pannes et à choisir le bon moment pour changer une pièce qui s'use.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [maîtrise statistique des procédés (MSP) et capabilité](msp-capabilite.md), [estimation et tests (F115)](estimation-tests-hypothese.md), [calcul intégral (F211)](../fil-1-linearite/calcul-integral.md) · **Sert à** : maintenance préventive, sûreté de fonctionnement, dimensionnement de parcs machines (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Exploiter », niveau 2 : « Utiliser les outils permettant d'évaluer les performances » ; repère : fiches F115 « Mathématiques : probabilités / statistiques » (lois binomiale et normale ; la loi exponentielle n'y figure pas) et F334 « Qualité - Maintenance » (module Management : « comprendre les conséquences des défaillances ») du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- estimer un taux de panne et une durée moyenne de bon fonctionnement (MTBF) (exercices 1 et 2) ;
- calculer la fiabilité d'éléments en série ou en parallèle (exercices 3 et 4) ;
- décrire une pièce qui s'use avec la loi de Weibull (exercice 5) ;
- choisir quand remplacer une pièce avant la casse (exercice 6) ;
- comparer le coût moyen de plusieurs solutions (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## De la cote au temps

<!-- zone-niveau cote-au-temps : Terminale → BAC+2 -->
::: niveau Terminale
Dans un atelier, on juge une machine de deux façons : par ses pièces (leur cote est-elle dans la tolérance ?) ou par sa durée de vie (marche-t-elle encore après $t$ heures ?). La **fiabilité** répond à la seconde question.

On met en service 100 machines identiques. On note $R(t)$ la proportion de celles qui marchent encore au bout de $t$ heures : c'est aussi la probabilité qu'une machine prise au hasard marche encore.

À la mise en service, toutes marchent : $R(0) = 1$. Ensuite, $R$ est une fonction décroissante qui tend vers 0. Par exemple, si $R(10\,000) \approx 0{,}37$, il reste environ 37 machines sur 100 en marche après 10 000 h.
:::

::: niveau BAC+1
Deux façons de juger une machine :

- **Conformité.** Elle juge **une cote** : quelle proportion de pièces est dans la tolérance (avec la [loi normale](loi-normale-echantillonnage.md)) ?
- **Fiabilité.** Elle juge **le temps** : quelle proportion d'équipements fonctionne encore après $t$ heures ?

On appelle $T$ la durée de vie, en heures, d'un équipement pris au hasard : c'est une variable aléatoire continue. La **fiabilité** est la fonction $R(t) = P(T > t)$, la probabilité de survie.

Elle vaut $R(0) = 1$, décroît et tend vers 0. Exemple : si $R(10\,000) \approx 0{,}37$, environ 37 machines sur 100 marchent encore après 10 000 h.
:::

::: niveau BAC+2
Deux façons de juger une machine :

- **Capabilité.** Elle juge **une cote** : quelle proportion de pièces est dans la tolérance ?
- **Fiabilité.** Elle juge **le temps** : quelle proportion d'équipements fonctionne encore après $t$ heures ?

La réponse est une fonction $R(t)$, la **fiabilité** ou probabilité de survie. Elle part de $R(0) = 1$ (tout fonctionne à la mise en service) et descend vers 0.
:::

::: facile
La **fiabilité** regarde le temps.
Combien de machines marchent encore après un certain temps ?
Au début, toutes les machines marchent.
Ensuite, ce nombre baisse.
:::

## Le taux de défaillance et la courbe en baignoire

<!-- zone-niveau courbe-baignoire : Terminale → BAC+2 -->
::: niveau Terminale
Le **taux de défaillance** $\lambda(t)$ est la proportion, parmi les machines encore en marche à l'instant $t$, de celles qui tombent en panne pendant l'heure qui suit. Par exemple, $\lambda = 0{,}0001$ par heure : sur 10 000 machines en marche, environ une tombe en panne dans l'heure.

Au cours de la vie d'un parc de machines, la fonction $\lambda$ dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : $\lambda$ est décroissante.
- **Vie utile.** Les pannes arrivent au hasard : $\lambda$ est constante.
- **Usure.** Roulements, courroies, joints se fatiguent : $\lambda$ est croissante.
:::

::: niveau BAC+1
Le **taux de défaillance** $\lambda(t)$ mesure le risque de panne d'un équipement encore en marche. Pour une petite durée $\Delta t$, $\lambda(t)\,\Delta t$ est à peu près une probabilité : celle de tomber en panne entre $t$ et $t + \Delta t$, **sachant** qu'il fonctionne à l'instant $t$.

Exemple : avec $\lambda = 0{,}0001$ par heure, une machine en marche a une probabilité d'environ 0,0001 de tomber en panne dans l'heure qui suit. Au cours de la vie d'un parc, $\lambda(t)$ dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : le taux baisse.
- **Vie utile.** Les pannes arrivent au hasard, à rythme constant.
- **Usure.** Roulements, courroies, joints se fatiguent : le taux monte.
:::

::: niveau BAC+2
Le **taux de défaillance** $\lambda(t)$ dit à quel rythme tombent en panne les équipements encore en marche. Au cours de la vie d'un parc de machines, il dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : le taux baisse.
- **Vie utile.** Les pannes arrivent au hasard, à rythme constant.
- **Usure.** Roulements, courroies, joints se fatiguent : le taux monte.
:::

::: facile
Le **taux de défaillance** donne le rythme des pannes.
Au début, les pannes baissent.
Ensuite, les pannes arrivent au hasard.
À la fin, les pièces s'usent et les pannes augmentent.
La courbe a la forme d'une **baignoire**.
:::

## Sans mémoire en vie utile

<!-- zone-niveau sans-memoire : Terminale → BAC+2 -->
::: niveau Terminale
Quand le taux $\lambda$ est constant, la proportion de machines en marche baisse comme une population de noyaux radioactifs : $R' = -\lambda R$ et $R(0) = 1$. Cette équation différentielle donne $R(t) = e^{-\lambda t}$. Le modèle s'appelle la **loi exponentielle** : on la voit en Terminale dans l'option mathématiques complémentaires, pas en spécialité.

Exemple avec $\lambda = 0{,}0001$ : une machine neuve tient 1 000 h avec la probabilité $R(1\,000) = e^{-0{,}1} \approx 0{,}90$. Prenons maintenant une machine qui a déjà tourné 1 000 h. Elle tient 1 000 h de plus avec la probabilité conditionnelle :

$$\frac{R(2\,000)}{R(1\,000)} = \frac{e^{-0{,}2}}{e^{-0{,}1}} = e^{-0{,}1} \approx 0{,}90$$

On divise par $R(1\,000)$, car toute machine qui tient 2 000 h a d'abord tenu 1 000 h.

C'est la même valeur : la loi est **sans mémoire**. Une machine ancienne n'est pas plus fragile qu'une neuve, et la remplacer ne sert à rien. En usure, c'est faux : une pièce neuve est bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

::: niveau BAC+1
Quand le taux est constant, la durée de vie $T$ suit la **loi exponentielle** de paramètre $\lambda$ : $P(T > t) = e^{-\lambda t}$. Elle est **sans mémoire** : $P_{T > s}(T > s + t) = P(T > t)$ pour tous $s \geqslant 0$ et $t \geqslant 0$.

Exemple avec $\lambda = 0{,}0001$ : un composant qui a déjà tourné 1 000 h tient 1 000 h de plus avec la probabilité $e^{-0{,}2}/e^{-0{,}1} = e^{-0{,}1} \approx 0{,}90$, comme un neuf. Il n'est ni plus ni moins fragile, et le remplacer ne sert à rien.

Ce n'est plus vrai en période d'usure : une pièce neuve est alors bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

::: niveau BAC+2
Quand le taux est constant, la loi des durées de vie est la **loi exponentielle**. Elle est **sans mémoire** : un composant qui a déjà tourné 1 000 h n'est ni plus ni moins fragile qu'un neuf, et le remplacer ne sert à rien.

Ce n'est plus vrai en période d'usure : une pièce neuve est alors bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

```mermaid
flowchart TB
    J["Jeunesse :<br/>λ décroît"] --> U["Vie utile :<br/>λ constant"]
    U --> V["Usure :<br/>λ croît"]
    U --> E["Loi exponentielle<br/>R = e^(−λt)"]
    V --> W["Loi de Weibull,<br/>β > 1"]
    W --> P["Maintenance<br/>préventive"]
```

> **À retenir** : en vie utile, les pannes arrivent **au hasard** à rythme constant $\lambda$ ; en usure, le risque grandit avec l'âge. Le remplacement préventif devient alors rentable, si une casse coûte bien plus cher qu'un changement prévu.

![Courbe en baignoire du taux de défaillance : jeunesse (λ décroît), vie utile (λ constant, loi exponentielle), usure (λ croît)](img/fia-baignoire.svg)

::: facile
Au milieu de la vie, les pannes arrivent au hasard.
Une pièce ancienne est aussi solide qu'une pièce neuve.
On dit que la loi est **sans mémoire**.
Quand les pièces s'usent, on les change avant la panne.
:::

# Les formules

## La fiabilité en vie utile

Pour un taux de défaillance constant $\lambda$ (en pannes par heure) :

$$R(t) = e^{-\lambda t}$$

La probabilité d'être déjà en panne, la **défaillance**, est le complément à 1 :

$$F(t) = 1 - R(t) = 1 - e^{-\lambda t}$$

$R(t)$ est la probabilité de fonctionner **encore** à l'instant $t$ ; $F(t)$, la probabilité d'être **déjà** tombé en panne : ce sont deux événements contraires.

**Ce que cela représente.**

- **Données.** $\lambda = 0{,}0001$ par heure ; on lit le dessin à $t = 10\,000$ h.
- **Méthode.** La verticale de hauteur 1 se partage entre la zone verte sous la courbe (en marche, $R$) et la zone rouge au-dessus (en panne, $F$) : $R + F = 1$.
- **Résultat.** On obtient :

  $$R(10\,000) = e^{-0{,}0001 \times 10\,000} = e^{-1} \approx 0{,}37 \qquad F \approx 1 - 0{,}37 = 0{,}63$$

- **Interprétation.** Après 10 000 h, près des deux tiers des équipements sont déjà tombés en panne.

![R(t) = e^(−0,0001 t) de 0 à 30 000 h : zone verte sous la courbe (en marche), zone rouge au-dessus (en panne) ; à 10 000 h, R ≈ 0,37 et F ≈ 0,63](img/fia-R.svg)

::: demonstration Un taux constant donne une exponentielle

**Données.** $R(t)$ est la probabilité de fonctionner encore à l'instant $t$, avec $R(0) = 1$ ; le taux de défaillance est $\lambda(t) = -\frac{R'(t)}{R(t)}$ ; en vie utile, il est constant, égal à $\lambda$.

**On cherche.** L'expression de $R(t)$, puis celle de $F(t)$.

**Raisonnement.** Démonstration directe : on cherche une fonction de dérivée nulle, donc constante.

**Étape 1, la fiabilité.** Le taux constant donne l'équation $R'(t) = -\lambda\,R(t)$.

:::: calcul La fonction R
- [3] On pose $g(t) = R(t)\,e^{\lambda t}$ et on dérive ce produit :

  $$g'(t) = R'(t)\,e^{\lambda t} + \lambda\,R(t)\,e^{\lambda t}$$

- [4] On remplace $R'(t)$ par $-\lambda\,R(t)$ ; les deux termes s'annulent :

  $$g'(t) = -\lambda\,R(t)\,e^{\lambda t} + \lambda\,R(t)\,e^{\lambda t} = 0$$

- [4] La fonction $g$ est constante, donc égale à sa valeur en 0 :

  $$R(t)\,e^{\lambda t} = g(0) = R(0) = 1$$

- [1] On multiplie les deux membres par $e^{-\lambda t}$ :

  $$R(t) = e^{-\lambda t}$$

::::

**Étape 2, la défaillance.** « Être déjà en panne » est le contraire de « fonctionner encore » :

$$F(t) = 1 - R(t) = 1 - e^{-\lambda t}$$

**Conclusion.** Avec un taux constant, la fiabilité est une exponentielle décroissante. Le produit $\lambda t$ est sans unité, car $\lambda$ est en pannes par heure et $t$ en heures ; $R$ et $F$ sont des probabilités.

**Source.** [Larry Leemis, *Probability Models and Statistical Methods in Reliability*, College of William and Mary, 2000 (en anglais), partie 4, loi exponentielle](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf)

:::

## La MTBF, une aire

La **MTBF** (*mean time between failures*) est la durée moyenne de bon fonctionnement. Pour une pièce qu'on remplace au lieu de la réparer, on parle aussi de durée moyenne jusqu'à la panne (MTTF, *mean time to failure*). Le calcul est le même.

La MTBF est l'aire sous la courbe de fiabilité, une intégrale impropre (fiche F211) :

$$\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t$$

En vie utile :

$$\text{MTBF} = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{e^{-\lambda t}}{\lambda}\right]_0^{+\infty} = 0 - \left(-\frac{1}{\lambda}\right) = \frac{1}{\lambda}$$

À l'âge $t = 1/\lambda$, on a donc $R(\text{MTBF}) = e^{-1} \approx 0{,}37$. Ces deux résultats demandent un taux constant ; l'aire sous $R$, elle, donne la MTBF pour toutes les lois.

**Ce que cela représente.**

- **Données.** L'aire bleue sous $R(t) = e^{-0{,}0001\,t}$ et le rectangle orange de hauteur 1 et de largeur $1/\lambda = 10\,000$ h.
- **Méthode.** Le creux au-dessus de la courbe avant 10 000 h et la queue bleue après 10 000 h ont la même aire :

  $$\frac{e^{-1}}{\lambda} \approx 3\,679 \text{ h}$$

- **Résultat.** Ils se compensent, donc l'aire bleue est celle du rectangle :

  $$\int_0^{+\infty} e^{-0{,}0001\,t}\,\mathrm{d}t = 1 \times 10\,000 = 10\,000 \text{ h}$$

- **Interprétation.** La MTBF est une **moyenne** : beaucoup d'équipements tombent avant, d'autres durent bien plus longtemps.

![Aire bleue sous R(t) = e^(−0,0001 t) de 0 à 40 000 h, et rectangle orange pointillé de hauteur 1 et de largeur 10 000 h, de même aire](img/fia-mtbf.svg)

::: demonstration La durée moyenne est l'aire sous la fiabilité

**Données.** $T$ est la durée de bon fonctionnement, de densité $f(t) = F'(t) = -R'(t)$ ; on suppose que $A\,R(A)$ tend vers 0 quand $A$ tend vers $+\infty$.

**On cherche.** L'espérance de $T$, puis sa valeur en vie utile.

**Raisonnement.** Démonstration directe : une intégration par parties, puis une limite.

**Étape 1, l'espérance et l'aire.** L'espérance est la moyenne des durées, pondérée par la densité.

:::: calcul De l'espérance à l'aire
- [3] On s'arrête d'abord à une durée $A > 0$, et on intègre par parties :

  $$\int_0^A t\,f(t)\,\mathrm{d}t = \Big[-t\,R(t)\Big]_0^A + \int_0^A R(t)\,\mathrm{d}t$$

- [4] Le crochet vaut $-A\,R(A)$, qui tend vers 0. On fait tendre $A$ vers $+\infty$ :

  $$E(T) = \int_0^{+\infty} R(t)\,\mathrm{d}t$$

- [1] En vie utile, une primitive de $e^{-\lambda t}$ est $-\frac{1}{\lambda}e^{-\lambda t}$ :

  $$E(T) = \lim_{A \to +\infty} \frac{1 - e^{-\lambda A}}{\lambda} = \frac{1}{\lambda}$$

::::

**Étape 2, l'hypothèse en vie utile.** L'exponentielle l'emporte sur $A$ : $A\,e^{-\lambda A}$ tend bien vers 0.

**Conclusion.** La MTBF est l'aire sous la courbe de fiabilité. En vie utile, elle vaut $\frac{1}{\lambda}$, en heures.

**Source.** [Larry Leemis, *Probability Models and Statistical Methods in Reliability*, College of William and Mary, 2000 (en anglais), partie 3, moyenne (MTTF ou MTBF)](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf)

:::

## La loi de Weibull

Quand le taux varie avec le temps, on utilise la loi de Weibull, de paramètre d'échelle $\eta$ (en heures) et de forme $\beta$ :

$$R(t) = e^{-(t/\eta)^{\beta}} \qquad \lambda(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$$

Si $\beta < 1$, le taux décroît (jeunesse) ; si $\beta = 1$, il est constant et l'on retrouve la loi exponentielle avec $\lambda = 1/\eta$ ; si $\beta > 1$, il croît (usure).

**Ce que cela représente.**

- **Données.** Trois lois de Weibull de même échelle $\eta = 5\,000$ h et de formes $\beta = 0{,}5$ (orange), $1$ (vert), $3$ (rouge).
- **Méthode.** On remplace $t$ par $\eta$ : $R(\eta) = e^{-(\eta/\eta)^{\beta}} = e^{-1} \approx 0{,}37$ quel que soit $\beta$.
- **Résultat.** Les trois courbes passent par le point $(5\,000 \,;\, e^{-1})$, avec $e^{-1} \approx 0{,}37$ ; à droite, le taux vert est constant, $\lambda = 1/\eta = 0{,}0002$.
- **Interprétation.** Avec $\beta = 3$, presque rien ne casse avant 2 000 h, puis tout casse vite : le taux monte. Avec $\beta = 0{,}5$, beaucoup cassent tout de suite et les survivants durent : le taux descend.

![1. R(t) pour β = 0,5, 1 et 3, η = 5 000 h, toutes égales à e⁻¹ ≈ 0,37 en t = 5 000. 2. Taux λ(t) : décroissant pour β = 0,5, constant 0,0002 pour β = 1, croissant pour β = 3](img/fia-weibull.svg)

::: demonstration Le taux de défaillance d'une loi de Weibull

**Données.** $R(t) = e^{-(t/\eta)^{\beta}}$ pour $t > 0$, avec $\eta > 0$ et $\beta > 0$ ; le taux est $\lambda(t) = -\frac{R'(t)}{R(t)}$.

**On cherche.** $\lambda(t)$, puis son sens de variation.

**Raisonnement.** Démonstration directe : on dérive une fonction composée, puis on regarde le signe de l'exposant.

**Étape 1, le taux.** On dérive $R$, puis on divise par $R$.

:::: calcul Le taux de défaillance
- [3] La dérivée de $\left(\frac{t}{\eta}\right)^{\beta}$ est $\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$. La dérivée de l'exponentielle composée est donc :

  $$R'(t) = -\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1} R(t)$$

- [4] On change le signe :

  $$-R'(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1} R(t)$$

- [1] On divise par $R(t)$, qui n'est jamais nul :

  $$\lambda(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$$

::::

**Étape 2, le sens de variation.** Le taux est une puissance de $t$, d'exposant $\beta - 1$ :

- si $\beta < 1$, l'exposant est négatif : le taux diminue ;
- si $\beta = 1$, l'exposant est nul : le taux est constant, égal à $\frac{1}{\eta}$ ;
- si $\beta > 1$, l'exposant est positif : le taux augmente.

**Conclusion.** Le seul signe de $\beta - 1$ dit dans quelle partie de la baignoire on se trouve. Le taux s'exprime en pannes par heure, car $\eta$ est en heures et $\beta$ sans unité.

**Source.** [Chong Ma, *Reliability and Lifetime Distributions*, université de Caroline du Sud, 2017 (en anglais), partie « Reliability Functions »](https://people.stat.sc.edu/chongm/STAT509/STAT509_Lecture%204.pdf)

:::

## Un système en série

Un système **en série** tombe en panne dès qu'un seul de ses composants tombe. Il fonctionne si tous fonctionnent. On suppose les composants **indépendants** : la panne de l'un ne change pas le risque des autres. Alors :

$$R_{\text{sys}}(t) = R_1(t) \times R_2(t) \times \dots$$

En vie utile, les exponentielles se multiplient et les taux **s'additionnent** :

$$e^{-\lambda_1 t} \times e^{-\lambda_2 t} = e^{-(\lambda_1 + \lambda_2) t} \qquad \lambda_{\text{sys}} = \lambda_1 + \lambda_2 + \dots$$

**Ce que cela représente.**

- **Données.** Composant 1, $\lambda_1 = 0{,}0001$ (bleu), et composant 2, $\lambda_2 = 0{,}0002$ (orange), en série ; on lit à 5 000 h.
- **Méthode.** On multiplie les fiabilités, ce qui additionne les taux : $\lambda_{\text{sys}} = 0{,}0001 + 0{,}0002 = 0{,}0003$.
- **Résultat.** On obtient :

  $$R_1 \times R_2 \approx 0{,}607 \times 0{,}368 \approx 0{,}223 \approx e^{-0{,}0003 \times 5\,000}$$

- **Interprétation.** La courbe violette passe sous les deux autres : chaque composant ajouté, s'il peut tomber en panne, rend la chaîne moins fiable.

![Deux blocs en série, λ₁ = 0,0001 et λ₂ = 0,0002 ; courbes R₁ (bleu), R₂ (orange) et système (violet, λ = 0,0003) ; à 5 000 h, ≈ 0,607, ≈ 0,368 et ≈ 0,223](img/fia-serie.svg)

::: demonstration Les fiabilités se multiplient, les taux s'additionnent

**Données.** $n$ composants en série, indépendants, de fiabilités $R_1, \ldots, R_n$ et de durées de vie $T_1, \ldots, T_n$.

**On cherche.** La fiabilité du système, puis son taux en vie utile.

**Raisonnement.** Démonstration directe : on traduit « en série » par une intersection d'événements indépendants.

**Étape 1, la fiabilité.** Le système fonctionne encore à l'instant $t$ si tous les composants durent plus que $t$. Les événements sont indépendants, donc on multiplie :

$$R_{\text{sys}}(t) = P(T_1 > t) \times \cdots \times P(T_n > t) = R_1(t) \times \cdots \times R_n(t)$$

**Étape 2, le taux en vie utile.** Chaque facteur est une exponentielle.

:::: calcul Le taux du système
- [3] On remplace chaque fiabilité par son expression :

  $$R_{\text{sys}}(t) = e^{-\lambda_1 t} \times \cdots \times e^{-\lambda_n t}$$

- [4] Un produit d'exponentielles additionne les exposants :

  $$R_{\text{sys}}(t) = e^{-\lambda_1 t - \cdots - \lambda_n t}$$

- [1] On met $-t$ en facteur :

  $$R_{\text{sys}}(t) = e^{-(\lambda_1 + \cdots + \lambda_n)\,t}$$

::::

On reconnaît une loi exponentielle, de taux $\lambda_{\text{sys}} = \lambda_1 + \cdots + \lambda_n$.

**Conclusion.** Chaque fiabilité est au plus égale à 1 : la chaîne n'est jamais plus fiable que son plus faible composant. Les taux, en pannes par heure, s'additionnent.

**Source.** [Larry Leemis, *Probability Models and Statistical Methods in Reliability*, College of William and Mary, 2000 (en anglais), partie 2, systèmes en série](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf)

:::

| Symbole | Signification | Remarque |
|---|---|---|
| $R(t)$ | probabilité de fonctionner encore à $t$ | $R(0) = 1$, $R(+\infty) = 0$ |
| $F(t) = 1 - R(t)$ | probabilité d'être tombé en panne avant $t$ | événement contraire |
| $\lambda$ | taux de défaillance, par heure | constant en vie utile |
| MTBF | durée moyenne de bon fonctionnement, en heures | $\int_0^{+\infty} R(t)\,\mathrm{d}t$, soit $1/\lambda$ en vie utile |
| $\eta$, $\beta$ | échelle et forme de Weibull | $\beta$ dit le régime : jeunesse, vie utile, usure |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Loi normale :<br/>une cote"] --> E["Estimation<br/>(F115)"]
    E --> M["MSP : surveiller<br/>la production"]
    M --> F["Fiabilité :<br/>le temps"]
    I["Intégrale impropre<br/>(F211)"] --> F
    F --> P["Maintenance<br/>préventive"]
```

La fiabilité change la **variable** du fil rouge 4 : au lieu de « quelle proportion de pièces est conforme ? », on demande « quelle proportion d'équipements survit à $t$ heures ? ». Les outils restent les mêmes :

- **Probabilités.** Événement contraire : $F = 1 - R$.
- **Estimation.** L'[estimation](estimation-tests-hypothese.md) sur un échantillon donne $\lambda$, $\eta$ et $\beta$ (on relève les durées de vie de quelques composants, jamais de tous).
- **Intégrale.** L'[intégrale](../fil-1-linearite/calcul-integral.md) du fil 1 calcule la MTBF, comme elle calculait les aires sous la cloche de la loi normale.

# Exemple travaillé

**Un composant a un taux de défaillance constant $\lambda = 0{,}0002$ par heure. Quelle est sa MTBF ? Quelle est la probabilité qu'il fonctionne encore à 1 000 h ? à 5 000 h ?**

**Étape 1, la MTBF.**

$$\text{MTBF} = \frac{1}{\lambda} = \frac{1}{0{,}0002} = 5\,000 \text{ h}$$

**Étape 2, la fiabilité à 1 000 h.**

$$R(1\,000) = e^{-0{,}0002 \times 1\,000} = e^{-0{,}2} \approx 0{,}82$$

Environ 82 composants sur 100 dépassent 1 000 h.

**Étape 3, la fiabilité à 5 000 h.**

$$R(5\,000) = e^{-0{,}0002 \times 5\,000} = e^{-1} \approx 0{,}37$$

**Étape 4, interpréter.** À l'âge de sa MTBF, un composant n'a qu'environ 37 chances sur 100 de fonctionner encore. La MTBF est une **moyenne**, pas une durée garantie.

```python run
from math import exp
lam = 0.0002
print(f"MTBF = {1 / lam:,.0f} h".replace(",", " "))
for t in (1000, 5000):
    print(f"R({t:,}) = {exp(-lam * t):.3f}".replace(",", " ").replace(".", ","))
```

![Courbe R(t) = e^(−0,0002 t) de 0 à 15 000 h ; lecture R(1 000) ≈ 0,82 en vert et R(5 000) = e⁻¹ ≈ 0,37 en rouge](img/fia-graphe-ex.svg)

**Sur le graphe.**

- **Courbe.** Elle part de $R(0) = 1$ et descend sans jamais atteindre 0.
- **Lecture verte.** $R(1\,000) = e^{-0{,}2} \approx 0{,}82$.
- **Lecture rouge.** À la MTBF, $R(5\,000) = e^{-1} \approx 0{,}37$.
- **Interprétation.** À l'âge de la MTBF, près des deux tiers des composants sont déjà tombés en panne.

# Pièges classiques

> **Piège classique** : croire qu'un composant « tiendra sa MTBF ».
>
> - **Copie fautive.** « La MTBF est de 10 000 h, donc la pompe tiendra 10 000 h. »
> - **Diagnostic.** En vie utile, $R(\text{MTBF}) = e^{-1} \approx 0{,}37$ : environ 63 % des pompes sont déjà tombées en panne à cet âge.
> - **Correction.** La MTBF est une moyenne, pas une garantie. Pour une durée donnée, on calcule $R(t)$.

> **Piège n°2** : additionner les fiabilités d'une chaîne.
>
> - **Copie fautive.** « $R_1 = 0{,}9$ et $R_2 = 0{,}8$, donc $R_{\text{sys}} = 0{,}9 + 0{,}8 = 1{,}7$. »
> - **Diagnostic.** Une probabilité ne dépasse jamais 1. En série, ce sont les **taux** qui s'additionnent.
> - **Correction.** Les fiabilités se multiplient : $0{,}9 \times 0{,}8 = 0{,}72$. La chaîne n'est jamais plus fiable que son élément le plus faible.

> **Piège n°3** : appliquer $R(t) = e^{-\lambda t}$ en période d'usure.
>
> - **Copie fautive.** « Ce roulement s'use. Je prends un taux constant, $\lambda = 1 / \text{MTBF}$. »
> - **Diagnostic.** Le taux constant ne vaut qu'en vie utile, sur le fond plat de la baignoire.
> - **Correction.** On prend une loi de Weibull avec $\beta > 1$. On estime $\beta$ et $\eta$ sur des durées de vie relevées.

> **Piège n°4** : mélanger les unités de temps.
>
> - **Copie fautive.** « $\lambda = 0{,}0001$ par heure. Sur un an, $R = e^{-0{,}0001 \times 365} \approx 0{,}96$. »
> - **Diagnostic.** Le taux est par **heure** et la durée est en **jours**.
> - **Correction.** Un an de marche continue dure 8 760 h : $R = e^{-0{,}876} \approx 0{,}42$.

> **Piège n°5** : estimer la MTBF avec les seules pièces cassées.
>
> - **Copie fautive.** « Sur dix pompes suivies 5 000 h, deux cassent, à 2 000 h et 3 000 h. La MTBF est de 2 500 h. »
> - **Diagnostic.** On oublie les huit autres, sans panne.
> - **Correction.** Sans remplacement, le temps cumulé est $8 \times 5\,000 + 2\,000 + 3\,000 = 45\,000$ h pour 2 pannes, soit 22 500 h.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Estimer la MTBF d'un parc de pompes

**Difficulté : 1/5**

**Énoncé.** Un atelier suit un parc de 12 pompes identiques. Sur un an, elles ont cumulé 60 000 h de fonctionnement et 6 pannes. Une pompe en panne est réparée, puis repart.

On suppose les pompes en vie utile : leur taux de défaillance $\lambda$ est constant.

1. Estimer $\lambda$.
2. En déduire la MTBF d'une pompe.
3. Calculer la fiabilité d'une pompe sur 1 000 h.

**Solution**

1. **Taux de défaillance.** On divise le nombre de pannes par le temps de fonctionnement cumulé : $\lambda = 6 / 60\,000 = 0{,}0001$ par heure.
2. **MTBF.** $\text{MTBF} = 1 / \lambda = 10\,000$ h.
3. **Fiabilité.** $R(1\,000) = e^{-0{,}0001 \times 1\,000} = e^{-0{,}1} \approx 0{,}905$ : une pompe sur dix environ tombe en panne avant 1 000 h.

Avec 6 pannes seulement, ces valeurs sont des ordres de grandeur. Un relevé plus long donnerait une [estimation](estimation-tests-hypothese.md) plus précise.

::: demonstration

**Données.** 6 pannes en 60 000 h de fonctionnement cumulé ; taux constant ; durée de 1 000 h.

**On cherche.** $\lambda$, la MTBF et $R(1\,000)$.

**Raisonnement.** Démonstration directe : on estime le taux par le quotient des pannes sur les heures, puis on applique les formules de la loi exponentielle.

**Étape 1, les formules.** On note $k$ le nombre de pannes et $H$ les heures cumulées. Le taux est un nombre de pannes par heure, $\lambda = \frac{k}{H}$.

:::: calcul La MTBF et la fiabilité
- [3] En vie utile, la MTBF est l'aire sous $R$, l'inverse du taux :

  $$\text{MTBF} = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$$

- [4] On remplace $\lambda$ par $\frac{k}{H}$ :

  $$\text{MTBF} = \frac{H}{k}$$

- [1] La fiabilité à l'instant $t$ est :

  $$R(t) = e^{-\lambda t}$$

::::

**Étape 2, le taux en nombres.**

$$\frac{6}{60\,000} = 0{,}0001 \text{ par heure}$$

**Étape 3, la MTBF en nombres.**

$$\frac{60\,000}{6} = 10\,000 \text{ h}$$

**Étape 4, la fiabilité en nombres.** L'exposant vaut $-0{,}0001 \times 1\,000 = -0{,}1$ :

$$e^{-0{,}1} \approx 0{,}905$$

**Conclusion.** $\lambda = 0{,}0001$ par heure, MTBF $= 10\,000$ h et $R(1\,000) \approx 0{,}905$.

:::

```python run
from math import exp

FAILURES = 6
OPERATING_HOURS = 60_000   # h, toutes pompes cumulées
MISSION = 1_000            # h


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

rate = FAILURES / OPERATING_HOURS
print(f"λ = {fr(rate, 4)} par heure")
print(f"MTBF = {fr(1 / rate, 0)} h")
print(f"R({fr(MISSION, 0)}) ≈ {fr(exp(-rate * MISSION))}")
```

![Exercice 1 : fiabilité R(t) = e^(−0,0001 t) d'une pompe, de 0 à 30 000 h ; à 1 000 h, R ≈ 0,905 ; à la MTBF, 10 000 h, R ≈ 0,37](img/fia-parc.svg)

**Sur le graphe.**

- **Point vert.** Au bout de 1 000 h, la courbe est encore haute : $R(1\,000) \approx 0{,}905$.
- **Point rouge.** À la MTBF, 10 000 h, il ne reste que 37 % des pompes en marche.
- **Interprétation.** La MTBF n'est pas une durée garantie : près des deux tiers des pompes tombent en panne avant elle.

## Exercice 2 — Fiabilité d'une mission et MTBF

**Difficulté : 2/5**

Un capteur a un taux de défaillance constant $\lambda = 0{,}00005$ par heure.

1. Calculer sa fiabilité sur une mission de 2 000 h.
2. Quelle est la probabilité qu'il tombe en panne pendant la mission ?
3. Retrouver sa MTBF par l'intégrale $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t$.

**Solution**

1. **Fiabilité.**

   $$R(2\,000) = e^{-0{,}00005 \times 2\,000} = e^{-0{,}1} \approx 0{,}905$$

2. **Défaillance.**

   $$F(2\,000) \approx 1 - 0{,}905 = 0{,}095$$

   Environ 9,5 % de risque de panne pendant la mission.

3. **MTBF.**

   $$\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{e^{-\lambda t}}{\lambda}\right]_0^{+\infty} = \frac{1}{\lambda} = \frac{1}{0{,}00005} = 20\,000 \text{ h}$$

::: demonstration

**Données.** Loi exponentielle de paramètre $\lambda = 5 \times 10^{-5}$ par heure ; mission de 2 000 h.

**On cherche.** $R(2\,000)$, $F(2\,000)$ et la MTBF.

**Raisonnement.** Démonstration directe : la loi exponentielle donne $R$, le complément donne $F$, puis une intégrale et sa limite donnent la MTBF.

**Étape 1, la fiabilité et son contraire.** Le taux est constant :

$$R(t) = e^{-\lambda t} \qquad F(t) = 1 - e^{-\lambda t}$$

**Étape 2, la MTBF.** C'est l'aire sous la courbe de fiabilité.

:::: calcul L'aire sous la fiabilité
- [3] On intègre de 0 à $A$, avec $A > 0$ ; une primitive de $e^{-\lambda t}$ est $-\frac{1}{\lambda}e^{-\lambda t}$ :

  $$\int_0^A e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{1}{\lambda}e^{-\lambda t}\right]_0^A$$

- [4] On remplace les bornes :

  $$\int_0^A e^{-\lambda t}\,\mathrm{d}t = \frac{1 - e^{-\lambda A}}{\lambda}$$

- [1] Le terme $e^{-\lambda A}$ tend vers 0 quand $A$ tend vers $+\infty$ :

  $$\text{MTBF} = \frac{1}{\lambda}$$

::::

**Étape 3, la mission en nombres.** L'exposant vaut $-5 \times 10^{-5} \times 2\,000 = -0{,}1$ :

$$e^{-0{,}1} \approx 0{,}905 \qquad 1 - 0{,}905 = 0{,}095$$

**Étape 4, la MTBF en nombres.**

$$\frac{1}{5 \times 10^{-5}} = 20\,000 \text{ h}$$

**Conclusion.** $R(2\,000) \approx 0{,}905$, $F(2\,000) \approx 0{,}095$ et MTBF $= 20\,000$ h.

:::

```python run
from math import exp
lam = 5e-5
print(f"R(2 000) = {exp(-lam * 2000):.3f}  F(2 000) = {1 - exp(-lam * 2000):.3f}  MTBF = {1 / lam:,.0f} h".replace(",", " ").replace(".", ","))
```

![1. Zoom de R(t) entre 0,8 et 1 sur 3 000 h : R(2 000) ≈ 0,905, flèche rouge F ≈ 0,095 jusqu'à 1. 2. R(t) sur 100 000 h : aire bleue égale au rectangle orange de 1 × 20 000 h](img/fia-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Zoom sur l'axe vertical, de 0,8 à 1 : sur la mission, la courbe est presque une droite et descend jusqu'à $R(2\,000) \approx 0{,}905$.
- **Flèche rouge.** Ce qui manque pour atteindre 1 : $F(2\,000) \approx 1 - 0{,}905 = 0{,}095$.
- **Panneau 2.** La courbe entière : l'aire bleue sous elle, 20 000 h, est celle du rectangle orange $1 \times 20\,000$.
- **Interprétation.** Une MTBF de 20 000 h n'empêche pas près d'une panne sur dix pendant une mission de 2 000 h.

## Exercice 3 — Une cellule robotisée en série

**Difficulté : 3/5**

Une cellule s'arrête dès qu'un de ses trois éléments tombe en panne. Les pannes sont indépendantes et les taux sont constants, en pannes par heure :

- la broche, qui fait tourner l'outil : $\lambda_1 = 0{,}00004$ ;
- le variateur, qui règle la vitesse du moteur : $\lambda_2 = 0{,}00001$ ;
- le capteur, qui détecte la pièce : $\lambda_3 = 0{,}00005$.

1. Calculer le taux de défaillance et la MTBF de la cellule.
2. Quelle est sa fiabilité sur 1 000 h ?
3. Quel élément faut-il fiabiliser en priorité ?

**Solution**

1. **Taux et MTBF.** En série, les taux s'additionnent :

   $$\lambda = 0{,}00004 + 0{,}00001 + 0{,}00005 = 0{,}0001 \text{ par heure}$$

   La MTBF est l'inverse du taux :

   $$\text{MTBF} = \frac{1}{0{,}0001} = 10\,000 \text{ h}$$

2. **Fiabilité sur 1 000 h.**

   $$R(1\,000) = e^{-0{,}0001 \times 1\,000} = e^{-0{,}1} \approx 0{,}905$$

3. **Priorité.** Le capteur représente

   $$\frac{0{,}00005}{0{,}0001} = 50 \text{ \%}$$

   du taux de la cellule : il cause en moyenne une panne sur deux. On le remplace par un modèle plus fiable, ou on en monte deux dont un seul suffit.

```python run
from math import exp
lams = {"broche": 4e-5, "variateur": 1e-5, "capteur": 5e-5}
lam = sum(lams.values())
mtbf = f"{1 / lam:,.0f}".replace(",", " ")
print(f"λ = {lam:.5f} /h ; MTBF = {mtbf} h ; R(1 000) = {exp(-lam * 1000):.3f}".replace(".", ","))
for name, rate in lams.items():
    print(f"{name} : {rate / lam:.0%} du taux".replace("%", " %"))
```

::: demonstration

**Données.** Trois éléments en série, de taux constants $\lambda_1 = 4 \times 10^{-5}$, $\lambda_2 = 10^{-5}$, $\lambda_3 = 5 \times 10^{-5}$ par heure, défaillances indépendantes.

**On cherche.** Le taux et la MTBF de la cellule, $R(1\,000)$ et l'élément prioritaire.

**Raisonnement.** Démonstration directe : l'indépendance des éléments en série additionne les taux, d'où la MTBF, la fiabilité et la part de chaque élément.

**Étape 1, la fiabilité de la cellule.** En série, la cellule fonctionne si les trois éléments fonctionnent.

:::: calcul Le taux de la cellule
- [3] Les éléments sont indépendants, donc les fiabilités se multiplient :

  $$R(t) = e^{-\lambda_1 t} \times e^{-\lambda_2 t} \times e^{-\lambda_3 t}$$

- [4] Un produit d'exponentielles additionne les exposants :

  $$R(t) = e^{-(\lambda_1 + \lambda_2 + \lambda_3)\,t}$$

- [1] C'est une loi exponentielle, de taux :

  $$\lambda = \lambda_1 + \lambda_2 + \lambda_3$$

::::

**Étape 2, la MTBF et les parts.** La MTBF est l'inverse du taux. La part de l'élément $i$ est son taux divisé par le total :

$$\text{MTBF} = \frac{1}{\lambda} \qquad s_i = \frac{\lambda_i}{\lambda}$$

**Étape 3, le taux en nombres.**

$$4 \times 10^{-5} + 1 \times 10^{-5} + 5 \times 10^{-5} = 10^{-4} \text{ par heure}$$

Son inverse donne une MTBF de 10 000 h.

**Étape 4, la fiabilité en nombres.** L'exposant vaut $-10^{-4} \times 1\,000 = -0{,}1$ :

$$e^{-0{,}1} \approx 0{,}905$$

**Étape 5, la part du capteur en nombres.**

$$\frac{5 \times 10^{-5}}{10^{-4}} = 0{,}5$$

**Conclusion.** $\lambda = 10^{-4}$ par heure, MTBF $= 10\,000$ h, $R(1\,000) \approx 0{,}905$ ; le capteur, qui pèse la moitié du taux, est à fiabiliser en premier.

:::

```python run
from math import exp
lams = [4e-5, 1e-5, 5e-5]
lam = sum(lams)
print(f"λ = {lam:g}  MTBF = {1 / lam:,.0f} h  R(1 000) = {exp(-lam * 1000):.3f}  part du capteur : {lams[2] / lam:g}".replace(",", " ").replace(".", ","))
```

![R(t) de 0 à 4 000 h pour le variateur (λ = 0,00001), la broche (0,00004), le capteur (0,00005) et le système (0,0001, violet) ; à 1 000 h, système ≈ 0,905](img/fia-graphe-ex2.svg)

**Sur le graphe.**

- **Courbes fines.** Les composants : la verte (variateur) descend à peine, l'orange (capteur) descend le plus.
- **Courbe violette.** Le système, dont la pente au départ est la somme des trois : $\lambda = 10^{-4}$ ; $R(1\,000) \approx 0{,}905$.
- **Interprétation.** Le système descend plus vite que chacun de ses composants.

## Exercice 4 — Doubler une pompe de refroidissement

**Difficulté : 3/5**

**Énoncé.** Le refroidissement d'une machine-outil a deux pompes montées en parallèle : il fonctionne tant qu'au moins une pompe tourne. Les deux pompes tournent en même temps, et une pompe en panne n'est pas réparée. Chaque pompe a un taux de défaillance constant $\lambda = 0{,}0002$ par heure, et les pannes sont indépendantes.

1. Calculer la fiabilité d'une pompe seule sur 2 000 h.
2. Calculer la fiabilité du circuit sur 2 000 h.
3. Calculer la MTBF du circuit et la comparer à celle d'une pompe seule.

**Solution**

1. **Pompe seule.** $R_1(2\,000) = e^{-0{,}0002 \times 2\,000} = e^{-0{,}4} \approx 0{,}670$.
2. **Circuit.** Il ne tombe en panne que si les deux pompes tombent en panne : $F = 0{,}330^2 \approx 0{,}109$, donc $R(2\,000) \approx 0{,}891$.
3. **MTBF.** $R(t) = 2e^{-\lambda t} - e^{-2\lambda t}$, dont l'aire vaut $3 / (2\lambda) = 7\,500$ h, contre 5 000 h pour une pompe seule.

::: demonstration

**Données.** Deux pompes indépendantes en parallèle ; $\lambda = 0{,}0002$ par heure chacune ; mission de 2 000 h.

**On cherche.** $R_1(2\,000)$, la fiabilité du circuit $R(2\,000)$ et sa MTBF.

**Raisonnement.** Démonstration directe : le circuit est en panne si les deux pompes le sont, et seulement dans ce cas. On multiplie donc les probabilités de panne, puis on intègre la fiabilité.

**Étape 1, le circuit.** Pour une pompe, $R_1(t) = e^{-\lambda t}$ et $F_1(t) = 1 - e^{-\lambda t}$. Par indépendance, les deux pompes sont en panne avec la probabilité :

$$F(t) = F_1(t)^2$$

**Étape 2, la fiabilité et la MTBF.** On passe au contraire, puis on intègre.

:::: calcul La fiabilité du circuit et son aire
- [3] Le circuit fonctionne quand les deux pompes ne sont pas en panne ensemble :

  $$R(t) = 1 - \left(1 - e^{-\lambda t}\right)^2$$

- [4] On développe le carré et on réduit :

  $$R(t) = 2e^{-\lambda t} - e^{-2\lambda t}$$

- [4] On intègre chaque terme comme une loi exponentielle, de taux $\lambda$ puis $2\lambda$ :

  $$\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t = \frac{2}{\lambda} - \frac{1}{2\lambda}$$

- [1] On réduit au même dénominateur :

  $$\text{MTBF} = \frac{3}{2\lambda}$$

::::

**Étape 3, une pompe en nombres.** L'exposant vaut $-0{,}0002 \times 2\,000 = -0{,}4$ :

$$e^{-0{,}4} \approx 0{,}6703 \qquad 1 - 0{,}6703 = 0{,}3297$$

**Étape 4, le circuit en nombres.**

$$1 - 0{,}3297^2 \approx 1 - 0{,}1087 \approx 0{,}891$$

**Étape 5, la MTBF en nombres.**

$$\frac{3}{2 \times 0{,}0002} = 7\,500 \text{ h}$$

Pour une pompe seule, elle valait $1 / 0{,}0002 = 5\,000$ h.

**Conclusion.** Sur 2 000 h, la fiabilité passe de 0,670 à 0,891 ; la MTBF passe de 5 000 h à 7 500 h.

:::

```python run
from math import exp

RATE = 0.0002     # par heure, chaque pompe
MISSION = 2_000   # h


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

single = exp(-RATE * MISSION)
circuit = 1 - (1 - single) ** 2
print(f"pompe seule : R ≈ {fr(single)} ; circuit : R ≈ {fr(circuit)}")
print(f"MTBF : {fr(1 / RATE, 0)} h seule, {fr(3 / (2 * RATE), 0)} h en parallèle")
```

![Exercice 4 : fiabilité d'une pompe seule (bleu, λ = 0,0002) et de deux pompes en parallèle (vert), de 0 à 20 000 h ; à 2 000 h : 0,670 seule, 0,891 en parallèle ; MTBF 5 000 h seule, 7 500 h en parallèle](img/fia-redondance.svg)

**Sur le graphe.**

- **Courbe bleue.** Une pompe seule : elle descend dès le départ, avec la pente $-\lambda$.
- **Courbe verte.** Le circuit doublé : elle part à plat, car une seule panne ne l'arrête pas.
- **Pointillés à 2 000 h.** L'écart entre 0,670 et 0,891 est le gain de la redondance sur la mission.
- **Interprétation.** Doubler une pompe divise par trois le risque d'arrêt sur 2 000 h, mais n'allonge la MTBF que de moitié.

## Exercice 5 — Un roulement qui s'use

**Difficulté : 4/5**

**Énoncé.** La durée de vie d'un roulement de broche suit une loi de Weibull de forme $\beta = 2$ et d'échelle $\eta = 10\,000$ h : $R(t) = e^{-(t/\eta)^2}$.

1. Calculer $R(5\,000)$.
2. Les catalogues de roulements appellent $L_{10}$ la durée atteinte par 90 % des roulements. La calculer ici.
3. Un roulement a déjà tourné 5 000 h. Quelle est la probabilité qu'il tienne encore 2 000 h ? La comparer à celle d'un roulement neuf.

**Solution**

1. **Fiabilité.** $R(5\,000) = e^{-0{,}5^2} = e^{-0{,}25} \approx 0{,}779$.
2. **Durée $L_{10}$.** On résout $R(t) = 0{,}9$ : $t = \eta\sqrt{-\ln 0{,}9} \approx 3\,246$ h.
3. **Roulement usagé.** $P = R(7\,000) / R(5\,000) = e^{-0{,}24} \approx 0{,}787$, contre $R(2\,000) = e^{-0{,}04} \approx 0{,}961$ pour un roulement neuf : la loi n'est pas sans mémoire, le roulement s'use.

::: demonstration

**Données.** Loi de Weibull, $\beta = 2$, $\eta = 10\,000$ h.

**On cherche.** $R(5\,000)$, la durée $L_{10}$ telle que $R(L_{10}) = 0{,}9$, et $P(T > 7\,000 \mid T > 5\,000)$.

**Raisonnement.** Démonstration directe : on applique la formule, puis le logarithme pour inverser l'exponentielle, puis la définition d'une probabilité conditionnelle.

**Étape 1, la durée pour une fiabilité donnée.** On note $r$ la fiabilité voulue.

:::: calcul La durée qui donne la fiabilité r
- [3] On écrit l'équation :

  $$e^{-(t/\eta)^{\beta}} = r$$

- [4] On prend le logarithme des deux membres, puis on change de signe :

  $$\left(\frac{t}{\eta}\right)^{\beta} = -\ln r$$

- [1] On élève à la puissance $\frac{1}{\beta}$, les deux membres étant positifs, et on multiplie par $\eta$ :

  $$t = \eta\,(-\ln r)^{1/\beta}$$

::::

**Étape 2, la probabilité conditionnelle.** « Tenir $b$ heures » est inclus dans « tenir $a$ heures » quand $b > a$. La définition donne :

$$P(T > b \mid T > a) = \frac{R(b)}{R(a)} = e^{(a/\eta)^{\beta} - (b/\eta)^{\beta}}$$

**Étape 3, la fiabilité en nombres.** On a $(5\,000 / 10\,000)^2 = 0{,}25$ :

$$e^{-0{,}25} \approx 0{,}779$$

**Étape 4, la durée en nombres.** Le logarithme de 0,9 vaut environ $-0{,}10536$, et la puissance $\frac{1}{2}$ est une racine carrée :

$$10\,000 \times \sqrt{0{,}10536} \approx 3\,246 \text{ h}$$

**Étape 5, la probabilité conditionnelle en nombres.** On a $(7\,000 / 10\,000)^2 = 0{,}49$ :

$$e^{0{,}25 - 0{,}49} = e^{-0{,}24} \approx 0{,}787$$

**Étape 6, la comparaison.** Un roulement neuf tient 2 000 h avec la probabilité $e^{-0{,}04} \approx 0{,}961$, plus grande que 0,787.

**Conclusion.** $R(5\,000) \approx 0{,}779$, $L_{10} \approx 3\,246$ h. Un roulement de 5 000 h n'a plus que 78,7 % de chances de tenir encore 2 000 h, contre 96,1 % s'il était neuf.

:::

```python run
from math import exp, log, sqrt

SCALE = 10_000    # h, η
SHAPE = 2         # β
TARGET = 0.9      # fiabilité visée pour L10
AGE = 5_000       # h déjà tournées
EXTRA = 2_000     # h demandées en plus
TOLERANCE = 1e-9  # écart jugé nul


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def reliability(t):
    return exp(-(t / SCALE) ** SHAPE)

print(f"R({fr(AGE, 0)}) ≈ {fr(reliability(AGE))}")
print(f"L10 ≈ {fr(SCALE * (-log(TARGET)) ** (1 / SHAPE), 0)} h")
used = reliability(AGE + EXTRA) / reliability(AGE)
print(f"usagé : {fr(used)} ; neuf : {fr(reliability(EXTRA))} ; sans mémoire : {'oui' if abs(used - reliability(EXTRA)) < TOLERANCE else 'non'}")
```

![Exercice 5 : fiabilité de Weibull R(t) = e^(−(t/10 000)²) d'un roulement, de 0 à 20 000 h ; L10 ≈ 3 246 h (R = 0,9) ; R(5 000) ≈ 0,779 ; R(7 000) ≈ 0,613 ; sachant 5 000 h tenues, survivre 2 000 h de plus : 0,613 / 0,779 ≈ 0,787, contre R(2 000) ≈ 0,961 pour un roulement neuf](img/fia-roulement.svg)

**Sur le graphe.**

- **Début de courbe.** Elle part à plat : un roulement neuf ne casse presque jamais, $R(2\,000) \approx 0{,}961$.
- **Point vert.** À $L_{10} \approx 3\,246$ h, 10 % des roulements ont lâché.
- **Points orange et rouge.** Entre 5 000 h et 7 000 h, la courbe chute de 0,779 à 0,613 : le quotient vaut 0,787.
- **Interprétation.** Plus le roulement a tourné, plus les 2 000 h suivantes sont risquées : c'est l'usure, et c'est là que le remplacement préventif a du sens.

## Exercice 6 — Quand changer une courroie

**Difficulté : 4/5**

**Énoncé.** La courroie d'un robot de palettisation s'use : sa durée de vie suit une loi de Weibull de forme $\beta = 3$ et d'échelle $\eta = 5\,000$ h. Un remplacement préventif, c'est-à-dire prévu avant la panne, coûte 500 €. Une casse en production coûte 8 000 € : arrêt, rebut, urgence et courroie neuve compris. Le robot tourne 4 000 h par an.

On suppose que la même règle s'applique pendant longtemps et que la durée d'un changement est négligeable.

1. Sans préventif, quelle est la probabilité qu'une courroie neuve casse avant 4 000 h ?
2. On change la courroie à 2 000 h. Quelle est la probabilité qu'elle casse avant ?
3. On change la courroie à la casse, ou à l'âge $\tau$ (en heures) si elle n'a pas cassé avant. À long terme, le coût moyen par heure est

   $$C(\tau) = \frac{500\,R(\tau) + 8\,000\,F(\tau)}{\int_0^{\tau} R(t)\,\mathrm{d}t}$$

   Expliquer cette formule et comparer $C(2\,000)$ au coût sans préventif.
4. Que donnerait le préventif si la courroie suivait une loi exponentielle ($\beta = 1$) ?

![La courroie d'un robot de palettisation passe sur deux poulies. Sa durée de vie suit une loi de Weibull de forme 3 et d'échelle 5 000 h. Un remplacement préventif coûte 500 €, une casse en production 8 000 €. Le robot tourne 4 000 h par an ; on envisage de changer la courroie toutes les 2 000 h](img/fia-pivot.svg)

**Solution**

1. **Sans préventif.**

   $$F(4\,000) = 1 - e^{-(4\,000/5\,000)^3} = 1 - e^{-0{,}512} \approx 0{,}40$$

   Une courroie neuve a environ 40 % de risque de casser avant la fin de l'année.

2. **Changement à 2 000 h.** On repart chaque fois d'une courroie neuve :

   $$F(2\,000) = 1 - e^{-(0{,}4)^3} = 1 - e^{-0{,}064} \approx 0{,}062$$

   Le risque tombe à environ 6,2 % par courroie.

3. **Coût par heure.** Un cycle va d'une courroie neuve à la suivante. Il finit de l'une de ces deux façons :

   - la courroie a tenu jusqu'à $\tau$, avec la probabilité $R(\tau)$ : on paie 500 € ;
   - elle a cassé avant, avec la probabilité $F(\tau)$ : on paie 8 000 €.

   Le numérateur est le coût moyen d'un cycle. Le dénominateur est la durée moyenne d'un cycle : l'aire sous $R$ entre 0 et $\tau$, calculée par ordinateur, vaut environ 1 969 h pour $\tau = 2\,000$ h.

   $$C(2\,000) \approx \frac{500 \times 0{,}938 + 8\,000 \times 0{,}062}{1\,969} \approx \frac{469 + 496}{1\,969} \approx 0{,}49 \text{ €/h}$$

   Sans préventif, chaque cycle se termine par une casse, après une durée moyenne égale à la MTBF, environ 4 465 h. On note $C_{\infty}$ ce coût :

   $$C_{\infty} \approx \frac{8\,000}{4\,465} \approx 1{,}79 \text{ €/h}$$

   Le préventif à 2 000 h coûte environ 3,7 fois moins. Le calcul pour chaque valeur de $\tau$ (graphe) donne un minimum vers 1 600 h, à ≈ 0,47 €/h.

4. **Loi exponentielle.** Avec $\beta = 1$, le taux est constant et la loi sans mémoire : une courroie neuve casse aussi souvent qu'une vieille. L'aire sous $R$ entre 0 et $\tau$ vaut alors $\eta\,F(\tau)$, d'où :

   $$C(\tau) = \frac{8\,000}{\eta} + \frac{500\,R(\tau)}{\eta\,F(\tau)}$$

   Ce coût dépasse toujours $8\,000 / \eta$, le coût sans préventif. Le préventif ajoute des dépenses sans réduire les casses : il ne sert à rien. On estime donc $\beta$ sur des durées de vie relevées avant de choisir.

```python run
from math import exp
ETA, BETA = 5000, 3
PREVENTIVE_COST, FAILURE_COST = 500, 8000
HORIZON = 50000  # h, R y est nul : aire totale


def R(t):
    return exp(-(t / ETA) ** BETA)


def area(age, n=4000):
    return sum(R(age * (i + 0.5) / n) for i in range(n)) * age / n


def C(age):
    cycle_cost = PREVENTIVE_COST * R(age) + FAILURE_COST * (1 - R(age))
    return cycle_cost / area(age)


print(f"F(4 000) = {1 - R(4000):.3f} ; F(2 000) = {1 - R(2000):.3f}".replace(".", ","))
print(f"C(2 000) = {C(2000):.3f} €/h ; sans préventif : {FAILURE_COST / area(HORIZON):.3f} €/h".replace(".", ","))
best = min(range(500, 6001, 10), key=C)
print(f"optimum : τ = {best:,} h ; {C(best):.3f} €/h".replace(",", " ").replace(".", ","))
```

::: demonstration

**Données.** Loi de Weibull $R(t) = e^{-(t/\eta)^\beta}$ avec $\beta = 3$, $\eta = 5\,000$ h ; préventif 500 €, casse 8 000 €.

**On cherche.** $F(4\,000)$, $F(2\,000)$, $C(2\,000)$ et le coût sans préventif.

**Raisonnement.** Démonstration directe : on écrit le coût moyen d'un cycle et sa durée moyenne, puis on compare les deux politiques.

**Étape 1, la probabilité de casse.** C'est le contraire de la fiabilité :

$$F(t) = 1 - e^{-(t/\eta)^\beta}$$

**Étape 2, le coût par heure avec préventif.** On change la courroie à la casse, ou à l'âge $\tau$ si elle a tenu. On note $c_p$ le prix du préventif et $c_c$ celui d'une casse.

:::: calcul Le coût moyen par heure
- [3] Un cycle coûte $c_p$ avec la probabilité $R(\tau)$, et $c_c$ avec la probabilité $F(\tau)$. En moyenne :

  $$c_p\,R(\tau) + c_c\,F(\tau)$$

- [4] Un cycle dure $t$ si la courroie casse à l'instant $t < \tau$, et $\tau$ si elle tient. Avec la densité $f = -R'$, sa durée moyenne est :

  $$D(\tau) = \int_0^{\tau} t\,f(t)\,\mathrm{d}t + \tau\,R(\tau)$$

- [4] Une intégration par parties, comme pour la MTBF, donne $-\tau\,R(\tau)$ plus l'aire. Il reste l'aire sous la fiabilité, arrêtée à $\tau$ :

  $$D(\tau) = \int_0^{\tau} R(t)\,\mathrm{d}t$$

- [1] Sur un très grand nombre de cycles, le coût par heure est le coût moyen d'un cycle divisé par sa durée moyenne :

  $$C(\tau) = \frac{c_p\,R(\tau) + c_c\,F(\tau)}{D(\tau)}$$

::::

**Étape 3, le coût sans préventif.** Chaque cycle finit par une casse, après une durée moyenne égale à la MTBF :

$$C_{\infty} = \frac{c_c}{\text{MTBF}}$$

**Étape 4, les probabilités de casse en nombres.** À 4 000 h, puis à 2 000 h :

$$1 - e^{-0{,}8^3} = 1 - e^{-0{,}512} \approx 0{,}40 \qquad 1 - e^{-0{,}4^3} = 1 - e^{-0{,}064} \approx 0{,}062$$

**Étape 5, le préventif à 2 000 h en nombres.** L'aire, calculée numériquement, vaut environ 1 969 h :

$$\frac{500 \times 0{,}938 + 8\,000 \times 0{,}062}{1\,969} \approx 0{,}49 \text{ € par heure}$$

**Étape 6, sans préventif en nombres.** La MTBF, calculée numériquement, vaut environ 4 465 h :

$$\frac{8\,000}{4\,465} \approx 1{,}79 \text{ € par heure}$$

**Conclusion.** $F(4\,000) \approx 0{,}40$ et $F(2\,000) \approx 0{,}062$. Le préventif à 2 000 h coûte environ 0,49 €/h, contre 1,79 €/h sans préventif. L'optimum, cherché par ordinateur, est vers 1 600 h, à environ 0,47 €/h.

**Source.** [P. Coolen-Schrijner et F.P.A. Coolen, *On optimality criteria for age replacement*, université de Durham (en anglais), partie 2, formules (1) et (3)](https://www.maths.dur.ac.uk/stats/people/ps/jrr1.pdf) pour le coût moyen par heure.

:::

```python run
from math import exp
ETA, BETA = 5000, 3
PREVENTIVE_COST, FAILURE_COST = 500, 8000
HORIZON = 50000  # h, R y est nul : aire totale


def R(t):
    return exp(-(t / ETA) ** BETA)


def area(age, n=4000):
    return sum(R(age * (i + 0.5) / n) for i in range(n)) * age / n


cycle_2000 = area(2000)
cycle_none = area(HORIZON)
cost_2000 = (PREVENTIVE_COST * R(2000) + FAILURE_COST * (1 - R(2000))) / cycle_2000
cost_none = FAILURE_COST / cycle_none
print(f"F(4 000) = {1 - R(4000):.3f}  F(2 000) = {1 - R(2000):.3f}".replace(".", ","))
print(f"durée moyenne d'un cycle à 2 000 h : {cycle_2000:,.0f} h ; sans préventif : {cycle_none:,.0f} h".replace(",", " "))
print(f"C(2 000) = {cost_2000:.3f} €/h ; sans préventif : {cost_none:.3f} €/h".replace(".", ","))
```

![1. F(t) de la courroie (Weibull β = 3, η = 5 000 h) : F(2 000) ≈ 0,062, F(4 000) ≈ 0,40. 2. Coût par heure C(τ) : minimum ≈ 0,47 €/h vers 1 600 h, ≈ 0,49 €/h à 2 000 h, contre ≈ 1,79 €/h sans préventif (trait rouge)](img/fia-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La probabilité de casse monte lentement, $F(2\,000) \approx 0{,}062$, puis vite, $F(4\,000) \approx 0{,}40$ : c'est la signature de l'usure.
- **Panneau 2.** Le coût par heure $C(\tau)$ : trop tôt, on paie beaucoup de préventifs ; trop tard, les casses dominent.
- **Fond de la courbe.** Il est presque plat entre 1 400 et 2 000 h : de 0,47 à 0,49 €/h. C'est bien sous le trait rouge du « sans préventif », à 1,79 €/h.
- **Interprétation.** Changer la courroie vers 1 600 à 2 000 h coûte presque quatre fois moins cher que d'attendre la casse.

**Décision : on change la courroie toutes les 1 600 h de marche, soit environ deux fois et demie par an. Le coût passe d'environ 1,79 € à 0,47 € par heure. Un changement toutes les 2 000 h, plus facile à prévoir, ne coûte qu'environ 5 % de plus.**

## Exercice 7 — Tenir une commande avec dix presses (exercice pivot : sûreté de fonctionnement)

**Difficulté : 5/5**

**Énoncé.** Un atelier doit livrer une commande en une campagne de 1 000 h sur ses 10 presses identiques. Pendant la campagne, aucune réparation n'est possible : une presse en panne reste arrêtée. La commande est tenue si au moins 8 presses fonctionnent jusqu'au bout.

Chaque presse a un taux de défaillance constant $\lambda = 0{,}0002$ par heure, et les pannes sont indépendantes. Une commande perdue coûte 60 000 € de pénalités.

![Exercice 7 : campagne de 1 000 h sur 10 presses identiques (bleu), λ = 0,0002 par heure, sans réparation ; la commande exige au moins 8 presses en marche jusqu'au bout ; options : révision des 10 presses (1 200 € chacune, λ = 0,0001) ou location d'une 11e presse (pointillés, 3 000 €) ; commande perdue : 60 000 €](img/fia-presses.svg)

**Rappel.** La [loi binomiale](probabilites-conditionnelles-binomiale.md) : si $X$ compte les succès de $n$ épreuves indépendantes de probabilité $p$, alors $P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$.

**Rappel.** Le [logarithme népérien](../fil-1-linearite/exponentielle-logarithme.md) : pour $a > 0$, $e^x = a$ équivaut à $x = \ln a$.

1. Calculer la probabilité $p$ qu'une presse tombe en panne pendant la campagne, puis la probabilité de tenir la commande.
2. Une révision des 10 presses avant la campagne coûte 1 200 € par presse et ramène $\lambda$ à 0,0001 par heure. Comparer le coût moyen (révision et pénalités) à celui de l'option « ne rien faire ».
3. Autre option : louer une 11e presse identique, non révisée, pour 3 000 €. Il suffit alors que 3 presses au plus tombent en panne. Calculer le coût moyen.
4. Quel taux $\lambda$ faudrait-il, avec 10 presses, pour tenir la commande avec une probabilité d'au moins 0,95 ?

**Solution**

1. **Sans rien faire.** $p = 1 - e^{-0{,}2} \approx 0{,}181$. Le nombre $X$ de presses en panne suit $\mathcal{B}(10 \,; 0{,}181)$ et $P(X \leq 2) \approx 0{,}734$.
2. **Révision.** $p = 1 - e^{-0{,}1} \approx 0{,}095$ et $P(X \leq 2) \approx 0{,}938$. Le risque de perdre la commande est 0,06211. Coût moyen : $12\,000 + 60\,000 \times 0{,}06211 \approx 15\,727$ €. Sans rien faire, on trouve $60\,000 \times 0{,}2665 = 15\,990$ € : le gain est faible.
3. **Location.** $X$ suit $\mathcal{B}(11 \,; 0{,}181)$ et $P(X \leq 3) \approx 0{,}878$. Coût moyen : $3\,000 + 60\,000 \times 0{,}1222 = 10\,332$ €.
4. **Taux visé.** Il faut $p \leq 0{,}08726$, donc $\lambda \leq 9{,}13 \times 10^{-5}$ par heure, soit une MTBF d'au moins 10 960 h environ.

::: demonstration

**Données.** Campagne de 1 000 h ; 10 presses indépendantes, $\lambda = 2 \times 10^{-4}$ par heure ; il en faut au moins 8. Pénalité : 60 000 €. Révision : 1 200 € par presse, qui donne $\lambda = 10^{-4}$. Location d'une 11e presse : 3 000 €.

**On cherche.** La probabilité de tenir la commande et le coût moyen de chaque option, puis le taux maximal pour une probabilité de 0,95.

**Raisonnement.** Démonstration directe : loi exponentielle pour une presse, loi binomiale pour le parc, espérance du coût, puis inversion par le logarithme.

**Étape 1, une presse.** Sans réparation, une presse tombe en panne pendant une campagne de durée $t$ avec la probabilité :

$$p = 1 - e^{-\lambda t}$$

**Étape 2, le parc.** Les $n$ presses sont indépendantes et ont la même probabilité $p$. Le nombre $X$ de pannes suit la loi binomiale $\mathcal{B}(n \,; p)$. La commande est tenue s'il y a au plus $m$ pannes :

$$P(X \leq m) = \sum_{k=0}^{m} \binom{n}{k}\,p^k\,(1 - p)^{n - k}$$

**Étape 3, le coût moyen.** On paie le prix $Q$ de l'option, plus la pénalité $K$ quand la commande n'est pas tenue :

$$\text{coût moyen} = Q + K\,\big(1 - P(X \leq m)\big)$$

**Étape 4, le taux visé.** La probabilité $P(X \leq m)$ diminue quand $p$ augmente. On trouve d'abord par dichotomie la valeur limite de $p$, puis on revient au taux.

:::: calcul Le taux qui donne la probabilité p
- [3] On isole l'exponentielle dans $p = 1 - e^{-\lambda t}$ :

  $$e^{-\lambda t} = 1 - p$$

- [4] On prend le logarithme des deux membres, positifs :

  $$-\lambda t = \ln(1 - p)$$

- [1] On divise par $-t$ :

  $$\lambda = -\frac{\ln(1 - p)}{t}$$

::::

**Étape 5, le parc actuel en nombres.** Une presse tombe en panne avec la probabilité $1 - e^{-0{,}2} \approx 0{,}18127$. Pour 10 presses et au plus 2 pannes :

$$0{,}81873^{10} + 10 \times 0{,}18127 \times 0{,}81873^{9} + 45 \times 0{,}18127^2 \times 0{,}81873^{8} \approx 0{,}7335$$

Le coût moyen est $60\,000 \times 0{,}2665 = 15\,990$ €.

**Étape 6, la révision en nombres.** Une presse tombe en panne avec la probabilité $1 - e^{-0{,}1} \approx 0{,}0952$. On ajoute les probabilités de 0, 1 et 2 pannes :

$$0{,}36788 + 0{,}38690 + 0{,}18311 = 0{,}93789$$

Le coût moyen est $10 \times 1\,200 + 60\,000 \times 0{,}06211 \approx 15\,727$ €.

**Étape 7, la location en nombres.** Avec 11 presses, on accepte 3 pannes. On ajoute les probabilités de 0, 1, 2 et 3 pannes :

$$0{,}1108 + 0{,}2699 + 0{,}2987 + 0{,}1984 = 0{,}8778$$

Le coût moyen est $3\,000 + 60\,000 \times 0{,}1222 = 10\,332$ €.

**Étape 8, le taux visé en nombres.** La dichotomie donne une probabilité de panne d'au plus 0,08726, dont le complément est 0,91274 :

$$\frac{-\ln 0{,}91274}{1\,000} \approx 9{,}13 \times 10^{-5} \text{ par heure}$$

**Conclusion.** Probabilité de tenir la commande : 0,734 sans rien faire, 0,938 avec la révision, 0,878 avec une 11e presse. Coûts moyens : 15 990 €, 15 727 € et 10 332 €. Pour atteindre 0,95 avec 10 presses, il faudrait $\lambda \leq 9{,}13 \times 10^{-5}$ par heure. La MTBF serait d'au moins 10 960 h, valeur arrondie par excès.

:::

```python run
from math import comb, exp, log

CAMPAIGN = 1_000          # h
PRESSES = 10
REQUIRED = 8              # presses en marche à la fin
RATE = 0.0002             # par heure
REVISED_RATE = 0.0001     # par heure
REVISION_COST = 1_200     # € par presse
RENTAL_COST = 3_000       # €
PENALTY = 60_000          # €
TARGET = 0.95
STEPS = 60                # itérations de la dichotomie


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def failure_probability(rate):
    return 1 - exp(-rate * CAMPAIGN)


def order_kept(p, presses):
    allowed = presses - REQUIRED
    return sum(comb(presses, k) * p ** k * (1 - p) ** (presses - k) for k in range(allowed + 1))

options = {
    "ne rien faire": (0, order_kept(failure_probability(RATE), PRESSES)),
    "réviser": (PRESSES * REVISION_COST, order_kept(failure_probability(REVISED_RATE), PRESSES)),
    "louer une 11e presse": (RENTAL_COST, order_kept(failure_probability(RATE), PRESSES + 1)),
}
for name, (cost, kept) in options.items():
    print(f"{name} : P(commande tenue) ≈ {fr(kept)} ; coût moyen ≈ {fr(cost + PENALTY * (1 - kept), 0)} €")

low, high = 0.0, 0.5
for _ in range(STEPS):
    middle = (low + high) / 2
    if order_kept(middle, PRESSES) >= TARGET:
        low = middle
    else:
        high = middle
print(f"p max ≈ {fr(low, 5)} ; λ max ≈ {fr(-log(1 - low) / CAMPAIGN * 1e5, 2)} × 10⁻⁵ par heure")
```

![Exercice 7 : probabilité de tenir la commande selon le taux de défaillance λ d'une presse, de 0 à 0,0003 par heure ; 10 presses (bleu) : 0,734 à λ = 0,0002 et 0,938 à λ = 0,0001 ; 11 presses (orange) : 0,878 à λ = 0,0002 ; le seuil 0,95 est atteint par 10 presses pour λ ≤ 0,0000913](img/fia-presses-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Avec 10 presses, la probabilité de tenir la commande chute vite quand $\lambda$ augmente : 0,734 à $\lambda = 0{,}0002$.
- **Point vert.** La révision ramène $\lambda$ à 0,0001 et la probabilité à 0,938, encore sous le seuil rouge de 0,95.
- **Courbe orange.** Avec une 11e presse, la probabilité vaut 0,878 sans toucher à $\lambda$.
- **Interprétation.** La révision coûte 12 000 € et ajoute 0,20 à la probabilité de tenir la commande. La location coûte 3 000 € et ajoute 0,14 : chaque point gagné coûte près de trois fois moins cher.

**Décision : on loue une 11e presse pour la campagne. Le coût moyen tombe à environ 10 332 €, contre 15 990 € sans rien faire et 15 727 € avec la révision. Aucune de ces options n'atteint une probabilité de 0,95 : la révision donne une MTBF de 10 000 h, sous les 10 960 h demandées.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un parc cumule 400 000 h de marche et 8 pannes, en vie utile. Quelle est sa MTBF ?
2. Un fabricant annonce une MTBF de 20 000 h, avec un taux constant. Quelle part des appareils marche encore à 20 000 h ?
3. Deux éléments indépendants en série ont pour fiabilités 0,95 et 0,90. Quelle est la fiabilité de l'ensemble ?
4. Une pièce suit une loi de Weibull de forme $\beta$ égale à 0,8. Faut-il la remplacer avant la panne ?
5. Cette question vient du cours sur la loi binomiale. Deux presses indépendantes ont chacune une probabilité de panne de 0,1. Quelle est la probabilité qu'une seule des deux tombe en panne ?

**Solution**

1. **50 000 h.** On divise les heures cumulées par le nombre de pannes. À revoir : [Exercice 1](#exercice-1-estimer-la-mtbf-d-un-parc-de-pompes).
2. **Environ 37 %.** La fiabilité à l'âge de la MTBF vaut exp(−1). À revoir : [La MTBF, une aire](#la-mtbf-une-aire).
3. **0,855.** En série, les fiabilités se multiplient : 0,95 × 0,90. À revoir : [Un système en série](#un-systeme-en-serie).
4. **Non.** Avec β plus petit que 1, le taux de panne baisse : une pièce neuve est plus risquée que l'ancienne. À revoir : [La loi de Weibull](#la-loi-de-weibull).
5. **0,18.** L'une tombe en panne et l'autre non, de deux façons : 2 × 0,1 × 0,9. À revoir : [Loi binomiale](probabilites-conditionnelles-binomiale.md).

## L'essentiel

- La fiabilité est la probabilité de fonctionner encore à l'instant $t$ ; la défaillance est son complément :
  - $\boldsymbol{F(t) = 1 - R(t)}$
- La MTBF est la durée moyenne de bon fonctionnement, l'aire sous la fiabilité :
  - $\boldsymbol{\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t}$
- En vie utile seulement, le taux est constant et la loi est sans mémoire :
  - $\boldsymbol{R(t) = e^{-\lambda t}}$
  - $\boldsymbol{\text{MTBF} = \frac{1}{\lambda}}$
  - $\boldsymbol{R(\text{MTBF}) = e^{-1} \approx 0{,}37}$
- Des composants indépendants en série : les fiabilités se multiplient et les taux constants s'additionnent.
  - $\boldsymbol{\lambda_{\text{sys}} = \lambda_1 + \lambda_2 + \dots}$
- La loi de Weibull décrit la jeunesse si $\beta$ est plus petit que 1, la vie utile s'il vaut 1, l'usure s'il est plus grand que 1 :
  - $\boldsymbol{R(t) = e^{-(t/\eta)^{\beta}}}$
- À quoi cela sert : suivre un parc de machines, comparer deux installations, choisir quand changer une pièce.
- Image mentale : la courbe en baignoire ; le remplacement préventif n'a de sens que sur son bord montant.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Probabilité de survivre à $t$, taux constant | $R(t) = e^{-\lambda t}$ | Les formules |
| Estimer un taux sur un parc | $\lambda = \text{pannes} / \text{heures cumulées}$ | Exercice 1 |
| Probabilité de panne avant $t$ | $F(t) = 1 - R(t)$ | Exercice 2 |
| Durée moyenne de bon fonctionnement | $\int_0^{+\infty} R(t)\,\mathrm{d}t$, soit $1/\lambda$ si le taux est constant | Les formules |
| Fiabilité d'un système en série | $R = R_1 \times R_2$ ; taux constants : $\lambda_{\text{sys}} = \sum \lambda_i$ | Exercice 3 |
| Fiabilité de deux éléments identiques en parallèle | $R = 1 - (1 - R_1)^2$ ; taux constant : MTBF $= 3/(2\lambda)$ | Exercice 4 |
| Décrire l'usure | loi de Weibull avec $\beta > 1$ | Les formules |
| Durée $L_{10}$, survie d'un élément usagé | $t = \eta\,(-\ln 0{,}9)^{1/\beta}$ ; $R(t + s)/R(t)$ | Exercice 5 |
| Choisir une période de préventif | minimiser le coût par heure $C(\tau)$ : coût moyen d'un cycle divisé par sa durée moyenne | Exercice 6 |
| Probabilité de garder assez de machines | loi binomiale du nombre de pannes, avec $p = F(t)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Larry Leemis, *Probability Models and Statistical Methods in Reliability*, College of William and Mary, 2000 (en anglais)](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf) : preuves « Un taux constant donne une exponentielle », « La durée moyenne est l'aire sous la fiabilité », « Les fiabilités se multiplient, les taux s'additionnent ».
- [Chong Ma, *Reliability and Lifetime Distributions*, université de Caroline du Sud, 2017 (en anglais)](https://people.stat.sc.edu/chongm/STAT509/STAT509_Lecture%204.pdf) : preuve « Le taux de défaillance d'une loi de Weibull », courbe en baignoire.
- [P. Coolen-Schrijner et F.P.A. Coolen, *On optimality criteria for age replacement*, université de Durham (en anglais)](https://www.maths.dur.ac.uk/stats/people/ps/jrr1.pdf) : coût moyen par heure de l'exercice 6.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser la loi exponentielle, terminale](https://youtu.be/tL8-UTORSLM)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser la propriété de durée de vie sans vieillissement, terminale](https://youtu.be/ZS_sW8yq-94)
- [Vidéo — BTS Maintenance : Cours fiabilité, loi de Weibull](https://www.youtube.com/watch?v=jLgtUck7_QU)
- [YouTube — fiabilité MTBF loi exponentielle](https://www.youtube.com/results?search_query=fiabilit%C3%A9+MTBF+loi+exponentielle+cours)
- [YouTube — loi de Weibull maintenance](https://www.youtube.com/results?search_query=loi+de+Weibull+maintenance+fiabilit%C3%A9)
- [YouTube — courbe en baignoire taux de défaillance](https://www.youtube.com/results?search_query=courbe+en+baignoire+taux+de+d%C3%A9faillance)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
