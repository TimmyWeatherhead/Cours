---
id: Timmy-TEC-2DE-MAVA-001
titre: Matériaux avancés et choix multicritère
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, matériaux, alliages, composites, polymères, traction, module d'Young, flèche, matrice de décision, indice d'Ashby]
ordre: 8
resume: On compare matériaux métalliques (acier S235, alu 6060-T6, inox), plastiques techniques et composites : masse volumique ρ, module d'Young E, limite d'élasticité Re. Pour une poutre, la flèche δ = F L³/(48 E I) avec I = b h³/12 ; on choisit avec une matrice de décision pondérée et l'indice d'Ashby M = E^(1/2)/ρ. Unités : Pa, MPa, GPa, kg/m³, N, m.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md) · [procédés de fabrication](06-procedes-fabrication-usinage-fdm-assemblage.md) · [chaîne d'énergie](02-chaine-energie-preactionneurs-actionneurs.md) · **Sert à** : [développement durable, ACV et sécurité](10-developpement-durable-acv-securite.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · masse volumique d'un matériau ; compétences de calcul avec les puissances de 10

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». La flèche d'une poutre et l'indice de choix d'un matériau sont étudiés en STI2D et en BUT. La formule de la flèche est donnée.

**À la fin de ce cours, vous saurez :**

- citer quatre familles de matériaux et leurs qualités ;
- calculer une masse et un moment quadratique (exercices 1 et 2) ;
- calculer une flèche et la comparer à une limite (exercice 3) ;
- calculer une force limite (exercice 4) ;
- choisir un matériau avec un indice et des notes (exercices 5 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Familles de matériaux avancés

Au-delà des matériaux de la 3e, on distingue. Les **alliages métalliques** (acier S235, aluminium 6060-T6, inox 304L), les **polymères techniques** (POM, PA66, polycarbonate), les **composites** (CFRP, plastique renforcé de fibres de carbone) et les **céramiques techniques** (alumine).

Chacun se caractérise par sa **masse volumique** $\rho$, son **module d'Young** $E$ (rigidité) et sa **limite d'élasticité** $R_e$ (début de la déformation permanente).

::: facile
L'acier est rigide et lourd (E = 210 GPa, 7 850 kg/m³).
L'aluminium est léger mais souple (E = 70 GPa).
Le composite CFRP (fibres de carbone) est léger.
Il est rigide dans le sens des fibres.
Le choix se fait sur plusieurs critères pondérés.
:::

## La flèche d'une poutre et le choix multicritère

Une poutre de longueur $L$, de section $b \times h$, chargée au milieu par $F$, fléchit au milieu de $\delta$ si elle est simplement posée à ses deux bouts :

$$\delta = \frac{F \, L^3}{48 \, E \, I} \qquad I = \frac{b \, h^3}{12}$$

Le **choix multicritère** pondère des critères (masse, flèche, coût) : la note finale est $\sum w_i c_i$ avec $\sum w_i = 1$. L'**indice d'Ashby** en flexion, $M = \sqrt{E}/\rho$, classe les matériaux pour une poutre rigide et légère, quand on peut changer la taille de la section.

![La même poutre courbée dans trois matériaux : acier 2,29 mm et 31,4 kg, aluminium 6,86 mm et 10,8 kg, fibre de carbone 3,43 mm et 6,4 kg ; seul l'aluminium dépasse le trait rouge des 4 mm](img/08-comparaison-materiaux.svg)

::: facile
Une poutre chargée descend un peu au milieu.
Cette descente s'appelle la flèche.
Un matériau rigide donne une petite flèche.
On fixe une limite à ne pas dépasser.
Ensuite, on compare la masse et le prix.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Moment d'inertie (section rectangulaire) | $I$ | $I = \dfrac{b \, h^3}{12}$ | m⁴ (h = hauteur, dans le sens de la charge) |
| Flèche (charge au milieu) | $\delta$ | $\delta = \dfrac{F L^3}{48 \, E \, I}$ | m |
| Masse de la poutre | $m$ | $m = \rho \, S \, L$ | kg |
| Force limite en traction | $F_{lim}$ | $F_{lim} = R_e \times S$ | N |
| Indice d'Ashby (flexion) | $M$ | $M = \dfrac{\sqrt{E}}{\rho}$ | $\sqrt{Pa}/(kg/m^3)$ |
| Note pondérée | — | $\text{note} = \sum_i w_i \, c_i$, $\sum w_i = 1$ | /10 |

## Le regard du Système international

- Le **pascal** $1\,\text{Pa} = 1\,\text{N/m}^2$ est l'unité SI de contrainte ; $1\,\text{MPa} = 10^6\,\text{Pa} = 1\,\text{N/mm}^2$ et $1\,\text{GPa} = 10^9\,\text{Pa}$ : dans les calculs en mm, on prend $E$ en **N/mm² = MPa** (acier : $E = 210\,\text{GPa} = 210\,000\,\text{MPa}$). Masse volumique : $1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $I = b h^3/12$ | m × m³ | m⁴ ✓ |
| $\delta = F L^3/(48 E I)$ | N·m³ / (Pa·m⁴) = N·m³/(N/m²·m⁴) | m ✓ |
| $m = \rho S L$ | (kg/m³)·m²·m | kg ✓ |
| $F_{lim} = R_e S$ | Pa × m² | N ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Procédés (ch. 6) :<br/>le matériau fixe le procédé"] --> B["Matériaux avancés (ch. 8) :<br/>flèche, matrice de décision"]
    B --> C["ACV (ch. 10) :<br/>l'empreinte du matériau"]
```

Le châssis du convoyeur de la cellule (2,0 m) porte le tapis et les cartons : on choisit son matériau avec la flèche admissible $\delta \leq L/500$.

# Exemple travaillé

**Quel matériau pour la poutre du châssis du convoyeur ?** Poutre de $L = 2{,}0\,\text{m}$, section pleine $40 \times 50\,\text{mm}$ posée avec les 50 mm en hauteur, chargée au milieu par $F = 1200\,\text{N}$. Critère : flèche $\delta \leq L/500 = 4\,\text{mm}$. Comparer l'acier S235 ($E = 210\,\text{GPa}$, $\rho = 7850\,\text{kg/m}^3$), l'aluminium 6060-T6 ($70\,\text{GPa}$, $2700\,\text{kg/m}^3$) et le CFRP à fibres alignées ($140\,\text{GPa}$, $1600\,\text{kg/m}^3$) : calculer $I$, les flèches, les masses.

Puis décider avec une matrice pondérée (masse 0,4 ; flèche 0,3 ; coût 0,3). Notes sur 10, dans cet ordre : acier 3, 9, 9 ; alu 9, 2, 7 ; CFRP 10, 8, 2. Ces notes sont choisies par l'équipe.

**Étape 1, le moment quadratique.** $I = b h^3/12 = 40 \times 50^3/12 = 416\,666{,}67\,\text{mm}^4 = 4{,}1667 \times 10^{-7}\,\text{m}^4$. Contrôle en SI direct : $I = 0{,}040 \times 0{,}050^3/12 = 4{,}1667 \times 10^{-7}\,\text{m}^4$ ✓ ($1\,\text{mm}^4 = 10^{-12}\,\text{m}^4$).

**Étape 2, la flèche de l'acier, deux chemins.** Chemin SI : $\delta = \dfrac{1200 \times 2^3}{48 \times 210 \times 10^9 \times 4{,}1667 \times 10^{-7}} = \dfrac{9600}{4{,}2 \times 10^6} = 2{,}2857 \times 10^{-3}\,\text{m} = 2{,}29\,\text{mm}$. Chemin N/mm² : $\delta = \dfrac{1200 \times 2000^3}{48 \times 210\,000 \times 416\,666{,}67} = \dfrac{9{,}6 \times 10^{12}}{4{,}2 \times 10^{12}} = 2{,}2857\,\text{mm}$ ✓. Masse : $m = 7850 \times 2 \times 10^{-3} \times 2 = 31{,}4\,\text{kg}$. **Acier : 2,29 mm ≤ 4 mm ✓.**

**Étape 3, l'aluminium et le CFRP.** Alu : $\delta = 9600/(48 \times 70 \times 10^9 \times 4{,}1667 \times 10^{-7}) = 6{,}86\,\text{mm}$ > 4 mm ✗ ; masse $10{,}8\,\text{kg}$. CFRP : $\delta = 9600/(48 \times 140 \times 10^9 \times 4{,}1667 \times 10^{-7}) = 3{,}43\,\text{mm}$ ✓ ; masse $6{,}4\,\text{kg}$.

**Étape 4, la matrice de décision.** Note $= \sum w_i c_i$ : acier $= 0{,}4 \times 3 + 0{,}3 \times 9 + 0{,}3 \times 9 = 6{,}6$ ; alu $= 0{,}4 \times 9 + 0{,}3 \times 2 + 0{,}3 \times 7 = 6{,}3$ ; CFRP $= 0{,}4 \times 10 + 0{,}3 \times 8 + 0{,}3 \times 2 = 7{,}0$.

**Étape 5, décider.** L'aluminium est **éliminé** par la contrainte dure (flèche 6,86 mm > 4 mm). Parmi les deux restants, la matrice donne CFRP (7,0) devant acier (6,6) : le CFRP est plus léger (6,4 kg contre 31,4 kg) mais bien plus cher.

L'écart de 0,4 point est faible : avec un poids du coût un peu plus grand, l'acier passerait devant. On vérifie donc le budget avant de décider.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
b, h, L, F = 40, 50, 2.0, 1200
I_mm4 = b * h**3 / 12
I = (b * 1e-3) * (h * 1e-3)**3 / 12
print("I =", fr(I_mm4, 2), "mm4 =", fr(I * 1e7, 4),
      "e-7 m4 (controle x 1e-12 :", fr(I_mm4 * 1e-12 * 1e7, 4), "e-7)")
print("critere : L/500 =", fr(L / 500 * 1000, 1), "mm")
for nom, E, rho in (("acier", 210e9, 7850), ("alu", 70e9, 2700),
                    ("CFRP", 140e9, 1600)):
    d = F * L**3 / (48 * E * I)
    d2 = F * (L * 1000)**3 / (48 * (E / 1e6) * I_mm4)  # N/mm2, mm
    m = rho * (b * h * 1e-6) * L
    print(nom, ": delta =", fr(d * 1000, 2), "mm (chemin2", fr(d2, 2),
          ") ; masse =", fr(m, 1), "kg ; indice E^1/2/rho =",
          fr(math.sqrt(E) / rho, 1))
```

![Une courbe descendante donne la flèche selon le module d'Young : 6,86 mm pour l'aluminium, 3,43 mm pour le carbone, 2,29 mm pour l'acier ; la limite de 4 mm est franchie vers 120 GPa](img/08-graphe-fleche-E.svg)

**Sur le graphe.**

- **Courbe.** $\delta = 480/E$ (mm, avec $E$ en GPa) : l'hyperbole de la rigidité. Plus $E$ est grand, plus la flèche est petite.
- **Points.** Alu (70 GPa → 6,86 mm, au-dessus de la limite 4 mm) ; CFRP (140 → 3,43 mm) ; acier (210 → 2,29 mm).
- **Interprétation.** À section égale, seul $E$ compte pour la flèche : il faut au moins $480/4 = 120\,\text{GPa}$. La masse, elle, dépend de $\rho$.

# Pièges classiques

> **Piège classique** : h dans I = b h³/12. La hauteur $h$ est la dimension parallèle à la charge. Ici la poutre est posée avec ses 50 mm en hauteur : $I = 40 \times 50^3/12$. Posée à plat, elle aurait $I = 50 \times 40^3/12 = 266\,667\,\text{mm}^4$ et fléchirait plus. **Détection** : dessiner la section et la flèche de la charge.

> **Piège n°2** : E en GPa contre Pa. $210\,\text{GPa} = 210 \times 10^9\,\text{Pa} = 210\,000\,\text{MPa} = 210\,000\,\text{N/mm}^2$. Dans $\delta = F L^3/(48 E I)$ en mm, prendre $E$ en N/mm². **Détection** : N/mm² × mm⁴ = N·mm², et $F L^3$ en N·mm³ → mm ✓.

> **Piège n°3** : g/cm³ contre kg/m³. $7{,}85\,\text{g/cm}^3 = 7850\,\text{kg/m}^3$ (× 1000). Mélanger les deux fausse la masse d'un facteur 1000. **Détection** : $m = \rho S L$ exige $\rho$ en kg/m³ et $S$, $L$ en m.

> **Piège n°4** : flèche en mm ou en m. $2{,}2857 \times 10^{-3}\,\text{m} = 2{,}29\,\text{mm}$ ; comparer à $L/500 = 4\,\text{mm}$ dans la **même unité**. **Détection** : écrire l'unité à chaque ligne.

> **Piège n°5** : re contre Rm. $R_e$ = limite d'élasticité (début de la déformation permanente, 235 MPa pour l'acier S235) ; $R_m$ = résistance à la rupture. Pour qu'une pièce reprenne sa forme, on calcule avec $R_e$ et un coefficient de sécurité. **Détection** : si la pièce doit rester intacte, c'est $R_e$.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Moment d'inertie

**Difficulté : 1/5**

Section $30 \times 60\,\text{mm}$ : calculer $I = b h^3/12$ en mm⁴ (h = 60 mm).

**Solution.** $I = 30 \times 60^3/12 = 30 \times 216\,000/12 = 540\,000\,\text{mm}^4$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("I = 30 x 60^3 / 12 =", fr(30 * 60**3 / 12, 0), "mm4")
```

::: demonstration
**Données.** $b$, $h$ (mm).

**On cherche.** $I$.

**Raisonnement.** Démonstration directe : formule admise $I = b h^3/12$ pour une section rectangulaire, $h$ étant la hauteur dans le sens de la charge.

**Conclusion.** $I = b h^3/12$ (mm⁴). Analyse d'unités : mm × mm³ = mm⁴ ✓.
:::

## Exercice 2 — Masse d'une poutre en aluminium

**Difficulté : 2/5**

Poutre en alu 6060 ($\rho = 2700\,\text{kg/m}^3 = 2{,}70\,\text{g/cm}^3$), section $40 \times 50\,\text{mm}$, longueur $L = 2{,}0\,\text{m}$. Calculer sa masse en kg (deux chemins).

**Solution.** Chemin SI : $m = 2700 \times (2 \times 10^{-3}) \times 2 = 10{,}8\,\text{kg}$. Chemin g/cm³ : $S = 2000\,\text{mm}^2 = 20\,\text{cm}^2$, $V = 20 \times 200 = 4000\,\text{cm}^3$, $m = 2{,}70 \times 4000 = 10\,800\,\text{g} = 10{,}8\,\text{kg}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = 2700 * (40 * 50 * 1e-6) * 2.0
print("alu : m = 2700 x 2e-3 x 2 =", fr(m, 1),
      "kg ; controle g/cm3 : 2,70 x 4000 cm3 =", fr(2.7 * 4000, 0), "g")
```

::: demonstration
**Données.** $\rho$, $S$, $L$.

**On cherche.** $m$.

**Raisonnement.** Démonstration directe : $m = \rho S L$ ; $1\,\text{g/cm}^3 = 1000\,\text{kg/m}^3$.

**Conclusion.** $m = \rho S L$ (kg). Analyse d'unités : (kg/m³)·m³ = kg ✓.
:::

## Exercice 3 — Flèche d'une autre poutre

**Difficulté : 3/5**

Poutre en acier, $L = 1{,}5\,\text{m}$, même section ($I = 416\,666{,}67\,\text{mm}^4$), $F = 800\,\text{N}$ au milieu. Calculer $\delta$ en mm par les deux chemins.

**Solution.** Chemin SI : $\delta = 800 \times 1{,}5^3/(48 \times 210 \times 10^9 \times 4{,}1667 \times 10^{-7}) = 6{,}43 \times 10^{-4}\,\text{m} = 0{,}6429\,\text{mm}$. Chemin N/mm² : $\delta = 800 \times 1500^3/(48 \times 210\,000 \times 416\,666{,}67) = 0{,}6429\,\text{mm}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
d = 800 * 1.5**3 / (48 * 210e9 * 4.1666667e-7)
d2 = 800 * 1500**3 / (48 * 210000 * 416666.6667)
print("delta =", fr(d * 1000, 4), "mm (chemin SI) ; chemin N/mm2 :", fr(d2, 4),
      "mm")
```

::: demonstration
**Données.** $F$, $L$, $E$, $I$.

**On cherche.** $\delta$.

**Raisonnement.** Démonstration directe : formule admise $\delta = F L^3/(48 E I)$, pour une poutre posée aux deux bouts et chargée au milieu.

**Conclusion.** $\delta = F L^3/(48 E I)$ (m en SI ; mm en N/mm²). Analyse d'unités : N·m³/(Pa·m⁴) = m ✓.
:::

## Exercice 4 — Force limite en traction

**Difficulté : 4/5**

L'acier S235 a $R_e = 235\,\text{MPa}$. On tire sur une barre dans le sens de sa longueur. Quelle force peut supporter la section $S = 2000\,\text{mm}^2$ avant déformation plastique ? (en N et en kN)

**Solution.** $F_{lim} = R_e \times S = 235 \times 10^6\,\text{Pa} \times 2 \times 10^{-3}\,\text{m}^2 = 470\,000\,\text{N} = 470\,\text{kN}$. Contrôle en N/mm² : $235\,\text{N/mm}^2 \times 2000\,\text{mm}^2 = 470\,000\,\text{N}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
F = 235e6 * 2e-3
print("Re = 235 MPa = 235e6 Pa ; F = Re x S =", fr(F, 0), "N =",
      fr(F / 1000, 1), "kN ; en N/mm2 : 235 x 2000 =", fr(235 * 2000, 0), "N")
```

::: demonstration
**Données.** $R_e$ (Pa), $S$ (m²).

**On cherche.** $F_{lim}$.

**Raisonnement.** Démonstration directe : $R_e = F_{lim}/S$ (contrainte = force/section).

**Conclusion.** $F_{lim} = R_e S$ (N). Analyse d'unités : Pa × m² = N ✓ ; N/mm² × mm² = N ✓.
:::

## Exercice 5 — Indice d'Ashby des trois matériaux

**Difficulté : 3/5**

Calculer $M = \sqrt{E}/\rho$ pour l'acier, l'alu et le CFRP de l'exemple.

**Solution.** Acier : $\sqrt{210 \times 10^9}/7850 = 58{,}4$ ; alu : $\sqrt{70 \times 10^9}/2700 = 98{,}0$ ; CFRP : $\sqrt{140 \times 10^9}/1600 = 233{,}9$. Le CFRP domine pour une poutre rigide et légère.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for nom, E, rho in (("acier", 210e9, 7850), ("alu", 70e9, 2700),
                    ("CFRP", 140e9, 1600)):
    print(nom, ": M = E^0,5 / rho =", fr(math.sqrt(E) / rho, 1))
```

::: demonstration
**Données.** $E$ (Pa), $\rho$ (kg/m³).

**On cherche.** $M$.

**Raisonnement.** Démonstration directe : pour une section carrée de côté $c$, $I = c^4/12$. La flèche imposée fixe $E c^4$, donc $c^2$ varie comme $1/\sqrt{E}$. La masse $\rho c^2 L$ varie alors comme $\rho/\sqrt{E}$. Elle est la plus petite quand $M = \sqrt{E}/\rho$ est le plus grand.

**Conclusion.** $M = \sqrt{E}/\rho$. Analyse d'unités : $\sqrt{Pa}/(kg/m^3)$ ✓.
:::

## Exercice 6 — La matrice pondérée

**Difficulté : 4/5**

Les poids sont 0,4 pour la masse, 0,3 pour la flèche et 0,3 pour le coût. Les notes sont celles de l'exemple : acier 3, 9, 9 ; alu 9, 2, 7 ; CFRP 10, 8, 2. Calculer les trois notes et conclure. L'alu est déjà éliminé par sa flèche.

**Solution.** Acier 6,6 ; alu 6,3 ; CFRP 7,0. L'alu étant éliminé par la contrainte dure, le choix se joue entre acier (6,6) et CFRP (7,0) : le CFRP l'emporte sur la masse, l'acier sur le coût. Le budget décide.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
w = [0.4, 0.3, 0.3]
for nom, notes in (("acier", [3, 9, 9]), ("alu", [9, 2, 7]),
                   ("CFRP", [10, 8, 2])):
    n = sum(wi * ni for wi, ni in zip(w, notes))
    print(nom, ": note =", fr(n, 1), "/10")
```

::: demonstration
**Données.** Poids $w_i$ ($\sum w_i = 1$), notes $c_i$.

**On cherche.** La note pondérée.

**Raisonnement.** Démonstration directe : note $= \sum_i w_i c_i$.

**Conclusion.** note $= \sum w_i c_i$ (/10). Analyse d'unités : sans unité ✓.
:::

## Exercice 7 — La poutre quelconque

**Difficulté : 5/5**

Généraliser : poutre $b \times h$, longueur $L$, charge $F$ au milieu, matériau ($E$, $\rho$, $R_e$). Donner $I$, $\delta$, $m$, $F_{lim}$, l'indice $M$ et la condition de flèche. Application : l'exemple travaillé (acier).

**Solution.** $I = b h^3/12$ ; $\delta = F L^3/(48 E I)$ ; $m = \rho b h L$ ; $F_{lim} = R_e b h$ ; $M = \sqrt{E}/\rho$ ; condition $\delta \leq L/500$. La force $F_{lim}$ vaut pour une traction, pas pour cette flexion. Application acier : $I = 4{,}1667 \times 10^{-7}\,\text{m}^4$, $\delta = 2{,}29\,\text{mm} \leq 4\,\text{mm}$ ✓, $m = 31{,}4\,\text{kg}$, $F_{lim} = 470\,\text{kN}$, $M = 58{,}4$. **Ouverture** : l'empreinte carbone de ces matériaux entre dans l'ACV — chapitre 10.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
b, h, L, F = 40, 50, 2.0, 1200
I = b * 1e-3 * (h * 1e-3)**3 / 12
S = b * h * 1e-6
d = F * L**3 / (48 * 210e9 * I)
m = 7850 * S * L
print("acier : I =", fr(I * 1e7, 4), "e-7 m4 ; delta =", fr(d * 1000, 2),
      "mm ; m =", fr(m, 1), "kg ; indice =", fr(math.sqrt(210e9) / 7850, 1),
      "")
```

::: demonstration
**Données.** $b$, $h$, $L$, $F$, $E$, $\rho$, $R_e$.

**On cherche.** $I$, $\delta$, $m$, $F_{lim}$, $M$.

**Raisonnement.** Démonstration directe : géométrie de la section ; formule de la flèche (poutre appuyée, charge au milieu) ; masse = masse volumique × volume ; contrainte de traction = force/section.

**Conclusion.** $I = bh^3/12$ ; $\delta = FL^3/(48EI) \leq L/500$ ; $m = \rho b h L$ ; $F_{lim} = R_e b h$ ; $M = \sqrt{E}/\rho$. Analyse d'unités : m⁴ ✓, m ✓, kg ✓, N ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que mesure le module d'Young ?
2. Que devient la flèche si la longueur double ?
3. Pourquoi l'aluminium est-il refusé pour cette poutre ?
4. Combien vaut 210 GPa en N/mm² ?
5. Une bonne note peut-elle racheter une limite dépassée ?

**Solution**

1. La rigidité du matériau. Plus il est grand, moins la pièce se déforme. À revoir : [Familles de matériaux avancés](#familles-de-materiaux-avances).
2. Elle est multipliée par $2^3 = 8$. À revoir : [Les formules](#les-formules).
3. Sa flèche est de 6,86 mm, au-dessus de la limite de 4 mm. À revoir : [Exemple travaillé](#exemple-travaille).
4. $210\,000\,\text{N/mm}^2$. À revoir : [Pièges classiques](#pieges-classiques).
5. Non. On élimine d'abord, on note ensuite. À revoir : [Exercice 6 — La matrice pondérée](#exercice-6-la-matrice-ponderee).

## L'essentiel

- Matériaux : acier S235 (7850 kg/m³, 210 GPa, Re 235 MPa), alu 6060-T6 (2700 kg/m³, 70 GPa), CFRP dans le sens des fibres (1600 kg/m³, 140 GPa). Ce sont des ordres de grandeur : la fiche du fournisseur fait foi.
- Poutre : $I = b h^3/12$ (h = hauteur dans le sens de la charge) ; $\delta = F L^3/(48 E I)$ ; critère $\delta \leq L/500$ ; $m = \rho S L$ ; $F_{lim} = R_e S$.
- Choix multicritère : note $= \sum w_i c_i$ ; indice d'Ashby $M = \sqrt{E}/\rho$.
- Fil rouge : poutre 2 m du châssis → acier 2,29 mm/31,4 kg ✓, alu 6,86 mm ✗, CFRP 3,43 mm/6,4 kg ✓. Matrice : CFRP 7,0 > acier 6,6 > alu 6,3 (éliminé).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Moment quadratique | $I = b h^3/12$ | m⁴, mm⁴ | Ex. 1 |
| Flèche | $\delta = F L^3/(48 E I)$ | m, mm | Exemple, ex. 3 |
| Masse | $m = \rho S L$ | kg | Ex. 2 |
| Force limite en traction | $F_{lim} = R_e S$ | N | Ex. 4 |
| Indice d'Ashby | $M = \sqrt{E}/\rho$ | $\sqrt{Pa}/(kg/m^3)$ | Ex. 5 |
| Note pondérée | $\sum w_i c_i$ | /10 | Ex. 6 |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, université de Toulon](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : flèche d'une poutre sur deux appuis.
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : moment quadratique et essai de traction.
- [TU Delft, *Materials Science*, chapitre 5 : choix des matériaux par indices (en anglais)](https://ocw.tudelft.nl/wp-content/uploads/Materiaalkunde_1_slides_chapter5.pdf) : indices de choix d'un matériau.
- [MIT, cours *Unified Engineering*, leçon M21 : *Materials Selection* (en anglais), 2003](https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/21ecc9f12132147ce6c0fb33020972c4_zm21.pdf) : masse la plus petite pour une rigidité imposée.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : pascal, newton et kilogramme.

## Vidéos et liens

- [Matériaux et essais en 3e](../../college/technologie-3eme/05-materiaux-essais.md)
- [Cours — flexion d'une poutre, moment d'inertie (recherche YouTube)](https://www.youtube.com/results?search_query=flexion+poutre+moment+inertie+RDM+cours)
