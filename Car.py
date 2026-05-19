class car:
     def __init__(self,model,year,color,for_sale):
          self.model=model
          self.year=year
          self.color=color
          self.for_sale=for_sale
     def drive(self):
       print(f"yout drive the {self.color} {self.model}")

     def stop(self):
       print(f"you stop the {self.color} {self.model}")

     def describe(self):
        print(f"{self.model} {self.color} {self.year}")
          


