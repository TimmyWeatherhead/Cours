---
id: Timmy-TEC-TLE-GPRO-001
titre: Gestion de production : lean, ordonnancement, flux tirés
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, production, lean, kanban, flux tirés, 5S, TPM, SMED, lot de Wilson, ordonnancement]
ordre: 3
resume: Produire au plus juste, c'est tirer la production sur la demande du client : des cartes limitent les stocks entre postes, les 5S suppriment les pertes de temps, et un calcul donne la taille de commande la moins chère. Fil rouge : la ligne de la cellule de palettisation, 2 880 cartons demandés par jour.
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [gestion de projet industriel : planning, coûts (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [conduite de projet technologique (1re)](../technologie-premiere/09-projet-technologique.md) · **Sert à** : [qualité : MSP, capabilité, plans d'expériences](04-qualite-metrologie-avancee.md) · [maintenance prédictive, GMAO, jumeau numérique](08-maintenance-predictive.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · modèles mathématiques : fonctions, dérivées et recherche d'un minimum, réinvestis ici dans un problème de production

> **Au-delà du programme** · La production au plus juste, le kanban et la formule de Wilson sont étudiés après le bac, en BUT et en école d'ingénieurs.

**À la fin de ce cours, vous saurez :**

- distinguer un flux poussé et un flux tiré ;
- calculer un nombre de cartes kanban (exercices 1, 5 et 7) ;
- calculer un lot économique et son coût (exercices 3, 4 et 7) ;
- mesurer une productivité horaire (exercice 2) ;
- chiffrer le gain d'un changement de série plus rapide (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Flux poussé contre flux tiré

En **flux poussé**, on produit selon des prévisions : on risque un stock d'invendus. En **flux tiré**, ou juste-à-temps, le poste aval commande au poste amont avec une **carte kanban**.

Dans la cellule, chaque bac de 4 cartons porte une carte. Quand le robot a vidé un bac, la carte revient au convoyeur : elle l'autorise à préparer un nouveau bac. Le nombre de cartes limite donc les **encours**, c'est-à-dire le stock entre les postes. Un défaut se voit plus vite.

![Le poste amont envoie un bac plein avec sa carte au poste aval ; quand le bac est vide, la carte revient seule et demande un nouveau bac ; 20 cartes de 4 cartons limitent la boucle à 80 cartons](img/03-flux-tire-kanban.svg)

::: facile
En flux tiré, on produit sur demande.
La carte kanban autorise la production.
Le poste aval tire le poste amont.
Moins de stock, moins de défauts cachés.
Le takt time donne le rythme : 10 s par carton.
:::

## Le lean élimine les sept gaspillages (muda)

La **production au plus juste** (*lean*) cherche à éliminer sept pertes : surproduction, attente, transport, traitement inutile, stocks, mouvements inutiles et défauts. Deux méthodes y aident.

- Les **5S** donnent un poste propre et rangé : trier, ranger, nettoyer, standardiser, suivre.
- La **TPM** (maintenance productive totale) confie aux opérateurs l'entretien simple de leur machine, pour éviter les pannes.

![Cinq marches : trier, ranger, nettoyer, standardiser et suivre, avec leur nom japonais et une action pour chacune](img/03-cinq-s.svg)

::: facile
Un gaspillage coûte sans rien apporter au client.
Attendre est un gaspillage.
Chercher un outil aussi.
Les 5S rangent le poste de travail.
On voit alors tout de suite ce qui manque.
:::

## Le SMED réduit les changements de série

Le **SMED** (changement d'outil en moins de 10 minutes) distingue deux sortes de réglages. Les réglages internes se font machine arrêtée. Les réglages externes se font machine en marche. On transforme les premiers en seconds chaque fois que c'est possible.

Dans la cellule, le changement de format de carton passe ainsi de 45 min d'arrêt à 8 min. La disponibilité augmente, donc le TRS (taux de rendement synthétique) aussi.

::: facile
Changer de série arrête la machine.
On prépare d'abord tout ce qu'on peut, machine en marche.
L'arrêt devient plus court.
La ligne produit plus longtemps.
:::

> **À retenir** : produire au plus juste, c'est tirer la production sur la demande (kanban), cadencer chaque poste au takt time, et éliminer les pertes (5S, TPM, SMED). La taille des lots et des commandes s'optimise par le lot de Wilson.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Nombre de cartes kanban, arrondi au-dessus | $N$ | $N = \dfrac{D \, L_T \, (1 + \alpha)}{C}$ | cartes |
| Lot économique (Wilson) | $Q^{*}$ | $Q^{*} = \sqrt{\dfrac{2 \, D \, S}{H}}$ | unités |
| Coût total du lot $Q$ | $C_{tot}(Q)$ | $C_{tot} = \dfrac{D}{Q}\, S + \dfrac{Q}{2}\, H$ | €/an |
| Productivité horaire | $P_h$ | $P_h = \dfrac{n_{produites}}{t_{produit}}$ | unités/h |
| Temps d'arrêt gagné | $\Delta t$ | $\Delta t = t_{interne\ avant} - t_{interne\ après}$ | min |

## Le nombre de kanban se calcule sur le lead time

Chaque carte kanban autorise la production d'un conteneur de $C$ unités. La demande $D$, le délai de réapprovisionnement $L_T$ (lead time) et le coefficient de sécurité $\alpha$ fixent le nombre de cartes en circulation. On arrondit toujours au-dessus :

$$N = \frac{D \, L_T \, (1 + \alpha)}{C}$$

**Ce que cela représente.**

- **Données.** Cellule : $D = 6$ cartons/min, $L_T = 12$ min (remplir le bac, le vider, renvoyer la carte), $\alpha = 10\,\%$, conteneur $C = 4$ cartons.
- **Résultat.** $N = \dfrac{6 \times 12 \times 1{,}10}{4} = \dfrac{79{,}2}{4} = 19{,}8$, soit **20 cartes kanban** (on arrondit au supérieur).
- **Interprétation.** Il y a au plus $20 \times 4 = 80$ cartons dans la boucle, soit 13,3 min de production. Le stock reste limité et un défaut se voit vite.

::: demonstration Nombre de cartes kanban
**Données.** $D = 6$ cartons/min, $L_T = 12$ min, $\alpha = 0{,}10$, $C = 4$ cartons/carte.

**On cherche.** $N$.

**Raisonnement.** Démonstration directe : pendant qu'une carte fait le tour de la boucle, l'aval consomme $D \times L_T$ cartons. Les bacs en circulation doivent donc couvrir ce besoin, plus une sécurité.
**Étape 1, besoin brut.** $D \times L_T = 6 \times 12 = 72$ cartons.
**Étape 2, sécurité.** $72 \times 1{,}10 = 79{,}2$ cartons.
**Étape 3, conteneurs.** $N = 79{,}2 / 4 = 19{,}8$ → 20 cartes (arrondi au supérieur).
:::: calcul Nombre de kanban
- [4] Demande pendant le lead time : D x LT = 6 x 12 = 72 cartons.
- [4] Marge de sécurité 10 pour cent : 72 x 1,10 = 79,2 cartons.
- [3] Un conteneur contient C = 4 cartons.
- [2] N = 79,2 / 4 = 19,8.
- [1] N = 20 cartes kanban (arrondi au supérieur).
::::

**Conclusion.** $N = \lceil D\,L_T(1+\alpha)/C \rceil = 20$ cartes. Analyse d'unités : (cartons/min × min)/cartons = sans unité (nombre de cartes) ✓.
:::

## Le lot de Wilson optimise la taille des commandes

Pour un article demandé à $D$ unités/an, commandé à $S$ € par commande et stocké à $H$ €/unité/an, on commande $Q$ unités à la fois. Il y a $D/Q$ commandes par an, et le stock moyen vaut $Q/2$. Le coût total est donc $C_{tot}(Q) = \dfrac{D}{Q} S + \dfrac{Q}{2} H$.

Sa dérivée, $-\dfrac{D S}{Q^2} + \dfrac{H}{2}$, s'annule pour une seule valeur positive de $Q$. Les deux coûts sont alors égaux :

$$Q^{*} = \sqrt{\frac{2 \, D \, S}{H}}$$

**Ce que cela représente.**

- **Données.** Ventouses de rechange de la cellule : $D = 12$/an, $S = 150\,\text{€}$/commande, $H = 30\,\text{€}$/ventouse/an.
- **Résultat.** $Q^{*} = \sqrt{\dfrac{2 \times 12 \times 150}{30}} = \sqrt{120} = 10{,}95 \approx 11$ ventouses par commande.
- **Interprétation.** Avec 11 ventouses par commande, le coût vaut $163{,}64 + 165 = 328{,}64\,\text{€/an}$. Une par une, il faudrait 12 commandes : $12 \times 150 + 0{,}5 \times 30 = 1\,815\,\text{€/an}$.

![Deux courbes de coût selon la taille du lot : les commandes baissent, le stockage monte ; leur somme passe par un minimum pour 11 ventouses, à 329 € par an](img/03-graphe-wilson.svg)

## La productivité se mesure poste par poste

$$P_h = \frac{n_{produites}}{t_{produit}} \qquad TRS = A \times P \times Q$$

Le TRS du [chapitre 1](01-projet-industriel.md) explique d'où viennent les pertes : arrêts, lenteur, défauts.

**Ce que cela représente.**

- **Données.** La ligne ouvre 480 min. Elle s'arrête 38 min, avec un cycle réel de 10,5 s au lieu de 10 s. Elle produit 2 525 cartons, dont 2 523 bons.
- **Résultat.** $P_h = \dfrac{2\,525}{8} = 316$ cartons/h ; $A = 0{,}921$, $P = 0{,}952$, $Q = \dfrac{2\,523}{2\,525} = 0{,}9992$ ; $TRS = 0{,}876 = 87{,}6\,\%$.
- **Interprétation.** La productivité dit combien on produit : 316 cartons/h au lieu de 360. Le TRS dit pourquoi : surtout les arrêts, puis la lenteur.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $N$ | nombre de cartes kanban | 20 cartes |
| $D$, $L_T$, $\alpha$, $C$ | demande, lead time, sécurité, contenance | 6/min, 12 min, 10 %, 4 |
| $Q^{*}$ | lot économique de Wilson | 11 ventouses |
| $S$, $H$ | coût de commande (€), coût de détention (€/unité/an) | 150 € ; 30 € |
| $P_h$ | productivité horaire | 316 cartons/h |
| $\Delta t$ | temps d'arrêt gagné (min) | 37 min |

## Le regard du Système international

Les formules de la gestion de production s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute les unités dérivées (newton, pascal, joule, watt). La minute et l'heure ne sont pas des unités du SI : on peut les convertir en secondes avant le calcul.

**Le lead time de la boucle kanban, en secondes.** $L_T = 12\,\text{min}$ : $1\text{ min} = 60\,\text{s}$, donc $L_T = 720\,\text{s}$. La demande $D = 6$ cartons/min $= \dfrac{6}{60} = 0{,}10\,\text{cartons/s}$. Le nombre de kanban en unités SI :

$$N = \frac{D_{SI} \times L_{T,SI} \times (1 + \alpha)}{C} = \frac{0{,}10 \times 720 \times 1{,}10}{4} = 19{,}8 \rightarrow 20\;\text{cartes} \;✓$$

C'est le même résultat qu'en minutes ✓. L'important est de prendre la même unité de temps pour $D$ et $L_T$.

**L'énergie d'un carton sur le convoyeur.** Masse $m = 12\,\text{kg}$, vitesse $v = 0{,}30\,\text{m/s}$ :

$$E_c = \frac{1}{2}\, m\, v^{2} = \frac{1}{2} \times 12 \times 0{,}30^{2} = 0{,}54\,\text{J}$$

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $N = D\,L_T(1+\alpha)/C$ | $D$ en unités/s, $L_T$ en s, $C$ en unités/carte | $\dfrac{\text{u/s} \times \text{s}}{\text{u/carte}} = \text{cartes}$ ✓ |
| $Q^{*} = \sqrt{2DS/H}$ | $D$ en u/an, $S$ en €, $H$ en €/u/an | $\sqrt{\dfrac{\text{u/an} \times \text{€}}{\text{€/u/an}}} = \sqrt{\text{u}^{2}} = \text{u}$ ✓ |
| $C_{tot} = (D/Q)S + (Q/2)H$ | $D$ u/an, $Q$ u, $S$ €, $H$ €/u/an | € + € = €/an ✓ |
| $P_h = n/t$ | $n$ en unités, $t$ en h | unités/h ✓ (ou unités/s en SI) |
| $E_c = \frac{1}{2} m v^{2}$ | $m$ en kg, $v$ en m/s | $\text{kg·m}^{2}\text{/s}^{2} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (min → s, h → s), puis calculer en unités SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : planning Gantt,<br/>coûts du projet"] --> B["Tle ch. 1 : PERT,<br/>TRS, ROI"]
    B --> C["Tle ch. 3 : lean,<br/>kanban, Wilson"]
    C --> D["Qualité MSP,<br/>capabilité (ch. 4)"]
    C --> E["Maintenance prédictive<br/>GMAO (ch. 8)"]
```

Le [chapitre 1](01-projet-industriel.md) planifiait le projet (PERT, TRS). Ce chapitre organise la **production en série** de la cellule : flux tirés (kanban), cadençage (takt), élimination des pertes (5S, TPM, SMED) et optimisation des lots (Wilson). La qualité de cette production se contrôle statistiquement au [chapitre 4](04-qualite-metrologie-avancee.md), et sa disponibilité se maintient au [chapitre 8](08-maintenance-predictive.md).

# Exemple travaillé

**Dimensionner la boucle kanban de la cellule et optimiser la commande des ventouses.** La ligne produit $D = 6$ cartons/min, le lead time de la boucle vaut $L_T = 12$ min, le conteneur kanban contient $C = 4$ cartons, la marge de sécurité $\alpha = 10\,\%$.

Pour les ventouses de rechange : $D_v = 12$/an, $S = 150\,\text{€}$, $H = 30\,\text{€}$/an. Calculer $N$, $Q^{*}$ et le coût total au lot optimal.

**Étape 1, le nombre de kanban.**

$$N = \frac{6 \times 12 \times 1{,}10}{4} = 19{,}8 \ \text{ donc }\  \boxed{20\ \text{cartes}}$$

**Étape 2, le lot de Wilson.**

$$Q^{*} = \sqrt{\frac{2 \times 12 \times 150}{30}} = \sqrt{120} = 10{,}95 \ \text{ donc }\  11\ \text{ventouses}$$

**Étape 3, le coût au lot optimal.**

$$C_{tot}(11) = \frac{12}{11} \times 150 + \frac{11}{2} \times 30 = 163{,}64 + 165 = 328{,}64\,\text{€/an}$$

**Étape 4, vérifier.** À $Q = 1$ : $12 \times 150 + 0{,}5 \times 30 = 1\,815\,\text{€/an}$ ; à $Q = 11$ : 328,64 €/an — le lot divise le coût par 5,5 ✓. Avec 20 cartes, il y a au plus 80 cartons dans la boucle, soit 13,3 min de production ✓.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

N = 6 * 12 * 1.10 / 4
Q = math.sqrt(2 * 12 * 150 / 30)
C_opt = 12 / 11 * 150 + 11 / 2 * 30
print("N kanban =", fr(N, 1), "→ 20 cartes (arrondi au superieur)")
print("Q* Wilson =", fr(Q, 2), "→ 11 ventouses ; coût total =", fr(C_opt, 2),
      "€/an")
print("contre", fr(12 * 150 + 0.5 * 30, 0), "€/an si on commande 1 à 1")
```

![En haut, le calcul des cartes : 72 cartons, 79,2 avec la sécurité, 19,8 bacs, donc 20 cartes. En bas, un tableau : 10 cartes en 12 minutes ne suffisent pas, 20 cartes suffisent, 14 cartes suffisent si la boucle dure 8 minutes](img/03-pivot-kanban.svg)

**Sur le schéma.**

- **Lecture.** En haut, on passe du besoin (72 cartons) au nombre de cartes (20). Dans le tableau, on compare les cartons en circulation au besoin de la boucle.
- **Interprétation.** Avec 20 cartes, un défaut se voit en 13 min environ, et non en une journée. Avec 10 cartes, l'aval manquerait de cartons.

# Pièges classiques

> **Piège classique** : confondre flux poussé et flux tiré. Produire « pour remplir le stock » (poussé) crée des invendus ; la carte kanban, elle, ne revient que si le poste aval a consommé un bac (tiré). **Détection** : une carte kanban sans demande aval ne doit déclencher aucune production.

> **Piège n°2** : oublier le coefficient de sécurité dans le kanban. Avec $\alpha = 0$, $N = 18$ cartes ; elles couvrent juste le besoin de 72 cartons. Le moindre retard arrête alors le robot. **Détection** : choisir une sécurité adaptée aux retards observés, et arrondir au-dessus.

> **Piège n°3** : minimiser seulement le coût de commande dans le lot de Wilson. Commander en très gros lots ($Q$ grand) fait exploser le coût de détention $\dfrac{Q}{2} H$ (stock qui dort). **Détection** : l'optimum est où coût de commande = coût de détention, soit $Q^{*} = \sqrt{2DS/H}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Nombre de kanban simple

**Difficulté : 1/5**

$D = 10$ unités/min, $L_T = 6$ min, $\alpha = 0$, $C = 5$. Calculer $N$.

**Solution**

$$N = \frac{10 \times 6 \times 1}{5} = \frac{60}{5} = 12\,\text{cartes}$$

```python run
print("N = 10 x 6 x 1 / 5 =", 10 * 6 * 1 / 5, "cartes")
```

::: demonstration
**Données.** $D = 10$/min, $L_T = 6$ min, $\alpha = 0$, $C = 5$.

**On cherche.** $N$.

**Raisonnement.** Démonstration directe : $N = D L_T (1+\alpha)/C$.

**Conclusion.** $N = 12$ cartes. Analyse d'unités : (u/min × min)/u = cartes ✓.
:::

## Exercice 2 — Productivité horaire

**Difficulté : 2/5**

Un poste produit 480 pièces en 8 h. Calculer la productivité horaire.

**Solution**

$$P_h = \frac{480}{8} = 60\,\text{pièces/h}$$

```python run
print("productivite = 480 / 8 =", 480 / 8, "pieces/h")
```

::: demonstration
**Données.** 480 pièces en 8 h.

**On cherche.** $P_h$.

**Raisonnement.** Démonstration directe : $P_h = n/t$.

**Conclusion.** $P_h = 60$ pièces/h. Analyse d'unités : unités/h ✓.
:::

## Exercice 3 — Lot de Wilson simple

**Difficulté : 3/5**

$D = 1\,000$/an, $S = 50\,\text{€}$, $H = 10\,\text{€}$/unité/an. Calculer $Q^{*}$.

**Solution**

$$Q^{*} = \sqrt{\frac{2 \times 1\,000 \times 50}{10}} = \sqrt{10\,000} = 100\,\text{unités}$$

```python run
import math
print("Q* = racine(2 x 1000 x 50 / 10) =", math.sqrt(2 * 1000 * 50 / 10),
      "unites")
```

::: demonstration
**Données.** $D = 1\,000$/an, $S = 50\,\text{€}$, $H = 10\,\text{€/unité/an}$.

**On cherche.** $Q^{*}$.

**Raisonnement.** Démonstration directe : $Q^{*} = \sqrt{2DS/H}$.

**Conclusion.** $Q^{*} = 100$ unités. Analyse d'unités : sqrt(u²) = u ✓.
:::

## Exercice 4 — Coût total à un lot donné

**Difficulté : 3/5**

Avec les données de l'exercice 3 ($D = 1\,000$, $S = 50$, $H = 10$), calculer $C_{tot}$ pour $Q = 100$ puis pour $Q = 200$. Lequel est le plus bas ?

**Solution**

$$C_{tot}(100) = \frac{1\,000}{100} \times 50 + \frac{100}{2} \times 10 = 500 + 500 = 1\,000\,\text{€/an}$$

$$C_{tot}(200) = \frac{1\,000}{200} \times 50 + \frac{200}{2} \times 10 = 250 + 1\,000 = 1\,250\,\text{€/an}$$

$Q = 100$ est meilleur (1 000 < 1 250 €/an) ✓ : c'est bien le lot optimal.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for Q in (100, 200):
    print("Q =", Q, "→ C tot =", fr(1000 / Q * 50 + Q / 2 * 10, 0), "€/an")
```

::: demonstration
**Données.** $D = 1\,000$/an, $S = 50\,\text{€}$, $H = 10\,\text{€/unité/an}$.

**On cherche.** $C_{tot}(100)$ et $C_{tot}(200)$.

**Raisonnement.** Démonstration directe : $C_{tot}(Q) = (D/Q)S + (Q/2)H$.

**Conclusion.** 1 000 €/an à Q=100 contre 1 250 €/an à Q=200 : le minimum est atteint en Q*. Analyse d'unités : €/an ✓.
:::

## Exercice 5 — Kanban avec sécurité

**Difficulté : 4/5**

$D = 4$ unités/min, $L_T = 15$ min, $\alpha = 20\,\%$, $C = 6$. Calculer $N$ (arrondi au supérieur).

**Solution**

$$N = \frac{4 \times 15 \times 1{,}20}{6} = \frac{72}{6} = 12\,\text{cartes}$$

```python run
import math
N = 4 * 15 * 1.20 / 6
print("N =", N, "->", math.ceil(N), "cartes")
```

::: demonstration
**Données.** $D = 4$/min, $L_T = 15$ min, $\alpha = 0{,}20$, $C = 6$.

**On cherche.** $N$.

**Raisonnement.** Démonstration directe : $N = D L_T (1+\alpha)/C$, arrondi au supérieur.

**Conclusion.** $N = 12$ cartes. Analyse d'unités : cartes ✓.
:::

## Exercice 6 — Gain SMED

**Difficulté : 4/5**

Un changement de format passait par 45 min d'arrêt interne. Après réorganisation, l'arrêt ne dure plus que 8 min : le reste se fait machine en marche. Calculer le gain et la disponibilité gagnée sur une journée de 480 min.

**Solution**

$$\Delta t = 45 - 8 = 37\,\text{min d'arrêt évitées}$$

Disponibilité avant : $A_{av} = \dfrac{480 - 45}{480} = 0{,}906$ ; après : $A_{ap} = \dfrac{480 - 8}{480} = 0{,}983$. Gain : $+7{,}7$ points de TRS (disponibilité).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("gain =", 45 - 8, "min ; A avant =", fr((480 - 45) / 480, 3),
      "; A après =", fr((480 - 8) / 480, 3))
```

::: demonstration
**Données.** 45 min avant, 8 min après, journée de 480 min.

**On cherche.** $\Delta t$ et les disponibilités.

**Raisonnement.** Démonstration directe : $\Delta t = t_{av} - t_{ap}$ ; $A = (T - t_{arrêt})/T$.

**Conclusion.** Gain 37 min ; disponibilité 0,906 → 0,983 (+7,7 points). Analyse d'unités : min, sans unité ✓.
:::

## Exercice 7 — Boucle kanban complète de la cellule (exercice pivot : flux tirés)

**Difficulté : 5/5**

La ligne de la cellule produit $D = 6$ cartons/min (takt 10 s). La boucle kanban entre le convoyeur et le robot a un lead time $L_T = 12$ min ; les conteneurs contiennent $C = 4$ cartons ; on prend $\alpha = 10\,\%$. Les ventouses de rechange : $D_v = 12$/an, $S = 150\,\text{€}$, $H = 30\,\text{€}$/an.

![En haut, le calcul des cartes : 72 cartons, 79,2 avec la sécurité, 19,8 bacs, donc 20 cartes. En bas, un tableau : 10 cartes en 12 minutes ne suffisent pas, 20 cartes suffisent, 14 cartes suffisent si la boucle dure 8 minutes](img/03-pivot-kanban.svg)

1. Calculer le nombre de cartes kanban $N$ (arrondi au supérieur) et l'encours maximal en cartons et en minutes.
2. Calculer le lot économique $Q^{*}$ des ventouses et le coût total annuel au lot optimal.
3. Le responsable veut diviser par 2 le nombre de kanban (passer à 10). Quels risques ? Que préconisez-vous ?

**Rappel.** Le nombre de kanban vaut $N = \lceil D L_T (1+\alpha)/C \rceil$ et le lot de Wilson $Q^{*} = \sqrt{2DS/H}$ ([gestion de production : lean et flux tirés](03-gestion-production-lean.md), section « Les formules »). Le takt time vaut $T_t = T_{ouvrable}/D$ ([projet industriel](01-projet-industriel.md)).

**Solution**

1. **Kanban.**

   $$N = \left\lceil \frac{6 \times 12 \times 1{,}10}{4} \right\rceil = \lceil 19{,}8 \rceil = 20\,\text{cartes}$$

   Encours maxi : $20 \times 4 = 80$ cartons, soit $\dfrac{80}{6} = 13{,}3$ min de production.

2. **Lot de Wilson.**

   $$Q^{*} = \sqrt{\frac{2 \times 12 \times 150}{30}} = \sqrt{120} = 10{,}95 \ \text{ donc }\  11\,\text{ventouses} \; ; \; C_{tot} = 328{,}64\,\text{€/an}$$

3. **Décision.** Avec 10 cartes, il n'y a que 40 cartons dans la boucle, alors que le robot en consomme 72 pendant un tour. Il manquera donc de cartons, même sans incident.

   **Conseil** : garder 20 cartes, ou raccourcir d'abord la boucle. Avec $L_T = 8$ min, $N = \lceil 6 \times 8 \times 1{,}1/4 \rceil = 14$ cartes suffisent.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

N = 6 * 12 * 1.10 / 4
Q = math.sqrt(2 * 12 * 150 / 30)
C_opt = 12 / 11 * 150 + 11 / 2 * 30
print("N =", fr(N, 1), "->", math.ceil(N), "cartes ; encours maxi =",
      math.ceil(N) * 4, "cartons =", fr(math.ceil(N) * 4 / 6, 1), "min")
print("Q* =", fr(Q, 2), "→ 11 ; coût =", fr(C_opt, 2),
      "€/an ; N reduit à 14 si LT = 8 min :", math.ceil(6 * 8 * 1.1 / 4))
```

::: demonstration
**Données.** $D = 6$/min, $L_T = 12$ min, $\alpha = 0{,}10$, $C = 4$ ; ventouses $D_v = 12$/an, $S = 150\,\text{€}$, $H = 30\,\text{€}$/an.

**On cherche.** $N$, encours, $Q^{*}$, $C_{tot}$, décision.

**Raisonnement.** Démonstration directe : formules du kanban, du lot de Wilson et du coût total.
**Étape 1, kanban.** $N = 19{,}8 \rightarrow 20$ cartes ; encours 80 cartons = 13,3 min.
**Étape 2, Wilson.** $Q^{*} = 10{,}95 \rightarrow 11$ ; $C_{tot} = 328{,}64\,\text{€/an}$.
**Étape 3, décision.** Dix cartes couvrent 40 cartons sur 72 : c'est trop peu. On garde 20 cartes, ou on ramène $L_T$ à 8 min pour en avoir 14.

**Conclusion.** $N = 20$ cartes, $Q^{*} = 11$ ventouses, coût 328,64 €/an ; décision : réduire le lead time plutôt que les cartes. Analyse d'unités : cartes, cartons, min, €/an ✓.

**Source.** [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Qui déclenche la production en flux tiré ?
2. Combien de cartes pour 6 cartons/min, 12 min, 10 % de sécurité et des bacs de 4 ?
3. Quand le coût total d'un lot est-il le plus bas ?
4. Que signifient les 5S ?
5. Comment le SMED réduit-il l'arrêt ?

**Solution**

1. Le poste aval, par une carte qui revient. À revoir : [Flux poussé contre flux tiré](#flux-pousse-contre-flux-tire).
2. $6 \times 12 \times 1{,}10/4 = 19{,}8$, donc 20 cartes. À revoir : [Le nombre de kanban se calcule sur le lead time](#le-nombre-de-kanban-se-calcule-sur-le-lead-time).
3. Quand le coût des commandes égale le coût du stockage. À revoir : [Le lot de Wilson optimise la taille des commandes](#le-lot-de-wilson-optimise-la-taille-des-commandes).
4. Trier, ranger, nettoyer, standardiser et suivre. À revoir : [Le lean élimine les sept gaspillages (muda)](#le-lean-elimine-les-sept-gaspillages-muda).
5. Il fait une partie des réglages pendant que la machine tourne. À revoir : [Le SMED réduit les changements de série](#le-smed-reduit-les-changements-de-serie).

## L'essentiel

- Le **flux tiré** produit sur demande aval : le **kanban** limite les encours.
  - $\boldsymbol{N = \left\lceil \dfrac{D\, L_T\, (1+\alpha)}{C} \right\rceil}$
- Le **lot de Wilson** équilibre coût de commande et coût de détention :
  - $\boldsymbol{Q^{*} = \sqrt{\dfrac{2\,D\,S}{H}}}$ ; $\boldsymbol{C_{tot}(Q) = \dfrac{D}{Q}S + \dfrac{Q}{2}H}$
- La production au plus juste élimine sept pertes : les 5S pour le poste, la TPM pour la machine, le SMED pour les changements de série.
- La productivité se lit avec le TRS : $P_h = n/t$ et $TRS = A \times P \times Q$.
- Image mentale : la carte kanban qui circule, autorisant un seul conteneur à la fois.
- En GMP : moins de stock = moins de défauts cachés et des délais plus courts.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Dimensionner une boucle kanban | $N = \lceil D L_T (1+\alpha)/C \rceil$ | Ex. 1, 5, 7 |
| Optimiser une commande | lot de Wilson $Q^{*} = \sqrt{2DS/H}$ | Ex. 3, 4, 7 |
| Coût annuel d'un lot | $C_{tot} = (D/Q)S + (Q/2)H$ | Ex. 4 |
| Mesurer la productivité | $P_h = n/t$, TRS | Exemple travaillé |
| Raccourcir un changement de série | $\Delta t = t_{av} - t_{ap}$ | Ex. 6 |
| Cadencer la ligne | takt $T_t$ (ch. 1) | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf) : le modèle de Wilson et ses hypothèses.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : les fonctions et les dérivées au programme.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Kinetic Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/ke.html) : l'énergie cinétique.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Gestion de projet industriel (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [Conduite de projet (1re)](../technologie-premiere/09-projet-technologique.md)
- [Cours — kanban, flux tirés, 5S, SMED, lot de Wilson (recherche YouTube)](https://www.youtube.com/results?search_query=kanban+flux+tires+5S+SMED+lot+Wilson+cours+STI2D+lean)
