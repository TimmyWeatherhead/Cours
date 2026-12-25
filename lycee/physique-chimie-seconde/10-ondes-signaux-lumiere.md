---
id: Timmy-PHY-2DE-OSIG-001
titre: Ondes et signaux périodiques ; la lumière et les couleurs
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, onde, signal périodique, période T, fréquence f = 1/T, hertz, longueur d'onde, célérité, ultrasons, spectre visible, synthèse additive, soustractive]
ordre: 10
resume: Un signal périodique se répète à l'identique au bout de la période T (en s) ; sa fréquence f = 1/T (en hertz, Hz = s⁻¹). Une onde se propage à la célérité c ; sa longueur d'onde λ = c/f = c·T (en m). Son : c = 340 m/s ; lumière : c = 3,00×10⁸ m/s, spectre visible de 400 à 800 nm. Les couleurs s'additionnent (écrans : synthèse additive RVB) ou se soustraient (pigments : synthèse soustractive CMJ).
---

> **Fil rouge 2 (grandeurs & mesures SI) et 1 (proportionnalité)** · **Vient de** : [mouvement : v = d/Δt](07-mouvement-referentiels-vitesse.md) · [signaux et codage — 3e technologie](../../college/technologie-3eme/07-signaux-codage-information.md) · **Sert à** : [électricité : signaux U(t), E = P·t](11-electricite-courant-continu.md) · capteurs à ultrasons (projets)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Ondes et signaux » : signal sonore périodique, fréquence et période, vitesse de propagation d'un signal sonore, vitesse de la lumière, spectres d'émission, longueur d'onde

> **Au-delà du programme** · la relation $\lambda = c/f$ et les synthèses additive et soustractive des couleurs sont au programme de la spécialité de première.

**À la fin de ce cours, vous saurez :**

- passer de la période à la fréquence (exercice 1) ;
- calculer une longueur d'onde (exercices 2 et 6) ;
- lire un spectre de la lumière visible (exercice 3) ;
- mesurer une distance par écho (exercice 4) ;
- prévoir un mélange de couleurs et généraliser (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Signal périodique : période et fréquence

Un capteur de présence de l'atelier émet un signal qui se répète à l'identique toutes les $T = 20\,ms$ : c'est un signal **périodique** de **période** $T$ (en secondes). Sa **fréquence** est le nombre de périodes par seconde :

$$f = \frac{1}{T} \qquad \text{(f en hertz, } 1\,Hz = 1\,s^{-1}\text{)}$$

$T = 20\,ms = 0{,}020\,s$ donne $f = 1/0{,}020 = 50\,Hz$.

::: facile
La période T se mesure en secondes (s).
La fréquence f = 1/T se mesure en hertz (Hz).
1 kHz = 1000 Hz et 1 ms = 0,001 s.
Plus T est court, plus f est grand.
:::

## Onde : longueur d'onde et célérité

Une onde (son, lumière, ultrason) se propage à la **célérité** $c$ (m/s). Entre deux crêtes successives, la distance est la **longueur d'onde** $\lambda$ : l'onde avance de $\lambda$ pendant une période $T$, donc :

$$\lambda = c \times T = \frac{c}{f} \qquad \text{(en m)}$$

Son dans l'air : $c = 340\,m/s$ ; lumière dans le vide (et l'air) : $c = 3{,}00 \times 10^{8}\,m/s$.

![Sinusoïde périodique : une longueur d'onde λ = 8,5 mm entre deux crêtes et une période T = 25,0 µs pour un ultrason de 40 kHz (c = 340 m/s) ; λ = c/f = c·T](img/10-onde-lambda.svg)

::: facile
La longueur d'onde est la distance entre 2 crêtes.
Elle se note λ et se mesure en mètres.
La célérité est la vitesse de l'onde.
Relation : λ = v / f.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Période | $T$ | — | s |
| Fréquence | $f$ | $f = \dfrac{1}{T}$ | Hz = s⁻¹ |
| Longueur d'onde | $\lambda$ | $\lambda = \dfrac{c}{f} = c\,T$ | m |
| Célérité | $c$ | $c = \lambda\,f$ | m/s |
| Distance (écho) | $d$ | $d = \dfrac{c\,\Delta t}{2}$ | m |

## Le regard du Système international

Le **hertz (Hz)** est l'unité SI dérivée de fréquence : $1\,Hz = 1\,s^{-1}$. Conversions usuelles avant le calcul : $1\,kHz = 10^3\,Hz$ ; $1\,ms = 10^{-3}\,s$ ; $1\,µs = 10^{-6}\,s$ ; $1\,nm = 10^{-9}\,m$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $f = 1/T$ | 1 / s | Hz = s⁻¹ ✓ |
| $\lambda = c/f$ | (m/s) / (1/s) = m/s × s | m ✓ |
| $c = \lambda f$ | m × s⁻¹ | m/s ✓ |
| $d = c\Delta t/2$ | (m/s) × s | m ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["7 · v = d/Δt"] --> B["10 · Ondes :<br/>T, f = 1/T, λ = c/f"]
    S["Signaux TOR, codage<br/>(3e techno, ch. 7)"] --> B
    B --> C["11 · Électricité :<br/>U(t) périodique, f = 1/T"]
    B --> D["Capteurs à ultrasons,<br/>spectroscopie (projets)"]
```

La célérité $c = \lambda f$ généralise $v = d/\Delta t$ du chapitre 7 (ici, $d = \lambda$ et $\Delta t = T$). Les capteurs de la chaîne d'information (3e technologie) émettent des signaux périodiques — d'où le besoin de mesurer T et f.

# Exemple travaillé

**Le télémètre à ultrasons du portail de l'atelier.** Le capteur émet des ultrasons à $f = 40\,kHz$ et reçoit l'écho réfléchi par un carton après $\Delta t = 5{,}0\,ms$. Quelle distance sépare le capteur du carton ? Quelle est la longueur d'onde émise ? Et pour une lumière orangée ($\lambda = 600\,nm$), quelle fréquence ?

**Étape 1, convertir.** $f = 40\,kHz = 40 000\,Hz$ ; $\Delta t = 5{,}0\,ms = 5{,}0 \times 10^{-3}\,s$ ; $\lambda = 600\,nm = 600 \times 10^{-9}\,m = 6{,}00 \times 10^{-7}\,m$.

**Étape 2, la distance (aller-retour).** Le son fait l'aller-retour en $\Delta t$ : $d = c\,\Delta t/2 = 340 \times 5{,}0 \times 10^{-3}/2 = 0{,}85\,m$. **Chemin 2** : $d = \lambda \times (f\,\Delta t)/2$ (nombre de longueurs d'onde) — même résultat ✓.

**Étape 3, la longueur d'onde des ultrasons.** $T = 1/f = 1/40 000 = 25{,}0\,µs$ ; $\lambda = c/f = 340/40 000 = 8{,}5 \times 10^{-3}\,m = 8{,}5\,mm$.

**Étape 4, la lumière orangée.** $f = c/\lambda = 3{,}00 \times 10^{8} / 6{,}00 \times 10^{-7} = 5{,}00 \times 10^{14}\,Hz$ ; $T = 1/f = 2{,}0 \times 10^{-15}\,s = 2{,}0\,fs$ (femtoseconde).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
c_son, c_lum = 340.0, 3.00e8
f = 40000.0
T = 1 / f
print("ultrason 40 kHz : T = 1/f =", fr(T * 1e6, 1), "µs ; λ = c/f =",
      fr_sci(c_son / f), "m =", fr(c_son / f * 1000, 1), "mm")
dt = 5.0e-3
d = c_son * dt / 2
print("écho après Δt = 5,0 ms : d = c.Δt/2 =", fr(d, 3), "m")
lam = 600e-9
fv = c_lum / lam
print("lumière λ = 600 nm : f = c/λ =", fr_sci(fv), "Hz ; T = 1/f =",
      fr_sci(1 / fv), "s")
```

![Télémètre à ultrasons : le capteur émet à 40 kHz, l'écho revient après Δt = 5,0 ms, le carton est à d = c·Δt/2 = 0,85 m ; λ = 8,5 mm](img/10-echo-ultrasons.svg)

![Spectre visible de 400 nm (violet, f = 7,50×10¹⁴ Hz) à 800 nm (rouge, f = 3,75×10¹⁴ Hz) ; f(600 nm) = 5,00×10¹⁴ Hz ; synthèse additive RVB](img/10-spectre-visible.svg)

**Sur le graphe.**

- **Télémètre.** L'aller-retour du « bip » ultrasonore dure 5,0 ms : la distance est la moitié du trajet, 0,85 m.
- **Spectre.** Le visible va de 400 nm (violet, haute fréquence 7,50×10¹⁴ Hz) à 800 nm (rouge, basse fréquence 3,75×10¹⁴ Hz). Entre les deux, l'orangé à 600 nm vaut 5,00×10¹⁴ Hz.
- **Couleurs.** **Rouge + Vert + Bleu = blanc** (additif, écran) ; en pigments, Cyan + Magenta + Jaune = noir (soustractif).
- **Interprétation.** λ = c/f : à célérité fixée, haute fréquence = petite longueur d'onde (violet) et inversement (rouge).

**Étape 5, interpréter.** Les ultrasons (λ = 8,5 mm) « voient » des détails de quelques mm — d'où leur usage pour mesurer des distances. En échographie, on prend des fréquences bien plus élevées, de quelques mégahertz, pour voir des détails plus fins.

# Pièges classiques

> **Piège classique** : confondre T et f. $T$ est une durée (s), $f = 1/T$ un nombre de périodes par seconde (Hz). T = 20 ms → f = 50 Hz, pas 0,02 Hz. **Détection** : convertir ms en s avant.

> **Piège n°2** : oublier le /2 de l'écho. Le signal fait l'aller-retour : $d = c\,\Delta t/2$, pas $c\,\Delta t$. **Détection** : 0,85 m et pas 1,70 m.

> **Piège n°3** : nm, µm, ms mal convertis. $1\,nm = 10^{-9}\,m$, $1\,µs = 10^{-6}\,s$, $1\,ms = 10^{-3}\,s$, $1\,kHz = 10^3\,Hz$. **Détection** : écrire la conversion avant le calcul (fil 2).

> **Piège n°4** : mélanger célérité du son et de la lumière. Son : 340 m/s ; lumière : 3,00×10⁸ m/s (près d'un million de fois plus vite). **Détection** : quel milieu, quelle onde ?

> **Piège n°5** : confondre synthèse additive et soustractive. Additive (lumières, écrans) : R+V+B = blanc. Soustractive (pigments, peintures) : C+M+J = noir. **Détection** : on additionne des lumières ou on superpose des filtres.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Fréquence et période

**Difficulté : 1/5**

1. Un signal a pour période T = 20 ms. Calculer f.
2. T = 2,0 ms → f ?
3. Le la3 a pour fréquence 440 Hz. Calculer sa période en ms.

**Solution.** 1. $T = 0{,}020\,s$ → $f = 1/0{,}020 = 50{,}0\,Hz$. 2. $f = 1/0{,}002 = 500\,Hz$. 3. $T = 1/440 = 2{,}2727 \times 10^{-3}\,s = 2{,}27\,ms$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("T = 20 ms -> f = 1/T =", fr(1 / 0.020, 1), "Hz")
print("T = 2,0 ms -> f =", fr(1 / 0.002, 0), "Hz")
print("f = 440 Hz (la3) -> T = 1/f =", fr(1 / 440 * 1000, 2), "ms")
```

::: demonstration
**Données.** Période $T$ (en s).

**On cherche.** $f$.

**Raisonnement.** Démonstration directe : définition : $f$ = nombre de périodes par seconde = $1/T$.

**Conclusion.** $f = 1/T$. Analyse d'unités : 1/s = Hz ✓.
:::

## Exercice 2 — Longueur d'onde

**Difficulté : 2/5**

1. Un son de f = 1000 Hz se propage dans l'air (c = 340 m/s). Calculer λ.
2. Une lumière a λ = 600 nm. Calculer f (c = 3,00×10⁸ m/s).

**Solution.** 1. $\lambda = c/f = 340/1000 = 0{,}340\,m$. 2. $f = 3{,}00 \times 10^{8}/6{,}00 \times 10^{-7} = 5{,}00 \times 10^{14}\,Hz$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
c_son, c_lum = 340.0, 3.00e8
print("son 1000 Hz : λ = c/f =", fr(c_son / 1000, 3), "m")
print("lumière 600 nm : f = c/λ =", fr_sci(c_lum / 600e-9), "Hz")
```

::: demonstration
**Données.** Célérité $c$, fréquence $f$ (ou longueur d'onde $\lambda$).

**On cherche.** $\lambda$ (ou $f$).

**Raisonnement.** Démonstration directe : L'onde avance de $\lambda$ en une période $T = 1/f$ : $c = \lambda/T = \lambda f$, donc $\lambda = c/f$ et $f = c/\lambda$.

**Conclusion.** $\lambda = c/f$ ; $f = c/\lambda$. Analyse d'unités : (m/s)/(1/s) = m ; (m/s)/m = 1/s = Hz ✓.
:::

## Exercice 3 — Lecture du spectre

**Difficulté : 3/5**

Sur le graphe du spectre visible :

1. Lire la fréquence de la lumière de λ = 600 nm.
2. Quelles sont les fréquences extrêmes (400 nm et 800 nm) ?

**Solution.** 1. $f = 5{,}00 \times 10^{14}\,Hz$. 2. Violet (400 nm) : $7{,}50 \times 10^{14}\,Hz$ ; rouge (800 nm) : $3{,}75 \times 10^{14}\,Hz$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
c = 3.00e8
for lam_nm in (400, 600, 800):
    print("λ =", lam_nm, "nm -> f = c/λ =", fr_sci(c / (lam_nm * 1e-9)), "Hz")
```

::: demonstration
**Données.** Spectre visible : $\lambda$ entre 400 et 800 nm ; $c = 3{,}00 \times 10^8\,m/s$.

**On cherche.** $f(\lambda)$.

**Raisonnement.** Démonstration directe : $f = c/\lambda$ : f est inversement proportionnelle à λ (fil 1, hyperbole).

**Conclusion.** $f(400\,nm) = 7{,}50 \times 10^{14}\,Hz$ ; $f(800\,nm) = 3{,}75 \times 10^{14}\,Hz$. Analyse d'unités : Hz ✓.
:::

## Exercice 4 — Pivot SI inter-matières : distance mesurée par écho

**Difficulté : 4/5**

Le capteur à ultrasons (lien [chaîne d'information, 3e technologie](../../college/technologie-3eme/03-chaine-information.md)) émet à 40 kHz. Un écho revient après $\Delta t = 12\,ms$. Calculer la distance au carton (c = 340 m/s), en remontant la formule $d = c\,\Delta t/2$ (méthode [équations 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)). Vérifier avec l'exemple (5,0 ms → 0,85 m).

**Solution.** $d = 340 \times 12 \times 10^{-3}/2 = 2{,}04\,m$. Vérification : pour 5,0 ms, $d = 0{,}85\,m$ ✓ (exemple travaillé).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
c = 340.0
for dt_ms in (5.0, 12.0):
    print("Δt =", fr(dt_ms, 1), "ms -> d = c.Δt/2 =",
          fr(c * dt_ms * 1e-3 / 2, 2), "m")
```

::: demonstration
**Données.** Célérité $c$, durée aller-retour $\Delta t$.

**On cherche.** La distance $d$.

**Raisonnement.** Démonstration directe : le trajet total vaut $c\,\Delta t$ (aller + retour), donc la distance à l'objet est la moitié : $d = c\,\Delta t/2$.

**Conclusion.** $d = c\,\Delta t/2$. Analyse d'unités : (m/s) × s = m ✓.
:::

## Exercice 5 — Synthèses des couleurs

**Difficulté : 2/5**

1. En synthèse **additive** (écran), que donne Rouge + Bleu ? Et R + V + B ?
2. En synthèse **soustractive** (peinture), quelles sont les trois couleurs primaires ? Que donne C + M + J ?

**Solution.** 1. R + B = magenta ; R + V + B = blanc. 2. Cyan, Magenta, Jaune ; C + M + J = noir (elles absorbent tout).

```python run
add = {("R", "V"): "jaune", ("R", "B"): "magenta", ("V", "B"): "cyan"}
for (a, b), res in add.items():
    print(a, "+", b, "=", res, "(additif)")
print("R + V + B = blanc (additif) ; C + M + J = noir (soustractif, pigments)")
```

::: demonstration
**Données.** Lumières colorées (additif) ou pigments (soustractif).

**On cherche.** Les mélanges.

**Raisonnement.** Démonstration directe : additif : on additionne les intensités lumineuses ; les trois primaires R, V, B sommées donnent le blanc. Soustractif : chaque pigment absorbe sa complémentaire ; C+M+J absorbent tout → noir.

**Conclusion.** Additif : R+V=jaune, R+B=magenta, V+B=cyan, R+V+B=blanc. Soustractif : primaires C, M, J ; C+M+J=noir. Analyse d'unités : — (couleurs).
:::

## Exercice 6 — Tableau T, f, λ

**Difficulté : 3/5**

Compléter le tableau :

| Signal | T | f | λ |
|---|---|---|---|
| ultrason 40 kHz | ? | 40 kHz | ? |
| la3 440 Hz (son) | ? | 440 Hz | ? |
| lumière rouge | — | ? | 700 nm |
| lumière violette | — | ? | 400 nm |

**Solution.** Ultrason : T = 25,0 µs, λ = 8,5 mm. La3 : T = 2,27 ms, λ = 0,7727 m. Rouge : f = 4,2857×10¹⁴ Hz (≈ 4,29×10¹⁴). Violet : f = 7,5000×10¹⁴ Hz.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
c_son, c_lum = 340.0, 3.00e8
rows = [("ultrason 40 kHz", "T = 25,0 µs", "λ = 8,5 mm"),
        ("la3 440 Hz", "T = 2,27 ms", "λ = " + fr(c_son / 440, 4) + " m"),
        ("rouge 700 nm", "f = " + fr_sci(c_lum / 700e-9), "λ = 700 nm"),
        ("violet 400 nm", "f = " + fr_sci(c_lum / 400e-9), "λ = 400 nm")]
for a, b, c in rows:
    print(a, "|", b, "|", c)
```

::: demonstration
**Données.** $c$ (célérité), $f$ ou $\lambda$ ou $T$.

**On cherche.** Les trois grandeurs.

**Raisonnement.** Démonstration directe : $f = 1/T$, $\lambda = c/f = cT$ : deux relations lient T, f, λ.

**Conclusion.** $T = 1/f$ ; $\lambda = c/f$. Analyse d'unités : s, m, Hz ✓.
:::

## Exercice 7 — Généralisation littérale : l'onde périodique

**Difficulté : 5/5**

1. Pour une onde de célérité $c$, de période $T$, de fréquence $f$ et de longueur d'onde $\lambda$, établir les relations entre ces quatre grandeurs.
2. Application : ultrason 40 kHz dans l'air ; lumière 600 nm dans le vide.
3. Ouverture vers le chapitre 11 : en électricité, une tension alternative a une fréquence f = 50 Hz (secteur) : calculer sa période T.

**Solution.**

1. $f = 1/T$ ; $c = \lambda/T = \lambda f$ (donc $\lambda = c/f = cT$).
2. Ultrason : T = 25,0 µs, λ = 8,5 mm, c = 340 m/s (vérifié : λ·f = 8,5×10⁻³ × 40 000 = 340 ✓). Lumière : f = 5,00×10¹⁴ Hz, T = 2,0 fs, c = 3,00×10⁸ m/s ✓.
3. $T = 1/50 = 0{,}020\,s = 20\,ms$ (chapitre 11).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def fr_sci(x, nd=4):
    import math
    e = int(math.floor(math.log10(abs(x)) + 1e-12))
    return fr(x / 10.0**e, nd) + "×10^" + str(e)
c = 340.0
f, T = 40000.0, 1 / 40000.0
lam = c * T
print("v = λ.f =", fr(lam * f, 1), "m/s = c (cohérent : λ = c·T = c/f)")
print("exemple : λ =", fr(lam * 1000, 1), "mm, f =", fr(f, 0), "Hz, T =",
      fr(T * 1e6, 1), "µs")
```

::: demonstration
**Données.** Onde de célérité $c$, période $T$.

**On cherche.** $f$ et $\lambda$.

**Raisonnement.** Démonstration directe : en une période $T$, l'onde avance de $\lambda$ à la vitesse $c$ : $c = \lambda/T$. Et $f = 1/T$ par définition.

**Conclusion.** $f = 1/T$, $c = \lambda f$, $\lambda = cT = c/f$. Analyse d'unités : m × s⁻¹ = m/s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un signal se répète toutes les 10 ms. Quelle est sa fréquence ?
2. Pourquoi divise-t-on par 2 dans la mesure par écho ?
3. Du violet ou du rouge, lequel a la plus grande longueur d'onde ?
4. Que donnent les lumières rouge, verte et bleue superposées ?
5. Quelle est la longueur d'onde d'un son de 340 Hz dans l'air ?

**Solution**

1. $1/0{,}010 = 100\,Hz$. À revoir : [Signal périodique : période et fréquence](#signal-periodique-periode-et-frequence).
2. Parce que le signal fait l'aller et le retour. À revoir : [Exercice 4 — Pivot SI inter-matières : distance mesurée par écho](#exercice-4-pivot-si-inter-matieres-distance-mesuree-par-echo).
3. Le rouge : environ 700 nm contre 400 nm. À revoir : [Exercice 3 — Lecture du spectre](#exercice-3-lecture-du-spectre).
4. Du blanc : c'est la synthèse additive. À revoir : [Exercice 5 — Synthèses des couleurs](#exercice-5-syntheses-des-couleurs).
5. $340/340 = 1\,m$. À revoir : [Exercice 2 — Longueur d'onde](#exercice-2-longueur-d-onde).

## L'essentiel

- **Période** T (s), **fréquence** $f = 1/T$ (Hz = s⁻¹) ; conversions : ms, µs, kHz avant le calcul.
- **Longueur d'onde** : $\lambda = c/f = c\,T$ (m) ; célérité : son 340 m/s, lumière 3,00×10⁸ m/s.
- **Télémétrie** : écho après $\Delta t$ → $d = c\,\Delta t/2$.
- **Spectre visible** : 400 nm (violet, 7,50×10¹⁴ Hz) à 800 nm (rouge, 3,75×10¹⁴ Hz) ; $f = c/\lambda$.
- **Couleurs** : additif RVB (écrans, blanc = R+V+B) ; soustractif CMJ (pigments, noir = C+M+J).

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Fréquence | $f = 1/T$ | Hz | Ex. 1 |
| Longueur d'onde | $\lambda = c/f = cT$ | m | Exemple, ex. 2 |
| Célérité | $c = \lambda f$ | m/s | Ex. 7 |
| Distance par écho | $d = c\Delta t/2$ | m | Exemple, ex. 4 (pivot) |
| Fréquence de la lumière | $f = c/\lambda$ (λ en m) | Hz | Ex. 3, 6 |
| Mélanges de couleurs | additif RVB / soustractif CMJ | — | Ex. 5 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : signaux périodiques, vitesse de propagation et spectres.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Traveling Wave Relationship » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/wavrel.html) : relation entre vitesse, longueur d'onde et fréquence.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Spectral Colors » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/vision/specol.html) : longueurs d'onde de la lumière visible.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Additive Color Mixing » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/vision/addcol.html) : synthèse additive et soustractive.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Signaux et codage de l'information — 3e technologie](../../college/technologie-3eme/07-signaux-codage-information.md)
- [Chaîne d'information, capteurs — 3e technologie](../../college/technologie-3eme/03-chaine-information.md)
- [Équations : remonter une formule — 3e maths](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)
