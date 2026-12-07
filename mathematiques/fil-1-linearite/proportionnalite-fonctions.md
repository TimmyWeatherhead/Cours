---
titre: De la proportionnalité aux fonctions : décrire une dépendance
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, proportionnalité, fonction affine, pourcentages, échelles, coût de série]
ordre: 1
resume: Le coefficient de proportionnalité est la première machine mathématique ; la fonction affine ajoute un coût fixe. Échelles de plans, évolutions successives en pourcentage, coûts de série et choix d'un procédé se lisent sur une droite.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Point de départ du fil** · **Sert à** : [fonctions de référence et second degré](fonctions-reference-second-degre.md) → [dérivation](derivation-vitesse.md) → [suites](suites-limites.md), [équations](../fil-5-algorithmique/equations-calcul-litteral.md) (fil 5), [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5), lecture de plans, chiffrage

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 10 du 5 mars 2026) · proportionnalité et fonctions : coefficient de proportionnalité, pourcentages, échelles, fonctions linéaires et affines (coefficient directeur, ordonnée à l'origine), résolution graphique d'équations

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

## Exercice 3 — Choisir un fournisseur pour une série (exercice pivot : industrialisation)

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

![Les deux droites de coût CA(n) = 2,4 n + 12 000 et CB(n) = 3,1 n + 4 000 pour n de 0 à 22 000 : elles se croisent en n ≈ 11 429 ; à 5000 pièces, B est en dessous (19 500 contre 24 000 €) ; à 20 000, A est en dessous (60 000 contre 66 000 €)](img/prop-graphe-ex3.svg)

**Sur le graphe.**

- **Droite de A.** Elle part plus haut (12 000 € de moule) mais monte moins vite, de coefficient directeur 2,40.
- **Droite de B.** Elle part plus bas mais monte plus vite, de coefficient directeur 3,10.
- **Intersection.** Au point d'abscisse $n \approx 11\,429$ : c'est la **résolution graphique** de $C_A(n) = C_B(n)$.
- **Interprétation.** À gauche, B est en dessous : bon choix pour les petites séries. À droite, A passe en dessous et l'écart grandit de $3{,}10 - 2{,}40 = 0{,}70$ € par pièce.

**Choisir un procédé, c'est comparer deux droites : la part fixe pèse sur les petites séries, le coût unitaire sur les grandes.**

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
| Calculer un prix de revient | $\frac{C(n)}{n}$ | Exemple travaillé, exercice 3 |
| Composer des pourcentages | multiplier les coefficients $1 + \frac{t}{100}$ | Exercice 2 |
| Comparer deux procédés | résoudre $C_A(n) = C_B(n)$, lire le graphique | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Reconnaître une situation de proportionnalité](https://youtu.be/dz5hBWSaWPc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer une situation de proportionnalité](https://youtu.be/FhqOfIHSs-8)
- [YouTube — proportionnalité, 3ème, cours et exemples](https://www.youtube.com/results?search_query=proportionnalit%C3%A9+3%C3%A8me+cours)
- [YouTube — fonctions affines, 3ème](https://www.youtube.com/results?search_query=fonction+affine+3%C3%A8me+cours)
- [YouTube — pourcentages et coefficients multiplicateurs](https://www.youtube.com/results?search_query=coefficient+multiplicateur+pourcentages+%C3%A9volutions+successives)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
