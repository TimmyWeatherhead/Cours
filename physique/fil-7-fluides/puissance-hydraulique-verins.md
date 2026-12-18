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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; ce cours la prépare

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

## Exercice 1 — La force et la vitesse d'un vérin

**Difficulté : 1/5**

**Énoncé.** Un vérin de diamètre 63 mm est alimenté à 100 bar par une pompe de 20 L/min. Sa course vaut 300 mm.

1. Calculer la surface du piston et la force de sortie.
2. Calculer la vitesse de sortie et la durée de la course.

**Solution**

1. **Force.** $S = \pi \times 0{,}063^2 / 4 \approx 3{,}117 \times 10^{-3}$ m² ; $F = 10^7 \times 3{,}117 \times 10^{-3} \approx 31\,200$ N.
2. **Vitesse.** $Q \approx 3{,}333 \times 10^{-4}$ m³/s ; $v = Q / S \approx 0{,}107$ m/s ; la course dure $0{,}3 / 0{,}107 \approx 2{,}81$ s.

::: demonstration

**Données.** $D = 0{,}063$ m ; $p = 100$ bar $= 10^7$ Pa ; $Q = 20$ L/min ; course $d = 0{,}3$ m.

**On cherche.** La force de sortie, la vitesse de sortie et la durée de la course.

**Raisonnement.** Démonstration directe : la pression donne la force, $F = p S$ ; le débit donne la vitesse, $v = Q / S$.

**Étape 1, force.**

$$F = p \, S = 10^7 \times \frac{\pi \times 0{,}063^2}{4} \approx 31\,200 \text{ N}$$

**Étape 2, vitesse et durée.** $Q = 20 \times 10^{-3} / 60 \approx 3{,}333 \times 10^{-4}$ m³/s, donc :

$$v = \frac{Q}{S} = \frac{3{,}333 \times 10^{-4}}{3{,}117 \times 10^{-3}} \approx 0{,}107 \text{ m/s}$$

La course dure $t = d / v \approx 2{,}81$ s.

**Conclusion.** Le vérin pousse avec environ 31,2 kN et sort à environ 0,107 m/s : la course de 300 mm dure environ 2,81 s.

:::

```python run
from math import pi

BORE_M = 0.063
PRESSURE_PA = 100e5
FLOW_M3_S = 20e-3 / 60
STROKE_M = 0.3


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


area = pi * BORE_M ** 2 / 4
speed = FLOW_M3_S / area
print(f"surface : {fr(area * 1e3)} × 10^-3 m² ; force : {fr(PRESSURE_PA * area / 1000, 1)} kN")
print(f"vitesse : {fr(speed)} m/s ; durée de la course : {fr(STROKE_M / speed, 2)} s")
```

![Exercice 1 : vérin Ø 63 alimenté à 100 bar et 20 L/min ; la pression donne la force, ≈ 31,2 kN ; le débit donne la vitesse, ≈ 0,107 m/s ; course de 300 mm en ≈ 2,81 s](img/hyd-verin-63.svg)

**Sur le schéma.**

- **La flèche rouge.** La force ne dépend que de la pression et de la surface.
- **La flèche verte.** La vitesse ne dépend que du débit et de la surface.
- **Interprétation.** Pour aller plus vite, on augmente le débit ; pour pousser plus fort, on augmente la pression ou le diamètre.

## Exercice 2 — La règle des 600

**Difficulté : 2/5**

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

## Exercice 3 — L'étrangleur qui chauffe

**Difficulté : 3/5**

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

## Exercice 4 — Le moteur hydraulique d'un convoyeur

**Difficulté : 3/5**

**Énoncé.** Un convoyeur de copeaux est entraîné par un moteur hydraulique de cylindrée $V_g = 50$ cm³ par tour. Il reçoit 30 L/min sous une différence de pression de 150 bar entre son entrée et sa sortie. On néglige les fuites et les frottements.

1. Calculer sa vitesse de rotation, en tr/min.
2. Calculer la puissance hydraulique qu'il reçoit.
3. En déduire son couple, et vérifier la formule $C = \Delta p \, V_g / (2\pi)$.

**Solution**

1. **Vitesse.** $N = Q / V_g = 30\,000 / 50 = 600$ tr/min.
2. **Puissance.** $P = 150 \times 30 / 600 = 7{,}5$ kW.
3. **Couple.** $\omega = 2\pi \times 600 / 60 \approx 62{,}8$ rad/s, donc $C = P / \omega \approx 119{,}4$ N·m ; et $\Delta p \, V_g / (2\pi) = 15 \times 10^6 \times 50 \times 10^{-6} / (2\pi) \approx 119{,}4$ N·m.

::: demonstration

**Données.** $V_g = 50 \times 10^{-6}$ m³/tr ; $Q = 30$ L/min $= 30\,000$ cm³/min ; $\Delta p = 150$ bar $= 15 \times 10^6$ Pa.

**On cherche.** La vitesse, la puissance et le couple du moteur hydraulique.

**Raisonnement.** Démonstration directe : chaque tour avale une cylindrée, donc $Q = V_g \, N$ ; la puissance hydraulique, $\Delta p \, Q$, devient sans pertes la puissance mécanique $C \, \omega$.

**Étape 1, vitesse.** $N = Q / V_g = 30\,000 / 50 = 600$ tr/min.

**Étape 2, puissance.** $P = \Delta p \, Q = 15 \times 10^6 \times 5 \times 10^{-4} = 7\,500$ W.

**Étape 3, couple.** Avec $N$ en tr/min, le débit vaut $Q = V_g \, N / 60$ en m³/s et $\omega = 2\pi N / 60$. On égale les deux puissances :

$$C = \frac{\Delta p \, Q}{\omega} = \frac{\Delta p \, V_g \, N / 60}{2\pi N / 60} = \frac{\Delta p \, V_g}{2\pi}$$

Ici, $C = 15 \times 10^6 \times 50 \times 10^{-6} / (2\pi) \approx 119{,}4$ N·m.

**Conclusion.** Le moteur tourne à 600 tr/min, reçoit 7,5 kW et donne un couple d'environ 119,4 N·m ; le couple dépend de la pression, la vitesse du débit.

:::

```python run
from math import pi

DISPLACEMENT_M3 = 50e-6
FLOW_M3_S = 30e-3 / 60
PRESSURE_DROP_PA = 150e5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


speed_rpm = FLOW_M3_S / DISPLACEMENT_M3 * 60
power = PRESSURE_DROP_PA * FLOW_M3_S
omega = 2 * pi * speed_rpm / 60
print(f"vitesse : {fr(speed_rpm, 0)} tr/min ; puissance : {fr(power / 1000)} kW")
print(f"couple P / ω : {fr(power / omega)} N·m ; Δp Vg / 2π : {fr(PRESSURE_DROP_PA * DISPLACEMENT_M3 / (2 * pi))} N·m")
```

![Exercice 4 : couple et vitesse du moteur hydraulique de 50 cm³/tr ; la vitesse croît avec le débit, 600 tr/min à 30 L/min ; le couple croît avec la pression, ≈ 119,4 N·m à 150 bar](img/hyd-hydromoteur.svg)

**Sur le graphe.**

- **La droite bleue.** Le couple est proportionnel à la différence de pression : ≈ 0,796 N·m par bar.
- **Le point rouge.** À 150 bar, il vaut ≈ 119,4 N·m.
- **Interprétation.** Comme pour le vérin, la pression fait l'effort et le débit fait la vitesse ; leur produit fait la puissance.

## Exercice 5 — Le montage différentiel

**Difficulté : 4/5**

**Énoncé.** Un vérin de diamètre 80 mm, tige de 56 mm, est alimenté par une pompe de 30 L/min, avec un limiteur à 100 bar. En montage normal, la chambre arrière (côté tige) se vide au réservoir. En montage différentiel, on relie la chambre arrière à la chambre avant : l'huile chassée côté tige rejoint celle de la pompe.

1. En montage normal, calculer la vitesse et la force de sortie.
2. En montage différentiel, la pression est la même dans les deux chambres. Montrer que la force vaut $p \times S_{\text{tige}}$ et que la vitesse vaut $Q / S_{\text{tige}}$. Les calculer.
3. Comparer les puissances dans les deux montages.

**Solution**

1. **Normal.** $S \approx 5{,}027 \times 10^{-3}$ m², $v = 5 \times 10^{-4} / S \approx 0{,}0995$ m/s, $F = 10^7 \times S \approx 50{,}3$ kN.
2. **Différentiel.** $S_{\text{tige}} \approx 2{,}463 \times 10^{-3}$ m² : $v \approx 0{,}203$ m/s et $F \approx 24{,}6$ kN. La tige sort environ 2 fois plus vite, avec environ 2 fois moins de force.
3. **Puissance.** $F \times v \approx 50{,}3 \times 0{,}0995 \approx 24{,}6 \times 0{,}203 \approx 5$ kW, soit $100 \times 30 / 600$ : la puissance de la pompe ne change pas.

::: demonstration

**Données.** $D = 0{,}08$ m ; $d = 0{,}056$ m ; $Q = 30$ L/min $= 5 \times 10^{-4}$ m³/s ; $p = 10^7$ Pa.

**On cherche.** Vitesse et force de sortie dans les deux montages, puis la puissance.

**Raisonnement.** Démonstration directe : on écrit l'équilibre des forces sur le piston et la conservation des volumes entre les deux chambres.

**Étape 1, montage normal.** $F = p \, S = 10^7 \times 5{,}027 \times 10^{-3} \approx 50\,300$ N et $v = Q / S \approx 0{,}0995$ m/s.

**Étape 2, force différentielle.** La même pression pousse sur la face pleine $S$ et retient sur la face annulaire $S - S_{\text{tige}}$ :

$$F = p \, S - p \, (S - S_{\text{tige}}) = p \, S_{\text{tige}} \approx 24\,600 \text{ N}$$

**Étape 3, vitesse différentielle.** La chambre avant reçoit $Q$ plus le débit chassé de l'arrière : $S v = Q + (S - S_{\text{tige}}) v$. D'où $S_{\text{tige}} \, v = Q$ et :

$$v = \frac{Q}{S_{\text{tige}}} = \frac{5 \times 10^{-4}}{2{,}463 \times 10^{-3}} \approx 0{,}203 \text{ m/s}$$

**Étape 4, puissance.** Dans les deux cas, $F \, v = p \, Q = 10^7 \times 5 \times 10^{-4} = 5\,000$ W.

**Conclusion.** Le montage différentiel double presque la vitesse de sortie, 0,203 m/s au lieu de 0,0995 m/s, en divisant la force par deux, 24,6 kN au lieu de 50,3 kN : la puissance reste 5 kW. On l'utilise pour les approches rapides, sous faible effort.

:::

```python run
from math import pi

BORE_M = 0.080
ROD_M = 0.056
FLOW_M3_S = 30e-3 / 60
PRESSURE_PA = 100e5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


full_area = pi * BORE_M ** 2 / 4
rod_area = pi * ROD_M ** 2 / 4
for label, area in (("normal", full_area), ("différentiel", rod_area)):
    speed = FLOW_M3_S / area
    force = PRESSURE_PA * area
    print(f"{label} : v = {fr(speed, 4)} m/s ; F = {fr(force / 1000)} kN ; "
          f"F v = {fr(force * speed / 1000, 2)} kW")
```

![Exercice 5 : les deux montages du vérin Ø 80, tige 56, à 30 L/min et 100 bar ; montage normal : 50,3 kN à 0,0995 m/s ; montage différentiel : 24,6 kN à 0,203 m/s ; même puissance, 5 kW](img/hyd-differentiel.svg)

**Sur le schéma.**

- **En haut.** En montage normal, l'huile de la chambre arrière part au réservoir.
- **En bas.** En montage différentiel, elle rejoint la chambre avant : le débit qui pousse le piston grandit.
- **Interprétation.** On échange de la force contre de la vitesse, à puissance égale ; c'est le même échange qu'avec un réducteur mécanique.

## Exercice 6 — La centrale de la presse

**Difficulté : 4/5**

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

## Exercice 7 — Une pompe ou deux pour la presse (exercice pivot : ne pas chauffer l'huile pour rien)

**Difficulté : 5/5**

**Énoncé.** Le vérin Ø 100 d'une presse fait, à chaque cycle, une approche de 300 mm à 0,15 m/s sous 20 bar, puis un pressage de 50 mm à 0,01 m/s sous 150 bar. On compare deux centrales. La centrale A a une seule pompe à cylindrée fixe, dimensionnée pour l'approche ; pendant le pressage, le surplus de débit retourne au réservoir par le limiteur, réglé à 150 bar. La centrale B a une pompe double : une grande pompe basse pression, mise à vide au-dessus de 20 bar, et une petite pompe haute pression pour le pressage ; on néglige la puissance de la grande pompe à vide. Les pompes ont un rendement de 0,85 ; le catalogue propose des moteurs de 2,2, 3, 4, 15 et 22 kW.

![Exercice 7 : presse à vérin Ø 100 ; approche de 300 mm à 0,15 m/s sous 20 bar, puis pressage de 50 mm à 0,01 m/s sous 150 bar ; centrale A à une pompe et limiteur, centrale B à pompe double](img/hyd-pompe-double.svg)

**Rappel.** [Proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : à pression fixée, la puissance $p Q / 600$ est proportionnelle au débit.

**Rappel.** [Calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) : l'énergie est l'intégrale de la puissance sur le temps, $E = \int P(t) \, \mathrm{d}t$ ; pour une puissance constante par morceaux, c'est la somme des aires des rectangles.

1. Calculer les durées et les débits de l'approche et du pressage.
2. Pour la centrale A, calculer la puissance hydraulique pendant chaque phase, puis l'énergie hydraulique par cycle.
3. Même calcul pour la centrale B.
4. Choisir le moteur de chaque centrale. Conclure.

**Solution**

1. **Phases.** Approche : 2 s et $Q = 7{,}854 \times 10^{-3} \times 0{,}15 \approx 70{,}7$ L/min. Pressage : 5 s et $Q \approx 4{,}71$ L/min.
2. **Centrale A.** Approche : $20 \times 70{,}7 / 600 \approx 2{,}36$ kW. Pressage : toute la pompe débite sous 150 bar, $150 \times 70{,}7 / 600 \approx 17{,}7$ kW. Énergie : $2{,}356 \times 2 + 17{,}67 \times 5 \approx 93{,}1$ kJ.
3. **Centrale B.** Approche : ≈ 2,36 kW. Pressage : $150 \times 4{,}71 / 600 \approx 1{,}18$ kW. Énergie : $4{,}71 + 5{,}89 \approx 10{,}6$ kJ.
4. **Moteurs.** A : $17{,}7 / 0{,}85 \approx 20{,}8$ kW, donc 22 kW. B : $2{,}36 / 0{,}85 \approx 2{,}77$ kW, donc 3 kW. La centrale A transforme ≈ 82,5 kJ de plus par cycle en chaleur dans le limiteur.

**Décision : centrale B à pompe double, moteur de 3 kW au lieu de 22 kW ; 10,6 kJ hydrauliques par cycle au lieu de 93,1 kJ.**

::: demonstration

**Données.** $S = \pi \times 0{,}1^2 / 4 \approx 7{,}854 \times 10^{-3}$ m² ; approche 0,3 m à 0,15 m/s sous 20 bar ; pressage 0,05 m à 0,01 m/s sous 150 bar ; rendement 0,85 ; moteurs de 2,2 à 22 kW.

**On cherche.** La puissance maximale et l'énergie par cycle de chaque centrale, puis le moteur de chacune.

**Raisonnement.** Démonstration par disjonction des cas : on calcule, pour chaque centrale et chaque phase, la puissance hydraulique $P = p Q$, puis l'énergie par cycle comme somme de puissances constantes multipliées par des durées.

**Étape 1, phases.** Durées : $0{,}3 / 0{,}15 = 2$ s et $0{,}05 / 0{,}01 = 5$ s. Débits : $Q = S v$, soit $1{,}178 \times 10^{-3}$ m³/s ≈ 70,7 L/min, puis $7{,}854 \times 10^{-5}$ m³/s ≈ 4,71 L/min.

**Étape 2, centrale A.** La pompe débite toujours 70,7 L/min. Pendant le pressage, le vérin n'en prend que 4,71 L/min ; le reste passe par le limiteur, sous la même pression de 150 bar :

$$P_A = \frac{150 \times 70{,}7}{600} \approx 17{,}7 \text{ kW}$$

L'énergie vaut $E_A = 2{,}356 \times 2 + 17{,}67 \times 5 \approx 93{,}1$ kJ.

**Étape 3, centrale B.** Pendant le pressage, seule la petite pompe débite sous 150 bar :

$$P_B = \frac{150 \times 4{,}71}{600} \approx 1{,}18 \text{ kW}$$

L'énergie vaut $E_B = 2{,}356 \times 2 + 1{,}178 \times 5 \approx 10{,}6$ kJ.

**Étape 4, moteurs.** Le moteur doit fournir la plus grande puissance hydraulique divisée par le rendement : A, ≈ 20,8 kW, donc 22 kW ; B, ≈ 2,77 kW, donc 3 kW.

**Conclusion.** La centrale à pompe double fait le même travail avec un moteur de 3 kW et environ 10,6 kJ par cycle ; la centrale à une pompe demande 22 kW et chauffe l'huile d'environ 82,5 kJ par cycle dans son limiteur.

:::

```python run
from math import pi

BORE_M = 0.1
APPROACH = {"stroke_m": 0.3, "speed": 0.15, "bar": 20}
PRESSING = {"stroke_m": 0.05, "speed": 0.01, "bar": 150}
EFFICIENCY = 0.85
MOTORS_KW = (2.2, 3, 4, 15, 22)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def kw(bar, l_per_min):
    return bar * l_per_min / 600


area = pi * BORE_M ** 2 / 4
phases = {}
for name, phase in (("approche", APPROACH), ("pressage", PRESSING)):
    duration = phase["stroke_m"] / phase["speed"]
    flow = area * phase["speed"] * 60_000
    phases[name] = (duration, flow, phase["bar"])
    print(f"{name} : {fr(duration, 0)} s ; {fr(flow)} L/min sous {phase['bar']} bar")

t_app, q_app, p_app = phases["approche"]
t_pr, q_pr, p_pr = phases["pressage"]
plants = {"A (une pompe)": (kw(p_app, q_app), kw(p_pr, q_app)),
          "B (pompe double)": (kw(p_app, q_app), kw(p_pr, q_pr))}
for plant, (p1, p2) in plants.items():
    energy = p1 * t_app + p2 * t_pr
    needed = max(p1, p2) / EFFICIENCY
    motor = min(m for m in MOTORS_KW if m >= needed)
    print(f"centrale {plant} : {fr(p1)} kW puis {fr(p2)} kW ; {fr(energy, 1)} kJ par cycle ; "
          f"moteur ≥ {fr(needed)} kW -> {fr(motor, 1)} kW")
```

![Exercice 7 : puissance hydraulique au cours d'un cycle de 7 s ; centrale A : 2,36 kW pendant 2 s puis 17,7 kW pendant 5 s, 93,1 kJ ; centrale B : 2,36 kW puis 1,18 kW, 10,6 kJ](img/hyd-pompe-double-graphe.svg)

**Sur le graphe.**

- **La courbe rouge.** Pendant le pressage, la centrale A fournit 17,7 kW, dont presque tout part en chaleur dans le limiteur.
- **La courbe verte.** La centrale B ne fournit que 1,18 kW pendant le pressage.
- **Interprétation.** L'aire sous chaque courbe est l'énergie par cycle : 93,1 kJ contre 10,6 kJ. Le moteur se choisit sur la hauteur de la courbe, la facture et l'échauffement sur son aire.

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
| Trouver l'effort et la vitesse d'un vérin | $F = p S$ et $v = Q / S$ | Exercice 1 |
| Estimer une puissance de tête | $P = p Q / 600$, en bar, L/min et kW | Exercice 2 |
| Trouver la pression d'un vérin | $p = (F + p_{\text{retour}} S_{\text{ann}}) / S$ | Exemple travaillé |
| Trouver le couple d'un moteur hydraulique | $C = \Delta p V_g / (2\pi)$ | Exercice 4 |
| Comparer montage normal et différentiel | $F = p S_{\text{tige}}$, $v = Q / S_{\text{tige}}$ | Exercice 5 |
| Choisir un moteur | $P_{\text{absorbée}} = P_{\text{utile}} / \eta$ | Exercice 6 |
| Compter la chaleur d'un circuit | $\Delta p \times Q$ pour chaque perte | Exercice 3 |
| Prévoir la température de l'huile | $\theta = \theta_{\text{air}} + \overline{P} / (h S)$ | Exercice 6 |
| Choisir entre une pompe et une pompe double | $E = \int P \, \mathrm{d}t$, somme des $P \times \Delta t$ | Exercice 7 |

# Ressources et liens

- [Vidéos : puissance hydraulique P = p Q (YouTube)](https://www.youtube.com/results?search_query=puissance+hydraulique+pression+d%C3%A9bit+calcul)
- [Vidéos : dimensionnement d'un vérin hydraulique (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+v%C3%A9rin+hydraulique+force+vitesse)
- [Vidéos : pompe à cylindrée variable, load sensing (YouTube)](https://www.youtube.com/results?search_query=pompe+cylindr%C3%A9e+variable+load+sensing+hydraulique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
