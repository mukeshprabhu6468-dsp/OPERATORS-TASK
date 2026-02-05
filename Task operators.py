#1
print("hello world")

#2
a=30
b=60
print("addition",a+b)
print("sub",a-b)
print("mul",a*b)
print("div",a/b)
print("fdiv",a//b)
print("mod",a%b)
print("exp",4**2)


#3 square root
num=float(input("enter the value"))
sqrt=num**0.5
print("square root:",sqrt)

#4 area of triangle
base=float(input("enter base:"))
height=float(input("enter height:"))
area=0.5*base*height
print("area of triangle is:",area)

#5 algrbraic formulas
a=int(input("enter a:"))
b=int(input("enter b:"))
print("(a+b)^2=",(a+b)**2)
print("(a-b)^2=",(a-b)**2)
print("a^2-b^2=",(a**2)-(b**2))

#swap two variables
#using third variable
a=int(input("enter a:"))
b=int(input("enter b:"))
c=a
a=b
b=c
print("a=",a)
print("b=",b)

#not using third variable
a=int(input("enter a:"))
b=int(input("enter b:"))
a,b=b,a
print("a=",a)
print("b=",b)

#kilometers to miles
km=float(input("enter kilometers:"))
miles=km*0.63
print("miles:",miles)

#celsius to fahrenheit
celsius=float(input("enter celsius:"))
fahrenheit=(celsius*1.8)+32
print("fahrenheit:",fahrenheit)

#find last digit of a number
a=int(input("enter the number:"))
print("last digit:",a%10)

#last two digits
a=int(input("enter the number:"))
print("last two digits:",a%100)

#square the middle digit of a five digit number
num=int(input("enter five digit number:"))
middle_digit= (num//100)%10
square=middle_digit**2
print("square of", middle_digit,"is:",square)
