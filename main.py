class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class InheritanceExample:
    def main(self):
        dog = Dog("Bulldog")
        cat = Cat("Pers")

        print(dog.name, "sound:", dog.sound())
        print(cat.name, "sound:", cat.sound())

if __name__ == "__main__":
    example = InheritanceExample()
    example.main()
```

```python
# InheritanceExample.py
class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class InheritanceExample:
    def main(self):
        dog = Dog("Bulldog")
        cat = Cat("Pers")

        print(dog.name, "sound:", dog.sound())
        print(cat.name, "sound:", cat.sound())

if __name__ == "__main__":
    example = InheritanceExample()
    example.main()
