---
id: Timmy-NSI-3EM-RES-009
titre: Réseaux, Web et objets communicants
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, réseau, LAN, IP, adresse IPv4, masque, client-serveur, HTTP, URL, Web, IoT, Wi-Fi]
ordre: 9
resume: Vous envoyez une photo, et une seconde plus tard elle est sur le téléphone d'une amie. Que s'est-il passé entre les deux ? Ce cours suit le message pas à pas. On y voit comment chaque machine a une adresse, qui demande et qui répond, comment une photo voyage en morceaux, et comment savoir si le réseau est assez rapide.
---

> **Fil rouge 5 (logique et algorithmique) et 2 (grandeurs)** · **Vient de** : [le binaire et l'octet](01-binaire-octet-conversions.md), [texte, images et sons](02-encodage-texte-images-sons.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md) · **Sert à** : [objets communicants](../technologie-3eme/08-objets-communicants-iot.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · circulation de l'information dans un réseau informatique : réseau local, adresse IP, routeur, serveur, débit

**À la fin de ce cours, vous saurez :**

- reconnaître une adresse de machine, et savoir si deux machines sont voisines (exercices 1 et 3) ;
- dire qui demande, qui répond et qui transmet (exercice 2) ;
- lire l'adresse d'un site pour éviter un piège (exercice 4) ;
- calculer une durée de chargement et suivre des paquets (exercices 5 et 6) ;
- vérifier qu'un réseau supporte tous ses objets (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Chaque machine a son adresse

Pour recevoir une lettre, il faut une adresse. Pour recevoir un message, une machine aussi. Son **adresse IP** (protocole d'Internet) est faite de quatre nombres séparés par des points, par exemple `192.168.1.20`. Chaque nombre tient dans un octet : il va de 0 à 255.

Chez vous, le téléphone, la télévision et l'imprimante forment un **réseau local**. Leurs adresses se ressemblent : souvent, les trois premiers nombres sont les mêmes, et seul le dernier change. C'est comme une rue : même nom, numéros différents.

::: facile
Chaque machine a une **adresse**.
Elle est faite de 4 nombres.
Chaque nombre va de 0 à 255.
2 machines du même réseau ont des adresses qui se ressemblent.
:::

## Le routeur, porte de la maison

Pour parler à l'imprimante, le téléphone reste dans la rue. Pour parler à un site au Canada, il doit en sortir. Il donne alors son message au **routeur**. La box de la maison contient un routeur : c'est lui qui relie le réseau local à Internet.

Internet est fait de milliers de réseaux reliés par des routeurs. Chacun regarde l'adresse, et passe le message au suivant, comme un relais.

![Une maison avec un téléphone, une télévision et une imprimante reliés à la box ; la box est reliée à Internet, puis à un serveur](img/reseaux-maison.svg)

**Sur le schéma.**

- **Cadre vert.** Le réseau local : les adresses commencent toutes par 192.168.1.
- **Box.** Elle a un pied dans chaque réseau.
- **Interprétation.** Imprimer ne demande pas Internet. Ouvrir un site, si.

::: facile
La box relie la maison à Internet.
Elle contient un **routeur**.
Le routeur fait passer les messages.
:::

## Demander et répondre

Au restaurant, le client commande, et la cuisine prépare. Sur le Web, votre navigateur est le **client** : il demande une page. Un ordinateur allumé jour et nuit, le **serveur**, l'envoie.

Vous tapez un nom, comme `www.exemple.fr`. Mais les machines utilisent des nombres. Un annuaire, le **DNS** (système de noms de domaine), donne l'adresse IP qui correspond au nom. C'est le répertoire de votre téléphone : vous touchez « Mamie », il compose le numéro.

::: facile
Le **client** demande.
Le **serveur** répond.
Un annuaire transforme le nom du site en adresse.
:::

## Voyager en morceaux

Une photo ne voyage pas d'un bloc. Elle est découpée en **paquets**. Chaque paquet porte l'adresse d'arrivée et un numéro. Ils peuvent prendre des chemins différents et arriver dans le désordre. À l'arrivée, on les range dans l'ordre des numéros.

![Une photo coupée en quatre paquets numérotés ; ils arrivent dans l'ordre 2, 1, 4, 3 puis sont remis dans l'ordre](img/reseaux-paquets.svg)

**Sur le schéma.**

- **À gauche.** Le départ : quatre morceaux numérotés.
- **Au milieu.** Le voyage : l'ordre change.
- **Interprétation.** Si le paquet 3 se perd, on renvoie seulement celui-là, et non toute la photo.

::: facile
La photo est coupée en morceaux.
Chaque morceau a un numéro.
À l'arrivée, on remet les morceaux dans l'ordre.
:::

# Les formules

## La durée d'un envoi

On connaît cette formule depuis le [chapitre 1](01-binaire-octet-conversions.md). La taille $T$ est en octets, le débit $D$ en bits par seconde, la durée $t$ en secondes :

$$t = \frac{8 \times T}{D}$$

**Ce que cela représente.**

- **Données.** Une photo de $T = 3$ Mo et un débit de $D = 20$ Mbit/s.
- **Résultat.** $t = \dfrac{8 \times 3}{20} = 1{,}2$ s.
- **Interprétation.** Les « millions » se simplifient : on peut garder les Mo et les Mbit/s. Le 8 reste, car un octet contient 8 bits.

## Le débit demandé par des objets

Des objets envoient régulièrement de petites mesures. On note $n$ le nombre d'objets, $m$ la taille d'une mesure en octets, et $f$ le nombre de mesures par seconde. Le débit total $d$, en bits par seconde, est :

$$d = 8 \times n \times m \times f$$

Le réseau suffit si $d$ est plus petit que son débit. En pratique, on garde de la marge.

::: demonstration Le débit demandé par des objets

**Données.** $n$ objets. Chacun envoie $f$ mesures par seconde, de $m$ octets.

**On cherche.** Le nombre $d$ de bits envoyés en une seconde.

**Raisonnement.** Démonstration directe : on compte ce qui part en une seconde.

**Étape 1, un objet.** En une seconde, il envoie $f$ mesures de $m$ octets, donc $m \times f$ octets.

**Étape 2, tous les objets.** Il y en a $n$ : $n \times m \times f$ octets.

**Étape 3, passer aux bits.** Un octet contient 8 bits :

$$d = 8 \times n \times m \times f$$

**Conclusion.** Si le nombre d'objets double, le débit double. Il est en bits par seconde.

**Source.** [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux, p. 75](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : le débit d'un son se calcule de la même façon, mesures par seconde fois bits par mesure.

:::

## Combien d'adresses

Une adresse contient quatre octets, soit 32 bits. Le nombre d'adresses possibles est donc :

$$2^{32} = 4\,294\,967\,296$$

Environ 4,3 milliards : moins que le nombre d'humains. C'est pourquoi une nouvelle sorte d'adresse, bien plus longue, remplace peu à peu l'ancienne. On l'appelle IPv6, et l'ancienne IPv4.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Octets et débits<br/>chapitre 1"] --> R["Réseaux<br/>ce cours"]
    E["Images et sons<br/>chapitre 2"] --> R
    O["Objets programmables<br/>chapitre 8"] --> R
    R --> C["Objets communicants<br/>technologie"]
```

- **Avant.** Le [chapitre 2](02-encodage-texte-images-sons.md) a donné la taille des fichiers. Le [chapitre 8](08-objets-programmables-capteurs-actionneurs.md) a programmé des objets seuls.
- **Après.** Ici, ils communiquent. Ce cours termine le parcours numérique de 3e. Au lycée, on étudie en détail les règles que suivent les paquets.

# Exemple travaillé

**La situation.** Inès ouvre le site de son collège sur son téléphone. La page pèse 500 ko. Son débit est de 20 Mbit/s. Suivons sa demande.

**Étape 1, trouver l'adresse.** Le téléphone demande à l'annuaire : « quelle est l'adresse de ce nom ? ». La réponse arrive en 20 millisecondes environ.

**Étape 2, demander la page.** Le téléphone envoie sa demande au serveur, à travers la box et plusieurs routeurs. L'aller et le retour prennent environ 30 millisecondes.

**Étape 3, recevoir la page.** On convertit : $500 \text{ ko} = 0{,}5 \text{ Mo}$.

$$t = \frac{8 \times 0{,}5}{20} = 0{,}2 \text{ s}$$

**Étape 4, additionner.** $20 \text{ ms} + 30 \text{ ms} = 0{,}05$ s, puis $0{,}05 + 0{,}2 = 0{,}25$ s.

![Échange dans le temps entre le téléphone, l'annuaire et le serveur : 20 millisecondes pour le nom, 30 pour la demande, 200 pour recevoir la page](img/reseaux-echange.svg)

**Sur le schéma.**

- **Flèches bleues.** Les questions du téléphone.
- **Flèches vertes.** Les réponses.
- **Interprétation.** Le temps se lit de haut en bas. La plus grande part sert à recevoir la page.

**Étape 5, conclure.** La page s'ouvre en un quart de seconde. Avec un débit dix fois plus faible, il faudrait 2 secondes pour la recevoir, et l'attente deviendrait gênante.

```python run
size = 0.5              # Mo
waiting = 0.020 + 0.030
for speed in (20, 2):   # Mbit/s
    duration = waiting + 8 * size / speed
    print(speed, "Mbit/s :", str(round(duration, 2)).replace(".", ","), "s")
```

# Pièges classiques

> **Piège classique** : confondre le Wi-Fi et Internet.
>
> **Copie fautive.** « J'ai du Wi-Fi, donc j'ai Internet. »
>
> **Diagnostic.** Le Wi-Fi relie le téléphone à la box. Si le câble de la rue est coupé, la box ne mène plus nulle part.
>
> **Correction.** Le Wi-Fi marche, l'imprimante aussi, mais les sites ne s'ouvrent plus.

> **Piège n°2** : oublier le 8.
>
> **Copie fautive.** « 100 Mo à 50 Mbit/s : 2 secondes. »
>
> **Diagnostic.** On a divisé des octets par des bits.
>
> **Correction.** $8 \times 100 \div 50 = 16$ secondes.

> **Piège n°3** : lire l'adresse d'un site par le début.
>
> **Copie fautive.** « `ma-banque.fr.exemple.com` commence par ma-banque.fr, c'est ma banque. »
>
> **Diagnostic.** Le vrai propriétaire se lit à la **fin** du nom, juste avant la première barre oblique.
>
> **Correction.** Ce site appartient à `exemple.com`.

> **Piège n°4** : croire que le cadenas garantit l'honnêteté.
>
> **Copie fautive.** « Il y a un cadenas, donc le site est fiable. »
>
> **Diagnostic.** Le cadenas dit que personne ne lit le message en route. Il ne dit pas qui est au bout.
>
> **Correction.** On regarde le cadenas **et** le nom du site.

> **Piège n°5** : additionner les débits sans compter les objets.
>
> **Copie fautive.** « Une caméra passe très bien, donc dix aussi. »
>
> **Diagnostic.** Les objets se partagent le même débit.
>
> **Correction.** On calcule le total, puis on compare.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Adresse valable ?

**Difficulté : 1/5**

**Énoncé.** Dites si chaque adresse IPv4 est possible. Sinon, expliquez.

1. `192.168.1.20`
2. `192.168.1.300`
3. `10.0.0`
4. `172.16.5.7`

**Solution**

1. **Oui** : quatre nombres, tous entre 0 et 255.
2. **Non** : 300 ne tient pas dans un octet.
3. **Non** : il n'y a que trois nombres.
4. **Oui.**

## Exercice 2 — Qui fait quoi ?

**Difficulté : 2/5**

**Énoncé.** Associez chaque élément à son rôle, puis à une image de la vie courante.

- Éléments : client, serveur, routeur, DNS.
- Rôles : donne l'adresse d'un nom ; demande ; répond ; fait passer d'un réseau à l'autre.
- Images : le répertoire du téléphone ; le bureau de poste ; la personne qui commande ; la cuisine du restaurant.

**Solution**

| Élément | Rôle | Image |
|---|---|---|
| client | demande | la personne qui commande |
| serveur | répond | la cuisine du restaurant |
| routeur | fait passer d'un réseau à l'autre | le bureau de poste |
| DNS | donne l'adresse d'un nom | le répertoire du téléphone |

## Exercice 3 — Voisins ou non ?

**Difficulté : 2/5**

**Énoncé.** Dans une maison, toutes les adresses commencent par `192.168.1`. La box a l'adresse `192.168.1.1`.

1. Le téléphone (`192.168.1.12`) envoie une photo à l'imprimante (`192.168.1.30`). Le message sort-il de la maison ?
2. Il ouvre un site à l'adresse `203.0.113.8`. À qui donne-t-il d'abord son message ?
3. La liaison avec Internet est coupée. Que peut-on encore faire ?

**Solution**

1. **Non.** Les deux adresses commencent de la même façon : ce sont des voisins.
2. **À la box.** L'adresse n'est pas dans le réseau local, il faut passer par le routeur.
3. **Imprimer**, ou envoyer un film du téléphone à la télévision. Tout ce qui reste dans la maison marche encore.

## Exercice 4 — Lire l'adresse d'un site

**Difficulté : 3/5**

**Énoncé.** Une adresse Web, ou URL (adresse d'une ressource), se découpe ainsi :

| Morceau | Dans `https://www.college.exemple.fr/menus/lundi.html` |
|---|---|
| la règle du dialogue | `https` |
| le nom du serveur | `www.college.exemple.fr` |
| le chemin de la page | `/menus/lundi.html` |

1. Que change le « s » de `https` ?
2. Quelle adresse aurait sans doute le menu du mardi ?
3. Vous recevez ce message : « Colis bloqué, payez 1,99 € sur `https://www.livreur.fr.colis.exemple.com/payer` ». À qui appartient ce site ? Que faire ?

**Solution**

1. **Le dialogue est chiffré.** Une personne qui l'intercepte ne voit que des signes sans signification.
2. `https://www.college.exemple.fr/menus/mardi.html`
3. On lit la fin du nom : **exemple.com**. Ce n'est pas le livreur. On ne clique pas, on ne paie pas, et l'on supprime le message. En cas de doute, on tape soi-même l'adresse du vrai site.

## Exercice 5 — La page trop lourde

**Difficulté : 3/5**

**Énoncé.** La page d'un club de sport contient 10 photos de 1,2 Mo.

1. Combien de temps met-elle à charger à la maison, à 80 Mbit/s ?
2. Et au bord du terrain, à 4 Mbit/s ?
3. Le club compresse chaque photo à 0,1 Mo. Refaites les deux calculs.
4. Beaucoup de visiteurs partent après 3 secondes d'attente. La compression était-elle utile ?

**Solution**

1. Taille : $10 \times 1{,}2 = 12$ Mo. Durée : $8 \times 12 \div 80 = 1{,}2$ s.
2. $8 \times 12 \div 4 = 24$ s.
3. La page pèse 1 Mo. À la maison : $8 \times 1 \div 80 = 0{,}1$ s. Au bord du terrain : $8 \times 1 \div 4 = 2$ s.
4. **Oui**, surtout pour les téléphones. À la maison, personne ne verrait la différence. On teste toujours avec la connexion la plus lente.

## Exercice 6 — Le paquet perdu

**Difficulté : 4/5**

**Énoncé.** Un paquet contient au plus 1 500 octets. Environ 40 octets servent aux adresses et aux numéros. Le reste transporte la photo. On envoie une photo de 146 000 octets.

1. Combien d'octets de photo un paquet transporte-t-il ?
2. Combien de paquets faut-il ?
3. Combien d'octets voyagent en tout ? Quel pourcentage sert aux adresses et aux numéros ?
4. Le paquet 57 se perd. Combien d'octets faut-il renvoyer ? Et si la photo voyageait d'un seul bloc ?
5. Comment le téléphone sait-il qu'un paquet manque ?

**Solution**

1. $1\,500 - 40 = 1\,460$ octets.
2. $146\,000 \div 1\,460 = 100$ paquets.
3. $100 \times 1\,500 = 150\,000$ octets, dont 4 000 pour les adresses et les numéros : $4\,000 \div 150\,000 \approx 2{,}7$ %.
4. Un seul paquet : **1 500 octets**. D'un seul bloc, il faudrait tout renvoyer, soit 100 fois plus.
5. **Il manque un numéro.** Il reçoit 56, puis 58. Il attend un peu, car les paquets peuvent se croiser, puis il redemande le 57.

```python run
received = [2, 1, 4, 6, 3, 8, 7]      # numéros arrivés, dans le désordre
expected = 8
missing = []
for number in range(1, expected + 1):
    if number not in received:
        missing.append(number)
print("remis dans l'ordre :", sorted(received))
print("à redemander :", missing)
```

## Exercice 7 — Le Wi-Fi de l'atelier (exercice pivot : objets connectés)

**Difficulté : 5/5**

**Rappel.** Un débit se compare dans la même unité : 1 Mbit/s vaut 1 000 kbit/s. Voir [le binaire et l'octet](01-binaire-octet-conversions.md).

**Énoncé.** Un atelier a un Wi-Fi de 20 Mbit/s réellement disponibles. Il relie :

- 40 capteurs, qui envoient chacun une mesure de 50 octets, 10 fois par seconde ;
- 3 caméras, qui demandent chacune 4 Mbit/s.

1. Calculez le débit demandé par les capteurs.
2. Calculez le débit total. Quelle part du Wi-Fi est utilisée ?
3. On veut ajouter 2 caméras. Est-ce possible ?
4. Proposez deux solutions.
5. Un collègue propose de supprimer des capteurs pour faire de la place. Est-ce une bonne idée ?

**Solution**

1. $d = 8 \times 40 \times 50 \times 10 = 160\,000$ bits par seconde, soit **0,16 Mbit/s**.

2. Caméras : $3 \times 4 = 12$ Mbit/s. Total : $12 + 0{,}16 = 12{,}16$ Mbit/s. Part utilisée : $12{,}16 \div 20 \approx 61$ %.

3. Avec 5 caméras : $5 \times 4 + 0{,}16 = 20{,}16$ Mbit/s. C'est plus que 20 : **non**. Et même juste en dessous, il n'y aurait aucune marge.

4. **Relier les caméras par câble.** Un câble offre souvent 100 Mbit/s ou plus, et le Wi-Fi garde les capteurs. Ou **baisser la qualité des images** : à 2 Mbit/s par caméra, le total devient $5 \times 2 + 0{,}16 = 10{,}16$ Mbit/s.

5. **Non.** Les 40 capteurs réunis utilisent 25 fois moins qu'une seule caméra : $4 \div 0{,}16 = 25$. On perdrait des mesures utiles sans rien gagner.

![Débit utilisé : 12,16 Mbit/s avec 3 caméras, 20,16 avec 5 caméras, 10,16 avec 5 caméras de qualité réduite ; la limite du Wi-Fi est 20](img/reseaux-atelier.svg)

**Sur le graphique.**

- **Blocs bleus.** Une caméra chacun.
- **Trait vert, au début de chaque barre.** Les 40 capteurs : on le voit à peine.
- **Interprétation.** Pour alléger un réseau, on commence par ce qui pèse le plus.

```python run
WIFI = 20                             # Mbit/s
sensors = 8 * 40 * 50 * 10 / 1_000_000
for cameras, each in ((3, 4), (5, 4), (5, 2)):
    total = cameras * each + sensors
    verdict = "possible" if total < WIFI else "trop"
    text = f"{cameras} caméras à {each} Mbit/s : {total:.2f} Mbit/s, "
    print((text + f"{100 * total / WIFI:.0f} %").replace(".", ","), verdict)
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel est le plus grand nombre possible dans une adresse IPv4 ?
2. Quelle machine relie le réseau de la maison à Internet ?
3. Combien de temps faut-il pour recevoir 15 Mo à 60 Mbit/s ?
4. Pourquoi numéroter les paquets ?
5. Cette question vient du chapitre 8. Un four garde 180 degrés grâce à un thermomètre. Boucle ouverte ou fermée ?

**Solution**

1. **255**, car il tient dans un octet. À revoir : [Chaque machine a son adresse](#chaque-machine-a-son-adresse).
2. **Le routeur**, dans la box. À revoir : [Le routeur](#le-routeur-porte-de-la-maison).
3. **2 secondes**, car $8 \times 15 \div 60 = 2$. À revoir : [La durée d'un envoi](#la-duree-d-un-envoi).
4. **Pour les remettre dans l'ordre**, et pour voir s'il en manque un. À revoir : [Voyager en morceaux](#voyager-en-morceaux).
5. **Fermée**, car le résultat est mesuré. À revoir : [objets programmables](08-objets-programmables-capteurs-actionneurs.md).

## L'essentiel

- Chaque machine d'un réseau a une adresse : quatre nombres de 0 à 255.
- Le routeur fait passer les messages d'un réseau à l'autre.
- Le client demande, le serveur répond, l'annuaire DNS traduit les noms en adresses.
- Un fichier voyage en paquets numérotés.
- La durée d'un envoi dépend de la taille et du débit :
  - $\boldsymbol{t = \dfrac{8 \times T}{D}}$
- Le débit demandé par des objets s'additionne :
  - $\boldsymbol{d = 8 \times n \times m \times f}$
- Image mentale : la poste. Une adresse sur chaque colis, des centres de tri, et un grand envoi coupé en plusieurs colis numérotés.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Vérifier une adresse | quatre nombres de 0 à 255 | Exercice 1 |
| Savoir si deux machines sont voisines | comparer le début des adresses | Exercice 3 |
| Trouver le propriétaire d'un site | lire la fin du nom | Exercice 4 |
| Prévoir une attente | $t = 8 \times T \div D$ | Exercice 5 |
| Repérer un paquet perdu | chercher le numéro manquant | Exercice 6 |
| Vérifier un réseau d'objets | additionner les débits, comparer | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : réseau local, adresse IP, routeur, serveur, débit.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 791, *le protocole IP* (1981), en anglais](https://www.rfc-editor.org/rfc/rfc791) : adresses de quatre octets, découpage en morceaux.
- [IETF, RFC 894, *IP sur Ethernet* (1984), en anglais](https://www.rfc-editor.org/rfc/rfc894) : 1 500 octets au plus par paquet.
- [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : calcul d'un débit, p. 75.

## Vidéos et liens

- [Vidéo — Technologie au collège : réseau local et adresse IP](https://youtu.be/bg_ezVo6hTE)
- [Vidéo — savoirmalin : client et serveur, qui fait quoi ?](https://youtu.be/o4grIgNL1fc)
- [Vidéo — Physicours : comment fonctionne Internet](https://youtu.be/a3uOw4LMiw0)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
