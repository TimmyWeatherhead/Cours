---
id: Timmy-IND-ACQ-JUM-001
titre: Jumeau numérique d'une machine
niveau: expert
classe: BAC+5
filiere: [ingénieur]
tags: [ingenieur, jumeau-numerique, modelisation, simulation, estimation, industrie]
metiers: [Acquisition de moyens industriels, Automatisme, Maintenance, Méthodes]
ordre: 21
resume: Une étuve chauffe, et un petit modèle nourri par ses capteurs annonce l'heure où elle sera prête, puis signale que la porte ferme mal. Le cours apprend à distinguer une maquette d'un jumeau, à construire le modèle le plus simple qui répond à une question, à le comparer à une prévision naïve, à le corriger avec une mesure et à savoir quand ne plus le croire.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme ISO 23247 (cadre du jumeau numérique pour la fabrication)** · **Vient de** : [Réseaux industriels et supervision](reseaux-industriels-supervision.md), [Maintenance prévisionnelle](maintenance-previsionnelle.md), [Chaleur et transferts](../../physique/fil-6-thermique/chaleur-transferts.md), [Équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) · **Sert à** : [Qualifier un moyen de production](qualifier-moyen-production.md), [Asservissements](../../physique/fil-5-electricite-signaux/asservissements.md)
>
> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · modélisation et simulation ; cours d'ouverture, proposé en complément du parcours

**À la fin de ce cours, vous saurez :**

- distinguer maquette, ombre et jumeau (exercice 1) ;
- construire et régler un modèle simple (exercices 2 et 6) ;
- mesurer sa qualité et sa portée (exercices 3 et 5) ;
- repérer une dérive (exercice 4) ;
- combiner un modèle et un capteur, tous deux imparfaits (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le GPS qui recalcule l'heure d'arrivée

Au départ, le GPS annonce : « arrivée à 17 h 10 ». Il a une carte, une vitesse prévue et un calcul. Dix minutes plus tard, un bouchon vous retient. Il voit votre position réelle, la compare à celle qu'il attendait, et corrige : « arrivée à 17 h 35 ».

Une carte en papier montre la même route. Elle ne sait ni où vous êtes, ni quand vous arriverez.

Un **jumeau numérique** fait avec une machine ce que le GPS fait avec la voiture. Il contient un modèle, il reçoit des mesures, il compare, il se corrige, et il annonce la suite.

![Boucle du jumeau : la machine envoie ses mesures ; le modèle prévoit ; on compare la prévision et la mesure ; l'écart corrige le modèle ou déclenche une alerte ; la décision revient vers la machine](img/jum-boucle.svg)

**Sur le schéma.**

- **Vert.** La machine réelle et ses capteurs.
- **Bleu.** Le modèle, qui calcule ce que la machine devrait faire.
- **Orange.** L'écart entre les deux. C'est l'information la plus précieuse.
- **Interprétation.** Un petit écart corrige le modèle. Un grand écart signale que la machine a changé.

::: facile
Un modèle calcule ce que la machine devrait faire.
Les capteurs disent ce qu'elle fait vraiment.
On compare les 2.
L'écart apprend quelque chose.
:::

## Maquette, ombre ou jumeau

Le mot « jumeau » est souvent employé pour un simple dessin en 3D. On distingue trois cas, selon la façon dont les données circulent :

| | De la machine au modèle | Du modèle à la machine | Exemple |
|---|---|---|---|
| **Maquette numérique** | à la main | à la main | plan 3D |
| **Ombre numérique** | automatique | à la main | écran qui suit la machine |
| **Jumeau numérique** | automatique | automatique | réglage calculé, puis envoyé |

Une ombre rend déjà beaucoup de services, et elle ne risque pas de dérégler la machine. Dans l'usage courant, on l'appelle souvent « jumeau » elle aussi. Avant d'acheter, on demande donc **quelles flèches existent vraiment**.

::: facile
Un dessin en 3D est une maquette.
Un modèle qui suit la machine est une ombre.
Un modèle qui la règle aussi est un jumeau.
:::

## Quand il aide, quand il gêne

| Situation | Le jumeau… | Quoi faire |
|---|---|---|
| Four long à chauffer | **aide** : il annonce l'heure et le défaut | un modèle à deux réglages |
| Essai dangereux ou coûteux | **aide** : on essaie d'abord dans le modèle | vérifier ensuite sur la machine |
| Machine modifiée chaque mois | **gêne** : le modèle est toujours en retard | attendre que la machine se stabilise |
| Question sans réponse chiffrée | **gêne** : un beau dessin ne décide rien | écrire d'abord la question |
| Protection d'une personne | **ne suffit pas** | [circuit de sécurité](fiabilite-commandes-securite.md) séparé |

::: facile
Le jumeau sert à répondre à une question.
Sans question, on garde son argent.
Un petit modèle bien réglé suffit souvent.
:::

> **À retenir** : un jumeau vaut par la question à laquelle il répond et par l'écart qu'il sait mesurer. Le dessin en 3D est facultatif.

# Les règles et les outils

## Règle 1 : écrire la question avant le modèle

Cette règle évite le projet de deux ans qui reproduit tout et ne répond à rien.

La norme ISO 23247 parle d'une représentation « adaptée à un usage ». On écrit donc :

1. la question : « à quelle heure l'étuve sera-t-elle à 120 °C ? » ;
2. la précision utile : « à 5 minutes près » ;
3. la décision qui suit : « à quelle heure faire venir l'équipe » ;
4. le délai de réponse accepté : « une minute ».

Le dessin de l'étuve n'apparaît dans aucune de ces lignes.

## Règle 2 : prendre le modèle le plus simple qui répond

Cette règle évite cinquante réglages que personne ne sait mesurer.

Une étuve reçoit de la chaleur et en perd par ses parois. On la résume par deux nombres :

- $C$ : la chaleur qu'il faut pour gagner un degré, en joules par kelvin (J/K) ;
- $R$ : la résistance des parois au passage de la chaleur, en kelvins par watt (K/W).

Avec une puissance $P$ constante, la température suit :

$$T(t) = T_\infty + (T_0 - T_\infty)\, e^{-t/\tau}$$

- $T_\infty = T_e + R\,P$ : la température finale, si l'on attend longtemps ;
- $\tau = R\,C$ : la **constante de temps**, en secondes ;
- $T_0$ et $T_e$ : la température de départ et celle de l'atelier.

::: demonstration La montée en température d'une étuve

**Données.** L'étuve a une température uniforme $T$. Elle reçoit la puissance $P$ et perd la puissance $\dfrac{T - T_e}{R}$. Au départ, $T(0) = T_0$.

**On cherche.** La température $T(t)$.

**Raisonnement.** Démonstration directe. On écrit le bilan d'énergie, puis on résout l'équation différentielle.

:::: calcul Du bilan à la solution
- [3] La chaleur gagnée par seconde est la chaleur reçue moins la chaleur perdue :

  $$C\,T' = P - \frac{T - T_e}{R}$$

- [4] On divise par $C$, puis on regroupe avec $\tau = R\,C$ et $T_\infty = T_e + R\,P$ :

  $$T' = \frac{T_\infty - T}{\tau}$$

- [4] On pose $u = T - T_\infty$. Alors $u' = -\dfrac{u}{\tau}$, dont la solution est :

  $$u(t) = u(0)\,e^{-t/\tau}$$

- [1] On revient à $T$, avec $u(0) = T_0 - T_\infty$ :

  $$T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}$$
::::

**Conclusion.** $T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}$, en degrés Celsius. Après une durée $\tau$, il reste 37 % du chemin à faire.

**Source.** [John H. Lienhard V et John H. Lienhard IV, *A Heat Transfer Textbook*, 6e édition, Massachusetts Institute of Technology, 2024, chapitre 1, « Lumped-capacity solution » (en anglais)](https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf)

:::

Un modèle appris sur des données peut remplacer la formule quand la physique est mal connue. Il lui faut beaucoup de mesures, et il ne sait rien des situations qu'il n'a jamais vues.

## Règle 3 : régler le modèle avec des essais simples

Cette règle évite de chercher tous les réglages à la fois.

- **Essai long.** On attend que la température se stabilise. On lit $T_\infty$, d'où $R = \dfrac{T_\infty - T_e}{P}$.
- **Essai de refroidissement.** On coupe le chauffage et l'on mesure la durée pour perdre 63 % de l'écart. C'est $\tau$, d'où $C = \dfrac{\tau}{R}$.

Les mesures qui ont servi à régler ne servent **pas** à vérifier. On garde d'autres journées pour cela.

## Règle 4 : comparer à une prévision naïve

Cette règle évite d'admirer une erreur de 2 °C sans savoir si c'est peu ou beaucoup.

L'erreur typique est la racine de la moyenne des carrés des erreurs. On la note RMSE (*root mean square error*) :

$$E = \sqrt{\frac{e_1^2 + e_2^2 + \dots + e_n^2}{n}}$$

On la calcule aussi pour une prévision **naïve** : « dans dix minutes, ce sera comme maintenant ». Un modèle qui ne fait pas mieux ne sert à rien, même s'il est très savant.

On regarde enfin la **moyenne** des erreurs. Si elle n'est pas proche de zéro, le modèle se trompe toujours du même côté. Cela se corrige.

## Règle 5 : corriger avec la mesure, sans la croire aveuglément

Cette règle évite un modèle qui s'éloigne, et un modèle qui copie les défauts du capteur.

Le modèle prévoit $x_m$, et le capteur affiche $z$. Tous deux se trompent un peu. On prend une valeur entre les deux :

$$\hat{x} = x_m + K\,(z - x_m)$$

- $K = 0$ : on ne croit que le modèle ;
- $K = 1$ : on ne croit que le capteur.

Si les erreurs typiques sont $\sigma_m$ pour le modèle et $\sigma_c$ pour le capteur, le meilleur choix est :

$$K = \frac{\sigma_m^2}{\sigma_m^2 + \sigma_c^2}$$

On croit donc davantage celui qui se trompe le moins. Répété à chaque mesure, ce calcul s'appelle un **filtre de Kalman**.

::: demonstration Le meilleur mélange entre un modèle et un capteur

**Données.** Le modèle a une erreur $\varepsilon_m$, le capteur une erreur $\varepsilon_c$. Elles sont de moyenne nulle, indépendantes, de variances $\sigma_m^2$ et $\sigma_c^2$.

**On cherche.** La valeur de $K$ qui rend la plus petite possible la variance de l'erreur de $\hat{x}$.

**Raisonnement.** Démonstration directe. On écrit l'erreur du mélange, sa variance, puis on cherche le minimum.

:::: calcul La variance, puis son minimum
- [3] On remplace dans la formule. L'erreur de $\hat{x}$ vaut :

  $$\varepsilon = (1 - K)\,\varepsilon_m + K\,\varepsilon_c$$

- [4] Les erreurs sont indépendantes. Leurs variances s'ajoutent, avec les coefficients au carré :

  $$v(K) = (1 - K)^2\,\sigma_m^2 + K^2\,\sigma_c^2$$

- [4] On dérive par rapport à $K$, et l'on cherche où la dérivée s'annule :

  $$v'(K) = -2\,(1 - K)\,\sigma_m^2 + 2\,K\,\sigma_c^2 = 0$$

- [1] On isole $K$. Comme $v''(K) = 2\,(\sigma_m^2 + \sigma_c^2) > 0$, c'est bien un minimum :

  $$K = \frac{\sigma_m^2}{\sigma_m^2 + \sigma_c^2}$$
::::

**Conclusion.** $K = \dfrac{\sigma_m^2}{\sigma_m^2 + \sigma_c^2}$, sans unité. En remplaçant, on trouve $v = \dfrac{\sigma_m^2\,\sigma_c^2}{\sigma_m^2 + \sigma_c^2}$, plus petite que chacune des deux variances.

**Source.** [Tony Lacey, *Tutorial: The Kalman Filter*, document hébergé par le Massachusetts Institute of Technology (en anglais)](http://web.mit.edu/kirtley/kirtley/binlustuff/literature/control/Kalman%20filter.pdf)

:::

## Règle 6 : surveiller l'écart, c'est lui qui parle

Cette règle évite un jumeau qui se corrige en silence pendant que la machine se dégrade.

L'écart $z - x_m$ se note chaque jour, **avant** correction. En temps normal, il se promène autour de zéro. On note $\sigma$ sa dispersion habituelle.

- **Un écart isolé au-delà de $3\sigma$.** On vérifie la mesure.
- **Des écarts toujours du même côté, ou qui grandissent.** La machine a changé, ou le capteur dérive.

Pour les départager, on ajoute une mesure indépendante, par exemple un thermomètre portatif.

## Règle 7 : ne pas prédire au-delà de ce que l'on sait

Cette règle évite la courbe précise au dixième de degré pour la semaine prochaine.

- **Dans le temps.** On refait le calcul avec les réglages un peu plus hauts, puis un peu plus bas. Quand les résultats s'écartent trop pour décider, on a dépassé l'**horizon**.
- **Dans le domaine.** Un modèle réglé entre 20 et 140 °C ne dit rien de fiable à 300 °C.

Toute réponse affichée porte donc une fourchette et un domaine de validité.

## Règle 8 : laisser la décision rapide à la machine

Cette règle évite l'étuve qui s'emballe parce qu'un serveur ne répond plus.

- La régulation et les sécurités restent dans l'automate.
- Le jumeau propose un réglage, l'automate vérifie qu'il est dans les limites permises.
- Sans nouvelle du jumeau, la machine garde un réglage sûr.

On commence toujours par une ombre. On ajoute la flèche de retour quand l'écart est resté petit pendant plusieurs mois.

## Règle 9 : nommer un responsable et dater le modèle

Cette règle évite le jumeau d'une machine qui n'existe plus.

Chaque version du modèle a un numéro, une date, ses réglages et ses limites. Une réparation, un déménagement ou un nouveau produit obligent à refaire les essais de la règle 3.

Dans un contrat, on demande le modèle, ses équations ou ses données d'apprentissage, et le droit de le modifier.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| $C$, $R$ | capacité et résistance thermiques | 60 000 J/K ; 0,05 K/W |
| $\tau$ | constante de temps $R\,C$ | 3 000 s, soit 50 min |
| $T_\infty$ | température finale | 140 °C |
| $E$ | erreur typique d'un modèle (RMSE) | 1,4 °C |
| $K$ | confiance donnée au capteur | 0,8 |
| Horizon | durée au-delà de laquelle la prévision ne sert plus | 1 heure |
| Ombre numérique | modèle qui suit la machine sans la commander | écran de suivi |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Mesures<br/>du réseau"] --> C["Jumeau<br/>numérique"]
    B["Équation<br/>physique"] --> C
    C --> D["Heure<br/>de production"]
    C --> E["Alerte de<br/>maintenance"]
    E --> F["Machine<br/>réparée"]
    F --> A
```

Le [réseau](reseaux-industriels-supervision.md) apporte les mesures, et la physique apporte l'équation. La [maintenance prévisionnelle](maintenance-previsionnelle.md) prolonge une courbe observée. Le jumeau va plus loin : il explique **pourquoi** la courbe devrait passer là.

# Exemple travaillé

AeroRive sèche des pièces dans une étuve à 120 °C. Le chauffage donne 2 400 W, l'atelier est à 20 °C. Des essais ont donné $C = 60\,000$ J/K et $R = 0{,}05$ K/W. Le chef d'équipe demande : « à quelle heure puis-je charger ? »

**Étape 1, les deux nombres utiles.** $T_\infty = T_e + R\,P = 20 + 0{,}05 \times 2\,400 = 140$ °C, et $\tau = R\,C = 0{,}05 \times 60\,000 = 3\,000$ s, soit 50 min.

**Étape 2, l'heure annoncée.** On cherche l'instant où $T(t) = 120$ :

$$t = \tau \ln \frac{T_\infty - T_0}{T_\infty - T} = 50 \times \ln \frac{120}{20} \approx 90 \text{ min}$$

Chauffage à 6 h, chargement annoncé à **7 h 30**.

**Étape 3, comparer à 6 h 30.** Le modèle attend $140 - 120\,e^{-0{,}6} \approx 74{,}1$ °C. La sonde affiche 70,7 °C. L'écart est de −3,4 °C, alors que sa dispersion habituelle est de 0,8 °C. C'est plus de $4\sigma$.

**Étape 4, chercher la cause.** La puissance lue est bien de 2 400 W, et un second thermomètre confirme 70,7 °C. L'étuve perd donc plus de chaleur que d'habitude. On cherche la valeur de $R$ qui explique la mesure : **0,04 K/W** au lieu de 0,05.

**Étape 5, prévoir de nouveau.** Avec $R = 0{,}04$, la température finale n'est plus que de $20 + 0{,}04 \times 2\,400 = 116$ °C. L'étuve **n'atteindra jamais** 120 °C.

**Étape 6, décider.** On vérifie la porte tout de suite. Le joint est pincé. Sans le jumeau, on l'aurait découvert à 7 h 30, l'équipe déjà sur place.

![Température de l'étuve : la courbe prévue atteint 120 degrés après 90 minutes ; la mesure à 30 minutes tombe sous la courbe ; la courbe corrigée plafonne à 116 degrés](img/jum-etuve.svg)

**Ce que cela représente.**

- **Données.** Un modèle à deux réglages et une seule mesure à 6 h 30.
- **Résultat.** $T_\infty$ passe de 140 à 116 °C : l'objectif de 120 °C devient impossible.
- **Interprétation.** À 6 h 30, l'écart de 3 °C n'aurait inquiété personne. Seul le modèle permet de voir où il mène.

Ce programme retrouve la résistance par dichotomie, puis refait la prévision :

```python run
from math import exp, log

AIR, POWER, CAPACITY = 20.0, 2400.0, 60000.0   # °C, W, J/K


def temperature(minutes, resistance):
    """Température de l'étuve, départ à froid."""
    final = AIR + resistance * POWER
    tau = resistance * CAPACITY / 60            # min
    return final + (AIR - final) * exp(-minutes / tau)


def ready_time(target, resistance):
    """Minutes pour atteindre la cible, ou None."""
    final = AIR + resistance * POWER
    if final <= target:
        return None
    tau = resistance * CAPACITY / 60
    return tau * log((final - AIR) / (final - target))


def find_resistance(minutes, measured):
    """Résistance qui explique la mesure."""
    low, high = 0.01, 0.10
    for _ in range(50):
        middle = (low + high) / 2
        if temperature(minutes, middle) < measured:
            low = middle
        else:
            high = middle
    return middle


print(f"prévu à 30 min : {temperature(30, 0.05):.1f} °C".replace(".", ","))
print(f"120 °C après {ready_time(120, 0.05):.0f} min")
found = find_resistance(30, 70.7)
print(f"résistance corrigée : {found:.3f} K/W".replace(".", ","))
print(f"température finale : {AIR + found * POWER:.0f} °C")
print("atteindra 120 °C :", "non" if ready_time(120, found) is None
      else "oui")
```

# Pièges classiques

> **Piège classique** : prendre une belle image pour un jumeau.
>
> **Copie fautive.** « Le fournisseur livre un jumeau numérique : on peut tourner autour de la machine en 3D. »
>
> **Diagnostic.** Aucune mesure n'entre, aucune prévision ne sort.
>
> **Correction.** On demande les flèches : quelles données, dans quel sens, à quelle fréquence ?

> **Piège n°2** : vérifier le modèle avec les mesures qui l'ont réglé.
>
> **Copie fautive.** « L'erreur est de 0,1 °C sur la journée d'essai. »
>
> **Diagnostic.** Le modèle récite sa leçon. On ne sait rien du lendemain.
>
> **Correction.** On calcule l'erreur sur des journées gardées à part.

> **Piège n°3** : corriger sans regarder ce que l'on corrige.
>
> **Copie fautive.** « Le jumeau colle au capteur, tout va bien. »
>
> **Diagnostic.** Il suit aussi un capteur qui dérive.
>
> **Correction.** On trace l'écart **avant** correction, jour après jour.

> **Piège n°4** : ajouter des réglages jusqu'à ce que tout colle.
>
> **Copie fautive.** « Avec douze paramètres, la courbe passe par tous les points. »
>
> **Diagnostic.** Le modèle a appris le bruit des mesures.
>
> **Correction.** On garde le modèle le plus simple qui tient la précision demandée.

> **Piège n°5** : oublier de mettre le modèle à jour.
>
> **Copie fautive.** « Le jumeau se trompe depuis l'été, on ne le regarde plus. »
>
> **Diagnostic.** L'isolation a été refaite en juillet. Les réglages décrivent l'ancienne étuve.
>
> **Correction.** Toute modification de la machine déclenche un nouvel essai.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelles flèches ?

**Difficulté : 1/5**

Dire s'il s'agit d'une maquette, d'une ombre ou d'un jumeau.

- **a.** Un plan 3D de la ligne, mis à jour à la main après chaque travaux.
- **b.** Un écran qui montre la ligne, avec les températures reçues chaque seconde.
- **c.** Un calcul qui reçoit la météo et les mesures, puis règle lui-même le chauffage.
- **d.** Un tableur rempli chaque vendredi par le technicien.
- **e.** Le GPS d'une voiture que vous conduisez.

**Solution**

| Cas | Réponse | Raison |
|---|---|---|
| a | maquette | aucune donnée automatique |
| b | ombre | la machine informe, rien ne revient |
| c | jumeau | les deux sens sont automatiques |
| d | maquette | la saisie est manuelle |
| e | ombre | il connaît la position, et c'est vous qui tournez le volant |

**À retenir.** Le classement ne dit pas lequel est le meilleur. Une ombre utile vaut mieux qu'un jumeau dont personne n'ose se servir.

## Exercice 2 — Deux essais, deux réglages

**Difficulté : 2/5**

Une étuve reçoit 1 800 W dans un atelier à 20 °C. Elle se stabilise à 110 °C. On coupe le chauffage : 50 minutes plus tard, elle est à 53 °C.

1. Calculer $R$.
2. Quelle part de l'écart avec l'atelier reste-t-il après 50 minutes ? En déduire $\tau$.
3. Calculer $C$.
4. Quelle puissance faut-il pour rester à 120 °C ?

**Solution**

1. $R = \dfrac{T_\infty - T_e}{P} = \dfrac{110 - 20}{1\,800} = 0{,}05$ K/W.

2. L'écart passe de 90 à 33 °C : il en reste $33/90 \approx 37$ %. C'est $e^{-1}$, donc $\tau = 50$ **min**, soit 3 000 s.

3. $C = \dfrac{\tau}{R} = \dfrac{3\,000}{0{,}05} = 60\,000$ J/K.

4. À température stable, la chaleur reçue égale la chaleur perdue : $P = \dfrac{120 - 20}{0{,}05} = 2\,000$ W.

**À retenir.** Une montée, une descente, et le modèle est réglé. Les essais tiennent dans une journée.

## Exercice 3 — Trois prévisions en concours

**Difficulté : 2/5**

On compare trois façons de prévoir la température dans dix minutes. Voici leurs erreurs sur cinq essais, en °C.

| Prévision | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| modèle A | 1 | −2 | 1 | 0 | −2 |
| modèle B | 2 | 2 | 2 | 2 | 2 |
| naïve : « comme maintenant » | −4 | −4 | −3 | −3 | −2 |

1. Calculer l'erreur typique de chacune.
2. Laquelle choisir telle quelle ?
3. Le modèle B a un défaut particulier. Lequel ? Comment le corriger ?
4. Après cette correction, que peut-on conclure ?

**Solution**

1. Modèle A : $E = \sqrt{\dfrac{1 + 4 + 1 + 0 + 4}{5}} = \sqrt{2} \approx 1{,}4$ °C. Modèle B : $E = 2$ °C. Naïve : $E = \sqrt{\dfrac{54}{5}} \approx 3{,}3$ °C.

2. Le modèle **A**. Les deux modèles font mieux que la prévision naïve.

3. Il se trompe toujours de +2 °C. On retire 2 °C à toutes ses prévisions.

4. Son erreur devient nulle sur ces cinq essais. C'est prometteur, mais on a réglé et vérifié sur les mêmes mesures. Il faut **cinq autres essais** avant de conclure.

**À retenir.** Une erreur constante se corrige d'un trait. Une erreur qui change de signe demande un meilleur modèle.

## Exercice 4 — L'écart qui glisse

**Difficulté : 3/5**

Chaque matin, on note l'écart entre la sonde et le modèle. Sa dispersion habituelle est de 0,8 °C.

| Jour | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Écart (°C) | 0,3 | −0,5 | 0,4 | 0,9 | 1,5 | 2,0 | 2,7 |

1. Quel jour dépasse-t-on $3\sigma$ ?
2. Pouvait-on réagir plus tôt ? Sur quel signe ?
3. L'écart est positif : la sonde affiche plus que le modèle. Citer deux causes possibles.
4. Un thermomètre portatif, au jour 7, donne la même valeur que le modèle. Que conclure ?
5. Si le jumeau s'était corrigé chaque jour sans rien noter, qu'aurait-on vu ?

**Solution**

1. $3\sigma = 2{,}4$ °C : on le dépasse le **jour 7**.

2. Oui. Depuis le jour 3, l'écart est toujours positif et il grandit chaque jour. Dès le jour 5 ou 6, la **tendance** justifie une vérification.

3. La sonde dérive vers le haut, ou l'étuve chauffe vraiment plus : puissance trop forte, meilleure isolation, moins de pièces à l'intérieur.

4. L'étuve est à la bonne température, et c'est la **sonde** qui dérive. On l'étalonne ou on la change. Une régulation qui croirait cette sonde chaufferait trop peu.

5. Rien. L'écart de chaque jour aurait paru petit, et la dérive serait entrée dans le modèle.

![Exercice 4 : écart quotidien entre la sonde et le modèle ; il oscille autour de zéro les trois premiers jours, puis monte régulièrement et dépasse le seuil de 2,4 degrés le septième jour](img/jum-ex-derive.svg)

**À retenir.** Un seuil voit un accident. Une tendance voit une dérive.

## Exercice 5 — Jusqu'où peut-on prévoir ?

**Difficulté : 3/5**

On connaît $R = 0{,}05$ K/W à 10 % près, donc entre 0,045 et 0,055. La capacité $C = 60\,000$ J/K et la puissance de 2 400 W sont bien connues. L'étuve part de 20 °C.

1. Calculer la température finale dans les deux cas extrêmes.
2. Calculer la température après 10 minutes dans ces deux cas.
3. Comparer les deux fourchettes. Comment l'expliquer ?
4. Une mesure à 10 minutes permet-elle de bien régler $R$ ? Quand faut-il mesurer ?

**Solution**

1. $T_\infty = 20 + 0{,}045 \times 2\,400 = 128$ °C, et $20 + 0{,}055 \times 2\,400 = 152$ °C. La fourchette est large de **24 °C**.

2. Avec $\tau = 2\,700$ s : $T = 128 - 108\,e^{-600/2\,700} \approx 41{,}5$ °C. Avec $\tau = 3\,300$ s : $T = 152 - 132\,e^{-600/3\,300} \approx 41{,}9$ °C. La fourchette est large de **0,4 °C**.

3. Au début, l'étuve est froide et ne perd presque rien. Seule compte la capacité $C$. Les pertes n'interviennent que lorsqu'elle est chaude, et $R$ avec elles.

4. Non : 10 % d'erreur sur $R$ ne change la mesure que de 0,2 °C, moins que la dispersion de la sonde. On règle $R$ sur la **fin** de la montée, et $C$ sur le début.

**À retenir.** Une bonne prévision à dix minutes ne prouve rien pour deux heures. On vérifie un modèle à l'échéance où l'on s'en sert.

## Exercice 6 — L'étuve d'un matin d'hiver

**Difficulté : 4/5**

On garde l'étuve de l'exemple : $C = 60\,000$ J/K, $R = 0{,}05$ K/W, 2 400 W. L'habitude est d'allumer 90 minutes avant la production.

1. En hiver, l'atelier et l'étuve sont à 5 °C. Quelle est la température finale ? Combien de temps faut-il pour atteindre 120 °C ?
2. Quelle température a-t-on au bout de 90 minutes ?
3. Une équipe propose de laisser l'étuve à 120 °C toute la nuit, soit 10 heures, atelier à 20 °C. Calculer l'énergie dépensée.
4. Comparer à un arrêt suivi d'un réchauffage complet de 90 minutes, atelier à 20 °C.
5. Quelle consigne donner ?

**Solution**

1. $T_\infty = 5 + 120 = 125$ °C. La durée vaut :

$$t = \tau \ln \frac{T_\infty - T_0}{T_\infty - T} = 50 \times \ln \frac{120}{5} \approx 159 \text{ min}$$

   Il faut **2 h 39** au lieu de 1 h 30.

2. $T = 125 - 120\,e^{-90/50} \approx 105$ °C. Les premières pièces seraient mal séchées.

3. Il faut 2 000 W pour compenser les pertes, comme à l'exercice 2. Sur 10 heures : **20 kWh**.

4. Le réchauffage demande $2{,}4 \times 1{,}5 = 3{,}6$ kWh. L'arrêt économise environ **16 kWh** par nuit.

5. On arrête chaque soir. Le jumeau lit la température de l'atelier et calcule l'heure d'allumage : 1 h 30 avant à 20 °C, 2 h 40 avant à 5 °C.

**À retenir.** Une seule formule remplace une habitude fausse l'hiver et une dépense inutile la nuit.

## Exercice 7 — À qui se fier ? (exercice pivot : le minimum d'un polynôme)

**Difficulté : 5/5**

Le modèle prévoit 80 °C, avec une erreur typique $\sigma_m = 2$ °C. La sonde affiche 84 °C, avec une erreur typique $\sigma_c = 1$ °C. Les erreurs sont indépendantes et de moyenne nulle.

**Rappel.** Un polynôme $a\,x^2 + b\,x + c$, avec $a > 0$, est minimal en $x = -\dfrac{b}{2a}$. Voir le cours [Polynômes du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md).

1. Écrire la variance $v(K) = (1 - K)^2 \sigma_m^2 + K^2 \sigma_c^2$ sous la forme d'un polynôme.
2. Trouver le meilleur $K$, puis la valeur retenue $\hat{x}$.
3. Quelle est l'erreur typique du mélange ? La comparer à celles du modèle et de la sonde.
4. Un collègue prend la moyenne simple, $K = 0{,}5$. Que perd-il ?
5. En réalité, la sonde affiche 3 °C de trop, tout le temps. Que devient le mélange ? Le calcul le signale-t-il ?

**Solution**

1. $v(K) = 4\,(1 - 2K + K^2) + K^2 = 5K^2 - 8K + 4$.

2. $K = \dfrac{8}{2 \times 5} = 0{,}8$. Donc $\hat{x} = 80 + 0{,}8 \times 4 = 83{,}2$ °C.

3. $v(0{,}8) = 3{,}2 - 6{,}4 + 4 = 0{,}8$, donc l'erreur typique vaut $\sqrt{0{,}8} \approx 0{,}89$ °C. C'est **mieux que la sonde seule** (1 °C) et que le modèle seul (2 °C).

4. $v(0{,}5) = 1{,}25 - 4 + 4 = 1{,}25$, soit 1,12 °C. La moyenne simple fait **moins bien que la sonde seule** : elle donne trop de poids au modèle.

5. Le mélange est décalé de $0{,}8 \times 3 = 2{,}4$ °C. Le calcul suppose des erreurs de moyenne nulle : il ne signale rien. Seul l'écart entre sonde et modèle, toujours positif, peut alerter.

![Exercice 7 : variance du mélange en fonction de K ; elle vaut 4 pour le modèle seul, 1 pour la sonde seule, et atteint son minimum de 0,8 pour K égal à 0,8](img/jum-ex-melange.svg)

**À retenir.** Deux informations imparfaites valent mieux qu'une, à condition de les peser. Aucun mélange ne corrige un capteur faussé.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Malik affirme : « Plus le modèle est détaillé, meilleur est le jumeau. » Vrai ou faux ? Justifiez.
2. Une étuve a une constante de temps de 40 min. Quelle part du chemin reste-t-il après 40 min ?
3. Un modèle a une erreur typique de 2 °C, la prévision naïve de 1,5 °C. Que faire du modèle ?
4. Le modèle et le capteur ont la même erreur typique. Que vaut $K$ ?
5. Cette question vient du cours sur la maintenance prévisionnelle. Pourquoi donner une fourchette avec une date ?

**Solution**

1. **Faux.** Chaque réglage de plus doit être mesuré, et il peut apprendre le bruit. À revoir : [Règle 2](#regle-2-prendre-le-modele-le-plus-simple-qui-repond).
2. **37 %.** À revoir : [Règle 2](#regle-2-prendre-le-modele-le-plus-simple-qui-repond).
3. **Ne pas l'utiliser** : il fait moins bien que « comme maintenant ». À revoir : [Règle 4](#regle-4-comparer-a-une-prevision-naive).
4. **0,5**, la moyenne simple. À revoir : [Règle 5](#regle-5-corriger-avec-la-mesure-sans-la-croire-aveuglement).
5. **Une petite erreur de mesure déplace beaucoup la date.** À revoir : [Maintenance prévisionnelle](maintenance-previsionnelle.md).

## L'essentiel

- Une question d'abord, un modèle ensuite, un dessin s'il reste du temps.
- Maquette, ombre, jumeau : on regarde les flèches automatiques.
- Une montée en température :
  - $\boldsymbol{T(t) = T_\infty + (T_0 - T_\infty)\, e^{-t/\tau}}$
- Un modèle doit battre la prévision naïve, sur des mesures nouvelles.
- Correction par la mesure :
  - $\boldsymbol{\hat{x} = x_m + K\,(z - x_m)}$
  - $\boldsymbol{K = \dfrac{\sigma_m^2}{\sigma_m^2 + \sigma_c^2}}$
- L'écart avant correction se note chaque jour : c'est lui qui prévient.
- La décision rapide reste dans la machine.
- Image mentale : le GPS qui recalcule l'heure d'arrivée.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lancer un projet | question, précision, décision, délai | Règle 1 |
| Modéliser une chauffe | $T_\infty = T_e + R\,P$ et $\tau = R\,C$ | Règle 2 |
| Régler | essai long, puis refroidissement | Règle 3 |
| Juger | RMSE contre prévision naïve | Règle 4 |
| Corriger | mélange avec $K$ | Règle 5 |
| Repérer une dérive | écart avant correction, seuil et tendance | Règle 6 |
| Ne pas se tromper de portée | fourchette et domaine | Règle 7 |
| Rester en sécurité | décision dans l'automate | Règle 8 |
| Durer | version, date, responsable | Règle 9 |

# Ressources et liens

## Sources du cours

- [*Use Case Scenarios for Digital Twin Implementation Based on ISO 23247*, NIST AMS 400-2 (en anglais)](https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.400-2.pdf) : définition, synchronisation, exemples en atelier.
- [*Towards a Unifying Reference Model for Digital Twins of Cyber-Physical Systems* (en anglais)](https://arxiv.org/pdf/2507.04871) : maquette, ombre et jumeau selon le sens des données.
- [*A Heat Transfer Textbook*, Massachusetts Institute of Technology (en anglais)](https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf) : modèle thermique à une seule température.
- [Tony Lacey, *Tutorial: The Kalman Filter* (en anglais)](http://web.mit.edu/kirtley/kirtley/binlustuff/literature/control/Kalman%20filter.pdf) : mélange d'un modèle et d'une mesure.

## Vidéos et liens

- [Vidéos : jumeau numérique dans l'industrie (YouTube)](https://www.youtube.com/results?search_query=jumeau+numerique+industrie+explication)
- [Vidéos : comprendre le filtre de Kalman (YouTube)](https://www.youtube.com/results?search_query=filtre+de+kalman+explication+simple)
- [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : la méthode employée par le programme.
- [Loi normale](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : d'où vient le seuil de $3\sigma$.
