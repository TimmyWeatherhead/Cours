---
id: Timmy-TEC-TLE-MPRO-001
titre: Matériaux et procédés innovants
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, matériaux, procédés, traction, dureté, résilience, alliages, composites, céramiques, fabrication additive, UGV, traitements de surface]
ordre: 6
resume: Pour choisir un matériau, on mesure sa rigidité et sa résistance, puis on les compare à sa masse volumique. On regarde aussi comment on peut le fabriquer. Fil rouge : le bâti de la cellule de palettisation, qui doit rester léger, en aluminium 6082-T6.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matériaux avancés et choix multicritère (2de)](../technologie-seconde/08-materiaux-avances-choix-multicritere.md) · [procédés de fabrication (2de)](../technologie-seconde/06-procedes-fabrication-usinage-fdm-assemblage.md) · [matériaux et procédés (1re)](../technologie-premiere/06-materiaux-procedes.md) · [fabrication additive et soustractive (1re)](../technologie-premiere/08-fabrication-additive-soustractive.md) · **Sert à** : [énergie et environnement des systèmes (ch. 7)](07-energie-environnement-systeme.md) · [développement durable et écoconception (ch. 10)](10-developpement-durable-ecoconception.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · propriétés des matériaux et leur choix ; masse volumique, forces et pression

> **Au-delà du programme** · La loi de Hooke, les indices de performance et l'essai de résilience sont approfondis après le bac, en résistance des matériaux.

**À la fin de ce cours, vous saurez :**

- lire une courbe de traction ;
- calculer une contrainte et une déformation (exercices 1 et 2) ;
- trouver un module de Young (exercice 3) ;
- calculer une masse volumique et une masse (exercices 4 et 7) ;
- comparer des matériaux avec un indice (exercices 5 et 7) ;
- choisir un matériau qui résiste aux chocs (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Quatre familles de matériaux, quatre comportements

- Les **métaux** (acier, aluminium, titane) s'allongent en général avant de rompre : ils sont ductiles.
- Les **polymères techniques** (polyamide, polyacétal) sont légers et isolants, mais peu rigides.
- Les **céramiques** (alumine, zircone) sont très dures et supportent la chaleur, mais elles sont fragiles.
- Les **composites** unissent des fibres et une résine. Le CFRP (plastique renforcé de fibres de carbone) est léger et très rigide dans le sens des fibres.

On compare ces matériaux avec des **indices de performance**, et pas seulement avec leur prix.

![Courbe de traction d'un acier S235 : montée presque verticale jusqu'à 235 MPa, palier, montée lente jusqu'à 360 MPa, puis rupture à 26 % de déformation](img/06-courbe-traction.svg)

::: facile
4 familles : métaux, polymères, céramiques, composites.
La traction dit si le matériau s'allonge avant de rompre.
La dureté dit s'il résiste à l'enfoncement d'une bille.
La résilience dit s'il absorbe un choc.
On compare les matériaux avec E/rho et Rm/rho.
:::

## L'essai de traction caractérise le matériau

On tire sur une éprouvette, c'est-à-dire une barre de forme normalisée. On trace la **contrainte** $\sigma = F/S$ selon la **déformation** $\varepsilon = \Delta L/L_0$. On y lit quatre valeurs :

- le **module de Young** $E$ : la pente au début, qui mesure la rigidité ;
- la **limite d'élasticité** $R_e$ : au-delà, la pièce reste déformée ;
- la **résistance à la traction** $R_m$ : la contrainte la plus haute ;
- l'**allongement à la rupture** $A\,\%$.

::: facile
On tire sur une barre jusqu'à la rupture.
Au début, elle reprend sa longueur quand on relâche.
Puis elle reste allongée.
Enfin elle casse.
On note la force et l'allongement tout du long.
:::

## Les procédés innovants mettent en œuvre ces matériaux

- La **fabrication additive** construit la pièce couche par couche. On dépose un fil de plastique fondu, ou on fond une poudre de métal au laser : c'est la SLM (fusion sélective par laser).
- La **découpe laser** est rapide et précise. Le **jet d'eau** coupe des plaques épaisses sans les chauffer.
- L'**UGV** (usinage à grande vitesse) taille des formes complexes avec un outil très rapide.
- Les **traitements de surface** protègent ou durcissent : anodisation de l'aluminium, zingage de l'acier.

::: facile
On peut ajouter de la matière, couche par couche.
On peut aussi en enlever, très vite et très précisément.
Le laser et le jet d'eau découpent.
Un traitement protège la surface.
:::

> **À retenir** : un matériau se choisit avec des essais, puis avec les indices E/ρ et Rm/ρ. Il faut aussi un procédé capable de fabriquer la pièce.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Contrainte normale | $\sigma$ | $\sigma = \dfrac{F}{S}$ | Pa (MPa = 10⁶ Pa) |
| Déformation relative | $\varepsilon$ | $\varepsilon = \dfrac{\Delta L}{L_0}$ | sans unité (%) |
| Loi de Hooke (zone élastique) | — | $\sigma = E \, \varepsilon$ | Pa |
| Module de Young | $E$ | $E = \dfrac{\sigma}{\varepsilon} = \dfrac{F L_0}{S \, \Delta L}$ | Pa (GPa = 10⁹ Pa) |
| Masse volumique | $\rho$ | $\rho = \dfrac{m}{V}$ | kg/m³ |
| Dureté Brinell | $HB$ | $HB = 0{,}102 \times \dfrac{2F}{\pi D \left( D - \sqrt{D^{2} - d^{2}} \right)}$ | sans unité ($F$ en N, $D$ et $d$ en mm) |
| Résilience (choc Charpy) | $KV$ | énergie absorbée à la rupture | J |
| Indice de rigidité spécifique | $I_E$ | $I_E = \dfrac{E}{\rho}$ | m²/s² (ou Pa·m³/kg) |
| Indice de résistance spécifique | $I_R$ | $I_R = \dfrac{R_m}{\rho}$ | m²/s² |

## La loi de Hooke relie contrainte et déformation

Dans la zone élastique, la déformation est proportionnelle à la contrainte :

$$\sigma = E \, \varepsilon \qquad \text{soit} \qquad E = \frac{F \, L_0}{S \, \Delta L}$$

**Ce que cela représente.**

- **Données.** Éprouvette d'acier S235 : $L_0 = 50\,\text{mm} = 0{,}050\,\text{m}$, $S = 20\,\text{mm}^{2} = 2{,}0 \times 10^{-5}\,\text{m}^{2}$ ; sous $F = 4{,}71\,\text{kN} = 4\,710\,\text{N}$, elle s'allonge de $\Delta L = 0{,}056\,\text{mm} = 5{,}6 \times 10^{-5}\,\text{m}$.
- **Résultat.** $\sigma = \dfrac{4\,710}{2{,}0 \times 10^{-5}} = 2{,}355 \times 10^{8}\,\text{Pa}$ ; $\varepsilon = \dfrac{5{,}6 \times 10^{-5}}{0{,}050} = 1{,}12 \times 10^{-3}$ ; $E = \dfrac{\sigma}{\varepsilon} = 2{,}10 \times 10^{11}\,\text{Pa} = 210\,\text{GPa}$.
- **Interprétation.** On retrouve la valeur connue de l'acier. La déformation est minuscule : 0,112 %, soit un vingtième de millimètre sur 50 mm. Il faut un capteur spécial pour la mesurer.

::: demonstration Module de Young par l'essai de traction
**Données.** $F = 4\,710\,\text{N}$, $L_0 = 0{,}050\,\text{m}$, $S = 2{,}0 \times 10^{-5}\,\text{m}^{2}$, $\Delta L = 5{,}6 \times 10^{-5}\,\text{m}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : loi de Hooke $\sigma = E\varepsilon$ avec $\sigma = F/S$ et $\varepsilon = \Delta L/L_0$.
**Étape 1, contrainte.** $\sigma = F/S = 4\,710 / (2{,}0 \times 10^{-5}) = 2{,}355 \times 10^{8}\,\text{Pa}$.
**Étape 2, déformation.** $\varepsilon = \Delta L / L_0 = 5{,}6 \times 10^{-5} / 0{,}050 = 1{,}12 \times 10^{-3}$.
**Étape 3, module.** $E = \sigma/\varepsilon$.
:::: calcul Module de Young
- [4] sigma = F/S = 4 710 / (2,0 x 10^-5) = 2,355 x 10^8 Pa.
- [4] epsilon = DL/L0 = 5,6 x 10^-5 / 0,050 = 1,12 x 10^-3.
- [3] E = sigma / epsilon = 2,355 x 10^8 / 1,12 x 10^-3.
- [2] E = 2,10 x 10^11 Pa.
- [1] E = 210 GPa.
::::

**Conclusion.** $E = \dfrac{F L_0}{S \Delta L} \approx 2{,}10 \times 10^{11}\,\text{Pa} = 210\,\text{GPa}$. Analyse d'unités : $\dfrac{\text{N} \times \text{m}}{\text{m}^{2} \times \text{m}} = \dfrac{\text{N}}{\text{m}^{2}} = \text{Pa}$ ✓.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf)
:::

## Les indices de performance comparent les matériaux

Pour une pièce rigide et légère, on compare la **rigidité spécifique** $I_E = E/\rho$ et la **résistance spécifique** $I_R = R_m/\rho$ :

$$I_E = \frac{E}{\rho} \qquad I_R = \frac{R_m}{\rho}$$

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,\text{GPa}$, $\rho = 7\,850\,\text{kg/m}^{3}$, $R_m = 360\,\text{MPa}$. Aluminium 6082-T6 : $E = 70\,\text{GPa}$, $\rho = 2\,700\,\text{kg/m}^{3}$, $R_m = 330\,\text{MPa}$. Composite CFRP : $E = 140\,\text{GPa}$, $\rho = 1\,600\,\text{kg/m}^{3}$, $R_m = 600\,\text{MPa}$.
- **Résultat.** $I_E$ : acier $26{,}8 \times 10^{6}$, alu $25{,}9 \times 10^{6}$, CFRP $87{,}5 \times 10^{6}$ (m²/s²) ; $I_R$ : acier $45{,}9 \times 10^{3}$, alu $122{,}2 \times 10^{3}$, CFRP $375 \times 10^{3}$.
- **Interprétation.** Le CFRP gagne sur les deux indices, mais il coûte cher et se répare mal. L'acier et l'aluminium ont presque la même rigidité spécifique. L'aluminium résiste mieux à masse égale et s'usine bien.

## La dureté et la résilience complètent l'essai de traction

La **dureté Brinell** mesure la résistance à l'enfoncement d'une bille. Plus l'empreinte est petite, plus le matériau est dur.

La **résilience** se mesure avec l'essai Charpy : un marteau casse d'un coup une éprouvette entaillée. On note l'énergie absorbée, en **joules**. Un acier doux absorbe une centaine de joules ; une fonte courante, moins de 10 J. La résilience n'est pas l'aire sous la courbe de traction, car le choc est brutal et la pièce entaillée.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $\sigma$ | contrainte normale (Pa) | 235 MPa dans l'éprouvette |
| $\varepsilon$ | déformation relative (%) | 0,112 % à la limite élastique |
| $E$ | module de Young (Pa) | 210 GPa (acier), 70 GPa (alu) |
| $\rho$ | masse volumique (kg/m³) | 7 850 (acier), 2 700 (alu) |
| $R_m$, $A\%$ | résistance à la traction, allongement à rupture | 360 MPa, 26 % (acier) |
| $HB$, $KV$ | dureté Brinell, résilience (J) | 120 HB ; 100 J |
| $I_E$, $I_R$ | indices de performance (m²/s²) | CFRP : 87,5 × 10⁶ |

## Le regard du Système international

Les grandeurs des matériaux s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : pascal $1\text{Pa} = 1\text{N/m}^{2}$, newton $1\text{N} = 1\text{kg·m·s}^{-2}$, joule $1\text{J} = 1\text{N·m}$. Le MPa et le GPa se convertissent **avant** le calcul : $1\text{ MPa} = 10^{6}\,\text{Pa}$, $1\text{ GPa} = 10^{9}\,\text{Pa}$ ; les mm et mm² aussi : $1\text{ mm} = 10^{-3}\,\text{m}$, $1\text{ mm}^{2} = 10^{-6}\,\text{m}^{2}$.

**Le module de Young de l'aluminium 6082, en Pa.** $E = 70\,\text{GPa} = 70 \times 10^{9}\,\text{Pa} = 7{,}0 \times 10^{10}\,\text{Pa}$ (conversion avant le calcul). La rigidité spécifique :

$$I_E = \frac{E}{\rho} = \frac{7{,}0 \times 10^{10}\,\text{Pa}}{2\,700\,\text{kg/m}^{3}} = 2{,}59 \times 10^{7}\,\frac{\text{Pa·m}^{3}}{\text{kg}} = 2{,}59 \times 10^{7}\,\text{m}^{2}/\text{s}^{2}$$

(car $1\,\text{Pa} = 1\,\text{kg·m}^{-1}\text{·s}^{-2}$, donc $\text{Pa·m}^{3}/\text{kg} = \text{m}^{2}/\text{s}^{2}$ ✓). Le carton de la cellule (12 kg, volume $0{,}048\,\text{m}^{3}$) a une masse volumique apparente $\rho = 12/0{,}048 = 250\,\text{kg/m}^{3}$, bien inférieure à celle de l'aluminium du bâti.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\sigma = F/S$ | $F$ en N, $S$ en m² | $\text{N/m}^{2} = \text{Pa}$ ✓ |
| $\varepsilon = \Delta L/L_0$ | longueurs en m | m/m = 1 (%) ✓ |
| $\sigma = E\varepsilon$ | $E$ en Pa, $\varepsilon$ sans unité | Pa ✓ |
| $E = F L_0/(S \Delta L)$ | N, m, m², m | $\text{N/m}^{2} = \text{Pa}$ ✓ |
| $\rho = m/V$ | kg, m³ | $\text{kg/m}^{3}$ ✓ |
| $I_E = E/\rho$ | Pa, kg/m³ | $\text{Pa·m}^{3}/\text{kg} = \text{m}^{2}/\text{s}^{2}$ ✓ |
| $I_R = R_m/\rho$ | Pa, kg/m³ | m²/s² ✓ |
| $KV$ | énergie de rupture | J ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (MPa → Pa, mm → m, mm² → m²), puis calculer en unités SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : matériaux,<br/>procédés, choix multicritère"] --> B["1re : essais, FA,<br/>matériaux-procédés"]
    B --> C["Tle : indices E/rho, Rm/rho,<br/>procédés innovants"]
    C --> D["Énergie, ACV,<br/>bilan carbone (ch. 7)"]
    C --> E["Écoconception,<br/>économie circulaire (ch. 10)"]
```

En 2de, le [choix multicritère](../technologie-seconde/08-materiaux-avances-choix-multicritere.md) comparait les matériaux sur des critères pondérés ; en 1re, les [essais et procédés](../technologie-premiere/06-materiaux-procedes.md) caractérisaient traction et usinage. Ce chapitre donne les **indices physiques** (E/ρ, Rm/ρ) et les procédés innovants (additif, laser, UGV).

Le choix d'un matériau se paie en énergie et en empreinte carbone : c'est le [chapitre 7](07-energie-environnement-systeme.md), et sa fin de vie le [chapitre 10](10-developpement-durable-ecoconception.md).

# Exemple travaillé

**Choisir le matériau du bâti de la cellule de palettisation.** Le CdCF (cahier des charges fonctionnel) limite à 80 kg l'ensemble formé par le bâti, le robot et le convoyeur. L'encombrement est de 2,0 m × 1,5 m.

On assimile le bâti à une tôle de 3,0 m² et de 5,0 mm d'épaisseur. On compare acier S235, aluminium 6082-T6 et composite CFRP. Calculer la masse du bâti pour chaque matériau et les indices de performance, puis conclure.

**Étape 1, le volume et la masse du bâti.** $V = 3{,}0 \times 5{,}0 \times 10^{-3} = 0{,}015\,\text{m}^{3}$.

$$m_{acier} = 7\,850 \times 0{,}015 = 117{,}75\,\text{kg} \; ; \; m_{alu} = 2\,700 \times 0{,}015 = 40{,}5\,\text{kg} \; ; \; m_{CFRP} = 1\,600 \times 0{,}015 = 24\,\text{kg}$$

**Étape 2, les indices.** (donnés plus haut) $I_E$ : acier 26,8, alu 25,9, CFRP 87,5 (× 10⁶ m²/s²) ; $I_R$ : acier 45,9, alu 122,2, CFRP 375 (× 10³ m²/s²).

**Étape 3, la contrainte de masse.** Le robot (23,8 kg) et le convoyeur (12 kg) pèsent ensemble 35,8 kg. Totaux : acier 153,6 kg ✗ ; aluminium 76,3 kg ✓ ; CFRP 59,8 kg ✓.

**Étape 4, conclure.** L'**aluminium 6082-T6** est retenu : il respecte les 80 kg, il s'usine et se soude. Le CFRP serait plus léger, mais plus cher et difficile à percer sans l'abîmer.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V = 3.0 * 5.0e-3
for nom, rho, E, Rm in [("acier S235", 7850, 210e9, 360e6),
                        ("alu 6082-T6", 2700, 70e9, 330e6),
                        ("CFRP", 1600, 140e9, 600e6)]:
    m = rho * V
    print(nom, ": masse bati =", fr(m, 1), "kg ; IE =", fr(E / rho / 1e6, 1),
          "x10^6 m2/s2 ; IR =", fr(Rm / rho / 1e3, 1), "x10^3 m2/s2")
print("masse totale cellule en alu : 40,5 + 23,8 + 12 =",
      fr(40.5 + 23.8 + 12, 1), "kg <= 80 kg → conforme")
```

![Barres de masse : avec le robot et le convoyeur, l'acier atteint 153,6 kg et dépasse la limite de 80 kg ; l'aluminium, à 76,3 kg, et le carbone, à 59,8 kg, restent dessous](img/06-choix-materiaux.svg)

**Sur le schéma.**

- **Lecture.** Chaque barre ajoute le bâti et le reste de la cellule, 35,8 kg. Le trait marque la limite de 80 kg.
- **Interprétation.** La barre de l'acier dépasse presque du double. L'aluminium passe, avec 3,7 kg de réserve seulement.

# Pièges classiques

> **Piège classique** : choisir un matériau sur le seul prix au kilo. L'acier est moins cher que l'aluminium, mais son bâti dépasse la masse du CdCF : le coût matière n'est qu'un critère parmi E/ρ, Rm/ρ, masse, usinabilité. **Détection** : faire la matrice de décision pondérée **après** avoir vérifié les contraintes (masse, CdCF).

> **Piège n°2** : oublier les unités dans l'essai de traction. Calculer $E = F L_0/(S \Delta L)$ avec $S$ en mm² et $\Delta L$ en mm ne donne pas des pascals. Avec toutes les longueurs en mm, on trouve 210 000 : ce sont des MPa. **Détection** : convertir en m et m² avant le calcul ; un métal a un module de plusieurs dizaines de GPa.

> **Piège n°3** : croire qu'un composite est meilleur « partout ». Le CFRP est excellent dans le sens des fibres, mais faible en travers des fibres et sous un choc. **Détection** : demander les valeurs dans les deux sens.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrainte dans un fil

**Difficulté : 1/5**

Un fil d'acier de section $S = 2\,\text{mm}^{2}$ supporte $F = 400\,\text{N}$. Calculer $\sigma$ en MPa.

**Solution**

$S = 2\,\text{mm}^{2} = 2 \times 10^{-6}\,\text{m}^{2}$ (conversion avant le calcul).

$$\sigma = \frac{400}{2 \times 10^{-6}} = 2{,}0 \times 10^{8}\,\text{Pa} = 200\,\text{MPa}$$

```python run
print("sigma = 400 / (2e-6) =", 400 / 2e-6, "Pa =", 400 / 2e-6 / 1e6, "MPa")
```

::: demonstration
**Données.** $F = 400\,\text{N}$, $S = 2 \times 10^{-6}\,\text{m}^{2}$.

**On cherche.** $\sigma$.

**Raisonnement.** Démonstration directe : $\sigma = F/S$.

**Conclusion.** $\sigma = 200\,\text{MPa}$. Analyse d'unités : N/m² = Pa ✓.
:::

## Exercice 2 — Déformation relative

**Difficulté : 2/5**

Une éprouvette de $L_0 = 100\,\text{mm}$ s'allonge de $\Delta L = 0{,}5\,\text{mm}$. Calculer $\varepsilon$ en %.

**Solution**

$$\varepsilon = \frac{0{,}5}{100} = 0{,}005 = 0{,}5\,\%$$

```python run
print("epsilon = 0,5 / 100 =", 0.5 / 100 * 100, "%")
```

::: demonstration
**Données.** $L_0 = 0{,}100\,\text{m}$, $\Delta L = 5{,}0 \times 10^{-4}\,\text{m}$.

**On cherche.** $\varepsilon$.

**Raisonnement.** Démonstration directe : $\varepsilon = \Delta L/L_0$.

**Conclusion.** $\varepsilon = 0{,}005 = 0{,}5\,\%$. Analyse d'unités : m/m = 1 ✓.
:::

## Exercice 3 — Module de Young

**Difficulté : 3/5**

Sous $\sigma = 100\,\text{MPa}$, un matériau a $\varepsilon = 0{,}5\,\%$. Calculer $E$ en GPa.

**Solution**

$E = \dfrac{\sigma}{\varepsilon} = \dfrac{100 \times 10^{6}}{0{,}005} = 2{,}0 \times 10^{10}\,\text{Pa} = 20\,\text{GPa}$ (un polymère renforcé de fibres de verre, par exemple).

```python run
print("E = 100e6 / 0,005 =", 100e6 / 0.005 / 1e9, "GPa")
```

::: demonstration
**Données.** $\sigma = 10^{8}\,\text{Pa}$, $\varepsilon = 5 \times 10^{-3}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : loi de Hooke $E = \sigma/\varepsilon$.

**Conclusion.** $E = 20\,\text{GPa}$. Analyse d'unités : Pa ✓.
:::

## Exercice 4 — Masse volumique

**Difficulté : 3/5**

Une pièce d'aluminium de $V = 0{,}002\,\text{m}^{3}$ pèse $m = 5{,}4\,\text{kg}$. Calculer $\rho$. Est-ce de l'aluminium (2 700 kg/m³) ?

**Solution**

$$\rho = \frac{5{,}4}{0{,}002} = 2\,700\,\text{kg/m}^{3}$$

C'est bien de l'aluminium ✓.

```python run
print("rho = 5,4 / 0,002 =", 5.4 / 0.002, "kg/m3 → aluminium (2700 kg/m3)")
```

::: demonstration
**Données.** $m = 5{,}4\,\text{kg}$, $V = 2 \times 10^{-3}\,\text{m}^{3}$.

**On cherche.** $\rho$.

**Raisonnement.** Démonstration directe : $\rho = m/V$.

**Conclusion.** $\rho = 2\,700\,\text{kg/m}^{3}$. Analyse d'unités : kg/m³ ✓.
:::

## Exercice 5 — Indices de performance

**Difficulté : 4/5**

Calculer $I_E = E/\rho$ et $I_R = R_m/\rho$ pour l'aluminium 6082-T6 ($E = 70\,\text{GPa}$, $\rho = 2\,700\,\text{kg/m}^{3}$, $R_m = 330\,\text{MPa}$) et le titane Ti6Al4V ($E = 110\,\text{GPa}$, $\rho = 4\,430\,\text{kg/m}^{3}$, $R_m = 950\,\text{MPa}$). Lequel est le plus performant en résistance spécifique ?

**Solution**

Alu : $I_E = \dfrac{70 \times 10^{9}}{2\,700} = 2{,}59 \times 10^{7}\,\text{m}^{2}/\text{s}^{2}$ ; $I_R = \dfrac{330 \times 10^{6}}{2\,700} = 1{,}222 \times 10^{5}\,\text{m}^{2}/\text{s}^{2}$.

Titane : $I_E = \dfrac{110 \times 10^{9}}{4\,430} = 2{,}48 \times 10^{7}\,\text{m}^{2}/\text{s}^{2}$ ; $I_R = \dfrac{950 \times 10^{6}}{4\,430} = 2{,}144 \times 10^{5}\,\text{m}^{2}/\text{s}^{2}$.

Le **titane** gagne en résistance spécifique (214,4 vs 122,2 × 10³), l'aluminium en rigidité spécifique (25,9 vs 24,8 × 10⁶).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for nom, E, rho, Rm in [("alu", 70e9, 2700, 330e6),
                        ("titane", 110e9, 4430, 950e6)]:
    print(nom, ": IE =", fr(E / rho / 1e6, 2), "x10^6 ; IR =",
          fr(Rm / rho / 1e3, 1), "x10^3 m2/s2")
```

::: demonstration
**Données.** $E$, $\rho$, $R_m$ pour alu et titane (en Pa et kg/m³ après conversion GPa/MPa).

**On cherche.** $I_E$ et $I_R$.

**Raisonnement.** Démonstration directe : $I_E = E/\rho$, $I_R = R_m/\rho$.

**Conclusion.** Titane meilleur en $I_R$ (2,145 × 10⁵ > 1,222 × 10⁵ m²/s²). Analyse d'unités : Pa·m³/kg = m²/s² ✓.
:::

## Exercice 6 — Énergie de résilience

**Difficulté : 4/5**

Un essai Charpy casse une éprouvette d'acier avec $KV = 120\,\text{J}$ et une éprouvette de fonte avec $KV = 8\,\text{J}$. Quel matériau convient à un bâti soumis à des chocs ? Justifier avec les valeurs.

**Solution**

L'acier ($KV = 120\,\text{J}$) absorbe 15 fois plus d'énergie que la fonte ($8\,\text{J}$). La fonte est fragile : pour un bâti qui reçoit des chocs, on choisit l'**acier**.

```python run
print("rapport KV acier/fonte =", 120 / 8, "→ acier résilient, fonte fragile")
```

::: demonstration
**Données.** $KV_{acier} = 120\,\text{J}$, $KV_{fonte} = 8\,\text{J}$.

**On cherche.** Le matériau tenace.

**Raisonnement.** Démonstration directe : comparaison des énergies de rupture.

**Conclusion.** L'acier absorbe 120 J contre 8 J : il convient aux chocs. Analyse d'unités : J ✓.
:::

## Exercice 7 — Choix du matériau du bâti de la cellule (exercice pivot : matériaux et procédés)

**Difficulté : 5/5**

On fixe maintenant l'automate, 4 kg, sur le bâti. Avec le robot (23,8 kg) et le convoyeur (12 kg), le reste pèse donc 39,8 kg. La masse totale doit rester à 80 kg au plus. Le bâti est une tôle de 3,0 m² × 5,0 mm. Trois matériaux sont possibles :

- acier S235 : ρ = 7 850 kg/m³, E = 210 GPa, Rm = 360 MPa ;
- aluminium 6082-T6 : ρ = 2 700 kg/m³, E = 70 GPa, Rm = 330 MPa ;
- CFRP : ρ = 1 600 kg/m³, E = 140 GPa, Rm = 600 MPa.

![Avec l'automate en plus : acier 157,6 kg, aluminium de 5 mm 80,3 kg, aluminium de 4 mm 72,2 kg, carbone 63,8 kg, pour une limite de 80 kg](img/06-pivot-materiaux.svg)

1. Calculer la masse du bâti pour chaque matériau et la masse totale de la cellule. Lesquels respectent les 80 kg ?
2. Calculer $I_E = E/\rho$ et $I_R = R_m/\rho$ pour les trois matériaux. Lequel choisir pour le bâti (rigidité + masse) ?
3. Quel procédé choisir pour percer le bâti avec précision, et pour fabriquer une pince à ventouses de forme complexe ?

**Rappel.** La masse volumique $\rho = m/V$ et les indices $I_E = E/\rho$, $I_R = R_m/\rho$ se calculent en unités SI après conversion (GPa → Pa, mm → m) ([matériaux et procédés innovants](06-materiaux-procedes-avances.md), section « Les formules »). Le choix multicritère pondéré a été vu en [2de](../technologie-seconde/08-materiaux-avances-choix-multicritere.md).

**Solution**

1. **Masses.** $V = 0{,}015\,\text{m}^{3}$ : acier 117,75 kg → total 157,55 kg ✗ ; aluminium 40,5 kg → total 80,3 kg ✗, de peu ; CFRP 24 kg → total 63,8 kg ✓. Avec une tôle d'aluminium de 4 mm, le bâti pèse 32,4 kg et le total 72,2 kg ✓.

2. **Indices.** $I_E$ : acier 26,8, alu 25,9, CFRP 87,5 (× 10⁶ m²/s²) ; $I_R$ : acier 45,9, alu 122,2, CFRP 375 (× 10³ m²/s²). Le CFRP est en tête, mais il est cher et difficile à assembler. On retient l'**aluminium 6082-T6 en 4 mm**. Une tôle plus mince fléchit davantage : il faudra vérifier sa rigidité.

3. **Procédés.** Pour le bâti, l'**usinage à grande vitesse** convient : l'aluminium s'usine vite et les trous sont précis. Pour la pince, la **fabrication additive** convient : elle permet une forme creuse et légère, en une seule pièce.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V = 3.0 * 5.0e-3
reste = 39.8
for nom, rho, E, Rm in [("acier", 7850, 210e9, 360e6),
                        ("alu", 2700, 70e9, 330e6),
                        ("CFRP", 1600, 140e9, 600e6)]:
    m = rho * V
    print(nom, ": bati", fr(m, 1), "kg ; total", fr(m + reste, 1), "kg ; IE",
          fr(E / rho / 1e6, 1), "; IR", fr(Rm / rho / 1e3, 1))
print("alu epaisseur 4 mm : bati", fr(2700 * 3.0 * 4.0e-3, 1), "kg ; total",
      fr(2700 * 3.0 * 4.0e-3 + reste, 1), "kg <= 80 → conforme")
```

::: demonstration
**Données.** $V = 0{,}015\,\text{m}^{3}$ ; ρ, E, Rm des trois matériaux ; reste de la cellule 39,8 kg ; CdCF masse ≤ 80 kg.

**On cherche.** Les masses, les indices, le choix du matériau et des procédés.

**Raisonnement.** Démonstration directe : $m = \rho V$, $I_E = E/\rho$, $I_R = R_m/\rho$, puis choix parmi les matériaux assez légers.
**Étape 1, masses.** acier 157,55 kg (✗), aluminium 80,3 kg (✗), ou 72,2 kg en 4 mm (✓), CFRP 63,8 kg (✓).
**Étape 2, indices.** le CFRP gagne sur les deux ; l'aluminium dépasse l'acier en $I_R$.
**Étape 3, procédés.** usinage à grande vitesse pour le bâti, fabrication additive pour la pince.

**Conclusion.** Bâti en **aluminium 6082-T6 de 4 mm** : 72,2 kg au total, sous les 80 kg. Analyse d'unités : kg, m²/s² ✓.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que donne la pente au début de la courbe de traction ?
2. Que signifie Re ?
3. Quel indice compare la rigidité à masse égale ?
4. Que mesure l'essai Charpy ?
5. Quel est le défaut des céramiques ?

**Solution**

1. Le module de Young E, qui mesure la rigidité. À revoir : [L'essai de traction caractérise le matériau](#l-essai-de-traction-caracterise-le-materiau).
2. La limite d'élasticité : au-delà, la pièce reste déformée. À revoir : [L'essai de traction caractérise le matériau](#l-essai-de-traction-caracterise-le-materiau).
3. $E/\rho$, la rigidité spécifique. À revoir : [Les indices de performance comparent les matériaux](#les-indices-de-performance-comparent-les-materiaux).
4. L'énergie absorbée quand l'éprouvette casse, en joules. À revoir : [La dureté et la résilience complètent l'essai de traction](#la-durete-et-la-resilience-completent-l-essai-de-traction).
5. Elles sont fragiles : elles cassent sans s'allonger. À revoir : [Quatre familles de matériaux, quatre comportements](#quatre-familles-de-materiaux-quatre-comportements).

## L'essentiel

- Quatre familles de matériaux : **métaux**, **polymères techniques**, **céramiques**, **composites** ; essais : traction (Re, Rm, A%, E), dureté (HB), résilience (KV en J).
- La traction suit la loi de Hooke dans la zone élastique :
  - $\boldsymbol{\sigma = \dfrac{F}{S}}$ ; $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$ ; $\boldsymbol{\sigma = E\,\varepsilon}$
- Le choix se fait sur les indices de performance :
  - $\boldsymbol{I_E = \dfrac{E}{\rho}}$ ; $\boldsymbol{I_R = \dfrac{R_m}{\rho}}$ (en m²/s²)
- Procédés innovants : fabrication additive, découpe laser ou jet d'eau, usinage à grande vitesse, traitements de surface.
- Image mentale : la courbe de traction (pente E, sommet Rm) et le tableau comparatif ρ-E-Rm qui choisit le matériau.
- En GMP : une limite de masse peut éliminer l'acier au profit de l'aluminium.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une contrainte | $\sigma = F/S$ | Ex. 1 |
| Calculer une déformation | $\varepsilon = \Delta L/L_0$ | Ex. 2 |
| Trouver E | $E = \sigma/\varepsilon$ | Ex. 3 |
| Masse volumique | $\rho = m/V$ | Ex. 4 |
| Comparer les matériaux | $I_E = E/\rho$, $I_R = R_m/\rho$ | Ex. 5, 7 |
| Tester la ténacité | essai Charpy $KV$ (J) | Ex. 6 |
| Choisir matériau + procédé | masse CdCF + indices + procédé | Ex. 7 |

# Ressources et liens

## Sources du cours

- [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf) : la courbe de traction et ses valeurs.
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : la contrainte, la déformation et la loi de Hooke.
- [ISO, *ISO 6506-1, essai de dureté Brinell*, aperçu (en anglais)](https://standards.iteh.ai/catalog/standards/iso/ef4c316e-e079-4bd1-8e9b-cf5ff488582b/iso-6506-1-2005) : la dureté Brinell et son facteur 0,102.
- [*Mechanical Properties of Extruded Profiles*, valeurs de la norme EN 755-2 (en anglais)](https://color-metal.ro/en/mechanical-properties-extruded-profiles) : les valeurs de l'alliage 6082-T6.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : le choix des matériaux en STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Matériaux avancés, choix multicritère (2de)](../technologie-seconde/08-materiaux-avances-choix-multicritere.md) · [Matériaux et procédés (1re)](../technologie-premiere/06-materiaux-procedes.md) · [Fabrication additive et soustractive (1re)](../technologie-premiere/08-fabrication-additive-soustractive.md)
- [Cours — essai de traction, E, Re, Rm, dureté, matériaux (recherche YouTube)](https://www.youtube.com/results?search_query=essai+traction+module+Young+Re+Rm+duret%C3%A9+mat%C3%A9riaux+cours+STI2D)
