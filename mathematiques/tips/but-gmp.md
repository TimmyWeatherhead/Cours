---
titre: Tips BUT GMP : les réflexes du métier
niveau: avance
classe: BAC+2
tags: [but-gmp, tips, astuces, loi normale, GUM, MMT, capabilité, torseurs, moindres carrés, fiabilité, Bézier]
ordre: 5
resume: Les réflexes de l'ingénieur GMP : budget d'incertitude, décision de conformité, torseurs, capabilité, fiabilité, ajustement et trajectoires.
---



Réflexes, contrôles de cohérence et pièges désamorcés pour le niveau BUT : ce sont les réflexes du métier. Chaque tip renvoie au chapitre complet.

```mermaid
flowchart TB
    Q["Quel verdict ?<br/>conforme, optimal, tenable"] --> M["Quel modèle ?<br/>torseur, budget, loi"]
    M --> C["Calculer<br/>avec les unités"] --> U["Décider<br/>avec l'incertitude"]
```

# Modélisation : EDO, plusieurs variables, intégrales (fil 1)

- **Réflexe différentielle** : $\mathrm{d}y = f'\,\mathrm{d}x$ est une approximation **du premier ordre** : excellente pour les tolérances de mesure, fausse pour les grands écarts. Grand écart ⇒ calcul exact ou terme suivant. → [Dérivées et différentielles (F111)](../fil-1-linearite/derivees-differentielles.md)
- **Réflexe plusieurs variables** : les dérivées partielles sont des **coefficients de sensibilité** : pour resserrer une incertitude, concentrer sur la cote dont $|\partial f/\partial x_i| \cdot u_i$ domine : ne jamais durcir toutes les cotes « par sécurité ». → [Fonctions de plusieurs variables (F311)](../fil-1-linearite/fonctions-plusieurs-variables.md)
- **Contrôle** : une EDO mécanique $m\ddot{x} + c\dot{x} + kx = 0$ se vérifie par ses **unités** : chaque terme est en newtons. Une incohérence d'unité = erreur de modèle.

# Torseurs et algèbre linéaire (fil 2)

- **Réflexe torseur** : un torseur se **transporte** avant de s'additionner : deux torseurs ne s'ajoutent qu'**au même point**. La formule de changement de point $\vec{M}(B) = \vec{M}(A) + \vec{BA} \wedge \vec{R}$ est le réflexe de chaque exercice de statique. → [Torseurs et statique : les vecteurs qui poussent et qui tournent](../fil-2-geometrie-vecteurs/torseurs-statique.md)
- **Réflexe PFS** : avant d'inverser $A\vec{x} = \vec{b}$, regarder $\det A$ : nul = hyperstatique ou mécanisme : l'algèbre linéaire diagnostique le montage **avant** le calcul. → [Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions](../fil-2-geometrie-vecteurs/algebre-lineaire.md)
- **Contrôle** : l'ordre des produits $BA \neq AB$ : en FAO, la composition des transformations se lit **de droite à gauche**.
- **Réflexe Bézier/courbes** : comparer $R_c = 1/\kappa$ au rayon de l'outil **avant** de programmer la passe : un creux plus serré que l'outil est infraisable. → [Courbes paramétrées (F411) : trajectoires, longueur, courbure](../fil-2-geometrie-vecteurs/courbes-parametrees.md)

# Loi normale et échantillonnage (fil 4, BAC+1)

- **Réflexe** : dessiner **la cloche et ses zones** : ±1σ ≈ 68 %, ±2σ ≈ 95 %, ±3σ ≈ 99,7 % : la plupart des questions de contrôle qualité se tranchent sur ce dessin. → [Loi normale et échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md)
- **Astuce GMP** : standardiser **d'abord** : $Z = (x - \mu)/\sigma$, puis lire la table. Jamais de lecture directe sur $X$.
- **Piège désamorcé** : l'intervalle de fluctuation d'**échantillon** rétrécit en $1/\sqrt{n}$ : un lot 4 fois plus grand n'est que **2 fois** plus précis.

# Incertitude, MSP, fiabilité (fil 4)

- **Réflexe GUM** : lister les sources **avant** de calculer (étalonnage, résolution, température, répétabilité), loi rectangulaire $u = a/\sqrt{3}$ pour une borne non chiffrée, puis racine des carrés. Un budget sans liste explicite est incomplet. → [L'incertitude de mesure : le GUM et le budget d'incertitude](../fil-7-dimensionnel/incertitude-gum-budget.md)
- **Réflexe décision (ISO 14253-1)** : un résultat **n'est jamais** seul : conformité prouvée si $L_{\min} + U \leq x \leq L_{\max} - U$, non-conformité prouvée si $x > L_{\max} + U$ ou $x < L_{\min} - U$, sinon **zone d'incertitude** : on ne peut pas trancher (moyenne de plusieurs mesures, meilleur moyen, ou règle fixée au contrat). → [Décider de la conformité et qualifier le moyen de mesure](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)
- **Réflexe capabilité** : $C_p$ mesure la dispersion, $C_{pk}$ le **centrage** : une machine très précise mais décentrée a un $C_p$ beau et un $C_{pk}$ désastreux : toujours lire les deux. → [MSP et capabilité : piloter la production par les statistiques](../fil-4-statistiques/msp-capabilite.md)
- **Réflexe fiabilité** : la courbe en baignoire : morts précoces (défauts jeunes), vie utile ($R(t) = e^{-\lambda t}$), usure. Choisir $\lambda$ constant uniquement en vie utile ; en usure, passer à une loi de Weibull ($\beta > 1$) et à la maintenance préventive. → [Fiabilité : R(t), MTBF et la courbe en baignoire](../fil-4-statistiques/fiabilite.md)

# Moindres carrés (fil 5)

- **Réflexe** : la méthode des moindres carrés minimise les écarts **au carré** : les points aberrants pèsent démesurément : avant d'ajuster une courbe d'étalonnage, regarder le nuage et **éliminer les valeurs fautives** (ou expliquer pourquoi on les garde). → [Moindres carrés (F115) : ajuster une droite à des mesures](../fil-5-algorithmique/moindres-carres.md)
- **Contrôle** : un coefficient de détermination $R^2$ proche de 1 ne prouve **pas** que la droite est le bon modèle : un nuage légèrement courbé donne souvent $R^2 > 0{,}95$. Toujours tracer les résidus : s'ils dessinent un arc, le modèle est faux.

# Graphes et dimensionnel (fils 6 et 7)

- **Réflexe PERT** : le chemin critique est la chaîne de **marges nulles** : toute action d'accélération du projet se concentre là : accélérer ailleurs ne change pas la date. → [Graphes orientés et ordonnancement : PERT et chemin critique](../fil-6-graphes-reseaux/graphes-ordonnancement-pert.md)
- **Réflexe ISO 1101** : lire un cadre en trois cases (symbole | valeur | références) et se demander : **où est le tube** dans lequel l'élément réel doit rester ? La zone géométrique n'est pas une tolérance de cote. → [Tolérancement géométrique : les zones de tolérance ISO 1101](../fil-7-dimensionnel/tolerancement-geometrique-iso-1101.md)
- **Réflexe contrôle MMT** : la référence se palpe **avec autant de soin** que l'élément contrôlé, et l'échantillonnage doit éviter le rythme de la forme (lobes invisibles à 3 points sur un trilobé). → [Contrôler une tolérance géométrique sur MMT : références, zone et verdict](../fil-7-dimensionnel/controle-geometrique-mmt.md)
- **Réflexe état de surface** : Ra seul ne suffit pas : deux profils de Ra identiques peuvent avoir des Rz très différents : un profil pointu et un profil doux ne roulent pas pareil. → [État de surface et rugosité : Ra, Rz et ce qu'ils changent](../fil-7-dimensionnel/etat-surface-rugosite.md)

# Contrôles express avant de rendre

| Ce que je viens de faire | Contrôle en 10 secondes |
|---|---|
| Loi normale | $Z$ standardisé avant la table ? |
| Budget d'incertitude | les sources listées ? $U = 2u_c$ énoncé ? |
| Verdict de conformité | résultat ± U comparé aux limites ? |
| Somme de torseurs | même point de réduction ? |
| Capabilité | $C_p$ et $C_{pk}$ lus ensemble ? |
| Moindres carrés | résidus tracés ? |
| Passe d'usinage | $R_c = 1/\kappa$ > rayon d'outil ? |

# Ressources et liens

- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
