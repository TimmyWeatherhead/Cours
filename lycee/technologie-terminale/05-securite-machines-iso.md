---
id: Timmy-TEC-TLE-SMAC-001
titre: Sécurité des machines : EN ISO 12100, ISO 13849, niveaux PL
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, sécurité des machines, ISO 12100, ISO 13849, PL, catégorie, MTTFd, DC, CCF, arrêt d'urgence, distance de sécurité]
ordre: 5
resume: Pour rendre une machine sûre, on supprime d'abord le danger, puis on protège, puis on informe. On vérifie ensuite que chaque fonction de sécurité est assez fiable et que la barrière est assez loin. Fil rouge : l'arrêt du convoyeur de la cellule et sa barrière, à 1,41 m.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [systèmes automatisés et sécurité fonctionnelle (tle ch. 2)](02-systemes-automatises-securite.md) · [sécurité des systèmes et durabilité (1re)](../technologie-premiere/10-securite-systemes-durabilite.md) · [développement durable, ACV et sécurité (2de)](../technologie-seconde/10-developpement-durable-acv-securite.md) · **Sert à** : [maintenance prédictive, GMAO, jumeau numérique](08-maintenance-predictive.md) · [industrie 4.0 : IoT, supervision, MES](09-industrie-4-0-iot.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · mouvement d'un système à vitesse constante : distance parcourue, durée et vitesse

> **Au-delà du programme** · L'analyse des risques et les niveaux de performance sont traités dans la spécialité ingénierie, innovation et développement durable, puis après le bac.

**À la fin de ce cours, vous saurez :**

- réduire un risque dans le bon ordre ;
- classer un danger avec un score (exercices 1 et 7) ;
- trouver le niveau de sécurité requis (exercice 6) ;
- calculer une distance de sécurité (exercices 2, 5 et 7) ;
- calculer une durée avant défaillance (exercices 3 et 7) ;
- vérifier qu'une fonction atteint le niveau requis (exercices 4 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'EN ISO 12100 réduit le risque en trois étapes

La norme **EN ISO 12100** réduit le risque dans cet ordre :

1. **supprimer** le danger dès la conception, par exemple ralentir le convoyeur à 0,30 m/s ;
2. **protéger**, par exemple avec une grille autour du robot ;
3. **informer** : consignes, pictogrammes, formation.

On passe à l'étape suivante pour le risque qui reste. Pour classer les dangers, beaucoup d'ateliers utilisent un score. On note la gravité $G$ et la probabilité $V$, chacune de 1 à 5. Le score vaut $R = G \times V$.

Dans ce cours : de 1 à 4, le risque est acceptable ; de 5 à 9, il est à réduire ; à partir de 10, il est inacceptable. Cette grille est un choix de l'atelier : la norme n'impose pas ces nombres.

![Arbre de choix en trois questions : gravité, fréquence, possibilité d'éviter ; huit branches mènent aux niveaux a à e ; en rouge, le convoyeur suit S2, F2, P1 et arrive à d](img/05-arbre-pl.svg)

::: facile
3 étapes pour rendre une machine sûre.
D'abord supprimer le danger à la source.
Ensuite protéger avec un protecteur.
Enfin informer l'opérateur.
Le niveau de performance (PL) va de a (bas) à e (haut).
:::

## L'ISO 13849-1 cote la fiabilité des fonctions de sécurité

Une **fonction de sécurité** arrête la machine quand une personne est en danger, par exemple quand une barrière est franchie. Elle doit atteindre un **PLr** (niveau de performance requis), noté de a à e. L'analyse du risque donne ce niveau.

Le **PL** (niveau de performance) réellement atteint dépend de quatre éléments :

- la **catégorie** (B, 1, 2, 3 ou 4) : un seul circuit ou deux, avec ou sans test ;
- le **MTTFd** (temps moyen avant une défaillance dangereuse) ;
- la **DC** (couverture du diagnostic) : la part des pannes dangereuses que le circuit détecte ;
- le **CCF** (défaillances de cause commune) : une seule cause ne doit pas couper les deux circuits. Il faut 65 points au moins.

L'arrêt d'urgence est une mesure **complémentaire** : il s'ajoute aux protections, il ne les remplace pas.

![Tableau des catégories : B mène au plus à b, 1 à c, 2 à d, 3 à d avec la méthode simplifiée, 4 à e ; la cellule, en catégorie 3, atteint d](img/05-categorie-13849.svg)

::: facile
Une fonction de sécurité peut tomber en panne.
On lui donne une note, de a à e.
La note e est la plus sûre.
Plus le danger est grave, plus la note doit être haute.
Deux circuits valent mieux qu'un seul.
:::

## La distance de sécurité place le protecteur assez loin

La norme **ISO 13855** place une barrière immatérielle à une distance $S$. Une personne qui la franchit ne doit pas atteindre la zone dangereuse avant l'arrêt complet :

$$S = K \times T + C$$

où $K = 1{,}6\,\text{m/s}$ est la vitesse d'une personne qui marche. $T$ est le temps d'arrêt total : réponse du circuit, puis freinage. $C$ est la longueur dont la main peut entrer avant d'être détectée. Pour une main seule et une distance courte, la norme prend 2 m/s.

::: facile
Le protecteur est placé assez loin.
La personne met un certain temps à arriver.
La machine doit être arrêtée avant.
La distance S dépend du temps d'arrêt T.
:::

> **À retenir** : on supprime le danger, on protège, puis on informe. On vérifie ensuite que le niveau PL atteint le niveau requis PLr. On place enfin la barrière à la distance S = K × T + C.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Score de risque | $R$ | $R = G \times V$ | sans unité (1-25) |
| MTTFd d'un canal | $MTTF_d$ | $MTTF_d = \dfrac{1}{\lambda_d}$ | h |
| Couverture diagnostique | $DC$ | $DC = \dfrac{\lambda_{dd}}{\lambda_d} \times 100$ | % |
| CCF | — | score ≥ 65 exigé | points |
| Distance de sécurité | $S$ | $S = K \, T + C$ | m |

## Le MTTFd mesure la durée de vie dangereuse d'un composant

Chaque composant a un taux de défaillance dangereuse $\lambda_d$ (en h⁻¹). S'il ne change pas avec l'âge, le **temps moyen avant défaillance dangereuse** vaut, pour un circuit appelé canal :

$$MTTF_d = \frac{1}{\lambda_d}$$

La norme range ce temps en trois classes : **faible** de 3 à 10 ans, **moyen** de 10 à 30 ans, **élevé** de 30 à 100 ans. Au-delà de 100 ans, on compte 100 ans, sauf en catégorie 4. Avec deux canaux identiques, on garde la valeur d'un seul canal.

**Ce que cela représente.**

- **Données.** Relais de sécurité : $\lambda_d = 2 \times 10^{-6}\,\text{h}^{-1}$ par canal, catégorie 3 (deux canaux).
- **Résultat.** $MTTF_d = \dfrac{1}{2 \times 10^{-6}} = 500\,000\,\text{h}$, soit $\dfrac{500\,000}{8\,760} \approx 57$ ans : classe **élevée** ✓.
- **Interprétation.** C'est une moyenne sur un grand nombre de composants : l'un d'eux peut tomber en panne bien plus tôt. Un an compte 8 760 h.

::: demonstration MTTFd du relais de sécurité
**Données.** $\lambda_d = 2 \times 10^{-6}\,\text{h}^{-1}$ par canal ; catégorie 3 (architecture à deux canaux).

**On cherche.** $MTTF_d$ et son classement.

**Raisonnement.** Démonstration directe : avec un taux constant $\lambda_d$, un canal tombe en panne en moyenne après $1/\lambda_d$ heures. Les deux canaux sont identiques : on garde la valeur d'un canal.
**Étape 1, formule.** $MTTF_d = 1/\lambda_d$.
**Étape 2, application.** $MTTF_d = 1/(2 \times 10^{-6}) = 500\,000\,\text{h}$.
**Étape 3, conversion en années.** $500\,000/8\,760 \approx 57$ ans.
**Étape 4, classement.** 57 ans est entre 30 et 100 ans : classe **élevée** ✓.
:::: calcul MTTFd du relais de sécurité
- [4] lambda_d = 2 x 10^-6 h^-1 par canal.
- [4] MTTFd = 1 / lambda_d = 1 / (2 x 10^-6).
- [3] MTTFd = 500 000 h.
- [2] Conversion : 500 000 / 8 760 = 57 ans.
- [1] MTTFd = 57 ans environ, classe élevée.
::::

**Conclusion.** $MTTF_d = 500\,000\,\text{h} \approx 57$ ans, classe **élevée**. Analyse d'unités : l'inverse d'un h⁻¹ est une durée en h ✓.

**Source.** [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf)
:::

## La distance de sécurité place le protecteur

Avec la vitesse d'approche $K = 1{,}6\,\text{m/s}$, le temps d'arrêt total $T$ et l'intrusion $C$ :

$$S = K \times T + C$$

**Ce que cela représente.**

- **Données.** Convoyeur de la cellule : réponse du relais $T_{réponse} = 0{,}020\,\text{s}$, freinage $t_f = 0{,}8\,\text{s}$, donc $T = 0{,}82\,\text{s}$ ; barrière immatérielle avec $C = 0{,}10\,\text{m}$.
- **Résultat.** $S = 1{,}6 \times 0{,}82 + 0{,}10 = 1{,}312 + 0{,}10 = 1{,}412\,\text{m} \approx 1{,}41\,\text{m}$.
- **Interprétation.** La barrière doit être à 1,41 m au moins de la zone dangereuse. En 0,82 s, une personne qui marche avance de 1,31 m : le convoyeur s'arrête avant qu'elle arrive.

## Le score de risque classe chaque danger

$$R = G \times V$$

**Ce que cela représente.**

- **Données.** Danger « happement par le convoyeur en mouvement » : gravité $G = 4$ (blessure grave), probabilité $V = 2$ (happement peu probable à cette vitesse).
- **Résultat.** $R = 4 \times 2 = 8$ : risque à réduire. On ajoute une barrière et un arrêt d'urgence.
- **Interprétation.** Avec $V = 4$, $R = 16$ : le risque serait inacceptable, et il faudrait revoir la conception.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $R = G \times V$ | score de risque (1-25) | 8 pour le convoyeur |
| $MTTF_d$ | temps moyen avant défaillance dangereuse | 500 000 h (élevé) |
| $\lambda_d$ | taux de défaillance dangereuse | 2 × 10⁻⁶ h⁻¹ |
| $DC$ | part des pannes dangereuses détectées (%) | 95 % (moyenne) |
| $CCF$ | points contre les causes communes | 70 ≥ 65 ✓ |
| $S = K T + C$ | distance de sécurité (m) | 1,41 m |

## Le regard du Système international

Les grandeurs de la sécurité s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : newton $1\text{N} = 1\text{kg·m·s}^{-2}$, joule $1\text{J} = 1\text{N·m}$, watt $1\text{W} = 1\text{J/s}$. La milliseconde se convertit **avant** le calcul.

**Le temps d'arrêt total du convoyeur, en secondes.** Réponse du relais : $T_{réponse} = 20\,\text{ms} = 0{,}020\,\text{s}$ ($1\text{ ms} = 10^{-3}\,\text{s}$) ; freinage $t_f = 0{,}8\,\text{s}$ ; total $T = 0{,}820\,\text{s}$. La distance de sécurité :

$$S = K \times T + C = 1{,}6\,\text{m/s} \times 0{,}820\,\text{s} + 0{,}10\,\text{m} = 1{,}312 + 0{,}10 = 1{,}412\,\text{m}$$

**L'énergie cinétique du carton, en joules.** $m = 12\,\text{kg}$, $v = 0{,}30\,\text{m/s}$ :

$$E_c = \frac{1}{2} \times 12 \times 0{,}30^{2} = 0{,}54\,\text{J}$$

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $R = G \times V$ | scores sans unité | sans unité ✓ |
| $MTTF_d = 1/\lambda_d$ | $\lambda_d$ en h⁻¹ | h ✓ |
| $DC = \lambda_{dd}/\lambda_d \times 100$ | deux taux en h⁻¹ | % ✓ |
| $S = K T + C$ | $K$ en m/s, $T$ en s, $C$ en m | m/s × s + m = m ✓ |
| $E_c = \frac{1}{2} m v^{2}$ | $m$ en kg, $v$ en m/s | kg·m²/s² = J ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (ms → s), puis calculer en unités SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Tle ch. 2 : Grafcet,<br/>arrêt d'urgence cat. 0 ou 1"] --> B["Tle ch. 5 : ISO 12100,<br/>ISO 13849, PL a-e"]
    B --> C["Maintenance prédictive<br/>GMAO (ch. 8)"]
    B --> D["Industrie 4.0<br/>cybersécurité (ch. 9)"]
    E["2de : sécurité des<br/>systèmes (ch. 10)"] --> B
```

Le [chapitre 2](02-systemes-automatises-securite.md) posait les fonctions de sécurité de la cellule (arrêt d'urgence, protecteurs). Ce chapitre les **chiffre** : score du risque, niveau requis, fiabilité du circuit, puis distance de la barrière. La maintenance de ces dispositifs de sécurité est suivie au [chapitre 8](08-maintenance-predictive.md).

# Exemple travaillé

**À quelle distance placer la barrière du convoyeur, et sa fonction d'arrêt est-elle assez sûre ?** Quand on franchit la barrière, le relais répond en 20 ms et le convoyeur freine en 0,8 s. Le danger de happement a pour gravité $G = 4$ et pour probabilité $V = 2$.

La fonction d'arrêt est en catégorie 3, avec $\lambda_d = 2 \times 10^{-6}\,\text{h}^{-1}$ par canal, $DC = 95\,\%$ et $CCF = 70$. Calculer $S$ et le PL atteint.

**Étape 1, le temps d'arrêt total.**

$$T = T_{réponse} + t_f = 0{,}020 + 0{,}8 = 0{,}820\,\text{s}$$

**Étape 2, la distance de sécurité.**

$$S = K \times T + C = 1{,}6 \times 0{,}820 + 0{,}10 = 1{,}412\,\text{m} \approx 1{,}41\,\text{m}$$

**Étape 3, le PLr exigé.** Le score vaut $R = 4 \times 2 = 8$ : risque à réduire. La blessure serait grave (S2), des opérateurs passent souvent (F2), et le tapis lent laisse le temps de s'écarter (P1). L'arbre donne **PLr = d**.

**Étape 4, le PL atteint.** $MTTF_d = 1/(2 \times 10^{-6}) = 500\,000\,\text{h} \approx 57$ ans : élevé. $DC = 95\,\%$ : moyenne, car entre 90 et 99 %. $CCF = 70 \geq 65$ ✓. En catégorie 3, le tableau de la norme donne **PL = d** : le niveau requis est atteint ✓.

**Étape 5, vérifier.** À 1,6 m/s, il faut $1{,}41/1{,}6 = 0{,}88\,\text{s}$ pour parcourir 1,41 m. Le convoyeur s'arrête en 0,82 s, donc avant ✓.

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T = 0.020 + 0.8
S = 1.6 * T + 0.10
mttfd_h = 1 / 2e-6
print("T =", fr(T, 3), "s ; S =", fr(S, 3), "m")
print("MTTFd =", fr(mttfd_h, 0), "h =", fr(mttfd_h / 8760, 1), "ans")
```

![Une personne marche à 1,6 m/s vers un convoyeur ; la barrière est à 1,41 m de la zone dangereuse, soit 1,6 × 0,82 + 0,10](img/05-pivot-pl.svg)

**Sur le schéma.**

- **Lecture.** La cote de 1,41 m va de la barrière à la zone dangereuse. Le calcul est écrit sous le dessin.
- **Interprétation.** Le tapis s'arrête en 0,82 s, pendant que la personne avance encore. Plus la machine freine lentement, plus la barrière doit être loin.

# Pièges classiques

> **Piège classique** : oublier le temps de réponse. Avec le seul freinage (0,8 s), on trouve 1,38 m au lieu de 1,41 m. L'erreur grandit si les capteurs et les relais sont lents. **Détection** : $T$ contient toujours la réponse du circuit et le freinage.

> **Piège n°2** : confondre catégorie et PL. La catégorie décrit l'**architecture** (B à 4) ; le PL (a à e) est le **niveau atteint**, qui dépend aussi de MTTFd, DC et CCF. Deux canaux coupés par la même cause (CCF = 40) ne donnent pas le niveau e. **Détection** : vérifier les quatre éléments, pas seulement la catégorie.

> **Piège n°3** : choisir le PLr au hasard. Trop haut, il coûte cher ; trop bas, il est dangereux. Il se lit sur l'arbre, à partir de S, F et P. **Détection** : documenter S, F, P dans le dossier de sécurité de la machine.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Score de risque

**Difficulté : 1/5**

Un danger a gravité $G = 3$ et probabilité $V = 2$. Calculer le score $R$ et classer le risque.

**Solution**

$$R = 3 \times 2 = 6$$

6 est entre 5 et 9 : le **risque est à réduire**.

```python run
R = 3 * 2
print("R = 3 x 2 =", R, "→ 5-9 : risque a reduire")
```

::: demonstration
**Données.** $G = 3$, $V = 2$.

**On cherche.** $R$.

**Raisonnement.** Démonstration directe : $R = G \times V$.

**Conclusion.** $R = 6$ : à réduire. Analyse d'unités : sans unité ✓.
:::

## Exercice 2 — Distance de sécurité simple

**Difficulté : 2/5**

$K = 1{,}6\,\text{m/s}$, $T = 0{,}5\,\text{s}$, $C = 0$. Calculer $S$.

**Solution**

$$S = 1{,}6 \times 0{,}5 + 0 = 0{,}80\,\text{m}$$

```python run
print("S = 1,6 x 0,5 =", 1.6 * 0.5, "m")
```

::: demonstration
**Données.** $K = 1{,}6\,\text{m/s}$, $T = 0{,}5\,\text{s}$, $C = 0$.

**On cherche.** $S$.

**Raisonnement.** Démonstration directe : $S = K T + C$.

**Conclusion.** $S = 0{,}80\,\text{m}$. Analyse d'unités : m/s × s = m ✓.
:::

## Exercice 3 — MTTFd voie simple

**Difficulté : 3/5**

Un composant a $\lambda_d = 1 \times 10^{-5}\,\text{h}^{-1}$ dans un circuit à un seul canal (catégorie B). Calculer $MTTF_d$ en heures et en années.

**Solution**

$$MTTF_d = \frac{1}{1 \times 10^{-5}} = 100\,000\,\text{h} \approx \frac{100\,000}{8\,760} = 11{,}4\,\text{ans}$$

(8 760 h = 1 an de 365 jours). Classe **moyenne**, car entre 10 et 30 ans. En catégorie B, le niveau atteint est alors b.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = round(1 / 1e-5)
print("MTTFd = 1 / 1e-5 =", fr(m, 0), "h =", fr(m / 8760, 1),
      "ans → classe moyenne")
```

::: demonstration
**Données.** $\lambda_d = 10^{-5}\,\text{h}^{-1}$, un seul canal.

**On cherche.** $MTTF_d$.

**Raisonnement.** Démonstration directe : $MTTF_d = 1/\lambda_d$.

**Conclusion.** $MTTF_d = 100\,000\,\text{h} \approx 11{,}4$ ans. Analyse d'unités : h ✓.
:::

## Exercice 4 — CCF et DC

**Difficulté : 3/5**

Une fonction de sécurité a $DC = 95\,\%$ et $CCF = 70$. Son MTTFd est élevé et elle est en catégorie 3. Dans quelle classe se trouve la DC ? Quel PL atteint-elle ?

**Solution**

$DC = 95\,\%$ est entre 90 et 99 % : classe **moyenne**. $CCF = 70 \geq 65$ ✓. Avec un MTTFd élevé, la catégorie 3 atteint **PL d**.

```python run
dc, ccf = 95, 70
print("DC moyenne :", 90 <= dc < 99, "; CCF suffisant :", ccf >= 65)
```

::: demonstration
**Données.** $DC = 95\,\%$, $CCF = 70$.

**On cherche.** La classe de la DC et le PL.

**Raisonnement.** Démonstration directe : la DC est nulle sous 60 %, faible de 60 à 90 %, moyenne de 90 à 99 %, élevée ensuite. Le seuil du CCF est 65.

**Conclusion.** DC moyenne, CCF suffisant : PL d. Analyse d'unités : % ✓.
:::

## Exercice 5 — Distance de sécurité avec temps de réponse

**Difficulté : 4/5**

Machine avec un temps de réponse $T_{réponse} = 30\,\text{ms}$, freinage $t_f = 1{,}0\,\text{s}$, $C = 0{,}20\,\text{m}$, $K = 1{,}6\,\text{m/s}$. Calculer $T$ puis $S$.

**Solution**

$$T = 0{,}030 + 1{,}0 = 1{,}030\,\text{s} \; ; \; S = 1{,}6 \times 1{,}030 + 0{,}20 = 1{,}648 + 0{,}20 = 1{,}848\,\text{m} \approx 1{,}85\,\text{m}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = 30 / 1000 + 1.0
print("T =", fr(T, 3), "s ; S = 1,6 x T + 0,20 =", fr(1.6 * T + 0.20, 3), "m")
```

::: demonstration
**Données.** $T_{réponse} = 0{,}030\,\text{s}$, $t_f = 1{,}0\,\text{s}$, $C = 0{,}20\,\text{m}$, $K = 1{,}6\,\text{m/s}$.

**On cherche.** $S$.

**Raisonnement.** Démonstration directe : $T = T_{réponse} + t_f$ ; $S = K T + C$.

**Conclusion.** $T = 1{,}030\,\text{s}$ ; $S = 1{,}848\,\text{m}$. Analyse d'unités : m ✓.
:::

## Exercice 6 — PLr par l'arbre S-F-P

**Difficulté : 4/5**

Pour un danger « chute d'objet depuis le robot » : gravité S2 (blessure grave), exposition F1 (rare, zone peu fréquentée), évitement P2 (presque impossible d'éviter). Quel PLr donne l'arbre du cours ?

**Solution**

On suit S2, puis F1, puis P2 : **PLr = d**. La fonction qui détecte une personne sous le robot devra atteindre au moins le niveau d.

```python run
levels = {"S2F1P1": "c", "S2F1P2": "d", "S2F2P1": "d", "S2F2P2": "e"}
print("S2, F1, P2 → PLr =", levels["S2F1P2"])
```

::: demonstration
**Données.** S2, F1, P2.

**On cherche.** PLr.

**Raisonnement.** Raisonnement par disjonction de cas : la gravité S2 mène à la moitié basse de l'arbre ; F1 laisse c ou d ; P2 choisit d.

**Conclusion.** PLr = d. Analyse d'unités : sans unité ✓.
:::

## Exercice 7 — Dossier sécurité complet du convoyeur (exercice pivot : ISO 12100 et ISO 13849)

**Difficulté : 5/5**

On finalise le dossier de sécurité du convoyeur de la cellule (0,30 m/s). Danger de happement : $G = 4$, $V = 2$, et S2, F2, P1. Arrêt : réponse du relais 20 ms, freinage 0,8 s. Fonction d'arrêt : catégorie 3, $\lambda_d = 2 \times 10^{-6}\,\text{h}^{-1}$ par canal, $DC = 95\,\%$, $CCF = 70$. Barrière immatérielle : $C = 0{,}10\,\text{m}$, $K = 1{,}6\,\text{m/s}$.

![Une personne marche à 1,6 m/s vers un convoyeur ; la barrière est à 1,41 m de la zone dangereuse, soit 1,6 × 0,82 + 0,10](img/05-pivot-pl.svg)

1. Calculer le score de risque $R$ et dire quelles mesures prendre.
2. Calculer $T$ et la distance de sécurité $S$ de la barrière.
3. Calculer $MTTF_d$ et vérifier que la fonction d'arrêt atteint PL = d = PLr. Conclure.

**Rappel.** La distance de sécurité vaut $S = K T + C$ avec $T$ = temps d'arrêt total (réponse et freinage) ([systèmes automatisés et sécurité fonctionnelle](02-systemes-automatises-securite.md)). Le PL se lit par catégorie + MTTFd + DC + CCF ([sécurité des machines : ISO 12100, ISO 13849](05-securite-machines-iso.md), section « Les formules »).

**Solution**

1. **Analyse de risque.** $R = 4 \times 2 = 8$ : à réduire. La vitesse est déjà limitée à 0,30 m/s. On ajoute donc une barrière et un arrêt d'urgence, puis des consignes.

2. **Distance de sécurité.**

   $$T = 0{,}020 + 0{,}8 = 0{,}820\,\text{s} \; ; \; S = 1{,}6 \times 0{,}820 + 0{,}10 = 1{,}412\,\text{m} \approx 1{,}41\,\text{m}$$

3. **PL atteint.**

   $$MTTF_d = \frac{1}{2 \times 10^{-6}} = 500\,000\,\text{h} \approx 57\,\text{ans}$$

   Le MTTFd est élevé, la DC moyenne et le CCF suffisant : en catégorie 3, **PL = d = PLr** ✓.

   **Conclusion** : la barrière se place à 1,41 m et la fonction d'arrêt est assez sûre. Il reste à essayer régulièrement la barrière et l'arrêt d'urgence.

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

R = 4 * 2
T = 0.020 + 0.8
S = 1.6 * T + 0.10
mttfd = 1 / 2e-6
print("R =", R, "; T =", fr(T, 3), "s ; S =", fr(S, 3), "m")
print("MTTFd =", fr(mttfd, 0), "h =", fr(mttfd / 8760, 1), "ans")
```

::: demonstration
**Données.** $G = 4$, $V = 2$ ; $T_{réponse} = 0{,}020\,\text{s}$, $t_f = 0{,}8\,\text{s}$ ; cat. 3, $\lambda_d = 2 \times 10^{-6}\,\text{h}^{-1}$, $DC = 95\,\%$, $CCF = 70$ ; $K = 1{,}6\,\text{m/s}$, $C = 0{,}10\,\text{m}$.

**On cherche.** $R$, $S$, $MTTF_d$ et le PL atteint.

**Raisonnement.** Démonstration directe : score du risque, distance de sécurité, puis niveau de performance.
**Étape 1, risque.** $R = 8$ : barrière et arrêt d'urgence.
**Étape 2, distance.** $T = 0{,}820\,\text{s}$ ; $S = 1{,}412\,\text{m}$.
**Étape 3, PL.** $MTTF_d = 500\,000\,\text{h}$ (élevé), DC moyenne, CCF 70 : PL = d = PLr.

**Conclusion.** Barrière à 1,41 m, niveau d atteint. Analyse d'unités : m, h, % ✓.

**Source.** [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Dans quel ordre réduit-on un risque ?
2. Que désigne le PLr ?
3. Que contient le temps d'arrêt total ?
4. Quelle distance pour 0,5 s d'arrêt, à 1,6 m/s, sans intrusion ?
5. Quel est le meilleur niveau possible en catégorie 1 ?

**Solution**

1. Supprimer le danger, protéger, puis informer. À revoir : [L'EN ISO 12100 réduit le risque en trois étapes](#l-en-iso-12100-reduit-le-risque-en-trois-etapes).
2. Le niveau de performance requis par l'analyse du risque. À revoir : [L'ISO 13849-1 cote la fiabilité des fonctions de sécurité](#l-iso-13849-1-cote-la-fiabilite-des-fonctions-de-securite).
3. Le temps de réponse du circuit de sécurité et le temps de freinage. À revoir : [La distance de sécurité place le protecteur assez loin](#la-distance-de-securite-place-le-protecteur-assez-loin).
4. $1{,}6 \times 0{,}5 = 0{,}80\,\text{m}$. À revoir : [La distance de sécurité place le protecteur assez loin](#la-distance-de-securite-place-le-protecteur-assez-loin).
5. Le niveau c, car il n'y a qu'un seul circuit, sans test. À revoir : [L'ISO 13849-1 cote la fiabilité des fonctions de sécurité](#l-iso-13849-1-cote-la-fiabilite-des-fonctions-de-securite).

## L'essentiel

- **EN ISO 12100** : réduire le risque en 3 étapes : supprimer le danger, protéger, informer.
- **ISO 13849-1** : chaque fonction de sécurité atteint un **PL** (a à e) selon sa **catégorie** (B à 4), son **MTTFd**, sa **DC** et le **CCF** :
  - $\boldsymbol{MTTF_d = \dfrac{1}{\lambda_d}}$ pour un canal
  - $\boldsymbol{DC = \dfrac{\lambda_{dd}}{\lambda_d} \times 100}$ ; $\boldsymbol{CCF \geq 65}$
- **EN ISO 13850** : l'arrêt d'urgence, de catégorie 0 ou 1, s'ajoute aux protections. On l'essaie régulièrement.
- **ISO 13855** : la barrière se place à :
  - $\boldsymbol{S = K \times T + C}$ avec $T$ = temps d'arrêt **total** (réponse et freinage).
- Image mentale : l'arbre S-F-P qui donne le PLr, et la cote S tracée entre le protecteur et la zone dangereuse.
- En GMP : le dossier de sécurité garde la trace de chaque choix et de chaque calcul.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Coter un danger | $R = G \times V$ (1-25) | Ex. 1, 7 |
| Choisir les mesures | ISO 12100 : supprimer, protéger, informer | Exemple, ex. 7 |
| Placer un protecteur | $S = K T + C$ | Ex. 2, 5, 7 |
| Calculer le MTTFd | $1/\lambda_d$ | Ex. 3, 7 |
| Valider une fonction de sécurité | catégorie, MTTFd, DC, CCF, puis PL ≥ PLr | Ex. 4, 6, 7 |

# Ressources et liens

## Sources du cours

- [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf) : les catégories, le MTTFd, la DC et le graphe des niveaux requis.
- [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122) : les distances de sécurité et les protecteurs.
- [INRS, *Acquisition d'une machine : ce qu'il faut retenir*](https://www.inrs.fr/risques/acquisition-machine/ce-qu-il-faut-retenir.html) : la prévention des risques des machines.
- [ISO, *ISO 12100:2010, Sécurité des machines : appréciation et réduction du risque*](https://www.iso.org/standard/51528.html) : les trois étapes de réduction du risque.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Kinetic Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/ke.html) : l'énergie cinétique.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Systèmes automatisés et sécurité fonctionnelle (tle ch. 2)](02-systemes-automatises-securite.md) · [Sécurité des systèmes (1re)](../technologie-premiere/10-securite-systemes-durabilite.md)
- [Cours — ISO 12100, ISO 13849, PL, MTTFd, DC, CCF (recherche YouTube)](https://www.youtube.com/results?search_query=ISO+13849+niveau+PL+MTTFd+DC+CCF+cours+s%C3%A9curit%C3%A9+machine)
