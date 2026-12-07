---
titre: Chaleur et transferts thermiques
niveau: avance
classe: BAC+1
tags: [but-gmp, chaleur, capacité thermique, conduction, convection, rayonnement, bilan thermique, constante de temps]
ordre: 2
resume: La chaleur est de l'énergie qui voyage d'un corps chaud vers un corps froid, par conduction, convection ou rayonnement. Le bilan thermique d'une machine se compte comme un bilan de puissance ; la température monte jusqu'à l'équilibre θ = θ air + P / (h S), avec une constante de temps τ = m c / (h S).
---

> **Fil rouge 6 (thermique)** · **Vient de** : [dilatation thermique](dilatation-thermique.md) (Tle) et [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md) (fil 3) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) et [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [incertitude thermique de mesure](incertitude-thermique-mesure.md) (BUT)

# Ce que la notion représente

## Chaleur et température

La **chaleur** est de l'énergie qui passe d'un corps à un autre parce que leurs températures diffèrent. Elle se mesure en joules. La **température** décrit l'état du corps, en degrés Celsius ou en kelvins.

Pour élever la température d'une pièce, il faut lui apporter une énergie proportionnelle à sa masse et à sa **capacité thermique massique** $c$. L'eau en demande neuf fois plus que l'acier à masse égale : c'est pourquoi on refroidit les machines avec des circuits d'eau.

::: facile
La chaleur est de l'énergie qui voyage.
Elle va toujours du chaud vers le froid.
La température dit si un objet est chaud ou froid.
Une grosse pièce met longtemps à chauffer.
:::

## Trois chemins pour la chaleur

La chaleur quitte une machine chaude par trois chemins :

- la **conduction**, à travers la matière, par le contact avec le bâti ;
- la **convection**, emportée par un fluide qui circule, comme l'air qui monte autour d'un moteur ;
- le **rayonnement**, émis à distance par tout corps chaud, sans contact.

Les trois sont pilotés par un écart de température : sans écart, rien ne circule.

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

Une machine qui fonctionne dissipe une puissance, par frottements ou par effet Joule. Cette puissance remplit un réservoir d'énergie : la température monte. Mais plus la machine est chaude, plus elle cède de chaleur à l'air. La température se stabilise quand la puissance évacuée égale la puissance dissipée : c'est l'**équilibre thermique**.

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

- **Données.** Une paroi de 0,02 m² et 10 mm d'épaisseur, 10 °C d'écart ; puis la porte d'un four, 0,5 m², $\varepsilon = 0{,}8$, à 300 °C dans un atelier à 20 °C.
- **Méthode.** Conduction : $\lambda S \Delta\theta / e$ ; rayonnement : températures absolues, $T_1 = 573$ K et $T_2 = 293$ K, $\sigma = 5{,}67 \times 10^{-8}$ W/(m²·K⁴).
- **Résultat.** L'acier conduit 1 000 W, la laine de roche 0,8 W ; la porte du four rayonne environ 2,28 kW.
- **Interprétation.** Le rayonnement croît comme la puissance quatrième de la température absolue : négligeable pour une machine tiède, il domine pour un four.

![Conduction à travers une paroi de 0,02 m² et 10 mm d'épaisseur pour un écart de 10 °C : 1 000 W à travers l'acier, λ = 50 W/(m·K) ; 0,8 W à travers la laine de roche, λ = 0,04 W/(m·K)](img/chl-isolant.svg)

## Bilan, équilibre et constante de temps

Le bilan d'une machine qui dissipe $P$ et cède sa chaleur par convection s'écrit :

$$m \, c \, \frac{\mathrm{d}\theta}{\mathrm{d}t} = P - h \, S \, (\theta - \theta_{\text{air}})$$

Sa solution, partant de la température de l'air, est un premier ordre :

$$\theta(t) = \theta_{\text{air}} + \frac{P}{h S} \left(1 - e^{-t/\tau}\right) \qquad \tau = \frac{m \, c}{h \, S}$$

**Ce que cela représente.**

- **Données.** Une broche dissipe 250 W ; $h S = 7{,}5$ W/K ; $m c = 5\,520$ J/K ; air à 20 °C.
- **Méthode.** À l'équilibre, la dérivée est nulle : $P = h S (\theta - 20)$.
- **Résultat.** $\theta_{\text{éq}} = 20 + 250 / 7{,}5 \approx 53{,}3$ °C et $\tau = 5\,520 / 7{,}5 = 736$ s.
- **Interprétation.** L'équilibre dit où la machine finira ; la constante de temps dit quand : 63 % de l'échauffement en $\tau$, 95 % en $3\tau$.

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

**Le moteur du convoyeur du fil 5 perd 589 W.** Sa carcasse en acier pèse 45 kg, $c = 460$ J/(kg·K) ; ses ailettes échangent avec l'air de l'atelier, à 20 °C, avec $h S = 16$ W/K. On cherche la température d'équilibre et le temps de mise en température.

**Étape 1, l'inertie thermique.**

$$m \, c = 45 \times 460 = 20\,700 \text{ J/K}$$

**Étape 2, l'équilibre.**

$$\theta_{\text{éq}} = 20 + \frac{589}{16} \approx 20 + 36{,}8 = 56{,}8 \text{ °C}$$

**Étape 3, la constante de temps.**

$$\tau = \frac{20\,700}{16} \approx 1\,294 \text{ s} \approx 21{,}6 \text{ min}$$

**Étape 4, le temps de mise en température.** Le moteur atteint 95 % de son échauffement en $3\tau \approx 64{,}7$ min, soit environ 55 °C. La carcasse reste loin des 130 °C admis par un bobinage de classe B : le refroidissement par ailettes suffit.

![Échauffement du moteur du convoyeur : θ(t) = 20 + 36,8 × (1 − e^(−t/τ)) avec τ = 21,6 min ; 43,3 °C à τ, 55,0 °C à 3τ = 64,7 min, équilibre à 56,8 °C](img/chl-graphe-ex.svg)

**Sur le graphe.**

- **La courbe rouge.** La température monte vite au début, puis ralentit en approchant de l'équilibre.
- **Les points orange.** 43,3 °C à $\tau$, 55,0 °C à $3\tau$.
- **Interprétation.** Une heure après le démarrage, le moteur est pratiquement à sa température de régime.

# Pièges classiques

> **Piège classique** : confondre chaleur et température. À puissance égale, une grosse masse d'acier chauffe lentement : sa température ne dit pas, à elle seule, combien d'énergie elle a reçue.

> **Piège n°2** : mettre des degrés Celsius dans la loi du rayonnement. $T_1^4 - T_2^4$ exige des kelvins : $300^4 - 20^4$ au lieu de $573^4 - 293^4$ donne un résultat douze fois trop petit.

> **Piège n°3** : oublier la constante de temps. L'équilibre dit où la machine finira, pas quand. Des pièces contrôlées le matin sur une machine froide ne décrivent pas la production de l'après-midi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'armoire électrique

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

:::: calcul Températures d'équilibre
- [3] À l'équilibre, la puissance évacuée égale la puissance dissipée :

  $$P = h \, S \, (\theta - \theta_{\text{air}}) \quad \Longrightarrow \quad \theta = \theta_{\text{air}} + \frac{P}{h S}$$

- [4] Sans ventilateur : $h S = 10 \times 2{,}5 = 25$ W/K et $\theta = 25 + 150 / 25 = 31$ °C.
- [4] Avec ventilateur : $h S = 60 \times 2{,}5 = 150$ W/K et $\theta = 25 + 150 / 150 = 26$ °C.
- [2] Échauffements : 6 °C puis 1 °C.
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

## Exercice 2 — Le bain d'huile de trempe

Un bain de 500 kg d'huile, $c = 2\,000$ J/(kg·K), sort de trempe à 80 °C. On veut le ramener à 40 °C avec un échangeur qui évacue 25 kW.

1. Quelle énergie faut-il évacuer ?
2. Combien de temps faut-il, si la puissance de l'échangeur reste constante ?

**Solution**

1. $Q = 500 \times 2\,000 \times 40 = 40\,000\,000$ J, soit 40 MJ.

2. $t = Q / P = 40\,000\,000 / 25\,000 = 1\,600$ s, soit environ 27 min. En réalité, la puissance d'un échangeur baisse quand l'huile refroidit : 27 min est une durée minimale, utile pour planifier l'atelier.

::: demonstration

**Données.** $m = 500$ kg ; $c = 2\,000$ J/(kg·K) ; de 80 °C à 40 °C ; $P = 25\,000$ W.

:::: calcul Énergie et durée
- [3] L'énergie et la durée valent :

  $$Q = m \, c \, \Delta\theta \qquad t = \frac{Q}{P}$$

- [4] $Q = 500 \times 2\,000 \times 40 = 40\,000\,000$ J.
- [4] $t = 40\,000\,000 / 25\,000 = 1\,600$ s.
- [1] Il faut évacuer 40 MJ, en 1 600 s, soit environ 26,7 min.

::::

**Conclusion.** Le bain doit perdre 40 MJ ; à 25 kW, il faut au moins 1 600 s, environ 27 min.

:::

```python run
masse, capacite = 500, 2000     # kg, J/(kg·K)
ecart = 80 - 40                 # en °C
puissance = 25000               # en W

energie = masse * capacite * ecart
duree = energie / puissance
print(f"énergie : {energie / 1e6:.0f} MJ ; durée : {duree:.0f} s = {duree / 60:.1f} min")
```

![Refroidissement de 500 kg d'huile de trempe de 80 °C à 40 °C par un échangeur de 25 kW : il faut évacuer Q = 40 MJ, soit 1 600 s, environ 27 min, à puissance constante](img/chl-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** À puissance constante, la température baisse régulièrement de 1,5 °C par minute.
- **Le point bleu.** 40 °C sont atteints au bout de 26,7 min.
- **Interprétation.** Ce modèle simple donne un ordre de grandeur ; le refroidissement réel suit une exponentielle, plus lente à la fin.

## Exercice 3 — La broche d'un centre d'usinage (exercice pivot : refroidir ne suffit pas)

Une broche dissipe 250 W dans ses roulements. Son ensemble mobile, 12 kg d'acier ($c = 460$ J/(kg·K)), échange avec l'air de l'atelier, à 20 °C : $h = 50$ W/(m²·K), $S = 0{,}15$ m². L'arbre mesure 300 mm ; le cahier des charges exige qu'il reste stable à ± 5 µm.

![Broche d'usinage : les roulements dissipent 250 W ; l'ensemble mobile de 12 kg d'acier chauffe et cède sa chaleur à l'air ; un circuit d'eau peut la refroidir ; l'arbre de 300 mm se dilate](img/chl-montage.svg)

1. Calculer la température d'équilibre et la constante de temps.
2. De combien l'arbre s'allonge-t-il à l'équilibre ? Quel échauffement maximal le cahier des charges admet-il ?
3. Un circuit d'eau porte $h S$ à 75 W/K. Nouvel équilibre, nouvelle constante de temps, nouvel allongement ?

**Solution**

1. $h S = 7{,}5$ W/K et $m c = 5\,520$ J/K : $\theta_{\text{éq}} \approx 53{,}3$ °C et $\tau = 736$ s, environ 12 min.

2. $\Delta L = 12 \times 10^{-6} \times 300 \times 33{,}3 \approx 0{,}12$ mm. Pour ± 5 µm : $\Delta\theta_{\max} = 0{,}005 / (12 \times 10^{-6} \times 300) \approx 1{,}39$ °C. La broche refroidie par l'air en est très loin.

3. $\theta_{\text{éq}} = 20 + 250 / 75 \approx 23{,}3$ °C, $\tau = 5\,520 / 75 \approx 74$ s, $\Delta L \approx 12$ µm. C'est dix fois mieux, mais encore au-dessus de 5 µm : il faut réguler la température de l'eau, ou compenser la dilatation dans la commande numérique.

::: demonstration

**Données.** $P = 250$ W ; $m = 12$ kg ; $c = 460$ J/(kg·K) ; $h S = 50 \times 0{,}15 = 7{,}5$ W/K, puis 75 W/K ; $L = 300$ mm ; $\alpha = 12 \times 10^{-6}$ par °C.

:::: calcul Équilibre et constante de temps à l'air
- [3] On écrit :

  $$\theta_{\text{éq}} = \theta_{\text{air}} + \frac{P}{h S} \qquad \tau = \frac{m \, c}{h \, S}$$

- [4] $250 / 7{,}5 \approx 33{,}3$ °C, donc $\theta_{\text{éq}} \approx 53{,}3$ °C ; $m c = 12 \times 460 = 5\,520$ J/K et $\tau = 5\,520 / 7{,}5 = 736$ s.
- [1] À l'air, la broche se stabilise vers 53,3 °C avec $\tau \approx 12{,}3$ min.

::::

:::: calcul Allongement et échauffement admissible
- [3] On applique la loi de dilatation, puis on isole $\Delta\theta$ :

  $$\Delta L = \alpha \, L \, \Delta\theta \qquad \Delta\theta_{\max} = \frac{\Delta L_{\max}}{\alpha \, L}$$

- [4] $12 \times 10^{-6} \times 300 \times 33{,}3 \approx 0{,}12$ mm ; $0{,}005 / (12 \times 10^{-6} \times 300) \approx 1{,}39$ °C.
- [1] L'arbre s'allonge de 0,12 mm ; le cahier des charges n'admet que 1,39 °C d'échauffement.

::::

:::: calcul Refroidissement par eau
- [3] Mêmes relations avec $h S = 75$ W/K.
- [4] $\theta_{\text{éq}} = 20 + 250 / 75 \approx 23{,}3$ °C ; $\tau = 5\,520 / 75 = 73{,}6$ s ; $\Delta L = 12 \times 10^{-6} \times 300 \times 3{,}33 \approx 0{,}012$ mm.
- [1] Avec l'eau, l'échauffement tombe à 3,3 °C et l'allongement à 12 µm.

::::

**Conclusion.** À l'air, la broche monte à 53,3 °C en $\tau \approx 12$ min et l'arbre s'allonge de 0,12 mm ; refroidie par eau, elle se stabilise à 23,3 °C en 74 s, mais 12 µm dépassent encore les ± 5 µm admis, soit 1,39 °C : il faut réguler la température.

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

![Échauffement de la broche : refroidie par l'air, θ monte vers 53,3 °C avec τ = 12,3 min ; refroidie par eau, θ monte vers 23,3 °C avec τ = 74 s ; la bande verte, 20 à 21,4 °C, correspond à ± 5 µm sur l'arbre de 300 mm](img/chl-graphe-ex3.svg)

**Sur le graphe.**

- **La courbe rouge.** Refroidie par l'air, la broche met une demi-heure à se stabiliser, très haut.
- **La courbe bleue.** Refroidie par eau, elle se stabilise en quelques minutes, à 23,3 °C.
- **La bande verte.** Le cahier des charges n'admet que 1,39 °C d'échauffement : aucune des deux courbes n'y reste.
- **Interprétation.** Refroidir réduit l'échauffement ; seule une régulation de température le maîtrise.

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
| Compter une énergie thermique | $Q = m c \Delta\theta$ | Exercice 2 |
| Comparer deux parois | $P = \lambda S \Delta\theta / e$ | Les formules |
| Calculer le rayonnement d'un four | $P = \varepsilon \sigma S (T_1^4 - T_2^4)$, en kelvins | Les formules |
| Prévoir une température d'équilibre | $\theta = \theta_{\text{air}} + P / (h S)$ | Exercice 1 |
| Prévoir un temps de chauffe | $\tau = m c / (h S)$, 95 % en $3\tau$ | Exemple travaillé |
| Passer de la thermique à la cote | $\Delta L = \alpha L \Delta\theta$ | Exercice 3 |

# Ressources et liens

- [Vidéos : conduction, convection, rayonnement (YouTube)](https://www.youtube.com/results?search_query=conduction+convection+rayonnement+transferts+thermiques)
- [Vidéos : capacité thermique massique, Q = m c Δθ (YouTube)](https://www.youtube.com/results?search_query=capacit%C3%A9+thermique+massique+Q+%3D+mc%CE%94%CE%B8)
- [Vidéos : loi de Stefan-Boltzmann (YouTube)](https://www.youtube.com/results?search_query=loi+de+Stefan+Boltzmann+rayonnement+thermique)
- [Vidéos : comportement thermique des machines-outils (YouTube)](https://www.youtube.com/results?search_query=dilatation+thermique+broche+machine+outil+compensation)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
