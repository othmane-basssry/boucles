nombre = 0
nombre_secret = 37
i = 0
while nombre != nombre_secret :
    i += 1
    nombre = int(input("Ton nombre : "))
    if nombre == nombre_secret :
        print(f"Bravo, trouvé en {i} essais")
        break
    elif nombre > nombre_secret :
        print("Trop grand")
    else :
        print("trop petit")