# for variable in iterable


# "salom" -> "s" "a" "l" "o" "m"
# 45 -> ERROR 
# [12, 34, 10] -> 12  34  10
# ("salom", 12, True, "malina", 22) -> "salom" 12 True "malina" 22
# range(3) -> [0, 1, 2] -> 0 1 2
# range(1, 5) -> [1, 2, 3, 4] -> 1 2 3 4
# range(2, 10, 3) -> [2, 5, 8] -> 2 5 8

# count = 0
# for harf in input():
#     if harf.lower() in "aioue":
#         count += 1
# print(count)

# natija = ""
# for harf in input().lower():
#     if harf in "qwertyuiop":
#         natija += "Tab"
#     elif harf in "asdfghjkl":
#         natija += "CapsLock"
#     elif harf in "zxcvbnm":
#         natija += "Shift"
# print(natija)

# for data in ["Olma", "Karam", 12, 100, "Sabzi"]:
#     if type(data) == str:
#         print(data)

for i in range(10):
    print(i)


for i in "salom":
    print(i.upper())
for x in "Vali":
    print(x.lower())
