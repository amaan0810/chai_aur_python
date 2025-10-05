class Car: 
    total_car=0
    def __init__( self,brand,model):
        self.__brand = brand
        self.__model = model
        Car.total_car+=1
    
    def get_brand(self):
        return self.__brand
    

    def full_name(self):
        print(f"{self.__brand} {self.__model}")
        return f"{self.__brand} {self.__model}"
    
    def fule_type(self):
        return "desile or petrol "
    
    @staticmethod
    def general_des():
        return "cars are means of transports"
    
    @property
    def model(self):
        return self.__model


my_car=Car("toyota","corrolla")

# print(my_car.brand)
print(my_car.model)

bmw=Car("BMW","m5")
# print(bmw.brand)
print(bmw.model)

bmw_fullname=bmw.full_name()
print(bmw_fullname)

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size=battery_size

    def fule_type(self):
        return "Electric"

tesla=ElectricCar("Tesla","modle s","100kw")

tesla.full_name()
print(tesla.battery_size)

print(tesla.get_brand())

print(tesla.fule_type())
print(bmw.fule_type())

print(Car.total_car)




issubclass=issubclass(ElectricCar,Car)
print(issubclass)


print(isinstance(tesla,Car))
print(isinstance(tesla,ElectricCar))
print(isinstance(bmw,ElectricCar))



#Mulitple Inheritance

class Battery:
    def battery_info(self):
        return "this car has a battery"

class Engine:
    def engine_info(self):
        return "this car has an engine"

class HybridCar(Battery,Engine,Car):
    pass


hybrid=HybridCar("honda","civic")
print(hybrid.battery_info())
print(hybrid.engine_info())
hybrid.full_name()