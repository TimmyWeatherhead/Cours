---
titre: Les 7 fils rouges de physique, maillon par maillon
niveau: debutant-avance
tags: [parcours, fils rouges, physique]
ordre: 1
resume: Chaque fil rouge de physique comme une chaîne : un cours par maillon, de la 3ème au BUT GMP, avec sa formule clé et son exercice pivot.
---

Chaque fil rouge est une **chaîne** : chaque maillon prolonge le précédent et prépare le suivant. Pour chaque maillon, le tableau donne la classe, la formule clé et l'exercice pivot du cours ; un clic sur une case du schéma ouvre le cours.

# Fil rouge 1 · Forces et équilibre

> Compter les forces qui s'exercent sur une pièce, puis écrire qu'elles se compensent : du poids en 3ème à la statique du solide du BUT.

```mermaid
flowchart TB
    N0["Forces, poids et équilibre<br/>3ème"]
    N1["Principe d'inertie et<br/>schéma des forces<br/>2nde"]
    N2["Lois de Newton et<br/>équilibre d'un solide<br/>1ère"]
    N3["Frottement et adhérence<br/>Tle"]
    N4["Statique du solide<br/>BUT 1"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    click N0 href "../fil-1-forces-equilibre/forces-poids-equilibre.md"
    click N1 href "../fil-1-forces-equilibre/principe-inertie-forces.md"
    click N2 href "../fil-1-forces-equilibre/lois-newton-equilibre.md"
    click N3 href "../fil-1-forces-equilibre/frottement-adherence.md"
    click N4 href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Forces, poids et équilibre : compter les flèches](../fil-1-forces-equilibre/forces-poids-equilibre.md) | 3ème | $P = m \times g$ | Le carter sur deux cales |
| [Principe d'inertie et schéma des forces](../fil-1-forces-equilibre/principe-inertie-forces.md) | Seconde | $\vec{v} \text{ constante} \iff \sum \vec{F} = \vec{0}$ | La glissière d'alimentation |
| [Lois de Newton et équilibre d'un solide](../fil-1-forces-equilibre/lois-newton-equilibre.md) | Première | $\vec{F}_{A/B} = -\,\vec{F}_{B/A}$ | L'effort de coupe et la butée |
| [Frottement et adhérence : quand une pièce glisse-t-elle ?](../fil-1-forces-equilibre/frottement-adherence.md) | Terminale | $T \leq f \times N$ | Un bridage tenu par la seule friction |
| [Statique du solide (F113) : liaisons, PFS et hyperstatisme](../fil-1-forces-equilibre/statique-solide-liaisons.md) | BAC+1 | $\sum X = 0 \quad \sum Y = 0 \quad \sum M_A = 0$ | Plaque sur trois appuis |

# Fil rouge 2 · Mouvement

> Décrire un mouvement, puis expliquer ce qui le produit : de la vitesse moyenne en 3ème à la dynamique du solide du BUT.

```mermaid
flowchart TB
    N0["Mouvements et vitesse moyenne<br/>3ème"]
    N1["Vitesse instantanée et<br/>vecteur vitesse<br/>2nde"]
    N2["Mouvement rectiligne uniformément accéléré<br/>et chute libre<br/>1ère"]
    N3["Mouvement dans le champ<br/>de pesanteur et sur<br/>un plan incliné<br/>Tle"]
    N4["Cinématique du point<br/>et du solide<br/>BUT 1"]
    N5["Dynamique du solide<br/>BUT 1"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    click N0 href "../fil-2-mouvement/mouvements-vitesse-moyenne.md"
    click N1 href "../fil-2-mouvement/mouvement-vitesse-instantanee.md"
    click N2 href "../fil-2-mouvement/mrua-chute-libre.md"
    click N3 href "../fil-2-mouvement/mouvement-parabolique-plan-incline.md"
    click N4 href "../fil-2-mouvement/cinematique-point-solide.md"
    click N5 href "../fil-2-mouvement/dynamique-solide.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Mouvements et vitesse moyenne : décrire avant de calculer](../fil-2-mouvement/mouvements-vitesse-moyenne.md) | 3ème | $v = d / t$ | Le temps de cycle d'un robot |
| [Vitesse instantanée et vecteur vitesse](../fil-2-mouvement/mouvement-vitesse-instantanee.md) | Seconde | $v = \mathrm{d}x / \mathrm{d}t$ | La table en fin de course |
| [Mouvement rectiligne uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) | Première | $x = x_0 + v_0 \, t + a \, t^2 / 2$ | Le déplacement d'un axe de machine |
| [Mouvement dans le champ de pesanteur et sur un plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) | Terminale | $\sum \vec{F}_{\text{ext}} = m \, \vec{a}$ | Du plan de chargement au bac |
| [Cinématique du point et du solide (F214)](../fil-2-mouvement/cinematique-point-solide.md) | BAC+1 | $V = R \, \omega$ | Le coulisseau d'une presse |
| [Dynamique du solide (F313)](../fil-2-mouvement/dynamique-solide.md) | BAC+1 | $\sum M_\Delta = J_\Delta \, \ddot{\theta}$ | Le démarrage d'une broche de tour |

# Fil rouge 3 · Énergie et puissance

> Suivre l'énergie d'une machine, de la source à l'outil : des formes d'énergie en 3ème au bilan de puissance et au choix d'un moteur au BUT.

```mermaid
flowchart TB
    N0["Formes d'énergie, conversions<br/>et chaîne d'énergie<br/>3ème"]
    N1["Travail d'une force et<br/>énergie potentielle de pesanteur<br/>1ère"]
    N2["Énergie cinétique, énergie<br/>mécanique et conservation<br/>1ère"]
    N3["Puissance, couple et<br/>rendement d'une chaîne<br/>Tle"]
    N4["Poulies, palans et<br/>transmissions par courroie<br/>BUT 1"]
    N5["Énergétique<br/>BUT 2"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    click N0 href "../fil-3-energie-puissance/energies-conversions.md"
    click N1 href "../fil-3-energie-puissance/travail-energie.md"
    click N2 href "../fil-3-energie-puissance/energie-cinetique-potentielle.md"
    click N3 href "../fil-3-energie-puissance/puissance-rendement.md"
    click N4 href "../fil-3-energie-puissance/poulies-palans-courroies.md"
    click N5 href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Formes d'énergie, conversions et chaîne d'énergie](../fil-3-energie-puissance/energies-conversions.md) | 3ème | $E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}$ | Le pont roulant |
| [Travail d'une force et énergie potentielle de pesanteur](../fil-3-energie-puissance/travail-energie.md) | Première | $W = F \, d \cos\theta$ | La rampe de chargement |
| [Énergie cinétique, énergie mécanique et conservation](../fil-3-energie-puissance/energie-cinetique-potentielle.md) | Première | $E_c = m \, v^2 / 2$ | Le freinage du chariot |
| [Puissance, couple et rendement d'une chaîne](../fil-3-energie-puissance/puissance-rendement.md) | Terminale | $P = C \, \omega$ | Le convoyeur de l'atelier |
| [Poulies, palans et transmissions par courroie](../fil-3-energie-puissance/poulies-palans-courroies.md) | BAC+1 | $F = P / n \qquad N_2 / N_1 = d_1 / d_2$ | Le palan électrique de l'atelier |
| [Énergétique (F314) : bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md) | BAC+2 | $P_{\text{absorbée}} = P_{\text{utile}} / \eta$ | Le bilan annuel d'une fraiseuse |

# Fil rouge 4 · Matière sous contrainte

> Comprendre comment une force agit sur la matière : de la pression d'un appui en 3ème à l'allongement d'une barre en Première, avant la résistance des matériaux du BUT.

```mermaid
flowchart TB
    N0["Pression, appuis et écrasement<br/>3ème"]
    N1["Pression d'un gaz et<br/>force d'un vérin<br/>2nde"]
    N2["Loi de Hooke, essai<br/>de traction et allongement<br/>1ère"]
    N0 --> N1
    N1 --> N2
    click N0 href "../fil-4-matiere-contrainte/pression-appuis.md"
    click N1 href "../fil-4-matiere-contrainte/pression-fluides.md"
    click N2 href "../fil-4-matiere-contrainte/hooke-traction.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Pression, appuis et écrasement](../fil-4-matiere-contrainte/pression-appuis.md) | 3ème | $p = F / S$ | Le bridage d'une pièce |
| [Pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) | Seconde | $F = p \times S$ | Ramener le chariot |
| [Loi de Hooke, essai de traction et allongement](../fil-4-matiere-contrainte/hooke-traction.md) | Première | $\sigma = E \, \varepsilon$ | Le tirant de la potence |

# Fil rouge 5 · Électricité et signaux

> Suivre le courant d'une machine, de la boucle simple en 3ème au moteur électrique et à l'asservissement au BUT, en passant par la loi d'Ohm, les capteurs et les signaux sinusoïdaux.

```mermaid
flowchart TB
    N0["Circuits électriques simples,<br/>série et dérivation<br/>3ème"]
    N1["Loi d'Ohm, puissance<br/>et énergie électriques<br/>2nde"]
    N2["Capteurs, chaîne de<br/>mesure et incertitude<br/>1ère"]
    N3["Signaux sinusoïdaux et<br/>courant alternatif<br/>Tle"]
    N4["Moteurs électriques et<br/>chaîne d'énergie<br/>BUT 1"]
    N5["Asservissements et régulation<br/>BUT 2"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    click N0 href "../fil-5-electricite-signaux/circuits-electriques-simples.md"
    click N1 href "../fil-5-electricite-signaux/tension-courant-ohm.md"
    click N2 href "../fil-5-electricite-signaux/capteurs-mesure.md"
    click N3 href "../fil-5-electricite-signaux/signaux-sinusoidaux.md"
    click N4 href "../fil-5-electricite-signaux/electromecanique-moteurs.md"
    click N5 href "../fil-5-electricite-signaux/asservissements.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Circuits électriques simples, série et dérivation](../fil-5-electricite-signaux/circuits-electriques-simples.md) | 3ème | $I = I_1 + I_2$ | La boucle de sécurité d'une presse |
| [Loi d'Ohm, puissance et énergie électriques](../fil-5-electricite-signaux/tension-courant-ohm.md) | Seconde | $U = R \times I$ | L'alimentation des capteurs |
| [Capteurs, chaîne de mesure et incertitude](../fil-5-electricite-signaux/capteurs-mesure.md) | Première | $U = a \times x + b$ | Choisir le capteur d'un four |
| [Signaux sinusoïdaux et courant alternatif](../fil-5-electricite-signaux/signaux-sinusoidaux.md) | Terminale | $U_{\text{eff}} = U_{\max} / \sqrt{2}$ | Le capteur de vibration d'une broche |
| [Moteurs électriques et chaîne d'énergie](../fil-5-electricite-signaux/electromecanique-moteurs.md) | BAC+1 | $\eta = P_{\text{utile}} / P_{\text{absorbée}}$ | Le moteur d'un convoyeur |
| [Asservissements et régulation](../fil-5-electricite-signaux/asservissements.md) | BAC+2 | $\varepsilon = \text{consigne} - \text{mesure}$ | Le régulateur PI d'un four |

# Fil rouge 6 · Thermique

> Suivre la chaleur d'une machine, de la dilatation des pièces en Terminale aux transferts thermiques et à l'incertitude de mesure au BUT : chauffer agrandit, la chaleur voyage, et la température brouille les mesures.

```mermaid
flowchart TB
    N0["Dilatation thermique<br/>Tle"]
    N1["Chaleur et transferts thermiques<br/>BUT 1"]
    N2["Incertitude thermique de mesure<br/>BUT 2"]
    N0 --> N1
    N1 --> N2
    click N0 href "../fil-6-thermique/dilatation-thermique.md"
    click N1 href "../fil-6-thermique/chaleur-transferts.md"
    click N2 href "../fil-6-thermique/incertitude-thermique-mesure.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Dilatation thermique](../fil-6-thermique/dilatation-thermique.md) | Terminale | $\Delta L = \alpha \, L \, \Delta\theta$ | Le montage par retrait |
| [Chaleur et transferts thermiques](../fil-6-thermique/chaleur-transferts.md) | BAC+1 | $\tau = m \, c / (h \, S)$ | La broche d'un centre d'usinage |
| [Incertitude thermique de mesure](../fil-6-thermique/incertitude-thermique-mesure.md) | BAC+2 | $u = a / \sqrt{3}$ | Le contrôle d'un arbre Ø 50 g6 |

# Fil rouge 7 · Fluides et hydraulique

> Suivre l'huile d'une presse, de la pression qui grandit avec la profondeur en Première au débit en Terminale, puis à la puissance hydraulique et aux vérins au BUT : la pression pousse, le débit fait bouger, leur produit se paie en watts.

```mermaid
flowchart TB
    N0["Pression et statique<br/>des fluides<br/>1ère"]
    N1["Débit et continuité<br/>Tle"]
    N2["Puissance hydraulique et vérins<br/>BUT 1"]
    N0 --> N1
    N1 --> N2
    click N0 href "../fil-7-fluides/pression-statique-fluides.md"
    click N1 href "../fil-7-fluides/debit-continuite.md"
    click N2 href "../fil-7-fluides/puissance-hydraulique-verins.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) | Première | $p = p_0 + \rho \, g \, h$ | La presse d'atelier |
| [Débit et continuité](../fil-7-fluides/debit-continuite.md) | Terminale | $Q = S \times v$ | Le cycle de la presse |
| [Puissance hydraulique et vérins](../fil-7-fluides/puissance-hydraulique-verins.md) | BAC+1 | $P = p \times Q$ | La centrale de la presse |

# Fil rouge 8 · Mécanique des fluides

> La mécanique des fluides du BUT au master, de BAC+1 à BAC+4 : la poussée sur une paroi, l'écoulement d'un fluide parfait, les pertes de charge des fluides réels, les efforts d'un jet et d'un réseau, jusqu'aux équations de Navier-Stokes.

```mermaid
flowchart TB
    N0["Forces de pression<br/>sur les parois<br/>BUT 1"]
    N1["Écoulement d'un fluide parfait<br/>BUT 2"]
    N2["Écoulement d'un fluide réel<br/>BUT 2"]
    N3["Quantité de mouvement d'un<br/>fluide, efforts sur les<br/>coudes et les jets,<br/>pompe sur son réseau<br/>Bac+3"]
    N4["Équations de Navier-Stokes, écoulements<br/>de Couette et de<br/>Poiseuille, couche limite<br/>Bac+4"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    click N0 href "../fil-8-mecanique-fluides/forces-pression-parois.md"
    click N1 href "../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md"
    click N2 href "../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md"
    click N3 href "../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md"
    click N4 href "../fil-8-mecanique-fluides/navier-stokes-poiseuille-couche-limite.md"
```

| Maillon | Classe | Formule clé | Exercice pivot |
|---|---|---|---|
| [Forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) | BAC+1 | $F = \rho \, g \, h_G \, S$ | La trappe de vidange de la cuve de trempe |
| [Écoulement d'un fluide parfait : théorème de Bernoulli](../fil-8-mecanique-fluides/bernoulli-fluide-parfait.md) | BAC+2 | $p + \rho v^2 / 2 + \rho g z = \text{cste}$ | L'arrosage centralisé de l'atelier |
| [Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge](../fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md) | BAC+2 | $\Delta h = \lambda \frac{L}{D} \frac{v^2}{2 g}$ | L'arrosage centralisé, en fluide réel |
| [Quantité de mouvement d'un fluide, efforts sur les coudes et les jets, pompe sur son réseau](../fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md) | BAC+3 | $\sum F = \rho Q (v_2 - v_1)$ | Choisir et régler la pompe d'arrosage |
| [Équations de Navier-Stokes, écoulements de Couette et de Poiseuille, couche limite](../fil-8-mecanique-fluides/navier-stokes-poiseuille-couche-limite.md) | BAC+4 | $Q = \pi R^4 \Delta p / (8 \mu L)$ | La dérive de la presse |
