#ZeroDivisionError: division by zero
'''x=int(input())
y=int(input())
print(x/y)

#It will just rise an error
x=int(input())
y=int(input())
try:
    print(x/y)
except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
finally:
    print("This is finally block")

for i in range(5):
    if i==4:
        break 
    print(i)
    else:
        print("done")

try:
    a=int(input())
    print(a)
except ValueError as e:
    print(e)
else:
    print("done")

#to throw error
a=int(input())
if a<0:
    raise ValueError("Negative value is not allowed")
else:
    print(a)'''

#TAsk1
#keep asking for input until user enters a valid integer
#if not valid, it will print error message 
#use while and try except block to handle the error
while True:
    try:
        a=int(input("Enter an integer: "))
        print(a)
        break
    except ValueError as e:
        print("Invalid input. Please enter a valid integer.")

#task2
#handle index error while accessing list elements if it is out of range
l=[1,2,3,4,5,6,7,8,9,10]
while True:
    try:
        index=int(input("Enter an index: "))
        print(l[index])
        break
    except IndexError as e:
        print("Index out of range. Please enter a valid index.")