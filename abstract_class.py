#cannot be instantiated in own 
#meant to be subclass 
#they contain abstract methods which are declared but have no implementation 

#prevents class instantiation of itself 
#requires children to be inherited abstrct methods 


from abc import ABC,abstractmethod #abstract based class 
class vehicle(ABC):
    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
      pass

class car(vehicle):
    def go(self):
      print("you will drive the car")

    def stop(self):
      print("You will stop the car")  

class Motorcycle(vehicle):
    def go(self):
      print("you will drive the motorcycle")

    def stop(self):
      print("You will stop the motorcycle")  


class boat(vehicle):
    def go(self):
      print("You will sail the boat")
    
    def stop(self):
       print("the boat will stop")
      


Boat=boat()
Boat.go()      
