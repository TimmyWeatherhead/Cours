---
id: Timmy-MAT-ALG-ECAL-001
titre: Équations et calcul littéral : remonter une formule
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, équations, calcul littéral, inverser une formule, vitesse de coupe]
ordre: 1
resume: Une formule se lit dans les deux sens : dans l'un elle calcule, dans l'autre on la résout en défaisant les opérations dans l'ordre inverse. À l'atelier, c'est trouver la fréquence de broche ou le diamètre à partir d'une vitesse de coupe imposée.
---

> **Fil rouge 5 (logique & algorithmique)** · **Point de départ du fil** · **Vient de** : [proportionnalité et fonctions](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [boucles et organigrammes](algorithmique-boucles.md) → [dichotomie](dichotomie.md) → [moindres carrés](moindres-carres.md), réglage des machines

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · calcul littéral, équations du premier degré, formules littérales

# Ce que la notion représente

## Une formule est une machine à calculer

À l'atelier, la vitesse de coupe se calcule avec

$$V_c = \frac{\pi \times D \times N}{1000}$$

($V_c$ en m/min, $D$ le diamètre en mm, $N$ la fréquence de rotation en tr/min). On peut voir cette formule comme une **chaîne de machines** : on entre $D$, on multiplie par $\pi$, puis par $N$, puis on divise par 1000, et le résultat sort. Dans ce sens, il suffit de faire les opérations dans l'ordre.

Mais souvent, la question est posée **à l'envers**. Le fabricant d'outils impose la vitesse de coupe ; la machine tourne à une fréquence donnée ; on cherche le diamètre. On connaît la sortie, on cherche l'entrée.

::: facile
Une formule est comme une **machine**.
On entre des nombres.
La machine fait des calculs dans l'ordre.
Elle donne un résultat.
Parfois, on connaît le résultat et on cherche un nombre du départ.
:::

## Résoudre, c'est faire marcher la machine à l'envers

Pour remonter la chaîne, on **défait** chaque opération par l'opération contraire : une multiplication se défait par une division, une addition par une soustraction. Et on les défait **dans l'ordre inverse** : la dernière opération faite est la première défaite, comme on enlève d'abord ses chaussures avant ses chaussettes.

![1. Le calcul en avant : D = 47,7 mm, × π, × 1200, ÷ 1000, donne Vc ≈ 180 m/min. 2. Le calcul à l'envers : Vc = 180, × 1000, ÷ 1200, ÷ π, redonne D ≈ 47,7 mm](img/equations-machine.svg)

::: facile
On fait marcher la machine à l'envers.
Une multiplication se défait par une division.
Une addition se défait par une soustraction.
On défait les calculs du dernier au premier.
:::

## Une équation est une balance

Une **équation** est une égalité dans laquelle figure un nombre inconnu, désigné par une lettre, l'**inconnue**. **Résoudre** l'équation, c'est trouver toutes les valeurs de l'inconnue pour lesquelles l'égalité est vraie : ce sont les **solutions**.

Une égalité est une balance en équilibre. On peut faire n'importe quelle opération, à condition de la faire **sur les deux plateaux** : l'équilibre est conservé. Par exemple :

$$2x + 5 = 13 \iff 2x = 13 - 5 = 8 \iff x = \frac{8}{2} = 4$$

![La balance 2x + 5 = 13 : 1. deux boîtes x et 5 unités à gauche, 13 unités à droite. 2. On retire 5 unités de chaque côté : 2x = 8. 3. On partage chaque côté en deux : x = 4](img/equations-balance.svg)

```mermaid
flowchart TB
    F["Formule<br/>Vc = π D N / 1000"] --> A["En avant<br/>je calcule Vc"]
    F --> R["À l'envers<br/>je cherche D ou N"]
    R --> O["Défaire<br/>ordre inverse"]
    R --> B["Balance<br/>deux côtés"]
    O --> V["Vérifier<br/>en avant"]
    B --> V
```

> **À retenir** : résoudre, ce n'est pas une recette magique, c'est **rembobiner le calcul**. Ce geste, « je connais le résultat, je cherche l'entrée », est le point de départ de tout le fil : quand on ne pourra plus rembobiner à la main, un algorithme le fera par essais.

::: facile
Une **équation** contient un nombre inconnu, écrit avec une lettre.
Une équation est comme une **balance** en équilibre.
On fait la même opération des 2 côtés.
La balance reste en équilibre.
On trouve la valeur de l'inconnue : on **résout** l'équation.
:::

# Les formules

## L'équation du premier degré

Une équation de la forme $ax + b = c$, où $a$, $b$, $c$ sont des nombres connus et $a \neq 0$, est une **équation du premier degré** d'inconnue $x$. On défait d'abord l'addition, puis la multiplication :

$$ax + b = c$$

$$ax = c - b$$

$$x = \frac{c - b}{a}$$

Par exemple, pour $2x + 5 = 13$ : $2x = 13 - 5 = 8$, puis

$$x = \frac{8}{2} = 4$$

**Ce que cela représente.**

- **Données.** La droite $y = ax + b$, représentation graphique de la fonction affine $x \mapsto ax + b$, et la droite horizontale $y = c$.
- **Méthode.** On part de la hauteur $c$, on rejoint la droite, on descend sur l'axe des abscisses : on cherche l'**antécédent** $x$ de $c$, tel que $ax + b = c$.
- **Résultat.** Pour $y = 2x + 5$ et $y = 13$ : $2x + 5 = 13 \iff x = 4$, point d'intersection $(4 \,;\, 13)$.
- **Interprétation.** Résoudre $ax + b = c$, c'est lire la droite **à l'envers** : la solution est l'**abscisse du point où elles se croisent**.

![La droite y = 2x + 5 et la ligne y = 13 se croisent au point (4 ; 13) : la solution de 2x + 5 = 13 est x = 4](img/equations-droite.svg)

::: demonstration La solution de ax + b = c

**Données.** Trois nombres connus $a$, $b$ et $c$, avec $a \neq 0$.

**On cherche.** Tous les nombres $x$ tels que $ax + b = c$.

**Raisonnement.** Démonstration directe : on suppose que $x$ est une solution et on trouve sa seule valeur possible ; puis on vérifie que cette valeur convient.

**Étape 1, retirer $b$.** Si deux nombres sont égaux, ils restent égaux quand on leur retire le même nombre :

$$ax + b - b = c - b$$

À gauche, $b - b = 0$. Il reste :

$$ax = c - b$$

**Étape 2, diviser par $a$.** Le nombre $a$ n'est pas nul, donc on peut diviser les deux membres par $a$ :

$$\frac{ax}{a} = \frac{c - b}{a}$$

À gauche, la multiplication par $a$ et la division par $a$ se défont :

$$x = \frac{c - b}{a}$$

Une solution, s'il y en a une, a donc forcément cette valeur.

**Étape 3, vérifier.** On remplace $x$ par cette valeur dans le membre de gauche :

$$a \times \frac{c - b}{a} + b = c - b + b = c$$

L'égalité est vraie : cette valeur est bien une solution.

**Conclusion.** L'équation $ax + b = c$ a une seule solution, $x = \frac{c - b}{a}$. La condition $a \neq 0$ est indispensable, car on ne divise jamais par 0.

**Source.** [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026, « Résoudre une équation du premier degré du type ax + b = c » et « Pratiquer un raisonnement par analyse-synthèse »](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf)

:::

## L'inconnue des deux côtés

Comparer deux devis ou deux machines mène souvent à une équation où $x$ figure dans **les deux membres**. Si $a \neq c$ :

$$ax + b = cx + d$$

La solution est alors :

$$x = \frac{d - b}{a - c}$$

**Ce que cela représente.**

- **Données.** Deux droites, $y = ax + b$ et $y = cx + d$ : par exemple deux tarifs, avec des frais fixes $b$ et $d$, et un prix par pièce $a$ et $c$.
- **Méthode.** On cherche l'abscisse où les deux droites ont la même hauteur, $ax + b = cx + d$.
- **Résultat.** Pour $8x + 120 = 6x + 200$, on obtient :

  $$x = \frac{200 - 120}{8 - 6} = 40$$

- **Interprétation.** L'écart de départ, $d - b$, est rattrapé de $a - c$ à chaque pièce : on divise l'un par l'autre. L'exercice 4 dessine ces deux droites.

::: demonstration La solution de ax + b = cx + d

**Données.** Quatre nombres connus $a$, $b$, $c$ et $d$, avec $a \neq c$.

**On cherche.** Tous les nombres $x$ tels que $ax + b = cx + d$.

**Raisonnement.** Démonstration directe : on regroupe les $x$ d'un seul côté pour retrouver l'équation de la partie précédente.

**Étape 1, retirer $cx$.** On retire le même nombre $cx$ aux deux membres :

$$ax - cx + b = d$$

**Étape 2, mettre $x$ en facteur.** La distributivité donne $ax - cx = (a - c)\,x$, donc :

$$(a - c)\,x + b = d$$

**Étape 3, reconnaître une équation connue.** Le nombre $a - c$ n'est pas nul, car $a \neq c$. On retire $b$, puis on divise par $a - c$ :

$$x = \frac{d - b}{a - c}$$

**Étape 4, vérifier.** Pour cette valeur, $(a - c)\,x = d - b$. On ajoute $cx + b$ aux deux membres, et on retrouve l'équation de départ :

$$ax + b = cx + d$$

**Conclusion.** Si $a \neq c$, il y a une seule solution. Si $a = c$, les deux droites sont parallèles : il n'y a aucune solution quand $b \neq d$, et tous les nombres conviennent quand $b = d$.

**Source.** [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026, « Résoudre une équation du premier degré du type ax + b = c » et « Pratiquer un raisonnement par analyse-synthèse »](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf)

:::

## Inverser une formule à plusieurs lettres

Une formule d'atelier relie plusieurs grandeurs. On peut l'inverser pour **n'importe laquelle** d'entre elles, avec la même méthode. Partant de $V_c = \frac{\pi D N}{1000}$, on multiplie les deux côtés par 1000, puis on divise par ce qui accompagne la lettre cherchée :

$$N = \frac{1000 \times V_c}{\pi \times D}$$

$$D = \frac{1000 \times V_c}{\pi \times N}$$

**Ce que cela représente.**

- **Données.** Une vitesse de coupe imposée, $V_c = 180$ m/min ; deux outils, $D = 20$ mm et $D = 50$ mm.
- **Méthode.** La formule de $N$ donne $D \times N = 1000\,V_c / \pi$, constant : $N$ et $D$ sont **inversement proportionnels**.
- **Résultat.** On obtient (dessin) :

  $$N = \frac{180\,000}{\pi \times 20} \approx 2865 \text{ tr/min} \qquad N = \frac{180\,000}{\pi \times 50} \approx 1146 \text{ tr/min}$$

- **Interprétation.** **Plus le diamètre est grand, plus il faut tourner lentement.** La courbe est une **hyperbole** (étudiée en Seconde avec la fonction inverse).

![La courbe N = 180 000 / (π D) pour D de 10 à 100 mm, à Vc = 180 m/min : 2865 tr/min pour D = 20 mm, 1146 tr/min pour D = 50 mm](img/equations-hyperbole.svg)

::: demonstration Isoler N, puis D, dans la vitesse de coupe

**Données.** La formule $V_c = \frac{\pi \times D \times N}{1000}$, avec un diamètre $D$ et une fréquence $N$ strictement positifs.

**On cherche.** Une formule qui donne $N$ quand on connaît $V_c$ et $D$, puis une formule qui donne $D$ quand on connaît $V_c$ et $N$.

**Raisonnement.** Démonstration directe : on traite la lettre cherchée comme l'inconnue, et toutes les autres comme des nombres connus.

**Étape 1, défaire la division par 1000.** On multiplie les deux membres par 1000 :

$$1000 \times V_c = \pi \times D \times N$$

**Étape 2, isoler $N$.** Le produit $\pi \times D$ n'est pas nul, car $D > 0$. On divise les deux membres par ce produit :

$$N = \frac{1000 \times V_c}{\pi \times D}$$

**Étape 3, isoler $D$.** On repart de l'égalité de l'étape 1. Le produit $\pi \times N$ n'est pas nul, car $N > 0$. On divise les deux membres par ce produit :

$$D = \frac{1000 \times V_c}{\pi \times N}$$

**Étape 4, vérifier en avant.** On remplace $N$ par son expression dans la formule de départ. Les facteurs $\pi \times D$ et 1000 se simplifient :

$$\frac{\pi \times D}{1000} \times \frac{1000 \times V_c}{\pi \times D} = V_c$$

**Conclusion.** Les deux formules viennent de la même égalité, $\pi \times D \times N = 1000 \times V_c$. Avec $V_c$ en m/min et $D$ en mm, la fréquence $N$ est en tr/min.

**Source.** [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026, « Résoudre une équation du premier degré du type ax + b = c » et « Pratiquer un raisonnement par analyse-synthèse »](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf)

:::

| Je connais | Je cherche | Je fais |
|---|---|---|
| $D$ et $N$ | $V_c$ | calcul direct, $V_c = \frac{\pi D N}{1000}$ |
| $V_c$ et $D$ | $N$ | $N = \frac{1000\,V_c}{\pi D}$ |
| $V_c$ et $N$ | $D$ | $D = \frac{1000\,V_c}{\pi N}$ |

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x$ | l'inconnue, la valeur cherchée | le diamètre à dresser |
| $a$, $b$, $c$ | les nombres connus | coefficients d'une formule |
| $V_c$ | vitesse de coupe (m/min) | 180 m/min pour un acier |
| $N$ | fréquence de rotation (tr/min) | 1200 tr/min au mandrin |
| $D$ | diamètre (mm) | diamètre de la pièce ou de la fraise |

## Le regard du Système international

D'où vient le 1000 de la formule ? Des unités. À l'atelier, le diamètre se lit en millimètres et la vitesse de coupe en mètres par minute. Les unités de base du Système international (SI) sont le mètre et la seconde. La minute n'est pas une unité SI, mais son usage avec le SI est accepté.

| Grandeur | Unité d'atelier | Unité SI | Passage |
|---|---|---|---|
| diamètre $D$ | mm | m | diviser par 1000 |
| fréquence de rotation $N$ | tr/min | tr/s, noté s⁻¹ | diviser par 60 |
| vitesse de coupe $V_c$ | m/min | m/s | diviser par 60 |
| produit $\pi \times D \times N$ | mm/min | m/s | diviser par 1000, puis par 60 |

- **Contrôle des unités.** Le nombre $\pi$ et le tour n'ont pas d'unité. Le produit d'une longueur par une fréquence donne donc une longueur par durée : c'est bien une vitesse.
- **Sans facteur en unités SI.** Avec $D$ en mètres et $N$ en tours par seconde, la formule devient simplement $V_c = \pi \times D \times N$, en m/s.
- **Exemple.** Une vitesse de 180 m/min vaut $180 / 60 = 3$ m/s : la vitesse d'un coureur à pied tranquille.

Les unités et leurs usages sont définis dans la [brochure sur le SI du Bureau international des poids et mesures](https://www.bipm.org/fr/publications/si-brochure).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>(fil 1)"] --> N["Remonter<br/>une formule"]
    N --> B["Boucles :<br/>essayer des valeurs"]
    B --> D["Dichotomie :<br/>encadrer"]
    D --> M["Moindres carrés :<br/>ajuster"]
```

Le fil 1 a donné la [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md), la formule la plus simple ($y = kx$, qu'on inverse en $x = \frac{y}{k}$). Ce cours généralise le geste à toutes les formules qu'on sait défaire opération par opération.

Mais certaines équations ne se défont pas à la main. La suite du fil répond au même besoin, « je connais la sortie, je cherche l'entrée », avec des moyens de plus en plus puissants :

- **[Boucles](algorithmique-boucles.md).** Elles essaient des valeurs une à une.
- **[Dichotomie](dichotomie.md).** Elle encadre la solution en coupant l'intervalle en deux.
- **[Moindres carrés](moindres-carres.md).** Ils trouvent les paramètres d'un modèle à partir de mesures.

# Bonnes pratiques

- **Nommer l'inconnue avec son unité.** Écrire « $D$, diamètre en mm » avant de commencer : la moitié des erreurs vient d'une unité oubliée.
- **Garder les lettres le plus longtemps possible.** On isole d'abord la lettre cherchée, on remplace par les valeurs ensuite, une seule fois. Si une donnée change, la formule reste bonne.
- **Écrire une opération par ligne.** On note à côté ce qu'on fait des deux côtés : « − 6 », « ÷ 4 ». Une erreur se retrouve alors d'un coup d'œil.
- **Arrondir à la fin.** Un arrondi au milieu du calcul se répercute sur tout le reste.
- **Recalculer en avant.** Remettre la valeur trouvée dans la formule de départ prend 10 secondes et détecte presque toutes les fautes.

# Exemple travaillé

**Quel diamètre dresser ?** Un acier se tourne à $V_c = 180$ m/min. Le mandrin est réglé à $N = 1200$ tr/min. À quel diamètre la vitesse de coupe est-elle exactement celle demandée ?

**Étape 1, écrire l'équation.** On remplace ce qu'on connaît :

$$180 = \frac{\pi \times D \times 1200}{1000}$$

**Étape 2, défaire la division par 1000.** On multiplie les deux côtés par 1000 :

$$180\,000 = \pi \times 1200 \times D \approx 3770 \times D$$

**Étape 3, défaire la multiplication.** On divise les deux côtés par $\pi \times 1200$ :

$$D = \frac{180\,000}{\pi \times 1200} \approx 47{,}7 \text{ mm}$$

**Étape 4, vérifier en avant.** On recalcule la vitesse de coupe avec $D = 47{,}7$ :

$$V_c = \frac{\pi \times 47{,}7 \times 1200}{1000} \approx 179{,}8 \text{ m/min} \;✓$$

L'écart de 0,2 m/min vient de l'arrondi de $D$ au dixième.

```python run
import math
Vc, N = 180, 1200
D = 1000 * Vc / (math.pi * N)
print(f"D = {D:.2f} mm".replace(".", ","))
print(f"vérification : Vc = {math.pi * D * N / 1000:.1f} m/min".replace(".", ","))
```

![La droite Vc = π × D × 1200 / 1000 ≈ 3,77 D pour D de 0 à 80 mm, et la ligne Vc = 180 m/min : elles se croisent en D ≈ 47,7 mm](img/equations-graphe-ex.svg)

**Sur le graphe.**

- **Droite.** À $N = 1200$ tr/min fixé, $V_c$ est **proportionnelle** à $D$ : une droite qui passe par l'origine, de coefficient directeur :

  $$\frac{\pi \times 1200}{1000} \approx 3{,}77$$

- **Lecture.** On part de $V_c = 180$ sur l'axe vertical, on rejoint la droite, on descend : $D = 180 / 3{,}77 \approx 47{,}7$ mm.
- **Interprétation.** C'est exactement le calcul de l'étape 3, lu sur le dessin.

**Étape 5, interpréter.** En tournage, le diamètre diminue à chaque passe. Si la fréquence reste à 1200 tr/min, la vitesse de coupe baisse avec lui. Sur une pièce de 30 mm, elle ne vaudrait plus que $3{,}77 \times 30 \approx 113$ m/min.

# Pièges classiques

> **Piège classique** : défaire dans le mauvais ordre. Dans $2x + 5 = 13$, diviser d'abord par 2 donne $x + 2{,}5 = 6{,}5$, donc $x = 4$ : ça marche, mais à condition de diviser **aussi** le 5. Celui qui écrit $x + 5 = 6{,}5$ trouve $x = 1{,}5$, faux. Défaire d'abord l'addition, puis la multiplication, évite le piège.

> **Piège n°2** : ne faire l'opération que d'un côté. Passer de $3x - 7 = 14$ à $3x = 14$ en « effaçant » le $-7$ casse la balance et donne $x = 4{,}67$ au lieu de 7. Toute opération se fait sur les deux côtés : ici, ajouter 7 des deux côtés.

> **Piège n°3** : se tromper d'unités en remontant. $V_c$ est en m/min et $D$ en mm : c'est le facteur 1000 qui fait le pont. Si on l'oublie, on trouve $D \approx 0{,}048$, un diamètre en mètres pris pour des millimètres. Le contrôle : recalculer en avant, comme à l'étape 4.

> **Piège n°4** : perdre un signe ou une parenthèse. Dans $5(x + 3) = 40$, écrire $5x + 3 = 40$ donne $x = 7{,}4$ au lieu de 5. Le 5 multiplie **toute** la parenthèse : on développe en $5x + 15 = 40$, ou on divise d'abord les deux côtés par 5.

> **Piège n°5** : croire que tout double. Une pièce facturée $4x + 6$ euros coûte 30 € pour 6 minutes, mais 54 € pour 12 minutes, et non 60 €. Les 6 € de matière ne se paient qu'une fois. On ne fait une règle de trois que si la formule n'a pas de terme ajouté, comme $V_c$ en fonction de $D$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le prix d'une pièce usinée

**Difficulté : 1/5**

**Énoncé.** Un atelier facture une pièce 6 € de matière, plus 4 € par minute d'usinage. Une pièce a été facturée 30 €. On note $x$ la durée d'usinage, en minutes.

1. Écrire l'équation qui traduit la facture.
2. La résoudre.
3. Vérifier le résultat.

**Solution**

1. **Mise en équation.** $4x + 6 = 30$.
2. **Résolution.** On retire 6 des deux côtés : $4x = 24$. On divise les deux côtés par 4 : $x = 6$. L'usinage a duré 6 minutes.
3. **Vérification.** $4 \times 6 + 6 = 24 + 6 = 30$ ✓.

::: demonstration

**Données.** Prix de la matière $b = 6$ € ; prix d'une minute d'usinage $a = 4$ € ; facture $P = 30$ €.

**On cherche.** La durée $x$ d'usinage, en minutes.

**Raisonnement.** Démonstration directe : on traduit la facture par une équation avec des lettres, on isole $x$, puis on remplace les lettres par leurs valeurs.

**Étape 1, l'équation.** La facture est la matière plus le prix d'une minute fois la durée :

$$ax + b = P$$

**Étape 2, on retire $b$ des deux côtés.**

$$ax = P - b$$

**Étape 3, on divise les deux côtés par $a$, qui n'est pas nul.**

$$x = \frac{P - b}{a}$$

**Étape 4, application numérique.**

$$x = \frac{30 - 6}{4} = \frac{24}{4} = 6$$

**Conclusion.** L'usinage a duré 6 minutes.

:::

```python run
MATERIAL = 6        # €
PER_MINUTE = 4      # € par minute
INVOICE = 30        # €

minutes = (INVOICE - MATERIAL) / PER_MINUTE
print(f"durée : {minutes:g} min")
check = PER_MINUTE * minutes + MATERIAL
print(f"vérification : {check:g} € ; juste : {'oui' if check == INVOICE else 'non'}")
```

![Exercice 1 : la droite y = 4x + 6 (prix en euros selon la durée d'usinage x en minutes) et la ligne y = 30 se croisent au point (6 ; 30) : la solution de 4x + 6 = 30 est x = 6 min](img/equations-prix.svg)

**Sur le graphe.**

- **Droite bleue.** Le prix selon la durée : elle part de 6 €, la matière seule, et monte de 4 € par minute.
- **Ligne rouge.** La facture, 30 €.
- **Point vert.** Le croisement se lit sur l'axe horizontal : $x = 6$ minutes.
- **Interprétation.** Résoudre l'équation, c'est lire la droite à l'envers : du prix vers la durée.

## Exercice 2 — Trois équations

**Difficulté : 2/5**

Résoudre :

1. $3x - 7 = 14$
2. $\frac{x}{4} + 2 = 9$
3. $5(x + 3) = 40$

**Solution**

1. **Défaire la soustraction, puis la multiplication.**

   $$3x = 14 + 7 = 21 \qquad x = \frac{21}{3} = 7$$

   Vérification : $3 \times 7 - 7 = 14$ ✓.

2. **Défaire l'addition, puis la division.**

   $$\frac{x}{4} = 9 - 2 = 7 \qquad x = 7 \times 4 = 28$$

   Vérification :

   $$\frac{28}{4} + 2 = 9 \;✓$$

3. **Défaire la multiplication par 5 en premier**, puisque c'est la dernière opération faite (la parenthèse est calculée avant) :

   $$x + 3 = \frac{40}{5} = 8 \qquad x = 8 - 3 = 5$$

   Vérification : $5 \times (5 + 3) = 40$ ✓.

::: demonstration

**Données.** Les équations 1, 2 et 3 de l'énoncé, de la forme $ax - b = c$, $\frac{x}{a} + b = c$ et $a(x + b) = c$, avec $a \neq 0$.

**On cherche.** La solution de chaque équation.

**Raisonnement.** Démonstration directe : on résout chaque forme avec des lettres, en faisant la même opération aux deux membres, puis on remplace les lettres.

**Étape 1, la forme $ax - b = c$.** On ajoute $b$ aux deux membres, puis on les divise par $a$ :

$$x = \frac{c + b}{a}$$

**Étape 2, la forme $\frac{x}{a} + b = c$.** On soustrait $b$ aux deux membres :

$$\frac{x}{a} = c - b$$

On multiplie ensuite les deux membres par $a$ :

$$x = a \times (c - b)$$

**Étape 3, la forme $a(x + b) = c$.** La multiplication par $a$ est la dernière opération faite, donc la première défaite. On divise les deux membres par $a$ :

$$x + b = \frac{c}{a}$$

On soustrait ensuite $b$ aux deux membres :

$$x = \frac{c}{a} - b$$

**Étape 4, application numérique.** Pour $3x - 7 = 14$, on a $a = 3$, $b = 7$ et $c = 14$ :

$$x = \frac{14 + 7}{3} = \frac{21}{3} = 7$$

Pour l'équation où $x$ est divisé par 4, puis augmenté de 2 pour donner 9, on a $a = 4$, $b = 2$ et $c = 9$ :

$$x = 4 \times (9 - 2) = 4 \times 7 = 28$$

Pour $5(x + 3) = 40$, on a $a = 5$, $b = 3$ et $c = 40$ :

$$x = \frac{40}{5} - 3 = 8 - 3 = 5$$

**Conclusion.** Les solutions sont respectivement 7, 28 et 5.

:::

```python run
for nom, f, x in (("3x − 7", lambda x: 3 * x - 7, 7), ("x/4 + 2", lambda x: x / 4 + 2, 28), ("5(x + 3)", lambda x: 5 * (x + 3), 5)):
    print(f"x = {x} : {nom} = {f(x):g}")
```

![Trois graphes : 1. la droite y = 3x − 7 coupe y = 14 en x = 7. 2. la droite y = x/4 + 2 coupe y = 9 en x = 28. 3. la droite y = 5(x + 3) coupe y = 40 en x = 5](img/equations-graphe-ex1.svg)

**Sur le graphe.**

- **Lecture.** Chaque équation est une droite coupée par une ligne horizontale ; on lit les solutions $x = 7$, $x = 28$ et $x = 5$ sur l'axe horizontal.
- **Panneau 2.** La droite monte lentement (coefficient directeur $1/4$) : il faut aller jusqu'à $x = 28$ pour atteindre $y = 9$.
- **Panneau 3.** La droite monte vite (coefficient directeur 5) : la solution arrive tôt.
- **Interprétation.** Plus le coefficient directeur est petit, plus la solution est loin.

## Exercice 3 — Remonter une chaîne de formules

**Difficulté : 3/5**

Un ressort suit la loi $F = k \times x$, avec une raideur $k = 25$ N/mm. On mesure une force de valeur $F = 180$ N. Dans le mécanisme, l'allongement $x$ du ressort vaut le quart du débattement $d$ de la pédale : $x = \frac{d}{4}$.

1. Calculer l'allongement $x$.
2. En déduire le débattement $d$.

**Solution**

1. **Inverser la loi du ressort.** On divise les deux côtés par $k$ :

   $$x = \frac{F}{k} = \frac{180}{25} = 7{,}2 \text{ mm}$$

2. **Inverser la seconde formule.** On multiplie les deux côtés par 4 :

   $$d = 4 \times x = 4 \times 7{,}2 = 28{,}8 \text{ mm}$$

   Vérification en avant :

   $$x = \frac{28{,}8}{4} = 7{,}2\text{ mm}$$

   puis $F = 25 \times 7{,}2 = 180$ N ✓.

::: demonstration

**Données.** $F = k \times x$ avec $k = 25$ N/mm et $F = 180$ N ; $x = \frac{d}{4}$.

**On cherche.** L'allongement $x$, puis le débattement $d$.

**Raisonnement.** Démonstration directe : on isole $x$ dans la loi du ressort, puis $d$ dans la relation du levier, avant de remplacer.

**Étape 1, isoler l'allongement.** On divise les deux membres de $F = k \times x$ par $k$, qui n'est pas nul :

$$x = \frac{F}{k}$$

**Étape 2, isoler le débattement.** On multiplie les deux membres de $x = \frac{d}{4}$ par 4 :

$$d = 4 \times x$$

On remplace $x$ par l'expression de l'étape 1 :

$$d = \frac{4 \times F}{k}$$

**Étape 3, application numérique.** On calcule l'allongement :

$$x = \frac{180}{25} = 7{,}2 \text{ mm}$$

puis le débattement :

$$d = \frac{4 \times 180}{25} = 28{,}8 \text{ mm}$$

**Conclusion.** L'allongement vaut 7,2 mm et le débattement de la pédale 28,8 mm. L'unité est bonne : des newtons divisés par des newtons par millimètre donnent des millimètres.

:::

```python run
k, F = 25, 180
x = F / k
d = 4 * x
print(f"x = {x:g} mm ; d = {d:.1f} mm ; contrôle : F = {k * d / 4:g} N".replace(".", ","))
```

![1. La droite F = 25 x : la force de 180 N correspond à x = 7,2 mm. 2. La droite x = d / 4 : l'allongement 7,2 mm correspond à d = 28,8 mm](img/equations-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** De $F = 180$ N sur l'axe vertical à $x = 180 / 25 = 7{,}2$ mm sur l'axe horizontal.
- **Panneau 2.** Ces 7,2 mm deviennent la hauteur de départ : $d = 4 \times 7{,}2 = 28{,}8$ mm.
- **Interprétation.** Une chaîne de formules se remonte **étage par étage**, en commençant par le dernier.

## Exercice 4 — Choisir un sous-traitant

**Difficulté : 3/5**

**Énoncé.** Deux sous-traitants proposent de traiter des pièces en surface. Le sous-traitant A demande 120 € de frais fixes, puis 8 € par pièce. Le sous-traitant B demande 200 € de frais fixes, puis 6 € par pièce. On note $n$ le nombre de pièces.

1. Écrire le prix de chaque sous-traitant en fonction de $n$.
2. Pour quel nombre de pièces les deux prix sont-ils égaux ?
3. Quel sous-traitant choisir pour 25 pièces ? Pour 60 pièces ?

**Solution**

1. **Les prix.** A : $120 + 8n$ ; B : $200 + 6n$.
2. **Égalité.** On résout $120 + 8n = 200 + 6n$. On retire $6n$ des deux côtés : $120 + 2n = 200$. On retire 120 : $2n = 80$. On divise par 2 : $n = 40$. Les deux prix valent alors 440 €.
3. **Choix.** Pour 25 pièces, A coûte 320 € et B 350 € : on choisit A. Pour 60 pièces, A coûte 600 € et B 560 € : on choisit B.

::: demonstration

**Données.** Sous-traitant A : frais fixes $f_A = 120$ €, prix d'une pièce $p_A = 8$ €. Sous-traitant B : frais fixes $f_B = 200$ €, prix d'une pièce $p_B = 6$ €.

**On cherche.** Le nombre $n$ de pièces pour lequel les prix sont égaux, puis le meilleur choix pour 25 et 60 pièces.

**Raisonnement.** Démonstration directe : on écrit l'égalité des deux prix avec des lettres et on regroupe les $n$ d'un seul côté.

**Étape 1, l'équation.**

$$f_A + p_A\,n = f_B + p_B\,n$$

**Étape 2, on retire $p_B\,n$, puis $f_A$ des deux côtés.**

$$(p_A - p_B)\,n = f_B - f_A$$

**Étape 3, on divise par $p_A - p_B$, qui n'est pas nul.**

$$n = \frac{f_B - f_A}{p_A - p_B}$$

**Étape 4, application numérique.**

$$n = \frac{200 - 120}{8 - 6} = \frac{80}{2} = 40$$

Contrôle : $120 + 8 \times 40 = 440$ et $200 + 6 \times 40 = 440$.

**Étape 5, les deux commandes.** Pour 25 pièces : $120 + 8 \times 25 = 320$ € et $200 + 6 \times 25 = 350$ €. Pour 60 pièces : $120 + 8 \times 60 = 600$ € et $200 + 6 \times 60 = 560$ €.

**Conclusion.** Les prix sont égaux pour 40 pièces ; en dessous, A est moins cher, au-dessus, B est moins cher.

:::

```python run
FIXED_A, UNIT_A = 120, 8    # €
FIXED_B, UNIT_B = 200, 6    # €

break_even = (FIXED_B - FIXED_A) / (UNIT_A - UNIT_B)
print(f"prix égaux pour n = {break_even:g} : {FIXED_A + UNIT_A * break_even:g} €")
for parts in (25, 60):
    price_a = FIXED_A + UNIT_A * parts
    price_b = FIXED_B + UNIT_B * parts
    choice = "A" if price_a < price_b else "B"
    print(f"{parts} pièces : A {price_a} €, B {price_b} € : on choisit {choice}")
```

![Exercice 4 : prix des deux sous-traitants selon le nombre n de pièces, de 0 à 80 ; A : 120 + 8n (bleu) ; B : 200 + 6n (orange) ; les droites se croisent en n = 40, pour 440 € ; au-delà, B est moins cher](img/equations-tarifs.svg)

**Sur le graphe.**

- **Au départ.** La droite orange part plus haut : B a les frais fixes les plus élevés.
- **Pentes.** La droite bleue monte plus vite : A fait payer chaque pièce plus cher.
- **Point vert.** Les droites se croisent en $n = 40$, à 440 €.
- **Interprétation.** Pour une petite série, on choisit A ; au-delà de 40 pièces, B devient moins cher.

## Exercice 5 — Régler l'avance d'une fraise

**Difficulté : 4/5**

**Énoncé.** En fraisage, la vitesse d'avance $V_f$ (en mm/min) se calcule par $V_f = f_z \times z \times N$, où $f_z$ est l'avance par dent (en mm), $z$ le nombre de dents et $N$ la fréquence de rotation (en tr/min). On doit usiner une rainure de 240 mm en 15 secondes, avec une fraise à 3 dents qui tourne à 6 400 tr/min.

1. Convertir 15 secondes en minutes, puis calculer la vitesse d'avance $V_f$ nécessaire.
2. Isoler $f_z$ dans la formule.
3. Calculer $f_z$. Le fabricant conseille au plus 0,08 mm par dent : le réglage convient-il ?

**Solution**

1. **Vitesse d'avance.** $15 \text{ s} = 0{,}25$ min, donc $V_f = 240 / 0{,}25 = 960$ mm/min.
2. **Isoler $f_z$.** On divise les deux côtés par $z \times N$ : $f_z = V_f / (z \times N)$.
3. **Avance par dent.** $f_z = 960 / (3 \times 6\,400) = 960 / 19\,200 = 0{,}05$ mm. C'est moins que 0,08 mm : le réglage convient.

::: demonstration

**Données.** Longueur $\ell = 240$ mm ; durée $t = 15$ s ; $z = 3$ dents ; $N = 6\,400$ tr/min ; avance par dent conseillée : au plus 0,08 mm.

**On cherche.** $V_f$, puis $f_z$.

**Raisonnement.** Démonstration directe : une vitesse est une longueur divisée par une durée ; puis on isole $f_z$ en divisant les deux membres par le même nombre non nul.

**Étape 1, la vitesse d'avance.** La fraise parcourt la longueur $\ell$ pendant la durée $t$ :

$$V_f = \frac{\ell}{t}$$

**Étape 2, isoler $f_z$.** On divise les deux membres de $V_f = f_z \times z \times N$ par $z \times N$, qui n'est pas nul :

$$f_z = \frac{V_f}{z \times N}$$

**Étape 3, l'unité de durée.** $V_f$ est en mm/min, donc $t$ doit être en minutes. Une minute compte 60 secondes : $15 / 60 = 0{,}25$ min.

**Étape 4, application numérique.**

$$V_f = \frac{240}{0{,}25} = 960 \text{ mm/min}$$

On remplace dans la formule de $f_z$ :

$$f_z = \frac{960}{3 \times 6\,400} = \frac{960}{19\,200} = 0{,}05 \text{ mm}$$

**Conclusion.** Il faut $V_f = 960$ mm/min, soit $f_z = 0{,}05$ mm par dent, sous la limite de 0,08 mm.

:::

```python run
LENGTH = 240        # mm
DURATION = 15       # s
TEETH = 3
SPEED = 6_400       # tr/min
MAX_FEED = 0.08     # mm par dent


def fr(value):
    return f"{value:g}".replace(".", ",")

feed_rate = LENGTH / (DURATION / 60)
tooth_feed = feed_rate / (TEETH * SPEED)
print(f"Vf = {fr(feed_rate)} mm/min ; fz = {fr(tooth_feed)} mm")
print(f"réglage possible : {'oui' if tooth_feed <= MAX_FEED else 'non'}")
```

![Exercice 5 : la vitesse d'avance Vf = 3 × 6 400 × fz = 19 200 fz (mm/min) pour fz de 0 à 0,08 mm/dent ; la ligne Vf = 960 mm/min la coupe en fz = 0,05 mm/dent](img/equations-avance.svg)

**Sur le graphe.**

- **Droite bleue.** À $z$ et $N$ fixés, $V_f$ est proportionnelle à $f_z$, avec le coefficient $3 \times 6\,400 = 19\,200$.
- **Ligne rouge.** La vitesse d'avance demandée, 960 mm/min.
- **Point vert.** On lit $f_z = 0{,}05$ mm, loin de la limite de 0,08 mm, au bout de l'axe.
- **Interprétation.** Inverser la formule, c'est lire la droite depuis l'axe vertical vers l'axe horizontal.

## Exercice 6 — Fréquence de broche d'une fraise réaffûtée

**Difficulté : 4/5**

**Énoncé.** On fraise de l'aluminium avec une fraise de diamètre 12 mm. Le fabricant impose $V_c = 250$ m/min. La broche de la machine ne dépasse pas 8000 tr/min.

![1. La fraise neuve de 12 mm et la même fraise réaffûtée à 11 mm, avec la vitesse de coupe à la périphérie. 2. Le calcul à l'envers : Vc = 250 m/min, × 1000, ÷ π, ÷ D, donne N](img/equations-fraise.svg)

1. Calculer la fréquence de rotation $N$ pour $D = 12$ mm.
2. Réaffûtée, la fraise ne mesure plus que 11 mm. Recalculer $N$. Que remarque-t-on ?
3. Jusqu'à quel diamètre peut-on réaffûter la fraise en gardant $V_c = 250$ m/min sur cette machine ?

**Solution**

1. **Fraise neuve.**

   $$N = \frac{1000 \times 250}{\pi \times 12} \approx 6631 \text{ tr/min}$$

2. **Fraise réaffûtée.**

   $$N = \frac{250\,000}{\pi \times 11} \approx 7234 \text{ tr/min}$$

   Le diamètre a baissé d'environ 8 %, et la fréquence a dû **monter** d'environ 9 % :

   $$\frac{11}{12} \approx 0{,}917 \qquad \frac{7234}{6631} \approx 1{,}091$$

   À vitesse de coupe imposée, $N$ et $D$ varient **en sens inverse** : leur produit reste constant.

3. **Diamètre minimal.** On inverse la formule pour $D$, avec la fréquence maximale :

   Application numérique, avec $1000 \times V_c = 250\,000$ :

   $$D = \frac{250\,000}{\pi \times 8000} \approx 9{,}95 \text{ mm}$$

   En dessous d'environ 10 mm, la broche ne tourne plus assez vite pour tenir 250 m/min. **Décision** : on peut réaffûter la fraise jusqu'à 10 mm ; plus petite, elle travaillera en dessous de la vitesse conseillée (moins bon état de surface en aluminium), ou elle ira sur une machine plus rapide.

::: demonstration

**Données.** $V_c = 250$ m/min ; $D_1 = 12$ mm, puis $D_2 = 11$ mm ; $N_{\max} = 8000$ tr/min.

**On cherche.** La fréquence $N$ pour chaque diamètre, puis le diamètre minimal.

**Raisonnement.** Démonstration directe : on isole $N$, puis $D$, dans la formule de la vitesse de coupe, avant de remplacer.

**Étape 1, isoler $N$.** On multiplie les deux membres de $V_c = \frac{\pi D N}{1000}$ par 1000, puis on les divise par $\pi D$ :

$$N = \frac{1000 \times V_c}{\pi \times D}$$

**Étape 2, isoler $D$.** On divise cette fois les deux membres par $\pi N$. Le plus petit diamètre correspond à la plus grande fréquence :

$$D_{\min} = \frac{1000 \times V_c}{\pi \times N_{\max}}$$

**Étape 3, application numérique pour la fraise neuve.**

$$N_1 = \frac{1000 \times 250}{\pi \times 12} \approx 6631 \text{ tr/min}$$

**Étape 4, application numérique pour la fraise réaffûtée.**

$$N_2 = \frac{1000 \times 250}{\pi \times 11} \approx 7234 \text{ tr/min}$$

**Étape 5, application numérique pour le diamètre minimal.**

$$D_{\min} = \frac{1000 \times 250}{\pi \times 8000} \approx 9{,}95 \text{ mm}$$

**Conclusion.** Il faut 6631 tr/min avec la fraise neuve et 7234 tr/min avec la fraise de 11 mm ; on peut la réaffûter jusqu'à environ 10 mm.

:::

```python run
from math import pi

Vc, N_max = 250, 8000
for D in (12, 11):
    print(f"D = {D} mm : N = {1000 * Vc / (pi * D):.0f} tr/min")
print(f"diamètre minimal : {1000 * Vc / (pi * N_max):.2f} mm".replace(".", ","))
```

![La courbe N = 250 000 / (π D) pour D de 6 à 20 mm : 6631 tr/min à 12 mm, 7234 tr/min à 11 mm ; la limite de broche 8000 tr/min coupe la courbe en D ≈ 9,95 mm](img/equations-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe.** L'hyperbole $N = 250\,000 / (\pi D)$, qui passe par les deux points calculés : 6631 tr/min à 12 mm, 7234 tr/min à 11 mm.
- **Ligne violette.** La limite de la broche, 8000 tr/min ; elle coupe la courbe en $D = 250\,000 / (8000\,\pi) \approx 9{,}95$ mm.
- **Interprétation.** À gauche de ce point, la courbe passe au-dessus de la limite : la machine ne suit plus.

**Remonter une formule ne sert pas qu'à trouver une valeur : en y mettant les limites de la machine, on trouve les limites du réglage.**

## Exercice 7 — Découper des plaques au laser ou au poinçon ? (exercice pivot : devis)

**Difficulté : 5/5**

**Énoncé.** Un client commande des plaques en forme de triangle rectangle : les côtés de l'angle droit mesurent 30 cm et 40 cm.

Deux procédés sont possibles. La découpe laser coûte 60 € de mise en route, puis 2 € par plaque et 5 € par mètre découpé. Le poinçonnage demande un outil à 300 €, puis 3 € par plaque.

![Exercice 7 : plaque en triangle rectangle, côtés de l'angle droit 30 cm et 40 cm, troisième côté inconnu (?) ; découpe laser : 60 € de mise en route, 2 € par pièce et 5 € par mètre découpé ; poinçonnage : outil à 300 €, puis 3 € par pièce](img/equations-plaque.svg)

**Rappel.** Le [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.

**Rappel.** Les [fonctions affines](../fil-1-linearite/proportionnalite-fonctions.md) : une fonction $x \mapsto ax + b$ avec $b \neq 0$ n'est pas proportionnelle ; doubler $x$ ne double pas le résultat.

1. Calculer le troisième côté de la plaque, puis la longueur découpée par plaque, en mètres.
2. En déduire le prix laser d'une plaque, hors mise en route. Écrire le coût total de $n$ plaques pour chaque procédé.
3. Pour combien de plaques les deux procédés coûtent-ils autant ? Quel procédé choisir pour 100 plaques ?
4. Le client propose de doubler les côtés de l'angle droit. Le prix laser d'une plaque double-t-il ?

**Solution**

1. **Longueur découpée.** Par Pythagore, l'hypoténuse vaut $\sqrt{30^2 + 40^2} = \sqrt{2\,500} = 50$ cm. Le tour de la plaque mesure $30 + 40 + 50 = 120$ cm, soit 1,2 m.
2. **Coûts.** Une plaque au laser coûte $2 + 5 \times 1{,}2 = 8$ €. Coût total : laser $60 + 8n$ ; poinçonnage $300 + 3n$.
3. **Égalité.** $60 + 8n = 300 + 3n$ donne $5n = 240$, puis $n = 48$, pour 444 €. Pour 100 plaques : 860 € au laser, 600 € au poinçonnage.
4. **Plaque doublée.** Le tour double : 2,4 m. Le prix laser devient $2 + 5 \times 2{,}4 = 14$ €, et non 16 € : les 2 € par plaque ne doublent pas.

::: demonstration

**Données.** Côtés de l'angle droit $a = 30$ cm et $b = 40$ cm. Laser : mise en route $f_L = 60$ €, $m = 2$ € par plaque, $q = 5$ € par mètre. Poinçonnage : outil $f_P = 300$ €, $p_P = 3$ € par plaque.

**On cherche.** La longueur découpée, les coûts totaux, le nombre de plaques à coût égal, le meilleur procédé pour 100 plaques, et l'effet d'un doublement des côtés.

**Raisonnement.** Démonstration directe : le théorème de Pythagore donne l'hypoténuse ; on écrit deux expressions du coût ; on résout l'équation de leur égalité ; on remplace à la fin.

**Étape 1, l'hypoténuse.** On note $c$ l'hypoténuse. Le triangle est rectangle, et $c$ est positive :

$$c = \sqrt{a^2 + b^2}$$

**Étape 2, la longueur découpée.** Le laser suit les trois côtés. On note $P$ leur somme :

$$P = a + b + c$$

**Étape 3, le prix laser d'une plaque.** On ajoute la part fixe et la part de découpe :

$$p_L = m + q \times P$$

**Étape 4, l'équation.** Les deux coûts totaux sont égaux quand :

$$f_L + p_L\,n = f_P + p_P\,n$$

**Étape 5, isoler $n$.** On retire $p_P\,n$ et $f_L$ des deux côtés, puis on divise par $p_L - p_P$, qui n'est pas nul :

$$n = \frac{f_P - f_L}{p_L - p_P}$$

**Étape 6, application numérique pour une plaque.** On calcule l'hypoténuse :

$$c = \sqrt{30^2 + 40^2} = \sqrt{2\,500} = 50 \text{ cm}$$

Le tour mesure $30 + 40 + 50 = 120$ cm, soit 1,2 m. Le prix laser d'une plaque vaut :

$$p_L = 2 + 5 \times 1{,}2 = 8 \text{ €}$$

**Étape 7, application numérique pour la commande.**

$$n = \frac{300 - 60}{8 - 3} = \frac{240}{5} = 48$$

Contrôle : $60 + 8 \times 48 = 444$ et $300 + 3 \times 48 = 444$.

**Étape 8, 100 plaques.** Laser : $60 + 8 \times 100 = 860$ €. Poinçonnage : $300 + 3 \times 100 = 600$ €.

**Étape 9, la plaque doublée.** Les trois côtés doublent, donc $P$ double aussi : 2,4 m. Le prix laser vaut $2 + 5 \times 2{,}4 = 14$ €, alors que le double de 8 € fait 16 €.

**Conclusion.** Les procédés coûtent autant pour 48 plaques ; pour 100 plaques, le poinçonnage coûte 600 € contre 860 € au laser. Doubler la plaque fait passer son prix laser de 8 € à 14 €, pas à 16 €.

:::

```python run
from math import hypot

SIDE_A, SIDE_B = 30, 40          # cm
LASER_SETUP = 60                 # €
LASER_PER_PLATE = 2              # €
LASER_PER_METRE = 5              # €
PUNCH_TOOL = 300                 # €
PUNCH_PER_PLATE = 3              # €
ORDER = 100                      # plaques
CM_PER_M = 100


def fr(value):
    return f"{value:g}".replace(".", ",")


def laser_plate(a, b):
    perimeter = (a + b + hypot(a, b)) / CM_PER_M
    return LASER_PER_PLATE + LASER_PER_METRE * perimeter

plate = laser_plate(SIDE_A, SIDE_B)
print(f"hypoténuse : {fr(hypot(SIDE_A, SIDE_B))} cm ; prix laser d'une plaque : {fr(plate)} €")
break_even = (PUNCH_TOOL - LASER_SETUP) / (plate - PUNCH_PER_PLATE)
print(f"coûts égaux pour n = {fr(break_even)} plaques : {fr(LASER_SETUP + plate * break_even)} €")
laser = LASER_SETUP + plate * ORDER
punch = PUNCH_TOOL + PUNCH_PER_PLATE * ORDER
print(f"{ORDER} plaques : laser {fr(laser)} €, poinçonnage {fr(punch)} €")
print(f"plaque doublée : {fr(laser_plate(2 * SIDE_A, 2 * SIDE_B))} € au lieu de {fr(2 * plate)} €")
```

![Exercice 7 : coût total de la commande selon le nombre n de plaques, de 0 à 100 ; laser 60 + 8n (bleu) ; poinçonnage 300 + 3n (orange) ; égalité en n = 48, pour 444 € ; pour 100 plaques : 860 € au laser, 600 € au poinçonnage](img/equations-commande.svg)

**Sur le graphe.**

- **Droite bleue.** Le laser part bas, avec ses 60 € de mise en route, mais monte de 8 € par plaque.
- **Droite orange.** Le poinçonnage part haut, à cause de l'outil, puis monte de 3 € seulement par plaque.
- **Point vert.** Les droites se croisent en $n = 48$, à 444 €.
- **Points de droite.** Pour 100 plaques : 860 € au laser, 600 € au poinçonnage.
- **Interprétation.** Au-delà de 48 plaques, l'outil de poinçonnage est rentabilisé.

**Décision : on poinçonne les 100 plaques, pour 600 € au lieu de 860 € au laser ; pour une petite série de moins de 48 plaques, on garderait le laser.**

# Ce qu'il faut retenir

- Résoudre, c'est défaire le calcul, opération par opération, dans l'ordre inverse :
  - $\boldsymbol{ax + b = c \iff x = \dfrac{c - b}{a}}$
- Avec l'inconnue des deux côtés et des coefficients $a$ et $c$ différents, on regroupe d'abord les termes en $x$ :
  - $\boldsymbol{ax + b = cx + d}$
  - $\boldsymbol{x = \dfrac{d - b}{a - c}}$
- Une équation est une balance : toute opération se fait des deux côtés.
- Une formule s'inverse pour chacune de ses lettres :
  - $\boldsymbol{V_c = \dfrac{\pi D N}{1000}}$
  - $\boldsymbol{N = \dfrac{1000\,V_c}{\pi D}}$
  - $\boldsymbol{D = \dfrac{1000\,V_c}{\pi N}}$
- Vérifier en recalculant en avant : c'est rapide et ça ne ment pas.
- Image mentale : le film du calcul rembobiné, ou la droite lue à l'envers.
- En GMP : vitesse de coupe, fréquence de broche, ressorts, toutes les formules de dimensionnement.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mettre une situation en équation | nommer l'inconnue, écrire l'égalité | Exercice 1 |
| Résoudre $ax + b = c$ | $x = \frac{c - b}{a}$ | Les formules, exercice 2 |
| Trouver un diamètre à $V_c$ et $N$ donnés | $D = \frac{1000\,V_c}{\pi N}$ | Exemple travaillé |
| Remonter une chaîne de formules | inverser étage par étage, en commençant par le dernier | Exercice 3 |
| Résoudre une équation avec $x$ des deux côtés | $x = \frac{d - b}{a - c}$ si $a \neq c$ | Les formules, exercice 4 |
| Isoler une lettre dans un produit | diviser par le produit des autres lettres | Exercice 5 |
| Trouver $N$ à $V_c$ imposée | $N = \frac{1000\,V_c}{\pi D}$ | Exercice 6 |
| Comparer deux devis | égalité de deux expressions affines | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Exemples pour la mise en œuvre des programmes, cycle 4, mathématiques*, 2026](https://eduscol.education.gouv.fr/sites/default/files/document/exemple-mise-en-oeuvre-c4-mathematiques0pdf-126080.pdf) : preuves des deux équations du premier degré et de la vitesse de coupe.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser une expression littérale](https://youtu.be/FOSVfFdDi7w)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Réduire une expression](https://youtu.be/qEUb4IU-HiY)
- [YouTube — équations du premier degré, 3ème, cours et exemples](https://www.youtube.com/results?search_query=%C3%A9quations+premier+degr%C3%A9+3%C3%A8me+cours)
- [YouTube — vitesse de coupe et fréquence de rotation](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+usinage)
- [Mathovore — Équations](https://www.mathovore.fr/equations-3eme.php)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
