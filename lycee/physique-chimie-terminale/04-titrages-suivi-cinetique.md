---
id: Timmy-PHY-TLE-TSUI-001
titre: Titrages avancés et suivi cinétique des réactions
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, titrage, équivalence, pH-métrie, conductimétrie, cinétique, vitesse de réaction, temps de demi-réaction]
ordre: 4
resume: Un titrage dose une espèce en solution : à l'équivalence, C_A·V_E/a = C_B·V_B/b. La courbe pH = f(V) montre un saut de pH à V_E et pH = pKa à la demi-équivalence d'un acide faible ; la courbe σ = f(V) d'un titrage conductimétrique change de pente à V_E. Le suivi cinétique (courbe x(t), méthode des tangentes, temps de demi-réaction t₁/₂) mesure la vitesse volumique v = (1/V)·dx/dt d'une réaction, par exemple pour régler le bain de décapage d'une cellule de palettisation.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [équilibres chimiques](03-equilibres-chimiques.md) · [cinétique chimique (1re)](../physique-chimie-premiere/04-cinetique-chimique.md) · [acides, bases, pH, titrage (1re)](../physique-chimie-premiere/03-acides-bases-ph-pka-titrage.md) · **Sert à** : [électricité RLC et résonance (fil 5, échanges d'énergie)](09-electricite-rlc-resonance.md) · [bilans thermodynamiques](10-thermodynamique-bilans.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Constitution et transformations de la matière » : titrage avec suivi pH-métrique et conductimétrique, loi de Kohlrausch, vitesse volumique, temps de demi-réaction, loi de vitesse d'ordre 1, facteurs cinétiques

**À la fin de ce cours, vous saurez :**

- exploiter une équivalence (exercices 1 et 2) ;
- trouver un volume équivalent par conductimétrie (exercice 3) ;
- relier temps de demi-réaction et constante de vitesse (exercice 4) ;
- calculer une vitesse volumique (exercices 5 et 6) ;
- régler la durée d'un décapage (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Doser par titrage : atteindre l'équivalence

Un **titrage** dose une espèce inconnue (le **titré**, volume $V_B$, concentration $C_B$ inconnue) à l'aide d'une solution de concentration connue (le **titrant**, $C_A$), versée progressivement. L'**équivalence** est atteinte quand les réactifs ont été introduits dans les proportions stœchiométriques de l'équation-bilan :

$$\frac{C_A \, V_E}{a} = \frac{C_B \, V_B}{b}$$

On repère l'équivalence sur une courbe de suivi : **saut de pH** en pH-métrie, **rupture de pente** en conductimétrie. Le titrage est destructif pour l'échantillon mais très précis.

![1. Courbe de titrage pH-métrique pH = f(V) : saut de pH à V_E = 16,0 mL ; à la demi-équivalence (8,0 mL), pH = pKa = 4,8. 2. Courbe conductimétrique σ = f(V) : deux droites qui se coupent à V_E](img/04-titrage-courbes.svg)

À l'atelier GMP, on titre le bain de décapage de la cellule de palettisation pour vérifier sa concentration en acide avant chaque série de pièces.

::: facile
Un titrage dose une espèce inconnue.
On verse une solution de concentration connue.
À l'équivalence, les réactifs sont en proportions stœchiométriques.
Le saut de pH ou la rupture de pente repère l'équivalence.
Le suivi cinétique mesure la vitesse d'une réaction.
:::

## Suivre une réaction dans le temps

Le **suivi cinétique** consiste à mesurer une grandeur (pH, conductivité σ, volume de gaz, absorbance) à intervalles réguliers pour tracer la courbe $x(t)$ de l'avancement. La **vitesse volumique de réaction** vaut :

$$v = \frac{1}{V} \frac{\mathrm{d}x}{\mathrm{d}t}$$

Elle se lit graphiquement : pente de la tangente à $x(t)$ divisée par $V$. Le **temps de demi-réaction** $t_{1/2}$ est la durée au bout de laquelle l'avancement vaut la moitié de sa valeur finale : $x(t_{1/2}) = x_f/2$.

::: facile
On mesure une grandeur à intervalles réguliers.
On trace une courbe en fonction du temps.
Une pente forte signale une réaction rapide.
La pente diminue quand les réactifs s'épuisent.
À la demi-réaction, la moitié du chemin est faite.
:::

> **À retenir** : l'équivalence d'un titrage se repère sur un saut de pH ou une rupture de pente, et donne $C_B$ par $C_A V_E/a = C_B V_B/b$. La vitesse volumique $v = (1/V)\,\mathrm{d}x/\mathrm{d}t$ se lit à la tangente de $x(t)$, et $t_{1/2}$ vérifie $x(t_{1/2}) = x_f/2$.

# Les formules

## Relation à l'équivalence d'un titrage

Pour $a\,A + b\,B \rightarrow$ produits, à l'équivalence les réactifs sont consommés dans les proportions stœchiométriques :

$$\frac{n_A(\text{versé})}{a} = \frac{n_B(\text{initial})}{b} \qquad \text{donc} \qquad \frac{C_A \, V_E}{a} = \frac{C_B \, V_B}{b}$$

**Ce que cela représente.**

- **Données.** La concentration $C_A$ du titrant, le volume $V_E$ versé à l'équivalence, le volume $V_B$ du titré, les coefficients $a$ et $b$.
- **Méthode.** On isole la concentration cherchée : $C_B = \dfrac{b \, C_A \, V_E}{a \, V_B}$ ([remonter une formule, maths de 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)).
- **Résultat.** $C_B$ en mol/L (même unité que $C_A$).
- **Unités.** (mol/L × L)/L = mol/L ✓.

::: demonstration La relation d'équivalence
**Données.** Équation-bilan $a\,A + b\,B \rightarrow$ produits ; à l'équivalence, $n_A/a = n_B/b$.

**On cherche.** La relation entre $C_A$, $V_E$, $C_B$, $V_B$.

**Raisonnement.** Démonstration directe : à l'équivalence, il n'y a plus ni A ni B en excès ; les quantités introduites sont exactement dans le rapport $a/b$.
**Étape 1, définition.** $n_A(\text{versé}) = a\, x_E$ et $n_B(\text{initial}) = b\, x_E$ avec le même avancement $x_E$.

:::: calcul De l'égalité des rapports à la concentration
- [4] $n_A = C_A V_E$ et $n_B = C_B V_B$.
- [3] $\dfrac{C_A V_E}{a} = \dfrac{C_B V_B}{b} = x_E$.
- [2] On isole $C_B$ : $C_B = \dfrac{b}{a} \times \dfrac{C_A V_E}{V_B}$.
- [1] $C_B = \dfrac{b\, C_A\, V_E}{a\, V_B}$.
::::

**Conclusion.** $\dfrac{C_A V_E}{a} = \dfrac{C_B V_B}{b}$ à l'équivalence (unité : mol de chaque côté ✓).

**Source.** [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf)
:::

## Vitesse volumique de réaction : v = (1/V)·dx/dt

$$v = \frac{1}{V}\frac{\mathrm{d}x}{\mathrm{d}t} \qquad \text{et} \qquad v_{\text{apparition}}(P) = \frac{\mathrm{d}[P]}{\mathrm{d}t}$$

**Ce que cela représente.**

- **Données.** La courbe d'avancement $x(t)$ du système, de volume $V$.
- **Résultat.** $v$ en mol·L⁻¹·s⁻¹ : pente de la tangente à $x(t)$ à la date $t$, divisée par $V$.
- **Interprétation.** $v$ diminue au cours du temps (les réactifs s'épuisent) ; $v = 0$ à l'état final.
- **Unités.** (1/L) × (mol/s) = mol·L⁻¹·s⁻¹ ✓.

## Temps de demi-réaction et loi d'ordre 1

$$x(t_{1/2}) = \frac{x_f}{2} \qquad \text{pour une réaction d'ordre 1 :} \qquad x(t) = x_f\left(1 - e^{-kt}\right) \quad \text{donc} \quad t_{1/2} = \frac{\ln 2}{k}$$

**Ce que cela représente.**

- **Données.** La courbe $x(t)$, ou la constante de vitesse $k$ (en s⁻¹) d'une réaction d'ordre 1.
- **Résultat.** $t_{1/2}$ en s, indépendant de la concentration initiale pour un ordre 1.
- **Interprétation.** Au bout de $t_{1/2}$, la moitié de l'avancement final est atteinte ; la vitesse vaut $v = k\,(x_f - x)/V$.
- **Unités.** ln 2 / (s⁻¹) = s ✓.

## Loi de Kohlrausch (titrage conductimétrique)

La conductivité d'une solution vaut :

$$\sigma = \sum_i \lambda_i \, |z_i| \, c_i$$

**Ce que cela représente.**

- **Données.** Les conductivités molaires ioniques $\lambda_i$ (en S·m²·mol⁻¹), les charges $z_i$ et les concentrations $c_i$ (mol/m³) de tous les ions.
- **Résultat.** $\sigma$ en S/m.
- **Interprétation.** Avant l'équivalence, l'ion titré est remplacé par l'ion titrant (pente d'une droite). Après, les ions titrants s'accumulent (autre pente) : la courbe $\sigma = f(V)$ est formée de **deux demi-droites** qui se coupent en $V_E$.
- **Unités.** (S·m²·mol⁻¹) × (mol/m³) = S/m ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $V_E$ | volume de titrant versé à l'équivalence (L ou mL) | 16,0 mL de soude |
| $C_B$ | concentration du titré (mol/L) | bain de vinaigre à 0,080 mol/L |
| $v$ | vitesse volumique (mol·L⁻¹·s⁻¹) | décapage : 2,5×10⁻³ mol·L⁻¹·s⁻¹ |
| $t_{1/2}$ | temps de demi-réaction (s) | 280 s pour le bain de décapage |
| $k$ | constante de vitesse, ordre 1 (s⁻¹) | k = ln2/t₁/₂ = 2,5×10⁻³ s⁻¹ |
| $\sigma$ | conductivité (S/m) | bain : 0,42 S/m avant équivalence |
| $\lambda_i$ | conductivité molaire ionique (S·m²·mol⁻¹) | λ(H₃O⁺) = 35,0×10⁻³ S·m²·mol⁻¹ |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont le siemens par mètre ($1\ \text{S/m} = 1\ \text{A·V}^{-1}\text{·m}^{-1} = 1\ \text{kg}^{-1}\text{·m}^{-3}\text{·s}^{3}\text{·A}^{2}$) et le mol·m⁻³·s⁻¹ pour les vitesses volumiques. Le litre n'est pas une unité SI : $1\ \text{L} = 10^{-3}\ \text{m}^3$, donc $1\ \text{mol/L} = 10^{3}\ \text{mol/m}^3$.

**Exemple — le bain de décapage de la cellule de palettisation.** Le bain a un volume $V = 10{,}0\ \text{L}$ et une concentration $C = 0{,}10\ \text{mol/L}$ en HCl. On convertit **avant** de calculer : $V = 10{,}0 \times 10^{-3}\ \text{m}^3 = 0{,}0100\ \text{m}^3$ et $C = 0{,}10 \times 10^{3} = 100\ \text{mol/m}^3$. Quantité d'acide : $n = C \times V = 100 \times 0{,}0100 = 1{,}0\ \text{mol}$. Si la vitesse volumique mesurée vaut $v = 2{,}5 \times 10^{-3}\ \text{mol·L}^{-1}\text{·s}^{-1}$, en SI : $v = 2{,}5 \times 10^{-3} \times 10^{3} = 2{,}5\ \text{mol·m}^{-3}\text{·s}^{-1}$. **Vérification** : $v = \dfrac{1}{V}\dfrac{\mathrm{d}x}{\mathrm{d}t}$, donc $\dfrac{\mathrm{d}x}{\mathrm{d}t} = v \times V = 2{,}5 \times 0{,}0100 = 0{,}025\ \text{mol/s}$ ✓ (cohérent avec $v = 2{,}5 \times 10^{-3}$ mol/L/s dans 10 L).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\dfrac{C_A V_E}{a} = \dfrac{C_B V_B}{b}$ | $C$ en mol/L, $V$ en L | (mol/L) × L = mol des deux côtés ✓ |
| $v = \dfrac{1}{V}\dfrac{\mathrm{d}x}{\mathrm{d}t}$ | $V$ en L (ou m³), $x$ en mol, $t$ en s | mol/(m³·s) = mol·m⁻³·s⁻¹ ✓ |
| $t_{1/2} = \ln 2/k$ | $k$ en s⁻¹ | 1/(s⁻¹) = s ✓ |
| $\sigma = \sum \lambda_i \,\lvert z_i \rvert \, c_i$ | $\lambda$ en S·m²·mol⁻¹, $c$ en mol/m³ | (S·m²·mol⁻¹) × (mol/m³) = S/m ✓ |
| $x(t) = x_f(1 - e^{-kt})$ | $k$ en s⁻¹, $t$ en s | kt sans unité, $x$ en mol ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Dans $\sigma = \sum \lambda_i |z_i| c_i$, les concentrations doivent être en mol/m³ si $\lambda$ est en S·m²·mol⁻¹ (sinon convertir : $0{,}10\ \text{mol/L} = 100\ \text{mol/m}^3$). Convertir **avant** de calculer, jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Équilibre, K_a<br/>(chap. 3)"] --> B["Titrage acide-base<br/>pH à l'équivalence"]
    C["Cinétique (1re)<br/>vitesse de réaction"] --> D["Suivi cinétique<br/>x(t), t₁/₂"]
    B --> E["Conductimétrie<br/>σ = f(V)"]
    D --> F["Facteurs cinétiques<br/>T, concentration, catalyseur"]
    E --> G["Énergie d'activation<br/>(chap. 10)"]
```

Le [chapitre 3](03-equilibres-chimiques.md) donnait $K_a$ et le pH à l'équilibre ; ce chapitre l'utilise : à la demi-équivalence d'un titrage d'acide faible, $pH = pK_a$. En première, la [cinétique chimique](../physique-chimie-premiere/04-cinetique-chimique.md) a introduit la vitesse de réaction ; ici on la mesure proprement sur $x(t)$.

Ce cours sert à contrôler les bains de la cellule de palettisation (titrage avant usage). Il sert aussi à régler la température du bain pour accélérer le décapage, en lien avec les bilans d'énergie du [chapitre 10](10-thermodynamique-bilans.md).

# Exemple travaillé

**Titrer le bain de vinaigre (acide éthanoïque) de l'atelier.** On prélève $V_B = 20{,}0\ \text{mL}$ de bain, qu'on titre par une solution de soude (hydroxyde de sodium) à $C_A = 0{,}10\ \text{mol/L}$. La courbe pH-métrique donne un saut de pH pour $V_E = 16{,}0\ \text{mL}$, et on lit $pH = 4{,}8$ à la demi-équivalence $V = 8{,}0\ \text{mL}$. Calculer la concentration $C_B$ du bain et vérifier le $pK_a$ lu.

![1. Courbe pH = f(V) du titrage : pH initial 3,0 ; demi-équivalence à 8,0 mL avec pH = pKa = 4,8 ; saut de pH à V_E = 16,0 mL (méthode des tangentes parallèles) ; pH final 12,0. 2. Relation d'équivalence : C_A·V_E = C_B·V_B, d'où C_B = 0,10 × 16,0/20,0 = 0,080 mol/L](img/04-exemple-titrage.svg)

**Étape 1, convertir les volumes.** $V_B = 20{,}0\ \text{mL} = 0{,}0200\ \text{L}$ ; $V_E = 16{,}0\ \text{mL} = 0{,}0160\ \text{L}$.

**Étape 2, appliquer la relation d'équivalence** (coefficients 1:1, $CH_3COOH + OH^- \rightarrow CH_3COO^- + H_2O$) :

$$C_B = \frac{C_A \, V_E}{V_B} = \frac{0{,}10 \times 0{,}0160}{0{,}0200} = 0{,}080\ \text{mol/L}$$

**Étape 3, lire le pKa.** À la demi-équivalence, $[CH_3COOH] = [CH_3COO^-]$, donc $pH = pK_a + \log_{10}(1) = pK_a = 4{,}8$ ✓ (cohérent avec le [chapitre 3](03-equilibres-chimiques.md)).

**Étape 4, vérifier.** La masse d'acide éthanoïque dans le prélèvement : $n_B = C_B V_B = 0{,}080 \times 0{,}0200 = 1{,}6 \times 10^{-3}$ mol, et $n_A = C_A V_E = 0{,}10 \times 0{,}0160 = 1{,}6 \times 10^{-3}$ mol ✓ (mêmes quantités à l'équivalence).

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

C_A, V_E_mL, V_B_mL = 0.10, 16.0, 20.0
V_E, V_B = V_E_mL / 1000, V_B_mL / 1000     # conversion mL -> L avant le calcul
C_B = C_A * V_E / V_B
print("C_B = C_A.V_E/V_B =", fr(C_B, 3), "mol/L")
print("verif : n_A =", fr(C_A * V_E, 5), "mol = n_B =", fr(C_B * V_B, 5),
      "mol")
print("demi-equivalence : pH = pKa = 4,8 (lu sur la courbe)")
```

**Sur le schéma.**

- **Interprétation.** La courbe pH = f(V) (panneau 1) monte de pH 3,0 à 12,0 avec un saut vertical centré en $V_E = 16{,}0\ \text{mL}$ (méthode des deux tangentes parallèles). Le point de demi-équivalence à $V = 8{,}0\ \text{mL}$ se lit à $pH = 4{,}8 = pK_a$ ✓. Le panneau 2 rappelle la relation $C_A V_E = C_B V_B$ qui donne $C_B = 0{,}080\ \text{mol/L}$.

# Pièges classiques

> **Piège classique** : confondre équivalence et demi-équivalence. L'équivalence ($V_E$) est le saut de pH, où $n_A = n_B$ ; la demi-équivalence ($V_E/2$) est où $pH = pK_a$ pour un acide faible. **Détection** : la méthode des tangentes parallèles centre le saut en $V_E$ ; $pK_a$ se lit à $V_E/2$, pas au saut.

> **Piège n°2** : calculer $C_B = C_A V_E / V_B$ avec des volumes en mL d'un côté et en L de l'autre. Avec $V_E = 16{,}0$ mL et $V_B = 0{,}0200$ L, on trouverait $C_B = 0{,}10 \times 16{,}0/0{,}0200 = 80$ mol/L, absurde. **Détection** : convertir tous les volumes dans la même unité **avant** le calcul ($V_E = 0{,}0160$ L), d'où $C_B = 0{,}080$ mol/L.

> **Piège n°3** : lire la vitesse de réaction comme la pente de la sécante entre deux points éloignés, ou confondre $v$ et $\mathrm{d}x/\mathrm{d}t$. La vitesse volumique est la pente de la **tangente** à $x(t)$ à la date voulue, divisée par $V$. **Détection** : tracer la tangente, mesurer son coefficient directeur (mol/s), puis diviser par $V$ (L).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Concentration d'un titré

**Difficulté : 1/5**

On titre $V_B = 25{,}0\ \text{mL}$ d'une solution d'acide chlorhydrique par de la soude à $C_A = 0{,}050\ \text{mol/L}$. L'équivalence est à $V_E = 20{,}0\ \text{mL}$. Calculer $C_B$ (coefficients 1:1).

**Solution**

$$C_B = \frac{C_A \, V_E}{V_B} = \frac{0{,}050 \times 20{,}0}{25{,}0} = 0{,}040\ \text{mol/L}$$

(les volumes en mL sont dans le même rapport que des L : $20{,}0/25{,}0 = 0{,}80$ ; $0{,}050 \times 0{,}80 = 0{,}040$ ✓).

::: demonstration
**Données.** $C_A = 0{,}050\ \text{mol/L}$ ; $V_E = 20{,}0\ \text{mL}$ ; $V_B = 25{,}0\ \text{mL}$ ; coefficients 1:1.

**On cherche.** $C_B$.

**Raisonnement.** Démonstration directe : relation d'équivalence $C_A V_E = C_B V_B$.

**Conclusion.** $C_B = 0{,}040\ \text{mol/L}$. Unités : (mol/L × mL)/mL = mol/L ✓.
:::

```python run
C_A, V_E, V_B = 0.050, 20.0, 25.0     # mol/L, mL, mL (meme unite : le rapport suffit)
print("C_B = C_A.V_E/V_B =", format(C_A * V_E / V_B, ".3f").replace(".", ","),
      "mol/L")
```

## Exercice 2 — pKa lu sur une courbe de titrage

**Difficulté : 2/5**

Sur la courbe de titrage pH-métrique d'un acide faible par la soude, le saut de pH a lieu à $V_E = 24{,}0\ \text{mL}$. Quel volume correspond à la demi-équivalence, et quelle valeur du pH y lit-on ?

**Solution**

La demi-équivalence est à $V = V_E/2 = 12{,}0\ \text{mL}$ ; on y lit $pH = pK_a$ (car $[AH] = [A^-]$). Si la courbe donne $pH = 4{,}8$ en ce point, alors $pK_a = 4{,}8$.

::: demonstration
**Données.** $V_E = 24{,}0\ \text{mL}$ ; à la demi-équivalence $[AH] = [A^-]$.

**On cherche.** $V_{1/2}$ et le pH lu.

**Raisonnement.** Démonstration directe : définition de la demi-équivalence et relation $pH = pK_a + \log([A^-]/[AH])$ ([chapitre 3](03-equilibres-chimiques.md)).

**Conclusion.** $V_{1/2} = 12{,}0\ \text{mL}$ ; $pH = pK_a$ en ce point.
:::

```python run
V_E = 24.0
print("V demi-equivalence = V_E/2 =", V_E / 2, "mL ;  pH lu = pKa")
```

## Exercice 3 — Titrage conductimétrique : trouver V_E

**Difficulté : 3/5**

On titre $V_B = 100{,}0\ \text{mL}$ d'acide chlorhydrique par de la soude à $C_A = 0{,}10\ \text{mol/L}$. La courbe $\sigma = f(V)$ est formée de deux demi-droites :

- avant équivalence : $\sigma = 4{,}2 - 0{,}30\,V$ (avec $V$ en mL, $\sigma$ en mS/cm) ;
- après équivalence : $\sigma = -1{,}3 + 0{,}25\,V$.

Trouver $V_E$ (intersection) et calculer $C_B$. Interpréter la diminution de σ avant l'équivalence.

**Solution**

Intersection : $4{,}2 - 0{,}30\,V_E = -1{,}3 + 0{,}25\,V_E$. On regroupe : $5{,}5 = 0{,}55\,V_E$, donc $V_E = 10{,}0\ \text{mL}$.

$$C_B = \frac{C_A V_E}{V_B} = \frac{0{,}10 \times 10{,}0}{100{,}0} = 0{,}010\ \text{mol/L}$$

Avant l'équivalence, les ions H₃O⁺ très mobiles (λ = 35,0×10⁻³ S·m²·mol⁻¹) sont remplacés par des ions Na⁺ moins mobiles : σ diminue ✓.

::: demonstration
**Données.** Deux demi-droites σ(V) ; $C_A = 0{,}10\ \text{mol/L}$ ; $V_B = 100{,}0\ \text{mL}$.

**On cherche.** $V_E$ et $C_B$.

**Raisonnement.** Démonstration directe : égalité des deux expressions en $V_E$ (intersection), puis relation d'équivalence.

**Conclusion.** $V_E = 10{,}0\ \text{mL}$ ; $C_B = 0{,}010\ \text{mol/L}$. Unités : mL, mol/L ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# 4.2 - 0.30*V = -1.3 + 0.25*V
V_E = (4.2 + 1.3) / (0.30 + 0.25)
C_B = 0.10 * V_E / 100.0
print("V_E =", fr(V_E, 1), "mL ;  C_B =", fr(C_B, 3), "mol/L")
```

## Exercice 4 — Temps de demi-réaction et constante de vitesse

**Difficulté : 3/5**

Le suivi cinétique d'une réaction d'ordre 1 donne la courbe $x(t)$ ; on lit $x_f = 1{,}0\ \text{mol}$ et $t_{1/2} = 280\ \text{s}$ (instant où $x = 0{,}50\ \text{mol}$). Calculer la constante de vitesse $k$ et l'avancement à $t = 600\ \text{s}$.

**Solution**

$$k = \frac{\ln 2}{t_{1/2}} = \frac{0{,}693}{280} = 2{,}48 \times 10^{-3}\ \text{s}^{-1}$$

$$x(600) = x_f\left(1 - e^{-kt}\right) = 1{,}0 \times \left(1 - e^{-2{,}48 \times 10^{-3} \times 600}\right) = 1 - e^{-1{,}488} = 1 - 0{,}226 = 0{,}774\ \text{mol}$$

Vérification : $k t_{1/2} = \ln 2$ → $x(t_{1/2}) = x_f(1 - e^{-\ln 2}) = x_f/2$ ✓.

::: demonstration
**Données.** Ordre 1 ; $x_f = 1{,}0$ mol ; $t_{1/2} = 280$ s.

**On cherche.** $k$ et $x(600\ \text{s})$.

**Raisonnement.** Démonstration directe : $t_{1/2} = \ln 2/k$, puis $x(t) = x_f(1 - e^{-kt})$.

**Conclusion.** $k = 2{,}48 \times 10^{-3}\ \text{s}^{-1}$ ; $x(600\ \text{s}) = 0{,}774$ mol. Unités : s⁻¹, mol ✓.
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_half, x_f = 280.0, 1.0
k = math.log(2) / t_half
x_600 = x_f * (1 - math.exp(-k * 600))
print("k = ln2/t12 =", fr(k * 1000, 2), "x10^-3 s^-1")
print("x(600 s) =", fr(x_600, 3), "mol ;  verif x(t12) =",
      fr(x_f * (1 - math.exp(-k * t_half)), 3), "mol")
```

## Exercice 5 — Vitesse volumique par la méthode des tangentes

**Difficulté : 4/5**

Pour la réaction de décapage $2\,H^+ + CaCO_3 \rightarrow Ca^{2+} + CO_2 + H_2O$ dans un bain de $V = 2{,}0\ \text{L}$, la courbe $x(t)$ admet en $t = 0$ une tangente passant par $(0 ; 0)$ et $(400\ \text{s} ; 0{,}80\ \text{mol})$. Calculer la vitesse volumique initiale $v_0$. Si on double la concentration en acide (même volume), la vitesse initiale est multipliée par 4 : que vaut $v_0$ ? Quelle est l'allure de la courbe $x(t)$ ?

**Solution**

$$\left.\frac{\mathrm{d}x}{\mathrm{d}t}\right|_{t=0} = \frac{0{,}80\ \text{mol}}{400\ \text{s}} = 2{,}0 \times 10^{-3}\ \text{mol/s}$$

$$v_0 = \frac{1}{V}\left.\frac{\mathrm{d}x}{\mathrm{d}t}\right|_{0} = \frac{2{,}0 \times 10^{-3}}{2{,}0} = 1{,}0 \times 10^{-3}\ \text{mol·L}^{-1}\text{·s}^{-1}$$

Avec une concentration double en acide et une vitesse multipliée par 4 (ordre 2 en H⁺) : $v_0' = 4{,}0 \times 10^{-3}\ \text{mol·L}^{-1}\text{·s}^{-1}$. La courbe $x(t)$ est concave (la pente diminue quand les réactifs s'épuisent) et tend vers $x_f$.

::: demonstration
**Données.** $V = 2{,}0$ L ; tangente en $t=0$ passant par (400 s ; 0,80 mol) ; ordre 2 en H⁺.

**On cherche.** $v_0$, puis $v_0'$ pour une concentration double.

**Raisonnement.** Démonstration directe : $v = (1/V)\,\mathrm{d}x/\mathrm{d}t$ lu à la tangente ; loi de vitesse $v = k [H^+]^2 [CaCO_3]$ (solide, activité 1).

**Conclusion.** $v_0 = 1{,}0 \times 10^{-3}\ \text{mol·L}^{-1}\text{·s}^{-1}$ ; $v_0' = 4{,}0 \times 10^{-3}\ \text{mol·L}^{-1}\text{·s}^{-1}$. Unités : mol·L⁻¹·s⁻¹ ✓.
:::

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V = 2.0
dxdt = 0.80 / 400.0
v0 = dxdt / V
print("dx/dt(0) =", format(dxdt, ".1e").replace(".", ","), "mol/s")
print("v0 = (1/V).dx/dt =", fr(v0 * 1000, 2), "x10^-3 mol.L^-1.s^-1")
print("v0' (acide x2, ordre 2) =", fr(v0 * 4 * 1000, 1),
      "x10^-3 mol.L^-1.s^-1")
```

## Exercice 6 — Suivi cinétique en unités SI

**Difficulté : 4/5**

Un bain de $V = 10{,}0\ \text{L}$ contient un réactif à $C_0 = 0{,}20\ \text{mol/L}$. Le suivi donne une réaction d'ordre 1 avec $k = 4{,}0 \times 10^{-3}\ \text{s}^{-1}$.

1. Convertir $V$ et $C_0$ en unités SI.
2. Calculer la concentration restante à $t = 300\ \text{s}$ : $C(t) = C_0\, e^{-kt}$ (ordre 1).
3. Calculer la vitesse volumique en SI à $t = 300\ \text{s}$ : $v = k\, C(t)$ (en mol·m⁻³·s⁻¹), puis en mol·L⁻¹·s⁻¹.

**Solution**

1. $V = 10{,}0\ \text{L} = 0{,}0100\ \text{m}^3$ ; $C_0 = 0{,}20\ \text{mol/L} = 200\ \text{mol/m}^3$.

2. $C(300) = C_0 e^{-kt} = 200 \times e^{-4{,}0 \times 10^{-3} \times 300} = 200 \times e^{-1{,}2} = 200 \times 0{,}301 = 60{,}2\ \text{mol/m}^3$ (soit $0{,}0602\ \text{mol/L}$).

3. $v = k\,C(300) = 4{,}0 \times 10^{-3} \times 60{,}2 = 0{,}241\ \text{mol·m}^{-3}\text{·s}^{-1} = 2{,}41 \times 10^{-4}\ \text{mol·L}^{-1}\text{·s}^{-1}$.

Vérification : $v = (1/V)\,\mathrm{d}x/\mathrm{d}t$ avec $x = V(C_0 - C)$ : $\mathrm{d}x/\mathrm{d}t = -V\,\mathrm{d}C/\mathrm{d}t = V k C$, donc $v = k C$ ✓.

::: demonstration
**Données.** $V = 10{,}0$ L ; $C_0 = 0{,}20$ mol/L ; $k = 4{,}0 \times 10^{-3}$ s⁻¹ ; ordre 1.

**On cherche.** $C(300\ \text{s})$ et $v$ en SI puis en mol/L/s.

**Raisonnement.** Démonstration directe : conversions L→m³ et mol/L→mol/m³ avant le calcul, loi d'ordre 1 $C(t) = C_0 e^{-kt}$, $v = kC$.

**Conclusion.** $C(300) = 60{,}2\ \text{mol/m}^3$ ; $v = 0{,}241\ \text{mol·m}^{-3}\text{·s}^{-1} = 2{,}41 \times 10^{-4}\ \text{mol·L}^{-1}\text{·s}^{-1}$. Unités : m³, mol/m³, mol·m⁻³·s⁻¹ ✓.
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V_L, C0_molL, k = 10.0, 0.20, 4.0e-3
V, C0 = V_L * 1e-3, C0_molL * 1e3          # m^3, mol/m^3
C = C0 * math.exp(-k * 300)
v = k * C
print("V =", fr(V, 4), "m^3 ;  C0 =", fr(C0, 1), "mol/m^3")
print("C(300 s) =", fr(C, 1), "mol/m^3 =", fr(C / 1000, 4), "mol/L")
print("v = k.C =", fr(v, 3), "mol.m^-3.s^-1 =", fr(v / 1000, 6),
      "mol.L^-1.s^-1")
```

## Exercice 7 — Régler le décapage de la cellule de palettisation par suivi cinétique (exercice pivot : cinétique en atelier)

**Difficulté : 5/5**

Dans la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221), les ventouses du robot sont décapées dans un bain de HCl à $C = 0{,}050\ \text{mol/L}$, de volume $V = 1{,}0\ \text{L}$.

La réaction du tartre $2\,H^+ + CaCO_3 \rightarrow Ca^{2+} + CO_2 + H_2O$ est suivie en mesurant le volume de CO₂ dégagé (à 25 °C, sous 1,013 bar ; volume molaire $V_m = 24{,}5\ \text{L/mol}$). C'est une réaction d'ordre 1 en H⁺, de constante $k$. On obtient :

| $t$ (s) | 0 | 100 | 200 | 300 | 600 | $\infty$ |
|---|---|---|---|---|---|---|
| $V_{CO_2}$ (mL) | 0 | 134 | 239 | 321 | 474 | 612 |

![1. Le montage de suivi : bain de décapage de 1,0 L à 0,050 mol/L près de la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221), dégagement de CO₂ recueilli dans une éprouvette graduée. 2. La courbe V_CO₂(t) : V_f = 612 mL, t₁/₂ = 280 s (V = 306 mL), tangente à l'origine de pente 1,5 mL/s, donc v₀ ≈ 6,2×10⁻⁵ mol·L⁻¹·s⁻¹ ; t₉₅ = 1 210 s ≈ 20 min à 25 °C, et 605 s ≈ 10 min à 40 °C (k doublé) : chauffer le bain](img/04-pivot-decapage.svg)

**Rappel.** L'avancement se lit sur l'équation-bilan ([réaction chimique, cours de 2de](../physique-chimie-seconde/04-reaction-chimique-equation-bilan.md)) ; à l'état final d'un équilibre, $Q_r = K$ ([chapitre 3](03-equilibres-chimiques.md)). La loi des gaz parfaits $PV = nRT$ relie le volume de gaz à la quantité de matière.

1. Montrer que la réaction est d'ordre 1 : lire $t_{1/2}$ sur la courbe (à $V = V_f/2 = 306$ mL) et calculer $k = \ln 2/t_{1/2}$.
2. Calculer la vitesse volumique initiale $v_0$ par la tangente à l'origine (pente 1,5 mL/s) et la comparer à $k\, x_f/V$. ($x_f = n_f(CO_2) = V_f/V_m$.)
3. Le cahier des charges exige un décapage à 95 % ($V_{CO_2} \geq 0{,}95\,V_f$) en moins de 20 min. Le bain à 25 °C convient-il ? On chauffe à 40 °C, ce qui double $k$ : conclusion ?

**Solution**

1. **Ordre 1.** La moitié de $V_f = 612$ mL vaut 306 mL, atteinte à $t_{1/2} \approx 280$ s (entre 200 et 300 s, par lecture graphique). Alors :

$$k = \frac{\ln 2}{t_{1/2}} = \frac{0{,}693}{280} = 2{,}5 \times 10^{-3}\ \text{s}^{-1}$$

Pour un ordre 1, $t_{1/2} = \ln 2/k$ est indépendant de la concentration initiale : la courbe $V(t) = V_f(1 - e^{-kt})$ redonne bien le tableau (à $t = 600$ s : $612 \times (1 - e^{-1{,}49}) = 474$ mL ✓).

2. **Vitesse volumique initiale.** Tangente à l'origine : pente $\mathrm{d}V/\mathrm{d}t = 1{,}5\ \text{mL/s} = 1{,}5 \times 10^{-6}\ \text{m}^3\text{/s}$. Quantité de CO₂ produite par seconde : $\mathrm{d}n/\mathrm{d}t = (P/RT)\,\mathrm{d}V/\mathrm{d}t = \dfrac{1{,}013 \times 10^{5}}{8{,}314 \times 298} \times 1{,}5 \times 10^{-6} = 6{,}1 \times 10^{-5}\ \text{mol/s}$. D'où, avec $x = n(CO_2)$ (coefficient 1) et $V = 1{,}0$ L :

$$v_0 = \frac{1}{V}\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{6{,}1 \times 10^{-5}}{1{,}0} = 6{,}1 \times 10^{-5}\ \text{mol·L}^{-1}\text{·s}^{-1}$$

Vérification par la loi d'ordre 1 : $x_f = n_f = V_f/V_m = 0{,}612/24{,}5 = 0{,}025\ \text{mol}$ ; $v_0 = k\, x_f/V = 2{,}5 \times 10^{-3} \times 0{,}025/1{,}0 = 6{,}2 \times 10^{-5}\ \text{mol·L}^{-1}\text{·s}^{-1}$ ✓ (les deux chemins coïncident).

3. **Durée à 95 %.** $V(t) = V_f(1 - e^{-kt})$ ; à 95 % : $e^{-kt} = 0{,}05$, donc $kt = \ln 20 = 3{,}00$ :

$$t_{95}(25\,^{\circ}\text{C}) = \frac{3{,}00}{2{,}5 \times 10^{-3}} = 1\,210\ \text{s} \approx 20\ \text{min}$$

La limite est de 20 min, soit 1 200 s : le bain à 25 °C la dépasse de peu. Il ne convient pas. À 40 °C, $k' = 5{,}0 \times 10^{-3}\ \text{s}^{-1}$ :

$$t_{95}(40\,^{\circ}\text{C}) = \frac{3{,}00}{5{,}0 \times 10^{-3}} = 605\ \text{s} \approx 10\ \text{min} \leq 20\ \text{min} \;\checkmark$$

**Décision** : on **chauffe le bain à 40 °C** (facteur cinétique température) : le décapage est conforme avec une marge de 10 min.

::: demonstration
**Données.** $V_{CO_2}(t)$ ; $V_f = 612$ mL ; $V_m = 24{,}5\ \text{L/mol}$ ; $V = 1{,}0$ L ; $C(H^+) = 0{,}050\ \text{mol/L}$ ; à 40 °C, $k$ double ; cahier des charges : 95 % en moins de 20 min.

**On cherche.** $t_{1/2}$ et $k$, $v_0$, les durées à 95 % à 25 °C et 40 °C, la décision.

**Raisonnement.** Démonstration directe : lecture de $t_{1/2}$ à $V_f/2$, $k = \ln 2/t_{1/2}$, tangente à l'origine pour $v_0$, loi d'ordre 1 $V(t) = V_f(1 - e^{-kt})$, $t_{95} = \ln(20)/k$.
**Étape 1, ordre 1.** $t_{1/2} = 280$ s ; $k = 2{,}5 \times 10^{-3}\ \text{s}^{-1}$.
**Étape 2, vitesse initiale.** pente 1,5 mL/s → $v_0 = 6{,}1 \times 10^{-5}\ \text{mol·L}^{-1}\text{·s}^{-1}$ ; et $k x_f/V = 6{,}2 \times 10^{-5}$ ✓.
**Étape 3, durées.** $t_{95}(25\,^{\circ}C) = 1\,210$ s ≈ 20 min ; $t_{95}(40\,^{\circ}C) = 605$ s ≈ 10 min.

**Conclusion.** Chauffer à 40 °C : décapage conforme en 10 min. Unités : s, mol·L⁻¹·s⁻¹ ✓.

**Source.** [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf)
:::

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

V_f_mL = 612.0
V_m = 24.5                                    # L/mol a 25 C, 1,013 bar
x_f = (V_f_mL / 1000) / V_m
t_half = 280.0
k = math.log(2) / t_half
print("x_f = V_f/V_m =", format(x_f, ".4f").replace(".", ","),
      "mol ;  k = ln2/t12 =", format(k, ".1e").replace(".", ","), "s^-1")
v0 = k * x_f / 1.0
print("v0 = k.x_f/V =", format(v0, ".1e").replace(".", ","), "mol.L^-1.s^-1")
t95_25 = math.log(20) / k
t95_40 = math.log(20) / (2 * k)
print("t95 a 25 C =", fr(t95_25, 0), "s =", fr(t95_25 / 60, 1), "min")
print("t95 a 40 C =", fr(t95_40, 0), "s =", fr(t95_40 / 60, 1),
      "min  (< 20 min : conforme)")
```

**Sur le schéma.**

- **Interprétation.** La courbe $V_{CO_2}(t)$ (panneau 2) passe par $t_{1/2} = 280$ s pour $V = 306$ mL (moitié de 612 mL) ✓. La tangente à l'origine a pour pente 1,5 mL/s, d'où $v_0 \approx 6{,}1 \times 10^{-5}\ \text{mol·L}^{-1}\text{·s}^{-1}$, retrouvée par $k x_f/V = 6{,}2 \times 10^{-5}$ ✓. La décision (chauffage à 40 °C, $k$ doublé) ramène la durée à 95 % de 20 min à 10 min, conforme au cahier des charges.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que se passe-t-il à l'équivalence ?
2. Comment repère-t-on l'équivalence en pH-métrie ?
3. Que lit-on à la demi-équivalence d'un acide faible ?
4. Pour $k = 0{,}010\,\text{s}^{-1}$, combien vaut $t_{1/2}$ ?
5. Comment lit-on la vitesse de réaction sur la courbe $x(t)$ ?

**Solution**

1. Les deux réactifs ont été apportés dans les proportions de l'équation. À revoir : [Doser par titrage : atteindre l'équivalence](#doser-par-titrage-atteindre-l-equivalence).
2. Par le saut de pH. À revoir : [Doser par titrage : atteindre l'équivalence](#doser-par-titrage-atteindre-l-equivalence).
3. Le pKa : le pH a cette valeur. À revoir : [Exemple travaillé](#exemple-travaille).
4. $0{,}693/0{,}010 = 69\,\text{s}$. À revoir : [Temps de demi-réaction et loi d'ordre 1](#temps-de-demi-reaction-et-loi-d-ordre-1).
5. Avec la pente de la tangente, divisée par le volume. À revoir : [Vitesse volumique de réaction : v = (1/V)·dx/dt](#vitesse-volumique-de-reaction-v-1-v-dx-dt).

## L'essentiel

- À l'équivalence d'un titrage, les réactifs sont en proportions stœchiométriques :
  - $\boldsymbol{\frac{C_A\, V_E}{a} = \frac{C_B\, V_B}{b} \qquad C_B = \frac{b\, C_A\, V_E}{a\, V_B}}$
- Le saut de pH (pH-métrie) ou la rupture de pente (conductimétrie) repère $V_E$ ; à la demi-équivalence d'un acide faible, $pH = pK_a$.
- La vitesse volumique de réaction se lit à la tangente de $x(t)$ :
  - $\boldsymbol{v = \frac{1}{V}\frac{\mathrm{d}x}{\mathrm{d}t}}$ (en mol·L⁻¹·s⁻¹)
- Temps de demi-réaction et ordre 1 :
  - $\boldsymbol{x(t_{1/2}) = \frac{x_f}{2} \qquad x(t) = x_f(1 - e^{-kt}) \qquad t_{1/2} = \frac{\ln 2}{k}}$
- Conductivité (Kohlrausch) :
  - $\boldsymbol{\sigma = \sum_i \lambda_i\, |z_i|\, c_i}$ (en S/m, avec $c_i$ en mol/m³)
- Image mentale : le titrage « photographie » l'équivalence (saut ou coude) ; le suivi cinétique « filme » la réaction, et la tangente à $t$ en donne la vitesse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la concentration d'un titré | $C_B = b\, C_A V_E/(a\, V_B)$ | Exemple travaillé, exercice 1 |
| Lire un pKa sur une courbe de titrage | $pH = pK_a$ à $V_E/2$ | Exercice 2 |
| Trouver $V_E$ en conductimétrie | intersection des deux demi-droites σ(V) | Exercice 3 |
| Lire $t_{1/2}$ et $k$ (ordre 1) | $t_{1/2}$ sur $x(t)$ ; $k = \ln 2/t_{1/2}$ | Exercice 4 |
| Vitesse volumique à un instant | pente de la tangente à $x(t)$, divisée par $V$ | Exercice 5, exercice 7 |
| Conversions SI en cinétique | $1\ \text{L} = 10^{-3}\ \text{m}^3$ ; $1\ \text{mol/L} = 10^{3}\ \text{mol/m}^3$ | Exercice 6, Le regard du SI |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : titrages, loi de Kohlrausch, vitesse volumique et loi d'ordre 1.
- [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf) : suivi pH-métrique et conductimétrique d'un titrage.
- [Manon Leconte, *Cinétique : la loi de vitesse*, diaporama, ENS de Lyon](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/cinetique/diapo_Loi_vitesse.pdf) : loi de vitesse et temps de demi-réaction.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Paul Andersen (Bozeman Science) : cinétique chimique et vitesse de réaction](https://www.youtube.com/results?search_query=cynetique+chimique+vitesse+de+reaction+Bozeman)
- [YouTube — titrage pH-métrique, équivalence, méthode des tangentes, terminale](https://www.youtube.com/results?search_query=titrage+ph-metrique+equivalence+methode+tangentes+terminale)
- [YouTube — titrage conductimétrique, loi de Kohlrausch, terminale](https://www.youtube.com/results?search_query=titrage+conductimetrique+Kohlrausch+terminale)
- [YouTube — suivi cinétique, temps de demi-réaction, ordre 1, terminale](https://www.youtube.com/results?search_query=suivi+cinetique+temps+demi+reaction+ordre+1+terminale)
