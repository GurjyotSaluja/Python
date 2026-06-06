# name= "gurjyot"
# age=24
# print("hello my name is",name,"my age is",age)
# # yha pe har baar variable add karna padega 
# print(f"hello my name is {name}and my age is {age}")
# # formated string mai yhi fayda hai baar baar string ni change karna padhta 
# # formated string mai alculations are possible 

# b=input("Enter your name:")
# # yha input le lega par store nhi hogi to use variable 
# a=int(input("enter your age:"))
# print("your name is",b," and your age after 5 years:",a+5) 

# # by defaullt input is in string,convert it into req data type 

# print(10/2)

# print(10//2)
# # // is floor division which converts float into int automatically 
# # floor division also converts into round figure 
# # ** exponentiation for power 
# print(5**2)
# print(47%5)

# p=int(input("Enter principal:"))
# r=float(input("Enter rate:"))
# t=float(input("enter time:"))

# print("Interest=",(p*r*t)/100)

# print("Compund Interest=",(p*(1+r/100)**t)-p)

# comparision operator
# !=(not equals too) only false when both values are eqaul
# logical operators jaha result ek baar chahiye 
# and operators: all the operations must be true if even one of the operations is false the result will be false 
# print(12==12 and 40>30 and 40!= 67 and 40==40 and 23<20)
# print(12==12 and 40>30 and 40!= 67 and 40==40 and 23<25)

# # or operator: if all are false it will provide false if even one operation is true it will provide true 
# print(12!=12 or 34<20 or 12==12)
# print(12!=12 or 34<20)

# # not operator:reverse karega,it will convert true to false and false to true 
# print(not 20==20)
# # logical operator mai and or dono use kar sakte hai 

# # conditional operator 
# age= int(input("enter ur age:"))
# if age>=18:
#     print("you can vote")
# else:
#     print("you cannot vote")

# money =int(input("paise dedo:"))
# if money==10:
#     print("chips")
# elif money==50:
#     print("kinderjoy")
# elif money==100:
#     print("pizza")
# else:
#     print("starbucks")

# a=int(input("enter no.1:"))
# b= int(input("enter no.2:"))

# if a>b:
#     print("a is greater")
# elif a==b:
#     print("a and b are equal")
# else:
#     print("b is greater")


# g= input("enter gender(M or F):")

# if g=="F" or g=="f":                            
#     # str hai isiliye "" mai likhna jaruri hai, nhi to python ko nhi malum ki Mor F kya hai 
#     print("Good morning, Maam")
# elif g=="M" or g=="m":
#     print("Good Morning,Sir")
# else:
#     print("Good Morning")

# n= int(input("enter a no."))
# t= n%2
# if t==0:
#     print("no. is even")
# else:
#     print("no. is odd")


# name=input("Enter ur name:")
# age=int(input("enter ur age:"))

# if age>=18:
#     print(f"hello {name} you are a valid voter")
# else:
#   print(f"hello {name} you are not a valid voter,you can vote after {18-age} years")

# year=int(input("tell ut year:"))

# if year%100==0 and year%400==0:
#     print("this is a leap year")
# elif year%100 != 0 and year%4==0:
#     print("this is a leap year")
# else:
#     print("this is not a leap year")

# temp=float(input("Enter temp.:"))
# if temp>=-5 and temp<=10:
#     print("freezing cold")
# elif temp>=11 and temp<=25:
#     print("pleasent")
# elif temp>=26 and temp<=40:
#     print("hot")
# elif temp>=41 and temp<=60:
#     print("very hot")

# a=int(input("enter no.:"))
# b=int(input("enter no.:"))
# c=int(input("enter no.:"))

# if a==b and b==c:
#     print("all are equal")
# elif a==b or b==c or a==c:
#     print("two are equal")
# else:
#     print("none are equal")

# a=(input("enter an alphabet:"))
# if a=="a" or a=="e" or a=="i" or a=="o" or a=="u":
#     print("vowel")
# else:
#     print("consonent")
# iska substitute is=

# a=(input("enter an alphabet:"))
# if a in "AEIOUaeiou":
#     print("vowel")
# else:
#     print("consonent")

