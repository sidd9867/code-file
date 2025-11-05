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
    
