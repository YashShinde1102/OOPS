from Car import car

car1=car("Mustang",2026,"red",False)      

print(car1.model)
print(car1.for_sale)


car2=car("corvette",2025,"blue",True)

print(car2.model)
print(car2.year)


#methods are the actions that an object can perform 
car2.drive()
car1.drive()
car1.describe()