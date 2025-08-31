# Assignment 2: Polymorphism with Animals 🎭

class Animal:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Dog(Animal):
    def move(self):
        print("🐕 The dog runs on 4 legs.")

class Bird(Animal):
    def move(self):
        print("🐦 The bird flies in the sky.")

class Fish(Animal):
    def move(self):
        print("🐟 The fish swims in the water.")

# Example run
if __name__ == "__main__":
    animals = [Dog(), Bird(), Fish()]
    for animal in animals:
        animal.move()
