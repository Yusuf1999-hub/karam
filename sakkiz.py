ptr = open("sinf.txt", "r")

data = ptr.read().split("\n")

for qator in data:
    bolak = qator.split(',')
    for iktalik in bolak[-2].split("-"):
        if iktalik.isdigit():
            break
    else:
        print(bolak[-2])

ptr.close()