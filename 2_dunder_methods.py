"""
Dunder methods are called by python itself
not the user
__init__ is called when object is created
__len__ is called when object is passed to len()
__abs__ is called when object is passed to abs()
"""

class Monster:
    def __init__(self, health):
        self.health = health
        print("Monster was created")
        print(f"health: {self.health}")

    def __str__(self):
        return f"Monster with health {self.health}"


monster = Monster(50)
# prints all the dunder methods and attributes
print(dir(monster))
print(monster)