print("hello saiii(25331A05O2)")
import math
print("area of triangle")
print("enter the type of triangle:")
print("enter the number inputs corresponding to the choice:")
choice=int(input("1.rightAngle\n2.isosceles\n3.scalene\n"))
if(choice==1):
    b=float(input("enter the base length: "))
    h=float(input("enter the height: "))
    area=0.5*b*h
    print(f"area= {area}")
elif(choice==2):
    a=int(input("enter the equal sides:"))
    b=int(input("enter the different side:"))
    area=b/4*(math.sqrt(4*a**2-b**2))
    print(f"area= {area}")
elif(choice==3):
    a=int(input("enter the sideA:"))
    b=int(input("enter the sideb:"))
    c=int(input("enter the sideC:"))
    s=(a+b+c)/2
    area=math.sqrt(s*(s-a)*(s-b)*(s-c))
    print(f"area= {area}")
else:
    print("enter valid choice")

