---
id: Timmy-RDM-STB-PHYP-001
titre: Poutres hyperstatiques
niveau: avance
classe: BAC+3
tags: [but-gmp, R5.02, hyperstatisme, superposition, compatibilité des déplacements, poutre continue, encastrée-appuyée, tirant, tassement]
metiers: [Conception mécanique et calcul]
ordre: 3
resume: Une poutre hyperstatique a plus d'appuis que la statique ne sait en calculer. Ce cours apprend à compter ce qui manque, puis à écrire que l'appui en trop ne bouge pas. Il traite la poutre encastrée-appuyée, la poutre sur trois appuis et un bras soutenu par un tirant. Un appui de plus réduit le moment et la flèche, mais rend la poutre sensible aux tassements et à la chaleur.
---

> **Fil rouge 4 (stabilité, hyperstatisme et énergie)** · **Vient de** : [déformée et flèche](../fil-2-flexion/deformee-fleche.md), [efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md), [statique du solide et hyperstatisme](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) · **Sert à** : [Castigliano et Ménabréa](energie-castigliano-menabrea.md), [éléments finis de poutre](../fil-6-elements-finis/elements-finis-poutres.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.02 « Dimensionnement des structures », point « Étudier le comportement d'un problème hyperstatique et résoudre les actions de liaison »

**À la fin de ce cours, vous saurez :**

- dire si la statique suffit, en calculant le degré d'hyperstatisme (exercices 1 et 5) ;
- trouver une réaction en écrivant qu'un appui ne bouge pas (exercices 2, 3 et 7) ;
- trouver un moment sur appui en écrivant l'égalité des rotations (exercices 4 et 6) ;
- prévoir l'effet d'un tassement ou d'un échauffement (exercices 3 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Plus d'appuis que d'équations

Le cours de [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) l'a montré : une poutre plane isolée donne **trois équations** d'équilibre (deux de résultante, une de moment). Avec deux appuis, il y a trois inconnues de liaison : le principe fondamental de la statique (PFS) les donne toutes. La poutre est **isostatique**.

Ajoutez un troisième appui sous la poutre du pont roulant : quatre inconnues pour trois équations. La statique seule ne dit plus comment la charge se partage. La poutre est **hyperstatique**.

::: facile
Une poutre plane donne 3 équations.
2 appuis : 3 inconnues. On calcule tout.
3 appuis : 4 inconnues. Il manque 1 équation.
La poutre est **hyperstatique**.
:::

## La déformation donne l'équation qui manque

L'équation qui manque vient de la **déformation**. Un appui fixe impose un déplacement nul en son point : $y(C) = 0$. On enlève l'appui « en trop », on le remplace par sa réaction inconnue $R_C$, et on écrit que le point $C$ ne bouge pas.

Le cours sur la [déformée et la flèche](../fil-2-flexion/deformee-fleche.md) donne ce déplacement pour chaque cas de charge. Le **principe de superposition** les additionne. On obtient l'**équation de compatibilité**, qui fixe $R_C$.

```mermaid
flowchart TB
    A["Compter les inconnues :<br/>degré h"] --> B["Libérer h liaisons :<br/>poutre isostatique"]
    B --> C["Charges seules :<br/>déplacement y0"]
    B --> D["Inconnue seule :<br/>déplacement yX"]
    C --> E["Compatibilité :<br/>y0 + yX = 0"]
    D --> E
    E --> F["Inconnue, puis PFS :<br/>toutes les réactions"]
    F --> G["Diagrammes<br/>Ty et Mfz"]
```

> **À retenir** : une poutre hyperstatique de degré $h$ se résout en libérant $h$ liaisons. Chaque liaison libérée donne une **équation de compatibilité des déplacements**, écrite par **superposition** des flèches du formulaire.

::: facile
On enlève l'appui en trop.
On met sa force inconnue à la place.
On calcule le déplacement du point.
Il doit être nul : c'est l'équation qui manque.
:::

## Un appui de plus : gagner et perdre

L'appui ajouté soulage la poutre : le moment fléchissant maximal baisse, la flèche baisse beaucoup. On peut alors choisir un profilé plus léger.

Mais une poutre hyperstatique « sent » la position exacte de ses appuis. Si l'appui central s'enfonce d'un millimètre, ou si la poutre se dilate au soleil entre deux points fixes, les efforts changent. Une poutre isostatique, elle, s'adapte sans effort.

::: facile
Un appui de plus : moins de moment.
Un appui de plus : beaucoup moins de flèche.
Mais si un appui bouge, les forces changent.
La chaleur peut aussi créer des forces.
:::

# Les formules

## Le degré d'hyperstatisme

Le cours de [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) définit le degré d'hyperstatisme d'un montage plan. On note $r$ le nombre d'inconnues de liaison, $p$ le nombre de pièces et $m$ le nombre de mobilités :

$$h = r - 3\,p + m$$

::: demonstration Le degré d'hyperstatisme

**Données.** Un montage plan de $p$ pièces, avec $r$ inconnues de liaison et $m$ mobilités.

**On cherche.** Le nombre d'inconnues que la statique ne donne pas.

**Raisonnement.** Démonstration directe : on compte les équations utiles, puis on les retranche des inconnues.

:::: calcul Compter les équations qui servent
- [3] Chaque pièce isolée donne 3 équations d'équilibre dans le plan. Il y en a $3\,p$ en tout.
- [3] Une mobilité est un mouvement que les liaisons laissent libre. Aucune action de liaison ne s'y oppose. L'équation d'équilibre selon ce mouvement ne contient donc aucune inconnue.
- [4] Il reste $3\,p - m$ équations indépendantes qui portent sur les inconnues.
- [1] Le degré d'hyperstatisme est le nombre d'inconnues en trop :

  $$h = r - (3\,p - m) = r - 3\,p + m$$

::::

**Conclusion.** $h$ est un nombre entier, sans unité. Si $h = 0$, la statique suffit. Si $h > 0$, il manque $h$ équations.

**Source.** [Djibrilla Noma, *Dimensionnement des structures*, institut universitaire de technologie (IUT) Lyon 1, « Degré d'hyperstatisme », p. 91 et 92](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) pour la relation entre inconnues et équations ; le terme de mobilité est ajouté pour ce cours.

:::

**Ce que cela représente.**

- **Données.** La poutre du pont roulant, une seule pièce ($p = 1$), immobile ($m = 0$) ; articulation en $A$ (2 inconnues), appuis simples en $C$ et en $B$ (1 inconnue chacun).
- **Méthode.** On compte $r = 2 + 1 + 1 = 4$, puis $h = r - 3\,p + m = 4 - 3 + 0$.
- **Résultat.** $h = 1$ : la poutre est hyperstatique de degré 1.
- **Interprétation.** Il faut **une** équation de plus que le PFS, donc une équation de compatibilité.

![Degré d'hyperstatisme de quatre poutres planes : 1. articulation et appui simple, r = 3, h = 0 ; 2. encastrement et appui simple, r = 4, h = 1 ; 3. articulation et deux appuis simples, r = 4, h = 1 ; 4. deux encastrements, r = 6, h = 3](img/hyp2-degre.svg)

**Sur le schéma.**

- **Panneau 1.** La poutre sur deux appuis : $h = 0$, tout se calcule par le PFS.
- **Panneaux 2 et 3.** Un appui de plus qu'il n'en faut : $h = 1$. Ce sont les deux cas de ce cours.
- **Panneau 4.** Deux encastrements : 6 inconnues, $h = 3$.
- **Interprétation.** Un encastrement compte 3 inconnues (deux forces, un moment), une articulation 2, un appui simple 1.

## Superposition et équation de compatibilité

On choisit une liaison « en trop », la **liaison surabondante**, et on la supprime : il reste une **poutre isostatique associée**. On remplace la liaison par son action inconnue, l'**inconnue hyperstatique** $X$ (une réaction ou un moment).

L'équation de la déformée est linéaire. Au point $C$ de la liaison supprimée, le déplacement est donc une somme : celui des charges seules, $y_0(C)$, et celui de $X$ seule, $y_X(C)$. L'appui impose :

$$y_0(C) + y_X(C) = 0$$

::: demonstration Superposition et équation de compatibilité

**Données.** Une poutre de rigidité $E\,I$, dans le domaine élastique et en petits déplacements. On libère la liaison en $C$.

**On cherche.** Le déplacement de $C$ sous les charges et l'inconnue $X$ réunies.

**Raisonnement.** Démonstration directe : on additionne les équations de la déformée des deux cas de charge.

:::: calcul Addition de deux déformées
- [3] Le moment fléchissant vient des équations d'équilibre, qui sont linéaires. Sous les deux chargements réunis, $M = M_0 + M_X$.
- [3] Chaque déformée vérifie sa propre équation :

  $$E\,I\,y_0'' = M_0 \qquad E\,I\,y_X'' = M_X$$

- [4] On additionne. La dérivée seconde d'une somme est la somme des dérivées secondes :

  $$E\,I\,(y_0 + y_X)'' = M_0 + M_X$$

- [4] Les deux déformées sont nulles aux appuis conservés, donc leur somme aussi. La somme $y_0 + y_X$ est la déformée réelle.
- [3] $y_X$ est proportionnelle à $X$. On note $c$ le déplacement de $C$ pour $X = 1$, non nul car la liaison libérée peut bouger :

  $$y_0(C) + c\,X = 0$$

- [1] Résultat :

  $$y_0(C) + y_X(C) = 0 \qquad X = -\frac{y_0(C)}{c}$$

::::

**Conclusion.** L'équation a une seule solution, en newtons si $X$ est une force. Avec $h$ liaisons libérées, on obtient $h$ équations de ce type.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Poutres constituant un système hyperstatique », p. 51 et 52](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la condition de déplacement nul ; la linéarité est démontrée pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Poutre de 6 m sur trois appuis, $q = 0{,}5$ N/mm, IPE 220 : $E\,I = 210\,000 \times 2{,}772 \times 10^{7} = 5{,}821 \times 10^{12}$ N·mm². On supprime l'appui central $C$.
- **Méthode.** Charges seules, poutre $AB$ : $y_0(C) = -5\,q\,L^4/(384\,E\,I)$. Inconnue $X = R_C$ seule, vers le haut : $y_X(C) = R_C\,L^3/(48\,E\,I)$.
- **Résultat.** $|y_0(C)| = 5\,q\,L^4/(384\,E\,I) \approx 1{,}449$ mm : la réaction doit faire remonter $C$ de 1,449 mm.
- **Interprétation.** Le reste est une équation du premier degré, que l'on résout à la main.

![Superposition sur la poutre de 6 m sur trois appuis (IPE 220, q = 0,5 kN/m), déformées exactes à la même échelle exagérée : 1. poutre réelle ; 2. poutre AB sous q seule, C descend de 1,449 mm ; 3. poutre AB sous RC = 5 q L/8 seule, C remonte de 1,449 mm](img/hyp2-superposition.svg)

**Sur le schéma.**

- **Ligne 2.** Sans appui central, la charge $q$ fait descendre $C$ de 1,449 mm : flèche rouge, sens réel.
- **Ligne 3.** La réaction $R_C$, seule et vers le haut, fait remonter $C$ de la même valeur.
- **Ligne 1.** La somme des deux déformées : $C$ ne bouge pas, et la poutre réelle reste presque droite à cette échelle.
- **Interprétation.** La poutre réelle est la **somme** de deux poutres isostatiques que l'on sait calculer.

## La poutre encastrée-appuyée

Une poutre encastrée en $A$ ($x = 0$) et en appui simple en $B$ ($x = L$) porte une charge uniforme $q$ vers le bas. On supprime l'appui $B$ : il reste une console. L'appui impose $y(B) = 0$, et l'on trouve la réaction de l'appui :

$$R_B = \frac{3\,q\,L}{8}$$

::: demonstration La poutre encastrée-appuyée

**Données.** Une poutre de longueur $L$ et de rigidité $E\,I$, encastrée en $A$, en appui simple en $B$, sous une charge uniforme $q$.

**On cherche.** $R_B$, puis $R_A$ et le moment fléchissant à l'encastrement.

**Raisonnement.** Démonstration directe : on supprime l'appui $B$, on superpose deux consoles, puis on écrit que $B$ ne bouge pas.

:::: calcul Réaction de l'appui d'une poutre encastrée-appuyée
- [3] Console sous $q$ seule (formulaire du cours sur la [déformée](../fil-2-flexion/deformee-fleche.md)), le bout descend :

  $$y_0(B) = -\frac{q\,L^4}{8\,E\,I}$$

- [3] Console sous la réaction $R_B$ seule, vers le haut, appliquée au bout : le bout monte.

  $$y_R(B) = \frac{R_B\,L^3}{3\,E\,I}$$

- [4] L'appui $B$ ne bouge pas : $y_0(B) + y_R(B) = 0$. On multiplie par $E\,I$, non nul :

  $$\frac{R_B\,L^3}{3} - \frac{q\,L^4}{8} = 0$$

- [4] On ajoute $q\,L^4/8$ aux deux membres, puis on multiplie par 3 :

  $$R_B\,L^3 = \frac{3\,q\,L^4}{8}$$

- [4] On divise par $L^3$, non nul.
- [3] Le PFS en résultante, puis en moment en $A$, donne l'encastrement :

  $$R_A = q\,L - R_B \qquad M_A = \frac{q\,L^2}{2} - R_B\,L$$

- [4] On remplace $R_B$ : $R_A = 5\,q\,L/8$ et $M_A = q\,L^2/8$. Le moment fléchissant en $A$ est l'opposé de $M_A$.
- [1] Résultat :

  $$R_B = \frac{3\,q\,L}{8} \qquad R_A = \frac{5\,q\,L}{8} \qquad M_{fz}(0) = -\frac{q\,L^2}{8}$$

::::

**Conclusion.** L'appui porte les trois huitièmes de la charge, en newtons si $q$ est en N/mm et $L$ en mm.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Application aux systèmes hyperstatiques », p. 63](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : même poutre, même réaction, trouvée par l'énergie.

:::

**Ce que cela représente.**

- **Données.** Passerelle d'atelier, IPE 180, $L = 4$ m, $q = 3$ kN/m, maintenant encastrée en $A$.
- **Méthode.** $R_B = 3\,q\,L/8 = 3 \times 3 \times 4 / 8$ et $R_A = 5\,q\,L/8 = 5 \times 3 \times 4 / 8$.
- **Résultat.** $R_B = 4{,}5$ kN et $R_A = 7{,}5$ kN, pour une charge totale de 12 kN.
- **Interprétation.** L'encastrement, plus raide, prend la plus grosse part de la charge : 62,5 %.

## La poutre sur trois appuis : réaction centrale 5qL/8

Une poutre de longueur totale $L$ repose sur une articulation en $A$ ($x = 0$), un appui simple en $C$ au milieu ($x = L/2$) et un appui simple en $B$ ($x = L$). Ses deux travées ont la même longueur, $L/2$. Elle porte une charge uniforme $q$. La réaction de l'appui central vaut :

$$R_C = \frac{5\,q\,L}{8}$$

::: demonstration La poutre sur trois appuis

**Données.** Poutre de longueur $L$, rigidité $E\,I$ constante, appuis en $A$, $C$ ($x = L/2$) et $B$ ; charge uniforme $q$ vers le bas ; formulaire de la déformée pour la poutre sur deux appuis.

**On cherche.** $R_C$, puis $R_A$ et $R_B$.

**Raisonnement.** Démonstration directe : on supprime l'appui $C$, on superpose la flèche de $q$ et celle de $R_C$ sur la poutre $AB$, puis on écrit l'équation de compatibilité $y(C) = 0$.

**Étape 1, le degré.** $r = 2 + 1 + 1 = 4$ et $h = 4 - 3 = 1$ : une inconnue hyperstatique, $X = R_C$.

**Étape 2, la compatibilité.**

:::: calcul Réaction de l'appui central
- [3] Poutre isostatique $AB$ sous $q$ seule : la flèche au milieu est celle du formulaire, vers le bas.

  $$y_0\left(\frac{L}{2}\right) = -\frac{5\,q\,L^4}{384\,E\,I}$$

- [3] Poutre $AB$ sous $R_C$ seule, force ponctuelle au milieu vers le haut : la flèche du formulaire, $F\,L^3/(48\,E\,I)$, change de signe.

  $$y_R\left(\frac{L}{2}\right) = \frac{R_C\,L^3}{48\,E\,I}$$

- [4] Principe de superposition, valable car l'équation $E\,I\,y'' = M_{fz}$ est linéaire : le déplacement réel en $C$ est la somme des deux.
- [3] L'appui $C$ ne bouge pas, d'où l'équation de compatibilité :

  $$\frac{R_C\,L^3}{48\,E\,I} - \frac{5\,q\,L^4}{384\,E\,I} = 0$$

- [4] On multiplie par $48\,E\,I$, non nul, et on simplifie $48/384 = 1/8$ :

  $$R_C\,L^3 = \frac{5\,q\,L^4}{8}$$

- [4] On divise par $L^3$, non nul : $R_C = 5\,q\,L/8$.
- [3] Par symétrie, $R_A = R_B$ ; le PFS en résultante donne $R_A + R_B + R_C = q\,L$.
- [4] Donc $2\,R_A = q\,L - 5\,q\,L/8 = 3\,q\,L/8$, puis on divise par 2.
- [1] Résultat :

  $$R_C = \frac{5\,q\,L}{8} \qquad R_A = R_B = \frac{3\,q\,L}{16}$$

::::

**Conclusion.** L'appui central porte $5/8$ de la charge totale $q\,L$ ; chaque appui d'extrémité en porte $3/16$. Les réactions sont en newtons si $q$ est en N/mm et $L$ en mm.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Poutres constituant un système hyperstatique », p. 51 et 52](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la méthode ; le cas de trois appuis est traité pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Poutre du pont roulant, $q = 0{,}5$ kN/m, $L = 6$ m, charge totale $q\,L = 3$ kN.
- **Méthode.** $R_C = 5\,q\,L/8 = 5 \times 3/8$ ; $R_A = R_B = 3\,q\,L/16 = 3 \times 3/16$.
- **Résultat.** $R_C = 1{,}875$ kN, $R_A = R_B = 0{,}5625$ kN ; la somme fait bien 3 kN.
- **Interprétation.** Sans appui central, chaque appui porterait 1,5 kN. L'appui du milieu porte plus de la moitié de la charge : $5/8 = 62{,}5$ %.

## Les diagrammes exacts de la poutre sur trois appuis

Les réactions connues, le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) se calcule comme pour une poutre isostatique. Par la gauche, sur la travée $AC$ ($0 \le x \le L/2$) :

$$T_y(x) = q\,x - \frac{3\,q\,L}{16} \qquad M_{fz}(x) = \frac{3\,q\,L\,x}{16} - \frac{q\,x^2}{2}$$

::: demonstration Les moments de la poutre sur trois appuis

**Données.** La poutre précédente, avec $R_A = 3\,q\,L/16$.

**On cherche.** Le moment le plus grand dans une travée, puis le moment sur l'appui central.

**Raisonnement.** Démonstration directe : on écrit le torseur de cohésion par la gauche, puis on étudie le signe de la dérivée.

:::: calcul Moment maximal en travée et moment sur l'appui central
- [3] Par la gauche, la partie I porte $R_A = 3\,q\,L/16$ vers le haut et $q\,x$ vers le bas. $T_y$ est l'opposé de leur résultante, et $M_{fz}$ la somme de leurs moments :

  $$T_y(x) = q\,x - \frac{3\,q\,L}{16} \qquad M_{fz}(x) = \frac{3\,q\,L\,x}{16} - \frac{q\,x^2}{2}$$

- [4] La dérivée de $M_{fz}$ vaut $3\,q\,L/16 - q\,x$, l'opposé de $T_y$. Elle passe du signe $+$ au signe $-$ en $x_0 = 3\,L/16$ : le maximum est là.
- [4] On remplace $x$ par $x_0$ :

  $$M_{fz}(x_0) = \frac{9\,q\,L^2}{256} - \frac{9\,q\,L^2}{512} = \frac{9\,q\,L^2}{512}$$

- [4] On remplace $x$ par $L/2$, sur l'appui :

  $$M_{fz}\left(\frac{L}{2}\right) = \frac{3\,q\,L^2}{32} - \frac{4\,q\,L^2}{32} = -\frac{q\,L^2}{32}$$

- [1] Résultat :

  $$M_{fz,\max} = \frac{9\,q\,L^2}{512} \text{ en } x = \frac{3\,L}{16} \qquad M_{fz}\left(\frac{L}{2}\right) = -\frac{q\,L^2}{32}$$

::::

**Conclusion.** Les moments sont en N·mm. Le plus grand, en valeur absolue, est sur l'appui, car $1/32$ dépasse $9/512$.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Poutres constituant un système hyperstatique », p. 51 et 52](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la méthode ; le calcul des moments est mené pour ce cours.

:::

**Ce que cela représente.**

- **Données.** $q = 0{,}5$ kN/m, $L = 6$ m ; poutre isostatique de même portée : $M_{fz,\max} = q\,L^2/8$.
- **Méthode.** Sur l'appui, $|M_{fz}| = q\,L^2/32 = 0{,}5 \times 36/32$ ; en travée, $9\,q\,L^2/512 = 9 \times 0{,}5 \times 36/512$ ; isostatique : $0{,}5 \times 36/8$.
- **Résultat.** $0{,}5625$ kN·m sur l'appui, $0{,}3164$ kN·m en travée ($x = 1{,}125$ m), contre $2{,}25$ kN·m sans appui central.
- **Interprétation.** Le plus grand moment, en valeur absolue, est **sur l'appui central**, et il est 4 fois plus petit que celui de la poutre isostatique.

![Poutre de 6 m sur trois appuis sous q = 0,5 kN/m, diagrammes exacts : Ty de −0,5625 à 0,9375 kN, saut de 1,875 kN sur C, puis de −0,9375 à 0,5625 kN ; Mfz maximum 0,3164 kN·m en x = 1,125 m et −0,5625 kN·m sur C ; en tirets gris, la poutre isostatique, 2,25 kN·m](img/hyp2-diagrammes-q.svg)

**Sur le graphe.**

- **Effort tranchant.** $T_y$ est affine dans chaque travée ; il saute de $R_C = 1{,}875$ kN sur l'appui central, de $0{,}9375$ à $-0{,}9375$ kN.
- **Moment, courbe orange.** Deux arcs de parabole : positif en travée (0,3164 kN·m), négatif sur l'appui (−0,5625 kN·m). La poutre « sourit » en travée et fait le dos rond sur $C$.
- **Tirets gris.** La poutre sur deux appuis monte à 2,25 kN·m.
- **Interprétation.** Sur l'appui central, $M_{fz} < 0$ : les fibres du **haut** sont tendues. Pour une poutre en béton armé, les aciers y vont en haut.

## Choisir un moment comme inconnue hyperstatique

On peut aussi couper la poutre sur l'appui $C$ par une **rotule** : il reste deux poutres isostatiques $AC$ et $CB$, de portée $\ell = L/2$. L'inconnue devient le moment sur l'appui, de valeur absolue $X$ (le moment fléchissant y vaut $-X$). Une poutre sur deux appuis chargée par ce moment à son bout tourne, à ce bout, de :

$$\theta = \frac{X\,\ell}{3\,E\,I}$$

::: demonstration Les rotations sous un moment de bout

**Données.** Une poutre sur deux appuis, de portée $\ell$ et de rigidité $E\,I$, qui reçoit un moment d'intensité $X$ à un bout.

**On cherche.** Les rotations aux deux bouts et le déplacement du milieu.

**Raisonnement.** Démonstration directe : on intègre deux fois l'équation de la déformée, puis on impose les deux appuis.

:::: calcul Poutre sur deux appuis chargée par un moment à un bout
- [3] Travée $AC$, appuis en $x = 0$ et $x = \ell$, moment $-X$ en $x = \ell$ seulement. Par la gauche, le moment est affine et nul en $A$ :

  $$E\,I\,y''(x) = -\frac{X\,x}{\ell}$$

- [3] On intègre deux fois. L'appui $A$ impose $y(0) = 0$, donc la seconde constante est nulle :

  $$E\,I\,y'(x) = -\frac{X\,x^2}{2\,\ell} + C_1 \qquad E\,I\,y(x) = -\frac{X\,x^3}{6\,\ell} + C_1\,x$$

- [4] Appui en $C$ : $y(\ell) = 0$, donc $C_1 = X\,\ell/6$.
- [4] Rotation en $C$ : $E\,I\,y'(\ell) = -X\,\ell/2 + X\,\ell/6 = -X\,\ell/3$.
- [4] Rotation en $A$, à l'autre bout : $E\,I\,y'(0) = C_1 = X\,\ell/6$, moitié moins.
- [4] Milieu de la travée : $E\,I\,y(\ell/2) = -X\,\ell^2/48 + X\,\ell^2/12 = X\,\ell^2/16$, vers le haut.
- [1] Résultat :

  $$|y'(\ell)| = \frac{X\,\ell}{3\,E\,I} \qquad y'(0) = \frac{X\,\ell}{6\,E\,I} \qquad y\left(\frac{\ell}{2}\right) = \frac{X\,\ell^2}{16\,E\,I}$$

::::

**Conclusion.** Les rotations sont en radians et le déplacement en mm, avec $X$ en N·mm, $\ell$ en mm et $E\,I$ en N·mm².

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Poutres constituant un système hyperstatique », p. 52](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la double intégration avec conditions aux appuis ; ce cas de charge est traité pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Deux travées de portée $\ell$ sous $q$ ; formulaire de la déformée : rotation à l'appui $q\,\ell^3/(24\,E\,I)$.
- **Méthode.** Sur la rotule, les deux travées tournent en sens contraires : l'angle entre leurs tangentes vaut $2 \times q\,\ell^3/(24\,E\,I)$. Le moment $X$ le referme : $2\,X\,\ell/(3\,E\,I) = q\,\ell^3/(12\,E\,I)$.
- **Résultat.** $X = q\,\ell^2/8$. Avec $\ell = L/2$ : $X = q\,L^2/32$, la valeur trouvée par la réaction.
- **Interprétation.** Les deux choix d'inconnue donnent le même résultat. Le moment sur appui est plus commode quand la poutre a plusieurs travées : c'est la base du théorème des trois moments.

## Tassement d'appui et dilatation

Si l'appui central s'enfonce d'un **tassement** $\delta$ (en mm), la compatibilité devient $y(C) = -\delta$ au lieu de 0. Pour la poutre sur trois appuis sous $q$ :

$$R_C = \frac{5\,q\,L}{8} - \frac{48\,E\,I\,\delta}{L^3}$$

::: demonstration L'effet d'un tassement d'appui

**Données.** La poutre sur trois appuis sous $q$ ; l'appui central s'enfonce de $\delta$.

**On cherche.** $R_C$ en fonction de $\delta$.

**Raisonnement.** Démonstration directe : on reprend la superposition sur la poutre $AB$, avec un déplacement imposé non nul.

:::: calcul Compatibilité avec un appui qui s'enfonce
- [3] Le point $C$ de la poutre suit l'appui :

  $$\frac{R_C\,L^3}{48\,E\,I} - \frac{5\,q\,L^4}{384\,E\,I} = -\delta$$

- [4] On multiplie par $48\,E\,I/L^3$, non nul, puis on isole $R_C$. Le terme de charge devient $5\,q\,L/8$.
- [1] Résultat :

  $$R_C = \frac{5\,q\,L}{8} - \frac{48\,E\,I\,\delta}{L^3}$$

::::

**Conclusion.** $R_C$, en newtons, baisse proportionnellement à $\delta$. La formule vaut tant que $R_C$ reste positive, car un appui simple ne retient pas la poutre.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Poutres constituant un système hyperstatique », p. 51 et 52](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la condition de déplacement ; le tassement est ajouté pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Poutre du pont roulant, IPE 220, $E\,I = 5{,}821 \times 10^{12}$ N·mm², $L = 6\,000$ mm, $q = 0{,}5$ N/mm.
- **Méthode.** La compatibilité s'écrit $R_C\,L^3/(48\,E\,I) - 5\,q\,L^4/(384\,E\,I) = -\delta$ ; on isole $R_C$. Raideur de l'appui central : $48\,E\,I/L^3 = 48 \times 5{,}821 \times 10^{12}/(2{,}16 \times 10^{11})$.
- **Résultat.** $48\,E\,I/L^3 \approx 1\,294$ N/mm : chaque millimètre de tassement retire 1,294 kN à $R_C$, qui ne vaut que 1,875 kN.
- **Interprétation.** Un tassement de 1,449 mm suffit à annuler $R_C$ : l'appui central ne sert plus à rien. Une poutre hyperstatique est **sensible** à la position de ses appuis.

Une poutre bloquée entre deux points fixes ne peut pas se dilater. Si sa température monte de $\Delta T$, l'allongement libre $\alpha\,\Delta T\,L$ est empêché ; la loi de Hooke donne une contrainte de compression :

$$\sigma = -E\,\alpha\,\Delta T$$

::: demonstration La contrainte d'une dilatation bloquée

**Données.** Une barre de longueur $L$ et de section $S$, bloquée aux deux bouts ; coefficient de dilatation $\alpha$ ; échauffement $\Delta T$.

**On cherche.** La contrainte normale.

**Raisonnement.** Démonstration directe : la longueur totale ne change pas, donc deux allongements s'annulent.

:::: calcul Dilatation empêchée
- [3] On additionne la dilatation libre et l'allongement élastique sous l'effort normal $N$ :

  $$\alpha\,\Delta T\,L + \frac{N\,L}{E\,S} = 0$$

- [4] On divise par $L$ et on multiplie par $E$, non nuls.
- [1] Résultat :

  $$\sigma = \frac{N}{S} = -E\,\alpha\,\Delta T$$

::::

**Conclusion.** La contrainte, en MPa, est une compression si la barre chauffe. Elle ne dépend ni de la longueur ni de la section.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Traction ou compression », p. 36 et 37](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour l'allongement élastique ; la dilatation est ajoutée pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Acier : $\alpha = 12 \times 10^{-6}$ par kelvin (valeur de l'Eurocode 3, clause `3.2.6`) ; $E = 210\,000$ MPa ; échauffement $\Delta T = 30$ K, un atelier en été.
- **Méthode.** $\sigma = -E\,\alpha\,\Delta T = -210\,000 \times 12 \times 10^{-6} \times 30$.
- **Résultat.** $\sigma \approx -75{,}6$ MPa, quelle que soit la longueur de la poutre.
- **Interprétation.** C'est presque toute la résistance pratique d'un S235 avec $s = 3$ (78,3 MPa). Une poutre isostatique, avec un appui glissant, se dilaterait librement sans contrainte.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $h$ | degré d'hyperstatisme | poutre sur trois appuis : $h = 1$ |
| $r$ | nombre d'inconnues de liaison | encastrement 3, articulation 2, appui simple 1 |
| $X$ | inconnue hyperstatique (N ou N·mm) | $R_C = 1{,}875$ kN ; moment sur appui $X = 3{,}375$ kN·m (exercice 6) |
| $y_0$, $y_X$ | déplacements dus aux charges seules et à $X$ seule (mm) | $\pm 1{,}449$ mm en $C$ |
| $R_C$ | réaction de l'appui central (N) | $5\,q\,L/8 = 1{,}875$ kN |
| $\delta$ | tassement d'un appui (mm) | 1,449 mm annule $R_C$ |
| $\alpha$ | coefficient de dilatation thermique (K⁻¹) | acier : $12 \times 10^{-6}$ K⁻¹ |
| $E\,I$ | rigidité de flexion (N·mm²) | IPE 220 : $5{,}821 \times 10^{12}$ N·mm² |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique du solide :<br/>degré h"] --> H["Poutres<br/>hyperstatiques"]
    D["Déformée et flèche :<br/>formulaire"] --> H
    T["Efforts tranchants,<br/>moments fléchissants"] --> H
    H --> C["Castigliano<br/>et Ménabréa"]
    H --> EF["Éléments finis<br/>de poutre"]
```

Ce cours réunit trois outils. La [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) compte les inconnues et donne $h$. La [déformée et la flèche](../fil-2-flexion/deformee-fleche.md) fournit le formulaire et le principe de superposition. Les [efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) tracent les diagrammes, une fois les réactions connues.

La suite généralise la méthode. Le théorème de [Ménabréa](energie-castigliano-menabrea.md) trouve l'inconnue hyperstatique par l'énergie, sans formulaire, même pour un portique. Les [éléments finis de poutre](../fil-6-elements-finis/elements-finis-poutres.md) écrivent toutes les compatibilités à la fois, sous forme d'un système linéaire.

# Exemple travaillé

**Le bras de la potence (IPE 180, $L = 2$ m, encastré en $A$) porte le palan en $B$, $F = 4\,905$ N. Un tirant rond en S235, de 16 mm de diamètre, le soulage : il est articulé en $B$ et en $D$, sur une rehausse du poteau, 1 m au-dessus de $A$.**

**Trouver la tension du tirant, la flèche et le moment d'encastrement, et comparer au bras seul.**

![Bras de la potence soutenu par un tirant, à l'échelle : bras IPE 180 de 2 m encastré en A, palan en B, F = 4 905 N ; tirant rond de 16 mm de D, 1 m au-dessus de A, à B, incliné de α sur l'horizontale ; tension T sur le bras, de B vers D](img/hyp2-tirant.svg)

**Étape 1, le degré.** Deux pièces : le bras, encastré (3 inconnues), et le tirant, articulé à ses deux bouts (2 inconnues en $D$, 2 en $B$). On compte $r = 3 + 2 + 2 = 7$, avec $p = 2$ et $m = 0$ :

$$h = r - 3\,p + m = 7 - 6 + 0 = 1$$

L'inconnue hyperstatique est la tension $T$ du tirant, comptée positive en traction.

**Étape 2, la géométrie.** Longueur et inclinaison du tirant, par le théorème de Pythagore dans le triangle $ADB$ :

$$L_t = \sqrt{1\,000^2 + 2\,000^2} \approx 2\,236 \text{ mm} \qquad \sin\alpha = \frac{1\,000}{2\,236} \approx 0{,}4472 \qquad \cos\alpha = \frac{2\,000}{2\,236} \approx 0{,}8944$$

Section du tirant : $S_t = \pi \times 16^2/4 \approx 201{,}1$ mm². Section du bras (catalogue IPE 180) : $S = 2\,395$ mm².

**Étape 3, les hypothèses du modèle.** On les écrit avant de calculer, car le résultat en dépend.

- **Poteau.** Il est supposé rigide : $A$ et $D$ ne bougent pas.
- **Bras.** Il **fléchit** (équation de la déformée, sans l'effet de l'effort tranchant) et il **se raccourcit**, comprimé par la composante horizontale $T\cos\alpha$ du tirant.
- **Tirant.** Il **s'allonge** sous $T$ (loi de Hooke) ; articulé à ses deux bouts, il ne porte que cet effort normal.
- **Attache en $B$.** Elle est sur la ligne moyenne du bras : $T\cos\alpha$ ne crée pas de moment.
- **Déplacements.** Ils sont petits : on écrit la géométrie sur la position initiale.

**Étape 4, la compatibilité.** On coupe le tirant. Le bout $B$ du bras descend sous $F$, remonte sous la composante verticale $T\sin\alpha$, et recule vers $A$ sous la compression $T\cos\alpha$. Le tirant doit suivre $B$ : son allongement est la projection du déplacement de $B$ sur sa direction.

:::: calcul Tension du tirant
- [3] Trois souplesses, en mm/N : la console chargée en bout (formulaire de la [déformée](../fil-2-flexion/deformee-fleche.md)), le tirant et le bras en compression (loi de Hooke $\Delta L = N\,L/(E\,S)$) :

  $$c_b = \frac{L^3}{3\,E\,I} \qquad c_t = \frac{L_t}{E\,S_t} \qquad c_a = \frac{L}{E\,S}$$

- [3] Descente de $B$, par superposition des deux charges verticales sur la console :

  $$v = c_b\,(F - T\,\sin\alpha)$$

- [3] Recul de $B$ vers $A$, raccourcissement du bras comprimé par $N = T\,\cos\alpha$ :

  $$u = c_a\,T\,\cos\alpha$$

- [4] La direction du tirant, de $D$ vers $B$, a pour vecteur unitaire $(\cos\alpha\,;\,-\sin\alpha)$, et le déplacement de $B$ vaut $(-u\,;\,-v)$. Leur produit scalaire donne l'allongement :

  $$\Delta L_t = -u\,\cos\alpha + v\,\sin\alpha$$

- [3] Loi de Hooke dans le tirant, $\Delta L_t = c_t\,T$. L'équation de compatibilité s'écrit :

  $$c_t\,T = c_b\,\sin\alpha\,(F - T\,\sin\alpha) - c_a\,\cos^2\alpha\;T$$

- [4] On développe le membre de droite, puis on ajoute $c_b\,\sin^2\alpha\;T + c_a\,\cos^2\alpha\;T$ aux deux membres :

  $$T\,\left(c_t + c_b\,\sin^2\alpha + c_a\,\cos^2\alpha\right) = F\,c_b\,\sin\alpha$$

- [4] La parenthèse est une somme de termes positifs, donc non nulle : on divise par elle.

  $$T = \frac{F\,c_b\,\sin\alpha}{c_t + c_b\,\sin^2\alpha + c_a\,\cos^2\alpha}$$

- [2] Avec $E\,I = 210\,000 \times 1\,317 \times 10^{4} \approx 2{,}766 \times 10^{12}$ N·mm², $c_b = 2\,000^3/(3\,E\,I) \approx 9{,}642 \times 10^{-4}$ mm/N.
- [2] $c_t = 2\,236/(210\,000 \times 201{,}1) \approx 5{,}296 \times 10^{-5}$ mm/N et $c_a = 2\,000/(210\,000 \times 2\,395) \approx 3{,}977 \times 10^{-6}$ mm/N.
- [2] Dénominateur, avec $\sin^2\alpha = 0{,}2$ et $\cos^2\alpha = 0{,}8$ : $2{,}490 \times 10^{-4}$ mm/N. Numérateur : $4\,905 \times 9{,}642 \times 10^{-4} \times 0{,}4472 \approx 2{,}115$ mm.
- [1] Résultat :

  $$T \approx \frac{2{,}115}{2{,}490 \times 10^{-4}} \approx 8\,495 \text{ N}$$

::::

**Ce que cela représente.**

- **Données.** Trois souplesses : flexion du bras $c_b\,\sin^2\alpha \approx 1{,}928 \times 10^{-4}$, allongement du tirant $c_t \approx 5{,}30 \times 10^{-5}$, compression du bras $c_a\,\cos^2\alpha \approx 3{,}2 \times 10^{-6}$ mm/N.
- **Méthode.** Sans la compression du bras ($c_a = 0$, bras inextensible), le même calcul donne $T_0 = F\,c_b\,\sin\alpha/(c_t + c_b\,\sin^2\alpha) \approx 8\,605$ N.
- **Résultat.** L'écart vaut $(8\,605 - 8\,495)/8\,495 \approx 1{,}3$ % : la compression du bras ne pèse presque rien.
- **Interprétation.** Le cours [Castigliano et Ménabréa](energie-castigliano-menabrea.md) met les mêmes trois énergies dans $U$ et trouve aussi $T \approx 8\,495$ N.

**Étape 5, ce que porte le bras.** Composante verticale du tirant : $V = T\,\sin\alpha \approx 8\,495 \times 0{,}4472 \approx 3\,799$ N. Le bras ne fléchit plus que sous $F - V \approx 1\,106$ N :

$$f = c_b\,(F - V) \approx 9{,}642 \times 10^{-4} \times 1\,106 \approx 1{,}07 \text{ mm}$$

Moment d'encastrement, en valeur absolue :

$$|M_{fz}(0)| = (F - V)\,L \approx 1\,106 \times 2\,000 \approx 2{,}21 \times 10^{6} \text{ N·mm}$$

**Étape 6, vérifier le tirant et le bras.** Le tirant est tendu : $\sigma_t = T/S_t \approx 8\,495/201{,}1 \approx 42{,}2$ MPa, sous $R_{pe} = 235/3 \approx 78{,}3$ MPa. La composante horizontale $T\,\cos\alpha \approx 7\,598$ N comprime le bras : $7\,598/2\,395 \approx 3{,}2$ MPa, faible devant la contrainte de flexion, mais à vérifier en [flexion composée](../fil-3-composees/flexion-traction-deviee.md) et au [flambement](flambement.md).

```python run
import math

YOUNG = 210_000.0             # MPa
EI = YOUNG * 1317e4           # N·mm², IPE 180
AREA_ARM = 2395.0             # mm², IPE 180
LOAD = 4905.0                 # N
ARM = 2000.0                  # mm
RISE = 1000.0                 # mm, D above A
TIE_DIAMETER = 16.0           # mm
TIE = math.hypot(RISE, ARM)   # mm
AREA_TIE = math.pi * TIE_DIAMETER**2 / 4    # mm²
SIN_A, COS_A = RISE / TIE, ARM / TIE


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


c_b = ARM**3 / (3 * EI)
c_t = TIE / (YOUNG * AREA_TIE)
c_a = ARM / (YOUNG * AREA_ARM)
tension = LOAD * c_b * SIN_A / (c_t + c_b * SIN_A**2 + c_a * COS_A**2)
tension_rigid_arm = LOAD * c_b * SIN_A / (c_t + c_b * SIN_A**2)
vertical = tension * SIN_A
arm_load = LOAD - vertical    # N, what the arm still carries
print(f"T = {fr(tension, 0)} N"
      f" (bras inextensible : {fr(tension_rigid_arm, 0)} N)")
print(f"F - V = {fr(arm_load, 0)} N, flèche = {fr(c_b * arm_load)} mm"
      f" (bras seul : {fr(c_b * LOAD)} mm)".replace("F - V", "F − V"))
print(f"|Mfz(0)| = {fr(arm_load * ARM / 1e6)} kN·m")
print(f"σ tirant = {fr(tension / AREA_TIE, 1)} MPa,"
      f" compression du bras = {fr(tension * COS_A / AREA_ARM, 1)} MPa")
```

![Déformées exactes du bras (IPE 180, L = 2 m, F = 4 905 N) : sans tirant, −4,73 mm au bout ; avec tirant, le bras ne porte plus que F − V = 1 106 N, −1,07 mm au bout ; échelle verticale exagérée](img/hyp2-graphe-ex.svg)

**Sur le graphe.**

- **Courbe rouge.** Le bras seul : $y(L) = -4{,}73$ mm.
- **Courbe bleue.** Avec le tirant : même forme cubique, réduite dans le rapport $(F - V)/F \approx 0{,}225$ ; $y(L) = -1{,}07$ mm.
- **Interprétation.** Vu de $B$, le tirant (avec le raccourcissement du bras) est un ressort vertical de raideur 3 563 N/mm, contre 1 037 N/mm pour le bras. Il prend 77 % de la charge.

**Étape 7, interpréter.** Le tirant divise la flèche et le moment d'encastrement par 4,4 : de 4,73 à 1,07 mm, de 9,81 à 2,21 kN·m. En contrepartie, la rehausse du poteau reçoit la traction du tirant. Le résultat dépend aussi du serrage : un tirant monté trop court précontraint le bras.

# Pièges classiques

> **Piège classique** : chercher toutes les réactions avec la statique seule. **Copie fautive :** « trois appuis, donc $R_A = R_B = R_C = q\,L/3$ ». **Diagnostic :** le PFS a une infinité de solutions, et rien ne dit que les parts sont égales. **Correction :** on calcule $h$. Ici $h = 1$ : l'équation $y(C) = 0$ donne $R_C = 5\,q\,L/8$.

> **Piège n°2** : oublier le moment sur l'appui. **Copie fautive :** « exercice 1 : le plus grand moment est en travée, 0,084 kN·m ». **Diagnostic :** le maximum positif n'est pas la plus grande valeur absolue. **Correction :** sur l'appui, $M_{fz}(C) = -0{,}15$ kN·m. Les fibres du haut y sont tendues.

> **Piège n°3** : croire qu'un appui ajouté aide toujours. **Copie fautive :** « exercice 3 : $R_C = 1{,}875$ kN, quelle que soit la hauteur de l'appui ». **Diagnostic :** la formule suppose les trois appuis exactement alignés. **Correction :** un appui trop bas de 1,449 mm ne porte plus rien.

> **Piège n°4** : garder une réaction négative sur un appui simplement posé. **Copie fautive :** « exercice 7 : $R_A \approx -62{,}7$ N, l'appui retient la poutre ». **Diagnostic :** un appui posé pousse, il ne tire pas. **Correction :** la poutre décolle. On la boulonne, ou l'on refait le calcul sans cet appui.

> **Piège n°5** : partager une charge à parts égales entre deux poutres. **Copie fautive :** « exercice 5 : $P_1 = P_2 = 10$ kN ». **Diagnostic :** les deux poutres auraient des flèches différentes au point où elles se touchent. **Correction :** on égale les flèches. Chaque poutre prend une part proportionnelle à sa raideur $48\,E\,I/L^3$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La tablette d'établi sur trois tréteaux

**Difficulté : 1/5**

**Énoncé.** Une tablette d'établi de $L = 2$ m repose sur trois tréteaux : une articulation en $A$ ($x = 0$), un appui simple en $C$ au milieu et un appui simple en $B$ ($x = L$). Elle porte une charge uniforme $q = 1{,}2$ kN/m.

1. Calculer le degré d'hyperstatisme $h$.
2. À l'aide des résultats du cours, calculer $R_C$, $R_A$ et $R_B$.
3. Calculer le moment fléchissant sur l'appui $C$, puis le comparer au moment maximal de la même tablette posée sur deux tréteaux seulement.

**Solution**

1. **Degré.** $r = 2 + 1 + 1 = 4$, $h = r - 3\,p + m = 4 - 3 = 1$.
2. **Réactions.** $R_C = 5\,q\,L/8 = 1{,}5$ kN ; $R_A = R_B = 3\,q\,L/16 = 0{,}45$ kN ; la somme fait bien $q\,L = 2{,}4$ kN.
3. **Moments.** $M_{fz}(C) = -q\,L^2/32 = -0{,}15$ kN·m. Sur deux tréteaux : $q\,L^2/8 = 0{,}6$ kN·m, quatre fois plus.

::: demonstration

**Données.** $L = 2$ m ; $q = 1{,}2$ kN/m ; articulation en $A$, appuis simples en $C$ ($x = L/2$) et en $B$.

**On cherche.** $h$, les trois réactions, $M_{fz}(C)$ et le moment maximal sans l'appui central.

**Raisonnement.** Démonstration directe : on compte les inconnues de liaison, puis on applique les formules démontrées dans le cours pour la poutre sur trois appuis.

:::: calcul Tablette sur trois appuis
- [3] Degré d'hyperstatisme, avec une seule pièce et aucune mobilité, puis réactions du cours :

  $$h = r - 3\,p + m \qquad R_C = \frac{5\,q\,L}{8} \qquad R_A = R_B = \frac{3\,q\,L}{16}$$

- [3] Moment sur l'appui, puis moment maximal sur deux tréteaux :

  $$M_{fz}(C) = -\frac{q\,L^2}{32} \qquad M_{fz,\max} = \frac{q\,L^2}{8}$$

- [2] $h = (2 + 1 + 1) - 3 + 0 = 1$ et $q\,L = 1{,}2 \times 2 = 2{,}4$ kN.
- [2] $R_C = 5 \times 2{,}4/8 = 1{,}5$ kN et $R_A = R_B = 3 \times 2{,}4/16 = 0{,}45$ kN.
- [4] Contrôle : $0{,}45 + 1{,}5 + 0{,}45 = 2{,}4$ kN ✓.
- [2] $M_{fz}(C) = -1{,}2 \times 4/32 = -0{,}15$ kN·m. Sur deux tréteaux : $1{,}2 \times 4/8 = 0{,}6$ kN·m, au milieu.
- [1] Résultat :

  $$R_C = 1{,}5 \text{ kN} \qquad R_A = R_B = 0{,}45 \text{ kN} \qquad \lvert M_{fz}(C) \rvert = 0{,}15 \text{ kN·m}$$

::::

**Conclusion.** La tablette est hyperstatique de degré 1. Le tréteau du milieu porte 1,5 kN, ceux des bouts 0,45 kN chacun. Le plus grand moment n'est plus que 0,15 kN·m, contre 0,6 kN·m sur deux tréteaux : quatre fois moins.

:::

```python run
LENGTH = 2.0            # m
LOAD = 1.2              # kN/m
UNKNOWNS = 2 + 1 + 1    # one pin and two rollers
EQUATIONS = 3


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


total = LOAD * LENGTH
r_c = 5 * total / 8
r_a = 3 * total / 16
support_moment = -LOAD * LENGTH ** 2 / 32
simple_moment = LOAD * LENGTH ** 2 / 8
print(f"h = {UNKNOWNS - EQUATIONS}")
print(f"RC = {fr(r_c)} kN, RA = RB = {fr(r_a)} kN,"
      f" somme = {fr(r_c + 2 * r_a)} kN")
print(f"Mfz(C) = {fr(support_moment)} kN·m,"
      f" sur deux tréteaux : {fr(simple_moment)} kN·m")
print(f"rapport = {fr(simple_moment / abs(support_moment), 1)}")
```

![Exercice 1 : tablette d'établi de 2 m sur trois tréteaux A, C, B sous q = 1,2 kN/m ; réactions RA = RB = 0,45 kN et RC = 1,5 kN ; dessous, diagramme exact du moment fléchissant : maximum 0,0844 kN·m en x = 0,375 m et 1,625 m, −0,15 kN·m sur C ; en tirets, la tablette sur deux tréteaux, 0,6 kN·m au milieu](img/hyp-etabli.svg)

**Sur le schéma.**

- **Flèches vertes.** Les réactions : le tréteau du milieu porte 62,5 % de la charge.
- **Courbe orange.** Le moment change de signe : positif dans chaque travée, négatif sur l'appui central.
- **Tirets gris.** La même tablette sur deux tréteaux : une seule parabole qui monte à 0,6 kN·m.
- **Interprétation.** Un appui de plus coupe la portée en deux : le moment, en $L^2$, devient quatre fois plus petit.

## Exercice 2 — Poutre encastrée-appuyée sous charge uniforme

**Difficulté : 2/5**

La passerelle d'atelier (IPE 180, $E\,I = 2{,}766 \times 10^{12}$ N·mm², $L = 4$ m, $q = 3$ kN/m) change d'appuis. Elle est maintenant encastrée en $A$ ($x = 0$) dans un voile de béton, et posée en $B$ ($x = L$) sur un appui simple.

1. Calculer les réactions et le moment fléchissant à l'encastrement.
2. Écrire $T_y(x)$ et $M_{fz}(x)$, trouver le moment maximal en travée.
3. La flèche maximale vaut $q\,L^4/(185\,E\,I)$ environ : comparer à la poutre sur deux appuis (3,62 mm, 6 kN·m).

**Solution**

1. **Réactions.** $R_B = 3\,q\,L/8 = 4{,}5$ kN, $R_A = 7{,}5$ kN, $M_{fz}(0) = -q\,L^2/8 = -6$ kN·m.
2. **Diagrammes.** $T_y(x) = 3\,x - 7{,}5$ (kN, $x$ en m), nul en $x = 2{,}5$ m ; $M_{fz}(x) = -6 + 7{,}5\,x - 1{,}5\,x^2$ (kN·m, $x$ en m) ; maximum $9\,q\,L^2/128 = 3{,}375$ kN·m.
3. **Comparaison.** Flèche $\approx 1{,}50$ mm au lieu de 3,62 mm ; le plus grand $|M_{fz}|$ reste 6 kN·m, mais il passe à l'encastrement.

::: demonstration

**Données.** $L = 4\,000$ mm ; $q = 3$ N/mm vers le bas ; encastrement en $A$, appui simple en $B$ ; $E\,I = 2{,}766 \times 10^{12}$ N·mm².

**On cherche.** $R_A$, $R_B$, $M_{fz}(0)$, les fonctions $T_y(x)$ et $M_{fz}(x)$, le moment maximal en travée et la flèche.

**Raisonnement.** Démonstration directe : la compatibilité en $B$ donne $R_B$ et le PFS le reste ([La poutre encastrée-appuyée](#la-poutre-encastree-appuyee)). Le torseur de cohésion par la droite donne ensuite les fonctions.

**Étape 1, les réactions.** Le cours donne $R_B = 3\,q\,L/8$, $R_A = 5\,q\,L/8$ et $M_{fz}(0) = -q\,L^2/8$.

**Étape 2, les diagrammes.**

:::: calcul Effort tranchant et moment de la poutre encastrée-appuyée
- [3] Par la droite, la partie II a pour longueur $L - x$. Elle porte $R_B$ vers le haut et la charge $q\,(L - x)$ vers le bas, à la distance $(L - x)/2$ de $G$ :

  $$T_y(x) = R_B - q\,(L - x) \qquad M_{fz}(x) = R_B\,(L - x) - \frac{q\,(L - x)^2}{2}$$

- [4] Contrôle : la dérivée de $M_{fz}$ vaut $-R_B + q\,(L - x)$, l'opposé de $T_y$ ✓.
- [4] $T_y$ s'annule pour $L - x = R_B/q = 3\,L/8$, donc en $x = 5\,L/8$. On remplace :

  $$M_{fz,\max} = \frac{9\,q\,L^2}{64} - \frac{9\,q\,L^2}{128} = \frac{9\,q\,L^2}{128}$$

- [2] $R_B = 3 \times 3 \times 4/8 = 4{,}5$ kN, $R_A = 12 - 4{,}5 = 7{,}5$ kN et $M_{fz}(0) = -3 \times 16/8 = -6$ kN·m.
- [2] En kN et en m : $T_y(x) = 3\,x - 7{,}5$ et $M_{fz}(x) = -6 + 7{,}5\,x - 1{,}5\,x^2$, qui s'annule en $x = 1$ m et en $x = 4$ m.
- [1] Résultat :

  $$M_{fz,\max} = \frac{9 \times 3 \times 16}{128} = 3{,}375 \text{ kN·m en } x = 2{,}5 \text{ m}$$

::::

**Étape 3, la flèche.** On applique la valeur donnée, avec $L^4 = 2{,}56 \times 10^{14}$ mm⁴ :

$$f \approx \frac{3 \times 2{,}56 \times 10^{14}}{185 \times 2{,}766 \times 10^{12}} \approx 1{,}50 \text{ mm}$$

**Conclusion.** $R_A = 7{,}5$ kN, $R_B = 4{,}5$ kN, $M_{fz}(0) = -6$ kN·m ; moment maximal en travée 3,375 kN·m en $x = 2{,}5$ m ; flèche 1,50 mm, 2,4 fois moins que sur deux appuis.

:::

```python run
LOAD = 3.0            # N/mm
SPAN = 4000.0         # mm
EI = 210_000.0 * 1317e4    # N·mm², IPE 180
SAMPLES = 4000        # points along the span for the deflection

r_b = 3 * LOAD * SPAN / 8
r_a = LOAD * SPAN - r_b
m_a = -LOAD * SPAN**2 / 8


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def deflection(x):
    """Propped cantilever, fixed at 0, roller at SPAN (exact formula)."""
    return -LOAD * x**2 * (3 * SPAN**2 - 5 * SPAN * x + 2 * x**2) / (48 * EI)


xs = [i * SPAN / SAMPLES for i in range(SAMPLES + 1)]
x_f = min(xs, key=deflection)
f_max = -deflection(x_f)
print(f"RA = {fr(r_a / 1000)} kN, RB = {fr(r_b / 1000)} kN")
print(f"Mfz(0) = {fr(m_a / 1e6)} kN·m")
span_moment = 9 * LOAD * SPAN**2 / 128
print(f"Mfz max en travée = {fr(span_moment / 1e6, 3)} kN·m")
print(f"flèche = {fr(f_max)} mm en x = {fr(x_f / 1000)} m")
print(f"q L⁴ / (185 E I) = {fr(LOAD * SPAN**4 / (185 * EI))} mm")
print(f"deux appuis : {fr(5 * LOAD * SPAN**4 / (384 * EI))} mm")
```

![Poutre encastrée en A et appuyée en B, L = 4 m, q = 3 kN/m, diagrammes exacts : Ty de −7,5 à 4,5 kN, nul en x = 2,5 m ; Mfz de −6 kN·m à l'encastrement, nul en x = 1 m, maximum 3,375 kN·m en x = 2,5 m ; tirets gris : deux appuis, 6 kN·m au milieu](img/hyp2-graphe-ex1.svg)

**Sur le graphe.**

- **Effort tranchant.** Droite de $-7{,}5$ kN à $4{,}5$ kN : l'encastrement porte plus que l'appui.
- **Moment, courbe orange.** Il part de $-6$ kN·m, s'annule en $x = 1$ m (point d'inflexion de la déformée) et monte à 3,375 kN·m.
- **Tirets gris.** La poutre sur deux appuis atteint 6 kN·m au milieu.
- **Interprétation.** Le plus grand $|M_{fz}|$ reste 6 kN·m, il change de place. La flèche, elle, est divisée par 2,4.

## Exercice 3 — Tassement de l'appui central

**Difficulté : 3/5**

La poutre du pont roulant (IPE 220, $E\,I = 5{,}821 \times 10^{12}$ N·mm², $L = 6$ m) repose sur trois appuis $A$, $C$, $B$, palan garé hors de la poutre. Elle ne porte que $q = 0{,}5$ kN/m. Le poteau du milieu, mal fondé, s'enfonce d'un tassement $\delta$.

1. Écrire la compatibilité en $C$ et démontrer $R_C(\delta) = 5\,q\,L/8 - 48\,E\,I\,\delta/L^3$.
2. Pour quel tassement $\delta_0$ la réaction $R_C$ s'annule-t-elle ? Que vaut alors $R_A$ ?
3. La poutre est bloquée en longueur entre $A$ et $B$ ; elle chauffe de 30 K. Quelle contrainte apparaît ?

**Solution**

1. **Compatibilité.** $R_C\,L^3/(48\,E\,I) - 5\,q\,L^4/(384\,E\,I) = -\delta$, d'où la formule ; $48\,E\,I/L^3 \approx 1\,294$ N/mm.
2. **Tassement critique.** $\delta_0 = 5\,q\,L^4/(384\,E\,I) \approx 1{,}449$ mm, la flèche de la poutre isostatique ; $R_A = R_B = 1{,}5$ kN.
3. **Dilatation.** $\sigma = -E\,\alpha\,\Delta T \approx -75{,}6$ MPa, en compression.

::: demonstration

**Données.** $L = 6\,000$ mm ; $q = 0{,}5$ N/mm ; $E\,I = 5{,}821 \times 10^{12}$ N·mm² ; tassement $\delta \ge 0$ vers le bas ; $\alpha = 12 \times 10^{-6}$ K⁻¹ ; $\Delta T = 30$ K.

**On cherche.** La fonction $R_C(\delta)$, le tassement $\delta_0$ qui annule $R_C$, et la contrainte thermique.

**Raisonnement.** Démonstration directe : même superposition que pour $5\,q\,L/8$, mais l'appui impose maintenant $y(C) = -\delta$ ; puis la loi de Hooke pour la dilatation empêchée.

:::: calcul Réaction centrale en fonction du tassement
- [3] Superposition sur la poutre $AB$, avec un appui enfoncé de $\delta$ :

  $$\frac{R_C\,L^3}{48\,E\,I} - \frac{5\,q\,L^4}{384\,E\,I} = -\delta$$

- [4] On multiplie par $48\,E\,I/L^3$, positif, puis on isole $R_C$ :

  $$R_C(\delta) = \frac{5\,q\,L}{8} - \frac{48\,E\,I\,\delta}{L^3}$$

- [4] $R_C(\delta_0) = 0$ donne la flèche de la poutre sans appui central :

  $$\delta_0 = \frac{5\,q\,L^4}{384\,E\,I}$$

- [3] Le PFS et la symétrie donnent $R_A = R_B = (q\,L - R_C)/2$. La dilatation bloquée donne $\sigma = -E\,\alpha\,\Delta T$, démontrée dans le cours.
- [2] $48\,E\,I/L^3 = 2{,}794 \times 10^{14}/(2{,}16 \times 10^{11}) \approx 1\,294$ N/mm, donc $\delta_0 = 1\,875/1\,294 \approx 1{,}449$ mm.
- [2] Pour $\delta = \delta_0$, $R_A = 3/2 = 1{,}5$ kN. $\sigma = -210\,000 \times 12 \times 10^{-6} \times 30 = -75{,}6$ MPa.
- [1] Résultat :

  $$\delta_0 \approx 1{,}449 \text{ mm} \qquad R_A = R_B = 1{,}5 \text{ kN} \qquad \sigma \approx -75{,}6 \text{ MPa}$$

::::

**Conclusion.** Chaque millimètre de tassement retire 1,294 kN à l'appui central ; un tassement de 1,449 mm l'annule, et $R_A = R_B$ remonte à 1,5 kN. Une dilatation empêchée de 30 K comprime l'acier à 75,6 MPa.

:::

```python run
LOAD = 0.5            # N/mm
SPAN = 6000.0         # mm
YOUNG = 210_000.0     # MPa
EI = YOUNG * 2772e4   # N·mm², IPE 220
ALPHA = 12e-6         # 1/K
DELTA_T = 30.0        # K
SETTLEMENTS = (0.0, 0.5, 1.0)    # mm


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


stiffness = 48 * EI / SPAN**3
r_c0 = 5 * LOAD * SPAN / 8
delta_0 = r_c0 / stiffness
print(f"48 E I / L³ = {fr(stiffness, 0)} N/mm")
for delta in (*SETTLEMENTS, delta_0):
    r_c = r_c0 - stiffness * delta
    r_a = (LOAD * SPAN - r_c) / 2
    print(f"δ = {fr(delta, 3)} mm : RC = {fr(r_c / 1000, 3)} kN,"
          f" RA = {fr(r_a / 1000, 3)} kN")
print(f"σ thermique = {fr(-YOUNG * ALPHA * DELTA_T, 1)} MPa")
```

![Réactions de la poutre de 6 m sur trois appuis (IPE 220, q = 0,5 kN/m) en fonction du tassement δ de l'appui central, droites exactes : RC part de 1,875 kN et s'annule pour δ = 1,449 mm ; RA = RB part de 0,5625 kN et atteint 1,5 kN](img/hyp2-graphe-ex2.svg)

**Sur le graphe.**

- **Droite bleue.** $R_C$ décroît de 1,875 kN à 0 quand $\delta$ passe de 0 à 1,449 mm.
- **Droite verte.** $R_A = R_B$ passe de 0,5625 kN à 1,5 kN, la valeur isostatique.
- **Au-delà de 1,449 mm.** $R_C$ deviendrait négative : un appui simple ne tire pas, la poutre décolle de $C$ et redevient isostatique.
- **Interprétation.** Un tassement d'un millimètre et demi, invisible à l'œil, change complètement la répartition des charges.

## Exercice 4 — La passerelle encastrée à ses deux bouts

**Difficulté : 3/5**

**Énoncé.** La passerelle d'atelier de l'exercice 2 (IPE 180, $E\,I = 2{,}766 \times 10^{12}$ N·mm², $L = 4$ m, $q = 3$ kN/m) change encore d'appuis. Elle est maintenant encastrée à ses deux bouts $A$ et $B$, dans deux voiles de béton. On néglige l'effort normal.

On remplace les deux encastrements par des articulations. Il reste une poutre sur deux appuis, chargée par $q$ et par deux moments d'encastrement égaux, de valeur absolue $X$ (symétrie).

**Rappel.** [Rotations sous un moment de bout](#choisir-un-moment-comme-inconnue-hyperstatique) : un moment $X$ appliqué à un bout fait tourner ce bout de $X\,L/(3\,E\,I)$ et l'autre bout de $X\,L/(6\,E\,I)$. Il soulève le milieu de $X\,L^2/(16\,E\,I)$.

1. Écrire que la rotation en $A$ est nulle ; en déduire $X = q\,L^2/12$.
2. Calculer le moment sur les encastrements et le moment au milieu.
3. Calculer la flèche au milieu par superposition.
4. Comparer à la poutre sur deux appuis (6 kN·m, 3,62 mm) et à la poutre encastrée-appuyée.

**Solution**

1. **Compatibilité.** $q\,L^3/(24\,E\,I) = X\,L/(3\,E\,I) + X\,L/(6\,E\,I) = X\,L/(2\,E\,I)$, d'où $X = q\,L^2/12$.
2. **Moments.** $M_{fz}(0) = M_{fz}(L) = -q\,L^2/12 = -4$ kN·m ; au milieu, $q\,L^2/8 - q\,L^2/12 = q\,L^2/24 = 2$ kN·m.
3. **Flèche.** $5\,q\,L^4/(384\,E\,I) - 2 \times X\,L^2/(16\,E\,I) = q\,L^4/(384\,E\,I) \approx 0{,}723$ mm.
4. **Comparaison.** Le plus grand moment passe de 6 à 4 kN·m, la flèche de 3,62 à 0,723 mm, cinq fois moins. Encastrée-appuyée, on avait 6 kN·m et environ 1,50 mm.

::: demonstration

**Données.** $L = 4\,000$ mm ; $q = 3$ N/mm ; $E\,I = 2{,}766 \times 10^{12}$ N·mm² ; deux encastrements ; formulaire : rotation d'appui sous $q$, $q\,L^3/(24\,E\,I)$, et flèche au milieu, $5\,q\,L^4/(384\,E\,I)$.

**On cherche.** Le moment d'encastrement $X$, le moment au milieu et la flèche au milieu.

**Raisonnement.** Démonstration directe : on libère les rotations des deux bouts. On superpose la poutre sous $q$ et la poutre sous les deux moments $X$. On écrit enfin que la rotation en $A$ est nulle.

:::: calcul Poutre encastrée à ses deux bouts
- [3] En $A$, la charge $q$ fait tourner la section d'un angle que les deux moments doivent annuler :

  $$\frac{q\,L^3}{24\,E\,I} = \frac{X\,L}{3\,E\,I} + \frac{X\,L}{6\,E\,I} = \frac{X\,L}{2\,E\,I}$$

- [4] On multiplie par $2\,E\,I/L$, non nul : $X = q\,L^2/12$.
- [3] Au milieu, le moment de la poutre sur deux appuis diminue de $X$ :

  $$M_{fz}\left(\frac{L}{2}\right) = \frac{q\,L^2}{8} - \frac{q\,L^2}{12} = \frac{q\,L^2}{24}$$

- [3] Flèche au milieu : la charge $q$ fait descendre, les deux moments font remonter.

  $$f = \frac{5\,q\,L^4}{384\,E\,I} - 2 \times \frac{X\,L^2}{16\,E\,I} = \frac{5\,q\,L^4 - 4\,q\,L^4}{384\,E\,I} = \frac{q\,L^4}{384\,E\,I}$$

- [2] $X = 3 \times 4\,000^2/12 = 4 \times 10^6$ N·mm, soit 4 kN·m. Au milieu, $3 \times 4^2/24 = 2$ kN·m.
- [2] $f = 3 \times 4\,000^4/(384 \times 2{,}766 \times 10^{12}) \approx 0{,}723$ mm.
- [1] Résultat :

  $$M_{fz}(0) = -4 \text{ kN·m} \qquad M_{fz}(2 \text{ m}) = 2 \text{ kN·m} \qquad f \approx 0{,}723 \text{ mm}$$

::::

**Conclusion.** Encastrée aux deux bouts, la passerelle a un moment de $-4$ kN·m aux encastrements et de 2 kN·m au milieu. Sa flèche tombe à 0,723 mm, cinq fois moins que sur deux appuis.

:::

```python run
LENGTH = 4000           # mm
LOAD = 3.0              # N/mm
STIFFNESS = 2.766e12    # E I, N·mm²
SIMPLE_DEFLECTION = 5 / 384     # times q L⁴ / (E I), two supports
MOMENT_LIFT = 1 / 16            # times X L² / (E I), midspan rise


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


end_moment = LOAD * LENGTH ** 2 / 12
mid_moment = LOAD * LENGTH ** 2 / 8 - end_moment
sag = SIMPLE_DEFLECTION * LOAD * LENGTH ** 4 / STIFFNESS
lift = 2 * MOMENT_LIFT * end_moment * LENGTH ** 2 / STIFFNESS
print(f"Mfz aux encastrements = {fr(-end_moment / 1e6)} kN·m,"
      f" au milieu = {fr(mid_moment / 1e6)} kN·m")
print(f"flèche = {fr(sag)} − {fr(lift)} = {fr(sag - lift, 3)} mm")
print(f"rapport à la poutre sur deux appuis : {fr(sag / (sag - lift), 1)}")
```

![Exercice 4 : passerelle IPE 180 de 4 m encastrée à ses deux bouts, q = 3 kN/m ; diagramme exact du moment fléchissant Mfz(x) = −4 + 6 x − 1,5 x² (kN·m, x en m) : −4 kN·m aux encastrements, nul en x ≈ 0,845 m et 3,155 m, 2 kN·m au milieu ; en tirets gris, la poutre sur deux appuis : 6 kN·m au milieu ; flèche 0,723 mm au lieu de 3,62 mm](img/hyp-biencastree.svg)

**Sur le graphe.**

- **Courbe bleue.** La même parabole que sur deux appuis, descendue de 4 kN·m : c'est l'effet des deux moments d'encastrement.
- **Points rouges.** $-4$ kN·m aux encastrements : c'est là que la poutre travaille le plus.
- **Point vert.** 2 kN·m au milieu, contre 6 kN·m pour la poutre sur deux appuis (tirets).
- **Interprétation.** Encastrer les deux bouts répartit le moment entre appuis et travée : le maximum baisse d'un tiers et la flèche est divisée par 5.

## Exercice 5 — Deux poutres croisées sous un treuil

**Difficulté : 4/5**

**Énoncé.** Un treuil de levage est suspendu au croisement de deux poutres posées l'une sur l'autre, chacune sur deux appuis simples et croisées en leur milieu $O$ :

- la poutre 1, un IPE 180 de $L_1 = 4$ m ($E\,I_1 = 2{,}766 \times 10^{12}$ N·mm², $W_{el} = 146{,}3$ cm³) ;
- la poutre 2, un IPE 220 de $L_2 = 6$ m ($E\,I_2 = 5{,}821 \times 10^{12}$ N·mm², $W_{el} = 252$ cm³).

Le treuil applique $P = 20$ kN en $O$ ; on néglige le poids des poutres. La part $P_1$ portée par la poutre 1 et la part $P_2$ portée par la poutre 2 sont inconnues.

1. Pourquoi la statique seule ne suffit-elle pas ? Quel est le degré d'hyperstatisme ?
2. Écrire la compatibilité au point $O$ ; en déduire $P_1$ et $P_2$.
3. Calculer la flèche en $O$, puis la contrainte maximale dans chaque poutre.
4. Comparer avec le cas où l'IPE 180 porterait seul le treuil.

**Solution**

1. **Degré.** Une seule équation utile, $P_1 + P_2 = P$, pour deux inconnues : $h = 1$.
2. **Partage.** Les deux poutres descendent de la même flèche en $O$ : chacune prend une part proportionnelle à sa raideur $k = 48\,E\,I/L^3$. $k_1 \approx 2\,074{,}5$ N/mm, $k_2 \approx 1\,293{,}6$ N/mm, d'où $P_1 \approx 12{,}32$ kN et $P_2 \approx 7{,}68$ kN.
3. **Flèche et contraintes.** $f = P/(k_1 + k_2) \approx 5{,}94$ mm ; $M_1 = P_1 L_1/4 \approx 12{,}32$ kN·m, $\sigma_1 \approx 84{,}2$ MPa ; $M_2 \approx 11{,}52$ kN·m, $\sigma_2 \approx 45{,}7$ MPa.
4. **Seul.** L'IPE 180 seul aurait $\sigma \approx 136{,}7$ MPa : le croisement le soulage de 38 %.

::: demonstration

**Données.** $P = 20\,000$ N ; $L_1 = 4\,000$ mm, $E\,I_1 = 2{,}766 \times 10^{12}$ N·mm², $W_1 = 146\,300$ mm³ ; $L_2 = 6\,000$ mm, $E\,I_2 = 5{,}821 \times 10^{12}$ N·mm², $W_2 = 252\,000$ mm³ ; formulaire : flèche au milieu sous une force centrée, $F\,L^3/(48\,E\,I)$.

**On cherche.** $P_1$, $P_2$, la flèche commune en $O$ et les contraintes maximales.

**Raisonnement.** Démonstration directe : on isole le treuil (PFS), on écrit que les deux poutres ont la même flèche en $O$ (compatibilité), puis on résout le système de deux équations linéaires.

:::: calcul Partage de la charge entre deux poutres croisées
- [3] Raideur de chaque poutre au milieu, inverse de la flèche sous une force unité :

  $$k_1 = \frac{48\,E\,I_1}{L_1^3} \qquad k_2 = \frac{48\,E\,I_2}{L_2^3}$$

- [3] Compatibilité, $P_1/k_1 = P_2/k_2 = f$, et équilibre, $P_1 + P_2 = P$ :

  $$k_1\,f + k_2\,f = P \qquad f = \frac{P}{k_1 + k_2}$$

- [3] Moment au milieu de chaque poutre, puis contrainte maximale :

  $$M_1 = \frac{P_1\,L_1}{4} \qquad \sigma_1 = \frac{M_1}{W_1} \qquad M_2 = \frac{P_2\,L_2}{4} \qquad \sigma_2 = \frac{M_2}{W_2}$$

- [2] $k_1 = 48 \times 2{,}766 \times 10^{12}/4\,000^3 \approx 2\,074{,}5$ N/mm et $k_2 = 48 \times 5{,}821 \times 10^{12}/6\,000^3 \approx 1\,293{,}6$ N/mm.
- [2] $f = 20\,000/3\,368{,}1 \approx 5{,}94$ mm, donc $P_1 \approx 12\,319$ N et $P_2 \approx 7\,681$ N.
- [2] $\sigma_1 = 12{,}32 \times 10^6/146\,300 \approx 84{,}2$ MPa et $\sigma_2 = 11{,}52 \times 10^6/252\,000 \approx 45{,}7$ MPa.
- [4] Seul, l'IPE 180 aurait $20\,000 \times 1\,000/146\,300 \approx 136{,}7$ MPa.
- [1] Résultat :

  $$P_1 \approx 12{,}32 \text{ kN} \qquad P_2 \approx 7{,}68 \text{ kN} \qquad f \approx 5{,}94 \text{ mm}$$

::::

**Conclusion.** La poutre courte, la plus raide, prend 12,32 kN, la longue 7,68 kN, et le croisement descend de 5,94 mm. L'IPE 180 travaille à 84,2 MPa au lieu de 136,7 MPa s'il était seul.

:::

```python run
LOAD = 20000            # N
# name, L (mm), E I (N·mm²), Wel (mm³)
BEAMS = [("IPE 180", 4000, 2.766e12, 146300),
         ("IPE 220", 6000, 5.821e12, 252000)]
MIDSPAN = 48            # midspan deflection: F L³ / (48 E I)


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


stiffness = [MIDSPAN * ei / length ** 3 for _, length, ei, _ in BEAMS]
deflection = LOAD / sum(stiffness)
print(f"k1 = {fr(stiffness[0])} N/mm, k2 = {fr(stiffness[1])} N/mm,"
      f" f = {fr(deflection, 2)} mm")
for (name, length, _, modulus), k in zip(BEAMS, stiffness):
    share = k * deflection
    moment = share * length / 4
    print(f"{name} : P = {fr(share / 1000, 2)} kN,"
          f" M = {fr(moment / 1e6, 2)} kN·m, σ = {fr(moment / modulus)} MPa")
name, length, _, modulus = BEAMS[0]
print(f"{name} seul : σ = {fr(LOAD * length / 4 / modulus)} MPa")
```

![Exercice 5 : deux poutres croisées en leur milieu O, vues de dessus à l'échelle : poutre 1, IPE 180 de 4 m, et poutre 2, IPE 220 de 6 m, sur appuis simples ; treuil P = 20 kN en O ; à droite, modèle de deux ressorts en parallèle : k1 ≈ 2 074,5 N/mm prend P1 ≈ 12,32 kN, k2 ≈ 1 293,6 N/mm prend P2 ≈ 7,68 kN, flèche commune f ≈ 5,94 mm ; contraintes 84,2 MPa et 45,7 MPa](img/hyp-croisees.svg)

**Sur le schéma.**

- **Vue de dessus.** Les deux poutres se touchent en $O$ seulement : c'est là qu'elles se partagent le treuil.
- **Ressorts.** Deux ressorts en parallèle ont le même déplacement : chacun prend une part proportionnelle à sa raideur.
- **Barres.** La poutre courte porte 62 % de la charge, bien qu'elle soit la plus petite.
- **Interprétation.** Dans une structure hyperstatique, la charge va vers ce qui est raide : une poutre courte, en $1/L^3$, attire l'effort.

## Exercice 6 — Poutre monorail sur trois appuis

**Difficulté : 4/5**

La poutre du pont roulant ($L = 6$ m, $P = 10$ kN, $q = 0{,}5$ kN/m) a deux appuis. L'IPE 180 y suffit en résistance (17,25 kN·m, 117,9 MPa). Mais la rigidité demande un IPE 220 : sa flèche vaut 9,18 mm, pour une limite $L/500 = 12$ mm.

On la réalise ici en **poutre monorail fixe**, boulonnée sur trois appuis $A$, $C$ (au milieu) et $B$. Ils la retiennent vers le haut comme vers le bas. On étudie le palan au milieu de la travée $AC$, en $x = 1{,}5$ m. Acier S235, $s = 1{,}5$, $R_{pe} \approx 156{,}7$ MPa.

![Exercice 6, montage : poutre monorail de 6 m boulonnée sur trois appuis A, C, B, deux travées de 3 m, charge répartie q = 0,5 kN/m, palan P = 10 kN au milieu de la travée AC, en x = 1,5 m](img/hyp2-montage-ex3.svg)

1. Prendre comme inconnue le moment sur l'appui $C$ et écrire la compatibilité des rotations ; calculer $X$.
2. En déduire les réactions et les diagrammes ; comparer le moment maximal à 17,25 kN·m.
3. Vérifier l'IPE 180 ($W_{el} = 146{,}3$ cm³, $I = 1\,317$ cm⁴) en résistance et en rigidité, avec $f_{\lim} = \ell/500$ pour une travée de $\ell = 3$ m.
4. Pourquoi faut-il boulonner l'appui $B$ ?

**Solution**

1. **Moment sur appui.** $X = 3\,P\,\ell/32 + q\,\ell^2/8 = 3{,}375$ kN·m, soit $M_{fz}(C) = -3{,}375$ kN·m.
2. **Réactions.** $R_A = 4{,}625$ kN, $R_C = 8{,}75$ kN, $R_B = -0{,}375$ kN ; $M_{fz} = 6{,}375$ kN·m sous le palan, 2,7 fois moins que 17,25 kN·m.
3. **IPE 180.** $\sigma_{\max} \approx 43{,}6$ MPa $\le 156{,}7$ MPa ; flèche sous le palan $\approx 1{,}54$ mm $\le 6$ mm. L'IPE 180 convient.
4. **Soulèvement.** $R_B < 0$ : la poutre veut se soulever en $B$ quand le palan est dans la travée $AC$.

::: demonstration

**Données.** $\ell = 3\,000$ mm ; $P = 10\,000$ N en $x = \ell/2$ ; $q = 0{,}5$ N/mm ; IPE 180 : $E\,I = 2{,}766 \times 10^{12}$ N·mm², $W_{el} = 146\,300$ mm³ ; $R_{pe} = 235/1{,}5 \approx 156{,}7$ MPa.

**On cherche.** Le moment sur appui $X$, les réactions, les fonctions $T_y(x)$ et $M_{fz}(x)$, la contrainte maximale et la flèche.

**Raisonnement.** Démonstration directe : on place une rotule sur $C$, ce qui donne deux travées isostatiques. On écrit que leurs tangentes se rejoignent en $C$, puis on applique le PFS à chaque travée.

**Étape 1, la compatibilité des rotations.**

:::: calcul Moment sur l'appui central
- [3] Rotations en $C$ des travées isostatiques, d'après le formulaire : pour $AC$ sous $P$ au milieu et sous $q$, puis pour $CB$ sous $q$.

  $$\theta_{AC} = \frac{P\,\ell^2}{16\,E\,I} + \frac{q\,\ell^3}{24\,E\,I} \qquad \theta_{CB} = \frac{q\,\ell^3}{24\,E\,I}$$

- [4] Ces rotations ouvrent un angle entre les deux tangentes, au-dessus de la rotule : elles s'additionnent.
- [3] Le moment $X$ tourne chaque bout de $X\,\ell/(3\,E\,I)$ dans l'autre sens et referme l'angle. On multiplie par $E\,I$ :

  $$\frac{2\,X\,\ell}{3} = \frac{P\,\ell^2}{16} + \frac{q\,\ell^3}{12}$$

- [1] On multiplie par $3/(2\,\ell)$, non nul. Résultat :

  $$X = \frac{3\,P\,\ell}{32} + \frac{q\,\ell^2}{8}$$

::::

**Étape 2, les réactions et les diagrammes.**

:::: calcul Réactions et moment sous le palan
- [3] Travée $AC$ par la gauche, puis travée $CB$ par la droite. Le moment fléchissant en $C$ vaut $-X$ :

  $$R_A\,\ell - \frac{P\,\ell}{2} - \frac{q\,\ell^2}{2} = -X \qquad R_B\,\ell - \frac{q\,\ell^2}{2} = -X$$

- [4] On divise par $\ell$, non nul. La résultante donne ensuite $R_C$ :

  $$R_A = \frac{P}{2} + \frac{q\,\ell}{2} - \frac{X}{\ell} \qquad R_B = \frac{q\,\ell}{2} - \frac{X}{\ell} \qquad R_C = P + q\,L - R_A - R_B$$

- [3] Par la gauche, sur $[0\,;\,\ell/2]$ : $T_y(x) = q\,x - R_A$ et $M_{fz}(x) = R_A\,x - q\,x^2/2$. La dérivée $R_A - q\,x$ reste positive : $M_{fz}$ croît jusqu'au palan.
- [2] $X = 3 \times 10 \times 3/32 + 0{,}5 \times 9/8 = 2{,}8125 + 0{,}5625 = 3{,}375$ kN·m.
- [2] $R_A = 5 + 0{,}75 - 1{,}125 = 4{,}625$ kN, $R_B = 0{,}75 - 1{,}125 = -0{,}375$ kN et $R_C = 13 - 4{,}625 + 0{,}375 = 8{,}75$ kN.
- [2] Sous le palan : $4{,}625 \times 1{,}5 - 0{,}5 \times 1{,}5^2/2 = 6{,}375$ kN·m.
- [4] Contrôle par superposition : $11 \times 10/16 + 5 \times 3/8 = 6{,}875 + 1{,}875 = 8{,}75$ kN ✓.
- [1] Résultat :

  $$R_A = 4{,}625 \text{ kN} \quad R_C = 8{,}75 \text{ kN} \quad R_B = -0{,}375 \text{ kN} \quad M_{fz}(1{,}5 \text{ m}) = 6{,}375 \text{ kN·m}$$

::::

**Étape 3, la résistance.** Le plus grand $|M_{fz}|$ est sous le palan. On le divise par $W_{el}$ :

$$\frac{6{,}375 \times 10^{6}}{146\,300} \approx 43{,}6 \text{ MPa} \le 156{,}7 \text{ MPa}$$

**Étape 4, la rigidité.** Au milieu de $AC$, le palan fait descendre la poutre de $P\,\ell^3/(48\,E\,I)$ et la charge répartie de $5\,q\,\ell^4/(384\,E\,I)$. Le moment $X$ la fait remonter de $X\,\ell^2/(16\,E\,I)$. Avec $\ell^3 = 2{,}7 \times 10^{10}$ mm³, $\ell^4 = 8{,}1 \times 10^{13}$ mm⁴, $\ell^2 = 9 \times 10^{6}$ mm² :

$$f = \frac{5{,}625 \times 10^{12} + 0{,}527 \times 10^{12} - 1{,}898 \times 10^{12}}{2{,}766 \times 10^{12}} \approx 1{,}54 \text{ mm}$$

La limite vaut $\ell/500 = 6$ mm : vérifiée.

**Conclusion.** $X = 3{,}375$ kN·m ; $R_A = 4{,}625$ kN, $R_C = 8{,}75$ kN, $R_B = -0{,}375$ kN ; $M_{fz,\max} = 6{,}375$ kN·m ; l'IPE 180 travaille à 43,6 MPa et fléchit de 1,54 mm.

:::

```python run
LOAD = 0.5            # N/mm
HOIST = 10_000.0      # N
SPAN = 3000.0         # mm, one span
EI = 210_000.0 * 1317e4    # N·mm², IPE 180
W_EL = 146.3e3        # mm³, IPE 180
POSITIONS = 300       # hoist positions tried in span AC


def fr(value, digits=2):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def support_moment(a):
    """Moment X on C, hoist at a in span AC: equal rotations at C, with
    P a (l^2 - a^2) / (6 l E I) for the point load in a simply supported
    span, give X = P a (l^2 - a^2) / (4 l^2) + q l^2 / 8."""
    return (HOIST * a * (SPAN**2 - a**2) / (4 * SPAN**2)
            + LOAD * SPAN**2 / 8)


x_c = support_moment(SPAN / 2)
r_a = HOIST / 2 + LOAD * SPAN / 2 - x_c / SPAN
r_b = LOAD * SPAN / 2 - x_c / SPAN
r_c = HOIST + 2 * LOAD * SPAN - r_a - r_b
m_hoist = r_a * SPAN / 2 - LOAD * (SPAN / 2) ** 2 / 2
deflection = (HOIST * SPAN**3 / 48 + 5 * LOAD * SPAN**4 / 384
              - x_c * SPAN**2 / 16) / EI
print(f"X = {fr(x_c / 1e6, 3)} kN·m")
print(f"RA = {fr(r_a / 1000, 3)} kN, RC = {fr(r_c / 1000, 3)} kN,"
      f" RB = {fr(r_b / 1000, 3)} kN")
print(f"Mfz sous le palan = {fr(m_hoist / 1e6, 3)} kN·m")
print(f"σ max = {fr(m_hoist / W_EL, 1)} MPa, flèche = {fr(deflection)} mm")

worst = 0.0
for i in range(1, POSITIONS):
    a = i * SPAN / POSITIONS
    x_a = support_moment(a)
    ra_a = HOIST * (SPAN - a) / SPAN + LOAD * SPAN / 2 - x_a / SPAN
    worst = max(worst, ra_a * a - LOAD * a**2 / 2, x_a)
print(f"palan déplacé dans AC : |Mfz| max = {fr(worst / 1e6)} kN·m")
```

![Exercice 6, graphes exacts : Ty de −4,625 kN en A, saut de 10 kN sous le palan, saut de −8,75 kN sur C, −0,375 kN en B ; Mfz 6,375 kN·m sous le palan et −3,375 kN·m sur C, contre 17,25 kN·m pour la poutre isostatique ; déformée en IPE 180, −1,54 mm sous le palan, +0,50 mm au milieu de CB, contre −9,18 mm pour la poutre isostatique en IPE 220](img/hyp2-graphe-ex3.svg)

**Sur le graphe.**

- **Effort tranchant.** Trois sauts : $+10$ kN sous le palan, $-8{,}75$ kN sur $C$, puis $T_y(L) = R_B = -0{,}375$ kN en $B$.
- **Moment, courbe orange.** 6,375 kN·m sous le palan, $-3{,}375$ kN·m sur l'appui ; les tirets gris montent à 17,25 kN·m.
- **Déformée.** La travée chargée descend de 1,54 mm ; la travée $CB$ **remonte** de 0,50 mm : c'est pourquoi $B$ doit retenir la poutre.
- **Interprétation.** Le palan déplacé dans $AC$ ne dépasse pas 6,53 kN·m (calcul Python) : la conclusion reste valable pour toute position.

**Décision : avec un troisième appui boulonné, l'IPE 180 suffit (43,6 MPa, 1,54 mm), au lieu de l'IPE 220 de la poutre isostatique. On économise 7,4 kg/m, soit 44 kg sur 6 m.**

**En échange, il faut un poteau de plus, des appuis qui retiennent la poutre vers le haut, et un poteau central qui ne s'enfonce pas. En IPE 180, un tassement de 2 mm retire déjà 1,23 kN à $R_C$.**

## Exercice 7 — Le convoyeur aérien près du four (exercice pivot : poteau central chauffé et soulèvement des appuis)

**Difficulté : 5/5**

**Énoncé.** Le rail d'un convoyeur aérien est une poutre IPE 220 de $L = 6$ m ($E\,I = 5{,}821 \times 10^{12}$ N·mm²), sous une charge répartie $q = 0{,}5$ kN/m. Elle repose sur trois poteaux de $H = 3$ m : $A$ et $B$ aux bouts, $C$ au milieu. Les appuis $A$ et $B$ sont simplement posés.

Le poteau central, articulé à ses deux bouts, est un tube rond 42,4 × 3,2 en S235 ($S = 394$ mm², $I = 76\,200$ mm⁴). Il est voisin d'un four : il chauffe de $\Delta\theta$, alors que la poutre et les deux autres poteaux restent froids. On prend $E = 210\,000$ MPa et $\alpha = 12 \times 10^{-6}$ par °C ; les poteaux $A$ et $B$ sont supposés indéformables.

1. Le haut du poteau $C$ monte de sa dilatation et descend de son raccourcissement élastique sous $R_C$. Écrire la compatibilité en $C$ et en tirer $R_C$.
2. Calculer $R_C$, puis $R_A = R_B$, à froid et pour $\Delta\theta = 30$ °C.
3. À partir de quel échauffement les appuis $A$ et $B$ se soulèvent-ils ?
4. Vérifier le poteau central au flambement à 30 °C, avec $s = 3$.

![Exercice 7 : convoyeur aérien à l'échelle, poutre IPE 220 de 6 m sur trois poteaux de 3 m, A et B aux bouts, C au milieu, q = 0,5 kN/m ; le poteau C, tube 42,4 × 3,2, est chauffé par le four de Δθ = 30 °C et s'allonge de 1,08 mm ; à 30 °C, RC ≈ 3,13 kN et RA = RB ≈ −0,06 kN : les bouts de la poutre se soulèvent](img/hyp-convoyeur-montage.svg)

**Rappel.** [Dilatation thermique](../../physique/fil-6-thermique/dilatation-thermique.md) : une barre de longueur $L$ chauffée de $\Delta\theta$ s'allonge, si rien ne la retient, de $\Delta L = \alpha\,L\,\Delta\theta$.

**Rappel.** [Flambement](flambement.md) : une barre comprimée articulée à ses deux bouts, de longueur $L$, flambe sous $P_{cr} = \pi^2 E I/L^2$ ; la formule vaut si l'élancement $\lambda = L/i$ dépasse 93,9 pour le S235.

**Solution**

1. **Compatibilité.** $R_C\,L^3/(48\,E\,I) - 5\,q\,L^4/(384\,E\,I) = \alpha\,H\,\Delta\theta - R_C\,H/(E\,S)$. On isole ensuite $R_C$.
2. **Réactions.** À froid : $R_C \approx 1\,791$ N, $R_A = R_B \approx 604{,}5$ N. À 30 °C, le poteau s'allonge de 1,08 mm : $R_C \approx 3\,125$ N et $R_A = R_B \approx -62{,}7$ N, si les bouts sont retenus.
3. **Soulèvement.** $R_A = 0$ quand $R_C = q\,L = 3\,000$ N, soit pour $\Delta\theta \approx 27{,}2$ °C. Au-delà, si les bouts sont seulement posés, ils décollent et $R_C$ reste à 3 000 N.
4. **Flambement.** $P_{cr} \approx 17\,548$ N, soit 5,61 fois $R_C$. $\lambda \approx 215{,}7 \geq 93{,}9$ : Euler s'applique, le poteau est admis.

**Décision : le poteau central est admis (5,61 fois l'effort au flambement). Mais dès 27,2 °C d'échauffement, la poutre se soulève de ses appuis d'extrémité. On la boulonne sur les poteaux A et B, ou l'on protège le poteau C du four.**

::: demonstration

**Données.** $L = 6\,000$ mm ; $q = 0{,}5$ N/mm ; $E\,I = 5{,}821 \times 10^{12}$ N·mm² ; $H = 3\,000$ mm ; $S = 394$ mm² ; $I = 76\,200$ mm⁴ ; $E = 210\,000$ MPa ; $\alpha = 12 \times 10^{-6}$ par °C ; $\Delta\theta = 30$ °C ; $s = 3$.

**On cherche.** $R_C(\Delta\theta)$, $R_A = R_B$, l'échauffement de soulèvement et la sécurité au flambement du poteau $C$.

**Raisonnement.** Démonstration directe : le haut du poteau et le point $C$ de la poutre ont le même déplacement vertical. On calcule chacun par superposition, puis on applique le PFS et la formule d'Euler.

:::: calcul Poutre sur trois appuis avec poteau central chauffé
- [3] Point $C$ de la poutre, vers le haut positif, puis haut du poteau, qui s'allonge par la chaleur et se raccourcit sous $R_C$ :

  $$y_C = \frac{R_C\,L^3}{48\,E\,I} - \frac{5\,q\,L^4}{384\,E\,I} \qquad y_C = \alpha\,H\,\Delta\theta - \frac{R_C\,H}{E\,S}$$

- [4] On égale les deux expressions. On note $c = L^3/(48\,E\,I) + H/(E\,S)$ la somme des souplesses et $f_0 = 5\,q\,L^4/(384\,E\,I)$ :

  $$R_C = \frac{f_0 + \alpha\,H\,\Delta\theta}{c} \qquad R_A = R_B = \frac{q\,L - R_C}{2}$$

- [3] Soulèvement quand $R_C = q\,L$, et flambement du poteau articulé aux deux bouts :

  $$\Delta\theta_{\text{soul}} = \frac{c\,q\,L - f_0}{\alpha\,H} \qquad P_{cr} = \frac{\pi^2\,E\,I_{\text{poteau}}}{H^2}$$

- [2] $c \approx (7{,}731 + 0{,}363) \times 10^{-4} \approx 8{,}093 \times 10^{-4}$ mm/N et $f_0 \approx 1{,}449$ mm.
- [2] À froid : $R_C = 1{,}449/(8{,}093 \times 10^{-4}) \approx 1\,791$ N et $R_A \approx 604{,}5$ N.
- [2] À 30 °C, $\alpha\,H\,\Delta\theta = 1{,}08$ mm : $R_C \approx 3\,125$ N et $R_A \approx -62{,}7$ N, si les bouts sont retenus.
- [2] $\Delta\theta_{\text{soul}} = (3\,000 \times 8{,}093 \times 10^{-4} - 1{,}449)/0{,}036 \approx 27{,}2$ °C.
- [2] $P_{cr} = \pi^2 \times 210\,000 \times 76\,200/3\,000^2 \approx 17\,548$ N, soit $17\,548/3\,125 \approx 5{,}61$ fois l'effort.
- [4] $\lambda = 3\,000\sqrt{394/76\,200} \approx 215{,}7$, au-dessus de 93,9 : Euler s'applique.
- [1] Résultat :

  $$R_C \approx 3\,125 \text{ N} \qquad R_A = R_B \approx -62{,}7 \text{ N} \qquad \Delta\theta_{\text{soul}} \approx 27{,}2 \text{ °C}$$

::::

**Conclusion.** À froid, le poteau central porte 1 791 N et chaque bout 604,5 N.

Chauffé de 30 °C, il s'allonge de 1,08 mm et soulève la poutre. $R_C$ passe à 3 125 N, et les bouts devraient tirer la poutre vers le bas ($-62{,}7$ N).

Le soulèvement commence à 27,2 °C. Des bouts seulement posés décolleraient, et le poteau porterait alors toute la charge, 3 000 N. Dans les deux cas, sa sécurité au flambement dépasse 5,6.

:::

```python run
import math

YOUNG = 210000          # MPa
BEAM_STIFFNESS = 5.821e12   # E I of the IPE 220, N·mm²
SPAN = 6000             # mm
LOAD = 0.5              # N/mm
POST_HEIGHT = 3000      # mm
POST_AREA = 394         # mm², tube 42.4 × 3.2
POST_INERTIA = 76200    # mm⁴
EXPANSION = 12e-6       # per °C
HEATING = 30            # °C
SAFETY = 3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


beam_flex = SPAN ** 3 / (48 * BEAM_STIFFNESS)
post_flex = POST_HEIGHT / (YOUNG * POST_AREA)
sag = 5 * LOAD * SPAN ** 4 / (384 * BEAM_STIFFNESS)
total = LOAD * SPAN
for rise in (0, HEATING):
    growth = EXPANSION * POST_HEIGHT * rise
    r_c = (sag + growth) / (beam_flex + post_flex)
    r_a = (total - r_c) / 2
    print(f"échauffement {rise} °C : allongement {fr(growth, 2)} mm,"
          f" RC = {fr(r_c)} N, RA = RB = {fr(r_a, 1)} N")
lift_off = (total * (beam_flex + post_flex) - sag) / (EXPANSION * POST_HEIGHT)
print(f"soulèvement des bouts à partir de {fr(lift_off, 1)} °C")
r_c = (sag + EXPANSION * POST_HEIGHT * HEATING) / (beam_flex + post_flex)
critical = math.pi ** 2 * YOUNG * POST_INERTIA / POST_HEIGHT ** 2
slenderness = POST_HEIGHT / math.sqrt(POST_INERTIA / POST_AREA)
print(f"poteau : Pcr = {fr(critical)} N, sécurité = {fr(critical / r_c, 2)}"
      f" (il faut {SAFETY}), λ = {fr(slenderness, 1)}")
```

![Exercice 7 : graphe exact des réactions en fonction de l'échauffement Δθ du poteau central, de 0 à 40 °C : RC (bleu) monte de 1 791 N à froid à 3 125 N à 30 °C ; RA = RB (rouge) descend de 604,5 N à −62,7 N et s'annule à 27,2 °C ; au-delà, zone grisée : les bouts de la poutre se soulèvent](img/hyp-convoyeur-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** $R_C$ croît de 44,5 N par degré : chaque degré allonge le poteau de 0,036 mm.
- **Droite rouge.** $R_A = R_B$ baisse de moitié moins vite, car la charge totale reste 3 kN.
- **Zone grisée.** Au-delà de 27,2 °C, $R_A$ devient négatif : un appui simplement posé ne peut pas tirer, la poutre décolle.
- **Interprétation.** Une poutre hyperstatique ressent le moindre déplacement d'appui : 1 mm de dilatation suffit à changer tout le partage des charges.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une poutre plane est encastrée à un bout et posée sur deux appuis simples. Quel est son degré d'hyperstatisme ?
2. Pourquoi peut-on additionner les flèches de deux cas de charge ?
3. Une poutre de 8 m sur trois appuis, à deux travées égales, porte 2 kN/m. Que porte l'appui central ?
4. L'appui central s'enfonce un peu. Les réactions des bouts augmentent-elles ou diminuent-elles ?
5. Cette question vient du cours sur le flambement. Un poteau articulé aux deux bouts est refusé au flambement. On encastre ses deux bouts. Par combien sa charge critique est-elle multipliée ?

**Solution**

1. **2.** Il y a 5 inconnues pour 3 équations. À revoir : [Le degré d'hyperstatisme](#le-degre-d-hyperstatisme).
2. **Parce que l'équation de la déformée est linéaire.** Il faut rester élastique, en petits déplacements. À revoir : [Superposition et équation de compatibilité](#superposition-et-equation-de-compatibilite).
3. **10 kN.** Les cinq huitièmes de 16 kN. À revoir : [La poutre sur trois appuis](#la-poutre-sur-trois-appuis-reaction-centrale-5ql-8).
4. **Elles augmentent.** L'appui central porte moins, et la charge totale ne change pas. À revoir : [Tassement d'appui et dilatation](#tassement-d-appui-et-dilatation).
5. **Par 4.** La longueur de flambement est divisée par 2. À revoir : [La longueur de flambement selon les appuis](flambement.md#la-longueur-de-flambement-selon-les-appuis).

## L'essentiel

- Une poutre plane est hyperstatique quand elle a plus d'inconnues de liaison que d'équations d'équilibre :
  - $\boldsymbol{h = r - 3\,p + m}$
- On libère $h$ liaisons, on remplace chacune par son inconnue $X$, et l'on écrit que le déplacement imposé est respecté :
  - $\boldsymbol{y_0(C) + y_X(C) = 0}$
- Poutre encastrée-appuyée sous charge uniforme :
  - $\boldsymbol{R_B = 3\,q\,L/8}$
  - $\boldsymbol{M_{fz}(0) = -q\,L^2/8}$
- Poutre sur trois appuis, deux travées égales, charge uniforme :
  - $\boldsymbol{R_C = 5\,q\,L/8}$
  - $\boldsymbol{R_A = R_B = 3\,q\,L/16}$
  - $\boldsymbol{M_{fz}(C) = -q\,L^2/32}$
- L'inconnue peut être un moment sur appui ; on écrit alors l'égalité des rotations, avec :
  - $\boldsymbol{\theta = X\,\ell/(3\,E\,I)}$
- Intérêt : moment et surtout flèche réduits. Inconvénients : sensibilité aux tassements et à la dilatation bloquée :
  - $\boldsymbol{R_C = 5\,q\,L/8 - 48\,E\,I\,\delta/L^3}$
  - $\boldsymbol{\sigma = -E\,\alpha\,\Delta T}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si la statique suffit | $h = r - 3\,p + m$ | Les formules |
| Lever un hyperstatisme de degré 1 | supprimer un appui, $y_0 + y_X = 0$ | Les formules |
| Poutre encastrée-appuyée | $R_B = 3\,q\,L/8$, $M_{fz}(0) = -q\,L^2/8$ | Exercice 2 |
| Poutre sur trois appuis | $R_C = 5\,q\,L/8$, $R_A = R_B = 3\,q\,L/16$ | Les formules |
| Poutre continue avec une charge ponctuelle | moment sur appui, $2\,X\,\ell/3 = \sum$ rotations $\times E\,I$ | Exercice 6 |
| Bras soutenu par un tirant | $T = F\,c_b\,\sin\alpha / (c_t + c_b\,\sin^2\alpha + c_a\,\cos^2\alpha)$ | Exemple travaillé |
| Effet d'un tassement | $R_C = 5\,q\,L/8 - 48\,E\,I\,\delta/L^3$ | Exercice 3 |
| Dilatation empêchée | $\sigma = -E\,\alpha\,\Delta T$ | Les formules |
| Appliquer les formules de la poutre sur trois appuis | $R_C = 5\,q\,L/8$, $M_{fz}(C) = -q\,L^2/32$ | Exercice 1 |
| Poutre encastrée à ses deux bouts | rotation nulle aux bouts : $M_{fz}(0) = -q\,L^2/12$, flèche $q\,L^4/(384\,E\,I)$ | Exercice 4 |
| Partager une charge entre deux poutres croisées | même flèche : part proportionnelle à la raideur $48\,E\,I/L^3$ | Exercice 5 |
| Appui qui se dilate ou s'écrase | compatibilité avec $\alpha\,H\,\Delta\theta - R\,H/(E\,S)$, puis contrôle du soulèvement | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : poutres hyperstatiques (p. 51 et 52), réaction surabondante par l'énergie (p. 63).
- [Djibrilla Noma, *Dimensionnement des structures*, IUT Lyon 1 (PDF)](https://moodle.univ-lyon1.fr/pluginfile.php/2643754/mod_folder/content/0/CM_S2_DDS_25-26.pdf) : degré d'hyperstatisme (p. 91 et 92), intérêt des structures hyperstatiques (p. 93), poutre encastrée aux deux bouts (p. 94 à 98).
- [Catalogue Stad des profilés IPE (moments quadratiques, modules de flexion)](https://www.stad.fr/types-profils-ipe)
- [Eurocode Applied — propriétés de calcul de l'acier, EN 1993-1-1 § 3.2.6](https://cdn.eurocodeapplied.com/design/en1993/steel-design-properties)

## Vidéos et liens

- [Vidéo — Bertrand Galy : résoudre une structure hyperstatique de degré 1 par superposition](https://www.youtube.com/watch?v=vpM9DcnUouY)
- [Vidéo — Ismail Haouach : méthode des trois moments, calcul des réactions](https://www.youtube.com/watch?v=fIQiaDyAHDc)
- [Vidéo — Omar Cherkaoui : étudier une poutre hyperstatique](https://www.youtube.com/watch?v=DznftFZkpD8)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
