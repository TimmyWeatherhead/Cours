---
id: Timmy-PHY-FLU-PHYD-001
titre: Puissance hydraulique et vérins
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, hydraulique, puissance hydraulique, vérin, pompe, rendement, pertes de charge, limiteur de pression, centrale hydraulique]
metiers: [Maintenance, Conception mécanique et calcul]
ordre: 3
resume: Une huile sous pression transporte une puissance, égale à la pression multipliée par le débit. En pratique, P (kW) = p (bar) × Q (L/min) / 600. Dans une centrale, la pompe reçoit cette puissance d'un moteur, et le vérin la rend en force et en vitesse. À chaque étape, une part se perd en chaleur dans l'huile. Ce cours calcule ces pertes pour choisir le moteur.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [débit et continuité](debit-continuite.md) (Tle) et [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md) · outil mathématique : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : refroidir une centrale avec le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; ce cours la prépare

**À la fin de ce cours, vous saurez :**

- calculer la force et la vitesse d'un vérin (exercices 1 et 5) ;
- calculer une puissance hydraulique avec la règle des 600 (exercices 2 et 4) ;
- compter les pertes d'un circuit et l'échauffement de l'huile (exercices 3 et 6) ;
- remonter la chaîne de puissance pour choisir un moteur (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Une presse d'atelier pousse des tonnes avec un simple tuyau d'huile. Un **vérin** fait ce travail : c'est un cylindre où l'huile pousse un piston. D'où vient l'énergie, et combien s'en perd-il en route ?

**Place dans les programmes.** Au lycée général, on étudie la force pressante et le rendement en Première, puis le débit en Terminale. La puissance hydraulique et les pertes de charge n'y sont pas : ce cours de BAC+1 les ajoute.

**Les pressions de ce cours sont relatives.** Ce sont celles que lit un manomètre, qui indique 0 dans l'air. La pression atmosphérique agit des deux côtés du vérin : on ne la compte pas.

## Effort fois flux

<!-- zone-niveau effort-flux : Première → BAC+1 -->
::: niveau Première
En Première, on calcule la puissance électrique reçue par un appareil. Une **puissance** est une énergie transférée par seconde, en watts (W) : 1 W, c'est 1 J par seconde. Une huile sous pression transporte, elle aussi, une puissance.

La force pressante sur un piston de surface $S$ vaut $F = p \times S$, où $p$ est la pression. Quand le piston avance de $L$, il balaie le volume $V = S \times L$. La force fournit donc le travail $W = F \times L = p \times S \times L = p \times V$.

Prenons de l'huile à 120 bar, soit $1{,}2 \times 10^7$ Pa. Une pompe en envoie 5 L, soit $5 \times 10^{-3}$ m³, chaque minute. Elle transfère $1{,}2 \times 10^7 \times 5 \times 10^{-3} = 60\,000$ J en 60 s, donc $60\,000 / 60 = 1\,000$ W, ou 1 kW.

Le volume qui passe chaque seconde s'appelle le **débit**, étudié en Terminale. La puissance de l'huile est la pression fois le débit, comme la puissance électrique est la tension fois l'intensité. Un radiateur sous 230 V, parcouru par 4,35 A, reçoit aussi $230 \times 4{,}35 \approx 1\,000$ W.

Le dessin montre un troisième cas, un moteur qui tourne. Sa puissance est le produit de son **couple**, l'effort de rotation, par sa vitesse de rotation : $6{,}37 \times 157 \approx 1\,000$ W.
:::

::: niveau Terminale
En Terminale, on étudie le **débit volumique** d'un fluide incompressible, $Q = V / \Delta t$, en m³/s. On connaît depuis la Première la force pressante, $F = p \times S$, et la puissance $P$, une énergie transférée par seconde.

Quand l'huile à la pression $p$ pousse un piston de surface $S$ sur la distance $L$, elle fournit le travail $W = p \times S \times L = p \times V$. Ici, $V$ est le volume d'huile entré. Pendant la durée $\Delta t$, la puissance vaut donc $P = p \times V / \Delta t = p \times Q$.

Prenons 120 bar, soit $1{,}2 \times 10^7$ Pa, et 5 L/min, soit $5 \times 10^{-3} / 60$ m³/s. L'huile transporte $1{,}2 \times 10^7 \times 5 \times 10^{-3} / 60 = 1\,000$ W.

La pression joue le rôle d'un **effort**, le débit celui d'un **flux**. En électricité, l'effort est la tension et le flux l'intensité : $230 \times 4{,}35 \approx 1\,000$ W. Pour un moteur qui tourne, ce sont le couple et la vitesse angulaire : $6{,}37 \times 157 \approx 1\,000$ W.
:::

::: niveau BAC+1
Dans trois domaines de l'atelier, une puissance est le produit d'un **effort** et d'un **flux**. En électricité (courant continu ou radiateur), c'est la tension fois l'intensité ; en rotation, le couple fois la vitesse angulaire ; en hydraulique, la **pression** fois le **débit**.

Par exemple, 120 bar sous 5 L/min transportent 1 kW, à peu près autant que 230 V sous 4,35 A : $230 \times 4{,}35 \approx 1\,000$ W.
:::

![Une même forme de puissance dans trois domaines, effort fois flux : en électricité, P = U I, 230 V × 4,35 A ≈ 1 kW ; en mécanique de rotation, P = C ω, 6,37 N·m × 157 rad/s ≈ 1 kW ; en hydraulique, P = p Q, 120 bar × 5 L/min = 1 kW](img/hyd-analogie.svg)

::: facile
La puissance dit combien d'énergie passe chaque seconde.
En hydraulique, elle vient de la pression et du débit.
Une forte pression avec un grand débit donne une grande puissance.
:::

## La chaîne de la centrale

<!-- zone-niveau chaine-centrale : Première → BAC+1 -->
::: niveau Première
Une centrale hydraulique est une **chaîne énergétique**. Le moteur électrique fait tourner la pompe. La pompe envoie l'huile dans les conduites. L'huile pousse le piston du vérin, qui pousse la pièce. Chaque convertisseur a son **rendement** : la puissance utile divisée par la puissance reçue.

Prenons l'exemple du cours. Le vérin d'une presse pousse une charge de 8 kN sur 0,2 m en 3 s. Le travail de la force vaut $8\,000 \times 0{,}2 = 1\,600$ J. La puissance utile vaut donc $1\,600 / 3 \approx 533$ W.

La force demandée fixe la pression, car $p = F / S$. La pompe, elle, fixe la vitesse : elle envoie ≈ 31,4 L d'huile par minute. Ce volume par minute est le **débit**. Avec deux fois plus d'huile, le piston irait deux fois plus vite.

Chaque étage perd une part de la puissance qu'il reçoit. Aux ≈ 533 W utiles, il faut ajouter ≈ 180 W perdus au vérin et ≈ 105 W dans les conduites. La pompe envoie donc ≈ 818 W à l'huile. Avec un rendement de 0,85, elle reçoit $818 / 0{,}85 \approx 962$ W.
:::

::: niveau Terminale
Une centrale hydraulique convertit l'énergie en plusieurs étages. Le moteur électrique entraîne la pompe. La pompe impose le **débit volumique** $Q$, et la charge du vérin impose la pression. Le vérin rend la puissance en force et en vitesse.

La force pressante sur le piston de surface $S$ vaut $F = p \times S$ : la force demandée fixe la pression. La conservation du débit donne $Q = S \times v$ : le débit fixe la vitesse, $v = Q / S$.

Dans l'exemple du cours, un piston de ≈ 78,54 cm² parcourt 0,2 m en 3 s, soit ≈ 0,0667 m/s. Il demande $7{,}854 \times 10^{-3} \times 0{,}2 / 3 \approx 5{,}24 \times 10^{-4}$ m³/s, soit ≈ 31,4 L/min.

Chaque étage perd une part de la puissance qu'il reçoit. Une charge de 8 kN poussée à cette vitesse reçoit ≈ 533 W. Le vérin en perd ≈ 180 W et les conduites ≈ 105 W : la pompe fournit ≈ 818 W à l'huile. Avec un rendement de 0,85, elle absorbe $818 / 0{,}85 \approx 962$ W.
:::

::: niveau BAC+1
Une centrale hydraulique convertit l'énergie en plusieurs étages. Le moteur électrique entraîne la pompe. La pompe crée le débit ; la charge, qui résiste, fait monter la pression. Le vérin rend la puissance en force et en vitesse, $F = p \times S$ et $v = Q / S$. Chaque étage perd une part de la puissance qu'il reçoit.

Trois appareils règlent l'huile. Le **distributeur** l'envoie d'un côté ou de l'autre du piston. Le **limiteur de pression** s'ouvre à la pression réglée et renvoie l'huile au réservoir. L'**étrangleur** freine l'huile dans un passage étroit pour réduire la vitesse du vérin.
:::

```mermaid
flowchart TB
    M["Moteur<br/>électrique"] --> P["Pompe<br/>crée le débit"]
    P --> L["Conduites et<br/>distributeur"]
    L --> V["Vérin<br/>force et vitesse"]
    P --> C["Pertes<br/>en chaleur"]
    L --> C
    V --> C
```

> **À retenir** : la pression suit la force, le débit fixe la vitesse ; la puissance réunit les deux.

::: facile
Le moteur fait tourner la pompe.
La pompe pousse l'huile vers le vérin.
Le vérin pousse la pièce.
À chaque étape, une part de l'énergie chauffe l'huile.
:::

## Les pertes deviennent chaleur

<!-- zone-niveau pertes-chaleur : Première → BAC+1 -->
::: niveau Première
En Première, on a vu que les frottements ne conservent pas l'énergie mécanique : l'énergie perdue chauffe les objets qui frottent. Dans une centrale, l'huile frotte dans les conduites, les coudes et le distributeur.

Ce frottement fait baisser la pression le long du circuit. Dans l'exemple du cours, l'huile perd 2 bar, soit $2 \times 10^5$ Pa, entre la pompe et le vérin. Cette baisse s'appelle une **perte de charge**, notée $\Delta p$.

La puissance de l'huile est la pression fois le volume qui passe chaque seconde, ici ≈ $5{,}24 \times 10^{-4}$ m³. L'huile perd donc $2 \times 10^5 \times 5{,}24 \times 10^{-4} \approx 105$ W, qui la chauffent.

Le réservoir doit céder cette énergie à l'air de l'atelier ; sinon l'huile, trop chaude, devient trop fluide, puis se dégrade.
:::

::: niveau Terminale
En Terminale, la relation de Bernoulli décrit l'écoulement d'un fluide incompressible sans frottement. Dans une conduite horizontale de section constante, elle prévoit la même pression à l'entrée et à la sortie.

Une huile réelle frotte dans les conduites, les coudes et le distributeur. Sa pression baisse de $\Delta p$ : c'est une **perte de charge**. La puissance perdue vaut $\Delta p \times Q$.

Dans l'exemple du cours, 2 bar sous ≈ $5{,}24 \times 10^{-4}$ m³/s font $2 \times 10^5 \times 5{,}24 \times 10^{-4} \approx 105$ W, transférés à l'huile sous forme thermique.

Le réservoir évacue cette énergie vers l'air par un flux thermique. S'il n'y suffit pas, l'huile, trop chaude, devient trop fluide, puis se dégrade.
:::

::: niveau BAC+1
Quand l'huile traverse une conduite, un coude ou un distributeur, sa pression baisse de $\Delta p$ : c'est une **perte de charge**. La puissance perdue, $\Delta p \times Q$, chauffe l'huile. Le réservoir doit l'évacuer, sinon l'huile devient trop fluide, puis se dégrade.

Dans le vérin, l'huile chassée de l'autre côté du piston résiste aussi : sa pression, appelée **contre-pression**, coûte une part de la puissance.
:::

::: facile
L'huile frotte dans les tuyaux.
Ce frottement la réchauffe.
Le réservoir sert aussi à la refroidir.
:::

# Les formules

## La puissance hydraulique

La puissance transportée par l'huile est le produit de sa pression par son débit :

$$P = p \times Q$$

À l'atelier, on lit des bars et des litres par minute. La même formule devient la **règle des 600** :

$$P \text{ (kW)} = \frac{p \text{ (bar)} \times Q \text{ (L/min)}}{600}$$

- $P$ est la puissance, en W, et $p$ la pression relative de l'huile, en Pa ;
- $Q$ est le débit, en m³/s.

Par exemple, 60 bar sous 10 L/min transportent $60 \times 10 / 600 = 1$ kW.

**Ce que cela représente.**

- **Données.** Une pompe débite 15 L/min sous 120 bar.
- **Méthode.** En unités du système international (SI), $p = 1{,}2 \times 10^7$ Pa et $Q = 2{,}5 \times 10^{-4}$ m³/s ; la règle des 600 évite la conversion.
- **Résultat.** $P = 1{,}2 \times 10^7 \times 2{,}5 \times 10^{-4} = 3\,000$ W, et $120 \times 15 / 600 = 3$ kW.
- **Interprétation.** Sur le diagramme, cette puissance est l'aire du rectangle : large comme le débit, haut comme la pression.

![Diagramme pression-débit : la puissance hydraulique est l'aire du rectangle p × Q ; à 120 bar et 15 L/min, P = 12 × 10⁶ Pa × 2,5 × 10⁻⁴ m³/s = 3 000 W, soit 120 × 15 / 600 = 3 kW](img/hyd-diagramme.svg)

::: demonstration La puissance hydraulique et la règle des 600

**Données.** De l'huile incompressible, à la pression relative $p$ constante, pousse un piston de surface $S$. Le piston avance de $L$ pendant la durée $t$, à vitesse constante. Le débit $Q$ est le volume entré divisé par la durée.

**On cherche.** La puissance $P$ fournie par l'huile, puis son écriture avec les unités de l'atelier.

**Raisonnement.** Démonstration directe : on calcule le travail de la force pressante, puis on le divise par la durée.

:::: calcul La puissance en unités SI
- [3] La force pressante $p \, S$ se déplace de $L$ dans son propre sens. Son travail vaut :

  $$W = p \, S \times L$$

- [4] Le produit $S \, L$ est le volume $V$ d'huile entré dans le vérin :

  $$W = p \, V$$

- [3] La puissance est le travail divisé par la durée :

  $$P = \frac{W}{t} = p \times \frac{V}{t}$$

- [1] Le quotient $V / t$ est le débit :

  $$P = p \times Q$$

::::

:::: calcul La règle des 600
- [3] Un bar vaut $10^5$ Pa et un litre $10^{-3}$ m³. On note $p_{\text{bar}}$ et $Q_{\text{L/min}}$ les valeurs lues à l'atelier :

  $$P = p_{\text{bar}} \times 10^5 \times \frac{Q_{\text{L/min}} \times 10^{-3}}{60}$$

- [4] Dans cette expression en watts, $10^5 \times 10^{-3} = 100$, et $100 / 60 = 1 / 0{,}6$ :

  $$P = \frac{p_{\text{bar}} \times Q_{\text{L/min}}}{0{,}6}$$

- [1] On divise par 1 000 pour passer en kilowatts :

  $$P_{\text{kW}} = \frac{p_{\text{bar}} \times Q_{\text{L/min}}}{600}$$

::::

**Conclusion.** La puissance vaut $p \times Q$ en watts dans le SI, et $p \times Q / 600$ en kilowatts avec des bars et des litres par minute.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Pompe »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf). La puissance y est écrite $\rho \, g \, Q \, H$ : le produit $\rho \, g \, H$ est la pression.

:::

## La force et la vitesse du vérin

L'huile sous pression pousse la face pleine du piston, de surface $S$. De l'autre côté, la tige occupe une partie de la place : l'huile n'appuie que sur un anneau, la **face annulaire**. La force de sortie et la vitesse valent :

$$F = p \, S - p_{\text{retour}} \, S_{\text{ann}} \qquad v = \frac{Q}{S}$$

- $S = \pi D^2 / 4$ est la surface du piston, de diamètre $D$ ;
- $S_{\text{ann}} = \pi (D^2 - d^2) / 4$ est celle de la face annulaire, où $d$ est le diamètre de la tige ;
- $p_{\text{retour}}$ est la contre-pression, en Pa. Si elle est nulle, on retrouve $F = p \, S$.

Par exemple, un piston de 10 cm² sous 100 bar pousse avec $10^7 \times 10^{-3} = 10\,000$ N, sans contre-pression.

**Ce que cela représente.**

- **Données.** Un piston de ≈ 78,54 cm² reçoit ≈ $5{,}236 \times 10^{-4}$ m³ d'huile par seconde.
- **Méthode.** On divise le débit par la surface, $v = Q / S$.
- **Résultat.** $v = 5{,}236 \times 10^{-4} / (7{,}854 \times 10^{-3}) \approx 0{,}0667$ m/s.
- **Interprétation.** À débit égal, un piston deux fois plus grand avance deux fois moins vite, mais pousse deux fois plus fort à la même pression.

::: demonstration La force et la vitesse d'un vérin

**Données.** L'huile, incompressible, est à la pression $p$ sur la face pleine $S$ et à la pression $p_{\text{retour}}$ sur la face annulaire $S_{\text{ann}}$. Le piston avance à la vitesse constante $v$. On néglige son poids, les frottements des joints et les fuites.

**On cherche.** La force $F$ exercée sur la charge et la vitesse $v$.

**Raisonnement.** Démonstration directe : le principe fondamental de la statique donne la force, la conservation du volume donne la vitesse.

**Étape 1, la force.** À vitesse constante, les forces sur le piston se compensent. L'huile le pousse avec $p \, S$. La charge le retient avec $F$, et l'huile de retour avec $p_{\text{retour}} \, S_{\text{ann}}$ :

$$p \, S = F + p_{\text{retour}} \, S_{\text{ann}}$$

On soustrait la force de l'huile de retour des deux côtés :

$$F = p \, S - p_{\text{retour}} \, S_{\text{ann}}$$

**Étape 2, la vitesse.** Pendant une durée $t$, le piston avance de $v \, t$ et libère le volume $S \, v \, t$. L'huile entrée, $Q \, t$, le remplit exactement :

$$Q \, t = S \, v \, t$$

On divise par $S \, t$, qui n'est pas nul :

$$v = \frac{Q}{S}$$

**Conclusion.** La force, en newtons, vient des pressions. La vitesse, en m/s, vient du débit.

**Source.** [Loïc Josse, « Un actionneur : le vérin en translation », revue *Technologie* n° 205, 2016, Éduscol, sciences et techniques industrielles (STI)](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/11831/11831-205-p46.pdf), pour les surfaces, la force et la vitesse. [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Conservation de la masse : exemple »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf), pour le débit.

:::

## Les pertes de charge

Quand un débit $Q$ perd la pression $\Delta p$ dans une conduite ou un appareil, la puissance perdue vaut :

$$P_{\text{pertes}} = \Delta p \times Q$$

- $\Delta p$ est la baisse de pression entre l'entrée et la sortie, en Pa ;
- la règle des 600 marche aussi : $\Delta p$ en bar et $Q$ en L/min donnent des kilowatts.

Par exemple, un filtre qui fait perdre 3 bar à 20 L/min chauffe l'huile de $3 \times 20 / 600 = 0{,}1$ kW.

**Ce que cela représente.**

- **Données.** Les conduites de la presse perdent 2 bar sous ≈ 31,4 L/min.
- **Méthode.** On applique $P_{\text{pertes}} = \Delta p \times Q$ avec la règle des 600.
- **Résultat.** $P_{\text{pertes}} = 2 \times 31{,}4 / 600 \approx 0{,}105$ kW, soit ≈ 105 W.
- **Interprétation.** Cette puissance n'atteint jamais la charge : elle chauffe l'huile.

::: demonstration La puissance perdue par une perte de charge

**Données.** Le même débit $Q$ d'huile entre à la pression $p_1$ et sort à la pression $p_2 = p_1 - \Delta p$. L'entrée et la sortie ont la même section et la même hauteur.

**On cherche.** La puissance $P_{\text{pertes}}$ perdue entre l'entrée et la sortie.

**Raisonnement.** Démonstration directe : on compare la puissance qui entre et celle qui sort.

**Étape 1, les deux puissances.** L'huile entre avec la puissance $p_1 \, Q$ et sort avec $p_2 \, Q$. La section et la hauteur ne changent pas, donc l'énergie de vitesse et celle de pesanteur non plus.

**Étape 2, la différence.** Aucune pièce mobile ne reçoit de travail. Ce qui manque à la sortie est donc perdu :

$$P_{\text{pertes}} = p_1 \, Q - p_2 \, Q = (p_1 - p_2) \, Q$$

On reconnaît la perte de charge :

$$P_{\text{pertes}} = \Delta p \times Q$$

**Conclusion.** La puissance perdue, en watts, est transformée en chaleur par le frottement de l'huile.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Bilan d'énergie » : la différence de pression équivaut à l'énergie dissipée](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

## Les rendements de la chaîne

Le rendement $\eta$ (lettre grecque « êta ») d'un étage est la puissance qui en sort, divisée par celle qui y entre. Pour remonter de la charge vers le moteur, on divise par les rendements de tous les étages :

$$P_{\text{absorbée}} = \frac{P_{\text{utile}}}{\eta_1 \times \eta_2 \times \cdots \times \eta_n}$$

- $P_{\text{utile}}$ est la puissance reçue par la charge, en W : $P_{\text{utile}} = F \times v$ ;
- $P_{\text{absorbée}}$ est la puissance que la pompe reçoit de son moteur, en W ;
- $\eta_1$, $\eta_2$… sont les rendements, sans unité, entre 0 et 1.

Par exemple, pour 850 W à fournir à l'huile, une pompe de rendement 0,85 absorbe $850 / 0{,}85 = 1\,000$ W.

**Ce que cela représente.**

- **Données.** Pour la presse de l'exemple travaillé, les rendements valent 0,85 (pompe), ≈ 0,872 (conduites) et ≈ 0,748 (vérin). La charge reçoit ≈ 533 W.
- **Méthode.** Le rendement global est leur produit : $\eta = 0{,}85 \times 0{,}872 \times 0{,}748 \approx 0{,}554$.
- **Résultat.** $P_{\text{absorbée}} = P_{\text{utile}} / \eta \approx 533 / 0{,}554 \approx 962$ W.
- **Interprétation.** On divise en remontant vers le moteur, on multiplie en descendant vers la charge.

::: demonstration Le rendement d'une chaîne

**Données.** Une chaîne de $n$ étages. L'étage numéro $k$ reçoit la puissance $P_{k-1}$ et rend la puissance $P_k = \eta_k \, P_{k-1}$. La chaîne absorbe $P_0$ et fournit $P_n$ à la charge.

**On cherche.** La puissance absorbée $P_0$, écrite avec $P_n$ et les rendements.

**Raisonnement.** Démonstration directe : on suit la puissance d'un étage au suivant.

**Étape 1, enchaîner les étages.** Le premier étage rend $\eta_1 \, P_0$. Le deuxième en rend la part $\eta_2$, et ainsi de suite jusqu'au dernier :

$$P_n = \eta_1 \times \eta_2 \times \cdots \times \eta_n \times P_0$$

**Étape 2, isoler la puissance absorbée.** Les rendements ne sont pas nuls : on divise par leur produit.

$$P_0 = \frac{P_n}{\eta_1 \times \eta_2 \times \cdots \times \eta_n}$$

**Conclusion.** Avec $P_0 = P_{\text{absorbée}}$ et $P_n = P_{\text{utile}}$, en watts, c'est la formule du cours. Le produit des rendements est le rendement global.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Pompe », pour la définition du rendement](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression relative, en Pa ; 1 bar = $10^5$ Pa | 120 bar en sortie de pompe |
| $Q$ | débit, en m³/s ; 1 L/min ≈ $1{,}667 \times 10^{-5}$ m³/s | 15 L/min |
| $P$ | puissance, en W | 3 kW pour 120 bar et 15 L/min |
| $\Delta p$ | perte de charge, en Pa | 2 bar dans les conduites |
| $\eta$ | rendement d'un étage, sans unité | pompe : 0,85 |
| $S$, $D$ | surface et diamètre du piston, en m² et en m | ≈ 78,54 cm² pour un diamètre de 100 mm |
| $S_{\text{ann}}$, $d$ | surface de la face annulaire et diamètre de la tige | ≈ 53,91 cm² pour une tige de 56 mm |
| $L$ | course du vérin, en m | 0,2 m |
| $h \, S_{\text{air}}$ | puissance cédée à l'air par degré d'écart, en W/K ; $S_{\text{air}}$ est la surface extérieure du réservoir | 15 W/K |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Puissance hydraulique<br/>et vérins (BUT)"]
    D["Débit et<br/>continuité (Tle)"] --> N
    R["Puissance et<br/>rendement (fil 3)"] --> N
    M["Moteurs<br/>électriques (fil 5)"] --> N
    N --> T["Chaleur et<br/>transferts (fil 6)"]
    click S href "pression-statique-fluides.md"
    click D href "debit-continuite.md"
    click R href "../fil-3-energie-puissance/puissance-rendement.md"
    click M href "../fil-5-electricite-signaux/electromecanique-moteurs.md"
    click T href "../fil-6-thermique/chaleur-transferts.md"
```

La [statique](pression-statique-fluides.md) donnait la force, $F = p \times S$ ; le [débit](debit-continuite.md) donnait la vitesse, $v = Q / S$. Leur produit est la puissance, $F \times v = p \times Q$.

On la compte étage par étage comme dans [puissance et rendement](../fil-3-energie-puissance/puissance-rendement.md), jusqu'au [moteur électrique](../fil-5-electricite-signaux/electromecanique-moteurs.md) qui entraîne la pompe.

Les pertes chauffent l'huile : le cours [chaleur et transferts](../fil-6-thermique/chaleur-transferts.md) dit à quelle température le réservoir se stabilise. Ce cours termine le fil 7.

# Exemple travaillé

**La presse pousse une charge de 8 kN sur 200 mm en 3 s.**

Le vérin a un diamètre de 100 mm et une tige de 56 mm. La chambre de retour reste à 5 bar, les conduites et le distributeur perdent 2 bar, le rendement de la pompe vaut 0,85. On néglige les frottements des joints et les fuites du vérin. On cherche la puissance absorbée par la pompe.

**Étape 1, vitesse et débit.** La surface du piston vaut $S = \pi D^2 / 4 = \pi \times 0{,}1^2 / 4 \approx 7{,}854 \times 10^{-3}$ m², soit ≈ 78,54 cm².

$$v = \frac{L}{t} = \frac{0{,}2}{3} \approx 0{,}0667 \text{ m/s} \qquad Q = S \, v = 7{,}854 \times 10^{-3} \times \frac{0{,}2}{3} \approx 5{,}236 \times 10^{-4} \text{ m}^3/\text{s}$$

Soit ≈ 31,4 L/min.

**Étape 2, la pression dans le vérin.** La contre-pression agit sur la face annulaire. Avec $d = 0{,}056$ m, $S_{\text{ann}} = \pi (0{,}1^2 - 0{,}056^2) / 4 \approx 5{,}391 \times 10^{-3}$ m², soit ≈ 53,91 cm². À vitesse constante, le piston est en équilibre :

$$p \, S = F + p_{\text{retour}} \, S_{\text{ann}}$$

On divise par $S$ :

$$p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} = \frac{8\,000 + 5 \times 10^5 \times 5{,}391 \times 10^{-3}}{7{,}854 \times 10^{-3}} \approx 13{,}6 \text{ bar}$$

**Étape 3, les puissances.**

- À l'entrée du vérin : $P_{\text{vérin}} = p \, Q \approx 1{,}362 \times 10^6 \times 5{,}236 \times 10^{-4} \approx 713$ W.
- En sortie de pompe, 2 bar de plus : $P_{\text{hyd}} = (p + \Delta p) \, Q \approx 15{,}62 \times 31{,}42 / 600 \approx 0{,}818$ kW.
- Sur l'arbre de la pompe : $P_{\text{absorbée}} = P_{\text{hyd}} / \eta \approx 818 / 0{,}85 \approx 962$ W.

**Étape 4, le bilan.** La charge reçoit $P_{\text{utile}} = F \, v = 8\,000 \times 0{,}2 / 3 \approx 533$ W. Le rendement global vaut $\eta = P_{\text{utile}} / P_{\text{absorbée}} \approx 533 / 962 \approx 0{,}554$. Le reste, $962 - 533 = 429$ W, se perd en chaleur pendant la course.

**Étape 5, contrôler.** On additionne les pertes de chaque étage. La contre-pression coûte $p_{\text{retour}} \, S_{\text{ann}} \, v \approx 2\,695 \times 0{,}2 / 3 \approx 180$ W, les conduites ≈ 105 W et la pompe $962 - 818 = 144$ W. Le total, 429 W, redonne le bilan.

![Flux de puissance de la presse pour une course de 200 mm en 3 s : la pompe absorbe ≈ 962 W ; elle en perd ≈ 144 W, il reste ≈ 818 W hydrauliques ; les conduites et le distributeur en perdent ≈ 105 W, il reste ≈ 713 W à l'entrée du vérin ; la contre-pression en coûte ≈ 180 W ; ≈ 533 W poussent la charge de 8 kN ; rendement global ≈ 0,554](img/hyd-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** La puissance se rétrécit à chaque étage, de ≈ 962 W à ≈ 533 W.
- **Les flèches rouges.** La pompe, les conduites et la contre-pression perdent ≈ 144 W, ≈ 105 W et ≈ 180 W.
- **Interprétation.** La contre-pression est la plus grosse perte : la supprimer ferait gagner plus qu'une pompe sans aucune perte.

# Pièges classiques

> **Piège classique** : dimensionner sur la force seule. **Copie fautive :** « la presse demande 13,6 bar, je choisis la pompe sur cette pression ». **Diagnostic :** la force fixe la pression, mais le temps de cycle fixe le débit. **Correction :** on calcule aussi $Q = S \, L / t$, soit ≈ 31,4 L/min pour 200 mm en 3 s.

> **Piège n°2** : oublier la contre-pression. **Copie fautive :** « $p = F / S = 8\,000 / (7{,}854 \times 10^{-3})$, soit 10,2 bar ». **Diagnostic :** l'huile de retour pousse contre le mouvement. **Correction :** 5 bar sur ≈ 53,91 cm² ajoutent ≈ 2 695 N, un tiers de la charge : il faut ≈ 13,6 bar.

> **Piège n°3** : multiplier par le rendement en remontant vers le moteur. **Copie fautive :** « l'huile reçoit 818 W, donc la pompe absorbe $818 \times 0{,}85 \approx 695$ W ». **Diagnostic :** une pompe absorberait moins qu'elle ne fournit. **Correction :** on divise, $818 / 0{,}85 \approx 962$ W ; l'erreur sous-estime le moteur de ≈ 28 %.

> **Piège n°4** : mélanger les unités de la règle des 600. **Copie fautive :** « $P = 1{,}2 \times 10^7 \times 15 / 600 = 300\,000$ kW ». **Diagnostic :** la règle attend des bars, pas des pascals. **Correction :** 120 bar et 15 L/min donnent $120 \times 15 / 600 = 3$ kW.

> **Piège n°5** : croire que l'huile qui passe par le limiteur ne coûte rien. **Copie fautive :** « 15 L/min retournent au réservoir sans pousser le vérin, donc sans perte ». **Diagnostic :** la pompe a mis cette huile sous pression. **Correction :** sous 120 bar, on perd $120 \times 15 / 600 = 3$ kW en chaleur (exercice 3).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La force et la vitesse d'un vérin

**Difficulté : 1/5**

Un vérin de diamètre 63 mm est alimenté à 100 bar par une pompe de 20 L/min. Sa course vaut 300 mm. L'huile de retour part au réservoir sans contre-pression, et l'on néglige les frottements.

1. Calculer la surface du piston et la force de sortie.
2. Calculer la vitesse de sortie et la durée de la course.

**Solution**

1. **Force.** $S = \pi \times 0{,}063^2 / 4 \approx 3{,}117 \times 10^{-3}$ m² ; $F = p \, S = 10^7 \times 3{,}117 \times 10^{-3} \approx 31\,170$ N, soit ≈ 31,2 kN.
2. **Vitesse.** $Q \approx 3{,}333 \times 10^{-4}$ m³/s ; $v = Q / S \approx 0{,}1069$ m/s, soit ≈ 0,107 m/s ; la course dure $0{,}3 / 0{,}1069 \approx 2{,}81$ s.

::: demonstration

**Données.** $D = 0{,}063$ m ; $p = 100$ bar $= 10^7$ Pa ; $Q = 20$ L/min ; course $L = 0{,}3$ m.

**On cherche.** La force de sortie, la vitesse de sortie et la durée de la course.

**Raisonnement.** Démonstration directe : la pression donne la force, $F = p S$ ; le débit donne la vitesse, $v = Q / S$.

**Étape 1, les formules.** La surface du piston est celle d'un disque de diamètre $D$. La course $L$ est parcourue à vitesse constante :

$$F = p \, \frac{\pi D^2}{4} \qquad v = \frac{4 \, Q}{\pi D^2} \qquad t = \frac{L}{v}$$

**Étape 2, les valeurs.** On remplace. Le débit vaut $20 \times 10^{-3} / 60 \approx 3{,}333 \times 10^{-4}$ m³/s et la surface ≈ $3{,}117 \times 10^{-3}$ m² :

$$F = 10^7 \times 3{,}117 \times 10^{-3} = 31\,170 \text{ N}$$

La vitesse est le débit divisé par la surface :

$$v = \frac{3{,}333 \times 10^{-4}}{3{,}117 \times 10^{-3}} \approx 0{,}1069 \text{ m/s}$$

La course dure $0{,}3 / 0{,}1069 \approx 2{,}81$ s.

**Conclusion.** Le vérin pousse avec environ 31,2 kN et sort à environ 0,107 m/s : la course de 300 mm dure environ 2,81 s.

:::

```python run
from math import pi

BORE_M = 0.063
PRESSURE_PA = 100e5
FLOW_M3_S = 20e-3 / 60
STROKE_M = 0.3


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


area = pi * BORE_M ** 2 / 4
speed = FLOW_M3_S / area
force_kn = PRESSURE_PA * area / 1000
stroke_time = STROKE_M / speed
print(f"surface : {fr(area * 1e3)} × 10^-3 m² ; force : {fr(force_kn, 1)} kN")
print(f"vitesse : {fr(speed)} m/s ; "
      f"durée de la course : {fr(stroke_time, 2)} s")
```

![Exercice 1 : vérin Ø 63 alimenté à 100 bar et 20 L/min ; la pression donne la force, ≈ 31,2 kN ; le débit donne la vitesse, ≈ 0,107 m/s ; course de 300 mm en ≈ 2,81 s](img/hyd-verin-63.svg)

**Sur le schéma.**

- **La flèche rouge.** Sans contre-pression, la force ne dépend que de la pression et de la surface.
- **La flèche verte.** La vitesse ne dépend que du débit et de la surface.
- **Interprétation.** Pour aller plus vite, on augmente le débit ; pour pousser plus fort, la pression ou le diamètre. Mais un piston plus grand avance moins vite au même débit.

## Exercice 2 — La règle des 600

**Difficulté : 2/5**

Calculer la puissance hydraulique, en kW, de trois centrales :

1. 100 bar et 10 L/min ;
2. 200 bar et 25 L/min ;
3. 300 bar et 40 L/min.
4. Dans la troisième centrale, 80 % de cette puissance arrive à la charge. Quelle puissance se perd en chaleur ?

**Solution**

1. $100 \times 10 / 600 \approx 1{,}67$ kW.

2. $200 \times 25 / 600 \approx 8{,}33$ kW.

3. $300 \times 40 / 600 = 20$ kW.

4. Il se perd 20 % de 20 kW, soit $0{,}2 \times 20 = 4$ kW. C'est la puissance de deux gros radiateurs électriques : cette huile devra être refroidie.

La règle des 600 vient de la formule $P = p \times Q$ : sa [démonstration](#la-puissance-hydraulique) est dans le cours. Le programme compare les deux calculs.

```python run
PA_PER_BAR = 1e5
M3_PER_LITRE = 1e-3
SECONDS_PER_MINUTE = 60
W_PER_KW = 1000
RULE_DIVISOR = 600                     # bar × L/min pour 1 kW

power_units = ((100, 10), (200, 25), (300, 40))     # bar, L/min

for pressure_bar, flow_l_min in power_units:
    pressure_pa = pressure_bar * PA_PER_BAR
    flow_m3_s = flow_l_min * M3_PER_LITRE / SECONDS_PER_MINUTE
    si_power_kw = pressure_pa * flow_m3_s / W_PER_KW
    rule_power_kw = pressure_bar * flow_l_min / RULE_DIVISOR
    line = f"{pressure_bar} bar et {flow_l_min} L/min : {si_power_kw:.2f} kW "
    line += f"(règle : {rule_power_kw:.2f} kW)"
    print(line.replace(".", ","))
```

![Puissance hydraulique P = p Q / 600 en kW, en fonction du débit en L/min, pour 100, 200 et 300 bar : 100 bar et 10 L/min donnent ≈ 1,67 kW ; 200 bar et 25 L/min, ≈ 8,33 kW ; 300 bar et 40 L/min, 20 kW](img/hyd-graphe-ex1.svg)

**Sur le graphe.**

- **Les trois droites.** À pression fixée, la puissance est proportionnelle au débit : c'est une droite qui passe par l'origine.
- **Les points.** Chaque centrale se lit sur la droite de sa pression.
- **Interprétation.** Doubler la pression ou doubler le débit double la puissance.

## Exercice 3 — L'étrangleur qui chauffe

**Difficulté : 3/5**

Une pompe à **cylindrée fixe** envoie le même volume d'huile à chaque tour : elle débite toujours 40 L/min. Son limiteur est réglé à 120 bar. Le vérin n'a besoin que de 25 L/min sous 100 bar. Un étrangleur règle sa vitesse, et le surplus de débit retourne au réservoir par le limiteur. On ne compte pas les autres pertes.

1. Calculer la puissance fournie par la pompe et la puissance utile au vérin.
2. Calculer la puissance perdue dans l'étrangleur et dans le limiteur.
3. Le réservoir cède à l'air 50 W par degré d'écart : $h \, S_{\text{air}} = 50$ W/K. En marche continue, de combien l'huile est-elle plus chaude que l'air à l'équilibre ?
4. On monte une pompe à **cylindrée variable**, qui ne débite que les 25 L/min utiles, sous 110 bar. Que deviennent les pertes et l'échauffement ?

**Solution**

1. Pompe : $120 \times 40 / 600 = 8$ kW. Vérin : $100 \times 25 / 600 \approx 4{,}17$ kW.

2. Étrangleur : $20 \times 25 / 600 \approx 0{,}83$ kW. Limiteur : $120 \times 15 / 600 = 3$ kW. Au total, ≈ 3,83 kW partent en chaleur, et le rendement tombe à ≈ 52 %.

3. À l'équilibre, l'air reçoit toute la puissance perdue : $\Delta\theta = 3\,833 / 50 \approx 77$ °C. Dans un atelier à 20 °C, l'huile approcherait 100 °C : il faut réduire les pertes.

4. La pompe variable fournit $110 \times 25 / 600 \approx 4{,}583$ kW. Elle ne perd que $4{,}583 - 4{,}167 \approx 0{,}42$ kW, soit un échauffement de $416 / 50 \approx 8{,}3$ °C.

::: demonstration

**Données.** Pompe : 40 L/min, 120 bar ; vérin : 25 L/min, 100 bar ; $h \, S_{\text{air}} = 50$ W/K ; pompe variable : 25 L/min, 110 bar.

**On cherche.** Les puissances de la pompe et du vérin, les pertes de l'étrangleur et du limiteur, puis l'échauffement $\Delta\theta$ de l'huile à l'équilibre.

**Raisonnement.** Démonstration directe : puissance hydraulique $P = p \times Q$ de chaque débit, bilan de puissance, puis équilibre thermique du réservoir.

:::: calcul Puissances de la pompe et du vérin
- [3] La puissance vaut la pression fois le débit :

  $$P = \frac{p \times Q}{600}$$

- [4] $P_{\text{pompe}} = 120 \times 40 / 600 = 8$ kW ; $P_{\text{vérin}} = 100 \times 25 / 600 \approx 4{,}17$ kW.
- [1] La pompe fournit 8 kW, le vérin en utilise ≈ 4,17 kW.

::::

:::: calcul Pertes
- [3] Chaque perte vaut la chute de pression fois le débit qui la traverse :

  $$P_{\text{pertes}} = \Delta p \times Q$$

- [4] Étrangleur : $(120 - 100) \times 25 / 600 \approx 0{,}83$ kW ; limiteur, qui laisse chuter la pression de 120 bar à 0 : $120 \times (40 - 25) / 600 = 3$ kW.
- [2] Total : $P_{\text{pertes}} \approx 0{,}83 + 3 \approx 3{,}83$ kW, et $P_{\text{pompe}} - P_{\text{vérin}} \approx 8 - 4{,}17 \approx 3{,}83$ kW : le bilan est fermé.
- [1] ≈ 3,83 kW partent en chaleur.

::::

:::: calcul Échauffement du réservoir
- [3] À l'équilibre, le réservoir évacue vers l'air toute la chaleur reçue, $P_{\text{pertes}} = h \, S_{\text{air}} \, \Delta\theta$, donc :

  $$\Delta\theta = \frac{P_{\text{pertes}}}{h \, S_{\text{air}}}$$

- [4] $\Delta\theta = 3\,833 / 50 \approx 76{,}7$ °C ; avec la pompe variable, $(4\,583 - 4\,167) / 50 \approx 8{,}3$ °C.
- [1] L'huile s'échaufferait de ≈ 77 °C avec la pompe fixe, de ≈ 8,3 °C avec la pompe variable.

::::

**Conclusion.** La pompe fixe gaspille ≈ 3,83 kW sur 8 kW et chauffe l'huile de ≈ 77 °C. Une pompe à cylindrée variable ramène les pertes à ≈ 0,42 kW.

:::

```python run
RULE_DIVISOR = 600                 # bar × L/min pour 1 kW
W_PER_KW = 1000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


pump_flow, pump_pressure = 40, 120             # L/min, bar
cylinder_flow, cylinder_pressure = 25, 100     # L/min, bar
variable_pump_pressure = 110                   # bar
heat_transfer = 50                             # h S_air, en W/K

pump_power = pump_pressure * pump_flow / RULE_DIVISOR
useful_power = cylinder_pressure * cylinder_flow / RULE_DIVISOR
throttle_drop = pump_pressure - cylinder_pressure
throttle_loss = throttle_drop * cylinder_flow / RULE_DIVISOR
relief_flow = pump_flow - cylinder_flow
relief_loss = pump_pressure * relief_flow / RULE_DIVISOR
losses = throttle_loss + relief_loss
temperature_rise = W_PER_KW * losses / heat_transfer
variable_pump_power = variable_pump_pressure * cylinder_flow / RULE_DIVISOR
variable_losses = variable_pump_power - useful_power
variable_rise = W_PER_KW * variable_losses / heat_transfer
print(f"pompe {fr(pump_power)} kW ; utile {fr(useful_power)} kW")
print(f"étrangleur {fr(throttle_loss)} kW ; limiteur {fr(relief_loss)} kW ; "
      f"pertes {fr(losses)} kW")
print(f"échauffement : {fr(temperature_rise, 1)} °C")
print(f"pompe variable : pertes {fr(variable_losses)} kW ; "
      f"échauffement {fr(variable_rise, 1)} °C")
```

![Diagramme pression-débit de la centrale à pompe fixe de 40 L/min réglée à 120 bar : le vérin utilise 25 L/min à 100 bar, ≈ 4,17 kW ; l'étrangleur perd 20 bar sur 25 L/min, ≈ 0,83 kW ; le limiteur renvoie 15 L/min au réservoir sous 120 bar, 3 kW ; la pompe fournit 8 kW, dont ≈ 3,83 kW partent en chaleur](img/hyd-graphe-ex2.svg)

**Sur le graphe.**

- **Le grand rectangle.** La pompe fournit 120 bar × 40 L/min, soit 8 kW.
- **Le rectangle vert.** Seuls ≈ 4,17 kW servent au vérin.
- **Les rectangles orange et rouge.** L'étrangleur et le limiteur transforment ≈ 3,83 kW en chaleur.
- **Interprétation.** Régler une vitesse en étranglant un débit trop grand coûte cher : près de la moitié de la puissance part en chaleur.

## Exercice 4 — Le moteur hydraulique d'un convoyeur

**Difficulté : 3/5**

Un convoyeur de copeaux est entraîné par un **moteur hydraulique** : l'huile y fait tourner un arbre. Sa **cylindrée**, le volume d'huile avalé à chaque tour, vaut $V_g = 50$ cm³. Il reçoit 30 L/min sous une différence de pression de 150 bar entre son entrée et sa sortie. On néglige les fuites et les frottements.

1. Calculer sa vitesse de rotation, en tr/min.
2. Calculer la puissance hydraulique qu'il reçoit.
3. En déduire son couple $C$, puis montrer que $C = \Delta p \, V_g / (2\pi)$.

**Solution**

1. **Vitesse.** $Q = 30$ L/min $= 30\,000$ cm³/min, donc $N = Q / V_g = 30\,000 / 50 = 600$ tr/min.
2. **Puissance.** $P = 150 \times 30 / 600 = 7{,}5$ kW.
3. **Couple.** $\omega = 2\pi \times 600 / 60 \approx 62{,}83$ rad/s, donc $C = P / \omega = 7\,500 / 62{,}83 \approx 119{,}4$ N·m. La formule, démontrée ci-dessous, donne la même valeur : $\Delta p \, V_g / (2\pi) = 15 \times 10^6 \times 50 \times 10^{-6} / (2\pi) \approx 119{,}4$ N·m.

::: demonstration

**Données.** $V_g = 50 \times 10^{-6}$ m³/tr ; $Q = 30$ L/min $= 30\,000$ cm³/min ; $\Delta p = 150$ bar $= 15 \times 10^6$ Pa.

**On cherche.** La vitesse, la puissance et le couple du moteur hydraulique.

**Raisonnement.** Démonstration directe : chaque tour avale une cylindrée, donc $Q = V_g \, N$ ; la puissance hydraulique, $\Delta p \, Q$, devient sans pertes la puissance mécanique $C \, \omega$.

**Étape 1, le couple.** Avec $N$ en tr/min, le débit vaut $Q = V_g \, N / 60$ en m³/s et $\omega = 2\pi N / 60$. On égale les deux puissances :

$$C = \frac{\Delta p \, Q}{\omega} = \frac{\Delta p \, V_g \, N / 60}{2\pi N / 60}$$

On simplifie par $N / 60$ :

$$C = \frac{\Delta p \, V_g}{2\pi}$$

**Étape 2, les valeurs.** La vitesse vaut $N = 30\,000 / 50 = 600$ tr/min. La puissance vaut $P = 15 \times 10^6 \times 5 \times 10^{-4} = 7\,500$ W. Le couple vaut $C = 15 \times 10^6 \times 50 \times 10^{-6} / (2\pi) \approx 119{,}4$ N·m.

**Conclusion.** Le moteur tourne à 600 tr/min, reçoit 7,5 kW et donne un couple d'environ 119,4 N·m. Le couple dépend de la pression, la vitesse du débit.

:::

```python run
from math import pi

DISPLACEMENT_M3 = 50e-6
FLOW_M3_S = 30e-3 / 60
PRESSURE_DROP_PA = 150e5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


speed_rpm = FLOW_M3_S / DISPLACEMENT_M3 * 60
power = PRESSURE_DROP_PA * FLOW_M3_S
omega = 2 * pi * speed_rpm / 60
print(f"vitesse : {fr(speed_rpm, 0)} tr/min ; "
      f"puissance : {fr(power / 1000)} kW")
torque = PRESSURE_DROP_PA * DISPLACEMENT_M3 / (2 * pi)
print(f"couple P / ω : {fr(power / omega)} N·m")
print(f"couple Δp Vg / 2π : {fr(torque)} N·m")
```

![Exercice 4 : couple du moteur hydraulique de 50 cm³ par tour en fonction de la différence de pression ; la droite passe par l'origine, ≈ 0,796 N·m par bar, et par le point rouge, ≈ 119,4 N·m à 150 bar ; la vitesse, 600 tr/min, est fixée par le débit de 30 L/min](img/hyd-hydromoteur.svg)

**Sur le graphe.**

- **La droite bleue.** Le couple est proportionnel à la différence de pression : ≈ 0,796 N·m par bar.
- **Le point rouge.** À 150 bar, il vaut ≈ 119,4 N·m.
- **Interprétation.** Comme pour le vérin, la pression fait l'effort et le débit fait la vitesse ; leur produit fait la puissance.

## Exercice 5 — Le montage différentiel

**Difficulté : 4/5**

Un vérin de diamètre 80 mm, avec une tige de 56 mm, est alimenté par une pompe de 30 L/min. On calcule la force qu'il donne quand la pression atteint 100 bar, sans frottement ni perte de charge.

En **montage normal**, la chambre côté tige se vide au réservoir, sans contre-pression. En **montage différentiel**, on la relie à la chambre côté fond : l'huile chassée côté tige rejoint celle de la pompe.

1. En montage normal, calculer la vitesse et la force de sortie.
2. En montage différentiel, la pression est la même dans les deux chambres. Montrer que la force vaut $p \times S_{\text{tige}}$ et la vitesse $Q / S_{\text{tige}}$, où $S_{\text{tige}}$ est la section de la tige. Les calculer.
3. Comparer les puissances dans les deux montages.

**Solution**

1. **Normal.** $S = \pi \times 0{,}08^2 / 4 \approx 5{,}027 \times 10^{-3}$ m², $v = 5 \times 10^{-4} / S \approx 0{,}0995$ m/s, $F = 10^7 \times S \approx 50{,}3$ kN.
2. **Différentiel.** $S_{\text{tige}} = \pi \times 0{,}056^2 / 4 \approx 2{,}463 \times 10^{-3}$ m² : $v \approx 0{,}203$ m/s et $F \approx 24{,}6$ kN. La démonstration établit les deux formules. La tige sort environ 2 fois plus vite, avec environ 2 fois moins de force.
3. **Puissance.** $50{,}3 \times 0{,}0995 \approx 5{,}0$ kW en montage normal et $24{,}6 \times 0{,}203 \approx 5{,}0$ kW en différentiel. C'est la puissance de la pompe, $100 \times 30 / 600 = 5$ kW : elle ne change pas.

::: demonstration

**Données.** $D = 0{,}08$ m ; $d = 0{,}056$ m ; $Q = 30$ L/min $= 5 \times 10^{-4}$ m³/s ; $p = 10^7$ Pa.

**On cherche.** Vitesse et force de sortie dans les deux montages, puis la puissance.

**Raisonnement.** Démonstration directe : on écrit l'équilibre des forces sur le piston et la conservation des volumes entre les deux chambres.

**Étape 1, montage normal.** Seule la chambre côté fond est sous pression : $F = p \, S$ et $v = Q / S$.

**Étape 2, force différentielle.** La même pression pousse sur la face pleine $S$ et retient sur la face annulaire $S - S_{\text{tige}}$ :

$$F = p \, S - p \, (S - S_{\text{tige}}) = p \, S_{\text{tige}}$$

**Étape 3, vitesse différentielle.** La chambre côté fond reçoit $Q$, plus le débit chassé côté tige :

$$S \, v = Q + (S - S_{\text{tige}}) \, v$$

Le terme $S \, v$ se simplifie, donc $S_{\text{tige}} \, v = Q$. On divise par $S_{\text{tige}}$ :

$$v = \frac{Q}{S_{\text{tige}}}$$

**Étape 4, puissance.** Dans les deux montages, la surface se simplifie dans le produit : $F \, v = p \, Q$.

**Étape 5, les valeurs.** On remplace :

- **Normal.** $F = 10^7 \times 5{,}027 \times 10^{-3} = 50\,270$ N et $v = 5 \times 10^{-4} / (5{,}027 \times 10^{-3}) \approx 0{,}0995$ m/s.
- **Différentiel.** $F = 10^7 \times 2{,}463 \times 10^{-3} = 24\,630$ N et $v = 5 \times 10^{-4} / (2{,}463 \times 10^{-3}) \approx 0{,}203$ m/s.
- **Puissance.** $p \, Q = 10^7 \times 5 \times 10^{-4} = 5\,000$ W.

**Conclusion.** Le montage différentiel multiplie la vitesse par ≈ 2,04, de 0,0995 m/s à 0,203 m/s. Il divise la force par le même nombre, de 50,3 kN à 24,6 kN, et la puissance reste 5 kW. Il convient aux approches rapides, sous faible effort.

:::

```python run
from math import pi

BORE_M = 0.080
ROD_M = 0.056
FLOW_M3_S = 30e-3 / 60
PRESSURE_PA = 100e5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


full_area = pi * BORE_M ** 2 / 4
rod_area = pi * ROD_M ** 2 / 4
for label, area in (("normal", full_area), ("différentiel", rod_area)):
    speed = FLOW_M3_S / area
    force = PRESSURE_PA * area
    print(f"{label} : v = {fr(speed, 4)} m/s ; F = {fr(force / 1000)} kN ; "
          f"F v = {fr(force * speed / 1000, 2)} kW")
```

![Exercice 5 : les deux montages du vérin Ø 80, tige 56, à 30 L/min et 100 bar ; montage normal : 50,3 kN à 0,0995 m/s ; montage différentiel : 24,6 kN à 0,203 m/s ; même puissance, 5 kW](img/hyd-differentiel.svg)

**Sur le schéma.**

- **En haut.** En montage normal, l'huile de la chambre côté tige part au réservoir.
- **En bas.** En montage différentiel, elle rejoint la chambre côté fond : le débit qui pousse le piston grandit.
- **Interprétation.** On échange de la force contre de la vitesse, à puissance égale ; c'est le même échange qu'avec un réducteur mécanique.

## Exercice 6 — La centrale de la presse

**Difficulté : 4/5**

On reprend la presse de l'exemple travaillé, mais la course de 200 mm doit se faire en 2 s. La charge, 8 kN, et la contre-pression, 5 bar, ne changent pas. Les pertes de charge des conduites croissent comme le carré du débit : 2 bar à 31,4 L/min deviennent 4,5 bar. Le cycle dure 10 s.

Hors de la course de travail, on néglige les pertes. On suppose que toutes les pertes, pompe comprise, chauffent l'huile.

![Centrale hydraulique de la presse : un moteur électrique entraîne la pompe, qui aspire dans le réservoir ; un limiteur de pression protège le circuit ; le distributeur envoie l'huile au vérin de diamètre 100 mm, qui pousse une charge de 8 kN ; le retour passe par le réservoir, qui évacue la chaleur](img/hyd-montage.svg)

1. Calculer le débit, la pression dans le vérin et la puissance utile.
2. Calculer la pression en sortie de pompe et la puissance absorbée par la pompe. Quel moteur choisir, entre 1,5 kW et 2,2 kW, pour qu'il ne soit jamais surchargé ?
3. Le réservoir échange $h \, S_{\text{air}} = 15$ W/K avec l'air de l'atelier, à 20 °C. À quelle température l'huile se stabilise-t-elle ?

**Solution**

1. $v = 0{,}2 / 2 = 0{,}1$ m/s, $Q \approx 7{,}854 \times 10^{-4}$ m³/s, soit ≈ 47,1 L/min ; la pression ne dépend que des efforts, qui n'ont pas changé : ≈ 13,6 bar ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.

2. $p_{\text{pompe}} \approx 13{,}6 + 4{,}5 \approx 18{,}1$ bar ; $P_{\text{hyd}} = 18{,}1 \times 47{,}1 / 600 \approx 1{,}42$ kW ; $P_{\text{absorbée}} = 1\,423 / 0{,}85 \approx 1\,674$ W. Le moteur de 1,5 kW serait surchargé pendant la course : on prend 2,2 kW.

3. Pertes pendant la course : $1\,674 - 800 \approx 874$ W, durant 2 s sur 10 s, soit ≈ 175 W en moyenne. $\Delta\theta \approx 175 / 15 \approx 11{,}7$ °C : l'huile se stabilise vers ≈ 31,7 °C.

::: demonstration

**Données.** $F = 8\,000$ N ; $S \approx 7{,}854 \times 10^{-3}$ m² ; $S_{\text{ann}} \approx 5{,}391 \times 10^{-3}$ m² ; course 0,2 m en 2 s ; $p_{\text{retour}} = 5$ bar ; $\Delta p = 4{,}5$ bar ; $\eta_{\text{pompe}} = 0{,}85$ ; $h \, S_{\text{air}} = 15$ W/K.

**On cherche.** Le débit $Q$, la pression $p$, la puissance utile, la puissance absorbée par la pompe et la température $\theta$ de l'huile à l'équilibre.

**Raisonnement.** Démonstration directe : continuité, équilibre du piston et puissance hydraulique, puis rendement de la pompe et équilibre thermique du réservoir.

:::: calcul Débit, pression et puissance utile
- [3] On écrit la continuité, l'équilibre du piston et la puissance utile :

  $$Q = S \, v \qquad p = \frac{F + p_{\text{retour}} \, S_{\text{ann}}}{S} \qquad P_{\text{utile}} = F \, v$$

- [4] $Q \approx 7{,}854 \times 10^{-3} \times 0{,}1 \approx 7{,}854 \times 10^{-4}$ m³/s, soit $7{,}854 \times 10^{-4} \times 60\,000 \approx 47{,}1$ L/min ; $p = (8\,000 + 2\,695) / (7{,}854 \times 10^{-3}) \approx 1{,}362 \times 10^6$ Pa ; $P_{\text{utile}} = 8\,000 \times 0{,}1 = 800$ W.
- [1] Il faut ≈ 47,1 L/min sous ≈ 13,6 bar pour 800 W utiles.

::::

:::: calcul Puissance absorbée par la pompe
- [3] On ajoute la perte de charge, puis on divise par le rendement :

  $$P_{\text{absorbée}} = \frac{(p + \Delta p) \times Q}{\eta_{\text{pompe}}}$$

- [4] $(1{,}362 \times 10^6 + 0{,}45 \times 10^6) \times 7{,}854 \times 10^{-4} \approx 1\,423$ W, puis $1\,423 / 0{,}85 \approx 1\,674$ W.
- [1] La pompe absorbe ≈ 1 674 W : on choisit le moteur de 2,2 kW.

::::

:::: calcul Température de l'huile
- [3] On moyenne les pertes sur le cycle, puis on écrit l'équilibre du réservoir :

  $$\overline{P} = \left(P_{\text{absorbée}} - P_{\text{utile}}\right) \frac{t_{\text{course}}}{t_{\text{cycle}}} \qquad \theta = \theta_{\text{air}} + \frac{\overline{P}}{h \, S_{\text{air}}}$$

- [4] $\overline{P} \approx (1\,674 - 800) \times 2 / 10 \approx 874 \times 2 / 10 \approx 175$ W ; $\theta = 20 + 175 / 15 \approx 31{,}7$ °C.
- [1] L'huile se stabilise vers ≈ 31,7 °C.

::::

**Conclusion.** Pour une course en 2 s, la pompe débite ≈ 47,1 L/min et absorbe ≈ 1 674 W : il faut un moteur de 2,2 kW. Les ≈ 175 W de pertes moyennes stabilisent l'huile vers ≈ 31,7 °C.

:::

```python run
from math import pi

PA_PER_BAR = 1e5
L_MIN_PER_M3_S = 60_000

load, stroke, stroke_time, cycle_time = 8000, 0.2, 2, 10   # N, m, s, s
bore, rod = 0.100, 0.056                                    # m
return_pressure, line_loss = 5e5, 4.5e5                     # Pa
pump_efficiency = 0.85                                      # sans unité
heat_transfer, air_temperature = 15, 20                     # W/K, °C


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


full_area = pi * bore**2 / 4
annular_area = pi * (bore**2 - rod**2) / 4
speed = stroke / stroke_time
flow = full_area * speed
pressure = (load + return_pressure * annular_area) / full_area
useful_power = load * speed
absorbed_power = (pressure + line_loss) * flow / pump_efficiency
mean_losses = (absorbed_power - useful_power) * stroke_time / cycle_time
oil_temperature = air_temperature + mean_losses / heat_transfer
print(f"Q = {fr(flow * L_MIN_PER_M3_S)} L/min ; "
      f"p = {fr(pressure / PA_PER_BAR)} bar")
print(f"utile {fr(useful_power, 0)} W ; absorbée {fr(absorbed_power, 0)} W")
print(f"pertes moyennes {fr(mean_losses, 0)} W ; "
      f"huile à {fr(oil_temperature)} °C")
```

![Flux de puissance de la presse pour une course de 200 mm en 2 s : le moteur fournit ≈ 1 674 W à la pompe ; la pompe perd ≈ 251 W ; les conduites, à 4,5 bar de perte, ≈ 353 W ; la contre-pression ≈ 270 W ; 800 W poussent la charge ; pertes ≈ 874 W, rendement ≈ 0,478](img/hyd-graphe-ex3.svg)

**Sur le schéma.**

- **La bande bleue.** De ≈ 1 674 W sur l'arbre de la pompe, 800 W arrivent à la charge.
- **La flèche des conduites.** À ≈ 47,1 L/min, les conduites perdent ≈ 353 W, plus que la pompe.
- **Interprétation.** Aller 1,5 fois plus vite coûte ≈ 1,74 fois plus de puissance : les pertes de charge croissent plus vite que le débit.

## Exercice 7 — Une pompe ou deux pour la presse (exercice pivot : ne pas chauffer l'huile pour rien)

**Difficulté : 5/5**

Une presse a un vérin de diamètre 100 mm. À chaque cycle, il fait deux mouvements :

- une approche de 300 mm à 0,15 m/s, sous 20 bar ;
- un pressage de 50 mm à 0,01 m/s, sous 150 bar.

On compare deux centrales :

- **Centrale A.** Elle a une seule pompe à cylindrée fixe, dimensionnée pour l'approche. Pendant le pressage, le surplus de débit retourne au réservoir par le limiteur, réglé à 150 bar.
- **Centrale B.** Elle a une pompe double : une grande, basse pression (BP), et une petite, haute pression (HP). Elles débitent ensemble pendant l'approche. Au-dessus de 20 bar, l'huile de la grande retourne au réservoir sans pression. La petite fait seule le pressage.

On néglige la puissance de la grande pompe à vide et les pertes de charge, et l'on ne compte pas le retour du vérin. Les pompes ont un rendement de 0,85. Le catalogue propose des moteurs de 2,2, 3, 4, 15 et 22 kW. On prend le plus petit moteur qui n'est jamais surchargé.

![Exercice 7 : presse à vérin Ø 100 ; approche de 300 mm à 0,15 m/s sous 20 bar, puis pressage de 50 mm à 0,01 m/s sous 150 bar ; centrale A à une pompe et limiteur, centrale B à pompe double](img/hyd-pompe-double.svg)

**Rappel.** [Proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : à pression fixée, la puissance $p Q / 600$ est proportionnelle au débit.

**Rappel.** [Calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) : l'énergie est l'intégrale de la puissance sur le temps, $E = \int P(t) \, \mathrm{d}t$ ; pour une puissance constante par morceaux, c'est la somme des aires des rectangles.

1. Calculer les durées et les débits de l'approche et du pressage.
2. Pour la centrale A, calculer la puissance hydraulique pendant chaque phase, puis l'énergie hydraulique par cycle.
3. Même calcul pour la centrale B.
4. Choisir le moteur de chaque centrale. Conclure.

**Solution**

1. **Phases.** Approche : $0{,}3 / 0{,}15 = 2$ s et $Q = 7{,}854 \times 10^{-3} \times 0{,}15 \approx 1{,}178 \times 10^{-3}$ m³/s, soit ≈ 70,7 L/min. Pressage : $0{,}05 / 0{,}01 = 5$ s et $Q \approx 4{,}71$ L/min.
2. **Centrale A.** Approche : $20 \times 70{,}7 / 600 \approx 2{,}36$ kW. Pressage : toute la pompe débite sous 150 bar, $150 \times 70{,}7 / 600 \approx 17{,}7$ kW. Énergie : $2{,}356 \times 2 + 17{,}67 \times 5 \approx 93{,}1$ kJ.
3. **Centrale B.** Approche : ≈ 2,36 kW. Pressage : $150 \times 4{,}71 / 600 \approx 1{,}18$ kW. Énergie : $4{,}71 + 5{,}89 \approx 10{,}6$ kJ.
4. **Moteurs.** A : $17{,}7 / 0{,}85 \approx 20{,}8$ kW, donc 22 kW. B : $2{,}36 / 0{,}85 \approx 2{,}77$ kW, donc 3 kW. Le limiteur de la centrale A transforme $93{,}1 - 10{,}6 = 82{,}5$ kJ en chaleur à chaque cycle.

**Décision : centrale B, à pompe double.** Son moteur fait 3 kW au lieu de 22 kW, et l'huile reçoit 10,6 kJ par cycle au lieu de 93,1 kJ.

::: demonstration

**Données.** $S = \pi \times 0{,}1^2 / 4 \approx 7{,}854 \times 10^{-3}$ m². Approche : 0,3 m à 0,15 m/s sous 20 bar. Pressage : 0,05 m à 0,01 m/s sous 150 bar. Rendement des pompes : 0,85.

**On cherche.** La puissance maximale et l'énergie par cycle de chaque centrale, puis le moteur de chacune.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la puissance hydraulique $P = p \, Q$ de chaque centrale pendant chaque phase. L'énergie par cycle est la somme des puissances multipliées par les durées.

**Étape 1, phases.** Durées : $0{,}3 / 0{,}15 = 2$ s et $0{,}05 / 0{,}01 = 5$ s. Débits : $Q = S v$, soit $1{,}178 \times 10^{-3}$ m³/s ≈ 70,7 L/min, puis $7{,}854 \times 10^{-5}$ m³/s ≈ 4,71 L/min.

**Étape 2, centrale A.** La pompe débite toujours 70,7 L/min. Pendant le pressage, le vérin n'en prend que 4,71 L/min ; le reste passe par le limiteur, sous la même pression de 150 bar :

$$P_A = \frac{150 \times 70{,}7}{600} \approx 17{,}7 \text{ kW}$$

L'énergie vaut $E_A = 2{,}356 \times 2 + 17{,}67 \times 5 \approx 93{,}1$ kJ.

**Étape 3, centrale B.** Pendant le pressage, seule la petite pompe débite sous 150 bar :

$$P_B = \frac{150 \times 4{,}71}{600} \approx 1{,}18 \text{ kW}$$

L'énergie vaut $E_B = 2{,}356 \times 2 + 1{,}178 \times 5 \approx 10{,}6$ kJ.

**Étape 4, moteurs.** Le moteur doit fournir la plus grande puissance hydraulique divisée par le rendement. Pour A, c'est ≈ 20,8 kW, donc 22 kW. Pour B, c'est ≈ 2,77 kW, donc 3 kW.

**Conclusion.** La centrale à pompe double fait le même travail avec un moteur de 3 kW et environ 10,6 kJ par cycle. La centrale à une pompe demande 22 kW, et son limiteur transforme environ 82,5 kJ par cycle en chaleur.

:::

```python run
from math import pi

BORE_M = 0.1
APPROACH = {"stroke_m": 0.3, "speed": 0.15, "bar": 20}
PRESSING = {"stroke_m": 0.05, "speed": 0.01, "bar": 150}
EFFICIENCY = 0.85
MOTORS_KW = (2.2, 3, 4, 15, 22)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def kw(bar, l_per_min):
    return bar * l_per_min / 600


area = pi * BORE_M ** 2 / 4
phases = {}
for name, phase in (("approche", APPROACH), ("pressage", PRESSING)):
    duration = phase["stroke_m"] / phase["speed"]
    flow = area * phase["speed"] * 60_000
    phases[name] = (duration, flow, phase["bar"])
    print(f"{name} : {fr(duration, 0)} s ; {fr(flow)} L/min "
          f"sous {phase['bar']} bar")

t_app, q_app, p_app = phases["approche"]
t_pr, q_pr, p_pr = phases["pressage"]
plants = {"A (une pompe)": (kw(p_app, q_app), kw(p_pr, q_app)),
          "B (pompe double)": (kw(p_app, q_app), kw(p_pr, q_pr))}
for plant, (p1, p2) in plants.items():
    energy = p1 * t_app + p2 * t_pr
    needed = max(p1, p2) / EFFICIENCY
    motor = min(m for m in MOTORS_KW if m >= needed)
    print(f"centrale {plant} : {fr(p1)} kW puis {fr(p2)} kW ; "
          f"{fr(energy, 1)} kJ par cycle")
    print(f"  moteur : au moins {fr(needed)} kW, on prend {fr(motor, 1)} kW")
```

![Exercice 7 : puissance hydraulique au cours d'un cycle de 7 s ; centrale A : 2,36 kW pendant 2 s puis 17,7 kW pendant 5 s, 93,1 kJ ; centrale B : 2,36 kW puis 1,18 kW, 10,6 kJ](img/hyd-pompe-double-graphe.svg)

**Sur le graphe.**

- **La courbe rouge.** Pendant le pressage, la centrale A fournit 17,7 kW, dont presque tout part en chaleur dans le limiteur.
- **La courbe verte.** La centrale B ne fournit que 1,18 kW pendant le pressage.
- **Interprétation.** L'aire sous chaque courbe est l'énergie par cycle : 93,1 kJ contre 10,6 kJ. Le moteur se choisit sur la hauteur de la courbe, l'énergie consommée se lit sur son aire.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une pompe débite 24 L/min sous 150 bar. Calculez la puissance hydraulique.
2. Un vérin a un piston de 50 cm². Calculez sa force de sortie sous 80 bar, sans contre-pression.
3. Karim affirme : « Pour que le vérin sorte plus vite, j'augmente le réglage du limiteur de pression. » Vrai ou faux ? Justifiez par une phrase.
4. Un distributeur fait perdre 10 bar à un débit de 30 L/min. Quelle puissance chauffe l'huile ?
5. Cette question vient du cours sur le débit. Une conduite de 5 cm² de section laisse passer 1,5 L/s d'huile. Calculez la vitesse de l'huile.

**Solution**

1. **6 kW.** On applique la règle des 600 : 150 fois 24, divisé par 600. À revoir : [La puissance hydraulique](#la-puissance-hydraulique).
2. **40 000 N, soit 40 kN.** On multiplie 8 000 000 Pa par 0,005 m². À revoir : [La force et la vitesse du vérin](#la-force-et-la-vitesse-du-verin).
3. **Faux.** La vitesse vient du débit ; tant que le limiteur est fermé, son réglage n'y change rien. À revoir : [La chaîne de la centrale](#la-chaine-de-la-centrale).
4. **0,5 kW.** On multiplie 10 par 30, puis on divise par 600. À revoir : [Les pertes de charge](#les-pertes-de-charge).
5. **3 m/s.** On divise 0,0015 m³/s par 0,0005 m². À revoir : [débit et continuité](debit-continuite.md).

## L'essentiel

- La puissance hydraulique est le produit de la pression et du débit.
  - $\boldsymbol{P = p \times Q}$
  - $\boldsymbol{P \text{ (kW)} = \dfrac{p \text{ (bar)} \times Q \text{ (L/min)}}{600}}$
- La pression suit la force. Sans contre-pression, une seule surface compte.
  - $\boldsymbol{F = p \times S}$
- Le débit fixe la vitesse.
  - $\boldsymbol{v = \dfrac{Q}{S}}$
- Toute perte de charge traversée par un débit devient de la chaleur.
  - $\boldsymbol{P_{\text{pertes}} = \Delta p \times Q}$
- On remonte vers le moteur en divisant par les rendements.
  - $\boldsymbol{P_{\text{absorbée}} = \dfrac{P_{\text{utile}}}{\eta}}$
- Image mentale : un rectangle, haut comme la pression et large comme le débit. Son aire est la puissance de la pompe ; tout ce qui n'arrive pas à la charge chauffe l'huile.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la force et la vitesse d'un vérin | $F = p S$ et $v = Q / S$ | Exercice 1 |
| Estimer une puissance de tête | $P = p Q / 600$, en bar, L/min et kW | Exercice 2 |
| Trouver la pression d'un vérin | $p = (F + p_{\text{retour}} S_{\text{ann}}) / S$ | Exemple travaillé |
| Trouver le couple d'un moteur hydraulique | $C = \Delta p V_g / (2\pi)$, avec $V_g$ la cylindrée en m³ par tour | Exercice 4 |
| Comparer montage normal et différentiel | en différentiel, $F = p S_{\text{tige}}$ et $v = Q / S_{\text{tige}}$ | Exercice 5 |
| Choisir un moteur | $P_{\text{absorbée}} = P_{\text{utile}} / \eta$, puis le moteur juste au-dessus | Exercice 6 |
| Compter la chaleur d'un circuit | $\Delta p \times Q$ pour chaque perte ; pour le limiteur, $\Delta p$ est son réglage | Exercice 3 |
| Prévoir la température de l'huile | $\theta = \theta_{\text{air}} + \overline{P} / (h S_{\text{air}})$, avec $\overline{P}$ les pertes moyennes sur un cycle | Exercice 6 |
| Choisir entre une pompe et une pompe double | $E = \int P \, \mathrm{d}t$, somme des $P \times \Delta t$ de chaque phase | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf) : puissance d'une pompe, rendement et énergie dissipée, pour les preuves « La puissance hydraulique et la règle des 600 », « La puissance perdue par une perte de charge » et « Le rendement d'une chaîne ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf) : conservation du débit, pour la preuve « La force et la vitesse d'un vérin ».
- [Loïc Josse, « Un actionneur : le vérin en translation », revue *Technologie* n° 205, 2016, Éduscol, sciences et techniques industrielles (STI)](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/11831/11831-205-p46.pdf) : force et vitesse, pour la preuve « La force et la vitesse d'un vérin ».

## Vidéos et liens

- [Vidéo — Jf Parmentier : calculer la puissance dans une pompe hydraulique](https://youtu.be/l407Ww0UlcE)
- [Vidéo — Prof construction Boyer : comment calculer la force d'un vérin (pneumatique et double effet)](https://youtu.be/nYfHewK47WE)
- [Vidéos : puissance hydraulique P = p Q (YouTube)](https://www.youtube.com/results?search_query=puissance+hydraulique+pression+d%C3%A9bit+calcul)
- [Vidéos : dimensionnement d'un vérin hydraulique (YouTube)](https://www.youtube.com/results?search_query=dimensionnement+v%C3%A9rin+hydraulique+force+vitesse)
- [Vidéos : pompe à cylindrée variable, load sensing (YouTube)](https://www.youtube.com/results?search_query=pompe+cylindr%C3%A9e+variable+load+sensing+hydraulique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
