---
id: Timmy-PHY-MVT-MVIT-002
titre: Mouvements et vitesse moyenne : décrire avant de calculer
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, mouvement, trajectoire, vitesse moyenne, relativité du mouvement, conversion d'unités]
metiers: [Approvisionnement et logistique, Méthodes, Automatisme]
ordre: 1
resume: Un objet bouge ou reste immobile selon l'objet de référence choisi. Pour décrire son mouvement, on précise le chemin suivi et l'évolution de sa vitesse. La vitesse moyenne est la distance totale divisée par la durée totale, et 1 m/s vaut 3,6 km/h.
---

> **Fil rouge 2 (mouvement)** · **Point de départ du fil** · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (à vitesse constante, la distance est proportionnelle à la durée) · **Sert à** : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md) (2nde), [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « Mouvement et interactions » : caractériser un mouvement, relation entre vitesse, distance et durée dans un mouvement uniforme

**À la fin de ce cours, vous saurez :**

- dire si un objet bouge, et par rapport à quoi (exercice 1) ;
- reconnaître un mouvement uniforme, accéléré ou ralenti (exercice 4) ;
- calculer une vitesse moyenne, une distance ou une durée (exercices 1, 5 et 6) ;
- passer d'une unité de vitesse à une autre (exercices 1, 2 et 3) ;
- régler une vitesse pour tenir une cadence (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un mouvement se décrit par rapport à un objet de référence

Une pièce posée sur un tapis roulant est-elle en mouvement ? Pour l'opérateur assis au poste de contrôle, oui : elle se rapproche de lui. Pour une autre pièce posée à côté d'elle sur le même tapis, non : leur distance ne change pas. Les deux réponses sont justes, car elles ne sont pas données **par rapport au même objet**.

On ne peut donc décrire un mouvement qu'après avoir choisi un **objet de référence**, que l'on appelle le **référentiel**. À l'atelier, on choisit le plus souvent le sol, ou ce qui est fixé au sol : un mur, ou le **bâti** d'une machine, c'est-à-dire sa partie fixe.

C'est ce qu'on appelle la **relativité du mouvement** : un même objet peut être immobile par rapport à un référentiel et en mouvement par rapport à un autre.

::: facile
Une pièce est sur un tapis roulant.
Pour l'opérateur, elle bouge.
Pour une autre pièce du tapis, elle reste immobile.
On choisit donc un objet de référence : le **référentiel**.
:::

## Trajectoire et évolution de la vitesse

Une fois le référentiel choisi, on suit un point de l'objet et on décrit deux choses.

- La **trajectoire** est l'ensemble des positions successives de ce point. Elle est **rectiligne** si c'est une portion de droite, comme pour le chariot d'un tour. Elle est **circulaire** si c'est un cercle ou un arc de cercle, comme pour un point du bord d'une meule.
- La **valeur de la vitesse** peut rester constante, augmenter ou diminuer. Le mouvement est alors **uniforme**, **accéléré** ou **ralenti**.

Pour savoir lequel, on relève la position de l'objet à intervalles de temps égaux, par exemple toutes les secondes. C'est une **chronophotographie**. Si les distances entre deux positions successives sont égales, le mouvement est uniforme ; si elles augmentent, il est accéléré ; si elles diminuent, il est ralenti.

![Positions d'un chariot relevées chaque seconde : écarts égaux (uniforme), écarts qui grandissent (accéléré), écarts qui diminuent (ralenti)](img/mvt-chrono.svg)

La vitesse a aussi une **direction** et un **sens** : le long de l'allée, vers la gauche ou vers la droite. Un point du bord d'une meule qui tourne régulièrement garde la même valeur de vitesse, mais sa direction change sans arrêt. Son mouvement est **circulaire et uniforme**.

::: facile
La **trajectoire** est le chemin suivi par l'objet.
Elle peut être droite ou courbe.
La vitesse peut rester la même : le mouvement est **uniforme**.
Elle peut augmenter : le mouvement est **accéléré**.
Elle peut baisser : le mouvement est **ralenti**.
:::

## La vitesse moyenne

Lorsque la vitesse varie au cours du trajet, on peut tout de même la résumer par un seul nombre : la **vitesse moyenne**. C'est la vitesse constante qu'il aurait fallu garder pour parcourir la même distance dans la même durée.

Elle ne tient compte que de la distance totale et de la durée totale. Elle ne dit rien de ce qui s'est passé entre le départ et l'arrivée.

```mermaid
flowchart TB
    R["Choisir le<br/>référentiel"] --> T["Décrire la<br/>trajectoire"]
    T --> V["Décrire l'évolution<br/>de la vitesse"]
    V --> M["Calculer la<br/>vitesse moyenne"]
```

> **À retenir** : un mouvement se décrit toujours par rapport à un référentiel. On précise sa trajectoire (rectiligne, circulaire) et l'évolution de sa vitesse (uniforme, accéléré, ralenti). La vitesse moyenne est la distance totale divisée par la durée totale.

::: facile
On divise la distance totale par la durée totale.
On obtient la **vitesse moyenne**.
Elle oublie les changements de vitesse pendant le trajet.
:::

# Les formules

## La formule de la vitesse moyenne

La vitesse moyenne est la distance parcourue pendant chaque unité de durée. On partage donc la distance $d$ entre toutes les secondes du trajet, et partager, c'est diviser :

$$v = \frac{d}{t}$$

- $d$ est la distance parcourue, en mètres (m) ;
- $t$ est la durée du parcours, en secondes (s) ;
- $v$ est la vitesse moyenne, en mètres par seconde (m/s).

Par exemple, un tapis qui avance de 3 m en 10 s a pour vitesse moyenne :

$$v = \frac{3}{10} = 0{,}3 \text{ m/s}$$

On vérifie : 0,3 m chaque seconde, pendant 10 s, redonnent bien 3 m.

**Ce que cela représente.**

- **Données.** Un tapis roule à vitesse constante, 0,3 m/s : son mouvement est uniforme.
- **Méthode.** Il avance de 0,3 m chaque seconde. On multiplie par le nombre de secondes : $d = 0{,}3 \times t$.
- **Résultat.** $d = 3$ m en 10 s, puis $d = 6$ m en 20 s : la distance est **proportionnelle** à la durée.
- **Interprétation.** Le graphique de la distance en fonction de la durée est une droite qui passe par l'origine. Un tapis deux fois plus rapide donne une droite deux fois plus pentue.

![Distance en fonction du temps pour un mouvement uniforme : d = 0,3 t, droite passant par l'origine ; en 10 s, 3 m ; à 0,6 m/s la droite est deux fois plus pentue](img/mvt-dt.svg)

::: demonstration À vitesse constante, la distance est proportionnelle à la durée

**Données.** Un objet a un mouvement uniforme. Sa vitesse garde donc la même valeur $v$ pendant tout le trajet. La vitesse est la distance divisée par la durée : c'est sa définition.

**On cherche.** Le lien entre la distance $d$ et la durée $t$, pour n'importe quel morceau du trajet.

**Raisonnement.** Démonstration directe : on applique la définition à un morceau du trajet, puis on isole la distance.

**Étape 1, écrire la définition.** Sur un morceau de durée $t$, non nulle, l'objet parcourt la distance $d$ :

$$v = \frac{d}{t}$$

**Étape 2, isoler la distance.** On multiplie les deux membres par $t$ :

$$v \times t = d$$

**Étape 3, reconnaître la proportionnalité.** Le nombre $v$ est le même pour tous les morceaux du trajet. On passe donc de la durée à la distance en multipliant toujours par ce même nombre.

**Conclusion.** Dans un mouvement uniforme, la distance, en mètres, est proportionnelle à la durée, en secondes. Le coefficient de proportionnalité est la vitesse, en m/s.

**Source.** [Ministère de l'Éducation nationale, *Observer et décrire différents mouvements*, Éduscol, mars 2016, p. 4 et 5, pour les définitions de la vitesse moyenne et du mouvement uniforme](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c3sctesequencesmouvementapportprof-dm614432pdf-81954.pdf)

:::

## Les deux autres écritures

La même relation donne aussi la distance ou la durée.

Pour trouver la **distance** parcourue, on multiplie :

$$d = v \times t$$

Pour trouver la **durée** du trajet, on divise la distance par la vitesse :

$$t = \frac{d}{v}$$

Par exemple, à 0,5 m/s, un chariot met pour parcourir 20 m :

$$t = \frac{20}{0{,}5} = 40 \text{ s}$$

On vérifie : 0,5 m chaque seconde, pendant 40 s, font bien 20 m.

**Ce que cela représente.**

- **Données.** Une vitesse moyenne $v$ et l'une des deux autres grandeurs, $d$ ou $t$.
- **Méthode.** On choisit l'écriture qui donne la grandeur cherchée : $d = v \times t$ ou $t = d / v$.
- **Résultat.** $d = v \times t$ donne la distance, en mètres ; $t = d / v$ donne la durée, en secondes.
- **Interprétation.** Pour une même distance, aller 2 fois plus vite divise la durée par 2.

::: demonstration De v = d / t aux deux autres écritures

**Données.** La vitesse moyenne vaut $v = d / t$. La durée $t$ et la vitesse $v$ ne sont pas nulles.

**On cherche.** L'expression de $d$, puis celle de $t$.

**Raisonnement.** Démonstration directe : on fait la même opération sur les deux membres de l'égalité.

**Étape 1, isoler la distance.** On multiplie les deux membres par $t$ :

$$v \times t = d$$

**Étape 2, isoler la durée.** On divise les deux membres de cette égalité par $v$ :

$$t = \frac{d}{v}$$

**Conclusion.** La distance vaut $d = v \times t$, en mètres, et la durée vaut $t = d / v$, en secondes, si la vitesse est en m/s.

**Source.** [Ministère de l'Éducation nationale, *Comment optimiser une performance en lancer de Vortex ?*, Éduscol, mars 2016, p. 10, pour la relation de départ et ses unités](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4phchmouvementvortexnd593686pdf-78132.pdf)

:::

## Convertir des mètres par seconde en kilomètres par heure

Une heure compte 3 600 secondes et un kilomètre 1 000 mètres. Un objet qui avance de 1 m chaque seconde parcourt donc 3 600 m, soit 3,6 km, en une heure :

$$1 \text{ m/s} = 3{,}6 \text{ km/h}$$

Pour passer des m/s aux km/h, on **multiplie** par 3,6. Pour passer des km/h aux m/s, on **divise** par 3,6. Par exemple, 5 m/s valent $5 \times 3{,}6 = 18$ km/h, et 18 km/h valent $18 / 3{,}6 = 5$ m/s.

**Ce que cela représente.**

- **Données.** Une même vitesse, notée $v_{\text{m/s}}$ en m/s et $v_{\text{km/h}}$ en km/h.
- **Méthode.** On multiplie par 3,6 dans un sens, on divise par 3,6 dans l'autre : $1 \text{ m/s} = 3{,}6 \text{ km/h}$.
- **Résultat.** $v_{\text{km/h}} = 3{,}6 \times v_{\text{m/s}}$ et $v_{\text{m/s}} = v_{\text{km/h}} / 3{,}6$.
- **Interprétation.** Pour un objet qui bouge, le nombre en km/h est toujours plus grand que le nombre en m/s. C'est un bon moyen de contrôler une conversion.

::: demonstration D'où vient le nombre 3,6

**Données.** 1 km = 1 000 m et 1 h = 60 min = 3 600 s. Un objet avance à la vitesse constante $v$, en m/s.

**On cherche.** La même vitesse en km/h, c'est-à-dire le nombre de kilomètres parcourus en une heure.

**Raisonnement.** Démonstration directe : on calcule la distance parcourue en une heure, d'abord en mètres, puis en kilomètres.

**Étape 1, la distance en mètres.** On utilise $d = v \times t$ avec $t = 3\,600$ s :

$$d = v \times 3\,600$$

**Étape 2, la distance en kilomètres.** Un kilomètre compte 1 000 m, donc on divise par 1 000 :

$$\frac{v \times 3\,600}{1\,000} = 3{,}6 \times v$$

**Conclusion.** Une vitesse de $v$ mètres par seconde vaut $3{,}6 \times v$ kilomètres par heure. Pour $v = 1$, on trouve 1 m/s = 3,6 km/h.

**Source.** [Rolf Gruetter, *Physique I, leçon 1 : cinématique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, 2013, p. 1-13](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_01.pdf) pour l'égalité ; [Bureau international des poids et mesures (BIPM), *Le Système international d'unités*, 9e édition, 2019, tableau 8](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) pour la durée d'une heure.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $v$ | vitesse moyenne, en m/s | tapis d'alimentation à 0,3 m/s |
| $d$ | distance parcourue, en m | longueur du tapis, course d'un robot |
| $t$ | durée du parcours, en s | temps de cycle d'une machine |
| m/s et km/h | $1 \text{ m/s} = 3{,}6 \text{ km/h}$ | tapis à 0,3 m/s, soit 1,08 km/h |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Proportionnalité<br/>(maths, 3ème)"] --> N["Vitesse moyenne<br/>(3ème)"]
    N --> I["Vitesse instantanée<br/>(2nde)"]
    I --> A["Mouvement accéléré,<br/>chute libre (1ère)"]
    A --> P["Mouvement dans<br/>un champ (Tle)"]
    P --> C["Cinématique et<br/>dynamique (BUT)"]
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click I href "mouvement-vitesse-instantanee.md"
    click A href "mrua-chute-libre.md"
    click P href "mouvement-parabolique-plan-incline.md"
    click C href "cinematique-point-solide.md"
```

Ce cours ouvre le fil 2. On y apprend à **décrire** un mouvement avant de chercher à l'expliquer. La relation $v = d / t$ n'est qu'une [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) entre distance et durée.

La suite du fil garde cette division d'une distance par une durée :

- **En Seconde**, la [vitesse instantanée](mouvement-vitesse-instantanee.md) se calcule sur une durée très courte. Le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) relie l'évolution de la vitesse aux forces.
- **En Première**, on étudie les mouvements dont la vitesse augmente régulièrement, comme la [chute libre](mrua-chute-libre.md).
- **Au BUT**, la [cinématique](cinematique-point-solide.md) décrit le mouvement des pièces de mécanismes complets.

# Exemple travaillé

**Un tapis d'alimentation transporte des pièces sur une longueur de 4,5 m en 15 s.**

Dans cet atelier, le règlement intérieur limite la vitesse des tapis à 2 km/h dans la zone où circulent les piétons. Le tapis est-il conforme ?

**Étape 1, préciser le référentiel et le mouvement.** On étudie le mouvement d'une pièce par rapport au sol de l'atelier. Sa trajectoire est rectiligne, et l'on suppose son mouvement uniforme.

**Étape 2, calculer la vitesse en m/s.** La distance est en mètres et la durée en secondes, on applique directement la formule :

$$v = \frac{d}{t} = \frac{4{,}5}{15} = 0{,}3 \text{ m/s}$$

**Étape 3, convertir en km/h.** On multiplie par 3,6 :

$$v = 0{,}3 \times 3{,}6 = 1{,}08 \text{ km/h}$$

**Étape 4, conclure.** $1{,}08 < 2$ : le tapis respecte la limite.

**Étape 5, contrôler en m/s.** La limite vaut $2 / 3{,}6 \approx 0{,}55$ m/s. On arrondit une limite à ne pas dépasser **vers le bas**, pour ne jamais autoriser une vitesse trop grande. Le tapis roule à 0,3 m/s : il est bien en dessous.

![Distance parcourue par la pièce en fonction du temps : la droite du tapis passe par (15 s ; 4,5 m) et reste sous la droite de la limite de 2 km/h, soit environ 0,55 m/s](img/mvt-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** C'est le tapis ; elle passe par le point (15 s ; 4,5 m).
- **Droite rouge.** En pointillés, elle représente un tapis qui roulerait exactement à la limite de 2 km/h.
- **Zone verte.** Tant que la droite du tapis y reste, sous la droite rouge, le tapis est conforme.
- **Interprétation.** Plus une droite est pentue, plus la vitesse est grande.

# Pièges classiques

> **Piège classique** : mélanger les unités. **Copie fautive :** « 3 km en 10 min, donc $v = 3 / 10 = 0{,}3$ km/h ». **Diagnostic :** des kilomètres divisés par des minutes ne donnent pas des km/h. **Correction :** on convertit d'abord, 3 000 m en 600 s, puis $v = 3\,000 / 600 = 5$ m/s, soit 18 km/h.

> **Piège n°2** : faire la moyenne des vitesses. **Copie fautive :** « 12 m à 3 m/s, puis 12 m à 1 m/s : la vitesse moyenne vaut 2 m/s ». **Diagnostic :** la partie lente dure plus longtemps, elle compte davantage. **Correction :** les durées sont 4 s et 12 s, donc $v = 24 / 16 = 1{,}5$ m/s.

> **Piège n°3** : oublier le référentiel. **Copie fautive :** « la pièce posée sur le tapis est immobile ». **Diagnostic :** on ne sait pas par rapport à quoi. **Correction :** elle est immobile par rapport au tapis, mais en mouvement par rapport au sol.

> **Piège n°4** : convertir dans le mauvais sens. **Copie fautive :** « $0{,}5$ m/s $= 0{,}5 / 3{,}6 \approx 0{,}14$ km/h ». **Diagnostic :** le nombre en km/h doit être le plus grand des deux. **Correction :** on multiplie, $0{,}5 \times 3{,}6 = 1{,}8$ km/h.

> **Piège n°5** : lire une durée comme un nombre décimal. **Copie fautive :** « 2 min 30 s = 2,30 min ». **Diagnostic :** une minute compte 60 secondes, pas 100. **Correction :** 30 s sont une demi-minute, donc la durée vaut 2,5 min, ou $2 \times 60 + 30 = 150$ s.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

**Les mots de l'atelier.**

- Un chariot **filoguidé** roule sans conducteur en suivant un fil enterré dans le sol.
- Un véhicule **autoguidé** se dirige lui aussi sans conducteur. Sur les dessins, il est noté AGV (en anglais, *automated guided vehicle*).
- Un **convoyeur** est un tapis roulant qui transporte des pièces.
- Le **coulisseau** d'une presse est la partie mobile qui descend sur la pièce.
- Un **pont roulant** est un appareil de levage qui se déplace sur des rails, en hauteur.
- La **palettisation** consiste à empiler des colis sur une palette.

## Exercice 1 — Un chariot filoguidé dans l'allée

**Difficulté : 1/5**

Un chariot filoguidé transporte une palette dans une allée droite de l'atelier. Il parcourt 36 m en 1 min, à vitesse constante.

1. Par rapport à quel objet la palette est-elle immobile ? Par rapport à quel objet est-elle en mouvement ?
2. Calculer la vitesse moyenne du chariot en m/s.
3. Convertir cette vitesse en km/h.

**Solution**

1. **Référentiel.** La palette est immobile par rapport au chariot qui la porte, et en mouvement par rapport au sol de l'atelier.

2. **Vitesse en m/s.** On convertit d'abord la durée : 1 min = 60 s.

   $$v = \frac{d}{t} = \frac{36}{60} = 0{,}6 \text{ m/s}$$

3. **Conversion.** 1 m/s vaut 3,6 km/h, donc on multiplie par 3,6 :

   $$v = 0{,}6 \times 3{,}6 = 2{,}16 \text{ km/h}$$

![Exercice 1 : distance parcourue par le chariot filoguidé en fonction du temps ; droite par l'origine qui passe par (60 s ; 36 m) ; vitesse 0,6 m/s, soit 2,16 km/h](img/mvt-chariot.svg)

**Sur le graphe.**

- **Droite bleue.** La distance augmente de 0,6 m chaque seconde : le mouvement est uniforme.
- **Point orange.** Au bout de 60 s, le chariot a parcouru 36 m.
- **Interprétation.** La distance est proportionnelle à la durée : la pente de la droite est la vitesse.

## Exercice 2 — La vitesse d'avance en perçage

**Difficulté : 2/5**

Sur une perceuse à colonne, le **foret** (l'outil qui perce) descend de 40 mm en 8 s, à vitesse constante par rapport au bâti. Cette vitesse de descente s'appelle la **vitesse d'avance**.

1. Calculer la vitesse d'avance en mm/s.
2. Exprimer cette vitesse en mm/min.
3. L'exprimer ensuite en m/min.

**Solution**

1. **En mm/s.** La distance est en millimètres et la durée en secondes :

   $$v = \frac{d}{t} = \frac{40}{8} = 5 \text{ mm/s}$$

2. **En mm/min.** En une minute, soit 60 s, le foret parcourrait à cette vitesse :

   $$d = v \times t = 5 \times 60 = 300 \text{ mm}$$

   La vitesse d'avance vaut donc 300 mm/min.

3. **En m/min.** 1 m = 1 000 mm, donc on divise par 1 000 : $300 / 1\,000 = 0{,}3$ m/min.

![Course du foret en fonction du temps : droite de 0 à 40 mm en 8 s, pente 5 mm/s (10 mm en 2 s) ; 300 mm/min soit 0,3 m/min](img/mvt-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** La **course** du foret, c'est-à-dire la distance descendue, passe par l'origine et par le point (8 s ; 40 mm) : le mouvement est uniforme.
- **Triangle vert.** Il permet de lire la pente : 10 mm gagnés en 2 s, soit 5 mm chaque seconde.
- **Interprétation.** Cette pente est la vitesse d'avance du foret, 5 mm/s.

## Exercice 3 — Deux convoyeurs à comparer

**Difficulté : 3/5**

La fiche technique du convoyeur A indique une vitesse de 0,4 m/s. Celle du convoyeur B indique 24 m/min.

1. Lequel est le plus rapide ?
2. Pourquoi ne faut-il pas comparer directement 0,4 et 24 ?

**Solution**

1. **Comparaison.** On exprime les deux vitesses dans la même unité. Le convoyeur B parcourt 24 m en 1 min, soit 24 m en 60 s :

   $$v_B = \frac{24}{60} = 0{,}4 \text{ m/s}$$

   Aucun des deux n'est plus rapide : les convoyeurs vont **à la même vitesse**.

2. **Unités.** Le nombre 0,4 compte des mètres par seconde, le nombre 24 des mètres par minute. Les comparer ferait croire, à tort, que B est 60 fois plus rapide.

![Distance en fonction du temps pour les deux convoyeurs : la droite de A (0,4 m/s) passe par tous les points de B, jusqu'à 24 m en 60 s](img/mvt-graphe-ex2.svg)

**Sur le graphe.**

- **Points orange.** Ce sont les positions de B : 4 m toutes les 10 s, jusqu'à 24 m en 60 s.
- **Droite bleue.** C'est le convoyeur A ; tous les points de B sont dessus.
- **Interprétation.** Les deux convoyeurs parcourent les mêmes distances dans les mêmes durées : deux mouvements uniformes de même vitesse ont la même droite.

## Exercice 4 — Le coulisseau d'une presse

**Difficulté : 3/5**

On filme le coulisseau d'une presse qui descend en ligne droite. On relève sa position toutes les 0,1 s : 0 cm, 2 cm, 6 cm, 12 cm, puis 20 cm.

1. Calculer la distance parcourue pendant chaque intervalle de 0,1 s.
2. Quelle est la nature du mouvement ? Justifier.
3. Calculer la vitesse moyenne pendant le premier et pendant le dernier intervalle, en m/s.
4. Calculer la vitesse moyenne sur les 0,4 s.

**Solution**

1. **Distances.** On soustrait les positions successives : $2 - 0 = 2$ cm, $6 - 2 = 4$ cm, $12 - 6 = 6$ cm et $20 - 12 = 8$ cm.

2. **Nature du mouvement.** La trajectoire est une droite. Les distances parcourues pendant des durées égales augmentent. Le mouvement est rectiligne et accéléré.

3. **Premier et dernier intervalles.** 2 cm valent 0,02 m :

   $$v_1 = \frac{0{,}02}{0{,}1} = 0{,}2 \text{ m/s}$$

   8 cm valent 0,08 m :

   $$v_4 = \frac{0{,}08}{0{,}1} = 0{,}8 \text{ m/s}$$

4. **Sur toute la durée.** Le coulisseau parcourt 20 cm, soit 0,20 m, en 0,4 s :

   $$v = \frac{0{,}20}{0{,}4} = 0{,}5 \text{ m/s}$$

Le programme refait le calcul pour chaque intervalle. Changez les positions pour étudier un autre film.

```python run
positions = [0, 2, 6, 12, 20]  # positions relevées, en cm
step = 0.1                     # durée entre deux images, en s

for i in range(1, len(positions)):
    gap = positions[i] - positions[i - 1]
    speed = gap / 100 / step
    shown = f"{speed:.1f}".replace(".", ",")
    print(f"intervalle {i} : {gap} cm, {shown} m/s")

total = step * (len(positions) - 1)
mean_speed = (positions[-1] - positions[0]) / 100 / total
shown = f"{mean_speed:.1f}".replace(".", ",")
print(f"sur toute la durée : {shown} m/s")
```

![Exercice 4 : chronophotographie du coulisseau d'une presse toutes les 0,1 s ; positions 0, 2, 6, 12 et 20 cm ; écarts 2, 4, 6 et 8 cm qui augmentent : mouvement accéléré ; vitesse moyenne 0,5 m/s sur 0,4 s](img/mvt-presse.svg)

**Sur le schéma.**

- **Points bleus.** Les positions successives du coulisseau, de plus en plus espacées.
- **Écarts orange.** 2, 4, 6 puis 8 cm pendant des durées égales.
- **Interprétation.** Des écarts qui augmentent montrent un mouvement accéléré. La vitesse moyenne de 0,5 m/s cache cette évolution : d'un intervalle à l'autre, la vitesse passe de 0,2 à 0,8 m/s.

## Exercice 5 — Le trajet d'un pont roulant

**Difficulté : 4/5**

Un pont roulant déplace une charge en ligne droite en trois phases :

- il démarre et parcourt 4 m en 8 s ;
- il roule ensuite sur 10 m, à la vitesse constante de 0,8 m/s ;
- il ralentit enfin et parcourt 2 m en 5 s.

1. Calculer la vitesse moyenne de la première et de la dernière phase.
2. Calculer la durée de la deuxième phase.
3. Calculer la vitesse moyenne sur tout le trajet.
4. Est-elle égale à la moyenne des trois vitesses ? Expliquer.

**Solution**

1. **Phases 1 et 3.** On applique $v = d / t$ à chaque phase : $v_1 = 4 / 8 = 0{,}5$ m/s et $v_3 = 2 / 5 = 0{,}4$ m/s.

2. **Phase 2.** On connaît la distance et la vitesse, on cherche la durée :

   $$t_2 = \frac{d_2}{v_2} = \frac{10}{0{,}8} = 12{,}5 \text{ s}$$

3. **Trajet complet.** On divise la distance totale par la durée totale :

   $$v = \frac{4 + 10 + 2}{8 + 12{,}5 + 5} = \frac{16}{25{,}5} \approx 0{,}63 \text{ m/s}$$

4. **Comparaison.** La moyenne des trois vitesses vaut $(0{,}5 + 0{,}8 + 0{,}4) / 3 \approx 0{,}57$ m/s. Ce n'est pas la vitesse moyenne du trajet, car les phases n'ont pas la même durée. La phase rapide dure le plus longtemps : elle compte davantage.

Le programme refait le calcul. Changez les distances ou les durées pour étudier un autre trajet.

```python run
distances = [4, 10, 2]           # en m
durations = [8, 10 / 0.8, 5]     # en s ; phase 2 : 10 m à 0,8 m/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


speeds = []
for distance, duration in zip(distances, durations):
    speeds.append(distance / duration)
    print(f"{distance} m en {fr(duration, 1)} s : {fr(speeds[-1])} m/s")

mean_speed = sum(distances) / sum(durations)
print(f"trajet : {sum(distances)} m en {fr(sum(durations), 1)} s")
print(f"vitesse moyenne : {fr(mean_speed)} m/s")
print(f"moyenne des trois vitesses : {fr(sum(speeds) / 3)} m/s")
```

![Exercice 5 : distance parcourue par le pont roulant en fonction du temps ; trois segments : 4 m en 8 s, 10 m en 12,5 s à 0,8 m/s, 2 m en 5 s ; 16 m en 25,5 s, vitesse moyenne 0,63 m/s](img/mvt-pont.svg)

**Sur le graphe.**

- **Trois segments bleus.** Un segment par phase ; le plus pentu est la phase 2, la plus rapide. Au démarrage et au freinage, le vrai tracé serait courbé : le segment ne montre que la vitesse moyenne de la phase.
- **Tirets orange.** La droite de l'origine au point (25,5 s ; 16 m) a pour pente la vitesse moyenne, 0,63 m/s.
- **Interprétation.** La vitesse moyenne relie le départ à l'arrivée : elle ignore le détail des phases.

## Exercice 6 — Le temps de cycle d'un robot

**Difficulté : 4/5**

Un robot de palettisation se déplace sur un rail. Sa pince parcourt 1,2 m entre le convoyeur et la palette. L'aller, pince chargée, dure 0,8 s ; le retour, à vide, se fait à la vitesse constante de 0,6 m/s. On ne compte pas le temps de prise et de dépose du colis.

![Robot de palettisation sur rail : 1,2 m entre le convoyeur et la palette ; aller chargé en 0,8 s, retour à vide à 0,6 m/s](img/mvt-montage.svg)

1. Calculer la vitesse moyenne de l'aller.
2. Calculer la durée du retour.
3. Calculer la durée d'un cycle complet (aller et retour).
4. Calculer la vitesse moyenne sur le cycle. Est-elle égale à la moyenne des deux vitesses ?

**Solution**

1. **Aller.** On connaît la distance et la durée :

   $$v_{\text{aller}} = \frac{1{,}2}{0{,}8} = 1{,}5 \text{ m/s}$$

2. **Retour.** On connaît la distance et la vitesse :

   $$t_{\text{retour}} = \frac{d}{v} = \frac{1{,}2}{0{,}6} = 2 \text{ s}$$

3. **Cycle.** On additionne les deux durées :

   $$t_{\text{cycle}} = 0{,}8 + 2 = 2{,}8 \text{ s}$$

4. **Vitesse moyenne.** Sur le cycle, la pince parcourt $2 \times 1{,}2 = 2{,}4$ m en 2,8 s :

   $$v_{\text{moy}} = \frac{2{,}4}{2{,}8} \approx 0{,}86 \text{ m/s}$$

   La moyenne des deux vitesses vaudrait $(1{,}5 + 0{,}6) / 2 = 1{,}05$ m/s. Ce n'est pas la vitesse moyenne du cycle, car le retour dure 2,5 fois plus longtemps que l'aller.

::: demonstration

**Données.** Un objet roule à la vitesse $v_1$, puis à la vitesse $v_2$. Les deux parties ont la **même durée** $t$, non nulle.

**On cherche.** La vitesse moyenne $v_{\text{moy}}$ sur l'ensemble, pour savoir quand la moyenne des vitesses est juste.

**Raisonnement.** Démonstration directe : on écrit la distance totale et la durée totale, puis on divise.

**Étape 1, la distance totale.** On utilise $d = v \times t$ pour chaque partie, puis on met $t$ en facteur :

$$v_1 \times t + v_2 \times t = (v_1 + v_2) \times t$$

**Étape 2, la vitesse moyenne.** La durée totale vaut $2 \times t$ :

$$v_{\text{moy}} = \frac{(v_1 + v_2) \times t}{2 \times t}$$

**Étape 3, simplifier.** On simplifie par $t$, qui n'est pas nul :

$$v_{\text{moy}} = \frac{v_1 + v_2}{2}$$

**Conclusion.** Quand les deux durées sont égales, la vitesse moyenne, en m/s, est la moyenne des deux vitesses. Ici, les durées sont 0,8 s et 2 s : ce raccourci ne s'applique pas.

:::

![Position de la pince au cours du cycle : montée de 0 à 1,2 m en 0,8 s, puis descente jusqu'à 0 en 2,0 s ; cycle de 2,8 s, vitesse moyenne 0,86 m/s](img/mvt-graphe-ex3.svg)

**Sur le graphe.**

- **Axe vertical.** Il donne la position $x$ de la pince, c'est-à-dire sa distance au convoyeur. Elle revient à 0 à la fin du cycle.
- **Segment orange.** L'aller est très pentu, 1,5 m/s, et court en durée.
- **Segment violet.** Le retour est moins pentu, 0,6 m/s, et dure 2 s : il occupe la plus grande partie du cycle.
- **Interprétation.** C'est le retour qu'il faudrait accélérer pour gagner en cadence. À 1,5 m/s, il durerait 0,8 s et le cycle tomberait à 1,6 s.

## Exercice 7 — La tournée d'un véhicule autoguidé (exercice pivot : régler la vitesse)

**Difficulté : 5/5**

Un véhicule autoguidé fait des allers-retours entre le magasin et une ligne d'assemblage, à 120 m. Il roule à 1,2 m/s à l'aller et à 1,5 m/s au retour. Dans cette allée, il a le droit de rouler jusqu'à 1,5 m/s, à vide comme en charge.

À la ligne, on le décharge ; cinq mesures de cette durée ont donné 35, 42, 38, 45 et 40 s.

Au magasin, il repart aussitôt avec un chariot déjà prêt. On néglige cet arrêt, les démarrages et les freinages. La ligne demande au moins 17 livraisons par heure.

![Exercice 7 : véhicule autoguidé entre le magasin et la ligne d'assemblage, à 120 m ; aller à 1,2 m/s, retour à 1,5 m/s ; déchargement mesuré de 35 à 45 s ; objectif 17 livraisons par heure](img/mvt-agv.svg)

**Rappel.** [La moyenne d'une série](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est la somme des valeurs divisée par leur nombre ; la plus grande durée mesurée donne le cas le plus défavorable de la série.

**Rappel.** [À vitesse constante](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), la distance est proportionnelle à la durée : $d = v \times t$, donc $t = d / v$.

1. Calculer la durée moyenne et la durée maximale du déchargement.
2. Calculer la durée d'un cycle moyen. Combien de livraisons le véhicule fait-il en une heure ? L'objectif est-il tenu ?
3. On règle l'aller à 1,5 m/s, comme le retour. Reprendre le calcul avec le déchargement le plus long.
4. Quel réglage choisir ?

**Solution**

1. **Déchargement.** La somme des cinq durées vaut $35 + 42 + 38 + 45 + 40 = 200$ s. La moyenne vaut $200 / 5 = 40$ s, et le maximum 45 s.

2. **Réglage actuel.** L'aller dure $120 / 1{,}2 = 100$ s et le retour $120 / 1{,}5 = 80$ s. Un cycle moyen dure donc $100 + 40 + 80 = 220$ s. Une heure compte 3 600 s :

   $$N = \frac{3\,600}{220} \approx 16{,}4$$

   Le véhicule fait environ 16,4 livraisons par heure : l'objectif de 17 n'est pas tenu.

3. **Aller à 1,5 m/s.** L'aller dure maintenant 80 s. Avec le déchargement le plus long, un cycle dure $80 + 45 + 80 = 205$ s :

   $$N = \frac{3\,600}{205} \approx 17{,}6$$

   Le véhicule fait environ 17,6 livraisons par heure : l'objectif est tenu.

4. **Choix.** Même avec la plus longue des cinq durées mesurées, le nouveau réglage dépasse 17 livraisons par heure.

   **Contrôle.** Pour 17 livraisons, un cycle doit durer au plus $3\,600 / 17 \approx 211{,}7$ s, arrondi vers le bas. Un cycle de 220 s est trop long, un cycle de 205 s convient.

**Décision : régler l'aller du véhicule à 1,5 m/s ; il assure alors environ 17,6 livraisons par heure même avec le plus long des déchargements mesurés.**

Le programme compare les deux réglages. Changez la distance, les vitesses ou les durées pour préparer une autre tournée.

```python run
distance = 120                  # en m
speed_back = 1.5                # vitesse au retour, en m/s
unloading = [35, 42, 38, 45, 40]  # déchargements mesurés, en s
target = 17                     # livraisons demandées par heure


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


mean_stop = sum(unloading) / len(unloading)
for speed_go in [1.2, 1.5]:
    for name, stop in [("moyen", mean_stop), ("maximal", max(unloading))]:
        cycle = distance / speed_go + stop + distance / speed_back
        number = 3600 / cycle
        verdict = "tenu" if number >= target else "manqué"
        print(f"aller {fr(speed_go)} m/s, arrêt {name} de {fr(stop, 0)} s")
        print(f"  cycle {fr(cycle, 0)} s, {fr(number)} par heure : {verdict}")
```

![Exercice 7 : position du véhicule autoguidé pendant un cycle ; aller de 120 m, arrêt de déchargement, retour ; avec l'aller à 1,2 m/s et un déchargement moyen de 40 s, le cycle dure 220 s ; avec l'aller à 1,5 m/s et le déchargement le plus long de 45 s, il dure 205 s ; durée maximale d'un cycle : 211,7 s](img/mvt-agv-graphe.svg)

**Sur le graphe.**

- **Tracé bleu.** Le réglage actuel : aller en 100 s, arrêt de 40 s, retour en 80 s ; le cycle finit à 220 s.
- **Tracé orange.** L'aller à 1,5 m/s, avec l'arrêt le plus long de 45 s ; le cycle finit à 205 s.
- **Tirets rouges.** La durée maximale d'un cycle pour 17 livraisons par heure, 211,7 s.
- **Interprétation.** Le tracé orange revient au magasin avant la limite, même avec l'arrêt le plus long : le réglage convient.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un chariot parcourt 24 m en 30 s. Calculez sa vitesse moyenne, en m/s.
2. Léa affirme : « Un passager assis dans un train qui roule est immobile. » Que manque-t-il à sa phrase ?
3. Un convoyeur roule à 2,5 m/s. Donnez cette vitesse en km/h.
4. On relève la position d'un chariot sur un rail droit chaque seconde : 0 cm, 5 cm, 9 cm, 12 cm, 14 cm. Son mouvement est-il uniforme, accéléré ou ralenti ? Justifiez par un calcul.
5. Cette question vient du cours sur la proportionnalité. Un tapis avance de 6 m en 20 s, à vitesse constante. De combien avance-t-il en 50 s ?

**Solution**

1. **0,8 m/s.** On divise la distance par la durée : 24 divisé par 30. À revoir : [La formule de la vitesse moyenne](#la-formule-de-la-vitesse-moyenne).
2. **Le référentiel.** Il est immobile par rapport au train, mais en mouvement par rapport aux rails. À revoir : [Un mouvement se décrit par rapport à un objet de référence](#un-mouvement-se-decrit-par-rapport-a-un-objet-de-reference).
3. **9 km/h.** On multiplie par 3,6. À revoir : [Convertir des mètres par seconde en kilomètres par heure](#convertir-des-metres-par-seconde-en-kilometres-par-heure).
4. **Ralenti.** Les distances parcourues chaque seconde sont 5, 4, 3 puis 2 cm : elles diminuent. À revoir : [Trajectoire et évolution de la vitesse](#trajectoire-et-evolution-de-la-vitesse).
5. **15 m.** La durée est multipliée par 2,5, donc la distance aussi. À revoir : [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

## L'essentiel

- Un mouvement se décrit par rapport à un référentiel : un même objet peut être immobile pour l'un et en mouvement pour l'autre.
- On décrit la trajectoire (rectiligne, circulaire) et l'évolution de la vitesse (uniforme, accéléré, ralenti).
- La vitesse moyenne est la distance totale divisée par la durée totale :
  - $\boldsymbol{v = \dfrac{d}{t}}$
- La même relation donne la distance ou la durée :
  - $\boldsymbol{d = v \times t}$
  - $\boldsymbol{t = \dfrac{d}{v}}$
- Pour convertir une vitesse, on multiplie ou on divise par 3,6 :
  - $\boldsymbol{1 \text{ m/s} = 3{,}6 \text{ km/h}}$
- Pour un mouvement uniforme, la distance est proportionnelle à la durée : le graphique est une droite qui passe par l'origine, et sa pente est la vitesse.
- La vitesse moyenne d'un trajet n'est pas, en général, la moyenne des vitesses.
- Image mentale : des empreintes de pas prises chaque seconde. Des pas égaux, vitesse constante ; des pas qui s'allongent, on accélère.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Dire si un objet bouge | choisir d'abord le référentiel | Ce que la notion représente |
| Reconnaître la nature d'un mouvement | distances parcourues pendant des durées égales : égales, croissantes, décroissantes | Exercice 4 |
| Calculer une vitesse moyenne | $v = d / t$, avec $d$ en m et $t$ en s | Les formules |
| Trouver une distance | $d = v \times t$ | Les formules |
| Trouver une durée de trajet | $t = d / v$ | Exercices 5 et 6 |
| Passer des m/s aux km/h | multiplier par 3,6 ; diviser dans l'autre sens | Les formules |
| Passer des mm/s aux mm/min | multiplier par 60 | Exercice 2 |
| Comparer deux vitesses | les exprimer dans la même unité | Exercice 3 |
| Vitesse moyenne d'un trajet en plusieurs phases | distance totale ÷ durée totale, jamais la moyenne des vitesses | Exercices 5 et 6 |
| Compter des cycles par heure | 3 600 ÷ durée d'un cycle en s | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Observer et décrire différents mouvements*, Éduscol, mars 2016](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c3sctesequencesmouvementapportprof-dm614432pdf-81954.pdf) : preuve « À vitesse constante, la distance est proportionnelle à la durée ».
- [Ministère de l'Éducation nationale, *Comment optimiser une performance en lancer de Vortex ?*, Éduscol, mars 2016](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4phchmouvementvortexnd593686pdf-78132.pdf) : preuve « De v = d / t aux deux autres écritures ».
- [Rolf Gruetter, *Physique I, leçon 1 : cinématique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, 2013](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_01.pdf) : preuve « D'où vient le nombre 3,6 », pour l'égalité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition, 2019](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : même preuve, pour la durée d'une heure.

## Vidéos et liens

- [Vidéo — Yvan Monka : effectuer des calculs de vitesse](https://youtu.be/1t6fCpwVT6o)
- [Vidéo — Yvan Monka : convertir des unités de grandeurs quotients](https://youtu.be/5LaL_SJVLoI)
- [Vidéo — Paul Olivier : décrire un mouvement](https://youtu.be/Zzt6HpCXvnM)
- [Vidéos : décrire un mouvement, trajectoire et référentiel, 3ème (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9crire+un+mouvement+trajectoire+r%C3%A9f%C3%A9rentiel+3%C3%A8me)
- [Vidéos : calculer une vitesse moyenne, 3ème (YouTube)](https://www.youtube.com/results?search_query=calculer+une+vitesse+moyenne+3%C3%A8me+physique)
- [Vidéos : convertir des m/s en km/h (YouTube)](https://www.youtube.com/results?search_query=convertir+m%2Fs+en+km%2Fh)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
