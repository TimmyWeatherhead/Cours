---
id: Timmy-PHY-THE-ITHE-001
titre: Incertitude thermique de mesure
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, dilatation, incertitude, loi rectangulaire, budget d'incertitude, conformité, température de référence]
metiers: [Qualité, Qualité fournisseurs]
ordre: 3
resume: Une pièce chaude est un peu plus grande qu'une pièce à 20 °C, la température à laquelle les cotes sont définies. Ce cours apprend à corriger cet écart quand on compare une pièce à un étalon, puis à chiffrer le doute qui reste sur la température. On s'en sert pour choisir un étalon, décider s'il faut attendre, et accepter ou refuser une pièce.
---

> **Fil rouge 6 (thermique)** · **Vient de** : [dilatation thermique](dilatation-thermique.md) (Tle) et [chaleur et transferts](chaleur-transferts.md) (BUT) · outil mathématique : [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md) · **Sert à** : la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) du fil 7 de mathématiques

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R2.08 « Métrologie » (mots-clés « incertitude de mesure » et « conformité »), vue en 1re année, et R3.07 « Métrologie » (« Création d'un protocole de mesure »), vue en 2e année ; l'effet de la température n'y est pas nommé, ce cours le présente en plus

**À la fin de ce cours, vous saurez :**

- corriger une lecture faite hors de 20 °C (exercices 1 et 6) ;
- transformer un doute sur la température en incertitude-type (exercices 1 et 2) ;
- choisir un étalon et trouver la source qui domine un budget (exercices 2 et 4) ;
- décider s'il faut attendre ou corriger (exercices 3 et 5) ;
- accepter ou refuser une pièce mesurée dans l'atelier (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Une pièce sort de la machine, encore tiède. On la mesure : elle est bonne. Une heure plus tard, elle est trop petite. Personne n'y a touché : elle a seulement refroidi.

**Place dans les programmes.** Au lycée général (programmes de 2019), trois étapes préparent ce cours :

- **Seconde.** L'incertitude-type s'évalue par une série de mesures (type A).
- **Première.** Elle s'évalue aussi autrement, sans série de mesures (type B).
- **Terminale.** On compose des incertitudes-types à l'aide d'une formule fournie. On étudie aussi la loi de Newton du refroidissement, qui sert à l'exercice 3.

La dilatation thermique, la loi rectangulaire, l'incertitude élargie et la décision de conformité n'y sont pas. Ce cours de 2e année de BUT les présente.

## Une cote se définit à 20 °C

<!-- zone-niveau cote-a-20-degres : Terminale → BAC+2 -->
::: niveau Terminale
Un **dessin de définition** est le plan d'une pièce à fabriquer. Chaque **cote** y donne une dimension, par exemple le diamètre d'un arbre. Ces cotes sont données pour une pièce à **20 °C**, la température de référence de la norme ISO 1.

Il faut préciser la température, car un solide qui chauffe s'allonge un peu : c'est la **dilatation thermique**. L'allongement vaut $\Delta L = \alpha \, L \, \Delta\theta$ : $L$ est la longueur, $\Delta\theta$ l'écart de température et $\alpha$ un coefficient propre au matériau.

Pour l'acier, $\alpha = 12 \times 10^{-6}$ par °C. Une barre d'acier de 1 m s'allonge donc de 12 µm par degré. Un micromètre (1 µm) est un millième de millimètre.

Un arbre en acier mesure 50 mm à 20 °C. À 23 °C, il est plus long de $12 \times 10^{-6} \times 50\,000 \times 3 = 1{,}8$ µm. C'est peu, mais la tolérance d'un tel arbre peut ne faire que 16 µm.

Dans un atelier, la pièce et l'instrument sont rarement à 20 °C. Il en va de même de l'**étalon**, la pièce de référence qui sert à régler l'instrument. La température devient une **source d'erreur**. Le cours [dilatation thermique](dilatation-thermique.md) détaille la loi utilisée ici.
:::

::: niveau BAC+1
Le cours [dilatation thermique](dilatation-thermique.md) a établi la loi $\Delta L = \alpha \, L \, \Delta\theta$. Les cotes d'un dessin de définition sont données à **20 °C**, la température de référence de la norme ISO 1. Une cote décrit donc la pièce à 20 °C, et non dans l'état où on la mesure.

Un arbre en acier, $\alpha = 12 \times 10^{-6}$ par °C, mesure 50 mm à 20 °C. À 23 °C, il est plus long de $12 \times 10^{-6} \times 50\,000 \times 3 = 1{,}8$ µm.

Le cours [chaleur et transferts](chaleur-transferts.md) a montré qu'une pièce prend la température de l'air avec retard, selon une constante de temps $\tau = m \, c / (h \, S)$. Dans l'exercice 3, une pièce de 20 kg met ≈ 61 min à perdre ≈ 63 % de son écart.

La pièce, l'étalon et l'instrument sont donc rarement à 20 °C : la température est une **source d'erreur** à traiter comme les autres.
:::

::: niveau BAC+2
Les cotes d'un dessin de définition sont données à **20 °C**, la température de référence de la norme ISO 1. Un arbre en acier de 50 mm est plus long de 1,8 µm à 23 °C.

Dans un atelier, la pièce, l'étalon et l'instrument sont rarement à 20 °C. La température devient une **source d'erreur** à traiter comme les autres.
:::

::: facile
Une cote est donnée pour une pièce à 20 °C.
Une pièce plus chaude est un peu plus longue.
L'écart est très petit, de l'ordre du micromètre.
Il compte quand la tolérance est serrée.
:::

## Ce qui compte : la différence entre pièce et étalon

<!-- zone-niveau difference-piece-etalon : Terminale → BAC+2 -->
::: niveau Terminale
À l'atelier, on mesure souvent par **comparaison**. Un **comparateur** est un instrument qui lit un très petit écart de longueur. On le règle d'abord sur un étalon de 50 mm : il affiche 0. On met ensuite la pièce à la place de l'étalon : il affiche leur écart.

Par exemple, − 22,5 µm veut dire que la pièce est un peu plus petite que l'étalon.

Si la pièce et l'étalon sont du même matériau et à la même température, ils s'allongent de la même quantité : l'écart lu ne change pas. Avec deux matériaux, il change. Prenons 50 mm à 23 °C, soit 3 °C au-dessus de 20 °C :

- une pièce en acier s'allonge de $12 \times 10^{-6} \times 50\,000 \times 3 = 1{,}8$ µm ;
- un étalon en carbure, un matériau très dur, s'allonge de $5 \times 10^{-6} \times 50\,000 \times 3 = 0{,}75$ µm.

La pièce paraît donc trop grande de $1{,}8 - 0{,}75 = 1{,}05$ µm. Tout se joue sur deux différences :

- **Les matériaux.** On note $\Delta\alpha = \alpha_p - \alpha_e$ la différence des coefficients de dilatation de la pièce et de l'étalon. Ici, elle vaut $7 \times 10^{-6}$ par °C.
- **Les températures.** On note $\delta$ (« delta ») l'écart de température entre la pièce et l'étalon. Si l'étalon est plus froid de 0,5 °C, l'écart lu grandit encore d'environ 0,13 µm.
:::

::: niveau BAC+1
On mesure souvent par **comparaison** : le comparateur est réglé à zéro sur un étalon de 50 mm, puis on lit l'écart de la pièce. Si la pièce et l'étalon sont du même matériau et à la même température, ils s'allongent autant : leur écart reste juste.

Sinon, l'écart change. À 23 °C, une pièce en acier s'allonge de 1,8 µm et un étalon en carbure de 0,75 µm : la pièce paraît trop grande de 1,05 µm. Tout se joue sur deux différences :

- **Les matériaux.** On note $\Delta\alpha = \alpha_p - \alpha_e$ la différence des **coefficients de dilatation** de la pièce et de l'étalon. Pour l'acier et le carbure, elle vaut $7 \times 10^{-6}$ par °C.
- **Les températures.** On note $\delta$ l'écart de **température** entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude.
:::

::: niveau BAC+2
On mesure souvent par **comparaison** : l'instrument est réglé sur un étalon, puis on lit l'écart de la pièce. Si la pièce et l'étalon sont du même matériau et à la même température, ils grandissent ensemble et leur écart reste juste. Tout se joue sur deux différences :

- la différence de **coefficient de dilatation** $\Delta\alpha$, entre une pièce en acier et un étalon en carbure par exemple ;
- la différence de **température** $\delta$ entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude.
:::

![Comparaison d'une pièce et d'un étalon chauffés ensemble : de même matériau, ils grandissent de la même quantité et leur écart ne change pas ; une pièce en acier, α = 12 × 10⁻⁶, grandit plus qu'un étalon en carbure, α = 5 × 10⁻⁶ : leur écart change ; dessin exagéré](img/inc-comparaison.svg)

```mermaid
flowchart TB
    T["Température<br/>de l'atelier"] --> P["Pièce<br/>dilatée"]
    T --> E["Étalon<br/>dilaté"]
    P --> D["Écart lu<br/>au comparateur"]
    E --> D
    D --> C["Correction<br/>vers 20 °C"]
    C --> U["Incertitude<br/>restante"]
```

> **À retenir** : la mesure par comparaison corrige d'elle-même la dilatation commune ; seules restent la différence de matériaux et la différence de températures.

::: facile
On compare la pièce à une pièce modèle, l'étalon.
Les 2 pièces grandissent quand il fait chaud.
Si elles sont faites du même métal, l'écart reste le même.
Avec 2 métaux différents, l'écart change un peu.
:::

## Corriger, puis compter ce qui reste

<!-- zone-niveau corriger-puis-compter : Terminale → BAC+2 -->
::: niveau Terminale
La part connue de l'erreur se **corrige**. L'atelier est à 23 °C : on calcule l'écart produit, 1,05 µm, et on le retire de la lecture.

Mais la température n'est connue qu'à 2 °C près. Elle se trouve entre 21 °C et 25 °C, sans valeur plus probable qu'une autre. Il reste donc un doute, que l'on chiffre par une **incertitude-type**.

On n'a pas ici de série de mesures : c'est une évaluation de type B, vue en Première. Pour une grandeur connue seulement entre deux bornes, on divise la demi-largeur de l'intervalle par $\sqrt{3}$. Ici, $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C. C'est la loi rectangulaire, démontrée dans « Les formules ».

Chaque degré déplace la lecture de 0,35 µm. Ce doute laisse donc sur la longueur une incertitude-type d'environ $0{,}35 \times 1{,}15 \approx 0{,}40$ µm.

La mesure a d'autres sources d'incertitude :

- la **répétabilité** : les lectures varient un peu quand on recommence, ce que chiffre un écart type (type A), ici 0,5 µm ;
- l'**étalon** lui-même, d'incertitude-type 0,4 µm.

Le **budget d'incertitude** est le tableau qui rassemble toutes ces incertitudes-types. On les combine ensuite en une seule, comme en Terminale.
:::

::: niveau BAC+1
Depuis le lycée, on sait évaluer une incertitude-type par une série de mesures (type A) ou autrement (type B), puis composer plusieurs incertitudes-types. Le **budget d'incertitude** est le tableau qui range ces sources, chacune avec son incertitude-type.

La part connue de l'erreur thermique se **corrige** : à 23 °C, on retire 1,05 µm à la lecture. La part mal connue reste. La température n'est connue qu'entre 21 °C et 25 °C, et l'écart $\delta$ qu'à ± 0,5 °C.

Chacune devient une **incertitude-type** de type B, par la loi rectangulaire $u = a / \sqrt{3}$ : $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C. Elle entre dans le budget avec la répétabilité et l'étalon. Le cours [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md) détaille cette méthode.
:::

::: niveau BAC+2
La part connue de l'erreur se **corrige** : on mesure la température et on calcule l'écart. La part mal connue reste : la température exacte et l'écart entre pièce et étalon ne sont connus qu'entre deux bornes.

Cette part devient une **incertitude-type**, qui entre dans le budget d'incertitude de la mesure avec la répétabilité et l'étalon.
:::

::: facile
On calcule l'erreur due à la chaleur et on la retire.
Un petit doute reste, car la température est mal connue.
Ce doute s'ajoute aux autres doutes de la mesure.
:::

# Les formules

## L'écart thermique entre pièce et étalon

Une pièce à la température $\theta$ est comparée à un étalon plus froid de $\delta$. Elle paraît trop grande de :

$$\Delta L = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta$$

- $L$ est la longueur mesurée, en µm, la même à très peu près pour la pièce et l'étalon ;
- $\Delta\alpha = \alpha_p - \alpha_e$ est la différence des coefficients de dilatation, par °C ;
- $\theta$ est la température de la pièce, en °C, et $\delta$ l'écart pièce-étalon, positif si la pièce est plus chaude.

On corrige la lecture en lui **retirant** $\Delta L$. Par exemple, si $\Delta L = 2$ µm et que l'on lit 5 µm, la mesure corrigée est de 3 µm.

**Conditions.** La pièce et l'étalon sont chacun à une température uniforme. Le support du comparateur ne se dilate pas entre le réglage et la lecture. Les coefficients de dilatation sont supposés connus exactement.

**Ce que cela représente.**

- **Données.** Arbre en acier de 50 mm, $\alpha_p = 12 \times 10^{-6}$ par °C ; étalon en carbure, $\alpha_e = 5 \times 10^{-6}$ par °C ; atelier à 23 °C, $\delta$ estimé nul.
- **Méthode.** $L \, \Delta\alpha = 50\,000 \times 7 \times 10^{-6} = 0{,}35$ µm par °C, multiplié par l'écart à 20 °C.
- **Résultat.** $\Delta L = 0{,}35 \times 3 = 1{,}05$ µm : la lecture est trop grande de 1,05 µm.
- **Interprétation.** L'intervalle de tolérance de cet arbre peut ne faire que 16 µm : l'erreur en prend plus de 6 %.

::: demonstration L'écart thermique d'une comparaison

**Données.** À 20 °C, la pièce mesure $L_p$ et l'étalon $L_e$, deux longueurs presque égales à $L$. La pièce est à la température $\theta$, l'étalon à $\theta - \delta$.

**On cherche.** L'erreur $\Delta L$ que la dilatation ajoute à la lecture.

**Raisonnement.** Démonstration directe : on écrit la longueur de chaque pièce à sa température, puis on fait la différence.

:::: calcul De la lecture à l'erreur
- [3] Le comparateur lit la différence des deux longueurs dilatées :

  $$x_{\text{lu}} = L_p \left[1 + \alpha_p (\theta - 20)\right] - L_e \left[1 + \alpha_e (\theta - \delta - 20)\right]$$

- [4] On sépare l'écart à 20 °C, celui que l'on cherche, et la part thermique :

  $$x_{\text{lu}} = (L_p - L_e) + L_p \, \alpha_p (\theta - 20) - L_e \, \alpha_e (\theta - \delta - 20)$$

- [4] La part thermique est l'erreur. On y remplace $L_p$ et $L_e$ par $L$, car ils n'en diffèrent que de quelques dizaines de micromètres :

  $$\Delta L = L \left[\alpha_p (\theta - 20) - \alpha_e (\theta - 20) + \alpha_e \, \delta\right]$$

- [1] On met $\theta - 20$ en facteur :

  $$\Delta L = L \, (\alpha_p - \alpha_e) (\theta - 20) + L \, \alpha_e \, \delta$$

::::

**Conclusion.** L'erreur, en micromètres, est la somme d'un terme dû aux matériaux et d'un terme dû aux températures. Les deux sont nuls pour un même matériau à la même température.

**Source.** [Bureau international des poids et mesures (BIPM), *Guide pour l'expression de l'incertitude de mesure*, 2008, annexe H.1 « Étalonnage de calibres à bouts »](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812), équations H.1 à H.3.

:::

## La loi rectangulaire

On sait seulement qu'une grandeur est comprise entre $x - a$ et $x + a$, sans valeur plus probable. Son incertitude-type vaut :

$$u = \frac{a}{\sqrt{3}}$$

- $a$ est la **demi-étendue**, la moitié de la largeur de l'intervalle ;
- $u$ est l'incertitude-type, dans la même unité que $a$.

Par exemple, une température connue à ± 1 °C a pour incertitude-type $1 / \sqrt{3} \approx 0{,}58$ °C.

**Ce que cela représente.**

- **Données.** L'atelier est à 23 °C ± 2 °C : $a = 2$ °C.
- **Méthode.** On divise la demi-étendue par $\sqrt{3} \approx 1{,}732$ : $u_\theta = a / \sqrt{3}$.
- **Résultat.** $u_\theta = 2 / 1{,}732 \approx 1{,}15$ °C.
- **Interprétation.** L'incertitude-type est plus petite que la borne : elle joue le rôle d'un écart type, comparable à celui des mesures répétées.

![Loi rectangulaire : on sait seulement que la température est entre 21 °C et 25 °C, soit 23 °C ± 2 °C, sans valeur plus probable ; l'incertitude-type vaut u = 2 / √3 ≈ 1,15 °C](img/inc-rectangulaire.svg)

::: demonstration L'écart type d'une loi rectangulaire

**Données.** L'erreur $\varepsilon$ (« epsilon ») est comprise entre $-a$ et $a$, toutes les valeurs étant également probables. Sa densité de probabilité est donc constante : elle vaut $1 / (2a)$.

**On cherche.** L'écart type $u$ de cette erreur.

**Raisonnement.** Démonstration directe : la moyenne de $\varepsilon$ est nulle par symétrie, donc la variance est la moyenne de $\varepsilon^2$, que l'on calcule par une intégrale.

:::: calcul Variance, puis écart type
- [3] On écrit la moyenne de $\varepsilon^2$ avec la densité :

  $$u^2 = \int_{-a}^{a} \varepsilon^2 \, \frac{1}{2a} \, \mathrm{d}\varepsilon$$

- [4] Une primitive de $\varepsilon^2$ est $\varepsilon^3 / 3$, et la constante sort de l'intégrale :

  $$u^2 = \frac{1}{2a} \times \frac{a^3 - (-a)^3}{3} = \frac{1}{2a} \times \frac{2 a^3}{3}$$

- [4] On simplifie par $2a$ :

  $$u^2 = \frac{a^2}{3}$$

- [1] On prend la racine carrée, avec $a$ positif :

  $$u = \frac{a}{\sqrt{3}}$$

::::

**Conclusion.** L'incertitude-type vaut $a / \sqrt{3}$, dans l'unité de $a$.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure*, édition de 2008, paragraphe 4.3.7](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) pour la formule. Voir aussi [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, partie « Loi uniforme »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) pour la variance.

:::

## L'incertitude thermique et le budget

Après correction, il reste les incertitudes sur $\theta$ et sur $\delta$. Elles se composent comme des écarts types indépendants :

$$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

Cette incertitude entre dans le budget complet. On élargit enfin avec un facteur $k = 2$ :

$$u_c = \sqrt{u_{\text{therm}}^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

- $L \, \Delta\alpha$ et $L \, \alpha_e$ sont les **sensibilités** : l'effet d'un degré sur la lecture, en µm par °C ;
- $u_{\text{rép}}$ et $u_{\text{étalon}}$ sont les incertitudes-types de la répétabilité et de l'étalon ;
- $u_c$ est l'**incertitude composée** et $U$ l'**incertitude élargie**.

Par exemple, avec 0,3 µm pour la température et 0,4 µm pour le reste, $u_c = \sqrt{0{,}09 + 0{,}16} = 0{,}5$ µm et $U = 1$ µm.

**Conditions.** Trois points sont à vérifier :

- **Indépendance.** Les sources n'agissent pas l'une sur l'autre.
- **Loi normale.** Si l'erreur totale suit à peu près une loi normale, l'intervalle $\pm U$ couvre environ 95 % des cas.
- **Coefficients de dilatation.** S'ils sont mal connus, on ajoute leur effet. Avec $\pm 1 \times 10^{-6}$ par °C sur chacun, l'exemple gagne une contribution d'environ 0,12 µm.

**Ce que cela représente.**

- **Données.** $u_\theta \approx 1{,}15$ °C ; $\delta$ connu à ± 0,5 °C, donc $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}29$ °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm.
- **Méthode.** On compose $L \, \Delta\alpha \, u_\theta$ et $L \, \alpha_e \, u_\delta$ en micromètres, puis $u_c = \sqrt{u_{\text{therm}}^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2}$.
- **Résultat.** $0{,}35 \times 1{,}15 \approx 0{,}40$ µm et $0{,}25 \times 0{,}29 \approx 0{,}07$ µm, donc $u_{\text{therm}} \approx 0{,}41$ µm ; $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- **Interprétation.** La température $\theta$ pèse autant que l'étalon : dans l'atelier, elle compte parmi les premières sources d'incertitude.

![Budget d'incertitude du contrôle d'un arbre Ø 50 dans l'atelier : température θ ≈ 0,40 µm, écart pièce-étalon ≈ 0,07 µm, répétabilité 0,50 µm, étalon 0,40 µm ; incertitude composée u c ≈ 0,76 µm, élargie U ≈ 1,52 µm](img/inc-budget.svg)

**Décider.** Une pièce est déclarée conforme si tout l'intervalle $[x - U \,; x + U]$ tient dans la tolérance, $x$ étant la mesure corrigée. Ce cours applique cette règle, celle de l'édition de 1998 de la norme ISO 14253-1.

L'édition de 2017 est un peu moins sévère : elle retire environ $1{,}65 \, u_c$ de chaque côté au lieu de $2 \, u_c$. Au travail, le contrat dit laquelle appliquer. Le cours [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) compare les deux.

::: demonstration La composition des incertitudes thermiques

**Données.** Les erreurs $\varepsilon_\theta$ et $\varepsilon_\delta$ commises sur $\theta$ et sur $\delta$ sont indépendantes, de moyenne nulle et d'écarts types $u_\theta$ et $u_\delta$.

**On cherche.** L'écart type $u_{\text{therm}}$ de l'erreur commise sur $\Delta L$.

**Raisonnement.** Démonstration directe : on cherche l'effet de chaque erreur sur la correction, puis on additionne les variances.

:::: calcul Des erreurs aux variances
- [3] L'écart thermique est une fonction affine de $\theta$ et de $\delta$. L'erreur sur $\Delta L$ vaut donc exactement :

  $$\varepsilon = L \, \Delta\alpha \, \varepsilon_\theta + L \, \alpha_e \, \varepsilon_\delta$$

- [4] Multiplier une erreur par un nombre multiplie sa variance par le carré de ce nombre. Les erreurs étant indépendantes, les variances s'ajoutent :

  $$u_{\text{therm}}^2 = \left(L \, \Delta\alpha\right)^2 u_\theta^2 + \left(L \, \alpha_e\right)^2 u_\delta^2$$

- [1] On prend la racine carrée :

  $$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

::::

La répétabilité et l'étalon s'ajoutent directement à la lecture : leur sensibilité vaut 1. Le même raisonnement donne $u_c$.

**Conclusion.** Les incertitudes $u_{\text{therm}}$, $u_c$ et $U$ sont en micromètres, comme la longueur $L$.

**Source.** [BIPM, *Guide pour l'expression de l'incertitude de mesure*, édition de 2008, paragraphes 5.1.2 et 6.3.3, et annexe H.1, équation H.5](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $L$ | longueur mesurée, en µm | 50 000 µm pour un arbre Ø 50 |
| $\alpha_p$, $\alpha_e$ | coefficients de dilatation de la pièce et de l'étalon, par °C (valeurs courantes) | acier : $12 \times 10^{-6}$ ; carbure : $5 \times 10^{-6}$ ; aluminium : $23 \times 10^{-6}$ |
| $\Delta\alpha$ | différence $\alpha_p - \alpha_e$ | $7 \times 10^{-6}$ par °C pour acier et carbure |
| $\theta$ | température de la pièce, en °C | 23 °C ± 2 °C dans l'atelier |
| $\delta$ | écart de température entre pièce et étalon, en °C, positif si la pièce est plus chaude | ± 0,5 °C après stabilisation |
| $u_\theta$, $u_\delta$ | incertitudes-types sur $\theta$ et $\delta$ | ≈ 1,15 °C et ≈ 0,29 °C |
| $u_{\text{rép}}$, $u_{\text{étalon}}$ | incertitudes-types de la répétabilité et de l'étalon, en µm | 0,5 µm et 0,4 µm |
| $u_c$, $U$ | incertitude composée, incertitude élargie, en µm | ≈ 0,76 µm et ≈ 1,52 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dilatation<br/>thermique (Tle)"] --> N["Incertitude thermique<br/>de mesure (BUT)"]
    C["Chaleur et<br/>transferts (BUT)"] --> N
    G["Budget d'incertitude<br/>(maths fil 7)"] --> N
    K["Capteurs<br/>de mesure (fil 5)"] --> N
    N --> R["Décision de<br/>conformité (maths fil 7)"]
    N --> M["Incertitude<br/>en MMT (maths fil 7)"]
    click D href "dilatation-thermique.md"
    click C href "chaleur-transferts.md"
    click G href "../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md"
    click K href "../fil-5-electricite-signaux/capteurs-mesure.md"
    click R href "../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md"
    click M href "../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md"
```

La [dilatation thermique](dilatation-thermique.md) donnait $\Delta L = \alpha L \Delta\theta$ ; le cours [chaleur et transferts](chaleur-transferts.md) disait combien de temps une pièce chaude met à revenir à la température de l'air. Ce cours les met au service de la mesure. La température est relevée par un [capteur](../fil-5-electricite-signaux/capteurs-mesure.md), et son incertitude entre dans le [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md).

Le résultat sert à la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) selon la norme ISO 14253-1 : une pièce n'est déclarée conforme que si tout l'intervalle de mesure tient dans les [cotes limites](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md). Le même raisonnement vaut pour une [machine à mesurer tridimensionnelle](../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md). Ce cours termine le fil 6.

# Exemple travaillé

**Un arbre Ø 50 en acier est contrôlé dans l'atelier, au comparateur réglé sur un étalon en carbure.** L'atelier est à 23 °C ± 2 °C. La pièce et l'étalon sont posés côte à côte depuis longtemps : on estime leur écart $\delta$ nul, à ± 0,5 °C près.

On cherche la correction et l'incertitude thermique.

**Étape 1, la sensibilité.** C'est l'effet d'un degré sur la lecture :

$$L \, \Delta\alpha = 50\,000 \times (12 - 5) \times 10^{-6} = 0{,}35 \text{ µm par °C}$$

**Étape 2, la correction.** On multiplie par l'écart à 20 °C ; le terme en $\delta$ est nul :

$$\Delta L = 0{,}35 \times (23 - 20) = 1{,}05 \text{ µm}$$

La lecture est trop grande de 1,05 µm ; on la retire.

**Étape 3, les incertitudes-types.** Chaque borne est divisée par $\sqrt{3}$ :

$$u_\theta = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ °C} \qquad u_\delta = \frac{0{,}5}{\sqrt{3}} \approx 0{,}29 \text{ °C}$$

**Étape 4, l'incertitude thermique.** On compose les deux contributions :

$$u_{\text{therm}} \approx \sqrt{(0{,}35 \times 1{,}155)^2 + (0{,}25 \times 0{,}289)^2} \approx \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41 \text{ µm}$$

La température $\theta$ fournit presque toute l'incertitude thermique. L'écart entre pièce et étalon pèse peu, parce que $L \, \alpha_e = 0{,}25$ µm par °C et que $\delta$ est bien connu.

**Étape 5, contrôler avec les bornes.** Au pire, l'erreur restante vaut $0{,}35 \times 2 + 0{,}25 \times 0{,}5 \approx 0{,}83$ µm. L'incertitude-type, 0,41 µm, est bien plus petite que cette borne.

![Correction thermique d'un arbre en acier comparé à un étalon en carbure : L Δα = 0,35 µm par °C ; à 23 °C, la correction vaut 1,05 µm ; la température, connue entre 21 et 25 °C, laisse la correction entre 0,35 et 1,75 µm](img/inc-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La correction croît de 0,35 µm par degré au-dessus de 20 °C.
- **Le point rouge.** À 23 °C, la correction vaut 1,05 µm.
- **La bande orange.** La température est connue entre 21 et 25 °C : la correction est donc entre 0,35 et 1,75 µm.
- **Interprétation.** On corrige au milieu de cette marge, 1,05 µm ; sa demi-largeur, 0,70 µm, devient l'incertitude.

# Pièges classiques

> **Piège classique** : corriger la dilatation de la pièce seule. **Copie fautive :** « à 23 °C, la correction vaut $0{,}60 \times 3 = 1{,}80$ µm ». **Diagnostic :** l'étalon s'allonge aussi. **Correction :** seule la différence $\Delta\alpha$ compte, donc $0{,}35 \times 3 = 1{,}05$ µm. L'erreur surestime la correction de ≈ 71 %.

> **Piège n°2** : prendre la borne pour l'incertitude-type. **Copie fautive :** « 23 °C ± 2 °C, donc $u_\theta = 2$ °C ». **Diagnostic :** 2 °C est l'erreur la plus grande possible, pas un écart type. **Correction :** $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C.

> **Piège n°3** : mesurer une pièce qui sort de la machine comme si elle était à la température de l'étalon. **Copie fautive :** « l'atelier est à 20 °C, donc aucune correction ». **Diagnostic :** une grosse pièce peut garder plusieurs degrés d'avance pendant plus d'une heure. **Correction :** on attend, ou on mesure $\delta$ et on corrige.

> **Piège n°4** : corriger dans le mauvais sens. **Copie fautive :** « l'écart thermique vaut 1,05 µm, donc $- 22{,}5 + 1{,}05 = - 21{,}45$ µm ». **Diagnostic :** la chaleur a fait paraître la pièce trop grande. **Correction :** on retire l'écart, $- 22{,}5 - 1{,}05 = - 23{,}55$ µm.

> **Piège n°5** : décider sans l'incertitude. **Copie fautive :** « − 23,55 µm est entre − 25 et − 9 µm, donc la pièce est conforme ». **Diagnostic :** avec $U = 1{,}52$ µm, la vraie valeur peut être sous − 25 µm. **Correction :** on compare tout l'intervalle $[x - U \,; x + U]$ à la tolérance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une pièce en aluminium contre un étalon en acier

**Difficulté : 1/5**

**Énoncé.** On compare une longueur de 100 mm d'une pièce en aluminium, $\alpha_p = 23 \times 10^{-6}$ par °C, à un étalon en acier, $\alpha_e = 12 \times 10^{-6}$ par °C. La pièce et l'étalon sont à la même température, celle de l'atelier : 22 °C ± 1 °C.

1. Calculer $L \, \Delta\alpha$ en µm par °C.
2. De combien la lecture est-elle trop grande à 22 °C ?
3. Calculer l'incertitude-type sur la température, puis sa contribution à l'incertitude de la mesure, en micromètres.

**Solution**

1. **Sensibilité.** $L \, \Delta\alpha = 100\,000 \times 11 \times 10^{-6} = 1{,}1$ µm par °C.
2. **Correction.** $1{,}1 \times (22 - 20) = 2{,}2$ µm : on retire 2,2 µm à la lecture.
3. **Incertitude.** $u_\theta = 1 / \sqrt{3} \approx 0{,}577$ °C, donc $1{,}1 \times 0{,}577 \approx 0{,}635$ µm.

::: demonstration

**Données.** $L = 100\,000$ µm ; $\alpha_p = 23 \times 10^{-6}$ par °C ; $\alpha_e = 12 \times 10^{-6}$ par °C ; $\theta = 22$ °C ± 1 °C ; $\delta = 0$.

**On cherche.** La correction à apporter à la lecture et la contribution de la température à l'incertitude.

**Raisonnement.** Démonstration directe : on applique la formule de l'écart thermique avec $\delta = 0$, puis la loi rectangulaire.

**Étape 1, sensibilité.** $\Delta\alpha = 23 \times 10^{-6} - 12 \times 10^{-6} = 11 \times 10^{-6}$ par °C, d'où $L \, \Delta\alpha = 1{,}1$ µm par °C.

**Étape 2, correction.** Avec $\delta = 0$, l'écart thermique vaut :

$$\Delta L = L \, \Delta\alpha \, (\theta - 20) = 1{,}1 \times 2 = 2{,}2 \text{ µm}$$

**Étape 3, incertitude.** La température est connue à ± 1 °C, sans valeur plus probable :

$$u_\theta = \frac{1}{\sqrt{3}} \approx 0{,}577 \text{ °C} \qquad L \, \Delta\alpha \, u_\theta \approx 1{,}1 \times 0{,}577 \approx 0{,}635 \text{ µm}$$

**Conclusion.** La lecture est trop grande de 2,2 µm, qu'on retire ; il reste une incertitude-type d'environ 0,635 µm due à la température.

:::

```python run
from math import sqrt

LENGTH_UM = 100_000
ALPHA_PART = 23e-6
ALPHA_GAUGE = 12e-6
TEMPERATURE_C = 22
HALF_RANGE_C = 1


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = LENGTH_UM * (ALPHA_PART - ALPHA_GAUGE)
u_theta = HALF_RANGE_C / sqrt(3)
print(f"sensibilité : {fr(sensitivity, 1)} µm par °C")
print(f"correction : {fr(sensitivity * (TEMPERATURE_C - 20), 1)} µm")
contribution = sensitivity * u_theta
print(f"u_theta = {fr(u_theta)} °C -> contribution {fr(contribution)} µm")
```

![Exercice 1 : écart de lecture en fonction de la température de l'atelier, droite de pente 1,1 µm par °C qui passe par 0 à 20 °C ; 2,2 µm à 22 °C ; la bande 21-23 °C donne de 1,1 à 3,3 µm](img/inc-aluminium.svg)

**Sur le graphe.**

- **La droite bleue.** L'écart vaut zéro à 20 °C, la température de référence, et croît de 1,1 µm par degré.
- **Le point rouge.** À 22 °C, la lecture est trop grande de 2,2 µm.
- **Interprétation.** La bande grisée montre ce que l'on ignore : entre 21 et 23 °C, l'écart vaut de 1,1 à 3,3 µm. L'incertitude-type en résume l'ampleur.

## Exercice 2 — Le choix de l'étalon

**Difficulté : 2/5**

On contrôle une cote de 50 mm dans l'atelier, à 23 °C ± 2 °C, la pièce et l'étalon différant de ± 0,5 °C au plus. Coefficients : acier $12 \times 10^{-6}$, carbure $5 \times 10^{-6}$, aluminium $23 \times 10^{-6}$ par °C.

1. Calculer $u_{\text{therm}}$ pour une pièce en acier et un étalon en acier.
2. Même calcul avec un étalon en carbure.
3. Même calcul pour une pièce en aluminium et un étalon en acier. Quel couple choisir ?

**Solution**

1. $\Delta\alpha = 0$ : seul le terme en $\delta$ reste, $50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}17$ µm.

2. $\Delta\alpha = 7 \times 10^{-6}$ : $u_{\text{therm}} \approx \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.

3. $\Delta\alpha = 11 \times 10^{-6}$ : $L \, \Delta\alpha \, u_\theta = 0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $L \, \alpha_e \, u_\delta \approx 0{,}173$ µm, donc $u_{\text{therm}} \approx 0{,}66$ µm. Le couple acier-acier est le meilleur : à matériaux égaux, la température commune n'a plus d'effet.

::: demonstration

**Données.** $L = 50\,000$ µm ; $u_\theta = 2 / \sqrt{3} \approx 1{,}155$ °C ; $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}289$ °C.

**On cherche.** L'incertitude thermique $u_{\text{therm}}$ pour chacun des trois couples pièce-étalon.

**Raisonnement.** Démonstration directe : pour chaque couple, on calcule $\Delta\alpha$, puis on applique la formule de $u_{\text{therm}}$ (partie « Les formules »).

:::: calcul Incertitude thermique pour chaque couple
- [3] Pour chaque couple, on compose les deux contributions :

  $$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

- [4] Acier et acier : $\Delta\alpha = 0$ et $L \, \alpha_e \, u_\delta = 50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}173$ µm.
- [4] Acier et carbure : $0{,}35 \times 1{,}155 \approx 0{,}404$ µm et $0{,}25 \times 0{,}289 \approx 0{,}072$ µm, d'où $\sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.
- [4] Aluminium et acier : $0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $0{,}60 \times 0{,}289 \approx 0{,}173$ µm, d'où $\sqrt{0{,}635^2 + 0{,}173^2} \approx 0{,}66$ µm.
- [1] L'incertitude thermique vaut ≈ 0,17 µm, ≈ 0,41 µm et ≈ 0,66 µm.

::::

**Conclusion.** L'incertitude thermique vaut ≈ 0,17 µm pour $\Delta\alpha = 0$, ≈ 0,41 µm pour $7 \times 10^{-6}$ par °C et ≈ 0,66 µm pour $11 \times 10^{-6}$ par °C. Ici, un étalon du même matériau que la pièce est le meilleur choix.

:::

```python run
from math import hypot, sqrt

LENGTH = 50000                  # L, in µm
TEMPERATURE_BOUND = 2           # θ known to ± 2 °C
OFFSET_BOUND = 0.5              # δ known to ± 0.5 °C
STEEL = 12e-6                   # α, per °C
CARBIDE = 5e-6                  # α, per °C
ALUMINIUM = 23e-6               # α, per °C
PAIRS = (
    ("acier / acier", STEEL, STEEL),
    ("acier / carbure", STEEL, CARBIDE),
    ("aluminium / acier", ALUMINIUM, STEEL),
)

u_theta = TEMPERATURE_BOUND / sqrt(3)
u_delta = OFFSET_BOUND / sqrt(3)
for name, alpha_part, alpha_standard in PAIRS:
    temperature_term = LENGTH * (alpha_part - alpha_standard) * u_theta
    offset_term = LENGTH * alpha_standard * u_delta
    u_therm = hypot(temperature_term, offset_term)
    line = f"{name} : u therm = {u_therm:.2f} µm"
    print(line.replace(".", ","))
```

![Incertitude thermique du contrôle d'une cote de 50 mm dans l'atelier, 23 °C ± 2 °C, écart pièce-étalon ± 0,5 °C : pièce et étalon en acier, ≈ 0,17 µm ; pièce acier et étalon carbure, ≈ 0,41 µm ; pièce aluminium et étalon acier, ≈ 0,66 µm](img/inc-graphe-ex1.svg)

**Sur le graphe.**

- **Les barres orange.** L'incertitude thermique grandit avec la différence de coefficients $\Delta\alpha$.
- **La première barre.** Avec $\Delta\alpha = 0$, il ne reste que l'effet de l'écart $\delta$ entre pièce et étalon.
- **Interprétation.** Choisir l'étalon du matériau de la pièce divise l'incertitude thermique par ≈ 2,4 par rapport au carbure.

## Exercice 3 — La pièce qui sort de la machine

**Difficulté : 3/5**

Une pièce de 20 kg d'acier ($c = 460$ J/(kg·K)) sort d'usinage à 28 °C dans un atelier à 20 °C. Posée sur le marbre, elle échange avec l'air : $h S = 2{,}5$ W/K. On suppose sa température uniforme. On veut contrôler une cote de 200 mm. Le coefficient de dilatation de l'acier vaut $12 \times 10^{-6}$ par °C.

1. Calculer la constante de temps du refroidissement.
2. Au bout de combien de temps la pièce est-elle à 20,5 °C ?
3. De combien la cote de 200 mm est-elle trop grande à la sortie, puis à 20,5 °C ?

**Solution**

1. $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s, soit ≈ 61 min.

2. $\theta(t) = 20 + 8 \, e^{-t/\tau}$ ; on veut $8 \, e^{-t/\tau} = 0{,}5$, soit $t = \tau \ln 16 \approx 10\,200$ s, soit ≈ 170 min.

3. $\Delta L = 12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm, soit 19,2 µm à la sortie ; $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm, soit 1,2 µm à 20,5 °C.

::: demonstration

**Données.** $m = 20$ kg ; $c = 460$ J/(kg·K) ; $h S = 2{,}5$ W/K ; de 28 °C vers 20 °C ; $L = 200$ mm ; $\alpha = 12 \times 10^{-6}$ par °C.

**On cherche.** La constante de temps $\tau$, la durée d'attente jusqu'à 20,5 °C et l'erreur sur la cote.

**Raisonnement.** Démonstration directe : on part de la loi de Newton du refroidissement ([chaleur et transferts](chaleur-transferts.md)), avec $h S$ et la température de l'air constantes. On en tire la durée d'attente, puis la loi de dilatation donne l'erreur.

:::: calcul Constante de temps
- [3] L'écart de température avec l'air décroît de façon exponentielle :

  $$\theta(t) = \theta_{\text{air}} + (\theta_0 - \theta_{\text{air}}) \, e^{-t/\tau} \qquad \tau = \frac{m \, c}{h \, S}$$

- [4] $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s.
- [1] La constante de temps vaut 3 680 s, soit ≈ 61 min.

::::

:::: calcul Durée d'attente
- [3] On note $\theta_1$ la température visée. On cherche $t$ tel que $\theta(t) = \theta_1$ :

  $$(\theta_0 - \theta_{\text{air}}) \, e^{-t/\tau} = \theta_1 - \theta_{\text{air}}$$

- [4] On divise les deux membres par $\theta_0 - \theta_{\text{air}}$, qui n'est pas nul :

  $$e^{-t/\tau} = \frac{\theta_1 - \theta_{\text{air}}}{\theta_0 - \theta_{\text{air}}}$$

- [4] On prend le logarithme népérien des deux membres, strictement positifs, puis on multiplie par $- \tau$. Le signe moins retourne la fraction, car $- \ln (1 / x) = \ln x$ :

  $$t = \tau \ln \left(\frac{\theta_0 - \theta_{\text{air}}}{\theta_1 - \theta_{\text{air}}}\right)$$

- [4] Application numérique : $8 / 0{,}5 = 16$ et $\ln 16 \approx 2{,}773$, donc $t \approx 3\,680 \times 2{,}773 \approx 10\,200$ s.
- [1] Il faut attendre ≈ 10 200 s, soit ≈ 170 min.

::::

:::: calcul Erreur sur la cote
- [3] On applique la loi de dilatation :

  $$\Delta L = \alpha \, L \, (\theta - 20)$$

- [4] À 28 °C : $12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm ; à 20,5 °C : $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm.
- [1] La cote est trop grande de 19,2 µm à la sortie, de 1,2 µm à 20,5 °C.

::::

**Conclusion.** Avec $\tau \approx 61$ min, la pièce n'atteint 20,5 °C qu'au bout de ≈ 170 min. L'erreur sur la cote passe de 19,2 µm à 1,2 µm.

:::

```python run
from math import log

MASS = 20                       # m, in kg
SPECIFIC_HEAT = 460             # c, in J/(kg·K)
EXCHANGE = 2.5                  # h S, in W/K
AIR_TEMPERATURE = 20            # in °C
START_TEMPERATURE = 28          # in °C
TARGET_TEMPERATURE = 20.5       # in °C
ALPHA = 12e-6                   # steel, per °C
LENGTH = 200                    # in mm
SECONDS_PER_MINUTE = 60
MICROMETRES_PER_MM = 1000

tau = MASS * SPECIFIC_HEAT / EXCHANGE
start_gap = START_TEMPERATURE - AIR_TEMPERATURE
target_gap = TARGET_TEMPERATURE - AIR_TEMPERATURE
waiting_time = tau * log(start_gap / target_gap)
tau_minutes = tau / SECONDS_PER_MINUTE
waiting_minutes = waiting_time / SECONDS_PER_MINUTE
time_constant = f"τ = {tau:.0f} s = {tau_minutes:.0f} min"
print(f"{time_constant} ; attente : {waiting_minutes:.0f} min")
for temperature in (START_TEMPERATURE, TARGET_TEMPERATURE):
    gap = temperature - AIR_TEMPERATURE
    elongation = ALPHA * LENGTH * gap * MICROMETRES_PER_MM
    line = f"à {temperature} °C : ΔL = {elongation:.1f} µm"
    print(line.replace(".", ","))
```

![Refroidissement d'une pièce de 20 kg d'acier sortie à 28 °C dans un atelier à 20 °C : θ(t) = 20 + 8 e^(−t/τ) avec τ ≈ 61 min ; elle n'est à 20,5 °C qu'au bout de t ≈ 170 min ; la cote de 200 mm est trop grande de 19,2 µm à la sortie et de 1,2 µm à 20,5 °C](img/inc-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe rouge.** La pièce refroidit vite au début, puis de plus en plus lentement.
- **Le point orange.** À $\tau \approx 61$ min, elle a perdu ≈ 63 % de son écart.
- **La bande verte.** 20,5 °C ne sont atteints qu'au bout de ≈ 170 min, presque trois heures.
- **Interprétation.** Mesurer à la sortie de la machine fausse la cote de 19,2 µm : il faut attendre, ou corriger avec la température mesurée.

## Exercice 4 — Où gagner sur le budget d'incertitude

**Difficulté : 3/5**

**Énoncé.** On contrôle un diamètre de 120 mm d'une pièce en acier, $\alpha_p = 12 \times 10^{-6}$ par °C, par comparaison à un étalon en carbure, $\alpha_e = 5 \times 10^{-6}$ par °C. Les incertitudes-types de la répétabilité et de l'étalon valent $u_{\text{rép}} = 0{,}6$ µm et $u_{\text{étalon}} = 0{,}5$ µm. On prend $k = 2$.

1. Dans l'atelier, la température est connue à ± 3 °C et l'écart pièce-étalon $\delta$ à ± 1 °C. Calculer $u_{\text{therm}}$, $u_c$ et $U$.
2. Quelle source pèse le plus ?
3. En salle de métrologie, la température est connue à ± 0,5 °C et $\delta$ à ± 0,2 °C. Recalculer $U$.

**Solution**

1. **Atelier.** $L \, \Delta\alpha = 0{,}84$ µm/°C et $L \, \alpha_e = 0{,}6$ µm/°C ; $u_\theta \approx 1{,}732$ °C et $u_\delta \approx 0{,}577$ °C ; contributions ≈ 1,455 et ≈ 0,346 µm ; $u_{\text{therm}} \approx 1{,}496$ µm, $u_c \approx 1{,}687$ µm, $U \approx 3{,}37$ µm.
2. **Source dominante.** La température $\theta$ : 1,455 µm, plus que la répétabilité et l'étalon réunis.
3. **Salle de métrologie.** Contributions ≈ 0,242 et ≈ 0,069 µm, $u_{\text{therm}} \approx 0{,}252$ µm, $u_c \approx 0{,}821$ µm, $U \approx 1{,}64$ µm : l'incertitude élargie est divisée par environ 2.

::: demonstration

**Données.** $L = 120\,000$ µm ; $\Delta\alpha = 7 \times 10^{-6}$ par °C ; $\alpha_e = 5 \times 10^{-6}$ par °C ; $u_{\text{rép}} = 0{,}6$ µm ; $u_{\text{étalon}} = 0{,}5$ µm ; $k = 2$ ; demi-étendues 3 °C et 1 °C, puis 0,5 °C et 0,2 °C.

**On cherche.** L'incertitude élargie dans les deux locaux et la source dominante.

**Raisonnement.** Démonstration directe : on convertit chaque demi-étendue en incertitude-type, on la multiplie par sa sensibilité, puis on compose les contributions indépendantes.

**Étape 1, sensibilités.** $L \, \Delta\alpha = 120\,000 \times 7 \times 10^{-6} = 0{,}84$ µm/°C et $L \, \alpha_e = 120\,000 \times 5 \times 10^{-6} = 0{,}6$ µm/°C.

**Étape 2, formules.** Chaque incertitude-type est la demi-étendue divisée par $\sqrt{3}$, puis :

$$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2} \qquad u_c = \sqrt{u_{\text{therm}}^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = k \, u_c$$

**Étape 3, atelier.** $u_\theta = 3 / \sqrt{3} \approx 1{,}732$ °C et $u_\delta = 1 / \sqrt{3} \approx 0{,}577$ °C. On remplace :

$$u_{\text{therm}} \approx \sqrt{(0{,}84 \times 1{,}732)^2 + (0{,}6 \times 0{,}577)^2} \approx \sqrt{1{,}455^2 + 0{,}346^2} \approx 1{,}496 \text{ µm}$$

Puis $u_c \approx \sqrt{1{,}496^2 + 0{,}6^2 + 0{,}5^2} \approx 1{,}687$ µm et $U = 2 \, u_c \approx 3{,}37$ µm.

**Étape 4, salle de métrologie.** $u_\theta \approx 0{,}289$ °C et $u_\delta \approx 0{,}115$ °C, d'où des contributions ≈ 0,242 µm et ≈ 0,069 µm, $u_{\text{therm}} \approx 0{,}252$ µm et :

$$u_c \approx \sqrt{0{,}252^2 + 0{,}6^2 + 0{,}5^2} \approx 0{,}821 \text{ µm} \qquad U \approx 1{,}64 \text{ µm}$$

**Conclusion.** Dans l'atelier, la température $\theta$ domine le budget et $U \approx 3{,}37$ µm. En salle de métrologie, $U \approx 1{,}64$ µm : la répétabilité et l'étalon pèsent alors le plus.

:::

```python run
from math import sqrt

LENGTH_UM = 120_000
DELTA_ALPHA = 7e-6
ALPHA_GAUGE = 5e-6
U_REPEAT = 0.6
U_GAUGE = 0.5
K = 2
ROOMS = {"atelier": (3, 1), "salle de métrologie": (0.5, 0.2)}


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


for room, (half_theta, half_delta) in ROOMS.items():
    c_theta = LENGTH_UM * DELTA_ALPHA * half_theta / sqrt(3)
    c_delta = LENGTH_UM * ALPHA_GAUGE * half_delta / sqrt(3)
    u_therm = sqrt(c_theta ** 2 + c_delta ** 2)
    u_c = sqrt(u_therm ** 2 + U_REPEAT ** 2 + U_GAUGE ** 2)
    print(f"{room} : {fr(c_theta)} et {fr(c_delta)} µm")
    print(f"  u_therm = {fr(u_therm)} µm ; u_c = {fr(u_c)} µm")
    print(f"  U = {fr(K * u_c, 2)} µm")
```

![Exercice 4 : budgets d'incertitude comparés ; atelier : température ≈ 1,455 µm, écart pièce-étalon ≈ 0,346 µm, répétabilité 0,6 µm, étalon 0,5 µm, U ≈ 3,37 µm ; salle de métrologie : ≈ 0,242 µm, ≈ 0,069 µm, 0,6 µm, 0,5 µm, U ≈ 1,64 µm](img/inc-budgets.svg)

**Sur le schéma.**

- **Les barres de l'atelier.** La barre de la température dépasse nettement les trois autres.
- **Les barres de la salle.** La température passe sous la répétabilité et l'étalon.
- **Interprétation.** Pour réduire une incertitude, on s'attaque d'abord à la plus grosse contribution : ici, la température du local.

## Exercice 5 — Attendre ou corriger

**Difficulté : 4/5**

**Énoncé.** On contrôle une longueur de 300 mm d'une pièce en acier avec un étalon en acier, $\alpha = 12 \times 10^{-6}$ par °C, posé depuis longtemps sur le marbre. La pièce arrive de l'usinage plus chaude que l'étalon de $\delta_0 = 10$ °C. Son écart à l'étalon décroît selon $\delta(t) = 10 \, e^{-t/\tau}$, avec $\tau = 3\,000$ s.

1. Sans correction, l'erreur de lecture vaut $L \, \alpha \, \delta$. Calculer cette erreur à l'arrivée de la pièce.
2. On veut une erreur de 0,5 µm au plus sans correction. Combien de temps faut-il attendre ?
3. On mesure plutôt $\delta$ avec deux thermomètres de contact, à ± 0,2 °C près, et on corrige tout de suite. Quelle erreur peut-il rester, au plus ? Quelle est l'incertitude-type ? Quelle méthode choisir ?

**Solution**

1. **À l'arrivée.** $L \, \alpha = 300\,000 \times 12 \times 10^{-6} = 3{,}6$ µm par °C, donc l'erreur vaut $3{,}6 \times 10 = 36$ µm.
2. **Attente.** L'erreur doit être divisée par $36 / 0{,}5 = 72$. Il faut $t = 3\,000 \ln 72 \approx 12\,830$ s, environ 3 h 34 min.
3. **Correction.** L'erreur restante est au plus $3{,}6 \times 0{,}2 = 0{,}72$ µm. Son incertitude-type vaut $0{,}72 / \sqrt{3} \approx 0{,}416$ µm.

**Quelle méthode choisir ?** On compare des erreurs maximales entre elles : 0,72 µm tout de suite, ou 0,5 µm après 3 h 34 min. Sans correction, il faudrait déjà attendre environ 3 h 16 min pour descendre à 0,72 µm.

**Décision : corriger tout de suite, si la tolérance admet 0,72 µm.** Une limite imposée de 0,5 µm oblige à attendre, ou à connaître $\delta$ à ± 0,13 °C près.

::: demonstration

**Données.** $L = 300\,000$ µm ; $\alpha = 12 \times 10^{-6}$ par °C pour la pièce et l'étalon ; $\delta_0 = 10$ °C ; $\tau = 3\,000$ s ; erreur admise $E = 0{,}5$ µm ; $\delta$ mesuré à $\pm a$, avec $a = 0{,}2$ °C.

**On cherche.** L'erreur à l'arrivée, l'attente nécessaire sans correction, puis ce qui reste après correction.

**Raisonnement.** Démonstration directe : avec $\Delta\alpha = 0$, seul le terme en $\delta$ de l'écart thermique reste ; on résout une équation avec le logarithme, puis on applique la loi rectangulaire.

:::: calcul Attente sans correction
- [3] L'erreur décroît avec le temps. On cherche l'instant où elle vaut $E$ :

  $$L \, \alpha \, \delta_0 \, e^{-t/\tau} = E$$

- [4] On divise les deux membres par $L \, \alpha \, \delta_0$ :

  $$e^{-t/\tau} = \frac{E}{L \, \alpha \, \delta_0}$$

- [4] On prend le logarithme des deux membres, strictement positifs, puis on multiplie par $- \tau$ :

  $$t = \tau \ln \left(\frac{L \, \alpha \, \delta_0}{E}\right)$$

- [4] À l'arrivée, l'erreur vaut $L \, \alpha \, \delta_0 = 3{,}6 \times 10 = 36$ µm. Donc $t = 3\,000 \ln 72 \approx 12\,830$ s.
- [1] L'erreur est inférieure à 0,5 µm après ≈ 12 830 s.

::::

:::: calcul Ce qui reste après correction
- [3] On retire $L \, \alpha \, \delta_{\text{mesuré}}$ à la lecture. L'erreur restante est au plus :

  $$e_{\max} = L \, \alpha \, a$$

- [4] Application numérique : $3{,}6 \times 0{,}2 = 0{,}72$ µm.
- [3] La loi rectangulaire donne l'incertitude-type :

  $$u = \frac{L \, \alpha \, a}{\sqrt{3}}$$

- [1] $u = 0{,}72 / \sqrt{3} \approx 0{,}416$ µm.

::::

**Conclusion.** Sans correction, il faut attendre environ 12 830 s pour une erreur de 0,5 µm. En corrigeant, on mesure tout de suite, avec une erreur restante d'au plus 0,72 µm et une incertitude-type d'environ 0,416 µm.

:::

```python run
from math import exp, log, sqrt

LENGTH_UM = 300_000
ALPHA = 12e-6
DELTA_0_C = 10
TAU_S = 3000
MAX_ERROR_UM = 0.5
THERMOMETER_HALF_RANGE_C = 0.2


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


sensitivity = LENGTH_UM * ALPHA
print(f"erreur à l'arrivée : {fr(sensitivity * DELTA_0_C, 1)} µm")
wait = TAU_S * log(sensitivity * DELTA_0_C / MAX_ERROR_UM)
wait_hours = wait / 3600
print(f"attente sans correction : {fr(wait, 0)} s, soit {fr(wait_hours, 2)} h")
final_error = sensitivity * DELTA_0_C * exp(-wait / TAU_S)
print(f"vérification : erreur après attente {fr(final_error)} µm")
largest_error = sensitivity * THERMOMETER_HALF_RANGE_C
print(f"après correction : erreur au plus {fr(largest_error, 2)} µm")
print(f"incertitude-type : {fr(largest_error / sqrt(3))} µm")
same_error = TAU_S * log(sensitivity * DELTA_0_C / largest_error)
print(f"même erreur sans corriger : {fr(same_error, 0)} s")
```

![Exercice 5 : erreur de lecture sans correction en fonction du temps d'attente, 36 µm à l'arrivée puis décroissance exponentielle ; elle passe sous 0,72 µm à ≈ 11 740 s et sous 0,5 µm à ≈ 12 830 s ; avec correction immédiate, l'erreur restante est au plus de 0,72 µm dès l'arrivée](img/inc-attente.svg)

**Sur le graphe.**

- **La courbe bleue.** L'erreur sans correction décroît comme l'écart de température : 36 µm au départ, divisée par ≈ 2,7 toutes les 3 000 s. Sur l'échelle logarithmique, où chaque graduation multiplie par 10, c'est une droite.
- **Le point rouge.** Elle passe sous 0,5 µm au bout d'environ 12 830 s.
- **La droite verte.** Après correction, l'erreur restante est au plus de 0,72 µm, dès l'arrivée.
- **Interprétation.** La courbe bleue ne rejoint la droite verte qu'après ≈ 11 740 s : corriger fait gagner plus de trois heures, sans descendre jusqu'à 0,5 µm.

## Exercice 6 — Le contrôle d'un arbre Ø 50 g6

**Difficulté : 4/5**

Un arbre Ø 50 g6 en acier doit avoir des écarts entre − 25 µm et − 9 µm, soit un diamètre de 49,975 à 49,991 mm. On le contrôle au comparateur, réglé sur un étalon en carbure de 50 mm.

Le budget comprend la répétabilité, $u_{\text{rép}} = 0{,}5$ µm, et l'étalon, $u_{\text{étalon}} = 0{,}4$ µm. On prend $k = 2$. Les coefficients de dilatation sont ceux du cours : $\alpha_p = 12 \times 10^{-6}$ et $\alpha_e = 5 \times 10^{-6}$ par °C. L'écart $\delta$ est estimé nul. La pièce est conforme si tout l'intervalle $[x - U \,; x + U]$ est dans la tolérance.

![Contrôle d'un arbre Ø 50 g6 en acier par comparaison : un comparateur sur colonne est réglé sur un étalon en carbure, puis on mesure l'écart de l'arbre ; deux thermomètres donnent la température de la pièce et de l'étalon](img/inc-montage.svg)

1. Dans l'atelier, à 23 °C ± 2 °C et $\delta$ connu à ± 0,5 °C, le comparateur lit − 22,5 µm. Calculer la mesure corrigée, $u_c$ et $U$. La pièce est-elle conforme ?
2. Que conclurait-on en oubliant la correction ?
3. On mesure la même pièce en salle de métrologie, à 20 °C ± 0,2 °C et $\delta$ connu à ± 0,1 °C. On lit − 23,6 µm. Conclure.

**Solution**

1. La correction vaut 1,05 µm : mesure corrigée $- 22{,}5 - 1{,}05 = - 23{,}55$ µm. Avec $u_{\text{therm}} \approx 0{,}41$ µm, $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm. L'intervalle va de ≈ − 25,07 à ≈ − 22,03 µm : il chevauche la limite − 25 µm. On ne peut prouver ni la conformité ni la non-conformité.

2. Sans correction, l'intervalle va de ≈ − 24,02 à ≈ − 20,98 µm, entièrement dans la tolérance : on déclarerait la pièce conforme sans l'avoir prouvé.

3. $u_{\text{therm}} \approx \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm, $u_c \approx 0{,}64$ µm, $U \approx 1{,}28$ µm. L'intervalle va de ≈ − 24,88 à ≈ − 22,32 µm, entièrement dans la tolérance : la conformité est prouvée.

**Et avec l'édition de 2017 ?** Elle ne retire qu'environ $1{,}65 \, u_c = 1{,}65 \times 0{,}761 \approx 1{,}26$ µm. Dans l'atelier, l'intervalle ne descend alors qu'à ≈ − 24,81 µm : la pièce serait acceptée de justesse. Près d'une limite, il faut donc annoncer la règle suivie.

::: demonstration

**Données.** Tolérance de − 25 à − 9 µm ; $L \, \Delta\alpha = 0{,}35$ µm par °C ; $L \, \alpha_e = 0{,}25$ µm par °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm ; $k = 2$.

**On cherche.** Pour chaque cas, l'intervalle $x \pm U$ et sa position par rapport à la tolérance.

**Raisonnement.** Démonstration directe : on corrige la lecture, on compose les incertitudes-types, puis on compare l'intervalle aux limites de la tolérance (règle de l'ISO 14253-1 présentée dans « Les formules »).

:::: calcul Mesure corrigée dans l'atelier
- [3] On retire la correction thermique de la lecture :

  $$x_{\text{corr}} = x_{\text{lu}} - L \, \Delta\alpha \, (\theta - 20)$$

- [4] $x_{\text{corr}} = - 22{,}5 - 0{,}35 \times 3 = - 23{,}55$ µm.
- [1] La mesure corrigée vaut − 23,55 µm.

::::

:::: calcul Incertitude élargie dans l'atelier
- [3] On compose les quatre contributions :

  $$u_c = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

- [4] $u_c \approx \sqrt{0{,}404^2 + 0{,}072^2 + 0{,}5^2 + 0{,}4^2} \approx \sqrt{0{,}578} \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- [2] Intervalle : de $- 23{,}55 - 1{,}52 = - 25{,}07$ µm à $- 23{,}55 + 1{,}52 = - 22{,}03$ µm.
- [1] L'intervalle chevauche la limite − 25 µm : la décision est impossible.

::::

:::: calcul Lecture sans correction
- [3] On garde la lecture brute avec la même incertitude :

  $$x_{\text{lu}} - U \leq x \leq x_{\text{lu}} + U$$

- [4] $- 22{,}5 - 1{,}52 = - 24{,}02$ µm et $- 22{,}5 + 1{,}52 = - 20{,}98$ µm.
- [1] L'intervalle tient dans la tolérance : la conclusion « conforme » ne serait pas justifiée.

::::

:::: calcul Mesure en salle de métrologie
- [3] Mêmes relations, avec $u_\theta = 0{,}2 / \sqrt{3}$ et $u_\delta = 0{,}1 / \sqrt{3}$ ; à 20 °C, la correction est nulle.
- [4] $u_{\text{therm}} \approx \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm ; $u_c \approx \sqrt{0{,}043^2 + 0{,}5^2 + 0{,}4^2} \approx 0{,}64$ µm ; $U \approx 1{,}28$ µm.
- [2] Intervalle : de ≈ − 24,88 µm à ≈ − 22,32 µm.
- [1] L'intervalle tient entièrement dans la tolérance : la conformité est prouvée.

::::

**Conclusion.** Dans l'atelier, la mesure corrigée − 23,55 µm, avec $U \approx 1{,}52$ µm, donne un intervalle qui chevauche la limite : on ne peut pas décider. Sans correction, on déclarerait la pièce conforme sans preuve. En salle, − 23,6 µm avec $U \approx 1{,}28$ µm prouve la conformité.

:::

```python run
from math import hypot, sqrt

LOWER_LIMIT = -25               # tolerance, lower deviation in µm
UPPER_LIMIT = -9                # tolerance, upper deviation in µm
SENSITIVITY = 0.35              # L Δα, in µm per °C
STANDARD_SENSITIVITY = 0.25     # L α e, in µm per °C
U_REPEATABILITY = 0.5           # in µm
U_STANDARD = 0.4                # in µm
REFERENCE_TEMPERATURE = 20      # in °C
COVERAGE_FACTOR = 2             # k


def decide(reading, temperature, temperature_bound, offset_bound):
    correction = SENSITIVITY * (temperature - REFERENCE_TEMPERATURE)
    corrected = reading - correction
    u_theta = temperature_bound / sqrt(3)
    u_delta = offset_bound / sqrt(3)
    u_therm = hypot(SENSITIVITY * u_theta, STANDARD_SENSITIVITY * u_delta)
    u_combined = sqrt(u_therm**2 + U_REPEATABILITY**2 + U_STANDARD**2)
    expanded = COVERAGE_FACTOR * u_combined
    low, high = corrected - expanded, corrected + expanded
    if LOWER_LIMIT <= low and high <= UPPER_LIMIT:
        verdict = "conforme"
    elif high < LOWER_LIMIT or low > UPPER_LIMIT:
        verdict = "non conforme"
    else:
        verdict = "indécidable"
    interval = f"de {low:.2f} à {high:.2f} µm".replace(".", ",")
    result = f"{corrected:.2f} ± {expanded:.2f} µm".replace(".", ",")
    print(f"{result} : {interval}, {verdict}")


decide(-22.5, 23, 2, 0.5)       # workshop, corrected
decide(-22.5, 20, 2, 0.5)       # workshop, correction forgotten
decide(-23.6, 20, 0.2, 0.1)     # metrology room
```

![Décision de conformité de l'arbre Ø 50 g6, écarts de − 25 à − 9 µm : dans l'atelier, mesure corrigée − 23,55 µm, U ≈ 1,52 µm, intervalle de ≈ − 25,07 à ≈ − 22,03 µm à cheval sur la limite ; sans correction, − 22,5 µm, intervalle de ≈ − 24,02 à ≈ − 20,98 µm, conformité déclarée sans preuve ; en salle, − 23,6 µm, U ≈ 1,28 µm, intervalle de ≈ − 24,88 à ≈ − 22,32 µm, conformité prouvée](img/inc-graphe-ex3.svg)

**Sur le graphe.**

- **La bande verte.** La tolérance g6, de − 25 à − 9 µm.
- **L'intervalle orange.** La mesure corrigée de l'atelier déborde de la bande à gauche : la décision est impossible.
- **L'intervalle rouge.** Sans correction, l'intervalle paraît dans la bande : la conformité serait déclarée sans preuve.
- **L'intervalle bleu.** En salle, l'incertitude est plus petite et la correction est nulle : l'intervalle tient dans la bande.
- **Interprétation.** Près d'une limite, la température décide : corriger évite une erreur, la salle de métrologie permet de conclure.

## Exercice 7 — Accepter ou refuser un arbre Ø 80 g5 (exercice pivot : la correction change le verdict)

**Difficulté : 5/5**

**Énoncé.** Un arbre en acier doit mesurer Ø 80 g5 : écarts de − 23 µm à − 10 µm. On le contrôle au comparateur, réglé sur un étalon en carbure de 80 mm.

- **Matériaux.** $\alpha_p = 12 \times 10^{-6}$ et $\alpha_e = 5 \times 10^{-6}$ par °C, supposés connus exactement.
- **Températures.** L'atelier est à 24 °C ± 1 °C. L'écart pièce-étalon $\delta$, estimé nul, est connu à ± 0,3 °C.
- **Étalon.** Son incertitude-type vaut 0,3 µm.
- **Lectures.** Cinq lectures successives donnent, en µm : − 9,0 ; − 8,6 ; − 8,8 ; − 9,2 ; − 8,4.

On prend $k = 2$. On accepte la pièce seulement si tout l'intervalle $[x - U \, ; x + U]$ est dans la tolérance.

![Exercice 7 : contrôle de l'arbre Ø 80 g5 en acier au comparateur, posé sur un vé, réglé sur un étalon en carbure de 80 mm ; atelier à 24 °C ± 1 °C ; cinq lectures entre − 9,2 et − 8,4 µm](img/inc-arbre-g5.svg)

**Rappel.** [Échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : la moyenne de $n$ valeurs indépendantes varie $\sqrt{n}$ fois moins qu'une valeur seule. Son incertitude-type vaut $s / \sqrt{n}$, où $s$ est l'écart type estimé avec $n - 1$.

**Rappel.** [Cotes limites et tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md) : la cote est conforme si elle est comprise entre ses deux écarts, ici − 23 µm et − 10 µm.

1. Calculer la moyenne des lectures, leur écart type $s$, puis $u_{\text{rép}} = s / \sqrt{5}$.
2. Calculer la correction thermique et la mesure corrigée.
3. Calculer $u_c$ et $U$.
4. Conclure avec et sans la correction.

**Solution**

1. **Répétabilité.** Moyenne − 8,8 µm ; $s = \sqrt{0{,}4 / 4} \approx 0{,}316$ µm ; $u_{\text{rép}} \approx 0{,}141$ µm.
2. **Correction.** $L \, \Delta\alpha = 80\,000 \times 7 \times 10^{-6} = 0{,}56$ µm/°C ; correction $0{,}56 \times 4 = 2{,}24$ µm ; mesure corrigée $- 8{,}8 - 2{,}24 = - 11{,}04$ µm.
3. **Budget.** Température : $0{,}56 \times 0{,}577 \approx 0{,}323$ µm ; écart pièce-étalon : $0{,}4 \times 0{,}173 \approx 0{,}069$ µm ; $u_c = \sqrt{0{,}323^2 + 0{,}069^2 + 0{,}141^2 + 0{,}3^2} \approx 0{,}468$ µm et $U \approx 0{,}94$ µm.
4. **Verdict.** Corrigé : $[- 11{,}98 \, ; - 10{,}10]$ µm, entièrement dans $[- 23 \, ; - 10]$ : la pièce est conforme. Sans correction : $[- 9{,}74 \, ; - 7{,}86]$ µm, entièrement au-dessus de − 10 µm : on la refuserait à tort.

**Décision : accepter l'arbre ; mesure corrigée − 11,04 µm ± 0,94 µm, dans la tolérance g5.**

**Limite du résultat.** La marge n'est que de 0,10 µm. Si chaque coefficient de dilatation n'était connu qu'à $\pm 1 \times 10^{-6}$ par °C, $U$ passerait à ≈ 1,07 µm et l'intervalle monterait à ≈ − 9,97 µm : on ne pourrait plus conclure. Il faudrait mesurer plus près de 20 °C.

::: demonstration

**Données.** $L = 80\,000$ µm ; $\Delta\alpha = 7 \times 10^{-6}$ par °C ; $\alpha_e = 5 \times 10^{-6}$ par °C ; $\theta = 24$ °C ± 1 °C ; $\delta$ à ± 0,3 °C ; cinq lectures ; $u_{\text{étalon}} = 0{,}3$ µm ; $k = 2$ ; tolérance de − 23 µm à − 10 µm.

**On cherche.** La mesure corrigée, son incertitude élargie, et le verdict de conformité avec et sans correction.

**Raisonnement.** Démonstration directe : on estime la répétabilité par l'écart type de la moyenne et on corrige l'écart thermique. On compose ensuite le budget, puis on compare l'intervalle $[x - U \, ; x + U]$ à la tolérance.

**Étape 1, répétabilité.** La moyenne vaut $- 44 / 5 = - 8{,}8$ µm. Les écarts à la moyenne sont − 0,2 ; 0,2 ; 0 ; − 0,4 ; 0,4, dont les carrés font 0,4 au total :

$$s = \sqrt{\frac{0{,}4}{5 - 1}} \approx 0{,}316 \text{ µm} \qquad u_{\text{rép}} = \frac{s}{\sqrt{5}} \approx 0{,}141 \text{ µm}$$

**Étape 2, correction.** On estime $\delta$ nul et on retire l'écart thermique $L \, \Delta\alpha \, (\theta - 20) = 0{,}56 \times 4 = 2{,}24$ µm. La mesure corrigée vaut $- 11{,}04$ µm.

**Étape 3, budget.** $u_\theta = 1 / \sqrt{3} \approx 0{,}577$ °C et $u_\delta = 0{,}3 / \sqrt{3} \approx 0{,}173$ °C. Avec $L \, \alpha_e = 0{,}4$ µm/°C :

$$u_c \approx \sqrt{(0{,}56 \times 0{,}577)^2 + (0{,}4 \times 0{,}173)^2 + 0{,}141^2 + 0{,}3^2} \approx 0{,}468 \text{ µm}$$

Puis $U = 2 \, u_c \approx 0{,}94$ µm.

**Étape 4, verdict.** Corrigé, l'intervalle va de $- 11{,}04 - 0{,}94 \approx - 11{,}98$ à $- 11{,}04 + 0{,}94 \approx - 10{,}10$ µm : ses deux bornes sont entre − 23 et − 10 µm. Sans correction, il irait de ≈ − 9,74 à ≈ − 7,86 µm, au-dessus de − 10 µm.

**Conclusion.** L'arbre est conforme, avec une marge de 0,10 µm seulement ; oublier la correction de 2,24 µm aurait fait refuser une bonne pièce.

:::

```python run
from math import sqrt
from statistics import mean, stdev

LENGTH_UM = 80_000
DELTA_ALPHA = 7e-6
ALPHA_GAUGE = 5e-6
TEMPERATURE_C = 24
HALF_THETA_C = 1
HALF_DELTA_C = 0.3
U_GAUGE = 0.3
K = 2
READINGS_UM = (-9.0, -8.6, -8.8, -9.2, -8.4)
TOLERANCE_UM = (-23, -10)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def verdict(low, high):
    lower_limit, upper_limit = TOLERANCE_UM
    if lower_limit <= low and high <= upper_limit:
        return "conforme"
    if high < lower_limit or low > upper_limit:
        return "non conforme"
    return "indécidable"


average = mean(READINGS_UM)
u_repeat = stdev(READINGS_UM) / sqrt(len(READINGS_UM))
correction = LENGTH_UM * DELTA_ALPHA * (TEMPERATURE_C - 20)
corrected = average - correction
c_theta = LENGTH_UM * DELTA_ALPHA * HALF_THETA_C / sqrt(3)
c_delta = LENGTH_UM * ALPHA_GAUGE * HALF_DELTA_C / sqrt(3)
u_c = sqrt(c_theta ** 2 + c_delta ** 2 + u_repeat ** 2 + U_GAUGE ** 2)
expanded = K * u_c
deviation = stdev(READINGS_UM)
print(f"moyenne {fr(average)} µm ; s = {fr(deviation, 3)} µm")
print(f"u_rép = {fr(u_repeat, 3)} µm")
print(f"correction {fr(correction)} µm ; mesure corrigée {fr(corrected)} µm")
print(f"u_c = {fr(u_c, 3)} µm ; U = {fr(expanded)} µm")
for label, value in (("corrigé", corrected), ("sans correction", average)):
    low, high = value - expanded, value + expanded
    print(f"{label} : [{fr(low)} ; {fr(high)}] µm -> {verdict(low, high)}")
```

![Exercice 7 : tolérance g5 de l'arbre Ø 80, de − 23 µm à − 10 µm ; intervalle corrigé de − 11,98 à − 10,10 µm, dans la tolérance ; intervalle sans correction de − 9,74 à − 7,86 µm, au-dessus de la limite − 10 µm ; correction 2,24 µm](img/inc-arbre-g5-graphe.svg)

**Sur le graphe.**

- **La bande verte.** C'est la tolérance g5, de − 23 µm à − 10 µm.
- **L'intervalle rouge.** Sans correction, toute la mesure tombe au-dessus de − 10 µm : refus.
- **Interprétation.** L'intervalle bleu, corrigé de 2,24 µm, rentre entièrement dans la bande : la correction thermique change le verdict.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. L'acier s'allonge de 12 µm par mètre et par degré.

1. Une pièce en acier de 200 mm est comparée à un étalon en acier. Les deux sont à 25 °C. De combien la lecture est-elle faussée ?
2. Une température est connue à ± 1,5 °C, sans valeur plus probable. Calculez son incertitude-type.
3. Lina affirme : « J'ai corrigé l'écart thermique, donc la température ne compte plus dans le budget. » Vrai ou faux ? Justifiez par une phrase.
4. Une mesure corrigée vaut − 12 µm. Ses deux sources d'incertitude valent 0,3 µm et 0,4 µm. La tolérance va de − 23 à − 10 µm. La pièce est-elle conforme ?
5. Cette question vient du cours sur la dilatation. Une barre d'acier de 2 m passe de 20 °C à 30 °C. De combien s'allonge-t-elle ?

**Solution**

1. **0 µm.** Même matériau et même température : la pièce et l'étalon s'allongent autant. À revoir : [La différence entre pièce et étalon](#ce-qui-compte-la-difference-entre-piece-et-etalon).
2. **0,87 °C.** On divise 1,5 par la racine carrée de 3. À revoir : [La loi rectangulaire](#la-loi-rectangulaire).
3. **Faux.** La correction est calculée avec une température mal connue, et ce doute reste. À revoir : [Corriger, puis compter ce qui reste](#corriger-puis-compter-ce-qui-reste).
4. **Oui.** L'incertitude composée vaut 0,5 µm et l'incertitude élargie 1 µm. L'intervalle va de − 13 à − 11 µm. À revoir : [L'incertitude thermique et le budget](#l-incertitude-thermique-et-le-budget).
5. **240 µm.** On multiplie 12 par 2, puis par 10. À revoir : [dilatation thermique](dilatation-thermique.md).

## L'essentiel

- Les cotes se définissent à 20 °C. En comparaison, seules comptent la différence de matériaux et la différence de températures.
  - $\boldsymbol{\Delta L = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta}$
- Une grandeur connue seulement entre deux bornes suit la loi rectangulaire.
  - $\boldsymbol{u = \dfrac{a}{\sqrt{3}}}$
- On corrige l'écart connu, puis on compte l'incertitude qui reste.
  - $\boldsymbol{u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}}$
- Une pièce n'est déclarée conforme que si tout l'intervalle de mesure tient dans la tolérance.
  - $\boldsymbol{U = 2 \, u_c}$
- Image mentale : deux règles posées au soleil. Du même métal, elles grandissent ensemble. De deux métaux différents, l'une dépasse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Corriger une lecture faite hors de 20 °C | retirer $L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta$ | Exemple travaillé |
| Transformer une borne $\pm a$ en incertitude-type | $u = a / \sqrt{3}$ | Exercice 1 |
| Choisir un étalon | même matériau que la pièce : $\Delta\alpha = 0$ | Exercice 2 |
| Savoir quand mesurer une pièce chaude | $t = \tau \ln(\text{écart de départ} / \text{écart admis})$ | Exercice 3 |
| Trouver la source qui domine un budget | comparer, en µm, les produits sensibilité × incertitude-type | Exercice 4 |
| Choisir entre attendre et corriger | comparer des erreurs maximales : $L \, \alpha \, a$ après correction, si $\delta$ est connu à $\pm a$ | Exercice 5 |
| Décider de la conformité | intervalle $x \pm U$ tout entier dans la tolérance, $x$ corrigé | Exercices 6 et 7 |
| Estimer la répétabilité d'une moyenne de $n$ lectures | $u_{\text{rép}} = s / \sqrt{n}$, où $s$ est l'écart type des lectures | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Bureau international des poids et mesures (BIPM), *Guide pour l'expression de l'incertitude de mesure*, édition de 2008](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) : preuves « L'écart thermique d'une comparaison », « L'écart type d'une loi rectangulaire » et « La composition des incertitudes thermiques ».
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : variance d'une loi uniforme.
- [Comité commun pour les guides en métrologie (JCGM), document 106 de 2012, en anglais, partie 8.3.2](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf) : règle de décision de l'édition de 1998 de la norme ISO 14253-1.
- [Article de la revue *Machines*, 2024, en anglais](https://www.mdpi.com/2075-1702/12/12/841) : facteur 1,65 de l'édition de 2017 de la même norme.

## Vidéos et liens

- [Vidéo — Arnaud Brugère, lycée Branly (Lyon) : Mesurage et incertitude-type](https://youtu.be/S2KFnJZOi7Q)
- [Vidéo — AtelierdelaMesure : Température de référence 20 °C, ce qu'impose l'ISO 1](https://youtu.be/7oxmXRaZ5Kw)
- [Vidéos : température de référence 20 °C en métrologie (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+temp%C3%A9rature+de+r%C3%A9f%C3%A9rence+20+%C2%B0C+dilatation)
- [Vidéos : incertitude de type B, loi rectangulaire (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+B+loi+rectangulaire+racine+de+3)
- [Vidéos : budget d'incertitude GUM (YouTube)](https://www.youtube.com/results?search_query=budget+incertitude+GUM+m%C3%A9trologie)
- [Vidéos : déclaration de conformité ISO 14253-1 (YouTube)](https://www.youtube.com/results?search_query=ISO+14253-1+conformit%C3%A9+incertitude+de+mesure)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
