# ACTIVITY 9 - OBJECT-ORIENTED PROGRAMMING
# Name: John Rey M. Nolla
# Section: BSECE 1D

# PART 1: CREATING A CLASS AND OBJECT

class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand}, Processor: {self.processor}, RAM: {self.ram}"


my_laptop = Laptop("ASUS", "Intel Core i5", "8GB")
print("\nPART 1")
print(my_laptop.get_specs())


# PART 2: ENCAPSULATION

class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades


student = StudentRecord()
student.add_grade(90)
student.add_grade(95)
student.add_grade(88)

print("\nPART 2")
print("Student Grades:", student.get_grades())


# PART 3: INHERITANCE

class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        print(self.device_name, "is powering on.")


class Smartphone(Device):
    def power_on(self):
        print(self.device_name, "is booting.")


print("\nPART 3")
device = Device("Generic Device")
smartphone = Smartphone("Smartphone")

device.power_on()
smartphone.power_on()


# PART 4: POLYMORPHISM

class PolyDevice:
    def power_on(self):
        print("Device is powering on.")


class PolySmartphone(PolyDevice):
    def power_on(self):
        print("Smartphone is booting.")


class PolyLaptop(PolyDevice):
    def power_on(self):
        print("Laptop is starting.")


def start_device(device):
    device.power_on()


print("\nPART 4")
phone = PolySmartphone()
laptop = PolyLaptop()

start_device(phone)
start_device(laptop)


# PART 5: OBJECT-ORIENTED LIBRARIES

import random
import os

print("\nPART 5")
print("Random Number:", random.random())
print("Operating System:", os.name)


# PART 6: CLASS AND STATIC METHODS

class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32


print("\nPART 6")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
print("Fahrenheit:", fahrenheit)


# PART 7: OPERATOR OVERLOADING

print("\nPART 7")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
print("Fahrenheit:", fahrenheit)


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def display(self):
        print(f"({self.x}, {self.y})")


vector1 = Vector(5, 3)
vector2 = Vector(2, 1)

print("Vector Addition:")
(vector1 + vector2).display()

print("Vector Subtraction:")
(vector1 - vector2).display()


# PART 8: ABSTRACT CLASSES AND METHODS

from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."


print("\nPART 8")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
print("Fahrenheit:", fahrenheit)

my_refrigerator = Refrigerator()
print(my_refrigerator.turn_on())


# PART 9: METHOD RESOLUTION ORDER (MRO)

class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    def show(self):
        print("Class D")


print("\nPART 9")
my_object = D()
my_object.show()

print("Method Resolution Order:")
print(D.mro())
