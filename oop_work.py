# Assignment 1: Design Your Own Class! 🏗
class Superhero:  # class name and attributes with method initialization
    def __init__(self, name, superpower, city):  # <-- fixed here
        self.name = name
        self.superpower = superpower
        self.city = city

    # method to display superhero details
    def superhero_details(self):
        return f"{self.name} is my name, I have the ability of {self.superpower}, and I protect {self.city} from villains."
    

# object creation
hero1 = Superhero("Scarlet Witch", "Reality Manipulation", "Nairobi")

# inheritance layer to explore polymorphism and encapsulation
class FlyingSuperhero(Superhero):
    def __init__(self, name, superpower, city, flight_speed):  # <-- fixed here
        super().__init__(name, superpower, city)
        self.flight_speed = flight_speed

    def superhero_details(self):
        base_details = super().superhero_details()
        return f"{base_details} I can fly at a speed of {self.flight_speed} mph."
    

# object creation
hero2 = FlyingSuperhero("Superman", "Super Strength", "Metropolis", 300)

print(hero1.superhero_details())
print(hero2.superhero_details())


# Activity 2: Polymorphism Challenge! 🎭
class Car:
    def move(self):
        return "Driving! 🚗"
    
class Plane:
    def move(self):
        return "Flying! ✈️"
        
class Boat:
    def move(self):
        return "Sailing! ⛵"
        

# object creation
for transport in [Car(), Plane(), Boat()]:
    print(transport.move())
