---
id: Timmy-PHY-FLU-PHYD-001
titre: Puissance hydraulique et vérins
niveau: avance
classe: BAC+1
tags: [but-gmp, hydraulique, puissance hydraulique, vérin, pompe, rendement, pertes de charge, limiteur de pression, centrale hydraulique]
ordre: 3
resume: La puissance hydraulique est le produit de la pression et du débit, P = p × Q, soit p (bar) × Q (L/min) / 600 en kW. Une centrale convertit la puissance du moteur en puissance hydraulique, puis le vérin la rend en force et en vitesse ; chaque étage a son rendement, et toutes les pertes, Δp × Q, finissent en chaleur dans l'huile.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [débit et continuité](debit-continuite.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : refroidir une centrale avec le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) (BUT)

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Première (2019) étudie la pression d'un fluide au repos, les forces pressantes, $F = P \times S$, et la loi fondamentale de la statique des fluides ; il traite aussi la puissance, le bilan de puissance et le rendement d'un convertisseur, à propos des phénomènes électriques. Le programme de Terminale ajoute le débit volumique d'un fluide incompressible, sa conservation, la relation de Bernoulli (fournie) et le flux thermique. En série STI2D, le programme de physique-chimie de Terminale étudie la pression dans un fluide incompressible en équilibre, la puissance absorbée et la puissance utile, le rendement, le moment d'un couple et la vitesse angulaire, mais pas le débit. Ni la puissance hydraulique, $P = p \times Q$, ni les pertes de charge ne figurent dans ces programmes de physique-chimie ; en STI2D, l'enseignement d'ingénierie de Première (BO spécial n° 1 du 22 janvier 2019) cite seulement le couple pression et débit volumique parmi les grandeurs effort et flux, et les pertes de charge parmi les pertes d'énergie. Ce cours de BAC+1 les calcule pour les centrales hydrauliques de l'atelier.

## Effort fois flux

<!-- zone-niveau effort-flux : Première → BAC+1 -->
::: niveau Première
En Première, on calcule la puissance électrique reçue par un appareil et l'on fait le bilan de puissance d'un circuit. Une **puissance** est une énergie transférée par seconde, en watts (W) : 1 W, c'est 1 J par seconde. Ce cours montre qu'une huile sous pression transporte, elle aussi, une puissance.

Pour la pression, on connaît la force pressante sur une surface plane, $F = P \times S$. Imaginons de l'huile à 120 bar, soit $120 \times 10^5 = 1{,}2 \times 10^7$ Pa, qui pousse un piston : en avançant de $d$, le piston balaie un volume $V = S \times d$ et la force pressante fournit le travail $W = F \times d = P \times S \times d = P \times V$. Une pompe qui envoie 5 L d'huile, soit $5 \times 10^{-3}$ m³, chaque minute, transfère donc $1{,}2 \times 10^7 \times 5 \times 10^{-3} = 60\,000$ J en 60 s, soit $60\,000 / 60 = 1\,000$ W, 1 kW.

Le volume qui passe chaque seconde s'appelle le **débit** : ici $5 \times 10^{-3} / 60 \approx 8{,}33 \times 10^{-5}$ m³/s. Il n'est pas au programme de physique-chimie de Première générale : la Terminale générale étudie le débit volumique d'un fluide incompressible. La puissance de l'huile est donc la pression fois le débit, comme la puissance électrique est la tension fois l'intensité : 230 V sous 4,35 A donnent aussi $230 \times 4{,}35 \approx 1\,000$ W. Le dessin montre un troisième cas, un moteur qui tourne : sa puissance est le produit de son couple, 6,37 N·m, et de sa vitesse de rotation en radians par seconde, 157 rad/s, soit $6{,}37 \times 157 \approx 1\,000$ W ; le couple et la vitesse angulaire sont étudiés en Terminale STI2D, et leur produit est employé dans ce cours de BAC+1.
:::

::: niveau Terminale
En Terminale, on étudie le **débit volumique** d'un fluide incompressible, $Q = V / \Delta t$, en m³/s, et sa conservation le long d'une conduite. On connaît depuis la Première la pression $p$ et la force pressante sur une surface plane, $F = p \times S$, ainsi que la puissance, énergie transférée par seconde, notée ici $P$.

Quand l'huile sous pression $p$ pousse un piston de surface $S$, elle fournit le travail $W = F \times d = p \times S \times d = p \times V$, où $V$ est le volume d'huile entré. Pendant une durée $\Delta t$, la puissance vaut donc $P = W / \Delta t = p \times V / \Delta t = p \times Q$. Exemple du cours : 120 bar, soit $1{,}2 \times 10^7$ Pa, sous 5 L/min, soit $5 \times 10^{-3} / 60 \approx 8{,}33 \times 10^{-5}$ m³/s, transportent $1{,}2 \times 10^7 \times 5 \times 10^{-3} / 60 = 1\,000$ W.

On retrouve la même forme qu'en électricité, où la puissance est la tension fois l'intensité : 230 V sous 4,35 A donnent $230 \times 4{,}35 \approx 1\,000$ W. La pression joue le rôle d'un **effort**, le débit celui d'un **flux**. Pour un moteur qui tourne, l'effort est le couple et le flux la vitesse angulaire : $6{,}37 \text{ N·m} \times 157 \text{ rad/s} \approx 1\,000$ W. Le couple et la vitesse angulaire ne sont pas au programme de physique-chimie de Terminale générale ; ils le sont en Terminale STI2D, et leur produit est employé dans ce cours de BAC+1.
:::

::: niveau BAC+1
Une puissance est toujours le produit d'un **effort** et d'un **flux**. En électricité, la tension fois l'intensité ; en rotation, le couple fois la vitesse angulaire ; en hydraulique, la **pression** fois le **débit**. 120 bar sous 5 L/min transportent 1 kW, à peu près autant que 230 V sous 4,35 A, $230 \times 4{,}35 \approx 1\,000$ W.
:::

![Une même forme de puissance dans trois domaines, effort fois flux : en électricité, P = U I, 230 V × 4,35 A ≈ 1 kW ; en mécanique de rotation, P = C ω, 6,37 N·m × 157 rad/s ≈ 1 kW ; en hydraulique, P = p Q, 120 bar × 5 L/min = 1 kW](img/hyd-analogie.svg)

::: facile
La puissance dit combien d'énergie passe chaque seconde.
En hydraulique, elle vient de la pression et du débit.
Une forte pression avec un grand débit donne une grande puissance.
:::

## La chaîne de la centrale

<!-- zone-niveau chaine-centrale : Première → BAC+1 -->
::: niveau Première
Une centrale hydraulique est une **chaîne énergétique** de trois convertisseurs. Le moteur électrique fait tourner la pompe ; la pompe envoie l'huile dans les conduites ; l'huile pousse le piston du vérin, qui pousse la pièce. Chaque convertisseur a son **rendement**, comme en électricité : la puissance utile divisée par la puissance reçue.

Exemple du cours : le vérin d'une presse pousse une charge de 8 kN sur 0,2 m en 3 s. La force fournit le travail $W = F \times d = 8\,000 \times 0{,}2 = 1\,600$ J en 3 s, soit une puissance utile de $1\,600 / 3 \approx 533$ W. Côté huile, c'est la force pressante sur le piston, de surface ≈ 78,54 cm², qui pousse : la force demandée fixe la pression, $P = F / S$. Côté vitesse, le piston avance de $0{,}2 / 3 \approx 0{,}0667$ m/s parce que la pompe envoie $7{,}854 \times 10^{-3} \times 0{,}0667 \approx 5{,}24 \times 10^{-4}$ m³ d'huile par seconde, soit ≈ 31,4 L par minute. Ce volume par seconde est le **débit**, étudié en Terminale générale : la vitesse du piston vaut le débit divisé par sa surface.

Chaque étage perd une part de la puissance qu'il reçoit. Pour que la charge reçoive ≈ 533 W, il faut ajouter ce que perdent le vérin, ≈ 180 W, et les conduites, ≈ 105 W : la pompe doit envoyer ≈ 818 W à l'huile. Comme son rendement vaut 0,85, elle doit recevoir $818 / 0{,}85 \approx 962$ W de son moteur ; elle perd les ≈ 144 W restants.
:::

::: niveau Terminale
Une centrale hydraulique convertit l'énergie en trois étages. Le moteur électrique entraîne la pompe ; la pompe impose le **débit volumique** $Q$, et la charge du vérin impose la pression ; le vérin rend la puissance en force et en vitesse.

Les deux relations du vérin viennent de la Première et de la Terminale. La force pressante sur le piston de surface $S$ vaut $F = p \times S$ : la force demandée fixe la pression. La conservation du débit d'un fluide incompressible donne $Q = S \times v$ : le débit fixe la vitesse, $v = Q / S$. Exemple du cours : un piston de ≈ 78,54 cm² qui avance à $0{,}2 / 3 \approx 0{,}0667$ m/s demande $Q = 7{,}854 \times 10^{-3} \times 0{,}0667 \approx 5{,}24 \times 10^{-4}$ m³/s, soit ≈ 31,4 L/min.

Chaque étage perd une part de la puissance qu'il reçoit ; son rendement est le rapport de la puissance utile à la puissance absorbée. La charge de 8 kN poussée à ≈ 0,0667 m/s reçoit ≈ 533 W. Le vérin en perd ≈ 180 W et les conduites ≈ 105 W : la pompe doit donc fournir ≈ 818 W à l'huile et, de rendement 0,85, elle absorbe $818 / 0{,}85 \approx 962$ W.
:::

::: niveau BAC+1
Une centrale hydraulique convertit l'énergie en trois étages. Le moteur électrique entraîne la pompe ; la pompe crée le débit, que la charge met sous pression ; le vérin rend la puissance en force et en vitesse, $F = p \times S$ et $v = Q / S$. Chaque étage perd une part de la puissance qu'il reçoit.
:::

```mermaid
flowchart TB
    M["Moteur<br/>électrique"] --> P["Pompe<br/>crée le débit"]
    P --> L["Conduites et<br/>distributeur"]
    L --> V["Vérin<br/>force et vitesse"]
    P --> C["Pertes<br/>en chaleur"]
    L --> C
    V --> C
```

> **À retenir** : la pression suit la force, le débit suit la vitesse ; la puissance réunit les deux.

::: facile
Le moteur fait tourner la pompe.
La pompe pousse l'huile vers le vérin.
Le vérin pousse la pièce.
À chaque étape, une part de l'énergie chauffe l'huile.
:::

## Les pertes deviennent chaleur

<!-- zone-niveau pertes-chaleur : Première → BAC+1 -->
::: niveau Première
En Première, on a vu que les forces de frottement ne conservent pas l'énergie mécanique : l'énergie perdue chauffe les objets qui frottent. Dans une centrale, c'est l'huile qui frotte contre les parois des conduites, des coudes et du distributeur.

Ce frottement se mesure par une baisse de la pression le long du circuit : dans l'exemple du cours, l'huile perd 2 bar, soit $2 \times 10^5$ Pa, entre la pompe et le vérin. Les ingénieurs appellent cette baisse une **perte de charge**, notée $\Delta p$ ; elle n'est pas au programme de physique-chimie du lycée et elle est étudiée dans ce cours de BAC+1. Comme la puissance de l'huile est la pression fois le volume qui passe chaque seconde, ≈ $5{,}24 \times 10^{-4}$ m³ pour la presse qui avance de 0,2 m en 3 s, l'huile perd $2 \times 10^5 \times 5{,}24 \times 10^{-4} \approx 105$ W, qui la chauffent.

Le réservoir doit évacuer cette énergie vers l'air de l'atelier ; sinon l'huile, trop chaude, devient trop fluide, puis se dégrade.
:::

::: niveau Terminale
En Terminale, la relation de Bernoulli décrit l'écoulement permanent d'un fluide incompressible sans frottement. Dans une conduite horizontale de section constante, la conservation du débit garde la vitesse constante : Bernoulli prévoit alors la même pression à l'entrée et à la sortie.

Une huile réelle frotte sur les parois, dans les coudes et le distributeur : sa pression baisse de $\Delta p$ le long du circuit, c'est une **perte de charge**. Elle n'est pas au programme de physique-chimie de Terminale générale ; ce cours de BAC+1 la présente. La puissance perdue vaut $\Delta p \times Q$ : dans l'exemple du cours, 2 bar sous un débit de ≈ $5{,}24 \times 10^{-4}$ m³/s, celui de la presse qui avance de 0,2 m en 3 s, font $2 \times 10^5 \times 5{,}24 \times 10^{-4} \approx 105$ W, transférés à l'huile sous forme thermique.

Le réservoir évacue cette énergie vers l'air par un flux thermique ; s'il n'y suffit pas, l'huile, trop chaude, devient trop fluide, puis se dégrade.
:::

::: niveau BAC+1
Quand l'huile traverse une conduite, un coude ou un distributeur, sa pression baisse de $\Delta p$ : c'est une **perte de charge**. La puissance perdue, $\Delta p \times Q$, chauffe l'huile. Le réservoir doit l'évacuer, sinon l'huile devient trop fluide puis se dégrade.
:::

::: facile
L'huile frotte dans les tuyaux.
Ce frottement la réchauffe.
Le réservoir sert aussi à la refroidir.
:::

# Les formules

## La puissance hydraulique

$$P = p \times Q \qquad P \text{ (kW)} = \frac{p \text{ (bar)} \times Q \text{ (L/min)}}{600}$$

**Ce que cela représente.**

- **Données.** Une pompe débite 15 L/min sous 120 bar.
- **Méthode.** En unités SI, $p = 12 \times 10^6$ Pa et $Q = 2{,}5 \times 10^{-4}$ m³/s ; la règle d'atelier évite la conversion.
- **Résultat.** $P = 12 \times 10^6 \times 2{,}5 \times 10^{-4} = 3\,000$ W, et $120 \times 15 / 600 = 3$ kW.
- **Interprétation.** Le 600 vient des conversions : $10^5 \times 10^{-3} / 60 \approx 1{,}667$ W par bar et par L/min, soit 1 kW pour 600 bar·L/min.

![Diagramme pression-débit : la puissance hydraulique est l'aire du rectangle p × Q ; à 120 bar et 15 L/min, P = 12 × 10⁶ Pa × 2,5 × 10⁻⁴ m³/s = 3 000 W, soit 120 × 15 / 600 = 3 kW](img/hyd-diagramme.svg)

## Le vérin, les pertes et le rendement

$$F = p \times S \qquad v = \frac{Q}{S} \qquad P_{\text{pertes}} = \Delta p \times Q \qquad P_{\text{absorbée}} = \frac{P_{\text{utile}}}{\eta_1 \, \eta_2 \cdots}$$

**Ce que cela représente.**

- **Données.** Un vérin de ≈ 78,54 cm² pousse 8 kN à ≈ 0,0667 m/s ; la pompe a un rendement de 0,85.
- **Méthode.** On remonte la chaîne depuis la charge : chaque perte s'ajoute, chaque rendement divise.
- **Résultat.** $P_{\text{utile}} = F \times v = 8\,000 \times 0{,}2 / 3 \approx 533$ W ; la pompe absorbe ≈ 962 W (exemple travaillé).
- **Interprétation.** On divise par les rendements pour remonter vers le moteur ; multiplier sous-estimerait le moteur.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa ; 1 bar = $10^5$ Pa | 120 bar en sortie de pompe |
| $Q$ | débit, en m³/s ; 1 L/min ≈ $1{,}667 \times 10^{-5}$ m³/s | 15 L/min |
| $P$ | puissance, en W | 3 kW pour 120 bar et 15 L/min |
| $\Delta p$ | perte de charge, en Pa | 2 bar dans les conduites |
| $\eta$ | rendement d'un étage | pompe : 0,85 |
| $S$ | surface du piston, en m² | ≈ 78,54 cm² pour Ø 100 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Puissance hydraulique<br/>et vérins (BUT)"]
    D["Débit et<br/>continuité (Tle)"] --> N
    R["Puissance et<br/>rendement (fil 3)"] --> N
    M["Moteurs<br/>électriques (fil 5)"] --> N
    N --> T["Chaleur et<br/>transferts (fil 6)"]
    click S href "pression-statique-fluides.md"
    click D href "debit-continuite.md"
    click R href "../fil-3-energie-puissance/puissance-rendement.md"
    click M href "../fil-5-electricite-signaux/electromecanique-moteurs.md"
    click T href "../fil-6-thermique/chaleur-transferts.md"
```

La [statique](pression-statique-fluides.md) donnait la force, $F = p \times S$ ; le [débit](debit-continuite.md) donnait la vitesse, $v = Q / S$. Leur produit est la puissance, $F \times v = p \times Q$. On la compte étage par étage comme dans [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md), jusqu'au [moteur électrique](../fil-5-electricite-signaux/electromecanique-moteurs.md) qui entraîne la pompe.

Les pertes chauffent l'huile : le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) dit à quelle température le réservoir se stabilise. Ce cours termine le fil 7.

# Exemple travaillé

**La presse pousse une charge de 8 kN sur 200 mm en 3 s.** Le vérin a un diamètre de 100 mm et une tige de 56 mm. La chambre de retour reste à 5 bar, les conduites et le distributeur perdent 2 bar, le rendement de la pompe vaut 0,85. On cherche la puissance absorbée par la pompe.

**Étape 1, vitesse et débit.** La surface du piston vaut $S = \pi D^2 / 4 = \pi \times 0{,}1^2 / 4 \approx 7{,}854 \times 10^{-3}$ m², soit ≈ 78,54 cm².

$$v = \frac{d}{t} = \frac{0{,}2}{3} \approx 0{,}0667 \text{ m/s} \qquad Q = S \, v = 7{,}854 \times 10^{-3} \times \frac{0{,}2}{3} \approx 5{,}236 \times 10^{-4} \text{ m}^3/\text{s}$$

Soit ≈ 31,4 L/min.

**Étape 2, la pression dans le vérin.** La contre-pression agit sur la face annulaire, $S_{\text{ann}} = \pi (D^2 - d^2) / 4 = \pi (0{,}1^2 - 0{,}056^2) / 4 \approx 53{,}91$ cm². À vitesse constante, le piston est en équilibre, $p \, S = F + p_{\text{retour}} \, S_{\text{ann}}$, donc :

$$p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} = \frac{8\,000 + 5 \times 10^5 \times 5{,}391 \times 10^{-3}}{7{,}854 \times 10^{-3}} \approx 13{,}6 \text{ bar}$$

**Étape 3, les puissances.**

- À l'entrée du vérin : $P_{\text{vérin}} = p \, Q \approx 1{,}362 \times 10^6 \times 5{,}236 \times 10^{-4} \approx 713$ W.
- En sortie de pompe, 2 bar de plus : $P_{\text{hyd}} = (p + \Delta p) \, Q \approx 15{,}62 \times 31{,}42 / 600 \approx 0{,}818$ kW.
- Sur l'arbre de la pompe : $P_{\text{absorbée}} = P_{\text{hyd}} / \eta \approx 818 / 0{,}85 \approx 962$ W.

**Étape 4, le bilan.** La charge reçoit $P_{\text{utile}} = F \, v = 8\,000 \times 0{,}2 / 3 \approx 533$ W. Le rendement global vaut $\eta_{\text{global}} = P_{\text{utile}} / P_{\text{absorbée}} \approx 533 / 962 \approx 0{,}554$ ; $P_{\text{absorbée}} - P_{\text{utile}} \approx 962 - 533 \approx 429$ W chauffent l'huile pendant la course.

![Flux de puissance de la presse pour une course de 200 mm en 3 s : la pompe absorbe ≈ 962 W ; elle en perd ≈ 144 W, il reste ≈ 818 W hydrauliques ; les conduites et le distributeur en perdent ≈ 105 W, il reste ≈ 713 W à l'entrée du vérin ; la contre-pression en coûte ≈ 180 W ; ≈ 533 W poussent la charge de 8 kN ; rendement global ≈ 0,554](img/hyd-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** La puissance se rétrécit à chaque étage, de ≈ 962 W à ≈ 533 W.
- **Les flèches rouges.** La pompe, les conduites et la contre-pression perdent ≈ 144 W, ≈ 105 W et ≈ 180 W.
- **Interprétation.** La contre-pression est la plus grosse perte : un retour mieux dimensionné rapporte plus qu'une meilleure pompe.

# Pièges classiques

> **Piège classique** : dimensionner sur la force seule. La force fixe la pression, $p = F / S$ ; le temps de cycle fixe le débit, $Q = S \, d / t$. Pour une même charge et une même vitesse, un vérin plus petit demande plus de pression et moins de débit : la puissance utile $F \times v$ reste la même.

> **Piège n°2** : oublier la contre-pression. La chambre de retour pousse contre le mouvement : 5 bar sur ≈ 53,91 cm² font ≈ 2 695 N, environ un tiers de la charge de 8 kN.

> **Piège n°3** : multiplier par les rendements en remontant vers le moteur. $P_{\text{absorbée}} = P_{\text{utile}} / \eta$ : avec 0,85, multiplier au lieu de diviser sous-estime la puissance du moteur de ≈ 28 %.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La règle des 600

Calculer la puissance hydraulique, en kW, de trois centrales :

1. 100 bar et 10 L/min ;
2. 200 bar et 25 L/min ;
3. 300 bar et 40 L/min.

**Solution**

1. $100 \times 10 / 600 \approx 1{,}67$ kW.

2. $200 \times 25 / 600 \approx 8{,}33$ kW.

3. $300 \times 40 / 600 = 20$ kW. Avec un rendement global de 0,8, cette centrale dissiperait déjà 4 kW de chaleur : il lui faut un échangeur.

::: demonstration

**Données.** Trois couples pression-débit, en bar et en L/min.

**On cherche.** La puissance hydraulique $P$ de chaque centrale, en kW.

**Raisonnement.** Démonstration directe : de la définition $P = p \times Q$ en unités SI à la règle des 600, puis application numérique.

:::: calcul Puissance des trois centrales
- [3] On écrit la puissance en unités SI, puis on regroupe les conversions :

  $$P = p \times Q = p_{\text{bar}} \times 10^5 \times \frac{Q_{\text{L/min}} \times 10^{-3}}{60} \text{ W} = \frac{p_{\text{bar}} \times Q_{\text{L/min}}}{0{,}6} \text{ W} = \frac{p_{\text{bar}} \times Q_{\text{L/min}}}{600} \text{ kW}$$

- [4] $100 \times 10 / 600 \approx 1{,}67$ kW ; $200 \times 25 / 600 \approx 8{,}33$ kW ; $300 \times 40 / 600 = 20$ kW.
- [1] Les trois centrales transportent ≈ 1,67 kW, ≈ 8,33 kW et 20 kW.

::::

**Conclusion.** La règle des 600 donne ≈ 1,67 kW, ≈ 8,33 kW et 20 kW sans passer par les pascals.

:::

```python run
PA_PER_BAR = 1e5
M3_PER_LITRE = 1e-3
SECONDS_PER_MINUTE = 60
W_PER_KW = 1000
RULE_DIVISOR = 600                     # bar × L/min pour 1 kW

power_units = ((100, 10), (200, 25), (300, 40))     # bar, L/min

for pressure_bar, flow_l_min in power_units:
    pressure_pa = pressure_bar * PA_PER_BAR
    flow_m3_s = flow_l_min * M3_PER_LITRE / SECONDS_PER_MINUTE
    si_power_kw = pressure_pa * flow_m3_s / W_PER_KW
    rule_power_kw = pressure_bar * flow_l_min / RULE_DIVISOR
    print(f"{pressure_bar} bar, {flow_l_min} L/min : {si_power_kw:.2f} kW "
          f"(règle : {rule_power_kw:.2f} kW)")
```

![Puissance hydraulique P = p Q / 600 en kW, en fonction du débit en L/min, pour 100, 200 et 300 bar : 100 bar et 10 L/min donnent ≈ 1,67 kW ; 200 bar et 25 L/min, ≈ 8,33 kW ; 300 bar et 40 L/min, 20 kW](img/hyd-graphe-ex1.svg)

**Sur le graphe.**

- **Les trois droites.** À pression fixée, la puissance est proportionnelle au débit.
- **Les points.** Chaque centrale se lit sur la droite de sa pression.
- **Interprétation.** Doubler la pression ou doubler le débit double la puissance.

## Exercice 2 — L'étrangleur qui chauffe

Une pompe à cylindrée fixe débite 40 L/min ; son limiteur est réglé à 120 bar. Le vérin n'a besoin que de 25 L/min sous 100 bar : un étrangleur règle sa vitesse, et le surplus de débit retourne au réservoir par le limiteur.

1. Calculer la puissance fournie par la pompe et la puissance utile au vérin.
2. Calculer la puissance perdue dans l'étrangleur et dans le limiteur.
3. Le réservoir échange avec l'air, $h S = 50$ W/K. De combien l'huile s'échauffe-t-elle à l'équilibre ?

**Solution**

1. Pompe : $120 \times 40 / 600 = 8$ kW. Vérin : $100 \times 25 / 600 \approx 4{,}17$ kW.

2. Étrangleur : $20 \times 25 / 600 \approx 0{,}83$ kW. Limiteur : $120 \times 15 / 600 = 3$ kW. Au total, ≈ 3,83 kW partent en chaleur, et le rendement tombe à ≈ 52 %.

3. $\Delta\theta = 3\,833 / 50 \approx 77$ °C : c'est inacceptable. Une pompe à cylindrée variable, qui ne débite que 25 L/min sous 110 bar, ne perdrait que $110 \times 25 / 600 - 4{,}167 \approx 0{,}42$ kW, soit un échauffement de ≈ 8,3 °C.

::: demonstration

**Données.** Pompe : 40 L/min, 120 bar ; vérin : 25 L/min, 100 bar ; $h S = 50$ W/K.

**On cherche.** Les puissances de la pompe et du vérin, les pertes de l'étrangleur et du limiteur, puis l'échauffement $\Delta\theta$ de l'huile à l'équilibre.

**Raisonnement.** Démonstration directe : puissance hydraulique $P = p \times Q$ de chaque débit, bilan de puissance, puis équilibre thermique du réservoir.

:::: calcul Puissances de la pompe et du vérin
- [3] La puissance vaut la pression fois le débit :

  $$P = \frac{p \times Q}{600}$$

- [4] $P_{\text{pompe}} = 120 \times 40 / 600 = 8$ kW ; $P_{\text{vérin}} = 100 \times 25 / 600 \approx 4{,}17$ kW.
- [1] La pompe fournit 8 kW, le vérin en utilise ≈ 4,17 kW.

::::

:::: calcul Pertes
- [3] Chaque perte vaut la chute de pression fois le débit qui la traverse :

  $$P_{\text{pertes}} = \Delta p \times Q$$

- [4] Étrangleur : $(120 - 100) \times 25 / 600 \approx 0{,}83$ kW ; limiteur : $120 \times (40 - 25) / 600 = 3$ kW.
- [2] Total : $P_{\text{pertes}} \approx 0{,}83 + 3 \approx 3{,}83$ kW, et $P_{\text{pompe}} - P_{\text{vérin}} \approx 8 - 4{,}17 \approx 3{,}83$ kW : le bilan est fermé.
- [1] ≈ 3,83 kW partent en chaleur.

::::

:::: calcul Échauffement du réservoir
- [3] À l'équilibre, le réservoir évacue vers l'air toute la chaleur reçue, $P_{\text{pertes}} = h \, S \, \Delta\theta$, donc :

  $$\Delta\theta = \frac{P_{\text{pertes}}}{h \, S}$$

- [4] $\Delta\theta = 3\,833 / 50 \approx 76{,}7$ °C ; avec la pompe variable, $(4\,583 - 4\,167) / 50 \approx 8{,}3$ °C.
- [1] L'huile s'échaufferait de ≈ 77 °C avec la pompe fixe, de ≈ 8,3 °C avec la pompe variable.

::::

**Conclusion.** La pompe fixe gaspille ≈ 3,83 kW sur 8 kW et chauffe l'huile de ≈ 77 °C ; une pompe à cylindrée variable ramène les pertes à ≈ 0,42 kW.

:::

```python run
RULE_DIVISOR = 600                 # bar × L/min pour 1 kW
W_PER_KW = 1000

pump_flow, pump_pressure = 40, 120             # L/min, bar
cylinder_flow, cylinder_pressure = 25, 100     # L/min, bar
variable_pump_pressure = 110                   # bar
heat_transfer = 50                             # h S, en W/K

pump_power = pump_pressure * pump_flow / RULE_DIVISOR
useful_power = cylinder_pressure * cylinder_flow / RULE_DIVISOR
throttle_drop = pump_pressure - cylinder_pressure
throttle_loss = throttle_drop * cylinder_flow / RULE_DIVISOR
relief_flow = pump_flow - cylinder_flow
relief_loss = pump_pressure * relief_flow / RULE_DIVISOR
losses = throttle_loss + relief_loss
temperature_rise = W_PER_KW * losses / heat_transfer
variable_pump_power = variable_pump_pressure * cylinder_flow / RULE_DIVISOR
variable_losses = variable_pump_power - useful_power
variable_rise = W_PER_KW * variable_losses / heat_transfer
print(f"pompe {pump_power:.2f} kW, utile {useful_power:.2f} kW")
print(f"étrangleur {throttle_loss:.2f} kW, limiteur {relief_loss:.2f} kW, "
      f"pertes {losses:.2f} kW")
print(f"échauffement : {temperature_rise:.1f} °C")
print(f"pompe variable : pertes {variable_losses:.2f} kW, "
      f"échauffement {variable_rise:.1f} °C")
```

![Diagramme pression-débit de la centrale à pompe fixe de 40 L/min réglée à 120 bar : le vérin utilise 25 L/min à 100 bar, ≈ 4,17 kW ; l'étrangleur perd 20 bar sur 25 L/min, ≈ 0,83 kW ; le limiteur renvoie 15 L/min au réservoir sous 120 bar, 3 kW ; la pompe fournit 8 kW, dont ≈ 3,83 kW partent en chaleur](img/hyd-graphe-ex2.svg)

**Sur le graphe.**

- **Le grand rectangle.** La pompe fournit 120 bar × 40 L/min, soit 8 kW.
- **Le rectangle vert.** Seuls ≈ 4,17 kW servent au vérin.
- **Les rectangles orange et rouge.** L'étrangleur et le limiteur transforment ≈ 3,83 kW en chaleur.
- **Interprétation.** Régler une vitesse en étranglant un débit trop grand coûte cher : on paie en chaleur ce qu'on économise sur la pompe.

## Exercice 3 — La centrale de la presse (exercice pivot : du vérin au moteur)

On reprend la presse de l'exemple travaillé, mais la course de 200 mm doit se faire en 2 s. La charge, 8 kN, et la contre-pression, 5 bar, ne changent pas. Les pertes de charge des conduites croissent comme le carré du débit : 2 bar à 31,4 L/min deviennent 4,5 bar. Le cycle dure 10 s ; hors de la course de travail, on néglige les pertes.

![Centrale hydraulique de la presse : un moteur électrique entraîne la pompe, qui aspire dans le réservoir ; un limiteur de pression protège le circuit ; le distributeur envoie l'huile au vérin de diamètre 100 mm, qui pousse une charge de 8 kN ; le retour passe par le réservoir, qui évacue la chaleur](img/hyd-montage.svg)

1. Calculer le débit, la pression dans le vérin et la puissance utile.
2. Calculer la pression en sortie de pompe et la puissance absorbée par la pompe. Quel moteur normalisé choisir parmi 1,5 kW et 2,2 kW ?
3. Le réservoir échange $h S = 15$ W/K avec l'air de l'atelier, à 20 °C. À quelle température l'huile se stabilise-t-elle ?

**Solution**

1. $v = 0{,}1$ m/s, $Q \approx 7{,}854 \times 10^{-4}$ m³/s, soit ≈ 47,1 L/min ; la pression ne dépend que des efforts, ≈ 13,6 bar ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.

2. $p_{\text{pompe}} \approx 13{,}6 + 4{,}5 \approx 18{,}1$ bar ; $P_{\text{hyd}} = 18{,}1 \times 47{,}1 / 600 \approx 1{,}42$ kW ; $P_{\text{absorbée}} = 1\,423 / 0{,}85 \approx 1\,674$ W. Le moteur de 1,5 kW est trop juste : on prend 2,2 kW.

3. Pertes pendant la course : $1\,674 - 800 \approx 874$ W, durant 2 s sur 10 s, soit ≈ 175 W en moyenne. $\Delta\theta \approx 175 / 15 \approx 11{,}7$ °C : l'huile se stabilise vers ≈ 31,7 °C.

::: demonstration

**Données.** $F = 8\,000$ N ; $S \approx 7{,}854 \times 10^{-3}$ m² ; $S_{\text{ann}} \approx 5{,}391 \times 10^{-3}$ m² ; course 0,2 m en 2 s ; $p_{\text{retour}} = 5$ bar ; $\Delta p = 4{,}5$ bar ; $\eta_{\text{pompe}} = 0{,}85$ ; $h S = 15$ W/K.

**On cherche.** Le débit $Q$, la pression $p$, la puissance utile, la puissance absorbée par la pompe et la température $\theta$ de l'huile à l'équilibre.

**Raisonnement.** Démonstration directe : continuité, équilibre du piston et puissance hydraulique, puis rendement de la pompe et équilibre thermique du réservoir.

:::: calcul Débit, pression et puissance utile
- [3] On écrit la continuité, l'équilibre du piston et la puissance utile :

  $$Q = S \, v \qquad p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} \qquad P_{\text{utile}} = F \, v$$

- [4] $Q \approx 7{,}854 \times 10^{-3} \times 0{,}1 \approx 7{,}854 \times 10^{-4}$ m³/s, soit $7{,}854 \times 10^{-4} \times 60\,000 \approx 47{,}1$ L/min ; $p = (8\,000 + 2\,695) / 7{,}854 \times 10^{-3} \approx 1{,}362 \times 10^6$ Pa ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.
- [1] Il faut ≈ 47,1 L/min sous ≈ 13,6 bar pour 800 W utiles.

::::

:::: calcul Puissance absorbée par la pompe
- [3] On ajoute la perte de charge, puis on divise par le rendement :

  $$P_{\text{absorbée}} = \frac{(p + \Delta p) \times Q}{\eta_{\text{pompe}}}$$

- [4] $(1{,}362 \times 10^6 + 0{,}45 \times 10^6) \times 7{,}854 \times 10^{-4} \approx 1\,423$ W, puis $1\,423 / 0{,}85 \approx 1\,674$ W.
- [1] La pompe absorbe ≈ 1 674 W : on choisit le moteur de 2,2 kW.

::::

:::: calcul Température de l'huile
- [3] On moyenne les pertes sur le cycle, puis on écrit l'équilibre du réservoir :

  $$\overline{P} = \left(P_{\text{absorbée}} - P_{\text{utile}}\right) \frac{t_{\text{course}}}{t_{\text{cycle}}} \qquad \theta = \theta_{\text{air}} + \frac{\overline{P}}{h \, S}$$

- [4] $\overline{P} \approx (1\,674 - 800) \times 2 / 10 \approx 874 \times 2 / 10 \approx 175$ W ; $\theta = 20 + 175 / 15 \approx 31{,}7$ °C.
- [1] L'huile se stabilise vers ≈ 31,7 °C.

::::

**Conclusion.** Pour une course en 2 s, la pompe débite ≈ 47,1 L/min et absorbe ≈ 1 674 W : il faut un moteur de 2,2 kW. Les ≈ 175 W de pertes moyennes stabilisent l'huile vers ≈ 31,7 °C, sans échangeur.

:::

```python run
from math import pi

PA_PER_BAR = 1e5
L_MIN_PER_M3_S = 60_000

load, stroke, stroke_time, cycle_time = 8000, 0.2, 2, 10   # N, m, s, s
bore, rod = 0.100, 0.056                                    # m
return_pressure, line_loss = 5e5, 4.5e5                     # Pa
pump_efficiency = 0.85                                      # sans unité
heat_transfer, air_temperature = 15, 20                     # W/K, °C

full_area = pi * bore**2 / 4
annular_area = pi * (bore**2 - rod**2) / 4
speed = stroke / stroke_time
flow = full_area * speed
pressure = (load + return_pressure * annular_area) / full_area
useful_power = load * speed
absorbed_power = (pressure + line_loss) * flow / pump_efficiency
mean_losses = (absorbed_power - useful_power) * stroke_time / cycle_time
oil_temperature = air_temperature + mean_losses / heat_transfer
print(f"Q = {flow * L_MIN_PER_M3_S:.1f} L/min, "
      f"p = {pressure / PA_PER_BAR:.1f} bar")
print(f"utile {useful_power:.0f} W, absorbée {absorbed_power:.0f} W")
print(f"pertes moyennes {mean_losses:.0f} W, huile à {oil_temperature:.1f} °C")
```

![Flux de puissance de la presse pour une course de 200 mm en 2 s : le moteur fournit ≈ 1 674 W à la pompe ; la pompe perd ≈ 251 W ; les conduites, à 4,5 bar de perte, ≈ 353 W ; la contre-pression ≈ 270 W ; 800 W poussent la charge ; pertes ≈ 874 W, rendement ≈ 0,478](img/hyd-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** De ≈ 1 674 W sur l'arbre de la pompe, 800 W arrivent à la charge.
- **La flèche des conduites.** À ≈ 47,1 L/min, les conduites perdent ≈ 353 W, plus que la pompe.
- **Interprétation.** Aller 1,5 fois plus vite coûte ≈ 1,74 fois plus de puissance : les pertes de charge croissent plus vite que le débit.

# Ce qu'il faut retenir

- La puissance hydraulique est le produit de la pression et du débit.
  - $\boldsymbol{P = p \times Q}$
  - $\boldsymbol{P \text{ (kW)} = \dfrac{p \text{ (bar)} \times Q \text{ (L/min)}}{600}}$
- La pression fixe la force, le débit fixe la vitesse.
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{v = \dfrac{Q}{S}}$
- Toute chute de pression traversée par un débit devient de la chaleur.
  - $\boldsymbol{P_{\text{pertes}} = \Delta p \times Q}$
- On remonte vers le moteur en divisant par les rendements.
  - $\boldsymbol{P_{\text{absorbée}} = \dfrac{P_{\text{utile}}}{\eta}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Estimer une puissance de tête | $P = p Q / 600$, en bar, L/min et kW | Exercice 1 |
| Trouver la pression d'un vérin | $p = (F + p_{\text{retour}} S_{\text{ann}}) / S$ | Exemple travaillé |
| Choisir un moteur | $P_{\text{absorbée}} = P_{\text{utile}} / \eta$ | Exercice 3 |
| Compter la chaleur d'un circuit | $\Delta p \times Q$ pour chaque perte | Exercice 2 |
| Prévoir la température de l'huile | $\theta = \theta_{\text{air}} + \overline{P} / (h S)$ | Exercice 3 |

# Ressources et liens

- [Vidéos : puissance hydraulique P = p Q (YouTube)](https://www.youtube.com/results?search_query=puissance+hydraulique+pression+d%C3%A9bit+calcul)
- [Vidéos : dimensionnement d'un vérin hydraulique (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+v%C3%A9rin+hydraulique+force+vitesse)
- [Vidéos : pompe à cylindrée variable, load sensing (YouTube)](https://www.youtube.com/results?search_query=pompe+cylindr%C3%A9e+variable+load+sensing+hydraulique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
