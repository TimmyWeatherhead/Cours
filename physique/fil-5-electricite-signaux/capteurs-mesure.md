---
titre: Capteurs, chaîne de mesure et incertitude
niveau: intermediaire
classe: Première
tags: [premiere, capteur, chaîne de mesure, étalonnage, sensibilité, résolution, convertisseur, incertitude-type]
ordre: 3
resume: Un capteur traduit une grandeur physique en tension, que la chaîne de mesure convertit en nombre. La droite d'étalonnage donne la sensibilité, le convertisseur sur n bits fixe la résolution, étendue / 2ⁿ. Une mesure répétée se résume par sa moyenne et son incertitude-type u = s / √N ; on choisit un capteur dont la précision tient dans la tolérance.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [loi d'Ohm, puissance et énergie](tension-courant-ohm.md) (2nde) · outil maths : [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md), puis [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) · **Sert à** : [signaux sinusoïdaux](signaux-sinusoidaux.md) (Tle), puis les [asservissements](asservissements.md) (BUT)

# Ce que la notion représente

## Le capteur, un traducteur

Une machine automatique doit « savoir » où est une pièce, quelle force serre une bride, quelle température règne dans un four. L'automate ne sait lire que des nombres : il faut traduire la grandeur physique. C'est le rôle de la **chaîne de mesure** :

- le **capteur** transforme la grandeur physique (force, position, température) en tension électrique ;
- le **conditionneur** met cette tension en forme : il l'amplifie et la filtre ;
- le **convertisseur analogique-numérique** transforme la tension en nombre ;
- l'**automate** lit ce nombre et s'en sert pour décider.

Chaque étage ajoute sa part d'erreur : le capteur n'est pas parfaitement linéaire, le conditionneur ajoute du bruit, le convertisseur arrondit. Une mesure n'est jamais un nombre seul : elle s'accompagne d'une **incertitude**.

![Chaîne de mesure : grandeur, capteur, conditionneur, convertisseur, automate ; chaque étage ajoute une erreur](img/cap-chaine.svg)

Le même parcours s'écrit en schéma-bloc.

```mermaid
flowchart TB
    G["Grandeur physique<br/>force, position, température"] --> C["Capteur<br/>tension"]
    C --> K["Conditionneur<br/>amplification, filtrage"]
    K --> A["Convertisseur<br/>analogique-numérique"]
    A --> L["Automate<br/>valeur mesurée"]
```

> **À retenir** : la chaîne de mesure traduit une grandeur physique en nombre. Chaque étage ajoute une erreur : une mesure se donne toujours avec son incertitude.

::: facile
Un **capteur** change une grandeur en tension électrique.
Par exemple, une force devient une tension.
Le convertisseur change cette tension en nombre.
L'automate lit ce nombre.
Chaque étape ajoute une petite erreur.
:::

## L'étalonnage : une droite

Pour savoir quelle force correspond à quelle tension, on **étalonne** le capteur : on lui applique des forces connues et on relève la tension de sortie. Pour la plupart des capteurs industriels, les points s'alignent sur une droite.

La pente de cette droite est la **sensibilité** du capteur : de combien la tension change quand la force augmente d'un newton. Une fois la droite connue, on lit la force à partir de la tension mesurée.

![Droite d'étalonnage d'un capteur de force : 0 V à 0 N, 4 V à 500 N ; la pente vaut 0,008 V/N](img/cap-etalonnage.svg)

::: facile
On pose des forces connues sur le capteur.
On note chaque fois la tension.
Les points forment une droite.
La pente de la droite est la **sensibilité**.
Ensuite, on lit la force sur la droite.
:::

## La conversion numérique : un escalier

Le convertisseur ne connaît qu'un nombre limité de valeurs. Sur $n$ bits, il en distingue $2^n$ : la tension réelle, continue, devient un **escalier**. La hauteur d'une marche est la **résolution** : le plus petit écart que la chaîne peut voir.

![Conversion sur 3 bits : 8 niveaux pour 0 à 8 V ; la tension réelle devient un escalier de marches de 1 V](img/cap-can.svg)

::: facile
Le convertisseur range la tension dans des cases.
Il a un nombre limité de cases.
La taille d'une case est la **résolution**.
Avec plus de cases, la mesure est plus fine.
:::

# Les formules

## Sensibilité et étalonnage

Pour un capteur linéaire, la tension de sortie $U$ et la grandeur mesurée $x$ sont reliées par la droite d'étalonnage :

$$U = a \times x + b$$

La sensibilité $a$ est la pente :

$$a = \frac{\Delta U}{\Delta x}$$

**Ce que cela représente.**

- **Données.** Un capteur de force donne 0 V à 0 N et 4 V à 500 N.
- **Méthode.** On divise la variation de tension par la variation de force.
- **Résultat.** La sensibilité vaut $4 \div 500 = 0{,}008$ V/N, soit 8 mV par newton, et $b = 0$.
- **Interprétation.** Pour lire une force, on inverse la droite : $x = (U - b) / a$.

## Résolution d'un convertisseur

Un convertisseur de $n$ bits distingue $2^n$ valeurs sur son étendue de mesure :

$$\text{résolution} = \frac{\text{étendue}}{2^n}$$

**Ce que cela représente.**

- **Données.** Un capteur de position mesure de 0 à 100 mm.
- **Méthode.** On divise l'étendue par le nombre de valeurs du convertisseur.
- **Résultat.** 0,39 mm sur 8 bits, 0,098 mm sur 10 bits, 0,024 mm sur 12 bits.
- **Interprétation.** Chaque bit de plus double le nombre de valeurs et divise la résolution par 2.

![Résolution sur une étendue de 100 mm : 0,39 mm sur 8 bits, 0,098 mm sur 10 bits, 0,024 mm sur 12 bits, 0,0015 mm sur 16 bits](img/cap-bits.svg)

## Incertitude d'une mesure répétée

On mesure $N$ fois la même grandeur. On résume la série par sa moyenne $\bar{x}$ et son écart type expérimental $s$. L'incertitude-type sur la moyenne vaut :

$$u(\bar{x}) = \frac{s}{\sqrt{N}}$$

**Ce que cela représente.**

- **Données.** Cinq serrages d'une même bride donnent 339, 341, 340, 340 et 340 N.
- **Méthode.** On calcule la moyenne et l'écart type expérimental, puis on divise par $\sqrt{5}$.
- **Résultat.** Moyenne 340 N, $s \approx 0{,}71$ N, $u \approx 0{,}32$ N.
- **Interprétation.** Plus on fait de mesures, plus la moyenne est sûre : l'incertitude diminue comme $1 / \sqrt{N}$.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | sensibilité, en V par unité mesurée | 0,008 V/N pour un capteur de force |
| $b$ | décalage de la droite à l'origine, en V | 0 V pour un capteur bien réglé |
| $n$ | nombre de bits du convertisseur | 12 bits, soit 4 096 valeurs |
| étendue | plage de mesure du capteur | 0 à 100 mm pour un capteur de position |
| $\bar{x}$ | moyenne d'une série de mesures | 25,0105 mm pour une cote palpée |
| $s$ | écart type expérimental | 1,85 µm |
| $u$ | incertitude-type sur la moyenne | 0,65 µm pour 8 palpations |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Loi d'Ohm<br/>(2nde)"] --> N["Capteurs et<br/>mesure (1ère)"]
    S["Statistiques<br/>(maths)"] --> N
    N --> T["Signaux<br/>sinusoïdaux (Tle)"]
    N --> A["Asservissements<br/>(BUT)"]
    MC["Moindres carrés<br/>(maths)"] --> A
    click O href "tension-courant-ohm.md"
    click S href "../../mathematiques/fil-4-statistiques/statistiques-descriptives.md"
    click T href "signaux-sinusoidaux.md"
    click A href "asservissements.md"
    click MC href "../../mathematiques/fil-5-algorithmique/moindres-carres.md"
```

En Seconde, la [loi d'Ohm](tension-courant-ohm.md) décrivait des tensions et des courants. Ici, la tension devient porteuse d'**information** : elle traduit une force ou une position. La moyenne et l'écart type viennent des [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) ; au BUT, la droite d'étalonnage se calcule sur de nombreux points par la méthode des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md).

En Terminale, les [signaux sinusoïdaux](signaux-sinusoidaux.md) décrivent des grandeurs qui varient périodiquement. Au BUT, la boucle d'[asservissement](asservissements.md) corrige une machine à partir de la mesure : sans capteur fiable, pas de correction juste.

# Exemple travaillé

**Un capteur de force est placé sous une bride de serrage.** Son étalonnage donne 0 V à 0 N et 4 V à 500 N. Le convertisseur code l'étendue de 0 à 5 V sur 12 bits. On lit une tension de 2,72 V, et cinq serrages répétés donnent 339, 341, 340, 340 et 340 N.

**Étape 1, calculer la sensibilité.**

$$a = \frac{4 - 0}{500 - 0} = 0{,}008 \text{ V/N}$$

La droite d'étalonnage s'écrit $U = 0{,}008 \times F$.

**Étape 2, lire la force.** On inverse la droite :

$$F = \frac{U}{a} = \frac{2{,}72}{0{,}008} = 340 \text{ N}$$

**Étape 3, calculer la résolution.** Sur 12 bits, $2^{12} = 4\,096$ valeurs :

$$\frac{5}{4\,096} \approx 1{,}22 \text{ mV}$$

En force, une marche vaut $1{,}22 \div 8 \approx 0{,}15$ N.

**Étape 4, évaluer la répétabilité.** Moyenne : 340 N. Écart-type expérimental : $s \approx 0{,}71$ N. Incertitude-type sur la moyenne : $u = 0{,}71 \div \sqrt{5} \approx 0{,}32$ N.

La résolution, 0,15 N, est plus fine que la dispersion des serrages, 0,71 N : ce n'est pas le convertisseur qui limite la mesure, c'est la répétabilité du serrage.

![Lecture de la droite d'étalonnage : 2,72 V correspondent à 340 N ; une marche du convertisseur vaut 1,22 mV, soit 0,15 N](img/cap-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la droite d'étalonnage $U = 0{,}008 \times F$.
- **Les flèches orange.** On part de la tension lue, 2,72 V, on rejoint la droite, puis on descend sur l'axe des forces : 340 N.
- **Interprétation.** La droite d'étalonnage est la table de traduction du capteur : elle n'est valable que dans la plage où on l'a établie.

# Pièges classiques

> **Piège classique** : confondre résolution et précision. La résolution est la hauteur d'une marche du convertisseur ; la précision compare la mesure à la valeur vraie. Un afficheur à six chiffres peut se tromper de 2 mm si le capteur est mal étalonné.

> **Piège n°2** : lire au-delà de l'étendue. Un capteur de 0 à 100 mm placé à 120 mm sort une valeur sans garantie : il peut même rester bloqué à 100 mm. L'étalonnage n'est valable que dans sa plage.

> **Piège n°3** : croire que la chaîne est plus précise que son pire étage. Les erreurs de chaque étage s'ajoutent : un convertisseur très fin ne rattrape jamais un capteur médiocre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La résolution d'un capteur de position

Un capteur de position mesure de 0 à 100 mm. Le convertisseur de l'automate fonctionne sur 10 bits ; on envisage une carte sur 12 bits.

1. Calculer la résolution sur 10 bits, puis sur 12 bits.
2. Par combien la résolution est-elle divisée ?
3. La pièce est réellement à 50,03 mm. Quelle valeur l'automate lit-il dans chaque cas, s'il garde la marche inférieure ?

**Solution**

1. Sur 10 bits, $2^{10} = 1\,024$ valeurs : $100 \div 1\,024 \approx 0{,}098$ mm. Sur 12 bits, $2^{12} = 4\,096$ valeurs : $100 \div 4\,096 \approx 0{,}024$ mm.

2. Deux bits de plus multiplient le nombre de valeurs par $2^2 = 4$ : la résolution est divisée par 4.

3. Sur 10 bits, les marches tombent à 49,902 mm puis à 50,000 mm : l'automate lit **50,00 mm**. Sur 12 bits, $50{,}03 \div 0{,}0244 \approx 2\,049{,}2$ : on garde 2 049 marches, soit $2\,049 \times 0{,}0244 \approx 50{,}02$ mm.

::: demonstration

**Données.** Étendue : 100 mm ; convertisseurs de 10 et 12 bits ; position réelle : 50,03 mm.

**Résolutions.**

:::: calcul Résolution sur 10 et 12 bits
- [3] On écrit la résolution :

  $$q = \frac{\text{étendue}}{2^n}$$

- [4] Sur 10 bits : $2^{10} = 1\,024$, donc $q_{10} = 100 \div 1\,024 \approx 0{,}0977$ mm.
- [4] Sur 12 bits : $2^{12} = 4\,096$, donc $q_{12} = 100 \div 4\,096 \approx 0{,}0244$ mm.
- [2] Le rapport des deux résolutions vaut :

  $$\frac{q_{10}}{q_{12}} = \frac{2^{12}}{2^{10}} = 2^2 = 4$$

- [1] Deux bits de plus rendent la mesure 4 fois plus fine.

::::

**Valeurs lues.** Sur 10 bits : $50{,}03 \div 0{,}0977 \approx 512{,}3$, on garde 512 marches, et $512 \times 0{,}0977 = 50{,}00$ mm. Sur 12 bits : $50{,}03 \div 0{,}0244 \approx 2\,049{,}2$, on garde 2 049 marches, et $2\,049 \times 0{,}0244 \approx 50{,}02$ mm.

**Conclusion.** La résolution passe de 0,098 mm à 0,024 mm ; la même position est lue 50,00 mm sur 10 bits et 50,02 mm sur 12 bits.

:::

```python run
import math

etendue = 100       # étendue de mesure, en mm
position = 50.03    # position réelle, en mm
for n in (10, 12):
    q = etendue / 2 ** n
    marches = math.floor(position / q)
    print(f"{n} bits : résolution {q:.4f} mm, valeur lue {marches * q:.2f} mm")
```

![Escaliers de conversion autour de 50 mm : marches de 0,098 mm sur 10 bits, de 0,024 mm sur 12 bits ; 50,03 mm est lu 50,00 mm sur 10 bits et 50,02 mm sur 12 bits](img/cap-graphe-ex1.svg)

**Sur le graphe.**

- **L'escalier orange.** Sur 10 bits, les marches sont hautes : toute position entre 50,00 et 50,098 mm est lue 50,00 mm.
- **L'escalier bleu.** Sur 12 bits, les marches sont 4 fois plus petites et suivent mieux la position réelle.
- **Interprétation.** La résolution fixe le plus petit déplacement que l'automate peut voir.

## Exercice 2 — Huit palpations d'une même cote

Un palpeur de machine à commande numérique mesure huit fois la même cote. Il trouve, en mm : 25,012 ; 25,008 ; 25,010 ; 25,014 ; 25,009 ; 25,011 ; 25,010 ; 25,010.

1. Calculer la moyenne de la série.
2. L'écart type expérimental vaut $s \approx 1{,}85$ µm (calculatrice). Calculer l'incertitude-type sur la moyenne.
3. La cote doit valoir 25,01 mm à ± 0,01 mm près. Est-elle conforme ?

**Solution**

1. La somme vaut 200,084 mm, donc :

   $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

2. L'incertitude-type sur la moyenne vaut :

   $$u = \frac{1{,}85}{\sqrt{8}} \approx 0{,}65 \text{ µm}$$

3. La cote mesurée vaut $25{,}0105$ mm, avec une incertitude-type de 0,00065 mm. Elle est bien dans l'intervalle de 25,00 à 25,02 mm : la pièce est conforme, avec une large marge.

::: demonstration

**Données.** Huit mesures, en mm ; $s \approx 1{,}85$ µm ; tolérance : 25,00 à 25,02 mm.

**Moyenne.**

:::: calcul Moyenne des palpations
- [3] La moyenne est la somme des mesures divisée par leur nombre :

  $$\bar{x} = \frac{x_1 + x_2 + \dots + x_8}{8}$$

- [4] Somme : $25{,}012 + 25{,}008 + 25{,}010 + 25{,}014 + 25{,}009 + 25{,}011 + 25{,}010 + 25{,}010 = 200{,}084$ mm.
- [1] Application numérique :

  $$\bar{x} = \frac{200{,}084}{8} = 25{,}0105 \text{ mm}$$

::::

**Incertitude-type.**

:::: calcul Incertitude-type sur la moyenne
- [3] On écrit l'incertitude-type sur la moyenne de $N$ mesures :

  $$u = \frac{s}{\sqrt{N}}$$

- [4] Avec $N = 8$ : $\sqrt{8} \approx 2{,}83$.
- [1] Application numérique :

  $$u = \frac{1{,}85}{2{,}83} \approx 0{,}65 \text{ µm}$$

::::

**Conformité.** $25{,}00 < 25{,}0105 < 25{,}02$, et l'incertitude, moins d'un micromètre, est très petite devant la tolérance de 10 µm.

**Conclusion.** La cote vaut 25,0105 mm avec une incertitude-type de 0,65 µm ; la pièce est conforme.

:::

```python run
import math
import statistics

mesures = [25.012, 25.008, 25.010, 25.014, 25.009, 25.011, 25.010, 25.010]  # en mm
moyenne = statistics.mean(mesures)
s = statistics.stdev(mesures)            # écart type expérimental
u = s / math.sqrt(len(mesures))          # incertitude-type sur la moyenne
print(f"moyenne : {moyenne:.4f} mm")
print(f"s = {s * 1000:.2f} µm ; u = {u * 1000:.2f} µm")
print("conforme" if 25.00 <= moyenne <= 25.02 else "non conforme")
```

![Huit palpations entre 25,008 et 25,014 mm : moyenne 25,0105 mm, bande moyenne ± s, s ≈ 1,85 µm, u ≈ 0,65 µm](img/cap-graphe-ex2.svg)

**Sur le graphe.**

- **Les points bleus.** Ce sont les huit mesures ; trois tombent sur 25,010 mm.
- **La ligne rouge.** C'est la moyenne, 25,0105 mm.
- **La bande verte.** Elle couvre la moyenne plus ou moins un écart type : la plupart des mesures y tombent.
- **Interprétation.** Une seule palpation aurait pu donner 25,014 mm ; la moyenne de huit mesures est bien plus sûre.

## Exercice 3 — Choisir le capteur d'un four (exercice pivot : précision et tolérance)

Un four de trempe doit être régulé à 850 °C, à ± 5 °C près. Le régulateur compare la mesure du capteur à la consigne et commande les résistances chauffantes. Deux capteurs sont proposés :

- capteur A : étendue 0 à 1 000 °C, résolution 1 °C, précision ± 8 °C ;
- capteur B : étendue 0 à 1 200 °C, résolution 0,1 °C, précision ± 2 °C.

![Four de trempe : un capteur plonge dans l'enceinte, le régulateur compare la mesure à la consigne de 850 °C et commande les résistances chauffantes](img/cap-montage.svg)

1. Le capteur A affiche 850 °C. Entre quelles valeurs la température réelle peut-elle se trouver ? Le capteur A convient-il ?
2. Même question pour le capteur B.
3. Le capteur B affiche 850,3 °C. Comment faut-il écrire ce résultat ?

**Solution**

1. Avec A, la température réelle peut aller de $850 - 8 = 842$ °C à $850 + 8 = 858$ °C. Cet intervalle déborde de la tolérance, de 845 à 855 °C : le four pourrait être hors tolérance alors que le capteur annonce 850 °C. A ne convient pas.

2. Avec B, la température réelle est entre 848 et 852 °C : l'intervalle tient dans la tolérance. B convient.

3. La résolution de B, 0,1 °C, est bien plus fine que sa précision, ± 2 °C. Le dixième affiché n'a pas de sens : on écrit $850 \pm 2$ °C, pas 850,3 °C.

::: demonstration

**Données.** Tolérance : $850 \pm 5$ °C, soit de 845 à 855 °C ; précision de A : ± 8 °C ; précision de B : ± 2 °C.

**Capteur A.**

:::: calcul Intervalle du capteur A
- [3] Pour une valeur affichée $T$ et une précision $p$, la température réelle est dans l'intervalle :

  $$[T - p \, ; \, T + p]$$

- [4] Avec $T = 850$ °C et $p = 8$ °C : $850 - 8 = 842$ et $850 + 8 = 858$.
- [1] L'intervalle du capteur A vaut :

  $$[842 \, ; \, 858] \text{ °C}$$

::::

On compare : $842 < 845$ et $858 > 855$, l'intervalle sort de la tolérance des deux côtés.

**Capteur B.**

:::: calcul Intervalle du capteur B
- [4] Avec $p = 2$ °C : $850 - 2 = 848$ et $850 + 2 = 852$.
- [1] L'intervalle du capteur B vaut :

  $$[848 \, ; \, 852] \text{ °C}$$

::::

On compare : $845 < 848$ et $852 < 855$, l'intervalle tient dans la tolérance.

**Conclusion.** Seul le capteur B garantit la consigne à ± 5 °C ; son résultat s'écrit $850 \pm 2$ °C.

:::

```python run
consigne = 850          # consigne du four, en °C
tolerance = 5           # écart admis, en °C
capteurs = {"A": 8, "B": 2}    # précision de chaque capteur, en °C
for nom, precision in capteurs.items():
    bas, haut = consigne - precision, consigne + precision
    convient = bas >= consigne - tolerance and haut <= consigne + tolerance
    print(f"capteur {nom} : de {bas} à {haut} °C -> {'convient' if convient else 'ne convient pas'}")
    if convient:
        print(f"résultat : {consigne} ± {precision} °C")
```

![Intervalles des deux capteurs autour de 850 °C : A de 842 à 858 °C dépasse la tolérance de 845 à 855 °C ; B de 848 à 852 °C tient dedans](img/cap-graphe-ex3.svg)

**Sur le schéma.**

- **La bande verte.** C'est la tolérance du four, de 845 à 855 °C.
- **Le segment rouge.** Le capteur A peut se tromper de 8 °C : son intervalle sort de la bande des deux côtés.
- **Le segment bleu.** Le capteur B reste dans la bande.
- **Interprétation.** Pour régler une machine, c'est la précision du capteur qui compte, pas le nombre de décimales affichées : la régulation ne peut pas être meilleure que sa mesure.

# Ce qu'il faut retenir

- Une chaîne de mesure traduit une grandeur physique en nombre : capteur, conditionneur, convertisseur, automate. Chaque étage ajoute une erreur.
- L'étalonnage donne une droite ; sa pente est la sensibilité.
  - $\boldsymbol{U = a \times x + b}$
- Un convertisseur de $n$ bits distingue $2^n$ valeurs : chaque bit de plus divise la résolution par 2.
  - $\boldsymbol{\text{résolution} = \dfrac{\text{étendue}}{2^n}}$
- Une mesure répétée se résume par sa moyenne et son incertitude-type.
  - $\boldsymbol{u = \dfrac{s}{\sqrt{N}}}$
- La résolution n'est pas la précision : on choisit un capteur dont la précision tient dans la tolérance.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la sensibilité | $a = \Delta U / \Delta x$ | Les formules |
| Lire une grandeur | $x = (U - b) / a$ | Exemple travaillé |
| Calculer une résolution | étendue / $2^n$ | Exercice 1 |
| Résumer une série de mesures | moyenne et $u = s / \sqrt{N}$ | Exercice 2 |
| Vérifier une conformité | moyenne dans l'intervalle de tolérance | Exercice 2 |
| Choisir un capteur | intervalle de précision dans la tolérance | Exercice 3 |

# Ressources et liens

- [Vidéos : la chaîne de mesure et les capteurs (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+de+mesure+capteur+conditionneur)
- [Vidéos : incertitude-type de type A, lycée (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+A+%C3%A9cart-type+racine+de+N+lyc%C3%A9e)
- [Vidéos : étalonnage d'un capteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9talonnage+capteur+droite)
- [Vidéos : convertisseur analogique-numérique et résolution (YouTube)](https://www.youtube.com/results?search_query=convertisseur+analogique+num%C3%A9rique+r%C3%A9solution+bits)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
