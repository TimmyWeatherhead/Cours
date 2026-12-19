---
id: Timmy-PHY-3EM-MVT-002
titre: Mouvement et vitesse : v = d/t
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, mouvement, référentiel, trajectoire, vitesse, m/s, km/h]
ordre: 2
resume: Un objet est en mouvement si sa position change par rapport à un référentiel choisi. La vitesse moyenne v = d/t se mesure en m/s (SI) ; on la convertit en km/h (× 3,6). À l'atelier, le tapis de la cellule de palettisation avance à vitesse constante : on prévoit où sera le carton.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [matière et masse volumique](01-constitution-matiere-masse-volumique.md) · **Sert à** : [forces, poids et équilibre](03-forces-poids-equilibre.md) (une force modifie le mouvement) → lois de Newton (2de) · [chaîne d'information](../technologie-3eme/03-chaine-information.md) (capteur de position)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · mouvement et interactions : décrire un mouvement (référentiel, trajectoire), vitesse moyenne, conversion m/s ↔ km/h

# Ce que la notion représente

## « En mouvement » dépend du référentiel

Le carton posé sur le tapis de la cellule de palettisation est immobile par rapport au **tapis** — mais le tapis avance, donc le carton est en mouvement par rapport au **sol de l'atelier**. Il n'y a pas de mouvement « absolu » : on décrit toujours un mouvement **par rapport à un référentiel**, c'est-à-dire un objet de référence supposé fixe. Ici, le référentiel « sol de l'atelier » est le plus naturel.

::: facile
Un objet est **en mouvement** si sa position change par rapport à un **référentiel**.
Le référentiel, c'est l'objet par rapport auquel on observe.
Tu es assis dans un train qui roule.
Tu es immobile par rapport au train.
Tu es en mouvement par rapport aux arbres.
:::

## La trajectoire est la trace du mouvement

Si on photographie le carton toutes les secondes, ses positions forment une **trajectoire** : une droite si le mouvement est **rectiligne**, un cercle si le mouvement est **circulaire**, une courbe quelconque sinon.

![1. Trajectoire rectiligne du carton sur le tapis (positions à 1 s d'intervalle). 2. Trajectoire circulaire d'un point de la roue du convoyeur. 3. Trajectoire curviligne d'une balle lancée](img/mouvement-trajectoires.svg)

## La vitesse moyenne

La **vitesse moyenne** $v$ d'un objet qui parcourt une distance $d$ pendant une durée $t$ est :

$$v = \frac{d}{t}$$

Unité SI : le **mètre par seconde (m/s)**. On utilise souvent le **km/h** (kilomètre par heure) :

$$1\,\text{m/s} = 3{,}6\,\text{km/h} \qquad 1\,\text{km/h} = \frac{1}{3{,}6}\,\text{m/s} \approx 0{,}278\,\text{m/s}$$

**Ce que cela représente.** La vitesse dit **combien de mètres sont parcourus chaque seconde**. $v = 2\,m/s$ : chaque seconde, l'objet avance de 2 m. C'est une vitesse **moyenne** : elle ne dit pas si l'objet a accéléré ou ralenti en chemin.

::: facile
**Vitesse moyenne** : v = d / t.
Unité : le m/s. 1 m/s = 3,6 km/h.
Exemple : 100 m en 20 s donne v = 5 m/s = 18 km/h.
:::

```mermaid
flowchart TB
    R["Référentiel choisi<br/>(ex. : le sol)"] --> T["Trajectoire<br/>rectiligne, circulaire…"]
    T --> V["Vitesse moyenne<br/>v = d / t (m/s)"]
    V --> C["Conversion<br/>× 3,6 en km/h"]
    V --> U["Prévoir la position<br/>d = v × t à l'atelier"]
```

> **À retenir** : on décrit toujours un mouvement **par rapport à un référentiel**, et la vitesse moyenne se calcule avec $v = d/t$, en m/s dans le SI.

# Les formules

## Vitesse, distance, durée

$$v = \frac{d}{t} \qquad d = v \times t \qquad t = \frac{d}{v}$$

**Ce que cela représente.**

- **Données.** Le tapis de la cellule avance à $v = 0{,}5\,m/s$. Un carton entre sur le tapis à l'instant $t = 0$.
- **Méthode.** Après $t = 6\,s$, la distance parcourue est $d = v \times t$.
- **Résultat.**

  $$d = 0{,}5 \times 6 = 3\,m$$

- **Interprétation.** Le carton est à 3 m de l'entrée du tapis : le capteur de fin de course, placé à 3 m, le détectera 6 s après son arrivée.

![La droite d = v × t avec v = 0,5 m/s : à t = 6 s, d = 3 m ; le capteur de fin de course est placé à 3 m](img/mouvement-graphe-dt.svg)

| Symbole | Signification | Unité SI |
|---|---|---|
| $d$ | distance parcourue | m |
| $t$ | durée | s |
| $v$ | vitesse moyenne | m/s (SI), km/h usuel |

## Le regard du Système international

- Unités de base mobilisées ici : **mètre (m)** pour la distance, **seconde (s)** pour la durée (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- La vitesse SI est le **m/s** : $1\,\text{m/s} = \dfrac{1\,m}{1\,s}$. L'unité km/h est usuelle mais hors SI : $1\,\text{km/h} = \dfrac{10^3\,m}{3600\,s} = \dfrac{1}{3{,}6}\,\text{m/s}$, donc $1\,\text{m/s} = 3{,}6\,\text{km/h}$.

**Tableau d'homogénéité.**

| Formule | Vérification d'homogénéité |
|---|---|
| $v = \dfrac{d}{t}$ | $\dfrac{m}{s} = m·s^{-1}$ ✓ |
| $d = v \times t$ | $(m·s^{-1}) \times s = m$ ✓ |
| conversion | $\text{km/h} = \dfrac{10^3 m}{3,6\times 10^3 s} = \dfrac{1}{3{,}6} m/s$ ✓ |

**Règle.** Convertir les données **avant** le calcul : pour utiliser $v = d/t$ en m/s, $d$ doit être en m et $t$ en s. Exemple : $d = 3\,km = 3000\,m$, $t = 2\,min = 120\,s$, donc $v = \frac{3000}{120} = 25\,m/s = 90\,km/h$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Mouvement décrit<br/>dans un référentiel"] --> V["v = d / t<br/>(m/s, puis km/h)"]
    V --> F["Une force change<br/>ce mouvement (ch. 3)"]
    V --> C["Capteurs de position<br/>(technologie, chaîne d'info)"]
    F --> N["Lois de Newton<br/>(2de, physique)"]
```

Ce chapitre pose le vocabulaire du mouvement (référentiel, trajectoire, vitesse). Le chapitre suivant montre **pourquoi** le mouvement change : les forces. En [technologie](../technologie-3eme/03-chaine-information.md), la chaîne d'information mesure des positions et des vitesses grâce aux capteurs.

# Exemple travaillé

**Quand le capteur verra-t-il le carton ?** Le tapis avance à vitesse constante $v = 0{,}5\,m/s$. Le capteur de fin de course est à $d = 3\,m$ de l'entrée. Le carton entre à $t = 0$. À quel instant le capteur le détecte-t-il ?

**Étape 1, choisir la formule.** On connaît $v$ et $d$, on cherche $t$ : on inverse $v = d/t$.

**Étape 2, isoler t.**

$$t = \frac{d}{v} = \frac{3}{0{,}5} = 6\,s$$

**Étape 3, vérifier.** En avant : $d = v \times t = 0{,}5 \times 6 = 3\,m$ ✓.

```python run
v, d = 0.5, 3.0
t = d / v
print(f"t = d / v = {d}/{v} = {t} s")
print(f"vérification : d = v × t = {v} × {t} = {v*t} m")
print(f"en km/h : v = {v*3.6} km/h")
```

![La droite d = 0,5 t : à t = 6 s, d = 3 m, position du capteur ; lecture à l'envers depuis d = 3 m](img/mouvement-exemple-capteur.svg)

**Sur le graphe.** On part de $d = 3\,m$ sur l'axe vertical, on rejoint la droite, on descend : $t = 3 / 0{,}5 = 6\,s$ — c'est exactement l'étape 2, lu sur le dessin.

**Étape 4, interpréter.** Le capteur détecte le carton 6 s après son entrée sur le tapis. Si le tapis fait 6 m de long, le carton en sort à $t = 12\,s$.

# Pièges classiques

> **Piège 1** : oublier le référentiel. Dire « le carton est en mouvement » sans préciser « par rapport au sol » n'a pas de sens : par rapport au tapis, il est immobile **Détection :** toujours écrire « par rapport à … ».

> **Piège 2** : confondre vitesse moyenne et vitesse instantanée. $v = d/t$ donne une moyenne ; si le tapis démarre puis s'arrête, la vitesse à chaque instant change **Détection :** « vitesse moyenne » est écrit en toutes lettres dans l'énoncé du calcul.

> **Piège 3** : mélanger km/h et m/s. Calculer $v = \frac{90\,km/h}{3\,s}$ n'a pas de sens : convertir d'abord, $90\,km/h = 25\,m/s$ **Détection :** écrire les unités et les convertir avant.

> **Piège 4** : inverser la conversion 3,6. C'est **× 3,6** pour passer de m/s à km/h, et **÷ 3,6** dans l'autre sens. $10\,m/s = 36\,km/h$, pas 2,78 km/h **Détection :** un piéton à 5 km/h fait environ 1,4 m/s (5 ÷ 3,6), pas 18 m/s.

> **Piège 5** : croire que la vitesse moyenne dit tout du trajet. Deux voitures peuvent finir à la même position avec la même vitesse moyenne mais des trajets différents **Détection :** la trajectoire (rectiligne, circulaire…) complète la description.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Conversions m/s ↔ km/h (×1)

Convertir : 1. $20\,m/s$ en km/h ; 2. $90\,km/h$ en m/s ; 3. $5\,km/h$ en m/s (valeur approchée au centième).

**Solution**

1. $20 \times 3{,}6 = 72\,km/h$.
2. $90 \div 3{,}6 = 25\,m/s$.
3. $5 \div 3{,}6 \approx 1{,}39\,m/s$ (valeur approchée).

Vérification : un coureur à 20 m/s fait 72 km/h, vitesse d'un sprint de 100 m en 5 s ✓.

::: demonstration

**Données.** $1\,km = 10^3\,m$ et $1\,h = 3600\,s$.

**On cherche.** Le facteur de conversion entre m/s et km/h.

**Raisonnement.** Par définition de l'unité :

$$1\,\text{km/h} = \frac{10^3\,m}{3600\,s} = \frac{10^3}{3{,}6\times 10^3}\,\text{m/s} = \frac{1}{3{,}6}\,\text{m/s}$$

**Conclusion.** $1\,\text{m/s} = 3{,}6\,\text{km/h}$ et $1\,\text{km/h} = \frac{1}{3{,}6}\,\text{m/s}$. **Analyse d'unités** : $\dfrac{m}{s}$ divisé par $\dfrac{km}{h} = \dfrac{10^3 m}{3,6\times10^3 s}$ redonne bien un nombre sans unité (3,6) ✓.

:::

```python run
print("20 m/s =", 20 * 3.6, "km/h")
print("90 km/h =", 90 / 3.6, "m/s")
print(f"5 km/h = {5/3.6:.2f} m/s (approché)")
```

## Exercice 2 — Durée d'un trajet en tapis (×2)

Le convoyeur de la cellule fait $6\,m$ de long et avance à $v = 0{,}5\,m/s$. Combien de temps met un carton pour traverser le convoyeur ?

**Solution.** On inverse $v = d/t$ : $t = \frac{d}{v} = \frac{6}{0{,}5} = 12\,s$. Vérification : $d = 0{,}5 \times 12 = 6\,m$ ✓.

::: demonstration

**Données.** $d$ la distance, $v$ la vitesse moyenne.

**On cherche.** La durée $t$.

**Raisonnement.** De $v = \dfrac{d}{t}$, on multiplie les deux membres par $t$ puis on divise par $v$ (avec $v \neq 0$) :

$$t = \frac{d}{v}$$

**Conclusion.** $t = \dfrac{d}{v}$, homogène : $\dfrac{m}{m·s^{-1}} = s$ ✓.

:::

```python run
d, v = 6, 0.5
t = d / v
print(f"t = {d}/{v} = {t} s ; vérification d = {v} × {t} = {v*t} m")
```

## Exercice 3 — Distance parcourue en km/h (×3)

Une voiture roule à $90\,km/h$ pendant $2\,min$. Quelle distance parcourt-elle (en m, puis en km) ?

**Solution.** On convertit **avant** : $90\,km/h = 25\,m/s$ et $2\,min = 120\,s$.

$$d = v \times t = 25 \times 120 = 3000\,m = 3\,km$$

Vérification : à 90 km/h, en 1 h elle fait 90 km ; en 2 min = $\frac{1}{30}$ h, elle fait $\frac{90}{30} = 3\,km$ ✓.

::: demonstration

**Données.** $v$ en km/h, $t$ en min.

**On cherche.** $d$ en m.

**Raisonnement.** On convertit d'abord : $v\,(m/s) = \frac{v\,(km/h)}{3{,}6}$ et $t\,(s) = 60 \times t\,(min)$. Alors :

$$d\,(m) = v\,(m/s) \times t\,(s) = \frac{v\,(km/h)}{3{,}6} \times 60 \times t\,(min)$$

**Conclusion.** $d\,(m) = \dfrac{50}{3} \times v\,(km/h) \times t\,(min)$ environ, ou mieux : convertir chaque donnée en unité SI avant le calcul. **Analyse d'unités** : $\dfrac{km/h}{3{,}6} \times min \times 60\,\dfrac{s}{min} = m$ ✓.

:::

```python run
v_kmh, t_min = 90, 2
v, t = v_kmh / 3.6, t_min * 60
d = v * t
print(f"v = {v} m/s, t = {t} s, d = {d} m = {d/1000} km")
```

![La droite d = 25 t : à t = 120 s, d = 3000 m = 3 km](img/mouvement-ex3-graphe.svg)

**Sur le graphe.** On lit $d = 3000\,m$ pour $t = 120\,s$ ; la pente de la droite est la vitesse, $25\,m/s$.

## Exercice 4 — Le robot à ventouses rattrape le carton (×4, exercice pivot : automatisme)

Sur la cellule de palettisation ([programmation et robotique](../technologie-3eme/09-programmation-robotique.md)), le tapis avance à $v_1 = 0{,}5\,m/s$. Le carton est détecté à $2\,m$ du robot. Le robot peut avancer sur son axe à $v_2 = 0{,}8\,m/s$. Le capteur est déclenché quand le carton atteint le robot.

1. À quel instant le carton atteint-il le robot (référentiel sol) ?
2. Pendant ce temps, de combien le robot a-t-il avancé s'il part en même temps ?
3. Le robot doit-il attendre ?

**Solution.**

1. $t = \dfrac{d}{v_1} = \dfrac{2}{0{,}5} = 4\,s$.
2. $d_2 = v_2 \times t = 0{,}8 \times 4 = 3{,}2\,m$.
3. Le robot a parcouru 3,2 m quand le carton n'a parcouru que 2 m : **il dépasse le carton**, donc il doit attendre (ou partir plus tard) — la [programmation](../technologie-3eme/09-programmation-robotique.md) utilisera une condition « si le capteur est actif, alors saisir ».

::: demonstration

**Données.** Deux mobiles de vitesses $v_1$ et $v_2$, une distance initiale $d$.

**On cherche.** Le temps $t$ pour que le mobile 1 couvre $d$, et la distance $d_2$ couverte par le mobile 2 pendant ce temps.

**Raisonnement.** $t = \dfrac{d}{v_1}$, puis $d_2 = v_2 \times t = \dfrac{v_2}{v_1}\,d$. Si $v_2 > v_1$, alors $d_2 > d$ : le mobile 2 dépasse.

**Conclusion.** $d_2 = \dfrac{v_2}{v_1}\,d$ ; le rapport $\dfrac{v_2}{v_1}$ est sans unité, la comparaison a un sens ✓.

:::

```python run
v1, v2, d = 0.5, 0.8, 2.0
t = d / v1
print(f"t = {d}/{v1} = {t} s ; d2 = {v2} × {t} = {v2*t} m")
print(f"rapport v2/v1 = {v2/v1} > 1 -> le robot dépasse le carton")
```

![Deux droites d = v t : tapis v = 0,5 m/s (d = 2 m à t = 4 s) et axe robot v = 0,8 m/s (d = 3,2 m au même instant)](img/mouvement-ex4-robot.svg)

**Sur le graphe.** À $t = 4\,s$, la droite du robot est à 3,2 m, celle du carton à 2 m : le robot est en avance, il faut une temporisation dans le programme.

## Exercice 5 — Vitesse moyenne sur deux tronçons (×5, synthèse)

Un carton parcourt $d_1 = 3\,m$ à $v_1 = 0{,}5\,m/s$ (tapis), puis $d_2 = 3\,m$ à $v_2 = 1{,}5\,m/s$ (tapis accéléré).

1. Calculer les durées $t_1$ et $t_2$.
2. Calculer la vitesse moyenne sur l'ensemble du trajet. Est-elle égale à $\frac{v_1 + v_2}{2}$ ?
3. Généralisation : montrer en lettres que $v_{moy} = \dfrac{d_1 + d_2}{t_1 + t_2}$.

**Solution.**

1. $t_1 = \dfrac{3}{0{,}5} = 6\,s$ ; $t_2 = \dfrac{3}{1{,}5} = 2\,s$.
2. $d_{tot} = 6\,m$, $t_{tot} = 8\,s$, donc $v_{moy} = \dfrac{6}{8} = 0{,}75\,m/s$. La moyenne arithmétique $\frac{0{,}5 + 1{,}5}{2} = 1\,m/s$ est **fausse** : la vitesse moyenne se calcule sur les **durées**, pas sur les vitesses.
3. Par définition, $v_{moy} = \dfrac{d_{tot}}{t_{tot}} = \dfrac{d_1 + d_2}{t_1 + t_2}$.

::: demonstration

**Théorème.** Pour un trajet en deux tronçons de distances $d_1$, $d_2$ parcourues aux vitesses $v_1$, $v_2$, la vitesse moyenne vaut :

$$v_{moy} = \frac{d_1 + d_2}{\dfrac{d_1}{v_1} + \dfrac{d_2}{v_2}}$$

**Démonstration.** Les durées sont $t_1 = \dfrac{d_1}{v_1}$ et $t_2 = \dfrac{d_2}{v_2}$. La vitesse moyenne est le quotient de la distance totale par la durée totale :

$$v_{moy} = \frac{d_1 + d_2}{t_1 + t_2} = \frac{d_1 + d_2}{\dfrac{d_1}{v_1} + \dfrac{d_2}{v_2}}$$

Ce n'est **pas** $\frac{v_1 + v_2}{2}$ en général : les deux expressions ne coïncident que si $d_1 = d_2$ et que si… non : même à distances égales, $v_{moy} = \frac{2d}{d/v_1 + d/v_2} = \frac{2 v_1 v_2}{v_1 + v_2}$ (moyenne **harmonique**). **Analyse d'unités** : $\dfrac{m}{s} = m·s^{-1}$ ✓.

:::

```python run
d1, d2, v1, v2 = 3, 3, 0.5, 1.5
t1, t2 = d1/v1, d2/v2
vmoy = (d1 + d2) / (t1 + t2)
print(f"t1 = {t1} s, t2 = {t2} s, v_moy = {vmoy} m/s")
print(f"moyenne arithmétique (fausse ici) = {(v1+v2)/2} m/s")
print(f"moyenne harmonique = {2*v1*v2/(v1+v2)} m/s")
```

# Ce qu'il faut retenir

- Un mouvement se décrit **par rapport à un référentiel** ; la trajectoire est la trace des positions.
- **Vitesse moyenne** :
  - $\boldsymbol{v = \dfrac{d}{t}}$ (m/s), aussi $\boldsymbol{d = v \times t}$, $\boldsymbol{t = \dfrac{d}{v}}$
- Conversion : $\boldsymbol{1\,m/s = 3{,}6\,km/h}$.
- Convertir les unités **avant** le calcul (km → m, h/min → s).
- La vitesse moyenne sur un trajet total se calcule avec les **durées**, pas en faisant la moyenne des vitesses.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse moyenne | $v = \frac{d}{t}$ | Les formules |
| Trouver une durée | $t = \frac{d}{v}$ | Exemple travaillé |
| Trouver une distance | $d = v \times t$ | Exercice 3 |
| Convertir m/s → km/h | × 3,6 | Exercice 1 |
| Convertir km/h → m/s | ÷ 3,6 | Exercice 1 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — mouvement et vitesse, référentiel, 3e](https://www.youtube.com/results?search_query=mouvement+vitesse+r%C3%A9f%C3%A9rentiel+3%C3%A8me+cours)
- [YouTube — conversion m/s et km/h](https://www.youtube.com/results?search_query=convertir+m%C3%A8tre+par+seconde+km+h)
- [Chaîne d'information et capteurs (technologie 3e)](../technologie-3eme/03-chaine-information.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
