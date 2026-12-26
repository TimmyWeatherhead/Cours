---
id: Timmy-INF-SEC-CRYP-002
titre: Clés, signatures et certificats, se parler en secret sans s'être rencontrés
niveau: expert
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, cryptographie, clé publique, signature, certificat, congruence]
metiers: [Applications métier, Bases de données]
ordre: 2
resume: Vous payez en ligne chez un marchand que vous n'avez jamais vu, sur un réseau que tout le monde peut écouter. Comment convenir d'un secret en criant à travers une place ? Ce cours explique l'échange de clés avec des pots de peinture, la signature, les certificats, puis démontre pourquoi le chiffrement RSA fonctionne.
---

> **Fil rouge Sécurité** · **Vient de** : [sécurisation des communications](../../lycee/informatique-terminale/05-securisation-communications.md) (terminale), [authentification](../architecture/authentification-oauth-jwt.md) · **Sert à** : [livrer un logiciel sans ouvrir la porte](livrer-sans-ouvrir-la-porte.md), [réagir à un incident](reagir-a-un-incident.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R3.09 « Cryptographie et sécurité » : « Arithmétique (Z/nZ, groupe cyclique...) », « Cryptographie asymétrique (par ex. : RSA, Diffie-Hellman, El Gamal...) » ; apprentissage critique AC22.03

**À la fin de ce cours, vous saurez :**

- choisir le bon outil pour chaque besoin (exercice 1) ;
- calculer avec des restes, et vite (exercices 2 et 4) ;
- convenir d'un secret sur un réseau écouté (exercice 3) ;
- lire un avertissement de certificat, et comparer des tailles de clé (exercices 5 et 6) ;
- démontrer que RSA redonne bien le message (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les nombres de ce cours sont minuscules, pour pouvoir calculer à la main. En vrai, on utilise une bibliothèque reconnue et tenue à jour. On n'écrit jamais son propre chiffrement.

# Ce que la notion représente

## Le cadenas ouvert

Vous voulez recevoir des lettres secrètes. Vous distribuez partout des cadenas **ouverts**, et gardez la seule clé. N'importe qui peut fermer une boîte avec votre cadenas. Vous seul pouvez l'ouvrir.

- Le cadenas est la **clé publique** : on la donne à tous.
- La clé qui ouvre est la **clé privée** : elle ne sort jamais de chez vous.

::: facile
Je donne des cadenas ouverts.
Tout le monde peut fermer.
Moi seul peux ouvrir.
:::

## Deux pots de peinture

Alice et Bob parlent sur une place, et tout le monde les entend. Ils veulent pourtant une couleur secrète commune.

![Alice et Bob mélangent une couleur commune avec leur couleur secrète, échangent les mélanges et trouvent la même couleur](img/cryp-peinture.svg)

**Sur le schéma.**

- **Couleur commune.** Le jaune est connu de tous.
- **Couleurs secrètes.** Alice garde son rouge, Bob garde son bleu.
- **Échange.** Chacun montre son mélange avec le jaune.
- **Interprétation.** Chacun ajoute son secret au mélange reçu. Ils arrivent à la même couleur. L'espion, lui, ne sait pas séparer une peinture mélangée.

Avec des nombres, on parle de l'échange de **Diffie-Hellman**.

::: facile
Mélanger 2 peintures est facile.
Les séparer est impossible.
Le secret naît du mélange.
:::

## Le sceau et la carte d'identité

Autrefois, on fermait une lettre avec de la cire et un sceau. Le sceau disait deux choses : qui a écrit, et que personne n'a ouvert.

Une **signature numérique** joue ce rôle. On signe avec la clé privée. Tout le monde vérifie avec la clé publique.

Reste une question : cette clé publique est-elle vraiment celle de votre banque ? Un **certificat** répond. C'est une carte d'identité : une autorité connue y associe un nom et une clé, et signe le tout.

::: facile
La signature dit qui a écrit.
Elle montre aussi si le texte a changé.
Le certificat dit à qui est la clé.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Chiffrement symétrique | la même clé ferme et ouvre | AES, rapide |
| Chiffrement asymétrique | deux clés différentes | RSA, lent |
| Empreinte | un résumé court, impossible à remonter | SHA-256, 256 bits |
| Signature | une preuve d'auteur, faite avec la clé privée | mise à jour d'un logiciel |
| Autorité de certification | elle signe les certificats | connue du navigateur |
| TLS (sécurité de la couche de transport) | le protocole derrière le cadenas du navigateur | https |

::: facile
Symétrique : 1 clé.
Asymétrique : 2 clés.
Empreinte : un résumé qui trahit tout changement.
:::

# Les règles et les outils

## Calculer avec des restes

On travaille **modulo** $n$ : on ne garde que le reste de la division par $n$. Une horloge fait cela avec 12.

$$17 \equiv 5 \pmod{12}$$

On lit : « 17 et 5 ont le même reste dans la division par 12. »

- On peut additionner et multiplier, puis prendre le reste, ou prendre les restes d'abord. Le résultat est le même.
- L'**inverse** de $e$ modulo $n$ est le nombre $d$ tel que $e\,d \equiv 1$. Il existe si $e$ et $n$ n'ont aucun diviseur commun, à part 1.

## Trois recettes

1. **Diffie-Hellman.** On choisit $p$ premier et $g$, connus de tous. Alice garde $a$ et envoie $A = g^a \bmod p$. Bob garde $b$ et envoie $B = g^b \bmod p$. Le secret commun est $B^a = A^b = g^{ab}$ modulo $p$.
2. **RSA.** On choisit deux nombres premiers $p$ et $q$, et $n = p\,q$. On choisit $e$, puis $d$ avec $e\,d \equiv 1$ modulo $(p - 1)(q - 1)$. On chiffre par $c = m^e \bmod n$, on déchiffre par $m = c^d \bmod n$.
3. **Signer.** On calcule l'empreinte du document, puis on lui applique la clé **privée**. Le lecteur applique la clé publique, et compare.

La sécurité vient d'un sens unique. Multiplier deux grands nombres premiers prend un instant. Retrouver ces deux nombres à partir du produit demanderait des siècles.

## Ce que fait votre navigateur

1. Il demande une connexion, et propose un mélange de peinture.
2. Le site répond avec le sien, son certificat et une signature.
3. Le navigateur vérifie le nom, la date et la chaîne de signatures, jusqu'à une autorité qu'il connaît.
4. Les deux fabriquent une clé **symétrique**, neuve à chaque visite.
5. Tout le reste passe avec cette clé rapide.

Comme la clé change à chaque fois, voler demain la clé privée du site ne permet pas de lire les conversations d'hier.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Sécurisation<br/>des communications<br/>(Terminale)"] --> C["Clés, signatures<br/>et certificats (BAC+2)"]
    B["Équations<br/>(Seconde)"] --> C
    C --> D["Livrer sans ouvrir<br/>la porte (BAC+3)"]
    C --> E["Réagir à un incident<br/>(BAC+3)"]
```

# Exemple travaillé

**Mettre à jour une machine à distance.** Un fabricant envoie un nouveau programme à une machine. Elle doit refuser un faux programme, et un programme abîmé.

**Étape 1, le résumé.** Le fabricant calcule l'empreinte du fichier. Changer une seule lettre change toute l'empreinte.

**Étape 2, la signature.** Il applique sa clé privée à l'empreinte. Il envoie le fichier et la signature.

**Étape 3, la vérification.** La machine possède la clé publique, installée en usine. Elle recalcule l'empreinte, ouvre la signature et compare.

**Étape 4, le secret.** Faut-il aussi chiffrer ? Seulement si le programme est confidentiel. La signature protège contre un faux, pas contre une lecture.

**Étape 5, l'ancienne version.** Un attaquant peut renvoyer un vieux programme, bien signé, avec une faille connue. La machine refuse donc tout numéro de version plus petit que le sien.

Le programme suivant joue la scène avec de petits nombres. Son empreinte est un jouet : elle montre l'idée, sans aucune sécurité.

```python run
P, Q, E = 61, 53, 17
N = P * Q
D = pow(E, -1, (P - 1) * (Q - 1))


def toy_digest(text):
    """A teaching digest: never use it for real."""
    value = 7
    for letter in text:
        value = (value * 31 + ord(letter)) % N
    return value


def sign(text):
    return pow(toy_digest(text), D, N)


def is_genuine(text, signature):
    return pow(signature, E, N) == toy_digest(text)


update = "version 8 : vitesse max 1200"
signature = sign(update)
print("clé publique :", (N, E))
print("signature :", signature)
print("fichier intact :", is_genuine(update, signature))
forged = "version 8 : vitesse max 9200"
print("fichier modifié :", is_genuine(forged, signature))
print("signature au hasard :", is_genuine(update, 1234))
```

# Pièges classiques

> **Piège classique** : signer avec la mauvaise clé. **Copie fautive :** « Je signe avec ma clé publique. » **Diagnostic :** tout le monde la possède, donc tout le monde signerait à ma place. **Correction :** la clé privée signe, la clé publique vérifie.

> **Piège n°2** : croire que le cadenas du navigateur prouve l'honnêteté. **Copie fautive :** « Il y a un cadenas, le site est sérieux. » **Diagnostic :** un escroc obtient aussi un certificat, pour son propre nom. **Correction :** lire le nom du site, lettre par lettre.

> **Piège n°3** : confondre empreinte et chiffrement. **Copie fautive :** « Je déchiffre l'empreinte. » **Diagnostic :** un résumé ne contient plus le texte. **Correction :** on recalcule, et l'on compare.

> **Piège n°4** : ranger un mot de passe avec une empreinte rapide. **Copie fautive :** « Il est haché, tout va bien. » **Diagnostic :** un pirate en essaie des milliards par seconde. **Correction :** une fonction lente, avec un sel différent par personne.

> **Piège n°5** : ignorer l'avertissement. **Copie fautive :** « Je clique sur “continuer quand même”. » **Diagnostic :** c'est peut-être quelqu'un au milieu. **Correction :** s'arrêter, et faire corriger le certificat.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel outil ?

**Difficulté : 1/5**

**Énoncé.** Empreinte, signature, chiffrement symétrique, ou échange de clés ?

1. Vérifier qu'un fichier de 4 Go n'a pas été abîmé pendant la copie.
2. Prouver qu'une facture vient bien de vous.
3. Protéger un disque dur entier.
4. Convenir d'un secret avec un serveur inconnu.

**Solution**

1. **Empreinte.** On compare deux résumés de 64 caractères.
2. **Signature.** Elle demande votre clé privée.
3. **Chiffrement symétrique.** Il est rapide, et une seule personne ouvre le disque.
4. **Échange de clés**, avec un certificat pour savoir à qui l'on parle.

## Exercice 2 — L'horloge des restes

**Difficulté : 2/5**

**Énoncé.**

1. Calculez $100 \bmod 7$, puis $3 \times 5 \bmod 7$.
2. Trouvez l'inverse de 3 modulo 7.
3. Le nombre 2 a-t-il un inverse modulo 6 ?
4. Il est 10 h. Quelle heure affichera une horloge à 12 chiffres dans 50 heures ?

**Solution**

1. **2, puis 1.** $100 = 14 \times 7 + 2$, et $15 = 2 \times 7 + 1$.
2. **5**, d'après le calcul précédent.
3. **Non.** Les multiples de 2 donnent toujours 0, 2 ou 4 modulo 6. On n'obtient jamais 1.
4. **12 h.** $10 + 50 = 60$, et $60 \equiv 0$ modulo 12.

## Exercice 3 — Le secret crié sur la place

**Difficulté : 3/5**

**Énoncé.** Alice et Bob choisissent $p = 23$ et $g = 5$. Alice garde $a = 6$, Bob garde $b = 15$.

1. Calculez ce qu'Alice envoie.
2. Bob envoie 19. Calculez le secret commun du côté d'Alice.
3. Que sait l'espion ? Comment pourrait-il trouver le secret ici ?
4. Une personne se place au milieu et fait un échange avec chacun. Que se passe-t-il ?

**Solution**

1. **8.** $5^2 \equiv 2$, donc $5^6 \equiv 2^3 = 8$ modulo 23.
2. **2.** $19 \equiv -4$, $(-4)^2 = 16$, $16^2 = 256 \equiv 3$, et $16 \times 3 = 48 \equiv 2$.
3. **Il connaît 23, 5, 8 et 19.** Il peut essayer les 22 exposants. Avec un nombre $p$ de 3 072 bits, ce n'est plus possible.
4. **Elle lit tout.** Alice partage un secret avec elle, Bob un autre. L'échange protège de ceux qui écoutent, pas de ceux qui se déguisent. Voilà pourquoi il faut des certificats.

## Exercice 4 — Une puissance géante en quelques pas

**Difficulté : 3/5**

**Énoncé.** On veut $7^{13}$ modulo 33.

1. Calculez $7^2$, $7^4$ et $7^8$ modulo 33, en élevant au carré à chaque fois.
2. Écrivez 13 comme somme de puissances de 2, puis concluez.
3. Combien de multiplications avez-vous faites, au lieu de 12 ?
4. Combien en faut-il au plus pour un exposant de 2 048 bits ?

**Solution**

1. **16, 25 et 31.** $49 - 33 = 16$, $256 = 7 \times 33 + 25$, $625 = 18 \times 33 + 31$.
2. **13.** $13 = 8 + 4 + 1$. On calcule $31 \times 25 = 775 \equiv 16$, puis $16 \times 7 = 112 \equiv 13$.
3. **5** : trois carrés et deux produits.
4. **4 094.** Au plus 2 047 carrés et 2 047 produits. Un ordinateur le fait en quelques millièmes de seconde.

## Exercice 5 — Trois avertissements

**Difficulté : 4/5**

**Énoncé.** Le navigateur refuse trois sites. Expliquez chaque cas, puis dites quoi faire.

1. Le certificat a expiré hier.
2. Le certificat est au nom de `boutique-exemple.com`, et l'adresse affiche `boutique-exemp1e.com`.
3. Le certificat de l'automate de l'atelier est signé par… l'automate lui-même.

**Solution**

1. **Sans doute un oubli.** Le site est peut-être le bon. On prévient son responsable, et l'on ne saisit rien en attendant. La vraie réponse est un renouvellement automatique.
2. **Un piège probable.** Le « l » est devenu un « 1 ». On ferme la page.
3. **Personne ne se porte garant.** Une personne au milieu présenterait le même genre de certificat. L'entreprise crée sa propre autorité, l'installe sur ses postes, et signe les certificats de ses machines.

## Exercice 6 — Essayer toutes les clés

**Difficulté : 4/5**

**Énoncé.** Une ferme de calcul essaie $10^{18}$ clés par seconde.

1. Combien de temps pour toutes les clés de 56 bits ?
2. Et pour 128 bits ? On prend 1 an ≈ $3{,}2 \times 10^7$ s.
3. On construit une ferme mille fois plus rapide. Combien de bits ajouter pour annuler ce progrès ?
4. Un ordinateur quantique puissant casserait RSA. Que faut-il prévoir dès maintenant ?

**Solution**

1. **0,07 s.** $2^{56} \approx 7{,}2 \times 10^{16}$.
2. **Environ dix mille milliards d'années.** $2^{128} \approx 3{,}4 \times 10^{38}$, soit $3{,}4 \times 10^{20}$ s, donc $1{,}1 \times 10^{13}$ ans.
3. **10 bits.** $2^{10} = 1\,024$. Allonger une clé coûte presque rien, et l'attaque double à chaque bit.
4. **Changer d'algorithme sans tout refaire.** Un espion peut enregistrer aujourd'hui, et lire dans quinze ans. Une norme américaine d'échange de clés résistant au calcul quantique existe depuis août 2024. On dresse la liste des endroits où l'on utilise RSA, en commençant par les secrets qui durent.

![Temps pour essayer toutes les clés selon leur longueur, sur une échelle où chaque graduation multiplie par un million](img/cryp-ex-temps.svg)

**Sur le graphe.**

- **Barre rouge.** 56 bits : un clin d'œil.
- **Barre orange.** 80 bits : deux semaines.
- **Barre verte.** 128 bits : bien plus que l'âge de l'univers.
- **Interprétation.** L'échelle avance par multiplications. Quelques bits de plus changent tout.

## Exercice 7 — Pourquoi RSA fonctionne (exercice pivot : arithmétique)

**Difficulté : 5/5**

**Énoncé.** On prend $p = 5$, $q = 11$ et $e = 3$.

**Rappel.** Le cours [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) donne les règles sur les puissances : $m^{a + b} = m^a\,m^b$ et $(m^a)^b = m^{ab}$. On admet le petit théorème de Fermat : si $p$ est premier et ne divise pas $m$, alors $m^{p-1} \equiv 1$ modulo $p$.

1. Calculez $n$, $(p - 1)(q - 1)$, puis vérifiez que $d = 27$ convient.
2. Chiffrez $m = 9$.
3. Démontrez que déchiffrer redonne toujours $m$.
4. Comment un espion casse-t-il cet exemple ? Que change une vraie taille ?
5. Le même message donne toujours le même chiffré. En quoi est-ce gênant ?

**Solution**

1. **$n = 55$ et $(p - 1)(q - 1) = 40$.** $3 \times 27 = 81 = 2 \times 40 + 1$.

2. **14.** $9^3 = 729 = 13 \times 55 + 14$.

3. **On montre que $m^{ed}$ et $m$ ont le même reste.**

::: demonstration

**Données.** $p$ et $q$ premiers et différents, $n = p\,q$, et $e\,d = 1 + k\,(p - 1)(q - 1)$ avec $k$ entier positif.

**On cherche.** À montrer que $m^{ed} \equiv m$ modulo $n$, pour tout entier $m$.

**Raisonnement.** Raisonnement par disjonction de cas : on sépare selon que $p$ divise $m$ ou non, puis on fait de même avec $q$.

:::: calcul Travailler avec un seul nombre premier
- [3] Si $p$ divise $m$, les nombres $m^{ed}$ et $m$ ont tous deux un reste nul modulo $p$.
- [3] Sinon, on écrit $m^{ed} = m \times \left(m^{p-1}\right)^{k(q-1)}$. D'après Fermat, la parenthèse vaut 1 modulo $p$.
- [4] Dans les deux cas, $p$ divise $m^{ed} - m$. De même, $q$ divise $m^{ed} - m$. Deux nombres premiers différents qui divisent un nombre ont leur produit qui le divise aussi.
- [1] Donc :

  $$m^{ed} \equiv m \pmod{p\,q}$$

::::

**Conclusion.** Déchiffrer redonne le message, pour tout $m$ entre 0 et $n - 1$. Ces nombres sont sans unité.

:::

4. **Il factorise 55 de tête**, trouve 40, puis $d$. Avec deux nombres premiers de 1 536 bits chacun, personne ne sait le faire.

5. **On peut deviner.** Si le message est « oui » ou « non », l'espion chiffre les deux avec la clé publique, et compare. On ajoute donc du hasard avant de chiffrer. Les bibliothèques le font, et c'est une raison de plus de s'en servir.

```python run
from math import gcd

P, Q, E = 5, 11, 3
N, PHI = P * Q, (P - 1) * (Q - 1)
D = pow(E, -1, PHI)
print("n, phi, d :", N, PHI, D)
print("9 chiffré :", pow(9, E, N))
print("déchiffré :", pow(pow(9, E, N), D, N))
print("vrai pour tous les messages :",
      all(pow(pow(m, E, N), D, N) == m for m in range(N)))


def factor(n):
    """Try every divisor: fine for toys only."""
    tries = 0
    for candidate in range(2, n):
        tries += 1
        if n % candidate == 0:
            return candidate, n // candidate, tries


for n in (55, 3233, 999962000357):
    p, q, tries = factor(n)
    print(f"{n} = {p} × {q}, trouvé en {tries} essais")
print("3 et 40 sans diviseur commun :", gcd(E, PHI) == 1)
```

**Ce que cela représente.**

- **Données.** Deux nombres premiers et un exposant public.
- **Méthode.** On calcule $c = m^e \bmod n$, puis $c^d \bmod n$.
- **Résultat.** $14^{27} \bmod 55 = 9$ : le message revient.
- **Interprétation.** Un théorème de 1640 sur les restes protège les achats d'aujourd'hui.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Avec quelle clé signe-t-on ?
2. Pourquoi combiner chiffrement asymétrique et symétrique ?
3. À quoi sert un certificat ?
4. Que protège l'échange de Diffie-Hellman, et que laisse-t-il passer ?
5. Une clé privée vient de fuir. Quel cours donne les gestes à faire ?

**Solution**

1. **La clé privée.** À revoir : [Trois recettes](#trois-recettes).
2. **Le premier permet de se mettre d'accord, le second va vite.** À revoir : [Ce que fait votre navigateur](#ce-que-fait-votre-navigateur).
3. **À savoir à qui appartient une clé publique.** À revoir : [Le sceau et la carte d'identité](#le-sceau-et-la-carte-d-identite).
4. **Il protège de l'écoute, et laisse passer un déguisement.** À revoir : [Exercice 3](#exercice-3-le-secret-crie-sur-la-place).
5. **Réagir à un incident.** À revoir : [réagir à un incident](reagir-a-un-incident.md).

## L'essentiel

- Le cadenas se donne, la clé se garde.
- On signe avec la clé privée, on vérifie avec la clé publique.
- Le certificat relie un nom à une clé.
- Chiffrer protège du regard. Signer protège du faux.
- On n'invente jamais son propre chiffrement.
- Trois formules :
  - $\boldsymbol{(g^a)^b = (g^b)^a}$ pour le secret commun
  - $\boldsymbol{c = m^e \bmod n}$ pour chiffrer
  - $\boldsymbol{m = c^d \bmod n}$ pour déchiffrer
- Image mentale : les deux pots de peinture.

# Récapitulatif / antisèche

| Besoin | Outil | À éviter |
|---|---|---|
| Fichier intact | SHA-256 | MD5 et SHA-1, cassés |
| Auteur prouvé | signature | un simple nom en bas de page |
| Disque ou base à protéger | AES, avec contrôle d'intégrité | la clé rangée à côté |
| Site web | TLS, dans sa version la plus récente | les versions plus anciennes |
| Mot de passe | fonction lente avec sel | une empreinte rapide |
| Clé privée | coffre, droits limités, renouvellement | un courriel, un dépôt de code |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R3.09.
- [Agence nationale de la sécurité des systèmes d'information (ANSSI), mécanismes cryptographiques](https://messervices.cyber.gouv.fr/guides/mecanismes-cryptographiques) : les tailles de clé recommandées.
- [Norme RFC 8446, protocole TLS](https://datatracker.ietf.org/doc/html/rfc8446) : le protocole du cadenas, en anglais.
- [D. Boneh et V. Shoup, université Stanford, *A Graduate Course in Applied Cryptography*](https://crypto.stanford.edu/~dabo/cryptobook/) : le livre complet et gratuit, en anglais.
- [Institut de mesure américain (NIST), norme FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) : l'échange de clés qui résiste au calcul quantique, août 2024.

## Vidéos et liens

- [Vidéos : Diffie-Hellman, RSA et certificats expliqués (YouTube)](https://www.youtube.com/results?search_query=diffie+hellman+rsa+certificat+tls+explication+francais)
- [Protéger une base de données](../bases-de-donnees/proteger-une-base.md) : où ranger une clé.
