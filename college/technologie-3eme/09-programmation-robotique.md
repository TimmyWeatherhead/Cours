---
id: Timmy-TEC-3EM-PROB-001
titre: Programmation et robotique — capteurs, actionneurs, boucles ouvertes et fermées
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, programmation, robotique, capteur, actionneur, boucle ouverte, boucle fermée, régulation, Grafcet]
ordre: 9
resume: Le programme du M221 lit les capteurs (entrées), décide (SI… ALORS… SINON, TANTQUE… FAIRE) et pilote les actionneurs (sorties). En boucle ouverte, la commande ignore le résultat ; en boucle fermée, on mesure, on calcule l'écart e = consigne − mesure et on corrige. Fil rouge : la régulation de dépression des ventouses et le temps de cycle du robot de la cellule.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [la chaîne d'information](03-chaine-information.md) · [signaux et codage](07-signaux-codage-information.md) · [objets communicants](08-objets-communicants-iot.md) · **Sert à** : [le projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · programmer une nouvelle fonctionnalité d'un objet technique : séquences, conditions, boucles, capteurs et actionneurs

# Ce que la notion représente

## Capteurs, actionneurs, programme

Un robot comme celui de la cellule suit toujours le même schéma : des **capteurs** (entrées) informent le **programme** (l'automate M221), qui pilote des **actionneurs** (sorties) :

- **Capteurs** : fin de course (présence carton), vacuostat des ventouses, capteur inductif de palette.
- **Actionneurs** : moteur du convoyeur, vérins des 2 axes, électrovannes d'aspiration et de soufflage.
- **Programme** : séquence d'instructions (SI… ALORS… SINON ; TANTQUE… FAIRE ; temporisations — les mêmes structures qu'en [algorithmique, maths ch. 14](../mathematiques-3eme/14-algorithmique-programmation.md)).

::: facile
Les **capteurs** voient (entrées).
Le **programme** décide (traitement).
Les **actionneurs** agissent (sorties).
Une **boucle** répète une action.
:::

## Boucle ouverte et boucle fermée

En **boucle ouverte**, on envoie un ordre sans vérifier le résultat : « aspirer 0,8 s ». En **boucle fermée** (ou **asservissement**), on mesure le résultat, on calcule l'**écart** $e = c - m$ entre la **consigne** $c$ et la **mesure** $m$, et on corrige si $|e|$ dépasse un seuil.

![Boucle ouverte : consigne -> programme M221 -> actionneur -> cellule -> carton, sans retour de mesure](img/09-boucle-ouverte.svg)

![Boucle fermée : la mesure du vacuostat (55 000 Pa) revient au comparateur ; écart e = 60 000 - 55 000 = 5 000 Pa > seuil 2 000 Pa -> corriger](img/09-boucle-fermee.svg)

::: facile
Boucle ouverte : ordre sans vérification.
Boucle fermée : on mesure, on calcule l'écart e = c − m.
On corrige si |e| > seuil.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Écart (boucle fermée) | $e$ | $e = c - m$ | unité de la grandeur |
| Condition de correction | — | corriger si $\lvert e \rvert > seuil$ | — |
| Temps de déplacement | $t$ | $t = \dfrac{d}{v}$ (d = v × t : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)) | s |
| Temps de cycle | $T_{cycle}$ | $T_{cycle} = t_{dépl} + t_{prise} + t_{dépose}$ | s |
| Temps d'une couche / palette | — | $t_{couche} = n \times T_{cycle}$ ; $t_{palette} = k \times t_{couche}$ | s |
| Marge de temps | — | $marge = T_{max} - t_{palette}$ | s |

## Le regard du Système international

- Temps en secondes (unité de base) : $1\,ms = 10^{-3}\,s$. Vitesse en m/s, distance en m : $d = v t$ est homogène (m/s × s = m). Pression en Pa : $1\,bar = 10^5\,Pa$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $t = d/v$ | m / (m/s) | s ✓ |
| $e = c - m$ | Pa − Pa | Pa ✓ |
| $t_{couche} = n T_{cycle}$ | 1 × s | s ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Capteurs, M221<br/>(ch. 3)"] --> B["Programme : SI, TANTQUE,<br/>boucles (ch. 9)"]
    B --> C["Validation du projet :<br/>essais, recette (ch. 10)"]
    D["Trames réseau<br/>(ch. 8)"] --> B
```

Le chapitre 3 posait les capteurs et l'automate ; ce chapitre écrit le programme qui les relie. Le chapitre 10 validera ce programme par des essais de recette.

# Exemple travaillé

**Régulation de la dépression des ventouses et temps de cycle du robot.** La consigne de dépression est $c = 60\,000\,Pa$ (0,60 bar). Le vacuostat mesure $m = 55\,000\,Pa$ (0,55 bar). Le seuil de correction est $2\,000\,Pa$ (0,02 bar). Le robot se déplace de $d = 1{,}2\,m$ à $v = 0{,}5\,m/s$, la prise dure $0{,}8\,s$, la dépose $0{,}8\,s$. Une palette = 5 couches de 12 cartons, à finir en 10 min (600 s).

1. Calculer l'écart $e$ et dire s'il faut corriger.
2. Calculer le temps de cycle, le temps d'une couche, d'une palette, et la marge.

**Étape 1, l'écart.** $e = c - m = 60\,000 - 55\,000 = 5\,000\,Pa = 0{,}05\,bar$. Comme $\lvert e \rvert = 5\,000 > 2\,000$ (seuil), **il faut corriger** : ouvrir l'électrovanne d'appoint pour augmenter la dépression.

**Étape 2, temps de déplacement.** $t_{dépl} = d/v = 1{,}2 / 0{,}5 = 2{,}4\,s$.

**Étape 3, temps de cycle.** $T_{cycle} = 2{,}4 + 0{,}8 + 0{,}8 = 4{,}0\,s$ par carton.

**Étape 4, couche et palette.** $t_{couche} = 12 \times 4{,}0 = 48\,s$ ; $t_{palette} = 5 \times 48 = 240\,s = 4\,min$. Marge : $600 - 240 = 360\,s$ ✓ (la cadence du chapitre 1 est tenue).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
c, m, seuil = 60000, 55000, 2000
e = c - m
print("ecart e = consigne - mesure =", c, "-", m, "=", e, "Pa =", fr(e / 1e5, 2), "bar")
print("seuil =", seuil, "Pa = 0,02 bar ; |e| > seuil ?", abs(e) > seuil, "-> corriger")
d, v = 1.2, 0.5
t = d / v + 0.8 + 0.8
couche = 12 * t ; palette = 5 * couche ; marge = 600 - palette
print("temps de cycle = d/v + prise + dépose =", fr(t, 1), "s ; couche =", fr(couche, 0), "s ; palette =", fr(palette, 0), "s ; marge =", fr(marge, 0), "s")
```

![Temps de cycle du robot : déplacement 2,4 s (1,2 m à 0,5 m/s), prise 0,8 s, dépose 0,8 s = 4,0 s ; 48 s par couche, 240 s par palette, marge 360 s sur 600 s](img/09-temps-cycle.svg)

**Sur le graphe.**

- **Barres.** Le cycle de $4{,}0\,s$ se décompose en $2{,}4 + 0{,}8 + 0{,}8$ ; les graduations lisent $0$, $2{,}4$, $3{,}2$, $4{,}0\,s$.
- **Marge.** $240\,s$ pour une palette, soit $360\,s$ de marge sur les $600\,s$ du CdCF : le projet est tenable.
- **Interprétation.** La boucle fermée garantit la prise du carton ; le temps de cycle garantit la cadence.

**Étape 5, interpréter.** Le temps de réponse de la chaîne d'information ($0{,}020\,s$, chapitre 3) ne représente que $0{,}020/4{,}0 \times 100 = 0{,}5\,\%$ du cycle : la commande est assez rapide.

# Pièges classiques

> **Piège 1 — Confondre boucle ouverte et fermée.** En boucle ouverte, aucune mesure ne revient : si le carton glisse, la ventouse ne le sait pas. **Détection** : y a-t-il une flèche de retour capteur → comparateur ?

> **Piège 2 — Inverser l'écart.** $e = c - m$ (consigne − mesure), pas l'inverse. Ici $e = 5\,000\,Pa$ positif → dépression insuffisante. **Détection** : écrire « ce qu'on veut moins ce qu'on a ».

> **Piège 3 — Comparer l'écart au seuil sans valeur absolue.** $e = -5\,000\,Pa$ (trop de dépression) doit aussi déclencher : on teste $\lvert e \rvert > seuil$. **Détection** : toujours la valeur absolue.

> **Piège 4 — Oublier de convertir le bar en Pa.** $0{,}05\,bar = 5\,000\,Pa$ ; comparer $0{,}05$ à $2\,000$ (Pa) n'a pas de sens. **Détection** : même unité des deux côtés.

> **Piège 5 — Compter le temps de cycle en ms.** $4{,}0\,s = 4000\,ms$ ; mélanger donne des marges fausses d'un facteur 1000. **Détection** : tout en s (unité SI).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Distance parcourue

Le robot avance à $v = 0{,}5\,m/s$ pendant $t = 2{,}4\,s$. Calculer la distance $d = v \times t$.

**Solution.** $d = 0{,}5 \times 2{,}4 = 1{,}2\,m$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("d = v x t =", fr(0.5, 1), "m/s x 2,4 s =", fr(0.5 * 2.4, 1), "m")
```

::: demonstration
**Données.** $v$ (m/s), $t$ (s).
**On cherche.** $d$.
**Raisonnement.** Mouvement uniforme : $d = v t$.
**Conclusion.** $d = v t$ (m). Analyse d'unités : (m/s) × s = m ✓.
:::

## Exercice 2 (×2) — Temps d'une palette et marge

Un cycle dure $T_{cycle} = 4{,}0\,s$. Une couche = 12 cartons, une palette = 5 couches, le CdCF impose 600 s. Calculer le temps de la palette et la marge.

**Solution.** $t_{couche} = 12 \times 4{,}0 = 48\,s$ ; $t_{palette} = 5 \times 48 = 240\,s$ ; marge $= 600 - 240 = 360\,s$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t_cycle, n, T_max = 4.0, 12, 600
t_couche = n * t_cycle
t_pal = 5 * t_couche
print("couche =", int(t_couche), "s ; palette 5 couches =", int(t_pal), "s ; marge =", int(T_max - t_pal), "s sur", int(T_max), "s")
```

::: demonstration
**Données.** $T_{cycle}$, $n$, $k$, $T_{max}$.
**On cherche.** $t_{palette}$, marge.
**Raisonnement.** $t_{couche} = n T_{cycle}$ ; $t_{palette} = k \, t_{couche}$ ; marge $= T_{max} - t_{palette}$.
**Conclusion.** $t_{palette} = n k T_{cycle}$ ; marge $\geq 0 \iff$ CdCF tenu. Analyse d'unités : s ✓.
:::

## Exercice 3 (×2) — Table de régulation

Consigne $c = 60\,000\,Pa$, seuil $2\,000\,Pa$. Pour chaque mesure $m$, calculer $e = c - m$ et dire s'il faut corriger : $m = 55\,000$ ; $m = 59\,000$ ; $m = 60\,000\,Pa$.

**Solution.** $e_1 = 5\,000$ → corriger ; $e_2 = 1\,000$ → $\lvert e_2 \rvert = 1\,000 < 2\,000$ → pas de correction ; $e_3 = 0$ → non.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for c, m in ((60000, 55000), (60000, 59000), (60000, 60000)):
    e = c - m
    print("consigne", c, "Pa, mesure", m, "Pa -> e =", e, "Pa ; corriger ?", abs(e) > 2000)
```

::: demonstration
**Données.** $c$, $m$, seuil $s$.
**On cherche.** $e$ et la décision.
**Raisonnement.** $e = c - m$ ; correction $\iff \lvert e \rvert > s$.
**Conclusion.** Décision binaire à partir de $\lvert c - m \rvert > s$. Analyse d'unités : Pa ✓.
:::

## Exercice 4 (×3) — Compteur de couche

Écrire en pseudo-code la boucle « TANTQUE compteur < 12 FAIRE … ; compteur = compteur + 1 » (boucle comptée : [maths ch. 14](../mathematiques-3eme/14-algorithmique-programmation.md)). Combien d'itérations pour atteindre 12 ?

**Solution.** 12 itérations (le compteur vaut 0, 1, …, 11 en entrée de boucle, 12 à la sortie).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = 0
while n < 12:
    n += 1
print("boucle TANTQUE : itérations =", n, "(compteur de couche)")
```

::: demonstration
**Données.** Compteur initial 0, condition $n < N$.
**On cherche.** Le nombre d'itérations.
**Raisonnement.** La boucle s'exécute pour $n = 0, 1, \dots, N-1$ : $N$ fois.
**Conclusion.** $N$ itérations. Analyse d'unités : sans unité ✓.
:::

## Exercice 5 (×3) — Boucle ouverte fragile

En boucle ouverte, la ventouse aspire 0,8 s sans vérifier. Le carton passe de 12 kg à 15 kg (poids $P = m g$, proportionnel à la masse : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md))). La boucle ouverte réussira-t-elle encore ? Que propose la boucle fermée ?

**Solution.** Poids : $P = 15 \times 9{,}81 = 147{,}15\,N > 117{,}72\,N$ (12 kg). La force de préhension (240 N avec 2 ventouses, chapitre 2) tient encore, mais la marge fond : en boucle ouverte, aucune vérification. En boucle fermée, le vacuostat mesure la dépression ; si $\lvert e \rvert >$ seuil, on corrige ou on signale un défaut. **Décision** : préférer la boucle fermée pour la sécurité.

::: demonstration
**Données.** Masse $m$, $g$, seuil.
**On cherche.** La robustesse du procédé.
**Raisonnement.** $P = m g$ ; boucle ouverte = pas de mesure ; boucle fermée = mesure + correction si $\lvert c - m \rvert > s$.
**Conclusion.** La boucle fermée détecte la dérive. Analyse d'unités : kg × m/s² = N ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("poids 12 kg =", fr(12 * 9.81, 2), "N ; poids 15 kg =", fr(15 * 9.81, 2), "N ; 2 ventouses = 240 N")
```

## Exercice 6 (×4) — Pivot SI : écarts en Pa, part de la réaction

Convertir l'écart $5\,000\,Pa$ en bar et le seuil $2\,000\,Pa$ en bar. Calculer en % la part du temps de réponse de la chaîne d'information ($0{,}020\,s$, chapitre 3) dans le temps de cycle ($4{,}0\,s$).

**Solution.** $e = 5\,000\,Pa = 0{,}05\,bar$ ; seuil $= 2\,000\,Pa = 0{,}02\,bar$. Part : $0{,}020 / 4{,}0 \times 100 = 0{,}5\,\% : la commande réagit 200 fois plus vite que le cycle.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("ecart 5000 Pa = 0,05 bar ; seuil 2000 Pa = 0,02 bar ; part réaction = 0,020/4,0 x 100 =", fr(0.020 / 4.0 * 100, 1), "% du cycle")
```

::: demonstration
**Données.** $e$ (Pa), $T_{réaction}$, $T_{cycle}$ (s).
**On cherche.** Conversions et pourcentage.
**Raisonnement.** $1\,bar = 10^5\,Pa$ ; $p = 100 \, T_{réaction}/T_{cycle}$.
**Conclusion.** $e_{bar} = e_{Pa}/10^5$ ; $p = 100 T_r/T_c$ %. Analyse d'unités : Pa/10⁵ = bar ; s/s = % ✓.
:::

## Exercice 7 (×5) — Généralisation littérale : la régulation

Donner littéralement : l'écart $e = c - m$ ; la condition de correction $\lvert e \rvert > s$ ; le temps de cycle $T_{cycle} = t_{dépl} + t_{prise} + t_{dépose}$ avec $t_{dépl} = d/v$ ; la marge $T_{max} - nkT_{cycle}$. Application : retrouver l'exemple travaillé. Ouvrir vers le chapitre 10 : ces formules deviennent les essais de recette du projet.

**Solution.** Formules ci-dessus. Application : $e = 5\,000\,Pa$ → corriger ; $T_{cycle} = 4{,}0\,s$ ; $t_{palette} = 240\,s$ ; marge $360\,s$. **Ouverture** : au chapitre 10, on vérifiera ces valeurs en essai réel, avec leurs marges.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def reguler(c, m, seuil):
    e = c - m
    return e, abs(e) > seuil
print("reguler(60000, 55000, 2000) -> e = 5000 Pa, corriger :", reguler(60000, 55000, 2000))
```

::: demonstration
**Données.** $c$, $m$, $s$, $d$, $v$, $t_{prise}$, $t_{dépose}$, $n$, $k$, $T_{max}$.
**On cherche.** Le modèle complet.
**Raisonnement.** $e = c - m$ ; correction si $\lvert e \rvert > s$ ; $t_{dépl} = d/v$ ; $T_{cycle} = t_{dépl} + t_{prise} + t_{dépose}$ ; $t_{palette} = n k T_{cycle}$ ; marge $= T_{max} - t_{palette}$.
**Conclusion.** Modèle de régulation et de cadence. Analyse d'unités : Pa, s ✓.
:::

# Ce qu'il faut retenir

- Capteurs → **programme** (SI… ALORS… SINON ; TANTQUE… FAIRE) → actionneurs.
- **Boucle ouverte** : pas de retour. **Boucle fermée** : $e = c - m$, correction si $\lvert e \rvert > seuil$.
- $t = d/v$ (s) ; $T_{cycle} = t_{dépl} + t_{prise} + t_{dépose}$ ; $t_{palette} = n k T_{cycle}$ ; marge $= T_{max} - t_{palette}$.
- Conversions : $1\,bar = 10^5\,Pa$ ; $1\,ms = 10^{-3}\,s$ ; $P = m g$ (N).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Distance d'un mouvement | $d = v t$ | m | Ex. 1 |
| Temps de cycle | $T_{cycle} = d/v + t_{prise} + t_{dépose}$ | s | Exemple travaillé |
| Temps d'une palette, marge | $t = nkT_{cycle}$ ; marge $= T_{max} - t$ | s | Ex. 2 |
| Écart d'une régulation | $e = c - m$ ; corriger si $\lvert e\rvert > s$ | Pa | Exemple, ex. 3 |
| Nombre d'itérations | boucle TANTQUE $n < N$ → $N$ itérations | — | Ex. 4 |
| Part de la réaction | $100 \, T_r / T_{cycle}$ | % | Ex. 6 (pivot SI) |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités SI : seconde, pascal (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours — boucle ouverte/fermée, régulation, Grafcet (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+boucle+ouverte+boucle+ferm%C3%A9e+r%C3%A9gulation+asservissement)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
