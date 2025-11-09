# def func():                #function definition 
#     a=int(input("numb: "))
#     b=int(input("numb: "))
#     c=int(input("numb: "))
#     avg=(a+b+c)/3
#     print(avg)
# func()                    #fuction call
# func()
# func()


'''
build in functions  -  print(), len(), range()
user defined function  -  func() or exam() ..
'''


# def func(name,end):              #name,end -  arguments
#     print("good "+ name)
#     print(end)
# func("abhi","tq")
# func("ram","tq")


# def func(name,end):             
#     print("good "+ name)
#     print(end)
#     return "ok"            #if we return anything it will print in a
# a=func("abhi","tq")
# print(a)


# def func(name,end="ok"):   #default
#     print("good "+name)
#     print(end)
# func("abhi")



'''example'''

'''greatest of 3 no'''
# a=int(input("numb= "))
# b=int(input("numb= "))
# c=int(input("numb= "))
# def func(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     else:
#         return c
# print(func(a,b,c))


'''celsius to fahrenheit'''
# def func():
#  return 5*(f-32)/9
# f=int(input("enter number: "))
# print(round(func(),2))

'''sum of natural no
sum=1+2+3+....n-1+n
sum=sum(n-1)+n'''

# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1)+n
# n=int(input("enter: "))
# print(sum(n))



'''pattern
***
**
*'''
# def pattern(n):
#     if(n==0):
#         return
#     print("*"*n)
#     pattern(n-1)
# pattern(5)


# def func(inch):
#     return inch*2.54
# print(func(7))