---
id: Timmy-INF-IAR-MLEA-001
titre: Apprendre par l'exemple, entraîner et juger un modèle
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, apprentissage automatique, classification, surapprentissage, matrice de confusion, validation croisée]
metiers: [Développement avec l'IA, Applications métier, Qualité]
ordre: 1
resume: Un programme annonce 98 % de bonnes réponses, et il ne sert à rien. Comment est-ce possible ? Ce cours montre comment une machine apprend à partir d'exemples, pourquoi elle peut réciter sans comprendre, quels chiffres disent la vérité, et comment choisir un seuil d'alerte quand une erreur coûte cinquante fois plus qu'une autre.
---

> **Fil rouge Intelligence artificielle** · **Vient de** : [boucles en Python](../python/boucles-python.md), [qualité des données et vie privée](../bases-de-donnees/qualite-donnees-vie-privee.md), [probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) · **Sert à** : [réseaux de neurones](reseaux-de-neurones.md), [suivre un modèle en service](suivre-un-modele-en-service.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Admin.08 « Techniques d'intelligence artificielle » : « Techniques d'apprentissage automatique (machine learning), analyse et prédiction » ; apprentissage critique AC34.03

**À la fin de ce cours, vous saurez :**

- reconnaître le type de problème (exercice 1) ;
- lire une matrice de confusion, et ses pièges (exercices 2 et 3) ;
- repérer une triche involontaire dans les données (exercice 4) ;
- comparer deux modèles honnêtement (exercice 5) ;
- choisir un seuil selon le coût des erreurs (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les programmes de ce cours n'utilisent aucune bibliothèque. En entreprise, on se sert d'outils tout prêts, comme scikit-learn. Les idées restent les mêmes.

# Ce que la notion représente

## L'enfant et le chien

Personne n'explique à un enfant la définition du chien. On lui en montre. Après vingt chiens, il reconnaît le vingt et unième, même d'une race inconnue.

L'**apprentissage supervisé** fait pareil. On donne des exemples avec la bonne réponse. Le programme en tire un **modèle**, qui répond ensuite sur des cas nouveaux.

::: facile
On montre des exemples avec la réponse.
Le programme cherche ce qui se répète.
Ensuite, il répond sur un cas nouveau.
:::

## Réviser, ou apprendre par cœur

Un élève apprend par cœur les corrigés des années passées. Il a 20 sur 20 aux anciens sujets. Le jour de l'examen, les nombres changent, et il échoue.

Un modèle peut faire la même chose. On parle de **surapprentissage**. Pour le voir, on cache une partie des exemples, et on ne les sort qu'à la fin, comme un examen.

![Trois modèles sur les mêmes points : trop simple, juste, et trop compliqué](img/mlea-ajustement.svg)

**Sur le schéma.**

- **À gauche.** Une droite trop simple : elle rate la forme.
- **Au milieu.** Une courbe douce : elle suit la tendance.
- **À droite.** Une courbe qui passe par tous les points, y compris leurs erreurs.
- **Interprétation.** La troisième gagne sur les exemples connus. Elle perd sur les suivants.

::: facile
Réciter donne 20 sur 20 aux vieux sujets.
Comprendre donne une bonne note au nouveau.
On garde donc un examen caché.
:::

## Les deux façons de se tromper

Un détecteur de fumée peut sonner pour un toast, ou se taire pendant un incendie. Ces deux erreurs n'ont pas le même prix.

- **Fausse alerte** : on signale un cas normal.
- **Cas manqué** : on laisse passer un vrai problème.

Un seul pourcentage de réussite mélange les deux. On les compte donc séparément.

::: facile
Le toast fait sonner : fausse alerte.
Le feu passe sans bruit : cas manqué.
Le 2e coûte bien plus cher.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Variables | ce que l'on connaît du cas | vibration, température |
| Cible | ce que l'on veut deviner | bonne pièce ou rebut |
| Classification | la cible est une catégorie | bon, rebut |
| Régression | la cible est un nombre | une cote en mm |
| Rappel | part des vrais problèmes que l'on trouve | 80 % |
| Précision | part des alertes qui sont vraies | 40 % |
| Seuil | probabilité à partir de laquelle on alerte | 0,02 |

::: facile
Classification : choisir une case.
Régression : donner un nombre.
Rappel : combien de problèmes trouvés.
Précision : combien d'alertes vraies.
:::

# Les règles et les outils

## Trois paquets d'exemples

1. **Entraînement**, environ 60 % : le modèle s'en sert pour apprendre.
2. **Validation**, environ 20 % : on compare des réglages.
3. **Test**, environ 20 % : on l'ouvre **une seule fois**, à la fin.

Si l'on regarde le test à chaque essai, on finit par choisir le modèle qui lui plaît. L'examen n'est plus caché.

Avec peu de données, on fait une **validation croisée**. On coupe les exemples en cinq parts. Chacune sert d'examen à son tour, et l'on fait la moyenne des cinq notes.

## La matrice de confusion

On range les réponses dans un tableau. Ici, « positif » veut dire « rebut », ce que l'on cherche.

| | Le modèle dit rebut | Le modèle dit bon |
|---|---|---|
| **Vrai rebut** | vrai positif (VP) | faux négatif (FN) : cas manqué |
| **Vraie bonne pièce** | faux positif (FP) : fausse alerte | vrai négatif (VN) |

On en tire deux mesures :

$$\text{rappel} = \frac{VP}{VP + FN} \qquad \text{précision} = \frac{VP}{VP + FP}$$

Le rappel se lit **en ligne**, la précision **en colonne**. Quand l'une monte, l'autre descend souvent.

## Un modèle très simple : les plus proches voisins

Pour juger une pièce, on cherche les $k$ pièces connues qui lui ressemblent le plus. Elles votent.

- $k = 1$ : on copie le voisin le plus proche. C'est du par cœur.
- $k$ très grand : tout le monde vote, et la majorité gagne toujours.
- Entre les deux, on trouve le bon réglage, avec le paquet de validation.

On met d'abord les variables à la même échelle. Sinon, une température en degrés écrase une vibration en millimètres.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Qualité des données<br/>(BAC+3)"] --> C["Apprendre<br/>par l'exemple (BAC+3)"]
    B["Probabilités conditionnelles<br/>(Terminale)"] --> C
    C --> D["Réseaux de neurones<br/>(BAC+3)"]
    C --> E["Suivre un modèle<br/>en service (BAC+3)"]
```

# Exemple travaillé

**Prévoir une panne de pompe.** On connaît la vibration et la température de 300 pompes, et l'on sait lesquelles sont tombées en panne dans le mois.

**Étape 1, la question.** Panne ou pas : c'est une classification.

**Étape 2, couper.** 200 pompes pour apprendre, 100 pour l'examen, tirées au hasard.

**Étape 3, essayer plusieurs réglages.** On fait voter 1, 15 puis 151 voisines.

**Étape 4, lire les deux notes.** Avec une seule voisine, la note est parfaite sur les pompes connues, et tombe sur les autres. Avec 151, les deux notes sont médiocres. Avec 15, elles se ressemblent, et l'examen est réussi.

**Étape 5, choisir.** On garde 15. Le signe d'un modèle sain est la **ressemblance** des deux notes, plus que la hauteur de la première.

Dans un vrai projet, on choisirait $k$ sur un paquet de validation. On garderait le test pour la fin.

```python run
import random

random.seed(5)


def make_pump():
    """Return (vibration, heat, fails); both scaled 0 to 1."""
    x, y = random.random(), random.random()
    risk = 0.9 if x > 0.5 and y > 0.5 else 0.1
    return x, y, random.random() < risk


def predict(known, x, y, k):
    nearest = sorted(known, key=lambda p:
                     (p[0] - x) ** 2 + (p[1] - y) ** 2)[:k]
    return 2 * sum(p[2] for p in nearest) > k


def score(known, pumps, k):
    good = sum(predict(known, x, y, k) == fails
               for x, y, fails in pumps)
    return 100 * good / len(pumps)


train = [make_pump() for _ in range(200)]
test = [make_pump() for _ in range(100)]
print("voisines   connues   examen")
for k in (1, 15, 151):
    print(f"{k:8} {score(train, train, k):8.0f} %"
          f" {score(train, test, k):7.0f} %")
```

# Pièges classiques

> **Piège classique** : se fier au taux de bonnes réponses. **Copie fautive :** « 98 % de réussite, on installe. » **Diagnostic :** il y a 2 % de rebuts, et le modèle répond toujours « bon ». **Correction :** regarder le rappel et la précision.

> **Piège n°2** : échanger rappel et précision. **Copie fautive :** « La précision, c'est la part des rebuts trouvés. » **Diagnostic :** c'est la définition du rappel. **Correction :** précision = la confiance à accorder à une alerte.

> **Piège n°3** : donner la réponse dans les questions. **Copie fautive :** « J'ajoute la date de réparation aux variables. » **Diagnostic :** cette date n'existe qu'après la panne. **Correction :** ne garder que ce que l'on connaît au moment de prédire.

> **Piège n°4** : ouvrir le test à chaque essai. **Copie fautive :** « Je change un réglage jusqu'à ce que le test monte. » **Diagnostic :** le test est devenu un entraînement. **Correction :** régler sur la validation.

> **Piège n°5** : prendre une ressemblance pour une cause. **Copie fautive :** « Les pompes bleues tombent en panne, repeignons-les. » **Diagnostic :** les bleues sont aussi les plus vieilles. **Correction :** un modèle prédit. Pour agir, il faut une expérience.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Nombre ou case ?

**Difficulté : 1/5**

**Énoncé.** Classification, régression, ou aucun des deux ?

1. Deviner la durée d'un trajet.
2. Dire si un courriel est indésirable.
3. Reconnaître un chiffre écrit à la main.
4. Calculer une facture à partir des prix et des quantités.

**Solution**

1. **Régression.** On attend un nombre de minutes.
2. **Classification**, à deux cases.
3. **Classification, à dix cases.** Un 7 n'est pas « plus grand » qu'un 3 pour une image.
4. **Aucun des deux.** La règle est connue : on multiplie et on additionne. Apprendre ce que l'on sait calculer coûte cher, et se trompe parfois.

## Exercice 2 — Remplir le tableau

**Difficulté : 2/5**

**Énoncé.** Sur 1 000 pièces, 20 sont mauvaises. Le modèle lance 40 alertes, dont 16 justes.

1. Remplissez la matrice de confusion.
2. Calculez le rappel, la précision et le taux de bonnes réponses.
3. Traduisez chaque nombre en une phrase pour le chef d'atelier.

**Solution**

1. **VP = 16, FN = 4, FP = 24, VN = 956.**
2. **80 %, 40 % et 97,2 %.** $16/20$, $16/40$ et $972/1\,000$.
3. **Rappel :** « Il trouve quatre rebuts sur cinq. » **Précision :** « Quand il alerte, il a raison deux fois sur cinq. » **Bonnes réponses :** ce nombre ne lui apprend presque rien.

## Exercice 3 — Le modèle paresseux

**Difficulté : 3/5**

**Énoncé.** Reprenez les 1 000 pièces. Un modèle répond toujours « bon ».

1. Quel est son taux de bonnes réponses ? Son rappel ?
2. Un rebut livré coûte 500 €, un contrôle inutile 10 €. Combien coûte chaque modèle ?
3. Quel indicateur faut-il afficher ?

**Solution**

1. **98 % et 0 %.** Il bat le modèle de l'exercice 2, et ne trouve rien.
2. **10 000 € contre 2 240 €.** $20 \times 500$ d'un côté, $4 \times 500 + 24 \times 10$ de l'autre.
3. **Le coût en euros.** Tout le monde le comprend. On compare toujours à ce modèle paresseux : c'est le minimum à battre.

## Exercice 4 — Trop beau pour être vrai

**Difficulté : 3/5**

**Énoncé.** Un modèle repère les pièces fissurées sur photo, avec 99,8 % de réussite. En atelier, il tombe à 61 %. Trouvez une explication possible pour chaque indice.

1. Chaque pièce a été photographiée dix fois, et les photos ont été mélangées avant de couper les paquets.
2. Les pièces fissurées ont été photographiées le mardi, sur une table grise.
3. Le nom du fichier contient « KO » pour les pièces fissurées.

**Solution**

1. **La même pièce se trouve dans les deux paquets.** Le modèle la reconnaît. On coupe **par pièce**, jamais par photo.
2. **Il a appris la couleur de la table.** On varie les fonds, et l'on photographie les deux sortes le même jour.
3. **La réponse est dans la question.** Le programme a pu lire le nom.

Un résultat presque parfait se fête après une enquête.

## Exercice 5 — Deux modèles, cinq notes

**Difficulté : 4/5**

**Énoncé.** En validation croisée, le modèle A obtient 0,82 ; 0,78 ; 0,85 ; 0,80 et 0,75. Le modèle B obtient 0,81 en moyenne, avec une dispersion semblable.

1. Calculez la moyenne de A et l'écart type de ses notes.
2. B est-il meilleur ?
3. Que feriez-vous pour décider ?

**Solution**

1. **0,80 et 0,04 environ.** Les écarts sont 0,02 ; −0,02 ; 0,05 ; 0 et −0,05.
2. **On ne peut pas le dire.** Un point d'écart est quatre fois plus petit que la dispersion.
3. **Comparer sur les mêmes cinq parts, puis regarder le reste.** À note égale, on garde le plus simple, le plus rapide et le plus facile à expliquer. Ou l'on récolte plus de données.

## Exercice 6 — Bouger le curseur

**Difficulté : 4/5**

**Énoncé.** Le modèle donne une probabilité de rebut. On compte les erreurs sur 1 000 pièces, dont 20 mauvaises, pour trois seuils. Un cas manqué coûte 500 €, une fausse alerte 10 €.

| Seuil | Cas manqués | Fausses alertes |
|---|---|---|
| 0,50 | 9 | 3 |
| 0,10 | 4 | 24 |
| 0,02 | 1 | 110 |

1. Calculez le rappel pour chaque seuil.
2. Calculez le coût.
3. Le contrôle devient automatique, et une fausse alerte coûte 1 €. Que devient le meilleur seuil ?
4. Et si le contrôle détruit la pièce, pour 100 € ?

**Solution**

1. **55 %, 80 % et 95 %.**
2. **4 530 €, 2 240 € et 1 600 €.** Le seuil habituel de 0,50 est le pire.
3. **Encore plus bas.** Les coûts sont de 4 503, 2 024 et 610 € : on explorerait sous 0,02.
4. **0,10.** Les coûts deviennent 4 800, 4 400 et 11 500 €. Le modèle n'a pas changé. Seul le prix des erreurs a bougé.

![Coût total selon le seuil d'alerte, avec un minimum pour un seuil bas](img/mlea-ex-seuil.svg)

**Sur le graphe.**

- **Barres rouges.** Le coût des cas manqués.
- **Barres orange.** Le coût des fausses alertes.
- **Interprétation.** Descendre le seuil échange des erreurs chères contre des erreurs bon marché.

## Exercice 7 — Le seuil idéal (exercice pivot : probabilités conditionnelles)

**Difficulté : 5/5**

**Énoncé.** Pour une pièce donnée, le modèle annonce une probabilité $p$ de rebut. On la suppose juste. Un cas manqué coûte $M$, une fausse alerte coûte $F$.

**Rappel.** Le cours [probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) étudie la probabilité d'un événement quand on connaît une information. Ici, $p$ est la probabilité « rebut, sachant les mesures ». L'espérance d'un coût est la somme des coûts, chacun multiplié par sa probabilité.

1. Démontrez à partir de quelle probabilité il faut alerter.
2. Calculez ce seuil avec $M = 500$ € et $F = 10$ €.
3. Que vaut-il si les deux erreurs coûtent le même prix ?
4. Le modèle annonce 2 %, mais se trompe : la vérité est 0,5 %. Que se passe-t-il ?

**Solution**

1. **On compare les coûts espérés des deux décisions.**

::: demonstration

**Données.** La probabilité $p$ de rebut, les coûts $M > 0$ et $F > 0$. Une bonne décision ne coûte rien.

**On cherche.** Les valeurs de $p$ pour lesquelles alerter coûte moins cher en moyenne.

**Raisonnement.** Démonstration directe : on écrit l'espérance du coût de chaque décision, puis on les compare.

:::: calcul Comparer deux espérances
- [3] Alerter ne coûte que si la pièce est bonne : l'espérance vaut $(1 - p)\,F$.
- [3] Se taire ne coûte que si la pièce est mauvaise : l'espérance vaut $p\,M$.
- [4] On alerte si $(1 - p)\,F < p\,M$, donc si $F < p\,(M + F)$. Le nombre $M + F$ est positif : on peut diviser.
- [1] On alerte quand :

  $$p > \frac{F}{F + M}$$

::::

**Conclusion.** Le seuil est un nombre sans unité, entre 0 et 1. Il ne dépend que du **rapport** des deux coûts.

:::

2. **1,96 %.** $10/510$. On retrouve le bon seuil de l'exercice 6.

3. **0,5.** Voilà d'où vient le réglage par défaut. Il suppose que les deux erreurs se valent, ce qui est rare.

4. **On alerte trop souvent.** Le seuil idéal suppose des probabilités justes. On le vérifie : parmi toutes les pièces annoncées à 2 %, deux sur cent doivent être mauvaises. Sinon, on corrige l'échelle : on **calibre** le modèle.

```python run
import random

random.seed(2)
MISSED, FALSE_ALERT = 500, 10


def average_cost(threshold, parts):
    total = 0
    for p, bad in parts:
        alert = p > threshold
        if bad and not alert:
            total += MISSED
        elif alert and not bad:
            total += FALSE_ALERT
    return total / len(parts)


parts = []
for _ in range(100000):
    p = random.random() ** 6
    parts.append((p, random.random() < p))

best = FALSE_ALERT / (FALSE_ALERT + MISSED)
print(f"seuil calculé : {100 * best:.2f} %".replace(".", ","))
for threshold in (0.002, 0.01, best, 0.05, 0.2, 0.5):
    cost = average_cost(threshold, parts)
    print(f"seuil {100 * threshold:5.2f} % :"
          f" {cost:.2f} € par pièce".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Une probabilité, et deux prix.
- **Méthode.** On compare $(1 - p)\,F$ et $p\,M$, avec $F = 10$ et $M = 500$.
- **Résultat.** $p > 10/510 \approx 0{,}0196$.
- **Interprétation.** Le modèle estime, et l'entreprise décide. Le seuil appartient au métier, pas au programme.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi cacher une partie des exemples ?
2. Que dit la précision d'un détecteur ?
3. Un modèle a 100 % sur les exemples connus et 70 % ailleurs. Que lui arrive-t-il ?
4. Quand choisir un seuil d'alerte très bas ?
5. Un modèle dépend de données fausses. Quel cours apprend à les repérer ?

**Solution**

1. **Pour savoir s'il a compris ou récité.** À revoir : [Réviser, ou apprendre par cœur](#reviser-ou-apprendre-par-coeur).
2. **La part des alertes qui sont vraies.** À revoir : [La matrice de confusion](#la-matrice-de-confusion).
3. **Il a appris par cœur.** À revoir : [Exemple travaillé](#exemple-travaille).
4. **Quand un cas manqué coûte bien plus qu'une fausse alerte.** À revoir : [Exercice 6](#exercice-6-bouger-le-curseur).
5. **Qualité des données et vie privée.** À revoir : [qualité des données](../bases-de-donnees/qualite-donnees-vie-privee.md).

## L'essentiel

- Le modèle tire une règle de nombreux exemples.
- Il se juge sur des cas qu'il n'a jamais vus.
- Le taux de bonnes réponses trompe quand les problèmes sont rares.
- On compare toujours à un modèle paresseux.
- Le seuil dépend du prix des erreurs.
- Trois formules :
  - $\boldsymbol{\text{rappel} = \dfrac{VP}{VP + FN}}$ pour les problèmes trouvés
  - $\boldsymbol{\text{précision} = \dfrac{VP}{VP + FP}}$ pour la confiance dans une alerte
  - $\boldsymbol{p > \dfrac{F}{F + M}}$ pour décider d'alerter
- Image mentale : l'élève qui récite les corrigés.

# Récapitulatif / antisèche

| Étape | Ce que je fais | Signe d'alarme |
|---|---|---|
| Question | catégorie, nombre, ou simple calcul ? | la règle est déjà connue |
| Données | couper avant de regarder | la même pièce dans deux paquets |
| Entraînement | commencer simple | 100 % de réussite |
| Validation | comparer les réglages | un écart plus petit que la dispersion |
| Seuil | utiliser les coûts | 0,5 choisi sans réfléchir |
| Test | une seule fois | on y revient « juste pour voir » |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Admin.08.
- [scikit-learn, évaluer un modèle](https://scikit-learn.org/stable/modules/model_evaluation.html) et [validation croisée](https://scikit-learn.org/stable/modules/cross_validation.html) : la documentation officielle, en anglais.
- [Université Stanford, cours CS229, *Machine Learning*](https://cs229.stanford.edu/) : les démonstrations complètes, en anglais.
- [Commission nationale de l'informatique et des libertés (CNIL), intelligence artificielle](https://www.cnil.fr/fr/intelligence-artificielle) : les règles quand les exemples parlent de personnes.

## Vidéos et liens

- [Vidéos : apprentissage supervisé et matrice de confusion (YouTube)](https://www.youtube.com/results?search_query=machine+learning+supervise+matrice+de+confusion+surapprentissage+francais)
- [Maintenance prévisionnelle](../../conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md) : prévoir une panne, et compter les fausses alarmes.
