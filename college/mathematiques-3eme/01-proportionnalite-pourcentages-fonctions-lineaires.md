---
id: Timmy-MAT-3EM-PPOU-001
titre: Proportionnalité, pourcentages et fonctions linéaires
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, proportionnalité, pourcentages, fonction linéaire, grandeurs SI, vitesse de coupe]
ordre: 1
resume: Deux grandeurs sont proportionnelles quand l'une se calcule à partir de l'autre par une seule multiplication : le coefficient k. Ce coefficient porte les unités du SI, comme la masse volumique en kg/m³ ou la vitesse en m/s. Le pourcentage est le cas k en centièmes, et la fonction linéaire x → kx en est la version générale, prête pour le lycée.
---

> **Fil rouge 1 (linéarité & proportionnalité)** · **Point de départ du fil** · **Sert à** : [fonctions affines](07-fonctions-affines.md) (chapitre 7) → [équations : remonter une formule](06-equations-calcul-litteral.md) (chapitre 6, fil 5) → fonctions de référence (2de) → dérivation (1re)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · propriétés de proportionnalité, pourcentages, grandeurs quotient du SI, fonction linéaire et représentation graphique

# Ce que la notion représente

## Le coefficient $k$ porte les unités

Deux grandeurs sont **proportionnelles** quand on passe de l'une à l'autre en multipliant toujours par un même nombre, le **coefficient de proportionnalité**. À l'atelier, la masse d'une barre d'acier se calcule à partir de son volume :

$$m = \rho \times V$$

($m$ en kg, $V$ en m³, $\rho$ la masse volumique en kg/m³). Ce coefficient n'est pas un nombre abstrait : **il porte des unités**. Avec $\rho$ en kg/m³, multiplier un volume en m³ donne bien une masse en kg :

$$\text{kg/m}^3 \times \text{m}^3 = \text{kg}$$

Les unités se multiplient et se simplifient comme des lettres : les deux m³ se simplifient, il reste des kg. C'est le premier réflexe du Système international : **un calcul de grandeurs est correct seulement si les unités se recomposent correctement**.

::: facile
Deux grandeurs proportionnelles :
on multiplie toujours par le même nombre $k$.
Le coefficient $k$ a des unités.
Exemple : la masse volumique, en kg/m³.
Si les unités ne tombent pas juste, le calcul est faux.
:::

## Le tableau de proportionnalité, version grandeurs

| Volume $V$ (m³) | $V_1$ | $V_2$ | $V_3$ |
|---|---|---|---|
| Masse $m$ (kg) | $m_1$ | $m_2$ | $m_3$ |

avec, pour toute colonne, $m_i = \rho \times V_i$. Dans un tableau de proportionnalité :

- on passe d'une colonne à l'autre **sur une ligne** en multipliant par le même nombre ;
- **on passe d'une ligne à l'autre** en multipliant par $\rho$ ;
- le **coefficient de proportionnalité** se lit dans les unités : c'est $\rho = m/V$, exprimé en kg/m³.

**Propriétés qu'on utilise tout le temps.** Pour deux grandeurs proportionnelles $m = k\,V$ :

- **additivité** : si le volume double, la masse double ($k(2V) = 2\,kV$) ; si les volumes s'ajoutent, les masses s'ajoutent ($k(V_1 + V_2) = kV_1 + kV_2$) ;
- **quatrième proportionnelle** : connaissant trois colonnes, on obtient la quatrième par le **produit en croix** $m_2 = \dfrac{m_1 \times V_2}{V_1}$ ;
- **réciproque** : $V = \dfrac{m}{\rho}$, en divisant par le coefficient.

::: facile
Tableau de proportionnalité :
même multiplication dans chaque colonne.
On double le volume, on double la masse.
Produit en croix : la quatrième valeur.
Et pour remonter, on divise par $k$.
:::

## Les grandeurs quotient du SI

Beaucoup de coefficients de la physique sont des **grandeurs quotient** : une grandeur divisée par une autre. Chacune a son unité construite sur les unités de base du SI (https://www.bipm.org/fr/measurement-units/si-base-units) :

| Grandeur | Formule | Unité SI | Lecture de l'unité |
|---|---|---|---|
| vitesse | $v = d/t$ | m/s | mètres par seconde |
| masse volumique | $\rho = m/V$ | kg/m³ | kilogrammes par mètre cube |
| concentration massique | $C = m/V$ | g/L | grammes par litre |
| débit volumique | $Q = V/t$ | m³/s | mètres cubes par seconde |
| fréquence | $N = \text{nombre}/t$ | s⁻¹ (Hz) | tours par seconde |

Toutes se lisent « grandeur de départ **par** unité de l'autre » : c'est un coefficient de proportionnalité. La vitesse en km/h des voitures et la vitesse en m/s du SI sont deux coefficients du même phénomène ; passer de l'un à l'autre est une conversion :

$$v_{\text{km/h}} = 3{,}6 \times v_{\text{m/s}}$$

car $1$ km $= 1000$ m et $1$ h $= 3600$ s :

$$1\ \text{m/s} = \frac{1\ \text{m}}{1\ \text{s}} = \frac{\frac{1}{1000}\ \text{km}}{\frac{1}{3600}\ \text{h}} = 3{,}6\ \text{km/h}$$

## Le pourcentage est un coefficient en centièmes

Un **pourcentage** est un coefficient de proportionnalité écrit sur une base de 100. Un acier contient 0,45 % de carbone : sur 100 kg d'acier, il y a 0,45 kg de carbone ; le coefficient est

$$k = \frac{0{,}45}{100} = 0{,}0045$$

**Prendre $t$ % d'une quantité**, c'est la multiplier par $\frac{t}{100}$. **Augmenter de $t$ %**, c'est multiplier par $1 + \frac{t}{100}$ ; **diminuer de $t$ %**, c'est multiplier par $1 - \frac{t}{100}$. Ces facteurs, appelés **coefficients multiplicateurs**, sont eux aussi des coefficients de proportionnalité, sans unité cette fois, car ils relient deux grandeurs de même nature.

::: facile
Un pourcentage est un coefficient
écrit sur une base de 100.
Prendre $t$ % : multiplier par $\frac{t}{100}$.
Augmenter de $t$ % : multiplier par $1 + \frac{t}{100}$.
Diminuer de $t$ % : multiplier par $1 - \frac{t}{100}$.
:::

## La fonction linéaire : le coefficient devient une machine

À chaque situation de proportionnalité correspond une **fonction linéaire**. La fonction

$$f : x \mapsto k\,x$$

associe à chaque nombre $x$ le nombre $f(x) = k\,x$. Ici, $k$ s'appelle le **coefficient de la fonction**. Pour la masse d'acier, $f : V \mapsto \rho V$ : on donne un volume, la fonction renvoie la masse.

- $k\,x$ est l'**image** de $x$ par $f$ ;
- $x$ est l'**antécédent** de $k\,x$ : on le retrouve en divisant par $k$, c'est-à-dire en **remonter la machine à l'envers** — exactement le geste du [chapitre 6](06-equations-calcul-litteral.md).

**Représentation graphique.** Les points $(x\,;\,kx)$ forment une **droite qui passe par l'origine** : si le volume est nul, la masse est nulle. Le nombre $k$ est le **coefficient directeur** de cette droite.

![La droite m = ρV passe par l'origine ; on part de V sur l'axe horizontal, on monte jusqu'à la droite, on lit m sur l'axe vertical ; en partant de m, on redescend pour lire l'antécédent V](img/proportionnalite-droite.svg)

```mermaid
flowchart TB
    P["Grandeurs<br/>proportionnelles"] --> K["Coefficient k<br/>avec ses unités SI"]
    K --> T["Tableau<br/>produit en croix"]
    K --> PC["Pourcentage<br/>k sur base 100"]
    K --> F["Fonction linéaire<br/>f : x ↦ kx"]
    F --> G["Droite par<br/>l'origine"]
    F --> A["Antécédent<br/>diviser par k"]
```

> **À retenir** : proportionnalité, pourcentage, grandeur quotient, fonction linéaire sont **la même idée sous quatre habits** : un seul coefficient, qui parfois porte des unités du SI, parfois se cache dans « pour cent ». Tout le fil 1 du lycée construit sur ce coefficient : fonctions affines, puis variations, puis dérivées.

::: facile
Une fonction linéaire, c'est une machine :
$x$ entre, on multiplie par $k$, $kx$ sort.
Son dessin est une droite par l'origine.
$k\,x$ est l'image de $x$ (le nombre qui sort).
L'antécédent se trouve en divisant par $k$.
:::

# Les formules

## La situation de proportionnalité

$$m = k\,x$$

**Ce que cela représente.**

- **Données.** Une grandeur $x$ (en unité $U_x$ du SI) et une grandeur $m$ (en unité $U_m$), proportionnelles.
- **Méthode.** On identifie le coefficient $k = m/x$, dont l'unité s'obtient en divisant $U_m$ par $U_x$.
- **Résultat.** Toute valeur de $m$ se calcule par $m = k\,x$, toute valeur de $x$ par $x = m/k$.
- **Interprétation.** Le tableau est un tableau de proportionnalité ; le produit en croix n'est qu'une autre écriture de $m_1/x_1 = m_2/x_2$.

## Le produit en croix

$$\frac{m_1}{x_1} = \frac{m_2}{x_2} \iff m_1 \times x_2 = m_2 \times x_1 \iff m_2 = \frac{m_1 \times x_2}{x_1}$$

**Ce que cela représente.**

- **Données.** Trois valeurs connues d'un tableau de proportionnalité.
- **Méthode.** Égalité des coefficients : $k = m_1/x_1 = m_2/x_2$, puis on multiplie les deux membres par $x_2$.
- **Résultat.** La quatrième proportionnelle.
- **Interprétation.** Le produit en croix n'est pas une recette : c'est l'égalité de deux coefficients, donc deux fois la même division.

## Les pourcentages

| Je veux | Je fais | Coefficient |
|---|---|---|
| prendre $t$ % de $Q$ | $Q \times \dfrac{t}{100}$ | $\dfrac{t}{100}$ |
| augmenter $Q$ de $t$ % | $Q \times \left(1 + \dfrac{t}{100}\right)$ | $1 + \dfrac{t}{100}$ |
| diminuer $Q$ de $t$ % | $Q \times \left(1 - \dfrac{t}{100}\right)$ | $1 - \dfrac{t}{100}$ |
| retrouver $Q$ avant hausse de $t$ % | $\dfrac{Q'}{1 + \frac{t}{100}}$ | **diviser**, pas soustraire |

**Ce que cela représente.**

- **Données.** Une quantité $Q$ et un taux $t$ %.
- **Méthode.** Traduire le taux en coefficient multiplicateur, puis multiplier.
- **Résultat.** La nouvelle quantité.
- **Interprétation.** Un pourcentage est un coefficient de proportionnalité sur base 100 ; deux hausses successives de $t_1$ % et $t_2$ % valent une seule évolution de coefficient $\left(1+\frac{t_1}{100}\right)\left(1+\frac{t_2}{100}\right)$ — pas de somme des taux.

## Le regard du Système international

**Homogénéité.** Dans $m = k\,x$, l'unité de $k$ est $U_m / U_x$. Trois vérifications types :

| Formule | Analyse d'unités | Verdict |
|---|---|---|
| $m = \rho \times V$ | kg/m³ × m³ = kg | cohérent |
| $d = v \times t$ | m/s × s = m | cohérent |
| $V = \rho \times m$ (erreur type) | kg/m³ × kg = kg²/m³ | **incohérent** : ce n'est pas un volume |

**Les 7 unités de base du SI** (BIPM) : seconde (s), mètre (m), kilogramme (kg), ampère (A), kelvin (K), mole (mol), candela (cd). Toute grandeur quotient ou produit se construit dessus : le newton, unité de force, vaut $1\,\text{N} = 1\,\text{kg·m/s}^2$ ; le joule, unité d'énergie, vaut $1\,\text{J} = 1\,\text{N·m} = 1\,\text{kg·m}^2/\text{s}^2$. On y revient au [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md) avec les préfixes (k, M, m, µ…).

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $k$ | coefficient de proportionnalité | $U_m/U_x$ (ex. kg/m³) | masse volumique de l'acier, $\rho$ |
| $x$ | la grandeur d'entrée | variable (m³, s, m…) | volume de la barre |
| $m$ | la grandeur de sortie | variable (kg, m…) | masse de la barre |
| $v$ | vitesse | m/s (ou km/h hors SI) | vitesse d'avance de la table |
| $t$ | durée | s | temps d'usinage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>(ce chapitre)"] --> A["Fonctions affines<br/>(ch. 7)"]
    P --> E["Remonter une formule<br/>(ch. 6, fil 5)"]
    A --> S["Statistiques & probabilités<br/>(ch. 8-9, fil 4)"]
    E --> D["Dichotomie & moindres<br/>carrés (lycée)"]
    P --> L["Linéarité → dérivation<br/>(1re)"]
```

Ce chapitre est la **première brique du fil 1** : il installe le coefficient $k$ sous ses quatre habits (tableau, grandeur quotient, pourcentage, fonction). Le [chapitre 7](07-fonctions-affines.md) lui ajoute une constante : $y = ax + b$, la fonction affine, droite qui ne passe plus par l'origine. Le [chapitre 6](06-equations-calcul-litteral.md) (fil 5) reprend la réciproque $x = y/k$ et la généralise à toutes les formules qu'on sait rembobiner.

# Exemple travaillé

**Quelle masse de matière à prévoir ?** Une barre cylindrique en acier de masse volumique $\rho = 7{,}85$ g/cm³ est tournée : on enlève 30 % de la masse de départ pour obtenir la forme finale. La pièce finie doit peser 550 g.

**Étape 1, le coefficient en unités SI.** La masse volumique est le coefficient de proportionnalité entre masse et volume. On la convertit en unités SI :

$$\rho = 7{,}85\ \text{g/cm}^3 = 7850\ \text{kg/m}^3$$

(car 1 g = 0,001 kg et 1 cm³ = 0,000001 m³, d'où un facteur 1000). Cette conversion g/cm³ → kg/m³ est aussi celle des essais sur matériaux : voir le [chapitre technologie 05](../technologie-3eme/05-materiaux-essais.md).

**Étape 2, remonter le pourcentage.** 30 % enlevés : la pièce finie pèse $100 - 30 = 70$ % de la barre, coefficient multiplicateur $0{,}70$. On cherche la masse de départ :

$$m_{\text{départ}} = \frac{550}{0{,}70} = \frac{5500}{7} \approx 785{,}7\ \text{g}$$

**Attention** : diviser par 0,70, et non soustraire 30 % de 550 (qui donnerait 385 g, en résolvant le problème à l'envers). Et on garde la valeur **exacte** $\frac{5500}{7}$ pour la suite : l'arrondi 785,7 g n'est qu'un affichage, jamais une valeur de travail.

**Étape 3, le volume de matière.** Par la réciproque de la proportionnalité, avec la valeur exacte :

$$V = \frac{m}{\rho} = \frac{5500/7\ \text{g}}{7{,}85\ \text{g/cm}^3} = \frac{5500}{7 \times 7{,}85} = \frac{5500}{54{,}95} \approx 100{,}1\ \text{cm}^3 = 1{,}0009 \times 10^{-4}\ \text{m}^3$$

**Étape 4, vérifier en avant, sans rien réarrondir.** On recalcule avec $V = \frac{5500}{54{,}95}$ :

$$m = \rho \times V = 7{,}85 \times \frac{5500}{54{,}95} = \frac{5500}{7} \approx 785{,}7\ \text{g} \qquad\text{puis}\qquad \frac{5500}{7} \times 0{,}70 = 550\ \text{g} \;✓$$

La vérification tombe **exactement** juste, parce qu'aucun arrondi intermédiaire n'a déplacé les valeurs — c'est le contrôle qui prouve la chaîne de calcul.

```python run
rho = 7850          # kg/m³
m_finie = 0.550     # kg
m_depart = m_finie / 0.70        # valeur exacte conservée
V = m_depart / rho               # m³
print(f"masse départ : {m_depart*1000:.4f} g  (= 5500/7)")
print(f"volume : {V*1e6:.2f} cm³")
print(f"contrôle : {rho*V*0.70*1000:.1f} g")   # 550,0 g, exactement
```

![La droite m = 7850 V (m en kg, V en m³) ; le point de la barre (V = 0,0001 m³ ; 785 g), puis le point de la pièce finie à 70 % (550 g) ; la flèche remonte de la pièce finie vers la barre](img/proportionnalite-ex.svg)

**Sur le graphe.**

- **Droite.** À $\rho$ fixé, $m$ est proportionnelle à $V$ : droite par l'origine de coefficient directeur 7850 kg/m³.
- **Lecture à l'envers.** On part de 0,55 kg sur l'axe vertical, on remonte à la droite, on lit le volume de la pièce finie ; puis un second passage donne le volume de la barre.
- **Interprétation.** Les deux multiplications par 0,70 et la division par $\rho$ se lisent comme deux allers-retours sur la même droite.

**Étape 5, interpréter.** Le chiffrier ou l'ERP de l'atelier calcule le coût matière au kilogramme : c'est encore une proportionnalité (même logique que les critères chiffrés en euros du [cahier des charges](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)). Chaque réglage du taux d'enlèvement change le coefficient multiplicateur, donc la commande de matière brute.

# Pièges classiques

> **Piège 1 — Confondre « augmenter de $t$ % » et « multiplier par $t$ ».** Augmenter de 30 %, c'est multiplier par 1,30, pas par 30 ni par 0,30. Diminuer de 30 %, c'est multiplier par 0,70 : on enlève 30 centièmes de la quantité, il en reste 70. **Détection :** le coefficient multiplicateur s'écrit toujours sous la forme $1 \pm \frac{t}{100}$, jamais $t$ seul.

> **Piège 2 — « Revenir en arrière » en soustrayant le pourcentage.** Après une hausse de 20 %, revenir au prix initial demande de **diviser** par 1,20, pas de soustraire 20 % : $\frac{Q'}{1{,}20} \neq Q' \times 0{,}80$. Test : si on soustrait 20 % de 120, on trouve 96, pas 100. Le coefficient du retour est l'inverse du coefficient de l'aller. **Détection :** « −t % » ne défait pas « +t % » ; pour revenir en arrière, on divise par le coefficient de l'aller.

> **Piège 3 — Additionner des pourcentages successifs.** Deux hausses de 10 % ne font pas 20 % mais $\left(1{,}10\right)^2 = 1{,}21$, soit 21 %. Les coefficients multiplicateurs **se multiplient**, ils ne s'additionnent pas. **Détection :** deux évolutions successives se traitent en multipliant les coefficients, jamais en ajoutant les pourcentages.

> **Piège 4 — Mélanger les unités du SI.** Avec $\rho$ en kg/m³ et un volume en cm³, le résultat sort en kg·cm³/m³ — un non-sens. Avant de calculer, convertir **tout** en unités SI de base (kg, m³, s), puis vérifier que les unités du résultat tombent juste. Si elles ne tombent pas juste, la formule ou les données sont fausses. **Détection :** si l'unité du résultat ne se simplifie pas en l'unité attendue, une conversion a été oubliée en route.

> **Piège 5 — Confondre fonction linéaire et fonction affine.** Une fonction linéaire a pour formule $f(x) = kx$ : sa droite passe **toujours par l'origine**. Dès qu'une constante apparaît, $y = ax + b$, la droite ne passe plus par (0 ; 0) : c'est une fonction affine, présentée au [chapitre 7](07-fonctions-affines.md). **Détection :** si la droite dessinée ne passe pas par l'origine, la fonction n'est pas linéaire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Le câble au mètre (×1)

Un atelier achète un câble facturé au mètre : 3,20 € par mètre. Le prix payé est donc proportionnel à la longueur achetée.

1. Quel est le prix de 2,5 m de câble ?
2. Quelle longueur de câble obtient-on pour 12 € ?
3. Compléter le tableau :

| Longueur (m) | 1 | 2,5 | ? | 10 |
|---|---|---|---|---|
| Prix (€) | ? | ? | 12 | ? |

**Solution**

1. **Multiplier par le coefficient.** Le coefficient de proportionnalité prix/longueur est le prix au mètre : $k = 3{,}20$ €/m. Pour 2,5 m :

   $$p = 3{,}20 \times 2{,}5 = 8\ \text{€}$$

2. **Diviser par le coefficient** (on remonte la proportionnalité) :

   $$\ell = \frac{p}{k} = \frac{12}{3{,}20} = 3{,}75\ \text{m}$$

3. **Tableau complété**, colonne par colonne : à 1 m on paie $3{,}20 \times 1 = 3{,}20$ € ; à 2,5 m, $3{,}20 \times 2{,}5 = 8$ € ; pour 12 €, $12 \div 3{,}20 = 3{,}75$ m ; à 10 m, $3{,}20 \times 10 = 32$ €.

| Longueur (m) | 1 | 2,5 | 3,75 | 10 |
|---|---|---|---|---|
| Prix (€) | 3,20 | 8 | 12 | 32 |

::: demonstration

**Données.** Deux grandeurs proportionnelles : longueur $\ell$ (en m) et prix $p$ (en €), de coefficient $k$ en €/m.

**On cherche.** Le prix pour une longueur donnée, puis la longueur pour un prix donné.

**Raisonnement.** Démonstration directe : on écrit la relation de proportionnalité, puis on l'utilise dans les deux sens.

**Étape 1, la relation.** Par définition de la proportionnalité, il existe un coefficient $k$ tel que, pour toute longueur $\ell$ :

$$p = k \times \ell$$

Ici, $k$ est le prix d'un mètre : son unité est l'euro par mètre (€/m).

**Étape 2, le sens direct.** Pour calculer un prix, on multiplie la longueur par $k$ : c'est déjà écrit ci-dessus, il suffit de remplacer $\ell$.

**Étape 3, le sens inverse.** On divise les deux membres de $p = k\ell$ par $k$ (qui n'est pas nul, sinon tout serait gratuit) :

$$\ell = \frac{p}{k}$$

**Conclusion.** Prix : $p = k\ell$ ; longueur : $\ell = p/k$. Le même coefficient sert dans les deux sens, multiplié une fois, divisé l'autre.

:::

```python run
k = 3.20
print(f"2,5 m : {k*2.5} € ; 12 € : {12/k} m ; 10 m : {k*10} €")
```

![La droite p = 3,20 ℓ (p en €, ℓ en m) passant par l'origine : points (2,5 ; 8), (3,75 ; 12) et (10 ; 32) repérés sur la droite](img/proportionnalite-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** $p = 3{,}20\,\ell$ : le prix au mètre est le coefficient directeur.
- **Lecture.** Chaque question est un trajet : horizontal puis vertical (sens direct), ou vertical puis horizontal (sens inverse).
- **Interprétation.** Le prix de 12 € tombe entre 3 m et 4 m : la lecture du graphe donne déjà l'ordre de grandeur avant le calcul.

## Exercice 2 — Deux pourcentages simples (×1)

1. Prendre 20 % de 150.
2. Augmenter 80 € de 5 %.

**Solution**

1. **Traduire le pourcentage en coefficient.** 20 % veut dire $\frac{20}{100} = 0{,}20$. Prendre 20 % de 150, c'est multiplier :

   $$150 \times 0{,}20 = 30$$

2. **Construire le coefficient multiplicateur.** Augmenter de 5 %, c'est garder la totalité (coefficient 1) plus 5 centièmes :

   $$1 + \frac{5}{100} = 1{,}05 \qquad 80 \times 1{,}05 = 84\ \text{€}$$

::: demonstration

**Données.** Une quantité $Q$ et un taux $t$ %.

**On cherche.** La valeur de $t$ % de $Q$, puis la valeur de $Q$ augmentée de $t$ %.

**Raisonnement.** Démonstration directe : on traduit chaque phrase en une multiplication par un coefficient.

**Étape 1, prendre $t$ %.** « $t$ % » désigne le coefficient $\frac{t}{100}$ : sur une base de 100 unités, on en prend $t$. Donc :

$$t\ \%\ \text{de}\ Q = Q \times \frac{t}{100}$$

**Étape 2, augmenter de $t$ %.** La quantité finale est la quantité initiale **plus** $t$ % d'elle-même :

$$Q + Q \times \frac{t}{100} = Q \times \left(1 + \frac{t}{100}\right)$$

en factorisant $Q$ (distributivité de la multiplication).

**Étape 3, diminuer de $t$ %.** De même :

$$Q - Q \times \frac{t}{100} = Q \times \left(1 - \frac{t}{100}\right)$$

**Conclusion.** Une évolution de $t$ % se traduit toujours par le coefficient $1 + \frac{t}{100}$ (hausse) ou $1 - \frac{t}{100}$ (baisse) : un seul coefficient, qui contient toute l'évolution.

:::

```python run
print(f"20 % de 150 : {150*0.20}")
print(f"80 € augmentés de 5 % : {80*1.05} €")
```

![Deux flèches : 150 vers 30 (multiplication par 0,20) et 80 vers 84 (multiplication par 1,05), les coefficients écrits au-dessus des flèches](img/proportionnalite-graphe-ex2.svg)

**Sur le graphe.**

- **Flèches.** Chaque évolution est une flèche étiquetée par son coefficient : 0,20 pour « prendre », 1,05 pour « augmenter ».
- **Interprétation.** Revenir en arrière sur une flèche, c'est **diviser** par son coefficient — jamais multiplier par autre chose.

## Exercice 3 — Quatre pourcentages (×2)

1. Prendre 15 % de 260.
2. Augmenter 80 de 25 %.
3. Un prix passe de 45 à 54. Quel est le pourcentage d'augmentation ?
4. Une masse de 250 g augmente de 10 %, puis diminue de 10 %. Retrouve-t-on 250 g ?

**Solution**

1. **Prendre une fraction.** $260 \times \frac{15}{100} = 260 \times 0{,}15 = 39$.
2. **Augmenter.** Coefficient multiplicateur $1 + \frac{25}{100} = 1{,}25$, donc $80 \times 1{,}25 = 100$.
3. **Coefficient multiplicateur.** Le prix a été multiplié par $\frac{54}{45} = 1{,}2$. Or $1{,}2 = 1 + \frac{t}{100}$, donc $t = 20$ : hausse de 20 %.
4. **Deux coefficients successifs.** $250 \times 1{,}10 \times 0{,}90 = 250 \times 0{,}99 = 247{,}5$ g. On ne retrouve pas 250 g : les coefficients **se multiplient**, et $1{,}10 \times 0{,}90 = 0{,}99 \neq 1$.

::: demonstration

**Données.** Une quantité $Q$, des taux $t_1$, $t_2$ exprimés en pourcentages.

**On cherche.** Le coefficient global d'une hausse de $t_1$ % suivie d'une baisse de $t_2$ %.

**Raisonnement.** Démonstration directe : on traduit chaque étape par son coefficient multiplicateur, puis on compose les deux multiplications.

**Étape 1, la hausse.** Après hausse de $t_1$ %, la quantité vaut :

$$Q_1 = Q \times \left(1 + \frac{t_1}{100}\right)$$

**Étape 2, la baisse.** Après baisse de $t_2$ %, la quantité vaut :

$$Q_2 = Q_1 \times \left(1 - \frac{t_2}{100}\right) = Q \times \left(1 + \frac{t_1}{100}\right)\left(1 - \frac{t_2}{100}\right)$$

**Étape 3, le coefficient global.** On développe :

$$Q_2 = Q \times \left(1 + \frac{t_1}{100} - \frac{t_2}{100} - \frac{t_1\,t_2}{100^2}\right)$$

**Conclusion.** Le coefficient global est $\left(1 + \frac{t_1}{100}\right)\left(1 - \frac{t_2}{100}\right)$. En général il diffère de $1 + \frac{t_1}{100} - \frac{t_2}{100}$ : le terme $\frac{t_1\,t_2}{100^2}$ manque si on se contente d'additionner les taux. Les coefficients se multiplient, ils ne s'additionnent pas.

:::

```python run
Q = 250
Q2 = Q * 1.10 * 0.90
print(f"{Q} g → hausse 10 % → baisse 10 % : {Q2} g (écart {Q - Q2} g)")
```

![La droite Q2 = 0,99 Q passe par l'origine, un peu en dessous de la diagonale Q2 = Q : les deux évolutions successives ne reviennent pas au point de départ](img/proportionnalite-graphe-ex3.svg)

**Sur le graphe.**

- **Diagonale.** La droite $Q_2 = Q$ : « ne rien changer ».
- **Droite du problème.** $Q_2 = 0{,}99\,Q$, juste en dessous : pour chaque gramme de départ, il manque 1 centième à l'arrivée.
- **Interprétation.** Le produit des deux coefficients est le coefficient d'une **seule** évolution, ici une baisse de 1 %.

## Exercice 4 — Une grandeur quotient : la vitesse (×2)

Une table de machine-outil parcourt une distance $d$ de 180 mm en une durée $t$ de 6 s (cette vitesse d'avance $v$ sert au calcul de la puissance $P = F \times v$ dans la [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)).

1. Calculer la vitesse en mm/s.
2. Convertir en m/s (unité SI), puis en m/min.
3. Quelle distance parcourt-elle en 45 s ?

**Solution**

1. **Le coefficient.** $v = d/t = 180/6 = 30$ mm/s : l'unité est « millimètres par seconde », un quotient du mètre par la seconde.
2. **Vers le SI.** $30\ \text{mm/s} = 0{,}03\ \text{m/s}$ (1 mm = 0,001 m). Puis $0{,}03 \times 60 = 1{,}8$ m/min.
3. **Application de la proportionnalité.** $d = v \times t = 30 \times 45 = 1350$ mm = 1,35 m.

::: demonstration

**Données.** Deux grandeurs proportionnelles : distance $d$ et durée $t$, reliées par le coefficient $v = d/t$.

**On cherche.** La distance parcourue pour une durée quelconque $t'$.

**Raisonnement.** Démonstration directe : on exprime $d$ en fonction de $t$, puis on vérifie l'homogénéité des unités.

**Étape 1, le coefficient.** Par définition, la vitesse est le coefficient de proportionnalité entre distance et durée :

$$v = \frac{d}{t}$$

Son unité SI est le m/s : des mètres par seconde, quotient de l'unité de longueur par l'unité de temps.

**Étape 2, la formule directe.** On multiplie les deux membres par $t$ :

$$d = v \times t$$

Analyse d'unités : m/s × s = m. Les secondes se simplifient, le résultat est bien une longueur.

**Étape 3, la réciproque.** On divise les deux membres par $v$ :

$$t = \frac{d}{v}$$

Analyse d'unités : m ÷ (m/s) = m × s/m = s. Le résultat est bien une durée.

**Conclusion.** Distance, vitesse et durée forment un triangle de proportionnalité : $d = vt$, $v = d/t$, $t = d/v$. À chaque fois, les unités SI recomposent correctement — c'est le contrôle d'homogénéité.

:::

```python run
d, t = 180, 6
v_mm_s = d / t
v_ms = v_mm_s / 1000
print(f"v = {v_mm_s} mm/s = {v_ms} m/s = {v_ms*60} m/min")
print(f"en 45 s : {v_mm_s * 45} mm")
```

![La droite d = 30 t (d en mm, t en s) : point (6 ; 180) connu, point (45 ; 1350) lu sur la droite, même coefficient directeur](img/proportionnalite-graphe-ex4.svg)

**Sur le graphe.**

- **Droite.** $d = 30t$ : droite par l'origine, coefficient directeur 30 mm/s.
- **Lecture.** De $t = 45$ s, on monte à la droite : $d = 1350$ mm.
- **Interprétation.** La vitesse se **lit** sur le dessin : c'est la pente, combien de millimètres gagnés par seconde.

## Exercice 5 — Revenir en arrière après une remise (×3)

Après une remise de 15 %, une fraise carbure coûte 102 € au comptoir.

1. Quel était le prix affiché avant remise ?
2. Vérifier le résultat en repartant du prix affiché.
3. Un collègue propose de faire « 102 € plus 15 % » pour retrouver le prix initial. Que vaut son calcul, et pourquoi est-il faux ?

**Solution**

1. **Traduire l'énoncé en coefficient.** Une remise de 15 % signifie que le prix payé vaut le prix affiché multiplié par $1 - \frac{15}{100} = 0{,}85$. Donc :

   $$102 = P_{\text{affiché}} \times 0{,}85$$

   **Pour trouver le prix affiché, on divise les deux côtés par 0,85** (même geste que la balance du [chapitre 6](06-equations-calcul-litteral.md)) :

   $$P_{\text{affiché}} = \frac{102}{0{,}85} = 120\ \text{€}$$

2. **Vérifier en avant.** $120 \times 0{,}85 = 102$ € ✓.

3. **Le calcul du collègue.** « 102 plus 15 % » donne :

   $$102 \times 1{,}15 = 117{,}30\ \text{€}$$

   C'est faux, et pas seulement de 2,70 € : les deux coefficients ne se compensent pas, car $0{,}85 \times 1{,}15 = 0{,}9775 \neq 1$. Le vrai coefficient du retour est **l'inverse** : $\frac{1}{0{,}85} \approx 1{,}176$. Les pourcentages portent sur des bases différentes (120 € puis 102 €) : ajouter 15 % de 102 n'ajoute pas les 18 € perdus.

::: demonstration

**Données.** Un prix initial $P$, un taux de remise $t$ %, le prix payé $P' = P \times \left(1 - \frac{t}{100}\right)$.

**On cherche.** Le prix initial $P$ connaissant $P'$ et $t$.

**Raisonnement.** Démonstration directe : on isole $P$ dans la relation, en divisant les deux membres par le coefficient.

**Étape 1, la relation.** La remise donne :

$$P' = P \times \left(1 - \frac{t}{100}\right)$$

**Étape 2, isoler $P$.** Le coefficient $1 - \frac{t}{100}$ est strictement positif dès que $t < 100$ : on peut diviser les deux membres par lui :

$$P = \frac{P'}{1 - \frac{t}{100}}$$

**Étape 3, comparaison avec la réponse fausse.** La proposition « ajouter $t$ % » donnerait $P' \times \left(1 + \frac{t}{100}\right)$. Comparons les deux coefficients de retour :

$$\frac{1}{1 - \frac{t}{100}} \quad\text{et}\quad 1 + \frac{t}{100}$$

Ils ne sont égaux que si $\left(1 - \frac{t}{100}\right)\left(1 + \frac{t}{100}\right) = 1$, c'est-à-dire $1 - \frac{t^2}{100^2} = 1$, c'est-à-dire $t = 0$ : jamais pour une vraie remise.

**Conclusion.** Revenir en arrière, c'est **diviser** par le coefficient de l'aller. La différence entre les deux coefficients de retour vaut $\frac{t^2}{100^2} \times \frac{1}{1 - t/100}$ : petite pour un petit $t$, mais jamais nulle.

:::

```python run
P_prime = 102
t = 15
P = P_prime / (1 - t / 100)
print(f"prix affiché : {P} €")
print(f"contrôle : {P * (1 - t/100)} €")
print(f"méthode du collègue : {P_prime * 1.15} €")
print(f"0,85 × 1,15 = {0.85 * 1.15}")
```

![La droite P' = 0,85 P : point (120 ; 102) du problème, et le point fantôme (102 ; 117,30) du calcul du collègue, au-dessus de la droite](img/proportionnalite-graphe-ex5.svg)

**Sur le graphe.**

- **Droite.** $P' = 0{,}85P$, sous la diagonale (remise).
- **Point du problème.** $(120\,;\,102)$ : on remonte verticalement de 102 jusqu'à la droite, on lit 120.
- **Point fantôme.** $(102\,;\,117{,}30)$ du collègue n'est **pas** sur la droite : son trajet ne suit pas la proportionnalité.
- **Interprétation.** Sur la droite, la remise de 18 € (de 120 à 102) et la « remontée » de 15,30 € ne sont pas les mêmes longueurs : les deux pourcentages ne portent pas sur la même base.

## Exercice 6 — La quatrième proportionnelle d'atelier (×4, exercice pivot : usinage)

**Énoncé.** Sur un tour, le temps d'usinage est proportionnel à la longueur usinée. Usiner une longueur de 150 mm prend 4 min 30 s. La pièce à produire demande une longueur totale usinée de 480 mm, et le lot compte 12 pièces.

![1. Le tableau de proportionnalité longueur (mm) / temps (min) avec les colonnes 150 mm, 480 mm et le temps cherché. 2. Le produit en croix représenté : deux flèches en croix entre les colonnes](img/proportionnalite-usinage.svg)

1. Calculer le temps d'usinage d'une pièce de 480 mm.
2. En déduire le temps du lot de 12 pièces, en heures et minutes.
3. La commande doit partir en 3 h d'atelier. Combien de pièces peut-on usiner ? Que conseiller ?

**Solution**

1. **Quatrième proportionnelle.** 4 min 30 s = 4,5 min.

   $$T = \frac{4{,}5 \times 480}{150} = 14{,}4\ \text{min}$$

2. **Additivité.** Douze pièces identiques : $12 \times 14{,}4 = 172{,}8$ min = 2 h 52 min 48 s (0,8 min = 48 s). Proportionnelle aussi : temps et nombre de pièces sont proportionnels, de coefficient 14,4 min/pièce.
3. **Lecture à l'envers.** $n = \dfrac{180}{14{,}4} = 12{,}5$ : on peut usiner **12 pièces entières** en 3 h (12 pièces demandent 172,8 min, il reste 7,2 min). **Décision** : prévoir le lancement sur deux machines, ou négocier 12 pièces et non 13 — la 13ᵉ dépasserait la fenêtre de $13 \times 14{,}4 = 187{,}2$ min.

::: demonstration

**Données.** Temps d'usinage $T$ proportionnel à la longueur usinée $\ell$ ; un couple connu $(\ell_0\,;\,T_0)$ ; une longueur $\ell_1$ ; un nombre de pièces $n$.

**On cherche.** Le temps $T_1$ pour $\ell_1$, le temps total pour $n$ pièces, et le nombre maximal de pièces dans un créneau $T_{\max}$.

**Raisonnement.** Démonstration directe : on écrit l'égalité des coefficients, puis on isole l'inconnue à chaque étape.

**Étape 1, la quatrième proportionnelle.** La proportionnalité donne, pour tout couple $(\ell\,;\,T)$ :

$$\frac{T}{\ell} = \frac{T_0}{\ell_0}$$

On multiplie les deux membres par $\ell_1$ :

$$T_1 = \frac{T_0 \times \ell_1}{\ell_0}$$

**Étape 2, le lot.** Le temps total est la somme des temps identiques des $n$ pièces :

$$T_{\text{lot}} = \underbrace{T_1 + T_1 + \dots + T_1}_{n \text{ fois}} = n \times T_1$$

C'est l'additivité de la proportionnalité : temps et nombre de pièces sont proportionnels, de coefficient $T_1$ par pièce.

**Étape 3, le créneau.** On cherche le plus grand entier $n$ tel que $n \times T_1 \leq T_{\max}$ :

$$n \leq \frac{T_{\max}}{T_1}$$

**Conclusion.** $T_1 = \dfrac{T_0\,\ell_1}{\ell_0}$, $T_{\text{lot}} = n\,T_1$, et le nombre maximal de pièces est la **partie entière** de $\dfrac{T_{\max}}{T_1}$ : on ne livre pas une demi-pièce, on arrondit toujours vers le bas.

:::

```python run
T1 = 4.5 * 480 / 150
lot = 12 * T1
n_max = int(180 // T1)
print(f"1 pièce : {T1} min ; lot de 12 : {lot} min = {lot/60:.2f} h")
print(f"en 180 min : {int(180/T1)} pièces, reste {180 - int(180/T1)*T1} min")
```

![La droite T = 0,03 ℓ (T en min, ℓ en mm) passant par (150 ; 4,5) et (480 ; 14,4) ; la ligne horizontale T = 180 min coupe la droite en ℓ = 6000 mm, soit 12 pièces de 480 mm et un reste](img/proportionnalite-graphe-ex6.svg)

**Sur le graphe.**

- **Droite.** $T = 0{,}03\,\ell$ : le coefficient 0,03 min/mm est $4{,}5/150$, la vitesse d'usinage inverse.
- **Ligne horizontale.** Le créneau de 180 min coupe la droite à $\ell = 6000$ mm, exactement $12{,}5$ pièces.
- **Interprétation.** La partie entière de 12,5, c'est 12 : la proportionnalité donne la limite, l'atelier la convertit en décision entière.

## Exercice 7 — Deux baisses successives et l'identité cachée (×5, synthèse)

Une machine chaude : une pièce de 200 g subit une dilatation fictive de masse de 12 % lors d'un traitement (elle « gagne » 12 %), puis un polissage enlève 12 % de sa nouvelle masse.

1. Calculer la masse après les deux opérations.
2. Quelle évolution unique (hausse ou baisse de combien de %) revient au même ?
3. Même question avec +20 % puis −20 %, puis avec +$a$ % puis −$a$ % pour un taux $a$ quelconque. Que remarque-t-on ?
4. L'ordre des deux opérations change-t-il le résultat ?
5. **Synthèse.** La pièce subit **deux fois** la succession « +12 % puis −12 % » (quatre opérations au total). Quel est le coefficient global des quatre opérations ? L'écrire sous forme de **puissance** (lien avec le [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md)) et en déduire la baisse totale exacte, en pourcentage.

**Solution**

1. **Coefficients successifs.** Après le traitement : $200 \times 1{,}12 = 224$ g. Après le polissage (12 % de 224 enlevés) :

   $$224 \times 0{,}88 = 197{,}12\ \text{g}$$

2. **Coefficient global.** $1{,}12 \times 0{,}88 = 0{,}9856$. La masse finale vaut donc $0{,}9856 = 1 - 0{,}0144$ fois l'initiale : une **baisse unique de 1,44 %**.

3. **Généralisation.** +20 % puis −20 % : $1{,}20 \times 0{,}80 = 0{,}96 = 1 - 0{,}04$, baisse unique de **4 %**. Pour un taux $a$ : le coefficient global est $\left(1 + \frac{a}{100}\right)\left(1 - \frac{a}{100}\right) = 1 - \left(\frac{a}{100}\right)^2$ — c'est l'**identité remarquable** $(u+v)(u-v) = u^2 - v^2$ du [chapitre 5](05-developper-factoriser-identites-remarquables.md), qu'on retrouvera partout. La baisse globale est donc $\left(\frac{a}{100}\right)^2$, en pourcentage : toujours une **baisse**, même en partant d'une hausse. Pour $a = 12$ : $(0{,}12)^2 = 0{,}0144$, soit 1,44 % — on retrouve la question 2.

4. **L'ordre.** Non : les coefficients $1{,}12$ et $0{,}88$ se multiplient, et la multiplication des nombres est **commutative**. La baisse finale de 1,44 % est la même dans les deux ordres.

5. **Synthèse, quatre opérations.** Une passe « +12 % puis −12 % » a pour coefficient $k = 0{,}9856$ (question 2). Deux passes se composent en **multipliant les coefficients** :

   $$k_{\text{global}} = 0{,}9856 \times 0{,}9856 = (0{,}9856)^2 = 0{,}97140736$$

   (valeur **exacte** : $(0{,}9856)^2$ a huit décimales, aucune troncature). C'est une **puissance**, au sens du [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md) : $k_{\text{global}} = k^2$ avec $k = 0{,}9856$. La baisse totale vaut $1 - 0{,}97140736 = 0{,}02859264$, soit exactement **2,859 264 %** de baisse — bien plus que le double de 1,44 % : composer deux petites pertes fait croître l'écart comme le **carré** du coefficient, pas comme sa somme.

::: demonstration

**Données.** Une quantité $Q$, deux évolutions successives de même taux $a$ % : hausse puis baisse.

**On cherche.** Le coefficient global, en fonction de $a$, et l'effet de l'ordre.

**Raisonnement.** Démonstration directe : on compose les coefficients, puis on reconnait une identité remarquable.

**Étape 1, composition.** Hausse puis baisse :

$$Q_2 = Q \times \left(1 + \frac{a}{100}\right)\left(1 - \frac{a}{100}\right)$$

**Étape 2, identité remarquable.** On pose $u = 1$ et $v = \frac{a}{100}$. La distributivité donne :

$$(u+v)(u-v) = u^2 - v^2$$

donc :

$$Q_2 = Q \times \left(1 - \left(\frac{a}{100}\right)^2\right)$$

**Étape 3, l'ordre.** L'évolution inverse, baisse puis hausse, donne le même produit car la multiplication des nombres est commutative :

$$\left(1 - \frac{a}{100}\right)\left(1 + \frac{a}{100}\right) = \left(1 + \frac{a}{100}\right)\left(1 - \frac{a}{100}\right)$$

**Conclusion.** Hausse puis baisse de $a$ % valent une baisse unique de $\left(\frac{a}{100}\right)^2$. Ce coefficient est toujours inférieur à 1 pour $a \neq 0$ : on ne revient jamais exactement au départ, et l'écart croît comme le **carré** du taux.

:::

```python run
Q = 200
for a in (12, 20):
    k = (1 + a/100) * (1 - a/100)
    print(f"+{a} % puis −{a} % : {Q * k} g, soit {(1-k)*100:.2f} % de baisse (attendu {a**2/10000*100:.2f} %)")
# Question 5 : deux passes complètes (+12 % puis −12 %, deux fois)
k1 = 0.9856
k2 = k1 * k1
print(f"deux passes : k^2 = {k2} (exact), baisse totale = {(1-k2)*100} %")
print(f"masse finale : {Q * k2} g")
```

![La parabole k = 1 − (a/100)² tracée pour a de 0 à 100 : elle part de 1 (aucun changement) et descend, lente au début (a = 12 : k = 0,9856 ; a = 20 : k = 0,96), plus vite ensuite](img/proportionnalite-graphe-ex7.svg)

**Sur le graphe.**

- **Courbe.** Le coefficient global $k = 1 - (a/100)^2$ en fonction du taux $a$ : une parabole inversée, sommet en $(0\,;\,1)$.
- **Lecture.** À $a = 12$, $k = 0{,}9856$ ; à $a = 20$, $k = 0{,}96$.
- **Interprétation.** La chute est d'abord invisible puis s'accélère : le carré du taux, aperçu ici en 3e, est exactement l'écart qu'on retrouvera dans l'identité $(u+v)(u-v) = u^2-v^2$ et, plus tard, dans les variations relatives du lycée.

**Le produit en croix ne donne pas seulement un nombre : posé sur les limites de l'atelier (un créneau, un lot, un budget), il donne une décision.**

# Ce qu'il faut retenir

- Deux grandeurs proportionnelles sont reliées par un seul coefficient : $\boldsymbol{m = k\,x}$, et $k$ **porte des unités** (kg/m³, m/s, g/L…).
- Produit en croix : $\boldsymbol{\frac{m_1}{x_1} = \frac{m_2}{x_2} \iff m_2 = \frac{m_1 x_2}{x_1}}$.
- Pourcentage = coefficient sur base 100 :
  - prendre $t$ % : $\times\,\boldsymbol{\frac{t}{100}}$
  - augmenter : $\times\,\boldsymbol{\left(1+\frac{t}{100}\right)}$ · diminuer : $\times\,\boldsymbol{\left(1-\frac{t}{100}\right)}$
  - revenir en arrière : **diviser** par le coefficient, ne pas soustraire
  - successifs : les coefficients **se multiplient** ; +$a$ % puis −$a$ % = baisse de $\left(\frac{a}{100}\right)^2$
- Fonction linéaire $f : x \mapsto kx$ : image = multiplier par $k$, antécédent = diviser par $k$, représentation = **droite par l'origine**.
- Contrôle du SI : les unités doivent se recomposer (kg/m³ × m³ = kg). $1\,\text{N} = 1\,\text{kg·m/s}^2$, $1\,\text{J} = 1\,\text{kg·m}^2/\text{s}^2$.
- Image mentale : une seule droite par l'origine, dont la pente est le coefficient.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Vérifier une proportionnalité | rapport $\frac{m}{x}$ constant | Ce que la notion représente |
| Trouver la quatrième valeur | produit en croix $\frac{m_1 x_2}{x_1}$ | Exercices 1 et 6 |
| Prendre / ajouter / retirer $t$ % | coefficients $\frac{t}{100}$, $1{+}\frac{t}{100}$, $1{-}\frac{t}{100}$ | Les formules |
| Revenir avant une hausse de $t$ % | diviser par $1+\frac{t}{100}$ | Exercice 5 |
| Composer des évolutions | multiplier les coefficients | Exercices 3 et 7 |
| Convertir une vitesse | m/s × 3,6 = km/h | Exercice 4 |
| Vérifier une formule de grandeurs | recomposer les unités SI | Le regard du SI |
| Lire image / antécédent | $f(x)=kx$ : multiplier / diviser par $k$ | Exemple travaillé |

# Questions fréquentes (FAQ)

**Un pourcentage de 12 %, c'est quel coefficient multiplicateur ?**
C'est 0,12 : un pourcentage se lit en centièmes, donc $12\,\% = \frac{12}{100} = 0{,}12$.

**Augmenter de 20 % puis diminuer de 20 %, revient-il au prix initial ?**
Non : on multiplie par 1,20 puis par 0,80, soit par 0,96 au total. On perd 4 %. Les pourcentages successifs ne se compensent pas.

**Quand une situation est-elle proportionnelle ?**
Quand le rapport entre les deux grandeurs est constant : $\frac{y}{x} = k$. Sur un graphique, les points sont alignés sur une droite passant par l'origine.

**Fonction linéaire et fonction affine, c'est pareil ?**
La fonction linéaire $f(x) = kx$ est un cas particulier de fonction affine $f(x) = ax + b$ avec $b = 0$ : sa droite passe par l'origine.

**Que représente le coefficient $k$ dans $f(x) = kx$ ?**
C'est le nombre par lequel on multiplie $x$ pour obtenir $y$. Il porte les unités : si $x$ est en mètres et $y$ en euros, $k$ s'exprime en €/m.

**Le produit en croix, à quoi sert-il ?**
À trouver une valeur manquante dans un tableau de proportionnalité : $\frac{a}{b} = \frac{c}{d}$ équivaut à $ad = bc$.

# Glossaire

| Terme | Définition |
|---|---|
| Coefficient de proportionnalité | rapport constant $k = \frac{y}{x}$ entre deux grandeurs |
| Tableau de proportionnalité | tableau où chaque colonne est obtenue en multipliant par $k$ |
| Pourcentage | coefficient exprimé en centièmes, ex. $12\,\% = 0{,}12$ |
| Coefficient multiplicateur | nombre par lequel on multiplie pour passer d'une valeur à une autre |
| Fonction linéaire | fonction $f(x) = kx$, droite passant par l'origine |
| Produit en croix | égalité $ad = bc$ déduite de $\frac{a}{b} = \frac{c}{d}$ |
| Grandeur quotient | grandeur définie par un quotient, ex. vitesse en m/s |
| Taux d'évolution | coefficient multiplicateur moins 1, exprimé en % |

# Bonnes pratiques

- Toujours écrire le coefficient multiplicateur avant de calculer : augmenter de 20 % = × 1,20, diminuer de 20 % = × 0,80.
- Ne jamais additionner des pourcentages : 20 % + 20 % ne font pas 40 % d'augmentation.
- Vérifier l'unité du coefficient $k$ (ex. €/m) pour détecter une erreur de conversion avant le calcul.
- Sur un tableau de proportionnalité, vérifier que la première ligne contient bien les deux grandeurs avec leurs unités.

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : La proportionnalité](https://www.youtube.com/results?search_query=yvan+monka+proportionnalit%C3%A9+3%C3%A8me)
- [Vidéo — Yvan Monka : Pourcentages et coefficients multiplicateurs](https://www.youtube.com/results?search_query=yvan+monka+pourcentages+3%C3%A8me)
- [Vidéo — Yvan Monka : Fonctions linéaires](https://www.youtube.com/results?search_query=yvan+monka+fonctions+lin%C3%A9aires+3%C3%A8me)
- [Mathovore — Proportionnalité et fonctions linéaires 3e](https://mathovore.fr/proportionnalite-et-pourcentages-cours-maths-686)
- [BIPM — Les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
