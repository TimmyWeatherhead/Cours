---
id: Timmy-TEC-2DE-CINF-001
titre: La chaîne d'information — capteurs, traitement, CAN et échantillonnage
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, chaîne d'information, capteur, CAN, quantum, Shannon, échantillonnage, octet, Go]
ordre: 3
resume: La chaîne d'information acquiert (capteur TOR 24 V ou analogique 0-10 V), conditionne (amplification, filtrage), numérise (CAN : quantum q = U/2^n), traite (API M221, scan 10 ms) et communique (IHM, réseau 192.168.1.0/24). On applique le théorème de Shannon (f_e ≥ 2 f_max) et on dimensionne le stockage (o, ko, Mo, Go). Unités SI : V, Hz = 1/s, s ; unités du numérique : bit, o, Go.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs SI)** · **Vient de** : [la chaîne d'information en 3e](../../college/technologie-3eme/03-chaine-information.md) · [signaux et codage en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) · [objets communicants en 3e](../../college/technologie-3eme/08-objets-communicants-iot.md) · **Sert à** : [automatique : Grafcet, API, scrutation](04-automatique-grafcet-api-scrutation.md) · [mesures, étalonnage, incertitudes](07-mesures-etalonnage-incertitudes.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · thème « Ondes et signaux » : capteurs, signal périodique, période et fréquence

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». La conversion en nombres et la règle d'échantillonnage sont approfondies en STI2D et en BUT.

**À la fin de ce cours, vous saurez :**

- citer les étapes d'une chaîne d'information ;
- calculer le plus petit écart visible (exercices 1 et 2) ;
- choisir une cadence de mesure (exercices 3 et 4) ;
- calculer un débit et une taille de fichier (exercices 5 et 6) ;
- dimensionner une chaîne complète (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Acquérir, conditionner, numériser

La **chaîne d'information** de la cellule comporte cinq maillons :

- le **capteur** : tout ou rien (TOR), 0 ou 24 V, pour le fin de course ; analogique, 0 à 10 V, pour la pression ;
- le **conditionnement** : on amplifie et on filtre le signal ;
- le **convertisseur analogique-numérique** (CAN) de l'automate ;
- le **traitement** par l'automate programmable industriel (API) ;
- la **communication** : écran (interface homme-machine, IHM) et réseau.

::: facile
Un capteur TOR (tout ou rien) dit oui/non (0/24 V).
Un capteur analogique donne une tension continue (0-10 V).
Le CAN (convertisseur analogique-numérique) découpe cette tension en 2^n niveaux.
Plus n est grand, plus le découpage est fin.
:::

## Le quantum du CAN et le théorème de Shannon

Le **CAN** découpe la plage $[0 ; U_{max}]$ en $2^n$ niveaux : le **quantum** vaut $q = U_{max}/2^n$ (en V, ou dans l'unité du mesurande). Le **théorème de Shannon** impose la fréquence d'échantillonnage : $f_e > 2 f_{max}$. Sinon le signal numérisé peut être faux : une vibration rapide y apparaît lente. Ce défaut s'appelle le repliement.

![Le signal passe du capteur au filtre, au convertisseur de 12 bits puis à l'automate et à l'écran ; un agrandissement montre des niveaux séparés de 2,44 mV](img/03-chaine-information.svg)

::: facile
Le quantum est la hauteur d'une marche.
Un écart plus petit reste invisible.
Il faut aussi mesurer assez souvent.
On prend plus de 2 mesures par période.
Sinon, le signal reconstruit est faux.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Quantum du CAN | $q$ | $q = \dfrac{U_{max}}{2^n}$ | V (ou unité du mesurande) |
| Résolution relative | — | $\dfrac{q}{U_{max}} = \dfrac{1}{2^n}$ | sans unité (ou %) |
| Fréquence d'échantillonnage | $f_e$ | $f_e = \dfrac{1}{T_e}$ | Hz = s⁻¹ |
| Shannon | — | $f_e > 2 f_{max}$ | Hz |
| Débit d'une trame | $D$ | $D = \dfrac{N_{bits}}{t}$ | bit/s |
| Taille d'un fichier | $T$ | $T = n_{mesures} \times n_o$ | o (1 o = 8 bits) |
| Conversions | — | $1\,\text{ko} = 10^3\,\text{o}$, $1\,\text{Mo} = 10^6\,\text{o}$, $1\,\text{Go} = 10^9\,\text{o}$ | (binaire : $1\,\text{Gio} = 2^{30}\,\text{o}$) |

## Le regard du Système international

- Unités SI mobilisées : le **volt** V, le **hertz** $1\,\text{Hz} = 1\,\text{s}^{-1}$, la **seconde** s. Le **bit** et l'**octet** (o = 8 bits) ne sont pas des unités SI mais les unités de l'information. Le **gigaoctet** Go = $10^9$ o est **décimal**, tandis que la CEI réserve le **gibioctet** (Gio = $2^{30}$ o) au binaire : $1\,\text{Go} \approx 0{,}931\,\text{Gio}$. Toujours préciser lequel on emploie.
- Conversions avant calcul : $10\,\text{ms} = 0{,}010\,\text{s}$ (dans $f_e = 1/T_e$) ; $1\,\text{mV} = 10^{-3}\,\text{V}$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $q = U_{max}/2^n$ | V / sans unité | V ✓ |
| $f_e = 1/T_e$ | 1/s | Hz ✓ |
| $D = N_{bits}/t$ | bit / s | bit/s ✓ |
| $T = n_{mesures} \times n_o$ | sans unité × o | o ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : chaîne d'information,<br/>codage, réseau (ch. 3, 7, 8)"] --> B["2de : CAN, quantum,<br/>Shannon, stockage"]
    B --> C["Automatique (ch. 4) :<br/>le scan de 10 ms cadence le CAN"]
    B --> D["Mesures (ch. 7) :<br/>étalonnage et incertitudes"]
```

Dans cet exemple, le programme du M221 lit ses entrées toutes les $10\,\text{ms}$. C'est cette cadence qui compte ici, même si le CAN travaille plus vite.

# Exemple travaillé

**Quelle résolution pour le capteur de pression de la cellule, et le stockage sur 10 ans ?** Le capteur 0–10 bar sort en 0–10 V ; le CAN du M221 code sur $n = 12$ bits. Le signal de pression varie au plus à $f_{max} = 20\,\text{Hz}$.

La cellule enregistre 1 mesure par seconde pendant 10 ans, chaque mesure tenant 2 o. Calculer le quantum (en V et en bar), la résolution, vérifier Shannon avec le scan de $10\,\text{ms}$, et dimensionner le stockage.

**Étape 1, le quantum.** $q = \dfrac{U_{max}}{2^n} = \dfrac{10}{2^{12}} = \dfrac{10}{4096} = 0{,}00244140625\,\text{V} = 2{,}4414\,\text{mV}$. Dans l'unité du mesurande : $q = \dfrac{10\,\text{bar}}{4096} = 2{,}4414\,\text{mbar}$. Résolution relative : $\dfrac{1}{4096} = 0{,}0244\,\%$.

**Étape 2, Shannon.** Il faut $f_e > 2 f_{max} = 40\,\text{Hz}$, soit $T_e < 25\,\text{ms}$. Le scan du M221 vaut $T_e = 10\,\text{ms}$, donc $f_e = 1/0{,}010 = 100\,\text{Hz} > 40\,\text{Hz}$ ✓ (marge $\times 2{,}5$).

**Étape 3, ce que le carton parcourt pendant T_e.** À $v = 0{,}30\,\text{m/s}$ : $d = 0{,}30 \times 0{,}010 = 0{,}003\,\text{m} = 3\,\text{mm}$. La mesure est donc « fraîche » à 3 mm près.

**Étape 4, le stockage sur 10 ans.** Nombre de secondes : $10 \times 365{,}25 \times 24 \times 3600 = 315\,576\,000\,\text{s}$, donc $315\,576\,000$ mesures de $2\,\text{o}$ : $T = 631\,152\,000\,\text{o} = 631{,}152\,\text{Mo} = 0{,}631152\,\text{Go} \approx 0{,}63\,\text{Go}$ (soit $0{,}5878\,\text{Gio}$ en binaire). Contrôle par l'autre chemin : $631\,152\,000 / 10^6 = 631{,}152\,\text{Mo}$ ✓.

**Étape 5, interpréter.** Le CAN 12 bits découpe 10 V en 4096 niveaux : un écart plus petit que 2,44 mV (2,44 mbar) peut passer inaperçu. Avec $f_e = 100\,\text{Hz}$, on échantillonne 5 fois par période du signal (50 ms) : Shannon est respecté avec marge. Le stockage de 10 ans tient dans moins d'un gigaoctet.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = 12
q_mV = 10000 / 2**n
q_mbar = 10 * 1000 / 2**n
res = 100 / 2**n
print("q =", fr(q_mV, 4), "mV =", fr(q_mbar, 4), "mbar ; resolution =",
      fr(res, 4), "%")
T_e = 10e-3
f_e = 1 / T_e
print("f_e =", fr(f_e, 1), "Hz > 2 f_max =", fr(2 * 20, 1), "Hz ; marge x",
      fr(f_e / 40, 1))
print("carton pendant T_e :", fr(0.30 * T_e * 1000, 1), "mm")
n_s = 10 * 365.25 * 24 * 3600
t_o = 2 * n_s
print("10 ans :", fr(n_s, 0), "mesures x 2 o =", fr(t_o, 0), "o =",
      fr(t_o / 1e6, 3), "Mo =", fr(t_o / 1e9, 6), "Go (", fr(t_o / 2**30, 4),
      "Gio)")
```

![Un signal de 20 Hz oscille entre 0 et 10 V ; des points orange le mesurent toutes les 10 ms, soit 5 mesures par période de 50 ms](img/03-echantillonnage.svg)

**Sur le graphe.**

- **Courbe.** Le signal sinusoïdal $u(t) = 5 + 5\sin(2\pi f_{max} t)$ avec $f_{max} = 20\,\text{Hz}$ : 2 périodes en 100 ms.
- **Pointillés.** Les 11 instants d'échantillonnage, espacés de $T_e = 10\,\text{ms}$ : $f_e = 100\,\text{Hz}$.
- **Interprétation.** 5 échantillons par période ($50\,\text{ms} / 10\,\text{ms}$) : au-dessus des 2 qu'il faut dépasser.

# Pièges classiques

> **Piège classique** : confondre quantum et justesse. Le quantum $q = 2{,}44\,\text{mV}$ est la **résolution** (le plus petit écart visible) ; la **justesse** (erreur d'étalonnage) est une autre grandeur, traitée au chapitre 7. Un CAN très fin peut être faux. **Détection** : deux mots, deux chapitres.

> **Piège n°2** : oublier le facteur 2 de Shannon. $f_e > f_{max}$ est insuffisant : il faut $f_e > 2 f_{max}$, sinon le repliement apparaît. Avec $f_{max} = 50\,\text{Hz}$ et $f_e = 60\,\text{Hz}$, on croirait voir un signal de $60 - 50 = 10\,\text{Hz}$. **Détection** : toujours écrire $2 f_{max}$.

> **Piège n°3** : T_e en ms dans f = 1/T. $f_e = 1/T_e$ exige des secondes : $10\,\text{ms} = 0{,}010\,\text{s}$, donc $f_e = 100\,\text{Hz}$ et non $0{,}1\,\text{Hz}$. **Détection** : convertir avant.

> **Piège n°4** : go décimal contre Gio binaire. $1\,\text{Go} = 10^9\,\text{o}$ mais $1\,\text{Gio} = 2^{30} = 1\,073\,741\,824\,\text{o}$ : $1\,\text{Go} \approx 0{,}931\,\text{Gio}$. Un disque de « 1 To » (10^12 o) fait 0,909 Tio. **Détection** : préciser l'unité (o décimal ou binaire).

> **Piège n°5** : compter les bits comme des octets. 1 o = 8 bits : une trame de 4 o = 32 bits, envoyée en 10 ms, donne $D = 32/0{,}010 = 3200\,\text{bit/s} = 3{,}2\,\text{kbit/s}$, pas 400 bit/s. **Détection** : convertir bits ↔ octets avant le débit.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Quantum d'un CAN 10 bits

**Difficulté : 1/5**

Reprendre le CAN 10 bits de la 3e (0–10 V). Calculer son quantum en mV.

**Solution.** $q = 10/2^{10} = 10/1024 = 0{,}009765625\,\text{V} = 9{,}7656\,\text{mV} \approx 9{,}77\,\text{mV}$ (valeur approchée).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q = 10 / 2**10
print("CAN 10 bits, 0-10 V : q =", fr(q * 1000, 4), "mV (approche",
      fr(q * 1000, 2), "mV)")
```

::: demonstration
**Données.** $U_{max}$ (V), $n$ bits.

**On cherche.** $q$.

**Raisonnement.** Démonstration directe : le CAN partage $[0;U_{max}]$ en $2^n$ intervalles de largeur $q$.

**Conclusion.** $q = U_{max}/2^n$. Analyse d'unités : V / sans unité = V ✓.
:::

## Exercice 2 — CAN 8 bits sur un capteur 4–20 mA, 0–100 bar

**Difficulté : 2/5**

Un capteur 0–100 bar sort en 4–20 mA, numérisé sur 8 bits. Calculer le quantum en µA puis en mbar.

**Solution.** Plage 16 mA : $q = 16/256 = 0{,}0625\,\text{mA} = 62{,}5\,\text{µA}$. En pression : $q = 100/256 = 0{,}390625\,\text{bar} = 390{,}6\,\text{mbar}$ (valeur approchée à 0,1).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q_mA = 16 / 2**8
q_bar = 100 / 2**8
print("CAN 8 bits, 4-20 mA : q =", fr(q_mA * 1000, 1), "uA ; en pression :",
      fr(q_bar * 1000, 1), "mbar")
```

::: demonstration
**Données.** Plage de courant $\Delta I$, plage de pression $\Delta p$, $n$ bits.

**On cherche.** $q_I$ et $q_p$.

**Raisonnement.** Démonstration directe : $q_I = \Delta I/2^n$ ; la correspondance linéaire courant-pression donne $q_p = \Delta p/2^n$.

**Conclusion.** $q_I = \Delta I/2^n$, $q_p = \Delta p/2^n$. Analyse d'unités : mA et bar ✓.
:::

## Exercice 3 — Shannon pour un signal à 50 Hz

**Difficulté : 3/5**

Un capteur de vibrations délivre un signal à $f_{max} = 50\,\text{Hz}$. Quelle fréquence d'échantillonnage faut-il dépasser ? Le scan de 10 ms convient-il ?

**Solution.** Il faut $f_e > 2 \times 50 = 100\,\text{Hz}$, soit $T_e < 10\,\text{ms}$. Le scan de $10\,\text{ms}$ donne exactement $f_e = 100\,\text{Hz}$ : il ne suffit pas. Si les mesures tombent toujours quand le signal passe par zéro, on ne voit rien. Un scan de $4\,\text{ms}$ donne $250\,\text{Hz}$ : il convient.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
f_e_min = 2 * 50
print("f_max = 50 Hz : f_e >", fr(f_e_min, 1), "Hz, soit T_e <",
      fr(1 / f_e_min * 1000, 1), "ms ; scan 10 ms : f_e =", fr(1 / 0.010, 1),
      "Hz")
```

::: demonstration
**Données.** $f_{max}$.

**On cherche.** La valeur que $f_e$ doit dépasser, et la limite de $T_e$.

**Raisonnement.** Démonstration directe : shannon : $f_e > 2 f_{max}$ ; comme $f_e = 1/T_e$, on a $T_e < 1/(2 f_{max})$.

**Conclusion.** $f_e > 2 f_{max}$ et $T_e < 1/(2 f_{max})$. Analyse d'unités : Hz ✓ ; 1/Hz = s ✓.
:::

## Exercice 4 — Période et échantillons

**Difficulté : 4/5**

Le signal de pression a $f_{max} = 20\,\text{Hz}$. Calculer sa période $T = 1/f$, puis le nombre d'échantillons par période avec $T_e = 10\,\text{ms}$. Retrouve-t-on Shannon ?

**Solution.** $T = 1/20 = 0{,}050\,\text{s} = 50\,\text{ms}$ ; échantillons par période : $50/10 = 5 > 2$ ✓. C'est exactement le critère de Shannon réécrit.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T_sig = 1 / 20
print("période du signal 20 Hz :", fr(T_sig * 1000, 1),
      "ms ; echantillons par période :", fr(T_sig / 0.010, 1), "> 2 (Shannon)")
```

::: demonstration
**Données.** $f_{max}$, $T_e$.

**On cherche.** $N = T/T_e$.

**Raisonnement.** Démonstration directe : $T = 1/f_{max}$ ; $N = \dfrac{1/f_{max}}{T_e} = \dfrac{f_e}{f_{max}}$ ; Shannon $f_e > 2 f_{max}$ équivaut à $N > 2$.

**Conclusion.** Échantillonner à $f_e > 2 f_{max}$, c'est prendre plus de 2 points par période. Analyse d'unités : s/s = sans unité ✓.
:::

## Exercice 5 — Débit de la trame d'état

**Difficulté : 3/5**

La trame d'état de la cellule (chapitre 7 de 3e) fait 4 o et est envoyée en 10 ms. Calculer le débit en bit/s puis en kbit/s.

**Solution.** $4\,\text{o} = 32\,\text{bits}$ ; $D = 32/0{,}010 = 3200\,\text{bit/s} = 3{,}2\,\text{kbit/s}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
D = 32 / 0.010
print("trame 4 o = 32 bits en 10 ms : débit =", fr(D, 0), "bit/s =",
      fr(D / 1000, 1), "kbit/s")
```

::: demonstration
**Données.** $N_{bits}$, $t$.

**On cherche.** $D$.

**Raisonnement.** Démonstration directe : $D = N_{bits}/t$.

**Conclusion.** $D = N_{bits}/t$ (bit/s). Analyse d'unités : bit/s ✓.
:::

## Exercice 6 — Un an d'enregistrements

**Difficulté : 4/5**

La cellule enregistre 1 mesure/s (2 o) pendant 1 an (365,25 jours). Calculer la taille en o, Mo et Go.

**Solution.** $n = 365{,}25 \times 24 \times 3600 = 31\,557\,600\,\text{s}$ ; $T = 2 \times 31\,557\,600 = 63\,115\,200\,\text{o} = 63{,}1152\,\text{Mo} = 0{,}0631152\,\text{Go} \approx 0{,}0631\,\text{Go}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n_s = 365.25 * 24 * 3600
t_o = 2 * n_s
print("1 an :", fr(n_s, 0), "s x 2 o =", fr(t_o, 0), "o =", fr(t_o / 1e6, 4),
      "Mo =", fr(t_o / 1e9, 7), "Go")
```

::: demonstration
**Données.** $n$ mesures de $n_o$ octets.

**On cherche.** $T$.

**Raisonnement.** Démonstration directe : $T = n \times n_o$ ; conversions $10^3$, $10^6$, $10^9$.

**Conclusion.** $T = n \, n_o$ (o). Analyse d'unités : sans unité × o = o ✓.
:::

## Exercice 7 — Le capteur quelconque

**Difficulté : 5/5**

Généraliser : CAN de $n$ bits sur une plage $U_{max}$ (ou $\Delta p$), signal à $f_{max}$, échantillonnage $T_e$, enregistrement de $N$ mesures de $n_o$ octets. Donner $q$, la condition de Shannon, et la taille. Application : l'exemple travaillé.

**Solution.** $q = U_{max}/2^n$ ; Shannon : $\dfrac{1}{T_e} > 2 f_{max}$ ; $T = N \, n_o$. Application : $q = 2{,}4414\,\text{mV}$, $f_e = 100 > 40\,\text{Hz}$ ✓, $T = 0{,}631152\,\text{Go}$. **Ouverture** : la résolution du CAN ne dit rien de la justesse — étalonnage au chapitre 7.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n, U, f_max, T_e = 12, 10, 20, 10e-3
q = U / 2**n
f_e = 1 / T_e
print("q =", fr(q * 1000, 4), "mV ; f_e =", fr(f_e, 1), "Hz > 2 f_max =",
      fr(2 * f_max, 1), "Hz : Shannon OK, marge x", fr(f_e / (2 * f_max), 1))
```

::: demonstration
**Données.** $n$, $U_{max}$, $f_{max}$, $T_e$, $N$, $n_o$.

**On cherche.** $q$, condition de Shannon, $T$.

**Raisonnement.** Démonstration directe : découpage en $2^n$ niveaux ; Shannon ; produit direct.

**Conclusion.** $q = U_{max}/2^n$ ; $f_e = 1/T_e > 2 f_{max}$ ; $T = N n_o$. Analyse d'unités : V ✓, Hz ✓, o ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de niveaux donnent 12 bits ?
2. Quelle cadence faut-il pour un signal de 20 Hz ?
3. Une mesure fine est-elle forcément juste ?
4. Combien de bits compte une trame de 4 octets ?
5. Quelle fréquence correspond à une mesure toutes les 10 ms ?

**Solution**

1. $2^{12} = 4\,096$. À revoir : [Exemple travaillé](#exemple-travaille).
2. Plus de 40 mesures par seconde. À revoir : [Le quantum du CAN et le théorème de Shannon](#le-quantum-du-can-et-le-theoreme-de-shannon).
3. Non. Un capteur mal réglé donne une valeur fine mais fausse. À revoir : [Pièges classiques](#pieges-classiques).
4. $4 \times 8 = 32$ bits. À revoir : [Exercice 5 — Débit de la trame d'état](#exercice-5-debit-de-la-trame-d-etat).
5. $1/0{,}010 = 100\,\text{Hz}$. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Chaîne d'information : capteur → conditionnement → CAN → API → communication.
- Quantum : $q = U_{max}/2^n$ ; résolution $= 1/2^n$ ($0{,}0244\,\%$ pour 12 bits).
- Shannon : $f_e > 2 f_{max}$ ; avec le scan de $10\,\text{ms}$, $f_e = 100\,\text{Hz}$.
- Stockage : $1\,\text{Go} = 10^9\,\text{o}$ (décimal) contre $1\,\text{Gio} = 2^{30}\,\text{o}$ (binaire, CEI). 10 ans de mesures = $0{,}631152\,\text{Go}$.
- Fil rouge : capteur 0–10 bar → CAN 12 bits : $q = 2{,}44\,\text{mV} = 2{,}44\,\text{mbar}$ ; trame 4 o en 10 ms → $3{,}2\,\text{kbit/s}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Quantum du CAN | $q = U_{max}/2^n$ | V ou unité du mesurande | Exemple, ex. 1, 2 |
| Condition de Shannon | $f_e = 1/T_e > 2 f_{max}$ | Hz | Exemple, ex. 3, 4 |
| Débit d'une trame | $D = N_{bits}/t$ | bit/s | Ex. 5 |
| Taille d'un enregistrement | $T = N \times n_o$ | o, ko, Mo, Go | Ex. 6, 7 |
| Conversion ms → s | $10\,\text{ms} = 0{,}010\,\text{s}$ | s | Piège 3 |

# Ressources et liens

## Sources du cours

- [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : échantillonnage, nombre de bits et débit, p. 24 et 71 à 75.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Analog-to-Digital Conversion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Electronic/adc.html) : conversion analogique-numérique.
- [National Institute of Standards and Technology, *Prefixes for binary multiples*, en anglais](https://physics.nist.gov/cuu/Units/binary.html) : kilooctets et kibioctets.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : hertz et volt.

## Vidéos et liens

- [Signaux et codage en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) · [objets communicants en 3e](../../college/technologie-3eme/08-objets-communicants-iot.md)
- [Cours — théorème de Shannon, échantillonnage (recherche YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+Shannon+%C3%A9chantillonnage+cours)
