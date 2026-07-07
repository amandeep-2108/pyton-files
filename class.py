# class A:
#     a=23
#     def m(self):
#         print("acedemy")
#     def __init__(self,b): # constructor
#         print(b)


# obj=A(22)
# print(obj.a)
# obj.m()

########################
# create a car class

class Car:
    wheels=4
    def __init__(self,brand,model):
      self.brand=brand
      self.model=model
    def display_info(self):
     print(f"{self.brand} {self.model} has {self.wheels} wheels")
       
obj_car =Car("Swift","creta")
obj_car2 =Car("TATA","Thar")

obj_car.display_info()
obj_car2.display_info()
print(Car.wheels)