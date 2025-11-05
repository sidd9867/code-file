# 1. Electricity bill calculator

a=int(input("enter the value of unit of electricity "))
if (a<=200):
    print("do not need to pay")
elif (a>200) and(a<=300):
    print("your bill is",(a-200)*10)
elif(a>300):
    print("your bill is",(a-300)*5+1000)

# 2. Eligibility for DL

name=input("Enter the name :")
age=int(input("Enter age :"))
if age>=18:
    print(name,"is eligible for a driving license.")
else:
    print(name,"is not eligible for a driving license.")

# 3. print fibonacci series

def fibonacci(n):
    a, b=0,1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a+b
a=int(input("Enter the number of terms: "))
fibonacci(a)

#4. Print factorial of number 

number=int(input("Enter a number to calculate its factorial:"))
factorial=1
for i in range(1, number+1):
    factorial*= i
print(f"The factorial of {number} is {factorial}")

# 5. discount on shopping 

a=int((input("enter the total price")))
if(a == 500):
     print("you got a 20% discount and now total price is",(a-(a*20/100)))
     print("thank you for visiting us")
elif(a<500):
    print("sorry ,we can not give you discount")
    print("for getting discount your need to shop only rupees",(500-a))
elif(a>500) and (a<=3000):
    print("you got a 45% discount and now total price is",(a-(a*45/100)))
    print("you won a gift card of rupees",(a*10/100))
elif(a>3000):
    print("you got a 70% discount and now total price is",(a-(a*70/100)))
    print("you won a gift and gift card of rupees",(a*15/100))

# 6. To solve quadratic equation

def quadratic_equation(a,b,c):
    discriminant = b**2-4*a*c
    roots =[0,0]
    roots[0]= (-b+ discriminant**0.5)/(2*a)
    roots[1]= (-b- discriminant**0.5)/(2*a)
    return roots

a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=int(input("Enter c:"))

if a>0:
    roots=quadratic_equation(a,b,c)
    print("The roots of the equation are: ",roots)
else:
    print("a should be greater than 0")

# 7. to calcualte percentage of student

a=(int(input("Enter the marks of subject 1:")))
b=(int(input("Enter the marks of subject 2:")))
c=(int(input("Enter the marks of subject 3:")))
d=(int(input("Enter the marks of subject 4:")))
e=(int(input("Enter the marks of subject 5:")))
totalmarks =(a+b+c+d+e)
print("Your total marks is",totalmarks)
percentage =(totalmarks/500*100)
print("Your percentage is",percentage)

#8. transpose of matrice

x=[[12,7],
   [4,5],
   [3,8]]

result=[[0,0,0],
        [0,0,0]]

for i in range(len(x)):
    for j in range(len(x[0])):
        result[j][i]=x[i][j]

for k in result:
    print(k)

# 9. multiplication of matrices


a=[[1,2,3],
   [4,5,6],
   [7,8,9]]

b=[[9,8,7,6],
   [5,4,3,2],
   [1,0,1,2]]

result=[[0,0,0,0],
        [0,0,0,0],
        [0,0,0,0]]
for i in range(len(a)):
    for j in range(len(b[0])):
        for k in range(len(b)):
            result[i][j] += a[i][k]*b[k][j]

for row in result:
    print(row)


# 10. to convert one number system to another

def oct2other(n):
    print("passed octal number :",n)
    a=str(n)
    decnum = int(a,8)
    print("number in decimal:",decnum)
    print("number in binary:",bin(decnum))
    print("number in hexadecimal:",hex(decnum))
num=int(input("enter an octal number :"))
oct2other(num)

# 11. to check a number is prime or not

a=int(input("Enter a lower limit:"))
b=int(input("Enter a upper limit:"))

print("Prime numbers between",a,"and",b,"are:")

for num in range(a, b+1):
    if num > 1:
        for i in range (2, num):
            if (num%i)==0:
                break
        else:
            print(num)


# 12. to generate a strong pasword using random module

            
import random
chars = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&"
length=int(input("enter length :"))
password=""

for a in range(length):
    password+=random.choice(chars)
print(password)    

    
# 13. to shuffle deck of card

import itertools, random
deck = list(itertools.product(range(1,14),['Spade','Heart','Diamond','Club']))
random.shuffle(deck)
print("You Got:")
for i in range(5):
    print(deck[i][0],"of", deck[i][1])

#14. statistics function

import statistics as stat
lst=[10,20,30,40,50]
list_mean=stat.mean(lst)
list_median=stat.median(lst)
list_mode=stat.mode(lst)
print("Given list :",lst)
print("Mean :",list_mean)
print("Median :",list_median)
print("mode :",list_mode)

#15. removing duplicate from a list

a=[1,2,3,1,4,2,5,3,6,3,6,3,7,4,9]
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)

#16.to find a factor of a given number

def factor(x):
    print("The factor of",x,"are:")
    for i in  range(1,x+1):
        if x % i==0:
            print(i,end=" ")

num=420
factor(num)


#17. update in list and no effect on orginal list
        
L1=[17,24,15,30,34,27]
L2=L1.copy()
print("Original list :",L1)
print("Created copy of the list :",L2)
L2[0]+=10
L2[-1]+=10
print("Copy of the list after changes :",L2)
print("Original list :",L1)


# 18. to check a leap year

yr=int(input("Enter a 4-digit year :"))
if yr%100==0:
    if yr%400==0:
        leap=True
    else:
        leap=False
elif yr%4==0:
    leap=True
else:
    leap=False
if leap==True:
    print(yr, " is a leap year")
else:
    print(yr, " is not a leap year")


#19. to make changes in a list
    
def listchange():
    for i in range(len(L)):
        if L[i]%2 ==0:
            L[i] =L[i]*2
        if L[i]%3 ==0:
            L[i] =L[i]*3
        else:
            L[i]=L[i]*5
L=[2,6,9,10]
listchange()
for i in L:
    print(i, end='*')

#20. to create a 2D list

  lst=[]
a=int(input("How many rows?"))
b=int(input("How many columns?"))
for i in range(a):
    row=[]
    for j in range(b):
        c=int(input("Element"+str(i)+","+str(j)+":"))
        row.append(c)
    lst.append(row)
print("List created is:",lst)

# 21. to check a number is positive or negative or zero
    
while True:
    x=float(input("enter a number:"))
    if x<0:
        print("Negative")
    elif x==0:
        print("Zero")
    else:
        print("Postive")
  
