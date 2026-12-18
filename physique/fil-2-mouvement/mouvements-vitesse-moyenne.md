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

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « Mouvement et interactions » : caractériser un mouvement, relation entre vitesse, distance et durée dans un mouvement uniforme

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

> **Piège n°2** : calculer la vitesse moyenne d'un aller-retour en faisant la moyenne des deux vitesses. Un aller à 1,5 m/s et un retour à 0,6 m/s ne donnent pas 1,05 m/s : le retour, plus lent, dure plus longtemps et pèse davantage. On revient toujours à la définition, distance totale divisée par durée totale (voir l'exercice 6).

> **Piège n°3** : oublier le référentiel. Dire « la pièce est immobile » n'a de sens que si l'on précise par rapport à quoi : elle est immobile par rapport au tapis, mais en mouvement par rapport au sol.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un chariot filoguidé dans l'allée

**Difficulté : 1/5**

**Énoncé.** Un chariot filoguidé transporte une palette dans une allée droite de l'atelier. Il parcourt 36 m en 1 min, à vitesse constante.

1. Par rapport à quel objet la palette est-elle immobile ? Par rapport à quel objet est-elle en mouvement ?
2. Calculer la vitesse moyenne du chariot en m/s, puis en km/h.

**Solution**

1. **Référentiel.** La palette est immobile par rapport au chariot qui la porte, et en mouvement par rapport au sol de l'atelier.
2. **Vitesse.** On convertit 1 min en 60 s : $v = 36 / 60 = 0{,}6$ m/s, soit $0{,}6 \times 3{,}6 = 2{,}16$ km/h.

::: demonstration

**Données.** Distance $d = 36$ m ; durée $t = 1$ min $= 60$ s.

**On cherche.** La vitesse moyenne en m/s et en km/h.

**Raisonnement.** Démonstration directe : on exprime la distance en mètres et la durée en secondes, puis on applique $v = d / t$.

**Étape 1, la vitesse en m/s.**

$$v = \frac{d}{t} = \frac{36}{60} = 0{,}6 \text{ m/s}$$

**Étape 2, la conversion.** Une vitesse de 1 m/s vaut 3,6 km/h :

$$v = 0{,}6 \times 3{,}6 = 2{,}16 \text{ km/h}$$

**Conclusion.** Le chariot roule à 0,6 m/s, soit 2,16 km/h.

:::

```python run
DISTANCE_M = 36
DURATION_S = 60
MS_TO_KMH = 3.6


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


speed = DISTANCE_M / DURATION_S
print(f"v = {fr(speed, 1)} m/s")
print(f"v = {fr(speed * MS_TO_KMH)} km/h")
```

![Exercice 1 : distance parcourue par le chariot filoguidé en fonction du temps ; droite par l'origine qui passe par (60 s ; 36 m) ; vitesse 0,6 m/s, soit 2,16 km/h](img/mvt-chariot.svg)

**Sur le graphe.**

- **Droite bleue.** La distance augmente de 0,6 m chaque seconde : le mouvement est uniforme.
- **Point orange.** Au bout de 60 s, le chariot a parcouru 36 m.
- **Interprétation.** La distance est proportionnelle à la durée : la pente de la droite est la vitesse.

## Exercice 2 — La vitesse d'avance en perçage

**Difficulté : 2/5**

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

## Exercice 3 — Deux convoyeurs à comparer

**Difficulté : 3/5**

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

## Exercice 4 — Le coulisseau d'une presse

**Difficulté : 3/5**

**Énoncé.** On filme le coulisseau d'une presse qui descend en ligne droite. Toutes les 0,1 s, ses positions sont 0 ; 2 ; 6 ; 12 et 20 cm.

1. Calculer la distance parcourue pendant chaque intervalle de 0,1 s. Quelle est la nature du mouvement ?
2. Calculer la vitesse moyenne pendant le premier et pendant le dernier intervalle, en m/s.
3. Calculer la vitesse moyenne sur les 0,4 s.

**Solution**

1. **Écarts.** 2 ; 4 ; 6 et 8 cm : les écarts augmentent, le mouvement est rectiligne et accéléré.
2. **Intervalles.** Premier : $0{,}02 / 0{,}1 = 0{,}2$ m/s. Dernier : $0{,}08 / 0{,}1 = 0{,}8$ m/s.
3. **Sur 0,4 s.** $v = 0{,}20 / 0{,}4 = 0{,}5$ m/s.

::: demonstration

**Données.** Positions 0 ; 2 ; 6 ; 12 ; 20 cm, relevées toutes les 0,1 s.

**On cherche.** Les écarts, la nature du mouvement et trois vitesses moyennes.

**Raisonnement.** Démonstration directe : on compare les distances parcourues pendant des durées égales, puis on applique $v = d / t$ en mètres et en secondes.

**Étape 1, les écarts.** On soustrait les positions successives : $2 - 0 = 2$ ; $6 - 2 = 4$ ; $12 - 6 = 6$ ; $20 - 12 = 8$ cm. Ils augmentent : le mouvement est accéléré.

**Étape 2, le premier intervalle.** 2 cm valent 0,02 m :

$$v_1 = \frac{0{,}02}{0{,}1} = 0{,}2 \text{ m/s}$$

**Étape 3, le dernier intervalle.** 8 cm valent 0,08 m :

$$v_4 = \frac{0{,}08}{0{,}1} = 0{,}8 \text{ m/s}$$

**Étape 4, sur toute la durée.** Le coulisseau parcourt 20 cm, soit 0,20 m, en 0,4 s :

$$v = \frac{0{,}20}{0{,}4} = 0{,}5 \text{ m/s}$$

**Conclusion.** Le mouvement est accéléré ; la vitesse moyenne passe de 0,2 à 0,8 m/s, et vaut 0,5 m/s sur l'ensemble.

:::

```python run
POSITIONS_CM = (0, 2, 6, 12, 20)
STEP_S = 0.1
CM_TO_M = 0.01


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


gaps = [after - before for before, after in zip(POSITIONS_CM, POSITIONS_CM[1:])]
print("écarts :", " ; ".join(str(gap) for gap in gaps), "cm")
for number, gap in enumerate(gaps, start=1):
    print(f"intervalle {number} : v = {fr(gap * CM_TO_M / STEP_S)} m/s")
total_time = STEP_S * len(gaps)
print(f"sur {fr(total_time)} s : v = {fr(POSITIONS_CM[-1] * CM_TO_M / total_time)} m/s")
```

![Exercice 4 : chronophotographie du coulisseau d'une presse toutes les 0,1 s ; positions 0, 2, 6, 12 et 20 cm ; écarts 2, 4, 6 et 8 cm qui augmentent : mouvement accéléré ; vitesse moyenne 0,5 m/s sur 0,4 s](img/mvt-presse.svg)

**Sur le schéma.**

- **Points bleus.** Les positions successives du coulisseau, de plus en plus espacées.
- **Écarts orange.** 2, 4, 6 puis 8 cm pendant des durées égales.
- **Interprétation.** Des écarts qui augmentent signent un mouvement accéléré : la vitesse moyenne de 0,5 m/s cache des vitesses de 0,2 à 0,8 m/s.

## Exercice 5 — Le trajet d'un pont roulant

**Difficulté : 4/5**

**Énoncé.** Un pont roulant déplace une charge en ligne droite en trois phases. Il démarre et parcourt 4 m en 8 s ; il roule ensuite 10 m à la vitesse constante de 0,8 m/s ; il ralentit enfin et parcourt 2 m en 5 s.

1. Calculer la vitesse moyenne de la première et de la dernière phase.
2. Calculer la durée de la deuxième phase.
3. Calculer la vitesse moyenne sur tout le trajet. Est-elle égale à la moyenne des trois vitesses ?

**Solution**

1. **Phases 1 et 3.** $4 / 8 = 0{,}5$ m/s et $2 / 5 = 0{,}4$ m/s.
2. **Phase 2.** $t = 10 / 0{,}8 = 12{,}5$ s.
3. **Trajet.** $d = 4 + 10 + 2 = 16$ m en $8 + 12{,}5 + 5 = 25{,}5$ s : $v \approx 0{,}63$ m/s. La moyenne des trois vitesses donnerait environ 0,57 m/s : ce n'est pas la même chose, car les phases n'ont pas la même durée.

::: demonstration

**Données.** Phase 1 : 4 m en 8 s ; phase 2 : 10 m à 0,8 m/s ; phase 3 : 2 m en 5 s.

**On cherche.** Les vitesses des phases 1 et 3, la durée de la phase 2 et la vitesse moyenne du trajet.

**Raisonnement.** Démonstration directe : on applique $v = d / t$ à chaque phase, puis à la distance totale et à la durée totale.

**Étape 1, les phases 1 et 3.** $v_1 = 4 / 8 = 0{,}5$ m/s et $v_3 = 2 / 5 = 0{,}4$ m/s.

**Étape 2, la phase 2.** On isole la durée dans $v = d / t$ :

$$t_2 = \frac{d_2}{v_2} = \frac{10}{0{,}8} = 12{,}5 \text{ s}$$

**Étape 3, le trajet complet.** Distance totale et durée totale :

$$v = \frac{4 + 10 + 2}{8 + 12{,}5 + 5} = \frac{16}{25{,}5} \approx 0{,}63 \text{ m/s}$$

**Étape 4, la comparaison.** La moyenne des trois vitesses vaut $(0{,}5 + 0{,}8 + 0{,}4) / 3 \approx 0{,}57$ m/s, différente de 0,63 m/s.

**Conclusion.** La vitesse moyenne du trajet vaut environ 0,63 m/s : la phase rapide, la plus longue, compte davantage.

:::

```python run
PHASES = ((4, 8), (10, None), (2, 5))   # (distance in m, duration in s)
CRUISE_SPEED = 0.8                       # m/s, phase 2


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


durations = [time if time else distance / CRUISE_SPEED for distance, time in PHASES]
speeds = [distance / time for (distance, _), time in zip(PHASES, durations)]
total_distance = sum(distance for distance, _ in PHASES)
total_time = sum(durations)
print("vitesses :", " ; ".join(fr(speed) for speed in speeds), "m/s")
print(f"durée de la phase 2 : {fr(durations[1], 1)} s")
print(f"trajet : {total_distance} m en {fr(total_time, 1)} s, v = {fr(total_distance / total_time)} m/s")
print(f"moyenne des trois vitesses : {fr(sum(speeds) / len(speeds))} m/s")
```

![Exercice 5 : distance parcourue par le pont roulant en fonction du temps ; trois segments : 4 m en 8 s, 10 m en 12,5 s à 0,8 m/s, 2 m en 5 s ; 16 m en 25,5 s, vitesse moyenne 0,63 m/s](img/mvt-pont.svg)

**Sur le graphe.**

- **Trois segments bleus.** Le plus pentu est la phase 2, la plus rapide.
- **Tirets orange.** La droite de l'origine au point (25,5 s ; 16 m) a pour pente la vitesse moyenne, 0,63 m/s.
- **Interprétation.** La vitesse moyenne relie le départ à l'arrivée : elle ignore le détail des phases.

## Exercice 6 — Le temps de cycle d'un robot

**Difficulté : 4/5**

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

## Exercice 7 — La tournée d'un véhicule autoguidé (exercice pivot : régler la vitesse)

**Difficulté : 5/5**

**Énoncé.** Un véhicule autoguidé fait des allers-retours entre le magasin et une ligne d'assemblage, à 120 m. Il roule à l'aller à 1,2 m/s et au retour à 1,5 m/s, la vitesse maximale autorisée dans cette allée. À la ligne, on le décharge ; cinq mesures de cette durée ont donné 35, 42, 38, 45 et 40 s. La ligne demande 17 livraisons par heure.

![Exercice 7 : véhicule autoguidé entre le magasin et la ligne d'assemblage, à 120 m ; aller à 1,2 m/s, retour à 1,5 m/s ; déchargement mesuré de 35 à 45 s ; objectif 17 livraisons par heure](img/mvt-agv.svg)

**Rappel.** [La moyenne d'une série](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est la somme des valeurs divisée par leur nombre ; la plus grande valeur donne le cas le plus défavorable.

**Rappel.** [À vitesse constante](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), la distance est proportionnelle à la durée : $d = v \times t$, donc $t = d / v$.

1. Calculer la durée moyenne et la durée maximale du déchargement.
2. Calculer la durée d'un cycle moyen. Combien de livraisons le véhicule fait-il en une heure ?
3. On règle l'aller à 1,5 m/s, comme le retour. Reprendre le calcul avec le déchargement le plus long.
4. Quel réglage choisir ?

**Solution**

1. **Déchargement.** Moyenne $200 / 5 = 40$ s ; maximum 45 s.
2. **Cycle actuel.** Aller $120 / 1{,}2 = 100$ s, retour $120 / 1{,}5 = 80$ s : cycle moyen $100 + 40 + 80 = 220$ s, soit $3\,600 / 220 \approx 16{,}4$ livraisons par heure, moins que 17.
3. **Aller à 1,5 m/s.** Aller 80 s ; cycle le plus long $80 + 45 + 80 = 205$ s, soit $3\,600 / 205 \approx 17{,}6$ livraisons par heure.
4. **Choix.** Même dans le cas le plus défavorable, le nouveau réglage dépasse 17 livraisons par heure.

**Décision : régler l'aller du véhicule à 1,5 m/s ; il assure alors environ 17,6 livraisons par heure même avec le déchargement le plus long.**

::: demonstration

**Données.** Distance $d = 120$ m ; aller à 1,2 m/s, puis 1,5 m/s ; retour à 1,5 m/s ; déchargements 35, 42, 38, 45 et 40 s ; objectif 17 livraisons par heure.

**On cherche.** La durée du cycle et le nombre de livraisons par heure pour les deux réglages.

**Raisonnement.** Démonstration directe : chaque trajet dure $t = d / v$ ; un cycle additionne aller, déchargement et retour ; une heure compte 3 600 s.

**Étape 1, le déchargement.** La somme vaut $35 + 42 + 38 + 45 + 40 = 200$ s, donc la moyenne vaut $200 / 5 = 40$ s ; le maximum vaut 45 s.

**Étape 2, les trajets.**

$$t_{\text{aller}} = \frac{120}{1{,}2} = 100 \text{ s} \qquad t_{\text{retour}} = \frac{120}{1{,}5} = 80 \text{ s}$$

**Étape 3, le réglage actuel.** Un cycle moyen dure $100 + 40 + 80 = 220$ s ; en une heure :

$$N = \frac{3\,600}{220} \approx 16{,}4 < 17$$

**Étape 4, l'aller à 1,5 m/s.** L'aller dure alors 80 s ; avec le déchargement le plus long, un cycle dure $80 + 45 + 80 = 205$ s :

$$N = \frac{3\,600}{205} \approx 17{,}6 > 17$$

**Conclusion.** Avec l'aller à 1,5 m/s, le véhicule tient l'objectif même dans le cas le plus défavorable.

:::

```python run
DISTANCE_M = 120
SPEEDS_GO = (1.2, 1.5)        # m/s, current and new setting
SPEED_BACK = 1.5              # m/s
UNLOADING_S = (35, 42, 38, 45, 40)
SECONDS_PER_HOUR = 3600
TARGET_PER_HOUR = 17


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


mean_unloading = sum(UNLOADING_S) / len(UNLOADING_S)
print(f"déchargement : moyenne {fr(mean_unloading, 0)} s, maximum {max(UNLOADING_S)} s")
back = DISTANCE_M / SPEED_BACK
for speed in SPEEDS_GO:
    go = DISTANCE_M / speed
    for label, unloading in (("moyen", mean_unloading), ("le plus long", max(UNLOADING_S))):
        cycle = go + unloading + back
        deliveries = SECONDS_PER_HOUR / cycle
        verdict = "objectif tenu" if deliveries >= TARGET_PER_HOUR else "objectif manqué"
        print(f"aller à {fr(speed)} m/s, cycle {label} : {fr(cycle, 0)} s, {fr(deliveries)} livraisons/h, {verdict}")
```

![Exercice 7 : position du véhicule autoguidé pendant un cycle ; aller de 120 m, arrêt de déchargement, retour ; avec l'aller à 1,2 m/s et un déchargement moyen de 40 s, le cycle dure 220 s ; avec l'aller à 1,5 m/s et le déchargement le plus long de 45 s, il dure 205 s](img/mvt-agv-graphe.svg)

**Sur le graphe.**

- **Tracé bleu.** Le réglage actuel : aller en 100 s, arrêt de 40 s, retour en 80 s ; le cycle finit à 220 s.
- **Tracé orange.** L'aller à 1,5 m/s, avec l'arrêt le plus long de 45 s ; le cycle finit à 205 s.
- **Tirets rouges.** La durée maximale d'un cycle pour 17 livraisons par heure, $3\,600 / 17 \approx 212$ s.
- **Interprétation.** Le tracé orange revient au magasin avant la limite, même dans le pire cas : le réglage convient.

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
| Calculer une vitesse en m/s et en km/h | $v = d / t$, puis × 3,6 | Exercice 1 |
| Convertir une vitesse d'avance | mm/s × 60 = mm/min | Exercice 2 |
| Comparer deux vitesses | les exprimer dans la même unité | Exercice 3 |
| Lire une chronophotographie | écarts croissants : mouvement accéléré | Exercice 4 |
| Vitesse moyenne d'un trajet en plusieurs phases | distance totale / durée totale | Exercice 5 |
| Trouver une durée de trajet | $t = d / v$ | Exercice 6 |
| Tenir une cadence de livraison | cycle = aller + arrêt + retour, comparé à 3 600 / N | Exercice 7 |

# Ressources et liens

- [Vidéos : décrire un mouvement, trajectoire et référentiel, 3ème (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9crire+un+mouvement+trajectoire+r%C3%A9f%C3%A9rentiel+3%C3%A8me)
- [Vidéos : calculer une vitesse moyenne, 3ème (YouTube)](https://www.youtube.com/results?search_query=calculer+une+vitesse+moyenne+3%C3%A8me+physique)
- [Vidéos : convertir des m/s en km/h (YouTube)](https://www.youtube.com/results?search_query=convertir+m%2Fs+en+km%2Fh)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
