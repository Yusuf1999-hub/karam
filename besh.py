# dct = {
#     "brand" : "BMW",
#     "color" : "Black",
#     "price" : 50000,
#     "year"  : 2025
# }

# print(dct['brand'])
# print(dct['motor'])

# dct['motor'] = "V16"
# dct['color'] = "Red"
# print(dct)

# ----------------------------

# dct = {}
# for _ in range(int(input("Nechta so'z kiritasiz: "))):
#     english = input("English: ")
#     uzbek = input("Uzbek: ")
#     if english not in dct:
#         dct[english] = uzbek
    
# print(dct)

# ---------------------------

# dct = {}
# lst = ["Aziz", "Umid", "Javohir", "Olim", "Umid", "Javohir"]
# for ism in lst:
#     if ism not in dct:
#         dct[ism] = 1
#     else:
#         dct[ism] += 1
# print(dct)

# ---------------------------

# dct = {
#     "M" : [],
#     "F" : []
# }

# lst = ["Karim M", "Aziz M", "Lobar F", "Feruza F", "Doston M"]

# for inson in lst:
#     bolak = inson.split()
#     if bolak[-1] == "M":
#         dct['M'].append(bolak[0])
#     else:
#         dct['F'].append(bolak[0])

# print(dct)

# --------------------------------------

# dct = {
#     "N240" : 18,
#     "N227" : 18,
#     "N245" : 25,
#     "N239" : 9,
#     "N236" : 16,
#     "N234" : 13
# }

# kichik = ("", 999999999999)

# for kalit, qiymat in dct.items():
#     if qiymat < kichik[-1]:
#         kichik = (kalit, qiymat)
# print(kichik)

# print(min(dct, key=dct.get))
# print(min(dct.items(), key=lambda x: x[-1]))
# print(sum(dct.values()))

# -------------------------

# lst = [{"name":"Olim", "score":75},
#        {"name":"Qobil", "score":59},
#        {"name":"Samir", "score":100},
#        {"name":"Dilmurod", "score":60},
#        {"name":"Alisher", "score":41},
#        {"name":"Elyor", "score":95}]

# for shaxs in lst.copy():
#     if shaxs['score'] < 60:
#         lst.remove(shaxs)

# print(lst)

# -------------------------------

# dct = {
#     "iPhone" : True,
#     "Redmi"  : False,
#     "Motorolla" : False,
#     "Nokia" : True,
#     "Artel" : False,
#     "LG" : False
# }

# for kalit, qiymat in dct.copy().items():
#     if not qiymat:
#         dct.pop(kalit)
# print(dct)

# -----------------------

# shaxs = {
#     "name" : "John",
#     "yosh" : 25,
#     "salary" : 2500,
#     "job" : "Engineer"
# }

# shaxs['age'] = shaxs.pop("yosh")

# print(shaxs)

# ------------------------------------

dct = {
    "Yanvar" : 31,
    "Fevral" : 28,
    "Mart" : 31
}

oy = {
    "Sentabr" : 30,
    "Oktabr" : 31,
    "Noyabr" : 30
}

lst = [("Iyun", 30),["Iyul", 31],("Avgust",31)]

# dct.update(oy)
# dct.update(lst)
# print(dct)


print(dct | oy | oy)