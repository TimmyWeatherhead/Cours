---
id: Timmy-TEC-2DE-AGRA-001
titre: Automatique — Grafcet, API et cycle de scrutation
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, automatique, Grafcet, API, automate, cycle de scrutation, temps de réponse, ms, Hz]
ordre: 4
resume: L'automate (API) exécute un Grafcet (étapes, transitions, actions) en bouclant sans cesse : lecture des entrées, exécution du programme, écriture des sorties. On calcule le temps de scan T_scan, la fréquence de scrutation f = 1/T et le temps de réponse T_r de la chaîne. Fil rouge : le M221 de la cellule (scan 10 ms, T_r = 17 ms).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [la chaîne d'information en 3e](../../college/technologie-3eme/03-chaine-information.md) · [programmation et robotique en 3e](../../college/technologie-3eme/09-programmation-robotique.md) · [chaîne d'énergie](02-chaine-energie-preactionneurs-actionneurs.md) · [chaîne d'information : CAN, Shannon](03-chaine-information-capteurs-can.md) · **Sert à** : [développement durable, ACV et sécurité](10-developpement-durable-acv-securite.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · thème « Ondes et signaux » : signal périodique, période, fréquence et capteurs

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». Le Grafcet et le cycle de l'automate sont étudiés en STI2D et en BUT.

**À la fin de ce cours, vous saurez :**

- lire un Grafcet simple ;
- calculer la durée d'un cycle d'automate (exercices 1 et 2) ;
- calculer un temps de réponse et une distance (exercices 3 et 4) ;
- compter des cycles et des transitions (exercices 5 et 6) ;
- vérifier qu'un automate est assez rapide (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le Grafcet décrit le comportement attendu

Le **Grafcet** décrit le fonctionnement d'un automatisme avec des **étapes** (carrés, notées E0, E1…) et des **transitions** (barres) entre elles. Une transition est franchie quand sa **réceptivité** est vraie (par exemple « I0 = 1 » ou « compteur < 60 ») : on passe alors à l'étape suivante. 

Une **action** (ex. « Q1 = 1 ») s'exécute tant que l'étape est active.

::: facile
Une étape est active ou non.
Une transition se franchit quand sa condition est vraie.
L'action s'exécute tant que l'étape est active.
Le Grafcet boucle : il décrit un cycle.
:::

## L'API scrute en boucle

L'**automate programmable industriel (API)** — ici le Schneider M221 — exécute son programme **en boucle**, à chaque **cycle de scrutation** : lecture des entrées, exécution de tout le programme, écriture des sorties. Ce cycle dure $T_{scan}$ ; sa fréquence est $f_{scan} = 1/T_{scan}$.

![Quatre étapes de haut en bas : attendre un carton, aspirer, déposer et compter, allumer le voyant ; après chaque carton on revient au début, et après 60 cartons on attend le départ de la palette](img/04-grafcet-palettiseur.svg)

::: facile
Un API (automate programmable industriel) refait sans cesse 3 gestes.
Il lit ses entrées.
Il calcule son programme.
Il écrit ses sorties.
Puis il recommence, 100 fois par seconde ici.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Temps de programme | $t_{prog}$ | $t_{prog} = N_{instr} \times t_i$ | s |
| Temps de scan | $T_{scan}$ | $T_{scan} = t_{lec} + t_{prog} + t_{éc}$ | s |
| Fréquence de scrutation | $f_{scan}$ | $f_{scan} = \dfrac{1}{T_{scan}}$ | Hz |
| Temps de réponse, cas favorable | $T_r$ | $T_r = \tau_{capteur} + T_{scan} + \tau_{actionneur}$ | s |
| Temps de réponse, pire cas | $T_{r,max}$ | $T_{r,max} = \tau_{capteur} + 2\,T_{scan} + \tau_{actionneur}$ | s |
| Distance parcourue pendant T_r | $d$ | $d = v \times T_r$ | m |
| Part de la cadence | — | $\dfrac{T_r}{T_{cycle}} \times 100$ | % |

## Le regard du Système international

- Le **ms** n'est pas SI : $1\,\text{ms} = 10^{-3}\,\text{s}$. Convertir avant : $10\,\text{ms} = 0{,}010\,\text{s}$. Le **hertz** est l'inverse de la seconde : $1\,\text{Hz} = 1\,\text{s}^{-1}$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $f_{scan} = 1/T_{scan}$ | 1/s | Hz ✓ |
| $T_r = \tau_c + T_{scan} + \tau_a$ | s + s + s | s ✓ |
| $d = v T_r$ | (m/s) × s | m ✓ |
| $t_{prog} = N_{instr} t_i$ | sans unité × s | s ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaînes 2de (ch. 2, 3)"] --> B["Automatique :<br/>Grafcet + API + scan"]
    B --> C["Sécurité des systèmes<br/>automatisés (ch. 10) :<br/>arrêt en 0,375 s"]
```

Le M221 pilote les préactionneurs de la chaîne d'énergie (chapitre 2) grâce aux capteurs de la chaîne d'information (chapitre 3). Ce chapitre calcule **à quelle vitesse** il réagit : c'est utile pour calculer une distance d'arrêt (chapitre 10).

# Exemple travaillé

**Quel temps de réponse pour la cellule entre l'arrivée d'un carton et l'ordre d'aspiration ?** Les durées ci-dessous sont des valeurs d'exemple. Le M221 lit 7 entrées en $t_{lec} = 3\,\text{ms}$, exécute $N_{instr} = 250$ instructions à $t_i = 16\,\text{µs}$ chacune, écrit 4 sorties en $t_{éc} = 3\,\text{ms}$.

Le capteur de présence met $\tau_c = 5\,\text{ms}$, la sortie $\tau_a = 2\,\text{ms}$. Le convoyeur avance à $v = 0{,}30\,\text{m/s}$ ; la cadence est de 6 cartons/min. Calculer $t_{prog}$, $T_{scan}$, $f_{scan}$, $T_r$, la distance parcourue pendant $T_r$, et la part de la cadence.

**Étape 1, le temps de programme.** $t_{prog} = 250 \times 16\,\text{µs} = 4000\,\text{µs} = 4\,\text{ms}$ (conversion µs → ms : diviser par 1000).

**Étape 2, le temps de scan.** $T_{scan} = t_{lec} + t_{prog} + t_{éc} = 3 + 4 + 3 = 10\,\text{ms}$ — le scan de 10 ms du fil rouge. Fréquence : $f_{scan} = 1/0{,}010 = 100\,\text{Hz}$.

**Étape 3, le temps de réponse.** $T_r = \tau_c + T_{scan} + \tau_a = 5 + 10 + 2 = 17\,\text{ms} = 0{,}017\,\text{s}$. C'est le cas favorable : le carton est vu dès le cycle en cours. S'il arrive juste après la lecture des entrées, il attend le cycle suivant : $T_{r,max} = 5 + 2 \times 10 + 2 = 27\,\text{ms}$.

**Étape 4, la distance parcourue pendant T_r.** $d = v \times T_r = 0{,}30 \times 0{,}017 = 0{,}0051\,\text{m} = 5{,}1\,\text{mm}$. Dans le pire cas, il avance de $0{,}30 \times 0{,}027 = 8{,}1\,\text{mm}$.

**Étape 5, interpréter.** La cadence donne $T_{carton} = 60/6 = 10\,\text{s}$ par carton. $T_r$ ne représente que $\dfrac{0{,}017}{10} \times 100 = 0{,}17\,\%$ du temps de cycle : le M221 fait $10 / 0{,}010 = 1000$ scans par carton. Même dans le pire cas, il est bien assez rapide pour cette cadence.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t_prog = 250 * 16e-6 * 1000
T_scan = 3 + t_prog + 3
f_scan = 1 / (T_scan * 1e-3)
T_r = 5 + T_scan + 2
print("t_prog =", fr(t_prog, 1), "ms ; T_scan =", fr(T_scan, 1),
      "ms ; f_scan =", fr(f_scan, 1), "Hz")
print("T_r =", fr(T_r, 1), "ms =", fr(T_r / 1000, 3),
      "s ; carton pendant T_r :", fr(0.30 * T_r / 1000 * 1000, 1), "mm")
print("part de la cadence :", fr(T_r / 1000 / 10 * 100, 2),
      "% ; scans par carton :", fr(10 / (T_scan / 1000), 0))
```

![Un tour de 10 ms se découpe en lecture de 3 ms, calcul de 4 ms et écriture de 3 ms ; dessous, deux barres comparent la réponse favorable de 17 ms et le pire cas de 27 ms](img/04-cycle-scrutation.svg)

**Sur le graphe.**

- **Blocs.** Le scan de $10\,\text{ms}$ se découpe en lecture ($3\,\text{ms}$), programme ($4\,\text{ms}$), écriture ($3\,\text{ms}$).
- **Barres du bas.** La réponse prend 17 ms au mieux et 27 ms au pire, selon l'instant où le carton arrive.
- **Interprétation.** $f_{scan} = 100\,\text{Hz}$ : l'automate « regarde » le convoyeur 100 fois par seconde, bien assez pour tenir la cadence de 6 cartons/min.

# Pièges classiques

> **Piège classique** : confondre T_scan et temps de réponse. $T_{scan}$ est le cycle interne de l'API (10 ms ici) ; $T_r = \tau_c + T_{scan} + \tau_a$ inclut capteur et actionneur (17 ms). Dans le pire cas, il faut compter deux cycles, soit 27 ms. **Détection** : la question posée dit « entre l'arrivée du carton et l'ordre ».

> **Piège n°2** : f = 1/T avec des ms. $f = 1/10$ avec $T = 10\,\text{ms}$ donne 0,1 — faux : $T = 0{,}010\,\text{s}$ d'abord, donc $f = 100\,\text{Hz}$. **Détection** : convertir ms → s avant.

> **Piège n°3** : écrire une boucle qui attend. L'API exécute le programme **en entier** à chaque scan : une boucle d'attente bloque tout. Un minuteur de sécurité, le chien de garde, arrête alors l'automate. **Détection** : aucune boucle ne doit attendre une entrée.

> **Piège n°4** : confondre niveau et front. « I0 = 1 » est un **niveau** : il reste vrai tant que le carton est là. « ↑I0 » est un **front** : il n'est vrai qu'au passage de 0 à 1. Avec un niveau, un carton immobile peut être compté deux fois. **Détection** : un signal qui reste à 1.

> **Piège n°5** : oublier lecture et écriture dans T_scan. $T_{scan} = t_{lec} + t_{prog} + t_{éc}$ : avec seulement le programme (4 ms), on trouverait $f = 250\,\text{Hz}$ au lieu de $100\,\text{Hz}$. **Détection** : les entrées/sorties prennent du temps aussi.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Un scan simple

**Difficulté : 1/5**

Un API lit ses entrées en $2\,\text{ms}$, exécute son programme en $5\,\text{ms}$, écrit ses sorties en $1\,\text{ms}$. Calculer $T_{scan}$ et $f_{scan}$.

**Solution.** $T_{scan} = 2 + 5 + 1 = 8\,\text{ms} = 0{,}008\,\text{s}$ ; $f_{scan} = 1/0{,}008 = 125\,\text{Hz}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = 2 + 5 + 1
print("T_scan =", fr(T, 1), "ms ; f =", fr(1 / (T * 1e-3), 1), "Hz")
```

::: demonstration
**Données.** $t_{lec}$, $t_{prog}$, $t_{éc}$.

**On cherche.** $T_{scan}$, $f$.

**Raisonnement.** Démonstration directe : le scan somme les trois phases ; $f = 1/T$.

**Conclusion.** $T_{scan} = t_{lec} + t_{prog} + t_{éc}$ (s) ; $f = 1/T_{scan}$ (Hz). Analyse d'unités : s ✓ ; 1/s = Hz ✓.
:::

## Exercice 2 — Programme de 400 instructions

**Difficulté : 2/5**

Un API exécute $N_{instr} = 400$ instructions à $t_i = 20\,\text{µs}$, avec $t_{lec} = 2\,\text{ms}$ et $t_{éc} = 1\,\text{ms}$. Calculer $t_{prog}$, $T_{scan}$ et $f_{scan}$.

**Solution.** $t_{prog} = 400 \times 20\,\text{µs} = 8000\,\text{µs} = 8\,\text{ms}$ ; $T_{scan} = 2 + 8 + 1 = 11\,\text{ms}$ ; $f = 1/0{,}011 = 90{,}91\,\text{Hz} \approx 90{,}9\,\text{Hz}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
t_prog = 400 * 20 / 1000
T = 2 + t_prog + 1
print("t_prog =", fr(t_prog, 1), "ms ; T_scan =", fr(T, 1), "ms ; f =",
      fr(1 / (T * 1e-3), 2), "Hz (approche", fr(1 / (T * 1e-3), 1), "Hz)")
```

::: demonstration
**Données.** $N_{instr}$, $t_i$ (s/instruction).

**On cherche.** $t_{prog}$ puis $T_{scan}$ et $f$.

**Raisonnement.** Démonstration directe : $t_{prog} = N_{instr} t_i$ ; puis le scan complet.

**Conclusion.** $T_{scan} = t_{lec} + N_{instr} t_i + t_{éc}$ ; $f = 1/T_{scan}$. Analyse d'unités : sans unité × s = s ✓.
:::

## Exercice 3 — Temps de réponse et distance

**Difficulté : 3/5**

Sur un autre convoyeur ($v = 0{,}50\,\text{m/s}$), on mesure $\tau_c = 4\,\text{ms}$, $T_{scan} = 8\,\text{ms}$, $\tau_a = 3\,\text{ms}$. Calculer $T_r$ et la distance parcourue pendant $T_r$.

**Solution.** $T_r = 4 + 8 + 3 = 15\,\text{ms} = 0{,}015\,\text{s}$ ; $d = 0{,}50 \times 0{,}015 = 0{,}0075\,\text{m} = 7{,}5\,\text{mm}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_r = 4 + 8 + 3
print("T_r =", fr(T_r, 1), "ms ; a v = 0,50 m/s le mobile parcourt",
      fr(0.5 * T_r / 1000 * 1000, 1), "mm")
```

::: demonstration
**Données.** $\tau_c$, $T_{scan}$, $\tau_a$, $v$.

**On cherche.** $T_r$ puis $d$.

**Raisonnement.** Démonstration directe : $T_r = \tau_c + T_{scan} + \tau_a$ ; $d = v T_r$.

**Conclusion.** $T_r = \tau_c + T_{scan} + \tau_a$ (s) ; $d = v T_r$ (m). Analyse d'unités : s ✓ ; m/s × s = m ✓.
:::

## Exercice 4 — Part de la cadence

**Difficulté : 4/5**

Avec $T_r = 15\,\text{ms}$ et un temps de cycle $T_{cycle} = 10\,\text{s}$ (6 cartons/min), calculer la part de la cadence consommée par la réponse, et la fréquence de scrutation correspondante.

**Solution.** Part $= \dfrac{0{,}015}{10} \times 100 = 0{,}15\,\%$ ; $f_{scan} = 1/0{,}008 = 125\,\text{Hz}$ (lien physique : $f = 1/T$, la fréquence est l'inverse de la période).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_r = 15
part = T_r / 1000 / 10 * 100
print("T_r =", fr(T_r, 1), "ms sur T_carton = 10 s : part =", fr(part, 2),
      "% ; f_scan =", fr(1 / 0.008, 1), "Hz")
```

::: demonstration
**Données.** $T_r$, $T_{cycle}$.

**On cherche.** La part en %.

**Raisonnement.** Démonstration directe : part $= T_r/T_{cycle} \times 100$.

**Conclusion.** $\text{part} = \dfrac{T_r}{T_{cycle}} \times 100$ (%). Analyse d'unités : s/s = sans unité ✓.
:::

## Exercice 5 — Nombre de scans par carton

**Difficulté : 3/5**

Avec $T_{scan} = 8\,\text{ms}$ et $T_{carton} = 10\,\text{s}$, combien de scans l'API effectue-t-il par carton ?

**Solution.** $N = 10/0{,}008 = 1250$ scans par carton.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("scans par carton (10 s / 8 ms) :", fr(10 / 0.008, 0))
```

::: demonstration
**Données.** $T_{carton}$, $T_{scan}$.

**On cherche.** $N$.

**Raisonnement.** Démonstration directe : $N = T_{carton}/T_{scan}$.

**Conclusion.** $N = T_{carton}/T_{scan}$ (sans unité). Analyse d'unités : s/s = sans unité ✓.
:::

## Exercice 6 — Transitions d'une palette

**Difficulté : 4/5**

Sur le Grafcet de la cellule, combien de transitions sont franchies pour réaliser une palette complète (60 cartons) ? Par carton, on franchit « carton présent », « vide atteint », puis l'une des deux transitions du compteur. À la fin, on franchit « palette partie ».

**Solution.** $3 \times 60 + 1 = 181$ transitions. Le compteur donne « < 60 » pour les 59 premiers cartons et « = 60 » pour le dernier : cela fait bien une seule transition par carton.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = 3 * 60 + 1
print("transitions franchies pour une palette de 60 cartons :", n,
      "(3 x 60 + palette partie)")
```

::: demonstration
**Données.** Le Grafcet : 3 transitions par carton, 1 transition de fin de palette, $n$ cartons.

**On cherche.** Le nombre total de franchissements.

**Raisonnement.** Démonstration directe : $N_{trans} = 3n + 1$ par addition des franchissements.

**Conclusion.** $N_{trans} = 3n + 1$. Analyse d'unités : sans unité ✓.
:::

## Exercice 7 — L'API quelconque

**Difficulté : 5/5**

Généraliser : un API avec $n_E$ entrées lues en $t_{lec,i}$ chacune, un programme de $N_{instr}$ instructions à $t_i$, $n_S$ sorties écrites en $t_{éc,i}$ chacune ; capteur $\tau_c$, actionneur $\tau_a$, cycle $T_{cycle}$. Donner $T_{scan}$, $f_{scan}$, $T_r$ et la condition de bon fonctionnement. Application : le M221 ($n_E = 7$, $t_{lec,i} = 3/7\,\text{ms}$, $N_{instr} = 250$, $t_i = 16\,\text{µs}$, $n_S = 4$, $t_{éc,i} = 3/4\,\text{ms}$, $T_{cycle} = 10\,\text{s}$).

**Solution.** $T_{scan} = n_E t_{lec,i} + N_{instr} t_i + n_S t_{éc,i}$ ; $f_{scan} = 1/T_{scan}$ ; $T_r = \tau_c + T_{scan} + \tau_a$ ; il faut que le pire cas $T_{r,max} = \tau_c + 2\,T_{scan} + \tau_a$ reste bien plus petit que $T_{cycle}$. Application : $T_{scan} = 3 + 4 + 3 = 10\,\text{ms}$, $f = 100\,\text{Hz}$, $T_r = 17\,\text{ms}$ et $T_{r,max} = 27\,\text{ms}$, très loin de $10\,\text{s}$ ✓. **Ouverture** : si $T_{r,max}$ approchait $T_{cycle}$, il faudrait un API plus rapide ou un programme plus court.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_E, t_lec, N_i, t_i, n_S, t_ec = 7, 3 / 7, 250, 16 / 1000, 4, 3 / 4
T_scan = n_E * t_lec + N_i * t_i + n_S * t_ec
T_r = 5 + T_scan + 2
T_max = 5 + 2 * T_scan + 2
print("T_scan =", fr(T_scan, 1), "ms ; f =", fr(1000 / T_scan, 1), "Hz")
print("T_r =", fr(T_r, 1), "ms ; au pire :", fr(T_max, 1), "ms")
```

::: demonstration
**Données.** $n_E$, $t_{lec,i}$, $N_{instr}$, $t_i$, $n_S$, $t_{éc,i}$, $\tau_c$, $\tau_a$, $T_{cycle}$.

**On cherche.** $T_{scan}$, $f$, $T_r$, la condition.

**Raisonnement.** Démonstration directe : le scan somme lecture + programme + écriture ; la réponse ajoute les capteurs/actionneurs. Un signal manqué attend un scan de plus ; il faut que ce pire cas tienne dans $T_{cycle}$.

**Conclusion.** $T_{scan} = n_E t_{lec,i} + N_{instr} t_i + n_S t_{éc,i}$ ; $T_{r,max} = \tau_c + 2\,T_{scan} + \tau_a < T_{cycle}$. Analyse d'unités : s ✓ ; Hz = 1/s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Par quoi représente-t-on une étape et une transition ?
2. Quels sont les trois temps d'un cycle d'automate ?
3. Quelle est la fréquence d'un cycle de 8 ms ?
4. Pourquoi la réponse peut-elle prendre presque deux cycles ?
5. Que se passe-t-il si le programme boucle sans fin ?

**Solution**

1. Une étape est un carré, une transition est une barre. À revoir : [Le Grafcet décrit le comportement attendu](#le-grafcet-decrit-le-comportement-attendu).
2. Lire les entrées, exécuter le programme, écrire les sorties. À revoir : [L'API scrute en boucle](#l-api-scrute-en-boucle).
3. $1/0{,}008 = 125\,\text{Hz}$. À revoir : [Exercice 1 — Un scan simple](#exercice-1-un-scan-simple).
4. Le signal peut arriver juste après la lecture des entrées. Il n'est vu qu'au cycle suivant. À revoir : [Pièges classiques](#pieges-classiques).
5. Un chien de garde détecte le dépassement et arrête l'automate. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Grafcet : étapes (carrés) + transitions (barres, réceptivité) + actions ; le comportement boucle.
- API : cycle de scrutation $T_{scan} = t_{lec} + t_{prog} + t_{éc}$, $t_{prog} = N_{instr} \times t_i$ ; $f_{scan} = 1/T_{scan}$.
- Temps de réponse : $T_r = \tau_c + T_{scan} + \tau_a$ au mieux, un scan de plus au pire ; ce pire cas doit rester plus petit que $T_{cycle}$.
- Fil rouge : M221, $T_{scan} = 10\,\text{ms}$ (3+4+3), $f = 100\,\text{Hz}$, $T_r = 17\,\text{ms}$, carton parcouru $5{,}1\,\text{mm}$, part $0{,}17\,\%$, 1000 scans/carton.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Temps de programme | $t_{prog} = N_{instr} t_i$ | s | Ex. 2 |
| Temps de scan | $T_{scan} = t_{lec} + t_{prog} + t_{éc}$ | s | Exemple, ex. 1 |
| Fréquence de scrutation | $f = 1/T_{scan}$ (T en s !) | Hz | Exemple, piège 2 |
| Temps de réponse | $T_r = \tau_c + T_{scan} + \tau_a$ | s | Exemple, ex. 3 |
| Distance pendant T_r | $d = v T_r$ | m | Étape 4 |
| Condition de bon fonctionnement | $T_{r,max} < T_{cycle}$ | s | Ex. 7 |

# Ressources et liens

## Sources du cours

- [A. Virazel, *Le Grafcet*, cours de licence 3, LIRMM, université de Montpellier](https://www.lirmm.fr/~virazel/COURS/L3%20-%20HAE504E/HAE504E%20-%20GRAFCET.pdf) : étapes, transitions, réceptivités et règles de franchissement.
- [Houda Bel Mokadem et autres, *Verification of a timed multitask system with UPPAAL*, ENS Paris-Saclay (en anglais)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf) : cycle d'un automate et temps de réaction.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : seconde et hertz.

## Vidéos et liens

- [Programmation et robotique en 3e](../../college/technologie-3eme/09-programmation-robotique.md)
- [Cours — Grafcet, API, cycle de scrutation (recherche YouTube)](https://www.youtube.com/results?search_query=grafcet+API+cycle+de+scrutation+cours)
