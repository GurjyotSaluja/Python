















def add():
    a=10
    b=20
    return a+b 
# return jo bhi value aati hai usko wapis function ke pass bhej dega 
# as fumction is a box it store that vale 
#  if u want that value u have to print that value 
print(add())

def greet():
    "hello"
def add():
    greet()
    a=10
    b=12
    return a+b
print(add())
# jab kahi bhi return likha hoga to aapko print karna padega 
def greet():
    return"hello"
def add():
    print(greet())
    a=10
    b=12
    return a+b
print(add())



# parameter - used when function is defined
# arguments- used when functions are called 
def add(a,b):  
# ye parameter hai
    print(a+b)
add(10,20)
# ye arguments hai 

def add(a:int,b:int):
# yha parameters ki data type hint karenge (only hinting not converting)
    print(a+b)
add("hello","hello")
# agar aapne by chance string de bhi di to bhi kuch change nhi hoga 

# def add(a:bool,b:bool):
#     print(a+b)
# add()

# local variables - variables jo kisi function mai aaye 
# global variables- variables jo kisi function mai na aaye 

def add(a,b=0):  # default parameters 
    print(a+b)
add(10,20)

# accept a parameter named as 'n' and print factorial of'n' using function

def factorial(n:int):
    fact=1
    for i in range(1,n+1):
        fact *= i 
    return fact
print(factorial(5))
