---
titre: Tips Terminale : suites, intégrales, loi normale, graphes, cotes
niveau: intermediaire
classe: Terminale
tags: [terminale, tips, astuces, suites, exponentielle, intégrales, loi normale, graphes, chaînes de cotes]
ordre: 4
resume: Les réflexes de Terminale : suites géométriques, exp/ln, aires et intégrales, loi normale, graphes (eulérien, Dijkstra) et chaînes de cotes.
---



Réflexes, contrôles de cohérence et pièges désamorcés pour le niveau Terminale. Chaque tip renvoie au chapitre complet.

```mermaid
flowchart TB
    M["Modéliser<br/>suite, aire, graphe"] --> O["Choisir l'outil<br/>primitive, algorithme"]
    O --> C["Calculer"] --> S["Contrôler<br/>ordre de grandeur, unités"]
```

## Suites et limites

- **Réflexe** : identifier la famille **avant** de calculer : géométrique (on multiplie), arithmétique (on ajoute) : la formule et la limite en découlent : $q^n \to 0$ si $|q| < 1$, diverge si $q > 1$. → [Suites arithmétiques, géométriques et limites](../fil-1-linearite/suites-limites.md)
- **Astuce GMP** : une perte de $p$ % par cycle = suite géométrique de raison $1 - p/100$ : amortissement d'une machine, usure d'un outil, dépréciation d'un stock.
- **Contrôle** : une limite demandée se **justifie** (raison, théorème), pas seulement « ça tend vers… ».

## Exponentielle et logarithme

- **Réflexe** : exp et ln sont **réciproques** : $\ln(e^x) = x$ et $e^{\ln x} = x$ : pour « faire sortir » un $x$ d'un exposant, on applique ln des deux côtés. → [Exponentielle et logarithme](../fil-1-linearite/exponentielle-logarithme.md)
- **Contrôle** : $\ln$ n'existe **que pour $x > 0$** : un ln d'une quantité négative ou nulle dans un calcul physique (une pression, une cote) signale une erreur en amont.
- **Piège désamorcé** : $\ln(a + b) \neq \ln a + \ln b$ ; seul le produit se transforme : $\ln(ab) = \ln a + \ln b$.

## Intégrales

- **Réflexe** : dessiner **l'aire** avant d'intégrer : entre la courbe et l'axe, découpée en morceaux de signes distincts : l'intégrale peut être négative, une aire jamais. → [Intégrales : de la vitesse à la distance, de la puissance à l'énergie](../fil-1-linearite/integrales.md)
- **Astuce** : chaque primitive connue se vérifie en **redérivant** : si $\int f = F$, alors $F' = f$. 5 secondes, erreur évitée.
- **Contrôle d'unité** : en GMP, $\int v\,\mathrm{d}t$ a des unités (m/s × s = m) : une distance en mètres, pas en mètres/seconde. L'unité du résultat trahit l'erreur d'intégrale.

## Géométrie de l'espace et matrices

- **Réflexe** : équation de plan = un point + une normale : $\vec{n} \cdot \vec{AM} = 0$ : trouver $\vec{n}$ (produit scalaire ou produit vectoriel) est **le** premier pas. → [Géométrie dans l'espace : vecteurs normaux et équations de plans](../fil-2-geometrie-vecteurs/geometrie-espace.md)
- **Astuce** : une rotation $R$ se vérifie en trois points : colonnes de norme 1, colonnes deux à deux perpendiculaires ($R^{\mathsf{T}}R = I$) et $\det R = 1$. Si l'un manque, la « rotation » déforme ou retourne la pièce : erreur dans la matrice.

## Algorithmique : dichotomie

- **Réflexe** : dichotomie = le **milieu**, puis on garde la moitié qui change de signe : $f(a) \cdot f(m) < 0$ ? La boucle s'arrête quand $b - a <$ précision. → [Dichotomie : la boucle qui coupe en deux](../fil-5-algorithmique/dichotomie.md)
- **Contrôle** : le nombre d'itérations pour la précision $\varepsilon$ est $\approx \log_2((b-a)/\varepsilon)$ : diviser par 1000 la précision coûte ~10 itérations, pas 1000.

## Loi normale et échantillonnage

- **Réflexe** : dessiner **la cloche et ses zones** : ±1σ ≈ 68 %, ±2σ ≈ 95 %, ±3σ ≈ 99,7 % : la plupart des questions de contrôle qualité se tranchent sur ce dessin. → [Loi normale et échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md)
- **Astuce GMP** : standardiser **d'abord** : $Z = (x - \mu)/\sigma$, puis lire la table. Jamais de lecture directe sur $X$.
- **Piège désamorcé** : l'intervalle de fluctuation d'**échantillon** rétrécit en $1/\sqrt{n}$ : un lot 4 fois plus grand n'est que **2 fois** plus précis.

## Graphes : eulérien et Dijkstra

- **Réflexe eulérien** : le graphe étant **connexe**, compter les sommets de degré **impair** : 0 → cycle eulérien (retour au départ) ; 2 → chaîne eulérienne d'un sommet impair à l'autre ; 4 ou plus → impossible sans repasser par des arêtes. → [Chaînes, cycles et ponts de Königsberg : quand un parcours complet existe-t-il ?](../fil-6-graphes-reseaux/graphes-chaines-cycles-euler.md)
- **Réflexe Dijkstra** : **jamais de poids négatif**, et à chaque tour on fixe définitivement **un seul** sommet : celui dont la distance provisoire est la plus petite. Fixer un sommet trop tôt fausse toute la suite. → [Graphes pondérés et plus court chemin : l'algorithme de Dijkstra](../fil-6-graphes-reseaux/graphes-pondere-dijkstra.md)

## Chaînes de cotes

- **Réflexe** : dessiner **le chemin de surfaces** (de la surface de départ à la surface d'arrivée) avant d'écrire quoi que ce soit : chaque cote du chemin entre dans la somme. → [Chaînes de cotes : le pire cas et la méthode statistique RSS](../fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md)
- **Astuce pire cas / RSS** : pire cas $\sum T_i$ pour la sécurité contractuelle, RSS $\sqrt{\sum T_i^2}$ quand les procédés sont indépendants et capables : le RSS donne toujours **moins**, jamais plus.
- **Contrôle** : orienter la cote condition (celle qu'on veut obtenir) ; sur le chemin, chaque cote parcourue **dans le même sens** que la condition compte avec $+$, chaque cote parcourue **en sens inverse** compte avec $-$.

## Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Suite géométrique | raison $q$ identifiée et encadrée ? |
| ln / exp | quantités strictement positives ? |
| Intégrale | unité du résultat cohérente ? |
| Loi normale | $Z$ standardisé avant la table ? |
| Dijkstra | un seul sommet certifié par tour ? |
| Chaîne de cotes | chemin de surfaces dessiné ? |

## Ressources et liens

- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
