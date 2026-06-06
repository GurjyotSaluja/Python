# for loop works on itiration (kitni baar koi task ko kaarna hai)
#  while loop works on condition 
# b= range(50,121,1)
# c= range(-10,-31,1)
# e= range(10,-21,-1)
# for i in range(50,121,1):
#     print(i)
# for i in range(-10,31,1):
#     print(i) 
# for i in range(10,-21,-1):
#     print(i)

# for i in range(100,-1,-1):
#     print(i)

# for i in range(5,55,5):
#     print(i)

# a=int(input("which table u want:"))
# for i in range(a,a*10+1,a):
#     print(i) 

# loops ko break karna ho unke interations ke beech to use break 
# for i in range(1,11):
#     if i==3:
#         break
#     print(i*10)


# # continue stops a specific iteration ..vo specific value pr rok ke aage badh jayega 
# for i in range(1,11):
#     if i==3 or i==5:
#         continue
#     print(i*10)


# # else statement is used jab break chal gya to theek agar break nhi chalega to else chalega 
# for i in range(1,11):
#     if i==24:
#         break
#     print(i*10)
# else:
#     print("i will run") 




# QUESTIONS
# a=int(input("enter no:"))
# for i in range(a):
#     print ("Hello world")

# a=int(input("enter no.:"))
# for i in range(1,a+1):
#     print(i)

# a=int(input("enterno.:"))
# for i in range(a,0,-1):
#     print(i)

# a=int(input("enterno.:"))
# for i in range(1,11):
#     print(f"{a}x{i}={a*i} ")

# a=int(input("enter no.:"))
# s=0
# for i in range(1,a+1):
#     s=s+i
# print(s)

a=int(input("enter no:"))
s=1
for i in range(15,a+1):
    s=s*i
print(s)