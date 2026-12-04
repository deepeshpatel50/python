




# #Encapsulation 
# class Student:
#     def __init__(self):
#         self.a = "hello"  #public attribute
#         self._b = 22      #protected attribute
#         self.__c = "sheriyansh" # private attribute


#         def show_attribute(self):   #getter method
#             print(self.__c)

#         def change_attribute(self, name):   #SETTER METHOD
#             self.__name = name  

#         def __secret(self):
#             print("this is private Method")

#         def show_method(self):
#             self.__secret()          


#         obj = Student()
#         print(obj .a)
#         print(obj._)
#         print(obj.__c)



#         print("again a constructor")
#     def show(self):
#         print("ye chala show funct")

#     def __init__(self):
#         print("again a constructor")    


# obj = Student()
# obj.show()  
# 



#. abstraction

from abc import ABC, abstractmethod
class Template(ABC): #Abstract base class / Template class


    @abstractmethod
    def show(self):
        pass


    def display(self):
        print("this is template class")


class base(Template):
    def show(self):
        print("This is base class..")

obj = base()
obj.show()
obj.display() 


from abc import ABC , abstractmethod
class payment(ABC)
    @abstractmethod
    def pay(self,amount):
        pass


    def show(self):
        print("This is payment class ...")


class UPI(payment):
    def pay(self,amount):
        self.amount = amount
        print(f"payed by card {self.amount}")


class card(payment):
    def pay(self,amount)
        self.amount = amount
        print(f"payed by card{self,amount}") 
           

obj = UPI()
obj2 = card()

