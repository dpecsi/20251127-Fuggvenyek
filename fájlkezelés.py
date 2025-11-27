fájl = open("férfinevek.txt", "rt", encoding="utf-8")
# print(fájl.read())

print(fájl.readline().strip())

""" while True:
    sor = fájl.readline()
    if not sor:
        break
    print(sor.strip()) """

sorok = []
index = 1
for sor in fájl:
    print(f"{index}: {sor.strip()}")
    index+=1
    sorok.append(sor.strip())

print(sorok[5])
print(len(sorok))

index = 0
while index < len(sorok):
    if sorok[index][0] == 'A' and len(sorok[index]) == 4:
        print(index, sorok[index])
    index += 1

fájl.close()