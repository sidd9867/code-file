def oct2other(n):
    print("passed octal number :",n)
    a=str(n)
    decnum = int(a,8)
    print("number in decimal:",decnum)
    print("number in binary:",bin(decnum))
    print("number in hexadecimal:",hex(decnum))
num=int(input("enter an octal number :"))
oct2other(num)
