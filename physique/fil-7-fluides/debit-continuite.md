---
id: Timmy-PHY-FLU-DCON-001
titre: Débit et continuité
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, fluides, débit volumique, vitesse moyenne, équation de continuité, conduite, pompe, temps de cycle]
metiers: [Maintenance, Conception mécanique et calcul, Automatisme]
ordre: 2
resume: Le débit est le volume de fluide qui traverse une section chaque seconde, Q = S × v. Un liquide se comprime très peu, donc ce qui entre dans une conduite pleine en ressort, S1 v1 = S2 v2. On en tire le diamètre d'une conduite, le partage d'un débit entre deux branches et la durée d'une course de vérin.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression et statique des fluides](pression-statique-fluides.md) (1ère) et [vitesse instantanée](../fil-2-mouvement/mouvement-vitesse-instantanee.md) · outil mathématique : [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : [puissance hydraulique et vérins](puissance-hydraulique-verins.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · « Mouvement et interactions », partie « Modéliser l'écoulement d'un fluide » : débit volumique d'un fluide incompressible, conservation du débit

**À la fin de ce cours, vous saurez :**

- convertir un débit et calculer une vitesse dans une conduite (exercices 1 et 2) ;
- choisir un diamètre pour ne pas dépasser une vitesse limite (exercices 2 et 4) ;
- utiliser la conservation du débit, dans une conduite ou à un partage (exercices 3, 4 et 5) ;
- calculer la durée d'une course de vérin et d'un cycle (exercice 6) ;
- suivre le niveau d'une cuve par un bilan de volume (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Ouvrez un robinet au-dessus d'un seau : plus il se remplit vite, plus le débit est grand. Pincez le bout d'un tuyau d'arrosage : l'eau sort plus vite. Ce cours explique ces deux observations, puis s'en sert pour les circuits d'huile de l'atelier.

**Place dans les programmes.** Le débit volumique et sa conservation sont au programme de la spécialité physique-chimie de Terminale générale. Ils ne sont ni au programme de Seconde, ni à celui de Première, qui étudie les fluides au repos. Les conduites qui se partagent, les vérins et la cavitation sont ajoutés par ce cours.

## Le débit : un volume par seconde

<!-- zone-niveau debit-volumique : Seconde → Terminale -->
::: niveau Seconde
Une pompe hydraulique pousse de l'huile dans un tuyau. Pour dire « combien » d'huile elle envoie, on compte le **volume** qui passe en un point du tuyau pendant une durée donnée : c'est le **débit**.

Une pompe de 15 L/min envoie 15 litres d'huile chaque minute, soit $15 / 60 = 0{,}25$ L chaque seconde, c'est-à-dire 250 cm³. Comme 1 L = $10^{-3}$ m³, cela fait $2{,}5 \times 10^{-4}$ m³ par seconde, noté m³/s.

On relie ce débit à la **vitesse** de l'huile. Un tube de diamètre intérieur 12 mm a un rayon de 0,6 cm. Sa **section**, l'aire du disque intérieur, vaut $\pi \times 0{,}6^2 \approx 1{,}131$ cm². L'huile y avance à ≈ 2,21 m/s, soit ≈ 221 cm chaque seconde.

En une seconde, une « colonne » d'huile longue de ≈ 221 cm passe donc devant un repère fixe. C'est un cylindre : son volume est l'aire de la base fois la longueur, $1{,}131 \times 221 \approx 250$ cm³. On retrouve le débit de la pompe.

Le débit vaut donc la section du tube multipliée par la vitesse de l'huile. Cette vitesse est une moyenne : contre la paroi, l'huile va moins vite qu'au centre du tube.
:::

::: niveau Première
Le cours sur la [pression et la statique des fluides](pression-statique-fluides.md) étudie un fluide **au repos**. Ici, le fluide **s'écoule** dans une conduite. Le volume qui traverse une section de la conduite chaque seconde est le **débit volumique** $Q$, en m³/s.

Les catalogues de pompes le donnent en L/min : 15 L/min valent $15 \times 10^{-3} / 60 = 2{,}5 \times 10^{-4}$ m³/s, soit 250 cm³ par seconde.

En une seconde, le fluide qui franchit une section de surface $S$ avance d'une longueur égale à la valeur $v$ de sa vitesse. Il occupe un cylindre de volume $S \times v$. D'où $Q = S \times v$.

Ici, $v$ est la vitesse moyenne du fluide dans la section, car il va plus vite au centre que contre la paroi. Dans un tube de diamètre intérieur 12 mm, $S \approx 1{,}131 \times 10^{-4}$ m², et les 15 L/min avancent à $v = Q / S \approx 2{,}21$ m/s.
:::

::: niveau Terminale
Le **débit volumique** $Q$ est le volume de fluide qui traverse une section en une seconde. On l'exprime en m³/s dans les calculs, en L/min sur les catalogues de pompes : 15 L/min valent $2{,}5 \times 10^{-4}$ m³/s.

En une seconde, le fluide qui franchit une section de surface $S$ avance d'une longueur égale à la valeur de sa vitesse $v$. Il occupe un volume $S \times v$. D'où $Q = S \times v$.

Le fluide va plus vite au centre d'un tube que contre la paroi : $v$ est la **vitesse moyenne** dans la section, celle qui donne le bon débit.
:::

::: facile
Le débit dit combien de liquide passe chaque seconde.
À l'atelier, on le donne souvent en litres par minute.
Une pompe donne 15 litres par minute.
Elle remplit un seau de 10 litres en 40 secondes.
:::

## La continuité : ce qui entre ressort

<!-- zone-niveau conservation-debit : Seconde → Terminale -->
::: niveau Seconde
Un liquide se comprime très peu : un litre d'huile poussé dans un tuyau occupe toujours presque un litre. Dans un tuyau plein et sans fuite, ce qui entre par un bout ressort donc par l'autre. Chaque seconde, le **même volume** d'huile passe en chaque point du tuyau : le débit se conserve.

Prenons un tube de diamètre 40 mm, donc de rayon 2 cm. Sa section vaut $\pi \times 2^2 \approx 12{,}57$ cm². L'huile y avance à 1 m/s, soit 100 cm par seconde. Il passe chaque seconde $12{,}57 \times 100 \approx 1\,257$ cm³, soit ≈ 1,26 L.

Ce tube se raccorde à un tube de diamètre 20 mm, de rayon 1 cm et de section $\pi \times 1^2 \approx 3{,}14$ cm². Le rayon est divisé par 2, donc la section est divisée par 4 : l'aire d'un disque varie comme le carré du rayon.

Les mêmes ≈ 1 257 cm³ doivent y passer chaque seconde. La colonne d'huile est longue de $1\,257 / 3{,}14 \approx 400$ cm : l'huile va à 4 m/s. Une section divisée par 4 donne une vitesse multipliée par 4.
:::

::: niveau Première
En Première, la loi fondamentale de la statique des fluides s'applique à un fluide **incompressible** : son volume ne change pas quand on le pousse. On garde ce modèle pour l'huile qui s'écoule. Dans une conduite pleine et sans fuite, le débit volumique est donc le **même dans chaque section**.

Avec $Q = S \times v$, cela s'écrit $S_1 \, v_1 = S_2 \, v_2$ : si la conduite se rétrécit, la vitesse du fluide augmente.

Un tube de diamètre 40 mm, où l'huile avance à 1 m/s, se raccorde à un tube de diamètre 20 mm. Le diamètre est divisé par 2, donc la section est divisée par 4 : elle passe de ≈ 12,57 cm² à ≈ 3,14 cm².

La vitesse est multipliée par 4 : elle passe à 4 m/s. Le débit vaut ≈ 1,26 L/s dans les deux tubes.
:::

::: niveau Terminale
Un liquide se comprime très peu : on le dit **incompressible**. L'écoulement est en **régime permanent** quand la vitesse en chaque point ne change pas au cours du temps. Dans une conduite pleine et sans fuite, le débit est alors le **même dans chaque section**.

Si la conduite se rétrécit, le fluide accélère. Une section divisée par 4 donne une vitesse multipliée par 4.
:::

![Continuité dans une conduite qui se rétrécit : dans le tube de diamètre 40 mm, l'huile avance à 1 m/s ; dans le tube de diamètre 20 mm, de section 4 fois plus petite, elle avance à 4 m/s ; le débit, ≈ 1,26 L/s, est le même partout](img/deb-tube.svg)

```mermaid
flowchart TB
    A["Tube Ø 40<br/>v = 1 m/s"] --> B["Même débit<br/>≈ 1,26 L/s"]
    B --> C["Tube Ø 20<br/>v = 4 m/s"]
```

::: facile
Dans un tuyau plein, l'huile qui entre doit ressortir.
Si le tuyau devient étroit, l'huile va plus vite.
Le volume qui passe chaque seconde reste le même.
:::

## Série et parallèle

<!-- zone-niveau noeuds-serie-parallele : Seconde → Terminale -->
::: niveau Seconde
Dans un circuit électrique, la **loi des nœuds** dit que les courants qui arrivent à un nœud et ceux qui en partent ont la même somme. Un circuit hydraulique suit une règle de même forme, avec les débits à la place des intensités.

Quand un tuyau se divise en deux branches, l'huile se partage sans se perdre. Les débits des deux branches **s'ajoutent** pour redonner le débit d'arrivée. Une ligne de 25 L/min se partage par exemple en 15 L/min et 10 L/min, car $15 + 10 = 25$.

Des dipôles en série sont traversés par le même courant. De même, des éléments hydrauliques placés l'un derrière l'autre sont traversés par le même débit.
:::

::: niveau Première
Quand une conduite se divise, le liquide incompressible se répartit entre les branches sans se perdre. Les débits des branches **s'ajoutent** pour redonner le débit d'arrivée : $Q = Q_1 + Q_2$. Une ligne de 25 L/min se partage par exemple en 15 L/min et 10 L/min.

C'est la même forme que la loi des nœuds, vue en Seconde pour les intensités électriques. Des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit.
:::

::: niveau Terminale
Quand une conduite se divise, les débits des branches **s'ajoutent** pour redonner le débit d'arrivée. C'est la **loi des nœuds**, la même qu'en électricité pour les intensités. Elle découle de la conservation du débit.

Des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit.
:::

![Loi des nœuds hydraulique : au nœud, une ligne de 25 L/min se partage en deux branches parallèles de 15 L/min et de 10 L/min ; les débits des branches s'ajoutent, 25 = 15 + 10](img/deb-noeud.svg)

> **À retenir** : rétrécir une conduite sans changer le débit augmente la vitesse. Les frottements, qui font chuter la pression, et le bruit augmentent aussi.

::: facile
Un tuyau se partage en 2 tuyaux.
On ajoute les débits des 2 petits tuyaux.
On retrouve le débit du départ.
:::

# Les formules

Dans toute cette partie, le fluide est incompressible, l'écoulement est permanent, et la conduite est pleine et sans fuite.

## Débit et vitesse

Le débit volumique est le produit de la section par la vitesse moyenne :

$$Q = S \times v$$

Pour une conduite ronde de diamètre intérieur $D$, la section est l'aire d'un disque :

$$S = \frac{\pi \, D^2}{4}$$

- $Q$ est le débit volumique, en m³/s ;
- $S$ est la section intérieure, en m² ;
- $v$ est la vitesse moyenne du fluide dans la section, en m/s ;
- $D$ est le diamètre intérieur, en m.

**Ce que cela représente.**

- **Données.** Une pompe de 15 L/min, soit $2{,}5 \times 10^{-4}$ m³/s, refoule dans un tube de diamètre intérieur 12 mm.
- **Méthode.** On calcule la section, en m², puis $v = Q / S$.
- **Résultat.** $S = \pi \times 0{,}012^2 / 4 \approx 1{,}131 \times 10^{-4}$ m² et $v \approx 2{,}21$ m/s.
- **Interprétation.** À débit donné, la vitesse varie comme l'inverse du carré du diamètre : un diamètre divisé par 2 donne une vitesse multipliée par 4.

![Signification de Q = S v : en une seconde, la colonne d'huile qui franchit une section avance de la longueur v ; son volume vaut S × v ; dans un tube de diamètre 12 mm, S ≈ 1,131 cm², à ≈ 2,21 m/s, cela fait 250 cm³ par seconde, soit 15 L/min](img/deb-colonne.svg)

::: demonstration Le débit vaut la section fois la vitesse

**Données.** Un fluide traverse une section droite de surface $S$, perpendiculaire à la conduite. Sa vitesse moyenne a pour valeur $v$.

**On cherche.** Le débit $Q$, volume qui traverse la section divisé par la durée.

**Raisonnement.** Démonstration directe : on calcule le volume passé pendant une durée $\Delta t$, puis on divise par cette durée.

**Étape 1, la longueur.** Pendant $\Delta t$, le fluide qui vient de franchir la section a avancé de $\ell = v \times \Delta t$.

**Étape 2, le volume.** Ce fluide occupe un cylindre de base $S$ et de longueur $\ell$ :

$$V = S \times \ell = S \times v \times \Delta t$$

**Étape 3, le débit.** On divise par la durée, qui se simplifie :

$$Q = \frac{V}{\Delta t} = S \times v$$

**Conclusion.** Le débit, en m³/s, est le produit de la section, en m², par la vitesse moyenne, en m/s.

**Source.** [Lise Boutenègre et Raphael Rullan, *Modélisation de l'écoulement d'un fluide*, École normale supérieure de Lyon, « Introduction au débit volumique »](https://perso.ens-lyon.fr/raphael.rullan/pperso/fichiers/LP16_Modelisation_fluide_compressed.pdf)

:::

## Le diamètre d'une conduite

On connaît le débit et la vitesse maximale $v_{\max}$. Le diamètre intérieur minimal vaut :

$$D_{\min} = \sqrt{\frac{4 \, Q}{\pi \, v_{\max}}}$$

- $Q$ est en m³/s et $v_{\max}$ en m/s ;
- $D_{\min}$ est alors en m : on le multiplie par 1 000 pour l'avoir en mm.

**Ce que cela représente.**

- **Données.** Un débit de $2{,}5 \times 10^{-4}$ m³/s et une vitesse d'au plus 4 m/s.
- **Méthode.** On remplace dans $D_{\min} = \sqrt{4 \, Q / (\pi \, v_{\max})}$.
- **Résultat.** $D_{\min} \approx 8{,}92 \times 10^{-3}$ m, soit ≈ 8,92 mm.
- **Interprétation.** On choisit toujours un tube au-dessus de cette valeur, jamais au-dessous : un tube plus étroit donnerait une vitesse trop grande.

**Les vitesses utilisées dans ce cours.** Les exercices prennent 1,5 m/s au plus à l'aspiration et 6 m/s au plus au refoulement. Ce sont des ordres de grandeur, pas des lois : pour un vrai circuit, on suit la notice du constructeur de la pompe.

- **À l'aspiration, avant la pompe.** Si l'huile va trop vite, sa pression baisse trop et des bulles se forment. C'est la **cavitation** : elle use la pompe et fait du bruit.
- **Au refoulement, après la pompe.** Un tube étroit coûte moins cher et prend moins de place, mais il freine davantage l'huile. On cherche un compromis.

::: demonstration Le plus petit diamètre pour une vitesse limite

**Données.** Une conduite ronde de diamètre intérieur $D$ reçoit un débit $Q$. La vitesse ne doit pas dépasser $v_{\max}$. Ces grandeurs sont positives.

**On cherche.** Le plus petit diamètre possible.

**Raisonnement.** Démonstration directe : on exprime la vitesse avec le diamètre, puis on isole le diamètre dans la condition.

:::: calcul Isoler le diamètre
- [3] On écrit $v = Q / S$ avec $S = \pi D^2 / 4$ :

  $$v = \frac{4 \, Q}{\pi \, D^2}$$

- [4] La condition est $v \leq v_{\max}$ :

  $$\frac{4 \, Q}{\pi \, D^2} \leq v_{\max}$$

- [4] On multiplie par $D^2$ et on divise par $v_{\max}$, qui sont positifs :

  $$D^2 \geq \frac{4 \, Q}{\pi \, v_{\max}}$$

- [1] La fonction racine carrée est croissante, elle garde le sens de l'inégalité :

  $$D \geq \sqrt{\frac{4 \, Q}{\pi \, v_{\max}}}$$

::::

**Conclusion.** Le diamètre, en m, doit être au moins égal à $D_{\min} = \sqrt{4 \, Q / (\pi \, v_{\max})}$.

**Source.** [Lise Boutenègre et Raphael Rullan, *Modélisation de l'écoulement d'un fluide*, École normale supérieure de Lyon, « Introduction au débit volumique », pour la relation de départ](https://perso.ens-lyon.fr/raphael.rullan/pperso/fichiers/LP16_Modelisation_fluide_compressed.pdf)

:::

## La conservation du débit

Entre deux sections 1 et 2 d'une même conduite, le débit est le même. C'est l'**équation de continuité** :

$$S_1 \, v_1 = S_2 \, v_2$$

- $S_1$ et $S_2$ sont les deux sections, dans la même unité ;
- $v_1$ et $v_2$ sont les vitesses moyennes dans ces sections, dans la même unité.

Pour deux conduites rondes, on passe directement d'un diamètre à l'autre :

$$v_2 = v_1 \times \left(\frac{D_1}{D_2}\right)^2$$

**Ce que cela représente.**

- **Données.** Un tube de 40 mm, où l'huile va à 1 m/s, se raccorde à un tube de 20 mm.
- **Méthode.** On applique $v_2 = v_1 \times (D_1 / D_2)^2$.
- **Résultat.** $v_2 = 1 \times (40 / 20)^2 = 4$ m/s ; le débit vaut $Q = S_1 \, v_1 \approx 12{,}57 \times 10^{-4} \times 1 \approx 1{,}26 \times 10^{-3}$ m³/s, soit ≈ 1,26 L/s.
- **Interprétation.** La continuité est un bilan de volume : rien ne se crée ni ne se perd entre deux sections.

::: demonstration Ce qui entre ressort

**Données.** Une conduite pleine et sans fuite, de section $S_1$ à l'entrée et $S_2$ à la sortie. Le fluide est incompressible et l'écoulement est permanent.

**On cherche.** Le lien entre les vitesses moyennes $v_1$ et $v_2$.

**Raisonnement.** Démonstration directe : on fait le bilan du volume contenu entre les deux sections pendant une durée $\Delta t$.

**Étape 1, ce qui entre et ce qui sort.** D'après la relation $Q = S \times v$, il entre un volume $S_1 \, v_1 \, \Delta t$ et il sort un volume $S_2 \, v_2 \, \Delta t$.

**Étape 2, le bilan.** La conduite reste pleine et le fluide ne se comprime pas. Le volume contenu entre les deux sections ne change donc pas :

$$S_1 \, v_1 \, \Delta t = S_2 \, v_2 \, \Delta t$$

**Étape 3, simplifier.** On divise les deux membres par $\Delta t$, qui n'est pas nul :

$$S_1 \, v_1 = S_2 \, v_2$$

**Étape 4, passer aux diamètres.** On remplace chaque section par $\pi D^2 / 4$, puis on divise les deux membres par $\pi D_2^2 / 4$ :

$$v_2 = v_1 \times \frac{D_1^2}{D_2^2} = v_1 \times \left(\frac{D_1}{D_2}\right)^2$$

**Conclusion.** Le débit, en m³/s, est le même dans les deux sections : la vitesse et la section sont inversement proportionnelles.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la masse : exemple »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## Le partage d'un débit

Quand une conduite se divise en deux branches, la **loi des nœuds** donne :

$$Q = Q_1 + Q_2$$

- $Q$ est le débit qui arrive au point de partage, le **nœud** ;
- $Q_1$ et $Q_2$ sont les débits des deux branches, dans la même unité que $Q$.

**Ce que cela représente.**

- **Données.** Une ligne de 25 L/min se partage ; une branche reçoit 15 L/min.
- **Méthode.** On isole le débit inconnu : $Q_2 = Q - Q_1$.
- **Résultat.** $Q_2 = 25 - 15 = 10$ L/min.
- **Interprétation.** La loi donne la somme des débits, pas leur partage : il faut connaître ou mesurer le débit d'une branche.

::: demonstration La loi des nœuds pour les débits

**Données.** Une conduite de débit $Q$ se divise en deux branches de débits $Q_1$ et $Q_2$. Le fluide est incompressible, le nœud est plein et sans fuite.

**On cherche.** Le lien entre les trois débits.

**Raisonnement.** Démonstration directe : on fait le bilan de volume du nœud pendant une durée $\Delta t$, avec une entrée et deux sorties.

**Étape 1, les volumes.** Pendant $\Delta t$, il entre $Q \, \Delta t$ et il sort $Q_1 \, \Delta t$ d'un côté, $Q_2 \, \Delta t$ de l'autre.

**Étape 2, le bilan.** Le volume de fluide contenu dans le nœud ne change pas :

$$Q \, \Delta t = Q_1 \, \Delta t + Q_2 \, \Delta t$$

**Étape 3, simplifier.** On divise tous les termes par $\Delta t$ :

$$Q = Q_1 + Q_2$$

**Conclusion.** Le débit d'arrivée, en m³/s, est la somme des débits des branches. Avec plus de deux branches, on ajoute tous les débits de sortie.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la masse : exemple », pour le bilan d'un volume fixe](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## La durée d'une course de vérin

Un vérin est un cylindre fermé où l'huile pousse un piston. La pompe remplit la chambre ; la course dure :

$$t = \frac{S \times d}{Q}$$

- $S$ est la surface du piston du côté où l'huile arrive, en m² ;
- $d$ est la course, la distance parcourue par le piston, en m ;
- $Q$ est le débit envoyé dans la chambre, en m³/s ;
- $t$ est la durée de la course, en s.

Avec $S$ en cm², $d$ en cm et $Q$ en cm³/s, la durée est aussi en secondes.

**Les deux côtés du piston.** Quand la tige sort, l'huile pousse sur le disque entier, la **face pleine**. Quand la tige rentre, elle pousse sur un anneau, la **face annulaire** : la tige occupe le centre. Avec un piston de diamètre $D$ et une tige de diamètre $D_t$, cette surface vaut :

$$S_{\text{ann}} = \frac{\pi \, (D^2 - D_t^2)}{4}$$

**Ce que cela représente.**

- **Données.** Un piston de 50 cm² parcourt 20 cm ; la pompe envoie 250 cm³/s.
- **Méthode.** On divise le volume de la chambre par le débit : $t = S \times d / Q$.
- **Résultat.** $t = 50 \times 20 / 250 = 4$ s.
- **Interprétation.** La pression ne figure pas dans la formule. Elle doit seulement suffire à pousser la charge ; c'est le débit qui fixe la durée.

::: demonstration La durée d'une course

**Données.** Un piston de surface $S$ parcourt une distance $d$. Toute l'huile de la pompe, de débit constant $Q$, entre dans la chambre. L'huile est incompressible et il n'y a pas de fuite.

**On cherche.** La durée $t$ de la course.

**Raisonnement.** Démonstration directe : le volume libéré par le piston est rempli par l'huile de la pompe.

**Étape 1, le volume libéré.** Le piston libère un volume de base $S$ et de longueur $d$ : $V = S \times d$.

**Étape 2, le volume fourni.** Pendant la durée $t$, la pompe fournit $V = Q \times t$.

**Étape 3, égaler, puis isoler.** Les deux volumes sont égaux :

$$Q \times t = S \times d$$

On divise les deux membres par $Q$, qui n'est pas nul :

$$t = \frac{S \times d}{Q}$$

**Conclusion.** La durée, en s, est le volume de la chambre, en m³, divisé par le débit, en m³/s.

**Source.** [Lise Boutenègre et Raphael Rullan, *Modélisation de l'écoulement d'un fluide*, École normale supérieure de Lyon, « Introduction au débit volumique », pour la définition du débit](https://perso.ens-lyon.fr/raphael.rullan/pperso/fichiers/LP16_Modelisation_fluide_compressed.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $Q$ | débit volumique, en m³/s ; 1 L/min $\approx 1{,}667 \times 10^{-5}$ m³/s | pompe de 15 L/min |
| $S$ | section intérieure de la conduite, ou surface du piston, en m² | Ø 12 mm : ≈ 1,131 cm² |
| $v$ | vitesse moyenne du fluide, en m/s | ≈ 2,21 m/s dans un tube de 12 mm |
| $D$, $D_t$ | diamètre intérieur d'une conduite ou d'un cylindre ; diamètre de la tige, en m | tube Ø 12 ; tige Ø 56 |
| $d$ | course d'un vérin, en m | 200 mm |
| $V$ | volume de fluide, en m³ ; 1 L $= 10^{-3}$ m³ | réservoir de 120 L |
| $t$, $\Delta t$ | durée, en s | course de vérin : 4 s |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Débit et<br/>continuité (Tle)"]
    V["Vitesse<br/>instantanée (fil 2)"] --> N
    I["Intégrales<br/>(mathématiques)"] --> N
    N --> H["Puissance hydraulique<br/>et vérins (BUT)"]
    N --> E["Bilans de<br/>puissance (fil 3)"]
    click S href "pression-statique-fluides.md"
    click V href "../fil-2-mouvement/mouvement-vitesse-instantanee.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click H href "puissance-hydraulique-verins.md"
    click E href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
```

La [statique des fluides](pression-statique-fluides.md) donnait la force d'un vérin ; le débit donne sa vitesse. Au BUT, le débit multiplié par la pression donne la [puissance hydraulique](puissance-hydraulique-verins.md).

En [mécanique](../fil-2-mouvement/mouvement-vitesse-instantanee.md), une vitesse moyenne se calcule sur une durée. Ici, $v$ est une moyenne sur la **section**, à un instant donné. Après la Terminale, on calcule cette moyenne avec une [intégrale](../../mathematiques/fil-1-linearite/integrales.md) : le débit est l'intégrale de la vitesse sur la section.

La continuité est un bilan de volume, comme les [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md) sont des bilans d'énergie : ce qui entre est égal à ce qui sort, pertes comprises.

# Exemple travaillé

**Une pompe de 15 L/min refoule vers un vérin.** On veut une vitesse de 4 m/s au plus dans la conduite. Le magasin a des tubes de diamètre intérieur 8, 12 et 16 mm. Lequel choisir ?

**Étape 1, le débit en m³/s.** 15 L valent $15 \times 10^{-3}$ m³ et 1 min vaut 60 s :

$$Q = \frac{15 \times 10^{-3}}{60} = 2{,}5 \times 10^{-4} \text{ m}^3/\text{s}$$

**Étape 2, la section minimale.** Comme $v = Q / S$, la vitesse reste sous 4 m/s si la section est assez grande :

$$S_{\min} = \frac{Q}{v_{\max}} = \frac{2{,}5 \times 10^{-4}}{4} = 6{,}25 \times 10^{-5} \text{ m}^2 = 0{,}625 \text{ cm}^2$$

**Étape 3, le diamètre minimal.** On isole $D$ dans $S = \pi D^2 / 4$ :

$$D_{\min} = \sqrt{\frac{4 \, S_{\min}}{\pi}} = \sqrt{\frac{4 \times 6{,}25 \times 10^{-5}}{\pi}} \approx 8{,}92 \times 10^{-3} \text{ m}$$

**Étape 4, le choix du tube.** Le tube de 8 mm est plus petit que $D_{\min} \approx 8{,}92$ mm : on le refuse. Le tube de 12 mm est le plus petit qui convient. Sa section vaut $\pi \times 0{,}012^2 / 4 \approx 1{,}131 \times 10^{-4}$ m² :

$$v = \frac{Q}{S} = \frac{2{,}5 \times 10^{-4}}{1{,}131 \times 10^{-4}} \approx 2{,}21 \text{ m/s}$$

**Étape 5, contrôler.** La vitesse serait de 4 m/s dans un tube de 8,92 mm. La conservation du débit donne $4 \times (8{,}92 / 12)^2 \approx 2{,}21$ m/s dans celui de 12 mm : on retrouve le même résultat.

![Vitesse de l'huile en fonction du diamètre de la conduite pour 15 L/min : v = 4 Q / (π D²) ; la limite de 4 m/s impose un diamètre minimal D_min ≈ 8,9 mm ; avec le tube commercial de diamètre 12 mm, v ≈ 2,21 m/s](img/deb-graphe-ex.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse chute vite quand le diamètre augmente.
- **Le point rouge.** La limite de 4 m/s est atteinte pour ≈ 8,9 mm.
- **Le point vert.** Le tube de 12 mm donne ≈ 2,21 m/s, bien sous la limite.
- **Interprétation.** Un diamètre un peu plus grand réduit beaucoup la vitesse, donc les frottements.

# Pièges classiques

> **Piège classique** : mélanger les unités. **Copie fautive :** « 15 L/min dans 1,131 cm², donc $v = 15 / 1{,}131 \approx 13{,}3$ m/s ». **Diagnostic :** des litres par minute divisés par des cm² ne donnent pas des m/s. **Correction :** on convertit en m³/s et en m², et on trouve environ 2,21 m/s.

> **Piège n°2** : croire que diviser le diamètre par 2 multiplie la vitesse par 2. **Copie fautive :** « 1 m/s en Ø 40, donc 2 m/s en Ø 20 ». **Diagnostic :** la section dépend du carré du diamètre. **Correction :** la section est divisée par 4, donc la vitesse est multipliée par 4 : 4 m/s.

> **Piège n°3** : croire qu'une pompe crée de la pression. **Diagnostic :** une pompe hydraulique envoie un débit ; la pression naît de ce qui résiste après elle, la charge ou les conduites. **Correction :** si la conduite est bouchée, la pression monte jusqu'à la casse. Un **limiteur de pression**, une soupape qui s'ouvre à une pression réglée, l'évite.

> **Piège n°4** : confondre série et parallèle. **Copie fautive :** « deux filtres l'un derrière l'autre, donc chacun reçoit la moitié du débit ». **Diagnostic :** ces filtres sont en série. **Correction :** en série, le débit est le même partout et les chutes de pression s'ajoutent. En parallèle, les débits s'ajoutent et la chute de pression est la même.

> **Piège n°5** : oublier la tige du vérin. **Copie fautive :** « même pompe et même course, donc la rentrée dure autant que la sortie ». **Diagnostic :** en rentrée, l'huile pousse sur la face annulaire, plus petite. **Correction :** la tige rentre plus vite, et l'autre chambre rejette plus d'huile que la pompe n'en fournit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remplir le réservoir d'une centrale

**Difficulté : 1/5**

On remplit le réservoir vide d'une centrale hydraulique, de 120 L, avec une pompe de transfert de 20 L/min.

1. Convertir le débit en m³/s.
2. Calculer la durée du remplissage, en minutes puis en secondes.
3. Que devient cette durée avec un débit deux fois plus grand ?

**Solution**

1. **Conversion.** 20 L valent $20 \times 10^{-3}$ m³ et 1 min vaut 60 s :

   $$Q = \frac{20 \times 10^{-3}}{60} \approx 3{,}33 \times 10^{-4} \text{ m}^3/\text{s}$$

2. **Durée.** On isole $t$ dans $Q = V / t$. Les litres et les minutes suffisent ici :

   $$t = \frac{V}{Q} = \frac{120}{20} = 6 \text{ min}$$

   La durée vaut $6 \times 60 = 360$ s.

3. **Débit doublé.** La durée est divisée par 2 : $120 / 40 = 3$ min.

![Exercice 1 : volume dans le réservoir en fonction du temps, droite de pente 20 L/min ; 120 L atteints à 6 min](img/deb-reservoir.svg)

**Sur le graphe.**

- **La droite bleue.** Le volume croît de 20 L chaque minute : la pente de la droite est le débit.
- **Le point rouge.** Le réservoir est plein à 6 min.
- **Interprétation.** Un débit deux fois plus grand donnerait une droite deux fois plus pentue et un remplissage en 3 min.

## Exercice 2 — L'aspiration de la pompe

**Difficulté : 2/5**

Une pompe aspire 15 L/min dans une conduite de diamètre intérieur 25 mm. La vitesse d'aspiration doit rester sous 1,5 m/s.

1. Calculer la vitesse d'aspiration.
2. Quel diamètre minimal respecte la limite ?
3. Un tube de 16 mm conviendrait-il ?

**Solution**

1. **Vitesse.** 15 L/min valent $2{,}5 \times 10^{-4}$ m³/s. La section vaut $S = \pi \times 0{,}025^2 / 4 \approx 4{,}91 \times 10^{-4}$ m² :

   $$v = \frac{Q}{S} = \frac{2{,}5 \times 10^{-4}}{4{,}91 \times 10^{-4}} \approx 0{,}51 \text{ m/s}$$

   C'est bien sous 1,5 m/s.

2. **Diamètre minimal.** On applique la formule du cours :

   $$D_{\min} = \sqrt{\frac{4 \, Q}{\pi \, v_{\max}}} = \sqrt{\frac{4 \times 2{,}5 \times 10^{-4}}{\pi \times 1{,}5}} \approx 0{,}0146 \text{ m}$$

   Le diamètre doit être d'au moins 14,6 mm.

3. **Tube de 16 mm.** Sa section vaut $\pi \times 0{,}016^2 / 4 \approx 2{,}011 \times 10^{-4}$ m² :

   $$v = \frac{2{,}5 \times 10^{-4}}{2{,}011 \times 10^{-4}} \approx 1{,}24 \text{ m/s}$$

   La limite est tenue, mais avec peu de marge. On garde le tube de 25 mm.

Le programme compare plusieurs tubes. Changez le débit ou la vitesse limite pour dimensionner une autre conduite.

```python run
from math import pi, sqrt

flow_rate = 15 / 1000 / 60  # débit : 15 L/min, en m³/s
max_speed = 1.5             # vitesse limite, en m/s

for diameter_mm in (12, 16, 25):
    section = pi * (diameter_mm / 1000) ** 2 / 4  # m²
    speed = flow_rate / section                   # m/s
    verdict = "accepté" if speed <= max_speed else "refusé"
    line = f"Ø {diameter_mm} mm : v = {speed:.2f} m/s, {verdict}"
    print(line.replace(".", ","))

min_diameter_mm = sqrt(4 * flow_rate / (pi * max_speed)) * 1000
line = f"diamètre minimal : {min_diameter_mm:.1f} mm"
print(line.replace(".", ","))
```

![Aspiration d'une pompe de 15 L/min : la vitesse doit rester sous 1,5 m/s ; dans la conduite de diamètre 25 mm, v ≈ 0,51 m/s ; le diamètre minimal vaut ≈ 14,6 mm ; un tube de diamètre 16 mm donnerait ≈ 1,24 m/s](img/deb-graphe-ex1.svg)

**Sur le graphe.**

- **La droite rouge.** La limite d'aspiration, 1,5 m/s.
- **Le point vert.** Le tube de 25 mm est loin sous la limite.
- **Le point orange.** Le tube de 16 mm est juste sous la limite.
- **Interprétation.** À l'aspiration, on préfère la marge : une pompe qui cavite s'use vite et fait du bruit. C'est pourquoi la conduite d'aspiration est plus grosse que celle de refoulement.

## Exercice 3 — La branche qui se partage

**Difficulté : 3/5**

Une ligne de 20 L/min se divise en deux branches. Dans la branche A, de diamètre intérieur 10 mm, on mesure une vitesse moyenne de 2,5 m/s. La branche B a un diamètre intérieur de 8 mm.

1. Quel débit passe dans la branche A ?
2. Quel débit passe dans la branche B ?
3. À quelle vitesse l'huile circule-t-elle dans la branche B ?

**Solution**

1. **Branche A.** Sa section vaut $S_A = \pi \times 0{,}010^2 / 4 \approx 7{,}854 \times 10^{-5}$ m² :

   $$Q_A = S_A \, v_A = 7{,}854 \times 10^{-5} \times 2{,}5 \approx 1{,}963 \times 10^{-4} \text{ m}^3/\text{s}$$

   Un m³/s vaut 60 000 L/min. Donc $Q_A \approx 1{,}963 \times 10^{-4} \times 60\,000 \approx 11{,}78$ L/min.

2. **Branche B, débit.** La loi des nœuds donne :

   $$Q_B = Q - Q_A \approx 20 - 11{,}78 = 8{,}22 \text{ L/min}$$

   En m³/s, $Q_B \approx 8{,}22 / 60\,000 \approx 1{,}370 \times 10^{-4}$.

3. **Branche B, vitesse.** Sa section vaut $S_B = \pi \times 0{,}008^2 / 4 \approx 5{,}027 \times 10^{-5}$ m² :

   $$v_B = \frac{Q_B}{S_B} = \frac{1{,}370 \times 10^{-4}}{5{,}027 \times 10^{-5}} \approx 2{,}73 \text{ m/s}$$

```python run
from math import pi

TO_L_PER_MIN = 60_000  # 1 m³/s vaut 60 000 L/min

total_flow = 20                # débit de la ligne, en L/min
diameter_a, speed_a = 10, 2.5  # branche A : mm, m/s
diameter_b = 8                 # branche B : mm

section_a = pi * (diameter_a / 1000) ** 2 / 4  # m²
section_b = pi * (diameter_b / 1000) ** 2 / 4  # m²
flow_a = section_a * speed_a * TO_L_PER_MIN    # L/min
flow_b = total_flow - flow_a                   # loi des nœuds
speed_b = flow_b / TO_L_PER_MIN / section_b    # m/s

print(f"branche A : {flow_a:.2f} L/min".replace(".", ","))
print(f"branche B : {flow_b:.2f} L/min".replace(".", ","))
print(f"vitesse dans B : {speed_b:.2f} m/s".replace(".", ","))
```

![Ligne de 20 L/min partagée en deux branches : la branche A, de diamètre 10 mm, où l'huile va à 2,5 m/s, reçoit ≈ 11,78 L/min ; la branche B, de diamètre 8 mm, reçoit le reste, ≈ 8,22 L/min, à ≈ 2,73 m/s](img/deb-graphe-ex2.svg)

**Sur le schéma.**

- **La branche A.** La mesure de vitesse donne son débit, ≈ 11,78 L/min.
- **La branche B.** Elle reçoit le reste, ≈ 8,22 L/min.
- **Interprétation.** La loi des nœuds sert aussi de contrôle. Si l'on mesurait les deux débits et que leur somme soit sous 20 L/min, il y aurait une fuite ou une erreur de mesure.

## Exercice 4 — La réduction de la ligne de refoulement

**Difficulté : 3/5**

Une ligne de refoulement de diamètre intérieur 16 mm transporte 30 L/min. Pour passer près d'un bâti, on envisage de la réduire à 10 mm sur un tronçon. La vitesse ne doit pas dépasser 6 m/s.

1. Calculer la vitesse dans le tube de 16 mm.
2. Calculer la vitesse dans le tronçon de 10 mm. La réduction est-elle acceptable ?
3. Calculer la vitesse dans un tronçon de 12 mm. Conclure.

**Solution**

1. **Tube de 16 mm.** $Q = 30 \times 10^{-3} / 60 = 5 \times 10^{-4}$ m³/s et $S_1 = \pi \times 0{,}016^2 / 4 \approx 2{,}0106 \times 10^{-4}$ m² :

   $$v_1 = \frac{Q}{S_1} = \frac{5 \times 10^{-4}}{2{,}0106 \times 10^{-4}} \approx 2{,}487 \text{ m/s}$$

   La vitesse vaut ≈ 2,49 m/s. On garde 2,487 pour la suite.

2. **Tronçon de 10 mm.** Le débit se conserve :

   $$v_2 = v_1 \times \left(\frac{D_1}{D_2}\right)^2 = 2{,}487 \times \left(\frac{16}{10}\right)^2 \approx 6{,}37 \text{ m/s}$$

   C'est plus que 6 m/s : la réduction à 10 mm est refusée.

3. **Tronçon de 12 mm.** On applique la même relation :

   $$v_3 = v_1 \times \left(\frac{D_1}{D_3}\right)^2 = 2{,}487 \times \left(\frac{16}{12}\right)^2 \approx 4{,}42 \text{ m/s}$$

   C'est sous 6 m/s : on peut réduire à 12 mm, pas à 10 mm.

Le programme refait le calcul pour les trois tubes. Changez le débit ou la limite pour étudier une autre ligne.

```python run
from math import pi

flow_rate = 30 / 1000 / 60  # débit : 30 L/min, en m³/s
max_speed = 6               # vitesse limite, en m/s

for diameter_mm in (16, 12, 10):
    section = pi * (diameter_mm / 1000) ** 2 / 4  # m²
    speed = flow_rate / section                   # m/s
    verdict = "acceptable" if speed <= max_speed else "trop rapide"
    line = f"Ø {diameter_mm} mm : v = {speed:.2f} m/s, {verdict}"
    print(line.replace(".", ","))
```

![Exercice 4 : vitesse de l'huile à 30 L/min en fonction du diamètre intérieur, v = 4 Q / (π D²) ; 2,49 m/s pour 16 mm, 4,42 m/s pour 12 mm, 6,37 m/s pour 10 mm ; limite de 6 m/s](img/deb-reduction.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse croît très vite quand le diamètre diminue : elle varie comme $1 / D^2$.
- **La ligne pointillée.** C'est la limite de l'énoncé, 6 m/s.
- **Interprétation.** Entre 12 et 10 mm, la courbe franchit la limite : 12 mm est le plus petit diamètre acceptable des deux.

## Exercice 5 — Les buses d'arrosage de coupe

**Difficulté : 4/5**

La pompe d'arrosage d'un tour débite 4 L/min de liquide de coupe, partagés également entre 3 buses identiques de diamètre de sortie 2 mm. On suppose que le jet se disperse en brouillard au-delà de 10 m/s, ce qu'on veut éviter.

1. Calculer le débit de chaque buse, puis la vitesse du jet à la sortie.
2. Une buse se bouche, et la pompe garde son débit. Calculer la nouvelle vitesse des jets.
3. Quel débit de pompe ne faut-il pas dépasser pour rester sous 10 m/s avec une buse bouchée ?

**Solution**

1. **Trois buses.** Chaque buse reçoit $4 / 3 \approx 1{,}33$ L/min, soit :

   $$Q_1 = \frac{4 \times 10^{-3}}{3 \times 60} \approx 2{,}22 \times 10^{-5} \text{ m}^3/\text{s}$$

   La sortie d'une buse a une section $S = \pi \times 0{,}002^2 / 4 \approx 3{,}14 \times 10^{-6}$ m² :

   $$v = \frac{Q_1}{S} = \frac{2{,}22 \times 10^{-5}}{3{,}14 \times 10^{-6}} \approx 7{,}07 \text{ m/s}$$

2. **Deux buses.** Chaque buse reçoit 2 L/min au lieu de $4 / 3$, soit 1,5 fois plus. La section ne change pas, donc la vitesse est multipliée par 1,5 : $1{,}5 \times 7{,}07 \approx 10{,}6$ m/s. C'est plus que 10 m/s : les jets se dispersent.

3. **Débit à ne pas dépasser.** Avec 2 buses ouvertes à 10 m/s :

   $$Q = 2 \times S \times v_{\max} = 2 \times 3{,}14 \times 10^{-6} \times 10 = 6{,}28 \times 10^{-5} \text{ m}^3/\text{s}$$

   Cela fait $6{,}28 \times 10^{-5} \times 60\,000 \approx 3{,}77$ L/min. On règle donc un peu au-dessous, par exemple 3,7 L/min.

::: demonstration

**Données.** Une pompe de débit $Q$ alimente $n$ buses ouvertes, toutes de section $S$. La vitesse des jets ne doit pas dépasser $v_{\max}$.

**On cherche.** Le débit maximal de la pompe, pour un nombre quelconque de buses ouvertes.

**Raisonnement.** Démonstration directe : la loi des nœuds donne le débit d'une buse, puis on écrit la condition sur la vitesse.

**Étape 1, le débit d'une buse.** Les $n$ débits sont égaux et leur somme vaut $Q$ : chaque buse reçoit $Q / n$.

**Étape 2, la vitesse du jet.** On divise ce débit par la section de sortie :

$$v = \frac{Q}{n \, S}$$

**Étape 3, la condition.** On veut $v \leq v_{\max}$. On multiplie les deux membres par $n \, S$, qui est positif :

$$Q \leq n \times S \times v_{\max}$$

**Conclusion.** Le débit maximal est proportionnel au nombre de buses ouvertes. Il vaut ≈ 5,65 L/min avec 3 buses et ≈ 3,77 L/min avec 2.

:::

```python run
from math import pi

pump_flow = 4        # débit de la pompe, en L/min
nozzle_diameter = 2  # diamètre de sortie d'une buse, en mm
max_speed = 10       # vitesse limite du jet, en m/s

section = pi * (nozzle_diameter / 1000) ** 2 / 4  # m²
for open_nozzles in (3, 2):
    speed = pump_flow / 60_000 / open_nozzles / section
    max_flow = open_nozzles * section * max_speed * 60_000
    line = f"{open_nozzles} buses : v = {speed:.2f} m/s, "
    line += f"débit maximal {max_flow:.2f} L/min"
    print(line.replace(".", ","))
```

![Exercice 5 : vitesse des jets en fonction du débit de la pompe ; avec 3 buses, 7,07 m/s à 4 L/min ; avec 2 buses, 10,6 m/s à 4 L/min ; limite de 10 m/s atteinte à 3,77 L/min avec 2 buses](img/deb-buses.svg)

**Sur le graphe.**

- **Les deux droites.** La vitesse est proportionnelle au débit ; avec 2 buses, la pente est 1,5 fois plus forte.
- **Les points à 4 L/min.** 7,07 m/s avec 3 buses, 10,6 m/s avec 2.
- **Interprétation.** La droite des 2 buses croise la limite vers 3,77 L/min : un réglage au-dessous protège même si une buse se bouche.

## Exercice 6 — Le cycle de la presse

**Difficulté : 4/5**

La presse du cours sur la [pression et la statique des fluides](pression-statique-fluides.md) a un vérin de diamètre 100 mm. Sa tige a un diamètre de 56 mm et sa course vaut 200 mm. Chaque cycle comprend la sortie de la tige, 3 s de travail, puis la rentrée.

On veut un cycle de 10 s au plus. La ligne de refoulement a un diamètre intérieur de 12 mm. Tout le débit de la pompe va au vérin pendant les courses, et on néglige les fuites.

![Circuit de la presse pendant la sortie de la tige : une pompe aspire l'huile du réservoir et la refoule dans une ligne de diamètre 12 mm vers un distributeur, qui alimente la face pleine du vérin de diamètre 100 mm, tige 56 mm, course 200 mm ; l'huile chassée du côté de la tige repasse par le distributeur et retourne au réservoir](img/deb-montage.svg)

Le **distributeur** est la vanne qui envoie l'huile d'un côté ou de l'autre du piston.

1. Calculer la surface de la face pleine et celle de la face annulaire.
2. Avec une pompe de 15 L/min, calculer les durées de sortie et de rentrée, puis la durée du cycle.
3. Quel débit minimal faut-il pour un cycle de 10 s ?
4. On choisit une pompe de 25 L/min. Calculer la durée du cycle et la vitesse dans la ligne.
5. Pendant la rentrée, quel débit sort de la chambre côté face pleine ?

**Solution**

1. **Surfaces.** On travaille en cm. La face pleine vaut $S = \pi \times 10^2 / 4 \approx 78{,}54$ cm². On retire la section de la tige pour la face annulaire :

   $$S_{\text{ann}} = \frac{\pi \times (10^2 - 5{,}6^2)}{4} \approx 53{,}91 \text{ cm}^2$$

2. **Pompe de 15 L/min.** Elle envoie 250 cm³/s. Les volumes à remplir valent $78{,}54 \times 20 \approx 1\,571$ cm³ en sortie et $53{,}91 \times 20 \approx 1\,078$ cm³ en rentrée.

   - Sortie : $1\,571 / 250 \approx 6{,}28$ s.
   - Rentrée : $1\,078 / 250 \approx 4{,}31$ s.
   - Cycle : $6{,}28 + 3 + 4{,}31 \approx 13{,}6$ s, trop long.

3. **Débit minimal.** Il reste $10 - 3 = 7$ s pour les deux courses :

   $$Q_{\min} = \frac{1\,571 + 1\,078}{7} \approx 378{,}4 \text{ cm}^3/\text{s}$$

   Un cm³/s vaut 0,06 L/min : il faut au moins $378{,}4 \times 0{,}06 \approx 22{,}71$ L/min.

4. **Pompe de 25 L/min.** Elle envoie $25\,000 / 60 \approx 416{,}7$ cm³/s.

   - Sortie : $1\,571 / 416{,}7 \approx 3{,}77$ s.
   - Rentrée : $1\,078 / 416{,}7 \approx 2{,}59$ s.
   - Cycle : $3{,}77 + 3 + 2{,}59 = 9{,}36$ s, sous les 10 s demandées.
   - Vitesse dans la ligne, de section 1,131 cm² : $416{,}7 / 1{,}131 \approx 368$ cm/s, soit ≈ 3,68 m/s.

5. **Débit chassé en rentrée.** La tige rentre à $416{,}7 / 53{,}91 \approx 7{,}73$ cm/s. La face pleine chasse donc $78{,}54 \times 7{,}73 \approx 607$ cm³/s, soit $607 \times 0{,}06 \approx 36{,}4$ L/min. C'est plus que le débit de la pompe.

::: demonstration

**Données.** Un vérin a un piston de diamètre $D$ et une tige de diamètre $D_t$. En rentrée, la pompe envoie un débit $Q$ du côté de la tige. L'huile est incompressible.

**On cherche.** Le débit $Q_r$ chassé par la face pleine pendant la rentrée.

**Raisonnement.** Démonstration directe : les deux faces du piston avancent à la même vitesse, car elles appartiennent à la même pièce.

**Étape 1, la vitesse du piston.** Du côté de la tige, $Q = S_{\text{ann}} \times v$, donc :

$$v = \frac{Q}{S_{\text{ann}}}$$

**Étape 2, le débit chassé.** La face pleine avance à la même vitesse et pousse l'huile :

$$Q_r = S \times v = Q \times \frac{S}{S_{\text{ann}}}$$

**Étape 3, passer aux diamètres.** On remplace les deux surfaces, et le facteur $\pi / 4$ se simplifie :

$$Q_r = Q \times \frac{D^2}{D^2 - D_t^2}$$

**Conclusion.** Le débit chassé, dans la même unité que $Q$, est toujours plus grand que celui de la pompe. Ici, $100^2 / (100^2 - 56^2) \approx 1{,}457$ et $25 \times 1{,}457 \approx 36{,}4$ L/min : la ligne de retour se dimensionne pour ce débit.

:::

Le programme compare les deux pompes. Changez la course, la tige ou le temps de travail pour étudier une autre presse.

```python run
from math import pi

bore, rod, stroke = 10, 5.6, 20  # piston, tige, course, en cm
work_time = 3                    # temps de travail, en s
target_time = 10                 # durée de cycle visée, en s

full_area = pi * bore**2 / 4                # face pleine, cm²
annular_area = pi * (bore**2 - rod**2) / 4  # face annulaire, cm²

for pump in (15, 25):         # débit de la pompe, en L/min
    flow = pump * 1000 / 60   # en cm³/s
    extend = full_area * stroke / flow
    retract = annular_area * stroke / flow
    cycle = extend + work_time + retract
    returned = pump * full_area / annular_area
    line = f"{pump} L/min : sortie {extend:.2f} s, "
    line += f"rentrée {retract:.2f} s, cycle {cycle:.2f} s, "
    line += f"retour {returned:.1f} L/min"
    print(line.replace(".", ","))

volumes = (full_area + annular_area) * stroke      # cm³
min_flow = volumes / (target_time - work_time)     # cm³/s
line = f"débit minimal : {min_flow * 0.06:.2f} L/min"
print(line.replace(".", ","))
```

![Chronogramme du cycle de la presse : avec la pompe de 15 L/min, sortie ≈ 6,28 s, travail 3 s, rentrée ≈ 4,31 s, cycle ≈ 13,6 s, au-delà des 10 s demandées ; avec 25 L/min, sortie ≈ 3,77 s, travail 3 s, rentrée ≈ 2,59 s, cycle ≈ 9,36 s](img/deb-graphe-ex3.svg)

**Sur le graphe.**

- **La première ligne.** Avec 15 L/min, la sortie seule prend ≈ 6,28 s ; le cycle dépasse l'objectif.
- **La seconde ligne.** Avec 25 L/min, les deux courses raccourcissent et le cycle passe sous 10 s.
- **La barre orange.** La rentrée est plus courte que la sortie : la face annulaire est plus petite.
- **Interprétation.** La force se règle par la pression et le diamètre ; le temps de cycle se règle par le débit de la pompe.

## Exercice 7 — La cuve tampon de l'arrosage (exercice pivot : choisir la pompe de reprise)

**Difficulté : 5/5**

Le liquide de coupe d'un îlot d'usinage revient dans une cuve tampon cylindrique, à axe vertical, de diamètre intérieur 0,8 m. Il arrive en continu, au débit $Q_e = 40$ L/min. Une pompe de reprise le renvoie vers la filtration, au débit $Q_s$.

- La cuve contient 150 L au départ. Une alarme se déclenche quand le niveau atteint 0,9 m, avant le débordement.
- Le catalogue propose des pompes de 25, 32 et 45 L/min.
- La pompe marche en tout ou rien : elle démarre quand le niveau atteint 0,7 m et s'arrête à 0,3 m.
- Son moteur supporte 6 démarrages par heure au plus.

![Exercice 7 : cuve tampon cylindrique de diamètre 0,8 m ; le liquide arrive à 40 L/min ; une pompe de reprise le renvoie vers la filtration ; elle démarre à 0,7 m et s'arrête à 0,3 m ; alarme de débordement à 0,9 m](img/deb-cuve-tampon.svg)

**Rappel.** [Fonctions affines](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : une grandeur qui varie de la même quantité à chaque minute est une fonction affine du temps ; sa représentation est une droite.

**Rappel.** [Dérivée et vitesse](../../mathematiques/fil-1-linearite/derivation-vitesse.md) : la dérivée d'une grandeur par rapport au temps est sa vitesse de variation. Ici, le volume $V$ de la cuve vérifie $\mathrm{d}V / \mathrm{d}t = Q_e - Q_s$ : ce qui entre moins ce qui sort.

1. Calculer la section de la cuve. Sans pompe de reprise, à quelle vitesse le niveau monte-t-il, en cm/min ?
2. Toujours sans pompe, au bout de combien de temps l'alarme se déclenche-t-elle ?
3. Pour chaque pompe du catalogue, calculer $Q_e - Q_s$ quand elle tourne. Laquelle peut faire baisser le niveau ?
4. Avec la pompe retenue, calculer la durée d'une vidange de 0,7 m à 0,3 m, puis celle du remplissage, pompe arrêtée.
5. Calculer le nombre de démarrages par heure et conclure.

**Solution**

1. **Montée du niveau.** La section vaut $S = \pi \times 0{,}8^2 / 4 \approx 0{,}5027$ m². Le volume est $V = S \times h$, donc la hauteur $h$ augmente à la vitesse :

   $$\frac{\mathrm{d}h}{\mathrm{d}t} = \frac{Q_e}{S} = \frac{40 \times 10^{-3}}{0{,}5027} \approx 0{,}0796 \text{ m/min}$$

   Le niveau monte de ≈ 7,96 cm par minute.

2. **Alarme.** Le volume à 0,9 m vaut $0{,}5027 \times 0{,}9 \approx 0{,}4524$ m³, soit 452,4 L. Il manque $452{,}4 - 150 = 302{,}4$ L. L'alarme se déclenche au bout de $302{,}4 / 40 = 7{,}56$ min.

3. **Pompes.** Le niveau baisse seulement si $Q_e - Q_s$ est négatif.

   - 25 L/min : $40 - 25 = +15$ L/min, le niveau monte encore.
   - 32 L/min : $40 - 32 = +8$ L/min, il monte encore.
   - 45 L/min : $40 - 45 = -5$ L/min, il baisse. C'est la seule pompe qui convient.

4. **Vidange et remplissage.** Entre 0,3 m et 0,7 m, la cuve contient $0{,}5027 \times 0{,}4 \approx 0{,}2011$ m³, soit 201,1 L.

   - Pompe en marche, le volume baisse de 5 L/min : $201{,}1 / 5 \approx 40{,}2$ min.
   - Pompe arrêtée, il augmente de 40 L/min : $201{,}1 / 40 \approx 5{,}03$ min.

5. **Démarrages.** Un cycle dure $40{,}2 + 5{,}03 \approx 45{,}2$ min. La pompe démarre une fois par cycle, soit $60 / 45{,}2 \approx 1{,}33$ démarrage par heure en moyenne, bien sous la limite de 6.

**Décision : pompe de reprise de 45 L/min, commandée par les niveaux 0,3 m et 0,7 m.**

::: demonstration

**Données.** Un volume $V_c$ sépare les niveaux d'arrêt et de démarrage. Le débit d'arrivée $Q_e$ et le débit de la pompe $Q_s$ sont constants, avec $Q_s > Q_e$.

**On cherche.** La durée $T$ d'un cycle, donc le temps entre deux démarrages.

**Raisonnement.** Démonstration directe : on intègre le bilan de volume dans chaque phase, puis on ajoute les deux durées.

:::: calcul Le volume pendant une phase
- [3] Le bilan de volume donne la dérivée de $V$, qui est constante :

  $$\frac{\mathrm{d}V}{\mathrm{d}t} = Q_e - Q_s$$

- [4] Une fonction de dérivée constante est affine ; $V_0$ est le volume au début de la phase :

  $$V(t) = V_0 + (Q_e - Q_s) \times t$$

- [1] Le volume varie de $V_c$ au bout d'une durée égale à $V_c$ divisé par la valeur absolue de $Q_e - Q_s$.

::::

**Étape 1, les deux durées.** Pompe arrêtée, $Q_s$ est remplacé par 0 et le remplissage dure $V_c / Q_e$. Pompe en marche, la vidange dure $V_c / (Q_s - Q_e)$.

**Étape 2, le cycle.** On ajoute les deux durées, puis on réduit au même dénominateur :

$$T = \frac{V_c}{Q_e} + \frac{V_c}{Q_s - Q_e} = \frac{V_c \times Q_s}{Q_e \times (Q_s - Q_e)}$$

**Conclusion.** Avec $V_c = 201{,}1$ L, $Q_e = 40$ L/min et $Q_s = 45$ L/min, on trouve $T = 201{,}1 \times 45 / (40 \times 5) \approx 45{,}2$ min, comme dans la solution.

:::

Le programme essaie les trois pompes. Changez les niveaux ou les débits pour régler une autre cuve.

```python run
from math import pi

diameter = 0.8            # diamètre de la cuve, en m
inflow = 40               # débit d'arrivée, en L/min
start_volume = 150        # volume au départ, en L
alarm_level = 0.9         # niveau d'alarme, en m
high, low = 0.7, 0.3      # niveaux de démarrage et d'arrêt, en m

litres_per_metre = pi * diameter**2 / 4 * 1000  # litres par m de hauteur
missing = litres_per_metre * alarm_level - start_volume
line = f"sans pompe : alarme au bout de {missing / inflow:.2f} min"
print(line.replace(".", ","))

band = litres_per_metre * (high - low)  # volume entre les niveaux, L
for pump in (25, 32, 45):
    if pump <= inflow:
        print(f"pompe {pump} L/min : le niveau ne baisse pas")
        continue
    emptying = band / (pump - inflow)
    filling = band / inflow
    starts = 60 / (emptying + filling)
    line = f"pompe {pump} L/min : vidange {emptying:.1f} min, "
    line += f"remplissage {filling:.2f} min, "
    line += f"{starts:.2f} démarrage par heure"
    print(line.replace(".", ","))
```

![Exercice 7 : hauteur de liquide dans la cuve sur deux cycles avec la pompe de 45 L/min ; le niveau monte de 0,3 m à 0,7 m en ≈ 5,03 min pompe arrêtée, puis redescend en ≈ 40,2 min pompe en marche ; alarme à 0,9 m jamais atteinte](img/deb-cuve-tampon-graphe.svg)

**Sur le graphe.**

- **Les montées raides.** Pompe arrêtée, le niveau monte de ≈ 7,96 cm par minute.
- **Les descentes douces.** Pompe en marche, le volume baisse de 5 L/min, donc le niveau d'environ 1 cm par minute.
- **Interprétation.** Le niveau reste entre 0,3 m et 0,7 m, loin de l'alarme. La cuve sert de tampon : le moteur ne démarre qu'un peu plus d'une fois par heure.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. De l'huile avance à 3 m/s dans un tube de section 2 cm². Calculez le débit, en litres par seconde.
2. L'huile va à 0,5 m/s dans un tube de diamètre 30 mm. Le tube se réduit à 10 mm. Quelle est la nouvelle vitesse ?
3. Lina affirme : « Dans un tuyau plus étroit, l'huile va plus vite, donc le débit est plus grand. » Vrai ou faux ? Justifiez par une phrase.
4. Un piston de 50 cm² parcourt 30 cm. La pompe envoie 500 cm³/s. Combien de temps dure la course ?
5. Cette question vient du cours de Première sur la pression. De l'huile à 50 bar pousse sur un piston de 20 cm². Calculez la force.

**Solution**

1. **0,6 L/s.** La section vaut 0,0002 m² ; multipliée par 3 m/s, elle donne 0,0006 m³/s. À revoir : [Débit et vitesse](#debit-et-vitesse).
2. **4,5 m/s.** Le diamètre est divisé par 3, donc la section par 9 : la vitesse est multipliée par 9. À revoir : [La conservation du débit](#la-conservation-du-debit).
3. **Faux : le débit reste le même.** La vitesse augmente justement parce que le même volume passe par une section plus petite. À revoir : [La continuité : ce qui entre ressort](#la-continuite-ce-qui-entre-ressort).
4. **3 s.** Il faut 1 500 cm³ d'huile, à raison de 500 cm³ par seconde. À revoir : [La durée d'une course de vérin](#la-duree-d-une-course-de-verin).
5. **10 000 N.** 50 bar valent 5 N/mm², et 20 cm² valent 2 000 mm². À revoir : [pression et statique des fluides](pression-statique-fluides.md).

## L'essentiel

- Le débit est un volume par seconde ; il vaut la section fois la vitesse moyenne.
  - $\boldsymbol{Q = S \times v}$
- Dans une conduite pleine et sans fuite, le débit d'un liquide se conserve : la vitesse s'ajuste à la section.
  - $\boldsymbol{S_1 \, v_1 = S_2 \, v_2}$
- Quand une conduite se partage, les débits des branches s'ajoutent.
  - $\boldsymbol{Q = Q_1 + Q_2}$
- La durée d'une course de vérin dépend du débit ; la pression doit seulement suffire à pousser la charge.
  - $\boldsymbol{t = \dfrac{S \times d}{Q}}$
- Image mentale : un tuyau d'arrosage pincé. Il passe autant d'eau, mais elle sort plus vite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir un débit | L/min en m³/s : diviser par 60 000 | Exercice 1 |
| Calculer une vitesse | $v = 4 \, Q / (\pi \, D^2)$, avec $Q$ en m³/s et $D$ en m | Exercice 2 |
| Choisir un diamètre | $D \geq \sqrt{4 \, Q / (\pi \, v_{\max})}$, puis le tube au-dessus | Exemple travaillé |
| Passer d'un diamètre à un autre | $v_2 = v_1 \times (D_1 / D_2)^2$ | Exercice 4 |
| Partager un débit | somme des débits des branches = débit d'arrivée | Exercices 3 et 5 |
| Calculer la durée d'une course | $t = S \times d / Q$ ; en rentrée, $S_{\text{ann}} = \pi \, (D^2 - D_t^2) / 4$ | Exercice 6 |
| Trouver le débit chassé en rentrée | débit de la pompe $\times \, D^2 / (D^2 - D_t^2)$ | Exercice 6 |
| Suivre le volume d'une cuve | $\mathrm{d}V / \mathrm{d}t$ = débit entrant − débit sortant | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Lise Boutenègre et Raphael Rullan, *Modélisation de l'écoulement d'un fluide*, École normale supérieure de Lyon](https://perso.ens-lyon.fr/raphael.rullan/pperso/fichiers/LP16_Modelisation_fluide_compressed.pdf) : preuves « Le débit vaut la section fois la vitesse », « Le plus petit diamètre pour une vitesse limite » et « La durée d'une course ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf) : preuves « Ce qui entre ressort » et « La loi des nœuds pour les débits ».

## Vidéos et liens

- [Vidéo — Florence Raffin : débit volumique et équation de continuité, Terminale](https://www.youtube.com/watch?v=1fcuQmLiII0)
- [Vidéo — Eric Menonville : écoulement d'un fluide et relation de Bernoulli, Terminale](https://www.youtube.com/watch?v=EbNiszgN-Ng)
- [Vidéos : débit volumique Q = S v (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9bit+volumique+Q+%3D+S+v+cours)
- [Vidéos : équation de continuité, conservation du débit (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quation+de+continuit%C3%A9+conservation+du+d%C3%A9bit+fluide)
- [Vidéos : cavitation d'une pompe (YouTube)](https://www.youtube.com/results?search_query=cavitation+pompe+hydraulique+explication)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
