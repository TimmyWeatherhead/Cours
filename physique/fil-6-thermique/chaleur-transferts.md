---
id: Timmy-PHY-THE-CTRA-001
titre: Chaleur et transferts thermiques
niveau: avance
classe: BAC+1
tags: [but-gmp, chaleur, capacité thermique, conduction, convection, rayonnement, bilan thermique, constante de temps]
ordre: 2
resume: La chaleur est de l'énergie qui voyage d'un corps chaud vers un corps froid, par conduction, convection ou rayonnement. Le bilan thermique d'une machine se compte comme un bilan de puissance ; la température monte jusqu'à l'équilibre θ = θ air + P / (h S), avec une constante de temps τ = m c / (h S).
---

> **Fil rouge 6 (thermique)** · **Vient de** : [dilatation thermique](dilatation-thermique.md) (Tle) et [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md) (fil 3) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) et [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [incertitude thermique de mesure](incertitude-thermique-mesure.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R1.08 « Ingénierie des systèmes cyberphysiques » (énergie électrique, actionneurs) : les transferts thermiques ne sont pas nommés dans ce programme

# Ce que la notion représente

## Chaleur et température

<!-- zone-niveau chaleur-temperature : Première → BAC+1 -->
::: niveau Première
Au collège, on a vu que l'énergie existe sous plusieurs formes, dont l'énergie thermique, et qu'elle peut être transférée d'un système à un autre. En Seconde, lors des changements d'état, on a identifié le sens du **transfert thermique** : la glace qui fond reçoit de l'énergie de ce qui l'entoure. On appelle **chaleur** l'énergie qui passe ainsi d'un corps à un autre **parce que leurs températures diffèrent**. Comme toute énergie, elle se mesure en joules (J).

La **température** est l'une des grandeurs qui décrivent l'état d'un corps à notre échelle, comme la masse volumique et la pression d'un fluide vues en Première. Elle est liée au comportement des entités microscopiques qui le constituent : elles s'agitent d'autant plus que le corps est chaud. On la repère en degrés Celsius (°C) ; les physiciens emploient aussi le **kelvin** (K), avec $T = \theta + 273{,}15$. L'air de l'atelier, à 20 °C, est à ≈ 293 K ; la porte d'un four, à 300 °C, est à ≈ 573 K.

Le mot « chaleur », le kelvin et le lien entre la température et l'agitation des constituants sont au programme de physique-chimie de Première STI2D. Dans la voie générale, ils ne sont pas au programme de Première : le kelvin sert en Terminale, avec le modèle du gaz parfait, et l'énergie échangée à cause d'un écart de température y est appelée transfert thermique.
:::

::: niveau Terminale
Le premier principe de la thermodynamique, vu en Terminale, distingue la variation d'**énergie interne** $\Delta U$ d'un système des énergies qu'il échange avec l'extérieur : le travail $W$ et le **transfert thermique** $Q$, avec $\Delta U = W + Q$. Ce cours appelle **chaleur** le transfert thermique : l'énergie qui passe d'un corps à un autre parce que leurs températures diffèrent, spontanément du plus chaud vers le plus froid. Elle se mesure en joules.

La **température** décrit l'état du système. On la repère en degrés Celsius, $\theta$, ou on l'exprime en kelvins, $T = \theta + 273{,}15$, l'échelle de l'équation d'état du gaz parfait : la porte d'un four à 300 °C est à ≈ 573 K, l'air de l'atelier à 20 °C est à ≈ 293 K.
:::

::: niveau BAC+1
La **chaleur** est de l'énergie qui passe d'un corps à un autre parce que leurs températures diffèrent. Elle se mesure en joules. La **température** décrit l'état du corps, en degrés Celsius ou en kelvins.
:::

<!-- zone-niveau capacite-thermique : Première → BAC+1 -->
::: niveau Première
Pour élever la température d'une pièce, il faut lui apporter de l'énergie. Cette énergie est proportionnelle à la masse de la pièce et à l'élévation de température, et elle dépend du matériau. Pour chaque matériau, on note $c$ l'énergie qu'il faut pour élever de 1 °C la température de 1 kg : c'est sa **capacité thermique massique**, en joules par kilogramme et par kelvin, J/(kg·K). Un écart de 1 °C est aussi un écart de 1 K : on peut lire « joules par kilogramme et par degré ».

Exemple du cours : 1 kg d'acier demande 460 J pour 1 °C, 1 kg d'eau 4 186 J, soit $4\,186 \div 460 = 9{,}1$ fois plus. La carcasse en acier de 45 kg du moteur de l'exemple travaillé demande $45 \times 460 = 20\,700$ J pour chaque degré. C'est pourquoi on refroidit les machines avec des circuits d'eau : à masse égale et pour le même échauffement, l'eau emporte environ neuf fois plus d'énergie que l'acier.

La capacité thermique massique est au programme de physique-chimie de Première STI2D. Dans la voie générale, elle n'est pas au programme de Première : le programme de Terminale y introduit la capacité thermique d'un système incompressible, sans nommer la capacité thermique massique.
:::

::: niveau Terminale
Pour un système incompressible, solide ou liquide, la variation d'énergie interne est proportionnelle à la variation de température : $\Delta U = C \, \Delta\theta$, où $C$ est la **capacité thermique** du système, en J/K. Pour un corps homogène de masse $m$, $C = m \, c$, où $c$ est la **capacité thermique massique** du matériau, en J/(kg·K). Sans travail échangé, le premier principe donne $Q = \Delta U = m \, c \, \Delta\theta$.

Exemple du cours : $c = 460$ J/(kg·K) pour l'acier et $c = 4\,186$ J/(kg·K) pour l'eau. À masse égale, l'eau demande $4\,186 \div 460 = 9{,}1$ fois plus d'énergie que l'acier pour le même échauffement : c'est pourquoi on refroidit les machines avec des circuits d'eau.

Le programme de Terminale générale parle de la capacité thermique $C$ du système, sans nommer la capacité thermique massique $c$ : celle-ci est au programme de physique-chimie de Première STI2D.
:::

::: niveau BAC+1
Pour élever la température d'une pièce, il faut lui apporter une énergie proportionnelle à sa masse et à sa **capacité thermique massique** $c$. L'eau en demande environ neuf fois plus que l'acier à masse égale : c'est pourquoi on refroidit les machines avec des circuits d'eau.
:::

::: facile
La chaleur est de l'énergie qui voyage.
Elle va toujours du chaud vers le froid.
La température dit si un objet est chaud ou froid.
Une grosse pièce met longtemps à chauffer.
:::

## Trois chemins pour la chaleur

<!-- zone-niveau modes-de-transfert : Première → BAC+1 -->
::: niveau Première
La chaleur quitte une machine chaude par trois chemins, appelés **modes de transfert thermique** :

- la **conduction** : la chaleur traverse la matière, sans que celle-ci se déplace, de la partie chaude vers la partie froide qui la touche, comme du moteur vers le bâti qui le porte ;
- la **convection** : un fluide qui circule, de l'air ou de l'eau, emporte la chaleur avec lui, comme l'air réchauffé qui monte autour d'un moteur ;
- le **rayonnement** : tout corps chaud émet un rayonnement, comme on l'a vu en Seconde avec le spectre de la lumière émise par un corps chaud ; ce rayonnement transporte l'énergie à distance, sans contact, même dans le vide. C'est ainsi que le Soleil chauffe la Terre, et que la porte d'un four à 300 °C chauffe le visage de l'opérateur.

Les trois ne font passer de la chaleur d'un corps à l'autre que s'il y a un écart de température. Sans écart, rien ne passe par conduction ni par convection ; par rayonnement, chaque corps émet encore, mais il reçoit autant d'énergie qu'il en émet : le bilan est nul. Exemple du cours : à travers une plaque d'acier de 10 mm d'épaisseur et de 0,02 m², un écart de 10 °C fait passer 1 000 W, c'est-à-dire 1 000 J chaque seconde ; à travers la même épaisseur de laine de roche, seulement 0,8 W. L'acier conduit bien la chaleur, la laine de roche isole.

Les trois modes de transfert sont décrits en Première STI2D. Dans la voie générale, ils ne sont pas au programme de Première : ils sont étudiés en Terminale.
:::

::: niveau Terminale
Le programme de Terminale distingue trois modes de transfert thermique :

- la **conduction**, de proche en proche à travers la matière, sans déplacement de matière, par exemple du moteur vers le bâti ;
- la **convection**, avec un déplacement du fluide qui emporte l'énergie, comme l'air qui monte autour d'un moteur ;
- le **rayonnement**, émis par tout corps chaud et qui transporte l'énergie à distance, sans support matériel.

Chacun se chiffre par un **flux thermique** $\Phi$, l'énergie transférée par seconde, en watts : c'est une puissance. Pour la conduction à travers une paroi, $\Phi = \dfrac{\theta_1 - \theta_2}{R_{\text{th}}}$, où $R_{\text{th}}$ est la **résistance thermique** de la paroi, en K/W ; pour une paroi plane d'épaisseur $e$, de surface $S$ et de conductivité thermique $\lambda$, $R_{\text{th}} = \dfrac{e}{\lambda \, S}$. Exemple du cours, une plaque de 10 mm et de 0,02 m² avec un écart de 10 °C : en acier, $R_{\text{th}} = 0{,}01$ K/W et $\Phi = 1\,000$ W ; en laine de roche, $R_{\text{th}} = 12{,}5$ K/W et $\Phi = 0{,}8$ W. Sans écart de température, le flux de conduction est nul ; par rayonnement, chaque corps émet encore, mais il reçoit autant qu'il émet : le flux net est nul.

La relation entre le flux, la résistance thermique et l'écart de température est au programme de Terminale générale ; le calcul de $R_{\text{th}}$ à partir de l'épaisseur et de la conductivité thermique figure dans celui de Terminale STI2D.
:::

::: niveau BAC+1
La chaleur quitte une machine chaude par trois chemins :

- la **conduction**, à travers la matière, par le contact avec le bâti ;
- la **convection**, emportée par un fluide qui circule, comme l'air qui monte autour d'un moteur ;
- le **rayonnement**, émis à distance par tout corps chaud, sans contact.

Les trois sont pilotés par un écart de température : sans écart, le transfert net est nul. Par rayonnement, chaque corps émet encore, mais il reçoit autant qu'il émet.
:::

![Les trois modes de transfert de la chaleur d'un moteur chaud : conduction vers le bâti par le contact, convection vers l'air qui monte en se réchauffant, rayonnement vers le mur à distance](img/chl-modes.svg)

```mermaid
flowchart TB
    S["Machine chaude<br/>pertes d'énergie"] --> C1["Conduction<br/>par le contact"]
    S --> C2["Convection<br/>par l'air ou l'eau"]
    S --> C3["Rayonnement<br/>à distance"]
    C1 --> A["Milieu<br/>plus froid"]
    C2 --> A
    C3 --> A
```

> **À retenir** : la chaleur va toujours du chaud vers le froid, et d'autant plus vite que l'écart de température est grand.

::: facile
La chaleur sort d'une machine par 3 chemins.
Elle passe par les pièces qui se touchent.
Elle part avec l'air qui bouge.
Elle s'envole aussi à distance, comme la chaleur du soleil.
:::

## Le bilan : un réservoir qui se remplit et fuit

<!-- zone-niveau bilan-equilibre : Première → BAC+1 -->
::: niveau Première
Une machine qui fonctionne dissipe une puissance, par frottements ou par effet Joule. En Première, on a vu l'effet Joule dans les conducteurs ohmiques et le bilan de puissance d'un convertisseur, dont le rendement est inférieur à 1 : le moteur du convoyeur de l'exemple travaillé perd ainsi ≈ 589 W en chaleur. Cette énergie s'accumule dans la machine comme l'eau dans un réservoir : la température monte.

Avec la relation entre énergie, puissance et durée vue au collège, $E = P \times \Delta t$ : la broche de l'exercice 6, qui dissipe 250 W, reçoit $250 \times 60 = 15\,000$ J par minute. Il faut $12 \times 460 = 5\,520$ J pour élever de 1 °C son ensemble mobile en acier : si rien ne s'échappait, elle chaufferait au début de $15\,000 \div 5\,520 \approx 2{,}7$ °C par minute.

Mais plus la machine est chaude, plus elle cède de chaleur à l'air : la broche cède 7,5 W pour chaque degré d'écart avec l'air de l'atelier, à 20 °C. La température cesse de monter quand la puissance évacuée égale la puissance dissipée : $7{,}5 \times (\theta - 20) = 250$, soit un écart $\theta - 20 \approx 33{,}3$ °C et $\theta \approx 53{,}3$ °C. C'est l'**équilibre thermique** : ce qui entre égale ce qui sort, et le niveau du réservoir ne bouge plus. Ce bilan thermique n'est pas au programme de physique-chimie de Première générale : il est fait en Terminale générale.
:::

::: niveau Terminale
On applique le premier principe à la machine, système incompressible, pendant une courte durée $\mathrm{d}t$. Elle reçoit l'énergie $P \, \mathrm{d}t$ dissipée par frottements ou par effet Joule ; elle cède à l'air le transfert thermique $h \, S \, (\theta - \theta_{\text{air}}) \, \mathrm{d}t$, d'après la **loi phénoménologique de Newton**, l'air de l'atelier jouant le rôle d'un thermostat. Sa température obéit donc à une équation différentielle linéaire du premier ordre, à second membre constant :

$$m \, c \, \frac{\mathrm{d}\theta}{\mathrm{d}t} = P - h \, S \, (\theta - \theta_{\text{air}})$$

La température monte, puis se stabilise quand sa dérivée s'annule, c'est-à-dire quand la puissance évacuée égale la puissance dissipée : c'est l'**équilibre thermique**. Exemple du cours (exercice 6) : la broche dissipe 250 W avec $h S = 7{,}5$ W/K dans un air à 20 °C ; elle se stabilise à $20 + 250 \div 7{,}5 \approx 53{,}3$ °C. Elle s'en approche en quelques fois le temps caractéristique $\tau = m c / (h S) = 5\,520 \div 7{,}5 = 736$ s, que ce cours appelle constante de temps.
:::

::: niveau BAC+1
Une machine qui fonctionne dissipe une puissance, par frottements ou par effet Joule. Cette puissance remplit un réservoir d'énergie : la température monte. Mais plus la machine est chaude, plus elle cède de chaleur à l'air. La température se stabilise quand la puissance évacuée égale la puissance dissipée : c'est l'**équilibre thermique**.
:::

![Image du bilan thermique : un réservoir se remplit par la puissance dissipée et se vide par les transferts ; le niveau représente la température ; l'équilibre est atteint quand ce qui entre égale ce qui sort](img/chl-reservoir.svg)

::: facile
Une machine qui tourne produit de la chaleur.
Elle chauffe, puis elle perd de la chaleur dans l'air.
Au bout d'un moment, elle perd autant qu'elle produit.
Sa température reste alors stable.
:::

# Les formules

## Énergie et capacité thermique

$$Q = m \, c \, \Delta\theta$$

**Ce que cela représente.**

- **Données.** 500 kg d'huile de trempe, $c = 2\,000$ J/(kg·K), refroidis de 80 °C à 40 °C.
- **Méthode.** On multiplie la masse, la capacité thermique massique et l'écart de température.
- **Résultat.** $Q = 500 \times 2\,000 \times 40 = 40$ MJ à évacuer.
- **Interprétation.** Le produit $m c$, en J/K, est l'inertie thermique du corps : plus il est grand, plus la température bouge lentement.

## Les trois modes de transfert

$$P_{\text{cond}} = \lambda \, \frac{S}{e} \, \Delta\theta \qquad P_{\text{conv}} = h \, S \, \Delta\theta \qquad P_{\text{ray}} = \varepsilon \, \sigma \, S \left(T_1^4 - T_2^4\right)$$

**Ce que cela représente.**

- **Données.** Une paroi de 0,02 m² et 10 mm d'épaisseur, 10 °C d'écart, en acier ($\lambda = 50$ W/(m·K)) ou en laine de roche ($\lambda = 0{,}04$ W/(m·K)) ; puis la porte d'un four, 0,5 m², $\varepsilon = 0{,}8$, à 300 °C dans un atelier à 20 °C.
- **Méthode.** Conduction : $P_{\text{cond}} = \lambda S \Delta\theta / e$, avec $e = 0{,}01$ m ; rayonnement : températures absolues, $T_1 \approx 573$ K et $T_2 \approx 293$ K, $\sigma = 5{,}67 \times 10^{-8}$ W/(m²·K⁴).
- **Résultat.** L'acier conduit 1 000 W, la laine de roche 0,8 W ; la porte du four rayonne ≈ 2,28 kW :

  $$P_{\text{cond}} = \frac{50 \times 0{,}02 \times 10}{0{,}01} = 1\,000 \text{ W} \qquad P_{\text{cond}} = \frac{0{,}04 \times 0{,}02 \times 10}{0{,}01} = 0{,}8 \text{ W}$$

  $$P_{\text{ray}} = 0{,}8 \times 5{,}67 \times 10^{-8} \times 0{,}5 \times \left(573^4 - 293^4\right) \approx 2{,}28 \times 10^{3} \text{ W}$$

- **Interprétation.** Le rayonnement croît comme la puissance quatrième de la température absolue : négligeable pour une machine tiède, il domine pour un four.

![Conduction à travers une paroi de 0,02 m² et 10 mm d'épaisseur pour un écart de 10 °C : 1 000 W à travers l'acier, λ = 50 W/(m·K) ; 0,8 W à travers la laine de roche, λ = 0,04 W/(m·K)](img/chl-isolant.svg)

## Bilan, équilibre et constante de temps

Le bilan d'une machine qui dissipe $P$ et cède sa chaleur par convection s'écrit :

$$m \, c \, \frac{\mathrm{d}\theta}{\mathrm{d}t} = P - h \, S \, (\theta - \theta_{\text{air}})$$

Sa solution, partant de la température de l'air, est un premier ordre. C'est l'équation $y' + a\,y = b$ démontrée dans le cours [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), avec $y = \theta$, $a = \dfrac{h S}{m c}$ et $b = \dfrac{P + h S \, \theta_{\text{air}}}{m c}$ : l'équilibre $\dfrac{b}{a}$ vaut $\theta_{\text{air}} + \dfrac{P}{h S}$ et $\tau = \dfrac{1}{a}$ :

$$\theta(t) = \theta_{\text{air}} + \frac{P}{h S} \left(1 - e^{-t/\tau}\right) \qquad \tau = \frac{m \, c}{h \, S}$$

**Ce que cela représente.**

- **Données.** Une broche dissipe 250 W ; $h S = 7{,}5$ W/K ; $m c = 5\,520$ J/K ; air à 20 °C.
- **Méthode.** À l'équilibre, la dérivée est nulle : $P = h S (\theta - 20)$.
- **Résultat.** $\theta_{\text{éq}} = \theta_{\text{air}} + P / (h S) = 20 + 250 / 7{,}5 \approx 53{,}3$ °C et $\tau = m c / (h S) = 5\,520 / 7{,}5 = 736$ s.
- **Interprétation.** L'équilibre dit où la machine finira ; la constante de temps dit quand : ≈ 63 % de l'échauffement en $\tau$, ≈ 95 % en $3\tau$.

![Équilibre thermique de la broche : la puissance dissipée, 250 W, est constante ; la puissance évacuée vaut h S (θ − 20) = 7,5 × (θ − 20) ; les deux droites se coupent à θ ≈ 53,3 °C](img/chl-bilan.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $Q$ | énergie thermique, en J | 40 MJ pour refroidir un bain d'huile |
| $m$ | masse, en kg | 12 kg pour l'ensemble mobile d'une broche |
| $c$ | capacité thermique massique, en J/(kg·K) | acier : 460 ; eau : 4 186 ; huile : 2 000 |
| $\lambda$ | conductivité thermique, en W/(m·K) | acier : 50 ; laine de roche : 0,04 |
| $h$ | coefficient de convection, en W/(m²·K) | air calme : 5 à 10 ; air soufflé : 25 à 100 |
| $S$ | surface d'échange, en m² | 0,15 m² pour une broche |
| $\varepsilon$, $\sigma$ | émissivité, constante de Stefan-Boltzmann | 0,8 ; $5{,}67 \times 10^{-8}$ W/(m²·K⁴) |
| $\tau$ | constante de temps, en s | 736 s pour une broche refroidie par l'air |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dilatation<br/>thermique (Tle)"] --> N["Chaleur et<br/>transferts (BUT)"]
    B["Bilans de<br/>puissance (fil 3)"] --> N
    M["Moteurs<br/>électriques (fil 5)"] --> N
    E["Équations<br/>différentielles (maths)"] --> N
    N --> I["Incertitude thermique<br/>de mesure (BUT)"]
    N --> A["Asservissements<br/>(fil 5)"]
    click D href "dilatation-thermique.md"
    click B href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
    click M href "../fil-5-electricite-signaux/electromecanique-moteurs.md"
    click E href "../../mathematiques/fil-1-linearite/equations-differentielles.md"
    click I href "incertitude-thermique-mesure.md"
    click A href "../fil-5-electricite-signaux/asservissements.md"
```

La [dilatation](dilatation-thermique.md) disait ce que fait un écart de température ; ce cours dit d'où il vient et combien de temps il met à s'installer. Les pertes comptées dans les [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md) et dans les [moteurs électriques](../fil-5-electricite-signaux/electromecanique-moteurs.md) deviennent ici la puissance qui chauffe.

Le bilan est une [équation différentielle](../../mathematiques/fil-1-linearite/equations-differentielles.md) du premier ordre, la même que la réponse d'un système dans les [asservissements](../fil-5-electricite-signaux/asservissements.md) : l'inertie thermique $m c$ joue le rôle de l'inertie. La suite du fil : l'[incertitude thermique de mesure](incertitude-thermique-mesure.md) chiffre l'effet de ces écarts sur le contrôle des pièces.

# Exemple travaillé

**Le moteur du convoyeur du fil 5 perd ≈ 589 W.** Sa carcasse en acier pèse 45 kg, $c = 460$ J/(kg·K) ; ses ailettes échangent avec l'air de l'atelier, à 20 °C, avec $h S = 16$ W/K. On cherche la température d'équilibre et le temps de mise en température.

**Étape 1, l'inertie thermique.**

$$m \, c = 45 \times 460 = 20\,700 \text{ J/K}$$

**Étape 2, l'équilibre.**

$$\theta_{\text{éq}} = \theta_{\text{air}} + \frac{P}{h S} = 20 + \frac{589}{16} \approx 20 + 36{,}8 = 56{,}8 \text{ °C}$$

**Étape 3, la constante de temps.**

$$\tau = \frac{m \, c}{h \, S} = \frac{20\,700}{16} \approx 1\,294 \text{ s} \approx 21{,}6 \text{ min}$$

**Étape 4, le temps de mise en température.** Le moteur atteint ≈ 95 % de son échauffement en $3\tau \approx 64{,}7$ min :

$$\theta(3\tau) = \theta_{\text{air}} + \frac{P}{h S} \left(1 - e^{-3}\right) \approx 20 + 36{,}8 \times 0{,}950 \approx 55{,}0 \text{ °C}$$

La carcasse reste loin des 130 °C admis par un bobinage de classe B : le refroidissement par ailettes suffit.

![Échauffement du moteur du convoyeur : θ(t) ≈ 20 + 36,8 × (1 − e^(−t/τ)) avec τ ≈ 21,6 min ; ≈ 43,3 °C à τ, ≈ 55,0 °C à 3τ ≈ 64,7 min, équilibre à ≈ 56,8 °C](img/chl-graphe-ex.svg)

**Sur le graphe.**

- **La courbe rouge.** La température monte vite au début, puis ralentit en approchant de l'équilibre.
- **Les points orange.** ≈ 43,3 °C à $\tau$, ≈ 55,0 °C à $3\tau$.
- **Interprétation.** Une heure après le démarrage, le moteur est pratiquement à sa température de régime.

# Pièges classiques

> **Piège classique** : confondre chaleur et température. À puissance égale, une grosse masse d'acier chauffe lentement : sa température ne dit pas, à elle seule, combien d'énergie elle a reçue.

> **Piège n°2** : mettre des degrés Celsius dans la loi du rayonnement. $T_1^4 - T_2^4$ exige des kelvins : $300^4 - 20^4$ au lieu de $573^4 - 293^4$ donne un résultat ≈ 12 fois trop petit.

> **Piège n°3** : oublier la constante de temps. L'équilibre dit où la machine finira, pas quand. Des pièces contrôlées le matin sur une machine froide ne décrivent pas la production de l'après-midi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Préchauffer une pièce avant soudage

**Difficulté : 1/5**

**Énoncé.** Avant de la souder, on préchauffe une pièce d'acier de 8 kg, de 20 °C à 180 °C, avec un brûleur qui lui transmet 2 kW. La capacité thermique massique de l'acier vaut $c = 460$ J/(kg·K). On néglige les pertes pendant la chauffe.

1. Calculer l'énergie à fournir à la pièce.
2. Calculer la durée de la chauffe.

**Solution**

1. **Énergie.** $Q = 8 \times 460 \times 160 = 588\,800$ J, soit ≈ 589 kJ.
2. **Durée.** $t = Q / P = 588\,800 / 2\,000 \approx 294$ s, soit ≈ 4,9 min.

::: demonstration

**Données.** $m = 8$ kg ; $c = 460$ J/(kg·K) ; de 20 °C à 180 °C ; $P = 2\,000$ W.

**On cherche.** L'énergie $Q$ à fournir et la durée $t$ de la chauffe.

**Raisonnement.** Démonstration directe : on applique $Q = m c \Delta\theta$, puis la relation entre énergie, puissance et durée.

**Étape 1, énergie.** L'écart de température vaut $\Delta\theta = 180 - 20 = 160$ °C :

$$Q = m \, c \, \Delta\theta = 8 \times 460 \times 160 = 588\,800 \text{ J}$$

**Étape 2, durée.** Sans pertes, toute la puissance du brûleur chauffe la pièce :

$$t = \frac{Q}{P} = \frac{588\,800}{2\,000} \approx 294 \text{ s}$$

**Conclusion.** Il faut fournir environ 589 kJ à la pièce, soit un peu moins de 5 min de chauffe à 2 kW.

:::

```python run
MASS_KG = 8
HEAT_CAPACITY = 460       # J/(kg·K)
START_C = 20
TARGET_C = 180
POWER_W = 2000


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


energy = MASS_KG * HEAT_CAPACITY * (TARGET_C - START_C)
duration = energy / POWER_W
print(f"énergie : {fr(energy)} J ; durée : {fr(duration)} s, soit {fr(duration / 60, 1)} min")
```

![Exercice 1 : température de la pièce pendant le préchauffage, droite de 20 °C à 180 °C en ≈ 294 s ; pente ≈ 0,54 °C/s](img/chl-prechauffage.svg)

**Sur le graphe.**

- **La droite rouge.** Sans pertes, la température monte à vitesse constante, $P / (m c) \approx 0{,}54$ °C par seconde.
- **Le point d'arrivée.** La pièce atteint 180 °C au bout de ≈ 294 s.
- **Interprétation.** En réalité, la pièce perd de la chaleur en chauffant : la droite s'incurve et la chauffe dure un peu plus.

## Exercice 2 — L'armoire électrique

**Difficulté : 2/5**

Une armoire électrique dissipe 150 W dans un atelier à 25 °C. Ses parois échangent par convection naturelle : $h = 10$ W/(m²·K), $S = 2{,}5$ m².

1. Calculer sa température d'équilibre.
2. Un ventilateur porte $h$ à 60 W/(m²·K). Nouvelle température d'équilibre ?
3. Par combien l'échauffement est-il divisé ?

**Solution**

1. $h S = 25$ W/K, donc $\theta = 25 + 150 / 25 = 31$ °C.

2. $h S = 150$ W/K, donc $\theta = 25 + 150 / 150 = 26$ °C.

3. L'échauffement passe de 6 °C à 1 °C : il est divisé par 6, comme $h$ est multiplié par 6.

::: demonstration

**Données.** $P = 150$ W ; $\theta_{\text{air}} = 25$ °C ; $S = 2{,}5$ m² ; $h = 10$ puis 60 W/(m²·K).

**On cherche.** Les deux températures d'équilibre $\theta$, puis le rapport des échauffements $\theta - \theta_{\text{air}}$.

**Raisonnement.** Démonstration directe : du bilan de puissance à l'équilibre à la température, puis application numérique.

:::: calcul Températures d'équilibre
- [3] À l'équilibre, la température ne varie plus : la puissance évacuée par convection égale la puissance dissipée.

  $$P = h \, S \, (\theta - \theta_{\text{air}})$$

- [4] On divise les deux membres par $h S$, qui est strictement positif :

  $$\theta - \theta_{\text{air}} = \frac{P}{h S}$$

- [3] On ajoute $\theta_{\text{air}}$ aux deux membres :

  $$\theta = \theta_{\text{air}} + \frac{P}{h S}$$

- [4] Sans ventilateur : $h S = 10 \times 2{,}5 = 25$ W/K et $\theta = 25 + 150 / 25 = 31$ °C.
- [4] Avec ventilateur : $h S = 60 \times 2{,}5 = 150$ W/K et $\theta = 25 + 150 / 150 = 26$ °C.
- [2] Échauffements : $\theta - \theta_{\text{air}} = 31 - 25 = 6$ °C, puis $26 - 25 = 1$ °C.
- [4] Le rapport des échauffements ne dépend que de $h$, car $P$ et $S$ sont les mêmes :

  $$\frac{P / (h_1 S)}{P / (h_2 S)} = \frac{h_2}{h_1} = \frac{60}{10} = 6$$

- [1] L'échauffement est divisé par 6.

::::

**Conclusion.** L'armoire se stabilise à 31 °C sans ventilateur et à 26 °C avec : l'échauffement passe de 6 °C à 1 °C.

:::

```python run
puissance, air, surface = 150, 25, 2.5

for nom, h in (("sans ventilateur", 10), ("avec ventilateur", 60)):
    theta = air + puissance / (h * surface)
    print(f"{nom} : h S = {h * surface:.0f} W/K, équilibre {theta:.0f} °C")
```

![Armoire électrique dissipant 150 W dans un atelier à 25 °C : sans ventilateur, h S = 25 W/K et l'équilibre est à 31 °C ; avec ventilateur, h S = 150 W/K et l'équilibre est à 26 °C](img/chl-graphe-ex1.svg)

**Sur le graphe.**

- **La droite orange.** La puissance dissipée, 150 W, ne dépend pas de la température.
- **Les droites bleue et verte.** La puissance évacuée croît avec la température, d'autant plus vite que $h S$ est grand.
- **Interprétation.** L'équilibre est au croisement : la pente de la droite verte, six fois plus forte, ramène le croisement près de 25 °C.

## Exercice 3 — Le bain d'huile de trempe

**Difficulté : 3/5**

Un bain de 500 kg d'huile, $c = 2\,000$ J/(kg·K), sort de trempe à 80 °C. On veut le ramener à 40 °C avec un échangeur qui évacue 25 kW.

1. Quelle énergie faut-il évacuer ?
2. Combien de temps faut-il, si la puissance de l'échangeur reste constante ?

**Solution**

1. $Q = 500 \times 2\,000 \times 40 = 40\,000\,000$ J, soit 40 MJ.

2. $t = Q / P = 40\,000\,000 / 25\,000 = 1\,600$ s, soit ≈ 27 min. En réalité, la puissance d'un échangeur baisse quand l'huile refroidit : 27 min est une durée minimale, utile pour planifier l'atelier.

::: demonstration

**Données.** $m = 500$ kg ; $c = 2\,000$ J/(kg·K) ; de 80 °C à 40 °C ; $P = 25\,000$ W.

**On cherche.** L'énergie $Q$ à évacuer, puis la durée $t$ du refroidissement.

**Raisonnement.** Démonstration directe : énergie d'un corps qui change de température, puis relation entre énergie, puissance et durée.

:::: calcul Énergie et durée
- [3] L'huile ne change pas d'état : l'énergie qu'elle cède est proportionnelle à sa masse et à l'écart de température ; à puissance constante, $Q = P \, t$.

  $$Q = m \, c \, \Delta\theta \qquad t = \frac{Q}{P}$$

- [4] L'écart de température vaut $\Delta\theta = 80 - 40 = 40$ °C ; $Q$ est l'énergie cédée par le bain.
- [4] $Q = 500 \times 2\,000 \times 40 = 40\,000\,000$ J.
- [4] $t = 40\,000\,000 / 25\,000 = 1\,600$ s, et $1\,600 / 60 \approx 26{,}7$ min.
- [1] Il faut évacuer 40 MJ, en 1 600 s, soit ≈ 26,7 min.

::::

**Conclusion.** Le bain doit perdre 40 MJ ; à 25 kW, il faut au moins 1 600 s, soit ≈ 27 min.

:::

```python run
masse, capacite = 500, 2000     # kg, J/(kg·K)
ecart = 80 - 40                 # en °C
puissance = 25000               # en W

energie = masse * capacite * ecart
duree = energie / puissance
print(f"énergie : {energie / 1e6:.0f} MJ ; durée : {duree:.0f} s = {duree / 60:.1f} min")
```

![Refroidissement de 500 kg d'huile de trempe de 80 °C à 40 °C par un échangeur de 25 kW : il faut évacuer Q = 40 MJ, soit 1 600 s, ≈ 27 min, à puissance constante](img/chl-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** À puissance constante, la température baisse régulièrement de 1,5 °C par minute.
- **Le point bleu.** 40 °C sont atteints au bout de ≈ 26,7 min.
- **Interprétation.** Ce modèle simple donne un ordre de grandeur ; le refroidissement réel suit une exponentielle, plus lente à la fin.

## Exercice 4 — L'isolant d'un four de traitement

**Difficulté : 3/5**

**Énoncé.** La paroi d'un four de traitement thermique a une surface de 1,5 m². Elle est garnie de laine de roche, $\lambda = 0{,}04$ W/(m·K), de 100 mm d'épaisseur. On admet que la face intérieure de l'isolant est à 600 °C et sa face extérieure à 40 °C.

1. Calculer la puissance perdue par conduction à travers la paroi.
2. Quelle épaisseur faut-il pour ne perdre que 200 W ?
3. Calculer l'énergie perdue en une journée de 8 h, avant et après.

**Solution**

1. **Pertes.** $P = 0{,}04 \times 1{,}5 \times 560 / 0{,}1 = 336$ W.
2. **Épaisseur.** $e = 0{,}04 \times 1{,}5 \times 560 / 200 = 0{,}168$ m, soit 168 mm.
3. **Énergie.** $336 \times 8 = 2\,688$ Wh, soit ≈ 2,69 kWh, puis $200 \times 8 = 1\,600$ Wh, soit 1,6 kWh.

::: demonstration

**Données.** $S = 1{,}5$ m² ; $\lambda = 0{,}04$ W/(m·K) ; $e = 0{,}1$ m ; $\Delta\theta = 600 - 40 = 560$ °C ; puissance visée 200 W ; durée 8 h.

**On cherche.** La puissance perdue, l'épaisseur qui la ramène à 200 W, puis l'énergie perdue par jour.

**Raisonnement.** Démonstration directe : on applique la loi de la conduction, puis on l'inverse pour isoler l'épaisseur.

**Étape 1, pertes.**

$$P = \lambda \, \frac{S}{e} \, \Delta\theta = 0{,}04 \times \frac{1{,}5}{0{,}1} \times 560 = 336 \text{ W}$$

**Étape 2, épaisseur.** La puissance est inversement proportionnelle à l'épaisseur. On isole $e$ :

$$e = \frac{\lambda \, S \, \Delta\theta}{P} = \frac{0{,}04 \times 1{,}5 \times 560}{200} = 0{,}168 \text{ m}$$

**Étape 3, énergie.** $E = P \times \Delta t$ : $336 \times 8 = 2\,688$ Wh, puis $200 \times 8 = 1\,600$ Wh.

**Conclusion.** La paroi perd 336 W ; avec 168 mm d'isolant, elle n'en perd plus que 200 W, et la journée de 8 h coûte 1,6 kWh au lieu d'environ 2,69 kWh.

:::

```python run
CONDUCTIVITY = 0.04       # W/(m·K)
AREA_M2 = 1.5
THICKNESS_M = 0.1
INSIDE_C = 600
OUTSIDE_C = 40
TARGET_W = 200
HOURS = 8


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


gap = INSIDE_C - OUTSIDE_C
loss = CONDUCTIVITY * AREA_M2 * gap / THICKNESS_M
needed = CONDUCTIVITY * AREA_M2 * gap / TARGET_W
print(f"pertes : {fr(loss)} W ; épaisseur pour {TARGET_W} W : {fr(needed * 1000)} mm")
print(f"énergie sur {HOURS} h : {fr(loss * HOURS)} Wh, puis {fr(TARGET_W * HOURS)} Wh")
```

![Exercice 4 : puissance perdue par la paroi en fonction de l'épaisseur d'isolant, P = 33,6 / e ; 336 W pour 100 mm, 200 W pour 168 mm](img/chl-four-paroi.svg)

**Sur le graphe.**

- **La courbe bleue.** Doubler l'épaisseur divise les pertes par 2 : c'est une fonction inverse.
- **Les deux points.** 336 W pour 100 mm, 200 W pour 168 mm.
- **Interprétation.** Les premiers centimètres d'isolant font gagner beaucoup, les suivants de moins en moins.

## Exercice 5 — Attendre qu'une pièce lavée refroidisse

**Difficulté : 4/5**

**Énoncé.** Une pièce d'acier de 20 kg, $c = 460$ J/(kg·K), sort d'une machine à laver à 70 °C. L'air de la salle de contrôle est à 20 °C. On ne peut la mesurer que lorsqu'elle est à moins de 2 °C de l'air. Elle échange par convection sur $S = 0{,}46$ m², avec $h = 10$ W/(m²·K) à l'air calme.

1. Calculer la constante de temps de son refroidissement.
2. La température suit $\theta(t) = 20 + 50 \, e^{-t/\tau}$. Au bout de combien de temps peut-on la mesurer ?
3. Un soufflage porte $h$ à 50 W/(m²·K). Calculer la nouvelle attente.

**Solution**

1. **Constante de temps.** $m c = 9\,200$ J/K et $h S = 4{,}6$ W/K, donc $\tau = 2\,000$ s.
2. **Attente.** $50 \, e^{-t/\tau} = 2$ donne $t = 2\,000 \ln 25 \approx 6\,438$ s, soit ≈ 1 h 47 min.
3. **Soufflage.** $h S = 23$ W/K, $\tau = 400$ s et $t = 400 \ln 25 \approx 1\,288$ s, soit ≈ 21 min.

::: demonstration

**Données.** $m = 20$ kg ; $c = 460$ J/(kg·K) ; $\theta_0 = 70$ °C ; $\theta_{\text{air}} = 20$ °C ; écart final 2 °C ; $S = 0{,}46$ m² ; $h = 10$, puis 50 W/(m²·K).

**On cherche.** La constante de temps et l'instant où l'écart à l'air tombe à 2 °C, à l'air calme puis avec soufflage.

**Raisonnement.** Démonstration directe : on calcule $\tau = m c / (h S)$, puis on résout l'équation exponentielle avec le logarithme népérien.

**Étape 1, constante de temps.**

$$\tau = \frac{m \, c}{h \, S} = \frac{20 \times 460}{10 \times 0{,}46} = \frac{9\,200}{4{,}6} = 2\,000 \text{ s}$$

**Étape 2, attente.** On cherche $t$ tel que $\theta(t) - 20 = 2$ :

$$50 \, e^{-t/\tau} = 2 \quad \Longleftrightarrow \quad t = \tau \ln \frac{50}{2} = 2\,000 \ln 25 \approx 6\,438 \text{ s}$$

**Étape 3, soufflage.** $h S = 50 \times 0{,}46 = 23$ W/K, donc $\tau = 9\,200 / 23 = 400$ s, et $t = 400 \ln 25 \approx 1\,288$ s.

**Conclusion.** À l'air calme, il faut attendre environ 6 438 s, soit 1 h 47 min, avant de mesurer la pièce ; le soufflage, qui multiplie $h$ par 5, divise l'attente par 5 : environ 1 288 s, soit 21 min.

:::

```python run
from math import log

MASS_KG = 20
HEAT_CAPACITY = 460       # J/(kg·K)
AREA_M2 = 0.46
START_C = 70
AIR_C = 20
MAX_GAP_C = 2


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


for label, h in (("air calme", 10), ("soufflage", 50)):
    tau = MASS_KG * HEAT_CAPACITY / (h * AREA_M2)
    wait = tau * log((START_C - AIR_C) / MAX_GAP_C)
    print(f"{label} : tau = {fr(tau)} s ; attente {fr(wait)} s, soit {fr(wait / 60, 1)} min")
```

![Exercice 5 : refroidissement de la pièce de 70 °C vers 20 °C ; à l'air calme (τ = 2 000 s), elle passe sous 22 °C à ≈ 6 438 s ; avec soufflage (τ = 400 s), à ≈ 1 288 s](img/chl-lavage.svg)

**Sur le graphe.**

- **La courbe bleue.** À l'air calme, la pièce met près de deux heures à entrer dans la bande des 2 °C.
- **La courbe verte.** Avec soufflage, elle y entre en une vingtaine de minutes.
- **Interprétation.** L'attente vaut $\tau \ln 25$ : elle est proportionnelle à la constante de temps, donc inversement proportionnelle à $h$.

## Exercice 6 — La broche d'un centre d'usinage

**Difficulté : 4/5**

Une broche dissipe 250 W dans ses roulements. Son ensemble mobile, 12 kg d'acier ($c = 460$ J/(kg·K) ; coefficient de dilatation $\alpha = 12 \times 10^{-6}$ par °C), échange avec l'air de l'atelier, à 20 °C : $h = 50$ W/(m²·K), $S = 0{,}15$ m². L'arbre mesure 300 mm ; le cahier des charges exige qu'il reste stable à ± 5 µm.

![Broche d'usinage : les roulements dissipent 250 W ; l'ensemble mobile de 12 kg d'acier chauffe et cède sa chaleur à l'air ; un circuit d'eau peut la refroidir ; l'arbre de 300 mm se dilate](img/chl-montage.svg)

1. Calculer la température d'équilibre et la constante de temps.
2. De combien l'arbre s'allonge-t-il à l'équilibre ? Quel échauffement maximal le cahier des charges admet-il ?
3. Un circuit d'eau porte $h S$ à 75 W/K. Nouvel équilibre, nouvelle constante de temps, nouvel allongement ?

**Solution**

1. $h S = 7{,}5$ W/K et $m c = 5\,520$ J/K : $\theta_{\text{éq}} \approx 53{,}3$ °C et $\tau = 736$ s, soit ≈ 12 min.

2. $\Delta L = 12 \times 10^{-6} \times 300 \times 33{,}3 \approx 0{,}12$ mm. Pour ± 5 µm : $\Delta\theta_{\max} = 0{,}005 / (12 \times 10^{-6} \times 300) \approx 1{,}39$ °C. La broche refroidie par l'air en est très loin.

3. $\theta_{\text{éq}} = 20 + 250 / 75 \approx 23{,}3$ °C, $\tau = 5\,520 / 75 \approx 74$ s, $\Delta L \approx 12$ µm. C'est dix fois mieux, mais encore au-dessus de 5 µm : il faut réguler la température de l'eau, ou compenser la dilatation dans la commande numérique.

::: demonstration

**Données.** $P = 250$ W ; $m = 12$ kg ; $c = 460$ J/(kg·K) ; $h S = 50 \times 0{,}15 = 7{,}5$ W/K, puis 75 W/K ; $L = 300$ mm ; $\alpha = 12 \times 10^{-6}$ par °C ; $\Delta L_{\max} = 5$ µm $= 0{,}005$ mm.

**On cherche.** L'équilibre $\theta_{\text{éq}}$, la constante de temps $\tau$ et l'allongement $\Delta L$, à l'air puis à l'eau ; l'échauffement admissible $\Delta\theta_{\max}$.

**Raisonnement.** Démonstration directe : bilan thermique à l'équilibre et solution du premier ordre (partie « Les formules »), puis loi de dilatation.

:::: calcul Équilibre et constante de temps à l'air
- [3] À l'équilibre, la puissance évacuée égale la puissance dissipée ; la constante de temps est celle de la solution du bilan :

  $$\theta_{\text{éq}} = \theta_{\text{air}} + \frac{P}{h S} \qquad \tau = \frac{m \, c}{h \, S}$$

- [4] $250 / 7{,}5 \approx 33{,}3$ °C, donc $\theta_{\text{éq}} \approx 53{,}3$ °C ; $m c = 12 \times 460 = 5\,520$ J/K et $\tau = 5\,520 / 7{,}5 = 736$ s.
- [1] À l'air, la broche se stabilise vers ≈ 53,3 °C avec $\tau \approx 12{,}3$ min.

::::

:::: calcul Allongement et échauffement admissible
- [3] On applique la loi de dilatation, puis on isole $\Delta\theta$ :

  $$\Delta L = \alpha \, L \, \Delta\theta \qquad \Delta\theta_{\max} = \frac{\Delta L_{\max}}{\alpha \, L}$$

- [4] $12 \times 10^{-6} \times 300 \times 33{,}3 \approx 0{,}12$ mm ; $0{,}005 / (12 \times 10^{-6} \times 300) \approx 1{,}39$ °C.
- [1] L'arbre s'allonge de ≈ 0,12 mm ; le cahier des charges n'admet que ≈ 1,39 °C d'échauffement.

::::

:::: calcul Refroidissement par eau
- [3] Mêmes relations avec $h S = 75$ W/K.
- [4] $\theta_{\text{éq}} = 20 + 250 / 75 \approx 23{,}3$ °C ; $\tau = 5\,520 / 75 = 73{,}6$ s ; $\Delta L = 12 \times 10^{-6} \times 300 \times 3{,}33 \approx 0{,}012$ mm.
- [1] Avec l'eau, l'échauffement tombe à ≈ 3,3 °C et l'allongement à ≈ 12 µm.

::::

**Conclusion.** À l'air, la broche monte à ≈ 53,3 °C en $\tau \approx 12$ min et l'arbre s'allonge de 0,12 mm ; refroidie par eau, elle se stabilise à ≈ 23,3 °C en $\tau \approx 74$ s, mais 12 µm dépassent encore les ± 5 µm admis, soit ≈ 1,39 °C : il faut réguler la température.

:::

```python run
puissance, air = 250, 20
masse, capacite = 12, 460
alpha, longueur, tolerance = 12e-6, 300, 0.005    # par °C, mm, mm

print(f"échauffement admis : {tolerance / (alpha * longueur):.2f} °C")
for nom, hs in (("air", 7.5), ("eau", 75)):
    echauffement = puissance / hs
    tau = masse * capacite / hs
    print(f"{nom} : {air + echauffement:.1f} °C, τ = {tau:.1f} s, ΔL = {1000 * alpha * longueur * echauffement:.0f} µm")
```

![Échauffement de la broche : refroidie par l'air, θ monte vers ≈ 53,3 °C avec τ ≈ 12,3 min ; refroidie par eau, θ monte vers ≈ 23,3 °C avec τ ≈ 74 s ; la bande verte, 20 à ≈ 21,4 °C, correspond à ± 5 µm sur l'arbre de 300 mm](img/chl-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe rouge.** Refroidie par l'air, la broche atteint ≈ 95 % de son échauffement en $3\tau \approx 37$ min, et se stabilise très haut.
- **La courbe bleue.** Refroidie par eau, elle se stabilise en quelques minutes, à ≈ 23,3 °C.
- **La bande verte.** Le cahier des charges n'admet que ≈ 1,39 °C d'échauffement : aucune des deux courbes n'y reste.
- **Interprétation.** Refroidir réduit l'échauffement ; seule une régulation de température le maîtrise.

## Exercice 7 — L'épaisseur d'isolant la plus rentable (exercice pivot : isoler juste ce qu'il faut)

**Difficulté : 5/5**

**Énoncé.** On refait l'isolation d'un four de 6 m² de parois, en laine de roche, $\lambda = 0{,}04$ W/(m·K). On admet que les faces de l'isolant restent à 600 °C et à 40 °C. Le four chauffe 4 000 h par an ; l'électricité coûte 0,20 € le kWh. L'isolant posé coûte 1 500 € par m³. On compare les coûts sur 5 ans. Le fournisseur livre des épaisseurs de 100, 150, 200, 250 et 300 mm.

![Exercice 7 : paroi du four en coupe ; une couche de laine de roche d'épaisseur e sépare la face intérieure à 600 °C de la face extérieure à 40 °C ; la chaleur traverse l'isolant sur 6 m²](img/chl-isolation.svg)

**Rappel.** [Fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : la fonction inverse $x \mapsto 1/x$ est décroissante sur $]0 \, ; +\infty[$.

**Rappel.** [Dérivation](../../mathematiques/fil-1-linearite/derivation-vitesse.md) : la dérivée de $x \mapsto 1/x$ est $x \mapsto -1/x^2$ ; une fonction dérivable atteint son minimum là où sa dérivée s'annule en changeant de signe.

1. Exprimer la puissance perdue $P(e)$, puis le coût de l'énergie perdue en 5 ans en fonction de $e$.
2. Exprimer le coût de l'isolant en fonction de $e$, puis le coût total $f(e)$ sur 5 ans.
3. Trouver l'épaisseur qui rend $f$ minimal, puis choisir l'épaisseur du catalogue.

**Solution**

1. **Pertes.** $P(e) = 0{,}04 \times 6 \times 560 / e = 134{,}4 / e$ W. En 5 ans, $134{,}4 / e \times 20\,000$ h $= 2\,688 / e$ kWh, soit un coût de $537{,}6 / e$ €.
2. **Coût total.** Isolant : $6 \times e \times 1\,500 = 9\,000 \, e$ € ; donc $f(e) = 9\,000 \, e + 537{,}6 / e$.
3. **Minimum.** $f'(e) = 9\,000 - 537{,}6 / e^2 = 0$ pour $e = \sqrt{537{,}6 / 9\,000} \approx 0{,}244$ m. Au catalogue : $f(0{,}20) = 4\,488$ €, $f(0{,}25) \approx 4\,400$ €, $f(0{,}30) = 4\,492$ € : on prend **250 mm**.

**Décision : poser 250 mm de laine de roche ; le four perd ≈ 538 W et coûte ≈ 4 400 € sur 5 ans, isolant compris.**

::: demonstration

**Données.** $S = 6$ m² ; $\lambda = 0{,}04$ W/(m·K) ; $\Delta\theta = 560$ °C ; 4 000 h par an pendant 5 ans ; 0,20 €/kWh ; isolant 1 500 €/m³ ; épaisseurs de 0,10 à 0,30 m.

**On cherche.** L'épaisseur $e$ qui rend minimal le coût total sur 5 ans.

**Raisonnement.** Démonstration directe : on écrit le coût total comme une fonction de $e$, on étudie le signe de sa dérivée, puis on compare les épaisseurs du catalogue voisines du minimum.

**Étape 1, coût de l'énergie.** La loi de la conduction donne $P(e) = \lambda S \Delta\theta / e = 134{,}4 / e$ W. En 20 000 h, l'énergie perdue vaut $134{,}4 \times 20\,000 / e$ Wh, soit $2\,688 / e$ kWh, et son coût $0{,}20 \times 2\,688 / e = 537{,}6 / e$ €.

**Étape 2, coût total.** Le volume d'isolant vaut $6 \, e$ m³, qui coûte $9\,000 \, e$ €. D'où :

$$f(e) = 9\,000 \, e + \frac{537{,}6}{e}$$

**Étape 3, minimum.** On dérive :

$$f'(e) = 9\,000 - \frac{537{,}6}{e^2}$$

$f'(e)$ est négative pour $e < e^*$ et positive pour $e > e^*$, avec $e^{*2} = 537{,}6 / 9\,000$, soit $e^* \approx 0{,}244$ m : $f$ est minimale en $e^*$. On compare les épaisseurs voisines : $f(0{,}20) = 1\,800 + 2\,688 = 4\,488$ €, $f(0{,}25) = 2\,250 + 2\,150{,}4 = 4\,400{,}4$ €, $f(0{,}30) = 2\,700 + 1\,792 = 4\,492$ €.

**Conclusion.** L'épaisseur de 250 mm, la plus proche du minimum théorique de 244 mm, donne le coût le plus bas, environ 4 400 € sur 5 ans ; au-delà, l'isolant ajouté coûte plus que l'énergie qu'il fait gagner.

:::

```python run
from math import sqrt

CONDUCTIVITY = 0.04       # W/(m·K)
AREA_M2 = 6
GAP_C = 560
HOURS = 4000 * 5
PRICE_KWH = 0.20
INSULATION_PER_M3 = 1500
CATALOGUE_M = (0.10, 0.15, 0.20, 0.25, 0.30)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def total_cost(thickness):
    loss_w = CONDUCTIVITY * AREA_M2 * GAP_C / thickness
    energy_cost = loss_w * HOURS / 1000 * PRICE_KWH
    return AREA_M2 * thickness * INSULATION_PER_M3 + energy_cost


best = sqrt(CONDUCTIVITY * AREA_M2 * GAP_C * HOURS / 1000 * PRICE_KWH / (AREA_M2 * INSULATION_PER_M3))
print(f"minimum théorique : e = {fr(best * 1000, 0)} mm")
for thickness in CATALOGUE_M:
    print(f"{fr(thickness * 1000, 0)} mm : {fr(total_cost(thickness))} €")
chosen = min(CATALOGUE_M, key=total_cost)
loss = CONDUCTIVITY * AREA_M2 * GAP_C / chosen
print(f"choix : {fr(chosen * 1000, 0)} mm ; pertes {fr(loss)} W")
```

![Exercice 7 : coût total sur 5 ans en fonction de l'épaisseur d'isolant, f(e) = 9 000 e + 537,6 / e ; la droite du coût de l'isolant monte, la courbe du coût de l'énergie descend ; le minimum est à e ≈ 0,244 m ; au catalogue, 250 mm donne ≈ 4 400 €](img/chl-isolation-graphe.svg)

**Sur le graphe.**

- **La droite orange.** Le coût de l'isolant est proportionnel à son épaisseur.
- **La courbe bleue.** Le coût de l'énergie perdue décroît comme une fonction inverse.
- **Interprétation.** La courbe rouge du coût total est plate près de son minimum : entre 200 et 300 mm, l'écart ne dépasse pas 92 € ; 250 mm est le meilleur choix du catalogue.

# Ce qu'il faut retenir

- La chaleur va du chaud vers le froid, par conduction, convection et rayonnement.
  - $\boldsymbol{Q = m \, c \, \Delta\theta}$
- La convection, mode principal autour des machines, est proportionnelle à l'écart de température.
  - $\boldsymbol{P = h \, S \, \Delta\theta}$
- Le rayonnement se calcule en kelvins.
  - $\boldsymbol{P = \varepsilon \, \sigma \, S \left(T_1^4 - T_2^4\right)}$
- Une machine se stabilise quand elle évacue autant qu'elle dissipe, au bout de quelques constantes de temps.
  - $\boldsymbol{\theta_{\text{éq}} = \theta_{\text{air}} + \dfrac{P}{h S}}$
  - $\boldsymbol{\tau = \dfrac{m \, c}{h \, S}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Compter une énergie thermique | $Q = m c \Delta\theta$ | Exercices 1 et 3 |
| Comparer deux parois | $P = \lambda S \Delta\theta / e$ | Les formules |
| Choisir une épaisseur d'isolant | $e = \lambda S \Delta\theta / P$ | Exercice 4 |
| Calculer le rayonnement d'un four | $P = \varepsilon \sigma S (T_1^4 - T_2^4)$, en kelvins | Les formules |
| Prévoir une température d'équilibre | $\theta = \theta_{\text{air}} + P / (h S)$ | Exercice 2 |
| Prévoir un temps de chauffe | $\tau = m c / (h S)$, ≈ 95 % en $3\tau$ | Exemple travaillé |
| Prévoir une attente de refroidissement | $t = \tau \ln (\Delta\theta_0 / \Delta\theta)$ | Exercice 5 |
| Passer de la thermique à la cote | $\Delta L = \alpha L \Delta\theta$ | Exercice 6 |
| Optimiser une isolation | minimum de $f(e) = a e + b / e$ | Exercice 7 |

# Ressources et liens

- [Vidéos : conduction, convection, rayonnement (YouTube)](https://www.youtube.com/results?search_query=conduction+convection+rayonnement+transferts+thermiques)
- [Vidéos : capacité thermique massique, Q = m c Δθ (YouTube)](https://www.youtube.com/results?search_query=capacit%C3%A9+thermique+massique+Q+%3D+mc%CE%94%CE%B8)
- [Vidéos : loi de Stefan-Boltzmann (YouTube)](https://www.youtube.com/results?search_query=loi+de+Stefan+Boltzmann+rayonnement+thermique)
- [Vidéos : comportement thermique des machines-outils (YouTube)](https://www.youtube.com/results?search_query=dilatation+thermique+broche+machine+outil+compensation)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
