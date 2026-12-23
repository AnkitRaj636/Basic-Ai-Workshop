def Gradingsys ( x ):
    if x > 90 and x < 100 :
        print("your grade is A+")
    elif x >80 and x < 90 :
        print("your grade is A")
    elif x >70 and x<80  :
        print("your grade is B")
    elif x >60 and x < 70 :
        print("your grade is C")
    elif x >50 and x < 60 :
        print("your grade is D")
    elif x < 50 :
        print("Fail")
    else :
        print("Enter Your Number below 100")


x = int(input("Enter your Number "))
y = Gradingsys(x)
print(y)