nombre = int(input("Donne un nombre : "))

etapes = 0
maximum = nombre

while nombre != 1:

    if nombre % 2 == 0:
        nombre = nombre // 2
    else:
        nombre = nombre * 3 + 1

    etapes = etapes + 1

    if nombre > maximum:
        maximum = nombre

print(f"{etapes} étapes, maximum {maximum}")