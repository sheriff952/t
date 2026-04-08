
a=int(input("enter a no:"))
if a>0:
    print("the no is +ive no")
else:
    print("the no is -ive no")


a=int(input("enter a no:"))
if a%5==0:
    print("the no is divisible by 5")
else:
    print("the no is not divisible by 5")

a=int(input("enter the age of the to check whether he/she is eligible to vote:"))
if a>=18:
      print("the person is eligible to vote")
else:
    print("the person is not eligible to vote")

a=int(input("enter a no:"))
if a%2==0:
    print("the no is even")
else:
    print("the no is odd")
    

a=int(input("enter a no 1:"))
b=int(input("enter a no 2:"))
if a>b:
    print(a," is the largest no")
else:
    print(b," is the largest no")


a=int(input("enter the mark:"))
if a>=90:
    print("he scored A grade")
elif a<=90 and a>=70:
    print("he scored B grade")
elif a<=70 and a>=50:
    print("he scored C grade")
elif a<=50 and a>=35:
    print("he scored D grade")
else:
    print("he failed.")


a=int(input("enter the year:"))

if a%4==0:
    print("the year is leap year")
else:
    print("the year is not a leap year")

a=int(input("enter the 1st no:"))
b=int(input("enter the 2nd no:"))
c=int(input("enter the 3rd no:"))
if a>b and a>c:
    print(a,"is the largest no.")
elif b>c and b>a:
    print(b,"is the largest no.")
else:
    print(c,"is the largest no.")

a=input("enter a letter:")
if a=="a":
    print("It is a vowel")
elif a=="e":
    print("It is a vowel")
elif a=="i":
    print("It is a vowel")
elif a=="o":
    print("It is a vowel")
elif a=="u":
    print("It is a vowel")
else:
    print("It is consonant")

a=int(input("enter the 1st no:"))
b=int(input("enter the 2nd no:"))
c=(input("enter the application:"))
if c=="+":
    print("addition =",a+b)
elif c=="-":
    print("subraction =",a-b)
elif c=="*":
    print("mutiplication =",a*b)
elif c=="/":
    print("division =",a/b)
elif c=="//":
    print("floor division =",a//b)
elif c=="%":
    print("remainder =",a%b)
else:
    print("c does not belong to arithmatic operator")

a=int(input("enter the no:"))
if a<0:
    print("it is a -ive no")
else:
    print("it is a +ive no")
          
    if a%2==0:
        print("it is a even no")
    else:
        print("it is a odd no")



a=input("enter the username:")
b=input("enter the password:")
c="sheriff"
d="sjhdij"
if a==c:
    if b==d:
        print("login successful")
    else:
        print("login unsuccessful")
else:
    ("not correct username.")
 

a=int(input("enter a no:"))
if a%3==0 and a%7==0:
    print("it is divisible by 3 & 7")
else:
    print("it is not divisible by 3 & 7")


a=int(input("enter the side1:"))
b=int(input("enter the side2:"))
c=int(input("enter the side3:"))
if a==b:
    if b==c:
        print("it is a equilateral triangle")
    else:
        print("it is a isoceles triangle")
else:
    print("it is a scalene triangle")

a=int(input("enter the mark of 1st subject:"))
b=int(input("enter the mark of 2nd subject:"))
c=int(input("enter the mark of 3rd subject:"))
avg=a+b+c/3
if a>=35 and b>=35 and c>=35:
    print("passed")
    if avg>=75:
        print("passed with distinction")
    else:
        print("passed without distinction")
else:
    print("failed")
    






















