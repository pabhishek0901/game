# class Student:
#     name="karan"

# s1=Student()
# s2=Student()
# print(s1.name)
# print(s2.name)

# class student:
#     name="anyone" # class attribute
#     def __init__(self,names):
#         self.name=names   #obj attribute
#         print("this is starting")
# s1=student("abhi")
# print(s1.name)

###### create student class take name and marks of 3 subjects as arguments in constructor.
# then create a method to print avg

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def avg(self):
#         s=0
#         for i in self.marks:
#             s=s+i
#         tot=s/len(self.marks)
#         print(f"{self.name} has avg marks : {round(tot,2)}")
# s1=student("abhi",[5,7,8])
# s1.avg()
# s1.name="ram"  # if we want to change 
# s1.avg()
                    #   (  or  )
# class student:
#     def __init__(self,name,math,bio,pps):
#         self.name=name
#         self.math=math
#         self.bio=bio
#         self.pps=pps
#     def avg(self):
#         total=(self.math+self.bio+self.pps)/3
#         print(f"{self.name} has avg marks : {round(total,2)}")
# s1=student("abhi",5,7,8)
# s1.avg()


##### BANK ACCOUNT

# class account:
#     def __init__(self,balance,acc_no):
#         self.balance=balance
#         self.acc_no=acc_no
        
#     def debit(self,amount):
#         if amount<=self.balance:
#             print("Amount was debited",amount)
#             self.balance=self.balance-amount
#             print("total balance is",self.balance)
#         else:
#             print("less amount in balance")
        
#     def credit(self,amount):
#         print("Amount was credited",amount)
#         self.balance=self.balance+amount
#         print("total balance is",self.balance)
# s1=account(200,12345)
# s1.debit(150)
# s1.credit(200)

#### SUPER METHOD

# class student:
#     def __init__(self,names):
#         self.names=names  

#     @staticmethod
#     def marks():
#         print("pass")

# class gender(student):
#     def __init__(self,gen,names="ram"):
#         super().__init__(names)
#         super().marks()

# s2=gender("male","abhi")
# print(s2.names)


# class method

# class person:
#     name="ram"
#     @classmethod
#     def change(self,name):
#         self.name=name
# s=person()
# s.change("abhi") 
# print(s.name) 
# print(person.name)

# class student:
#     def __init__(self,phy,bio,math):
#         self.phy=phy
#         self.bio=bio
#         self.math=math
#         self.per=(self.phy+self.bio+self.math)/3

#     def cal(self):
#         self.per=(self.phy+self.bio+self.math)/3

# s1=student(5,7,8)
# print(s1.per)

# s1.phy=10
# s1.cal()
# print(s1.per)

# class student:
#     def __init__(self,phy,bio,math):
#         self.phy=phy
#         self.bio=bio
#         self.math=math

#     @property
#     def per(self):
#         return (self.phy+self.bio+self.math)/3

# s1=student(98,97,99)
# print(s1.per)

# s1.phy=86
# print(s1.per)


# POLYMORPHISAM


# class student:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def complex(self):
#         print(self.real,"i +",self.img,"j")

#     def __add__(self,s2):
#         newreal=self.real+s2.real
#         newimg=self.img+s2.img
#         return student(newreal,newimg)
    
#     def __sub__(self,s2):
#         newreal=self.real-s2.real
#         newimg=self.img-s2.img
#         return student(newreal,newimg)
#         __truediv__
# s1=student(2,5)
# s1.complex()

# s2=student(3,6)
# s2.complex()

# num3=s1-s2
# num3.complex()

# practice

# class circle:
#     def __init__(self,radius):
#        self.radius=radius
#     def area(self):
#         return (22/7)*self.radius**2
#     def perimeter(self):
#         return 2*(22/7)*self.radius
# s1=circle(21)
# print(s1.area())
# print(s1.perimeter())

# class employee:
#     def __init__(self,role,dep,salary):
#         self.role=role
#         self.dep=dep
#         self.salary=salary

#     def show(self):
#         print("role= ",self.role)
#         print("dep= ",self.dep)
#         print("salary= ",self.salary)
# class engineer(employee):
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         super().__init__("web dev","it","25000")

# s2=engineer("ram",40)
# print(s2.role)
# print(s2.name)
# print(s2.salary)


# class order:
#     def __init__(self,item,price):
#         self.item=item
#         self.price=price

#     def __gt__(self,ord2):
#         return self.price>ord2.price
    
# ord1=order("chips",20)
# ord2=order("lays",150)
# print(ord1>ord2)