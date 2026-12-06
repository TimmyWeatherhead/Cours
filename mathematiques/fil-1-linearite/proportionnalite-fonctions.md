---
titre: De la proportionnalité aux fonctions : décrire une dépendance
niveau: debutant
classe: 3ème
tags: [3eme, proportionnalité, fonction affine, pourcentages, échelles, coût de série]
ordre: 1
resume: Le coefficient de proportionnalité est la première machine mathématique ; la fonction affine ajoute un coût fixe. Échelles de plans, pourcentages composés, coûts de série et choix d'un procédé se lisent sur une droite.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Point de départ du fil** · **Sert à** : [fonctions de référence et second degré](fonctions-reference-second-degre.md) → [dérivation](derivation-vitesse.md) → [suites](suites-limites.md), [équations](../fil-5-algorithmique/equations-calcul-litteral.md) (fil 5), [moindres carrés](../fil-5-algorithmique/moindres-carres.md) (fil 5), lecture de plans, chiffrage

# Ce que la notion représente

## Une grandeur qui en suit une autre

Sur un plan à l'échelle 1:2,5, chaque longueur réelle est **divisée par 2,5**, c'est-à-dire multipliée par 0,4. Une pièce de 100 mm mesure 40 mm sur le plan, une pièce de 200 mm en mesure 80. Quand la longueur réelle double, la longueur sur le plan double aussi : les deux grandeurs sont **proportionnelles**.

Le nombre par lequel on multiplie, ici 0,4, est le **coefficient de proportionnalité** $k$. Il suffit de le connaître pour passer de l'une à l'autre dans les deux sens : du réel au plan, on multiplie par $k$ ; du plan au réel, on divise par $k$.

## Le graphe d'une proportionnalité est une droite qui passe par l'origine

Si on place les couples (réel ; plan) dans un repère, tous les points sont **alignés sur une droite qui passe par l'origine** : une pièce de longueur nulle a une longueur nulle sur le plan. La pente de cette droite est le coefficient $k$ : quand on avance de 1 mm réel, on monte de 0,4 mm sur le plan.

![1. Le tableau de proportionnalité à l'échelle 1:2,5 : 100, 200, 240 mm réels donnent 40, 80, 96 mm sur le plan. 2. Les points sont alignés sur la droite y = 0,4 x qui passe par l'origine ; la pente se lit sur un triangle : avancer de 100, monter de 40](img/prop-droite.svg)

## Une fonction, c'est une machine plus générale

Tout n'est pas proportionnel. Produire un lot de pièces coûte une somme **fixe** (régler la machine, monter l'outillage), plus une somme **par pièce** (matière, temps machine). Pour $n$ pièces à 8 € l'unité, avec 1500 € de réglage :

$$C(n) = 8n + 1500$$

Doubler le nombre de pièces ne double pas le coût, à cause des 1500 € fixes. Ce n'est plus une proportionnalité, mais c'est encore une règle qui, à chaque $n$, associe **un seul** coût : c'est une **fonction**. Celle-ci est **affine** : son graphe est encore une droite, mais elle ne passe plus par l'origine.

![1. La droite C(n) = 8n + 1500 coupe l'axe vertical à 1500 € (le coût fixe) ; sa pente se lit sur un triangle : 100 pièces de plus coûtent 800 € de plus. 2. La droite 8n, parallèle, passe par l'origine : c'est la partie proportionnelle](img/prop-affine.svg)

## Les pourcentages sont des multiplications

Augmenter un prix de 8 %, c'est le multiplier par

$$1 + \frac{8}{100} = 1{,}08$$

Le baisser de 10 %, c'est le multiplier par 0,9. Un pourcentage est donc un coefficient de proportionnalité déguisé, et deux hausses successives se **multiplient** : $1{,}08 \times 1{,}08 = 1{,}1664$, soit +16,64 % et non +16 %.

```mermaid
flowchart TB
    X["Grandeur x<br/>longueur, quantité"] --> K["× k<br/>proportionnalité"]
    X --> A["× a, puis + b<br/>fonction affine"]
    K --> D["Droite par<br/>l'origine"]
    A --> E["Droite qui coupe<br/>l'axe en b"]
    K --> P["Pourcentages,<br/>échelles"]
```

> **À retenir** : une proportionnalité multiplie toujours par le même nombre $k$ ; son graphe est une droite **qui passe par l'origine**. Une fonction affine ajoute un terme fixe $b$ ; son graphe est une droite **qui coupe l'axe en $b$**. Dans les deux cas, la pente dit ce que coûte une unité de plus.

# Les formules

## La proportionnalité

$$y = k\,x$$

On trouve $k$ en divisant une valeur de $y$ par la valeur de $x$ correspondante : $k = \frac{y}{x}$. Ce quotient est le même pour toutes les colonnes d'un tableau de proportionnalité.

**Ce que cela représente.** Panneau 1 du premier dessin : dans le tableau, chaque longueur sur le plan est 0,4 fois la longueur réelle

$$\frac{40}{100} = \frac{80}{200} = \frac{96}{240} = 0{,}4$$

Panneau 2 : les points sont alignés sur une droite issue de l'origine, et le triangle de pente montre qu'avancer de 100 mm fait monter de 40 mm.

## La fonction affine

$$f(x) = a\,x + b$$

$a$ est le **coefficient directeur** (la pente), $b$ l'**ordonnée à l'origine** (la valeur de $f$ en $x = 0$). Si $b = 0$, on retrouve la proportionnalité, qu'on appelle aussi fonction **linéaire**. On calcule la pente à partir de deux points de la droite :

$$a = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

**Ce que cela représente.** Sur le dessin du coût, la droite coupe l'axe vertical à 1500 € : c'est $b$, ce qu'on paie avant de produire la première pièce. Le triangle de pente montre que 100 pièces de plus coûtent $8 \times 100 = 800$ € de plus : c'est $a = 8$ €/pièce. La droite $8n$ du panneau 2 est parallèle (même pente), mais passe par l'origine : c'est la seule partie proportionnelle du coût.

## Pourcentages et coefficients multiplicateurs

Une évolution de $t\,\%$ revient à multiplier par

$$c = 1 + \frac{t}{100}$$

avec $t$ négatif pour une baisse. Des évolutions successives se composent en **multipliant** les coefficients :

$$c_{\text{total}} = c_1 \times c_2 \times c_3$$

**Ce que cela représente.** On part de 100. Une hausse de 8 % mène à 108, une deuxième à $108 \times 1{,}08 = 116{,}64$ : la deuxième hausse s'applique sur un prix **déjà augmenté**, d'où les 0,64 de plus que les 116 qu'on obtiendrait en additionnant (dessin). Chaque marche est proportionnelle à la hauteur où l'on est déjà.

![Deux hausses de 8 % à partir de 100 : 108 puis 116,64, comparées à l'addition fautive 108 puis 116 ; l'écart de 0,64 vient de ce que la deuxième hausse porte sur 108](img/prop-pourcentages.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $k$ | coefficient de proportionnalité | échelle 1:2,5, $k = 0{,}4$ |
| $a$ | pente : ce que coûte une unité de plus | 8 € par pièce |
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

C'est le **premier maillon du fil 1**. Toute la suite suppose qu'on sait écrire une grandeur **en fonction** d'une autre. Les [fonctions de référence](fonctions-reference-second-degre.md) ajoutent des courbes qui ne sont plus des droites ; la [dérivation](derivation-vitesse.md) généralise la pente $a$ à ces courbes, en mesurant une pente **locale** ; les pourcentages composés mènent aux [suites géométriques](suites-limites.md).

Le fil 5 part du même endroit : retrouver $n$ à partir d'un coût, c'est [remonter une formule](../fil-5-algorithmique/equations-calcul-litteral.md), et ajuster une droite à des mesures, ce sont les [moindres carrés](../fil-5-algorithmique/moindres-carres.md).

# Exemple travaillé

**Le coût d'un lot de pièces.** Le coût de production de $n$ pièces est $C(n) = 8n + 1500$, en euros.

**Étape 1, reconnaître la fonction.** C'est une fonction affine, avec $a = 8$ (coût par pièce, en €/pièce) et $b = 1500$ (coût fixe de réglage, en €).

**Étape 2, calculer un coût.** Pour 100 pièces :

$$C(100) = 8 \times 100 + 1500 = 2300 \text{ €}$$

**Étape 3, retrouver une quantité.** Pour quel nombre de pièces le coût vaut-il 7900 € ? On résout :

$$8n + 1500 = 7900$$

$$n = \frac{7900 - 1500}{8} = 800 \text{ pièces}$$

**Étape 4, le coût moyen par pièce.** On divise le coût total par le nombre de pièces :

$$p(n) = \frac{C(n)}{n} = 8 + \frac{1500}{n}$$

Pour 100 pièces, $p(100) = 8 + 15 = 23$ € ; pour 800 pièces, $p(800) = 8 + 1{,}875 = 9{,}875$ €.

![1. La droite C(n) = 8n + 1500 pour n de 0 à 1000, avec les points (100 ; 2300) et (800 ; 7900). 2. Le coût moyen p(n) = 8 + 1500/n, qui descend de 23 € (n = 100) à 9,875 € (n = 800) et se rapproche de 8 €](img/prop-graphe-ex.svg)

**Sur le graphe.** Panneau 1 : le coût total est une droite qui monte régulièrement, de 8 € par pièce. On y lit les deux calculs : 2300 € pour 100 pièces, et 800 pièces pour 7900 €. Panneau 2 : le coût moyen n'est **pas** une droite. Il descend vite, puis de plus en plus lentement, vers 8 € : les 1500 € fixes sont partagés entre de plus en plus de pièces. C'est l'**effet de série**.

**Étape 5, interpréter.** Produire par petits lots coûte cher à la pièce. Au-delà de quelques centaines de pièces, le coût moyen est presque le coût de la matière : c'est là qu'il faut chercher à gagner.

# Pièges classiques

> **Piège classique** : confondre linéaire et affine. $C(n) = 8n$ est proportionnel ; $C(n) = 8n + 1500$ ne l'est pas. Dire « deux fois plus de pièces, deux fois plus cher » est faux : 200 pièces coûtent 3100 €, pas $2 \times 2300 = 4600$ €. Le test : la droite passe-t-elle par l'origine ?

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

![Les droites plan = k × réel pour les échelles 1:2,5 (k = 0,4), 1:5 (k = 0,2) et 1:10 (k = 0,1), avec les points (240 ; 96), (240 ; 48) et (60 ; 6)](img/prop-graphe-ex1.svg)

**Sur le graphe.** Les trois échelles sont trois droites issues de l'origine, de pentes 0,4, 0,2 et 0,1. Plus l'échelle « réduit », plus la droite est couchée. On lit 96 mm et 48 mm pour la pièce de 240 mm, et on remonte la droite 1:10 depuis 6 mm sur le plan pour trouver 60 mm réels.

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

![Le prix de l'acier année par année : 1,20 ; 1,296 ; 1,400 ; 1,260 €/kg, comparé au calcul fautif par addition des pourcentages qui donnerait 1,272 €/kg](img/prop-graphe-ex2.svg)

**Sur le graphe.** Les barres bleues sont les vrais prix. Les deux hausses font des marches de plus en plus hautes (+0,096 puis +0,104), car chaque hausse porte sur un prix déjà augmenté ; la baisse de 10 % porte sur 1,400, ce qui la rend plus forte (−0,140). Le trait gris est le prix qu'on obtiendrait en additionnant les pourcentages, 1,272 €/kg : il est au-dessus du vrai prix final.

## Exercice 3 — Choisir un fournisseur pour une série (exercice pivot : industrialisation)

**Énoncé.** Une pièce plastique doit être injectée. Deux fournisseurs répondent :

- fournisseur A : moule à 12 000 €, puis 2,40 € par pièce ;
- fournisseur B : moule plus simple à 4 000 €, puis 3,10 € par pièce (cycle plus long).

![1. Les deux offres : A, moule 12 000 € et 2,40 € par pièce ; B, moule 4 000 € et 3,10 € par pièce. 2. Le coût de 5000 pièces décomposé en part fixe et part variable : A 12 000 + 12 000 = 24 000 € ; B 4 000 + 15 500 = 19 500 €](img/prop-injection.svg)

1. Écrire le coût total de chaque fournisseur en fonction du nombre $n$ de pièces.
2. Quel fournisseur choisir pour 5000 pièces ? Quel est alors le prix de revient d'une pièce ?
3. À partir de quelle quantité le fournisseur A devient-il le moins cher ? Quel choix pour une série de 20 000 pièces ?

**Solution**

1. **Deux fonctions affines.**

   $$C_A(n) = 2{,}4\,n + 12\,000 \qquad C_B(n) = 3{,}1\,n + 4\,000$$

2. **Pour 5000 pièces.**

   $$C_A(5000) = 24\,000 \text{ €} \qquad C_B(5000) = 19\,500 \text{ €}$$

   **B est moins cher.** Le prix de revient vaut

   $$\frac{19\,500}{5000} = 3{,}90\text{ €}$$

   par pièce (contre 4,80 € chez A).

3. **Le point de bascule.** A est moins cher quand $C_A(n) \le C_B(n)$ :

   $$2{,}4\,n + 12\,000 \le 3{,}1\,n + 4\,000$$

   $$8\,000 \le 0{,}7\,n$$

   $$n \ge \frac{8\,000}{0{,}7} \approx 11\,429$$

   À partir d'environ 11 429 pièces, le gros moule de A est rentabilisé. Pour 20 000 pièces : $C_A = 60\,000$ € contre $C_B = 66\,000$ € : **on choisit A**, qui fait économiser 6 000 €.

![Les deux droites de coût CA(n) = 2,4 n + 12 000 et CB(n) = 3,1 n + 4 000 pour n de 0 à 22 000 : elles se croisent en n ≈ 11 429 ; à 5000 pièces, B est en dessous (19 500 contre 24 000 €) ; à 20 000, A est en dessous (60 000 contre 66 000 €)](img/prop-graphe-ex3.svg)

**Sur le graphe.** La droite de A part plus haut (12 000 € de moule) mais monte moins vite (pente 2,40) ; celle de B part plus bas mais monte plus vite (pente 3,10). Elles se croisent en $n \approx 11\,429$. À gauche du croisement, B est en dessous : c'est le bon choix pour les petites séries. À droite, A passe en dessous et l'écart grandit de 0,70 € à chaque pièce.

**Choisir un procédé, c'est comparer deux droites : la part fixe pèse sur les petites séries, le coût unitaire sur les grandes.**

# Ce qu'il faut retenir

- Une proportionnalité multiplie toujours par le même nombre ; son graphe passe par l'origine :
  - $\boldsymbol{y = k\,x}$
- Une fonction affine ajoute une part fixe ; son graphe coupe l'axe en $b$ :
  - $\boldsymbol{f(x) = a\,x + b}$
  - $\boldsymbol{a = \dfrac{f(x_2) - f(x_1)}{x_2 - x_1}}$
- Les pourcentages se composent en multipliant :
  - $\boldsymbol{c = 1 + \dfrac{t}{100}}$
- Image mentale : la droite, sa pente (ce que coûte une unité de plus) et son point de départ sur l'axe (la part fixe).
- En GMP : échelles de plans, chiffrage, prix de revient, choix d'un procédé selon la taille de série.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer du réel au plan, et retour | $y = kx$ et $x = \frac{y}{k}$ | Exercice 1 |
| Écrire un coût de série | $C(n) = an + b$ | Exemple travaillé |
| Retrouver une quantité pour un coût | résoudre $an + b = c$ | Exemple travaillé |
| Calculer un prix de revient | $\frac{C(n)}{n}$ | Exemple travaillé, exercice 3 |
| Composer des pourcentages | multiplier les coefficients $1 + \frac{t}{100}$ | Exercice 2 |
| Comparer deux procédés | chercher où les deux droites se croisent | Exercice 3 |

# Ressources et liens

- [YouTube — proportionnalité, 3ème, cours et exemples](https://www.youtube.com/results?search_query=proportionnalit%C3%A9+3%C3%A8me+cours)
- [YouTube — fonctions affines, 3ème](https://www.youtube.com/results?search_query=fonction+affine+3%C3%A8me+cours)
- [YouTube — pourcentages et coefficients multiplicateurs](https://www.youtube.com/results?search_query=coefficient+multiplicateur+pourcentages+%C3%A9volutions+successives)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
