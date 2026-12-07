# lst = ["salom", "Bo'g'irsoq", "chumoli", "Do'vcha"]
# new = []
# for soz in lst:
#     if soz[0].isupper():
#         new.append(soz)
# print(new)


# lst = [23, 12, 43, 54, 23, 12]
# new = []
# for son in lst:
#     if son % 2 == 0:
#         new.append(son)
# print(f"{new} -> {sum(new)}")


# lst = [[1,2,3], [5,4,2], [1,1,1]]
# for toplam in lst:
#     print(f"{toplam} -> {sum(toplam)}")


# enumerate("salom") -> [(0,'s'), (1,'a'), (2,'l'), (3,'o'), (4,'m')]
# enumerate([12, "salom", True]) -> [(0, 12), (1,"salom"), (2, True)]

lst = ["abc", "joja", "ali", "kar", "quyosh"]
for index, qiymat in enumerate(lst):
    # print(index, qiymat, *list(qiymat))
    if len(qiymat) == 3:
        lst[index] = "salom"
print(lst)