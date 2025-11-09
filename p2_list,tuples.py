# fruits=["apple","banana","mango"]
# print(fruits[1])

'''methods'''
# a=[6,2,3,1,8]
# a.sort()
# a.reverse()
# a.append(99)
# a.insert(3,"str")
# a.pop(3)
# print(a.pop(3))
# print(a.append(96))
# print(a)

'''tuple'''
#can not change values in tuple

# a=(1,"ram",2.03,1)
# print(a)

'''methods'''
# a.count(1)
# c=a.index("ram")
# print(c)


'''conversion'''
# l=[1,2,3]
# t=tuple(l)
# print(t)

# t=[1,2,3]
# l=list(t)
# print(l)

'''examples'''

# fruits=[]
# def fru():
#  f=input("enter name:")
#  fruits.append(f)
# fru()
# fru()
# fru()
# print(fruits)

marks=[]
def m():
#  ma=input("enter marks:")
 ma=int(input("enter marks:"))
 marks.append(ma)
m()
m()
m()
m()
m()
marks.sort()
print(marks)
