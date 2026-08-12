class Monster:

    #attributes (variables in an object)
    health = 60
    energy = 60

    #methods (functions in an object)
    # all methods need referance to the class itself (self in this case)
    def attack(self):
        self.health -= 10
        print("attacked")
        print(f"Character health {self.health}")
        print(f"Character health ")

    # both self parameters are not related but referance the same thing
    def move(self, speed):
        print(f"The monster moved with speed {speed}p/s")

# create object
monster = Monster()
# call object method
monster.attack()
monster.move(50)