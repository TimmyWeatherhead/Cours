---
id: Timmy-IND-SER-LAPL-002
titre: Fonction de transfert et Laplace, prévoir la réaction d'une machine
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, laplace, fonction de transfert, pôle, stabilité, boucle fermée, retard]
metiers: [Automatisme, Réglage machine]
ordre: 2
resume: On augmente le réglage d'un four, et la température monte plus vite. On augmente encore, et elle se met à osciller. Où est la limite ? Ce cours remplace les équations différentielles par des fractions que l'on multiplie, puis lit dans leur dénominateur si une machine se calme, oscille ou s'emballe, avant même de l'allumer.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [du signal au spectre](signal-spectre-fourier.md), [asservissements](../../physique/fil-5-electricite-signaux/asservissements.md) (physique), [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (mathématiques) · **Sert à** : [électronique de puissance](electronique-puissance.md), [géométrie d'un robot](geometrie-robot.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, ressource R6.02 « Mathématiques Appliquées et Outils Scientifiques » : « Transformées de Fourier et de Laplace »

**À la fin de ce cours, vous saurez :**

- passer d'une équation différentielle à une fraction (exercices 1 et 2) ;
- lire la stabilité dans les pôles (exercice 3) ;
- trouver la valeur finale sans résoudre (exercice 4) ;
- combiner des blocs, et tenir compte d'un retard (exercices 5 et 6) ;
- régler un axe sans le faire trembler (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Changer de langue pour calculer

Multiplier 48 par 25 avec des chiffres romains, XLVIII par XXV, est un cauchemar. On traduit en chiffres arabes, on calcule, puis on traduit la réponse.

La **transformée de Laplace** est une traduction du même genre. Une machine obéit à une équation différentielle, pénible à résoudre. On la traduit : elle devient une fraction. On calcule avec des fractions. Puis on revient au temps, avec un tableau.

::: facile
On traduit le problème.
On calcule dans la langue facile.
Puis on traduit la réponse.
:::

## La carte d'identité d'une machine

La **fonction de transfert** $H(p)$ relie l'entrée et la sortie. Elle dépend de la machine, et jamais de ce qu'on lui demande.

Prenons un four. L'entrée est la puissance, la sortie est l'échauffement. Sa fraction contient deux nombres seulement : le **gain**, soit combien il chauffe à la fin, et la **constante de temps**, soit à quelle vitesse il y arrive.

::: facile
Le gain dit jusqu'où va la sortie.
La constante de temps dit à quelle vitesse.
Ces 2 nombres décrivent le four.
:::

## Le pôle, un caractère

Les **pôles** sont les valeurs de $p$ qui annulent le dénominateur. Ils disent comment la machine revient au calme quand on la bouscule.

![Trois pôles sur une carte et les trois réactions : calme, oscillation amortie, emballement](img/lapl-poles.svg)

**Sur le schéma.**

- **Pôle à gauche, sur l'axe.** La machine revient au calme sans osciller.
- **Deux pôles à gauche, hors de l'axe.** Elle oscille, de moins en moins.
- **Pôle à droite.** Elle s'emballe.
- **Interprétation.** La gauche est sûre, la droite est interdite. Plus un pôle est loin à gauche, plus la réaction s'éteint vite.

::: facile
Pôle à gauche : la machine se calme.
Pôle à droite : elle s'emballe.
Pôle hors de l'axe : elle oscille.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Variable $p$ | la variable de la langue de Laplace, en $\text{s}^{-1}$ (notée $s$ en anglais) | $1/(p + 2)$ |
| Échelon | une entrée qui passe d'un coup de 0 à une valeur | on allume le four |
| Gain statique | sortie finale divisée par l'entrée | 0,15 °C par watt |
| Boucle fermée | la machine mesure sa sortie et se corrige | le thermostat |
| Dépassement | la sortie va trop loin avant de revenir | l'axe passe la cible |
| Retard pur | rien ne se passe pendant un moment | la douche qui met 6 s à chauffer |

::: facile
Échelon : on allume d'un coup.
Boucle fermée : la machine se corrige seule.
Retard : on attend sans rien voir.
:::

# Les règles et les outils

## La traduction

Pour une fonction $f(t)$, nulle avant $t = 0$, on définit $F(p) = \displaystyle\int_0^{+\infty} e^{-pt} f(t)\,\mathrm{d}t$. On utilise surtout ce tableau.

| Temps | Laplace |
|---|---|
| échelon de hauteur 1 | $\dfrac{1}{p}$ |
| $e^{-at}$ | $\dfrac{1}{p + a}$ |
| $t$ | $\dfrac{1}{p^2}$ |
| $\sin \omega t$ | $\dfrac{\omega}{p^2 + \omega^2}$ |
| $f$ retardée de $T$ | $e^{-pT} F(p)$ |

La règle qui rend tout cela utile transforme la dérivée en multiplication :

$$\mathcal{L}\{f'\}(p) = p\,F(p) - f(0)$$

::: demonstration La dérivée devient une multiplication par p

**Données.** Une fonction $f$ dérivable, dont la dérivée est continue. Pour $p$ assez grand, $e^{-pt} f(t)$ tend vers 0 quand $t$ devient grand.

**On cherche.** La transformée de $f'$.

**Raisonnement.** Démonstration directe : on intègre par parties, pour déplacer la dérivée de $f$ vers l'exponentielle.

:::: calcul Intégrer par parties
- [3] On part de la définition : $\displaystyle\int_0^{+\infty} e^{-pt} f'(t)\,\mathrm{d}t$.
- [3] L'intégration par parties donne $\Big[e^{-pt} f(t)\Big]_0^{+\infty} + p\displaystyle\int_0^{+\infty} e^{-pt} f(t)\,\mathrm{d}t$.
- [4] Le crochet vaut $0 - f(0)$. L'intégrale restante est $F(p)$.
- [1] On obtient :

  $$\mathcal{L}\{f'\}(p) = p\,F(p) - f(0)$$

::::

**Conclusion.** Si l'on part de zéro, dériver revient à multiplier par $p$. L'unité de $p$ est la $\text{s}^{-1}$, comme celle d'une dérivée.

**Source.** [Institut de technologie du Massachusetts (MIT), équations différentielles](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/)

:::

## Du four à la fraction

Un four suit l'équation $\tau\,\theta' + \theta = K\,P$, où $\theta$ est l'échauffement et $P$ la puissance. On traduit, avec un four froid au départ : $(1 + \tau p)\,\Theta(p) = K\,P(p)$. D'où $H(p) = \dfrac{K}{1 + \tau p}$, avec un seul pôle : $-1/\tau$.

**La valeur finale.** Si la sortie se stabilise, sa valeur finale est la limite de $p\,F(p)$ quand $p$ tend vers 0. Il faut vérifier les pôles d'abord.

## Assembler des blocs

- Deux blocs **à la suite** : on multiplie, $H = H_1\,H_2$.
- Une **boucle fermée**, avec un correcteur $C$ : on compare la sortie à la consigne, puis on corrige.

$$F(p) = \frac{C(p)\,H(p)}{1 + C(p)\,H(p)}$$

::: demonstration La boucle fermée

**Données.** La consigne $R$, la sortie $Y$, l'écart $R - Y$. Le correcteur multiplie l'écart par $C$, la machine multiplie le résultat par $H$.

**On cherche.** Le rapport $F = Y/R$.

**Raisonnement.** Démonstration directe : on écrit la sortie en faisant le tour de la boucle.

:::: calcul Rassembler la sortie d'un seul côté
- [3] Le tour de la boucle donne $Y = C H\,(R - Y)$.
- [4] On développe, puis on rassemble $Y$ : $Y\,(1 + C H) = C H\,R$.
- [1] On divise par $(1 + C H)\,R$ :

  $$\frac{Y}{R} = \frac{C H}{1 + C H}$$

::::

**Conclusion.** Le dénominateur a changé : les pôles ont **bougé**. Le rapport est sans unité quand consigne et sortie ont la même. Une boucle peut donc calmer une machine, ou l'affoler.

**Source.** [Institut de technologie du Massachusetts (MIT), signaux et systèmes, notes de cours](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Équations différentielles<br/>(BAC+2)"] --> C["Fonction de transfert<br/>et Laplace (BAC+3)"]
    B["Asservissements<br/>(BAC+2)"] --> C
    D["Signal et spectre<br/>(BAC+3)"] --> C
    C --> E["Électronique de puissance<br/>robot (BAC+3)"]
```

# Exemple travaillé

**Un four de séchage.** Son gain est $K = 0{,}15$ °C par watt, sa constante de temps $\tau = 1\,800$ s. L'air est à 20 °C. On veut 80 °C, donc un échauffement de 60 °C.

**Étape 1, sans correction.** Il faut $60/0{,}15 = 400$ W. On allume. Pour atteindre 70 °C, soit 50 °C d'échauffement, il faut $1\,800 \times \ln 6 \approx 3\,225$ s, presque 54 min.

**Étape 2, une correction proportionnelle.** On chauffe d'autant plus que l'écart est grand : 20 W par degré d'écart. Alors $C H = \dfrac{3}{1 + 1\,800\,p}$, et $F = \dfrac{0{,}75}{1 + 450\,p}$.

**Étape 3, lire la fraction.** La constante de temps passe de 1 800 à 450 s : quatre fois plus rapide. Mais le gain vaut 0,75 : le four s'arrête à 45 °C d'échauffement, soit **65 °C**.

**Étape 4, ajouter un terme intégral.** On prend $C(p) = 20\left(1 + \dfrac{1}{1\,800\,p}\right)$. Le terme $1 + 1\,800\,p$ se simplifie, et $C H = \dfrac{3}{1\,800\,p}$. On trouve $F = \dfrac{1}{1 + 600\,p}$.

**Étape 5, comparer.** Le gain vaut 1 : on arrive à **80 °C**. La constante de temps est de 600 s. On a rendu un peu de vitesse, et supprimé l'écart.

**Étape 6, vérifier la machine.** Au départ, l'écart est de 60 °C : le correcteur demande $20 \times 60 = 1\,200$ W. Le four doit pouvoir les fournir. Sinon, il chauffe à fond, et le calcul ne décrit plus le début.

![Montée du four : sans correction, avec correction proportionnelle qui plafonne à 65 °C, avec terme intégral qui atteint 80 °C](img/lapl-four.svg)

**Sur le graphe.**

- **Courbe grise.** Sans correction : juste, mais lent.
- **Courbe orange.** Proportionnelle seule : rapide, mais elle reste à 65 °C.
- **Courbe bleue.** Avec le terme intégral : elle rejoint la consigne.
- **Interprétation.** Aucun réglage n'est gratuit. On choisit ce que l'on veut payer.

```python run
GAIN, TAU, TARGET = 0.15, 1800, 60


def simulate(kp, ki, seconds, dt=1.0):
    """Heating above ambient, one step per second."""
    heat = memory = 0.0
    for _ in range(int(seconds / dt)):
        gap = TARGET - heat
        memory += gap * dt
        power = kp * gap + ki * memory
        heat += dt * (GAIN * power - heat) / TAU
    return heat


def fixed_power(watts, seconds):
    heat = 0.0
    for _ in range(seconds):
        heat += (GAIN * watts - heat) / TAU
    return heat


for minutes in (10, 30, 90):
    s = 60 * minutes
    values = (fixed_power(400, s), simulate(20, 0, s),
              simulate(20, 20 / TAU, s))
    text = " | ".join(f"{20 + v:.1f}" for v in values)
    print(f"{minutes} min : {text} °C".replace(".", ","))
print("(sans correction | proportionnel | avec intégral)")
```

# Pièges classiques

> **Piège classique** : prendre la valeur finale d'une machine instable. **Copie fautive :** « $F = 1/(p - 1)$, donc $p\,F(p)$ tend vers 0 : la sortie s'annule. » **Diagnostic :** le pôle vaut +1, la sortie explose. **Correction :** regarder les pôles avant la limite.

> **Piège n°2** : oublier l'état de départ. **Copie fautive :** « La transformée de $f'$ est $p\,F(p)$. » **Diagnostic :** c'est vrai si $f(0) = 0$ seulement. **Correction :** compter l'écart à partir du repos.

> **Piège n°3** : additionner les gains de deux blocs à la suite. **Copie fautive :** « $5 + 0{,}5 = 5{,}5$. » **Diagnostic :** la sortie du premier entre dans le second. **Correction :** multiplier.

> **Piège n°4** : augmenter le gain sans fin. **Copie fautive :** « Plus c'est fort, plus c'est précis. » **Diagnostic :** un retard ou un pôle de plus, et la boucle oscille. **Correction :** calculer les nouveaux pôles.

> **Piège n°5** : oublier la limite de l'actionneur. **Copie fautive :** « Le calcul donne 5 000 W au départ. » **Diagnostic :** le four n'en fournit que 1 500. **Correction :** vérifier la commande, et pas seulement la sortie.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le dictionnaire

**Difficulté : 1/5**

**Énoncé.** Servez-vous du tableau.

1. Traduisez : une constante 5, puis $3\,e^{-2t}$.
2. Quelle fonction du temps donne $\dfrac{4}{p + 10}$ ?
3. Au bout de combien de temps cette fonction est-elle divisée par $e \approx 2{,}7$ ?

**Solution**

1. **$5/p$, puis $3/(p + 2)$.** Un nombre qui multiplie reste devant.
2. **$4\,e^{-10t}$.**
3. **0,1 s.** L'inverse du pôle, au signe près.

## Exercice 2 — Un condensateur qui se charge

**Difficulté : 2/5**

**Énoncé.** Une résistance de 10 kΩ charge un condensateur de 100 µF. La tension $v$ suit $R C\,v' + v = u$, où $u$ est la tension d'entrée. Le condensateur est vide au départ.

1. Trouvez $H(p) = V/U$.
2. Donnez le gain statique, le pôle et la constante de temps.
3. On applique 12 V. Combien lit-on au bout d'une seconde ? Et de trois ?

**Solution**

1. **$H(p) = \dfrac{1}{1 + R C\,p}$.** On remplace $v'$ par $p\,V$.
2. **1, −1 s⁻¹ et 1 s.** $10^4 \times 10^{-4} = 1$ s.
3. **7,6 V, puis 11,4 V.** 63 %, puis 95 % de 12 V.

## Exercice 3 — Quatre caractères

**Difficulté : 3/5**

**Énoncé.** Trouvez les pôles, puis dites comment chaque machine réagit.

1. $\dfrac{1}{p + 2}$
2. $\dfrac{1}{p - 0{,}5}$
3. $\dfrac{1}{p^2 + 9}$
4. $\dfrac{10}{p^2 + 2p + 10}$

**Solution**

1. **Pôle −2 : elle se calme**, en 1,5 s environ.
2. **Pôle +0,5 : elle s'emballe.**
3. **Pôles $\pm 3\,\mathrm{i}$ : elle oscille sans fin**, à 3 rad/s. Une vraie machine frotte un peu : cette limite est théorique.
4. **Pôles $-1 \pm 3\,\mathrm{i}$ : elle oscille et se calme**, en 3 s environ. La partie réelle donne l'amortissement, l'autre donne la vitesse d'oscillation.

## Exercice 4 — La fin sans le film

**Difficulté : 3/5**

**Énoncé.** La sortie d'une machine est $Y(p) = \dfrac{6}{p\,(p + 3)}$.

1. Vers quelle valeur va-t-elle ?
2. Vérifiez en cherchant $a$ et $b$ tels que $Y = \dfrac{a}{p} + \dfrac{b}{p + 3}$.
3. Donnez $y(t)$, puis $y(0)$.

**Solution**

1. **2.** $p\,Y(p) = 6/(p + 3)$, qui tend vers $6/3$. Le pôle −3 est à gauche : la règle s'applique.
2. **$a = 2$ et $b = -2$.** En réunissant : $\dfrac{(a + b)\,p + 3a}{p\,(p + 3)}$. Il faut $a + b = 0$ et $3a = 6$.
3. **$y(t) = 2 - 2\,e^{-3t}$, et $y(0) = 0$.** La sortie part de zéro et rejoint 2.

## Exercice 5 — Trois blocs pour un tapis

**Difficulté : 4/5**

**Énoncé.** Un variateur donne 5 Hz par volt, avec une constante de temps de 0,02 s. Le moteur donne 0,5 tr/s par hertz, avec 0,3 s. Le tapis avance de 0,02 m par tour de moteur.

1. Écrivez la fonction de transfert de l'ensemble.
2. Quelle vitesse obtient-on avec 10 V ?
3. En combien de temps environ atteint-on 95 % ?
4. On remplace le variateur par un modèle deux fois plus rapide. Que gagne-t-on ?

**Solution**

1. **$H(p) = \dfrac{0{,}05}{(1 + 0{,}02\,p)(1 + 0{,}3\,p)}$.** Les gains se multiplient : $5 \times 0{,}5 \times 0{,}02 = 0{,}05$.
2. **0,5 m/s.**
3. **0,9 s environ.** Le bloc le plus lent décide : trois fois 0,3 s. Le calcul complet donne 0,92 s.
4. **Un centième de seconde.** Le variateur n'était pas le frein. On regarde d'abord le pôle le plus proche de zéro.

## Exercice 6 — La douche et le retard

**Difficulté : 4/5**

**Énoncé.** Un doseur pose de la poudre sur un tapis à 0,5 m/s. La balance se trouve 3 m plus loin. Toutes les 6 s, le doseur ajuste : dose = gain × (consigne − dernière mesure). La consigne vaut 1, et la première mesure vaut 0.

1. D'où viennent ces 6 s ? Comment les écrit-on en Laplace ?
2. Calculez les cinq premières doses avec un gain de 0,5.
3. Recommencez avec un gain de 1, puis de 1,5.
4. Que faire pour mieux régler ?

**Solution**

1. **Du trajet : $3/0{,}5 = 6$ s.** On multiplie par $e^{-6p}$.
2. **0,5 ; 0,25 ; 0,375 ; 0,31 ; 0,34.** Elles se calment autour de 1/3. Il reste un grand écart avec la consigne.
3. **Gain 1 : 1 ; 0 ; 1 ; 0 ; 1.** Gain 1,5 : 1,5 ; −0,75 ; 2,6 ; −2,4 ; 5,2. La première oscille sans fin, la seconde s'emballe.
4. **Rapprocher la balance.** Aucun réglage ne remplace le temps perdu. Ensuite, un correcteur intégral lent supprime l'écart restant.

![Doses successives avec un gain de 0,5, qui se calme, et un gain de 1,5, qui s'emballe](img/lapl-ex-retard.svg)

**Sur le graphe.**

- **Points bleus.** Gain 0,5 : les corrections diminuent.
- **Points rouges.** Gain 1,5 : chaque correction dépasse la précédente.
- **Interprétation.** Sous la douche, on fait la même chose. On tourne trop fort, faute d'attendre l'eau chaude.

## Exercice 7 — L'axe qui tremble (exercice pivot : second degré et nombres complexes)

**Difficulté : 5/5**

**Énoncé.** Un axe motorisé a pour fonction de transfert $H(p) = \dfrac{1}{p\,(p + 4)}$, entre la commande et la position. On le met en boucle fermée avec un gain $K$ positif.

**Rappel.** Le cours [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md) donne les racines de $a p^2 + b p + c$ quand le discriminant $\Delta = b^2 - 4ac$ est négatif : $\dfrac{-b \pm \mathrm{i}\sqrt{-\Delta}}{2a}$.

1. Écrivez la fonction de transfert en boucle fermée.
2. Démontrez pour quels gains l'axe n'oscille pas.
3. On prend $K = 40$. Où sont les pôles ? L'axe se calme-t-il plus vite qu'avec $K = 8$ ?
4. Que choisir pour une machine d'usinage ?

**Solution**

1. **$F(p) = \dfrac{K}{p^2 + 4p + K}$.** On applique la formule de la boucle, puis on multiplie en haut et en bas par $p\,(p + 4)$. En $p = 0$, elle vaut 1 : l'axe arrive au bon endroit.

::: demonstration

**Données.** Le dénominateur $p^2 + 4p + K$, avec $K > 0$.

**On cherche.** Les gains pour lesquels les deux pôles sont réels, et la place des pôles dans tous les cas.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le discriminant, puis on étudie son signe.

:::: calcul Étudier le signe du discriminant
- [3] Le discriminant vaut $\Delta = 4^2 - 4K = 4\,(4 - K)$.
- [4] Si $K \leq 4$, il est positif ou nul. Les pôles sont réels : $-2 \pm \sqrt{4 - K}$. Tous deux sont négatifs, car $\sqrt{4 - K} < 2$.
- [4] Si $K > 4$, il est négatif. Les pôles sont complexes, de partie réelle $-2$.
- [1] Dans ce second cas :

  $$p = -2 \pm \mathrm{i}\,\sqrt{K - 4}$$

::::

**Conclusion.** L'axe n'oscille pas pour $K \leq 4$. Il reste stable pour tout $K$ positif. Au-delà de 4, le gain change la pulsation d'oscillation, en rad/s, et ne change plus la vitesse de retour au calme.

:::

2. **Pour $K$ inférieur ou égal à 4.**

3. **$-2 \pm 6\,\mathrm{i}$, et non.** Avec $K = 8$, les pôles sont $-2 \pm 2\,\mathrm{i}$. La partie réelle est la même : les deux se calment en 1,5 s environ. Avec 40, l'axe dépasse la cible de 35 % et tremble. Avec 8, il la dépasse de 4 %.

4. **$K = 4$, ou un peu moins.** En usinage, un dépassement creuse la pièce. Pour déplacer un carton, 8 convient très bien. Pour aller plus vite sans trembler, il faut changer la machine, ou ajouter un terme dérivé au correcteur.

![Réponse de l'axe pour trois gains : 4 sans dépassement, 8 avec 4 % de dépassement, 40 avec 35 %](img/lapl-ex-axe.svg)

**Sur le graphe.**

- **Courbe verte.** $K = 4$ : aucun dépassement.
- **Courbe bleue.** $K = 8$ : un léger dépassement, une arrivée plus rapide.
- **Courbe rouge.** $K = 40$ : l'axe tremble autour de la cible.
- **Interprétation.** Le gain rend la machine nerveuse. Le calme vient de la partie réelle des pôles.

```python run
import cmath
import math


def poles(gain):
    root = cmath.sqrt(4 - gain)
    return -2 + root, -2 - root


def overshoot(gain, dt=0.0005):
    """Simulate y'' + 4 y' = gain (1 - y), return the peak."""
    y = speed = peak = 0.0
    for _ in range(int(6 / dt)):
        speed += dt * (gain * (1 - y) - 4 * speed)
        y += dt * speed
        peak = max(peak, y)
    return 100 * max(0, peak - 1)


for gain in (2, 4, 8, 40):
    first, _ = poles(gain)
    shape = f"{first.real:.2f} + {first.imag:.2f} i"
    print(f"K = {gain} : pôle {shape} ;".replace(".", ","),
          f"dépassement {overshoot(gain):.0f} %")
print(f"formule pour 40 : {100 * math.exp(-2 * math.pi / 6):.0f} %")
```

**Ce que cela représente.**

- **Données.** Un axe, et un gain que l'on choisit.
- **Méthode.** On cherche les racines de $p^2 + 4p + K = 0$.
- **Résultat.** $p = -2 \pm \mathrm{i}\sqrt{K - 4}$ quand $K > 4$.
- **Interprétation.** Le dénominateur raconte le mouvement avant l'essai. On gagne une broche cassée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que devient une dérivée dans la langue de Laplace ?
2. Où doivent se trouver les pôles d'une machine stable ?
3. Une correction proportionnelle seule laisse un écart. Que lui ajoute-t-on ?
4. Que vérifier avant de calculer une valeur finale ?
5. On veut supprimer un écart tout en gardant une bonne vitesse. Quel cours détaille le réglage des trois termes ?

**Solution**

1. **Une multiplication par $p$, moins la valeur de départ.** À revoir : [La traduction](#la-traduction).
2. **À gauche, avec une partie réelle négative.** À revoir : [Le pôle, un caractère](#le-pole-un-caractere).
3. **Un terme intégral.** À revoir : [Exemple travaillé](#exemple-travaille).
4. **Les pôles.** À revoir : [Du four à la fraction](#du-four-a-la-fraction).
5. **Le cours sur les asservissements.** À revoir : [asservissements](../../physique/fil-5-electricite-signaux/asservissements.md).

## L'essentiel

- Laplace transforme une équation différentielle en fraction.
- La fonction de transfert décrit la machine, jamais la demande.
- Les pôles disent si elle se calme, oscille ou s'emballe.
- Une boucle fermée déplace les pôles.
- Un retard limite le gain possible.
- Trois formules :
  - $\boldsymbol{\mathcal{L}\{f'\} = p\,F(p) - f(0)}$ pour traduire
  - $\boldsymbol{H(p) = \dfrac{K}{1 + \tau p}}$ pour un four, un filtre, un moteur
  - $\boldsymbol{F = \dfrac{C H}{1 + C H}}$ pour la boucle fermée
- Image mentale : la douche. Tourner fort ne raccourcit pas le tuyau.

# Récapitulatif / antisèche

| Ce que je veux savoir | Où regarder | Exemple |
|---|---|---|
| Jusqu'où va la sortie | $H(0)$ | 0,15 °C par watt |
| À quelle vitesse | le pôle le plus proche de zéro | $-1/1\,800$ |
| Est-ce stable ? | tous les pôles à gauche | $-2 \pm 6\,\mathrm{i}$ : oui |
| Est-ce que cela oscille ? | des pôles complexes | $K > 4$ |
| Quel écart reste-t-il ? | $1 - F(0)$ | 0,25 avec un correcteur proportionnel |
| Un trajet avant la mesure | $e^{-pT}$ | balance à 3 m |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), équations différentielles](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/) : la transformée de Laplace, avec des exercices corrigés, en anglais.
- [Institut de technologie du Massachusetts (MIT), signaux et systèmes, notes de cours](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/) : pôles, boucles fermées et retards.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : transformée de Laplace et fonction de transfert (YouTube)](https://www.youtube.com/results?search_query=transformee+de+laplace+fonction+de+transfert+poles+stabilite+cours)
- [Automatismes d'une machine](../fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md) : l'autre moitié de la commande, étape par étape.
