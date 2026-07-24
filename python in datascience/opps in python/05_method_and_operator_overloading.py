# class Point:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def sum(self,p):
#         return Point((self.x +p.x),(self.y +p.y))
#     def print_point(self):
#         print(f"x is {self.x} and  y is {self.y}")
#     def __add__(self,p):
#         return Point((self.x +p.x),(self.y +p.y))
# p1 = Point(2,5)
# p2 = Point(3,5)
# # p = p1.sum(p2)# returns a new point which is sum of p1 and p2
# p = p1+p2# we overloaded the + operator by writing __add__ function
# p.print_point()
#


#task 1

# class car:
#     def drive(self):
#         print("car is driving")

# c = car()
# c.drive()
#task 2
# class person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def print_person(self):
#         print(f"name is {self.name} and age is {self.age}")

# c = person(age = 20,name = "Sudhansu sekhar")
# c.print_person()
#task 3
# class Animal:
#     def speak(self):
#         print("Animal sound")


# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")


# d = Dog()
# d.speak()
# a = Animal()
# a.speak()
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):   # Dog inherits Animal
    def bark(self):
        print("Woof Woof!")


d = Dog("Tommy")

print(d.name)   # inherited attribute
d.speak()       # inherited method
d.bark()        # child method