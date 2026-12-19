---
id: Timmy-MAT-3EM-APRO-001
titre: Algorithmique et programmation : séquences, conditions, boucles
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, algorithmique, programmation, Scratch, Python, séquence, si-alors-sinon, boucle pour, boucle tant que, variables, vitesse de coupe]
ordre: 14
resume: Un algorithme est une suite finie d'instructions exécutées dans l'ordre. En programmation (Scratch ou Python) : séquence, variables et affectation, condition si-alors-sinon, boucles pour et tant que. À l'atelier GMP : calculer la fréquence de rotation N = 1000 Vc/(πD) et le nombre de passes d'usinage.
---

> **Fil rouge 5 (calcul & automatisation)** · **Vient de** : [rotation](13-transformations-rotation.md) (ch. 13, formules à programmer) et tous les chapitres de calcul (01–13) · **Sert à** : 2de : algorithmique (complexité, tris, dichotomie), Python, NSI

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : séquences, variables, affectation, instructions conditionnelles, boucles bornées (pour) et non bornées (tant que), lecture/écriture

# Ce que la notion représente

## Un algorithme : une recette exécutée dans l'ordre

Un **algorithme** est une suite finie d'instructions précises, exécutées **dans l'ordre** du début à la fin. Un **programme** est un algorithme écrit dans un langage de programmation (Scratch, Python). Chaque instruction fait une chose : lire une valeur, calculer, afficher, tester, répéter.

![Organigramme : lire Vc et D, calculer N = 1000 × Vc / (π × D), afficher N en tr/min ; avec Vc = 120 m/min et D = 40 mm, N = 955 tr/min](img/algo-organigramme.svg)

::: facile
Un algorithme = suite finie d'instructions, exécutées dans l'ordre.
Programme = algorithme écrit en Scratch ou Python.
Lire → calculer → afficher.
:::

## Variables et affectation

Une **variable** est une « boîte » étiquetée qui contient une valeur. L'**affectation** `x <- 5` (ou `x = 5` en Python) met la valeur 5 dans la boîte `x` : l'ancienne valeur est écrasée. `a = 5` puis `b = a + 3` donne `b = 8` ; puis `a = b - 2` donne `a = 6`.

::: facile
Variable = boîte étiquetée. Affectation : x = 5 (Python) ou x ← 5 (pseudo-code).
L'affectation écrase l'ancienne valeur : x = x + 1 augmente x de 1.
:::

## Condition si-alors-sinon

**Si** une condition est vraie, on exécute un bloc ; **sinon** un autre. Exemple : une note $n$ au brevet blanc — si $n \geq 10$, « reçu », sinon « ajourné » ; on affine avec plusieurs seuils (16, 14, 12, 10) pour la mention.

::: facile
si condition alors ... sinon ...
En Python : if n >= 10 : ... else : ...
Les seuils de mention : 16 très bien, 14 bien, 12 assez bien, 10 passable.
:::

## Boucles pour et tant que (les mêmes structures programmées sur l'automate : [programmation et robotique](../technologie-3eme/09-programmation-robotique.md))

Une **boucle** répète un bloc d'instructions. **Boucle pour** : on sait combien de fois (répéter 10 fois, pour i allant de 1 à 10). **Boucle tant que** : on répète tant qu'une condition est vraie (tant que $2^N < 1000$...). Attention à la **boucle infinie** : si la condition ne devient jamais fausse.

![Boucle tant que pour calculer S = 1 + 2 + ... + 10 : S ← 0, i ← 1, tant que i ≤ 10 faire S ← S + i puis i ← i + 1 ; à la fin S = 55](img/algo-boucle.svg)

::: facile
pour i allant de 1 à 10 : ... (boucle bornée, Python : for i in range(1, 11))
tant que condition : ... (boucle non bornée, Python : while condition)
La boucle s'arrête quand la condition devient fausse.
:::

## À l'atelier GMP : passes d'usinage

Pour usiner un arbre de diamètre brut 30 mm au diamètre final 24 mm avec des passes de 2 mm, on répète la passe tant que le diamètre reste supérieur à 24 : les diamètres sont 30, 28, 26, 24 mm, soit **3 passes**.

![Barres des diamètres (brut 30 mm, puis 28, 26, 24 mm après chaque passe) ; N = (30 − 24)/2 = 3 passes de 2 mm](img/algo-passes.svg)

::: facile
Nombre de passes : N = (D0 − Df) / profondeur de passe.
30 mm → 24 mm par passes de 2 mm : N = 3 passes.
:::

# Les formules

| Structure | Pseudo-code | Python | Rôle |
|---|---|---|---|
| Affectation | `x <- 5` | `x = 5` | mettre une valeur dans une variable |
| Lecture | `Lire n` | `n = float(input())` | demander une valeur à l'utilisateur |
| Affichage | `Afficher S` | `print(S)` | afficher une valeur |
| Condition | `si n >= 10 alors ... sinon ...` | `if n >= 10: ... else: ...` | choisir un bloc selon un test |
| Boucle bornée | `pour i allant de 1 à 10 faire ...` | `for i in range(1, 11): ...` | répéter un nombre connu de fois |
| Boucle non bornée | `tant que i <= 10 faire ...` | `while i <= 10: ...` | répéter tant que la condition est vraie |

Formules atelier programmables :

| Calcul | Formule | Unités |
|---|---|---|
| Fréquence de rotation | $N = \frac{1000\,V_c}{\pi D}$ | $V_c$ en m/min, $D$ en mm → N en tr/min |
| Nombre de passes | $N_{passes} = \frac{D_0 - D_f}{p}$ | diamètres en mm, passe $p$ en mm |
| Somme des entiers | $S = 1 + 2 + \dots + n = \frac{n(n+1)}{2}$ | sans unité |
| Vitesse de coupe (SI) | $V_c = \pi D N$ | D en m, N en tr/s → Vc en m/s |

## Le regard du Système international

En algorithmique, les grandeurs du SI se retrouvent dans les programmes : le **temps** se mesure en **secondes** (comme le temps de réponse de la [chaîne d'information](../technologie-3eme/03-chaine-information.md), en ms) (symbole s, unité SI de base, BIPM, [SI](https://www.bipm.fr/fr/publications/si-brochure/)), la **fréquence** en **hertz** (Hz = 1/s : 1 tr/min = 1/60 Hz). Un programme qui tourne « en boucle » consomme du temps machine : une boucle de $n$ itérations de durée $t$ chacune dure $n \times t$ secondes. Côté atelier, la formule $N = \frac{1000 V_c}{\pi D}$ mélange m/min et mm : en SI strict, $V_c$ en m/s et $D$ en m donnent $N$ en tr/s, puis on convertit en tr/min ($\times 60$).

| Grandeur | Unité SI | Symbole | Lien avec le programme |
|---|---|---|---|
| Temps | seconde | s | durée d'exécution = n itérations × t |
| Fréquence | hertz | Hz | 1 tr/min = 1/60 Hz |
| Vitesse de coupe | mètre par seconde | m/s | $V_c = \pi D N$ (D en m, N en tr/s) |
| Fréquence de rotation | tr/min (usage) ou tr/s = Hz | tr/min | $N = 1000 V_c/(\pi D)$ |

::: facile
Programme = séquence d'instructions (lire, calculer, afficher, tester, répéter).
Python : x = 5 ; if ... else ... ; for i in range(1, 11) ; while ...
Atelier : N = 1000 Vc/(πD) tr/min ; N_passes = (D0 − Df)/p.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
  A["3e ch.13<br/>Rotation : formules"] --> B["3e ch.14<br/>Algorithmique : on programme les formules"]
  C["3e ch.01-12<br/>Tous les calculs"] --> B
  B --> D["2de / NSI : tris, dichotomie, complexité"]
```

Tous les chapitres 01–13 donnaient des formules à appliquer à la main ; ici on les **programme** : la rotation du chapitre 13 (tourner un point de $\alpha$), la vitesse de coupe $N = 1000 V_c/(\pi D)$, le nombre de passes d'usinage. La boucle « tant que » du chapitre 9 (intervalle de fluctuation simulé 200 fois) se retrouve ici avec `while`.

# Exemple travaillé

**Énoncé (atelier GMP).** On fraise un arbre en acier avec une fraise de diamètre $D = 40$ mm. La vitesse de coupe recommandée est $V_c = 120$ m/min. Écrire le programme qui calcule la fréquence de rotation $N$ de la broche (en tr/min).

**Étape 1 — écrire la formule.** $V_c = \pi D N$, donc $N = \frac{1000\,V_c}{\pi D}$ avec $V_c$ en m/min et $D$ en mm (le facteur 1000 convertit m ↔ mm).

**Étape 2 — préparer les variables.** `Vc = 120` (m/min) ; `D = 40` (mm).

**Étape 3 — calculer.** `N = 1000 * Vc / (math.pi * D)` = $\frac{1000 \times 120}{\pi \times 40} = \frac{3000}{\pi} \approx 954,93$ tr/min.

**Étape 4 — afficher et arrondir.** On règle la broche à **955 tr/min** (arrondi à l'entier supérieur, jamais en dessous pour respecter $V_c$).

**Étape 5 — contrôler en SI.** En SI strict : $V_c = 120$ m/min $= 2$ m/s et $D = 0,040$ m ; $N = V_c/(\pi D) = 2/(\pi \times 0,04) = 15,9155$ tr/s, soit $15,9155 \times 60 = 954,93$ tr/min ✓.

```python run
import math
Vc, D = 120.0, 40.0                    # m/min et mm
N = 1000 * Vc / (math.pi * D)          # chemin 1 : formule atelier
print(f"N = {N:.4f} tr/min -> reglage {math.ceil(N)} tr/min")
# chemin 2 : SI strict (m, m/s, tr/s) puis conversion en tr/min
Vc_si = Vc / 60.0                      # m/s
D_si = D / 1000.0                      # m
N_s = Vc_si / (math.pi * D_si)         # tr/s
print(f"contre-vérif SI : N = {N_s:.4f} tr/s = {N_s*60:.4f} tr/min")
```

![Organigramme du programme : lire Vc et D, calculer N = 1000 × Vc/(π × D), afficher N ; Vc = 120 m/min, D = 40 mm donnent N = 3000/π ≈ 954,93 tr/min, réglé à 955 tr/min](img/algo-organigramme.svg)

**Sur le graphe.** On lit la recette de haut en bas : deux lectures, un calcul, un affichage — quatre instructions, exécutées dans l'ordre.

# Pièges classiques

> **Piège 1 — confondre = et ←.** En pseudo-code, `x <- 5` est une affectation ; `x = 5` en Python aussi. Mais `x = x + 1` se lit « mettre dans x l'ancien x plus 1 » : en maths ce serait faux, en programmation c'est correct **Détection :** en programmation, `x = x + 1` signifie « ancien x plus 1 » (affectation), pas une égalité mathématique.

> **Piège 2 — oublier les unités dans la formule atelier.** $N = \frac{1000 V_c}{\pi D}$ exige $V_c$ en m/min et $D$ en **mm**. Avec $D = 0,04$ (en m) au lieu de 40 (en mm), on obtient 954930 tr/min : absurde. Le contrôle en SI (étape 5) détecte l'erreur **Détection :** dans $N = 1000 V_c/(\pi D)$, $V_c$ en m/min et $D$ en mm ; un ordre de grandeur absurde dénonce l'unité oubliée.

> **Piège 3 — boucle infinie.** `while i <= 10:` sans jamais augmenter `i` dans le corps boucle indéfiniment. Toujours modifier la variable du test dans le corps **Détection :** dans une boucle `while`, la variable du test doit être modifiée dans le corps, sinon boucle infinie.

> **Piège 4 — off-by-one sur range.** En Python, `range(1, 11)` va de 1 à **10 inclus** (le 11 est exclu) : 10 valeurs. `range(10)` va de 0 à 9. Pour 1..10, écrire `range(1, 11)` **Détection :** `range(1, 11)` va de 1 à 10 inclus (11 exclu) ; `range(10)` va de 0 à 9.

> **Piège 5 — confondre boucle pour et tant que.** `for` quand on connaît le nombre de répétitions ; `while` quand on connaît la condition d'arrêt (ex. : tant que le diamètre > cote finale, usiner une passe) **Détection :** `for` quand on connaît le nombre de répétitions, `while` quand on connaît la condition d'arrêt.

# Exercices corrigés

## Exercice 1 (×1)

**Énoncé.** On exécute en séquence : `a = 5`, puis `b = a + 3`, puis `a = b - 2`, puis `print(a)`. Quelle valeur s'affiche ? Donner la trace des variables.

**Solution.** Trace : après `a = 5` → a = 5 ; après `b = a + 3` → b = 8 ; après `a = b - 2` → a = 6. Le programme affiche **6**.

::: demonstration
Trace : $(a;b) = (5;-) \to (5;8) \to (6;8)$ ; affichage : $a = 6$.
:::

```python run
a = 5
b = a + 3
print(f"apres b = a + 3 : a = {a}, b = {b}")
a = b - 2
print(f"apres a = b - 2 : a = {a}, b = {b}")
print(f"affichage final : {a}")
```

## Exercice 2 (×2)

**Énoncé.** Écrire un programme Python qui calcule $S = 1 + 2 + \dots + 10$ avec une boucle `for`, puis avec une boucle `while`. Quelle valeur affiche-t-il ?

**Solution.** Les deux programmes affichent $S = 55$. Avec la formule $\frac{n(n+1)}{2} = \frac{10 \times 11}{2} = 55$ ✓.

::: demonstration
Boucle : $S = \sum_{i=1}^{10} i = 55$ ; formule : $\frac{n(n+1)}{2} = \frac{10 \times 11}{2} = 55$.
:::

```python run
S = 0
for i in range(1, 11):          # chemin 1 : boucle for, i de 1 a 10 inclus
    S = S + i
print(f"boucle for : S = {S}")
S2 = 0
i = 1
while i <= 10:                  # chemin 2 : boucle while
    S2 = S2 + i
    i = i + 1
print(f"boucle while : S = {S2}")
print(f"formule n(n+1)/2 = {10*11//2}")
```

## Exercice 3 (×3)

**Énoncé.** Un programme attribue une mention selon la note $n$ : si $n \geq 16$ « très bien », sinon si $n \geq 14$ « bien », sinon si $n \geq 12$ « assez bien », sinon si $n \geq 10$ « passable », sinon « ajourné ». Quelle mention pour $n = 12,5$ ? Et pour $n = 9,5$ ?

**Solution.** Pour $n = 12,5$ : $12,5 < 16$, $12,5 < 14$, mais $12,5 \geq 12$ → « **assez bien** ». Pour $n = 9,5$ : tous les seuils échouent sauf... $9,5 < 10$ → « **ajourné** ».

::: demonstration
$n = 12,5$ : $12,5 \geq 12$ et $12,5 < 14$ donc mention « assez bien » ; $n = 9,5 < 10$ donc « ajourné ».
:::

```python run
def mention(n):
    if n >= 16: return "tres bien"
    elif n >= 14: return "bien"
    elif n >= 12: return "assez bien"
    elif n >= 10: return "passable"
    else: return "ajourne"
print(f"n = 12,5 -> {mention(12.5)}")
print(f"n = 9,5  -> {mention(9.5)}")
# contre-vérif : seuils testés un par un
for n in (12.5, 9.5):
    seuils = [(16, "tres bien"), (14, "bien"), (12, "assez bien"), (10, "passable")]
    m = next((txt for s, txt in seuils if n >= s), "ajourne")
    print(f"contre-vérif n = {n} -> {m}")
```

## Exercice 4 (×4, pivot atelier)

**Énoncé.** On usine un arbre de diamètre brut $D_0 = 30$ mm au diamètre final $D_f = 24$ mm, par passes de $p = 2$ mm. Écrire un programme qui calcule le nombre de passes et affiche la liste des diamètres après chaque passe.

**Solution.** $N_{passes} = (30 - 24)/2 = 3$ passes ; diamètres : 30, 28, 26, 24 mm.

![Barres des diamètres (brut 30 mm, puis 28, 26, 24 mm après chaque passe) — 3 passes de 2 mm](img/algo-passes.svg)

::: demonstration
$N_{passes} = \frac{D_0 - D_f}{p} = \frac{30-24}{2} = 3$ ; diamètres : $30, 28, 26, 24$ mm.
:::

```python run
D0, Df, p = 30.0, 24.0, 2.0
N = (D0 - Df) / p                       # chemin 1 : formule
print(f"N passes = {N:.0f}")
d = D0
liste = []
while d > Df:                           # chemin 2 : boucle tant que
    liste.append(d)
    d = d - p
liste.append(Df)
print("diamètres :", [f"{v:.0f}" for v in liste], "mm")
print(f"contre-vérif : {len(liste)-1} passes effectives")
```

## Exercice 5 (×4, pivot atelier)

**Énoncé.** On perce avec un forêt de diamètre $D = 25$ mm à la vitesse de coupe $V_c = 90$ m/min. Calculer la fréquence de rotation $N$ de la broche en tr/min (formule atelier, puis contrôle en SI strict).

**Solution.** $N = \frac{1000 \times 90}{\pi \times 25} = \frac{3600}{\pi} \approx 1145,92$ tr/min, réglée à **1146 tr/min**. Contrôle SI : $V_c = 1,5$ m/s, $D = 0,025$ m, $N = 1,5/(\pi \times 0,025) = 19,0986$ tr/s $= 1145,92$ tr/min ✓.

::: demonstration
$N = \frac{1000 V_c}{\pi D} = \frac{3600}{\pi} \approx 1145,92$ tr/min ; en SI : $N = \frac{V_c/60}{\pi D/1000} \times 60 = 1145,92$ tr/min.
:::

```python run
import math
Vc, D = 90.0, 25.0
N = 1000 * Vc / (math.pi * D)                    # chemin 1 : formule atelier
print(f"N = {N:.4f} tr/min -> reglage {math.ceil(N)} tr/min")
# chemin 2 : SI strict
N_s = (Vc/60.0) / (math.pi * (D/1000.0))         # tr/s
print(f"contre-vérif SI : {N_s:.4f} tr/s = {N_s*60:.4f} tr/min")
```

## Exercice 6 (×4)

**Énoncé.** On cherche le plus petit entier $N$ tel que $2^N \geq 1000$ (même puissance de 2 que le codage sur $k$ bits : [signaux et codage de l'information](../technologie-3eme/07-signaux-codage-information.md)). Écrire une boucle `while` qui le trouve, et donner la valeur de $N$ et de $2^N$.

**Solution.** La boucle incrémente $N$ tant que $2^N < 1000$ : elle s'arrête à $N = 10$ car $2^{10} = 1024 \geq 1000$ (et $2^9 = 512 < 1000$).

::: demonstration
$N = 10$ car $2^9 = 512 < 1000 \leq 1024 = 2^{10}$.
:::

```python run
N = 0
while 2**N < 1000:          # tant que la condition est vraie
    N = N + 1
print(f"N = {N} | 2^N = {2**N}")
# contre-vérif : puissance juste inférieure
print(f"2^(N-1) = {2**(N-1)} < 1000 <= {2**N} = 2^N")
```

## Exercice 7 (×5, généralisation)

**Énoncé.** (a) Montrer que $S = 1 + 2 + \ldots + n = \frac{n(n+1)}{2}$. (b) Écrire un programme général `somme(n)` avec une boucle, et vérifier pour $n = 10$ puis $n = 100$ que la boucle et la formule donnent le même résultat.

**Solution.** (a) On écrit $S$ à l'endroit et à l'envers : $2S = (1+n) + (2+(n-1)) + \ldots + (n+1) = n \times (n+1)$ (n termes égaux à $n+1$), donc $S = \frac{n(n+1)}{2}$. (b) Pour $n = 10$ : boucle = 55, formule = $\frac{10 \times 11}{2} = 55$ ✓. Pour $n = 100$ : boucle = 5050, formule = $\frac{100 \times 101}{2} = 5050$ ✓.

::: demonstration
$2S = n \times (n+1)$ (n termes égaux à $n+1$) donc $S = \frac{n(n+1)}{2}$ ; tests : $n=10$ donne 55, $n=100$ donne 5050 (boucle = formule).
:::

```python run
def somme_boucle(n):
    S = 0
    for i in range(1, n + 1):
        S = S + i
    return S
def somme_formule(n):
    return n * (n + 1) // 2
for n in (10, 100):
    b, f = somme_boucle(n), somme_formule(n)
    print(f"n = {n} : boucle = {b} | formule = {f} | ecart = {abs(b-f)}")
```

# Ce qu'il faut retenir

- Un **algorithme** est une suite finie d'instructions exécutées dans l'ordre ; un **programme** l'écrit en Scratch ou Python.
- **Affectation** : `x = 5` (Python), `x <- 5` (pseudo-code) ; `x = x + 1` incrémente.
- **Condition** : `if ... else ...` (si-alors-sinon) ; **boucles** : `for i in range(1, 11)` (bornée), `while condition:` (non bornée — penser à modifier la variable du test).
- Atelier GMP : fréquence de rotation $N = \frac{1000 V_c}{\pi D}$ (Vc en m/min, D en mm) ; nombre de passes $N_p = \frac{D_0 - D_f}{p}$.
- Somme des entiers : $1 + 2 + \ldots + n = \frac{n(n+1)}{2}$.
- Unités SI en jeu : temps en s, fréquence en Hz (1 tr/min = 1/60 Hz), vitesse de coupe en m/s.

# Récapitulatif / antisèche

| Structure | Pseudo-code | Python |
|---|---|---|
| Affectation | `x <- 5` | `x = 5` |
| Affichage | `Afficher S` | `print(S)` |
| Condition | `si c alors A sinon B` | `if c: A else: B` |
| Boucle bornée | `pour i de 1 à 10 faire ...` | `for i in range(1, 11): ...` |
| Boucle non bornée | `tant que c faire ...` | `while c: ...` |

| Formule atelier | Expression | Unités |
|---|---|---|
| Fréquence de rotation | $N = 1000 V_c / (\pi D)$ | Vc m/min, D mm → tr/min |
| Nombre de passes | $N_p = (D_0 - D_f)/p$ | mm |
| Somme 1..n | $S = n(n+1)/2$ | — |

# Ressources et liens

- Programme de mathématiques cycle 4, classe de 3e : [éduscol — enseigner au cycle 4](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- Scratch (programmation par blocs) : [scratch.mit.edu](https://scratch.mit.edu/)
- Python : [python.org](https://www.python.org/) · [France-IOI](https://france-ioi.org/)
- Unités SI (seconde, hertz) : [BIPM — brochure SI](https://www.bipm.fr/fr/publications/si-brochure/)
- Chapitre précédent : [transformations, rotation](13-transformations-rotation.md) · [probabilités](09-probabilites-fluctuation.md)
- Annuaire des ressources du parcours : [ressources](../../mathematiques/parcours/ressources.md)
- Exercices d'entraînement : [Mathovore 3e — algorithmique](https://mathovore.fr/scratch-logiciel-de-creation-dalgorithme-en-ligne)
