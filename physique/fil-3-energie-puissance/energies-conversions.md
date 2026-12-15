---
id: Timmy-PHY-ENE-ECON-001
titre: Formes d'énergie, conversions et chaîne d'énergie
niveau: debutant
classe: 3ème
tags: [3eme, énergie, conversion, chaîne d'énergie, pertes, énergie cinétique, joule]
ordre: 1
resume: L'énergie prend plusieurs formes et passe de l'une à l'autre sans disparaître. Une machine se lit comme une chaîne d'énergie, où chaque bloc perd une partie de l'énergie reçue, surtout en chaleur. La part utile se calcule en pourcentage, et l'énergie cinétique vaut Ec = ½ × m × v².
---

> **Fil rouge 3 (énergie & puissance)** · **Point de départ du fil** · **Vient de** : [mouvements et vitesse moyenne](../fil-2-mouvement/mouvements-vitesse-moyenne.md) (fil 2) · outil maths : [proportionnalité et pourcentages](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [travail d'une force et énergie potentielle](travail-energie.md) (1ère), [puissance et rendement](puissance-rendement.md) (Tle)

# Ce que la notion représente

## Les formes de l'énergie

Une perceuse fait tourner un foret, un pont roulant soulève une charge, un ressort de bride serre une pièce. Pour faire tout cela, il faut de l'**énergie**. L'énergie s'exprime en **joules** (symbole J). Elle se présente sous plusieurs **formes** :

- l'**énergie de position** : celle d'un objet placé en hauteur, comme une charge suspendue au crochet d'un pont roulant ;
- l'**énergie cinétique** : celle d'un objet en mouvement, comme une pièce qui avance sur un convoyeur ou une broche qui tourne ;
- l'**énergie élastique** : celle d'un objet déformé, comme un ressort comprimé ;
- l'**énergie chimique** : celle stockée dans une batterie, dans un carburant ou dans les aliments ;
- l'**énergie électrique** : celle que transporte le courant du réseau de l'atelier ;
- l'**énergie thermique** : celle d'un objet chaud, comme les copeaux qui sortent de la coupe.

![Six formes d'énergie à l'atelier : charge suspendue (position), pièce sur un convoyeur (cinétique), ressort comprimé (élastique), batterie (chimique), câble branché au réseau (électrique), copeaux chauds (thermique)](img/nrj-formes.svg)

L'énergie de position et l'énergie cinétique forment ensemble l'**énergie mécanique** : c'est l'énergie liée à la hauteur et au mouvement d'un objet.

::: facile
L'énergie permet de faire bouger, chauffer ou soulever.
L'énergie se mesure en **joules**, avec le symbole J.
L'énergie a plusieurs formes.
Un objet en hauteur a une énergie de position.
Un objet qui bouge a une énergie cinétique.
Un objet chaud a une énergie thermique.
:::

## Les conversions d'énergie

Une forme d'énergie peut se **convertir** en une autre. Le moteur d'une perceuse reçoit de l'énergie électrique et la convertit en énergie mécanique de rotation. Les freins d'un chariot convertissent son énergie cinétique en énergie thermique : ils chauffent.

L'appareil qui réalise la conversion s'appelle un **convertisseur**. Un moteur électrique, une batterie qui se décharge, une dynamo sont des convertisseurs.

Lors de chaque conversion, l'énergie ne disparaît pas et n'apparaît pas de nulle part : elle **se conserve**. Si une pièce s'arrête, son énergie cinétique n'a pas disparu. Elle a été convertie, le plus souvent en chaleur dans les freins ou par les frottements.

::: facile
L'énergie peut changer de forme : c'est une **conversion**.
Un moteur change l'énergie électrique en mouvement.
Un frein change le mouvement en chaleur.
L'énergie se garde toujours.
Elle change seulement de forme.
:::

## La chaîne d'énergie d'une machine

Pour comprendre une machine, on suit son énergie de bloc en bloc. On dessine sa **chaîne d'énergie** :

- la **source** fournit l'énergie : le réseau électrique, une batterie ;
- le **convertisseur** change sa forme : le moteur ;
- le **transmetteur** la conduit jusqu'à l'outil : un mandrin, une courroie, un réducteur ;
- l'**effecteur** agit sur la matière : le foret, la fraise, le crochet.

![Chaîne d'énergie d'une perceuse : réseau (source), moteur (convertisseur), mandrin (transmetteur), foret (effecteur) ; sous chaque bloc, une flèche de pertes](img/nrj-chaine.svg)

Le même raisonnement s'écrit en schéma-bloc : chaque flèche porte la forme d'énergie qui passe d'un bloc au suivant.

```mermaid
flowchart TB
    S["Réseau<br/>(source)"] -->|"électrique"| M["Moteur<br/>(convertisseur)"]
    M -->|"mécanique"| T["Mandrin<br/>(transmetteur)"]
    T -->|"mécanique"| E["Foret<br/>(effecteur)"]
    M -.->|"pertes"| C["Chaleur, bruit"]
    T -.->|"pertes"| C
    E -.->|"pertes"| C
```

Sous chaque bloc, on dessine une flèche de **pertes**. Aucun bloc ne transmet toute l'énergie qu'il reçoit : le moteur chauffe, les roulements frottent, le foret fait du bruit et produit des copeaux chauds. Ces pertes ne sont pas un détail : la chaleur est souvent la première d'entre elles.

> **À retenir** : une machine se lit comme une chaîne d'énergie, de la source à l'effecteur. L'énergie se conserve, mais à chaque bloc une partie part en pertes, surtout en chaleur.

::: facile
On dessine la machine bloc par bloc : c'est la **chaîne d'énergie**.
La source donne l'énergie.
Le moteur change sa forme.
Le transmetteur la conduit jusqu'à l'outil.
L'outil agit sur la pièce.
Chaque bloc perd un peu d'énergie, surtout en chaleur.
:::

# Les formules

## Le bilan d'énergie d'un bloc

L'énergie se conserve : l'énergie reçue par un bloc se partage entre l'énergie utile qu'il fournit au bloc suivant et les pertes.

$$E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}$$

La **part utile** se calcule comme un pourcentage de l'énergie reçue :

$$\text{part utile} = \frac{E_{\text{utile}}}{E_{\text{reçue}}} \times 100$$

**Ce que cela représente.**

- **Données.** L'énergie reçue par la perceuse, 1000 J, et l'énergie utile qui arrive au foret, 850 J.
- **Méthode.** Les pertes sont la différence : $E_{\text{pertes}} = 1000 - 850 = 150$ J.
- **Résultat.** Sur 100 J reçus, 85 J servent à percer :

  $$\text{part utile} = \frac{850}{1000} \times 100 = 85 \text{ \%}$$

- **Interprétation.** Les 15 % restants partent en chaleur, en bruit et en frottements. Une part utile ne peut jamais dépasser 100 %.

![Barre de 1000 J d'énergie reçue partagée en 850 J utiles (85 %) et 150 J de pertes (15 %)](img/nrj-bilan.svg)

## L'énergie cinétique

L'énergie cinétique d'un objet de masse $m$, qui se déplace à la vitesse $v$, vaut :

$$E_c = \frac{1}{2} \times m \times v^2$$

Les unités sont imposées : la masse en kilogrammes (kg), la vitesse en mètres par seconde (m/s), l'énergie en joules (J).

**Ce que cela représente.**

- **Données.** La masse $m$ de l'objet, en kg, et sa vitesse $v$, en m/s.
- **Méthode.** On élève la vitesse au carré, puis on multiplie par la masse et par $\frac{1}{2}$.
- **Résultat.** $E_c$ est proportionnelle à la masse, mais elle dépend du **carré** de la vitesse : à vitesse doublée, $E_c = \dfrac{1}{2} \times m \times (2 \, v)^2 = 4 \times \dfrac{1}{2} \times m \times v^2$.
- **Interprétation.** Une pièce éjectée deux fois plus vite emporte quatre fois plus d'énergie : c'est pourquoi les carters de protection sont dimensionnés pour la vitesse maximale.

![Trois pièces identiques à v, 2 v et 3 v : énergie cinétique de 1, 4 et 9 unités](img/nrj-ec.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $E_{\text{reçue}}$ | énergie reçue par un bloc, en J | énergie électrique prise au réseau |
| $E_{\text{utile}}$ | énergie fournie au bloc suivant, en J | énergie qui arrive au foret |
| $E_{\text{pertes}}$ | énergie perdue, surtout en chaleur, en J | échauffement du moteur |
| $E_c$ | énergie cinétique, en J | pièce qui avance sur un convoyeur |
| $m$ | masse, en kg | 4 kg pour un carter |
| $v$ | vitesse, en m/s | 0,5 m/s pour un convoyeur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Mouvements et vitesse<br/>(fil 2, 3ème)"] --> N["Formes d'énergie<br/>et conversions (3ème)"]
    P["Pourcentages<br/>(maths, 3ème)"] --> N
    N --> T["Travail d'une force<br/>(1ère)"]
    T --> K["Énergie mécanique<br/>(1ère)"]
    K --> R["Puissance et<br/>rendement (Tle)"]
    R --> B["Bilans de puissance<br/>(BUT)"]
    click V href "../fil-2-mouvement/mouvements-vitesse-moyenne.md"
    click P href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click T href "travail-energie.md"
    click K href "energie-cinetique-potentielle.md"
    click R href "puissance-rendement.md"
    click B href "energetique-bilans-puissance.md"
```

Ce cours est le premier maillon du fil 3. Il donne le vocabulaire qui servira jusqu'au BUT : **formes d'énergie, conversion, chaîne, pertes**. La part utile n'est qu'un [pourcentage](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), et l'énergie cinétique prolonge la notion de [vitesse](../fil-2-mouvement/mouvements-vitesse-moyenne.md) vue dans le fil 2.

En Première, le [travail d'une force](travail-energie.md) chiffre l'énergie transférée quand on pousse ou quand on soulève, et l'[énergie mécanique](energie-cinetique-potentielle.md) suit les échanges entre hauteur et vitesse. En Terminale, la [puissance](puissance-rendement.md) mesure à quel rythme l'énergie passe, et le rendement remplace la part utile. Au BUT, le [bilan de puissance](energetique-bilans-puissance.md) sert à choisir le moteur d'une machine.

# Exemple travaillé

**Une perceuse d'atelier reçoit 1000 J d'énergie électrique pendant une courte séquence de perçage.** Le moteur perd 100 J en chaleur, le mandrin perd 50 J en frottements. On cherche l'énergie qui arrive au foret et la part utile de la perceuse.

**Étape 1, dessiner la chaîne d'énergie.** La source est le réseau, le convertisseur est le moteur, le transmetteur est le mandrin, l'effecteur est le foret. Le moteur et le mandrin ont chacun leur flèche de pertes.

**Étape 2, suivre l'énergie de bloc en bloc.** Le moteur reçoit 1000 J et en perd 100 J. Il fournit au mandrin :

$$1000 - 100 = 900 \text{ J}$$

Le mandrin reçoit 900 J et en perd 50 J. Il fournit au foret :

$$900 - 50 = 850 \text{ J}$$

**Étape 3, calculer la part utile.** On divise l'énergie utile par l'énergie reçue :

$$\frac{850}{1000} \times 100 = 85 \text{ \%}$$

**Étape 4, vérifier le bilan.** Énergie utile plus pertes : $850 + 100 + 50 = 1000$ J. On retrouve l'énergie reçue : rien n'a disparu ✓.

![Flux d'énergie de la perceuse : 1000 J entrent, le moteur perd 100 J, le mandrin 50 J, 850 J arrivent au foret, soit 85 %](img/nrj-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Sa largeur est proportionnelle à l'énergie qui passe : elle s'amincit à chaque bloc.
- **Les flèches rouges.** Elles représentent les pertes : 100 J sous le moteur, 50 J sous le mandrin.
- **Interprétation.** La largeur de la bande d'arrivée vaut 85 % de celle de départ. On voit d'un coup d'œil quel bloc perd le plus : ici, le moteur.

# Pièges classiques

> **Piège classique** : croire que l'énergie disparaît quand une machine s'arrête. Elle ne disparaît pas : elle a été convertie. Quand une pièce s'arrête sur un convoyeur, son énergie cinétique est devenue de la chaleur, dans les frottements ou dans les freins.

> **Piège n°2** : oublier la chaleur dans la chaîne. Le moteur d'une machine-outil chauffe : c'est souvent la première perte.
>
> Un bilan qui oublie la chaleur ne se referme pas : la somme de l'énergie utile et des pertes doit toujours redonner l'énergie reçue.

> **Piège n°3** : croire qu'une vitesse doublée double l'énergie cinétique. L'énergie cinétique dépend du **carré** de la vitesse : à vitesse doublée, elle est multipliée par 4. Et la vitesse doit être en m/s : 36 km/h font 10 m/s, pas 36.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'énergie d'un carter sur le convoyeur

Un carter de masse 4 kg avance sur un convoyeur à la vitesse de 0,5 m/s.

1. Calculer l'énergie cinétique du carter.
2. Le convoyeur est réglé deux fois plus vite. Calculer la nouvelle énergie cinétique.
3. Par combien l'énergie cinétique a-t-elle été multipliée ?

**Solution**

1. On applique $E_c = \frac{1}{2} \times m \times v^2$ avec $m = 4$ kg et $v = 0{,}5$ m/s :

   $$E_c = \frac{1}{2} \times 4 \times 0{,}5^2 = 2 \times 0{,}25 = 0{,}5 \text{ J}$$

2. La nouvelle vitesse vaut $2 \times 0{,}5 = 1$ m/s :

   $$E_c' = \frac{1}{2} \times 4 \times 1^2 = 2 \text{ J}$$

3. On calcule le quotient des deux énergies :

   $$\frac{E_c'}{E_c} = \frac{2}{0{,}5} = 4$$

   La vitesse a doublé, l'énergie cinétique a été multipliée par 4.

::: demonstration

**Données.** $m = 4$ kg ; $v = 0{,}5$ m/s, puis $v' = 2 \times v = 1$ m/s.

**Énergie cinétique.**

:::: calcul Énergie cinétique du carter
- [3] On écrit la relation de l'énergie cinétique :

  $$E_c = \frac{1}{2} \times m \times v^2$$

- [4] On élève d'abord la vitesse au carré : $v^2 = 0{,}5 \times 0{,}5 = 0{,}25$.
- [4] La moitié de la masse vaut $4 \div 2 = 2$.
- [1] L'énergie cinétique du carter vaut :

  $$E_c = 2 \times 0{,}25 = 0{,}5 \text{ J}$$

::::

**Vitesse doublée.**

:::: calcul Effet d'une vitesse doublée
- [3] On remplace $v$ par $2 \, v$ dans la relation :

  $$E_c' = \frac{1}{2} \times m \times (2 \, v)^2$$

- [4] Le carré d'un produit est le produit des carrés : $(2 \, v)^2 = 2^2 \times v^2 = 4 \, v^2$.
- [2] On fait apparaître l'énergie de départ :

  $$E_c' = 4 \times \frac{1}{2} \times m \times v^2 = 4 \times E_c$$

- [1] Application numérique :

  $$E_c' = 4 \times 0{,}5 = 2 \text{ J}$$

::::

**Conclusion.** Le carter a une énergie cinétique de 0,5 J ; à vitesse doublée, elle passe à 2 J, soit 4 fois plus.

:::

```python run
m = 4      # masse du carter, en kg
v = 0.5    # vitesse du convoyeur, en m/s
Ec = 0.5 * m * v ** 2
Ec_double = 0.5 * m * (2 * v) ** 2
print(f"Ec = {Ec:.2f} J ; vitesse doublée : {Ec_double:.2f} J")
print(f"rapport : {Ec_double / Ec:.0f}")
```

![Courbe Ec = 2 v² pour une pièce de 4 kg : 0,5 J à 0,5 m/s, 2 J à 1 m/s](img/nrj-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne l'énergie cinétique du carter pour chaque vitesse : ce n'est pas une droite.
- **Les deux points bleus.** Ils correspondent aux deux réglages : 0,5 J à 0,5 m/s, puis 2 J à 1 m/s.
- **Interprétation.** La courbe monte de plus en plus vite : chaque augmentation de vitesse coûte de plus en plus d'énergie, et il faudra la dissiper au freinage.

## Exercice 2 — La chaîne d'énergie du convoyeur

Le moteur d'un convoyeur reçoit 2000 J d'énergie électrique. Il fournit 1800 J d'énergie mécanique à la transmission, qui fournit 1620 J au tapis.

1. Calculer les pertes du moteur, en joules et en pourcentage de l'énergie qu'il reçoit.
2. Calculer les pertes de la transmission, en joules et en pourcentage de l'énergie qu'elle reçoit.
3. Quelle part de l'énergie de départ arrive au tapis ?

**Solution**

1. Le moteur perd $2000 - 1800 = 200$ J. En pourcentage de ce qu'il reçoit :

   $$\frac{200}{2000} \times 100 = 10 \text{ \%}$$

2. La transmission perd $1800 - 1620 = 180$ J. En pourcentage de ce qu'elle reçoit :

   $$\frac{180}{1800} \times 100 = 10 \text{ \%}$$

3. La part utile vaut :

   $$\frac{1620}{2000} \times 100 = 81 \text{ \%}$$

   Chaque bloc garde 90 % de ce qu'il reçoit, et les deux pertes de 10 % ne font pas 20 % de pertes au total, mais 19 %.

::: demonstration

**Données.** $E_{\text{reçue}} = 2000$ J ; sortie du moteur : 1800 J ; sortie de la transmission : 1620 J.

**Pertes du moteur.** On applique le bilan au moteur :

$$E_{\text{pertes}} = E_{\text{reçue}} - E_{\text{utile}} = 2000 - 1800 = 200 \text{ J}$$

En pourcentage de l'énergie reçue par le moteur :

$$\frac{200}{2000} \times 100 = 10 \text{ \%}$$

**Pertes de la transmission.** La transmission reçoit ce que fournit le moteur :

$$E_{\text{pertes}} = 1800 - 1620 = 180 \text{ J}$$

En pourcentage de l'énergie reçue par la transmission :

$$\frac{180}{1800} \times 100 = 10 \text{ \%}$$

**Part utile de la chaîne.**

:::: calcul Part utile du convoyeur
- [3] On divise l'énergie qui arrive au tapis par l'énergie reçue au départ :

  $$\text{part utile} = \frac{1620}{2000} \times 100$$

- [4] On simplifie la fraction par 20, car $1620 = 20 \times 81$ et $2000 = 20 \times 100$ :

  $$\frac{1620}{2000} = \frac{81}{100} = 0{,}81$$

- [4] Autre lecture : chaque bloc garde 90 % de ce qu'il reçoit, et $0{,}9 \times 0{,}9 = 0{,}81$.
- [1] La part utile de la chaîne vaut :

  $$\text{part utile} = 0{,}81 \times 100 = 81 \text{ \%}$$

::::

**Vérification.** $1620 + 200 + 180 = 2000$ J ✓

**Conclusion.** 81 % de l'énergie reçue arrive au tapis ; les pertes valent 380 J, soit 19 %.

:::

```python run
E_recue = 2000        # énergie électrique reçue par le moteur, en J
E_moteur = 1800       # énergie fournie par le moteur, en J
E_tapis = 1620        # énergie fournie au tapis, en J
pertes_moteur = E_recue - E_moteur
pertes_transmission = E_moteur - E_tapis
print(f"moteur : {pertes_moteur} J, soit {pertes_moteur / E_recue * 100:.0f} %")
print(f"transmission : {pertes_transmission} J, soit {pertes_transmission / E_moteur * 100:.0f} %")
print(f"part utile : {E_tapis / E_recue * 100:.0f} %")
```

![Flux d'énergie du convoyeur : 2000 J entrent, le moteur perd 200 J, la transmission 180 J, 1620 J arrivent au tapis, soit 81 %](img/nrj-graphe-ex2.svg)

**Sur le schéma.**

- **Les deux flèches rouges.** Elles ont presque la même largeur : 200 J et 180 J. Chaque bloc perd 10 % de ce qu'il reçoit.
- **La bande d'arrivée.** Elle vaut 81 % de la bande de départ.
- **Interprétation.** Les pourcentages de pertes ne s'additionnent pas : la transmission perd 10 % d'une énergie déjà réduite par le moteur. En Terminale, on dira que les rendements se multiplient.

## Exercice 3 — Le pont roulant (exercice pivot : levage d'une charge)

Le pont roulant de l'atelier soulève une charge. Pendant la montée, le moteur reçoit 12 000 J d'énergie électrique. Il perd 1 800 J en chaleur. Le réducteur et le tambour perdent ensuite 1 020 J en frottements. Le reste est stocké par la charge sous forme d'énergie de position.

![Pont roulant : chariot portant le moteur, le réducteur et le tambour ; le câble soulève la charge au-dessus du sol](img/nrj-montage.svg)

1. Dessiner la chaîne d'énergie du pont roulant : source, convertisseur, transmetteur, effecteur.
2. Calculer l'énergie stockée par la charge.
3. Calculer la part utile du pont roulant.
4. La charge est ensuite redescendue lentement, retenue par le frein du moteur. Que devient son énergie de position ?

**Solution**

1. La source est le réseau électrique. Le convertisseur est le moteur : il convertit l'énergie électrique en énergie mécanique. Le transmetteur est l'ensemble réducteur, tambour et câble. L'effecteur est le crochet qui soulève la charge. Le moteur perd de l'énergie en chaleur, le réducteur en frottements.

2. Le moteur fournit $12\,000 - 1\,800 = 10\,200$ J au réducteur, qui en transmet $10\,200 - 1\,020 = 9\,180$ J à la charge. La charge stocke **9 180 J** d'énergie de position.

3. La part utile vaut :

   $$\frac{9\,180}{12\,000} \times 100 = 76{,}5 \text{ \%}$$

4. L'énergie de position ne disparaît pas. Pendant la descente, le frein la convertit en énergie thermique : il chauffe. Un pont roulant récent peut aussi renvoyer une partie de cette énergie vers le réseau, en faisant fonctionner son moteur en générateur.

::: demonstration

**Données.** $E_{\text{reçue}} = 12\,000$ J ; pertes du moteur : 1 800 J ; pertes du réducteur : 1 020 J.

**Énergie fournie par le moteur.** On applique le bilan au moteur :

$$E_{\text{moteur}} = 12\,000 - 1\,800 = 10\,200 \text{ J}$$

**Énergie stockée par la charge.** On applique le bilan au réducteur, qui reçoit ce que fournit le moteur :

$$E_{\text{position}} = 10\,200 - 1\,020 = 9\,180 \text{ J}$$

**Part utile.**

:::: calcul Part utile du pont roulant
- [3] On divise l'énergie stockée par l'énergie reçue :

  $$\text{part utile} = \frac{9\,180}{12\,000} \times 100$$

- [4] On effectue la division : $9\,180 \div 12\,000 = 0{,}765$.
- [4] On multiplie par 100 pour passer au pourcentage : $0{,}765 \times 100 = 76{,}5$.
- [1] La part utile du pont roulant vaut :

  $$\text{part utile} = 76{,}5 \text{ \%}$$

::::

**Vérification.** $9\,180 + 1\,800 + 1\,020 = 12\,000$ J ✓

**Conclusion.** La charge stocke 9 180 J ; le pont roulant transmet 76,5 % de l'énergie qu'il reçoit.

:::

```python run
E_recue = 12000          # énergie électrique reçue, en J
pertes_moteur = 1800     # chaleur du moteur, en J
pertes_reducteur = 1020  # frottements du réducteur et du tambour, en J
E_moteur = E_recue - pertes_moteur
E_position = E_moteur - pertes_reducteur
print(f"sortie du moteur : {E_moteur} J ; énergie de position : {E_position} J")
print(f"part utile : {E_position / E_recue * 100:.1f} %")
print(f"bilan : {E_position + pertes_moteur + pertes_reducteur} J")
```

![Flux d'énergie du pont roulant : 12 000 J entrent, le moteur perd 1 800 J, le réducteur 1 020 J, 9 180 J sont stockés, soit 76,5 %](img/nrj-graphe-ex3.svg)

**Sur le schéma.**

- **La flèche sous le moteur.** C'est la plus large : la chaleur du moteur est la première perte, 1 800 J.
- **La bande d'arrivée.** Elle représente l'énergie de position stockée par la charge : 9 180 J, soit 76,5 %.
- **Interprétation.** Pour améliorer le pont roulant, on agit d'abord sur le moteur. En Première, on calculera cette énergie de position à partir de la masse et de la hauteur, avec le [travail du poids](travail-energie.md).

# Ce qu'il faut retenir

- L'énergie s'exprime en joules (J) et prend plusieurs formes : de position, cinétique, élastique, chimique, électrique, thermique.
- L'énergie se conserve : elle se convertit d'une forme en une autre, elle ne disparaît pas.
- Une machine se lit comme une chaîne d'énergie : source, convertisseur, transmetteur, effecteur, avec des pertes à chaque bloc.
  - $\boldsymbol{E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}}$
  - $\boldsymbol{\text{part utile} = \dfrac{E_{\text{utile}}}{E_{\text{reçue}}} \times 100}$
- L'énergie cinétique dépend du carré de la vitesse : à vitesse doublée, elle est multipliée par 4.
  - $\boldsymbol{E_c = \dfrac{1}{2} \times m \times v^2}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Nommer une forme d'énergie | position, cinétique, élastique, chimique, électrique, thermique | Ce que la notion représente |
| Lire une machine | chaîne : source, convertisseur, transmetteur, effecteur | Ce que la notion représente |
| Trouver les pertes d'un bloc | $E_{\text{pertes}} = E_{\text{reçue}} - E_{\text{utile}}$ | Les formules |
| Donner la part utile | $E_{\text{utile}} / E_{\text{reçue}} \times 100$ | Exemple travaillé |
| Calculer une énergie cinétique | $E_c = \frac{1}{2} \times m \times v^2$, $v$ en m/s | Exercice 1 |
| Enchaîner deux blocs | on suit l'énergie bloc par bloc | Exercice 2 |
| Vérifier un bilan | utile + pertes = reçue | Exercice 3 |

# Ressources et liens

- [Vidéos : les formes et les conversions d'énergie, 3ème (YouTube)](https://www.youtube.com/results?search_query=formes+et+conversions+d%27%C3%A9nergie+3%C3%A8me)
- [Vidéos : la chaîne d'énergie d'un objet technique (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+3%C3%A8me)
- [Vidéos : l'énergie cinétique, 3ème (YouTube)](https://www.youtube.com/results?search_query=%C3%A9nergie+cin%C3%A9tique+3%C3%A8me)
- [Vidéos : la conservation de l'énergie (YouTube)](https://www.youtube.com/results?search_query=conservation+de+l%27%C3%A9nergie+3%C3%A8me)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
