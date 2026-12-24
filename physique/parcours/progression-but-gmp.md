---
titre: Progression · BUT GMP
niveau: avance
tags: [parcours, progression, but-gmp]
ordre: 4
resume: Palier 3 : les cours de physique du BUT Génie mécanique et productique, avec ce qui vient avant, ce qui suit, l'outil de maths et l'exercice pivot de chaque cours.
---

> Objectif du palier : **dimensionner**. Chaque cours se termine par une décision d'atelier : un moteur, un diamètre, un réglage, une conformité.
>
> Ordre conseillé : avancer classe par classe en passant d'un fil à l'autre, plutôt que de finir un fil avant d'ouvrir le suivant.

```mermaid
flowchart TB
    subgraph F1["Fil 1"]
        N0["Statique du solide<br/>BUT 1"]
    end
    subgraph F2["Fil 2"]
        N1["Cinématique du point<br/>et du solide<br/>BUT 1"]
        N2["Dynamique du solide<br/>BUT 1"]
    end
    subgraph F3["Fil 3"]
        N3["Poulies, palans et<br/>transmissions par courroie<br/>BUT 1"]
        N4["Énergétique<br/>BUT 2"]
    end
    subgraph F5["Fil 5"]
        N5["Moteurs électriques et<br/>chaîne d'énergie<br/>BUT 1"]
        N6["Asservissements et régulation<br/>BUT 2"]
    end
    subgraph F6["Fil 6"]
        N7["Chaleur et transferts thermiques<br/>BUT 1"]
        N8["Incertitude thermique de mesure<br/>BUT 2"]
    end
    subgraph F7["Fil 7"]
        N9["Puissance hydraulique et vérins<br/>BUT 1"]
    end
    subgraph F8["Fil 8"]
        N10["Forces de pression<br/>sur les parois<br/>BUT 1"]
        N11["Écoulement d'un fluide parfait<br/>BUT 2"]
        N12["Écoulement d'un fluide réel<br/>BUT 2"]
    end
    N1 --> N2
    N3 --> N4
    N5 --> N6
    N7 --> N8
    N10 --> N11
    N11 --> N12
    click N0 href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
    click N1 href "../fil-2-mouvement/cinematique-point-solide.md"
    click N2 href "../fil-2-mouvement/dynamique-solide.md"
    click N3 href "../fil-3-energie-puissance/poulies-palans-courroies.md"
    click N4 href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
    click N5 href "../fil-5-electricite-signaux/electromecanique-moteurs.md"
    click N6 href "../fil-5-electricite-signaux/asservissements.md"
    click N7 href "../fil-6-thermique/chaleur-transferts.md"
    click N8 href "../fil-6-thermique/incertitude-thermique-mesure.md"
    click N9 href "../fil-7-fluides/puissance-hydraulique-verins.md"
    click N10 href "../fil-8-mecanique-fluides/forces-pression-parois.md"
    click N11 href "../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md"
    click N12 href "../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md"
```

# Statique du solide (F113) : liaisons, PFS et hyperstatisme *(fil 1, BAC+1)*

- **Cours** : [Statique du solide (F113) : liaisons, PFS et hyperstatisme](../fil-1-forces-equilibre/statique-solide-liaisons.md)
- **Vient de** : [frottement et adhérence](../fil-1-forces-equilibre/frottement-adherence.md) (Tle), [lois de Newton et équilibre](../fil-1-forces-equilibre/lois-newton-equilibre.md) (1ère)
- **Outil maths** : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport des moments), [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) (systèmes d'équations)
- **Sert à** : RDM, dimensionnement des montages d'usinage, dynamique du solide
- **Formule clé** :

$$\sum X = 0 \quad \sum Y = 0 \quad \sum M_A = 0$$

- **Exercice pivot, plaque sur trois appuis** : $R_1 = R_2 = 130$ N et $R_3 = 260$ N : l'appui $A_3$ porte la moitié du poids.

# Cinématique du point et du solide (F214) *(fil 2, BAC+1)*

- **Cours** : [Cinématique du point et du solide (F214)](../fil-2-mouvement/cinematique-point-solide.md)
- **Vient de** : [mouvement dans le champ de pesanteur et sur un plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) (Tle)
- **Outil maths** : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport), [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md)
- **Sert à** : [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT), analyse des mécanismes, lois entrée-sortie
- **Formule clé** :

$$V = R \, \omega$$

- **Exercice pivot, le coulisseau d'une presse** : $V_B \approx 3{,}07$ m/s à 60° et 3,14 m/s à 90°.

# Dynamique du solide (F313) *(fil 2, BAC+1)*

- **Cours** : [Dynamique du solide (F313)](../fil-2-mouvement/dynamique-solide.md)
- **Vient de** : [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT)
- **Outil maths** : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) (moment d'inertie)
- **Sert à** : choix des motorisations, dimensionnement des guidages, équilibrage des rotors
- **Formule clé** :

$$\sum M_\Delta = J_\Delta \, \ddot{\theta}$$

- **Exercice pivot, le démarrage d'une broche de tour** : Avec la pièce de 120 mm, 11,7 N·m suffisent ($< 15$ N·m) ; avec celle de 240 mm, il faudrait 61,9 N·m, et le moteur met 8,3 s.

# Poulies, palans et transmissions par courroie *(fil 3, BAC+1)*

- **Cours** : [Poulies, palans et transmissions par courroie](../fil-3-energie-puissance/poulies-palans-courroies.md)
- **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (Tle), [travail d'une force](../fil-3-energie-puissance/travail-energie.md) (1ère), [cinématique du point et du solide](../fil-2-mouvement/cinematique-point-solide.md) (BUT)
- **Outil maths** : [suites](../../mathematiques/fil-1-linearite/suites-limites.md) (somme géométrique), [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)
- **Sert à** : [bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md) (BUT)
- **Formule clé** :

$$F = P / n \qquad N_2 / N_1 = d_1 / d_2$$

- **Exercice pivot, le palan électrique de l'atelier** : Le câble tire 2 607 N ; une poulie menée de 315 mm donne 5,98 m/min ; le moteur doit fournir 602 W, donc on installe le moteur de 0,75 kW.

# Moteurs électriques et chaîne d'énergie *(fil 5, BAC+1)*

- **Cours** : [Moteurs électriques et chaîne d'énergie](../fil-5-electricite-signaux/electromecanique-moteurs.md)
- **Vient de** : [signaux sinusoïdaux](../fil-5-electricite-signaux/signaux-sinusoidaux.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (fil 3)
- **Outil maths** : [transmissions et engrenages](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- **Sert à** : [asservissements](../fil-5-electricite-signaux/asservissements.md) (BUT)
- **Formule clé** :

$$\eta = P_{\text{utile}} / P_{\text{absorbée}}$$

- **Exercice pivot, le moteur d'un convoyeur** : Le moteur absorbe 5 889 W et fournit 5 300 W, soit 35 N·m avec un glissement de 3,3 % ; le tambour reçoit 5 035 W, soit 663 N·m à 72,5 tr/min ; la bande tire 3 316 N à 1,52 m/s.

# Chaleur et transferts thermiques *(fil 6, BAC+1)*

- **Cours** : [Chaleur et transferts thermiques](../fil-6-thermique/chaleur-transferts.md)
- **Vient de** : [dilatation thermique](../fil-6-thermique/dilatation-thermique.md) (Tle) et [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md) (fil 3)
- **Outil maths** : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) et [exponentielle](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)
- **Sert à** : [incertitude thermique de mesure](../fil-6-thermique/incertitude-thermique-mesure.md) (BUT)
- **Formule clé** :

$$\tau = m \, c / (h \, S)$$

- **Exercice pivot, la broche d'un centre d'usinage** : À l'air, la broche monte à 53,3 °C en $\tau \approx 12$ min et l'arbre s'allonge de 0,12 mm ; refroidie par eau, elle tend vers 23,3 °C avec $\tau \approx 74$ s, mais 12 µm dépassent encore les ± 5 µm admis, soit 1,38 °C : il faut réguler la température.

# Puissance hydraulique et vérins *(fil 7, BAC+1)*

- **Cours** : [Puissance hydraulique et vérins](../fil-7-fluides/puissance-hydraulique-verins.md)
- **Vient de** : [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md)
- **Outil maths** : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- **Sert à** : refroidir une centrale avec le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) (BUT)
- **Formule clé** :

$$P = p \times Q$$

- **Exercice pivot, la centrale de la presse** : Pour une course en 2 s, la pompe débite 47,1 L/min et absorbe 1 674 W : il faut un moteur de 2,2 kW. Les 175 W de pertes moyennes stabilisent l'huile vers 31,7 °C, sans échangeur.

# Forces de pression sur les parois *(fil 8, BAC+1)*

- **Cours** : [Forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md)
- **Vient de** : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT)
- **Outil maths** : [intégrales](../../mathematiques/fil-1-linearite/integrales.md), [moments quadratiques](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md)
- **Sert à** : [Bernoulli et le fluide parfait](../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md) (BUT), dimensionner les cuves, trappes, hublots et vannes
- **Formule clé** :

$$F = \rho \, g \, h_G \, S$$

- **Exercice pivot, la trappe de vidange de la cuve de trempe** : Le verrou reprend 1 309 N, 1 963 N avec la sécurité : le modèle de 1,6 kN ne suffit pas, on monte le verrou de 2,5 kN.

# Énergétique (F314) : bilans de puissance et choix d'un moteur *(fil 3, BAC+2)*

- **Cours** : [Énergétique (F314) : bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md)
- **Vient de** : [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) (Tle), [poulies, palans et courroies](../fil-3-energie-puissance/poulies-palans-courroies.md) (BUT), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md) (BUT)
- **Outil maths** : [intégrales](../../mathematiques/fil-1-linearite/integrales.md)
- **Sert à** : choix des motorisations, audit énergétique d'un atelier, coût de revient d'une pièce
- **Formule clé** :

$$P_{\text{absorbée}} = P_{\text{utile}} / \eta$$

- **Exercice pivot, le bilan annuel d'une fraiseuse** : La fraiseuse appelle environ 1 411 kWh par an, soit 352,74 € ; un moteur de rendement 0,93 économise environ 10,95 € par an et par machine.

# Asservissements et régulation *(fil 5, BAC+2)*

- **Cours** : [Asservissements et régulation](../fil-5-electricite-signaux/asservissements.md)
- **Vient de** : [moteurs électriques et chaîne d'énergie](../fil-5-electricite-signaux/electromecanique-moteurs.md) (BUT), [capteurs et mesure](../fil-5-electricite-signaux/capteurs-mesure.md) (1ère)
- **Outil maths** : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md)
- **Sert à** : réglage des axes de machines à commande numérique, des variateurs et des fours ; c'est le dernier cours du fil 5
- **Formule clé** :

$$\varepsilon = \text{consigne} - \text{mesure}$$

- **Exercice pivot, le régulateur PI d'un four** : Les erreurs valent 20, 12, 6 et 2 °C et les commandes 60, 56, 50 et 44 % ; le terme P s'efface pendant que le terme I monte vers 40 %, la puissance d'entretien. P seul laisserait 20 °C d'erreur ; le PI l'annule.

# Incertitude thermique de mesure *(fil 6, BAC+2)*

- **Cours** : [Incertitude thermique de mesure](../fil-6-thermique/incertitude-thermique-mesure.md)
- **Vient de** : [dilatation thermique](../fil-6-thermique/dilatation-thermique.md) (Tle) et [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) (BUT)
- **Outil maths** : [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md)
- **Sert à** : la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) du fil 7 de mathématiques
- **Formule clé** :

$$u = a / \sqrt{3}$$

- **Exercice pivot, le contrôle d'un arbre Ø 50 g6** : Dans l'atelier, la mesure corrigée − 23,55 µm ± 1,52 µm chevauche la limite : on ne peut pas décider. Sans correction, on déclarerait la pièce conforme sans l'avoir prouvé. En salle, − 23,6 µm ± 1,28 µm prouve la conformité.

# Écoulement d'un fluide parfait : théorème de Bernoulli *(fil 8, BAC+2)*

- **Cours** : [Écoulement d'un fluide parfait : théorème de Bernoulli](../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md)
- **Vient de** : [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) (BUT), [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle), [énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère)
- **Outil maths** : [racine carrée et fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md)
- **Sert à** : [les fluides réels et les pertes de charge](../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md) (BUT), le choix d'une pompe
- **Formule clé** :

$$p + \rho v^2 / 2 + \rho g z = \text{cste}$$

- **Exercice pivot, l'arrosage centralisé de l'atelier** : La pompe débite 72,4 L/min sous 9,84 m de hauteur manométrique ; elle absorbe 212 W, donc on installe le moteur de 0,25 kW. Les pertes de charge du cours suivant augmenteront encore ce besoin.

# Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge *(fil 8, BAC+2)*

- **Cours** : [Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge](../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md)
- **Vient de** : [Bernoulli pour un fluide parfait](../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md) (BUT), [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT)
- **Outil maths** : [logarithme décimal](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)
- **Sert à** : le choix d'une pompe sur un réseau réel, [les efforts sur les coudes et les jets](../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md) (BAC+3)
- **Formule clé** :

$$\Delta h = \lambda \frac{L}{D} \frac{v^2}{2 g}$$

- **Exercice pivot, l'arrosage centralisé, en fluide réel** : Les pertes de charge portent la hauteur manométrique de 9,84 m à 13,52 m ; la pompe absorbe 291 W, plus que les 0,25 kW choisis en fluide parfait : on installe le moteur de 0,37 kW.
