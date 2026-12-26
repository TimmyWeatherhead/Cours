---
id: Timmy-INF-ARC-VIRT-001
titre: Virtualisation et cloud, partager des machines et payer à l'usage
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, architecture, virtualisation, machine virtuelle, conteneur, cloud, hébergement, énergie]
metiers: [Applications métier]
ordre: 1
resume: Dix serveurs tournent jour et nuit et travaillent à peine. La virtualisation les regroupe sur deux machines, et le cloud permet de louer la puissance à l'heure. Ce cours montre comment une machine en contient plusieurs, qui s'occupe de quoi chez un hébergeur, et à partir de combien d'heures la location coûte plus cher qu'un abonnement.
---

> **Fil rouge Architecture des applications** · **Vient de** : [architecture matérielle et système d'exploitation](../../lycee/informatique-premiere/08-architecture-materielle-os.md), [HTTP et API REST](../developpement-web/http-api-rest.md) · **Sert à** : [architecture en trois couches](architecture-trois-couches.md), [conteneurs et Kubernetes](conteneurs-kubernetes.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · apprentissage critique « AC23.02 : Utiliser des serveurs et des services réseaux virtualisés » ; approfondi en BAC+3 par la ressource R6.Deploi.06 « Cloud computing »

**À la fin de ce cours, vous saurez :**

- dire qui s'occupe de quoi selon le service loué (exercice 1) ;
- estimer la consommation d'un serveur (exercice 2) ;
- traduire un taux de disponibilité en minutes d'arrêt (exercice 3) ;
- compter les machines virtuelles qui tiennent sur un serveur (exercice 4) ;
- lire une facture, choisir un hébergement et trouver un seuil de prix (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une machine qui en contient plusieurs

La boutique en ligne « Chez Timmy » possède dix serveurs : un pour le site, un pour la base de données, un pour les courriels, et ainsi de suite. Chacun travaille moins de 10 % du temps. Tous restent allumés.

La **virtualisation** découpe un ordinateur réel en plusieurs ordinateurs simulés. Chacun s'appelle une **machine virtuelle**, en abrégé VM (*virtual machine*). Il a son système d'exploitation, sa mémoire et son disque. Un logiciel, l'**hyperviseur**, distribue le processeur et la mémoire entre les VM et les sépare.

![Trois empilements : application directement sur le serveur, machines virtuelles au-dessus d'un hyperviseur, conteneurs qui partagent le noyau](img/virt-couches.svg)

**Sur le schéma.**

- **À gauche.** Un serveur, un système, des applications qui partagent tout.
- **Au milieu.** Chaque VM embarque son propre système.
- **À droite.** Les conteneurs partagent le noyau du système : ils sont plus légers.
- **Interprétation.** Plus on partage, plus on gagne de place. Plus on sépare, mieux on isole.

::: facile
1 gros ordinateur peut en contenir plusieurs petits.
Chaque petit ordinateur croit être seul.
Un logiciel partage la machine entre eux.
:::

## Louer au lieu d'acheter

Le **cloud** (« nuage ») est la location de machines, de stockage ou de logiciels par le réseau. L'institut américain des normes, le NIST, le reconnaît à cinq traits :

- on se sert soi-même, sans appeler personne ;
- on y accède par le réseau ;
- les machines du fournisseur sont partagées entre les clients ;
- on agrandit et on réduit très vite ;
- l'usage est mesuré, et souvent facturé ainsi.

Un serveur loué au mois, livré en trois jours, ne remplit donc pas tous ces critères.

::: facile
Le cloud, ce sont des ordinateurs loués.
Ils se trouvent dans un grand bâtiment.
On paie selon le temps utilisé.
:::

## Qui s'occupe de quoi ?

Trois formules se partagent le travail entre le client et le fournisseur.

![Tableau des tâches : le fournisseur gère le matériel en IaaS, le système en plus en PaaS, et tout sauf les données en SaaS](img/virt-modeles.svg)

**Sur le schéma.**

- **IaaS.** *Infrastructure as a Service* : on loue une VM nue. On installe et on met à jour tout le reste.
- **PaaS.** *Platform as a Service* : on dépose son programme. Le fournisseur gère le système.
- **SaaS.** *Software as a Service* : on utilise un logiciel fini, comme une messagerie.
- **Interprétation.** Les données et les droits d'accès restent toujours à la charge du client.

::: facile
On peut louer une machine vide.
On peut louer une machine prête à l'emploi.
On peut louer un logiciel fini.
Vos données restent toujours sous votre responsabilité.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| hôte | machine réelle qui porte des VM | un serveur de 32 cœurs |
| hyperviseur | logiciel qui crée et sépare les VM | KVM, Hyper-V, ESXi |
| vCPU | part de processeur donnée à une VM | 4 vCPU |
| consolidation | regrouper des charges sur moins d'hôtes | 10 serveurs vers 2 |
| élasticité | suivre la demande en louant plus ou moins | 2 VM la nuit, 8 le soir |
| cloud privé, public, hybride | réservé, partagé, ou les deux | paie en privé, site en public |

::: facile
Hôte : la vraie machine.
vCPU : un morceau de processeur.
Élasticité : louer plus quand il y a du monde.
:::

# Les règles et les outils

## Un serveur au repos consomme déjà

Un serveur allumé qui ne fait rien consomme souvent près de la moitié de son maximum. Un modèle simple décrit bien sa puissance. On note $P_0$ la puissance au repos, $P_{\max}$ la puissance à pleine charge et $u$ la charge, entre 0 et 1 :

$$P(u) = P_0 + (P_{\max} - P_0)\,u$$

Regrouper $M$ serveurs peu chargés sur $m$ serveurs identiques garde le même travail total. On économise alors la puissance au repos des machines éteintes :

$$\Delta P = (M - m)\,P_0$$

::: demonstration Ce que rapporte une consolidation

**Données.** $M$ serveurs identiques suivent le modèle $P(u) = P_0 + (P_{\max} - P_0)\,u$. Leurs charges sont $u_1, \dots, u_M$. On les remplace par $m$ de ces serveurs, qui portent la même charge totale $U = u_1 + \dots + u_M$, avec $U \le m$.

**On cherche.** L'économie de puissance $\Delta P$.

**Raisonnement.** Démonstration directe : on additionne les puissances avant, puis après, et on soustrait.

:::: calcul Additionner puis soustraire
- [3] Avant, la somme vaut $M\,P_0 + (P_{\max} - P_0)\,U$.
- [3] Après, il reste $m$ machines pour la même charge : $m\,P_0 + (P_{\max} - P_0)\,U$.
- [4] On soustrait. Le terme qui contient $U$ disparaît.
- [1] Il reste :

  $$\Delta P = (M - m)\,P_0$$

::::

**Conclusion.** L'économie vaut $(M - m)\,P_0$, en watts. Elle dépend du nombre de machines éteintes, et non de la charge.

**Source.** [Chaima Ghribi, *Energy efficient resource allocation in cloud computing environments*, thèse, Télécom SudParis, 2014](https://theses.hal.science/tel-01149701/file/TheseGHRIBIChaima.pdf).

:::

Le modèle néglige la climatisation et le réseau. Il suppose aussi que les machines vides sont vraiment éteintes.

## Remplir un hôte sans l'étouffer

Deux ressources limitent le nombre de VM : la mémoire et le processeur.

- **La mémoire se partage mal.** On additionne les besoins, sans dépasser la capacité.
- **Le processeur se partage bien.** Des VM souvent au repos se prêtent les cœurs. On promet couramment 2 à 4 vCPU par cœur réel, à vérifier par la mesure.
- **Il faut une marge.** Si un hôte tombe, les autres doivent accueillir ses VM.

Le plus petit des deux nombres l'emporte. L'exercice 4 fait ce calcul.

## Lire une promesse de disponibilité

Un **SLA** (*Service Level Agreement*, engagement de niveau de service) promet un taux $D$ de disponibilité. La durée d'arrêt tolérée sur une période $T$ est :

$$t_{\text{arrêt}} = (1 - D)\,T$$

::: demonstration La durée d'arrêt tolérée

**Données.** Sur une période $T$, le service marche pendant $t_{\text{marche}}$ et s'arrête pendant $t_{\text{arrêt}}$. La disponibilité est $D = \dfrac{t_{\text{marche}}}{T}$.

**On cherche.** La durée $t_{\text{arrêt}}$, en fonction de $D$ et de $T$.

**Raisonnement.** Démonstration directe : les deux durées remplissent toute la période.

:::: calcul Isoler la durée d'arrêt
- [3] La période se partage en deux : $t_{\text{marche}} + t_{\text{arrêt}} = T$.
- [4] La définition donne $t_{\text{marche}} = D\,T$.
- [1] Donc :

  $$t_{\text{arrêt}} = T - D\,T = (1 - D)\,T$$

::::

**Conclusion.** L'arrêt toléré est $(1 - D)\,T$, dans l'unité de $T$ : des minutes, par exemple.

**Source.** [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, chapitre 8, MIT, 2009](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/).

:::

Lisez aussi les petites lignes : période de calcul, maintenances exclues, dédommagement. Un remboursement de 10 % de la facture ne couvre pas une journée de ventes perdue.

## Mettre à l'abri

L'hyperviseur sépare les VM, mais une erreur de réglage ouvre vite la porte. Trois gestes évitent la plupart des incidents :

- fermer tous les accès réseau, puis ouvrir seulement les ports utiles ;
- donner à chaque personne les droits de son travail, avec une double vérification à la connexion ;
- garder une [sauvegarde](../bases-de-donnees/sauvegarder-dimensionner.md) hors du compte principal.

Pour des données personnelles, on vérifie aussi le pays où elles sont stockées et la loi qui s'applique au fournisseur.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Virtualisation et cloud<br/>(BAC+2)"] --> B["Trois couches<br/>(BAC+2)"]
    B --> C["Conteneurs et Kubernetes<br/>(BAC+3)"]
    C --> D["Montée en charge<br/>(BAC+3)"]
```

Une fois les machines virtuelles comprises, on y range l'application par [couches](architecture-trois-couches.md). Les [conteneurs](conteneurs-kubernetes.md) reprennent l'idée de séparation, en plus léger.

# Exemple travaillé

**Que gagne la boutique à regrouper ses dix serveurs ?** Chaque serveur consomme 120 W au repos et 250 W à pleine charge. Chacun est chargé à 8 %. L'électricité coûte 0,20 € par kilowattheure (kWh) dans cet exemple.

**Étape 1, la puissance actuelle.** Un serveur consomme $120 + 130 \times 0{,}08 = 130{,}4$ W. Les dix consomment 1 304 W.

**Étape 2, la charge totale.** $10 \times 8\ \% = 80\ \%$ d'un serveur. Un seul suffirait en théorie. On en garde deux, chargés à 40 % : si l'un tombe, l'autre porte tout.

**Étape 3, la nouvelle puissance.** Un serveur consomme $120 + 130 \times 0{,}40 = 172$ W. Les deux consomment 344 W.

**Étape 4, l'économie.** $1\,304 - 344 = 960$ W. La formule donne la même valeur : $(10 - 2) \times 120 = 960$ W. Sur une année de 8 760 h, cela fait 8 410 kWh, soit environ 1 682 €.

![Puissance avant et après : dix serveurs à 1304 watts, dont 1200 au repos, puis deux serveurs à 344 watts, dont 240 au repos](img/virt-puissance.svg)

**Sur le graphe.**

- **Partie rouge.** La puissance au repos, payée sans rien produire.
- **Partie bleue.** La puissance du travail, la même dans les deux cas : 104 W.
- **Interprétation.** On économise en éteignant des machines, pas en les faisant travailler moins.

```python run
IDLE_W, FULL_W = 120, 250
PRICE_EUR, HOURS = 0.20, 8760


def power(load):
    """Electrical power of one server for a load from 0 to 1."""
    return IDLE_W + (FULL_W - IDLE_W) * load


def shown(value, digits=0):
    text = f"{value:,.{digits}f}"
    return text.replace(",", " ").replace(".", ",")


total_load = 10 * 0.08
before = 10 * power(0.08)
for hosts in (1, 2, 3):
    after = hosts * power(total_load / hosts)
    saved = before - after
    euros = saved * HOURS / 1000 * PRICE_EUR
    print(hosts, "hôte(s) :", shown(after), "W, gain",
          shown(saved), "W, soit", shown(euros), "€ par an")
```

# Pièges classiques

> **Piège classique** : croire qu'un serveur au repos ne coûte rien. **Copie fautive :** « Il ne fait rien, donc il ne consomme rien. » **Diagnostic :** la puissance au repos atteint souvent la moitié du maximum. **Correction :** regrouper, puis éteindre.

> **Piège n°2** : confondre haute disponibilité et sauvegarde. **Copie fautive :** « Mes données sont dans le cloud, elles sont sauvegardées. » **Diagnostic :** un effacement par erreur se recopie partout. **Correction :** une sauvegarde séparée, et une restauration essayée.

> **Piège n°3** : oublier les machines de test. **Copie fautive :** « Je l'éteindrai lundi. » **Diagnostic :** une VM louée à l'heure facture aussi la nuit et le week-end. **Correction :** un arrêt automatique et une alerte de budget.

> **Piège n°4** : remplir les hôtes à ras bord. **Copie fautive :** « 100 % d'occupation, c'est rentable. » **Diagnostic :** au premier hôte en panne, ses VM n'ont plus de place. **Correction :** garder la place d'un hôte entier.

> **Piège n°5** : laisser la sécurité au fournisseur. **Copie fautive :** « C'est dans le cloud, ils s'en occupent. » **Diagnostic :** il protège le bâtiment et l'hyperviseur, pas vos mots de passe. **Correction :** lire le partage des tâches, puis fermer les accès inutiles.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui fait la mise à jour ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque situation, donnez la formule (IaaS, PaaS ou SaaS), puis dites qui installe les correctifs du système d'exploitation.

1. L'équipe loue une VM Linux et y installe PostgreSQL.
2. L'équipe dépose son code Python ; la plateforme le lance.
3. Le service comptable ouvre un logiciel de facturation dans son navigateur.

**Solution**

1. **IaaS.** L'équipe installe les correctifs, du système comme de PostgreSQL.
2. **PaaS.** Le fournisseur s'occupe du système. L'équipe met à jour ses propres bibliothèques.
3. **SaaS.** Le fournisseur s'occupe de tout le logiciel. Le service comptable gère les comptes de ses utilisateurs.

## Exercice 2 — Le serveur sous le bureau

**Difficulté : 2/5**

**Énoncé.** Un serveur consomme en moyenne 250 W, jour et nuit. Le kilowattheure coûte 0,21 €.

1. Quelle énergie consomme-t-il en 30 jours ?
2. Combien coûte-t-elle ?
3. On l'éteint de 20 h à 8 h. Quelle est la nouvelle facture ?

**Solution**

1. **180 kWh.** $30 \times 24 = 720$ h, puis $0{,}250 \times 720 = 180$ kWh.
2. **37,80 €.** $180 \times 0{,}21 = 37{,}80$.
3. **18,90 €.** Il s'arrête 12 h sur 24, donc la moitié du temps.

**Un contrôle.** On convertit 250 W en 0,250 kW avant de multiplier par des heures. Sans cela, le résultat est mille fois trop grand.

## Exercice 3 — Trois neuf ou quatre neuf ?

**Difficulté : 2/5**

**Énoncé.** Un hébergeur propose 99,9 % de disponibilité par mois. Un concurrent propose 99,99 %.

1. Combien de minutes d'arrêt chacun s'autorise-t-il sur 30 jours ?
2. Et le premier, sur une année de 365 jours ?
3. La boutique est en panne une heure un samedi. Le premier contrat est-il respecté ?

**Solution**

1. **43,2 min et 4,32 min.** Un mois compte $30 \times 24 \times 60 = 43\,200$ min. On multiplie par 0,001, puis par 0,0001.
2. **8,76 h.** $0{,}001 \times 8\,760 = 8{,}76$.
3. **Non.** 60 min dépassent 43,2 min. Le contrat prévoit souvent un avoir sur la facture suivante, à demander soi-même.

## Exercice 4 — Combien de VM par hôte ?

**Difficulté : 3/5**

**Énoncé.** Un hôte possède 32 cœurs et 128 Go de mémoire. L'hyperviseur garde 8 Go. Chaque VM demande 4 vCPU et 8 Go. On accepte 3 vCPU par cœur réel.

1. Combien de VM la mémoire permet-elle ? Et le processeur ?
2. Combien de VM place-t-on sur cet hôte ?
3. Trois hôtes identiques forment un groupe. Combien de VM peut-on accepter, si le groupe doit survivre à la perte d'un hôte ?

**Solution**

1. **15 par la mémoire :** $(128 - 8)/8 = 15$. **24 par le processeur :** $32 \times 3/4 = 24$.
2. **15 VM.** La mémoire manque la première.
3. **30 VM.** Deux hôtes doivent pouvoir tout porter : $2 \times 15 = 30$. En temps normal, chaque hôte porte donc 10 VM et garde un tiers de sa place.

**À retenir.** Avec $n$ hôtes, on remplit au plus la part $(n - 1)/n$. Un groupe plus grand gaspille donc moins de place.

## Exercice 5 — La facture surprise

**Difficulté : 3/5**

**Énoncé.** La facture du mois affiche ces lignes :

| Ligne | Quantité | Prix unitaire |
|---|---|---|
| VM de test | 4 VM pendant 730 h | 0,08 € par heure |
| Disques sans VM | 500 Go | 0,05 € par Go |
| Données sorties vers Internet | 2 000 Go | 0,08 € par Go |

1. Calculez chaque ligne et le total.
2. Les tests ont lieu 220 h par mois. Combien économise un arrêt automatique ?
3. Que faire des deux autres lignes ?

**Solution**

1. **233,60 €, 25 € et 160 €**, soit 418,60 €.
2. **163,20 €.** Quatre VM pendant 220 h coûtent $4 \times 220 \times 0{,}08 = 70{,}40$ €. L'écart vaut $233{,}60 - 70{,}40 = 163{,}20$ €.
3. **Les disques :** vérifier qu'ils ne servent plus, garder une sauvegarde si besoin, puis les supprimer. **Les données sorties :** réduire le poids des images et les confier à un réseau de diffusion, comme l'explique la [montée en charge](monter-en-charge.md).

## Exercice 6 — Trois besoins, trois réponses

**Difficulté : 4/5**

**Énoncé.** Choisissez un hébergement et justifiez en deux phrases.

1. Une billetterie reçoit 50 fois plus de visiteurs pendant deux jours par an.
2. Une machine d'atelier doit recevoir ses ordres en moins de 10 ms, même sans Internet.
3. Une association de cinq personnes veut une messagerie et un agenda partagés.

**Solution**

1. **Cloud public, en IaaS ou en PaaS.** On loue beaucoup de machines pendant deux jours, puis on les rend. Acheter pour la pointe laisserait le matériel dormir le reste de l'année.
2. **Un ordinateur sur place.** Le trajet vers un centre lointain prend déjà plusieurs millisecondes, et la liaison peut se couper. Le cloud peut recevoir une copie des mesures pour les bilans.
3. **Un SaaS.** Personne n'a le temps de maintenir un serveur de messagerie. On vérifie le lieu de stockage et la façon de récupérer ses données en cas de départ.

**La méthode.** On regarde dans l'ordre : le délai exigé, les données, la forme de la demande, puis les bras disponibles. Le prix vient ensuite, entre les solutions qui restent.

## Exercice 7 — À l'heure ou au mois ? (exercice pivot : fonctions affines)

**Difficulté : 5/5**

**Énoncé.** Trois offres existent pour la même VM. On l'utilise $t$ heures par mois, avec $0 \le t \le 730$.

| Offre | Part fixe par mois | Prix par heure |
|---|---|---|
| A, à l'heure | 0 € | 0,08 € |
| B, mixte | 15 € | 0,03 € |
| C, abonnement | 35 € | 0 € |

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) définit la fonction affine $f(t) = a\,t + b$.

1. Écrivez le coût mensuel de chaque offre.
2. Démontrez la formule du seuil entre deux offres affines.
3. Donnez l'offre la moins chère selon $t$.
4. La VM de test tourne 220 h, le site 730 h et un serveur de calcul 500 h. Quel est le meilleur total ?

**Solution**

1. $A(t) = 0{,}08\,t$ ; $B(t) = 15 + 0{,}03\,t$ ; $C(t) = 35$, en euros.

::: demonstration

**Données.** Deux offres : $f(t) = a\,t + b$ et $g(t) = a'\,t + b'$, avec $a > a'$ et $b < b'$. L'offre $f$ a la plus petite part fixe et le plus grand prix horaire.

**On cherche.** La durée $t^*$ à partir de laquelle $g$ devient moins chère.

**Raisonnement.** Démonstration directe : on étudie le signe de la différence $f(t) - g(t)$.

:::: calcul Étudier la différence
- [3] La différence vaut $f(t) - g(t) = (a - a')\,t - (b' - b)$.
- [4] Comme $a - a' > 0$, elle augmente avec $t$.
- [4] Elle s'annule quand $(a - a')\,t = b' - b$. On divise par $a - a'$, qui n'est pas nul.
- [1] On obtient :

  $$t^* = \frac{b' - b}{a - a'}$$

::::

**Conclusion.** Avant $t^*$, l'offre $f$ coûte moins ; après, l'offre $g$ coûte moins. Le seuil est en heures : des euros divisés par des euros par heure.

:::

2. **Les seuils.** Entre A et B : $15/0{,}05 = 300$ h. Entre B et C : $20/0{,}03 \approx 667$ h. Entre A et C : $35/0{,}08 = 437{,}5$ h, mais B est déjà meilleure à cet endroit.

3. **A jusqu'à 300 h, B de 300 h à 667 h, C au-delà.**

![Coût mensuel des trois offres selon les heures ; la moins chère est A jusqu'à 300 heures, puis B jusqu'à 667 heures, puis C](img/virt-ex-cout.svg)

**Sur le graphe.**

- **Droite orange.** Elle part de zéro et monte vite.
- **Droite bleue.** Elle part de 15 € et monte doucement.
- **Droite verte.** Elle reste à 35 €.
- **Interprétation.** Le meilleur choix suit toujours la ligne la plus basse. Il change à chaque croisement.

4. **82,60 €.** Le test : A, 17,60 €. Le calcul : B, $15 + 0{,}03 \times 500 = 30$ €. Le site : C, 35 €. Prendre l'offre A partout coûterait $1\,450 \times 0{,}08 = 116$ €.

```python run
OFFERS = {"A": (0, 0.08), "B": (15, 0.03), "C": (35, 0)}


def cost(offer, hours):
    fixed, hourly = OFFERS[offer]
    return fixed + hourly * hours


def threshold(first, second):
    """Hours from which the second offer is cheaper."""
    (b, a), (b2, a2) = OFFERS[first], OFFERS[second]
    return (b2 - b) / (a - a2)


def shown(value):
    return f"{value:.2f}".replace(".", ",")


for pair in (("A", "B"), ("B", "C"), ("A", "C")):
    print("seuil", *pair, ":", shown(threshold(*pair)), "h")
total = 0
for name, hours in (("test", 220), ("calcul", 500), ("site", 730)):
    best = min(OFFERS, key=lambda offer: cost(offer, hours))
    total += cost(best, hours)
    print(name, ":", best, shown(cost(best, hours)), "€")
print("total :", shown(total), "€")
```

**Ce que cela représente.**

- **Données.** Des parts fixes $b$ et des prix horaires $a$.
- **Méthode.** On calcule $t^* = (b' - b)/(a - a')$ pour chaque croisement.
- **Résultat.** $t^* = 300$ h entre A et B, $t^* \approx 667$ h entre B et C.
- **Interprétation.** La location à l'heure convient à ce qui dort souvent, l'abonnement à ce qui tourne toujours.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait un hyperviseur ?
2. Quelle différence y a-t-il entre une VM et un conteneur ?
3. En PaaS, de quoi le client reste-t-il responsable ?
4. D'où vient l'économie d'énergie d'une consolidation ?
5. Un collègue supprime une table par erreur. La haute disponibilité du cloud vous sauve-t-elle, et quel cours l'explique ?

**Solution**

1. **Il partage une machine réelle entre plusieurs VM et les sépare.** À revoir : [Une machine qui en contient plusieurs](#une-machine-qui-en-contient-plusieurs).
2. **La VM a son propre système ; le conteneur partage le noyau de l'hôte.** À revoir : [Une machine qui en contient plusieurs](#une-machine-qui-en-contient-plusieurs).
3. **De son programme, de ses données et des droits d'accès.** À revoir : [Qui s'occupe de quoi ?](#qui-s-occupe-de-quoi).
4. **Des machines éteintes, qui ne consomment plus leur puissance au repos.** À revoir : [Un serveur au repos consomme déjà](#un-serveur-au-repos-consomme-deja).
5. **Non, il faut une sauvegarde.** À revoir : [sauvegarder et dimensionner](../bases-de-donnees/sauvegarder-dimensionner.md).

## L'essentiel

- Un hyperviseur partage une machine entre plusieurs VM.
- Le cloud se loue seul, par le réseau, et se paie à l'usage.
- Les données et les droits restent au client, quelle que soit la formule.
- On garde toujours la place d'un hôte en panne.
- On éteint ce qui ne sert pas, automatiquement.
- Trois formules :
  - $\boldsymbol{\Delta P = (M - m)\,P_0}$ pour l'économie d'une consolidation
  - $\boldsymbol{t_{\text{arrêt}} = (1 - D)\,T}$ pour l'arrêt toléré
  - $\boldsymbol{t^* = \dfrac{b' - b}{a - a'}}$ pour le seuil entre deux offres
- Image mentale : l'immeuble. Les VM sont des appartements fermés, les conteneurs sont des chambres dans une colocation.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Regrouper des serveurs peu chargés | VM sur quelques hôtes | Un serveur au repos |
| Savoir qui fait les mises à jour | IaaS, PaaS ou SaaS | Qui s'occupe de quoi ? |
| Compter les VM d'un hôte | le plus petit de la mémoire et du processeur | Exercice 4 |
| Traduire un taux de disponibilité | $(1 - D)\,T$ | Lire une promesse |
| Choisir entre l'heure et le mois | comparer $t$ au seuil $t^*$ | Exercice 7 |
| Éviter une facture surprise | arrêt automatique, alerte de budget | Exercice 5 |

# Ressources et liens

## Sources du cours

- [NIST, *The NIST Definition of Cloud Computing*, SP 800-145, 2011](https://csrc.nist.gov/pubs/sp/800/145/final) : les cinq traits du cloud, les trois formules et les modes de déploiement.
- [Paul Barham et ses coauteurs, *Xen and the Art of Virtualization*, université de Cambridge, 2003](https://www.cl.cam.ac.uk/research/srg/netos/papers/2003-xensosp.pdf) : le principe d'un hyperviseur.
- [Chaima Ghribi, *Energy efficient resource allocation in cloud computing environments*, thèse, 2014](https://theses.hal.science/tel-01149701/file/TheseGHRIBIChaima.pdf) : modèle de puissance et consolidation.
- [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, MIT, 2009](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/) : disponibilité et tolérance aux pannes.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Remzi et Andrea Arpaci-Dusseau, *Virtual Machine Monitors*, université du Wisconsin](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf) : pour aller plus loin sur l'hyperviseur.
- [Vidéos : virtualisation et cloud (YouTube)](https://www.youtube.com/results?search_query=virtualisation+cloud+iaas+paas+saas+cours)
