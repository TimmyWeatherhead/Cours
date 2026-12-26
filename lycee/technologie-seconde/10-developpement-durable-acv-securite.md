---
id: Timmy-TEC-2DE-DDUR-001
titre: Développement durable, ACV et sécurité des systèmes automatisés
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, développement durable, ACV, ISO 14040, bilan carbone, économie circulaire, sécurité, EN ISO 12100, EN ISO 13850, ISO 13849-1, catégorie d'arrêt, énergie cinétique]
ordre: 10
resume: L'ACV (ISO 14040) somme les impacts d'un produit sur tout son cycle de vie : fabrication, usage, fin de vie (recyclage = crédit). On calcule un bilan carbone en kg CO₂ éq (E × FE, avec 1 kWh = 3,6 MJ). Côté sécurité, l'EN ISO 12100 analyse le risque, l'EN ISO 13850 traite de l'arrêt d'urgence et l'ISO 13849-1 les niveaux de performance PL. On calcule l'énergie cinétique Ec = ½ m v² et la distance de freinage d = v²/(2a). Fil rouge : un bilan partiel de 594,4 kg CO₂ éq sur 10 ans ; arrêt du convoyeur sur 61 mm environ.
---

> **Fil rouge 2 (grandeurs & mesures SI) et 5** · **Vient de** : [objet, innovation, écoconception](01-objet-technique-innovation-ecoconception.md) · [automatique : Grafcet, API](04-automatique-grafcet-api-scrutation.md) · [matériaux avancés](08-materiaux-avances-choix-multicritere.md) · [gestion de projet industriel](09-gestion-projet-industriel.md) · [l'objet et le besoin en 3e](../../college/technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) · [l'énergie en 3e](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · thème « Mouvement et interactions » : vitesse et mouvement ; conversions d'unités d'énergie

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». L'énergie cinétique $E_c = \frac{1}{2} m v^2$ est étudiée en première. Les normes de sécurité sont reprises en STI2D et en BUT.

**À la fin de ce cours, vous saurez :**

- citer les quatre étapes d'une analyse du cycle de vie ;
- calculer un bilan carbone (exercices 1, 2 et 3) ;
- calculer une énergie cinétique (exercice 4) ;
- calculer une distance d'arrêt complète (exercices 5 et 6) ;
- distinguer catégorie d'arrêt et niveau de performance (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'ACV somme les impacts du cycle de vie

L'**analyse du cycle de vie (ACV, ISO 14040/14044)** suit le produit de la **matière première** à la **fin de vie**, en 4 étapes. On définit les objectifs, on fait l'**inventaire** des flux, on évalue les impacts, puis on interprète. L'impact sur le climat s'exprime en kg CO₂ éq.

L'**économie circulaire** valorise le **réemploi**, la **réparation** et le **recyclage** (compté ici comme un **crédit**, c'est-à-dire un impact évité).

::: facile
L'ACV (analyse du cycle de vie) additionne fabrication + usage + fin de vie.
Le recyclage peut faire baisser le bilan.
On exprime le climat en kg CO₂ (dioxyde de carbone) éq.
L'usage pèse souvent lourd pour une machine.
:::

## La sécurité des systèmes automatisés

La **sécurité** d'un système automatisé commence par l'analyse des risques (norme **EN ISO 12100**). La norme **ISO 13849-1** donne ensuite un niveau de performance, noté PL, de a à e, aux commandes de sécurité.

Il existe trois **catégories d'arrêt** : 0 (coupure immédiate), 1 (ralentissement contrôlé puis coupure), 2 (arrêt contrôlé, énergie maintenue). L'**arrêt d'urgence** (norme EN ISO 13850) n'accepte que les catégories 0 et 1. 

On calcule l'**énergie cinétique** $E_c = \frac{1}{2} m v^2$ à dissiper et la **distance d'arrêt** $d = v^2/(2a)$.

![Quatre barres en kg CO₂ éq : fabrication du châssis 62,8, usage 578,7, recyclage moins 47,1, total 594,4 ; le bilan est partiel, car le robot et l'automate manquent en fabrication](img/10-acv-cellule.svg)

::: facile
Une machine met du temps à s'arrêter.
Pendant ce temps, elle avance encore.
On calcule cette distance avant de placer les protections.
Plus la machine est rapide, plus on s'éloigne.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Impact ACV | $M$ | $M = \sum_{postes} \text{flux} \times FE$ | kg CO₂ éq |
| Émissions d'usage | $M$ | $M = E \times FE$ (E en kWh, FE en kg/kWh) | kg CO₂ éq |
| Conversion | — | $1\,\text{kWh} = 3{,}6\,\text{MJ}$ ; $FE_{MJ} = FE_{kWh}/3{,}6$ | — |
| Énergie cinétique | $E_c$ | $E_c = \dfrac{1}{2} m v^2$ | J |
| Distance de freinage | $d$ | $d = \dfrac{v^2}{2 a}$ | m |
| Temps de freinage | $t$ | $t = \dfrac{v}{a}$ | s |
| Distance pendant T_r | $d_r$ | $d_r = v \times T_r$ | m |
| Distance d'arrêt complète | $d_{tot}$ | $d_{tot} = v \times T_r + \dfrac{v^2}{2 a}$ | m |

## Le regard du Système international

- Le **kg CO₂ éq** est une unité d'impact environnemental, **hors SI** : on ne la convertit pas en joules, on la somme par poste. L'énergie, elle, est en SI : $1\,\text{J} = 1\,\text{kg·m}^2\text{/s}^2$, $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J} = 3{,}6\,\text{MJ}$. Le FE se donne en kg CO₂ éq/kWh **ou** kg CO₂ éq/MJ : $FE_{MJ} = FE_{kWh}/3{,}6$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $E_c = \frac{1}{2} m v^2$ | kg × (m/s)² = kg·m²/s² | J ✓ |
| $d = v^2/(2a)$ | (m/s)² / (m/s²) | m ✓ |
| $t = v/a$ | (m/s)/(m/s²) | s ✓ |
| $M = E \times FE$ | kWh × kg/kWh | kg CO₂ éq ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Écoconception (ch. 1)"] --> B["ACV (ch. 10)"]
    C["Automatique (ch. 4)"] --> D["Sécurité (ch. 10) :<br/>arrêt, catégories, PL"]
    E["Matériaux (ch. 8)"] --> B
    F["Projet (ch. 9)"] --> B
```

Tous les chapitres convergent ici. L'énergie du chapitre 1 (84,48 kWh/an) et l'acier du chapitre 8 (31,4 kg) servent au bilan carbone. Le temps de réponse du chapitre 4 (17 ms) sert à la sécurité.

# Exemple travaillé

**Quel bilan carbone sur 10 ans pour la cellule, et quelle distance d'arrêt pour le convoyeur ?** Les facteurs d'émission sont des valeurs d'exemple. En fabrication, on ne compte que le châssis : il manque le robot, les moteurs et l'automate. Fabrication : châssis en acier de $31{,}4\,\text{kg}$, facteur $2{,}0\,\text{kg CO}_2\text{ éq/kg}$.

Usage : convoyeur $84{,}48\,\text{kWh/an}$ (chapitre 1) + robot/automate/IHM $500\,\text{W}$ en moyenne, $8\,\text{h/j}$, $220\,\text{j/an}$ ; $FE = 0{,}06\,\text{kg CO}_2\text{ éq/kWh}$. Fin de vie : recyclage de l'acier, crédit $-1{,}5\,\text{kg CO}_2\text{ éq/kg}$. Arrêt du convoyeur : masse $m = 25\,\text{kg}$ à $v = 0{,}30\,\text{m/s}$, décélération $a = 0{,}8\,\text{m/s}^2$. Calculer le bilan ACV, l'énergie cinétique, la distance et le temps d'arrêt.

**Étape 1, le poste fabrication.** $M_{fab} = 31{,}4 \times 2{,}0 = 62{,}8\,\text{kg CO}_2\text{ éq}$.

**Étape 2, le poste usage sur 10 ans.** Énergie annuelle : convoyeur $84{,}48\,\text{kWh}$ + robot $0{,}5 \times 8 \times 220 = 880\,\text{kWh}$ → $E_{an} = 964{,}48\,\text{kWh}$. Sur 10 ans : $E = 9644{,}8\,\text{kWh}$. Émissions : $M_{us} = 9644{,}8 \times 0{,}06 = 578{,}688\,\text{kg CO}_2\text{ éq}$. Contrôle par l'autre chemin (en MJ) : $E = 9644{,}8 \times 3{,}6 = 34\,721{,}28\,\text{MJ}$ ; $FE_{MJ} = 0{,}06/3{,}6 = 0{,}016667\,\text{kg/MJ}$ ; $M_{us} = 34\,721{,}28 \times 0{,}016667 = 578{,}688\,\text{kg}$ ✓.

**Étape 3, le poste fin de vie et le total.** Crédit recyclage : $M_{fdv} = 31{,}4 \times (-1{,}5) = -47{,}1\,\text{kg CO}_2\text{ éq}$. Total : $M = 62{,}8 + 578{,}688 - 47{,}1 = 594{,}388 \approx 594{,}4\,\text{kg CO}_2\text{ éq}$ sur 10 ans, soit $59{,}4\,\text{kg/an}$. L'usage pèse $578{,}7/594{,}4 \approx 97\,\%$ de ce bilan partiel. Avec la fabrication du robot, sa part serait plus petite.

**Étape 4, l'énergie cinétique et la distance d'arrêt.** $E_c = \frac{1}{2} \times 25 \times 0{,}30^2 = 1{,}125\,\text{J}$. Contrôle : $F = m a = 25 \times 0{,}8 = 20\,\text{N}$ ; $d = v^2/(2a) = 0{,}09/1{,}6 = 0{,}05625\,\text{m}$ ; $W = F \times d = 20 \times 0{,}05625 = 1{,}125\,\text{J}$ ✓. Donc $d = 5{,}6\,\text{cm}$ et $t = v/a = 0{,}30/0{,}8 = 0{,}375\,\text{s}$ (contrôle : aire du triangle $v \, t/2 = 0{,}30 \times 0{,}375/2 = 0{,}05625\,\text{m}$ ✓).

**Étape 5, la distance d'arrêt complète.** Pendant le temps de réponse $T_r = 17\,\text{ms}$ (chapitre 4), le carton avance encore de $0{,}30 \times 0{,}017 = 5{,}1\,\text{mm}$. En tout : $5{,}1 + 56{,}25 \approx 61\,\text{mm}$. Ralentir puis couper l'énergie est un arrêt de catégorie **1**.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m_acier, FE_fab = 31.4, 2.0
M_fab = m_acier * FE_fab
E_an = 84.48 + 0.5 * 8 * 220
E_10 = E_an * 10
M_us = E_10 * 0.06
M_us2 = E_10 * 3.6 * (0.06 / 3.6)
M_fdv = m_acier * (-1.5)
M_tot = M_fab + M_us + M_fdv
print("fabrication =", fr(M_fab, 1), "kg CO₂ éq ; usage 10 ans =", fr(E_10, 1),
      "kWh x 0,06 =", fr(M_us, 3), "(chemin MJ :", fr(M_us2, 3), ")")
print("fin de vie =", fr(M_fdv, 1), "; total =", fr(M_tot, 3),
      "kg CO₂ éq / 10 ans =", fr(M_tot / 10, 1), "kg/an")
m, v, a = 25, 0.30, 0.8
Ec = 0.5 * m * v * v
d = v * v / (2 * a)
t = v / a
print("Ec = 1/2 m v^2 =", fr(Ec, 3), "J (controle F x d =", fr(m * a * d, 3),
      ") ; d = v^2/(2a) =", fr(d * 100, 1), "cm ; t = v/a =", fr(t, 3), "s")
```

![La vitesse reste à 0,3 m/s pendant 17 ms, puis descend en ligne droite jusqu'à zéro ; l'aire colorée est la distance, 5 mm de réponse et 56 mm de freinage](img/10-graphe-arret.svg)

**Sur le graphe.**

- **Palier puis droite.** La vitesse reste constante pendant la réponse. Puis elle diminue régulièrement et s'annule après $0{,}375\,\text{s}$ de freinage.
- **Aire.** L'aire du triangle est la distance de freinage : $\frac{1}{2} \times 0{,}375 \times 0{,}30 = 0{,}05625\,\text{m} = 5{,}6\,\text{cm}$.
- **Interprétation.** On ajoute la petite bande de la réponse : l'arrêt complet demande environ 61 mm.

# Pièges classiques

> **Piège classique** : FE en kg/kWh mélangé à des MJ. $0{,}06\,\text{kg CO}_2\text{ éq/kWh} = 0{,}016667\,\text{kg/MJ}$ (diviser par 3,6). Multiplier des MJ par un FE en kg/kWh fausse d'un facteur 3,6. **Détection** : même unité pour E et FE.

> **Piège n°2** : compter deux fois le recyclage. Le crédit de $-1{,}5\,\text{kg CO}_2\text{ éq/kg}$ suppose un acier neuf au départ. Si le facteur de fabrication tient déjà compte d'acier recyclé, on ne retire rien à la fin. **Détection** : lire ce que contient chaque facteur.

> **Piège n°3** : oublier le poste usage. Ici l'usage compte 578,7 kg sur 594,4 : un bilan limité à la fabrication passerait à côté. **Détection** : écrire les 3 postes, et dire lesquels sont incomplets.

> **Piège n°4** : oublier le ½ dans Ec = ½ m v². $E_c = m v^2$ (sans ½) donne 2,25 J au lieu de 1,125 J. **Détection** : contrôle par $W = F d$.

> **Piège n°5** : confondre catégorie d'arrêt et PL. La **catégorie d'arrêt** (0, 1 ou 2) décrit la façon de s'arrêter. Le **PL** (de a à e) décrit la fiabilité de la commande de sécurité. **Détection** : un chiffre pour la façon, une lettre pour la fiabilité.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Émissions du convoyeur sur 1 an

**Difficulté : 1/5**

Le convoyeur consomme $84{,}48\,\text{kWh/an}$ ; $FE = 0{,}06\,\text{kg CO}_2\text{ éq/kWh}$. Calculer ses émissions annuelles.

**Solution.** $M = 84{,}48 \times 0{,}06 = 5{,}0688 \approx 5{,}07\,\text{kg CO}_2\text{ éq/an}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("convoyeur 1 an : 84,48 kWh x 0,06 =", fr(84.48 * 0.06, 4),
      "kg CO₂ éq (approche", fr(84.48 * 0.06, 2), ")")
```

::: demonstration
**Données.** $E$ (kWh), $FE$ (kg CO₂ éq/kWh).

**On cherche.** $M$.

**Raisonnement.** Démonstration directe : $M = E \times FE$.

**Conclusion.** $M = E \, FE$ (kg CO₂ éq). Analyse d'unités : kWh × kg/kWh = kg ✓.
:::

## Exercice 2 — Conversion kWh → MJ et FE en kg/MJ

**Difficulté : 2/5**

Convertir $9644{,}8\,\text{kWh}$ en MJ, et $FE = 0{,}06\,\text{kg/kWh}$ en kg/MJ.

**Solution.** $9644{,}8 \times 3{,}6 = 34\,721{,}28\,\text{MJ}$ ; $0{,}06/3{,}6 = 0{,}016667\,\text{kg/MJ}$. Contrôle : $34\,721{,}28 \times 0{,}016667 = 578{,}688\,\text{kg}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("9644,8 kWh =", fr(9644.8 * 3.6, 2), "MJ ; FE en kg/MJ = 0,06/3,6 =",
      fr(0.06 / 3.6, 6))
```

::: demonstration
**Données.** $1\,\text{kWh} = 3{,}6\,\text{MJ}$.

**On cherche.** La conversion de $E$ et de $FE$.

**Raisonnement.** Démonstration directe : $E_{MJ} = 3{,}6 \, E_{kWh}$ ; $FE_{MJ} = FE_{kWh}/3{,}6$ pour que $E_{MJ} \times FE_{MJ} = E_{kWh} \times FE_{kWh}$.

**Conclusion.** $E_{MJ} = 3{,}6 E_{kWh}$ ; $FE_{MJ} = FE_{kWh}/3{,}6$. Analyse d'unités : kWh × MJ/kWh = MJ ✓.
:::

## Exercice 3 — Le bilan ACV complet

**Difficulté : 3/5**

Postes : fabrication 62,8 ; usage 578,688 ; fin de vie −47,1 (kg CO₂ éq). Calculer le total sur 10 ans et la moyenne annuelle.

**Solution.** $M = 62{,}8 + 578{,}688 - 47{,}1 = 594{,}388 \approx 594{,}4\,\text{kg CO}_2\text{ éq}$ ; moyenne $59{,}4\,\text{kg/an}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("ACV 10 ans = 62,8 + 578,688 - 47,1 =", fr(62.8 + 578.688 - 47.1, 3),
      "kg CO₂ éq =", fr((62.8 + 578.688 - 47.1) / 10, 1), "kg/an")
```

::: demonstration
**Données.** Les trois postes $M_{fab}$, $M_{us}$, $M_{fdv}$.

**On cherche.** $M$ et la moyenne annuelle.

**Raisonnement.** Démonstration directe : $M = M_{fab} + M_{us} + M_{fdv}$ ; moyenne $= M/N$.

**Conclusion.** $M = \sum M_i$ (kg CO₂ éq) ; moyenne $= M/N$. Analyse d'unités : kg ✓ ; kg/an ✓.
:::

## Exercice 4 — Énergie cinétique

**Difficulté : 4/5**

Un ensemble mobile de $m = 40\,\text{kg}$ avance à $v = 0{,}50\,\text{m/s}$. Calculer $E_c = \frac{1}{2} m v^2$ en J, et contrôler par $W = F \times d$ avec $a = 1\,\text{m/s}^2$.

**Solution.** $E_c = 0{,}5 \times 40 \times 0{,}25 = 5\,\text{J}$. Contrôle : $F = 40 \times 1 = 40\,\text{N}$ ; $d = 0{,}25/2 = 0{,}125\,\text{m}$ ; $W = 40 \times 0{,}125 = 5\,\text{J}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, v = 40, 0.5
Ec = 0.5 * m * v * v
a = 1.0
print("Ec = 1/2 x 40 x 0,5^2 =", fr(Ec, 1), "J ; controle F x d =",
      fr(m * a * (v * v / (2 * a)), 1), "J")
```

::: demonstration
**Données.** $m$ (kg), $v$ (m/s), $a$ (m/s²).

**On cherche.** $E_c$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2} m v^2$ ; le travail des forces d'arrêt $W = F d = m a \times v^2/(2a) = \frac{1}{2} m v^2$.

**Conclusion.** $E_c = \frac{1}{2} m v^2$ (J). Analyse d'unités : kg·(m/s)² = J ✓.
:::

## Exercice 5 — Distance et temps de freinage

**Difficulté : 3/5**

Un mobile à $v = 0{,}50\,\text{m/s}$ décélère à $a = 1\,\text{m/s}^2$. Calculer $d = v^2/(2a)$ (en m et cm) et $t = v/a$. Contrôler $d$ par l'aire $v t/2$.

**Solution.** $d = 0{,}25/2 = 0{,}125\,\text{m} = 12{,}5\,\text{cm}$ ; $t = 0{,}50/1 = 0{,}5\,\text{s}$. Contrôle : $v t/2 = 0{,}5 \times 0{,}5/2 = 0{,}125\,\text{m}$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v, a = 0.5, 1.0
d = v * v / (2 * a)
t = v / a
print("d = v^2/(2a) =", fr(d * 100, 2), "cm =", fr(d, 3), "m ; t = v/a =",
      fr(t, 2), "s ; controle aire : v t / 2 =", fr(v * t / 2, 3), "m")
```

::: demonstration
**Données.** $v$, $a$.

**On cherche.** $d$ et $t$.

**Raisonnement.** Démonstration directe : $d = v^2/(2a)$ (l'aire du triangle vaut $v t/2$ avec $t = v/a$) ; $t = v/a$ .

**Conclusion.** $d = v^2/(2a)$ (m) ; $t = v/a$ (s). Analyse d'unités : (m/s)²/(m/s²) = m ✓ ; (m/s)/(m/s²) = s ✓.
:::

## Exercice 6 — La distance d'arrêt complète

**Difficulté : 4/5**

Le convoyeur va à $v = 0{,}30\,\text{m/s}$. Une barrière lumineuse met $20\,\text{ms}$ à détecter un obstacle, puis l'automate met $17\,\text{ms}$ à réagir. Le freinage demande $56{,}25\,\text{mm}$. Quelle est la distance d'arrêt complète ?

**Solution.** Temps avant le freinage : $20 + 17 = 37\,\text{ms}$. Distance pendant ce temps : $0{,}30 \times 0{,}037 = 0{,}0111\,\text{m} = 11{,}1\,\text{mm}$. Au total : $11{,}1 + 56{,}25 \approx 67\,\text{mm}$. Pour protéger une personne, la norme ISO 13855 ajoute encore la distance que sa main parcourt pendant l'arrêt.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
v = 0.30
d_r = v * (0.020 + 0.017) * 1000
d_f = v ** 2 / (2 * 0.8) * 1000
print("reponse :", fr(d_r, 1), "mm ; freinage :", fr(d_f, 2), "mm")
print("total :", fr(d_r + d_f, 0), "mm")
```

::: demonstration
**Données.** $v$, $a$, $\tau_{bar}$, $T_r$.

**On cherche.** La distance d'arrêt complète $d_{tot}$.

**Raisonnement.** Démonstration directe : la vitesse reste constante pendant $\tau_{bar} + T_r$, ce qui donne $v(\tau_{bar} + T_r)$. Le freinage ajoute $v^2/(2a)$.

**Conclusion.** $d_{tot} = v(\tau_{bar} + T_r) + v^2/(2a)$ (m). Analyse d'unités : m/s × s = m ✓ ; (m/s)²/(m/s²) = m ✓.
:::

## Exercice 7 — Le bilan et l'arrêt quelconques

**Difficulté : 5/5**

Généraliser : ACV sur $N$ ans avec les postes $M_{fab}$, $M_{us}$, $M_{fdv}$ ; arrêt d'un mobile ($m$, $v$, $a$). Donner $M_{tot}$, $M_{an}$, $E_c$, $d$, $t$, et la distance d'arrêt complète $d_{tot}$ avec un temps de réponse $T_r$. Application : l'exemple travaillé.

**Solution.** $M_{tot} = M_{fab} + M_{us} + M_{fdv}$ ; $M_{an} = M_{tot}/N$ ; $E_c = \frac{1}{2} m v^2$ ; $d = v^2/(2a)$ ; $t = v/a$ ; $d_{tot} = v T_r + d$. Application : $M_{tot} = 594{,}388\,\text{kg CO}_2\text{ éq}$, $M_{an} = 59{,}4$, $E_c = 1{,}125\,\text{J}$, $d = 5{,}6\,\text{cm}$, $t = 0{,}375\,\text{s}$, $d_{tot} \approx 61\,\text{mm}$ avec $T_r = 17\,\text{ms}$. **Ouverture** : c'est la fin du fil rouge de la cellule de palettisation en seconde. On la retrouve en première et en terminale STI2D.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m, v, a, FE = 25, 0.30, 0.8, 0.06
Ec = 0.5 * m * v * v
d = v * v / (2 * a)
t = v / a
M = 31.4 * 2.0 + 9644.8 * FE - 31.4 * 1.5
print("Ec =", fr(Ec, 3), "J ; d =", fr(d * 100, 1), "cm ; t =", fr(t, 3),
      "s ; ACV =", fr(M, 3), "kg CO₂ éq/10 ans")
```

::: demonstration
**Données.** $M_{fab}$, $M_{us}$, $M_{fdv}$, $N$, $m$, $v$, $a$, $T_r$.

**On cherche.** $M_{tot}$, $M_{an}$, $E_c$, $d$, $t$, $d_{tot}$.

**Raisonnement.** Démonstration directe : somme des postes ; moyenne ; théorème de l'énergie cinétique ; aire sous la droite de vitesse ; addition des deux distances.

**Conclusion.** $M_{tot} = \sum M_i$ ; $E_c = \frac{1}{2} m v^2$ ; $d = v^2/(2a)$ ; $t = v/a$ ; $d_{tot} = v T_r + d$. Analyse d'unités : kg CO₂ éq ✓, J ✓, m ✓, s ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les quatre étapes d'une analyse du cycle de vie ?
2. Que vaut 1 kWh en mégajoules ?
3. Que devient la distance de freinage si la vitesse double ?
4. Que faut-il ajouter à la distance de freinage ?
5. Quelles catégories sont permises pour un arrêt d'urgence ?

**Solution**

1. Objectifs, inventaire, évaluation des impacts, interprétation. À revoir : [L'ACV somme les impacts du cycle de vie](#l-acv-somme-les-impacts-du-cycle-de-vie).
2. $3{,}6\,\text{MJ}$. À revoir : [Exercice 2 — Conversion kWh → MJ et FE en kg/MJ](#exercice-2-conversion-kwh-mj-et-fe-en-kg-mj).
3. Elle est multipliée par 4. À revoir : [Les formules](#les-formules).
4. La distance parcourue pendant le temps de réponse. À revoir : [Exercice 6 — La distance d'arrêt complète](#exercice-6-la-distance-d-arret-complete).
5. Les catégories 0 et 1 seulement. À revoir : [La sécurité des systèmes automatisés](#la-securite-des-systemes-automatises).

## L'essentiel

- ACV (ISO 14040) : 4 étapes ; bilan = fabrication + usage + fin de vie (le recyclage peut donner un crédit), en kg CO₂ éq (hors SI).
- $M = E \times FE$ ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$ donc $FE_{MJ} = FE_{kWh}/3{,}6$. Fil rouge : 594,4 kg CO₂ éq / 10 ans = 59,4 kg/an, bilan partiel.
- Sécurité : EN ISO 12100 (analyse des risques), EN ISO 13850 (arrêt d'urgence, catégorie 0 ou 1), ISO 13849-1 (PL de a à e).
- $E_c = \frac{1}{2} m v^2$ (J) ; $d = v^2/(2a)$ ; $t = v/a$. Fil rouge : $E_c = 1{,}125\,\text{J}$, arrêt en $0{,}375\,\text{s}$ sur $5{,}6\,\text{cm}$, plus 5,1 mm de réponse : environ 61 mm.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Bilan carbone | $M = E \times FE$ (kWh × kg/kWh) | kg CO₂ éq | Ex. 1, 3 |
| Conversion FE | $FE_{MJ} = FE_{kWh}/3{,}6$ | kg/MJ | Ex. 2 |
| ACV total | $M_{tot} = \sum M_i$ | kg CO₂ éq | Ex. 3, 7 |
| Énergie cinétique | $E_c = \frac{1}{2} m v^2$ | J | Ex. 4 |
| Arrêt | $d = v^2/(2a)$ ; $t = v/a$ | m ; s | Ex. 5 |
| Distance pendant T_r | $d_r = v T_r$ | m | Ex. 6 |

# Ressources et liens

## Sources du cours

- [*Analyse du cycle de vie*, diaporama, université de Liège, 2022](https://orbi.uliege.be/bitstream/2268/291189/1/2022.03.10%20les%20amis%20du%20savoir%20-%20ACV.pdf) : quatre étapes d'une analyse du cycle de vie et crédit de recyclage.
- [ADEME, *Base Empreinte*, facteurs d'émission](https://base-empreinte.ademe.fr/) : facteurs d'émission.
- [ISO, *ISO 12100:2010, Sécurité des machines : appréciation et réduction du risque*](https://www.iso.org/standard/51528.html) : analyse des risques.
- [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122) : arrêt d'urgence, niveaux de performance et distances de sécurité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : joule, kilogramme, mètre et seconde.

## Vidéos et liens
