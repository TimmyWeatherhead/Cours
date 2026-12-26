---
id: Timmy-TEC-TLE-SAUT-001
titre: Systèmes automatisés et sécurité fonctionnelle
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, automatique, Grafcet, GEMMA, API, scrutation, sécurité fonctionnelle, arrêt d'urgence, catégorie d'arrêt]
ordre: 2
resume: Automatiser la cellule de palettisation en terminale, c'est programmer un Grafcet hiérarchisé (maître/esclave), définir les modes de marche et d'arrêt, et prévoir les fonctions de sécurité. On calcule le temps de réponse de l'automate, la cadence et la distance d'arrêt du convoyeur. Fil rouge : la cellule de palettisation, 6 cartons par minute.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [automatique : Grafcet, API, scrutation (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [asservissements et correcteurs PID (1re)](../technologie-premiere/04-automatique-regulation-pid.md) · [capteurs et chaîne de mesure (1re)](../technologie-premiere/05-capteurs-metrologie.md) · **Sert à** : [sécurité des machines : EN ISO 12100, ISO 13849, niveaux PL](05-securite-machines-iso.md) · [industrie 4.0 : IoT, supervision, MES](09-industrie-4-0-iot.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · énergie mécanique : énergie cinétique d'un solide en translation ; mouvement d'un système et distance parcourue

> **Au-delà du programme** · Le Grafcet hiérarchisé, le GEMMA et les fonctions de sécurité sont traités dans la spécialité ingénierie, innovation et développement durable, puis après le bac.

**À la fin de ce cours, vous saurez :**

- lire un Grafcet maître et ses Grafcets esclaves ;
- reconnaître les familles de modes du GEMMA ;
- choisir une catégorie d'arrêt ;
- borner le temps de réponse d'un automate (exercice 1) ;
- calculer un temps de cycle et une cadence (exercices 2, 3, 6 et 7) ;
- calculer une énergie cinétique et une distance d'arrêt (exercices 4, 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le Grafcet maître structure le programme de la cellule

Le **Grafcet** décrit le déroulement du cycle. Les **étapes** sont des carrés, par exemple X3 « saisir le carton ». Les **transitions** sont des traits, par exemple « carton présent ET vide atteint ».

En terminale, on sépare deux niveaux. Le **Grafcet maître** enchaîne les grandes séquences. Il lance des **Grafcets esclaves**, qui détaillent une action : prendre, déposer, évacuer. Le programme reste ainsi lisible : on cherche un défaut dans le seul Grafcet concerné.

![Grafcet vertical : l'étape 1, cellule prête, puis les étapes 3 saisir, 4 déplacer, 5 déposer et 6 évacuer, séparées par leurs conditions ; une flèche remonte de l'étape 6 à l'étape 3 pour le carton suivant ; un arrêt d'urgence amène à l'étape 7, défaut](img/02-grafcet-maitre.svg)

::: facile
Le Grafcet décrit le cycle des étapes.
Une étape fait une action.
Une transition dit quand on passe à l'étape suivante.
Le Grafcet maître pilote des Grafcets esclaves.
L'automate M221 refait un tour de programme toutes les 10 ms.
:::

## Les modes de marche GEMMA disent à l'opérateur où en est le système

Le **GEMMA** (guide d'étude des modes de marches et d'arrêts) range les états en trois familles : **F** pour le fonctionnement, **A** pour les arrêts, **D** pour les défaillances.

- **F1** : production normale. **F2** : préparation. **F4** à **F6** : vérifications et tests.
- **A1** : arrêt dans l'état initial. **A2** : arrêt demandé en fin de cycle. **A6** : remise à l'état initial.
- **D1** : arrêt d'urgence. **D2** : diagnostic de la panne.

L'écran de la machine affiche le mode en cours. L'opérateur sait tout de suite si la cellule produit, attend ou est en défaut.

![Quatre cadres : à gauche les arrêts A1 et A6, au centre la marche F1 et F2, à droite les essais F4, F5 et F6, en bas les défauts D1 et D2 ; un danger mène de la marche au défaut, un réarmement ramène aux arrêts](img/02-gemma.svg)

::: facile
Le GEMMA (guide des modes de marche et d'arrêt) range les états.
La lettre F veut dire que la machine fonctionne.
La lettre A veut dire que la machine s'arrête.
La lettre D veut dire qu'il y a une défaillance.
L'écran montre le mode en cours.
:::

## La sécurité fonctionnelle arrête le système sans danger

Une **fonction de sécurité** (ex. arrêt d'urgence, surveillance de porte) doit fonctionner même en cas de panne de la commande normale. Elle passe par un circuit dédié, avec un relais ou un automate de sécurité.

La norme IEC 60204-1 distingue trois **catégories d'arrêt** :

- **catégorie 0** : on coupe l'énergie tout de suite ;
- **catégorie 1** : on freine, puis on coupe l'énergie ;
- **catégorie 2** : on freine et on garde l'énergie.

Un arrêt d'urgence est toujours de catégorie 0 ou 1. La catégorie 2 est réservée aux arrêts ordinaires.

::: facile
La sécurité arrête la machine même si la commande normale tombe en panne.
Arrêt catégorie 0 : on coupe tout de suite.
Arrêt catégorie 1 : on freine, puis on coupe.
L'arrêt d'urgence (AU) est un bouton rouge sur fond jaune.
:::

> **À retenir** : automatiser, c'est décrire le cycle par un Grafcet et choisir les modes de marche avec le GEMMA. On y ajoute des fonctions de sécurité indépendantes de l'automate.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Temps de scrutation | $T_{scan}$ | lu sur l'automate (M221 : 10 ms) | s |
| Temps de réponse au plus de l'API (automate programmable industriel) | $T_{réponse}$ | $T_{réponse} \leq 2 \, T_{scan}$ | s |
| Temps de cycle du Grafcet | $T_{cycle}$ | $T_{cycle} = \sum T_{étapes} + n_{transitions} \times T_{scan}$ | s |
| Cadence | $C$ | $C = \dfrac{60}{T_{cycle}}$ | unités/min |
| Énergie cinétique (danger) | $E_c$ | $E_c = \dfrac{1}{2} \, m \, v^{2}$ | J |
| Distance de freinage régulier | $S$ | $S = \dfrac{v \times t_{freinage}}{2}$ | m |

## Le temps de réponse de l'automate a une borne

L'**API** exécute son programme en boucle (scrutation) : lecture des entrées, exécution du programme, écriture des sorties. Toute entrée est donc prise en compte au pire après **deux scrutations** :

$$T_{réponse} \leq 2 \, T_{scan}$$

**Ce que cela représente.**

- **Données.** Automate M221, $T_{scan} = 10\,\text{ms} = 0{,}010\,\text{s}$ (conversion ms → s avant le calcul).
- **Résultat.** $T_{réponse} \leq 2 \times 0{,}010 = 0{,}020\,\text{s} = 20\,\text{ms}$.
- **Interprétation.** Entre le signal d'un capteur et la réaction du programme, il se passe au plus 20 ms. L'arrêt d'urgence, lui, passe par un relais de sécurité : on lui prend ici aussi 20 ms.

::: demonstration Temps de réponse maximal d'un API
**Données.** Un API de scrutation $T_{scan}$.

**On cherche.** Le pire délai entre une entrée et sa prise en compte.

**Raisonnement.** Démonstration directe : l'entrée peut arriver juste après le début de la lecture des entrées.
**Étape 1, pire cas.** L'entrée arrive juste après la lecture : elle attend la prochaine scrutation (jusqu'à $T_{scan}$), puis le programme la traite et écrit la sortie à la fin de cette scrutation.
**Étape 2, borne.** $T_{réponse} \leq T_{scan} + T_{scan} = 2\,T_{scan}$.
:::: calcul Borne du temps de réponse
- [4] Pire cas : entrée juste après la lecture des entrées.
- [4] Attente de la prochaine scrutation : au plus $T_{scan}$.
- [3] Traitement et écriture des sorties dans la même scrutation.
- [2] Deux scrutations au total.
- [1] $T_{réponse} \leq 2\,T_{scan} = 20\,\text{ms}$ pour le M221.
::::

**Conclusion.** $T_{réponse} \leq 2\,T_{scan}$ ; pour le M221 ($T_{scan} = 0{,}010\,\text{s}$), $T_{réponse} \leq 20\,\text{ms}$. Analyse d'unités : s ✓.

**Source.** [Houda Bel Mokadem et autres, *Verification of a timed multitask system with UPPAAL*, ENS Paris-Saclay (en anglais)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf)
:::

## Le temps de cycle du Grafcet donne la cadence

Chaque étape dure un temps $T_i$ (déplacements, attentes capteurs) ; chaque transition ajoute au plus un tour de programme $T_{scan}$. En comptant ce cas le plus lent, le cycle vaut :

$$T_{cycle} = \sum_i T_i + n_{transitions} \, T_{scan} \qquad C = \frac{60}{T_{cycle}}$$

**Ce que cela représente.**

- **Données.** Cycle de la cellule : saisir 2,0 s + déplacer 3,5 s + déposer 2,5 s + évacuer 1,5 s = 9,5 s ; 4 transitions × 10 ms = 0,04 s.
- **Résultat.** $T_{cycle} = 9{,}5 + 0{,}04 = 9{,}54\,\text{s}$ ; $C = \dfrac{60}{9{,}54} = 6{,}29$ cartons/min.
- **Interprétation.** Le CdCF (cahier des charges fonctionnel) demande 6 cartons/min au moins. Le calcul en donne 6,29 : la marge est de 4,8 %. Elle est faible, et les arrêts n'y sont pas comptés.

## L'énergie cinétique chiffre le danger d'un convoyeur

Après l'ordre d'arrêt, le carton avance encore. Son **énergie cinétique** mesure ce que le frein doit absorber. Si le freinage est régulier, la vitesse moyenne vaut la moitié de la vitesse de départ :

$$E_c = \frac{1}{2}\, m\, v^{2} \qquad S = \frac{v \times t_{freinage}}{2}$$

**Ce que cela représente.**

- **Données.** Carton de $m = 12\,\text{kg}$ à $v = 0{,}30\,\text{m/s}$ ; freinage en $t_{freinage} = 0{,}8\,\text{s}$ (arrêt catégorie 1).
- **Résultat.** $E_c = \dfrac{1}{2} \times 12 \times 0{,}30^{2} = 0{,}54\,\text{J}$ ; $S = \dfrac{0{,}30 \times 0{,}8}{2} = 0{,}12\,\text{m}$.
- **Interprétation.** Pendant le freinage, le carton avance encore de 12 cm. L'énergie de 0,54 J est faible : c'est celle d'une pomme de 100 g tombée de 55 cm. Un carton lent peut pourtant coincer une main contre une butée.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $T_{scan}$ | temps de scrutation de l'API | 10 ms = 0,010 s |
| $T_{réponse}$ | pire délai entrée → prise en compte | 20 ms |
| $T_{cycle}$ | durée d'un cycle Grafcet | 9,54 s |
| $C$ | cadence (unités/min) | 6,29 cartons/min |
| $E_c$ | énergie cinétique (J) | 0,54 J |
| $S$ | distance de freinage (m) | 0,12 m |

## Le regard du Système international

Les grandeurs de l'automatique s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : newton $1\text{N} = 1\text{kg·m·s}^{-2}$, pascal $1\text{Pa} = 1\text{N/m}^{2}$, joule $1\text{J} = 1\text{N·m}$, watt $1\text{W} = 1\text{J/s}$. La milliseconde de scrutation et le bar de dépression se convertissent **avant** tout calcul.

**La scrutation du M221 et la dépression des ventouses, en SI.** L'automate M221 scrute en $T_{scan} = 10\,\text{ms}$ : $1\text{ ms} = 10^{-3}\text{ s}$, donc $T_{scan} = 0{,}010\,\text{s}$ et $T_{réponse} \leq 20\,\text{ms} = 0{,}020\,\text{s}$ ✓. La dépression de maintien vaut $0{,}6\,\text{bar}$ : $1\text{ bar} = 10^{5}\,\text{Pa}$, donc $\Delta p = 6{,}0 \times 10^{4}\,\text{Pa}$. Avec 4 ventouses de $20\,\text{cm}^{2}$ chacune ($1\text{ cm}^{2} = 10^{-4}\,\text{m}^{2}$) :

$$F = \Delta p \times S = 6{,}0 \times 10^{4}\,\text{Pa} \times (4 \times 20 \times 10^{-4}\,\text{m}^{2}) = 480\,\text{N}$$

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $T_{réponse} \leq 2\,T_{scan}$ | $T_{scan}$ en s | s ✓ (0,010 s → 0,020 s) |
| $T_{cycle} = \sum T_i + n\,T_{scan}$ | durées en s | s + s = s ✓ |
| $C = 60/T_{cycle}$ | $T_{cycle}$ en s | s⁻¹ × 60 = min⁻¹ ✓ |
| $E_c = \frac{1}{2} m v^{2}$ | $m$ en kg, $v$ en m/s | $\text{kg} \times \text{m}^{2}\text{/s}^{2} = \text{J}$ ✓ |
| $S = v \, t_{freinage}/2$ | $v$ en m/s, $t$ en s | $\text{m/s} \times \text{s} = \text{m}$ ✓ |
| $F = \Delta p \times S$ | $\Delta p$ en Pa, $S$ en m² | $\text{Pa} \times \text{m}^{2} = \text{N}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (ms → s, bar → Pa, cm² → m²), puis calculer en unités SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : Grafcet simple,<br/>API, scan"] --> B["1re : régulation PID,<br/>boucle fermée"]
    B --> C["Tle : Grafcet maître,<br/>GEMMA, sécurité"]
    C --> D["Sécurité machines<br/>ISO 13849, PL (ch. 5)"]
    C --> E["Industrie 4.0<br/>MES, supervision (ch. 9)"]
```

En 2de, le [Grafcet et l'API](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) posaient le cycle de scrutation. En 1re, la [régulation PID](../technologie-premiere/04-automatique-regulation-pid.md) fermait la boucle sur le convoyeur.

Ce chapitre structure le programme de la cellule en Grafcet maître/esclave, affiche les modes du GEMMA et ajoute les fonctions de sécurité. Le niveau de performance (PL) exigé pour ces fonctions est calculé au [chapitre 5](05-securite-machines-iso.md), et la supervision de l'ensemble au [chapitre 9](09-industrie-4-0-iot.md).

# Exemple travaillé

**Le Grafcet de la cellule tient-il la cadence du CdCF, et quel est le temps de réponse de l'arrêt d'urgence ?** Le cycle comporte 4 étapes (saisir 2,0 s, déplacer 3,5 s, déposer 2,5 s, évacuer 1,5 s) et 4 transitions. L'automate M221 scrute en 10 ms. Le CdCF exige 6 cartons/min (F0).

**Étape 1, le temps de cycle.**

$$T_{cycle} = (2{,}0 + 3{,}5 + 2{,}5 + 1{,}5) + 4 \times 0{,}010 = 9{,}5 + 0{,}04 = 9{,}54\,\text{s}$$

**Étape 2, la cadence.**

$$C = \frac{60}{9{,}54} = 6{,}289\,\text{cartons/min} \approx 6{,}29\,\text{cartons/min}$$

**Étape 3, la conformité au CdCF.** $6{,}29 \geq 6$ ✓ (marge $\dfrac{6{,}29 - 6}{6} \times 100 = 4{,}8\,\%$) : **conforme** (F0).

**Étape 4, le temps de réponse sécurité.**

$$T_{réponse} \leq 2 \times 0{,}010 = 0{,}020\,\text{s} = 20\,\text{ms}$$

**Étape 5, interpréter.** Le programme tient la cadence avec 4,8 % de marge. L'arrêt d'urgence passe par un relais de sécurité, qui répond lui aussi en 20 ms au plus. Le convoyeur parcourt encore $0{,}30 \times 0{,}020 = 0{,}006\,\text{m} = 6\,\text{mm}$ pendant ce délai. Il freine ensuite en 0,8 s sur $S = 0{,}12\,\text{m}$ (arrêt de catégorie 1).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_scan = 10 / 1000
etapes = [2.0, 3.5, 2.5, 1.5]
t_cycle = sum(etapes) + 4 * t_scan
cadence = 60 / t_cycle
t_rep = 2 * t_scan
print("T cycle =", fr(t_cycle, 3), "s ; cadence =", fr(cadence, 2),
      "cartons/min (CdCF 6 F0 → conforme, marge",
      fr((cadence - 6) / 6 * 100, 1), "%)")
print("T reponse maxi =", fr(t_rep * 1000, 1),
      "ms ; distance pendant la reponse =", fr(0.30 * t_rep * 1000, 1), "mm")
```

![Frise de 0 à 10 s : saisir 2 s, déplacer 3,5 s, déposer 2,5 s, évacuer 1,5 s ; le cycle finit à 9,54 s, juste avant la limite de 10 s](img/02-mode-gemma.svg)

**Sur le schéma.**

- **Lecture.** Les quatre actions se suivent : 2,0 s, 3,5 s, 2,5 s et 1,5 s. Avec les 4 tours de programme, le cycle finit à 9,54 s.
- **Interprétation.** Le trait de fin tombe avant la limite de 10 s : la cadence demandée est tenue, avec 0,46 s de réserve par carton.

# Pièges classiques

> **Piège classique** : oublier le temps de scrutation dans le temps de cycle. Compter seulement les 9,5 s des étapes donne 6,32 cartons/min au lieu de 6,29. L'erreur est faible ici, mais sur un cycle rapide (beaucoup de transitions) elle fausse la cadence. **Détection** : toujours ajouter $n_{transitions} \times T_{scan}$.

> **Piège n°2** : confondre arrêt catégorie 0 et catégorie 1. Couper brutalement (cat. 0) un convoyeur chargé crée des à-coups mécaniques et peut déplacer la charge ; l'arrêt contrôlé (cat. 1) freine d'abord. **Détection** : la catégorie se choisit après l'analyse des risques, pas par habitude.

> **Piège n°3** : croire qu'un programme API suffit pour la sécurité. Une fonction de sécurité doit être indépendante de la commande fonctionnelle (relais/API de sécurité dédié) ; sinon une panne du programme laisse la machine dangereuse. **Détection** : vérifier que l'arrêt d'urgence agit sur un circuit séparé, et qu'on l'essaie régulièrement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Temps de réponse d'un API

**Difficulté : 1/5**

Un automate scrute en 5 ms. Calculer le temps de réponse maximal (en ms).

**Solution**

$$T_{réponse} \leq 2 \times 5 = 10\,\text{ms}$$

```python run
print("T reponse maxi = 2 x 5 =", 2 * 5, "ms")
```

::: demonstration
**Données.** $T_{scan} = 5\,\text{ms} = 0{,}005\,\text{s}$.

**On cherche.** $T_{réponse}$ maxi.

**Raisonnement.** Démonstration directe : $T_{réponse} \leq 2\,T_{scan}$.

**Conclusion.** $T_{réponse} \leq 10\,\text{ms}$. Analyse d'unités : ms ✓.
:::

## Exercice 2 — Cadence d'un cycle simple

**Difficulté : 2/5**

Un cycle dure 12 s (3 étapes de 4 s, 3 transitions négligeables). Calculer la cadence en unités/min.

**Solution**

$$C = \frac{60}{12} = 5\,\text{unités/min}$$

```python run
print("cadence = 60 / 12 =", 60 / 12, "unites/min")
```

::: demonstration
**Données.** $T_{cycle} = 12\,\text{s}$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $C = 60/T_{cycle}$.

**Conclusion.** $C = 5$ unités/min. Analyse d'unités : s⁻¹ → min⁻¹ ✓.
:::

## Exercice 3 — Temps de cycle avec scrutation

**Difficulté : 3/5**

Un Grafcet a 6 étapes (durées : 1,5 ; 2,0 ; 1,0 ; 2,5 ; 1,5 ; 1,5 s) et 6 transitions. L'API scrute en 8 ms. Calculer le temps de cycle.

**Solution**

$$T_{cycle} = (1{,}5 + 2{,}0 + 1{,}0 + 2{,}5 + 1{,}5 + 1{,}5) + 6 \times 0{,}008 = 10{,}0 + 0{,}048 = 10{,}048\,\text{s}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t = sum([1.5, 2.0, 1.0, 2.5, 1.5, 1.5]) + 6 * 8 / 1000
print("T cycle =", fr(t, 3), "s")
```

::: demonstration
**Données.** Six étapes (somme 10,0 s), 6 transitions, $T_{scan} = 0{,}008\,\text{s}$.

**On cherche.** $T_{cycle}$.

**Raisonnement.** Démonstration directe : $T_{cycle} = \sum T_i + n\,T_{scan}$.

**Conclusion.** $T_{cycle} = 10{,}048\,\text{s}$. Analyse d'unités : s ✓.
:::

## Exercice 4 — Énergie cinétique d'une charge

**Difficulté : 3/5**

Un chariot de 50 kg roule à 1,2 m/s. Calculer son énergie cinétique.

**Solution**

$$E_c = \frac{1}{2} \times 50 \times 1{,}2^{2} = 25 \times 1{,}44 = 36\,\text{J}$$

```python run
print("E cinetique = 0,5 x 50 x 1,2^2 =", 0.5 * 50 * 1.2 ** 2, "J")
```

::: demonstration
**Données.** $m = 50\,\text{kg}$, $v = 1{,}2\,\text{m/s}$.

**On cherche.** $E_c$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2} m v^{2}$.

**Conclusion.** $E_c = 36\,\text{J}$. Analyse d'unités : kg·m²/s² = J ✓.
:::

## Exercice 5 — Distance d'arrêt catégorie 1

**Difficulté : 4/5**

Un convoyeur roule à 0,45 m/s ; le freinage dure 1,2 s (arrêt catégorie 1). Le freinage est régulier. Calculer la distance parcourue après l'appui sur l'arrêt, en comptant 20 ms de réponse du circuit de sécurité.

**Solution**

Pendant la réponse : $S_1 = 0{,}45 \times 0{,}020 = 0{,}009\,\text{m}$. Pendant le freinage : $S_2 = 0{,}45 \times 1{,}2/2 = 0{,}27\,\text{m}$.

$$S = S_1 + S_2 = 0{,}009 + 0{,}27 = 0{,}279\,\text{m} \approx 0{,}28\,\text{m}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v = 0.45
S = v * 0.020 + v * 1.2 / 2
print("distance d'arret =", fr(S, 3), "m (dont", fr(v * 0.020, 3),
      "m pendant la réponse)")
```

::: demonstration
**Données.** $v = 0{,}45\,\text{m/s}$, $T_{réponse} = 0{,}020\,\text{s}$, $t_{freinage} = 1{,}2\,\text{s}$.

**On cherche.** $S$.

**Raisonnement.** Démonstration directe : $S = v \, T_{réponse} + v \, t_{freinage}/2$.

**Conclusion.** $S = 0{,}009 + 0{,}27 = 0{,}279\,\text{m}$. Analyse d'unités : m/s × s = m ✓.
:::

## Exercice 6 — Cadence avec marge au CdCF

**Difficulté : 4/5**

Le CdCF exige 8 cartons/min (F0). Le cycle réel dure 7,2 s. La cellule est-elle conforme ? Donner la marge en %.

**Solution**

$$C = \frac{60}{7{,}2} = 8{,}333\,\text{cartons/min}$$

Marge : $\dfrac{8{,}333 - 8}{8} \times 100 = 4{,}17\,\%$ (valeur approchée) $> 0$ : **conforme** (F0).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C = 60 / 7.2
print("cadence =", fr(C, 3), "cartons/min ; marge =", fr((C - 8) / 8 * 100, 2),
      "% → conforme F0")
```

::: demonstration
**Données.** CdCF : 8 cartons/min F0 ; $T_{cycle} = 7{,}2\,\text{s}$.

**On cherche.** Conformité et marge.

**Raisonnement.** Démonstration directe : $C = 60/T_{cycle}$ ; conforme si $C \geq 8$ (F0).

**Conclusion.** $C = 8{,}33$ cartons/min ≥ 8 : conforme, marge 4,17 %. Analyse d'unités : min⁻¹ ✓.
:::

## Exercice 7 — Grafcet complet et sécurité de la cellule (exercice pivot : automatique et sécurité)

**Difficulté : 5/5**

On programme le cycle de la cellule de palettisation. Étapes : X3 saisir (2,0 s), X4 déplacer (3,5 s), X5 déposer (2,5 s), X6 évacuer (1,5 s), avec 4 transitions.

L'automate M221 scrute en 10 ms. Un arrêt d'urgence (catégorie 1) agit sur le convoyeur (0,30 m/s, freinage 0,8 s). Le CdCF exige 6 cartons/min (F0).

![Un carton de 12 kg avance à 0,30 m/s ; après l'appui sur l'arrêt d'urgence, il parcourt 6 mm puis freine sur 120 mm ; la butée est à 300 mm](img/02-pivot-cellule.svg)

1. Calculer le temps de cycle et la cadence ; conclure sur le CdCF (6 cartons/min, F0).
2. Le circuit de sécurité répond en 20 ms au plus. Calculer la distance parcourue par le carton pendant cette réponse.
3. Une butée se trouve 0,30 m devant le carton. Calculer la distance totale d'arrêt, avec un freinage régulier. Le carton touche-t-il la butée ?

**Rappel.** Le temps de réponse d'un API vaut au plus $2\,T_{scan}$ et une distance se calcule en multipliant la vitesse moyenne par la durée ([systèmes automatisés et sécurité fonctionnelle](02-systemes-automatises-securite.md), section « Les formules »). La flexibilité F0 veut dire que la cadence exigée n'est pas négociable.

**Solution**

1. **Cycle et cadence.**

   $$T_{cycle} = 9{,}5 + 4 \times 0{,}010 = 9{,}54\,\text{s} \; ; \; C = \frac{60}{9{,}54} = 6{,}29\,\text{cartons/min} \geq 6 \;✓$$

   **Conforme** (F0), marge 4,8 %.

2. **Distance pendant la réponse.** $20\,\text{ms} = 0{,}020\,\text{s}$ ; $S_1 = 0{,}30 \times 0{,}020 = 0{,}006\,\text{m} = 6\,\text{mm}$.

3. **Distance totale d'arrêt (catégorie 1).**

   $$S = S_1 + \frac{v \times t_{freinage}}{2} = 0{,}006 + \frac{0{,}30 \times 0{,}8}{2} = 0{,}126\,\text{m}$$

   Le carton s'arrête après 0,126 m : **il ne touche pas la butée**, il lui reste 17 cm. Attention, ce calcul ne dit pas où placer une barrière pour protéger une personne : c'est l'objet du [chapitre 5](05-securite-machines-iso.md).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_cycle = 9.5 + 4 * 0.010
cad = 60 / t_cycle
s_rep = 0.30 * 0.020
s_tot = s_rep + 0.30 * 0.8 / 2
print("T cycle =", fr(t_cycle, 2), "s ; cadence =", fr(cad, 2),
      "cartons/min → conforme F0 (marge", fr((cad - 6) / 6 * 100, 1), "%)")
print("en 20 ms :", fr(s_rep * 1000, 1), "mm")
print("distance d'arrêt =", fr(s_tot, 3), "m, moins que 0,30 m")
```

::: demonstration
**Données.** 4 étapes (9,5 s), 4 transitions, $T_{scan} = 0{,}010\,\text{s}$, $v = 0{,}30\,\text{m/s}$, $t_{freinage} = 0{,}8\,\text{s}$, CdCF 6 cartons/min F0, butée à 0,30 m.

**On cherche.** $T_{cycle}$, $C$, conformité, $S$, contact ou non avec la butée.

**Raisonnement.** Démonstration directe : formules du temps de cycle, de la cadence et de la distance d'arrêt.
**Étape 1, cycle.** $T_{cycle} = 9{,}54\,\text{s}$ ; $C = 6{,}29$ cartons/min ≥ 6 : conforme.
**Étape 2, réponse.** En 0,020 s : $S_1 = 0{,}006\,\text{m}$.
**Étape 3, arrêt.** $S = 0{,}126\,\text{m} < 0{,}30\,\text{m}$ : pas de contact.

**Conclusion.** La cellule tient son CdCF et le carton s'arrête en 0,126 m, avant la butée. Analyse d'unités : s, cartons/min, m ✓.

**Source.** [Houda Bel Mokadem et autres, *Verification of a timed multitask system with UPPAAL*, ENS Paris-Saclay (en anglais)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que décrit une transition dans un Grafcet ?
2. Que désigne F1 dans le GEMMA ?
3. Quelles catégories d'arrêt sont permises pour un arrêt d'urgence ?
4. Quel temps de réponse au plus pour un automate qui lit ses entrées toutes les 10 ms ?
5. Quelle distance pour freiner régulièrement de 0,30 m/s à l'arrêt en 0,8 s ?

**Solution**

1. La condition pour passer à l'étape suivante. À revoir : [Le Grafcet maître structure le programme de la cellule](#le-grafcet-maitre-structure-le-programme-de-la-cellule).
2. La production normale. À revoir : [Les modes de marche GEMMA disent à l'opérateur où en est le système](#les-modes-de-marche-gemma-disent-a-l-operateur-ou-en-est-le-systeme).
3. Les catégories 0 et 1. À revoir : [La sécurité fonctionnelle arrête le système sans danger](#la-securite-fonctionnelle-arrete-le-systeme-sans-danger).
4. $2 \times 10 = 20\,\text{ms}$. À revoir : [Le temps de réponse de l'automate a une borne](#le-temps-de-reponse-de-l-automate-a-une-borne).
5. $0{,}30 \times 0{,}8/2 = 0{,}12\,\text{m}$. À revoir : [L'énergie cinétique chiffre le danger d'un convoyeur](#l-energie-cinetique-chiffre-le-danger-d-un-convoyeur).

## L'essentiel

- Le **Grafcet** décrit le cycle (étapes, transitions) ; en terminale on le structure en **maître/esclave**.
- Les modes de marche **GEMMA** se lisent sur l'écran : F1 production, A1 arrêt initial, D1 arrêt d'urgence.
- Le temps de réponse de l'automate a une borne :
  - $\boldsymbol{T_{réponse} \leq 2\,T_{scan}}$
- Le temps de cycle donne la cadence :
  - $\boldsymbol{T_{cycle} = \displaystyle\sum T_i + n_{transitions}\,T_{scan}}$ ; $\boldsymbol{C = \dfrac{60}{T_{cycle}}}$
- Les **catégories d'arrêt** : 0 = coupure immédiate, 1 = arrêt contrôlé puis coupure, 2 = arrêt contrôlé sans coupure. L'arrêt d'urgence est de catégorie 0 ou 1. Un freinage régulier prend $S = v \, t/2$.
- Image mentale : le bouton rouge, 20 ms de réponse, puis le freinage.
- En GMP : toute fonction de sécurité est indépendante de la commande normale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décrire un cycle | Grafcet maître/esclave | Ce que la notion représente |
| Lire l'état du système | modes du GEMMA, à l'écran | Ce que la notion représente |
| Borner le délai de l'automate | $T_{réponse} \leq 2\,T_{scan}$ | Ex. 1, 7 |
| Calculer une cadence | $C = 60/T_{cycle}$ | Ex. 2, 6 |
| Chiffrer le danger | $E_c = \frac{1}{2} m v^{2}$ ; $S = v\,t/2$ | Ex. 4, 5, 7 |
| Choisir un arrêt | catégorie 0, 1 ou 2 (IEC 60204-1) | Pièges |

# Ressources et liens

## Sources du cours

- [Houda Bel Mokadem et autres, *Verification of a timed multitask system with UPPAAL*, ENS Paris-Saclay (en anglais)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf) : le modèle d'un automate qui relit ses entrées à chaque tour.
- [Olivier Company, *Le GEMMA*, cours de l'IUT de Nîmes, université de Montpellier, 2016-2017](https://moodle.umontpellier.fr/mod/resource/view.php?id=38393) : les familles F, A et D et les boucles entre états.
- [A. Virazel, *Le Grafcet*, cours de licence 3, LIRMM, université de Montpellier](https://www.lirmm.fr/~virazel/COURS/L3%20-%20HAE504E/HAE504E%20-%20GRAFCET.pdf) : les étapes et les transitions.
- [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122) : l'arrêt d'urgence et les circuits de sécurité.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Kinetic Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/ke.html) : l'énergie cinétique.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Automatique : Grafcet, API, scrutation (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [Asservissements et PID (1re)](../technologie-premiere/04-automatique-regulation-pid.md)
- [Cours — Grafcet maître esclave, GEMMA (recherche YouTube)](https://www.youtube.com/results?search_query=Grafcet+maitre+esclave+GEMMA+cours+STI2D)
- [Cours — arrêt d'urgence, catégories d'arrêt 0 1 2 (recherche YouTube)](https://www.youtube.com/results?search_query=cat%C3%A9gorie+arr%C3%AAt+0+1+2+s%C3%A9curit%C3%A9+machine+cours)
