---
id: Timmy-IND-MEN-PACC-003
titre: Pompe à chaleur et rendement, jusqu'où peut-on économiser ?
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, thermodynamique, pompe à chaleur, rendement de carnot, chaleur perdue, coefficient de performance]
metiers: [Maintenance, Méthodes, Acquisition de moyens industriels]
ordre: 3
resume: Une pompe à chaleur consomme 1 kWh et en donne 3 ou 4. Ce n'est ni un miracle ni une erreur. Ce cours montre d'où vient le reste, pourquoi une limite interdit d'aller plus loin, comment chaque degré de trop coûte 2 %, et comment récupérer la chaleur qu'un atelier jette par le toit.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [thermodynamique et bilans](../../lycee/physique-chimie-terminale/10-thermodynamique-bilans.md) (terminale), [chaleur et transferts](../../physique/fil-6-thermique/chaleur-transferts.md) (physique) · **Sert à** : [transformateur et réseau](transformateur-et-reseau.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R5.05 « Ingénierie de construction mécanique » (mot clé « énergétique ») : les machines thermiques ne sont pas nommées dans ce programme

**À la fin de ce cours, vous saurez :**

- lire un coefficient de performance et faire un bilan (exercices 1 et 2) ;
- calculer la limite que rien ne dépasse (exercice 3) ;
- raisonner sur un réfrigérateur et sur un compresseur (exercices 4 et 5) ;
- comparer le coût du gaz et de l'électricité (exercice 6) ;
- chiffrer le gain d'un degré de moins (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Remonter l'eau d'une cave

L'eau descend toute seule. Pour la remonter, il faut une pompe. Et plus la cave est profonde, plus la pompe consomme.

La chaleur fait pareil. Elle va toute seule du chaud vers le froid. Pour la faire passer du jardin froid au salon chaud, il faut une machine. Plus l'**écart de température** est grand, plus elle consomme.

::: facile
L'eau descend seule.
Une pompe la remonte.
La chaleur va seule vers le froid.
Une machine la remonte.
:::

## Un déménageur, pas un feu

Un radiateur électrique **fabrique** de la chaleur : 1 kWh payé, 1 kWh reçu. Une pompe à chaleur **déplace** une chaleur qui existe déjà dehors, même à 0 °C.

![Une pompe à chaleur prend 2 parts au froid, 1 part au réseau électrique et livre 3 parts au chaud](img/pacc-bilan.svg)

**Sur le schéma.**

- **Bleu.** La chaleur prise dehors, gratuite.
- **Orange.** L'électricité, payée.
- **Rouge.** La somme des deux arrive dans la maison.
- **Interprétation.** Aucune énergie n'est créée. On paie seulement le transport.

::: facile
Le radiateur fabrique la chaleur.
La pompe à chaleur la déplace.
On paie seulement le transport.
:::

## Pourquoi un moteur gaspille

Un moteur fait le chemin inverse. Il laisse la chaleur descendre du chaud vers le froid, et prend au passage un peu de travail, comme un moulin sur une rivière.

Le moulin ne peut pas garder toute l'eau : elle doit repartir. Un moteur thermique non plus. Une partie de la chaleur sort **toujours** par l'échappement ou le radiateur.

::: facile
Un moulin prend un peu de force à l'eau.
L'eau repart ensuite.
Un moteur rejette toujours de la chaleur.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Source froide, source chaude | d'où l'on prend, où l'on donne | le jardin, le salon |
| Coefficient de performance (COP) | chaleur livrée divisée par électricité payée | 3,5 |
| Rendement d'un moteur | travail obtenu divisé par chaleur payée | 0,35 |
| Température absolue | comptée depuis le zéro absolu, en kelvins | 0 °C = 273 K |
| Chaleur perdue | celle que l'on rejette sans l'utiliser | l'air chaud d'un compresseur |

::: facile
Coefficient de 3 : je paie 1, je reçois 3.
Les kelvins : ajouter 273 aux degrés.
Chaleur perdue : elle part par le toit.
:::

# Les règles et les outils

## Le bilan d'énergie

La machine revient sans cesse au même état. Elle ne garde donc rien :

- chaleur livrée = chaleur prise + travail payé, soit $Q_c = Q_f + W$ ;
- $\text{COP} = \dfrac{Q_c}{W}$ pour chauffer, et $\dfrac{Q_f}{W}$ pour refroidir.

Le premier vaut toujours le second plus 1. Un réfrigérateur de coefficient 2,5 chauffe la cuisine avec un coefficient 3,5.

## La limite de Carnot

Avec une source froide à $T_f$ et une source chaude à $T_c$, en **kelvins**, aucune pompe à chaleur ne dépasse :

$$\text{COP}_{\max} = \frac{T_c}{T_c - T_f}$$

::: demonstration La meilleure pompe à chaleur possible

**Données.** Une machine reçoit $Q_f$ de la source froide et un travail $W$. Elle donne $Q_c$ à la source chaude. Le second principe interdit que l'entropie totale diminue : $\dfrac{Q_c}{T_c} - \dfrac{Q_f}{T_f} \geq 0$.

**On cherche.** La plus grande valeur de $\dfrac{Q_c}{W}$.

**Raisonnement.** Démonstration directe : on majore $Q_f$, puis on minore le travail.

:::: calcul Minorer le travail
- [3] Le second principe donne $Q_f \leq Q_c\,\dfrac{T_f}{T_c}$.
- [3] Le bilan donne $W = Q_c - Q_f \geq Q_c\left(1 - \dfrac{T_f}{T_c}\right) = Q_c\,\dfrac{T_c - T_f}{T_c}$.
- [4] $W$ et $T_c - T_f$ sont positifs : on peut prendre les inverses, ce qui retourne l'inégalité.
- [1] On obtient :

  $$\frac{Q_c}{W} \leq \frac{T_c}{T_c - T_f}$$

::::

**Conclusion.** Le coefficient est sans unité. Il grandit quand les deux températures se rapprochent.

**Source.** [Institut de technologie du Massachusetts (MIT), le cycle de Carnot](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node24.html)

:::

Pour un moteur, le même raisonnement donne un rendement au plus égal à $1 - \dfrac{T_f}{T_c}$. Une vraie machine atteint souvent entre 40 et 60 % de ces limites.

## Avant de produire, récupérer

1. **Baisser le besoin** : isoler, boucher les fuites, arrêter ce qui tourne pour rien.
2. **Baisser la température demandée** : beaucoup de procédés sont réglés trop chaud « par sécurité ».
3. **Récupérer** la chaleur jetée, si elle est assez chaude, assez proche, et disponible au bon moment.
4. **Relever** cette chaleur avec une pompe à chaleur.
5. **Produire** le reste.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Thermodynamique<br/>(Terminale)"] --> C["Pompe à chaleur<br/>et rendement (BAC+3)"]
    B["Chaleur et transferts<br/>(BAC+1)"] --> C
    C --> D["Transformateur<br/>et réseau (BAC+3)"]
```

# Exemple travaillé

**Chauffer un bain de lavage.** Un bain à 60 °C demande 30 kW en continu, 4 000 h par an. L'atelier rejette à côté de l'air à 30 °C. On compare trois solutions. Prix inventés : électricité 0,16 €/kWh, gaz 0,08 €/kWh.

**Étape 1, le besoin.** $30 \times 4\,000 = 120\,000$ kWh par an.

**Étape 2, résistance électrique.** $120\,000 \times 0{,}16 = 19\,200$ € par an.

**Étape 3, brûleur au gaz.** Rendement 85 % : $120\,000/0{,}85 \times 0{,}08 \approx 11\,300$ € par an.

**Étape 4, pompe à chaleur.** Elle prend à 25 °C et livre à 65 °C, car un échangeur demande un écart de chaque côté. Limite : $338/40 = 8{,}45$. En vrai, 45 % de la limite : $3{,}8$. Coût : $120\,000/3{,}8 \times 0{,}16 \approx 5\,050$ €.

**Étape 5, décider.** On gagne 6 250 € par an sur le gaz. Pour 30 000 € d'installation, le retour prend 4,8 ans.

**Étape 6, la question oubliée.** Un bain à 60 °C est-il nécessaire ? Avec un autre produit, 50 °C suffisent. La limite passe à $328/30 = 10{,}9$, et la facture baisse encore, avant même d'acheter la machine.

```python run
NEED = 30 * 4000
ELEC, GAS = 0.16, 0.08


def best_cop(cold, hot):
    """Carnot limit; temperatures in degrees Celsius."""
    return (hot + 273) / (hot - cold)


def show(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"résistance : {NEED * ELEC:.0f} € par an")
print(f"gaz : {NEED / 0.85 * GAS:.0f} € par an")
for bath in (60, 55, 50, 45):
    limit = best_cop(25, bath + 5)
    real = 0.45 * limit
    print(f"bain à {bath} °C : limite {show(limit)},"
          f" réel {show(real)},"
          f" {NEED / real * ELEC:.0f} € par an")
print("(même besoin de chaleur supposé à chaque ligne)")
```

# Pièges classiques

> **Piège classique** : calculer avec des degrés Celsius. **Copie fautive :** « $65/(65 - 25) = 1{,}6$. » **Diagnostic :** la formule demande des kelvins. **Correction :** $338/40 = 8{,}45$. L'écart, lui, est le même dans les deux échelles.

> **Piège n°2** : lire un COP de 4 comme un rendement de 400 %. **Copie fautive :** « La machine crée de l'énergie. » **Diagnostic :** on oublie la chaleur prise dehors. **Correction :** écrire le bilan complet.

> **Piège n°3** : croire le chiffre du catalogue toute l'année. **Copie fautive :** « COP 5, donc facture divisée par cinq. » **Diagnostic :** il est mesuré dans un cas favorable. **Correction :** demander la moyenne sur la saison, avec vos températures.

> **Piège n°4** : prendre la température de l'air. **Copie fautive :** « L'air est à 0 °C, donc $T_f = 273$ K. » **Diagnostic :** le fluide doit être plus froid que l'air pour lui prendre de la chaleur. **Correction :** compter un écart de 5 à 10 °C de chaque côté.

> **Piège n°5** : récupérer une chaleur inutilisable. **Copie fautive :** « On jette 50 kW, on va chauffer les bureaux. » **Diagnostic :** le four tourne l'été et la nuit. **Correction :** superposer les horaires avant de chiffrer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire une étiquette

**Difficulté : 1/5**

**Énoncé.** Une pompe à chaleur consomme 10 kWh, avec un coefficient de 3,5.

1. Combien de chaleur livre-t-elle ?
2. Combien vient du dehors ?
3. Convertissez 20 °C et −5 °C en kelvins.

**Solution**

1. **35 kWh.**
2. **25 kWh.** $35 - 10$.
3. **293 K et 268 K.**

## Exercice 2 — Le bilan d'un moteur

**Difficulté : 2/5**

**Énoncé.** Un groupe électrogène brûle 100 kW de gazole. Il donne 36 kW d'électricité.

1. Quel est son rendement ?
2. Combien de chaleur rejette-t-il ?
3. On récupère 45 kW pour chauffer un bâtiment. Quelle part du carburant sert maintenant ?

**Solution**

1. **36 %.**
2. **64 kW**, par l'échappement et le radiateur.
3. **81 %.** $(36 + 45)/100$. Produire les deux ensemble s'appelle la **cogénération**. Elle a un intérêt quand le besoin de chaleur est là toute l'année.

## Exercice 3 — Plancher ou radiateurs ?

**Difficulté : 3/5**

**Énoncé.** Il fait 0 °C dehors. Un plancher chauffant demande de l'eau à 35 °C, de vieux radiateurs 65 °C.

1. Calculez la limite dans chaque cas.
2. La machine atteint 45 % de la limite. Donnez les coefficients réels.
3. Combien d'électricité pour 12 000 kWh de chaleur ?

**Solution**

1. **8,8 et 5,2.** $308/35$ et $338/65$.
2. **4,0 et 2,3.**
3. **3 000 et 5 200 kWh environ.** La même maison, la même machine, et une facture presque doublée : la température de l'eau décide.

## Exercice 4 — Le réfrigérateur ouvert

**Difficulté : 3/5**

**Énoncé.** Il fait trop chaud dans la cuisine. On laisse le réfrigérateur ouvert.

1. Que se passe-t-il au bout de deux heures ?
2. Il prend 200 W au froid, et consomme 80 W. Quelle puissance reçoit la pièce, au total ?
3. Pourquoi un climatiseur a-t-il une partie dehors ?

**Solution**

1. **La cuisine est plus chaude.** L'arrière du réfrigérateur rend plus de chaleur que l'avant n'en prend.
2. **80 W.** Il rejette $200 + 80 = 280$ W, et reprend 200 W dans la même pièce.
3. **Pour jeter la chaleur ailleurs.** Un climatiseur sans tuyau vers l'extérieur se comporte comme ce réfrigérateur.

## Exercice 5 — Le compresseur qui chauffe

**Difficulté : 4/5**

**Énoncé.** Un compresseur d'air de 37 kW tourne 5 000 h par an. Presque toute l'électricité devient de la chaleur, dont 70 % récupérable en eau à 60 °C. Le besoin d'eau chaude couvre 60 % de ces heures. Elle est chauffée au gaz : 0,08 €/kWh, rendement 85 %.

1. Combien de chaleur peut-on récupérer utilement ?
2. Combien d'argent économise-t-on ?
3. L'échangeur coûte 12 000 € posé. En combien de temps est-il payé ?
4. Que faut-il regarder avant tout cela ?

**Solution**

1. **77 700 kWh par an.** $37 \times 0{,}7 \times 5\,000 \times 0{,}6$.
2. **7 300 € environ.** $77\,700/0{,}85 \times 0{,}08$.
3. **En 1,6 an.**
4. **Les fuites d'air.** Un réseau mal suivi en perd souvent 20 à 30 %. Réparer coûte peu, et fait gagner tout de suite.

## Exercice 6 — Gaz contre électricité

**Difficulté : 4/5**

**Énoncé.** L'électricité coûte $e$ euros le kilowattheure, le gaz $g$. La chaudière a un rendement $r$.

1. À partir de quel coefficient la pompe à chaleur coûte-t-elle moins cher à l'usage ?
2. Calculez-le pour $e = 0{,}20$, $g = 0{,}09$ et $r = 0{,}92$.
3. Le prix de l'électricité monte à 0,30 €. Et maintenant ?
4. La machine a un coefficient de 3,2 en moyenne, et 1,9 pendant dix jours de grand froid. Que proposez-vous ?

**Solution**

1. **$\text{COP} > \dfrac{e\,r}{g}$.** Un kilowattheure de chaleur coûte $e/\text{COP}$ d'un côté, $g/r$ de l'autre.
2. **2,04.**
3. **3,07.** Le calcul dépend du **rapport** des prix, plus que des prix.
4. **Garder l'ancienne chaudière pour les grands froids.** On achète une pompe plus petite, moins chère, qui tourne presque tout le temps.

## Exercice 7 — Le prix d'un degré (exercice pivot : dérivée)

**Difficulté : 5/5**

**Énoncé.** Une pompe à chaleur livre chaque jour la même chaleur $Q$, à la température $T$. La source froide reste à $T_f$. La machine atteint une fraction fixe $k$ de la limite.

**Rappel.** Le cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) montre que, pour une petite variation $\Delta T$, une fonction $W$ varie d'environ $W'(T)\,\Delta T$. La dérivée de $1/T$ est $-1/T^2$.

1. Écrivez le travail $W(T)$.
2. Démontrez la formule du gain relatif par degré, $\dfrac{W'(T)}{W(T)}$.
3. Calculez-le avec $T_f = 273$ K, pour une eau à 45 °C, puis à 65 °C.
4. Un hôpital chauffe à 65 °C pour 40 000 € d'électricité par an. Que rapporte une baisse de 3 °C ? Quelle limite respecter ?

**Solution**

1. **$W(T) = \dfrac{Q}{k}\left(1 - \dfrac{T_f}{T}\right)$.** C'est $Q$ divisé par $k\,\dfrac{T}{T - T_f}$.

2. **On dérive, puis on divise.**

::: demonstration

**Données.** $W(T) = \dfrac{Q}{k}\left(1 - \dfrac{T_f}{T}\right)$, avec $T > T_f > 0$, $Q > 0$ et $k > 0$.

**On cherche.** La variation relative de $W$ pour un degré.

**Raisonnement.** Démonstration directe : on dérive $W$ par rapport à $T$, puis on simplifie le quotient.

:::: calcul Dériver, puis diviser
- [3] La dérivée vaut $W'(T) = \dfrac{Q}{k}\,\dfrac{T_f}{T^2}$, car seul le terme en $1/T$ varie.
- [3] On écrit $W(T) = \dfrac{Q}{k}\,\dfrac{T - T_f}{T}$.
- [4] On divise : $Q/k$ disparaît, et un facteur $T$ se simplifie.
- [1] On trouve :

  $$\frac{W'(T)}{W(T)} = \frac{T_f}{T\,(T - T_f)}$$

::::

**Conclusion.** Le résultat est en « par kelvin ». Il ne dépend ni de la taille de la machine, ni de sa qualité $k$.

:::

3. **1,9 % et 1,2 % par degré.** $273/(318 \times 45)$ et $273/(338 \times 65)$.

4. **Environ 1 500 € par an, sans rien acheter.** $40\,000 \times 0{,}0124 \times 3$. L'eau chaude sanitaire doit pourtant rester assez chaude pour empêcher les bactéries de se développer. On baisse le chauffage, et l'on traite l'eau sanitaire à part, avec le responsable de l'installation.

![Limite du coefficient de performance selon la température de l'eau, pour une source à 0 degré](img/pacc-ex-cop.svg)

**Sur le graphe.**

- **Courbe bleue.** La limite de Carnot.
- **Courbe verte.** Une machine réelle, à 45 % de la limite.
- **Interprétation.** La courbe tombe vite : passer de 35 à 65 °C coûte presque la moitié de la performance.

```python run
def work(hot, heat=100.0, cold=273.0, quality=0.45):
    """Electricity for a given heat; kelvins."""
    return heat / quality * (1 - cold / hot)


def saving_per_degree(hot, cold=273.0):
    return cold / (hot * (hot - cold))


for celsius in (35, 45, 55, 65):
    hot = celsius + 273
    formula = 100 * saving_per_degree(hot)
    exact = 100 * (1 - work(hot - 1) / work(hot))
    print(f"eau à {celsius} °C : formule {formula:.2f} %,"
          f" calcul direct {exact:.2f} %".replace(".", ","))

bill = 40000
print(f"3 °C de moins à 65 °C :"
      f" {bill * (1 - work(335) / work(338)):.0f} € par an")
```

**Ce que cela représente.**

- **Données.** Deux températures.
- **Méthode.** On dérive $W(T)$, puis on calcule $W'/W = T_f/(T\,(T - T_f))$.
- **Résultat.** $273/(318 \times 45) \approx 0{,}019$, soit 1,9 % par degré.
- **Interprétation.** Un réglage gratuit rapporte parfois plus qu'une machine neuve.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. D'où viennent les 3 kWh livrés pour 1 kWh payé ?
2. Quand une pompe à chaleur marche-t-elle le mieux ?
3. Dans quelle unité met-on les températures ?
4. Que fait-on avant d'acheter une machine ?
5. La machine demande une nouvelle ligne électrique. Quel cours lire ?

**Solution**

1. **1 kWh du réseau, et 2 kWh pris dehors.** À revoir : [Un déménageur, pas un feu](#un-demenageur-pas-un-feu).
2. **Quand les deux températures sont proches.** À revoir : [La limite de Carnot](#la-limite-de-carnot).
3. **En kelvins.** À revoir : [Pièges classiques](#pieges-classiques).
4. **On réduit le besoin, puis on récupère.** À revoir : [Avant de produire, récupérer](#avant-de-produire-recuperer).
5. **Transformateur et réseau.** À revoir : [transformateur et réseau](transformateur-et-reseau.md).

## L'essentiel

- Une pompe à chaleur déplace la chaleur, elle ne la crée pas.
- L'écart de température fixe la limite.
- Un moteur rejette toujours de la chaleur.
- Un degré de moins fait gagner 1 à 2 %.
- On réduit, on récupère, puis on produit.
- Trois formules :
  - $\boldsymbol{Q_c = Q_f + W}$ pour le bilan
  - $\boldsymbol{\text{COP}_{\max} = \dfrac{T_c}{T_c - T_f}}$ pour chauffer
  - $\boldsymbol{\eta_{\max} = 1 - \dfrac{T_f}{T_c}}$ pour un moteur
- Image mentale : la pompe qui remonte l'eau de la cave.

# Récapitulatif / antisèche

| Question | Calcul | Repère |
|---|---|---|
| Que livre la machine ? | COP × électricité | de 2 à 5 |
| Quelle limite ? | $T_c/(T_c - T_f)$, en kelvins | le réel vaut environ la moitié |
| Est-ce rentable ? | comparer COP et $e\,r/g$ | refaire si les prix changent |
| Et par grand froid ? | COP du jour le plus froid | prévoir un appoint |
| Que jette l'atelier ? | puissance × heures communes | fours, compresseurs, eau de lavage |
| Quel fluide ? | fiche du constructeur | règles sur les gaz à effet de serre |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), le cycle de Carnot](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node24.html) : le cours de thermodynamique, en anglais.
- [Institut de technologie du Massachusetts (MIT), énergie thermique](https://ocw.mit.edu/courses/16-050-thermal-energy-fall-2002/) : les machines et leurs limites, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : pompe à chaleur et cycle de Carnot (YouTube)](https://www.youtube.com/results?search_query=pompe+a+chaleur+cycle+de+carnot+cop+cours+francais)
- [Coût complet et décision](../fil-3-acquisition-et-integration/exigences-consultation-fournisseurs.md) : consulter des fournisseurs avec des exigences mesurables.
