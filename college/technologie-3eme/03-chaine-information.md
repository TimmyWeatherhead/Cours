---
id: Timmy-TEC-3EM-CINF-001
titre: La chaîne d'information — acquérir, traiter, communiquer
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, chaîne d'information, capteur TOR, automate, M221, temps de réponse]
ordre: 3
resume: La chaîne d'information est la partie « cerveau » de l'objet : des capteurs acquièrent des signaux (TOR 0/24 V), l'automate M221 les traite selon son programme, et les ordres repartent vers la partie opérative. On y mesure des temps de réponse en ms et des fréquences en Hz (unités SI : s, Hz = 1/s).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [signaux et codage de l'information](07-signaux-codage-information.md) · [objets communicants et IoT](08-objets-communicants-iot.md) · [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · fonctions, solutions et constituants de la chaîne d'information

# Ce que la notion représente

## Trois fonctions pour faire circuler l'information

La **chaîne d'information** décrit le trajet de l'information dans un objet automatisé :

1. **ACQUÉRIR** : les **capteurs** transforment une grandeur physique (présence, position, dépression) en signal électrique.
2. **TRAITER** : l'**automate programmable** (ici un Schneider M221) lit les entrées, exécute le programme, écrit les sorties.
3. **COMMUNIQUER** : voyants, IHM, supervision reçoivent l'état du système ; les ordres repartent vers la partie opérative.

![La chaîne d'information : ACQUÉRIR (7 capteurs TOR), TRAITER (automate M221), COMMUNIQUER (voyants, IHM), et les ordres qui descendent vers la partie opérative](img/03-chaine-information.svg)

::: facile
Les capteurs **acquièrent** : ils voient, ils mesurent.
L'automate **traite** : il réfléchit selon son programme.
Les voyants **communiquent** : ils informent l'opérateur.
Les ordres repartent vers les actionneurs.
:::

## Le capteur TOR : deux états, un bit

Un capteur **TOR** (tout-ou-rien) ne délivre que deux niveaux de tension (les valeurs 0/1 et les tests SI…ALORS… relèvent de [l'algorithmique, maths ch. 14](../mathematiques-3eme/14-algorithmique-programmation.md)) : par exemple $0\,V$ (état bas, noté 0) et $24\,V$ (état haut, noté 1), pour une alimentation en $24\,V$ continu. Entre les deux, un seuil de basculement décide. L'information est alors codée sur **1 bit**.

![Signal TOR du fin de course : 24 V = état haut = 1 (carton présent), 0 V = état bas = 0, seuil de basculement à 12 V](img/03-signal-tor.svg)

::: facile
Un capteur TOR (tout ou rien) a deux états : 0 ou 1.
0 V = état bas = 0 ; 24 V = état haut = 1.
Un bit porte un seul état TOR.
:::

## Le temps de réponse

Entre l'apparition d'un événement (un carton arrive) et la réaction (l'ordre d'aspiration part), l'information traverse toute la chaîne : chaque maillon prend un temps. Le **temps de réponse** $T$ est la somme des temps de chaque maillon.

::: facile
Le temps de réponse se somme maillon par maillon.
T = τ₁ + τ₂ + … + τₙ, en secondes.
Convertir les ms en s avant d'additionner.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Temps de réponse total | $T$ | $T = \tau_1 + \tau_2 + \dots + \tau_n$ | seconde (s) |
| Fréquence d'échantillonnage | $f$ | $f = \dfrac{1}{T}$ | hertz (Hz = 1/s) |
| Nombre d'entrées/sorties | — | $N_{E/S} = N_{capteurs} + N_{sorties}$ | sans unité |
| Codage d'un état sur $k$ bits | — | $2^k$ états possibles ; $2^{k-1} < n \leq 2^k$ | sans unité |

## Le regard du Système international

- La seconde (s) est l'unité de base du SI pour le temps ; le hertz en est l'unité dérivée pour les fréquences : $1\,Hz = 1\,s^{-1}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- La milliseconde n'est pas SI : $1\,ms = 10^{-3}\,s$, donc $20\,ms = 0{,}020\,s$ (puissances de 10 négatives : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)). On convertit **avant** tout calcul.
- Le volt (V) est l'unité SI de tension : $1\,V = 1\,W/A = 1\,J/C$. Le bit est l'unité d'information (chapitre 7).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $T = \sum \tau_i$ | s + s + … | s ✓ |
| $f = 1/T$ | 1 / s | Hz = s⁻¹ ✓ |
| $N_{E/S} = N_c + N_s$ | (sans unité) + (sans unité) | sans unité ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaîne d'information<br/>capteurs, M221"] --> B["Codage binaire<br/>des états (ch. 7)"]
    A --> C["Réseaux : l'automate<br/>sur Ethernet (ch. 8)"]
    A --> D["Programme : séquences,<br/>conditions, boucles (ch. 9)"]
    D --> E["Projet technique<br/>validé par des essais (ch. 10)"]
```

La chaîne d'information fournit les signaux que le chapitre 7 apprendra à coder en binaire ; l'automate M221 sera mis en réseau au chapitre 8 ; son programme (séquences, boucles) est le chapitre 9.

# Exemple travaillé

**Quel est le temps de réponse de la cellule entre l'arrivée d'un carton et l'ordre d'aspiration ?** Le fin de course met $\tau_1 = 5\,ms$ à basculer ; l'automate M221 met $\tau_2 = 10\,ms$ par cycle de scan ; le programme ajoute $\tau_3 = 3\,ms$ ; l'activation de la sortie met $\tau_4 = 2\,ms$. Calculer le temps de réponse total en ms et en s, puis la fréquence à laquelle on peut scruter le convoyeur.

**Étape 1, sommer les temps.** On additionne les quatre durées, toutes en ms :

$$T = 5 + 10 + 3 + 2 = 20\,ms$$

**Étape 2, convertir en secondes.** $1\,ms = 10^{-3}\,s$ :

$$T = 20 \times 10^{-3} = 0{,}020\,s$$

**Étape 3, fréquence d'échantillonnage.** Si l'on scrute le convoyeur à chaque temps de réponse :

$$f = \frac{1}{T} = \frac{1}{0{,}020} = 50\,Hz$$

Contrôle par l'autre chemin : $f = 1000 / 20 = 50\,Hz$ ✓ (car $T$ en ms).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
tau = [5, 10, 3, 2]
T_ms = sum(tau)
T_s = T_ms / 1000
print("T = 5 + 10 + 3 + 2 =", T_ms, "ms =", fr(T_s, 3), "s")
print("frequence d'echantillonnage f = 1/T =", fr(1 / T_s, 0), "Hz")
```

![Chronogramme du temps de réaction : capteur 5 ms, scan M221 10 ms, programme 3 ms, sortie 2 ms, total 20 ms = 0,020 s](img/03-temps-reaction.svg)

**Sur le graphe.**

- **Barres.** Chaque maillon occupe sa durée sur l'axe des temps ; les graduations cumulées lisent $0$, $5$, $15$, $18$, $20\,ms$.
- **Total.** $T = 20\,ms = 0{,}020\,s$, soit une fréquence de scrutation $f = 50\,Hz$.
- **Interprétation.** La réaction de la cellule est quasi instantanée devant le temps de cycle d'un carton ($2{,}8\,s$ = déplacement $2{,}0\,s$ + prise $0{,}8\,s$, étape 4 ci-dessous) : la partie commande ne ralentit pas la partie opérative.

**Étape 4, comparer au temps de cycle.** Un carton met $t_{cycle} = 2{,}0\,s$ (déplacement) $+ 0{,}8\,s$ (prise) $= 2{,}8\,s$. La part de la réaction : $0{,}020 / 2{,}8 \times 100 \approx 0{,}71\,\%$. Négligeable.

**Étape 5, interpréter.** Le choix du M221 (scan $10\,ms$) convient : le temps de réponse reste très inférieur au temps de cycle.

# Pièges classiques

> **Piège 1 — Additionner des ms et des s sans convertir.** $5\,ms + 0{,}010\,s$ n'est pas $0{,}015$ : il faut tout mettre en s (ou tout en ms) d'abord. **Détection** : écrire l'unité de chaque terme avant d'additionner.

> **Piège 2 — Confondre temps de réponse et temps de cycle.** Le temps de réponse (20 ms) est le délai de la chaîne d'information ; le temps de cycle (2,8 s) est celui d'un carton complet. **Détection** : se demander « entre quels événements mesure-t-on ? ».

> **Piège 3 — Oublier le scan de l'automate.** On croit parfois que l'automate réagit instantanément ; il lit ses entrées au début de chaque cycle de scan ($10\,ms$ ici). **Détection** : compter le scan dans la somme.

> **Piège 4 — Inverser fréquence et période.** $f = 1/T$, pas $T = 1/f$ (c'est la même formule, mais $f$ en Hz = 1/s exige $T$ en s, pas en ms). Avec $T = 20$ (ms) on trouverait $f = 0{,}05\,Hz$, faux de $1000$. **Détection** : convertir $T$ en s avant.

> **Piège 5 — Compter les sorties comme des entrées.** Les capteurs vont sur les **entrées**, les actionneurs sur les **sorties** ; le total d'E/S est la somme des deux, pas le maximum. **Détection** : lister séparément entrées et sorties.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Temps de réponse en secondes

Reprendre les quatre temps de l'exemple (5, 10, 3, 2 ms) et donner le temps de réponse total en ms puis en s.

**Solution.** $T = 5 + 10 + 3 + 2 = 20\,ms = 20 \times 10^{-3} = 0{,}020\,s$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_ms = 5 + 10 + 3 + 2
print("T =", T_ms, "ms =", fr(T_ms / 1000, 3), "s (conversion ms -> s : on divise par 1000)")
```

::: demonstration
**Données.** $n$ durées $\tau_i$ exprimées en ms.
**On cherche.** $T$ en s.
**Raisonnement.** Conversion : $\tau_i (s) = 10^{-3} \tau_i (ms)$ ; somme : $T = \sum \tau_i$.
**Conclusion.** $T = 10^{-3} \sum \tau_i$ (s). Analyse d'unités : ms × 10⁻³ = s ✓.
:::

## Exercice 2 (×2) — Dimensionner les entrées/sorties

La cellule comporte $7$ capteurs (fin de course, vacuostat, inductif palette, $4$ fins de course d'axes) et $5$ sorties vers les préactionneurs (variateur, $2$ distributeurs, électrovanne d'aspiration, électrovanne de soufflage). Combien d'entrées/sorties l'automate doit-il au minimum gérer ?

**Solution.** $N_{E/S} = 7 + 5 = 12$ entrées/sorties au total (7 entrées + 5 sorties). Un automate à $12$ E/S convient exactement.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_cap, n_sort = 7, 5
print("entrees =", n_cap, "; sorties =", n_sort, "; total E/S =", n_cap + n_sort)
```

::: demonstration
**Données.** $N_c$ capteurs (entrées), $N_s$ sorties.
**On cherche.** $N_{E/S}$.
**Raisonnement.** Chaque capteur occupe une entrée, chaque préactionneur une sortie ; les entrées et les sorties sont distinctes.
**Conclusion.** $N_{E/S} = N_c + N_s$. Analyse d'unités : sans unité (dénombrement).
:::

## Exercice 3 (×3) — Lire la chaîne d'information du palettiseur

Citer, pour la cellule de palettisation, deux exemples de capteurs dans ACQUÉRIR, le nom du système dans TRAITER, et deux éléments de COMMUNIQUER. Dire sur quelles entrées/sorties ils se branchent.

**Solution.** ACQUÉRIR : fin de course de présence carton (entrée I0), vacuostat des ventouses (entrée I1). TRAITER : l'automate Schneider M221. COMMUNIQUER : voyant « palette pleine » (sortie Q0), IHM de l'opérateur. (Toute réponse cohérente est acceptée.)

::: demonstration
**Données.** Un système automatisé quelconque.
**On cherche.** Sa chaîne d'information.
**Raisonnement.** ACQUÉRIR = capteurs → entrées ; TRAITER = automate ; COMMUNIQUER = sorties vers l'humain.
**Conclusion.** Toute chaîne d'information se lit en trois blocs reliés par des flèches d'information. Analyse d'unités : les signaux TOR sont des tensions (V).
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
entrees = ["I0 fin de course", "I1 vacuostat"]
sorties = ["Q0 voyant palette pleine", "Q1 IHM"]
print("ACQUERIR :", len(entrees), "capteurs sur les entrees ; COMMUNIQUER :", len(sorties), "elements sur les sorties")
```

## Exercice 4 (×3) — Temps de cycle et part de la réaction

Un carton met $t_{cycle} = 2{,}8\,s$ (déplacement $2{,}0\,s$ + prise $0{,}8\,s$). Le temps de réponse de la chaîne d'information est $T = 0{,}020\,s$. Calculer en pourcentage la part du temps de cycle consacrée à la réaction de la commande.

**Solution.** $\dfrac{T}{t_{cycle}} \times 100 = \dfrac{0{,}020}{2{,}8} \times 100 \approx 0{,}71\,\%$ (part en pourcentage d'un tout : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)). La commande réagit en $0{,}71\,\%$ du temps de cycle : négligeable devant le mouvement.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_s, t_cycle = 0.020, 2.8
print("temps de cycle =", fr(t_cycle, 1), "s ; part de la reaction =", fr(T_s / t_cycle * 100, 2), "%")
```

::: demonstration
**Données.** $T$ (s) et $t_{cycle}$ (s).
**On cherche.** Le pourcentage $p$.
**Raisonnement.** $p = \dfrac{T}{t_{cycle}} \times 100$.
**Conclusion.** $p = \dfrac{100 \, T}{t_{cycle}}$ %. Analyse d'unités : s/s = sans unité, × 100 = %.
:::

## Exercice 5 (×3) — La cellule évolue

On ajoute 2 capteurs (température moteur, niveau d'huile) et 1 sortie (voyant défaut) à la cellule (12 E/S au départ). Chaque capteur ajouté allonge le temps de réponse de 2 ms (réponse de 20 ms au départ). Calculer le nouveau total d'entrées/sorties et le nouveau temps de réponse en ms et en s.

**Solution.** $N_{E/S} = 12 + 2 + 1 = 15$ entrées/sorties. Temps de réponse : $T = 20 + 2 	imes 2 = 24\,ms = 0{,}024\,s$. Il faudra un automate à au moins 15 E/S.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_es = 12 + 2 + 1
T_ms = 20 + 2 * 2
print("nouveau total E/S = 12 + 3 =", n_es, "; temps de reponse = 20 + 2 x 2 =", T_ms, "ms =", fr(T_ms / 1000, 3), "s")
```

::: demonstration
**Données.** $N_0$ E/S, $T_0$ ; on ajoute $a$ capteurs et $s$ sorties, chaque capteur ajoute $\Delta	au$.
**On cherche.** $N$ et $T$.
**Raisonnement.** $N = N_0 + a + s$ ; $T = T_0 + a \, \Delta	au$ ; conversion $T_s = 10^{-3} T_{ms}$.
**Conclusion.** $N = N_0 + a + s$ ; $T = T_0 + a \Delta	au$ (ms). Analyse d'unités : sans unité ; ms × 10⁻³ = s ✓.
:::

## Exercice 6 (×4) — Pivot SI : fréquence de scrutation

La chaîne d'information répond en $T = 20\,ms$. Si l'automate scrute le convoyeur à chaque temps de réponse, calculer la fréquence de scrutation en hertz (rappel : $1\,Hz = 1\,s^{-1}$, unité dérivée du SI). Convertir $T$ en s avant le calcul.

**Solution.** $T = 20\,ms = 0{,}020\,s$ ; $f = 1/T = 1/0{,}020 = 50\,Hz$. Chemin 2 : $f = 1000/20 = 50\,Hz$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_ms = 20
print("T =", T_ms, "ms =", fr(T_ms / 1000, 3), "s ; f = 1/T =", fr(1000 / T_ms, 0), "Hz =", fr(1000 / T_ms, 0), "1/s")
```

::: demonstration
**Données.** Une période $T$ (s).
**On cherche.** La fréquence $f$.
**Raisonnement.** Définition : $f = 1/T$ ; conversion préalable $T(ms) = 10^{-3} T(s)$ donc $f = 1000 / T_{ms}$.
**Conclusion.** $f = 1/T$ (Hz). Analyse d'unités : 1/s = s⁻¹ = Hz ✓.
:::

## Exercice 7 (×5) — Généralisation : coder l'état de la couche

Le compteur de cartons d'une couche peut aller jusqu'à $n = 12$. Sur combien de bits $k$ faut-il le coder au minimum ? Généraliser pour $n$ quelconque, puis appliquer à $n = 100$. Ouvrir vers le chapitre 7 (codage binaire).

**Solution.** Il faut $k$ tel que $2^{k-1} < n \leq 2^k$ : pour $n = 12$, $2^3 = 8 < 12 \leq 16 = 2^4$, donc $k = 4$ bits. Pour $n = 100$ : $2^6 = 64 < 100 \leq 128 = 2^7$, donc $k = 7$ bits. **Ouverture** : avec $8$ bits (1 octet) on code jusqu'à $255$ — chapitre 7.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def k_min(n):
    k = 0
    while 2 ** k < n:
        k += 1
    return k
print("12 cartons par couche -> k =", k_min(12), "bits (2^4 = 16 >= 12)")
```

::: demonstration
**Données.** Un entier $n \geq 1$.
**On cherche.** Le nombre de bits $k$.
**Raisonnement.** $k$ bits codent $2^k$ valeurs ; il faut $2^k \geq n$, donc $k = \lceil \log_2 n \rceil$, caractérisé par $2^{k-1} < n \leq 2^k$.
**Conclusion.** $k = \lceil \log_2 n \rceil$ bits. Analyse d'unités : sans unité (dénombrement de bits).
:::

# Ce qu'il faut retenir

- La chaîne d'information : **acquérir (capteurs) → traiter (automate) → communiquer**.
- Capteur TOR : deux niveaux ($0\,V$ / $24\,V$), information sur **1 bit**.
- Temps de réponse $T = \sum \tau_i$ (s) ; fréquence $f = 1/T$ (Hz = 1/s).
- Dénombrement : $N_{E/S} = N_{capteurs} + N_{sorties}$ ; codage : $2^k \geq n$.
- Convertir avant : $1\,ms = 10^{-3}\,s$ ; $1\,V = 1\,J/C$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Temps de réponse total | $T = \sum \tau_i$ | s (ms → ×10⁻³) | Exemple travaillé |
| Fréquence de scrutation | $f = 1/T$ | Hz | Ex. 6 (pivot) |
| Compter les E/S | $N_c + N_s$ | — | Ex. 2 |
| Coder $n$ états | $k$ tel que $2^k \geq n$ | sans unité | Ex. 7 |
| Lire un capteur TOR | 0 V = 0 ; 24 V = 1 | V | Signal TOR |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités SI : seconde, hertz, volt (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [Cours de technologie — chaîne d'information, capteurs TOR (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+cha%C3%AEne+d%27information+capteur+TOR+automate)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
