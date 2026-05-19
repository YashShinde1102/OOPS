#child class is the sub class 
#parent class is the super class 
#we call it bu super().__init__(parameter1,parameter2)
class shape:
    def __init__(self,color,is_filled):
        self.color=color
        self.is_filled=is_filled
    
    def describe(self):
        print(f"It is {self.color} and {"filled" if self.is_filled else "not_filled" } ")
class circle(shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius=radius
   
    def area(self):
        print(f"the radius of the circle is {3.14*self.radius*self.radius} cm")
        super().describe()  #it is method overloading cause it adds extentiability to super class
class square(shape): 
     def __init__(self,color,is_filled,width):
        super().__init__(color,is_filled)
        self.width=width

     def area(self):
        print(f"the area of the square is {self.width*self.width} cm")  
        

class triangle(shape):
     def __init__(self,color,is_filled,width,height):
        super().__init__(color,is_filled)
        self.width=width
        self.height=height

     def area(self):
        print(f"the area of the triangle is {self.width*self.height/2} cm")   


Circle=circle("red",True,5)
Square=square("red",True,6)
Triangel=triangle("yellow",True,7,8)
print(Square.width)
print(Triangel.color)

Circle.describe()
Circle.area()
Triangel.area()
Square.area()