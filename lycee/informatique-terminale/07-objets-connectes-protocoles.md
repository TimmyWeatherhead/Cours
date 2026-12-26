---
id: Timmy-INF-TLE-OCON-001
titre: Objets connectés : MQTT, LoRaWAN, protocoles IoT et edge computing
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, objets connectés, IoT, MQTT, LoRaWAN, protocoles, edge computing, capteurs, JSON]
ordre: 7
resume: Les objets connectés de la cellule de palettisation (capteurs de pression, débit, température) publient leurs mesures sur un broker MQTT organisé en sujets (topics) ; les capteurs éloignés de l'atelier utilisent LoRaWAN (trames de 50 o, portée 2 km, faible débit). Le edge computing traite localement (moyenne, seuil d'alarme) avant d'envoyer un seul résumé JSON.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [IHM web avancée et RGAA](06-ihm-web-avancee.md) · [sécurisation TLS/HTTPS](05-securisation-communications.md) · [réseaux et protocoles en 1re](../informatique-premiere/09-reseaux-routage-protocoles.md) · **Sert à** : [calcul distribué et big data](08-calcul-distribue-big-data.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Architectures matérielles, systèmes d'exploitation et réseaux » : protocoles de communication et sécurisation des échanges

> **Au-delà du programme** · les objets connectés, les protocoles MQTT et LoRaWAN et le traitement au plus près du capteur vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- prévoir les messages reçus par un abonné (exercice 1) ;
- convertir des mesures dans le Système international (exercice 2) ;
- calculer le débit d'un réseau de capteurs (exercice 3) ;
- décider d'une alarme près du capteur (exercice 4) ;
- choisir une qualité de service (exercice 6) ;
- décrire une chaîne complète, énergie comprise (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des capteurs publient, des clients s'abonnent : MQTT

Dans la cellule de palettisation, le capteur de dépression des ventouses, le débitmètre d'air et le thermomètre sont des **objets connectés**. Ils mesurent, puis publient leur mesure sur un **broker MQTT** (serveur de messages). Le broker répartit chaque message selon son **sujet** (topic) : `cellule/pression` reçoit `-59000` (Pa), `cellule/palette/2/etat` reçoit `OK`.

Un petit automate comme le M221 passe par une passerelle, qui publie pour lui. Le tableau de bord **s'abonne** au sujet `cellule/#` (le `#` désigne tous les sous-sujets) et reçoit les 5 messages. C'est le schéma **publication/abonnement** (publish/subscribe), léger, adapté à l'IoT.

![Architecture MQTT : les capteurs et l'automate M221 publient sur le broker (cellule/pression -59000, cellule/debit 0.5, cellule/temperature 23, cellule/palette/2/etat OK, cellule/defaut en JSON) ; le tableau de bord et l'historian abonnés à cellule/# reçoivent les 5 messages ; publication JSON de 68 octets](img/07-mqtt.svg)

## LoRaWAN pour les capteurs lointains, sur pile

Certains capteurs de l'atelier sont à 2 km du bâtiment (portée 2 km = 2000 m) et tournent sur pile : ils utilisent **LoRaWAN**, un réseau longue portée et faible débit. Chaque capteur envoie une trame de 50 octets par minute : 10 capteurs → 500 o/min = 66,7 bit/s.

Une trame dure 0,080 s à 5 kbit/s, soit 0,008 J à 0,1 W : des années d'autonomie sur pile. Le débit de 5 kbit/s est un ordre de grandeur : en Europe, LoRaWAN va de 250 bit/s, au plus loin, à 50 kbit/s. Le serveur ne reçoit qu'une mesure toutes les 60 s : on envoie peu, mais loin.

![LoRaWAN dans l'atelier : 10 capteurs sur pile envoient chacun 50 o/min (500 o/min = 8,3 o/s = 66,7 bit/s) vers la passerelle sur une portée de 2 km = 2000 m ; une trame de 50 o dure 0,080 s à 5 kbit/s, soit 0,008 J à 0,1 W ; une mesure toutes les 60 s](img/07-lorawan.svg)

::: facile
Les capteurs envoient leurs mesures au broker.

Le broker trie les messages par sujet.

La page web lit seulement le sujet utile.

Un capteur lointain envoie peu et loin.
:::

::: facile
Le capteur est loin et marche sur pile.
Il envoie de petits messages.
Il dort presque tout le temps.
Sa pile dure donc longtemps.
:::

## Edge computing : traiter avant d'envoyer

Plutôt que d'envoyer 3 mesures brutes de pression, le **nœud embarqué** (edge) calcule localement la moyenne (-59 267 Pa = -59,3 kPa), puis la compare au seuil d'alarme. Ici, l'alarme surveille une aspiration trop forte, au-delà de -60 000 Pa : pas d'alarme.

Une aspiration trop faible, qui laisserait tomber le colis, demanderait un second seuil. Le nœud n'envoie ensuite qu'un seul résumé JSON de 71 octets. Le réseau de l'atelier ne transporte que l'utile ; seules les alertes remontent.

![Edge computing : les 3 mesures -58200, -59100, -60500 Pa sont moyennées localement en -59267 Pa = -59,3 kPa, comparées au seuil -60000 Pa (moyenne au-dessus, pas d'alarme), et un seul message JSON de 71 octets est envoyé au lieu de 3 mesures brutes](img/07-edge.svg)

```mermaid
flowchart TB
    A["capteurs de la cellule<br/>(pression, débit, température)"] --> B["broker MQTT<br/>(publication / abonnement)"]
    C["capteurs lointains<br/>(LoRaWAN, sur pile)"] --> D["passerelle LoRa<br/>→ réseau IP"]
    B --> E["nœud edge :<br/>moyenne, seuil, filtre"]
    D --> E
    E --> F["tableau de bord<br/>et cloud (HTTPS)"]
```

::: facile
Un petit ordinateur est près des capteurs.
Il fait la moyenne des mesures.
Il compare avec une limite.
Il envoie seulement un résumé.
:::

> **À retenir** : MQTT sert à publier et à s'abonner par sujets, avec des messages légers. LoRaWAN porte loin, à faible débit, pour des capteurs sur pile. L'edge computing traite les mesures sur place et n'envoie que les résumés et les alertes.

# Les formules

## Le débit d'un réseau de capteurs

Si $n$ capteurs envoient chacun une trame de $T$ octets toutes les $\Delta t$ secondes, le débit agrégé vaut :

$$D = \frac{n \times 8 \times T}{\Delta t}\;\text{bit}/\text{s}$$

**Ce que cela représente.**

- **Données.** $n = 10$ capteurs LoRa, $T = 50\,\text{o}$, $\Delta t = 60\,\text{s}$.
- **Résultat.** $D = 10 \times 8 \times 50 / 60 = 66{,}7\,\text{bit}/\text{s}$ (500 o/min = 8,3 o/s).
- **Interprétation.** Un réseau de capteurs est un filet d'eau (66,7 bit/s) comparé au réseau de l'atelier (100 Mbit/s) : d'où des protocoles légers et des messages courts.

## La durée et l'énergie d'une trame

Une trame de $T$ octets à un débit $D$ dure $t = 8T/D$ ; l'énergie d'émission à la puissance $P$ vaut :

$$t = \frac{8\,T}{D}\;\text{s} \qquad E = P \times t\;\text{J}$$

**Ce que cela représente.**

- **Données.** $T = 50\,\text{o}$, $D = 5\,\text{kbit}/\text{s} = 5\,000\,\text{bit}/\text{s}$, $P = 0{,}1\,\text{W}$.
- **Résultat.** $t = 400 / 5\,000 = 0{,}080\,\text{s}$ ; $E = 0{,}1 \times 0{,}080 = 0{,}008\,\text{J}$ par trame.
- **Interprétation.** Quelques millièmes de joule par trame : c'est ce qui donne des années d'autonomie sur une pile.

## Le prétraitement edge : moyenne et seuil

Le nœud edge calcule la moyenne de $k$ mesures puis compare au seuil $s$ :

$$\bar{x} = \frac{1}{k}\sum_{i=1}^{k} x_i \qquad \text{alarme si } \bar{x} < s$$

**Ce que cela représente.**

- **Données.** 3 mesures de pression : -58 200, -59 100, -60 500 Pa ; seuil $s = -60\,000\,\text{Pa}$.
- **Résultat.** $\bar{x} = -59\,267\,\text{Pa} = -59{,}3\,\text{kPa} > s$ : pas d'alarme ; un seul JSON de 71 o part au lieu de 3 mesures brutes.
- **Interprétation.** L'edge filtre le bruit et ne remonte que l'essentiel.

::: demonstration La moyenne est au-dessus du seuil
**Données.** $x_1 = -58\,200$, $x_2 = -59\,100$, $x_3 = -60\,500\,\text{Pa}$, $s = -60\,000\,\text{Pa}$.

**On cherche.** $\bar{x}$ et la décision d'alarme.

**Raisonnement.** Démonstration directe.
**Étape 1.** $\bar{x} = (-58\,200 - 59\,100 - 60\,500)/3 = -177\,800/3 \approx -59\,267\,\text{Pa}$.
**Étape 2.** Comparaison : $-59\,267 > -60\,000$ (moins négatif = au-dessus du seuil).

**Conclusion.** Pas d'alarme. Analyse d'unités : Pa = kg·m⁻¹·s⁻².

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$ | nombre de capteurs | 10 capteurs LoRa |
| $T$ | taille d'une trame (o) | 50 o |
| $\Delta t$ | intervalle entre trames (s) | 60 s |
| $D$ | débit (bit/s) | 66,7 bit/s |
| $P$ | puissance d'émission (W) | 0,1 W |
| $\bar{x}$, $s$ | moyenne et seuil (Pa) | -59 267 Pa, -60 000 Pa |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Ce chapitre utilise des pressions en pascals : $1\,\text{Pa} = 1\,\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}$. Les débits d'air sont en $\text{m}^3/\text{s}$, les températures en kelvins et les longueurs en mètres. Les tailles sont en octets et les débits du réseau en bit/s.

**Les relevés des capteurs de la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221).** Trois conversions avant tout calcul :

- pression des ventouses : $-59\,\text{kPa} = -59 \times 1000 = -59\,000\,\text{Pa}$ (1 kPa = $10^3$ Pa) ; vérification : $-59\,000 \div 1000 = -59\,\text{kPa}$ ✓ ;
- débit d'air : $0{,}5\,\text{m}^3/\text{h} = 0{,}5 / 3600\,\text{m}^3/\text{s} = 0{,}000139\,\text{m}^3/\text{s}$ (1 h = 3600 s) ; vérification : $0{,}000139 \times 3600 = 0{,}5\,\text{m}^3/\text{h}$ ✓ ;
- température : $23\,^{\circ}\text{C} = 23 + 273{,}15 = 296{,}15\,\text{K}$ ; vérification : $296{,}15 - 273{,}15 = 23\,^{\circ}\text{C}$ ✓.

**L'énergie du convoyeur sur 2 heures.** Le convoyeur de 48 W tourne 2 h : on convertit la durée en secondes avant le calcul, $2\,\text{h} = 7200\,\text{s}$, puis :

$$E = P \times t = 48\,\text{W} \times 7200\,\text{s} = 345\,600\,\text{J} = 0{,}096\,\text{kWh}$$

(car $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$). Vérification : $345\,600\,\text{J} \div 3{,}6\times10^6 = 0{,}096\,\text{kWh}$ ✓ et $345\,600\,\text{J} \div 7200\,\text{s} = 48\,\text{W}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $D = n \times 8T / \Delta t$ | $T$ en o, $\Delta t$ en s | o × 8 = bit ; bit ÷ s = bit/s ✓ |
| $t = 8T/D$ | o et bit/s | bit ÷ bit/s = s ✓ |
| $E = P \times t$ | W × s | J ✓ |
| $\bar{x} = \frac{1}{k}\sum x_i$ | $x_i$ en Pa | moyenne de Pa = Pa ✓ |
| $1\,\text{kPa} = 10^3\,\text{Pa}$ | Pa = kg·m⁻¹·s⁻² | préfixe kilo décimal ✓ |
| $Q = V / 3600$ | $\text{m}^3/\text{h}$ → $\text{m}^3/\text{s}$ | $\text{m}^3 \div \text{s}$ ✓ |
| $T(\text{K}) = T(^{\circ}\text{C}) + 273{,}15$ | K (unité de base) | °C + constante = K ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir en SI (Pa, m³/s, K, m, s, J) **avant** le calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["ch. 6 : IHM web,<br/>RGAA"] --> B["ch. 7 : MQTT, LoRaWAN,<br/>edge computing"]
    B --> C["ch. 8 : big data,<br/>MapReduce distribué"]
    A --> D["ch. 5 : TLS sécurise<br/>les échanges IoT"]
    B --> E["ch. 4 : stockage NoSQL<br/>des relevés JSON"]
```

Le [chapitre 6](06-ihm-web-avancee.md) affichait les données de la cellule dans un tableau de bord web ; ce chapitre explique d'où viennent ces données : des capteurs qui publient en MQTT ou LoRaWAN. La [sécurisation](05-securisation-communications.md) (TLS) protège ces échanges, et le [stockage NoSQL](04-bases-de-donnees-avancees.md) (documents JSON) archive les relevés. Le [chapitre 8](08-calcul-distribue-big-data.md) distribuera ensuite le traitement de ces masses de mesures.

# Exemple travaillé

**Mettre en place la chaîne IoT de la cellule de palettisation : simuler le broker MQTT, publier un relevé capteur en JSON, convertir les mesures en SI.**

**Étape 1, simuler le broker et l'abonnement.** Une liste de messages (topic, payload) joue le rôle du broker ; l'abonné à `cellule/#` reçoit tout ce qui commence par `cellule/` :

```python run
import json

bus = [
    ("cellule/pression", "-59000"),
    ("cellule/debit", "0.5"),
    ("cellule/temperature", "23"),
    ("cellule/palette/2/etat", "OK"),
    ("cellule/defaut", '{"id": "d2", "gravite": 3}'),
]

recus = [(t, p) for t, p in bus if t.startswith("cellule/")]
print("messages reçus :", len(recus))
for t, p in recus:
    print(" ", t, "->", p)

payload = json.dumps({"capteur": "pression_ventouse", "valeur_Pa": -59000,
                     "unite": "Pa"})
print("publication JSON :", payload, "=", len(payload), "octets")
```

**Étape 2, convertir les relevés en SI avant stockage.**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

p_kpa = -59.0
p_pa = p_kpa * 1000
print("dépression :", fr(p_kpa, 0), "kPa =", fr(p_pa, 0), "Pa")
print("vérification :", fr(p_pa / 1000, 0), "kPa")

q_m3h = 0.5
q_m3s = q_m3h / 3600
print("débit :", fr(q_m3h, 1), "m3/h =",
      format(q_m3s, ".6f").replace(".", ","), "m3/s")

t_c = 23
t_k = t_c + 273.15
print("température :", fr(t_c, 0), "degC =", fr(t_k, 2), "K")

t_s = 2 * 3600
print("convoyeur : E = 48 W x", t_s, "s =", fr(48.0 * t_s, 0), "J =",
      fr(48.0 * t_s / 3.6e6, 3), "kWh")
```

**Étape 3, calculer le débit du réseau LoRa et l'énergie d'une trame.**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

taille_trame_o = 50
nb_capteurs = 10
debit_o_min = taille_trame_o * nb_capteurs
print("débit capteurs :", debit_o_min, "o/min =", fr(debit_o_min / 60, 1),
      "o/s")
debit_bit_s = debit_o_min * 8 / 60
print("soit", fr(debit_bit_s, 1), "bit/s")
print("portée LoRa : 2 km =", 2 * 1000, "m")

debit_lora = 5 * 1000
t_trame = taille_trame_o * 8 / debit_lora
print("durée d'une trame à 5 kbit/s :", fr(t_trame, 3), "s")
print("énergie d'émission à 0,1 W :", fr(0.1 * t_trame, 3), "J par trame")
```

**Sur le schéma.**

- **Données lues.** 5 messages MQTT reçus ; -59 000 Pa, 0,000139 m³/s, 296,15 K ; 66,7 bit/s LoRa, portée 2000 m. Trame de 0,080 s et 0,008 J ; convoyeur 345 600 J = 0,096 kWh en 2 h.
- **Vérification du calcul.** $10 \times 8 \times 50 / 60 = 66{,}7\,\text{bit}/\text{s}$ ✓ ; $-59 \times 1000 = -59\,000\,\text{Pa}$ ✓ ; $0{,}5/3600 = 0{,}000139\,\text{m}^3/\text{s}$ ✓ ; $23 + 273{,}15 = 296{,}15\,\text{K}$ ✓ ; $48 \times 7200 = 345\,600\,\text{J}$ ✓.
- **Interprétation.** Le broker découple les producteurs (capteurs, M221) des consommateurs (tableau de bord, historian) ; les conversions SI sont faites avant stockage.

**Étape 4, interpréter pour l'atelier.** Le tableau de bord reçoit en temps réel la pression des ventouses en Pa (stockée) affichée en kPa (lisible). Les capteurs LoRa du bout de l'atelier (2000 m) tiennent des années sur pile.

# Pièges classiques

> **Piège classique** : envoyer toutes les mesures brutes au cloud. 10 capteurs × 1 trame/min de 50 o montent vite en volume et en énergie. Sans traitement local, la pile s'use plus vite et le réseau se charge. **Détection** : prétraiter localement (moyenne, seuil) et n'envoyer que les résumés/alertes — ici 71 o au lieu de 3 mesures brutes.

> **Piège n°2** : confondre MQTT et HTTP. MQTT est un protocole de **publication/abonnement** persistant, très léger (en-tête de 2 octets minimum), fait pour l'IoT ; HTTP fait une requête et attend une réponse, à chaque fois. **Détection** : capteurs sur pile, messages fréquents → MQTT ; page web ponctuelle → HTTP/HTTPS.

> **Piège n°3** : oublier les unités dans les messages IoT. Un payload `-59000` sans unité se lit en Pa ou en kPa selon le capteur : la confusion change la valeur d'un facteur 1000. **Détection** : inclure l'unité dans le sujet ou le JSON (`"unite": "Pa"`), et convertir en SI avant tout calcul (kPa → Pa, m³/h → m³/s, °C → K).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Abonnement MQTT à un sujet

**Difficulté : 1/5**

Un bus MQTT contient 5 messages (voir l'exemple). Écrire en Python la liste des messages reçus par un client abonné à `cellule/#`. Combien en reçoit-il ? Publier un relevé capteur en JSON et donner sa taille en octets.

**Solution**

```python run
import json

bus = [
    ("cellule/pression", "-59000"),
    ("cellule/debit", "0.5"),
    ("cellule/palette/2/etat", "OK"),
]

recus = [(t, p) for t, p in bus if t.startswith("cellule/")]
print("abonné à cellule/# :", len(recus), "messages reçus")

payload = json.dumps({"capteur": "pression_ventouse", "valeur_Pa": -59000,
                     "unite": "Pa"})
print("JSON publié :", len(payload), "octets")
```

3 messages reçus ; le JSON publié fait 68 octets.

::: demonstration Le joker # recouvre tous les sous-sujets
**Données.** Des topics `cellule/pression`, `cellule/debit`, `autre/x`.

**On cherche.** Ceux qui commencent par `cellule/`.

**Raisonnement.** Démonstration directe.
**Étape 1.** `cellule/#` signifie « cellule » suivi de n'importe quelle suite de niveaux.
**Étape 2.** Le filtre `startswith("cellule/")` rend exactement ces messages.

**Conclusion.** L'abonné reçoit tout le sous-arbre `cellule/…`. Analyse d'unités : octets pour le JSON.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 2 — Conversions SI des capteurs

**Difficulté : 2/5**

Convertir en unités SI, avant tout calcul : -59 kPa en Pa, 0,5 m³/h en m³/s, 23 °C en K. Vérifier chaque conversion en sens inverse.

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

p_pa = -59.0 * 1000
print("-59 kPa =", fr(p_pa, 0), "Pa ; inverse :", fr(p_pa / 1000, 0), "kPa")

q_m3s = 0.5 / 3600
print("0,5 m3/h =", format(q_m3s, ".6f").replace(".", ","),
      "m3/s ; inverse x3600 :", fr(q_m3s * 3600, 1), "m3/h")

t_k = 23 + 273.15
print("23 degC =", fr(t_k, 2), "K ; inverse :", fr(t_k - 273.15, 0), "degC")
```

-59 000 Pa ; 0,000139 m³/s ; 296,15 K. Vérifications inverses OK ✓.

::: demonstration Trois conversions SI
**Données.** kPa, m³/h, °C.

**On cherche.** Pa, m³/s, K.

**Raisonnement.** Démonstration directe.
**Étape 1.** $1\,\text{kPa} = 10^3\,\text{Pa}$ ; $1\,\text{h} = 3600\,\text{s}$ ; $T(\text{K}) = T(^{\circ}\text{C}) + 273{,}15$.

**Conclusion.** Conversions faites avant le calcul, en unités SI. Analyse d'unités : Pa, m³/s, K.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 3 — Débit agrégé du réseau LoRa

**Difficulté : 3/5**

10 capteurs LoRa envoient chacun une trame de 50 o toutes les 60 s. Calculer le débit en o/min, o/s puis bit/s. Une trame dure combien de temps à 5 kbit/s, et quelle énergie à 0,1 W ?

**Solution**

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n, T, dt = 10, 50, 60
debit_o_min = n * T
print("débit :", debit_o_min, "o/min =", fr(debit_o_min / 60, 1), "o/s =",
      fr(debit_o_min * 8 / 60, 1), "bit/s")

D = 5 * 1000
t = 8 * T / D
print("durée trame :", fr(t, 3), "s ; énergie à 0,1 W :", fr(0.1 * t, 3), "J")
```

500 o/min = 8,3 o/s = 66,7 bit/s ; trame de 0,080 s ; énergie 0,008 J.

::: demonstration Débit = débit unitaire × nombre
**Données.** $n$ capteurs, trame $T$ o toutes les $\Delta t$ s.

**On cherche.** $D$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque capteur débite $8T/\Delta t$ bit/s.
**Étape 2.** Les $n$ capteurs s'ajoutent : $D = n \times 8T/\Delta t = 66{,}7\,\text{bit}/\text{s}$.

**Conclusion.** Un filet d'eau comparé aux 100 Mbit/s de l'atelier. Analyse d'unités : bit/s, s, J.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 4 — Edge : moyenne et seuil d'alarme

**Difficulté : 3/5**

Le nœud edge reçoit 3 mesures de pression : -58 200, -59 100, -60 500 Pa. Calculer la moyenne, la convertir en kPa, comparer au seuil d'alarme -60 000 Pa et décider. Combien d'octets fait le résumé JSON envoyé au lieu des 3 mesures brutes ?

**Solution**

```python run
import json

def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

mesures_pa = [-58200, -59100, -60500]
moyenne = sum(mesures_pa) / len(mesures_pa)
print("moyenne :", fr(moyenne, 0), "Pa =", fr(moyenne / 1000, 1), "kPa")
seuil_pa = -60000
print("alarme si moyenne <", seuil_pa, "Pa ; ici :",
      "OUI" if moyenne < seuil_pa else "NON")

payload = json.dumps({"capteur": "pression_ventouse",
                     "moyenne_Pa": round(moyenne), "nb_mesures": 3})
print("résumé JSON :", len(payload), "octets")
```

Moyenne -59 267 Pa = -59,3 kPa, au-dessus de -60 000 Pa : pas d'alarme. Le résumé fait 71 octets.

::: demonstration Décision locale au seuil
**Données.** Moyenne $\bar{x}$ et seuil $s$ en Pa.

**On cherche.** La décision.

**Raisonnement.** Démonstration directe.
**Étape 1.** $\bar{x} = -177\,800/3 \approx -59\,267\,\text{Pa}$.
**Étape 2.** $-59\,267 > -60\,000$ : la moyenne reste au-dessus du seuil (l'aspiration est moins forte que la limite).

**Conclusion.** Pas d'alarme ; seul le résumé (71 o) est envoyé. Analyse d'unités : Pa, o.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 5 — Énergie du convoyeur en kWh

**Difficulté : 4/5**

Le convoyeur de la cellule (48 W) tourne 2 h. Convertir la durée en secondes, calculer l'énergie en joules, puis en kWh (1 kWh = 3,6 × 10⁶ J). Vérifier en revenant aux watts. Quel serait le coût à 0,20 €/kWh ?

**Solution**

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

t_s = 2 * 3600
E_j = 48.0 * t_s
E_kwh = E_j / 3.6e6
print("E = 48 W x", t_s, "s =", fr(E_j, 0), "J =", fr(E_kwh, 3), "kWh")
print("vérification :", fr(E_j / t_s, 0), "W")
print("coût à 0,20 €/kWh :", fr(E_kwh * 0.20, 3), "EUR")
```

$E = 345\,600\,\text{J} = 0{,}096\,\text{kWh}$ ; vérification $345\,600/7200 = 48\,\text{W}$ ✓ ; coût ≈ 0,019 €.

::: demonstration Énergie en kWh
**Données.** $P = 48\,\text{W}$, $t = 2\,\text{h} = 7200\,\text{s}$.

**On cherche.** $E$ en J puis en kWh.

**Raisonnement.** Démonstration directe.
**Étape 1.** $E = P \times t = 345\,600\,\text{J}$.
**Étape 2.** $1\,\text{kWh} = 1000\,\text{W} \times 3600\,\text{s} = 3{,}6\times10^6\,\text{J}$.

**Conclusion.** $E = 0{,}096\,\text{kWh}$. Analyse d'unités : J = W·s, kWh = 3,6 MJ.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 6 — QoS MQTT et fiabilité

**Difficulté : 4/5**

MQTT propose 3 niveaux de qualité de service (QoS) : 0 = au plus une fois (perte possible), 1 = au moins une fois (doublon possible), 2 = exactement une fois. Pour les défauts de la cellule (`cellule/defaut`), lequel choisir et pourquoi ? Simuler en Python un envoi en QoS 1 avec acquittement.

**Solution**

```python run
envoyes = [("cellule/defaut", '{"id": "d2", "gravite": 3}')]
recu = []
acquitte = False
for t, p in envoyes:
    recu.append((t, p))
    acquitte = True  # le broker renvoie PUBACK
print("QoS 1 : message reçu :", len(recu) == 1, "; acquitte (PUBACK) :",
      acquitte)
print("un défaut perdu serait invisible en production : QoS 1 garantit la délivrance")
```

Pour `cellule/defaut`, on choisit le **QoS 1** (au moins une fois) : un défaut perdu serait invisible en production, et un doublon est gérable (clé `id` unique). Le QoS 0 convient aux mesures périodiques (une perte passe inaperçue), le QoS 2 aux ordres qu'il ne faut jamais exécuter deux fois.

::: demonstration QoS 1 = au moins une fois
**Données.** Un message publié en QoS 1.

**On cherche.** La garantie de délivrance.

**Raisonnement.** Démonstration directe.
**Étape 1.** L'émetteur envoie PUBLISH, attend PUBACK du broker, renvoie tant qu'il n'a pas l'acquittement.
**Étape 2.** Le message est donc délivré au moins une fois ; un doublon est possible si l'acquittement est perdu.

**Conclusion.** QoS 1 pour les alertes ; dédupliquer par identifiant. Analyse d'unités : sans unité.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

## Exercice 7 — Chaîne IoT complète de la cellule de palettisation (exercice pivot : objets connectés)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) est équipée de capteurs connectés. On veut la chaîne IoT complète : messages MQTT, conversions SI des relevés, débit LoRa des capteurs lointains, edge computing sur la pression, et énergie du convoyeur.

![Chaîne IoT de la cellule : capteurs MQTT vers le broker et le nœud edge, capteurs LoRaWAN lointains (500 o/min = 66,7 bit/s, portée 2000 m), automate M221 et tableau de bord web, cloud en HTTPS ; conversions SI : -59 kPa = -59000 Pa, 0,5 m³/h = 0,000139 m³/s, 23 °C = 296,15 K ; edge : moyenne -59267 Pa, 1 JSON de 71 o ; convoyeur 48 W × 7200 s = 345600 J = 0,096 kWh](img/07-pivot-cellule.svg)

1. Simuler le broker MQTT (5 messages) et l'abonnement à `cellule/#` ; publier un relevé en JSON (taille en octets).
2. Convertir en SI : -59 kPa → Pa, 0,5 m³/h → m³/s, 23 °C → K, et calculer l'énergie du convoyeur de 48 W sur 2 h (en J puis kWh).
3. Calculer le débit LoRa (10 capteurs × 50 o / 60 s) en bit/s, la durée et l'énergie d'une trame à 5 kbit/s et 0,1 W. Le nœud edge moyenne 3 pressions et décide de l'alarme au seuil -60 000 Pa.

**Rappel.** Le [chapitre 6](06-ihm-web-avancee.md) affichait ces mesures dans le tableau de bord. La conversion SI (bit/s, Pa, m³/s, K, J) suit la règle du [chapitre 5](05-securisation-communications.md) : convertir avant de calculer. Les échanges IoT passent en TLS ([chapitre 5](05-securisation-communications.md)) et les relevés se stockent en JSON ([chapitre 4](04-bases-de-donnees-avancees.md)).

**Solution**

```python run
import json

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# 1. broker MQTT
bus = [
    ("cellule/pression", "-59000"),
    ("cellule/debit", "0.5"),
    ("cellule/temperature", "23"),
    ("cellule/palette/2/etat", "OK"),
    ("cellule/defaut", '{"id": "d2", "gravite": 3}'),
]
recus = [(t, p) for t, p in bus if t.startswith("cellule/")]
print("MQTT :", len(recus), "messages reçus par cellule/#")
payload = json.dumps({"capteur": "pression_ventouse", "valeur_Pa": -59000,
                     "unite": "Pa"})
print("JSON publié :", len(payload), "octets")

# 2. conversions SI + energie convoyeur
print("-59 kPa =", fr(-59.0 * 1000, 0), "Pa ; 0,5 m3/h =",
      format(0.5 / 3600, ".6f").replace(".", ","), "m3/s ; 23 degC =",
      fr(23 + 273.15, 2), "K")
t_s = 2 * 3600
print("convoyeur : E = 48 W x", t_s, "s =", fr(48.0 * t_s, 0), "J =",
      fr(48.0 * t_s / 3.6e6, 3), "kWh")

# 3. LoRa + edge
D = 10 * 8 * 50 / 60
print("LoRa :", fr(D, 1), "bit/s ; trame :", fr(50 * 8 / 5000, 3), "s ;",
      fr(0.1 * 50 * 8 / 5000, 3), "J")
mesures = [-58200, -59100, -60500]
moy = sum(mesures) / 3
print("edge : moyenne =", fr(moy, 0), "Pa ; alarme (< -60000 Pa) ?",
      "OUI" if moy < -60000 else "NON")
res = json.dumps({"capteur": "pression_ventouse",
                  "moyenne_Pa": round(moy), "nb_mesures": 3})
print("résumé edge :", len(res), "octets")
```

1. 5 messages reçus ; JSON de 68 o ✓.
2. -59 000 Pa ; 0,000139 m³/s ; 296,15 K ; E = 345 600 J = 0,096 kWh ✓.
3. LoRa : 66,7 bit/s ; trame 0,080 s et 0,008 J ; moyenne -59 267 Pa > -60 000 Pa → pas d'alarme ; résumé de 71 o ✓.

::: demonstration Chaîne IoT complète
**Données.** 5 messages MQTT, relevés -59 kPa / 0,5 m³/h / 23 °C, 10 capteurs LoRa × 50 o/60 s, convoyeur 48 W × 2 h, 3 mesures de pression.

**On cherche.** Le bilan IoT de la cellule.

**Raisonnement.** Démonstration directe.
**Étape 1.** MQTT découple capteurs et afficheurs : 5 messages reçus par `cellule/#`.
**Étape 2.** Conversions SI avant calcul : Pa, m³/s, K, J, kWh.
**Étape 3.** LoRaWAN : 66,7 bit/s, trames de 0,080 s (0,008 J), portée 2000 m ; edge : moyenne -59 267 Pa, pas d'alarme, 71 o envoyés.

**Conclusion.** Chaîne complète : mesures → MQTT/LoRa → edge → tableau de bord/cloud, en grandeurs SI homogènes. Analyse d'unités : Pa, m³/s, K, bit/s, s, J, o.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)
:::

**Des capteurs qui publient en MQTT ou LoRaWAN, un edge qui décide localement, des conversions SI avant tout calcul : la cellule de palettisation est connectée de bout en bout.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quel est le rôle du broker MQTT ?
2. Que reçoit un abonné à `cellule/#` ?
3. Pourquoi choisir LoRaWAN pour un capteur lointain sur pile ?
4. Convertir $-59\,\text{kPa}$ en pascals.
5. Quel est l'intérêt de calculer la moyenne près du capteur ?

**Solution**

1. Recevoir les messages et les distribuer aux abonnés. À revoir : [Des capteurs publient, des clients s'abonnent : MQTT](#des-capteurs-publient-des-clients-s-abonnent-mqtt).
2. Tous les messages dont le sujet commence par `cellule/`. À revoir : [Exercice 1 — Abonnement MQTT à un sujet](#exercice-1-abonnement-mqtt-a-un-sujet).
3. Il porte loin et consomme peu, avec un faible débit. À revoir : [LoRaWAN pour les capteurs lointains, sur pile](#lorawan-pour-les-capteurs-lointains-sur-pile).
4. $-59\,000\,\text{Pa}$. À revoir : [Exercice 2 — Conversions SI des capteurs](#exercice-2-conversions-si-des-capteurs).
5. Envoyer un seul résumé au lieu de toutes les mesures. À revoir : [Edge computing : traiter avant d'envoyer](#edge-computing-traiter-avant-d-envoyer).

## L'essentiel

- **MQTT** : broker + sujets (topics), publication/abonnement (`cellule/#`), QoS 0/1/2 :
  - $\boldsymbol{\text{reçu}(c) = \{\,(t,p) : t \text{ commence par le sujet de } c \,\}}$
- **LoRaWAN** : longue portée (2 km = 2000 m), faible débit, capteurs sur pile :
  - $\boldsymbol{D = n \times 8T / \Delta t}$ (bit/s), $\boldsymbol{t = 8T/D}$ (s), $\boldsymbol{E = P \times t}$ (J)
- **Edge computing** : prétraiter localement, n'envoyer que résumés et alertes :
  - $\boldsymbol{\bar{x} = \frac{1}{k}\sum x_i}$, alarme si $\bar{x} < s$
- Conversions SI avant calcul : $1\,\text{kPa} = 10^3\,\text{Pa}$, $1\,\text{h} = 3600\,\text{s}$, $T(\text{K}) = T(^{\circ}\text{C}) + 273{,}15$, $1\,\text{kWh} = 3{,}6\times10^6\,\text{J}$.
- Image mentale : le broker MQTT est une gare de tri des messages. LoRaWAN est le facteur qui va loin avec de petites lettres ; l'edge est le douanier qui ne laisse passer que l'utile.
- En atelier : -59 kPa = -59 000 Pa, 0,5 m³/h = 0,000139 m³/s et 23 °C = 296,15 K. LoRa 66,7 bit/s ; convoyeur 0,096 kWh en 2 h.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Publier/s'abonner à des mesures | MQTT, sujets `cellule/#`, QoS 1 pour les alertes | Les formules, exercice 1 |
| Convertir les relevés en SI | kPa→Pa, m³/h→m³/s, °C→K | Le regard du Système international, ex. 2 |
| Dimensionner un réseau de capteurs | $D = n \times 8T/\Delta t$ bit/s | Exercice 3 |
| Calculer l'autonomie d'un capteur | $t = 8T/D$ s, $E = P \times t$ J | Exercice 3 |
| Décider localement (edge) | moyenne $\bar{x}$, seuil $s$ | Exercice 4 |
| Calculer une facture d'énergie | $E = P \times t$, 1 kWh = 3,6 MJ | Exercice 5 |

# Ressources et liens

## Sources du cours

- [OASIS, *MQTT Version 3.1.1*, en anglais](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html) : sujets, abonnements et qualité de service.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 8376, *les réseaux longue portée à basse consommation, dont LoRaWAN*, en anglais](https://www.rfc-editor.org/rfc/rfc8376) : débits et portée de LoRaWAN.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 8259, *le format JSON*, en anglais](https://www.rfc-editor.org/rfc/rfc8259) : format des messages.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : réseaux et protocoles.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — protocole MQTT, broker, topics, QoS expliqués](https://www.youtube.com/results?search_query=protocole+MQTT+broker+topics+QoS+explication+cours+IoT)
- [YouTube — LoRaWAN, capteurs sur pile, portée et débit](https://www.youtube.com/results?search_query=LoRaWAN+capteurs+pile+portee+debit+explication+cours)
- [YouTube — edge computing vs cloud, traitement local IoT](https://www.youtube.com/results?search_query=edge+computing+vs+cloud+traitement+local+IoT+cours)
