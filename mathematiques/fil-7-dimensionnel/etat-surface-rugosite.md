---
titre: État de surface et rugosité : Ra, Rz et ce qu'ils changent
niveau: avance
classe: BAC+2
tags: [but-gmp, état de surface, rugosité, Ra, Rz, Rq, rugosimètre, procédé]
ordre: 7
resume: Vue de très près, une surface usinée est un relief de sillons et de creux. Le rugosimètre en relève le profil, que l'on résume par Ra, la hauteur moyenne des écarts, et Rz, la hauteur des pics et des creux. Ces paramètres décident du frottement, de l'étanchéité et de la durée de vie, et ils imposent le procédé de finition.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [intégrales](../fil-1-linearite/integrales.md) (fil 1) · [écart-type](../fil-4-statistiques/statistiques-descriptives.md) (fil 4) · **Sert à** : [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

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

Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface. Il enregistre la hauteur $y$ du relief en fonction de la position $x$ : c'est le **profil**. On ne garde pas toute la courbe : on la résume par des paramètres, surtout **Ra** et **Rz**, que le plan impose avec un symbole en forme de racine carrée.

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
| Rq | moyenne quadratique des écarts, l'écart-type du profil | 0,91 µm |

> **À retenir** : Ra est une moyenne, il lisse les extrêmes ; Rz mesure les pics et les creux. Deux profils de même Ra peuvent avoir des Rz très différents : Ra seul ne suffit pas à décrire une surface.

![Du relief au profil : 1. la portée d'un arbre semble lisse ; à la loupe, le palpeur du rugosimètre suit une ligne de la surface. 2. Le profil relevé y(x), en micromètres, sur 4 mm ; les écarts au profil moyen sont coloriés ; Ra est la hauteur moyenne de ces écarts, ici 0,74 µm](img/rug-profil.svg)

# Les formules

## Ra, une moyenne d'aire

On place la ligne moyenne en $y = 0$. Sur la longueur d'évaluation $L$, Ra est la valeur moyenne de $|y|$, calculée par une [intégrale](../fil-1-linearite/integrales.md) :

$$R_a = \frac{1}{L} \int_0^{L} |y(x)| \, \mathrm{d}x$$

**Ce que cela représente.** Les aires coloriées entre le profil et la ligne moyenne, au-dessus comme en dessous, sont mises bout à bout. Ra est la hauteur du rectangle de longueur $L$ qui aurait la même aire. Sans la valeur absolue, les aires au-dessus et en dessous s'annuleraient, et l'on trouverait toujours 0 : c'est la définition même de la ligne moyenne.

## Rq, l'écart-type du profil

Si l'on prend la moyenne des carrés au lieu des valeurs absolues, on obtient Rq, qui est l'[écart-type](../fil-4-statistiques/statistiques-descriptives.md) des hauteurs du profil :

$$R_q = \sqrt{\frac{1}{L} \int_0^{L} y(x)^2 \, \mathrm{d}x}$$

**Ce que cela représente.** Les carrés donnent plus de poids aux grands écarts : un pic de 10 µm pèse 100 fois plus qu'un écart de 1 µm dans Rq, mais seulement 10 fois plus dans Ra. Rq est toujours au moins égal à Ra ; pour un profil d'usinage courant, il vaut environ 1,25 Ra.

## Rz, la hauteur pic + creux

On découpe la longueur d'évaluation en 5 sections. Dans chaque section $i$, on additionne la hauteur $Z_{p,i}$ du plus haut pic et la profondeur $Z_{v,i}$ du plus profond creux, mesurées depuis la ligne moyenne. Rz est la moyenne de ces 5 hauteurs :

$$R_z = \frac{1}{5} \sum_{i=1}^{5} \left( Z_{p,i} + Z_{v,i} \right)$$

**Ce que cela représente.** Sur le profil de l'exemple, les 5 hauteurs valent 3,8 ; 4,8 ; 3,5 ; 4,6 et 3,9 µm. Leur moyenne donne $R_z \approx 4{,}1$ µm. Pour des surfaces usinées courantes, Rz vaut de 4 à 7 fois Ra ; un rapport bien plus grand signale des pics ou des rayures isolés.

![Rz sur 5 sections de 0,8 mm : dans chaque section, on additionne le plus haut pic et le plus profond creux, mesurés depuis la ligne moyenne ; Rz est la moyenne des 5 hauteurs, ici 4,1 µm, pour un Ra de 0,74 µm](img/rug-rz.svg)

## Chaque procédé a sa plage de Ra

**Ce que cela représente.** L'échelle est logarithmique : chaque graduation double la précédente, comme les valeurs normalisées de Ra (0,1 ; 0,2 ; 0,4 ; 0,8 ; 1,6 ; 3,2 ; 6,3 µm). Le tournage courant donne de 1,6 à 6,3 µm ; la rectification de 0,2 à 0,8 µm ; le rodage et le polissage descendent sous 0,2 µm. Exiger un Ra, c'est donc choisir le procédé de finition.

![Ordres de grandeur de Ra selon le procédé, sur une échelle logarithmique : rodage et polissage 0,05 à 0,2 µm ; rectification 0,2 à 0,8 µm ; tournage et fraisage fins 0,8 à 1,6 µm ; électroérosion 1,6 à 4 µm ; tournage et fraisage 1,6 à 6,3 µm](img/rug-procedes.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $y(x)$ | hauteur du profil à la position $x$ | en µm, $x$ en mm |
| $L$ | longueur d'évaluation | 4 mm, soit 5 × 0,8 mm |
| $\lambda_c$ | longueur de base (filtre) | 0,8 mm |
| $R_a$ | moyenne des $\lvert y \rvert$ | 0,74 µm |
| $R_q$ | moyenne quadratique, écart-type du profil | 0,91 µm |
| $Z_{p,i}$, $Z_{v,i}$ | plus haut pic, plus profond creux de la section $i$ | 2,1 et 1,7 µm (section 1) |
| $R_z$ | moyenne des 5 hauteurs pic + creux | 4,1 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Tolérancement<br/>ISO 1101 (Tle)"] --> R["État de surface :<br/>Ra, Rz (BUT)"]
    I["Intégrale,<br/>valeur moyenne (fil 1)"] --> R
    E["Moyenne,<br/>écart-type (fil 4)"] --> R
    R --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Après la taille ([cotes](tolerances-cotes-limites.md)) et la géométrie ([ISO 1101](tolerancement-geometrique-iso-1101.md)), l'état de surface descend à la plus petite échelle du plan. Ra est la valeur moyenne d'une fonction, calculée par une [intégrale](../fil-1-linearite/integrales.md) ; Rq est l'[écart-type](../fil-4-statistiques/statistiques-descriptives.md) du profil, exactement comme pour une série de mesures.

La rugosité gêne aussi la mesure : une bille de palpeur de MMT de quelques millimètres « survole » les creux et ne voit que les sommets. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) en tiendra compte dans le choix du palpeur et du nombre de points.

# Exemple travaillé

**La portée de roulement de l'arbre.** Sur l'arbre Ø 50 g6 du fil rouge, la portée qui reçoit la bague intérieure du roulement porte le symbole √ Ra 0,8 sur le plan. On la contrôle au rugosimètre.

**Étape 1, pourquoi 0,8 µm.** Une portée tournée à Ra 3,2 µm garde des pics qui s'écrasent au montage et pendant le rodage : sur un arbre tourné, le diamètre utile peut perdre 2 à 4 µm, soit un quart de la tolérance g6 de 16 µm. Une portée polie à Ra 0,1 coûterait beaucoup plus cher sans gain pour un roulement. Ra 0,8 est le compromis, obtenu par **rectification**.

**Étape 2, les conditions de mesure.** Pour un Ra attendu entre 0,1 et 2 µm, la norme fixe la longueur de base $\lambda_c = 0{,}8$ mm, et la longueur d'évaluation :

$$L = 5 \times 0{,}8 = 4 \text{ mm}$$

**Étape 3, Ra.** Le rugosimètre calcule l'intégrale sur les 4 mm et affiche $R_a = 0{,}74$ µm. Comme $0{,}74 \leq 0{,}8$, la portée est conforme.

**Étape 4, Rz pour vérifier.** Il affiche aussi $R_z = 4{,}1$ µm :

$$\frac{R_z}{R_a} = \frac{4{,}1}{0{,}74} \approx 5{,}6$$

Le rapport est dans la plage habituelle de 4 à 7 : pas de pic isolé. Si l'on avait trouvé $R_z = 20$ µm avec le même Ra, une rayure ou une bavure aurait échappé à Ra.

![Exemple : profil relevé sur la portée de roulement, 4 mm en 5 sections de 0,8 mm ; Ra = 0,74 µm, sous la limite 0,8 µm ; Rz = 4,1 µm, soit 5,6 fois Ra : pas de pic isolé](img/rug-graphe-ex.svg)

**Sur le graphe.** Le profil bleu oscille autour de la ligne moyenne, entre −2,8 et +2,4 µm. Les tirets gris marquent les 5 sections de 0,8 mm. Les aires coloriées entre le profil et la ligne moyenne donnent Ra ; aucune pointe ne sort nettement des autres.

# Pièges classiques

> **Piège classique** : croire que Ra mesure la profondeur des sillons. Ra est une moyenne : une ondulation douce et une surface lisse marquée de rares pointes profondes peuvent avoir le même Ra. Pour voir les extrêmes, on regarde Rz ou le profil lui-même.

> **Piège n°2** : comparer deux Ra mesurés dans des conditions différentes. Le rugosimètre filtre les grandes ondulations avec la longueur de base $\lambda_c$ ; changer $\lambda_c$ ou la longueur d'évaluation change le Ra affiché. Un Ra n'a de sens qu'avec ses conditions de mesure.

> **Piège n°3** : exiger une surface très fine « par sécurité ». Ra 0,1 partout au lieu de Ra 0,8 impose un polissage coûteux, et une surface trop lisse retient mal l'huile : elle peut gripper. L'état de surface se choisit pour la fonction, comme une tolérance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un profil en dents de scie

Un profil a la forme d'une dent de scie régulière : crêtes à +6 µm, creux à −6 µm, droites entre les deux, une période de 0,2 mm. Calculer Ra et Rz.

**Solution**

La ligne moyenne est $y = 0$, par symétrie. Sur un quart de période, de 0 à 0,05 mm, $|y|$ monte en ligne droite de 0 à 6 µm. L'aire sous ce segment est celle d'un triangle :

$$\int_0^{0{,}05} |y| \, \mathrm{d}x = \frac{0{,}05 \times 6}{2} = 0{,}15$$

Le profil répète ce même triangle sur chaque quart de période, donc la moyenne sur tout le profil est la moyenne sur un quart :

$$R_a = \frac{0{,}15}{0{,}05} = 3 \text{ µm}$$

Chaque section contient une crête à +6 et un creux à −6 :

$$R_z = 6 + 6 = 12 \text{ µm}$$

Ici $R_z = 4 R_a$, dans la plage habituelle.

![Exercice 1 : profil triangulaire de crêtes à +6 µm et de creux à −6 µm ; les écarts au profil moyen forment des triangles ; leur hauteur moyenne vaut la moitié de la crête : Ra = 3 µm ; Rz = 6 + 6 = 12 µm](img/rug-graphe-ex1.svg)

**Sur le graphe.** Les triangles coloriés entre la dent de scie et la ligne moyenne ont une hauteur moyenne de 3 µm, la moitié de la crête : ce sont les tirets violets à ± 3. La flèche orange couvre toute la hauteur, de −6 à +6 µm.

## Exercice 2 — Même Ra, surfaces différentes

Deux profils ont le même Ra de 1 µm. Le profil A est une sinusoïde d'amplitude $\pi/2 \approx 1{,}57$ µm et de période 1 mm. Le profil B est lisse sur 95 % de sa longueur, avec une pointe triangulaire de 21 µm de haut, large de 0,05 mm, chaque millimètre. Calculer Rq et Rz pour chacun. Quel profil est le plus dangereux pour un joint ?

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

**Solution**

Le programme affiche $(1{,}0 \,; 1{,}11 \,; 3{,}1)$ pour A et $(1{,}0 \,; 2{,}66 \,; 21{,}0)$ pour B. Pour A, le calcul exact le confirme : une sinusoïde d'amplitude $a$ a pour valeur moyenne de $|y|$ le nombre $2a / \pi$, et pour écart-type $a / \sqrt{2}$ :

$$R_a = \frac{2}{\pi} \times \frac{\pi}{2} = 1 \text{ µm}$$

$$R_q = \frac{\pi / 2}{\sqrt{2}} \approx 1{,}11 \text{ µm}$$

$$R_z = 2 \times \frac{\pi}{2} = \pi \approx 3{,}1 \text{ µm}$$

Pour B, Rq vaut 2,66 µm : les carrés donnent tout leur poids aux pointes, comme l'écart-type voit les valeurs extrêmes qu'une moyenne écrase. Rz vaut 21 µm, sept fois plus que pour A. Le profil B est le plus dangereux : ses pointes usent la lèvre d'un joint et amorcent des fissures de fatigue. Ra seul ne les aurait pas montrées.

![Exercice 2 : deux profils de même Ra = 1 µm ; A, une sinusoïde d'amplitude 1,57 µm : Rq = 1,11 µm, Rz = 3,1 µm ; B, une surface lisse à 95 % avec une pointe de 21 µm par millimètre : Rq = 2,66 µm, Rz = 21 µm](img/rug-graphe-ex2.svg)

**Sur le graphe.** Les deux profils sont dessinés à la même échelle. La sinusoïde bleue reste sous 2 µm ; le profil rouge est presque plat mais monte à 21 µm à chaque pointe. Les trois paramètres sous chaque profil montrent que seul Ra est identique.

## Exercice 3 — Choisir la finition (exercice pivot : gamme d'usinage de l'arbre)

L'arbre du carter porte trois zones : la portée de roulement, Ra 0,8 exigé ; la portée du joint à lèvre, Ra 0,4 exigé ; le corps, sans exigence particulière. L'atelier dispose du tournage (Ra 2,5), du tournage fin (Ra 1,2), de la rectification (Ra 0,6) et de la superfinition (Ra 0,15).

1. Affecter le procédé le moins coûteux à chaque zone.
2. Le tournage fin peut-il suffire pour la portée du joint ?

![Exercice 3 : l'arbre du carter et ses trois zones ; la portée de roulement exige Ra 0,8 µm, la portée du joint à lèvre Ra 0,4 µm, le corps de l'arbre n'a pas d'exigence particulière (Ra 3,2 µm par défaut)](img/rug-arbre.svg)

**Solution**

1. On cherche, pour chaque zone, le procédé le moins fin qui passe sous la limite :

- portée de roulement : la rectification donne $0{,}6 \leq 0{,}8$ ; le tournage fin donne $1{,}2 > 0{,}8$. On rectifie.
- portée du joint : la rectification donne $0{,}6 > 0{,}4$ ; seule la superfinition donne $0{,}15 \leq 0{,}4$. On rectifie puis on superfinit.
- corps : le tournage suffit, avec Ra 2,5.

2. Non : $1{,}2 > 0{,}4$, trois fois trop. Le contrôle ne « rattrape » pas un état de surface : c'est la gamme d'usinage qui doit prévoir le bon procédé. La portée du joint est la plus chère de l'arbre, car elle demande deux opérations de finition.

![Exercice 3 : Ra obtenu par chaque procédé de l'atelier (tournage 2,5 ; tournage fin 1,2 ; rectification 0,6 ; superfinition 0,15 µm) face aux exigences : la portée de roulement (Ra ≤ 0,8) accepte la rectification et la superfinition ; la portée de joint (Ra ≤ 0,4) n'accepte que la superfinition](img/rug-graphe-ex3.svg)

**Sur le graphe.** Les deux tirets verticaux sont les limites des portées. Le point vert de la superfinition est à gauche des deux limites ; le point orange de la rectification passe sous 0,8 mais pas sous 0,4 ; les points rouges du tournage restent à droite des deux.

# Ce qu'il faut retenir

- L'état de surface décrit le relief microscopique ; le rugosimètre en relève le profil, résumé par Ra et Rz.
- Ra est la valeur moyenne de $|y|$ sur la longueur d'évaluation, une intégrale.
  - $\boldsymbol{R_a = \dfrac{1}{L} \displaystyle\int_0^{L} |y(x)| \, \mathrm{d}x}$
- Rz moyenne les hauteurs pic + creux de 5 sections ; il vaut en général de 4 à 7 fois Ra.
  - $\boldsymbol{R_z = \dfrac{1}{5} \displaystyle\sum_{i=1}^{5} (Z_{p,i} + Z_{v,i})}$
- Un même Ra peut cacher des pointes : on vérifie Rz, ou Rq, l'écart-type du profil.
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
