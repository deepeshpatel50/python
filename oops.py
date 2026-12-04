


#type of attributes and methods 
#there are 2type of attribute one is class attribute and naother one 
# is object/ instance attribute

#there are 3 type of methods
#1 instance/ object method - when your method is targeting object method
#   that method is known as instance method

#2) class method - when your method is targeting class location that method
#  is knowns as class method 

#3) static method - when you are not targeting any locaation you will use 
# static method


class factory:
    location = "bhopal" #class attribute

    def __init__(self,ingredients):
        self.ingredients = ingredients #instance / object attribute
        def details(self): # instance/object method
            print(self,ingredients)

@classmethod
class factory



@staticmethod
def hello():
    print("hello i am static method")            



obj = factory("icecream") 
obj.details()           


#class
#object
#methods- class,statics,objects-methods
#construction-__init__


#pillers
#inheritence

#inheritance works between classes
# there will be a parents child class and a child class and the child class 
#will inherit all the properies (attributes and methods) of parents class


class Factory:
    def __init__(self,milk,sugar):
        self.milk = milk
        self.sugar = sugar

    def quantity(self):
        print(f"Total quantity will be {self,milk + self,sugar}")


class Factory_two(Factory):
    def __init__(self,milk,sugar,flavour):
        super().__init__(milk,sugar)
        self.flabour = flabour


akarsh = Factory(10,4)
yash = Factory_two(20,7)

akarsh.quantity()
yash.quantity()


class Animal:
    def __init__(self,species):
        self.species = species


    def details(self)
    print(f"you are a animal and your species is {self.species}")

class Human(animal) :
    pass

class Robots(Human):
    pass

obj = Robots()               

