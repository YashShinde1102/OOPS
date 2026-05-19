#inherit from more than one parent class 
#inherit from parent which inherits from another parent 

class animal:  
    def __init__ (self,name):
        self.name=name

    def eat(self):
        print(f"{self.name} can eat")
    
    def sleep(self):
        print(f"{self.name} can sleep")

class prey(animal):   #multilevel inheritance class 
    def flee(self):
        print(f"{self.name} can flee")

class predator(animal):
    def hunt(self):
        print(f"{self.name} can hunt")

class rabbit(prey):
    pass 

class hawk(predator):
    pass

class fish(prey,predator):  #multiple inheritance 
    pass


Rabbit=rabbit("bugs")
Hawk=hawk("tony hawk")
Fish=fish("nemo")

Rabbit.flee()
Hawk.hunt()

Fish.flee()
Fish.hunt()
Rabbit.eat()
