---
id: Timmy-MAT-3EM-FAFF-001
titre: Fonctions et fonctions affines
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, fonction, fonction affine, image, antécédent, coefficient directeur, grandeurs SI, kWh]
ordre: 7
resume: Une fonction est une machine : on lui donne un nombre, elle en rend un seul. La fonction affine x → ax + b multiplie par a puis ajoute b : sa courbe est une droite qui ne passe pas forcément par l'origine, comme une facture d'énergie (abonnement + consommation) ou un coût de lancement (réglage + prix par pièce). Les unités du SI se lisent sur la pente.
---

> **Fil rouge 1 (linéarité & proportionnalité)** · **Suite du fil** · **Vient de** : [proportionnalité, fonctions linéaires](01-proportionnalite-pourcentages-fonctions-lineaires.md) (chapitre 1) · **Sert à** : [équations : remonter une formule](06-equations-calcul-litteral.md) (chapitre 6, fil 5) → [statistiques](08-statistiques.md) (ch. 8, fil 4) → fonctions de référence et études de variations (2de) → dérivation (1re)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · notion de fonction, image et antécédent, fonctions linéaires et affines, représentation graphique, coefficient de proportionnalité des accroissements

# Ce que la notion représente

## Une fonction : une machine à un résultat

Une **fonction** associe à chaque nombre d'entrée **un seul** nombre de sortie. À l'atelier, le coût d'une commande dépend du nombre de pièces : on donne le nombre de pièces, la formule rend le coût. On note $f$ la fonction et $f(x)$ le résultat rendu quand l'entrée est $x$ :

- $x$ est la **variable** (l'entrée) ;
- $f(x)$ est l'**image** de $x$ (la sortie) ;
- si $f(x_0) = y_0$, alors $x_0$ est un **antécédent** de $y_0$.

Vocabulaire à ne pas mélanger : **l'image va dans le sens de la machine** ($x \to f(x)$), **l'antécédent remonte la machine** ($f(x) \to x$). Un nombre a toujours **une seule** image, mais peut avoir **plusieurs antécédents** (deux entrées différentes peuvent produire la même sortie).

::: facile
Une fonction : une machine,
Un nombre donné, un seul rendu.
$f(x)$ : l'image de $x$.
L'antécédent : celui qu'on a mis dedans.
L'image se lit dans le sens de la flèche.
:::

## La fonction affine : multiplier, puis ajouter

La plupart des coûts d'atelier ont une forme répandue : un **prix fixe** (réglage, forfait, abonnement) plus un **prix proportionnel** (par pièce, par kWh, par minute). Cela donne la **fonction affine** :

$$f(x) = a\,x + b$$

- $a$ est le **coefficient directeur** (la **pente**) : ce que gagne $f(x)$ quand $x$ avance de 1 ;
- $b$ est l'**ordonnée à l'origine** : la valeur de départ, $f(0) = b$.

Cas particuliers à reconnaître :

| Cas | Formule | Courbe | Lien |
|---|---|---|---|
| $b = 0$ | $f(x) = a\,x$ | droite **par l'origine** | fonction **linéaire** = proportionnalité ([ch. 1](01-proportionnalite-pourcentages-fonctions-lineaires.md)) |
| $a = 0$ | $f(x) = b$ | droite **horizontale** | fonction **constante** : la sortie ne dépend pas de l'entrée |
| $a < 0$ | $f(x) = ax + b$ | droite **descendante** | la grandeur diminue : débit de vidange, usure |

![Trois droites : y = 2x linéaire (b = 0, passe par l'origine), y = 2x + 3 affine, y = 3 constante](img/fonctions-compare.svg)

::: facile
Fonction affine : $f(x) = ax + b$.
$a$ : la pente (ce qu'on gagne par unité).
$b$ : le point de départ, $f(0)$.
$b = 0$ : proportionnalité, droite par l'origine.
$a = 0$ : constante, droite horizontale.
:::

## La courbe : une droite, et seulement une droite

Pour toute fonction affine, les points $(x\,;\,f(x))$ sont **alignés**. La représentation graphique est une droite :

- elle coupe l'axe vertical à la hauteur $b$ ;
- elle « monte » de $a$ unités quand $x$ avance de 1 (ou descend si $a < 0$) ;
- **deux points suffisent** pour la tracer, et un troisième sert de contrôle.

Lecture graphique, dans les deux sens : pour trouver l'**image** de 4, on part de 4 sur l'axe horizontal, on monte jusqu'à la droite, on lit sur l'axe vertical ; pour trouver un **antécédent** de 13, on part de 13 sur l'axe vertical, on va jusqu'à la droite, on lit en bas. La lecture à l'envers n'est pas une deuxième machine : c'est la même droite parcourue dans l'autre sens.

![La droite y = 2x + 3 : ordonnée à l'origine b = 3, pente 2 lue sur le triangle Δx = 1, Δy = 2](img/fonctions-droite.svg)

::: facile
Les points s'alignent : la courbe est une droite.
Elle coupe l'axe vertical à $b$.
Deux points la placent, un troisième vérifie.
Image : horizontal → droite → vertical.
Antécédent : vertical → droite → horizontal.
:::

## Les accroissements restent proportionnels

C'est la propriété qui fait tout fonctionner : pour une fonction affine, quand $x$ augmente de la même quantité, $f(x)$ augmente de la même quantité aussi — mais **proportionnellement à l'accroissement de $x$**, avec $a$ pour coefficient :

$$f(x + h) - f(x) = a \times h$$

En effet $f(x+h) - f(x) = \big(a(x+h) + b\big) - (ax + b) = a\,h$ : les $ax$ se compensent et le $b$ **disparaît**. Autrement dit, le forfait ne joue jamais dans les **écarts** : passer de 10 pièces à 50 pièces coûte $40a$ de plus, quel que soit le forfait. C'est la proportionnalité du chapitre 1, appliquée non plus aux valeurs, mais aux **écarts**.

![Le coefficient directeur a = Δy / Δx = 4 / 2 = 2 pour y = 2x + 1 : deux points de la droite suffisent](img/fonctions-pente.svg)

::: facile
De même avancée, même gain fois $a$.
$f(x+h) - f(x) = a\,h$.
Le $b$ s'efface dans les écarts.
Le forfait décale la droite,
il ne change pas la pente.
:::

# Les formules

## La fonction affine

$$f(x) = a\,x + b$$

**Ce que cela représente.**

- **Données.** Une variable $x$ (grandeur d'entrée, en unité $U_x$ du SI) et une grandeur de sortie en unité $U_y$.
- **Méthode.** Identifier les deux paramètres : $a$ (ce qui se multiplie, l'effet de chaque unité de plus) et $b$ (la valeur de départ, quand $x = 0$).
- **Résultat.** $f(x)$ se calcule par une multiplication puis une addition, **dans cet ordre**.
- **Interprétation.** $b$ n'est pas un « bonus » : c'est le coût ou la valeur qui existe même à $x = 0$ (forfait de réglage, abonnement, vide initial de cuve).

## Image et antécédent

| Je cherche | Je fais | Exemple avec $f(x) = 10x + 250$ |
|---|---|---|
| l'image de $x_0$ | remplacer et calculer : $f(x_0) = a\,x_0 + b$ | $f(45) = 10 \times 45 + 250 = 700$ |
| un antécédent de $y_0$ | résoudre $a\,x + b = y_0$ ([ch. 6](06-equations-calcul-litteral.md)) | $10x + 250 = 1450 \iff x = 120$ |
| le sens de variation | regarder le signe de $a$ | $a = 10 > 0$ : la fonction est croissante |

**Ce que cela représente.**

- **Données.** La formule (ou deux points de la droite) et une valeur.
- **Méthode.** Dans le sens direct, on calcule ; dans le sens inverse, on résout une équation du premier degré.
- **Résultat.** L'image est unique ; l'antécédent est unique pour une fonction affine non constante ($a \neq 0$).
- **Interprétation.** « Remonter la machine » une fois appris sur les équations sert ici sans nouveau calcul.

## Déterminer $a$ et $b$ à partir de deux points

Si la droite passe par $(x_1\,;\,y_1)$ et $(x_2\,;\,y_2)$ avec $x_1 \neq x_2$ :

$$a = \frac{y_2 - y_1}{x_2 - x_1} \qquad\text{puis}\qquad b = y_1 - a\,x_1$$

**Ce que cela représente.**

- **Données.** Deux points, ou deux valeurs connues de la fonction ($f(x_1) = y_1$, $f(x_2) = y_2$).
- **Méthode.** La pente est le rapport des écarts (propriété des accroissements proportionnels) ; puis on revient au point 1 pour trouver $b$.
- **Résultat.** La formule complète de la fonction.
- **Interprétation.** Deux points quelconques de la droite donnent le **même** $a$ : c'est ce qui rend le calcul fiable. Le $b$, lui, dépend de l'axe : c'est $f(0)$, pas « le premier point ».

## Le regard du Système international

**Homogénéité.** Dans $y = a\,x + b$, l'unité de $a$ est $U_y / U_x$ et $b$ porte l'unité $U_y$. Un terme $a\,x$ et le terme $b$ doivent avoir **la même unité** — c'est la condition pour qu'on puisse les additionner :

| Formule | Analyse d'unités | Verdict |
|---|---|---|
| coût $= 10\ \text{€/pièce} \times x + 250\ \text{€}$ | €/pièce × pièce = €, puis € + € | cohérent |
| énergie $= P \times t$ | W × s = J ($1\,\text{W} = 1\,\text{J/s}$) | cohérent |
| $E = P \times t + P$ (erreur type) | J + W | **incohérent** : on additionne une énergie et une puissance |

**L'unité de la pente.** Si $V$ (en L) se vidange en fonction de $t$ (en min) avec $V(t) = 900 - 150\,t$, la pente $-150$ porte des L/min : c'est un **débit**. En unités SI : $150\ \text{L/min} = 0{,}150\ \text{m}^3/60\ \text{s} = 0{,}0025\ \text{m}^3/\text{s}$. La pente d'une droite de grandeurs est toujours une **grandeur quotient du SI** — c'est le même réflexe qu'au chapitre 1 pour le coefficient $k$.

**Le kilowattheure** (conversions kWh ↔ J et facture : [énergie, conversions et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md)). L'énergie facturée par les fournisseurs se mesure en kWh, unité pratique hors SI :

$$1\ \text{kWh} = 1000\ \text{W} \times 3600\ \text{s} = 3{,}6 \times 10^6\ \text{W·s} = 3{,}6 \times 10^6\ \text{J}$$

Le watt, unité de puissance du SI, est une unité dérivée : $1\,\text{W} = 1\,\text{J/s}$, soit en unités de base $1\,\text{W} = 1\,\text{kg·m}^2/\text{s}^3$. La puissance est un **débit d'énergie** : multiplier une puissance par une durée donne bien une énergie.

![La fonction affine comme machine à deux opérations : multiplier par a, puis ajouter b](img/fonctions-machine.svg)

![Le kilowattheure converti en joules : 1 kWh = 3,6 × 10⁶ J](img/fonctions-si.svg)

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>(ch. 1, fil 1)"] --> A["Fonctions affines<br/>(ce chapitre)"]
    E["Équations : remonter<br/>une formule (ch. 6, fil 5)"] --> A
    A --> S["Statistiques<br/>(ch. 8, fil 4)"]
    A --> D["Droites, systèmes,<br/>variations (2de)"]
    A --> D2["Dérivation :<br/>la pente devient f '(x) (1re)"]
```

Ce chapitre est le **deuxième étage du fil 1** : le [chapitre 1](01-proportionnalite-pourcentages-fonctions-lineaires.md) installait la machine à une opération ($y = kx$, droite par l'origine) ; ici la machine a deux opérations ($y = ax + b$) et le forfait $b$ décale la droite. Le [chapitre 6](06-equations-calcul-litteral.md) (fil 5) fournit l'outil du sens inverse : chercher un antécédent, c'est résoudre une équation. Au lycée, la pente $a$ deviendra $f'(x)$ — le même nombre, vu comme une vitesse de variation.

# Exemple travaillé

**Le poste de polissage.** Un atelier externalise le polissage de ses pièces. Le prestataire facture un **forfait de préparation de 250 €** (installation du lot sur la machine) plus **10 € par pièce**. On note $x$ le nombre de pièces du lot et $f(x)$ le coût total.

**Étape 1, écrire la fonction.** Chaque pièce ajoute 10 €, le lot démarre à 250 € :

$$f(x) = 10\,x + 250$$

C'est une fonction affine : $a = 10$ €/pièce (la pente, unité €/pièce) et $b = 250$ € (l'ordonnée à l'origine, le coût d'un lot de zéro pièce — il existe : la préparation est déjà facturée).

**Étape 2, une image.** Coût d'un lot de 45 pièces :

$$f(45) = 10 \times 45 + 250 = 450 + 250 = 700\ \text{€}$$

**Étape 3, un antécédent.** Le budget est de 1 450 € ; on cherche le nombre de pièces. On résout l'équation (outil du [chapitre 6](06-equations-calcul-litteral.md)) :

$$10\,x + 250 = 1450 \iff 10\,x = 1450 - 250 = 1200 \iff x = \frac{1200}{10} = 120$$

Un lot de 120 pièces coûte exactement 1 450 €. Vérification en avant : $f(120) = 1200 + 250 = 1450$ ✓.

**Étape 4, les écarts ne voient pas le forfait.** Passer de 45 à 120 pièces, soit 75 pièces de plus :

$$f(120) - f(45) = 1450 - 700 = 750\ \text{€} = 75 \times 10\ \text{€}$$

L'écart vaut exactement $a \times h$ : le forfait de 250 € s'est annulé dans la soustraction. C'est la propriété $f(x+h) - f(x) = a\,h$ démontrée plus haut.

**Étape 5, vérifier les unités.** $a$ en €/pièce multiplié par un nombre de pièces (sans unité ici) donne des € ; $b$ en € s'ajoute à des €. La chaîne des unités tombe juste.

```python run
def f(x):
    return 10*x + 250
print(f"f(45) = {f(45)} EUR")          # 700
print(f"antecedent de 1450 : {(1450-250)/10} pieces")   # 120
print(f"ecart : {f(120)-f(45)} = 75 * 10")              # 750
```

![La droite du coût de polissage : elle part de b = 250 (le forfait) et monte de 10 par pièce ; les points du lot de 45 pièces (700 €) et du lot de 120 pièces (1 450 €)](img/fonctions-exemple.svg)

**Sur le graphe.**

- **Droite.** $f(x) = 10x + 250$ : elle coupe l'axe vertical à 250 (le forfait) et monte de 10 par pièce (la pente).
- **Lecture.** L'image de 45 se lit en montant depuis 45 ; l'antécédent de 1 450 se lit en revenant depuis l'axe vertical.
- **Interprétation.** Une hausse du forfait **déplace** la droite vers le haut sans changer sa pente ; une hausse du prix par pièce **redresse** la pente sans changer le point de départ — deux leviers différents pour négocier un contrat.

# Pièges classiques

> **Piège 1** : confondre image et antécédent. $f(45) = 700$ se lit « l'image de 45 est 700 » ; 45 est l'antécédent de 700. Dans le sens image on **calcule**, dans le sens antécédent on **résout une équation**. Astuce : l'image de $x$ se note $f(x)$ — le nombre entre parenthèses est toujours l'antécédent **Détection :** l'image se calcule (on fait tourner la machine), l'antécédent se retrouve (on remonte).

> **Piège 2** : additionner $a\,x$ et $b$ d'unités différentes. Si $a$ est en €/pièce et $b$ en €, le total tombe en € seulement parce que $x$ compte des pièces. Si on mélange (par exemple un $b$ en centaines d'euros), la formule devient fausse sans prévenir. Avant de calculer : tout convertir dans la même unité, puis vérifier que $a\,x$ et $b$ portent la même unité **Détection :** dans $f(x) = ax+b$, $a$ porte l'unité « résultat par unité de x » (€/pièce) et $b$ l'unité du résultat (€).

> **Piège 3** : croire que la droite « commence à zéro ». Une fonction affine ne passe par l'origine que si $b = 0$. Un coût de lancement existe même pour 0 pièce : c'est exactement pourquoi la proportionnalité seule ne suffit pas à décrire les ateliers. Et inversement : si un prestataire annonce un « forfait », il y a un $b$, donc la courbe **ne passe pas** par (0 ; 0) **Détection :** la droite d'une fonction affine ne passe par l'origine que si $b = 0$ ; sinon elle coupe l'axe vertical en $b$.

> **Piège 4** : multiplier par $b$ ou inverser l'ordre des opérations. $f(x) = 10x + 250$ n'est pas $10(x + 250)$ : le forfait ne se multiplie pas. Et l'ordre compte : on multiplie d'abord, on ajoute ensuite. Test avec $x = 1$ : $f(1) = 260$, pas 2 510 **Détection :** dans $f(x) = ax+b$, on multiplie d'abord par $a$, puis on ajoute $b$ ; $10(x+250)$ n'est pas $10x+250$.

> **Piège 5** : lire la pente sur le graphe sans les unités. Une pente « de 2 » ne veut rien dire sans la paire d'axes : 2 €/pièce, 2 L/min ou 2 kg/m³ ne sont pas la même information. Le coefficient directeur d'une droite de grandeurs porte toujours l'unité $U_y/U_x$ — c'est un quotient du SI **Détection :** une pente s'exprime toujours avec la paire d'unités des deux axes (2 €/pièce, 2 L/min…).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — La machine affine (×1)

On considère la fonction $f(x) = 3x + 5$.

1. Calculer l'image de 4.
2. Calculer $f(0)$ et interpréter.
3. Chercher l'antécédent de 20.

**Solution**

1. **Remplacer et calculer dans l'ordre** (multiplier d'abord, ajouter ensuite) :

   $$f(4) = 3 \times 4 + 5 = 12 + 5 = 17$$

2. **Remplacer par zéro.** $f(0) = 3 \times 0 + 5 = 5$. C'est l'**ordonnée à l'origine** $b = 5$ : quand l'entrée est nulle, la sortie vaut quand même 5 (un forfait, une valeur de départ).

3. **Résoudre l'équation** (outil du [chapitre 6](06-equations-calcul-litteral.md)) : on cherche $x$ tel que $3x + 5 = 20$.

   $$3x + 5 = 20 \iff 3x = 20 - 5 = 15 \iff x = \frac{15}{3} = 5$$

   Vérification en avant : $f(5) = 15 + 5 = 20$ ✓.

::: demonstration

**Données.** Une fonction affine $f(x) = a\,x + b$ avec $a \neq 0$, et un nombre $y_0$.

**On cherche.** Toutes les valeurs $x$ dont l'image vaut $y_0$ (les antécédents de $y_0$).

**Raisonnement.** Démonstration directe : on résout l'équation avec les opérations inverses, une par une.

**Étape 1, l'équation.** Chercher l'antécédent de $y_0$ revient à résoudre :

$$a\,x + b = y_0$$

**Étape 2, isoler le terme en $x$.** On soustrait $b$ des deux membres (l'opération inverse de « ajouter $b$ ») :

$$a\,x = y_0 - b$$

**Étape 3, diviser.** Comme $a \neq 0$, on divise les deux membres par $a$ (l'opération inverse de « multiplier par $a$ ») :

$$x = \frac{y_0 - b}{a}$$

**Conclusion.** Tout nombre $y_0$ a **exactement un** antécédent par une fonction affine non constante : $x = \frac{y_0 - b}{a}$. La machine affine ne perd et ne crée jamais d'antécédents — c'est ce qui rend sa lecture graphique fiable dans les deux sens.

:::

```python run
def f(x):
    return 3*x + 5
print(f"f(4) = {f(4)} ; f(0) = {f(0)} ; antecedent de 20 : {(20-5)/3}")
```

## Exercice 2 — Photocopie : forfait et prix à la page (×1)

Un imprimeur facture un dossier de mise en page à 4 €, plus 0,15 € par photocopie. On note $x$ le nombre de copies et $p(x)$ le prix total.

1. Écrire $p(x)$ sous la forme $ax + b$. Préciser les unités de $a$ et $b$.
2. Calculer le prix de 20 copies.
3. Combien de copies pour un budget de 10 € ?

**Solution**

1. **Identifier les deux ingrédients.** Un prix fixe (4 €, le dossier) et un prix par unité (0,15 €/copie) :

   $$p(x) = 0{,}15\,x + 4$$

   La pente est $a = 0{,}15$ **€/copie** ; l'ordonnée à l'origine est $b = 4$ **€**. Les deux termes $0{,}15\,x$ (en €) et $4$ (en €) ont bien la même unité : l'addition est permise.

2. **Une image.**

   $$p(20) = 0{,}15 \times 20 + 4 = 3 + 4 = 7\ \text{€}$$

3. **Un antécédent.** On résout $0{,}15\,x + 4 = 10$ :

   $$0{,}15\,x = 10 - 4 = 6 \iff x = \frac{6}{0{,}15} = \frac{600}{15} = 40$$

   Avec 10 €, on fait 40 copies. Vérification : $p(40) = 6 + 4 = 10$ ✓.

::: demonstration

**Données.** Un prix fixe $b$ (en unité monétaire $U$) et un prix unitaire $a$ (en $U$ par unité de quantité).

**On cherche.** La formule du prix total en fonction de la quantité $x$.

**Raisonnement.** Démonstration directe par décomposition du prix, puis vérification de la structure affine.

**Étape 1, décomposer.** Le prix total se décompose en deux parts qui ne dépendent pas du même terme : le forfait, toujours dû, et le prix des copies, payé une fois par copie :

$$p(x) = \underbrace{b}_{\text{forfait}} + \underbrace{a \times x}_{\text{prix des } x \text{ copies}}$$

**Étape 2, chaque copie ajoute la même somme.** Passer de $x$ à $x + 1$ copies ajoute exactement $a$ : $p(x+1) - p(x) = \big(b + a(x+1)\big) - (b + ax) = a$. C'est la définition même d'une fonction affine de pente $a$.

**Étape 3, la valeur en zéro.** $p(0) = b$ : pour zéro copie, le forfait reste dû. La droite ne passe pas par l'origine.

**Conclusion.** Tout tarif « forfait + prix unitaire » est une fonction affine $p(x) = a\,x + b$, de pente $a$ en $U$/quantité et d'ordonnée à l'origine $b$ en $U$. Réciproquement, tout modèle affine de coût se lit comme un forfait ($b$) et un prix unitaire ($a$).

:::

```python run
def p(x):
    return 0.15*x + 4
print(f"p(20) = {p(20)} EUR ; 10 EUR : {(10-4)/0.15} copies")
```

## Exercice 3 — Retrouver la formule à partir de deux points (×2)

Une fonction affine $g$ est telle que $g(2) = 9$ et $g(5) = 15$.

1. Calculer le coefficient directeur $a$.
2. Calculer $b$.
3. En déduire $g(10)$ et l'antécédent de 27.

**Solution**

1. **La pente est le rapport des écarts.** Avec $(x_1\,;\,y_1) = (2\,;\,9)$ et $(x_2\,;\,y_2) = (5\,;\,15)$ :

   $$a = \frac{y_2 - y_1}{x_2 - x_1} = \frac{15 - 9}{5 - 2} = \frac{6}{3} = 2$$

   Lecture : quand $x$ avance de 3 (de 2 à 5), $g(x)$ monte de 6 (de 9 à 15), soit 2 par unité de $x$.

2. **Revenir au premier point.** On écrit $g(2) = 2 \times 2 + b = 9$ :

   $$4 + b = 9 \iff b = 5$$

   Donc $g(x) = 2x + 5$. Contrôle avec le second point : $g(5) = 10 + 5 = 15$ ✓.

3. **Utiliser la formule.** Image : $g(10) = 2 \times 10 + 5 = 25$. Antécédent de 27 :

   $$2x + 5 = 27 \iff 2x = 22 \iff x = 11$$

   Vérification : $g(11) = 22 + 5 = 27$ ✓.

::: demonstration

**Données.** Une fonction affine $f$, et deux valeurs distinctes : $f(x_1) = y_1$, $f(x_2) = y_2$ avec $x_1 \neq x_2$.

**On cherche.** Les paramètres $a$ et $b$ de la fonction.

**Raisonnement.** On soustrait les deux égalités pour éliminer $b$, puis on revient à l'une d'elles.

**Étape 1, soustraire.** Les deux égalités s'écrivent $a\,x_1 + b = y_1$ et $a\,x_2 + b = y_2$. En soustrayant membre à membre, le terme $b$ disparaît (c'est le même des deux côtés) :

$$a\,x_2 - a\,x_1 = y_2 - y_1 \iff a\,(x_2 - x_1) = y_2 - y_1$$

**Étape 2, diviser.** Comme $x_2 - x_1 \neq 0$, on peut diviser :

$$a = \frac{y_2 - y_1}{x_2 - x_1}$$

**Étape 3, remonter à $b$.** Dans $a\,x_1 + b = y_1$, on soustrait $a\,x_1$ :

$$b = y_1 - a\,x_1$$

**Conclusion.** Deux points distincts déterminent **une seule** fonction affine : $a$ par le rapport des écarts, $b$ par substitution. Sur le graphe, cela veut dire : par deux points il passe une droite et une seule — c'est l'axiome d'incidence, traduit en fonctions.

:::

```python run
x1, y1, x2, y2 = 2, 9, 5, 15
a = (y2 - y1) / (x2 - x1)
b = y1 - a * x1
print(f"a = {a} ; b = {b} ; g(10) = {a*10+b} ; antecedent de 27 : {(27-b)/a}")
```

![Deux points déterminent la droite : (2 ; 9) et (5 ; 15) donnent a = 2 puis b = 5](img/fonctions-ex3.svg)

**Sur le graphe.**

- **Droite.** $g(x) = 2x + 5$ : elle coupe l'axe vertical à 5, entre les deux points connus.
- **Lecture.** L'écart horizontal de 3 cases correspond à un écart vertical de 6 cases : le rapport donne la pente 2.
- **Interprétation.** Le calcul de $a$ n'utilise que des **écarts** : le forfait $b$ ne fausse jamais la pente.

## Exercice 4 — La cuve qui se vide : pente négative (×2)

Une cuve de lubrifiant contient 900 L. On ouvre la vanne : le niveau baisse régulièrement de 150 L par minute. On note $t$ le temps écoulé en minutes et $V(t)$ le volume restant en litres.

1. Expliquer pourquoi $V(t) = 900 - 150\,t$ est un modèle affine, et préciser les unités de $a$ et $b$.
2. Calculer $V(2)$.
3. Au bout de combien de minutes la cuve est-elle vide ? Convertir le débit en unités SI ($\text{m}^3/\text{s}$).

**Solution**

1. **Reconnaître la structure.** Il y a une valeur de départ (900 L, la cuve pleine) et un retrait fixe par minute (150 L/min). Chaque minute qui passe **enlève** la même quantité :

   $$V(t) = 900 - 150\,t = -150\,t + 900$$

   C'est bien une fonction affine, de pente $a = -150$ **L/min** et d'ordonnée à l'origine $b = 900$ **L**. La pente est **négative** : la fonction est décroissante, la droite descend.

2. **Une image.**

   $$V(2) = 900 - 150 \times 2 = 900 - 300 = 600\ \text{L}$$

3. **Un antécédent de zéro.** La cuve est vide quand $V(t) = 0$ :

   $$900 - 150\,t = 0 \iff 150\,t = 900 \iff t = \frac{900}{150} = 6$$

   La cuve est vide au bout de 6 minutes. Vérification : $V(6) = 900 - 900 = 0$ ✓. Unités SI du débit :

   $$150\ \text{L/min} = \frac{150 \times 10^{-3}\ \text{m}^3}{60\ \text{s}} = \frac{0{,}150}{60}\ \text{m}^3/\text{s} = 0{,}0025\ \text{m}^3/\text{s}$$

::: demonstration

**Données.** Un volume initial $V_0$ (en L) et un débit constant $q$ (en L/min) qui le diminue.

**On cherche.** La formule du volume restant après une durée $t$, et la durée de vidange.

**Raisonnement.** Démonstration directe par la proportionnalité des accroissements, puis résolution de $V(t) = 0$.

**Étape 1, le modèle.** À chaque unité de temps, le volume baisse exactement de $q$ : $V(t+1) - V(t) = -q$. Les accroissements sont proportionnels au temps, avec le coefficient $-q$ : la fonction est affine, de pente $-q$ et d'ordonnée à l'origine $V_0$ :

$$V(t) = V_0 - q\,t$$

**Étape 2, la pente porte un débit.** L'unité de la pente est L/min : un débit volumique (pour l'automate, ce débit n'est acquis que par un capteur : [chaîne d'information](../technologie-3eme/03-chaine-information.md)). En unités SI, avec 1 L = $10^{-3}$ m³, le débit s'écrit $q \times 10^{-3} / 60$ en m³/s — la pente ne change pas de valeur, seulement d'unité.

**Étape 3, la vidange complète.** La cuve est vide au temps $t^*$ tel que :

$$V_0 - q\,t^* = 0 \iff t^* = \frac{V_0}{q}$$

**Conclusion.** Un vidage à débit constant est une fonction affine décroissante $V(t) = V_0 - q\,t$ ; la durée de vidange est le quotient du volume par le débit, $t^* = V_0/q$. La pente négative **est** le débit, affecté du signe moins de la diminution.

:::

```python run
V0, q = 900, 150
debit_SI = V0 and q * 1e-3 / 60
print(f"V(2) = {V0 - q*2} L ; vidange : {V0/q} min ; debit SI : {q*1e-3/60} m3/s")
```

![La droite descendante V(t) = 900 − 150 t : la cuve part de 900 L et se vide en 6 minutes ; la pente −150 L/min est le débit](img/fonctions-ex4.svg)

**Sur le graphe.**

- **Droite.** $V(t) = 900 - 150\,t$ : elle part de 900 sur l'axe vertical et descend jusqu'à zéro à $t = 6$.
- **Lecture.** $V(2) = 600$ se lit en montant depuis $t = 2$ ; la durée de vidange se lit à l'endroit où la droite touche l'axe horizontal.
- **Interprétation.** La pente **négative** est le signe d'une grandeur qui diminue à vitesse constante : ici le débit, exprimé en L/min ou en m³/s dans le SI.

## Exercice 5 — L'énergie du four : kWh, joules et coût (×3)

Un four de trempe a une puissance de 7,5 kW. Une cuisson dure 2,4 h. Le tarif de l'énergie est de 0,15 € par kWh, avec un abonnement de 12 € par mois.

1. Calculer l'énergie consommée par la cuisson, en kWh puis en joules.
2. Vérifier l'homogénéité du calcul par les unités du SI.
3. Écrire le coût mensuel $c(E)$ en fonction de l'énergie $E$ consommée (en kWh), et calculer le coût du mois où le four a consommé 320 kWh.

**Solution**

1. **La puissance est un débit d'énergie.** $E = P \times t$ avec $P$ en kW et $t$ en h :

   $$E = 7{,}5\ \text{kW} \times 2{,}4\ \text{h} = 18\ \text{kWh}$$

   Conversion vers l'unité du SI (le joule), avec $1\ \text{kWh} = 3{,}6 \times 10^6\ \text{J}$ :

   $$E = 18 \times 3{,}6 \times 10^6\ \text{J} = 64{,}8 \times 10^6\ \text{J} = 6{,}48 \times 10^7\ \text{J}$$

2. **Vérification d'homogénéité.** La puissance est un débit d'énergie : $1\ \text{W} = 1\ \text{J/s}$, donc en unités de base du SI $1\ \text{W} = 1\ \text{kg·m}^2/\text{s}^3$. La durée s'exprime en secondes : $2{,}4\ \text{h} = 2{,}4 \times 3600 = 8640\ \text{s}$. Alors :

   $$E = P \times t = 7500\ \text{W} \times 8640\ \text{s} = 6{,}48 \times 10^7\ \text{W·s} = 6{,}48 \times 10^7\ \text{J}$$

   Les deux voies donnent **exactement** la même énergie : kWh × 3,6 × 10⁶ et W × s sont deux écritures du même produit. Aucun arrondi n'a été fait en route : les deux résultats sont identiques au chiffre près.

3. **Le coût est une fonction affine.** Abonnement 12 € (fixe) + 0,15 € par kWh (pente) :

   $$c(E) = 0{,}15\,E + 12$$

   L'unité de la pente est €/kWh, celle de $b$ est € : les deux termes s'additionnent en €. Coût du mois à 320 kWh :

   $$c(320) = 0{,}15 \times 320 + 12 = 48 + 12 = 60\ \text{€}$$

::: demonstration

**Données.** Une puissance $P$ (en W, unité SI dérivée) et une durée $t$ (en s, unité SI de base).

**On cherche.** Pourquoi $E = P \times t$ donne bien une énergie en joules, et le lien avec le kilowattheure.

**Raisonnement.** Démonstration d'homogénéité par les unités de base du SI, puis conversion.

**Étape 1, le watt en unités de base.** Le watt est défini comme un joule par seconde. Le joule, unité d'énergie, vaut en unités de base $1\ \text{J} = 1\ \text{N·m} = 1\ \text{kg·m}^2/\text{s}^2$ (avec $1\ \text{N} = 1\ \text{kg·m/s}^2$). Donc :

$$1\ \text{W} = 1\ \text{J/s} = \frac{\text{kg·m}^2/\text{s}^2}{\text{s}} = 1\ \text{kg·m}^2/\text{s}^3$$

**Étape 2, le produit par une durée.** Multiplier une puissance par une durée recompose les unités :

$$\text{W} \times \text{s} = \text{kg·m}^2/\text{s}^3 \times \text{s} = \text{kg·m}^2/\text{s}^2 = \text{J}$$

Les secondes se simplifient comme au chapitre 1 : le résultat est bien une énergie en joules. C'est le contrôle d'homogénéité : si l'on avait multiplié des kWh par des secondes, les unités n'auraient pas tombé juste.

**Étape 3, le kilowattheure.** Le kWh est un produit d'unités pratiques :

$$1\ \text{kWh} = 1\ \text{kW} \times 1\ \text{h} = 1000\ \text{W} \times 3600\ \text{s} = 3{,}6 \times 10^6\ \text{W·s} = 3{,}6 \times 10^6\ \text{J}$$

**Conclusion.** $E = P\,t$ est homogène en joules ; le kWh n'est qu'un multiple pratique du joule ($\times\,3{,}6 \times 10^6$). Toute facture d'énergie est une fonction affine de la consommation : abonnement ($b$, en €) + prix unitaire ($a$, en €/kWh).

:::

```python run
E_kwh = 7.5 * 2.4
E_J = E_kwh * 3.6e6
E_J2 = 7500 * 2.4 * 3600
print(f"E = {E_kwh} kWh = {E_J:.3e} J")
print(f"controle W x s : {E_J2:.3e} J (identique, sans arrondi)")
print(f"c(320) = {0.15*320+12} EUR")
```

![Le kilowattheure converti en joules : 1 kWh = 1000 W × 3600 s = 3,6 × 10⁶ J](img/fonctions-si.svg)

**Sur le graphe.**

- **Schéma.** La conversion kWh → J est une multiplication par $3{,}6 \times 10^6$ : un seul coefficient, exact.
- **Lecture.** L'énergie en kWh se lit sur la facture ; l'énergie en J sert aux calculs de physique.
- **Interprétation.** Les deux unités mesurent la même grandeur : passer de l'une à l'autre ne fait que changer d'échelle, comme m/min vers m/s au chapitre 1.

## Exercice 6 — Usiner soi-même ou sous-traiter (×4, exercice pivot : usinage — décision faire/faire-faire du [CdCF](../technologie-3eme/10-projet-technique-cdcf-maquettage.md))

Pour un lot de $x$ pièces, deux formules s'offrent à l'atelier :

- **Formule A (usinage interne)** : réglage de la machine 240 €, plus 14 € de matière et d'usinage par pièce, soit $A(x) = 240 + 14\,x$ ;
- **Formule B (sous-traitance)** : pas de réglage, mais 22 € par pièce, soit $B(x) = 22\,x$.

1. Calculer $A(20)$ et $B(20)$, puis $A(50)$ et $B(50)$.
2. Trouver le **seuil** $x^*$ : le nombre de pièces pour lequel les deux formules coûtent autant.
3. Un lot de 30 pièces exactement : quelle formule choisir ? Que se passe-t-il si on prévoit 29 pièces et qu'on en reçoit finalement 31 ?
4. **Décision d'atelier.** Le lot habituel est de 50 pièces, mais la machine interne est indisponible une semaine sur quatre. Compte tenu des résultats, proposer une règle simple que l'atelier peut appliquer sans refaire le calcul.

**Solution**

1. **Deux images, deux comparaisons.**

   $$A(20) = 240 + 14 \times 20 = 240 + 280 = 520\ \text{€} \qquad B(20) = 22 \times 20 = 440\ \text{€}$$

   $$A(50) = 240 + 14 \times 50 = 240 + 700 = 940\ \text{€} \qquad B(50) = 22 \times 50 = 1100\ \text{€}$$

   À 20 pièces, la sous-traitance B est moins chère (440 € < 520 €) ; à 50 pièces, l'usinage interne A l'est (940 € < 1100 €). Le classement **change** entre 20 et 50 : il y a un croisement.

2. **Le seuil est une équation** (outil du [chapitre 6](06-equations-calcul-litteral.md)) : on résout $A(x) = B(x)$.

   $$240 + 14\,x = 22\,x \iff 240 = 22\,x - 14\,x = 8\,x \iff x^* = \frac{240}{8} = 30$$

   Au seuil, les deux formules coûtent $B(30) = 22 \times 30 = 660\ \text{€}$ (contrôle : $A(30) = 240 + 420 = 660$ ✓).

3. **Autour du seuil.** À 30 pièces exactement, les deux coûtent 660 € : le choix est indifférent au niveau du coût ; on tranchera sur d'autres critères (délai, disponibilité). Si on avait prévu 29 pièces et qu'on en reçoit 31, le lot passe du côté B (inférieur au seuil) au côté A (supérieur) : $B(31) = 682$ € contre $A(31) = 240 + 434 = 674$ € — c'est désormais l'interne qui est moins cher. Autour du seuil, la décision bascule **exactement à 31 pièces** : $A$ devient inférieure dès que $x \geq 31$, car les coûts sont des nombres entiers de pièces.

4. **Règle d'atelier.** Les pentes ($14$ contre $22$ €/pièce) et les forfaits ($240$ contre $0$ €) donnent une règle en une ligne : « **moins de 31 pièces : sous-traiter ; 31 pièces et plus : usiner en interne.** » La pente de B est plus forte, celle de A amortit son forfait à raison de $22 - 14 = 8$ € par pièce : après $240 / 8 = 30$ pièces, l'avance de B est consommée. La règle ne dépend pas du budget total, seulement des **deux paramètres** des formules.

::: demonstration

**Données.** Deux fonctions affines de coût $A(x) = a_1\,x + b_1$ et $B(x) = a_2\,x + b_2$, avec $a_1 < a_2$ (l'interne a le plus petit prix unitaire) et $b_1 > b_2$ (l'interne a un forfait).

**On cherche.** Le seuil $x^*$ à partir duquel A devient moins chère que B.

**Raisonnement.** On résout $A(x) = B(x)$ de façon littérale, puis on étudie le signe de l'écart.

**Étape 1, l'équation du seuil.** Les coûts sont égaux quand :

$$a_1\,x + b_1 = a_2\,x + b_2 \iff a_1\,x - a_2\,x = b_2 - b_1 \iff (a_1 - a_2)\,x = b_2 - b_1$$

**Étape 2, résoudre.** Comme $a_1 < a_2$, le coefficient $(a_1 - a_2)$ n'est pas nul (il est négatif), donc on peut diviser :

$$x^* = \frac{b_2 - b_1}{a_1 - a_2} = \frac{b_1 - b_2}{a_2 - a_1}$$

Les deux écritures sont équivalentes (numérateur et dénominateur changent tous deux de signe) ; la seconde se lit : **forfait de A divisé par l'économie par pièce de A**.

**Étape 3, le classement.** L'écart vaut $B(x) - A(x) = (a_2 - a_1)\,x - (b_1 - b_2)$. Il est du signe de $x - x^*$ car $a_2 - a_1 > 0$ : pour $x < x^*$, B est moins chère ; pour $x > x^*$, A est moins chère.

**Conclusion.** Le seuil vaut $x^* = \dfrac{b_1 - b_2}{a_2 - a_1}$ : le forfait à amortir divisé par le gain unitaire. Il ne dépend ni du budget, ni de l'échelle des axes — seulement des deux paramètres des formules. C'est la démonstration de la règle d'atelier de la question 4.

:::

```python run
A = lambda x: 240 + 14*x
B = lambda x: 22*x
print(f"20 : A={A(20)} B={B(20)} | 50 : A={A(50)} B={B(50)}")
seuil = 240 / (22 - 14)
print(f"seuil : {seuil} pieces ; A(30)={A(30)} B(30)={B(30)}")
```

![Les deux formules de coût : A part de 240 et monte de 14 par pièce, B part de 0 et monte de 22 ; elles se croisent au seuil de 30 pièces pour 660 €](img/fonctions-ex5.svg)

**Sur le graphe.**

- **Droites.** $A$ démarre en haut (son forfait 240 €) mais monte moins vite (14 contre 22 €/pièce) : les deux droites se croisent forcément.
- **Lecture.** Le seuil se lit à l'intersection (30 ; 660) ; à gauche de 30, la droite B est en dessous, à droite c'est A.
- **Interprétation.** Les zones « B moins cher » et « A moins cher » sont séparées par une frontière **verticale** : la décision ne dépend que du nombre de pièces, pas du budget.

## Exercice 7 — La règle du seuil, en lettres puis en nombres (×5, synthèse)

Un atelier compare, pour un lot de $x$ pièces, un **poste interne** $A(x) = a_1\,x + b_1$ et un **prestataire** $B(x) = a_2\,x + b_2$. On suppose $a_1 < a_2$ et $b_1 > b_2$ (le poste interne est plus cher à installer mais moins cher à l'unité).

1. Démontrer que le seuil vaut $x^* = \dfrac{b_1 - b_2}{a_2 - a_1}$ (reprendre la démonstration de l'exercice 6 en lettres).
2. Application numérique : $A(x) = 15\,x + 400$ et $B(x) = 21\,x$. Calculer $x^*$, puis le coût commun au seuil.
3. Le prestataire baisse son prix unitaire de 21 € à 18 € par pièce. Sans recalculer tout, dire en utilisant la formule de $x^*$ si le seuil monte ou descend, et justifier en une phrase. Recalculer pour vérifier.
4. **Généralisation.** Le forfait du poste interne double ($b_1$ devient $2b_1$), tout le reste est inchangé. Montrer que le seuil augmente exactement de $\dfrac{b_1}{a_2 - a_1}$. Interpréter avec le vocabulaire de la pente : pourquoi le forfait déplace-t-il le seuil proportionnellement à sa taille ?
5. **Ouverture (vers la 2de).** Sur un même graphique, que représentent $x^*$ et le point $(x^*\,;\,A(x^*))$ pour les deux droites ? Que deviendrait la question si une **troisième** formule $C(x) = a_3\,x + b_3$ entrait dans le comparatif ?

**Solution**

1. **Démonstration littérale.** On cherche $x$ tel que $a_1\,x + b_1 = a_2\,x + b_2$. On soustrait $a_1\,x$ des deux membres, puis $b_2$ :

   $$b_1 - b_2 = a_2\,x - a_1\,x = (a_2 - a_1)\,x$$

   Comme $a_2 - a_1 > 0$ (hypothèse), on divise :

   $$x^* = \frac{b_1 - b_2}{a_2 - a_1}$$

   C'est la démonstration de l'exercice 6, avec des lettres à la place des nombres — le raisonnement est identique, seule l'écriture change.

2. **Application.** $x^* = \dfrac{400 - 0}{21 - 15} = \dfrac{400}{6} = \dfrac{200}{3} \approx 66{,}7$ pièces. Au seuil, le coût commun vaut, avec la valeur exacte :

   $$B\left(\frac{200}{3}\right) = 21 \times \frac{200}{3} = 1400\ \text{€}$$

   Contrôle : $A\left(\frac{200}{3}\right) = 15 \times \frac{200}{3} + 400 = 1000 + 400 = 1400$ ✓. En pratique, le basculement se fait à 67 pièces (le premier entier au-delà du seuil) : $B(67) = 1407$ € contre $A(67) = 15 \times 67 + 400 = 1405$ € — l'interne devient meilleur dès 67 pièces.

3. **Effet d'une baisse du prix unitaire de B.** Le prestataire baisse son prix : $a_2$ diminue (21 → 18). Dans $x^* = \dfrac{b_1 - b_2}{a_2 - a_1}$, le dénominateur $a_2 - a_1$ **diminue** : le seuil **monte**. En une phrase : plus le prestataire devient compétitif à l'unité, plus il faut de pièces pour amortir le forfait de l'interne. Vérification : $x^* = \dfrac{400}{18 - 15} = \dfrac{400}{3} \approx 133{,}3$ pièces — le seuil a plus que doublé, la sous-traitance gagne du terrain.

4. **Généralisation.** Nouveau forfait $2b_1$ ; le nouveau seuil vaut :

   $$x^{**} = \frac{2b_1 - b_2}{a_2 - a_1} = \frac{b_1 - b_2}{a_2 - a_1} + \frac{b_1}{a_2 - a_1} = x^* + \frac{b_1}{a_2 - a_1}$$

   Le seuil augmente exactement de $\dfrac{b_1}{a_2 - a_1}$. Interprétation : doubler le forfait ajoute $b_1$ d'écart à amortir, et cet écart se rembourse à raison de $(a_2 - a_1)$ par pièce — d'où un délai supplémentaire de $\dfrac{b_1}{a_2 - a_1}$ pièces. Sur le graphe : la droite A **translate** vers le haut de $b_1$ (même pente), donc son intersection avec B glisse vers la droite, d'autant plus que la pente de B domine celle de A.

5. **Ouverture.** Sur le graphique, $x^*$ est l'**abscisse de l'intersection** des deux droites et $(x^*\,;\,A(x^*))$ est cette intersection elle-même : résoudre $A(x) = B(x)$, c'est chercher l'intersection de deux droites — c'est exactement un **système de deux équations à deux inconnues**, objet de la classe de 2de. Avec une troisième formule C, il n'y a plus un seuil mais **trois intersections** à comparer : le meilleur choix se lit sur les segments les plus bas des trois droites, et l'axe des $x$ se trouve découpé en plusieurs zones — on touche du doigt la notion de fonction minimale, début de l'optimisation du lycée.

::: demonstration

**Données.** Deux formules affines $A(x) = a_1\,x + b_1$ et $B(x) = a_2\,x + b_2$, avec $a_1 < a_2$ et $b_1 > b_2$. On double le forfait : $b_1$ devient $2b_1$, les autres paramètres sont inchangés.

**On cherche.** L'augmentation exacte du seuil $x^*$.

**Raisonnement.** Calcul littéral des deux seuils, puis différence.

**Étape 1, le seuil initial.** Démontré à l'exercice 6 :

$$x^* = \frac{b_1 - b_2}{a_2 - a_1}$$

**Étape 2, le seuil après doublement.** En remplaçant $b_1$ par $2b_1$ :

$$x^{**} = \frac{2b_1 - b_2}{a_2 - a_1}$$

**Étape 3, la différence.** On décompose le numérateur : $2b_1 - b_2 = (b_1 - b_2) + b_1$, puis on sépare la fraction (même dénominateur) :

$$x^{**} = \frac{b_1 - b_2}{a_2 - a_1} + \frac{b_1}{a_2 - a_1} = x^* + \frac{b_1}{a_2 - a_1}$$

**Conclusion.** Doubler le forfait augmente le seuil exactement de $\dfrac{b_1}{a_2 - a_1}$ : l'augmentation est **proportionnelle au forfait ajouté** et inversement proportionnelle au gain unitaire $(a_2 - a_1)$. Graphiquement, la droite A translate de $b_1$ vers le haut sans changer de pente : l'intersection avec B glisse d'autant plus que B est plus raide. C'est le même mécanisme que la propriété $f(x+h) - f(x) = a\,h$ : dans une formule affine, **les écarts ne voient que les pentes**.

:::

```python run
from fractions import Fraction
b1, a1, b2, a2 = Fraction(400), 15, 0, 21
seuil = (b1 - b2) / (a2 - a1)
print("seuil exact :", seuil, "= ", float(seuil))
print("cout commun :", a2 * seuil, "EUR")
print("seuil apres baisse de a2 :", (b1 - b2) / (18 - a1))
print("seuil si forfait double :", (2*b1 - b2) / (a2 - a1))
```

![Le seuil de deux formules affines : on résout a₁x + b₁ = a₂x + b₂, ce qui donne x = (b₂ − b₁)/(a₁ − a₂), ici 30 pièces](img/fonctions-ex6.svg)

**Sur le graphe.**

- **Schéma.** La carte montre le chemin : deux formules → égalité des coûts → formule du seuil.
- **Lecture.** La ligne du bas est la traduction littérale de la question 1 ; la ligne d'application est celle de la question 2.
- **Interprétation.** Chercher un seuil entre deux tarifs affines et résoudre une équation du [chapitre 6](06-equations-calcul-litteral.md) sont **le même calcul** : seule l'habillage change.

# Ce qu'il faut retenir

- Une fonction associe à chaque entrée **une seule** sortie : $f(x)$ est l'**image** de $x$, $x$ est un **antécédent** de $f(x)$.
- Fonction affine : $\boldsymbol{f(x) = a\,x + b}$ — $a$ la **pente** (unité $U_y/U_x$, un quotient du SI), $b$ l'**ordonnée à l'origine** ($f(0)$).
- Courbe : une **droite** ; $b = 0$ → linéaire (proportionnalité, ch. 1) ; $a = 0$ → constante ; $a < 0$ → décroissante.
- Accroissements proportionnels : $\boldsymbol{f(x+h) - f(x) = a\,h}$ — le forfait $b$ disparaît dans les écarts.
- Image : on **calcule** $f(x_0)$. Antécédent de $y_0$ : on **résout** $a\,x + b = y_0$, d'où $x = \frac{y_0 - b}{a}$.
- Deux points $(x_1;y_1)$, $(x_2;y_2)$ : $\boldsymbol{a = \frac{y_2 - y_1}{x_2 - x_1}}$ puis $\boldsymbol{b = y_1 - a\,x_1}$.
- Seuil de deux formules affines : $\boldsymbol{x^* = \frac{b_1 - b_2}{a_2 - a_1}}$ — forfait à amortir ÷ gain unitaire.
- Contrôle du SI : $a\,x$ et $b$ doivent porter la **même unité** ; $1\ \text{W} = 1\ \text{J/s}$, $1\ \text{kWh} = 3{,}6 \times 10^6\ \text{J}$.
- Image mentale : deux droites de pentes différentes se croisent toujours — le seuil est l'abscisse du croisement.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une image | remplacer dans $f(x) = ax + b$ | Exemple travaillé |
| Trouver un antécédent | résoudre $ax + b = y_0$ | Exercices 1 et 2 |
| Reconnaître un forfait | $b = f(0) 
eq 0$ : pas de proportionnalité | Ce que la notion représente |
| Tracer la droite | deux points + un contrôle | Exercice 3 |
| Trouver $a$ et $b$ | $a = \frac{y_2-y_1}{x_2-x_1}$, $b = y_1 - ax_1$ | Les formules |
| Comparer deux tarifs | résoudre $A(x) = B(x)$ | Exercices 6 et 7 |
| Vérifier les unités | $a$ en $U_y/U_x$, $b$ en $U_y$ | Le regard du SI |
| Convertir kWh ↔ J | $\times\ 3{,}6 \times 10^6$ | Exercice 5 |

# Questions fréquentes (FAQ)

**Une fonction affine peut-elle être constante ?**
Oui : si $a = 0$, la fonction $f(x) = b$ est constante, sa courbe est une droite horizontale. C'est un cas particulier de fonction affine.

**Pourquoi la courbe d'une fonction affine est-elle toujours une droite ?**
Parce que les accroissements sont proportionnels : entre deux points, le rapport $\frac{\Delta y}{\Delta x}$ vaut toujours $a$. C'est la définition même d'une droite.

**Comment reconnaître le coefficient directeur sur un graphique ?**
C'est le nombre de carreaux montés (ou descendus) quand on avance de 1 carreau vers la droite. Signe positif = droite montante, négatif = descendante.

**Que signifient $a$ et $b$ dans $f(x) = ax + b$ ?**
$a$ est le coefficient directeur (la pente), $b$ est l'ordonnée à l'origine : la valeur de $f(0)$, point où la droite coupe l'axe des ordonnées.

**Peut-on trouver $a$ et $b$ avec un seul point ?**
Non : un seul point donne une infinité de droites possibles. Il en faut deux pour déterminer $a$ et $b$ de façon unique.

**Image et antécédent, c'est la même chose ?**
Non : l'image de $x$ est $f(x)$ (on applique la fonction), l'antécédent d'un nombre $y$ est le $x$ tel que $f(x) = y$ (on remonte en arrière).

# Glossaire

| Terme | Définition |
|---|---|
| Fonction affine | fonction de la forme $f(x) = ax + b$ |
| Coefficient directeur | le nombre $a$, pente de la droite |
| Ordonnée à l'origine | le nombre $b$, valeur de $f(0)$ |
| Image | résultat $f(x)$ pour une entrée $x$ |
| Antécédent | valeur $x$ telle que $f(x) = y$ |
| Accroissement | différence $f(x_2) - f(x_1)$ entre deux images |
| Coefficient de proportionnalité | rapport constant $\frac{\Delta y}{\Delta x} = a$ |
| Point d'intersection | point commun à deux droites, obtenu en résolvant $f(x) = g(x)$ |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Les fonctions affines](https://www.youtube.com/results?search_query=yvan+monka+fonctions+affines+3%C3%A8me)
- [Vidéo — Yvan Monka : Notion de fonction, image et antécédent](https://www.youtube.com/results?search_query=yvan+monka+notion+de+fonction+3%C3%A8me)
- [Mathovore — Fonctions affines et linéaires en 3e](https://mathovore.fr/les-fonctions-affines-cours-maths-27)
- [BIPM — Les unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Annuaire des sites de maths (cours, exercices, annales)](../../mathematiques/parcours/ressources.md)
