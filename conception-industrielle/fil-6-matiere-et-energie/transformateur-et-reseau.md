---
id: Timmy-IND-MEN-TRAN-004
titre: Transformateur et réseau, amener la puissance sans la perdre en route
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, transformateur, réseau triphasé, facteur de puissance, pertes, rendement]
metiers: [Électricité, Maintenance, Acquisition de moyens industriels]
ordre: 4
resume: Pourquoi des lignes à 400 000 volts traversent-elles la campagne, alors que la prise en donne 230 ? Ce cours explique le transformateur comme une boîte de vitesses, calcule les pertes d'une ligne, montre pourquoi une usine paie un courant qui ne travaille pas, et trouve la charge où un transformateur gaspille le moins.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [signaux sinusoïdaux](../../physique/fil-5-electricite-signaux/signaux-sinusoidaux.md) et [moteurs électriques](../../physique/fil-5-electricite-signaux/electromecanique-moteurs.md) (physique), [pompe à chaleur](pompe-a-chaleur-et-rendement.md) · **Sert à** : [réseaux et protection d'un site](../fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément aux « Bases de l'électricité » de la première année : le transformateur et le réseau triphasé ne sont pas nommés dans ce programme

**À la fin de ce cours, vous saurez :**

- utiliser le rapport d'un transformateur (exercice 1) ;
- calculer un courant triphasé et les pertes d'une ligne (exercices 2 et 3) ;
- corriger un facteur de puissance (exercice 4) ;
- choisir un transformateur et chiffrer ses pertes (exercices 5 et 6) ;
- trouver la charge où il est le meilleur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Ce cours sert à calculer et à discuter avec un électricien. Toute intervention sur une installation demande une formation et une habilitation.

# Ce que la notion représente

## La boîte de vitesses du courant

En première, un vélo a beaucoup de force et peu de vitesse. En dernière, c'est l'inverse. Le cycliste fournit la même puissance.

Un transformateur fait cela avec l'électricité : beaucoup de volts et peu d'ampères d'un côté, peu de volts et beaucoup d'ampères de l'autre. La **puissance** reste la même, aux pertes près.

::: facile
Le vélo change force et vitesse.
Le transformateur change volts et ampères.
La puissance reste la même.
:::

## Pourquoi des lignes à haute tension

Un fil chauffe à cause du **courant**. Pour porter la même puissance avec peu de courant, il faut beaucoup de volts. On monte la tension au départ, on la redescend à l'arrivée.

![De la centrale à l'usine : tension élevée au départ, basse à l'arrivée](img/tran-reseau.svg)

**Sur le schéma.**

- **Au départ.** Un transformateur monte la tension.
- **Sur la ligne.** Peu de courant, donc peu de pertes.
- **À l'arrivée.** Un ou plusieurs transformateurs la redescendent.
- **Interprétation.** Dix fois plus de volts, c'est dix fois moins de courant, et **cent fois** moins de pertes.

::: facile
Le courant fait chauffer le fil.
Plus de volts, donc moins de courant.
Le fil chauffe moins.
:::

## La mousse du chocolat

Vous payez un grand chocolat. Il y a du chocolat, et de la mousse. La mousse remplit la tasse sans nourrir.

Un moteur demande au réseau deux courants : l'un travaille, l'autre sert à créer son champ magnétique, et revient. Ce second courant ne donne rien, mais il **remplit** les câbles et le transformateur. On le réduit avec des condensateurs.

::: facile
Le chocolat nourrit : c'est la puissance utile.
La mousse prend la place.
Des condensateurs font baisser la mousse.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Primaire, secondaire | le bobinage d'entrée, celui de sortie | 20 kV, 400 V |
| Triphasé | trois tensions décalées d'un tiers de tour | 400 V entre deux phases |
| Puissance active $P$ | celle qui travaille, en kilowatts | 50 kW |
| Puissance apparente $S$ | celle qui remplit les câbles, en kVA | 71 kVA |
| Facteur de puissance $\cos\varphi$ | le rapport $P/S$ | 0,70 |
| Pertes à vide | celles qui existent sans rien brancher | 300 W |

::: facile
Active : ce qui travaille.
Apparente : la place prise dans le câble.
À vide : branché, mais sans rien alimenter.
:::

# Les règles et les outils

## Le rapport de transformation

Un transformateur a deux bobinages, de $N_1$ et $N_2$ tours, sur le même noyau de fer. En alternatif :

$$\frac{U_2}{U_1} = \frac{N_2}{N_1}$$

::: demonstration Le même champ dans chaque tour

**Données.** Le noyau guide un flux magnétique $\phi(t)$ qui varie. On néglige les fuites et la résistance des fils. La loi de Faraday donne une tension $\dfrac{\mathrm{d}\phi}{\mathrm{d}t}$ dans chaque tour de fil.

**On cherche.** Le rapport des deux tensions.

**Raisonnement.** Démonstration directe : les tours d'un bobinage sont en série, donc leurs tensions s'ajoutent.

:::: calcul Diviser les deux tensions
- [3] Au primaire : $u_1 = N_1\,\dfrac{\mathrm{d}\phi}{\mathrm{d}t}$.
- [3] Au secondaire, le flux est le même : $u_2 = N_2\,\dfrac{\mathrm{d}\phi}{\mathrm{d}t}$.
- [4] On divise. Le flux disparaît, à tout instant, donc aussi pour les valeurs efficaces.
- [1] On trouve :

  $$\frac{U_2}{U_1} = \frac{N_2}{N_1}$$

::::

**Conclusion.** Le rapport est sans unité. Avec un courant continu, le flux ne varie pas : la tension de sortie est nulle.

**Source.** [Université d'État de Géorgie (HyperPhysics), le transformateur](https://hyperphysics.phy-astr.gsu.edu/hbase/magnetic/transf.html)

:::

Sans pertes, $U_1 I_1 = U_2 I_2$. Le courant suit donc le rapport inverse.

## Les puissances en triphasé

Avec $U$ la tension entre deux phases et $I$ le courant dans un fil :

- $S = \sqrt{3}\,U I$, en voltampères ;
- $P = S \cos\varphi$, en watts ;
- $Q = P \tan\varphi$, la puissance **réactive**, en voltampères réactifs (var).

Pour passer de $\varphi_1$ à $\varphi_2$, les condensateurs doivent fournir $P\,(\tan\varphi_1 - \tan\varphi_2)$.

## Les deux pertes d'un transformateur

- Les pertes **dans le fer** $P_0$ : elles existent jour et nuit, dès qu'il est sous tension.
- Les pertes **dans le cuivre** : elles suivent le carré du courant. À la charge $x$, comprise entre 0 et 1, elles valent $x^2 P_k$, où $P_k$ est leur valeur à pleine charge.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Signaux sinusoïdaux<br/>(BAC+1)"] --> C["Transformateur<br/>et réseau (BAC+3)"]
    B["Pompe à chaleur<br/>(BAC+3)"] --> C
    C --> D["Réseaux et protection<br/>d'un site (BAC+3)"]
```

# Exemple travaillé

**Une nouvelle machine de 50 kW.** Elle s'ajoute à un atelier qui prend déjà 80 kW, avec $\cos\varphi = 0{,}80$. La machine a $\cos\varphi = 0{,}70$. Le transformateur fait 160 kVA.

**Étape 1, l'existant.** $S = 80/0{,}8 = 100$ kVA, et $Q = 80 \times 0{,}75 = 60$ kvar.

**Étape 2, la machine.** $S = 50/0{,}7 = 71$ kVA, et $Q = 50 \times 1{,}02 = 51$ kvar.

**Étape 3, additionner juste.** On ajoute les kilowatts entre eux, et les kilovars entre eux : 130 kW et 111 kvar. Puis $S = \sqrt{130^2 + 111^2} \approx 171$ kVA. C'est trop.

**Étape 4, corriger.** Pour atteindre $\cos\varphi = 0{,}95$, on vise $Q = 130 \times 0{,}329 = 43$ kvar. Il faut $111 - 43 = 68$ kvar de condensateurs.

**Étape 5, vérifier.** $S = 130/0{,}95 = 137$ kVA : le transformateur suffit, à 86 % de sa charge. Quelques milliers d'euros de condensateurs évitent d'en acheter un neuf.

**Étape 6, demander.** Avec beaucoup de variateurs, des condensateurs ordinaires peuvent vieillir vite ou entrer en résonance. On pose la question à l'électricien.

```python run
from math import acos, hypot, sqrt, tan

LOADS = [(80, 0.80), (50, 0.70)]
RATED, TARGET = 160, 0.95


def reactive(power, factor):
    return power * tan(acos(factor))


active = sum(p for p, _ in LOADS)
react = sum(reactive(p, c) for p, c in LOADS)
apparent = hypot(active, react)
print(f"avant : {active} kW, {react:.0f} kvar,"
      f" {apparent:.0f} kVA")
print("charge :", f"{100 * apparent / RATED:.0f} %")
bank = react - reactive(active, TARGET)
after = active / TARGET
print(f"condensateurs : {bank:.0f} kvar")
print(f"après : {after:.0f} kVA,"
      f" charge {100 * after / RATED:.0f} %")
for name, s in (("avant", apparent), ("après", after)):
    amps = 1000 * s / (sqrt(3) * 400)
    print(f"courant {name} : {amps:.0f} A")
```

# Pièges classiques

> **Piège classique** : additionner des kVA. **Copie fautive :** « $100 + 71 = 171$ kVA, toujours. » **Diagnostic :** ici le hasard donne presque pareil, car les deux facteurs sont proches. **Correction :** ajouter les kW, ajouter les kvar, puis calculer $S$.

> **Piège n°2** : oublier $\sqrt{3}$. **Copie fautive :** « $I = P/U = 50\,000/400 = 125$ A. » **Diagnostic :** formule du monophasé. **Correction :** $I = \dfrac{P}{\sqrt{3}\,U \cos\varphi}$.

> **Piège n°3** : croire que la haute tension fait chauffer. **Copie fautive :** « 400 000 V, donc beaucoup de pertes. » **Diagnostic :** les pertes suivent le courant. **Correction :** $R I^2$, avec un petit $I$.

> **Piège n°4** : brancher un transformateur sur du continu. **Copie fautive :** « 230 V continus donneront 24 V. » **Diagnostic :** le flux ne varie pas, la sortie est nulle, et le bobinage brûle. **Correction :** passer par un convertisseur électronique.

> **Piège n°5** : choisir trois fois trop grand « pour être tranquille ». **Copie fautive :** « 630 kVA pour 130. » **Diagnostic :** ses pertes à vide courent jour et nuit. **Correction :** viser une charge moyenne raisonnable, avec une réserve chiffrée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'armoire en 24 volts

**Difficulté : 1/5**

**Énoncé.** Un transformateur alimente une commande : 230 V en entrée, 24 V en sortie, 1 000 tours au primaire.

1. Combien de tours au secondaire ?
2. La commande demande 5 A. Quel courant au primaire, sans pertes ?
3. On le branche à l'envers, le 230 V sur la sortie. Que risque-t-on ?

**Solution**

1. **104 tours.** $1\,000 \times 24/230$.
2. **0,52 A.** $5 \times 24/230$.
3. **Environ 2 200 V de l'autre côté**, le temps que tout brûle. $230 \times 230/24$.

## Exercice 2 — Le courant d'une machine

**Difficulté : 2/5**

**Énoncé.** Une machine triphasée de 30 kW fonctionne en 400 V, avec $\cos\varphi = 0{,}85$.

1. Calculez sa puissance apparente, puis son courant.
2. On porte $\cos\varphi$ à 0,95. Que devient le courant ?
3. De combien baissent les pertes dans son câble ?

**Solution**

1. **35,3 kVA et 51 A.** $30/0{,}85$, puis $35\,300/(\sqrt{3} \times 400)$.
2. **46 A.** $51 \times 0{,}85/0{,}95$.
3. **De 20 %.** $(0{,}85/0{,}95)^2 = 0{,}80$.

## Exercice 3 — Traverser la campagne

**Difficulté : 3/5**

**Énoncé.** On envoie 100 kW par une ligne à deux fils, de résistance totale 1 Ω. On néglige le facteur de puissance.

1. Calculez le courant et les pertes sous 1 000 V.
2. Refaites sous 20 000 V.
3. Pourquoi ne pas monter à un million de volts partout ?

**Solution**

1. **100 A et 10 kW.** On perd 10 % en route.
2. **5 A et 25 W.** Vingt fois plus de volts, quatre cents fois moins de pertes.
3. **L'isolation coûte cher.** Il faut de grands pylônes, de l'espace et des postes adaptés. On garde les très hautes tensions pour les longues distances et les grandes puissances.

## Exercice 4 — Moins de mousse

**Difficulté : 3/5**

**Énoncé.** Une usine prend 50 kW avec $\cos\varphi = 0{,}70$. On donne $\tan\varphi = 1{,}02$, et $0{,}33$ pour $\cos\varphi = 0{,}95$.

1. Calculez $S$ avant et après correction.
2. Quelle puissance réactive installer ?
3. La nuit, l'usine ne prend que 2 kW, et les condensateurs restent branchés. Quel problème ? Quelle solution ?

**Solution**

1. **71 puis 53 kVA.**
2. **35 kvar.** $50 \times (1{,}02 - 0{,}33) = 34{,}5$.
3. **On renvoie trop de réactif**, et la tension peut monter. On installe des gradins, qui se branchent et se débranchent tout seuls.

## Exercice 5 — Quelle taille ?

**Difficulté : 4/5**

**Énoncé.** Un atelier a besoin de 137 kVA aujourd'hui, et prévoit 20 % de plus dans trois ans. Le catalogue propose 100, 160, 250 et 400 kVA.

1. Quel besoin dans trois ans ?
2. Que choisir ?
3. Le fournisseur propose 400 kVA, « presque au même prix ». Ses pertes à vide valent 430 W, contre 300 W pour le 250. Que répondre ?

**Solution**

1. **164 kVA.**
2. **250 kVA.** Le 160 serait plein, sans marge pour un jour chaud ou un démarrage. Chargé à 66 %, le 250 travaille confortablement.
3. **Chiffrer.** 130 W de plus font 1 140 kWh par an, soit 180 € à 0,16 €. Sur vingt-cinq ans, cela fait 4 600 €. Il est aussi plus lourd, et son courant de court-circuit est plus fort : les protections changent.

## Exercice 6 — Une année de pertes

**Difficulté : 4/5**

**Énoncé.** Un transformateur de 160 kVA a $P_0 = 300$ W et $P_k = 2\,000$ W. Il travaille à 75 % de charge pendant 2 000 h par an, et à vide le reste du temps. Une année compte 8 760 h.

1. Calculez les pertes d'énergie dans le fer, puis dans le cuivre.
2. Laquelle domine ? Est-ce intuitif ?
3. Un modèle à 200 W à vide coûte 900 € de plus. Est-il rentable sur vingt-cinq ans, à 0,16 €/kWh ?

**Solution**

1. **2 628 et 2 250 kWh.** $0{,}3 \times 8\,760$, et $0{,}75^2 \times 2 \times 2\,000$.
2. **Le fer.** Ses pertes sont petites, et ne s'arrêtent jamais.
3. **Oui.** $0{,}1 \times 8\,760 \times 0{,}16 = 140$ € par an, soit 3 500 € en vingt-cinq ans.

## Exercice 7 — La meilleure charge (exercice pivot : dérivée)

**Difficulté : 5/5**

**Énoncé.** À la charge $x$, le transformateur livre $x\,S_n \cos\varphi$ et perd $P_0 + x^2 P_k$. On cherche la charge où la part perdue est la plus petite.

**Rappel.** Le cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) montre qu'une fonction est minimale là où sa dérivée s'annule en passant de négative à positive. La dérivée de $\dfrac{1}{x}$ est $-\dfrac{1}{x^2}$.

1. Écrivez la part perdue, rapportée à la puissance livrée.
2. Démontrez la valeur de la meilleure charge.
3. Calculez-la pour $P_0 = 300$ W et $P_k = 2\,000$ W. Quelle est la part perdue, avec $S_n = 160$ kVA et $\cos\varphi = 1$ ?
4. Faut-il toujours viser cette charge ?

**Solution**

1. **$f(x) = \dfrac{P_0 + x^2 P_k}{x\,S_n \cos\varphi} = \dfrac{1}{S_n \cos\varphi}\left(\dfrac{P_0}{x} + P_k\,x\right)$.**

2. **On dérive la parenthèse.**

::: demonstration

**Données.** $g(x) = \dfrac{P_0}{x} + P_k\,x$, avec $x > 0$, $P_0 > 0$ et $P_k > 0$.

**On cherche.** La valeur de $x$ qui rend $g$ minimale.

**Raisonnement.** Démonstration directe : on étudie le signe de la dérivée.

:::: calcul Chercher où la pente s'annule
- [3] $g'(x) = -\dfrac{P_0}{x^2} + P_k = \dfrac{P_k\,x^2 - P_0}{x^2}$.
- [4] Le dénominateur est positif. $g'$ est négative tant que $x^2 < P_0/P_k$, puis positive : $g$ descend, puis remonte.
- [1] Le minimum est atteint pour :

  $$x = \sqrt{\frac{P_0}{P_k}}$$

::::

**Conclusion.** La charge $x$ est sans unité. En ce point, $x^2 P_k = P_0$ : les pertes du cuivre égalent celles du fer.

:::

3. **39 % de charge, et 0,97 % de pertes.** $\sqrt{0{,}15} \approx 0{,}387$. On perd 600 W pour 62 kW livrés. À pleine charge, on perd 1,44 %.

4. **Non.** La courbe est très plate : entre 25 et 60 %, la part perdue reste sous 1,1 %. Et ce calcul regarde un instant, alors que la facture additionne une année, nuits comprises. L'exercice 6 donne la bonne méthode pour acheter.

![Part perdue selon la charge du transformateur, minimale vers 39 pour cent](img/tran-ex-charge.svg)

**Sur le graphe.**

- **Courbe bleue.** La part totale perdue.
- **Courbes grises.** La part du fer, qui baisse, et celle du cuivre, qui monte.
- **Interprétation.** Le minimum se trouve là où les deux courbes grises se croisent.

```python run
from math import sqrt

IRON, COPPER, RATED = 300, 2000, 160000


def lost_share(load):
    return (IRON + load ** 2 * COPPER) / (load * RATED)


best = sqrt(IRON / COPPER)
print(f"meilleure charge : {100 * best:.0f} %")
for load in (0.05, 0.10, 0.25, best, 0.60, 1.0):
    print(f"charge {100 * load:3.0f} % : perte"
          f" {100 * lost_share(load):.2f} %".replace(".", ","))
tried = min((lost_share(k / 1000), k) for k in range(1, 1001))
print(f"recherche pas à pas : {tried[1] / 10:.1f} %"
      .replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Une perte fixe, et une perte qui suit le carré.
- **Méthode.** On annule la dérivée de $g(x) = P_0/x + P_k\,x$.
- **Résultat.** $x = \sqrt{300/2\,000} \approx 0{,}39$.
- **Interprétation.** Le même calcul donne la taille d'un lot, la vitesse d'un camion ou le rythme d'un entretien : un coût fixe partagé, contre un coût qui grandit.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que change un transformateur, et que garde-t-il ?
2. Pourquoi transporter sous haute tension ?
3. Que font les condensateurs dans une usine ?
4. Quelles pertes existent la nuit, atelier arrêté ?
5. L'arrivée électrique du site doit être protégée. Quel cours lire ?

**Solution**

1. **Il change volts et ampères, et garde la puissance.** À revoir : [La boîte de vitesses du courant](#la-boite-de-vitesses-du-courant).
2. **Pour réduire le courant, donc les pertes.** À revoir : [Pourquoi des lignes à haute tension](#pourquoi-des-lignes-a-haute-tension).
3. **Ils fournissent la puissance réactive sur place.** À revoir : [Les puissances en triphasé](#les-puissances-en-triphase).
4. **Celles du fer.** À revoir : [Les deux pertes d'un transformateur](#les-deux-pertes-d-un-transformateur).
5. **Bâtiment, réseaux et protection.** À revoir : [réseaux et protection d'un site](../fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md).

## L'essentiel

- Le transformateur échange des volts contre des ampères.
- Les pertes d'une ligne suivent le carré du courant.
- Un mauvais facteur de puissance remplit les câbles pour rien.
- Les pertes à vide se paient jour et nuit.
- Trois formules :
  - $\boldsymbol{U_2/U_1 = N_2/N_1}$ pour le rapport
  - $\boldsymbol{P = \sqrt{3}\,U I \cos\varphi}$ pour le triphasé
  - $\boldsymbol{x = \sqrt{P_0/P_k}}$ pour la charge qui gaspille le moins
- Image mentale : la boîte de vitesses.

# Récapitulatif / antisèche

| Je veux | Je calcule | Attention |
|---|---|---|
| Un courant triphasé | $S/(\sqrt{3}\,U)$ | $S$, et non $P$ |
| Ajouter deux machines | kW ensemble, kvar ensemble | jamais les kVA |
| Des condensateurs | $P\,(\tan\varphi_1 - \tan\varphi_2)$ | gradins, variateurs |
| Des pertes de ligne | $R I^2$ | aller et retour |
| Un choix de transformateur | pertes sur une année entière | les nuits comptent |
| Intervenir | appeler une personne habilitée | jamais seul |

# Ressources et liens

## Sources du cours

- [Université d'État de Géorgie (HyperPhysics), le transformateur](https://hyperphysics.phy-astr.gsu.edu/hbase/magnetic/transf.html) : le principe, en anglais.
- [Institut de technologie du Massachusetts (MIT), réseaux électriques de puissance](https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/) : le triphasé et les pertes, en anglais.
- [Institut national de recherche et de sécurité (INRS), risques électriques](https://www.inrs.fr/risques/electriques/ce-qu-il-faut-retenir.html) : l'habilitation et la prévention.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : transformateur et facteur de puissance (YouTube)](https://www.youtube.com/results?search_query=transformateur+triphase+facteur+de+puissance+condensateur+cours+francais)
- [Électronique de puissance](../fil-5-signaux-energie-robots/electronique-puissance.md) : doser l'énergie d'un moteur.
