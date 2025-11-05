a=[1,2,3,1,4,2,5,3,6,3,6,3,7,4,9]
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)
