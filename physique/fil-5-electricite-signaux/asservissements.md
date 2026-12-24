---
id: Timmy-PHY-ELE-ASSE-001
titre: Asservissements et régulation
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, asservissement, boucle fermée, erreur statique, premier ordre, constante de temps, correcteur PID, régulation]
metiers: [Automatisme, Maintenance, Réglage machine]
ordre: 6
resume: Une machine asservie mesure ce qu'elle fait et se corrige d'elle-même à partir de l'erreur, consigne moins mesure. Ce cours calcule la rapidité d'un système du premier ordre, qui atteint ≈ 63 % de sa valeur finale en τ et ≈ 95 % en 3τ, puis l'erreur que laisse une correction proportionnelle. Il montre enfin comment le terme intégral annule cette erreur et comment régler un four ou un axe.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [moteurs électriques et chaîne d'énergie](electromecanique-moteurs.md) (BUT), [capteurs et mesure](capteurs-mesure.md) (1ère) · outils mathématiques : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : réglage des axes de machines à commande numérique, des variateurs et des fours ; c'est le dernier cours du fil 5

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R4.08 « Ingénierie des systèmes cyberphysiques » (systèmes automatisés industriels, mise en œuvre d'un système de commande) : les asservissements ne sont pas nommés dans ce programme

**À la fin de ce cours, vous saurez :**

- calculer la réponse et le temps de réponse d'un système du premier ordre (exercices 1 et 3) ;
- calculer l'erreur que laisse une correction proportionnelle (exercices 2 et 3) ;
- calculer la commande d'un régulateur, terme par terme (exercices 4 et 6) ;
- identifier un procédé sur un relevé et régler son gain (exercice 5) ;
- choisir un correcteur quand la commande est bornée (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Sous la douche, vous sentez l'eau trop froide, vous tournez le robinet, vous attendez, vous corrigez encore. Votre main est le capteur, votre cerveau compare, le robinet agit. Un asservissement fait la même chose, sans vous.

**Place dans les programmes.** Au lycée général, les systèmes asservis s'étudient en sciences de l'ingénieur, en Terminale : consigne, perturbation, erreur, correcteur proportionnel et précision. En STI2D, on étudie l'organisation d'une boucle de régulation. Les actions intégrale et dérivée viennent après le bac, comme ici.

**Deux mots proches.** On parle de **régulation** quand la consigne reste fixe, comme pour un four. On parle d'**asservissement** quand la sortie doit suivre une consigne qui varie, comme pour un axe de machine. La boucle est la même.

## Boucle ouverte, boucle fermée

<!-- zone-niveau boucle-ouverte-fermee : Terminale → BAC+2 -->
::: niveau Terminale
Une machine reçoit un ordre, la **consigne** : par exemple, faire avancer un convoyeur à 1 m/s. En **boucle ouverte**, on envoie au moteur la commande prévue pour cette vitesse et l'on suppose qu'elle est obtenue. Si la charge posée sur le convoyeur augmente, le moteur ralentit, et rien ne le signale.

En **boucle fermée**, un **capteur**, comme ceux du cours de [Première](capteurs-mesure.md), mesure la vitesse en permanence. Un **comparateur** calcule l'**erreur** $\varepsilon$ (lettre grecque « epsilon »), différence entre la consigne et la mesure. Si le capteur mesure 0,8 m/s, $\varepsilon = 1 - 0{,}8 = 0{,}2$ m/s.

Un **correcteur** transforme cette erreur en commande pour l'**actionneur** : ici, le moteur et son variateur, le boîtier électronique qui règle sa vitesse. Plus l'erreur est grande, plus la commande est forte. Une **perturbation**, comme une charge qui freine le convoyeur, fait grandir l'erreur, donc la commande : la boucle compense d'elle-même.

Le mot « boucle » désigne ici le trajet de l'information, du capteur au correcteur puis au moteur. Ce n'est pas la boucle d'un [circuit électrique](circuits-electriques-simples.md), vue en 3e.
:::

::: niveau BAC+1
En 1re année, le cours [moteurs électriques et chaîne d'énergie](electromecanique-moteurs.md) a suivi la puissance du réseau jusqu'au tambour d'un convoyeur : variateur, moteur asynchrone, réducteur. Telle quelle, cette chaîne travaille en **boucle ouverte**. Le variateur envoie au moteur la fréquence prévue pour la **consigne**, 1 m/s, et l'on suppose que cette vitesse est obtenue.

Si la charge du convoyeur augmente, le glissement du moteur grandit, la vitesse baisse, et rien ne le corrige.

En **boucle fermée**, un capteur, par exemple un codeur monté sur l'arbre, mesure la vitesse en permanence. Le **comparateur** calcule l'**erreur** $\varepsilon = \text{consigne} - \text{mesure}$, soit $1 - 0{,}8 = 0{,}2$ m/s quand le codeur lit 0,8 m/s.

Le **correcteur** transforme cette erreur en commande pour l'**actionneur**, le variateur et son moteur. Une **perturbation**, comme une charge qui freine, fait grandir l'erreur, donc la commande : la boucle compense d'elle-même.
:::

::: niveau BAC+2
En **boucle ouverte**, on envoie un ordre à l'actionneur et on suppose qu'il est exécuté. Si la charge d'un convoyeur augmente, sa vitesse baisse et personne ne le voit.

En **boucle fermée**, un capteur mesure la sortie en permanence. Le comparateur calcule l'**erreur** $\varepsilon$, l'écart entre la consigne et la mesure. Le **correcteur** transforme cette erreur en commande pour l'actionneur. Si une perturbation fait baisser la vitesse, l'erreur grandit et la commande augmente : la boucle compense d'elle-même.
:::

![Boucle d'asservissement : la consigne est comparée à la mesure ; l'erreur ε = consigne − mesure entre dans le correcteur, qui commande l'actionneur ; le procédé subit une perturbation ; le capteur renvoie la mesure au comparateur](img/asv-boucle.svg)

L'actionneur et le capteur sont des cours déjà vus du fil 5. Le **procédé** est ce que l'on pilote : un convoyeur, un four, un axe.

```mermaid
flowchart TB
    C["Consigne"] --> E["Comparateur<br/>ε = consigne − mesure"]
    E --> K["Correcteur<br/>P, I, D"]
    K --> A["Actionneur<br/>variateur, moteur"]
    A --> P["Procédé<br/>convoyeur, four"]
    P --> S["Capteur<br/>codeur, thermocouple"]
    S -->|"mesure"| E
```

::: facile
On donne un ordre à une machine : c'est la **consigne**.
Un capteur mesure ce que fait vraiment la machine.
On compare la mesure à la consigne.
L'écart entre les 2 s'appelle l'**erreur**.
La machine se corrige à partir de cette erreur.
:::

## La réponse d'un système : le premier ordre

<!-- zone-niveau premier-ordre : Terminale → BAC+2 -->
::: niveau Terminale
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. La physique-chimie de Terminale étudie deux cas semblables. Le premier est la tension d'un condensateur qui se charge dans un circuit RC (résistance et condensateur). Le second est la température d'un système au contact d'un thermostat.

Dans les deux cas, la grandeur obéit à une équation différentielle du type $y' = ay + b$, vu en mathématiques. Elle s'approche de sa valeur finale de plus en plus lentement, selon une courbe exponentielle.

Beaucoup de machines réagissent ainsi quand leur commande passe d'un coup de 0 à une valeur fixe. Ce changement brusque s'appelle un **échelon**, comme la fermeture de l'interrupteur du circuit RC.

En automatique, on écrit l'équation $\tau \, y' + y = y_\infty$, où $y_\infty$ est la valeur finale de la sortie $y$. C'est $y' = ay + b$ avec $a = -1 / \tau$ et $b = y_\infty / \tau$. Un système qui obéit à cette équation est un **système du premier ordre**.
:::

::: niveau BAC+1
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. Quand la commande passe d'un coup de 0 à une valeur fixe, on parle d'un **échelon**. Beaucoup de systèmes y répondent selon une courbe exponentielle : c'est le **premier ordre**.

La sortie $y$ obéit à une équation du type $y' = ay + b$, résolue en Terminale. En automatique, on l'écrit $\tau \, y' + y = y_\infty$ : $y_\infty$ est la valeur finale et $\tau$ une durée.

Partant de $y(0) = 0$, la solution est $y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$. La méthode générale est reprise dans le cours [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md).
:::

::: niveau BAC+2
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. On appelle **échelon** une commande qui passe d'un coup de 0 à une valeur fixe. Beaucoup de systèmes y répondent selon une courbe exponentielle : c'est le **premier ordre**, solution d'une [équation différentielle](../../mathematiques/fil-1-linearite/equations-differentielles.md) du type $\tau \, y' + y = y_\infty$.
:::

<!-- zone-niveau constante-temps : Terminale → BAC+2 -->
::: niveau Terminale
Le nombre $\tau$ (lettre grecque « tau ») est une durée, en secondes : c'est le **temps caractéristique** du système, comme $\tau = RC$ pour un condensateur. L'automatique l'appelle **constante de temps**. Plus $\tau$ est grand, plus le système est lent.

Comme $1 - e^{-1} \approx 0{,}63$, la sortie a parcouru ≈ 63 % du chemin à $t = \tau$. Comme $1 - e^{-3} \approx 0{,}95$, elle en a parcouru ≈ 95 % à $t = 3\tau$.

Prenons un axe de machine de constante de temps $\tau = 0{,}4$ s, qui part de l'arrêt pour atteindre 1 000 tr/min. Il tourne à ≈ 632 tr/min au bout de 0,4 s, et à ≈ 950 tr/min au bout de $3 \times 0{,}4 = 1{,}2$ s.

Le **temps de réponse à 5 %** est l'instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale. Il vaut ≈ $3\tau$, ici ≈ 1,2 s.
:::

::: niveau BAC+1
La **constante de temps** $\tau$, en secondes, mesure la lenteur du système. En $t = \tau$, $y(\tau) = y_\infty \left(1 - e^{-1}\right) \approx 0{,}63 \, y_\infty$ : la sortie a parcouru ≈ 63 % du chemin. En $t = 3\tau$, $1 - e^{-3} \approx 0{,}95$, soit ≈ 95 %.

Le **temps de réponse à 5 %** est l'instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale. Il vaut $\tau \ln 20 \approx 3\tau$. Sur la figure ci-dessous, $\tau = 0{,}5$ s : la sortie atteint ≈ 63 % à 0,5 s et ≈ 95 % à 1,5 s.
:::

::: niveau BAC+2
La **constante de temps** $\tau$ mesure la lenteur du système. À $t = \tau$, la sortie a parcouru ≈ 63 % du chemin ; à $t = 3\tau$, ≈ 95 %. Le **temps de réponse à 5 %**, instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale, vaut donc ≈ $3\tau$.
:::

![Réponse d'un système du premier ordre à un échelon : v(t) = 1 − e^(−t/τ) avec τ = 0,5 s ; la sortie atteint ≈ 63 % de sa valeur finale à t = τ = 0,5 s et ≈ 95 % à t = 3τ = 1,5 s ; le temps de réponse à 5 % vaut donc ≈ 3τ = 1,5 s](img/asv-reponse.svg)

::: facile
Un moteur met un peu de temps à prendre sa vitesse.
Il monte vite au début, puis de plus en plus lentement.
Le **temps de réponse** est le temps pour arriver presque au bout.
:::

## Le correcteur proportionnel, intégral et dérivé (PID)

<!-- zone-niveau correcteur-pid : Terminale → BAC+2 -->
::: niveau Terminale
Le correcteur PID (proportionnel, intégral, dérivé) est très répandu dans l'industrie. Il combine trois actions sur la même erreur $\varepsilon$ et additionne leurs effets. Prenons un four de trempe qui doit être à 850 °C, alors que le capteur mesure 842 °C depuis 60 s : $\varepsilon = 850 - 842 = 8$ °C.

- **Action proportionnelle (P).** La commande est proportionnelle à l'erreur présente. Avec un coefficient de 2 % par °C, elle vaut $2 \times 8 = 16$ % de la puissance de chauffe.
- **Action intégrale (I).** Elle suit l'erreur accumulée, c'est-à-dire l'aire sous la courbe de l'erreur : $8 \times 60 = 480$ °C·s. Avec un coefficient de 0,1 % par °C·s, elle vaut $0{,}1 \times 480 = 48$ %.
- **Action dérivée (D).** Elle suit la dérivée de l'erreur, la pente de sa courbe. Elle retient la commande quand l'erreur diminue vite. Ici, l'erreur est constante : l'action D vaut 0.

Tant qu'il reste un écart, l'aire grandit, et la commande avec elle. La commande vaut ici $16 + 48 + 0 = 64$ %.

Les trois coefficients s'appellent des **gains** et se notent $K_p$, $K_i$ et $K_d$. Le technicien les règle sur la machine, en observant la réponse. En sciences de l'ingénieur, la Terminale étudie le seul correcteur proportionnel.
:::

::: niveau BAC+1
Le correcteur PID (proportionnel, intégral, dérivé) est très répandu dans l'industrie. Il additionne trois actions sur la même erreur $\varepsilon(t)$. Elles s'appuient sur les cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) :

- l'action **proportionnelle** (P), $K_p \, \varepsilon(t)$, corrige en proportion de l'erreur présente ;
- l'action **intégrale** (I), $K_i \int_0^t \varepsilon \, \mathrm{d}t$, suit l'aire sous la courbe de $\varepsilon$ : tant qu'il reste un écart, cette aire grandit, et la commande avec elle ;
- l'action **dérivée** (D), $K_d \, \varepsilon'(t)$, réagit à la vitesse de variation de l'erreur : elle anticipe et amortit.

Sur le four, une erreur de 8 °C maintenue 60 s donne $2 \times 8 = 16$ % pour P, $0{,}1 \times 8 \times 60 = 48$ % pour I et 0 pour D, soit 64 % de commande. Le technicien règle les trois **gains** $K_p$, $K_i$ et $K_d$ sur la machine, en observant la réponse.
:::

::: niveau BAC+2
Le correcteur PID (proportionnel, intégral, dérivé) est très répandu dans l'industrie. Il combine trois actions sur la même erreur :

- l'action **proportionnelle** (P) corrige en proportion de l'erreur présente ;
- l'action **intégrale** (I) corrige l'erreur accumulée au fil du temps : tant que la mesure reste sous la consigne, elle continue d'augmenter la commande ;
- l'action **dérivée** (D) réagit à la vitesse de variation de l'erreur : elle anticipe et amortit.

Le technicien règle les trois **gains** $K_p$, $K_i$ et $K_d$ sur la machine, en observant la réponse.
:::

> **À retenir** : sans capteur, pas de boucle. Le correcteur ne regarde qu'une chose, l'erreur entre la consigne et la mesure.

::: facile
Le correcteur a 3 façons d'agir.
La première suit l'écart du moment.
La deuxième se souvient des écarts passés.
La troisième regarde si l'écart change vite.
:::

# Les formules

Dans toute cette partie, le capteur est supposé exact : la mesure est égale à la sortie. La consigne est constante et se note $c$.

## L'erreur et la correction proportionnelle

L'erreur vaut :

$$\varepsilon = \text{consigne} - \text{mesure}$$

Avec une correction proportionnelle seule, la commande vaut $u = K_p \, \varepsilon$. Le procédé a un **gain statique** $K$ : c'est la sortie obtenue, une fois stabilisée, pour une unité de commande. Si la boucle se stabilise, il reste une **erreur statique** :

$$\frac{\varepsilon}{c} = \frac{1}{1 + K_p K}$$

- $K_p$ est le gain du correcteur, en unités de commande par unité d'erreur ;
- $K$ est le gain statique du procédé, en unités de sortie par unité de commande ;
- le produit $K_p K$ n'a pas d'unité.

Par exemple, si $K_p K = 9$, l'erreur vaut $1 / 10$ de la consigne, soit 10 %.

**Ce que cela représente.**

- **Données.** Un convoyeur avance de $K = 0{,}02$ m/s par % de commande ; le correcteur a $K_p = 200$ % par m/s d'erreur.
- **Méthode.** On calcule le produit $K_p K$, puis l'erreur relative $\varepsilon / c = 1 / (1 + K_p K)$.
- **Résultat.** $K_p K = 200 \times 0{,}02 = 4$, donc $\varepsilon / c = 1 / 5 = 20$ %.
- **Interprétation.** Augmenter $K_p$ réduit l'erreur, sans jamais l'annuler : avec P seul, sans erreur, il n'y a plus de commande.

![Erreur statique d'une boucle à correction proportionnelle : ε / consigne = 1 / (1 + Kp K) ; 20 % pour Kp K = 4, 10 % pour Kp K = 9, 5 % pour Kp K = 19 ; elle diminue sans jamais s'annuler](img/asv-statique.svg)

::: demonstration L'erreur statique d'une correction proportionnelle

**Données.** Un procédé de gain statique $K > 0$, un correcteur de gain $K_p > 0$, une consigne constante $c > 0$. La boucle est stabilisée : plus rien ne varie.

**On cherche.** Le rapport $\varepsilon / c$.

**Raisonnement.** Démonstration directe : on écrit les trois relations de la boucle à l'équilibre, puis on élimine la sortie et la commande.

:::: calcul Erreur statique
- [3] À l'équilibre, le procédé donne $y = K \, u$, le correcteur $u = K_p \, \varepsilon$, et l'erreur vaut $\varepsilon = c - y$.
- [3] On remplace $y$ par $K_p K \, \varepsilon$ dans la définition de l'erreur :

  $$\varepsilon = c - K_p K \, \varepsilon$$

- [4] On ajoute $K_p K \, \varepsilon$ aux deux membres et on factorise par $\varepsilon$ :

  $$\varepsilon \left(1 + K_p K\right) = c$$

- [1] On divise par $c \left(1 + K_p K\right)$, qui n'est pas nul :

  $$\frac{\varepsilon}{c} = \frac{1}{1 + K_p K}$$

::::

**Conclusion.** Le rapport $\varepsilon / c$ n'a pas d'unité. Il n'est jamais nul, quel que soit $K_p$.

**Source.** [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, Université de Lorraine, 2020, § 3.3.1 « Précision statique »](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf) (même résultat, établi avec la transformée de Laplace)

:::

## La réponse du premier ordre

Le système part de 0 et reçoit un échelon de commande. Sa réponse s'écrit :

$$y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$$

Le temps de réponse à 5 % est l'instant où $y = 0{,}95 \, y_\infty$ ; on l'arrondit à $3\tau$ :

$$t_{5\%} = \tau \ln 20 \approx 3\tau$$

- $y_\infty$ est la valeur finale de la sortie, dans l'unité de $y$ ;
- $\tau$ est la constante de temps, en s ;
- $t$ est le temps écoulé depuis l'échelon, en s.

**Ce que cela représente.**

- **Données.** Un axe a une constante de temps $\tau = 0{,}4$ s et une vitesse finale de 1 000 tr/min.
- **Méthode.** On remplace $t$ par $\tau$ dans $y(t)$, puis on calcule $t_{5\%} \approx 3\tau$.
- **Résultat.** $y(\tau) = 1\,000 \times (1 - e^{-1}) \approx 632$ tr/min, et $t_{5\%} \approx 3 \times 0{,}4 = 1{,}2$ s.
- **Interprétation.** Doubler la vitesse finale ne change pas le temps de réponse : seul $\tau$ compte.

::: demonstration La réponse et le temps de réponse d'un premier ordre

**Données.** La sortie vérifie $\tau \, y' + y = y_\infty$, avec $\tau > 0$, $y_\infty > 0$ constante et $y(0) = 0$.

**On cherche.** L'expression de $y(t)$, puis l'instant à partir duquel $y$ reste à moins de 5 % de $y_\infty$.

**Raisonnement.** Démonstration directe : on étudie l'écart à la valeur finale, puis on résout une équation avec le logarithme.

:::: calcul Expression de la réponse
- [3] On pose $z = y - y_\infty$. Comme $y_\infty$ est constante, $z' = y'$, et l'équation devient $\tau \, z' + z = 0$ :

  $$z' = -\frac{z}{\tau}$$

- [4] On dérive le produit $z \, e^{t/\tau}$ :

  $$\left(z \, e^{t/\tau}\right)' = z' \, e^{t/\tau} + \frac{z}{\tau} \, e^{t/\tau} = 0$$

- [4] Une fonction de dérivée nulle est constante. En $t = 0$, elle vaut $z(0) = -y_\infty$, donc $z = -y_\infty \, e^{-t/\tau}$.
- [1] On revient à $y = y_\infty + z$ :

  $$y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$$

::::

:::: calcul Temps de réponse à 5 %
- [3] L'écart $y_\infty - y(t) = y_\infty \, e^{-t/\tau}$ ne fait que diminuer. Dès qu'il passe sous 5 % de $y_\infty$, il y reste. Comme 5 % valent $1/20$, on cherche l'instant où :

  $$e^{-t_{5\%}/\tau} = \frac{1}{20}$$

- [4] On prend le logarithme des deux membres. Le logarithme de $1/20$ est l'opposé de celui de 20 :

  $$-\frac{t_{5\%}}{\tau} = -\ln 20$$

- [1] On multiplie par $-\tau$. Le logarithme de 20 vaut ≈ 2,996 : on l'arrondit à 3 :

  $$t_{5\%} = \tau \ln 20 \approx 3\tau$$

::::

**Conclusion.** $y$ a l'unité de $y_\infty$ ; $\tau$ et $t_{5\%}$ sont en secondes.

**Source.** [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin, théorème 1](https://exo7.emath.fr/cours/ch_equadiff.pdf)

:::

## Un premier ordre dans une boucle

On referme la boucle sur un premier ordre, avec une correction proportionnelle. Tant que la commande n'est pas bornée, la boucle reste du premier ordre. Elle est plus rapide, mais n'atteint pas la consigne :

$$\tau_{\text{bf}} = \frac{\tau}{1 + K_p K} \qquad y_\infty = c \, \frac{K_p K}{1 + K_p K}$$

- $\tau$ est la constante de temps en boucle ouverte, en s ;
- $\tau_{\text{bf}}$ est la constante de temps en boucle fermée, en s ;
- $y_\infty$ est la valeur finale en boucle fermée, dans l'unité de la consigne $c$.

**Ce que cela représente.**

- **Données.** L'axe précédent, $\tau = 0{,}4$ s, est placé dans une boucle avec $K_p K = 4$.
- **Méthode.** On divise la constante de temps par $1 + K_p K$ : $\tau_{\text{bf}} = \tau / (1 + K_p K)$.
- **Résultat.** $\tau_{\text{bf}} = 0{,}4 / 5 = 0{,}08$ s ; le temps de réponse passe de ≈ 1,2 s à ≈ 0,24 s.
- **Interprétation.** La boucle rend l'axe plus rapide, parce qu'elle lui envoie une forte commande au départ. L'erreur statique, elle, demeure.

Une machine réelle a aussi des retards : mesure, calcul, inertie de l'actionneur. Avec un gain trop fort, la boucle réelle se met alors à osciller, ce que ce modèle simple ne montre pas.

::: demonstration La boucle fermée d'un premier ordre

**Données.** Le procédé vérifie $\tau \, y' + y = K \, u$. Le correcteur donne $u = K_p \left(c - y\right)$, avec $c$ constante, et la commande n'est pas bornée.

**On cherche.** La constante de temps et la valeur finale de la boucle fermée.

**Raisonnement.** Démonstration directe : on remplace la commande par son expression, puis on reconnaît la forme d'un premier ordre.

:::: calcul Équation de la boucle fermée
- [3] On remplace $u$ dans l'équation du procédé :

  $$\tau \, y' + y = K_p K \, c - K_p K \, y$$

- [4] On ajoute $K_p K \, y$ aux deux membres et on factorise par $y$ :

  $$\tau \, y' + \left(1 + K_p K\right) y = K_p K \, c$$

- [3] On divise par $1 + K_p K$, qui est positif :

  $$\frac{\tau}{1 + K_p K} \, y' + y = c \, \frac{K_p K}{1 + K_p K}$$

- [1] C'est la forme $\tau_{\text{bf}} \, y' + y = y_\infty$. On identifie :

  $$\tau_{\text{bf}} = \frac{\tau}{1 + K_p K} \qquad y_\infty = c \, \frac{K_p K}{1 + K_p K}$$

::::

**Conclusion.** $\tau_{\text{bf}}$ est en secondes et $y_\infty$ dans l'unité de $c$. L'écart $c - y_\infty = c / (1 + K_p K)$ est bien l'erreur statique.

**Source.** [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, Université de Lorraine, 2020, § 2.2.1 « Effet de la boucle fermée sur un système du premier ordre »](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf)

:::

## La loi du correcteur PID

La commande est la somme des trois actions :

$$u(t) = K_p \, \varepsilon(t) + K_i \int_0^t \varepsilon \, \mathrm{d}t + K_d \, \frac{\mathrm{d}\varepsilon}{\mathrm{d}t}$$

Un automate calcule la commande toutes les $T_e$ secondes. L'intégrale devient une somme de rectangles de largeur $T_e$, l'**aire cumulée** $A_k$. Pour un régulateur PI (proportionnel et intégral, sans terme D), on obtient :

$$A_k = A_{k-1} + \varepsilon_k \, T_e \qquad u_k = K_p \, \varepsilon_k + K_i \, A_k$$

- $K_i$ est le gain intégral et $K_d$ le gain dérivé ;
- $T_e$ est la période de calcul, en s ;
- $\varepsilon_k$, $A_k$ et $u_k$ sont l'erreur, l'aire cumulée et la commande au calcul numéro $k$.

**Ce que cela représente.**

- **Données.** Un four a une erreur de 8 °C stable depuis 60 s ; $K_p = 2$ %/°C, $K_i = 0{,}1$ %/(°C·s), $K_d = 0{,}5$ %/(°C/s).
- **Méthode.** On calcule chaque terme séparément, puis on les additionne : $u = P + I + D$.
- **Résultat.** $P = 2 \times 8 = 16$ %, $I = 0{,}1 \times 8 \times 60 = 48$ %, $D = 0$, donc $u = 64$ %.
- **Interprétation.** Le terme I a pris le relais du terme P : c'est lui qui annule l'erreur statique.

::: demonstration Le terme intégral annule l'erreur statique

**Données.** Une boucle avec un terme intégral, $K_i > 0$, une consigne et une perturbation constantes. On suppose la boucle stable : la sortie et la commande se stabilisent.

**On cherche.** L'erreur $\varepsilon_\infty$ qui reste à l'équilibre.

**Raisonnement.** Démonstration par l'absurde : on suppose l'erreur finale non nulle et on montre que la commande ne pourrait pas se stabiliser.

:::: calcul Commande à l'équilibre
- [3] Quand la boucle se stabilise, l'erreur tend vers $\varepsilon_\infty$ et sa dérivée vers 0. Au bout d'un moment, chaque durée $T$ ajoute donc à la commande à peu près :

  $$K_i \, \varepsilon_\infty \, T$$

- [4] Si $\varepsilon_\infty$ n'était pas nulle, ces ajouts, tous du même signe, feraient varier $u$ sans fin. C'est contraire à l'hypothèse : la commande se stabilise.
- [1] L'erreur finale est donc nulle :

  $$\varepsilon_\infty = 0$$

::::

**Conclusion.** Dans une boucle stable, le terme intégral annule l'erreur statique, quelle que soit son unité. À l'équilibre, la commande vient du seul terme intégral.

**Source.** [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, Université de Lorraine, 2020, § 3.3.1, théorème sur l'intégrateur pur](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf) (avec la transformée de Laplace)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $c$ | consigne | 850 °C pour un four de trempe |
| $\varepsilon$ | erreur, consigne moins mesure | 8 °C sur un four |
| $u$ | commande envoyée à l'actionneur, en % | 64 % de puissance de chauffe |
| $K$ | gain statique du procédé | 0,02 m/s par % pour un convoyeur |
| $K_p$ | gain proportionnel | 2 % par °C |
| $K_i$ | gain intégral | 0,1 % par °C·s |
| $K_d$ | gain dérivé | 0,5 % par °C/s |
| $y$, $y_\infty$ | sortie, et sa valeur finale | 1 000 tr/min pour un axe |
| $\tau$, $\tau_{\text{bf}}$ | constantes de temps en boucle ouverte et en boucle fermée, en s | 0,4 s puis 0,08 s pour un axe |
| $T_e$ | période de calcul de l'automate, en s | 10 s pour un four |
| $A_k$ | aire cumulée de l'erreur au calcul $k$ | 400 °C·s sur un four |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Moteurs<br/>électriques (BUT)"] --> N["Asservissements<br/>(BUT)"]
    C["Capteurs et<br/>mesure (1ère)"] --> N
    S["Signaux<br/>sinusoïdaux (Tle)"] --> M
    E["Équations<br/>différentielles (maths)"] --> N
    I["Calcul<br/>intégral (maths)"] --> N
    Q["Moindres<br/>carrés (maths)"] --> C
    click M href "electromecanique-moteurs.md"
    click C href "capteurs-mesure.md"
    click S href "signaux-sinusoidaux.md"
    click E href "../../mathematiques/fil-1-linearite/equations-differentielles.md"
    click I href "../../mathematiques/fil-1-linearite/calcul-integral.md"
    click Q href "../../mathematiques/fil-5-algorithmique/moindres-carres.md"
```

Ce cours referme le fil 5. L'actionneur est le [moteur](electromecanique-moteurs.md) du cours précédent, alimenté par les [signaux sinusoïdaux](signaux-sinusoidaux.md) du réseau. Le capteur est celui du cours de [Première](capteurs-mesure.md), étalonné par la méthode des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md).

La réponse d'un système vient des [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md). Les actions I et D sont l'[intégrale](../../mathematiques/fil-1-linearite/calcul-integral.md) et la [dérivée](../../mathematiques/fil-1-linearite/derivees-differentielles.md) de l'erreur.

Une boucle ne vaut que par son capteur : si la mesure est fausse, le correcteur conduit avec précision la machine vers une valeur fausse.

# Exemple travaillé

**Le four de trempe est régulé à 850 °C par un correcteur PID.** Le thermocouple mesure 842 °C depuis 60 s : l'erreur est restée stable. Les gains valent $K_p = 2$ %/°C, $K_i = 0{,}1$ %/(°C·s) et $K_d = 0{,}5$ %/(°C/s). On cherche la commande de chauffe, en supposant le terme intégral nul il y a 60 s.

**Étape 1, l'erreur.**

$$\varepsilon = 850 - 842 = 8 \text{ °C}$$

**Étape 2, le terme P.**

$$K_p \, \varepsilon = 2 \times 8 = 16 \text{ \%}$$

**Étape 3, le terme I.** L'erreur vaut 8 °C depuis 60 s : l'aire sous la courbe de l'erreur vaut $8 \times 60 = 480$ °C·s.

$$K_i \int_0^{60} \varepsilon \, \mathrm{d}t = 0{,}1 \times 480 = 48 \text{ \%}$$

**Étape 4, le terme D.** L'erreur est stable, sa dérivée est nulle : le terme D vaut 0.

**Étape 5, la commande.**

$$u = 16 + 48 + 0 = 64 \text{ \%}$$

**Étape 6, contrôler.** La commande reste entre 0 et 100 % : les résistances peuvent la fournir. Sans le terme I, elle resterait à 16 %. C'est trop peu : ce four a besoin de 40 % pour tenir 850 °C (exercice 6).

![Erreur du four maintenue à 8 °C pendant 60 s : terme P = 2 × 8 = 16 % ; aire sous ε, 8 × 60 = 480 °C·s, donc terme I = 0,1 × 480 = 48 % ; pente nulle, terme D = 0 ; commande 64 %](img/asv-graphe-ex.svg)

**Sur le graphe.**

- **La droite rouge.** L'erreur reste à 8 °C : sa pente est nulle, le terme D aussi.
- **L'aire orange.** C'est l'intégrale de l'erreur, 480 °C·s : elle grossit tant que l'erreur dure.
- **Interprétation.** Le terme P regarde la hauteur de la courbe, le terme I son aire, le terme D sa pente.

# Pièges classiques

> **Piège classique** : croire qu'un variateur est un asservissement. **Copie fautive :** « le variateur envoie 50 Hz, donc la vitesse est asservie ». **Diagnostic :** sans capteur, il travaille en boucle ouverte ; si la charge freine le moteur, rien ne corrige. **Correction :** on ajoute un codeur et un correcteur.

> **Piège n°2** : inverser le signe du retour. **Copie fautive :** « $\varepsilon = \text{consigne} + \text{mesure}$ ». **Diagnostic :** chaque écart est amplifié, et la machine s'emballe. **Correction :** la mesure se retranche de la consigne ; on vérifie le sens du retour avant de régler les gains.

> **Piège n°3** : augmenter tous les gains pour corriger plus fort. **Copie fautive :** « la réponse est molle, je double $K_p$, $K_i$ et $K_d$ ». **Diagnostic :** trop de P fait osciller, trop de I fait dépasser, trop de D suit le bruit du capteur. **Correction :** on règle les gains un par un.

> **Piège n°4** : confondre la constante de temps et le temps de réponse. **Copie fautive :** « $\tau = 0{,}4$ s, donc l'axe a atteint sa vitesse à 0,4 s ». **Diagnostic :** en $\tau$, il n'a fait que 63 % du chemin. **Correction :** on compte $3\tau = 1{,}2$ s pour 95 %.

> **Piège n°5** : oublier que la commande est bornée. **Copie fautive :** « $K_p = 2$ %/°C et 800 °C d'erreur : $u = 1\,600$ % ». **Diagnostic :** aucune résistance ne donne plus de 100 %. **Correction :** $u = 100$ %, et la formule de $\tau_{\text{bf}}$ ne s'applique pas pendant la chauffe à fond.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La montée en vitesse d'une broche

**Difficulté : 1/5**

Une broche de tour, du premier ordre, part de l'arrêt et doit atteindre 3 000 tr/min. Sa constante de temps vaut $\tau = 0{,}2$ s.

1. Calculer sa vitesse au bout de 0,2 s et l'écart avec la vitesse finale à cet instant.
2. Calculer sa vitesse au bout de 0,6 s.
3. Calculer son temps de réponse à 5 %.

**Solution**

1. **En $\tau$.** $y(0{,}2) = 3\,000 \times (1 - e^{-1}) \approx 1\,896$ tr/min. L'écart vaut $3\,000 - 1\,896 = 1\,104$ tr/min.

2. **En $3\tau$.** $y(0{,}6) = 3\,000 \times (1 - e^{-3}) \approx 2\,851$ tr/min, soit ≈ 95 % de la vitesse finale.

3. **Temps de réponse.** $t_{5\%} = 0{,}2 \times \ln 20 \approx 0{,}6$ s.

```python run
from math import exp, log

FINAL_RPM = 3000
TAU_S = 0.2


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


for time in (TAU_S, 3 * TAU_S):
    speed = FINAL_RPM * (1 - exp(-time / TAU_S))
    gap = FINAL_RPM - speed
    print(f"t = {fr(time, 1)} s : {fr(speed)} tr/min, écart {fr(gap)} tr/min")
print(f"temps de réponse à 5 % : {fr(TAU_S * log(20), 1)} s")
```

![Exercice 1 : montée en vitesse de la broche, y(t) = 3 000 (1 − e^(−t / 0,2)) ; 1 896 tr/min à 0,2 s et 2 851 tr/min à 0,6 s ; la bande des 5 % commence à 2 850 tr/min](img/asv-broche.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse monte vite au début, puis de plus en plus lentement vers 3 000 tr/min.
- **Les deux points.** À 0,2 s, la broche a fait 63 % du chemin ; à 0,6 s, 95 %.
- **Interprétation.** La tangente à l'origine coupe la droite des 3 000 tr/min en $t = \tau$ : c'est ainsi qu'on lit $\tau$ sur un relevé.

## Exercice 2 — L'erreur statique d'un convoyeur

**Difficulté : 2/5**

Un convoyeur doit avancer à $c = 1$ m/s. Son variateur et son moteur forment un procédé de gain statique $K = 0{,}02$ m/s par % de commande. La boucle est corrigée en proportionnel. On étudie la vitesse une fois stabilisée.

1. Avec $K_p = 200$ % par m/s, calculer la vitesse atteinte et l'erreur statique.
2. Quelle valeur de $K_p$ faut-il pour une erreur de 5 % au plus ?
3. Vérifier la commande et la vitesse obtenues dans ce second cas.

**Solution**

1. **Erreur et vitesse.** $K_p K = 200 \times 0{,}02 = 4$. L'erreur relative vaut $1 / 5 = 20$ %, soit 0,2 m/s : la vitesse atteint $1 - 0{,}2 = 0{,}8$ m/s.

2. **Gain.** Il faut $1 + K_p K \ge 20$, soit $K_p K \ge 19$ et $K_p \ge 19 / 0{,}02 = 950$ % par m/s. La démonstration ci-dessous détaille l'inégalité.

3. **Contrôle.** Avec $K_p = 950$ : $\varepsilon = 0{,}05$ m/s, $u = 950 \times 0{,}05 = 47{,}5$ %, et $y = 0{,}02 \times 47{,}5 = 0{,}95$ m/s. C'est bien $1 - 0{,}05$.

::: demonstration

**Données.** Un procédé de gain statique $K = 0{,}02$ m/s par % ; une erreur relative de 0,05 au plus.

**On cherche.** Le plus petit gain $K_p$ qui convient.

**Raisonnement.** Démonstration directe : on part de la formule de l'erreur statique, puis on isole $K_p$ dans l'inégalité.

:::: calcul Gain proportionnel nécessaire
- [3] On impose :

  $$\frac{1}{1 + K_p K} \le 0{,}05$$

- [4] Les deux membres sont strictement positifs. La fonction inverse est décroissante sur $]0\,;\,+\infty[$ : le sens de l'inégalité change quand on prend les inverses.
- [2] Donc $1 + K_p K \ge 20$, soit $K_p K \ge 19$.
- [4] On divise par $K$, qui est positif : le sens ne change pas, et $K_p \ge 19 / 0{,}02$.
- [1] Il faut $K_p \ge 950$ % par m/s.

::::

**Conclusion.** Le plus petit gain qui convient est 950 % par m/s.

:::

```python run
GAIN = 0.02        # gain du procédé, en m/s par %
SETPOINT = 1.0     # consigne, en m/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for kp in (200, 950):
    error = SETPOINT / (1 + kp * GAIN)
    command = kp * error
    speed = GAIN * command
    print(f"Kp = {kp} : {fr(speed)} m/s, erreur {fr(100 * error, 0)} %, "
          f"commande {fr(command, 1)} %")
print(f"Kp minimal pour 5 % : {fr((1 / 0.05 - 1) / GAIN, 0)} % par m/s")
```

![Convoyeur en correction proportionnelle, K = 0,02 m/s par % : avec Kp = 200, Kp K = 4 et la vitesse atteint 0,8 m/s, erreur 20 % ; avec Kp = 950, Kp K = 19 et la vitesse atteint 0,95 m/s, erreur 5 %](img/asv-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la vitesse atteinte en fonction de $K_p$ : elle monte vers 1 m/s sans l'atteindre.
- **Les tirets verts.** La consigne, 1 m/s.
- **Interprétation.** Multiplier $K_p$ par près de 5 ne fait que diviser l'erreur par 4 ; pour l'annuler, il faut le terme intégral.

## Exercice 3 — Boucle ouverte contre boucle fermée

**Difficulté : 3/5**

Un axe de machine, du premier ordre, a une constante de temps $\tau = 0{,}4$ s. En boucle ouverte, sa commande est réglée pour qu'il atteigne 1 000 tr/min. On le place dans une boucle fermée de consigne $c = 1\,000$ tr/min, avec un correcteur proportionnel et $K_p K = 4$. On suppose que le variateur peut fournir toute la commande demandée.

1. Calculer le temps de réponse à 5 % en boucle ouverte.
2. Calculer la constante de temps, la vitesse finale et le temps de réponse en boucle fermée.
3. Au démarrage, par combien la commande est-elle multipliée par rapport à la boucle ouverte ?
4. Comparer les deux réglages.

**Solution**

1. **Boucle ouverte.** $t_{5\%} \approx 3\tau = 3 \times 0{,}4 = 1{,}2$ s : l'axe atteint ≈ 950 tr/min en ≈ 1,2 s.

2. **Boucle fermée.** $\tau_{\text{bf}} = 0{,}4 / 5 = 0{,}08$ s et $y_\infty = 1\,000 \times 4 / 5 = 800$ tr/min. Le temps de réponse vaut ≈ $3 \times 0{,}08 = 0{,}24$ s : l'axe est alors à $0{,}95 \times 800 = 760$ tr/min.

3. **Commande au démarrage.** En boucle ouverte, la commande $u_0$ vérifie $K \, u_0 = c$. En boucle fermée, l'axe est à l'arrêt, donc $\varepsilon = c$ et $K \, u = K_p K \, c = 4 \, c$. La commande est 4 fois plus forte.

4. **Comparaison.** La boucle fermée est 5 fois plus rapide, si le variateur a la réserve nécessaire. Avec une correction P seule, elle s'arrête 20 % sous la consigne.

```python run
from math import exp

TAU_S = 0.4
SETPOINT_RPM = 1000
LOOP_GAIN = 4            # Kp K, sans unité


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


closed_tau = TAU_S / (1 + LOOP_GAIN)
final = SETPOINT_RPM * LOOP_GAIN / (1 + LOOP_GAIN)
share = 1 - exp(-3)      # part du chemin parcourue en 3 tau
print(f"ouverte : {fr(3 * TAU_S)} s, {fr(SETPOINT_RPM * share, 0)} tr/min")
print(f"fermée : tau = {fr(closed_tau)} s, finale {fr(final, 0)} tr/min")
print(f"fermée : {fr(3 * closed_tau)} s, {fr(final * share, 0)} tr/min")
```

![Axe en boucle ouverte, τ = 0,4 s : ≈ 950 tr/min atteints à 3τ = 1,2 s ; en boucle fermée avec Kp K = 4, τ = 0,08 s : la vitesse finale vaut 800 tr/min, atteinte à ≈ 95 % en 0,24 s](img/asv-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe bleue.** La boucle ouverte monte lentement vers 1 000 tr/min.
- **La courbe orange.** Au départ, la boucle fermée monte 4 fois plus vite, car sa commande est 4 fois plus forte. Elle plafonne à 800 tr/min.
- **Interprétation.** La boucle fermée gagne en rapidité ; pour gagner aussi en précision, on ajoute le terme intégral.

## Exercice 4 — Les trois termes d'un PID d'axe

**Difficulté : 3/5**

L'axe X d'une fraiseuse est asservi en position par un PID de gains $K_p = 40$ %/mm, $K_i = 20$ %/(mm·s) et $K_d = 5$ %/(mm/s). À un instant donné, l'erreur vaut 0,5 mm, l'intégrale de l'erreur vaut 0,3 mm·s et l'erreur diminue de 2 mm/s.

1. Calculer chacun des trois termes, puis la commande.
2. Expliquer le signe du terme dérivé.
3. La règle de mesure a un bruit : d'une milliseconde à la suivante, la mesure peut sauter de 0,01 mm. De combien ce saut fait-il varier le terme dérivé ?

**Solution**

1. **Termes.** On applique la loi du PID, avec $\varepsilon' = -2$ mm/s :

   $$u = 40 \times 0{,}5 + 20 \times 0{,}3 + 5 \times (-2) = 20 + 6 - 10 = 16 \text{ \%}$$

2. **Signe de D.** L'erreur diminue vite, donc sa dérivée est négative. Le terme D retire de la commande : il freine l'axe avant l'arrivée sur la cote, ce qui limite le dépassement.

3. **Bruit.** Le saut de mesure donne une variation d'erreur de $0{,}01 / 0{,}001 = 10$ mm/s, soit $5 \times 10 = 50$ % de commande. Le terme D amplifie le bruit : il faut filtrer la mesure, c'est-à-dire lisser ses variations rapides.

```python run
KP = 40          # %/mm
KI = 20          # %/(mm·s)
KD = 5           # %/(mm/s)
ERROR_MM = 0.5
ERROR_INTEGRAL = 0.3      # mm·s
ERROR_RATE = -2           # mm/s
NOISE_MM = 0.01
SAMPLE_S = 0.001


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


terms = {"P": KP * ERROR_MM, "I": KI * ERROR_INTEGRAL, "D": KD * ERROR_RATE}
for name, value in terms.items():
    print(f"terme {name} : {fr(value)} %")
print(f"commande : {fr(sum(terms.values()))} %")
noise_rate = NOISE_MM / SAMPLE_S
print(f"bruit : {fr(noise_rate)} mm/s, terme D {fr(KD * noise_rate)} %")
```

![Exercice 4 : barres des trois termes du PID ; P = 20 %, I = 6 %, D = −10 % ; la commande totale vaut 16 % ; le bruit de mesure ajouterait 50 % au terme D](img/asv-pid-axe.svg)

**Sur le graphe.**

- **Les barres.** P et I poussent l'axe vers la cote, D le retient.
- **La barre de la commande.** Elle vaut la somme des trois termes, 16 %.
- **Interprétation.** La barre grise du bruit, 50 %, est plus haute que la commande elle-même : sans filtre, le terme D ferait trembler l'axe.

## Exercice 5 — Identifier une étuve, puis régler sa boucle

**Difficulté : 4/5**

On identifie l'étuve de cuisson de peinture d'un atelier, qui se comporte comme un premier ordre. Commandée à 50 % en boucle ouverte, elle finit par chauffer de 160 °C au-dessus de l'ambiante. Elle a pris 80 °C au bout de 10 min.

On la règle ensuite en boucle fermée, avec un correcteur proportionnel. La consigne est $c = 90$ °C au-dessus de l'ambiante. On veut un temps de réponse à 5 % de 10 min au plus. La commande est bornée entre 0 et 100 %.

1. Calculer le gain statique $K$ de l'étuve, en °C par %, et sa constante de temps $\tau$.
2. Calculer la constante de temps en boucle fermée à viser, puis le plus petit gain $K_p$ qui convient.
3. Avec $K_p = 1{,}04$ %/°C, vérifier que la commande ne dépasse pas 100 % au démarrage.
4. Calculer l'erreur statique. Conclure.

**Solution**

1. **Identification.** $K = 160 / 50 = 3{,}2$ °C/%. La moitié de la valeur finale est atteinte en 600 s, donc $\tau = 600 / \ln 2 \approx 866$ s.

2. **Réglage.** Il faut $\tau_{\text{bf}} \le 600 / \ln 20 \approx 200$ s. On en tire $1 + K_p K \ge \ln 20 / \ln 2 \approx 4{,}322$, puis $K_p \ge 3{,}322 / 3{,}2 \approx 1{,}038$ %/°C. On arrondit par excès : $K_p = 1{,}04$ %/°C.

3. **Commande au démarrage.** L'erreur vaut alors toute la consigne : $u = 1{,}04 \times 90 = 93{,}6$ %. La commande reste sous 100 %, donc les formules de la boucle fermée s'appliquent.

4. **Erreur.** $K_p K = 1{,}04 \times 3{,}2 \approx 3{,}33$, donc $\varepsilon / c \approx 1 / 4{,}33 \approx 23$ %, soit $90 / 4{,}33 \approx 21$ °C. L'étuve est assez rapide, mais elle se stabilise à ≈ 69 °C au lieu de 90 °C. Il faut un terme intégral.

::: demonstration

**Données.** Une réponse de premier ordre atteint la moitié de sa valeur finale en $t_1$. Le temps de réponse à 5 % en boucle fermée ne doit pas dépasser $t_{\max}$.

**On cherche.** La constante de temps $\tau$, puis la condition sur $K_p$.

**Raisonnement.** Démonstration directe : on résout la réponse du premier ordre en $t_1$, puis on retourne la formule de la boucle fermée.

:::: calcul Constante de temps
- [3] En $t_1$, la réponse vaut la moitié de sa valeur finale :

  $$1 - e^{-t_1 / \tau} = \frac{1}{2}$$

- [4] On isole l'exponentielle, puis on prend le logarithme, avec $\ln (1/2) = -\ln 2$ :

  $$-\frac{t_1}{\tau} = -\ln 2$$

- [1] On isole $\tau$ :

  $$\tau = \frac{t_1}{\ln 2}$$

::::

:::: calcul Gain minimal
- [3] Le temps de réponse vaut $\tau_{\text{bf}} \ln 20$, avec $\tau_{\text{bf}} = \tau / (1 + K_p K)$. On impose :

  $$\frac{\tau \ln 20}{1 + K_p K} \le t_{\max}$$

- [4] On multiplie par $1 + K_p K$ et on divise par $t_{\max}$, tous deux positifs :

  $$1 + K_p K \ge \frac{\tau \ln 20}{t_{\max}}$$

- [1] Ici, $t_1 = t_{\max} = 600$ s et $\tau = t_1 / \ln 2$. Les 600 s se simplifient :

  $$1 + K_p K \ge \frac{\ln 20}{\ln 2} \approx 4{,}322$$

::::

**Conclusion.** $\tau \approx 866$ s et $K_p \ge 1{,}038$ %/°C.

:::

```python run
from math import log

COMMAND_PCT = 50
FINAL_RISE_C = 160
RISE_AT_T1_C = 80
T1_S = 600
MAX_RESPONSE_S = 600
KP = 1.04                # %/°C
SETPOINT_C = 90          # au-dessus de l'ambiante


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


gain = FINAL_RISE_C / COMMAND_PCT
tau = -T1_S / log(1 - RISE_AT_T1_C / FINAL_RISE_C)
print(f"K = {fr(gain, 1)} °C/% ; tau = {fr(tau, 0)} s")
kp_min = (tau * log(20) / MAX_RESPONSE_S - 1) / gain
print(f"Kp minimal : {fr(kp_min, 3)} %/°C")
print(f"commande au démarrage : {fr(KP * SETPOINT_C, 1)} %")
loop = KP * gain
error = SETPOINT_C / (1 + loop)
print(f"Kp K = {fr(loop)} ; erreur {fr(100 / (1 + loop), 0)} %, "
      f"soit {fr(error, 0)} °C")
print(f"élévation finale : {fr(SETPOINT_C - error, 0)} °C")
print(f"temps de réponse : {fr(tau / (1 + loop) * log(20), 0)} s")
```

![Exercice 5 : réponse de l'étuve en boucle ouverte à 50 %, élévation qui tend vers 160 °C avec 80 °C à 600 s ; en boucle fermée avec Kp = 1,04 %/°C et une consigne de 90 °C, élévation qui tend vers ≈ 69 °C et qui atteint 95 % de sa valeur finale vers 600 s ; erreur statique ≈ 21 °C](img/asv-etuve.svg)

**Sur le graphe.**

- **La courbe bleue.** En boucle ouverte, l'étuve a pris la moitié de son élévation finale à 600 s : c'est ce relevé qui donne $\tau$.
- **La courbe orange.** En boucle fermée, l'étuve entre dans la bande des 5 % vers 600 s, mais plafonne vers 69 °C.
- **Interprétation.** L'écart d'environ 21 °C avec la consigne de 90 °C est l'erreur statique de la correction proportionnelle.

## Exercice 6 — Le régulateur PI d'un four

**Difficulté : 4/5**

Le four de trempe est régulé à 850 °C par un régulateur PI (proportionnel et intégral) qui calcule sa commande toutes les $T_e = 10$ s. Ses gains valent $K_p = 2$ %/°C et $K_i = 0{,}1$ %/(°C·s). L'aire cumulée part de 0. Le thermocouple mesure successivement 830, 838, 844 et 848 °C aux instants 0, 10, 20 et 30 s.

![Four de trempe régulé : un thermocouple mesure la température de l'enceinte ; le régulateur PI compare la mesure à la consigne de 850 °C toutes les 10 s et règle la puissance envoyée aux résistances](img/asv-montage.svg)

1. Calculer l'erreur à chaque instant.
2. Calculer l'aire cumulée $A_k = A_{k-1} + \varepsilon_k \, T_e$, puis la commande $u_k$, à chaque instant.
3. Pour se maintenir à 850 °C, le four a besoin de 40 % de puissance. On admet que ce besoin est le même à 20 °C près. Avec un correcteur P seul, quelle erreur resterait-il ?
4. Et avec le PI, si la boucle est stable ?

**Solution**

1. **Erreurs.** $850 - 830 = 20$ °C, puis $850 - 838 = 12$, $850 - 844 = 6$ et $850 - 848 = 2$ °C.

2. **Aires et commandes.** On ajoute un rectangle à chaque calcul, puis on applique $u_k = K_p \, \varepsilon_k + K_i \, A_k$ :

   | $t$ | $\varepsilon_k$ | $A_k$ | terme P | terme I | $u_k$ |
   |---|---|---|---|---|---|
   | 0 s | 20 °C | $0 + 200 = 200$ °C·s | 40 % | 20 % | 60 % |
   | 10 s | 12 °C | $200 + 120 = 320$ °C·s | 24 % | 32 % | 56 % |
   | 20 s | 6 °C | $320 + 60 = 380$ °C·s | 12 % | 38 % | 50 % |
   | 30 s | 2 °C | $380 + 20 = 400$ °C·s | 4 % | 40 % | 44 % |

3. **P seul.** Il faut une erreur pour produire 40 % : $2 \times \varepsilon = 40$, soit $\varepsilon = 20$ °C. Le four resterait à 830 °C.

4. **PI.** À l'équilibre, $A_k$ ne varie plus : $\varepsilon_k \, T_e = 0$, donc l'erreur est nulle. Le terme I fournit à lui seul les 40 %, avec une aire cumulée de $40 / 0{,}1 = 400$ °C·s.

```python run
SETPOINT_C = 850
KP = 2                   # %/°C
KI = 0.1                 # %/(°C·s)
PERIOD_S = 10
HOLDING_PCT = 40         # puissance pour tenir 850 °C

area = 0
for k, measure in enumerate([830, 838, 844, 848]):
    error = SETPOINT_C - measure
    area += error * PERIOD_S
    p_term, i_term = KP * error, KI * area
    print(f"t = {k * PERIOD_S} s : erreur {error} °C, aire {area} °C·s, "
          f"P {p_term} %, I {i_term:.0f} %, u = {p_term + i_term:.0f} %")
print(f"P seul : erreur statique {HOLDING_PCT / KP:.0f} °C")
```

![Commande du four aux instants 0, 10, 20 et 30 s : erreurs 20, 12, 6 et 2 °C ; terme P 40, 24, 12 et 4 % ; terme I 20, 32, 38 et 40 % ; commande totale 60, 56, 50 et 44 % ; le terme I prend le relais du terme P](img/asv-graphe-ex3.svg)

**Sur le schéma.**

- **Les parts bleues.** Le terme P suit l'erreur : 40, 24, 12, puis 4 %.
- **Les parts orange.** Le terme I accumule l'erreur : 20, 32, 38, puis 40 %.
- **La suite.** À 30 s, l'aire atteint déjà 400 °C·s, et il reste 2 °C à gagner. La température dépassera donc un peu 850 °C : l'erreur, devenue négative, ramènera l'aire à 400 °C·s.
- **Interprétation.** Une fois le four stabilisé, l'erreur est nulle mais la commande reste à 40 % : c'est le terme intégral qui la porte.

## Exercice 7 — Régler la chauffe d'un four de recuit (exercice pivot : correcteur P ou PI)

**Difficulté : 5/5**

Un four de recuit chauffe des pièces d'acier pour les adoucir. Il se comporte comme un premier ordre. Son gain statique vaut $K = 12$ °C par % de commande, au-dessus de l'ambiante de 20 °C. Sa constante de temps vaut $\tau = 1\,200$ s.

La commande des résistances est bornée entre 0 et 100 %. La consigne est 820 °C, soit une élévation $c = 800$ °C. Le cahier des charges demande :

- une erreur finale de 8 °C au plus ;
- une mise en température à 95 % en moins de 25 min ;
- une commande qui ne tremble pas : le bruit du thermocouple, ±1 °C, ne doit pas la faire varier de plus de ±5 %.

![Exercice 7 : boucle de régulation du four de recuit ; la consigne de 820 °C est comparée à la mesure du thermocouple, le correcteur calcule la commande, bornée entre 0 et 100 %, qui alimente les résistances du four](img/asv-revenu.svg)

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : pour $0 < a < 1$, $e^{-t/\tau} = a$ équivaut à $t = -\tau \ln a = \tau \ln (1/a)$.

**Rappel.** [Équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) : la solution de $\tau \, y' + y = K u$ avec $y(0) = 0$ et $u$ constant est $y(t) = K u \left(1 - e^{-t/\tau}\right)$.

1. En boucle ouverte, quelle commande faut-il, et quel est le temps de réponse à 5 % ? Le cahier des charges est-il tenu ?
2. Avec un correcteur P, quel gain $K_p$ faut-il pour l'erreur de 8 °C ? Le bruit du thermocouple reste-t-il acceptable ?
3. Quand la commande est bloquée à 100 %, les résistances chauffent à fond. Calculer la durée minimale pour atteindre 95 % de l'élévation, soit 760 °C au-dessus de l'ambiante.
4. On propose un correcteur PI de gain $K_p = 2$ %/°C, dont le terme intégral reste à 0 tant que la commande est bornée. Pour quelle élévation la commande quitte-t-elle la borne ? Les trois exigences sont-elles tenues ? Conclure.

**Solution**

1. **Boucle ouverte.** $u = 800 / 12 \approx 66{,}7$ % ; $t_{5\%} = 1\,200 \ln 20 \approx 3\,595$ s, soit ≈ 60 min : trop lent.

2. **Correcteur P.** $1 + K_p K \ge 800 / 8 = 100$, donc $K_p \ge 99 / 12 = 8{,}25$ %/°C. Le bruit de ±1 °C fait varier la commande de ±8,25 %. C'est plus que ±5 % : refusé.

3. **Chauffe à fond.** À 100 %, $y(t) = 1\,200 \, (1 - e^{-t/1\,200})$. On atteint 760 °C pour $t = 1\,200 \ln (1\,200 / 440) \approx 1\,204$ s, soit ≈ 20 min, sous les 25 min.

4. **Correcteur PI.** La borne est quittée quand $2 \times \varepsilon = 100$, donc $\varepsilon = 50$ °C et $y = 750$ °C, vers 1 177 s. Les 10 °C restants demandent au plus 39 s. Le four atteint donc 760 °C entre 1 204 et 1 216 s, soit ≈ 20 min.

   Avec des gains positifs, un premier ordre corrigé par un PI donne une boucle stable : c'est une équation du [second ordre](../../mathematiques/fil-1-linearite/equations-differentielles.md) à coefficients positifs. Le terme intégral annule donc l'erreur finale. Le bruit ne fait varier le terme P que de ±2 %. Les trois exigences sont tenues.

**Décision : correcteur PI avec $K_p = 2$ %/°C ; erreur finale nulle, mise en température en ≈ 20 min, commande stable à ±2 %.**

::: demonstration

**Données.** Un procédé du premier ordre, de gain $K$ et de constante de temps $\tau$ ; une élévation visée $c$ ; une commande bornée à $u_{\max}$ ; un correcteur de gain $K_p$.

**On cherche.** La durée pour atteindre $0{,}95 \, c$ avec le correcteur PI.

**Raisonnement.** Raisonnement par disjonction de cas : on étudie d'abord la chauffe à fond, puis la fin de la montée, une fois la commande sortie de sa borne.

:::: calcul Premier cas, la chauffe à fond
- [3] Tant que la commande est bornée, la sortie suit la réponse à l'échelon $u_{\max}$ :

  $$y(t) = K u_{\max} \left(1 - e^{-t/\tau}\right)$$

- [4] On cherche l'instant où $y$ atteint une valeur $y_1$. On isole l'exponentielle :

  $$e^{-t/\tau} = \frac{K u_{\max} - y_1}{K u_{\max}}$$

- [3] On prend le logarithme, puis on multiplie par $-\tau$ :

  $$t = \tau \ln \frac{K u_{\max}}{K u_{\max} - y_1}$$

- [4] La commande quitte sa borne quand $K_p \, (c - y_1) = u_{\max}$, donc pour $y_1 = c - u_{\max} / K_p$.
- [2] Avec les valeurs, $y_1 = 800 - 100 / 2 = 750$ °C et $t = 1\,200 \ln (1\,200 / 450) \approx 1\,177$ s.
- [1] À pleine puissance jusqu'à 760 °C, il faudrait $1\,200 \ln (1\,200 / 440) \approx 1\,204$ s. C'est la durée minimale.

::::

:::: calcul Second cas, la fin de la montée
- [3] Le terme intégral ne fait qu'ajouter de la chauffe tant que l'erreur est positive. La montée est donc au moins aussi rapide qu'avec le terme P seul.
- [3] Avec P seul, $K_p K = 24$ : la constante de temps vaut $\tau_{\text{bf}} = 1\,200 / 25 = 48$ s, et la valeur finale $800 \times 24 / 25 = 768$ °C.
- [4] L'écart à 768 °C passe de 18 °C à 8 °C, en suivant une exponentielle de constante 48 s :

  $$18 \, e^{-t/48} = 8 \qquad t = 48 \ln \frac{18}{8} \approx 39 \text{ s}$$

- [1] Le four atteint 760 °C au plus tard à $1\,177 + 39 = 1\,216$ s.

::::

**Conclusion.** Avec le correcteur PI, la mise en température dure entre 1 204 et 1 216 s, soit environ 20 min, moins que les 1 500 s demandées.

:::

**Pourquoi bloquer le terme intégral ?** Pendant la chauffe à fond, l'erreur est grande. Sans blocage, l'aire cumulée deviendrait énorme, et le four dépasserait nettement la consigne avant de redescendre. Les régulateurs industriels proposent cette protection, appelée **anti-saturation** de l'intégrale (*anti-windup* en anglais).

```python run
from math import exp, log

GAIN = 12                # °C par %
TAU_S = 1200
RISE_C = 800
MAX_ERROR_C = 8
NOISE_C = 1
KP_PI = 2                # %/°C
MAX_COMMAND = 100


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


def full_power_time(rise):
    limit = GAIN * MAX_COMMAND
    return TAU_S * log(limit / (limit - rise))


print(f"boucle ouverte : u = {fr(RISE_C / GAIN, 1)} %, "
      f"{fr(TAU_S * log(20))} s")
kp_p = (RISE_C / MAX_ERROR_C - 1) / GAIN
print(f"P seul : Kp = {fr(kp_p, 2)} %/°C, bruit ±{fr(kp_p * NOISE_C, 2)} %")
target = 0.95 * RISE_C
fastest = full_power_time(target)
print(f"chauffe à fond : {fr(target)} °C en {fr(fastest)} s")

release = RISE_C - MAX_COMMAND / KP_PI
start = full_power_time(release)
closed_tau = TAU_S / (1 + KP_PI * GAIN)
final_p = RISE_C * KP_PI * GAIN / (1 + KP_PI * GAIN)
extra = closed_tau * log((final_p - release) / (final_p - target))
print(f"PI : borne quittée à {fr(release)} °C, vers {fr(start)} s")
print(f"PI : {fr(target)} °C au plus tard à {fr(start + extra)} s")
print(f"PI : bruit ±{fr(KP_PI * NOISE_C)} %")
check = GAIN * MAX_COMMAND * (1 - exp(-fastest / TAU_S))
print(f"contrôle : à {fr(fastest)} s, à fond, {fr(check)} °C")
```

![Exercice 7 : élévation de température du four ; en boucle ouverte à 66,7 %, la courbe tend vers 800 °C et n'atteint 760 °C qu'à ≈ 3 595 s ; à pleine puissance, la courbe tend vers 1 200 °C et atteint 760 °C à ≈ 1 204 s, avant la limite de 1 500 s](img/asv-revenu-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** En boucle ouverte, le four met environ 60 min à entrer dans la bande des 5 %.
- **La courbe rouge.** À pleine puissance, il atteint 760 °C vers 1 204 s : le correcteur PI fait presque aussi bien.
- **Interprétation.** La commande bornée fixe la durée de la mise en température. Le choix entre P et PI se fait sur l'erreur finale et sur le bruit : seul le PI tient les deux.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une cuve doit être à 60 °C, le capteur lit 57 °C. Le correcteur proportionnel a un gain de 4 % par °C. Calculez la commande.
2. Dans une boucle corrigée en proportionnel, le produit des deux gains vaut 9. Quelle erreur statique reste-t-il, en % de la consigne ?
3. Un système du premier ordre a une constante de temps de 2 s. Estimez son temps de réponse à 5 %.
4. Lina affirme : « Avec un gain proportionnel assez grand, l'erreur statique devient nulle. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours sur les capteurs. Un convertisseur de 10 bits lit une température de 0 à 1 000 °C. Quelle est sa résolution ?

**Solution**

1. **12 %.** L'erreur vaut 3 °C, et 4 fois 3 font 12. À revoir : [L'erreur et la correction proportionnelle](#l-erreur-et-la-correction-proportionnelle).
2. **10 %.** On divise 1 par 1 plus 9. À revoir : [L'erreur et la correction proportionnelle](#l-erreur-et-la-correction-proportionnelle).
3. **Environ 6 s.** C'est 3 fois la constante de temps. À revoir : [La réponse du premier ordre](#la-reponse-du-premier-ordre).
4. **Faux.** L'erreur diminue, mais sans erreur la commande serait nulle : il faut un terme intégral. À revoir : [La loi du correcteur PID](#la-loi-du-correcteur-pid).
5. **Environ 0,98 °C.** Le convertisseur distingue 1 024 valeurs, et 1 000 / 1 024 donne 0,98. À revoir : [capteurs et mesure](capteurs-mesure.md).

## L'essentiel

- La boucle fermée compare la consigne à la mesure ; le correcteur agit sur l'erreur.
  - $\boldsymbol{\varepsilon = \text{consigne} - \text{mesure}}$
- Un premier ordre atteint ≈ 63 % de sa valeur finale en $\tau$ et ≈ 95 % en $3\tau$.
  - $\boldsymbol{y(t) = y_\infty \left(1 - e^{-t/\tau}\right)}$
- Une correction proportionnelle laisse une erreur statique et rend la boucle plus rapide.
  - $\boldsymbol{\dfrac{\varepsilon}{c} = \dfrac{1}{1 + K_p K}}$
  - $\boldsymbol{\tau_{\text{bf}} = \dfrac{\tau}{1 + K_p K}}$
- Le PID agit sur le présent, le passé et la tendance de l'erreur ; le terme I annule l'erreur statique.
  - $\boldsymbol{u = K_p \, \varepsilon + K_i \int \varepsilon \, \mathrm{d}t + K_d \, \dfrac{\mathrm{d}\varepsilon}{\mathrm{d}t}}$
- Trop de P fait osciller, trop de I fait dépasser, trop de D suit le bruit : on règle les gains un par un.
- Image mentale : la main sur le robinet de la douche. Elle sent l'écart, corrige, et recommence.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'erreur d'une boucle | $\varepsilon = \text{consigne} - \text{mesure}$ | Les formules |
| Lire une réponse du premier ordre | $y = y_\infty (1 - e^{-t/\tau})$, $t_{5\%} = \tau \ln 20 \approx 3\tau$ | Exercice 1 |
| Prévoir l'erreur d'une correction P | $\varepsilon / c = 1 / (1 + K_p K)$ | Exercice 2 |
| Prévoir la rapidité d'une boucle P | $\tau_{\text{bf}} = \tau / (1 + K_p K)$, si la commande n'est pas bornée | Exercice 3 |
| Calculer une commande PID | somme des termes P, I et D | Exemple travaillé |
| Juger l'effet du bruit sur le terme D | $K_d \, \Delta\varepsilon / \Delta t$ | Exercice 4 |
| Identifier un procédé | $K$ : sortie finale / commande ; $\tau = t_1 / \ln 2$, avec $t_1$ l'instant de la moitié de la valeur finale | Exercice 5 |
| Régler un gain P pour un temps de réponse | $1 + K_p K \ge \tau \ln 20 / t_{\max}$ | Exercice 5 |
| Calculer un PI dans un automate | $A_k = A_{k-1} + \varepsilon_k T_e$, puis $u_k = K_p \varepsilon_k + K_i A_k$ | Exercice 6 |
| Durée d'une chauffe à commande bornée | $t = \tau \ln (K u_{\max} / (K u_{\max} - y))$ | Exercice 7 |
| Diagnostiquer une boucle | P oscille, I dépasse, D suit le bruit | Pièges classiques |

# Ressources et liens

## Sources du cours

- [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, Université de Lorraine, 2020](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf) : preuves « L'erreur statique d'une correction proportionnelle », « La boucle fermée d'un premier ordre » et « Le terme intégral annule l'erreur statique ».
- [*Équations différentielles*, Exo7, d'après Gilles Costantini, Guoting Chen et Abdellah Hanani, repris par Arnaud Bodin](https://exo7.emath.fr/cours/ch_equadiff.pdf) : preuve « La réponse et le temps de réponse d'un premier ordre ».
- [*Corrections des asservissements des systèmes linéaires*, document ressource, Éduscol, sciences et techniques industrielles](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/3327/3327-2-document-ressource-les-systemes-asservis-lineraires-rnr-sti.pdf) : définition du temps de réponse à 5 %, effets des actions P, I et D.

## Vidéos et liens

- [Vidéo — Capsules Automatique : précision d'un asservissement, partie 1/2, principe (6 min)](https://youtu.be/kPLUcNdVWcQ)
- [Vidéo — Jacques Gangloff : cours d'asservissement des systèmes continus, séance 11 sur 12, rappels sur le PID puis réglage (1 h 20, plus avancé)](https://youtu.be/kiJQ6TLJ1_U)
- [Vidéos : boucle ouverte et boucle fermée (YouTube)](https://www.youtube.com/results?search_query=asservissement+boucle+ouverte+boucle+ferm%C3%A9e)
- [Vidéos : système du premier ordre, constante de temps (YouTube)](https://www.youtube.com/results?search_query=syst%C3%A8me+premier+ordre+constante+de+temps+r%C3%A9ponse+indicielle)
- [Vidéos : erreur statique et correcteur proportionnel (YouTube)](https://www.youtube.com/results?search_query=erreur+statique+correcteur+proportionnel)
- [Vidéos : le correcteur PID expliqué (YouTube)](https://www.youtube.com/results?search_query=correcteur+PID+expliqu%C3%A9+r%C3%A9gulation)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
