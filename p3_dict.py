dic={
    "ram":24,
    "sam":[1,2],
    2:"abhi"
}
#d={}     #for empty dictionary
# print(dic.items())
# print(dic.keys())
# dic.update({"ram":25})
# print(dic)
# dic.pop("ram",24)
# dic.popitem(1)
# print(dic)

se={1,2,3}
s2={5,2,8}
# a=set()   #for empty set

'''methods'''
# se.add(25)
# se.pop()
# print(se.union(s2))
# print(se.intersection(s2))

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False

#         countS, countT = {}, {}

#         for i in range(len(s)):
#             countS[s[i]] = 1 + countS.get(s[i], 0)
#             countT[t[i]] = 1 + countT.get(t[i], 0)
            
#         return countS == countT
