---
id: Timmy-IND-SER-PELE-003
titre: Électronique de puissance, doser l'énergie sans la gaspiller
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, électronique de puissance, hacheur, redresseur, variateur, rendement]
metiers: [Électricité, Automatisme, Maintenance]
ordre: 3
resume: Pour ralentir un moteur, on peut mettre une résistance en série, et chauffer l'atelier. On peut aussi couper et rétablir le courant dix mille fois par seconde, sans presque rien perdre. Ce cours explique ce second choix, puis calcule une tension moyenne, un ondulement de courant, l'échauffement d'un transistor et le freinage d'une charge.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [fonction de transfert et Laplace](fonction-transfert-laplace.md), [moteurs électriques](../../physique/fil-5-electricite-signaux/electromecanique-moteurs.md) (physique), [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) (mathématiques) · **Sert à** : [géométrie d'un robot](geometrie-robot.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément aux ressources R3.09 et R4.08 « Ingénierie des systèmes cyberphysiques » : les convertisseurs de puissance ne sont pas nommés dans ce programme

**À la fin de ce cours, vous saurez :**

- dire pourquoi un interrupteur gaspille si peu (exercice 1) ;
- choisir un rapport cyclique (exercices 2 et 3) ;
- expliquer comment un variateur règle la vitesse d'un moteur (exercice 4) ;
- vérifier un échauffement et un freinage (exercices 5 et 6) ;
- choisir une bobine qui lisse le courant (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Ce cours sert à comprendre et à calculer. Ouvrir un variateur demande une habilitation électrique : ses condensateurs restent dangereux plusieurs minutes après la coupure.

# Ce que la notion représente

## Le radiateur qui clique

Un vieux radiateur n'a que deux états : allumé ou éteint. Pour obtenir une chaleur moyenne, son thermostat l'allume 7 minutes sur 10. La pièce ne sent pas les coupures, car elle est trop lente pour les suivre.

L'électronique de puissance fait pareil, mille fois plus vite. Un transistor coupe et rétablit la tension. Le moteur, trop lourd pour suivre, ne sent que la **moyenne**.

::: facile
On allume 7 minutes sur 10.
La pièce reçoit 70 % de la chaleur.
Un transistor fait pareil, très vite.
:::

## Pourquoi couper ne coûte presque rien

La puissance perdue dans un composant vaut tension × courant.

- **Interrupteur ouvert** : aucun courant ne passe. Produit nul.
- **Interrupteur fermé** : la tension à ses bornes est presque nulle. Produit presque nul.
- **Résistance en série** : elle porte à la fois une tension et un courant. Elle chauffe tout le temps.

On ne perd un peu qu'au moment du passage d'un état à l'autre.

::: facile
Ouvert : pas de courant, pas de perte.
Fermé : presque pas de tension.
La perte arrive au moment de changer.
:::

## Trois machines, une seule idée

![Le redresseur change l'alternatif en continu, le hacheur règle le continu, l'onduleur refait de l'alternatif](img/pele-chaine.svg)

**Sur le schéma.**

- **Redresseur.** Il reçoit le courant alternatif du réseau et donne du continu.
- **Hacheur.** Il règle une tension continue.
- **Onduleur.** Il refabrique de l'alternatif, à la fréquence voulue.
- **Interprétation.** Un variateur de vitesse contient un redresseur, un réservoir (le condensateur), puis un onduleur.

::: facile
Redresseur : de l'alternatif au continu.
Hacheur : il règle le continu.
Onduleur : du continu à l'alternatif.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Rapport cyclique $\alpha$ | part du temps où l'on est allumé | 0,7 |
| Fréquence de découpage $f$ | nombre de coupures par seconde | 10 000 Hz |
| Diode | elle laisse passer le courant dans un seul sens | un clapet |
| Transistor | un interrupteur commandé, sans pièce mobile | celui d'un chargeur |
| Ondulation $\Delta I$ | écart entre le courant le plus haut et le plus bas | 0,9 A |
| Bus continu | la tension continue au milieu d'un variateur | 540 V |

::: facile
Rapport cyclique : la part du temps allumé.
Diode : un clapet pour le courant.
Ondulation : le courant monte et descend.
:::

# Les règles et les outils

## Le hacheur

Sur chaque période, la sortie reçoit la tension $E$ pendant la part $\alpha$, puis 0. Sa moyenne est $U = \alpha\,E$ : c'est l'aire d'un rectangle, étalée sur toute la période.

Attention à la charge :

- **Résistance seule.** Elle chauffe à pleine puissance pendant la part $\alpha$. Donc $P = \alpha\,E^2/R$.
- **Moteur, avec une bobine.** Le courant n'a pas le temps de tomber. Il reste proche de sa moyenne $I$, et $P = \alpha\,E\,I$.

La bobine laisse tout de même une petite ondulation, $\Delta I = \dfrac{\alpha\,(1 - \alpha)\,E}{L\,f}$, démontrée à l'exercice 7.

## Le redresseur

Quatre diodes retournent la moitié négative de la sinusoïde. Pour une tension efficace $U$, la moyenne obtenue est :

$$U_{\text{moy}} = \frac{2\sqrt{2}}{\pi}\,U$$

::: demonstration La moyenne d'une sinusoïde redressée

**Données.** La tension $u(t) = U\sqrt{2}\,\sin \theta$, où $\theta$ avance avec le temps. Une fois redressée, elle se répète tous les demi-tours.

**On cherche.** Sa moyenne.

**Raisonnement.** Démonstration directe : on calcule l'aire sous une demi-bosse, puis on divise par sa largeur $\pi$.

:::: calcul Intégrer une demi-bosse
- [3] L'aire vaut $\displaystyle\int_0^{\pi} U\sqrt{2}\,\sin\theta\,\mathrm{d}\theta = U\sqrt{2}\,\Big[-\cos\theta\Big]_0^{\pi}$.
- [4] $-\cos \pi + \cos 0 = 2$. L'aire est donc $2\sqrt{2}\,U$.
- [1] On divise par $\pi$ :

  $$U_{\text{moy}} = \frac{2\sqrt{2}}{\pi}\,U \approx 0{,}9\,U$$

::::

**Conclusion.** Une tension efficace de 24 V donne 21,6 V en moyenne. L'unité reste le volt.

**Source.** [Institut de technologie du Massachusetts (MIT), électronique de puissance](https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/)

:::

En triphasé, six diodes donnent $\dfrac{3\sqrt{2}}{\pi} \approx 1{,}35$ fois la tension entre phases : 400 V deviennent environ 540 V.

## L'onduleur et le variateur

L'onduleur envoie des impulsions, larges au sommet de la sinusoïde et fines près de zéro. Le courant, lissé par le moteur, devient presque sinusoïdal.

Un moteur asynchrone tourne à peu près à la vitesse de son champ. Pour le ralentir, on baisse la **fréquence**. Et l'on baisse la **tension** dans la même proportion, sinon le fer du moteur sature et chauffe. On garde donc $U/f$ constant, par exemple $400/50 = 8$ V par hertz.

## La chaleur à évacuer

Un composant qui perd une puissance $P$ s'échauffe comme un courant traverse une résistance. On additionne les **résistances thermiques**, en °C par watt : $T = T_{\text{air}} + P\,(R_1 + R_2 + R_3)$, du composant à son boîtier, puis au radiateur, puis à l'air.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Moteurs électriques<br/>(BAC+1)"] --> C["Électronique<br/>de puissance (BAC+3)"]
    B["Laplace<br/>(BAC+3)"] --> C
    C --> D["Géométrie d'un robot<br/>(BAC+3)"]
```

# Exemple travaillé

**Un convoyeur sur batterie.** Son moteur demande 36 V et 5 A. La batterie donne 48 V.

**Étape 1, la vieille solution.** Une résistance en série prend les 12 V de trop : $12 \times 5 = 60$ W perdus. Le rendement est de $180/240 = 75$ %.

**Étape 2, le hacheur.** $\alpha = 36/48 = 0{,}75$.

**Étape 3, l'ondulation.** Avec une bobine de 1 mH et $f = 10$ kHz : $\Delta I = \dfrac{0{,}75 \times 0{,}25 \times 48}{0{,}001 \times 10\,000} = 0{,}9$ A. Le courant va de 4,55 à 5,45 A.

**Étape 4, les pertes.** On compte trois postes.

| Où | Calcul | Perte |
|---|---|---|
| Transistor fermé, 20 mΩ | $0{,}75 \times 0{,}02 \times 5^2$ | 0,38 W |
| Diode pendant la coupure, 0,7 V | $0{,}25 \times 0{,}7 \times 5$ | 0,88 W |
| Passages, 0,2 µs par période | $\tfrac{1}{2} \times 48 \times 5 \times 0{,}2 \cdot 10^{-6} \times 10^4$ | 0,24 W |

**Étape 5, comparer.** Total : 1,5 W, au lieu de 60. Le rendement passe à 99 %.

**Étape 6, choisir la fréquence.** À 50 kHz, l'ondulation serait cinq fois plus petite. Les pertes de passage seraient cinq fois plus grandes. À 2 kHz, le moteur sifflerait. On garde 10 kHz, ou 20 kHz près d'un poste de travail silencieux.

![Pertes du hacheur selon la fréquence, avec l'ondulation du courant qui diminue](img/pele-frequence.svg)

**Sur le graphe.**

- **Courbe orange.** Les pertes, en watts : elles montent avec la fréquence.
- **Courbe bleue.** L'ondulation, en ampères : elle baisse.
- **Interprétation.** Il n'existe pas de fréquence parfaite. On choisit selon le moteur, le bruit et le radiateur.

```python run
E, CURRENT, COIL = 48, 5, 1e-3
DUTY = 36 / E


def losses(frequency):
    on = DUTY * 0.02 * CURRENT ** 2
    diode = (1 - DUTY) * 0.7 * CURRENT
    switching = 0.5 * E * CURRENT * 0.2e-6 * frequency
    return on + diode + switching


def ripple(frequency):
    return DUTY * (1 - DUTY) * E / (COIL * frequency)


useful = 36 * CURRENT
print(f"résistance en série : {(E - 36) * CURRENT} W perdus")
for kilohertz in (2, 10, 20, 50):
    f = 1000 * kilohertz
    lost = losses(f)
    print(f"{kilohertz} kHz : {lost:.2f} W perdus,".replace(".", ","),
          f"rendement {100 * useful / (useful + lost):.1f} %,"
          .replace(".", ","),
          f"ondulation {ripple(f):.2f} A".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : mettre la tension moyenne au carré pour une résistance. **Copie fautive :** « $\alpha = 0{,}7$, donc $P = (0{,}7\,E)^2/R$, soit 49 %. » **Diagnostic :** la résistance chauffe à fond 70 % du temps : elle reçoit 70 %. **Correction :** $P = \alpha\,E^2/R$.

> **Piège n°2** : baisser la fréquence en gardant 400 V. **Copie fautive :** « À 25 Hz, 400 V : il sera plus puissant. » **Diagnostic :** le fer sature, le courant monte, le moteur chauffe. **Correction :** garder $U/f$ constant.

> **Piège n°3** : ouvrir un variateur dès la coupure. **Copie fautive :** « Le disjoncteur est ouvert, donc c'est mort. » **Diagnostic :** le condensateur garde 540 V. **Correction :** attendre le temps inscrit sur l'appareil, puis mesurer.

> **Piège n°4** : laisser tourner lentement un moteur ventilé par son propre arbre. **Copie fautive :** « 5 Hz toute la journée. » **Diagnostic :** son ventilateur ne souffle presque plus. **Correction :** une ventilation séparée, ou un réducteur.

> **Piège n°5** : oublier la diode. **Copie fautive :** « Quand j'ouvre, le courant s'arrête. » **Diagnostic :** une bobine s'y oppose, et crée une surtension qui détruit le transistor. **Correction :** une diode offre un chemin au courant.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois façons de baisser une lampe

**Difficulté : 1/5**

**Énoncé.** Un composant est traversé par 4 A. Calculez sa perte dans trois cas.

1. C'est une résistance, avec 10 V à ses bornes.
2. C'est un transistor fermé, avec 0,1 V.
3. C'est un transistor ouvert, sous 24 V, sans courant.

**Solution**

1. **40 W.** De quoi se brûler.
2. **0,4 W.** Cent fois moins.
3. **0 W.** Il porte toute la tension, et rien ne passe.

## Exercice 2 — Le four à relais

**Difficulté : 2/5**

**Énoncé.** Une résistance de four donne 500 W à pleine tension. Un relais électronique la commande par périodes de 2 s.

1. On veut 350 W. Quel rapport cyclique choisir ? Combien de temps reste-t-elle allumée ?
2. Un collègue trouve 0,84. Quelle erreur a-t-il faite ?
3. Pourquoi 2 s suffisent-elles, alors qu'un moteur demande 10 000 coupures par seconde ?

**Solution**

1. **0,7, soit 1,4 s sur 2 s.** $350/500$.
2. **Il a utilisé le carré de la moyenne.** $\sqrt{0{,}7} \approx 0{,}84$. Le four recevrait 420 W : 20 % de trop.
3. **Le four est lent.** Sa température bouge en plusieurs minutes. Le courant d'un moteur bouge en quelques millisecondes.

## Exercice 3 — Une alimentation de 24 V

**Difficulté : 3/5**

**Énoncé.** Un transformateur donne 24 V efficaces. On redresse avec quatre diodes.

1. Quelle est la tension moyenne ? Et la tension la plus haute ?
2. On ajoute un gros condensateur. Vers quelle tension monte-t-on, sans charge ?
3. L'automate accepte de 20,4 à 28,8 V. Que faut-il ajouter ?

**Solution**

1. **21,6 V et 33,9 V.** $0{,}9 \times 24$ et $24\sqrt{2}$.
2. **Vers 34 V.** Le condensateur se charge au sommet et y reste. Les diodes enlèvent environ 1,4 V.
3. **Un hacheur qui ramène à 24 V.** Avec 32,5 V à l'entrée, $\alpha \approx 0{,}74$. Il s'ajuste seul quand la tension du réseau bouge.

## Exercice 4 — Un tapis à trois vitesses

**Difficulté : 3/5**

**Énoncé.** Un moteur de 400 V, 50 Hz tourne à 1 450 tr/min. Le variateur garde $U/f$ constant jusqu'à 50 Hz.

1. Quelle tension envoie-t-il à 30 Hz ? Quelle vitesse environ ?
2. On demande 70 Hz. La tension peut-elle suivre ?
3. Que devient le flux dans le moteur ? Que risque-t-on avec une charge lourde ?

**Solution**

1. **240 V, et environ 870 tr/min.** $8 \times 30$, et $1\,450 \times 30/50$.
2. **Non.** Le réseau limite à 400 V, alors qu'il en faudrait 560.
3. **Il baisse à 71 %.** Le flux suit $U/f$ : $5{,}7$ au lieu de 8. Le couple maximal suit le carré, soit la moitié environ. Le moteur peut caler. On va vite avec une charge légère.

## Exercice 5 — Un radiateur bien choisi

**Difficulté : 4/5**

**Énoncé.** Un transistor perd 20 W. Du cœur au boîtier : 1 °C/W. Du boîtier au radiateur : 0,5 °C/W. L'armoire est à 40 °C, et le cœur ne doit pas dépasser 125 °C.

1. Quelle résistance thermique totale peut-on accepter ?
2. Quel radiateur choisir ?
3. L'été, l'armoire monte à 60 °C. Le radiateur choisi fait 2,5 °C/W. Tient-il ?

**Solution**

1. **4,25 °C/W.** $(125 - 40)/20$.
2. **2,75 °C/W ou moins.** $4{,}25 - 1{,}5$.
3. **Non : 140 °C.** $60 + 20 \times 4$. On ventile l'armoire, ou l'on prend un radiateur plus grand. Une marge de 20 °C allonge aussi la vie du composant.

## Exercice 6 — Où va l'énergie du freinage ?

**Difficulté : 4/5**

**Énoncé.** Un chariot de 500 kg roule à 2 m/s. On le freine avec son moteur, qui devient générateur. Le bus continu est à 540 V, son condensateur vaut 500 µF, et la limite est de 750 V.

1. Quelle énergie faut-il absorber ?
2. Combien le condensateur peut-il en prendre avant la limite ?
3. Que se passe-t-il sans autre dispositif ?
4. On ajoute une résistance de 100 Ω, commandée à 700 V. On freine en 1 s. Quel rapport cyclique moyen faut-il ?

**Solution**

1. **1 000 J.** $\tfrac{1}{2} \times 500 \times 2^2$.
2. **68 J.** $\tfrac{1}{2} \times 0{,}0005 \times (750^2 - 540^2)$. Quinze fois trop peu.
3. **Le variateur se met en défaut, et le chariot continue sur sa lancée.** Un arrêt de sécurité ne doit donc pas compter sur ce seul freinage.
4. **0,2.** Allumée, la résistance prend $700^2/100 = 4\,900$ W. Il en faut 1 000 en moyenne.

## Exercice 7 — Choisir la bobine (exercice pivot : second degré)

**Difficulté : 5/5**

**Énoncé.** Un hacheur alimenté en 48 V découpe à 10 kHz. Il doit servir à toutes les vitesses, donc pour tout $\alpha$ entre 0 et 1. On accepte 0,5 A d'ondulation.

**Rappel.** Le cours [second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) montre qu'une parabole tournée vers le bas atteint son maximum au milieu de ses deux racines.

Aux bornes d'une bobine, la tension vaut $L$ fois la pente du courant.

1. Démontrez la formule de l'ondulation.
2. Pour quel $\alpha$ est-elle la plus grande ?
3. Quelle bobine choisir ?
4. La bobine coûte cher. Quelle autre solution existe ?

**Solution**

1. **On suit la montée du courant pendant la phase allumée.**

::: demonstration

**Données.** La période $1/f$. La tension $E$ à l'entrée. La sortie reste à sa moyenne $\alpha\,E$.

**On cherche.** La hauteur $\Delta I$ de la montée.

**Raisonnement.** Démonstration directe : on écrit la tension de la bobine, on en tire la pente, puis on multiplie par la durée.

:::: calcul Suivre la montée du courant
- [3] Phase allumée : la bobine reçoit $E - \alpha E = (1 - \alpha)\,E$.
- [3] La pente du courant vaut donc $\dfrac{(1 - \alpha)\,E}{L}$, et elle est constante.
- [4] Cette phase dure $\alpha/f$. La montée est le produit de la pente par la durée.
- [1] On trouve :

  $$\Delta I = \frac{\alpha\,(1 - \alpha)\,E}{L\,f}$$

::::

**Conclusion.** L'ondulation est en ampères. Pendant la coupure, le courant redescend d'autant, avec la pente $-\alpha E/L$ pendant $(1 - \alpha)/f$ : le compte est juste.

:::

2. **Pour $\alpha = 0{,}5$.** Le produit $\alpha\,(1 - \alpha)$ s'annule en 0 et en 1. Son maximum est au milieu, et vaut 0,25.

3. **2,4 mH.** $L = \dfrac{0{,}25 \times 48}{10\,000 \times 0{,}5} = 0{,}0024$ H. On vérifie aussi qu'elle supporte le courant maximal sans saturer.

4. **Monter la fréquence.** À 20 kHz, 1,2 mH suffisent. On paie alors en chaleur dans le transistor. Le moteur possède aussi sa propre bobine, que l'on retranche.

![Ondulation du courant selon le rapport cyclique, maximale à 0,5](img/pele-ex-ondulation.svg)

**Sur le graphe.**

- **Courbe bleue.** L'ondulation avec 2,4 mH.
- **Ligne rouge.** La limite de 0,5 A.
- **Interprétation.** Le pire cas est à mi-vitesse. Un essai à pleine vitesse ne montrerait rien.

```python run
E, FREQUENCY = 48, 10_000


def measured_ripple(duty, coil, steps=1000):
    """Follow the current during one period, step by step."""
    dt = 1 / FREQUENCY / steps
    current, low, high = 0.0, 0.0, 0.0
    for i in range(steps):
        source = E if i < duty * steps else 0
        current += (source - duty * E) / coil * dt
        low, high = min(low, current), max(high, current)
    return high - low


coil = 0.25 * E / (FREQUENCY * 0.5)
print(f"bobine : {1000 * coil:.1f} mH".replace(".", ","))
for duty in (0.1, 0.25, 0.5, 0.75, 0.9):
    formula = duty * (1 - duty) * E / (coil * FREQUENCY)
    text = f"alpha {duty} : suivi {measured_ripple(duty, coil):.3f} A"
    print(f"{text} ; formule {formula:.3f} A".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** 48 V, 10 kHz, 0,5 A au plus.
- **Méthode.** On cherche le maximum de $\Delta I = \alpha\,(1 - \alpha)\,E/(L f)$.
- **Résultat.** $L = E/(4 f\,\Delta I) = 2{,}4$ mH.
- **Interprétation.** On dimensionne pour le pire cas, et le pire cas se trouve avec une parabole.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi un interrupteur perd-il si peu ?
2. Un hacheur sous 48 V a un rapport cyclique de 0,25. Quelle est la tension moyenne ?
3. Que faut-il faire de la tension quand on ralentit un moteur asynchrone ?
4. Pourquoi attendre avant d'ouvrir un variateur ?
5. Un signal carré contient beaucoup de fréquences. Quel cours permet de les calculer ?

**Solution**

1. **Il n'a jamais tension et courant en même temps.** À revoir : [Pourquoi couper ne coûte presque rien](#pourquoi-couper-ne-coute-presque-rien).
2. **12 V.** À revoir : [Le hacheur](#le-hacheur).
3. **La baisser dans la même proportion que la fréquence.** À revoir : [L'onduleur et le variateur](#l-onduleur-et-le-variateur).
4. **Le condensateur reste chargé.** À revoir : [Pièges classiques](#pieges-classiques).
5. **Le cours sur le spectre.** À revoir : [du signal au spectre](signal-spectre-fourier.md).

## L'essentiel

- On règle une puissance en découpant le temps.
- La charge lente ne sent que la moyenne.
- Un variateur redresse, stocke, puis ondule.
- La fréquence de découpage est un compromis entre ondulation, pertes et bruit.
- Freiner, c'est trouver une place pour l'énergie.
- Trois formules :
  - $\boldsymbol{U = \alpha\,E}$ pour le hacheur
  - $\boldsymbol{U_{\text{moy}} = \dfrac{2\sqrt{2}}{\pi}\,U}$ pour le redresseur
  - $\boldsymbol{\Delta I = \dfrac{\alpha(1 - \alpha)E}{L f}}$ pour l'ondulation
- Image mentale : le radiateur qui clique 7 minutes sur 10.

# Récapitulatif / antisèche

| Besoin | Solution | Point à vérifier |
|---|---|---|
| Doser un four | relais électronique | $P = \alpha\,P_{\max}$ |
| Régler un moteur continu | hacheur | bobine et diode |
| Obtenir du 24 V | redresseur, condensateur, hacheur | tension de crête |
| Varier un moteur asynchrone | variateur, $U/f$ constant | ventilation à basse vitesse |
| Freiner souvent | résistance de freinage | énergie $\tfrac{1}{2} m v^2$ |
| Garder le composant froid | radiateur | $T = T_{\text{air}} + P\,\Sigma R$ |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), électronique de puissance](https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/) : redresseurs, hacheurs, onduleurs, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : hacheur, onduleur et variateur (YouTube)](https://www.youtube.com/results?search_query=electronique+de+puissance+hacheur+onduleur+variateur+cours+francais)
- [Prévention d'un chantier en entreprise](../fil-3-acquisition-et-integration/prevention-chantier.md) : consigner une énergie avant d'intervenir.
