---
titre: Signaux sinusoïdaux et courant alternatif
niveau: intermediaire
classe: Terminale
tags: [terminale, alternatif, sinusoïde, période, fréquence, pulsation, valeur efficace, déphasage]
ordre: 4
resume: Le point tournant mis en mouvement dessine la sinusoïde u(t) = U max sin(ωt + φ). La période T, la fréquence f = 1 / T et la pulsation ω = 2πf décrivent le rythme ; la valeur efficace U max / √2 décrit l'énergie ; le déphasage φ = 2π Δt / T mesure le retard du courant sur la tension. Le secteur 230 V, 50 Hz monte à 325 V crête.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [capteurs et mesure](capteurs-mesure.md) (1ère) · outil maths : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), puis [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md) · **Sert à** : [moteurs électriques](electromecanique-moteurs.md) (BUT), puis les [asservissements](asservissements.md) (BUT)

# Ce que la notion représente

## Le point tournant

Le courant du secteur n'est pas constant : il change de sens 100 fois par seconde. Pour décrire une grandeur qui revient sans cesse aux mêmes valeurs, on se sert d'un point qui tourne sur un cercle.

Le point $M$ tourne à vitesse constante sur un cercle de rayon $U_{\max}$. À chaque instant, son angle vaut $\theta = \omega t$. Son ordonnée vaut $U_{\max} \sin \theta$. Si l'on reporte cette ordonnée en fonction de l'angle, on obtient une **sinusoïde**. Un tour complet du point, 360°, donne une **période** de la courbe.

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

La **période** $T$ est la durée d'un motif complet, par exemple entre deux crêtes. La **fréquence** $f$ compte le nombre de motifs par seconde : $f = 1 / T$, en hertz (Hz). Sur le réseau français, la tension fait 50 motifs par seconde : $f = 50$ Hz et $T = 20$ ms.

La vitesse de rotation du point tournant s'appelle la **pulsation** $\omega$, en radians par seconde. Un tour vaut $2\pi$ radians, donc $\omega = 2\pi f$ : pour le secteur, $\omega \approx 314$ rad/s.

![Tension du secteur sur 40 ms : u(t) = 325 sin(314 t) ; la crête vaut U max = 325 V ; deux crêtes successives, à 5 ms et 25 ms, sont séparées d'une période T = 20 ms, donc f = 1 / T = 50 Hz](img/sig-periode.svg)

::: facile
La **période** est la durée d'une vague.
Sur le secteur, une vague dure 20 millisecondes.
La **fréquence** compte les vagues en une seconde.
Sur le secteur, il y a 50 vagues par seconde.
:::

## La valeur efficace

La tension du secteur monte à 325 V, descend à −325 V et passe par 0. Pourtant, la plaque d'une machine indique 230 V. Ce nombre est la **valeur efficace** : la tension continue qui chaufferait une résistance autant que la tension alternative.

L'énergie dissipée dans une résistance dépend du carré de la tension. On fait donc la moyenne de $u^2$, puis on prend sa racine carrée. Pour une sinusoïde, la moyenne de $u^2$ vaut $U_{\max}^2 / 2$ : la valeur efficace vaut $U_{\max} / \sqrt{2}$. Les voltmètres et les plaques affichent la valeur efficace ; l'oscilloscope montre la crête.

::: facile
La tension du secteur monte jusqu'à 325 volts.
Elle chauffe comme une tension fixe de 230 volts.
Ce nombre, 230 volts, est la **valeur efficace**.
Les appareils de mesure affichent cette valeur.
:::

## Le déphasage

Dans un moteur, le courant ne suit pas exactement la tension : ses crêtes arrivent un peu plus tard. Ce retard, mesuré en angle, est le **déphasage** $\varphi$. Une période complète vaut 360°, soit $2\pi$ radians ; un retard $\Delta t$ vaut donc la fraction $\Delta t / T$ de ce tour.

Le déphasage règle la part de la puissance vraiment utile : au BUT, la puissance d'un moteur s'écrit avec le **facteur de puissance** $\cos \varphi$.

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
- **Résultat.** $T = 1 / 50 = 0{,}02$ s, soit 20 ms, et $\omega = 2\pi \times 50 \approx 314$ rad/s.
- **Interprétation.** Dans $\sin(\omega t)$, l'argument est un angle en radians : on écrit $\sin(314\,t)$, jamais $\sin(50\,t)$.

## La valeur efficace

Pour une tension sinusoïdale :

$$U_{\text{eff}} = \frac{U_{\max}}{\sqrt{2}}$$

**Ce que cela représente.**

- **Données.** Le secteur affiche 230 V efficaces.
- **Méthode.** On multiplie la valeur efficace par $\sqrt{2}$ pour retrouver la crête.
- **Résultat.** $U_{\max} = 230 \times \sqrt{2} \approx 325$ V. Le carré $u^2$ monte à $105\,800$ V² et sa moyenne vaut $52\,900$ V², soit $230^2$.
- **Interprétation.** L'isolement des câbles et des condensateurs se dimensionne avec la crête, 325 V, pas avec 230 V.

![Valeur efficace du secteur : à gauche, u(t) monte à 325 V crête alors que la valeur efficace vaut 230 V ; à droite, le carré u² oscille entre 0 et 105 800 V², sa moyenne vaut 52 900 V² = 230², donc U eff = √52 900 = 230 V](img/sig-efficace.svg)

## Le déphasage

Un retard $\Delta t$ sur une période $T$ correspond à l'angle :

$$\varphi = 2\pi \, \frac{\Delta t}{T} \ \text{(rad)} \qquad \varphi = 360° \times \frac{\Delta t}{T}$$

**Ce que cela représente.**

- **Données.** Sur un moteur à 50 Hz, la crête du courant arrive 2 ms après celle de la tension.
- **Méthode.** On divise le retard par la période, puis on multiplie par 360°.
- **Résultat.** $\varphi = 360° \times 2 / 20 = 36°$.
- **Interprétation.** Le courant est en retard sur la tension : c'est le cas de tous les moteurs, à cause de leurs bobinages.

![Déphasage d'un courant sur une tension à 50 Hz : la crête de i arrive Δt = 2 ms après celle de u, sur une période T = 20 ms ; le déphasage vaut φ = 360° × 2 / 20 = 36°, le courant est en retard](img/sig-dephasage.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U_{\max}$ | valeur crête, en V | 325 V sur le secteur : elle dimensionne l'isolement |
| $U_{\text{eff}}$ | valeur efficace, en V | 230 V en monophasé, 400 V entre phases en triphasé |
| $T$ | période, en s | 20 ms sur le réseau |
| $f$ | fréquence, en Hz | 50 Hz ; 25 Hz en sortie d'un variateur |
| $\omega$ | pulsation, en rad/s | 314 rad/s sur le réseau |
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

$$U_{\max} = 230 \times \sqrt{2} \approx 325 \text{ V}$$

**Étape 2, la période.**

$$T = \frac{1}{50} = 0{,}02 \text{ s} = 20 \text{ ms}$$

**Étape 3, la pulsation.**

$$\omega = 2\pi \times 50 \approx 314 \text{ rad/s}$$

**Étape 4, l'équation.** L'origine des temps est prise quand la tension passe par zéro en montant, donc $\varphi = 0$ :

$$u(t) = 325 \sin(314\,t)$$

**Étape 5, la valeur à 5 ms.** $\omega t = 314 \times 0{,}005 \approx 1{,}57$ rad, soit 90° :

$$u = 325 \times \sin(90°) = 325 \text{ V}$$

5 ms est le quart de la période : le point tournant a fait un quart de tour, la tension est à sa crête.

![Tension aux bornes de la perceuse : u(t) = 325 sin(314 t) ; à 5 ms, un quart de période, u = 325 V ; à 10 ms, u = 0 ; à 15 ms, u = −325 V ; la valeur efficace, 230 V, reste sous la crête](img/sig-graphe-ex.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est $u(t) = 325 \sin(314\,t)$ sur un peu plus d'une période.
- **Les points orange.** À 5 ms la tension vaut 325 V, à 10 ms elle repasse par 0, à 15 ms elle vaut −325 V.
- **Les tirets verts.** La valeur efficace, 230 V, est sous la crête.
- **Interprétation.** Chaque quart de période correspond à un quart de tour du point tournant, soit 90°.

# Pièges classiques

> **Piège classique** : croire que 230 V est le maximum. 230 V est la valeur efficace ; la crête vaut $230\sqrt{2} \approx 325$ V. Un condensateur ou un pont de diodes choisi pour 230 V claque.

> **Piège n°2** : confondre $\omega$ et $f$. La fréquence se compte en hertz, la pulsation en radians par seconde, et $\omega = 2\pi f$. Écrire $\sin(50\,t)$ pour le secteur est faux : il faut $\sin(314\,t)$.

> **Piège n°3** : mélanger crête et efficace dans un calcul. Le voltmètre affiche l'efficace, l'oscilloscope montre la crête. 325 V lus à l'oscilloscope font $325 / \sqrt{2} \approx 230$ V efficaces.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La sortie d'un variateur de vitesse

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

- [4] À 50 Hz : $400 \times 1{,}414 \approx 565{,}7$ V ; à 25 Hz : $200 \times 1{,}414 \approx 282{,}8$ V.
- [1] Les crêtes valent environ 566 V et 283 V.

::::

**Conclusion.** À 25 Hz, la période vaut 40 ms, la pulsation 157 rad/s, la tension 200 V efficaces, soit 283 V crête contre 566 V à 50 Hz.

:::

```python run
import math

u_nominale = 400    # tension efficace à 50 Hz, en V
f_nominale = 50     # fréquence du réseau, en Hz
f_reduite = 25      # fréquence délivrée par le variateur, en Hz

rapport = u_nominale / f_nominale
u_reduite = rapport * f_reduite
print(f"T = {1000 / f_reduite:.0f} ms ; ω = {2 * math.pi * f_reduite:.0f} rad/s")
print(f"U/f = {rapport:.0f} V/Hz ; tension à 25 Hz : {u_reduite:.0f} V eff")
print(f"crêtes : {u_nominale * math.sqrt(2):.0f} V à 50 Hz, {u_reduite * math.sqrt(2):.0f} V à 25 Hz")
```

![Sortie d'un variateur de vitesse : à 50 Hz, 400 V efficaces, soit 566 V crête et une période de 20 ms ; à 25 Hz, 200 V efficaces, soit 283 V crête et une période de 40 ms ; le rapport U / f reste égal à 8 V/Hz](img/sig-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** À 50 Hz, deux motifs en 40 ms, crête 566 V.
- **La courbe orange.** À 25 Hz, un seul motif en 40 ms, crête 283 V.
- **Interprétation.** Le variateur change la fréquence pour changer la vitesse du moteur ; la forme sinusoïdale et les relations $T = 1 / f$, $\omega = 2\pi f$ restent les mêmes.

## Exercice 2 — Le déphasage d'un moteur

On branche un moteur sur le secteur, 50 Hz. L'oscilloscope affiche la tension $u$ et le courant $i$. Le courant passe par zéro en montant 2 ms après la tension.

1. Calculer le déphasage en radians, puis en degrés.
2. Calculer le facteur de puissance $\cos \varphi$.

**Solution**

1. $T = 20$ ms, donc $\varphi = 2\pi \times 2 / 20 \approx 0{,}628$ rad, soit $360° \times 2 / 20 = 36°$.

2. $\cos 36° \approx 0{,}81$.

::: demonstration

**Données.** $f = 50$ Hz ; retard du courant : $\Delta t = 2$ ms.

**Période.** $T = 1 / 50 = 0{,}02$ s, soit 20 ms.

:::: calcul Déphasage du courant
- [3] Le retard est la fraction $\Delta t / T$ d'un tour :

  $$\varphi = 2\pi \, \frac{\Delta t}{T}$$

- [4] Avec $\Delta t = 2$ ms et $T = 20$ ms : $\Delta t / T = 0{,}1$.
- [2] En radians : $\varphi = 2\pi \times 0{,}1 \approx 0{,}628$ rad.
- [1] En degrés :

  $$\varphi = 360° \times 0{,}1 = 36°$$

::::

**Facteur de puissance.** $\cos 36° \approx 0{,}809$.

**Conclusion.** Le courant est en retard de 0,628 rad, soit 36°, sur la tension ; le facteur de puissance vaut 0,81.

:::

```python run
import math

frequence = 50      # en Hz
retard = 0.002      # retard du courant, en s

periode = 1 / frequence
phi = 2 * math.pi * retard / periode
print(f"φ = {phi:.3f} rad = {math.degrees(phi):.0f}°")
print(f"cos φ = {math.cos(phi):.2f}")
```

![Oscillogramme d'un moteur sur le secteur à 50 Hz : la crête du courant i suit celle de la tension u de Δt = 2 ms ; φ = 2π × 2 / 20 = 0,628 rad, soit 36°, et cos φ = 0,81](img/sig-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la tension $u$ ; elle passe par zéro en montant à $t = 0$.
- **La courbe orange.** C'est le courant $i$, dessiné à une autre échelle ; il passe par zéro en montant à 2 ms.
- **La flèche violette.** Elle mesure le retard, $\Delta t = 2$ ms.
- **Interprétation.** Un dixième de période de retard donne un dixième de tour, 36°.

## Exercice 3 — Le capteur de vibration d'une broche (exercice pivot : signature vibratoire)

Une broche d'usinage tourne à 6 000 tr/min. Un capteur de vibration vissé sur un palier délivre la tension $u(t) = 1{,}2 \sin(628\,t)$, en volts.

![Surveillance d'une broche à 6 000 tr/min : un capteur de vibration est vissé sur le palier ; un balourd sur le rotor fait vibrer le palier à chaque tour, et l'oscilloscope affiche une sinusoïde](img/sig-montage.svg)

1. Donner la crête et calculer la valeur efficace du signal.
2. Calculer la fréquence et la période du signal.
3. Comparer la fréquence du signal à la fréquence de rotation de la broche. Que peut-on en conclure ?

**Solution**

1. La crête vaut 1,2 V. La valeur efficace vaut $1{,}2 / \sqrt{2} \approx 0{,}85$ V.

2. $f = 628 / (2\pi) \approx 100$ Hz et $T = 1 / 100 = 0{,}01$ s, soit 10 ms.

3. La broche fait $6\,000 / 60 = 100$ tours par seconde : le signal vibre à la fréquence de rotation. La vibration revient une fois par tour, signe d'un **balourd** sur le rotor.

::: demonstration

**Données.** $u(t) = 1{,}2 \sin(628\,t)$ ; vitesse de la broche : 6 000 tr/min.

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

- [4] Avec $\omega = 628$ rad/s : $f = 628 / 6{,}283 \approx 99{,}9$ Hz, arrondi à 100 Hz.
- [1] La période vaut :

  $$T = \frac{1}{100} = 0{,}01 \text{ s} = 10 \text{ ms}$$

::::

**Fréquence de rotation.** $6\,000 / 60 = 100$ tr/s, soit 100 Hz : c'est la fréquence du signal.

**Conclusion.** Le signal a une crête de 1,2 V, une valeur efficace de 0,85 V, une fréquence de 100 Hz et une période de 10 ms ; il vibre une fois par tour de broche, ce qui désigne un balourd.

:::

```python run
import math

u_max = 1.2           # crête du signal, en V
omega = 628           # pulsation lue dans l'équation, en rad/s
vitesse_broche = 6000 # en tr/min

frequence = omega / (2 * math.pi)
print(f"U eff = {u_max / math.sqrt(2):.2f} V")
print(f"f = {frequence:.0f} Hz ; T = {1000 / frequence:.0f} ms")
print(f"rotation : {vitesse_broche / 60:.0f} tr/s")
```

![Signal du capteur de vibration : u(t) = 1,2 sin(628 t) ; crête 1,2 V, valeur efficace 0,85 V ; deux crêtes sont séparées de T = 10 ms, soit f = 100 Hz, la fréquence de rotation de la broche à 6 000 tr/min](img/sig-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est le signal $u(t) = 1{,}2 \sin(628\,t)$ sur trois périodes.
- **Les tirets verts.** La valeur efficace, 0,85 V, sous la crête de 1,2 V.
- **La flèche violette.** Deux crêtes sont séparées de 10 ms : une vibration par tour de broche.
- **Interprétation.** Comparer la fréquence d'une vibration à celle de la rotation, c'est la première lecture que fait un technicien de maintenance avec un analyseur de vibrations.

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
- Réseau français : 230 V et 400 V efficaces, 50 Hz, soit 325 V et 566 V crête.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer de l'efficace à la crête | $U_{\max} = U_{\text{eff}} \sqrt{2}$ | Les formules |
| Écrire l'équation d'un signal | $\omega = 2\pi f$, puis $u(t) = U_{\max} \sin(\omega t)$ | Exemple travaillé |
| Garder le rapport U / f d'un variateur | $U_2 = U_1 \times f_2 / f_1$ | Exercice 1 |
| Mesurer un déphasage | $\varphi = 360° \times \Delta t / T$ | Exercice 2 |
| Lire une équation de signal | $f = \omega / 2\pi$, $T = 1 / f$ | Exercice 3 |
| Reconnaître un balourd | fréquence de vibration = fréquence de rotation | Exercice 3 |

# Ressources et liens

- [Vidéos : le point tournant et la sinusoïde (YouTube)](https://www.youtube.com/results?search_query=point+tournant+sinuso%C3%AFde+cercle+trigonom%C3%A9trique)
- [Vidéos : valeur efficace d'une tension sinusoïdale (YouTube)](https://www.youtube.com/results?search_query=valeur+efficace+tension+sinuso%C3%AFdale)
- [Vidéos : période, fréquence et pulsation (YouTube)](https://www.youtube.com/results?search_query=p%C3%A9riode+fr%C3%A9quence+pulsation+signal+sinuso%C3%AFdal)
- [Vidéos : mesurer un déphasage à l'oscilloscope (YouTube)](https://www.youtube.com/results?search_query=mesurer+d%C3%A9phasage+oscilloscope)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
