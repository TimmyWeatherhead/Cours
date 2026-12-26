---
id: Timmy-IND-SER-MOTO-006
titre: Motoriser un axe, choisir le moteur et le réducteur
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, motorisation, réducteur, couple, inertie, servomoteur]
metiers: [Conception mécanique et calcul, Automatisme, Maintenance]
ordre: 6
resume: Un moteur trop petit chauffe et s'arrête, un moteur trop gros coûte cher et se traîne lui-même. Ce cours part du mouvement demandé, calcule le couple phase par phase, choisit un réducteur comme on choisit un braquet, vérifie la chaleur sur tout le cycle, et n'oublie pas ce qui se passe quand le courant est coupé.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [moteurs électriques](../../physique/fil-5-electricite-signaux/electromecanique-moteurs.md) et [dynamique du solide](../../physique/fil-2-mouvement/dynamique-solide.md) (physique), [électronique de puissance](electronique-puissance.md) · **Sert à** : [représentation d'état](representation-d-etat.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressource R4.05 « Ingénierie de construction mécanique » : « Transmission de puissance : architectures de la chaîne de puissance et composants », « Calculs de puissance et rendements »

**À la fin de ce cours, vous saurez :**

- passer du moteur à la charge à travers un réducteur (exercices 1 et 2) ;
- choisir un profil de vitesse, et dimensionner une vis (exercices 3 et 4) ;
- penser à la coupure de courant (exercice 5) ;
- dire pourquoi un moteur chauffe après un changement de cadence (exercice 6) ;
- trouver le meilleur rapport de réduction (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Pousser une voiture en panne

Pour la **lancer**, vous poussez très fort. Une fois qu'elle roule, une main suffit. Pour l'**arrêter**, il faut tirer fort dans l'autre sens.

Un moteur vit la même chose à chaque aller et retour. Le gros effort sert à changer la vitesse, et non à la garder.

::: facile
Lancer : beaucoup d'effort.
Rouler : peu d'effort.
Arrêter : de nouveau beaucoup d'effort.
:::

## Le bon braquet

Un moteur électrique aime tourner vite, avec peu de force. La charge veut souvent l'inverse. Le **réducteur** fait l'adaptation, comme les vitesses d'un vélo.

- Trop petit rapport : on pédale en danseuse, le moteur force.
- Trop grand rapport : les jambes moulinent, et l'on dépasse la vitesse possible.

![Chaîne de puissance : moteur, réducteur, poulie et chariot, avec vitesses et couples](img/moto-chaine.svg)

**Sur le schéma.**

- **Moteur.** Il tourne vite, avec un petit couple.
- **Réducteur.** Il divise la vitesse, et multiplie le couple.
- **Poulie et courroie.** Elles changent la rotation en déplacement.
- **Interprétation.** On part toujours de la **charge**, et l'on remonte vers le moteur.

::: facile
Le moteur tourne vite, sans forcer.
Le réducteur ralentit et donne de la force.
C'est le braquet du vélo.
:::

## Le coureur et le marathonien

Un moteur sait faire un effort violent pendant une seconde, comme un sprinteur. S'il recommence sans pause, il chauffe. On vérifie donc **trois** choses : l'effort le plus fort, l'effort moyen qui chauffe, et la vitesse la plus grande.

::: facile
Un sprint : possible.
Des sprints sans repos : le moteur chauffe.
On vérifie la force, la chaleur et la vitesse.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Couple $C$ | la force qui fait tourner, en newtons mètres | 0,8 N·m |
| Rapport de réduction $i$ | tours du moteur pour un tour de sortie | 5 |
| Moment d'inertie $J$ | la résistance à changer de rotation | 0,001 kg·m² |
| Servomoteur | un moteur qui connaît sa position | un axe de robot |
| Couple crête | possible un court instant | 1,9 N·m |
| Couple thermique équivalent | l'effort constant qui chaufferait autant | 0,37 N·m |

::: facile
Couple : la force pour tourner.
Inertie : lourd à lancer, lourd à arrêter.
Crête : un effort bref.
:::

# Les règles et les outils

## Traverser un réducteur

Avec un rapport $i$ et un rendement $\eta$ :

- la vitesse est divisée : $\omega_{sortie} = \dfrac{\omega_{moteur}}{i}$ ;
- le couple est multiplié : $C_{sortie} = i\,\eta\,C_{moteur}$ ;
- la puissance baisse un peu : $P_{sortie} = \eta\,P_{moteur}$.

## L'inertie vue par le moteur

À travers un réducteur, la charge paraît bien plus légère. Vue du moteur, son inertie devient :

$$J_{eq} = J_m + \frac{J_c}{i^2}$$

::: demonstration L'inertie ramenée au moteur

**Données.** Un moteur d'inertie $J_m$ tourne à $\omega$. La charge, d'inertie $J_c$, tourne à $\omega/i$. On néglige les pertes et l'inertie du réducteur.

**On cherche.** L'inertie unique $J_{eq}$ qui, à la vitesse $\omega$, aurait la même énergie cinétique.

**Raisonnement.** Démonstration directe : on additionne les deux énergies de rotation.

:::: calcul Égaler les énergies
- [3] Une inertie $J$ à la vitesse $\omega$ possède l'énergie $\dfrac{1}{2}\,J\,\omega^2$.
- [3] Au total : $\dfrac{1}{2}\,J_m\,\omega^2 + \dfrac{1}{2}\,J_c\left(\dfrac{\omega}{i}\right)^2 = \dfrac{1}{2}\left(J_m + \dfrac{J_c}{i^2}\right)\omega^2$.
- [4] On compare avec $\dfrac{1}{2}\,J_{eq}\,\omega^2$, pour toute vitesse $\omega$.
- [1] On identifie :

  $$J_{eq} = J_m + \frac{J_c}{i^2}$$

::::

**Conclusion.** Le résultat est en kg·m². Avec un rapport de 5, la charge paraît 25 fois plus légère à lancer.

**Source.** [Université d'État de Géorgie (HyperPhysics), les grandeurs de rotation](https://hyperphysics.phy-astr.gsu.edu/hbase/rotq.html)

:::

Une masse $m$ tirée par une poulie de rayon $r$ compte comme une inertie $J_c = m\,r^2$.

## Les cinq étapes d'un choix

1. **Le mouvement** : distance, durée, pause, précision.
2. **Les efforts** sur la charge, à chaque phase : accélérer, rouler, freiner.
3. **Le passage au moteur**, par la poulie et le réducteur.
4. **Les trois vérifications** : couple maximal, vitesse maximale, et couple équivalent $C_{eq} = \sqrt{\dfrac{\sum C_k^2\,t_k}{T}}$ sur la durée $T$ du cycle.
5. **La sécurité** : arrêt d'urgence, coupure de courant, butées, frein.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Moteurs électriques<br/>(BAC+1)"] --> C["Motoriser un axe<br/>(BAC+2)"]
    B["Électronique<br/>de puissance (BAC+3)"] --> C
    C --> D["Représentation d'état<br/>(BAC+3)"]
```

# Exemple travaillé

**Un chariot de 40 kg.** Il avance de 0,6 m en 1 s, attend 1 s, puis recommence. Une poulie de 25 mm de rayon tire la courroie. Le frottement vaut 20 N. Le réducteur a un rapport 5 et un rendement de 90 %. Le rotor a une inertie de 0,000 1 kg·m².

**Étape 1, le mouvement.** On partage la seconde en trois tiers : accélérer, rouler, freiner. La vitesse maximale vaut $1{,}5 \times 0{,}6/1 = 0{,}9$ m/s. L'accélération vaut $0{,}9/0{,}333 = 2{,}7$ m/s².

**Étape 2, les efforts.** Accélérer : $40 \times 2{,}7 + 20 = 128$ N. Rouler : 20 N. Freiner : $-108 + 20 = -88$ N.

**Étape 3, au moteur.** Accélérer demande $\dfrac{128 \times 0{,}025}{5 \times 0{,}9} = 0{,}71$ N·m pour la charge, plus 0,05 pour le rotor : 0,77 N·m. Rouler demande 0,11 N·m, et freiner $-0{,}45$ N·m.

**Étape 4, vérifier.** Vitesse : $\dfrac{0{,}9}{0{,}025} \times 5 = 180$ rad/s, soit 1 720 tr/min. Couple équivalent sur 2 s : 0,37 N·m.

**Étape 5, choisir.** Un servomoteur de 200 W donne 0,64 N·m en continu, 1,9 en crête, et tourne à 3 000 tr/min. Il convient, avec de la réserve.

**Étape 6, améliorer.** Vue du moteur, la charge pèse 10 fois le rotor. L'axe sera difficile à régler finement. Avec un rapport 7, on descend à 5 fois, à 2 410 tr/min : c'est mieux.

![Vitesse du chariot et couple du moteur pendant un cycle](img/moto-cycle.svg)

**Sur le graphe.**

- **Courbe bleue.** La vitesse monte, reste, puis descend.
- **Courbe rouge.** Le couple suit l'**accélération**, et change de signe au freinage.
- **Interprétation.** Pendant la pause, le moteur refroidit. Elle fait partie du dimensionnement.

```python run
from math import pi, sqrt

RADIUS, FRICTION, ROTOR, EFF = 0.025, 20, 1.0e-4, 0.9


def size_axis(mass, distance, move, rest, ratio):
    speed = 1.5 * distance / move
    accel = speed / (move / 3)
    spin = accel / RADIUS * ratio * ROTOR
    torques = []
    for a in (accel, 0, -accel):
        load = (mass * a + FRICTION) * RADIUS
        if load >= 0:
            torque = load / (ratio * EFF)
        else:
            torque = load * EFF / ratio
        torques.append(torque + spin * (a > 0) - spin * (a < 0))
    heat = sum(c * c * move / 3 for c in torques)
    rms = sqrt(heat / (move + rest))
    rpm = speed / RADIUS * ratio * 60 / (2 * pi)
    return max(map(abs, torques)), rms, rpm


def show(value):
    return f"{value:.2f}".replace(".", ",")


CASES = {
    "de base": (40, 0.6, 1, 1, 5),
    "rapport 7": (40, 0.6, 1, 1, 7),
    "pause de 0,25 s": (40, 0.6, 1, 0.25, 5),
    "et charge de 60 kg": (60, 0.6, 1, 0.25, 5),
}
for name, case in CASES.items():
    peak, rms, rpm = size_axis(*case)
    print(f"{name} : max {show(peak)} N·m,"
          f" équivalent {show(rms)} N·m, {rpm:.0f} tr/min")
```

# Pièges classiques

> **Piège classique** : dimensionner sur la vitesse constante. **Copie fautive :** « 20 N de frottement, un tout petit moteur suffit. » **Diagnostic :** l'accélération demande six fois plus. **Correction :** calculer chaque phase.

> **Piège n°2** : prendre la vitesse moyenne pour la vitesse maximale. **Copie fautive :** « 0,6 m en 1 s, donc 0,6 m/s. » **Diagnostic :** il faut du temps pour lancer et arrêter. **Correction :** 0,9 m/s ici, avec trois tiers.

> **Piège n°3** : compter sur le couple crête en continu. **Copie fautive :** « Il donne 1,9 N·m, c'est écrit. » **Diagnostic :** pendant quelques secondes seulement. **Correction :** comparer le couple équivalent au couple continu.

> **Piège n°4** : doubler la taille « par sécurité », à chaque étape. **Copie fautive :** « × 2 sur la masse, × 2 sur le couple, × 2 sur le moteur. » **Diagnostic :** un moteur huit fois trop gros, plus lourd à lancer. **Correction :** une seule marge, écrite.

> **Piège n°5** : oublier l'axe vertical. **Copie fautive :** « Même calcul, en tournant le plan. » **Diagnostic :** le poids agit tout le temps, et fait tomber la charge. **Correction :** ajouter $m g$, un frein, et une étude de sécurité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À la sortie du réducteur

**Difficulté : 1/5**

**Énoncé.** Un moteur donne 2 N·m à 1 500 tr/min. Le réducteur a un rapport 20 et un rendement de 80 %.

1. Quelle est la vitesse de sortie ?
2. Quel est le couple de sortie ?
3. Où passe la puissance perdue ?

**Solution**

1. **75 tr/min.**
2. **32 N·m.** $20 \times 0{,}8 \times 2$.
3. **En chaleur.** 314 W entrent, 251 W sortent, et 63 W chauffent l'huile du réducteur.

## Exercice 2 — Le treuil

**Difficulté : 2/5**

**Énoncé.** Un treuil monte 200 kg à 0,2 m/s, avec un tambour de 60 mm de rayon. Le rendement total vaut 75 %. Le moteur tourne à 1 450 tr/min.

1. Quelle puissance le moteur doit-il fournir ?
2. À quelle vitesse le tambour tourne-t-il ?
3. Quel rapport de réduction choisir ?

**Solution**

1. **523 W.** $200 \times 9{,}81 \times 0{,}2/0{,}75$. On prend un moteur de 550 ou 750 W.
2. **31,8 tr/min.** $0{,}2/0{,}06 = 3{,}33$ rad/s.
3. **Environ 46.** $1\,450/31{,}8$.

## Exercice 3 — Triangle ou trapèze ?

**Difficulté : 3/5**

**Énoncé.** On garde 0,6 m en 1 s. Avec un profil en **triangle**, on accélère pendant la moitié du temps, puis on freine.

1. Calculez la vitesse maximale et l'accélération du triangle.
2. Comparez avec les trois tiers : 0,9 m/s et 2,7 m/s².
3. Quand choisir l'un ou l'autre ?

**Solution**

1. **1,2 m/s et 2,4 m/s².** L'aire du triangle vaut la distance : $v \times 1/2 = 0{,}6$.
2. **Le triangle accélère 11 % de moins, et va 33 % plus vite.**
3. **Le trapèze limite la vitesse.** Il convient quand le moteur, la courroie ou la sécurité imposent un maximum. Le triangle convient aux petits trajets, avec un moteur qui a de la vitesse en réserve.

## Exercice 4 — Une vis à billes

**Difficulté : 3/5**

**Énoncé.** Une vis avance de 10 mm par tour, avec un rendement de 90 %. Elle pousse 1 500 N à 0,25 m/s.

1. Quelle est la vitesse de rotation ?
2. Quel couple faut-il ?
3. Vérifiez avec les puissances.

**Solution**

1. **1 500 tr/min.** $0{,}25/0{,}01 = 25$ tours par seconde.
2. **2,65 N·m.** À chaque tour, le travail utile vaut $1\,500 \times 0{,}01 = 15$ J. Le moteur fournit $2\pi\,C$, donc $C = 15/(2\pi \times 0{,}9)$.
3. **417 W des deux côtés.** $1\,500 \times 0{,}25/0{,}9$, et $2{,}65 \times 157$.

## Exercice 5 — Le courant est coupé

**Difficulté : 4/5**

**Énoncé.** Un axe vertical porte 30 kg par une courroie, avec une poulie de 25 mm de rayon et un réducteur de rapport 5. On néglige les frottements.

1. Quel couple le moteur doit-il fournir pour tenir la charge immobile ?
2. Le courant est coupé. Sans frein, de combien la charge tombe-t-elle en 0,5 s ? À quelle vitesse ?
3. Citez trois protections, et dites à quoi sert chacune.
4. Le frein du moteur suffit-il pour travailler sous la charge ?

**Solution**

1. **1,5 N·m, en permanence.** $\dfrac{30 \times 9{,}81 \times 0{,}025}{5}$. Le moteur chauffe sans rien faire bouger.
2. **Jusqu'à 1,2 m, à 4,9 m/s.** C'est la chute libre, donc le pire cas.
3. **Un frein** qui se ferme sans courant, **un contrepoids** ou un vérin d'équilibrage, qui réduit l'effort, et **un protecteur**, qui tient les personnes à distance.
4. **Non.** Une courroie peut casser après le frein. On pose un blocage mécanique, on coupe et l'on consigne les énergies avant d'entrer.

## Exercice 6 — Plus vite, et le moteur chauffe

**Difficulté : 4/5**

**Énoncé.** Sur le chariot de l'exemple, on réduit la pause à 0,25 s. Le moteur supporte 0,64 N·m en continu. Un mois après, on monte aussi un outil plus lourd : 60 kg au total.

1. Lisez les résultats du programme. Le premier changement est-il acceptable ?
2. Et le second ?
3. Le couple maximal est pourtant sous 1,9 N·m. Pourquoi cela casse-t-il ?
4. Proposez trois remèdes, du moins cher au plus cher.

**Solution**

1. **Oui.** Le couple équivalent passe de 0,37 à 0,46 N·m.
2. **Non.** Il atteint 0,66 N·m : la limite est dépassée.
3. **À cause de la chaleur.** Chaque effort est possible, et la somme des efforts chauffe trop. Le variateur coupe après quelques dizaines de minutes, souvent l'après-midi.
4. **Allonger un peu le mouvement**, alléger l'outil, puis changer le réducteur ou le moteur. Passer de 1 à 1,1 s réduit l'accélération de 17 %.

## Exercice 7 — Le meilleur rapport (exercice pivot : dérivée)

**Difficulté : 5/5**

**Énoncé.** On veut donner à la charge une accélération angulaire $\alpha$, en négligeant les frottements et les pertes. Le moteur doit fournir $C(i) = J_{eq} \times i\,\alpha$.

**Rappel.** Le cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) montre qu'une fonction est minimale là où sa dérivée s'annule en passant de négative à positive.

1. Montrez que $C(i) = \alpha\left(J_m\,i + \dfrac{J_c}{i}\right)$.
2. Démontrez le rapport qui rend ce couple minimal.
3. Calculez-le pour $J_m = 0{,}000\,1$ et $J_c = 40 \times 0{,}025^2$. Quelle vitesse le moteur atteindrait-il, avec une poulie à 36 rad/s ?
4. Le moteur est limité à 3 000 tr/min. Que choisir ?

**Solution**

1. **On remplace $J_{eq}$** : $\left(J_m + \dfrac{J_c}{i^2}\right) i\,\alpha$, puis on développe.

2. **On annule la dérivée.**

::: demonstration

**Données.** $C(i) = \alpha\left(J_m\,i + \dfrac{J_c}{i}\right)$, avec $i > 0$, et des grandeurs positives.

**On cherche.** Le rapport $i$ qui rend $C$ minimal.

**Raisonnement.** Démonstration directe : on étudie le signe de la dérivée.

:::: calcul Où la pente s'annule
- [3] $C'(i) = \alpha\left(J_m - \dfrac{J_c}{i^2}\right)$.
- [4] $C'$ est négative tant que $i^2 < J_c/J_m$, puis positive. $C$ descend, puis remonte.
- [1] Le minimum est atteint pour :

  $$i = \sqrt{\frac{J_c}{J_m}}$$

::::

**Conclusion.** Le rapport est sans unité. En ce point, $J_c/i^2 = J_m$ : la charge vue du moteur pèse autant que le rotor.

:::

3. **15,8, et 5 400 tr/min.** $\sqrt{0{,}025/0{,}000\,1}$, puis $36 \times 15{,}8 = 569$ rad/s.

4. **Un rapport de 8.** La vitesse limite le rapport à $314/36 = 8{,}7$. On prend le modèle courant juste en dessous. Le couple y est encore 25 % au-dessus du minimum, et bien meilleur qu'avec un rapport 5.

![Couple d'accélération selon le rapport de réduction, minimal vers 15,8](img/moto-ex-rapport.svg)

**Sur le graphe.**

- **Courbe bleue.** Le couple demandé au moteur.
- **Zone rouge.** La vitesse dépasse 3 000 tr/min.
- **Interprétation.** Le meilleur point du calcul est interdit par la vitesse. On prend le bord de la zone permise.

```python run
from math import pi, sqrt

ROTOR, LOAD, PULLEY, ACCEL = 1e-4, 40 * 0.025 ** 2, 36, 108


def torque(ratio):
    return ACCEL * (ROTOR * ratio + LOAD / ratio)


best = sqrt(LOAD / ROTOR)
print(f"rapport idéal : {best:.1f}".replace(".", ","))
for ratio in (3, 5, 7, 8, 10, best, 25):
    rpm = PULLEY * ratio * 60 / (2 * pi)
    verdict = "possible" if rpm <= 3000 else "trop vite"
    print(f"i = {ratio:4.1f} : {torque(ratio):.3f} N·m,"
          f" {rpm:4.0f} tr/min, {verdict}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Deux inerties et une vitesse limite.
- **Méthode.** On résout $J_m - J_c/i^2 = 0$.
- **Résultat.** $i = \sqrt{J_c/J_m} \approx 15{,}8$, ramené à 8 par la vitesse.
- **Interprétation.** Le calcul donne une direction. Le catalogue et la vitesse donnent la réponse.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quel moment le moteur force-t-il le plus ?
2. Que fait un réducteur ?
3. Quelles sont les trois vérifications ?
4. Que se passe-t-il sur un axe vertical sans courant ?
5. Le moteur est choisi, mais le variateur ? Quel cours lire ?

**Solution**

1. **Quand la vitesse change.** À revoir : [Pousser une voiture en panne](#pousser-une-voiture-en-panne).
2. **Il divise la vitesse et multiplie le couple.** À revoir : [Traverser un réducteur](#traverser-un-reducteur).
3. **Couple maximal, vitesse maximale, couple équivalent.** À revoir : [Les cinq étapes d'un choix](#les-cinq-etapes-d-un-choix).
4. **La charge tombe, sauf avec un frein.** À revoir : [Exercice 5](#exercice-5-le-courant-est-coupe).
5. **L'électronique de puissance.** À revoir : [électronique de puissance](electronique-puissance.md).

## L'essentiel

- On part de la charge, et l'on remonte vers le moteur.
- Changer de vitesse coûte plus cher que rouler.
- Le couple équivalent dit si le moteur chauffe.
- Un axe vertical se traite d'abord comme un danger.
- Trois formules :
  - $\boldsymbol{C_{sortie} = i\,\eta\,C_{moteur}}$ pour un réducteur
  - $\boldsymbol{J_{eq} = J_m + J_c/i^2}$ pour l'inertie
  - $\boldsymbol{C_{eq} = \sqrt{\sum C_k^2\,t_k/T}}$ pour la chaleur
- Image mentale : la voiture en panne que l'on pousse.

# Récapitulatif / antisèche

| Transmission | Force ou couple | Vitesse |
|---|---|---|
| Poulie et courroie | $C = F\,r$ | $\omega = v/r$ |
| Vis de pas $p$ | $C = F\,p/(2\pi\,\eta)$ | tours par seconde $= v/p$ |
| Réducteur $i$ | $C_m = C_s/(i\,\eta)$ | $\omega_m = i\,\omega_s$ |

| Symptôme | Cause probable | Remède |
|---|---|---|
| Coupure après une demi-heure | couple équivalent trop fort | cadence, masse, rapport |
| Coupure au démarrage | couple crête dépassé | accélérer moins fort |
| Axe qui vibre à l'arrêt | charge trop lourde pour le rotor, jeu | rapport, courroie, réglage |
| Position qui dérive | courroie qui saute, accouplement | tension, serrage |

# Ressources et liens

## Sources du cours

- [Université d'État de Géorgie (HyperPhysics), les grandeurs de rotation](https://hyperphysics.phy-astr.gsu.edu/hbase/rotq.html) : couple, inertie et énergie, en anglais.
- [Institut de technologie du Massachusetts (MIT), éléments de conception mécanique](https://ocw.mit.edu/courses/2-72-elements-of-mechanical-design-spring-2009/) : transmissions et dimensionnement, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : dimensionner un servomoteur (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+servomoteur+inertie+couple+reducteur+cours+francais)
- [Poulies, palans et courroies](../../physique/fil-3-energie-puissance/poulies-palans-courroies.md) : les bases de la transmission.
