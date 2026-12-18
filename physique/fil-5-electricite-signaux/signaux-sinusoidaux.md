---
id: Timmy-PHY-ELE-SSIN-001
titre: Signaux sinusoïdaux et courant alternatif
niveau: intermediaire
classe: Terminale
tags: [terminale, alternatif, sinusoïde, période, fréquence, pulsation, valeur efficace, déphasage]
ordre: 4
resume: Le point tournant mis en mouvement dessine la sinusoïde u(t) = U max sin(ωt + φ). La période T, la fréquence f = 1 / T et la pulsation ω = 2πf décrivent le rythme ; la valeur efficace U max / √2 décrit l'énergie ; le déphasage φ = 2π Δt / T mesure le retard du courant sur la tension. Le secteur 230 V, 50 Hz monte à ≈ 325 V crête.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [capteurs et mesure](capteurs-mesure.md) (1ère) · outil maths : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), puis [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md) · **Sert à** : [moteurs électriques](electromecanique-moteurs.md) (BUT), puis les [asservissements](asservissements.md) (BUT)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · régime sinusoïdal, puissance active, puissance apparente, facteur de puissance k = P / S

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Terminale (2019) étudie des ondes progressives sinusoïdales (période, longueur d'onde, retard, vus dès la Première) et, en activité numérique, la somme de deux signaux sinusoïdaux synchrones dont on fait varier la phase à l'origine ; il ne traite ni le courant alternatif, ni la valeur efficace, ni le déphasage d'un courant sur une tension. Ces notions sont celles de la série STI2D : le programme de Première STI2D étudie les grandeurs périodiques et sinusoïdales, leur valeur moyenne et leur valeur efficace, et sa partie mathématiques les fonctions $t \mapsto A \sin(\omega t + \varphi)$ (amplitude, période, phase à l'origine) ; celui de Terminale STI2D étudie le régime sinusoïdal, la puissance active, la puissance apparente et le facteur de puissance $k = P / S$. Le mot « pulsation » n'est employé par aucun de ces programmes, qui écrivent seulement $\omega$. Ce cours emploie ces notions parce que les plaques des machines et l'oscilloscope de l'atelier les affichent.

## Le point tournant

<!-- zone-niveau point-tournant : Seconde → Terminale -->

::: niveau Seconde
En Seconde, on a vu qu'un signal **périodique** reproduit le même motif à intervalles de temps réguliers. Le courant du secteur en est un : il n'est pas constant, il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle, comme l'extrémité d'une aiguille de montre qui tournerait très vite.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$ ; pour le secteur, $U_{\max} \approx 325$ V. Il fait 50 tours par seconde : un tour de 360° dure 20 ms, donc il tourne de $360 \div 20 = 18°$ par milliseconde. On regarde sa **hauteur** au-dessus du diamètre horizontal. Tant que l'angle reste entre 0° et 90°, le triangle rectangle formé par le centre, le point $M$ et sa projection sur le diamètre donne, avec le sinus vu en mathématiques : hauteur $= U_{\max} \times \sin(\text{angle})$. Exemple : après ≈ 3,3 ms, l'angle vaut 60°, et la hauteur vaut $325 \times \sin 60° \approx 281$ V. Au-delà de 180°, le point passe sous le diamètre et la hauteur devient négative ; le sinus d'un angle quelconque, défini sur le cercle trigonométrique, sera vu en mathématiques en Première.

Si l'on reporte cette hauteur en fonction de l'angle, on obtient une courbe en forme de vague, la **sinusoïde**. Un tour complet du point, 360°, donne un motif complet : une **période** de la courbe. Le mot sinusoïde et cette description par un point tournant ne sont pas au programme de Seconde : les ondes sinusoïdales sont étudiées en Première, en spécialité physique-chimie de la voie générale, et les grandeurs sinusoïdales en Première STI2D.
:::

::: niveau Première
En Première, on a étudié des ondes périodiques **sinusoïdales**. Le courant du secteur varie aussi de façon sinusoïdale : il n'est pas constant, il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$ ; pour le secteur, $U_{\max} \approx 325$ V. Comme sur le cercle trigonométrique vu en mathématiques en Première, son angle se mesure en **radians** : un tour vaut $2\pi$ rad. L'angle augmente proportionnellement au temps : $\theta = \omega t$, où $\omega$ est l'angle parcouru en une seconde, en radians par seconde. L'ordonnée du point vaut $U_{\max} \sin \theta$, avec le sinus d'un nombre réel vu en mathématiques. Exemple : pour $\theta = \pi / 3$ rad, soit 60°, l'ordonnée vaut $325 \times \sin(\pi / 3) \approx 281$ V.

Si l'on reporte cette ordonnée en fonction de l'angle, on obtient une **sinusoïde** ; la courbe de la fonction sinus sera étudiée en mathématiques en Terminale dans la voie générale, alors que la partie mathématiques du programme de Première STI2D fait déjà tracer les courbes des fonctions $t \mapsto A \sin(\omega t + \varphi)$. Un tour complet du point, 360° ou $2\pi$ rad, donne une **période** de la courbe.
:::

::: niveau Terminale
Le courant du secteur n'est pas constant : il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$. À chaque instant, son angle vaut $\theta = \omega t$. Son ordonnée vaut $U_{\max} \sin \theta$. Si l'on reporte cette ordonnée en fonction de l'angle, on obtient une **sinusoïde**. Un tour complet du point, 360°, donne une **période** de la courbe.
:::

![Le point tournant : le point M tourne sur un cercle de rayon U max ; à l'angle θ = ωt = 60°, son ordonnée vaut U max × sin 60° ; reportée à l'abscisse θ, elle dessine la sinusoïde ; un tour complet de 360° correspond à une période T](img/sig-tournant.svg)

Trois nombres suffisent à décrire une sinusoïde : sa hauteur, son rythme et son décalage.

```mermaid
flowchart TB
    P["Point tournant<br/>rayon U max, vitesse ω"] --> S["Sinusoïde<br/>u(t) = U max sin(ωt + φ)"]
    S --> A["Hauteur<br/>U max, U eff"]
    S --> R["Rythme<br/>T, f, ω"]
    S --> D["Décalage<br/>déphasage φ"]
```

> **À retenir** : une sinusoïde est un cercle vu de profil. Le rayon donne l'amplitude, la vitesse de rotation donne la fréquence, l'avance d'angle donne le déphasage.

::: facile
Un point tourne sur un cercle.
On regarde sa hauteur à chaque instant.
Cette hauteur dessine une vague : la **sinusoïde**.
Un tour de cercle donne une vague complète.
:::

## Période et fréquence

<!-- zone-niveau periode-frequence : Seconde → Terminale -->

::: niveau Seconde
Comme pour un signal sonore en Seconde, la **période** $T$ est la durée d'un motif complet, par exemple entre deux crêtes, et la **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz). Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 1 / 50 = 0{,}02$ s, soit 20 ms. Sur la représentation temporelle ci-dessous, on lit deux crêtes successives à 5 ms et à 25 ms : $25 - 5 = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation**, notée $\omega$ (la lettre grecque « oméga »). Le point fait 50 tours par seconde, soit $50 \times 360 = 18\,000°$ par seconde. Les physiciens ne comptent pas cet angle en degrés mais en **radians** : un tour complet vaut $2\pi \approx 6{,}28$ radians. La pulsation vaut donc $\omega = 2\pi \times 50 \approx 314$ radians par seconde (rad/s). Le radian et la pulsation ne sont pas au programme de Seconde : le radian sera vu en mathématiques en Première.
:::

::: niveau Première
La **période** $T$ est la durée d'un motif complet, par exemple entre deux crêtes ; pour une onde, on l'a reliée en Première à la longueur d'onde et à la célérité. La **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz). Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation** $\omega$, en radians par seconde. Un tour vaut $2\pi$ radians et le point en fait $f$ par seconde, donc $\omega = 2\pi f$ : pour le secteur, $\omega = 2\pi \times 50 \approx 314$ rad/s. Le mot « pulsation » n'est pas employé par les programmes de physique-chimie de Première : en série STI2D, la partie mathématiques écrit seulement $\omega$ dans les fonctions $t \mapsto A \sin(\omega t + \varphi)$.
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
La tension du secteur monte à ≈ 325 V, descend à ≈ −325 V et passe par 0. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension constante (continue) qui chaufferait une résistance autant que la tension alternative.

Pourquoi pas la moyenne de la tension ? Sur une période, la tension est positive pendant 10 ms et négative pendant 10 ms, de façon symétrique : sa moyenne est nulle, alors que la résistance chauffe pendant tout ce temps. Il faut une grandeur qui ne dépend pas du signe. Avec la loi d'Ohm, $U = R \times I$, vue en Seconde, et la puissance $P = U \times I$, vue au collège, la puissance reçue par une résistance vaut $P = U \times U / R$ : elle dépend du **carré** de la tension, toujours positif. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée. Pour le secteur, la crête vaut exactement $230 \times \sqrt{2} \approx 325$ V, et $u^2$ oscille entre 0 et $(230 \times \sqrt{2})^2 = 230^2 \times 2 = 105\,800$ V², de façon symétrique autour de la moitié, $52\,900$ V² : c'est sa moyenne, et $\sqrt{52\,900} = 230$ V. Pour une sinusoïde, on divise toujours la crête par $\sqrt{2} \approx 1{,}414$ : $325 \div 1{,}414 \approx 230$ V.

Les voltmètres et les plaques affichent la valeur efficace ; l'oscilloscope montre la crête. La valeur efficace n'est pas au programme de Seconde : elle est étudiée en Première dans la série STI2D, et n'est au programme de physique-chimie d'aucune classe du lycée dans la voie générale.
:::

::: niveau Première
La tension du secteur monte à ≈ 325 V, descend à ≈ −325 V et passe par 0 : sa valeur moyenne sur une période est nulle. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension continue qui chaufferait une résistance autant que la tension alternative, c'est-à-dire qui y produirait le même effet Joule.

En Première, on étudie l'effet Joule dans un dipôle ohmique. La puissance dissipée par effet Joule vaut $P = U \times I$ ; avec la loi d'Ohm, $U = R \times I$, elle s'écrit $P = R \times I^2$, ou encore, avec $I = U / R$, $P = U^2 / R$ : l'énergie dissipée dépend du carré de la tension. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée. Pour une sinusoïde, la moyenne de $u^2$ vaut $U_{\max}^2 / 2$ : pour le secteur, $u^2$ monte à $(230\sqrt{2})^2 = 105\,800$ V² et sa moyenne vaut $52\,900$ V², soit $230^2$. La valeur efficace vaut donc $U_{\max} / \sqrt{2}$.

Les voltmètres et les plaques affichent la valeur efficace ; l'oscilloscope montre la crête. La valeur efficace est au programme de physique-chimie de Première STI2D (grandeurs périodiques, valeur moyenne, valeur efficace) ; le programme de Première de la voie générale ne l'étudie pas.
:::

::: niveau Terminale
La tension du secteur monte à ≈ 325 V, descend à ≈ −325 V et passe par 0. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension continue qui chaufferait une résistance autant que la tension alternative.

L'énergie dissipée dans une résistance dépend du carré de la tension. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée. Pour une sinusoïde, la moyenne de $u^2$ vaut $U_{\max}^2 / 2$ : la valeur efficace vaut $U_{\max} / \sqrt{2}$. Les voltmètres et les plaques affichent la valeur efficace ; l'oscilloscope montre la crête.
:::

::: facile
La tension du secteur monte jusqu'à 325 volts.
Elle chauffe comme une tension fixe de 230 volts.
Ce nombre, 230 volts, est la **valeur efficace**.
Les appareils de mesure affichent cette valeur.
:::

## Le déphasage

<!-- zone-niveau dephasage : Seconde → Terminale -->

::: niveau Seconde
Dans un moteur, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Exemple du cours : sur le secteur, à 50 Hz, la crête du courant arrive $\Delta t = 2$ ms après celle de la tension. Ce retard représente $2 \div 20 = 0{,}1$ période, soit un dixième de tour du point tournant. Mesuré en angle, il vaut $360° \times 0{,}1 = 36°$ : c'est le **déphasage**, noté $\varphi$ (la lettre grecque « phi »).

Le déphasage règle la part de la puissance vraiment utile. Plus tard, dans le cours sur les moteurs électriques (BUT), la puissance d'un moteur s'écrit avec le **facteur de puissance** $\cos \varphi$, le cosinus de cet angle, celui du triangle rectangle : $\cos 36° \approx 0{,}81$. Le déphasage et le facteur de puissance ne sont pas au programme de Seconde : le facteur de puissance, défini comme le rapport $P / S$ de deux puissances, est étudié en Terminale dans la série STI2D.
:::

::: niveau Première
Dans un moteur, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Comme le **retard** d'une onde vu en Première, ce décalage se mesure d'abord en temps : à 50 Hz, la crête du courant arrive $\Delta t = 2$ ms après celle de la tension. Mesuré en angle, il s'appelle le **déphasage** $\varphi$. Une période complète vaut 360°, soit $2\pi$ radians ; un retard $\Delta t$ vaut donc la fraction $\Delta t / T$ de ce tour : $2 / 20 = 0{,}1$, soit $\varphi = 36°$, ou $2\pi \times 0{,}1 \approx 0{,}628$ rad.

Le déphasage règle la part de la puissance vraiment utile : dans le cours sur les moteurs électriques (BUT), la puissance d'un moteur s'écrit avec le **facteur de puissance** $\cos \varphi$ ; pour ce moteur, $\cos 36° \approx 0{,}81$. Ni le déphasage ni le facteur de puissance ne sont au programme de physique-chimie de Première : le facteur de puissance est étudié en Terminale dans la série STI2D.
:::

::: niveau Terminale
Dans un moteur, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Ce retard, mesuré en angle, est le **déphasage** $\varphi$. Une période complète vaut 360°, soit $2\pi$ radians ; un retard $\Delta t$ vaut donc la fraction $\Delta t / T$ de ce tour.

Le déphasage règle la part de la puissance vraiment utile : dans le cours sur les moteurs électriques (BUT), la puissance d'un moteur s'écrit avec le **facteur de puissance** $\cos \varphi$.
:::

::: facile
Dans un moteur, le courant arrive un peu après la tension.
Ce petit retard s'appelle le **déphasage**.
On le mesure comme un angle.
Une vague complète vaut 360 degrés.
:::

# Les formules

## L'équation d'une sinusoïde

La valeur instantanée de la tension s'écrit :

$$u(t) = U_{\max} \sin(\omega t + \varphi)$$

La pulsation, la fréquence et la période sont liées :

$$\omega = 2\pi f = \frac{2\pi}{T}$$

$$f = \frac{1}{T}$$

**Ce que cela représente.**

- **Données.** Le secteur français : $f = 50$ Hz.
- **Méthode.** On inverse la fréquence, puis on multiplie par $2\pi$.
- **Résultat.** $T = 1 / f = 1 / 50 = 0{,}02$ s, soit 20 ms, et $\omega = 2\pi f = 2\pi \times 50 \approx 314$ rad/s.
- **Interprétation.** Dans $\sin(\omega t)$, l'argument est un angle en radians : on écrit $\sin(314\,t)$, jamais $\sin(50\,t)$.

## La valeur efficace

Pour une tension sinusoïdale :

$$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

**Ce que cela représente.**

- **Données.** Le secteur affiche 230 V efficaces.
- **Méthode.** On multiplie la valeur efficace par $\sqrt{2}$ pour retrouver la crête.
- **Résultat.** $U_{\max} = U_{\text{eff}} \sqrt{2} = 230 \times \sqrt{2} \approx 325$ V. Le carré $u^2$ monte à $105\,800$ V² et sa moyenne vaut $52\,900$ V², soit $230^2$.
- **Interprétation.** L'isolement des câbles et des condensateurs se dimensionne avec la crête, ≈ 325 V, pas avec 230 V.

![Valeur efficace du secteur : à gauche, u(t) monte à ≈ 325 V crête alors que la valeur efficace vaut 230 V ; à droite, le carré u² oscille entre 0 et 105 800 V², sa moyenne vaut 52 900 V² = 230², donc U eff = √52 900 = 230 V](img/sig-efficace.svg)

## Le déphasage

Un retard $\Delta t$ sur une période $T$ correspond à l'angle :

$$\varphi = 2\pi \, \frac{\Delta t}{T} \ \text{(rad)} \qquad \varphi = 360° \times \frac{\Delta t}{T}$$

**Ce que cela représente.**

- **Données.** Sur un moteur à 50 Hz, la crête du courant arrive 2 ms après celle de la tension.
- **Méthode.** On divise le retard par la période, puis on multiplie par 360°.
- **Résultat.** $\varphi = 360° \times \Delta t / T = 360° \times 2 / 20 = 36°$.
- **Interprétation.** Le courant est en retard sur la tension : c'est le cas de tous les moteurs, à cause de leurs bobinages.

![Déphasage d'un courant sur une tension à 50 Hz : la crête de i arrive Δt = 2 ms après celle de u, sur une période T = 20 ms ; le déphasage vaut φ = 360° × 2 / 20 = 36°, le courant est en retard](img/sig-dephasage.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U_{\max}$ | valeur crête, en V | ≈ 325 V sur le secteur : elle dimensionne l'isolement |
| $U_{\text{eff}}$ | valeur efficace, en V | 230 V en monophasé, 400 V entre phases en triphasé |
| $T$ | période, en s | 20 ms sur le réseau |
| $f$ | fréquence, en Hz | 50 Hz ; 25 Hz en sortie d'un variateur |
| $\omega$ | pulsation, en rad/s | ≈ 314 rad/s sur le réseau |
| $\varphi$ | déphasage, en rad ou en degrés | 36° entre courant et tension d'un moteur |
| $\Delta t$ | retard mesuré à l'oscilloscope, en s | 2 ms |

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

Au BUT, les [moteurs électriques](electromecanique-moteurs.md) triphasés tournent au rythme de la fréquence du réseau, et leur puissance utile dépend de $\cos \varphi$. La même équation décrit les [vibrations](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) d'une machine : $x(t) = A \sin(\omega t + \varphi)$, autre grandeur, même sinusoïde.

# Exemple travaillé

**Une perceuse à colonne est branchée sur le secteur monophasé, 230 V, 50 Hz.** On observe la tension à ses bornes à l'oscilloscope. On cherche la crête, la période, la pulsation, l'équation de la tension et sa valeur à 5 ms.

**Étape 1, la crête.**

$$U_{\max} = U_{\text{eff}} \sqrt{2} = 230 \times \sqrt{2} \approx 325 \text{ V}$$

**Étape 2, la période.**

$$T = \frac{1}{f} = \frac{1}{50} = 0{,}02 \text{ s} = 20 \text{ ms}$$

**Étape 3, la pulsation.**

$$\omega = 2\pi f = 2\pi \times 50 = 100\pi \approx 314 \text{ rad/s}$$

**Étape 4, l'équation.** L'origine des temps est prise quand la tension passe par zéro en montant, donc $\varphi = 0$ :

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

> **Piège classique** : croire que 230 V est le maximum. 230 V est la valeur efficace ; la crête vaut $230\sqrt{2} \approx 325$ V. Un condensateur ou un pont de diodes choisi pour 230 V claque.

> **Piège n°2** : confondre $\omega$ et $f$. La fréquence se compte en hertz, la pulsation en radians par seconde, et $\omega = 2\pi f$. Écrire $\sin(50\,t)$ pour le secteur est faux : il faut $\sin(314\,t)$.

> **Piège n°3** : mélanger crête et efficace dans un calcul. Le voltmètre affiche l'efficace, l'oscilloscope montre la crête. 325 V lus à l'oscilloscope font $325 / \sqrt{2} \approx 230$ V efficaces.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire un oscillogramme

**Difficulté : 1/5**

**Énoncé.** L'oscilloscope affiche la tension sinusoïdale de sortie d'un générateur basse fréquence. On lit une valeur crête de 17 V et une période de 4 ms.

1. Calculer la fréquence du signal.
2. Calculer sa valeur efficace.
3. Calculer sa pulsation.

**Solution**

1. **Fréquence.** $f = 1 / 0{,}004 = 250$ Hz.
2. **Valeur efficace.** $U_{\text{eff}} = 17 / \sqrt{2} \approx 12{,}0$ V.
3. **Pulsation.** $\omega = 2\pi \times 250 = 500\pi \approx 1\,571$ rad/s.

::: demonstration

**Données.** $U_{\max} = 17$ V ; $T = 4$ ms $= 0{,}004$ s.

**On cherche.** La fréquence $f$, la valeur efficace $U_{\text{eff}}$ et la pulsation $\omega$.

**Raisonnement.** Démonstration directe : on applique les définitions du cours, $f = 1 / T$, $U_{\text{eff}} = U_{\max} / \sqrt{2}$ pour une sinusoïde et $\omega = 2\pi f$.

**Étape 1, fréquence.**

$$f = \frac{1}{T} = \frac{1}{0{,}004} = 250 \text{ Hz}$$

**Étape 2, valeur efficace.**

$$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}} = \frac{17}{\sqrt{2}} \approx 12{,}0 \text{ V}$$

**Étape 3, pulsation.**

$$\omega = 2\pi f = 2\pi \times 250 = 500\pi \approx 1\,571 \text{ rad/s}$$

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

Un variateur alimente le moteur d'une broche. À pleine vitesse, il délivre 400 V efficaces entre phases à 50 Hz. Pour faire tourner la broche deux fois moins vite, il passe à 25 Hz en gardant le rapport $U_{\text{eff}} / f$ constant.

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

**Période et pulsation.**

:::: calcul Période et pulsation à 25 Hz
- [3] On écrit les deux relations :

  $$T = \frac{1}{f} \qquad \omega = 2\pi f$$

- [4] Avec $f = 25$ Hz : $T = 1 / 25 = 0{,}04$ s et $\omega = 2\pi \times 25 \approx 157{,}1$ rad/s.
- [1] La période vaut 40 ms, la pulsation vaut environ 157 rad/s.

::::

**Tension efficace.**

:::: calcul Tension à 25 Hz
- [3] Le rapport est constant :

  $$\frac{U_{25}}{25} = \frac{U_{50}}{50}$$

- [4] Avec $U_{50} = 400$ V : $400 / 50 = 8$ V/Hz.
- [1] Application numérique :

  $$U_{25} = 8 \times 25 = 200 \text{ V}$$

::::

**Crêtes.**

:::: calcul Crêtes à 50 et 25 Hz
- [3] La crête vaut :

  $$U_{\max} = U_{\text{eff}} \sqrt{2}$$

- [4] À 50 Hz : $400 \times \sqrt{2} \approx 565{,}7$ V ; à 25 Hz : $200 \times \sqrt{2} \approx 282{,}8$ V.
- [1] Les crêtes valent environ 566 V et 283 V.

::::

**Conclusion.** À 25 Hz, la période vaut 40 ms, la pulsation ≈ 157 rad/s, la tension 200 V efficaces, soit ≈ 283 V crête contre ≈ 566 V à 50 Hz.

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
- **Interprétation.** Le variateur change la fréquence pour changer la vitesse du moteur ; la forme sinusoïdale et les relations $T = 1 / f$, $\omega = 2\pi f$ restent les mêmes.

## Exercice 3 — Le déphasage d'un moteur

**Difficulté : 3/5**

On branche un moteur sur le secteur, 50 Hz. L'oscilloscope affiche la tension $u$ et le courant $i$. Le courant passe par zéro en montant 2 ms après la tension.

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

print(f"φ ≈ {phase_shift:.3f} rad, soit {phase_shift_degrees:.0f}°")
print(f"cos φ ≈ {power_factor:.2f}")
```

![Oscillogramme d'un moteur sur le secteur à 50 Hz : la crête du courant i suit celle de la tension u de Δt = 2 ms ; φ = 2π × 2 / 20 ≈ 0,628 rad, soit 36°, et cos φ ≈ 0,81](img/sig-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la tension $u$ ; elle passe par zéro en montant à $t = 0$.
- **La courbe orange.** C'est le courant $i$, dessiné à une autre échelle ; il passe par zéro en montant à 2 ms.
- **La flèche violette.** Elle mesure le retard, $\Delta t = 2$ ms.
- **Interprétation.** Un dixième de période de retard donne un dixième de tour, 36°.

## Exercice 4 — La puissance d'un moteur monophasé

**Difficulté : 3/5**

**Énoncé.** Un moteur monophasé de touret à meuler est alimenté en 230 V, 50 Hz. Il absorbe un courant efficace de 6 A, et son facteur de puissance vaut $\cos \varphi = 0{,}8$. En régime sinusoïdal, la puissance active vaut $P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi$.

1. Calculer la puissance active absorbée.
2. Calculer le produit $U_{\text{eff}} \, I_{\text{eff}}$, appelé puissance apparente, en voltampères.
3. Calculer le déphasage $\varphi$ en degrés.
4. Calculer le retard $\Delta t$ du courant sur la tension, que l'on lirait à l'oscilloscope.

**Solution**

1. **Puissance active.** $P = 230 \times 6 \times 0{,}8 = 1\,104$ W.
2. **Puissance apparente.** $S = 230 \times 6 = 1\,380$ VA.
3. **Déphasage.** $\varphi = \cos^{-1}(0{,}8) \approx 36{,}9°$.
4. **Retard.** $\Delta t = T \times \varphi / 360° = 20 \times 36{,}87 / 360 \approx 2{,}05$ ms.

::: demonstration

**Données.** $U_{\text{eff}} = 230$ V ; $I_{\text{eff}} = 6$ A ; $\cos \varphi = 0{,}8$ ; $f = 50$ Hz.

**On cherche.** Les puissances active et apparente, le déphasage et le retard correspondant.

**Raisonnement.** Démonstration directe : on applique la relation donnée pour $P$ ; on obtient $\varphi$ avec la touche $\cos^{-1}$ ; un déphasage de 360° correspond à une période entière, d'où la proportionnalité entre $\varphi$ et $\Delta t$.

**Étape 1, puissance active.**

$$P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi = 230 \times 6 \times 0{,}8 = 1\,104 \text{ W}$$

**Étape 2, puissance apparente.** $S = 230 \times 6 = 1\,380$ VA ; on retrouve $\cos \varphi = P / S = 1\,104 / 1\,380 = 0{,}8$.

**Étape 3, déphasage.** $\varphi$ est compris entre 0° et 90° :

$$\varphi = \cos^{-1}(0{,}8) \approx 36{,}87°$$

**Étape 4, retard.** La période vaut $T = 1 / 50 = 20$ ms. Le retard est à la période ce que $\varphi$ est à 360° :

$$\Delta t = T \times \frac{\varphi}{360°} = 20 \times \frac{36{,}87}{360} \approx 2{,}05 \text{ ms}$$

**Conclusion.** Le moteur consomme 1 104 W de puissance active ; son courant est en retard d'environ 2,05 ms, soit 36,9°, sur la tension.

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
print(f"puissance active : {fr(active, 0)} W ; puissance apparente : {fr(apparent, 0)} VA")
print(f"déphasage : {fr(phase_deg)}° ; retard : {fr(delay_ms)} ms")
```

![Exercice 4 : tension de crête ≈ 325 V et courant de crête ≈ 8,5 A, à 50 Hz ; le courant passe par zéro ≈ 2,05 ms après la tension, soit φ ≈ 36,9° ; P = 1104 W](img/sig-touret.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la tension, de crête $230 \sqrt{2} \approx 325$ V.
- **La courbe orange.** C'est le courant, de crête $6 \sqrt{2} \approx 8{,}5$ A, tracé sur sa propre échelle à droite.
- **Interprétation.** L'écart de 2,05 ms entre les deux passages par zéro donne le déphasage : plus il est grand, plus la puissance active est faible pour le même courant.

## Exercice 5 — Combien de temps la tension dépasse-t-elle 230 V ?

**Difficulté : 4/5**

**Énoncé.** La tension du secteur s'écrit $u(t) = 230\sqrt{2} \sin(100\pi t)$, en volts. Un relais à seuil s'enclenche dès que $u(t)$ dépasse 230 V.

1. Montrer que, sur la première demi-période, $u(t) > 230$ équivaut à $\sin(100\pi t) > \sqrt{2} / 2$.
2. Sur $[0 \,; \pi]$, quand a-t-on $\sin x > \sqrt{2} / 2$ ? En déduire les instants $t_1$ et $t_2$ où la tension franchit 230 V.
3. Pendant quelle durée, par période, la tension dépasse-t-elle 230 V ? Quelle fraction de la période cela représente-t-il ?

**Solution**

1. **Équivalence.** On divise par $230\sqrt{2} > 0$ : $\sin(100\pi t) > 1 / \sqrt{2} = \sqrt{2} / 2$.
2. **Instants.** Sur $[0 \,; \pi]$, $\sin x > \sqrt{2} / 2$ pour $\pi / 4 < x < 3\pi / 4$. Donc $t_1 = 1 / 400$ s = 2,5 ms et $t_2 = 3 / 400$ s = 7,5 ms.
3. **Durée.** $7{,}5 - 2{,}5 = 5$ ms par période de 20 ms, soit le quart de la période ; sur la demi-période négative, la tension est sous 0.

::: demonstration

**Données.** $u(t) = 230\sqrt{2} \sin(100\pi t)$ ; seuil 230 V ; période $T = 20$ ms.

**On cherche.** Les instants de franchissement du seuil et la durée pendant laquelle $u(t) > 230$ V.

**Raisonnement.** Démonstration directe : on se ramène à une inéquation sur le sinus, qu'on résout sur le cercle trigonométrique, puis on revient au temps.

**Étape 1, inéquation.** $230\sqrt{2} > 0$, donc on peut diviser sans changer le sens :

$$230\sqrt{2} \sin(100\pi t) > 230$$

ce qui équivaut à :

$$\sin(100\pi t) > \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

**Étape 2, cercle trigonométrique.** $\sin(\pi / 4) = \sin(3\pi / 4) = \sqrt{2} / 2$, et sur $[0 \,; \pi]$ le sinus dépasse cette valeur entre ces deux angles. On pose $x = 100\pi t$ :

$$\frac{\pi}{4} < 100\pi t < \frac{3\pi}{4}$$

ce qui équivaut à :

$$\frac{1}{400} < t < \frac{3}{400}$$

soit $t_1 = 2{,}5$ ms et $t_2 = 7{,}5$ ms.

**Étape 3, durée.** $t_2 - t_1 = 5$ ms. Sur $[\pi \,; 2\pi]$, le sinus est négatif : la tension ne dépasse pas 230 V. La durée par période est donc 5 ms, soit $5 / 20 = 1 / 4$ de la période.

**Conclusion.** La tension dépasse 230 V de 2,5 ms à 7,5 ms après chaque passage par zéro en montant, soit 5 ms par période de 20 ms.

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
above = [k * dt for k in range(STEPS) if RMS_V * sqrt(2) * sin(2 * pi * FREQUENCY_HZ * k * dt) > THRESHOLD_V]
print(f"premier instant au-dessus : {fr(above[0] * 1000)} ms ; dernier : {fr(above[-1] * 1000)} ms")
duration = len(above) * dt
print(f"durée au-dessus de {THRESHOLD_V} V : {fr(duration * 1000)} ms, soit {fr(duration / period * 100, 1)} % de la période")
```

![Exercice 5 : tension du secteur u(t) = 230√2 sin(100πt) sur une période de 20 ms ; seuil de 230 V franchi à 2,5 ms et à 7,5 ms ; la tension dépasse 230 V pendant 5 ms, un quart de la période](img/sig-seuil.svg)

**Sur le graphe.**

- **La zone orange.** Elle marque les 5 ms pendant lesquelles la tension dépasse 230 V.
- **Les deux points.** À 2,5 ms et 7,5 ms, la sinusoïde coupe la droite des 230 V.
- **Interprétation.** La valeur efficace n'est pas une valeur « moyenne » atteinte souvent : la tension ne la dépasse qu'un quart du temps.

## Exercice 6 — Le capteur de vibration d'une broche

**Difficulté : 4/5**

Une broche d'usinage tourne à 6 000 tr/min. Un capteur de vibration vissé sur un palier délivre la tension $u(t) = 1{,}2 \sin(628\,t)$, en volts.

![Surveillance d'une broche à 6 000 tr/min : un capteur de vibration est vissé sur le palier ; un balourd sur le rotor fait vibrer le palier à chaque tour, et l'oscilloscope affiche une sinusoïde](img/sig-montage.svg)

1. Donner la crête et calculer la valeur efficace du signal.
2. Calculer la fréquence et la période du signal.
3. Comparer la fréquence du signal à la fréquence de rotation de la broche. Que peut-on en conclure ?

**Solution**

1. La crête vaut 1,2 V. La valeur efficace vaut $1{,}2 / \sqrt{2} \approx 0{,}85$ V.

2. $f = 628 / (2\pi) \approx 100$ Hz et $T \approx 1 / 100 = 0{,}01$ s, soit ≈ 10 ms.

3. La broche fait $6\,000 / 60 = 100$ tours par seconde : le signal vibre à la fréquence de rotation. La vibration revient une fois par tour, signe d'un **balourd** sur le rotor.

::: demonstration

**Données.** $u(t) = 1{,}2 \sin(628\,t)$ ; vitesse de la broche : $N = 6\,000$ tr/min.

**On cherche.** La valeur efficace, la fréquence et la période du signal, puis sa comparaison avec la fréquence de rotation.

**Raisonnement.** Démonstration directe : on identifie $U_{\max}$ et $\omega$ dans $u(t) = U_{\max} \sin(\omega t)$, puis on applique $U_{\text{eff}} = U_{\max} / \sqrt{2}$ et $f = \omega / (2\pi)$.

**Valeur efficace.**

:::: calcul Valeur efficace du signal
- [3] On lit $U_{\max}$ devant le sinus, puis :

  $$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

- [4] Avec $U_{\max} = 1{,}2$ V : $1{,}2 / 1{,}414 \approx 0{,}849$ V.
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

**Conclusion.** Le signal a une crête de 1,2 V, une valeur efficace de ≈ 0,85 V, une fréquence de ≈ 100 Hz et une période de ≈ 10 ms ; il vibre une fois par tour de broche, ce qui désigne un balourd.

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

print(f"U eff ≈ {rms_voltage:.2f} V")
print(f"f ≈ {frequency:.0f} Hz ; T ≈ {period * MS_PER_S:.0f} ms")
print(f"rotation : {rotation_frequency:.0f} tr/s")
```

![Signal du capteur de vibration : u(t) = 1,2 sin(628 t) ; crête 1,2 V, valeur efficace ≈ 0,85 V ; deux crêtes sont séparées de T ≈ 10 ms, soit f ≈ 100 Hz, la fréquence de rotation de la broche à 6 000 tr/min](img/sig-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est le signal $u(t) = 1{,}2 \sin(628\,t)$ sur trois périodes.
- **Les tirets verts.** La valeur efficace, ≈ 0,85 V, sous la crête de 1,2 V.
- **La flèche violette.** Deux crêtes sont séparées de ≈ 10 ms : une vibration par tour de broche.
- **Interprétation.** Comparer la fréquence d'une vibration à celle de la rotation, c'est la première lecture que fait un technicien de maintenance avec un analyseur de vibrations.

## Exercice 7 — La sévérité vibratoire d'une broche (exercice pivot : équilibrer ou non)

**Difficulté : 5/5**

**Énoncé.** Une broche tourne à 6 000 tr/min. Un balourd fait vibrer son palier : le déplacement du palier s'écrit $x(t) = X \sin(\omega t)$, à la fréquence de rotation. Un accéléromètre mesure une accélération de crête $a_{\max} = 3{,}6$ m/s². Le constructeur de la broche demande d'équilibrer le rotor dès que la **vitesse vibratoire efficace** dépasse 2,8 mm/s.

![Exercice 7 : broche à 6 000 tr/min ; un balourd fait vibrer le palier selon x(t) = X sin(ωt) ; un accéléromètre vissé sur le palier mesure une accélération de crête de 3,6 m/s²](img/sig-broche.svg)

**Rappel.** [Les dérivées du sinus et du cosinus](../../mathematiques/fil-1-linearite/integrales.md) : $(\sin t)' = \cos t$ et $(\cos t)' = -\sin t$ ; la dérivée de $t \mapsto g(\omega t)$ est $t \mapsto \omega \, g'(\omega t)$. La vitesse est la dérivée de la position.

**Rappel.** [Sur le cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), $\sin$ et $\cos$ varient entre −1 et 1 : la crête de $A \cos(\omega t)$ vaut $A$.

1. Calculer la fréquence de vibration et la pulsation $\omega$.
2. Exprimer la vitesse $v(t)$ et l'accélération $a(t)$ du palier. En déduire $V_{\max} = a_{\max} / \omega$ et $X = a_{\max} / \omega^2$.
3. Calculer la vitesse vibratoire efficace. Faut-il équilibrer la broche ?
4. Après équilibrage, l'accéléromètre mesure 1,8 m/s² de crête. Conclure.

**Solution**

1. **Fréquence.** $f = 6\,000 / 60 = 100$ Hz ; $\omega = 2\pi \times 100 \approx 628{,}3$ rad/s.
2. **Dérivées.** $v(t) = X\omega \cos(\omega t)$ et $a(t) = -X\omega^2 \sin(\omega t)$. Donc $a_{\max} = X\omega^2$ et $V_{\max} = X\omega = a_{\max} / \omega \approx 5{,}73$ mm/s ; $X \approx 9{,}1$ µm.
3. **Efficace.** $V_{\text{eff}} = 5{,}73 / \sqrt{2} \approx 4{,}05$ mm/s : plus que 2,8 mm/s, il faut équilibrer.
4. **Après.** $V_{\text{eff}} = 1{,}8 / 628{,}3 / \sqrt{2} \approx 2{,}03$ mm/s : sous 2,8 mm/s, la broche est acceptée.

**Décision : équilibrer le rotor ; la vitesse vibratoire passe de 4,05 mm/s à 2,03 mm/s efficaces, sous le seuil de 2,8 mm/s.**

::: demonstration

**Données.** $N = 6\,000$ tr/min ; $x(t) = X \sin(\omega t)$ ; $a_{\max} = 3{,}6$ m/s², puis 1,8 m/s² ; seuil $V_{\text{eff}} \leq 2{,}8$ mm/s.

**On cherche.** La vitesse vibratoire efficace avant et après équilibrage.

**Raisonnement.** Démonstration directe : on dérive deux fois la position pour relier l'accélération mesurée à la vitesse, puis on passe de la crête à la valeur efficace d'une sinusoïde.

**Étape 1, pulsation.** Le balourd fait un tour par tour de broche : $f = 6\,000 / 60 = 100$ Hz, et $\omega = 2\pi f \approx 628{,}3$ rad/s.

**Étape 2, dérivées.** On dérive $x(t) = X \sin(\omega t)$ :

$$v(t) = X\omega \cos(\omega t) \qquad a(t) = -X\omega^2 \sin(\omega t)$$

Les crêtes valent $V_{\max} = X\omega$ et $a_{\max} = X\omega^2$, donc $V_{\max} = a_{\max} / \omega$ :

$$V_{\max} = \frac{3{,}6}{628{,}3} \approx 5{,}73 \times 10^{-3} \text{ m/s} \qquad X = \frac{3{,}6}{628{,}3^2} \approx 9{,}1 \times 10^{-6} \text{ m}$$

**Étape 3, valeur efficace.** $v(t)$ est sinusoïdale :

$$V_{\text{eff}} = \frac{V_{\max}}{\sqrt{2}} \approx \frac{5{,}73}{\sqrt{2}} \approx 4{,}05 \text{ mm/s}$$

C'est plus que 2,8 mm/s.

**Étape 4, après équilibrage.** L'accélération est divisée par 2, la vitesse aussi : $V_{\text{eff}} \approx 4{,}05 / 2 \approx 2{,}03$ mm/s.

**Conclusion.** Un palier qui ne bouge que de 9 µm vibre trop pour la broche : il faut l'équilibrer, et l'équilibrage ramène la vitesse vibratoire à 2,03 mm/s.

:::

```python run
from math import pi, sqrt

SPEED_RPM = 6000
PEAK_ACCELERATIONS = (3.6, 1.8)     # m/s², avant et après équilibrage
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
    print(f"{label} : X = {fr(displacement, 1)} µm ; V crête = {fr(peak_speed)} mm/s ; "
          f"V efficace = {fr(rms_speed)} mm/s → {verdict}")
```

![Exercice 7 : vitesse vibratoire du palier sur deux périodes (20 ms) ; avant équilibrage, crête ≈ 5,73 mm/s et valeur efficace ≈ 4,05 mm/s ; après, crête ≈ 2,86 mm/s et valeur efficace ≈ 2,03 mm/s ; seuil efficace 2,8 mm/s](img/sig-broche-graphe.svg)

**Sur le graphe.**

- **La courbe rouge.** Avant équilibrage, la vitesse oscille entre −5,73 et 5,73 mm/s.
- **La courbe verte.** Après équilibrage, l'amplitude est divisée par 2.
- **Interprétation.** Les droites pointillées des valeurs efficaces encadrent le seuil de 2,8 mm/s : 4,05 au-dessus, 2,03 en dessous.

# Ce qu'il faut retenir

- Une sinusoïde est un point tournant vu de profil : amplitude, fréquence et déphasage la décrivent.
  - $\boldsymbol{u(t) = U_{\max} \sin(\omega t + \varphi)}$
- La pulsation, la fréquence et la période sont liées ; dans $\sin(\omega t)$, l'angle est en radians.
  - $\boldsymbol{\omega = 2\pi f}$
  - $\boldsymbol{f = \dfrac{1}{T}}$
- La valeur efficace est celle des plaques et des voltmètres ; la crête dimensionne l'isolement.
  - $\boldsymbol{U_{\text{eff}} = \dfrac{U_{\max}}{\sqrt{2}}}$
- Un retard $\Delta t$ se traduit en angle.
  - $\boldsymbol{\varphi = 2\pi \, \dfrac{\Delta t}{T}}$
- Réseau français : 230 V et 400 V efficaces, 50 Hz, soit ≈ 325 V et ≈ 566 V crête.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer de l'efficace à la crête | $U_{\max} = U_{\text{eff}} \sqrt{2}$ | Les formules |
| Écrire l'équation d'un signal | $\omega = 2\pi f$, puis $u(t) = U_{\max} \sin(\omega t)$ | Exemple travaillé |
| Lire un oscillogramme | $f = 1 / T$, $U_{\text{eff}} = U_{\max} / \sqrt{2}$ | Exercice 1 |
| Garder le rapport U / f d'un variateur | $U_2 = U_1 \times f_2 / f_1$ | Exercice 2 |
| Mesurer un déphasage | $\varphi = 360° \times \Delta t / T$ | Exercices 3 et 4 |
| Calculer une puissance active | $P = U_{\text{eff}} \, I_{\text{eff}} \cos \varphi$ | Exercice 4 |
| Trouver quand un signal dépasse un seuil | résoudre $\sin x > k$ sur le cercle | Exercice 5 |
| Lire une équation de signal | $f = \omega / (2\pi)$, $T = 1 / f$ | Exercice 6 |
| Reconnaître un balourd | fréquence de vibration = fréquence de rotation | Exercice 6 |
| Passer de l'accélération à la vitesse | $V_{\max} = a_{\max} / \omega$ | Exercice 7 |

# Ressources et liens

- [Vidéos : le point tournant et la sinusoïde (YouTube)](https://www.youtube.com/results?search_query=point+tournant+sinuso%C3%AFde+cercle+trigonom%C3%A9trique)
- [Vidéos : valeur efficace d'une tension sinusoïdale (YouTube)](https://www.youtube.com/results?search_query=valeur+efficace+tension+sinuso%C3%AFdale)
- [Vidéos : période, fréquence et pulsation (YouTube)](https://www.youtube.com/results?search_query=p%C3%A9riode+fr%C3%A9quence+pulsation+signal+sinuso%C3%AFdal)
- [Vidéos : mesurer un déphasage à l'oscilloscope (YouTube)](https://www.youtube.com/results?search_query=mesurer+d%C3%A9phasage+oscilloscope)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
