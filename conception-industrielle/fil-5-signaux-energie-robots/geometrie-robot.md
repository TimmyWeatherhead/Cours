---
id: Timmy-IND-SER-ROBO-004
titre: Géométrie d'un robot, des angles à la pince et retour
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, robot, modèle géométrique, singularité, trajectoire, répétabilité, temps de cycle]
metiers: [Automatisme, Méthodes, Acquisition de moyens industriels]
ordre: 4
resume: Un robot connaît ses angles, et vous, vous connaissez la position de la pièce. Il faut un traducteur entre les deux. Ce cours l'écrit pour un bras à deux articulations, trouve pourquoi un robot s'affole quand il tend le bras, calcule un temps de cycle, et apprend à lire une fiche technique sans se laisser prendre par la charge annoncée.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [électronique de puissance](electronique-puissance.md), [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) et [matrices de rotation](../../mathematiques/fil-2-geometrie-vecteurs/matrices-rotations.md) (mathématiques) · **Sert à** : [implanter un atelier](../fil-3-acquisition-et-integration/implanter-un-atelier.md), [jumeau numérique](../fil-3-acquisition-et-integration/jumeau-numerique.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.10 « Ingénierie des systèmes cyberphysiques » : « Intégration de systèmes de production robotisés », « Caractéristiques et choix des robots », approfondie ici au niveau de la 3e année

**À la fin de ce cours, vous saurez :**

- calculer la position d'une pince à partir des angles (exercice 1) ;
- dire si un point est accessible (exercice 2) ;
- distinguer répétabilité et exactitude (exercices 3 et 4) ;
- vérifier une charge et un temps de cycle (exercices 5 et 6) ;
- trouver les angles à partir de la position (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Attraper une tasse les yeux fermés

Vous tendez la main vers une tasse. Votre cerveau connaît sa place. Il en déduit l'angle de l'épaule et celui du coude, sans que vous y pensiez.

Un robot doit faire ce calcul à chaque instant.

- **Modèle direct** : je connais les angles, où est la pince ? C'est la question facile.
- **Modèle inverse** : je connais la place de la tasse, quels angles prendre ? C'est la question utile, et plus délicate.

::: facile
Angles connus : on cherche la pince.
C'est facile.
Pince connue : on cherche les angles.
C'est utile.
:::

## Deux coudes pour un seul point

![Un bras à deux segments atteint le même point avec le coude en haut ou le coude en bas](img/robo-coudes.svg)

**Sur le schéma.**

- **Bras bleu.** Le coude est en bas.
- **Bras orange.** Le coude est en haut.
- **Zone grise.** Tout ce que la pince peut atteindre : un anneau.
- **Interprétation.** Deux solutions existent. On choisit celle qui évite le mur, et l'on évite d'en changer en plein mouvement.

::: facile
Un même point, 2 positions du coude.
On choisit la plus sûre.
On garde ce choix pendant le trajet.
:::

## Le bras tendu

Tendez le bras au maximum. Essayez d'éloigner encore la main : impossible. Et pour la ramener de 1 cm, le coude doit beaucoup plier.

Un robot connaît la même gêne. Près du bras tendu, un petit déplacement de la pince demande une grande vitesse au coude. On appelle cet endroit une **singularité**. Le robot ralentit, s'arrête ou se met en défaut.

::: facile
Bras tendu, le robot est gêné.
La pince bouge un peu, le coude bouge beaucoup.
On place les pièces plus près.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Axe | une articulation motorisée | un robot courant en a six |
| Portée | distance maximale de la pince | 0,7 m |
| Répétabilité | écart entre plusieurs passages au même point | ±0,02 mm |
| Exactitude | écart entre le point demandé et le point atteint | 0,4 mm |
| Singularité | position où un axe devrait aller infiniment vite | bras tendu |
| Préhenseur | l'outil qui saisit la pièce | une pince, une ventouse |

::: facile
Portée : jusqu'où va la pince.
Répétabilité : revenir au même endroit.
Exactitude : aller au bon endroit.
:::

# Les règles et les outils

## Le modèle direct

Deux segments de longueurs $L_1$ et $L_2$. L'angle $a$ part de l'horizontale, l'angle $b$ part du prolongement du premier segment. On met les deux segments bout à bout :

- $x = L_1 \cos a + L_2 \cos(a + b)$ ;
- $y = L_1 \sin a + L_2 \sin(a + b)$.

Avec six axes, on enchaîne de la même façon six [rotations](../../mathematiques/fil-2-geometrie-vecteurs/matrices-rotations.md) et six translations.

## Le modèle inverse

On connaît $x$ et $y$, donc la distance $r = \sqrt{x^2 + y^2}$. Le coude se calcule d'abord, avec $\cos b = \dfrac{r^2 - L_1^2 - L_2^2}{2\,L_1 L_2}$. L'exercice 7 le démontre.

Un point est accessible si $|L_1 - L_2| \leq r \leq L_1 + L_2$. Au-delà, le cosinus dépasserait 1.

## La vitesse du coude

La pince s'éloigne de l'épaule à la vitesse $v$. Le coude doit alors tourner à la vitesse :

$$|b'| = \frac{r\,v}{L_1 L_2\,|\sin b|}$$

::: demonstration Pourquoi le coude s'affole

**Données.** Deux segments fixes $L_1$ et $L_2$. La distance $r$ et l'angle $b$ changent avec le temps, avec $r' = v$. On suppose $\sin b$ non nul.

**On cherche.** La vitesse angulaire $b'$.

**Raisonnement.** Démonstration directe : on part de la relation entre $r$ et $b$, puis on la dérive par rapport au temps.

:::: calcul Dériver la relation du triangle
- [3] La relation est $r^2 = L_1^2 + L_2^2 + 2\,L_1 L_2 \cos b$.
- [3] On dérive chaque membre : $2\,r\,r' = -2\,L_1 L_2\,\sin b \; b'$.
- [4] On remplace $r'$ par $v$, puis on isole $b'$. Le signe dit seulement si le coude s'ouvre ou se ferme.
- [1] On obtient :

  $$|b'| = \frac{r\,v}{L_1 L_2\,|\sin b|}$$

::::

**Conclusion.** Le résultat est en radians par seconde. Quand le bras se tend, $\sin b$ tend vers 0, et la vitesse demandée devient infinie.

**Source.** [Université Northwestern, *Modern Robotics*](https://hades.mech.northwestern.edu/index.php/Modern_Robotics)

:::

## Le temps d'un trajet

Un axe accélère, roule à vitesse constante, puis freine. Pour une distance $d$, une vitesse $v$ et une accélération $\gamma$, le trajet dure $T = \dfrac{d}{v} + \dfrac{v}{\gamma}$, si $d \geq v^2/\gamma$. Sinon, la vitesse maximale n'est jamais atteinte, et $T = 2\sqrt{d/\gamma}$.

## Autour du robot, des personnes

Un robot n'est pas sûr parce qu'il est petit ou « collaboratif ». L'outil et la pièce comptent autant que le bras : une tôle coupante reste coupante. L'analyse des risques porte sur la **cellule entière**. En réglage, près d'une personne, on limite la vitesse, souvent à 0,25 m/s.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Produit scalaire<br/>(1ère)"] --> C["Géométrie<br/>d'un robot (BAC+3)"]
    B["Électronique de puissance<br/>(BAC+3)"] --> C
    C --> D["Implanter un atelier<br/>(BAC+3)"]
    C --> E["Jumeau numérique<br/>(BAC+5)"]
```

# Exemple travaillé

**Un robot de dépose.** Ses segments mesurent 0,4 et 0,3 m. Il doit poser une pièce en $(0{,}5 ; 0{,}2)$, en mètres.

**Étape 1, accessible ?** $r = \sqrt{0{,}25 + 0{,}04} \approx 0{,}539$ m. L'anneau va de 0,1 à 0,7 m : oui.

**Étape 2, le coude.** $\cos b = \dfrac{0{,}29 - 0{,}16 - 0{,}09}{0{,}24} \approx 0{,}167$, donc $b \approx 80{,}4°$.

**Étape 3, l'épaule.** La cible est vue sous un angle de 21,8°. Le second segment dévie la pince de 33,3°. On prend donc $a \approx -11{,}5°$.

**Étape 4, vérifier.** On remet ces angles dans le modèle direct : $x \approx 0{,}392 + 0{,}108 = 0{,}5$ m. C'est bon. Avec l'autre coude, on trouverait $a \approx 55{,}1°$ et $b \approx -80{,}4°$.

**Étape 5, la vitesse.** On déplace la pince à 0,25 m/s vers l'extérieur, lentement donc.

| Distance $r$ | Vitesse du coude |
|---|---|
| 0,50 m | 60°/s |
| 0,69 m | 246°/s |
| 0,699 m | 774°/s |

**Étape 6, décider.** Le moteur du coude plafonne à 300°/s. On garde les pièces à moins de 0,65 m, soit 93 % de la portée.

![Vitesse demandée au coude selon la distance de la pince ; elle explose près de 0,7 m](img/robo-vitesse.svg)

**Sur le graphe.**

- **Courbe bleue.** La vitesse du coude.
- **Ligne rouge.** La limite du moteur.
- **Interprétation.** Les cinq derniers centimètres de portée existent sur la fiche, et presque pas dans l'atelier.

```python run
from math import acos, atan2, cos, degrees, hypot, radians, sin

L1, L2 = 0.4, 0.3


def direct(a, b):
    return (L1 * cos(a) + L2 * cos(a + b),
            L1 * sin(a) + L2 * sin(a + b))


def inverse(x, y, elbow=1):
    """Angles for a target; elbow is +1 or -1."""
    r2 = x * x + y * y
    b = elbow * acos((r2 - L1 ** 2 - L2 ** 2) / (2 * L1 * L2))
    a = atan2(y, x) - atan2(L2 * sin(b), L1 + L2 * cos(b))
    return a, b


def show(value):
    return f"{value:.1f}".replace(".", ",")


for elbow in (1, -1):
    a, b = inverse(0.5, 0.2, elbow)
    x, y = direct(a, b)
    print(f"a = {show(degrees(a))}°, b = {show(degrees(b))}°,",
          f"pince à {x:.3f} et {y:.3f} m".replace(".", ","))
for r in (0.5, 0.65, 0.69, 0.699):
    _, b = inverse(r, 0)
    speed = degrees(r * 0.25 / (L1 * L2 * sin(b)))
    print(f"r = {r} m : coude à {speed:.0f}°/s".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : lire « portée 0,7 m » et poser une pièce à 0,69 m. **Copie fautive :** « C'est dans la fiche. » **Diagnostic :** le robot est presque en singularité. **Correction :** garder 10 % de marge.

> **Piège n°2** : confondre répétabilité et exactitude. **Copie fautive :** « ±0,02 mm, donc il va au bon endroit. » **Diagnostic :** il va toujours au même endroit, qui peut être faux de 0,4 mm. **Correction :** apprendre les points sur place, ou mesurer le décalage.

> **Piège n°3** : oublier le préhenseur dans la charge. **Copie fautive :** « La pièce fait 6 kg, un robot de 7 kg suffit. » **Diagnostic :** la pince en pèse 2. **Correction :** additionner, puis vérifier aussi le porte-à-faux.

> **Piège n°4** : croire qu'un robot collaboratif se passe d'analyse. **Copie fautive :** « Il s'arrête au contact, donc pas de barrière. » **Diagnostic :** la pièce tenue peut couper. **Correction :** analyser les risques de l'application entière.

> **Piège n°5** : mélanger degrés et radians. **Copie fautive :** « `sin(80)` pour 80°. » **Diagnostic :** le langage attend des radians. **Correction :** convertir à l'entrée et à la sortie, jamais au milieu.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Sauf indication contraire, les segments mesurent 0,4 et 0,3 m.

## Exercice 1 — Où est la pince ?

**Difficulté : 1/5**

**Énoncé.** L'épaule est à 30° et le coude à 45°.

1. Où se trouve le coude ?
2. Où se trouve la pince ?

**Solution**

1. **À 0,346 m et 0,200 m.** $0{,}4 \cos 30°$ et $0{,}4 \sin 30°$.
2. **À 0,424 m et 0,490 m.** On ajoute $0{,}3 \cos 75° \approx 0{,}078$ et $0{,}3 \sin 75° \approx 0{,}290$.

## Exercice 2 — Accessible, ou pas ?

**Difficulté : 2/5**

**Énoncé.** Peut-on poser une pièce en $(0{,}6 ; 0{,}4)$ ? En $(0{,}05 ; 0{,}05)$ ? En $(0{,}3 ; 0{,}3)$ ?

**Solution**

1. **Non : $r \approx 0{,}721$ m.** Trop loin.
2. **Non : $r \approx 0{,}071$ m.** Trop près : le bras replié s'arrête à 0,1 m.
3. **Oui : $r \approx 0{,}424$ m.** Et avec deux coudes possibles.

## Exercice 3 — Cinq mesures

**Difficulté : 3/5**

**Énoncé.** On demande 100,00 mm. On mesure 100,42 ; 100,40 ; 100,43 ; 100,41 ; 100,44 mm.

1. Le robot est-il répétable ? Est-il exact ?
2. La tolérance est de ±0,1 mm. Faut-il changer de robot ?
3. L'été, le décalage passe à 0,47 mm. D'où cela peut-il venir ?

**Solution**

1. **Répétable, à ±0,02 mm. Inexact, de 0,42 mm.**
2. **Non.** Une erreur constante se corrige : on demande 99,58 mm. Une erreur au hasard, elle, resterait.
3. **De la dilatation du bras ou du bâti.** On refait la mesure de référence à chaud, ou à chaque changement d'équipe.

## Exercice 4 — Un petit angle, un grand écart

**Difficulté : 3/5**

**Énoncé.** Le bras est presque tendu, à 0,7 m.

1. Le capteur de l'épaule lit à 0,01° près. Quel écart cela donne-t-il à la pince ?
2. Un jeu de 0,1° apparaît dans le réducteur. Quel écart ?
3. Pourquoi ce jeu gêne-t-il moins à 0,3 m ?

**Solution**

1. **0,12 mm.** $0{,}7 \times 0{,}01 \times \pi/180$.
2. **1,2 mm.** On le verra sur les pièces avant de l'entendre.
3. **Le bras de levier est plus court.** L'écart tombe à 0,5 mm. Les opérations précises se placent près du robot.

## Exercice 5 — Le poignet qui force

**Difficulté : 4/5**

**Énoncé.** Un robot annonce 7 kg et un moment maximal de 8 N·m au poignet. La pièce pèse 5 kg, la pince 2 kg. Le centre de gravité est à 20 cm du poignet.

1. La charge est-elle acceptée ?
2. Calculez le moment au poignet, bras horizontal, à l'arrêt.
3. Que proposez-vous ?

**Solution**

1. **En masse, oui, tout juste : 7 kg.**
2. **13,7 N·m : non.** $7 \times 9{,}81 \times 0{,}20$. En accélérant, ce serait pire.
3. **Rapprocher la pièce, à 11 cm au plus.** $8/(7 \times 9{,}81) \approx 0{,}117$ m. Sinon, une pince plus légère, ou un robot plus gros. Sur une fiche, la courbe de charge compte plus que le grand chiffre de la couverture.

## Exercice 6 — Dix cartons par minute

**Difficulté : 4/5**

**Énoncé.** Un robot prend un carton (0,5 s), le porte sur 1,4 m, le pose (0,5 s), puis revient à vide sur 1,4 m. Sa vitesse est de 1,5 m/s, son accélération de 3 m/s².

1. Combien dure un trajet ?
2. Combien de cartons par minute ? Le besoin est de dix.
3. Quand une personne approche, la vitesse tombe à 0,25 m/s. Le besoin est-il encore couvert ?
4. Que proposez-vous ?

**Solution**

1. **1,43 s.** $1{,}4/1{,}5 + 1{,}5/3$.
2. **15,5.** Le cycle dure 3,87 s. Il reste une marge d'un tiers pour les changements de palette.
3. **Non : 4,9 par minute.** Un trajet prend 5,7 s, le cycle 12,4 s.
4. **Une zone de passage séparée.** Le robot garde sa vitesse, et les personnes ne traversent plus. Un scrutateur laser le ralentit seulement en cas d'approche réelle.

## Exercice 7 — Trouver le coude (exercice pivot : produit scalaire)

**Difficulté : 5/5**

**Énoncé.** On veut écrire soi-même le modèle inverse.

**Rappel.** Le cours [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) donne deux propriétés. $\vec{u} \cdot \vec{v} = \|\vec{u}\|\,\|\vec{v}\| \cos \theta$, où $\theta$ est l'angle entre les vecteurs. Et $\|\vec{u}\|^2 = \vec{u} \cdot \vec{u}$.

1. Démontrez la formule de $\cos b$.
2. Trouvez les angles pour la cible $(0{,}3 ; 0{,}4)$, coude positif.
3. Une ligne droite passe de $(0{,}3 ; 0{,}4)$ à $(0{,}3 ; -0{,}4)$. Que se passe-t-il au milieu ?
4. Pourquoi un robot à six axes a-t-il parfois huit solutions ?

**Solution**

1. **On écrit la pince comme la somme de deux vecteurs.**

::: demonstration

**Données.** L'épaule $O$, le coude $C$, la pince $P$. $OC = L_1$, $CP = L_2$, et l'angle entre $\overrightarrow{OC}$ et $\overrightarrow{CP}$ est $b$.

**On cherche.** $\cos b$ en fonction de $r = OP$.

**Raisonnement.** Démonstration directe : on calcule $OP^2$ avec le produit scalaire.

:::: calcul Développer un carré de vecteur
- [3] $\overrightarrow{OP} = \overrightarrow{OC} + \overrightarrow{CP}$, donc $r^2 = OC^2 + CP^2 + 2\,\overrightarrow{OC} \cdot \overrightarrow{CP}$.
- [3] Le produit scalaire vaut $L_1 L_2 \cos b$. Ainsi $r^2 = L_1^2 + L_2^2 + 2\,L_1 L_2 \cos b$.
- [4] $L_1$ et $L_2$ ne sont pas nuls : on peut isoler $\cos b$.
- [1] On obtient :

  $$\cos b = \frac{r^2 - L_1^2 - L_2^2}{2\,L_1 L_2}$$

::::

**Conclusion.** Le cosinus est sans unité. Il doit rester entre −1 et 1 : c'est la condition d'accès. Deux angles opposés ont le même cosinus : ce sont les deux coudes.

:::

2. **$b = 90°$ et $a \approx 16{,}3°$.** $r = 0{,}5$ m, et $0{,}25 - 0{,}16 - 0{,}09 = 0$. La cible est vue à 53,1°, et le second segment dévie de 36,9°.

3. **La pince passe à 0,3 m de l'épaule.** Le coude se replie : $\cos b \approx -0{,}667$, soit 132°. Rien d'interdit, mais l'épaule tourne beaucoup plus vite qu'aux extrémités. On vérifie toujours le **trajet**, et pas seulement ses deux bouts.

4. **Chaque choix double le nombre de poses.** Épaule devant ou derrière, coude en haut ou en bas, poignet retourné ou non : $2 \times 2 \times 2 = 8$. Le programme doit dire laquelle garder.

![Le bras pendant la ligne droite : coude à 90 degrés aux extrémités, replié à 132 degrés au milieu](img/robo-ex-ligne.svg)

**Sur le graphe.**

- **Ligne verte.** Le trajet de la pince.
- **Bras bleu et orange.** Le départ et l'arrivée, coude à 90°.
- **Bras violet.** Le milieu, coude plus replié.
- **Interprétation.** Le coude balaie une zone que la pince ne montre pas. C'est lui qui heurte le poteau.

```python run
from math import acos, atan2, cos, degrees, sin

L1, L2 = 0.4, 0.3


def inverse(x, y):
    b = acos((x * x + y * y - L1 ** 2 - L2 ** 2) / (2 * L1 * L2))
    return atan2(y, x) - atan2(L2 * sin(b), L1 + L2 * cos(b)), b


print("  y     épaule   coude   position du coude")
for step in range(5):
    y = 0.4 - 0.2 * step
    a, b = inverse(0.3, y)
    elbow = f"{L1 * cos(a):.2f} ; {L1 * sin(a):.2f}"
    line = (f"{y:5.2f} {degrees(a):7.1f}° {degrees(b):6.1f}°"
            f"   {elbow}")
    print(line.replace(".", ","))
```

**Ce que cela représente.**

- **Données.** La cible et les deux longueurs.
- **Méthode.** On calcule $\cos b = (r^2 - L_1^2 - L_2^2)/(2 L_1 L_2)$, puis l'épaule.
- **Résultat.** $b = 90°$ et $a \approx 16{,}3°$ pour la première cible.
- **Interprétation.** Un triangle dont on connaît les trois côtés livre tous ses angles. Un robot n'est qu'une suite de triangles.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que calcule le modèle inverse ?
2. Pourquoi éviter le bras tendu ?
3. Un robot atteint toujours le même point, à côté de la cible. Quel mot le décrit ?
4. Que compte-t-on dans la charge d'un robot ?
5. Le robot est choisi. Quel cours aide à placer la cellule dans l'atelier ?

**Solution**

1. **Les angles, à partir de la position voulue.** À revoir : [Attraper une tasse les yeux fermés](#attraper-une-tasse-les-yeux-fermes).
2. **Le coude devrait tourner trop vite.** À revoir : [La vitesse du coude](#la-vitesse-du-coude).
3. **Répétable, mais inexact.** À revoir : [Le vocabulaire](#le-vocabulaire).
4. **La pièce, le préhenseur, et leur distance au poignet.** À revoir : [Exercice 5](#exercice-5-le-poignet-qui-force).
5. **Implanter un atelier.** À revoir : [implanter un atelier](../fil-3-acquisition-et-integration/implanter-un-atelier.md).

## L'essentiel

- Des angles à la pince : deux triangles mis bout à bout.
- De la pince aux angles : souvent plusieurs solutions.
- Près du bras tendu, les vitesses explosent.
- Une erreur constante se corrige, une erreur au hasard reste.
- La charge utile comprend la pince et le porte-à-faux.
- Trois formules :
  - $\boldsymbol{x = L_1 \cos a + L_2 \cos(a + b)}$ pour le modèle direct
  - $\boldsymbol{\cos b = \dfrac{r^2 - L_1^2 - L_2^2}{2 L_1 L_2}}$ pour le modèle inverse
  - $\boldsymbol{T = \dfrac{d}{v} + \dfrac{v}{\gamma}}$ pour un trajet
- Image mentale : la tasse, l'épaule et le coude.

# Récapitulatif / antisèche

| Question sur la fiche | Ce qu'il faut vérifier | Piège |
|---|---|---|
| Portée | distance réelle, avec 10 % de marge | singularité |
| Charge | pièce, pince et porte-à-faux | moment au poignet |
| Précision | répétabilité, puis exactitude | un décalage caché |
| Vitesse | trajets de votre pièce, accélération comprise | la vitesse affichée n'est jamais atteinte |
| Cadence | cycle entier, prises comprises | changement de palette |
| Sécurité | la cellule, l'outil et la pièce | le mot « collaboratif » |

# Ressources et liens

## Sources du cours

- [Université Northwestern, *Modern Robotics*](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) : un livre et des vidéos libres, en anglais.
- [Institut de technologie du Massachusetts (MIT), introduction à la robotique](https://ocw.mit.edu/courses/2-12-introduction-to-robotics-fall-2005/) : modèles directs et inverses, en anglais.
- [Institut national de recherche et de sécurité (INRS), robots collaboratifs, ce qu'il faut retenir](https://www.inrs.fr/risques/robots-collaboratifs/ce-qu-il-faut-retenir.html) : les risques et leur analyse.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : modèle géométrique direct et inverse d'un robot (YouTube)](https://www.youtube.com/results?search_query=robot+modele+geometrique+direct+inverse+2+axes+cours+francais)
- [Sécurité des machines](../fil-3-acquisition-et-integration/securite-machine-marquage-ce.md) : l'analyse des risques avant la mise en service.
