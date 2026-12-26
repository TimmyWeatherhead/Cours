---
id: Timmy-TEC-1RE-MPRO-001
titre: Matériaux et procédés de mise en forme
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, matériaux, alliages, polymères, céramiques, composites, essai de traction, dureté Brinell, résilience, fatigue, fonderie, injection, emboutissage, frittage]
ordre: 6
resume: On classe les matériaux en familles (métaux ferreux et non ferreux, polymères, céramiques, composites, verres) et on les caractérise par l'essai de traction (Rm, Re, A%, module E, striction), la dureté (Brinell, Vickers, Rockwell) et la résilience (Charpy). Chaque famille se met en forme par des procédés propres : fonderie, déformation plastique (forge, laminage, extrusion, emboutissage), frittage, injection, thermoformage. Fil rouge : l'aluminium 6082-T6 du châssis de la cellule (Rm = 330 MPa, Re = 250 MPa, E = 70 GPa, A% = 12 %).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matériaux avancés et choix multicritère (2de)](../technologie-seconde/08-materiaux-avances-choix-multicritere.md) · [procédés de fabrication (2de)](../technologie-seconde/06-procedes-fabrication-usinage-fdm-assemblage.md) · [matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md) · **Sert à** : [fabrication additive et soustractive avancées](08-fabrication-additive-soustractive.md) · [sécurité et durabilité](10-securite-systemes-durabilite.md)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · matériaux : familles, propriétés mécaniques et essais ; procédés de réalisation et choix d'un matériau

> **Au-delà du programme** · Les duretés Brinell et Vickers, l'essai Charpy et la fatigue sont détaillés en BUT (bachelor universitaire de technologie).

**À la fin de ce cours, vous saurez :**

- reconnaître les familles de matériaux et leurs procédés (exercice 6) ;
- lire une courbe de traction et en tirer $E$, $R_e$, $R_m$ et $A$ (exercices 1, 2 et 5) ;
- calculer une dureté Brinell (exercice 3) ;
- estimer une limite d'endurance (exercice 4) ;
- choisir une poutre selon sa flèche et sa masse (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Cinq familles de matériaux

On distingue cinq familles, auxquelles s'ajoutent les **verres** :

- les **métaux ferreux** : acier S235, fonte ;
- les **métaux non ferreux** : aluminium 6082-T6, cuivre, laiton, titane ;
- les **polymères** : ceux qui fondent, comme le polyéthylène ou le polyamide, et ceux qui durcissent une fois pour toutes, comme l'époxy ;
- les **céramiques** : alumine, zircone. Elles sont dures, isolantes et résistent à la chaleur ;
- les **composites** : fibres de carbone (CFRP, plastique renforcé de fibres de carbone) ou de verre dans une résine.

Chaque matériau a sa masse volumique $\rho$, son module d'Young $E$ et sa limite d'élasticité $R_e$. On donne aussi sa résistance $R_m$ et son allongement à la rupture $A\,\%$.

::: facile
L'acier est rigide et lourd.
L'aluminium est léger et moins rigide.
Le plastique se moule facilement.
La céramique résiste à la chaleur.
Le composite est léger et rigide dans le sens des fibres.
:::

## L'essai de traction caractérise le matériau

Une **éprouvette** normalisée (section $S_0$, longueur utile $L_0$) est étirée jusqu'à rupture. On trace la courbe **contrainte – déformation** $\sigma(\varepsilon)$ : d'abord une droite (domaine élastique, pente = $E$), puis une courbe (domaine plastique) jusqu'au maximum ($R_m$), puis la rupture. On en déduit $R_e$ (limite à 0,2 % de déformation plastique), $A\,\%$, la striction $Z$, et le module $E$.

![Trois étapes : l'éprouvette au départ, longue de 50 mm ; l'éprouvette que l'on tire avec une force F ; l'éprouvette rompue, allongée de 6 mm et plus mince à l'endroit de la rupture](img/06-courbe-traction.svg)

::: facile
On étire une éprouvette jusqu'à la rupture.
La droite du début donne le module E.
Le début de la courbe donne la limite élastique Re.
Le sommet donne la résistance Rm.
La fin donne l'allongement A %.
:::

## Les procédés de mise en forme dépendent de la famille

Un métal se **fond** (fonderie : moulage sable, coquille, sous pression) ou se **déforme à chaud ou à froid** (forge, laminage, extrusion, filage, emboutissage, poinçonnage). Un polymère thermoplastique s'**injecte** fondu dans un moule, se **thermoforme**, se **souffle**.

Une céramique se **fritte** (poudre compactée puis chauffée sous la fusion). Un composite se **stratifie** (plis de fibres imprégnées, polymérisés en autoclave) ou s'enroule (filament winding).

::: facile
Chaque famille a ses procédés.
Le métal se fond ou se déforme.
Le plastique chaud remplit un moule.
La céramique part d'une poudre que l'on cuit.
Le composite se fabrique couche par couche.
:::

> **À retenir** : un matériau se choisit sur ses propriétés (traction, dureté, résilience) et se met en forme par le procédé adapté à sa famille. La courbe de traction est la carte d'identité mécanique du matériau.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Contrainte normale | $\sigma$ | $\sigma = \dfrac{F}{S_0}$ | Pa (MPa usuel) |
| Déformation relative | $\varepsilon$ | $\varepsilon = \dfrac{\Delta L}{L_0}$ | sans unité |
| Module d'Young (Hooke) | $E$ | $E = \dfrac{\sigma}{\varepsilon}$ (domaine élastique) | Pa (GPa usuel) |
| Limite d'élasticité à 0,2 % | $R_e$ | $R_e = \sigma$ à $\varepsilon_p = 0{,}002$ | Pa |
| Résistance à la traction | $R_m$ | $R_m = \dfrac{F_{max}}{S_0}$ | Pa |
| Allongement à la rupture | $A$ | $A = \dfrac{\Delta L_{rupture}}{L_0} \times 100$ | % |
| Striction | $Z$ | $Z = \dfrac{S_0 - S_u}{S_0} \times 100$ | % |
| Dureté Brinell | $HB$ | $HB = 0{,}102 \times \dfrac{2 F}{\pi D \left( D - \sqrt{D^2 - d^2} \right)}$ ($F$ en N, $D$ et $d$ en mm) | sans unité |
| Dureté Vickers | $HV$ | $HV = 0{,}102 \times \dfrac{2 F \sin(68°)}{d^2}$ | sans unité |
| Résilience (Charpy) | $KV$ | $KV$ = énergie absorbée à la rupture | J |
| Limite d'endurance (acier) | $\sigma_D$ | $\sigma_D \approx 0{,}5 \, R_m$ | Pa |

## La courbe de traction : contrainte et déformation

$$\sigma = \frac{F}{S_0} \qquad \varepsilon = \frac{\Delta L}{L_0} \qquad E = \frac{\sigma}{\varepsilon} \text{ (zone élastique)}$$

**Ce que cela représente.**

- **Données.** Éprouvette d'aluminium 6082-T6 : $S_0 = 20\,\text{mm}^2$, $L_0 = 50\,\text{mm}$. Cet alliage est plus résistant que le 6060-T6 du chapitre de seconde. Leur module $E$ est le même. À $F = 4000\,\text{N}$, on mesure $\Delta L = 0{,}143\,\text{mm}$.
- **Résultat.** $\sigma = 4000 / (20 \times 10^{-6}) = 200\,\text{MPa}$ ; $\varepsilon = 0{,}143/50 = 0{,}00286$ ; $E = 200/0{,}00286 = 70\,\text{GPa}$ ✓ (valeur de l'aluminium).
- **Interprétation.** Tant que $\varepsilon < \varepsilon_e \approx R_e/E$, la déformation est réversible (Hooke). Au-delà, elle devient permanente (plastique).

::: demonstration Module d'Young par régression
**Données.** Points $(F_i ; \Delta L_i)$ en domaine élastique, $S_0$, $L_0$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : $\sigma = F/S_0$ et $\varepsilon = \Delta L/L_0$ ; dans le domaine élastique, $\sigma = E \varepsilon$, donc $E$ est la pente de la droite $\sigma(\varepsilon)$, obtenue par moindres carrés.
**Étape 1, conversion.** $\sigma_i = F_i/S_0$ (Pa), $\varepsilon_i = \Delta L_i/L_0$.
**Étape 2, pente.** On entre les points $(\varepsilon_i ; \sigma_i)$ dans la calculatrice, en mode régression linéaire. Elle donne la pente, donc $E$.

**Conclusion.** $E$ en Pa = pente de la droite des moindres carrés. Analyse d'unités : Pa / sans unité = Pa ✓.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf)
:::

## Dureté, résilience, fatigue

La **dureté Brinell** mesure le diamètre $d$ de l'empreinte laissée par une bille de diamètre $D$ sous la charge $F$. L'échelle date d'avant le newton : le facteur 0,102 convertit la force dans l'ancienne unité.

$$HB = 0{,}102 \times \frac{2F}{\pi D \left( D - \sqrt{D^2 - d^2} \right)}$$

La **résilience** $KV$ (J) est l'énergie absorbée par la rupture d'une éprouvette entaillée (essai Charpy) : elle mesure la **tenacité** aux chocs. La **limite d'endurance** $\sigma_D \approx 0{,}5 R_m$ (acier) est la contrainte alternée que l'acier supporte presque sans fin. C'est un ordre de grandeur, mesuré sur des éprouvettes polies.

**Ce que cela représente.**

- **Données.** Bille $D = 10\,\text{mm}$, charge $F = 29\,430\,\text{N}$, empreinte $d = 3{,}5\,\text{mm}$. Acier S235 : $R_m = 360\,\text{MPa}$.
- **Résultat.** $HB = 0{,}102 \times \dfrac{2 \times 29\,430}{\pi \times 10 \times (10 - \sqrt{100 - 12{,}25})} = 302\,\text{HB}$ : c'est un acier dur. Pour un acier doux, vers 120 HB, l'empreinte serait plus large : $d \approx 5{,}4\,\text{mm}$. $\sigma_D = 0{,}5 \times 360 = 180\,\text{MPa}$.
- **Interprétation.** Dureté et résilience sont deux qualités différentes : un verre est dur mais peu résilient (il casse sans se déformer) ; un acier doux est moins dur mais résilient.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $\sigma$, $\varepsilon$ | contrainte, déformation | 200 MPa ; 0,00286 |
| $E$ | module d'Young | 70 GPa (alu), 210 GPa (acier) |
| $R_e$, $R_m$ | limite élastique, résistance | 250 MPa, 330 MPa (6082-T6) |
| $A\,\%$, $Z\,\%$ | allongement, striction | 12 %, 45 % |
| $HB$, $HV$ | duretés Brinell, Vickers | 95 HB (alu 6082) |
| $KV$ | résilience | 27 J (acier doux, 20 °C) |
| $\sigma_D$ | limite d'endurance | ≈ 0,5 Rm (acier) |

## Le regard du Système international

Les formules des essais de matériaux s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : $1\text{Pa} = 1\text{N/m}^2$ (préfixes usuels : $1\text{ MPa} = 10^6\text{ Pa}$, $1\text{ GPa} = 10^9\text{ Pa}$) et $1\text{J} = 1\text{N·m}$. Les mm² de section se convertissent en m² avant $\sigma = F/S_0$.

**La contrainte de traction, section convertie en m² avant le calcul.** Éprouvette d'aluminium 6082-T6 : $S_0 = 20\text{ mm}^2 = 20 \times 10^{-6}\,\text{m}^2$ (conversion mm² → m² avant) :

$$\sigma = \frac{F}{S_0} = \frac{4000\,\text{N}}{20 \times 10^{-6}\,\text{m}^2} = 2 \times 10^{8}\,\text{Pa} = 200\,\text{MPa} \;✓$$

Vérification : $200\,\text{MPa} \times 20\,\text{mm}^2 = 200 \times 10^6\,\text{Pa} \times 20 \times 10^{-6}\,\text{m}^2 = 4000\,\text{N} = F$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\sigma = \dfrac{F}{S_0}$ | $F$ en N, $S_0$ en m² (convertir les mm²) | $\frac{\text{N}}{\text{m}^2} = \text{Pa}$ ✓ |
| $\varepsilon = \dfrac{\Delta L}{L_0}$ | mm/mm ou m/m | sans unité ✓ |
| $E = \dfrac{\sigma}{\varepsilon}$ | Pa | Pa (MPa, GPa usuels) ✓ |
| $R_e$, $R_m = \dfrac{F_{max}}{S_0}$ | N, m² | Pa ✓ |
| $A = \dfrac{\Delta L_{rupture}}{L_0} \times 100$, $Z = \dfrac{S_0 - S_u}{S_0} \times 100$ | m/m | % ✓ |
| $HB = 0{,}102 \times \dfrac{2F}{\pi D\left(D - \sqrt{D^2 - d^2}\right)}$ | $F$ en N, $D$ et $d$ en mm | nombre sans unité, par convention ✓ |
| $HV = 0{,}102 \times \dfrac{2F\sin(68°)}{d^2}$ | $F$ en N, $d$ en mm | nombre sans unité, par convention ✓ |
| $KV$ | énergie absorbée | J ✓ |
| $\sigma_D \approx 0{,}5\,R_m$ | Pa | Pa ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mm, mm², °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : matériaux, flèche,<br/>choix multicritère (ch. 8)"] --> B["1re : essais (traction,<br/>dureté, résilience), procédés"]
    B --> C["Fabrication avancée<br/>(ch. 8) : impression, usinage 5 axes"]
    B --> D["Durabilité (ch. 10) :<br/>fatigue, recyclage"]
```

Le chapitre 8 de 2de comparait les matériaux (ρ, E, Re) et la flèche des poutres. Ce chapitre donne les **essais** qui fournissent ces valeurs et les **procédés de mise en forme** de chaque famille, repris par la [fabrication avancée](08-fabrication-additive-soustractive.md).

# Exemple travaillé

**Lire la courbe de traction de l'aluminium 6082-T6 du châssis de la cellule.** Éprouvette : épaisseur 2 mm, largeur 10 mm ($S_0 = 20\,\text{mm}^2$), $L_0 = 50\,\text{mm}$.

Résultats d'essai : limite élastique à 0,2 % : $F_e = 5000\,\text{N}$ ; force maximale : $F_m = 6600\,\text{N}$ ; allongement à la rupture : $\Delta L_u = 6\,\text{mm}$ ; striction : $S_u = 11\,\text{mm}^2$. En domaine élastique, à $F = 4000\,\text{N}$, $\Delta L = 0{,}143\,\text{mm}$. Calculer $R_e$, $R_m$, $E$, $A\,\%$, $Z\,\%$.

**Étape 1, les contraintes.**

$$R_e = \frac{5000}{20 \times 10^{-6}} = 250 \times 10^6\,\text{Pa} = 250\,\text{MPa} \qquad R_m = \frac{6600}{20 \times 10^{-6}} = 330\,\text{MPa}$$

**Étape 2, le module E.** $\sigma = 4000/(20 \times 10^{-6}) = 200\,\text{MPa}$ ; $\varepsilon = 0{,}143/50 = 0{,}00286$ ;

$$E = \frac{200 \times 10^6}{0{,}00286} = 69{,}9 \times 10^9\,\text{Pa} \approx 70\,\text{GPa} \;✓$$

**Étape 3, allongement et striction.**

$$A = \frac{6}{50} \times 100 = 12\,\% \qquad Z = \frac{20 - 11}{20} \times 100 = 45\,\%$$

**Étape 4, interpréter.** L'aluminium 6082-T6 du châssis : $E = 70\,\text{GPa}$, $R_e = 250\,\text{MPa}$, $R_m = 330\,\text{MPa}$, ductile ($A = 12\,\%$). Contrôle par la masse volumique : $\rho = 2700\,\text{kg/m}^3$, un châssis de 0,012 m³ pèse 32,4 kg ([chapitre 5 de 2de](../technologie-seconde/05-cao-maquettage-numerique.md)).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
S0, L0 = 20e-6, 50e-3
Re = 5000 / S0 / 1e6
Rm = 6600 / S0 / 1e6
sig = 4000 / S0
eps = 0.143e-3 / L0
E = sig / eps / 1e9
A = 6 / 50 * 100
Z = (20 - 11) / 20 * 100
print("Re =", fr(Re, 0), "MPa ; Rm =", fr(Rm, 0), "MPa ; E =", fr(E, 1),
      "GPa (sigma =", fr(sig / 1e6, 0), "MPa, eps =", fr(eps, 5), ")")
print("A =", fr(A, 1), "% ; Z =", fr(Z, 1), "% ; masse châssis 0,012 m3 :",
      fr(2700 * 0.012, 1), "kg")
```

![À gauche, la courbe monte jusqu'à 330 MPa puis baisse jusqu'à la rupture à 12 %. À droite, le début agrandi : une droite de pente 70 GPa, puis une droite pointillée décalée de 0,2 % qui coupe la courbe à 250 MPa](img/06-graphe-traction.svg)

**Sur le graphe.**

- **Droite élastique.** De (0 ; 0) à (0,00286 ; 200 MPa), la pente vaut $E = 200/0{,}00286 = 70\,\text{GPa}$. La même droite, décalée de 0,2 %, coupe la courbe à $R_e = 250\,\text{MPa}$.
- **Domaine plastique.** La courbe monte jusqu'à $R_m = 330\,\text{MPa}$ puis redescend jusqu'à la rupture à $\varepsilon_u = 0{,}12$ (car $A = 12\,\%$).
- **Interprétation.** Le point (0,00286 ; 200 MPa) de l'exemple se lit sur la droite élastique ; $R_e$ et $R_m$ sont les deux repères du dimensionnement.

# Pièges classiques

> **Piège classique** : confondre $R_e$ et $R_m$. $R_e$ (250 MPa) est la contrainte au-delà de laquelle la déformation devient **permanente** (on dimensionne avec) ; $R_m$ (330 MPa) est le **maximum** avant rupture (on ne l'atteint pas en service). **Détection** : $R_e < R_m$ toujours ; $R_e$ se lit à 0,2 % de déformation plastique.

> **Piège n°2** : calculer E en dehors du domaine élastique. Avec le point de rupture ($\varepsilon = 0{,}12$, $\sigma = 290\,\text{MPa}$), on trouverait 2,4 GPa. Avec un point plastique ($\varepsilon = 0{,}05$, $\sigma = 300\,\text{MPa}$), on trouverait 6 GPa au lieu de 70 GPa. **Détection** : ne prendre que les points de la droite initiale (ε < 0,003 ici).

> **Piège n°3** : confondre dureté et résilience. Un verre trempé a ~600 HV mais $KV \approx 1\,\text{J}$ (cassant) ; un acier doux a ~120 HB mais $KV = 27\,\text{J}$ (tenace). La dureté mesure la résistance à la pénétration, la résilience l'énergie absorbée à la rupture. **Détection** : deux essais différents (Brinell/Vickers d'un côté, Charpy de l'autre).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrainte dans un tirant

**Difficulté : 1/5**

Un tirant de section $S_0 = 50\,\text{mm}^2$ supporte $F = 8000\,\text{N}$. Calculer $\sigma$ en MPa.

**Solution**

$$\sigma = \frac{8000}{50 \times 10^{-6}} = 160 \times 10^6\,\text{Pa} = 160\,\text{MPa}$$

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("sigma = 8000 / 50e-6 =", fr(8000 / 50e-6 / 1e6, 0), "MPa")
```

::: demonstration
**Données.** $F = 8000\,\text{N}$, $S_0 = 50\,\text{mm}^2$.

**On cherche.** $\sigma$.

**Raisonnement.** Démonstration directe : $\sigma = F/S_0$.

**Conclusion.** $\sigma = 160\,\text{MPa}$. Analyse d'unités : N/m² = Pa ✓.
:::

## Exercice 2 — Déformation et module

**Difficulté : 2/5**

Une éprouvette d'acier ($E = 210\,\text{GPa}$) de $L_0 = 100\,\text{mm}$ subit $\sigma = 105\,\text{MPa}$ en élasticité. Calculer $\varepsilon$ et $\Delta L$.

**Solution**

$$\varepsilon = \frac{\sigma}{E} = \frac{105 \times 10^6}{210 \times 10^9} = 0{,}0005 \qquad \Delta L = 0{,}0005 \times 100 = 0{,}05\,\text{mm}$$

```python run
def fr(x, nd=5):
    return format(x, "." + str(nd) + "f").replace(".", ",")
eps = 105e6 / 210e9
print("eps = 105e6 / 210e9 =", fr(eps, 5), "; dL =", fr(eps * 100, 3), "mm")
```

::: demonstration
**Données.** $E = 210\,\text{GPa}$, $\sigma = 105\,\text{MPa}$, $L_0 = 100\,\text{mm}$.

**On cherche.** $\varepsilon$, $\Delta L$.

**Raisonnement.** Démonstration directe : Hooke $\varepsilon = \sigma/E$ ; $\Delta L = \varepsilon L_0$.

**Conclusion.** $\varepsilon = 0{,}0005$ ; $\Delta L = 0{,}05\,\text{mm}$. Analyse d'unités : Pa/Pa = 1 ✓ ; m ✓.
:::

## Exercice 3 — Dureté Brinell

**Difficulté : 3/5**

Bille $D = 10\,\text{mm}$, charge $F = 29\,430\,\text{N}$, empreinte $d = 5{,}4\,\text{mm}$. Calculer $HB$. (Acier doux S235.)

**Solution**

$$HB = 0{,}102 \times \frac{2 \times 29\,430}{\pi \times 10 \times \left(10 - \sqrt{100 - 5{,}4^2}\right)} = \frac{6003{,}7}{31{,}416 \times 1{,}5833} \approx 121$$

```python run
import math
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
HB = 0.102 * 2 * 29430 / (math.pi * 10 * (10 - math.sqrt(100 - 5.4 ** 2)))
print("HB =", fr(HB, 0))
```

::: demonstration
**Données.** $D = 10\,\text{mm}$, $F = 29\,430\,\text{N}$, $d = 5{,}4\,\text{mm}$.

**On cherche.** $HB$.

**Raisonnement.** Démonstration directe : formule de Brinell, avec $F$ en newtons, $D$ et $d$ en millimètres.

**Conclusion.** $HB \approx 121$. Analyse d'unités : une dureté est un nombre sans unité ✓.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf)
:::

## Exercice 4 — Limite d'endurance

**Difficulté : 3/5**

Acier S235 : $R_m = 360\,\text{MPa}$. Estimer sa limite d'endurance $\sigma_D$. Une pièce subit en service une contrainte alternée de 150 MPa : tient-elle indéfiniment ?

**Solution**

$$\sigma_D \approx 0{,}5 \times 360 = 180\,\text{MPa}$$

$150\,\text{MPa} < 180\,\text{MPa}$ : une éprouvette polie tiendrait **presque sans fin**. Sur une vraie pièce, un trou, un angle vif ou une surface rugueuse abaisse cette limite : la marge est ici trop faible pour conclure sans calcul.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
sd = 0.5 * 360
print("sigma_D = 0,5 x 360 =", fr(sd, 0), "MPa ; 150 MPa <", fr(sd, 0),
      "MPa → tenue infinie (theorie)")
```

::: demonstration
**Données.** $R_m = 360\,\text{MPa}$.

**On cherche.** $\sigma_D$.

**Raisonnement.** Démonstration directe : relation empirique acier $\sigma_D \approx 0{,}5 R_m$.

**Conclusion.** $\sigma_D = 180\,\text{MPa}$ ; 150 MPa est en dessous. Analyse d'unités : MPa ✓.
:::

## Exercice 5 — Allongement et striction

**Difficulté : 4/5**

Éprouvette $L_0 = 80\,\text{mm}$, $S_0 = 30\,\text{mm}^2$. Rupture à $\Delta L_u = 9{,}6\,\text{mm}$ ; section rompue $S_u = 15\,\text{mm}^2$. Calculer $A\,\%$ et $Z\,\%$. Le matériau est-il ductile ?

**Solution**

$$A = \frac{9{,}6}{80} \times 100 = 12\,\% \qquad Z = \frac{30 - 15}{30} \times 100 = 50\,\%$$

$A = 12\,\% > 5\,\%$ et $Z = 50\,\% > 10\,\%$ : matériau **ductile** (striction marquée).

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("A = 9,6/80 x 100 =", fr(9.6 / 80 * 100, 1),
      "% ; Z = (30-15)/30 x 100 =", fr((30 - 15) / 30 * 100, 1), "% → ductile")
```

::: demonstration
**Données.** $L_0 = 80\,\text{mm}$, $S_0 = 30\,\text{mm}^2$, $\Delta L_u = 9{,}6\,\text{mm}$, $S_u = 15\,\text{mm}^2$.

**On cherche.** $A$, $Z$.

**Raisonnement.** Démonstration directe : $A = \Delta L_u/L_0 \times 100$ ; $Z = (S_0 - S_u)/S_0 \times 100$.

**Conclusion.** $A = 12\,\%$ ; $Z = 50\,\%$ ; ductile. Analyse d'unités : sans unité ✓.
:::

## Exercice 6 — Choix d'un procédé par famille

**Difficulté : 4/5**

Associer chaque pièce à son procédé, et justifier :

- (a) carter de pompe en fonte ;
- (b) profilé de fenêtre en aluminium ;
- (c) bouteille en plastique PET (polyéthylène téréphtalate) ;
- (d) isolant de bougie d'allumage en céramique ;
- (e) pale d'éolienne en composite.

**Solution**

- (a) **Fonderie** : la fonte liquide remplit un moule en sable.
- (b) **Extrusion** : l'aluminium chaud est poussé à travers une filière.
- (c) **Soufflage** : on injecte une ébauche, puis on la gonfle dans un moule.
- (d) **Frittage** : la poudre d'alumine est pressée puis cuite.
- (e) **Stratification** : on empile des couches de fibres et de résine.

```python run
procedes = {"carter fonte": "fonderie (sable)", "profilé alu": "extrusion",
            "bouteille PET": "soufflage", "bougie céramique": "frittage",
            "pale éolienne": "stratification CFRP"}
for piece, proc in procedes.items():
    print(piece, "->", proc)
```

::: demonstration
**Données.** Cinq pièces et leurs matériaux.

**On cherche.** Le procédé de mise en forme.

**Raisonnement.** Raisonnement par disjonction de cas : chaque famille de matériau a son procédé usuel (métal coulé ou déformé, polymère injecté/soufflé, céramique frittée, composite stratifié).

**Conclusion.** Fonderie, extrusion, soufflage, frittage, stratification. Aucun calcul, donc aucune unité.
:::

## Exercice 7 — Choix matériau-procédé pour le châssis de la cellule (exercice pivot : conception mécanique)

**Difficulté : 5/5**

Une poutre du châssis de la cellule repose sur deux appuis. Elle a une longueur $L = 2{,}0\,\text{m}$ et une section rectangulaire $b = 60\,\text{mm}$, $h = 40\,\text{mm}$. Elle reçoit en son milieu une force $F = 1200\,\text{N}$ : le robot de 25 kg, sa charge et les efforts quand il freine.

On hésite entre trois matériaux (acier S235, aluminium 6082-T6, CFRP) et leurs procédés (laminage, extrusion, stratification). La flèche maximale admissible vaut $L/500 = 4\,\text{mm}$. Données : acier $E = 210\,\text{GPa}$, $\rho = 7850\,\text{kg/m}^3$ ; alu $E = 70\,\text{GPa}$, $\rho = 2700\,\text{kg/m}^3$ ; CFRP $E = 140\,\text{GPa}$ (sens fibres), $\rho = 1600\,\text{kg/m}^3$. Volume de la poutre : $V = L \times b \times h = 0{,}0048\,\text{m}^3$.

![Barres des flèches : acier 2,98 mm, carbone 4,46 mm, aluminium 8,93 mm en 40 mm de haut, et aluminium 2,65 mm en 60 mm de haut ; la limite est à 4 mm](img/06-pivot-chassis.svg)

1. Calculer le moment d'inertie $I = b h^3/12$ et la flèche $\delta = F L^3/(48 E I)$ pour les trois matériaux. Lesquels passent sous 4 mm ?
2. Calculer la masse de la poutre ($m = \rho V$) pour chaque matériau.
3. Choisir le couple matériau-procédé en justifiant (flèche, masse, coût, procédé réaliste pour 2 m de long).

**Rappel.** La flèche d'une poutre chargée au milieu vaut $\delta = F L^3/(48 E I)$ avec $I = b h^3/12$ ([matériaux avancés et choix multicritère, 2de](../technologie-seconde/08-materiaux-avances-choix-multicritere.md)).

**Solution**

1. **Moment d'inertie.**

   $$I = \frac{b h^3}{12} = \frac{0{,}060 \times 0{,}040^3}{12} = 3{,}2 \times 10^{-7}\,\text{m}^4$$

   Flèches $\delta = \dfrac{F L^3}{48 \, E \, I} = \dfrac{1200 \times 8}{48 \times E \times 3{,}2 \times 10^{-7}} = \dfrac{6{,}25 \times 10^8}{E}$ ($E$ en Pa, $\delta$ en m) :

   - acier : $\delta = 6{,}25 \times 10^8 / (210 \times 10^9) = 2{,}98 \times 10^{-3}\,\text{m} = 2{,}98\,\text{mm}$ ✓ (sous 4 mm).
   - alu : $\delta = 6{,}25 \times 10^8 / (70 \times 10^9) = 8{,}93\,\text{mm}$ ✗ (dépasse 4 mm).
   - CFRP : $\delta = 6{,}25 \times 10^8 / (140 \times 10^9) = 4{,}46\,\text{mm}$ ✗ (légèrement au-dessus).

   Seul l'**acier** passe avec cette section. Pour alléger, on augmente $h$ (l'inertie varie en $h^3$) : avec $h = 60\,\text{mm}$, $I = 1{,}08 \times 10^{-6}\,\text{m}^4$, l'alu donne $\delta = 9600/(48 \times 70 \times 10^9 \times 1{,}08 \times 10^{-6}) = 2{,}65\,\text{mm}$ ✓.

2. **Masses.** $V = 0{,}0048\,\text{m}^3$ : acier $7850 \times 0{,}0048 = 37{,}7\,\text{kg}$ ; alu $2700 \times 0{,}0048 = 13{,}0\,\text{kg}$ ; CFRP $1600 \times 0{,}0048 = 7{,}7\,\text{kg}$. (Avec $h = 60\,\text{mm}$, $V = 0{,}0072\,\text{m}^3$, alu = 19,4 kg.)

3. **Choix.** **Aluminium 6082-T6 en extrusion** avec profilé renforcé ($h = 60\,\text{mm}$) : flèche 2,65 mm < 4 mm, masse 19,4 kg, procédé réaliste en 2 m de long (filière d'extrusion), coût modéré. Un vrai profilé est creux : à masse égale, il est encore plus rigide. Le carbone, un peu plus haut, passerait aussi, mais il coûte cher et se répare mal.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
L, b, h, F = 2.0, 0.060, 0.040, 1200
I = b * h ** 3 / 12
for nom, E, rho in (("acier", 210e9, 7850), ("alu", 70e9, 2700),
                    ("CFRP", 140e9, 1600)):
    d = F * L ** 3 / (48 * E * I)
    print(nom, ": delta =", fr(d * 1000, 2), "mm ; masse =",
          fr(rho * L * b * h, 1), "kg")
h2 = 0.060
I2 = b * h2 ** 3 / 12
d_alu = F * L ** 3 / (48 * 70e9 * I2)
print("alu h = 60 mm : I =", fr(I2, 10), "m4 ; delta =", fr(d_alu * 1000, 2),
      "mm ; masse =", fr(2700 * L * b * h2, 1), "kg")
```

::: demonstration
**Données.** $L = 2\,\text{m}$, $b = 60\,\text{mm}$, $h = 40\,\text{mm}$, $F = 1200\,\text{N}$, trois matériaux (E, ρ), limite $L/500$.

**On cherche.** $I$, $\delta$, $m$ pour chaque matériau, puis le choix.

**Raisonnement.** Démonstration directe : $I = b h^3/12$ ; $\delta = F L^3/(48 E I)$ ; $m = \rho V$.

**Étape 1, inertie.** $I = 3{,}2 \times 10^{-7}\,\text{m}^4$.
**Étape 2, flèches.** acier 2,98 mm ✓ ; alu 8,93 mm ✗ ; CFRP 4,46 mm ✗.
**Étape 3, masses.** 37,7 kg ; 13,0 kg ; 7,7 kg.
**Étape 4, optimisation.** En passant l'alu à h = 60 mm : δ = 2,65 mm ✓, masse 19,4 kg.

**Conclusion.** Couple retenu : aluminium 6082-T6 extrudé, profilé 60 × 60 mm (δ = 2,65 mm, m = 19,4 kg). Analyse d'unités : m⁴ ✓, m ✓, kg ✓.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que donne la pente du début de la courbe de traction ?
2. Quelle différence entre $R_e$ et $R_m$ ?
3. Quelle contrainte pour 8 000 N sur 50 mm² ?
4. Un matériau dur résiste-t-il toujours aux chocs ?
5. Pourquoi augmenter la hauteur d'une poutre ?

**Solution**

1. Le module d'Young $E$. À revoir : [L'essai de traction caractérise le matériau](#l-essai-de-traction-caracterise-le-materiau).
2. Au-delà de $R_e$, la déformation reste. $R_m$ est la contrainte maximale de l'essai. À revoir : [Pièges classiques](#pieges-classiques).
3. $160\,\text{MPa}$. À revoir : [Exercice 1 — Contrainte dans un tirant](#exercice-1-contrainte-dans-un-tirant).
4. Non : le verre est dur mais il casse au premier choc. À revoir : [Pièges classiques](#pieges-classiques).
5. La flèche est divisée par le cube de la hauteur : doubler $h$ la divise par 8. À revoir : [Exercice 7 — Choix matériau-procédé pour le châssis de la cellule (exercice pivot : conception mécanique)](#exercice-7-choix-materiau-procede-pour-le-chassis-de-la-cellule-exercice-pivot-conception-mecanique).

## L'essentiel

- Cinq familles : métaux ferreux/non ferreux, polymères, céramiques, composites (+ verres) ; propriétés : $\rho$, $E$, $R_e$, $R_m$, $A\,\%$.
- Essai de traction :
  - $\boldsymbol{\sigma = \dfrac{F}{S_0}}$ \quad $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$ \quad $\boldsymbol{E = \dfrac{\sigma}{\varepsilon}}$ (élastique)
  - $\boldsymbol{R_m = \dfrac{F_{max}}{S_0}}$ \quad $\boldsymbol{A = \dfrac{\Delta L_u}{L_0} \times 100}$ \quad $\boldsymbol{Z = \dfrac{S_0 - S_u}{S_0} \times 100}$
- Dureté Brinell :
  - $\boldsymbol{HB = 0{,}102 \times \dfrac{2F}{\pi D (D - \sqrt{D^2 - d^2})}}$
- Résilience $KV$ (J, Charpy) ; limite d'endurance acier : $\boldsymbol{\sigma_D \approx 0{,}5 R_m}$.
- Procédés : fonderie, déformation plastique (forge, laminage, extrusion, emboutissage), frittage, injection, soufflage, stratification.
- Fil rouge : alu 6082-T6 du châssis — $E = 70\,\text{GPa}$, $R_e = 250\,\text{MPa}$, $R_m = 330\,\text{MPa}$, $A = 12\,\%$.
- Image mentale : une droite raide (E), un virage (Re), un sommet (Rm), puis la rupture.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Contrainte dans une section | $\sigma = F/S_0$ | Ex. 1 |
| Déformation, module | $\varepsilon = \Delta L/L_0$ ; $E = \sigma/\varepsilon$ | Ex. 2 |
| Dureté Brinell | $HB = 0{,}102 \times 2F/(\pi D(D-\sqrt{D^2-d^2}))$ | Ex. 3 |
| Limite d'endurance acier | $\sigma_D \approx 0{,}5 R_m$ | Ex. 4 |
| Ductilité | $A\,\%$, $Z\,\%$ | Ex. 5 |
| Choisir un procédé | famille → procédé usuel | Ex. 6 |
| Choisir un matériau (poutre) | $\delta = FL^3/(48EI)$, $I = bh^3/12$, $m = \rho V$ | Ex. 7 |

# Ressources et liens

## Sources du cours

- [R. Charvet, *Comportement à la traction de barres d'armature*, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf) : essai de traction, limite d'élasticité et résistance.
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : flèche et contraintes.
- [ISO, *ISO 6506-1, essai de dureté Brinell*, aperçu (en anglais)](https://standards.iteh.ai/catalog/standards/iso/ef4c316e-e079-4bd1-8e9b-cf5ff488582b/iso-6506-1-2005) : essai de dureté Brinell.
- [*Mechanical Properties of Extruded Profiles*, valeurs de la norme EN 755-2 (en anglais)](https://color-metal.ro/en/mechanical-properties-extruded-profiles) : valeurs minimales du 6060-T6 et du 6082-T6.
- [MIT, cours *Unified Engineering*, leçon M21 : *Materials Selection* (en anglais), 2003](https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/21ecc9f12132147ce6c0fb33020972c4_zm21.pdf) : choix des matériaux.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Matériaux avancés et choix multicritère (2de)](../technologie-seconde/08-materiaux-avances-choix-multicritere.md) · [matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md)
- [Cours — essai de traction, Rm, Re, module d'Young (recherche YouTube)](https://www.youtube.com/results?search_query=essai+de+traction+Rm+Re+module+Young+cours)
- [Cours — procédés de mise en forme : fonderie, extrusion, injection (recherche YouTube)](https://www.youtube.com/results?search_query=proc%C3%A9d%C3%A9s+mise+en+forme+fonderie+extrusion+injection+cours)
