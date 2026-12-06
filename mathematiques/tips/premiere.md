---
titre: Tips Première : dérivation, radians, produit scalaire, probabilités
niveau: intermediaire
classe: Première
tags: [premiere, tips, astuces, dérivation, radians, produit scalaire, probabilités conditionnelles]
ordre: 3
resume: Les réflexes de 1ère : lire le signe de la dérivée, penser en radians, projeter avec le produit scalaire, arbres de probabilités conditionnelles.
---



Réflexes, contrôles de cohérence et pièges désamorcés pour le niveau 1ère. Chaque tip renvoie au chapitre complet.

```mermaid
flowchart TB
    F["Écrire la fonction<br/>ou l'expérience"] --> D["Dériver<br/>ou dessiner l'arbre"]
    D --> I["Lire le signe<br/>ou les branches"] --> V["Vérifier<br/>sur un cas simple"]
```

## Dérivation et variations

- **Réflexe** : le signe de $f'$ se lit **avant** la valeur de $f'$ : $f' > 0$ = ça monte, $f' < 0$ = ça descend, $f' = 0$ = sommet potentiel. Le tableau de variations s'écrit à partir de ce signe, pas de la calculatrice. → [La dérivation : de la vitesse moyenne à la vitesse instantanée](../fil-1-linearite/derivation-vitesse.md)
- **Astuce** : pour les produits $(uv)' = u'v + uv'$, écrire **au-dessus de chaque terme** qui est $u$, $u'$, $v$, $v'$ : l'erreur la plus fréquente est un $u'$ oublié.
- **Contrôle physique** : en GMP, $x'(t) > 0$ = le chariot **avance** ; une vitesse négative est légale (il recule) mais un tableau de variations incohérent avec le mouvement décrit est une erreur.
- **Piège désamorcé** : $f' = 0$ ne garantit **pas** un extremum (cas $x^3$ en 0 : la tangente est horizontale mais la fonction continue de monter).

## Radians et cercle trigonométrique

- **Réflexe** : **tout passer en radians** dès la 1ère : les formules de dérivation ($(\cos)' = -\sin$) sont fausses en degrés. Sur la calculatrice : vérifier le mode RAD avant chaque série d'exercices. → [Radians et cercle trigonométrique : faire tourner l'angle](../fil-3-trigonometrie/radians-cercle-trigo.md)
- **Astuce mémorisation** : $\pi$ rad = 180° ; les valeurs remarquables se lisent **sur le cercle** (le triangle demi-équilatéral donne $\cos(\pi/3) = 1/2$) : pas par cœur, par dessin.
- **Contrôle** : un angle de « plus de $2\pi$ » tourne plus d'un tour : $\sin(7\pi/3) = \sin(\pi/3)$ : réduire modulo $2\pi$ avant tout.

## Produit scalaire

- **Réflexe** : le produit scalaire répond à **une** question : « quel angle ? » ou « perpendiculaire ? ». Perpendiculaire ⇔ produit **nul** : c'est le test de l'équerre en GMP (contrôle d'appui, perpendicularité d'un alésage). → [Produit scalaire : projeter, mesurer un angle, tester l'orthogonalité](../fil-2-geometrie-vecteurs/produit-scalaire.md)
- **Astuce** : deux formules, deux usages : $\vec{u} \cdot \vec{v} = \lVert u \rVert \lVert v \rVert \cos\theta$ pour **trouver un angle**, $xx' + yy'$ pour **tester l'orthogonalité** ou calculer sans l'angle.
- **Contrôle** : le cosinus d'un angle géométrique est entre −1 et 1 ; $\cos\theta > 0$ = angle aigu, $\cos\theta < 0$ = obtus : un contrôle visuel du dessin détecte les erreurs de signe.

## Probabilités conditionnelles

- **Réflexe** : dessiner **l'arbre pondéré** : deux niveaux = deux tirages ; on **multiplie le long d'un chemin**, on **additionne les chemins** qui mènent au même résultat. → [Probabilités conditionnelles et loi binomiale](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md)
- **Astuce de lecture** : $P(B|A)$ = « probabilité de B **sachant** A » = la probabilité de la branche B **partant du nœud A**. La condition, c'est le nœud de départ.
- **Contrôle** : la formule des probabilités totales = additionner tous les chemins qui arrivent en B : la somme doit redonner $P(B)$, jamais plus de 1.
- **Piège désamorcé** : $P(A \cap B) \neq P(A) \times P(B)$ sauf indépendance prouvée : sur un arbre, ne multiplier que **le long d'un même chemin**.

## Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Dérivée d'un produit | les deux $u'$ et $v'$ présents ? |
| Tableau de variations | cohérent avec le signe de $f'$ ? |
| Calcul trigo | mode RAD ? angle réduit modulo $2\pi$ ? |
| Produit scalaire | signe du cos cohérent avec le dessin ? |
| Arbre pondéré | sommes à 1 sur chaque nœud ? |
| $P(A \cap B)$ | multiplication le long d'UN chemin |

## Ressources et liens

- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
