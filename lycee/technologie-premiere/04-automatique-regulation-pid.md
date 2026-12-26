---
id: Timmy-TEC-1RE-AREG-001
titre: Asservissements, régulation et correcteurs PID
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, asservissement, régulation, boucle fermée, correcteur P, PI, PID, erreur statique, temps de réponse, Ziegler-Nichols]
ordre: 4
resume: Un asservissement compare en permanence la consigne à la mesure (erreur ε = ec − m) et corrige via un correcteur. Le correcteur PID combine trois actions : proportionnelle (réagir vite), intégrale (annuler l'erreur statique), dérivée (anticiper). On règle un système du premier ordre (τ, K), on calcule l'erreur statique et le temps de réponse à 5 % (≈ 3τ), et on simule la réponse indicielle. Fil rouge : régulation de la vitesse du convoyeur de la cellule (consigne 0,30 m/s, τ = 2 s, Kp = 4).
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [automatique : Grafcet, API, scrutation (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [chaîne d'énergie (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) · [machines électriques (1re)](03-machines-electriques-rendement.md) · **Sert à** : [sécurité des systèmes](10-securite-systemes-durabilite.md) · [conduite de projet](09-projet-technologique.md)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · structure des systèmes : système asservi, consigne, écart, capteur, correction ; précision, rapidité et stabilité

> **Au-delà du programme** · Les réglages PI et PID, l'intégrale, la dérivée et l'écriture $H(p)$ sont étudiés après le bac. Ici, seuls le gain $K$ et la constante de temps $\tau$ servent aux calculs.

**À la fin de ce cours, vous saurez :**

- décrire une boucle fermée et calculer un écart (exercice 1) ;
- prévoir l'erreur qui reste avec un correcteur proportionnel (exercices 2 et 7) ;
- estimer un temps de réponse (exercice 3) ;
- expliquer le rôle des actions P, I et D (exercices 4 et 5) ;
- calculer un réglage de départ avec Ziegler-Nichols (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La boucle fermée compare consigne et mesure

Un **asservissement** (ou **régulation**, ou **boucle fermée**) compare en permanence la **consigne** $e_c$ (ce qu'on veut, ex. 0,30 m/s) à la **mesure** $m$ renvoyée par le capteur.

L'**erreur** $\varepsilon = e_c - m$ pilote le **correcteur**, qui commande le préactionneur (variateur, distributeur), lequel agit sur le **procédé** (moteur + convoyeur). La sortie $s$ est mesurée à son tour : la boucle est fermée. En **boucle ouverte**, on commande « en aveugle », sans retour capteur.

![La consigne de 0,30 m/s et la mesure arrivent à un comparateur ; l'écart passe par le correcteur PID, le variateur et le convoyeur ; un capteur de vitesse renvoie la mesure au comparateur](img/04-boucle-asservissement.svg)

::: facile
On compare ce qu'on veut à ce qu'on mesure.
La différence s'appelle l'erreur.
Le correcteur transforme l'erreur en commande.
Le capteur renvoie la mesure : la boucle est fermée.
:::

## Les trois qualités d'un asservissement

Un bon asservissement est à la fois **précis** (erreur statique $\varepsilon_s$ faible, idéalement nulle), **rapide** (temps de réponse $t_r$ court) et **stable** (peu ou pas de dépassement, pas d'oscillations). Le correcteur **PID** combine trois actions : **P**roportionnelle à l'erreur (réaction immédiate), **I**ntégrale de l'erreur (annule l'erreur statique), **D**érivée de l'erreur (anticipe, amortit).

::: facile
L'action P réagit tout de suite.
L'action I efface l'erreur qui reste.
L'action D amortit et anticipe.
Ensemble, elles forment le correcteur PID (Proportionnelle, Intégrale, Dérivée).
:::

> **À retenir** : asservir, c'est mesurer, comparer (ε = ec − m), corriger (PID) ; la boucle fermée corrige seule les perturbations, à condition d'être stable.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Erreur | $\varepsilon$ | $\varepsilon = e_c - m$ | unité de la consigne |
| Correcteur P | $A$ | $A = K_p \, \varepsilon$ | unité de commande |
| Correcteur PI | $A$ | $A = K_p \left( \varepsilon + \dfrac{1}{T_i} \displaystyle\int \varepsilon \, dt \right)$ | unité de commande |
| Correcteur PID | $A$ | $A = K_p \left( \varepsilon + \dfrac{1}{T_i} \displaystyle\int \varepsilon \, dt + T_d \, \dfrac{d\varepsilon}{dt} \right)$ | unité de commande |
| Procédé du 1er ordre | $H(p)$ | $H(p) = \dfrac{K}{1 + \tau p}$ | unité de sortie / unité d'entrée |
| Erreur statique (BF, gain P) | $\varepsilon_s$ | $\varepsilon_s = \dfrac{e_c}{1 + K \, K_p}$ | unité de la consigne |
| Constante de temps en BF | $\tau_{BF}$ | $\tau_{BF} = \dfrac{\tau}{1 + K \, K_p}$ | s |
| Temps de réponse à 5 % | $t_r$ | $t_r \approx 3 \, \tau_{BF}$ | s |
| Réponse indicielle (1er ordre) | $s(t)$ | $s(t) = K_{BF} \, e_c \left( 1 - e^{-t/\tau_{BF}} \right)$ | unité de sortie |

## Le correcteur PID en trois actions

$$A(t) = K_p \left( \varepsilon(t) + \frac{1}{T_i} \int_0^t \varepsilon(\theta)\,d\theta + T_d \, \frac{d\varepsilon}{dt} \right)$$

**Ce que cela représente.**

- **Données.** Régulation du convoyeur : consigne $e_c = 0{,}30\,\text{m/s}$, $K_p = 4$, $T_i = 2\,\text{s}$, $T_d = 0{,}25\,\text{s}$. À $t = 1\,\text{s}$, mesure $m = 0{,}10\,\text{m/s}$ : $\varepsilon = 0{,}20\,\text{m/s}$.
- **Résultat, action P.** $K_p \varepsilon = 4 \times 0{,}20 = 0{,}8$ (V de commande, réaction immédiate).
- **Résultat, action I.** Si l'erreur moyenne vaut 0,05 m/s depuis le début, $\frac{K_p}{T_i} \int \varepsilon \approx \frac{4}{2} \times 0{,}05 \times 1 = 0{,}1$ (V, elle grossit tant que l'erreur persiste).
- **Résultat, action D.** Si l'erreur passe de 0,20 à 0,15 m/s en 0,1 s, $K_p T_d \frac{d\varepsilon}{dt} = 4 \times 0{,}25 \times (-0{,}5) = -0{,}5$ (V, elle freine la réaction).
- **Interprétation.** P réagit, I efface le résidu, D amortit : les trois se somment dans la commande du variateur.

::: demonstration Erreur statique en boucle fermée avec correcteur P
**Données.** Procédé du premier ordre de gain $K$, correcteur P de gain $K_p$, consigne $e_c$.

**On cherche.** L'erreur statique $\varepsilon_s = e_c - s(\infty)$.

**Raisonnement.** Démonstration directe : quand la vitesse ne change plus, la sortie vaut $s = K A$, et la commande vaut $A = K_p (e_c - s)$.
**Étape 1, remplacer la commande.** $s = K K_p (e_c - s)$, donc $s (1 + K K_p) = K K_p e_c$.
**Étape 2, sortie finale.** $s(\infty) = \dfrac{K K_p}{1 + K K_p} e_c$.
**Étape 3, erreur statique.** $\varepsilon_s = e_c - s(\infty) = \dfrac{e_c}{1 + K K_p}$.

**Conclusion.** $\varepsilon_s = \dfrac{e_c}{1 + K K_p}$ : avec un correcteur P seul, l'erreur statique n'est jamais nulle (elle diminue quand $K_p$ augmente). Avec un terme I, elle devient nulle. Analyse d'unités : $e_c$ a l'unité de la consigne ✓.

**Source.** [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, université de Lorraine, 2020](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf)
:::

## Temps de réponse d'un premier ordre bouclé

En boucle fermée avec correcteur P, le procédé du premier ordre $(\tau, K)$ devient $\tau_{BF} = \tau/(1 + K K_p)$ : la boucle accélère le système d'un facteur $1 + K K_p$. La réponse à un échelon vaut :

$$s(t) = \frac{K K_p}{1 + K K_p} \, e_c \left( 1 - e^{-t/\tau_{BF}} \right) \qquad t_r \approx 3 \, \tau_{BF}$$

**Ce que cela représente.**

- **Données.** Convoyeur : $K = 1$ (m/s)/V, $\tau = 2\,\text{s}$, $K_p = 4$, $e_c = 0{,}30\,\text{m/s}$.
- **Résultat.** $K_{BF} = 4/5 = 0{,}8$ ; $s(\infty) = 0{,}8 \times 0{,}30 = 0{,}24\,\text{m/s}$ ; $\varepsilon_s = 0{,}06\,\text{m/s}$ (20 % d'erreur !) ; $\tau_{BF} = 2/5 = 0{,}4\,\text{s}$ ; $t_r = 1{,}2\,\text{s}$.
- **Interprétation.** Le gain P accélère (2 s → 0,4 s) mais laisse une erreur statique de 20 % : c'est le rôle du terme I de la supprimer.

## Le réglage de Ziegler-Nichols (méthode de la boucle ouverte)

On fait répondre le procédé en boucle ouverte à un échelon. La réponse en S donne le **gain statique** $K$, la **constante de temps** $\tau$ (avec la tangente au point le plus raide) et le **retard pur** $T_u$.

Ziegler et Nichols proposent alors ce réglage de départ. Il est vif : la sortie dépasse souvent la consigne, et on réduit ensuite le gain.

| Correcteur | $K_p$ | $T_i$ | $T_d$ |
|---|---|---|---|
| P | $\tau / (K T_u)$ | — | — |
| PI | $0{,}9 \, \tau / (K T_u)$ | $3{,}3 \, T_u$ | — |
| PID | $1{,}2 \, \tau / (K T_u)$ | $2 \, T_u$ | $0{,}5 \, T_u$ |

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $e_c$ | consigne | 0,30 m/s |
| $\varepsilon$ | erreur $e_c - m$ | 0,06 m/s en régime |
| $K_p$, $T_i$, $T_d$ | gains du PID | 4 ; 2 s ; 0,25 s |
| $K$, $\tau$ | gain et constante de temps du procédé | 1 (m/s)/V ; 2 s |
| $t_r$ | temps de réponse à 5 % | 1,2 s en P ; 1,5 s en PI |
| $\varepsilon_s$ | erreur statique | 0,06 m/s en P ; 0 en PI |

## Le regard du Système international

Les formules de la régulation s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela.

On y ajoute des unités dérivées : le volt (V) pour la commande du variateur, la seconde (s) pour $T_i$, $T_d$, $\tau$, et la vitesse en m/s. La milliseconde de la scrutation se convertit en seconde avant tout calcul : $1\text{ ms} = 10^{-3}\text{ s}$.

**La scrutation de l'automate M221, en secondes.** L'automate M221 scrute le programme toutes les $10\text{ ms}$ :

$$\Delta t_{scrutation} = 10\,\text{ms} = 0{,}010\,\text{s}$$

soit 100 mesures par seconde : c'est rapide devant un convoyeur qui répond en 1 s ou 2 s. Dans le correcteur PID, chaque terme se ramène à l'unité de la consigne (m/s) :

$$T_d\,\frac{d\varepsilon}{dt} \quad : \quad \text{s} \times \frac{\text{m/s}}{\text{s}} = \frac{\text{m}}{\text{s}} \;✓$$

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\varepsilon = e_c - m$ | m/s | $\frac{\text{m}}{\text{s}} - \frac{\text{m}}{\text{s}} = \frac{\text{m}}{\text{s}}$ ✓ |
| $A = K_p\,\varepsilon$ | $K_p$ en V/(m/s), $\varepsilon$ en m/s | $\frac{\text{V}}{\text{m/s}} \times \frac{\text{m}}{\text{s}} = \text{V}$ ✓ |
| $A = K_p\left(\varepsilon + \dfrac{1}{T_i}\displaystyle\int \varepsilon\,dt\right)$ | $T_i$ en s | $\frac{1}{\text{s}} \times \frac{\text{m}}{\text{s}} \times \text{s} = \frac{\text{m}}{\text{s}}$ ✓ |
| $A = K_p\left(\varepsilon + \dfrac{1}{T_i}\displaystyle\int \varepsilon\,dt + T_d\dfrac{d\varepsilon}{dt}\right)$ | $T_d$ en s | $\text{s} \times \frac{\text{m/s}}{\text{s}} = \frac{\text{m}}{\text{s}}$ ✓ |
| $H(p) = \dfrac{K}{1 + \tau p}$ | $\tau$ en s, $p$ en s⁻¹, $K$ en unité sortie / V | $\tau p$ sans unité ✓ |
| $\varepsilon_s = \dfrac{e_c}{1 + K K_p}$ | m/s | m/s ✓ |
| $\tau_{BF} = \dfrac{\tau}{1 + K K_p}$ | s | s ✓ |
| $t_r \approx 3\,\tau_{BF}$ | s | s ✓ |
| $s(t) = K_{BF}\,e_c\left(1 - e^{-t/\tau_{BF}}\right)$ | m/s, $t$ en s | exposant $\frac{\text{s}}{\text{s}} = 1$ sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (ms, tr/min, kWh, mbar, °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : Grafcet, API,<br/>scan (ch. 4)"] --> B["1re : boucle fermée,<br/>correcteur PID"]
    B --> C["Variateur du moteur<br/>(ch. 3) : U/f réglé"]
    B --> D["Sécurité (ch. 10) :<br/>la boucle doit rester stable"]
```

Le Grafcet de 2de décrivait la séquence (étapes, transitions) ; ce chapitre ajoute la **régulation continue**. La vitesse du convoyeur n'est plus « marche/arrêt », elle est asservie à 0,30 m/s par le variateur piloté par le M221 (scrutation 10 ms, [chapitre 3 de 2de](../technologie-seconde/03-chaine-information-capteurs-can.md)).

# Exemple travaillé

**Régler la vitesse du convoyeur de la cellule à 0,30 m/s.** Le variateur + moteur + convoyeur forment un procédé du premier ordre : $H(p) = K/(1 + \tau p)$ avec $K = 1$ (m/s)/V et $\tau = 2\,\text{s}$.

On essaie d'abord un correcteur **P** de gain $K_p = 4$, puis on ajoute le terme **I** ($T_i = 2\,\text{s}$). Calculer l'erreur statique, le temps de réponse et simuler la réponse indicielle.

**Étape 1, correcteur P seul.** Gain de la BF : $K K_p = 4$ ; $K_{BF} = 4/5 = 0{,}8$ ;

$$s(\infty) = 0{,}8 \times 0{,}30 = 0{,}24\,\text{m/s} \qquad \varepsilon_s = \frac{0{,}30}{1 + 4} = 0{,}06\,\text{m/s}$$

Le convoyeur plafonne à 0,24 m/s : **inacceptable** (le cahier des charges demande 0,30 m/s).

**Étape 2, constante de temps et temps de réponse.**

$$\tau_{BF} = \frac{2}{1 + 4} = 0{,}4\,\text{s} \qquad t_r \approx 3 \times 0{,}4 = 1{,}2\,\text{s}$$

**Étape 3, ajout du terme I (PI).** Avec $T_i = 2\,\text{s}$, l'erreur statique devient **nulle** : $s(\infty) = 0{,}30\,\text{m/s}$ ✓. Comme $T_i$ est égal à $\tau$, la vitesse monte sans dépasser. La constante de temps devient $\tau/(K K_p) = 0{,}5\,\text{s}$, d'où $t_r \approx 1{,}5\,\text{s}$.

**Étape 4, simulation (Euler, Δt = 0,05 s).** Équation du procédé : $\tau \dfrac{ds}{dt} = K A - s$, avec $A = K_p \varepsilon$ (P) puis $A = K_p (\varepsilon + \frac{1}{T_i} \int \varepsilon)$ (PI).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

K, tau, Kp, Ti, dt, T = 1.0, 2.0, 4.0, 2.0, 0.05, 6.0
ec = 0.30

def simuler(avec_i):
    s, integ, t = 0.0, 0.0, 0.0
    tr = None
    while t < T:
        eps = ec - s
        A = Kp * eps + (Kp / Ti * integ if avec_i else 0.0)
        s = s + (K * A - s) / tau * dt
        integ = integ + eps * dt
        t = t + dt
        if tr is None and s >= 0.95 * (ec if avec_i else Kp * ec / (1 + Kp)):
            tr = t
    return s, tr

sP, trP = simuler(False)
sPI, trPI = simuler(True)
print("P seul : s(infini) =", fr(sP, 3), "m/s ; erreur statique =",
      fr(ec - sP, 3), "m/s ; tr 5% ~", fr(trP, 2), "s (theorie 1,2 s)")
print("PI : s(infini) =", fr(sPI, 3), "m/s ; erreur statique =",
      fr(ec - sPI, 4), "m/s ; tr 5% ~", fr(trPI, 2), "s")
```

![Trois courbes de vitesse en 6 s : P seul s'arrête à 0,24 m/s, le PI bien réglé rejoint 0,30 m/s sans dépasser, un PI trop vif monte à 0,35 m/s puis revient à 0,30 m/s](img/04-reponse-indicielle.svg)

**Sur le graphe.**

- **Courbe bleue (P).** $s(t) = 0{,}24(1 - e^{-t/0{,}4})$ : à $t = 1{,}2\,\text{s}$, $s = 0{,}228\,\text{m/s}$ (95 % de 0,24) ; la courbe s'arrête sur 0,24 m/s, sous la consigne.
- **Courbe verte (PI).** Avec $T_i = 2\,\text{s}$, la courbe rejoint 0,30 m/s sans dépasser : l'intégrale a effacé l'erreur statique.
- **Courbe orange (PI trop vif).** Avec $T_i = 0{,}5\,\text{s}$, la vitesse monte à 0,35 m/s, soit 17 % de trop, puis revient.
- **Interprétation.** P seul est imprécis. Le PI est précis, et le choix de $T_i$ décide s'il dépasse ou non.

# Pièges classiques

> **Piège classique** : régler en boucle ouverte en croyant que la boucle fermée fera le reste. Une consigne de 0,30 m/s envoyée « en direct » au variateur donne une vitesse réelle différente (rendement, charge, frottements) : sans capteur ni comparateur, aucune correction. **Détection** : une régulation sans capteur de retour n'est pas un asservissement.

> **Piège n°2** : un correcteur P seul laisse toujours une erreur statique. Avec $K_p = 4$, $\varepsilon_s = 0{,}06\,\text{m/s}$ (20 %) : augmenter $K_p$ à 40 la réduit à 0,0073 m/s. Mais une vraie machine a des retards : avec un gain trop fort, elle se met à osciller. **Détection** : $\varepsilon_s = e_c/(1 + K K_p)$ ne s'annule jamais en P ; il faut le terme I.

> **Piège n°3** : un terme D trop fort amplifie le bruit du capteur. $T_d$ agit sur $d\varepsilon/dt$ : un capteur bruyant (quantum 2,44 mV, [chapitre 3 de 2de](../technologie-seconde/03-chaine-information-capteurs-can.md)) fait varier $\varepsilon$ à chaque scan de 10 ms, et la dérivée amplifie ce bruit. **Détection** : partir d'un $T_d$ faible, 0,25 s ici, puis l'augmenter prudemment.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Erreur instantanée

**Difficulté : 1/5**

Consigne $e_c = 0{,}30\,\text{m/s}$, mesure $m = 0{,}28\,\text{m/s}$. Calculer $\varepsilon$ et la commande d'un correcteur P de gain $K_p = 4$.

**Solution**

$$\varepsilon = 0{,}30 - 0{,}28 = 0{,}02\,\text{m/s} \qquad A = 4 \times 0{,}02 = 0{,}08\,\text{V}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("epsilon =", fr(0.30 - 0.28, 3), "m/s ; A = Kp x epsilon =",
      fr(4 * 0.02, 2), "V")
```

::: demonstration
**Données.** $e_c = 0{,}30\,\text{m/s}$, $m = 0{,}28\,\text{m/s}$, $K_p = 4$.

**On cherche.** $\varepsilon$ et $A$.

**Raisonnement.** Démonstration directe : $\varepsilon = e_c - m$ ; $A = K_p \varepsilon$.

**Conclusion.** $\varepsilon = 0{,}02\,\text{m/s}$ ; $A = 0{,}08\,\text{V}$. Analyse d'unités : m/s ✓ ; V ✓.
:::

## Exercice 2 — Erreur statique en P

**Difficulté : 2/5**

Procédé $K = 1$, $\tau = 2\,\text{s}$, correcteur P $K_p = 9$, consigne $e_c = 0{,}30\,\text{m/s}$. Calculer $\varepsilon_s$, $s(\infty)$ et $\tau_{BF}$.

**Solution**

$$\varepsilon_s = \frac{0{,}30}{1 + 9} = 0{,}03\,\text{m/s} \qquad s(\infty) = 0{,}27\,\text{m/s} \qquad \tau_{BF} = \frac{2}{10} = 0{,}2\,\text{s}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("eps_s = 0,30 / (1 + 9) =", fr(0.30 / 10, 3), "m/s ; s(inf) =",
      fr(0.30 - 0.03, 2), "m/s ; tau_BF =", fr(2 / 10, 2), "s")
```

::: demonstration
**Données.** $K = 1$, $K_p = 9$, $e_c = 0{,}30$.

**On cherche.** $\varepsilon_s$, $s(\infty)$, $\tau_{BF}$.

**Raisonnement.** Démonstration directe : $\varepsilon_s = e_c/(1+K K_p)$ ; $s(\infty) = e_c - \varepsilon_s$ ; $\tau_{BF} = \tau/(1+K K_p)$.

**Conclusion.** 0,03 m/s ; 0,27 m/s ; 0,2 s. Analyse d'unités : m/s ✓ ; s ✓.
:::

## Exercice 3 — Temps de réponse

**Difficulté : 3/5**

Avec $\tau_{BF} = 0{,}5\,\text{s}$ (réglage PI de l'exemple travaillé), calculer $t_r$ à 5 % et la valeur de $s$ à $t = t_r$ pour un échelon de 0,30 m/s avec PI ($s(\infty) = 0{,}30$).

**Solution**

$$t_r \approx 3 \times 0{,}5 = 1{,}5\,\text{s} \qquad s(t_r) = 0{,}30 \times (1 - e^{-3}) = 0{,}30 \times 0{,}9502 = 0{,}285\,\text{m/s}$$

(95 % de la consigne, d'où le nom « temps de réponse à 5 % »).

```python run
import math
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
tr = 3 * 0.5
print("tr =", fr(tr, 2), "s ; s(tr) = 0,30 x (1 - e^-3) =",
      fr(0.30 * (1 - math.exp(-3)), 3), "m/s (95 % de 0,30)")
```

::: demonstration
**Données.** $\tau_{BF} = 0{,}5\,\text{s}$, $s(\infty) = 0{,}30\,\text{m/s}$.

**On cherche.** $t_r$ et $s(t_r)$.

**Raisonnement.** Démonstration directe : $s(t) = s(\infty)(1 - e^{-t/\tau_{BF}})$ ; à 95 %, $e^{-t/\tau} = 0{,}05$, soit $t = \tau \ln 20 \approx 3\tau$.

**Conclusion.** $t_r = 1{,}5\,\text{s}$ ; $s(t_r) = 0{,}285\,\text{m/s}$. Analyse d'unités : s ✓ ; m/s ✓.
:::

## Exercice 4 — Action I cumulée

**Difficulté : 3/5**

$K_p = 4$, $T_i = 2\,\text{s}$. L'erreur vaut 0,05 m/s en moyenne pendant 3 s. Calculer la contribution de l'action I à la commande.

**Solution**

$$A_I = \frac{K_p}{T_i} \int \varepsilon \, dt \approx \frac{4}{2} \times 0{,}05 \times 3 = 0{,}3\,\text{V}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("A_I = (4/2) x 0,05 x 3 =", fr(4 / 2 * 0.05 * 3, 2), "V")
```

::: demonstration
**Données.** $K_p = 4$, $T_i = 2\,\text{s}$, $\int \varepsilon \, dt = 0{,}15\,\text{m}$ (0,05 m/s × 3 s).

**On cherche.** $A_I$.

**Raisonnement.** Démonstration directe : $A_I = \frac{K_p}{T_i} \int \varepsilon\,dt$.

**Conclusion.** $A_I = 0{,}3\,\text{V}$. Analyse d'unités : V/(m/s) × (1/s) × m = V ✓.
:::

## Exercice 5 — Action D sur une rampe d'erreur

**Difficulté : 4/5**

$K_p = 4$, $T_d = 0{,}25\,\text{s}$. L'erreur passe de 0,20 à 0,10 m/s en 0,1 s. Calculer $A_D = K_p T_d \, d\varepsilon/dt$ et interpréter le signe.

**Solution**

$$\frac{d\varepsilon}{dt} \approx \frac{0{,}10 - 0{,}20}{0{,}1} = -1\,\text{m/s}^2 \qquad A_D = 4 \times 0{,}25 \times (-1) = -1\,\text{V}$$

L'erreur diminue : la dérivée est négative, l'action D **freine** la commande (elle amortit).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("d eps/dt = (0,10 - 0,20)/0,1 =", fr((0.10 - 0.20) / 0.1, 1),
      "m/s2 ; A_D = 4 x 0,25 x (-1) =", fr(4 * 0.25 * -1, 1), "V (freinage)")
```

::: demonstration
**Données.** $K_p = 4$, $T_d = 0{,}25\,\text{s}$, $\Delta\varepsilon = -0{,}10\,\text{m/s}$ en $\Delta t = 0{,}1\,\text{s}$.

**On cherche.** $A_D$.

**Raisonnement.** Démonstration directe : $A_D = K_p T_d \, d\varepsilon/dt$.

**Conclusion.** $A_D = -1\,\text{V}$ : action amortissante. Analyse d'unités : V/(m/s) × s × (m/s)/s = V ✓.
:::

## Exercice 6 — Ziegler-Nichols

**Difficulté : 4/5**

Réponse en BO du procédé à un échelon : gain $K = 1$, constante de temps $\tau = 2\,\text{s}$ lue avec la tangente, retard pur $T_u = 0{,}5\,\text{s}$. Donner le réglage PID de Ziegler-Nichols.

**Solution**

$$K_p = \frac{1{,}2 \times 2}{1 \times 0{,}5} = 4{,}8 \qquad T_i = 2 \times 0{,}5 = 1\,\text{s} \qquad T_d = 0{,}5 \times 0{,}5 = 0{,}25\,\text{s}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Kp = 1.2 * 2 / (1 * 0.5)
print("ZN PID : Kp =", fr(Kp, 1), "; Ti =", fr(2 * 0.5, 1), "s ; Td =",
      fr(0.5 * 0.5, 2), "s")
```

::: demonstration
**Données.** $K = 1$, $\tau = 2\,\text{s}$, $T_u = 0{,}5\,\text{s}$.

**On cherche.** $K_p$, $T_i$, $T_d$ (ZN).

**Raisonnement.** Démonstration directe : tableau de Ziegler-Nichols (PID : 1,2 τ/(K Tu) ; 2 Tu ; 0,5 Tu).

**Conclusion.** $K_p = 4{,}8$ ; $T_i = 1\,\text{s}$ ; $T_d = 0{,}25\,\text{s}$. Analyse d'unités : s ✓.
:::

## Exercice 7 — Régulation de la dépression des ventouses (exercice pivot : régulation pneumatique)

**Difficulté : 5/5**

Le robot à ventouses de la cellule doit maintenir une dépression de consigne $e_c = 0{,}60\,\text{bar}$. Le capteur de vide (0–1 bar, 4–20 mA) mesure la dépression réelle ; le distributeur proportionnel règle la pression d'alimentation du générateur de vide.

Le procédé (générateur de vide + ventouses) a pour fonction de transfert $H(p) = K/(1+\tau p)$ avec $K = 0{,}5\,\text{bar/V}$ et $\tau = 1{,}5\,\text{s}$. On règle un **PID** avec $K_p = 6$, $T_i = 1{,}5\,\text{s}$, $T_d = 0{,}3\,\text{s}$. Une perturbation (carton poreux) fait chuter la dépression de 0,10 bar.

![La consigne de 0,60 bar et la mesure arrivent au comparateur ; suivent le correcteur, le distributeur proportionnel et les ventouses ; un capteur de vide renvoie la mesure, 13,6 mA](img/04-pivot-regulation.svg)

1. Avec un correcteur P seul ($K_p = 6$), calculer l'erreur statique $\varepsilon_s$ et la dépression finale $s(\infty)$.
2. Montrer qu'avec le terme I ($T_i = 1{,}5\,\text{s}$), l'erreur statique redevient nulle après la perturbation.
3. Le capteur de vide sort en 4–20 mA sur 0–1 bar : calculer le courant $I$ correspondant à $e_c = 0{,}60\,\text{bar}$. Calculer la force de maintien $F = p \, S$ d'une ventouse de 30 mm de diamètre à 0,60 bar.

**Rappel.** La boucle 4–20 mA vaut $I = 4 + 16 \, p / p_{max}$ ([mesures et capteurs, 2de](../technologie-seconde/07-mesures-etalonnage-incertitudes.md)) ; la force d'un vérin/ventouse vaut $F = p \, S$ avec $S = \pi D^2/4$ ([chaîne d'énergie, 2de](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md)).

**Solution**

1. **P seul.** $K K_p = 0{,}5 \times 6 = 3$ ;

   $$\varepsilon_s = \frac{0{,}60}{1 + 3} = 0{,}15\,\text{bar} \qquad s(\infty) = 0{,}60 - 0{,}15 = 0{,}45\,\text{bar}$$

   La marge serait trop faible pour lever le carton : insuffisant.

2. **Avec I.** L'intégrale cumule l'erreur tant qu'elle persiste : après la perturbation, $\int \varepsilon \, dt$ croît jusqu'à ce que $s$ revienne à 0,60 bar ; alors $\varepsilon = 0$ et l'intégrale se fige : $\varepsilon_s = 0$ ✓.

3. **Courant et force.**

   $$I = 4 + 16 \times \frac{0{,}60}{1} = 4 + 9{,}6 = 13{,}6\,\text{mA}$$

   $$p = 0{,}60\,\text{bar} = 60\,000\,\text{Pa} \qquad S = \frac{\pi \times (0{,}030)^2}{4} = 7{,}0686 \times 10^{-4}\,\text{m}^2 \qquad F = 60\,000 \times 7{,}0686 \times 10^{-4} = 42{,}41\,\text{N}$$

   Par ventouse ; les 4 ventouses tiennent $4 \times 42{,}41 = 169{,}6\,\text{N}$, soit le poids d'une masse de 17,3 kg. C'est assez pour un carton de 12 kg immobile, avec une marge de 1,44. Si on exige 1,5, il faut viser 0,65 bar : c'est l'objet du [chapitre 5](05-capteurs-metrologie.md).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
K, Kp = 0.5, 6
eps_s = 0.60 / (1 + K * Kp)
I = 4 + 16 * 0.60 / 1.0
p = 0.60 * 1e5
S = math.pi / 4 * 0.030 ** 2
F = p * S
print("P seul : eps_s =", fr(eps_s, 3), "bar ; s(inf) =", fr(0.60 - eps_s, 2),
      "bar ; avec I : eps_s = 0")
print("I(0,60 bar) =", fr(I, 1), "mA ; F ventouse =", fr(F, 2),
      "N ; 4 ventouses =", fr(4 * F, 1), "N (", fr(4 * F / 9.81, 1), "kg)")
```

::: demonstration
**Données.** $K = 0{,}5\,\text{bar/V}$, $\tau = 1{,}5\,\text{s}$, $K_p = 6$, $e_c = 0{,}60\,\text{bar}$, boucle 4–20 mA, ventouse D = 30 mm.

**On cherche.** $\varepsilon_s$ (P), $I$, $F$.

**Raisonnement.** Démonstration directe : $\varepsilon_s = e_c/(1+K K_p)$ ; $I = 4 + 16 p/p_{max}$ ; $F = p \pi D^2/4$.
**Étape 1, erreur statique en P.** $\varepsilon_s = 0{,}15\,\text{bar}$ ; $s(\infty) = 0{,}45\,\text{bar}$.
**Étape 2, terme I.** $\varepsilon_s = 0$ en PI/PID.
**Étape 3, courant.** $I = 13{,}6\,\text{mA}$.
**Étape 4, force.** $F = 42{,}41\,\text{N}$ par ventouse, 169,6 N pour 4 (≈ 17,3 kg > 12 kg ✓).

**Conclusion.** Le PID maintient 0,60 bar malgré la perturbation ; la ventouse tient le carton avec une marge de 1,44. Analyse d'unités : bar ✓, mA ✓, N ✓.

**Source.** [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, université de Lorraine, 2020](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que calcule une boucle fermée en permanence ?
2. Quelles sont les trois qualités d'un asservissement ?
3. Que devient l'erreur avec un correcteur P seul ?
4. Quelle action annule cette erreur ?
5. Combien vaut le temps de réponse à 5 % d'un premier ordre ?

**Solution**

1. L'écart entre la consigne et la mesure. À revoir : [La boucle fermée compare consigne et mesure](#la-boucle-fermee-compare-consigne-et-mesure).
2. La précision, la rapidité et la stabilité. À revoir : [Les trois qualités d'un asservissement](#les-trois-qualites-d-un-asservissement).
3. Elle diminue si le gain augmente, mais elle ne s'annule pas. À revoir : [Pièges classiques](#pieges-classiques).
4. L'action I, qui additionne l'erreur au cours du temps. À revoir : [Le correcteur PID en trois actions](#le-correcteur-pid-en-trois-actions).
5. Environ 3 fois sa constante de temps. À revoir : [Temps de réponse d'un premier ordre bouclé](#temps-de-reponse-d-un-premier-ordre-boucle).

## L'essentiel

- Boucle fermée : $\boldsymbol{\varepsilon = e_c - m}$ ; le correcteur transforme l'erreur en commande, le capteur referme la boucle.
- Correcteur PID :
  - $\boldsymbol{A = K_p \left( \varepsilon + \dfrac{1}{T_i} \int \varepsilon\,dt + T_d \, \dfrac{d\varepsilon}{dt} \right)}$
- P réagit, I annule l'erreur statique, D amortit.
- Procédé du 1er ordre : $\boldsymbol{H(p) = \dfrac{K}{1 + \tau p}}$ ; en BF avec P : $\boldsymbol{\varepsilon_s = \dfrac{e_c}{1 + K K_p}}$ et $\boldsymbol{\tau_{BF} = \dfrac{\tau}{1 + K K_p}}$.
- Temps de réponse à 5 % : $\boldsymbol{t_r \approx 3\,\tau_{BF}}$ ; réponse : $s(t) = s(\infty)(1 - e^{-t/\tau_{BF}})$.
- Fil rouge : convoyeur $e_c = 0{,}30\,\text{m/s}$, $K = 1$, $\tau = 2\,\text{s}$, $K_p = 4$ → $\varepsilon_s = 0{,}06\,\text{m/s}$ en P, 0 en PI ; $t_r = 1{,}2\,\text{s}$ en P, $1{,}5\,\text{s}$ en PI.
- Image mentale : une boucle qui se corrige elle-même à chaque scan de 10 ms, en comparant sans cesse consigne et mesure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'erreur | $\varepsilon = e_c - m$ | Ex. 1 |
| Erreur statique en P | $\varepsilon_s = e_c/(1 + K K_p)$ | Exemple, ex. 2, 7 |
| Constante de temps en BF | $\tau_{BF} = \tau/(1+K K_p)$ | Ex. 2 |
| Temps de réponse à 5 % | $t_r \approx 3\tau_{BF}$ | Ex. 3 |
| Contribution de l'action I | $A_I = \frac{K_p}{T_i}\int\varepsilon\,dt$ | Ex. 4 |
| Contribution de l'action D | $A_D = K_p T_d \, d\varepsilon/dt$ | Ex. 5 |
| Régler un PID (ZN) | $K_p = 1{,}2\tau/(K T_u)$, $T_i = 2T_u$, $T_d = 0{,}5T_u$ | Ex. 6 |

# Ressources et liens

## Sources du cours

- [Benoît Marx, *Traitement statistique et approche système*, École nationale supérieure de géologie, université de Lorraine, 2020](https://w3.cran.univ-lorraine.fr/perso/benoit.marx/TSAS_ENSG_POLY.pdf) : premier ordre en boucle fermée et précision.
- [Olivier Bachelier, *Sensibilisation à des concepts de l'automatique*, université de Poitiers, annexe K](https://www.lias-lab.fr/perso/olivierbachelier/reserve_docs/colp.pdf) : règles de Ziegler-Nichols, tableau 3.
- [Ministère de l'Éducation nationale, *Programmes de spécialité de première STI2D*, BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) : systèmes asservis en première STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Automatique : Grafcet, API, scrutation (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [mesures et capteurs (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md)
- [Cours — asservissement, correcteur PID, réglage (recherche YouTube)](https://www.youtube.com/results?search_query=asservissement+correcteur+PID+r%C3%A9glage+cours+STI2D)
- [Cours — Ziegler-Nichols, réponse indicielle (recherche YouTube)](https://www.youtube.com/results?search_query=Ziegler+Nichols+r%C3%A9ponse+indicielle+syst%C3%A8me+premier+ordre)
