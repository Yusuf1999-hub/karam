def Katta(a:int, b:int, c:int) -> int:
    return max(a,b,c)

def isPolindrom(a:str) -> None:
    if a.lower() == a.lower()[::-1]:
        print("POLINDROM")
    else:
        print("POLINDROM EMAS")

def Students(a:list[tuple[str,int]]) -> int:
    count = 0
    for stds in a:
        if stds[1] > 60:
            count += 1
    return count

def Test(a:list[str]):
    for matn in a.copy():
        if matn.endswith("@gmail.com"):
            a.remove(matn)
    return a


natija = Test(["Aziz Kariomv", "Malina", "Bozor", "Foundation", "kapusta@gmail.com", "gmail.com"])
print(natija)