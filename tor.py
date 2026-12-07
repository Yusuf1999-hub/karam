# tpl = (34, 23, "salom")
# print(tpl[0])

# tpl[-1] = 100 # ERROR

# a,b = (45, 23)
# c = ("salom",)
# print(type(c))

# tpl = (12, 34, 10, 11)
# tpl = list(tpl)
# tpl[0] = 100
# tpl = tuple(tpl)
# print(tpl)


lst = [(1, 43), (12,2,3,4), (5,4,100), (12,1)]
# for index, tpl in enumerate(lst):
#     tpl = list(tpl)
#     # tpl.append(5000)
#     tpl.insert(2, 5000)
#     lst[index] = tuple(tpl)
# print(lst)

# lst.sort(key=sum)
# print(lst)

print(max(max(tpl) for tpl in lst))


tpl = ("salom", "karam")