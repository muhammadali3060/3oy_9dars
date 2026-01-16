# 3.
# satr=["dasturlashni o'rganish — kelajakka eshik ochishdir! "]
# upper_satr=map(str.upper, satr)
# print(list(upper_satr))

# 2.
# n1=[1,2,3,12]
# summas=map(lambda a: a*a,n1)
# print(list(summas))

# 1.
# n1=[1,2,3,12]
# summas=map(lambda a: a*3,n1)
# print(list(summas))

# 4.
# names=["Sardor", "Azizbek", "Temur"]
# len_name=map(len,names)
# print(list(len_name))

# 5.
# sonlar = [-10, -20, -30, -40, -50]
# nums=map(lambda a: a-(2*a),sonlar)
# print(list(nums))

# 6.
# narxlar = [1500, 2000, 4500, 1000, 5000, 8900]
# summas=map(lambda a: a*1.15,narxlar)
# print(list(summas))

# 7.
# def son(a):
#     if a%2==0:
#         return 0
#     else:
#         return a
# sonlar = [10, 20, 30, 40, 50,55]
# summas=map(son,sonlar)
# print(list(summas))

# 8.
# def qosh(a):
#     return a+"!"
# satr=["Dasturlashni" ,"o'rganish","kelajakka","eshik","ochishdir"]
# q=map(qosh,satr)
# print(list(q))

# 9.
# sonlar=[15,16,19,20,26,39]
# summas=filter(lambda a: a%2==0,sonlar)
# print(list(summas))

# 10.
# sonlar=[-15-16,19,20,26,-39]
# summas=filter(lambda a: a>0,sonlar)
# print(list(summas))

# 11.
# satr=["python","c#","c++","django"]
# summas=filter(lambda value: len(value)>5,satr)
# print(list(summas))

# 12.
# sonlar=[15,16,19,20,26,40]
# summas=filter(lambda a: a%5==0,sonlar)
# print(list(summas))

# 14.
# sonlar=[-15,16,-19,-20,26,39,0]
# summas=filter(lambda a: a%2==0 and a>=0,sonlar)
# print(list(summas))

# 13.
# names=["Sardor", "Azizbek", "Temur"]
# n=filter(lambda value: value.startswith("A"),names)
# print(list(n))

# 15.
# satrlar = [
#     "java dasturlash tili",
#     "python juda mashhur",
#     "c++ ham yaxshi"
# ]
# a=filter(lambda value: value.startswith("python"),satrlar)
# print(list(a))


