---
titre: Équations différentielles : prévoir comment un système évolue
niveau: avance
tags: [but-gmp, équations différentielles, constante de temps, amortissement, vibrations, mécanique]
ordre: 9
resume: Une équation qui relie une grandeur à sa vitesse de variation. Premier ordre (démarrage d'un moteur, refroidissement, constante de temps τ), puis second ordre (masse, ressort, amortisseur) et ses trois régimes.
---

> **Fil rouge 1 (linéarité & modélisation)** · **BUT GMP (S2-S3)**, au service de la mécanique, de l'électricité et des automatismes · **Vient de** : [exponentielle et logarithme](exponentielle-logarithme.md) · [dérivées et différentielles (F111)](derivees-differentielles.md) · second degré (fil 1) · nombres complexes (fil 3) · **Sert à** : [transmissions et vibrations](../fil-3-trigonometrie/transmissions-engrenages-vibrations.md), régulation, dimensionnement des suspensions

# Ce que la notion représente

Jusqu'ici, on connaissait une grandeur et on calculait sa vitesse de variation (la dérivée). Une **équation différentielle** fait l'inverse : elle dit **comment la grandeur change** à chaque instant, et on cherche **la grandeur elle-même**.

« Plus la pièce est chaude, plus elle refroidit vite » s'écrit $\theta' = -k(\theta - 20)$. La solution est la courbe de température au cours du temps.

```mermaid
flowchart TB
    L["Une loi physique<br/>la vitesse dépend<br/>de l'état"] --> E["Équation<br/>y′ = f(y, t)"]
    E --> S["Solutions<br/>une famille de courbes"]
    S --> C["Condition initiale<br/>y(0) connu"]
    C --> U["Une seule courbe<br/>la prévision"]
```

> **À retenir** : une équation différentielle a une **infinité** de solutions. C'est la **condition initiale** (l'état au départ) qui choisit la bonne.

# Les formules

**Premier ordre** à coefficients constants : $y' + a\,y = b$ avec $a > 0$.

$$y(t) = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau} \qquad y_\infty = \frac{b}{a} \qquad \tau = \frac{1}{a}$$

La grandeur part de $y_0$ et rejoint sa valeur finale $y_\infty$. La **constante de temps** $\tau$ dit à quelle vitesse :

| Temps écoulé | $\tau$ | $3\tau$ | $5\tau$ |
|---|---|---|---|
| Chemin parcouru vers $y_\infty$ | 63 % | 95 % | 99 % |

**Second ordre** à coefficients constants, sans second membre : $a\,y'' + b\,y' + c\,y = 0$.

On résout l'**équation caractéristique** $a\,r^2 + b\,r + c = 0$, un second degré, et le signe de $\Delta = b^2 - 4ac$ donne la forme des solutions :

| $\Delta$ | Racines | Solutions | Régime |
|---|---|---|---|
| $\Delta > 0$ | $r_1, r_2$ réelles | $C_1 e^{r_1 t} + C_2 e^{r_2 t}$ | apériodique : retour lent, sans osciller |
| $\Delta = 0$ | $r$ double | $(C_1 + C_2\,t)\,e^{r t}$ | critique : retour le plus rapide sans osciller |
| $\Delta < 0$ | $\alpha \pm i\beta$ | $e^{\alpha t}(A\cos\beta t + B\sin\beta t)$ | pseudo-périodique : oscille en s'amortissant |

Avec un second membre constant ($= d$), on ajoute la solution constante $y = d/c$, puis on applique les conditions initiales **à la somme**.

En classe : $y' = ay + b$ se voit en Terminale (spécialité). Le second ordre arrive au BUT, en mécanique (vibrations), en électricité (circuits RLC) et en automatismes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dérivée<br/>vitesse de variation"] --> E["Équations<br/>différentielles (BUT)"]
    X["Exponentielle<br/>(eᵏᵗ)′ = k·eᵏᵗ"] --> E
    S["Second degré<br/>signe de Δ"] --> E
    C["Complexes<br/>racines α ± iβ"] --> E
    E --> V["Vibrations<br/>suspensions"]
    E --> R["Régulation<br/>automatismes"]
```

Tout le fil 1 sert ici. L'exponentielle est la fonction dont la dérivée est proportionnelle à elle-même : c'est **la** solution du premier ordre. Le second degré revient comme équation caractéristique, et quand $\Delta < 0$, ses racines complexes (fil 3) donnent les oscillations.

# Exemple travaillé

**Démarrage d'un moteur.** Un moteur part de l'arrêt et sa vitesse $\omega$ (rad/s) vérifie $0{,}5\,\omega' + \omega = 150$.

1. **Mettre sous la forme** $y' + a\,y = b$ : on divise par 0,5.

   $$\omega' + 2\,\omega = 300 \qquad a = 2 \qquad b = 300$$

2. **Valeur finale et constante de temps** :

   $$\omega_\infty = \frac{300}{2} = 150 \text{ rad/s} \qquad \tau = \frac{1}{2} = 0{,}5 \text{ s}$$

3. **Solution** avec $\omega(0) = 0$ :

   $$\omega(t) = 150 + (0 - 150)\,e^{-t/0{,}5} = 150\,(1 - e^{-2t})$$

4. **Lecture** : à $t = \tau = 0{,}5$ s, $\omega = 150\,(1 - e^{-1}) \approx 94{,}8$ rad/s (63 %). À $3\tau = 1{,}5$ s, $\omega = 150\,(1 - e^{-3}) \approx 142{,}5$ rad/s (95 %) : on considère le démarrage terminé.

5. **Vérification** : $\omega' = 300\,e^{-2t}$, donc $0{,}5\,\omega' + \omega = 150\,e^{-2t} + 150 - 150\,e^{-2t} = 150$ ✓.

Le même calcul pas à pas, par la méthode d'Euler (fil 5) : on avance de $h$ en suivant la pente que donne l'équation.

```python run
h = 0.05          # pas de temps (s)
w = 0.0           # vitesse au départ (rad/s)
for k in range(1, 31):
    pente = (150 - w) / 0.5      # ω′ tiré de l'équation
    w = w + h * pente
    if k % 10 == 0:
        print(f"t = {k*h:.1f} s : ω ≈ {w:.1f} rad/s")
```

Euler donne 97,7 rad/s à 0,5 s, au lieu de 94,8 : la méthode approche la courbe exacte, de mieux en mieux quand $h$ diminue.

# Pièges classiques

> **Piège classique** : appliquer la condition initiale à $C\,e^{-at}$ seule, avant d'ajouter la valeur finale. Dans l'exemple, $\omega(0) = 0$ donnerait $C = 0$, donc un moteur qui reste à 150 rad/s depuis le départ. On écrit d'abord la solution complète, puis on fixe la constante.

> **Piège n°2** : se tromper de signe. $y' = -k\,y$ décroît vers 0 (refroidissement, décharge) ; $y' = +k\,y$ explose (emballement). Avant de calculer, se demander si la grandeur doit se stabiliser.

> **Piège n°3** : confondre $\beta$ et $\omega_0$ quand $\Delta < 0$. La pulsation des oscillations amorties est $\beta$, un peu plus petite que la pulsation propre $\omega_0 = \sqrt{c/a}$ du système sans frottement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Refroidissement d'une pièce

Une pièce sort d'un four à 200 °C dans un atelier à 20 °C. Sa température vérifie $\theta' = -0{,}1\,(\theta - 20)$, $t$ en minutes.

1. Donner $\theta(t)$.
2. Au bout de combien de temps peut-on la manipuler (60 °C) ?

**Solution**

1. **Forme** $y' + a\,y = b$ : $\theta' + 0{,}1\,\theta = 2$, donc $\theta_\infty = 20$ °C et $\tau = 10$ min.

   $$\theta(t) = 20 + 180\,e^{-0{,}1\,t}$$

2. **Temps d'attente** :

   $$20 + 180\,e^{-0{,}1\,t} = 60 \iff e^{-0{,}1\,t} = \frac{40}{180} = \frac{2}{9} \iff t = 10\,\ln\frac{9}{2} \approx 15{,}0 \text{ min}$$

   Vérification : $20 + 180\,e^{-1{,}504} \approx 20 + 180 \times 0{,}222 = 60$ °C ✓.

## Exercice 2 — Second ordre, Δ < 0

Résoudre $y'' + 4y' + 13y = 0$ avec $y(0) = 1$ et $y'(0) = 0$.

**Solution**

1. **Équation caractéristique** : $r^2 + 4r + 13 = 0$, $\Delta = 16 - 52 = -36$.

   $$r = \frac{-4 \pm 6i}{2} = -2 \pm 3i \qquad \alpha = -2 \qquad \beta = 3$$

2. **Forme des solutions** : $y(t) = e^{-2t}\,(A\cos 3t + B\sin 3t)$.

3. **Conditions initiales** : $y(0) = A = 1$. En dérivant :

   $$y'(t) = e^{-2t}\big[(-2A + 3B)\cos 3t + (-2B - 3A)\sin 3t\big] \qquad y'(0) = -2A + 3B = 0$$

   Donc $B = \frac{2}{3}$ et $y(t) = e^{-2t}\left(\cos 3t + \frac{2}{3}\sin 3t\right)$ : une oscillation de pulsation 3 qui s'éteint comme $e^{-2t}$.

## Exercice 3 — Régler l'amortisseur d'une machine (exercice pivot : conception)

**Énoncé.** Une machine de 50 kg repose sur des plots élastiques de raideur $k = 20\,000$ N/m et sur un amortisseur réglable de coefficient $c$ (N·s/m). Après un choc, son déplacement vérifie $50\,x'' + c\,x' + 20\,000\,x = 0$.

1. Pour quelle valeur $c_c$ le régime est-il critique ?
2. Avec $c = 800$ : quel régime ? Donner la pseudo-période et dire de combien l'amplitude a diminué après une oscillation.
3. Avec $c = 2\,500$ : quel régime ? Pourquoi est-ce moins bien que le réglage critique ?

**Solution**

1. **Réglage critique** : $\Delta = c^2 - 4 \times 50 \times 20\,000 = c^2 - 4\,000\,000$. Il s'annule pour $c_c = 2\,000$ N·s/m. Racine double $r = -\frac{2\,000}{100} = -20$.

2. **$c = 800$** : $\Delta = 640\,000 - 4\,000\,000 = -3\,360\,000 < 0$, régime **pseudo-périodique**.

   $$r = \frac{-800 \pm i\sqrt{3\,360\,000}}{100} \approx -8 \pm 18{,}33\,i \qquad T = \frac{2\pi}{18{,}33} \approx 0{,}343 \text{ s}$$

   Après une oscillation, l'amplitude est multipliée par $e^{-8 \times 0{,}343} \approx 0{,}064$ : il reste environ **6 %** du choc.

3. **$c = 2\,500$** : $\Delta = 6\,250\,000 - 4\,000\,000 = 2\,250\,000$, $\sqrt{\Delta} = 1\,500$, régime **apériodique**.

   $$r_1 = \frac{-2\,500 + 1\,500}{100} = -10 \qquad r_2 = \frac{-2\,500 - 1\,500}{100} = -40$$

   Le terme en $e^{-10t}$ s'éteint deux fois moins vite que $e^{-20t}$ du réglage critique : trop amortir **ralentit** le retour au repos. Le bon réglage est proche de $c_c$, souvent un peu en dessous ($c \approx 0{,}7\,c_c$) pour revenir vite avec un très léger dépassement.

# Ce qu'il faut retenir

- Premier ordre, la grandeur rejoint sa valeur finale :
  - $\boldsymbol{y' + a\,y = b}$
  - $\boldsymbol{y(t) = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau}}$
  - $\boldsymbol{\tau = 1/a}$ : 63 % du chemin en $\tau$, 95 % en $3\tau$.
- Second ordre, on passe par l'équation caractéristique :
  - $\boldsymbol{a\,y'' + b\,y' + c\,y = 0}$
  - $\boldsymbol{a\,r^2 + b\,r + c = 0}$
- Trois régimes selon $\Delta$ :
  - $\boldsymbol{\Delta > 0}$ : apériodique, retour lent.
  - $\boldsymbol{\Delta = 0}$ : critique, retour le plus rapide sans osciller.
  - $\boldsymbol{\Delta < 0}$ : oscillations amorties $\boldsymbol{e^{\alpha t}(A\cos\beta t + B\sin\beta t)}$.
- La condition initiale choisit la bonne courbe, et s'applique à la solution complète.
- Image mentale : la machine qui revient au repos après un choc, en oscillant ou non.
- En GMP : démarrage des moteurs, thermique, suspensions et amortisseurs, circuits électriques, régulation.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Résoudre $y' + ay = b$ | $y_\infty = b/a$, $\tau = 1/a$, puis $y_0$ | Exemple travaillé |
| Temps pour atteindre une valeur | isoler $e^{-t/\tau}$, puis $\ln$ | Exercice 1 |
| Résoudre un second ordre | équation caractéristique, signe de $\Delta$ | Exercice 2 |
| Régler un amortissement | $\Delta = 0$ donne $c_c$ | Exercice 3 |
| Approcher une solution | méthode d'Euler, pas $h$ | Exemple travaillé |

# Ressources et liens

- [Yvan Monka — Équations différentielles (Terminale)](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9quations+diff%C3%A9rentielles)
- [YouTube — équations différentielles du second ordre, cours](https://www.youtube.com/results?search_query=%C3%A9quation+diff%C3%A9rentielle+second+ordre+coefficients+constants+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
