---
titre: Les Design Patterns
tags: [python, design-patterns, gof, solid, architecture]
niveau: debutant-expert
ordre: 1
resume: Les 23 patterns du Gang of Four, les principes SOLID, les patterns idiomatiques Python, les anti-patterns et les patterns d'architecture.
---

# Introduction : qu'est-ce qu'un design pattern ?

Un **design pattern** (motif de conception) est une **solution éprouvée et réutilisable à un problème récurrent de conception logicielle**, dans un contexte donné. Ce n'est ni une bibliothèque, ni un morceau de code à copier-coller : c'est un *plan de conception* que l'on adapte.

Le concept vient de l'architecture (Christopher Alexander, *A Pattern Language*) et a été transposé au logiciel par le **Gang of Four** (GoF) — Gamma, Helm, Johnson et Vlissides — dans *Design Patterns: Elements of Reusable Object-Oriented Software* (1994), qui formalise **23 patterns** répartis en **3 familles** :

```mermaid
flowchart TB
  GoF["Les 23 patterns du Gang of Four"]
  GoF --> C["Création (5) : comment créer les objets ?"]
  GoF --> S["Structure (7) : comment composer les objets ?"]
  GoF --> B["Comportement (11) : comment les objets collaborent-ils ?"]
  C --> c["`Singleton
  Factory Method
  Abstract Factory
  Builder
  Prototype`"]
  S --> s["`Adapter
  Bridge
  Composite
  Decorator
  Facade
  Flyweight
  Proxy`"]
  B --> b["`Chain of Responsibility
  Command
  Interpreter
  Iterator
  Mediator
  Memento
  Observer
  State
  Strategy
  Template Method
  Visitor`"]
```

**Pourquoi apprendre les patterns ?**

1. **Vocabulaire commun** : dire « on utilise un Observer ici » communique en 3 mots une conception qui prendrait 10 minutes à expliquer.
2. **Éviter de réinventer la roue** (souvent carrée) : ces solutions ont été éprouvées pendant des décennies.
3. **Comprendre les frameworks** : Spring (Singleton, Factory, Proxy), Django (Observer via les signals), React (Observer, State)… les patterns sont partout.
4. **Passer à l'échelle** : un code bien structuré avec les bons patterns est plus testable, plus extensible, plus maintenable.

**Les trois mythes à déconstruire d'emblée :**

- *« Plus de patterns = meilleur code »* : Faux. Un pattern mal utilisé ajoute de la complexité gratuite. Le meilleur pattern est parfois « pas de pattern » (voir section 8).
- *« Les patterns sont figés »* : le GoF décrit une *intention* ; l'implémentation varie selon le langage — parfois radicalement en Python (section 7).
- *« Les patterns remplacent la conception »* : ils outillent la conception, ils ne la remplacent pas. Comprendre **pourquoi** un pattern existe est plus important que mémoriser son code.

## Comment lire ce cours

- Les **sections 2 à 6** couvrent les fondations (SOLID) puis les 23 patterns GoF, famille par famille. Chaque pattern suit le même gabarit : *Intention* → *Quand l'utiliser* → *Exemple Python* → *Pièges et conseils*.
- La **section 7** montre ce que Python simplifie ou remplace nativement.
- La **section 8** liste les anti-patterns — les erreurs à ne pas commettre.
- La **section 9** monte en expertise : patterns d'architecture (Fowler), DDD, concurrence.
- Les **exercices corrigés** (section 11) couvrent les quatre niveaux.

# Fondations : les principes SOLID

Les patterns ne tombent pas du ciel : ils incarnent des principes de conception. Les cinq principes **SOLID** (popularisés par Robert C. Martin, *Uncle Bob*) sont le socle — comprendre les patterns, c'est comprendre **quel principe** chacun sert.

```mermaid
flowchart TB
  SOLID["SOLID"]
  SOLID --> S["`**S** · Single Responsibility
  Une classe, une seule raison de changer`"]
  SOLID --> O["`**O** · Open / Closed
  Ouvert à l'extension, fermé à la modification`"]
  SOLID --> L["`**L** · Liskov Substitution
  Une sous-classe remplace sa classe mère sans rien casser`"]
  SOLID --> I["`**I** · Interface Segregation
  Des interfaces petites et spécialisées`"]
  SOLID --> D["`**D** · Dependency Inversion
  Dépendre des abstractions, pas des implémentations`"]
```

## S — Single Responsibility Principle (SRP)

Une classe ne doit avoir **qu'une seule raison de changer**.

```python
# MAUVAIS : cette classe change si le calcul change OU si le format change
class Rapport:
    def calculer_totaux(self): ...
    def generer_pdf(self): ...

# BON : deux responsabilités, deux classes
class Rapport:
    def calculer_totaux(self): ...

class RapportPDF:  # ne change que si le format change
    def exporter(self, rapport): ...
```

## O — Open/Closed Principle (OCP)

**Ouvert à l'extension, fermé à la modification** : on ajoute des comportements en ajoutant du code, pas en modifiant l'existant.

```python
# MAUVAIS : chaque nouvelle forme impose de modifier aire()
def aire(forme):
    if forme.type == "cercle":
        return 3.14 * forme.r ** 2
    elif forme.type == "rectangle":
        return forme.l * forme.h

# BON (pattern Strategy/Polymorphisme) : ajouter un Triangle = ajouter une classe
class Forme(ABC):
    @abstractmethod
    def aire(self): ...
```

## L — Liskov Substitution Principle (LSP)

Une classe fille doit pouvoir remplacer sa mère **sans casser le code client**. Le classique de la violation :

```python
class Oiseau:
    def voler(self): ...

class Pingouin(Oiseau):
    def voler(self):  # violation : lève une exception !
        raise NotImplementedError("Un pingouin ne vole pas")
```

Correction : la hiérarchie est fausse. Il faut séparer `Oiseau` et `OiseauVolant` — le pattern **Composite** (section 5) et le refactoring « Pull Up / Push Down » traitent ce genre de cas.

## I — Interface Segregation Principle (ISP)

Pas de « grosses interfaces » qui forcent les clients à implémenter ce qu'ils n'utilisent pas :

```python
# MAUVAIS : une imprimante basique doit implémenter fax() et scan()
class MachineToutEnUn(Protocol):
    def imprimer(self): ...
    def faxer(self): ...
    def scanner(self): ...

# BON : des interfaces ciblées
class Imprimante(Protocol):
    def imprimer(self): ...

class Scanner(Protocol):
    def scanner(self): ...
```

## D — Dependency Inversion Principle (DIP)

Les modules de haut niveau doivent dépendre d'**abstractions**, pas de détails. C'est le fondement de l'**injection de dépendance** (voir votre cours POO, section 12) et du pattern **Strategy** :

```python
# MAUVAIS : Notification dépend de EmailSender (détail concret)
class Notification:
    def __init__(self):
        self.sender = EmailSender()

# BON : dépend d'une abstraction, injectée de l'extérieur
class Notification:
    def __init__(self, sender: Notificateur):  # abstraction
        self.sender = sender
```

> **Fil rouge du cours** : presque chaque pattern GoF est la réponse mécanique à un principe SOLID violé. Factory Method → OCP. Strategy → OCP + DIP. Facade → SRP. Adapter → LSP/ISP. Observer → DIP…

# Vue d'ensemble des 23 patterns

| Famille | Pattern | Intention en une phrase | Fréquence en entreprise |
|---|---|---|---|
| Création | Singleton | Une seule instance, accès global | ★★★★★ |
| Création | Factory Method | Déléguer l'instanciation aux sous-classes | ★★★★★ |
| Création | Abstract Factory | Créer des familles d'objets cohérents | ★★★☆☆ |
| Création | Builder | Construire des objets complexes pas à pas | ★★★★☆ |
| Création | Prototype | Cloner des objets existants | ★★☆☆☆ |
| Structure | Adapter | Convertir une interface en une autre | ★★★★☆ |
| Structure | Bridge | Séparer l'abstraction de l'implémentation | ★★☆☆☆ |
| Structure | Composite | Traiter objets uniques et arbres uniformément | ★★★☆☆ |
| Structure | Decorator | Ajouter des responsabilités dynamiquement | ★★★★☆ |
| Structure | Facade | Interface simplifiée d'un sous-système | ★★★★★ |
| Structure | Flyweight | Partager l'état commun pour économiser la mémoire | ★☆☆☆☆ |
| Structure | Proxy | Contrôler l'accès à un objet | ★★★☆☆ |
| Comportement | Chain of Responsibility | Faire circuler une requête dans une chaîne | ★★★☆☆ |
| Comportement | Command | Encapsuler une requête en objet | ★★★★☆ |
| Comportement | Interpreter | Interpréter une grammaire | ★☆☆☆☆ |
| Comportement | Iterator | Parcourir une collection sans exposer sa structure | ★★★★★ (natif) |
| Comportement | Mediator | Centraliser les communications entre objets | ★★☆☆☆ |
| Comportement | Memento | Sauvegarder/restaurer un état | ★★☆☆☆ |
| Comportement | Observer | Notifier les abonnés d'un changement | ★★★★★ |
| Comportement | State | Comportement qui change selon l'état interne | ★★★☆☆ |
| Comportement | Strategy | Famille d'algorithmes interchangeables | ★★★★★ |
| Comportement | Template Method | Squelette d'algorithme dans une classe mère | ★★★☆☆ |
| Comportement | Visitor | Ajouter des opérations à une hiérarchie | ★★☆☆☆ |

# Patterns de création

## Singleton

**Intention** : garantir qu'une classe n'a qu'**une seule instance** et fournir un point d'accès global.

**Quand l'utiliser** : configuration globale, pool de connexions, logger.

```python
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # True
```

**Pièges et conseils** :

- L'implémentation ci-dessus n'est **pas thread-safe** : deux threads peuvent créer deux instances simultanément. En environnement multi-thread, protégez avec un `threading.Lock` dans `__new__`.
- Le Singleton est un **état global** : il casse la testabilité (les tests se partagent l'instance) et masque les dépendances. Alternative souvent meilleure : un module Python (nativement singleton) ou une injection de dépendance.

## Factory Method

**Intention** : définir une interface pour créer un objet, en laissant les sous-classes **décider de la classe à instancier**.

```mermaid
classDiagram
  class Exportateur {
    <<abstract>>
    +creer_document()* Document
    +exporter(donnees)
  }
  class ExportateurPDF {
    +creer_document() Document
  }
  class ExportateurHTML {
    +creer_document() Document
  }
  class Document {
    <<interface>>
    +rendre(donnees)
  }
  class DocumentPDF {
    +rendre(donnees)
  }
  class DocumentHTML {
    +rendre(donnees)
  }
  Exportateur <|-- ExportateurPDF
  Exportateur <|-- ExportateurHTML
  Document <|.. DocumentPDF
  Document <|.. DocumentHTML
  Exportateur ..> Document : utilise
  ExportateurPDF ..> DocumentPDF : «create»
  ExportateurHTML ..> DocumentHTML : «create»
```

**Quand l'utiliser** : le code client doit être découplé des classes concrètes ; le type d'objet dépend du contexte.

```python
from abc import ABC, abstractmethod

class Exportateur(ABC):
    @abstractmethod
    def creer_document(self): ...

    def exporter(self, donnees):  # méthode utilisant le produit
        document = self.creer_document()
        return document.rendre(donnees)

class ExportateurPDF(Exportateur):
    def creer_document(self):
        return DocumentPDF()

class ExportateurHTML(Exportateur):
    def creer_document(self):
        return DocumentHTML()

# Le code client ne connaît que Exportateur et "document" :
for exportateur in [ExportateurPDF(), ExportateurHTML()]:
    print(exportateur.exporter({"titre": "Rapport"}))
```

**Pièges et conseils** : ne pas confondre avec une simple « factory function ». Le pattern est utile quand la **création s'accompagne d'un comportement** (ici, `exporter`). En Python, une simple fonction ou un dict de classes suffit souvent si le comportement est trivial (cf. section 7).

## Abstract Factory

**Intention** : créer des **familles d'objets liés** sans spécifier leurs classes concrètes — garantir la cohérence de la famille.

**Quand l'utiliser** : plusieurs « thèmes » interopérables (UI Windows/Mac, exportateurs Office/PDF…).

```python
class FabriqueUI(ABC):
    @abstractmethod
    def bouton(self): ...
    @abstractmethod
    def fenetre(self): ...

class FabriqueWindows(FabriqueUI):
    def bouton(self): return BoutonWindows()
    def fenetre(self): return FenetreWindows()

class FabriqueMac(FabriqueUI):
    def bouton(self): return BoutonMac()
    def fenetre(self): return FenetreMac()

# Impossible de créer une FenetreWindows avec un BoutonMac :
# la cohérence est garantie par la fabrique.
app = Application(FabriqueMac())
```

**Pièges et conseils** : ajouter un nouveau *type* d'objet (une `case_à_cocher`) impose de modifier **toutes** les fabriques → viol du principe OCP. Si les familles évoluent souvent sur un axe, préférez **Builder** ou **Bridge**.

## Builder

**Intention** : construire un objet complexe **étape par étape**, en séparant la construction de la représentation.

**Quand l'utiliser** : constructeur avec trop de paramètres optionnels (« telescoping constructor »), objets immuables à champs multiples.

```python
class RequeteHTTP:
    def __init__(self):
        self.methode = "GET"
        self.url = None
        self.entetes = {}
        self.corps = None

class RequeteBuilder:
    def __init__(self):
        self._requete = RequeteHTTP()

    def methode(self, m):
        self._requete.methode = m
        return self  # chaînage fluide

    def url(self, u):
        self._requete.url = u
        return self

    def entete(self, cle, valeur):
        self._requete.entetes[cle] = valeur
        return self

    def construire(self):
        assert self._requete.url, "URL obligatoire"
        return self._requete

requete = (RequeteBuilder()
           .methode("POST")
           .url("https://api.exemple.com/commandes")
           .entete("Content-Type", "application/json")
           .construire())
```

**Pièges et conseils** : en Python, les **dataclasses** et les paramètres nommés couvrent une grande partie des besoins (cf. section 7). Le Builder reste pertinent pour la **validation étape par étape** et les objets immuables complexes. Variante avancée : le *fluent builder* type-safe avec annotations de type.

## Prototype

**Intention** : créer de nouveaux objets par **clonage** d'un objet existant, plutôt que par instanciation coûteuse.

```python
import copy

class Graphe:
    def __init__(self, noeuds, liaisons):
        self.noeuds = noeuds          # calcul coûteux à reconstruire
        self.liaisons = liaisons

original = Graphe(calculer_noeuds_couteux(), [])
clone = copy.deepcopy(original)  # le "prototype"
clone.noeuds.append("nouveau")
# l'original n'est pas affecté
```

**Pièges et conseils** : bien distinguer `copy.copy` (superficiel — les objets internes sont **partagés**) et `copy.deepcopy` (complet). Le piège classique est le clonage superficiel d'un objet contenant des listes mutables. Cas d'usage réels : undo, caches d'objets coûteux, configuration par défaut variabilisée.

# Patterns de structure

## Adapter

**Intention** : **convertir l'interface d'une classe** en une autre attendue par le client — faire collaborer des classes incompatibles.

**Quand l'utiliser** : intégrer une bibliothèque tierce, du code legacy, des API hétérogènes.

```python
class SystemePaiementExterne:
    """API tierce : interface fixée, non modifiable."""
    def effectuer_paiement(self, montant_cents, carte):
        ...

class AdaptateurPaiement:
    """Traduit notre interface interne vers l'API externe."""
    def __init__(self, externe):
        self._externe = externe

    def payer(self, montant_euros, carte):
        cents = int(montant_euros * 100)
        return self._externe.effectuer_paiement(cents, carte)

# Le code métier dépend de notre interface, jamais de l'API tierce :
caisse = Caisse(AdaptateurPaiement(SystemePaiementExterne()))
caisse.encaisser(49.99, carte)
```

**Pièges et conseils** : c'est LE pattern d'intégration — il isole le code métier des détails externes et facilite les tests (injecter un faux adaptateur). Bien choisir entre *adapter d'objet* (composition, comme ici — à privilégier) et *adapter de classe* (héritage multiple, rarement pertinent).

## Bridge

**Intention** : séparer une **abstraction** de son **implémentation** pour qu'elles puissent évoluer indépendamment.

**Quand l'utiliser** : quand deux axes de variation se croisent (formes × moteurs de rendu, messages × canaux d'envoi) et que l'héritage exploserait en combinatoire.

```python
# MAUVAIS : héritage à 2 axes → 2 × 3 classes
# CercleVectoriel, CercleRaster, CarreVectoriel, CarreRaster...

# BON : Bridge — composition des deux axes
class MoteurRendu(ABC):
    @abstractmethod
    def dessiner_forme(self, forme): ...

class RenduVectoriel(MoteurRendu): ...
class RenduRaster(MoteurRendu): ...

class Forme:
    def __init__(self, moteur: MoteurRendu):  # le "pont"
        self.moteur = moteur
    def dessiner(self):
        self.moteur.dessiner_forme(self)

class Cercle(Forme): ...
class Carre(Forme): ...

# 2 + 2 classes au lieu de 4, et les axes évoluent indépendamment :
Cercle(RenduVectoriel()).dessiner()
Cercle(RenduRaster()).dessiner()
```

**Pièges et conseils** : Bridge est souvent confondu avec Adapter. Différence : Adapter se brise *après coup* sur des interfaces existantes incompatibles ; Bridge se conçoit *en amont* pour découpler deux axes. On le rencontre rarement explicitement — mais le principe (préférer la composition à l'héritage multiple sur 2 axes) est fondamental.

## Composite

**Intention** : composer les objets en **arbres** et traiter objets individuels et compositions **de manière uniforme**.

**Quand l'utiliser** : structures hiérarchiques — GUI (panneau contenant des widgets), fichiers/dossiers, catégories de produits, RH (équipe contenant des équipes).

```python
class Composant(ABC):
    @abstractmethod
    def taille(self): ...

class Fichier(Composant):  # feuille
    def __init__(self, nom, taille):
        self.nom, self.taille = nom, taille
    def taille(self):
        return self.taille

class Dossier(Composant):  # composite : contient d'autres composants
    def __init__(self, nom):
        self.nom = nom
        self.enfants = []
    def ajouter(self, enfant):
        self.enfants.append(enfant)
    def taille(self):
        return sum(e.taille() for e in self.enfants)  # récursif

racine = Dossier("projet")
src = Dossier("src")
src.ajouter(Fichier("main.py", 1000))
racine.ajouter(src)
racine.ajouter(Fichier("README.md", 200))
print(racine.taille())  # 1200 — même appel qu'un simple Fichier
```

**Pièges et conseils** : le client ne fait plus de `isinstance` pour distinguer feuilles et composites — c'est tout l'intérêt. Attention aux structures très profondes (récursion) et au fait que les feuilles n'ont pas toujours de sens pour toutes les opérations du composant (principe de ségrégation d'interfaces à surveiller).

## Decorator

**Intention** : **attacher dynamiquement des responsabilités** à un objet — envelopper l'objet dans des décorateurs qui ajoutent un comportement avant/après.

```mermaid
classDiagram
  class Cafe {
    <<abstract>>
    +prix()*
    +description()*
  }
  class CafeSimple {
    +prix()
    +description()
  }
  class DecorateurCafe {
    -cafe : Cafe
    +prix()
    +description()
  }
  class AvecLait {
    +prix()
    +description()
  }
  class AvecChantilly {
    +prix()
    +description()
  }
  Cafe <|-- CafeSimple
  Cafe <|-- DecorateurCafe
  DecorateurCafe o-- "1" Cafe : enveloppe
  DecorateurCafe <|-- AvecLait
  DecorateurCafe <|-- AvecChantilly
```

**Quand l'utiliser** : ajouter des fonctionnalités optionnelles sans sous-classer à l'infini ; ajouter des comportements transverses (log, cache, métriques, retry).

```python
class Cafe(ABC):
    @abstractmethod
    def prix(self): ...
    @abstractmethod
    def description(self): ...

class CafeSimple(Cafe):
    def prix(self): return 2.0
    def description(self): return "Café"

class DecorateurCafe(Cafe):
    def __init__(self, cafe: Cafe):
        self._cafe = cafe
    def prix(self): return self._cafe.prix()
    def description(self): return self._cafe.description()

class AvecLait(DecorateurCafe):
    def prix(self): return self._cafe.prix() + 0.5
    def description(self): return self._cafe.description() + " + lait"

class AvecChantilly(DecorateurCafe):
    def prix(self): return self._cafe.prix() + 0.8
    def description(self): return self._cafe.description() + " + chantilly"

commande = AvecChantilly(AvecLait(CafeSimple()))
print(commande.description(), commande.prix())  # Café + lait + chantilly 3.3
```

**Pièges et conseils** : en Python, le **décorateur de fonction** (`@memoize`, `@lru_cache`, `@app.route`) est une application directe et idiomatique de ce pattern — votre cours POO (section 3) en montre déjà (`@classmethod`, `@staticmethod`, `@property`). Attention à l'ordre d'empilement des décorateurs (du plus proche de l'objet au plus externe) et à l'identité des objets enveloppés (les décorateurs en cascade cassent `is` et parfois `type()`).

## Facade

**Intention** : fournir une **interface unifiée et simplifiée** à un sous-système complexe.

**Quand l'utiliser** : masquer la complexité interne ; réduire le couplage du code client au sous-système.

```python
class ConversionFichiers:
    def decoder(self, source): ...
class Compression:
    def compresser(self, data, niveau): ...
class Encryption:
    def chiffrer(self, data, cle): ...
class Stockage:
    def ecrire(self, data, destination): ...

class ConvertisseurFacade:
    """Une seule méthode au lieu de 4 dépendances à orchestrer."""
    def __init__(self):
        self._conv = ConversionFichiers()
        self._comp = Compression()
        self._enc = Encryption()
        self._sto = Stockage()

    def convertir(self, source, destination, cle):
        data = self._conv.decoder(source)
        data = self._comp.compresser(data, niveau=6)
        data = self._enc.chiffrer(data, cle)
        self._sto.ecrire(data, destination)

ConvertisseurFacade().convertir("video.mkv", "video.mp4", cle)
```

**Pièges et conseils** : la Facade ne doit pas devenir une « classe Dieu » qui absorbe toute la logique (cf. bonnes pratiques, votre cours POO §15). Facade ≠ Proxy : la Facade **simplifie** une interface ; le Proxy **préserve** l'interface et contrôle l'accès.

## Flyweight

**Intention** : **partager l'état intrinsèque** (commun) entre de nombreux objets pour économiser la mémoire — l'état extrinsèque (propre au contexte) est passé en paramètres.

**Quand l'utiliser** : des millions d'objets quasi identiques : particules, arbres d'une carte, glyphes d'un éditeur, cellules d'un tableur.

```python
class TypeArbre:
    """Flyweight : état intrinsèque partagé (lourd, immuable)."""
    def __init__(self, nom, couleur, texture):
        self.nom, self.couleur, self.texture = nom, couleur, texture
    def dessiner(self, x, y):  # l'état extrinsèque arrive en paramètre
        print(f"{self.nom} à ({x},{y})")

class FabriqueArbres:
    _types = {}
    @classmethod
    def obtenir(cls, nom, couleur, texture):
        cle = (nom, couleur, texture)
        if cle not in cls._types:  # on ne crée chaque type qu'UNE fois
            cls._types[cle] = TypeArbre(nom, couleur, texture)
        return cls._types[cle]

# 1 million d'arbres, mais seulement quelques dizaines de TypeArbre en mémoire :
arbres = [(FabriqueArbres.obtenir("Chêne", "vert", "dense"), x, y)
          for x, y in positions]
for arbre_type, x, y in arbres:
    arbre_type.dessiner(x, y)
```

**Pièges et conseils** : le Flyweight doit être **immuable** (il est partagé !). En Python, l'`interning` des petites chaînes et le partage des entiers sont des Flyweights natifs. Rarement nécessaire explicitement — mais crucial à connaître pour l'optimisation mémoire.

## Proxy

**Intention** : fournir un **substitut** à un objet pour **contrôler son accès** (lazy loading, contrôle des droits, cache, accès distant).

**Quand l'utiliser** : objet coûteux à créer, accès distant (RPC), sécurité, cache.

```python
class ImageReelle:
    def __init__(self, chemin):
        self.chemin = chemin
        self._charger()  # très coûteux
    def _charger(self):
        print(f"Chargement lourd de {self.chemin}")
    def afficher(self):
        print(f"Affichage de {self.chemin}")

class ProxyImage:
    """Même interface, mais ne charge qu'à la demande (lazy loading)."""
    def __init__(self, chemin):
        self.chemin = chemin
        self._image = None
    def afficher(self):
        if self._image is None:
            self._image = ImageReelle(self.chemin)  # chargement différé
        self._image.afficher()

img = ProxyImage("photo.png")  # rien n'est chargé
img.afficher()                 # chargement + affichage
img.afficher()                 # affichage seulement
```

**Pièges et conseils** : Proxy et Decorator ont la **même structure** ; la différence est d'intention — le Proxy **contrôle l'accès**, le Decorator **ajoute des responsabilités**. En Python, `functools.lru_cache` est un proxy de mise en cache ; les `__getattr__` sont des proxys dynamiques ; les ORMs utilisent des proxys pour le lazy loading des relations.

# Patterns de comportement

## Chain of Responsibility

**Intention** : faire circuler une requête le long d'une **chaîne de gestionnaires** — chacun la traite ou la passe au suivant.

**Quand l'utiliser** : middleware (web), validation en cascade, support à plusieurs niveaux, traitement d'événements.

```python
from dataclasses import dataclass

@dataclass
class Requete:
    gravite: int  # 1 = mineure, 2 = majeure, 3 = critique

class Gestionnaire(ABC):
    def __init__(self):
        self._suivant = None
    def definir_suivant(self, suivant):
        self._suivant = suivant
        return suivant  # chaînage fluide
    @abstractmethod
    def traiter(self, requete): ...

class SupportNiveau1(Gestionnaire):
    def traiter(self, requete):
        if requete.gravite <= 1:
            return "Résolu par le niveau 1"
        return self._suivant.traiter(requete)

class SupportNiveau2(Gestionnaire):
    def traiter(self, requete):
        if requete.gravite <= 2:
            return "Résolu par le niveau 2"
        return self._suivant.traiter(requete)

class SupportEscalade(Gestionnaire):
    def traiter(self, requete):
        return "Escaladé à l'équipe produit"

chaine = SupportNiveau1()
chaine.definir_suivant(SupportNiveau2()).definir_suivant(SupportEscalade())
print(chaine.traiter(Requete(gravite=2)))  # Résolu par le niveau 2
```

**Pièges et conseils** : garantir qu'un maillon traite **toujours** la requête en fin de chaîne (sinon requête perdue silencieusement). Les middlewares Django/Flask et les pipelines de validation sont des chaînes. Variante : la chaîne peut **interrompre** la propagation (comme `event.stopPropagation()`).

## Command

**Intention** : **encapsuler une requête en objet** — permettre de la paramétrer, la journaliser, l'annuler (undo), la mettre en file.

**Quand l'utiliser** : undo/redo, files de tâches, macros, audit.

```python
class Commande(ABC):
    @abstractmethod
    def executer(self): ...
    @abstractmethod
    def annuler(self): ...

class Deposer(Commande):
    def __init__(self, compte, montant):
        self.compte, self.montant = compte, montant
    def executer(self):
        self.compte.solde += self.montant
    def annuler(self):
        self.compte.solde -= self.montant

class Historique:
    def __init__(self):
        self._pile = []
    def pousser(self, commande):
        commande.executer()
        self._pile.append(commande)
    def annuler_derniere(self):
        if self._pile:
            self._pile.pop().annuler()

compte = Compte(solde=100)
historique = Historique()
historique.pousser(Deposer(compte, 50))   # solde : 150
historique.annuler_derniere()              # solde : 100
```

**Pièges et conseils** : l'undo est la valeur ajoutée majeure — il exige que chaque commande sache s'inverser (ou qu'on archive un **Memento** avant exécution, cf. §6.6). Les files de tâches (Celery), les transactions et les systèmes d'audit reposent sur ce pattern.

## Interpreter

**Intention** : définir une **grammaire** et un interpréteur pour ce langage.

**Quand l'utiliser** : expressions régulières, SQL, formats de configuration, DSL. En pratique, on utilise presque toujours des bibliothèques (`re`, `sqlite3`, `pyparsing`, `lark`) plutôt que d'implémenter le pattern — retenez surtout l'idée : représenter des règles en arbre d'objets évaluables récursivement. Exemple minimal d'arbre d'expression :

```python
class Expression(ABC):
    @abstractmethod
    def evaluer(self, contexte): ...

class Nombre(Expression):
    def __init__(self, valeur): self.valeur = valeur
    def evaluer(self, contexte): return self.valeur

class Addition(Expression):
    def __init__(self, gauche, droite): self.g, self.d = gauche, droite
    def evaluer(self, contexte): return self.g.evaluer(contexte) + self.d.evaluer(contexte)

class Variable(Expression):
    def __init__(self, nom): self.nom = nom
    def evaluer(self, contexte): return contexte[self.nom]

expr = Addition(Nombre(10), Variable("x"))
print(expr.evaluer({"x": 5}))  # 15
```

## Iterator

**Intention** : parcourir une collection **sans exposer sa structure interne**.

En Python, le pattern est **natif** : le protocole d'itération (`__iter__` / `__next__`) et le mot-clé `for` l'incarnent. On n'écrit presque jamais d'itérateur à la main — un **générateur** (`yield`) le remplace :

```python
class ArbreBinaire:
    def __init__(self, valeur):
        self.valeur = valeur
        self.gauche = self.droite = None

    def __iter__(self):  # parcours infixe sans exposer les nœuds
        if self.gauche:
            yield from self.gauche
        yield self.valeur
        if self.droite:
            yield from self.droite

racine = ArbreBinaire(2)
racine.gauche = ArbreBinaire(1)
racine.droite = ArbreBinaire(3)
print(list(racine))  # [1, 2, 3] — le client ignore tout de la structure
```

**Conseil** : savoir que `iter()` / `next()` existent, que les générateurs sont des itérateurs « paresseux » (économie mémoire sur les grands volumes), et que `zip`, `enumerate`, `itertools` sont des itérateurs composables.

## Mediator

**Intention** : réduire les dépendances directes entre objets en **centralisant leurs communications** dans un médiateur (les objets ne se connaissent plus entre eux).

**Quand l'utiliser** : dialogues GUI (les champs interagissent), systèmes de chat, orchestration de composants.

```python
class Mediateur(ABC):
    @abstractmethod
    def notifier(self, expediteur, evenement): ...

class ChatSalle(Mediateur):
    def __init__(self):
        self.utilisateurs = []
    def inscrire(self, u):
        self.utilisateurs.append(u)
    def notifier(self, expediteur, message):
        for u in self.utilisateurs:
            if u is not expediteur:
                u.recevoir(f"{expediteur.nom} : {message}")

class Utilisateur:
    def __init__(self, nom, mediateur):
        self.nom = nom
        self.mediateur = mediateur  # ne connaît PAS les autres utilisateurs
        mediateur.inscrire(self)
    def envoyer(self, message):
        self.mediateur.notifier(self, message)
    def recevoir(self, message):
        print(message)

salle = ChatSalle()
alice = Utilisateur("Alice", salle)
bob = Utilisateur("Bob", salle)
alice.envoyer("Bonjour !")  # Bob : Bonjour !
```

**Pièges et conseils** : le médiateur peut devenir une classe Dieu s'il absorbe trop de logique. Combiné à Observer : le Mediator coordonne, l'Observer diffuse.

## Memento

**Intention** : **sauvegarder et restaurer** l'état d'un objet **sans violer son encapsulation**.

**Quand l'utiliser** : undo/redo, snapshots, points de restauration, sauvegardes de partie.

```python
from dataclasses import dataclass

@dataclass(frozen=True)  # immuable : le memento n'est jamais modifié
class Instantane:
    texte: str

class Editeur:  # l'Originator
    def __init__(self):
        self.texte = ""
    def ecrire(self, s):
        self.texte += s
    def sauvegarder(self) -> Instantane:
        return Instantane(self.texte)   # l'état est capturé SANS exposer les attributs
    def restaurer(self, m: Instantane):
        self.texte = m.texte

class Historique:  # le Caretaker : stocke, sans jamais lire le contenu
    def __init__(self):
        self._pile = []
    def pousser(self, m): self._pile.append(m)
    def depiler(self): return self._pile.pop()

editeur = Editeur()
historique = Historique()
editeur.ecrire("Bonjour ")
historique.pousser(editeur.sauvegarder())
editeur.ecrire("le monde")
editeur.restaurer(historique.depiler())
print(editeur.texte)  # Bonjour
```

**Pièges et conseils** : le Caretaker ne doit **jamais** inspecter le memento (l'encapsulation est le cœur du pattern). Pour les gros états, attention à la mémoire — archiver sur disque ou limiter la profondeur de la pile.

## Observer

**Intention** : définir une relation **un-à-plusieurs** : quand un objet change d'état, **tous ses abonnés sont notifiés** automatiquement.

```mermaid
classDiagram
  class ModeleStock {
    -prix : int
    +changer_prix(nouveau)
  }
  class Sujet {
    -observateurs : list
    +abonner(obs)
    +desabonner(obs)
    +notifier(donnees)
  }
  class Observateur {
    <<interface>>
    +mettre_a_jour(donnees)
  }
  class AffichageUI {
    +mettre_a_jour(donnees)
  }
  class Journal {
    +mettre_a_jour(donnees)
  }
  class Alerte {
    +mettre_a_jour(donnees)
  }
  ModeleStock *-- "1" Sujet : sujet
  Sujet o-- "0..*" Observateur : notifie
  Observateur <|.. AffichageUI
  Observateur <|.. Journal
  Observateur <|.. Alerte
```

**Quand l'utiliser** : événements d'UI, notifications, pub/sub, synchronisation de vues et de modèles (MVC), webhooks.

```python
class Sujet:
    def __init__(self):
        self._observateurs = []
    def abonner(self, obs):
        self._observateurs.append(obs)
    def desabonner(self, obs):
        self._observateurs.remove(obs)
    def notifier(self, donnees):
        for obs in self._observateurs:
            obs(donnees)  # les observateurs peuvent être de simples fonctions

class ModeleStock:
    def __init__(self):
        self.sujet = Sujet()
        self.prix = 100
    def changer_prix(self, nouveau):
        self.prix = nouveau
        self.sujet.notifier(nouveau)

# Trois réactions indépendantes, sans modifier le modèle :
modele = ModeleStock()
modele.sujet.abonner(lambda p: print(f"[UI] prix affiché : {p}"))
modele.sujet.abonner(lambda p: print(f"[JOURNAL] prix enregistré : {p}"))
modele.sujet.abonner(lambda p: print("[ALERTE] seuil dépassé !") if p > 150 else None)

modele.changer_prix(160)
# [UI] prix affiché : 160
# [JOURNAL] prix enregistré : 160
# [ALERTE] seuil dépassé !
```

**Pièges et conseils** :

- **Fuites mémoire (lapsed listener)** : un observateur oublié dans la liste garde une référence à l'objet — prévoir le `desabonner`.
- **Ordre de notification** : ne dépendez jamais de l'ordre des abonnés.
- **Réentrance** : un observateur qui modifie le sujet pendant la notification crée des boucles — figez un instantané de la liste ou mettez la notification en file.
- En Python, les **signals Django**, les événements `asyncio` et les bibliothèques `RxPY` (reactive) sont des Observers industrialisés.

## State

**Intention** : faire varier le comportement d'un objet **selon son état interne** — remplacer les monceaux de `if état == ...` par des classes d'état.

**Quand l'utiliser** : machines à états — commande (panier → payée → expédiée), lecteur audio, workflows.

```python
class EtatCommande(ABC):
    @abstractmethod
    def payer(self, commande): ...
    @abstractmethod
    def annuler(self, commande): ...

class EnAttente(EtatCommande):
    def payer(self, commande):
        commande.etat = Payee()
        print("Paiement accepté")
    def annuler(self, commande):
        commande.etat = Annulee()
        print("Commande annulée")

class Payee(EtatCommande):
    def payer(self, commande):
        print("Déjà payée")          # transition interdite
    def annuler(self, commande):
        commande.etat = Remboursee()
        print("Remboursement lancé")

class Annulee(EtatCommande):
    def payer(self, commande): print("Impossible : annulée")
    def annuler(self, commande): print("Déjà annulée")

class Remboursee(EtatCommande):
    def payer(self, commande): print("Impossible : remboursée")
    def annuler(self, commande): print("Déjà remboursée")

class Commande:
    def __init__(self):
        self.etat = EnAttente()  # l'état EST un objet délégué
    def payer(self): self.etat.payer(self)
    def annuler(self): self.etat.annuler(self)

c = Commande()
c.payer()     # Paiement accepté
c.payer()     # Déjà payée
c.annuler()   # Remboursement lancé
```

**Pièges et conseils** : State et Strategy ont la **même structure** (une interface, des implémentations, une délégation) ; la différence est que les états **se remplacent mutuellement** (le State connaît ses transitions) alors que les stratégies sont indépendantes. Documentez les **transitions autorisées** dans un tableau — c'est votre spécification de test.

## Strategy

**Intention** : définir une **famille d'algorithmes**, encapsuler chacun, et les rendre **interchangeables** à l'exécution.

```mermaid
classDiagram
  class Panier {
    -strategie : StrategiePaiement
    +changer_strategie(strategie)
    +payer()
  }
  class StrategiePaiement {
    <<abstract>>
    +payer(montant)*
  }
  class PaiementCarte {
    -numero
    +payer(montant)
  }
  class PaiementPaypal {
    -email
    +payer(montant)
  }
  Panier o-- "1" StrategiePaiement : délègue à
  StrategiePaiement <|-- PaiementCarte
  StrategiePaiement <|-- PaiementPaypal
```

**Quand l'utiliser** : algorithmes de tri/prix/route interchangeables, modes de paiement, politiques de compression, stratégies de test.

```python
class StrategiePaiement(ABC):
    @abstractmethod
    def payer(self, montant): ...

class PaiementCarte(StrategiePaiement):
    def __init__(self, numero): self.numero = numero
    def payer(self, montant):
        print(f"Paiement de {montant}€ par carte {self.numero[-4:]}")

class PaiementPaypal(StrategiePaiement):
    def __init__(self, email): self.email = email
    def payer(self, montant):
        print(f"Paiement de {montant}€ via PayPal ({self.email})")

class Panier:
    def __init__(self, strategie: StrategiePaiement):
        self.strategie = strategie
        self.articles = []
    def changer_strategie(self, strategie):
        self.strategie = strategie   # interchangeable à l'exécution
    def payer(self):
        total = sum(a.prix for a in self.articles)
        self.strategie.payer(total)

panier = Panier(PaiementCarte("1234567812345678"))
panier.changer_strategie(PaiementPaypal("alice@mail.com"))
panier.payer()  # Paiement de ...€ via PayPal (alice@mail.com)
```

**Pièges et conseils** : c'est le pattern le plus utile au quotidien — il matérialise le **principe OCP** (ajouter un moyen de paiement = ajouter une classe, zéro modification du `Panier`) et le **DIP**. En Python, une fonction passée en paramètre est souvent une stratégie suffisante (cf. section 7) ; la classe devient nécessaire quand la stratégie a un état ou plusieurs méthodes.

## Template Method

**Intention** : définir le **squelette d'un algorithme** dans une classe mère, en laissant les sous-classes redéfinir certaines étapes — sans changer la structure.

**Quand l'utiliser** : pipelines à étapes fixes, génération de rapports, frameworks (le framework appelle *votre* code — Hollywood : « ne nous appelez pas, nous vous appellerons »).

```python
class TraitementDonnees(ABC):
    def executer(self):          # TEMPLATE METHOD : le squelette est fixé
        donnees = self.charger()
        transformees = self.transformer(donnees)
        self.sauvegarder(transformees)

    @abstractmethod
    def charger(self): ...       # étape obligatoire

    @abstractmethod
    def transformer(self, donnees): ...

    def sauvegarder(self, donnees):   # "hook" : comportement par défaut
        print("Sauvegarde par défaut en base")

class TraitementCSV(TraitementDonnees):
    def charger(self):
        return lire_fichier_csv()
    def transformer(self, donnees):
        return [l for l in donnees if l.valide]

class TraitementAPI(TraitementDonnees):
    def charger(self):
        return appeler_api()
    def transformer(self, donnees):
        return normaliser(donnees)
    def sauvegarder(self, donnees):   # on remplace le hook
        poster_webhook(donnees)
```

**Pièges et conseils** : Template Method = **héritage** (le comportement se spécialise à la compilation de la classe) ; Strategy = **composition** (l'algorithme change à l'exécution). Préférez Strategy quand la variation doit être dynamique — « favoriser la composition plutôt que l'héritage » (bonne pratique n°3 de votre cours POO).

## Visitor

**Intention** : **ajouter des opérations** à une hiérarchie de classes **sans les modifier** — l'opération est externalisée dans un visiteur.

**Quand l'utiliser** : hiérarchie **stable** (les types ne changent pas) mais opérations **évolutives** : calcul de coûts, export, compilation, pretty-printing d'un AST.

```python
class Element(ABC):
    @abstractmethod
    def accepter(self, visiteur): ...

class Entreprise(Element):
    def __init__(self, nom, effectif):
        self.nom, self.effectif = nom, effectif
    def accepter(self, visiteur):
        return visiteur.visiter_entreprise(self)

class Particulier(Element):
    def __init__(self, nom, age):
        self.nom, self.age = nom, age
    def accepter(self, visiteur):
        return visiteur.visiter_particulier(self)

class VisiteurFacture:   # NOUVELLE opération, zéro modification des classes
    def visiter_entreprise(self, e):
        return f"{e.nom} : forfait 100€ + {e.effectif} €/salarié"
    def visiter_particulier(self, p):
        return f"{p.nom} : {20 + p.age // 10} €"

class VisiteurStatistiques:
    def visiter_entreprise(self, e): self.total_salaries += e.effectif
    def visiter_particulier(self, p): self.total_particuliers += 1

elements = [Entreprise("ACME", 50), Particulier("Bob", 34)]
for el in elements:
    print(el.accepter(VisiteurFacture()))
```

**Pièges et conseils** : le **double dispatch** (`el.accepter(visiteur)` qui appelle `visiteur.visiter_X(self)`) est le mécanisme qui sélectionne la bonne méthode selon **deux** types. Le coût : ajouter un nouveau *type* d'élément impose de modifier tous les visiteurs (viol du OCP sur cet axe). Règle de choix : Visitor si les **opérations** évoluent, hiérarchie polymorphe classique si les **types** évoluent. En Python, `ast.NodeVisitor` de la stdlib en est l'exemple canonique.

# Patterns en Python idiomatique : ce que le langage remplace

Le GoF a écrit pour C++ (pas de fonctions de première classe, pas de modules). **Python remplace nativement plusieurs patterns** — les connaître évite du code verbeux et « javaïsé » :

| Pattern GoF | Équivalent Python idiomatique |
|---|---|
| Singleton | Le **module** (importé une seule fois) ; ou un dict/dotdict de config. Le Singleton de classe reste utile pour l'état mutable global contrôlé. |
| Factory Method (simple) | Une **fonction** qui choisit la classe : `def creer_exportateur(fmt): return {"pdf": ExportateurPDF, ...}[fmt]()` |
| Abstract Factory | Un **dict de fabriques** ou `importlib` pour charger dynamiquement |
| Builder | Les **paramètres nommés** + dataclasses ; `@dataclass` pour les objets de données |
| Decorator | Les **décorateurs de fonction** (`@decorateur`) — le langage a un sucre syntaxique dédié |
| Strategy | Les **fonctions de première classe** : `sorted(liste, key=ma_fonction)` est du Strategy |
| Command | Les **fermetures** et `functools.partial` pour les commandes simples |
| Iterator | Le **protocole d'itération** natif, les **générateurs** (`yield`) |
| Observer | Les **callbacks**, `asyncio`, les signals Django |
| Proxy | `functools.lru_cache`, `__getattr__`, `property` (proxy de validation) |
| Template Method | Souvent mieux servi par des **fonctions d'ordre supérieur** (passer les étapes en paramètres) |

```python
# Factory "javaïse" (valide, mais verbeux) :
class FabriqueExporteurs:
    @staticmethod
    def creer(fmt): return {"pdf": ExportateurPDF, "html": ExportateurHTML}[fmt]()

# Python idiomatique :
EXPORTATEURS = {"pdf": ExportateurPDF, "html": ExportateurHTML}
exportateur = EXPORTATEURS[fmt]()
```

> **Conseil expert** : en Python, remplacez un pattern par une construction du langage **quand c'est possible**, mais gardez le pattern quand il apporte de la **structure** (comportement + état + polymorphisme). La connaissance du GoF reste indispensable pour *lire* les frameworks et *concevoir* les architectures.

# Anti-patterns : les pièges de l'expert

Connaître les patterns sans savoir quand s'en **abstenir** est plus dangereux que de ne pas les connaître.

| Anti-pattern | Symptôme | Remède |
|---|---|---|
| **Golden Hammer** | Un pattern unique appliqué partout | Choisir le pattern selon le problème, pas l'habitude |
| **Pattern fever / over-engineering** | Abstract Factory pour créer 2 objets simples | YAGNI : « You Aren't Gonna Need It » — le pattern se rajoute au besoin |
| **Singleton everywhere** | État global, tests interdépendants | Injection de dépendance (cf. cours POO §12) |
| **God object / God facade** | Une classe qui sait tout, fait tout | SRP : découper (cours POO §15) |
| **Anemic Domain Model** | Des classes « sacs de données » + une classe service qui contient toute la logique | Ramener le comportement dans le domaine (DDD, §9) |
| **Spaghetti / lasagna héritage** | Hiérarchies à 5 niveaux | Composition, Bridge, Strategy |
| **Interface pollution** | Une interface par classe « au cas où » | ISP : des abstractions qui servent |
| **Copy-paste avec variantes** | 5 méthodes qui diffèrent d'une ligne | Template Method ou Strategy |
| **Flag arguments** | `traiter(x, mode="rapide")` qui branche partout | Strategy : deux classes distinctes |

> **Heuristique de décision** : n'introduisez un pattern que si vous pouvez nommer **le principe SOLID violé** ou **le changement futur** qu'il anticipe. Un pattern introduit « au cas où » est une dette, pas un investissement.

# Niveau expert : au-delà du GoF

## Patterns d'architecture (Fowler, *Patterns of Enterprise Application Architecture*)

Les patterns GoF s'appliquent **à l'intérieur d'une application**. Les patterns d'architecture (Martin Fowler) organisent **l'application entière** :

| Pattern | Intention | Exemple |
|---|---|---|
| **Layered Architecture** | Séparer présentation / logique / données | Architecture 3-tiers classique |
| **MVC / MVP / MVVM** | Séparer modèle, vue et contrôle/présentation | Django (MVC adapté : MTV), React+Redux (flux) |
| **Repository** | Abstraire la persistance derrière une interface « collection » | `UtilisateurRepository.find_by_email()` — le code métier ignore SQL et ORM |
| **Unit of Work** | Coordonner un ensemble de changements en une transaction | Le `session` de SQLAlchemy, `transaction.atomic()` de Django |
| **Service Layer** | Définir les opérations applicatives, orchestrer le domaine | Une classe `ServiceInscription` qui orchestre validation + persistance + notification |
| **DTO** | Objet de transfert entre couches, sans comportement | Les schémas Pydantic de FastAPI |

```python
# Repository + Dependency Inversion : le domaine ignore la base de données
class UtilisateurRepository(ABC):
    @abstractmethod
    def par_email(self, email): ...
    @abstractmethod
    def ajouter(self, utilisateur): ...

class ServiceInscription:                       # Service Layer
    def __init__(self, repo: UtilisateurRepository, notificateur):
        self.repo, self.notificateur = repo, notificateur
    def inscrire(self, email, nom):
        if self.repo.par_email(email):
            raise EmailDejaUtilise(email)
        u = Utilisateur.creer(email, nom)       # le domaine se protège lui-même
        self.repo.ajouter(u)
        self.notificateur(u)
        return u

# En production : SqlAlchemyUtilisateurRepository
# En tests :     InMemoryUtilisateurRepository
```

## Domain-Driven Design (Evans) — les patterns stratégiques

Eric Evans (*Domain-Driven Design*, 2003) systematise la conception pilotée par le domaine :

- **Ubiquitous Language** : le code parle le vocabulaire du métier — `Mouvement`, `Decouvert` plutôt que `Transaction2`.
- **Bounded Contexts** : découper le système en contextes où un même terme a une définition stable (« Client » en vente ≠ « Client » en facturation) ; les patterns GoF structurent *à l'intérieur*, les bounded contexts structurent *entre* eux.
- **Aggregates** : clusters d'objets cohérents avec une racine unique contrôlant les invariants (le pattern **Composite** + les règles du §7 de votre cours d'analyse).
- **Anemic Domain Model, revisité** : l'anti-pattern §8 disparaît quand les invariants vivent dans l'agrégat (`Compte.debiter()` refuse le découvert, plutôt qu'un service externe qui modifie `compte.solde`).

Le chapitre [Conception logicielle (DDD)](../conception-logicielle/ddd-langage-et-contextes.md) reprend ces notions pas à pas : [langage omniprésent et contextes délimités](../conception-logicielle/ddd-langage-et-contextes.md), [entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md), [tests d'abord](../conception-logicielle/tests-d-abord.md) et [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md).

## Patterns de concurrence (schémas complémentaires)

- **Producer/Consumer** avec `queue.Queue` : découpler producteurs et consommateurs (Observer + Command mis en file).
- **Thread Pool / Worker Pool** : réutiliser des workers au lieu de créer des threads (Flyweight appliqué aux exécutions).
- **Readers-Writer Lock** : partager la lecture, sérialiser l'écriture.
- En Python, retenez le **GIL** : la vraie concurrence CPU passe par `multiprocessing` ou les workers, la concurrence I/O par `asyncio` — le pattern **Reactor** (boucle d'événements) que `asyncio` implémente.

## Les patterns dans les frameworks modernes (lecture experte)

| Framework / outil | Patterns que vous y verrez |
|---|---|
| Django | Observer (signals), Template Method (class-based views), Facade (ORM), Registry (apps) |
| SQLAlchemy | Unit of Work (session), Identity Map, Repository |
| FastAPI | Decorator (routes), Factory (app), DTO (Pydantic), DI (`Depends`) |
| React/Redux | Observer (subscribe), Command (dispatch d'actions), State (machines à états, XState) |
| pytest | Fixture (builder), Chain of Responsibility (hooks/plugins) |
| asyncio | Reactor, Producer/Consumer, Proxy (futures) |

# Choisir le bon pattern : arbres de décision

**« Je dois créer un objet… »**

- Le type dépend du contexte → **Factory Method**
- Une famille d'objets cohérents → **Abstract Factory**
- Beaucoup de paramètres optionnels, construction pas à pas → **Builder**
- L'instanciation est coûteuse, je clone → **Prototype**
- Une seule instance garantie → **Singleton** (avec prudence, §8)

**« Je dois relier des objets… »**

- Une interface incompatible → **Adapter**
- Simplifier un sous-système → **Facade**
- Ajouter des options dynamiques → **Decorator**
- Arbre hiérarchique uniforme → **Composite**
- Contrôler l'accès (lazy, droits, cache) → **Proxy**
- Deux axes qui varient → **Bridge**

**« Un objet doit réagir… »**

- À un changement d'état d'un autre → **Observer**
- Selon son propre état → **State**
- À une requête qui traverse des filtres → **Chain of Responsibility**
- À une action annulable/journalisable → **Command**

**« Un algorithme varie… »**

- Au moment de l'exécution → **Strategy**
- Selon les sous-classes, squelette fixe → **Template Method**
- Des opérations sur une hiérarchie stable → **Visitor**
- Le parcours d'une structure cachée → **Iterator**

# Exercices corrigés

## Exercice 1 — Débutant : reconnaître les patterns

**Énoncé.** Pour chaque situation, nommez le pattern adapté et justifiez en une phrase :
a) Une application doit afficher les mêmes données dans un tableau ET un graphique, qui se mettent à jour ensemble.
b) Une classe de connexion a trop de paramètres optionnels (hôte, port, timeout, SSL, retries…).
c) Le code métier doit exporter en PDF, Excel ou HTML sans dépendre des classes concrètes d'export.
d) Une bibliothèque météo a une interface en anglais que votre code français ne peut pas utiliser telle quelle.

**Compétences visées.** Associer une situation concrète à l'intention d'un pattern (sections 4, 5, 6).

**Solution.**
a) **Observer** : le modèle notifie toutes les vues abonnées.
b) **Builder** : construction pas à pas d'un objet à multiples paramètres optionnels.
c) **Factory Method** (ou Abstract Factory si les exports forment des familles) : le client dépend de l'interface `Exportateur`, les fabriques décident de la classe.
d) **Adapter** : traduire l'interface tierce vers l'interface attendue par le code client.

## Exercice 2 — Intermédiaire : refactoring vers Strategy

**Énoncé.** Cette classe fonctionne mais viole deux principes SOLID. Lesquels ? Refactorez-la avec le pattern adapté.

```python
class CalculateurRemise:
    def calculer(self, montant, type_client):
        if type_client == "premium":
            return montant * 0.8
        elif type_client == "etudiant":
            return montant * 0.9
        elif type_client == "entreprise":
            return montant * 0.75
        return montant
```

**Compétences visées.** Identifier les violations (OCP, SRP) et appliquer Strategy (§6.9).

**Solution.** Violations : **OCP** (chaque nouveau type client = modifier la méthode) et **SRP** (la classe connaît tous les tarifs). Refactoring :

```python
class StrategieRemise(ABC):
    @abstractmethod
    def appliquer(self, montant): ...

class RemisePremium(StrategieRemise):
    def appliquer(self, montant): return montant * 0.8

class RemiseEtudiant(StrategieRemise):
    def appliquer(self, montant): return montant * 0.9

class RemiseEntreprise(StrategieRemise):
    def appliquer(self, montant): return montant * 0.75

class SansRemise(StrategieRemise):   # l'ancien "return montant" devient une classe explicite
    def appliquer(self, montant): return montant

class CalculateurRemise:
    def __init__(self, strategie: StrategieRemise):
        self.strategie = strategie
    def calculer(self, montant):
        return self.strategie.appliquer(montant)
```

Ajouter « senior » = écrire une classe, sans toucher à l'existant. Bonus : les stratégies deviennent **testables isolément**.

## Exercice 3 — Expert : Command + Memento (undo complet)

**Énoncé.** Concevez un éditeur de texte avec **undo/redo illimité**. Spécifiez les rôles (Command, Memento, Caretaker), écrivez le squelette, et traitez le cas des commandes *non réversibles* (coller depuis une ressource externe).

**Compétences visées.** Combiner deux patterns (§6.2, §6.6) ; distinguer leurs rôles ; gérer l'irréversibilité.

**Solution.**

- **Command** : chaque édition (`Ecrire`, `Effacer`, `Coller`) est un objet avec `executer()` et `annuler()`.
- **Memento** : pour les commandes non réversibles, la commande archive l'état du document **avant** exécution (Memento), au lieu de savoir s'inverser.
- **Caretaker** : deux piles (undo / redo).

```python
@dataclass(frozen=True)
class Instantane:
    texte: str

class Commande(ABC):
    @abstractmethod
    def executer(self, doc): ...
    @abstractmethod
    def annuler(self, doc): ...

class Ecrire(Commande):  # réversible par calcul inverse
    def __init__(self, s): self.s = s
    def executer(self, doc): doc.texte += self.s
    def annuler(self, doc): doc.texte = doc.texte[:-len(self.s)]

class Coller(Commande):  # NON réversible → utilise un Memento
    def executer(self, doc):
        self._avant = Instantane(doc.texte)      # snapshot AVANT
        doc.texte += lire_presse_papiers()
    def annuler(self, doc):
        doc.texte = self._avant.texte             # restauration par Memento

class Editeur:  # Originator
    def __init__(self): self.texte = ""
    def instantane(self): return Instantane(self.texte)
    def restaurer(self, m): self.texte = m.texte

class Historique:  # Caretaker : deux piles
    def __init__(self):
        self._undo, self._redo = [], []
    def pousser(self, cmd, doc):
        cmd.executer(doc)
        self._undo.append(cmd)
        self._redo.clear()      # une nouvelle édition invalide le redo
    def annuler(self, doc):
        if self._undo:
            cmd = self._undo.pop()
            cmd.annuler(doc)
            self._redo.append(cmd)
    def retablir(self, doc):
        if self._redo:
            cmd = self._redo.pop()
            cmd.executer(doc)
            self._undo.append(cmd)
```

**Points expert** : `self._redo.clear()` à chaque nouvelle commande (comportement standard des éditeurs) ; le Caretaker ne lit jamais les Mementos ; la règle de choix réversible/irréversible est portée **par chaque commande**.

## Exercice 4 — Expert : concevoir une architecture avec Repository + Unit of Work

**Énoncé.** Pour un service de commande en ligne, concevez (en pseudo-code Python structuré) l'architecture de `ServiceCommande.passer(commande)` qui doit : valider le stock, débiter le compte client, enregistrer la commande — **le tout de manière atomique** — en respectant : DIP, testabilité sans base de données, et logique métier dans le domaine (pas de modèle anémique).

**Compétences visées.** Combiner Repository + Unit of Work + Service Layer + domaine riche (§9.1, §9.2, §8) ; garantir l'atomicité (cf. RG-04 du cours d'analyse du besoin).

**Solution.**

```python
# --- Domaine (logique métier, zéro dépendance technique) ---
class Commande:                       # Aggregate root, modèle riche
    def __init__(self, lignes, client):
        self.lignes, self.client = lignes, client
        self.statut = "brouillon"
    def valider(self, stock_disponible: dict):
        for l in self.lignes:          # l'invariant vit dans le domaine
            if stock_disponible[l.article] < l.qte:
                raise StockInsuffisant(l.article)

# --- Ports (abstractions : DIP) ---
class CommandeRepository(ABC):
    @abstractmethod
    def ajouter(self, commande): ...

class UniteDeTravail(ABC):            # Unit of Work : frontière transactionnelle
    @abstractmethod
    def __enter__(self): ...
    @abstractmethod
    def __exit__(self, *exc): ...     # commit si pas d'exception, rollback sinon
    @property
    @abstractmethod
    def commandes(self) -> CommandeRepository: ...

# --- Service applicatif (orchestration, zéro logique métier) ---
class ServiceCommande:
    def __init__(self, fabrique_uow, stock_service):
        self._fabrique_uow = fabrique_uow
        self._stock = stock_service
    def passer(self, commande: Commande):
        commande.valider(self._stock.disponible(commande))  # validation métier
        with self._fabrique_uow() as uow:                   # atomicité
            uow.commandes.ajouter(commande)
            self._stock.reserver(commande)
        commande.statut = "validée"
        return commande

# --- Adaptateurs (implémentations) ---
class SqlUow(UniteDeTravail): ...          # production : vraie transaction SQL
class EnMemoireUow(UniteDeTravail): ...    # tests : dictionnaire en mémoire
```

**Points expert** : l'atomicité est portée par le **context manager** (`__exit__` commit/rollback) — un seul point de contrôle ; le service ne connaît ni SQL ni ORM (DIP) ; les tests injectent `EnMemoireUow` sans base de données (testabilité) ; les invariants sont dans `Commande.valider()` (domaine riche). C'est exactement l'architecture « ports & adapters » ([hexagonale](../conception-logicielle/architecture-hexagonale.md)) appliquée aux patterns de Fowler.

# Antisèche

| Besoin | Pattern | Famille |
|---|---|---|
| Une seule instance | Singleton | Création |
| Créer selon le contexte | Factory Method | Création |
| Familles d'objets cohérents | Abstract Factory | Création |
| Objet complexe pas à pas | Builder | Création |
| Cloner au lieu de créer | Prototype | Création |
| Brancher une interface incompatible | Adapter | Structure |
| Simplifier un sous-système | Facade | Structure |
| Ajouter des options dynamiquement | Decorator | Structure |
| Traiter un arbre uniformément | Composite | Structure |
| Contrôler l'accès (lazy/cache/droits) | Proxy | Structure |
| Découpler deux axes de variation | Bridge | Structure |
| Partager l'état commun (mémoire) | Flyweight | Structure |
| Notifier des abonnés | Observer | Comportement |
| Algorithme interchangeable | Strategy | Comportement |
| Undo / file de tâches / audit | Command (+ Memento) | Comportement |
| Comportement selon l'état | State | Comportement |
| Requête à travers des filtres | Chain of Responsibility | Comportement |
| Squelette d'algorithme | Template Method | Comportement |
| Opérations sur hiérarchie stable | Visitor | Comportement |
| Sauvegarder/restaurer un état | Memento | Comportement |
| Parcourir sans exposer la structure | Iterator (natif en Python) | Comportement |
| Centraliser les échanges | Mediator | Comportement |
| Interpréter une grammaire | Interpreter | Comportement |

**Principes associés :** chaque pattern sert un principe SOLID — vérifiez-le avant de l'introduire (section 8).

# Ressources

## Livres fondateurs

- **Gamma, Helm, Johnson, Vlissides** — *Design Patterns: Elements of Reusable Object-Oriented Software* (GoF, 1994) — la référence des 23 patterns
- **Eric Freeman & Elisabeth Robson** — *Head First Design Patterns* (O'Reilly) — l'approche pédagogique
- **Robert C. Martin** — *Agile Software Development: Principles, Patterns, and Practices* — SOLID
- **Martin Fowler** — *Patterns of Enterprise Application Architecture* (2002) — Repository, Unit of Work, MVC…
- **Eric Evans** — *Domain-Driven Design* (2003) — agrégats, bounded contexts
- **Refactoring.Guru** — <https://refactoring.guru/design-patterns> — catalogue moderne, illustré, exemples Python

## Documentation et pratiques Python

- [Documentation officielle Python — classes](https://docs.python.org/fr/3/tutorial/classes.html)
- [`functools` — lru_cache, partial, singledispatch](https://docs.python.org/fr/3/library/functools.html)
- [`ast.NodeVisitor` — Visitor dans la stdlib](https://docs.python.org/fr/3/library/ast.html#ast.NodeVisitor)
- [itertools — itérateurs composables](https://docs.python.org/fr/3/library/itertools.html)

## Cours liés

- *La Programmation Orientée Objet en Python* (même dossier) — les patterns reposent sur les concepts POO de ce cours
- *Description textuelle d'un scénario (cas d'utilisation)* (même dossier) — l'analyse du besoin qui précède la conception
