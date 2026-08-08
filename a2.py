# 1) Import `ABC` and `abstractmethod` from the `abc` module.
#    (These are used to create abstract base classes.)
from abc import ABC, abstractmethod
class animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Human(animal):
    def move(self):
        print("I can walk and run")

class Snake(animal):
    def move(self):
        print("I can crawl")

class Dog(animal):
    def move(self):
        print("I can bark")

class Lion(animal):
    def move(self):
        print("I can roar")

Lily = Human()
Lily.move()

slinky = Snake()
slinky.move()

woofy = Dog()
woofy.move()

simba = Lion()
simba.move()
# 8) Create objects of each subclass and call their `move()` methods:
#    a) Create `R = Human()` and call `R.move()`.
#    b) Create `K = Snake()` and call `K.move()`.
#    c) Create `R = Dog()` and call `R.move()`.
#    d) Create `K = Lion()` and call `K.move()`.
#    (Each object prints its own movement behavior due to method overriding.)