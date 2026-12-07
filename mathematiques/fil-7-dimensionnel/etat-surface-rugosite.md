---
titre: État de surface et rugosité : Ra, Rz et ce qu'ils changent
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, état de surface, rugosité, Ra, Rz, Rq, rugosimètre, procédé]
ordre: 7
resume: Vue de très près, une surface usinée est un relief de sillons et de creux. Le rugosimètre en relève le profil, que l'on résume par Ra, la hauteur moyenne des écarts, et Rz, la hauteur des pics et des creux. Ces paramètres décident du frottement, de l'étanchéité et de la durée de vie, et ils imposent le procédé de finition.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [intégrales](../fil-1-linearite/integrales.md) (fil 1) · [écart type](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · **Sert à** : [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 et R2.08 « Métrologie » (état de surface, rugosimètre) et R2.04 « Mathématiques appliquées et outils scientifiques » (intégrale, valeur moyenne d'une fonction) ; la valeur moyenne d'une fonction est au programme de spécialité de terminale

# Ce que la notion représente

## Un relief invisible à l'œil

Une portée d'arbre rectifiée paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques micromètres. L'**état de surface** décrit ce relief. Deux arbres au même diamètre peuvent avoir des états de surface dix fois différents : l'un tournera des années dans son roulement, l'autre grippera.

::: facile
Une pièce semble lisse.
Au microscope, on voit des creux et des pics.
Ces creux et ces pics sont très petits.
L'**état de surface** décrit ce relief.
:::

## Du relief au profil, puis à deux nombres

Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface. Il enregistre la hauteur $y$ du relief en fonction de la position $x$ : c'est le **profil**.

On ne garde pas toute la courbe : on la résume par des paramètres, surtout **Ra** et **Rz**, que le plan impose avec un symbole en forme de racine carrée.

```mermaid
flowchart TB
    S["Surface usinée :<br/>sillons, creux, pics"] --> P["Profil y(x)<br/>relevé au rugosimètre"]
    P --> A["Ra : hauteur<br/>moyenne des écarts"]
    P --> Z["Rz : hauteur<br/>pic + creux"]
    A --> F["Fonction : frottement,<br/>étanchéité, fatigue"]
    Z --> F
```

::: facile
Un **rugosimètre** passe une pointe fine sur la pièce.
Il dessine la hauteur du relief : c'est le **profil**.
On résume ce profil avec 2 nombres.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| profil | hauteur du relief le long d'une ligne | courbe $y(x)$ en µm |
| ligne moyenne | droite qui partage le profil en aires égales dessus et dessous | $y = 0$ |
| longueur de base $\lambda_c$ | longueur d'une section, aussi longueur du filtre | 0,8 mm |
| longueur d'évaluation | longueur totale exploitée, 5 sections en général | 4 mm |
| Ra | hauteur moyenne des écarts à la ligne moyenne | 0,74 µm |
| Rz | moyenne, sur les 5 sections, de la hauteur pic + creux | 4,1 µm |
| Rq | moyenne quadratique des écarts, l'écart type du profil | 0,91 µm |

> **À retenir** : Ra est une moyenne, il lisse les extrêmes ; Rz mesure les pics et les creux. Deux profils de même Ra peuvent avoir des Rz très différents : Ra seul ne suffit pas à décrire une surface.

![Du relief au profil : 1. la portée d'un arbre semble lisse ; à la loupe, le palpeur du rugosimètre suit une ligne de la surface. 2. Le profil relevé y(x), en micromètres, sur 4 mm ; les écarts au profil moyen sont coloriés ; Ra est la hauteur moyenne de ces écarts, ici 0,74 µm](img/rug-profil.svg)

# Les formules

## Ra, une moyenne d'aire

On place la ligne moyenne en $y = 0$. Sur la longueur d'évaluation $L$, Ra est la valeur moyenne de $|y|$, calculée par une [intégrale](../fil-1-linearite/integrales.md) :

$$R_a = \frac{1}{L} \int_0^{L} |y(x)| \, \mathrm{d}x$$

**Ce que cela représente.**

- **Données.** Le profil $y(x)$ sur la longueur $L$, ligne moyenne en $y = 0$.
- **Méthode.** On met bout à bout les aires coloriées, au-dessus comme en dessous : $A = \int_0^L |y(x)| \, \mathrm{d}x$.
- **Résultat.** $R_a = A / L$ : la hauteur du rectangle de longueur $L$ qui a la même aire.
- **Interprétation.** Sans la valeur absolue, les aires au-dessus et en dessous s'annuleraient, et l'on trouverait toujours 0 : c'est la définition même de la ligne moyenne.

## Rq, l'écart type du profil

Si l'on prend la moyenne des carrés au lieu des valeurs absolues, on obtient Rq, qui est l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) des hauteurs du profil :

$$R_q = \sqrt{\frac{1}{L} \int_0^{L} y(x)^2 \, \mathrm{d}x}$$

**Ce que cela représente.**

- **Données.** Un pic de 10 µm et un écart de 1 µm.
- **Méthode.** On compare leurs poids : $10 / 1 = 10$ dans Ra, $10^2 / 1^2 = 100$ dans Rq.
- **Résultat.** $R_q \geq R_a$ toujours ; pour un profil d'usinage courant, $R_q \approx 1{,}25\,R_a$.
- **Interprétation.** Les carrés donnent plus de poids aux grands écarts : Rq voit les pics que Ra écrase.

## Rz, la hauteur pic + creux

On découpe la longueur d'évaluation en 5 sections. Dans chaque section $i$, on additionne la hauteur $Z_{p,i}$ du plus haut pic et la profondeur $Z_{v,i}$ du plus profond creux, mesurées depuis la ligne moyenne. Rz est la moyenne de ces 5 hauteurs :

$$R_z = \frac{1}{5} \sum_{i=1}^{5} \left( Z_{p,i} + Z_{v,i} \right)$$

**Ce que cela représente.**

- **Données.** Les 5 hauteurs de l'exemple : 3,8 ; 4,8 ; 3,5 ; 4,6 et 3,9 µm.
- **Méthode.** On fait leur moyenne : $R_z = (3{,}8 + 4{,}8 + 3{,}5 + 4{,}6 + 3{,}9) / 5$.
- **Résultat.** $R_z = 20{,}6 / 5 \approx 4{,}1$ µm.
- **Interprétation.** Pour des surfaces usinées courantes, Rz vaut de 4 à 7 fois Ra ; un rapport bien plus grand signale des pics ou des rayures isolés.

![Rz sur 5 sections de 0,8 mm : dans chaque section, on additionne le plus haut pic et le plus profond creux, mesurés depuis la ligne moyenne ; Rz est la moyenne des 5 hauteurs, ici 4,1 µm, pour un Ra de 0,74 µm](img/rug-rz.svg)

## Chaque procédé a sa plage de Ra

**Sur le schéma.**

- **Échelle.** Elle est logarithmique : chaque graduation double la précédente, comme les valeurs normalisées de Ra (0,1 ; 0,2 ; 0,4 ; 0,8 ; 1,6 ; 3,2 ; 6,3 µm).
- **Procédés.** Le tournage courant donne de 1,6 à 6,3 µm ; la rectification de 0,2 à 0,8 µm ; le rodage et le polissage descendent sous 0,2 µm.
- **Interprétation.** Exiger un Ra, c'est donc choisir le procédé de finition.

![Ordres de grandeur de Ra selon le procédé, sur une échelle logarithmique : rodage et polissage 0,05 à 0,2 µm ; rectification 0,2 à 0,8 µm ; tournage et fraisage fins 0,8 à 1,6 µm ; électroérosion 1,6 à 4 µm ; tournage et fraisage 1,6 à 6,3 µm](img/rug-procedes.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $y(x)$ | hauteur du profil à la position $x$ | en µm, $x$ en mm |
| $L$ | longueur d'évaluation | 4 mm, soit 5 × 0,8 mm |
| $\lambda_c$ | longueur de base (filtre) | 0,8 mm |
| $R_a$ | moyenne des $\lvert y \rvert$ | 0,74 µm |
| $R_q$ | moyenne quadratique, écart type du profil | 0,91 µm |
| $Z_{p,i}$, $Z_{v,i}$ | plus haut pic, plus profond creux de la section $i$ | 2,1 et 1,7 µm (section 1) |
| $R_z$ | moyenne des 5 hauteurs pic + creux | 4,1 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Tolérancement<br/>ISO 1101 (Tle)"] --> R["État de surface :<br/>Ra, Rz (BUT)"]
    I["Intégrale,<br/>valeur moyenne (fil 1)"] --> R
    E["Moyenne,<br/>écart type (fil 4)"] --> R
    R --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Après la taille ([cotes](tolerances-cotes-limites.md)) et la géométrie ([ISO 1101](tolerancement-geometrique-iso-1101.md)), l'état de surface descend à la plus petite échelle du plan. Ra est la valeur moyenne d'une fonction, calculée par une [intégrale](../fil-1-linearite/integrales.md) ; Rq est l'[écart type](../fil-4-statistiques/statistiques-descriptives.md) du profil, exactement comme pour une série de mesures.

La rugosité gêne aussi la mesure : une bille de palpeur de MMT de quelques millimètres « survole » les creux et ne voit que les sommets. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) en tiendra compte dans le choix du palpeur et du nombre de points.

# Exemple travaillé

**La portée de roulement de l'arbre.** Sur l'arbre Ø 50 g6 du fil rouge, la portée qui reçoit la bague intérieure du roulement porte le symbole √ Ra 0,8 sur le plan. On la contrôle au rugosimètre.

**Étape 1, pourquoi 0,8 µm.** Une portée tournée à Ra 3,2 µm garde des pics qui s'écrasent au montage et pendant le rodage. Sur un arbre tourné, le diamètre utile peut perdre 2 à 4 µm, soit un quart de la tolérance g6 de 16 µm.

Une portée polie à Ra 0,1 coûterait beaucoup plus cher sans gain pour un roulement. Ra 0,8 est le compromis, obtenu par **rectification**.

**Étape 2, les conditions de mesure.** Pour un Ra attendu entre 0,1 et 2 µm, la norme fixe la longueur de base $\lambda_c = 0{,}8$ mm, et la longueur d'évaluation :

$$L = 5 \times 0{,}8 = 4 \text{ mm}$$

**Étape 3, Ra.** Le rugosimètre calcule l'intégrale sur les 4 mm et affiche $R_a = 0{,}74$ µm. Comme $0{,}74 \leq 0{,}8$, la portée est conforme.

**Étape 4, Rz pour vérifier.** Il affiche aussi $R_z = 4{,}1$ µm :

:::: calcul Rapport Rz / Ra de la portée
- [3] On compare les deux paramètres par leur quotient :

  $$\frac{R_z}{R_a}$$

- [4] On garde Rz avant arrondi : $R_z = 20{,}6 / 5 = 4{,}12$ µm.
- [2] On remplace par les valeurs :

  $$\frac{R_z}{R_a} = \frac{4{,}12}{0{,}74}$$

- [4] La division donne 5,56…, que l'on arrondit au dixième.
- [1] Résultat :

  $$\frac{R_z}{R_a} \approx 5{,}6$$

::::

Le rapport est dans la plage habituelle de 4 à 7 : pas de pic isolé. Si l'on avait trouvé $R_z = 20$ µm avec le même Ra, une rayure ou une bavure aurait échappé à Ra.

![Exemple : profil relevé sur la portée de roulement, 4 mm en 5 sections de 0,8 mm ; Ra = 0,74 µm, sous la limite 0,8 µm ; Rz = 4,1 µm, soit 5,6 fois Ra : pas de pic isolé](img/rug-graphe-ex.svg)

**Sur le graphe.**

- **Profil bleu.** Il oscille autour de la ligne moyenne, entre −2,8 et +2,4 µm.
- **Tirets gris.** Ils marquent les 5 sections de 0,8 mm.
- **Aires coloriées.** Entre le profil et la ligne moyenne, elles donnent Ra.
- **Interprétation.** Aucune pointe ne sort nettement des autres : le rapport Rz / Ra le confirme.

# Pièges classiques

> **Piège classique** : croire que Ra mesure la profondeur des sillons. Ra est une moyenne : une ondulation douce et une surface lisse marquée de rares pointes profondes peuvent avoir le même Ra. Pour voir les extrêmes, on regarde Rz ou le profil lui-même.

> **Piège n°2** : comparer deux Ra mesurés dans des conditions différentes. Le rugosimètre filtre les grandes ondulations avec la longueur de base $\lambda_c$ ; changer $\lambda_c$ ou la longueur d'évaluation change le Ra affiché. Un Ra n'a de sens qu'avec ses conditions de mesure.

> **Piège n°3** : exiger une surface très fine « par sécurité ». Ra 0,1 partout au lieu de Ra 0,8 impose un polissage coûteux, et une surface trop lisse retient mal l'huile : elle peut gripper. L'état de surface se choisit pour la fonction, comme une tolérance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un profil en dents de scie

Un profil a la forme d'une dent de scie régulière : crêtes à +6 µm, creux à −6 µm, droites entre les deux, une période de 0,2 mm. Calculer Ra et Rz.

**Solution**

$R_a = 3$ µm et $R_z = 12$ µm, soit $R_z = 4 R_a$, dans la plage habituelle.

::: demonstration

**Données.** Profil triangulaire de crêtes à +6 µm et de creux à −6 µm, période 0,2 mm.

**Raisonnement.** Démonstration directe : on calcule l'intégrale de $|y|$ sur un motif qui se répète, puis on lit Rz.

Par symétrie, la ligne moyenne est $y = 0$. Sur un quart de période, de 0 à 0,05 mm, $|y|$ monte en ligne droite de 0 à 6 µm. L'intégrale est l'aire d'un triangle :

$$\int_0^{0{,}05} |y| \, \mathrm{d}x = \frac{0{,}05 \times 6}{2} = 0{,}15$$

Le profil répète ce triangle sur chaque quart de période, donc la moyenne sur tout le profil est la moyenne sur un quart :

$$R_a = \frac{0{,}15}{0{,}05} = 3 \text{ µm}$$

Chaque section contient une crête à +6 et un creux à −6 :

$$R_z = 6 + 6 = 12 \text{ µm}$$

**Conclusion.** $R_a = 3$ µm, la moitié de la crête, et $R_z = 12$ µm.

:::

```python run
N = 100_000
periode, crete = 0.2, 6.0
y = []
for i in range(N):
    x = (i / N) % periode / periode          # position dans la période, de 0 à 1
    y.append(crete * (1 - 4 * abs(x - 0.5)))  # dent de scie de −6 à +6
ra = sum(abs(v) for v in y) / N
print(f"Ra = {ra:.2f} µm")
print(f"Rz = {max(y) - min(y):.1f} µm")
```

![Exercice 1 : profil triangulaire de crêtes à +6 µm et de creux à −6 µm ; les écarts au profil moyen forment des triangles ; leur hauteur moyenne vaut la moitié de la crête : Ra = 3 µm ; Rz = 6 + 6 = 12 µm](img/rug-graphe-ex1.svg)

**Sur le graphe.**

- **Triangles coloriés.** Entre la dent de scie et la ligne moyenne, leur hauteur moyenne vaut 3 µm, la moitié de la crête.
- **Tirets violets.** Ils sont à ± 3 µm : c'est Ra.
- **Flèche orange.** Elle couvre toute la hauteur, de −6 à +6 µm : c'est Rz.
- **Interprétation.** Pour un profil triangulaire, Ra vaut exactement la moitié de la crête.

## Exercice 2 — Même Ra, surfaces différentes

Deux profils ont le même Ra de 1 µm. Le profil A est une sinusoïde d'amplitude $\pi/2 \approx 1{,}57$ µm et de période 1 mm. Le profil B est lisse sur 95 % de sa longueur, avec une pointe triangulaire de 21 µm de haut, large de 0,05 mm, chaque millimètre.

Calculer Rq et Rz pour chacun. Quel profil est le plus dangereux pour un joint ?

**Solution**

Pour A, $R_q \approx 1{,}11$ µm et $R_z \approx 3{,}1$ µm ; pour B, $R_q \approx 2{,}66$ µm et $R_z = 21$ µm, sept fois plus. Les carrés de Rq donnent tout leur poids aux pointes, comme l'écart type voit les valeurs extrêmes qu'une moyenne écrase.

Le profil B est le plus dangereux : ses pointes usent la lèvre d'un joint et amorcent des fissures de fatigue. Ra seul ne les aurait pas montrées.

::: demonstration Le profil sinusoïdal A

**Données.** $y(x) = a \sin\left(\dfrac{2\pi x}{p}\right)$ avec $a = \pi / 2$ µm et $p = 1$ mm.

**Raisonnement.** Démonstration directe par le calcul intégral sur une demi-période, où $y \geq 0$.

Sur une demi-période, la valeur moyenne de $|y|$ est l'intégrale divisée par $p / 2$ :

$$R_a = \frac{2}{p} \int_0^{p/2} a \sin\left(\frac{2\pi x}{p}\right) \mathrm{d}x$$

Une primitive de $\sin\left(\frac{2\pi x}{p}\right)$ est $-\frac{p}{2\pi} \cos\left(\frac{2\pi x}{p}\right)$ :

$$R_a = \frac{2a}{p} \times \frac{p}{2\pi} \left[ -\cos\left(\frac{2\pi x}{p}\right) \right]_0^{p/2}$$

Le crochet vaut $-\cos \pi + \cos 0 = 2$ :

$$R_a = \frac{2a}{p} \times \frac{p}{2\pi} \times 2 = \frac{2a}{\pi}$$

Avec $a = \pi / 2$, on retrouve le Ra annoncé :

$$R_a = \frac{2}{\pi} \times \frac{\pi}{2} = 1 \text{ µm}$$

La moyenne de $\sin^2$ sur une période vaut $\frac{1}{2}$, donc :

$$R_q = \frac{a}{\sqrt{2}} = \frac{\pi / 2}{\sqrt{2}} \approx 1{,}11 \text{ µm}$$

La crête est à $+a$ et le creux à $-a$ :

$$R_z = 2a = \pi \approx 3{,}1 \text{ µm}$$

**Conclusion.** Pour le profil A, $R_a = 1$ µm, $R_q \approx 1{,}11$ µm et $R_z = \pi \approx 3{,}1$ µm ; le programme confirme ces valeurs et donne $R_q \approx 2{,}66$ µm et $R_z = 21$ µm pour B.

:::

```python run
import math

N = 200_000


def parametres(y):
    m = sum(y) / len(y)                 # ligne moyenne
    e = [v - m for v in y]
    ra = sum(abs(v) for v in e) / len(e)
    rq = math.sqrt(sum(v * v for v in e) / len(e))
    rz = max(e) - min(e)                # même hauteur dans chaque section
    return round(ra, 2), round(rq, 2), round(rz, 1)


A = [math.pi / 2 * math.sin(2 * math.pi * i / N) for i in range(N)]
B = []
for i in range(N):
    x = i / N
    B.append(21 * (1 - abs(x - 0.5) / 0.025) if abs(x - 0.5) < 0.025 else 0.0)

print("A : Ra, Rq, Rz =", parametres(A))
print("B : Ra, Rq, Rz =", parametres(B))
```

![Exercice 2 : deux profils de même Ra = 1 µm ; A, une sinusoïde d'amplitude 1,57 µm : Rq = 1,11 µm, Rz = 3,1 µm ; B, une surface lisse à 95 % avec une pointe de 21 µm par millimètre : Rq = 2,66 µm, Rz = 21 µm](img/rug-graphe-ex2.svg)

**Sur le graphe.**

- **Échelle.** Les deux profils sont dessinés à la même échelle.
- **Sinusoïde bleue.** Elle reste sous 2 µm.
- **Profil rouge.** Presque plat, il monte à 21 µm à chaque pointe.
- **Interprétation.** Des trois paramètres affichés sous chaque profil, seul Ra est identique.

## Exercice 3 — Choisir la finition (exercice pivot : gamme d'usinage de l'arbre)

L'arbre du carter porte trois zones : la portée de roulement, Ra 0,8 exigé ; la portée du joint à lèvre, Ra 0,4 exigé ; le corps, sans exigence particulière. L'atelier dispose du tournage (Ra 2,5), du tournage fin (Ra 1,2), de la rectification (Ra 0,6) et de la superfinition (Ra 0,15).

1. Affecter le procédé le moins coûteux à chaque zone.
2. Le tournage fin peut-il suffire pour la portée du joint ?

![Exercice 3 : l'arbre du carter et ses trois zones ; la portée de roulement exige Ra 0,8 µm, la portée du joint à lèvre Ra 0,4 µm, le corps de l'arbre n'a pas d'exigence particulière (Ra 3,2 µm par défaut)](img/rug-arbre.svg)

**Solution**

1. On rectifie la portée de roulement ; on rectifie puis on superfinit la portée du joint ; le tournage suffit pour le corps.
2. Non : le tournage fin donne un Ra trois fois trop grand. Le contrôle ne « rattrape » pas un état de surface : c'est la gamme d'usinage qui doit prévoir le bon procédé. La portée du joint est la plus chère de l'arbre, car elle demande deux opérations de finition.

::: demonstration

**Données.** Limites : 0,8 µm (roulement), 0,4 µm (joint), 3,2 µm par défaut (corps). Procédés, du moins fin au plus fin : 2,5 ; 1,2 ; 0,6 ; 0,15 µm.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque zone, on cherche le procédé le moins fin dont le Ra passe sous la limite.

Cas de la portée de roulement. Le tournage fin ne passe pas, la rectification passe :

$$1{,}2 > 0{,}8 \qquad 0{,}6 \leq 0{,}8$$

Cas de la portée du joint. La rectification ne passe pas, seule la superfinition passe :

$$0{,}6 > 0{,}4 \qquad 0{,}15 \leq 0{,}4$$

Cas du corps. Le tournage passe déjà :

$$2{,}5 \leq 3{,}2$$

Pour la question 2, on compare le tournage fin à la limite du joint :

$$\frac{1{,}2}{0{,}4} = 3$$

**Conclusion.** Rectification pour le roulement, superfinition pour le joint, tournage pour le corps ; le tournage fin donne un Ra trois fois trop grand pour le joint.

:::

```python run
procedes = [("tournage", 2.5), ("tournage fin", 1.2),
            ("rectification", 0.6), ("superfinition", 0.15)]
zones = {"portée de roulement": 0.8, "portée du joint": 0.4, "corps": 3.2}
for zone, limite in zones.items():
    choix = next(nom for nom, ra in procedes if ra <= limite)
    print(f"{zone} (Ra ≤ {limite}) : {choix}")
print(f"tournage fin / limite du joint = {1.2 / 0.4:.0f}")
```

![Exercice 3 : Ra obtenu par chaque procédé de l'atelier (tournage 2,5 ; tournage fin 1,2 ; rectification 0,6 ; superfinition 0,15 µm) face aux exigences : la portée de roulement (Ra ≤ 0,8) accepte la rectification et la superfinition ; la portée de joint (Ra ≤ 0,4) n'accepte que la superfinition](img/rug-graphe-ex3.svg)

**Sur le graphe.**

- **Tirets verticaux.** Ce sont les limites des deux portées, 0,4 et 0,8 µm.
- **Point vert.** La superfinition est à gauche des deux limites.
- **Point orange.** La rectification passe sous 0,8 mais pas sous 0,4.
- **Points rouges.** Les deux tournages restent à droite des deux limites.
- **Interprétation.** Chaque limite élimine des procédés : la plus sévère impose le plus coûteux.

# Ce qu'il faut retenir

- L'état de surface décrit le relief microscopique ; le rugosimètre en relève le profil, résumé par Ra et Rz.
- Ra est la valeur moyenne de $|y|$ sur la longueur d'évaluation, une intégrale.
  - $\boldsymbol{R_a = \dfrac{1}{L} \displaystyle\int_0^{L} |y(x)| \, \mathrm{d}x}$
- Rz moyenne les hauteurs pic + creux de 5 sections ; il vaut en général de 4 à 7 fois Ra.
  - $\boldsymbol{R_z = \dfrac{1}{5} \displaystyle\sum_{i=1}^{5} (Z_{p,i} + Z_{v,i})}$
- Un même Ra peut cacher des pointes : on vérifie Rz, ou Rq, l'écart type du profil.
- Le Ra exigé choisit le procédé de finition ; il se fixe pour la fonction, avec ses conditions de mesure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un symbole d'état de surface | √ Ra 0,8 : Ra maximal en µm | Exemple travaillé |
| Calculer Ra | $\frac{1}{L} \int_0^L \lvert y \rvert \, \mathrm{d}x$ | Les formules |
| Calculer Rz | moyenne des 5 hauteurs pic + creux | Les formules |
| Détecter des pics isolés | comparer Rz (ou Rq) à Ra | Exercice 2 |
| Fixer les conditions de mesure | $\lambda_c = 0{,}8$ mm, $L = 4$ mm pour Ra de 0,1 à 2 µm | Exemple travaillé |
| Choisir la finition | plage de Ra de chaque procédé | Exercice 3 |

# Ressources et liens

- [Vidéos : rugosité, paramètres Ra et Rz (YouTube)](https://www.youtube.com/results?search_query=rugosit%C3%A9+Ra+Rz+%C3%A9tat+de+surface)
- [Vidéos : mesure au rugosimètre (YouTube)](https://www.youtube.com/results?search_query=rugosim%C3%A8tre+mesure+%C3%A9tat+de+surface)
- [Wikipédia, rugosité](https://fr.wikipedia.org/wiki/Rugosit%C3%A9)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
