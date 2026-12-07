---
titre: Incertitude thermique de mesure
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, dilatation, incertitude, loi rectangulaire, budget d'incertitude, conformité, température de référence]
ordre: 3
resume: Une cote se définit à 20 °C. Mesurée plus chaud, une pièce en acier comparée à un étalon en carbure paraît trop grande de L Δα (θ − 20). On corrige cet écart, puis on compte ce qui reste incertain, u = √((L Δα u θ)² + (L α e u δ)²), dans le budget d'incertitude avant de déclarer la pièce conforme.
---

> **Fil rouge 6 (thermique)** · **Vient de** : [dilatation thermique](dilatation-thermique.md) (Tle) et [chaleur et transferts](chaleur-transferts.md) (BUT) · outil maths : [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md) · **Sert à** : la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) du fil 7 de mathématiques

# Ce que la notion représente

## Une cote se définit à 20 °C

Toutes les cotes d'un dessin de définition sont données à **20 °C**, la température de référence de la norme ISO 1. Un arbre de 50 mm mesure 50 mm à 20 °C ; à 23 °C, il est plus long de 1,8 µm. Dans un atelier, la pièce, l'étalon et l'instrument ne sont presque jamais à 20 °C : la température devient une **source d'erreur** à traiter comme les autres.

::: facile
Une cote est donnée pour une pièce à 20 °C.
Une pièce plus chaude est un peu plus longue.
L'écart est très petit, de l'ordre du micromètre.
Il compte quand la tolérance est serrée.
:::

## Ce qui compte : la différence entre pièce et étalon

On mesure presque toujours par **comparaison** : l'instrument est réglé sur un étalon, puis on lit l'écart de la pièce. Si la pièce et l'étalon sont du même matériau et à la même température, ils grandissent ensemble et leur écart reste juste. Tout se joue sur deux différences :

- la différence de **coefficient de dilatation** $\Delta\alpha$, entre une pièce en acier et un étalon en carbure par exemple ;
- la différence de **température** $\delta$ entre la pièce et l'étalon, quand la pièce sort d'usinage plus chaude.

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

La part connue de l'erreur se **corrige** : on mesure la température et on calcule l'écart. La part mal connue reste : la température exacte et l'écart entre pièce et étalon ne sont connus qu'entre deux bornes. Cette part devient une **incertitude-type**, qui entre dans le budget d'incertitude de la mesure avec la répétabilité et l'étalon.

::: facile
On calcule l'erreur due à la chaleur et on la retire.
Un petit doute reste, car la température bouge.
Ce doute s'ajoute aux autres doutes de la mesure.
:::

# Les formules

## L'écart thermique entre pièce et étalon

Une pièce de coefficient $\alpha_p$ à la température $\theta$, comparée à un étalon de coefficient $\alpha_e$ plus froid de $\delta$, paraît trop grande de :

$$\Delta L = L \left[\alpha_p (\theta - 20) - \alpha_e (\theta - \delta - 20)\right] = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta$$

avec $\Delta\alpha = \alpha_p - \alpha_e$. On corrige la lecture en lui retirant $\Delta L$.

**Ce que cela représente.**

- **Données.** Arbre en acier de 50 mm, $\alpha_p = 12 \times 10^{-6}$ par °C ; étalon en carbure, $\alpha_e = 5 \times 10^{-6}$ par °C ; atelier à 23 °C, $\delta$ estimé nul.
- **Méthode.** $L \, \Delta\alpha = 50\,000 \times 7 \times 10^{-6} = 0{,}35$ µm par °C, multiplié par l'écart à 20 °C.
- **Résultat.** $\Delta L = 0{,}35 \times 3 = 1{,}05$ µm : la lecture est trop grande de 1,05 µm.
- **Interprétation.** Le micromètre paraît petit, mais une tolérance IT6 sur 50 mm ne fait que 16 µm : l'erreur en prend plus de 6 %.

## La loi rectangulaire

Quand on sait seulement qu'une grandeur est comprise entre $x - a$ et $x + a$, sans valeur plus probable, son incertitude-type vaut :

$$u = \frac{a}{\sqrt{3}}$$

**Ce que cela représente.**

- **Données.** L'atelier est à 23 °C ± 2 °C : $a = 2$ °C.
- **Méthode.** On divise la demi-étendue par $\sqrt{3} \approx 1{,}732$.
- **Résultat.** $u_\theta = 2 / 1{,}732 \approx 1{,}15$ °C.
- **Interprétation.** L'incertitude-type est plus petite que la borne : elle joue le rôle d'un écart type, comparable à celui des mesures répétées.

![Loi rectangulaire : on sait seulement que la température est entre 21 °C et 25 °C, soit 23 °C ± 2 °C, sans valeur plus probable ; l'incertitude-type vaut u = 2 / √3 ≈ 1,15 °C](img/inc-rectangulaire.svg)

## L'incertitude thermique et le budget

Après correction, il reste les incertitudes sur $\theta$ et sur $\delta$. Elles se composent comme des écarts types indépendants :

$$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

puis entrent dans le budget complet, avec un facteur d'élargissement $k = 2$ :

$$u_c = \sqrt{u_{\text{therm}}^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

**Ce que cela représente.**

- **Données.** $u_\theta = 1{,}15$ °C ; $\delta$ connu à ± 0,5 °C, donc $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}29$ °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm.
- **Méthode.** On calcule chaque contribution en micromètres, puis la racine de la somme des carrés.
- **Résultat.** $0{,}35 \times 1{,}15 \approx 0{,}40$ µm et $0{,}25 \times 0{,}29 \approx 0{,}07$ µm, donc $u_{\text{therm}} \approx 0{,}41$ µm ; $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- **Interprétation.** La température moyenne pèse autant que l'étalon : dans l'atelier, elle compte parmi les premières sources d'incertitude.

![Budget d'incertitude du contrôle d'un arbre Ø 50 dans l'atelier : température moyenne 0,40 µm, écart pièce-étalon 0,07 µm, répétabilité 0,50 µm, étalon 0,40 µm ; incertitude composée u c = 0,76 µm, élargie U = 1,52 µm](img/inc-budget.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $L$ | longueur mesurée, en µm | 50 000 µm pour un arbre Ø 50 |
| $\alpha_p$, $\alpha_e$ | coefficients de dilatation de la pièce et de l'étalon, par °C | acier : $12 \times 10^{-6}$ ; carbure : $5 \times 10^{-6}$ ; aluminium : $23 \times 10^{-6}$ |
| $\Delta\alpha$ | différence $\alpha_p - \alpha_e$ | $7 \times 10^{-6}$ par °C pour acier et carbure |
| $\theta$ | température de la pièce, en °C | 23 °C ± 2 °C dans l'atelier |
| $\delta$ | écart de température entre pièce et étalon, en °C | ± 0,5 °C après stabilisation |
| $u_\theta$, $u_\delta$ | incertitudes-types sur $\theta$ et $\delta$ | 1,15 °C et 0,29 °C |
| $u_c$, $U$ | incertitude composée, incertitude élargie | 0,76 µm et 1,52 µm |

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

La [dilatation thermique](dilatation-thermique.md) donnait $\Delta L = \alpha L \Delta\theta$ ; le cours [chaleur et transferts](chaleur-transferts.md) disait combien de temps une pièce chaude met à revenir à la température de l'air. Ce cours les met au service de la mesure : la température est relevée par un [capteur](../fil-5-electricite-signaux/capteurs-mesure.md), et son incertitude entre dans le [budget d'incertitude](../../mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md).

Le résultat sert à la [décision de conformité](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) selon l'ISO 14253-1 : une pièce n'est déclarée conforme que si tout l'intervalle de mesure tient dans les [cotes limites](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md). Le même raisonnement vaut pour une [machine à mesurer tridimensionnelle](../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md). Ce cours termine le fil 6.

# Exemple travaillé

**Un arbre Ø 50 en acier est contrôlé dans l'atelier, au comparateur réglé sur un étalon en carbure.** L'atelier est à 23 °C ± 2 °C ; la pièce et l'étalon, posés côte à côte depuis une heure, diffèrent de ± 0,5 °C au plus. On cherche la correction et l'incertitude thermique.

**Étape 1, la sensibilité.**

$$L \, \Delta\alpha = 50\,000 \times (12 - 5) \times 10^{-6} = 0{,}35 \text{ µm par °C}$$

**Étape 2, la correction.**

$$\Delta L = 0{,}35 \times (23 - 20) = 1{,}05 \text{ µm}$$

La lecture est trop grande de 1,05 µm ; on la retire.

**Étape 3, les incertitudes-types.**

$$u_\theta = \frac{2}{\sqrt{3}} \approx 1{,}15 \text{ °C} \qquad u_\delta = \frac{0{,}5}{\sqrt{3}} \approx 0{,}29 \text{ °C}$$

**Étape 4, l'incertitude thermique.**

$$u_{\text{therm}} = \sqrt{(0{,}35 \times 1{,}15)^2 + (0{,}25 \times 0{,}29)^2} = \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41 \text{ µm}$$

La température moyenne fournit presque toute l'incertitude thermique ; l'écart entre pièce et étalon pèse peu, parce que $L \, \alpha_e = 0{,}25$ µm par °C et que $\delta$ est bien connu.

![Correction thermique d'un arbre en acier comparé à un étalon en carbure : L Δα = 0,35 µm par °C ; à 23 °C, la correction vaut 1,05 µm ; la température, connue entre 21 et 25 °C, laisse la correction entre 0,35 et 1,75 µm](img/inc-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La correction croît de 0,35 µm par degré au-dessus de 20 °C.
- **Le point rouge.** À 23 °C, la correction vaut 1,05 µm.
- **La bande orange.** La température, connue entre 21 et 25 °C, laisse la correction entre 0,35 et 1,75 µm : c'est cette marge qui devient l'incertitude.

# Pièges classiques

> **Piège classique** : corriger la dilatation de la pièce seule. Avec un comparateur réglé sur un étalon, seule la différence $\Delta\alpha$ compte : corriger avec $\alpha_p = 12 \times 10^{-6}$ au lieu de $7 \times 10^{-6}$ surestime la correction de 70 %.

> **Piège n°2** : prendre la borne pour l'incertitude-type. 23 °C ± 2 °C donne $u_\theta = 2 / \sqrt{3} \approx 1{,}15$ °C, pas 2 °C : l'erreur grossit tout le budget.

> **Piège n°3** : mesurer une pièce qui sort de la machine. Elle peut garder plusieurs degrés d'avance sur l'étalon pendant plus d'une heure ; il faut la laisser se stabiliser sur le marbre, ou mesurer sa température.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le choix de l'étalon

On contrôle une cote de 50 mm dans l'atelier, à 23 °C ± 2 °C, la pièce et l'étalon différant de ± 0,5 °C au plus. Coefficients : acier $12 \times 10^{-6}$, carbure $5 \times 10^{-6}$, aluminium $23 \times 10^{-6}$ par °C.

1. Calculer $u_{\text{therm}}$ pour une pièce en acier et un étalon en acier.
2. Même calcul avec un étalon en carbure.
3. Même calcul pour une pièce en aluminium et un étalon en acier. Quel couple choisir ?

**Solution**

1. $\Delta\alpha = 0$ : seul le terme en $\delta$ reste, $50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}17$ µm.

2. $\Delta\alpha = 7 \times 10^{-6}$ : $u_{\text{therm}} = \sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.

3. $\Delta\alpha = 11 \times 10^{-6}$ : $L \, \Delta\alpha \, u_\theta = 0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $L \, \alpha_e \, u_\delta \approx 0{,}173$ µm, donc $u_{\text{therm}} \approx 0{,}66$ µm. L'étalon du même matériau que la pièce donne la plus petite incertitude.

::: demonstration

**Données.** $L = 50\,000$ µm ; $u_\theta = 2 / \sqrt{3} \approx 1{,}155$ °C ; $u_\delta = 0{,}5 / \sqrt{3} \approx 0{,}289$ °C.

:::: calcul Incertitude thermique pour chaque couple
- [3] Pour chaque couple, on compose les deux contributions :

  $$u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}$$

- [4] Acier et acier : $\Delta\alpha = 0$ et $L \, \alpha_e \, u_\delta = 50\,000 \times 12 \times 10^{-6} \times 0{,}289 \approx 0{,}173$ µm.
- [4] Acier et carbure : $0{,}35 \times 1{,}155 \approx 0{,}404$ µm et $0{,}25 \times 0{,}289 \approx 0{,}072$ µm, d'où $\sqrt{0{,}404^2 + 0{,}072^2} \approx 0{,}41$ µm.
- [4] Aluminium et acier : $0{,}55 \times 1{,}155 \approx 0{,}635$ µm et $0{,}60 \times 0{,}289 \approx 0{,}173$ µm, d'où $\sqrt{0{,}635^2 + 0{,}173^2} \approx 0{,}66$ µm.
- [1] L'incertitude thermique vaut 0,17 µm, 0,41 µm et 0,66 µm.

::::

**Conclusion.** Plus $\Delta\alpha$ est grand, plus l'incertitude thermique grandit : 0,17 µm, 0,41 µm puis 0,66 µm. Un étalon du même matériau que la pièce est le meilleur choix.

:::

```python run
from math import sqrt, hypot

longueur = 50000                      # en µm
u_theta, u_delta = 2 / sqrt(3), 0.5 / sqrt(3)
couples = (("acier / acier", 12e-6, 12e-6), ("acier / carbure", 12e-6, 5e-6), ("aluminium / acier", 23e-6, 12e-6))

for nom, alpha_piece, alpha_etalon in couples:
    u_therm = hypot(longueur * (alpha_piece - alpha_etalon) * u_theta, longueur * alpha_etalon * u_delta)
    print(f"{nom} : u therm = {u_therm:.2f} µm")
```

![Incertitude thermique du contrôle d'une cote de 50 mm dans l'atelier, 23 °C ± 2 °C, écart pièce-étalon ± 0,5 °C : pièce et étalon en acier, 0,17 µm ; pièce acier et étalon carbure, 0,41 µm ; pièce aluminium et étalon acier, 0,66 µm](img/inc-graphe-ex1.svg)

**Sur le graphe.**

- **Les barres orange.** L'incertitude thermique grandit avec la différence de coefficients $\Delta\alpha$.
- **La première barre.** Avec $\Delta\alpha = 0$, il ne reste que l'effet de l'écart $\delta$ entre pièce et étalon.
- **Interprétation.** Choisir l'étalon du matériau de la pièce divise l'incertitude thermique par 2,4 par rapport au carbure.

## Exercice 2 — La pièce qui sort de la machine

Une pièce de 20 kg d'acier ($c = 460$ J/(kg·K)) sort d'usinage à 28 °C dans un atelier à 20 °C. Posée sur le marbre, elle échange avec l'air : $h S = 2{,}5$ W/K. On veut contrôler une cote de 200 mm.

1. Calculer la constante de temps du refroidissement.
2. Au bout de combien de temps la pièce est-elle à 20,5 °C ?
3. De combien la cote de 200 mm est-elle trop grande à la sortie, puis à 20,5 °C ?

**Solution**

1. $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s, environ 61 min.

2. $\theta(t) = 20 + 8 \, e^{-t/\tau}$ ; on veut $8 \, e^{-t/\tau} = 0{,}5$, soit $t = \tau \ln 16 \approx 10\,200$ s, environ 170 min.

3. $\Delta L = 12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm, soit 19,2 µm à la sortie ; $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm, soit 1,2 µm à 20,5 °C.

::: demonstration

**Données.** $m = 20$ kg ; $c = 460$ J/(kg·K) ; $h S = 2{,}5$ W/K ; de 28 °C vers 20 °C ; $L = 200$ mm ; $\alpha = 12 \times 10^{-6}$ par °C.

:::: calcul Constante de temps
- [3] Le refroidissement suit un premier ordre :

  $$\theta(t) = \theta_{\text{air}} + (\theta_0 - \theta_{\text{air}}) \, e^{-t/\tau} \qquad \tau = \frac{m \, c}{h \, S}$$

- [4] $m c = 20 \times 460 = 9\,200$ J/K et $\tau = 9\,200 / 2{,}5 = 3\,680$ s.
- [1] La constante de temps vaut 3 680 s, environ 61 min.

::::

:::: calcul Durée d'attente
- [3] On cherche $t$ tel que l'écart à l'air soit divisé par 16 :

  $$8 \, e^{-t/\tau} = 0{,}5 \quad \Longrightarrow \quad t = \tau \ln \frac{8}{0{,}5} = \tau \ln 16$$

- [4] $t = 3\,680 \times 2{,}773 \approx 10\,200$ s.
- [1] Il faut attendre environ 170 min.

::::

:::: calcul Erreur sur la cote
- [3] On applique la loi de dilatation :

  $$\Delta L = \alpha \, L \, (\theta - 20)$$

- [4] À 28 °C : $12 \times 10^{-6} \times 200 \times 8 = 0{,}0192$ mm ; à 20,5 °C : $12 \times 10^{-6} \times 200 \times 0{,}5 = 0{,}0012$ mm.
- [1] La cote est trop grande de 19,2 µm à la sortie, de 1,2 µm à 20,5 °C.

::::

**Conclusion.** Avec $\tau \approx 61$ min, la pièce n'atteint 20,5 °C qu'au bout de 170 min ; l'erreur sur la cote passe de 19,2 µm à 1,2 µm.

:::

```python run
from math import exp, log

masse, capacite, hs = 20, 460, 2.5          # kg, J/(kg·K), W/K
air, depart, cible = 20, 28, 20.5           # en °C
alpha, longueur = 12e-6, 200                # par °C, en mm

tau = masse * capacite / hs
attente = tau * log((depart - air) / (cible - air))
print(f"τ = {tau:.0f} s = {tau / 60:.0f} min ; attente : {attente / 60:.0f} min")
for theta in (depart, cible):
    print(f"à {theta} °C : ΔL = {1000 * alpha * longueur * (theta - air):.1f} µm")
```

![Refroidissement d'une pièce de 20 kg d'acier sortie à 28 °C dans un atelier à 20 °C : θ(t) = 20 + 8 e^(−t/τ) avec τ ≈ 61 min ; elle n'est à 20,5 °C qu'au bout de 170 min ; la cote de 200 mm est trop grande de 19,2 µm à la sortie et de 1,2 µm à 20,5 °C](img/inc-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe rouge.** La pièce refroidit vite au début, puis de plus en plus lentement.
- **Le point orange.** À $\tau \approx 61$ min, elle a perdu 63 % de son écart.
- **La bande verte.** 20,5 °C ne sont atteints qu'au bout de 170 min, presque trois heures.
- **Interprétation.** Mesurer à la sortie de la machine fausse la cote de 19,2 µm : il faut attendre, ou corriger avec la température mesurée.

## Exercice 3 — Le contrôle d'un arbre Ø 50 g6 (exercice pivot : corriger pour décider)

Un arbre Ø 50 g6 en acier doit avoir des écarts entre − 25 µm et − 9 µm, soit un diamètre de 49,975 à 49,991 mm. On le contrôle au comparateur, réglé sur un étalon en carbure de 50 mm. Le budget comprend la répétabilité, $u_{\text{rép}} = 0{,}5$ µm, et l'étalon, $u_{\text{étalon}} = 0{,}4$ µm ; on prend $k = 2$.

![Contrôle d'un arbre Ø 50 g6 en acier par comparaison : un comparateur sur colonne est réglé sur un étalon en carbure, puis on mesure l'écart de l'arbre ; deux thermomètres donnent la température de la pièce et de l'étalon](img/inc-montage.svg)

1. Dans l'atelier, à 23 °C ± 2 °C et $\delta$ à ± 0,5 °C, le comparateur lit − 22,5 µm. Calculer la mesure corrigée, $u_c$ et $U$. La pièce est-elle conforme ?
2. Que conclurait-on en oubliant la correction ?
3. En salle de métrologie, à 20 °C ± 0,2 °C et $\delta$ à ± 0,1 °C, on lit − 23,6 µm. Conclure.

**Solution**

1. La correction vaut 1,05 µm : mesure corrigée $- 22{,}5 - 1{,}05 = - 23{,}55$ µm. Avec $u_{\text{therm}} \approx 0{,}41$ µm, $u_c \approx 0{,}76$ µm et $U \approx 1{,}52$ µm. L'intervalle va de − 25,07 à − 22,03 µm : il chevauche la limite − 25 µm. On ne peut prouver ni la conformité ni la non-conformité.

2. Sans correction, l'intervalle va de − 24,02 à − 20,98 µm, entièrement dans la tolérance : on déclarerait à tort la pièce conforme.

3. $u_{\text{therm}} = \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm, $u_c \approx 0{,}64$ µm, $U \approx 1{,}28$ µm. L'intervalle va de − 24,88 à − 22,32 µm, entièrement dans la tolérance : la conformité est prouvée.

::: demonstration

**Données.** Tolérance de − 25 à − 9 µm ; $L \, \Delta\alpha = 0{,}35$ µm par °C ; $L \, \alpha_e = 0{,}25$ µm par °C ; $u_{\text{rép}} = 0{,}5$ µm ; $u_{\text{étalon}} = 0{,}4$ µm ; $k = 2$.

:::: calcul Mesure corrigée dans l'atelier
- [3] On retire la correction thermique de la lecture :

  $$x_{\text{corr}} = x_{\text{lu}} - L \, \Delta\alpha \, (\theta - 20)$$

- [4] $x_{\text{corr}} = - 22{,}5 - 0{,}35 \times 3 = - 23{,}55$ µm.
- [1] La mesure corrigée vaut − 23,55 µm.

::::

:::: calcul Incertitude élargie dans l'atelier
- [3] On compose les quatre contributions :

  $$u_c = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2 + u_{\text{rép}}^2 + u_{\text{étalon}}^2} \qquad U = 2 \, u_c$$

- [4] $u_c = \sqrt{0{,}404^2 + 0{,}072^2 + 0{,}5^2 + 0{,}4^2} = \sqrt{0{,}579} \approx 0{,}76$ µm et $U \approx 1{,}52$ µm.
- [2] Intervalle : de $- 23{,}55 - 1{,}52 = - 25{,}07$ µm à $- 23{,}55 + 1{,}52 = - 22{,}03$ µm.
- [1] L'intervalle chevauche la limite − 25 µm : la décision est impossible.

::::

:::: calcul Lecture sans correction
- [3] On garde la lecture brute avec la même incertitude :

  $$x_{\text{lu}} - U \leq x \leq x_{\text{lu}} + U$$

- [4] $- 22{,}5 - 1{,}52 = - 24{,}02$ µm et $- 22{,}5 + 1{,}52 = - 20{,}98$ µm.
- [1] L'intervalle tient dans la tolérance : la conclusion « conforme » serait fausse.

::::

:::: calcul Mesure en salle de métrologie
- [3] Mêmes relations, avec $u_\theta = 0{,}2 / \sqrt{3}$ et $u_\delta = 0{,}1 / \sqrt{3}$ ; à 20 °C, la correction est nulle.
- [4] $u_{\text{therm}} = \sqrt{(0{,}35 \times 0{,}115)^2 + (0{,}25 \times 0{,}058)^2} \approx 0{,}043$ µm ; $u_c = \sqrt{0{,}043^2 + 0{,}5^2 + 0{,}4^2} \approx 0{,}64$ µm ; $U \approx 1{,}28$ µm.
- [2] Intervalle : de − 24,88 µm à − 22,32 µm.
- [1] L'intervalle tient entièrement dans la tolérance : la conformité est prouvée.

::::

**Conclusion.** Dans l'atelier, la mesure corrigée − 23,55 µm ± 1,52 µm chevauche la limite : on ne peut pas décider. Sans correction, on déclarerait à tort la pièce conforme. En salle, − 23,6 µm ± 1,28 µm prouve la conformité.

:::

```python run
from math import sqrt

tol_min, tol_max = -25, -9                       # écarts en µm
sens_dilatation, sens_etalon = 0.35, 0.25        # L Δα et L α e, en µm par °C
u_rep, u_etalon = 0.5, 0.4                       # en µm

def decision(lecture, theta, borne_theta, borne_delta):
    mesure = lecture - sens_dilatation * (theta - 20)
    u_therm = sqrt((sens_dilatation * borne_theta / sqrt(3))**2 + (sens_etalon * borne_delta / sqrt(3))**2)
    elargie = 2 * sqrt(u_therm**2 + u_rep**2 + u_etalon**2)
    bas, haut = mesure - elargie, mesure + elargie
    verdict = "conforme" if tol_min <= bas and haut <= tol_max else "indécidable"
    print(f"{mesure:.2f} ± {elargie:.2f} µm : de {bas:.2f} à {haut:.2f}, {verdict}")

decision(-22.5, 23, 2, 0.5)     # atelier, corrigé
decision(-22.5, 20, 2, 0.5)     # atelier, correction oubliée
decision(-23.6, 20, 0.2, 0.1)   # salle de métrologie
```

![Décision de conformité de l'arbre Ø 50 g6, écarts de − 25 à − 9 µm : dans l'atelier, mesure corrigée − 23,55 µm, U = 1,52 µm, intervalle de − 25,07 à − 22,03 µm à cheval sur la limite ; sans correction, − 22,5 µm, intervalle de − 24,02 à − 20,98 µm, conformité prouvée à tort ; en salle, − 23,6 µm, U = 1,28 µm, intervalle de − 24,88 à − 22,32 µm, conformité prouvée](img/inc-graphe-ex3.svg)

**Sur le graphe.**

- **La bande verte.** La tolérance g6, de − 25 à − 9 µm.
- **L'intervalle orange.** La mesure corrigée de l'atelier déborde de la bande à gauche : la décision est impossible.
- **L'intervalle rouge.** Sans correction, l'intervalle paraît dans la bande : c'est une fausse conformité.
- **L'intervalle bleu.** En salle, l'incertitude plus petite et la mesure sans correction tiennent dans la bande.
- **Interprétation.** Près d'une limite, la température décide : corriger évite une erreur, la salle de métrologie permet de conclure.

# Ce qu'il faut retenir

- Les cotes se définissent à 20 °C ; en comparaison, seules comptent la différence de matériaux et la différence de températures.
  - $\boldsymbol{\Delta L = L \, \Delta\alpha \, (\theta - 20) + L \, \alpha_e \, \delta}$
- Une grandeur connue seulement entre deux bornes suit la loi rectangulaire.
  - $\boldsymbol{u = \dfrac{a}{\sqrt{3}}}$
- On corrige l'écart connu, puis on compte l'incertitude qui reste.
  - $\boldsymbol{u_{\text{therm}} = \sqrt{\left(L \, \Delta\alpha \, u_\theta\right)^2 + \left(L \, \alpha_e \, u_\delta\right)^2}}$
- Une pièce n'est conforme que si tout l'intervalle de mesure tient dans la tolérance.
  - $\boldsymbol{U = 2 \, u_c}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Corriger une lecture faite hors de 20 °C | $\Delta L = L \Delta\alpha (\theta - 20)$ | Exemple travaillé |
| Transformer une borne en incertitude-type | $u = a / \sqrt{3}$ | Les formules |
| Choisir un étalon | même matériau que la pièce, $\Delta\alpha = 0$ | Exercice 1 |
| Savoir quand mesurer une pièce chaude | $t = \tau \ln(\Delta\theta_0 / \Delta\theta)$ | Exercice 2 |
| Décider de la conformité | intervalle $x \pm U$ dans la tolérance | Exercice 3 |

# Ressources et liens

- [Vidéos : température de référence 20 °C en métrologie (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+temp%C3%A9rature+de+r%C3%A9f%C3%A9rence+20+%C2%B0C+dilatation)
- [Vidéos : incertitude de type B, loi rectangulaire (YouTube)](https://www.youtube.com/results?search_query=incertitude+type+B+loi+rectangulaire+racine+de+3)
- [Vidéos : budget d'incertitude GUM (YouTube)](https://www.youtube.com/results?search_query=budget+incertitude+GUM+m%C3%A9trologie)
- [Vidéos : déclaration de conformité ISO 14253-1 (YouTube)](https://www.youtube.com/results?search_query=ISO+14253-1+conformit%C3%A9+incertitude+de+mesure)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
