---
id: Timmy-MAT-3EM-NRAT-001
titre: Nombres rationnels et calcul fractionnaire
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, fractions, nombres rationnels, calcul fractionnaire, grandeurs SI, priorités]
ordre: 2
resume: Une fraction est un nombre : elle mesure une part d'une grandeur, comme une cote ou une fraction massique d'alliage. On revoit les quatre opérations sur les fractions, pourquoi chacune se fait comme ça, et comment les unités du SI s'écrivent elles aussi avec des « barres de fraction » (m/s, kg/m³). Les calculs sont détaillés ligne par ligne pour être lus dès la 4e.
---

> **Fil rouge 2 (grandeurs & mesures, SI)** · **Point de départ du fil** · **Sert à** : [puissances et préfixes du SI](03-puissances-prefixes-si-ecriture-scientifique.md) (chapitre 3) → [équations : remonter une formule](06-equations-calcul-litteral.md) (chapitre 6, fil 5) → fréquences et statistiques (ch. 8-9, fil 4) → calcul intégral (lycée)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · nombres rationnels, somme et différence, produit et quotient de fractions, fractions de grandeurs, priorités opératoires

# Ce que la notion représente

## Une fraction est un nombre, pas une « partie de tarte »

Une **fraction** $\dfrac{a}{b}$ (avec $b \neq 0$) est un **nombre** : c'est le quotient de $a$ par $b$. Elle mesure une part d'une grandeur partagée en parts égales : $\dfrac{3}{8}$ d'une barre, c'est 3 parts sur 8 — mais c'est aussi le nombre $3 \div 8 = 0{,}375$. Les deux lectures servent : la première pour raisonner, la seconde pour vérifier à la calculatrice.

À l'atelier, les fractions sont partout : une cote de $\dfrac{3}{8}$ de pouce (ancien système, encore gravé sur les clés), $\dfrac{1}{4}$ de tour de réglage, $\dfrac{2}{5}$ de la pièce en copeaux. Et les **unités du SI** s'écrivent avec la même barre : m/s, kg/m³, g/L — la vitesse « 30 m/s » se lit littéralement « 30 mètres **par** seconde », une fraction de grandeurs.

::: facile
Une fraction $\frac{a}{b}$ est un nombre :
$a$ divisé par $b$.
Elle mesure des parts égales.
$\frac{3}{8}$, c'est 3 parts sur 8,
et aussi $3 \div 8 = 0{,}375$.
:::

## Simplifier : multiplier haut et bas par le même nombre

On ne change **pas** la valeur d'une fraction en multipliant son numérateur et son dénominateur par un même nombre non nul :

$$\frac{a}{b} = \frac{k \times a}{k \times b}$$

**Pourquoi ?** Multiplier par $k$ puis diviser par $k$ se compensent : $\dfrac{k \times a}{k \times b} = a \times \dfrac{k}{k \times b} = \dfrac{a}{b}$. Autrement dit $\dfrac{k}{k} = 1$, et multiplier par 1 ne change rien.

**Simplifier**, c'est utiliser cette égalité dans l'autre sens pour revenir à la fraction la plus courte, dite **irréductible**. Exemple, détaillé :

$$\frac{18}{24} = \frac{6 \times 3}{6 \times 4} = \frac{6}{6} \times \frac{3}{4} = 1 \times \frac{3}{4} = \frac{3}{4}$$

On a repéré que 18 et 24 ont un diviseur commun 6, on a « barré » le 6. **Attention** : on ne barre que des **facteurs communs** (des multiplications), jamais des termes ajoutés — c'est le piège n°3.

::: facile
Simplifier une fraction :
chercher un nombre qui divise le haut et le bas.
Diviser le haut et le bas par ce nombre.
Recommencer jusqu'à ce que ce soit impossible.
Le nombre ne change pas de valeur.
:::

## Additionner : d'abord les mêmes parts

On ne peut ajouter des parts que si elles ont la **même taille**. Pour calculer $\dfrac{1}{4} + \dfrac{1}{8}$, on exprime les quarts en huitièmes : $\dfrac{1}{4} = \dfrac{2}{8}$ (multiplier haut et bas par 2 ne change pas la valeur). Alors :

$$\frac{1}{4} + \frac{1}{8} = \frac{2}{8} + \frac{1}{8} = \frac{2+1}{8} = \frac{3}{8}$$

Une fois les dénominateurs égaux, **seuls les numérateurs s'ajoutent** ; le dénominateur, lui, ne bouge pas : on compte des huitièmes, pas des seizièmes. Pour deux dénominateurs différents, on cherche un **dénominateur commun** — le plus petit multiple commun est le plus pratique :

$$\frac{a}{b} + \frac{c}{d} = \frac{a \times d}{b \times d} + \frac{c \times b}{d \times b} = \frac{a\,d + c\,b}{b\,d}$$

La soustraction se fait exactement pareil, en retranchant les numérateurs.

::: facile
Pour additionner deux fractions :
les mettre au même dénominateur.
On multiplie haut et bas pour y arriver.
Ensuite on ajoute seulement les hauts.
Le bas ne change pas.
:::

## Multiplier : la règle la plus simple

Pour **multiplier**, il n'y a rien à préparer : on multiplie les numérateurs entre eux et les dénominateurs entre eux.

$$\frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}$$

**Pourquoi cette règle ?** Prendre $\dfrac{2}{3}$ **de** $\dfrac{4}{5}$, c'est partager $\dfrac{4}{5}$ en 3 parts égales et en prendre 2. Partager en 3 multiplie le dénominateur par 3 ; prendre 2 parts multiplie le numérateur par 2. Le mot « **de** » se traduit toujours par une multiplication : $\dfrac{2}{3}$ **de** $40$, c'est $\dfrac{2}{3} \times 40$.

On simplifie **avant** de multiplier quand c'est possible : c'est moins de calcul. Exemple détaillé :

$$\frac{2}{3} \times \frac{9}{10} = \frac{2 \times 9}{3 \times 10} = \frac{2 \times \not{3} \times 3}{\not{3} \times 2 \times 5} = \frac{3}{5}$$

## Diviser : multiplier par l'inverse

Deux nombres sont **inverses** quand leur produit vaut 1 : l'inverse de $\dfrac{c}{d}$ est $\dfrac{d}{c}$, car $\dfrac{c}{d} \times \dfrac{d}{c} = \dfrac{c \times d}{d \times c} = \dfrac{cd}{cd} = 1$. **Diviser par un nombre, c'est multiplier par son inverse** :

$$\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \times \frac{d}{c} = \frac{a \times d}{b \times c}$$

**Pourquoi ?** « Combien de fois $\dfrac{2}{5}$ tient-il dans $\dfrac{3}{4}$ ? » se teste en multipliant : si $\dfrac{3}{4} = \dfrac{2}{5} \times q$, alors en multipliant les deux membres par $\dfrac{5}{2}$ :

$$q = \frac{3}{4} \times \frac{5}{2}$$

C'est le même geste que la balance du [chapitre 6](06-equations-calcul-litteral.md) : on défait la multiplication par $\dfrac{2}{5}$ en multipliant par son inverse.

::: facile
Diviser deux fractions :
garder la première telle quelle.
Multiplier par l'inverse de la deuxième.
L'inverse, c'est haut et bas échangés.
« Diviser par $\frac{2}{5}$ » = « multiplier par $\frac{5}{2}$ ».
:::

## Les priorités s'appliquent aussi aux fractions

Une expression avec fractions se calcule avec les **priorités usuelles** : les parenthèses d'abord, puis les multiplications et divisions (de gauche à droite), puis les additions et soustractions. Le mot « **de** » compte comme une multiplication :

$$\left(\frac{3}{4} + \frac{1}{6}\right) \times \frac{2}{5} \quad\text{: parenthèse d'abord, puis produit}$$

![Trois étapes de calcul de (3/4 + 1/6) × 2/5 : 1. la parenthèse mise au dénominateur 12 : 9/12 + 2/12 = 11/12. 2. le produit 11/12 × 2/5. 3. la simplification par 2 : 11/30](img/fractions-priorites.svg)

```mermaid
flowchart TB
    F["Fraction a/b"] --> S["Simplifier<br/>facteurs communs"]
    F --> P["Produit<br/>haut × haut, bas × bas"]
    F --> Q["Quotient<br/>multiplier par l'inverse"]
    F --> A["Somme<br/>même dénominateur d'abord"]
    A --> PR["Priorités<br/>parenthèses, × ÷, puis + −"]
```

> **À retenir** : chaque opération a sa règle, et chaque règle a sa **raison**. Additionner demande des parts égales (dénominateur commun), multiplier est direct, diviser passe par l'inverse, simplifier ne touche que des facteurs. Quand on oublie une règle, on la retrouve en se demandant « qu'est-ce que ça veut dire sur des parts ? ».

# Les formules

| Opération | Formule | Condition | Ce qu'il ne faut pas faire |
|---|---|---|---|
| simplifier | $\dfrac{a}{b} = \dfrac{ka}{kb}$ | $k \neq 0$, $k$ **facteur** commun | barrer dans une somme |
| additionner | $\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{ad + cb}{bd}$ | $b, d \neq 0$ | $\dfrac{a+c}{b+d}$ (faux) |
| soustraire | $\dfrac{a}{b} - \dfrac{c}{d} = \dfrac{ad - cb}{bd}$ | $b, d \neq 0$ | soustraire les dénominateurs |
| multiplier | $\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{ac}{bd}$ | $b, d \neq 0$ | — (règle directe) |
| diviser | $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a\,d}{b\,c}$ | $b, c, d \neq 0$ | inverser la première fraction |
| opposé | $-\dfrac{a}{b} = \dfrac{-a}{b} = \dfrac{a}{-b}$ | $b \neq 0$ | changer le signe du bas seulement |

## Le regard du Système international

**Les unités dérivées sont des fractions.** Une unité SI dérivée s'écrit avec des barres de fraction et suit les **mêmes règles de calcul** que les fractions de nombres : kg/m³ se lit « kilogrammes par mètre cube », et se simplifie exactement comme $\dfrac{kg}{m \times m \times m}$. Quelques unités construites sur les 7 unités de base du SI (s, m, kg, A, K, mol, cd — BIPM) :

| Unité | Écriture en fractions | Unités de base du SI | Grandeur |
|---|---|---|---|
| newton (N) | $\text{kg·m/s}^2$ | kg × m ÷ s² | force : $1\,\text{N} = 1\,\text{kg·m/s}^2$ |
| pascal (Pa) | $\text{N/m}^2$ | kg/(m·s²) | pression |
| joule (J) | $\text{N·m}$ | kg·m²/s² | énergie |
| watt (W) | $\text{J/s}$ | kg·m²/s³ | puissance |

**Convertir une unité composée.** $1\ \text{g/cm}^3$ en kg/m³ : on convertit haut et bas **séparément**, comme une fraction :

$$1\ \frac{\text{g}}{\text{cm}^3} = \frac{0{,}001\ \text{kg}}{(0{,}01\ \text{m})^3} = \frac{0{,}001\ \text{kg}}{10^{-6}\ \text{m}^3} = 1000\ \frac{\text{kg}}{\text{m}^3}$$

Haut : 1 g = 0,001 kg. Bas : 1 cm = 0,01 m, donc 1 cm³ = 0,01³ = 0,000001 m³. Diviser 0,001 par 0,000001 donne 1000. C'est le calcul détaillé du « facteur 1000 » utilisé au [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md).

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $\dfrac{a}{b}$ | quotient de deux nombres, $b \neq 0$ | — | cote $\frac{3}{8}$ de pouce = 9,525 mm |
| $\dfrac{m}{V}$ | masse volumique $\rho$ | kg/m³ | densité d'un alliage |
| $\dfrac{d}{t}$ | vitesse $v$ | m/s | avance de la table — puissance $P = F \times v$ ([chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)) |
| $\dfrac{m}{n}$ | masse par quantité de matière | g/mol, ou kg/mol en SI | masse molaire (aperçu) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    FR["Fractions<br/>(ce chapitre)"] --> PS["Puissances & préfixes SI<br/>(ch. 3)"]
    FR --> EQ["Remonter une formule<br/>(ch. 6, fil 5)"]
    FR --> ST["Fréquences et probabilités<br/>(ch. 8-9, fil 4)"]
    PS --> ES["Écriture scientifique<br/>et ordres de grandeur"]
    EQ --> DC["Dichotomie et moindres<br/>carrés (lycée)"]
```

Ce chapitre donne l'**outillage de calcul** du cycle 4 : les fréquences du [chapitre 8](08-statistiques.md) sont des fractions d'effectifs, les probabilités du [chapitre 9](09-probabilites-fluctuation.md) des fractions d'issues, et les équations du [chapitre 6](06-equations-calcul-litteral.md) contiennent des coefficients fractionnaires ($\frac{x}{4} + 2 = 9$) qu'on défait avec l'inverse. Les préfixes du SI du [chapitre 3](03-puissances-prefixes-si-ecriture-scientifique.md) (milli, kilo, méga) sont des facteurs $\frac{1}{1000}$ ou 1000 écrits en puissances de 10.

# Exemple travaillé

**Le lot et le contrôle qualité.** Un lot de 480 pièces sort du tour. Le quart du lot passe en contrôle qualité (même logique de conformité que la [recette du CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)), dont les $\dfrac{2}{5}$ sont mesurés au palmer ; le reste va directement au montage. Combien de pièces sont mesurées au palmer ? Quelle fraction du lot cela représente-t-il ?

**Étape 1, le contrôle qualité.** Le quart de 480 : le mot « de » se traduit par une multiplication.

$$\frac{1}{4} \times 480 = \frac{1 \times 480}{4} = \frac{480}{4} = 120\ \text{pièces}$$

**Étape 2, les mesurées au palmer.** $\dfrac{2}{5}$ **de** ces 120 pièces :

$$\frac{2}{5} \times 120 = \frac{2 \times 120}{5} = \frac{240}{5} = 48\ \text{pièces}$$

**Étape 3, la fraction du lot.** 48 pièces sur 480 :

$$\frac{48}{480} = \frac{48}{48 \times 10} = \frac{1}{10}$$

En simplifiant par 48 (facteur commun) : le dixième du lot.

**Étape 4, vérifier par la composition des fractions.** On peut aussi composer les deux fractions d'abord :

$$\frac{1}{4} \times \frac{2}{5} = \frac{1 \times 2}{4 \times 5} = \frac{2}{20} = \frac{1}{10}$$

Même résultat $\dfrac{1}{10}$ : multiplier les fractions d'abord, ou appliquer l'une puis l'autre, revient au même. Puis $\dfrac{1}{10} \times 480 = 48$ ✓.

```python run
lot = 480
controle = lot // 4            # 1/4 du lot
palmer = 2 * controle // 5     # 2/5 du contrôle
print(f"contrôle : {controle} pièces ; palmer : {palmer} pièces")
print(f"fraction du lot : {palmer}/{lot} = {palmer/lot}")
```

![Diagramme en barre du lot de 480 : un quart en vert (contrôle, 120), dont deux cinquièmes en vert foncé (palmer, 48) ; le reste en gris (montage, 360). Sous la barre, les fractions 1/4, 2/5 et 1/10](img/fractions-lot.svg)

**Sur le graphe.**

- **Barre.** Le lot partagé en parts égales : les fractions se lisent comme des longueurs.
- **Vert foncé.** Les 48 pièces mesurées : une part dans la part, d'où le produit $\frac{1}{4} \times \frac{2}{5}$.
- **Interprétation.** Le produit des fractions donne directement la part du lot : c'est l'étape 4, visible sur le dessin.

**Étape 5, interpréter.** Ce calcul « part dans la part » est exactement celui des **probabilités conditionnelles** du lycée ($P(A \cap B) = P(B) \times P_A(A)$) : les 2/5 se comptent dans le sous-groupe, pas dans le lot entier. Bien poser maintenant « de qui parle la fraction » évite l'erreur classique de tout le lycée.

# Pièges classiques

> **Piège 1 — Additionner haut et bas.** $\dfrac{2}{5} + \dfrac{1}{5} = \dfrac{3}{5}$ (même dénominateur, on ajoute les hauts), mais $\dfrac{2}{5} + \dfrac{1}{3} \neq \dfrac{3}{8}$ : on ajouterait des parts de tailles différentes. Test rapide : $\dfrac{1}{2} + \dfrac{1}{2}$ doit donner 1 ; la mauvaise règle donne $\frac{2}{4}$, absurde. **Détection :** on n'ajoute que des fractions de même dénominateur ; sinon les parts n'ont pas la même taille.

> **Piège 2 — Inverser la mauvaise fraction.** $A \div B = A \times \dfrac{1}{B}$ : on inverse **la deuxième**. Écrire $\dfrac{2}{3} \div \dfrac{4}{5} = \dfrac{4}{5} \times \dfrac{2}{3}$ est faux. Test : diviser par un nombre plus grand que 1 doit **diminuer** le résultat. **Détection :** si diviser par un nombre plus grand que 1 ne diminue pas le résultat, c'est la mauvaise fraction qu'on a inversée.

> **Piège 3 — « Barrer » dans une addition.** $\dfrac{2+6}{2+3}$ ne vaut **pas** $\dfrac{6}{3} = 2$ mais $\dfrac{8}{5}$. On ne simplifie que des **facteurs** : dans un produit $\dfrac{2 \times 6}{2 \times 3}$, oui ; dans une somme, non. **Détection :** on ne simplifie que des facteurs (dans un produit), jamais des termes d'une somme.

> **Piège 4 — Oublier que « de » multiplie.** « Les deux cinquièmes **de** 120 » n'est pas $120 - \frac{2}{5}$ ni $120 + \frac{2}{5}$ : c'est $\frac{2}{5} \times 120 = 48$. Tous les énoncés de fractions de quantités se traduisent par une multiplication. **Détection :** « les a/b de N » se traduit toujours par a/b × N.

> **Piège 5 — Additionner des dénominateurs dans une unité composée.** Convertir $\dfrac{9}{10}$ m en cm demande de multiplier par 100, pas de « compléter » : $\dfrac{9}{10} \times 100 = \dfrac{900}{10} = 90$ cm. La barre de fraction d'une unité (kg/m³) se simplifie **facteur par facteur**, jamais en additionnant. **Détection :** dans une unité composée comme kg/m³, la barre de fraction se traite facteur par facteur, jamais en « complétant » le dénominateur.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Simplifier et comparer (×1)

1. Simplifier au maximum : $\dfrac{18}{24}$, $\dfrac{35}{50}$, $\dfrac{44}{66}$.
2. Parmi $\dfrac{3}{4}$ et $\dfrac{5}{7}$, laquelle est la plus grande ?

**Solution**

1. **Chercher un facteur commun, à chaque fois.**

   $$\frac{18}{24} = \frac{6 \times 3}{6 \times 4} = \frac{3}{4}$$

   18 et 24 sont tous les deux dans la table de 6 : on divise haut et bas par 6.

   $$\frac{35}{50} = \frac{5 \times 7}{5 \times 10} = \frac{7}{10}$$

   Facteur commun 5.

   $$\frac{44}{66} = \frac{22 \times 2}{22 \times 3} = \frac{2}{3}$$

   Facteur commun 22 (on aurait pu faire deux fois le facteur 11).

2. **Mettre au même dénominateur.** Le plus petit multiple commun de 4 et 7 est 28 (ils n'ont pas de diviseur commun autre que 1). On convertit les deux fractions en vingt-huitièmes :

   $$\frac{3}{4} = \frac{3 \times 7}{4 \times 7} = \frac{21}{28} \qquad \frac{5}{7} = \frac{5 \times 4}{7 \times 4} = \frac{20}{28}$$

   Comparer des vingt-huitièmes revient à comparer les numérateurs : $21 > 20$, donc $\dfrac{3}{4} > \dfrac{5}{7}$.

::: demonstration

**Données.** Deux fractions $\dfrac{a}{b}$ et $\dfrac{c}{d}$, avec $b$ et $d$ positifs.

**On cherche.** Une méthode qui les compare toujours, et la justification de la simplification.

**Raisonnement.** Démonstration directe : on les ramène au même dénominateur, puis on compare les numérateurs.

**Étape 1, même dénominateur.** On multiplie haut et bas de chaque fraction par le dénominateur de l'autre (ce qui ne change pas leur valeur, puisque $\frac{k}{k} = 1$) :

$$\frac{a}{b} = \frac{a\,d}{b\,d} \qquad \frac{c}{d} = \frac{c\,b}{b\,d}$$

**Étape 2, comparaison.** Les deux fractions s'écrivent maintenant avec le même dénominateur $bd$ : elles sont des multiples du même $\dfrac{1}{bd}$. Comparer les fractions revient donc à comparer les numérateurs :

$$\frac{a}{b} > \frac{c}{d} \iff a\,d > c\,b$$

**Étape 3, la simplification.** Dans l'autre sens, si $k$ divise $a$ et $b$ (écrivons $a = k\,a'$ et $b = k\,b'$) :

$$\frac{a}{b} = \frac{k\,a'}{k\,b'} = \frac{k}{k} \times \frac{a'}{b'} = \frac{a'}{b'}$$

**Conclusion.** Comparer deux fractions, c'est comparer $ad$ et $cb$ (produit en croix), et simplifier ne change pas la valeur : la fraction irréductible est **le même nombre** écrit plus court.

:::

```python run
from math import gcd
for a, b in ((18, 24), (35, 50), (44, 66)):
    g = gcd(a, b)
    print(f"{a}/{b} = {a//g}/{b//g}")
print(f"3/4 = {3/4} ; 5/7 = {5/7} ; 3/4 > 5/7 : {3/4 > 5/7}")
```

![Droite graduée de 0 à 1 : 3/4 repéré un peu après 5/7, les deux points proches, avec les fractions équivalentes 21/28 et 20/28 écrites au-dessus](img/fractions-graphe-ex1.svg)

**Sur le graphe.**

- **Droite graduée.** Chaque fraction est un point : plus le dénominateur est grand, plus les graduations sont fines.
- **Lecture.** Les deux points sont voisins ($\frac{3}{4} = 0{,}75$ et $\frac{5}{7} \approx 0{,}71$) : seul le calcul au même dénominateur les départage.
- **Interprétation.** Simplifier ne déplace pas le point ; comparer demande de l'écrire avec les mêmes graduations.

## Exercice 2 — Additionner et soustraire (×1)

Calculer et simplifier :

1. $\dfrac{3}{8} + \dfrac{1}{8}$
2. $\dfrac{5}{6} + \dfrac{3}{4}$
3. $\dfrac{7}{10} - \dfrac{2}{5}$

**Solution**

1. **Même dénominateur déjà.** On compte des huitièmes :

   $$\frac{3}{8} + \frac{1}{8} = \frac{3+1}{8} = \frac{4}{8} = \frac{1}{2}$$

   Puis on simplifie par 4 : quatre huitièmes, c'est un demi.

2. **Dénominateurs différents : chercher un commun.** 6 et 4 : le plus petit multiple commun est 12. On convertit chaque fraction en douzièmes (haut et bas multipliés par le même nombre) :

   $$\frac{5}{6} = \frac{5 \times 2}{6 \times 2} = \frac{10}{12} \qquad \frac{3}{4} = \frac{3 \times 3}{4 \times 3} = \frac{9}{12}$$

   Puis on ajoute les numérateurs :

   $$\frac{10}{12} + \frac{9}{12} = \frac{19}{12}$$

   19 et 12 n'ont pas de facteur commun : la fraction est déjà irréductible (c'est un nombre plus grand que 1, ce qui est normal : on a ajouté deux fractions proches de 1).

3. **Même méthode pour la soustraction.** 10 et 5 : 5 divise 10, donc le dénominateur commun le plus simple est 10. Seule la seconde fraction change :

   $$\frac{2}{5} = \frac{2 \times 2}{5 \times 2} = \frac{4}{10}$$

   Puis :

   $$\frac{7}{10} - \frac{4}{10} = \frac{3}{10}$$

::: demonstration

**Données.** Deux fractions $\dfrac{a}{b}$ et $\dfrac{c}{d}$ à additionner.

**On cherche.** Une écriture de leur somme avec un dénominateur commun, et sa justification.

**Raisonnement.** Démonstration directe : on ramène chaque fraction au dénominateur commun $bd$, puis on additionne les numérateurs.

**Étape 1, mise au même dénominateur.** On multiplie haut et bas de la première par $d$, de la seconde par $b$ — opérations sans effet sur les valeurs :

$$\frac{a}{b} + \frac{c}{d} = \frac{a\,d}{b\,d} + \frac{c\,b}{b\,d}$$

**Étape 2, addition des numérateurs.** Deux quotients par le même nombre $bd$ s'ajoutent en additionnant les dividendes :

$$\frac{a\,d}{b\,d} + \frac{c\,b}{b\,d} = \frac{a\,d + c\,b}{b\,d}$$

**Étape 3, cas du même dénominateur.** Si $b = d$, la formule donne $\frac{a + c}{b}$ : le dénominateur **ne s'additionne pas**, il reste le dénominateur commun.

**Conclusion.** $\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{ad + cb}{bd}$. La somme se simplifie ensuite par les facteurs communs de $ad + cb$ et $bd$. La soustraction suit la même construction avec un signe $-$.

:::

```python run
from fractions import Fraction
print(f"3/8 + 1/8 = {Fraction(3,8) + Fraction(1,8)}")
print(f"5/6 + 3/4 = {Fraction(5,6) + Fraction(3,4)}")
print(f"7/10 - 2/5 = {Fraction(7,10) - Fraction(2,5)}")
```

![Trois dessins de parts : 1. trois huitièmes plus un huitième = quatre huitièmes = un demi. 2. dix douzièmes plus neuf douzièmes = dix-neuf douzièmes. 3. sept dixièmes moins quatre dixièmes = trois dixièmes](img/fractions-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Les parts sont déjà de même taille : on les compte simplement.
- **Panneaux 2 et 3.** Les parts sont d'abord ré-équilibrées (dénominateur commun), puis comptées.
- **Interprétation.** Le dénominateur commun n'est pas une règle arbitraire : c'est le découpage qui rend les parts comparables.

## Exercice 3 — Multiplier et diviser (×2)

Calculer et simplifier :

1. $\dfrac{2}{3} \times \dfrac{9}{10}$
2. $\dfrac{4}{5} \div \dfrac{8}{15}$
3. $\dfrac{3}{4} \times \dfrac{2}{9} \div \dfrac{1}{6}$

**Solution**

1. **Produit direct, simplification avant ou après.** On écrit le produit :

   $$\frac{2}{3} \times \frac{9}{10} = \frac{2 \times 9}{3 \times 10}$$

   On simplifie les facteurs communs : le 3 du bas « barre » le 9 du haut (reste 3), le 2 du haut barre le 10 du bas (reste 5) :

   $$= \frac{2 \times 3}{2 \times 5} = \frac{3}{5}$$

2. **Diviser = multiplier par l'inverse.** L'inverse de $\dfrac{8}{15}$ est $\dfrac{15}{8}$ :

   $$\frac{4}{5} \div \frac{8}{15} = \frac{4}{5} \times \frac{15}{8} = \frac{4 \times 15}{5 \times 8}$$

   Simplification : 5 au bas barre le 15 du haut (reste 3), puis 4 et 8 se simplifient par 4 (reste 2 en bas) :

   $$= \frac{4 \times 3}{8} = \frac{12}{8} = \frac{3}{2}$$

   Contrôle de vraisemblance : on divise $\frac{4}{5}$ par un nombre plus petit que 1 ($\frac{8}{15} \approx 0{,}53$), le résultat doit être **plus grand** que $\frac{4}{5}$ : $\frac{3}{2} = 1{,}5$ ✓.

3. **De gauche à droite, en enchaînant.** D'abord le produit :

   $$\frac{3}{4} \times \frac{2}{9} = \frac{3 \times 2}{4 \times 9} = \frac{6}{36} = \frac{1}{6}$$

   (simplification par 6). Puis la division :

   $$\frac{1}{6} \div \frac{1}{6} = \frac{1}{6} \times \frac{6}{1} = 1$$

   Logique : on avait fabriqué exactement $\frac{1}{6}$, et on le re-divise par $\frac{1}{6}$ — combien de fois tient-il dedans ? Une fois.

::: demonstration

**Données.** Des fractions non nulles $\dfrac{a}{b}$, $\dfrac{c}{d}$, $\dfrac{e}{f}$.

**On cherche.** Les règles du produit et du quotient, et le fait que diviser par une fraction revient à multiplier par son inverse.

**Raisonnement.** Démonstration directe : on définit l'inverse, puis on l'utilise pour transformer la division en produit.

**Étape 1, l'inverse.** Pour toute fraction non nulle $\dfrac{c}{d}$, le nombre $\dfrac{d}{c}$ vérifie :

$$\frac{c}{d} \times \frac{d}{c} = \frac{c\,d}{d\,c} = \frac{cd}{cd} = 1$$

C'est donc bien l'**inverse** : le nombre qui « annule » $\dfrac{c}{d}$ dans un produit.

**Étape 2, le quotient.** Poser $q = \dfrac{a}{b} \div \dfrac{c}{d}$, c'est chercher le nombre tel que $q \times \dfrac{c}{d} = \dfrac{a}{b}$. On multiplie les deux membres par l'inverse $\dfrac{d}{c}$ :

$$q \times \frac{c}{d} \times \frac{d}{c} = \frac{a}{b} \times \frac{d}{c} \quad\Longrightarrow\quad q \times 1 = \frac{a\,d}{b\,c}$$

**Étape 3, le produit, cas particulier.** Avec $c = 1$ dans la formule du quotient : $\dfrac{a}{b} \div \dfrac{1}{d} = \dfrac{a\,d}{b}$, ce qui retrouve le produit $\dfrac{a}{b} \times \dfrac{d}{1}$.

**Conclusion.** $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c} = \dfrac{ad}{bc}$ : diviser, c'est multiplier par l'inverse. Une chaîne de produits et quotients se calcule de gauche à droite, le résultat ne dépend pas du groupement (associativité et commutativité de la multiplication).

:::

```python run
from fractions import Fraction as F
print(f"2/3 × 9/10 = {F(2,3) * F(9,10)}")
print(f"4/5 ÷ 8/15 = {F(4,5) / F(8,15)}")
print(f"3/4 × 2/9 ÷ 1/6 = {F(3,4) * F(2,9) / F(1,6)}")
```

![Trois flèches : 2/3 et 9/10 convergent vers 3/5 ; 4/5 et l'inverse 15/8 convergent vers 3/2 ; la chaîne 3/4 × 2/9 = 1/6 puis ÷ 1/6 = 1](img/fractions-graphe-ex3.svg)

**Sur le graphe.**

- **Panneaux 1 et 2.** Chaque opération est une flèche étiquetée : produit direct, produit par l'inverse.
- **Panneau 3.** La chaîne de gauche à droite, avec l'étape intermédiaire $\frac{1}{6}$ écrite.
- **Interprétation.** Diviser par une fraction est une **multiplication déguisée** : une fois l'inverse écrit, il ne reste que la règle du produit.

## Exercice 4 — Priorités et « de » (×2)

Calculer et simplifier :

1. $\left(\dfrac{3}{4} + \dfrac{1}{6}\right) \times \dfrac{2}{5}$
2. $\dfrac{5}{8} - \dfrac{1}{2} \times \dfrac{3}{4}$
3. $\dfrac{2}{3}$ de $\dfrac{9}{10}$ de 600

**Solution**

1. **Parenthèse d'abord.** Dénominateur commun de 4 et 6 : 12.

   $$\frac{3}{4} = \frac{9}{12} \qquad \frac{1}{6} = \frac{2}{12} \qquad \frac{3}{4} + \frac{1}{6} = \frac{11}{12}$$

   Puis le produit, avec simplification :

   $$\frac{11}{12} \times \frac{2}{5} = \frac{11 \times 2}{12 \times 5} = \frac{11}{30}$$

   (le 2 du haut barre le 12 du bas, reste 6, puis $\frac{11 \times 1}{6 \times 5} = \frac{11}{30}$).

2. **Produit avant la soustraction** (priorité des multiplications) :

   $$\frac{1}{2} \times \frac{3}{4} = \frac{3}{8}$$

   Puis la soustraction au dénominateur 8 :

   $$\frac{5}{8} - \frac{3}{8} = \frac{2}{8} = \frac{1}{4}$$

   **Sans les priorités**, on aurait calculé $\frac{5}{8} - \frac{1}{2}$ d'abord, trouvé $\frac{1}{8}$, puis multiplié par $\frac{3}{4}$ : résultat $\frac{3}{32}$, faux.

3. **« De » = multiplier, deux fois.**

   $$\frac{2}{3} \times \frac{9}{10} \times 600 = \frac{2 \times 9 \times 600}{3 \times 10} = \frac{10800}{30} = 360$$

   En simplifiant avant de calculer : le 3 du bas barre le 9 du haut (reste 3), le 10 du bas barre le 600 du haut (reste 60) :

   $$\frac{2 \times 3 \times 60}{1} = 360$$

::: demonstration

**Données.** Une expression avec des fractions, des parenthèses, des produits et des sommes.

**On cherche.** L'ordre de calcul imposé par les priorités, et la traduction de « de ».

**Raisonnement.** Démonstration par la structure : chaque règle de priorité est une conséquence de la distributivité et de la définition des opérations.

**Étape 1, la parenthèse.** Une parenthèse désigne **un seul nombre** : $\left(\frac{3}{4} + \frac{1}{6}\right)$ est la somme déjà effectuée. Multiplier par son contenu sans l'avoir calculé demanderait la distributivité — possible, mais l'ordre imposé est : parenthèses d'abord.

**Étape 2, le produit.** La multiplication est **distributive** sur l'addition : pour tous nombres $u$, $v$, $w$ :

$$w \times (u + v) = w \times u + w \times v$$

C'est pourquoi « multiplier une somme » doit attendre que la somme soit connue — sinon on distribue, et le résultat est identique mais le calcul plus long.

**Étape 3, « de ».** « Les $t$ parts de $Q$ », avec $\frac{a}{b}$, se traduit par :

$$\frac{a}{b} \times Q$$

car prendre $\frac{a}{b}$ de $Q$ revient à partager $Q$ en $b$ parts égales ($Q/b$ chacune) et à en prendre $a$ : $a \times \dfrac{Q}{b} = \dfrac{a\,Q}{b}$.

**Conclusion.** L'ordre est : parenthèses, puis produits et quotients (de gauche à droite), puis sommes et différences. « De » = « × ». Toute expression se réduit ainsi à un seul nombre.

:::

```python run
from fractions import Fraction as F
print(f"(3/4 + 1/6) × 2/5 = {(F(3,4) + F(1,6)) * F(2,5)}")
print(f"5/8 − 1/2 × 3/4 = {F(5,8) - F(1,2) * F(3,4)}")
print(f"2/3 de 9/10 de 600 = {F(2,3) * F(9,10) * 600}")
```

![Arbre de calcul de (3/4 + 1/6) × 2/5 : la racine est le produit, la branche gauche est la somme 3/4 + 1/6 = 11/12, la branche droite est 2/5 ; résultat 11/30](img/fractions-graphe-ex4.svg)

**Sur le graphe.**

- **Arbre.** Les priorités se lisent de bas en haut : les feuilles sont les données, la racine est le résultat.
- **Nœud somme.** La parenthèse est un sous-arbre qu'on ferme avant de monter.
- **Interprétation.** L'arbre est le dessin des priorités ; un ordinateur évalue exactement dans cet ordre — c'est la première idée du [chapitre 14](14-algorithmique-programmation.md) sur l'évaluation des expressions.

## Exercice 5 — La part dans la part d'atelier (×3, exercice pivot : usinage)

**Énoncé.** Un lot de 900 pièces sort du tour. $\dfrac{2}{3}$ du lot part au contrôle qualité. Dans ce contrôle, $\dfrac{3}{5}$ des pièces sont acceptées et partent au montage ; les rejetées sont retournées à l'usinage pour retouche. Pendant la retouche, $\dfrac{1}{4}$ des pièces rejetées sont définitivement perdues (déchets).

![Diagramme de flux : le lot de 900 se partage en 2/3 contrôle et 1/3 direct montage ; le contrôle se partage en 3/5 acceptées et 2/5 rejetées ; les rejetées se partagent en 3/4 retouchées et 1/4 déchets](img/fractions-flux-usinage.svg)

1. Combien de pièces vont au contrôle ?
2. Combien de pièces acceptées ? Combien de rejetées ?
3. Combien de pièces perdues en déchets ?
4. Quelle fraction du lot initial représentent les déchets ? Simplifier.
5. Combien de pièces arrivent au montage en tout (direct + acceptées) ? Vérifier le bilan.

**Solution**

1. **Le contrôle.** $\dfrac{2}{3}$ de 900 : « de » = multiplier.

   $$\frac{2}{3} \times 900 = \frac{2 \times 900}{3} = \frac{1800}{3} = 600\ \text{pièces}$$

2. **Acceptées et rejetées.** Acceptées : $\dfrac{3}{5}$ de 600 :

   $$\frac{3}{5} \times 600 = \frac{1800}{5} = 360\ \text{pièces}$$

   Rejetées : le reste du contrôle. Deux méthodes : $600 - 360 = 240$, ou directement $\dfrac{2}{5}$ de 600 $= 240$ pièces ✓ (les deux fractions $\frac{3}{5}$ et $\frac{2}{5}$ remplissent le tout).

3. **Déchets.** $\dfrac{1}{4}$ des 240 rejetées :

   $$\frac{1}{4} \times 240 = 60\ \text{pièces}$$

4. **Fraction du lot.** 60 pièces sur 900 :

   $$\frac{60}{900} = \frac{60}{60 \times 15} = \frac{1}{15}$$

   Vérification par composition des fractions (part dans la part dans la part) :

   $$\frac{2}{3} \times \frac{2}{5} \times \frac{1}{4} = \frac{2 \times 2 \times 1}{3 \times 5 \times 4} = \frac{4}{60} = \frac{1}{15}\ ✓$$

5. **Bilan du montage.** Direct : $\dfrac{1}{3}$ de 900 $= 300$ pièces. Acceptées : 360. Total : $300 + 360 = 660$ pièces. **Vérification du bilan** : 900 = 660 (montage) + 180 (retouchées : $240 - 60$) + 60 (déchets). Somme : $660 + 180 + 60 = 900$ ✓. Rien n'a été perdu ni créé : le bilan se referme.

::: demonstration

**Données.** Un lot de $N$ pièces ; trois parts successives : fraction $p_1$ du lot au contrôle, fraction $p_2$ du contrôle acceptée, fraction $p_3$ des rejetées perdue.

**On cherche.** La fraction du lot que représentent les déchets, et le bilan complet.

**Raisonnement.** Démonstration directe : on compose les fractions, puis on utilise la complémentarité des parts.

**Étape 1, composition des parts.** Les déchets sont $p_3$ des rejetées, elles-mêmes $1 - p_2$ du contrôle, lui-même $p_1$ du lot. La fraction du lot est donc :

$$p_1 \times (1 - p_2) \times p_3$$

Pour $p_1 = \frac{2}{3}$, $p_2 = \frac{3}{5}$, $p_3 = \frac{1}{4}$ :

$$\frac{2}{3} \times \frac{2}{5} \times \frac{1}{4} = \frac{2 \times 2 \times 1}{3 \times 5 \times 4}$$

On simplifie : le 2 du numérateur se barre avec le 4 du dénominateur (reste 2 en bas) :

$$= \frac{2}{3 \times 5 \times 2} = \frac{2}{30} = \frac{1}{15}$$

**Étape 2, le complément.** À chaque embranchement, les parts et leur complément remplissent le tout : $p_2 + (1 - p_2) = 1$. C'est pourquoi les fractions des branches sont $\frac{3}{5}$ et $\frac{2}{5}$, puis $\frac{1}{4}$ et $\frac{3}{4}$.

**Étape 3, le bilan.** Les quatre destinations — montage direct, acceptées, retouchées, déchets — forment une partition du lot. On écrit chaque part comme une fraction du lot, au dénominateur commun 15 :

$$\underbrace{\frac{1}{3}}_{\text{direct}} + \underbrace{\frac{2}{3} \times \frac{3}{5}}_{\text{acceptées}} + \underbrace{\frac{2}{3} \times \frac{2}{5} \times \frac{3}{4}}_{\text{retouchées}} + \underbrace{\frac{2}{3} \times \frac{2}{5} \times \frac{1}{4}}_{\text{déchets}} = \frac{5}{15} + \frac{6}{15} + \frac{3}{15} + \frac{1}{15} = \frac{15}{15} = 1$$

Chaque terme se simplifie : $\frac{2}{3} \times \frac{3}{5} = \frac{6}{15} = \frac{2}{5}$ ; $\frac{2}{3} \times \frac{2}{5} \times \frac{3}{4} = \frac{12}{60} = \frac{1}{5} = \frac{3}{15}$ ; les déchets valent $\frac{1}{15}$.

**Conclusion.** La fraction de déchets est le **produit des fractions le long du chemin** : $\frac{2}{3} \times \frac{2}{5} \times \frac{1}{4} = \frac{1}{15}$. Le bilan se referme dès que toutes les branches sont comptées : la somme des fractions des branches issues d'un même nœud vaut 1.

:::

```python run
lot = 900
controle = 2 * lot // 3
acceptees = 3 * controle // 5
rejetees = controle - acceptees
dechets = rejetees // 4
retouchees = rejetees - dechets
direct = lot - controle
print(f"contrôle {controle} ; acceptées {acceptees} ; rejetées {rejetees}")
print(f"déchets {dechets} = {dechets}/{lot} = 1/{lot//dechets}")
print(f"montage : {direct + acceptees} ; bilan {direct + acceptees + retouchees + dechets}")
```

![Le même diagramme de flux complété des nombres : 900 → 600 contrôle et 300 direct ; 600 → 360 acceptées et 240 rejetées ; 240 → 180 retouchées et 60 déchets ; chaque embranchement étiqueté par sa fraction](img/fractions-flux-usinage-solution.svg)

**Sur le graphe.**

- **Embranchements.** Chaque nœud se partage en deux branches dont les fractions somment à 1 : $\frac{3}{5} + \frac{2}{5}$, puis $\frac{3}{4} + \frac{1}{4}$.
- **Chemin des déchets.** Contrôle → rejetées → déchets : on **multiplie** les fractions le long du chemin.
- **Interprétation.** La composition des fractions est un arbre de probabilités du lycée : chaque chemin se multiplie, chaque nœud somme à 1.

## Exercice 6 — Fraction massique d'un alliage et unités SI (×4)

**Énoncé.** Un bronze est composé de $\dfrac{4}{5}$ de cuivre et de $\dfrac{1}{5}$ d'étain (fractions massiques, comme les alliages mesurés au chapitre [matériaux et essais](../technologie-3eme/05-materiaux-essais.md)). On veut couler un bronze de 2,5 kg, mais la fonderie pèse ses métaux en grammes, et la fiche technique donne la masse volumique du cuivre $\rho_{\text{Cu}} = 8{,}96$ g/cm³ et de l'étain $\rho_{\text{Sn}} = 7{,}31$ g/cm³.

![Deux barres de 2,5 kg : l'une de cuivre (4/5, soit 2 kg) en orange, l'autre d'étain (1/5, soit 500 g) en gris ; les masses volumiques écrites sous chaque barre en g/cm³](img/fractions-alliage.svg)

1. Calculer la masse de cuivre et la masse d'étain, en grammes.
2. Quelle fraction massique du bronze est le cuivre, en pourcentage ? Et l'étain ?
3. Vérifier que le total fait bien 100 %.
4. Le SI demande le kg et le m³ : convertir $\rho_{\text{Cu}}$ en kg/m³, détailler le calcul.

**Solution**

1. **Deux multiplications.** Masse totale convertie d'abord : $2{,}5\ \text{kg} = 2500\ \text{g}$ (1 kg = 1000 g). Puis :

   $$m_{\text{Cu}} = \frac{4}{5} \times 2500 = \frac{10000}{5} = 2000\ \text{g} = 2\ \text{kg}$$

   $$m_{\text{Sn}} = \frac{1}{5} \times 2500 = \frac{2500}{5} = 500\ \text{g}$$

2. **Fractions en pourcentages.** Cuivre : $\dfrac{4}{5} = 0{,}8 = 80$ %. Étain : $\dfrac{1}{5} = 0{,}2 = 20$ %.

3. **Contrôle de complétude.** $80\ \%\ +\ 20\ \%\ =\ 100\ \%\ $ ✓, et en masses : $2000 + 500 = 2500$ g ✓. Les fractions massiques d'un mélange complet **somment à 1** — c'est le même bilan refermé qu'à l'exercice 5.

4. **Conversion détaillée.** On convertit haut et bas séparément :

   $$\rho_{\text{Cu}} = 8{,}96\ \frac{\text{g}}{\text{cm}^3}$$

   Haut : $1\ \text{g} = 0{,}001\ \text{kg}$ (préfixe milli, divisé par 1000).
   Bas : $1\ \text{cm} = 0{,}01\ \text{m}$, donc $1\ \text{cm}^3 = (0{,}01)^3 = 0{,}000001\ \text{m}^3 = 10^{-6}\ \text{m}^3$.

   $$\rho_{\text{Cu}} = \frac{8{,}96 \times 0{,}001\ \text{kg}}{10^{-6}\ \text{m}^3} = \frac{8{,}96 \times 10^{-3}}{10^{-6}}\ \frac{\text{kg}}{\text{m}^3} = 8{,}96 \times 10^{3} = 8960\ \frac{\text{kg}}{\text{m}^3}$$

   De même $\rho_{\text{Sn}} = 7310$ kg/m³. Contrôle de cohérence : les masses volumiques des métaux sont de l'ordre de plusieurs milliers de kg/m³ — l'eau, référence, vaut 1000 kg/m³.

::: demonstration

**Données.** Un mélange de masses $m_1, m_2, \dots, m_n$ ; la fraction massique de chaque constituant $f_i = \dfrac{m_i}{M}$ où $M = m_1 + m_2 + \dots + m_n$ est la masse totale.

**On cherche.** La valeur de la somme des fractions massiques, et la cohérence des unités SI dans $\rho = m/V$.

**Raisonnement.** Démonstration directe : on additionne les fractions après les avoir écrites au même dénominateur.

**Étape 1, la somme des fractions.** Chaque fraction massique s'écrit avec le même dénominateur $M$ :

$$f_1 + f_2 + \dots + f_n = \frac{m_1}{M} + \frac{m_2}{M} + \dots + \frac{m_n}{M} = \frac{m_1 + m_2 + \dots + m_n}{M} = \frac{M}{M} = 1$$

**Étape 2, l'unité de la masse volumique.** Par définition $\rho = m/V$ : son unité s'obtient en divisant l'unité de la masse par celle du volume. En SI, $m$ en kg et $V$ en m³ donnent $\rho$ en kg/m³. Toute autre écriture (g/cm³) est un **coefficient de conversion** près la même grandeur :

$$\frac{1\ \text{g}}{1\ \text{cm}^3} = \frac{10^{-3}\ \text{kg}}{10^{-6}\ \text{m}^3} = 10^{3}\ \frac{\text{kg}}{\text{m}^3}$$

**Étape 3, la règle générale.** Convertir une unité composée = convertir le numérateur, convertir le dénominateur, puis **diviser** les deux résultats. La barre de fraction se traite comme dans tout calcul fractionnaire : les exposants du dénominateur changent de signe en remontant ($\frac{1}{10^{-6}} = 10^{6}$).

**Conclusion.** Les fractions massiques d'un mélange somment à 1, et une unité dérivée du SI est une fraction de grandeurs : elle se simplifie et se convertit avec les mêmes règles que les fractions de nombres.

:::

```python run
M = 2500
m_cu = 4 * M // 5
m_sn = M - m_cu
print(f"cuivre {m_cu} g ({m_cu/M:.0%}) ; étain {m_sn} g ({m_sn/M:.0%})")
rho_cu = 8.96e-3 / 1e-6   # kg/m³
print(f"ρ cuivre : {rho_cu:.0f} kg/m³ (eau = 1000)")
```

![Les deux barres de l'énoncé avec les conversions : 2000 g = 2 kg de cuivre (ρ = 8960 kg/m³) et 500 g d'étain (ρ = 7310 kg/m³) ; au-dessus, les pourcentages 80 % et 20 %](img/fractions-alliage-solution.svg)

**Sur le graphe.**

- **Barres.** Les quatre cinquièmes et le cinquième de la même masse totale : les proportions se voient.
- **Unités.** Chaque barre porte deux écritures de sa masse volumique (g/cm³ et kg/m³), reliées par le facteur 1000 calculé à la question 4.
- **Interprétation.** Une fraction massique est sans unité (kg sur kg), une masse volumique porte kg/m³ : les deux « 4/5 et 8960 » jouent des rôles différents.

## Exercice 7 — Le nombre mystère et la fraction de fractions (×5, synthèse)

**Énoncé.** Je pense à un nombre $x$. Je lui ajoute $\dfrac{1}{3}$, puis je multiplie le résultat par $\dfrac{3}{2}$, et je trouve 5.

1. Retrouver $x$ en décomposant chaque étape.
2. Écrire le calcul de $x$ sous la forme d'une seule expression fractionnaire.
3. Démontrer la règle « fraction de fraction » : $\dfrac{\;a \;\;}{\;\frac{c}{d}\;} = \dfrac{a \times d}{c}$, puis l'appliquer pour vérifier la question 2.
4. Que vaut $x$ si je trouve maintenant $\dfrac{7}{2}$ au lieu de 5 ?
5. **Généralisation littérale.** On note $x_s$ la sortie **quelconque** de la machine. Exprimer l'entrée $x$ **en fonction de** $x_s$ (une expression littérale contenant $x_s$), puis vérifier qu'on retrouve les questions 1 et 4 en remplaçant $x_s$ par 5 puis par $\dfrac{7}{2}$.

**Solution**

1. **Rembobiner étape par étape** (le geste du [chapitre 6](06-equations-calcul-litteral.md)). La dernière opération faite était « multiplier par $\dfrac{3}{2}$ » : c'est la première défaite, en multipliant par l'inverse $\dfrac{2}{3}$ :

   $$5 \times \frac{2}{3} = \frac{10}{3}$$

   Avant, on avait « ajouté $\dfrac{1}{3}$ » : on le retranche :

   $$x = \frac{10}{3} - \frac{1}{3} = \frac{9}{3} = 3$$

   **Vérification en avant** : $3 + \frac{1}{3} = \frac{10}{3}$, puis $\frac{10}{3} \times \frac{3}{2} = \frac{30}{6} = 5$ ✓.

2. **En une expression.** Le chemin en avant s'écrit :

   $$\left(x + \frac{1}{3}\right) \times \frac{3}{2} = 5$$

   En isolant $x$ d'un coup (on divise par $\frac{3}{2}$, puis on retranche $\frac{1}{3}$) :

   $$x = \frac{5}{\frac{3}{2}} - \frac{1}{3} = 5 \times \frac{2}{3} - \frac{1}{3} = \frac{10}{3} - \frac{1}{3} = \frac{9}{3} = 3$$

3. **La règle « fraction de fraction ».** Voir la démonstration ci-dessous : $\dfrac{a}{\frac{c}{d}} = \dfrac{a\,d}{c}$. Application au premier terme de la question 2, avec $a = 5$, $c = 3$, $d = 2$ :

   $$\frac{5}{\frac{3}{2}} = \frac{5 \times 2}{3} = \frac{10}{3}\ ✓$$

   On retrouve exactement « multiplier par l'inverse » : la règle du quotient généralise le geste de la division.

4. **Changer seulement la sortie.** Même machine, autre sortie $\frac{7}{2}$ :

   $$x = \frac{\frac{7}{2}}{\frac{3}{2}} - \frac{1}{3}$$

   Le premier terme : deux fractions de même dénominateur — leur quotient est le quotient des numérateurs :

   $$\frac{7/2}{3/2} = \frac{7}{3}$$

   Puis :

   $$x = \frac{7}{3} - \frac{1}{3} = \frac{6}{3} = 2$$

   Vérification : $2 + \frac{1}{3} = \frac{7}{3}$, puis $\frac{7}{3} \times \frac{3}{2} = \frac{21}{6} = \frac{7}{2}$ ✓.

5. **En fonction de la sortie.** On refait le rembobinage, mais avec un symbole $x_s$ à la place du nombre : la dernière opération était « multiplier par $\frac{3}{2}$ », donc on multiplie par l'inverse ; puis on retranche $\frac{1}{3}$ :

   $$x = \frac{x_s}{\frac{3}{2}} - \frac{1}{3}$$

   La règle « fraction de fraction » de la question 3 (avec $a = x_s$, $c = 3$, $d = 2$) donne $\frac{x_s}{\frac{3}{2}} = \frac{2\,x_s}{3}$, donc :

   $$x = \frac{2\,x_s}{3} - \frac{1}{3} = \frac{2\,x_s - 1}{3}$$

   **Vérifications.** $x_s = 5$ : $x = \frac{10 - 1}{3} = \frac{9}{3} = 3$ ✓ (question 1). $x_s = \frac{7}{2}$ : $x = \frac{7 - 1}{3} = \frac{6}{3} = 2$ ✓ (question 4). La formule contient les deux cas particuliers : c'est tout l'intérêt du **littéral**, une seule expression décrit toutes les machines « + $\frac{1}{3}$, puis $\times\ \frac{3}{2}$ » possibles.

::: demonstration

**Données.** Des nombres $a$, $c$, $d$ avec $c \neq 0$ et $d \neq 0$.

**On cherche.** La valeur de la « fraction de fraction » $\dfrac{a}{\frac{c}{d}}$.

**Raisonnement.** Démonstration directe : on utilise la définition du quotient — le quotient de $A$ par $B$ est le nombre qui, multiplié par $B$, donne $A$.

**Étape 1, la définition.** Posons $q = \dfrac{a}{\frac{c}{d}}$. Par définition du quotient :

$$q \times \frac{c}{d} = a$$

**Étape 2, se libérer de la fraction du bas.** On multiplie les deux membres par l'inverse $\dfrac{d}{c}$ :

$$q \times \frac{c}{d} \times \frac{d}{c} = a \times \frac{d}{c}$$

Le membre de gauche se simplifie : $\dfrac{c}{d} \times \dfrac{d}{c} = 1$, donc $q \times 1 = \dfrac{a\,d}{c}$.

**Étape 3, la règle.** On obtient :

$$\frac{a}{\dfrac{c}{d}} = \frac{a \times d}{c}$$

Cas particulier $a = 1$ : $\dfrac{1}{\frac{c}{d}} = \dfrac{d}{c}$ — l'inverse de l'inverse est le nombre lui-même, cohérent avec l'exercice 3.

**Conclusion.** Une « fraction de fraction » se réduit en multipliant le haut par l'inverse du bas : $\dfrac{a}{c/d} = \dfrac{ad}{c}$. Toute écriture à barres empilées se ramène ainsi à une fraction simple, et le rembobinage d'un calcul comme celui de la question 1 est exactement la résolution d'une équation du premier degré.

:::

```python run
from fractions import Fraction as F
x = F(5) / F(3,2) - F(1,3)
print(f"question 1-2 : x = {x}")
print(f"vérification : ({x} + 1/3) × 3/2 = {(x + F(1,3)) * F(3,2)}")
x2 = F(7,2) / F(3,2) - F(1,3)
print(f"question 4 : x = {x2}")
# Question 5 : formule littérale x = (2·x_s − 1)/3, testée sur les deux sorties
for xs in (F(5), F(7,2)):
    print(f"question 5 : sortie {xs} → x = (2·{xs} − 1)/3 = {(2*xs - 1)/3}")
```

![Machine à remonter : la sortie 5 (ou 7/2) redescend par × 2/3 puis − 1/3 pour donner 3 (ou 2) ; à côté, la même chose écrite comme fraction de fraction 5/(3/2) simplifiée en 10/3](img/fractions-mystere.svg)

**Sur le graphe.**

- **Machine.** Les deux opérations en avant (add, mult) et leurs deux défaites (mult par l'inverse, soustr) symétriques.
- **Fraction de fraction.** La division par $\frac{3}{2}$ s'écrit d'abord empilée, puis aplatie en $\frac{10}{3}$.
- **Interprétation.** Retrouver l'entrée d'une machine en connaissant la sortie : c'est la résolution d'équations, objet du [chapitre 6](06-equations-calcul-litteral.md) — ici chaque défait est une opération sur les fractions.

**Une fraction se calcule avec les mêmes règles qu'une unité du SI se convertit : haut et bas séparément, facteurs seulement, barre = division.**

# Ce qu'il faut retenir

- Une fraction $\frac{a}{b}$ ($b \neq 0$) est un nombre : $a \div b$.
- Simplifier : diviser haut et bas par un **facteur** commun — $\boldsymbol{\frac{a}{b} = \frac{ka}{kb}}$.
- Additionner : même dénominateur d'abord, puis on ajoute les numérateurs — $\boldsymbol{\frac{a}{b} + \frac{c}{d} = \frac{ad + cb}{bd}}$.
- Multiplier : direct — $\boldsymbol{\frac{a}{b} \times \frac{c}{d} = \frac{ac}{bd}}$ ; « de » = multiplier.
- Diviser : multiplier par l'inverse — $\boldsymbol{\frac{a}{b} \div \frac{c}{d} = \frac{a\,d}{b\,c}}$.
- Fraction de fraction : $\boldsymbol{\dfrac{a}{c/d} = \dfrac{ad}{c}}$.
- Priorités : parenthèses → produits et quotients → sommes et différences.
- Les unités dérivées du SI sont des fractions : kg/m³, N = kg·m/s², J = kg·m²/s² ; on convertit haut et bas séparément (1 g/cm³ = 1000 kg/m³).
- Image mentale : des parts de tailles égales ; changer de découpage ne change pas la quantité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Raccourcir une fraction | facteur commun haut et bas | Exercice 1 |
| Comparer deux fractions | même dénominateur, puis numérateurs (ou produit en croix) | Exercice 1 |
| Ajouter / retrancher | dénominateur commun, $\frac{ad \pm cb}{bd}$ | Exercices 2 et 4 |
| Multiplier / « prendre une fraction de » | $\frac{ac}{bd}$, « de » = × | Exercices 3 et 5 |
| Diviser par une fraction | multiplier par l'inverse | Exercice 3 |
| Aplatir une fraction de fraction | $\frac{a}{c/d} = \frac{ad}{c}$ | Exercice 7 |
| Convertir une unité composée (g/cm³ → kg/m³) | convertir haut et bas, puis diviser | Le regard du SI, Exercice 6 |
| Refermer un bilan de parts | les parts d'un même partage somment à 1 | Exercices 5 et 6 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Additionner et soustraire des fractions](https://www.youtube.com/results?search_query=yvan+monka+additionner+fractions+3%C3%A8me)
- [Vidéo — Yvan Monka : Multiplier et diviser des fractions](https://www.youtube.com/results?search_query=yvan+monka+multiplier+diviser+fractions)
- [Mathovore — Fractions 3e (calcul fractionnaire)](https://mathovore.fr/le-calcul-fractionnaire-cours-maths-287)
- [BIPM — Les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
