---
id: Timmy-INF-SEC-DSEC-003
titre: Livrer un logiciel sans ouvrir la porte, du code au serveur
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, sécurité, chaîne de livraison, conteneur, vulnérabilité, secret]
metiers: [Applications métier, Développement avec l'IA]
ordre: 3
resume: Votre programme fait mille lignes. Les bibliothèques qu'il utilise en font un million, écrites par des inconnus. Ce cours montre où une attaque se glisse entre le code et le serveur, quoi faire quand un mot de passe part dans un dépôt, comment trier cent failles sans paniquer, et pourquoi moins de bibliothèques rend plus tranquille.
---

> **Fil rouge Sécurité** · **Vient de** : [intégration et déploiement continus](../architecture/integration-deploiement-continus.md), [conteneurs et Kubernetes](../architecture/conteneurs-kubernetes.md), [clés, signatures et certificats](cles-signatures-certificats.md) · **Sert à** : [réagir à un incident](reagir-a-un-incident.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Deploi.09 « Cybersecurité » : « Risques et attaques », « Techniques de protection (par ex. : cloisonnement, filtrage, configuration pare-feu...) » ; apprentissage critique AC33.03

**À la fin de ce cours, vous saurez :**

- dire qui protège quoi dans un nuage informatique (exercice 1) ;
- durcir un conteneur et réagir à un secret publié (exercices 2 et 3) ;
- trier des failles et limiter des droits (exercices 4 et 5) ;
- prévoir si le retard de correction se résorbe (exercice 6) ;
- calculer le risque apporté par chaque bibliothèque (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La cuisine d'un restaurant

Un cuisinier sérieux lave ses mains. Cela ne suffit pas. Il faut aussi connaître l'origine de la viande, vérifier les dates, ranger les couteaux et contrôler l'assiette avant le service.

Un logiciel se prépare pareil. Votre code est propre, et une bibliothèque téléchargée peut être avariée. On contrôle donc **toute la chaîne**, du premier fichier au serveur.

::: facile
Le cuisinier se lave les mains.
Il vérifie aussi les ingrédients.
Il contrôle avant de servir.
:::

## La clé sous le paillasson

Un mot de passe écrit dans le code ressemble à une clé sous le paillasson. Pratique, et connu de tous les cambrioleurs. Des robots lisent les dépôts publics jour et nuit.

Effacer la ligne ne change rien : l'historique la garde. Il faut **changer la serrure**.

::: facile
Un secret dans le code est une clé sous le paillasson.
L'historique la garde pour toujours.
On change donc la serrure.
:::

## Louer un appartement

Dans un immeuble, le propriétaire s'occupe des murs, du toit et de la porte d'entrée. Vous, vous fermez votre porte à clé.

Chez un hébergeur, c'est pareil. Il protège le bâtiment et les machines. **Vous** protégez vos comptes, vos réglages et vos données.

::: facile
L'hébergeur protège les murs.
Vous fermez votre porte.
Vos données restent votre affaire.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Dépendance | une bibliothèque écrite par d'autres | un lecteur de PDF |
| Vulnérabilité | un défaut qui aide un attaquant | un texte trop long fait tout planter |
| CVE (identifiant public d'une faille) | le numéro de la faille | CVE, année, numéro |
| Score CVSS (gravité d'une faille) | une note de 0 à 10 | 9,8 : critique |
| Nomenclature logicielle | la liste des ingrédients et de leurs versions | 212 bibliothèques |
| Moindre privilège | ne donner que le droit utile | lire, sans effacer |

::: facile
Dépendance : le code des autres.
Vulnérabilité : une porte mal fermée.
Nomenclature : la liste des ingrédients.
:::

# Les règles et les outils

## Un contrôle à chaque étape

![De l'ordinateur du développeur au serveur : cinq étapes, avec un contrôle à chacune](img/dsec-chaine.svg)

**Sur le schéma.**

- **Écrire.** Un outil refuse un secret avant même l'envoi.
- **Relire.** Une autre personne lit chaque changement.
- **Construire.** On analyse le code et la liste des bibliothèques.
- **Signer.** Le paquet reçoit une signature.
- **Servir.** Le serveur refuse tout paquet sans signature valable.
- **Interprétation.** Un défaut coûte peu quand on le trouve à gauche, et cher à droite.

La machine qui construit possède beaucoup de droits. On la protège comme un serveur important.

## Un conteneur bien fermé

- Partir d'une image **petite** et officielle, avec une version précise.
- Lancer le programme avec un compte **sans pouvoir**, jamais avec « root ».
- Mettre le disque en lecture seule, et retirer les droits inutiles.
- Donner les secrets **au démarrage**, depuis un coffre, jamais dans l'image.
- Reconstruire chaque semaine, pour recevoir les corrections.

## Trier les failles

Un outil trouve cent failles. Personne ne corrige tout le même jour. Trois questions donnent l'ordre :

1. **Est-elle déjà utilisée par des attaquants ?** Des listes publiques le disent.
2. **Peut-on l'atteindre ?** Une page ouverte à tous, ou un outil interne éteint le soir ?
3. **Que perd-on ?** Des données de clients, ou un menu de cantine ?

La note de gravité vient ensuite. Elle décrit la faille, et ignore votre maison.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Déploiement continu<br/>(BAC+3)"] --> C["Livrer sans ouvrir<br/>la porte (BAC+3)"]
    B["Clés et signatures<br/>(BAC+2)"] --> C
    C --> D["Réagir à un incident<br/>(BAC+3)"]
```

# Exemple travaillé

**Un secret publié à 10 h 12.** Une développeuse envoie par erreur la clé d'accès du stockage dans un dépôt public. Elle s'en aperçoit à 10 h 20.

**Étape 1, révoquer.** Elle désactive la clé à 10 h 22. Ce geste passe avant tous les autres.

**Étape 2, remplacer.** Une nouvelle clé part dans le coffre. L'application redémarre.

**Étape 3, regarder.** Le journal du stockage montre une lecture à 10 h 15, depuis une adresse inconnue. La clé a servi. On prévient le responsable de la sécurité.

**Étape 4, nettoyer.** On retire la clé de l'historique. Ce geste évite la confusion, et ne protège plus rien : la clé est déjà morte.

**Étape 5, empêcher.** On installe un contrôle avant l'envoi. On remplace la clé éternelle par des accès qui expirent en une heure.

Le programme suivant imite ce contrôle. Il cherche des formes connues, puis des chaînes trop désordonnées pour être des mots.

```python run
import math
import re

LINES = [
    'color = "blue"',
    'password = "Tournesol2024"',
    'token = "q9Zx7LmP2vRt8KwY4sNb6HdF"',
    'title = "aaaaaaaaaaaaaaaaaaaaaaaa"',
    'password = read_from_vault("orders")',
]
NAMED = r'(password|secret)\s*=\s*"[^"]+"'
QUOTED = r'"([A-Za-z0-9+/_-]{20,})"'


def disorder(text):
    """Bits per letter: high for random strings."""
    shares = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in shares)


for number, line in enumerate(LINES, 1):
    reason = ""
    if re.search(NAMED, line):
        reason = "mot de passe écrit en clair"
    found = re.search(QUOTED, line)
    if found and disorder(found[1]) > 3.5:
        reason = f"chaîne au hasard, désordre" \
                 f" {disorder(found[1]):.1f}".replace(".", ",")
    print(f"ligne {number} : {'REFUS, ' + reason if reason else 'ok'}")
```

# Pièges classiques

> **Piège classique** : effacer le secret au lieu de le révoquer. **Copie fautive :** « J'ai supprimé la ligne, c'est réglé. » **Diagnostic :** l'historique la garde, et un robot l'a déjà lue. **Correction :** révoquer d'abord, nettoyer ensuite.

> **Piège n°2** : trier par note seulement. **Copie fautive :** « 9,8 d'abord, 6,5 plus tard. » **Diagnostic :** la 9,8 dort sur un serveur éteint, et la 6,5 est attaquée en ce moment. **Correction :** usage réel, accès, dégâts, puis note.

> **Piège n°3** : demander « la dernière version ». **Copie fautive :** « `FROM python:latest`. » **Diagnostic :** le contenu change sans prévenir. **Correction :** une version précise, avec son empreinte, mise à jour par une demande relue.

> **Piège n°4** : donner tous les droits pour gagner du temps. **Copie fautive :** « Administrateur partout, on verra plus tard. » **Diagnostic :** un programme piraté devient maître des lieux. **Correction :** partir de zéro droit, et ajouter.

> **Piège n°5** : bloquer pour tout. **Copie fautive :** « Aucune livraison tant qu'il reste une alerte. » **Diagnostic :** l'équipe contourne le contrôle au bout d'une semaine. **Correction :** bloquer sur le grave et le corrigeable, noter le reste avec une date.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Hébergeur ou vous ?

**Difficulté : 1/5**

**Énoncé.** Vous louez un stockage en ligne. Qui est responsable ?

1. Un disque dur tombe en panne.
2. Un dossier de factures est ouvert à tout Internet.
3. Un inconnu entre dans le centre de données.
4. Un ancien salarié garde son accès.

**Solution**

1. **L'hébergeur.** Il remplace le disque. La copie de vos données reste à vérifier dans le contrat.
2. **Vous.** Ce réglage vous appartient. C'est l'une des fuites les plus courantes.
3. **L'hébergeur.** Il garde le bâtiment.
4. **Vous.** Fermer un compte le jour du départ fait partie de votre travail.

## Exercice 2 — Cinq lignes à corriger

**Difficulté : 2/5**

**Énoncé.** Trouvez les défauts de cette recette de conteneur.

```text
FROM ubuntu:latest
COPY . /app
ENV DB_PASSWORD=Tournesol2024
RUN apt-get install -y curl vim gcc
CMD python /app/main.py
```

**Solution**

1. **`latest` change sans prévenir.** On écrit une version précise.
2. **`COPY .` prend tout**, y compris l'historique et les fichiers secrets. On copie seulement le nécessaire.
3. **Le mot de passe reste dans l'image**, lisible par qui la télécharge. On le donne au démarrage.
4. **`curl`, `vim` et `gcc` aident un intrus.** On construit dans une première image, et l'on ne garde que le résultat.
5. **Rien ne change d'utilisateur** : le programme tourne avec tous les droits. On ajoute une ligne `USER`.

## Exercice 3 — Dans l'ordre

**Difficulté : 3/5**

**Énoncé.** Une clé de paiement est partie dans un dépôt **privé**, partagé avec douze personnes. Un collègue dit : « C'est privé, on la laisse. »

1. A-t-il raison ?
2. Rangez : lire le journal, révoquer, nettoyer l'historique, prévenir, créer une nouvelle clé.
3. Révoquer coupera les paiements pendant deux minutes. Que faites-vous ?

**Solution**

1. **Non.** Douze ordinateurs en ont une copie, et le dépôt deviendra peut-être public.
2. **Créer, révoquer, lire le journal, prévenir, nettoyer.** Ici, rien ne montre une fuite dehors. On peut créer la nouvelle clé d'abord, pour éviter la coupure.
3. **On fait vivre les deux clés quelques minutes**, si le service le permet : installer la nouvelle, vérifier, puis révoquer l'ancienne. Si la clé était publique, on couperait tout de suite.

## Exercice 4 — Cinq failles, une journée

**Difficulté : 3/5**

**Énoncé.** Une personne peut corriger deux failles aujourd'hui. Lesquelles ?

| Faille | Note | Où | Attaques connues | Correctif |
|---|---|---|---|---|
| A | 9,8 | outil interne, éteint | non | oui |
| B | 7,5 | page de connexion publique | oui | oui |
| C | 9,1 | site public | non | non |
| D | 5,3 | site public | non | oui |
| E | 8,8 | serveur de paie, réseau interne | oui | oui |

**Solution**

1. **B, puis E.** Des attaquants s'en servent déjà. B est ouverte à tous. E protège des données sensibles, et un intrus dans le réseau l'atteindrait.
2. **C ne s'oublie pas.** Sans correctif, on cherche une parade : couper la fonction touchée, ou filtrer les demandes.
3. **A peut attendre**, malgré sa note. On l'inscrit avec une date, et l'on se demande si cet outil sert encore.
4. **D part avec la prochaine mise à jour.**

## Exercice 5 — Le bon trousseau

**Difficulté : 4/5**

**Énoncé.** Un programme lit des photos dans le dossier « entrées », et écrit des vignettes dans « sorties ». On lui a donné « tout faire, partout ».

1. Quels droits lui faut-il ?
2. Une faille permet à un attaquant de commander ce programme. Comparez les dégâts avant et après.
3. Comment trouver les droits utiles d'un vieux programme que personne ne connaît ?

**Solution**

1. **Lire dans « entrées », écrire dans « sorties ».** Ni effacer, ni lister les autres dossiers.
2. **Avant : tout est lu, effacé ou chiffré, sauvegardes comprises.** Après : il voit des photos, et salit des vignettes.
3. **On observe.** Le journal des accès, sur un mois complet, montre ce qu'il utilise. On retire le reste, et l'on surveille les refus. Un mois peut oublier la tâche annuelle : on la cherche.

## Exercice 6 — La dette qui monte

**Difficulté : 4/5**

**Énoncé.** Une équipe a 120 failles ouvertes. Il en arrive 15 par semaine.

1. Elle en corrige 20 par semaine. Quand sera-t-elle à jour ?
2. Elle n'en corrige que 12. Où en est-elle dans 20 semaines ?
3. Supprimer un vieux module enlève 40 failles, et 5 arrivées par semaine. Que devient la question 2 ?

**Solution**

1. **Dans 24 semaines.** $120/(20 - 15)$.
2. **180 failles.** $120 + 20 \times 3$. Courir plus lentement que l'arrivée ne rattrape jamais rien.
3. **Elle finit en 40 semaines.** Il reste 80 failles, 10 arrivées et 12 corrections : $80/2$. Retirer du code est souvent la meilleure correction.

![Nombre de failles ouvertes au fil des semaines selon le rythme de correction](img/dsec-ex-dette.svg)

**Sur le graphe.**

- **Droite rouge.** 12 corrections par semaine : la dette monte.
- **Droite orange.** Le vieux module est supprimé : elle descend.
- **Droite verte.** 20 corrections par semaine.
- **Interprétation.** Le signe de la différence « arrivées moins corrections » décide de tout.

## Exercice 7 — Deux cents ingrédients (exercice pivot : probabilités)

**Difficulté : 5/5**

**Énoncé.** Une application utilise $n$ bibliothèques. Chacune a une probabilité $p = 0{,}5$ % de révéler une faille grave dans le mois. On les suppose indépendantes.

**Rappel.** Le cours [probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) montre que les probabilités d'événements indépendants se multiplient. L'événement contraire de « au moins une » est « aucune ».

1. Démontrez la formule de la probabilité d'avoir au moins une faille.
2. Calculez-la pour 200, puis pour 40 bibliothèques.
3. À partir de combien de bibliothèques dépasse-t-on une chance sur deux ?
4. Que vaut l'hypothèse d'indépendance ?

**Solution**

1. **On passe par le contraire.**

::: demonstration

**Données.** $n$ bibliothèques indépendantes, et une même probabilité $p$ avec $0 < p < 1$.

**On cherche.** La probabilité $P$ qu'au moins une révèle une faille grave dans le mois.

**Raisonnement.** Démonstration directe : on calcule la probabilité de l'événement contraire.

:::: calcul Aucune faille
- [3] Une bibliothèque reste saine avec la probabilité $1 - p$.
- [3] Les $n$ sont indépendantes : toutes restent saines avec la probabilité $(1 - p)^n$.
- [4] « Au moins une faille » est le contraire de « aucune faille ». Les deux probabilités ont pour somme 1.
- [1] Donc :

  $$P = 1 - (1 - p)^n$$

::::

**Conclusion.** $P$ est un nombre sans unité, entre 0 et 1. Il grandit avec $n$, et s'approche de 1.

:::

2. **63 %, puis 18 %.** $1 - 0{,}995^{200} \approx 0{,}633$ et $1 - 0{,}995^{40} \approx 0{,}182$.

3. **À partir de 139.** On résout $0{,}995^n < 0{,}5$, donc $n > \ln 0{,}5/\ln 0{,}995 \approx 138{,}3$.

4. **Elle simplifie.** Deux bibliothèques peuvent dépendre d'une troisième, et tomber ensemble. Le calcul donne un ordre de grandeur. Il montre surtout qu'avec 200 ingrédients, une alerte est un événement **ordinaire** : il faut une routine, et non une cellule de crise.

![Probabilité d'au moins une faille grave dans le mois selon le nombre de bibliothèques](img/dsec-ex-risque.svg)

**Sur le graphe.**

- **Point vert.** 40 bibliothèques : 18 %.
- **Point rouge.** 200 bibliothèques : 63 %.
- **Interprétation.** Au début, chaque ingrédient ajoute presque la même part de risque.

```python run
import math
import random

random.seed(3)
CHANCE = 0.005


def at_least_one(n, p=CHANCE):
    return 1 - (1 - p) ** n


for n in (1, 40, 139, 200):
    print(f"{n} bibliothèques : {100 * at_least_one(n):.1f} %"
          .replace(".", ","))
limit = math.log(0.5) / math.log(1 - CHANCE)
print("plus d'une chance sur deux dès", math.ceil(limit))

months = 5000
bad = sum(any(random.random() < CHANCE for _ in range(200))
          for _ in range(months))
print(f"simulation, 200 bibliothèques : {100 * bad / months:.0f} %")
```

**Ce que cela représente.**

- **Données.** Une petite probabilité, répétée 200 fois.
- **Méthode.** On calcule le contraire : $P = 1 - 0{,}995^{200}$.
- **Résultat.** $P \approx 0{,}63$ chaque mois.
- **Interprétation.** Avant d'ajouter une bibliothèque pour gagner dix lignes, on compte ce qu'elle apporte en surveillance.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une clé part dans un dépôt public. Quel est le premier geste ?
2. Pourquoi une note de gravité ne suffit-elle pas ?
3. Que contient une nomenclature logicielle ?
4. Pourquoi ne pas lancer un conteneur avec « root » ?
5. Comment le serveur sait-il que le paquet vient bien de vous ? Quel cours l'explique ?

**Solution**

1. **La révoquer.** À revoir : [Exemple travaillé](#exemple-travaille).
2. **Elle ignore l'accès, l'usage réel et les dégâts.** À revoir : [Trier les failles](#trier-les-failles).
3. **La liste des bibliothèques et de leurs versions.** À revoir : [Le vocabulaire](#le-vocabulaire).
4. **Un intrus aurait tous les droits.** À revoir : [Un conteneur bien fermé](#un-conteneur-bien-ferme).
5. **Grâce à la signature.** À revoir : [clés, signatures et certificats](cles-signatures-certificats.md).

## L'essentiel

- On contrôle toute la chaîne, pas seulement son code.
- Un secret publié est un secret mort : on le remplace.
- On corrige d'abord ce que les attaquants utilisent.
- On donne le plus petit droit possible.
- Le code le plus sûr est celui que l'on retire.
- Deux formules :
  - $\boldsymbol{P = 1 - (1 - p)^n}$ pour « au moins une faille »
  - $\boldsymbol{t = \dfrac{D}{c - a}}$ pour résorber une dette $D$, avec $c$ corrections et $a$ arrivées
- Image mentale : la cuisine du restaurant.

# Récapitulatif / antisèche

| Étape | Contrôle | On bloque si |
|---|---|---|
| Avant l'envoi | recherche de secrets | une clé apparaît |
| Relecture | une autre personne | personne n'a lu |
| Construction | analyse du code et des bibliothèques | faille grave, corrigeable, accessible |
| Paquet | nomenclature et signature | signature absente |
| Serveur | droits réduits, disque en lecture seule | compte « root » |
| Chaque semaine | reconstruction, tri des failles | une date promise est dépassée |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Deploi.09.
- [Agence nationale de la sécurité des systèmes d'information (ANSSI), déploiement de conteneurs Docker](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-au-deploiement-de-conteneurs-docker) : les recommandations officielles.
- [Fondation OWASP, sécurité de Docker](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) : la liste des réglages, en anglais.
- [SLSA, niveaux de confiance d'une chaîne de livraison](https://slsa.dev/) : une échelle publique, en anglais.
- [Agence américaine CISA, failles réellement utilisées](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) : la liste à regarder en premier, en anglais.

## Vidéos et liens

- [Vidéos : DevSecOps et sécurité de la chaîne logicielle (YouTube)](https://www.youtube.com/results?search_query=devsecops+securite+chaine+logicielle+conteneur+francais)
- [Avis de sécurité du CERT-FR](https://www.cert.ssi.gouv.fr/avis/) : les nouvelles failles, en français.
