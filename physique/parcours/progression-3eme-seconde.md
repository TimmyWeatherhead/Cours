---
titre: Progression · de la 3ème à la 2nde
niveau: debutant
tags: [parcours, progression, 3eme, seconde]
ordre: 2
resume: Palier 1 : les notions qui fondent les fils rouges de physique, avec ce qui vient avant, ce qui suit, l'outil de maths et l'exercice pivot de chaque cours.
---

> Objectif du palier : **poser les fondations**. Forces, mouvement, énergie, pression et circuits : chaque notion de ce palier sert directement au lycée et au BUT.
>
> Ordre conseillé : avancer classe par classe en passant d'un fil à l'autre, plutôt que de finir un fil avant d'ouvrir le suivant.

```mermaid
flowchart TB
    subgraph F1["Fil 1"]
        N0["Forces, poids et équilibre<br/>3ème"]
        N1["Principe d'inertie et<br/>schéma des forces<br/>2nde"]
    end
    subgraph F2["Fil 2"]
        N2["Mouvements et vitesse moyenne<br/>3ème"]
        N3["Vitesse instantanée et<br/>vecteur vitesse<br/>2nde"]
    end
    subgraph F3["Fil 3"]
        N4["Formes d'énergie, conversions<br/>et chaîne d'énergie<br/>3ème"]
    end
    subgraph F4["Fil 4"]
        N5["Pression, appuis et écrasement<br/>3ème"]
        N6["Pression d'un gaz et<br/>force d'un vérin<br/>2nde"]
    end
    subgraph F5["Fil 5"]
        N7["Circuits électriques simples,<br/>série et dérivation<br/>3ème"]
        N8["Loi d'Ohm, puissance<br/>et énergie électriques<br/>2nde"]
    end
    N0 --> N1
    N2 --> N3
    N5 --> N6
    N7 --> N8
    click N0 href "../fil-1-forces-equilibre/forces-poids-equilibre.md"
    click N1 href "../fil-1-forces-equilibre/principe-inertie-forces.md"
    click N2 href "../fil-2-mouvement/mouvements-vitesse-moyenne.md"
    click N3 href "../fil-2-mouvement/mouvement-vitesse-instantanee.md"
    click N4 href "../fil-3-energie-puissance/energies-conversions.md"
    click N5 href "../fil-4-matiere-contrainte/pression-appuis.md"
    click N6 href "../fil-4-matiere-contrainte/pression-fluides.md"
    click N7 href "../fil-5-electricite-signaux/circuits-electriques-simples.md"
    click N8 href "../fil-5-electricite-signaux/tension-courant-ohm.md"
```

# Forces, poids et équilibre : compter les flèches *(fil 1, 3ème)*

- **Cours** : [Forces, poids et équilibre : compter les flèches](../fil-1-forces-equilibre/forces-poids-equilibre.md)
- **Vient de** : point de départ du fil
- **Outil maths** : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (le poids est proportionnel à la masse)
- **Sert à** : [principe d'inertie et schéma des forces](../fil-1-forces-equilibre/principe-inertie-forces.md) (2nde), [lois de Newton et équilibre](../fil-1-forces-equilibre/lois-newton-equilibre.md) (1ère)
- **Formule clé** :

$$P = m \times g$$

- **Exercice pivot, le carter sur deux cales** : Chaque cale exerce une force verticale, vers le haut, de 88,3 N.

# Mouvements et vitesse moyenne : décrire avant de calculer *(fil 2, 3ème)*

- **Cours** : [Mouvements et vitesse moyenne : décrire avant de calculer](../fil-2-mouvement/mouvements-vitesse-moyenne.md)
- **Vient de** : point de départ du fil
- **Outil maths** : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (à vitesse constante, la distance est proportionnelle à la durée)
- **Sert à** : [vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) (2nde), [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (1ère)
- **Formule clé** :

$$v = d / t$$

- **Exercice pivot, le temps de cycle d'un robot** : $v_{\text{moy}} \approx 0{,}86$ m/s, différent de 1,05 m/s, la moyenne des deux vitesses : la vitesse moyenne n'est pas la moyenne des vitesses.

# Formes d'énergie, conversions et chaîne d'énergie *(fil 3, 3ème)*

- **Cours** : [Formes d'énergie, conversions et chaîne d'énergie](../fil-3-energie-puissance/energies-conversions.md)
- **Vient de** : [mouvements et vitesse moyenne](../fil-2-mouvement/mouvements-vitesse-moyenne.md) (fil 2)
- **Outil maths** : [proportionnalité et pourcentages](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [travail d'une force et énergie potentielle](../fil-3-energie-puissance/travail-energie.md) (1ère), [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (Tle)
- **Formule clé** :

$$E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}$$

- **Exercice pivot, le pont roulant** : La charge stocke 9 180 J ; le pont roulant transmet 76,5 % de l'énergie qu'il reçoit.

# Pression, appuis et écrasement *(fil 4, 3ème)*

- **Cours** : [Pression, appuis et écrasement](../fil-4-matiere-contrainte/pression-appuis.md)
- **Vient de** : [forces, poids et équilibre](../fil-1-forces-equilibre/forces-poids-equilibre.md) (fil 1)
- **Outil maths** : [proportionnalité et produit en croix](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [pression dans les fluides](../fil-4-matiere-contrainte/pression-fluides.md) (2nde), [loi de Hooke et traction](../fil-4-matiere-contrainte/hooke-traction.md) (1ère), puis la [contrainte en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) (BUT)
- **Formule clé** :

$$p = F / S$$

- **Exercice pivot, le bridage d'une pièce** : Avec la pastille, la pression vaut 2,55 MPa, sous la limite de 5 MPa ; avec le bout pointu, 63,7 MPa, et la pièce est marquée. La pastille accepte jusqu'à environ 392,7 N de serrage.

# Circuits électriques simples, série et dérivation *(fil 5, 3ème)*

- **Cours** : [Circuits électriques simples, série et dérivation](../fil-5-electricite-signaux/circuits-electriques-simples.md)
- **Vient de** : point de départ du fil
- **Outil maths** : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md)
- **Sert à** : [tension, courant et loi d'Ohm](../fil-5-electricite-signaux/tension-courant-ohm.md) (2nde), puis les [capteurs](../fil-5-electricite-signaux/capteurs-mesure.md) (1ère)
- **Formule clé** :

$$I = I_1 + I_2$$

- **Exercice pivot, la boucle de sécurité d'une presse** : Porte fermée, la bobine reçoit 24 V ; porte ouverte, le courant s'arrête dans toute la boucle, la bobine a 0 V et le contact ouvert a les 24 V, tandis que le voyant reste allumé.

# Principe d'inertie et schéma des forces *(fil 1, Seconde)*

- **Cours** : [Principe d'inertie et schéma des forces](../fil-1-forces-equilibre/principe-inertie-forces.md)
- **Vient de** : [forces, poids et équilibre](../fil-1-forces-equilibre/forces-poids-equilibre.md) (3ème)
- **Outil maths** : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [trigonométrie du triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- **Sert à** : [lois de Newton et équilibre d'un solide](../fil-1-forces-equilibre/lois-newton-equilibre.md) (1ère), [vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) (même classe)
- **Formule clé** :

$$\vec{v} \text{ constante} \iff \sum \vec{F} = \vec{0}$$

- **Exercice pivot, la glissière d'alimentation** : $f \approx 3{,}4$ N et $R \approx 19{,}3$ N ; le frottement vaut 17 % du poids, quelle que soit la masse.

# Vitesse instantanée et vecteur vitesse *(fil 2, Seconde)*

- **Cours** : [Vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md)
- **Vient de** : [mouvements et vitesse moyenne](../fil-2-mouvement/mouvements-vitesse-moyenne.md) (3ème)
- **Outil maths** : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (en Première)
- **Sert à** : [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (1ère), [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) (même classe)
- **Formule clé** :

$$v = \mathrm{d}x / \mathrm{d}t$$

- **Exercice pivot, la table en fin de course** : $x(t) \leq 6{,}25$ mm, avec égalité seulement pour $t = 2{,}5$ s : c'est la position d'arrêt.

# Pression d'un gaz et force d'un vérin *(fil 4, Seconde)*

- **Cours** : [Pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md)
- **Vient de** : [pression, appuis et écrasement](../fil-4-matiere-contrainte/pression-appuis.md) (3ème)
- **Outil maths** : [proportionnalité et racine carrée](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [loi de Hooke et traction](../fil-4-matiere-contrainte/hooke-traction.md) et la [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), puis la [traction et la compression en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) (BUT)
- **Formule clé** :

$$F = p \times S$$

- **Exercice pivot, ramener le chariot** : Le vérin de 50 mm rentre avec 990 N, soit 0,9 % de marge seulement ; le vérin de 63 mm rentre avec 1 682 N, soit 71 % de marge : c'est lui qu'il faut monter.

# Loi d'Ohm, puissance et énergie électriques *(fil 5, Seconde)*

- **Cours** : [Loi d'Ohm, puissance et énergie électriques](../fil-5-electricite-signaux/tension-courant-ohm.md)
- **Vient de** : [circuits électriques simples](../fil-5-electricite-signaux/circuits-electriques-simples.md) (3ème)
- **Outil maths** : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md)
- **Sert à** : [capteurs et mesure](../fil-5-electricite-signaux/capteurs-mesure.md) (1ère), puis les [moteurs électriques](../fil-5-electricite-signaux/electromecanique-moteurs.md) (BUT)
- **Formule clé** :

$$U = R \times I$$

- **Exercice pivot, l'alimentation des capteurs** : Les douze capteurs demandent 0,6 A, sous le calibre de 1 A, avec 40 % de marge ; l'alimentation fournit 14,4 W et ne peut pas alimenter plus de 20 capteurs.
