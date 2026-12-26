---
id: Timmy-INF-ARC-CONT-001
titre: Conteneurs et Kubernetes, livrer la même chose partout
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, conteneur, docker, kubernetes, image, déploiement, espérance]
metiers: [Applications métier]
ordre: 6
resume: « Chez moi, ça marche » ne console personne quand le site est en panne. Un conteneur emporte le programme avec tout ce dont il a besoin, et démarre pareil partout. Ce cours montre comment fabriquer une image légère, l'ordre des étapes qui divise l'attente par huit, et comment Kubernetes remplace, multiplie et met à jour les conteneurs sans coupure.
---

> **Fil rouge Architecture des applications** · **Vient de** : [virtualisation et cloud](virtualisation-et-cloud.md), [monolithe ou microservices](monolithe-ou-microservices.md) · **Sert à** : [intégration et déploiement continus](integration-deploiement-continus.md), [monter en charge](monter-en-charge.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressources R5.Deploi.07 « Virtualisation avancée » (technologie conteneurs) et R5.Real.07 « Automatisation de la chaîne de production » (utilisation de conteneurs) ; apprentissage critique « AC31.03 : Intégrer des solutions dans un environnement de production »

**À la fin de ce cours, vous saurez :**

- choisir entre un conteneur et une machine virtuelle (exercice 1) ;
- réserver et limiter la mémoire (exercice 2) ;
- comparer des temps de démarrage (exercice 3) ;
- calculer le nombre de copies à lancer (exercice 4) ;
- régler les sondes, placer les copies et ordonner une fabrication (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La boîte repas

Un traiteur livre un repas dans une boîte : le plat, les couverts, la sauce. Il se mange de la même façon au bureau ou dans le train.

Un **conteneur** fait la même chose pour un programme. Il réunit le programme, ses bibliothèques et ses réglages. Il s'exécute isolé du reste, en partageant seulement le **noyau** du système, la partie qui pilote le matériel. Sous Linux, deux mécanismes du noyau l'isolent :

- les **espaces de noms** limitent ce qu'il voit : fichiers, réseau, processus ;
- les **groupes de contrôle** (*cgroups*) limitent ce qu'il consomme : mémoire, processeur.

::: facile
Un conteneur est une boîte.
Il contient le programme et ses outils.
La boîte marche pareil partout.
:::

## L'image et ses couches

Un conteneur se lance à partir d'une **image**, un paquet en lecture seule. L'image est faite de **couches** empilées. Chaque étape de fabrication ajoute une couche.

![Quatre couches empilées : système minimal, bibliothèques, code de l'application, puis couche modifiable du conteneur](img/cont-couches.svg)

**Sur le schéma.**

- **En bas.** Les couches qui changent rarement : le système, puis les bibliothèques.
- **Au milieu.** Le code, qui change à chaque modification.
- **En haut.** Une mince couche modifiable. Elle disparaît avec le conteneur.
- **Interprétation.** Deux images qui partagent les mêmes couches du bas ne les stockent qu'une fois.

::: facile
L'image est le modèle de la boîte.
Elle est faite de couches, comme un gâteau.
On refait seulement ce qui change.
:::

## Kubernetes, le chef d'orchestre

Avec trois conteneurs, on se débrouille à la main. Avec cent, sur dix machines, il faut un **orchestrateur**. **Kubernetes** est le plus répandu.

On lui décrit l'état voulu : « quatre copies du site, version `1.4` ». Il compare sans cesse cet état à la réalité. S'il manque une copie, il en lance une. S'il y en a une de trop, il en arrête une.

![Boucle de Kubernetes : lire l'état voulu, observer l'état réel, corriger l'écart, puis recommencer](img/cont-boucle.svg)

**Sur le schéma.**

- **À gauche.** Ce que l'on veut, écrit dans un fichier.
- **À droite.** Ce qui tourne vraiment.
- **En bas.** La correction : lancer ou arrêter des copies.
- **Interprétation.** Personne n'a donné l'ordre « relance le site ». L'écart suffit à déclencher l'action.

::: facile
On écrit combien de copies on veut.
Kubernetes compte celles qui marchent.
Il en ajoute quand il en manque.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| image | paquet figé, prêt à lancer | `boutique:1.4.2` |
| registre | magasin d'images | Docker Hub, registre privé |
| pod | plus petite unité lancée par Kubernetes | un conteneur du site |
| nœud | machine qui porte des pods | un serveur de 8 Go |
| déploiement | description de l'état voulu | 4 copies, version 1.4.2 |
| service | adresse stable devant des pods qui changent | `http://boutique` |
| volume | espace qui survit au conteneur | les fichiers de la base |

::: facile
Pod : 1 copie du programme.
Nœud : 1 machine.
Volume : le tiroir qui reste quand la boîte part.
:::

# Les règles et les outils

## Écrire une image légère

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER 1000
CMD ["python", "-m", "boutique"]
```

- **Partir d'une image réduite**, avec une version précise. L'étiquette `latest` change sans prévenir.
- **Copier d'abord la liste des bibliothèques**, puis le code. L'exercice 7 montre le gain.
- **Lancer avec un utilisateur ordinaire**, jamais avec l'administrateur.
- **Ne jamais écrire un mot de passe dans l'image.** Il resterait lisible dans une couche, même après un effacement.
- **Compiler dans une première image**, puis copier le seul résultat dans une seconde. On parle de fabrication en plusieurs étapes.

## Garder les données ailleurs

Un conteneur peut être remplacé à tout instant. Ce qu'il écrit dans sa couche modifiable disparaît avec lui. On range donc les données dans un **volume**, une base gérée ou un stockage de fichiers. Le site lui-même reste [sans état](architecture-trois-couches.md).

## Réserver et limiter

```yaml
resources:
  requests: { memory: 512Mi, cpu: 250m }
  limits: { memory: 1Gi }
```

- **La demande (`requests`)** sert à choisir le nœud. La place est réservée.
- **La limite (`limits`)** est un plafond. Un conteneur qui dépasse sa limite de mémoire est arrêté.
- **`250m`** désigne 250 millièmes de cœur, soit un quart de cœur.

## Ajuster le nombre de copies

L'autoscaler horizontal compare la charge moyenne mesurée $u$ à la charge visée $u^*$. Avec $n$ copies en service, il en demande $n'$, arrondi à l'entier supérieur :

$$n' = \left\lceil n\,\frac{u}{u^*} \right\rceil$$

::: demonstration Le nombre de copies à demander

**Données.** $n$ copies identiques ont une charge moyenne $u > 0$. Le travail total ne change pas pendant l'ajustement et se répartit également. On vise une charge d'au plus $u^* > 0$.

**On cherche.** Le plus petit nombre entier $n'$ de copies qui respecte $u^*$.

**Raisonnement.** Démonstration directe : le travail total est le même avant et après.

:::: calcul Conserver le travail total
- [3] Le travail total vaut $W = n\,u$.
- [3] Réparti sur $n'$ copies, il donne une charge $u' = \dfrac{n\,u}{n'}$.
- [4] On veut $u' \le u^*$. Les nombres sont positifs, donc $n' \ge n\,\dfrac{u}{u^*}$.
- [4] $n'$ est un entier : le plus petit possible est l'arrondi supérieur.
- [1] Donc :

  $$n' = \left\lceil n\,\frac{u}{u^*} \right\rceil$$

::::

**Conclusion.** Il faut $n'$ copies (nombre sans unité). La charge obtenue ne dépasse pas $u^*$.

**Source.** [Edward Lazowska et ses coauteurs, *Quantitative System Performance*, chapitre 3, université de Washington, 1984](https://homes.cs.washington.edu/~lazowska/qsp/).

:::

Kubernetes ignore les petits écarts, de 10 % par défaut. Sinon, le nombre de copies changerait sans cesse.

## Vérifier la santé

| Sonde | Question | Si la réponse est non |
|---|---|---|
| démarrage (*startup*) | a-t-il fini de démarrer ? | on patiente encore |
| vie (*liveness*) | est-il bloqué ? | on le redémarre |
| disponibilité (*readiness*) | peut-il répondre maintenant ? | on ne lui envoie plus de demandes |

La sonde de vie ne doit pas interroger la base de données. Si la base tombe, redémarrer le site n'arrange rien et aggrave la panne.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Virtualisation et cloud<br/>(BAC+2)"] --> B["Conteneurs et Kubernetes<br/>(BAC+3)"]
    B --> C["Déploiement continu<br/>(BAC+3)"]
    C --> D["Monter en charge<br/>(BAC+3)"]
```

L'image est l'objet que la [chaîne de livraison](integration-deploiement-continus.md) fabrique, teste et met en ligne. C'est toujours la même, du poste du développeur jusqu'à la production.

# Exemple travaillé

**Passer de la version `1.3` à la `1.4` sans coupure.** Le site tourne en quatre copies. Une copie a besoin de 10 s pour être prête. On autorise une copie de plus que prévu, et aucune copie de moins.

**Étape 1, décrire l'état voulu.**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: boutique }
spec:
  replicas: 4
  selector: { matchLabels: { app: boutique } }
  strategy:
    rollingUpdate: { maxSurge: 1, maxUnavailable: 0 }
  template:
    metadata: { labels: { app: boutique } }
    spec:
      containers:
        - name: boutique
          image: registre.exemple.fr/boutique:1.4.0
          readinessProbe:
            httpGet: { path: /pret, port: 8000 }
```

**Étape 2, suivre le remplacement.** Kubernetes lance une copie `1.4`. Dix secondes plus tard, elle est prête : il arrête une copie `1.3`. Il recommence quatre fois.

**Étape 3, compter.** L'opération dure environ $4 \times 10 = 40$ s. Le site a toujours au moins quatre copies prêtes, et jamais plus de cinq en tout.

**Étape 4, prévoir le retour.** Si la copie `1.4` ne devient jamais prête, le remplacement s'arrête à la première. Les quatre anciennes continuent de servir.

```python run
def rolling_update(copies, ready_s, new_version_works=True):
    """One extra copy at a time, none missing."""
    old, new, clock = copies, 0, 0
    lowest = old
    print(clock, "s :", old, "anciennes,", new, "nouvelles")
    while old:
        clock += ready_s                 # a new copy is starting
        if not new_version_works:
            print(clock, "s : copie non prête, on s'arrête")
            return lowest
        new, old = new + 1, old - 1
        lowest = min(lowest, old + new)
        print(clock, "s :", old, "anciennes,", new, "nouvelles")
    return lowest


print("copies prêtes au minimum :", rolling_update(4, 10))
print("copies prêtes au minimum :", rolling_update(4, 10, False))
```

Pendant 40 s, les deux versions répondent ensemble. Elles doivent donc lire la même base : on ajoute une colonne d'abord, et on retire l'ancienne à la livraison suivante.

# Pièges classiques

> **Piège classique** : écrire les données dans le conteneur. **Copie fautive :** « Les photos sont dans `/app/photos`. » **Diagnostic :** au premier remplacement, elles disparaissent. **Correction :** un volume ou un stockage de fichiers.

> **Piège n°2** : utiliser l'étiquette `latest`. **Copie fautive :** `image: boutique:latest`. **Diagnostic :** deux nœuds lancent deux versions différentes. **Correction :** un numéro précis, jamais réutilisé.

> **Piège n°3** : copier tout le code avant d'installer. **Copie fautive :** `COPY . .` puis `RUN pip install`. **Diagnostic :** une virgule changée réinstalle toutes les bibliothèques. **Correction :** la liste des bibliothèques d'abord.

> **Piège n°4** : oublier la mémoire. **Copie fautive :** « Je ne mets pas de limite, on verra. » **Diagnostic :** une fuite dans un conteneur étouffe tout le nœud. **Correction :** une demande et une limite, tirées des mesures.

> **Piège n°5** : installer Kubernetes pour un petit site. **Copie fautive :** « Tout le monde l'utilise. » **Diagnostic :** deux personnes passent leur temps à l'entretenir. **Correction :** une plateforme gérée, ou Docker Compose sur une machine.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Conteneur ou machine virtuelle ?

**Difficulté : 1/5**

**Énoncé.** Choisissez et justifiez :

1. lancer 20 copies du même site sous Linux ;
2. faire tourner un vieux logiciel Windows sur un serveur Linux ;
3. exécuter des programmes envoyés par des inconnus.

**Solution**

1. **Des conteneurs.** Ils partagent le noyau et démarrent vite.
2. **Une machine virtuelle.** Il faut un autre noyau.
3. **Une machine virtuelle**, au moins autour des conteneurs. Une faille du noyau partagé toucherait tous les autres.

## Exercice 2 — Réserver et plafonner

**Difficulté : 2/5**

**Énoncé.** Une copie demande 512 Mo et sa limite est de 1 Go (1 024 Mo). On en lance trois.

1. Quelle mémoire est réservée ? Quelle mémoire peuvent-elles prendre au maximum ?
2. Un nœud a 2 Go libres. Les trois copies y tiennent-elles ? Quel est le risque ?
3. Une copie atteint 1 100 Mo. Que se passe-t-il ?

**Solution**

1. **1,5 Go réservés, 3 Go au plus.** $3 \times 512 = 1\,536$ Mo, et $3 \times 1\,024 = 3\,072$ Mo.
2. **Oui**, car Kubernetes regarde les demandes. Si les trois grossissent ensemble, le nœud manque de mémoire.
3. **Elle est arrêtée**, puis redémarrée. On cherche alors une fuite, ou on relève la limite si le besoin est réel.

## Exercice 3 — Le pic de midi

**Difficulté : 2/5**

**Énoncé.** Il faut cinq copies de plus. Une machine virtuelle démarre en 2 min. Un conteneur démarre en 2 s, mais le nœud doit d'abord télécharger une image de 300 Mo, à 100 Mo/s.

1. Combien de temps faut-il dans chaque cas, si tout se lance en même temps ?
2. L'image passe à 60 Mo. Que gagne-t-on ?
3. Aucun nœud n'a de place. Que devient le calcul ?

**Solution**

1. **2 min contre 5 s.** Pour le conteneur : 3 s de téléchargement, puis 2 s.
2. **2,4 s.** Le téléchargement dure 0,6 s au lieu de 3 s.
3. **Il faut attendre un nouveau nœud**, donc une machine virtuelle : on retrouve les 2 min. On garde un peu de place d'avance.

## Exercice 4 — Combien de copies ?

**Difficulté : 3/5**

**Énoncé.** On vise une charge de 60 %. Quatre copies tournent à 90 %.

1. Combien de copies l'autoscaler demande-t-il ?
2. Quelle sera leur charge ?
3. Le soir, six copies tournent à 35 %. Combien en reste-t-il ?
4. Pourquoi attendre quelques minutes avant de réduire ?

**Solution**

1. **6 copies.** $4 \times 90/60 = 6$.
2. **60 %.** $4 \times 90/6 = 60$.
3. **4 copies.** $6 \times 35/60 = 3{,}5$, arrondi à 4.
4. **La charge peut remonter aussitôt.** Kubernetes attend 5 min par défaut avant de réduire. Cela évite d'arrêter une copie pour la relancer juste après.

## Exercice 5 — La sonde trop curieuse

**Difficulté : 3/5**

**Énoncé.** La sonde de vie du site appelle une page qui lit la base de données. La base est arrêtée 3 min pour une mise à jour.

1. Que fait Kubernetes ?
2. Que voit un visiteur, même pour les pages qui n'ont pas besoin de la base ?
3. Proposez deux sondes mieux choisies.

**Solution**

1. **Il redémarre toutes les copies, encore et encore.** Chaque redémarrage échoue à son tour, et l'attente entre deux essais s'allonge.
2. **Une erreur partout.** Le site entier est coupé à cause d'une dépendance.
3. **La vie :** une page qui répond « présent », sans rien appeler. **La disponibilité :** une page qui vérifie seulement ce qui est indispensable pour servir une demande.

## Exercice 6 — Ranger les copies

**Difficulté : 4/5**

**Énoncé.** Trois nœuds offrent 8 Go chacun. Une copie demande 3 Go.

1. Combien de copies tiennent en tout ? Quelle place est perdue ?
2. Combien de copies peut-on accepter si le groupe doit survivre à la perte d'un nœud ?
3. On ramène la demande à 2,6 Go après mesure. Reprenez les deux calculs.

**Solution**

1. **6 copies.** Deux par nœud, car $\lfloor 8/3 \rfloor = 2$. Il reste 2 Go par nœud, soit 6 Go perdus sur 24.
2. **4 copies.** Les deux nœuds restants en portent $2 \times 2$.
3. **9 copies, et 6 avec la réserve.** $\lfloor 8/2{,}6 \rfloor = 3$. Une demande mesurée de près, au lieu d'être arrondie, gagne la moitié de places en plus.

```python run
def capacity(nodes, node_gb, copy_gb):
    """Copies that fit now, and with one node lost."""
    per_node = int(node_gb // copy_gb)
    lost = nodes * (node_gb - per_node * copy_gb)
    return nodes * per_node, (nodes - 1) * per_node, lost


for copy_gb in (3, 2.6):
    total, safe, lost = capacity(3, 8, copy_gb)
    print(f"{copy_gb} Go".replace(".", ","), ":", total, "copies,",
          safe, "avec une réserve,",
          f"{lost:.1f} Go perdus".replace(".", ","))
```

## Exercice 7 — L'ordre qui fait gagner du temps (exercice pivot : espérance)

**Difficulté : 5/5**

**Énoncé.** Une image se fabrique en deux étapes : installer les bibliothèques (120 s) et copier le code (10 s). Quand une étape change, on la refait, **ainsi que toutes les suivantes**. Sur 100 modifications, 5 touchent les bibliothèques et toutes touchent le code.

**Rappel.** Le cours [probabilités](../../mathematiques/fil-4-statistiques/probabilites-simples.md) définit l'espérance : la moyenne des valeurs, chacune pondérée par sa probabilité.

1. Quelle est la durée moyenne si l'on copie le code en premier ?
2. Et si l'on installe les bibliothèques en premier ?
3. Démontrez la règle générale pour deux étapes indépendantes.
4. Ajoutez une troisième étape : le système, 60 s, modifié une fois sur 100. Quel ordre choisir ?

**Solution**

1. **130 s.** Le code change toujours, donc tout est refait.
2. **16 s.** On refait toujours le code : 10 s. On refait les bibliothèques 5 fois sur 100 : $0{,}05 \times 120 = 6$ s.

::: demonstration

**Données.** Deux étapes $A$ et $B$ durent $t_A$ et $t_B$. Elles changent avec les probabilités $p_A$ et $p_B$, de façon indépendante. L'étape du dessous est refaite si elle change. Celle du dessus est refaite si l'une des deux change.

**On cherche.** Quand vaut-il mieux placer $A$ en dessous ?

**Raisonnement.** Démonstration directe : on calcule la durée moyenne de chaque ordre, puis on compare.

:::: calcul Comparer les deux ordres
- [3] L'une au moins change avec la probabilité $q = p_A + p_B - p_A\,p_B$.
- [3] Avec $A$ en dessous : $T_{AB} = p_A\,t_A + q\,t_B$.
- [3] Avec $B$ en dessous : $T_{BA} = p_B\,t_B + q\,t_A$.
- [4] On soustrait : $T_{AB} - T_{BA} = (p_A - q)\,t_A + (q - p_B)\,t_B$.
- [4] Or $q - p_A = p_B\,(1 - p_A)$ et $q - p_B = p_A\,(1 - p_B)$.
- [1] L'ordre « $A$ en dessous » gagne donc si :

  $$p_A\,(1 - p_B)\,t_B < p_B\,(1 - p_A)\,t_A$$

::::

**Conclusion.** On place en dessous l'étape qui change rarement et qui dure longtemps. Les deux membres sont des durées, en secondes.

:::

3. **Avec les nombres.** $A$ = bibliothèques, $B$ = code : $0{,}05 \times 0 \times 10 = 0$ s à gauche, $1 \times 0{,}95 \times 120 = 114$ s à droite. L'écart de 114 s est bien celui des questions 1 et 2.

4. **Système, bibliothèques, code.** On compare le système et les bibliothèques : $0{,}01 \times 0{,}95 \times 120 = 1{,}14$ et $0{,}05 \times 0{,}99 \times 60 = 2{,}97$. Le système va donc en dessous. La durée moyenne vaut $0{,}6 + 7{,}1 + 10 = 17{,}7$ s.

![Durée moyenne de fabrication : 130 secondes avec le code en premier, 16 secondes avec les bibliothèques en premier](img/cont-ex-ordre.svg)

**Sur le graphe.**

- **Barre rouge.** Les bibliothèques sont réinstallées à chaque virgule.
- **Barre verte.** Elles le sont une fois sur vingt.
- **Interprétation.** Deux lignes échangées divisent l'attente moyenne par huit.

```python run
from itertools import permutations

STEPS = {"système": (0.01, 60), "bibliothèques": (0.05, 120),
         "code": (1.0, 10)}


def average_build(order):
    """Mean duration: a step is redone if it, or one below, changes."""
    unchanged, total = 1.0, 0.0
    for name in order:
        chance, seconds = STEPS[name]
        unchanged *= 1 - chance
        total += (1 - unchanged) * seconds
    return total


for order in sorted(permutations(STEPS), key=average_build):
    print(f"{average_build(order):6.1f} s".replace(".", ","),
          " puis ".join(order))
two = [average_build(o) for o in (("bibliothèques", "code"),
                                  ("code", "bibliothèques"))]
print("deux étapes :", *(f"{t:.0f} s" for t in two))
```

**Ce que cela représente.**

- **Données.** Des durées $t$ et des probabilités de changement $p$.
- **Méthode.** On calcule $T_{AB} = p_A\,t_A + q\,t_B$, puis $T_{BA}$, et on garde la plus petite.
- **Résultat.** $T_{AB} = 16$ s au lieu de $T_{BA} = 130$ s.
- **Interprétation.** Le stable en bas, le changeant en haut : la règle vaut pour toute mémoire d'étapes déjà faites.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que partagent les conteneurs d'une même machine ?
2. Pourquoi copier la liste des bibliothèques avant le code ?
3. Quatre copies tournent à 75 % et l'on vise 50 %. Combien en faut-il ?
4. Quelle différence y a-t-il entre la sonde de vie et la sonde de disponibilité ?
5. Un hôte porte 15 machines virtuelles. Comment calcule-t-on ce nombre, et quel cours l'explique ?

**Solution**

1. **Le noyau du système.** À revoir : [La boîte repas](#la-boite-repas).
2. **Pour ne pas les réinstaller à chaque modification.** À revoir : [Écrire une image légère](#ecrire-une-image-legere).
3. **6 copies.** À revoir : [Ajuster le nombre de copies](#ajuster-le-nombre-de-copies).
4. **La première redémarre, la seconde retire du trafic.** À revoir : [Vérifier la santé](#verifier-la-sante).
5. **On prend la ressource qui manque la première, en gardant une réserve.** À revoir : [virtualisation et cloud](virtualisation-et-cloud.md).

## L'essentiel

- Une image contient le programme et tout ce dont il a besoin.
- Les couches stables vont en bas, le code en haut.
- Les données vivent hors du conteneur.
- On décrit l'état voulu, Kubernetes corrige l'écart.
- Chaque copie a une demande, une limite et deux sondes.
- Deux formules :
  - $\boldsymbol{n' = \left\lceil n\,\dfrac{u}{u^*} \right\rceil}$ pour le nombre de copies
  - $\boldsymbol{p_A\,(1 - p_B)\,t_B < p_B\,(1 - p_A)\,t_A}$ pour placer $A$ en dessous
- Image mentale : la boîte repas et le chef de salle. L'un prépare des portions identiques, l'autre remplace celles qui manquent.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Livrer la même chose partout | une image avec un numéro précis | L'image et ses couches |
| Fabriquer plus vite | les étapes stables d'abord | Exercice 7 |
| Garder des fichiers | un volume | Garder les données ailleurs |
| Tenir un pic | l'autoscaler, avec une charge visée | Ajuster le nombre de copies |
| Mettre à jour sans coupure | une copie de plus, puis une de moins | Exemple travaillé |
| Éviter les redémarrages en boucle | une sonde de vie très simple | Exercice 5 |

# Ressources et liens

## Sources du cours

- [Kubernetes, vue d'ensemble](https://kubernetes.io/fr/docs/concepts/overview/) et [déploiements](https://kubernetes.io/fr/docs/concepts/workloads/controllers/deployment/) : l'état voulu et le remplacement progressif.
- [Kubernetes, ajuster le nombre de copies](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) : la formule, la tolérance et l'attente avant de réduire.
- [Docker, utiliser les couches déjà faites](https://docs.docker.com/build/cache/) et [bonnes pratiques](https://docs.docker.com/build/building/best-practices/).
- [Edward Lazowska et ses coauteurs, *Quantitative System Performance*, université de Washington, 1984](https://homes.cs.washington.edu/~lazowska/qsp/) : charge, débit et nombre de serveurs.
- [Noyau Linux, groupes de contrôle](https://docs.kernel.org/admin-guide/cgroup-v2.html) : limiter la mémoire et le processeur.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Kubernetes, demandes et limites de ressources](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) : les unités et les effets d'un dépassement.
- [Vidéos : Docker et Kubernetes (YouTube)](https://www.youtube.com/results?search_query=docker+kubernetes+cours+debutant)
