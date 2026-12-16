---
id: Timmy-RDM-STB-ECAS-001
titre: Énergie de déformation, théorèmes de Castigliano et de Ménabréa
niveau: expert
classe: BAC+4
tags: [master, BC05, énergie de déformation, Clapeyron, Castigliano, Ménabréa, force fictive, hyperstatique, potence]
ordre: 4
resume: Une structure élastique chargée stocke une énergie de déformation U, somme de N²/(2ES), Mf²/(2EI) et Mt²/(2GI₀) le long des poutres. Le théorème de Clapeyron l'égale au travail ½ F δ ; celui de Castigliano donne chaque déplacement par une dérivée partielle, δ = ∂U/∂F, avec une force fictive là où rien n'agit ; celui de Ménabréa lève l'hyperstatisme par ∂U/∂X = 0. Application : la flèche de la potence complète, puis l'effort dans un tirant.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [poutres hyperstatiques](poutres-hyperstatiques.md), [déformée et flèche](../fil-2-flexion/deformee-fleche.md) (fil 2), [traction et compression](../fil-1-bases/traction-compression.md) et [torsion](../fil-1-bases/torsion.md) (fil 1) · outil maths : [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md) (dérivées partielles) · **Sert à** : éléments finis de poutre (fil 6), calcul des structures en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : énergie de déformation, théorèmes de Clapeyron, de Castigliano et de Ménabréa, structures hyperstatiques)

# Ce que la notion représente

## Une structure chargée est un ressort

Quand le palan de la potence soulève 500 kg, le bout du bras descend. La force du palan avance donc dans son propre sens : elle fournit un **travail**.

Ce travail ne disparaît pas. Tant que l'acier reste élastique, il est stocké dans la matière déformée, comme dans un ressort comprimé, sous forme d'**énergie de déformation** $U$. On décharge : la structure reprend sa forme et rend l'énergie.

::: facile
On charge la potence : le bras descend.
La force travaille.
Le travail est stocké dans l'acier, comme dans un ressort.
On l'appelle **énergie de déformation** $U$.
On enlève la charge : l'acier rend l'énergie.
:::

## L'énergie se calcule tronçon par tronçon

Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) donne, dans chaque section, l'effort normal $N$, le moment fléchissant $M_{fz}$ et le moment de torsion $M_t$. Chaque petit tronçon de longueur $dx$ stocke une énergie qui dépend du carré de ces efforts.

On additionne les tronçons de toutes les poutres, poteau et bras compris : on obtient $U$ pour toute la structure, en une seule intégrale par poutre.

::: facile
On coupe la structure en petits morceaux.
Chaque morceau stocke un peu d'énergie.
Plus il est tiré, plié ou tordu, plus il en stocke.
On additionne tous les morceaux : c'est $U$.
:::

## Dériver l'énergie donne le déplacement

Si l'on augmente un peu la force $F$, l'énergie $U$ augmente. Le **théorème de Castigliano** dit que le rythme de cette augmentation est exactement le déplacement du point d'application de $F$, dans le sens de $F$.

Comme $U$ dépend de plusieurs forces, on dérive par rapport à une seule en gardant les autres fixes : c'est une **dérivée partielle**, vue dans le cours de maths sur les [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md).

::: facile
$U$ dépend des forces.
On fait varier une seule force.
On regarde de combien $U$ varie.
Ce rapport, c'est le déplacement sous cette force.
Là où il n'y a pas de force, on en ajoute une fictive.
:::

## Un appui qui ne bouge pas : l'énergie est minimale

Une structure **hyperstatique** a plus d'appuis que la statique n'en demande : une réaction $X$ reste inconnue. On remplace l'appui par la force $X$. Le point ne bouge pas : son déplacement, $\partial U / \partial X$, est nul.

C'est le **théorème de Ménabréa** : la vraie réaction est celle qui rend l'énergie minimale.

::: facile
Une structure hyperstatique a un appui en trop.
On enlève l'appui et on met une force inconnue $X$.
L'appui reste fixe : son déplacement vaut 0.
On écrit $\partial U / \partial X = 0$ et on trouve $X$.
:::

```mermaid
flowchart TB
    A["Torseur de cohésion :<br/>N, Mfz, Mt"] --> B["Énergie U<br/>tronçon par tronçon"]
    B --> C["Clapeyron :<br/>U = ½ F δ"]
    B --> D["Castigliano :<br/>δ = ∂U/∂F"]
    D --> E["Force fictive :<br/>déplacement sans force"]
    D --> F["Ménabréa :<br/>∂U/∂X = 0"]
    F --> G["Réaction<br/>hyperstatique"]
```

> **À retenir** : une structure élastique stocke l'énergie $U$, calculée avec les carrés de $N$, $M_{fz}$ et $M_t$ ; **la dérivée partielle de $U$ par rapport à une force est le déplacement sous cette force**, et elle est nulle pour la réaction d'un appui fixe.

# Les formules

## L'énergie de déformation d'une poutre

Une poutre de longueur $L$, élastique et en petites déformations, stocke l'énergie :

$$U = \int_0^L \left( \frac{N^2}{2\,E\,S} + \frac{M_{fz}^2}{2\,E\,I_{Gz}} + \frac{M_t^2}{2\,G\,I_0} \right) dx$$

Pour une structure de plusieurs poutres, on additionne les intégrales de chaque poutre. $U$ est en N·mm, soit en mJ, avec $N$ en N, les moments en N·mm et les longueurs en mm.

**Ce que cela représente.**

- **Données.** Bras de la potence seul, IPE 180, $L = 2\,000$ mm, $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm², charge $F = 4\,905$ N en bout, d'où $M_{fz}(x) = -F\,(L - x)$.
- **Méthode.** Flexion seule :

  $$U = \int_0^L \frac{F^2 (L - x)^2}{2\,E\,I_{Gz}}\,dx = \frac{F^2 L^3}{6\,E\,I_{Gz}}$$

- **Résultat.** $U = 4\,905^2 \times 2\,000^3 / (6 \times 2{,}766 \times 10^{12}) \approx 11\,600$ N·mm, soit $U \approx 11{,}6$ J.
- **Interprétation.** Les efforts sont au carré : leur signe ne compte pas, et doubler la charge multiplie l'énergie par 4.

Les deux autres termes se lisent de la même façon. Le tirant de l'exercice 6, rond de 16 mm et de 2 236 mm, tendu par $N = 8\,495$ N, stocke $N^2 \ell / (2 E S) \approx 1{,}91$ J. L'arbre du tambour du treuil du fil 3 ($M_t = 490{,}5$ N·m, $d = 40$ mm, 300 mm entre paliers) stocke $M_t^2 \ell / (2 G I_0) \approx 1{,}78$ J.

::: demonstration

**Données.** Un tronçon de poutre de longueur $dx$, de section $S$, de moments quadratiques $I_{Gz}$ et $I_0$, en matériau élastique linéaire ($E$, $G$) ; efforts $N$, $M_{fz}$ et $M_t$ appliqués progressivement de 0 à leur valeur finale.

**On cherche.** L'énergie $dU$ stockée dans le tronçon, puis $U$.

**Raisonnement.** Démonstration directe : pour chaque effort, la déformation du tronçon est proportionnelle à l'effort ; le travail d'un effort qui croît de 0 à sa valeur finale, avec une déformation proportionnelle, vaut la moitié du produit effort × déformation.

:::: calcul Énergie d'un tronçon de poutre
- [3] Traction : la loi de Hooke donne l'allongement du tronçon, proportionnel à $N$ :

  $$d(\Delta L) = \frac{N\,dx}{E\,S}$$

- [4] Quand l'effort passe de 0 à $N$, il croît en même temps que l'allongement : la courbe effort-allongement est une droite issue de 0, et le travail est l'aire du triangle, la moitié du produit.
- [3] L'énergie de traction du tronçon est donc :

  $$dU_N = \frac{1}{2}\,N \times \frac{N\,dx}{E\,S} = \frac{N^2}{2\,E\,S}\,dx$$

- [3] Flexion : le cours sur la [déformée](../fil-2-flexion/deformee-fleche.md) donne la courbure $1/\rho = M_{fz}/(E\,I_{Gz})$, donc les deux sections tournent l'une par rapport à l'autre de :

  $$d\theta = \frac{dx}{\rho} = \frac{M_{fz}\,dx}{E\,I_{Gz}}$$

- [4] Le travail d'un couple vaut le couple fois l'angle ; même raisonnement du triangle, d'où le facteur $1/2$ :

  $$dU_M = \frac{1}{2}\,M_{fz}\,d\theta = \frac{M_{fz}^2}{2\,E\,I_{Gz}}\,dx$$

- [3] Torsion : le cours sur la [torsion](../fil-1-bases/torsion.md) donne $M_t = G\,\theta\,I_0$, donc l'angle de rotation relative des deux sections vaut :

  $$d\varphi = \theta\,dx = \frac{M_t\,dx}{G\,I_0}$$

- [4] Même facteur $1/2$ :

  $$dU_T = \frac{1}{2}\,M_t\,d\varphi = \frac{M_t^2}{2\,G\,I_0}\,dx$$

- [4] Chaque effort ne travaille que dans sa propre déformation : $N$ ne fait pas tourner les sections, $M_{fz}$ ne les tord pas. Les trois énergies s'ajoutent sans terme croisé.
- [3] On additionne les tronçons de $x = 0$ à $x = L$, ce qui s'écrit avec une intégrale.
- [1] Résultat :

  $$U = \int_0^L \left( \frac{N^2}{2\,E\,S} + \frac{M_{fz}^2}{2\,E\,I_{Gz}} + \frac{M_t^2}{2\,G\,I_0} \right) dx$$

::::

**Conclusion.** L'énergie de déformation d'une poutre est l'intégrale de $N^2/(2ES) + M_{fz}^2/(2EI_{Gz}) + M_t^2/(2GI_0)$ sur sa longueur, en N·mm (mJ).

:::

## Pourquoi on néglige le cisaillement

L'effort tranchant $T_y$ stocke aussi une énergie, avec l'aire de cisaillement $A_v$ de la section, plus petite que $S$ (pour un IPE, c'est surtout l'âme) :

$$U_T = \int_0^L \frac{T_y^2}{2\,G\,A_v}\,dx$$

Pour une console de longueur $L$ chargée en bout, le rapport du déplacement dû au cisaillement à celui dû à la flexion vaut :

$$\frac{\delta_T}{\delta_M} = \frac{3\,E\,I_{Gz}}{G\,A_v\,L^2}$$

**Ce que cela représente.**

- **Données.** Bras IPE 180 : $I_{Gz} = 1{,}317 \times 10^7$ mm⁴ ; $A_v = 1\,125$ mm², formule $A - 2\,b\,t_f + (t_w + 2r)\,t_f$ de la norme NF EN 1993-1-1 (§ 6.2.6) avec les cotes du catalogue STAD ; $G = 80\,800$ MPa ; $L = 2\,000$ mm.
- **Méthode.** On remplace dans le rapport :

  $$\frac{\delta_T}{\delta_M} = \frac{3 \times 210\,000 \times 1{,}317 \times 10^7}{80\,800 \times 1\,125 \times 2\,000^2} \approx 0{,}023$$

- **Résultat.** $\delta_T = F\,L/(G\,A_v) \approx 0{,}108$ mm, contre $\delta_M = 4{,}73$ mm : 2,3 % de la flexion du bras.
- **Interprétation.** Le rapport varie comme $(h/L)^2$ : pour une poutre élancée ($L$ supérieur à 10 fois la hauteur $h$), le cisaillement est négligeable. On le garde pour une poutre courte ou une âme mince.

Le rapport vient de $\delta_T = F L/(G A_v)$ et de $\delta_M = F L^3/(3 E I_{Gz})$, obtenus tous deux par le théorème de Castigliano ci-dessous.

## Le théorème de Clapeyron

Une structure élastique porte des forces $F_i$, appliquées progressivement ; $\delta_i$ est le déplacement du point d'application de $F_i$, mesuré dans le sens de $F_i$. Le travail des forces extérieures est égal à l'énergie de déformation :

$$W = \frac{1}{2} \sum_i F_i\,\delta_i = U$$

**Ce que cela représente.**

- **Données.** Potence complète de l'exemple travaillé : $F = 4\,905$ N, déplacement vertical du bout du bras $\delta = 23{,}56$ mm.
- **Méthode.** Le travail est l'aire du triangle sous la droite force-déplacement :

  $$W = \frac{1}{2}\,F\,\delta = \frac{1}{2} \times 4\,905 \times 23{,}56$$

- **Résultat.** $W \approx 57\,780$ N·mm, soit $W \approx 57{,}8$ J, la valeur de $U$ calculée avec les efforts intérieurs.
- **Interprétation.** Le facteur $1/2$ vient de la montée progressive de la force. Une force constante dès le départ ferait $F\,\delta$, le double.

![Théorème de Clapeyron sur la potence complète, graphe exact : la force F appliquée progressivement de 0 à 4 905 N et le déplacement vertical δ du bout du bras, proportionnel, de 0 à 23,56 mm ; l'aire du triangle bleu, ½ F δ ≈ 57,8 J, est le travail reçu, égal à l'énergie de déformation U ; le rectangle en tirets, F δ ≈ 115,5 J, serait le travail d'une force constante dès le départ : le double](img/cas-clapeyron.svg)

**Sur le graphe.**

- **Droite bleue.** La force croît avec le déplacement, avec la pente $F/\delta \approx 208$ N/mm : c'est la raideur de la potence au bout du bras.
- **Triangle bleu.** Son aire, $F \delta / 2 \approx 57{,}8$ J, est l'énergie stockée.
- **Rectangle en tirets.** $F\,\delta \approx 115{,}5$ J : le travail qu'on calculerait à tort avec une force constante.
- **Interprétation.** Le théorème de Clapeyron est l'aire d'un triangle.

## Le théorème de Castigliano

Si l'on écrit l'énergie de déformation $U$ en fonction des forces extérieures indépendantes $F_1, \dots, F_n$, le déplacement du point d'application de $F_k$, dans le sens de $F_k$, est la dérivée partielle :

$$\delta_k = \frac{\partial U}{\partial F_k}$$

En dérivant sous le signe intégrale, on obtient la forme utilisée dans les calculs :

$$\delta_k = \int \frac{N}{E\,S}\,\frac{\partial N}{\partial F_k}\,dx + \int \frac{M_{fz}}{E\,I_{Gz}}\,\frac{\partial M_{fz}}{\partial F_k}\,dx + \int \frac{M_t}{G\,I_0}\,\frac{\partial M_t}{\partial F_k}\,dx$$

**Ce que cela représente.**

- **Données.** Bras seul, IPE 180, $M_{fz}(x) = -F\,(L - x)$, donc $\partial M_{fz}/\partial F = -(L - x)$.
- **Méthode.** On remplace dans le terme de flexion :

  $$\delta = \int_0^L \frac{F\,(L - x)^2}{E\,I_{Gz}}\,dx = \frac{F\,L^3}{3\,E\,I_{Gz}}$$

- **Résultat.** $\delta = 4\,905 \times 2\,000^3/(3 \times 2{,}766 \times 10^{12}) \approx 4{,}73$ mm, la flèche du bras seul trouvée au fil 2 par double intégration.
- **Interprétation.** Pas d'équation différentielle ni de constantes d'intégration : une intégrale de produits suffit, même pour une structure de plusieurs poutres.

::: demonstration

**Données.** Structure élastique linéaire, en petits déplacements, fixée sans mouvement d'ensemble ; forces $F_1, \dots, F_n$ ; $\delta_i$ le déplacement du point d'application de $F_i$ dans le sens de $F_i$.

**On cherche.** $\partial U / \partial F_k$.

**Raisonnement.** Démonstration directe : par linéarité, les déplacements sont des combinaisons linéaires des forces ; l'énergie est alors une forme quadratique des forces, dont les coefficients sont symétriques (théorème de Maxwell-Betti) ; on la dérive.

:::: calcul Démonstration du théorème de Castigliano
- [3] Linéarité et superposition : chaque déplacement est une combinaison linéaire des forces, avec des **coefficients d'influence** $a_{ij}$ (déplacement en $i$ sous une force unité en $j$), qui ne dépendent que de la structure :

  $$\delta_i = \sum_j a_{ij}\,F_j$$

- [3] Clapeyron : on applique toutes les forces ensemble, $\lambda F_j$ avec $\lambda$ de 0 à 1 ; les déplacements valent $\lambda\,\delta_i$, et le travail est $\sum_i F_i \delta_i \int_0^1 \lambda\,d\lambda$.
- [4] Le matériau est élastique : il ne dissipe rien, et l'énergie ne dépend que de l'état final.
- [3] Une primitive de $\lambda \mapsto \lambda$ est $\lambda \mapsto \lambda^2/2$, donc l'intégrale vaut $1/2$ et :

  $$U = \frac{1}{2} \sum_i F_i\,\delta_i = \frac{1}{2} \sum_i \sum_j a_{ij}\,F_i\,F_j$$

- [3] Maxwell-Betti : on applique $F_i$ seule, puis $F_j$ ; pendant la seconde étape, $F_i$ déjà en place travaille en entier sous le déplacement $a_{ij} F_j$ :

  $$U = \frac{1}{2}\,a_{ii} F_i^2 + \frac{1}{2}\,a_{jj} F_j^2 + a_{ij}\,F_i\,F_j$$

- [4] Dans l'ordre inverse, le terme croisé devient $a_{ji}\,F_j\,F_i$ ; l'état final est le même, donc l'énergie aussi.
- [2] Les deux expressions sont égales pour toutes les forces, d'où la symétrie :

  $$a_{ij} = a_{ji}$$

- [3] On dérive $U$ par rapport à $F_k$, les autres forces restant fixes. Le produit $F_i F_j$ dépend de $F_k$ quand $i = k$ ou quand $j = k$ :

  $$\frac{\partial U}{\partial F_k} = \frac{1}{2} \sum_j a_{kj}\,F_j + \frac{1}{2} \sum_i a_{ik}\,F_i$$

- [4] On remplace $a_{ik}$ par $a_{ki}$ (symétrie), puis on renomme l'indice muet $i$ en $j$ : les deux sommes sont égales.
- [2] Il reste :

  $$\frac{\partial U}{\partial F_k} = \sum_j a_{kj}\,F_j = \delta_k$$

- [4] Forme intégrale : $U$ est une intégrale sur des bornes fixes d'un polynôme de degré 2 en $F_k$ ; on peut dériver sous le signe intégrale, et la dérivée de $M_{fz}^2/2$ par rapport à $F_k$ est $M_{fz}\,\partial M_{fz}/\partial F_k$ (dérivée d'une composée).
- [1] Résultat :

  $$\delta_k = \frac{\partial U}{\partial F_k}$$

::::

**Conclusion.** Le déplacement du point d'application de $F_k$, dans le sens de $F_k$, est $\delta_k = \partial U / \partial F_k$, en mm si $U$ est en N·mm et $F_k$ en N ; pour un couple $C_k$, $\partial U / \partial C_k$ est la rotation, en rad.

:::

## Force fictive et couple fictif

On cherche le déplacement d'un point où n'agit aucune force, ou dans une direction où aucune force n'agit. On y ajoute une **force fictive** $Q$ dans la direction voulue, on écrit $U(F, Q)$, on dérive, puis on remplace $Q$ par 0. Pour une rotation, on ajoute un **couple fictif** $\Gamma$ :

$$u = \left. \frac{\partial U}{\partial Q} \right|_{Q = 0}$$

La rotation s'obtient de la même façon avec le couple fictif :

$$\theta = \left. \frac{\partial U}{\partial \Gamma} \right|_{\Gamma = 0}$$

Le déplacement $u$ est compté positif dans le sens choisi pour $Q$, la rotation $\theta$ dans le sens choisi pour $\Gamma$.

![Force fictive et couple fictif sur la potence (schéma). 1. Pour le déplacement horizontal du bout C, où n'agit que F vertical, on ajoute en C une force fictive Q horizontale vers la droite (violet, tirets) ; u_C = ∂U/∂Q calculé puis évalué en Q = 0, compté positif vers la droite. 2. Pour la rotation de C, on ajoute un couple fictif Γ, sens horaire ; θ_C = ∂U/∂Γ en Γ = 0, compté positif dans le sens horaire](img/cas-force-fictive.svg)

**Ce que cela représente.**

- **Données.** Potence complète, charge $F$ verticale en C ; on veut le déplacement horizontal de C. Force fictive $Q$ en C, vers la droite.
- **Méthode.** Dans le poteau, $M_{fz} = -F L - Q\,(H - x)$, donc, en $Q = 0$ :

  $$u_C = \int_0^H \frac{F\,L\,(H - x)}{E\,I_{\text{pot}}}\,dx = \frac{F\,L\,H^2}{2\,E\,I_{\text{pot}}}$$

- **Résultat.** $u_C = 9{,}81 \times 10^6 \times 3\,000^2 / (2 \times 3{,}129 \times 10^{12}) \approx 14{,}1$ mm, vers la droite (exercice 2).
- **Interprétation.** Le bout du bras ne fait pas que descendre : il s'écarte du poteau, parce que la tête du poteau fléchit.

## Le théorème de Ménabréa

Une structure hyperstatique de degré 1 a une réaction de trop. On supprime l'appui correspondant et on le remplace par l'inconnue $X$ : la structure devient isostatique, chargée par $F$ et $X$. Le point d'appui ne bouge pas :

$$\frac{\partial U}{\partial X} = 0$$

Pour un degré $h$, on écrit une équation par inconnue $X_1, \dots, X_h$ : un système linéaire de $h$ équations.

**Ce que cela représente.**

- **Données.** Poutre encastrée en A et posée sur un appui simple en B, charge uniforme $q$ (exercice 3) ; inconnue $X$, réaction en B.
- **Méthode.** $M_{fz}(x) = X (L - x) - q (L - x)^2/2$ ; on dérive $U$ par rapport à $X$ et on égale à 0 :

  $$\int_0^L \frac{M_{fz}}{E\,I_{Gz}}\,(L - x)\,dx = 0$$

- **Résultat.** $X = 3\,q\,L/8$ : pour $q = 3$ kN/m et $L = 4$ m, $X = 4{,}5$ kN.
- **Interprétation.** La relation $\partial U / \partial X = 0$ est l'**équation de compatibilité** du cours sur les [poutres hyperstatiques](poutres-hyperstatiques.md), écrite avec l'énergie.

::: demonstration

**Données.** Structure élastique linéaire hyperstatique de degré 1 ; l'appui supprimé est remplacé par la force inconnue $X$ ; l'énergie de la structure isostatique ainsi obtenue est $U(F, X)$.

**On cherche.** L'équation qui donne $X$.

**Raisonnement.** Démonstration directe : on applique le théorème de Castigliano à la force $X$ de la structure isostatique, puis on écrit que l'appui réel est fixe.

:::: calcul Démonstration du théorème de Ménabréa
- [3] Sur la structure isostatique, $X$ est une force extérieure comme les autres ; Castigliano donne le déplacement de son point d'application, dans son sens :

  $$\delta_X = \frac{\partial U}{\partial X}$$

- [4] La structure réelle et la structure isostatique chargée par la vraie valeur de $X$ ont les mêmes efforts intérieurs, donc les mêmes déplacements.
- [3] Dans la structure réelle, l'appui fixe empêche ce déplacement :

  $$\delta_X = 0$$

- [4] $M_{fz}$ et $N$ sont des fonctions affines de $X$ ; la dérivée seconde de $U$ par rapport à $X$ est une intégrale de carrés, positive :

  $$\frac{\partial^2 U}{\partial X^2} = \int \frac{1}{E\,I_{Gz}} \left( \frac{\partial M_{fz}}{\partial X} \right)^2 dx + \int \frac{1}{E\,S} \left( \frac{\partial N}{\partial X} \right)^2 dx > 0$$

- [4] La fonction $X \mapsto U$ est donc un polynôme de degré 2 tourné vers le haut : la valeur qui annule sa dérivée est son minimum.
- [1] Résultat :

  $$\frac{\partial U}{\partial X} = 0$$

::::

**Conclusion.** L'inconnue hyperstatique $X$ (en N) annule $\partial U / \partial X$ ; elle rend l'énergie de déformation minimale parmi toutes les valeurs qui respectent l'équilibre.

:::

Si l'appui n'est pas fixe (un appui qui tasse de $d$, un tirant qui s'allonge), on écrit $\partial U / \partial X = -d$, ou l'on met l'énergie de l'élément souple dans $U$, comme le tirant de l'exercice 6.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $U$ | énergie de déformation (N·mm = mJ, ou J) | 57,8 J dans la potence complète sous 500 kg |
| $W$ | travail des forces extérieures (J) | $\frac{1}{2} F \delta$, égal à $U$ (Clapeyron) |
| $\delta_k$ | déplacement sous $F_k$, dans le sens de $F_k$ (mm) | 23,56 mm au bout du bras |
| $a_{ij}$ | coefficient d'influence (mm/N), $a_{ij} = a_{ji}$ | 4,80 mm/kN au bout du bras de la potence |
| $Q$, $\Gamma$ | force fictive (N), couple fictif (N·mm), remis à 0 après dérivation | $Q$ horizontale en C : $u_C = 14{,}1$ mm |
| $X$ | inconnue hyperstatique (N) | effort dans le tirant : 8,49 kN |
| $A_v$ | aire de cisaillement (mm²) | 1 125 mm² pour l'IPE 180 |
| $E\,S$, $E\,I_{Gz}$, $G\,I_0$ | rigidités de traction, de flexion, de torsion | IPE 180 : $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm² |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P1["Traction, torsion<br/>(fil 1)"] --> N["Énergie,<br/>Castigliano, Ménabréa"]
    P2["Déformée et flèche<br/>(fil 2)"] --> N
    P3["Poutres<br/>hyperstatiques"] --> N
    P4["Dérivées partielles<br/>(maths)"] --> N
    N --> E1["Éléments finis<br/>de poutre (fil 6)"]
    N --> E2["Structures du<br/>bureau d'études"]
```

Ce cours réunit les trois sollicitations du fil 1, [traction et compression](../fil-1-bases/traction-compression.md), flexion et [torsion](../fil-1-bases/torsion.md), dans une seule grandeur, l'énergie. Il retrouve la flèche du bras calculée au cours sur la [déformée](../fil-2-flexion/deformee-fleche.md) et traite la potence entière, ce que la double intégration fait mal.

Le déplacement d'un nœud de [treillis](treillis-plans.md) se calcule de même, avec le seul terme $N^2 \ell/(2ES)$ par barre. Le théorème de Ménabréa reprend les [poutres hyperstatiques](poutres-hyperstatiques.md) avec une autre méthode.

L'outil mathématique est la dérivée partielle, vue avec les [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md). Les éléments finis de poutre (fil 6) généralisent la même idée : la matrice de rigidité vient de l'énergie.

# Exemple travaillé

**La potence complète : poteau AB de $H = 3$ m en tube 150 × 150 × 8, encastré au sol en A ; bras BC de $L = 2$ m en IPE 180, encastré en haut du poteau ; $F = 4\,905$ N vers le bas en C.**

On cherche le déplacement vertical de C, à comparer aux 4,73 mm du bras seul.

![Exemple travaillé, potence complète à l'échelle (même échelle sur x et y) : poteau AB en tube 150 × 150 × 8 de 3 m encastré au sol en A, bras BC en IPE 180 de 2 m, charge F = 4 905 N vers le bas en C ; abscisse x du poteau de A vers B, abscisse x du bras de B vers C. En vert, valeur absolue du moment fléchissant (diagrammes à leur propre échelle) : nulle en C, F (L − x) linéaire dans le bras jusqu'à F L = 9,81 kN·m en B, constante 9,81 kN·m dans tout le poteau ; N = −F dans le poteau, N = 0 dans le bras](img/cas-montage-ex.svg)

**Étape 1, les données.** Acier S235, $E = 210\,000$ MPa. Bras IPE 180 (catalogue STAD) : $I_{\text{bras}} = 1\,317$ cm⁴. Poteau, tube EN 10210 150 × 150 × 8 retenu au fil 3 (catalogue Tata Steel) : $S_{\text{pot}} = 44{,}8$ cm², $I_{\text{pot}} = 1\,490$ cm⁴. Les rigidités valent :

$$E\,I_{\text{bras}} = 2{,}766 \times 10^{12} \text{ N·mm²} \qquad E\,I_{\text{pot}} = 3{,}129 \times 10^{12} \text{ N·mm²} \qquad E\,S_{\text{pot}} = 9{,}408 \times 10^{8} \text{ N}$$

**Étape 2, les efforts intérieurs, en fonction de $F$.** On garde $F$ comme une lettre : on va dériver par rapport à elle.

- **Bras**, $x$ de B vers C : la partie à droite de la coupe porte $F$ au bras de levier $L - x$, d'où $N = 0$ et $M_{fz}(x) = -F\,(L - x)$.
- **Poteau**, $x$ de A vers B, $\vec{y}$ vers la gauche pour garder $\vec{z}$ vers le lecteur : la partie au-dessus de la coupe porte $F$ au bras de levier $L$, d'où $N = -F$ et $M_{fz} = -F\,L$, constant.
- **Effort tranchant.** $T_y = -F$ dans le bras, $T_y = 0$ dans le poteau ; on néglige son énergie (2,3 % de la flexion du bras, voir « Les formules »).

**Étape 3, l'énergie $U(F)$.** On additionne les intégrales du bras et du poteau, puis on calcule chacune.

:::: calcul Énergie de la potence complète en fonction de F
- [3] Somme des énergies : flexion du bras, flexion du poteau, compression du poteau :

  $$U = \int_0^L \frac{F^2 (L - x)^2}{2\,E\,I_{\text{bras}}}\,dx + \int_0^H \frac{F^2 L^2}{2\,E\,I_{\text{pot}}}\,dx + \int_0^H \frac{F^2}{2\,E\,S_{\text{pot}}}\,dx$$

- [4] Bras : $F^2/(2\,E\,I_{\text{bras}})$ ne dépend pas de $x$ et sort de l'intégrale (linéarité) ; une primitive de $x \mapsto (L - x)^2$ est $x \mapsto -(L - x)^3/3$, qui vaut $0$ en $L$ et $-L^3/3$ en 0 :

  $$\int_0^L (L - x)^2\,dx = 0 - \left(-\frac{L^3}{3}\right) = \frac{L^3}{3}$$

- [4] Poteau : les deux intégrandes sont constants ; l'intégrale d'une constante sur $[0\,;\,H]$ vaut la constante fois $H$.
- [3] On multiplie $L^3/3$ par $F^2/(2\,E\,I_{\text{bras}})$, ce qui donne le dénominateur $6\,E\,I_{\text{bras}}$.
- [1] Résultat :

  $$U(F) = \frac{F^2 L^3}{6\,E\,I_{\text{bras}}} + \frac{F^2 L^2 H}{2\,E\,I_{\text{pot}}} + \frac{F^2 H}{2\,E\,S_{\text{pot}}}$$

::::

**Étape 4, Castigliano.** $F$ est la seule force ; on dérive $U$ par rapport à $F$.

:::: calcul Déplacement vertical de C par Castigliano
- [3] Chaque terme de $U(F)$ s'écrit $K\,F^2$, où $K$ ne dépend que des longueurs et des rigidités, pas de $F$.
- [4] La dérivée de $F \mapsto K\,F^2$ est $F \mapsto 2\,K\,F$ ; le facteur 2 simplifie les dénominateurs : $2/6 = 1/3$ et $2/2 = 1$.
- [2] Théorème de Castigliano :

  $$\delta_C = \frac{\partial U}{\partial F} = \frac{F\,L^3}{3\,E\,I_{\text{bras}}} + \frac{F\,L^2 H}{E\,I_{\text{pot}}} + \frac{F\,H}{E\,S_{\text{pot}}}$$

- [4] Application numérique terme par terme, en N et mm :

  $$\delta_C = \frac{4\,905 \times 2\,000^3}{3 \times 2{,}766 \times 10^{12}} + \frac{4\,905 \times 2\,000^2 \times 3\,000}{3{,}129 \times 10^{12}} + \frac{4\,905 \times 3\,000}{9{,}408 \times 10^{8}}$$

- [3] Les trois termes valent 4,73 mm, 18,81 mm et 0,016 mm ; on les additionne.
- [1] Résultat :

  $$\delta_C \approx 23{,}56 \text{ mm}$$

::::

**Étape 5, vérifier avec Clapeyron.** Les trois énergies valent 11,60 J, 46,13 J et 0,038 J, soit $U \approx 57{,}77$ J. Le travail de la force donne la même valeur :

$$W = \frac{1}{2}\,F\,\delta_C = \frac{1}{2} \times 4\,905 \times 23{,}56 \approx 57\,780 \text{ N·mm} \approx 57{,}8 \text{ J} \;✓$$

![Exemple travaillé, graphes exacts. 1. Déformée de la potence (bleu) et position initiale (tirets gris), même échelle sur x et y, déplacements multipliés par 20 : le poteau se courbe (u = F L x²/(2 E I)), sa tête B se déplace de 14,1 mm vers la droite et tourne de 9,41 mrad en sens horaire ; le bout C descend de 23,56 mm. 2. Les trois parts du déplacement vertical de C : flexion du bras 4,73 mm, flexion du poteau 18,81 mm, compression du poteau 0,016 mm (invisible) ; le cisaillement du bras, négligé, vaudrait 0,108 mm](img/cas-deformee-ex.svg)

**Sur le graphe.**

- **Panneau 1, poteau.** Il se courbe en arc sous le moment constant $F\,L$ ; sa tête tourne de $F L H/(E I_{\text{pot}}) \approx 9{,}41$ mrad en sens horaire et part de 14,1 mm vers la droite.
- **Panneau 1, bras.** Il suit la rotation de la tête du poteau, comme un levier de 2 m, et fléchit en plus sous $F$ : C descend de 23,56 mm.
- **Panneau 2.** La barre bleue, flexion du poteau, fait 80 % du total ; la compression du poteau est invisible.
- **Interprétation.** Le levier explique tout : $L\,\theta_B = 2\,000 \times 9{,}41 \times 10^{-3} \approx 18{,}8$ mm.

**Étape 6, interpréter.** Le bras seul, encastré sur un poteau infiniment raide, donnait 4,73 mm. La potence réelle descend de **23,56 mm, cinq fois plus**, soit $L/85$.

Avec la limite $L/250 = 8$ mm choisie au fil 2 par le bureau d'études, la potence ne convient pas. C'est le poteau qu'il faut raidir : sous l'accroche d'un tirant, il porte toujours le moment $F\,L$ ; le tirant de l'exercice 6 ne soulage que le bras.

# Pièges classiques

> **Piège classique** : remplacer la force par sa valeur avant de dériver. Si l'on écrit $U = 57{,}77$ J, il ne reste rien à dériver. On garde $F$, $Q$ ou $X$ comme des lettres jusqu'à la dérivée, puis on fait l'application numérique ; une force fictive n'est mise à 0 qu'**après** la dérivation.

> **Piège n°2** : oublier une partie de la structure. Le bras seul donne 4,73 mm ; la potence entière, 23,56 mm, parce que le poteau, qui porte le moment constant $F L = 9{,}81$ kN·m sur 3 m, stocke 80 % de l'énergie. On écrit les efforts intérieurs dans **toutes** les poutres, y compris celles qui ne portent pas la charge.

> **Piège n°3** : additionner les énergies de deux cas de charge. $U$ est quadratique : doubler $F$ multiplie $U$ par 4, et $U(F_1 + F_2) \neq U(F_1) + U(F_2)$. La superposition vaut pour les efforts et les déplacements, jamais pour l'énergie : on additionne les moments, puis on élève au carré.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La lame de rappel d'un poussoir

**Difficulté : 1/5**

**Énoncé.** Un poussoir est rappelé par une lame d'acier plate, encastrée à un bout : longueur $L = 500$ mm, section rectangulaire $b \times h = 40 \times 10$ mm, $E = 210\,000$ MPa. Le poussoir appuie sur le bout libre avec $F = 100$ N, perpendiculairement à la lame. On ne garde que l'énergie de flexion.

1. Écrire $M_{fz}(x)$, avec $x$ mesuré depuis l'encastrement, puis l'énergie de déformation $U$ de la lame.
2. Par le théorème de Castigliano, calculer la flèche $\delta$ du bout.
3. Vérifier le résultat par le théorème de Clapeyron.

**Solution**

1. **Énergie.** $M_{fz}(x) = -F\,(L - x)$ et $I_{Gz} = b\,h^3/12 \approx 3\,333$ mm⁴ ; $U = F^2 L^3/(6\,E\,I_{Gz}) \approx 297{,}6$ N·mm.
2. **Castigliano.** $\delta = \partial U/\partial F = F\,L^3/(3\,E\,I_{Gz}) \approx 5{,}95$ mm.
3. **Clapeyron.** $F\,\delta/2 = 0{,}5 \times 100 \times 5{,}952 \approx 297{,}6$ N·mm $= U$ ✓.

::: demonstration

**Données.** $L = 500$ mm ; $b = 40$ mm ; $h = 10$ mm ; $E = 210\,000$ MPa ; $F = 100$ N au bout libre ; flexion seule.

**On cherche.** $U$, puis la flèche $\delta$ du bout et le contrôle par Clapeyron.

**Raisonnement.** Démonstration directe : on écrit le moment fléchissant, on intègre l'énergie, on dérive par rapport à $F$ (Castigliano), puis on compare au travail de $F$ (Clapeyron).

:::: calcul Lame encastrée par Castigliano
- [3] Moment quadratique de la section rectangulaire, la lame fléchissant sur sa faible épaisseur :

  $$I_{Gz} = \frac{b\,h^3}{12} = \frac{40 \times 10^3}{12} \approx 3\,333 \text{ mm}^4$$

- [4] Par la droite de la coupe, seule $F$ agit : $M_{fz}(x) = -F\,(L - x)$, et $\int_0^L (L - x)^2\,dx = L^3/3$.
- [3] Énergie de flexion :

  $$U = \int_0^L \frac{F^2 (L - x)^2}{2\,E\,I_{Gz}}\,dx = \frac{F^2 L^3}{6\,E\,I_{Gz}} = \frac{100^2 \times 500^3}{6 \times 210\,000 \times 3\,333} \approx 297{,}6 \text{ N·mm}$$

- [4] Castigliano : on dérive par rapport à $F$, $\delta = 2\,F\,L^3/(6\,E\,I_{Gz}) = F\,L^3/(3\,E\,I_{Gz})$.
- [4] Application numérique : $\delta = 100 \times 500^3/(3 \times 210\,000 \times 3\,333) \approx 5{,}95$ mm.
- [4] Clapeyron : $F\,\delta/2 = 0{,}5 \times 100 \times 5{,}952 \approx 297{,}6$ N·mm, égal à $U$.
- [1] Résultat :

  $$U \approx 297{,}6 \text{ N·mm} \qquad \delta = \frac{F\,L^3}{3\,E\,I_{Gz}} \approx 5{,}95 \text{ mm}$$

::::

**Conclusion.** La lame stocke 297,6 N·mm (0,30 J) et son bout recule de 5,95 mm. Le travail de la force, $F\,\delta/2$, retrouve exactement l'énergie : le calcul est cohérent.

:::

```python run
YOUNG = 210000      # MPa
LENGTH = 500        # mm
WIDTH = 40          # mm
THICKNESS = 10      # mm
FORCE = 100         # N


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


inertia = WIDTH * THICKNESS ** 3 / 12
energy = FORCE ** 2 * LENGTH ** 3 / (6 * YOUNG * inertia)
deflection = FORCE * LENGTH ** 3 / (3 * YOUNG * inertia)
print(f"I = {fr(inertia)} mm4, U = {fr(energy)} N·mm")
print(f"flèche (Castigliano) = {fr(deflection, 2)} mm")
print(f"Clapeyron : F delta / 2 = {fr(FORCE * deflection / 2)} N·mm")
```

![Exercice 1 : graphe exact de l'énergie de déformation U = F² L³ / (6 E I) de la lame en fonction de la force F de 0 à 150 N (L = 500 mm, I ≈ 3 333 mm⁴) : parabole ; en F = 100 N, U ≈ 297,6 N·mm ; la tangente en ce point a pour pente δ = ∂U/∂F ≈ 5,95 mm](img/cas-lame.svg)

**Sur le graphe.**

- **Parabole bleue.** $U$ croît comme $F^2$ : doubler l'effort quadruple l'énergie stockée.
- **Point orange.** $F = 100$ N, $U \approx 297{,}6$ N·mm.
- **Tangente rouge.** Sa pente est $\partial U/\partial F \approx 5{,}95$ N·mm par N, soit 5,95 mm : c'est la flèche.
- **Interprétation.** Castigliano se lit sur le graphe : le déplacement est la pente de la courbe d'énergie.

## Exercice 2 — Déplacement horizontal et rotation du bout du bras

**Difficulté : 2/5**

On reprend la potence complète de l'exemple travaillé : poteau de $H = 3$ m ($E\,I_{\text{pot}} = 3{,}129 \times 10^{12}$ N·mm²), bras de $L = 2$ m ($E\,I_{\text{bras}} = 2{,}766 \times 10^{12}$ N·mm²), $F = 4\,905$ N vers le bas en C.

1. Avec une force fictive horizontale $Q$ en C, vers la droite, calculer le déplacement horizontal $u_C$.
2. Avec un couple fictif $\Gamma$ en C, en sens horaire, calculer la rotation $\theta_C$ de la section C.
3. Vérifier que $u_C$ est la pente, en $Q = 0$, de la fonction $Q \mapsto U(Q)$.

**Solution**

1. **Déplacement horizontal.** $u_C = F\,L\,H^2/(2\,E\,I_{\text{pot}}) \approx 14{,}1$ mm, vers la droite : seul le poteau y contribue.
2. **Rotation.** $\theta_C = F L^2/(2 E I_{\text{bras}}) + F L H/(E I_{\text{pot}}) \approx 3{,}55 + 9{,}41 = 12{,}95$ mrad, en sens horaire, soit 0,742°.
3. **Pente.** $U(Q) \approx 57{,}77 + 14{,}11\,Q + 1{,}44\,Q^2$ (J, kN) : la pente en 0 vaut 14,11 J/kN, soit 14,1 mm.

::: demonstration

**Données.** $F = 4\,905$ N ; $L = 2\,000$ mm ; $H = 3\,000$ mm ; $E\,I_{\text{bras}} = 2{,}766 \times 10^{12}$ N·mm² ; $E\,I_{\text{pot}} = 3{,}129 \times 10^{12}$ N·mm² ; $E\,S_{\text{bras}} = 210\,000 \times 2\,395$ N.

**On cherche.** Le déplacement horizontal $u_C$ et la rotation $\theta_C$ de la section C.

**Raisonnement.** Démonstration directe : on ajoute la force fictive (puis le couple fictif), on écrit les fonctions $N(x)$ et $M_{fz}(x)$ dans chaque poutre, on applique Castigliano et l'on remet la force fictive à 0.

:::: calcul Force fictive et couple fictif sur la potence
- [3] Avec $Q$ vers la droite en C : dans le bras, $Q$ tire C loin de B, donc $N = Q$, et $Q$ n'a pas de bras de levier, donc $M_{fz}(x) = -F\,(L - x)$.
- [3] Dans le poteau, $Q$ agit au bras de levier $H - x$ par rapport à la coupe, dans le même sens de rotation que $F$ :

  $$M_{fz}(x) = -F\,L - Q\,(H - x)$$

- [4] On dérive par rapport à $Q$, $F$ restant fixe : $\partial N / \partial Q = 1$ dans le bras ; $\partial M_{fz} / \partial Q = 0$ dans le bras et $-(H - x)$ dans le poteau.
- [3] Castigliano, puis $Q = 0$ : dans le bras, $N = Q$ devient 0 et son terme disparaît ; il reste le poteau :

  $$u_C = \int_0^H \frac{(-F L) \times (-(H - x))}{E\,I_{\text{pot}}}\,dx = \frac{F\,L}{E\,I_{\text{pot}}} \int_0^H (H - x)\,dx$$

- [4] Une primitive de $x \mapsto H - x$ est $x \mapsto H x - x^2/2$ ; entre 0 et $H$, elle vaut $H^2/2$.
- [2] Application numérique :

  $$u_C = \frac{F\,L\,H^2}{2\,E\,I_{\text{pot}}} = \frac{9{,}81 \times 10^6 \times 3\,000^2}{2 \times 3{,}129 \times 10^{12}} \approx 14{,}1 \text{ mm}$$

- [3] Avec $\Gamma$ en sens horaire en C, il s'ajoute au moment de $F$, horaire lui aussi : $M_{fz} = -F\,(L - x) - \Gamma$ dans le bras et $M_{fz} = -F\,L - \Gamma$ dans le poteau ; dans les deux, $\partial M_{fz} / \partial \Gamma = -1$.
- [3] Castigliano, puis $\Gamma = 0$ :

  $$\theta_C = \int_0^L \frac{F\,(L - x)}{E\,I_{\text{bras}}}\,dx + \int_0^H \frac{F\,L}{E\,I_{\text{pot}}}\,dx$$

- [4] Une primitive de $x \mapsto L - x$ est $x \mapsto L x - x^2/2$, qui vaut $L^2/2$ en $L$ ; le second intégrande est constant.
- [2] Application numérique :

  $$\theta_C = \frac{F\,L^2}{2\,E\,I_{\text{bras}}} + \frac{F\,L\,H}{E\,I_{\text{pot}}} \approx 3{,}55 \times 10^{-3} + 9{,}41 \times 10^{-3}$$

- [4] Pente de $U(Q)$ : $U$ contient $(F L + Q (H - x))^2$ dans le poteau et $Q^2$ dans le bras ; c'est un polynôme de degré 2 en $Q$ dont le terme de degré 1 est $u_C\,Q$ : sa dérivée en 0 est $u_C$.
- [1] Résultat :

  $$u_C \approx 14{,}1 \text{ mm} \qquad \theta_C \approx 12{,}95 \times 10^{-3} \text{ rad}$$

::::

**Conclusion.** Le bout du bras se déplace de 14,1 mm vers la droite, et sa section tourne de 12,95 mrad (0,742°) en sens horaire, dont 9,41 mrad viennent du poteau.

:::

```python run
import math

E = 210000.0        # MPa
F = 4905.0          # N
ARM_L = 2000.0      # mm
COL_H = 3000.0      # mm
I_ARM = 1317e4      # mm4, IPE 180
S_ARM = 2395.0      # mm2
I_COL = 1490e4      # mm4, tube 150 x 150 x 8
S_COL = 4480.0      # mm2
FICTIVE_STEP = 1.0  # N, for the slope of U(Q) by central difference


def energy(q):
    """Strain energy (N·mm) with a fictive horizontal force q at C."""
    arm = F ** 2 * ARM_L ** 3 / (6 * E * I_ARM)
    arm += q ** 2 * ARM_L / (2 * E * S_ARM)
    m0 = F * ARM_L
    col = (m0 ** 2 * COL_H + m0 * q * COL_H ** 2
           + q ** 2 * COL_H ** 3 / 3) / (2 * E * I_COL)
    col += F ** 2 * COL_H / (2 * E * S_COL)
    return arm + col


u_c = F * ARM_L * COL_H ** 2 / (2 * E * I_COL)
theta = F * ARM_L ** 2 / (2 * E * I_ARM) + F * ARM_L * COL_H / (E * I_COL)
slope = (energy(FICTIVE_STEP) - energy(-FICTIVE_STEP)) / (2 * FICTIVE_STEP)
print(f"u_C = {u_c:.2f} mm")
print(f"theta_C = {theta * 1000:.2f} mrad = {math.degrees(theta):.3f} degrés")
print(f"pente de U(Q) en 0 = {slope:.2f} mm")
print(f"U(0) = {energy(0) / 1000:.2f} J")
```

![Exercice 2, graphe exact de l'énergie de déformation U de la potence en fonction de la force fictive horizontale Q en C, pour Q de −3 à 3 kN (F = 4 905 N fixe) : parabole U(Q) = 57,77 + 14,11 Q + 1,44 Q² (U en J, Q en kN) ; en Q = 0, U = 57,77 J et la tangente (tirets) a pour pente 14,1 J/kN, c'est-à-dire 14,1 mm : le déplacement horizontal de C](img/cas-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** $U(Q)$ est une parabole : l'énergie est quadratique en $Q$.
- **Point orange.** En $Q = 0$, $U = 57{,}77$ J : l'énergie de l'exemple travaillé, sous $F$ seule.
- **Tangente en tirets.** Sa pente vaut 14,1 J/kN, et 1 J/kN = 1 mm : c'est $u_C$.
- **Interprétation.** La force fictive ne change pas la potence : elle sert seulement à mesurer une pente, prise en $Q = 0$.

## Exercice 3 — Réaction d'une poutre encastrée et posée

**Difficulté : 3/5**

Une passerelle d'atelier est un IPE 180 ($E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm²) de $L = 4$ m, encastré en A ($x = 0$) dans un mur et posé sur un appui simple en B ($x = L$). Elle porte une charge uniforme $q = 3$ kN/m, soit 3 N/mm, vers le bas.

1. Donner le degré d'hyperstatisme et choisir l'inconnue hyperstatique.
2. Calculer la réaction $X$ de l'appui B par le théorème de Ménabréa.
3. En déduire la réaction verticale et le moment d'encastrement en A.

**Solution**

1. **Degré.** L'encastrement donne 3 inconnues, l'appui simple 1 : 4 inconnues pour 3 équations de la statique, degré 1. On choisit $X$, la réaction verticale en B.
2. **Ménabréa.** $X = 3\,q\,L/8 = 4\,500$ N, soit 4,5 kN, vers le haut.
3. **Encastrement.** $Y_A = q\,L - X = 7{,}5$ kN ; le moment fléchissant en A vaut $M_A = M_{fz}(0) = X L - q L^2/2 = -q L^2/8 = -6$ kN·m, et le mur exerce sur la poutre un couple de 6 kN·m en sens trigonométrique.

::: demonstration

**Données.** $q = 3$ N/mm ; $L = 4\,000$ mm ; $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm² ; appui B supprimé et remplacé par la force $X$ vers le haut.

**On cherche.** La réaction $X$ en B, puis les actions en A.

**Raisonnement.** Démonstration directe : on écrit $M_{fz}(x)$ sur la console obtenue, on calcule $U(X)$, on écrit $\partial U / \partial X = 0$ et l'on isole $X$.

:::: calcul Réaction hyperstatique par Ménabréa
- [3] À droite de la coupe d'abscisse $x$, la partie de longueur $u = L - x$ porte $X$ vers le haut, au bras de levier $u$, et la charge $q\,u$ vers le bas, au bras de levier $u/2$ :

  $$M_{fz}(x) = X\,u - \frac{q\,u^2}{2}$$

- [4] On change de variable $u = L - x$, qui va de $L$ à 0 quand $x$ va de 0 à $L$, avec $dx = -du$ : l'intégrale de 0 à $L$ en $x$ est l'intégrale de 0 à $L$ en $u$.
- [3] On développe le carré et on intègre terme à terme :

  $$U = \frac{1}{2\,E\,I_{Gz}} \int_0^L \left( X^2 u^2 - X\,q\,u^3 + \frac{q^2 u^4}{4} \right) du$$

- [4] Primitives : $u^3/3$, $u^4/4$ et $u^5/5$ ; on évalue en $L$, la valeur en 0 étant nulle.
- [2] Il vient :

  $$U(X) = \frac{1}{2\,E\,I_{Gz}} \left( \frac{X^2 L^3}{3} - \frac{X\,q\,L^4}{4} + \frac{q^2 L^5}{20} \right)$$

- [3] Ménabréa : on dérive par rapport à $X$, $q$ restant fixe, et on égale à 0 :

  $$\frac{\partial U}{\partial X} = \frac{1}{E\,I_{Gz}} \left( \frac{X L^3}{3} - \frac{q\,L^4}{8} \right) = 0$$

- [4] On multiplie par $E\,I_{Gz}$, non nul, on ajoute $q L^4/8$ aux deux membres, puis on multiplie par $3/L^3$.
- [2] On obtient $X = 3\,q\,L/8 = 3 \times 3 \times 4\,000/8 = 4\,500$ N.
- [3] Équilibre vertical de la poutre : $Y_A + X - q L = 0$, d'où $Y_A = 12\,000 - 4\,500 = 7\,500$ N.
- [4] Moment fléchissant en A : $M_A = M_{fz}(0) = X L - q L^2/2 = 18 \times 10^6 - 24 \times 10^6$ N·mm ; le couple d'encastrement, exercé par le mur sur la poutre, est son opposé, $+6$ kN·m.
- [1] Résultat :

  $$X = \frac{3\,q\,L}{8} = 4{,}5 \text{ kN} \qquad Y_A = 7{,}5 \text{ kN} \qquad M_A = -\frac{q\,L^2}{8} = -6 \text{ kN·m}$$

::::

**Conclusion.** L'appui B porte $X = 4{,}5$ kN, l'encastrement A porte 7,5 kN, et le moment fléchissant en A vaut $-6$ kN·m (la poutre y est tendue en haut).

:::

```python run
E_I = 210000.0 * 1317e4     # N·mm²
Q_LOAD = 3.0                # N/mm
SPAN = 4000.0               # mm
SCAN_STEP = 10              # N, step of the scan of X
SCAN_MAX = 9000             # N


def energy(x):
    """Strain energy (N·mm) of the cantilever loaded by q and x at B."""
    terms = (x ** 2 * SPAN ** 3 / 3 - x * Q_LOAD * SPAN ** 4 / 4
             + Q_LOAD ** 2 * SPAN ** 5 / 20)
    return terms / (2 * E_I)


x_best = 3 * Q_LOAD * SPAN / 8
scanned = range(0, SCAN_MAX + 1, SCAN_STEP)
x_num = min(scanned, key=energy)
print(f"X = 3 q L / 8 = {x_best:.0f} N")
print(f"minimum de U trouvé par balayage : X = {x_num} N")
print(f"U(0) = {energy(0) / 1000:.1f} J, U(X) = {energy(x_best) / 1000:.2f} J")
print(f"Y_A = {Q_LOAD * SPAN - x_best:.0f} N")
m_a = x_best * SPAN - Q_LOAD * SPAN ** 2 / 2
print(f"M_A = {m_a / 1e6:.1f} kN·m")
```

![Exercice 3, graphe exact de l'énergie de déformation U de la poutre encastrée en A et posée en B (IPE 180, L = 4 m, q = 3 kN/m) en fonction de l'inconnue X, réaction de l'appui B, pour X de 0 à 9 kN : parabole ; U(0) = 83,3 J (console sans appui), minimum U = 5,21 J en X = 3 q L/8 = 4,5 kN, où la tangente est horizontale (Ménabréa : ∂U/∂X = 0)](img/cas-graphe-ex2.svg)

**Sur le graphe.**

- **Point rouge.** Sans appui en B ($X = 0$), la console stocke 83,3 J.
- **Point orange.** Le minimum, 5,21 J, est atteint pour $X = 4{,}5$ kN.
- **Tangente violette.** Horizontale au minimum : c'est $\partial U / \partial X = 0$.
- **Interprétation.** Parmi toutes les réactions qui respectent l'équilibre, la vraie est celle qui coûte le moins d'énergie ; le cours sur les [poutres hyperstatiques](poutres-hyperstatiques.md) trouve la même valeur par compatibilité des flèches.

## Exercice 4 — Le bras courbe d'un équilibreur d'outil

**Difficulté : 3/5**

**Énoncé.** Un équilibreur d'outil est suspendu au bout d'un bras courbe en quart de cercle, en rond plein d'acier de $d = 20$ mm ($E = 210\,000$ MPa).

La fibre moyenne a pour centre $O$ et pour rayon $R = 200$ mm ; on repère une section par l'angle $\theta$, de $\theta = 0$ en $A$, l'encastrement, à $\theta = \pi/2$ en $B$, le bout libre. Avec $O$ pour origine, $A = (R\,;\,0)$ et $B = (0\,;\,R)$.

L'outil tire $B$ vers le bas avec $F = 500$ N. On ne garde que l'énergie de flexion, et l'on écrit $ds = R\,d\theta$.

1. Montrer que $M_{fz}(\theta) = F\,R\cos\theta$.
2. Par Castigliano, calculer le déplacement vertical $v_B$ du bout.
3. Avec une force fictive horizontale $Q$ en $B$, vers $+\vec{x}$, calculer le déplacement horizontal $u_B$.

**Solution**

1. **Moment.** Le bras de levier de $F$ par rapport à la section $\theta$ est la distance horizontale $R\cos\theta$ : $M_{fz}(\theta) = F\,R\cos\theta$, maximal à l'encastrement.
2. **Vertical.** $v_B = \pi\,F\,R^3/(4\,E\,I_{Gz}) \approx 1{,}90$ mm vers le bas, avec $I_{Gz} = \pi d^4/64 \approx 7\,854$ mm⁴.
3. **Horizontal.** $M_{fz} = F\,R\cos\theta - Q\,R\,(1 - \sin\theta)$, d'où $u_B = -F\,R^3/(2\,E\,I_{Gz}) \approx -1{,}21$ mm : le bout part aussi de 1,21 mm vers $-\vec{x}$.

::: demonstration

**Données.** $R = 200$ mm ; $d = 20$ mm ; $E = 210\,000$ MPa ; $F = 500$ N vers le bas en $B$ ; encastrement en $A$ ; section courante $P(\theta) = (R\cos\theta\,;\,R\sin\theta)$.

**On cherche.** $M_{fz}(\theta)$, puis les déplacements $v_B$ et $u_B$ du bout.

**Raisonnement.** Démonstration directe : on calcule le moment de $F$ (et de $Q$) en $P(\theta)$ par le produit vectoriel, puis on applique Castigliano sous forme intégrale le long de l'arc, et l'on annule $Q$ après la dérivation.

:::: calcul Bras en quart de cercle par Castigliano
- [3] Moment en $P$ des forces appliquées en $B$, avec $\overrightarrow{PB} = (-R\cos\theta\,;\,R(1 - \sin\theta))$, $\vec{F} = (0\,;\,-F)$ et $\vec{Q} = (Q\,;\,0)$ :

  $$M_{fz}(\theta) = F\,R\cos\theta - Q\,R\,(1 - \sin\theta)$$

- [4] Dérivées : $\partial M_{fz}/\partial F = R\cos\theta$ et $\partial M_{fz}/\partial Q = -R\,(1 - \sin\theta)$ ; moment quadratique $I_{Gz} = \pi \times 20^4/64 \approx 7\,854$ mm⁴.
- [3] Déplacement vertical, avec $Q = 0$ et $\int_0^{\pi/2} \cos^2\theta\,d\theta = \pi/4$ :

  $$v_B = \int_0^{\pi/2} \frac{F\,R\cos\theta \times R\cos\theta}{E\,I_{Gz}}\,R\,d\theta = \frac{\pi\,F\,R^3}{4\,E\,I_{Gz}} \approx 1{,}90 \text{ mm}$$

- [4] Déplacement horizontal : $\int_0^{\pi/2} \cos\theta\,(1 - \sin\theta)\,d\theta = 1 - 1/2 = 1/2$.
- [3] Avec $Q = 0$ après la dérivation :

  $$u_B = -\frac{F\,R^3}{E\,I_{Gz}} \times \frac{1}{2} = -\frac{500 \times 200^3}{2 \times 210\,000 \times 7\,854} \approx -1{,}21 \text{ mm}$$

- [4] Le signe moins dit que le bout se déplace vers $-\vec{x}$, dans le sens opposé à $Q$.
- [1] Résultat :

  $$v_B = \frac{\pi\,F\,R^3}{4\,E\,I_{Gz}} \approx 1{,}90 \text{ mm} \qquad u_B = -\frac{F\,R^3}{2\,E\,I_{Gz}} \approx -1{,}21 \text{ mm}$$

::::

**Conclusion.** Sous l'outil, le bout du bras courbe descend de 1,90 mm et se déplace aussi de 1,21 mm vers $-\vec{x}$ : une force verticale sur un arc produit un déplacement oblique. La force fictive $Q$ a donné la composante que le chargement seul ne montrait pas.

:::

```python run
import math

YOUNG = 210000      # MPa
RADIUS = 200        # mm
DIAMETER = 20       # mm
FORCE = 500         # N
STEPS = 2000        # intégration numérique de contrôle


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


inertia = math.pi * DIAMETER ** 4 / 64
vertical = math.pi * FORCE * RADIUS ** 3 / (4 * YOUNG * inertia)
horizontal = -FORCE * RADIUS ** 3 / (2 * YOUNG * inertia)
step = (math.pi / 2) / STEPS
check_v = check_u = 0.0
for k in range(STEPS):
    theta = (k + 0.5) * step
    moment = FORCE * RADIUS * math.cos(theta)
    check_v += moment * RADIUS * math.cos(theta) * RADIUS * step / (YOUNG * inertia)
    check_u += moment * (-RADIUS * (1 - math.sin(theta))) * RADIUS * step / (YOUNG * inertia)
print(f"I = {fr(inertia, 0)} mm4")
print(f"vB = {fr(vertical)} mm (intégrale numérique : {fr(check_v)} mm)")
print(f"uB = {fr(horizontal)} mm (intégrale numérique : {fr(check_u)} mm)")
```

![Exercice 4 : bras en quart de cercle à l'échelle, rayon R = 200 mm, rond plein, de 20 mm, encastré en A = (R ; 0), bout libre B = (0 ; R) ; F = 500 N vers le bas en B ; force fictive Q horizontale en B ; déformée exacte, déplacements multipliés par 20 (tirets violets) : B descend de vB ≈ 1,90 mm et se déplace de 1,21 mm vers −x](img/cas-arc.svg)

**Sur le schéma.**

- **Arc bleu.** Le bras au repos, encastré en $A$ ; le moment $F\,R\cos\theta$ est maximal en $A$ et nul en $B$.
- **Flèche grise.** La force fictive $Q$ : elle sert seulement à calculer $u_B$, on l'annule ensuite.
- **Tirets violets.** La déformée exacte, agrandie 20 fois : le bout part en bas et vers la gauche.
- **Interprétation.** Pour une pièce courbe, la force et le déplacement ne sont pas parallèles : Castigliano donne chaque composante, une force (réelle ou fictive) à la fois.

## Exercice 5 — L'anneau de levage pincé

**Difficulté : 4/5**

**Énoncé.** Un anneau de levage fermé, en rond d'acier S355 de $d = 16$ mm, a une fibre moyenne circulaire de rayon $R = 50$ mm. Il est tiré par deux forces opposées de $F = 2$ kN, appliquées aux points haut et bas du diamètre vertical. On ne garde que l'énergie de flexion, avec $ds = R\,d\theta$.

Par symétrie, on étudie un quart d'anneau : de la section horizontale $H$ ($\theta = 0$) à la section haute $K$ ($\theta = \pi/2$), où agit $F/2$ par moitié d'anneau. En $H$, l'effort normal vaut $F/2$ ; le moment $M_0$ y est inconnu.

1. Pourquoi l'anneau fermé est-il hyperstatique ? Pourquoi une seule inconnue suffit-elle ici ?
2. Écrire $M_{fz}(\theta)$ en fonction de $M_0$ ; par le théorème de Ménabréa, calculer $M_0$.
3. En déduire le moment en $K$ et la contrainte maximale ; quel est le coefficient de sécurité vis-à-vis de $R_e = 355$ MPa ?

**Solution**

1. **Hyperstatisme.** Une boucle fermée a 3 inconnues internes de trop. La double symétrie annule l'effort tranchant en $H$ et fixe $N = F/2$ : il reste $M_0$, degré 1.
2. **Ménabréa.** $M_{fz}(\theta) = M_0 - (F R/2)\,(1 - \cos\theta)$ ; la section $H$ ne tourne pas, donc $\partial U/\partial M_0 = 0$ : $M_0 = (F R/2)\,(1 - 2/\pi) \approx 18\,169$ N·mm.
3. **Maximum.** $M_{fz}(K) = M_0 - F R/2 = -F R/\pi \approx -31\,831$ N·mm ; $\sigma = 31\,831/402{,}1 \approx 79{,}2$ MPa, soit $s \approx 4{,}48$.

::: demonstration

**Données.** $R = 50$ mm ; $d = 16$ mm ; $F = 2\,000$ N ; $R_e = 355$ MPa ; flexion seule ; quart d'anneau de $H$ ($\theta = 0$) à $K$ ($\theta = \pi/2$).

**On cherche.** $M_0$, puis le moment maximal, la contrainte maximale et le coefficient de sécurité.

**Raisonnement.** Démonstration directe : on écrit le moment dans le quart d'anneau en fonction de $M_0$, puis le théorème de Ménabréa, car la section de symétrie $H$ ne tourne pas.

:::: calcul Anneau fermé par Ménabréa
- [3] En $H = (R\,;\,0)$ agissent $M_0$ et la force $F/2$, verticale ; son bras de levier par rapport à la section $\theta$ vaut $R - R\cos\theta$ :

  $$M_{fz}(\theta) = M_0 - \frac{F\,R}{2}\,(1 - \cos\theta)$$

- [4] Ménabréa, avec $\partial M_{fz}/\partial M_0 = 1$ : $\int_0^{\pi/2} M_{fz}(\theta)\,R\,d\theta/(E\,I) = 0$, et l'on simplifie par $R/(E\,I)$, non nul.
- [3] Avec $\int_0^{\pi/2} (1 - \cos\theta)\,d\theta = \pi/2 - 1$, on obtient :

  $$M_0\,\frac{\pi}{2} - \frac{F\,R}{2}\left(\frac{\pi}{2} - 1\right) = 0 \qquad M_0 = \frac{F\,R}{2}\left(1 - \frac{2}{\pi}\right)$$

- [4] Application numérique : $M_0 = 50\,000 \times 0{,}363\,4 \approx 18\,169$ N·mm.
- [4] En $K$ ($\theta = \pi/2$) : $M_{fz} = M_0 - F R/2 = -F R/\pi \approx -31\,831$ N·mm, la plus grande valeur absolue.
- [4] Module de flexion du rond : $W = \pi d^3/32 \approx 402{,}1$ mm³ ; en $K$, l'effort normal est nul, donc $\sigma = 31\,831/402{,}1 \approx 79{,}2$ MPa, et $s = 355/79{,}2 \approx 4{,}48$.
- [1] Résultat :

  $$M_0 \approx 18\,169 \text{ N·mm} \qquad \lvert M_{fz}(K) \rvert = \frac{F\,R}{\pi} \approx 31\,831 \text{ N·mm} \qquad \sigma_{\max} \approx 79{,}2 \text{ MPa}$$

::::

**Conclusion.** Le moment change de signe le long du quart d'anneau : $+18\,169$ N·mm sur le diamètre horizontal, $-31\,831$ N·mm sous les forces. La section la plus chargée est sous la force, à 79,2 MPa : l'anneau a une sécurité de 4,48 sur la limite élastique.

:::

```python run
import math

RADIUS = 50         # mm
DIAMETER = 16       # mm
FORCE = 2000        # N
YIELD = 355         # MPa
STEPS = 2000        # contrôle numérique de Ménabréa


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


half_moment = FORCE * RADIUS / 2
moment_h = half_moment * (1 - 2 / math.pi)
moment_k = moment_h - half_moment
step = (math.pi / 2) / STEPS
mean = sum(moment_h - half_moment * (1 - math.cos((k + 0.5) * step))
           for k in range(STEPS)) * step
modulus = math.pi * DIAMETER ** 3 / 32
stress = abs(moment_k) / modulus
print(f"M0 = {fr(moment_h)} N·mm (contrôle : intégrale de M = {fr(mean, 3)})")
print(f"M(K) = {fr(moment_k)} N·mm = −F R / pi = {fr(-FORCE * RADIUS / math.pi)} N·mm")
print(f"W = {fr(modulus, 1)} mm3, sigma = {fr(stress, 1)} MPa, s = {fr(YIELD / stress, 2)}")
```

![Exercice 5 : anneau de levage de rayon moyen R = 50 mm, rond de 16 mm, tiré par F = 2 kN en haut et en bas ; à droite, graphe exact du moment Mfz(θ) = M0 − (F R / 2)(1 − cos θ) sur le quart d'anneau, de θ = 0 (section H) à 90° (section K) : +18 169 N·mm en H, nul vers 50,5°, −31 831 N·mm en K, sous la force](img/cas-anneau.svg)

**Sur le schéma.**

- **Anneau.** Les deux forces étirent l'anneau en ovale ; par symétrie, $H$ ne tourne pas.
- **Courbe orange.** Le moment part de $+18\,169$ N·mm en $H$, s'annule vers 50,5°, puis atteint $-31\,831$ N·mm en $K$.
- **Interprétation.** L'inconnue $M_0$ rend l'énergie minimale : elle répartit le moment pour que l'aire sous la courbe soit nulle sur le quart.

## Exercice 6 — Le tirant de la potence

**Difficulté : 4/5**

Pour réduire la flèche, on soutient le bras de la potence (IPE 180, $L = 2$ m) par un tirant : une barre ronde pleine de 16 mm en S235.

Dans cet exercice, on reprend les lettres du cours sur les [poutres hyperstatiques](poutres-hyperstatiques.md), qui traite le même tirant. Le bras $AB$ est encastré en $A$ (la tête du poteau, notée B dans l'exemple travaillé) ; son bout $B$ porte le palan ; le tirant $BD$ est accroché au poteau en $D$, 1 m au-dessus de $A$.

On suppose ici le poteau rigide, pour isoler l'effet du tirant sur le bras. $F = 4\,905$ N vers le bas en $B$ ; $s = 3$, donc $R_{pe} = 235/3 \approx 78{,}3$ MPa.

![Exercice 6, montage, à l'échelle (même échelle sur x et y) : le bras AB en IPE 180 de L = 2 m, encastré en A sur le poteau supposé rigide, est soutenu par un tirant BD, barre ronde pleine de 16 mm en S235, accroché au poteau en D, 1 m au-dessus de A ; longueur du tirant 2,236 m, angle α avec le bras, tan α = 1/2 ; charge F = 4 905 N vers le bas en B ; l'effort T dans le tirant est l'inconnue hyperstatique, comptée positive en traction](img/cas-montage-ex3.svg)

1. Montrer que la structure est hyperstatique de degré 1 et exprimer, en fonction de l'effort $T$ du tirant, les efforts intérieurs du bras.
2. Écrire l'énergie $U(T)$ du bras et du tirant, puis calculer $T$ par le théorème de Ménabréa.
3. Calculer la nouvelle flèche du bout $B$ et la comparer aux 4,73 mm du bras seul ; vérifier le tirant en traction.

**Solution**

1. **Degré 1.** Le bras encastré donne 3 inconnues, le tirant articulé 2 en $D$ et 2 en $B$ : $r = 7$ pour $p = 2$ pièces, donc $h = r - 3p = 1$ ([statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md)). On coupe le tirant et on met l'inconnue $T$. Dans le bras : $N = -T\cos\alpha$ (compression), $M_{fz}(x) = -(F - T\sin\alpha)(L - x)$, avec $x$ de $A$ vers $B$.
2. **Ménabréa.** $T \approx 8\,495$ N, soit 8,49 kN.
3. **Flèche et tirant.** Le bras ne porte plus que $F - T \sin\alpha \approx 1\,106$ N : la flèche tombe à 1,07 mm, contre 4,73 mm. Le tirant travaille à $42{,}2 \le 78{,}3$ MPa.

::: demonstration

**Données.** $F = 4\,905$ N ; $L = 2\,000$ mm ; tirant de longueur $\ell = \sqrt{2\,000^2 + 1\,000^2} \approx 2\,236$ mm, $\sin\alpha = 1/\sqrt{5} \approx 0{,}4472$, $\cos\alpha = 2/\sqrt{5} \approx 0{,}8944$ ; $S_t = \pi \times 16^2/4 \approx 201{,}1$ mm² ; bras $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm², $S = 2\,395$ mm² ; $E = 210\,000$ MPa.

**On cherche.** L'effort $T$ dans le tirant, la flèche $v_B$ du bout du bras et la contrainte du tirant.

**Raisonnement.** Démonstration directe : on coupe le tirant, on écrit l'énergie du bras et du tirant en fonction de $T$, et on écrit $\partial U / \partial T = 0$, car les deux lèvres de la coupure restent jointes.

:::: calcul Effort dans le tirant par Ménabréa
- [3] En $B$, le tirant tire vers $D$ : sa force a pour composantes $-T\cos\alpha$ selon $\vec{x}$ et $+T\sin\alpha$ selon $\vec{y}$. À droite de la coupe, $F$ et cette force donnent :

  $$N = -T\cos\alpha \qquad M_{fz}(x) = -(F - T\sin\alpha)(L - x)$$

- [4] Le tirant, articulé à ses deux bouts et sans charge entre eux, ne porte que l'effort normal $T$.
- [4] Flexion du bras : le facteur $(F - T\sin\alpha)^2$ ne dépend pas de $x$ et sort de l'intégrale ; une primitive de $x \mapsto (L - x)^2$ est $x \mapsto -(L - x)^3/3$, d'où :

  $$\int_0^L (L - x)^2\,dx = \frac{L^3}{3}$$

- [4] Compression du bras et traction du tirant : les intégrandes $N^2/(2ES)$ sont constants, l'intégrale vaut l'intégrande fois la longueur ($L$ pour le bras, $\ell$ pour le tirant).
- [3] On additionne l'énergie de flexion du bras, sa compression et la traction du tirant :

  $$U(T) = \frac{(F - T\sin\alpha)^2 L^3}{6\,E\,I_{Gz}} + \frac{T^2 \cos^2\alpha\,L}{2\,E\,S} + \frac{T^2\,\ell}{2\,E\,S_t}$$

- [4] On dérive par rapport à $T$ : la dérivée de $(F - T\sin\alpha)^2$ est $-2\sin\alpha\,(F - T\sin\alpha)$ (dérivée d'une composée).
- [3] Ménabréa :

  $$\frac{\partial U}{\partial T} = -\frac{\sin\alpha\,(F - T\sin\alpha)\,L^3}{3\,E\,I_{Gz}} + \frac{T\cos^2\alpha\,L}{E\,S} + \frac{T\,\ell}{E\,S_t} = 0$$

- [4] On pose $a = L^3/(3 E I_{Gz}) \approx 9{,}642 \times 10^{-4}$ mm/N, souplesse du bras en bout ; on regroupe les termes en $T$ d'un côté.
- [2] On isole $T$ :

  $$T = \frac{F\,a\,\sin\alpha}{a\,\sin^2\alpha + \dfrac{L \cos^2\alpha}{E\,S} + \dfrac{\ell}{E\,S_t}}$$

- [4] Application numérique : le numérateur vaut $2{,}115$ mm ; au dénominateur, $1{,}928 \times 10^{-4} + 3{,}2 \times 10^{-6} + 5{,}296 \times 10^{-5} \approx 2{,}490 \times 10^{-4}$ mm/N.
- [2] Il vient $T \approx 8\,495$ N ; la composante verticale vaut $T\sin\alpha \approx 3\,799$ N.
- [3] Le bras se comporte comme une console chargée par $F - T\sin\alpha$ ; Castigliano donne sa flèche :

  $$v_B = (F - T\sin\alpha)\,a = 1\,106 \times 9{,}642 \times 10^{-4}$$

- [4] Contrainte dans le tirant : $\sigma = T/S_t = 8\,495/201{,}1$ ; on la compare à $R_{pe}$.
- [1] Résultat :

  $$T \approx 8{,}49 \text{ kN} \qquad v_B \approx 1{,}07 \text{ mm} \qquad \sigma \approx 42{,}2 \text{ MPa} \le 78{,}3 \text{ MPa}$$

::::

**Conclusion.** Le tirant porte $T \approx 8{,}49$ kN en traction ($\sigma \approx 42{,}2$ MPa, vérifié) ; la flèche du bout $B$ passe de 4,73 mm à 1,07 mm. Le bras est maintenant comprimé par $T \cos\alpha \approx 7{,}6$ kN : il faut le vérifier au [flambement](flambement.md), en comparant son élancement $\lambda$ à $\lambda_{\lim}$.

:::

```python run
import math

E = 210000.0        # MPa
F = 4905.0          # N
ARM_L = 2000.0      # mm
TIE_H = 1000.0      # mm, D above A
I_ARM = 1317e4      # mm4, IPE 180
S_ARM = 2395.0      # mm2
TIE_DIAMETER = 16   # mm
THIN_DIAMETER = 8   # mm
RPE = 235 / 3       # MPa, S235 with s = 3

tie_l = math.hypot(ARM_L, TIE_H)
sin_a = TIE_H / tie_l
cos_a = ARM_L / tie_l
flex = ARM_L ** 3 / (3 * E * I_ARM)


def tie_force(diameter):
    """Tension (N) in a round tie of this diameter (mm), by Menabrea."""
    area = math.pi * diameter ** 2 / 4
    compliance = (sin_a ** 2 * flex + cos_a ** 2 * ARM_L / (E * S_ARM)
                  + tie_l / (E * area))
    return F * sin_a * flex / compliance


tension = tie_force(TIE_DIAMETER)
deflection = (F - tension * sin_a) * flex
stress = tension / (math.pi * TIE_DIAMETER ** 2 / 4)
print(f"T = {tension:.0f} N")
print(f"flèche en B = {deflection:.2f} mm (bras seul : {F * flex:.2f} mm)")
print(f"sigma tirant = {stress:.1f} MPa <= Rpe = {RPE:.1f} MPa")
print(f"compression du bras = {tension * cos_a:.0f} N")
print(f"T pour {THIN_DIAMETER} mm = {tie_force(THIN_DIAMETER):.0f} N")
print(f"limite F / sin(alpha) = {F / sin_a:.0f} N")
```

![Exercice 6, graphes exacts en fonction du diamètre d du tirant, de 8 à 30 mm. 1. Effort T dans le tirant (Ménabréa) : 5,19 kN pour 8 mm, 8,49 kN pour 16 mm, vers 10,97 kN = F/sin α (tirant infiniment raide, tirets). 2. Flèche du bout B : 1,07 mm pour 16 mm, contre 4,73 mm pour le bras seul sans tirant (tirets)](img/cas-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Plus le tirant est gros, plus il est raide et plus il prend de charge : 5,19 kN pour 8 mm, 8,49 kN pour 16 mm.
- **Tirets rouges, panneau 1.** Un tirant infiniment raide porterait toute la charge verticale : $T = F/\sin\alpha \approx 10{,}97$ kN.
- **Courbe verte.** La flèche baisse avec $d$ ; à 16 mm, elle vaut 1,07 mm, quatre fois moins que le bras seul.
- **Interprétation.** Dans une structure hyperstatique, les efforts se partagent selon les raideurs : on ne trouve $T$ qu'avec les déformations, ici par l'énergie.

## Exercice 7 — Le bras coudé du support de capteur (exercice pivot : flexion et torsion par Castigliano)

**Difficulté : 5/5**

**Énoncé.** Un capteur de mesure est porté par un bras coudé à angle droit, dans un plan horizontal, en rond plein d'acier ($E = 210\,000$ MPa, $G = 80\,800$ MPa). Le tronçon $AB$, de longueur $a = 400$ mm suivant $\vec{x}$, est encastré dans le bâti en $A$ ; le tronçon $BC$, de longueur $b = 300$ mm suivant $\vec{y}$, porte en $C$ une charge verticale $F = 200$ N.

Le capteur exige que $C$ ne descende pas de plus de 2 mm. On hésite entre les diamètres 20, 25 et 30 mm ; l'acier admet $R_{pe} = 150$ MPa.

1. Donner les efforts intérieurs dans chaque tronçon : moment fléchissant et moment de torsion.
2. Écrire l'énergie de déformation du bras, flexion et torsion, puis la flèche $\delta_C$ par Castigliano.
3. Calculer $\delta_C$ pour chaque diamètre et choisir le plus petit qui convient. Quelle part de la flèche vient de la torsion ?
4. Vérifier la section $A$ avec le moment idéal de Tresca.

![Exercice 7 : bras coudé en perspective, à l'échelle : tronçon AB de 400 mm suivant x, encastré dans le bâti en A ; tronçon BC de 300 mm suivant y ; charge F = 200 N vers le bas en C ; AB est fléchi (F a en A) et tordu (Mt = F b) ; BC est seulement fléchi (F b en B) ; flèche de C pour d = 30 mm : 0,73 mm de flexion et 1,12 mm de torsion, soit 1,85 mm](img/cas-coude-montage.svg)

**Rappel.** [Torsion](../fil-1-bases/torsion.md) : un arbre circulaire plein de diamètre $d$ a pour moment quadratique polaire $I_0 = \pi d^4/32$ ; sous le moment $M_t$, il tourne de $\theta = M_t/(G\,I_0)$ par unité de longueur.

**Rappel.** [Flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) : une section ronde fléchie et tordue se vérifie avec le moment idéal de Tresca, $M_i = \sqrt{M_f^2 + M_t^2}$, et la condition $32\,M_i/(\pi d^3) \leq R_{pe}$.

**Solution**

1. **Efforts.** Dans $BC$, à la distance $s$ de $C$ : flexion $F\,s$, pas de torsion. Dans $AB$, à la distance $t$ de $B$ : flexion $F\,t$ et torsion constante $M_t = F\,b$.
2. **Castigliano.** $U = F^2 b^3/(6EI) + F^2 a^3/(6EI) + F^2 b^2 a/(2 G I_0)$, d'où $\delta_C = F(a^3 + b^3)/(3EI) + F\,b^2 a/(G I_0)$.
3. **Choix.** $\delta_C \approx 9{,}35$ mm pour 20 mm, 3,83 mm pour 25 mm, 1,85 mm pour 30 mm. On retient 30 mm ; la torsion donne 1,12 mm sur 1,85 mm, soit 61 %.
4. **Résistance.** En $A$ : $M_f = F\,a = 80$ N·m, $M_t = F\,b = 60$ N·m, $M_i = 100$ N·m ; $\sigma_{eq} \approx 37{,}7$ MPa $\leq 150$ MPa.

**Décision : on retient le rond plein de 30 mm ; le capteur descend de 1,85 mm (moins de 2 mm), dont 61 % viennent de la torsion de AB, et la section A travaille à 37,7 MPa : c'est la rigidité, pas la résistance, qui fixe le diamètre.**

::: demonstration

**Données.** $a = 400$ mm ; $b = 300$ mm ; $F = 200$ N ; $E = 210\,000$ MPa ; $G = 80\,800$ MPa ; $I = \pi d^4/64$ et $I_0 = \pi d^4/32 = 2\,I$ ; $d \in \{20\,;\,25\,;\,30\}$ mm ; flèche admise 2 mm ; $R_{pe} = 150$ MPa.

**On cherche.** L'énergie $U(F)$, la flèche $\delta_C$ pour chaque diamètre, la part de la torsion et la contrainte en $A$.

**Raisonnement.** Démonstration directe : on écrit les efforts intérieurs par tronçon, on additionne les énergies de flexion et de torsion, on dérive par rapport à $F$ (Castigliano), puis on applique le critère de Tresca à l'encastrement.

:::: calcul Bras coudé par Castigliano
- [3] Énergie, en intégrant $M^2/(2EI)$ sur $BC$ et sur $AB$, et $M_t^2/(2GI_0)$, constant, sur $AB$ :

  $$U = \int_0^b \frac{F^2 s^2}{2\,E\,I}\,ds + \int_0^a \frac{F^2 t^2}{2\,E\,I}\,dt + \frac{F^2 b^2\,a}{2\,G\,I_0}$$

- [4] Primitives de $s^2$ et $t^2$ : $b^3/3$ et $a^3/3$ ; donc $U = F^2 (a^3 + b^3)/(6EI) + F^2 b^2 a/(2GI_0)$.
- [3] Castigliano, en dérivant par rapport à $F$ :

  $$\delta_C = \frac{\partial U}{\partial F} = \frac{F\,(a^3 + b^3)}{3\,E\,I} + \frac{F\,b^2\,a}{G\,I_0}$$

- [4] Pour $d = 30$ mm : $I \approx 39\,761$ mm⁴, $I_0 \approx 79\,522$ mm⁴ ; flexion $200 \times 9{,}1 \times 10^7/(3 \times 210\,000 \times 39\,761) \approx 0{,}727$ mm.
- [4] Torsion : $200 \times 300^2 \times 400/(80\,800 \times 79\,522) \approx 1{,}121$ mm ; total $\approx 1{,}85$ mm, dont $1{,}121/1{,}847 \approx 61$ %.
- [4] La flèche varie comme $1/d^4$ : $1{,}847 \times (30/25)^4 \approx 3{,}83$ mm pour 25 mm et $1{,}847 \times (30/20)^4 \approx 9{,}35$ mm pour 20 mm, refusés.
- [3] Section $A$, moment idéal de Tresca, avec $M_f = 200 \times 400 = 80\,000$ N·mm et $M_t = 200 \times 300 = 60\,000$ N·mm :

  $$\sigma_{eq} = \frac{32\,\sqrt{80\,000^2 + 60\,000^2}}{\pi \times 30^3} = \frac{32 \times 100\,000}{84\,823} \approx 37{,}7 \text{ MPa}$$

- [1] Résultat :

  $$d = 30 \text{ mm} \qquad \delta_C \approx 0{,}727 + 1{,}121 = 1{,}85 \text{ mm} \qquad \sigma_{eq} \approx 37{,}7 \text{ MPa}$$

::::

**Conclusion.** Le bras de 30 mm convient : le capteur descend de 1,85 mm, sous les 2 mm admis. La torsion du tronçon $AB$ en donne 61 %, plus que toute la flexion. La contrainte en $A$, 37,7 MPa, reste loin de 150 MPa.

:::

```python run
import math

YOUNG = 210000          # MPa
SHEAR = 80800           # MPa
ARM_A = 400             # mm, tronçon AB (fléchi et tordu)
ARM_B = 300             # mm, tronçon BC (fléchi)
FORCE = 200             # N
LIMIT = 2.0             # mm
ALLOWED = 150           # MPa
DIAMETERS = [20, 25, 30]    # mm


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


for diameter in DIAMETERS:
    inertia = math.pi * diameter ** 4 / 64
    polar = 2 * inertia
    bending = FORCE * (ARM_A ** 3 + ARM_B ** 3) / (3 * YOUNG * inertia)
    twisting = FORCE * ARM_B ** 2 * ARM_A / (SHEAR * polar)
    total = bending + twisting
    verdict = "convient" if total <= LIMIT else "refusé"
    print(f"d = {diameter} mm : flexion {fr(bending, 3)} + torsion {fr(twisting, 3)} "
          f"= {fr(total)} mm ({verdict}), part de la torsion {fr(100 * twisting / total, 0)} %")
chosen = DIAMETERS[-1]
ideal = math.hypot(FORCE * ARM_A, FORCE * ARM_B)
stress = 32 * ideal / (math.pi * chosen ** 3)
print(f"section A, d = {chosen} mm : Mi = {fr(ideal / 1000, 0)} N·m, "
      f"sigma eq = {fr(stress, 1)} MPa <= {ALLOWED} MPa")
```

![Exercice 7 : graphe exact de la flèche δC du bout du bras coudé en fonction du diamètre d de 18 à 34 mm, en échelle linéaire : flexion seule (tirets bleus), torsion seule (tirets violets) et total (rouge) ; tirets verts : limite 2 mm ; total 9,35 mm pour 20 mm, 3,83 mm pour 25 mm, 1,85 mm pour 30 mm ; le total passe sous 2 mm vers 29,4 mm](img/cas-coude-graphe.svg)

**Sur le graphe.**

- **Courbe rouge.** La flèche totale décroît comme $1/d^4$ : de 9,35 mm à 20 mm, elle tombe à 1,85 mm à 30 mm.
- **Tirets violets et bleus.** La torsion pèse toujours 61 % de la flèche, quel que soit $d$, car les deux termes varient en $1/d^4$.
- **Tirets verts.** La limite de 2 mm est franchie vers 29,4 mm : 30 mm est le premier diamètre courant au-dessus.
- **Interprétation.** Dans un bras coudé, on oublie souvent la torsion : ici, elle compte plus que toute la flexion.

# Ce qu'il faut retenir

- Une structure élastique stocke une énergie de déformation, somme des énergies de traction, de flexion et de torsion de toutes ses poutres :
  - $\boldsymbol{U = \int \left( \frac{N^2}{2ES} + \frac{M_{fz}^2}{2EI_{Gz}} + \frac{M_t^2}{2GI_0} \right) dx}$
- L'énergie du cisaillement est négligeable pour une poutre élancée (2,3 % de la flexion pour le bras de 2 m).
- Clapeyron : le travail des forces appliquées progressivement égale l'énergie :
  - $\boldsymbol{W = \frac{1}{2} \sum F_i \delta_i = U}$
- Castigliano : le déplacement sous une force est la dérivée partielle de l'énergie par rapport à cette force :
  - $\boldsymbol{\delta_k = \partial U / \partial F_k}$
- Là où aucune force n'agit, on ajoute une force fictive $Q$ ou un couple fictif $\Gamma$, et on les remet à 0 **après** la dérivation.
- Ménabréa : l'inconnue hyperstatique rend l'énergie minimale :
  - $\boldsymbol{\partial U / \partial X = 0}$
- Potence complète : 23,56 mm au bout du bras, cinq fois les 4,73 mm du bras seul, car le poteau fléchit ; un tirant de 16 mm ramène la flèche du bras à 1,07 mm (poteau supposé rigide).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'énergie d'une structure | $U = \sum \int (N^2/2ES + M_{fz}^2/2EI + M_t^2/2GI_0)\,dx$ | Les formules |
| Vérifier un calcul d'énergie | Clapeyron : $U = \frac{1}{2} F \delta$ | Exemple travaillé |
| Trouver le déplacement sous une force | $\delta = \int (M_{fz}/EI)\,(\partial M_{fz}/\partial F)\,dx + \dots$ | Exemple travaillé |
| Trouver un déplacement sans force | force fictive $Q$, puis $Q = 0$ | Exercices 2 et 4 |
| Trouver une rotation | couple fictif $\Gamma$, puis $\Gamma = 0$ | Exercice 2 |
| Calculer une réaction hyperstatique | $\partial U / \partial X = 0$ | Exercices 3 et 5 |
| Calculer l'effort dans un tirant | Ménabréa avec l'énergie du tirant $T^2 \ell/(2ES_t)$ | Exercice 6 |
| Contrôler un calcul d'énergie sur une console | $U = F^2 L^3/(6EI)$, puis $\delta = \partial U/\partial F$ et $U = F\,\delta/2$ | Exercice 1 |
| Déplacer le bout d'une pièce courbe | $ds = R\,d\theta$, $\delta = \int (M/EI)(\partial M/\partial F)\,R\,d\theta$ | Exercice 4 |
| Lever l'hyperstatisme d'un anneau fermé | symétrie, puis $\partial U/\partial M_0 = 0$ : $\lvert M \rvert_{\max} = F R/\pi$ | Exercice 5 |
| Flèche d'un bras coudé fléchi et tordu | $\delta = F(a^3 + b^3)/(3EI) + F b^2 a/(G I_0)$ | Exercice 7 |
| Savoir si l'on néglige le cisaillement | $\delta_T/\delta_M = 3EI/(GA_vL^2)$, petit si $L > 10\,h$ | Les formules |

# Ressources et liens

- [YouTube — théorème de Castigliano, calcul de déplacements, cours de RDM](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+Castigliano+rdm+d%C3%A9placement)
- [YouTube — théorème de Ménabréa, structure hyperstatique](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+M%C3%A9nabr%C3%A9a+hyperstatique)
- [YouTube — énergie de déformation d'une poutre, théorème de Clapeyron](https://www.youtube.com/results?search_query=%C3%A9nergie+de+d%C3%A9formation+poutre+th%C3%A9or%C3%A8me+de+Clapeyron)
- [Université de Toulon, F. Golay — Théorèmes de l'énergie en théorie des poutres (Maxwell-Betti, Castigliano, Ménabréa)](https://freddy.univ-tln.fr/Doc/rdm_fr/3_Energie_3.html)
- [Wikipedia (en) — Castigliano's method](https://en.wikipedia.org/wiki/Castigliano%27s_method)
- [STAD — caractéristiques des poutrelles IPE](https://www.stad.fr/en/sections-products-ranges-ipe)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
