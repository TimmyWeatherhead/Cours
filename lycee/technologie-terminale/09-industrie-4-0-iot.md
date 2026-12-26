---
id: Timmy-TEC-TLE-IIOT-001
titre: Industrie 4.0 : IoT industriel, supervision, MES
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, industrie 4.0, IoT, capteurs connectés, MQTT, OPC UA, Modbus TCP, SCADA, MES, edge, cloud, cybersécurité, IEC 62443, jumeau numérique]
ordre: 9
resume: Dans une usine connectée, les capteurs envoient leurs mesures sur un réseau. On calcule le débit, la taille des données et la bonne fréquence de mesure, puis on protège l'atelier. Fil rouge : les 20 capteurs de la cellule de palettisation.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [objets communicants et IoT (3e)](../../college/technologie-3eme/08-objets-communicants-iot.md) · [chaîne d'information, CAN (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [automatique : Grafcet, API (2de)](../technologie-seconde/04-automatique-grafcet-api-scrutation.md) · [systèmes automatisés et sécurité fonctionnelle (tle ch. 2)](02-systemes-automatises-securite.md) · [maintenance prédictive, GMAO (tle ch. 8)](08-maintenance-predictive.md) · **Sert à** : [développement durable et écoconception (ch. 10)](10-developpement-durable-ecoconception.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · information et communication : numérisation d'un signal, échantillonnage et débit binaire

> **Au-delà du programme** · Les protocoles industriels, la supervision et la cybersécurité sont traités en spécialité ingénierie, innovation et développement durable, puis après le bac.

**À la fin de ce cours, vous saurez :**

- nommer les éléments d'un atelier connecté ;
- calculer un débit et une taille de données (exercices 1, 2, 5 et 7) ;
- choisir une fréquence d'échantillonnage (exercices 3 et 7) ;
- convertir une vitesse de rotation en hertz (exercice 4) ;
- calculer un taux de collecte (exercice 6) ;
- séparer le réseau de l'atelier de celui des bureaux (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'IoT industriel connecte chaque capteur au réseau de l'atelier

L'**IoT** (internet des objets) relie les capteurs de la cellule au réseau de l'atelier, d'adresse 192.168.1.0/24. L'automate M221, à l'adresse 192.168.1.10, lit les capteurs ordinaires. Les vibrations sont trop rapides pour lui : un boîtier dédié les mesure.

Trois protocoles, c'est-à-dire trois façons de parler, sont courants :

- **Modbus TCP** : un appareil demande la valeur d'un registre, l'autre répond ;
- **MQTT** : un capteur publie sa mesure, et tous les abonnés la reçoivent ;
- **OPC UA** : les données portent leur nom, leur unité et leur droit d'accès.

![Plan du réseau : dans la zone atelier, seize capteurs vont à l'automate et quatre capteurs de vibration à un calcul local, puis à la supervision ; un pare-feu les relie à la gestion et au cloud](img/09-archi-iot.svg)

::: facile
Les machines parlent entre elles sur un réseau.
Parfois, on pose une question et on reçoit la réponse.
Parfois, le capteur publie et les abonnés lisent.
Chaque donnée porte son nom et son unité.
:::

## SCADA supervise, le MES pilote la production

Le **SCADA** (système de supervision et d'acquisition de données) affiche l'état de la cellule en direct : mode de marche, alarmes, courbes.

Le **MES** (système d'exécution de la fabrication) organise la production. Il range les ordres de fabrication, garde la trace de chaque palette et note les arrêts. Il reçoit les commandes de l'ERP (progiciel de gestion intégré), le logiciel de gestion de l'entreprise.

::: facile
L'écran de supervision montre la machine en direct.
Il affiche les alarmes.
Un autre logiciel organise le travail de la journée.
Il garde la trace de chaque palette.
:::

## Edge ou cloud : où calculer ?

Le calcul **edge**, ou calcul local, se fait près de la machine. Il est rapide et continue si Internet tombe. Le **cloud**, un centre de données distant, garde l'historique et calcule les tendances. Une alerte urgente se traite donc sur place.

La norme IEC 62443 protège l'atelier. Elle range les machines en **zones** qui ont le même besoin de protection. Les échanges entre deux zones passent par un **conduit**, surveillé par un pare-feu. Un ordinateur de bureau ne peut donc pas joindre directement l'automate.

L'arrêt d'urgence, lui, reste câblé : il ne dépend d'aucun réseau.

::: facile
On peut calculer tout près de la machine : c'est rapide.
On peut aussi calculer loin, dans un centre de données.
Là, on garde les mesures pendant des années.
Un pare-feu protège l'atelier.
Il filtre ce qui entre et ce qui sort.
:::

> **À retenir** : un atelier connecté mesure, affiche, organise et garde la trace. Ses données aident à prévoir les pannes. Le réseau de l'atelier reste séparé de celui des bureaux.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Débit binaire d'un capteur | $D_b$ | $D_b = f_e \times n_{bits}$ | bit/s |
| Taille des données | $T$ | $T = D_b \times t / 8$ | o (octet) |
| Latence réseau | $L$ | $L = t_{réponse} - t_{envoi}$ | s (ms) |
| Fréquence d'échantillonnage, règle de Shannon | $f_e$ | $f_e > 2 f_{max}$ | Hz |
| Taux de collecte | $\tau$ | $\tau = \dfrac{n_{reçues}}{n_{émises}} \times 100$ | % |

## Le débit binaire se calcule capteur par capteur

Un capteur émet $n_{bits}$ par mesure, $f_e$ fois par seconde :

$$D_b = f_e \times n_{bits} \qquad T = \frac{D_b \times t}{8} \;\text{(en octets)}$$

**Ce que cela représente.**

- **Données.** Pour commencer, 20 capteurs lents : 1 mesure/s, 32 bits par mesure ; la cellule tourne 8 h/jour, 220 j/an.
- **Résultat.** $D_b = 20 \times 1 \times 32 = 640\,\text{bit/s}$ ; par jour : $T = \dfrac{640 \times 28\,800}{8} = 2\,304\,000\,\text{o} = 2{,}3\,\text{Mo/jour}$ ; par an : $2{,}304 \times 220 = 506{,}9\,\text{Mo/an} \approx 0{,}5\,\text{Go/an}$.
- **Interprétation.** C'est très peu : une année tient sur une clé USB. Pour des capteurs lents, la taille des données ne pose aucun problème.

::: demonstration Taille annuelle des données de la cellule
**Données.** 20 capteurs, $f_e = 1\,\text{Hz}$, $n = 32\,\text{bit}$, $t = 28\,800\,\text{s/jour} \times 220\,\text{j/an}$.

**On cherche.** Le débit $D_b$ et la taille annuelle $T$ en octets.

**Raisonnement.** Démonstration directe : $D_b = f_e n$ ; $T = D_b t / 8$ (8 bits = 1 octet).
**Étape 1, débit.** $D_b = 1 \times 32 \times 20 = 640\,\text{bit/s}$.
**Étape 2, par jour.** $T_j = 640 \times 28\,800 / 8 = 2\,304\,000\,\text{o} = 2{,}3\,\text{Mo}$.
**Étape 3, par an.** $T_a = 2{,}304 \times 220 = 506{,}9\,\text{Mo} \approx 0{,}5\,\text{Go}$.
:::: calcul Stockage annuel des 20 capteurs
- [4] Debit = 20 capteurs x 1 Hz x 32 bit = 640 bit/s.
- [4] Par jour : 640 bit/s x 28 800 s = 18 432 000 bit = 2 304 000 o = 2,3 Mo.
- [3] Par an : 2,304 Mo x 220 j = 506,9 Mo.
- [2] En Go : 506,9 / 1 000 = 0,507 Go/an.
- [1] T = 0,5 Go/an pour 20 capteurs.
::::

**Conclusion.** $D_b = 640\,\text{bit/s}$ et $T \approx 0{,}5\,\text{Go/an}$. Analyse d'unités : bit/s × s / 8 = o ✓ (1 Go = 10⁹ o) ; Hz = s⁻¹ ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Analog-to-Digital Conversion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Electronic/adc.html)
:::

## Shannon borne la fréquence d'échantillonnage

Un signal contient des variations lentes et rapides. On note $f_{max}$ la plus haute fréquence présente. Pour pouvoir le reconstruire, il faut mesurer plus de deux fois par période :

$$f_e > 2 \, f_{max}$$

**Ce que cela représente.**

- **Données.** Vibration du convoyeur : on veut voir les défauts jusqu'à $f_{max} = 1\,\text{kHz}$. Le moteur, lui, tourne à 24,17 Hz.
- **Résultat.** Il faut $f_e > 2 \times 1\,000 = 2\,000\,\text{Hz}$. On choisit 2 048 Hz, soit $2\,048 \times 16/8 = 4\,096\,\text{o/s}$ en 16 bits.
- **Interprétation.** En dessous de 2 kHz, on verrait de fausses fréquences : c'est le repliement. À 1 000 mesures/s, un signal de 1 500 Hz ressemble à un signal de 500 Hz. Un filtre enlève donc d'abord ce qui dépasse 1 kHz.

![Un signal rapide de 1 500 Hz et un signal lent de 500 Hz passent par les mêmes points de mesure, pris à 1 000 Hz : on ne peut plus les distinguer](img/09-repliement.svg)

## La latence et le taux de collecte qualifient le réseau

$$L = t_{réponse} - t_{envoi} \qquad \tau = \frac{n_{reçues}}{n_{émises}} \times 100$$

**Ce que cela représente.**

- **Données.** La supervision interroge l'automate à l'instant $t_0$ et reçoit la réponse à $t_0 + 8\,\text{ms}$ ; sur 10 000 mesures envoyées, 9 980 reçues.
- **Résultat.** $L = 8\,\text{ms} = 0{,}008\,\text{s}$ ; $\tau = 99{,}8\,\%$.
- **Interprétation.** 8 ms suffisent largement pour un écran. Il manque 0,2 % des mesures : cela ne gêne pas l'affichage, mais on vérifie le câble et le réseau sans fil.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $D_b$ | débit binaire (bit/s) | 640 bit/s |
| $T$ | taille des données (o, Mo, Go) | 0,5 Go/an |
| $f_e$, $f_{max}$ | fréquences (Hz) | 2 048 Hz et 1 000 Hz |
| $L$ | latence (ms) | 8 ms |
| $\tau$ | taux de collecte (%) | 99,8 % |
| réseau | adressage IPv4 | 192.168.1.0/24, M221 en .10 |

## Le regard du Système international

Les grandeurs du numérique s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute le hertz dérivé $1\text{Hz} = 1\text{s}^{-1}$. La milliseconde de latence et le bit/octet se convertissent **avant** le calcul (le bit et l'octet sont des unités usuelles du numérique, hors SI : 1 o = 8 bit).

**La latence du réseau, en secondes.** L'automate répond en $L = 8\,\text{ms}$ ; $1\text{ ms} = 10^{-3}\,\text{s}$, donc $L = 8 \times 10^{-3}\,\text{s} = 0{,}008\,\text{s}$. Le débit $D_b = 640\,\text{bit/s}$ ; en octets par seconde : $\dfrac{640}{8} = 80\,\text{o/s}$. Sur une journée de 28 800 s :

$$T = 80\,\text{o/s} \times 28\,800\,\text{s} = 2\,304\,000\,\text{o} = 2{,}3\,\text{Mo}$$

**La fréquence de rotation du moteur, en hertz.** $N = 1\,450\,\text{tr/min}$ : $f = \dfrac{1\,450}{60} = 24{,}17\,\text{Hz} = 24{,}17\,\text{s}^{-1}$ (1 tr/min = $\dfrac{1}{60}\,\text{Hz}$).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $D_b = f_e \, n_{bits}$ | $f_e$ en Hz = s⁻¹, $n$ en bit | s⁻¹ × bit = bit/s ✓ |
| $T = D_b \, t / 8$ | $D_b$ en bit/s, $t$ en s | bit/s × s / 8 = o ✓ |
| $f_e > 2 f_{max}$ | fréquences en Hz | Hz ✓ |
| $L = t_{réponse} - t_{envoi}$ | temps en s (ms × 10⁻³) | s ✓ |
| $\tau = n_{reçues}/n_{émises} \times 100$ | nombres | % ✓ |
| $f = N/60$ | $N$ en tr/min | (tr/min)/60 = Hz = s⁻¹ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (ms → s, bit → o, tr/min → Hz). Puis calculer en unités SI (s, Hz) ou usuelles du numérique (bit, o).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : objets connectés,<br/>IoT (ch. 8)"] --> B["2de : chaîne d'information,<br/>CAN, réseau (ch. 3)"]
    B --> C["Tle ch. 8 : GMAO,<br/>jumeau (données)"]
    C --> D["Tle ch. 9 : IIoT, SCADA,<br/>MES, edge/cloud"]
    D --> E["Tle ch. 10 : écoconception,<br/>traçabilité carbone"]
```

En 3e, les [objets communicants](../../college/technologie-3eme/08-objets-communicants-iot.md) échangeaient des données ; en 2de, la [chaîne d'information](../technologie-seconde/03-chaine-information-capteurs-can.md) posait le CAN et le réseau IP. Ce chapitre **connecte** la cellule. Les mesures d'énergie serviront au [chapitre 10](10-developpement-durable-ecoconception.md).

# Exemple travaillé

**Le réseau de la cellule suffit-il ?** La cellule a 20 capteurs. Seize envoient 1 mesure/s en 32 bits. Quatre capteurs de vibration envoient 2 048 mesures/s en 16 bits.

L'atelier fonctionne 8 h/jour, 220 j/an. Le moteur du convoyeur tourne à 1 450 tr/min. Calculer le débit total, la taille annuelle, la fréquence de rotation en Hz, et vérifier $f_e > 2 f_{max}$ pour les vibrations ($f_{max} = 1\,\text{kHz}$).

**Étape 1, les débits.** Capteurs standards : $16 \times 1 \times 32 = 512\,\text{bit/s}$. Vibrations : $4 \times 2\,048 \times 16 = 131\,072\,\text{bit/s}$.

$$D_{tot} = 512 + 131\,072 = 131\,584\,\text{bit/s} \approx 131{,}6\,\text{kbit/s}$$

**Étape 2, la taille annuelle.** Par jour : $T_j = \dfrac{131\,584 \times 28\,800}{8} = 473\,702\,400\,\text{o} \approx 474\,\text{Mo/jour}$.

$$T_a = 473{,}7 \times 220 = 104\,214\,\text{Mo} \approx 104\,\text{Go/an} \approx 0{,}1\,\text{To/an}$$

**Étape 3, la fréquence de rotation.**

$$f_{mot} = \frac{1\,450}{60} = 24{,}17\,\text{Hz}$$

**Étape 4, Shannon.** $f_e = 2\,048\,\text{Hz} > 2 \times 1\,000 = 2\,000\,\text{Hz}$ ✓. La marge n'est que de 2,4 % : en pratique, on prend souvent 2,56 fois $f_{max}$, car un filtre ne coupe pas net.

**Étape 5, interpréter.** Le débit occupe 0,13 % d'un réseau à 100 Mbit/s : il suffit largement. On garde 104 Go par an. L'alerte de vibration se calcule sur place.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

D_std = 16 * 1 * 32
D_vib = 4 * 2048 * 16
D_tot = D_std + D_vib
Tj = D_tot * 28800 / 8 / 1e6
Ta = Tj * 220 / 1000
f_mot = 1450 / 60
print("lents :", D_std, "bit/s ; vibrations :", D_vib, "bit/s")
print("total :", fr(D_tot / 1000, 1), "kbit/s")
print("par jour :", fr(Tj, 0), "Mo ; par an :", fr(Ta, 1), "Go")
print("moteur :", fr(f_mot, 2), "Hz ; Shannon respecté :", 2048 > 2 * 1000)
```

![Tableau du débit : 16 capteurs ordinaires font 512 bit/s, 4 capteurs de vibration font 131 072 bit/s ; le total donne 474 Mo par jour et 104 Go par an](img/09-pivot-iot.svg)

**Sur le schéma.**

- **Lecture.** Chaque ligne donne un groupe de capteurs et son débit. Le bas du tableau convertit le total par jour et par an.
- **Interprétation.** Quatre capteurs sur vingt font 99,6 % du débit. Pour stocker moins, on garde seulement les résultats du calcul local, et non toutes les mesures brutes.

# Pièges classiques

> **Piège classique** : oublier Shannon. À 1 000 mesures/s, un défaut à 1 500 Hz apparaît à 500 Hz : on accuse la mauvaise pièce. **Détection** : vérifier $f_e > 2 f_{max}$, et placer un filtre avant la mesure.

> **Piège n°2** : tout envoyer dans le cloud, même ce qui est urgent. Si Internet tombe, l'alerte n'arrive plus. **Détection** : demander ce qui se passe quand on débranche Internet. Un arrêt d'urgence, lui, ne passe jamais par le réseau.

> **Piège n°3** : brancher les automates sur le réseau des bureaux. Un virus reçu par courriel peut alors atteindre l'automate M221. **Détection** : il doit y avoir un seul passage entre les deux réseaux, avec un pare-feu.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Débit d'un capteur

**Difficulté : 1/5**

Un capteur envoie 16 bits, 2 fois par seconde. Calculer son débit en bit/s.

**Solution**

$$D_b = 2 \times 16 = 32\,\text{bit/s}$$

```python run
print("D = 2 x 16 =", 2 * 16, "bit/s")
```

::: demonstration
**Données.** $f_e = 2\,\text{Hz}$, $n = 16\,\text{bit}$.

**On cherche.** $D_b$.

**Raisonnement.** Démonstration directe : $D_b = f_e n$.

**Conclusion.** $D_b = 32\,\text{bit/s}$. Analyse d'unités : s⁻¹ × bit = bit/s ✓.
:::

## Exercice 2 — Taille d'une mesure

**Difficulté : 2/5**

Un capteur envoie 64 bits par mesure, 10 mesures/s. Calculer la taille en octets par seconde.

**Solution**

$$T = \frac{64 \times 10}{8} = \frac{640}{8} = 80\,\text{o/s}$$

```python run
print("T = 64 x 10 / 8 =", 64 * 10 / 8, "o/s")
```

::: demonstration
**Données.** $n = 64\,\text{bit}$, $f_e = 10\,\text{Hz}$.

**On cherche.** $T$ en o/s.

**Raisonnement.** Démonstration directe : 1 o = 8 bit ; $T = D_b/8 = f_e n/8$.

**Conclusion.** $T = 80\,\text{o/s}$. Analyse d'unités : bit/s / 8 = o/s ✓.
:::

## Exercice 3 — Shannon simple

**Difficulté : 3/5**

Un signal a $f_{max} = 500\,\text{Hz}$. Quelle valeur la fréquence d'échantillonnage doit-elle dépasser ? On prend 1 024 Hz : est-ce assez ?

**Solution**

$$f_e > 2 \times 500 = 1\,000\,\text{Hz} \; ; \; 1\,024 > 1\,000 \;✓$$

```python run
print("f_e min = 2 x 500 =", 2 * 500, "Hz ; 1024 suffit :", 1024 > 1000)
```

::: demonstration
**Données.** $f_{max} = 500\,\text{Hz}$.

**On cherche.** $f_e$ min.

**Raisonnement.** Démonstration directe : théorème de Shannon $f_e > 2 f_{max}$.

**Conclusion.** $f_e \geq 1\,000\,\text{Hz}$ ; 1 024 Hz convient. Analyse d'unités : Hz ✓.
:::

## Exercice 4 — Conversion tr/min en Hz

**Difficulté : 3/5**

Un arbre tourne à 900 tr/min. Calculer sa fréquence en Hz.

**Solution**

$$f = \frac{900}{60} = 15\,\text{Hz}$$

```python run
print("f = 900 / 60 =", 900 / 60, "Hz")
```

::: demonstration
**Données.** $N = 900\,\text{tr/min}$.

**On cherche.** $f$ en Hz.

**Raisonnement.** Démonstration directe : 1 tr/min = 1/60 Hz ; 1 Hz = 1 s⁻¹.

**Conclusion.** $f = 15\,\text{Hz} = 15\,\text{s}^{-1}$. Analyse d'unités : Hz ✓.
:::

## Exercice 5 — Taille annuelle simple

**Difficulté : 4/5**

10 capteurs, 1 mesure/s, 32 bits, fonctionnement 8 h/j, 220 j/an. Calculer la taille en Go/an.

**Solution**

$$D_b = 10 \times 32 = 320\,\text{bit/s} \; ; \; T_a = \frac{320 \times 28\,800 \times 220}{8} = 253\,440\,000\,\text{o} \approx 0{,}25\,\text{Go/an}$$

```python run
Ta = 320 * 28800 * 220 / 8 / 1e9
print("T an = 320 bit/s x 28800 s x 220 j / 8 =", Ta * 1e9, "o =", Ta, "Go/an")
```

::: demonstration
**Données.** 10 capteurs, $f_e = 1\,\text{Hz}$, $n = 32\,\text{bit}$, $t = 28\,800 \times 220\,\text{s/an}$.

**On cherche.** $T_a$.

**Raisonnement.** Démonstration directe : $T = D_b t / 8$.

**Conclusion.** $T_a \approx 0{,}25\,\text{Go/an}$. Analyse d'unités : bit/s × s / 8 = o ✓.
:::

## Exercice 6 — Latence et taux de collecte

**Difficulté : 4/5**

Une question et sa réponse prennent 12 ms. Sur 5 000 mesures envoyées, 4 950 arrivent. Calculer la latence en s et le taux de collecte.

**Solution**

$$L = 12\,\text{ms} = 0{,}012\,\text{s} \; ; \; \tau = \frac{4\,950}{5\,000} \times 100 = 99{,}0\,\%$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("L = 12 ms =", 12 / 1000, "s ; taux = 4950/5000 x 100 =",
      fr(4950 / 5000 * 100, 1), "%")
```

::: demonstration
**Données.** $L = 12\,\text{ms}$, 4 950 reçues sur 5 000.

**On cherche.** $L$ en s, $\tau$.

**Raisonnement.** Démonstration directe : conversion ms → s ; $\tau = n_{reçues}/n_{émises} \times 100$.

**Conclusion.** $L = 0{,}012\,\text{s}$ ; $\tau = 99{,}0\,\%$. Analyse d'unités : s ✓ ; % ✓.
:::

## Exercice 7 — Réseau complet de la cellule 4.0 (exercice pivot : IoT, MES, cybersécurité)

**Difficulté : 5/5**

On connecte la cellule de palettisation. Elle a 16 capteurs lents (32 bits, 1 Hz) et 4 capteurs de vibration (16 bits, 2 048 Hz). Fonctionnement 8 h/j, 220 j/an. Moteur du convoyeur : 1 450 tr/min ; $f_{max} = 1\,\text{kHz}$ pour les vibrations.

![Tableau du débit : 16 capteurs ordinaires font 512 bit/s, 4 capteurs de vibration font 131 072 bit/s ; le total donne 474 Mo par jour et 104 Go par an](img/09-pivot-iot.svg)

1. Calculer le débit total (bit/s) et la taille annuelle (Go/an). Le réseau 100 Mbit/s suffit-il ?
2. Vérifier Shannon pour les vibrations ($f_e = 2\,048\,\text{Hz}$, $f_{max} = 1\,\text{kHz}$) et calculer la fréquence du moteur en Hz.
3. Comment protéger la zone de l'atelier de celle des bureaux ? Pourquoi calculer l'alerte de vibration sur place ?

**Rappel.** Le débit vaut $D_b = f_e \times n_{bits}$ par capteur ; Shannon impose $f_e > 2 f_{max}$ ; la conversion tr/min → Hz divise par 60 ([industrie 4.0 : IoT, supervision, MES](09-industrie-4-0-iot.md), section « Les formules »). La sécurité des machines a été vue au [chapitre 5](05-securite-machines-iso.md).

**Solution**

1. **Débit et stockage.** $D_{tot} = 16 \times 32 + 4 \times 2\,048 \times 16 = 512 + 131\,072 = 131\,584\,\text{bit/s} = 131{,}6\,\text{kbit/s}$. $T_a = \dfrac{131\,584 \times 28\,800 \times 220}{8} = 1{,}04 \times 10^{11}\,\text{o} \approx 104\,\text{Go/an}$. Le réseau 100 Mbit/s convient (occupation 0,13 %).

2. **Shannon et moteur.** $f_e = 2\,048 > 2 \times 1\,000 = 2\,000\,\text{Hz}$ ✓. $f_{mot} = 1\,450/60 = 24{,}17\,\text{Hz}$.

3. **Cybersécurité.** On sépare l'atelier et les bureaux par un **pare-feu**, avec un seul passage. Chaque personne a son compte, les accès sont notés et les mises à jour sont vérifiées. L'alerte de vibration se calcule **sur place** : elle marche encore si Internet tombe. L'arrêt d'urgence reste câblé.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

D = 16 * 32 + 4 * 2048 * 16
Ta = D * 28800 * 220 / 8 / 1e9
print("débit :", D, "bit/s ; occupation :", fr(D / 100e6 * 100, 2), "%")
print("par an :", fr(Ta, 1), "Go ; moteur :", fr(1450 / 60, 2), "Hz")
```

::: demonstration
**Données.** 16 capteurs 32 bit à 1 Hz, 4 à 16 bit à 2 048 Hz ; 8 h/j, 220 j ; $f_{max} = 1\,\text{kHz}$ ; moteur 1 450 tr/min ; réseau 100 Mbit/s.

**On cherche.** $D_{tot}$, $T_a$, le respect de Shannon et $f_{mot}$.

**Raisonnement.** Démonstration directe : on calcule le débit, puis la taille, puis on compare les fréquences.
**Étape 1, débit.** $D_{tot} = 131\,584\,\text{bit/s}$ ; occupation 0,13 % du 100 Mbit/s ✓.
**Étape 2, stockage.** $T_a \approx 104\,\text{Go/an}$.
**Étape 3, Shannon.** 2 048 Hz > 2 000 Hz ✓ ; $f_{mot} = 24{,}17\,\text{Hz}$.

**Conclusion.** Le réseau suffit, il faut stocker 104 Go par an et la règle de Shannon est respectée. Analyse d'unités : bit/s, o, Hz ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Analog-to-Digital Conversion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Electronic/adc.html)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait le protocole MQTT ?
2. Quelle différence entre SCADA et MES ?
3. Quel débit pour 16 bits envoyés 2 fois par seconde ?
4. À quelle condition un échantillonnage est-il fidèle ?
5. À quoi sert le pare-feu entre l'atelier et les bureaux ?

**Solution**

1. Un capteur publie ses mesures, et chaque abonné les reçoit. À revoir : [L'IoT industriel connecte chaque capteur au réseau de l'atelier](#l-iot-industriel-connecte-chaque-capteur-au-reseau-de-l-atelier).
2. Le premier montre la machine en direct ; le second organise la production. À revoir : [SCADA supervise, le MES pilote la production](#scada-supervise-le-mes-pilote-la-production).
3. $2 \times 16 = 32\,\text{bit/s}$. À revoir : [Le débit binaire se calcule capteur par capteur](#le-debit-binaire-se-calcule-capteur-par-capteur).
4. La fréquence d'échantillonnage dépasse le double de la plus haute fréquence du signal. À revoir : [Shannon borne la fréquence d'échantillonnage](#shannon-borne-la-frequence-d-echantillonnage).
5. Il ne laisse passer que les échanges autorisés. À revoir : [Edge ou cloud : où calculer ?](#edge-ou-cloud-ou-calculer).

## L'essentiel

- **Protocoles IoT industriels** : Modbus TCP (question et réponse), MQTT (publication et abonnement), OPC UA (données décrites).
- **Supervision (SCADA)** : l'état en direct. **MES** : l'organisation et la trace de la production.
- Le **débit** se calcule capteur par capteur :
  - $\boldsymbol{D_b = f_e \times n_{bits}}$ ; $\boldsymbol{T = \dfrac{D_b \times t}{8}}$ (o)
- **Shannon** : $f_e > 2 f_{max}$ , avec un filtre avant la mesure. 1 octet = 8 bits.
- Calcul local (**edge**) pour l'urgent ; **cloud** pour l'historique.
- **Cybersécurité IEC 62443** : l'atelier et les bureaux sont deux zones, reliées par un seul passage filtré.
- Image mentale : le capteur parle, l'écran montre, le MES note, le pare-feu garde la porte.
- En GMP : on connecte la cellule, et on la protège en même temps.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un débit | $D_b = f_e n$ (bit/s) | Ex. 1, 7 |
| Taille des données | $T = D_b t / 8$ (o, Go) | Ex. 2, 5, 7 |
| Échantillonner sans perte | Shannon $f_e > 2 f_{max}$ | Ex. 3, 7 |
| Convertir une fréquence | $f = N/60$ (Hz) | Ex. 4, 7 |
| Qualifier le réseau | latence, taux de collecte | Ex. 6 |
| Superviser / piloter | SCADA / MES | Ce que la notion représente |
| Protéger | zones, conduits et pare-feu | Ex. 7 |

# Ressources et liens

## Sources du cours

- [Marco Cagnazzo, *Échantillonnage*, cours de Télécom Paris, 2015](https://cagnazzo.wp.imt.fr/files/2015/03/C11_Echantillonnage.pdf) : l'échantillonnage, la règle de Shannon et le repliement.
- [OASIS, *MQTT Version 5.0*, norme du protocole (en anglais)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html) : la publication et l'abonnement.
- [OPC Foundation, *OPC UA, partie 1 : vue d'ensemble* (en anglais)](https://reference.opcfoundation.org/Core/Part1/v105/docs/) : le modèle de données.
- [ANSSI, *La cybersécurité des systèmes industriels : mesures détaillées*, version 2](https://messervices.cyber.gouv.fr/documents-guides/Guide_Systemes_industriels__Mesures_detaillees_v2.pdf) : la séparation des réseaux industriels.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : la numérisation en STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Objets communicants et IoT (3e)](../../college/technologie-3eme/08-objets-communicants-iot.md) · [Chaîne d'information, CAN (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [Maintenance prédictive, GMAO (tle ch. 8)](08-maintenance-predictive.md)
- [Cours — MQTT, OPC UA, Modbus TCP, SCADA, MES, IEC 62443 (recherche YouTube)](https://www.youtube.com/results?search_query=MQTT+OPC+UA+Modbus+TCP+SCADA+MES+industrie+4.0+cours)
