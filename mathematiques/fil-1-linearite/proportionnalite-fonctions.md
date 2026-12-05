---
titre: De la proportionnalité aux fonctions : décrire une dépendance
niveau: debutant
tags: [3eme, proportionnalité, pourcentages, échelles, fonctions, coût]
ordre: 1
resume: Le coefficient de proportionnalité comme première "machine" mathématique, puis la fonction — la brique de base de toute modélisation, jusqu'aux équations différentielles du BUT.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : calcul numérique · **Sert à** : [dérivation (1ère)](derivation-vitesse.md) → intégrales (Tle) → EDO et ajustement de courbes (BUT)

# Ce que la notion représente

Décrire comment une grandeur **dépend** d'une autre : c'est toute la mécanique mathématique du génie mécanique.

```mermaid
flowchart LR
    X["grandeur x<br/>(ex. : longueur réelle)"] -- "× k (ex. : échelle 1/50)" --> Y["grandeur y<br/>(ex. : longueur sur plan)"]
    Y -- "÷ k" --> X
    T["Proportionnalité :<br/>la machine multiplie toujours<br/>par le MÊME nombre k"]
```

```mermaid
flowchart LR
    X2["x (nombre de pièces)"] --> M["machine f(x) = 8x + 1500"] --> Y2["f(x) (coût en €)"]
    T2["Fonction : la machine peut<br/>multiplier, ajouter, élever au carré…"]
```

> **À retenir** : la proportionnalité est la fonction la plus simple (on multiplie toujours par le même $k$) ; une fonction généralise la machine. Le tableau de proportionnalité, c'est déjà des maths d'ingénieur.

# La formule

$$y = k \cdot x \quad \text{(proportionnalité)} \qquad f : x \mapsto f(x) \qquad f(x) = ax + b \quad \text{(fonction affine)} \qquad f(x) = ax \quad \text{(linéaire)}$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $k$ | coefficient de proportionnalité | échelle 1:50 → $k = 1/50$ |
| $f$ | la "machine" : la règle qui transforme $x$ en $f(x)$ | coût en fonction de la quantité |
| $a$ | coefficient directeur d'une affine | coût unitaire (€ par pièce) |
| $b$ | ordonnée à l'origine | coût fixe d'installation |

Pourcentages et échelles sont des proportions déguisées : +8 %, c'est multiplier par $1{,}08$ ; une échelle 1:2,5, c'est $k = 1/2{,}5 = 0{,}4$.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Calcul numérique<br/>(3ème)"] --> N["Proportionnalité<br/>et fonctions"] --> E1["Dérivation (1ère) :<br/>mesurer la pente locale"]
    N --> E2["Pourcentages composés →<br/>suites géométriques"]
    E1 --> E3["Intégrales, EDO,<br/>ajustement (BUT)"]
```

C'est **le premier maillon du fil rouge 1** : toute la suite — dériver pour mesurer une vitesse, intégrer pour une énergie, ajuster une droite d'étalonnage — suppose qu'on sache d'abord écrire "une grandeur en fonction d'une autre".

# Exemple travaillé

Le coût de production de $n$ pièces est $C(n) = 8n + 1500$ (en €).

1. **Nature** : fonction affine — $a = 8$ (coût unitaire de matière, €/pièce) et $b = 1500$ (coût fixe d'installation du lot).
2. **Coût pour 100 pièces** : $C(100) = 8 \times 100 + 1500 = 2300$ €.
3. **Pour quel $n$ le coût vaut 7900 € ?** On résout $8n + 1500 = 7900$, soit $n = \dfrac{7900 - 1500}{8} = 800$ pièces.
4. **Coût moyen par pièce** : $\dfrac{C(n)}{n} = 8 + \dfrac{1500}{n}$ — il **décroît** avec $n$ : c'est l'effet de série, que la partie affine rend visible.

# Pièges classiques

> **Piège classique** : confondre linéaire et affine. $f(x) = 8x$ passe par l'origine (proportionnelle) ; $f(x) = 8x + 1500$ non. Dire "le coût est proportionnel au nombre de pièces" est **faux** dès qu'il y a un coût fixe.

> **Piège n°2** : appliquer une échelle dans le mauvais sens. Échelle 1:50 signifie que le **plan** est 50 fois plus petit : plan = réel × 1/50. Multiplier la cote du plan par 50 donne le réel.

> **Piège n°3** : composer deux pourcentages par addition. +8 % puis encore +8 %, ce n'est pas +16 % mais $\times 1{,}08 \times 1{,}08 = \times 1{,}1664$, soit +16,64 % — l'escalier qui mène aux suites géométriques.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Échelles de plans

Une pièce de 240 mm est représentée sur un plan à l'échelle 1:2,5.

1. Longueur sur le plan ? Et à l'échelle 1:5 ?
2. Sur un plan à l'échelle 1:10, un trou mesure 6 mm. Son diamètre réel ?

**Solution**

1. $240 \times 0{,}4 = 96$ mm ; à 1:5 : $240 \times 0{,}2 = 48$ mm.
2. Réel = plan × 10 : le trou mesure 60 mm.

## Exercice 2 — Coût de série et prix de revient (exercice pivot : industrialisation)

**Énoncé.** Un injecteur plastique facture un outillage de 12 000 €, puis 2,40 € par pièce. Le client commande 5 000 pièces.

1. Écrire le coût total $C(n)$ et le prix de revient unitaire $p(n) = C(n)/n$.
2. Coût total et prix de revient pour 5 000 pièces.
3. Le client hésite avec un second injecteur : outillage 4 000 € mais 3,10 €/pièce. À partir de quelle quantité le premier devient-il plus avantageux ?

**Solution**

1. $C(n) = 2{,}4n + 12\,000$ ; $p(n) = 2{,}4 + \dfrac{12\,000}{n}$.
2. $C(5000) = 24\,000$ € ; $p(5000) = 4{,}80$ €/pièce.
3. Comparer $2{,}4n + 12\,000 \le 3{,}1n + 4\,000 \iff 8\,000 \le 0{,}7n \iff n \ge 11\,429$. **À partir d'environ 11 429 pièces, le gros outillage gagne** : c'est le raisonnement de choix de procédé à chaque lancement de série. Pour les 5 000 pièces commandées, c'est donc le second qui est le moins cher : $3{,}1 \times 5\,000 + 4\,000 = 19\,500$ € contre 24 000 €.

# Ce qu'il faut retenir

- $y = kx$ : la proportionnalité est une machine à multiplicateur constant.
- $f(x) = ax + b$ : coefficient = coût unitaire, constante = coût fixe.
- Image mentale : la fonction est une machine, la courbe sa fiche de performances.
- En GMP : échelles, coûts de série, prix de revient — et la base de toute modélisation.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer du réel au plan | $y = kx$, échelle → $k$ | La formule |
| Composer des pourcentages | multiplier les facteurs (1,08 × 1,08) | Pièges classiques |
| Écrire un coût de série | $C(n) = an + b$ | Exemple travaillé |
| Retrouver $n$ pour une valeur | résoudre $an + b = c$ | Exemple travaillé |
| Comparer deux procédés | égaliser les deux affines | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Proportionnalité (3ème)](https://www.youtube.com/results?search_query=yvan+monka+proportionnalit%C3%A9+3%C3%A8me)
- [Yvan Monka — Fonctions (3ème)](https://www.youtube.com/results?search_query=yvan+monka+fonctions+3%C3%A8me)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
