---
id: Timmy-IND-MEN-TRAI-001
titre: Traitements thermiques des aciers, tremper, revenir, recuire
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, traitement thermique, trempe, revenu, cémentation, dureté]
metiers: [Méthodes, Outillage, Conception mécanique et calcul]
ordre: 1
resume: Deux barres du même acier, chauffées dans le même four. L'une se plie, l'autre casse comme du verre. Seule la vitesse de refroidissement a changé. Ce cours explique ce qui se passe dans le métal, comment choisir entre trempe, revenu, recuit et cémentation, pourquoi une pièce se fissure, et comment régler un revenu par le calcul.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [essai de traction](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) (résistance des matériaux), [chaleur et transferts](../../physique/fil-6-thermique/chaleur-transferts.md) (physique) · **Sert à** : [choisir un matériau](choisir-un-materiau.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressource R3.03 « Science des Matériaux » : « Transformation de phase » et « Traitements thermiques (masse et superficiel) »

**À la fin de ce cours, vous saurez :**

- choisir le traitement qui répond au besoin (exercice 1) ;
- calculer la part de chaque constituant (exercice 2) ;
- prévoir une dureté et une épaisseur durcie (exercices 3 et 4) ;
- expliquer une fissure, et juger une soudure (exercices 5 et 6) ;
- calculer un revenu équivalent, plus court ou plus long (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les valeurs de dureté de ce cours sont des ordres de grandeur. Pour une vraie pièce, on prend la fiche du fournisseur, et l'on contrôle.

# Ce que la notion représente

## Le caramel et la casserole

Faites un caramel. Versé dans l'eau froide, il devient dur et cassant. Refroidi doucement en remuant, le même sucre donne une pâte tendre. La recette est identique. Le **refroidissement** a tout décidé.

L'acier se comporte ainsi. Il contient du fer et un peu de carbone, moins de 1 % en général.

::: facile
Le caramel refroidi vite est cassant.
Refroidi doucement, il reste tendre.
L'acier fait pareil.
:::

## Des passagers coincés

À 850 °C, les atomes de carbone circulent librement dans le fer. En refroidissant, le fer change d'organisation, et n'a presque plus de place pour eux.

- **Lentement** : le carbone a le temps de sortir et de se regrouper. L'acier est tendre.
- **Vite** : il reste coincé, et déforme tout autour de lui. L'acier est très dur, et fragile.

![Deux chemins de refroidissement : lent vers un acier tendre, rapide vers un acier dur puis revenu](img/trai-chemins.svg)

**Sur le schéma.**

- **Courbe bleue.** Refroidissement lent, à l'air ou dans le four.
- **Courbe rouge.** Trempe, dans l'eau ou l'huile, suivie d'un second chauffage plus doux.
- **Interprétation.** Le second chauffage rend un peu de liberté au carbone. On perd de la dureté, et l'on gagne de la résistance aux chocs.

::: facile
Chaud : le carbone circule.
Refroidi vite : il reste coincé.
Coincé, il rend l'acier dur.
:::

## Dur dehors, souple dedans

Une dent d'engrenage frotte et reçoit des chocs. Il lui faut une peau dure et un cœur souple, comme un pain croustillant.

On part d'un acier pauvre en carbone. On enrichit sa peau en carbone à haute température, puis on trempe. Seule la peau durcit. C'est la **cémentation**.

::: facile
La peau est dure : elle résiste à l'usure.
Le cœur est souple : il résiste aux chocs.
C'est comme un pain croustillant.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Recuit | chauffer, puis refroidir très lentement | adoucir avant d'usiner |
| Trempe | refroidir vite | dans l'huile |
| Revenu | réchauffer après la trempe | 1 h à 600 °C |
| Martensite | l'acier au carbone coincé | très dur, fragile |
| Perlite | des couches fines, dures et tendres | acier refroidi à l'air |
| Trempabilité | l'aptitude à durcir jusqu'au cœur | meilleure avec du chrome |
| Dureté Rockwell C (HRC) | la résistance à une pointe | une lime : 62 HRC |

::: facile
Recuit : adoucir.
Trempe : durcir.
Revenu : calmer après la trempe.
:::

# Les règles et les outils

## Compter les constituants

Un acier refroidi lentement contient deux constituants : la ferrite, tendre, presque sans carbone, et la perlite, plus dure, à 0,77 % de carbone. Pour un acier de teneur $c$ inférieure à 0,77 %, la part de perlite est :

$$w = \frac{c - c_f}{c_p - c_f}$$

::: demonstration La règle des leviers

**Données.** Une masse 1 d'acier de teneur $c$. La ferrite contient $c_f = 0{,}02$ % de carbone, la perlite $c_p = 0{,}77$ %.

**On cherche.** La part $w$ de perlite.

**Raisonnement.** Démonstration directe : le carbone total se partage entre les deux constituants.

:::: calcul Bilan du carbone
- [3] La ferrite a pour masse $1 - w$ : elle contient $(1 - w)\,c_f$ de carbone. La perlite en contient $w\,c_p$.
- [3] Le carbone se conserve : $c = (1 - w)\,c_f + w\,c_p$.
- [4] On regroupe : $c - c_f = w\,(c_p - c_f)$. La différence $c_p - c_f$ n'est pas nulle.
- [1] On trouve :

  $$w = \frac{c - c_f}{c_p - c_f}$$

::::

**Conclusion.** $w$ est sans unité, entre 0 et 1. Un acier à 0,35 % contient $0{,}33/0{,}75 = 44$ % de perlite.

**Source.** [Université de Cambridge (DoITPoMS), diagrammes de phases](https://www.doitpoms.ac.uk/tlplib/phase-diagrams/index.php)

:::

## Quatre traitements, quatre buts

| But | Traitement | Température | Refroidissement |
|---|---|---|---|
| Usiner ou plier plus facilement | recuit | vers 850 °C | dans le four |
| Durcir | trempe | vers 850 °C | eau, huile ou gaz |
| Rendre moins fragile | revenu | de 150 à 650 °C | à l'air |
| Durcir la peau seule | cémentation, puis trempe | vers 925 °C | huile |

La température exacte dépend de l'acier. Trop bas, le carbone reste en place. Trop haut, les grains grossissent, et la pièce devient fragile.

## Deux idées à ne pas mélanger

- La dureté **maximale** dépend surtout du **carbone**. Ordre de grandeur, jusqu'à 0,6 % : $\text{HRC} \approx 20 + 60\sqrt{c}$.
- La **profondeur** durcie dépend des **alliages**. Le chrome et le molybdène ralentissent la sortie du carbone. Le cœur d'une grosse pièce a alors le temps de durcir, même dans l'huile.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Essai de traction<br/>(BAC+1)"] --> C["Traitements thermiques<br/>(BAC+2)"]
    B["Chaleur et transferts<br/>(BAC+1)"] --> C
    C --> D["Choisir un matériau<br/>(BAC+2)"]
```

# Exemple travaillé

**Un axe à 35 HRC.** Un axe de 12 kg, en acier 42CrMo4 (0,42 % de carbone, avec du chrome et du molybdène), doit atteindre 35 HRC.

**Étape 1, chauffer.** On monte à 850 °C, et l'on attend que le cœur rejoigne la peau.

**Étape 2, tremper dans l'huile.** L'eau serait inutilement brutale : les alliages suffisent. Dureté attendue : $20 + 60\sqrt{0{,}42} \approx 59$ HRC.

**Étape 3, revenir tout de suite.** Laissé ainsi, l'axe pourrait se fendre dans la nuit. La fiche du fournisseur, inventée ici, donne après 1 h :

| Revenu (°C) | 200 | 300 | 400 | 500 | 600 | 650 |
|---|---|---|---|---|---|---|
| Dureté (HRC) | 56 | 52 | 47 | 40 | 33 | 29 |

**Étape 4, choisir.** 35 se trouve entre 40 et 33. On descend de 5 points sur 7 : $500 + 100 \times 5/7 \approx 571$ °C.

**Étape 5, contrôler.** On mesure la dureté sur trois axes. Si l'on trouve 37, on refait un revenu un peu plus chaud. Si l'on trouve 32, il faut retremper : un revenu ne rend jamais la dureté perdue.

![Dureté après revenu selon la température ; 35 HRC se trouve vers 571 degrés](img/trai-revenu.svg)

**Sur le graphe.**

- **Courbe bleue.** Plus on chauffe, plus la dureté baisse.
- **Point rouge.** Le réglage choisi.
- **Interprétation.** Autour de 570 °C, 10 °C de trop coûtent 0,7 point de dureté.

```python run
from math import sqrt

SHEET = [(200, 56), (300, 52), (400, 47),
         (500, 40), (600, 33), (650, 29)]


def quenched_hardness(carbon):
    return 20 + 60 * sqrt(carbon)


def tempering_temperature(target):
    for (t1, h1), (t2, h2) in zip(SHEET, SHEET[1:]):
        if h2 <= target <= h1:
            return t1 + (t2 - t1) * (h1 - target) / (h1 - h2)
    return None


def pearlite_share(carbon):
    return (carbon - 0.02) / (0.77 - 0.02)


for name, carbon in (("C20", 0.20), ("C35", 0.35),
                     ("42CrMo4", 0.42), ("C60", 0.60)):
    print(f"{name} : perlite {100 * pearlite_share(carbon):.0f} %,"
          f" trempé {quenched_hardness(carbon):.0f} HRC")
for target in (50, 35, 30):
    print(f"{target} HRC : revenu à"
          f" {tempering_temperature(target):.0f} °C")
print("60 HRC :", tempering_temperature(60) or "impossible ici")
```

# Pièges classiques

> **Piège classique** : tremper un acier sans carbone. **Copie fautive :** « Je trempe cette tôle à 0,05 % pour la durcir. » **Diagnostic :** presque rien à coincer. **Correction :** choisir plus de carbone, ou enrichir la peau.

> **Piège n°2** : oublier le revenu. **Copie fautive :** « 60 HRC, parfait, on monte la pièce. » **Diagnostic :** elle cassera au premier choc. **Correction :** revenir dans les heures qui suivent.

> **Piège n°3** : confondre dureté et rigidité. **Copie fautive :** « Trempée, la barre fléchira moins. » **Diagnostic :** le module de Young ne change presque pas. **Correction :** pour fléchir moins, on change la forme.

> **Piège n°4** : finir la pièce avant le traitement. **Copie fautive :** « Cote finale usinée, puis trempe. » **Diagnostic :** la pièce gonfle et se tord. **Correction :** laisser une surépaisseur, et rectifier après.

> **Piège n°5** : écrire « trempé » sur le plan. **Copie fautive :** « Traitement : trempe. » **Diagnostic :** le fournisseur ne sait pas quoi atteindre. **Correction :** donner la dureté voulue, sa tolérance, et l'endroit où la mesurer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le bon traitement

**Difficulté : 1/5**

**Énoncé.** Que choisir pour ces quatre pièces ?

1. Une lime.
2. Un ressort de suspension.
3. Un pignon de boîte de vitesses.
4. Une tôle trop dure à plier.

**Solution**

1. **Trempe et revenu vers 200 °C.** Il faut une grande dureté, et peu de chocs.
2. **Trempe et revenu vers 450 °C.** Il doit plier des millions de fois sans casser.
3. **Cémentation, trempe et revenu vers 180 °C.** Peau dure, cœur souple.
4. **Recuit.** On retrouve un métal tendre.

## Exercice 2 — Moitié tendre, moitié dure

**Difficulté : 2/5**

**Énoncé.** On refroidit lentement deux aciers, à 0,20 % et 0,60 % de carbone.

1. Calculez leur part de perlite.
2. Au microscope, un acier montre 60 % de perlite. Estimez son carbone.
3. Lequel se plie le mieux ?

**Solution**

1. **24 % et 77 %.** $0{,}18/0{,}75$ et $0{,}58/0{,}75$.
2. **0,47 %.** $c = 0{,}02 + 0{,}60 \times 0{,}75$.
3. **Celui à 0,20 %.** Il contient trois quarts de ferrite, tendre.

## Exercice 3 — Dur au bord, tendre au cœur

**Difficulté : 3/5**

**Énoncé.** On trempe à l'huile deux barres de 80 mm de diamètre, à 0,40 % de carbone. La première est sans alliage, la seconde contient du chrome et du molybdène.

1. Quelle dureté maximale attendre en surface, au mieux ?
2. On mesure au cœur 25 HRC pour la première, et 50 HRC pour la seconde. Expliquez.
3. Faut-il toujours payer l'acier allié ?

**Solution**

1. **Environ 58 HRC pour les deux.** Elles ont le même carbone. La première ne l'atteint peut-être pas, car l'huile refroidit lentement.
2. **Le cœur refroidit moins vite.** Dans la première, le carbone a eu le temps de sortir. Dans la seconde, les alliages l'ont retenu.
3. **Non.** Un axe fléchi travaille surtout en surface. Pour une petite pièce, l'acier simple durcit déjà jusqu'au centre.

## Exercice 4 — Deux fois plus profond

**Difficulté : 3/5**

**Énoncé.** À 925 °C, une cémentation de 4 h donne une peau de 0,8 mm. L'épaisseur suit la racine carrée du temps.

1. Combien de temps pour 1,6 mm ?
2. Et pour 1,0 mm ?
3. L'atelier propose 980 °C pour aller plus vite. Quel risque ?

**Solution**

1. **16 h.** Deux fois plus épais demande quatre fois plus de temps.
2. **6 h 15 min.** $4 \times (1{,}0/0{,}8)^2 = 6{,}25$ h.
3. **Les grains grossissent.** Le cœur devient fragile. Certains aciers le supportent, et la fiche du fournisseur le dit.

## Exercice 5 — La fissure du lundi

**Difficulté : 4/5**

**Énoncé.** Une matrice en acier à 0,6 % de carbone est trempée à l'eau le vendredi soir. Elle a un angle intérieur vif, et deux épaisseurs, 10 et 60 mm. Le lundi matin, avant le revenu, elle est fendue.

1. Trouvez quatre causes possibles.
2. Que changez-vous en premier ?
3. Pourquoi la fissure est-elle apparue après la trempe ?

**Solution**

1. **L'eau, l'angle vif, la différence d'épaisseur et l'attente avant le revenu.**
2. **Le revenu immédiat et l'huile**, qui coûtent peu. Il faut alors un acier assez allié. Ensuite, le dessin : un rayon dans l'angle, et des épaisseurs plus proches.
3. **Des efforts restent enfermés dans la pièce.** La partie mince a durci d'abord, puis la partie épaisse a tiré dessus. Un métal fragile cède parfois plusieurs heures après.

## Exercice 6 — Souder sans tremper

**Difficulté : 4/5**

**Énoncé.** À côté d'une soudure, le métal chauffe, puis refroidit très vite : une trempe involontaire. On juge le risque avec un carbone équivalent, en pourcentage :

$$C_{eq} = \text{C} + \frac{\text{Mn}}{6} + \frac{\text{Cr} + \text{Mo} + \text{V}}{5} + \frac{\text{Ni} + \text{Cu}}{15}$$

1. Calculez-le pour un acier de construction : 0,18 % de C et 1,4 % de Mn.
2. Calculez-le pour un 42CrMo4 : 0,42 % de C, 0,75 % de Mn, 1,05 % de Cr et 0,22 % de Mo.
3. Au-delà de 0,45 % environ, on préchauffe. Que concluez-vous ? À quoi sert de préchauffer ?

**Solution**

1. **0,41 %.** $0{,}18 + 0{,}233$.
2. **0,80 %.** $0{,}42 + 0{,}125 + 0{,}254$.
3. **Le premier se soude facilement, pour une épaisseur moyenne.** Le second demande un préchauffage et une procédure écrite. Une pièce déjà chaude refroidit moins vite : le carbone a le temps de sortir.

## Exercice 7 — Moins chaud, plus longtemps (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** Un revenu de 1 h à 600 °C donne la bonne dureté. Le four disponible ne dépasse pas 550 °C. Une règle empirique dit que deux revenus donnent la même dureté s'ils ont le même paramètre $P = T\,(20 + \log t)$, avec $T$ en kelvins et $t$ en heures.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) définit le logarithme décimal : $\log t = y$ équivaut à $t = 10^y$. La température en kelvins vaut celle en degrés Celsius, plus 273.

1. Démontrez la formule de la durée équivalente $t_2$ à une température $T_2$.
2. Calculez-la à 550 °C, puis à 625 °C.
3. L'axe travaillera 10 000 h à 400 °C. Sa dureté est-elle menacée ?
4. Que vaut cette règle ?

**Solution**

1. **On égalise les deux paramètres.**

::: demonstration

**Données.** Un premier revenu $(T_1 ; t_1)$, une nouvelle température $T_2 > 0$, et l'égalité $T_1\,(20 + \log t_1) = T_2\,(20 + \log t_2)$.

**On cherche.** La durée $t_2$.

**Raisonnement.** Démonstration directe : on isole le logarithme, puis on revient au nombre.

:::: calcul Isoler la durée
- [3] On divise par $T_2$, qui n'est pas nul : $20 + \log t_2 = \dfrac{T_1}{T_2}\,(20 + \log t_1)$.
- [4] On retranche 20 des deux côtés.
- [1] On revient au nombre avec la puissance de 10 :

  $$t_2 = 10^{\,\frac{T_1}{T_2}(20 + \log t_1) - 20}$$

::::

**Conclusion.** $t_2$ est en heures, comme $t_1$. Une petite baisse de température se paie par une durée bien plus longue, car le temps est dans l'exposant.

:::

2. **16 h, puis 16 min.** À 550 °C : $\log t_2 = 873 \times 20/823 - 20 \approx 1{,}215$. À 625 °C : $\log t_2 \approx -0{,}557$, soit 0,28 h.

3. **Non.** Pour 10 000 h, $P = 673 \times 24 = 16\,152$. Le revenu a donné $873 \times 20 = 17\,460$. Le service est plus doux que le revenu.

4. **Elle est pratique, et approchée.** Le nombre 20 convient à beaucoup d'aciers. Pour des durées très différentes, on vérifie sur une éprouvette.

![Durée de revenu équivalente selon la température, sur une échelle qui multiplie par dix](img/trai-ex-duree.svg)

**Sur le graphe.**

- **Droite bleue.** Tous ces réglages donnent la même dureté.
- **Point rouge.** 550 °C pendant 16 h.
- **Interprétation.** L'échelle verticale multiplie par dix à chaque trait. Perdre 50 °C coûte seize fois plus de temps de four.

```python run
from math import log10


def parameter(celsius, hours):
    return (celsius + 273) * (20 + log10(hours))


def equivalent_hours(celsius, reference):
    return 10 ** (reference / (celsius + 273) - 20)


reference = parameter(600, 1)
print(f"paramètre de référence : {reference:.0f}")
for celsius in (500, 550, 575, 600, 625, 650):
    hours = equivalent_hours(celsius, reference)
    if hours >= 1:
        text = f"{hours:.1f} h".replace(".", ",")
    else:
        text = f"{60 * hours:.0f} min"
    print(f"{celsius} °C : {text}")
service = parameter(400, 10000)
print(f"service à 400 °C : {service:.0f},",
      "sans danger" if service < reference else "à vérifier")
```

**Ce que cela représente.**

- **Données.** Un revenu connu, et un four limité.
- **Méthode.** On conserve $P = T\,(20 + \log t)$.
- **Résultat.** $t_2 \approx 16$ h à 550 °C.
- **Interprétation.** Le calcul est possible, et la facture d'énergie aussi : seize heures de four méritent un appel à un sous-traitant.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que se passe-t-il quand on refroidit vite un acier chaud ?
2. Pourquoi faire un revenu ?
3. De quoi dépend la dureté maximale ? Et la profondeur durcie ?
4. Que doit indiquer un plan ?
5. Une pièce casse après des milliers de cycles. Quel cours lire ?

**Solution**

1. **Le carbone reste coincé, et l'acier devient dur et fragile.** À revoir : [Des passagers coincés](#des-passagers-coinces).
2. **Pour lui rendre de la résistance aux chocs.** À revoir : [Quatre traitements, quatre buts](#quatre-traitements-quatre-buts).
3. **Du carbone, puis des alliages.** À revoir : [Deux idées à ne pas mélanger](#deux-idees-a-ne-pas-melanger).
4. **La dureté, sa tolérance et la zone de mesure.** À revoir : [Pièges classiques](#pieges-classiques).
5. **La fatigue des matériaux.** À revoir : [courbe de Wöhler](../../resistance-des-materiaux/fil-5-fatigue/fatigue-wohler.md).

## L'essentiel

- La vitesse de refroidissement décide de la dureté.
- Une trempe se termine toujours par un revenu.
- Le carbone donne la dureté, les alliages donnent la profondeur.
- Un angle vif et une trempe brutale font une fissure.
- Trois formules :
  - $\boldsymbol{w = \dfrac{c - c_f}{c_p - c_f}}$ pour la part de perlite
  - $\boldsymbol{\text{HRC} \approx 20 + 60\sqrt{c}}$ pour la dureté maximale
  - $\boldsymbol{P = T\,(20 + \log t)}$ pour comparer deux revenus
- Image mentale : le caramel versé dans l'eau froide.

# Récapitulatif / antisèche

| Je veux | Je choisis | Je surveille |
|---|---|---|
| Usiner facilement | recuit | la surface, qui s'oxyde |
| Dureté maximale | trempe, revenu vers 200 °C | la fragilité |
| Résistance et chocs | trempe, revenu vers 600 °C | la dureté sur trois pièces |
| Peau dure | cémentation | la durée, qui suit le carré de l'épaisseur |
| Souder | un acier à faible carbone équivalent | le préchauffage |
| Une cote précise | rectifier après traitement | la surépaisseur |

# Ressources et liens

## Sources du cours

- [Université de Cambridge (DoITPoMS), diagrammes de phases](https://www.doitpoms.ac.uk/tlplib/phase-diagrams/index.php) : la règle des leviers, en anglais.
- [Université de Cambridge (DoITPoMS), l'essai Jominy](https://www.doitpoms.ac.uk/tlplib/jominy/index.php) : mesurer la trempabilité, en anglais.
- [Institut de technologie du Massachusetts (MIT), science des matériaux](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/) : les bases, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : trempe, revenu et martensite (YouTube)](https://www.youtube.com/results?search_query=traitement+thermique+acier+trempe+revenu+martensite+cours+francais)
- [Simuler la chaleur dans une pièce](../fil-5-signaux-energie-robots/equation-chaleur-simulation.md) : prévoir la vitesse de refroidissement au cœur.
