'''print("Gowthami\n" *3)
print("\tcurrent\new\folder")
print("\\current\\new\\folder")
print(r"\current\new\folder")
#program for odd and even numbers with function
def check_even_odd(num):
    if num % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
num = int(input("Enter a number: "))
check_even_odd(num)

l=[1, 2, 3, 4, 5]
print(l[2])
l.append(6)
print(l)
print(l.pop(2))

dict={"name": "Gowthami", "age": 25, "city": "New York"}
dict.update({"name":"ravi"})
print(dict)
print(dict.get("name"))

#positional arguments
def count(*args):
    print(type(args))
count(1,2,3,4,5)

#keyword arguments
def count(**kwargs):
    print(type(kwargs))
count(name="Gowthami", age=25, city="New York")

#Default parameters
#def greet(message="Hello",name):  Wrong syntax, default parameters should come after non-default parameters. The correct way to define the function is:
def greet(name, message="Hello"):
    print(name,message)

#oops
Encapsulation: hiding data
Polymorphism: same function name but different functionality`
inheritance: child class inherits properties and methods from parent class
Abstraction: hiding implementation details and showing only functionality

#Class - blueprint for creating objects
#Object - instance of a class

#Static typing : Variables are declared with a specific type, and the type is checked at compile time.
#Dynamic typing : Variables are not declared with a specific type, and the type is determined at runtime.

#take a string and remove first and last character of the string
x="Sriram"
x=x[1:-1]
print(x[::-1])

#prints hi in infinite loops
while True:
    print("hi")
    

#take a number and find the sum of all numbers from 1 to that number using for and while loop
n=int(input())
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)

#while loop
n=int(input())
sum=0
i=1
while i<=n:
    sum+=i
    i+=1
print(sum)'''

