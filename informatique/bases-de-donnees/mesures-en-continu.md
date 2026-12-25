---
id: Timmy-INF-BDD-FLUX-001
titre: Mesures en continu, ranger, résumer et alerter
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, série temporelle, capteur, flux, fenêtre glissante, alerte, lissage]
metiers: [Bases de données, Maintenance]
ordre: 5
resume: Un capteur envoie une mesure chaque seconde. Au bout d'un an, la base est pleine et l'alerte sonne trois fois par nuit pour rien. Personne ne l'écoute plus. Ce cours montre comment ranger des millions de mesures sans saturer le disque, les résumer sans mentir, et régler une alarme qui sonne au bon moment.
---

> **Fil rouge Bases de données** · **Vient de** : [entrepôt de données](entrepot-de-donnees.md), [choisir une base NoSQL](choisir-base-nosql.md) · **Sert à** : [recherche par le sens](recherche-par-le-sens.md), [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 3, « AC34.01 : Capturer et stocker des ensembles volumineux et complexes de données hétérogènes »

**À la fin de ce cours, vous saurez :**

- choisir une fenêtre de temps pour un calcul (exercice 1) ;
- estimer un volume et fixer une durée de conservation (exercice 2) ;
- résumer des mesures sans perdre l'essentiel (exercice 3) ;
- traiter les mesures en retard ou reçues deux fois (exercices 4 et 6) ;
- comprendre une écriture rapide, et régler une alerte (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des données qui arrivent sans cesse

Une **série temporelle** est une suite de mesures datées : une température, une vibration, un nombre de visites. Elle a trois habitudes.

- On ajoute toujours à la fin. On corrige très rarement.
- On lit par période : la dernière heure, la semaine passée.
- L'intérêt du détail baisse avec le temps. La seconde exacte compte aujourd'hui, et plus du tout dans deux ans.

::: facile
Une mesure a une date et une valeur.
Les mesures arrivent les unes après les autres.
Le détail compte surtout pour les mesures récentes.
:::

## Calculer pendant que cela arrive

Un [entrepôt](entrepot-de-donnees.md) calcule la nuit, sur des données finies. Une alarme ne peut pas attendre la nuit. Elle calcule **au fil de l'eau**, sur une partie du temps appelée **fenêtre**.

![Les mêmes mesures découpées en fenêtres fixes, en fenêtres glissantes qui se recouvrent, puis en sessions séparées par des silences](img/flx-fenetres.svg)

**Sur le schéma.**

- **Fenêtres fixes.** Elles se suivent. Chaque mesure compte une fois. Exemple : le total de chaque minute.
- **Fenêtres glissantes.** Elles se recouvrent. Exemple : la moyenne des cinq dernières minutes, chaque minute.
- **Sessions.** Un silence assez long ferme la fenêtre. Exemple : la visite d'un client sur un site.
- **Interprétation.** La forme de la fenêtre dépend de la question, et non du capteur.

::: facile
On regarde un morceau de temps à la fois.
Ce morceau s'appelle une fenêtre.
Elle peut être fixe, glissante, ou suivre l'activité.
:::

## Une alerte doit être crue

Une alarme qui sonne pour rien finit coupée. Une alarme trop prudente sonne après la panne. Tout réglage cherche un équilibre entre ces deux défauts. On le choisit avec les personnes qui se lèveront la nuit.

::: facile
Une alarme trop sensible sonne pour rien.
Une alarme trop lente sonne trop tard.
On cherche le bon réglage entre les 2.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| série temporelle | mesures datées d'une même source | la température du four 3 |
| fenêtre | période utilisée pour un calcul | cinq minutes |
| résumé | quelques nombres par période | nombre, somme, minimum, maximum |
| conservation | durée pendant laquelle on garde une donnée | 30 jours de détail |
| retard | temps entre la mesure et son arrivée | 7 s |
| idempotent | qui donne le même résultat si on recommence | remplacer, au lieu d'ajouter |

::: facile
Résumé : peu de nombres pour beaucoup de mesures.
Conservation : le temps pendant lequel on garde.
Retard : la mesure arrive après la bataille.
:::

# Les règles et les outils

## Ranger par temps

On découpe la table par période. Chaque jour ou chaque mois devient une petite table, comme dans [répartir une base](repartir-une-base.md). Une requête sur la dernière heure n'ouvre qu'un morceau. Effacer un vieux mois consiste à supprimer un morceau.

Des outils spécialisés automatisent ce découpage. TimescaleDB, par exemple, l'ajoute à PostgreSQL. On garde ainsi le langage SQL et les jointures avec les machines.

## Écrire à la suite

Un [arbre B](index-requetes-rapides.md) cherche la bonne page à chaque ajout. Quand les clés arrivent dans le désordre, chaque ajout touche une page différente. Certaines bases, dont Cassandra, utilisent une autre idée : l'**arbre LSM** (*log-structured merge-tree*, arbre à fusion de journaux).

![Les mesures entrent en mémoire ; pleine, elle est vidée dans un fichier trié ; les fichiers sont fusionnés plus tard](img/flx-ecriture.svg)

**Sur le schéma.**

- **Mémoire.** Les mesures y sont triées. Un journal les protège d'une panne.
- **Fichiers.** La mémoire pleine s'écrit d'un trait, sans chercher de place.
- **Fusion.** Un travail de fond réunit les fichiers et retire les anciennes versions.
- **Interprétation.** On écrit vite. En échange, une lecture peut devoir ouvrir plusieurs fichiers.

## Résumer sans mentir

Pour chaque heure, on garde quatre nombres : le **nombre** de mesures, la **somme**, le **minimum** et le **maximum**. La moyenne s'en déduit. Le maximum conserve la pointe qu'une moyenne effacerait.

```sql
SELECT capteur_id,
       date_trunc('hour', instant) AS heure,
       count(*)    AS nombre,
       sum(valeur) AS somme,
       min(valeur) AS mini,
       max(valeur) AS maxi
FROM mesure
GROUP BY capteur_id, date_trunc('hour', instant);
```

## Calculer une moyenne sans tout garder

Un programme qui suit 10 000 capteurs ne peut pas relire toutes les mesures à chaque nouvelle valeur. Il corrige la moyenne précédente. Avec $m_{n-1}$ la moyenne de $n - 1$ mesures, et $x_n$ la nouvelle :

$$m_n = m_{n-1} + \frac{x_n - m_{n-1}}{n}$$

Deux nombres suffisent en mémoire : la moyenne et le compteur.

::: demonstration La moyenne corrigée à chaque mesure

**Données.** Des mesures $x_1, x_2, \dots, x_n$, avec $n \geq 2$. On connaît leur nombre et la moyenne $m_{n-1}$ des $n - 1$ premières.

**On cherche.** La moyenne $m_n$ des $n$ mesures, sans relire les anciennes.

**Raisonnement.** Démonstration directe : on retrouve l'ancienne somme à partir de l'ancienne moyenne.

:::: calcul Retrouver la somme
- [3] Une somme est une moyenne multipliée par un nombre : $x_1 + \dots + x_{n-1} = (n - 1)\,m_{n-1}$.
- [4] On ajoute la nouvelle mesure : $n\,m_n = (n - 1)\,m_{n-1} + x_n$.
- [4] On développe : $n\,m_n = n\,m_{n-1} - m_{n-1} + x_n$.
- [1] On divise par $n$ :

  $$m_n = m_{n-1} + \frac{x_n - m_{n-1}}{n}$$

::::

**Conclusion.** La nouvelle moyenne est l'ancienne, corrigée d'une part $1/n$ de l'écart. Elle a l'unité des mesures.

**Source.** [Richard Sutton et Andrew Barto, *Reinforcement Learning: An Introduction*, copie de l'université Stanford, partie « Incremental Implementation »](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf).

:::

## Lisser

Pour suivre une valeur qui change, on remplace $1/n$ par un nombre fixe $\alpha$, entre 0 et 1 :

$$y_n = y_{n-1} + \alpha\,(x_n - y_{n-1})$$

C'est le **lissage exponentiel**. Un petit $\alpha$ calme beaucoup et réagit lentement. Un grand $\alpha$ réagit vite et laisse passer le bruit.

## Transporter les mesures

Entre les capteurs et la base, on place souvent un **journal de messages**, comme Apache Kafka. Il garde les messages quelques jours, dans l'ordre d'arrivée de chaque file. Chaque programme lit à son rythme et note où il en est. Si la base s'arrête une heure, rien n'est perdu : elle reprend à sa place.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Choisir une base NoSQL<br/>(BAC+3)"] --> B["Entrepôt de données<br/>(BAC+3)"]
    B --> C["Mesures en continu<br/>(BAC+3)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

L'[entrepôt](entrepot-de-donnees.md) répond à « que s'est-il passé ? ». Les mesures en continu répondent à « que se passe-t-il ? ». Le [graphe de connaissance](graphes-de-connaissance.md) ajoute « à quoi cette mesure est-elle reliée ? ».

# Exemple travaillé

**Faut-il réveiller l'équipe ?** Un palier de machine ne doit pas dépasser 80 °C. On relève sa température chaque minute.

| Minute | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Température (°C) | 76 | 77 | 88 | 76 | 75 | 79 | 82 | 84 | 86 | 88 |

**Étape 1, l'alerte simple.** On sonne dès qu'une mesure dépasse 80. L'alarme sonne à la minute 3, pour une valeur isolée. La mesure suivante est normale. C'est une fausse alerte.

**Étape 2, la moyenne sur cinq minutes.** À la minute 5 :

$$\frac{76 + 77 + 88 + 76 + 75}{5} = \frac{392}{5} = 78{,}4$$

La moyenne reste sous 80 : la pointe est absorbée.

**Étape 3, la suite.** On obtient 79,0 à la minute 6, puis 80,0, 79,2, **81,2** et 83,8. L'alarme sonne à la minute 9.

![La mesure dépasse 80 à la minute 3 puis dès la minute 7 ; la moyenne sur 5 minutes dépasse 80 à la minute 9](img/flx-alerte.svg)

**Sur le graphe.**

- **Points bleus.** La pointe de la minute 3, puis la vraie montée dès la minute 7.
- **Courbe orange.** La moyenne monte plus tard, et sans fausse alerte.
- **Interprétation.** On échange deux minutes d'attente contre une nuit tranquille. Si deux minutes suffisent à casser le palier, ce réglage est mauvais.

**Étape 4, une autre règle.** « Trois mesures de suite au-dessus de 80 » sonne aussi à la minute 9. Elle est plus facile à expliquer, et une pointe énorme ne la trompe pas.

```python run
from collections import deque

READINGS = [76, 77, 88, 76, 75, 79, 82, 84, 86, 88]
LIMIT = 80


def first_alarm(is_alarm, size):
    """First minute at which the last readings raise the alarm."""
    window = deque(maxlen=size)
    for minute, value in enumerate(READINGS, start=1):
        window.append(value)
        if len(window) == size and is_alarm(window):
            return minute
    return None


print("une mesure :", first_alarm(lambda w: w[0] > LIMIT, 1))
print("moyenne sur 5 :", first_alarm(lambda w: sum(w) / 5 > LIMIT, 5))
print("3 de suite :", first_alarm(lambda w: min(w) > LIMIT, 3))

mean = 0.0
for count, value in enumerate(READINGS, start=1):
    mean += (value - mean) / count
exact = sum(READINGS) / len(READINGS)
print("moyenne corrigée et directe :",
      f"{mean:.2f}".replace(".", ","), "et",
      f"{exact:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : tout garder pour toujours. **Copie fautive :** « Le disque ne coûte rien. » **Diagnostic :** les sauvegardes, les lectures et les mises à jour ralentissent aussi. **Correction :** le détail quelques semaines, les résumés plusieurs années.

> **Piège n°2** : ne garder que la moyenne. **Copie fautive :** « 60 °C de moyenne sur l'heure, tout va bien. » **Diagnostic :** le four a pu monter à 95 °C pendant une minute. **Correction :** garder aussi le minimum et le maximum.

> **Piège n°3** : dater à l'arrivée. **Copie fautive :** « J'utilise l'heure du serveur, c'est plus simple. » **Diagnostic :** après une coupure, mille mesures semblent prises à la même seconde. **Correction :** l'heure de la mesure, posée par le capteur, et l'heure d'arrivée à part.

> **Piège n°4** : oublier les fuseaux et l'heure d'été. **Copie fautive :** « La journée du 25 octobre 2026 a 24 heures. » **Diagnostic :** elle en a 25 en France, et 2 h 30 existe deux fois. **Correction :** enregistrer en temps universel (UTC), convertir à l'affichage.

> **Piège n°5** : prendre le silence pour une bonne nouvelle. **Copie fautive :** « Aucune alerte cette nuit. » **Diagnostic :** le capteur était débranché. **Correction :** une alerte quand les mesures cessent d'arriver.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle fenêtre ?

**Difficulté : 1/5**

**Énoncé.** Choisissez une fenêtre fixe, glissante ou une session.

1. Le nombre de pièces produites par heure, pour un tableau.
2. Une alerte si la moyenne des dix dernières minutes dépasse un seuil.
3. La durée d'une visite sur un site web.
4. La consommation électrique de chaque jour, pour une facture.

**Solution**

1. **Fixe.** Chaque pièce doit compter une seule fois.
2. **Glissante.** On recalcule sans attendre la fin d'une période.
3. **Session.** La visite finit après, par exemple, 30 minutes de silence.
4. **Fixe.** Les jours se suivent et s'additionnent.

## Exercice 2 — Le disque dans un an

**Difficulté : 2/5**

**Énoncé.** Deux cents capteurs envoient une mesure par seconde. Une mesure occupe 16 octets. Un résumé par minute occupe 32 octets.

1. Quel volume de détail en un an ?
2. Quel volume de résumés en un an ?
3. On garde 30 jours de détail et 5 ans de résumés. Quel volume total ?

**Solution**

:::: calcul Volumes
- [3] Volume = capteurs × mesures × taille.
- [2] Détail sur un an : $200 \times 31\,536\,000 \times 16 \approx 1{,}01 \times 10^{11}$ octets, soit 101 Go.
- [2] Résumés sur un an : $200 \times 525\,600 \times 32 \approx 3{,}36 \times 10^9$ octets, soit 3,4 Go.
- [4] Détail sur 30 jours : $101 \times 30/365 \approx 8{,}3$ Go. Résumés sur 5 ans : $5 \times 3{,}36 = 16{,}8$ Go.
- [1] Au total :

  $$8{,}3 + 16{,}8 \approx 25 \text{ Go}$$

::::

Sans cette règle, cinq ans de détail occuperaient plus de 500 Go. Les index et les copies s'ajoutent dans les deux cas.

## Exercice 3 — De la minute à l'heure

**Difficulté : 3/5**

**Énoncé.** À cause d'une coupure, deux minutes ont des effectifs différents.

| Minute | Nombre | Somme | Mini | Maxi |
|---|---|---|---|---|
| 8 h 00 | 60 | 4 200 | 68 | 72 |
| 8 h 01 | 20 | 1 800 | 85 | 95 |

1. Calculez la moyenne de chaque minute.
2. Calculez la moyenne des deux minutes réunies.
3. Que donnerait la moyenne des deux moyennes ?
4. Peut-on retrouver la médiane à partir de ces résumés ?

**Solution**

1. **70 et 90**, car $4\,200/60 = 70$ et $1\,800/20 = 90$.
2. **75**, car $(4\,200 + 1\,800)/(60 + 20) = 6\,000/80 = 75$. Le minimum est 68, le maximum 95.
3. **80**, une valeur fausse. La minute incomplète pèserait autant que l'autre. C'est la moyenne pondérée de l'[entrepôt de données](entrepot-de-donnees.md).
4. **Non.** La médiane demande l'ordre des valeurs. Si on en a besoin, on garde aussi un comptage par tranche, par exemple tous les 5 °C.

## Exercice 4 — La mesure en retard

**Difficulté : 3/5**

**Énoncé.** On compte les mesures de la première minute. Trois mesures sont prises à 10 s, 30 s et 55 s. Elles arrivent à 12 s, 33 s et 67 s.

1. Combien en compte-t-on si l'on utilise l'heure d'arrivée ?
2. Combien si l'on utilise l'heure de la mesure, et que l'on ferme la fenêtre à 60 s ?
3. On attend 10 s avant de fermer. Que change-t-on ?
4. Une mesure arrive deux heures plus tard. Que faire ?

**Solution**

1. **Deux.** La troisième tombe dans la minute suivante, où elle fausse aussi le compte.

![Les mesures A et B arrivent dans la minute ; la mesure C, prise à 55 s, arrive à 67 s](img/flx-ex-retard.svg)

**Sur le schéma.**

- **Flèches vertes.** Un petit retard sans conséquence.
- **Flèche rouge.** C franchit la fin de la minute.
- **Interprétation.** L'heure de la mesure dit à quelle minute elle appartient. L'heure d'arrivée dit quand on peut la compter.

2. **Deux.** C appartient bien à la fenêtre, mais celle-ci est déjà fermée.
3. **On en compte trois.** Le résultat est juste et paraît 10 s plus tard.
4. **Corriger le résumé de cette minute**, sans rejouer l'alarme. Une règle écrite fixe la limite : au-delà d'un jour, par exemple, la mesure va dans une table à part.

## Exercice 5 — Écrire dix fois moins

**Difficulté : 4/5**

**Énoncé.** Une base reçoit 5 000 lignes par seconde, de 100 octets. Dans un arbre B, on suppose que chaque ligne arrive au hasard et fait réécrire une page de 8 000 octets. Dans un arbre LSM, on suppose que chaque ligne est écrite une fois, puis réécrite neuf fois par les fusions.

1. Quel débit utile arrive chaque seconde ?
2. Quel débit écrit chaque méthode ?
3. Pourquoi l'arbre B s'en sort-il mieux si les lignes arrivent dans l'ordre du temps ?
4. Une lecture cherche une clé absente. Que coûte-t-elle dans l'arbre LSM, et comment l'éviter ?

**Solution**

1. **Un demi-mégaoctet par seconde**, car $5\,000 \times 100 = 500\,000$ octets.
2. **Arbre B : 40 Mo/s**, car $5\,000 \times 8\,000 = 4 \times 10^7$. **Arbre LSM : 5 Mo/s**, car $500\,000 \times 10 = 5 \times 10^6$. C'est huit fois moins, dans ce cas défavorable à l'arbre B.
3. **Les lignes voisines vont dans la même page.** Une page reçoit 80 lignes avant d'être écrite, au lieu d'une. Une table datée est donc un bon cas pour PostgreSQL.
4. **Elle ouvre tous les fichiers pour rien.** On garde en mémoire un petit résumé par fichier, le **filtre de Bloom**. Il répond « absent, c'est sûr » ou « peut-être présent ». On n'ouvre que les fichiers « peut-être ».

## Exercice 6 — Le message reçu deux fois

**Difficulté : 4/5**

**Énoncé.** Un compteur envoie « 5 pièces produites ». Le réseau hésite, et le message arrive deux fois.

1. Que donne `total = total + 5` ?
2. Proposez un message qui rend la répétition sans danger.
3. Proposez une solution qui garde « 5 pièces ».
4. Le programme note sa position dans la file **avant** d'enregistrer. Il tombe entre les deux. Que se passe-t-il ? Et s'il la note **après** ?

**Solution**

1. **Dix pièces**, au lieu de 5.
2. **Envoyer l'état, et non l'ajout :** « compteur à 1 205 à 8 h 01 ». Recevoir deux fois la même valeur ne change rien.
3. **Un numéro unique par message.** Une contrainte refuse le doublon :

```sql
INSERT INTO production (message_id, machine_id, pieces)
VALUES (90417, 12, 5)
ON CONFLICT (message_id) DO NOTHING;
```

4. **Avant :** le message est perdu. **Après :** il est traité une seconde fois au redémarrage. On choisit « après », avec un traitement **idempotent**. Mieux encore, on enregistre la position et la donnée dans la même [transaction](transactions-acces-simultanes.md).

```python run
MESSAGES = [(90417, 5), (90418, 3), (90417, 5)]     # one is repeated


def add_everything(messages):
    return sum(pieces for _, pieces in messages)


def add_once(messages):
    seen, total = set(), 0
    for number, pieces in messages:
        if number not in seen:
            seen.add(number)
            total += pieces
    return total


print("sans contrôle :", add_everything(MESSAGES), "pièces")
print("avec un numéro unique :", add_once(MESSAGES), "pièces")
```

## Exercice 7 — Régler le lissage (exercice pivot : suites géométriques)

**Difficulté : 5/5**

**Énoncé.** Une température est stable à $y_0 = 75$ °C. À partir de la mesure 1, elle passe à $c = 90$ °C et y reste. On suit la valeur lissée $y_n = y_{n-1} + \alpha\,(c - y_{n-1})$. L'alarme sonne au-dessus de 82 °C.

**Rappel.** Le cours [suites arithmétiques et géométriques](../../mathematiques/fil-1-linearite/suites-limites.md) étudie les suites multipliées à chaque étape par le même nombre.

1. Démontrez l'expression de $y_n$ en fonction de $n$.
2. Avec $\alpha = 0{,}2$, à quelle mesure l'alarme sonne-t-elle ?
3. Autre situation : la température reste à 75 °C, avec une seule mesure fausse à 95 °C. L'alarme sonne-t-elle pour $\alpha = 0{,}2$ ? Et pour $\alpha = 0{,}5$ ?
4. Remplissez un tableau pour $\alpha = 0{,}1$, $0{,}2$ et $0{,}5$. Lequel choisir ?

**Solution**

::: demonstration

**Données.** $y_0$ connu, $0 < \alpha < 1$, et $y_n = y_{n-1} + \alpha\,(c - y_{n-1})$ avec $c$ constant.

**On cherche.** L'expression de $y_n$ en fonction de $n$.

**Raisonnement.** Démonstration directe : on suit l'écart $e_n = c - y_n$ entre la vraie valeur et la valeur lissée.

:::: calcul Suivre l'écart
- [3] On remplace $y_n$ dans l'écart : $e_n = c - y_{n-1} - \alpha\,(c - y_{n-1})$.
- [4] On reconnaît $e_{n-1}$ deux fois : $e_n = e_{n-1} - \alpha\,e_{n-1} = (1 - \alpha)\,e_{n-1}$.
- [4] L'écart est une suite géométrique de raison $1 - \alpha$, donc $e_n = (1 - \alpha)^n\,e_0$.
- [4] On revient à la valeur lissée avec $y_n = c - e_n$ et $e_0 = c - y_0$.
- [1] On obtient :

  $$y_n = c - (c - y_0)(1 - \alpha)^n$$

::::

**Conclusion.** La valeur lissée rejoint $c$ (en °C), et l'écart est multiplié par $1 - \alpha$ à chaque mesure.

:::

:::: calcul Mesure de l'alarme pour $\alpha = 0{,}2$
- [3] On cherche $n$ tel que $90 - 15 \times 0{,}8^n > 82$.
- [4] On isole la puissance : $0{,}8^n < \dfrac{8}{15} \approx 0{,}533$.
- [4] On prend le logarithme. Comme $\ln 0{,}8$ est négatif, l'ordre s'inverse : $n > \dfrac{\ln 0{,}533}{\ln 0{,}8} \approx 2{,}8$.
- [1] Le premier entier convenable est :

  $$n = 3$$

::::

La valeur lissée vaut alors $90 - 15 \times 0{,}512 = 82{,}3$ °C.

3. **Une mesure fausse ajoute $\alpha \times 20$.** Pour $\alpha = 0{,}2$ : $75 + 4 = 79$ °C, l'alarme se tait. Pour $\alpha = 0{,}5$ : $75 + 10 = 85$ °C, elle sonne pour rien.

4. **Le tableau :**

| $\alpha$ | Alarme après un vrai saut | Une pointe de 20 °C fait sonner ? |
|---|---|---|
| 0,1 | mesure 6 | non (77 °C) |
| 0,2 | mesure 3 | non (79 °C) |
| 0,5 | mesure 1 | oui (85 °C) |

**On choisit 0,2.** Il réagit deux fois plus vite que 0,1 et ignore encore la pointe.

![Réponse au saut : la valeur lissée dépasse 82 après 1 mesure pour 0,5, après 3 pour 0,2 et après 6 pour 0,1](img/flx-ex-lissage.svg)

**Sur le graphe.**

- **Courbe bleue.** Rapide, et sensible aux pointes.
- **Courbe orange.** Calme, et en retard.
- **Points.** Le moment où chaque réglage sonne.
- **Interprétation.** Un même nombre règle la vitesse et la prudence. On ne peut pas améliorer les deux à la fois.

```python run
BEFORE, AFTER, LIMIT, SPIKE = 75.0, 90.0, 82.0, 95.0


def readings_before_alarm(alpha):
    smoothed, count = BEFORE, 0
    while smoothed <= LIMIT:
        smoothed += alpha * (AFTER - smoothed)
        count += 1
    formula = AFTER - (AFTER - BEFORE) * (1 - alpha) ** count
    assert abs(smoothed - formula) < 1e-9
    return count, smoothed


for alpha in (0.1, 0.2, 0.5):
    count, value = readings_before_alarm(alpha)
    after_spike = BEFORE + alpha * (SPIKE - BEFORE)
    verdict = "sonne pour rien" if after_spike > LIMIT else "se tait"
    print(f"alpha = {alpha} : alarme à la mesure {count}".replace(".", ","),
          f"({value:.1f} °C), pointe :".replace(".", ","), verdict)
```

**Ce que cela représente.**

- **Données.** Un saut de 75 à 90 °C, un seuil de 82 °C et un réglage $\alpha$.
- **Méthode.** On calcule $y_n = c - (c - y_0)(1 - \alpha)^n$, puis on cherche le premier dépassement.
- **Résultat.** Pour $\alpha = 0{,}2$, l'alarme sonne à $n = 3$.
- **Interprétation.** On teste un réglage sur d'anciennes pannes et sur d'anciennes fausses alertes, avant de le mettre en service.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quels quatre nombres garder pour résumer une heure ?
2. Quelle différence entre une fenêtre fixe et une fenêtre glissante ?
3. Une moyenne de 9 mesures vaut 20. La dixième vaut 30. Quelle est la nouvelle moyenne ?
4. Pourquoi noter l'heure de la mesure et l'heure d'arrivée ?
5. Quelle clé de partition convient à des capteurs, et quel cours l'explique ?

**Solution**

1. **Nombre, somme, minimum, maximum.** À revoir : [Résumer sans mentir](#resumer-sans-mentir).
2. **Les fixes se suivent, les glissantes se recouvrent.** À revoir : [Calculer pendant que cela arrive](#calculer-pendant-que-cela-arrive).
3. **Vingt et un**, car $20 + (30 - 20)/10 = 21$. À revoir : [Calculer une moyenne sans tout garder](#calculer-une-moyenne-sans-tout-garder).
4. **La première dit à quelle période appartient la mesure, la seconde mesure le retard.** À revoir : l'exercice 4.
5. **Le capteur et le jour ensemble.** À revoir : [choisir une base NoSQL](choisir-base-nosql.md).

## L'essentiel

- On ajoute à la fin, on lit par période, on efface par morceaux.
- Le détail vit quelques semaines, les résumés quelques années.
- Une moyenne seule cache les pointes : on garde aussi les extrêmes.
- On date à la mesure, en temps universel.
- Un message peut arriver deux fois : le traitement doit le supporter.
- Une alerte se règle avec d'anciennes pannes et d'anciennes fausses alertes.
- Deux formules sans tout garder en mémoire :
  - $\boldsymbol{m_n = m_{n-1} + \dfrac{x_n - m_{n-1}}{n}}$ pour une moyenne
  - $\boldsymbol{y_n = y_{n-1} + \alpha\,(x_n - y_{n-1})}$ pour un lissage
- Image mentale : le carnet de bord. On écrit à la suite, puis on garde un résumé par jour.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Lire vite la dernière heure | table découpée par période | Ranger par temps |
| Écrire beaucoup, dans le désordre | arbre LSM | Écrire à la suite |
| Garder longtemps à bas prix | résumés par minute ou par heure | Résumer sans mentir |
| Éviter une fausse alerte | fenêtre glissante, ou plusieurs mesures de suite | Exemple travaillé |
| Compter une mesure en retard | attendre un peu avant de fermer | Exercice 4 |
| Supporter un doublon | numéro unique, ou envoi de l'état | Exercice 6 |
| Suivre une moyenne | $m_n = m_{n-1} + (x_n - m_{n-1})/n$ | Calculer une moyenne |
| Régler la vitesse d'une alerte | $y_n = c - (c - y_0)(1 - \alpha)^n$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Richard Sutton et Andrew Barto, *Reinforcement Learning: An Introduction*, copie de l'université Stanford](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf) : moyenne corrigée à chaque mesure.
- [NIST, *Engineering Statistics Handbook* : cartes de contrôle lissées](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm) : lissage exponentiel et seuils.
- [Patrick O'Neil et ses coauteurs, *The Log-Structured Merge-Tree*, université du Massachusetts, 1996](https://www.cs.umb.edu/~poneil/lsmtree.pdf)
- [Documentation d'Apache Flink : le temps dans un flux](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/) : heure de la mesure, retards et fenêtres.
- [Documentation d'Apache Kafka](https://kafka.apache.org/documentation/) : files, positions et répétitions.
- [Documentation de TimescaleDB : les tables découpées par temps](https://docs.timescale.com/use-timescale/latest/hypertables/)
- [Documentation de PostgreSQL : les fonctions de date](https://www.postgresql.org/docs/current/functions-datetime.html) : `date_trunc` et `date_bin`.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Vidéos : séries temporelles et fenêtres glissantes (YouTube)](https://www.youtube.com/results?search_query=series+temporelles+base+de+donnees+fenetre+glissante)
