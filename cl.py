class Car:
    def __init__(self, clr, hp):
        self.color = clr
        self.horsepower = hp
        self.mileage = 0

    def say_my_name(self):
        return f"Moje auto jest koloru {self.color} i ma moc {self.horsepower} KM"
    
    def drive(self, distance):
        self.mileage += distance
        return "Vroom Vroom!"
    
    def get_mileage(self):
        return self.mileage



# class McLaren(Car):
#     def __init__(self, clr, hp):
#         super().__init__(clr, hp)


# class Audi(Car):
#     def __init__(self, clr, hp):
#         super().__init__(clr, hp)
#     # def __init__(self, clr, hp):
#     #     self.color = clr
#     #     self.horsepower = hp
#     #     self.mileage = 0

class BMW(Car):
    pass
    # def __init__(self, clr, hp):
    #     super().__init__(clr, hp)
    # def __init__(self, clr, hp):
    #     self.color = clr
    #     self.horsepower = hp
    #     self.mileage = 0

    
bmw = BMW("black", 400)
# audi = Audi("white", 350)

print(bmw.say_my_name())
# print(audi.say_my_name())



# car = McLaren("red", 620)  # create an object of McLaren class - uruchamia się automatycznie __init__
# car2 = McLaren("blue", 580)
# car3 = McLaren("green", 600)


# car3.drive(150)
# car3.drive(200)
# car3.drive(100)




# print(car.say_my_name())
# print(car2.say_my_name())
# print(car3.say_my_name())
# print(id(car))
# print(id(car2))
# print(id(car3))

# print(car3.get_mileage())


# li = [McLaren]

# car = li[0]("yellow", 700)

# print(car.say_my_name())