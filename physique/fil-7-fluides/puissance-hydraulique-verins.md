---
titre: Puissance hydraulique et vérins
niveau: avance
classe: BAC+1
tags: [but-gmp, hydraulique, puissance hydraulique, vérin, pompe, rendement, pertes de charge, limiteur de pression, centrale hydraulique]
ordre: 3
resume: La puissance hydraulique est le produit de la pression et du débit, P = p × Q, soit p (bar) × Q (L/min) / 600 en kW. Une centrale convertit la puissance du moteur en puissance hydraulique, puis le vérin la rend en force et en vitesse ; chaque étage a son rendement, et toutes les pertes, Δp × Q, finissent en chaleur dans l'huile.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [débit et continuité](debit-continuite.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : refroidir une centrale avec le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) (BUT)

# Ce que la notion représente

## Effort fois flux

Une puissance est toujours le produit d'un **effort** et d'un **flux**. En électricité, la tension fois l'intensité ; en rotation, le couple fois la vitesse angulaire ; en hydraulique, la **pression** fois le **débit**. 120 bar sous 5 L/min transportent 1 kW, autant que 230 V sous 4,35 A.

![Une même forme de puissance dans trois domaines, effort fois flux : en électricité, P = U I, 230 V × 4,35 A ≈ 1 kW ; en mécanique de rotation, P = C ω, 6,37 N·m × 157 rad/s ≈ 1 kW ; en hydraulique, P = p Q, 120 bar × 5 L/min = 1 kW](img/hyd-analogie.svg)

::: facile
La puissance dit combien d'énergie passe chaque seconde.
En hydraulique, elle vient de la pression et du débit.
Une forte pression avec un grand débit donne une grande puissance.
:::

## La chaîne de la centrale

Une centrale hydraulique convertit l'énergie en trois étages. Le moteur électrique entraîne la pompe ; la pompe crée le débit, que la charge met sous pression ; le vérin rend la puissance en force et en vitesse, $F = p \times S$ et $v = Q / S$. Chaque étage perd une part de la puissance qu'il reçoit.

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

Quand l'huile traverse une conduite, un coude ou un distributeur, sa pression baisse de $\Delta p$ : c'est une **perte de charge**. La puissance perdue, $\Delta p \times Q$, chauffe l'huile. Le réservoir doit l'évacuer, sinon l'huile s'épaissit puis se dégrade.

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
- **Interprétation.** Le 600 vient des conversions : $10^5 \times 10^{-3} / 60 = 1{,}667$ W par bar et par L/min, soit 1 kW pour 600 bar·L/min.

![Diagramme pression-débit : la puissance hydraulique est l'aire du rectangle p × Q ; à 120 bar et 15 L/min, P = 12 × 10⁶ Pa × 2,5 × 10⁻⁴ m³/s = 3 000 W, soit 120 × 15 / 600 = 3 kW](img/hyd-diagramme.svg)

## Le vérin, les pertes et le rendement

$$F = p \times S \qquad v = \frac{Q}{S} \qquad P_{\text{pertes}} = \Delta p \times Q \qquad P_{\text{absorbée}} = \frac{P_{\text{utile}}}{\eta_1 \, \eta_2 \cdots}$$

**Ce que cela représente.**

- **Données.** Un vérin de 78,54 cm² pousse 8 kN à 0,0667 m/s ; la pompe a un rendement de 0,85.
- **Méthode.** On remonte la chaîne depuis la charge : chaque perte s'ajoute, chaque rendement divise.
- **Résultat.** $P_{\text{utile}} = F \times v = 8\,000 \times 0{,}0667 \approx 533$ W ; la pompe absorbe 962 W (exemple travaillé).
- **Interprétation.** On divise par les rendements pour remonter vers le moteur ; multiplier sous-estimerait le moteur.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa ; 1 bar = $10^5$ Pa | 120 bar en sortie de pompe |
| $Q$ | débit, en m³/s ; 1 L/min = $1{,}667 \times 10^{-5}$ m³/s | 15 L/min |
| $P$ | puissance, en W | 3 kW pour 120 bar et 15 L/min |
| $\Delta p$ | perte de charge, en Pa | 2 bar dans les conduites |
| $\eta$ | rendement d'un étage | pompe : 0,85 |
| $S$ | surface du piston, en m² | 78,54 cm² pour Ø 100 |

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

**Étape 1, vitesse et débit.**

$$v = \frac{0{,}2}{3} \approx 0{,}0667 \text{ m/s} \qquad Q = S \, v = 7{,}854 \times 10^{-3} \times 0{,}0667 \approx 5{,}236 \times 10^{-4} \text{ m}^3/\text{s}$$

Soit 31,4 L/min.

**Étape 2, la pression dans le vérin.** La contre-pression agit sur la face annulaire, $S_{\text{ann}} = 53{,}91$ cm² :

$$p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} = \frac{8\,000 + 5 \times 10^5 \times 5{,}391 \times 10^{-3}}{7{,}854 \times 10^{-3}} \approx 13{,}6 \text{ bar}$$

**Étape 3, les puissances.**

- À l'entrée du vérin : $1{,}362 \times 10^6 \times 5{,}236 \times 10^{-4} \approx 713$ W.
- En sortie de pompe, 2 bar de plus : $15{,}6 \times 31{,}4 / 600 \approx 0{,}818$ kW.
- Sur l'arbre de la pompe : $818 / 0{,}85 \approx 962$ W.

**Étape 4, le bilan.** La charge reçoit $8\,000 \times 0{,}0667 \approx 533$ W. Le rendement global vaut $533 / 962 \approx 0{,}554$ ; 429 W chauffent l'huile pendant la course.

![Flux de puissance de la presse pour une course de 200 mm en 3 s : la pompe absorbe 962 W ; elle en perd 144 W, il reste 818 W hydrauliques ; les conduites et le distributeur en perdent 105 W, il reste 713 W à l'entrée du vérin ; la contre-pression en coûte 180 W ; 533 W poussent la charge de 8 kN ; rendement global 0,554](img/hyd-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** La puissance se rétrécit à chaque étage, de 962 W à 533 W.
- **Les flèches rouges.** La pompe, les conduites et la contre-pression perdent 144 W, 105 W et 180 W.
- **Interprétation.** La contre-pression est la plus grosse perte : un retour mieux dimensionné rapporte plus qu'une meilleure pompe.

# Pièges classiques

> **Piège classique** : dimensionner sur la force seule. La force fixe la pression, $p = F / S$ ; le temps de cycle fixe le débit, $Q = S \, d / t$. Pour une même charge et une même vitesse, un vérin plus petit demande plus de pression et moins de débit : la puissance utile $F \times v$ reste la même.

> **Piège n°2** : oublier la contre-pression. La chambre de retour pousse contre le mouvement : 5 bar sur 53,91 cm² font 2 696 N, un tiers de la charge de 8 kN.

> **Piège n°3** : multiplier par les rendements en remontant vers le moteur. $P_{\text{absorbée}} = P_{\text{utile}} / \eta$ : avec 0,85, multiplier au lieu de diviser sous-estime la puissance du moteur de 28 %.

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

:::: calcul Puissance des trois centrales
- [3] On écrit la puissance en unités SI, puis on regroupe les conversions :

  $$P = p \times Q = p_{\text{bar}} \times 10^5 \times \frac{Q_{\text{L/min}} \times 10^{-3}}{60} = \frac{p_{\text{bar}} \times Q_{\text{L/min}}}{600} \text{ kW}$$

- [4] $100 \times 10 / 600 \approx 1{,}67$ kW ; $200 \times 25 / 600 \approx 8{,}33$ kW ; $300 \times 40 / 600 = 20$ kW.
- [1] Les trois centrales transportent 1,67 kW, 8,33 kW et 20 kW.

::::

**Conclusion.** La règle des 600 donne 1,67 kW, 8,33 kW et 20 kW sans passer par les pascals.

:::

```python run
centrales = ((100, 10), (200, 25), (300, 40))     # bar, L/min

for pression, debit in centrales:
    puissance_si = pression * 1e5 * debit * 1e-3 / 60
    print(f"{pression} bar, {debit} L/min : {puissance_si / 1000:.2f} kW (règle : {pression * debit / 600:.2f} kW)")
```

![Puissance hydraulique P = p Q / 600 en kW, en fonction du débit en L/min, pour 100, 200 et 300 bar : 100 bar et 10 L/min donnent 1,67 kW ; 200 bar et 25 L/min, 8,33 kW ; 300 bar et 40 L/min, 20 kW](img/hyd-graphe-ex1.svg)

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

2. Étrangleur : $20 \times 25 / 600 \approx 0{,}83$ kW. Limiteur : $120 \times 15 / 600 = 3$ kW. Au total, 3,83 kW partent en chaleur, et le rendement tombe à 52 %.

3. $\Delta\theta = 3\,833 / 50 \approx 77$ °C : c'est inacceptable. Une pompe à cylindrée variable, qui ne débite que 25 L/min sous 110 bar, ne perdrait que $110 \times 25 / 600 - 4{,}17 \approx 0{,}42$ kW, soit un échauffement de 8,3 °C.

::: demonstration

**Données.** Pompe : 40 L/min, 120 bar ; vérin : 25 L/min, 100 bar ; $h S = 50$ W/K.

:::: calcul Puissances de la pompe et du vérin
- [3] La puissance vaut la pression fois le débit :

  $$P = \frac{p \times Q}{600}$$

- [4] $P_{\text{pompe}} = 120 \times 40 / 600 = 8$ kW ; $P_{\text{vérin}} = 100 \times 25 / 600 \approx 4{,}17$ kW.
- [1] La pompe fournit 8 kW, le vérin en utilise 4,17 kW.

::::

:::: calcul Pertes
- [3] Chaque perte vaut la chute de pression fois le débit qui la traverse :

  $$P_{\text{pertes}} = \Delta p \times Q$$

- [4] Étrangleur : $(120 - 100) \times 25 / 600 \approx 0{,}83$ kW ; limiteur : $120 \times (40 - 25) / 600 = 3$ kW.
- [2] Total : $0{,}83 + 3 = 3{,}83$ kW, et $8 - 4{,}17 = 3{,}83$ kW : le bilan est fermé.
- [1] 3,83 kW partent en chaleur.

::::

:::: calcul Échauffement du réservoir
- [3] À l'équilibre, le réservoir évacue toute la chaleur :

  $$\Delta\theta = \frac{P_{\text{pertes}}}{h \, S}$$

- [4] $\Delta\theta = 3\,833 / 50 \approx 76{,}7$ °C ; avec la pompe variable, $(4\,583 - 4\,167) / 50 \approx 8{,}3$ °C.
- [1] L'huile s'échaufferait de 77 °C avec la pompe fixe, de 8,3 °C avec la pompe variable.

::::

**Conclusion.** La pompe fixe gaspille 3,83 kW sur 8 kW et chauffe l'huile de 77 °C ; une pompe à cylindrée variable ramène les pertes à 0,42 kW.

:::

```python run
q_pompe, p_pompe = 40, 120         # L/min, bar
q_verin, p_verin = 25, 100
hs = 50                            # en W/K

utile = p_verin * q_verin / 600
etrangleur = (p_pompe - p_verin) * q_verin / 600
limiteur = p_pompe * (q_pompe - q_verin) / 600
pertes = etrangleur + limiteur
print(f"pompe {p_pompe * q_pompe / 600:.2f} kW, utile {utile:.2f} kW, pertes {pertes:.2f} kW")
print(f"échauffement : {1000 * pertes / hs:.1f} °C ; pompe variable : {1000 * (110 * q_verin / 600 - utile) / hs:.1f} °C")
```

![Diagramme pression-débit de la centrale à pompe fixe de 40 L/min réglée à 120 bar : le vérin utilise 25 L/min à 100 bar, 4,17 kW ; l'étrangleur perd 20 bar sur 25 L/min, 0,83 kW ; le limiteur renvoie 15 L/min au réservoir sous 120 bar, 3 kW ; la pompe fournit 8 kW, dont 3,83 kW partent en chaleur](img/hyd-graphe-ex2.svg)

**Sur le graphe.**

- **Le grand rectangle.** La pompe fournit 120 bar × 40 L/min, soit 8 kW.
- **Le rectangle vert.** Seuls 4,17 kW servent au vérin.
- **Les rectangles orange et rouge.** L'étrangleur et le limiteur transforment 3,83 kW en chaleur.
- **Interprétation.** Régler une vitesse en étranglant un débit trop grand coûte cher : on paie en chaleur ce qu'on économise sur la pompe.

## Exercice 3 — La centrale de la presse (exercice pivot : du vérin au moteur)

On reprend la presse de l'exemple travaillé, mais la course de 200 mm doit se faire en 2 s. La charge, 8 kN, et la contre-pression, 5 bar, ne changent pas. Les pertes de charge des conduites croissent comme le carré du débit : 2 bar à 31,4 L/min deviennent 4,5 bar. Le cycle dure 10 s ; hors de la course de travail, on néglige les pertes.

![Centrale hydraulique de la presse : un moteur électrique entraîne la pompe, qui aspire dans le réservoir ; un limiteur de pression protège le circuit ; le distributeur envoie l'huile au vérin de diamètre 100 mm, qui pousse une charge de 8 kN ; le retour passe par le réservoir, qui évacue la chaleur](img/hyd-montage.svg)

1. Calculer le débit, la pression dans le vérin et la puissance utile.
2. Calculer la pression en sortie de pompe et la puissance absorbée par la pompe. Quel moteur normalisé choisir parmi 1,5 kW et 2,2 kW ?
3. Le réservoir échange $h S = 15$ W/K avec l'air de l'atelier, à 20 °C. À quelle température l'huile se stabilise-t-elle ?

**Solution**

1. $v = 0{,}1$ m/s, $Q = 7{,}854 \times 10^{-4}$ m³/s, soit 47,1 L/min ; la pression ne dépend que des efforts, 13,6 bar ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.

2. $p_{\text{pompe}} = 13{,}6 + 4{,}5 = 18{,}1$ bar ; $P_{\text{hyd}} = 18{,}1 \times 47{,}1 / 600 \approx 1{,}42$ kW ; $P_{\text{absorbée}} = 1\,423 / 0{,}85 \approx 1\,674$ W. Le moteur de 1,5 kW est trop juste : on prend 2,2 kW.

3. Pertes pendant la course : $1\,674 - 800 = 874$ W, durant 2 s sur 10 s, soit 175 W en moyenne. $\Delta\theta = 175 / 15 \approx 11{,}7$ °C : l'huile se stabilise vers 31,7 °C.

::: demonstration

**Données.** $F = 8\,000$ N ; $S = 7{,}854 \times 10^{-3}$ m² ; $S_{\text{ann}} = 5{,}391 \times 10^{-3}$ m² ; course 0,2 m en 2 s ; $p_{\text{retour}} = 5$ bar ; $\Delta p = 4{,}5$ bar ; $\eta_{\text{pompe}} = 0{,}85$ ; $h S = 15$ W/K.

:::: calcul Débit, pression et puissance utile
- [3] On écrit la continuité, l'équilibre du piston et la puissance utile :

  $$Q = S \, v \qquad p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} \qquad P_{\text{utile}} = F \, v$$

- [4] $Q = 7{,}854 \times 10^{-3} \times 0{,}1 = 7{,}854 \times 10^{-4}$ m³/s ; $p = (8\,000 + 2\,695) / 7{,}854 \times 10^{-3} \approx 1{,}362 \times 10^6$ Pa ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.
- [1] Il faut 47,1 L/min sous 13,6 bar pour 800 W utiles.

::::

:::: calcul Puissance absorbée par la pompe
- [3] On ajoute la perte de charge, puis on divise par le rendement :

  $$P_{\text{absorbée}} = \frac{(p + \Delta p) \times Q}{\eta_{\text{pompe}}}$$

- [4] $(1{,}362 \times 10^6 + 0{,}45 \times 10^6) \times 7{,}854 \times 10^{-4} \approx 1\,423$ W, puis $1\,423 / 0{,}85 \approx 1\,674$ W.
- [1] La pompe absorbe 1 674 W : on choisit le moteur de 2,2 kW.

::::

:::: calcul Température de l'huile
- [3] On moyenne les pertes sur le cycle, puis on écrit l'équilibre du réservoir :

  $$\overline{P} = \left(P_{\text{absorbée}} - P_{\text{utile}}\right) \frac{t_{\text{course}}}{t_{\text{cycle}}} \qquad \theta = \theta_{\text{air}} + \frac{\overline{P}}{h \, S}$$

- [4] $\overline{P} = 874 \times 2 / 10 \approx 175$ W ; $\theta = 20 + 175 / 15 \approx 31{,}7$ °C.
- [1] L'huile se stabilise vers 31,7 °C.

::::

**Conclusion.** Pour une course en 2 s, la pompe débite 47,1 L/min et absorbe 1 674 W : il faut un moteur de 2,2 kW. Les 175 W de pertes moyennes stabilisent l'huile vers 31,7 °C, sans échangeur.

:::

```python run
from math import pi

charge, course, duree, cycle = 8000, 0.2, 2, 10      # N, m, s, s
s_pleine = pi * 0.1**2 / 4
s_annulaire = pi * (0.1**2 - 0.056**2) / 4
p_retour, perte_ligne, eta_pompe = 5e5, 4.5e5, 0.85  # Pa, Pa, sans unité
hs, air = 15, 20                                     # W/K, °C

vitesse = course / duree
debit = s_pleine * vitesse
pression = (charge + p_retour * s_annulaire) / s_pleine
absorbee = (pression + perte_ligne) * debit / eta_pompe
utile = charge * vitesse
moyenne = (absorbee - utile) * duree / cycle
print(f"Q = {debit * 60000:.1f} L/min, p = {pression / 1e5:.1f} bar, utile {utile:.0f} W, absorbée {absorbee:.0f} W")
print(f"pertes moyennes {moyenne:.0f} W, huile à {air + moyenne / hs:.1f} °C")
```

![Flux de puissance de la presse pour une course de 200 mm en 2 s : le moteur fournit 1 674 W à la pompe ; la pompe perd 251 W ; les conduites, à 4,5 bar de perte, 353 W ; la contre-pression 270 W ; 800 W poussent la charge ; pertes 874 W, rendement 0,478](img/hyd-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** De 1 674 W sur l'arbre de la pompe, 800 W arrivent à la charge.
- **La flèche des conduites.** À 47,1 L/min, les conduites perdent 353 W, plus que la pompe.
- **Interprétation.** Aller 1,5 fois plus vite coûte 1,74 fois plus de puissance : les pertes de charge croissent plus vite que le débit.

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
