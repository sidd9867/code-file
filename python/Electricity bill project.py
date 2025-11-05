a=int(input("enter the value of unit of electricity "))
if (a<=200):
    print("do not need to pay")
elif (a>200) and(a<=300):
    print("your bill is",(a-200)*10)
elif(a>300):
    print("your bill is",(a-300)*5+1000)
    
