---
titre: Description textuelle d'un scénario (cas d'utilisation)
tags: [uml, analyse, cas-utilisation, scénario, bdd, exigences]
niveau: debutant-avance
ordre: 1
resume: Décrire un cas d'utilisation par écrit : identification, scénario nominal, alternatives, règles de gestion et exigences, jusqu'aux tests BDD.
---

Un cas d'utilisation se décrit textuellement en **3 parties** :

1. **Identification du cas**
2. **Description du cas**
   - Préconditions
   - Scénario : échanges Acteur ⇄ Système
     - Scénario nominal
     - Alternatives
   - Postconditions
3. **Spécifications non fonctionnelles**
   - Spécification des besoins techniques
   - Spécification des besoins UI (interface utilisateur)

---

# Partie 1 — Les fondamentaux

## Identification du cas

| Rubrique | Contenu |
|---|---|
| **Nom** | Nom du cas, formulé avec une tournure infinitive (ex. : *Effectuer un virement*) |
| **Objectif** | Description résumée permettant de comprendre l'intention principale du cas d'utilisation |
| **Acteurs principaux** | Ceux qui vont réaliser le cas d'utilisation |
| **Acteurs secondaires** | Ceux qui ne font que recevoir des informations à l'issue de la réalisation du cas d'utilisation |
| **Dates** | Les dates de création et de mise à jour de la description courante |
| **Responsable** | Le nom des responsables |
| **Version** | Le numéro de version |

## Description du cas

- **Les préconditions** : elles décrivent dans quel état doit être le système (l'application) avant que ce cas d'utilisation puisse être déclenché.

- **Scénarios** : description des interactions sous la forme d'échanges d'événements entre l'acteur et le système. On distingue :
    - le **scénario nominal**, qui se déroule quand il n'y a pas de variantes conditionnées ni d'erreur ;
    - les **alternatives** et les **scénarios d'exception**.

    > Ne pas prendre en compte trop de cas.

- **Les postconditions** : elles décrivent l'état du système à l'issue des différents scénarios.

## Spécifications non fonctionnelles

- **Besoins techniques** : contraintes de performance, sécurité, environnement d'exécution…
- **Besoins UI** : contraintes sur l'interface utilisateur.

---

# Partie 2 — Approfondissement expert

> Cette partie étend le document source avec les pratiques professionnelles de l'ingénierie des exigences.

## Le format tabulaire normalisé

En contexte professionnel, la description libre est souvent remplacée par un **format tabulaire** — plus facile à versionner, tracer et tester. Voici le cas « Effectuer un virement » sous cette forme :

| Champ | Contenu |
|---|---|
| **ID** | UC-BANQUE-001 |
| **Nom** | Effectuer un virement |
| **Objectif** | Transférer un montant d'un compte vers un autre |
| **Acteur principal** | Client |
| **Acteurs secondaires** | Système bancaire central (interbancaire) |
| **Préconditions** | • Distributeur en état de marche, en attente d'une carte<br>• Au moins un compte du client connu du système |
| **Déclencheur** | Insertion de la carte dans le lecteur |
| **Scénario nominal** | Voir ci-dessous (SN-1 à SN-10) |
| **Alternatives** | A1, A2, A3 |
| **Exceptions** | E1 |
| **Postconditions garanties** | Le système attend l'insertion d'une nouvelle carte |
| **Postconditions (chemin nominal)** | Compte d'origine débité ; compte destination crédité |
| **Fréquence estimée** | ~50 000/jour (dimensionnement) |
| **Risques** | Moyen (transactions financières, audit obligatoire) |
| **Version / Date** | 1.0 — 10/10/2010 — Bob Latrume |

> **Points expert** : un **identifiant stable** (`UC-xxx-001`) est indispensable pour la traceabilité ; distinguer les postconditions **garanties** (même en cas d'échec) des postconditions **de succès** évite les ambiguïtés ; le **déclencheur** explicite le point d'entrée du cas.

## Scénario nominal : règles de rédaction professionnelles

Le scénario nominal de l'exemple, réécrit selon les bonnes pratiques :

| # | Acteur | Système |
|---|---|---|
| 1 | Introduit sa carte dans le lecteur | — |
| 2 | — | Lit la carte, demande le code confidentiel |
| 3 | Saisit son code | — |
| 4 | — | Vérifie la validité du code [RG-01] |
| 5 | Demande à effectuer un virement | — |
| 6 | — | Demande compte d'origine, montant, compte de destination |
| 7 | — | Vérifie l'existence des comptes et le solde [RG-02, RG-03] |
| 8 | — | Enregistre le transfert [RG-04] |
| 9 | — | Affiche un message de réussite |
| 10 | — | Restitue la carte |

**Règles de rédaction expertes :**

1. **Une action par étape** — jamais de « et » qui masque deux responsabilités.
2. **Alterner acteur / système** — chaque étape appartient à l'un ou à l'autre ; le format à deux colonnes le rend évident.
3. **Nommer les règles de gestion** (`[RG-xx]`) dans les étapes qui les appliquent, et les détailler dans une section dédiée (cf. § 7) : c'est ce qui rend le scénario *testable*.
4. **Pas de détails d'interface** (« cliquer sur le bouton vert ») — décrire l'*intention* (le *quoi*), pas l'*interaction* (le *comment*). Les détails UI relèvent des spécifications non fonctionnelles / maquettes.
5. **Tournure active et vérifiable** — « Le système enregistre le mouvement » plutôt que « le mouvement est enregistré ». On doit pouvoir écrire un test qui échoue si l'action n'a pas eu lieu.
6. **Numéroter les étapes** et référencer les alternatives **par numéro d'étape** (`En (7)…`), jamais par « si… » glissé dans le nominal.

## Alternatives et exceptions : la distinction qui compte

| Type | Définition | Conséquence sur le nominal | Exemple du cas virement |
|---|---|---|---|
| **Alternative** | Variante *prévue* du comportement ; le cas reste un succès | Reprend le nominal à une étape donnée | Code erroné → retour en (2) |
| **Exception** | Échec ; le cas se termine **en échec** | Abandonne le nominal, exécute un chemin de rattrapage | Vérification du solde impossible → terminer en (10) |

**Discipline experte :**

- Chaque alternative/exception cite **l'étape d'origine** et **le point de reprise** (ou de terminaison) : c'est ce qui les rend exploitables par les développeurs et testeurs.
- Expliciter l'**état final** de chaque chemin : après E1, la carte est restituée mais **aucun transfert n'a eu lieu** — la postcondition « comptes crédités/débités » ne s'applique pas. C'est pourquoi on sépare postconditions garanties / de succès (cf. § 4).
- Ne pas multiplier les alternatives (« ne pas prendre en compte trop de cas ») : un cas d'utilisation qui dépasse ~10 chemins doit être **décomposé** (cf. § 8) ou ses variantes externalisées en **règles de gestion** paramétrables.

## Règles de gestion : extraire la logique métier

Les décisions métier noyées dans les étapes doivent être extraites, identifiées et versionnées séparément — elles changent plus souvent que le scénario lui-même :

| ID | Règle | Source |
|---|---|---|
| **RG-01** | Le code confidentiel est validé après au plus 3 tentatives ; au-delà, la carte est retenue | Alternative (4) |
| **RG-02** | Les comptes d'origine et de destination doivent exister | Alternative (7) |
| **RG-03** | Le montant doit être inférieur ou égal au solde du compte d'origine | Alternative (7) |
| **RG-04** | Le transfert est atomique : débit et crédit réussissent ensemble, ou rien n'est enregistré | Étape (8) — *implicite, à expliciter* |

> **Point expert** : la règle « (7) … si montant >= 30 » du document source est ambiguë (30 quoi ? euros ? plancher ?). Une règle de gestion rédigée correctement est **sans ambiguïté, atomique, testable et datée**. L'atomicité de RG-04 (débit/crédit) n'était même pas mentionnée dans le PDF : c'est le genre d'exigence implicite qui cause les incidents en production — sur une transaction bancaire, on parle de **transaction de base de données** (commit/rollback).

## Relations entre cas d'utilisation : `include`, `extend`, généralisation

Quand le modèle grandit, il faut structurer les cas entre eux :

| Relation | Notation | Sémantique | Exemple |
|---|---|---|---|
| **Inclusion** | `--include-->` | Le cas de base exécute **toujours** le cas inclus | « Effectuer un virement » include « S'authentifier » (étapes 1-4) |
| **Extension** | `--extend-->` | Le cas étendant s'exécute **parfois**, sous condition | « Alerter la surveillance » extend « Effectuer un virement » (si montant > seuil) |
| **Généralisation** | `--|>` | Spécialisation : la fille hérite du comportement | « Virement instantané » généralise « Effectuer un virement » |

**Applications au cas virement :**

- Les étapes (1) à (4) forment un cas réutilisable : **« S'authentifier au DAB »** — inclus par tous les cas du distributeur (retrait, consultation, virement). → *include*.
- La retenue de carte après 3 échecs est un comportement conditionnel : **« Retenir la carte »** — *extend* de « S'authentifier », point d'extension à l'étape (4).
- Un futur **« Virement instantané »** (SEPA instant) hériterait du cas de base en redéfinissant RG-04. → *généralisation*.

> **Règle de décision** : `include` pour **factoriser** (éviter la duplication entre cas), `extend` pour **optionnaliser** (isoler ce qui n'arrive que parfois). Si vous hésitez, demandez-vous : le cas inclus s'exécute-t-il *toujours* (include) ou *parfois* (extend) ?

## Spécifications non fonctionnelles : le niveau expert

Les « besoins techniques » et « besoins UI » se spécifient par catégories, avec des **critères mesurables** :

| Catégorie | Exigences pour le cas virement | Critère mesurable |
|---|---|---|
| **Performance** | Temps de réponse de la vérification de solde | p95 < 2 s ; timeout applicatif 5 s → E1 |
| **Sécurité** | Code confidentiel chiffré en transit et jamais journalisé ; conformité PCI-DSS ; blocage après 3 échecs (RG-01) | Audit annuel ; aucune trace du PIN dans les logs |
| **Fiabilité** | Transaction atomique (RG-04) ; pas de débit sans crédit en cas de coupure | Reprise sur incident testée ; idempotence du step (8) |
| **Disponibilité** | Distributeur opérationnel | 99,5 % (SLA) |
| **Auditabilité** | Chaque virement journalisé (horodatage, comptes, montant, résultat) | Rétention 10 ans, conformité réglementaire bancaire |
| **Concurrence** | Deux virements simultanés sur le même compte : le solde ne peut pas devenir négatif | Test de charge ; verrouillage optimiste/pessimiste documenté |
| **UI/UX** | Masquage de la saisie du code ; messages d'erreur non techniques (pas de stack trace) ; affichage du montant avant confirmation | Maquettes validées ; test utilisateur |
| **i18n/Accessibilité** | Messages multilingues ; lecteur de carte accessible (RGAA/WCAG) | Audit accessibilité |

> **Point expert** : une exigence non fonctionnelle sans **critère mesurable** n'est pas une exigence (« le système doit être rapide » n'est pas testable ; « p95 < 2 s » l'est). C'est le cœur de la méthode SMART appliquée aux exigences.

## Du scénario aux tests : BDD et Gherkin

Le scénario nominal et les alternatives sont le **matériau direct des tests d'acceptation** (méthode BDD — Behavior Driven Development). Chaque chemin (nominal, alternative, exception) devient un scénario Gherkin :

```gherkin
# Chemin nominal
Fonctionnalité: Effectuer un virement
  En tant que client de la banque
  Je veux transférer un montant d'un compte vers un autre
  Afin de payer un bénéficiaire

  Contexte:
    Étant donné un distributeur en état de marche
    Et une carte valide associée au compte "FR76-111" crédité de 500 €

  Scénario: Virement nominal
    Quand le client s'authentifie avec son code confidentiel
    Et il effectue un virement de 200 € vers le compte "FR76-222"
    Alors le compte "FR76-111" est débité de 200 €
    Et le compte "FR76-222" est crédité de 200 €
    Et le système affiche un message de réussite
    Et le système restitue la carte

  Scénario: Solde insuffisant [RG-03 — alternative en (7)]
    Quand le client s'authentifie avec son code confidentiel
    Et il effectue un virement de 600 € vers le compte "FR76-222"
    Alors un message d'insuffisance de solde est affiché
    Et le système demande à nouveau les informations du virement
    Et aucun montant n'est transféré

  Scénario: Code erroné 3 fois [RG-01 — alternative en (4)]
    Quand le client saisit un code erroné 3 fois
    Alors un message d'erreur est affiché
    Et la carte est retenue
    Et aucun montant n'est transféré
```

**Correspondance chemin ⇄ test :**

| Chemin du cas | Scénario de test |
|---|---|
| Nominal (1-10) | « Virement nominal » |
| Alternative en (4) [RG-01] | « Code erroné 3 fois » |
| Alternative en (7) [RG-02] | « Compte inexistant » |
| Alternative en (7) [RG-03] | « Solde insuffisant » |
| Exception en (7) [E1] | « Vérification du solde indisponible » |

> **Point expert** : si un chemin du cas d'utilisation n'a pas de test, il est *non spécifié de fait* (specification by example). La couverture des chemins est le premier indicateur de complétude du cas.

## Traceabilité et cycle de vie

En environnement professionnel, le cas d'utilisation vit dans un référentiel d'exigences et reste lié à ses réalisations :

```text
Exigence métier (EX-01)
   └──> Cas d'utilisation (UC-BANQUE-001)
            ├──> Règles de gestion (RG-01..04)
            ├──> Diagramme de séquence système (SS-001)
            ├──> Code / composants (issue, ticket)
            └──> Tests d'acceptation (Gherkin, Jira Xray…)
```

- **Versionner** chaque modification du cas (qui, quand, quoi) — le champ `Version` de l'identification n'est pas décoratif.
- **Tracer** chaque exigence jusqu'au test : en cas de régression, on sait quel cas, quelle règle et quel ticket sont impactés.
- **Statuts** : `brouillon` → `validé` (par le métier) → `implémenté` → `testé` → `livré`. Un cas non validé par le métier n'est pas une base de développement.

## Anti-patterns fréquents (revue de cas d'utilisation)

| Anti-pattern | Problème | Correction |
|---|---|---|
| « Le système clique sur OK » | Décrit l'UI, pas l'intention | « Le système confirme l'opération » |
| Étapes avec « et » (« vérifie et enregistre ») | Deux responsabilités, test ambigu | Scinder en deux étapes |
| Alternatives sans point de reprise | Développeur invente le comportement | « En (7) … l'étape (6) est reproduite » |
| Cas d'utilisation de 20 chemins | Illisible, intestable | Décomposer via `include`/`extend`, extraire les RG |
| Nom au participe (« Virement effectué ») | Pas une action | Tournure infinitive : « Effectuer un virement » |
| Précondition triviale (« l'utilisateur est connecté ») quand le cas **include** une authentification | Redondance ou incohérence | Choisir : précondition **ou** cas inclus, pas les deux |
| Postcondition « le virement est effectué » | Reprend l'objectif, n'apporte rien | Décrire **l'état du système** : soldes modifiés, journal écrit |
| Absence d'exceptions techniques | Le code réel devra inventer les comportements d'erreur | Expliciter E1 (indisponibilité), timeout, etc. |

## Passage à la conception : le cas d'utilisation ne suffit pas

Un cas d'utilisation décrit le **quoi** (comportement observable). La conception ajoute le **comment** :

- **Diagramme de séquence système** : même contenu que le scénario, formalisé UML (lignes de vie Acteur/Système, messages synchrones) — généralement un diagramme par chemin significatif.
- **Diagramme de classes / domaine** : `Compte`, `Client`, `Mouvement`… les entités impliquées par RG-02 à RG-04.
- **Modèle de données et transactions** : RG-04 se traduit en transaction ACID (cf. § 7).
- **Machine à états** du DAB (en attente → carte insérée → authentifié → transaction → restitution) : utile quand les cas partagent un état global.

> **Limite à connaître** : les cas d'utilisation excellent pour le fonctionnel interactif, mais sont inadaptés aux systèmes temps réel, batchs ou événementiels purs — on préfère alors les stories, les specifications by example ou les modèles de flux d'événements.

---

# Exemple complet : « Effectuer un virement » (version source)

## Identification

| Rubrique | Valeur |
|---|---|
| **Objectif** | Transférer un montant d'un compte vers un autre |
| **Acteur** | Client de la banque |
| **Date** | 10/10/2010 |
| **Auteur** | Bob Latrume |
| **Version** | 1.0 |

## Pré-conditions

- Le distributeur est en état de marche et attend l'insertion d'une carte.
- Il existe au moins un compte du client connu par le système.

## Scénario nominal

1. Le client introduit sa carte dans le lecteur de carte du distributeur.
2. Le système lit la carte et demande au client d'entrer son code confidentiel.
3. Le client rentre son code.
4. Le système vérifie la validité du code.
5. Le client demande à effectuer un virement.
6. Le système demande au client le numéro du compte d'origine, le montant et le numéro du compte de destination.
7. Le système vérifie l'existence des comptes et le solde du compte d'origine (si montant >= 30).
8. Le système enregistre le mouvement du montant à partir du compte d'origine vers le compte destination.
9. Le système affiche un message de réussite.
10. Le système restitue sa carte au client.

## Alternatives

- **En (4)** : le code du client est incorrect. Un message est affiché et l'étape (2) est reproduite. Au bout de trois erreurs, un message est affiché et la carte n'est pas restituée.
- **En (7)** : si un numéro de compte n'existe pas, un message est affiché et l'étape (6) est reproduite.
- **En (7)** : si le solde du compte d'origine est inférieur au montant à transférer, un message est affiché et l'étape (6) est reproduite.

## Exception

- **En (7)** : le système n'est pas en mesure de vérifier le solde. Un message annonçant le problème est affiché, puis l'étape (10) est réalisée.

## Post-conditions

- Le compte d'origine est débité du montant.
- Le compte destination est crédité du montant.
- Le système attend l'insertion de la carte d'un nouveau client.

---

---

# Exercices corrigés

Quatre exercices progressifs pour maîtriser la rédaction et la revue de cas d'utilisation. Cherchez la solution avant de la lire : chaque énoncé est volontairement incomplet ou fautif, comme dans la vraie vie.

## Exercice 1 — Débutant : compléter une description

**Énoncé.** On vous donne le début de la description textuelle du cas « Retirer de l'argent au distributeur ». Complétez les éléments manquants : le nom des deux acteurs, les préconditions, le scénario nominal (5 étapes maximum) et une postcondition.

**Compétences visées.** Distinguer acteurs principaux et secondaires (§1) ; formuler des préconditions vérifiables (§2) ; rédiger un scénario nominal avec alternance acteur/système (§5) ; distinguer postcondition de succès et état final du système.

> **Identification**
> - Objectif : Obtenir des billets depuis son compte bancaire
> - Acteurs : ???
> - Version : 1.0

**Solution.**

- **Acteurs** : principal = le Client (il réalise le cas) ; secondaire = le Système bancaire central (il reçoit les informations de débit sans agir directement).
- **Préconditions** :
    - le distributeur est en état de marche et dispose de billets ;
    - le client possède une carte et un compte connus du système.
- **Scénario nominal** (5 étapes) :
    1. Le client introduit sa carte dans le lecteur.
    2. Le système vérifie la carte et demande le code confidentiel.
    3. Le client saisit son code.
    4. Le système valide le code et demande le montant du retrait.
    5. Le système délivre les billets, le reçu, et restitue la carte.
- **Postcondition** : le compte du client est débité du montant retiré.

**Critères de réussite** : tournure infinitive pour le nom, une action par étape, alternance acteur/système, aucune mention d'interface (pas de « bouton », pas d'« écran tactile »).

## Exercice 2 — Intermédiaire : alternatives, exceptions et règles de gestion

**Énoncé.** Une équipe a rédigé ce cas d'utilisation pour un logiciel de bibliothèque :

> **Cas « Emprunter un livre »**
> 1. L'adhérent présente son dossier.
> 2. Le bibliothécaire scanne la carte et le livre.
> 3. Le système enregistre l'emprunt et vérifie que l'adhérent n'a pas dépassé 5 emprunts et que le livre est disponible, sinon un message est affiché.
> 4. Le système fixe la date de retour à 21 jours plus tard et imprime le bon de prêt.

**Compétences visées.** Détecter les défauts de rédaction d'un cas existant (§12) ; scinder des étapes multi-responsabilités (§5) ; expliciter les alternatives avec point de reprise (§6) ; extraire et formaliser des règles de gestion (§7).

1. Identifiez les défauts de rédaction (au moins 3).
2. Réécrivez les étapes 3 et 4.
3. Extrayez les règles de gestion et formatez-les en tableau (ID, règle, source).

**Solution.**

**Défauts identifiés :**

1. L'étape 3 enchaîne **trois responsabilités** avec un « et » et un « sinon » : l'enregistrement, deux vérifications et le message d'erreur — impossible à tester étape par étape.
2. Les conditions d'échec sont noyées dans le nominal : il manque des **alternatives explicites** avec point de reprise.
3. La règle métier « 5 emprunts » et « 21 jours » est **implicite et non identifiée** (pas de RG).
4. L'étape 4 mélange décision métier (21 jours) et action d'interface (imprimer).

**Réécriture :**

| # | Acteur | Système |
|---|---|---|
| 3 | — | Vérifie que le livre est disponible [RG-01] |
| 4 | — | Vérifie que l'adhérent a moins de 5 emprunts en cours [RG-02] |
| 5 | — | Enregistre l'emprunt avec une date de retour à J+21 [RG-03] |
| 6 | — | Imprime le bon de prêt |

*Alternatives* : en (3), si le livre n'est pas disponible, un message est affiché et le cas se termine. En (4), si l'adhérent a atteint la limite, un message est affiché et le cas se termine.

**Règles de gestion :**

| ID | Règle | Source |
|---|---|---|
| RG-01 | Un livre déjà emprunté ne peut pas être prêté | Alternative en (3) |
| RG-02 | Un adhérent a au plus 5 emprunts simultanés | Alternative en (4) |
| RG-03 | La durée d'un prêt est de 21 jours | Étape (5) |

## Exercice 3 — Expert : revue et refactoring d'un cas d'utilisation

**Énoncé.** Voici un cas d'utilisation tel qu'un junior l'a rédigé. Effectuez une **revue complète** : liste des anti-patterns (avec la section du cours qui s'y rapporte), puis proposition de refactoring (relations `include`/`extend` si pertinent, extraction des RG, ajout des exceptions oubliées).

**Compétences visées.** Conduire une revue systématique d'un cas d'utilisation (§12) ; appliquer les relations `include`/`extend` pour restructurer (§8) ; identifier les exigences implicites critiques (atomicité, §7) ; spécifier les exceptions techniques et leurs états finaux (§6).

> **Cas « Valider une commande »**
> 1. Le client clique sur le bouton « Payer maintenant ».
> 2. Le système vérifie le stock, vérifie l'adresse de livraison, vérifie le moyen de paiement et si tout est bon il débite le client, réserve le stock, envoie un email de confirmation et affiche la page de succès.
> 3. Si le paiement échoue, le système plante.
> 4. La commande est passée.

**Solution.**

**Revue — anti-patterns relevés :**

| # | Défaut | Section du cours |
|---|---|---|
| 1 | « Le client clique sur le bouton » : détail d'interface, pas l'intention | §12 (anti-pattern UI) |
| 2 | Étape 2 : **cinq** responsabilités en une étape, « si tout est bon » non testable | §5 (une action par étape) |
| 3 | Aucune alternative nommée, aucun point de reprise | §6 (alternatives/exceptions) |
| 4 | « Le système plante » : comportement d'exception non spécifié | §6, §12 |
| 5 | Aucune règle de gestion identifiée (stock, paiement, réservation) | §7 |
| 6 | Étape 4 au participe : n'est pas une action | §12 |
| 7 | L'atomicité paiement/stock n'est jamais évoquée : exigence implicite critique | §7 (RG-04 du cas virement) |
| 8 | L'email de confirmation suggère un comportement **optionnel** (email non envoyé si service indisponible ?) — candidat `extend` | §8 |

**Refactoring proposé :**

- **Extraction** : les étapes de vérification du client + paiement forment un cas réutilisable **« S'authentifier et payer »** — *include* (réutilisé par « Retourner une commande »).
- **Extension** : **« Envoyer une confirmation par email »** — *extend* du cas de base (le cas reste un succès même si l'email échoue ; l'état final le précise).
- **Nouveau scénario nominal** :

| # | Acteur | Système |
|---|---|---|
| 1 | Confirme sa commande | — |
| 2 | — | Vérifie la disponibilité du stock [RG-01] |
| 3 | — | Vérifie la validité de l'adresse de livraison [RG-02] |
| 4 | — | Débite le client et réserve le stock **de façon atomique** [RG-03] |
| 5 | — | Passe la commande au statut « validée » |
| 6 | — | Affiche la confirmation de commande |

- **Alternatives** : en (2) stock insuffisant → message, fin du cas. En (3) adresse invalide → le système demande une correction, reprise en (3).
- **Exceptions** : en (4) paiement refusé par la banque → message, retour au choix du moyen de paiement (reprise en (3) du cas inclus). En (4) indisponibilité du service de paiement → message « réessayez plus tard », la commande reste « en attente », **rien n'est débité ni réservé** (atomicité).
- **Règles de gestion** :

| ID | Règle | Source |
|---|---|---|
| RG-01 | Une ligne de commande est réservable si le stock disponible couvre la quantité | Alternative en (2) |
| RG-02 | L'adresse doit être complète et conforme au format postal du pays | Alternative en (3) |
| RG-03 | Débit et réservation de stock sont **indissociables** : les deux réussissent, ou aucun n'est enregistré | Exception en (4) |

**Critères de réussite expert** : le cas refactorisé ne contient que des étapes observables et testables, chaque chemin d'échec a un état final explicite, et rien d'essentiel (atomicité, email optionnel) ne reste implicite.

## Exercice 4 — Expert : rédiger un dossier complet depuis un brief métier

**Énoncé.** Brief du client : *« Nous lançons une plateforme de réservation de créneaux pour salles de sport. Un membre choisit un créneau, réserve s'il reste des places, et peut annuler jusqu'à 2 heures avant. Aux heures de pointe, 500 membres se connectent en même temps ; la réservation doit prendre moins de 2 secondes. Le RGPD s'applique. Les centres veulent pouvoir bloquer les réservations des membres ayant des impayés. »*

Rédigez le **dossier complet** du cas « Réserver un créneau » : identification tabulaire (avec ID, déclencheur, postconditions garanties), scénario nominal en tableau acteur/système, alternatives, exceptions, règles de gestion, spécifications non fonctionnelles **mesurables** et un scénario Gherkin.

**Compétences visées.** Transformer un brief métier en exigences tracées (§11) ; rédiger un dossier au format tabulaire complet (§4) ; rendre les exigences non fonctionnelles mesurables (§9) ; anticiper les exigences implicites de concurrence (§7) ; formaliser les tests d'acceptation en Gherkin (§10).

**Solution (corrigé type).**

**Identification tabulaire :**

| Champ | Contenu |
|---|---|
| **ID** | UC-SPORT-001 |
| **Nom** | Réserver un créneau |
| **Objectif** | Permettre à un membre de réserver une place dans un créneau |
| **Acteur principal** | Membre |
| **Acteurs secondaires** | Responsable de centre (statistiques d'occupation) |
| **Préconditions** | • Le membre est authentifié (cas inclus « S'authentifier »)<br>• Le planning du centre est publié |
| **Déclencheur** | Le membre consulte un créneau disponible |
| **Postconditions garanties** | Le créneau affiche un nombre de places à jour (réservé ou non) |
| **Postconditions de succès** | Une réservation est créée ; la capacité du créneau est décrémentée |
| **Version** | 1.0 — [date] |

**Scénario nominal :**

| # | Acteur | Système |
|---|---|---|
| 1 | Sélectionne un créneau | — |
| 2 | — | Vérifie que le membre n'a pas d'impayé [RG-01] |
| 3 | — | Vérifie qu'il reste des places [RG-02] |
| 4 | — | Crée la réservation et décrémente la capacité **atomiquement** [RG-03] |
| 5 | — | Affiche la confirmation avec l'heure limite d'annulation |

**Alternatives** : en (2), membre avec impayés → message « contactez votre centre », fin du cas. En (3), plus de places → le système propose la liste d'attente (variante, hors périmètre v1).

**Exceptions** : en (3) ou (4), contention sur la dernière place (deux membres simultanés) → le système garantit qu'un seul des deux obtient la place [RG-03, verrouillage] ; le perdant reçoit le message « créneau complet ».

**Règles de gestion :**

| ID | Règle | Source |
|---|---|---|
| RG-01 | Un membre ayant un impayé en cours ne peut pas réserver | Alternative en (2) — exigence client |
| RG-02 | Une réservation n'est possible que si la capacité du créneau n'est pas atteinte | Alternative en (3) |
| RG-03 | Création de réservation et décrément de capacité sont atomiques ; une place ne peut être attribuée qu'à un seul membre | Exception — exigence implicite de concurrence |
| RG-04 | L'annulation est possible jusqu'à 2 h avant le début du créneau | Cas « Annuler une réservation » (lien) |

**Spécifications non fonctionnelles mesurables :**

| Catégorie | Exigence | Critère |
|---|---|---|
| Performance | Temps de réservation | p95 < 2 s (exigence client) ; test de charge 500 utilisateurs simultanés |
| Concurrence | Pas de sur-réservation | 0 place attribuée au-delà de la capacité, vérifié par test de contention |
| Conformité | RGPD | Consentement tracé ; droit à l'effacement < 30 jours ; minimisation des données |
| Disponibilité | Pic d'usage (lundi 12 h) | SLA 99,5 % ; dégradation gracieuse (file d'attente) |
| Sécurité | Comptes membres | Authentification forte ; données personnelles chiffrées au repos |
| Auditabilité | Impayés / blocages | Journal des décisions RG-01 (qui, quand, pourquoi) |

**Scénario Gherkin (chemin nominal + contention) :**

```gherkin
Fonctionnalité: Réserver un créneau
  En tant que membre du centre
  Je veux réserver une place dans un créneau
  Afin de m'assurer d'avoir ma séance

  Contexte:
    Étant donné un membre authentifié sans impayé
    Et un créneau "Yoga lundi 12h" d'une capacité de 20 places

  Scénario: Réservation nominale
    Quand le membre réserve le créneau "Yoga lundi 12h"
    Alors une réservation est créée
    Et le créneau affiche 19 places restantes
    Et la confirmation indique l'heure limite d'annulation

  Scénario: Dernière place, deux membres simultanés [RG-03]
    Étant donné un créneau "HIIT mardi 18h" d'une capacité de 1 place
    Quand deux membres réservent ce créneau au même instant
    Alors exactement un membre obtient la réservation
    Et l'autre reçoit le message "créneau complet"

  Scénario: Membre avec impayé [RG-01]
    Étant donné un membre avec un impayé en cours
    Quand le membre réserve le créneau "Yoga lundi 12h"
    Alors un message "contactez votre centre" est affiché
    Et aucune réservation n'est créée
```

> **Critères de réussite expert** : chaque exigence du brief trouve une trace dans le dossier (RG-01 ← impayés, NFR performance ← 2 s, RGPD ← conformité, RG-03 ← concurrence implicite) ; aucune exigence non mesurable ; les chemins d'échec ont tous un état final explicite.

---

# Ressources

- [UML 2.5 specification — Use Cases (OMG)](https://www.omg.org/spec/UML/2.5.1) — référence formelle
- A. Cockburn, *Writing Effective Use Cases* (Addison-Wesley) — la référence sur les formats tabulaires et les niveaux de granularité
- [Cucumber / Gherkin](https://cucumber.io/docs/gherkin/reference/) — scénarios d'acceptation exécutables
- [Cyrille Bauduin — Rédiger un cas d'utilisation](http://www.uml.fr) — bonnes pratiques en français
- [OpenMDAO UML use case include/extend](https://en.wikipedia.org/wiki/Use_case) — synthèse des relations entre cas
