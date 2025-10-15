names = []
numbers = []


with open("notlast.in", "r") as f:
    n = int(f.readline().strip()) 
    for _ in range(n):
        line = f.readline().strip()
        if not line:
            continue
        name, num = line.split()
        names.append(name)
        numbers.append(int(num))

maps = {
    'Bessie' : 0,
    'Maggie' : 0,
    'Elsie'  : 0,
    'Henrietta': 0,
    'Gertie'   : 0,
    'Daisy'    : 0,
    'Annabelle': 0
}
for i in range(n):
    if names[i] in maps:
        maps[names[i]] += numbers[i] 
    

if any(v == 0 for v in maps.values()):
    key = min(maps.values())
    keys_with_min = [k for k, v in maps.items() if v == key]
    if len(keys_with_min) > 1:
        with open("notlast.out", "w") as f:
            f.write("Tie" + "\n")
            exit()
    with open("notlast.out", "w") as f:
        f.write(keys_with_min+ "\n")
        exit()
else:
    minimum = min(maps.values())
    for key in maps:
        if maps[key] == minimum:
            maps[key] = 100000000
    minimum = min(maps.values())
    print(minimum)
    for key in maps:
        if maps[key] == minimum:
            count = list(maps.values()).count(minimum)
            if count > 1:
                with open("notlast.out", "w") as f:
                    f.write("Tie" + "\n")
                    exit()

            with open("notlast.out", "w") as f:

                f.write(key + "\n")
                exit()
