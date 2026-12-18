---
id: Timmy-PHY-ELE-ASSE-001
titre: Asservissements et régulation
niveau: avance
classe: BAC+2
tags: [but-gmp, asservissement, boucle fermée, erreur statique, premier ordre, constante de temps, correcteur PID, régulation]
ordre: 6
resume: Une boucle fermée compare sans cesse la consigne à la mesure d'un capteur et corrige l'actionneur à partir de l'erreur ε = consigne − mesure. Un système du premier ordre atteint ≈ 63 % de sa valeur finale en τ et ≈ 95 % en 3τ. La correction proportionnelle laisse une erreur statique, consigne / (1 + Kp K) ; le terme intégral l'annule, le terme dérivé anticipe.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [moteurs électriques et chaîne d'énergie](electromecanique-moteurs.md) (BUT), [capteurs et mesure](capteurs-mesure.md) (1ère) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : réglage des axes de machines à commande numérique, des variateurs et des fours ; c'est le dernier cours du fil 5

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R4.08 « Ingénierie des systèmes cyberphysiques » (systèmes automatisés industriels, mise en œuvre d'un système de commande) : les asservissements ne sont pas nommés dans ce programme

# Ce que la notion représente

**Place dans les programmes.** Les programmes de physique-chimie de la voie générale (Seconde, Première et Terminale, 2019) ne traitent pas des asservissements ; la Terminale y étudie seulement l'évolution d'une grandeur régie par une équation différentielle du premier ordre et son temps caractéristique, avec le circuit RC et la température d'un système au contact d'un thermostat. Au lycée, le système asservi relève des sciences de l'ingénieur : la spécialité de Terminale de la voie générale y étudie consigne, perturbation, erreur, correcteur proportionnel et précision (erreur statique) ; en STI2D, l'enseignement d'ingénierie étudie l'organisation d'une boucle de régulation ou d'asservissement. Les actions intégrale et dérivée du correcteur PID sont vues après le bac, comme dans ce cours de 2e année de BUT GMP.

## Boucle ouverte, boucle fermée

<!-- zone-niveau boucle-ouverte-fermee : Terminale → BAC+2 -->
::: niveau Terminale
Une machine reçoit un ordre, la **consigne** : par exemple, faire avancer un convoyeur à 1 m/s. En **boucle ouverte**, on envoie au moteur la commande prévue pour cette vitesse et l'on suppose qu'elle est obtenue. Si la charge posée sur le convoyeur augmente, le moteur ralentit, et rien ne le signale.

En **boucle fermée**, un **capteur**, comme ceux du cours de [Première](capteurs-mesure.md) de ce site, mesure la vitesse en permanence. Un **comparateur** calcule l'**erreur** $\varepsilon$, différence entre la consigne et la mesure : si le capteur mesure 0,8 m/s, $\varepsilon = 1 - 0{,}8 = 0{,}2$ m/s. Un **correcteur** transforme cette erreur en commande pour l'**actionneur**, ici le moteur et son variateur, le boîtier électronique qui règle sa vitesse : plus l'erreur est grande, plus la commande est forte. Une **perturbation**, comme une charge qui freine le convoyeur, fait grandir l'erreur, donc la commande : la boucle compense d'elle-même.

Le mot « boucle » désigne ici le trajet de l'information, du capteur au correcteur puis au moteur : rien à voir avec la boucle d'un circuit électrique du cours de [3e](circuits-electriques-simples.md) de ce site. Les mots consigne, perturbation, erreur et correcteur ne sont pas au programme de physique-chimie de Terminale : au lycée, ils sont étudiés dans la spécialité sciences de l'ingénieur de Terminale de la voie générale ; l'enseignement d'ingénierie de STI2D étudie l'organisation d'une boucle de régulation ou d'asservissement, sans employer ces mots. Ils sont repris après le bac, en BUT GMP, dans ce cours de 2e année.
:::

::: niveau BAC+1
En 1re année, le cours [moteurs électriques et chaîne d'énergie](electromecanique-moteurs.md) a suivi la puissance du réseau jusqu'au tambour d'un convoyeur : variateur, moteur asynchrone, réducteur. Telle quelle, cette chaîne travaille en **boucle ouverte** : le variateur envoie au moteur la fréquence prévue pour la **consigne**, 1 m/s, et l'on suppose que cette vitesse est obtenue. Si la charge du convoyeur augmente, le glissement du moteur grandit, la vitesse baisse, et rien ne le corrige.

En **boucle fermée**, un capteur, par exemple un codeur monté sur l'arbre, mesure la vitesse en permanence. Le **comparateur** calcule l'**erreur** $\varepsilon = \text{consigne} - \text{mesure}$, soit $1 - 0{,}8 = 0{,}2$ m/s quand le codeur lit 0,8 m/s. Le **correcteur** transforme cette erreur en commande pour l'**actionneur**, le variateur et son moteur. Une **perturbation**, comme une charge qui freine, fait grandir l'erreur, donc la commande : la boucle compense d'elle-même. Ce cours de 2e année montre comment choisir et régler ce correcteur.
:::

::: niveau BAC+2
En **boucle ouverte**, on envoie un ordre à l'actionneur et on suppose qu'il est exécuté. Si la charge d'un convoyeur augmente, sa vitesse baisse et personne ne le voit.

En **boucle fermée**, un capteur mesure la sortie en permanence. Le comparateur calcule l'**erreur** $\varepsilon$, l'écart entre la consigne et la mesure. Le **correcteur** transforme cette erreur en commande pour l'actionneur. Si une perturbation fait baisser la vitesse, l'erreur grandit et la commande augmente : la boucle compense d'elle-même.
:::

![Boucle d'asservissement : la consigne est comparée à la mesure ; l'erreur ε = consigne − mesure entre dans le correcteur, qui commande l'actionneur ; le procédé subit une perturbation ; le capteur renvoie la mesure au comparateur](img/asv-boucle.svg)

Chaque bloc de la boucle est un cours déjà vu du fil 5.

```mermaid
flowchart TB
    C["Consigne"] --> E["Comparateur<br/>ε = consigne − mesure"]
    E --> K["Correcteur<br/>P, I, D"]
    K --> A["Actionneur<br/>variateur, moteur"]
    A --> P["Procédé<br/>convoyeur, four"]
    P --> S["Capteur<br/>codeur, thermocouple"]
    S -->|"mesure"| E
```

> **À retenir** : sans capteur, pas de boucle. Le correcteur ne regarde qu'une chose, l'erreur entre la consigne et la mesure.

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
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. La physique-chimie de Terminale étudie deux cas semblables : la tension aux bornes d'un condensateur qui se charge dans un circuit RC, et la température d'un système placé au contact d'un thermostat. Dans les deux cas, la grandeur obéit à une équation différentielle du premier ordre, du type $y' = ay + b$ vu en mathématiques, et s'approche de sa valeur finale de plus en plus lentement, selon une courbe exponentielle.

Beaucoup de machines réagissent de la même façon quand leur commande passe d'un coup de 0 à une valeur fixe, comme lorsqu'on ferme l'interrupteur qui relie le condensateur au générateur ; l'automatique appelle ce changement brusque un **échelon**. Elle écrit l'équation sous la forme $\tau \, y' + y = y_\infty$, où $y_\infty$ est la valeur finale de la sortie $y$ : c'est l'équation $y' = ay + b$ avec $a = -\dfrac{1}{\tau}$ et $b = \dfrac{y_\infty}{\tau}$. Un système qui obéit à cette équation est un **système du premier ordre**. La spécialité sciences de l'ingénieur de Terminale parle déjà de systèmes d'ordre 0, 1 ou 2 ; ce vocabulaire n'est pas celui du programme de physique-chimie, et il est développé après le bac, en BUT GMP, dans ce cours.
:::

::: niveau BAC+1
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. Quand la commande passe d'un coup de 0 à une valeur fixe, ce que l'on appelle un **échelon**, beaucoup de systèmes répondent selon une courbe exponentielle : c'est le **premier ordre**. La sortie $y$ obéit à une équation différentielle linéaire du premier ordre à coefficients constants, du type $y' = ay + b$ résolu en Terminale, que l'automatique écrit $\tau \, y' + y = y_\infty$ : $y_\infty$ est la valeur finale et $\tau$ une durée. Partant de $y(0) = 0$, la solution est $y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$ ; la méthode générale est reprise en 2e année dans le cours [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md).
:::

::: niveau BAC+2
Un moteur ne passe pas de l'arrêt à sa vitesse en un instant, un four ne chauffe pas d'un coup. Beaucoup de systèmes réagissent à un échelon de commande selon une courbe exponentielle : c'est le **premier ordre**, solution d'une [équation différentielle](../../mathematiques/fil-1-linearite/equations-differentielles.md) du type $\tau \, y' + y = y_\infty$.
:::

<!-- zone-niveau constante-temps : Terminale → BAC+2 -->
::: niveau Terminale
Le nombre $\tau$ est une durée, en secondes : c'est le **temps caractéristique** du système, comme $\tau = RC$ pour la charge d'un condensateur ; l'automatique l'appelle **constante de temps**. Plus $\tau$ est grand, plus le système est lent. Comme $1 - e^{-1} \approx 0{,}63$, la sortie a parcouru ≈ 63 % du chemin à $t = \tau$ ; comme $1 - e^{-3} \approx 0{,}95$, elle en a parcouru ≈ 95 % à $t = 3\tau$.

Exemple du cours (exercice 3) : un axe de machine, de constante de temps $\tau = 0{,}4$ s, part de l'arrêt pour atteindre 1 000 tr/min ; il tourne à ≈ 632 tr/min au bout de 0,4 s, et à ≈ 950 tr/min au bout de $3 \times 0{,}4 = 1{,}2$ s. Le **temps de réponse à 5 %** est l'instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale : il vaut ≈ $3\tau$, ici ≈ 1,2 s. Ce critère de rapidité n'est pas au programme de physique-chimie de Terminale : il est employé après le bac, en BUT GMP, dans ce cours.
:::

::: niveau BAC+1
La **constante de temps** $\tau$, en secondes, mesure la lenteur du système. En $t = \tau$, $y(\tau) = y_\infty \left(1 - e^{-1}\right) \approx 0{,}63 \, y_\infty$ : la sortie a parcouru ≈ 63 % du chemin ; en $t = 3\tau$, $1 - e^{-3} \approx 0{,}95$, soit ≈ 95 %. Le **temps de réponse à 5 %**, instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale, vaut donc $\tau \ln 20 \approx 3\tau$. Sur la figure ci-dessous, $\tau = 0{,}5$ s : ≈ 63 % à 0,5 s, ≈ 95 % à 1,5 s ; pour l'axe de l'exercice 3, $\tau = 0{,}4$ s donne un temps de réponse de ≈ $3 \times 0{,}4 = 1{,}2$ s.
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

## Le correcteur PID

<!-- zone-niveau correcteur-pid : Terminale → BAC+2 -->
::: niveau Terminale
Le correcteur le plus répandu dans l'industrie s'appelle **PID** : il combine trois actions, qui portent toutes sur la même erreur $\varepsilon$, et additionne leurs effets. Exemple du cours (exemple travaillé) : un four de trempe doit être à 850 °C, et le capteur mesure 842 °C depuis 60 s ; l'erreur vaut $\varepsilon = 850 - 842 = 8$ °C.

- L'action **proportionnelle** (P) donne une commande proportionnelle à l'erreur présente : avec un coefficient de 2 % par °C, elle vaut $2 \times 8 = 16$ % de la puissance de chauffe.
- L'action **intégrale** (I) tient compte de l'erreur accumulée depuis le début : c'est l'aire sous la courbe de l'erreur en fonction du temps, l'intégrale vue en mathématiques en Terminale. L'erreur reste à 8 °C pendant 60 s : l'aire est celle d'un rectangle, $8 \times 60 = 480$ °C·s, et avec un coefficient de 0,1 % par °C·s, l'action I vaut $0{,}1 \times 480 = 48$ %. Tant qu'il reste un écart, cette aire grandit, et la commande avec elle.
- L'action **dérivée** (D) dépend de la vitesse de variation de l'erreur, c'est-à-dire de sa dérivée, la pente de la courbe : elle renforce la commande quand l'erreur grandit vite, et la réduit quand l'erreur diminue vite, ce qui évite de dépasser la consigne. Ici, l'erreur est constante : sa dérivée est nulle, et l'action D vaut 0.

La commande vaut $16 + 48 + 0 = 64$ %. Les trois coefficients, appelés **gains** et notés $K_p$, $K_i$ et $K_d$, sont réglés par le technicien sur la machine, en observant la réponse. La spécialité sciences de l'ingénieur de Terminale étudie le seul correcteur proportionnel ; les actions intégrale et dérivée, et le réglage d'un PID, sont vus après le bac, en BUT GMP, dans ce cours.
:::

::: niveau BAC+1
Le correcteur le plus répandu dans l'industrie combine trois actions sur la même erreur $\varepsilon(t)$, dont il additionne les effets ; elles reposent sur les cours de 1re année [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) :

- l'action **proportionnelle** (P), $K_p \, \varepsilon(t)$, corrige en proportion de l'erreur présente ;
- l'action **intégrale** (I), $K_i \int_0^t \varepsilon \, \mathrm{d}t$, corrige l'erreur accumulée, l'aire sous la courbe de $\varepsilon$ : tant qu'il reste un écart, cette aire grandit, et la commande avec elle ;
- l'action **dérivée** (D), $K_d \, \dfrac{\mathrm{d}\varepsilon}{\mathrm{d}t}$, réagit à la vitesse de variation de l'erreur : elle anticipe et amortit.

Exemple du cours : sur le four, une erreur de 8 °C maintenue 60 s donne P : $2 \times 8 = 16$ %, I : $0{,}1 \times 8 \times 60 = 48$ %, D : 0 %, soit 64 % de commande. Le technicien règle les trois **gains** $K_p$, $K_i$ et $K_d$ sur la machine, en observant la réponse.
:::

::: niveau BAC+2
Le correcteur le plus répandu dans l'industrie combine trois actions sur la même erreur :

- l'action **proportionnelle** (P) corrige en proportion de l'erreur présente ;
- l'action **intégrale** (I) corrige l'erreur accumulée au fil du temps : tant qu'il reste un écart, elle continue d'augmenter la commande ;
- l'action **dérivée** (D) réagit à la vitesse de variation de l'erreur : elle anticipe et amortit.

Le technicien règle les trois **gains** $K_p$, $K_i$ et $K_d$ sur la machine, en observant la réponse.
:::

::: facile
Le correcteur a 3 façons d'agir.
La première suit l'écart du moment.
La deuxième se souvient des écarts passés.
La troisième regarde si l'écart grandit vite.
:::

# Les formules

## L'erreur et la correction proportionnelle

L'erreur vaut :

$$\varepsilon = \text{consigne} - \text{mesure}$$

Avec une correction proportionnelle seule, la commande vaut $u = K_p \, \varepsilon$. Si le procédé a un gain statique $K$ (sortie obtenue pour une unité de commande), la boucle se stabilise avec l'**erreur statique** :

$$\frac{\varepsilon}{\text{consigne}} = \frac{1}{1 + K_p K}$$

**Ce que cela représente.**

- **Données.** Un convoyeur avance de $K = 0{,}02$ m/s par % de commande ; le correcteur a $K_p = 200$ % par m/s d'erreur.
- **Méthode.** On calcule le produit $K_p K$, sans unité, puis l'erreur relative.
- **Résultat.** $K_p K = 4$, donc $\varepsilon / \text{consigne} = 1 / 5 = 20$ %.
- **Interprétation.** Augmenter $K_p$ réduit l'erreur, sans jamais l'annuler : il faut une erreur pour qu'il y ait une commande.

![Erreur statique d'une boucle à correction proportionnelle : ε / consigne = 1 / (1 + Kp K) ; 20 % pour Kp K = 4, 10 % pour Kp K = 9, 5 % pour Kp K = 19 ; elle diminue sans jamais s'annuler](img/asv-statique.svg)

## Le premier ordre

La réponse à un échelon s'écrit :

$$y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$$

$$y(\tau) \approx 0{,}63 \, y_\infty \qquad y(3\tau) \approx 0{,}95 \, y_\infty$$

Le temps de réponse à 5 % est l'instant où $y = 0{,}95 \, y_\infty$ ; on l'arrondit à $3\tau$ (calcul détaillé à l'exercice 3) :

$$t_{5\%} = \tau \ln 20 \approx 3\tau$$

Refermée par une correction proportionnelle, la boucle reste du premier ordre, plus rapide :

$$\tau_{\text{bf}} = \frac{\tau}{1 + K_p K}$$

**Ce que cela représente.**

- **Données.** Un axe a une constante de temps $\tau = 0{,}4$ s en boucle ouverte ; la boucle a $K_p K = 4$.
- **Méthode.** On divise la constante de temps par $1 + K_p K$.
- **Résultat.** $\tau_{\text{bf}} = 0{,}4 / 5 = 0{,}08$ s ; le temps de réponse passe de ≈ 1,2 s à ≈ 0,24 s.
- **Interprétation.** La boucle fermée rend le système plus rapide, mais la correction P seule laisse une erreur statique.

## Le correcteur PID

$$u(t) = K_p \, \varepsilon(t) + K_i \int_0^t \varepsilon \, \mathrm{d}t + K_d \, \frac{\mathrm{d}\varepsilon}{\mathrm{d}t}$$

Un automate calcule la commande toutes les $T_e$ secondes. L'intégrale devient une somme de rectangles ; pour un régulateur PI (sans terme D), on obtient :

$$I_k = I_{k-1} + \varepsilon_k \, T_e \qquad u_k = K_p \, \varepsilon_k + K_i \, I_k$$

**Ce que cela représente.**

- **Données.** Un four a une erreur de 8 °C stable depuis 60 s ; $K_p = 2$ %/°C, $K_i = 0{,}1$ %/(°C·s), $K_d = 0{,}5$ %/(°C/s).
- **Méthode.** On calcule chaque terme séparément, puis on les additionne.
- **Résultat.** P : 16 % ; I : 48 % ; D : 0 % ; commande : 64 %.
- **Interprétation.** Le terme I a pris le relais du terme P : c'est lui qui annule l'erreur permanente.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\varepsilon$ | erreur, consigne moins mesure | 8 °C sur un four |
| $u$ | commande envoyée à l'actionneur, en % | 64 % de puissance de chauffe |
| $K$ | gain statique du procédé | 0,02 m/s par % pour un convoyeur |
| $K_p$ | gain proportionnel | 2 % par °C |
| $K_i$ | gain intégral | 0,1 % par °C·s |
| $K_d$ | gain dérivé | 0,5 % par °C/s |
| $\tau$ | constante de temps, en s | 0,4 s pour un axe |
| $T_e$ | période de calcul de l'automate, en s | 10 s pour un four |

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

Ce cours referme le fil 5. L'actionneur est le [moteur](electromecanique-moteurs.md) du cours précédent, alimenté par les [signaux sinusoïdaux](signaux-sinusoidaux.md) du réseau ; le capteur est celui du cours de [Première](capteurs-mesure.md), étalonné par la méthode des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md). La réponse d'un système vient des [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) ; les actions I et D sont l'[intégrale](../../mathematiques/fil-1-linearite/calcul-integral.md) et la [dérivée](../../mathematiques/fil-1-linearite/derivees-differentielles.md) de l'erreur.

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

Sans le terme I, la commande resterait à 16 % : trop peu pour rattraper 8 °C dans un four qui perd sans cesse de la chaleur.

![Erreur du four maintenue à 8 °C pendant 60 s : terme P = 2 × 8 = 16 % ; aire sous ε, 8 × 60 = 480 °C·s, donc terme I = 0,1 × 480 = 48 % ; pente nulle, terme D = 0 ; commande 64 %](img/asv-graphe-ex.svg)

**Sur le graphe.**

- **La droite rouge.** L'erreur reste à 8 °C : sa pente est nulle, le terme D aussi.
- **L'aire orange.** C'est l'intégrale de l'erreur, 480 °C·s : elle grossit tant que l'erreur dure.
- **Interprétation.** Le terme P regarde la hauteur de la courbe, le terme I son aire, le terme D sa pente.

# Pièges classiques

> **Piège classique** : croire qu'un variateur est un asservissement. Un variateur qui envoie 50 Hz au moteur sans lire de capteur travaille en boucle ouverte : si la charge freine le moteur, rien ne corrige.

> **Piège n°2** : inverser le signe du retour. Si la mesure est ajoutée à la consigne au lieu d'être retranchée, chaque écart est amplifié : la machine s'emballe. On vérifie le sens du retour avant de régler les gains.

> **Piège n°3** : augmenter tous les gains pour corriger plus fort. Trop de P fait osciller la sortie, trop de I crée de longs dépassements, trop de D fait réagir l'actionneur au bruit du capteur. On règle les gains un par un, sur la machine.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La montée en vitesse d'une broche

**Difficulté : 1/5**

**Énoncé.** Une broche de tour, du premier ordre, part de l'arrêt et doit atteindre 3 000 tr/min. Sa constante de temps vaut $\tau = 0{,}2$ s.

1. Calculer sa vitesse au bout de 0,2 s et l'erreur à cet instant.
2. Calculer sa vitesse au bout de 0,6 s.
3. Calculer son temps de réponse à 5 %.

**Solution**

1. **En $\tau$.** $3\,000 \times (1 - e^{-1}) \approx 1\,896$ tr/min ; l'erreur vaut $3\,000 - 1\,896 \approx 1\,104$ tr/min.
2. **En $3\tau$.** $3\,000 \times (1 - e^{-3}) \approx 2\,851$ tr/min, soit ≈ 95 % de la vitesse finale.
3. **Temps de réponse.** $t_{5\%} = 0{,}2 \times \ln 20 \approx 0{,}6$ s.

::: demonstration

**Données.** $y_\infty = 3\,000$ tr/min ; $\tau = 0{,}2$ s ; instants 0,2 s et 0,6 s.

**On cherche.** La vitesse aux deux instants, l'erreur en $t = \tau$ et le temps de réponse à 5 %.

**Raisonnement.** Démonstration directe : on remplace $t$ dans la réponse du premier ordre, puis on applique la formule du temps de réponse.

**Étape 1, vitesse en $\tau$.**

$$y(0{,}2) = 3\,000 \left(1 - e^{-1}\right) \approx 1\,896 \text{ tr/min}$$

L'erreur vaut $\varepsilon = 3\,000 - 1\,896 \approx 1\,104$ tr/min.

**Étape 2, vitesse en $3\tau$.**

$$y(0{,}6) = 3\,000 \left(1 - e^{-3}\right) \approx 2\,851 \text{ tr/min}$$

**Étape 3, temps de réponse.**

$$t_{5\%} = \tau \ln 20 = 0{,}2 \times \ln 20 \approx 0{,}6 \text{ s}$$

**Conclusion.** La broche tourne à environ 1 896 tr/min au bout de 0,2 s et à environ 2 851 tr/min au bout de 0,6 s ; son temps de réponse à 5 % vaut environ 0,6 s.

:::

```python run
from math import exp, log

FINAL_RPM = 3000
TAU_S = 0.2


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


for time in (TAU_S, 3 * TAU_S):
    speed = FINAL_RPM * (1 - exp(-time / TAU_S))
    print(f"t = {fr(time, 1)} s : {fr(speed)} tr/min ; erreur {fr(FINAL_RPM - speed)} tr/min")
print(f"temps de réponse à 5 % : {fr(TAU_S * log(20), 2)} s")
```

![Exercice 1 : montée en vitesse de la broche, y(t) = 3 000 (1 − e^(−t / 0,2)) ; 1 896 tr/min à 0,2 s et 2 851 tr/min à 0,6 s ; la bande des 5 % commence à 2 850 tr/min](img/asv-broche.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse monte vite au début, puis de plus en plus lentement vers 3 000 tr/min.
- **Les deux points.** À 0,2 s, la broche a fait 63 % du chemin ; à 0,6 s, 95 %.
- **Interprétation.** La tangente à l'origine coupe la droite des 3 000 tr/min en $t = \tau$ : c'est ainsi qu'on lit $\tau$ sur un relevé.

## Exercice 2 — L'erreur statique d'un convoyeur

**Difficulté : 2/5**

Un convoyeur doit avancer à 1 m/s. Son variateur et son moteur forment un procédé de gain statique $K = 0{,}02$ m/s par % de commande. La boucle est corrigée en proportionnel.

1. Avec $K_p = 200$ % par m/s, calculer la vitesse atteinte et l'erreur statique.
2. Quelle valeur de $K_p$ faut-il pour une erreur de 5 % au plus ?
3. Vérifier la commande et la vitesse obtenues dans ce second cas.

**Solution**

1. $K_p K = 200 \times 0{,}02 = 4$. L'erreur relative vaut $1 / 5 = 20$ % : la vitesse atteint $1 - 0{,}2 = 0{,}8$ m/s.

2. Il faut $1 / (1 + K_p K) \le 0{,}05$, donc $1 + K_p K \ge 20$, soit $K_p K \ge 19$ et $K_p \ge 19 / 0{,}02 = 950$ % par m/s.

3. Avec $K_p = 950$ : $\varepsilon = 0{,}05$ m/s, $u = 950 \times 0{,}05 = 47{,}5$ %, et $v = 0{,}02 \times 47{,}5 = 0{,}95$ m/s. Tout est cohérent.

::: demonstration

**Données.** Consigne : $c = 1$ m/s ; $K = 0{,}02$ m/s par % ; $K_p = 200$ % par m/s, puis à déterminer.

**On cherche.** La vitesse $v$ et l'erreur statique pour $K_p = 200$, puis le plus petit $K_p$ qui donne au plus 5 % d'erreur.

**Raisonnement.** Démonstration directe : des deux relations de la boucle à l'équilibre (procédé et correcteur) à l'expression de l'erreur, puis à l'inégalité sur $K_p$.

**Vitesse avec $K_p = 200$.**

:::: calcul Erreur statique
- [3] À l'équilibre, le procédé donne $v = K \, u$, le correcteur $u = K_p \, \varepsilon$, et l'erreur vaut $\varepsilon = c - v$.
- [3] On remplace $v$ par $K \, K_p \, \varepsilon$ dans la définition de l'erreur :

  $$\varepsilon = c - K_p K \, \varepsilon$$

- [3] On ajoute $K_p K \, \varepsilon$ aux deux membres et on factorise par $\varepsilon$ :

  $$\varepsilon \left(1 + K_p K\right) = c$$

- [3] On divise par $c \left(1 + K_p K\right)$, non nul car $c > 0$ et $K_p K > 0$ :

  $$\frac{\varepsilon}{c} = \frac{1}{1 + K_p K}$$

- [4] Application numérique : $K_p K = 200 \times 0{,}02 = 4$, sans unité, donc $\varepsilon / c = 1 / 5 = 0{,}2$.
- [1] L'erreur vaut $\varepsilon = 0{,}2 \times 1 = 0{,}2$ m/s, soit 20 %, et la vitesse atteint $v = c - \varepsilon = 0{,}8$ m/s.

::::

**Gain pour 5 %.**

:::: calcul Gain proportionnel nécessaire
- [3] On impose :

  $$\frac{1}{1 + K_p K} \le 0{,}05$$

- [4] Les deux membres sont strictement positifs et la fonction inverse est décroissante sur $]0\,;\,+\infty[$ : en passant aux inverses, le sens de l'inégalité change.
- [2] Donc $1 + K_p K \ge 20$, soit $K_p K \ge 19$.
- [4] On divise par $K = 0{,}02 > 0$, le sens ne change pas : $K_p \ge 19 / 0{,}02 = 950$.
- [1] Il faut $K_p \ge 950$ % par m/s.

::::

**Vérification.** $u = 950 \times 0{,}05 = 47{,}5$ % et $v = 0{,}02 \times 47{,}5 = 0{,}95$ m/s $= 1 - 0{,}05$.

**Conclusion.** Avec $K_p = 200$, la vitesse atteint 0,8 m/s, soit 20 % d'erreur ; il faut $K_p = 950$ pour descendre à 5 %, soit 0,95 m/s.

:::

```python run
K = 0.02          # gain du procédé, en m/s par %
consigne = 1.0    # en m/s

for kp in (200, 950):
    erreur = consigne / (1 + kp * K)
    commande = kp * erreur
    print(f"Kp = {kp} : v = {K * commande:.2f} m/s, erreur {100 * erreur / consigne:.0f} %, commande {commande:.1f} %")
print(f"Kp minimal pour 5 % : {(1 / 0.05 - 1) / K:.0f}")
```

![Convoyeur en correction proportionnelle, K = 0,02 m/s par % : avec Kp = 200, Kp K = 4 et la vitesse atteint 0,8 m/s, erreur 20 % ; avec Kp = 950, Kp K = 19 et la vitesse atteint 0,95 m/s, erreur 5 %](img/asv-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe bleue.** C'est la vitesse atteinte en fonction de $K_p$ : elle monte vers 1 m/s sans l'atteindre.
- **Les tirets verts.** La consigne, 1 m/s.
- **Interprétation.** Multiplier $K_p$ par près de 5 ne fait que diviser l'erreur par 4 ; pour l'annuler, il faut le terme intégral.

## Exercice 3 — Boucle ouverte contre boucle fermée

**Difficulté : 3/5**

Un axe de machine a une constante de temps $\tau = 0{,}4$ s. En boucle ouverte, sa commande est réglée pour qu'il atteigne 1 000 tr/min. On le place dans une boucle fermée de consigne 1 000 tr/min, avec $K_p K = 4$.

1. Calculer le temps de réponse à 5 % en boucle ouverte.
2. Calculer la constante de temps, la vitesse finale et le temps de réponse en boucle fermée.
3. Comparer les deux réglages.

**Solution**

1. $t_{5\%} \approx 3\tau = 3 \times 0{,}4 = 1{,}2$ s : l'axe atteint ≈ 950 tr/min en ≈ 1,2 s.

2. $\tau_{\text{bf}} = 0{,}4 / 5 = 0{,}08$ s ; vitesse finale $1\,000 \times 4 / 5 = 800$ tr/min ; temps de réponse ≈ $3 \times 0{,}08 = 0{,}24$ s.

3. La boucle fermée est 5 fois plus rapide, mais avec une correction P seule elle s'arrête 20 % sous la consigne.

::: demonstration

**Données.** $\tau = 0{,}4$ s ; consigne : $c = 1\,000$ tr/min ; $K_p K = 4$.

**On cherche.** Le temps de réponse à 5 % en boucle ouverte, puis $\tau_{\text{bf}}$, la vitesse finale et le temps de réponse en boucle fermée.

**Raisonnement.** Démonstration directe : de la solution $y(t) = y_\infty \left(1 - e^{-t/\tau}\right)$ au temps de réponse, puis de l'équation du premier ordre refermée par le correcteur P à ses nouvelles constantes.

:::: calcul Temps de réponse en boucle ouverte
- [3] Le temps de réponse à 5 % est l'instant $t_{5\%}$ où la sortie atteint 95 % de sa valeur finale ; comme l'écart $y_\infty - y(t) = y_\infty \, e^{-t/\tau}$ ne fait que diminuer en valeur absolue, la sortie reste ensuite à moins de 5 % de sa valeur finale :

  $$y_\infty \left(1 - e^{-t_{5\%}/\tau}\right) = 0{,}95 \, y_\infty$$

- [4] On divise par $y_\infty \neq 0$, puis on isole l'exponentielle :

  $$e^{-t_{5\%}/\tau} = 0{,}05$$

- [4] La fonction $\ln$ est la réciproque de l'exponentielle ; on l'applique aux deux membres, avec $\ln 0{,}05 = -\ln 20$ :

  $$-\frac{t_{5\%}}{\tau} = -\ln 20$$

- [3] On en tire $t_{5\%}$ (multiplication par $-\tau$) ; comme $\ln 20 \approx 2{,}996$, on arrondit à $3\tau$ :

  $$t_{5\%} = \tau \ln 20 \approx 3\tau$$

- [4] Application numérique : $t_{5\%} \approx 3 \times 0{,}4 = 1{,}2$ s, et $0{,}95 \times 1\,000 = 950$ tr/min.
- [1] En boucle ouverte, l'axe atteint ≈ 950 tr/min en ≈ 1,2 s.

::::

:::: calcul Boucle fermée
- [3] En boucle ouverte, l'axe obéit à $\tau \, y' + y = K \, u$ ; le correcteur P impose $u = K_p \left(c - y\right)$.
- [4] On remplace $u$ dans l'équation de l'axe :

  $$\tau \, y' + y = K_p K \, c - K_p K \, y$$

- [4] On ajoute $K_p K \, y$ aux deux membres et on factorise par $y$ :

  $$\tau \, y' + \left(1 + K_p K\right) y = K_p K \, c$$

- [4] On divise par $1 + K_p K > 0$ :

  $$\frac{\tau}{1 + K_p K} \, y' + y = c \, \frac{K_p K}{1 + K_p K}$$

- [4] C'est la forme $\tau_{\text{bf}} \, y' + y = y_\infty$ d'un premier ordre : on identifie les coefficients.
- [3] La boucle fermée par P reste donc du premier ordre, avec :

  $$\tau_{\text{bf}} = \frac{\tau}{1 + K_p K} \qquad y_\infty = c \, \frac{K_p K}{1 + K_p K}$$

- [4] $\tau_{\text{bf}} = 0{,}4 / 5 = 0{,}08$ s et $y_\infty = 1\,000 \times 4 / 5 = 800$ tr/min.
- [2] Temps de réponse : $t_{5\%} \approx 3 \, \tau_{\text{bf}} = 3 \times 0{,}08 = 0{,}24$ s.
- [1] En boucle fermée, l'axe atteint ≈ 95 % de 800 tr/min, soit ≈ 760 tr/min, en ≈ 0,24 s.

::::

**Conclusion.** La boucle fermée divise le temps de réponse par 5, de ≈ 1,2 s à ≈ 0,24 s, mais l'axe se stabilise à 800 tr/min : il reste 20 % d'erreur statique.

:::

```python run
import math

tau, consigne, gain_boucle = 0.4, 1000, 4

tau_bf = tau / (1 + gain_boucle)
finale = consigne * gain_boucle / (1 + gain_boucle)
print(f"ouverte : t5% = {3 * tau:.2f} s, {consigne * (1 - math.exp(-3)):.0f} tr/min")
print(f"fermée : τ = {tau_bf:.2f} s, finale {finale:.0f} tr/min, t5% = {3 * tau_bf:.2f} s")
```

![Axe en boucle ouverte, τ = 0,4 s : ≈ 950 tr/min atteints à 3τ = 1,2 s ; en boucle fermée avec Kp K = 4, τ = 0,08 s : la vitesse finale vaut 800 tr/min, atteinte à ≈ 95 % en 0,24 s](img/asv-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe bleue.** La boucle ouverte monte lentement vers 1 000 tr/min.
- **La courbe orange.** La boucle fermée monte 5 fois plus vite, mais plafonne à 800 tr/min.
- **Interprétation.** La boucle fermée gagne en rapidité ; pour gagner aussi en précision, on ajoute le terme intégral.

## Exercice 4 — Les trois termes d'un PID d'axe

**Difficulté : 3/5**

**Énoncé.** L'axe X d'une fraiseuse est asservi en position par un PID de gains $K_p = 40$ %/mm, $K_i = 20$ %/(mm·s) et $K_d = 5$ %/(mm/s). À un instant donné, l'erreur vaut 0,5 mm, l'intégrale de l'erreur vaut 0,3 mm·s et l'erreur diminue de 2 mm/s.

1. Calculer chacun des trois termes, puis la commande.
2. Expliquer le signe du terme dérivé.
3. La règle de mesure a un bruit : d'une milliseconde à la suivante, la mesure peut sauter de 0,01 mm. Quelle part de commande ce saut ajoute-t-il au terme dérivé ?

**Solution**

1. **Termes.** P : $40 \times 0{,}5 = 20$ % ; I : $20 \times 0{,}3 = 6$ % ; D : $5 \times (-2) = -10$ %. Commande : $u = 16$ %.
2. **Signe de D.** L'erreur diminue vite : le terme D freine l'axe avant qu'il n'arrive sur la cote, ce qui évite le dépassement.
3. **Bruit.** $0{,}01 / 0{,}001 = 10$ mm/s, soit $5 \times 10 = 50$ % de commande : le terme D amplifie le bruit, il faut filtrer la mesure.

::: demonstration

**Données.** $K_p = 40$ %/mm ; $K_i = 20$ %/(mm·s) ; $K_d = 5$ %/(mm/s) ; $\varepsilon = 0{,}5$ mm ; $\int \varepsilon \, \mathrm{d}t = 0{,}3$ mm·s ; $\mathrm{d}\varepsilon / \mathrm{d}t = -2$ mm/s ; saut de 0,01 mm en 1 ms.

**On cherche.** Les trois termes du PID et la commande, puis l'effet du bruit sur le terme dérivé.

**Raisonnement.** Démonstration directe : on applique la loi du PID terme à terme, puis on estime la dérivée du bruit par un taux de variation sur une période.

**Étape 1, les trois termes.** On remplace chaque grandeur dans la loi du correcteur :

$$u = K_p \, \varepsilon + K_i \int_0^t \varepsilon \, \mathrm{d}t + K_d \, \frac{\mathrm{d}\varepsilon}{\mathrm{d}t}$$

Avec les valeurs, $u = 40 \times 0{,}5 + 20 \times 0{,}3 + 5 \times (-2) = 20 + 6 - 10 = 16$ %.

**Étape 2, signe du terme D.** La dérivée de l'erreur est négative, donc le terme D est négatif : il retire de la commande pendant que l'axe s'approche vite de la cote.

**Étape 3, bruit.** Un saut de 0,01 mm en 0,001 s donne un taux de variation de l'erreur :

$$\frac{\Delta \varepsilon}{\Delta t} = \frac{0{,}01}{0{,}001} = 10 \text{ mm/s}$$

Le terme dérivé varie alors de $5 \times 10 = 50$ %.

**Conclusion.** La commande vaut 16 % : 20 % de P, 6 % de I et −10 % de D ; un bruit de 0,01 mm suffit à faire varier le terme D de 50 %, d'où le filtrage de la dérivée dans les variateurs.

:::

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
    return f"{value:.{digits}f}".replace(".", ",")


terms = {"P": KP * ERROR_MM, "I": KI * ERROR_INTEGRAL, "D": KD * ERROR_RATE}
for name, value in terms.items():
    print(f"terme {name} : {fr(value)} %")
print(f"commande : {fr(sum(terms.values()))} %")
noise_rate = NOISE_MM / SAMPLE_S
print(f"bruit : {fr(noise_rate)} mm/s -> terme D {fr(KD * noise_rate)} %")
```

![Exercice 4 : barres des trois termes du PID ; P = 20 %, I = 6 %, D = −10 % ; la commande totale vaut 16 % ; le bruit de mesure ajouterait 50 % au terme D](img/asv-pid-axe.svg)

**Sur le graphe.**

- **Les barres.** P et I poussent l'axe vers la cote, D le retient.
- **La barre de la commande.** Elle vaut la somme des trois termes, 16 %.
- **Interprétation.** La barre grise du bruit, 50 %, est plus haute que la commande elle-même : sans filtre, le terme D ferait trembler l'axe.

## Exercice 5 — Identifier une étuve, puis régler sa boucle

**Difficulté : 4/5**

**Énoncé.** On identifie l'étuve de cuisson de peinture d'un atelier, qui se comporte comme un premier ordre. Commandée à 50 % en boucle ouverte, elle finit par chauffer de 160 °C au-dessus de l'ambiante, et elle a pris 80 °C au bout de 10 min. On veut ensuite la régler en boucle fermée, avec un correcteur proportionnel, pour un temps de réponse à 5 % de 10 min au plus.

1. Calculer le gain statique $K$ de l'étuve, en °C par %, et sa constante de temps $\tau$.
2. Calculer la constante de temps en boucle fermée à viser, puis le plus petit gain $K_p$ qui convient.
3. Avec $K_p = 1{,}04$ %/°C, calculer l'erreur statique relative. Conclure.

**Solution**

1. **Identification.** $K = 160 / 50 = 3{,}2$ °C/% ; la moitié de la valeur finale est atteinte en 600 s, donc $\tau = 600 / \ln 2 \approx 866$ s.
2. **Réglage.** $\tau_{\text{bf}} \le 600 / \ln 20 \approx 200$ s, donc $1 + K_p K \ge 866 / 200 \approx 4{,}32$ et $K_p \ge 3{,}32 / 3{,}2 \approx 1{,}04$ %/°C.
3. **Erreur.** $K_p K \approx 3{,}33$, donc $\varepsilon / c = 1 / 4{,}33 \approx 23$ % : l'étuve est assez rapide, mais elle reste nettement sous la consigne. Il faut un terme intégral.

::: demonstration

**Données.** Commande de 50 % ; élévation finale de 160 °C ; 80 °C au bout de $t_1 = 600$ s ; temps de réponse visé : 600 s au plus ; $K_p = 1{,}04$ %/°C.

**On cherche.** Le gain $K$ et la constante $\tau$ de l'étuve, puis le gain $K_p$ minimal et l'erreur statique qu'il laisse.

**Raisonnement.** Démonstration directe : on résout la réponse du premier ordre en $t_1$ pour trouver $\tau$, puis on retourne les formules de la boucle fermée.

**Étape 1, gain et constante de temps.** Le gain vaut $K = 160 / 50 = 3{,}2$ °C/%. En $t_1$, la réponse vaut la moitié de sa valeur finale :

$$1 - e^{-t_1 / \tau} = \frac{1}{2} \quad \Longleftrightarrow \quad \tau = \frac{t_1}{\ln 2} = \frac{600}{\ln 2} \approx 866 \text{ s}$$

**Étape 2, boucle fermée.** Le temps de réponse vaut $\tau_{\text{bf}} \ln 20$, donc il faut $\tau_{\text{bf}} \le 600 / \ln 20 \approx 200$ s. Comme $\tau_{\text{bf}} = \tau / (1 + K_p K)$ :

$$1 + K_p K \ge \frac{866}{200} \approx 4{,}32 \qquad K_p \ge \frac{3{,}32}{3{,}2} \approx 1{,}04 \text{ \%/°C}$$

**Étape 3, erreur statique.** Avec $K_p = 1{,}04$ %/°C, $K_p K \approx 3{,}33$ et :

$$\frac{\varepsilon}{c} = \frac{1}{1 + K_p K} \approx \frac{1}{4{,}33} \approx 0{,}23$$

**Conclusion.** L'étuve a un gain de 3,2 °C/% et une constante de temps d'environ 866 s ; un gain $K_p$ de 1,04 %/°C tient les 10 min, mais laisse une erreur d'environ 23 % : seul un terme intégral peut l'annuler.

:::

```python run
from math import log

COMMAND_PCT = 50
FINAL_RISE_C = 160
RISE_AT_T1_C = 80
T1_S = 600
MAX_RESPONSE_S = 600
KP = 1.04                # %/°C


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


gain = FINAL_RISE_C / COMMAND_PCT
tau = -T1_S / log(1 - RISE_AT_T1_C / FINAL_RISE_C)
print(f"K = {fr(gain, 1)} °C/% ; tau = {fr(tau, 0)} s")
tau_closed_max = MAX_RESPONSE_S / log(20)
kp_min = (tau / tau_closed_max - 1) / gain
print(f"tau en boucle fermée ≤ {fr(tau_closed_max, 0)} s ; Kp ≥ {fr(kp_min)} %/°C")
loop_gain = KP * gain
print(f"Kp K = {fr(loop_gain)} ; erreur statique {fr(100 / (1 + loop_gain), 1)} % ; "
      f"temps de réponse {fr(tau / (1 + loop_gain) * log(20), 0)} s")
```

![Exercice 5 : réponse de l'étuve en boucle ouverte, élévation qui tend vers 160 °C avec 80 °C à 600 s ; en boucle fermée avec Kp = 1,04 %/°C, élévation qui tend vers ≈ 123 °C pour une consigne de 160 °C et qui atteint 95 % de sa valeur finale vers 600 s](img/asv-etuve.svg)

**Sur le graphe.**

- **La courbe bleue.** En boucle ouverte, l'étuve a pris la moitié de son élévation finale à 600 s : c'est ce relevé qui donne $\tau$.
- **La courbe orange.** En boucle fermée, la réponse est plus rapide mais plafonne vers 123 °C.
- **Interprétation.** L'écart d'environ 37 °C avec la consigne de 160 °C est l'erreur statique de la correction proportionnelle.

## Exercice 6 — Le régulateur PI d'un four

**Difficulté : 4/5**

Le four de trempe est régulé à 850 °C par un régulateur PI qui calcule sa commande toutes les 10 s, avec $K_p = 2$ %/°C et $K_i = 0{,}1$ %/(°C·s). Le terme intégral part de 0. Le thermocouple mesure successivement 830, 838, 844 et 848 °C aux instants 0, 10, 20 et 30 s.

![Four de trempe régulé : un thermocouple mesure la température de l'enceinte ; le régulateur PI compare la mesure à la consigne de 850 °C toutes les 10 s et règle la puissance envoyée aux résistances](img/asv-montage.svg)

1. Calculer l'erreur à chaque instant.
2. Calculer le terme intégral $I_k = I_{k-1} + \varepsilon_k \, T_e$, puis la commande $u_k$, à chaque instant.
3. Pour se maintenir à 850 °C, le four a besoin de 40 % de puissance. Avec un correcteur P seul, quelle erreur resterait-il ? Et avec le PI ?

**Solution**

1. Les erreurs valent 20, 12, 6 et 2 °C.

2. Les aires cumulées valent 200, 320, 380 et 400 °C·s. Les commandes valent $40 + 20 = 60$ %, $24 + 32 = 56$ %, $12 + 38 = 50$ % et $4 + 40 = 44$ %.

3. Avec P seul, il faut une erreur pour produire 40 % : $2 \times \varepsilon = 40$, soit $\varepsilon = 20$ °C en permanence. Avec le PI, l'erreur tend vers 0 : le terme intégral, arrivé à 400 °C·s, fournit à lui seul $0{,}1 \times 400 = 40$ %.

::: demonstration

**Données.** Consigne : 850 °C ; $K_p = 2$ %/°C ; $K_i = 0{,}1$ %/(°C·s) ; $T_e = 10$ s ; $I_{-1} = 0$.

**On cherche.** L'erreur $\varepsilon_k$, le terme intégral $I_k$ et la commande $u_k$ à chaque instant, puis l'erreur permanente avec P seul et avec le PI.

**Raisonnement.** Démonstration directe : de la définition de l'erreur et de la relation de récurrence $I_k = I_{k-1} + \varepsilon_k \, T_e$ aux commandes, puis de l'équilibre $u = 40$ % à l'erreur permanente.

**Erreurs.** Par définition, $\varepsilon_k = \text{consigne} - \text{mesure}_k$ : $850 - 830 = 20$ ; $850 - 838 = 12$ ; $850 - 844 = 6$ ; $850 - 848 = 2$ °C.

:::: calcul Terme intégral
- [3] L'automate ajoute un rectangle à chaque calcul :

  $$I_k = I_{k-1} + \varepsilon_k \, T_e$$

- [4] $0 + 20 \times 10 = 200$ ; $200 + 12 \times 10 = 320$ ; $320 + 6 \times 10 = 380$ ; $380 + 2 \times 10 = 400$.
- [1] Les aires cumulées valent 200, 320, 380 et 400 °C·s.

::::

:::: calcul Commande du régulateur
- [3] La commande vaut :

  $$u_k = K_p \, \varepsilon_k + K_i \, I_k$$

- [4] À 0 s : $2 \times 20 + 0{,}1 \times 200 = 40 + 20 = 60$ %.
- [4] À 10 s : $24 + 32 = 56$ % ; à 20 s : $12 + 38 = 50$ % ; à 30 s : $4 + 40 = 44$ %.
- [1] Les commandes valent 60, 56, 50 et 44 %.

::::

**Correcteur P seul.** À l'équilibre, $u = K_p \, \varepsilon = 40$ %, donc $\varepsilon = 40 / 2 = 20$ °C : le four resterait à 830 °C. Avec le PI, à l'équilibre, $I_k$ ne varie plus : $\varepsilon_k \, T_e = I_k - I_{k-1} = 0$, donc l'erreur est nulle, et la commande vient du seul terme intégral : $K_i \, I = 40$ %, soit $I = 40 / 0{,}1 = 400$ °C·s.

**Conclusion.** Les erreurs valent 20, 12, 6 et 2 °C et les commandes 60, 56, 50 et 44 % ; le terme P s'efface pendant que le terme I monte vers 40 %, la puissance d'entretien. P seul laisserait 20 °C d'erreur ; le PI l'annule.

:::

```python run
consigne, kp, ki, te = 850, 2, 0.1, 10
mesures = [830, 838, 844, 848]    # en °C, toutes les 10 s

integrale = 0
for k, mesure in enumerate(mesures):
    erreur = consigne - mesure
    integrale += erreur * te
    terme_p, terme_i = kp * erreur, ki * integrale
    print(f"t = {k * te} s : ε = {erreur} °C, P = {terme_p} %, I = {terme_i:.0f} %, u = {terme_p + terme_i:.0f} %")
print(f"P seul : erreur permanente {40 / kp:.0f} °C")
```

![Commande du four aux instants 0, 10, 20 et 30 s : erreurs 20, 12, 6 et 2 °C ; terme P 40, 24, 12 et 4 % ; terme I 20, 32, 38 et 40 % ; commande totale 60, 56, 50 et 44 % ; le terme I prend le relais du terme P](img/asv-graphe-ex3.svg)

**Sur le schéma.**

- **Les parts bleues.** Le terme P suit l'erreur : 40, 24, 12, puis 4 %.
- **Les parts orange.** Le terme I accumule l'erreur : 20, 32, 38, puis 40 %.
- **Interprétation.** Quand la température arrive à la consigne, l'erreur s'annule mais la commande reste à 40 % : c'est le terme intégral qui la porte.

## Exercice 7 — Régler la chauffe d'un four de revenu (exercice pivot : correcteur P ou PI)

**Difficulté : 5/5**

**Énoncé.** Un four de revenu se comporte comme un premier ordre : gain statique $K = 12$ °C par % de commande, au-dessus de l'ambiante de 20 °C, et constante de temps $\tau = 1\,200$ s. La commande des résistances est bornée entre 0 et 100 %. La consigne est 820 °C, soit une élévation de 800 °C. Le cahier des charges demande une erreur finale de 8 °C au plus, une mise en température à 95 % en moins de 25 min, et une commande qui ne tremble pas : le thermocouple a un bruit de ±1 °C, qui ne doit pas faire varier la commande de plus de ±5 %.

![Exercice 7 : boucle de régulation du four de revenu ; la consigne de 820 °C est comparée à la mesure du thermocouple, le correcteur calcule la commande, bornée entre 0 et 100 %, qui alimente les résistances du four](img/asv-revenu.svg)

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : pour $0 < a < 1$, $e^{-t/\tau} = a$ équivaut à $t = -\tau \ln a = \tau \ln (1/a)$.

**Rappel.** [Équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) : la solution de $\tau \, y' + y = K u$ avec $y(0) = 0$ et $u$ constant est $y(t) = K u \left(1 - e^{-t/\tau}\right)$.

1. En boucle ouverte, quelle commande faut-il, et quel est le temps de réponse à 5 % ? Le cahier des charges est-il tenu ?
2. Avec un correcteur P, quel gain $K_p$ faut-il pour l'erreur de 8 °C ? Le bruit du thermocouple reste-t-il acceptable ?
3. Au démarrage, la commande demandée dépasse 100 % : les résistances chauffent à fond. Calculer l'instant où le four atteint 95 % de l'élévation, soit 760 °C au-dessus de l'ambiante.
4. Un correcteur PI de gain $K_p = 2$ %/°C convient-il ? Conclure.

**Solution**

1. **Boucle ouverte.** $u = 800 / 12 \approx 66{,}7$ % ; $t_{5\%} = 1\,200 \ln 20 \approx 3\,595$ s, soit ≈ 60 min : trop lent.
2. **Correcteur P.** $1 + K_p K \ge 800 / 8 = 100$, donc $K_p \ge 99 / 12 = 8{,}25$ %/°C. Le bruit de ±1 °C fait varier la commande de $\pm 8{,}25$ % : plus que ±5 %, refusé.
3. **Saturation.** À 100 %, $y(t) = 1\,200 (1 - e^{-t/1\,200})$ ; $y = 760$ °C pour $t = 1\,200 \ln (1\,200 / 440) \approx 1\,204$ s, soit ≈ 20 min, sous les 25 min.
4. **Correcteur PI.** Le terme intégral annule l'erreur finale ; avec $K_p = 2$ %/°C, le bruit ne fait varier la commande que de ±2 %, et la chauffe à fond dure aussi ≈ 20 min.

**Décision : correcteur PI avec $K_p = 2$ %/°C ; erreur finale nulle, mise en température en ≈ 20 min, commande stable à ±2 %.**

::: demonstration

**Données.** $K = 12$ °C/% ; $\tau = 1\,200$ s ; élévation visée 800 °C ; commande entre 0 et 100 % ; erreur ≤ 8 °C ; $t_{5\%} \le 1\,500$ s ; bruit ±1 °C, variation de commande ≤ ±5 %.

**On cherche.** Le correcteur qui tient les trois exigences du cahier des charges.

**Raisonnement.** Démonstration par disjonction des cas : on examine la boucle ouverte, le correcteur P, puis le correcteur PI, et on garde le seul qui tient les trois exigences.

**Étape 1, boucle ouverte.** En régime établi, $y_\infty = K u$, donc $u = 800 / 12 \approx 66{,}7$ %. Le temps de réponse vaut $\tau \ln 20 \approx 3\,595$ s, plus que 1 500 s : refusé.

**Étape 2, correcteur P.** L'erreur statique vaut $800 / (1 + K_p K)$ ; elle reste sous 8 °C si :

$$1 + K_p K \ge \frac{800}{8} = 100 \qquad K_p \ge \frac{99}{12} = 8{,}25 \text{ \%/°C}$$

Le terme P recopie le bruit multiplié par $K_p$ : ±1 °C donne ±8,25 % de commande, plus que ±5 % : refusé.

**Étape 3, durée de la chauffe à fond.** Tant que la commande est bornée à 100 %, le four suit $y(t) = 1\,200 \left(1 - e^{-t/1\,200}\right)$. On cherche $t$ tel que $y = 760$ °C :

$$e^{-t/1\,200} = \frac{1\,200 - 760}{1\,200} = \frac{440}{1\,200}$$

D'où $t = 1\,200 \ln (1\,200 / 440) \approx 1\,204$ s, soit ≈ 20 min.

**Étape 4, correcteur PI.** En régime établi, l'erreur est constante ; si elle n'était pas nulle, le terme intégral grandirait sans fin et la sortie ne serait pas établie. L'erreur finale est donc nulle. Avec $K_p = 2$ %/°C, le bruit fait varier la commande de ±2 % seulement. Au démarrage, $K_p \times 800 = 1\,600$ % : la commande est bornée à 100 % et la chauffe dure ≈ 1 204 s. Pendant cette chauffe, il faut bloquer le terme intégral : sinon il accumule l'erreur et fait dépasser la consigne à l'arrivée.

**Conclusion.** La boucle ouverte est trop lente et le correcteur P assez précis fait trembler la commande ; le correcteur PI de gain 2 %/°C annule l'erreur, garde la commande stable et amène le four à 95 % en environ 20 min.

:::

```python run
from math import log, exp

GAIN = 12                # °C par %
TAU_S = 1200
RISE_C = 800
MAX_ERROR_C = 8
MAX_TIME_S = 25 * 60
NOISE_C = 1
MAX_JITTER_PCT = 5
KP_PI = 2                # %/°C


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"boucle ouverte : u = {fr(RISE_C / GAIN)} % ; t5 = {fr(TAU_S * log(20), 0)} s")
kp_p = (RISE_C / MAX_ERROR_C - 1) / GAIN
print(f"correcteur P : Kp ≥ {fr(kp_p, 2)} %/°C ; bruit ±{fr(kp_p * NOISE_C, 2)} % "
      f"({'refusé' if kp_p * NOISE_C > MAX_JITTER_PCT else 'accepté'})")
full_power_rise = GAIN * 100
target = 0.95 * RISE_C
t_full = TAU_S * log(full_power_rise / (full_power_rise - target))
print(f"chauffe à fond : {fr(target, 0)} °C atteints à {fr(t_full, 0)} s "
      f"({fr(t_full / 60)} min ; limite {MAX_TIME_S} s)")
print(f"vérification : y({fr(t_full, 0)} s) = {fr(full_power_rise * (1 - exp(-t_full / TAU_S)))} °C")
print(f"correcteur PI : erreur finale 0 °C ; bruit ±{fr(KP_PI * NOISE_C, 0)} % ; "
      f"commande initiale demandée {fr(KP_PI * RISE_C, 0)} % -> bornée à 100 %")
```

![Exercice 7 : élévation de température du four ; en boucle ouverte à 66,7 %, la courbe tend vers 800 °C et n'atteint 760 °C qu'à ≈ 3 595 s ; à pleine puissance, la courbe tend vers 1 200 °C et atteint 760 °C à ≈ 1 204 s, avant la limite de 1 500 s](img/asv-revenu-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** En boucle ouverte, le four met environ 60 min à entrer dans la bande des 5 %.
- **La courbe rouge.** À pleine puissance, il atteint 760 °C vers 1 204 s : c'est la chauffe qu'impose le correcteur au démarrage.
- **Interprétation.** La saturation fixe la durée de la mise en température ; le choix entre P et PI se fait sur l'erreur finale et sur le bruit, et seul le PI tient les deux.

# Ce qu'il faut retenir

- La boucle fermée compare la consigne à la mesure ; le correcteur agit sur l'erreur.
  - $\boldsymbol{\varepsilon = \text{consigne} - \text{mesure}}$
- Un premier ordre atteint ≈ 63 % de sa valeur finale en $\tau$ et ≈ 95 % en $3\tau$.
  - $\boldsymbol{y(t) = y_\infty \left(1 - e^{-t/\tau}\right)}$
- Une correction proportionnelle laisse une erreur statique et rend la boucle plus rapide.
  - $\boldsymbol{\dfrac{\varepsilon}{\text{consigne}} = \dfrac{1}{1 + K_p K}}$
  - $\boldsymbol{\tau_{\text{bf}} = \dfrac{\tau}{1 + K_p K}}$
- Le PID agit sur le présent, le passé et la tendance de l'erreur ; le terme I annule l'erreur statique.
  - $\boldsymbol{u = K_p \, \varepsilon + K_i \int \varepsilon \, \mathrm{d}t + K_d \, \dfrac{\mathrm{d}\varepsilon}{\mathrm{d}t}}$
- Trop de P fait osciller, trop de I fait dépasser, trop de D suit le bruit : on règle les gains un par un.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'erreur d'une boucle | $\varepsilon = \text{consigne} - \text{mesure}$ | Les formules |
| Lire une réponse du premier ordre | $y = y_\infty (1 - e^{-t/\tau})$, $t_{5\%} = \tau \ln 20$ | Exercice 1 |
| Prévoir l'erreur d'une correction P | $\varepsilon / c = 1 / (1 + K_p K)$ | Exercice 2 |
| Trouver un temps de réponse | $t_{5\%} \approx 3\tau$, $\tau_{\text{bf}} = \tau / (1 + K_p K)$ | Exercice 3 |
| Calculer une commande PID | somme des termes P, I et D | Exemple travaillé |
| Séparer les termes d'un PID, juger le bruit | $K_d \, \Delta\varepsilon / \Delta t$ | Exercice 4 |
| Identifier un procédé et régler un gain P | $\tau = t_1 / \ln 2$, $K_p \ge (\tau / \tau_{\text{bf}} - 1) / K$ | Exercice 5 |
| Calculer un PI dans un automate | $I_k = I_{k-1} + \varepsilon_k T_e$ | Exercice 6 |
| Choisir entre P et PI avec une commande bornée | $t = \tau \ln \dfrac{K u_{\max}}{K u_{\max} - y}$ | Exercice 7 |
| Diagnostiquer une boucle | P oscille, I dépasse, D suit le bruit | Pièges classiques |

# Ressources et liens

- [Vidéos : boucle ouverte et boucle fermée (YouTube)](https://www.youtube.com/results?search_query=asservissement+boucle+ouverte+boucle+ferm%C3%A9e)
- [Vidéos : système du premier ordre, constante de temps (YouTube)](https://www.youtube.com/results?search_query=syst%C3%A8me+premier+ordre+constante+de+temps+r%C3%A9ponse+indicielle)
- [Vidéos : erreur statique et correcteur proportionnel (YouTube)](https://www.youtube.com/results?search_query=erreur+statique+correcteur+proportionnel)
- [Vidéos : le correcteur PID expliqué (YouTube)](https://www.youtube.com/results?search_query=correcteur+PID+expliqu%C3%A9+r%C3%A9gulation)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
