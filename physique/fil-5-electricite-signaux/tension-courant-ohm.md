---
id: Timmy-PHY-ELE-TCOU-001
titre: Loi d'Ohm, puissance et énergie électriques
niveau: debutant
classe: Seconde
tags: [seconde, loi d'Ohm, résistance, caractéristique, puissance électrique, énergie, kWh, fusible]
ordre: 2
resume: Une résistance freine le courant. Pour un conducteur ohmique, la tension est proportionnelle à l'intensité, U = R × I, et la caractéristique est une droite qui passe par l'origine. La puissance électrique vaut P = U × I, l'énergie consommée E = P × t, facturée en kWh. Ces relations servent à dimensionner une alimentation et à chiffrer un coût.
---

> **Fil rouge 5 (électricité et signaux)** · **Vient de** : [circuits électriques simples](circuits-electriques-simples.md) (3ème) · outil maths : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) · **Sert à** : [capteurs et mesure](capteurs-mesure.md) (1ère), puis les [moteurs électriques](electromecanique-moteurs.md) (BUT)

# Ce que la notion représente

**Place dans les programmes.** Le programme de physique-chimie de Seconde (2019), partie « Signaux et capteurs », étudie la caractéristique tension-courant d'un dipôle, la résistance, les systèmes à comportement de type ohmique (ce cours dit « conducteur ohmique ») et la loi d'Ohm. La puissance et l'énergie électriques n'y sont pas des notions nouvelles : ce programme les range parmi les notions abordées au collège, où le cycle 4 étudie la relation $P = U \times I$ et la relation entre l'énergie, la puissance et la durée. Ce cours les rappelle pour les appliquer à l'atelier ; dans la voie générale, l'enseignement de spécialité de physique-chimie de Première les reprend (bilan de puissance dans un circuit, effet Joule, rendement).

## La résistance freine le courant

<!-- zone-niveau resistance : 3ème → Seconde -->
::: niveau 3ème
Au collège, on mesure l'intensité du courant avec un ampèremètre branché en série, et la tension avec un voltmètre branché en dérivation. Branchons la même pile de 12 V sur deux résistances différentes. Avec une résistance de 10 Ω, l'ampèremètre indique 1,2 A ; avec une résistance de 40 Ω, il n'indique plus que 0,3 A. La résistance est 4 fois plus grande, et l'intensité 4 fois plus faible : $1{,}2 \div 4 = 0{,}3$.

La **résistance**, notée $R$, se mesure en **ohms** (symbole Ω), par exemple avec un ohmmètre, l'appareil qui la mesure directement. Elle dit à quel point un dipôle s'oppose au passage du courant : plus elle est grande, plus l'intensité est faible quand on garde la même tension.
:::

::: niveau Seconde
Branchons la même pile de 12 V sur deux résistances différentes. Avec 10 Ω, l'ampèremètre indique 1,2 A ; avec 40 Ω, il n'indique plus que 0,3 A. La **résistance**, notée $R$ et mesurée en **ohms** (Ω), dit à quel point un dipôle s'oppose au passage du courant : plus elle est grande, plus l'intensité est faible pour une même tension.
:::

![Même tension de 12 V sur une résistance de 10 Ω (1,2 A) et sur une résistance de 40 Ω (0,3 A)](img/ohm-resistance.svg)

::: facile
Une **résistance** freine le courant.
Elle se mesure en ohms, avec le symbole Ω.
Avec la même pile, une grande résistance laisse passer peu de courant.
Une petite résistance laisse passer beaucoup de courant.
:::

## La caractéristique d'un dipôle

<!-- zone-niveau caracteristique : 3ème → Seconde -->
::: niveau 3ème
Au collège, la loi d'Ohm relie la tension $U$ aux bornes d'une résistance et l'intensité $I$ du courant qui la traverse : $U = R \times I$. Exemple du cours : une résistance de 60 Ω. On fait passer plusieurs courants et on mesure chaque fois la tension.

| Intensité $I$ (A) | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 |
|---|---|---|---|---|---|
| Tension $U$ (V) | 6 | 12 | 18 | 24 | 30 |

C'est un tableau de proportionnalité : dans chaque colonne, $U \div I = 60$, par exemple $24 \div 0{,}4 = 60$. Le coefficient de proportionnalité est la résistance, 60 Ω. Si l'on place ces points dans un repère, avec $I$ sur l'axe horizontal et $U$ sur l'axe vertical, ils sont alignés sur une **droite qui passe par l'origine**, comme la représentation graphique d'une fonction linéaire en mathématiques. Ce graphique de $U$ en fonction de $I$ s'appelle la **caractéristique** du dipôle, et un dipôle dont la caractéristique est une droite passant par l'origine s'appelle un **conducteur ohmique**. Ces deux mots ne sont pas au programme de 3e : ils viennent en Seconde, où l'on trace et exploite la caractéristique d'un dipôle.

Une lampe à filament ne se comporte pas ainsi : ses points ne sont pas alignés, et $U \div I$ change d'une mesure à l'autre, car son filament chauffe et sa résistance change. La relation $U = R \times I$, avec une résistance qui ne change pas, ne s'applique pas à la lampe.
:::

::: niveau Seconde
Pour connaître un dipôle, on trace sa **caractéristique** : on mesure la tension $U$ à ses bornes pour plusieurs intensités $I$, puis on trace $U$ en fonction de $I$.

Pour une résistance, les points sont alignés sur une **droite qui passe par l'origine** : la tension est proportionnelle à l'intensité. On dit que c'est un **conducteur ohmique**, et le coefficient de proportionnalité est sa résistance. Pour une lampe à filament, la courbe n'est pas une droite : la lampe n'est pas un conducteur ohmique, car son filament chauffe et sa résistance change.
:::

![Caractéristiques U en fonction de I : droite passant par l'origine pour une résistance de 60 Ω, courbe pour une lampe à filament](img/ohm-caract.svg)

Le schéma suivant résume la démarche.

```mermaid
flowchart TB
    A["Mesurer U et I<br/>pour plusieurs points"] --> B["Tracer U<br/>en fonction de I"]
    B --> C["Droite par l'origine :<br/>conducteur ohmique"]
    B --> D["Courbe :<br/>dipôle non ohmique"]
    C --> E["Pente = résistance R<br/>U = R × I"]
```

> **À retenir** : pour un conducteur ohmique, $U = R \times I$. La caractéristique est une droite qui passe par l'origine, et sa pente est la résistance.

::: facile
On mesure la tension et le courant plusieurs fois.
On place les points sur un graphique.
Pour une résistance, les points forment une droite.
Cette droite part de zéro.
La pente de la droite est la résistance.
:::

## Puissance et énergie

<!-- zone-niveau puissance-energie : 3ème → Seconde -->
::: niveau 3ème
Un appareil électrique convertit de l'énergie : une étuve chauffe, un moteur fait tourner une broche. La **puissance**, notée $P$ et mesurée en **watts** (W), dit à quel rythme il convertit cette énergie. Au collège, on la calcule à partir de la tension et de l'intensité : $P = U \times I$. Exemple du cours : une étuve de séchage reçoit 230 V et 4,2 A, donc $P = 230 \times 4{,}2 = 966$ W.

L'**énergie** consommée, notée $E$, dépend de la puissance et de la durée de fonctionnement : $E = P \times t$. Avec la puissance en watts et la durée en secondes, l'énergie est en joules (J) ; avec la durée en heures, elle est en wattheures (Wh). L'étuve qui fonctionne 2,5 h consomme $966 \times 2{,}5 = 2\,415$ Wh. Comme 1 kWh = 1 000 Wh, cela fait 2,415 **kilowattheures** (kWh) : c'est l'unité du compteur électrique, et le fournisseur facture l'énergie au kWh.
:::

::: niveau Seconde
Un appareil électrique convertit de l'énergie : une étuve chauffe, un moteur fait tourner une broche. La **puissance**, notée $P$ et mesurée en **watts** (W), dit à quel rythme il convertit cette énergie. L'**énergie** consommée, notée $E$, dépend de la puissance et de la durée de fonctionnement. Le compteur électrique la mesure en **kilowattheures** (kWh), et le fournisseur la facture au kWh.
:::

::: facile
La **puissance** dit à quelle vitesse un appareil utilise l'énergie.
Elle se mesure en watts, avec le symbole W.
Plus l'appareil marche longtemps, plus il consomme d'énergie.
Le compteur mesure l'énergie en kilowattheures, avec le symbole kWh.
:::

# Les formules

## La loi d'Ohm

Pour un conducteur ohmique de résistance $R$, traversé par un courant d'intensité $I$ :

$$U = R \times I$$

$U$ est en volts (V), $R$ en ohms (Ω) et $I$ en ampères (A).

**Ce que cela représente.**

- **Données.** Une bobine de résistance 60 Ω, alimentée en 24 V.
- **Méthode.** On isole l'intensité : $I = U / R$.
- **Résultat.** L'intensité vaut $I = U / R = 24 \div 60 = 0{,}4$ A.
- **Interprétation.** À tension fixée, l'intensité est inversement proportionnelle à la résistance : une résistance 4 fois plus grande laisse passer un courant 4 fois plus faible.

## Puissance et énergie électriques

La puissance reçue par un appareil, et l'énergie qu'il consomme pendant une durée $t$, valent :

$$P = U \times I$$

$$E = P \times t$$

$P$ est en watts (W). L'énergie est en joules (J) avec $t$ en secondes, ou en kilowattheures (kWh) avec $P$ en kW et $t$ en heures :

$$1 \text{ kWh} = 1\,000 \text{ W} \times 3\,600 \text{ s} = 3{,}6 \times 10^6 \text{ J}$$

**Ce que cela représente.**

- **Données.** Une étuve de séchage reçoit 230 V et 4,2 A pendant 2,5 h.
- **Méthode.** On calcule la puissance, puis on la multiplie par la durée, en kW et en heures.
- **Résultat.** La puissance vaut $P = U \times I = 230 \times 4{,}2 = 966$ W, et l'énergie $E = P \times t = 0{,}966 \times 2{,}5 = 2{,}415$ kWh.
- **Interprétation.** Le kWh est l'unité de la facture : il correspond à un appareil de 1 000 W qui fonctionne pendant une heure.

![De la puissance à l'énergie : 230 V × 4,2 A = 966 W ; 0,966 kW × 2,5 h = 2,415 kWh ; 1 kWh = 3,6 × 10⁶ J](img/ohm-puissance.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $U$ | tension, en volts (V) | 24 V pour une bobine d'électrovanne |
| $I$ | intensité, en ampères (A) | 0,4 A dans cette bobine |
| $R$ | résistance, en ohms (Ω) | 60 Ω pour la bobine |
| $P$ | puissance, en watts (W) | 966 W pour une étuve de séchage |
| $E$ | énergie, en joules (J) ou en kWh | 2,415 kWh en 2,5 h |
| $t$ | durée, en secondes (s) ou en heures (h) | 2,5 h de fonctionnement |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Circuits série et<br/>dérivation (3ème)"] --> N["Loi d'Ohm et<br/>puissance (2nde)"]
    M["Calcul littéral<br/>(maths)"] --> N
    N --> K["Capteurs et<br/>mesure (1ère)"]
    N --> E["Énergie et<br/>puissance (fil 3)"]
    K --> B["Moteurs<br/>électriques (BUT)"]
    click C href "circuits-electriques-simples.md"
    click M href "../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md"
    click K href "capteurs-mesure.md"
    click E href "../fil-3-energie-puissance/puissance-rendement.md"
    click B href "electromecanique-moteurs.md"
```

En 3ème, les [lois des montages](circuits-electriques-simples.md) disaient quelle grandeur est commune et laquelle se partage. La loi d'Ohm ajoute le comportement de chaque résistance : connaissant deux grandeurs parmi $U$, $R$ et $I$, on trouve la troisième en [isolant l'inconnue](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md).

Les [capteurs](capteurs-mesure.md) résistifs utilisent cette loi : leur résistance change avec la température ou la lumière. Le programme de Seconde les fait utiliser dès cette année : on mesure une grandeur avec un capteur résistif grâce à sa courbe d'étalonnage. Le cours de Première sur la chaîne de mesure les reprend. La puissance électrique rejoint la [puissance et le rendement](../fil-3-energie-puissance/puissance-rendement.md) du fil 3, et le cours de BUT sur le [moteur électrique](electromecanique-moteurs.md) montre comment le moteur convertit cette puissance en puissance mécanique.

# Exemple travaillé

**Une étuve de séchage est installée au fond de l'atelier.** Elle est alimentée en 230 V par un long câble dont la résistance, aller et retour, vaut 1,5 Ω. L'étuve absorbe un courant de 4 A. On cherche la tension que reçoit l'étuve et la puissance perdue dans le câble.

**Étape 1, calculer la chute de tension dans le câble.** Le câble se comporte comme une résistance de 1,5 Ω traversée par 4 A :

$$U_{\text{câble}} = R_{\text{câble}} \times I = 1{,}5 \times 4 = 6 \text{ V}$$

**Étape 2, en déduire la tension de l'étuve.** Le câble et l'étuve sont en série : les tensions s'additionnent.

$$U_{\text{étuve}} = U - U_{\text{câble}} = 230 - 6 = 224 \text{ V}$$

**Étape 3, calculer les puissances.** La puissance perdue dans le câble vaut $P_{\text{câble}} = U_{\text{câble}} \times I = 6 \times 4 = 24$ W, celle reçue par l'étuve $P_{\text{étuve}} = U_{\text{étuve}} \times I = 224 \times 4 = 896$ W.

**Étape 4, vérifier.** La source fournit $P = U \times I = 230 \times 4 = 920$ W, et $P_{\text{câble}} + P_{\text{étuve}} = 24 + 896 = 920$ W ✓ : la puissance se conserve. Les 24 W perdus chauffent le câble.

![Étuve alimentée en 230 V par un câble de 1,5 Ω : 6 V de chute dans le câble, 224 V pour l'étuve ; 920 W fournis, 24 W perdus dans le câble, 896 W reçus par l'étuve](img/ohm-graphe-ex.svg)

**Sur le schéma.**

- **Le circuit.** Le câble, dessiné comme une résistance rouge, est en série avec l'étuve : il prend 6 V sur les 230 V.
- **Les barres.** La source fournit 920 W ; le câble en perd 24 W, l'étuve en reçoit 896 W.
- **Interprétation.** Un câble trop long ou trop fin a une résistance plus grande : la chute de tension et les pertes augmentent. C'est pourquoi on choisit la section des câbles selon l'intensité et la longueur.

# Pièges classiques

> **Piège classique** : appliquer $U = R \times I$ à n'importe quel dipôle. La loi d'Ohm ne vaut que pour un conducteur ohmique, dont la caractéristique est une droite par l'origine. Une lampe à filament ou un moteur ne la suivent pas.

> **Piège n°2** : mélanger les unités de l'énergie. Avec $P$ en watts et $t$ en secondes, $E$ est en joules ; avec $P$ en kilowatts et $t$ en heures, $E$ est en kWh. 966 W pendant 2,5 h donnent $0{,}966 \times 2{,}5 = 2{,}415$ kWh, et non 2 415 kWh : $966 \times 2{,}5 = 2\,415$ est le résultat en wattheures.

> **Piège n°3** : oublier que les intensités s'additionnent en dérivation. Une alimentation qui fournit plusieurs appareils en dérivation débite la **somme** de leurs intensités : c'est elle qu'on compare au calibre du fusible.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La bobine de l'électrovanne

Une électrovanne pneumatique possède une bobine de résistance 60 Ω, alimentée en 24 V. On la considère comme un conducteur ohmique.

1. Calculer l'intensité du courant qui traverse la bobine.
2. Calculer la puissance reçue par la bobine.

**Solution**

1. On isole l'intensité dans la loi d'Ohm :

   $$I = \frac{U}{R} = \frac{24}{60} = 0{,}4 \text{ A}$$

2. La puissance vaut $P = U \times I = 24 \times 0{,}4 = 9{,}6$ W.

::: demonstration

**Données.** $U = 24$ V ; $R = 60$ Ω ; la bobine est un conducteur ohmique.

**On cherche.** L'intensité $I$ qui traverse la bobine et la puissance $P$ qu'elle reçoit.

**Raisonnement.** Démonstration directe : des données au résultat, par la loi d'Ohm puis la relation $P = U \times I$.

**Intensité.**

:::: calcul Intensité dans la bobine
- [3] On écrit la loi d'Ohm :

  $$U = R \times I$$

- [4] On divise les deux membres par $R$, qui n'est pas nul ($R = 60$ Ω) : $I = U / R$.
- [1] Application numérique :

  $$I = \frac{24}{60} = 0{,}4 \text{ A}$$

::::

**Puissance.**

:::: calcul Puissance de la bobine
- [3] On écrit la puissance électrique :

  $$P = U \times I$$

- [4] La tension est en volts et l'intensité en ampères : la puissance sera en watts.
- [1] Application numérique :

  $$P = 24 \times 0{,}4 = 9{,}6 \text{ W}$$

::::

**Vérification.** $R \times I = 60 \times 0{,}4 = 24$ V ✓

**Conclusion.** La bobine est traversée par 0,4 A et reçoit 9,6 W.

:::

```python run
U = 24        # tension d'alimentation, en V
R = 60        # résistance de la bobine, en ohms
I = U / R
P = U * I
print(f"intensité : I = {I:.1f} A")
print(f"puissance : P = {P:.1f} W")
```

![Caractéristique de la bobine de 60 Ω : sous 24 V, l'intensité vaut 0,4 A, et la puissance 9,6 W](img/ohm-graphe-ex1.svg)

**Sur le graphe.**

- **La droite violette.** C'est la caractéristique de la bobine : une droite qui passe par l'origine, de pente 60 Ω.
- **Le point orange.** Sous 24 V, on lit 0,4 A sur l'axe horizontal.
- **Interprétation.** La caractéristique permet de lire l'intensité pour n'importe quelle tension, sans calcul.

## Exercice 2 — Le coût de l'étuve

Une étuve de séchage reçoit une tension de 230 V et un courant de 4,2 A. Elle fonctionne 2,5 h par jour. Le kWh coûte 0,25 €.

1. Calculer la puissance de l'étuve, puis sa résistance.
2. Calculer l'énergie consommée chaque jour, en kWh.
3. Calculer le coût journalier.

**Solution**

1. La puissance vaut $P = 230 \times 4{,}2 = 966$ W. La résistance vaut :

   $$R = \frac{U}{I} = \frac{230}{4{,}2} \approx 54{,}8 \text{ Ω}$$

2. En kW et en heures :

   $$E = 0{,}966 \times 2{,}5 = 2{,}415 \text{ kWh}$$

3. Le coût vaut $2{,}415 \times 0{,}25 \approx 0{,}60$ € par jour.

::: demonstration

**Données.** $U = 230$ V ; $I = 4{,}2$ A ; $t = 2{,}5$ h ; prix : $p = 0{,}25$ € le kWh ; l'étuve chauffe par une résistance, considérée comme un conducteur ohmique.

**On cherche.** La puissance $P$, la résistance $R$, l'énergie $E$ consommée en un jour et son coût $C$.

**Raisonnement.** Démonstration directe : des données au coût, par $P = U \times I$, la loi d'Ohm, puis $E = P \times t$.

**Puissance et résistance.** $P = U \times I = 230 \times 4{,}2 = 966$ W. La loi d'Ohm $U = R \times I$, divisée par $I$ qui n'est pas nul, donne $R = U / I = 230 \div 4{,}2 \approx 54{,}8$ Ω.

**Énergie.**

:::: calcul Énergie consommée en une journée
- [3] On écrit l'énergie électrique :

  $$E = P \times t$$

- [4] Pour obtenir des kWh, on exprime la puissance en kW : $966 \text{ W} = 0{,}966$ kW, et la durée en heures.
- [1] Application numérique :

  $$E = 0{,}966 \times 2{,}5 = 2{,}415 \text{ kWh}$$

::::

**Vérification en joules.** $E = 966 \times 2{,}5 \times 3\,600 = 8\,694\,000$ J, et $8\,694\,000 \div 3\,600\,000 = 2{,}415$ kWh ✓

**Coût.** Le coût est l'énergie multipliée par le prix du kWh : $C = E \times p = 2{,}415 \times 0{,}25 = 0{,}60375 \approx 0{,}60$ €.

**Conclusion.** L'étuve reçoit 966 W et sa résistance vaut ≈ 54,8 Ω ; elle consomme 2,415 kWh par jour, pour un coût de ≈ 0,60 €.

:::

```python run
U = 230             # tension, en V
I = 4.2             # intensité, en A
duree_h = 2.5       # durée de fonctionnement, en heures
prix_kwh = 0.25     # prix du kWh, en euros
W_PAR_KW = 1000      # 1 kW = 1 000 W
P = U * I
R = U / I
P_kw = P / W_PAR_KW
E_kwh = P_kw * duree_h
cout = E_kwh * prix_kwh
print(f"puissance : {P:.0f} W ; résistance : R ≈ {R:.1f} ohms")
print(f"énergie : {E_kwh:.3f} kWh ; coût ≈ {cout:.2f} €")
```

![Énergie consommée par l'étuve en fonction de la durée : 2,415 kWh au bout de 2,5 h, soit ≈ 0,60 €](img/ohm-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** L'énergie est proportionnelle à la durée ; la pente est la puissance, 0,966 kW.
- **Le point orange.** Au bout de 2,5 h, on lit 2,415 kWh.
- **Interprétation.** Un coût de ≈ 60 centimes par jour, c'est peu pour une étuve ; sur une année et pour tout un atelier, cela devient un vrai poste de dépense.

## Exercice 3 — L'alimentation des capteurs (exercice pivot : dimensionner une alimentation)

Une alimentation de 24 V, protégée par un fusible de 1 A, alimente douze capteurs identiques branchés **en dérivation**. Chaque capteur consomme 0,05 A.

![Alimentation 24 V protégée par un fusible de 1 A ; douze capteurs identiques de 0,05 A en dérivation](img/ohm-montage.svg)

1. Quelle tension reçoit chaque capteur ? Calculer l'intensité qui traverse le fusible.
2. Le fusible tient-il ? Calculer la marge, en pourcentage du calibre du fusible.
3. Calculer la puissance fournie par l'alimentation.
4. Combien de capteurs peut-on brancher au plus sur cette alimentation ?

**Solution**

1. En dérivation, chaque capteur reçoit la tension de l'alimentation, 24 V. Les intensités s'additionnent :

   $$I = 12 \times 0{,}05 = 0{,}6 \text{ A}$$

2. $0{,}6 < 1$ : le fusible tient. La marge vaut $(1 - 0{,}6) \div 1 \times 100 = 40$ %.

3. La puissance vaut $P = 24 \times 0{,}6 = 14{,}4$ W.

4. Le fusible accepte 1 A, et chaque capteur demande 0,05 A : $1 \div 0{,}05 = 20$ capteurs au plus. En pratique, on garde une marge et on reste en dessous.

::: demonstration

**Données.** $U = 24$ V ; calibre du fusible : $I_{\text{f}} = 1$ A ; 12 capteurs identiques en dérivation, de $I_1 = 0{,}05$ A chacun.

**On cherche.** La tension de chaque capteur, l'intensité $I$ dans le fusible, la marge, la puissance $P$ et le nombre maximal $n_{\text{max}}$ de capteurs.

**Raisonnement.** Démonstration directe : des données au résultat, par les lois des circuits en dérivation, puis $P = U \times I$.

**Tension.** En dérivation, la tension est la même aux bornes de chaque branche : chaque capteur reçoit $U = 24$ V.

**Intensité totale.**

:::: calcul Intensité dans le fusible
- [3] En dérivation, l'intensité de la branche principale est la somme des intensités des branches :

  $$I = I_1 + I_2 + \dots + I_{12}$$

- [4] Les capteurs sont identiques : $I = 12 \times I_1 = 12 \times 0{,}05$.
- [1] Application numérique :

  $$I = 0{,}6 \text{ A}$$

::::

**Marge.** Or $0{,}6 < 1$ : le fusible tient. La marge est l'écart au calibre, rapporté au calibre :

$$\frac{I_{\text{f}} - I}{I_{\text{f}}} \times 100 = \frac{1 - 0{,}6}{1} \times 100 = 40 \text{ \%}$$

**Puissance.** $P = U \times I = 24 \times 0{,}6 = 14{,}4$ W.

**Nombre maximal de capteurs.**

:::: calcul Nombre maximal de capteurs
- [3] L'intensité totale vaut $n \times 0{,}05$ ; elle doit rester au plus égale au calibre du fusible :

  $$n \times 0{,}05 \le 1$$

- [4] On divise les deux membres par 0,05, qui est positif : le sens de l'inégalité ne change pas.

  $$n \le \frac{1}{0{,}05} = 20$$

- [1] Le nombre $n$ est un entier au plus égal à 20, donc le nombre maximal de capteurs vaut :

  $$n_{\text{max}} = 20$$

::::

**Conclusion.** Chaque capteur reçoit 24 V ; les douze capteurs demandent 0,6 A, sous le calibre de 1 A, avec 40 % de marge ; l'alimentation fournit 14,4 W et ne peut pas alimenter plus de 20 capteurs.

:::

```python run
import math

U = 24              # tension de l'alimentation, en V
calibre = 1.0       # calibre du fusible, en A
I_capteur = 0.05    # intensité d'un capteur, en A
n = 12              # nombre de capteurs
POURCENT = 100       # pour exprimer la marge en %
TOLERANCE = 1e-9     # absorbe l'erreur d'arrondi des flottants (1 / 0.05)
I_total = n * I_capteur
marge = (calibre - I_total) / calibre * POURCENT
P = U * I_total
n_max = math.floor(calibre / I_capteur + TOLERANCE)   # n × 0,05 ≤ 1
print(f"intensité totale : {I_total:.1f} A, marge : {marge:.0f} %")
print(f"puissance : {P:.1f} W")
print(f"nombre maximal de capteurs : {n_max}")
```

![Intensité demandée selon le nombre de capteurs : 0,6 A pour 12 capteurs, sous le fusible de 1 A, atteint à 20 capteurs](img/ohm-graphe-ex3.svg)

**Sur le graphe.**

- **La droite bleue.** Chaque capteur ajouté augmente l'intensité de 0,05 A.
- **Le point vert.** Avec 12 capteurs, l'intensité vaut 0,6 A, sous la ligne rouge.
- **La ligne rouge.** C'est le calibre du fusible, 1 A : elle est atteinte à 20 capteurs.
- **Interprétation.** Avant d'ajouter un capteur sur une machine, l'électricien fait ce compte : sinon le fusible fond et toute la ligne s'arrête.

# Ce qu'il faut retenir

- La résistance, en ohms, freine le courant. Pour un conducteur ohmique, la caractéristique est une droite par l'origine.
  - $\boldsymbol{U = R \times I}$
- La puissance électrique dit à quel rythme un appareil convertit l'énergie.
  - $\boldsymbol{P = U \times I}$
- L'énergie consommée dépend de la puissance et de la durée ; on la facture en kWh.
  - $\boldsymbol{E = P \times t}$
  - $\boldsymbol{1 \text{ kWh} = 3{,}6 \times 10^6 \text{ J}}$
- En dérivation, l'alimentation fournit la somme des intensités des branches : c'est elle qu'on compare au fusible.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver une intensité | $I = U / R$ | Exercice 1 |
| Trouver une résistance | $R = U / I$, ou pente de la caractéristique | Exercice 2 |
| Calculer une chute de tension dans un câble | $U = R \times I$ | Exemple travaillé |
| Calculer une puissance | $P = U \times I$ | Les formules |
| Calculer une énergie facturée | $E = P \times t$, en kW et en heures | Exercice 2 |
| Vérifier un fusible | somme des intensités des branches ≤ calibre | Exercice 3 |

# Ressources et liens

- [Vidéos : la loi d'Ohm, Seconde (YouTube)](https://www.youtube.com/results?search_query=loi+d%27Ohm+seconde)
- [Vidéos : tracer la caractéristique d'un dipôle (YouTube)](https://www.youtube.com/results?search_query=caract%C3%A9ristique+tension+intensit%C3%A9+dip%C3%B4le)
- [Vidéos : puissance et énergie électriques, kWh (YouTube)](https://www.youtube.com/results?search_query=puissance+%C3%A9nergie+%C3%A9lectrique+kWh)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
