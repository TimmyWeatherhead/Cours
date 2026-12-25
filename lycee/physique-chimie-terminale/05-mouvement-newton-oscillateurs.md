---
id: Timmy-PHY-TLE-MNEW-001
titre: Lois de Newton, énergie mécanique et oscillateurs
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, lois de Newton, PFD, énergie cinétique, oscillateur harmonique, période propre, mouvement circulaire, chute libre]
ordre: 5
resume: Dans un référentiel galiléen, la somme des forces extérieures égale m·a (principe fondamental de la dynamique), ce qui prévoit le mouvement d'une caisse sur le convoyeur de la cellule de palettisation. L'énergie mécanique E_m = E_c + E_p se conserve sans frottement. Un oscillateur harmonique (masse-ressort) oscille à sa période propre T₀ = 2π·√(m/k) selon x(t) = A·cos(ω₀t + φ).
---

> **Fil rouge 3 (mouvement et interactions)** · **Vient de** : [mouvement, référentiels, vitesse (1re)](../physique-chimie-premiere/05-mouvement-lois-newton.md) · [énergie, travail, conservation (1re)](../physique-chimie-premiere/06-energie-travail-conservation.md) · [équilibres chimiques](03-equilibres-chimiques.md) · **Sert à** : [champ gravitationnel et satellites](06-champ-gravitationnel-satellites.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Mouvement et interactions » : vecteurs position, vitesse et accélération, deuxième loi de Newton, mouvement dans un champ uniforme, aspects énergétiques

> **Au-delà du programme** · l'oscillateur à ressort, sa solution en cosinus et la résonance ne figurent pas au programme de spécialité de 2019. Ils préparent aux études supérieures : les exercices 5 et 7 peuvent attendre.

**À la fin de ce cours, vous saurez :**

- calculer une énergie cinétique et sa variation avec la vitesse (exercice 1) ;
- étudier une chute libre (exercice 2) ;
- appliquer la deuxième loi de Newton (exercices 3 et 4) ;
- calculer une période propre (exercice 5) ;
- étudier une rotation, puis un bras qui oscille (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Prévoir le mouvement avec les lois de Newton

Pour prévoir comment bouge un objet, on applique le **principe fondamental de la dynamique (PFD)** dans un référentiel galiléen (terrestre, pour des durées courtes) :

$$\sum \vec{F}_{\text{ext}} = m\, \vec{a}$$

Si la somme des forces est nulle, le mouvement est rectiligne uniforme (première loi de Newton, principe d'inertie). Si une force constante s'exerce (chute libre), l'accélération est constante et vaut $\vec{g}$. La **troisième loi** dit que les actions réciproques de deux objets sont opposées : la ventouse du robot pousse la caisse, la caisse repousse la ventouse.

![1. Bilan des forces sur une caisse de 12 kg sur le convoyeur de la cellule de palettisation : poids P, réaction normale R, frottement f, traction du robot T ; PFD : T + P + R + f = m·a. 2. Énergies d'un point matériel : E_c = ½mv², E_p = mgh, E_m = E_c + E_p constante sans frottement](img/05-newton-energies.svg)

À l'atelier GMP, le PFD sert à dimensionner le moteur du convoyeur (48 W). Quelle force faut-il pour lancer une caisse de 12 kg à 0,50 m/s en 2 s ?

::: facile
La somme des forces fait accélérer l'objet.
Sans force, l'objet va tout droit à vitesse constante.
L'énergie cinétique dépend de la vitesse au carré.
L'énergie mécanique se conserve sans frottement.
Un ressort oscille à sa période propre T₀.
:::

## L'oscillateur harmonique : une période propre

Une masse $m$ attachée à un ressort de raideur $k$ (ou un pendule simple de longueur $l$, pour les petites oscillations) oscille librement autour de sa position d'équilibre. Son élongation $x(t)$ suit :

$$x(t) = A \cos(\omega_0 t + \varphi) \qquad \text{avec} \qquad \omega_0 = \sqrt{\frac{k}{m}} \qquad T_0 = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}}$$

La période propre $T_0$ ne dépend pas de l'amplitude $A$ (isochronisme des petites oscillations) : c'est la « signature » de l'oscillateur. En atelier, savoir $T_0$ d'un bras de robot évite de commander des mouvements à la fréquence propre (résonance, voir [chapitre 9](09-electricite-rlc-resonance.md) pour l'analogie électrique).

::: facile
Une masse accrochée à un ressort oscille.
Elle va et vient autour d'une position de repos.
La durée d'un aller-retour est la période.
Une masse plus grande ralentit le mouvement.
Un ressort plus raide l'accélère.
:::

> **À retenir** : dans un référentiel galiléen, $\sum \vec{F} = m\vec{a}$ prévoit le mouvement ; sans frottement, $E_m = E_c + E_p$ se conserve ; un oscillateur harmonique a pour période propre $T_0 = 2\pi\sqrt{m/k}$ et pour élongation $x(t) = A\cos(\omega_0 t + \varphi)$.

# Les formules

## Principe fondamental de la dynamique : ΣF = m·a

$$\sum \vec{F}_{\text{ext}} = m\, \vec{a} = \frac{\mathrm{d}\vec{p}}{\mathrm{d}t} \qquad \text{avec} \qquad \vec{p} = m\vec{v}$$

**Ce que cela représente.**

- **Données.** Le bilan des forces extérieures appliquées au système (en N) et sa masse $m$ (kg).
- **Résultat.** L'accélération $\vec{a}$ (en m/s²), donc le mouvement par intégration (vitesse, puis position).
- **Interprétation.** En projection sur un axe : $\sum F_x = m a_x$. En chute libre, la seule force est le poids $m\vec{g}$, donc $\vec{a} = \vec{g}$.
- **Unités.** N = kg·m·s⁻², donc kg × (m/s²) = N ✓.

::: demonstration Le PFD en chute libre donne a = g
**Données.** Un objet de masse $m$ soumis à son seul poids $\vec{P} = m\vec{g}$ dans le référentiel terrestre galiléen.

**On cherche.** Son accélération.

**Raisonnement.** Démonstration directe : deuxième loi de Newton, $\sum \vec{F} = m\vec{a}$, avec une seule force.
**Étape 1, bilan des forces.** $\sum \vec{F} = \vec{P} = m\vec{g}$.

:::: calcul De m·g à a = g
- [4] $m\vec{a} = m\vec{g}$ (PFD).
- [3] On simplifie par $m$ (non nulle) : $\vec{a} = \vec{g}$.
- [2] Norme : $a = g = 9{,}81\ \text{m/s}^2$, verticale vers le bas.
- [1] $\vec{a} = \vec{g}$ : tous les corps tombent avec la même accélération (sans frottement).
::::

**Conclusion.** $\vec{a} = \vec{g}$, indépendant de la masse (unité : m/s² ✓).

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)
:::

## Énergie cinétique et énergie potentielle

$$E_c = \frac{1}{2} m v^2 \qquad E_p = m\, g\, h \qquad E_m = E_c + E_p$$

**Ce que cela représente.**

- **Données.** La masse $m$ (kg), la vitesse $v$ (m/s), la hauteur $h$ (m) par rapport à une origine choisie.
- **Résultat.** $E_c$, $E_p$ et $E_m$ en joules (J).
- **Interprétation.** $E_c$ est l'énergie due au mouvement ; $E_p$ de pesanteur dépend du choix de l'origine des hauteurs. Sans frottement, $E_m$ se conserve : $\Delta E_m = 0$.
- **Unités.** kg × (m/s)² = kg·m²·s⁻² = J ✓ ; kg × (m/s²) × m = J ✓.

## Mouvement circulaire uniforme : a = v²/r

Pour un mouvement circulaire uniforme de rayon $r$ à la vitesse $v$ :

$$a = \frac{v^2}{r} = \omega^2 r \qquad \text{et la force centripète vaut} \qquad F = m\, a = \frac{m v^2}{r}$$

**Ce que cela représente.**

- **Données.** Le rayon $r$ (m), la vitesse $v$ (m/s) ou la vitesse angulaire $\omega$ (rad/s, avec $v = \omega r$).
- **Résultat.** L'accélération centripète $a$ (m/s²), dirigée vers le centre ; la force centripète $F$ (N) qui la provoque (PFD).
- **Interprétation.** C'est la force centripète qui fait tourner : sans elle, l'objet part en ligne droite (inertie).
- **Unités.** (m/s)²/m = m/s² ✓ ; kg·m/s² = N ✓.

## Oscillateur harmonique : T₀ = 2π·√(m/k)

L'équation du mouvement d'une masse $m$ sur un ressort de raideur $k$ (force de rappel $-kx$) s'écrit :

$$m\frac{\mathrm{d}^2 x}{\mathrm{d}t^2} = -k x \qquad \text{soit} \qquad \frac{\mathrm{d}^2 x}{\mathrm{d}t^2} + \omega_0^2 x = 0 \qquad \text{avec} \qquad \omega_0^2 = \frac{k}{m}$$

**Ce que cela représente.**

- **Données.** La masse $m$ (kg), la raideur $k$ (N/m).
- **Résultat.** La pulsation propre $\omega_0 = \sqrt{k/m}$ (rad/s) et la période propre $T_0 = 2\pi\sqrt{m/k}$ (s).
- **Interprétation.** La solution est $x(t) = A\cos(\omega_0 t + \varphi)$ ; l'énergie $E_m = \frac{1}{2}kA^2$ se conserve et oscille entre $E_c$ et $E_p$. Pour un pendule simple (petites oscillations) : $T_0 = 2\pi\sqrt{l/g}$.
- **Unités.** √(kg/(N/m)) = √(kg·m/N) = √(kg·m/(kg·m·s⁻²)) = s ✓.

::: demonstration L'équation de l'oscillateur harmonique
**Données.** Masse $m$ soumise à la seule force de rappel du ressort $\vec{F} = -k x\,\vec{u}_x$.

**On cherche.** L'équation différentielle du mouvement et sa période propre.

**Raisonnement.** Démonstration directe : PFD projeté sur l'axe, puis équation différentielle du second ordre.
**Étape 1, PFD.** $m\ddot{x} = -kx$.

:::: calcul De m·ẍ = −kx à T₀
- [4] $m\dfrac{\mathrm{d}^2x}{\mathrm{d}t^2} = -kx$ (PFD sur l'axe).
- [3] $\dfrac{\mathrm{d}^2x}{\mathrm{d}t^2} + \dfrac{k}{m}x = 0$ : équation de la forme $\ddot{x} + \omega_0^2 x = 0$.
- [2] $\omega_0 = \sqrt{k/m}$ (rad/s) ; la solution est $x = A\cos(\omega_0 t + \varphi)$.
- [1] $T_0 = \dfrac{2\pi}{\omega_0} = 2\pi\sqrt{\dfrac{m}{k}}$.
::::

**Conclusion.** $T_0 = 2\pi\sqrt{m/k}$, indépendant de l'amplitude $A$ (isochronisme). Unités : s ✓.

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)
:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\vec{a}$ | accélération (m/s²) | chute libre : $a = g = 9{,}81\ \text{m/s}^2$ |
| $\vec{F}$ | force (N = kg·m·s⁻²) | traction du robot sur la caisse : 60 N |
| $E_c$ | énergie cinétique (J) | caisse de 12 kg à 0,50 m/s : 1,5 J |
| $E_p$ | énergie potentielle de pesanteur (J) | ventouse à h = 0,80 m : $E_p = 1{,}57$ J |
| $T_0$ | période propre (s) | masse-ressort : $T_0 = 0{,}31$ s |
| $\omega_0$ | pulsation propre (rad/s) | $\omega_0 = 2\pi/T_0 = 20$ rad/s |
| $r$, $v$ | rayon (m), vitesse (m/s) du circulaire | bras du robot : $r = 0{,}30$ m, $v = 0{,}60$ m/s |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Les unités dérivées de ce chapitre sont le **newton** ($1\ \text{N} = 1\ \text{kg·m·s}^{-2}$), le **joule** ($1\ \text{J} = 1\ \text{N·m} = 1\ \text{kg·m}^2\text{·s}^{-2}$) et le **watt** ($1\ \text{W} = 1\ \text{J/s}$). Le kilomètre-heure par heure n'existe pas : $1\ \text{km/h} = \dfrac{1\,000}{3\,600}\ \text{m/s} = 0{,}278\ \text{m/s}$.

**Exemple — le convoyeur de la cellule de palettisation.** Le convoyeur (moteur 48 W) lance une caisse de $m = 12\ \text{kg}$ à la vitesse $v = 0{,}50\ \text{m/s}$ (déjà en m/s, unité SI). Énergie cinétique : $E_c = \frac{1}{2} \times 12 \times 0{,}50^2 = 1{,}5\ \text{J}$.

Si le convoyeur était alimenté à tort en « 50 km/h » : on convertit **avant** de calculer, $50\ \text{km/h} = 50/3{,}6 = 13{,}9\ \text{m/s}$, d'où $E_c = \frac{1}{2} \times 12 \times 13{,}9^2 = 1\,160\ \text{J}$ (et non 1,5 J). Énergie consommée en 8 h de marche : $E = P \times t = 48 \times 8 \times 3\,600 = 1{,}3824 \times 10^{6}\ \text{J} = 1{,}38\ \text{MJ}$. **Vérification** : $P = E/t = 1{,}3824 \times 10^{6}/28\,800 = 48{,}0\ \text{W}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\sum \vec{F} = m\vec{a}$ | $F$ en N, $m$ en kg, $a$ en m/s² | kg × m·s⁻² = N ✓ |
| $E_c = \frac{1}{2}mv^2$ | $m$ en kg, $v$ en m/s | kg × m²·s⁻² = J ✓ |
| $E_p = mgh$ | $m$ en kg, $g$ en m/s², $h$ en m | kg·m·s⁻²·m = J ✓ |
| $a = v^2/r$ | $v$ en m/s, $r$ en m | m²·s⁻²/m = m·s⁻² ✓ |
| $T_0 = 2\pi\sqrt{m/k}$ | $m$ en kg, $k$ en N/m | √(kg/(kg·s⁻²)) = s ✓ |
| $E = P \times t$ | $P$ en W, $t$ en s | J/s × s = J ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $E_c = \frac{1}{2}mv^2$, la vitesse doit être en m/s (convertir les km/h : diviser par 3,6 **avant**). Une force en N s'additionne à une autre force en N, jamais à une énergie en J.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Vitesse, référentiel<br/>(1re)"] --> B["Lois de Newton<br/>ΣF = m·a"]
    C["Énergie, travail<br/>(1re)"] --> D["E_m = E_c + E_p<br/>conservée"]
    B --> E["Chute libre<br/>a = g"]
    B --> F["Circulaire uniforme<br/>a = v²/r"]
    D --> G["Oscillateur harmonique<br/>T₀ = 2π√(m/k)"]
    G --> H["Gravitation, satellites<br/>(chap. 6)"]
```

En première, vous avez défini le [mouvement et la vitesse](../physique-chimie-premiere/05-mouvement-lois-newton.md) et l'[énergie mécanique](../physique-chimie-premiere/06-energie-travail-conservation.md). Ce chapitre met ces outils en équation : le PFD $\sum \vec{F} = m\vec{a}$ prévoit le mouvement, et la conservation de $E_m$ donne la vitesse sans calculer le temps.

Ce cours sert au [chapitre 6](06-champ-gravitationnel-satellites.md) : la gravitation n'est qu'une force particulière ($\vec{F} = -\frac{GMm}{r^2}\vec{u}_r$), et le PFD prévoit les trajectoires des satellites. L'oscillateur harmonique annonce aussi la résonance du [chapitre 9](09-electricite-rlc-resonance.md).

# Exemple travaillé

**La ventouse du robot lâche une pièce : combien de temps tombe-t-elle, et à quelle vitesse ?** Dans la cellule de palettisation, une pièce de masse $m = 0{,}20\ \text{kg}$ tombe d'une hauteur $h = 0{,}80\ \text{m}$ (chute libre, sans vitesse initiale, $g = 9{,}81\ \text{m/s}^2$). Calculer la durée de chute $t$, la vitesse d'arrivée $v$, et vérifier la conservation de l'énergie mécanique.

![1. Chute libre de la pièce : z(t) = h − ½gt², à t = 0,404 s la pièce touche le convoyeur à v = 3,96 m/s. 2. Bilan d'énergie : à h = 0,80 m, E_p = mgh = 1,57 J et E_c = 0 ; au sol, E_c = ½mv² = 1,57 J et E_p = 0 : E_m = 1,57 J constante](img/05-exemple-chute.svg)

**Étape 1, équation du mouvement.** En chute libre, $\vec{a} = \vec{g}$, donc (axe vertical vers le bas) : $v(t) = gt$ et $z(t) = \frac{1}{2}gt^2$.

**Étape 2, durée de chute.** $h = \frac{1}{2}gt^2$ donne :

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times 0{,}80}{9{,}81}} = \sqrt{0{,}1631} = 0{,}404\ \text{s}$$

**Étape 3, vitesse d'arrivée.**

$$v = g\, t = 9{,}81 \times 0{,}404 = 3{,}96\ \text{m/s}$$

**Étape 4, vérification par l'énergie.** Au départ (en haut) : $E_p = mgh = 0{,}20 \times 9{,}81 \times 0{,}80 = 1{,}57\ \text{J}$ et $E_c = 0$. À l'arrivée (au sol, $h = 0$) :

$$E_c = \frac{1}{2} m v^2 = \frac{1}{2} \times 0{,}20 \times 3{,}96^2 = 1{,}57\ \text{J} = E_p \;\checkmark$$

$E_m = 1{,}57\ \text{J}$ se conserve ✓. On peut aussi écrire directement $v = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 0{,}80} = 3{,}96\ \text{m/s}$ ✓ (même résultat, autre chemin).

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, h, g = 0.20, 0.80, 9.81
t = math.sqrt(2 * h / g)
v = g * t
Ec = 0.5 * m * v * v
Ep = m * g * h
print("t = sqrt(2h/g) =", fr(t, 3), "s ;  v = g.t =", fr(v, 2), "m/s")
print("E_c au sol =", fr(Ec, 2), "J ;  E_p en haut =", fr(Ep, 2), "J ;  E_m =",
      fr(Ec + 0, 2), "J constant")
print("autre chemin : v = sqrt(2gh) =", fr(math.sqrt(2 * g * h), 2), "m/s")
```

**Sur le schéma.**

- **Interprétation.** La parabole $z(t) = \frac{1}{2}gt^2$ (panneau 1) atteint $z = h = 0{,}80$ m à $t = 0{,}404$ s, avec la pente $v = 3{,}96$ m/s. Le panneau 2 montre que l'énergie potentielle de départ (1,57 J) est devenue intégralement de l'énergie cinétique à l'arrivée (1,57 J) ✓.

# Pièges classiques

> **Piège classique** : appliquer le PFD dans un référentiel non galiléen sans ajouter les forces d'inertie. Si le convoyeur accélère, le référentiel qui lui est lié n'est pas galiléen : $\sum \vec{F} = m\vec{a}$ y est faux. **Détection** : choisir le référentiel terrestre (galiléen pour des durées courtes) ou ajouter $-m\vec{a}_{\text{entraînement}}$.

> **Piège n°2** : confondre vitesse et accélération, ou oublier le carré dans $E_c = \frac{1}{2}mv^2$. Doubler la vitesse quadruple l'énergie cinétique : à 100 km/h (27,8 m/s) au lieu de 50 km/h (13,9 m/s), $E_c$ est ×4, pas ×2. **Détection** : convertir les km/h en m/s (÷ 3,6) avant, et écrire le carré dans la formule.

> **Piège n°3** : croire que $T_0$ dépend de l'amplitude. Pour un oscillateur harmonique (petites oscillations), $T_0 = 2\pi\sqrt{m/k}$ est indépendante de $A$ (isochronisme) ; pour un pendule avec de grandes oscillations, ce n'est plus vrai. **Détection** : vérifier que l'amplitude reste petite devant la longueur du pendule.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Énergie cinétique d'une caisse

**Difficulté : 1/5**

Une caisse de $m = 12\ \text{kg}$ avance sur le convoyeur de la cellule de palettisation à $v = 0{,}50\ \text{m/s}$. Calculer son énergie cinétique $E_c$. Si la vitesse passe à $36\ \text{km/h}$, que vaut $E_c$ ?

**Solution**

$$E_c = \frac{1}{2} m v^2 = \frac{1}{2} \times 12 \times 0{,}50^2 = 1{,}5\ \text{J}$$

À 36 km/h : on convertit avant, $v = 36/3{,}6 = 10\ \text{m/s}$ :

$$E_c' = \frac{1}{2} \times 12 \times 10^2 = 600\ \text{J}$$

Vérification : passer de 0,50 à 10 m/s multiplie $v$ par 20, donc $E_c$ par 400 : $1{,}5 \times 400 = 600$ J ✓.

::: demonstration
**Données.** $m = 12$ kg ; $v = 0{,}50$ m/s puis $v' = 36$ km/h = 10 m/s.

**On cherche.** $E_c$ puis $E_c'$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2}mv^2$, conversion km/h → m/s avant le calcul.

**Conclusion.** $E_c = 1{,}5$ J ; $E_c' = 600$ J. Unités : J ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m = 12.0
print("E_c a 0,50 m/s =", fr(0.5 * m * 0.50 ** 2, 1), "J")
v_kmh = 36.0
v = v_kmh / 3.6
print("36 km/h =", fr(v, 1), "m/s ;  E_c =", fr(0.5 * m * v ** 2, 0), "J")
```

## Exercice 2 — Chute libre d'une ventouse

**Difficulté : 2/5**

Une ventouse de masse quelconque tombe de $h = 1{,}20\ \text{m}$ sans vitesse initiale ($g = 9{,}81\ \text{m/s}^2$). Calculer la durée $t$ et la vitesse d'arrivée $v$. La masse intervient-elle ?

**Solution**

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times 1{,}20}{9{,}81}} = \sqrt{0{,}2446} = 0{,}495\ \text{s}$$

$$v = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 1{,}20} = \sqrt{23{,}54} = 4{,}85\ \text{m/s}$$

La masse n'intervient pas : en chute libre sans frottement, tous les corps ont la même accélération $g$ (PFD : $m\vec{a} = m\vec{g}$) ✓.

::: demonstration
**Données.** $h = 1{,}20$ m ; $g = 9{,}81$ m/s² ; chute sans vitesse initiale.

**On cherche.** $t$ et $v$.

**Raisonnement.** Démonstration directe : $a = g$, $v = gt$, $h = \frac{1}{2}gt^2$, puis $v^2 = 2gh$ (conservation de l'énergie).

**Conclusion.** $t = 0{,}495$ s ; $v = 4{,}85$ m/s. Indépendant de la masse ✓.
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

g, h = 9.81, 1.20
print("t =", fr(math.sqrt(2 * h / g), 3), "s ;  v = sqrt(2gh) =",
      fr(math.sqrt(2 * g * h), 2), "m/s")
```

## Exercice 3 — Accélération d'une caisse tirée par le robot

**Difficulté : 3/5**

Le robot de la cellule de palettisation exerce sur une caisse de $m = 12\ \text{kg}$ une traction horizontale $T = 60\ \text{N}$. Les frottements sont négligés. Calculer l'accélération $a$, la vitesse atteinte au bout de $\Delta t = 2{,}0\ \text{s}$ (partant du repos), et la distance parcourue.

**Solution**

PFD sur l'axe horizontal : $\sum F_x = T = m a$, donc :

$$a = \frac{T}{m} = \frac{60}{12} = 5{,}0\ \text{m/s}^2$$

$$v = a\,\Delta t = 5{,}0 \times 2{,}0 = 10\ \text{m/s} \qquad x = \frac{1}{2} a (\Delta t)^2 = \frac{1}{2} \times 5{,}0 \times 4{,}0 = 10\ \text{m}$$

Vérification par l'énergie : le travail de $T$ vaut $W = T \times x = 60 \times 10 = 600$ J, égal à $E_c = \frac{1}{2}mv^2 = \frac{1}{2} \times 12 \times 10^2 = 600$ J ✓ (théorème de l'énergie cinétique).

::: demonstration
**Données.** $T = 60$ N ; $m = 12$ kg ; frottements négligés ; repos initial.

**On cherche.** $a$, $v(2\ \text{s})$, $x(2\ \text{s})$.

**Raisonnement.** Démonstration directe : PFD $T = ma$, mouvement uniformément accéléré, puis théorème de l'énergie cinétique en vérification.

**Conclusion.** $a = 5{,}0\ \text{m/s}^2$ ; $v = 10$ m/s ; $x = 10$ m. Unités : m/s², m/s, m ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T, m, dt = 60.0, 12.0, 2.0
a = T / m
v = a * dt
x = 0.5 * a * dt ** 2
print("a = T/m =", fr(a, 1), "m/s^2 ;  v =", fr(v, 1), "m/s ;  x =", fr(x, 1),
      "m")
print("verif energie : W = T.x =", fr(T * x, 0), "J = E_c =",
      fr(0.5 * m * v ** 2, 0), "J")
```

## Exercice 4 — Période propre d'un ressort

**Difficulté : 3/5**

Une masse $m = 0{,}50\ \text{kg}$ est suspendue à un ressort de raideur $k = 200\ \text{N/m}$ (les oscillations restent petites). Calculer la pulsation propre $\omega_0$, la période $T_0$ et la fréquence $f$. On écarte la masse de $A = 5{,}0\ \text{cm}$ : quelle est l'énergie mécanique de l'oscillation ?

**Solution**

$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{200}{0{,}50}} = \sqrt{400} = 20\ \text{rad/s}$$

$$T_0 = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}} = 2\pi\sqrt{\frac{0{,}50}{200}} = 2\pi \times 0{,}0500 = 0{,}314\ \text{s} \qquad f = \frac{1}{T_0} = 3{,}18\ \text{Hz}$$

$$E_m = \frac{1}{2} k A^2 = \frac{1}{2} \times 200 \times (0{,}050)^2 = 0{,}25\ \text{J}$$

Vérification : $T_0$ ne dépend pas de $A$ ✓ (isochronisme).

::: demonstration
**Données.** $m = 0{,}50$ kg ; $k = 200$ N/m ; $A = 5{,}0$ cm = 0,050 m.

**On cherche.** $\omega_0$, $T_0$, $f$, $E_m$.

**Raisonnement.** Démonstration directe : $\omega_0 = \sqrt{k/m}$, $T_0 = 2\pi/\omega_0$, $f = 1/T_0$, $E_m = \frac{1}{2}kA^2$ (énergie d'un ressort écarté de A, à l'instant initial où v = 0).

**Conclusion.** $\omega_0 = 20$ rad/s ; $T_0 = 0{,}314$ s ; $f = 3{,}18$ Hz ; $E_m = 0{,}25$ J. Unités : rad/s, s, Hz, J ✓.
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m, k, A = 0.50, 200.0, 0.050
w0 = math.sqrt(k / m)
T0 = 2 * math.pi / w0
print("w0 =", fr(w0, 1), "rad/s ;  T0 =", fr(T0, 3), "s ;  f =", fr(1 / T0, 2),
      "Hz")
print("E_m = 0,5.k.A^2 =", fr(0.5 * k * A ** 2, 2), "J")
```

## Exercice 5 — Mouvement circulaire du bras du robot

**Difficulté : 4/5**

Le bras du robot de la cellule de palettisation décrit un cercle de rayon $r = 0{,}30\ \text{m}$ à la vitesse angulaire constante $\omega = 2{,}0\ \text{rad/s}$. La ventouse à l'extrémité a pour masse $m = 0{,}20\ \text{kg}$.

1. Calculer la vitesse $v$ et l'accélération centripète $a$.
2. Quelle force centripète faut-il exercer ? D'où vient-elle ?

**Solution**

1. $v = \omega r = 2{,}0 \times 0{,}30 = 0{,}60\ \text{m/s}$.

$$a = \frac{v^2}{r} = \omega^2 r = 4{,}0 \times 0{,}30 = 1{,}2\ \text{m/s}^2$$

2. Par le PFD, la résultante des forces vaut $F = m a$ :

$$F = m\,\omega^2 r = 0{,}20 \times 1{,}2 = 0{,}24\ \text{N}$$

Cette force centripète est exercée par le bras ; elle est dirigée vers l'axe de rotation ✓.

::: demonstration
**Données.** $r = 0{,}30$ m ; $\omega = 2{,}0$ rad/s ; $m = 0{,}20$ kg.

**On cherche.** $v$, $a$, $F$.

**Raisonnement.** Démonstration directe : $v = \omega r$, $a = v^2/r = \omega^2 r$, PFD $F = ma$.

**Conclusion.** $v = 0{,}60$ m/s ; $a = 1{,}2$ m/s² ; $F = 0{,}24$ N vers le centre. Unités : m/s, m/s², N ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

r, omega, m = 0.30, 2.0, 0.20
v = omega * r
a = v ** 2 / r
F = m * a
print("v = w.r =", fr(v, 2), "m/s ;  a = v^2/r =", fr(a, 1),
      "m/s^2 ;  F = m.a =", fr(F, 2), "N (centripete)")
```

## Exercice 6 — Conservation de l'énergie mécanique (glissière du convoyeur)

**Difficulté : 4/5**

Une caisse glisse sans frottement le long de la pente du convoyeur de la cellule de palettisation. Au point A, $h_A = 0{,}80\ \text{m}$ et $v_A = 2{,}0\ \text{m/s}$ ; au point B, $h_B = 0{,}20\ \text{m}$. Calculer $v_B$. (On néglige les frottements, $g = 9{,}81\ \text{m/s}^2$.)

**Solution**

Sans frottement, $E_m$ se conserve : $E_c(A) + E_p(A) = E_c(B) + E_p(B)$ :

$$\frac{1}{2} m v_A^2 + m g h_A = \frac{1}{2} m v_B^2 + m g h_B$$

La masse se simplifie :

$$v_B^2 = v_A^2 + 2g(h_A - h_B) = 2{,}0^2 + 2 \times 9{,}81 \times 0{,}60 = 4{,}0 + 11{,}772 = 15{,}772$$

$$v_B = \sqrt{15{,}772} = 3{,}97\ \text{m/s} \approx 4{,}0\ \text{m/s}$$

Vérification : la caisse descend, elle accélère : $v_B > v_A$ ✓. Ordre de grandeur : chute de 0,60 m ajoute $\sqrt{2g\Delta h} = \sqrt{11{,}77} = 3{,}43$ m/s « en quadrature » avec 2,0 m/s ✓.

::: demonstration
**Données.** $h_A = 0{,}80$ m ; $v_A = 2{,}0$ m/s ; $h_B = 0{,}20$ m ; sans frottement.

**On cherche.** $v_B$.

**Raisonnement.** Démonstration directe : conservation de $E_m$, la masse se simplifie, on isole $v_B$ ([équations, maths de 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)).

**Conclusion.** $v_B = \sqrt{v_A^2 + 2g(h_A - h_B)} = 4{,}0\ \text{m/s}$. Unités : m/s ✓.
:::

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

g = 9.81
vA, hA, hB = 2.0, 0.80, 0.20
vB = math.sqrt(vA ** 2 + 2 * g * (hA - hB))
print("v_B = sqrt(vA^2 + 2g.dh) =", fr(vB, 2), "m/s")
print("verif E_m : E_cA + E_pA =", fr(0.5 * vA ** 2 + g * hA, 3),
      "= E_cB + E_pB =", fr(0.5 * vB ** 2 + g * hB, 3), "(m^2/s^2)")
```

## Exercice 7 — Régler le bras oscillant du robot de la cellule de palettisation (exercice pivot : oscillateur en atelier)

**Difficulté : 5/5**

Après une mise en place brusque, la ventouse du robot de la cellule de palettisation (convoyeur 48 W, automate M221) oscille à l'extrémité d'un bras. On modélise ce bras par un ressort de raideur $k = 150\ \text{N/m}$, avec une masse effective $m = 0{,}30\ \text{kg}$.

L'élongation mesurée est $x(t) = A\cos(\omega_0 t)$ avec $A = 4{,}0\ \text{cm}$. L'automate M221 peut commander des mouvements périodiques de fréquence $f$ réglable entre 0,5 Hz et 10 Hz.

![1. Le montage : bras du robot de la cellule de palettisation (convoyeur 48 W, automate M221) avec la masse m = 0,30 kg qui oscille, k = 150 N/m, A = 4,0 cm. 2. La courbe x(t) = 4,0·cos(22,4·t) cm : T₀ = 0,281 s, f₀ = 3,6 Hz ; l'énergie E_m = ½kA² = 0,12 J ; zone de résonance à éviter autour de f₀ = 3,6 Hz dans la plage de commande 0,5–10 Hz de l'automate](img/05-pivot-oscillateur.svg)

**Rappel.** La dérivée seconde de $x(t)$ donne l'accélération (dérivation et nombre dérivé, maths de 1re). Le PFD $\sum \vec{F} = m\vec{a}$ a été vu dans ce chapitre ; l'analogie avec le circuit RLC (résonance) sera vue au [chapitre 9](09-electricite-rlc-resonance.md).

1. Calculer la pulsation propre $\omega_0$, la période $T_0$ et la fréquence propre $f_0$.
2. Écrire $x(t)$, $v(t) = \mathrm{d}x/\mathrm{d}t$ et $a(t)$, et calculer l'énergie mécanique $E_m$.
3. À $t = T_0/4$, combien valent $x$, $v$ et $a$ ? Où est passée l'énergie ?
4. Décision : quelles fréquences de commande $f$ l'automate M221 doit-il éviter, et pourquoi ?

**Solution**

1. **Fréquence propre.**

$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{150}{0{,}30}} = \sqrt{500} = 22{,}4\ \text{rad/s}$$

$$T_0 = 2\pi\sqrt{\frac{m}{k}} = 2\pi\sqrt{\frac{0{,}30}{150}} = 2\pi \times 0{,}0447 = 0{,}281\ \text{s} \qquad f_0 = \frac{1}{T_0} = 3{,}56\ \text{Hz}$$

2. **Élongation, vitesse, accélération.**

$$x(t) = A\cos(\omega_0 t) = 4{,}0\cos(22{,}4\,t)\ \text{cm}$$

$$v(t) = \frac{\mathrm{d}x}{\mathrm{d}t} = -A\omega_0\sin(\omega_0 t) \qquad a(t) = -A\omega_0^2\cos(\omega_0 t) = -\omega_0^2 x(t)$$

Énergie mécanique (conservée) : $E_m = \frac{1}{2}kA^2 = \frac{1}{2} \times 150 \times (0{,}040)^2 = 0{,}12\ \text{J}$.

3. **À $t = T_0/4$** : $\omega_0 t = \pi/2$, donc $x = 0$, $v = -A\omega_0 = -0{,}040 \times 22{,}4 = -0{,}89\ \text{m/s}$ (vitesse maximale en valeur absolue) et $a = 0$. Toute l'énergie est cinétique : $E_c = \frac{1}{2}mv^2 = \frac{1}{2} \times 0{,}30 \times 0{,}90^2 = 0{,}12\ \text{J} = E_m$ ✓.

4. **Décision.** Il faut éviter de commander le bras à une fréquence proche de $f_0 = 3{,}6\ \text{Hz}$. C'est la **résonance** : l'amplitude devient très grande (seuls les frottements la limitent) et le bras risque la rupture. Dans la plage 0,5–10 Hz de l'automate M221, on interdit la zone [3,1 ; 4,1] Hz autour de $f_0$ (± 15 %).

::: demonstration
**Données.** $k = 150$ N/m ; $m = 0{,}30$ kg ; $A = 4{,}0$ cm ; commande périodique de fréquence $f$.

**On cherche.** $\omega_0$, $T_0$, $f_0$, $x(t)$, $E_m$, les valeurs à $T_0/4$, la zone de résonance à éviter.

**Raisonnement.** Démonstration directe : $\omega_0 = \sqrt{k/m}$, $T_0 = 2\pi/\omega_0$, dérivation de $x(t)$, $E_m = \frac{1}{2}kA^2$, résonance quand la fréquence d'excitation vaut $f_0$.
**Étape 1, fréquence propre.** $\omega_0 = 22{,}4$ rad/s ; $T_0 = 0{,}281$ s ; $f_0 = 3{,}56$ Hz.
**Étape 2, énergie.** $E_m = 0{,}12$ J, partagée entre $E_c$ et $E_p$.
**Étape 3, résonance.** éviter $f \approx f_0$, soit la zone [3,1 ; 4,1] Hz.

**Conclusion.** $f_0 = 3{,}6$ Hz ; zone interdite [3,1 ; 4,1] Hz autour de $f_0$. Unités : rad/s, s, Hz, J ✓.

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)
:::

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k, m, A = 150.0, 0.30, 0.040
w0 = math.sqrt(k / m)
T0 = 2 * math.pi / w0
f0 = 1 / T0
print("w0 =", fr(w0, 1), "rad/s ;  T0 =", fr(T0, 3), "s ;  f0 =", fr(f0, 2),
      "Hz")
Em = 0.5 * k * A ** 2
v_max = A * w0
print("E_m = 0,5.k.A^2 =", fr(Em, 2), "J ;  a T0/4 : x=0, |v| = A.w0 =",
      fr(v_max, 2), "m/s")
print("E_c max = 0,5.m.v^2 =", fr(0.5 * m * v_max ** 2, 2), "J = E_m")
print("zone a eviter : [", fr(0.85 * f0, 1), ";", fr(1.15 * f0, 1), "] Hz")
```

**Sur le schéma.**

- **Interprétation.** La courbe $x(t) = 4{,}0\cos(22{,}4\,t)$ cm (panneau 2) coupe l'axe des temps à $t = T_0/4 = 0{,}070$ s avec la pente maximale $|v| = 0{,}89$ m/s ✓. La période se lit entre deux maximums successifs : $T_0 = 0{,}281$ s, soit $f_0 = 3{,}56$ Hz, au centre de la zone de commande interdite [3,1 ; 4,1] Hz (résonance à éviter).

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que dit la deuxième loi de Newton ?
2. Dans une chute libre, la vitesse d'arrivée dépend-elle de la masse ?
3. Que devient l'énergie potentielle pendant la chute ?
4. La vitesse est multipliée par 3. Que devient l'énergie cinétique ?
5. Que risque-t-on à commander un bras à sa fréquence propre ?

**Solution**

1. La somme des forces vaut la masse multipliée par l'accélération. À revoir : [Prévoir le mouvement avec les lois de Newton](#prevoir-le-mouvement-avec-les-lois-de-newton).
2. Non : $v = \sqrt{2gh}$. À revoir : [Exercice 2 — Chute libre d'une ventouse](#exercice-2-chute-libre-d-une-ventouse).
3. Elle se transforme en énergie cinétique. Leur somme reste constante sans frottement. À revoir : [Exemple travaillé](#exemple-travaille).
4. Elle est multipliée par 9. À revoir : [Exercice 1 — Énergie cinétique d'une caisse](#exercice-1-energie-cinetique-d-une-caisse).
5. La résonance : les oscillations deviennent très grandes. À revoir : [Exercice 7 — Régler le bras oscillant du robot de la cellule de palettisation (exercice pivot : oscillateur en atelier)](#exercice-7-regler-le-bras-oscillant-du-robot-de-la-cellule-de-palettisation-exercice-pivot-oscillateur-en-atelier).

## L'essentiel

- Dans un référentiel galiléen, le PFD prévoit le mouvement :
  - $\boldsymbol{\sum \vec{F}_{\text{ext}} = m\,\vec{a}}$
- Énergies d'un point matériel (en joules) :
  - $\boldsymbol{E_c = \frac{1}{2}mv^2 \qquad E_p = mgh \qquad E_m = E_c + E_p \text{ (conservée sans frottement)}}$
- Mouvement circulaire uniforme :
  - $\boldsymbol{a = \frac{v^2}{r} = \omega^2 r \qquad F_{\text{centripète}} = \frac{mv^2}{r}}$
- Oscillateur harmonique :
  - $\boldsymbol{\ddot{x} + \omega_0^2 x = 0 \qquad x(t) = A\cos(\omega_0 t + \varphi) \qquad T_0 = 2\pi\sqrt{\frac{m}{k}}}$ (pendule : $T_0 = 2\pi\sqrt{l/g}$)
- Image mentale : la force fait accélérer (PFD) ; l'énergie se promène de cinétique en potentielle sans se perdre ; l'oscillateur « bat » à sa période propre, indépendante de l'amplitude.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prévoir l'accélération | PFD : $\sum F_x = m a_x$ | Les formules, exercice 3 |
| Vitesse en chute libre | $t = \sqrt{2h/g}$, $v = \sqrt{2gh}$ | Exemple travaillé, exercice 2 |
| Énergie cinétique | $E_c = \frac{1}{2}mv^2$ (v en m/s, convertir km/h ÷ 3,6) | Exercice 1 |
| Vitesse après une descente sans frottement | $v_B^2 = v_A^2 + 2g(h_A - h_B)$ | Exercice 6 |
| Période propre d'un oscillateur | $T_0 = 2\pi\sqrt{m/k}$, $f_0 = 1/T_0$ | Exercice 4, exercice 7 |
| Force centripète | $F = mv^2/r = m\omega^2 r$ | Exercice 5 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : deuxième loi de Newton, mouvement dans un champ uniforme et aspects énergétiques.
- [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) : énoncé et emploi des lois de Newton.
- [T. Pardoen, *LEPL1201, cours 6 : Travail, énergie, puissance*, université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours6-energie.pdf) : énergie cinétique, énergie potentielle et conservation.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Simple Harmonic Motion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/shm.html) : oscillateur harmonique, pulsation et période.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Dianna Cowern (Physics Girl) : lois de Newton et chute libre](https://www.youtube.com/results?search_query=lois+de+Newton+chute+libre+Physics+Girl)
- [YouTube — PFD, principe fondamental de la dynamique, terminale](https://www.youtube.com/results?search_query=PFD+principe+fondamental+dynamique+terminale+physique)
- [YouTube — oscillateur harmonique, période propre T₀ = 2π√(m/k), terminale](https://www.youtube.com/results?search_query=oscillateur+harmonique+periode+propre+2pi+racine+m+k+terminale)
- [YouTube — énergie cinétique, conservation de l'énergie mécanique, terminale](https://www.youtube.com/results?search_query=energie+cinetique+conservation+energie+mecanique+terminale)
