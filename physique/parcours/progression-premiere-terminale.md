---
titre: Progression · de la 1ère à la Terminale
niveau: intermediaire
tags: [parcours, progression, premiere, terminale]
ordre: 3
resume: Palier 2 : les lois du lycée, de Newton à la puissance hydraulique, avec ce qui vient avant, ce qui suit, l'outil de maths et l'exercice pivot de chaque cours.
---

> Objectif du palier : **passer de la description aux lois**. Les relations deviennent quantitatives et la dérivée entre dans la physique.
>
> Ordre conseillé : avancer classe par classe en passant d'un fil à l'autre, plutôt que de finir un fil avant d'ouvrir le suivant.

```mermaid
flowchart TB
    subgraph F1["Fil 1"]
        N0["Lois de Newton et<br/>équilibre d'un solide<br/>1ère"]
        N1["Frottement et adhérence<br/>Tle"]
    end
    subgraph F2["Fil 2"]
        N2["Mouvement rectiligne uniformément accéléré<br/>et chute libre<br/>1ère"]
        N3["Mouvement dans le champ<br/>de pesanteur et sur<br/>un plan incliné<br/>Tle"]
    end
    subgraph F3["Fil 3"]
        N4["Travail d'une force et<br/>énergie potentielle de pesanteur<br/>1ère"]
        N5["Énergie cinétique, énergie<br/>mécanique et conservation<br/>1ère"]
        N6["Puissance, couple et<br/>rendement d'une chaîne<br/>Tle"]
    end
    subgraph F4["Fil 4"]
        N7["Loi de Hooke, essai<br/>de traction et allongement<br/>1ère"]
    end
    subgraph F5["Fil 5"]
        N8["Capteurs, chaîne de<br/>mesure et incertitude<br/>1ère"]
        N9["Signaux sinusoïdaux et<br/>courant alternatif<br/>Tle"]
    end
    subgraph F6["Fil 6"]
        N10["Dilatation thermique<br/>Tle"]
    end
    subgraph F7["Fil 7"]
        N11["Pression et statique<br/>des fluides<br/>1ère"]
        N12["Débit et continuité<br/>Tle"]
    end
    N0 --> N1
    N2 --> N3
    N4 --> N5
    N5 --> N6
    N8 --> N9
    N11 --> N12
    click N0 href "../fil-1-forces-equilibre/lois-newton-equilibre.md"
    click N1 href "../fil-1-forces-equilibre/frottement-adherence.md"
    click N2 href "../fil-2-mouvement/mrua-chute-libre.md"
    click N3 href "../fil-2-mouvement/mouvement-parabolique-plan-incline.md"
    click N4 href "../fil-3-energie-puissance/travail-energie.md"
    click N5 href "../fil-3-energie-puissance/energie-cinetique-potentielle.md"
    click N6 href "../fil-3-energie-puissance/puissance-rendement.md"
    click N7 href "../fil-4-matiere-contrainte/hooke-traction.md"
    click N8 href "../fil-5-electricite-signaux/capteurs-mesure.md"
    click N9 href "../fil-5-electricite-signaux/signaux-sinusoidaux.md"
    click N10 href "../fil-6-thermique/dilatation-thermique.md"
    click N11 href "../fil-7-fluides/pression-statique-fluides.md"
    click N12 href "../fil-7-fluides/debit-continuite.md"
```

# Lois de Newton et équilibre d'un solide *(fil 1, Première)*

- **Cours** : [Lois de Newton et équilibre d'un solide](../fil-1-forces-equilibre/lois-newton-equilibre.md)
- **Vient de** : [principe d'inertie et schéma des forces](../fil-1-forces-equilibre/principe-inertie-forces.md) (2nde)
- **Outil maths** : [produit scalaire et projection](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- **Sert à** : [frottement et adhérence](../fil-1-forces-equilibre/frottement-adherence.md) (Tle), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT), [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (même classe)
- **Formule clé** :

$$\vec{F}_{A/B} = -\,\vec{F}_{B/A}$$

- **Exercice pivot, l'effort de coupe et la butée** : La butée retient la pièce avec 600 N ; la pièce pousse la butée avec 600 N vers la droite ; la table porte 678,5 N.

# Mouvement rectiligne uniformément accéléré et chute libre *(fil 2, Première)*

- **Cours** : [Mouvement rectiligne uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md)
- **Vient de** : [vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) (2nde)
- **Outil maths** : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (même classe)
- **Sert à** : [mouvement dans le champ de pesanteur et sur un plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) (Tle), [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT)
- **Formule clé** :

$$x = x_0 + v_0 \, t + a \, t^2 / 2$$

- **Exercice pivot, le déplacement d'un axe de machine** : $t = 0{,}5$ s ; $F = 200$ N pendant l'accélération, $F = 0$ pendant le palier.

# Travail d'une force et énergie potentielle de pesanteur *(fil 3, Première)*

- **Cours** : [Travail d'une force et énergie potentielle de pesanteur](../fil-3-energie-puissance/travail-energie.md)
- **Vient de** : [formes d'énergie et conversions](../fil-3-energie-puissance/energies-conversions.md) (3ème)
- **Outil maths** : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md)
- **Sert à** : [énergie cinétique et énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère), [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (Tle)
- **Formule clé** :

$$W = F \, d \cos\theta$$

- **Exercice pivot, la rampe de chargement** : Le poids fournit 149,3 J, le frottement en retire 60 J : il reste 89,3 J pour faire accélérer la pièce.

# Énergie cinétique, énergie mécanique et conservation *(fil 3, Première)*

- **Cours** : [Énergie cinétique, énergie mécanique et conservation](../fil-3-energie-puissance/energie-cinetique-potentielle.md)
- **Vient de** : [travail d'une force et énergie potentielle](../fil-3-energie-puissance/travail-energie.md) (1ère), [mouvement rectiligne uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (fil 2)
- **Outil maths** : [racine carrée et second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md)
- **Sert à** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (Tle), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT)
- **Formule clé** :

$$E_c = m \, v^2 / 2$$

- **Exercice pivot, le freinage du chariot** : Le chariot s'arrête en 2,25 m ; un système de récupération à 60 % récupère 202,5 J, et 135 J partent en chaleur.

# Loi de Hooke, essai de traction et allongement *(fil 4, Première)*

- **Cours** : [Loi de Hooke, essai de traction et allongement](../fil-4-matiere-contrainte/hooke-traction.md)
- **Vient de** : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) (2nde)
- **Outil maths** : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [contrainte, déformation et essai de traction](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) puis [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) en résistance des matériaux (BUT)
- **Formule clé** :

$$\sigma = E \, \varepsilon$$

- **Exercice pivot, le tirant de la potence** : Le tirant de 8 mm travaille à 198,9 MPa, trop près de $R_e$ ; il faut au moins 10,4 mm de diamètre, et le rond de 12 mm donne 88,4 MPa, un allongement de 0,51 mm et un rapport $R_e / \sigma$ de 2,66.

# Capteurs, chaîne de mesure et incertitude *(fil 5, Première)*

- **Cours** : [Capteurs, chaîne de mesure et incertitude](../fil-5-electricite-signaux/capteurs-mesure.md)
- **Vient de** : [loi d'Ohm, puissance et énergie](../fil-5-electricite-signaux/tension-courant-ohm.md) (2nde)
- **Outil maths** : [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md), puis [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md)
- **Sert à** : [signaux sinusoïdaux](../fil-5-electricite-signaux/signaux-sinusoidaux.md) (Tle), puis les [asservissements](../fil-5-electricite-signaux/asservissements.md) (BUT)
- **Formule clé** :

$$U = a \times x + b$$

- **Exercice pivot, choisir le capteur d'un four** : Seul le capteur B convient pour une consigne à ± 5 °C : il la garantit tant que son affichage reste entre 847 et 853 °C. Son résultat s'écrit $850 \pm 2$ °C.

# Pression et statique des fluides *(fil 7, Première)*

- **Cours** : [Pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md)
- **Vient de** : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) (2nde)
- **Outil maths** : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle), puis la [puissance hydraulique et les vérins](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT), et les [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) (BUT)
- **Formule clé** :

$$p = p_0 + \rho \, g \, h$$

- **Exercice pivot, la presse d'atelier** : À 120 bar, le vérin pousse 94,2 kN en extension et tire 64,7 kN en rentrée ; chaque aller-retour demande 1,57 L puis 1,08 L d'huile.

# Frottement et adhérence : quand une pièce glisse-t-elle ? *(fil 1, Terminale)*

- **Cours** : [Frottement et adhérence : quand une pièce glisse-t-elle ?](../fil-1-forces-equilibre/frottement-adherence.md)
- **Vient de** : [lois de Newton et équilibre d'un solide](../fil-1-forces-equilibre/lois-newton-equilibre.md) (1ère)
- **Outil maths** : [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (tangente d'un angle), [fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md)
- **Sert à** : [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT : liaisons avec frottement, vérification d'un bridage), [plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) (même classe)
- **Formule clé** :

$$T \leq f \times N$$

- **Exercice pivot, un bridage tenu par la seule friction** : La marge vaut 2,17 sous 120 N mais 1,30 sous 200 N ; il faudrait serrer à 780 N au moins.

# Mouvement dans le champ de pesanteur et sur un plan incliné *(fil 2, Terminale)*

- **Cours** : [Mouvement dans le champ de pesanteur et sur un plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md)
- **Vient de** : [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (1ère)
- **Outil maths** : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- **Sert à** : [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT)
- **Formule clé** :

$$\sum \vec{F}_{\text{ext}} = m \, \vec{a}$$

- **Exercice pivot, du plan de chargement au bac** : $0{,}20 < 0{,}26 < 0{,}50$ : la pièce tombe dans le bac.

# Puissance, couple et rendement d'une chaîne *(fil 3, Terminale)*

- **Cours** : [Puissance, couple et rendement d'une chaîne](../fil-3-energie-puissance/puissance-rendement.md)
- **Vient de** : [énergie cinétique et énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère), [travail d'une force](../fil-3-energie-puissance/travail-energie.md) (1ère)
- **Outil maths** : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md)
- **Sert à** : [poulies, palans et courroies](../fil-3-energie-puissance/poulies-palans-courroies.md) (BUT), [bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md) (BUT)
- **Formule clé** :

$$P = C \, \omega$$

- **Exercice pivot, le convoyeur de l'atelier** : Le tambour reçoit 3 420 W sous environ 450 N·m ; la séance coûte 2,50 €, dont environ 0,36 € de pertes.

# Signaux sinusoïdaux et courant alternatif *(fil 5, Terminale)*

- **Cours** : [Signaux sinusoïdaux et courant alternatif](../fil-5-electricite-signaux/signaux-sinusoidaux.md)
- **Vient de** : [capteurs et mesure](../fil-5-electricite-signaux/capteurs-mesure.md) (1ère)
- **Outil maths** : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md), puis [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md)
- **Sert à** : [moteurs électriques](../fil-5-electricite-signaux/electromecanique-moteurs.md) (BUT), puis les [asservissements](../fil-5-electricite-signaux/asservissements.md) (BUT)
- **Formule clé** :

$$U_{\text{eff}} = U_{\max} / \sqrt{2}$$

- **Exercice pivot, le capteur de vibration d'une broche** : Le signal a une crête de 1,2 V, une valeur efficace de 0,85 V, une fréquence de 100 Hz et une période de 10 ms ; il vibre une fois par tour de broche, ce qui fait soupçonner un balourd.

# Dilatation thermique *(fil 6, Terminale)*

- **Cours** : [Dilatation thermique](../fil-6-thermique/dilatation-thermique.md)
- **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3 : les pertes chauffent)
- **Outil maths** : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : [chaleur et transferts thermiques](../fil-6-thermique/chaleur-transferts.md) (BUT), puis l'[incertitude thermique de mesure](../fil-6-thermique/incertitude-thermique-mesure.md) (BUT)
- **Formule clé** :

$$\Delta L = \alpha \, L \, \Delta\theta$$

- **Exercice pivot, le montage par retrait** : L'alésage doit gagner 0,14 mm : on chauffe la couronne d'environ 146 °C, jusqu'à 166 °C ; dès 62 °C, elle n'est plus serrée.

# Débit et continuité *(fil 7, Terminale)*

- **Cours** : [Débit et continuité](../fil-7-fluides/debit-continuite.md)
- **Vient de** : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère) et [vitesse instantanée](../fil-2-mouvement/mouvement-vitesse-instantanee.md)
- **Outil maths** : [intégrales](../../mathematiques/fil-1-linearite/integrales.md)
- **Sert à** : [puissance hydraulique et vérins](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT)
- **Formule clé** :

$$Q = S \times v$$

- **Exercice pivot, le cycle de la presse** : Avec 15 L/min, le cycle dure 13,6 s ; il faut au moins 22,71 L/min, et la pompe de 25 L/min donne 9,36 s. En rentrée, 36,4 L/min reviennent au réservoir : la ligne de retour se dimensionne pour ce débit.
