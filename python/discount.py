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
