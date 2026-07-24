class Animal:
    location = "Australia"
    def _init_(self,name):
        self.name = name
    def speak(self):
        print("Genric Animal sound")

class Dog(Animal):
    def speak(self):
        print("woff!")


# a = Animal()
# a.speak()
# print(a.location)
b = Dog()
b.speak()
print(b.location)

