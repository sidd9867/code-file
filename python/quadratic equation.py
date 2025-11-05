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
