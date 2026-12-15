---
id: Timmy-PHY-MVT-MVIT-002
titre: Mouvements et vitesse moyenne : décrire avant de calculer
niveau: debutant
classe: 3ème
tags: [3eme, mouvement, trajectoire, vitesse moyenne, relativité du mouvement, conversion d'unités]
ordre: 1
resume: Pour décrire un mouvement, on précise l'objet de référence, la trajectoire et l'évolution de la vitesse. La vitesse moyenne se calcule avec v = d / t, en exprimant la distance en mètres et la durée en secondes.
---

> **Fil rouge 2 (mouvement)** · **Point de départ du fil** · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (à vitesse constante, la distance est proportionnelle à la durée) · **Sert à** : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md) (2nde), [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère)

# Ce que la notion représente

## Un mouvement se décrit par rapport à un objet de référence

Une pièce posée sur un tapis roulant est-elle en mouvement ? Pour l'opérateur assis au poste de contrôle, oui : elle se rapproche de lui. Pour une autre pièce posée à côté d'elle sur le même tapis, non : leur distance ne change pas. Les deux réponses sont justes, car elles ne sont pas données **par rapport au même objet**.

On ne peut donc décrire un mouvement qu'après avoir choisi un **objet de référence**, que l'on appelle le **référentiel**. À l'atelier, on choisit le plus souvent le sol, ou ce qui est fixé au sol : un bâti de machine, un mur.

C'est ce qu'on appelle la **relativité du mouvement** : un même objet peut être immobile par rapport à un référentiel et en mouvement par rapport à un autre.

::: facile
Une pièce est sur un tapis roulant.
Pour l'opérateur, elle bouge.
Pour une autre pièce du tapis, elle reste immobile.
On choisit donc un objet de référence : le **référentiel**.
:::

## Trajectoire et évolution de la vitesse

Une fois le référentiel choisi, on décrit le mouvement par deux caractéristiques.

- La **trajectoire** est l'ensemble des positions successives occupées par l'objet. Elle peut être **rectiligne** (une portion de droite, comme le chariot d'un tour) ou **circulaire** (un arc de cercle, comme un point de la périphérie d'une meule).
- La **vitesse** peut rester constante, augmenter ou diminuer. On dit alors que le mouvement est **uniforme**, **accéléré** ou **ralenti**.

Pour savoir lequel, on relève la position de l'objet à intervalles de temps réguliers, par exemple toutes les secondes. Si les écarts entre deux positions successives sont égaux, le mouvement est uniforme ; s'ils augmentent, il est accéléré ; s'ils diminuent, il est ralenti.

![Positions d'un chariot relevées chaque seconde : écarts égaux (uniforme), écarts qui grandissent (accéléré), écarts qui diminuent (ralenti)](img/mvt-chrono.svg)

::: facile
La **trajectoire** est le chemin suivi par l'objet.
Elle peut être droite ou courbe.
La vitesse peut rester la même : le mouvement est **uniforme**.
Elle peut augmenter : le mouvement est **accéléré**.
Elle peut baisser : le mouvement est **ralenti**.
:::

## La vitesse moyenne

Lorsque la vitesse varie au cours du trajet, on peut tout de même la résumer par un seul nombre : la **vitesse moyenne**. C'est la vitesse constante qu'il aurait fallu garder pour parcourir la même distance dans la même durée.

Elle ne tient compte que de la distance totale et de la durée totale, et ignore tout ce qui s'est passé entre le départ et l'arrivée.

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

## La relation entre vitesse, distance et durée

La vitesse moyenne $v$ d'un objet qui parcourt la distance $d$ pendant la durée $t$ vaut :

$$v = \frac{d}{t}$$

Dans le Système international d'unités, la distance s'exprime en mètres (m), la durée en secondes (s) et la vitesse en mètres par seconde (m/s). On en tire les deux autres écritures de la même relation :

$$d = v \times t \qquad t = \frac{d}{v}$$

**Ce que cela représente.**

- **Données.** Un mouvement uniforme : la vitesse garde la même valeur.
- **Résultat.** $d = v \times t$ : la distance est **proportionnelle** à la durée. À 0,3 m/s, $d = 0{,}3 \times 10 = 3$ m en 10 s.
- **Interprétation.** Le graphique de la distance en fonction du temps est une droite qui passe par l'origine ; un objet deux fois plus rapide donne une droite deux fois plus pentue.

![Distance en fonction du temps pour un mouvement uniforme : d = 0,3 t, droite passant par l'origine ; en 10 s, 3 m ; à 0,6 m/s la droite est deux fois plus pentue](img/mvt-dt.svg)

## Convertir des mètres par seconde en kilomètres par heure

Une heure compte 3 600 secondes et un kilomètre 1 000 mètres. Un objet qui avance de 1 m chaque seconde parcourt donc 3 600 m, soit 3,6 km, en une heure :

$$1 \text{ m/s} = 3{,}6 \text{ km/h}$$

**Ce que cela représente.**

- **Données.** Une vitesse exprimée en m/s ou en km/h, avec 1 h = 3600 s et 1 km = 1000 m.
- **Méthode.** En 1 h, soit 3600 s, un objet à 1 m/s parcourt 3600 m, soit 3,6 km : $1 \text{ m/s} = 3{,}6 \text{ km/h}$.
- **Résultat.** $v_{\text{km/h}} = 3{,}6 \times v_{\text{m/s}}$ et $v_{\text{m/s}} = v_{\text{km/h}} / 3{,}6$.
- **Interprétation.** Une vitesse en km/h est toujours un nombre plus grand que la même vitesse en m/s.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $v$ | vitesse moyenne, en m/s | tapis d'alimentation à 0,3 m/s |
| $d$ | distance parcourue, en m | longueur du tapis, course d'un robot |
| $t$ | durée du parcours, en s | temps de cycle d'une machine |
| m/s et km/h | $1 \text{ m/s} = 3{,}6 \text{ km/h}$ | limite de 2 km/h en zone piétonne |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Proportionnalité<br/>(maths, 3ème)"] --> N["Vitesse moyenne<br/>(3ème)"]
    N --> I["Vitesse instantanée<br/>(2nde)"]
    I --> A["Mouvement accéléré,<br/>chute libre (1ère)"]
    A --> P["Mouvement dans<br/>un champ (Tle)"]
    P --> C["Cinématique et<br/>dynamique (BUT)"]
```

Ce cours ouvre le fil 2. On y apprend à **décrire** un mouvement avant de chercher à l'expliquer. La relation $v = d / t$ n'est qu'une [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) entre distance et durée.

En Seconde, la vitesse moyenne devient [vitesse instantanée](mouvement-vitesse-instantanee.md), calculée sur une durée très courte, et l'on relie l'évolution de la vitesse aux forces grâce au [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md). En Première, on étudie les mouvements dont la vitesse augmente régulièrement, comme la [chute libre](mrua-chute-libre.md). Au BUT, la cinématique décrit le mouvement des pièces de mécanismes complets.

# Exemple travaillé

**Un tapis d'alimentation transporte des pièces sur une longueur de 4,5 m en 15 s.** Le règlement de l'atelier limite la vitesse des convoyeurs à 2 km/h dans la zone où circulent les piétons. Le tapis est-il conforme ?

**Étape 1, préciser le référentiel et le mouvement.** On étudie le mouvement d'une pièce par rapport au sol de l'atelier. Sa trajectoire est rectiligne, et l'on suppose son mouvement uniforme.

**Étape 2, calculer la vitesse en m/s.** La distance est en mètres et la durée en secondes, on applique directement la formule :

$$v = \frac{d}{t} = \frac{4{,}5}{15} = 0{,}3 \text{ m/s}$$

**Étape 3, convertir en km/h.**

$$v = 0{,}3 \times 3{,}6 = 1{,}08 \text{ km/h}$$

**Étape 4, conclure.** $1{,}08 < 2$ : le tapis respecte la limite. On peut aussi raisonner en m/s : la limite vaut $2 / 3{,}6 \approx 0{,}56$ m/s, et $0{,}3 < 0{,}56$.

![Distance parcourue par la pièce en fonction du temps : la droite du tapis passe par (15 s ; 4,5 m) et reste sous la droite de la limite de 2 km/h, soit 0,56 m/s](img/mvt-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** C'est le tapis ; elle passe par le point (15 s ; 4,5 m).
- **Droite rouge.** En pointillés, elle représente un convoyeur qui roulerait exactement à la limite de 2 km/h.
- **Zone verte.** Tant que la droite du tapis y reste, sous la droite rouge, le tapis est conforme.
- **Interprétation.** Plus une droite est pentue, plus la vitesse est grande.

# Pièges classiques

> **Piège classique** : mélanger les unités. Une distance en kilomètres divisée par une durée en minutes ne donne ni des km/h ni des m/s. La méthode sûre : convertir la distance en mètres et la durée en secondes **avant** le calcul, puis convertir le résultat à la fin si l'énoncé le demande.

> **Piège n°2** : calculer la vitesse moyenne d'un aller-retour en faisant la moyenne des deux vitesses. Un aller à 1,5 m/s et un retour à 0,6 m/s ne donnent pas 1,05 m/s : le retour, plus lent, dure plus longtemps et pèse davantage. On revient toujours à la définition, distance totale divisée par durée totale (voir l'exercice 3).

> **Piège n°3** : oublier le référentiel. Dire « la pièce est immobile » n'a de sens que si l'on précise par rapport à quoi : elle est immobile par rapport au tapis, mais en mouvement par rapport au sol.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La vitesse d'avance en perçage

Sur une perceuse à colonne, le foret descend de 40 mm (approche et perçage compris) en 8 s, à vitesse constante.

1. Calculer la vitesse d'avance moyenne en mm/s.
2. Exprimer cette vitesse en mm/min, puis en m/min, l'unité utilisée dans les fiches de conditions de coupe.

**Solution**

1. La distance est en millimètres et la durée en secondes :

   $$v = \frac{40}{8} = 5 \text{ mm/s}$$

2. En une minute, soit 60 s, le foret parcourt :

   $$5 \times 60 = 300 \text{ mm}$$

   La vitesse d'avance vaut donc 300 mm/min, c'est-à-dire **0,3 m/min**, puisque 1 m = 1 000 mm.

::: demonstration

**Données.** $d = 40$ mm ; $t = 8$ s ; mouvement rectiligne uniforme du foret par rapport au bâti.

**Vitesse en mm/s.**

$$v = \frac{d}{t} = \frac{40 \text{ mm}}{8 \text{ s}} = 5 \text{ mm/s}$$

**Conversion en mm/min.** 1 min = 60 s, donc :

$$v = 5 \text{ mm/s} \times 60 \text{ s/min} = 300 \text{ mm/min}$$

**Conversion en m/min.** 1 m = 1 000 mm, donc :

$$v = \frac{300}{1\,000} = 0{,}3 \text{ m/min}$$

**Conclusion.** La vitesse d'avance vaut 5 mm/s, soit 300 mm/min ou 0,3 m/min.

:::

```python run
d_mm, t_s = 40, 8
v = d_mm / t_s              # mm/s
v_mm_min = v * 60           # 60 s dans une minute
v_m_min = v_mm_min / 1000   # 1000 mm dans un mètre
print(f"v = {v} mm/s = {v_mm_min:.0f} mm/min = {v_m_min} m/min")
```

![Course du foret en fonction du temps : droite de 0 à 40 mm en 8 s, pente 5 mm/s (10 mm en 2 s) ; 300 mm/min soit 0,3 m/min](img/mvt-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** La course du foret passe par l'origine et par le point (8 s ; 40 mm) : le mouvement est uniforme.
- **Triangle vert.** Il permet de lire la pente : 10 mm gagnés en 2 s, soit 5 mm chaque seconde.
- **Interprétation.** Cette pente est la vitesse d'avance du foret, 5 mm/s.

## Exercice 2 — Deux convoyeurs à comparer

La fiche technique du convoyeur A indique une vitesse de 0,4 m/s. Celle du convoyeur B indique 24 m/min.

1. Lequel est le plus rapide ?
2. Pourquoi ne faut-il pas comparer directement 0,4 et 24 ?

**Solution**

1. On exprime les deux vitesses dans la même unité. Le convoyeur B parcourt 24 m en 1 min, soit 24 m en 60 s :

   $$v_B = \frac{24}{60} = 0{,}4 \text{ m/s}$$

   Les deux convoyeurs vont **à la même vitesse**.

2. Les deux nombres ne sont pas exprimés dans la même unité : comparer 0,4 et 24 reviendrait à comparer des mètres par seconde et des mètres par minute, ce qui ferait croire, à tort, que B est 60 fois plus rapide.

::: demonstration

**Données.** $v_A = 0{,}4$ m/s ; $v_B = 24$ m/min.

**Conversion de $v_B$ en m/s.** On divise la distance parcourue en une minute par 60 s :

$$v_B = \frac{d}{t} = \frac{24 \text{ m}}{60 \text{ s}} = 0{,}4 \text{ m/s}$$

**Comparaison.**

$$v_A = v_B = 0{,}4 \text{ m/s}$$

**Conclusion.** Les deux convoyeurs ont la même vitesse : seules les unités diffèrent.

:::

```python run
v_A = 0.4          # m/s
v_B = 24 / 60      # 24 m en 60 s
print(f"v_A = {v_A} m/s ; v_B = {v_B} m/s")
print("même vitesse" if abs(v_A - v_B) < 1e-9 else "vitesses différentes")
```

![Distance en fonction du temps pour les deux convoyeurs : la droite de A (0,4 m/s) passe par tous les points de B, jusqu'à 24 m en 60 s](img/mvt-graphe-ex2.svg)

**Sur le graphe.**

- **Points orange.** Ce sont les positions de B : 4 m toutes les 10 s, jusqu'à 24 m en 60 s.
- **Droite bleue.** C'est le convoyeur A ; tous les points de B sont dessus.
- **Interprétation.** Les deux convoyeurs parcourent les mêmes distances dans les mêmes durées : deux mouvements uniformes de même vitesse ont la même droite.

## Exercice 3 — Le temps de cycle d'un robot (exercice pivot : production)

Un robot de palettisation se déplace sur un rail. Sa pince parcourt 1,2 m entre le convoyeur et la palette. L'aller, pince chargée, dure 0,8 s ; le retour, à vide, se fait à la vitesse constante de 0,6 m/s.

![Robot de palettisation sur rail : 1,2 m entre le convoyeur et la palette ; aller chargé en 0,8 s, retour à vide à 0,6 m/s](img/mvt-montage.svg)

1. Calculer la vitesse moyenne de l'aller.
2. Calculer la durée du retour.
3. Calculer la durée d'un cycle complet (aller et retour).
4. Calculer la vitesse moyenne sur le cycle. Est-elle égale à la moyenne des deux vitesses ?

**Solution**

1. À l'aller :

   $$v_{\text{aller}} = \frac{1{,}2}{0{,}8} = 1{,}5 \text{ m/s}$$

2. Au retour, on connaît la distance et la vitesse :

   $$t_{\text{retour}} = \frac{d}{v} = \frac{1{,}2}{0{,}6} = 2{,}0 \text{ s}$$

3. Le cycle dure :

   $$t_{\text{cycle}} = 0{,}8 + 2{,}0 = 2{,}8 \text{ s}$$

4. Sur le cycle, la pince parcourt $2 \times 1{,}2 = 2{,}4$ m en 2,8 s :

   $$v_{\text{moy}} = \frac{2{,}4}{2{,}8} \approx 0{,}86 \text{ m/s}$$

   La moyenne des deux vitesses vaudrait $(1{,}5 + 0{,}6) / 2 = 1{,}05$ m/s : c'est faux, car le retour dure deux fois et demie plus longtemps que l'aller.

::: demonstration

**Données.** $d = 1{,}2$ m ; $t_{\text{aller}} = 0{,}8$ s ; $v_{\text{retour}} = 0{,}6$ m/s.

**Aller.**

$$v_{\text{aller}} = \frac{d}{t_{\text{aller}}} = \frac{1{,}2}{0{,}8} = 1{,}5 \text{ m/s}$$

**Retour.**

$$t_{\text{retour}} = \frac{d}{v_{\text{retour}}} = \frac{1{,}2}{0{,}6} = 2{,}0 \text{ s}$$

**Cycle.**

$$t_{\text{cycle}} = t_{\text{aller}} + t_{\text{retour}} = 0{,}8 + 2{,}0 = 2{,}8 \text{ s}$$

**Vitesse moyenne sur le cycle.**

$$v_{\text{moy}} = \frac{d_{\text{totale}}}{t_{\text{totale}}} = \frac{2 \times 1{,}2}{2{,}8} = \frac{2{,}4}{2{,}8} \approx 0{,}857 \text{ m/s}$$

**Conclusion.** $v_{\text{moy}} \approx 0{,}86$ m/s, différent de 1,05 m/s, la moyenne des deux vitesses : la vitesse moyenne n'est pas la moyenne des vitesses.

:::

```python run
d, t_aller, v_retour = 1.2, 0.8, 0.6
v_aller = d / t_aller
t_retour = d / v_retour
t_cycle = t_aller + t_retour
v_moy = 2 * d / t_cycle
print(f"aller : {v_aller:.1f} m/s ; retour : {t_retour:.1f} s ; cycle : {t_cycle:.1f} s")
print(f"vitesse moyenne : {v_moy:.2f} m/s (et non {(v_aller + v_retour) / 2:.2f} m/s)")
```

![Position de la pince au cours du cycle : montée de 0 à 1,2 m en 0,8 s, puis descente jusqu'à 0 en 2,0 s ; cycle de 2,8 s, vitesse moyenne 0,86 m/s](img/mvt-graphe-ex3.svg)

**Sur le graphe.**

- **Segment orange.** L'aller est très pentu, 1,5 m/s, et court en durée.
- **Segment violet.** Le retour est moins pentu, 0,6 m/s, et dure 2,0 s : il occupe la plus grande partie du cycle.
- **Interprétation.** C'est le retour qu'il faudrait accélérer pour gagner en cadence : à 1,5 m/s, le cycle tomberait à 1,6 s.

# Ce qu'il faut retenir

- Un mouvement se décrit par rapport à un référentiel : un même objet peut être immobile pour l'un et en mouvement pour l'autre.
- On décrit la trajectoire (rectiligne, circulaire) et l'évolution de la vitesse (uniforme, accéléré, ralenti).
- La vitesse moyenne est la distance totale divisée par la durée totale, en m et en s.
  - $\boldsymbol{v = \dfrac{d}{t}}$
  - $\boldsymbol{1 \text{ m/s} = 3{,}6 \text{ km/h}}$
- Pour un mouvement uniforme, la distance est proportionnelle à la durée : sa représentation graphique est une droite passant par l'origine, de pente $v$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Dire si un objet bouge | choisir d'abord le référentiel | Ce que la notion représente |
| Reconnaître la nature d'un mouvement | écarts entre positions : égaux, croissants, décroissants | Ce que la notion représente |
| Calculer une vitesse moyenne | $v = d / t$, en m et en s | Les formules |
| Passer des m/s aux km/h | multiplier par 3,6 | Exemple travaillé |
| Comparer deux vitesses | les exprimer dans la même unité | Exercice 2 |
| Trouver une durée de trajet | $t = d / v$ | Exercice 3 |

# Ressources et liens

- [Vidéos : décrire un mouvement, trajectoire et référentiel, 3ème (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9crire+un+mouvement+trajectoire+r%C3%A9f%C3%A9rentiel+3%C3%A8me)
- [Vidéos : calculer une vitesse moyenne, 3ème (YouTube)](https://www.youtube.com/results?search_query=calculer+une+vitesse+moyenne+3%C3%A8me+physique)
- [Vidéos : convertir des m/s en km/h (YouTube)](https://www.youtube.com/results?search_query=convertir+m%2Fs+en+km%2Fh)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
