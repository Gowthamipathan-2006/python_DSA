'''#Encapsulation
class A:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
a1=A("gowthami",22,"female")
a2=A("sai",23,"male")
print(a1.name)
print(a2.name)


class A:
    def __init__(self,name,age,gender):#Constructor
        self.__name=name#private variable
        self._age=age#protected variable
        self.gender=gender
    def display(self):
        print("Name:",self.__name)
        print("Age:",self._age)
        print("Gender:",self.gender)
    def setAge(self,age):
        self._age=age
    def getAge(self):
        return self._age
a1=A("gowthami",22,"female")
a2=A("sai",23,"male")
print(a1.display())
a1.setAge(23)
print(a1.display())
print(a2.display())

#Abstraction
from abc import ABC,abstractmethod
class bankaccount(ABC):
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount>self.__balance:
            print("Insufficient balance")
        else:
            self.__balance-=amount
    def getBalance(self):
        return self.__balance
    @abstractmethod
    def interestcalc(self):
        pass
class savingsaccount(bankaccount):
    def interestcalc(self):
        return self.getBalance()*0.05

#Polymorphism
class Animal:
    print("Animal sound")
class Dog(Animal):
    def sound(self):
        print("woof")  
class Cat(Animal):
    def sound(self):
        print("meow")'''





