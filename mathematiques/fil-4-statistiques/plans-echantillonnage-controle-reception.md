---
id: Timmy-MAT-STA-PECH-001
titre: Plans d'échantillonnage : accepter ou refuser un lot
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, échantillonnage, contrôle de réception, loi binomiale, courbe d'efficacité, risque client, NQA]
metiers: [Qualité fournisseurs, Qualité, Acquisition de moyens industriels, Approvisionnement et logistique]
ordre: 8
resume: Huit cents pièces arrivent, on en contrôle vingt, et il faut dire oui ou non au lot entier. Le cours apprend à calculer la probabilité d'accepter un lot selon sa qualité, à choisir le nombre de pièces à contrôler, et à ne pas faire dire à l'échantillon plus qu'il ne sait.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [loi binomiale](probabilites-conditionnelles-binomiale.md), [estimation et tests](estimation-tests-hypothese.md) · **Sert à** : [qualifier un moyen de production](../../conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md) (conception industrielle), [calcul des besoins](../fil-6-graphes-reseaux/calcul-besoins-mrp.md) (fil 6), [décision de conformité](../fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) (fil 7)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressource R3.04 « Mathématiques appliquées et outils scientifiques » (mot clé « statistiques ») ; apprentissage critique « Mesurer les performances d'un système/produit/procédé en suivant les procédures »

**À la fin de ce cours, vous saurez :**

- délimiter un lot et y prélever au hasard (exercice 1) ;
- calculer la probabilité d'accepter un lot, grand ou petit (exercices 2 et 3) ;
- choisir un nombre de pièces à contrôler (exercice 4) ;
- repérer ce qu'un rapport de contrôle affirme à tort (exercice 5) ;
- comparer des plans, par leur coût ou par la pente de leur courbe (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les entreprises et les valeurs sont inventées. Les plans du cours servent à apprendre le calcul : un vrai contrôle suit le contrat, la norme ou la procédure de l'entreprise.

# Ce que la notion représente

## Cinq cerises pour juger un cageot

Au marché, un cageot de 200 cerises vous tente. Vous en goûtez cinq. Elles sont bonnes, vous achetez.

Et si une cerise sur dix était abîmée ? Chaque cerise goûtée est bonne 9 fois sur 10. Les cinq le sont avec une probabilité d'environ $0{,}9^5 \approx 0{,}59$. Six fois sur dix, vous auriez acheté ce cageot sans rien remarquer.

Goûter les 200 cerises donnerait la réponse exacte. Il ne resterait plus rien à acheter.

![Un cageot où une cerise sur dix est abîmée : sur cent acheteurs qui en goûtent cinq, environ 59 ne remarquent rien et 41 tombent sur au moins une cerise abîmée](img/pech-cerises.svg)

**Sur le schéma.**

- **Partie rouge.** Les acheteurs trompés : leurs cinq cerises étaient bonnes.
- **Partie verte.** Ceux qui ont vu au moins une cerise abîmée.
- **Interprétation.** Un petit échantillon voit mal un défaut rare, et l'erreur est fréquente.

::: facile
On goûte 5 cerises pour juger 200.
Les 5 peuvent être bonnes par hasard.
Le cageot peut quand même être mauvais.
Plus on goûte, moins on se trompe.
:::

## Une règle écrite avant de regarder

AeroRive reçoit 800 inserts filetés. Les mesurer tous prendrait deux jours. La qualité en prélève 20 au hasard, et applique une règle écrite d'avance : au plus 1 mauvais, on accepte le lot ; 2 ou plus, on le refuse.

C'est un **plan d'échantillonnage simple**. Il tient en deux nombres :

- $n = 20$ : la **taille de l'échantillon** ;
- $c = 1$ : le **nombre d'acceptation**, c'est-à-dire le plus grand nombre de pièces mauvaises que l'on tolère dans l'échantillon.

```mermaid
flowchart TB
    L["Lot reçu :<br/>une seule fabrication"] --> P["Tirer n pièces<br/>au hasard"]
    P --> Q["Compter<br/>les mauvaises"]
    Q -->|"au plus c"| A["Lot accepté"]
    Q -->|"plus de c"| R["Lot refusé"]
    R --> T["Tri, retour ou<br/>accord écrit"]
```

Refuser ne veut pas toujours dire renvoyer. Le lot reste bloqué, puis une personne autorisée décide : trier toutes les pièces, les retourner, ou les accepter par écrit pour un usage précis.

La règle s'écrit **avant** le prélèvement. La changer après avoir compté revient à jouer aux dés jusqu'au bon résultat.

::: facile
On choisit 20 pièces au hasard.
On compte les mauvaises.
Avec 0 ou 1 mauvaise, on accepte.
Avec 2 mauvaises, on refuse.
La règle est écrite avant de commencer.
:::

## Deux façons de se tromper

Le hasard du tirage peut tromper dans les deux sens.

| | Bon lot | Mauvais lot |
|---|---|---|
| **on accepte** | tout va bien | le **client** est trompé : des pièces mauvaises partent au montage |
| **on refuse** | le **fournisseur** est puni à tort | tout va bien |

Un plan ne supprime aucune des deux erreurs. Il fixe leur probabilité, et c'est ce que l'on va calculer.

Parfois, l'échantillon ne suffit pas. Pour une pièce dont dépend la sécurité, on contrôle chaque unité, ou l'on demande une autre preuve : essai de type, procédé qualifié, contrôle chez le fournisseur.

::: facile
On peut accepter un mauvais lot.
On peut aussi refuser un bon lot.
Le calcul dit combien de fois cela arrive.
Pour la sécurité, on contrôle toutes les pièces.
:::

> **À retenir** : un plan d'échantillonnage prend une décision sur un lot. Il ne mesure pas sa qualité, et il se trompe avec une probabilité que l'on connaît d'avance.

# Les formules

## La probabilité d'accepter un lot

Le lot contient une proportion $p$ de pièces mauvaises, que personne ne connaît. Si le lot est bien plus grand que l'échantillon, le nombre $X$ de mauvaises pièces prélevées suit la [loi binomiale](probabilites-conditionnelles-binomiale.md) $\mathcal{B}(n \,; p)$. On accepte quand $X \leq c$ :

$$P_a(p) = \sum_{k=0}^{c} \binom{n}{k}\, p^k (1-p)^{n-k}$$

- $P_a(p)$ : la probabilité d'accepter un lot dont la proportion de mauvaises pièces est $p$ ;
- $n$ : la taille de l'échantillon ;
- $c$ : le nombre d'acceptation ;
- $\binom{n}{k}$ : le nombre de façons de placer $k$ mauvaises pièces parmi $n$.

Tracée en fonction de $p$, cette probabilité dessine la **courbe d'efficacité** du plan, en anglais *operating characteristic curve*.

**Ce que cela représente.**

- **Données.** Le plan $n = 20$, $c = 1$, et un lot qui contient 2 % de mauvaises pièces.
- **Méthode.** On additionne deux cas :

  $$P_a = (1-p)^n + n\,p\,(1-p)^{n-1}$$

- **Résultat.** $P_a = 0{,}98^{20} + 20 \times 0{,}02 \times 0{,}98^{19} \approx 0{,}668 + 0{,}272 = 0{,}940$.
- **Interprétation.** Sur 100 lots de cette qualité, on en accepte environ 94 et l'on en refuse 6. Avec 10 % de mauvaises pièces, on en accepterait encore 39.

![Courbe d'efficacité du plan n = 20, c = 1 : la probabilité d'accepter vaut 1 pour un lot parfait, 0,94 à 2 % de pièces mauvaises, 0,52 à 8 % et 0,39 à 10 %](img/pech-courbe.svg)

**Sur le graphe.**

- **Axe horizontal.** La vraie proportion de pièces mauvaises dans le lot.
- **Axe vertical.** La probabilité que le plan accepte ce lot.
- **Interprétation.** La courbe descend en pente douce. Un plan parfait ferait une marche : 1 jusqu'à la limite, puis 0. Il faudrait pour cela contrôler toutes les pièces.

::: demonstration La courbe d'efficacité d'un plan simple

**Données.** Un lot très grand, une proportion $p$ de pièces mauvaises ; $n$ pièces tirées au hasard ; on accepte si $X \leq c$.

**On cherche.** La probabilité $P_a(p)$ d'accepter.

**Raisonnement.** Démonstration directe : on compte les tirages qui donnent $k$ mauvaises pièces, puis on additionne les cas acceptés.

**Étape 1, un tirage précis.** Le lot est très grand : retirer une pièce ne change presque pas $p$, et les tirages sont pratiquement indépendants. Un ordre donné, avec $k$ mauvaises pièces et $n-k$ bonnes, a pour probabilité :

$$p^k (1-p)^{n-k}$$

**Étape 2, tous les ordres.** Il y a $\binom{n}{k}$ places possibles pour les $k$ mauvaises pièces. Ces ordres s'excluent, donc leurs probabilités s'additionnent :

$$P(X = k) = \binom{n}{k}\, p^k (1-p)^{n-k}$$

**Étape 3, les cas acceptés.** Le lot est accepté pour $X = 0$, $X = 1$, et ainsi de suite jusqu'à $X = c$. Ces cas s'excluent aussi.

:::: calcul La somme des cas acceptés
- [3] On additionne les probabilités des cas acceptés :

  $$P_a(p) = P(X=0) + P(X=1) + \dots + P(X=c)$$

- [4] Les deux premiers termes valent :

  $$P(X=0) = (1-p)^n \qquad P(X=1) = n\,p\,(1-p)^{n-1}$$

- [1] On écrit la somme en une fois :

  $$P_a(p) = \sum_{k=0}^{c} \binom{n}{k}\, p^k (1-p)^{n-k}$$

::::

**Conclusion.** La probabilité d'accepter est la somme des $P(X = k)$ pour $k$ de 0 à $c$. C'est un nombre sans unité, compris entre 0 et 1.

**Source.** [Rodolphe Palm, note sur les plans de contrôle qualitatif à la réception, Gembloux (université de Liège), 2008, § 2, contrôle simple](https://orbi.uliege.be/bitstream/2268/81730/1/Macros_Minitab_det_caract_controle_qual.pdf)

:::

## Quand le lot est petit

Dans une caisse de 60 pièces, en retirer 20 change ce qui reste. Les tirages ne sont plus indépendants. On compte alors les échantillons possibles, un par un :

$$P_a = \sum_{k=0}^{c} \frac{\dbinom{M}{k} \dbinom{N-M}{n-k}}{\dbinom{N}{n}}$$

- $N$ : le nombre de pièces du lot ;
- $M$ : le nombre de pièces mauvaises qu'il contient.

C'est la loi **hypergéométrique**. On la prend pour un lot isolé dont la taille est inférieure à **10 fois** celle de l'échantillon. Au-dessus, la loi binomiale suffit.

**Ce que cela représente.**

- **Données.** Un lot de $N = 60$ pièces, dont $M = 6$ mauvaises ; le plan $n = 20$, $c = 1$.
- **Résultat.** $P_a \approx 0{,}077 + 0{,}263 = 0{,}340$.
- **Interprétation.** La loi binomiale donnait 0,392 pour la même proportion de 10 %. Ici, l'échantillon a vu un tiers du lot : il se trompe un peu moins.

::: demonstration Compter les échantillons d'un petit lot

**Données.** Un lot de $N$ pièces, dont $M$ mauvaises ; un échantillon de $n$ pièces tirées sans remise, toutes les poignées ayant la même chance.

**On cherche.** La probabilité de trouver $k$ mauvaises pièces, puis celle d'accepter.

**Raisonnement.** Démonstration directe : on divise le nombre d'échantillons favorables par le nombre total d'échantillons.

**Étape 1, tous les échantillons.** Choisir $n$ pièces parmi $N$ se fait de $\binom{N}{n}$ façons.

**Étape 2, les échantillons favorables.** On choisit $k$ pièces parmi les $M$ mauvaises, et $n-k$ parmi les $N-M$ bonnes. Les deux choix sont libres l'un de l'autre, donc on multiplie :

$$\binom{M}{k} \binom{N-M}{n-k}$$

**Étape 3, la probabilité.** On divise le second nombre par le premier :

$$P(X = k) = \frac{\dbinom{M}{k} \dbinom{N-M}{n-k}}{\dbinom{N}{n}}$$

**Conclusion.** On accepte pour $k$ de 0 à $c$ : la probabilité d'accepter est la somme de ces termes, un nombre sans unité.

**Source.** [Rodolphe Palm, *Plans d'échantillonnage pour le contrôle qualitatif à la réception (macros Minitab)*, Gembloux, 2008, § 2](https://orbi.uliege.be/bitstream/2268/81730/1/Macros_Minitab_det_caract_controle_qual.pdf)

:::

## Choisir n et c à partir de deux risques

On ne choisit pas 20 parce que c'est un chiffre rond. On part de deux qualités :

- $p_0$ : une proportion que l'on veut **accepter** presque toujours, celle d'un bon fournisseur ;
- $p_1$ : une proportion que l'on veut **refuser** presque toujours.

On fixe ensuite un risque pour chacune, souvent 5 % et 10 % :

$$1 - P_a(p_0) \leq \alpha \qquad \text{et} \qquad P_a(p_1) \leq \beta$$

- $\alpha$ : le **risque du fournisseur**, refuser un bon lot ;
- $\beta$ : le **risque du client**, accepter un mauvais lot.

Aucune formule ne donne $n$ et $c$ directement. On essaie $c = 0$, puis $c = 1$, puis $c = 2$… Pour chaque $c$, on prend le plus petit $n$ qui protège le client, et l'on regarde si le fournisseur est protégé aussi.

| $c$ | Plus petit $n$ qui protège le client | Risque du fournisseur |
|---|---|---|
| 0 | 28 | 24,5 % |
| 1 | 48 | 8,3 % |
| 2 | **65** | **2,8 %** |

**Ce que cela représente.**

- **Données.** $p_0 = 1$ %, $p_1 = 8$ %, $\alpha = 5$ %, $\beta = 10$ %.
- **Résultat.** $n = 65$ et $c = 2$, avec $P_a(p_0) \approx 0{,}972$ et $P_a(p_1) \approx 0{,}099$.
- **Interprétation.** « Zéro défaut toléré » a l'air sévère et honnête. Avec 28 pièces, cette règle refuse un bon lot sur quatre.

::: demonstration Pourquoi cette recherche aboutit

**Données.** Une proportion $p$ entre 0 et 1, un nombre d'acceptation $c$ fixé, et $P_a(p)$ pour $n$ pièces.

**On cherche.** L'effet d'une pièce contrôlée en plus, puis celui d'un nombre d'acceptation plus grand.

**Raisonnement.** Démonstration directe : on ajoute une pièce à un échantillon déjà tiré.

**Étape 1, une pièce de plus.** Le nombre de mauvaises pièces reste le même ou augmente de 1. Un échantillon refusé reste donc refusé. Un échantillon accepté le reste, sauf s'il avait exactement $c$ mauvaises pièces et que la nouvelle est mauvaise. On note $P_a^{(n)}$ la probabilité pour $n$ pièces.

:::: calcul L'effet d'une pièce de plus
- [3] Un échantillon accepté devient refusé si deux événements indépendants se produisent, $X = c$ et « la nouvelle pièce est mauvaise » :

  $$P(X = c) \times p$$

- [4] On retire cette probabilité à celle d'accepter :

  $$P_a^{(n+1)}(p) = P_a^{(n)}(p) - p \times P(X = c)$$

- [1] Le terme retiré est positif, donc :

  $$P_a^{(n+1)}(p) \leq P_a^{(n)}(p)$$

::::

La probabilité d'accepter baisse donc quand $n$ augmente. Elle tend vers 0, car on finit toujours par trouver plus de $c$ mauvaises pièces.

**Étape 2, tolérer une pièce de plus.** Passer de $c$ à $c + 1$ ajoute le terme $P(X = c+1)$, qui est positif. La probabilité d'accepter augmente.

**Conclusion.** Pour chaque $c$, il existe un plus petit $n$ qui respecte le risque $\beta$. On augmente $c$ jusqu'à respecter aussi $\alpha$. Les deux risques sont des probabilités, sans unité.

**Source.** [Rodolphe Palm, note sur les plans de contrôle qualitatif à la réception, Gembloux (université de Liège), 2008, § 2, système à deux points](https://orbi.uliege.be/bitstream/2268/81730/1/Macros_Minitab_det_caract_controle_qual.pdf)

:::

Ce choix est un [test d'hypothèse](estimation-tests-hypothese.md) : « le lot est bon » est l'hypothèse à tester, $\alpha$ est le risque de première espèce et $\beta$ celui de seconde espèce.

## Trier les lots refusés

Beaucoup d'entreprises contrôlent toutes les pièces d'un lot refusé, et remplacent les mauvaises. Les lots refusés deviennent alors parfaits. La proportion moyenne de mauvaises pièces qui entre au magasin vaut :

$$\text{AOQ}(p) = p\, P_a(p)\, \frac{N-n}{N}$$

- AOQ (*average outgoing quality*) : la qualité moyenne après contrôle ;
- $N$ et $n$ : les tailles du lot et de l'échantillon.

**Ce que cela représente.**

- **Données.** Des lots de 800 pièces et le plan $n = 65$, $c = 2$.
- **Résultat.** L'AOQ est maximale vers $p = 3{,}5$ % : elle vaut alors environ 1,9 %.
- **Interprétation.** Quand les lots sont bons, il entre peu de défauts. Quand ils sont très mauvais, presque tous sont triés. Le pire est entre les deux.

![Qualité moyenne après contrôle selon la proportion de pièces mauvaises à l'arrivée, plan n = 65, c = 2, lots de 800 : la courbe monte jusqu'à environ 1,9 % pour 3,5 % à l'arrivée, puis redescend ; sans contrôle, la droite monte sans fin](img/pech-aoq.svg)

**Sur le graphe.**

- **Droite grise.** Sans contrôle, il entre autant de défauts qu'il en arrive.
- **Courbe bleue.** Avec le plan et le tri des lots refusés.
- **Interprétation.** Le sommet est une garantie **moyenne**, sur beaucoup de lots. Un lot précis peut faire pire.

::: demonstration La qualité moyenne après tri

**Données.** Des lots de $N$ pièces, avec une proportion $p$ de mauvaises ; un plan de probabilité $P_a(p)$. Toute pièce mauvaise trouvée est remplacée par une bonne.

**On cherche.** La proportion moyenne de pièces mauvaises après le contrôle.

**Raisonnement.** Raisonnement par disjonction de cas, selon que le lot est accepté ou refusé.

**Étape 1, lot refusé.** Toutes les pièces sont contrôlées. Il ne reste aucune mauvaise pièce.

**Étape 2, lot accepté.** Les $n$ pièces de l'échantillon sont bonnes, ou remplacées. Les $N - n$ autres n'ont pas été vues. Elles contiennent en moyenne ce nombre de mauvaises pièces :

$$p\,(N - n)$$

**Étape 3, la moyenne.** On pondère les deux cas par leur probabilité.

:::: calcul La qualité moyenne
- [3] Nombre moyen de mauvaises pièces qui restent dans un lot :

  $$P_a(p) \times p\,(N-n) + (1 - P_a(p)) \times 0$$

- [4] Le second terme est nul :

  $$P_a(p)\, p\,(N-n)$$

- [1] On divise par les $N$ pièces du lot :

  $$\text{AOQ}(p) = p\, P_a(p)\, \frac{N-n}{N}$$

::::

**Conclusion.** C'est la formule annoncée. L'AOQ est une proportion, sans unité. L'étape 2 suppose un grand lot, où l'échantillon ne renseigne presque pas sur les pièces restantes.

**Source.** [Rodolphe Palm, note sur les plans de contrôle qualitatif à la réception, Gembloux (université de Liège), 2008, § 2, contrôle à 100 % des lots rejetés](https://orbi.uliege.be/bitstream/2268/81730/1/Macros_Minitab_det_caract_controle_qual.pdf)

:::

## Lire une norme sans la faire mentir

Les contrats citent souvent la norme ISO 2859-1, dont une nouvelle édition a paru en janvier 2026. Ses tables donnent $n$ et $c$ selon la taille du lot et un **niveau de qualité acceptable** (NQA).

Ce niveau n'est pas une promesse sur chaque lot. Il sert à choisir un plan, pour une **suite** de lots du même fournisseur. La norme prévoit aussi de durcir le contrôle quand les refus se répètent, et de l'alléger après une bonne série.

Trois mots changent le calcul :

- **Attribut ou mesure.** Ici, on classe chaque pièce en bonne ou mauvaise. Si l'on mesure une cote, d'autres plans utilisent la moyenne et l'écart type.
- **Critique.** Un défaut dangereux a sa propre règle : un seul suffit à bloquer le lot, même si $c = 2$.
- **Double.** Un plan double tire un second échantillon si le premier hésite. C'est permis, à condition que ce soit écrit avant.

| Symbole | Signification | Exemple |
|---|---|---|
| $N$, $M$ | pièces du lot, pièces mauvaises du lot | 800 ; inconnu |
| $n$, $c$ | taille de l'échantillon, nombre d'acceptation | 65 ; 2 |
| $p$ | proportion réelle de pièces mauvaises | 2 % |
| $P_a(p)$ | probabilité d'accepter le lot | 0,94 |
| $p_0$, $\alpha$ | bonne qualité, risque du fournisseur | 1 % ; 5 % |
| $p_1$, $\beta$ | mauvaise qualité, risque du client | 8 % ; 10 % |
| $\text{AOQ}$ | qualité moyenne après contrôle | au pire 1,9 % |
| NQA | repère pour choisir un plan dans une norme | 1 % |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Loi binomiale<br/>(terminale)"] --> E["Plan<br/>d'échantillonnage"]
    T["Tests<br/>d'hypothèse"] --> E
    E --> S["Stock utilisable,<br/>calcul des besoins"]
    E --> F["Suivi du<br/>fournisseur"]
    F --> M["Maîtrise<br/>du procédé"]
```

Le cours sur la [loi binomiale](probabilites-conditionnelles-binomiale.md) comparait déjà deux règles d'acceptation. Celui-ci choisit la règle, au lieu de la recevoir.

Le contrôle à l'arrivée constate les défauts, il ne les empêche pas. Quand les refus se répètent, on remonte chez le fournisseur, avec une carte de contrôle et un [calcul de capabilité](msp-capabilite.md). Et tant qu'un lot est bloqué, le [calcul des besoins](../fil-6-graphes-reseaux/calcul-besoins-mrp.md) ne doit pas compter dessus.

# Exemple travaillé

AeroRive reçoit un lot de 800 inserts, en 20 boîtes de 40. Un bon lot de ce fournisseur contient environ 1 % de pièces mauvaises. À 8 %, le montage s'arrête plusieurs fois par jour. AeroRive accepte un risque de 5 % pour le fournisseur, et de 10 % pour elle-même.

**Étape 1, le plan actuel.** On contrôle 20 pièces et l'on en tolère 1 :

$$P_a(0{,}01) \approx 0{,}983 \qquad P_a(0{,}08) \approx 0{,}517$$

Le fournisseur est tranquille. AeroRive, elle, laisse entrer un mauvais lot sur deux.

**Étape 2, la tolérance zéro.** Le chef d'équipe propose 28 pièces, et aucune mauvaise :

$$P_a(0{,}01) \approx 0{,}755 \qquad P_a(0{,}08) \approx 0{,}097$$

AeroRive est protégée. Mais un bon lot sur quatre est refusé, puis trié pour rien.

**Étape 3, un échantillon plus grand.** On contrôle 65 pièces et l'on en tolère 2 :

$$P_a(0{,}01) \approx 0{,}972 \qquad P_a(0{,}08) \approx 0{,}099$$

Les deux risques sont respectés : 2,8 % et 9,9 %. C'est le plan retenu.

![Trois courbes d'efficacité : n = 20, c = 1 reste haute à 8 % ; n = 28, c = 0 tombe dès 1 % ; n = 65, c = 2 passe près de 0,97 à 1 % et près de 0,10 à 8 %](img/pech-trois-plans.svg)

**Sur le graphe.**

- **Trait vert vertical.** Un bon lot, à 1 %. La courbe doit y être haute.
- **Trait rouge vertical.** Un mauvais lot, à 8 %. La courbe doit y être basse.
- **Interprétation.** Changer $c$ seul déplace la courbe. Augmenter $n$ la redresse, et c'est ce qui coûte du temps de contrôle.

**Étape 4, prélever.** On numérote les pièces de 1 à 800, boîte par boîte. Un tirage au hasard donne 65 numéros. Le numéro 387 est dans la dixième boîte, à la vingt-septième place. Personne ne choisit « celles du dessus ».

**Étape 5, décider.** On trouve 3 mauvaises pièces, donc plus que 2 : le lot est refusé. AeroRive le bloque et trie les 735 pièces restantes. Le planificateur est prévenu, car ces inserts ne sont pas encore disponibles.

**Ce que cela représente.**

- **Données.** 3 pièces mauvaises sur 65.
- **Résultat.** $3/65 \approx 4{,}6$ %, au-dessus de la limite du plan.
- **Interprétation.** Le lot n'a pas forcément 4,6 % de mauvaises pièces. Il pourrait en avoir 2 ou 10. Le plan a répondu à une seule question : accepter, ou non.

Ce programme compare les trois plans, puis cherche le plus petit échantillon pour chaque $c$ :

```python run
from math import comb

GOOD, BAD = 0.01, 0.08
SUPPLIER_RISK, CUSTOMER_RISK = 0.05, 0.10


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


def acceptance(size, limit, share):
    """Probabilité d'accepter un lot de proportion share."""
    return sum(
        comb(size, k) * share**k * (1 - share) ** (size - k)
        for k in range(limit + 1)
    )


for size, limit in ((20, 1), (28, 0), (65, 2)):
    good = fr(acceptance(size, limit, GOOD))
    bad = fr(acceptance(size, limit, BAD))
    print(f"n = {size}, c = {limit} : bon {good}, mauvais {bad}")

limit, found = 0, False
while not found:
    size = limit + 1
    while acceptance(size, limit, BAD) > CUSTOMER_RISK:
        size += 1
    risk = 1 - acceptance(size, limit, GOOD)
    found = risk <= SUPPLIER_RISK
    print(f"c = {limit} : n = {size}, risque {fr(100 * risk, 1)} %")
    limit += 1
```

# Pièges classiques

> **Piège classique** : prendre l'échantillon pour le lot.
>
> - **Copie fautive.** « Aucune pièce mauvaise sur 20, donc le lot est parfait. »
> - **Diagnostic.** Un lot à 10 % de mauvaises pièces donne ce résultat 12 fois sur 100, car $0{,}9^{20} \approx 0{,}12$.
> - **Correction.** On écrit : « le lot est accepté par le plan $n = 20$, $c = 1$ ».

> **Piège n°2** : lire le NQA comme une garantie.
>
> - **Copie fautive.** « NQA 1 %, donc chaque lot accepté a moins de 1 % de défauts. »
> - **Diagnostic.** Le NQA sert à choisir un plan pour une suite de lots. Un lot plus mauvais peut passer.
> - **Correction.** On lit la courbe d'efficacité du plan à la proportion qui nous inquiète.

> **Piège n°3** : croire qu'il faut contrôler 10 % du lot.
>
> - **Copie fautive.** « 5 pièces pour un lot de 50, 80 pour un lot de 800 : la protection est la même. »
> - **Diagnostic.** Avec $c = 0$ et 8 % de mauvaises pièces, le petit lot passe environ 6 fois sur 10, le grand presque jamais.
> - **Correction.** C'est surtout le nombre $n$ qui protège, pas le pourcentage prélevé.

> **Piège n°4** : prélever les pièces du dessus.
>
> - **Copie fautive.** « J'ai pris 20 pièces dans la première boîte, c'est bien au hasard. »
> - **Diagnostic.** Une boîte vient d'une seule heure de production. Les 19 autres n'ont aucune chance d'être vues.
> - **Correction.** On tire les numéros des pièces dans tout le lot.

> **Piège n°5** : recommencer jusqu'au bon résultat.
>
> - **Copie fautive.** « Le premier échantillon est mauvais. J'en tire un second, il passe : j'accepte. »
> - **Diagnostic.** À 10 % de mauvaises pièces, le lot passait 39 fois sur 100. Avec cette seconde chance, il passe 63 fois.
> - **Correction.** Un second tirage est permis seulement si le plan, écrit avant, le prévoit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une palette, combien de lots ?

**Difficulté : 1/5**

**Énoncé.** Une palette porte 15 boîtes de la fabrication F17 et 5 boîtes de la fabrication F18, avec 40 inserts par boîte. Le plan est $n = 20$, $c = 1$. Le contrôleur ouvre la boîte du dessus et y prend 20 pièces. Il en trouve une mauvaise, et accepte la palette.

1. Combien de lots y a-t-il, et de quelle taille ?
2. Relever deux erreurs dans le prélèvement.
3. Proposer un prélèvement correct.
4. L'échantillon vient de F17. Que sait-on de F18 ?

**Solution**

1. **Deux lots** : F17, avec $15 \times 40 = 600$ inserts, et F18, avec $5 \times 40 = 200$ inserts.
2. Les deux fabrications sont mélangées dans une seule décision. Et les 20 pièces viennent d'une seule boîte.
3. On traite chaque lot à part. On numérote ses pièces, puis on tire 20 numéros au hasard : 20 pièces pour F17, 20 pour F18.
4. **Rien.** Il faut le contrôler, ou le laisser bloqué.

![Exercice 1 : à gauche, 20 pièces prises dans une seule boîte pour toute la palette ; à droite, les 15 boîtes de F17 et les 5 boîtes de F18 séparées, avec des prélèvements répartis au hasard dans chaque lot](img/pech-ex-palette.svg)

**Sur le graphe.**

- **À gauche.** Une seule boîte est ouverte, les 19 autres sont ignorées.
- **À droite.** Deux lots, deux tirages, deux décisions.
- **Interprétation.** Le calcul de probabilité suppose un tirage au hasard dans un seul lot. Sans cela, la formule ne vaut rien.

::: demonstration

**Données.** $b_1 = 15$ boîtes de F17, $b_2 = 5$ boîtes de F18, $u = 40$ inserts par boîte.

**On cherche.** Le nombre de lots, leur taille, et la part de la palette que le contrôleur pouvait voir.

**Raisonnement.** Démonstration directe : une fabrication forme un lot, puis on compte ses pièces.

**Étape 1, les tailles.** Chaque lot contient toutes les pièces de ses boîtes :

$$N_i = b_i\,u$$

On trouve $N_1 = 15 \times 40 = 600$ et $N_2 = 5 \times 40 = 200$.

**Étape 2, ce qui pouvait être vu.** Une seule boîte était ouverte, sur $b_1 + b_2 = 20$. Les pièces des 19 autres avaient une probabilité nulle d'être tirées.

**Conclusion.** Il y a deux lots, de 600 et 200 inserts. L'échantillon ne représente ni l'un ni l'autre.

:::

## Exercice 2 — Lire un plan des deux côtés

**Difficulté : 2/5**

**Énoncé.** Un plan contrôle 50 pièces et en tolère 1. Le lot est très grand.

1. Écrire la probabilité d'accepter en fonction de $p$.
2. La calculer pour $p = 1$ %. Quel est le risque du fournisseur à cette qualité ?
3. La calculer pour $p = 5$ %. Quel est le risque du client ?
4. Les deux risques sont-ils sous 5 % et 10 % ?

**Solution**

1. $P_a(p) = (1-p)^{50} + 50\,p\,(1-p)^{49}$.
2. $P_a(0{,}01) \approx 0{,}605 + 0{,}306 = 0{,}911$. Le fournisseur se fait refuser un bon lot dans environ **8,9 %** des cas.
3. $P_a(0{,}05) \approx 0{,}077 + 0{,}202 = 0{,}279$. Le client accepte ce lot dans environ **28 %** des cas.
4. **Non**, ni l'un ni l'autre. Il faut augmenter $n$, puis $c$.

![Exercice 2 : courbe d'efficacité du plan n = 50, c = 1, avec 0,911 à 1 % et 0,279 à 5 % ; les écarts α = 0,089 et β = 0,279 sont tracés en couleur](img/pech-ex-risques.svg)

**Sur le graphe.**

- **Trait vert.** Le risque du fournisseur, de la courbe jusqu'à 1.
- **Trait rouge.** Le risque du client, de 0 jusqu'à la courbe.
- **Interprétation.** Les deux risques se lisent sur la même courbe, à deux endroits différents.

::: demonstration

**Données.** $n = 50$ ; $c = 1$ ; $p_0 = 0{,}01$ ; $p_1 = 0{,}05$ ; lot très grand.

**On cherche.** $\alpha = 1 - P_a(p_0)$ et $\beta = P_a(p_1)$.

**Raisonnement.** Démonstration directe : on additionne les probabilités de 0 et de 1 mauvaise pièce.

**Étape 1, la formule.** Avec $c = 1$, il reste deux termes :

$$P_a(p) = (1-p)^n + n\,p\,(1-p)^{n-1}$$

**Étape 2, les deux lots.** On remplace $n$ par 50, puis $p$ par chaque proportion.

:::: calcul Les deux probabilités
- [3] Bon lot, aucune mauvaise pièce, puis une seule :

  $$0{,}99^{50} \approx 0{,}605 \qquad 50 \times 0{,}01 \times 0{,}99^{49} \approx 0{,}306$$

- [4] On additionne :

  $$P_a(0{,}01) \approx 0{,}605 + 0{,}306 = 0{,}911$$

- [3] Mauvais lot, les deux mêmes cas :

  $$0{,}95^{50} \approx 0{,}077 \qquad 50 \times 0{,}05 \times 0{,}95^{49} \approx 0{,}202$$

- [1] On obtient :

  $$P_a(0{,}01) \approx 0{,}911 \qquad P_a(0{,}05) \approx 0{,}279$$

::::

**Conclusion.** $\alpha \approx 8{,}9$ % et $\beta \approx 27{,}9$ %. Le plan ne respecte aucun des deux seuils.

:::

## Exercice 3 — Une caisse de quarante vannes

**Difficulté : 3/5**

**Énoncé.** Une caisse contient 40 vannes. On en contrôle 8, et une seule mauvaise suffit pour refuser la caisse. En réalité, 4 vannes sont mauvaises.

1. Peut-on utiliser la loi binomiale ?
2. Calculer la probabilité d'accepter la caisse.
3. Comparer avec la loi binomiale.
4. Combien de vannes faudrait-il contrôler pour être certain de refuser cette caisse ?

**Solution**

1. **Non.** $40/8 = 5$, c'est moins que 10 : le tirage change la composition de la caisse.

2. Il faut tirer 8 bonnes vannes parmi 36 :

   $$P_a = \frac{\dbinom{36}{8}}{\dbinom{40}{8}} = \frac{30\,260\,340}{76\,904\,685} \approx 0{,}393$$

3. La loi binomiale donne $0{,}9^8 \approx 0{,}430$. Elle surestime le risque du client d'environ 4 points.

4. **37 vannes.** Avec 36, on pourrait encore tomber sur les 36 bonnes.

![Exercice 3 : probabilité d'accepter la caisse selon le nombre de vannes contrôlées, de 1 à 0,9 pour une vanne, 0,393 pour 8, puis presque 0 à partir de 25](img/pech-ex-vannes.svg)

**Sur le graphe.**

- **Points bleus.** Le calcul exact, vanne par vanne.
- **Points gris.** La loi binomiale, toujours un peu au-dessus.
- **Interprétation.** Les deux calculs se séparent quand l'échantillon devient une grande part de la caisse.

::: demonstration

**Données.** $N = 40$ ; $M = 4$ ; $n = 8$ ; $c = 0$ ; tirage sans remise.

**On cherche.** La probabilité de ne tirer aucune mauvaise vanne.

**Raisonnement.** Démonstration directe : on compte les échantillons sans mauvaise vanne.

**Étape 1, la formule.** Les $n$ vannes doivent toutes venir des $N - M$ bonnes :

$$P_a = \frac{\dbinom{N-M}{n}}{\dbinom{N}{n}}$$

**Étape 2, en nombres.** Il y a 36 bonnes vannes, d'où 30 260 340 échantillons favorables sur 76 904 685.

**Étape 3, la certitude.** Le numérateur est nul quand $n$ dépasse $N - M$, soit à partir de 37 vannes.

**Conclusion.** On accepte cette caisse dans 39,3 % des cas. Seul un contrôle de 37 vannes ou plus la refuse à coup sûr.

:::

## Exercice 4 — Un essai qui casse la pièce

**Difficulté : 3/5**

**Énoncé.** Des rivets sont livrés par lots de 10 000. L'essai de traction détruit le rivet. Le client veut accepter un lot à 5 % de rivets faibles au plus 1 fois sur 10. On ne tolère aucun rivet faible dans l'échantillon.

1. Écrire la condition sur $n$, puis la résoudre.
2. Le fournisseur livre d'habitude 0,5 % de rivets faibles. Quelle part de ses lots sera refusée ?
3. Avec $c = 1$, il faut 77 rivets, et 5,7 % de ces lots sont refusés. Un lot refusé coûte 300 € et un rivet essayé 1 €. Quel plan coûte le moins ?
4. Les rivets tiennent un siège d'avion. Que change cette information ?

**Solution**

1. Il faut $0{,}95^n \leq 0{,}10$, donc $n \geq \ln 0{,}10/\ln 0{,}95 \approx 44{,}9$. On essaie **45 rivets**.

2. $1 - 0{,}995^{45} \approx 0{,}202$, soit **un lot sur cinq**, alors qu'ils sont bons.

3. Avec $c = 0$ : $45 + 0{,}202 \times 300 \approx 106$ € par lot. Avec $c = 1$ : $77 + 0{,}057 \times 300 \approx 94$ €. Le second plan casse plus de rivets et coûte moins cher.

4. Un échantillon ne suffit plus. On suit les règles du constructeur : procédé qualifié, matière tracée jusqu'à la coulée, contrôles prévus par le contrat.

![Exercice 4 : coût moyen d'un bon lot, 45 euros d'essais et 61 euros de refus pour c = 0, 77 euros d'essais et 17 euros de refus pour c = 1](img/pech-ex-rivets.svg)

**Sur le graphe.**

- **Partie bleue.** Les rivets détruits par l'essai.
- **Partie rouge.** Le coût moyen des bons lots refusés à tort.
- **Interprétation.** Le plan qui essaie le moins de pièces n'est pas le moins cher.

::: demonstration

**Données.** $p_1 = 0{,}05$ ; $\beta = 0{,}10$ ; $p_0 = 0{,}005$ ; $c = 0$ ; lot de 10 000 rivets.

**On cherche.** Le plus petit $n$, puis le risque du fournisseur.

**Raisonnement.** Démonstration directe : on isole $n$ avec le logarithme, qui est croissant.

**Étape 1, la condition.** Sans mauvais rivet toléré, on accepte avec la probabilité $(1-p_1)^n$ :

$$(1-p_1)^n \leq \beta$$

**Étape 2, isoler $n$.** On passe au logarithme.

:::: calcul La taille de l'échantillon
- [3] La fonction $\ln$ est croissante, donc l'ordre est conservé :

  $$n \ln(1-p_1) \leq \ln \beta$$

- [4] Le nombre $1-p_1$ est plus petit que 1, donc son logarithme est négatif :

  $$\ln(1-p_1) < 0$$

- [1] On divise par ce nombre négatif, et le sens change :

  $$n \geq \frac{\ln \beta}{\ln(1-p_1)}$$

::::

**Étape 3, en nombres.** Le quotient vaut 44,9 environ, donc $n = 45$. Le risque du fournisseur est $1 - 0{,}995^{45} \approx 0{,}202$.

**Conclusion.** On essaie 45 rivets. Le client est protégé, et le fournisseur perd un bon lot sur cinq.

:::

## Exercice 5 — Le rapport trop sûr de lui

**Difficulté : 3/5**

**Énoncé.** Le plan écrit est $n = 20$, $c = 1$, pour un lot de 800 pièces. Un contrôleur rend ce rapport :

« Premier échantillon : 2 mauvaises pièces, sans doute un hasard. Second échantillon : 0 mauvaise. Lot accepté. Le lot est conforme à 100 %. Le plan est au NQA de 1 %, donc il reste au plus 8 pièces mauvaises. »

1. Relever trois erreurs.
2. Quelle décision le plan imposait-il ?
3. On suppose 10 % de mauvaises pièces. Comparer la probabilité d'accepter avec le plan écrit, puis avec cette façon de faire.
4. Réécrire la conclusion en deux phrases exactes.

**Solution**

1. Le second tirage n'était pas prévu. Zéro mauvaise pièce sur 20 ne prouve pas 100 %, d'autant que le premier tirage en a trouvé 2. Et le NQA ne limite pas le nombre de défauts d'un lot.

2. Deux pièces mauvaises, c'est plus que 1 : le lot est **refusé** et bloqué.

3. Avec le plan : 0,392. Avec une seconde chance, on refuse seulement si les deux échantillons échouent : $1 - 0{,}608^2 \approx 0{,}630$.

4. « L'échantillon de 20 pièces en contient 2 mauvaises, et le plan $n = 20$, $c = 1$ refuse le lot. Le lot est bloqué en attendant la décision de la qualité. »

![Exercice 5 : à 10 % de pièces mauvaises, le plan écrit accepte 39 lots sur 100 ; avec un second tirage non prévu, on en accepte 63](img/pech-ex-rapport.svg)

**Sur le graphe.**

- **Barre du haut.** Le plan tel qu'il est écrit.
- **Barre du bas.** Le même plan, avec une seconde chance.
- **Interprétation.** Recommencer un tirage augmente de moitié les mauvais lots acceptés. Personne n'a pourtant triché sur une mesure.

::: demonstration

**Données.** $n = 20$ ; $c = 1$ ; $p = 0{,}10$ ; deux tirages considérés comme indépendants, car le lot est grand.

**On cherche.** La probabilité d'accepter quand on s'autorise un second tirage.

**Raisonnement.** Démonstration directe : on passe par l'événement contraire, « les deux tirages échouent ».

**Étape 1, la formule.** Un tirage échoue avec la probabilité $1 - P_a$. Les deux échouent avec la probabilité $(1-P_a)^2$. On accepte dans tous les autres cas :

$$P_2 = 1 - (1 - P_a)^2$$

**Étape 2, en nombres.** On a $P_a = 0{,}9^{20} + 20 \times 0{,}1 \times 0{,}9^{19} \approx 0{,}392$. On trouve $P_2 \approx 1 - 0{,}608^2 \approx 0{,}630$.

**Conclusion.** Le mauvais lot passe 63 fois sur 100, au lieu de 39.

:::

## Exercice 6 — Contrôler tout, rien, ou un échantillon

**Difficulté : 4/5**

**Énoncé.** AeroRive reçoit des lots de 800 pièces. Contrôler une pièce coûte 2 €. Une mauvaise pièce montée coûte 60 €. On note $p$ la proportion de mauvaises pièces.

1. Écrire le coût d'un lot sans contrôle, puis avec un contrôle de toutes les pièces.
2. Pour quelle proportion les deux coûts sont-ils égaux ?
3. Avec le plan $n = 65$, $c = 2$, un lot refusé est trié. Calculer le coût moyen d'un lot à 1 %, puis à 8 %.
4. Neuf lots sur dix sont à 1 %, le dixième à 8 %. Comparer les trois façons de faire.
5. Et si tous les lots étaient à 1 % ?

**Solution**

1. Sans contrôle : $800 \times p \times 60 = 48\,000\,p$. Contrôle complet : $800 \times 2 = 1\,600$ €.

2. $p = 1\,600/48\,000 = 2/60 \approx 3{,}3$ %. En dessous, contrôler toutes les pièces coûte plus cher que les défauts.

3. On contrôle toujours 65 pièces, soit 130 €. Pour les 735 autres, on paie les défauts si le lot est accepté, le tri s'il est refusé :

   - à 1 % : $130 + 0{,}972 \times 441 + 0{,}028 \times 1\,470 \approx 599$ € ;
   - à 8 % : $130 + 0{,}099 \times 3\,528 + 0{,}901 \times 1\,470 \approx 1\,804$ €.

4. On pondère par 0,9 et 0,1 :

   | Façon de faire | Lot à 1 % | Lot à 8 % | Moyenne |
   |---|---|---|---|
   | aucun contrôle | 480 € | 3 840 € | 816 € |
   | tout contrôler | 1 600 € | 1 600 € | 1 600 € |
   | plan $n = 65$, $c = 2$ | 599 € | 1 804 € | **720 €** |

5. Ne rien contrôler coûterait 480 €, contre 599 € avec le plan. L'échantillonnage sert à repérer les lots **différents**. Avec un fournisseur parfaitement stable, il n'apprend rien.

![Exercice 6 : coût d'un lot selon la proportion de pièces mauvaises ; la droite sans contrôle croise les 1 600 euros du contrôle complet à 3,3 % ; la courbe du plan suit la droite pour les bons lots, passe par le même croisement, puis redescend lentement vers 1 600 euros](img/pech-ex-couts.svg)

**Sur le graphe.**

- **Droite rouge.** Aucun contrôle : le coût monte avec les défauts.
- **Trait gris.** Tout contrôler : 1 600 €, quelle que soit la qualité.
- **Courbe bleue.** Le plan suit la droite rouge pour les bons lots. Ensuite, il revient vers le trait gris.
- **Interprétation.** Le plan n'est jamais le moins cher pour un lot connu d'avance. Il gagne parce qu'on ne le connaît pas.

::: demonstration

**Données.** $N = 800$ ; $n = 65$ ; coût d'un contrôle $c_1 = 2$ € ; coût d'un défaut monté $c_2 = 60$ € ; probabilité d'accepter $P_a(p)$.

**On cherche.** Le coût moyen $K$ d'un lot avec le plan, et la proportion d'équilibre des deux autres façons de faire.

**Raisonnement.** Raisonnement par disjonction de cas, selon que le lot est accepté ou refusé.

**Étape 1, l'équilibre.** Ne rien contrôler coûte $N\,p\,c_2$. Tout contrôler coûte $N\,c_1$.

:::: calcul La proportion d'équilibre
- [3] Les deux coûts sont égaux :

  $$N\,p\,c_2 = N\,c_1$$

- [4] On divise par $N$ :

  $$p\,c_2 = c_1$$

- [1] On divise par $c_2$ :

  $$p = \frac{c_1}{c_2}$$

::::

**Étape 2, le plan.** Le contrôle de l'échantillon coûte $n\,c_1$. Les $N - n$ pièces restantes coûtent des défauts si le lot est accepté, un tri s'il est refusé :

$$K = n\,c_1 + (N-n)\bigl(P_a(p)\,p\,c_2 + (1 - P_a(p))\,c_1\bigr)$$

**Étape 3, en nombres.** L'équilibre est à $2/60 \approx 3{,}3$ %. On trouve $K \approx 599$ € pour $p = 1$ % et $K \approx 1\,804$ € pour $p = 8$ %. La moyenne vaut $0{,}9 \times 599 + 0{,}1 \times 1\,804 \approx 720$ €.

**Conclusion.** Avec ce mélange de lots, le plan coûte environ 720 € par lot, contre 816 € sans contrôle et 1 600 € avec un contrôle complet.

:::

## Exercice 7 — Là où le plan sépare le mieux (exercice pivot : dérivée d'un produit)

**Difficulté : 5/5**

**Énoncé.** On étudie la pente de la courbe d'efficacité. Plus elle est raide, mieux le plan distingue deux lots proches.

![Deux lots voisins, à 4,5 % et 6 % de pièces mauvaises, passent devant le même plan n = 20, c = 1 : la pente de la courbe dit de combien leurs probabilités d'être acceptés diffèrent](img/pech-pivot.svg)

**Rappel.** On sait dériver un produit et étudier le signe d'une dérivée. Voir le cours [Dérivation](../fil-1-linearite/derivation-vitesse.md).

1. Pour $n = 20$ et $c = 1$, montrer que $P_a(p) = (1-p)^{19}(1 + 19p)$.
2. Calculer $P_a'(p)$. Quel est son signe ?
3. Pour quelle proportion la pente est-elle la plus forte ?
4. Calculer cette pente, et l'interpréter.
5. Pour un plan quelconque, on admet que la pente est la plus forte en $p = c/(n-1)$. L'appliquer au plan $n = 65$, $c = 2$. La pente y vaut environ $-17{,}9$. Conclure.

**Solution**

1. On factorise par $(1-p)^{19}$ : $(1-p)^{20} + 20p(1-p)^{19} = (1-p)^{19}\,(1 - p + 20p)$.

2. On trouve $P_a'(p) = -380\,p\,(1-p)^{18}$. Elle est négative entre 0 et 1 : la probabilité d'accepter baisse quand la qualité se dégrade.

3. La pente est la plus forte en $p = 1/19 \approx 5{,}3$ %.

4. $P_a'(1/19) \approx -7{,}6$. Autour de 5 %, **un point** de défauts en plus fait perdre environ **7,6 points** de probabilité d'accepter.

5. Pour $n = 65$ et $c = 2$, le maximum est en $p = 2/64 \approx 3{,}1$ %. La pente est 2,4 fois plus forte. Le plan sépare mieux les lots, et il le fait entre 1 % et 8 %, là où AeroRive en a besoin.

::: demonstration

**Données.** $f(p) = (1-p)^m(1+m\,p)$ sur l'intervalle de 0 à 1, avec $m = n - 1 = 19$.

**On cherche.** La dérivée de $f$, puis la proportion où la pente est la plus forte.

**Raisonnement.** Démonstration directe : on dérive un produit, puis on étudie les variations de la dérivée.

**Étape 1, dériver $f$.** On pose $u = (1-p)^m$ et $v = 1 + m\,p$.

:::: calcul La dérivée de la probabilité d'accepter
- [3] On dérive chaque facteur ; la dérivée de $1-p$ est $-1$ :

  $$u' = -m(1-p)^{m-1} \qquad v' = m$$

- [4] On applique $(uv)' = u'v + uv'$ :

  $$f'(p) = -m(1-p)^{m-1}(1+m\,p) + m(1-p)^m$$

- [4] On met $m(1-p)^{m-1}$ en facteur :

  $$f'(p) = m(1-p)^{m-1}\bigl(-(1+m\,p) + (1-p)\bigr)$$

- [3] La parenthèse se réduit :

  $$-(1+m\,p) + (1-p) = -(m+1)\,p$$

- [1] On obtient :

  $$f'(p) = -m(m+1)\,p\,(1-p)^{m-1}$$

::::

**Étape 2, la pente la plus forte.** On cherche le maximum de $g(p) = p\,(1-p)^{m-1}$.

:::: calcul Le maximum de la pente
- [4] On dérive ce produit :

  $$g'(p) = (1-p)^{m-1} - (m-1)\,p\,(1-p)^{m-2}$$

- [3] On met $(1-p)^{m-2}$ en facteur :

  $$g'(p) = (1-p)^{m-2}(1 - m\,p)$$

- [1] La dérivée est positive avant $p = \frac{1}{m}$ et négative après. Le maximum est en :

  $$p = \frac{1}{m}$$

::::

**Étape 3, en nombres.** Avec $m = 19$, on a $m(m+1) = 380$, donc $f'(p) = -380\,p\,(1-p)^{18}$.

**Conclusion.** La pente est la plus forte en $p = 1/19$, soit environ 5,3 %. Elle vaut $-20 \times (18/19)^{18} \approx -7{,}6$, sans unité.

:::

```python run
from math import comb


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def slope(size, limit, share):
    """Dérivée de la probabilité d'accepter."""
    return (
        -size
        * comb(size - 1, limit)
        * share**limit
        * (1 - share) ** (size - 1 - limit)
    )


for size, limit in ((20, 1), (65, 2)):
    grid = [i / 100000 for i in range(1, 30000)]
    steepest = min(grid, key=lambda p: slope(size, limit, p))
    value = slope(size, limit, steepest)
    print(
        f"n = {size}, c = {limit} : pente {fr(value, 1)}"
        f" à {fr(100 * steepest, 1)} %"
    )
```

![Exercice 7 : pente de la courbe d'efficacité en valeur absolue ; pour n = 20, c = 1, maximum d'environ 7,6 à 5,3 % ; pour n = 65, c = 2, maximum d'environ 17,9 à 3,1 %](img/pech-ex-pente.svg)

**Sur le graphe.**

- **Courbe grise.** Le plan $n = 20$, $c = 1$ : une bosse basse et large.
- **Courbe bleue.** Le plan $n = 65$, $c = 2$ : une bosse haute et étroite.
- **Interprétation.** Un plan distingue bien les lots autour de sa bosse. Loin d'elle, il les traite presque tous de la même façon.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Lina affirme : « Zéro défaut toléré, c'est toujours le meilleur plan. » Vrai ou faux ? Justifiez.
2. Que calcule $P_a(p)$ ?
3. On contrôle 10 pièces et l'on n'en tolère aucune mauvaise. Le lot en contient 20 %. Quelle est la probabilité de l'accepter ?
4. Quand faut-il abandonner la loi binomiale ?
5. Cette question vient du cours sur la capabilité. Que surveille une carte de contrôle, que le contrôle à l'arrivée ne voit pas ?

**Solution**

1. **Faux.** Avec un petit échantillon, cette règle refuse beaucoup de bons lots. À revoir : [Choisir n et c à partir de deux risques](#choisir-n-et-c-a-partir-de-deux-risques).
2. **La probabilité d'accepter un lot** dont la proportion de mauvaises pièces est $p$. À revoir : [La probabilité d'accepter un lot](#la-probabilite-d-accepter-un-lot).
3. **Environ 0,11**, soit 0,8 multiplié 10 fois par lui-même. À revoir : [La probabilité d'accepter un lot](#la-probabilite-d-accepter-un-lot).
4. **Pour un lot isolé plus petit que 10 fois l'échantillon.** À revoir : [Quand le lot est petit](#quand-le-lot-est-petit).
5. **La dérive du procédé**, pendant la fabrication. À revoir : [MSP et capabilité](msp-capabilite.md).

## L'essentiel

- Un plan simple tient en deux nombres : $n$ pièces contrôlées, au plus $c$ mauvaises.
- Un lot, c'est une seule fabrication. On y tire les pièces au hasard.
- Probabilité d'accepter un grand lot :
  - $\boldsymbol{P_a(p) = \displaystyle\sum_{k=0}^{c} \binom{n}{k}\, p^k (1-p)^{n-k}}$
- Deux risques : refuser un bon lot, accepter un mauvais lot.
- On augmente $n$ pour baisser les deux risques à la fois.
- Après tri des lots refusés, la qualité moyenne vaut :
  - $\boldsymbol{\text{AOQ} = p\,P_a(p)\,\dfrac{N-n}{N}}$
- La règle s'écrit avant le tirage, et ne change plus.
- Image mentale : cinq cerises goûtées, et tout un cageot à juger.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un plan | $n$ pièces, au plus $c$ mauvaises | Une règle écrite avant de regarder |
| Juger un plan | courbe d'efficacité $P_a(p)$ | La probabilité d'accepter |
| Traiter un petit lot | loi hypergéométrique, si $N < 10\,n$ | Quand le lot est petit |
| Choisir un plan | deux qualités, deux risques, puis essais | Choisir n et c |
| Choisir $n$ avec $c = 0$ | $n \geq \ln\beta/\ln(1-p_1)$ | Exercice 4 |
| Prévoir la qualité après tri | $\text{AOQ} = p\,P_a(p)(N-n)/N$ | Trier les lots refusés |
| Comparer au contrôle complet | équilibre à $p = c_1/c_2$ | Exercice 6 |
| Trouver où le plan sépare le mieux | $p = c/(n-1)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*OC Curves*, manuel de statistique du National Institute of Standards and Technology (NIST), États-Unis (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm) : courbe d'efficacité et qualité moyenne après contrôle.
- [*What kinds of Lot Acceptance Sampling Plans are there?*, même manuel (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm) : plans simples et doubles, deux risques, niveau de qualité acceptable.
- [Rodolphe Palm, *Macros Minitab pour la détermination des caractéristiques des plans d'échantillonnage*, Gembloux, 2008](https://orbi.uliege.be/bitstream/2268/81730/1/Macros_Minitab_det_caract_controle_qual.pdf) : choix entre les deux lois, plan passant par deux points.
- [ISO 2859-1:2026, règles d'échantillonnage pour les contrôles par attributs (boutique AFNOR, en anglais)](https://www.boutique.afnor.org/en-gb/standard/iso-285912026/sampling-procedures-for-inspection-by-attributes-part-1-sampling-schemes-in/xs146479/459247) : la norme en vigueur, payante. Ses tables ne sont pas reprises ici.

## Vidéos et liens

- [Vidéo — Dr. Farouk Hammami : contrôle de la qualité par échantillonnage](https://youtu.be/JCNzpoT5FH8)
- [YouTube — plan d'échantillonnage et contrôle de réception](https://www.youtube.com/results?search_query=plan+d%27%C3%A9chantillonnage+contr%C3%B4le+de+r%C3%A9ception+NQA)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
