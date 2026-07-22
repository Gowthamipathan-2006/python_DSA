'''n=5
for i in range(n):
    print("*",end=" ")#without end different rows

#5x5 *s
n=5
for i in range(n):  #tells rows
    for j in range(n):  #tells about columns
        print("*",end=" ")
    print()  # Move to the next line after each row

#right angled triangle
n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()  # Move to the next line after each row

#inverted right angled triangle
n=5
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()  

        #(or)
n=5
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()

#Diamond pattern 
n=5
for i in range(n):
    for j in range(n-i-1):  
        print(" ",end=" ")
    for j in range(2*i+1):
        print("*",end=" ")
    print()
#inverted triangle
for i in range(n-2,-1,-1):
    for j in range(n-i-1):
        print(" ",end=" ")
    for j in range(2*i+1):
        print("*",end=" ")
    print()


#Armstrong number
num = int(input("Enter a number: "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if num == sum:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")


#Hollow square pattern
n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

#Pascel pattern
n = 5
for i in range(n):
    num = 1
    for j in range(n - i - 1):
        print(" ", end=" ")
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()