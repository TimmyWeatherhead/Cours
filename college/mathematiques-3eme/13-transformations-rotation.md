---
id: Timmy-MAT-3EM-TROT-001
titre: Transformations du plan : la rotation
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, transformation, rotation, centre, angle, conservation, isométrie, engrenages, radians]
ordre: 13
resume: La rotation de centre O et d'angle alpha transforme un point M en M' tel que OM' = OM et l'angle MOM' vaut alpha. C'est une isométrie : longueurs, aires et angles sont conservés. À l'atelier : engrenages (sens inverses, rapports de dents), plateaux tournants, patrons pivotés.
---

> **Fil rouge 3 (géométrie & formes)** · **Vient de** : [géométrie dans l'espace](12-geometrie-dans-l-espace.md) (ch. 12) et [Thalès](10-theoreme-de-thales.md) (ch. 10) · **Sert à** : [algorithmique et programmation](14-algorithmique-programmation.md) (ch. 14, boucles de rotation) → 2de : transformations (homothéties, translations, rotations) et nombres complexes

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · transformations : rotation, effet sur les longueurs, les angles et les aires

> **Au-delà du programme** · Le radian, la vitesse angulaire et les formules de rotation avec les coordonnées se voient au lycée. En 3ème, on travaille en degrés, avec la règle, le compas ou un logiciel.

# Ce que la notion représente

## Tourner autour d'un point fixe

La **rotation** de centre $O$ et d'angle $\alpha$ transforme chaque point $M$ en un point $M'$ tel que :

- $OM' = OM$ (le point reste à la même distance du centre : il décrit un arc de cercle) ;
- l'angle $\widehat{MOM'} = \alpha$, mesuré dans le sens choisi.

Le **sens direct** (anti-horaire) correspond aux angles positifs ; le **sens horaire** aux angles négatifs. Une rotation de 180° est une **symétrie centrale** de centre O.

![Rotation de centre O(0;0) et d'angle +90° : M(3;4) a pour image M'(-4;3) ; OM = OM' = 5 et angle MOM' = 90°](img/rotation-definition.svg)

::: facile
Rotation de centre O et d'angle α.
Le point image reste à la même distance du centre.
L'angle vaut α.
Sens direct = anti-horaire (α > 0) ; sens horaire (α < 0).
Rotation de 180° = symétrie centrale.
:::

## Une isométrie : tout est conservé

Une rotation conserve les **longueurs**, les **aires** et les **angles** : c'est une **isométrie** (la figure « glisse » sans se déformer). Deux engrenages, un plateau tournant de CNC, un patron pivoté : même principe.

![Le triangle ABC et son image A'B'C' par rotation de 90° autour de O : AB = A'B' = 4, toutes les longueurs, l'aire et les angles sont conservés](img/rotation-conservation.svg)

::: facile
Une rotation conserve longueurs, aires et angles (isométrie).
L'image d'un segment est un segment de même longueur.
L'image d'un cercle de centre O est le cercle de même centre et même rayon.
:::

## À l'atelier : les engrenages

Deux roues dentées qui s'engrènent tournent en **sens inverse** ; si la roue A a $z_A$ dents et tourne à $n_A$ tr/min, la roue B a $n_B = n_A \times \frac{z_A}{z_B}$ tr/min (les engrenages sont le maillon « transmettre » de la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)). Le rapport des vitesses est l'inverse du rapport des dents.

![Deux engrenages : roue A de 20 dents à 60 tr/min, roue B de 10 dents ; n_B = 60 × 20/10 = 120 tr/min, en sens inverse](img/rotation-engrenages.svg)

::: facile
Engrenages : n_B = n_A × z_A / z_B, sens inverses.
Exemple : z_A = 20, z_B = 10, n_A = 60 tr/min → n_B = 120 tr/min.
:::

## Le patron pivoté

Sur une table de découpe, on pivote le patron de 90° autour d'un coin O : les dimensions du rectangle (8 cm × 5 cm) ne changent pas, l'aire non plus (40 cm²).

![Patron rectangulaire 8 cm × 5 cm pivoté de +90° autour de O : 8 cm et 5 cm sont conservés, aire 40 cm² et périmètre 26 cm conservés](img/rotation-patron.svg)

::: facile
Rotation d'un patron : longueurs, aires, angles conservés.
8 cm × 5 cm pivoté de 90° reste 8 cm × 5 cm (aire 40 cm²).
:::

# Les formules

| Notion | Formule / définition | Unité |
|---|---|---|
| Rotation centre $O$, angle $\alpha$ | $OM' = OM$ et $\widehat{MOM'} = \alpha$ | — |
| Rotation d'angle $\alpha$ (repère, centre O) | $x' = x\cos\alpha - y\sin\alpha$ ; $y' = x\sin\alpha + y\cos\alpha$ | — |
| Cas particuliers | $+90°$ : $(x;y) \mapsto (-y;x)$ ; $-90°$ : $(x;y) \mapsto (y;-x)$ ; $180°$ : $(x;y) \mapsto (-x;-y)$ | — |
| Conservation (isométrie) | longueurs, aires, angles conservés | — |
| Longueur d'arc | $s = r\theta$ avec $\theta$ en radians | m |
| Conversion degré → radian | $\theta_{rad} = \theta_{deg} \times \frac{\pi}{180}$ | rad |
| Engrenages | $n_B = n_A \times \frac{z_A}{z_B}$, sens inverses | tr/min |
| Vitesse angulaire | $\omega = 2\pi f$ (f en tr/s) — fréquence du moteur lue par la [chaîne d'information](../technologie-3eme/03-chaine-information.md) ; $v = r\omega$ | rad/s ; m/s |

## Le regard du Système international

L'unité SI d'**angle** est le **radian** (symbole rad, BIPM, [SI](https://www.bipm.fr/fr/publications/si-brochure/)) : un angle de 1 rad est celui qui intercepte un arc de longueur égale au rayon. Le **degré** (°) n'est pas une unité SI mais est accepté avec le SI : $360° = 2\pi\ \text{rad}$, donc $1° = \frac{\pi}{180}\ \text{rad} \approx 0,017453\ \text{rad}$. La longueur d'arc ne se calcule simplement ($s = r\theta$) que si $\theta$ est en **radians**.

| Grandeur | Unité SI | Symbole | Équivalences |
|---|---|---|---|
| Angle | radian | rad | 360° = 2π rad ; 90° = π/2 rad ≈ 1,570796 rad |
| Fréquence de rotation | hertz (tr/s) | Hz | 1 tr/min = 1/60 Hz |
| Vitesse angulaire | radian par seconde | rad/s | $\omega = 2\pi f$ |
| Longueur d'arc | mètre | m | $s = r\theta$ (θ en rad) |

::: facile
Angle SI (Système international) : le radian. 90° = π/2 rad ≈ 1,5708 rad.
Arc : s = rθ seulement si θ est en radians.
Engrenages : n_B = n_A × z_A/z_B, sens inverses.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
  A["3e ch.12<br/>Espace : volumes, sections"] --> B["3e ch.13<br/>Rotation : isométrie du plan"]
  C["3e ch.10<br/>Thalès : rapports k"] --> B
  B --> D["3e ch.14<br/>Algorithmique : boucles"]
  B --> E["2de : transformations, complexes"]
```

La rotation est la première **isométrie** (conservation des longueurs) vue en 3e, après les agrandissements de Thalès (chapitre 10) qui, eux, ne conservent pas les longueurs (rapport $k$). Le chapitre 14 réutilisera la rotation dans des boucles : tourner un point de $\alpha$ à chaque tour.

# Exemple travaillé

**Énoncé (atelier GMP).** Sur le plateau tournant d'une fraiseuse, le point M de coordonnées $(3;4)$ (en cm, repère centré sur l'axe de rotation O) est soumis à une rotation de centre O et d'angle $+90°$ (sens direct). Quelles sont les coordonnées de son image M' ? Vérifier que OM' = OM et que l'angle MOM' vaut bien 90°.

**Étape 1 — repérer centre et angle.** Centre $O(0;0)$, angle $\alpha = +90°$, sens direct.

**Étape 2 — écrire la formule de rotation.** $x' = x\cos\alpha - y\sin\alpha$ et $y' = x\sin\alpha + y\cos\alpha$. Pour $\alpha = 90°$ : $\cos 90° = 0$ et $\sin 90° = 1$.

**Étape 3 — calculer.** $x' = 3 \times 0 - 4 \times 1 = -4$ et $y' = 3 \times 1 + 4 \times 0 = 3$. Donc $M'(-4;3)$. (Raccourci : à +90°, $(x;y) \mapsto (-y;x)$ ; on vérifie : $(-4;3)$ ✓.)

**Étape 4 — contrôler les deux propriétés.** $OM = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$ cm et $OM' = \sqrt{(-4)^2 + 3^2} = \sqrt{25} = 5$ cm ✓. Angle : $\widehat{MOM'} = \widehat{xOM'} - \widehat{xOM} = 143,13° - 53,13° = 90°$ ✓.

**Étape 5 — conclure.** L'image de $M(3;4)$ est $M'(-4;3)$ ; la rotation a bien conservé la distance au centre (5 cm) et tourné de 90° en sens direct.

```python run
import math
x, y = 3.0, 4.0
a = math.radians(90.0)
# chemin 1 : formule générale de rotation
xp = x*math.cos(a) - y*math.sin(a)
yp = x*math.sin(a) + y*math.cos(a)
print(f"M' = ({xp:.1f};{yp:.1f})")
# chemin 2 : raccourci +90° (x;y) -> (-y;x)
print(f"raccourci : M' = ({-y:.1f};{x:.1f})")
# contrôles : distance au centre et angle
print(f"OM = {math.hypot(x, y):.6f} cm | OM' = {math.hypot(xp, yp):.6f} cm")
ang = math.degrees(math.atan2(yp, xp) - math.atan2(y, x))
print(f"angle MOM' = {ang:.6f} degres")
```

![Rotation de centre O et d'angle +90° : M(3;4) a pour image M'(-4;3), avec OM = OM' = 5 et l'arc d'angle 90°](img/rotation-definition.svg)

**Sur le graphe.** M' se lit en tournant M de 90° autour de O sur le cercle de rayon 5 : on « échange » les coordonnées en changeant un signe, $(-y;x)$.

# Pièges classiques

> **Piège 1 — confondre sens direct et sens horaire.** À $+90°$ (sens direct), $(x;y) \mapsto (-y;x)$ ; à $-90°$ (sens horaire), $(x;y) \mapsto (y;-x)$. Le signe change de place : écrire le bon **Détection :** à $+90°$ (sens direct), $(x;y) \mapsto (-y;x)$ ; à $-90°$, $(x;y) \mapsto (y;-x)$.

> **Piège 2 — croire que l'angle se mesure n'importe comment.** L'angle $\widehat{MOM'}$ se mesure **au centre O**, entre les deux rayons OM et OM', dans le sens de la rotation. Ce n'est pas l'angle du triangle en M **Détection :** l'angle d'une rotation se mesure au centre O, entre OM et OM'.

> **Piège 3 — oublier que OM' = OM.** L'image M' est sur le **cercle de centre O passant par M**. Si ton M' n'est pas à la même distance de O que M, c'est faux **Détection :** M' doit être sur le cercle de centre O passant par M (OM' = OM).

> **Piège 4 — radians et degrés mélangés.** $s = r\theta$ n'est valable que si $\theta$ est en **radians**. Convertir d'abord : $90° = \frac{\pi}{2}\ \text{rad} \approx 1,5708\ \text{rad}$ **Détection :** $s = r\theta$ exige $\theta$ en radians ; convertir d'abord (90° = $\pi/2$ rad).

> **Piège 5 — engrenages : sens et rapport.** Deux roues qui s'engrènent tournent en **sens inverse**, et $n_B = n_A \times z_A/z_B$ (rapport des dents, pas l'inverse). Avec $z_A = 20$, $z_B = 10$ : la petite B tourne **2 fois plus vite**, pas 2 fois moins vite **Détection :** roues qui s'engrènent = sens inverses, et n_B = n_A × z_A/z_B.

# Exercices corrigés

## Exercice 1 (×1)

**Énoncé.** Quelle est l'image du point $M(3;4)$ par la rotation de centre $O(0;0)$ et d'angle $+90°$ ?

**Solution.** À $+90°$ (sens direct), $(x;y) \mapsto (-y;x)$ : donc $M'(-4;3)$. Vérifications : $OM = OM' = 5$ et $\widehat{MOM'} = 90°$.

::: demonstration
$(x;y) \mapsto (-y;x)$ donc $M(3;4) \mapsto M'(-4;3)$ ; $OM = \sqrt{3^2+4^2} = 5 = \sqrt{(-4)^2+3^2} = OM'$ et $\widehat{MOM'} = 90°$.
:::

```python run
import math
x, y = 3.0, 4.0
print(f"M' = ({-y:.1f};{x:.1f})")                       # raccourci +90°
print(f"OM = {math.hypot(x,y):.1f} | OM' = {math.hypot(-y,x):.1f}")
# contre-vérif : formule générale
xp, yp = x*math.cos(math.pi/2) - y*math.sin(math.pi/2), x*math.sin(math.pi/2) + y*math.cos(math.pi/2)
print(f"formule générale : M' = ({xp:.6f};{yp:.6f})")
```

## Exercice 2 (×2)

**Énoncé.** Quelle est l'image du point $A(1;2)$ par la rotation de centre $O(0;0)$ et d'angle $-90°$ (sens horaire) ?

**Solution.** À $-90°$, $(x;y) \mapsto (y;-x)$ : donc $A'(2;-1)$. Vérification : $OA = OA' = \sqrt{5}$.

::: demonstration
$(x;y) \mapsto (y;-x)$ donc $A(1;2) \mapsto A'(2;-1)$ ; $OA = \sqrt{1+4} = \sqrt{5} = \sqrt{4+1} = OA'$.
:::

```python run
import math
x, y = 1.0, 2.0
print(f"A' = ({y:.1f};{-x:.1f})")                       # raccourci -90°
print(f"OA = {math.hypot(x,y):.6f} | OA' = {math.hypot(y,-x):.6f}")
# contre-vérif : formule générale avec alpha = -90°
a = math.radians(-90.0)
xp, yp = x*math.cos(a) - y*math.sin(a), x*math.sin(a) + y*math.cos(a)
print(f"formule générale : A' = ({xp:.6f};{yp:.6f})")
```

## Exercice 3 (×3)

**Énoncé.** Quelle est l'image du point $M(-2;5)$ par la rotation de centre $O(0;0)$ et d'angle $180°$ ? Comment appelle-t-on cette rotation ?

**Solution.** À $180°$, $(x;y) \mapsto (-x;-y)$ : donc $M'(2;-5)$. C'est la **symétrie centrale** de centre O : O est le milieu de [MM'].

::: demonstration
$(x;y) \mapsto (-x;-y)$ donc $M(-2;5) \mapsto M'(2;-5)$ ; le milieu de [MM'] est $\frac{-2+2}{2};\frac{5+(-5)}{2} = (0;0) = O$.
:::

```python run
x, y = -2.0, 5.0
print(f"M' = ({-x:.1f};{-y:.1f})")
print(f"milieu de [MM'] = ({(x + -x)/2:.1f};{(y + -y)/2:.1f}) = O(0;0)")
# contre-vérif : deux rotations de +90° = 180°
x1, y1 = -y, x
x2, y2 = -y1, x1
print(f"deux rotations de +90° : M' = ({x2:.1f};{y2:.1f})")
```

## Exercice 4 (×4, pivot atelier)

**Énoncé.** Un réducteur à engrenages associe une roue A de $z_A = 20$ dents tournant à $n_A = 60$ tr/min à une roue B de $z_B = 10$ dents. (a) Quelle est la vitesse $n_B$ ? (b) En 10 s, quel angle parcourt la roue B (en degrés puis en radians) ? (c) Un point de la jante de B, à $r_B = 5$ cm du centre, parcourt quelle longueur d'arc ?

**Solution.** (a) $n_B = n_A \times z_A/z_B = 60 \times 20/10 = 120$ tr/min (sens inverse). (b) En 10 s, B fait $120 \times 10/60 = 20$ tours, soit $20 \times 360° = 7200°$, soit $20 \times 2\pi = 40\pi\ \text{rad} \approx 125,6637\ \text{rad}$. (c) $s = r\theta$ avec $r = 0,05$ m et $\theta = 40\pi$ rad : $s = 0,05 \times 40\pi = 2\pi\ \text{m} \approx 6,2832\ \text{m}$.

::: demonstration
$n_B = 60 \times 20/10 = 120$ tr/min ; en 10 s : $20$ tr $= 7200° = 40\pi\ \text{rad}$ ; $s = r\theta = 0,05 \times 40\pi = 2\pi \approx 6,2832\ \text{m}$.
:::

```python run
import math
nB = 60.0 * 20 / 10
tours = nB * 10 / 60
print(f"n_B = {nB:.1f} tr/min | en 10 s : {tours:.1f} tr")
theta = tours * 2 * math.pi                      # chemin 1 : tr -> rad
print(f"theta = {tours*360:.0f} degres = {theta:.4f} rad")
# chemin 2 : degrés -> radians via pi/180
theta2 = tours * 360 * math.pi / 180
print(f"contre-vérif (deg -> rad) : {theta2:.4f} rad")
r = 0.05                                          # 5 cm en m
print(f"s = r.theta = {r*theta:.4f} m")
```

## Exercice 5 (×3)

**Énoncé.** Le patron rectangulaire de 8 cm × 5 cm est pivoté de $+90°$ autour de son coin O. Quelles sont les dimensions, l'aire et le périmètre après rotation ?

**Solution.** La rotation conserve les longueurs : le patron fait toujours **8 cm × 5 cm** ; aire $= 8 \times 5 = 40\ \text{cm}^2$ et périmètre $= 2 \times (8+5) = 26$ cm, conservés eux aussi.

::: demonstration
Isométrie : longueurs, aires, angles conservés, donc $8\ \text{cm} \times 5\ \text{cm}$, aire $40\ \text{cm}^2$, périmètre $26\ \text{cm}$ après rotation.
:::

```python run
import math
# sommets du rectangle avant rotation (en cm)
rect = [(0,0), (8,0), (8,5), (0,5)]
# rotation +90° : (x,y) -> (-y,x)
rot = [(-y, x) for x, y in rect]
def dist(p, q): return math.hypot(p[0]-q[0], p[1]-q[1])
cotes = [dist(rot[i], rot[(i+1)%4]) for i in range(4)]
print("côtés après rotation :", [f"{c:.1f}" for c in cotes])
# aire par la formule du shoelace
aire = abs(sum(rot[i][0]*rot[(i+1)%4][1] - rot[(i+1)%4][0]*rot[i][1] for i in range(4))) / 2
print(f"aire = {aire:.1f} cm² | périmètre = {sum(cotes):.1f} cm")
# contre-vérif : cotes du rectangle initial
print("contre-vérif initial :", [f"{dist(rect[i], rect[(i+1)%4]):.1f}" for i in range(4)])
```

## Exercice 6 (×4)

**Énoncé.** Une roue de rayon $r = 0,25\ \text{m}$ tourne de $90°$. Convertir l'angle en radians, puis calculer la longueur d'arc $s$ parcourue par un point de la jante.

**Solution.** $\theta = 90° \times \frac{\pi}{180} = \frac{\pi}{2}\ \text{rad} \approx 1,570796\ \text{rad}$. Longueur d'arc : $s = r\theta = 0,25 \times \frac{\pi}{2} = \frac{\pi}{8}\ \text{m} \approx 0,392699\ \text{m} \approx 0,393\ \text{m}$ (environ 39,3 cm).

::: demonstration
$\theta = 90 \times \frac{\pi}{180} = \frac{\pi}{2} \approx 1,570796\ \text{rad}$ ; $s = r\theta = 0,25 \times \frac{\pi}{2} = \frac{\pi}{8} \approx 0,392699\ \text{m}$.
:::

```python run
import math
deg = 90.0
theta = deg * math.pi / 180                # chemin 1 : conversion deg -> rad
print(f"theta = {theta:.6f} rad (= pi/2 = {math.pi/2:.6f})")
r = 0.25
print(f"s = r.theta = {r*theta:.6f} m")    # m
# chemin 2 : 90° = quart de tour = 2*pi/4
theta2 = 2 * math.pi / 4
print(f"contre-vérif : s = {r*theta2:.6f} m ; écart = {abs(r*theta - r*theta2):.2e} m")
```

## Exercice 7 (×5, généralisation)

**Énoncé.** Montrer que la rotation d'angle $\alpha$ conserve la distance au centre : si $M(x;y)$ a pour image $M'(x';y')$ avec $x' = x\cos\alpha - y\sin\alpha$ et $y' = x\sin\alpha + y\cos\alpha$, alors $x'^2 + y'^2 = x^2 + y^2$. Appliquer à $M(3;4)$ et $\alpha = 60°$.

**Solution.** $(x\cos\alpha - y\sin\alpha)^2 + (x\sin\alpha + y\cos\alpha)^2 = x^2(\cos^2\alpha + \sin^2\alpha) + y^2(\sin^2\alpha + \cos^2\alpha) + 2xy(-\cos\alpha\sin\alpha + \sin\alpha\cos\alpha) = x^2 + y^2$ (car $\cos^2\alpha + \sin^2\alpha = 1$). Application : $\cos 60° = 0,5$, $\sin 60° = \frac{\sqrt{3}}{2} \approx 0,866025$ ; $x' = 3 \times 0,5 - 4 \times 0,866025 = 1,5 - 3,464102 = -1,964102$ ; $y' = 3 \times 0,866025 + 4 \times 0,5 = 2,598076 + 2 = 4,598076$. Donc $M'(-1,9641;4,5981)$ et $OM' = 5$ comme OM.

::: demonstration
$x'^2 + y'^2 = x^2(\cos^2\alpha+\sin^2\alpha) + y^2(\sin^2\alpha+\cos^2\alpha) = x^2 + y^2$ ; avec $M(3;4)$, $\alpha = 60°$ : $M'(-1,9641;4,5981)$ et $OM' = \sqrt{(-1,9641)^2 + 4,5981^2} = 5 = OM$.
:::

```python run
import math
x, y = 3.0, 4.0
a = math.radians(60.0)
xp = x*math.cos(a) - y*math.sin(a)
yp = x*math.sin(a) + y*math.cos(a)
print(f"M' = ({xp:.4f};{yp:.4f})")
print(f"OM^2 = {x**2 + y**2:.6f} | OM'^2 = {xp**2 + yp**2:.6f}")   # égaux
# contre-vérif : identité cos²+sin² = 1 évaluée pour alpha
print(f"cos²+sin² = {math.cos(a)**2 + math.sin(a)**2:.12f} (= 1)")
```

# Ce qu'il faut retenir

- Rotation de centre $O$ et d'angle $\alpha$ : $OM' = OM$ et $\widehat{MOM'} = \alpha$ (au centre, dans le sens de la rotation).
- C'est une **isométrie** : longueurs, aires, angles conservés.
- Cas particuliers : $+90°$ → $(-y;x)$ ; $-90°$ → $(y;-x)$ ; $180°$ → $(-x;-y)$ (symétrie centrale).
- Longueur d'arc : $s = r\theta$ avec $\theta$ en **radians** (SI) ; $1° = \frac{\pi}{180}$ rad, $90° = \frac{\pi}{2} \approx 1,5708$ rad.
- Engrenages : $n_B = n_A \times z_A/z_B$, en sens inverse.

# Récapitulatif / antisèche

| Transformation | Définition | Propriétés |
|---|---|---|
| Rotation centre O, angle α | $OM' = OM$, $\widehat{MOM'} = \alpha$ | isométrie (longueurs, aires, angles conservés) |
| Rotation +90° | $(x;y) \mapsto (-y;x)$ | quart de tour sens direct |
| Rotation −90° | $(x;y) \mapsto (y;-x)$ | quart de tour sens horaire |
| Rotation 180° | $(x;y) \mapsto (-x;-y)$ | symétrie centrale de centre O |

| Grandeur | Formule | Unité SI |
|---|---|---|
| Angle | $\theta_{rad} = \theta_{deg} \times \frac{\pi}{180}$ | rad |
| Longueur d'arc | $s = r\theta$ (θ en rad) | m |
| Vitesse angulaire | $\omega = 2\pi f$ | rad/s |
| Engrenages | $n_B = n_A z_A / z_B$ | tr/min |

# Ressources et liens

- Programme de mathématiques cycle 4, classe de 3e : [éduscol — enseigner au cycle 4](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- Unités SI (radian, hertz) : [BIPM — brochure SI](https://www.bipm.fr/fr/publications/si-brochure/)
- Chapitre précédent : [géométrie dans l'espace](12-geometrie-dans-l-espace.md) · [Thalès](10-theoreme-de-thales.md)
- Chapitre suivant : [algorithmique et programmation](14-algorithmique-programmation.md)
- Annuaire des ressources du parcours : [ressources](../../mathematiques/parcours/ressources.md)
- Exercices d'entraînement : [Mathovore 3e — transformations](https://mathovore.fr/cours-sur-les-homotheties-en-troisieme-3eme)
