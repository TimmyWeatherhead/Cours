---
id: Timmy-IND-MEN-BRUI-005
titre: Bruit dans l'atelier, additionner des décibels et protéger l'oreille
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, bruit, décibel, acoustique, exposition, prévention]
metiers: [Méthodes, Acquisition de moyens industriels, Maintenance]
ordre: 5
resume: Deux machines à 85 décibels ne font pas 170, mais 88. Et 88 décibels fatiguent l'oreille deux fois plus vite que 85. Ce cours explique cette drôle d'échelle, montre pourquoi il faut toujours traiter la machine la plus bruyante d'abord, calcule une journée d'exposition, et révèle ce que coûtent dix minutes sans casque.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [ondes et signaux](../../lycee/physique-chimie-premiere/07-ondes-signaux-spectres.md) (première), [ergonomie d'un poste](../fil-3-acquisition-et-integration/ergonomie-poste-travail.md), [signal et spectre](../fil-5-signaux-energie-robots/signal-spectre-fourier.md) · **Sert à** : [exigences et consultation](../fil-3-acquisition-et-integration/exigences-consultation-fournisseurs.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R6.02 « Mathématiques Appliquées et Outils Scientifiques » : l'acoustique n'est pas nommée dans ce programme

**À la fin de ce cours, vous saurez :**

- additionner des niveaux sonores (exercices 1 et 2) ;
- prévoir l'effet de la distance (exercice 3) ;
- choisir quelle machine traiter en premier (exercice 4) ;
- calculer une exposition sur la journée, et la comparer aux seuils (exercice 5) ;
- chiffrer l'effet d'un casque mal porté, et une durée autorisée (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Une évaluation officielle suit une norme de mesure, avec un appareil étalonné. Ce cours aide à la préparer et à la comprendre.

# Ce que la notion représente

## Une oreille qui compte par multiplications

Dans une pièce noire, une bougie change tout. En plein soleil, on ne remarque pas la même bougie. L'oreille fonctionne ainsi : elle est sensible aux **rapports**.

Entre le bruit le plus faible et le plus fort supportable, l'énergie est multipliée par mille milliards. On range cette immense plage sur une petite échelle, de 0 à 120 **décibels** (dB).

- Ajouter 10 dB, c'est multiplier l'énergie par 10.
- Ajouter 3 dB, c'est la multiplier par 2.

::: facile
+10 décibels : 10 fois plus d'énergie.
+3 décibels : 2 fois plus d'énergie.
L'échelle avance par multiplications.
:::

## Deux aspirateurs

Un aspirateur fait 75 dB. Deux aspirateurs font 78 dB, et non 150. Deux sources égales doublent l'énergie : on ajoute 3.

![Échelle de niveaux sonores, de la chambre calme au marteau-piqueur](img/brui-echelle.svg)

**Sur le schéma.**

- **Vert.** Des bruits sans danger pour l'ouïe.
- **Orange.** À partir de 80 dB sur une journée, on commence à protéger.
- **Rouge.** Quelques minutes suffisent à abîmer l'oreille.
- **Interprétation.** De 85 à 100 dB, l'écart paraît petit. L'énergie est multipliée par trente-deux.

::: facile
1 aspirateur : 75 décibels.
2 aspirateurs : 78 décibels.
On ajoute 3, pas 75.
:::

## Un seau qui se remplit

L'oreille reçoit de l'énergie toute la journée, comme un seau sous un robinet. Un petit filet pendant huit heures, ou un grand jet pendant quinze minutes : le seau est plein pareil.

Une fois abîmées, les cellules de l'oreille interne **ne repoussent pas**. La perte est définitive, et l'on s'en aperçoit trop tard.

::: facile
Le bruit remplit un seau.
Fort et court, ou faible et long : même résultat.
Une oreille abîmée le reste.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Niveau sonore $L$ | le bruit à un endroit, en décibels | 85 dB |
| Intensité $I$ | l'énergie reçue par seconde et par mètre carré | 10⁻⁴ W/m² |
| Décibel pondéré A, noté dB(A) | corrigé selon la sensibilité de l'oreille | 85 dB(A) |
| Exposition quotidienne | la moyenne d'énergie, ramenée à 8 h | 85,3 dB(A) |
| Encoffrement | une boîte isolante autour de la machine | −15 dB |
| Réverbération | le son renvoyé par les murs | un gymnase vide |

::: facile
dB(A) : corrigé pour l'oreille humaine.
Exposition : le bruit de toute la journée.
Encoffrer : mettre la machine dans une boîte.
:::

# Les règles et les outils

## Additionner des bruits

Le niveau vaut $L = 10 \log\dfrac{I}{I_0}$, avec $I_0 = 10^{-12}$ W/m². Les énergies s'ajoutent, et non les décibels. Pour des niveaux $L_1$, …, $L_n$ :

$$L = 10 \log\left(10^{L_1/10} + 10^{L_2/10} + \dots + 10^{L_n/10}\right)$$

::: demonstration Revenir à l'énergie

**Données.** Des sources indépendantes, de niveaux $L_1$, …, $L_n$ au même endroit. Leurs intensités s'ajoutent : $I = I_1 + \dots + I_n$.

**On cherche.** Le niveau total $L$.

**Raisonnement.** Démonstration directe : on passe des niveaux aux intensités, on ajoute, puis on revient.

:::: calcul Aller et retour
- [3] De $L_i = 10 \log\dfrac{I_i}{I_0}$, on tire $\dfrac{I_i}{I_0} = 10^{L_i/10}$.
- [3] On ajoute : $\dfrac{I}{I_0} = 10^{L_1/10} + \dots + 10^{L_n/10}$.
- [4] On prend le logarithme décimal, et l'on multiplie par 10.
- [1] On obtient :

  $$L = 10 \log\left(10^{L_1/10} + \dots + 10^{L_n/10}\right)$$

::::

**Conclusion.** Le résultat est en décibels. Pour $n$ sources égales, il vaut $L_1 + 10 \log n$ : 3 dB de plus pour deux, 10 dB pour dix.

**Source.** [Université d'État de Géorgie (HyperPhysics), les décibels](https://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html)

:::

## Une journée de travail

On ajoute les énergies de chaque période, puis on divise par 8 h. Avec des durées $t_i$ en heures :

- $L_{ex} = 10 \log\left(\dfrac{1}{8}\sum t_i\,10^{L_i/10}\right)$.

Le Code du travail fixe trois seuils, pour l'exposition quotidienne et pour les bruits très courts, dits « de crête » :

| Seuil | Journée | Crête | Ce qu'il déclenche |
|---|---|---|---|
| Action, valeur basse | 80 dB(A) | 135 dB(C) | informer, proposer des protections |
| Action, valeur haute | 85 dB(A) | 137 dB(C) | réduire le bruit, faire porter les protections |
| Limite | 87 dB(A) | 140 dB(C) | ne jamais dépasser, protections comptées |

## Agir dans le bon ordre

1. **À la source** : une machine plus silencieuse, un jet d'air remplacé, une vitesse réduite.
2. **Sur le chemin** : encoffrer, éloigner, poser un écran, couvrir le plafond d'absorbant.
3. **Sur l'organisation** : moins de personnes, moins longtemps.
4. **Sur la personne**, en dernier : casque ou bouchons.

Le meilleur moment pour agir est l'**achat**. Une exigence écrite, « moins de 75 dB(A) au poste, mesuré à la réception », coûte bien moins cher qu'un encoffrement posé après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Ondes et signaux<br/>(Première)"] --> C["Bruit dans l'atelier<br/>(BAC+3)"]
    B["Ergonomie d'un poste<br/>(BAC+3)"] --> C
    C --> D["Exigences<br/>et consultation (BAC+3)"]
```

# Exemple travaillé

**Trois machines autour d'un poste.** Au poste, chacune seule donne 92, 88 et 80 dB(A).

**Étape 1, les énergies.** $10^{9{,}2} = 1{,}58 \times 10^9$, $10^{8{,}8} = 0{,}63 \times 10^9$ et $10^{8} = 0{,}10 \times 10^9$.

**Étape 2, le total.** La somme vaut $2{,}32 \times 10^9$, soit $L = 93{,}6$ dB(A).

**Étape 3, essayer la plus facile.** On supprime la machine à 80. Il reste $2{,}22 \times 10^9$, soit 93,5. Personne n'entend la différence.

**Étape 4, essayer la plus forte.** On encoffre celle de 92, qui passe à 77. La somme devient $0{,}78 \times 10^9$, soit 88,9 : presque 5 dB de moins.

**Étape 5, continuer.** La machine à 88 domine maintenant. On la traite à son tour : elle descend à 78. Le total tombe à 83,3 dB(A).

La règle : on traite **la plus bruyante**, puis on recommence le calcul.

```python run
from math import log10


def total(levels):
    return 10 * log10(sum(10 ** (x / 10) for x in levels))


def show(value):
    return f"{value:.1f}".replace(".", ",")


CASES = {
    "au départ": [92, 88, 80],
    "sans la moins forte": [92, 88],
    "la plus forte encoffrée": [77, 88, 80],
    "les deux plus fortes": [77, 78, 80],
}
for name, levels in CASES.items():
    print(f"{name} : {show(total(levels))} dB(A)")
for count in (1, 2, 4, 10):
    print(f"{count} machines à 85 dB :",
          show(total([85] * count)))
```

# Pièges classiques

> **Piège classique** : ajouter les décibels. **Copie fautive :** « $85 + 85 = 170$ dB. » **Diagnostic :** une échelle logarithmique ne s'additionne pas. **Correction :** revenir à l'énergie : 88 dB.

> **Piège n°2** : faire la moyenne simple d'une journée. **Copie fautive :** « 4 h à 90 et 4 h à 70 : 80 en moyenne. » **Diagnostic :** l'énergie à 90 est cent fois plus grande. **Correction :** moyenne des énergies : 87 dB(A).

> **Piège n°3** : commencer par la machine la plus facile. **Copie fautive :** « On traite le petit ventilateur. » **Diagnostic :** il ne pèse rien dans la somme. **Correction :** la plus forte d'abord.

> **Piège n°4** : lire le chiffre du catalogue comme un bruit au poste. **Copie fautive :** « 80 dB annoncés, donc 80 dB ici. » **Diagnostic :** la machine a peut-être été mesurée seule, dehors, à vide. **Correction :** demander les conditions, puis mesurer à la réception.

> **Piège n°5** : compter sur le casque pour tout. **Copie fautive :** « Il atténue de 30 dB, le problème est réglé. » **Diagnostic :** on l'enlève pour parler, pour boire, pour téléphoner. **Correction :** réduire le bruit, puis protéger.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Doubler, décupler

**Difficulté : 1/5**

**Énoncé.** Une machine donne 80 dB à votre place.

1. On en ajoute une deuxième, identique. Quel niveau ?
2. On en met quatre. Et dix ?
3. Combien de machines pour 100 dB ?

**Solution**

1. **83 dB.**
2. **86 et 90 dB.** Quatre machines font deux doublements.
3. **Cent.** +20 dB, soit deux fois « multiplier par dix ».

## Exercice 2 — La grande et la petite

**Difficulté : 2/5**

**Énoncé.** Deux sources donnent 85 et 75 dB.

1. Calculez le total.
2. Refaites avec 85 et 82.
3. Énoncez une règle simple pour deux sources qui diffèrent de plus de 10 dB.

**Solution**

1. **85,4 dB.** $10 \log(10^{8{,}5} + 10^{7{,}5})$.
2. **86,8 dB.**
3. **La plus forte compte seule**, à moins d'un demi-décibel près.

## Exercice 3 — S'éloigner

**Difficulté : 3/5**

**Énoncé.** Dehors, une petite machine donne 90 dB à 1 m. L'énergie se répartit sur une surface qui grandit comme le carré de la distance.

1. De combien baisse le niveau quand la distance double ?
2. Quel niveau à 4 m ? À 10 m ?
3. Dans un atelier aux murs de béton, on mesure 84 dB à 10 m. Pourquoi ?

**Solution**

1. **6 dB.** L'énergie est divisée par quatre : $10 \log 4 \approx 6$.
2. **78 et 70 dB.** $90 - 20 \log 4$ et $90 - 20 \log 10$.
3. **Les murs renvoient le son.** Loin de la machine, on entend surtout ces retours. S'éloigner ne sert plus, et l'on pose de l'absorbant au plafond.

## Exercice 4 — Le budget unique

**Difficulté : 3/5**

**Énoncé.** Au poste, une presse donne 90, une soufflette 91 et un convoyeur 84 dB(A). On ne peut payer qu'une action : encoffrer la presse (−12 dB), changer la soufflette (−10 dB) ou caoutchouter le convoyeur (−8 dB).

1. Calculez le niveau de départ.
2. Calculez-le après chaque action.
3. Laquelle choisir ? Laquelle coûte sans doute le moins ?

**Solution**

1. **94,0 dB(A).** La somme des énergies vaut $2{,}51 \times 10^9$.
2. **92,0 ; 91,3 et 93,6 dB(A).**
3. **La soufflette.** Elle gagne le plus, et une buse silencieuse coûte quelques dizaines d'euros. Il restera la presse, à traiter ensuite.

## Exercice 5 — Une journée d'opérateur

**Difficulté : 4/5**

**Énoncé.** Une personne passe 1 h à la meule, à 94 dB(A), et 7 h au montage, à 75 dB(A).

1. Calculez son exposition quotidienne.
2. À quels seuils la comparer ? Que doit faire l'employeur ?
3. On supprime tout le bruit du montage. Que gagne-t-on ?
4. On réduit la meule à 20 minutes. Et maintenant ?

**Solution**

1. **85,3 dB(A).** $10 \log\dfrac{10^{9{,}4} + 7 \times 10^{7{,}5}}{8}$.
2. **Elle dépasse 85.** Il faut un programme pour réduire le bruit, et veiller au port des protections.
3. **0,3 dB.** On arrive à 85,0. L'heure de meule fait presque tout.
4. **81,3 dB(A)** environ, si les 40 autres minutes se passent au montage. On passe sous 85, et l'on reste au-dessus de 80 : l'information et les protections restent dues.

## Exercice 6 — Dix minutes sans casque

**Difficulté : 4/5**

**Énoncé.** Un casque atténue de 30 dB. Il est porté pendant une fraction $f$ du temps, dans un bruit constant.

1. Montrez que l'atténuation réelle vaut $-10 \log\left(1 - f + f \times 10^{-3}\right)$.
2. Calculez-la pour 100, 98 et 90 % du temps.
3. À quoi correspondent 2 % d'une journée de 8 h ?
4. Que préférer : un casque de 30 dB porté 90 % du temps, ou un casque confortable de 20 dB, porté tout le temps ?

**Solution**

1. **On ajoute les énergies.** Sans casque : la fraction $1 - f$. Avec : la fraction $f$, divisée par mille.
2. **30, 16,8 et 10 dB.** Dix pour cent d'oubli font perdre les deux tiers de la protection.
3. **À dix minutes.**
4. **Le casque confortable.** Il protège de 20 dB, contre 10. Le meilleur casque est celui que l'on garde.

![Atténuation réelle d'un casque de 30 dB selon le temps de port](img/brui-ex-casque.svg)

**Sur le graphe.**

- **Point vert.** Porté tout le temps : 30 dB.
- **Point rouge.** Porté 90 % du temps : 10 dB.
- **Interprétation.** La courbe s'effondre au premier oubli.

## Exercice 7 — Combien de temps ? (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** On veut rester à 85 dB(A) d'exposition quotidienne au plus. Une tâche bruyante a un niveau $L$, et l'on néglige le reste de la journée.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) donne $\log(ab) = \log a + \log b$, et dit que $\log x = y$ équivaut à $x = 10^y$.

1. Démontrez la formule de la durée maximale $t$, en heures.
2. Calculez-la pour 88, 95 et 100 dB(A).
3. Vérifiez la règle d'atelier : « 3 dB de plus, deux fois moins de temps ».
4. Un essai dure 40 min, à 100 dB(A). Trouvez deux solutions.

**Solution**

1. **On écrit l'exposition, puis on isole $t$.**

::: demonstration

**Données.** L'exposition vaut $L_{ex} = 10 \log\left(\dfrac{t}{8}\,10^{L/10}\right)$, avec $t > 0$ en heures.

**On cherche.** Les durées $t$ telles que $L_{ex} \leq 85$.

**Raisonnement.** Démonstration directe : on sépare le logarithme d'un produit, puis on revient au nombre.

:::: calcul Isoler la durée
- [3] Le logarithme d'un produit est une somme : $L_{ex} = L + 10 \log\dfrac{t}{8}$.
- [4] La condition devient $\log\dfrac{t}{8} \leq \dfrac{85 - L}{10}$. La fonction $x \mapsto 10^x$ est croissante : elle conserve l'ordre.
- [1] On trouve :

  $$t \leq 8 \times 10^{(85 - L)/10}$$

::::

**Conclusion.** La durée est en heures. À 85 dB(A), on retrouve 8 h.

:::

2. **4 h, 48 min et 15 min.** $8 \times 10^{-0{,}3}$, $8 \times 10^{-1}$ et $8 \times 10^{-1{,}5} \approx 0{,}25$ h.

3. **Oui, presque exactement.** $10^{-0{,}3} \approx 0{,}501$.

4. **Réduire, ou s'éloigner.** Il faut descendre à 95,8 dB(A) au plus pour 40 min. Un écran ou un encoffrement le permet. Mieux : piloter l'essai depuis une cabine, où l'on mesure 70 dB(A).

![Durée quotidienne maximale selon le niveau sonore, pour une exposition de 85 dB(A)](img/brui-ex-duree.svg)

**Sur le graphe.**

- **Points.** 8 h à 85, 4 h à 88, 48 min à 95, 15 min à 100.
- **Interprétation.** La courbe tombe si vite qu'au-delà de 100 dB, compter les minutes ne protège plus personne.

```python run
from math import log10


def longest_day(level, limit=85):
    """Hours allowed at this level, alone in the day."""
    return 8 * 10 ** ((limit - level) / 10)


def exposure(periods):
    """periods: list of (hours, level)."""
    energy = sum(t * 10 ** (x / 10) for t, x in periods)
    return 10 * log10(energy / 8)


for level in (85, 88, 91, 95, 100, 105):
    minutes = 60 * longest_day(level)
    print(f"{level} dB(A) : {minutes:5.0f} min")
print("journée de l'exercice 5 :",
      f"{exposure([(1, 94), (7, 75)]):.1f}".replace(".", ","))
print("meule réduite à 20 min :",
      f"{exposure([(1/3, 94), (23/3, 75)]):.1f}"
      .replace(".", ","))
print("40 min à 100 dB(A) :",
      f"{exposure([(2/3, 100)]):.1f}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un niveau et un seuil.
- **Méthode.** On isole la durée dans $L + 10 \log(t/8) \leq 85$.
- **Résultat.** $t \approx 0{,}25$ h à 100 dB(A).
- **Interprétation.** Un petit écart de décibels change des heures en minutes. Voilà pourquoi on mesure, au lieu de juger à l'oreille.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que donnent deux sources de 85 dB ?
2. Quelle machine traiter en premier ?
3. Quels sont les trois seuils d'exposition sur une journée ?
4. Pourquoi un casque retiré dix minutes protège-t-il si mal ?
5. Comment trouver quelle pièce de la machine fait ce bruit ? Quel cours lire ?

**Solution**

1. **88 dB.** À revoir : [Deux aspirateurs](#deux-aspirateurs).
2. **La plus bruyante au poste.** À revoir : [Exemple travaillé](#exemple-travaille).
3. **80, 85 et 87 dB(A).** À revoir : [Une journée de travail](#une-journee-de-travail).
4. **L'énergie reçue sans casque est mille fois plus grande.** À revoir : [Exercice 6](#exercice-6-dix-minutes-sans-casque).
5. **Signal et spectre.** À revoir : [signal et spectre](../fil-5-signaux-energie-robots/signal-spectre-fourier.md).

## L'essentiel

- Les énergies s'ajoutent, et non les décibels.
- 3 dB de plus, c'est deux fois plus d'énergie, et deux fois moins de temps permis.
- On traite la source la plus forte, puis on recalcule.
- Une perte d'audition est définitive.
- Le bruit se négocie à l'achat.
- Trois formules :
  - $\boldsymbol{L = L_1 + 10 \log n}$ pour $n$ sources égales
  - $\boldsymbol{L_2 = L_1 - 20 \log(d_2/d_1)}$ dehors, avec la distance
  - $\boldsymbol{t = 8 \times 10^{(85 - L)/10}}$ pour la durée, en heures
- Image mentale : le seau sous le robinet.

# Récapitulatif / antisèche

| Écart | Énergie | Durée permise |
|---|---|---|
| +3 dB | × 2 | ÷ 2 |
| +5 dB | × 3 environ | ÷ 3 |
| +10 dB | × 10 | ÷ 10 |
| +20 dB | × 100 | ÷ 100 |

| Situation | Premier geste |
|---|---|
| Achat d'une machine | écrire un niveau au poste, et comment le mesurer |
| Air comprimé qui siffle | buse silencieuse, baisse de pression |
| Tôle qui vibre | fixer, ou coller un amortissant |
| Atelier qui résonne | absorbant au plafond |
| Rien n'est possible tout de suite | protections confortables, portées sans interruption |

# Ressources et liens

## Sources du cours

- [Institut national de recherche et de sécurité (INRS), bruit au travail, la réglementation](https://www.inrs.fr/risques/bruit/reglementation.html) : les seuils et les obligations.
- [Institut national de recherche et de sécurité (INRS), bruit, ce qu'il faut retenir](https://www.inrs.fr/risques/bruit/ce-qu-il-faut-retenir.html) : les effets et la prévention.
- [Université d'État de Géorgie (HyperPhysics), les décibels](https://hyperphysics.phy-astr.gsu.edu/hbase/Sound/db.html) : la définition, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : décibels et bruit au travail (YouTube)](https://www.youtube.com/results?search_query=decibel+addition+bruit+au+travail+exposition+inrs+francais)
- [Recevoir un moyen](../fil-3-acquisition-et-integration/qualifier-moyen-production.md) : mesurer à la réception ce que l'on a exigé.
