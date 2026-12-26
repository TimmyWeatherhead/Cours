---
id: Timmy-IND-SER-FOUR-001
titre: Du signal au spectre, écouter une machine avec Fourier
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, signal, spectre, fourier, échantillonnage, repliement, filtre]
metiers: [Maintenance, Automatisme]
ordre: 1
resume: Un palier vibre. À l'œil, la courbe est un gribouillis. Pourtant, elle cache deux notes très nettes, celle du moteur et celle d'un roulement qui s'abîme. Ce cours apprend à mesurer assez vite pour ne pas se faire piéger, à choisir la durée d'enregistrement, à lire un spectre, et à comprendre pourquoi tout signal périodique est une somme de sinusoïdes.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [signaux sinusoïdaux](../../physique/fil-5-electricite-signaux/signaux-sinusoidaux.md), [capteurs et mesure](../../physique/fil-5-electricite-signaux/capteurs-mesure.md) (fil 5), [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) (mathématiques) · **Sert à** : [fonction de transfert et Laplace](fonction-transfert-laplace.md), [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, ressource R6.02 « Mathématiques Appliquées et Outils Scientifiques » : « Transformées de Fourier et de Laplace »

**À la fin de ce cours, vous saurez :**

- relier période, fréquence et vitesse d'échantillonnage (exercice 1) ;
- prévoir une fausse fréquence due au repliement (exercice 2) ;
- choisir la vitesse et la durée d'une mesure (exercices 3 et 6) ;
- filtrer un signal (exercices 4 et 5) ;
- décomposer un signal carré en sinusoïdes (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Reconnaître les notes d'un accord

Un pianiste joue trois touches ensemble. L'oreille entend un seul son, et un musicien nomme pourtant les trois notes.

Le micro, lui, enregistre une seule courbe compliquée. La **transformée de Fourier** fait le travail du musicien : elle retrouve les notes, et la force de chacune.

- La courbe selon le temps s'appelle le **signal**.
- Le dessin de la force selon la fréquence s'appelle le **spectre**.

::: facile
Un son mélange plusieurs notes.
Le spectre donne la liste des notes.
Il donne aussi la force de chacune.
:::

## La même vibration, vue de deux façons

![En haut, le signal d'un palier selon le temps ; en bas, son spectre avec deux pics à 50 et 152,5 Hz](img/four-signal-spectre.svg)

**Sur le schéma.**

- **En haut.** La vibration mesurée. On ne peut presque rien en dire.
- **En bas.** Deux pics. Le premier est à 50 Hz, la rotation du moteur. Le second est à 152,5 Hz, la fréquence d'un roulement abîmé.
- **Interprétation.** Chaque pièce qui tourne a sa note. Un pic nouveau désigne la pièce à surveiller.

::: facile
La courbe du temps est difficile à lire.
Le spectre montre 2 pics.
Chaque pic correspond à une pièce.
:::

## La roue qui tourne à l'envers

Dans un film, la roue d'une diligence semble parfois tourner à l'envers. La caméra prend 24 images par seconde. Entre deux images, la roue a presque fait un tour : l'œil croit qu'elle a reculé un peu.

Un appareil de mesure fait la même erreur. Il prend des **échantillons**, à intervalles réguliers. S'il est trop lent, une vibration rapide se déguise en vibration lente. C'est le **repliement**, et rien ne permet de le corriger après coup.

::: facile
La caméra prend trop peu d'images.
La roue semble reculer.
Un capteur trop lent se trompe pareil.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Fréquence d'échantillonnage $f_e$ | nombre de mesures par seconde | 2 560 Hz |
| Spectre | force de chaque fréquence | un pic à 50 Hz |
| Harmonique | multiple d'une fréquence de base | 100 Hz, 150 Hz |
| Résolution $\Delta f$ | écart entre deux lignes du spectre | 2,5 Hz |
| Filtre passe-bas | il garde les fréquences lentes | un condensateur et une résistance |
| Transformée de Fourier rapide (FFT) | le calcul rapide du spectre | un bloc de 1 024 mesures |

::: facile
Échantillon : une mesure.
Spectre : la liste des fréquences.
Filtre : il laisse passer certaines fréquences.
:::

# Les règles et les outils

## Mesurer assez vite

La règle de Shannon : pour voir une fréquence $f$, il faut plus de deux mesures par période, donc $f_e > 2f$. En pratique, on prend 2,5 à 5 fois la plus haute fréquence utile.

Que voit-on si l'on ne respecte pas la règle ? Une fréquence $f$ donne les mêmes mesures qu'une autre, plus basse :

$$f' = |f - k\,f_e|$$

Le nombre entier $k$ est celui qui amène $f'$ entre 0 et $f_e/2$.

::: demonstration Deux vibrations, les mêmes mesures

**Données.** Un signal $x(t) = \cos(2\pi f t)$, mesuré aux instants $t_n = n/f_e$, avec $n$ entier. Soit $k$ un entier quelconque.

**On cherche.** Les autres fréquences qui donnent exactement les mêmes mesures.

**Raisonnement.** Démonstration directe : on calcule la mesure numéro $n$ pour la fréquence $f - k\,f_e$.

:::: calcul Retrouver un nombre entier de tours
- [3] La mesure vaut $\cos\!\left(2\pi (f - k f_e)\dfrac{n}{f_e}\right) = \cos\!\left(2\pi f \dfrac{n}{f_e} - 2\pi k n\right)$.
- [4] Le produit $k\,n$ est un entier. Retirer $2\pi k n$, c'est retirer un nombre entier de tours : le cosinus ne change pas.
- [4] Le cosinus est pair : une fréquence négative donne les mêmes mesures que sa valeur absolue.
- [1] La fréquence $f$ se confond donc avec :

  $$f' = |f - k\,f_e|$$

::::

**Conclusion.** Les mesures sont identiques, en tout point. Aucun calcul fait après coup ne peut dire laquelle des deux fréquences, en hertz, était la vraie.

**Source.** [Institut de technologie du Massachusetts (MIT), signaux et systèmes, notes de cours](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)

:::

Le remède se place **avant** la mesure : un filtre passe-bas électrique retire les fréquences trop hautes.

## Mesurer assez longtemps

Un bloc de $N$ mesures dure $T = N/f_e$. Les lignes du spectre sont espacées de $\Delta f = f_e/N$. On en tire une relation très utile :

- $T\,\Delta f = 1$ : pour séparer deux pics distants de 1 Hz, il faut enregistrer au moins 1 s ;
- la vitesse $f_e$ fixe la plus **haute** fréquence visible ;
- la durée $T$ fixe la **finesse** du spectre.

Si une vibration ne fait pas un nombre entier de tours dans le bloc, son pic s'étale. On adoucit alors les deux bouts du bloc, avec une **fenêtre** de Hann par exemple.

## Filtrer

- **Avant la mesure**, une résistance $R$ et un condensateur $C$ forment un passe-bas. Sa fréquence de coupure est $f_c = \dfrac{1}{2\pi R C}$. Son gain vaut $\dfrac{1}{\sqrt{1 + (f/f_c)^2}}$.
- **Après la mesure**, une moyenne glissante lisse le bruit. Elle retarde aussi le signal : la moyenne de $m$ points arrive avec $(m - 1)/2$ mesures de retard.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Signaux sinusoïdaux<br/>(Terminale)"] --> C["Du signal au spectre<br/>(BAC+3)"]
    B["Calcul intégral<br/>(Terminale)"] --> C
    C --> D["Fonction de transfert<br/>et Laplace (BAC+3)"]
    C --> E["Maintenance<br/>prévisionnelle (BAC+4)"]
```

# Exemple travaillé

**Un palier fait du bruit.** Le moteur tourne à 3 000 tr/min. D'après le catalogue, un défaut sur la bague extérieure du roulement frappe 3,05 fois par tour.

**Étape 1, les fréquences attendues.** La rotation : $3\,000/60 = 50$ Hz. Le roulement : $3{,}05 \times 50 = 152{,}5$ Hz.

**Étape 2, les réglages.** On veut voir jusqu'à 1 000 Hz. On prend $f_e = 2\,560$ Hz et un filtre avant la mesure. Avec $N = 1\,024$ points, le bloc dure 0,4 s et $\Delta f = 2{,}5$ Hz. Les deux fréquences tombent sur une ligne du spectre.

**Étape 3, le calcul.** On compare le signal avec une sinusoïde de chaque fréquence. Quand elles se ressemblent, la somme des produits est grande.

**Étape 4, lire.** Deux pics sortent nettement : 50 Hz, d'amplitude 1, et 152,5 Hz, d'amplitude 0,4. Le reste est du bruit.

**Étape 5, décider.** Le pic du moteur était déjà là le mois dernier. Celui du roulement est nouveau : on commande la pièce, et on planifie l'arrêt.

```python run
import math
import random

random.seed(7)
RATE, COUNT = 2560, 1024


def vibration(t):
    motor = math.sin(2 * math.pi * 50 * t)
    bearing = 0.4 * math.sin(2 * math.pi * 152.5 * t)
    return motor + bearing + random.gauss(0, 0.5)


def amplitude(samples, frequency):
    """Compare the samples with one cosine and one sine."""
    cos_sum = sin_sum = 0
    for n, x in enumerate(samples):
        angle = 2 * math.pi * frequency * n / RATE
        cos_sum += x * math.cos(angle)
        sin_sum += x * math.sin(angle)
    return 2 / len(samples) * math.hypot(cos_sum, sin_sum)


samples = [vibration(n / RATE) for n in range(COUNT)]
step = RATE / COUNT
lines = [(amplitude(samples, k * step), k * step)
         for k in range(1, 121)]
print(f"écart entre deux lignes : {step} Hz".replace(".", ","))
for height, frequency in sorted(lines, reverse=True)[:4]:
    print(f"{frequency:6.1f} Hz : {height:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : oublier le filtre avant la mesure. **Copie fautive :** « Je filtrerai le fichier plus tard. » **Diagnostic :** les fausses fréquences sont déjà mélangées aux vraies. **Correction :** un passe-bas électrique, réglé sous $f_e/2$.

> **Piège n°2** : mesurer plus vite pour séparer deux pics. **Copie fautive :** « 48 et 50 Hz se confondent, je double $f_e$. » **Diagnostic :** à nombre de points égal, on enregistre deux fois moins longtemps : c'est pire. **Correction :** allonger la durée.

> **Piège n°3** : prendre un pic à 50 Hz pour un défaut. **Copie fautive :** « Il y a un gros pic à 50 Hz, le moteur est mort. » **Diagnostic :** le secteur électrique est à 50 Hz, et pollue les câbles. **Correction :** mesurer machine arrêtée, puis comparer.

> **Piège n°4** : lire un spectre sans référence. **Copie fautive :** « 0,4, c'est trop. » **Diagnostic :** trop par rapport à quoi ? **Correction :** enregistrer la machine quand elle est neuve.

> **Piège n°5** : lisser jusqu'à cacher le problème. **Copie fautive :** « Avec une moyenne sur 50 points, la courbe est enfin propre. » **Diagnostic :** le défaut a été effacé avec le bruit. **Correction :** calculer d'abord quelles fréquences la moyenne supprime.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Combien de mesures ?

**Difficulté : 1/5**

**Énoncé.** Une vibration a une période de 4 ms.

1. Quelle est sa fréquence ?
2. Quelle est la limite de Shannon ? Que choisir en pratique ?
3. Combien de mesures aura-t-on alors par période ?

**Solution**

1. **250 Hz.** $1/0{,}004$.
2. **Plus de 500 Hz ; en pratique, au moins 1 000 Hz.**
3. **Quatre.** $1\,000/250$. C'est peu pour dessiner la courbe, et assez pour trouver la fréquence.

## Exercice 2 — La vibration fantôme

**Difficulté : 2/5**

**Énoncé.** Un appareil mesure à 1 000 Hz, sans filtre.

1. Une vibration réelle est à 700 Hz. Où apparaît-elle dans le spectre ?
2. Même question pour 930 Hz, puis 2 100 Hz.
3. Un technicien voit un pic à 300 Hz. Comment savoir s'il est vrai ?

**Solution**

1. **À 300 Hz.** $|700 - 1\,000|$.
2. **À 70 Hz, puis à 100 Hz.** $|930 - 1\,000|$ et $|2\,100 - 2 \times 1\,000|$.
3. **Il change $f_e$ et recommence.** Un vrai pic ne bouge pas. À 1 200 Hz, le faux passerait à 500 Hz.

![Une sinusoïde à 9 Hz mesurée 10 fois par seconde donne les mêmes points qu'une sinusoïde à 1 Hz](img/four-ex-repliement.svg)

**Sur le graphe.**

- **Courbe orange.** La vraie vibration, à 9 Hz.
- **Points noirs.** Dix mesures par seconde.
- **Courbe bleue.** Ce que l'appareil croit voir : 1 Hz.
- **Interprétation.** Les deux courbes passent par tous les points. Les mesures ne permettent pas de choisir.

## Exercice 3 — Séparer deux moteurs

**Difficulté : 3/5**

**Énoncé.** Deux ventilateurs tournent à 2 880 et 3 000 tr/min. On veut voir jusqu'à 1 000 Hz.

1. Quel est l'écart entre leurs fréquences ?
2. On veut quatre lignes de spectre dans cet écart. Quelle durée faut-il enregistrer ?
3. Avec $f_e = 2\,560$ Hz, combien de mesures cela fait-il ?

**Solution**

1. **2 Hz.** 48 et 50 Hz.
2. **2 s.** $\Delta f = 0{,}5$ Hz, donc $T = 1/0{,}5$.
3. **5 120.** Certains logiciels demandent une puissance de 2 : on prend 8 192 points, soit 3,2 s.

## Exercice 4 — Un filtre à deux composants

**Difficulté : 3/5**

**Énoncé.** On veut couper à 100 Hz, avec une résistance de 1 kΩ.

1. Calculez le condensateur.
2. Quel est le gain à 100 Hz ? À 1 000 Hz ?
3. Ce filtre suffit-il avant une mesure à 1 000 Hz ?

**Solution**

1. **1,59 µF.** $C = 1/(2\pi \times 1\,000 \times 100) \approx 1{,}59 \times 10^{-6}$ F.
2. **0,71, puis 0,10.** $1/\sqrt{2}$ et $1/\sqrt{101}$.
3. **Pas toujours.** À 900 Hz, il reste encore 11 % du signal, qui se replie à 100 Hz. On augmente $f_e$, ou l'on prend un filtre plus raide.

## Exercice 5 — Effacer le secteur

**Difficulté : 4/5**

**Énoncé.** Un signal lent est pollué par le 50 Hz du secteur. On mesure à 1 000 Hz, puis on fait une moyenne glissante de $m$ points.

1. Quelle est la durée d'une période du secteur ? Combien de mesures ?
2. Pourquoi la moyenne sur ces points efface-t-elle le 50 Hz ?
3. Quel retard ajoute-t-elle ? Est-ce gênant ?

**Solution**

1. **20 ms, soit 20 mesures.**
2. **Sur une période entière, une sinusoïde passe autant de temps au-dessus qu'au-dessous de zéro.** Sa moyenne est nulle. Les 100 et 150 Hz disparaissent aussi.
3. **9,5 ms.** $(20 - 1)/2 = 9{,}5$ mesures. Pour surveiller un four, cela ne se voit pas. Pour arrêter un axe rapide, c'est trop.

## Exercice 6 — Un signal trop petit

**Difficulté : 4/5**

**Énoncé.** Un convertisseur code de −10 à +10 V sur 12 bits. Le capteur donne 100 mV par $g$, où $g$ est l'accélération de la pesanteur. On cherche une vibration de 0,02 $g$.

1. Quelle est la plus petite variation lisible ?
2. La vibration est-elle visible ?
3. On amplifie 50 fois. Quelle accélération maximale peut-on encore mesurer ?

**Solution**

1. **4,9 mV.** $20/4\,096 \approx 0{,}00488$ V, soit 0,049 $g$.
2. **Non.** Elle ne donne que 2 mV, moins d'un échelon.
3. **2 $g$.** Le signal devient 100 mV, soit une vingtaine d'échelons. Mais $10/(0{,}1 \times 50) = 2$ $g$ : au-delà, le signal est coupé. On règle le gain selon la machine.

## Exercice 7 — Un carré fait de ronds (exercice pivot : calcul intégral)

**Difficulté : 5/5**

**Énoncé.** Un signal vaut +1 pendant la première moitié de sa période $T$, puis −1. On cherche la force de chaque sinusoïde qui le compose.

**Rappel.** Le cours [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donne la primitive d'un sinus : celle de $\sin(at)$ est $-\cos(at)/a$. Une intégrale se coupe en deux morceaux.

On admet que la force de la sinusoïde de fréquence $n/T$ vaut $b_n = \dfrac{2}{T}\displaystyle\int_0^T x(t)\,\sin\!\left(\dfrac{2\pi n t}{T}\right)\mathrm{d}t$.

1. Démontrez la valeur de $b_n$.
2. Donnez $b_1$, $b_2$, $b_3$ et $b_5$.
3. Un moteur est alimenté par ce signal carré, à 50 Hz. Quelles fréquences reçoit-il ?
4. Combien vaut la somme des trois premiers termes non nuls, au milieu du plateau ?

**Solution**

1. **On coupe l'intégrale à la moitié de la période.**

::: demonstration

**Données.** $x(t) = 1$ de 0 à $T/2$, et $x(t) = -1$ de $T/2$ à $T$. On pose $a = 2\pi n/T$, avec $n$ entier positif.

**On cherche.** Le nombre $b_n$.

**Raisonnement.** Démonstration directe : on intègre sur chaque moitié, puis on additionne.

:::: calcul Intégrer un sinus sur deux morceaux
- [3] Sur la première moitié : $\displaystyle\int_0^{T/2} \sin(at)\,\mathrm{d}t = \dfrac{1 - \cos(\pi n)}{a}$, car $a\,T/2 = \pi n$.
- [3] Sur la seconde : $-\displaystyle\int_{T/2}^{T} \sin(at)\,\mathrm{d}t = \dfrac{\cos(2\pi n) - \cos(\pi n)}{a} = \dfrac{1 - \cos(\pi n)}{a}$.
- [4] La somme vaut $2\,(1 - \cos \pi n)/a$. On multiplie par $2/T$, avec $a\,T = 2\pi n$.
- [1] On obtient :

  $$b_n = \frac{2\,(1 - \cos \pi n)}{\pi n}$$

::::

**Conclusion.** Si $n$ est pair, $\cos \pi n = 1$ et $b_n = 0$. Si $n$ est impair, $b_n = 4/(\pi n)$. L'unité est celle du signal.

:::

2. **1,27, puis 0, puis 0,42 et 0,25.** $4/\pi$, $4/(3\pi)$ et $4/(5\pi)$.

3. **50, 150, 250, 350 Hz…** Toutes les harmoniques impaires, de plus en plus faibles. Elles chauffent le moteur sans l'aider à tourner. Le cours sur l'[électronique de puissance](electronique-puissance.md) apprend à les réduire.

4. **1,10.** Au milieu, les sinus valent 1, −1 et 1. On calcule donc $1{,}273 - 0{,}424 + 0{,}255 \approx 1{,}10$. Avec davantage de termes, on s'approche de 1.

![Somme de 1, 3 puis 15 sinusoïdes qui s'approche d'un signal carré](img/four-ex-carre.svg)

**Sur le graphe.**

- **Courbe grise.** Une seule sinusoïde.
- **Courbe orange.** Trois sinusoïdes : les bords se redressent.
- **Courbe bleue.** Quinze sinusoïdes. Une petite bosse reste près du saut.
- **Interprétation.** Un bord net demande beaucoup de fréquences élevées. Voilà pourquoi un choc s'entend sur tout le spectre.

```python run
import math


def strength(n, steps=20000):
    """Integrate the square wave times a sine, period 1."""
    total = 0
    for i in range(steps):
        t = (i + 0.5) / steps
        square = 1 if t < 0.5 else -1
        total += square * math.sin(2 * math.pi * n * t)
    return 2 * total / steps


for n in range(1, 6):
    formula = 2 * (1 - math.cos(math.pi * n)) / (math.pi * n)
    print(f"n = {n} : intégrale {abs(strength(n)):.3f} ;"
          f" formule {formula:.3f}".replace(".", ","))


def partial(terms, t):
    return sum(4 / (math.pi * n) * math.sin(2 * math.pi * n * t)
               for n in range(1, 2 * terms, 2))


for terms in (1, 3, 15, 200):
    print(f"{terms} sinusoïdes : {partial(terms, 0.25):.3f}"
          " au milieu du plateau".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un signal carré de période $T$.
- **Méthode.** On calcule $b_n = \dfrac{2}{T}\displaystyle\int_0^T x(t) \sin(at)\,\mathrm{d}t$.
- **Résultat.** $b_n = 4/(\pi n)$ pour $n$ impair, et $b_n = 0$ pour $n$ pair.
- **Interprétation.** On passe du dessin aux notes, et des notes au dessin. Rien ne se perd en route.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que montre un spectre ?
2. À quelle vitesse mesurer pour voir 400 Hz ?
3. Comment séparer deux pics très proches ?
4. Où place-t-on le filtre contre le repliement ?
5. Le spectre révèle un roulement abîmé. Quel cours aide à prévoir la date de la panne ?

**Solution**

1. **La force de chaque fréquence.** À revoir : [Reconnaître les notes d'un accord](#reconnaitre-les-notes-d-un-accord).
2. **Plus de 800 Hz ; en pratique 1 000 à 2 000 Hz.** À revoir : [Mesurer assez vite](#mesurer-assez-vite).
3. **En enregistrant plus longtemps.** À revoir : [Mesurer assez longtemps](#mesurer-assez-longtemps).
4. **Avant la mesure, sur le signal électrique.** À revoir : [Mesurer assez vite](#mesurer-assez-vite).
5. **La maintenance prévisionnelle.** À revoir : [maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md).

## L'essentiel

- Un signal périodique est une somme de sinusoïdes.
- La vitesse de mesure fixe la plus haute fréquence visible.
- La durée fixe la finesse du spectre.
- Le repliement se combat avant la mesure.
- Un spectre se compare à celui de la machine saine.
- Trois formules :
  - $\boldsymbol{f' = |f - k\,f_e|}$ pour la fréquence fantôme
  - $\boldsymbol{T\,\Delta f = 1}$ pour la durée
  - $\boldsymbol{b_n = 4/(\pi n)}$ pour le carré, $n$ impair
- Image mentale : le musicien qui nomme les notes d'un accord.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Voir une fréquence $f$ | mesurer à 2,5 fois $f$, ou plus | Mesurer assez vite |
| Séparer deux fréquences | allonger la durée | Exercice 3 |
| Démasquer un faux pic | changer $f_e$ et comparer | Exercice 2 |
| Couper les fréquences hautes | $f_c = 1/(2\pi R C)$ | Exercice 4 |
| Effacer le 50 Hz du secteur | moyenne sur 20 ms | Exercice 5 |
| Voir une petite vibration | amplifier avant de convertir | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), signaux et systèmes, notes de cours](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/) : séries de Fourier, échantillonnage, filtres.
- [S. Smith, *The Scientist and Engineer's Guide to Digital Signal Processing*](https://www.dspguide.com/) : un livre complet en ligne, très concret, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : transformée de Fourier et échantillonnage (YouTube)](https://www.youtube.com/results?search_query=transformee+de+fourier+echantillonnage+shannon+repliement+cours+francais)
- [Transmissions, engrenages et vibrations](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) : les fréquences des pièces tournantes.
