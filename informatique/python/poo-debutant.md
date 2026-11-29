---
titre: La Programmation Orientée Objet en Python
serie: poo
niveau: debutant
tags: [python, poo, classes, héritage, encapsulation]
ordre: 1
resume: Classes, méthodes, encapsulation, héritage, polymorphisme, méthodes magiques, dataclasses, typage et injection de dépendance.
---

# 1. Introduction à la Programmation Orientée Objet (POO)

## 1.1. Qu'est-ce que la POO ?

La programmation orientée objet (POO) est un paradigme de programmation basé sur la conception de logiciels en termes d'objets, qui sont des instances de classes. En Python, la POO permet une approche plus modulaire, réutilisable et facile à maintenir.

L'intérêt de la POO apparaît dès qu'un programme grandit :

- **Regrouper données et comportement** : au lieu de passer dix variables à dix fonctions, on regroupe les données et les fonctions qui les manipulent dans une même entité.
- **Réutiliser le code** : une classe bien conçue peut être héritée, composée, étendue, sans la réécrire.
- **Modéliser le monde réel** : un compte bancaire, un joueur, un fichier… autant de concepts qui se transposent naturellement en classes.
- **Limiter les effets de bord** : l'encapsulation protège l'état interne des objets contre les modifications accidentelles.

Ce cours explore la POO en Python avec des exemples pratiques et les meilleures pratiques.

## 1.2. Le vocabulaire de base

Avant de commencer, fixons le vocabulaire — tout le reste du cours s'appuie dessus :

| Terme | Définition | Exemple |
|---|---|---|
| **Classe** | Le modèle (plan, moule) qui décrit les données et le comportement d'un type d'objet | `class Animal:` |
| **Objet** | Une entité créée à partir d'une classe, avec son propre état | `chat = Animal("Félix", "Chat")` |
| **Instance** | Synonyme d'objet : on dit que `chat` est une *instance* de `Animal` | — |
| **Attribut** | Une variable attachée à une classe ou à une instance | `chat.nom` |
| **Méthode** | Une fonction définie dans une classe, appelée sur un objet | `chat.se_deplacer()` |
| **Constructeur** | La méthode spéciale appelée à la création de l'objet | `__init__` |

> **À retenir** : la classe est le plan, l'objet est la maison construite à partir du plan. On peut construire autant de maisons (objets) qu'on veut à partir du même plan (classe).

## 1.3. Les quatre piliers de la POO

La POO repose sur quatre concepts fondamentaux, chacun couvert par une section de ce cours :

1. **L'encapsulation** (section 4) : regrouper les données et les méthodes dans une classe, et masquer/protéger les données internes.
2. **L'abstraction** (section 7) : exposer une interface simple et masquer les détails d'implémentation.
3. **L'héritage** (section 5) : créer de nouvelles classes à partir de classes existantes.
4. **Le polymorphisme** (section 6) : faire réagir différemment des objets différents à un même appel.

# 2. Premières classes

## 2.1. Définir une classe et créer des objets

Les classes sont des modèles à partir desquels les objets sont créés. Chaque objet est une instance d'une classe.

**Exemple : classe minimale**

``` python
class MaClasse:
    pass

monInstance = MaClasse()
monInstance.attribut1 = "valeur1"
monInstance.attribut2 = 123

print(monInstance.attribut2)  # 123
print(monInstance.__dict__)  # {'attribut1': 'valeur1', 'attribut2': 123}
```

Ici, les attributs sont définis à la volée sur l'objet. Cela fonctionne, mais ce n'est pas la bonne pratique : on préfère définir les attributs dans le constructeur.

## 2.2. Le constructeur `__init__` et le mot-clé `self`

**Exemple : classe avec constructeur**

``` python
class Animal:

    nbAnimal = 0  # attribut de classe (partagé par toutes les instances)

    def __init__(self, nom, espece):
        self.nom = nom       # attributs d'instance
        self.espece = espece
        self.compteAnimal()

    def se_deplacer(self):
        print(f"{self.nom} se déplace.")

    @staticmethod
    def estAnimal():
        print("Est un animal")

    @classmethod
    def compteAnimal(cls):
        cls.nbAnimal += 1
```

``` python
chat = Animal("Félix", "Chat")
chat.se_deplacer()  # Félix se déplace.
chat.estAnimal()    # Est un animal
print(Animal.nbAnimal)  # 1
chat2 = Animal("Gribouille", "Chat")
print(Animal.nbAnimal)  # 2

chat.nouvelAttribut = "je n'aime pas les chiens"  # possible, mais à éviter
print(chat.nouvelAttribut)  # je n'aime pas les chiens
```

Points clés :

- `__init__` : ce qui se passe à l'instanciation de la classe ; cette méthode se nomme le **constructeur**.
- `self` : référence à l'instance en cours. C'est le premier paramètre de toute méthode d'instance — Python le remplit automatiquement : `chat.se_deplacer()` est équivalent à `Animal.se_deplacer(chat)`.

> **Piège classique** : oublier `self` dans la signature d'une méthode d'instance. `def se_deplacer():` lèvera un `TypeError` à l'appel, car Python passe l'instance en premier argument.

## 2.3. Le processus d'instanciation : `__new__` et `__init__`

Lorsque vous créez une instance d'une classe, Python appelle d'abord la méthode `__new__()` pour créer l'objet, puis la méthode `__init__()` pour initialiser les attributs de l'objet. La méthode `__new__()` est une méthode statique de la classe `object`. Elle a la signature suivante :

`object.__new__(cls, *args, **kwargs)`

- Les paramètres \*args et \*\*kwargs doivent correspondre aux paramètres de la méthode `__init__()` de la classe.
    - Plus d'infos sur ces arguments : [args-kwargs-python - GeeksforGeeks](https://www.geeksforgeeks.org/args-kwargs-python/)

``` python
class Person:
    def __init__(self, name):
        self.name = name


person1 = Person('John')
print(person1.__dict__)  # {'name': 'John'}

person2 = object.__new__(Person, 'Marcel')
print(person2.__dict__)  # {}
person2.__init__('Marcel')
print(person2.__dict__)  # {'name': 'Marcel'}
```

On voit que `__new__` crée l'objet vide (dictionnaire d'attributs vide), et que `__init__` le remplit. En pratique, on ne redéfinit `__new__` que dans des cas particuliers (voir le pattern Singleton, section 13).

Pour plus d'informations : [python-`__new__` - Python Tutorial](https://www.pythontutorial.net/python-oop/python-__new__/)

## 2.4. Attributs de classe vs attributs d'instance

C'est une distinction essentielle pour un débutant :

- Un **attribut d'instance** est défini avec `self.attribut = ...` : chaque objet possède sa propre copie.
- Un **attribut de classe** est défini directement dans le corps de la classe : il est **partagé** par toutes les instances.

``` python
class Compteur:
    total = 0            # attribut de classe

    def __init__(self, nom):
        self.nom = nom   # attribut d'instance
        Compteur.total += 1

a = Compteur("a")
b = Compteur("b")
print(a.nom, b.nom)    # a b        (chaque instance a le sien)
print(Compteur.total)  # 2          (partagé par toutes)
print(a.total)         # 2          (accessible via l'instance, mais c'est le même)
```

> **Piège classique** : affecter `self.total = 5` ne modifie pas l'attribut de classe — cela **crée un attribut d'instance du même nom** qui le masque. Pour modifier un attribut de classe, passez par la classe : `Compteur.total = 5`.

> **Piège n°2** : n'utilisez jamais un objet mutable (liste, dict…) comme valeur par défaut d'un attribut de classe partagé si vous ne voulez pas qu'il soit commun à toutes les instances. Préférez l'initialiser dans `__init__` avec `self.ma_liste = []`.

# 3. Les trois types de méthodes

Plus d'infos : [python-cls - Built In](https://builtin.com/software-engineering-perspectives/python-cls)

## 3.1. Méthodes d'instance et `self`

**self** : référence à l'instance actuelle de la classe, utilisée pour accéder aux variables et méthodes appartenant à la classe. Si on instancie la classe, cela correspond à `Instance_de_ma_classe_1.attribut`.

C'est le type de méthode le plus courant : il opère sur les données d'un objet précis.

## 3.2. Méthodes de classe et `cls`

[**\@classmethod**](https://diveintopython.org/fr/learn/classes/class-decorator) : le décorateur de méthode de classe est utilisé pour définir une méthode qui est liée à la classe et non à l'instance de la classe. Il prend un paramètre *cls* au lieu de *self*.

**cls** : mot-clé utilisé pour accéder à une méthode de classe, qui est un modèle de code pour la création d'objets.

``` python
class Animal:
    nbAnimal = 0

    @classmethod
    def compteAnimal(cls):
        cls.nbAnimal += 1

Animal.compteAnimal()   # appelable directement sur la classe
print(Animal.nbAnimal)  # 1
```

## 3.3. Méthodes statiques

[**\@staticmethod**](https://www.pythonpool.com/python-cls-vs-self/) : une méthode statique peut être appelée sans l'objet de la classe. Nous utilisons le décorateur *\@staticmethod* pour déclarer une méthode statique. Cette méthode ne nécessite ni la référence *self* ni la référence *cls* car elle ne dépend d'aucun attribut d'instance ou de classe.

``` python
class MathUtils:
    @staticmethod
    def pi():
        return 3.14

print(MathUtils.pi())  # 3.14
```

## 3.4. Quelle méthode choisir ?

La différence entre les mots-clés **self** et **cls** réside uniquement dans le type de méthode :

- Si la méthode créée est une **méthode d'instance**, le mot réservé **self** doit être utilisé.
- Si la méthode est une **méthode de classe**, le mot-clé **cls** doit être utilisé.
- Si la méthode est une **méthode statique**, aucun de ces mots ne sera utilisé. Les méthodes statiques sont autonomes et n'ont pas accès aux variables d'instance ou de classe, ni aux méthodes d'instance ou de classe.

**Tableau récapitulatif**

| Type | Décorateur | Premier paramètre | Accès à l'instance ? | Accès à la classe ? | Usage typique |
|---|---|---|---|---|---|
| Instance | aucun | `self` | oui | oui (via `self.__class__`) | comportement d'un objet |
| Classe | `@classmethod` | `cls` | non | oui | fabrique, compteur d'instances |
| Statique | `@staticmethod` | aucun | non | non | fonction utilitaire liée à la classe |

En cas de doute : utilisez une méthode d'instance, c'est le cas le plus fréquent.

## 3.5. Constructeurs alternatifs avec `@classmethod`

Les méthodes de classe sont très utilisées comme **fabriques** (factory methods) : elles créent des instances pré-configurées. Voir l'exemple complet dans la section 5.2 (`Oiseau.Pigeon(...)`).

## 3.6. Méthodes de classe vs méthodes d'instance en pratique

- Les méthodes de classe sont appelées sur la classe elle-même plutôt que sur une instance. Elles sont définies avec le décorateur `@classmethod`.

- Les méthodes statiques sont similaires, mais elles ne prennent ni instance ni classe comme argument et sont marquées avec `@staticmethod`.

Pour plus d'infos : [Méthodes de classes et statiques - PythonForge](https://pythonforge.com/methodes-de-classes-et-statiques/)

``` python
class MathUtils:
    @classmethod
    def carre(cls, x):
        return x * x

    @staticmethod
    def pi():
        return 3.14

print(MathUtils.carre(5))  # 25
print(MathUtils.pi())      # 3.14

instance = MathUtils()
print(instance.carre(3))   # 9
print(instance.pi())       # 3.14
```

# 4. Encapsulation

Plus d'infos : [Attributs et méthodes privés - PythonForge](https://pythonforge.com/attributs-et-methodes-prives/)

L'encapsulation est une technique qui restreint l'accès direct à certaines données d'un objet. L'encapsulation est l'un des quatre concepts fondamentaux de la programmation orientée objet, qui sont l'abstraction, l'encapsulation, l'héritage et le polymorphisme. C'est le regroupement de données et de méthodes dans une classe afin de masquer les informations et de restreindre l'accès de l'extérieur. Ce concept permet à une classe de protéger son état interne.

L'encapsulation agit comme une couche de protection qui empêche l'accès aux données encapsulées par un code défini en dehors de la classe dans laquelle elles sont définies. Elle assure donc la sécurité en cachant les données du monde extérieur.

## 4.1. Attributs privés : les conventions `_` et `__`

En Python, il n'existe pas de « privé » strict comme en Java ou C++ : ce sont des **conventions**, renforcées par un mécanisme de renaming (name mangling) :

- `_attribut` (un underscore) : convention signifiant « usage interne ». Python ne fait rien de spécial, mais les développeurs savent qu'ils ne devraient pas y toucher.
- `__attribut` (deux underscores) : déclenche le **name mangling** — l'attribut est renommé en interne `_Classe__attribut`, ce qui empêche l'accès direct (et les collisions d'héritage).

**Exemple : attributs privés**

``` python
class CompteBancaire:

    def __init__(self, solde):
        self.__solde = solde  # attribut "privé"

    def deposer(self, montant):
        self.__solde += montant

    def get_solde(self):
        return self.__solde
```

``` python
monCompteBancaire = CompteBancaire(3000)
monCompteBancaire.get_solde()  # 3000
```

``` python
monCompteBancaire = CompteBancaire(3000)
print(monCompteBancaire.__solde)

# AttributeError                            Traceback (most recent call last)
# Cell In[10], line 2
#       1 monCompteBancaire = CompteBancaire(3000)
# ----> 2 print(monCompteBancaire.__solde)

# AttributeError: 'CompteBancaire' object has no attribute '__solde'
```

L'attribut `__solde` (**avec 2 tirets du 8**) est considéré comme privé et n'est accessible que via la méthode `get_solde()`.

> **Bonne pratique** : utilisez `_attribut` (un seul underscore) par défaut, et `__attribut` uniquement quand vous voulez vraiment empêcher l'accès (notamment en héritage). L'accès se fait alors par des méthodes ou des properties, jamais par un contournement du type `obj._CompteBancaire__solde`.

## 4.2. Le décorateur `@property`

[**\@property**](https://pythonforge.com/property/) est un décorateur intégré au langage Python qui est utilisé pour faire en sorte que des fonctions telles que les getters et les setters dans une classe se comportent comme des propriétés de classe.

``` python
class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde

    def deposer(self, montant):
        self.__solde += montant

    @property  # définition d'une property
    def Solde(self):
        return self.__solde

    @Solde.setter  # utilisation de la property
    def Solde(self, newSolde):
        self.__solde = newSolde

    @property  # définition d'une autre property
    def MonSolde(self):
        print(f"Mon solde est de {self.__solde}")
```

``` python
monCompte = CompteBancaire(3000)
print(monCompte.Solde)
monCompte.Solde = -250
print(monCompte.Solde)

# 3000
# -250
```

- Les propriétés permettent de définir des méthodes qui sont **appelées comme des attributs**.

- Cela permet un contrôle fin sur l'accès et la modification d'attributs tout en gardant une syntaxe simple.

C'est dans un setter que l'encapsulation prend tout son sens : on peut y ajouter une **validation**. Exemple plus réaliste :

``` python
class CompteBancaire:
    def __init__(self, solde):
        self.solde = solde  # passe par le setter ci-dessous

    @property
    def solde(self):
        return self.__solde

    @solde.setter
    def solde(self, valeur):
        if valeur < 0:
            raise ValueError("Le solde ne peut pas être négatif")
        self.__solde = valeur

compte = CompteBancaire(100)
compte.solde = -50  # ValueError: Le solde ne peut pas être négatif
```

Une property peut aussi être en **lecture seule** : définissez uniquement le getter, sans setter. Toute tentative d'affectation lèvera alors une `AttributeError`.

``` python
class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    @property
    def aire(self):  # lecture seule : calculée à la demande
        return self.largeur * self.hauteur

r = Rectangle(5, 10)
print(r.aire)  # 50
r.aire = 100   # AttributeError: can't set attribute
```

# 5. Héritage

## 5.1. Le principe

L'héritage permet de créer de nouvelles classes (classes **filles**, ou dérivées) basées sur des classes existantes (classes **mères**, ou de base). La classe fille récupère automatiquement tous les attributs et méthodes de la classe mère, et peut :

- **ajouter** de nouveaux attributs et méthodes ;
- **redéfinir** (override) des méthodes existantes pour les adapter ;
- **étendre** des méthodes existantes en appelant `super()`.

``` python
class Animal:
    def __init__(self, nom, espece):
        self.nom = nom
        self.espece = espece

    def se_deplacer(self):
        print(f"{self.nom} se déplace.")

class Chien(Animal):  # Chien hérite d'Animal
    def aboyer(self):  # méthode propre à la classe fille
        print(f"{self.nom} aboie : Wouf !")

medor = Chien("Médor", "chien")
medor.se_deplacer()  # Médor se déplace.        ← hérité d'Animal
medor.aboyer()       # Médor aboie : Wouf !     ← propre à Chien
```

Pour tester la relation entre classes, Python fournit `isinstance()` (l'objet est-il une instance de cette classe ou d'une de ses filles ?) et `issubclass()` :

``` python
print(isinstance(medor, Animal))    # True
print(isinstance(medor, Chien))     # True
print(issubclass(Chien, Animal))    # True
```

## 5.2. Redéfinition, `super()` et constructeurs alternatifs

**Exemple complet : héritage et polymorphisme**

``` python
class Oiseau(Animal):

    # Redéfinition du constructeur dans la classe fille en ajoutant un nouvel attribut couleurPlume
    def __init__(self, nomOiseau, especeOiseau, couleurPlume):
        # Appelle le constructeur de la classe parent avec les valeurs d'attributs "nomOiseau" et "especeOiseau"
        super().__init__(nomOiseau, especeOiseau)
        # Le constructeur de Oiseau affecte la valeur couleurPlume au nouvel attribut
        self.couleurPlume = couleurPlume

    # Constructeur alternatif avec utilisation du décorateur @classmethod
    @classmethod
    def Pigeon(cls, nomPigeon):
        return cls(nomPigeon, especeOiseau="pigeon", couleurPlume="gris")

    def se_deplacer(self):
        print(f"{self.nom} vole dans les airs.")

    # Polymorphisme
    def estAnimal(self):
        super().estAnimal()
        print("mais il vole")

    @staticmethod
    def estUnOiseau():
        print("cet animal est un oiseau")
```

``` python
chien = Animal("médor", "chien")
chien.estAnimal()
print("")
Aigle = Oiseau("Rollback", "Aigle de Java", "brun foncé")
Aigle.estAnimal()
print("")
LePigeon = Oiseau.Pigeon("Rat volant")
print(LePigeon.couleurPlume)
print(LePigeon.nom)
LePigeon.estAnimal()
LePigeon.estUnOiseau()

# Est un animal

# Est un animal
# mais il vole

# gris
# Rat volant
# Est un animal
# mais il vole
# cet animal est un oiseau
```

### Le mot-clé [`super()`](https://www.geeksforgeeks.org/python-super/)

1. `super().__init__()` est utilisé pour appeler la méthode `__init__()` de la superclasse dans une classe dérivée. Cette méthode est nécessaire pour s'assurer que le code d'initialisation de la classe de base est exécuté avant celui de la classe dérivée.

2. `super().uneMethodeDeClasse()` : l'utilisation de `super()` permet d'éviter de faire explicitement référence aux classes de base par leur nom et garantit que les méthodes correctes sont appelées en présence d'héritage multiple. Il est utile pour accéder aux méthodes remplacées, éviter la duplication de code et fournir un accès à l'héritage multiple coopératif.

> **Piège classique** : redéfinir `__init__` dans la classe fille **sans** appeler `super().__init__(...)`. Les attributs définis par la classe mère n'existeront alors pas sur l'objet, et l'appel de méthodes héritées plantera avec une `AttributeError`.

### [Constructeurs multiples](https://ecoagi.ai/fr/topics/Python/python-multiple-constructors)

Dans l'exemple ci-dessus, la classe `Oiseau` possède une méthode de classe `Pigeon` qui permet de construire un type spécifique d'oiseau.

**En Python, une classe ne comporte qu'un seul constructeur (`__init__`) : Python ne prend pas en charge nativement la surcharge du constructeur.**

Pour proposer plusieurs façons de construire un objet, on utilise des méthodes de classe (comme `Pigeon` ci-dessus) comme **constructeurs alternatifs**. Le module functools fournit aussi le décorateur `@functools.singledispatchmethod`, qui permet à une méthode de se comporter différemment en fonction du type d'un argument particulier.

## 5.3. Héritage multiple et MRO

Une classe peut hériter de plusieurs classes mères. Dans ce cas, Python doit décider dans quel ordre chercher une méthode : c'est le **MRO** (Method Resolution Order), calculé par l'algorithme C3 et consultable via `Classe.__mro__` ou `Classe.mro()`.

``` python
class Volant:
    def deplacement(self):
        print("Je vole")

class Nageant:
    def deplacement(self):
        print("Je nage")

class Canard(Volant, Nageant):  # héritage multiple
    pass

donald = Canard()
donald.deplacement()  # Je vole  (Volant est trouvé en premier)

print(Canard.mro())
# [<class 'Canard'>, <class 'Volant'>, <class 'Nageant'>, <class 'object'>]
```

Règle simple : Python cherche la méthode dans la classe, puis dans ses parents **de gauche à droite et de haut en bas**. Utilisez l'héritage multiple avec parcimonie, et appelez toujours `super()` dans les constructeurs pour que chaque classe de la chaîne soit correctement initialisée.

## 5.4. Composition plutôt qu'héritage

Hériter n'est pas toujours la bonne réponse. Une règle d'or :

- **« est un »** → héritage : un `Chien` *est un* `Animal`.
- **« a un »** → composition : une `Voiture` *a un* `Moteur`.

``` python
class Moteur:
    def __init__(self, puissance):
        self.puissance = puissance

    def demarrer(self):
        print("Vroum !")

class Voiture:
    def __init__(self, marque, puissance):
        self.marque = marque
        self.moteur = Moteur(puissance)  # composition : Voiture "a un" Moteur

    def demarrer(self):
        print(f"Démarrage de la {self.marque}")
        self.moteur.demarrer()  # on délègue au composant

v = Voiture("Peugeot", 110)
v.demarrer()
# Démarrage de la Peugeot
# Vroum !
```

La composition est souvent plus flexible : on peut changer le composant à la volée (un autre `Moteur`), la tester facilement (injecter un faux composant, cf. section 12) et éviter les chaînes d'héritage complexes.

# 6. Polymorphisme

Le polymorphisme permet à une même méthode de se comporter différemment selon l'objet auquel elle est appliquée. C'est la conséquence naturelle de l'héritage et de la redéfinition : un code unique manipule des objets de types différents, chacun réagissant à sa manière.

**Exemple classique**

``` python
class Animal:
    def speak(self):
        raise NotImplementedError("Subclass must implement this method")

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# Create a list of Animal objects
animals = [Dog(), Cat()]

# Call the speak method on each object
for animal in animals:
    print(animal.speak())

# Woof!
# Meow!
```

Autres exemples sur le polymorphisme :

- [python_polymorphism - W3Schools](https://www.w3schools.com/PYTHON/python_polymorphism.asp)
- [polymorphism-in-python - GeeksforGeeks](https://www.geeksforgeeks.org/polymorphism-in-python/)

## 6.1. Le duck typing : le polymorphisme « à la Python »

En Python, l'héritage n'est même pas nécessaire pour faire du polymorphisme. La philosophie du *duck typing* :

> « Si je vois un oiseau qui vole comme un canard et cancane comme un canard, alors c'est un canard. »

Autrement dit : ce qui compte, ce n'est pas le type de l'objet, mais les **méthodes qu'il possède**. Toute la stdlib Python repose sur ce principe.

``` python
class Chien:
    def speak(self):
        return "Woof!"

class Robot:  # aucun lien de parenté avec Chien !
    def speak(self):
        return "Bip bip"

for thing in [Chien(), Robot()]:
    print(thing.speak())  # fonctionne : les deux objets "savent parler"
# Woof!
# Bip bip
```

> **À retenir** : en Python, on ne demande pas « quel est ton type ? » mais « sais-tu faire ? ». C'est pourquoi on écrit rarement des hiérarchies de classes profondes : des objets simples qui exposent les mêmes méthodes suffisent souvent.

# 7. Abstraction

- L'abstraction consiste à définir des interfaces et à masquer les détails de l'implémentation.

- En Python, cela est réalisé avec des classes abstraites et des méthodes abstraites via le module `abc`.

    - Plus d'infos : [abstract-classes-in-python - GeeksforGeeks](https://www.geeksforgeeks.org/abstract-classes-in-python/)

Une **classe abstraite** ne peut pas être instanciée directement : elle sert de contrat. Toute classe fille **doit** implémenter les méthodes abstraites, sinon Python refusera de l'instancier.

**Exemple : classe abstraite**

``` python
from abc import ABC, abstractmethod

class Forme(ABC):  # classe abstraite
    @abstractmethod
    def aire(self):  # méthode abstraite
        pass

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return 3.14 * (self.rayon ** 2)

class Carre(Forme):
    def __init__(self, cote):
        self.cote = cote

    def aire(self):
        return self.cote ** 2

formes = [Cercle(2), Carre(3)]
for f in formes:
    print(f.aire())  # 12.56 / 9

f = Forme()  # TypeError: Can't instantiate abstract class Forme
```

Ici, `Forme` est une classe abstraite, et `Cercle`, `Carre` implémentent la méthode abstraite `aire`.

> **Quand l'utiliser ?** Quand vous voulez **imposer un contrat** : « toutes mes formes savent calculer leur aire ». C'est plus strict que le duck typing, et cela se combine bien avec le polymorphisme (boucle sur des objets de types différents).

# 8. Les méthodes magiques (dunder methods)

Les méthodes magiques sont des méthodes spéciales avec des noms entourés de double underscore, comme `__init__`, `__str__`, `__repr__`, etc. Elles permettent de définir le comportement des objets dans différents contextes (affichage, comparaison, opérateurs, itération…).

Plus d'infos :

- [magicmethods - rszalski](https://rszalski.github.io/magicmethods/)
- [Les méthodes magiques en POO Python - Très Facile](https://www.tresfacile.net/les-methodes-magiques-en-poo-python/)
- [Explore the Magic Methods in Python - Analytics Vidhya](https://www.analyticsvidhya.com/blog/2021/08/explore-the-magic-methods-in-python/)

## 8.1. `__str__` et `__repr__`

- `__str__` fournit la représentation informelle d'un objet sous forme de chaîne de caractères, à l'intention de l'utilisateur (appelée par `print()` et `str()`).

- `__repr__` fournit la représentation officielle d'un objet sous forme de chaîne de caractères, destinée au programmeur (console interactive, débogueur). Idéalement, `repr(obj)` est une expression Python qui recrée l'objet.

    Plus d'info : [python-repr-vs-str - Real Python](https://realpython.com/python-repr-vs-str/)

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def __str__(self):
        return f"Personne: {self.nom}, Age: {self.age}"

    def __repr__(self):
        return f"Personne({self.nom!r}, {self.age})"

p = Personne("Alice", 30)
print(str(p))   # Personne: Alice, Age: 30
print(repr(p))  # Personne('Alice', 30)
```

> **Conseil** : définissez toujours `__repr__` (c'est le filet de sécurité utilisé partout, y compris dans les listes), et ajoutez `__str__` seulement si vous voulez un affichage plus joli pour l'utilisateur.

## 8.2. Surcharge des opérateurs

En Python, il est possible de surcharger les opérateurs (comme `+`, `-`, `<`, `=`, etc.) en définissant des méthodes spéciales dans les classes.

Pour plus d'infos sur les méthodes magiques des opérateurs : <https://rszalski.github.io/magicmethods/#operators>

**Exemple : surcharge de l'opérateur +**

``` python
class Vecteur:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, autre):
        return Vecteur(self.x + autre.x, self.y + autre.y)

    def get_x(self):
        return self.x

v1 = Vecteur(1, 2)
v2 = Vecteur(3, 4)
v3 = v1 + v2  # équivalent à v1.__add__(v2)

v1.get_x()
print(v3.x, v3.y)  # 4 6
```

## 8.3. Autres méthodes magiques utiles

| Méthode | Déclenchée par | Rôle |
|---|---|---|
| `__eq__(self, other)` | `a == b` | comparaison d'égalité |
| `__lt__`, `__gt__`, `__le__`, `__ge__` | `<`, `>`, `<=`, `>=` | comparaisons (tri) |
| `__len__(self)` | `len(obj)` | taille de l'objet |
| `__getitem__(self, i)` | `obj[i]` | accès par index / clé |
| `__contains__(self, x)` | `x in obj` | test d'appartenance |
| `__iter__` / `__next__` | boucle `for` | rende l'objet itérable |
| `__call__(self, ...)` | `obj(...)` | rende l'objet appelable comme une fonction |

``` python
class Panier:
    def __init__(self):
        self.articles = []

    def ajouter(self, article):
        self.articles.append(article)

    def __len__(self):                 # len(panier)
        return len(self.articles)

    def __contains__(self, article):   # article in panier
        return article in self.articles

    def __eq__(self, other):           # panier1 == panier2
        return self.articles == other.articles

panier = Panier()
panier.ajouter("pommes")
panier.ajouter("poires")

print(len(panier))        # 2
print("pommes" in panier) # True
```

> **Conseil** : si vous définissez `__eq__`, pensez aussi à `__hash__` si vos objets doivent servir de clés de dictionnaire ou vivre dans des ensembles (l'égalité et le hash doivent être cohérents).

# 9. Les dataclasses

Les dataclasses, introduites en Python 3.7, génèrent automatiquement `__init__`, `__repr__` et `__eq__` à partir d'annotations de type. Elles sont idéales pour les classes qui servent surtout à **porter des données** (et évitent d'écrire du code répétitif).

``` python
from dataclasses import dataclass

@dataclass
class Personne:
    nom: str
    age: int
    ville: str = "Paris"  # valeur par défaut

p = Personne("Alice", 30)
print(p)              # Personne(nom='Alice', age=30, ville='Paris')  ← __repr__ gratuit
print(p == Personne("Alice", 30))  # True  ← __eq__ gratuit
```

Options utiles :

- `@dataclass(frozen=True)` : objets immuables (aucun attribut modifiable).
- `field(default_factory=list)` : valeur par défaut mutable sans piège de partage.

``` python
from dataclasses import dataclass, field

@dataclass
class Panier:
    articles: list = field(default_factory=list)  # liste propre à chaque instance
```

Pour ajouter des validations à une dataclass, on utilise la méthode spéciale `__post_init__`, appelée automatiquement après l'initialisation (voir section 10.5).

# 10. Typage statique

En Python, les variables ne sont pas typées statiquement comme dans certains langages (C++, Java). Cependant, il est possible de contraindre le type des variables d'attributs de classe à l'aide de plusieurs techniques : les annotations de type, les vérifications manuelles dans les méthodes, ou l'utilisation de bibliothèques spécialisées telles que pydantic.

## 10.1. Utilisation des annotations de type (type hinting)

Depuis Python 3.5, on peut utiliser les annotations de type pour indiquer les types d'attributs, bien qu'elles ne soient pas strictement appliquées au moment de l'exécution. Elles servent principalement à des fins de documentation et sont vérifiées par des outils comme mypy.

Exemple d'annotation de type :

``` python
class Personne:
    nom: str
    age: int

    def __init__(self, nom: str, age: int):
        self.nom = nom
        self.age = age
```

Ici, `nom` doit être une chaîne de caractères et `age` un entier. Cependant, Python ne lèvera pas d'erreur si les types ne correspondent pas. Pour cette raison, il faut souvent utiliser un validateur manuel ou des outils externes pour une vérification stricte.

## 10.2. Vérifications manuelles des types dans le constructeur

On peut ajouter des vérifications dans la méthode `__init__` pour garantir que les types passés à un attribut sont corrects.

Exemple de validation de type dans `__init__` :

``` python
class Personne:
    def __init__(self, nom: str, age: int):
        if not isinstance(nom, str):
            raise TypeError(f"nom doit être une chaîne de caractères, pas {type(nom).__name__}")
        if not isinstance(age, int):
            raise TypeError(f"age doit être un entier, pas {type(age).__name__}")

        self.nom = nom
        self.age = age

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p = Personne("Alice", "trente")  # Lève une erreur TypeError
```

Cette méthode vous permet de vérifier explicitement le type des variables au moment de la création de l'objet.

## 10.3. Utilisation des propriétés pour valider le type

Une autre approche consiste à utiliser des propriétés pour intercepter l'accès aux attributs et vérifier les types lorsque les valeurs sont définies.

Exemple avec propriétés :

``` python
class Personne:
    def __init__(self, nom: str, age: int):
        self.__nom = None
        self.__age = None
        self.nom = nom  # Utilise la propriété
        self.age = age  # Utilise la propriété

    @property
    def nom(self) -> str:
        return self.__nom

    @nom.setter
    def nom(self, value: str):
        if not isinstance(value, str):
            raise TypeError(f"Le nom doit être une chaîne de caractères, pas {type(value).__name__}")
        self.__nom = value

    @property
    def age(self) -> int:
        return self.__age

    @age.setter
    def age(self, value: int):
        if not isinstance(value, int):
            raise TypeError(f"L'âge doit être un entier, pas {type(value).__name__}")
        self.__age = value

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p.nom = 123  # Lève une TypeError
```

Dans cet exemple, chaque tentative de modification de `nom` ou `age` est validée via le setter de la propriété, garantissant que les types sont conformes aux attentes.

## 10.4. Utilisation de la bibliothèque pydantic

Si vous souhaitez appliquer des contraintes de type plus strictes avec des vérifications automatiques au moment de l'instanciation, vous pouvez utiliser la bibliothèque pydantic. C'est une bibliothèque qui permet de valider et d'annoter des types avec des contraintes fortes.

Exemple avec pydantic :

``` python
from pydantic import BaseModel

class Personne(BaseModel):
    nom: str
    age: int

# Utilisation correcte
p = Personne(nom="Alice", age=30)

# Tentative d'utilisation incorrecte
p = Personne(nom="Alice", age="trente")  # Lève une ValidationError
```

## 10.5. Utilisation des dataclasses avec `__post_init__`

Les dataclasses simplifient la création de classes. Vous pouvez également y ajouter des vérifications de type avec la méthode spéciale `__post_init__`, qui est appelée après l'initialisation de l'objet.

Exemple avec dataclass :

``` python
from dataclasses import dataclass

@dataclass
class Personne:
    nom: str
    age: int

    def __post_init__(self):
        if not isinstance(self.nom, str):
            raise TypeError(f"nom doit être une chaîne de caractères, pas {type(self.nom).__name__}")
        if not isinstance(self.age, int):
            raise TypeError(f"age doit être un entier, pas {type(self.age).__name__}")

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p = Personne("Alice", "trente")  # Lève une TypeError
```

## 10.6. Conclusion

Voici un résumé des différentes techniques pour contraindre le type des attributs dans une classe en Python :

1. Type hinting avec des annotations de type (sans vérification stricte).

2. Vérification manuelle dans le constructeur pour appliquer les types.

3. Utilisation de propriétés pour contrôler l'accès et valider les types.

4. Utilisation des dataclasses avec la méthode `__post_init__`.

5. Utilisation de pydantic pour des vérifications strictes des types et des valeurs.

Selon le besoin, vous pouvez choisir la méthode la plus appropriée pour vos projets, en gardant à l'esprit que Python reste un langage dynamique et que ces solutions ajoutent souvent une forme de validation à l'exécution.

# 11. Inspecter un objet : `vars()`, `__dict__` et `dir()`

Pour afficher tous les attributs d'une instance de classe en Python, on peut utiliser la fonction intégrée `vars()` ou `__dict__`. Ces deux méthodes retournent un dictionnaire contenant les attributs d'instance de l'objet avec leurs valeurs respectives. Voici plusieurs façons de procéder :

## 11.1. Utilisation de `vars()`

La fonction `vars()` renvoie un dictionnaire contenant les attributs de l'objet.

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

p = Personne("Alice", 30)
print(vars(p))  # Affiche {'nom': 'Alice', 'age': 30}
```

`vars(p)` retourne un dictionnaire avec tous les attributs de l'instance `p`.

## 11.2. Accès direct avec `__dict__`

Chaque instance d'objet a un attribut `__dict__` qui contient les attributs d'instance sous forme de dictionnaire.

``` python
p = Personne("Alice", 30)
print(p.__dict__)  # {'nom': 'Alice', 'age': 30}
```

## 11.3. Utilisation de `dir()`

La fonction `dir()` renvoie une liste de tous les attributs et méthodes d'un objet, y compris ceux hérités. C'est utile si vous souhaitez voir à la fois les attributs d'instance et les méthodes, mais cela inclut également des attributs spéciaux (précédés de `__`).

``` python
p = Personne("Alice", 30)
print(dir(p))  # Affiche tous les attributs et méthodes (y compris hérités et spéciaux)
# ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', ..., 'age', 'nom']

print(', '.join(i for i in dir(p) if not i.startswith('__')))
# age, nom
```

## 11.4. Lister les attributs sans les méthodes

Si vous souhaitez obtenir uniquement les attributs d'instance (et exclure les méthodes), vous pouvez filtrer avec `vars()` ou `__dict__`.

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def saluer(self):
        print("Bonjour !")

p = Personne("Alice", 30)
for attr, value in vars(p).items():
    print(f"{attr} : {value}")

# nom : Alice
# age : 30
```

Ici, on affiche les attributs et leurs valeurs, en excluant les méthodes comme `saluer`.

## 11.5. Conclusion

- `vars(obj)` : renvoie un dictionnaire contenant les attributs de l'instance.
- `obj.__dict__` : fournit directement l'accès au dictionnaire interne des attributs de l'instance.
- `dir(obj)` : liste tous les attributs et méthodes, y compris hérités et spéciaux.

Ces approches sont simples et efficaces pour inspecter les attributs d'une instance.

# 12. Injection de dépendance sans bibliothèque

En Python, vous pouvez implémenter une injection de dépendance (DI) manuellement, sans utiliser de bibliothèque tierce. L'idée est de passer les dépendances d'une classe sous forme d'arguments, plutôt que de les créer directement dans la classe elle-même. Cela permet une meilleure flexibilité, testabilité et séparation des préoccupations. Voici un exemple simple pour illustrer le concept.

## 12.1. Exemple de base (sans injection)

Prenons un scénario classique où une classe `Service` dépend d'un `Repository` pour fonctionner. Sans injection de dépendance, vous auriez quelque chose comme :

``` python
class Repository:
    def get_data(self):
        return "Données du repository"

class Service:
    def __init__(self):
        self.repository = Repository()  # Ici, la dépendance est créée directement dans la classe

    def process(self):
        data = self.repository.get_data()
        print(f"Traitement des données: {data}")

# Utilisation
service = Service()
service.process()
```

## 12.2. Version avec injection de dépendance

Avec l'injection de dépendance, vous fournissez l'objet `Repository` à la classe `Service` de l'extérieur, plutôt que de le créer à l'intérieur de la classe. Cela permet de tester ou de remplacer facilement le `Repository` si nécessaire (par exemple, pour des tests unitaires).

``` python
class Repository:
    def get_data(self):
        return "Données du repository"

class Service:
    def __init__(self, repository):
        self.repository = repository  # Injection de la dépendance

    def process(self):
        data = self.repository.get_data()
        print(f"Traitement des données: {data}")

# Utilisation
repository = Repository()
service = Service(repository)  # On injecte l'instance de Repository
service.process()
```

## 12.3. Avantages de cette approche

- **Testabilité** : il est plus facile de tester la classe `Service` en injectant un faux `Repository` (mock).
- **Flexibilité** : vous pouvez changer l'implémentation de `Repository` sans modifier `Service`.
- **Responsabilité unique** : `Service` ne s'occupe plus de créer ses dépendances, il se concentre uniquement sur son travail.

## 12.4. Exemple avec un faux objet (mock)

En tests unitaires, vous pouvez utiliser un faux objet pour simuler le comportement de `Repository` :

``` python
class FakeRepository:
    def get_data(self):
        return "Données simulées pour les tests"

# Utilisation avec FakeRepository
fake_repository = FakeRepository()
service = Service(fake_repository)
service.process()  # Cela affichera "Traitement des données: Données simulées pour les tests"
```

En résumé, pour faire une injection de dépendance en Python sans bibliothèque supplémentaire, il suffit de passer vos dépendances en paramètre à vos classes, ce qui vous offre plus de flexibilité et améliore la maintenabilité de votre code.

# 13. Le design pattern Singleton

Le design pattern Singleton assure qu'une classe n'ait qu'une seule instance et fournit un point d'accès global à cette instance. C'est le cas d'usage type pour une configuration, une connexion de base de données ou un gestionnaire de cache.

Exemple :

``` python
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(Singleton, cls).__new__(cls, *args, **kwargs)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # True
```

Notez que l'implémentation s'appuie sur `__new__` (section 2.3) : c'est à ce niveau que l'on intercepte la création pour réutiliser la même instance.

> **À connaître, à utiliser avec modération** : le Singleton rend le code plus difficile à tester (état global) et masque les dépendances. Souvent, une simple variable au niveau du module ou une injection de dépendance (section 12) est préférable.

# 14. Arguments optionnels d'un constructeur

En Python, vous pouvez rendre les arguments d'un constructeur optionnels en leur assignant des valeurs par défaut dans la définition de la méthode `__init__`. Cela permet de créer des objets de la classe avec ou sans certains arguments, selon les besoins.

## 14.1. Utilisation de valeurs par défaut

L'approche la plus simple consiste à attribuer une valeur par défaut à un argument dans la signature de la méthode. Si l'argument n'est pas fourni lors de l'instanciation de l'objet, la valeur par défaut sera utilisée.

``` python
class MyClass:
    def __init__(self, arg1, arg2=None):
        self.arg1 = arg1
        self.arg2 = arg2

# Utilisation avec un seul argument
obj1 = MyClass('valeur1')  # arg2 est None par défaut

# Utilisation avec deux arguments
obj2 = MyClass('valeur1', 'valeur2')

print(obj1.arg1, obj1.arg2)  # Output: valeur1 None
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
```

## 14.2. Utilisation de None pour indiquer une absence de valeur

Utiliser `None` comme valeur par défaut permet d'indiquer qu'un argument est optionnel tout en laissant la possibilité de faire une vérification ou de mettre en place un comportement alternatif dans le constructeur.

``` python
class MyClass:
    def __init__(self, arg1, arg2=None):
        self.arg1 = arg1
        # Si arg2 n'est pas fourni, on attribue une valeur par défaut
        if arg2 is None:
            self.arg2 = "Valeur par défaut"
        else:
            self.arg2 = arg2

# Exemple d'utilisation
obj1 = MyClass('valeur1')  # arg2 prendra "Valeur par défaut"
obj2 = MyClass('valeur1', 'valeur2')  # arg2 prend la valeur fournie

print(obj1.arg1, obj1.arg2)  # Output: valeur1 Valeur par défaut
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
```

> **Piège classique** : n'utilisez jamais une valeur mutable (liste, dict) comme valeur par défaut dans `__init__` : `def __init__(self, items=[])` partage la **même liste** entre toutes les instances. Utilisez `items=None` puis `self.items = items if items is not None else []`.

## 14.3. Utilisation d'arguments nommés avec \*\*kwargs

Parfois, il peut être utile d'accepter un nombre variable d'arguments optionnels sans les lister explicitement. Dans ce cas, vous pouvez utiliser `**kwargs`, qui capture tous les arguments nommés supplémentaires dans un dictionnaire.

``` python
class MyClass:
    def __init__(self, arg1, **kwargs):
        self.arg1 = arg1
        self.arg2 = kwargs.get('arg2', 'Valeur par défaut')
        self.arg3 = kwargs.get('arg3', 'Autre valeur par défaut')

# Utilisation avec différents arguments
obj1 = MyClass('valeur1')  # arg2 et arg3 prennent leurs valeurs par défaut
obj2 = MyClass('valeur1', arg2='valeur2')  # arg3 prend sa valeur par défaut

print(obj1.arg1, obj1.arg2, obj1.arg3)  # Output: valeur1 Valeur par défaut Autre valeur par défaut
print(obj2.arg1, obj2.arg2, obj2.arg3)  # Output: valeur1 valeur2 Autre valeur par défaut
```

## 14.4. Utilisation de dataclass pour des arguments optionnels (Python 3.7+)

Avec les dataclasses, vous pouvez définir facilement des classes avec des arguments optionnels sans avoir à implémenter vous-même un constructeur. Les valeurs par défaut sont définies directement dans la classe.

``` python
from dataclasses import dataclass

@dataclass
class MyClass:
    arg1: str
    arg2: str = "Valeur par défaut"

# Utilisation avec ou sans arg2
obj1 = MyClass('valeur1')
obj2 = MyClass('valeur1', 'valeur2')

print(obj1.arg1, obj1.arg2)  # Output: valeur1 Valeur par défaut
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
```

## 14.5. Résumé

- Utilisez `None` ou des valeurs par défaut dans la signature pour des arguments optionnels classiques.
- `**kwargs` permet de gérer des arguments nommés optionnels et flexibles.
- Les dataclasses simplifient la gestion des arguments optionnels à partir de Python 3.7.

# 15. Bonnes pratiques de la POO en Python

1. Utiliser l'encapsulation : protégez les données en utilisant des attributs privés et des méthodes pour y accéder.

2. Respecter le principe DRY (Don't Repeat Yourself) : évitez les redondances en utilisant l'héritage et la composition.

3. Favoriser la composition plutôt que l'héritage : utilisez la composition lorsque cela est possible pour réduire la complexité de l'héritage multiple.

4. Nommer les attributs et méthodes de manière descriptive : les noms doivent être explicites sur leur rôle. En Python, la convention [PEP 8](https://peps.python.org/pep-0008/) veut que les classes soient en `PascalCase` et les attributs/méthodes en `snake_case`.

5. Utiliser les propriétés pour gérer l'accès aux attributs : les propriétés permettent d'ajouter des validations lors de l'accès ou de la modification des attributs.

6. Surcharger les opérateurs lorsque cela est pertinent : ne surchargez pas les opérateurs de manière excessive. Utilisez cette fonctionnalité uniquement si cela rend le code plus lisible et intuitif.

7. Documenter vos classes et méthodes : utilisez des docstrings pour expliquer l'intention des classes, méthodes et fonctions, notamment si leur comportement est complexe.

8. Minimiser l'utilisation des variables globales : les variables globales peuvent entraîner des comportements imprévisibles et difficiles à déboguer.

9. Une classe = une responsabilité : si une classe fait trop de choses (cercle de Dieu / God object), découpez-la en classes plus simples.

10. Tester vos classes et méthodes : utilisez des tests unitaires pour valider le bon fonctionnement des différentes classes et méthodes. ([unittest](https://gayerie.dev/docs/python/python3/unittest.html), [Pytest](https://semaphoreci.com/community/tutorials/testing-python-applications-with-pytest))

# 16. Erreurs classiques du débutant

Quelques pièges rencontrés par presque tous les débutants en POO Python — les connaître évite des heures de débogage :

1. **Oublier `self`** dans la signature d'une méthode d'instance → `TypeError: se_deplacer() takes 0 positional arguments but 1 was given`. Rappelez-vous : Python passe l'instance en premier argument.

2. **Confondre attribut de classe et attribut d'instance** : `self.attribut = valeur` crée un attribut propre à l'objet, même si un attribut de classe du même nom existe. Voir section 2.4.

3. **Oublier `super().__init__()`** dans une classe fille : les attributs de la classe mère n'existent pas, et l'appel de méthodes héritées plante avec une `AttributeError`. Voir section 5.2.

4. **Valeur par défaut mutable** : `def __init__(self, items=[])` ou `def __init__(self, items={})` partage le même objet entre toutes les instances. Utilisez `None` + initialisation dans le corps, ou `field(default_factory=list)` en dataclass.

5. **Modifier un objet dans une méthode sans le rendre explicite** : une méthode qui modifie l'objet doit le faire via `self`, et une méthode qui retourne un nouvel objet ne devrait pas modifier l'original (pensez immuable vs mutable).

6. **Appeler une méthode au lieu de lire un attribut (ou l'inverse)** : `p.nom` vs `p.nom()` — vérifiez s'il s'agit d'une property ou d'une méthode.

7. **Abuser de l'héritage** : multiplier les niveaux d'héritage (> 2-3) rend le code difficile à suivre. Préférez la composition (section 5.4).

8. **Accéder à un attribut « privé » de l'extérieur** : si vous devez écrire `obj._Classe__attribut`, c'est que la conception est à revoir — ajoutez une méthode ou une property.

# 17. Exercices corrigés

Mettez en pratique les concepts du cours. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Classe `Point` (constructeur, méthodes, méthodes magiques)

Créez une classe `Point` avec des coordonnées `x` et `y`, qui sait :

- calculer sa distance à un autre point (méthode d'instance) ;
- s'additionner avec un autre point (opérateur `+`) ;
- s'afficher joliment (`__repr__`).

**Solution**

``` python
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, autre):
        return math.sqrt((self.x - autre.x) ** 2 + (self.y - autre.y) ** 2)

    def __add__(self, autre):
        return Point(self.x + autre.x, self.y + autre.y)

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p1 = Point(1, 2)
p2 = Point(4, 6)
print(p1.distance(p2))  # 5.0
print(p1 + p2)          # Point(5, 8)
```

## Exercice 2 — Compte bancaire (encapsulation, property, validation)

Reprenez la classe `CompteBancaire` (section 4) et ajoutez :

- un attribut privé `__solde` initialisé dans le constructeur ;
- une property `solde` en **lecture seule** ;
- une méthode `retirer(montant)` qui lève une `ValueError` si le solde devient négatif.

**Solution**

``` python
class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde

    @property
    def solde(self):  # lecture seule : pas de setter
        return self.__solde

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self.__solde += montant

    def retirer(self, montant):
        if montant > self.__solde:
            raise ValueError("Solde insuffisant")
        self.__solde -= montant

compte = CompteBancaire(100)
compte.deposer(50)
compte.retirer(30)
print(compte.solde)      # 120
compte.solde = 1000000   # AttributeError : lecture seule
```

## Exercice 3 — Formes et polymorphisme (héritage, abstraction, polymorphisme)

Créez une classe abstraite `Forme` avec une méthode abstraite `aire()`. Implémentez `Cercle` et `Rectangle`, puis écrivez une boucle qui affiche l'aire de chaque forme d'une liste.

**Solution**

``` python
from abc import ABC, abstractmethod

class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return 3.14159 * self.rayon ** 2

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

formes = [Cercle(1), Rectangle(3, 4)]
for forme in formes:
    print(f"Aire : {forme.aire():.2f}")
# Aire : 3.14
# Aire : 12.00
```

## Exercice 4 — Chien et propriétaire (composition)

Créez deux classes : `Maitre` (nom) et `Chien` (nom, maitre). Le chien **a un** maître (composition). Ajoutez une méthode `Chien.se_presenter()` qui utilise le nom du maître.

**Solution**

``` python
class Maitre:
    def __init__(self, nom):
        self.nom = nom

class Chien:
    def __init__(self, nom, maitre):
        self.nom = nom
        self.maitre = maitre  # composition : le chien "a un" maître

    def se_presenter(self):
        print(f"Je suis {self.nom}, le chien de {self.maitre.nom}.")

alice = Maitre("Alice")
rex = Chien("Rex", alice)
rex.se_presenter()  # Je suis Rex, le chien de Alice.
```

# 18. Récapitulatif / antisèche

| Ce que je veux faire | Outil Python | Section |
|---|---|---|
| Initialiser un objet | `__init__` | 2.2 |
| Définir un attribut partagé par toutes les instances | attribut de classe (dans le corps de la classe) | 2.4 |
| Méthode qui agit sur un objet | méthode d'instance (`self`) | 3.1 |
| Méthode liée à la classe / fabrique | `@classmethod` (`cls`) | 3.2 |
| Fonction utilitaire sans état | `@staticmethod` | 3.3 |
| Protéger un attribut | `_attribut` ou `__attribut` + `@property` | 4 |
| Valider une valeur à l'affectation | property avec setter (ou `__post_init__`) | 4.2, 10.5 |
| Étendre une classe | héritage + `super()` | 5 |
| Hériter de plusieurs classes | héritage multiple (attention au MRO) | 5.3 |
| Réutiliser sans hériter | composition | 5.4 |
| Même appel, comportements différents | polymorphisme / duck typing | 6 |
| Imposer un contrat | `abc.ABC` + `@abstractmethod` | 7 |
| Affichage (`print`, console) | `__str__`, `__repr__` | 8.1 |
| Opérateurs (`+`, `==`, `len`…) | méthodes magiques | 8.2, 8.3 |
| Classe de données simple | `@dataclass` | 9 |
| Types documentés / vérifiés | type hints, isinstance, pydantic | 10 |
| Inspecter un objet | `vars()`, `__dict__`, `dir()` | 11 |
| Découpler et tester facilement | injection de dépendance | 12 |
| Une seule instance garantie | Singleton (`__new__`) | 13 |

# 19. Ressources et liens

## Général

- [Documentation officielle](https://docs.python.org/3/index.html)
- [PythonPool](https://www.pythonpool.com/)
- [gayerie.dev - Python 3.X](https://gayerie.dev/docs/python/index.html)
- [Apprendre Python - Dive Into Python](https://diveintopython.org/fr/learn)

## Classes et POO

- [Tutoriel officiel sur la POO en Python](https://docs.python.org/fr/3/tutorial/classes.html)
- [Guide complet sur la POO en Python - Real Python](https://realpython.com/python3-object-oriented-programming/)
- [Python Programming/Classes - Wikibooks](https://en.wikibooks.org/wiki/Python_Programming/Classes)
- [Encapsulation - PythonForge](https://pythonforge.com/attributs-et-methodes-prives/)

## Sujets spécifiques

- [`__new__` - Python Tutorial](https://www.pythontutorial.net/python-oop/python-__new__/)
- [`cls` - Built In](https://builtin.com/software-engineering-perspectives/python-cls)
- [args-kwargs-python - GeeksforGeeks](https://www.geeksforgeeks.org/args-kwargs-python/)
- [`super()` - GeeksforGeeks](https://www.geeksforgeeks.org/python-super/)
- [Constructeurs multiples - ecoagi.ai](https://ecoagi.ai/fr/topics/Python/python-multiple-constructors)
- [Polymorphisme - W3Schools](https://www.w3schools.com/PYTHON/python_polymorphism.asp)
- [Polymorphisme - GeeksforGeeks](https://www.geeksforgeeks.org/polymorphism-in-python/)
- [Méthodes de classes et statiques - PythonForge](https://pythonforge.com/methodes-de-classes-et-statiques/)
- [Propriétés - PythonForge](https://pythonforge.com/property/)
- [Classes abstraites - GeeksforGeeks](https://www.geeksforgeeks.org/abstract-classes-in-python/)
- [Méthodes magiques - rszalski](https://rszalski.github.io/magicmethods/)
- [Les méthodes magiques en POO Python - Très Facile](https://www.tresfacile.net/les-methodes-magiques-en-poo-python/)
- [Magic methods - Analytics Vidhya](https://www.analyticsvidhya.com/blog/2021/08/explore-the-magic-methods-in-python/)
- [`__str__` vs `__repr__` - Real Python](https://realpython.com/python-repr-vs-str/)
- [unittest - gayerie.dev](https://gayerie.dev/docs/python/python3/unittest.html)
- [Pytest - Semaphore CI](https://semaphoreci.com/community/tutorials/testing-python-applications-with-pytest)
