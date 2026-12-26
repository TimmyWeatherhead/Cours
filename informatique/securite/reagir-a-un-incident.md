---
id: Timmy-INF-SEC-INCI-001
titre: Réagir à un incident de sécurité, de l'alerte au retour à la normale
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, cybersécurité, incident, journaux, rançongiciel, sauvegarde, détection]
metiers: [Applications métier, Bases de données, Maintenance]
ordre: 1
resume: Il est 3 h 07. Quatre cents fichiers par minute changent de nom sur le serveur. Que faire, dans quel ordre, et qui appeler ? Ce cours montre comment repérer une attaque dans un million de lignes, pourquoi il faut isoler avant de nettoyer, comment choisir une sauvegarde saine, et ce que l'on gagne à réagir deux fois plus vite.
---

> **Fil rouge Sécurité** · **Vient de** : [observabilité et fiabilité](../architecture/observabilite-fiabilite.md), [sauvegarder et dimensionner](../bases-de-donnees/sauvegarder-dimensionner.md), [authentification](../architecture/authentification-oauth-jwt.md) · **Sert à** : [cybersécurité d'une machine connectée](../../conception-industrielle/fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Deploi.09 « Cybersecurité » : « Risques et attaques », « Techniques de protection (par ex. : cloisonnement, filtrage, configuration pare-feu...) » ; apprentissage critique AC33.03

**À la fin de ce cours, vous saurez :**

- choisir ce qu'il faut noter dans un journal (exercice 1) ;
- lire une suite d'événements suspects (exercice 2) ;
- mettre les gestes dans le bon ordre et prévenir les bonnes personnes (exercices 3 et 4) ;
- choisir une sauvegarde saine (exercice 5) ;
- calculer la valeur d'une alerte, puis celle du temps gagné (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** En cas d'attaque réelle, appelez votre responsable de la sécurité, et suivez les [fiches réflexes du CERT-FR](https://www.cert.ssi.gouv.fr/), le centre français de réponse aux attaques. Ce cours prépare, il ne remplace pas leur aide.

# Ce que la notion représente

## Un feu dans l'immeuble

Un détecteur de fumée sonne. On ferme les portes coupe-feu. On appelle les pompiers. On éteint. On vérifie qu'il ne reste pas de braises. Et l'on installe un détecteur à l'étage où il n'y en avait pas.

Une attaque informatique suit le même déroulé. Un point surprend souvent : on **ferme les portes avant d'éteindre**. Tant que le feu se propage, nettoyer une seule pièce ne sert à rien.

::: facile
On détecte.
On ferme les portes.
On éteint.
On vérifie, puis on améliore.
:::

## Les six temps d'une réponse

![Les six temps d'une réponse à incident, de la préparation à la leçon](img/inci-temps.svg)

**Sur le schéma.**

- **Préparer.** Les numéros, les sauvegardes, les rôles, avant le feu.
- **Détecter.** Une alerte, un appel, un comportement étrange.
- **Contenir.** Isoler, pour arrêter la propagation.
- **Nettoyer.** Fermer la porte d'entrée, et retirer ce que l'attaquant a laissé.
- **Reprendre.** Restaurer, dans un ordre choisi.
- **Apprendre.** Écrire ce qui s'est passé, sans chercher un coupable.
- **Interprétation.** Le premier temps décide de tous les autres. À 3 h du matin, on n'invente rien : on suit une feuille.

::: facile
Préparer, détecter, contenir.
Nettoyer, reprendre, apprendre.
La feuille s'écrit avant le feu.
:::

## Une voix dans la foule

Un serveur écrit des centaines de milliers de lignes par jour. Presque toutes sont normales. Une connexion ratée ne veut rien dire : quelqu'un a mal tapé.

Deux cents échecs, puis une réussite à 2 h 19 depuis un pays inhabituel : là, l'histoire change. On **relie** des lignes qui, séparées, semblaient banales.

::: facile
1 échec : une faute de frappe.
200 échecs, puis une réussite : une attaque.
On relie les lignes entre elles.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Journal | la liste datée de ce qui s'est passé | connexion à 2 h 19 |
| SIEM (gestion des événements de sécurité) | l'outil qui rassemble et relie les journaux | une alerte sur 200 échecs |
| SOC (centre de surveillance) | l'équipe qui lit les alertes | interne, ou un prestataire |
| Rançongiciel | il chiffre les fichiers et réclame de l'argent | fichiers renommés en masse |
| Endiguement | empêcher la propagation | couper le réseau d'un serveur |
| Mode dégradé | travailler sans l'informatique, ou avec peu | bons de commande en papier |

::: facile
Journal : ce qui s'est passé, avec l'heure.
Rançongiciel : il bloque vos fichiers.
Mode dégradé : on travaille autrement.
:::

# Les règles et les outils

## Des journaux utiles

- **Noter** les connexions réussies et ratées, les changements de droits, les créations de comptes, les arrêts d'antivirus, l'accès aux sauvegardes.
- **Mettre toutes les horloges à la même heure.** Sinon, l'histoire se raconte dans le désordre.
- **Copier ailleurs, tout de suite.** Un attaquant efface ses traces sur la machine qu'il tient.
- **Ne jamais écrire** un mot de passe, une carte bancaire ou une clé.

## La première heure

1. **Noter l'heure** et ce que l'on voit. Commencer un journal de bord, sur papier si besoin.
2. **Isoler** la machine du réseau. Si possible, la laisser allumée : sa mémoire contient des preuves. Si le chiffrement continue, on l'éteint.
3. **Bloquer** le compte utilisé, et ses sessions ouvertes.
4. **Protéger les sauvegardes** : les débrancher.
5. **Appeler** la personne qui décide, puis des spécialistes.
6. **Parler par un autre moyen** que la messagerie : l'attaquant la lit peut-être.

## Prévenir et décider

- **Plainte.** Elle se dépose vite, et l'assurance la demande souvent.
- **Données personnelles.** En cas de risque pour les personnes, on notifie la Commission nationale de l'informatique et des libertés (CNIL) dans les **72 heures** après en avoir pris connaissance. Si le risque est élevé, on prévient aussi les personnes.
- **Rançon.** Les autorités recommandent de ne pas payer. Rien ne garantit le retour des fichiers, et l'on finance la prochaine attaque.

## Reprendre dans le bon ordre

On réinstalle à partir d'une source sûre, on change tous les secrets, puis on restaure les données. On commence par l'annuaire des comptes et le réseau, puis ce qui fait vivre l'entreprise. Deux nombres guident ces choix, vus dans [sauvegarder et dimensionner](../bases-de-donnees/sauvegarder-dimensionner.md) : la durée d'arrêt acceptable et la perte de données acceptable.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Observabilité<br/>(BAC+3)"] --> C["Réagir à un incident<br/>(BAC+3)"]
    B["Sauvegarder<br/>(BAC+3)"] --> C
    C --> D["Cybersécurité<br/>d'une machine connectée<br/>(BAC+3)"]
```

# Exemple travaillé

**Une nuit chez un fabricant de volets.** L'entreprise est inventée. Voici son journal.

| Heure | Événement |
|---|---|
| 2 h 11 | premier échec de connexion au compte « prestataire » |
| 2 h 19 | connexion réussie, après 200 échecs |
| 2 h 34 | ouverture du serveur de fichiers |
| 3 h 05 | 400 fichiers par minute changent de nom |
| 3 h 07 | alerte, l'astreinte est réveillée |
| 3 h 20 | serveur isolé, compte bloqué |

**Étape 1, mesurer.** L'attaquant est resté 48 minutes sans être vu. Il a fallu 13 minutes pour contenir.

**Étape 2, compter les dégâts.** De 3 h 05 à 3 h 20 : $15 \times 400 = 6\,000$ fichiers chiffrés.

**Étape 3, décider.** Le serveur de fichiers reste isolé. L'atelier travaille avec les plans déjà imprimés. On débranche les sauvegardes, et on les vérifie sur une machine à part.

**Étape 4, trouver la porte.** Le compte « prestataire » avait un mot de passe seul, sans second facteur. Il servait deux fois par an, et restait ouvert toute l'année.

**Étape 5, reprendre.** Serveur réinstallé, sauvegarde de 22 h restaurée, mots de passe changés. L'atelier repart à 14 h.

**Étape 6, apprendre.** Une alerte sur « 20 échecs puis une réussite » aurait sonné à 2 h 19, avant le moindre fichier perdu. On l'ajoute. On impose le second facteur, et l'on ferme les comptes des prestataires entre deux visites.

```python run
EVENTS = [
    ("02:08", "alice", "ok"), ("02:09", "bob", "fail"),
    ("02:09", "bob", "ok"),
] + [
    (f"02:{11 + i // 25}", "prestataire", "fail")
    for i in range(200)
] + [("02:19", "prestataire", "ok"), ("02:40", "alice", "ok")]


def suspicious(events, limit=20):
    """A success that follows many failures in a row."""
    failures = {}
    for time, account, result in events:
        if result == "fail":
            failures[account] = failures.get(account, 0) + 1
            continue
        count = failures.pop(account, 0)
        if count >= limit:
            yield time, account, count


for time, account, count in suspicious(EVENTS):
    print(f"{time} : {account} entre après {count} échecs")


def minutes(clock):
    hour, minute = clock.split(":")
    return 60 * int(hour) + int(minute)


def lost_files(contained, start="03:05", rate=400):
    return max(0, minutes(contained) - minutes(start)) * rate


print("fichiers perdus, isolé à 03:20 :", lost_files("03:20"))
print("fichiers perdus, isolé à 02:32 :", lost_files("02:32"))
```

# Pièges classiques

> **Piège classique** : nettoyer avant d'isoler. **Copie fautive :** « Je supprime le programme, et je surveille. » **Diagnostic :** il est déjà sur trois autres machines. **Correction :** couper la propagation d'abord.

> **Piège n°2** : tout effacer trop vite. **Copie fautive :** « Je réinstalle tout de suite, on verra après. » **Diagnostic :** on ne saura jamais par où il est entré, et il reviendra. **Correction :** copier les journaux et le disque avant.

> **Piège n°3** : laisser la sauvegarde branchée. **Copie fautive :** « Le disque de sauvegarde est sur le même réseau. » **Diagnostic :** il est chiffré comme le reste. **Correction :** au moins une copie hors ligne, ou impossible à modifier.

> **Piège n°4** : ne jamais essayer de restaurer. **Copie fautive :** « La sauvegarde affiche “réussie” tous les soirs. » **Diagnostic :** personne n'a relu un fichier. **Correction :** une restauration d'essai chaque trimestre, chronométrée.

> **Piège n°5** : chercher un coupable. **Copie fautive :** « C'est la faute de celui qui a cliqué. » **Diagnostic :** la prochaine personne se taira. **Correction :** remercier celle qui signale, puis corriger le système.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À noter, ou pas ?

**Difficulté : 1/5**

**Énoncé.** Faut-il écrire ces événements dans le journal de sécurité ?

1. Un compte obtient des droits d'administrateur.
2. Le mot de passe tapé lors d'un échec.
3. L'antivirus est arrêté sur un poste.
4. Chaque mouvement de souris.

**Solution**

1. **Oui**, avec le nom de la personne qui les a donnés.
2. **Jamais.** C'est souvent le bon mot de passe, à une faute près.
3. **Oui.** C'est l'un des premiers gestes d'un attaquant.
4. **Non.** Trop de lignes cachent les bonnes, et surveiller ainsi des salariés n'est pas permis sans raison précise.

## Exercice 2 — Lire entre les lignes

**Difficulté : 2/5**

**Énoncé.** Voici quatre lignes. Racontez l'histoire la plus probable, puis donnez une explication innocente.

- 18 h 02 : Karim se connecte depuis Lyon.
- 18 h 40 : Karim se connecte depuis Singapour.
- 18 h 44 : une règle renvoie son courrier vers une adresse extérieure.
- 18 h 51 : son compte demande un changement de coordonnées bancaires à la comptabilité.

**Solution**

1. **On a volé son mot de passe, et l'on prépare un faux virement.** Personne ne va de Lyon à Singapour en 38 minutes.
2. **Un réseau privé virtuel peut afficher un autre pays.** Cela expliquerait la deuxième ligne, et pas les deux suivantes.
3. **On agit donc sans attendre :** on bloque le compte et ses sessions, on retire la règle, on appelle Karim **par téléphone**, et l'on prévient la comptabilité.

## Exercice 3 — Dans quel ordre ?

**Difficulté : 3/5**

**Énoncé.** Remettez ces gestes dans l'ordre. L'un d'eux n'a rien à faire ici : lequel ?

- restaurer les fichiers ;
- isoler le serveur ;
- écrire le retour d'expérience ;
- payer la rançon ;
- copier les journaux ;
- changer les mots de passe ;
- bloquer le compte volé.

**Solution**

1. **Isoler le serveur, bloquer le compte volé.** Presque en même temps, si l'on est deux.
2. **Copier les journaux.** Avant qu'ils ne s'effacent.
3. **Changer les mots de passe**, puis **restaurer les fichiers**. L'inverse laisserait la porte ouverte.
4. **Écrire le retour d'expérience**, dans les deux semaines.
5. **Payer la rançon** n'a rien à faire dans cette liste.

## Exercice 4 — Soixante-douze heures

**Difficulté : 3/5**

**Énoncé.** Une entreprise découvre une fuite le vendredi à 16 h : noms, adresses et bulletins de paie de 80 salariés.

1. Jusqu'à quand peut-elle notifier la CNIL ?
2. Elle ignore encore comment la fuite a eu lieu. Faut-il attendre ?
3. Faut-il prévenir les salariés ?
4. Un bandeau dit : « Vos données étaient chiffrées, la clé n'a pas fui. » Qu'est-ce que cela change ?

**Solution**

1. **Jusqu'au lundi à 16 h.** Le week-end compte.
2. **Non.** On notifie ce que l'on sait, puis l'on complète.
3. **Oui.** Des bulletins de paie permettent une usurpation d'identité : le risque est élevé. On leur dit aussi quoi faire.
4. **Beaucoup.** Des données illisibles font courir peu de risques. On garde quand même une trace écrite de l'événement.

## Exercice 5 — La bonne sauvegarde

**Difficulté : 4/5**

**Énoncé.** L'enquête montre que l'attaquant est entré le 3. Il a chiffré les fichiers le 12 à midi. On possède les sauvegardes de chaque nuit, du 5 au 12, et une copie hors ligne du 1er.

1. Quelles sauvegardes peuvent contenir un programme caché par l'attaquant ?
2. Que perd-on en repartant du 1er ?
3. Trouvez une solution qui perd moins.
4. Que faut-il changer pour la suite ?

**Solution**

1. **Toutes celles du 5 au 12.** Il était déjà là.
2. **Onze jours de travail.**
3. **Séparer le système et les données.** On réinstalle le système depuis une source officielle. On reprend ensuite les **données** de la nuit du 12, contrôlées sur une machine isolée. On perd une matinée.
4. **Garder plus longtemps.** Un attaquant attend parfois des semaines. On conserve une copie par mois pendant un an, dont une hors ligne.

## Exercice 6 — Mille fausses alertes

**Difficulté : 4/5**

**Énoncé.** Un système voit un million d'événements par jour, dont 10 malveillants. Une règle repère 99 % des attaques, et se trompe sur 0,1 % des événements normaux.

1. Combien d'alertes par jour ? Combien sont vraies ?
2. Quelle est la probabilité qu'une alerte soit vraie ?
3. On exige que deux règles indépendantes de cette qualité sonnent ensemble. Refaites le calcul.
4. Que retenir pour l'équipe ?

**Solution**

1. **Environ 1 010, dont 10 vraies.** $0{,}001 \times 999\,990 \approx 1\,000$, et $0{,}99 \times 10 = 9{,}9$.
2. **1 % environ.** L'équipe aura cessé de lire avant la bonne.
3. **91 %.** Il reste une fausse alerte par jour, et $0{,}99^2 \times 10 = 9{,}8$ vraies. On calcule $9{,}8/10{,}8$.
4. **Relier des indices vaut mieux qu'affiner un seul.** En réalité, deux règles ne sont jamais tout à fait indépendantes : le gain est plus faible, et reste grand.

## Exercice 7 — Le prix d'une heure (exercice pivot : exponentielle et logarithme)

**Difficulté : 5/5**

**Énoncé.** Un programme malveillant se propage. Le nombre de machines touchées double toutes les 20 minutes, en partant d'une seule.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) donne $\ln(a^x) = x \ln a$, et montre que le logarithme conserve l'ordre.

1. Écrivez le nombre $N$ de machines après $t$ minutes.
2. Démontrez au bout de combien de temps $N$ machines sont touchées.
3. On isole tout en 2 h, ou en 1 h. Comparez les dégâts.
4. L'entreprise a 500 machines. Quand sont-elles toutes touchées ? Que change un réseau coupé en dix zones de 50 ?

**Solution**

1. **$N = 2^{t/20}$.**

::: demonstration

**Données.** $N = 2^{t/T}$, avec $T = 20$ min. Au départ, une machine est touchée.

**On cherche.** Le temps $t$ pour lequel $N$ machines sont touchées, avec $N \geq 1$.

**Raisonnement.** Démonstration directe : on prend le logarithme des deux membres.

:::: calcul Descendre l'exposant
- [3] $\ln N = \ln\!\left(2^{t/T}\right) = \dfrac{t}{T}\,\ln 2$.
- [4] $\ln 2$ n'est pas nul : on multiplie les deux membres par $\dfrac{T}{\ln 2}$.
- [1] On trouve :

  $$t = T\,\frac{\ln N}{\ln 2}$$

::::

**Conclusion.** Le temps est en minutes, comme $T$. Multiplier par 1 000 le nombre de machines n'ajoute que dix doublements.

:::

2. **$t = 20 \times \ln N/\ln 2$.**

3. **64 machines, contre 8.** $2^6$ et $2^3$. Aller deux fois plus vite ne divise pas les dégâts par deux : on passe à leur **racine carrée**.

4. **Vers 3 h.** $20 \times \ln 500/\ln 2 \approx 179$ min. Dans une seule zone, la propagation s'arrête à 50 machines, à condition que les passages entre zones soient vraiment filtrés. Le modèle exagère la fin : quand presque tout est touché, on ne peut plus doubler.

![Machines touchées selon le temps : 8 après une heure, 64 après deux heures, plafond à 50 avec des zones](img/inci-ex-propagation.svg)

**Sur le graphe.**

- **Courbe rouge.** Un réseau sans cloison.
- **Ligne verte.** Le plafond d'une zone de 50 machines.
- **Interprétation.** La première heure paraît calme. Tout se joue pendant ce calme.

```python run
from math import log, log2

DOUBLING = 20


def infected(minutes, zone=None):
    count = 2 ** (minutes / DOUBLING)
    return min(count, zone) if zone else count


for minutes in (20, 60, 120, 180):
    print(f"{minutes} min : {infected(minutes):.0f} machines,"
          f" avec des zones {infected(minutes, 50):.0f}")
for machines in (8, 64, 500):
    t = DOUBLING * log(machines) / log(2)
    print(f"{machines} machines en {t:.0f} min")
print("doublements pour 1 000 machines :",
      f"{log2(1000):.1f}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un doublement toutes les 20 minutes.
- **Méthode.** On écrit $N = 2^{t/20}$, puis on prend le logarithme.
- **Résultat.** $t = 20 \ln 500/\ln 2 \approx 179$ min.
- **Interprétation.** Une astreinte et des cloisons coûtent chaque mois. Ce calcul montre ce qu'elles évitent en une nuit.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait-on avant de nettoyer ?
2. Pourquoi copier les journaux sur une autre machine ?
3. Quel délai pour notifier une fuite de données personnelles ?
4. Pourquoi garder des sauvegardes anciennes ?
5. Les comptes des prestataires sont la porte d'entrée. Quel cours explique comment les vérifier ?

**Solution**

1. **On isole.** À revoir : [Un feu dans l'immeuble](#un-feu-dans-l-immeuble).
2. **L'attaquant peut les effacer.** À revoir : [Des journaux utiles](#des-journaux-utiles).
3. **72 heures au plus.** À revoir : [Prévenir et décider](#prevenir-et-decider).
4. **L'attaquant est peut-être entré depuis longtemps.** À revoir : [Exercice 5](#exercice-5-la-bonne-sauvegarde).
5. **Authentification.** À revoir : [authentification](../architecture/authentification-oauth-jwt.md).

## L'essentiel

- La réponse s'écrit avant l'attaque, et s'essaie.
- On ferme les portes, puis on éteint.
- Une ligne de journal ne dit rien. Une suite de lignes raconte.
- Trop d'alertes valent zéro alerte.
- Une sauvegarde saine est ancienne, débranchée et déjà essayée.
- Deux formules :
  - $\boldsymbol{N = 2^{t/T}}$ pour la propagation
  - $\boldsymbol{t = T\,\ln N/\ln 2}$ pour le temps qui reste
- Image mentale : les portes coupe-feu.

# Récapitulatif / antisèche

| Quand | Geste | À éviter |
|---|---|---|
| Avant | liste de numéros en papier, sauvegarde hors ligne, exercice annuel | tout garder sur le serveur |
| Minute 1 | noter l'heure, isoler | éteindre sans réfléchir |
| Minute 10 | bloquer le compte, débrancher les sauvegardes | utiliser la messagerie touchée |
| Heure 1 | appeler, copier les preuves | nettoyer, réinstaller |
| Jour 1 | plainte, notification si besoin | cacher l'incident |
| Jours 2 à 5 | réinstaller, changer les secrets, restaurer | restaurer avant de fermer la porte |
| Semaine 2 | retour d'expérience | chercher un coupable |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Deploi.09.
- [CERT-FR, les bons réflexes en cas d'intrusion](https://www.cert.ssi.gouv.fr/les-bons-reflexes-en-cas-dintrusion-sur-un-systeme-dinformation/) : la marche à suivre officielle.
- [Agence nationale de la sécurité des systèmes d'information (ANSSI), architecture d'un système de journalisation](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-larchitecture-dun-systeme-de-journalisation) : que noter, et où.
- [Cybermalveillance.gouv.fr, que faire face à un rançongiciel](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/rancongiciels-ransomwares) : la fiche réflexe du service public.
- [Commission nationale de l'informatique et des libertés (CNIL), les violations de données](https://www.cnil.fr/fr/violations-de-donnees-personnelles-les-regles-suivre) : le délai de 72 heures.
- [Institut de mesure américain (NIST), réponse aux incidents, SP 800-61 révision 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) : la méthode de référence, en anglais.

## Vidéos et liens

- [Vidéos : gérer une cyberattaque par rançongiciel (YouTube)](https://www.youtube.com/results?search_query=gestion+de+crise+cyberattaque+rancongiciel+anssi+retour+experience)
- [Protéger une base](../bases-de-donnees/proteger-une-base.md) : réduire les dégâts à l'avance.
