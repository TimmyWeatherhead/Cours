---
id: Timmy-IND-SER-ETAT-007
titre: Représentation d'état, commander avec position et vitesse
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, représentation d'état, retour d'état, observateur, automatique, placement de pôles]
metiers: [Automatisme, Conception mécanique et calcul, Maintenance]
ordre: 7
resume: Pour freiner devant un mur, la distance ne suffit pas, il faut aussi la vitesse. Ces nombres qui résument une machine s'appellent son état. Ce cours les choisit, s'en sert pour régler un chariot sans dépassement, montre comment deviner une vitesse que l'on ne mesure pas, et dit ce que l'on ne pourra jamais commander.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [fonction de transfert et Laplace](fonction-transfert-laplace.md), [motoriser un axe](motoriser-un-axe.md), [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (mathématiques) · **Sert à** : [jumeau numérique](../fil-3-acquisition-et-integration/jumeau-numerique.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R6.02 « Mathématiques Appliquées et Outils Scientifiques » : la représentation d'état n'est pas nommée dans ce programme

**À la fin de ce cours, vous saurez :**

- choisir les nombres qui résument une machine (exercice 1) ;
- calculer l'état suivant, pas à pas (exercice 2) ;
- régler un chariot en respectant son moteur (exercices 3 et 4) ;
- repérer ce qui échappe à la commande ou à la mesure (exercices 5 et 6) ;
- construire un observateur qui devine la vitesse (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Freiner devant un mur

Vous roulez à vélo, et un mur se trouve à dix mètres. Faut-il freiner ? À 5 km/h, non. À 50 km/h, c'est trop tard. La **position** seule ne permet pas de décider. Avec la **vitesse**, on sait tout ce qu'il faut pour prévoir la suite.

L'**état** d'une machine est la plus petite liste de nombres qui permet de prévoir la suite, si l'on connaît aussi la commande.

::: facile
La distance seule trompe.
Il faut aussi la vitesse.
Ces 2 nombres forment l'état.
:::

## Deux ressorts invisibles

Pour ramener un chariot à sa place, on lui applique une force calculée :

- une part **proportionnelle à l'écart**, comme un ressort qui le rappelle ;
- une part **proportionnelle à la vitesse**, comme un amortisseur qui le calme.

Ces deux objets n'existent pas. Le moteur les imite. On règle leur raideur dans un programme, sans changer une seule pièce.

![Un chariot rappelé par un ressort et un amortisseur imités par le moteur](img/etat-ressort.svg)

**Sur le schéma.**

- **En bleu.** Le rappel : plus on est loin, plus il tire.
- **En orange.** L'amortisseur : plus on va vite, plus il retient.
- **Interprétation.** Sans amortisseur, le chariot oscille. Sans rappel, il s'arrête n'importe où.

::: facile
Le moteur imite un ressort.
Il imite aussi un amortisseur.
On règle les 2 dans le programme.
:::

## Deviner ce que l'on ne mesure pas

Dans un train sans compteur, vous regardez passer les bornes. Vous devinez la vitesse, puis vous corrigez à chaque borne. Un **observateur** fait cela : il fait tourner un petit modèle de la machine, et le corrige avec ce que l'on mesure.

::: facile
On voit passer les bornes.
On devine la vitesse.
On corrige à chaque borne.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| État $x$ | les nombres qui résument la machine | position et vitesse |
| Commande $u$ | ce que l'on décide | la force du moteur |
| Mesure $y$ | ce que l'on voit | la position |
| Retour d'état | commander à partir de tout l'état | $u = -k_1 p - k_2 v$ |
| Pôles | les nombres qui disent si ça se calme, et à quelle vitesse | −5 et −5 |
| Observateur | un calcul qui devine l'état | la vitesse estimée |

::: facile
État : ce qu'il faut savoir.
Commande : ce que l'on fait.
Mesure : ce que l'on voit.
:::

# Les règles et les outils

## Écrire une machine en deux lignes

Un chariot de masse $m$, freiné par un frottement $f$, a une position $p$ et une vitesse $v$ :

- $p' = v$ ;
- $v' = -\dfrac{f}{m}\,v + \dfrac{1}{m}\,u$.

On range ces coefficients dans des tableaux. L'écriture devient la même pour toutes les machines : $x' = A\,x + B\,u$ et $y = C\,x$. Ici :

- $A = \begin{pmatrix} 0 & 1 \\ 0 & -f/m \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 1/m \end{pmatrix}$ et $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$.

Les pôles de la machine sont les **valeurs propres** de $A$.

## Choisir le comportement, puis calculer les gains

On choisit la rapidité $\omega$ (en rad/s) et l'amortissement $z$. Avec $z = 1$, il n'y a pas de dépassement. Les deux gains sont alors :

$$k_1 = m\,\omega^2 \qquad k_2 = 2\,z\,m\,\omega - f$$

::: demonstration Placer les pôles d'un chariot

**Données.** Le mouvement suit $m\,p'' = u - f\,p'$. La commande est $u = -k_1\,p - k_2\,p'$. Le comportement voulu s'écrit $p'' + 2 z \omega\,p' + \omega^2\,p = 0$.

**On cherche.** Les gains $k_1$ et $k_2$.

**Raisonnement.** Démonstration directe : on remplace la commande, puis on compare avec l'équation voulue.

:::: calcul Identifier deux équations
- [3] On remplace $u$ : $m\,p'' = -k_1\,p - (k_2 + f)\,p'$.
- [3] On divise par $m$ : $p'' + \dfrac{f + k_2}{m}\,p' + \dfrac{k_1}{m}\,p = 0$.
- [4] Les deux équations coïncident si $\dfrac{k_1}{m} = \omega^2$ et $\dfrac{f + k_2}{m} = 2 z \omega$.
- [1] On isole les gains :

  $$k_1 = m\,\omega^2 \qquad k_2 = 2\,z\,m\,\omega - f$$

::::

**Conclusion.** $k_1$ est en newtons par mètre, comme un ressort. $k_2$ est en newtons par mètre par seconde, comme un amortisseur.

**Source.** [Institut de technologie du Massachusetts (MIT), représentation d'état des systèmes linéaires](https://web.mit.edu/2.14/www/Handouts/StateSpace.pdf)

:::

Avec $z = 1$, l'écart tombe sous 5 % après environ $4{,}7/\omega$ secondes.

## Deux questions avant de régler

- **Commandable ?** La commande agit-elle, directement ou non, sur chaque nombre de l'état ? Une remorque décrochée ne répond plus au volant.
- **Observable ?** Les mesures permettent-elles de retrouver chaque nombre ? Un compteur de vitesse ne dit pas dans quelle ville vous êtes.

Si la réponse est non, aucun réglage n'y changera rien. Il faut ajouter un moteur ou un capteur.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonction de transfert<br/>(BAC+3)"] --> C["Représentation d'état<br/>(BAC+3)"]
    B["Motoriser un axe<br/>(BAC+2)"] --> C
    C --> D["Jumeau numérique<br/>(BAC+3)"]
```

# Exemple travaillé

**Le chariot de 40 kg.** Il est à 10 cm de sa place, à l'arrêt. Le frottement vaut $f = 20$ N·s/m. On veut le ramener en 1 s environ, sans dépasser.

**Étape 1, choisir.** Sans dépassement : $z = 1$. En 1 s : $\omega = 5$ rad/s, car $4{,}7/5 = 0{,}95$ s.

**Étape 2, calculer.** $k_1 = 40 \times 25 = 1\,000$ N/m. $k_2 = 2 \times 40 \times 5 - 20 = 380$ N·s/m.

**Étape 3, vérifier la force.** Au départ, $u = -1\,000 \times 0{,}1 = -100$ N. Le moteur le permet.

**Étape 4, simuler.** On calcule l'état toutes les millisecondes. À 1 s, il reste 4 mm.

**Étape 5, essayer autre chose.** Avec $k_2 = 40$, l'amortissement tombe à 0,15. Le chariot dépasse de 6 cm de l'autre côté, et recommence.

![Position du chariot avec un bon amortissement, puis avec trop peu](img/etat-reponse.svg)

**Sur le graphe.**

- **Courbe bleue.** $k_2 = 380$ : retour direct.
- **Courbe rouge.** $k_2 = 40$ : même rappel, et des oscillations.
- **Interprétation.** Le gain sur la vitesse fait toute la différence.

```python run
MASS, FRICTION = 40.0, 20.0


def simulate(k1, k2, seconds=3.0, step=0.001, mass=MASS):
    """Cart state from 10 cm away, at rest."""
    pos, speed, path = 0.1, 0.0, []
    for _ in range(round(seconds / step)):
        force = -k1 * pos - k2 * speed
        accel = (force - FRICTION * speed) / mass
        speed += accel * step
        pos += speed * step
        path.append(pos)
    return path


def gains(omega, damping):
    return (MASS * omega ** 2,
            2 * damping * MASS * omega - FRICTION)


for damping in (1.0, 0.7, 0.15):
    k1, k2 = gains(5, damping)
    path = simulate(k1, k2)
    late = max(i for i, p in enumerate(path) if abs(p) > 0.005)
    over = max(0, -min(path)) * 1000
    calm = f"calmé à {late / 1000 + 0.001:.2f} s"
    if late > 2900:
        calm = "encore agité après 3 s"
    print(f"z = {damping:.2f} : k2 = {k2:.0f},"
          f" dépasse de {over:.0f} mm, {calm}"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : oublier un nombre de l'état. **Copie fautive :** « L'état du chariot est sa position. » **Diagnostic :** deux chariots au même endroit, à des vitesses différentes, n'ont pas le même avenir. **Correction :** position et vitesse.

> **Piège n°2** : demander toujours plus vite. **Copie fautive :** « $\omega = 50$, il arrivera en 0,1 s. » **Diagnostic :** la force est multipliée par cent. **Correction :** partir de la force possible, puis calculer $\omega$.

> **Piège n°3** : dériver une position bruitée. **Copie fautive :** « La vitesse, c'est l'écart divisé par 1 ms. » **Diagnostic :** le moindre bruit est multiplié par mille. **Correction :** filtrer, ou utiliser un observateur.

> **Piège n°4** : croire que l'erreur s'annule toujours. **Copie fautive :** « Le retour d'état ramène à zéro. » **Diagnostic :** une poussée constante laisse un écart. **Correction :** ajouter une action intégrale.

> **Piège n°5** : mélanger les signes. **Copie fautive :** « $u = +k_1 p$. » **Diagnostic :** le ressort pousse au lieu de rappeler, et le chariot s'enfuit. **Correction :** essayer d'abord à petite force, une main sur l'arrêt d'urgence.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quels nombres ?

**Difficulté : 1/5**

**Énoncé.** Donnez un état pour chaque système.

1. Une cuve que l'on remplit.
2. Un pendule.
3. Une pièce chauffée, dont les murs épais gardent la chaleur.

**Solution**

1. **Le niveau.** Un seul nombre : sa vitesse dépend du débit, que l'on commande.
2. **L'angle et la vitesse de rotation.**
3. **La température de l'air et celle des murs.** Après une aération, l'air est froid et les murs sont chauds : l'air remonte vite. Avec l'air seul, on ne pourrait pas le prévoir.

## Exercice 2 — Trois pas à la main

**Difficulté : 2/5**

**Énoncé.** On prend le chariot et les gains de l'exemple, avec un pas de 0,1 s. L'état de départ est $p = 0{,}1$ m et $v = 0$. À chaque pas : on calcule $u$, puis $v'$. On avance ensuite $p$ et $v$ avec les anciennes valeurs.

1. Calculez l'état après un pas.
2. Calculez-le après deux pas, puis trois.
3. Pourquoi ce calcul est-il grossier ?

**Solution**

1. **$p = 0{,}1$ et $v = -0{,}25$.** $u = -100$ N, donc $v' = -2{,}5$ m/s².
2. **$p = 0{,}075$ et $v = -0{,}25$, puis $p = 0{,}05$ et $v = -0{,}187\,5$.** Au deuxième pas, $u = -100 + 95 = -5$ N, et le frottement ajoute 5 N : l'accélération est nulle.
3. **0,1 s est long** devant la durée du mouvement. La force change beaucoup pendant ce temps. Un automate calcule souvent toutes les millisecondes.

## Exercice 3 — Le moteur commande le rêve

**Difficulté : 3/5**

**Énoncé.** Le moteur donne 200 N au plus. On garde $z = 1$, et un départ à l'arrêt.

1. Quel $k_1$ au maximum, pour un écart de 10 cm ? Quel $\omega$ ?
2. Et pour un écart de 40 cm ?
3. Comment garder un réglage rapide sans dépasser la force ?

**Solution**

1. **2 000 N/m et 7,1 rad/s.** $\sqrt{2\,000/40}$.
2. **500 N/m et 3,5 rad/s.**
3. **Déplacer la consigne en douceur.** On fait suivre au chariot une position qui avance selon un profil de vitesse. L'écart reste petit à chaque instant.

## Exercice 4 — Deux fois plus lourd

**Difficulté : 3/5**

**Énoncé.** On charge le chariot : 80 kg. Personne ne change les gains, 1 000 et 380.

1. Calculez le nouveau $\omega$ et le nouveau $z$.
2. Que voit l'opérateur ?
3. Que proposer, si la charge change à chaque voyage ?

**Solution**

1. **3,5 rad/s et 0,71.** $\sqrt{1\,000/80}$, et $\dfrac{20 + 380}{2 \times 80 \times 3{,}54}$.
2. **Un retour plus lent, avec un léger dépassement**, d'environ 4 mm. L'axe reste stable.
3. **Régler pour la charge la plus lourde**, ou adapter les gains avec la masse mesurée. On vérifie dans tous les cas la charge la plus légère **et** la plus lourde.

## Exercice 5 — Rien à faire ?

**Difficulté : 4/5**

**Énoncé.** Dites si le système est commandable, puis observable.

1. Deux cuves séparées. La pompe remplit la première. On mesure les deux niveaux.
2. Deux cuves reliées : la première se vide dans la seconde. La pompe remplit la première. On mesure la seconde.
3. Un chariot dont on mesure seulement la vitesse, depuis une position de départ inconnue.

Que faut-il ajouter dans chaque cas défavorable ?

**Solution**

1. **Observable, et non commandable.** Rien n'agit sur la seconde cuve. On ajoute une pompe ou un tuyau.
2. **Commandable et observable.** La pompe agit sur la seconde cuve à travers la première. Et la façon dont le second niveau monte révèle le premier.
3. **Commandable, et non observable.** La position de départ reste inconnue pour toujours. On ajoute un capteur de référence : voilà pourquoi une machine « fait son origine » à l'allumage.

## Exercice 6 — L'écart qui reste

**Difficulté : 4/5**

**Énoncé.** Un tuyau tire le chariot avec une force constante de 50 N. On garde $k_1 = 1\,000$ N/m.

1. Où le chariot s'arrête-t-il ?
2. On double $k_1$. Que gagne-t-on, et que risque-t-on ?
3. On ajoute un troisième nombre à l'état : la somme de l'écart au cours du temps. Pourquoi l'écart disparaît-il ?
4. Quel danger apparaît si le chariot est bloqué par un obstacle ?

**Solution**

1. **À 5 cm de sa place.** À l'arrêt, $k_1\,p = 50$.
2. **2,5 cm au lieu de 5.** La force au départ double aussi, et l'axe devient nerveux.
3. **Tant qu'un écart reste, la somme grandit**, et la force avec elle. Elle ne se stabilise que si l'écart est nul.
4. **La somme s'accumule.** Quand l'obstacle part, le chariot bondit. On limite cette somme, et l'on surveille l'écart maximal.

## Exercice 7 — Deviner la vitesse (exercice pivot : équation différentielle)

**Difficulté : 5/5**

**Énoncé.** On mesure seulement $p$. L'observateur calcule une position $\hat p$ et une vitesse $\hat v$ :

- $\hat p' = \hat v + l_1\,(p - \hat p)$ ;
- $\hat v' = -\dfrac{f}{m}\,\hat v + \dfrac{u}{m} + l_2\,(p - \hat p)$.

**Rappel.** Le cours [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) montre que les solutions de $e'' + 2\omega_0\,e' + \omega_0^2\,e = 0$ tendent vers 0 quand $\omega_0 > 0$, d'autant plus vite que $\omega_0$ est grand.

1. Démontrez l'équation suivie par l'erreur $e = p - \hat p$.
2. Calculez $l_1$ et $l_2$ pour $\omega_0 = 20$ rad/s, avec $f/m = 0{,}5$.
3. Pourquoi choisir l'observateur plus rapide que la commande ?
4. Pourquoi ne pas prendre $\omega_0 = 1\,000$ ?

**Solution**

1. **On soustrait les équations, puis on élimine l'erreur de vitesse.**

::: demonstration

**Données.** La machine suit $p' = v$ et $v' = -a\,v + u/m$, avec $a = f/m$. On pose $e = p - \hat p$ et $g = v - \hat v$.

**On cherche.** Une équation où seule $e$ apparaît.

**Raisonnement.** Démonstration directe : on soustrait, puis on remplace.

:::: calcul Éliminer l'erreur de vitesse
- [3] En soustrayant : $e' = g - l_1\,e$ et $g' = -a\,g - l_2\,e$. La commande $u$ disparaît.
- [3] La première donne $g = e' + l_1\,e$, puis $g' = e'' + l_1\,e'$.
- [4] On remplace dans la seconde : $e'' + l_1\,e' = -a\,(e' + l_1\,e) - l_2\,e$.
- [1] On regroupe :

  $$e'' + (l_1 + a)\,e' + (l_2 + a\,l_1)\,e = 0$$

::::

**Conclusion.** L'erreur, en mètres, ne dépend plus de la commande. On choisit sa disparition avec $l_1$ et $l_2$.

:::

2. **39,5 et 380,25.** On identifie : $l_1 + 0{,}5 = 40$, puis $l_2 + 0{,}5 \times 39{,}5 = 400$.

3. **La commande a besoin d'une bonne vitesse tout de suite.** On prend souvent un observateur trois à cinq fois plus rapide. Ici, 20 contre 5.

4. **Il croirait tout ce que dit le capteur, bruit compris.** Un observateur lent fait confiance au modèle, un observateur rapide fait confiance à la mesure. Le filtre de Kalman calcule le meilleur mélange, à partir des bruits connus.

![Vitesse réelle du chariot et vitesse devinée par l'observateur](img/etat-ex-observateur.svg)

**Sur le graphe.**

- **Courbe bleue.** La vraie vitesse, que personne ne mesure.
- **Courbe orange.** La vitesse devinée, partie d'une position fausse.
- **Interprétation.** Après 0,3 s environ, les deux courbes se confondent.

```python run
MASS, DRAG = 40.0, 0.5
K1, K2 = 1000.0, 380.0


def observer_gains(omega):
    l1 = 2 * omega - DRAG
    return l1, omega ** 2 - DRAG * l1


def run(omega, seconds=1.0, step=0.0005):
    """Control uses only the guessed state."""
    l1, l2 = observer_gains(omega)
    p, v, gp, gv = 0.1, 0.0, 0.08, 0.0
    rows = []
    for i in range(round(seconds / step)):
        if i % 200 == 0:
            rows.append((i * step, v, gv))
        u = -K1 * gp - K2 * gv
        gap = p - gp
        dp, dv = v, -DRAG * v + u / MASS
        dgp = gv + l1 * gap
        dgv = -DRAG * gv + u / MASS + l2 * gap
        p, v = p + dp * step, v + dv * step
        gp, gv = gp + dgp * step, gv + dgv * step
    return rows


def show(value):
    return f"{value + 0.0:7.3f}".replace(".", ",")


print("gains :", observer_gains(20))
print("temps   vraie   devinée")
for t, true, guess in run(20)[:7]:
    print(f"{t:.1f} s".replace(".", ","), show(true), show(guess))
```

**Ce que cela représente.**

- **Données.** Une position mesurée, et un modèle.
- **Méthode.** On impose $e'' + 2\omega_0\,e' + \omega_0^2\,e = 0$ à l'erreur.
- **Résultat.** $l_1 = 39{,}5$ et $l_2 = 380{,}25$.
- **Interprétation.** Un calcul de deux lignes remplace un capteur. Le même principe estime la charge d'une batterie ou la position d'un drone.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Qu'est-ce que l'état d'une machine ?
2. Que fait le gain sur la vitesse ?
3. Pourquoi une machine fait-elle son origine à l'allumage ?
4. À quoi sert un observateur ?
5. Une seule mesure, un seul réglage : la méthode classique suffit. Quel cours lire ?

**Solution**

1. **Les nombres qui suffisent pour prévoir la suite.** À revoir : [Freiner devant un mur](#freiner-devant-un-mur).
2. **Il amortit, comme un frein.** À revoir : [Deux ressorts invisibles](#deux-ressorts-invisibles).
3. **La vitesse seule ne donne pas la position.** À revoir : [Exercice 5](#exercice-5-rien-a-faire).
4. **À deviner ce que l'on ne mesure pas.** À revoir : [Deviner ce que l'on ne mesure pas](#deviner-ce-que-l-on-ne-mesure-pas).
5. **Fonction de transfert et Laplace.** À revoir : [fonction de transfert](fonction-transfert-laplace.md).

## L'essentiel

- L'état résume le passé en quelques nombres.
- Le moteur imite un ressort et un amortisseur.
- On choisit le comportement, puis on calcule les gains.
- La force disponible fixe la rapidité possible.
- Un capteur manquant se remplace parfois par un calcul.
- Trois formules :
  - $\boldsymbol{x' = A\,x + B\,u}$ pour toute machine linéaire
  - $\boldsymbol{k_1 = m\,\omega^2}$ pour le rappel
  - $\boldsymbol{k_2 = 2\,z\,m\,\omega - f}$ pour l'amortissement
- Image mentale : le vélo devant le mur.

# Récapitulatif / antisèche

| Je vois | Je pense | Je fais |
|---|---|---|
| L'axe oscille | pas assez d'amortissement | augmenter $k_2$ |
| L'axe est mou | rappel trop faible | augmenter $k_1$, puis $k_2$ |
| Le moteur sature | $\omega$ trop ambitieux | adoucir la consigne |
| Un écart reste | force constante | ajouter une intégrale limitée |
| Le moteur grésille | vitesse trop bruitée | filtrer, ralentir l'observateur |
| Rien ne change | non commandable, ou non observable | ajouter un moteur ou un capteur |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), représentation d'état des systèmes linéaires](https://web.mit.edu/2.14/www/Handouts/StateSpace.pdf) : la méthode, en anglais.
- [Institut de technologie du Massachusetts (MIT), systèmes de commande en boucle fermée](https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/) : retour d'état et observateurs, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : représentation d'état et observateur (YouTube)](https://www.youtube.com/results?search_query=representation+d+etat+retour+d+etat+observateur+automatique+cours+francais)
- [Asservissements](../../physique/fil-5-electricite-signaux/asservissements.md) : le régulateur classique, pour commencer.
