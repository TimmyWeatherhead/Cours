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

Exemple du cours (exercice 2) : un axe de machine, de constante de temps $\tau = 0{,}4$ s, part de l'arrêt pour atteindre 1 000 tr/min ; il tourne à ≈ 632 tr/min au bout de 0,4 s, et à ≈ 950 tr/min au bout de $3 \times 0{,}4 = 1{,}2$ s. Le **temps de réponse à 5 %** est l'instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale : il vaut ≈ $3\tau$, ici ≈ 1,2 s. Ce critère de rapidité n'est pas au programme de physique-chimie de Terminale : il est employé après le bac, en BUT GMP, dans ce cours.
:::

::: niveau BAC+1
La **constante de temps** $\tau$, en secondes, mesure la lenteur du système. En $t = \tau$, $y(\tau) = y_\infty \left(1 - e^{-1}\right) \approx 0{,}63 \, y_\infty$ : la sortie a parcouru ≈ 63 % du chemin ; en $t = 3\tau$, $1 - e^{-3} \approx 0{,}95$, soit ≈ 95 %. Le **temps de réponse à 5 %**, instant à partir duquel la sortie reste à moins de 5 % de sa valeur finale, vaut donc $\tau \ln 20 \approx 3\tau$. Sur la figure ci-dessous, $\tau = 0{,}5$ s : ≈ 63 % à 0,5 s, ≈ 95 % à 1,5 s ; pour l'axe de l'exercice 2, $\tau = 0{,}4$ s donne un temps de réponse de ≈ $3 \times 0{,}4 = 1{,}2$ s.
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

Le temps de réponse à 5 % est l'instant où $y = 0{,}95 \, y_\infty$ ; on l'arrondit à $3\tau$ (calcul détaillé à l'exercice 2) :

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

## Exercice 1 — L'erreur statique d'un convoyeur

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

## Exercice 2 — Boucle ouverte contre boucle fermée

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

## Exercice 3 — Le régulateur PI d'un four (exercice pivot : le terme intégral prend le relais)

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
| Prévoir l'erreur d'une correction P | $\varepsilon / c = 1 / (1 + K_p K)$ | Exercice 1 |
| Trouver un temps de réponse | $t_{5\%} \approx 3\tau$, $\tau_{\text{bf}} = \tau / (1 + K_p K)$ | Exercice 2 |
| Calculer une commande PID | somme des termes P, I et D | Exemple travaillé |
| Calculer un PI dans un automate | $I_k = I_{k-1} + \varepsilon_k T_e$ | Exercice 3 |
| Diagnostiquer une boucle | P oscille, I dépasse, D suit le bruit | Pièges classiques |

# Ressources et liens

- [Vidéos : boucle ouverte et boucle fermée (YouTube)](https://www.youtube.com/results?search_query=asservissement+boucle+ouverte+boucle+ferm%C3%A9e)
- [Vidéos : système du premier ordre, constante de temps (YouTube)](https://www.youtube.com/results?search_query=syst%C3%A8me+premier+ordre+constante+de+temps+r%C3%A9ponse+indicielle)
- [Vidéos : erreur statique et correcteur proportionnel (YouTube)](https://www.youtube.com/results?search_query=erreur+statique+correcteur+proportionnel)
- [Vidéos : le correcteur PID expliqué (YouTube)](https://www.youtube.com/results?search_query=correcteur+PID+expliqu%C3%A9+r%C3%A9gulation)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
