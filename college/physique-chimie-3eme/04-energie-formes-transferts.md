---
id: Timmy-PHY-3EM-ENE-004
titre: Énergie : formes, transferts et conservation
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, énergie, joule, watt, kWh, puissance, conservation, rendement]
ordre: 4
resume: Un skateur lâché en haut d'une rampe file au fond, puis remonte de l'autre côté, mais jamais tout à fait aussi haut. Où est passé le reste ? Ce cours suit l'énergie à la trace, d'une forme à l'autre. Il montre aussi pourquoi rouler deux fois plus vite est quatre fois plus dangereux.
---

> **Fil rouge 1 (proportionnalité) et 2 (grandeurs et mesures)** · **Vient de** : [mouvement et vitesse](02-mouvement-vitesse-referentiel.md), [forces et poids](03-forces-poids-equilibre.md) · **Sert à** : [circuits électriques](05-circuits-electriques-loi-ohm.md), [énergie, sources et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · l'énergie et ses conversions : formes d'énergie, transferts, conservation, puissance, unités J et kWh

**À la fin de ce cours, vous saurez :**

- nommer les formes d'énergie et leurs conversions (exercices 1 et 4) ;
- relier énergie, puissance et durée (exercices 2 et 6) ;
- calculer une énergie cinétique (exercice 3) ;
- utiliser la conservation de l'énergie (exercices 4 et 5) ;
- expliquer le danger de la vitesse avec des nombres (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'énergie change de costume

L'énergie est ce qu'il faut pour mettre en mouvement, soulever, chauffer ou éclairer. Elle prend plusieurs formes :

| Forme | Où la trouver ? |
|---|---|
| cinétique | un objet qui bouge |
| potentielle de position | un objet en hauteur |
| chimique | un aliment, une pile, de l'essence |
| électrique | un appareil branché |
| lumineuse | le soleil, une lampe |
| thermique | un objet chaud |
| nucléaire | le noyau des atomes |

Passer d'une forme à une autre s'appelle une **conversion**. Une lampe convertit de l'énergie électrique en énergie lumineuse et thermique.

::: facile
Un vélo qui roule a de l'énergie cinétique.
Un pot sur un balcon a de l'énergie de position.
Un sandwich contient de l'énergie chimique.
:::

## Rien ne se perd

L'énergie ne se crée pas et ne disparaît pas. C'est la **conservation de l'énergie**. Suivons un skateur :

![Un skateur en haut d'une rampe, puis au fond, puis de l'autre côté un peu moins haut, avec des barres qui montrent son énergie](img/joule-skate.svg)

**Sur le schéma.**

- **En haut.** Il est immobile : toute son énergie est de position (en bleu).
- **Au fond.** Il file : elle est devenue cinétique (en orange).
- **Interprétation.** La partie rouge est la chaleur des frottements. Les trois barres ont la **même hauteur** : rien n'a disparu.

::: facile
En haut, il est immobile.
En bas, il va vite.
Les roues chauffent un peu.
Le total reste le même.
:::

## Énergie ou puissance ?

La **puissance** dit à quelle vitesse l'énergie passe. Une bouilloire puissante et une petite casserole donnent la même énergie à un litre d'eau. La bouilloire le fait plus vite.

::: facile
L'énergie : combien il en faut.
La puissance : à quelle vitesse elle arrive.
Forte puissance : l'eau bout plus vite.
:::

# Les formules

## Énergie, puissance, durée

$$E = P \times t$$

| Puissance | Durée | Énergie |
|---|---|---|
| watts (W) | secondes (s) | joules (J) |
| kilowatts (kW) | heures (h) | kilowattheures (kWh) |

Un kilowattheure vaut 3 600 000 J. Le détail est dans le cours [énergie, sources et rendement](../technologie-3eme/06-energie-sources-conversions-rendement.md).

## L'énergie cinétique

Un objet de masse $m$, en kilogrammes, qui avance à la vitesse $v$, en **mètres par seconde**, possède l'énergie :

$$E_c = \frac{1}{2} \times m \times v^2$$

Le petit 2 veut dire que l'on multiplie la vitesse par elle-même.

**Ce que cela représente.**

- **Données.** Une cycliste et son vélo pèsent ensemble 60 kg. Elle roule à 5 m/s.
- **Résultat.** $E_c = 0{,}5 \times 60 \times 5 \times 5 = 750$ J.
- **Interprétation.** À 10 m/s, elle aurait 3 000 J : **quatre fois plus**, et non deux.

![Énergie cinétique d'une voiture d'une tonne selon la vitesse : la courbe monte de plus en plus vite](img/joule-vitesse.svg)

**Sur le graphique.**

- **De 50 à 100 km/h.** La vitesse double.
- **Hauteur.** L'énergie passe d'environ 96 à 386 kilojoules.
- **Interprétation.** La courbe n'est pas une droite : l'énergie cinétique n'est pas proportionnelle à la vitesse.

::: demonstration Doubler la vitesse multiplie l'énergie cinétique par quatre

**Données.** Un objet de masse $m$ passe de la vitesse $v$ à la vitesse $2 \times v$.

**On cherche.** Le nombre par lequel son énergie cinétique est multipliée.

**Raisonnement.** Démonstration directe : on remplace la vitesse par son double.

**Étape 1, l'ancienne énergie.** Elle vaut $\frac{1}{2} \times m \times v \times v$.

**Étape 2, la nouvelle.** Elle vaut $\frac{1}{2} \times m \times (2 \times v) \times (2 \times v)$.

**Étape 3, regrouper.** Les deux « 2 » donnent $2 \times 2 = 4$ :

$$\frac{1}{2} \times m \times 4 \times v \times v = 4 \times \left(\frac{1}{2} \times m \times v \times v\right)$$

**Conclusion.** L'énergie, en joules, est multipliée par 4. Si la vitesse triple, elle est multipliée par 9.

**Source.** [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020, « Théorème de l'énergie cinétique »](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf) : la formule de départ.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vitesse<br/>chapitre 2"] --> E["Énergie<br/>ce cours"]
    F["Poids<br/>chapitre 3"] --> E
    E --> C["Circuits électriques<br/>chapitre 5"]
    E --> T["Sources et coût<br/>technologie, chapitre 6"]
```

- **Avant.** La [vitesse](02-mouvement-vitesse-referentiel.md) et le [poids](03-forces-poids-equilibre.md) permettent de calculer une énergie.
- **Après.** Au [chapitre 5](05-circuits-electriques-loi-ohm.md), on calcule la puissance d'un appareil avec sa tension et son intensité.

# Exemple travaillé

**La situation.** Une bouilloire de 2 000 W chauffe un litre d'eau en 3 minutes. L'eau a reçu 335 000 J. Où est passé le reste ? Et combien de temps faudrait-il avec un petit chauffe-eau de voyage de 500 W ?

**Étape 1, convertir la durée.** $3 \times 60 = 180$ s.

**Étape 2, calculer l'énergie prise à la prise.**

$$E = 2\,000 \times 180 = 360\,000 \text{ J}$$

**Étape 3, utiliser la conservation.** $360\,000 - 335\,000 = 25\,000$ J. Ils ont chauffé la bouilloire et l'air, et formé un peu de vapeur.

**Étape 4, la petite puissance.** Si les pertes étaient les mêmes : $360\,000 \div 500 = 720$ s, soit **12 minutes**.

**Étape 5, interpréter.** Quatre fois moins de puissance demande quatre fois plus de temps. En réalité, ce serait plus long encore : l'eau refroidit pendant qu'elle chauffe.

```python run
energy = 2000 * 3 * 60
print("énergie prise :", energy, "J")
print("pertes        :", energy - 335000, "J")
for power in (2000, 1000, 500):
    print(power, "W :", energy // power // 60, "minutes")
```

# Pièges classiques

> **Piège classique** : dire que l'énergie est consommée.
>
> **Copie fautive.** « La voiture a freiné, son énergie a disparu. »
>
> **Diagnostic.** Touchez les freins (avec prudence !) : ils sont brûlants.
>
> **Correction.** L'énergie cinétique est devenue de la **chaleur**.

> **Piège n°2** : croire que l'énergie cinétique double avec la vitesse.
>
> **Copie fautive.** « À 100 km/h, le choc est deux fois plus fort qu'à 50. »
>
> **Diagnostic.** Dans la formule, la vitesse est multipliée par elle-même.
>
> **Correction.** L'énergie est **quatre fois** plus grande.

> **Piège n°3** : garder des km/h dans la formule.
>
> **Copie fautive.** « $E_c = 0{,}5 \times 1\,000 \times 50 \times 50 = 1\,250\,000$ J. »
>
> **Diagnostic.** 50 est en km/h.
>
> **Correction.** 50 km/h font 13,9 m/s. On trouve environ 96 600 J, treize fois moins.

> **Piège n°4** : garder des minutes.
>
> **Copie fautive.** « $2\,000 \times 3 = 6\,000$ J. »
>
> **Diagnostic.** Avec des watts, il faut des **secondes** pour obtenir des joules.
>
> **Correction.** $2\,000 \times 180 = 360\,000$ J.

> **Piège n°5** : confondre forme et source.
>
> **Copie fautive.** « Le pétrole est une forme d'énergie. »
>
> **Diagnostic.** Le pétrole est une matière que l'on trouve dans la nature.
>
> **Correction.** C'est une **source**. Il contient de l'énergie sous forme **chimique**.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle conversion ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque objet, donnez la forme d'énergie reçue et les formes fournies.

1. un panneau solaire qui produit du courant ;
2. un ventilateur ;
3. les jambes d'une cycliste ;
4. une bougie allumée.

**Solution**

1. Lumineuse, vers **électrique** et thermique.
2. Électrique, vers **cinétique** (l'air bouge) et thermique.
3. Chimique (les aliments), vers **cinétique** et thermique : on a chaud en pédalant.
4. Chimique (la cire), vers **lumineuse** et thermique.

De la chaleur apparaît à chaque fois.

## Exercice 2 — Le temps d'un épisode

**Difficulté : 2/5**

**Énoncé.** Un téléviseur de 100 W reste allumé 50 minutes.

1. Convertissez la durée en secondes.
2. Calculez l'énergie en joules.
3. Une batterie de téléphone contient environ 54 000 J. Combien de fois pourrait-on la remplir ?

**Solution**

1. $50 \times 60 = 3\,000$ s.
2. $100 \times 3\,000 = 300\,000$ J.
3. $300\,000 \div 54\,000 \approx 5{,}6$ : plus de **5 fois**.

## Exercice 3 — Trottinette et scooter

**Difficulté : 3/5**

**Énoncé.** Une trottinette et son conducteur pèsent 80 kg. Un scooter et le sien pèsent 200 kg.

1. Calculez l'énergie cinétique de la trottinette à 25 km/h. On arrondira la vitesse à 7 m/s.
2. Même question pour le scooter à 50 km/h, soit environ 14 m/s.
3. Combien de fois la seconde est-elle plus grande ? Combien vient de la vitesse, combien de la masse ?

**Solution**

1. $0{,}5 \times 80 \times 7 \times 7 = 1\,960$ J.
2. $0{,}5 \times 200 \times 14 \times 14 = 19\,600$ J.
3. **10 fois.** La vitesse double : on multiplie par 4. La masse passe de 80 à 200 : on multiplie par 2,5. Et $4 \times 2{,}5 = 10$.

## Exercice 4 — Le skateur

**Difficulté : 3/5**

**Énoncé.** Un skateur part immobile du haut d'une rampe, avec 1 500 J d'énergie de position. Au fond, cette énergie de position vaut 0.

1. Au fond, son énergie cinétique est de 1 350 J. Que sont devenus les autres joules ?
2. De l'autre côté, il perd encore 150 J en frottements. Avec quelle énergie de position s'arrête-t-il ?
3. À 1 500 J, il était à 3 m de haut. L'énergie de position est proportionnelle à la hauteur. Jusqu'où remonte-t-il ?
4. Que faire pour remonter aussi haut qu'au départ ?

**Solution**

1. $1\,500 - 1\,350 = 150$ J sont devenus de la **chaleur**.
2. $1\,350 - 150 = 1\,200$ J.
3. $1\,200 \div 1\,500 \times 3 = 2{,}4$ m.
4. **Donner de l'énergie** : pousser avec les jambes. C'est l'énergie chimique des muscles qui remplace les 300 J perdus.

## Exercice 5 — Le barrage

**Difficulté : 3/5**

**Énoncé.** Dans une centrale, l'eau d'un barrage descend et fait tourner une turbine, puis un alternateur. Pour 1 000 J d'énergie de position de l'eau, la turbine reçoit 950 J, l'alternateur 860 J, et le réseau 830 J.

1. Écrivez la suite des formes d'énergie.
2. Combien de joules sont perdus à chaque étape ?
3. Vérifiez la conservation de l'énergie.
4. Quel est le rendement de la centrale ?

**Solution**

1. Position, puis cinétique (l'eau, puis la turbine), puis **électrique**.
2. $1\,000 - 950 = 50$ J dans les tuyaux, $950 - 860 = 90$ J dans la turbine, $860 - 830 = 30$ J dans l'alternateur.
3. $830 + 50 + 90 + 30 = 1\,000$ J : le compte est bon.
4. $830 \div 1\,000 = 0{,}83$, soit 83 %.

![Sur 1 000 joules au départ, 830 arrivent au réseau ; 50 sont perdus dans les tuyaux, 90 dans la turbine, 30 dans l'alternateur](img/joule-barrage.svg)

**Sur le schéma.**

- **Largeur du ruban vert.** L'énergie qui continue.
- **Flèches rouges.** Ce qui part en chaleur.
- **Interprétation.** Tout ce qui entre doit se retrouver quelque part.

## Exercice 6 — Escalier contre chocolat

**Difficulté : 4/5**

**Énoncé.** Nour pèse 50 kg. Elle monte 3 étages, soit 9 m, en 15 s. L'énergie de position gagnée est son poids multiplié par la hauteur. On prend $g = 9{,}8$ N/kg.

1. Quel est son poids ?
2. Quelle énergie a-t-elle gagnée ?
3. Quelle est sa puissance ?
4. Ses muscles ont un rendement de 25 %. Quelle énergie chimique a-t-elle utilisée ?
5. Une petite barre de chocolat apporte 500 000 J. Combien de fois doit-elle monter ces étages pour l'utiliser ?

**Solution**

1. $50 \times 9{,}8 = 490$ N.
2. $490 \times 9 = 4\,410$ J.
3. $4\,410 \div 15 = 294$ W : autant que trois téléviseurs.
4. $4\,410 \div 0{,}25 = 17\,640$ J. Le reste a servi à la réchauffer.
5. $500\,000 \div 17\,640 \approx 28$ fois ! Mais le corps utilise aussi beaucoup d'énergie au repos, pour respirer et garder sa chaleur.

## Exercice 7 — Pourquoi la vitesse tue (exercice pivot : sécurité routière)

**Difficulté : 5/5**

**Rappel.** Pour passer des km/h aux m/s, on divise par 3,6. Voir [mouvement et vitesse](02-mouvement-vitesse-referentiel.md).

**Énoncé.** Une voiture de 1 000 kg freine avec une force constante de 7 000 N sur route sèche. La distance de freinage est l'énergie cinétique divisée par cette force.

1. Calculez l'énergie cinétique à 50 km/h, puis à 100 km/h.
2. Calculez les deux distances de freinage. Que remarquez-vous ?
3. Sur route mouillée, la force est divisée par deux. Que devient la distance à 50 km/h ?
4. Un choc à 50 km/h équivaut à une chute. L'énergie de position est le poids multiplié par la hauteur. De quelle hauteur ?
5. Une ceinture arrête le corps en 50 cm environ. Un passager de 60 kg roule à 50 km/h. Quelle force la ceinture exerce-t-elle ? Peut-on se retenir avec les bras ?

**Solution**

1. À 50 km/h, $v \approx 13{,}9$ m/s, et l'énergie est d'environ **96 500 J**. À 100 km/h, $v \approx 27{,}8$ m/s, et elle est d'environ **386 000 J**.

2. $96\,500 \div 7\,000 \approx 14$ m et $386\,000 \div 7\,000 \approx 55$ m. La vitesse double, la distance **quadruple**.

3. Elle double : environ **28 m**.

4. Le poids est $1\,000 \times 9{,}8 = 9\,800$ N. $96\,500 \div 9\,800 \approx 9{,}8$ m : c'est une chute du **troisième étage**.

5. Énergie du passager : $0{,}5 \times 60 \times 13{,}9 \times 13{,}9 \approx 5\,800$ J. Force : $5\,800 \div 0{,}5 = 11\,600$ N. C'est le poids d'une masse de plus d'**une tonne** : aucun bras ne peut retenir cela.

![Un choc à 30, 50, 100 et 130 kilomètres par heure équivaut à une chute de 3,5 mètres, 10 mètres, 39 mètres et 67 mètres](img/joule-chute.svg)

**Sur le schéma.**

- **Barres.** La hauteur de chute équivalente.
- **Étages.** On compte 3 m par étage.
- **Interprétation.** À 130 km/h, c'est une chute de plus de 20 étages.

```python run
for kmh in (30, 50, 100, 130):
    speed = kmh / 3.6
    energy = 0.5 * 1000 * speed ** 2
    text = f"{kmh} km/h : {energy / 1000:.0f} kJ, "
    text += f"freinage {energy / 7000:.0f} m, "
    text += f"chute de {energy / 9800:.1f} m"
    print(text.replace(".", ","))
```

**La leçon.** Le corps humain n'a pas changé depuis que les voitures existent. La ceinture, l'airbag et la carrosserie qui se plie servent tous à la même chose : absorber l'énergie sur une plus grande distance.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle forme d'énergie possède un livre en haut d'une étagère ?
2. Un appareil de 60 W fonctionne 10 s. Quelle énergie utilise-t-il ?
3. Une bille de 2 kg roule à 3 m/s. Quelle est son énergie cinétique ?
4. Un moteur reçoit 500 J et en fournit 400 utiles. Où sont les 100 autres ?
5. Cette question vient du chapitre 3. Quel est le poids d'une masse de 5 kg sur la Terre ?

**Solution**

1. **De l'énergie de position.** À revoir : [L'énergie change de costume](#l-energie-change-de-costume).
2. **600 J**, car $60 \times 10 = 600$. À revoir : [Énergie, puissance, durée](#energie-puissance-duree).
3. **9 J**, car $0{,}5 \times 2 \times 3 \times 3 = 9$. À revoir : [L'énergie cinétique](#l-energie-cinetique).
4. **En chaleur**, surtout. À revoir : [Rien ne se perd](#rien-ne-se-perd).
5. **49 N**, car $5 \times 9{,}8 = 49$. À revoir : [forces et poids](03-forces-poids-equilibre.md).

## L'essentiel

- L'énergie change de forme, mais son total reste le même.
- Une partie devient presque toujours de la chaleur.
- La puissance relie l'énergie et la durée :
  - $\boldsymbol{E = P \times t}$
- L'énergie cinétique augmente avec la masse, et surtout avec la vitesse :
  - $\boldsymbol{E_c = \dfrac{1}{2} \times m \times v^2}$
- Vitesse double, énergie et distance de freinage multipliées par quatre.
- Image mentale : le skateur sur sa rampe. Haut et lent, bas et rapide, un peu plus chaud à chaque passage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Nommer une conversion | « quelle forme entre, quelles formes sortent ? » | Exercice 1 |
| Calculer une énergie électrique | watts × secondes | Exercice 2 |
| Calculer une énergie cinétique | vitesse en m/s, multipliée par elle-même | Exercice 3 |
| Trouver des pertes | départ − arrivée | Exercice 4 |
| Vérifier un bilan | tout ce qui sort = tout ce qui entre | Exercice 5 |
| Calculer une distance de freinage | énergie ÷ force | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *L'énergie et ses conversions*, ressource de physique-chimie du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4phchenergiemotond591909pdf-78144.pdf) : formes, conversions et unités.
- [Manon Leconte, *Conservation de l'énergie*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/conserv_energie/conserv_energie_meca.pdf) : énergie cinétique et conservation.

## Vidéos et liens

- [Vidéo — Paul Olivier : énergie cinétique et vitesse](https://youtu.be/zlyIYtWWCkg)
- [Vidéo — Paul Olivier : énergie potentielle de pesanteur](https://youtu.be/jrgvgeOgmt8)
- [Vidéo — Curieux 2 Savoir : conversion d'énergie](https://youtu.be/hBoGcD81Zpk)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
