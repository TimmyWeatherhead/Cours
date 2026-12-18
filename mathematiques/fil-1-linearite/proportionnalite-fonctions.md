---
id: Timmy-MAT-LIN-PFON-001
titre: De la proportionnalité aux fonctions : décrire une dépendance
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, proportionnalité, fonction affine, pourcentages, échelles, coût de série]
ordre: 1
resume: Le coefficient de proportionnalité est la première machine mathématique ; la fonction affine ajoute un coût fixe. Échelles de plans, évolutions successives en pourcentage, coûts de série et choix d'un procédé se lisent sur une droite.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Point de départ du fil** · **Sert à** : [fonctions de référence et second degré](fonctions-reference-second-degre.md) → [dérivation](derivation-vitesse.md) → [suites](suites-limites.md), [équations](../fil-5-algorithmique/equations-calcul-litteral.md) (fil 5), [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5), lecture de plans, chiffrage

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · proportionnalité et fonctions : coefficient de proportionnalité, pourcentages, échelles, fonctions linéaires et affines (coefficient directeur, ordonnée à l'origine), résolution graphique d'équations

# Ce que la notion représente

## Une grandeur qui en suit une autre

Sur un plan à l'échelle 1:2,5, chaque longueur réelle est **divisée par 2,5**, c'est-à-dire multipliée par 0,4. Une pièce de 100 mm mesure 40 mm sur le plan, une pièce de 200 mm en mesure 80. Quand la longueur réelle double, la longueur sur le plan double aussi : les deux grandeurs sont **proportionnelles**.

Le nombre par lequel on multiplie, ici 0,4, est le **coefficient de proportionnalité** $k$. Il suffit de le connaître pour passer de l'une à l'autre dans les deux sens : du réel au plan, on multiplie par $k$ ; du plan au réel, on divise par $k$.

::: facile
Sur un plan, on dessine une pièce plus petite.
On multiplie chaque longueur par le même nombre : 0,4.
La pièce réelle double : la pièce du plan double aussi.
On dit que les 2 longueurs sont **proportionnelles**.
Le nombre 0,4 est le **coefficient de proportionnalité**.
:::

## Une situation de proportionnalité se représente par une droite qui passe par l'origine

Si on place les points (longueur réelle ; longueur sur le plan) dans un repère, tous les points sont **alignés sur une droite qui passe par l'origine du repère** : une pièce de longueur nulle a une longueur nulle sur le plan.

On reconnaît la **représentation graphique d'une fonction linéaire** $f : x \mapsto 0{,}4\,x$. Le coefficient $k$ se lit sur la droite : quand on avance de 1 mm réel, on monte de 0,4 mm sur le plan.

![1. Le tableau de proportionnalité à l'échelle 1:2,5 : 100, 200, 240 mm réels donnent 40, 80, 96 mm sur le plan. 2. Les points sont alignés sur la droite y = 0,4 x qui passe par l'origine ; la pente se lit sur un triangle : avancer de 100, monter de 40](img/prop-droite.svg)

::: facile
On place les points dans un repère.
Les points forment une **droite**.
Cette droite passe par l'**origine**, le point 0.
C'est la courbe d'une **fonction linéaire**.
:::

## Une fonction, c'est une machine plus générale

Tout n'est pas proportionnel. Produire un lot de pièces coûte une somme **fixe** (régler la machine, monter l'outillage), plus une somme **par pièce** (matière, temps machine). Pour $n$ pièces à 8 € l'unité, avec 1500 € de réglage :

$$C(n) = 8n + 1500$$

Doubler le nombre de pièces ne double pas le coût, à cause des 1500 € fixes : ce n'est plus une situation de proportionnalité.

C'est encore un procédé qui, à chaque nombre $n$, associe **un seul** nombre, le coût : c'est une **fonction**, et $C(n)$ est l'**image** de $n$. Cette fonction est **affine** : sa représentation graphique est encore une droite, mais elle ne passe plus par l'origine.

![1. La droite C(n) = 8n + 1500 coupe l'axe vertical à 1500 € (le coût fixe) ; sa pente se lit sur un triangle : 100 pièces de plus coûtent 800 € de plus. 2. La droite 8n, parallèle, passe par l'origine : c'est la partie proportionnelle](img/prop-affine.svg)

::: facile
Pour faire des pièces, on paie d'abord le réglage de la machine.
Ce réglage coûte 1500 €, une seule fois.
Ensuite, chaque pièce coûte 8 €.
Avec 2 fois plus de pièces, le coût fait moins que doubler.
Le coût est une **fonction affine** du nombre de pièces.
Sa courbe est une droite qui passe à côté de l'origine.
:::

## Les pourcentages sont des multiplications

Augmenter un prix de 8 %, c'est le multiplier par

$$1 + \frac{8}{100} = 1{,}08$$

Le baisser de 10 %, c'est le multiplier par 0,9. Ce nombre est le **coefficient multiplicateur** de l'évolution : appliquer un pourcentage, c'est appliquer une proportionnalité. Deux hausses successives se **multiplient** : $1{,}08 \times 1{,}08 = 1{,}1664$, soit +16,64 % et non +16 %.

```mermaid
flowchart TB
    X["Grandeur x<br/>longueur, quantité"] --> K["× k<br/>proportionnalité"]
    X --> A["× a, puis + b<br/>fonction affine"]
    K --> D["Droite par<br/>l'origine"]
    A --> E["Droite qui coupe<br/>l'axe en b"]
    K --> P["Pourcentages,<br/>échelles"]
```

> **À retenir** :
>
> - **Proportionnalité.** On multiplie toujours par le même nombre $k$ : droite **qui passe par l'origine**.
> - **Fonction affine.** On ajoute un terme fixe $b$ : droite **qui coupe l'axe des ordonnées en $b$**.
> - **Dans les deux cas.** Le coefficient directeur dit ce que coûte une unité de plus.

::: facile
Un prix monte de 8 %.
On multiplie le prix par 1,08.
Un prix baisse de 10 %.
On multiplie le prix par 0,9.
Ce nombre est le **coefficient multiplicateur**.
2 hausses de suite : on **multiplie** les 2 coefficients.
:::

# Les formules

## La proportionnalité

$$y = k\,x$$

On trouve $k$ en divisant une valeur de $y$ par la valeur de $x$ correspondante : $k = \frac{y}{x}$. Ce quotient est le même pour toutes les colonnes d'un tableau de proportionnalité.

**Ce que cela représente.**

- **Données.** Panneau 1 du premier dessin : le tableau des longueurs réelles et des longueurs sur le plan.
- **Méthode.** On calcule le quotient $k = \dfrac{y}{x}$ dans chaque colonne.
- **Résultat.** Le quotient est le même partout :

  $$\frac{40}{100} = \frac{80}{200} = \frac{96}{240} = 0{,}4$$

- **Interprétation.** Panneau 2 : les points sont alignés sur une droite issue de l'origine ; le triangle de pente montre qu'avancer de 100 mm fait monter de $0{,}4 \times 100 = 40$ mm.

## La fonction affine

$$f(x) = a\,x + b$$

$a$ est le **coefficient directeur** de la droite, $b$ son **ordonnée à l'origine** (l'image de 0 : $f(0) = b$). Si $b = 0$, on retrouve une situation de proportionnalité : la fonction $x \mapsto ax$ est une fonction **linéaire**. Les accroissements de $f(x)$ sont proportionnels aux accroissements de $x$ ; on calcule donc le coefficient directeur à partir de deux points de la droite :

$$a = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

**Ce que cela représente.**

- **Données.** Le dessin du coût $C(n) = 8n + 1500$.
- **Méthode.** On lit $b = C(0)$ sur l'axe des ordonnées et $a = \dfrac{\Delta C}{\Delta n}$ sur le triangle de pente.
- **Résultat.** $b = C(0) = 1500$ €, ce qu'on paie avant la première pièce ; 100 pièces de plus coûtent $8 \times 100 = 800$ € de plus, donc $a = 800 / 100 = 8$ €/pièce.
- **Interprétation.** La droite $8n$ du panneau 2 a la même pente mais passe par l'origine : c'est la seule partie proportionnelle du coût.

## Pourcentages et coefficients multiplicateurs

Une évolution de $t\,\%$ revient à multiplier par

$$c = 1 + \frac{t}{100}$$

avec $t$ négatif pour une baisse. Des évolutions successives se composent en **multipliant** les coefficients :

$$c_{\text{total}} = c_1 \times c_2 \times c_3$$

**Ce que cela représente.**

- **Données.** Un prix de 100 et deux hausses successives de 8 %, de coefficient $c = 1{,}08$.
- **Méthode.** On multiplie deux fois par $c = 1{,}08$, soit par $c^2 = 1{,}1664$ ; en additionnant les pourcentages, on ferait $100 \times 1{,}16$.
- **Résultat.** $100 \times 1{,}08 = 108$, puis $108 \times 1{,}08 = 116{,}64$, soit $116{,}64 - 116 = 0{,}64$ de plus que l'addition (dessin).
- **Interprétation.** La deuxième hausse s'applique sur un prix **déjà augmenté** : chaque marche est proportionnelle à la hauteur où l'on est déjà.

![Deux hausses de 8 % à partir de 100 : 108 puis 116,64, comparées à l'addition fautive 108 puis 116 ; l'écart de 0,64 vient de ce que la deuxième hausse porte sur 108](img/prop-pourcentages.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $k$ | coefficient de proportionnalité | échelle 1:2,5, $k = 0{,}4$ |
| $a$ | coefficient directeur : ce que coûte une unité de plus | 8 € par pièce |
| $b$ | ordonnée à l'origine : la part fixe | 1500 € de réglage |
| $c = 1 + \frac{t}{100}$ | coefficient multiplicateur | +8 % : $c = 1{,}08$ |
| $\frac{C(n)}{n}$ | coût moyen par pièce | prix de revient unitaire |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité,<br/>fonctions affines"] --> S["Second degré,<br/>fonctions de référence"]
    S --> D["Dérivation :<br/>pente locale"]
    P --> G["Pourcentages composés :<br/>suites géométriques"]
    P --> E["Équations<br/>(fil 5)"]
```

C'est le **premier maillon du fil 1**. Toute la suite suppose qu'on sait écrire une grandeur **en fonction** d'une autre. Les [fonctions de référence](fonctions-reference-second-degre.md) ajoutent des courbes qui ne sont plus des droites ; la [dérivation](derivation-vitesse.md) généralise le coefficient directeur $a$ à ces courbes, en mesurant une pente **locale** ; les pourcentages composés mènent aux [suites géométriques](suites-limites.md).

Le fil 5 part du même endroit : retrouver $n$ à partir d'un coût, c'est [remonter une formule](../fil-5-algorithmique/equations-calcul-litteral.md), et ajuster une droite à des mesures, ce sont les [moindres carrés](../fil-5-algorithmique/moindres-carres.md).

# Exemple travaillé

**Le coût d'un lot de pièces.** Le coût de production de $n$ pièces est $C(n) = 8n + 1500$, en euros.

**Étape 1, reconnaître la fonction.** C'est une fonction affine, avec $a = 8$ (coût par pièce, en €/pièce) et $b = 1500$ (coût fixe de réglage, en €).

**Étape 2, calculer un coût.** Pour 100 pièces :

$$C(100) = 8 \times 100 + 1500 = 2300 \text{ €}$$

**Étape 3, retrouver une quantité.** Pour quel nombre de pièces le coût vaut-il 7900 € ? On cherche l'**antécédent** de 7900 : on résout l'équation

$$8n + 1500 = 7900$$

$$n = \frac{7900 - 1500}{8} = 800 \text{ pièces}$$

**Étape 4, le coût moyen par pièce.** On divise le coût total par le nombre de pièces :

$$p(n) = \frac{C(n)}{n} = 8 + \frac{1500}{n}$$

Pour 100 pièces, $p(100) = 8 + 15 = 23$ € ; pour 800 pièces, $p(800) = 8 + 1{,}875 = 9{,}875$ €.

![1. La droite C(n) = 8n + 1500 pour n de 0 à 1000, avec les points (100 ; 2300) et (800 ; 7900). 2. Le coût moyen p(n) = 8 + 1500/n, qui descend de 23 € (n = 100) à 9,875 € (n = 800) et se rapproche de 8 €](img/prop-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Le coût total $C(n) = 8n + 1500$ est une droite qui monte de 8 € par pièce : $C(100) = 2300$ €, et $C(n) = 7900$ pour $n = 800$.
- **Panneau 2.** Le coût moyen $C(n)/n$ n'est **pas** une droite : il descend vite, puis de plus en plus lentement, vers 8 €.
- **Interprétation.** Les 1500 € fixes sont partagés entre de plus en plus de pièces : c'est l'**effet de série**.

**Étape 5, interpréter.** Produire par petits lots coûte cher à la pièce. Au-delà de quelques centaines de pièces, le coût moyen est presque le coût de la matière : c'est là qu'il faut chercher à gagner.

# Pièges classiques

> **Piège classique** : confondre fonction linéaire et fonction affine. $C(n) = 8n$ est proportionnel ; $C(n) = 8n + 1500$ ne l'est pas. Dire « deux fois plus de pièces, deux fois plus cher » est faux : 200 pièces coûtent 3100 €, pas $2 \times 2300 = 4600$ €. Le test : la droite passe-t-elle par l'origine du repère ?

> **Piège n°2** : appliquer une échelle dans le mauvais sens. À l'échelle 1:10, le plan est 10 fois **plus petit** que la réalité. Un trou de 6 mm sur le plan mesure $6 \times 10 = 60$ mm en vrai, et non $0{,}6$ mm.

> **Piège n°3** : additionner des pourcentages. +8 % puis +8 % font +16,64 %, pas +16 %. Et +8 %, +8 %, puis −10 % ne font pas +6 %, mais $1{,}08 \times 1{,}08 \times 0{,}9 \approx 1{,}0498$, soit +4,98 %. On multiplie toujours les coefficients.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Échelles de plans

**Difficulté : 1/5**

1. Une pièce de 240 mm est dessinée à l'échelle 1:2,5. Quelle est sa longueur sur le plan ? Et à l'échelle 1:5 ?
2. Sur un plan à l'échelle 1:10, un trou mesure 6 mm. Quel est son diamètre réel ?

**Solution**

1. **Du réel au plan, on multiplie par $k$.** Pour 1:2,5,

   $$k = \frac{1}{2{,}5} = 0{,}4$$

   pour 1:5, $k = 0{,}2$ :

   $$240 \times 0{,}4 = 96 \text{ mm} \qquad 240 \times 0{,}2 = 48 \text{ mm}$$

2. **Du plan au réel, on divise par $k$.** Pour 1:10, $k = 0{,}1$ :

   $$\frac{6}{0{,}1} = 60 \text{ mm}$$

   Vérification : $60 \times 0{,}1 = 6$ ✓.

::: demonstration

**Données.** Échelle 1:2,5 et 1:5 pour une pièce de 240 mm ; échelle 1:10 pour un trou de 6 mm sur le plan.

**On cherche.** Les longueurs sur le plan, puis le diamètre réel du trou.

**Raisonnement.** Démonstration directe : l'échelle donne le coefficient de proportionnalité, puis on multiplie ou on divise par ce coefficient.

**Étape 1.** À l'échelle $1:e$, la longueur sur le plan est proportionnelle à la longueur réelle, de coefficient $k = \dfrac{1}{e}$ :

$$k_{2{,}5} = \frac{1}{2{,}5} = 0{,}4 \qquad k_5 = \frac{1}{5} = 0{,}2 \qquad k_{10} = \frac{1}{10} = 0{,}1$$

**Étape 2.** Du réel au plan, on multiplie par $k$ :

$$240 \times 0{,}4 = 96 \qquad 240 \times 0{,}2 = 48$$

**Étape 3.** Du plan au réel, on divise par $k$ :

$$\frac{6}{0{,}1} = 60$$

**Conclusion.** La pièce mesure 96 mm sur le plan à l'échelle 1:2,5 et 48 mm à l'échelle 1:5 ; le trou mesure 60 mm en réalité.

:::

```python run
reel = 240
for e in (2.5, 5):
    k = 1 / e
    print(f"échelle 1:{e} : k = {k:.1f}, plan = {reel * k:.0f} mm")
k10 = 1 / 10
print(f"échelle 1:10 : trou réel = {6 / k10:.0f} mm, vérification {6 / k10 * k10:.0f} mm sur le plan")
```

![Les droites plan = k × réel pour les échelles 1:2,5 (k = 0,4), 1:5 (k = 0,2) et 1:10 (k = 0,1), avec les points (240 ; 96), (240 ; 48) et (60 ; 6)](img/prop-graphe-ex1.svg)

**Sur le graphe.**

- **Droites.** Les trois échelles sont trois droites issues de l'origine, de coefficients 0,4, 0,2 et 0,1 : plus l'échelle « réduit », plus la droite est couchée.
- **Lectures.** $0{,}4 \times 240 = 96$ mm et $0{,}2 \times 240 = 48$ mm pour la pièce de 240 mm.
- **Lecture à l'envers.** Sur la droite 1:10, 6 mm sur le plan donnent $6 / 0{,}1 = 60$ mm réels.
- **Interprétation.** Une échelle est une fonction linéaire : on la lit dans les deux sens.

## Exercice 2 — Évolution du prix de l'acier

**Difficulté : 2/5**

L'acier d'un atelier coûte 1,20 €/kg. Il augmente de 8 % une première année, de 8 % la deuxième, puis baisse de 10 % la troisième.

1. Calculer le prix après chaque année.
2. Quelle est l'évolution totale en pourcentage ?

**Solution**

1. **Multiplier par le coefficient de chaque année.**

   $$1{,}20 \times 1{,}08 = 1{,}296 \qquad 1{,}296 \times 1{,}08 \approx 1{,}400 \qquad 1{,}400 \times 0{,}9 \approx 1{,}260 \text{ €/kg}$$

2. **Coefficient total.**

   $$1{,}08 \times 1{,}08 \times 0{,}9 \approx 1{,}0498$$

   Le prix a augmenté d'environ **4,98 %** en trois ans, et non de $8 + 8 - 10 = 6\,\%$. Vérification : $1{,}20 \times 1{,}0498 \approx 1{,}260$ ✓.

::: demonstration

**Données.** Prix de départ 1,20 €/kg ; évolutions +8 %, +8 %, −10 %.

**On cherche.** Le prix après chaque année et l'évolution totale.

**Raisonnement.** Démonstration directe : chaque évolution donne un coefficient multiplicateur, et le coefficient global est leur produit.

**Étape 1.** Une évolution de $t\,\%$ correspond au coefficient multiplicateur $1 + \dfrac{t}{100}$ :

$$c_1 = c_2 = 1{,}08 \qquad c_3 = 1 - 0{,}10 = 0{,}9$$

**Étape 2.** On applique les coefficients l'un après l'autre :

$$1{,}20 \times 1{,}08 = 1{,}296 \qquad 1{,}296 \times 1{,}08 = 1{,}39968 \qquad 1{,}39968 \times 0{,}9 = 1{,}259712$$

**Étape 3.** Le coefficient multiplicateur global est le produit des coefficients :

$$c = 1{,}08 \times 1{,}08 \times 0{,}9 = 1{,}04976$$

Il correspond à une évolution de $(1{,}04976 - 1) \times 100 \approx 4{,}98\,\%$.

**Conclusion.** Le prix passe à 1,296 €, puis environ 1,400 € et 1,260 €/kg ; l'évolution totale est une hausse d'environ 4,98 %, et non de 6 %.

:::

```python run
prix = 1.20
for t in (8, 8, -10):
    prix *= 1 + t / 100
    print(f"évolution {t:+d} % : {prix:.4f} €/kg")
c = 1.08 * 1.08 * 0.9
print(f"coefficient global {c:.5f}, soit {100 * (c - 1):+.2f} %")
```

![Le prix de l'acier année par année : 1,20 ; 1,296 ; 1,400 ; 1,260 €/kg, comparé au calcul fautif par addition des pourcentages qui donnerait 1,272 €/kg](img/prop-graphe-ex2.svg)

**Sur le graphe.**

- **Barres bleues.** Les vrais prix : $1{,}200 \to 1{,}296 \to 1{,}400 \to 1{,}260$ €/kg.
- **Marches.** Les hausses font $+0{,}096$ puis $+0{,}104$, car chacune porte sur un prix déjà augmenté ; la baisse de 10 % porte sur 1,400, d'où $-0{,}140$.
- **Trait gris.** L'addition des pourcentages donnerait $1{,}200 \times 1{,}06 = 1{,}272$ €/kg, au-dessus du vrai prix final.
- **Interprétation.** Des pourcentages successifs se multiplient, ils ne s'additionnent pas.

## Exercice 3 — Masse des barres en stock

**Difficulté : 2/5**

Le magasin de l'atelier pèse des barres plates d'acier de même section :

| Longueur $L$ (m) | 0,5 | 1,2 | 2 | 3 |
|---|---|---|---|---|
| Masse $m$ (kg) | 3,1 | 7,44 | 12,4 | 18,6 |

1. Montrer que la masse est proportionnelle à la longueur et donner le coefficient de proportionnalité.
2. Quelle est la masse d'une barre de 4,5 m ?
3. Le palan du poste de sciage soulève au plus 50 kg. Quelle longueur de barre peut-il soulever au maximum ?

**Solution**

1. **On calcule le quotient $\dfrac{m}{L}$ de chaque colonne.**

   $$\frac{3{,}1}{0{,}5} = 6{,}2 \qquad \frac{7{,}44}{1{,}2} = 6{,}2 \qquad \frac{12{,}4}{2} = 6{,}2 \qquad \frac{18{,}6}{3} = 6{,}2$$

   Le quotient est toujours le même : la masse est proportionnelle à la longueur, de coefficient $k = 6{,}2$ kg par mètre.

2. **Du mètre au kilogramme, on multiplie par $k$.**

   $$m = 6{,}2 \times 4{,}5 = 27{,}9 \text{ kg}$$

3. **Du kilogramme au mètre, on divise par $k$.**

   $$L = \frac{50}{6{,}2} \approx 8{,}06 \text{ m}$$

   Le palan soulève une barre d'au plus 8 m environ. Vérification : $6{,}2 \times 8 = 49{,}6$ kg, sous la limite ✓.

::: demonstration

**Données.** Le tableau des longueurs et des masses ; la limite de 50 kg du palan.

**On cherche.** Le coefficient de proportionnalité, la masse d'une barre de 4,5 m et la longueur la plus grande que le palan soulève.

**Raisonnement.** Démonstration directe : un tableau est de proportionnalité quand tous les quotients $\dfrac{m}{L}$ sont égaux ; ce quotient est le coefficient $k$, puis $m = k\,L$ et $L = \dfrac{m}{k}$.

**Étape 1.** On calcule les quatre quotients :

$$\frac{3{,}1}{0{,}5} = \frac{7{,}44}{1{,}2} = \frac{12{,}4}{2} = \frac{18{,}6}{3} = 6{,}2$$

Ils sont égaux, donc $m = 6{,}2\,L$.

**Étape 2.** Pour $L = 4{,}5$ m :

$$m = 6{,}2 \times 4{,}5 = 27{,}9$$

**Étape 3.** Le palan supporte la barre tant que $6{,}2\,L \leqslant 50$, c'est-à-dire tant que

$$L \leqslant \frac{50}{6{,}2} \approx 8{,}06$$

**Conclusion.** La masse est proportionnelle à la longueur, de coefficient 6,2 kg/m ; une barre de 4,5 m pèse 27,9 kg ; le palan soulève une barre d'au plus 8,06 m environ.

:::

```python run
longueurs = [0.5, 1.2, 2, 3]
masses = [3.1, 7.44, 12.4, 18.6]
quotients = [round(m / L, 3) for L, m in zip(longueurs, masses)]
print("quotients m / L :", quotients)
k = quotients[0]
print(f"barre de 4,5 m : {k * 4.5:.1f} kg")
print(f"longueur maximale pour 50 kg : {50 / k:.2f} m")
```

![La droite m = 6,2 × L passe par l'origine et par les quatre points du tableau ; le point (4,5 ; 27,9) ; la limite de 50 kg du palan est atteinte pour L ≈ 8,06 m](img/prop-graphe-ex3.svg)

**Sur le graphe.**

- **Points bleus.** Les quatre colonnes du tableau sont alignées sur une droite qui passe par l'origine : c'est le signe de la proportionnalité.
- **Lecture.** Pour $L = 4{,}5$ m, la droite donne $m = 27{,}9$ kg.
- **Lecture à l'envers.** La ligne orange des 50 kg coupe la droite à l'abscisse $50 \div 6{,}2 \approx 8{,}06$ m.
- **Interprétation.** Connaître $k$ suffit pour passer de la longueur à la masse, et de la masse à la longueur.

## Exercice 4 — Retrouver un devis à partir de deux commandes

**Difficulté : 3/5**

Un sous-traitant usine des brides. Il a facturé 650 € pour une commande de 50 brides, puis 1 210 € pour 120 brides. Son prix suit une fonction affine $C(n) = a\,n + b$ du nombre $n$ de brides.

1. Calculer le coefficient directeur $a$. Que représente-t-il ?
2. Calculer l'ordonnée à l'origine $b$. Que représente-t-elle ?
3. Combien coûteront 200 brides ? Quel est alors le prix de revient d'une bride ?

**Solution**

1. **Le coefficient directeur est l'accroissement du coût divisé par l'accroissement du nombre de pièces.**

   $$a = \frac{1\,210 - 650}{120 - 50} = \frac{560}{70} = 8$$

   Chaque bride de plus coûte 8 € : c'est le coût par pièce.

2. **On remplace dans une des deux commandes.** Avec $C(50) = 650$ :

   $$8 \times 50 + b = 650 \qquad \text{donc} \qquad b = 650 - 400 = 250$$

   Les 250 € sont les frais fixes de la commande (réglage de la machine, programme), payés même pour une seule bride. Vérification : $C(120) = 960 + 250 = 1\,210$ ✓.

3. **On applique la fonction.**

   $$C(200) = 8 \times 200 + 250 = 1\,850 \text{ €}$$

   Le prix de revient d'une bride vaut

   $$\frac{1\,850}{200} = 9{,}25 \text{ €}$$

   contre $650 \div 50 = 13$ € pour la première commande : les frais fixes se partagent sur plus de pièces.

::: demonstration

**Données.** $C(50) = 650$ et $C(120) = 1\,210$, avec $C(n) = a\,n + b$.

**On cherche.** Les nombres $a$ et $b$, puis $C(200)$ et le prix d'une bride.

**Raisonnement.** Démonstration directe : on soustrait les deux égalités pour éliminer $b$, puis on remplace $a$ dans l'une d'elles.

**Étape 1.** On écrit les deux commandes :

$$50\,a + b = 650 \qquad 120\,a + b = 1\,210$$

**Étape 2.** On soustrait la première égalité de la seconde ; $b$ disparaît :

$$70\,a = 560 \qquad \text{donc} \qquad a = 8$$

**Étape 3.** On remplace $a$ par 8 dans la première égalité :

$$400 + b = 650 \qquad \text{donc} \qquad b = 250$$

**Étape 4.** On calcule $C(200) = 8 \times 200 + 250 = 1\,850$, puis le prix d'une bride :

$$\frac{1\,850}{200} = 9{,}25$$

**Conclusion.** $C(n) = 8\,n + 250$ : 8 € par bride et 250 € de frais fixes ; 200 brides coûtent 1 850 €, soit 9,25 € par bride.

:::

```python run
n1, c1 = 50, 650
n2, c2 = 120, 1210
a = (c2 - c1) / (n2 - n1)
b = c1 - a * n1
print(f"a = {a:.0f} € par bride, b = {b:.0f} € de frais fixes")
print(f"vérification : C(120) = {a * 120 + b:.0f} €")
c200 = a * 200 + b
print(f"C(200) = {c200:.0f} €, soit {c200 / 200:.2f} € par bride")
```

![La droite C(n) = 8 n + 250 passe par (50 ; 650) et (120 ; 1 210), coupe l'axe vertical en 250 € et passe par (200 ; 1 850)](img/prop-graphe-ex4.svg)

**Sur le graphe.**

- **Deux points.** Les deux commandes, (50 ; 650) et (120 ; 1 210), suffisent à tracer la droite.
- **Pente.** Entre les deux points, on avance de 70 brides et on monte de 560 € : 8 € par bride.
- **Ordonnée à l'origine.** La droite coupe l'axe vertical en 250 € : ce sont les frais fixes.
- **Interprétation.** Le point (200 ; 1 850) se lit sur le prolongement de la droite, tant que le tarif ne change pas.

## Exercice 5 — Remise, puis TVA

**Difficulté : 3/5**

Un fournisseur d'outils accorde une remise de 15 % sur son prix catalogue hors taxe. Après remise, une fraise carbure coûte 51 € hors taxe.

1. Quel était le prix catalogue de la fraise ?
2. On ajoute ensuite la TVA de 20 %. Quel est le prix payé toutes taxes comprises ?
3. Un collègue affirme : « −15 % puis +20 %, cela fait +5 % sur le prix catalogue. » A-t-il raison ?

**Solution**

1. **On divise par le coefficient de la remise.** Une baisse de 15 % multiplie le prix par 0,85 :

   $$\text{prix catalogue} = \frac{51}{0{,}85} = 60 \text{ €}$$

   Vérification : $60 \times 0{,}85 = 51$ ✓.

2. **On multiplie par le coefficient de la TVA.**

   $$51 \times 1{,}2 = 61{,}20 \text{ €}$$

3. **On multiplie les coefficients.**

   $$0{,}85 \times 1{,}2 = 1{,}02$$

   Le prix final vaut 1,02 fois le prix catalogue : la hausse est de **2 %**, et non de 5 %. Vérification : $60 \times 1{,}02 = 61{,}20$ ✓.

::: demonstration

**Données.** Remise de 15 %, prix après remise 51 €, TVA de 20 %.

**On cherche.** Le prix catalogue, le prix toutes taxes comprises et l'évolution totale.

**Raisonnement.** Démonstration directe : une évolution de $t\,\%$ multiplie par $1 + \dfrac{t}{100}$ ; on divise par ce coefficient pour revenir en arrière, et les coefficients successifs se multiplient.

**Étape 1.** Le coefficient de la remise est $1 - 0{,}15 = 0{,}85$. Si $x$ est le prix catalogue :

$$0{,}85\,x = 51 \qquad \text{donc} \qquad x = \frac{51}{0{,}85} = 60$$

**Étape 2.** Le coefficient de la TVA est $1 + 0{,}20 = 1{,}2$ :

$$51 \times 1{,}2 = 61{,}2$$

**Étape 3.** Le coefficient global est le produit des deux coefficients :

$$0{,}85 \times 1{,}2 = 1{,}02$$

il correspond à une hausse de $(1{,}02 - 1) \times 100 = 2\,\%$.

**Conclusion.** Le prix catalogue était de 60 € ; le prix payé est de 61,20 € ; l'évolution totale est de +2 %, le collègue se trompe.

:::

```python run
apres_remise = 51
catalogue = apres_remise / 0.85
ttc = apres_remise * 1.2
print(f"prix catalogue : {catalogue:.2f} €")
print(f"prix TTC : {ttc:.2f} €")
c = 0.85 * 1.2
print(f"coefficient global {c:.2f}, soit {100 * (c - 1):+.0f} %")
```

![Les droites y = 0,85 x (après remise) et y = 1,02 x (prix TTC) comparées à y = x ; pour un prix catalogue de 60 €, on lit 51 € après remise et 61,20 € TTC](img/prop-graphe-ex5.svg)

**Sur le graphe.**

- **Droite bleue.** Le prix après remise, $y = 0{,}85\,x$ : elle passe par (60 ; 51).
- **Lecture à l'envers.** Partir de 51 € sur l'axe vertical et rejoindre la droite bleue ramène au prix catalogue de 60 €.
- **Droite violette.** Le prix toutes taxes comprises, $y = 1{,}02\,x$, presque confondue avec $y = x$ : on ne paie que 2 % de plus que le prix catalogue.
- **Interprétation.** Une remise puis une hausse se composent en multipliant leurs coefficients.

## Exercice 6 — Choisir un fournisseur pour une série

**Difficulté : 4/5**

**Énoncé.** Une pièce plastique doit être injectée. Deux fournisseurs répondent :

- fournisseur A : moule à 12 000 €, puis 2,40 € par pièce ;
- fournisseur B : moule plus simple à 4 000 €, puis 3,10 € par pièce (cycle plus long).

![1. Les deux offres : A, moule 12 000 € et 2,40 € par pièce ; B, moule 4 000 € et 3,10 € par pièce. 2. Le coût de 5000 pièces décomposé en part fixe et part variable : A 12 000 + 12 000 = 24 000 € ; B 4 000 + 15 500 = 19 500 €](img/prop-injection.svg)

1. Écrire le coût total de chaque fournisseur en fonction du nombre $n$ de pièces.
2. Quel fournisseur choisir pour 5000 pièces ? Quel est alors le prix de revient d'une pièce ?
3. Pour quelle quantité les deux offres coûtent-elles le même prix ? À partir de quelle quantité le fournisseur A devient-il le moins cher ? Quel choix pour une série de 20 000 pièces ?

**Solution**

1. **Deux fonctions affines.**

   $$C_A(n) = 2{,}4\,n + 12\,000 \qquad C_B(n) = 3{,}1\,n + 4\,000$$

2. **Pour 5000 pièces.**

   $$C_A(5000) = 24\,000 \text{ €} \qquad C_B(5000) = 19\,500 \text{ €}$$

   **B est moins cher.** Le prix de revient vaut

   $$\frac{19\,500}{5000} = 3{,}90\text{ €}$$

   par pièce (contre 4,80 € chez A).

3. **Le point de bascule.** Les deux coûts sont égaux quand $C_A(n) = C_B(n)$ :

   $$2{,}4\,n + 12\,000 = 3{,}1\,n + 4\,000$$

   $$8\,000 = 0{,}7\,n$$

   $$n = \frac{8\,000}{0{,}7} \approx 11\,428{,}6$$

   Sur le graphe, la droite de A passe sous celle de B à droite de ce point : à partir de **11 429 pièces**, le gros moule de A est rentabilisé. Pour 20 000 pièces : $C_A = 60\,000$ € contre $C_B = 66\,000$ € : **on choisit A**, qui fait économiser 6 000 €.

::: demonstration

**Données.** A : 12 000 € fixes et 2,40 € par pièce ; B : 4 000 € fixes et 3,10 € par pièce.

**On cherche.** Les deux fonctions de coût, le choix pour 5000 pièces, la quantité d'égalité et le choix pour 20 000 pièces.

**Raisonnement.** Démonstration directe : on écrit les deux fonctions affines, puis on résout l'équation d'égalité et on compare les coefficients directeurs.

**Étape 1.** Chaque coût est une part fixe plus une part proportionnelle au nombre $n$ de pièces :

$$C_A(n) = 2{,}4\,n + 12\,000 \qquad C_B(n) = 3{,}1\,n + 4\,000$$

**Étape 2.** Pour $n = 5000$ :

$$C_A(5000) = 12\,000 + 12\,000 = 24\,000 \qquad C_B(5000) = 15\,500 + 4\,000 = 19\,500$$

et le prix de revient chez B vaut $19\,500 \div 5000 = 3{,}90$ €.

**Étape 3.** On résout $C_A(n) = C_B(n)$. On soustrait $2{,}4\,n$ et $4\,000$ aux deux membres :

$$8\,000 = 0{,}7\,n \qquad \text{donc} \qquad n = \frac{8\,000}{0{,}7} \approx 11\,428{,}6$$

**Étape 4.** Le coefficient directeur de A (2,4) est plus petit que celui de B (3,1) : au-delà du point d'égalité, la droite de A est en dessous. Pour $n = 20\,000$ :

$$C_A(20\,000) = 60\,000 \qquad C_B(20\,000) = 66\,000$$

**Conclusion.** Pour 5000 pièces, on choisit B (19 500 €, soit 3,90 € par pièce) ; A devient moins cher à partir de 11 429 pièces, et pour 20 000 pièces on choisit A, qui fait économiser 6 000 €.

:::

```python run
def CA(n): return 2.4 * n + 12_000
def CB(n): return 3.1 * n + 4_000
print("5000 pièces :", CA(5000), "€ (A) contre", CB(5000), "€ (B) ; prix de revient B :", CB(5000) / 5000, "€")
n0 = 8_000 / 0.7
print(f"égalité pour n = {n0:.1f}")
premier = next(n for n in range(1, 30_000) if CA(n) < CB(n))
print("A moins cher à partir de", premier, "pièces")
print("20 000 pièces :", CA(20_000), "€ (A) contre", CB(20_000), "€ (B)")
```

![Les deux droites de coût CA(n) = 2,4 n + 12 000 et CB(n) = 3,1 n + 4 000 pour n de 0 à 22 000 : elles se croisent en n ≈ 11 429 ; à 5000 pièces, B est en dessous (19 500 contre 24 000 €) ; à 20 000, A est en dessous (60 000 contre 66 000 €)](img/prop-graphe-ex6.svg)

**Sur le graphe.**

- **Droite de A.** Elle part plus haut (12 000 € de moule) mais monte moins vite, de coefficient directeur 2,40.
- **Droite de B.** Elle part plus bas mais monte plus vite, de coefficient directeur 3,10.
- **Intersection.** Au point d'abscisse $n \approx 11\,429$ : c'est la **résolution graphique** de $C_A(n) = C_B(n)$.
- **Interprétation.** À gauche, B est en dessous : bon choix pour les petites séries. À droite, A passe en dessous et l'écart grandit de $3{,}10 - 2{,}40 = 0{,}70$ € par pièce.

**Choisir un procédé, c'est comparer deux droites : la part fixe pèse sur les petites séries, le coût unitaire sur les grandes.**

## Exercice 7 — Goussets découpés au laser (exercice pivot : chiffrage d'une découpe)

**Difficulté : 5/5**

Un gousset est un renfort en forme de triangle rectangle, soudé dans l'angle d'un bâti. Sur le plan à l'échelle 1:5, les côtés de son angle droit mesurent $AB = 60$ mm et $AC = 80$ mm. L'atelier découpe les goussets au laser, qui suit tout le contour du triangle.

![1. Le gousset sur le plan à l'échelle 1:5 : triangle rectangle en A, AB = 60 mm, AC = 80 mm, hypoténuse BC à trouver. 2. Les deux offres : laser de l'atelier, 15 € de mise en route par série et 0,90 € par mètre découpé ; sous-traitant, 1,50 € par gousset sans frais fixes](img/prop-gousset.svg)

1. Calculer les longueurs réelles de $AB$ et $AC$.
2. Calculer la longueur réelle de l'hypoténuse $BC$, puis la longueur de découpe d'un gousset, en mètres.
3. Écrire le coût $L(n)$ de la découpe laser d'une série de $n$ goussets, puis le coût $S(n)$ chez le sous-traitant.
4. À partir de combien de goussets la découpe laser est-elle la moins chère ? Que choisir pour une série de 100 goussets ?

**Rappel.** Dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés : dans le triangle $ABC$ rectangle en $A$, $BC^2 = AB^2 + AC^2$ (théorème de Pythagore, voir le cours [Pythagore et contrôle d'équerre](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md)).

**Solution**

1. **Du plan au réel, on divise par $k = 0{,}2$ (échelle 1:5).**

   $$AB = \frac{60}{0{,}2} = 300 \text{ mm} \qquad AC = \frac{80}{0{,}2} = 400 \text{ mm}$$

2. **Pythagore donne l'hypoténuse.**

   $$BC^2 = 300^2 + 400^2 = 90\,000 + 160\,000 = 250\,000$$

   $$BC = \sqrt{250\,000} = 500 \text{ mm}$$

   La découpe suit le contour : $300 + 400 + 500 = 1\,200$ mm, soit **1,2 m** par gousset.

3. **Deux fonctions.** Le laser coûte $0{,}90 \times 1{,}2 = 1{,}08$ € par gousset, plus 15 € par série :

   $$L(n) = 1{,}08\,n + 15 \qquad S(n) = 1{,}5\,n$$

   $L$ est affine, $S$ est linéaire.

4. **On résout $L(n) < S(n)$.**

   $$1{,}08\,n + 15 < 1{,}5\,n$$

   $$15 < 0{,}42\,n$$

   $$n > \frac{15}{0{,}42} \approx 35{,}7$$

   Le laser est moins cher **à partir de 36 goussets**. Pour 100 goussets : $L(100) = 123$ € contre $S(100) = 150$ € : **on découpe au laser**, et on économise 27 €.

::: demonstration

**Données.** Plan à l'échelle 1:5 ; $AB = 60$ mm et $AC = 80$ mm sur le plan ; triangle rectangle en $A$ ; laser à 15 € par série et 0,90 € par mètre ; sous-traitant à 1,50 € par gousset.

**On cherche.** Les côtés réels, la longueur de découpe, les fonctions de coût et la quantité à partir de laquelle le laser est le moins cher.

**Raisonnement.** Démonstration directe en trois temps : l'échelle donne les côtés réels, le théorème de Pythagore donne l'hypoténuse, puis on compare une fonction affine et une fonction linéaire en résolvant une inéquation.

**Étape 1.** À l'échelle 1:5, le coefficient vaut $k = 0{,}2$ ; du plan au réel on divise par $k$ :

$$AB = \frac{60}{0{,}2} = 300 \qquad AC = \frac{80}{0{,}2} = 400$$

**Étape 2.** Le triangle est rectangle en $A$, donc d'après le théorème de Pythagore :

$$BC^2 = AB^2 + AC^2 = 90\,000 + 160\,000 = 250\,000$$

$BC$ est une longueur, donc positive : $BC = 500$ mm. Le contour mesure $300 + 400 + 500 = 1\,200$ mm, soit 1,2 m.

**Étape 3.** Un gousset coûte $0{,}90 \times 1{,}2 = 1{,}08$ € de découpe, et la série 15 € de mise en route :

$$L(n) = 1{,}08\,n + 15 \qquad S(n) = 1{,}5\,n$$

**Étape 4.** On résout $L(n) < S(n)$. On soustrait $1{,}08\,n$ aux deux membres, puis on divise par $0{,}42$, qui est positif, donc le sens de l'inégalité ne change pas :

$$15 < 0{,}42\,n \qquad \text{donc} \qquad n > \frac{15}{0{,}42} \approx 35{,}7$$

$n$ est un nombre entier, donc le laser est moins cher dès $n = 36$.

**Étape 5.** Pour $n = 100$ :

$$L(100) = 108 + 15 = 123 \qquad S(100) = 150$$

**Conclusion.** Un gousset réel mesure 300 mm sur 400 mm, avec une hypoténuse de 500 mm et 1,2 m de découpe ; le laser coûte $L(n) = 1{,}08\,n + 15$ et devient moins cher que le sous-traitant à partir de 36 goussets ; pour 100 goussets, on choisit le laser (123 € contre 150 €).

:::

```python run
import math
k = 1 / 5
ab, ac = 60 / k, 80 / k
bc = math.sqrt(ab ** 2 + ac ** 2)
contour = (ab + ac + bc) / 1000
print(f"AB = {ab:.0f} mm, AC = {ac:.0f} mm, BC = {bc:.0f} mm, contour = {contour:.1f} m")
def laser(n):
    return 0.90 * contour * n + 15


def sous_traitant(n):
    return 1.5 * n


premier = next(n for n in range(1, 200) if laser(n) < sous_traitant(n))
print(f"égalité pour n = {15 / (1.5 - 0.90 * contour):.1f} ; laser moins cher dès {premier} goussets")
print(f"100 goussets : laser {laser(100):.0f} €, sous-traitant {sous_traitant(100):.0f} €")
```

![Les droites L(n) = 1,08 n + 15 (laser) et S(n) = 1,5 n (sous-traitant) se croisent en n ≈ 35,7 ; à 100 goussets, le laser coûte 123 € et le sous-traitant 150 €](img/prop-graphe-ex7.svg)

**Sur le graphe.**

- **Droite orange.** Le sous-traitant, $S(n) = 1{,}5\,n$ : une droite qui passe par l'origine, car il n'a pas de frais fixes.
- **Droite bleue.** Le laser part de 15 € (la mise en route), mais monte moins vite : 1,08 € par gousset.
- **Croisement.** Les deux droites se coupent en $n \approx 35{,}7$ : c'est la résolution graphique de $L(n) = S(n)$.
- **Interprétation.** À droite du croisement, la droite du laser est en dessous : à 100 goussets, l'écart vaut $150 - 123 = 27$ €.

**Chiffrer une pièce, c'est enchaîner les outils : l'échelle donne les cotes, Pythagore la longueur de découpe, et deux droites le bon fournisseur.**

# Ce qu'il faut retenir

- Une situation de proportionnalité multiplie toujours par le même nombre ; sa représentation graphique passe par l'origine :
  - $\boldsymbol{y = k\,x}$
- Une fonction affine ajoute une part fixe ; sa droite coupe l'axe des ordonnées en $b$ :
  - $\boldsymbol{f(x) = a\,x + b}$
  - $\boldsymbol{a = \dfrac{f(x_2) - f(x_1)}{x_2 - x_1}}$
- Des évolutions successives se composent en multipliant les coefficients multiplicateurs :
  - $\boldsymbol{c = 1 + \dfrac{t}{100}}$
- Image mentale : la droite, son coefficient directeur (ce que coûte une unité de plus) et son ordonnée à l'origine (la part fixe).
- En GMP : échelles de plans, chiffrage, prix de revient, choix d'un procédé selon la taille de série.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer du réel au plan, et retour | $y = kx$ et $x = \frac{y}{k}$ | Exercice 1 |
| Écrire un coût de série | $C(n) = an + b$ | Exemple travaillé |
| Retrouver une quantité pour un coût | résoudre $an + b = c$ | Exemple travaillé |
| Calculer un prix de revient | $\frac{C(n)}{n}$ | Exemple travaillé, exercices 4 et 6 |
| Composer des pourcentages | multiplier les coefficients $1 + \frac{t}{100}$ | Exercice 2 |
| Reconnaître la proportionnalité | quotients $\frac{y}{x}$ tous égaux | Exercice 3 |
| Retrouver une fonction affine | $a = \frac{y_2 - y_1}{x_2 - x_1}$, puis $b = y_1 - a\,x_1$ | Exercice 4 |
| Revenir avant une remise | diviser par le coefficient $1 - \frac{t}{100}$ | Exercice 5 |
| Comparer deux procédés | résoudre $C_A(n) = C_B(n)$, lire le graphique | Exercices 6 et 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Reconnaître une situation de proportionnalité](https://youtu.be/dz5hBWSaWPc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer une situation de proportionnalité](https://youtu.be/FhqOfIHSs-8)
- [YouTube — proportionnalité, 3ème, cours et exemples](https://www.youtube.com/results?search_query=proportionnalit%C3%A9+3%C3%A8me+cours)
- [YouTube — fonctions affines, 3ème](https://www.youtube.com/results?search_query=fonction+affine+3%C3%A8me+cours)
- [YouTube — pourcentages et coefficients multiplicateurs](https://www.youtube.com/results?search_query=coefficient+multiplicateur+pourcentages+%C3%A9volutions+successives)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
