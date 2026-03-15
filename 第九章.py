#9.1+9.4
# class Restaurant:
#     def __init__(self,restaurant_name,cuisine_type,):
#         self.restaurant_name = restaurant_name
#         self.cuisine_type = cuisine_type
#         self.number_served = 0
#     def describe_restaurant(self):
#         print(f"restaurant_name:{self.restaurant_name},cuisine_type:{self.cuisine_type}")
#     def open_restaurant(self):
#         print('restaurant is opening')
#     def set_number_served(self,number):
#         self.number_served = number
#         return number
#     def increment_number_served(self,new_increase):
#         self.number_served += new_increase
# restaurant = Restaurant('pdd','meat')
# restaurant.describe_restaurant()
# restaurant.open_restaurant()
# print(f'initial number is {restaurant.set_number_served(200)}')
# restaurant.increment_number_served(30)
# print(f'Renew limit is {restaurant.number_served} ')

#9.3+9.5
# class User:
#     def __init__(self,first_name,last_name):
#         self.first_name = first_name.title()
#         self.first_name = last_name
#         self.login_attempts = 0
#     def describe_user(self):
#         print(f"{self.first_name},{self.last_name}")
#     def greet_user(self):
#         print(f"{self.first_name} {self.last_name} welcome back!!")
#     def increment_login_attempts(self):
#         self.login_attempts += 1
#     def reset_increment_login_attempts(self):
#         self.login_attempts =0

#9.9
# class Car:
#     '''车属性'''
#     def __init__(self,make,model,years):
#         self.make = make
#         self.model = model
#         self.years = years
#         self.odometer_reading = 0
#
#     def get_descriptive_name(self):
#         long_name = f"{self.years},{self.make},{self.model}"
#         return long_name.title()
#
#     def read_odometer(self):
#         print(f"This car has {self.odometer_reading} on it.")
#
#     def update_meter(self,mileage):
#         if mileage >= self.odometer_reading:
#             self.odometer_reading = mileage
#         else:
#             print("You can't roll back an odometer")
#
#     def increment_odometer(self,miles):
#         self.odometer_reading += miles
#
#
# class Battery:
#     '''电车独有'''
#     def __init__(self,battery_size=40):
#         self.battery_size = battery_size
#
#     def describe_battery(self):
#         print(f"This car has a {self.battery_size} battery")
#
#     def upgrade_battery(self):
#         if self.battery_size != 65:
#             self.battery_size = 65
#         else:
#             return self.battery_size
#
#     def get_range(self):
#         """电池续航"""
#         if self.battery_size == 40:
#             range = 150
#         elif self.battery_size == 65:
#             range = 225
#         print(f"This car can go about {range} miles on a full charge ")
#
#
# class ElectricCar(Car):
#     '''电车独有之处'''
#     def __init__(self,make,model,year):
#         super().__init__(make,model,year)
#         self.battery = Battery()
# my_leaf = ElectricCar('nissan','leaf',2024)
# print(my_leaf.get_descriptive_name())
# my_leaf.battery.describe_battery()
# my_leaf.battery.get_range()
# my_leaf.battery.upgrade_battery()
# my_leaf.battery.get_range()

#9.13
# from random import choice
# side_number=[]
# class Die:
#     def __init__(self,sides):
#         self.sides = sides
#     def roll_die(self):
#         count = 0
#         for i in range(1,7):
#             side_number.append(i)
#         while count<6:
#             count += 1
#             print(f"This is {count} throw:")
#             print(f"It is a {self.sides} die and roll_die is {choice(side_number)}")
#
# die = Die(6)
# die.roll_die()

from random import randint


class Die:
    def __init__(self,sides):
        self.sides = sides
    def roll_die(self):
        for i in range(1,self.sides+1):
            result = randint(1,self.sides+1)
            if i <= 10:
                print(f"This is {i} throw")
                print(f"This is a {self.sides} die and result is {result}")
            else:
                return
die = Die(6)
die.roll_die()
die = Die(20)
die.roll_die()






















