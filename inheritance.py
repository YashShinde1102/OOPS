#one class inherit the properties of the other class 
#helps with code reusability and code becomes clean 


class animal: 
    def __init__ (self,name):
        self.name=name
        self.isalive=True


    def eat(self):
        print(f"{self.name} is eating")

    def sleep (self):
        print(f"{self.name} is sleeping")

class Dog(animal):
          def speak(self):
               print("WOOF")

class cat(animal):
     def speak(self):
          print("MEOW")

class mouse(animal):
     pass 

dog=Dog("bucky")
Cat=cat("pussy")
Mouse=mouse("mushak")  


print(dog.name)
print(Cat.name)
dog.eat()
print(dog.isalive)
Cat.speak()