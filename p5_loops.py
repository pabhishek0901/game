''''multiplication table'''
# numb=int(input("enter a number: "))
# for i in range(1,11):
#     print(f"multipy of {numb}is {numb}*{i}is",numb*i)

'''print name of s'''
# li=["abhi","sohan","sachin"]
# for name in li:
#     if(name.startswith("s")):
#         print(f"hello {name}")



# numb=int(input("enter a number: "))
# i=1
# while(i<11):
#     print(f"multipy of {numb}is {numb}*{i} = ",numb*i)
#     i+=1

'''prime or not'''
# n=int(input("enter number : "))
# for i in range(2,n):
#  if(n%i)!=0:
#     print("prime")
#     break
#  else:
#     print("not prime")
#     break

'''sum of n natural no'''
# n=int(input("enter number : "))
# i=1
# sum=0
# while(i<=n):
#     sum+=i
#     i=i+1
# print(sum)

'''factorial'''
# n=int(input("enter number : "))
# sum=1
# for i in range(1,n+1):     #if n then it count till n-1
#     sum=sum*i
# print(sum)


'''star pattern'''
# n=int(input("enter number : "))
# for i in range(1,n+1):
#     print(" "*(n-i),end="")
#     print("*"*(2*i-1),end="")
#     print("")

# n=int(input("enter number : "))
# for i in range(1,n+1):
#     print("*"*i,end="")
#     print("")


# n=int(input("enter number : "))
# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print("*"*n,end="")
#     else:
#         print("*",end="")
#         print(" "*(n-2),end="")
#         print("*",end="")
#     print("")

'''multip in reverse'''
# numb=int(input("enter a number: "))
# for i in range(1,11):
#     print(f"{numb}is {numb}x{11-i}is",numb*(11-i))

