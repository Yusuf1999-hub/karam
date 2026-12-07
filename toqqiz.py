import json

natija = {}

with open("test.json") as ptr:
    data = json.load(ptr)

    # natija = list(filter(lambda x: "Python" in x['courses'], data))
    # print(natija)

    for inson in data:
        for fan in inson['courses']:
            if fan not in natija:
                natija[fan] = 1
            else:
                natija[fan] += 1
    print(natija)
