---
id: Timmy-PHY-ELE-SSIN-001
titre: Signaux sinusoïdaux et courant alternatif
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, alternatif, sinusoïde, période, fréquence, pulsation, valeur efficace, déphasage, puissance active]
metiers: [Électricité, Maintenance]
ordre: 4
resume: La tension d'une prise monte et descend 50 fois par seconde, comme la hauteur d'un point qui tourne. Ce cours apprend à lire cette vague, avec sa période, sa fréquence et sa crête, à comprendre pourquoi on dit 230 V alors que la tension atteint 325 V, puis à mesurer le retard du courant et la puissance reçue par un moteur.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [capteurs et mesure](capteurs-mesure.md) (1ère) · outil mathématique : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), puis [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md) · **Sert à** : [moteurs électriques](electromecanique-moteurs.md) (BUT), puis les [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · régime sinusoïdal, puissance active, puissance apparente, facteur de puissance k = P / S

**À la fin de ce cours, vous saurez :**

- lire une sinusoïde : période, fréquence, crête et valeur efficace (exercices 1, 2 et 6) ;
- mesurer un déphasage et calculer une puissance active (exercices 3 et 4) ;
- trouver quand une tension dépasse un seuil (exercice 5) ;
- passer d'une accélération mesurée à une vitesse efficace (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

La tension d'une prise n'est pas fixe comme celle d'une pile : elle monte, descend, change de signe, puis recommence. C'est une tension **alternative**. Sur l'écran d'un **oscilloscope**, l'appareil qui trace une tension en fonction du temps, elle dessine une vague régulière.

**Place dans les programmes.** Ces notions dépendent de la voie choisie :

- **Voie générale.** En Terminale, on étudie des ondes sinusoïdales et la somme de deux signaux sinusoïdaux. Le courant alternatif, la valeur efficace et le déphasage d'un courant n'y sont pas.
- **Première STI2D** (sciences et technologies de l'industrie et du développement durable). On y étudie les grandeurs sinusoïdales, la valeur moyenne et la valeur efficace.
- **Terminale STI2D.** On y étudie le régime sinusoïdal, la puissance active, la puissance apparente et le facteur de puissance.

Le mot « pulsation » n'est pas dans les programmes de STI2D, qui écrivent seulement $\omega$. Ce cours l'emploie, car il est courant en électricité.

## Le point tournant

<!-- zone-niveau point-tournant : Seconde → Terminale -->

::: niveau Seconde
En Seconde, on a vu qu'un signal **périodique** reproduit le même motif à intervalles de temps réguliers. Le courant du secteur en est un : il change de sens 100 fois par seconde. Pour le décrire, on se sert d'un point qui tourne sur un cercle, comme le bout d'une aiguille de montre très rapide.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$ ; pour le secteur, $U_{\max} \approx 325$ V. Il fait 50 tours par seconde. Un tour de 360° dure donc 20 ms, et le point tourne de $360 / 20 = 18°$ par milliseconde.

On regarde sa **hauteur** au-dessus du diamètre horizontal. Entre 0° et 90°, on la calcule dans un triangle rectangle, avec le sinus : hauteur $= U_{\max} \times \sin(\text{angle})$. Après environ 3,3 ms, l'angle vaut 60°, et la hauteur vaut $325 \times \sin 60° \approx 281$ V.

Au-delà de 180°, le point passe sous le diamètre et la hauteur devient négative. Le sinus d'un angle quelconque sera défini en mathématiques en Première, avec le cercle trigonométrique.

Si l'on reporte cette hauteur en fonction de l'angle, on obtient une courbe en forme de vague, la **sinusoïde**. Un tour complet du point, 360°, donne un motif complet : une **période** de la courbe. Le mot sinusoïde n'est pas au programme de Seconde ; il arrive en Première.
:::

::: niveau Première
En Première, on a étudié des ondes périodiques **sinusoïdales**. Le courant du secteur varie de la même façon : il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$ ; pour le secteur, $U_{\max} \approx 325$ V. Son angle se mesure en **radians**, comme sur le cercle trigonométrique : un tour vaut $2\pi$ rad.

L'angle augmente proportionnellement au temps : $\theta = \omega t$, où $\omega$ est l'angle parcouru en une seconde, en radians par seconde. L'ordonnée du point vaut $U_{\max} \sin \theta$. Pour $\theta = \pi / 3$ rad, soit 60°, elle vaut $325 \times \sin(\pi / 3) \approx 281$ V.

Si l'on reporte cette ordonnée en fonction de l'angle, on obtient une **sinusoïde**. Un tour complet du point, 360° ou $2\pi$ rad, donne une **période** de la courbe. En Première STI2D, on trace déjà ces courbes ; dans la voie générale, la fonction sinus est étudiée en Terminale.
:::

::: niveau Terminale
Le courant du secteur n'est pas constant : il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$. S'il part de l'axe horizontal, son angle à l'instant $t$ vaut $\theta = \omega t$, et son ordonnée vaut $U_{\max} \sin \theta$. Si l'on reporte cette ordonnée en fonction de l'angle, on obtient une **sinusoïde**. Un tour complet du point, 360°, donne une **période** de la courbe.
:::

![Le point tournant : le point M tourne sur un cercle de rayon U max ; à l'angle θ = ωt = 60°, son ordonnée vaut U max × sin 60° ; reportée à l'abscisse θ, elle dessine la sinusoïde ; un tour complet de 360° correspond à une période T](img/sig-tournant.svg)

Trois nombres suffisent à décrire une sinusoïde : sa hauteur, son rythme et sa position de départ.

```mermaid
flowchart TB
    P["Point tournant<br/>rayon U max, vitesse ω"] --> S["Sinusoïde<br/>u(t) = U max sin(ωt + φu)"]
    S --> A["Hauteur<br/>U max, U eff"]
    S --> R["Rythme<br/>T, f, ω"]
    S --> D["Départ<br/>phase à l'origine φu"]
```

::: facile
Un point tourne sur un cercle.
On regarde sa hauteur à chaque instant.
Cette hauteur dessine une vague : la **sinusoïde**.
Un tour de cercle donne une vague complète.
:::

## Période et fréquence

<!-- zone-niveau periode-frequence : Seconde → Terminale -->

::: niveau Seconde
Comme pour un son, la **période** $T$ est la durée d'un motif complet, par exemple entre deux sommets de la courbe. La **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz).

Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 1 / 50 = 0{,}02$ s, soit 20 ms. Sur le dessin ci-dessous, deux sommets successifs sont à 5 ms et à 25 ms : $25 - 5 = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation**, notée $\omega$ (la lettre grecque « oméga »). Le point fait 50 tours par seconde, soit $50 \times 360 = 18\,000°$ par seconde.

Les physiciens comptent cet angle en **radians**, une unité vue en mathématiques en Première : un tour complet vaut $2\pi \approx 6{,}28$ radians. La pulsation vaut donc $\omega = 2\pi \times 50 \approx 314$ radians par seconde (rad/s).
:::

::: niveau Première
La **période** $T$ est la durée d'un motif complet, par exemple entre deux sommets de la courbe. La **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz). Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation** $\omega$, en radians par seconde. Un tour vaut $2\pi$ radians et le point en fait $f$ par seconde, donc $\omega = 2\pi f$. Pour le secteur, $\omega = 2\pi \times 50 \approx 314$ rad/s.
:::

::: niveau Terminale
La **période** $T$ est la durée d'un motif complet, par exemple entre deux crêtes. La **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz). Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation** $\omega$, en radians par seconde. Un tour vaut $2\pi$ radians, donc $\omega = 2\pi f$ : pour le secteur, $\omega \approx 314$ rad/s.
:::

![Tension du secteur sur 40 ms : u(t) ≈ 325 sin(314 t) ; la crête vaut U max ≈ 325 V ; deux crêtes successives, à 5 ms et 25 ms, sont séparées d'une période T = 20 ms, donc f = 1 / T = 50 Hz](img/sig-periode.svg)

::: facile
La **période** est la durée d'une vague.
Sur le secteur, une vague dure 20 millisecondes.
La **fréquence** compte les vagues en une seconde.
Sur le secteur, il y a 50 vagues par seconde.
:::

## La valeur efficace

<!-- zone-niveau valeur-efficace : Seconde → Terminale -->

::: niveau Seconde
La tension du secteur monte à environ 325 V, descend à environ −325 V et passe par 0. Sa plus grande valeur, 325 V, s'appelle la **crête**. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension constante qui chaufferait une résistance autant que la tension alternative.

Pourquoi pas la moyenne ? Sur une période, la tension est positive pendant 10 ms et négative pendant 10 ms, de façon symétrique. Sa moyenne est nulle, alors que la résistance chauffe tout le temps. Il faut une grandeur qui ne dépend pas du signe.

La puissance vaut $P = U \times I$ et la loi d'Ohm donne $I = U / R$. Une résistance reçoit donc $P = U \times U / R$ : cela dépend du **carré** de la tension, toujours positif. On fait la moyenne de ce carré, puis on prend sa racine carrée.

Pour le secteur, le carré de la tension oscille entre 0 et $105\,800$ V², de façon symétrique autour de la moitié : $52\,900$ V². C'est sa moyenne, et $\sqrt{52\,900} = 230$ V. Pour une sinusoïde, on divise toujours la crête par $\sqrt{2} \approx 1{,}414$ : $325 / 1{,}414 \approx 230$ V.

En alternatif, le voltmètre et la plaque d'une machine donnent la valeur efficace ; l'oscilloscope montre la crête. La valeur efficace n'est pas au programme de Seconde ; elle est étudiée en Première STI2D.
:::

::: niveau Première
La tension du secteur monte jusqu'à sa **crête**, environ 325 V, descend à environ −325 V et passe par 0 : sa valeur moyenne sur une période est nulle. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension continue qui produirait dans une résistance le même effet Joule.

La puissance dissipée par effet Joule vaut $P = U \times I$. Avec la loi d'Ohm, $I = U / R$, elle s'écrit $P = U^2 / R$ : elle dépend du carré de la tension. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée.

Pour une sinusoïde, la moyenne de $u^2$ vaut $U_{\max}^2 / 2$. Pour le secteur, $u^2$ monte à $(230\sqrt{2})^2 = 105\,800$ V² et sa moyenne vaut $52\,900$ V², soit $230^2$. La valeur efficace vaut donc $U_{\max} / \sqrt{2}$.

En alternatif, le voltmètre et la plaque d'une machine donnent la valeur efficace ; l'oscilloscope montre la crête. La valeur efficace est au programme de Première STI2D, pas à celui de la voie générale.
:::

::: niveau Terminale
La tension du secteur monte jusqu'à sa **crête**, environ 325 V, descend à environ −325 V et passe par 0. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension continue qui chaufferait une résistance autant que la tension alternative.

La puissance dissipée dans une résistance dépend du carré de la tension. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée. Pour une sinusoïde, la moyenne de $u^2$ vaut $U_{\max}^2 / 2$ : la valeur efficace vaut $U_{\max} / \sqrt{2}$.

En alternatif, le voltmètre et la plaque d'une machine donnent la valeur efficace ; l'oscilloscope montre la crête.
:::

::: facile
La tension du secteur monte jusqu'à 325 volts.
Elle chauffe comme une tension fixe de 230 volts.
Ce nombre, 230 volts, est la **valeur efficace**.
Le voltmètre affiche cette valeur.
:::

## Le déphasage

<!-- zone-niveau dephasage : Seconde → Terminale -->

::: niveau Seconde
Dans un moteur courant, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Prenons un moteur branché sur le secteur, à 50 Hz : la crête du courant arrive $\Delta t = 2$ ms après celle de la tension.

Ce retard représente $2 / 20 = 0{,}1$ période, soit un dixième de tour du point tournant. Mesuré en angle, il vaut $360° \times 0{,}1 = 36°$ : c'est le **déphasage**, noté $\varphi$ (la lettre grecque « phi »).

Plus le déphasage est grand, moins le moteur reçoit de puissance pour le même courant. On le mesure avec le **facteur de puissance** $\cos \varphi$, le cosinus de cet angle : $\cos 36° \approx 0{,}81$. Ces notions ne sont pas au programme de Seconde ; le facteur de puissance est étudié en Terminale STI2D.
:::

::: niveau Première
Dans un moteur courant, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Ce décalage se mesure d'abord en temps, comme le **retard** d'une onde. Sur un moteur à 50 Hz, la crête du courant arrive par exemple $\Delta t = 2$ ms après celle de la tension.

Mesuré en angle, ce retard s'appelle le **déphasage** $\varphi$. Une période complète vaut 360°, soit $2\pi$ radians. Le retard vaut la fraction $\Delta t / T = 2 / 20 = 0{,}1$ de ce tour, soit $\varphi = 36°$, ou $2\pi \times 0{,}1 \approx 0{,}628$ rad.

Plus le déphasage est grand, moins le moteur reçoit de puissance pour le même courant. On le mesure avec le **facteur de puissance** $\cos \varphi$ ; ici, $\cos 36° \approx 0{,}81$. Il est étudié en Terminale, dans la série STI2D.
:::

::: niveau Terminale
Dans un moteur courant, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Ce retard, mesuré en angle, est le **déphasage** $\varphi$. Une période complète vaut 360°, soit $2\pi$ radians ; un retard $\Delta t$ vaut donc la fraction $\Delta t / T$ de ce tour.

Plus le déphasage est grand, moins le moteur reçoit de puissance pour le même courant. En régime sinusoïdal, on le mesure avec le **facteur de puissance** $\cos \varphi$, un nombre entre 0 et 1.
:::

> **À retenir** : une sinusoïde est la hauteur d'un point qui tourne, tracée au cours du temps. Le rayon donne la crête, la vitesse de rotation donne la fréquence, et le retard d'un point sur un autre donne le déphasage.

::: facile
Dans un moteur, le courant arrive un peu après la tension.
Ce petit retard s'appelle le **déphasage**.
On le mesure comme un angle.
Une vague complète vaut 360 degrés.
:::

# Les formules

## L'équation d'une sinusoïde

La valeur de la tension à chaque instant s'écrit :

$$u(t) = U_{\max} \sin(\omega t + \varphi_u)$$

La pulsation se calcule avec la période ou avec la fréquence :

$$\omega = \frac{2\pi}{T} = 2\pi f$$

La fréquence est l'inverse de la période :

$$f = \frac{1}{T}$$

- $U_{\max}$ est la crête, ou **amplitude**, en volts ;
- $\omega$ est la pulsation, en rad/s, et $t$ le temps, en secondes ;
- $\varphi_u$ est la **phase à l'origine**, en radians : l'angle du point tournant à l'instant $t = 0$. Le programme de STI2D la note $\varphi$ ; ce cours garde $\varphi$ pour le déphasage.

Par exemple, un signal de période 0,1 s a une fréquence de $1 / 0{,}1 = 10$ Hz et une pulsation de $2\pi \times 10 \approx 62{,}8$ rad/s.

**Ce que cela représente.**

- **Données.** Le secteur français : $f = 50$ Hz.
- **Méthode.** On calcule la période $T = 1 / f$, puis la pulsation $\omega = 2\pi f$.
- **Résultat.** $T = 1 / 50 = 0{,}02$ s, soit 20 ms, et $\omega = 2\pi \times 50 \approx 314$ rad/s.
- **Interprétation.** Dans $\sin(\omega t)$, l'angle est en radians : on écrit $\sin(314\,t)$, jamais $\sin(50\,t)$, et on règle la calculatrice en radians.

::: demonstration Du point tournant à l'équation

**Données.** Un point $M$ tourne à vitesse constante, dans le sens positif, sur un cercle de rayon $U_{\max}$. Il fait un tour pendant la durée $T$. À l'instant $t = 0$, son angle vaut $\varphi_u$.

**On cherche.** La pulsation $\omega$, puis l'ordonnée $u(t)$ de $M$.

**Raisonnement.** Démonstration directe : on calcule l'angle parcouru en une seconde, puis l'angle à l'instant $t$, puis l'ordonnée du point.

**Étape 1, la pulsation.** Le point parcourt $2\pi$ radians pendant la durée $T$, à vitesse constante. En une seconde, il parcourt donc :

$$\omega = \frac{2\pi}{T}$$

**Étape 2, la fréquence.** En une seconde, il y a $f$ motifs, et chacun dure $T$. Leur durée totale est une seconde : $f \times T = 1$, donc $f = 1 / T$. On remplace $1 / T$ par $f$ dans l'étape 1 : $\omega = 2\pi f$.

**Étape 3, l'ordonnée.**

:::: calcul L'ordonnée du point tournant
- [3] Pendant la durée $t$, le point tourne de $\omega t$. Son angle vaut donc :

  $$\theta(t) = \omega t + \varphi_u$$

- [4] Sur un cercle de rayon 1, l'ordonnée du point d'angle $\theta$ est $\sin \theta$, par définition du sinus. Sur un cercle de rayon $U_{\max}$, elle est $U_{\max}$ fois plus grande.
- [1] L'ordonnée de $M$ vaut :

  $$u(t) = U_{\max} \sin(\omega t + \varphi_u)$$

::::

**Conclusion.** L'ordonnée du point tournant, en volts, suit bien cette équation. Quand $t$ augmente de $T$, l'angle augmente de $2\pi$ : le motif se répète.

**Source.** [*Sinusoidal Functions*, cours 18.03SC d'équations différentielles, Massachusetts Institute of Technology, 2011 (en anglais), partie 1, pour la pulsation, la fréquence et la période](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/6aa608816eca943e2bd9cff517d88362_MIT18_03SCF11_s7_1text.pdf)

:::

## Calculer la valeur efficace

Pour une tension sinusoïdale :

$$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

- $U_{\max}$ est la crête, en volts ;
- $U_{\text{eff}}$ est la valeur efficace, en volts.

La même formule sert pour un courant, ou pour toute grandeur sinusoïdale. Elle est fausse pour une autre forme de signal, un créneau par exemple.

Par exemple, un courant sinusoïdal de crête 10 A a une valeur efficace de $10 / \sqrt{2} \approx 7{,}07$ A.

**Ce que cela représente.**

- **Données.** La tension du secteur vaut 230 V efficaces.
- **Méthode.** On multiplie la valeur efficace par $\sqrt{2}$ pour retrouver la crête : $U_{\max} = U_{\text{eff}} \sqrt{2}$.
- **Résultat.** $U_{\max} = 230 \times \sqrt{2} \approx 325$ V. Le carré $u^2$ monte à $105\,800$ V² et sa moyenne vaut $52\,900$ V², soit $230^2$.
- **Interprétation.** Un composant branché sur le secteur doit supporter au moins la crête, environ 325 V, et pas seulement 230 V.

![Valeur efficace du secteur : à gauche, u(t) monte à ≈ 325 V crête alors que la valeur efficace vaut 230 V ; à droite, le carré u² oscille entre 0 et 105 800 V², sa moyenne vaut 52 900 V² = 230², donc U eff = √52 900 = 230 V](img/sig-efficace.svg)

::: demonstration D'où vient la racine de 2

**Données.** Une tension $u(t) = U_{\max} \sin(\omega t)$, aux bornes d'une résistance $R$.

**On cherche.** La tension constante $U_{\text{eff}}$ qui donnerait la même puissance moyenne dans la résistance.

**Raisonnement.** Démonstration directe : on écrit l'égalité des deux puissances moyennes, puis on calcule la moyenne de $\sin^2$ sur une période.

**Étape 1, égaler les puissances.** La résistance reçoit à chaque instant $u^2 / R$. Avec une tension constante, elle recevrait $U_{\text{eff}}^2 / R$. On multiplie les deux puissances moyennes par $R$ : $U_{\text{eff}}^2$ est la moyenne de $u^2$.

**Étape 2, calculer la moyenne.**

:::: calcul Moyenne de sin² sur une période
- [3] On note $m$ la moyenne de $\sin^2(\omega t)$ sur une période.
- [4] La courbe du cosinus est celle du sinus, décalée d'un quart de période. Il en est de même pour leurs carrés. Sur une période entière, ce décalage ne change pas la moyenne : celle de $\cos^2(\omega t)$ vaut aussi $m$.
- [3] À chaque instant, la relation du cercle trigonométrique donne :

  $$\sin^2(\omega t) + \cos^2(\omega t) = 1$$

- [4] On prend la moyenne des deux membres : $m + m = 1$.
- [1] La moyenne de $\sin^2(\omega t)$ vaut $m = 1 / 2$.

::::

**Étape 3, conclure.** Le nombre $U_{\max}^2$ est constant, donc la moyenne de $u^2$ vaut :

$$U_{\text{eff}}^2 = \frac{U_{\max}^2}{2}$$

Les deux tensions sont positives. On prend la racine carrée :

$$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

**Conclusion.** La valeur efficace d'une tension sinusoïdale, en volts, est sa crête divisée par $\sqrt{2}$. Une phase à l'origine décale la courbe : elle ne change pas la moyenne sur une période.

**Source.** [A. M. Niknejad, *Lecture 19: AC Power*, université de Californie à Berkeley, 2012 (en anglais), diapositive 6](https://rfic.eecs.berkeley.edu/courses/ee42_100/pdf/lect19.pdf), qui calcule la même moyenne avec une intégrale.

:::

## Calculer le déphasage

Un retard $\Delta t$ sur une période $T$ correspond à un angle. En radians :

$$\varphi = 2\pi \, \frac{\Delta t}{T}$$

En degrés, on remplace $2\pi$ par 360° :

$$\varphi = 360° \times \frac{\Delta t}{T}$$

- $\Delta t$ est le retard du courant sur la tension, dans la même unité que $T$ ;
- $\varphi$ est le déphasage du courant : positif si le courant est en **retard** sur la tension, négatif s'il est en **avance**.

Si la tension a la phase à l'origine $\varphi_u$ et le courant $\varphi_i$, alors $\varphi = \varphi_u - \varphi_i$. Un déphasage n'a de sens qu'entre deux signaux de même fréquence.

**Ce que cela représente.**

- **Données.** Sur un moteur à 50 Hz, la crête du courant arrive 2 ms après celle de la tension.
- **Méthode.** On divise le retard par la période, puis on multiplie par 360° : $\varphi = 360° \times \Delta t / T$.
- **Résultat.** $\varphi = 360° \times 2 / 20 = 36°$.
- **Interprétation.** Le courant est en retard sur la tension, à cause des bobinages du moteur. C'est le cas du moteur asynchrone, le plus courant à l'atelier.

![Déphasage d'un courant sur une tension à 50 Hz : la crête de i arrive Δt = 2 ms après celle de u, sur une période T = 20 ms ; le déphasage vaut φ = 360° × 2 / 20 = 36°, le courant est en retard](img/sig-dephasage.svg)

::: demonstration Du retard à l'angle

**Données.** Une tension $u(t) = U_{\max} \sin(\omega t)$ et un courant sinusoïdal de même période $T$, de crête $I_{\max}$, qui passe par les mêmes étapes avec un retard $\Delta t$.

**On cherche.** L'angle $\varphi$ qui correspond à ce retard.

**Raisonnement.** Démonstration directe : on écrit le courant avec son retard en temps, puis on fait apparaître un angle.

:::: calcul Transformer un retard en angle
- [3] À l'instant $t$, le courant en est là où il serait à l'instant $t - \Delta t$ sans retard :

  $$i(t) = I_{\max} \sin\left(\omega (t - \Delta t)\right)$$

- [4] On développe l'angle : $\omega (t - \Delta t) = \omega t - \omega \Delta t$.
- [3] Le courant s'écrit donc $i(t) = I_{\max} \sin(\omega t - \varphi)$, avec $\varphi = \omega \Delta t$.
- [4] On sait que $\omega = 2\pi / T$ : on remplace.
- [1] Le déphasage vaut :

  $$\varphi = 2\pi \, \frac{\Delta t}{T}$$

::::

**Conclusion.** Le déphasage, en radians, est la fraction de période $\Delta t / T$ multipliée par un tour, $2\pi$. En degrés, un tour vaut 360°.

**Source.** [*Sinusoidal Functions*, cours 18.03SC d'équations différentielles, Massachusetts Institute of Technology, 2011 (en anglais), partie 1, retard en temps et retard de phase](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/6aa608816eca943e2bd9cff517d88362_MIT18_03SCF11_s7_1text.pdf)

:::

## Puissance active et facteur de puissance

Un appareil alimenté en régime sinusoïdal reçoit une puissance qui varie sans cesse. Sa moyenne est la **puissance active** :

$$P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi$$

Le produit des deux valeurs efficaces est la **puissance apparente** :

$$S = U_{\text{eff}} \, I_{\text{eff}}$$

Leur quotient est le **facteur de puissance**, noté $k$ :

$$k = \frac{P}{S} = \cos \varphi$$

- $P$ est la puissance active, en watts (W) : c'est elle qui compte pour l'énergie consommée ;
- $S$ est la puissance apparente, en voltampères (VA) : elle sert à choisir la taille d'une installation ;
- $k$ n'a pas d'unité. L'égalité $k = \cos \varphi$ n'est vraie que si la tension et le courant sont sinusoïdaux.

**Ce que cela représente.**

- **Données.** Un appareil sous 230 V efficaces, parcouru par 2 A efficaces, avec $\varphi = 60°$.
- **Méthode.** On calcule $S = U_{\text{eff}} \, I_{\text{eff}}$, puis $P = S \cos \varphi$.
- **Résultat.** $S = 230 \times 2 = 460$ VA et $P = 460 \times \cos 60° = 230$ W.
- **Interprétation.** Le courant charge les câbles comme pour 460 W, mais l'appareil ne reçoit que 230 W. Une résistance, elle, a un déphasage nul : $P = S$.

::: demonstration La puissance moyenne en régime sinusoïdal

**Données.** $u(t) = U_{\max} \sin(\omega t)$ et $i(t) = I_{\max} \sin(\omega t - \varphi)$, avec $U_{\max} = U_{\text{eff}} \sqrt{2}$ et $I_{\max} = I_{\text{eff}} \sqrt{2}$.

**On cherche.** La moyenne sur une période de la puissance $p(t) = u(t) \times i(t)$.

**Outil (Terminale).** La formule d'addition du sinus, vue en mathématiques expertes ou en STI2D, est démontrée dans le cours sur les [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md) : $\sin(a - b) = \sin a \cos b - \cos a \sin b$.

**Raisonnement.** Démonstration directe : on développe le produit, puis on prend la moyenne de chaque terme.

:::: calcul Moyenne du produit u × i
- [3] Comme $\sqrt{2} \times \sqrt{2} = 2$, le produit s'écrit :

  $$p(t) = 2 \, U_{\text{eff}} \, I_{\text{eff}} \sin(\omega t) \sin(\omega t - \varphi)$$

- [4] On développe le second sinus avec la formule d'addition :

  $$\sin(\omega t) \sin(\omega t - \varphi) = \sin^2(\omega t) \cos \varphi - \sin(\omega t) \cos(\omega t) \sin \varphi$$

- [3] Premier terme : la moyenne de $\sin^2(\omega t)$ vaut $1 / 2$, comme dans la preuve « D'où vient la racine de 2 ».
- [4] Second terme : un quart de période plus tard, $\sin(\omega t)$ devient $\cos(\omega t)$ et $\cos(\omega t)$ devient $-\sin(\omega t)$. Le produit $\sin(\omega t) \cos(\omega t)$ change donc de signe.
- [3] Sur une période, ce décalage ne change pas la moyenne du second terme. Elle est donc égale à son opposé : elle est nulle.
- [1] Il reste :

  $$P = 2 \, U_{\text{eff}} \, I_{\text{eff}} \times \frac{1}{2} \cos \varphi = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi$$

::::

**Conclusion.** La puissance active, en watts, est le produit des valeurs efficaces et de $\cos \varphi$. On divise par $S = U_{\text{eff}} \, I_{\text{eff}}$ : le facteur de puissance vaut $\cos \varphi$.

**Source.** [A. M. Niknejad, *Lecture 19: AC Power*, université de Californie à Berkeley, 2012 (en anglais), diapositives 2 à 6](https://rfic.eecs.berkeley.edu/courses/ee42_100/pdf/lect19.pdf), pour la moyenne. Les trois définitions viennent du [programme de physique-chimie et mathématiques de terminale STI2D, Éduscol, 2019, partie « Énergie électrique »](https://eduscol.education.gouv.fr/sites/default/files/document/spe261annexe1158935pdf-84513.pdf).

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U_{\max}$ | valeur crête, en V | ≈ 325 V sur le secteur |
| $U_{\text{eff}}$ | valeur efficace, en V | 230 V sur une prise ; 400 V entre deux phases du réseau triphasé |
| $T$ | période, en s | 20 ms sur le réseau |
| $f$ | fréquence, en Hz | 50 Hz ; 25 Hz en sortie d'un variateur |
| $\omega$ | pulsation, en rad/s | ≈ 314 rad/s sur le réseau |
| $\varphi_u$, $\varphi_i$ | phases à l'origine, en rad | 0 si le signal part de zéro en montant |
| $\varphi$ | déphasage du courant sur la tension, en rad ou en degrés | 36° pour un moteur |
| $\Delta t$ | retard lu à l'oscilloscope, en s | 2 ms |
| $P$, $S$ | puissance active, en W, et apparente, en VA | 1 104 W et 1 380 VA pour un touret à meuler |

Le réseau **triphasé** alimente les grosses machines avec trois conducteurs, les phases. Une prise ordinaire, dite **monophasée**, n'utilise qu'une phase et un conducteur neutre.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Capteurs et<br/>mesure (1ère)"] --> N["Signaux<br/>sinusoïdaux (Tle)"]
    R["Radians et cercle<br/>trigonométrique (maths)"] --> N
    X["Nombres<br/>complexes (maths)"] --> N
    N --> M["Moteurs<br/>électriques (BUT)"]
    N --> V["Vibrations<br/>(maths)"]
    M --> A["Asservissements<br/>(BUT)"]
    click C href "capteurs-mesure.md"
    click R href "../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md"
    click X href "../../mathematiques/fil-3-trigonometrie/nombres-complexes.md"
    click M href "electromecanique-moteurs.md"
    click V href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
    click A href "asservissements.md"
```

En Première, les [capteurs](capteurs-mesure.md) traduisaient une grandeur en tension, le plus souvent constante. Ici, la tension varie de façon périodique : il faut un vocabulaire pour la décrire. C'est le point tournant du [cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) mis en mouvement ; les [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md) le représentent par un nombre qui tourne.

Au BUT, les [moteurs électriques](electromecanique-moteurs.md) triphasés tournent à une vitesse réglée par la fréquence, et la puissance qu'ils absorbent dépend de $\cos \varphi$. La même équation décrit les [vibrations](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) d'une machine : une position au lieu d'une tension, mais la même sinusoïde.

# Exemple travaillé

**Une perceuse à colonne est branchée sur le secteur monophasé, 230 V, 50 Hz.** On observe la tension à ses bornes à l'oscilloscope. On cherche la crête, la période, la pulsation, l'équation de la tension et sa valeur à 5 ms.

**Étape 1, la crête.**

$$U_{\max} = U_{\text{eff}} \sqrt{2} = 230 \times \sqrt{2} \approx 325 \text{ V}$$

**Étape 2, la période.**

$$T = \frac{1}{f} = \frac{1}{50} = 0{,}02 \text{ s} = 20 \text{ ms}$$

**Étape 3, la pulsation.**

$$\omega = 2\pi f = 2\pi \times 50 = 100\pi \approx 314 \text{ rad/s}$$

**Étape 4, l'équation.** L'origine des temps est prise quand la tension passe par zéro en montant, donc la phase à l'origine est nulle, $\varphi_u = 0$ :

$$u(t) = U_{\max} \sin(\omega t) \approx 325 \sin(314\,t)$$

**Étape 5, la valeur à 5 ms.** On calcule l'angle avec la valeur exacte $\omega = 100\pi$ rad/s et $t = 0{,}005$ s :

$$\omega t = 100\pi \times 0{,}005 = \frac{\pi}{2} \text{ rad} \approx 1{,}57 \text{ rad, soit } 90°$$

Or $\sin(\pi / 2) = 1$, donc :

$$u = U_{\max} \sin\left(\frac{\pi}{2}\right) = U_{\max} \approx 325 \text{ V}$$

5 ms est le quart de la période : le point tournant a fait un quart de tour, la tension est à sa crête.

![Tension aux bornes de la perceuse : u(t) ≈ 325 sin(314 t) ; à 5 ms, un quart de période, u ≈ 325 V ; à 10 ms, u = 0 ; à 15 ms, u ≈ −325 V ; la valeur efficace, 230 V, reste sous la crête](img/sig-graphe-ex.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est $u(t) \approx 325 \sin(314\,t)$ sur un peu plus d'une période.
- **Les points orange.** À 5 ms la tension vaut ≈ 325 V, à 10 ms elle repasse par 0, à 15 ms elle vaut ≈ −325 V.
- **Les tirets verts.** La valeur efficace, 230 V, est sous la crête.
- **Interprétation.** Chaque quart de période correspond à un quart de tour du point tournant, soit 90°.

# Pièges classiques

> **Piège classique** : croire que 230 V est le maximum. **Copie fautive :** « le secteur fait 230 V, donc un condensateur qui supporte 250 V au plus suffit ». **Diagnostic :** 230 V est la valeur efficace. **Correction :** la crête vaut $230\sqrt{2} \approx 325$ V, plus que 250 V. Ce condensateur risque de claquer.

> **Piège n°2** : confondre $\omega$ et $f$. **Copie fautive :** « secteur à 50 Hz : $u(t) = 325 \sin(50\,t)$ ». **Diagnostic :** la période de cette tension serait $2\pi / 50 \approx 0{,}126$ s, au lieu de 0,02 s. **Correction :** $\omega = 2\pi f \approx 314$ rad/s, donc $u(t) \approx 325 \sin(314\,t)$.

> **Piège n°3** : laisser la calculatrice en degrés. **Copie fautive :** « à 5 ms, $\sin(100\pi \times 0{,}005) \approx 0{,}027$, donc $u \approx 9$ V ». **Diagnostic :** la calculatrice a compris 1,57° au lieu de 1,57 rad. **Correction :** en mode radian, le sinus vaut 1 et la tension est à sa crête, environ 325 V.

> **Piège n°4** : mélanger crête et efficace dans une puissance. **Copie fautive :** « 325 V lus à l'oscilloscope, 6 A lus au multimètre, $\cos \varphi = 0{,}8$ : $P = 325 \times 6 \times 0{,}8 = 1\,560$ W ». **Diagnostic :** 325 V est une crête, 6 A une valeur efficace. **Correction :** $P = 230 \times 6 \times 0{,}8 = 1\,104$ W.

> **Piège n°5** : oublier que le déphasage dépend de la période. **Copie fautive :** « un retard de 2 ms, c'est toujours 36° ». **Diagnostic :** 36° n'est juste qu'à 50 Hz. **Correction :** à 25 Hz, la période vaut 40 ms, et le même retard donne $360° \times 2 / 40 = 18°$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un oscillogramme

**Difficulté : 1/5**

**Énoncé.** L'oscilloscope affiche la tension sinusoïdale que délivre un **générateur basse fréquence**, un appareil de laboratoire dont on règle le signal. On lit une valeur crête de 17 V et une période de 4 ms.

1. Calculer la fréquence du signal.
2. Calculer sa valeur efficace.
3. Calculer sa pulsation.

**Solution**

1. **Fréquence.** $f = 1 / 0{,}004 = 250$ Hz.
2. **Valeur efficace.** $U_{\text{eff}} = 17 / \sqrt{2} \approx 12{,}0$ V, car le signal est sinusoïdal.
3. **Pulsation.** $\omega = 2\pi \times 250 = 500\pi \approx 1\,571$ rad/s.

::: demonstration

**Données.** $U_{\max} = 17$ V ; $T = 4$ ms $= 0{,}004$ s.

**On cherche.** La fréquence $f$, la valeur efficace $U_{\text{eff}}$ et la pulsation $\omega$.

**Raisonnement.** Démonstration directe : on applique les définitions du cours, $f = 1 / T$, $U_{\text{eff}} = U_{\max} / \sqrt{2}$ pour une sinusoïde et $\omega = 2\pi f$.

**Étape 1, les relations.** On les écrit d'abord avec les lettres : $f = 1 / T$, puis $U_{\text{eff}} = U_{\max} / \sqrt{2}$ et $\omega = 2\pi f$.

**Étape 2, la fréquence.** La période est convertie en secondes :

$$f = \frac{1}{0{,}004} = 250 \text{ Hz}$$

**Étape 3, la valeur efficace.** On divise la crête par $\sqrt{2}$ :

$$U_{\text{eff}} = \frac{17}{\sqrt{2}} \approx 12{,}0 \text{ V}$$

**Étape 4, la pulsation.** On multiplie la fréquence par $2\pi$ :

$$\omega = 2\pi \times 250 = 500\pi \approx 1\,571 \text{ rad/s}$$

**Conclusion.** Le signal a une fréquence de 250 Hz, une valeur efficace d'environ 12 V et une pulsation d'environ 1 571 rad/s.

:::

```python run
from math import pi, sqrt

PEAK_V = 17
PERIOD_S = 0.004


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


frequency = 1 / PERIOD_S
print(f"fréquence : {fr(frequency, 0)} Hz")
print(f"valeur efficace : {fr(PEAK_V / sqrt(2))} V")
print(f"pulsation : {fr(2 * pi * frequency, 0)} rad/s")
```

![Exercice 1 : sinusoïde de crête 17 V et de période 4 ms, sur deux périodes ; fréquence 250 Hz ; valeur efficace ≈ 12,0 V](img/sig-gbf.svg)

**Sur le graphe.**

- **La crête.** Le sommet de la courbe est à 17 V.
- **La période.** Le motif se répète toutes les 4 ms.
- **Interprétation.** La droite pointillée à 12 V marque la valeur efficace : la tension continue qui chaufferait autant une résistance.

## Exercice 2 — La sortie d'un variateur de vitesse

**Difficulté : 2/5**

Un **variateur** est un appareil qui règle la fréquence et la tension d'un moteur, donc sa vitesse. Celui-ci alimente le moteur d'une broche de machine. À pleine vitesse, il délivre 400 V efficaces entre deux phases, à 50 Hz. Pour faire tourner la broche environ deux fois moins vite, il passe à 25 Hz en gardant le rapport $U_{\text{eff}} / f$ constant.

En réalité, un variateur délivre une suite d'impulsions. On la remplace ici par la tension sinusoïdale qui a le même effet sur le moteur.

1. Calculer la période et la pulsation à 25 Hz.
2. Quelle tension efficace le variateur délivre-t-il à 25 Hz ?
3. Calculer la crête de la tension à 50 Hz et à 25 Hz.

**Solution**

1. $T = 1 / 25 = 0{,}04$ s, soit 40 ms, et $\omega = 2\pi \times 25 \approx 157$ rad/s.

2. Le rapport vaut $400 / 50 = 8$ V/Hz. À 25 Hz : $U_{\text{eff}} = 8 \times 25 = 200$ V.

3. À 50 Hz : $400\sqrt{2} \approx 566$ V. À 25 Hz : $200\sqrt{2} \approx 283$ V.

::: demonstration

**Données.** $U_{\text{eff}} = 400$ V à $f = 50$ Hz ; nouvelle fréquence : 25 Hz ; rapport $U_{\text{eff}} / f$ constant.

**On cherche.** La période et la pulsation à 25 Hz, la tension efficace à 25 Hz, puis la crête à 50 Hz et à 25 Hz.

**Raisonnement.** Démonstration directe : des données aux résultats, par les relations $T = 1 / f$, $\omega = 2\pi f$ et $U_{\max} = U_{\text{eff}} \sqrt{2}$.

**Étape 1, isoler la nouvelle tension.** Les indices donnent la fréquence. Le rapport est constant :

$$\frac{U_{25}}{f_{25}} = \frac{U_{50}}{f_{50}}$$

On multiplie les deux membres par $f_{25}$ :

$$U_{25} = \frac{U_{50}}{f_{50}} \times f_{25}$$

**Étape 2, remplacer par les nombres.**

:::: calcul Période, pulsation, tension et crêtes
- [3] Période : $T = 1 / 25 = 0{,}04$ s, soit 40 ms.
- [3] Pulsation : $\omega = 2\pi \times 25 \approx 157{,}1$ rad/s.
- [4] Rapport constant : $400 / 50 = 8$ V/Hz.
- [3] Tension efficace à 25 Hz : $U_{25} = 8 \times 25 = 200$ V.
- [4] Crête à 50 Hz : $400 \times \sqrt{2} \approx 565{,}7$ V. Crête à 25 Hz : $200 \times \sqrt{2} \approx 282{,}8$ V.
- [1] La période vaut 40 ms, la pulsation environ 157 rad/s et la tension 200 V efficaces. Les crêtes valent environ 566 V et 283 V.

::::

**Conclusion.** À 25 Hz, la période vaut 40 ms et la pulsation environ 157 rad/s. La tension vaut 200 V efficaces : sa crête est d'environ 283 V, contre environ 566 V à 50 Hz.

:::

```python run
import math

RATED_RMS_VOLTAGE = 400  # V, RMS voltage at 50 Hz
RATED_FREQUENCY = 50  # Hz, mains frequency
REDUCED_FREQUENCY = 25  # Hz, frequency delivered by the drive
MS_PER_S = 1000

period = 1 / REDUCED_FREQUENCY  # s
angular_frequency = 2 * math.pi * REDUCED_FREQUENCY  # rad/s
volts_per_hertz = RATED_RMS_VOLTAGE / RATED_FREQUENCY  # V/Hz, kept constant
reduced_rms_voltage = volts_per_hertz * REDUCED_FREQUENCY  # V
rated_peak = RATED_RMS_VOLTAGE * math.sqrt(2)  # V
reduced_peak = reduced_rms_voltage * math.sqrt(2)  # V

print(f"T = {period * MS_PER_S:.0f} ms ; ω ≈ {angular_frequency:.0f} rad/s")
print(f"U/f = {volts_per_hertz:.0f} V/Hz ; "
      f"tension à 25 Hz : {reduced_rms_voltage:.0f} V eff")
print(f"crêtes : ≈ {rated_peak:.0f} V à 50 Hz, "
      f"≈ {reduced_peak:.0f} V à 25 Hz")
```

![Sortie d'un variateur de vitesse : à 50 Hz, 400 V efficaces, soit ≈ 566 V crête et une période de 20 ms ; à 25 Hz, 200 V efficaces, soit ≈ 283 V crête et une période de 40 ms ; le rapport U / f reste égal à 8 V/Hz](img/sig-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** À 50 Hz, deux motifs en 40 ms, crête ≈ 566 V.
- **La courbe orange.** À 25 Hz, un seul motif en 40 ms, crête ≈ 283 V.
- **Interprétation.** Le variateur change la fréquence pour changer la vitesse du moteur ; les relations $T = 1 / f$ et $\omega = 2\pi f$ restent les mêmes.

## Exercice 3 — Le déphasage d'un moteur

**Difficulté : 3/5**

On branche un moteur sur le secteur, à 50 Hz. L'oscilloscope affiche la tension $u$ et le courant $i$, tous deux sinusoïdaux. Le courant passe par zéro en montant 2 ms après la tension.

1. Calculer le déphasage en radians, puis en degrés.
2. Calculer le facteur de puissance $\cos \varphi$.

**Solution**

1. $T = 20$ ms, donc $\varphi = 2\pi \times 2 / 20 \approx 0{,}628$ rad, soit $360° \times 2 / 20 = 36°$.

2. $\cos 36° \approx 0{,}81$.

::: demonstration

**Données.** $u$ et $i$ sinusoïdaux de même fréquence $f = 50$ Hz ; retard du courant : $\Delta t = 2$ ms.

**On cherche.** Le déphasage $\varphi$ en radians et en degrés, puis le facteur de puissance $\cos \varphi$.

**Raisonnement.** Démonstration directe : de la période au déphasage, par la relation $\varphi = 2\pi \, \Delta t / T$.

**Période.** $T = 1 / f = 1 / 50 = 0{,}02$ s, soit 20 ms.

:::: calcul Déphasage du courant
- [3] Le retard est la fraction $\Delta t / T$ d'un tour :

  $$\varphi = 2\pi \, \frac{\Delta t}{T}$$

- [4] Avec $\Delta t = 2$ ms et $T = 20$ ms : $\Delta t / T = 0{,}1$.
- [2] En radians : $\varphi = 2\pi \times 0{,}1 \approx 0{,}628$ rad.
- [1] En degrés :

  $$\varphi = 360° \times 0{,}1 = 36°$$

::::

**Facteur de puissance.** $\cos 36° \approx 0{,}809$.

**Conclusion.** Le courant est en retard de ≈ 0,628 rad, soit 36°, sur la tension ; le facteur de puissance vaut ≈ 0,81.

:::

```python run
import math

FREQUENCY = 50  # Hz
CURRENT_DELAY = 0.002  # s, delay of the current on the voltage

period = 1 / FREQUENCY  # s
phase_shift = 2 * math.pi * CURRENT_DELAY / period  # rad
phase_shift_degrees = math.degrees(phase_shift)
power_factor = math.cos(phase_shift)

print(f"φ ≈ {phase_shift:.3f} rad".replace(".", ",")
      + f", soit {phase_shift_degrees:.0f}°")
print(f"cos φ ≈ {power_factor:.2f}".replace(".", ","))
```

![Oscillogramme d'un moteur sur le secteur à 50 Hz : la crête du courant i suit celle de la tension u de Δt = 2 ms ; φ = 2π × 2 / 20 ≈ 0,628 rad, soit 36°, et cos φ ≈ 0,81](img/sig-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la tension $u$ ; elle passe par zéro en montant à $t = 0$.
- **La courbe orange.** C'est le courant $i$, dessiné à une autre échelle ; il passe par zéro en montant à 2 ms.
- **La flèche violette.** Elle mesure le retard, $\Delta t = 2$ ms.
- **Interprétation.** Un dixième de période de retard donne un dixième de tour, 36°.

## Exercice 4 — La puissance d'un moteur monophasé

**Difficulté : 3/5**

**Énoncé.** Un touret à meuler est une machine qui fait tourner deux meules. Son moteur monophasé est alimenté en 230 V, 50 Hz. Il absorbe un courant efficace de 6 A, en retard sur la tension, et son facteur de puissance vaut $\cos \varphi = 0{,}8$. La tension et le courant sont sinusoïdaux.

1. Calculer la puissance active absorbée.
2. Calculer la puissance apparente, en voltampères (VA).
3. Calculer le déphasage $\varphi$ en degrés.
4. Calculer le retard $\Delta t$ du courant sur la tension, que l'on lirait à l'oscilloscope.

**Solution**

1. **Puissance active.** $P = 230 \times 6 \times 0{,}8 = 1\,104$ W.
2. **Puissance apparente.** $S = 230 \times 6 = 1\,380$ VA.
3. **Déphasage.** $\varphi = \arccos(0{,}8) \approx 36{,}9°$, avec la touche Arccos de la calculatrice.
4. **Retard.** $\Delta t = T \times \varphi / 360° = 20 \times 36{,}87 / 360 \approx 2{,}05$ ms.

::: demonstration

**Données.** $U_{\text{eff}} = 230$ V ; $I_{\text{eff}} = 6$ A ; $\cos \varphi = 0{,}8$ ; $f = 50$ Hz.

**On cherche.** Les puissances active et apparente, le déphasage et le retard correspondant.

**Raisonnement.** Démonstration directe : on applique les formules du cours pour $P$ et $S$, puis on retrouve l'angle dont le cosinus vaut 0,8. Le retard est proportionnel à cet angle, car 360° correspondent à une période entière.

**Étape 1, isoler le retard.** Le retard est à la période ce que $\varphi$ est à 360° :

$$\Delta t = T \times \frac{\varphi}{360°}$$

**Étape 2, les puissances.** Avec $S = U_{\text{eff}} \, I_{\text{eff}}$, la puissance active s'écrit $P = S \cos \varphi$. On remplace :

$$S = 230 \times 6 = 1\,380 \text{ VA} \qquad P = 1\,380 \times 0{,}8 = 1\,104 \text{ W}$$

**Étape 3, le déphasage et le retard.**

:::: calcul Du facteur de puissance au retard
- [4] Le courant est en retard et $\cos \varphi$ est positif : $\varphi$ est compris entre 0° et 90°.
- [3] L'arccosinus donne l'angle de cet intervalle dont le cosinus vaut 0,8 :

  $$\varphi = \arccos(0{,}8) \approx 36{,}87°$$

- [3] La période vaut $1 / 50 = 0{,}02$ s, soit 20 ms.
- [1] Le retard vaut :

  $$\Delta t = 20 \times \frac{36{,}87}{360} \approx 2{,}05 \text{ ms}$$

::::

**Conclusion.** Le moteur reçoit une puissance active de 1 104 W ; son courant est en retard d'environ 2,05 ms, soit 36,9°, sur la tension.

:::

```python run
from math import acos, degrees

VOLTAGE_RMS_V = 230
CURRENT_RMS_A = 6
POWER_FACTOR = 0.8
FREQUENCY_HZ = 50


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


active = VOLTAGE_RMS_V * CURRENT_RMS_A * POWER_FACTOR
apparent = VOLTAGE_RMS_V * CURRENT_RMS_A
phase_deg = degrees(acos(POWER_FACTOR))
delay_ms = 1000 / FREQUENCY_HZ * phase_deg / 360
print(f"puissance active : {fr(active, 0)} W")
print(f"puissance apparente : {fr(apparent, 0)} VA")
print(f"déphasage : {fr(phase_deg)}° ; retard : {fr(delay_ms)} ms")
```

![Exercice 4 : tension de crête ≈ 325 V et courant de crête ≈ 8,5 A, à 50 Hz ; le courant passe par zéro ≈ 2,05 ms après la tension, soit φ ≈ 36,9° ; P = 1104 W](img/sig-touret.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la tension, de crête $230 \sqrt{2} \approx 325$ V.
- **La courbe orange.** C'est le courant, de crête $6 \sqrt{2} \approx 8{,}5$ A, tracé sur sa propre échelle à droite.
- **Interprétation.** L'écart de 2,05 ms entre les deux passages par zéro donne le déphasage. Plus il est grand, plus la puissance active est faible pour le même courant.

## Exercice 5 — Combien de temps la tension dépasse-t-elle 230 V ?

**Difficulté : 4/5**

**Énoncé.** La tension du secteur s'écrit $u(t) = 230\sqrt{2} \sin(100\pi t)$, en volts. Un relais à seuil s'enclenche dès que $u(t)$ dépasse 230 V.

1. Montrer que $u(t) > 230$ équivaut à $\sin(100\pi t) > \sqrt{2} / 2$.
2. Sur $[0 \,; \pi]$, quand a-t-on $\sin x > \sqrt{2} / 2$ ? En déduire les instants $t_1$ et $t_2$ de la première période où la tension franchit 230 V.
3. Pendant quelle durée, par période, la tension dépasse-t-elle 230 V ? Quelle fraction de la période cela représente-t-il ?

**Solution**

1. **Équivalence.** On divise les deux membres par $230\sqrt{2}$, qui est positif : $\sin(100\pi t) > 1 / \sqrt{2} = \sqrt{2} / 2$.
2. **Instants.** Sur $[0 \,; \pi]$, $\sin x > \sqrt{2} / 2$ pour $\pi / 4 < x < 3\pi / 4$. Donc $t_1 = 1 / 400$ s = 2,5 ms et $t_2 = 3 / 400$ s = 7,5 ms.
3. **Durée.** $7{,}5 - 2{,}5 = 5$ ms par période de 20 ms, soit le quart de la période ; sur la demi-période négative, la tension est sous 0.

::: demonstration

**Données.** $u(t) = 230\sqrt{2} \sin(100\pi t)$ ; seuil 230 V ; période $T = 20$ ms.

**On cherche.** Les instants de franchissement du seuil et la durée pendant laquelle $u(t) > 230$ V.

**Raisonnement.** Démonstration directe : on se ramène à une inéquation sur le sinus, qu'on résout sur le cercle trigonométrique, puis on revient au temps.

**Étapes 1 et 2, résoudre l'inéquation.**

:::: calcul Instants où la tension dépasse 230 V
- [3] On écrit la condition :

  $$230\sqrt{2} \sin(100\pi t) > 230$$

- [4] On divise par $230\sqrt{2}$, qui est positif : le sens ne change pas.

  $$\sin(100\pi t) > \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

- [4] On lit sur le cercle trigonométrique : $\sin(\pi / 4) = \sin(3\pi / 4) = \sqrt{2} / 2$. Sur $[0 \,; \pi]$, le sinus dépasse cette valeur entre ces deux angles.
- [3] On pose $x = 100\pi t$, l'angle à l'instant $t$ :

  $$\frac{\pi}{4} < 100\pi t < \frac{3\pi}{4}$$

- [4] On divise les trois membres par $100\pi$, qui est positif :

  $$\frac{1}{400} < t < \frac{3}{400}$$

- [1] La tension dépasse 230 V entre $t_1 = 2{,}5$ ms et $t_2 = 7{,}5$ ms.

::::

**Étape 3, durée.** $t_2 - t_1 = 5$ ms. Sur $[\pi \,; 2\pi]$, le sinus est négatif : la tension ne dépasse pas 230 V. La durée par période est donc 5 ms, soit $5 / 20 = 1 / 4$ de la période.

**Conclusion.** À chaque période, la tension dépasse 230 V de 2,5 ms à 7,5 ms après son passage par zéro en montant. Cela dure 5 ms sur 20 ms.

:::

```python run
from math import pi, sin, sqrt

RMS_V = 230
FREQUENCY_HZ = 50
THRESHOLD_V = 230
STEPS = 200_000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


period = 1 / FREQUENCY_HZ
dt = period / STEPS
omega = 2 * pi * FREQUENCY_HZ
peak = RMS_V * sqrt(2)
above = [k * dt for k in range(STEPS)
         if peak * sin(omega * k * dt) > THRESHOLD_V]
print(f"premier instant au-dessus : {fr(above[0] * 1000)} ms")
print(f"dernier instant au-dessus : {fr(above[-1] * 1000)} ms")
duration = len(above) * dt
share = duration / period * 100
print(f"durée : {fr(duration * 1000)} ms, soit {fr(share, 1)} % de la période")
```

![Exercice 5 : tension du secteur u(t) = 230√2 sin(100πt) sur une période de 20 ms ; seuil de 230 V franchi à 2,5 ms et à 7,5 ms ; la tension dépasse 230 V pendant 5 ms, un quart de la période](img/sig-seuil.svg)

**Sur le graphe.**

- **La zone orange.** Elle marque les 5 ms pendant lesquelles la tension dépasse 230 V.
- **Les deux points.** À 2,5 ms et 7,5 ms, la sinusoïde coupe la droite des 230 V.
- **Interprétation.** La valeur efficace n'est pas la moyenne de la tension, qui est nulle. La tension passe un quart du temps au-dessus de 230 V et, par symétrie, un autre quart au-dessous de −230 V.

## Exercice 6 — Le capteur de vibration d'une broche

**Difficulté : 4/5**

La **broche** d'une machine d'usinage, l'arbre qui porte l'outil, tourne à 6 000 tr/min. Un capteur de vibration est vissé sur un **palier**, la pièce qui guide cet arbre. Il délivre la tension $u(t) = 1{,}2 \sin(628\,t)$, en volts, avec $t$ en secondes.

![Surveillance d'une broche à 6 000 tr/min : un capteur de vibration est vissé sur le palier ; un balourd sur le rotor fait vibrer le palier à chaque tour, et l'oscilloscope affiche une sinusoïde](img/sig-montage.svg)

1. Donner la crête et calculer la valeur efficace du signal.
2. Calculer la fréquence et la période du signal.
3. Comparer la fréquence du signal à la fréquence de rotation de la broche. Que peut-on en conclure ?

**Solution**

1. La crête vaut 1,2 V. La valeur efficace vaut $1{,}2 / \sqrt{2} \approx 0{,}85$ V.

2. $f = 628 / (2\pi) \approx 100$ Hz et $T \approx 1 / 100 = 0{,}01$ s, soit ≈ 10 ms.

3. La broche fait $6\,000 / 60 = 100$ tours par seconde : c'est la fréquence du signal. La vibration revient une fois par tour. C'est ce que produit un **balourd**, une masse mal répartie autour de l'axe. D'autres défauts donnent la même fréquence, comme des poulies mal alignées : il faut une vérification.

::: demonstration

**Données.** $u(t) = 1{,}2 \sin(628\,t)$ ; vitesse de la broche : $N = 6\,000$ tr/min.

**On cherche.** La valeur efficace, la fréquence et la période du signal, puis sa comparaison avec la fréquence de rotation.

**Raisonnement.** Démonstration directe : on identifie $U_{\max}$ et $\omega$ dans $u(t) = U_{\max} \sin(\omega t)$, puis on applique $U_{\text{eff}} = U_{\max} / \sqrt{2}$ et $f = \omega / (2\pi)$.

**Valeur efficace.**

:::: calcul Valeur efficace du signal
- [3] On lit $U_{\max}$ devant le sinus, puis :

  $$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

- [4] Avec $U_{\max} = 1{,}2$ V : $1{,}2 / \sqrt{2} \approx 0{,}849$ V.
- [1] La valeur efficace vaut environ 0,85 V.

::::

**Fréquence et période.**

:::: calcul Fréquence du signal
- [3] On lit $\omega$ devant $t$, puis :

  $$f = \frac{\omega}{2\pi} \qquad T = \frac{1}{f}$$

- [4] Avec $\omega = 628$ rad/s : $f = 628 / (2\pi) \approx 99{,}9$ Hz, arrondi à 100 Hz.
- [1] La période vaut :

  $$T \approx \frac{1}{100} = 0{,}01 \text{ s} = 10 \text{ ms}$$

::::

**Fréquence de rotation.** $f_{\text{rot}} = N / 60 = 6\,000 / 60 = 100$ tr/s, soit 100 Hz : c'est, à l'arrondi près, la fréquence du signal.

**Conclusion.** Le signal a une crête de 1,2 V et une valeur efficace d'environ 0,85 V. Sa fréquence est d'environ 100 Hz et sa période d'environ 10 ms. Il vibre une fois par tour de broche : on soupçonne un balourd.

**Source.** [*Étude du balourd*, travaux pratiques d'analyse vibratoire, Éduscol, sciences et techniques industrielles (STI), « Tableau de reconnaissance des avaries »](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/16376/16376-tp-1-analyse-vibratoire-balourd.pdf), pour le balourd et les poulies désalignées, à une vibration par tour.

:::

```python run
import math

PEAK_VOLTAGE = 1.2  # V, read in front of the sine
ANGULAR_FREQUENCY = 628  # rad/s, read in front of t
SPINDLE_SPEED = 6000  # rev/min
SECONDS_PER_MINUTE = 60
MS_PER_S = 1000

rms_voltage = PEAK_VOLTAGE / math.sqrt(2)  # V
frequency = ANGULAR_FREQUENCY / (2 * math.pi)  # Hz
period = 1 / frequency  # s
rotation_frequency = SPINDLE_SPEED / SECONDS_PER_MINUTE  # rev/s

print(f"U eff ≈ {rms_voltage:.2f} V".replace(".", ","))
print(f"f ≈ {frequency:.0f} Hz ; T ≈ {period * MS_PER_S:.0f} ms")
print(f"rotation : {rotation_frequency:.0f} tr/s")
```

![Signal du capteur de vibration : u(t) = 1,2 sin(628 t) ; crête 1,2 V, valeur efficace ≈ 0,85 V ; deux crêtes sont séparées de T ≈ 10 ms, soit f ≈ 100 Hz, la fréquence de rotation de la broche à 6 000 tr/min](img/sig-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est le signal $u(t) = 1{,}2 \sin(628\,t)$ sur trois périodes.
- **Les tirets verts.** La valeur efficace, ≈ 0,85 V, sous la crête de 1,2 V.
- **La flèche violette.** Deux crêtes sont séparées de ≈ 10 ms : une vibration par tour de broche.
- **Interprétation.** Comparer la fréquence d'une vibration à celle de la rotation, c'est un moyen simple de chercher l'origine d'un défaut en maintenance.

## Exercice 7 — La sévérité vibratoire d'une broche (exercice pivot : équilibrer ou non)

**Difficulté : 5/5**

**Énoncé.** Une broche tourne à 6 000 tr/min. Un balourd fait vibrer son palier à la fréquence de rotation. Le déplacement du palier s'écrit $x(t) = X \sin(\omega t)$, où $X$ est la crête du déplacement. Un **accéléromètre**, un capteur d'accélération, mesure une accélération de crête $a_{\max} = 3{,}6$ m/s².

Le **rotor** est la partie qui tourne. Le constructeur demande de l'équilibrer dès que la **vitesse vibratoire efficace**, la valeur efficace de la vitesse du palier, dépasse 2,8 mm/s.

![Exercice 7 : broche à 6 000 tr/min ; un balourd fait vibrer le palier selon x(t) = X sin(ωt) ; un accéléromètre vissé sur le palier mesure une accélération de crête de 3,6 m/s²](img/sig-broche.svg)

**Rappel.** [Les dérivées du sinus et du cosinus](../../mathematiques/fil-1-linearite/integrales.md) : $(\sin t)' = \cos t$ et $(\cos t)' = -\sin t$ ; la dérivée de $t \mapsto g(\omega t)$ est $t \mapsto \omega \, g'(\omega t)$. La vitesse est la dérivée de la position, l'accélération celle de la vitesse.

**Rappel.** [Sur le cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), $\sin$ et $\cos$ varient entre −1 et 1 : la crête de $A \cos(\omega t)$ vaut $A$.

1. Calculer la fréquence de vibration et la pulsation $\omega$.
2. Exprimer la vitesse $v(t)$ et l'accélération $a(t)$ du palier. En déduire $V_{\max} = a_{\max} / \omega$ et $X = a_{\max} / \omega^2$.
3. Calculer la vitesse vibratoire efficace. Faut-il équilibrer la broche ?
4. Après équilibrage, l'accéléromètre mesure 1,8 m/s² de crête. Conclure.

**Solution**

1. **Fréquence.** $f = 6\,000 / 60 = 100$ Hz ; $\omega = 2\pi \times 100 \approx 628{,}3$ rad/s.
2. **Dérivées.** $v(t) = X\omega \cos(\omega t)$ et $a(t) = -X\omega^2 \sin(\omega t)$. Donc $a_{\max} = X\omega^2$ et $V_{\max} = X\omega = a_{\max} / \omega \approx 5{,}73$ mm/s ; $X \approx 9{,}1$ µm.
3. **Efficace.** $V_{\text{eff}} = 5{,}73 / \sqrt{2} \approx 4{,}05$ mm/s : plus que 2,8 mm/s, il faut équilibrer.
4. **Après.** L'accélération est divisée par 2, donc la vitesse aussi : $V_{\text{eff}} = 4{,}05 / 2 \approx 2{,}03$ mm/s. C'est moins que 2,8 mm/s : la broche est acceptée.

**Décision : équilibrer le rotor ; la vitesse vibratoire passe de 4,05 mm/s à 2,03 mm/s efficaces, sous le seuil de 2,8 mm/s.**

::: demonstration

**Données.** $N = 6\,000$ tr/min ; $x(t) = X \sin(\omega t)$ ; $a_{\max} = 3{,}6$ m/s², puis 1,8 m/s² ; seuil $V_{\text{eff}} \leq 2{,}8$ mm/s.

**On cherche.** La vitesse vibratoire efficace, avant et après équilibrage.

**Raisonnement.** Démonstration directe : on dérive deux fois la position pour relier l'accélération mesurée à la vitesse. On passe ensuite de la crête à la valeur efficace, puis on remplace par les nombres.

**Étape 1, dériver deux fois.**

:::: calcul Vitesse et accélération du palier
- [3] La position est $x(t) = X \sin(\omega t)$. On applique la règle du rappel, avec $g = \sin$ et $g' = \cos$ :

  $$v(t) = X\omega \cos(\omega t)$$

- [4] On dérive encore, avec $g = \cos$ et $g' = -\sin$ ; un second facteur $\omega$ apparaît :

  $$a(t) = -X\omega^2 \sin(\omega t)$$

- [4] Le sinus et le cosinus varient entre −1 et 1 : les crêtes sont $V_{\max} = X\omega$ et $a_{\max} = X\omega^2$.
- [1] On divise $a_{\max}$ par $\omega$, puis par $\omega^2$ :

  $$V_{\max} = \frac{a_{\max}}{\omega} \qquad X = \frac{a_{\max}}{\omega^2}$$

::::

**Étape 2, la valeur efficace.** La vitesse $v(t)$ est sinusoïdale, on divise donc sa crête par $\sqrt{2}$ :

$$V_{\text{eff}} = \frac{V_{\max}}{\sqrt{2}} = \frac{a_{\max}}{\omega \sqrt{2}}$$

**Étape 3, avant équilibrage.** Le balourd fait un tour par tour de broche : la fréquence vaut 100 Hz et la pulsation 628,3 rad/s environ. L'application numérique donne :

$$V_{\text{eff}} = \frac{3{,}6}{628{,}3 \times \sqrt{2}} \approx 4{,}05 \times 10^{-3} \text{ m/s}$$

C'est 4,05 mm/s, plus que 2,8 mm/s.

**Étape 4, après équilibrage.** L'accélération est divisée par 2 et la pulsation n'a pas changé. La vitesse efficace est donc divisée par 2, soit environ 2,03 mm/s.

**Conclusion.** Avant équilibrage, le palier dépasse la limite du constructeur, alors que son déplacement n'atteint que 9,1 µm de part et d'autre de sa position moyenne. L'équilibrage ramène la vitesse efficace à 2,03 mm/s.

:::

```python run
from math import pi, sqrt

SPEED_RPM = 6000
PEAK_ACCELERATIONS = (3.6, 1.8)  # m/s², avant et après équilibrage
LIMIT_MM_PER_S = 2.8


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


frequency = SPEED_RPM / 60
omega = 2 * pi * frequency
print(f"fréquence : {fr(frequency, 0)} Hz ; pulsation : {fr(omega, 1)} rad/s")
for label, peak_acc in zip(("avant", "après"), PEAK_ACCELERATIONS):
    peak_speed = peak_acc / omega * 1000          # mm/s
    displacement = peak_acc / omega ** 2 * 1e6    # µm
    rms_speed = peak_speed / sqrt(2)
    verdict = "à équilibrer" if rms_speed > LIMIT_MM_PER_S else "acceptée"
    print(f"{label} : X = {fr(displacement, 1)} µm ; "
          f"V crête = {fr(peak_speed)} mm/s")
    print(f"  V efficace = {fr(rms_speed)} mm/s : {verdict}")
```

![Exercice 7 : vitesse vibratoire du palier sur deux périodes (20 ms) ; avant équilibrage, crête ≈ 5,73 mm/s et valeur efficace ≈ 4,05 mm/s ; après, crête ≈ 2,86 mm/s et valeur efficace ≈ 2,03 mm/s ; seuil efficace 2,8 mm/s](img/sig-broche-graphe.svg)

**Sur le graphe.**

- **La courbe rouge.** Avant équilibrage, la vitesse oscille entre −5,73 et 5,73 mm/s.
- **La courbe verte.** Après équilibrage, la crête est divisée par 2 : environ 2,86 mm/s.
- **Interprétation.** Les droites pointillées des valeurs efficaces encadrent le seuil de 2,8 mm/s : 4,05 au-dessus, 2,03 en dessous.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une tension répète le même motif toutes les 10 ms. Calculez sa fréquence.
2. Un transformateur délivre une tension sinusoïdale de 24 V efficaces. Calculez sa crête, à 1 V près.
3. Nadia affirme : « La tension du secteur vaut 230 V en moyenne sur une période. » Vrai ou faux ? Justifiez par une phrase.
4. À 50 Hz, un courant passe par zéro en montant 5 ms après la tension. Calculez son déphasage, en degrés.
5. Cette question vient du cours de Seconde sur la loi d'Ohm. Une résistance de 46 Ω est branchée sous 230 V efficaces. Calculez le courant efficace, puis la puissance.

**Solution**

1. **100 Hz.** La période vaut 0,01 s, et la fréquence est son inverse. À revoir : [Période et fréquence](#periode-et-frequence).
2. **34 V.** On multiplie 24 par la racine carrée de 2. À revoir : [Calculer la valeur efficace](#calculer-la-valeur-efficace).
3. **Faux : la moyenne est nulle.** La tension est autant positive que négative ; 230 V est la valeur efficace. À revoir : [La valeur efficace](#la-valeur-efficace).
4. **90°.** 5 ms est le quart de la période, donc un quart de tour. À revoir : [Calculer le déphasage](#calculer-le-dephasage).
5. **5 A et 1 150 W.** On divise 230 par 46, puis on multiplie 230 par 5. Avec les valeurs efficaces, une résistance se calcule comme en courant continu. À revoir : [loi d'Ohm, puissance et énergie](tension-courant-ohm.md).

## L'essentiel

- Une sinusoïde se décrit par sa crête, sa pulsation et sa phase à l'origine.
  - $\boldsymbol{u(t) = U_{\max} \sin(\omega t + \varphi_u)}$
- La pulsation, la fréquence et la période sont liées ; dans le sinus, l'angle est en radians.
  - $\boldsymbol{\omega = 2\pi f}$
  - $\boldsymbol{f = \dfrac{1}{T}}$
- La valeur efficace est celle des plaques et des voltmètres ; un composant doit supporter la crête.
  - $\boldsymbol{U_{\text{eff}} = \dfrac{U_{\max}}{\sqrt{2}}}$
- Le retard du courant sur la tension se traduit en angle : le déphasage.
  - $\boldsymbol{\varphi = 2\pi \, \dfrac{\Delta t}{T}}$
- La puissance active est la puissance moyenne reçue ; elle baisse quand le déphasage augmente.
  - $\boldsymbol{P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi}$
- Réseau français : 50 Hz, 230 V efficaces sur une prise et 400 V entre phases, soit environ 325 V et 566 V de crête.
- Image mentale : une grande roue. La hauteur d'une nacelle monte et descend comme la tension du secteur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer de l'efficace à la crête | $U_{\max} = U_{\text{eff}} \sqrt{2}$, si le signal est sinusoïdal | Les formules |
| Écrire l'équation d'un signal | $\omega = 2\pi f$, puis $u(t) = U_{\max} \sin(\omega t + \varphi_u)$ | Exemple travaillé |
| Lire un oscillogramme | $f = 1 / T$, $U_{\text{eff}} = U_{\max} / \sqrt{2}$ | Exercice 1 |
| Garder le rapport U / f d'un variateur | $U_2 = U_1 \times f_2 / f_1$ | Exercice 2 |
| Mesurer un déphasage | $\varphi = 360° \times \Delta t / T$ | Exercices 3 et 4 |
| Calculer une puissance active | $P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi$ | Exercice 4 |
| Trouver un facteur de puissance | $k = P / S$, avec $S = U_{\text{eff}} \, I_{\text{eff}}$ | Exercice 4 |
| Trouver quand un signal dépasse un seuil | résoudre $\sin x > c$ sur le cercle, avec $c$ = seuil / crête | Exercice 5 |
| Lire une équation de signal | $f = \omega / (2\pi)$, $T = 1 / f$ | Exercice 6 |
| Soupçonner un balourd | comparer la fréquence de vibration au nombre de tours par seconde | Exercice 6 |
| Passer de l'accélération à la vitesse | $V_{\max} = a_{\max} / \omega$, pour une vibration sinusoïdale | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*Sinusoidal Functions*, cours 18.03SC d'équations différentielles, Massachusetts Institute of Technology, 2011 (en anglais)](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/6aa608816eca943e2bd9cff517d88362_MIT18_03SCF11_s7_1text.pdf) : preuves « Du point tournant à l'équation » et « Du retard à l'angle ».
- [A. M. Niknejad, *Lecture 19: AC Power*, université de Californie à Berkeley, 2012 (en anglais)](https://rfic.eecs.berkeley.edu/courses/ee42_100/pdf/lect19.pdf) : preuves « D'où vient la racine de 2 » et « La puissance moyenne en régime sinusoïdal ».
- [Programme de physique-chimie et mathématiques de terminale STI2D, Éduscol, 2019](https://eduscol.education.gouv.fr/sites/default/files/document/spe261annexe1158935pdf-84513.pdf) : définitions de la puissance active, de la puissance apparente et du facteur de puissance.
- [*Étude du balourd*, travaux pratiques d'analyse vibratoire, Éduscol, sciences et techniques industrielles](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/16376/16376-tp-1-analyse-vibratoire-balourd.pdf) : défauts qui font vibrer une machine une fois par tour, exercice 6.

## Vidéos et liens

- [Vidéo — Emmanuelle Ruelle : valeur efficace d'un signal sinusoïdal, Première STI2D](https://www.youtube.com/watch?v=wdnpJ2XCoVM)
- [Vidéo — Arnaud Brugère, lycée Branly (Lyon) : déterminer la phase à l'origine d'un signal sinusoïdal](https://www.youtube.com/watch?v=TSA_ZCLKTVA)
- [Vidéo — Physagreg : mesurer un déphasage à l'oscilloscope, travaux pratiques](https://www.youtube.com/watch?v=5c3R1aqaUrw)
- [Vidéos : le point tournant et la sinusoïde (YouTube)](https://www.youtube.com/results?search_query=point+tournant+sinuso%C3%AFde+cercle+trigonom%C3%A9trique)
- [Vidéos : valeur efficace d'une tension sinusoïdale (YouTube)](https://www.youtube.com/results?search_query=valeur+efficace+tension+sinuso%C3%AFdale)
- [Vidéos : période, fréquence et pulsation (YouTube)](https://www.youtube.com/results?search_query=p%C3%A9riode+fr%C3%A9quence+pulsation+signal+sinuso%C3%AFdal)
- [Vidéos : mesurer un déphasage à l'oscilloscope (YouTube)](https://www.youtube.com/results?search_query=mesurer+d%C3%A9phasage+oscilloscope)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
